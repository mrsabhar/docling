# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | on | 4 | 13.17 | 5.16 | 5.24 | 0.78 | 3374 | 3374 |
| ocr_test | on | 1 | 8.62 | 1.05 | 1.05 | 0.96 | 2477 | 2485 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | on | 0.04 | 2.57 | 0.02 | 2.01 | 0.80 | 0.00 | 0.03 | 0.03 | 5.15 | 5.16 |
| ocr_test | on | 0.00 | 0.55 | 0.00 | 0.38 | 0.00 | 0.00 | 0.00 | 0.00 | 1.04 | 1.05 |

## Corpus rollup

- OCR on: 5 pages, 0.81 pages/s (sum of warm medians 6.2 s). Stage share: layout 49%, ocr 37%, table 12%, parse 1%, doc_assemble 0%, layout_postprocess 0%, page_assemble 0%.
