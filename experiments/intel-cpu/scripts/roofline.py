"""Roofline data for the Docling PDF pipeline on the current CPU.

Measures, on this machine:
  1. peak FP32 matmul throughput (torch.mm, all threads) -> compute roof
  2. memory copy bandwidth (torch copy of a large tensor) -> memory roof
  3. FLOPs per layout call (Heron, torch) and per table call (TableFormer),
     counted with torch.utils.flop_counter on one real conversion per document

Then combines the FLOPs with stage times from a benchmark summary to give
achieved GFLOP/s per stage and the share of the compute roof.

    python roofline.py --out <dir> [--summary <results dir>/summary.json]

Run it alone on the machine: other load lowers the measured roofs.
FLOP counting covers torch operators only (Heron in the Transformers engine,
TableFormer). ONNX Runtime / OpenVINO / RapidOCR work is not counted.
"""

from __future__ import annotations

import argparse
import json
import platform
import time
from pathlib import Path
from typing import Any

from common import CORPUS_FILE, REPO_ROOT, load_json, write_json


def best_of(fn, repeats: int) -> float:
    best = float("inf")
    for _ in range(repeats):
        start = time.perf_counter()
        fn()
        best = min(best, time.perf_counter() - start)
    return best


def peak_matmul(threads: int, dtype_name: str, n: int = 4096) -> float:
    import torch

    torch.set_num_threads(threads)
    dtype = getattr(torch, dtype_name)
    a = torch.randn(n, n, dtype=torch.float32).to(dtype)
    b = torch.randn(n, n, dtype=torch.float32).to(dtype)
    for _ in range(2):
        torch.mm(a, b)
    seconds = best_of(lambda: torch.mm(a, b), 5)
    return 2 * n**3 / seconds / 1e9


def copy_bandwidth(threads: int, gib: float = 1.0) -> float:
    import torch

    torch.set_num_threads(threads)
    numel = int(gib * 2**30 / 4)
    src = torch.ones(numel, dtype=torch.float32)
    dst = torch.empty_like(src)
    dst.copy_(src)
    seconds = best_of(lambda: dst.copy_(src), 5)
    # read + write
    return 2 * numel * 4 / seconds / 1e9


class FlopMeter:
    """Wrap a callable so each call counts its torch FLOPs (thread-local mode)."""

    def __init__(self, fn) -> None:
        self.fn = fn
        self.calls = 0
        self.flops = 0
        self.seconds = 0.0

    def __call__(self, *args, **kwargs):
        from torch.utils.flop_counter import FlopCounterMode

        with FlopCounterMode(display=False) as counter:
            start = time.perf_counter()
            out = self.fn(*args, **kwargs)
            self.seconds += time.perf_counter() - start
        self.calls += 1
        self.flops += counter.get_total_flops()
        return out


def count_model_flops(docs: list[dict[str, Any]], threads: int) -> dict[str, Any]:
    from docling.datamodel.accelerator_options import AcceleratorOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions(
        accelerator_options=AcceleratorOptions(device="cpu", num_threads=threads)
    )
    opts.do_ocr = False
    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)}
    )
    converter.initialize_pipeline(InputFormat.PDF)
    pipeline = converter._get_pipeline(InputFormat.PDF)  # experiment-only access
    layout = FlopMeter(pipeline.layout_model.engine.predict_batch)
    pipeline.layout_model.engine.predict_batch = layout
    table = FlopMeter(pipeline.table_model.tf_predictor.multi_table_predict)
    pipeline.table_model.tf_predictor.multi_table_predict = table

    params = {
        "layout_params_m": sum(
            p.numel() for p in pipeline.layout_model.engine._model.parameters()
        )
        / 1e6,
        "table_params_m": sum(
            p.numel() for p in pipeline.table_model.tf_predictor._model.parameters()
        )
        / 1e6,
    }
    print(params, flush=True)
    per_doc: dict[str, Any] = {"_params": params}
    for doc in docs:
        before = (layout.calls, layout.flops, table.calls, table.flops)
        result = converter.convert(REPO_ROOT / doc["path"])
        per_doc[doc["id"]] = {
            "pages": len(result.pages),
            "tables": len(result.document.tables),
            "layout_calls": layout.calls - before[0],
            "layout_gflop": (layout.flops - before[1]) / 1e9,
            "table_calls": table.calls - before[2],
            "table_gflop": (table.flops - before[3]) / 1e9,
        }
        print(doc["id"], per_doc[doc["id"]], flush=True)
    return per_doc


def combine(flops: dict[str, Any], summary: dict[str, Any], peak: float) -> list[dict]:
    rows = []
    for row in summary["documents"]:
        if (
            row["ocr"] != "off"
            or row["doc_id"] not in flops
            or row["doc_id"] == "_params"
        ):
            continue
        f = flops[row["doc_id"]]
        for stage, gflop in (
            ("layout", f["layout_gflop"]),
            ("table", f["table_gflop"]),
        ):
            seconds = row["stages_s"][stage]
            if gflop <= 0 or seconds <= 0:
                continue
            achieved = gflop / seconds
            rows.append(
                {
                    "doc_id": row["doc_id"],
                    "stage": stage,
                    "gflop": gflop,
                    "stage_s": seconds,
                    "achieved_gflops": achieved,
                    "share_of_fp32_peak": achieved / peak,
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--summary", type=Path)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--docs", nargs="*")
    args = parser.parse_args()

    import torch

    roofs: dict[str, Any] = {
        "platform": platform.platform(),
        "threads": args.threads,
        "torch": torch.__version__,
        "cpu_capability": torch.backends.cpu.get_cpu_capability(),
        "fp32_matmul_gflops": peak_matmul(args.threads, "float32"),
        "fp32_matmul_gflops_1thread": peak_matmul(1, "float32"),
        "bf16_matmul_gflops": peak_matmul(args.threads, "bfloat16"),
        "copy_bandwidth_gbs": copy_bandwidth(args.threads),
    }
    roofs["ridge_flop_per_byte"] = (
        roofs["fp32_matmul_gflops"] / roofs["copy_bandwidth_gbs"]
    )
    print(json.dumps(roofs, indent=2), flush=True)

    docs = load_json(CORPUS_FILE)["documents"]
    if args.docs:
        docs = [d for d in docs if d["id"] in set(args.docs)]
    flops = count_model_flops(docs, args.threads)
    result: dict[str, Any] = {"roofs": roofs, "flops": flops}
    if args.summary is not None:
        result["achieved"] = combine(
            flops, load_json(args.summary), roofs["fp32_matmul_gflops"]
        )
    write_json(args.out / "roofline.json", result)
    print(f"wrote {args.out / 'roofline.json'}")


if __name__ == "__main__":
    main()
