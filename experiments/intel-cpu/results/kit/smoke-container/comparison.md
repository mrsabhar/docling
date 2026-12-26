# Comparison for `smoke-container`

Speed-up = A-baseline time / experiment time (sum of warm medians, same documents).

| experiment | variant | OCR | docs | pages/s | speed-up | noise? | layout x | table x | OCR x | cold mean s | peak RSS MiB | md exact vs A |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| A-baseline | default | off | 2 | 1.250 | 1.00 | yes | 1.00 | 1.00 | - | 8.4 | 2062 | - |
| A-baseline | default | on | 2 | 0.427 | 1.00 | yes | 1.00 | 1.00 | 1.00 | 13.0 | 2621 | - |
| B1-layout-onnxruntime | default | off | 2 | 1.323 | 1.06 | yes | 1.08 | 0.84 | - | 8.0 | 2170 | 2/2 |
| B2-layout-openvino | device-default-precision | off | 2 | 3.178 | 2.54 | no | 5.11 | 1.04 | - | 7.8 | 2084 | 1/2 |
| B2-layout-openvino | f32 | off | 2 | 1.731 | 1.39 | no | 1.65 | 0.97 | - | 9.2 | 2237 | 2/2 |
| B2-layout-openvino | f32-cache | off | 2 | 1.765 | 1.41 | no | 1.72 | 0.97 | - | 7.8 | 2238 | 2/2 |
| C1-ocr-openvino | default | on | 2 | 0.806 | 1.89 | no | 1.41 | 1.02 | 3.48 | 10.9 | 3374 | 2/2 |
| OPT-combined | ov-layout-ov-ocr | off | 2 | 1.839 | 1.47 | no | 1.71 | 0.98 | - | 7.5 | 2277 | 2/2 |
| OPT-combined | ov-layout-ov-ocr | on | 2 | 1.055 | 2.47 | no | 1.89 | 0.97 | 2.88 | 10.1 | 3609 | 2/2 |
