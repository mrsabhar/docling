# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 20.14 | 14.65 | 14.86 | 1.09 | 3069 | 3075 |
| 2206.01062 | off | 9 | 20.75 | 14.11 | 14.32 | 0.64 | 2673 | 2675 |
| multi_page | off | 5 | 9.59 | 3.15 | 3.43 | 1.59 | 2146 | 2183 |
| nemotron_multipage | off | 4 | 9.00 | 2.70 | 2.70 | 1.48 | 2185 | 2196 |
| newspaper-00 | off | 1 | 7.39 | 0.83 | 1.03 | 1.20 | 1655 | 1654 |
| normal_4pages | off | 4 | 9.16 | 3.26 | 3.41 | 1.23 | 2012 | 2030 |
| ocr_test | off | 1 | 7.02 | 0.65 | 0.65 | 1.54 | 1672 | 1671 |
| redp5110_sampled | off | 18 | 23.76 | 17.32 | 20.28 | 1.04 | 2504 | 2503 |
| table_misidentified_as_form | off | 1 | 8.48 | 2.21 | 2.29 | 0.45 | 1681 | 1681 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.64 | 13.54 | 0.17 | 0.00 | 9.94 | 0.01 | 0.08 | 0.08 | 14.63 | 14.65 |
| 2206.01062 | off | 0.50 | 7.79 | 0.11 | 0.00 | 12.91 | 0.00 | 0.06 | 0.06 | 14.09 | 14.11 |
| multi_page | off | 0.04 | 3.06 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 3.14 | 3.15 |
| nemotron_multipage | off | 0.01 | 2.59 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.69 | 2.70 |
| newspaper-00 | off | 0.04 | 0.59 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.03 | 0.82 | 0.83 |
| normal_4pages | off | 0.05 | 2.56 | 0.02 | 0.00 | 0.56 | 0.00 | 0.03 | 0.03 | 3.25 | 3.26 |
| ocr_test | off | 0.00 | 0.56 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.64 | 0.65 |
| redp5110_sampled | off | 0.23 | 15.51 | 0.10 | 0.00 | 13.66 | 0.00 | 0.05 | 0.05 | 17.31 | 17.32 |
| table_misidentified_as_form | off | 0.01 | 0.64 | 0.01 | 0.00 | 1.47 | 0.00 | 0.02 | 0.02 | 2.20 | 2.21 |

## Corpus rollup

- OCR off: 59 pages, 1.00 pages/s (sum of warm medians 58.9 s). Stage share: layout 53%, table 44%, parse 2%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
