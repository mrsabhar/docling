# Benchmark summary

| doc | ocr | pages | cold s | warm median s | warm p95 s | pages/s | peak RSS warm MiB | peak RSS OS MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 4 | 8.17 | 1.37 | 1.52 | 2.93 | 2066 | 2084 |
| ocr_test | off | 1 | 7.40 | 0.21 | 0.22 | 4.84 | 1672 | 1682 |

## Per-stage median time (s, overlapping threads)

| doc | ocr | parse | layout | layout_postprocess | ocr | table | page_assemble | reading_order | doc_assemble | pipeline_total | wall |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| normal_4pages | off | 0.04 | 0.47 | 0.02 | 0.00 | 0.74 | 0.00 | 0.02 | 0.02 | 1.36 | 1.37 |
| ocr_test | off | 0.00 | 0.11 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.20 | 0.21 |

## Corpus rollup

- OCR off: 5 pages, 3.18 pages/s (sum of warm medians 1.6 s). Stage share: table 52%, layout 41%, parse 3%, doc_assemble 2%, layout_postprocess 2%, page_assemble 0%, ocr 0%.
