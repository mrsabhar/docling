"""Granite Docling v2 (VLM pipeline) CPU timing, one page range per document.

    python vlm_bench.py --out <dir> [--preset granite_docling_v2_500m]
        [--dtype bfloat16|float32] [--num-threads N] [--pages 1-1]
        [--docs 2206.01062 normal_4pages] [--runs 1]

One process per call; the first conversion includes model load (cold), the
following ones are warm. Output markdown of the last run is saved, so
different dtypes and engines can be compared with correctness.py-style diffs.
"""

from __future__ import annotations

import time

_T0 = time.perf_counter()

import argparse  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

from common import CORPUS_FILE, REPO_ROOT, load_json, thread_env  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--preset", default="granite_docling_v2_500m")
    parser.add_argument("--dtype", default="bfloat16", choices=["bfloat16", "float32"])
    parser.add_argument("--num-threads", type=int, default=4)
    parser.add_argument("--pages", default="1-1", help="page range, e.g. 1-2")
    parser.add_argument("--docs", nargs="*", default=["2206.01062"])
    parser.add_argument("--runs", type=int, default=1, help="warm runs after cold")
    args = parser.parse_args()

    import psutil
    import torch

    from docling.datamodel.accelerator_options import AcceleratorOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import VlmConvertOptions, VlmPipelineOptions
    from docling.datamodel.settings import settings
    from docling.datamodel.vlm_engine_options import TransformersVlmEngineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.pipeline.vlm_pipeline import VlmPipeline

    settings.debug.profile_pipeline_timings = True
    t_import = time.perf_counter()
    vlm_options = VlmConvertOptions.from_preset(
        args.preset,
        engine_options=TransformersVlmEngineOptions(torch_dtype=args.dtype),
    )
    pipeline_options = VlmPipelineOptions(
        vlm_options=vlm_options,
        accelerator_options=AcceleratorOptions(device="cpu", num_threads=args.num_threads),
    )
    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(
                pipeline_cls=VlmPipeline, pipeline_options=pipeline_options
            )
        }
    )
    lo, hi = (int(x) for x in args.pages.split("-"))
    corpus = {d["id"]: d for d in load_json(CORPUS_FILE)["documents"]}
    proc = psutil.Process()
    results = []
    args.out.mkdir(parents=True, exist_ok=True)
    for doc_id in args.docs:
        source = REPO_ROOT / corpus[doc_id]["path"]
        runs = []
        for i in range(1 + args.runs):
            start = time.perf_counter()
            res = converter.convert(source, page_range=(lo, hi), raises_on_error=False)
            wall = time.perf_counter() - start
            runs.append(
                {
                    "kind": "cold" if i == 0 else "warm",
                    "wall_s": wall,
                    "pages": len(res.pages),
                    "status": str(res.status.value),
                    "timings": {
                        k: float(sum(v.times)) for k, v in res.timings.items()
                    },
                    "rss_mib": proc.memory_info().rss / 2**20,
                }
            )
            print(doc_id, runs[-1]["kind"], f"{wall:.1f}s", flush=True)
        md = res.document.export_to_markdown()
        stem = f"{doc_id}.p{lo}-{hi}.{args.preset}.{args.dtype}"
        (args.out / f"{stem}.md").write_text(md, encoding="utf-8")
        results.append({"doc_id": doc_id, "runs": runs, "md": f"{stem}.md"})

    report = {
        "preset": args.preset,
        "dtype": args.dtype,
        "num_threads": args.num_threads,
        "torch": torch.__version__,
        "torch_threads": torch.get_num_threads(),
        "cpu_capability": torch.backends.cpu.get_cpu_capability(),
        "import_s": t_import - _T0,
        "pages": args.pages,
        "thread_env": thread_env(),
        "documents": results,
        "python": sys.version,
    }
    out = args.out / f"vlm-{args.preset}-{args.dtype}-t{args.num_threads}.json"
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
