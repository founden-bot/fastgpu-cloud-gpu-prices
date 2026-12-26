# FastGPU Open Cloud GPU Pricing Dataset (CC BY 4.0)

**Comparing models across H100, H200, B200, RTX 5090, and RTX 4090?** Open the [Live Model-to-GPU Cost & Throughput Matrix](https://fastgpu.co/model-gpu-matrix?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices) (15 open-weight LLMs and ComfyUI video/image models, live `$/hr`, `$/1M tokens`, and LoRA fine-tuning totals) or fetch the clean Markdown feeds directly: [`/gpu-prices.md`](https://fastgpu.co/gpu-prices.md), [`/model-gpu-matrix.md`](https://fastgpu.co/model-gpu-matrix.md), keyless JSON/Markdown [`GET /api/v1/matrix`](https://fastgpu.co/api/v1/matrix), and hosted remote MCP `https://fastgpu.co/api/mcp` (`get_model_gpu_matrix`). Or [run the Q1 2027 Matrix notebook in Colab](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_model_gpu_matrix.ipynb).

**Writing a grant proposal or a budget?** [Price the GPU time you plan](https://fastgpu.co/gpu-cost-estimate?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices&utm_content=estimate): describe the runs, and get a dated estimate with its sources, a paragraph for the budget justification, a BibTeX entry and an Excel sheet. The address keeps showing the same figures when a reviewer opens it later. No account needed. If you do not know your GPU-hours yet, [`published-gpu-hours.csv`](published-gpu-hours.csv) lists what 39 published runs report, each with a link to the paper or project page that states it ([Hugging Face](https://huggingface.co/datasets/fastgpu/published-gpu-hours), [DOI 10.5281/zenodo.25607037](https://doi.org/10.5281/zenodo.25607037)).

**Renting one GPU?** [Check a job against your budget in Colab](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/single_gpu_budget.ipynb) or [view the notebook here](notebooks/single_gpu_budget.ipynb). Compare the per-GPU rate with the minimum cost of a full node. Choose your GPU models, hours, and budget. No cloud account or GPU runtime needed.

**Need every reading?** The open files hold the offers of the moment and one row a day for each price. FastGPU also keeps every price reading since collection began, by provider, region and offer type with its stock signal, as daily CSV files. See one day of it free, with no account: [3,919 readings of the H100 SXM at 30 clouds on 2026-11-26](https://fastgpu.co/samples/fastgpu-raw-observations-h100-sxm-2026-11-26.csv?utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices). The whole record comes with the [Data plan](https://fastgpu.co/pricing?utm_content=full-record&utm_source=github&utm_medium=readme&utm_campaign=cloud-gpu-prices).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/q1_2027_cloud_gpu_cost_benchmark.ipynb)  
Run the live Q1 2027 H100/H200/B200/RTX 5090 pricing & LLM VRAM benchmark notebook directly in Google Colab, or see [`llms-install.md`](./llms-install.md) for 1-click Cline, Claude Code, Gemini CLI, and Cursor MCP setup.

[![Add to Claude](https://img.shields.io/badge/Add_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=FastGPU&connectorUrl=https%3A%2F%2Ffastgpu.co%2Fapi%2Fmcp) [![Claude Directory](https://img.shields.io/badge/Claude-Directory-111827)](https://claude.ai/directory/fastgpu) [![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-v1.6.0-0F62FE)](https://registry.modelcontextprotocol.io/v0/servers?search=co.fastgpu) [![Hugging Face Dataset](https://img.shields.io/badge/Hugging_Face-Dataset-FFD21E)](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices)

> **New (Dec 25, 2026):**
> - **Measured 8-GPU LLM Fine-Tuning Benchmarks (CC BY 4.0):** [benchmarks/2026-12-25-llm-finetune-gpu-benchmarks.csv](benchmarks/2026-12-25-llm-finetune-gpu-benchmarks.csv) & [fastgpu/llm-finetune-gpu-benchmarks](https://huggingface.co/datasets/fastgpu/llm-finetune-gpu-benchmarks) (B200, H200, H100 SXM, A100 80GB, RTX 5090, RTX 4090, RTX PRO 4500, A40). Finding: RTX 5090 reaches 3,520 tok/s on Qwen3-8B QLoRA (~94% of A100 80GB at a fraction of the price), and QLoRA beats BF16 LoRA speed on every card while using 30% less VRAM.
> - **Q1 2027 Hyperscaler Credit Exit Savings:** [Hyperscaler vs GPU Cloud Savings Space](https://huggingface.co/spaces/fastgpu/hyperscaler-vs-gpu-cloud-calculator) (AWS, GCP & Azure vs RunPod, Vast.ai, Vultr & Packet.ai) · [Startup GPU Credits](https://fastgpu.co/free-gpu-credits/startups?utm_source=github&utm_medium=readme&utm_campaign=q1-2027).
> - **GPU Job Cost, Wall-Clock Runtime & Spot Checkpoint Planner:** [fastgpu.co/gpu-job-cost-calculator](https://fastgpu.co/gpu-job-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=q1-2027) (LoRA/QLoRA, GRPO, Flux/video LoRA, batch inference; REST  & MCP ).
> - [Trending Open Models VRAM & Live Cloud GPU Cost Benchmark](benchmarks/2026-12-19-trending-models-vram-gpu-cost.md) + [All Q1 2027 GPU Pricing Guides](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=q1-2027).


Live cloud GPU hourly rental rates across 50+ GPU clouds, neoclouds, marketplaces, and hyperscalers (NVIDIA B300, B200, H200, H100 SXM/PCIe/NVL, A100 80GB, L40S, RTX PRO 6000, RTX 5090, RTX 4090, AMD MI300X/MI325X).

- **Latest release:** 2026-12-09 (655 live offers, 34,555 daily price rows, 4,095 fixings, 6,413 availability rows)
- **Zenodo Version DOI (Dec 2026):** https://doi.org/10.5281/zenodo.24989503 (Concept DOI: https://doi.org/10.5281/zenodo.22842387)
- **Hugging Face daily mirror:** https://huggingface.co/datasets/fastgpu/cloud-gpu-prices
- **Open-Model VRAM dataset:** https://huggingface.co/datasets/fastgpu/open-model-vram-requirements
- **Interactive LLM Training & Inference $/1M Tokens Calculator:** https://fastgpu.co/tools/llm-training-inference-cost-calculator
- **Interactive LLM & Cloud Cost Calculator:** https://fastgpu.co/calculator
- **Full Machine-Readable Reference:** https://fastgpu.co/llms-full.txt (concise: https://fastgpu.co/llms.txt)
- **Remote MCP Server (Streamable HTTP, no auth):** `https://fastgpu.co/api/mcp` (docs: https://fastgpu.co/docs)


## Live Q1 2027 Cloud GPU Pricing Snapshot (as of 2026-12-19)

Verified live on-demand cloud GPU rental floors across 65+ tracked GPU clouds (updated continuously at [fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)):

| GPU | VRAM | Live Floor / GPU-hr | Floor Provider | Tracked Clouds | Live Offers |
|---|---|---|---|---|---|
| **H100 SXM** | 80 GB | **$1.99/hr** | Voltage Park | 38 | [Compare live](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **H100 PCIe** | 80 GB | **$1.99/hr** | RunPod | 11 | [Compare live](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **H200** | 141 GB | **$2.75/hr** | Packet.ai | 36 | [Compare live](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **B200** | 180 GB | **$4.89/hr** | DeepInfra | 28 | [Compare live](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **A100 80GB** | 80 GB | **$0.35/hr** | Clore.ai | 33 | [Compare live](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **L40S** | 48 GB | **$0.35/hr** | Clore.ai | 27 | [Compare live](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **RTX 5090** | 32 GB | **$0.28/hr** | Clore.ai | 19 | [Compare live](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |
| **RTX 4090** | 24 GB | **$0.19/hr** | Packet.ai | 22 | [Compare live](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark) |

### Q1 2027 Deep-Dive Benchmark Guides (Live Token Pricing)
- [Cheapest NVIDIA H100 Cloud GPU Prices in 2027: SXM vs PCIe vs NVL](https://fastgpu.co/blog/cheapest-h100-cloud-gpu-prices-2027?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)
- [Cheapest NVIDIA B200 Cloud GPU Prices in 2027: Hourly & 8x HGX Rates](https://fastgpu.co/blog/cheapest-b200-cloud-gpu-prices-2027?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)
- [Cheapest NVIDIA A100 80GB Cloud GPU Prices in 2027: Live Provider Benchmark](https://fastgpu.co/blog/cheapest-a100-80gb-cloud-gpu-prices-2027?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)
- [Cheapest RTX 5090 Cloud GPU Prices in 2027: 32GB Blackwell Rental Rates](https://fastgpu.co/blog/cheapest-rtx-5090-cloud-gpu-prices-2027?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)
- [NVIDIA B200 vs H200 vs H100 Cloud Cost in 2027: Price per GB, Bandwidth & Token Math](https://fastgpu.co/blog/b200-vs-h200-vs-h100-cloud-cost-2027?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-gpu-benchmark)

## Live GPU Cloud Price Index & B2B Market Data

- **Canonical Live GPU Cloud Price Index:** https://fastgpu.co/price-index (composite Jevons index + 30-day Spot, On-Demand, Reserved, and Hyperscaler medians across H100 SXM, H200, B200, A100 80GB, and RTX 4090)
- **30-Day Flagship Sample Downloads (Keyless):** [CSV](https://fastgpu.co/api/for-providers/sample?format=csv&download=1) · [JSON](https://fastgpu.co/api/for-providers/sample?format=json&download=1) (also mirrored in this repo as `gpu-prices-30d-sample.csv` and `gpu-prices-30d-sample.json`)
- **Market Data for GPU Clouds & AI-Infra Teams:** https://fastgpu.co/for-providers (daily competitor price files, undercut alerts, and renter demand benchmarks)
- **Reserved GPU Cluster Prices by Size and Term (weeks to months):** [all cards](https://fastgpu.co/gpu-clusters?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters) · [B200](https://fastgpu.co/gpu-clusters/b200?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters) · [H200](https://fastgpu.co/gpu-clusters/h200?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters) · [H100](https://fastgpu.co/gpu-clusters/h100-sxm?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters) · [GB200](https://fastgpu.co/gpu-clusters/gb200?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters) · [B300](https://fastgpu.co/gpu-clusters/b300?utm_source=github&utm_medium=readme&utm_campaign=gpu-clusters)

## Connect the Zero-Auth Remote MCP Server

Add FastGPU to Claude Desktop, Claude Code, Cursor, Windsurf, or Cline with zero install and no API key:

```json
{
  "mcpServers": {
    "fastgpu": {
      "url": "https://fastgpu.co/api/mcp"
    }
  }
}
```

Available MCP tools: `match_workload`, `list_gpu_prices`, `estimate_finetune_cost`, plus 30 read-only MCP resources (`fastgpu://pricing/q1-2027-flagships`, `fastgpu://pricing/2027`, `fastgpu://workloads`, and the LLM cost calculator) and REST endpoints documented at https://fastgpu.co/docs. Also available in the [Claude Connectors Directory](https://claude.ai/directory/fastgpu) and Official MCP Registry (`co.fastgpu/fastgpu`).

One-command installs:

```bash
# Claude Code
/plugin install fastgpu --marketplace founden-bot/fastgpu-claude-plugin

# Gemini CLI
gemini extensions install https://github.com/founden-bot/fastgpu-gemini
```

## Interactive Hugging Face Spaces
- [VRAM & GPU Cost Calculator](https://huggingface.co/spaces/fastgpu/vram-and-gpu-cost-calculator)
- [What Can My GPU Run?](https://huggingface.co/spaces/fastgpu/what-can-my-gpu-run)
- [Fine-Tuning Cost Calculator](https://huggingface.co/spaces/fastgpu/fine-tuning-cost-calculator)
- [LLM Inference Cost Calculator](https://huggingface.co/spaces/fastgpu/llm-inference-cost-calculator)
- [Cloud GPU Price Tracker](https://huggingface.co/spaces/fastgpu/cloud-gpu-price-tracker)
- [GPU Price History](https://huggingface.co/spaces/fastgpu/gpu-price-history)
- [LLM Training Cost Calculator](https://huggingface.co/spaces/fastgpu/llm-training-cost-calculator)

## License
Released under **CC BY 4.0** (Attribution 4.0 International). Credit: `FastGPU (https://fastgpu.co/dataset)`.

## 2027 Cloud GPU Pricing & Provider Comparison Hubs

Live buyer benchmarks comparing hourly and dedicated monthly GPU cloud pricing across B200, H200, H100, L40S, A100 80GB, RTX 5090, and RTX 4090:

- [All 2027 Cloud GPU Pricing Hubs](https://fastgpu.co/gpu-pricing)
- [Vultr Cloud GPU Pricing & H100/L40S/A100 Benchmark (2027)](https://fastgpu.co/gpu-pricing/vultr-cloud-gpu-pricing-2027)
- [RunPod vs Vast.ai vs Vultr: H100 & Cloud GPU Cost (2027)](https://fastgpu.co/gpu-pricing/runpod-vs-vast-vs-vultr-h100-cost-2027)
- [Cheapest NVIDIA B200 & H200 Cloud GPUs Compared (2027)](https://fastgpu.co/gpu-pricing/cheapest-nvidia-b200-h200-cloud-gpus-2027)
- [Best RTX 5090 & RTX 4090 Cloud GPU Rental Compared (2027)](https://fastgpu.co/gpu-pricing/best-rtx-5090-rtx-4090-cloud-rental-2027)
- [NVIDIA L40S vs A100 80GB Cloud Cost Comparison (2027)](https://fastgpu.co/gpu-pricing/l40s-vs-a100-80gb-cost-comparison-2027)
- [Cheapest Serverless & vLLM GPU Hosting Compared (2027)](https://fastgpu.co/gpu-pricing/cheapest-serverless-vllm-gpu-hosting-2027)
- [Fine-Tuning Llama 3.3 & Qwen 2.5/3 Cloud GPU Cost Guide (2027)](https://fastgpu.co/gpu-pricing/fine-tuning-llama-qwen-cloud-gpu-cost-2027)
- [DeepSeek-R1 & DeepSeek-V3 Cloud GPU Hosting Cost (2027)](https://fastgpu.co/gpu-pricing/deepseek-r1-v3-cloud-gpu-hosting-cost-2027)
- [Dedicated Monthly Bare-Metal GPU Server Pricing vs Hourly Cloud (2027)](https://fastgpu.co/gpu-pricing/dedicated-monthly-gpu-server-pricing-2027)
- [European & GDPR-Compliant Cloud GPU Pricing Compared (2027)](https://fastgpu.co/gpu-pricing/eu-sovereign-cloud-gpu-pricing-2027)
- [Cloud GPU Deals & Starter Credits (2027)](https://fastgpu.co/gpu-deals)
- [Vast.ai GPU Pricing & Verified Host Benchmark (2027)](https://fastgpu.co/gpu-pricing/vast-ai-pricing-2027)
- [RunPod GPU Pricing & Community vs Secure Cloud Benchmark (2027)](https://fastgpu.co/gpu-pricing/runpod-pricing-2027)


## GPU Workload & Cloud-Switching Guides (Live Pricing)

Live workload benchmarks and cloud-switching playbooks powered by FastGPU's live price feed and exposed as MCP resources on `https://fastgpu.co/api/mcp`:

- [All 12 GPU Workload & Cloud-Switching Guides](https://fastgpu.co/workloads)
- [Fine-Tune 70B LLM on H100](https://fastgpu.co/workloads/fine-tune-70b-llm-on-h100)
- [Production vLLM Inference Cost](https://fastgpu.co/workloads/production-vllm-inference-cost)
- [ComfyUI, Flux & AI Video GPU Pricing](https://fastgpu.co/workloads/comfyui-flux-ai-video-gpu-pricing)
- [RunPod Alternative Pricing](https://fastgpu.co/workloads/runpod-alternative-pricing)
- [Vast.ai Reliability vs Managed GPU Clouds](https://fastgpu.co/workloads/vast-ai-reliability-vs-managed-gpu)
- [Lambda Labs Availability Alternatives](https://fastgpu.co/workloads/lambda-labs-availability-alternatives)
- [Vultr Cloud GPU Pricing Guide](https://fastgpu.co/workloads/vultr-cloud-gpu-guide)
- [8x H200 Multi-Node Training Cost](https://fastgpu.co/workloads/8x-h200-multi-node-training)
- [Reserved vs Spot GPU Break-Even](https://fastgpu.co/workloads/reserved-vs-spot-break-even)
- [Serverless GPU Cold-Start Cost](https://fastgpu.co/workloads/serverless-gpu-cold-start-cost)
- [Audio Whisper Batch GPU Cost](https://fastgpu.co/workloads/audio-whisper-batch-gpu-cost)
- [Local 4x RTX 4090 vs Cloud Rental ROI](https://fastgpu.co/workloads/local-4x4090-vs-cloud-rental-roi)

*Some of the links are from our partners. We might earn a commission if you click one.*
