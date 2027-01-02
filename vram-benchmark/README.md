# 2027 Cloud GPU Price-per-VRAM/Hour Benchmark CLI (`vram_price_benchmark.py`)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/2027_vram_price_and_h100_a100_4090_picker.ipynb)

Zero-dependency Python 3 CLI and CSV dataset ranking cloud GPUs (NVIDIA B300, B200, H200, H100 SXM/PCIe/NVL, RTX PRO 6000, A100 80GB, L40S, RTX 5090, RTX 4090, AMD MI300X/MI355X) by live `$/GB-VRAM/hr`, 730-hour `$/GB-VRAM/month`, memory bandwidth per dollar (`GB/s per $/hr`), and side-by-side cloud pricing across **Packet.ai**, **Vast.ai**, **RunPod**, and **Vultr**.

Pulls live data directly from FastGPU's keyless public endpoints (`https://fastgpu.co/api/v1/gpus` and `https://fastgpu.co/api/v1/dataset/gpu-prices-current.csv`, upgrading automatically to `/api/v1/vram-benchmark` when available).

## Quick start

```bash
# Side-by-side H100, A100, RTX 4090, RTX 5090, H200, B200 prices across Packet.ai, Vast.ai, RunPod, Vultr
python3 vram_price_benchmark.py --compare-clouds

# Live 2027 catalog ranked by lowest $/GB-VRAM/hr
python3 vram_price_benchmark.py

# Best 80 GB+ GPUs for LLM decode speed (memory bandwidth per dollar)
python3 vram_price_benchmark.py --min-vram 80 --sort bandwidth_per_dollar

# Flagship spot pricing per GB of VRAM
python3 vram_price_benchmark.py --tier flagship --pricing spot

# Clean GFM Markdown table for docs, issues, or AI assistants
python3 vram_price_benchmark.py --tier flagship --format markdown

# Live CSV export (CC BY 4.0)
python3 vram_price_benchmark.py --format csv > gpu-vram-benchmark-2027.csv
```

## Snapshot files (CC BY 4.0)

- [`gpu-vram-benchmark-2027.csv`](./gpu-vram-benchmark-2027.csv): 74 cloud GPUs ranked by `$/GB-VRAM/hr`, `$/GB-VRAM/month`, `GB/s per $/hr`, and Packet.ai / Vast.ai / RunPod / Vultr hourly floors.
- [`h100-a100-rtx4090-offers-jan-2027.csv`](./h100-a100-rtx4090-offers-jan-2027.csv): All live flagship GPU offers (H100 SXM/PCIe/NVL, A100 80GB, RTX 4090, RTX 5090, RTX PRO 6000, L40S, H200, B200, B300, MI300X, MI355X) with regions, offer types, and live launch links.

## Interactive tools & keyless APIs

- **Live Flagship Price Matrix:** [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=vram-benchmark-2027)
- **Model-to-GPU Cost & Fine-Tune Calculator:** [fastgpu.co/calculator](https://fastgpu.co/calculator?utm_source=github&utm_medium=readme&utm_campaign=vram-benchmark-2027)
- **Spot vs On-Demand vs Flat Monthly:** [fastgpu.co/spot-vs-on-demand](https://fastgpu.co/spot-vs-on-demand?utm_source=github&utm_medium=readme&utm_campaign=vram-benchmark-2027)
- **Markdown Price Feed (for LLMs & Agents):** [fastgpu.co/gpu-prices.md](https://fastgpu.co/gpu-prices.md)
- **Keyless REST APIs:** `GET https://fastgpu.co/api/v1/gpus` and `GET https://fastgpu.co/api/v1/dataset/gpu-prices-current.csv`
- **Remote MCP Server:** `https://fastgpu.co/api/mcp`

Some of the links are from our partners. We might earn a commission if you click one.
