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
    print(f"refreshed: prices of {when:%Y-%m-%d %H:%M} UTC, {offers} offers")

    speeds = json.loads(get("/api/v1/serving-speeds")) if "--speeds" in sys.argv else None
    if speeds:
        between("README.md", "speeds", speeds["readme_table"])


if __name__ == "__main__":
    main()
