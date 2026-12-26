"""Time the parts of TableFormer v1 inside a real Docling conversion.

    python tableformer_profile.py [--docs 2206.01062 redp5110_sampled] [--threads 4]

Wraps the sub-modules of TableModel04_rs with timers:
  resnet_encoder      image backbone (one call per table)
  tag_encoder         transformer encoder (one call per table)
  tag_decoder_step    one autoregressive decoder step (many per table)
  tag_fc              logits per step
  bbox_decoder        cell box head (one call per table)
The conversion runs with OCR off; the table stage is otherwise unchanged.
"""

from __future__ import annotations

import argparse
import json
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

from common import CORPUS_FILE, REPO_ROOT, load_json


def wrap(obj: Any, attr: str, name: str, acc: dict[str, list[float]]) -> None:
    import torch

    target = getattr(obj, attr)
    if isinstance(target, torch.nn.Module):
        # A child module cannot be replaced by a function; time its forward.
        obj, attr = target, "forward"
    original = getattr(obj, attr)

    def timed(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        out = original(*args, **kwargs)
        acc[name].append(time.perf_counter() - start)
        return out

    setattr(obj, attr, timed)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", nargs="*", default=["2206.01062", "redp5110_sampled"])
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--tf-cached-cross-attn", action="store_true")
    parser.add_argument("--tf-decoder", choices=["original", "torch-kv", "openvino"], default="original")
    args = parser.parse_args()

    if args.tf_cached_cross_attn:
        import tf_fast_decoder

        tf_fast_decoder.apply()
    from docling.datamodel.accelerator_options import AcceleratorOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions(
        accelerator_options=AcceleratorOptions(device="cpu", num_threads=args.threads)
    )
    opts.do_ocr = False
    opts.table_structure_options.do_cell_matching = True
    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)}
    )
    converter.initialize_pipeline(InputFormat.PDF)
    pipeline = converter._get_pipeline(InputFormat.PDF)
    model = pipeline.table_model.tf_predictor._model
    if args.tf_decoder != "original":
        import tf_openvino

        tf_openvino.install(model, args.tf_decoder, num_threads=args.threads)
    tag = model._tag_transformer

    acc: dict[str, list[float]] = defaultdict(list)
    wrap(model, "_encoder", "resnet_encoder", acc)
    wrap(tag, "_encoder", "tag_encoder", acc)
    wrap(tag, "_decoder", "tag_decoder_step", acc)
    wrap(tag, "_fc", "tag_fc", acc)
    wrap(model._bbox_decoder, "inference", "bbox_decoder", acc)
    wrap(model, "predict", "predict_total", acc)

    corpus = {d["id"]: d for d in load_json(CORPUS_FILE)["documents"]}
    # Warm up once so first-call costs do not count.
    converter.convert(REPO_ROOT / corpus[args.docs[0]]["path"])
    acc.clear()
    for doc_id in args.docs:
        converter.convert(REPO_ROOT / corpus[doc_id]["path"])

    total = sum(acc["predict_total"])
    report = {
        name: {
            "calls": len(times),
            "total_s": sum(times),
            "share_of_predict": sum(times) / total if total else None,
        }
        for name, times in acc.items()
    }
    report["_tables"] = len(acc["predict_total"])
    report["_steps_per_table"] = len(acc["tag_decoder_step"]) / max(1, len(acc["predict_total"]))
    print(json.dumps(report, indent=2))
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        name = "tableformer_profile" + ("-cached" if args.tf_cached_cross_attn else "")
        if args.tf_decoder != "original":
            name += f"-{args.tf_decoder}"
        (args.out / f"{name}.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
