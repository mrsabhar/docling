# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 23.52 | 15.71 | 16.42 | 1.02 | 3299 | 3299 |
| 2206.01062 | off | 9 | 29.50 | 21.97 | 22.53 | 0.41 | 2907 | 2906 |
| multi_page | off | 5 | 8.62 | 2.26 | 2.59 | 2.22 | 2194 | 2194 |
| nemotron_multipage | off | 4 | 8.58 | 1.79 | 2.06 | 2.23 | 2370 | 2370 |
| newspaper-00 | off | 1 | 7.58 | 0.71 | 1.17 | 1.40 | 1754 | 1753 |
| normal_4pages | off | 4 | 8.72 | 2.30 | 3.28 | 1.74 | 2289 | 2288 |
| ocr_test | off | 1 | 7.62 | 0.61 | 0.68 | 1.65 | 1739 | 1749 |
| redp5110_sampled | off | 18 | 24.16 | 18.48 | 21.14 | 0.97 | 2786 | 2785 |
| table_misidentified_as_form | off | 1 | 10.22 | 2.74 | 2.86 | 0.37 | 1775 | 1774 |
| 2203.01017v2 | on | 16 | 41.22 | 27.07 | 29.08 | 0.59 | 5740 | 5753 |
| 2206.01062 | on | 9 | 31.89 | 22.31 | 23.05 | 0.40 | 4505 | 4511 |
| multi_page | on | 5 | 9.16 | 2.41 | 2.91 | 2.07 | 2234 | 2233 |
| nemotron_multipage | on | 4 | 10.84 | 3.11 | 3.13 | 1.29 | 4060 | 4061 |
| newspaper-00 | on | 1 | 10.75 | 1.99 | 2.07 | 0.50 | 3000 | 3012 |
| normal_4pages | on | 4 | 14.21 | 5.14 | 5.43 | 0.78 | 3636 | 3652 |
| ocr_test | on | 1 | 8.31 | 0.87 | 0.87 | 1.15 | 2698 | 2698 |
| redp5110_sampled | on | 18 | 30.10 | 21.12 | 22.15 | 0.85 | 4699 | 4710 |
| table_misidentified_as_form | on | 1 | 12.00 | 3.82 | 4.07 | 0.26 | 3048 | 3058 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.76 | 9.36 | 0.13 | 0.00 | 12.80 | 0.01 | 0.07 | 0.07 | 15.69 | 15.71 |
| 2206.01062 | off | 0.65 | 4.80 | 0.11 | 0.00 | 19.09 | 0.00 | 0.05 | 0.05 | 21.96 | 21.97 |
| multi_page | off | 0.04 | 2.17 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 2.25 | 2.26 |
| nemotron_multipage | off | 0.01 | 1.66 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.78 | 1.79 |
| newspaper-00 | off | 0.04 | 0.45 | 0.02 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.70 | 0.71 |
| normal_4pages | off | 0.05 | 1.40 | 0.02 | 0.00 | 0.78 | 0.00 | 0.02 | 0.02 | 2.29 | 2.30 |
| ocr_test | off | 0.00 | 0.49 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.60 | 0.61 |
| redp5110_sampled | off | 0.27 | 9.27 | 0.11 | 0.00 | 15.66 | 0.00 | 0.05 | 0.05 | 18.47 | 18.48 |
| table_misidentified_as_form | off | 0.01 | 0.42 | 0.01 | 0.00 | 2.21 | 0.00 | 0.02 | 0.02 | 2.73 | 2.74 |
| 2203.01017v2 | on | 0.75 | 8.76 | 0.26 | 19.62 | 12.42 | 0.01 | 0.11 | 0.12 | 27.05 | 27.07 |
| 2206.01062 | on | 0.32 | 5.42 | 0.10 | 4.57 | 20.49 | 0.00 | 0.05 | 0.05 | 22.29 | 22.31 |
| multi_page | on | 0.05 | 2.32 | 0.02 | 0.03 | 0.00 | 0.00 | 0.02 | 0.02 | 2.41 | 2.41 |
| nemotron_multipage | on | 0.01 | 1.82 | 0.01 | 2.11 | 0.00 | 0.00 | 0.00 | 0.00 | 3.10 | 3.11 |
| newspaper-00 | on | 0.03 | 0.34 | 0.01 | 1.42 | 0.00 | 0.00 | 0.02 | 0.02 | 1.98 | 1.99 |
| normal_4pages | on | 0.06 | 2.41 | 0.03 | 2.50 | 0.98 | 0.00 | 0.03 | 0.03 | 5.13 | 5.14 |
| ocr_test | on | 0.00 | 0.34 | 0.00 | 0.40 | 0.00 | 0.00 | 0.00 | 0.00 | 0.86 | 0.87 |
| redp5110_sampled | on | 0.29 | 10.37 | 0.09 | 8.23 | 14.58 | 0.00 | 0.05 | 0.05 | 21.11 | 21.12 |
| table_misidentified_as_form | on | 0.01 | 0.37 | 0.01 | 1.30 | 1.98 | 0.00 | 0.02 | 0.02 | 3.81 | 3.82 |

## Corpus rollup

- OCR off: 59 pages, 0.89 pages/s (sum of warm medians 66.6 s). Stage share: table 61%, layout 36%, parse 2%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
- OCR on: 59 pages, 0.67 pages/s (sum of warm medians 87.8 s). Stage share: table 40%, ocr 32%, layout 26%, parse 1%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%.
