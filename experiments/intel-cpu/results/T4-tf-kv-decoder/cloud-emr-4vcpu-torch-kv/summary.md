# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 20.74 | 14.65 | 14.81 | 1.09 | 3042 | 3060 |
| 2206.01062 | off | 9 | 19.77 | 12.61 | 12.65 | 0.71 | 2724 | 2725 |
| multi_page | off | 5 | 10.42 | 3.95 | 3.96 | 1.27 | 2180 | 2189 |
| nemotron_multipage | off | 4 | 8.92 | 2.36 | 2.38 | 1.69 | 2286 | 2285 |
| newspaper-00 | off | 1 | 7.05 | 0.80 | 1.02 | 1.26 | 1696 | 1700 |
| normal_4pages | off | 4 | 10.90 | 3.83 | 3.99 | 1.04 | 2065 | 2065 |
| ocr_test | off | 1 | 7.15 | 0.72 | 0.77 | 1.40 | 1640 | 1665 |
| redp5110_sampled | off | 18 | 23.69 | 15.66 | 16.22 | 1.15 | 2521 | 2523 |
| table_misidentified_as_form | off | 1 | 8.39 | 1.95 | 1.96 | 0.51 | 1674 | 1674 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.38 | 13.76 | 0.16 | 0.00 | 9.94 | 0.01 | 0.07 | 0.07 | 14.63 | 14.65 |
| 2206.01062 | off | 0.53 | 7.39 | 0.10 | 0.00 | 11.02 | 0.00 | 0.05 | 0.05 | 12.60 | 12.61 |
| multi_page | off | 0.04 | 3.85 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 3.94 | 3.95 |
| nemotron_multipage | off | 0.01 | 2.25 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 2.35 | 2.36 |
| newspaper-00 | off | 0.03 | 0.57 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.79 | 0.80 |
| normal_4pages | off | 0.05 | 3.10 | 0.02 | 0.00 | 0.62 | 0.00 | 0.03 | 0.03 | 3.82 | 3.83 |
| ocr_test | off | 0.00 | 0.62 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.71 | 0.72 |
| redp5110_sampled | off | 0.51 | 13.61 | 0.09 | 0.00 | 10.56 | 0.00 | 0.05 | 0.05 | 15.65 | 15.66 |
| table_misidentified_as_form | off | 0.01 | 0.57 | 0.01 | 0.00 | 1.27 | 0.00 | 0.02 | 0.02 | 1.94 | 1.95 |

## Corpus rollup

- OCR off: 59 pages, 1.04 pages/s (sum of warm medians 56.5 s). Stage share: layout 56%, table 41%, parse 2%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
