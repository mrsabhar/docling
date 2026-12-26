# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 29.18 | 20.09 | 21.02 | 0.80 | 3041 | 3043 |
| 2206.01062 | off | 9 | 30.99 | 24.15 | 25.24 | 0.37 | 2670 | 2676 |
| multi_page | off | 5 | 10.26 | 3.48 | 3.66 | 1.44 | 2163 | 2165 |
| nemotron_multipage | off | 4 | 9.32 | 3.15 | 3.40 | 1.27 | 2247 | 2252 |
| newspaper-00 | off | 1 | 7.39 | 0.85 | 1.17 | 1.18 | 1694 | 1695 |
| normal_4pages | off | 4 | 10.91 | 4.27 | 5.90 | 0.94 | 2028 | 2028 |
| ocr_test | off | 1 | 7.52 | 0.84 | 0.89 | 1.19 | 1667 | 1667 |
| redp5110_sampled | off | 18 | 32.80 | 23.52 | 23.80 | 0.77 | 2502 | 2502 |
| table_misidentified_as_form | off | 1 | 10.36 | 3.09 | 3.23 | 0.32 | 1631 | 1631 |
| 2203.01017v2 | on | 16 | 64.37 | 54.04 | 54.68 | 0.30 | 4307 | 4307 |
| 2206.01062 | on | 9 | 36.10 | 29.42 | 30.62 | 0.31 | 3579 | 3579 |
| multi_page | on | 5 | 11.48 | 3.51 | 3.94 | 1.42 | 2207 | 2207 |
| nemotron_multipage | on | 4 | 19.91 | 7.95 | 8.69 | 0.50 | 3124 | 3124 |
| newspaper-00 | on | 1 | 13.69 | 5.87 | 6.65 | 0.17 | 2065 | 2065 |
| normal_4pages | on | 4 | 20.12 | 10.33 | 10.42 | 0.39 | 2811 | 2811 |
| ocr_test | on | 1 | 9.48 | 2.03 | 2.12 | 0.49 | 2148 | 2148 |
| redp5110_sampled | on | 18 | 51.52 | 38.57 | 39.48 | 0.47 | 3736 | 3736 |
| table_misidentified_as_form | on | 1 | 14.43 | 5.59 | 5.88 | 0.18 | 2354 | 2354 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.68 | 16.48 | 0.13 | 0.00 | 16.24 | 0.01 | 0.07 | 0.07 | 20.07 | 20.09 |
| 2206.01062 | off | 0.26 | 9.18 | 0.10 | 0.00 | 21.62 | 0.00 | 0.04 | 0.04 | 24.14 | 24.15 |
| multi_page | off | 0.04 | 3.40 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 3.47 | 3.48 |
| nemotron_multipage | off | 0.01 | 3.03 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.14 | 3.15 |
| newspaper-00 | off | 0.03 | 0.63 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.84 | 0.85 |
| normal_4pages | off | 0.06 | 3.34 | 0.03 | 0.00 | 0.89 | 0.00 | 0.03 | 0.03 | 4.25 | 4.27 |
| ocr_test | off | 0.00 | 0.73 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.83 | 0.84 |
| redp5110_sampled | off | 0.23 | 16.57 | 0.10 | 0.00 | 19.43 | 0.00 | 0.05 | 0.05 | 23.50 | 23.52 |
| table_misidentified_as_form | off | 0.01 | 0.70 | 0.01 | 0.00 | 2.30 | 0.00 | 0.02 | 0.02 | 3.08 | 3.09 |
| 2203.01017v2 | on | 0.58 | 21.94 | 0.26 | 41.02 | 21.06 | 0.01 | 0.46 | 0.46 | 54.02 | 54.04 |
| 2206.01062 | on | 0.26 | 11.28 | 0.10 | 8.32 | 25.87 | 0.00 | 0.05 | 0.05 | 29.40 | 29.42 |
| multi_page | on | 0.04 | 3.42 | 0.01 | 0.03 | 0.00 | 0.00 | 0.01 | 0.01 | 3.51 | 3.51 |
| nemotron_multipage | on | 0.01 | 3.84 | 0.00 | 6.07 | 0.00 | 0.00 | 0.00 | 0.00 | 7.94 | 7.95 |
| newspaper-00 | on | 0.03 | 0.75 | 0.01 | 4.88 | 0.00 | 0.00 | 0.02 | 0.02 | 5.86 | 5.87 |
| normal_4pages | on | 0.05 | 3.32 | 0.02 | 7.19 | 0.81 | 0.00 | 0.03 | 0.03 | 10.31 | 10.33 |
| ocr_test | on | 0.00 | 0.67 | 0.00 | 1.24 | 0.00 | 0.00 | 0.00 | 0.00 | 2.02 | 2.03 |
| redp5110_sampled | on | 0.54 | 22.65 | 0.09 | 20.47 | 23.38 | 0.00 | 0.05 | 0.05 | 38.56 | 38.57 |
| table_misidentified_as_form | on | 0.01 | 0.62 | 0.01 | 2.89 | 1.98 | 0.00 | 0.02 | 0.02 | 5.58 | 5.59 |

## Corpus rollup

- OCR off: 59 pages, 0.71 pages/s (sum of warm medians 83.4 s). Stage share: table 52%, layout 46%, parse 1%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
- OCR on: 59 pages, 0.38 pages/s (sum of warm medians 157.3 s). Stage share: ocr 39%, table 31%, layout 29%, parse 1%, doc_assemble 0%, layout_postprocess 0%, page_assemble 0%.
