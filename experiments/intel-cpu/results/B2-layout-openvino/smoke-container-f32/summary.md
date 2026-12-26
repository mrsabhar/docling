# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 10.95 | 2.42 | 2.60 | 1.65 | 2237 | 2237 |
| ocr_test | off | 1 | 7.47 | 0.47 | 0.48 | 2.12 | 1768 | 1773 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.05 | 1.46 | 0.02 | 0.00 | 0.79 | 0.00 | 0.03 | 0.03 | 2.41 | 2.42 |
| ocr_test | off | 0.00 | 0.37 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.46 | 0.47 |

## Corpus rollup

- OCR off: 5 pages, 1.73 pages/s (sum of warm medians 2.9 s). Stage share: layout 67%, table 29%, parse 2%, doc_assemble 1%, layout_postprocess 1%, page_assemble 0%, ocr 0%.
