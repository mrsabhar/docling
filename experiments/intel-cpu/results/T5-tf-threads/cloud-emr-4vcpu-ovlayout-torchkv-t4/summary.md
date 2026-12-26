# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 18.95 | 12.10 | 12.72 | 1.32 | 3382 | 3382 |
| 2206.01062 | off | 9 | 18.73 | 12.63 | 12.73 | 0.71 | 2858 | 2858 |
| multi_page | off | 5 | 9.93 | 1.96 | 2.51 | 2.54 | 2247 | 2247 |
| nemotron_multipage | off | 4 | 9.50 | 1.79 | 1.94 | 2.23 | 2397 | 2397 |
| newspaper-00 | off | 1 | 8.34 | 0.66 | 0.80 | 1.52 | 1776 | 1776 |
| normal_4pages | off | 4 | 14.22 | 2.63 | 2.78 | 1.52 | 2278 | 2290 |
| ocr_test | off | 1 | 7.73 | 0.63 | 0.64 | 1.59 | 1761 | 1775 |
| redp5110_sampled | off | 18 | 22.25 | 14.36 | 14.53 | 1.25 | 2777 | 2777 |
| table_misidentified_as_form | off | 1 | 9.78 | 2.31 | 2.40 | 0.43 | 1806 | 1806 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.80 | 10.14 | 0.14 | 0.00 | 9.34 | 0.01 | 0.07 | 0.07 | 12.08 | 12.10 |
| 2206.01062 | off | 0.56 | 5.14 | 0.12 | 0.00 | 10.67 | 0.00 | 0.05 | 0.05 | 12.61 | 12.63 |
| multi_page | off | 0.04 | 1.89 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | 1.96 | 1.96 |
| nemotron_multipage | off | 0.01 | 1.68 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.78 | 1.79 |
| newspaper-00 | off | 0.04 | 0.35 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.03 | 0.65 | 0.66 |
| normal_4pages | off | 0.05 | 2.05 | 0.03 | 0.00 | 0.63 | 0.00 | 0.03 | 0.03 | 2.62 | 2.63 |
| ocr_test | off | 0.00 | 0.49 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.62 | 0.63 |
| redp5110_sampled | off | 0.63 | 10.69 | 0.12 | 0.00 | 11.28 | 0.00 | 0.05 | 0.05 | 14.35 | 14.36 |
| table_misidentified_as_form | off | 0.01 | 0.51 | 0.01 | 0.00 | 1.71 | 0.00 | 0.02 | 0.02 | 2.30 | 2.31 |

## Corpus rollup

- OCR off: 59 pages, 1.20 pages/s (sum of warm medians 49.1 s). Stage share: table 48%, layout 47%, parse 3%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
