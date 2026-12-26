# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 8.85 | 3.17 | 3.31 | 1.26 | 2171 | 2170 |
| ocr_test | off | 1 | 7.23 | 0.61 | 0.74 | 1.65 | 1655 | 1658 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.06 | 2.29 | 0.02 | 0.00 | 0.91 | 0.00 | 0.03 | 0.03 | 3.16 | 3.17 |
| ocr_test | off | 0.00 | 0.50 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.59 | 0.61 |

## Corpus rollup

- OCR off: 5 pages, 1.32 pages/s (sum of warm medians 3.8 s). Stage share: layout 73%, table 24%, parse 2%, doc_assemble 1%, layout_postprocess 1%, page_assemble 0%, ocr 0%.
