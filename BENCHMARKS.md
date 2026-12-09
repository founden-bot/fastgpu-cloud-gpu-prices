# Cloud GPU Pricing Benchmark (Dec 9, 2026 Snapshot)

In December 2026, renting the exact same NVIDIA H100 SXM GPU costs **$1.74/hr** on demand at the bottom of the market and **$12.29/hr** at the top: a **7.1x on-demand spread** (and **11.3x** when you include spot instances down to **$1.09/hr**).

We pulled **652 live cloud GPU offers across 46 providers and 71 GPU models** alongside **34,834 daily historical price observations (61 days: Oct 9 to Dec 8, 2026)** from the open CC BY 4.0 [FastGPU Cloud GPU Prices dataset](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices) (archived on Zenodo under DOI `10.5281/zenodo.24989503`) to measure where cloud GPU pricing actually stands heading into 2027.

If you want to size a specific LLM or fine-tuning job against live prices right now, run your parameters through the [FastGPU LLM & GPU Cloud Cost Calculator](https://fastgpu.co/calculator).

---

## 1. Live Cloud GPU Pricing Benchmark (Dec 9, 2026 Snapshot)

Every figure below is normalized to **USD per GPU-hour** from live API feeds and published rate cards (652 active offers, Dec 9, 2026).

| GPU Model | VRAM | Memory BW | On-Demand Min | On-Demand Median | Hyperscaler Median | Spot Min | $/100 GB VRAM (Med) | $/TB/s BW (Med) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **NVIDIA B300** | 288 GB | 8.0 TB/s | $4.32/hr | $9.14/hr | $16.40/hr | $4.00/hr | $3.17/hr | $1.14/hr |
| **NVIDIA B200** | 180 GB | 8.0 TB/s | $4.21/hr | $7.60/hr | $14.00/hr | $1.74/hr | $4.22/hr | $0.95/hr |
| **NVIDIA H200** | 141 GB | 4.8 TB/s | $3.00/hr | $4.19/hr | $10.00/hr | $1.72/hr | $2.97/hr | $0.87/hr |
| **NVIDIA H100 SXM** | 80 GB | 3.35 TB/s | $1.74/hr | $3.92/hr | $8.44/hr | $1.09/hr | $4.89/hr | $1.17/hr |
| **NVIDIA H100 PCIe** | 80 GB | 2.0 TB/s | $1.73/hr | $2.89/hr | N/A | $2.38/hr | $3.61/hr | $1.45/hr |
| **AMD MI300X** | 192 GB | 5.3 TB/s | $1.71/hr | $2.59/hr | $6.00/hr | $1.11/hr | **$1.35/hr** | $0.49/hr |
| **NVIDIA A100 80GB** | 80 GB | 2.0 TB/s | $0.80/hr | $2.09/hr | $3.55/hr | $0.68/hr | $2.61/hr | $1.04/hr |
| **NVIDIA RTX PRO 6000** | 96 GB | 1.79 TB/s | $1.03/hr | $2.10/hr | $4.25/hr | $0.47/hr | $2.19/hr | $1.17/hr |
| **NVIDIA L40S** | 48 GB | 0.86 TB/s | $0.38/hr | $1.40/hr | $2.68/hr | $0.41/hr | $2.92/hr | $1.62/hr |
| **NVIDIA RTX 5090** | 32 GB | 1.79 TB/s | $0.36/hr | $0.65/hr | N/A | $0.25/hr | $2.03/hr | **$0.36/hr** |
| **NVIDIA RTX 4090** | 24 GB | 1.01 TB/s | $0.24/hr | $0.36/hr | N/A | $0.16/hr | $1.50/hr | **$0.36/hr** |

*Live per-GPU tables: [H100 SXM prices](https://fastgpu.co/gpus/h100-sxm) | [H200 prices](https://fastgpu.co/gpus/h200) | [B200 prices](https://fastgpu.co/gpus/b200) | [RTX 5090 prices](https://fastgpu.co/gpus/rtx-5090) | [MI300X prices](https://fastgpu.co/gpus/mi300x).*

---

## 2. Three Structural Findings From 61 Days of Daily Data

### Finding A: Hyperscaler On-Demand Premiums Remain 1.8x to 2.4x Above Market Median
Comparing AWS, GCP, Azure, and OCI on-demand medians against the full 46-provider market median:
- **H200**: Hyperscaler median is **$10.00/hr** vs **$4.19/hr** market median (**2.39x** premium; **3.33x** above the $3.00/hr floor).
- **MI300X**: Hyperscaler median is **$6.00/hr** vs **$2.59/hr** market median (**2.32x** premium).
- **H100 SXM**: Hyperscaler median is **$8.44/hr** vs **$3.92/hr** market median (**2.15x** premium; **4.85x** above the $1.74/hr marketplace floor).
- **B200**: Hyperscaler median is **$14.00/hr** vs **$7.60/hr** market median (**1.84x** premium; **3.33x** above the $4.21/hr floor).

For an 8x H100 SXM training node running 24/7 (730 hours/month):
- **Hyperscaler median (8x H100 SXM)**: `$8.44 x 8 x 730 = $49,290/mo`
- **Market median (8x H100 SXM)**: `$3.92 x 8 x 730 = $22,893/mo`
- **Competitive on-demand tier ($1.90 to $2.40/hr)**: `$11,096 to $14,016/mo`

That is **$26,000 to $38,000 per node per month** in direct compute savings before even factoring in cloud egress fees (where several hyperscalers charge $87 to $120 per TB while most neoclouds offer $0 egress).

### Finding B: RTX 4090 Dropped 27.1% in 60 Days as RTX 5090 Supply Matured
Comparing median on-demand rates between **Oct 9 to 18, 2026** and **Dec 1 to 8, 2026** across 34,834 daily records:

| GPU Model | Oct 2026 Median | Dec 2026 Median | 60-Day Move |
|---|---:|---:|---:|
| **RTX 4090** | $0.48/hr | $0.35/hr | **-27.1%** |
| **L40S** | $1.55/hr | $1.40/hr | **-9.6%** |
| **H200** | $4.29/hr | $3.99/hr | **-7.1%** |
| **RTX 5090** | $0.69/hr | $0.65/hr | **-5.8%** |
| **B200** | $7.97/hr | $7.53/hr | **-5.5%** |
| **H100 SXM** | $3.95/hr | $3.84/hr | **-2.8%** |
| **A100 80GB** | $1.89/hr | $2.00/hr | **+5.9%** |
| **MI300X** | $2.39/hr | $2.59/hr | **+8.4%** |
| **H100 PCIe** | $2.59/hr | $2.89/hr | **+11.6%** |

Two dynamics explain the split:
1. **Consumer/workstation inference shifted to Blackwell (RTX 5090)**: With 32 GB GDDR7 and 1.79 TB/s memory bandwidth at a **$0.65/hr median** ($0.36/hr floor), RTX 5090 now matches RTX 4090 on **dollars per TB/s of memory bandwidth ($0.36/TB/s)** while unlocking 24B to 32B quantized models on a single card. Older RTX 4090 inventory compressed by 27.1% to stay utilized.
2. **High-VRAM Hopper and Blackwell softened steadily (-5.5% to -7.1%)**, while older H100 PCIe and A100 80GB medians ticked up as cheaper bare-metal providers rotated slots into H200 and B200 capacity.

### Finding C: Bandwidth Economics Favor RTX 5090 (<32 GB), MI300X (80 to 192 GB), and H200 (141 GB)
LLM token generation at low to moderate batch sizes is memory-bandwidth bound. Normalizing Dec 9 median on-demand prices by HBM/GDDR bandwidth produces a clear hierarchy:
1. **RTX 5090 / RTX 4090**: **$0.36 per TB/s** (best choice for single-GPU quantized 7B to 32B models, embeddings, and LoRA runs).
2. **AMD MI300X (192 GB)**: **$0.49 per TB/s** and **$1.35 per 100 GB VRAM** (fits 70B FP16 or 235B+ MoE 4-bit models on a single GPU without NVLink multi-GPU overhead, provided your stack runs cleanly on ROCm/vLLM).
3. **NVIDIA H200 (141 GB)**: **$0.87 per TB/s** and **$2.97 per 100 GB VRAM** (now **26% cheaper per TB/s** and **39% cheaper per GB of VRAM** than H100 SXM at median market pricing!).
4. **NVIDIA B200 (180 GB)**: **$0.95 per TB/s** (already cheaper per TB/s than H100 SXM at $1.17/TB/s, and scales cleanly when FP4/FP8 kernels are active).

---

## 3. Reproducible Open Data & Live Querying

You can reproduce every number in this benchmark directly from our open CC BY 4.0 datasets or query live rates programmatically:

- **Interactive VRAM & Cloud Cost Calculator**: [fastgpu.co/calculator](https://fastgpu.co/calculator)
- **Hugging Face Dataset (updated daily)**: [huggingface.co/datasets/fastgpu/cloud-gpu-prices](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices)
- **GitHub CSV Mirror & Benchmark Tables**: [github.com/founden-bot/fastgpu-cloud-gpu-prices](https://github.com/founden-bot/fastgpu-cloud-gpu-prices)
- **Zenodo Archival Release**: `10.5281/zenodo.24989503` ([zenodo.org/record/24989503](https://zenodo.org/record/24989503))
- **Zero-Auth Remote MCP Server** (for Claude, Cursor, Windsurf, or Codex): `https://fastgpu.co/api/mcp`

```python
import pandas as pd

df = pd.read_csv(
    "https://huggingface.co/datasets/fastgpu/cloud-gpu-prices/resolve/main/gpu-prices-current.csv"
)
od = df[~df["offer_type"].str.contains("spot", case=False, na=False)]
print(
    od[od["gpu_model"].isin(["B300", "B200", "H200", "H100 SXM", "RTX 5090", "MI300X"])]
    .groupby("gpu_model")["price_usd_hr"]
    .agg(["count", "min", "median", "max"])
    .round(2)
)
```

*Some of the links on fastgpu.co are from our partners. We might earn a commission if you click one.*
