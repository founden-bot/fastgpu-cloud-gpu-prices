#!/usr/bin/env python3
"""
FastGPU 2027 Cloud GPU Price-per-VRAM/Hour Benchmark CLI (zero external dependencies).

Fetches live whole-card cloud GPU $/GB-VRAM/hr, 730-hour monthly $/GB-VRAM, and memory
bandwidth per dollar (GB/s per $/hr) directly from FastGPU's keyless public API:
  https://fastgpu.co/api/v1/vram-benchmark

Usage:
  python3 vram_price_benchmark.py
  python3 vram_price_benchmark.py --min-vram 80 --sort bandwidth_per_dollar
  python3 vram_price_benchmark.py --tier flagship --pricing spot
  python3 vram_price_benchmark.py --gpu h100-sxm --format markdown
  python3 vram_price_benchmark.py --min-vram 141 --format csv
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

API_URL = "https://fastgpu.co/api/v1/vram-benchmark"
PAGE_URL = "https://fastgpu.co/gpu-price-per-vram?utm_source=github&utm_medium=cli&utm_campaign=vram-benchmark-2027"


def fetch(params: dict) -> str:
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None and v != ""})
    url = f"{API_URL}?{qs}" if qs else API_URL
    req = urllib.request.Request(url, headers={"User-Agent": "fastgpu-vram-benchmark-cli/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Live 2027 Cloud GPU $/GB-VRAM/hr & GB/s-per-dollar benchmark (FastGPU).")
    parser.add_argument("--gpu", help="GPU slug or family (e.g. h100-sxm, b200, h200, rtx-5090, rtx-pro-6000)")
    parser.add_argument("--min-vram", type=int, help="Minimum usable VRAM in GB (e.g. 24, 32, 48, 80, 96, 141, 180)")
    parser.add_argument("--tier", choices=["flagship", "datacenter", "prosumer", "entry"], help="Filter by GPU tier")
    parser.add_argument("--vendor", choices=["NVIDIA", "AMD"], help="Filter by silicon vendor")
    parser.add_argument("--pricing", choices=["on-demand", "spot"], default="on-demand", help="Pricing basis (default: on-demand)")
    parser.add_argument(
        "--sort",
        choices=["usd_per_gb_vram_hr", "bandwidth_per_dollar", "usd_hr", "vram_gb", "tflops_per_dollar"],
        default="usd_per_gb_vram_hr",
        help="Ranking order",
    )
    parser.add_argument("--single-gpu", action="store_true", help="Require 1x single-GPU rentable offers")
    parser.add_argument("--in-stock", action="store_true", help="Require freshly confirmed positive stock")
    parser.add_argument("--limit", type=int, default=15, help="Rows to print (default: 15)")
    parser.add_argument("--format", choices=["table", "json", "markdown", "csv"], default="table", help="Output format")
    args = parser.parse_args()

    params = {
        "gpu": args.gpu,
        "min_vram": args.min_vram,
        "tier": args.tier,
        "vendor": args.vendor,
        "pricing": args.pricing,
        "sort": args.sort,
        "single_gpu": "true" if args.single_gpu else None,
        "in_stock": "true" if args.in_stock else None,
        "limit": args.limit,
        "format": args.format if args.format in ("markdown", "csv") else "json",
    }

    raw = fetch(params)
    if args.format in ("json", "markdown", "csv"):
        sys.stdout.write(raw)
        if not raw.endswith("\n"):
            sys.stdout.write("\n")
        return 0

    data = json.loads(raw)
    if "error" in data:
        sys.stderr.write(f"Error: {data['error']}\n")
        return 1

    print(f"FastGPU 2027 Cloud GPU Price-per-VRAM/Hour Benchmark ({data.get('pricing')}, sort={data.get('sort')})")
    print(f"Updated: {data.get('updated_at')} | Live clouds: {data.get('live_providers')} | GPUs shown: {data.get('count')}")
    print("")
    header = f"{'GPU':<16} {'VRAM':>6} {'$/hr':>8} {'$/GB-hr':>9} {'$/GB-mo':>9} {'GB/s/$':>9}  {'Top Cloud'}"
    print(header)
    print("-" * len(header))
    for g in data.get("gpus", []):
        per_gb = g.get("usd_per_gb_vram_hr")
        per_gb_str = f"${per_gb:.4f}" if per_gb is not None and per_gb < 0.01 else (f"${per_gb:.3f}" if per_gb is not None else "n/a")
        bw = g.get("bandwidth_gbs_per_usd_hr")
        bw_str = f"{bw:,.0f}" if bw is not None else "n/a"
        top = g.get("top_cloud") or {}
        cloud_str = f"{top.get('provider')} (${top.get('usd_hr'):.2f}/hr)" if top.get("provider") else g.get("market_floor_provider", "")
        print(
            f"{str(g.get('gpu')):<16} {str(g.get('vram_gb')) + 'GB':>6} ${g.get('usd_hr', 0):>7.2f} {per_gb_str:>9} ${g.get('usd_per_gb_vram_month', 0):>8.2f} {bw_str:>9}  {cloud_str}"
        )
    print("")
    print(f"Interactive benchmark & instant deploy: {PAGE_URL}")
    print("Markdown feed: https://fastgpu.co/gpu-price-per-vram.md | MCP: https://fastgpu.co/api/mcp")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
