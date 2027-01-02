# Cloud GPU prices, refreshed four times a day

What it costs to rent a GPU by the hour, across the clouds and marketplaces that post a price: NVIDIA B300, B200, H200, H100, A100, RTX PRO 6000, L40S, RTX 5090, RTX 4090 and AMD MI300X among them. Open data under CC BY 4.0, collected by [FastGPU](https://fastgpu.co/?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices).

<!-- q1-picker -->
**Q1 2027 Model / VRAM / Hours GPU Picker (`$/hr`, `$/1M tokens`, Spot vs On-Demand vs Flat Monthly).** Compare live in-stock B200, H200, H100, L40S, RTX PRO 6000, RTX 5090, RTX 4090, and MI350X rentals with region (`US`/`EU`/`Asia`) and `$0` egress filters on [fastgpu.co/calculator](https://fastgpu.co/calculator?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker), inspect like-for-like [Spot vs On-Demand vs Flat Monthly rates](https://fastgpu.co/spot-vs-on-demand?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker), or run the zero-dependency CLI [`q1-gpu-picker/pick_gpu.py`](q1-gpu-picker/) locally.
<!-- /q1-picker -->

<!-- workload-budget -->
**Budget a quarter of fine-tuning, serving and batch inference.** [Compare live rentals](https://fastgpu-gpu-workload-budget.static.hf.space/#from=github) for one dense model. Include startup time, spot interruptions, disk and transfer charges. Reopen the link before renting to see how the total changed. [Run the same check in your terminal](workload-budget/) or enforce a limit before a job.
<!-- /workload-budget -->

<!-- vram-benchmark-2027 -->
## 2027 Cloud GPU $/GB-VRAM/hr & H100 / A100 / RTX 4090 Cloud Comparison

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/2027_vram_price_and_h100_a100_4090_picker.ipynb)

Compare live on-demand cost per GB of VRAM (`$/GB-VRAM/hr`), memory bandwidth per dollar (`GB/s per $/hr`), and instant launch rates across **Packet.ai**, **Vast.ai**, **RunPod**, and **Vultr** (updated 2 Jan 2027, 03:05 UTC; live rates at [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027)):

| GPU | VRAM | Best $/GB-VRAM/hr | GB/s per $ | Packet.ai | Vast.ai | RunPod | Vultr | Spot Floor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [RTX 4090](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 24 GB | **$0.0071** | 5,929 GB/s/$ | [$0.17/hr](https://fastgpu.co/providers/packet/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.31/hr](https://fastgpu.co/providers/vast/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.34/hr](https://fastgpu.co/providers/runpod/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | - | $0.16/hr |
| [RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 32 GB | **$0.0084** | 6,637 GB/s/$ | [$0.27/hr](https://fastgpu.co/providers/packet/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.53/hr](https://fastgpu.co/providers/vast/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.69/hr](https://fastgpu.co/providers/runpod/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | - | $0.21/hr |
| [RTX PRO 6000](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 96 GB | **$0.0079** | 2,101 GB/s/$ | [$0.76/hr](https://fastgpu.co/providers/packet/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$1.01/hr](https://fastgpu.co/providers/vast/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$1.64/hr](https://fastgpu.co/providers/runpod/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | - | $0.29/hr |
| [A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 80 GB | **$0.0099** | 2,581 GB/s/$ | [$0.79/hr](https://fastgpu.co/providers/packet/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.88/hr](https://fastgpu.co/providers/vast/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$1.39/hr](https://fastgpu.co/providers/runpod/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$2.40/hr](https://fastgpu.co/providers/vultr/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | $0.14/hr |
| [L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 48 GB | **$0.0127** | 1,416 GB/s/$ | - | [$0.61/hr](https://fastgpu.co/providers/vast/l40s?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$0.79/hr](https://fastgpu.co/providers/runpod/l40s?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$1.68/hr](https://fastgpu.co/providers/vultr/l40s?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | $0.41/hr |
| [H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 80 GB | **$0.0217** | 1,925 GB/s/$ | - | [$1.74/hr](https://fastgpu.co/providers/vast/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$2.69/hr](https://fastgpu.co/providers/runpod/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$4.45/hr](https://fastgpu.co/providers/vultr/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | $0.46/hr |
| [H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 80 GB | **$0.0249** | 1,005 GB/s/$ | - | [$2.28/hr](https://fastgpu.co/providers/vast/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$1.99/hr](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | - | $0.68/hr |
| [H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 141 GB | **$0.0195** | 1,745 GB/s/$ | [$2.75/hr](https://fastgpu.co/providers/packet/h200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$3.21/hr](https://fastgpu.co/providers/vast/h200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$3.59/hr](https://fastgpu.co/providers/runpod/h200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | - | $0.66/hr |
| [B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | 180 GB | **$0.0222** | 1,930 GB/s/$ | [$3.99/hr](https://fastgpu.co/providers/packet/b200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$5.64/hr](https://fastgpu.co/providers/vast/b200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$5.98/hr](https://fastgpu.co/providers/runpod/b200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | [$8.49/hr](https://fastgpu.co/providers/vultr/b200?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) | $1.74/hr |

- **RunPod H100 PCIe (#1 lowest on-demand at $1.99/hr):** [Launch on RunPod](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) (new accounts signing up with Google and funding $10 unlock a $10 starter bonus; per-second billing, $0 egress on native volumes).
- **Vultr $300 free credit (new accounts):** Up to 125 free hours on [1x A100 80GB](https://fastgpu.co/providers/vultr/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) or 175 free hours on [1x A40 48GB](https://fastgpu.co/providers/vultr/a40?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027) ([full credit terms](https://fastgpu.co/free-gpu-credits/vultr?utm_source=github&utm_medium=readme&utm_campaign=vram-price-2027)).
- **Run live in terminal (zero dependencies):** `python3 vram-benchmark/vram_price_benchmark.py --compare-clouds` or `--min-vram 80 --sort bandwidth_per_dollar` ([CLI & CC BY 4.0 CSVs](./vram-benchmark/)).
- **Run live in Google Colab:** [2027 VRAM Price & H100/A100/RTX-4090 Picker Notebook](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/2027_vram_price_and_h100_a100_4090_picker.ipynb).

Some of the links are from our partners. We might earn a commission if you click one.
<!-- /vram-benchmark-2027 -->

<!-- live:prices -->
**Prices of 01 January 2027, 20:53 UTC** (959 offers, 75 GPU models, 69 clouds). Every price links to the page with all offers for that GPU.

| GPU | Memory | Cheapest on demand | At | Clouds that have it |
|---|---:|---:|---|---:|
| [B300](https://fastgpu.co/gpus/b300?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 270 GB | [$5.89/hr](https://fastgpu.co/gpus/b300?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | DeepInfra | [26](https://fastgpu.co/gpus/b300?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 180 GB | [$3.99/hr](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Packet.ai | [32](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 141 GB | [$2.75/hr](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | EverXCloud | [38](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 80 GB | [$1.74/hr](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Vast.ai | [40](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 80 GB | [$2.00/hr](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Lium | [13](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 80 GB | [$0.74/hr](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Vast.ai | [34](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [RTX PRO 6000](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 96 GB | [$1.07/hr](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Vast.ai | [41](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 48 GB | [$0.50/hr](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Lium | [29](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [A40](https://fastgpu.co/gpus/a40?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 48 GB | [$0.37/hr](https://fastgpu.co/gpus/a40?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Vast.ai | [10](https://fastgpu.co/gpus/a40?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 32 GB | [$0.27/hr](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Packet.ai | [20](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [RTX 4090](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 24 GB | [$0.17/hr](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Packet.ai | [22](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [RTX 3090](https://fastgpu.co/gpus/rtx-3090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 24 GB | [$0.11/hr](https://fastgpu.co/gpus/rtx-3090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Clore.ai | [14](https://fastgpu.co/gpus/rtx-3090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
| [MI300X](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | 192 GB | [$2.59/hr](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) | Paperspace | [9](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) |
<!-- /live:prices -->

**Start with your app installed:** ComfyUI, vLLM, Open WebUI, InvokeAI, AI Toolkit and Blender, [each on a rented GPU at today's price](https://fastgpu.co/one-click-gpu-setups?utm_source=github&utm_medium=readme&utm_campaign=gpu-prices).

Some of the links are from our partners. We might earn a commission if you click one.

A [GitHub Action](.github/workflows/refresh.yml) rewrites this table and the CSV files from FastGPU's open API at 01:23, 07:23, 13:23 and 19:23 UTC. The live pages behind the links refresh every few minutes. If the API has nothing fresh, the job changes nothing, so the time above is always the time of the prices.


## Q1 2027 Hyperscaler-to-GPU-Cloud Migration TCO CLI

Locking in Q1 2027 inference, fine-tuning, or video-generation budgets? Run the zero-dependency CLI [`q1-migration/q1_migration_tco.py`](q1-migration/q1_migration_tco.py) against FastGPU's live feed to compute exact 90-day compute + outbound egress savings moving off AWS, GCP, or Azure:

```bash
python3 q1-migration/q1_migration_tco.py --gpu "H200" --gpus 8 --hours 730 --egress-tb 5
```

- Interactive 90-day TCO planner: [fastgpu.co/q1-gpu-migration](https://fastgpu.co/q1-gpu-migration?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)
- Engineering migration playbook: [fastgpu.co/blog/migrate-aws-gcp-azure-gpu-q1-2027-tco](https://fastgpu.co/blog/migrate-aws-gcp-azure-gpu-q1-2027-tco?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)

## Files

| File | What one row is |
|---|---|
| [`gpu-prices-current.csv`](gpu-prices-current.csv) | One offer: cloud, GPU, on demand, spot or reserved, region, price per GPU-hour, smallest number of GPUs, link |
| [`gpu-prices-cheapest.csv`](gpu-prices-cheapest.csv) | One GPU model: its lowest on-demand price and the cloud that asks it |
| [`gpu-price-fixings.csv`](gpu-price-fixings.csv) | One GPU model on one day: the daily price fixing |
| [`gpu-prices-30d-sample.csv`](gpu-prices-30d-sample.csv) | One cloud's price for one flagship GPU on one day, last 30 days |
| [`published-gpu-hours.csv`](published-gpu-hours.csv) | One published training run: the GPU-hours its authors report |

The whole daily series since collection began is on [Hugging Face](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices) and archived every month on [Zenodo](https://doi.org/10.5281/zenodo.22842387).

## Use it

```bash
curl -s https://raw.githubusercontent.com/founden-bot/fastgpu-cloud-gpu-prices/main/gpu-prices-cheapest.csv
```

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/founden-bot/fastgpu-cloud-gpu-prices/main/"
offers = pd.read_csv(URL + "gpu-prices-current.csv")
h100 = offers[(offers.gpu_slug == "h100-sxm") & (offers.offer_type == "on-demand")]
print(h100.sort_values("price_usd_hr")[["provider_label", "region", "price_usd_hr", "min_gpu_count"]].head(10))
```

For prices of this minute, ask the API instead. It takes no key:

```bash
curl -s https://fastgpu.co/api/v1/gpus                                   # lowest price of every GPU
curl -s "https://fastgpu.co/api/v1/match?query=serve+Qwen3+32B+for+20+users" # the setups that fit a job, priced
curl -s https://fastgpu.co/gpu-prices.md                                 # the same as Markdown, for an assistant
```

Every refresh is a commit, so the history of a price is in git:

```bash
git log -p --since="2 weeks ago" -- gpu-prices-cheapest.csv
```

## Measured on rented GPUs

Speeds we timed ourselves, the raw runs included:

- [LLM serving speed (vLLM)](benchmarks/2026-12-26-llm-serving-gpu-benchmarks.csv): 95 timed runs on 5 GPUs (H100 SXM, RTX PRO 6000, A100 80GB, RTX 5090, RTX 4090) for 1 to 256 concurrent users ([Zenodo DOI 10.5281/zenodo.25646179](https://doi.org/10.5281/zenodo.25646179)). [Live $/1M tokens today](https://fastgpu.co/llm-tokens-per-second?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) · [Hugging Face dataset](https://huggingface.co/datasets/fastgpu/llm-serving-gpu-benchmarks)
- [Fine-tuning speed](benchmarks/2026-12-25-llm-finetune-gpu-benchmarks.csv): tokens per second for LoRA, QLoRA and full fine-tunes on 8 GPUs. [What a run costs today](https://fastgpu.co/fine-tuning-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
- [Images and video in ComfyUI](benchmarks/2026-12-24-comfyui-video-image-benchmarks.csv): seconds per image and per clip on 9 GPUs. [What a clip costs today](https://fastgpu.co/ai-video-cost?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
- [LoRA training for image models](benchmarks/2026-12-24-lora-training-benchmarks.csv) on 6 GPUs. [What a LoRA costs today](https://fastgpu.co/lora-training-cost?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)

## Notebooks

These run in Colab without a GPU and read live prices.

- [Rent a GPU or keep paying per token?](https://colab.research.google.com/github/founden-bot/llm-serving-gpu-benchmarks/blob/main/notebooks/vllm_rent_or_api.ipynb) Enter daily traffic, API rates and idle hours. Check what fits on one card and price recurring fine-tunes.

- [Measured vLLM tokens/sec and $/1M tokens](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_llm_serving_speeds_benchmark.ipynb): 95 hardware-timed runs across 5 GPUs with live hourly rates and KV-cache cliff analysis
- [One GPU within a budget](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/single_gpu_budget.ipynb): your hours and budget against today's offers, and against the minimum bill for a whole node
- [Models against GPUs](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_model_gpu_matrix.ipynb): what 15 open models cost to run on five GPUs
- [Prices and memory needs](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_cloud_gpu_cost_benchmark.ipynb) of H100, H200, B200 and RTX 5090
- [Images, video and LoRA](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_comfyui_video_lora_cost_benchmark.ipynb): cost per clip, image and training run

## Embed live GPU prices, VRAM cards & SVG badges

Add auto-updating cloud GPU rates to any GitHub README, Hugging Face model card, or ML engineering blog (no API key):

[![H100 SXM live cloud price](https://fastgpu.co/badge/gpu/h100-sxm.svg)](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
[![H200 live cloud price](https://fastgpu.co/badge/gpu/h200.svg)](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
[![B200 live cloud price](https://fastgpu.co/badge/gpu/b200.svg)](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
[![A100 80GB live cloud price](https://fastgpu.co/badge/gpu/a100-80gb.svg)](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)
[![RTX 5090 live cloud price](https://fastgpu.co/badge/gpu/rtx-5090.svg)](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices)

- **Interactive iframe builder & Markdown badges:** [fastgpu.co/embed](https://fastgpu.co/embed?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) (supports live GPU price tables via `/embed/prices`, model VRAM cost cards via `/embed/vram?model=Qwen/Qwen4-35B-A3B`, and hourly SVG badges via `/badge/gpu/<slug>.svg` and `/badge/model/<org>/<name>.svg`)
- **Automated GitHub README updater:** drop [`embed-kit/update-gpu-costs.yml`](embed-kit/update-gpu-costs.yml) into `.github/workflows/` (powered by [`embed-kit/update_readme_gpu_costs.py`](embed-kit/update_readme_gpu_costs.py)) to refresh your README GPU cost table daily
- **Free Q1 2027 price-drop & availability alerts:** [fastgpu.co/alerts](https://fastgpu.co/alerts?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) (email alerts when H100, H200, B200, B300, A100 80GB, or RTX 5090 drop 5% to 20% or come back in stock)

## In your assistant or editor

FastGPU runs a remote MCP server at `https://fastgpu.co/api/mcp`, with no key and nothing to install:

```bash
claude mcp add --transport http fastgpu https://fastgpu.co/api/mcp       # Claude Code
gemini extensions install https://github.com/founden-bot/fastgpu-gemini  # Gemini CLI
```

Cursor, Windsurf, VS Code and Cline take the same address: see [`llms-install.md`](llms-install.md).

## More from the same data

- [How much memory a model needs](https://fastgpu.co/vram-calculator?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) and the cheapest GPU that holds it, for any Hugging Face model
- [Prices of reserved clusters](https://fastgpu.co/gpu-clusters?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) by size and term
- [A dated estimate for a grant or a budget](https://fastgpu.co/gpu-cost-estimate?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices), with its sources and a BibTeX entry
- [Every single price reading](https://fastgpu.co/dataset?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) since collection began, with [one day of it free](https://fastgpu.co/samples/fastgpu-raw-observations-h100-sxm-2026-11-26.csv)

## Cite

> FastGPU. Cloud GPU rental prices. https://doi.org/10.5281/zenodo.22842387

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit FastGPU with a link to https://fastgpu.co/dataset. Something wrong in a price? Open an issue with the row and we correct it.

## January 2027 model & workload cost guides

Interactive calculators and live-priced provider comparisons built directly on this feed:

- [Audio Transcription Cost on a Rented GPU (Whisper & Parakeet)](https://fastgpu.co/transcription-cost?utm_source=github&utm_medium=readme&utm_campaign=fastgpu-cloud-gpu-prices) - live GPU hours & cost vs OpenAI, AssemblyAI, Mistral, and Deepgram
- [OCR Cost per Page on a Rented GPU (PaddleOCR-VL)](https://fastgpu.co/ocr-cost?utm_source=github&utm_medium=readme&utm_campaign=fastgpu-cloud-gpu-prices) - live GPU hours & cost vs Google Document AI, Amazon Textract, and Mistral OCR
- [Whisper, Parakeet & PaddleOCR on Rented GPUs vs Paid APIs](https://fastgpu.co/blog/whisper-parakeet-paddleocr-gpu-vs-api-cost-2027?utm_source=github&utm_medium=readme&utm_campaign=fastgpu-cloud-gpu-prices) - RunPod vs Vast.ai vs Vultr batch comparison and copy-paste scripts
- [Self-Hosting gpt-oss-20b & gpt-oss-120b: RunPod vs Vast.ai vs Vultr](https://fastgpu.co/blog/self-hosting-gpt-oss-20b-120b-cloud-gpu-cost-2027?utm_source=github&utm_medium=readme&utm_campaign=fastgpu-cloud-gpu-prices) - vLLM throughput, KV-cache ceilings, and API break-even thresholds
- [Self-Hosting Muse Glimmer 1.5 30B: RunPod vs Vast.ai vs Vultr](https://fastgpu.co/blog/self-hosting-muse-glimmer-1-5-30b-cloud-gpu-cost-2027?utm_source=github&utm_medium=readme&utm_campaign=fastgpu-cloud-gpu-prices) - live RTX 4090 / RTX 5090 / RTX PRO 6000 / H100 SXM serving costs

<!-- short-job-bill -->
## Short & Repeated GPU Job Bill Verifier

For short repeated GPU runs (CI CUDA tests, Whisper batches, ComfyUI clip bursts, document OCR), per-start minimum charges can reverse the hourly price ranking. Run the zero-dependency verifier in [`short-job-bill/`](./short-job-bill) (`node short-job-bill/check.mjs --preset ci-cuda-eval` or `python3 short-job-bill/check.py --preset whisper-short-batches`), open the live [Hugging Face Short-Job Bill Space](https://huggingface.co/spaces/fastgpu/short-gpu-job-bill), or compare interactively on [fastgpu.co/gpu-cost-calculator](https://fastgpu.co/gpu-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=short-gpu-jobs).
<!-- /short-job-bill -->
