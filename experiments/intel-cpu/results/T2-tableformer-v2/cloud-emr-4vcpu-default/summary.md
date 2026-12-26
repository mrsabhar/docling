# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 22.38 | 15.95 | 16.41 | 1.00 | 3100 | 3102 |
| 2206.01062 | off | 9 | 23.70 | 17.08 | 17.16 | 0.53 | 2599 | 2606 |
| multi_page | off | 5 | 10.01 | 3.66 | 3.81 | 1.37 | 2025 | 2030 |
| nemotron_multipage | off | 4 | 9.19 | 2.67 | 2.81 | 1.50 | 2190 | 2196 |
| newspaper-00 | off | 1 | 7.54 | 0.81 | 0.83 | 1.23 | 1560 | 1570 |
| normal_4pages | off | 4 | 14.78 | 3.78 | 4.16 | 1.06 | 2106 | 2107 |
| ocr_test | off | 1 | 7.23 | 0.78 | 0.79 | 1.27 | 1594 | 1595 |
| redp5110_sampled | off | 18 | 32.68 | 27.05 | 27.28 | 0.67 | 2606 | 2610 |
| table_misidentified_as_form | off | 1 | 9.05 | 2.35 | 2.37 | 0.43 | 1661 | 1662 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.40 | 14.19 | 0.13 | 0.00 | 10.37 | 0.01 | 0.06 | 0.06 | 15.93 | 15.95 |
| 2206.01062 | off | 0.23 | 8.26 | 0.11 | 0.00 | 15.87 | 0.00 | 0.05 | 0.06 | 17.07 | 17.08 |
| multi_page | off | 0.05 | 3.57 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 3.65 | 3.66 |
| nemotron_multipage | off | 0.01 | 2.55 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.66 | 2.67 |
| newspaper-00 | off | 0.03 | 0.58 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.80 | 0.81 |
| normal_4pages | off | 0.04 | 3.00 | 0.02 | 0.00 | 0.62 | 0.00 | 0.03 | 0.03 | 3.77 | 3.78 |
| ocr_test | off | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.78 | 0.78 |
| redp5110_sampled | off | 0.23 | 15.50 | 0.13 | 0.00 | 19.44 | 0.00 | 0.05 | 0.05 | 27.04 | 27.05 |
| table_misidentified_as_form | off | 0.01 | 0.65 | 0.01 | 0.00 | 1.58 | 0.00 | 0.02 | 0.02 | 2.34 | 2.35 |

## Corpus rollup

- OCR off: 59 pages, 0.80 pages/s (sum of warm medians 74.1 s). Stage share: layout 50%, table 49%, parse 1%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
