# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 18.00 | 10.32 | 10.88 | 1.55 | 3144 | 3143 |
| 2206.01062 | off | 9 | 25.99 | 18.70 | 18.90 | 0.48 | 2589 | 2589 |
| multi_page | off | 5 | 7.78 | 0.68 | 0.69 | 7.31 | 2002 | 2002 |
| nemotron_multipage | off | 4 | 8.37 | 0.62 | 0.62 | 6.47 | 2230 | 2230 |
| newspaper-00 | off | 1 | 6.95 | 0.36 | 0.37 | 2.77 | 1685 | 1685 |
| normal_4pages | off | 4 | 8.57 | 1.54 | 1.55 | 2.60 | 2094 | 2094 |
| ocr_test | off | 1 | 7.14 | 0.24 | 0.24 | 4.21 | 1668 | 1681 |
| redp5110_sampled | off | 18 | 21.50 | 13.01 | 13.47 | 1.38 | 2545 | 2545 |
| table_misidentified_as_form | off | 1 | 9.32 | 2.27 | 2.44 | 0.44 | 1706 | 1706 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.71 | 3.80 | 0.14 | 0.00 | 8.61 | 0.01 | 0.06 | 0.06 | 10.30 | 10.32 |
| 2206.01062 | off | 0.24 | 2.32 | 0.17 | 0.00 | 17.35 | 0.00 | 0.05 | 0.05 | 18.68 | 18.70 |
| multi_page | off | 0.04 | 0.60 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.68 | 0.68 |
| nemotron_multipage | off | 0.01 | 0.48 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.61 | 0.62 |
| newspaper-00 | off | 0.03 | 0.12 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.35 | 0.36 |
| normal_4pages | off | 0.04 | 0.50 | 0.03 | 0.00 | 0.87 | 0.00 | 0.03 | 0.03 | 1.53 | 1.54 |
| ocr_test | off | 0.00 | 0.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.23 | 0.24 |
| redp5110_sampled | off | 0.52 | 3.82 | 0.13 | 0.00 | 11.43 | 0.00 | 0.04 | 0.04 | 13.00 | 13.01 |
| table_misidentified_as_form | off | 0.01 | 0.12 | 0.01 | 0.00 | 2.06 | 0.00 | 0.02 | 0.02 | 2.26 | 2.27 |

## Corpus rollup

- OCR off: 59 pages, 1.24 pages/s (sum of warm medians 47.7 s). Stage share: table 74%, layout 22%, parse 3%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
