# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 21.41 | 15.46 | 15.71 | 1.04 | 3396 | 3395 |
| 2206.01062 | off | 9 | 27.61 | 19.92 | 20.22 | 0.45 | 2883 | 2883 |
| multi_page | off | 5 | 9.23 | 2.45 | 2.55 | 2.04 | 2254 | 2254 |
| nemotron_multipage | off | 4 | 9.40 | 1.87 | 2.17 | 2.14 | 2396 | 2395 |
| newspaper-00 | off | 1 | 7.83 | 0.65 | 0.81 | 1.55 | 1779 | 1779 |
| normal_4pages | off | 4 | 9.29 | 2.58 | 2.66 | 1.55 | 2271 | 2270 |
| ocr_test | off | 1 | 8.17 | 0.68 | 0.74 | 1.47 | 1762 | 1772 |
| redp5110_sampled | off | 18 | 26.29 | 19.17 | 19.87 | 0.94 | 2773 | 2773 |
| table_misidentified_as_form | off | 1 | 10.21 | 2.67 | 2.71 | 0.37 | 1798 | 1798 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.65 | 9.20 | 0.12 | 0.00 | 12.56 | 0.01 | 0.08 | 0.08 | 15.44 | 15.46 |
| 2206.01062 | off | 0.30 | 4.62 | 0.10 | 0.00 | 19.21 | 0.00 | 0.05 | 0.05 | 19.90 | 19.92 |
| multi_page | off | 0.04 | 2.37 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 | 2.45 | 2.45 |
| nemotron_multipage | off | 0.01 | 1.75 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.86 | 1.87 |
| newspaper-00 | off | 0.03 | 0.36 | 0.01 | 0.00 | 0.00 | 0.00 | 0.03 | 0.03 | 0.64 | 0.65 |
| normal_4pages | off | 0.07 | 1.53 | 0.02 | 0.00 | 0.81 | 0.00 | 0.02 | 0.02 | 2.57 | 2.58 |
| ocr_test | off | 0.00 | 0.56 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.67 | 0.68 |
| redp5110_sampled | off | 0.69 | 9.77 | 0.09 | 0.00 | 15.55 | 0.00 | 0.05 | 0.05 | 19.16 | 19.17 |
| table_misidentified_as_form | off | 0.01 | 0.35 | 0.01 | 0.00 | 2.21 | 0.00 | 0.02 | 0.02 | 2.66 | 2.67 |

## Corpus rollup

- OCR off: 59 pages, 0.90 pages/s (sum of warm medians 65.5 s). Stage share: table 60%, layout 37%, parse 2%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
