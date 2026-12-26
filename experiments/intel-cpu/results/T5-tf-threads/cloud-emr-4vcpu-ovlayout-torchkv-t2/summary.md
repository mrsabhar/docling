# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 18.95 | 11.95 | 12.11 | 1.34 | 3113 | 3112 |
| 2206.01062 | off | 9 | 19.10 | 12.62 | 13.24 | 0.71 | 2743 | 2743 |
| multi_page | off | 5 | 8.84 | 1.81 | 1.99 | 2.76 | 2247 | 2246 |
| nemotron_multipage | off | 4 | 8.71 | 1.47 | 1.50 | 2.72 | 2414 | 2413 |
| newspaper-00 | off | 1 | 7.77 | 0.81 | 0.82 | 1.23 | 1784 | 1784 |
| normal_4pages | off | 4 | 9.48 | 3.09 | 3.09 | 1.29 | 2163 | 2163 |
| ocr_test | off | 1 | 7.04 | 0.47 | 0.48 | 2.13 | 1772 | 1773 |
| redp5110_sampled | off | 18 | 22.45 | 13.60 | 13.73 | 1.32 | 2635 | 2635 |
| table_misidentified_as_form | off | 1 | 9.30 | 2.35 | 2.41 | 0.42 | 1816 | 1816 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.66 | 9.93 | 0.16 | 0.00 | 9.17 | 0.01 | 0.06 | 0.06 | 11.93 | 11.95 |
| 2206.01062 | off | 0.55 | 5.59 | 0.12 | 0.00 | 11.58 | 0.00 | 0.05 | 0.05 | 12.60 | 12.62 |
| multi_page | off | 0.05 | 1.73 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.02 | 1.80 | 1.81 |
| nemotron_multipage | off | 0.01 | 1.37 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.46 | 1.47 |
| newspaper-00 | off | 0.03 | 0.35 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.81 | 0.81 |
| normal_4pages | off | 0.06 | 2.17 | 0.03 | 0.00 | 0.71 | 0.00 | 0.03 | 0.03 | 3.08 | 3.09 |
| ocr_test | off | 0.00 | 0.37 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.46 | 0.47 |
| redp5110_sampled | off | 0.46 | 10.25 | 0.11 | 0.00 | 10.50 | 0.00 | 0.05 | 0.05 | 13.59 | 13.60 |
| table_misidentified_as_form | off | 0.01 | 0.39 | 0.01 | 0.00 | 1.85 | 0.00 | 0.02 | 0.02 | 2.34 | 2.35 |

## Corpus rollup

- OCR off: 59 pages, 1.22 pages/s (sum of warm medians 48.2 s). Stage share: table 49%, layout 47%, parse 3%, layout_postprocess 1%, doc_assemble 0%, page_assemble 0%, ocr 0%.
