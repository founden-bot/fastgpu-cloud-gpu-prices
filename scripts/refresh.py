"""Refresh every price in this repository from FastGPU's open API. Standard library only.

    python3 scripts/refresh.py

Runs four times a day in GitHub Actions (.github/workflows/refresh.yml) and by hand on any machine. It rewrites the CSV
files and the parts of README.md and BENCHMARKS.md between the "live" markers, and nothing else. When the API cannot be
read, or answers with prices it marks as stale, it stops without touching a file: an old price never gets a new date.
"""
import csv
import io
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://fastgpu.co"
UTM = "utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices"
FILES = {
    "gpu-prices-current.csv": "/api/v1/dataset/gpu-prices-current.csv",
    "gpu-price-fixings.csv": "/api/v1/dataset/gpu-price-fixings.csv",
    "gpu-prices-30d-sample.csv": "/api/for-providers/sample?format=csv&download=1",
}
TABLE = ["b300", "b200", "h200", "h100-sxm", "h100-pcie", "a100-80gb", "rtx-pro-6000", "l40s", "a40", "rtx-5090", "rtx-4090", "rtx-3090", "mi300x"]


def get(path):
    for attempt in range(4):
        try:
            r = urllib.request.Request(SITE + path, headers={"User-Agent": "fastgpu-cloud-gpu-prices refresh (github.com/founden-bot/fastgpu-cloud-gpu-prices)"})
            return urllib.request.urlopen(r, timeout=60).read().decode()
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                sys.exit(f"{path}: {e}")
            time.sleep(10 * (attempt + 1))


def money(n):
    return f"${n:.3f}" if n < 0.1 else f"${n:.2f}"


def newest_day(text):
    return max((l[:10] for l in text.splitlines()[1:]), default="")


def between(name, tag, text):
    p = ROOT / name
    s = p.read_text()
    new = re.sub(rf"(<!-- live:{tag} -->\n).*?(<!-- /live:{tag} -->)", lambda m: m[1] + text + "\n" + m[2], s, flags=re.S)
    if f"<!-- live:{tag} -->" not in s:
        sys.exit(f"{name} has no live:{tag} part")
    p.write_text(new)



VRAM_BW = {
    "b300": 8000, "b200": 7700, "h200": 4800, "h100-sxm": 3350, "h100-nvl": 3900,
    "h100-pcie": 2000, "a100-80gb": 2039, "a100-40gb": 1555, "rtx-pro-6000": 1597,
    "l40s": 864, "a40": 696, "rtx-5090": 1792, "rtx-4090": 1008, "rtx-3090": 936,
    "mi300x": 5300, "mi355x": 8000,
}
VRAM_UTM = "utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027"
COLAB_URL = "https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/2027_vram_price_and_h100_a100_4090_picker.ipynb"


def refresh_vram_section(when, priced, offers_csv_text):
    rows_raw = list(csv.DictReader(io.StringIO(offers_csv_text)))
    by_slug = {}
    for o in rows_raw:
        s = (o.get("gpu_slug") or "").strip().lower()
        try:
            hr = float(o["price_usd_hr"])
        except Exception:
            continue
        if s and hr > 0:
            o["_hr"] = hr
            by_slug.setdefault(s, []).append(o)

    gpu_meta = {g["slug"]: g for g in priced}
    table_lines = []
    for s in ["rtx-4090", "rtx-5090", "rtx-pro-6000", "a100-80gb", "l40s", "h100-sxm", "h100-pcie", "h200", "b200"]:
        g = gpu_meta.get(s)
        if not g or not g.get("vram_gb"):
            continue
        vram = int(g["vram_gb"])
        sub = by_slug.get(s, [])
        od = sorted([o for o in sub if o.get("offer_type") in ("on-demand", "community")], key=lambda x: x["_hr"])
        sp = sorted([o for o in sub if o.get("offer_type") == "spot"], key=lambda x: x["_hr"])
        pmin = lambda p: next((o["_hr"] for o in od if o.get("provider") == p), None)
        pkt, vst, rpd, vlt = pmin("packet"), pmin("vast"), pmin("runpod"), pmin("vultr")
        cash_cands = [x for x in (pkt, vst, rpd, vlt) if x is not None]
        best_hr = min(cash_cands) if cash_cands else float(g["cheapest_usd_hr"])
        per_gb = best_hr / vram
        bw = VRAM_BW.get(s, 0)
        bw_str = f"{round(bw / best_hr):,} GB/s/$" if bw else "-"
        clink = lambda p, v: f"[${v:.2f}/hr](https://fastgpu.co/providers/{p}/{s}?{VRAM_UTM})" if v is not None else "-"
        spot_str = f"${sp[0]['_hr']:.2f}/hr" if sp else "-"
        table_lines.append(
            f"| [{g['gpu']}](https://fastgpu.co/gpus/{s}?{VRAM_UTM}) | {vram} GB | **${per_gb:.4f}** | {bw_str} | "
            f"{clink('packet', pkt)} | {clink('vast', vst)} | {clink('runpod', rpd)} | {clink('vultr', vlt)} | {spot_str} |"
        )

    section = "\n".join([
        "## 2027 Cloud GPU $/GB-VRAM/hr & H100 / A100 / RTX 4090 Cloud Comparison",
        "",
        f"[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB_URL})",
        "",
        f"Compare live on-demand cost per GB of VRAM (`$/GB-VRAM/hr`), memory bandwidth per dollar (`GB/s per $/hr`), and instant launch rates across **Packet.ai**, **Vast.ai**, **RunPod**, and **Vultr** (updated {when:%d %b %Y, %H:%M} UTC; live rates at [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?{VRAM_UTM})):",
        "",
        "| GPU | VRAM | Best $/GB-VRAM/hr | GB/s per $ | Packet.ai | Vast.ai | RunPod | Vultr | Spot Floor |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        *table_lines,
        "",
        f"- **RunPod H100 PCIe:** [Launch on RunPod](https://fastgpu.co/providers/runpod/h100-pcie?{VRAM_UTM}) (new accounts signing up with Google and funding $10 unlock a $10 starter bonus; per-second billing, $0 egress on native volumes).",
        f"- **Vultr $300 free credit (new accounts):** Up to 125 free hours on [1x A100 80GB](https://fastgpu.co/providers/vultr/a100-80gb?{VRAM_UTM}) or 175 free hours on [1x A40 48GB](https://fastgpu.co/providers/vultr/a40?{VRAM_UTM}) ([full credit terms](https://fastgpu.co/free-gpu-credits/vultr?{VRAM_UTM})).",
        "- **Run live in terminal (zero dependencies):** `python3 vram-benchmark/vram_price_benchmark.py --compare-clouds` or `--min-vram 80 --sort bandwidth_per_dollar` ([CLI & CC BY 4.0 CSVs](./vram-benchmark/)).",
        f"- **Run live in Google Colab:** [2027 VRAM Price & H100/A100/RTX-4090 Picker Notebook]({COLAB_URL}).",
        "",
        "Some of the links are from our partners. We might earn a commission if you click one.",
    ])
    readme_p = ROOT / "README.md"
    txt = readme_p.read_text()
    start, end = "<!-- vram-benchmark-2027 -->", "<!-- /vram-benchmark-2027 -->"
    if start in txt and end in txt:
        readme_p.write_text(txt[:txt.index(start)] + f"{start}\n{section}\n{end}" + txt[txt.index(end)+len(end):])


def main():
    d = json.loads(get("/api/v1/gpus"))
    if d.get("stale") or len(d.get("gpus", [])) < 40:
        sys.exit("the API has no fresh prices right now; nothing changed")
    when = datetime.fromisoformat(d["updated_at"]).astimezone(timezone.utc)
    priced = [g for g in d["gpus"] if g.get("cheapest_usd_hr")]
    got = {name: get(path) for name, path in FILES.items()}
    if got["gpu-prices-current.csv"].count("\n") < 300:
        sys.exit("the offer list is too short to be whole; nothing changed")
    for name, body in got.items():
        old = (ROOT / name).read_text() if (ROOT / name).exists() else ""
        # The two long files hold a row per day: written once their newest day is a new one, so git stays small.
        if name != "gpu-prices-current.csv" and newest_day(old) == newest_day(body):
            continue
        (ROOT / name).write_text(body)

    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["gpu", "slug", "arch", "vram_gb", "cheapest_usd_hr", "cheapest_provider", "min_gpu_count", "provider_count", "offer_count", "url"])
    for g in sorted(priced, key=lambda g: (g["cheapest_usd_hr"], g["slug"])):
        w.writerow([g["gpu"], g["slug"], g["arch"], g["vram_gb"], g["cheapest_usd_hr"], g["cheapest_provider"], g["cheapest_min_gpu_count"], g["provider_count"], g["offer_count"], g["page_url"]])
    (ROOT / "gpu-prices-cheapest.csv").write_text(out.getvalue())

    by = {g["slug"]: g for g in priced}
    rows = ["| GPU | Memory | Cheapest on demand | At | Clouds that have it |", "|---|---:|---:|---|---:|"]
    for s in TABLE:
        g = by.get(s)
        if not g:
            continue
        few = f" (from {g['cheapest_min_gpu_count']} GPUs)" if (g["cheapest_min_gpu_count"] or 1) > 1 else ""
        link = f"{g['page_url']}?{UTM}"
        rows.append(f"| [{g['gpu']}]({link}) | {g['vram_gb']} GB | [{money(g['cheapest_usd_hr'])}/hr]({link}){few} | {g['cheapest_provider']} | [{g['provider_count']}]({link}) |")
    offers = got["gpu-prices-current.csv"].count("\n") - 1
    clouds = len({r["provider"] for r in csv.DictReader(io.StringIO(got["gpu-prices-current.csv"]))})
    text = "\n".join([f"**Prices of {when:%d %B %Y, %H:%M} UTC** ({offers:,} offers, {len(priced)} GPU models, {clouds} clouds). Every price links to the page with all offers for that GPU.", "", *rows])
    between("README.md", "prices", text)
    refresh_vram_section(when, priced, got["gpu-prices-current.csv"])
    print(f"refreshed: prices of {when:%Y-%m-%d %H:%M} UTC, {offers} offers")

    speeds = json.loads(get("/api/v1/serving-speeds")) if "--speeds" in sys.argv else None
    if speeds:
        between("README.md", "speeds", speeds["readme_table"])


if __name__ == "__main__":
    main()
