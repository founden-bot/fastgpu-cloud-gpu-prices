#!/usr/bin/env python3
"""
FastGPU Q1 2027 Cloud GPU Picker CLI (zero dependencies, Python 3.8+).

Queries live real-time cloud GPU rates from https://fastgpu.co/api/v1/gpus and computes:
  - Minimum VRAM required for LLM serving (vLLM / batch), LoRA/full fine-tuning, or ComfyUI
  - Live $/hr and monthly total across flagship GPUs (B200, H200, H100, L40S, RTX 5090, RTX 4090, A100, MI350X)
  - Roofline $/1M output tokens for vLLM and offline batch inference
  - Pre-filled interactive URLs for https://fastgpu.co/calculator (on-demand, spot, flat monthly, regions, $0 egress)

Usage:
  python3 pick_gpu.py --model qwen4-35b-a3b --workload vllm --hours 300
  python3 pick_gpu.py --model llama-3-3-70b --workload batch --quant int4 --hours 100
  python3 pick_gpu.py --vram 80 --hours 730
  python3 pick_gpu.py --model flux-sdxl --workload comfyui --hours 40
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import urllib.parse
import urllib.request

API_URL = "https://fastgpu.co/api/v1/gpus"
UTM = "utm_source=github&utm_medium=cli&utm_campaign=q1-gpu-picker"

# Reference memory bandwidth (GB/s) for roofline $/1M-token estimates
BANDWIDTH_GBS = {
    "b300": 8000,
    "b200": 8000,
    "h200": 4800,
    "h100-sxm": 3350,
    "h100-pcie": 2000,
    "h100-nvl": 3900,
    "a100-80gb": 2039,
    "mi350x": 8000,
    "mi300x": 5300,
    "rtx-pro-6000": 1792,
    "rtx-5090": 1792,
    "rtx-4090": 1008,
    "l40s": 864,
    "l40": 864,
    "a40": 696,
    "rtx-3090": 936,
}

MODELS = {
    "qwen4-35b-a3b": {"label": "Qwen4-35B-A3B", "params_b": 57.5, "active_b": 3.0, "quant": "int4", "workload": "vllm"},
    "muse-glimmer-1-5-30b": {"label": "Muse-Glimmer-1.5-30B", "params_b": 29.8, "active_b": 29.8, "quant": "int4", "workload": "vllm"},
    "deepseek-v4-1-flash": {"label": "DeepSeek-V4.1-Flash", "params_b": 763.2, "active_b": 16.0, "quant": "int4", "workload": "vllm"},
    "llama-3-3-70b": {"label": "Llama 3.3 70B", "params_b": 70.0, "active_b": 70.0, "quant": "int4", "workload": "vllm"},
    "qwen3-32b": {"label": "Qwen3 32B", "params_b": 32.8, "active_b": 32.8, "quant": "fp8", "workload": "vllm"},
    "deepseek-r1-32b": {"label": "DeepSeek-R1 32B", "params_b": 32.0, "active_b": 32.0, "quant": "int4", "workload": "vllm"},
    "ltx-2-video": {"label": "LTX-2.5 Video (ComfyUI)", "params_b": 19.0, "active_b": 19.0, "quant": "fp8", "workload": "comfyui", "fixed_overhead": 5.0},
    "flux-sdxl": {"label": "FLUX.1 / FLUX.2 (ComfyUI)", "params_b": 12.0, "active_b": 12.0, "quant": "fp8", "workload": "comfyui", "fixed_overhead": 5.0},
    "wan-2-2-video": {"label": "Wan 2.2 Video (ComfyUI)", "params_b": 14.0, "active_b": 14.0, "quant": "fp8", "workload": "comfyui", "fixed_overhead": 5.5},
}

QUANT_BYTES = {"int4": 0.55, "fp8": 1.0, "fp16": 2.0}
FLAGSHIP_ORDER = [
    "b200", "h200", "h100-sxm", "h100-pcie", "mi350x", "rtx-pro-6000",
    "a100-80gb", "l40s", "rtx-5090", "rtx-4090", "a40", "rtx-3090",
]


def estimate_vram(params_b: float, quant: str, workload: str, context_k: int = 8, fixed_overhead: float | None = None) -> int:
    if workload == "full":
        return math.ceil(params_b * 16.0 + max(4.0, params_b * 0.6))
    bpp = QUANT_BYTES[quant]
    weights = params_b * bpp * 1.05
    if fixed_overhead is not None and workload in ("vllm", "batch", "comfyui"):
        return math.ceil(weights + fixed_overhead + weights * 0.1)
    kv = max(1.5, params_b * 0.0045 * context_k * (1.5 if workload == "batch" else 1.0))
    runtime = max(1.5, weights * 0.12)
    lora = max(4.0, params_b * 0.35) if workload == "lora" else 0.0
    return math.ceil(weights + kv + runtime + lora)


def estimate_usd_per_m_tok(slug: str, gpu_count: int, hourly_usd: float, active_b: float, quant: str, workload: str) -> tuple[int, float] | None:
    if workload not in ("vllm", "batch"):
        return None
    bw = BANDWIDTH_GBS.get(slug)
    if not bw or hourly_usd <= 0:
        return None
    tp_scale = {1: 1.0, 2: 1.72, 4: 3.05}.get(gpu_count, 5.4)
    eff_bw = bw * 0.55 * tp_scale
    active_gb = max(0.5, active_b * QUANT_BYTES[quant])
    batch_factor = 4.0 if workload == "batch" else 2.4
    tps = max(5, round((eff_bw / active_gb) * batch_factor))
    usd_per_m = (hourly_usd / (tps * 3600.0)) * 1_000_000.0
    return tps, round(usd_per_m, 2)


def fetch_live_gpus() -> list[dict]:
    req = urllib.request.Request(API_URL, headers={"User-Agent": "fastgpu-q1-gpu-picker/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload.get("gpus", [])


def main() -> int:
    parser = argparse.ArgumentParser(description="Live Q1 2027 Cloud GPU Picker powered by FastGPU")
    parser.add_argument("--model", choices=sorted(MODELS.keys()), default="qwen4-35b-a3b", help="Model preset")
    parser.add_argument("--vram", type=int, default=None, help="Direct VRAM target in GB (overrides --model)")
    parser.add_argument("--workload", choices=["vllm", "batch", "lora", "full", "comfyui"], default=None)
    parser.add_argument("--quant", choices=["int4", "fp8", "fp16"], default=None)
    parser.add_argument("--hours", type=int, default=300, help="Monthly runtime hours (e.g. 40, 100, 300, 730)")
    parser.add_argument("--billing", choices=["on-demand", "spot", "reserved"], default="on-demand")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    preset = MODELS[args.model]
    workload = args.workload or preset["workload"]
    quant = args.quant or preset["quant"]
    if args.vram is not None:
        vram_needed = max(8, args.vram)
        title = f"{vram_needed} GB VRAM target"
        active_b = None
    else:
        vram_needed = estimate_vram(
            preset["params_b"],
            quant,
            workload,
            fixed_overhead=preset.get("fixed_overhead"),
        )
        title = f"{preset['label']} ({quant.upper()}, {workload})"
        active_b = preset["active_b"]

    gpus = fetch_live_gpus()
    by_slug = {g["slug"]: g for g in gpus if g.get("cheapest_usd_hr")}

    valid_counts = [1] if workload == "comfyui" else [1, 2, 4, 8]
    rows = []
    for slug in FLAGSHIP_ORDER:
        g = by_slug.get(slug)
        if not g:
            continue
        vram_per = int(g.get("vram_gb") or 0)
        if vram_per <= 0:
            continue
        min_count = int(g.get("cheapest_min_gpu_count") or 1)
        needed = math.ceil(vram_needed / vram_per)
        gpu_count = next((c for c in valid_counts if c >= needed and c >= min_count), None)
        if gpu_count is None:
            continue
        hr = float(g["cheapest_usd_hr"]) * gpu_count
        total = hr * args.hours
        tok = estimate_usd_per_m_tok(slug, gpu_count, hr, active_b, quant, workload) if active_b else None
        rows.append({
            "gpu": g["gpu"],
            "slug": slug,
            "gpu_count": gpu_count,
            "total_vram_gb": vram_per * gpu_count,
            "provider": g["cheapest_provider"],
            "availability": g.get("cheapest_availability", "unknown"),
            "hourly_usd": round(hr, 2),
            "period_usd": round(total, 2),
            "tok_per_s": tok[0] if tok else None,
            "usd_per_1m_tok": tok[1] if tok else None,
            "gpu_page": f"https://fastgpu.co/gpus/{slug}?{UTM}",
        })

    rows.sort(key=lambda r: (r["hourly_usd"], r["total_vram_gb"]))

    q = {"workload": workload, "hours": str(args.hours)}
    if args.vram is not None:
        q["vram"] = str(vram_needed)
    else:
        q["model"] = args.model
        q["quant"] = quant
    if args.billing != "on-demand":
        q["billing"] = args.billing
    calc_url = f"https://fastgpu.co/calculator?{urllib.parse.urlencode(q)}&{UTM}"

    if args.as_json:
        print(json.dumps({
            "scenario": title,
            "vram_gb": vram_needed,
            "hours": args.hours,
            "calculator_url": calc_url,
            "spot_comparison_url": f"https://fastgpu.co/spot-vs-on-demand?{UTM}",
            "templates_url": f"https://fastgpu.co/one-click-gpu-setups?{UTM}",
            "matches": rows[:8],
        }, indent=2))
        return 0

    print(f"FastGPU Q1 2027 Live GPU Picker: {title}")
    print(f"Minimum VRAM: {vram_needed} GB | Runtime: {args.hours} h/mo\n")
    hdr = f"{'Setup':<20} {'VRAM':>6} {'Cloud (floor)':<16} {'$/hr':>8} {f'{args.hours}h total':>11} {'$/1M tok':>10}"
    print(hdr)
    print("-" * len(hdr))
    for r in rows[:8]:
        tok_s = f"${r['usd_per_1m_tok']:.2f}" if r["usd_per_1m_tok"] is not None else "n/a"
        print(
            f"{str(r['gpu_count']) + 'x ' + r['gpu']:<20} "
            f"{str(r['total_vram_gb']) + 'GB':>6} "
            f"{r['provider']:<16} "
            f"${r['hourly_usd']:>7.2f} "
            f"${r['period_usd']:>10,.2f} "
            f"{tok_s:>10}"
        )

    print("\nInteractive in-stock paying clouds, Spot vs On-Demand & Flat Monthly breakdown:")
    print(f"  Calculator:       {calc_url}")
    print(f"  Spot vs On-Demand: https://fastgpu.co/spot-vs-on-demand?{UTM}")
    print(f"  1-Click Templates: https://fastgpu.co/one-click-gpu-setups?{UTM}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
