"""Shared helpers for the Intel CPU experiment scripts.

Only the standard library is used here, so that the helpers also work in a
plain interpreter (for example to verify the corpus before installation).
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
from pathlib import Path
from typing import Any

EXP_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = EXP_DIR.parent.parent
CONFIG_DIR = EXP_DIR / "config"
RESULTS_DIR = EXP_DIR / "results"
CORPUS_FILE = CONFIG_DIR / "corpus.json"

# Environment variables that change threading or device selection. They are
# recorded with every result so that runs on different machines can be compared.
THREAD_ENV_VARS = [
    "OMP_NUM_THREADS",
    "OMP_PROC_BIND",
    "OMP_PLACES",
    "OMP_WAIT_POLICY",
    "MKL_NUM_THREADS",
    "MKL_DYNAMIC",
    "OPENBLAS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "KMP_AFFINITY",
    "KMP_BLOCKTIME",
    "KMP_HW_SUBSET",
    "DNNL_MAX_CPU_ISA",
    "ONEDNN_MAX_CPU_ISA",
    "ORT_NUM_THREADS",
    "OV_CPU_THREADS_NUM",
    "TBB_NUM_THREADS",
    "TORCH_NUM_THREADS",
    "DOCLING_NUM_THREADS",
    "DOCLING_DEVICE",
    "DOCLING_PERF_PAGE_BATCH_SIZE",
    "DOCLING_PERF_DOC_BATCH_SIZE",
    "DOCLING_PERF_DOC_BATCH_CONCURRENCY",
    "CUDA_VISIBLE_DEVICES",
]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def thread_env() -> dict[str, str | None]:
    return {name: os.environ.get(name) for name in THREAD_ENV_VARS}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, default=str) + "\n", encoding="utf-8")


def git_info() -> dict[str, str | None]:
    def _git(*args: str) -> str | None:
        try:
            out = subprocess.run(
                ["git", *args],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                check=True,
            )
        except (OSError, subprocess.CalledProcessError):
            return None
        return out.stdout.strip()

    return {
        "head": _git("rev-parse", "HEAD"),
        "branch": _git("rev-parse", "--abbrev-ref", "HEAD"),
        "upstream_main": _git("rev-parse", "upstream/main"),
        "merge_base_upstream_main": _git("merge-base", "HEAD", "upstream/main"),
        "dirty": _git("status", "--porcelain", "--untracked-files=no"),
    }


def machine_tag() -> str:
    """Short, filesystem-safe tag for the current machine."""
    node = platform.node().split(".")[0] or "host"
    return f"{platform.system().lower()}-{node}".replace(" ", "_")


def _windows_efficiency_classes() -> dict[int, tuple[int, int]]:
    """Logical CPU index -> (efficiency class, core index), from GetSystemCpuSetInformation.

    Higher class = faster core (P-core). Returns {} if the call fails.
    """
    import ctypes
    from ctypes import wintypes

    class _CpuSet(ctypes.Structure):
        _fields_ = [
            ("Id", wintypes.DWORD),
            ("Group", wintypes.WORD),
            ("LogicalProcessorIndex", ctypes.c_ubyte),
            ("CoreIndex", ctypes.c_ubyte),
            ("LastLevelCacheIndex", ctypes.c_ubyte),
            ("NumaNodeIndex", ctypes.c_ubyte),
            ("EfficiencyClass", ctypes.c_ubyte),
        ]

    class _Info(ctypes.Structure):
        _fields_ = [
            ("Size", wintypes.DWORD),
            ("Type", wintypes.DWORD),
            ("CpuSet", _CpuSet),
        ]

    kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
    needed = wintypes.ULONG(0)
    kernel32.GetSystemCpuSetInformation(None, 0, ctypes.byref(needed), None, 0)
    buf = ctypes.create_string_buffer(needed.value)
    if not kernel32.GetSystemCpuSetInformation(
        buf, needed, ctypes.byref(needed), None, 0
    ):
        return {}
    classes: dict[int, tuple[int, int]] = {}
    offset = 0
    while offset < needed.value:
        info = _Info.from_buffer_copy(buf.raw[offset : offset + ctypes.sizeof(_Info)])
        if info.Type == 0:  # CpuSetInformation
            classes[64 * info.CpuSet.Group + info.CpuSet.LogicalProcessorIndex] = (
                info.CpuSet.EfficiencyClass,
                64 * info.CpuSet.Group + info.CpuSet.CoreIndex,
            )
        offset += info.Size
    return classes


def _parse_cpu_list(text: str) -> list[int]:
    cpus: list[int] = []
    for part in text.strip().split(","):
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        elif part:
            cpus.append(int(part))
    return cpus


def core_topology() -> dict[str, object]:
    """Physical core count and the logical CPUs of the P-cores.

    Hybrid detection: Linux /sys/devices/cpu_core/cpus, Windows efficiency
    class from GetSystemCpuSetInformation. On non-hybrid CPUs, pcore_cpus is
    every logical CPU.
    """
    import sys

    import psutil

    logical = list(range(psutil.cpu_count(logical=True) or 1))
    physical = psutil.cpu_count(logical=False) or len(logical)
    pcore_cpus = logical
    hybrid = False
    pcores = physical
    if sys.platform == "linux":
        cpu_core = Path("/sys/devices/cpu_core/cpus")
        if cpu_core.exists() and Path("/sys/devices/cpu_atom/cpus").exists():
            pcore_cpus = _parse_cpu_list(cpu_core.read_text(encoding="utf-8"))
            hybrid = True
            core_ids = {
                Path(f"/sys/devices/system/cpu/cpu{cpu}/topology/core_id")
                .read_text(encoding="utf-8")
                .strip()
                for cpu in pcore_cpus
            }
            pcores = len(core_ids)
    elif sys.platform == "win32":
        classes = _windows_efficiency_classes()
        if classes and len({cls for cls, _ in classes.values()}) > 1:
            top = max(cls for cls, _ in classes.values())
            pcore_cpus = sorted(cpu for cpu, (cls, _) in classes.items() if cls == top)
            hybrid = True
            pcores = len({core for cls, core in classes.values() if cls == top})
    return {
        "logical_cpus": len(logical),
        "physical_cores": physical,
        "hybrid": hybrid,
        "pcore_cpus": pcore_cpus,
        "pcores": pcores,
    }
