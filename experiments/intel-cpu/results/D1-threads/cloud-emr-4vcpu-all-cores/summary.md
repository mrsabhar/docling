# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 16 | 25.69 | 18.53 | 19.15 | 0.86 | 3282 | 3283 |
| 2206.01062 | off | 9 | 28.84 | 22.02 | 22.98 | 0.41 | 2716 | 2721 |
| multi_page | off | 5 | 9.99 | 3.53 | 3.57 | 1.42 | 2219 | 2228 |
| nemotron_multipage | off | 4 | 9.27 | 3.01 | 3.05 | 1.33 | 2211 | 2211 |
| newspaper-00 | off | 1 | 7.27 | 0.83 | 1.07 | 1.20 | 1693 | 1693 |
| normal_4pages | off | 4 | 10.45 | 3.86 | 3.99 | 1.04 | 2051 | 2055 |
| ocr_test | off | 1 | 7.09 | 0.68 | 0.76 | 1.46 | 1653 | 1670 |
| redp5110_sampled | off | 18 | 30.42 | 23.59 | 23.82 | 0.76 | 2479 | 2479 |
| table_misidentified_as_form | off | 1 | 8.73 | 2.60 | 2.60 | 0.38 | 1667 | 1667 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2203.01017v2 | off | 0.63 | 15.22 | 0.12 | 0.00 | 15.49 | 0.01 | 0.06 | 0.06 | 18.51 | 18.53 |
| 2206.01062 | off | 0.49 | 8.93 | 0.12 | 0.00 | 20.90 | 0.00 | 0.04 | 0.05 | 22.01 | 22.02 |
| multi_page | off | 0.04 | 3.45 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 3.52 | 3.53 |
| nemotron_multipage | off | 0.01 | 2.88 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 3.00 | 3.01 |
| newspaper-00 | off | 0.03 | 0.63 | 0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.02 | 0.83 | 0.83 |
| normal_4pages | off | 0.05 | 2.76 | 0.02 | 0.00 | 0.80 | 0.00 | 0.03 | 0.03 | 3.85 | 3.86 |
| ocr_test | off | 0.00 | 0.58 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.68 | 0.68 |
| redp5110_sampled | off | 0.50 | 16.75 | 0.10 | 0.00 | 18.22 | 0.00 | 0.04 | 0.04 | 23.58 | 23.59 |
| table_misidentified_as_form | off | 0.01 | 0.57 | 0.01 | 0.00 | 1.91 | 0.00 | 0.02 | 0.02 | 2.59 | 2.60 |

## Corpus rollup

- OCR off: 59 pages, 0.75 pages/s (sum of warm medians 78.6 s). Stage share: table 51%, layout 46%, parse 2%, layout_postprocess 0%, doc_assemble 0%, page_assemble 0%, ocr 0%.
