#!/usr/bin/env python3
"""Zero-dependency Python CLI & independent math verifier for short, repeated GPU jobs.

Usage:
    python3 check.py --preset ci-cuda-eval
    python3 check.py --preset whisper-short-batches --runs 60
    python3 check.py --gpu t4 --work-seconds 20 --overhead-seconds 10 --runs 100
"""
import argparse
import csv
import io
import json
import math
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API_BASE = os.environ.get("FASTGPU_API_BASE", "https://fastgpu.co").rstrip("/")

PRESETS = {
    "ci-cuda-eval": {"label": "CI / PR CUDA test & eval run", "gpu": "h100-sxm", "gpus": 1, "work": 150, "overhead": 30, "runs": 40},
    "comfyui-ltx-burst": {"label": "ComfyUI LTX-2.5 5s video clip burst", "gpu": "rtx-pro-6000", "gpus": 1, "work": 20, "overhead": 31, "runs": 40},
    "whisper-short-batches": {"label": "Whisper large-v3 10-min audio batch", "gpu": "a100-80gb", "gpus": 1, "work": 9, "overhead": 20, "runs": 60},
    "paddleocr-pdf-batch": {"label": "PaddleOCR-VL 250-page PDF batch", "gpu": "rtx-4090", "gpus": 1, "work": 217, "overhead": 30, "runs": 30},
    "b200-short-eval": {"label": "B200 checkpoint & kernel eval burst", "gpu": "b200", "gpus": 1, "work": 150, "overhead": 30, "runs": 30},
    "t4-burst-inference": {"label": "T4 30-second burst inference / embedding", "gpu": "t4", "gpus": 1, "work": 20, "overhead": 10, "runs": 100},
}


def shown_usd(n: float) -> float:
    return math.ceil(n * 100.0 - 1e-9) / 100.0


def fmt_money(n: float) -> str:
    return "<$0.01" if 0 < n < 0.01 else f"${shown_usd(n):.2f}"


def recompute_billed_seconds(actual_s: float, increment: str, min_s: int, rounding: str) -> int:
    if actual_s <= 0:
        return 0
    step = 1 if increment == "per-second" else 60 if increment == "per-minute" else 3600
    units = actual_s / step
    whole = math.floor(units + 1e-9) if rounding == "down" else math.ceil(units - 1e-9)
    return max(max(whole, 1) * step, int(min_s or 0))


def verify_row(row: dict, actual_s: float, runs: float) -> None:
    expected = recompute_billed_seconds(
        actual_s, row["meter_increment"], row.get("minimum_seconds", 0), row.get("rounding", "up")
    )
    if expected != row["billed_seconds_per_run"]:
        raise SystemExit(f"Math mismatch on {row['provider']}: API={row['billed_seconds_per_run']} vs local={expected}")
    raw = float(row["machine_usd_hr"]) * expected * runs / 3600.0
    rounded = shown_usd(raw)
    if abs(rounded - float(row["total_bill_usd"])) > 0.02:
        raise SystemExit(f"Bill mismatch on {row['provider']}: API={row['total_bill_usd']} vs local={rounded:.2f}")


def compute_from_open_csv(args) -> dict:
    meters = json.loads((HERE / "meters.json").read_text())["meters"]
    preset = PRESETS.get(args.preset) if args.preset else (PRESETS["ci-cuda-eval"] if not args.gpu else None)
    gpu_slug = args.gpu or (preset["gpu"] if preset else "h100-sxm")
    gpus = args.gpus or (preset["gpus"] if preset else 1)
    work = args.work_seconds if args.work_seconds is not None else (preset["work"] if preset else 150)
    overhead = args.overhead_seconds if args.overhead_seconds is not None else (preset["overhead"] if preset else 0)
    runs = args.runs if args.runs is not None else (preset["runs"] if preset else 40)
    actual = work + overhead

    req = urllib.request.Request(f"{API_BASE}/api/v1/dataset/gpu-prices-current.csv", headers={"User-Agent": "fastgpu-short-job-py/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode()

    by_prov = {}
    updated_at = None
    gpu_name = gpu_slug
    for r in csv.DictReader(io.StringIO(text)):
        if r["offer_type"] not in ("on-demand", "community") or r["gpu_slug"] != gpu_slug:
            continue
        gpu_name = r["gpu_model"] or gpu_name
        try:
            rate = float(r["price_usd_hr"])
            min_g = max(1, int(r["min_gpu_count"] or 1))
        except ValueError:
            continue
        if rate <= 0 or min_g < gpus:
            continue
        if r["fetched_at"] and (not updated_at or r["fetched_at"] > updated_at):
            updated_at = r["fetched_at"]
        machine_hr = shown_usd(shown_usd(rate) * min_g)
        prov = r["provider"]
        if prov not in by_prov or machine_hr < by_prov[prov]["machine_usd_hr"]:
            by_prov[prov] = {
                "provider": prov,
                "provider_label": r["provider_label"] or prov,
                "gpus_billed": min_g,
                "machine_usd_hr": machine_hr,
            }

    inc_labels = {"per-second": "Per second", "per-minute": "Per minute", "per-hour": "Per hour"}
    rows = []
    for row in by_prov.values():
        m = meters.get(row["provider"])
        if not m:
            continue
        bs = recompute_billed_seconds(actual, m["increment"], m.get("minimumSeconds", 0), m.get("rounding", "up"))
        per_run = row["machine_usd_hr"] * bs / 3600.0
        total = per_run * runs
        cnt = f"&count={row['gpus_billed']}" if row["gpus_billed"] > 1 else ""
        rows.append({
            **row,
            "meter_increment": m["increment"],
            "meter_label": inc_labels.get(m["increment"], m["increment"]),
            "minimum_seconds": m.get("minimumSeconds", 0),
            "minimum_label": m.get("minimum"),
            "rounding": m.get("rounding", "up"),
            "billed_seconds_per_run": bs,
            "per_run_usd": per_run,
            "total_raw": total,
            "total_bill_usd": shown_usd(total),
            "total_bill_formatted": fmt_money(total),
            "rent_url": f"{API_BASE}/go/{row['provider']}?gpu={gpu_slug}{cnt}&src=cli-short-jobs-py",
        })

    by_hr = sorted(rows, key=lambda x: (x["machine_usd_hr"], x["provider_label"]))
    hr_rank = {r["provider"]: i + 1 for i, r in enumerate(by_hr)}
    rows.sort(key=lambda x: (x["per_run_usd"], x["machine_usd_hr"], x["provider_label"]))
    for i, r in enumerate(rows):
        r["hourly_rank"] = hr_rank[r["provider"]]
        r["bill_rank"] = i + 1

    revs = []
    for l in rows:
        if l["hourly_rank"] > 8:
            continue
        w = next((x for x in rows if x["provider"] != l["provider"] and x["machine_usd_hr"] > l["machine_usd_hr"] + 1e-9 and x["total_raw"] < l["total_raw"] - 1e-9 and l["total_raw"] / x["total_raw"] >= 1.05), None)
        if w:
            revs.append((w, l, l["total_raw"] / w["total_raw"]))
    revs.sort(key=lambda item: (0 if item[1]["hourly_rank"] == 1 else 1, -item[2]))
    headline = None
    if revs:
        w, l, mult = revs[0]
        headline = {
            "explanation": f"{l['provider_label']} is cheaper per hour (${l['machine_usd_hr']:.2f}/hr, #{l['hourly_rank']} hourly) than {w['provider_label']} (${w['machine_usd_hr']:.2f}/hr, #{w['hourly_rank']} hourly), yet costs {mult:.1f}x more for {runs} starts of {actual}s ({l['total_bill_formatted']} vs {w['total_bill_formatted']}) because it bills {l['billed_seconds_per_run']}s per start."
        }

    return {
        "updated_at": updated_at,
        "calculator_url": f"{API_BASE}/gpu-cost-calculator?gpu={gpu_slug}&minutes={round(work/60, 2)}&overhead={overhead}&runs={runs}",
        "workload": {"label": preset["label"] if preset else f"{gpus}x {gpu_name}", "gpu": gpu_name, "gpus": gpus, "work_seconds": work, "overhead_seconds": overhead, "actual_seconds_per_run": actual, "runs": runs},
        "summary": {"headline_reversal": headline},
        "providers": rows[: args.limit],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Compare actual cloud GPU bills for short, repeated jobs.")
    ap.add_argument("--preset", help="Preset: ci-cuda-eval, comfyui-ltx-burst, whisper-short-batches, paddleocr-pdf-batch, b200-short-eval, t4-burst-inference")
    ap.add_argument("--gpu", help="GPU slug (e.g. h100-sxm, a100-80gb, rtx-4090, rtx-pro-6000, b200, t4)")
    ap.add_argument("--gpus", type=int, default=1, help="GPUs per run (1, 2, 4, or 8)")
    ap.add_argument("--work-seconds", type=float, help="Active GPU compute seconds per run")
    ap.add_argument("--overhead-seconds", type=float, help="Startup/model-load seconds per run")
    ap.add_argument("--runs", type=float, help="Number of repeated starts")
    ap.add_argument("--limit", type=int, default=12, help="Rows to show")
    ap.add_argument("--no-verify-math", action="store_true", help="Skip independent local meter audit")
    ap.add_argument("--json", action="store_true", help="Print raw JSON response")
    args = ap.parse_args()

    qs = {"src": "cli-short-jobs-py", "limit": str(args.limit)}
    if args.preset:
        qs["preset"] = args.preset
    if args.gpu:
        qs["gpu"] = args.gpu
    if args.gpus > 1:
        qs["gpus"] = str(args.gpus)
    if args.work_seconds is not None:
        qs["work_seconds"] = str(args.work_seconds)
    if args.overhead_seconds is not None:
        qs["overhead_seconds"] = str(args.overhead_seconds)
    if args.runs is not None:
        qs["runs"] = str(args.runs)

    url = f"{API_BASE}/api/v1/short-job-cost?{urllib.parse.urlencode(qs)}"
    data = None
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "fastgpu-short-job-py/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except Exception:
        data = None
    if not data or data.get("error"):
        data = compute_from_open_csv(args)

    w = data["workload"]
    if not args.no_verify_math:
        for row in data["providers"]:
            verify_row(row, w["actual_seconds_per_run"], w["runs"])

    if args.json:
        print(json.dumps(data, indent=2))
        return

    print(f"\nWorkload : {w['label']}")
    print(f"GPU      : {w['gpus']}x {w['gpu']} | {w['work_seconds']}s compute + {w['overhead_seconds']}s startup = {w['actual_seconds_per_run']}s/start x {w['runs']} runs")
    print(f"Updated  : {data.get('updated_at', 'live')} | Math audit: {'skipped' if args.no_verify_math else 'VERIFIED'}")

    rev = (data.get("summary") or {}).get("headline_reversal")
    if rev:
        print(f"\nRanking reversal:\n  {rev['explanation']}")

    print(f"\n{'Bill#':<6} {'Hr#':<5} {'Provider':<18} {'$/hr':>8}  {'Meter':<24} {'Billed':>8} {'Total':>9}  Rent URL")
    print("-" * 120)
    for p in data["providers"]:
        meter = f"{p['meter_label']} ({p['minimum_label']})" if p.get("minimum_label") else p["meter_label"]
        print(
            f"#{p['bill_rank']:<5} #{p['hourly_rank']:<4} {p['provider_label'][:17]:<18} "
            f"${p['machine_usd_hr']:>7.2f}  {meter[:23]:<24} {p['billed_seconds_per_run']:>7}s {p['total_bill_formatted']:>9}  {p['rent_url']}"
        )

    print(f"\nInteractive calculator: {data['calculator_url']}")
    print("Some of the links are from our partners. We might earn a commission if you click one.\n")


if __name__ == "__main__":
    main()
