# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 8.22 | 2.28 | 2.47 | 1.75 | 2277 | 2277 |
| ocr_test | off | 1 | 6.86 | 0.44 | 0.45 | 2.29 | 1743 | 1749 |
| normal_4pages | on | 4 | 11.84 | 3.90 | 4.12 | 1.03 | 3609 | 3609 |
| ocr_test | on | 1 | 8.26 | 0.84 | 0.85 | 1.19 | 2692 | 2699 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.05 | 1.42 | 0.02 | 0.00 | 0.78 | 0.00 | 0.02 | 0.02 | 2.27 | 2.28 |
| ocr_test | off | 0.00 | 0.35 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.43 | 0.44 |
| normal_4pages | on | 0.04 | 1.98 | 0.02 | 2.50 | 0.84 | 0.00 | 0.03 | 0.03 | 3.89 | 3.90 |
| ocr_test | on | 0.00 | 0.34 | 0.00 | 0.39 | 0.00 | 0.00 | 0.00 | 0.00 | 0.83 | 0.84 |

## Corpus rollup

- OCR off: 5 pages, 1.84 pages/s (sum of warm medians 2.7 s). Stage share: layout 67%, table 30%, parse 2%, layout_postprocess 1%, doc_assemble 1%, page_assemble 0%, ocr 0%.
- OCR on: 5 pages, 1.06 pages/s (sum of warm medians 4.7 s). Stage share: ocr 47%, layout 38%, table 14%, parse 1%, doc_assemble 0%, layout_postprocess 0%, page_assemble 0%.
