"""Compare all experiments of one machine label against its A-baseline.

    python compare.py --label <machine label> --out <dir>

Reads results/<experiment>/<label>-<suffix>/summary.json (and
correctness-reference.json when present). Writes comparison.json and
comparison.md. Speed-up = baseline time / experiment time, on the sum of
warm medians over the documents that both runs have, per OCR mode.
A speed-up is marked "within noise" when the difference is smaller than the
summed min-max spread of the two runs.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from statistics import mean
from typing import Any

from common import RESULTS_DIR, load_json, write_json

STAGES = ["parse", "layout", "ocr", "table", "doc_assemble"]


def collect(label: str) -> list[dict[str, Any]]:
    runs = []
    for summary in sorted(RESULTS_DIR.glob(f"*/{label}-*/summary.json")):
        folder = summary.parent
        corr = folder / "correctness-reference.json"
        runs.append(
            {
                "experiment": folder.parent.name,
                "suffix": folder.name[len(label) + 1 :],
                "folder": folder,
                "docs": load_json(summary)["documents"],
                "correctness": load_json(corr) if corr.exists() else None,
            }
        )
    return runs


def by_key(docs: list[dict[str, Any]], mode: str) -> dict[str, dict[str, Any]]:
    return {d["doc_id"]: d for d in docs if d["ocr"] == mode}


def row_for(run: dict[str, Any], base: dict[str, Any] | None, mode: str) -> dict | None:
    docs = by_key(run["docs"], mode)
    if not docs:
        return None
    ref = by_key(base["docs"], mode) if base else {}
    common = sorted(set(docs) & set(ref)) if ref else sorted(docs)
    t = sum(docs[d]["warm_median_s"] for d in common)
    spread = sum(docs[d]["warm_max_s"] - docs[d]["warm_min_s"] for d in common)
    pages = sum(docs[d]["pages"] for d in common)
    row: dict[str, Any] = {
        "experiment": run["experiment"],
        "suffix": run["suffix"],
        "ocr": mode,
        "documents": len(common),
        "pages": pages,
        "sum_warm_median_s": t,
        "pages_per_s": pages / t if t else float("nan"),
        "cold_mean_s": mean(docs[d]["cold_total_s"] for d in common),
        "cold_init_mean_s": mean(docs[d]["cold_init_pipeline_s"] for d in common),
        "peak_rss_max_mib": max(docs[d]["rss_peak_os_mib"] for d in common),
        "stages_s": {s: sum(docs[d]["stages_s"][s] for d in common) for s in STAGES},
    }
    if ref:
        tb = sum(ref[d]["warm_median_s"] for d in common)
        spread_b = sum(ref[d]["warm_max_s"] - ref[d]["warm_min_s"] for d in common)
        row["speedup"] = tb / t if t else float("nan")
        row["within_noise"] = abs(tb - t) < spread + spread_b
        row["stage_speedup"] = {
            s: (
                sum(ref[d]["stages_s"][s] for d in common) / row["stages_s"][s]
                if row["stages_s"][s] > 0
                else None
            )
            for s in STAGES
        }
    corr = run["correctness"]
    if corr:
        sel = [c for c in corr if c["ocr"] == mode and "md" in c]
        row["md_exact"] = f"{sum(c['md']['exact'] for c in sel)}/{len(sel)}"
        row["min_md_line_similarity"] = min(
            (c["md"]["line_similarity"] for c in sel), default=None
        )
    return row


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    runs = collect(args.label)
    base = next(
        (
            r
            for r in runs
            if r["experiment"] == "A-baseline" and r["suffix"] == "default"
        ),
        None,
    )
    rows = [
        row
        for run in runs
        for mode in ("off", "on")
        if (row := row_for(run, base, mode)) is not None
    ]
    write_json(args.out / "comparison.json", rows)

    lines = [
        f"# Comparison for `{args.label}`",
        "",
        "Speed-up = A-baseline time / experiment time (sum of warm medians, same documents).",
        "",
        "| experiment | variant | OCR | docs | pages/s | speed-up | noise? | layout x | table x | OCR x "
        "| cold mean s | peak RSS MiB | md exact vs A |",
        "|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|",
    ]

    def fmt(value: float | None, digits: int = 2) -> str:
        return "-" if value is None else f"{value:.{digits}f}"

    for r in rows:
        st = r.get("stage_speedup", {})
        lines.append(
            f"| {r['experiment']} | {r['suffix']} | {r['ocr']} | {r['documents']} "
            f"| {r['pages_per_s']:.3f} | {fmt(r.get('speedup'))} "
            f"| {'yes' if r.get('within_noise') else 'no'} "
            f"| {fmt(st.get('layout'))} | {fmt(st.get('table'))} | {fmt(st.get('ocr'))} "
            f"| {r['cold_mean_s']:.1f} | {r['peak_rss_max_mib']:.0f} | {r.get('md_exact', '-')} |"
        )
    (args.out / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
