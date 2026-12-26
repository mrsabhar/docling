# Study 1: Faster Docling on Intel CPUs with the options you have today

Status: measured on one cloud VM. The numbers are a **functional reference
only**. Repeat them on your own hardware with the test kit (`kit/README.md`)
before you publish a claim.

Measurement system: cloud VM, Intel Xeon (Emerald Rapids class), 4 vCPU,
15 GiB RAM, Linux. torch 2.16.0, onnxruntime 1.32.0, OpenVINO 2026.5.1,
docling-slim 2.159.2 plus the OpenVINO layout engine of branch
`intel-cpu-study`. Corpus: 9 PDFs, 59 pages (`config/corpus.json`), cold run,
1 warmup, 5 (baseline, combined) or 3 (variants) measured runs per document,
each document in a new process.

## 1. Where the time goes (baseline)

| Mode | Corpus warm time | Pages/s | Largest stages |
|---|---:|---:|---|
| OCR off | 83.4 s | 0.71 | layout (Heron), TableFormer |
| OCR on | 157.3 s | 0.38 | OCR on bitmap pages, then layout and TableFormer |

- Heron layout: 42.8 M parameters, 137.5 GFLOP per page.
- TableFormer v1: 52.6 M parameters. Its cost grows with the number and size of tables (59 to 1130 GFLOP per table in this corpus).
- Both models reach only 20-43 % of the measured FP32 matrix-multiply peak of the CPU (514 GFLOP/s on 4 threads). They are compute-bound (more than 10 FLOP per byte), so faster kernels help directly.

## 2. Results

Speed-up = baseline warm time / variant warm time, summed over the corpus.
A repeat of the baseline settings changed the corpus time by 6 %, so treat
results below about 1.1x as noise.

| Variant | OCR | Speed-up | Layout | Table | OCR stage | Markdown identical to baseline |
|---|---|---:|---:|---:|---:|---|
| Layout on ONNX Runtime | off | 1.14x | 1.48x | - | - | 9/9 |
| **Layout on OpenVINO, FP32** | off | **1.27x** | **1.77x** | - | - | **9/9** |
| Layout on OpenVINO, FP32, model cache | off | 1.24x | 1.75x | - | - | 9/9 |
| Layout on OpenVINO, BF16 (AMX CPUs only) | off | 1.75x | 4.55x | - | - | 3/9 |
| **RapidOCR on OpenVINO** | on | **1.33x** | - | - | **2.21x** | 7/9 (small OCR text changes) |
| TableFormer fast mode | off | 1.36x | - | 1.62x | - | 4/9 (table changes) |
| TableFormer v2 | off | 1.13x | - | 1.26x | - | 4/9 (different model) |
| num_threads = physical cores (= 4 here) | off | 1.06x | | | | 9/9 (noise check) |
| OMP_WAIT_POLICY=PASSIVE | off | 0.97x | | | | 9/9 |
| **Combined: OpenVINO layout FP32 + OpenVINO OCR + cache** | off | **1.25x** | 1.80x | | | **9/9** |
| **Combined** | on | **1.79x** | 2.13x | | 2.29x | 7/9 (OCR text) |

Cold start (new process, first document) fell from 16.5 s to 14.3 s (OCR
off) and from 26.8 s to 18.7 s (OCR on) with the combined path. Peak memory
rose from 4.3 GiB to 5.6 GiB with OCR on, because two inference runtimes are
loaded.

Correctness: the baseline matches the repository ground truth on all 7
documents that have it. The FP32 layout engines give byte-identical
Markdown on all 9 documents. OpenVINO OCR changes a few characters in 2 of
9 documents (for example `4H4.0` became `4H.0`), with line similarity 0.99
and 0.94.

## 3. How to use the optimized path

### OCR on OpenVINO (upstream Docling, no code change)

```bash
uv pip install "docling[rapidocr]" openvino
docling --ocr-engine rapidocr --ocr-option backend=openvino document.pdf
```

```python
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, RapidOcrOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

opts = PdfPipelineOptions()
opts.ocr_options = RapidOcrOptions(backend="openvino")
converter = DocumentConverter(
    format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)}
)
```

### Layout on ONNX Runtime (upstream Docling)

```python
from docling.datamodel.object_detection_engine_options import (
    OnnxRuntimeObjectDetectionEngineOptions,
)
from docling.datamodel.pipeline_options import LayoutObjectDetectionOptions

opts.layout_options = LayoutObjectDetectionOptions.from_preset(
    "layout_heron_default", engine_options=OnnxRuntimeObjectDetectionEngineOptions()
)
```

This downloads `docling-project/docling-layout-heron-onnx`.

### Layout on OpenVINO (branch `intel-cpu-study`, not yet upstream)

```python
from pathlib import Path

from docling.datamodel.object_detection_engine_options import (
    OpenVinoObjectDetectionEngineOptions,
)

opts.layout_options = LayoutObjectDetectionOptions.from_preset(
    "layout_heron_default",
    engine_options=OpenVinoObjectDetectionEngineOptions(
        inference_precision="f32",  # default; same output on every CPU
        cache_dir=Path.home() / ".cache" / "docling-ov",  # faster cold start
    ),
)
```

The OpenVINO layout engine is limited to Intel CPUs
(`intel_cpu_only=True`, the default). On an AMD or ARM CPU the same request
runs on ONNX Runtime with the same ONNX model, so other machines keep the
upstream behavior. Set `intel_cpu_only=False` to use OpenVINO on any CPU.
The default layout engine (`transformers`) does not change on any machine.

`inference_precision=None` lets OpenVINO choose. On CPUs with AMX or
AVX-512 BF16 (Xeon Sapphire Rapids and later) it chooses BF16: 4.5x faster
layout here, but 6 of 9 documents gave different Markdown. Use it only after
an accuracy check on your own documents. Client CPUs such as Panther Lake
have no AMX and no AVX-512, so they run FP32.

### Options that trade quality for speed

- `--table-mode fast` (`TableStructureOptions(mode=TableFormerMode.FAST)`): 1.6x faster tables, different table structure.
- `--no-ocr` when the PDFs have a text layer and no scanned content.

## 4. Notes for hybrid client CPUs (Panther Lake, Lunar Lake, Arrow Lake)

- The cloud VM has no E-cores, so these points are not measured yet. The kit measures them (`D1-threads/pcores-pinned`, `D2-omp-passive`).
- Docling runs layout, TableFormer and OCR in parallel threads, and each uses `num_threads` (default 4) intra-op threads. Too many threads oversubscribe the P-cores and push work onto E-cores and LP E-cores.
- OpenVINO's `LATENCY` hint uses P-cores first. PyTorch and ONNX Runtime do not know core types.
- Run benchmarks on AC power, in the best-performance power mode, with an idle system. Report the power mode with the numbers.

## 5. Blog draft (public information + these measurements)

> **Title: Up to 1.8x faster document conversion on Intel CPUs with Docling and OpenVINO**
>
> Docling turns PDFs into structured documents with three small vision models:
> a layout detector (RT-DETRv2 "Heron"), a table-structure model (TableFormer)
> and OCR (RapidOCR / PP-OCR). On CPU these models decide almost all of the
> conversion time.
>
> We moved two of them to OpenVINO. RapidOCR already supports an OpenVINO
> backend, so one option (`backend="openvino"`) is enough. For layout we added
> an OpenVINO engine that runs the published ONNX export of Heron.
>
> On a 4-vCPU cloud Xeon the combined path converted our 59-page test corpus
> 1.25x faster without OCR and 1.79x faster with OCR. Layout ran 1.8-2.1x
> faster, OCR 2.3x faster. The Markdown output stayed byte-identical without
> OCR; with OCR, 2 of 9 documents changed by a few characters.
>
> Why it helps: a roofline analysis shows the PyTorch path reached only
> 26-43 % of the CPU's FP32 peak. OpenVINO fuses operations and selects
> CPU-specific kernels, so the same FLOPs take less time.
>
> What it does not do: it does not change TableFormer, which now limits
> documents with many tables. That is the next target.
>
> Try it: (link to the kit). Measure on your own hardware; our cloud numbers
> are a functional reference, not a client-CPU result.

Before you publish: replace the cloud numbers with numbers from the target
systems, state the power mode and the software versions, and get the
OpenVINO layout engine merged upstream (or say clearly that it is a branch).
