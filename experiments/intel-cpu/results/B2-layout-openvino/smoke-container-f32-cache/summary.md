# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 8.81 | 2.38 | 2.55 | 1.68 | 2237 | 2238 |
| ocr_test | off | 1 | 6.71 | 0.45 | 0.52 | 2.22 | 1739 | 1749 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.04 | 1.40 | 0.02 | 0.00 | 0.79 | 0.00 | 0.02 | 0.02 | 2.37 | 2.38 |
| ocr_test | off | 0.00 | 0.35 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.44 | 0.45 |

## Corpus rollup

- OCR off: 5 pages, 1.76 pages/s (sum of warm medians 2.8 s). Stage share: layout 66%, table 30%, parse 2%, layout_postprocess 1%, doc_assemble 1%, page_assemble 0%, ocr 0%.
