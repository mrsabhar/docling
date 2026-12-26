# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 21.96 | 16.74 | 17.12 | 0.96 | 2916 | 2919 |
| 2206.01062 | off | 9 | 19.97 | 13.52 | 13.61 | 0.67 | 2602 | 2606 |
| multi_page | off | 5 | 10.29 | 3.77 | 3.79 | 1.33 | 2116 | 2116 |
| nemotron_multipage | off | 4 | 9.49 | 3.11 | 3.13 | 1.29 | 2166 | 2169 |
| newspaper-00 | off | 1 | 6.86 | 0.86 | 1.07 | 1.17 | 1631 | 1631 |
| normal_4pages | off | 4 | 10.00 | 3.62 | 3.80 | 1.11 | 2001 | 2003 |
| ocr_test | off | 1 | 7.45 | 0.69 | 0.70 | 1.45 | 1604 | 1604 |
| redp5110_sampled | off | 18 | 26.42 | 17.09 | 17.79 | 1.05 | 2594 | 2597 |
| table_misidentified_as_form | off | 1 | 8.37 | 1.86 | 1.89 | 0.54 | 1592 | 1592 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.64 | 15.65 | 0.17 | 0.00 | 10.22 | 0.01 | 0.08 | 0.08 | 16.72 | 16.74 |
| 2206.01062 | off | 0.24 | 9.15 | 0.11 | 0.00 | 12.40 | 0.00 | 0.04 | 0.05 | 13.51 | 13.52 |
| multi_page | off | 0.04 | 3.69 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 | 3.76 | 3.77 |
| nemotron_multipage | off | 0.01 | 2.98 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.10 | 3.11 |
| newspaper-00 | off | 0.03 | 0.62 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.85 | 0.86 |
| normal_4pages | off | 0.04 | 3.16 | 0.02 | 0.00 | 0.43 | 0.00 | 0.03 | 0.03 | 3.61 | 3.62 |
| ocr_test | off | 0.00 | 0.59 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.68 | 0.69 |
| redp5110_sampled | off | 0.26 | 16.12 | 0.09 | 0.00 | 13.04 | 0.00 | 0.05 | 0.05 | 17.08 | 17.09 |
| table_misidentified_as_form | off | 0.01 | 0.58 | 0.01 | 0.00 | 1.17 | 0.00 | 0.02 | 0.02 | 1.85 | 1.86 |

## Corpus rollup

- OCR off: 59 pages, 0.96 pages/s (sum of warm medians 61.3 s). Stage share: layout 57%, table 41%, parse 1%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
