"""Run the whole Intel CPU experiment matrix on this machine and pack the results.

    python experiments/intel-cpu/kit/run_all.py --label ptl-u7-win-ac [--quick]

Steps:
  1. corpus hash check, environment report, core topology
  2. every entry of config/matrix.json (skips entries that do not apply here)
  3. correctness of every entry against this machine's A-baseline outputs
  4. roofline (peak FP32 matmul, copy bandwidth, model FLOPs)
  5. comparison report and a zip file with all results of this label

--quick: 1 warmup + 3 measured runs for the non-baseline entries
(A-baseline and OPT-combined always use 5).
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

from common import (  # noqa: E402
    CONFIG_DIR,
    EXP_DIR,
    RESULTS_DIR,
    core_topology,
    load_json,
    machine_tag,
    write_json,
)


def cpu_has(flags: list[str]) -> bool:
    if sys.platform == "linux":
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8")
        present = set()
        for line in text.splitlines():
            if line.startswith("flags"):
                present = set(line.split(":", 1)[1].split())
                break
        return any(flag in present for flag in flags)
    try:
        from numpy._core._multiarray_umath import __cpu_features__  # type: ignore
    except ImportError:
        return False
    # numpy has no AMX key; AVX512_SPR implies AVX-512 BF16 / FP16 hardware.
    return bool(__cpu_features__.get("AVX512_SPR"))


def expand(values: list[str], mapping: dict[str, str]) -> list[str]:
    return [v.format(**mapping) for v in values]


def run(cmd: list[str], env: dict[str, str] | None = None) -> int:
    print("+", " ".join(cmd), flush=True)
    return subprocess.call(cmd, env=env)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--label", default=None)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--only", nargs="*", help="experiment names to run")
    parser.add_argument(
        "--skip", nargs="*", default=[], help="experiment names to skip"
    )
    parser.add_argument("--docs", nargs="*", help="subset of corpus ids")
    parser.add_argument("--no-roofline", action="store_true")
    args = parser.parse_args()

    label = args.label or machine_tag()
    py = sys.executable
    topo = core_topology()
    from docling.utils.accelerator_utils import cpu_vendor

    topo["cpu_vendor"] = cpu_vendor()
    cache = EXP_DIR / ".cache" / label
    mapping = {
        "all": str(topo["physical_cores"]),
        "pcores": str(topo["pcores"]),
        "cache": str(cache),
    }
    kit_dir = RESULTS_DIR / "kit" / label
    write_json(kit_dir / "topology.json", topo)
    print(json.dumps(topo), flush=True)

    entries = load_json(CONFIG_DIR / "matrix.json")["entries"]
    log: list[dict] = []
    prefetched = False
    started = time.time()
    for entry in entries:
        name = entry["experiment"]
        if args.only and name not in args.only:
            continue
        if name in args.skip:
            continue
        sub_label = f"{label}-{entry['suffix']}"
        reason = None
        if entry.get("intel_only") and topo["cpu_vendor"] != "intel":
            reason = f"Intel-only entry; this CPU is '{topo['cpu_vendor']}'"
        elif entry.get("hybrid_only") and not topo["hybrid"]:
            reason = "not a hybrid CPU"
        elif entry.get("only_if_isa") and not cpu_has(entry["only_if_isa"]):
            reason = f"CPU has none of {entry['only_if_isa']}"
        if reason:
            print(f"skip {name}/{sub_label}: {reason}", flush=True)
            log.append({"experiment": name, "label": sub_label, "skipped": reason})
            continue

        runs = "5" if entry.get("full_runs") or not args.quick else "3"
        cmd = [
            py, str(SCRIPTS / "bench.py"),
            "--experiment", name, "--label", sub_label,
            "--ocr", *entry["ocr"], "--warmup", "1", "--runs", runs,
        ]  # fmt: skip
        if args.docs:
            cmd += ["--docs", *args.docs]
        if prefetched:
            cmd.append("--no-prefetch")
        worker_args = expand(entry["worker_args"], mapping)
        if worker_args:
            cmd += ["--", *worker_args]
        env = os.environ.copy()
        env.update(entry.get("env", {}))

        import psutil

        proc = psutil.Process()
        saved_affinity = proc.cpu_affinity()
        if entry.get("affinity") == "pcores":
            proc.cpu_affinity(topo["pcore_cpus"])  # children inherit it
        t0 = time.time()
        code = run(cmd, env)
        proc.cpu_affinity(saved_affinity)
        prefetched = prefetched or code == 0
        log.append(
            {
                "experiment": name,
                "label": sub_label,
                "exit_code": code,
                "seconds": time.time() - t0,
                "worker_args": worker_args,
                "env": entry.get("env", {}),
                "affinity": entry.get("affinity"),
            }
        )
        write_json(kit_dir / "run_log.json", log)

    # Correctness of every entry against this machine's baseline outputs.
    baseline = RESULTS_DIR / "A-baseline" / f"{label}-default"
    for item in log:
        if item.get("skipped") or item["experiment"] == "A-baseline":
            continue
        cand = RESULTS_DIR / item["experiment"] / item["label"]
        if baseline.exists() and cand.exists():
            run(
                [
                    py,
                    str(SCRIPTS / "correctness.py"),
                    "reference",
                    str(baseline),
                    str(cand),
                ]
            )
    if baseline.exists():
        run([py, str(SCRIPTS / "correctness.py"), "groundtruth", str(baseline)])

    if not args.no_roofline:
        summary = baseline / "summary.json"
        cmd = [py, str(SCRIPTS / "roofline.py"), "--out", str(kit_dir)]
        if summary.exists():
            cmd += ["--summary", str(summary)]
        if args.docs:
            cmd += ["--docs", *args.docs]
        run(cmd)

    run([py, str(SCRIPTS / "compare.py"), "--label", label, "--out", str(kit_dir)])
    print(f"matrix wall time: {time.time() - started:.0f} s", flush=True)

    archive = RESULTS_DIR / f"kit-results-{label}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for item in log:
            if item.get("skipped"):
                continue
            folder = RESULTS_DIR / item["experiment"] / item["label"]
            for path in folder.rglob("*"):
                if path.is_file():
                    zf.write(path, path.relative_to(RESULTS_DIR))
        for path in kit_dir.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(RESULTS_DIR))
    print(f"results archive: {archive}")
    return 0 if all(i.get("exit_code", 0) == 0 for i in log) else 1


if __name__ == "__main__":
    sys.exit(main())
