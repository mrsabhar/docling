# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 10.05 | 3.34 | 3.56 | 1.20 | 2062 | 2062 |
| ocr_test | off | 1 | 6.84 | 0.66 | 0.68 | 1.52 | 1667 | 1667 |
| normal_4pages | on | 4 | 17.52 | 9.94 | 10.01 | 0.40 | 2619 | 2621 |
| ocr_test | on | 1 | 8.56 | 1.78 | 1.84 | 0.56 | 2197 | 2197 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.05 | 2.45 | 0.02 | 0.00 | 0.77 | 0.00 | 0.03 | 0.03 | 3.33 | 3.34 |
| ocr_test | off | 0.00 | 0.57 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.65 | 0.66 |
| normal_4pages | on | 0.04 | 3.84 | 0.02 | 7.21 | 0.81 | 0.00 | 0.03 | 0.03 | 9.92 | 9.94 |
| ocr_test | on | 0.00 | 0.55 | 0.00 | 1.12 | 0.00 | 0.00 | 0.00 | 0.00 | 1.76 | 1.78 |

## Corpus rollup

- OCR off: 5 pages, 1.25 pages/s (sum of warm medians 4.0 s). Stage share: layout 78%, table 20%, parse 1%, doc_assemble 1%, layout_postprocess 1%, page_assemble 0%, ocr 0%.
- OCR on: 5 pages, 0.43 pages/s (sum of warm medians 11.7 s). Stage share: ocr 61%, layout 32%, table 6%, parse 0%, doc_assemble 0%, layout_postprocess 0%, page_assemble 0%.
