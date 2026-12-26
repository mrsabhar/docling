# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 26.75 | 20.17 | 20.18 | 0.79 | 3260 | 3278 |
| 2206.01062 | off | 9 | 24.07 | 15.63 | 16.15 | 0.58 | 2653 | 2658 |
| multi_page | off | 5 | 12.76 | 6.08 | 6.22 | 0.82 | 2123 | 2131 |
| nemotron_multipage | off | 4 | 11.41 | 4.97 | 5.09 | 0.81 | 2211 | 2210 |
| newspaper-00 | off | 1 | 8.50 | 1.21 | 1.46 | 0.83 | 1682 | 1682 |
| normal_4pages | off | 4 | 12.41 | 5.71 | 6.11 | 0.70 | 2022 | 2037 |
| ocr_test | off | 1 | 9.03 | 1.36 | 1.36 | 0.74 | 1660 | 1660 |
| redp5110_sampled | off | 18 | 30.12 | 21.64 | 21.71 | 0.83 | 2573 | 2592 |
| table_misidentified_as_form | off | 1 | 9.55 | 2.89 | 2.99 | 0.35 | 1654 | 1663 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.69 | 19.96 | 0.17 | 0.00 | 5.57 | 0.01 | 0.08 | 0.08 | 20.15 | 20.17 |
| 2206.01062 | off | 0.53 | 11.00 | 0.10 | 0.00 | 8.91 | 0.01 | 0.06 | 0.06 | 15.61 | 15.63 |
| multi_page | off | 0.05 | 5.99 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 6.07 | 6.08 |
| nemotron_multipage | off | 0.01 | 4.85 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 4.96 | 4.97 |
| newspaper-00 | off | 0.03 | 0.96 | 0.02 | 0.00 | 0.00 | 0.00 | 0.03 | 0.03 | 1.20 | 1.21 |
| normal_4pages | off | 0.05 | 4.85 | 0.03 | 0.00 | 0.73 | 0.00 | 0.03 | 0.03 | 5.70 | 5.71 |
| ocr_test | off | 0.00 | 1.26 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.34 | 1.36 |
| redp5110_sampled | off | 0.23 | 21.52 | 0.14 | 0.00 | 7.26 | 0.00 | 0.05 | 0.06 | 21.63 | 21.64 |
| table_misidentified_as_form | off | 0.01 | 0.95 | 0.01 | 0.00 | 1.84 | 0.00 | 0.02 | 0.02 | 2.88 | 2.89 |

## Corpus rollup

- OCR off: 59 pages, 0.74 pages/s (sum of warm medians 79.6 s). Stage share: layout 73%, table 25%, parse 2%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
