#!/usr/bin/env python3
"""Live Q1 2027 H100, H200, B200, and RTX 5090 cloud GPU hourly price benchmark (no API key)."""
import argparse, json, urllib.request

URL = "https://fastgpu.co/api/v1/dataset/gpu-prices-current.json"
TARGETS = ["B200", "H200", "H100 SXM", "H100 PCIe", "RTX 5090"]
DIRECT_PARTNERS = {
    "runpod", "vast", "vultr", "packet", "lium", "clore", "kilawatt",
    "everxcloud", "novita", "gpuwerk", "quickpod", "databasemart",
    "interserver", "hostkey", "maxcloudon", "cherryservers", "comfycloud",
}

def main():
    ap = argparse.ArgumentParser(description="Live 2027 H100/H200/B200/RTX 5090 cloud GPU hourly prices via FastGPU")
    ap.add_argument("--gpu", default="all", help="Filter GPU: all, b200, h200, h100-sxm, h100-pcie, rtx-5090")
    ap.add_argument("--spot", action="store_true", help="Include spot / interruptible offers")
    ap.add_argument("--gpus", type=int, default=1, help="Number of GPUs in cluster (default: 1)")
    ap.add_argument("--hours", type=int, default=1, help="Run hours (e.g. 1, 24, 100, 730)")
    ap.add_argument("--limit", type=int, default=5, help="Rows per GPU model (default: 5)")
    args = ap.parse_args()

    rows = json.loads(urllib.request.urlopen(URL, timeout=25).read().decode())
    print(f"{'GPU':11s} {'Cloud':16s} {'Type':10s} {'Min':4s} {'$/GPU-hr':>9s} {'$/GB-hr':>9s} {'Est Total':>11s}  Link")
    print("-" * 116)
    for gpu in TARGETS:
        slug = gpu.lower().replace(" ", "-")
        if args.gpu != "all" and args.gpu.lower() not in (slug, gpu.lower()):
            continue
        offers = []
        for r in rows:
            if r.get("gpu_model") != gpu or not r.get("price_usd_hr"):
                continue
            ot = str(r.get("offer_type", "")).lower()
            if not args.spot and ot not in ("on-demand", "community", ""):
                continue
            offers.append(r)
        offers.sort(key=lambda r: float(r["price_usd_hr"]))
        seen = set()
        for o in offers:
            p = str(o.get("provider", "")).lower()
            label = o.get("provider_label") or p
            if p in seen:
                continue
            seen.add(p)
            hr = float(o["price_usd_hr"])
            vram = float(o.get("vram_gb") or 1)
            min_n = max(1, int(o.get("min_gpu_count") or 1))
            total = hr * max(args.gpus, min_n) * args.hours
            link = (
                f"https://fastgpu.co/providers/{p}/{slug}?utm_source=github-cli"
                if p in DIRECT_PARTNERS
                else f"https://fastgpu.co/gpus/{slug}?utm_source=github-cli"
            )
            print(f"{gpu:11s} {label[:16]:16s} {str(o.get('offer_type'))[:10]:10s} {str(min_n)+'x':4s} ${hr:8.2f} ${hr/vram:8.4f} ${total:10.2f}  {link}")
            if len(seen) >= args.limit:
                break
    print("\nInteractive comparator: https://huggingface.co/spaces/fastgpu/2027-h100-h200-b200-rtx5090-prices")
    print("Full live $/GB-VRAM/hr table: https://fastgpu.co/gpu-price-per-vram")

if __name__ == "__main__":
    main()
