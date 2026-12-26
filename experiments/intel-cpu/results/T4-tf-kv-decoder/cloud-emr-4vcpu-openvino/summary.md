# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 102.34 | 102.22 | 102.29 | 0.16 | 4102 | 4114 |
| 2206.01062 | off | 9 | 87.28 | 64.97 | 70.81 | 0.14 | 3373 | 3377 |
| multi_page | off | 5 | 12.88 | 4.24 | 4.36 | 1.18 | 2465 | 2473 |
| nemotron_multipage | off | 4 | 12.22 | 2.96 | 2.97 | 1.35 | 2650 | 2650 |
| newspaper-00 | off | 1 | 9.17 | 0.83 | 0.84 | 1.20 | 1949 | 1949 |
| normal_4pages | off | 4 | 28.38 | 20.12 | 21.37 | 0.20 | 2628 | 2634 |
| ocr_test | off | 1 | 9.19 | 0.64 | 0.65 | 1.55 | 1894 | 1894 |
| redp5110_sampled | off | 18 | 105.01 | 88.67 | 92.79 | 0.20 | 3508 | 3508 |
| table_misidentified_as_form | off | 1 | 40.72 | 29.20 | 29.33 | 0.03 | 2071 | 2095 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.72 | 14.40 | 0.10 | 0.00 | 98.94 | 0.01 | 0.07 | 0.07 | 102.20 | 102.22 |
| 2206.01062 | off | 0.50 | 7.96 | 0.11 | 0.00 | 63.60 | 0.00 | 0.05 | 0.05 | 64.96 | 64.97 |
| multi_page | off | 0.04 | 4.15 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 4.23 | 4.24 |
| nemotron_multipage | off | 0.01 | 2.85 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.95 | 2.96 |
| newspaper-00 | off | 0.03 | 0.59 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.83 | 0.83 |
| normal_4pages | off | 0.05 | 3.02 | 0.03 | 0.00 | 17.07 | 0.00 | 0.03 | 0.03 | 20.11 | 20.12 |
| ocr_test | off | 0.00 | 0.55 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.64 | 0.64 |
| redp5110_sampled | off | 0.27 | 13.25 | 0.08 | 0.00 | 85.52 | 0.00 | 0.05 | 0.05 | 88.66 | 88.67 |
| table_misidentified_as_form | off | 0.01 | 0.55 | 0.01 | 0.00 | 28.56 | 0.00 | 0.02 | 0.02 | 29.19 | 29.20 |

## Corpus rollup

- OCR off: 59 pages, 0.19 pages/s (sum of warm medians 313.9 s). Stage share: table 86%, layout 14%, parse 0%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
