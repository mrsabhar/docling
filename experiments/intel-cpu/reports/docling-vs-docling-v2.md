# Docling vs "Docling v2": what the names mean

"Docling v2" is used for three different things. This study uses the
meaning in **bold**.

| Name | What it is | Status (upstream `main`, Dec 2026) |
|---|---|---|
| Docling v1 / v2 (library) | Major versions of the Python package. v2 (Oct 2024) introduced `DoclingDocument`, multi-format input and the `DocumentConverter` API. | The current package is v2 (`docling` / `docling-slim` 2.159). v1 is not maintained. Every result in this study uses v2. |
| **Docling standard pipeline** | Parse the PDF, then run three task models: Heron layout detection (RT-DETRv2), TableFormer (table structure), RapidOCR (only bitmap regions). Reading order and assembly are rule-based. | Default (`--pipeline standard`). Deterministic, works on any CPU, models are small (Heron 42M, TableFormer about 50M parameters). |
| **Granite Docling v2 (VLM pipeline)** | One vision-language model reads each page image and writes the whole page as text with structure (DocLang). `ibm-granite/granite-docling-v2-500m` (577M parameters, coarse and fine image paths) and `ibm-granite/granite-docling-v2-2b` (2.7B). Successor of `granite-docling-258M` (2025). | `--pipeline vlm` (default preset `granite_docling_v2_500m`) or `--vlm-model granite_docling_v2_2b`. Engines: Transformers (needs transformers >= 5.23), MLX (Apple), vLLM, API. |

## How they differ for CPU work

| Property | Standard pipeline | Granite Docling v2 |
|---|---|---|
| Work per page | 1 layout forward pass + 1 TableFormer pass per table + OCR on bitmaps | Vision encoder over 1-55 image tiles, then token-by-token decoding (hundreds to thousands of tokens) |
| Main cost | Convolution / transformer forward passes (compute-bound) | Autoregressive decode (memory-bandwidth-bound per token) |
| Typical CPU time | About 1 s per page (layout) plus tables | Tens of seconds per page or more (see Study 1 measurements) |
| Determinism | Same output on the same input | Greedy decoding; output can change with dtype and kernel numerics |
| Default dtype | FP32 | BF16 in the Transformers preset. On CPUs without AMX / AVX-512 BF16 (for example Panther Lake) BF16 matrix math is emulated and slow; set `torch_dtype="float32"` |
| OpenVINO today | RapidOCR backend `openvino` upstream; layout engine `openvino` on this study branch | No standard path: optimum-intel 2.4.1 has no `granite_docling` exporter and supports only transformers < 5.16 |

## Recent Granite and Docling model releases (Hugging Face, checked 2026-12-26)

| Date | Model | Relevance |
|---|---|---|
| 2026-11-23 / 11-26 | `ibm-granite/granite-docling-v2-2b` (+ `-mlx`) | Granite Docling v2, 2.7B |
| 2026-07-24 (updated later) / 11-26 | `ibm-granite/granite-docling-v2-500m` (+ `-mlx`) | Granite Docling v2, 577M, default VLM preset |
| 2026-12-14 | `ibm-granite/granite-switch-4.2-preview` | Text LLM, not a document model |
| 2026-10-14 / 12-01 | `ibm-granite/granite-vision-5.0-4b` (+ GGUF) | General vision LLM; Docling uses Granite Vision for table and chart options |
| 2026-10-30 | `ibm-granite/granite-embedding-748m-vision-r2` | Visual document retrieval, not conversion |
| 2026-12-08 / 12-02 | `docling-project/docling-form-field-detector` / `-classifier` | Form fields |
| 2026-02-09 | `docling-project/docling-layout-heron-onnx` | ONNX export of the default layout model; used by the ONNX Runtime and OpenVINO layout engines |
| 2026-01-20 | `docling-project/TableFormerV2` | Second-generation table model (`--table-structure-engine docling_tableformer_v2`) |
