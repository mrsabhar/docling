# Study 2: More gain from the baseline, and how close we can get to the roofline

Status: plan with measured evidence from one cloud VM (4 vCPU Emerald
Rapids, AMX). Numbers are a **functional reference only**. Each item names
the experiment that measures it on client CPUs.

## 1. Roofline position today

`scripts/roofline.py`, results in `results/kit/cloud-emr-4vcpu/roofline.json`.

| Quantity | Value |
|---|---:|
| FP32 matmul peak, 4 threads (torch) | 514 GFLOP/s |
| FP32 matmul, 1 thread | 178 GFLOP/s |
| BF16 matmul peak (AMX) | 2593 GFLOP/s |
| Copy bandwidth | 48.6 GB/s |
| Ridge point | 10.6 FLOP/byte |
| Heron layout per page | 137.5 GFLOP |
| TableFormer per table | 59-1130 GFLOP |

| Stage | Achieved (baseline) | Share of FP32 peak |
|---|---:|---:|
| Layout, documents without tables | 164-220 GFLOP/s | 32-43 % |
| Layout, documents with many tables | 133-149 GFLOP/s | 26-29 % (shares the cores with TableFormer) |
| TableFormer | 99-198 GFLOP/s | 19-39 % |

With OpenVINO FP32 the layout stage ran 1.77x faster, which puts it at
roughly 55-75 % of the FP32 peak. The FP32 roofline for one Heron page on
this VM is 137.5 / 514 = 0.27 s; the baseline took about 0.7 s and OpenVINO
FP32 about 0.4 s.

Roofline for the whole corpus (OCR off, FP32, perfect overlap of stages):
layout 8,113 GFLOP + tables 7,864 GFLOP = 15,977 GFLOP / 514 GFLOP/s =
**31 s**, against 83.4 s (baseline, 2.7x above the roofline) and 65.5 s
(OpenVINO layout, 2.1x above). So FP32 kernels alone can give at most about
2.7x over the baseline. More needs
fewer FLOPs (smaller inputs, smaller models) or lower precision.

## 2. Ranked opportunities

| # | Change | Evidence | Expected effect | Risk | Measure with |
|---|---|---|---|---|---|
| 1 | **TableFormer on OpenVINO** (encoder at least; decoder is autoregressive) | Tables are now the largest stage on table-heavy pages (16-22 s of 20-24 s). 19-39 % of peak. | Encoder 1.5-2x as for layout. Decoder needs a stateful export or a loop around the decoder step. | Export of the decoder loop; output parity. | new entry B3 |
| 2 | **Thread budget across stages** | Layout, TableFormer and OCR run in parallel threads, each with `num_threads`=4 intra-op threads, on 4 cores. Layout share drops from 43 % to 26 % when tables run at the same time. | Avoid oversubscription: give each stage its own budget (for example layout 2 + table 2 on 4 cores) or run stages one after the other per page. | Pipeline code change. | D3 (to add) |
| 3 | **INT8 post-training quantization (NNCF) of Heron and TableFormer encoder** | Compute-bound models; VNNI / AMX-INT8 on Xeon, AVX-VNNI on client CPUs. | 1.5-3x on the quantized parts. | Accuracy loss must be checked with the ground truth and a layout mAP set. | Q1 (to add) |
| 4 | **BF16 / FP16 on capable hardware with an accuracy gate** | BF16 on AMX: layout 4.55x, but 6/9 documents changed. | Large gain on Xeon; none on Panther Lake CPU (no AVX-512/AMX). | Output changes; must pass an accuracy threshold, not byte equality. | B2/device-default-precision |
| 5 | **Use the integrated GPU / NPU on client systems** (`device="GPU"` / `"NPU"` in OpenVINO) | Panther Lake has Xe3 graphics and an NPU 5. The CPU is then free for parse, OCR and TableFormer. | Unknown; needs client measurement. Static input shapes help the NPU. | Driver versions; FP16 numerics. | B2 with `device` option (to add) |
| 6 | **Larger layout batch with OpenVINO THROUGHPUT hint and streams** | Batch 4 today (`layout_batch_size`). | Better core use on many-core CPUs. | More memory. | `--ov-hint THROUGHPUT --ov-streams N` |
| 7 | **OCR detection only where needed** | OCR is the largest stage on bitmap pages (41 s of 54 s on one document). | Already 2.2x with OpenVINO; `RapidOcrOptions(model_size="tiny")` is a further option. | Recognition quality. | C2 (to add) |
| 8 | **Granite Docling v2 on OpenVINO** | See `docling-vs-docling-v2.md` and `results/G2-granite-docling-v2/`. | Experiment G on the older 258M model: 3.5x first token, 2x decode with OpenVINO. | No exporter for the v2 architecture yet (optimum-intel limits transformers < 5.16). | G2 |

Not worth more work on this evidence: `OMP_WAIT_POLICY=PASSIVE` (0.97x),
TableFormer v2 as a speed option (1.13x, different output). The OpenVINO
model cache helps only the cold start (init 4.6 s to 4.4 s).

## 3. Proposed order

1. Merge the OpenVINO layout engine upstream (FP32 default, cache option). It is the safe, identical-output gain.
2. TableFormer encoder on OpenVINO (largest remaining stage).
3. Stage thread budget (pure scheduling, no model change).
4. INT8 for Heron with an accuracy gate.
5. iGPU / NPU offload, measured on Panther Lake.

Each step: run the kit on at least one Xeon and one client system, keep
byte-identical output or report an accuracy metric, and report the
speed-up against the noise level of a repeated baseline.
