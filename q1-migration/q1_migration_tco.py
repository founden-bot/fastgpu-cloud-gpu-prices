#!/usr/bin/env python3
"""
FastGPU Q1 2027 Hyperscaler-to-GPU-Cloud Migration TCO CLI (zero dependencies).

Fetches live GPU rental rates from FastGPU's open CC BY 4.0 feed
(https://fastgpu.co/api/v1/dataset/gpu-prices-current.json) and calculates exact
90-day Q1 2027 compute + outbound egress savings when moving off AWS, GCP, or Azure
onto independent GPU clouds.

Usage:
  python3 q1_migration_tco.py --gpu "H200" --gpus 8 --hours 730 --egress-tb 5
  python3 q1_migration_tco.py --gpu "H100 SXM" --gpus 8 --hours 240 --egress-tb 3
  python3 q1_migration_tco.py --gpu "RTX PRO 6000" --gpus 1 --hours 360 --egress-tb 8
"""
import argparse
import json
import sys
import urllib.request

FEED_URL = "https://fastgpu.co/api/v1/dataset/gpu-prices-current.json"
HYPERSCALERS = {"aws", "gcp", "azure", "oci"}
# Published outbound internet egress rates ($/GB) from https://fastgpu.co/gpu-cloud-hidden-costs
EGRESS_USD_PER_GB = {
    "aws": 0.09,
    "gcp": 0.12,
    "azure": 0.087,
    "oci": 0.0085,
    "everxcloud": 0.0,
    "packet": 0.0,
    "runpod": 0.0,
    "vast": 0.0,
    "kilawatt": 0.0,
    "gpuwerk": 0.0,
    "databasemart": 0.0,
    "cherryservers": 0.0,
    "massivegrid": 0.0,
    "maxcloudon": 0.0,
}


def fetch_offers():
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "FastGPU-Q1-TCO-CLI/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def main():
    parser = argparse.ArgumentParser(description="Compare 90-day Q1 2027 hyperscaler vs independent GPU cloud TCO.")
    parser.add_argument("--gpu", default="H200", help="GPU model name (e.g. 'H200', 'H100 SXM', 'B200', 'A100 80GB', 'RTX PRO 6000', 'L40S')")
    parser.add_argument("--gpus", type=int, default=8, help="Number of GPUs (default: 8)")
    parser.add_argument("--hours", type=int, default=730, help="Monthly runtime hours (default: 730 = 24/7)")
    parser.add_argument("--egress-tb", type=float, default=5.0, help="Monthly outbound data egress in TB (default: 5)")
    parser.add_argument("--hyperscaler", default="aws", choices=["aws", "gcp", "azure", "oci"], help="Baseline hyperscaler (default: aws)")
    args = parser.parse_args()

    offers = fetch_offers()
    gpu_offers = [o for o in offers if str(o.get("gpu_model", "")).lower() == args.gpu.lower() and o.get("price_usd_hr")]
    if not gpu_offers:
        print(f"No live offers found for GPU '{args.gpu}'. Check https://fastgpu.co/q1-gpu-migration", file=sys.stderr)
        sys.exit(1)

    hs_offers = sorted(
        [o for o in gpu_offers if o.get("provider") == args.hyperscaler and o.get("offer_type") == "on-demand"],
        key=lambda x: x["price_usd_hr"],
    )
    if not hs_offers:
        hs_offers = sorted(
            [o for o in gpu_offers if o.get("provider") in HYPERSCALERS and o.get("offer_type") == "on-demand"],
            key=lambda x: x["price_usd_hr"],
        )
    if not hs_offers:
        print(f"No hyperscaler on-demand baseline found for {args.gpu}.", file=sys.stderr)
        sys.exit(1)

    base = hs_offers[0]
    q_hours = args.hours * 3
    q_gb = args.egress_tb * 1000.0 * 3
    base_compute = base["price_usd_hr"] * args.gpus * q_hours
    base_egress = EGRESS_USD_PER_GB.get(base["provider"], 0.09) * q_gb
    base_total = base_compute + base_egress

    by_cloud = {}
    for o in gpu_offers:
        p = o.get("provider")
        if p in HYPERSCALERS or o.get("offer_type") not in ("on-demand", "community"):
            continue
        if args.gpus == 1 and (o.get("min_gpu_count") or 1) > 1:
            continue
        cur = by_cloud.get(p)
        if not cur or o["price_usd_hr"] < cur["price_usd_hr"]:
            by_cloud[p] = o

    rows = []
    for p, o in by_cloud.items():
        comp = o["price_usd_hr"] * args.gpus * q_hours
        eg = EGRESS_USD_PER_GB.get(p, 0.0) * q_gb
        tot = comp + eg
        sav = base_total - tot
        pct = (sav / base_total * 100.0) if base_total > 0 else 0.0
        rows.append((tot, o.get("provider_label", p), o["price_usd_hr"], comp, eg, sav, pct))
    rows.sort(key=lambda r: r[0])

    print(f"\nFastGPU Q1 2027 90-Day GPU Migration TCO ({args.gpus}x {base['gpu_model']}, {q_hours} hrs, {args.egress_tb * 3:.0f} TB egress)")
    print(f"Baseline: {base.get('provider_label')} on-demand @ ${base['price_usd_hr']:.2f}/GPU-hr -> ${base_total:,.0f} Q1 total (${base_compute:,.0f} compute + ${base_egress:,.0f} egress)\n")
    print(f"{'Cloud':<18} {'$/GPU-hr':>9} {'Q1 Compute':>12} {'Q1 Egress':>10} {'Q1 Total':>12} {'90d Savings':>14}")
    print("-" * 80)
    for tot, label, hr, comp, eg, sav, pct in rows[:8]:
        print(f"{label:<18} ${hr:>8.2f} ${comp:>11,.0f} ${eg:>9,.0f} ${tot:>11,.0f} ${sav:>9,.0f} ({pct:>4.0f}%)")

    print("\nInteractive 90-day TCO planner & live stock:")
    print("  https://fastgpu.co/q1-gpu-migration?utm_source=github&utm_medium=cli&utm_campaign=q1-2027-migration")
    print("Full Q1 2027 hyperscaler migration engineering playbook:")
    print("  https://fastgpu.co/blog/migrate-aws-gcp-azure-gpu-q1-2027-tco?utm_source=github&utm_medium=cli&utm_campaign=q1-2027-migration\n")


if __name__ == "__main__":
    main()
