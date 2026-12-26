# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 22.56 | 18.69 | 18.80 | 0.86 | 2906 | 2918 |
| 2206.01062 | off | 9 | 27.59 | 21.22 | 21.35 | 0.42 | 2443 | 2442 |
| multi_page | off | 5 | 8.76 | 2.23 | 2.35 | 2.25 | 1960 | 1959 |
| nemotron_multipage | off | 4 | 8.36 | 1.95 | 1.95 | 2.05 | 2155 | 2195 |
| newspaper-00 | off | 1 | 7.40 | 0.78 | 0.85 | 1.28 | 1650 | 1650 |
| normal_4pages | off | 4 | 9.39 | 2.84 | 2.97 | 1.41 | 2024 | 2025 |
| ocr_test | off | 1 | 6.82 | 0.61 | 0.63 | 1.63 | 1650 | 1651 |
| redp5110_sampled | off | 18 | 29.08 | 22.42 | 22.70 | 0.80 | 2364 | 2365 |
| table_misidentified_as_form | off | 1 | 9.95 | 2.73 | 2.94 | 0.37 | 1683 | 1682 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.77 | 11.45 | 0.13 | 0.00 | 15.65 | 0.01 | 0.07 | 0.07 | 18.67 | 18.69 |
| 2206.01062 | off | 0.77 | 5.53 | 0.08 | 0.00 | 18.46 | 0.00 | 0.05 | 0.05 | 21.20 | 21.22 |
| multi_page | off | 0.07 | 2.15 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 | 2.22 | 2.23 |
| nemotron_multipage | off | 0.01 | 1.78 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.93 | 1.95 |
| newspaper-00 | off | 0.03 | 0.56 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.77 | 0.78 |
| normal_4pages | off | 0.05 | 1.85 | 0.02 | 0.00 | 0.78 | 0.00 | 0.03 | 0.03 | 2.84 | 2.84 |
| ocr_test | off | 0.00 | 0.48 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | 0.61 |
| redp5110_sampled | off | 0.36 | 12.18 | 0.09 | 0.00 | 19.36 | 0.00 | 0.05 | 0.05 | 22.41 | 22.42 |
| table_misidentified_as_form | off | 0.01 | 0.56 | 0.01 | 0.00 | 2.06 | 0.00 | 0.02 | 0.02 | 2.72 | 2.73 |

## Corpus rollup

- OCR off: 59 pages, 0.80 pages/s (sum of warm medians 73.5 s). Stage share: table 59%, layout 38%, parse 2%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
