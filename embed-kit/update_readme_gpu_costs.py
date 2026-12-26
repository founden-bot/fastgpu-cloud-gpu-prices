#!/usr/bin/env python3
"""
FastGPU README Auto-Updater (CC0 / MIT)
Updates a live cloud GPU rental cost table and optional model VRAM sizing block
between <!-- fastgpu:start --> and <!-- fastgpu:end --> markers in any Markdown file.

Zero API key required. Uses FastGPU's public keyless endpoints:
  - https://fastgpu.co/api/v1/gpus
  - https://fastgpu.co/api/v1/match

Usage:
  python3 update_readme_gpu_costs.py --readme README.md --gpus h100-sxm,h200,b200,a100-80gb,rtx-5090,rtx-4090
  python3 update_readme_gpu_costs.py --readme README.md --model Qwen/Qwen4-35B-A3B
"""
import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API_BASE = "https://fastgpu.co"
DEFAULT_GPUS = ["h100-sxm", "h200", "b200", "a100-80gb", "rtx-pro-6000", "rtx-5090", "rtx-4090"]


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "fastgpu-readme-updater/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fmt_hr(v) -> str:
    if v is None:
        return "n/a"
    return f"${float(v):.2f}/hr"


def build_gpu_table(slugs: list[str]) -> str:
    data = fetch_json(f"{API_BASE}/api/v1/gpus")
    by_slug = {}
    for row in data.get("gpus", []):
        s = (row.get("slug") or "").lower()
        if s:
            by_slug[s] = row

    stamp = (data.get("updated_at") or datetime.now(timezone.utc).isoformat())[:16].replace("T", " ") + " UTC"
    lines = [
        f"Live cloud GPU rental prices as of **{stamp}** (via [FastGPU]({API_BASE}/?utm_source=github&utm_medium=readme-action)):",
        "",
        "| GPU | VRAM | Cheapest on-demand | Cloud | Live badge |",
        "|---|---:|---:|---|---|",
    ]
    for slug in slugs:
        row = by_slug.get(slug.lower())
        if not row:
            continue
        gpu = row.get("gpu") or slug
        vram = f"{row['vram_gb']} GB" if row.get("vram_gb") else "-"
        price = fmt_hr(row.get("cheapest_usd_hr"))
        provider = row.get("cheapest_provider") or "-"
        page_url = f"{API_BASE}/gpus/{slug}?utm_source=github&utm_medium=readme-action"
        badge = f"[![{gpu} live price]({API_BASE}/badge/gpu/{slug}.svg)]({page_url})"
        lines.append(f"| [{gpu}]({page_url}) | {vram} | [{price}]({page_url}) | {provider} | {badge} |")

    lines.extend([
        "",
        f"[Compare all GPU clouds]({API_BASE}/compare?utm_source=github&utm_medium=readme-action) · "
        f"[Set a free price-drop alert]({API_BASE}/alerts?utm_source=github&utm_medium=readme-action) · "
        f"[Embed this table]({API_BASE}/embed?utm_source=github&utm_medium=readme-action)",
    ])
    return "\n".join(lines)


def build_model_block(model_id: str) -> str:
    q = urllib.parse.urlencode({"model": model_id, "task": "inference", "order": "recommended"})
    data = fetch_json(f"{API_BASE}/api/v1/match?{q}")
    w = data.get("workload") or {}
    vram = w.get("vram_required_gb")
    matches = [m for m in (data.get("matches") or []) if not m.get("over_capacity")][:4]
    enc = "/".join(urllib.parse.quote(p, safe="") for p in model_id.split("/"))
    model_url = f"{API_BASE}/vram-calculator/{enc}?utm_source=github&utm_medium=readme-action"
    badge = f"[![{model_id} VRAM & GPU cost]({API_BASE}/badge/model/{enc}.svg)]({model_url})"

    lines = [
        f"### Live Cloud GPU Cost for `{model_id}`",
        "",
        badge,
        "",
        f"Estimated serving memory: **~{round(vram)} GB VRAM**." if vram else "",
        "",
        "| Setup | Cloud | Hourly | Monthly (730h) |",
        "|---|---|---:|---:|",
    ]
    for m in matches:
        setup = f"{m.get('gpu_count', 1)}x {m.get('gpu')}"
        prov = m.get("provider_label") or m.get("provider") or "-"
        hr = fmt_hr(m.get("effective_usd_hr"))
        mo = f"${round(float(m.get('monthly_usd') or 0)):,}" if m.get("monthly_usd") else "-"
        url = f"{m.get('page_url') or model_url}"
        lines.append(f"| [{setup}]({url}) | {prov} | {hr} | {mo} |")

    lines.extend([
        "",
        f"[Full VRAM & cloud comparison]({model_url}) · "
        f"[Set a price-drop alert]({API_BASE}/alerts?utm_source=github&utm_medium=readme-action)",
    ])
    return "\n".join([l for l in lines if l is not None])


def replace_section(content: str, block: str) -> str:
    pattern = re.compile(r"<!-- fastgpu:start -->.*?<!-- fastgpu:end -->", re.S)
    replacement = f"<!-- fastgpu:start -->\n{block}\n<!-- fastgpu:end -->"
    if pattern.search(content):
        return pattern.sub(replacement, content, count=1)
    return content.rstrip() + "\n\n" + replacement + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Update live cloud GPU cost tables in a Markdown README via FastGPU.")
    ap.add_argument("--readme", default="README.md", help="Path to Markdown file to update (or '-' for stdout)")
    ap.add_argument("--gpus", default=",".join(DEFAULT_GPUS), help="Comma-separated GPU slugs")
    ap.add_argument("--model", default="", help="Optional Hugging Face model ID (org/name) to include")
    args = ap.parse_args()

    sections = []
    if args.model.strip():
        sections.append(build_model_block(args.model.strip()))
    slugs = [s.strip() for s in args.gpus.split(",") if s.strip()]
    if slugs:
        sections.append(build_gpu_table(slugs))
    block = "\n\n".join(sections)

    if args.readme == "-":
        print(block)
        return 0

    with open(args.readme, "r", encoding="utf-8") as f:
        old = f.read()
    updated = replace_section(old, block)
    if updated != old:
        with open(args.readme, "w", encoding="utf-8") as f:
            f.write(updated)
        print(f"Updated {args.readme}")
    else:
        print(f"No changes in {args.readme}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
