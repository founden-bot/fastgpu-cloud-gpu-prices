#!/usr/bin/env python3
"""
FastGPU 2027 Cloud GPU Price-per-VRAM/Hour Benchmark CLI (zero external dependencies).

Fetches live whole-card cloud GPU $/GB-VRAM/hr, 730-hour monthly $/GB-VRAM, memory bandwidth
per dollar (GB/s per $/hr), and side-by-side H100 / A100 / RTX 4090 / RTX 5090 cloud rates
directly from FastGPU's keyless public endpoints:
  - Primary:  https://fastgpu.co/api/v1/vram-benchmark
  - Fallback: https://fastgpu.co/api/v1/gpus + https://fastgpu.co/api/v1/dataset/gpu-prices-current.csv

Usage:
  python3 vram_price_benchmark.py
  python3 vram_price_benchmark.py --compare-clouds
  python3 vram_price_benchmark.py --min-vram 80 --sort bandwidth_per_dollar
  python3 vram_price_benchmark.py --tier flagship --pricing spot
  python3 vram_price_benchmark.py --gpu h100-sxm --format markdown
  python3 vram_price_benchmark.py --min-vram 24 --format csv
"""
import argparse
import csv
import io
import json
import math
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://fastgpu.co/api/v1/vram-benchmark"
GPUS_URL = "https://fastgpu.co/api/v1/gpus"
OFFERS_CSV_URL = "https://fastgpu.co/api/v1/dataset/gpu-prices-current.csv"
PAGE_URL = "https://fastgpu.co/gpu-price-per-vram?utm_source=github&utm_medium=cli&utm_campaign=vram-benchmark-2027"
UTM = "utm_source=github&utm_medium=cli&utm_campaign=vram-benchmark-2027"

BW_MAP = {
    "b300": 8000, "b200": 7700, "h200": 4800, "h100-sxm": 3350, "h100-nvl": 3900,
    "h100-pcie": 2000, "a100-80gb": 2039, "a100-40gb": 1555, "rtx-pro-6000": 1597,
    "l40s": 864, "l40": 864, "a40": 696, "a6000": 768, "rtx-6000-ada": 960,
    "rtx-5090": 1792, "rtx-4090": 1008, "rtx-3090": 936, "rtx-4080": 717,
    "rtx-5080": 960, "rtx-a5000": 768, "rtx-a4000": 448, "l4": 300, "t4": 320,
    "v100-32gb": 900, "v100-16gb": 900, "mi300x": 5300, "mi325x": 6000,
    "mi350x": 8000, "mi355x": 8000, "mi250x": 3277, "a10": 600, "a10g": 600,
    "gh200": 4000, "rtx-4000-ada": 360, "rtx-2000-ada": 224,
}

TOP_CLOUDS = ["packet", "vast", "runpod", "vultr", "lium", "clore", "everxcloud", "quickpod"]
FLAGSHIP_SLUGS = [
    "rtx-4090", "rtx-5090", "rtx-pro-6000", "a100-80gb", "l40s",
    "h100-sxm", "h100-pcie", "h100-nvl", "h200", "b200", "b300",
    "a40", "rtx-3090", "mi300x", "mi355x",
]


def http_get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "fastgpu-vram-benchmark-cli/2.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def try_primary_api(params: dict) -> str | None:
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None and v != ""})
    url = f"{API_URL}?{qs}" if qs else API_URL
    try:
        return http_get(url)
    except urllib.error.HTTPError as e:
        if e.code in (404, 502, 503):
            return None
        raise


def compute_from_live_feeds(args) -> dict:
    gpus_data = json.loads(http_get(GPUS_URL))
    offers_csv = http_get(OFFERS_CSV_URL)
    offers = list(csv.DictReader(io.StringIO(offers_csv)))

    by_slug = {}
    for o in offers:
        slug = (o.get("gpu_slug") or "").strip().lower()
        try:
            hr = float(o["price_usd_hr"])
        except Exception:
            continue
        if not slug or hr <= 0:
            continue
        o["_hr"] = hr
        by_slug.setdefault(slug, []).append(o)

    rows = []
    for g in gpus_data.get("gpus", []):
        slug = g["slug"]
        vram = int(g.get("vram_gb") or 0)
        if vram <= 0:
            continue
        if args.min_vram and vram < args.min_vram:
            continue
        if args.tier and (g.get("tier") or "").lower() != args.tier.lower():
            continue
        if args.vendor and (g.get("vendor") or "").lower() != args.vendor.lower():
            continue
        if args.gpu and args.gpu.lower() not in (slug, g.get("gpu", "").lower()):
            continue

        g_offers = by_slug.get(slug, [])
        if args.single_gpu:
            g_offers = [o for o in g_offers if int(float(o.get("min_gpu_count") or 1)) == 1]

        od = sorted([o for o in g_offers if o.get("offer_type") in ("on-demand", "community")], key=lambda x: x["_hr"])
        sp = sorted([o for o in g_offers if o.get("offer_type") == "spot"], key=lambda x: x["_hr"])

        if args.pricing == "spot":
            if not sp:
                continue
            active_hr = sp[0]["_hr"]
            active_prov = sp[0]["provider_label"]
            active_slug = sp[0]["provider"]
        else:
            active_hr = float(g.get("cheapest_usd_hr") or (od[0]["_hr"] if od else 0))
            if args.single_gpu and od:
                active_hr = od[0]["_hr"]
                active_prov = od[0]["provider_label"]
                active_slug = od[0]["provider"]
            else:
                active_prov = g.get("cheapest_provider") or (od[0]["provider_label"] if od else "")
                active_slug = od[0]["provider"] if od else ""

        if active_hr <= 0:
            continue

        bw = BW_MAP.get(slug, 0)
        usd_gb_hr = active_hr / vram
        usd_gb_mo = usd_gb_hr * 730.0
        bw_per_usd = (bw / active_hr) if bw else 0.0

        cloud_rates = {}
        for p in TOP_CLOUDS:
            p_od = [o for o in od if o.get("provider") == p]
            if p_od:
                cloud_rates[p] = round(p_od[0]["_hr"], 2)

        best_cloud = None
        for p in ("packet", "vast", "runpod", "lium", "clore", "everxcloud", "vultr"):
            p_od = [o for o in od if o.get("provider") == p]
            if p_od:
                cand = p_od[0]
                if best_cloud is None or cand["_hr"] < best_cloud["usd_hr"]:
                    best_cloud = {
                        "provider": cand["provider"],
                        "provider_label": cand["provider_label"],
                        "usd_hr": round(cand["_hr"], 2),
                        "launch_url": f"https://fastgpu.co/providers/{cand['provider']}/{slug}?{UTM}",
                    }

        rows.append({
            "gpu": g["gpu"],
            "slug": slug,
            "vendor": g.get("vendor", ""),
            "tier": g.get("tier", ""),
            "vram_gb": vram,
            "mem_bandwidth_gbs": bw,
            "active_usd_hr": round(active_hr, 2),
            "active_provider": active_prov,
            "active_usd_per_gb_vram_hr": round(usd_gb_hr, 4),
            "active_usd_per_gb_vram_month": round(usd_gb_mo, 2),
            "active_bandwidth_gbs_per_usd_hr": round(bw_per_usd, 1),
            "spot_usd_hr": round(sp[0]["_hr"], 2) if sp else None,
            "cloud_rates": cloud_rates,
            "best_cloud": best_cloud,
            "page_url": f"https://fastgpu.co/gpus/{slug}?{UTM}",
        })

    if args.sort == "bandwidth_per_dollar":
        rows.sort(key=lambda r: r["active_bandwidth_gbs_per_usd_hr"], reverse=True)
    elif args.sort == "usd_hr":
        rows.sort(key=lambda r: r["active_usd_hr"])
    elif args.sort == "vram_gb":
        rows.sort(key=lambda r: r["vram_gb"], reverse=True)
    else:
        rows.sort(key=lambda r: r["active_usd_per_gb_vram_hr"])

    return {
        "updated_at": gpus_data.get("updated_at"),
        "live_providers": len({o.get("provider") for o in offers if o.get("provider")}),
        "live_models": len(gpus_data.get("gpus", [])),
        "pricing": args.pricing,
        "sort": args.sort,
        "rows": rows,
    }


def render_cloud_matrix(data: dict) -> None:
    by_slug = {r["slug"]: r for r in data["rows"]}
    print(f"FastGPU Live Cloud GPU Comparison (updated {data.get('updated_at')}, {data.get('live_providers')} providers)")
    print("H100 / A100 / RTX 4090 / RTX 5090 / B200 / H200 / RTX PRO 6000: Live $/hr & $/GB-VRAM/hr\n")
    hdr = f"{'GPU':<14} {'VRAM':>5} {'$/GB-hr':>8} {'Packet.ai':>10} {'Vast.ai':>9} {'RunPod':>9} {'Vultr':>9} {'Spot':>8}  Live Launch"
    print(hdr)
    print("-" * len(hdr))
    for slug in ["rtx-4090", "rtx-5090", "rtx-pro-6000", "a100-80gb", "l40s", "h100-sxm", "h100-pcie", "h200", "b200"]:
        r = by_slug.get(slug)
        if not r:
            continue
        cr = r.get("cloud_rates", {})
        fmt = lambda v: f"${v:.2f}/hr" if v is not None else "-"
        launch = (r.get("best_cloud") or {}).get("launch_url") or r["page_url"]
        print(
            f"{r['gpu']:<14} {r['vram_gb']:>3}GB "
            f"${r['active_usd_per_gb_vram_hr']:>6.4f} "
            f"{fmt(cr.get('packet')):>10} {fmt(cr.get('vast')):>9} {fmt(cr.get('runpod')):>9} "
            f"{fmt(cr.get('vultr')):>9} {fmt(r.get('spot_usd_hr')):>8}  {launch}"
        )
    print("\nStarter tips:")
    print(f"  - RunPod: #1 cheapest H100 PCIe ($1.99/hr) + $10 bonus on Google sign-up & $10 deposit -> https://fastgpu.co/providers/runpod/h100-pcie?{UTM}")
    print(f"  - Vultr: $300 free credit for new accounts (125 hrs A100 80GB or 175 hrs A40 48GB) -> https://fastgpu.co/free-gpu-credits/vultr?{UTM}")
    print("  - Some of the links are from our partners. We might earn a commission if you click one.")


def render_table(data: dict, limit: int) -> None:
    rows = data["rows"][:limit]
    print(f"FastGPU 2027 Cloud GPU $/GB-VRAM/hr Benchmark ({data.get('pricing')}, sort={data.get('sort')})")
    print(f"Updated: {data.get('updated_at')} | {data.get('live_providers')} live providers | {data.get('live_models')} models\n")
    hdr = f"{'GPU':<15} {'VRAM':>5} {'$/hr':>7} {'$/GB-hr':>8} {'$/GB-mo':>8} {'GB/s/$':>8}  {'Best Instant Cloud':<22}  Link"
    print(hdr)
    print("-" * len(hdr))
    for r in rows:
        bc = r.get("best_cloud")
        cloud_str = f"{bc['provider_label']} (${bc['usd_hr']:.2f}/hr)" if bc else r.get("active_provider", "-")
        link = bc["launch_url"] if bc else r["page_url"]
        bw_str = f"{r['active_bandwidth_gbs_per_usd_hr']:,.0f}" if r.get("active_bandwidth_gbs_per_usd_hr") else "-"
        print(
            f"{r['gpu']:<15} {r['vram_gb']:>3}GB "
            f"${r['active_usd_hr']:>5.2f} "
            f"${r['active_usd_per_gb_vram_hr']:>6.4f} "
            f"${r['active_usd_per_gb_vram_month']:>6.2f} "
            f"{bw_str:>8}  {cloud_str:<22}  {link}"
        )
    print(f"\nFull interactive comparison: {PAGE_URL}")
    print("Some of the links are from our partners. We might earn a commission if you click one.")


def render_markdown(data: dict, limit: int) -> None:
    rows = data["rows"][:limit]
    print(f"### Live Cloud GPU $/GB-VRAM/hr Benchmark ({data.get('updated_at')})\n")
    print("| GPU | VRAM | Live Floor | $/GB-VRAM/hr | GB/s per $ | Top Instant Cloud |")
    print("| --- | ---: | ---: | ---: | ---: | --- |")
    for r in rows:
        bc = r.get("best_cloud")
        cloud_md = f"[{bc['provider_label']} (${bc['usd_hr']:.2f}/hr)]({bc['launch_url']})" if bc else r.get("active_provider", "-")
        bw_str = f"{r['active_bandwidth_gbs_per_usd_hr']:,.0f} GB/s" if r.get("active_bandwidth_gbs_per_usd_hr") else "-"
        print(
            f"| [{r['gpu']}]({r['page_url']}) | {r['vram_gb']} GB | ${r['active_usd_hr']:.2f}/hr | "
            f"${r['active_usd_per_gb_vram_hr']:.4f} | {bw_str} | {cloud_md} |"
        )
    print("\n*Some of the links are from our partners. We might earn a commission if you click one.*")


def render_csv(data: dict, limit: int) -> None:
    rows = data["rows"][:limit]
    w = csv.writer(sys.stdout)
    w.writerow(["gpu", "slug", "vram_gb", "active_usd_hr", "usd_per_gb_vram_hr", "usd_per_gb_vram_month", "bandwidth_gbs_per_usd_hr", "best_cloud", "best_cloud_usd_hr", "launch_url"])
    for r in rows:
        bc = r.get("best_cloud") or {}
        w.writerow([
            r["gpu"], r["slug"], r["vram_gb"], r["active_usd_hr"],
            r["active_usd_per_gb_vram_hr"], r["active_usd_per_gb_vram_month"],
            r["active_bandwidth_gbs_per_usd_hr"], bc.get("provider_label", ""),
            bc.get("usd_hr", ""), bc.get("launch_url", r["page_url"]),
        ])


def main() -> int:
    parser = argparse.ArgumentParser(description="Live 2027 Cloud GPU $/GB-VRAM/hr & H100/A100/RTX-4090 benchmark (FastGPU).")
    parser.add_argument("--gpu", help="GPU slug or family (e.g. h100-sxm, a100-80gb, rtx-4090, rtx-5090, b200)")
    parser.add_argument("--min-vram", type=int, help="Minimum usable VRAM in GB (e.g. 24, 32, 48, 80, 96, 141, 180)")
    parser.add_argument("--tier", choices=["flagship", "datacenter", "prosumer", "entry"], help="Filter by GPU tier")
    parser.add_argument("--vendor", choices=["NVIDIA", "AMD"], help="Filter by silicon vendor")
    parser.add_argument("--pricing", choices=["on-demand", "spot"], default="on-demand", help="Pricing basis (default: on-demand)")
    parser.add_argument(
        "--sort",
        choices=["usd_per_gb_vram_hr", "bandwidth_per_dollar", "usd_hr", "vram_gb"],
        default="usd_per_gb_vram_hr",
        help="Ranking order",
    )
    parser.add_argument("--single-gpu", action="store_true", help="Require 1x single-GPU rentable offers")
    parser.add_argument("--compare-clouds", action="store_true", help="Show H100/A100/RTX-4090/5090/B200 matrix across Packet.ai, Vast.ai, RunPod, Vultr")
    parser.add_argument("--limit", type=int, default=15, help="Rows to print (default: 15)")
    parser.add_argument("--format", choices=["table", "json", "markdown", "csv"], default="table", help="Output format")
    args = parser.parse_args()

    if args.compare_clouds:
        data = compute_from_live_feeds(args)
        render_cloud_matrix(data)
        return 0

    params = {
        "gpu": args.gpu,
        "min_vram": args.min_vram,
        "tier": args.tier,
        "vendor": args.vendor,
        "pricing": args.pricing,
        "sort": args.sort,
        "single_gpu": "true" if args.single_gpu else None,
        "format": args.format if args.format in ("markdown", "csv") else "json",
    }
    raw = try_primary_api(params)
    if raw is not None:
        if args.format in ("markdown", "csv", "json"):
            print(raw)
            return 0
        payload = json.loads(raw)
        # Normalize live /api/v1/vram-benchmark snake_case response to our table renderer shape
        rows = []
        for r in payload.get("gpus") or payload.get("rows") or []:
            tc = r.get("top_cloud") or r.get("bestCloud")
            best_cloud = None
            if isinstance(tc, dict):
                base_url = tc.get("cloud_page_url") or (f"https://fastgpu.co{tc['pagePath']}" if tc.get("pagePath") else r.get("page_url"))
                sep = "&" if "?" in base_url else "?"
                best_cloud = {
                    "provider_label": tc.get("provider") or tc.get("providerLabel") or "",
                    "usd_hr": float(tc.get("usd_hr") if tc.get("usd_hr") is not None else tc.get("usdPerHr") or 0),
                    "launch_url": f"{base_url}{sep}{UTM}",
                }
            page_base = r.get("page_url") or f"https://fastgpu.co{r.get('pagePath') or '/gpus/' + r['slug']}"
            psep = "&" if "?" in page_base else "?"
            rows.append({
                "gpu": r["gpu"],
                "slug": r["slug"],
                "vram_gb": int(r.get("vram_gb") or r.get("vramGb") or 0),
                "active_usd_hr": float(r.get("usd_hr") if r.get("usd_hr") is not None else r.get("activeUsdHr") or 0),
                "active_provider": r.get("market_floor_provider") or r.get("marketFloorProviderLabel") or "",
                "active_usd_per_gb_vram_hr": float(r.get("usd_per_gb_vram_hr") if r.get("usd_per_gb_vram_hr") is not None else r.get("activeUsdPerGbVramHr") or 0),
                "active_usd_per_gb_vram_month": float(r.get("usd_per_gb_vram_month") if r.get("usd_per_gb_vram_month") is not None else r.get("activeUsdPerGbVramMonth") or 0),
                "active_bandwidth_gbs_per_usd_hr": float(r.get("bandwidth_gbs_per_usd_hr") if r.get("bandwidth_gbs_per_usd_hr") is not None else r.get("activeBandwidthGbsPerUsdHr") or 0),
                "best_cloud": best_cloud,
                "page_url": f"{page_base}{psep}{UTM}",
            })
        render_table({
            "updated_at": payload.get("updated_at") or payload.get("updatedAt"),
            "live_providers": payload.get("live_providers") or payload.get("liveProviders"),
            "live_models": payload.get("live_models") or payload.get("liveModels"),
            "pricing": args.pricing,
            "sort": args.sort,
            "rows": rows,
        }, args.limit)
        return 0

    # Fallback: live /api/v1/gpus + /api/v1/dataset/gpu-prices-current.csv
    data = compute_from_live_feeds(args)
    if args.format == "json":
        print(json.dumps(data, indent=2))
    elif args.format == "markdown":
        render_markdown(data, args.limit)
    elif args.format == "csv":
        render_csv(data, args.limit)
    else:
        render_table(data, args.limit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
