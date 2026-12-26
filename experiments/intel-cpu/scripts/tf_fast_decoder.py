"""Experimental TableFormer v1 decoder patch: cross-attention keys/values once per table.

In TableModel04_rs.predict the tag decoder runs one step per structure token
(about 80 steps per table, up to 1024). In each step, each of the 6 decoder
layers projects the whole image memory (784 x 512) to keys and values again,
although the memory does not change during a table. That is about 4.9 GFLOP
per step, almost all of the decoder cost.

This patch computes the memory keys and values once per table and layer and
reuses them. The math is the same; only the order of the floating-point
operations can differ (scaled_dot_product_attention instead of the fused
MultiheadAttention kernel). It is an experiment, not an upstream change:
apply() patches the class in the running process only.
"""

from __future__ import annotations

from typing import Any, Optional


def apply() -> None:
    import torch
    import torch.nn.functional as F
    from docling_ibm_models.tableformer.models.table04_rs import transformer_rs

    layer_cls = transformer_rs.TMTransformerDecoderLayer
    if getattr(layer_cls, "_cached_cross_attention", False):
        return

    def cross_attention(mha: Any, query: torch.Tensor, memory: torch.Tensor) -> torch.Tensor:
        embed = mha.embed_dim
        heads = mha.num_heads
        head_dim = embed // heads
        weight, bias = mha.in_proj_weight, mha.in_proj_bias
        # Strong reference to the memory tensor: a new table gives a new
        # tensor object, so the cache cannot match a stale address.
        if mha.__dict__.get("_kv_memory") is not memory:
            src_len, batch, _ = memory.shape
            key = F.linear(memory, weight[embed : 2 * embed], bias[embed : 2 * embed])
            value = F.linear(memory, weight[2 * embed :], bias[2 * embed :])
            mha.__dict__["_kv"] = (
                key.view(src_len, batch * heads, head_dim).transpose(0, 1),
                value.view(src_len, batch * heads, head_dim).transpose(0, 1),
            )
            mha.__dict__["_kv_memory"] = memory
        key, value = mha.__dict__["_kv"]
        tgt_len, batch, _ = query.shape
        q = F.linear(query, weight[:embed], bias[:embed])
        q = q.view(tgt_len, batch * heads, head_dim).transpose(0, 1)
        attn = F.scaled_dot_product_attention(q, key, value)
        attn = attn.transpose(0, 1).reshape(tgt_len, batch, embed)
        return mha.out_proj(attn)

    def forward(
        self: Any,
        tgt: torch.Tensor,
        memory: Optional[torch.Tensor] = None,
        memory_mask: Optional[torch.Tensor] = None,
        tgt_key_padding_mask: Optional[torch.Tensor] = None,
        memory_key_padding_mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        if self.training or memory is None or memory_mask is not None:
            return original_forward(
                self, tgt, memory, memory_mask, tgt_key_padding_mask, memory_key_padding_mask
            )
        tgt_last_tok = tgt[-1:, :, :]
        tmp = self.self_attn(
            tgt_last_tok,
            tgt,
            tgt,
            attn_mask=None,
            key_padding_mask=tgt_key_padding_mask,
            need_weights=False,
        )[0]
        tgt_last_tok = self.norm1(tgt_last_tok + self.dropout1(tmp))
        tmp = cross_attention(self.multihead_attn, tgt_last_tok, memory)
        tgt_last_tok = self.norm2(tgt_last_tok + self.dropout2(tmp))
        tmp = self.linear2(self.dropout(self.activation(self.linear1(tgt_last_tok))))
        return self.norm3(tgt_last_tok + self.dropout3(tmp))

    original_forward = layer_cls.forward
    layer_cls.forward = forward
    layer_cls._cached_cross_attention = True
