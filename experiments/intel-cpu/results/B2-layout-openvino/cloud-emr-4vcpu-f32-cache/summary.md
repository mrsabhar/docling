# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 22.17 | 15.53 | 15.99 | 1.03 | 3334 | 3334 |
| 2206.01062 | off | 9 | 28.13 | 21.80 | 23.34 | 0.41 | 2952 | 2951 |
| multi_page | off | 5 | 9.85 | 2.29 | 2.70 | 2.18 | 2204 | 2204 |
| nemotron_multipage | off | 4 | 7.67 | 1.73 | 1.74 | 2.31 | 2388 | 2388 |
| newspaper-00 | off | 1 | 6.63 | 0.65 | 0.77 | 1.54 | 1753 | 1753 |
| normal_4pages | off | 4 | 10.31 | 3.26 | 3.44 | 1.23 | 2235 | 2234 |
| ocr_test | off | 1 | 6.45 | 0.49 | 0.51 | 2.03 | 1745 | 1747 |
| redp5110_sampled | off | 18 | 25.10 | 19.12 | 19.66 | 0.94 | 2727 | 2727 |
| table_misidentified_as_form | off | 1 | 8.93 | 2.35 | 2.36 | 0.43 | 1792 | 1792 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.74 | 9.09 | 0.12 | 0.00 | 12.37 | 0.01 | 0.07 | 0.07 | 15.51 | 15.53 |
| 2206.01062 | off | 0.33 | 5.47 | 0.13 | 0.00 | 20.87 | 0.00 | 0.04 | 0.04 | 21.78 | 21.80 |
| multi_page | off | 0.05 | 2.20 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 | 2.28 | 2.29 |
| nemotron_multipage | off | 0.01 | 1.60 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.72 | 1.73 |
| newspaper-00 | off | 0.03 | 0.34 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.64 | 0.65 |
| normal_4pages | off | 0.06 | 2.17 | 0.02 | 0.00 | 0.96 | 0.00 | 0.03 | 0.03 | 3.25 | 3.26 |
| ocr_test | off | 0.00 | 0.36 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.48 | 0.49 |
| redp5110_sampled | off | 0.36 | 9.26 | 0.10 | 0.00 | 14.72 | 0.00 | 0.05 | 0.05 | 19.11 | 19.12 |
| table_misidentified_as_form | off | 0.01 | 0.33 | 0.01 | 0.00 | 1.90 | 0.00 | 0.02 | 0.02 | 2.34 | 2.35 |

## Corpus rollup

- OCR off: 59 pages, 0.88 pages/s (sum of warm medians 67.2 s). Stage share: table 61%, layout 37%, parse 2%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
