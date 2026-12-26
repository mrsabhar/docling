# Comparison for `cloud-emr-4vcpu`

Speed-up = A-baseline time / experiment time (sum of warm medians, same documents).

| experiment | variant | OCR | docs | pages/s | speed-up | noise? | layout x | table x | OCR x | cold mean s | peak RSS MiB | md exact vs A |
|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| A-baseline | default | off | 9 | 0.707 | 1.00 | yes | 1.00 | 1.00 | - | 16.5 | 3043 | - |
| A-baseline | default | on | 9 | 0.375 | 1.00 | yes | 1.00 | 1.00 | 1.00 | 26.8 | 4307 | - |
| B1-layout-onnxruntime | default | off | 9 | 0.803 | 1.14 | yes | 1.48 | 1.07 | - | 14.4 | 2918 | 9/9 |
| B2-layout-openvino | device-default-precision | off | 9 | 1.236 | 1.75 | no | 4.55 | 1.50 | - | 12.6 | 3143 | 3/9 |
| B2-layout-openvino | f32 | off | 9 | 0.901 | 1.27 | no | 1.77 | 1.20 | - | 14.4 | 3395 | 9/9 |
| B2-layout-openvino | f32-cache | off | 9 | 0.878 | 1.24 | no | 1.75 | 1.19 | - | 13.9 | 3334 | 9/9 |
| C1-ocr-openvino | default | on | 9 | 0.497 | 1.33 | no | 1.10 | 1.16 | 2.21 | 21.7 | 4966 | 7/9 |
| D1-threads | all-cores | off | 9 | 0.750 | 1.06 | yes | 1.04 | 1.06 | - | 15.3 | 3283 | 9/9 |
| D2-omp-passive | default | off | 9 | 0.684 | 0.97 | yes | 0.99 | 1.06 | - | 16.9 | 3156 | 9/9 |
| OPT-combined | ov-layout-ov-ocr | off | 9 | 0.886 | 1.25 | yes | 1.80 | 1.20 | - | 14.3 | 3299 | 9/9 |
| OPT-combined | ov-layout-ov-ocr | on | 9 | 0.672 | 1.79 | no | 2.13 | 1.45 | 2.29 | 18.7 | 5753 | 7/9 |
| T1-table-fast | default | off | 9 | 0.963 | 1.36 | no | 1.03 | 1.62 | - | 13.4 | 2919 | 4/9 |
| T2-tableformer-v2 | default | off | 9 | 0.796 | 1.13 | yes | 1.10 | 1.26 | - | 15.2 | 3102 | 4/9 |
