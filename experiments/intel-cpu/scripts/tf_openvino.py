"""Experimental TableFormer v1 tag decoder with a key/value cache, on PyTorch or OpenVINO.

The original TMTransformerDecoder recomputes, in every step:
  - the cross-attention keys/values of the image memory (784 x 512, 6 layers),
  - the self-attention keys/values of all previous tags.
This module keeps both in a cache and runs one step for the newest tag only.
The math per step is the same as TMTransformerDecoderLayer (post-norm, ReLU).

install(model, backend) replaces model._tag_transformer._decoder with a
drop-in object: TableModel04_rs.predict() and its structure-correction logic
stay unchanged. Backends:
  torch-kv   PyTorch reference implementation of the cached step
  openvino   the same step compiled with OpenVINO (FP32, LATENCY hint)
Experiment only; no upstream file changes.
"""

from __future__ import annotations

from typing import Any, Optional

import torch
import torch.nn.functional as F
from torch import Tensor, nn


class CachedDecoderStep(nn.Module):
    """One decoder step for batch size 1 with explicit key/value caches.

    Inputs:
      x       (1, E)            embedding + position of the newest tag
      past_k  (L, H, T, D)      self-attention keys of earlier tags, per layer
      past_v  (L, H, T, D)
      mem_k   (L, H, S, D)      cross-attention keys of the image memory
      mem_v   (L, H, S, D)
    Outputs:
      h       (1, E)            last-layer output for the newest tag
      new_k   (L, H, 1, D)      self-attention keys of the newest tag
      new_v   (L, H, 1, D)
    """

    def __init__(self, layers: nn.ModuleList, heads: int):
        super().__init__()
        self.layers = layers
        self.heads = heads

    def forward(
        self, x: Tensor, past_k: Tensor, past_v: Tensor, mem_k: Tensor, mem_v: Tensor
    ) -> tuple[Tensor, Tensor, Tensor]:
        heads = self.heads
        embed = x.shape[-1]
        head_dim = embed // heads
        h = x
        new_k, new_v = [], []
        for i, layer in enumerate(self.layers):
            sa = layer.self_attn
            w, b = sa.in_proj_weight, sa.in_proj_bias
            q = F.linear(h, w[:embed], b[:embed]).view(heads, 1, head_dim)
            k = F.linear(h, w[embed : 2 * embed], b[embed : 2 * embed]).view(heads, 1, head_dim)
            v = F.linear(h, w[2 * embed :], b[2 * embed :]).view(heads, 1, head_dim)
            new_k.append(k)
            new_v.append(v)
            keys = torch.cat([past_k[i], k], dim=1)
            values = torch.cat([past_v[i], v], dim=1)
            # Same kernel as nn.MultiheadAttention, so the numerics match.
            out = F.scaled_dot_product_attention(q, keys, values).reshape(1, embed)
            h = layer.norm1(h + sa.out_proj(out))

            ca = layer.multihead_attn
            w, b = ca.in_proj_weight, ca.in_proj_bias
            q = F.linear(h, w[:embed], b[:embed]).view(heads, 1, head_dim)
            out = F.scaled_dot_product_attention(q, mem_k[i], mem_v[i]).reshape(1, embed)
            h = layer.norm2(h + ca.out_proj(out))

            h = layer.norm3(h + layer.linear2(F.relu(layer.linear1(h))))
        return h, torch.stack(new_k), torch.stack(new_v)


def memory_kv(layers: nn.ModuleList, heads: int, memory: Tensor) -> tuple[Tensor, Tensor]:
    """Cross-attention keys/values of the image memory (S, 1, E) for every layer."""
    src_len, _, embed = memory.shape
    head_dim = embed // heads
    mem = memory[:, 0, :]
    ks, vs = [], []
    for layer in layers:
        w, b = layer.multihead_attn.in_proj_weight, layer.multihead_attn.in_proj_bias
        k = F.linear(mem, w[embed : 2 * embed], b[embed : 2 * embed])
        v = F.linear(mem, w[2 * embed :], b[2 * embed :])
        ks.append(k.view(src_len, heads, head_dim).transpose(0, 1))
        vs.append(v.view(src_len, heads, head_dim).transpose(0, 1))
    return torch.stack(ks), torch.stack(vs)


class _State:
    def __init__(self, mem_k: Any, mem_v: Any, past_k: Any, past_v: Any):
        self.mem_k, self.mem_v = mem_k, mem_v
        self.past_k, self.past_v = past_k, past_v


class CachedTagDecoder(nn.Module):
    """Drop-in for TMTransformerDecoder in TableModel04_rs.predict (eval, batch 1)."""

    def __init__(self, original: nn.Module, heads: int, backend: str, num_threads: int):
        super().__init__()
        self.original = original
        self.heads = heads
        self.backend = backend
        self.step = CachedDecoderStep(original.layers, heads).eval()
        self._compiled: Optional[Any] = None
        self.eval()  # nn.Module starts in training mode; this is inference only
        if backend == "openvino":
            self._compiled = self._compile(num_threads)

    def _compile(self, num_threads: int) -> Any:
        import openvino as ov

        layers = len(self.original.layers)
        embed = self.original.layers[0].linear1.in_features
        head_dim = embed // self.heads
        example = (
            torch.zeros(1, embed),
            torch.zeros(layers, self.heads, 3, head_dim),
            torch.zeros(layers, self.heads, 3, head_dim),
            torch.zeros(layers, self.heads, 784, head_dim),
            torch.zeros(layers, self.heads, 784, head_dim),
        )
        # torch 2.16 has no torch.jit.trace; OpenVINO converts a torch.export
        # program instead. T (earlier tags) and S (memory) are dynamic.
        past = torch.export.Dim("past", min=0, max=4096)
        src = torch.export.Dim("src", min=1, max=16384)
        with torch.no_grad():
            exported = torch.export.export(
                self.step,
                example,
                dynamic_shapes=(None, {2: past}, {2: past}, {2: src}, {2: src}),
            )
            model = ov.convert_model(exported)
        config = {
            "PERFORMANCE_HINT": "LATENCY",
            "INFERENCE_PRECISION_HINT": "f32",
            "INFERENCE_NUM_THREADS": num_threads,
        }
        return ov.Core().compile_model(model, "CPU", config)

    def forward(
        self,
        tgt: Tensor,
        memory: Optional[Tensor] = None,
        cache: Optional[_State] = None,
        memory_mask: Optional[Tensor] = None,
        tgt_key_padding_mask: Optional[Tensor] = None,
        memory_key_padding_mask: Optional[Tensor] = None,
    ) -> tuple[Tensor, _State]:
        if self.training or memory is None or memory.shape[1] != 1:
            return self.original(tgt, memory, cache, memory_mask, tgt_key_padding_mask)
        layers = len(self.original.layers)
        embed = tgt.shape[-1]
        head_dim = embed // self.heads
        if cache is None:
            mem_k, mem_v = memory_kv(self.original.layers, self.heads, memory)
            empty = torch.zeros(layers, self.heads, 0, head_dim)
            if self._compiled is not None:
                cache = _State(
                    mem_k.numpy(), mem_v.numpy(), empty.numpy(), empty.numpy()
                )
            else:
                cache = _State(mem_k, mem_v, empty, empty)
        x = tgt[-1, :, :]  # (1, E): newest tag
        if self._compiled is not None:
            import numpy as np

            res = self._compiled(
                [x.numpy(), cache.past_k, cache.past_v, cache.mem_k, cache.mem_v]
            )
            h = torch.from_numpy(np.array(res[0]))
            cache.past_k = np.concatenate([cache.past_k, res[1]], axis=2)
            cache.past_v = np.concatenate([cache.past_v, res[2]], axis=2)
        else:
            h, new_k, new_v = self.step(x, cache.past_k, cache.past_v, cache.mem_k, cache.mem_v)
            cache.past_k = torch.cat([cache.past_k, new_k], dim=2)
            cache.past_v = torch.cat([cache.past_v, new_v], dim=2)
        return h.view(1, 1, embed), cache


def install(model: Any, backend: str, num_threads: int = 4) -> None:
    """Replace model._tag_transformer._decoder (TableModel04_rs) with the cached decoder."""
    tag = model._tag_transformer
    if isinstance(tag._decoder, CachedTagDecoder):
        return
    tag._decoder = CachedTagDecoder(tag._decoder, tag._n_heads, backend, num_threads)
