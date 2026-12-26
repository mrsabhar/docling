# Docling Intel CPU test kit

One command runs the whole study on a machine and produces one zip file with
all results. Use it on every system you want to compare (Panther Lake laptops,
desktops, servers), on Windows or Linux.

## What it runs

`config/matrix.json` lists the entries. Each entry runs the 9-document corpus
(59 pages) in fresh processes: cold start, 1 warmup, then measured runs
(5 for A-baseline and OPT-combined, 3 for the others with `--quick`, else 5).

| Entry | What changes | Code change needed? |
|---|---|---|
| A-baseline / default | Upstream defaults (Heron on torch, TableFormer v1, RapidOCR on ONNX Runtime, 4 threads) | no |
| B1-layout-onnxruntime | Heron ONNX export on ONNX Runtime | no (upstream engine) |
| B2-layout-openvino / f32 | Heron ONNX export on OpenVINO, FP32 | yes, this branch |
| B2-layout-openvino / f32-cache | Same, with the compiled-model cache | yes, this branch |
| B2-layout-openvino / device-default-precision | BF16 on AMX / AVX-512 BF16 CPUs (skipped elsewhere) | yes, this branch |
| C1-ocr-openvino | RapidOCR on OpenVINO | no |
| T1-table-fast | TableFormer fast mode (output can change) | no |
| T2-tableformer-v2 | TableFormer v2 (output can change) | no |
| D1-threads / all-cores | `num_threads` = physical cores | no |
| D1-threads / pcores-pinned | P-cores only, pinned (hybrid CPUs only) | no |
| D2-omp-passive | `OMP_WAIT_POLICY=PASSIVE` | no |
| OPT-combined | OpenVINO layout + OpenVINO OCR + model cache, OCR off and on | yes, this branch |

Entries that need OpenVINO or P-core pinning are marked `intel_only` in
`config/matrix.json`. The kit reads the CPU vendor (`cpu_vendor()` in
`docling/utils/accelerator_utils.py`, same code on Linux, Windows and macOS).
On AMD, ARM or other CPUs it skips those entries and runs only the
vendor-neutral ones (baseline, ONNX Runtime layout, table and thread options),
and `topology.json` records the vendor.

After the matrix: correctness of every entry against this machine's
A-baseline outputs, correctness of A against the repo ground truth, the
roofline measurement (`scripts/roofline.py`), and a comparison table
(`scripts/compare.py`).

## Run it

Prepare the machine first (AC power, best performance power mode, idle,
see `reports/panther-lake-run-guide.md`). Choose a label that names the
machine and state, for example `ptl-u7-355-win-ac`.

Linux:

```bash
curl -LsSf https://raw.githubusercontent.com/mrsabhar/docling/intel-cpu-study/experiments/intel-cpu/kit/bootstrap.sh \
  | bash -s -- --label ptl-u7-355-linux-ac --quick
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/mrsabhar/docling/intel-cpu-study/experiments/intel-cpu/kit/bootstrap.ps1 -OutFile bootstrap.ps1
powershell -ExecutionPolicy Bypass -File .\bootstrap.ps1 -Label ptl-u7-355-win-ac -Quick
```

The script clones the `intel-cpu-study` branch to `~/docling-intel-kit`
(or reuses it), installs `uv` if needed, installs the locked environment
(`experiments/intel-cpu/uvproject/uv.lock`), downloads the models on the
first run, and runs the matrix.

Useful options (same names on both scripts):

| Option | Effect |
|---|---|
| `--quick` / `-Quick` | 3 measured runs for the variant entries |
| `--only B2-layout-openvino OPT-combined` | run only these experiments |
| `--skip T2-tableformer-v2` | skip experiments |
| `--docs ocr_test normal_4pages` | subset of the corpus (smoke test) |
| `--no-roofline` | skip the roofline step |

Smoke test (about 5 minutes):

```bash
experiments/intel-cpu/kit/bootstrap.sh --label smoke --quick --docs ocr_test normal_4pages --only A-baseline B2-layout-openvino
```

## Duration

On the 4-vCPU cloud VM the full matrix with `--quick` takes several hours
(OCR-on runs are the longest). A 16-core client is expected to be faster.
Use `--only` to split the work over several sessions; results of the same
label are combined by `compare.py`.

## Results

- `experiments/intel-cpu/results/<experiment>/<label>-<variant>/`: raw
  JSON per document, summary (JSON/CSV/MD), outputs (markdown + JSON),
  correctness reports.
- `experiments/intel-cpu/results/kit/<label>/`: topology, run log,
  `roofline.json`, `comparison.md`.
- `experiments/intel-cpu/results/kit-results-<label>.zip`: everything above.

Send the zip back, or commit the result folders to the branch and push.

## Network hosts

Model download: `huggingface.co` and its file hosts (`cdn-lfs.hf.co`,
`us.aws.cdn.hf.co`, `cas-bridge.xethub.hf.co`), `www.modelscope.cn`
(RapidOCR). Packages: `pypi.org`, `files.pythonhosted.org`. After the first
run, `HF_HUB_OFFLINE=1` stops further downloads.
