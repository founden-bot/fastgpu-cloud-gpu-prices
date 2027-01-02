# Benchmarking 2027 H100, H200, B200, and RTX 5090 Cloud Hourly Rates: $/GB-VRAM/hr, Memory Bandwidth per Dollar, and Open-Weights Economics

ML engineers deploying Qwen, Llama, Gemma, DeepSeek, or ComfyUI video workloads in Q1 2027 face a wider cloud GPU price spread than at any point in the past two years. Across **69 live cloud providers** tracked continuously in the open [FastGPU Live Market Feed](https://fastgpu.co/gpu-price-per-vram?utm_source=hf-article&utm_medium=benchmark&utm_campaign=q1-2027-flagship) (CC BY 4.0), identical NVIDIA silicon now trades across a **2.3x to 5.4x hourly spread** depending on whether you rent from a specialized GPU cloud or a legacy hyperscaler.

Below is our Q1 2027 snapshot (captured **2 January 2027**) across the four cards engineers compare most: **NVIDIA B200 (180 GB)**, **H200 (141 GB)**, **H100 SXM/PCIe (80 GB)**, and **RTX 5090 (32 GB)**. You can query the live rates interactively inside our new [2027 H100, H200, B200 & RTX 5090 Hugging Face Space](https://huggingface.co/spaces/fastgpu/2027-h100-h200-b200-rtx5090-prices) or directly from `https://fastgpu.co/api/v1/gpus`.

![FastGPU Q1 2027 Cloud GPU Hourly Rates: H100 vs H200 vs B200 vs RTX 5090](https://raw.githubusercontent.com/founden-bot/fastgpu-cloud-gpu-prices/main/2027-flagship-benchmark/2027-flagship-gpu-hourly-prices.png)

## Live Q1 2027 Hourly Price Summary (69 Clouds, 2 Jan 2027)

| GPU Model | VRAM & Bandwidth | Specialized Cloud Floor (On-Demand) | Market Median (OD) | AWS / GCP / Azure On-Demand | Live Spot Floor |
| :--- | :--- | :--- | ---: | :--- | ---: |
| **[NVIDIA B200](https://fastgpu.co/gpus/b200?utm_source=hf-article)** | 180 GB HBM3e · 7,700 GB/s | **$3.99/hr** ([Packet.ai](https://fastgpu.co/providers/packet/b200?utm_source=hf-article) shared) · **$5.49/hr** ([GPUwerk](https://fastgpu.co/providers/gpuwerk/b200?utm_source=hf-article) whole) | **$7.91/hr** | AWS $14.24/hr (8x) | **$1.74/hr** |
| **[NVIDIA H200](https://fastgpu.co/gpus/h200?utm_source=hf-article)** | 141 GB HBM3e · 4,800 GB/s | **$2.75/hr** ([Packet.ai](https://fastgpu.co/providers/packet/h200?utm_source=hf-article) shared) · **$3.30/hr** ([Lium](https://fastgpu.co/providers/lium/h200?utm_source=hf-article) whole) | **$4.83/hr** | AWS $7.91 · Azure $10.60 | **$0.66/hr** |
| **[NVIDIA H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=hf-article)** | 80 GB HBM3 · 3,350 GB/s | **$2.28/hr** ([Vast.ai](https://fastgpu.co/providers/vast/h100-sxm?utm_source=hf-article)) · **$2.69/hr** ([RunPod](https://fastgpu.co/providers/runpod/h100-sxm?utm_source=hf-article)) | **$3.99/hr** | AWS $6.88 · GCP $11.06 · Azure $12.29 | **$0.46/hr** |
| **[NVIDIA H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=hf-article)** | 80 GB HBM3 · 2,000 GB/s | **$1.90/hr** ([Lium](https://fastgpu.co/providers/lium/h100-pcie?utm_source=hf-article)) · **$1.99/hr** ([RunPod](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=hf-article)) | **$2.89/hr** | Hyperstack $2.70 · Lambda $3.79 | **$1.34/hr** |
| **[NVIDIA RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=hf-article)** | 32 GB GDDR7 · 1,792 GB/s | **$0.27/hr** ([Packet.ai](https://fastgpu.co/providers/packet/rtx-5090?utm_source=hf-article) shared) · **$0.37/hr** ([Clore.ai](https://fastgpu.co/providers/clore/rtx-5090?utm_source=hf-article) whole) | **$0.66/hr** | Not offered on hyperscalers | **$0.14/hr** |

## Four Findings That Change Model-to-GPU Selection in 2027

### 1. H200 (141 GB) now undercuts H100 SXM (80 GB) per GB of VRAM
On whole-card on-demand rentals, an **H200** costs **$3.30/hr on Lium**, **$3.34/hr on [Vast.ai](https://fastgpu.co/providers/vast/h200?utm_source=hf-article)**, and **$3.59/hr on [RunPod](https://fastgpu.co/providers/runpod/h200?utm_source=hf-article)** ($0.023 to $0.025 per GB-VRAM/hr). An **H100 SXM** sits at **$2.28/hr on [Vast.ai](https://fastgpu.co/providers/vast/h100-sxm?utm_source=hf-article)** and **$2.69/hr on [RunPod](https://fastgpu.co/providers/runpod/h100-sxm?utm_source=hf-article)** ($0.029 to $0.034 per GB-VRAM/hr). For 70B FP16 or 120B+ FP8 serving, fitting weights and KV cache onto **1x H200 ($3.34/hr)** instead of **2x H100 SXM ($4.56 to $5.38/hr)** cuts hourly compute cost by 27% to 38% while removing tensor-parallel all-reduce latency.

### 2. RTX 5090 leads every card on memory bandwidth per dollar
Autoregressive token decoding is memory-bandwidth bound. At **$0.37/hr** whole-card on [Clore.ai](https://fastgpu.co/providers/clore/rtx-5090?utm_source=hf-article), **$0.52/hr** on [Vast.ai](https://fastgpu.co/providers/vast/rtx-5090?utm_source=hf-article), and **$0.69/hr** on [RunPod](https://fastgpu.co/providers/runpod/rtx-5090?utm_source=hf-article), the **RTX 5090** (1,792 GB/s GDDR7) delivers **2,597 to 4,817 GB/s per dollar**. Compare that to an H100 SXM at $2.28/hr (**1,469 GB/s per dollar**). For 8B to 32B quantized vLLM serving, LoRA fine-tuning, and Flux/Wan video generation, 1x or 2x RTX 5090 beats datacenter Hopper cards on cost per million tokens by 3x to 5x.

### 3. B200 whole-card pricing has crossed below $6/hr
Six months ago, Blackwell B200 (180 GB HBM3e, 7,700 GB/s) was mostly gated behind multi-month enterprise reservations above $10/hr. Today, single-card on-demand B200s are live at **$5.49/hr on GPUwerk**, **$5.50/hr on Lium**, **$5.98/hr on [RunPod](https://fastgpu.co/providers/runpod/b200?utm_source=hf-article)**, and **$6.24/hr on [Vast.ai](https://fastgpu.co/providers/vast/b200?utm_source=hf-article)** (with **$3.99/hr** shared slices on [Packet.ai](https://fastgpu.co/providers/packet/b200?utm_source=hf-article)), compared to **$14.24/hr** per GPU on AWS 8x nodes.

### 4. Monthly 8x node math: $13K vs $40K to $71K
Running a continuous 8x H100 SXM cluster (730 hours/month) costs **$13,315/month** on Vast.ai or **$15,710/month** on RunPod, versus **$40,179/month** on AWS, **$64,590/month** on GCP, or **$71,774/month** on Azure. Even for teams requiring dedicated single-tenant cloud SLAs, providers like **[Vultr](https://fastgpu.co/providers/vultr/h100-sxm?utm_source=hf-article)** ($4.45/hr per GPU on 8x H100 SXM, plus [$300 in new-account starter credit](https://fastgpu.co/free-gpu-credits?utm_source=hf-article)) cut hyperscaler bills by more than half.

## Query the Live Feed From Python, CLI, or MCP

All figures above come from our open CC BY 4.0 feed (no API key required):

```bash
# Live flagship rates as Markdown (built for Claude, Gemini, Perplexity, Cursor)
curl -s "https://fastgpu.co/api/v1/gpus?format=markdown"

# Live $/GB-VRAM/hr & GB/s/$ JSON benchmark
curl -s "https://fastgpu.co/api/v1/vram-benchmark?min_vram=32&sort=bandwidth_per_dollar"
```

- **Interactive Model & $/1M-Token Picker:** [fastgpu.co/calculator](https://fastgpu.co/calculator?utm_source=hf-article)
- **Live $/GB-VRAM/hr Benchmark:** [fastgpu.co/gpu-price-per-vram](https://fastgpu.co/gpu-price-per-vram?utm_source=hf-article)
- **Interactive Hugging Face Space:** [fastgpu/2027-h100-h200-b200-rtx5090-prices](https://huggingface.co/spaces/fastgpu/2027-h100-h200-b200-rtx5090-prices)
- **Remote MCP Server (keyless Streamable HTTP):** `https://fastgpu.co/api/mcp`

*Some of the links are from our partners. We might earn a commission if you click one.*
