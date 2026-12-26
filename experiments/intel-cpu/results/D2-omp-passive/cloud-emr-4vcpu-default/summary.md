# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 26.97 | 20.98 | 20.99 | 0.76 | 3142 | 3156 |
| 2206.01062 | off | 9 | 30.92 | 23.56 | 23.84 | 0.38 | 2616 | 2627 |
| multi_page | off | 5 | 10.09 | 3.53 | 3.58 | 1.42 | 2136 | 2148 |
| nemotron_multipage | off | 4 | 10.41 | 3.60 | 3.64 | 1.11 | 2213 | 2214 |
| newspaper-00 | off | 1 | 8.42 | 0.97 | 1.29 | 1.04 | 1693 | 1693 |
| normal_4pages | off | 4 | 10.54 | 3.94 | 4.01 | 1.02 | 2111 | 2123 |
| ocr_test | off | 1 | 7.42 | 0.83 | 0.87 | 1.21 | 1691 | 1691 |
| redp5110_sampled | off | 18 | 37.24 | 25.58 | 26.84 | 0.70 | 2589 | 2593 |
| table_misidentified_as_form | off | 1 | 9.67 | 3.29 | 3.32 | 0.30 | 1653 | 1653 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.56 | 15.33 | 0.14 | 0.00 | 14.13 | 0.01 | 0.07 | 0.08 | 20.96 | 20.98 |
| 2206.01062 | off | 0.54 | 8.91 | 0.10 | 0.00 | 21.33 | 0.00 | 0.04 | 0.04 | 23.55 | 23.56 |
| multi_page | off | 0.04 | 3.46 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 3.52 | 3.53 |
| nemotron_multipage | off | 0.01 | 3.47 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.59 | 3.60 |
| newspaper-00 | off | 0.03 | 0.75 | 0.02 | 0.00 | 0.00 | 0.00 | 0.03 | 0.03 | 0.96 | 0.97 |
| normal_4pages | off | 0.04 | 2.84 | 0.02 | 0.00 | 0.84 | 0.00 | 0.03 | 0.03 | 3.93 | 3.94 |
| ocr_test | off | 0.00 | 0.72 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.82 | 0.83 |
| redp5110_sampled | off | 0.24 | 18.38 | 0.11 | 0.00 | 18.45 | 0.00 | 0.05 | 0.05 | 25.57 | 25.58 |
| table_misidentified_as_form | off | 0.01 | 0.82 | 0.01 | 0.00 | 2.39 | 0.00 | 0.02 | 0.02 | 3.28 | 3.29 |

## Corpus rollup

- OCR off: 59 pages, 0.68 pages/s (sum of warm medians 86.3 s). Stage share: table 50%, layout 48%, parse 1%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
