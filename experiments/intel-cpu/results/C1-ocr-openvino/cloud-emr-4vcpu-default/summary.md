# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | on | 16 | 46.04 | 36.31 | 37.29 | 0.44 | 4960 | 4966 |
| 2206.01062 | on | 9 | 33.08 | 26.84 | 27.54 | 0.34 | 4203 | 4210 |
| multi_page | on | 5 | 12.50 | 4.45 | 4.47 | 1.12 | 2146 | 2153 |
| nemotron_multipage | on | 4 | 13.25 | 4.39 | 4.69 | 0.91 | 3548 | 3562 |
| newspaper-00 | on | 1 | 14.36 | 2.80 | 2.82 | 0.36 | 2817 | 2817 |
| normal_4pages | on | 4 | 14.04 | 6.15 | 6.32 | 0.65 | 3366 | 3368 |
| ocr_test | on | 1 | 8.91 | 1.21 | 1.34 | 0.83 | 2477 | 2485 |
| redp5110_sampled | on | 18 | 40.21 | 31.92 | 32.22 | 0.56 | 4332 | 4344 |
| table_misidentified_as_form | on | 1 | 13.03 | 4.56 | 5.05 | 0.22 | 2860 | 2869 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | on | 0.42 | 18.48 | 0.27 | 22.09 | 14.72 | 0.01 | 0.47 | 0.47 | 36.28 | 36.31 |
| 2206.01062 | on | 0.66 | 10.50 | 0.11 | 4.68 | 24.85 | 0.01 | 0.06 | 0.06 | 26.82 | 26.84 |
| multi_page | on | 0.04 | 4.36 | 0.02 | 0.03 | 0.00 | 0.00 | 0.02 | 0.02 | 4.45 | 4.45 |
| nemotron_multipage | on | 0.01 | 3.00 | 0.01 | 1.89 | 0.00 | 0.00 | 0.00 | 0.00 | 4.38 | 4.39 |
| newspaper-00 | on | 0.03 | 0.79 | 0.01 | 1.76 | 0.00 | 0.00 | 0.03 | 0.03 | 2.79 | 2.80 |
| normal_4pages | on | 0.05 | 3.45 | 0.02 | 2.08 | 0.91 | 0.00 | 0.03 | 0.03 | 6.14 | 6.15 |
| ocr_test | on | 0.00 | 0.69 | 0.00 | 0.39 | 0.00 | 0.00 | 0.00 | 0.00 | 1.20 | 1.21 |
| redp5110_sampled | on | 0.30 | 20.09 | 0.08 | 7.38 | 20.59 | 0.00 | 0.06 | 0.06 | 31.91 | 31.92 |
| table_misidentified_as_form | on | 0.01 | 0.85 | 0.01 | 1.38 | 2.22 | 0.00 | 0.02 | 0.02 | 4.55 | 4.56 |

## Corpus rollup

- OCR on: 59 pages, 0.50 pages/s (sum of warm medians 118.6 s). Stage share: table 37%, layout 37%, ocr 25%, parse 1%, doc_assemble 0%, layout_postprocess 0%, page_assemble 0%.
