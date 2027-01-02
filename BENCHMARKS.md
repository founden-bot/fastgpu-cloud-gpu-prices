# Q1 2027 Cloud GPU Price-per-VRAM/Hour ($/GB-VRAM/hr) & Dedicated vs On-Demand Benchmark

**Snapshot Date:** 2027-01-02 (`2027-01-02T07:22:16.486704+00:00`)  
**Live Market Index:** [fastgpu.co/gpu-price-per-vram](https://fastgpu.co/gpu-price-per-vram?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)  
**License:** CC BY 4.0 (Live JSON API: `https://fastgpu.co/api/v1/vram-benchmark?format=json` | MCP Server: `https://fastgpu.co/api/mcp` v2.1.0)

## Executive Summary for Q1 2027 ML & AI-Infra Budgets

Hourly GPU sticker prices mislead teams comparing 24 GB, 48 GB, 80 GB, 96 GB, 141 GB, and 180 GB accelerators. Normalizing live cloud rental quotes by usable memory (`$/GB-VRAM/hr`) and comparing **self-serve on-demand/spot** against **flat-monthly dedicated bare metal** exposes 3x to 5x cost spreads for identical LLM serving, LoRA fine-tuning, and video generation workloads.

Key live Q1 2027 benchmark leaders (verified live via FastGPU's 40+ cloud tracker):
- **Lowest $/GB-VRAM/hr on 96 GB Workstation/Blackwell VRAM:** Packet.ai RTX PRO 6000 (96 GB) at **$0.55/hr reserved ($0.0057/GB-VRAM/hr)** and **$0.76/hr on-demand ($0.0079/GB-VRAM/hr)** ([Live Packet.ai RTX PRO 6000 rates](https://fastgpu.co/providers/packet/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).
- **Lowest On-Demand 24 GB / 32 GB Consumer Flagships:** Packet.ai RTX 4090 at **$0.17/hr ($0.0071/GB-VRAM/hr)** ([Packet.ai RTX 4090](https://fastgpu.co/providers/packet/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)) and RTX 5090 (32 GB) at **$0.27/hr ($0.0084/GB-VRAM/hr)** ([Packet.ai RTX 5090](https://fastgpu.co/providers/packet/rtx-5090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).
- **Lowest On-Demand 80 GB Datacenter VRAM:** Vast.ai A100 80GB at **$0.74/hr ($0.0093/GB-VRAM/hr)** ([Vast.ai A100 80GB](https://fastgpu.co/providers/vast/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)) and Packet.ai A100 80GB at **$0.79/hr ($0.0099/GB-VRAM/hr)** ([Packet.ai A100 80GB](https://fastgpu.co/providers/packet/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).
- **Lowest H100 / H200 / B200 Hourly Rates:** Vast.ai H100 SXM at **$1.74/hr** ([Vast.ai H100 SXM](https://fastgpu.co/providers/vast/h100-sxm?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), RunPod H100 PCIe Community at **$1.99/hr** ([RunPod H100 PCIe](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), Packet.ai H200 (141 GB) at **$2.75/hr** ([Packet.ai H200](https://fastgpu.co/providers/packet/h200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), and Packet.ai B200 (180 GB) at **$3.75/hr reserved / $3.99/hr on-demand** ([Packet.ai B200](https://fastgpu.co/providers/packet/b200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).
- **Best Starter-Credit Runway for Q1 Prototypes:** Vultr offers **$300 in new-account starter credit** covering **150 hours on a GH200 (96 GB at $1.99/hr)** or **125 hours on an A100 80GB ($2.40/hr)** ([Vultr GH200](https://fastgpu.co/providers/vultr/gh200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) | [Vultr A100 80GB](https://fastgpu.co/providers/vultr/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).
- **Predictable 24/7 Flat-Monthly Dedicated GPU Servers (Zero Per-Minute Variance):** Database Mart RTX PRO 6000 (96 GB) at **$1.03/hr effective ($752/mo)** ([Database Mart RTX PRO 6000](https://fastgpu.co/providers/databasemart/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), MaxCloudON A40 (48 GB) at **$0.73/hr effective ($535/mo)** ([MaxCloudON A40](https://fastgpu.co/providers/maxcloudon/a40?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), HOSTKEY RTX 4090 at **$0.45/hr effective ($326/mo)** ([HOSTKEY RTX 4090](https://fastgpu.co/providers/hostkey/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)), and NovoServe H100 PCIe bare metal in Amsterdam at **$2.37/hr effective** ([NovoServe H100 PCIe](https://fastgpu.co/providers/novoserve/h100-pcie?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram)).

## Live Flagship Comparison Table (On-Demand, Community & Flat-Monthly Dedicated)

| GPU | VRAM | Cloud Provider | Billing Model | Hourly Rate | $/GB-VRAM/hr | Est. 730h/mo | Live Verification & Deploy Link |
|---|---:|---|---|---:|---:|---:|---|
| RTX PRO 6000 | 96 GB | Packet.ai | reserved | $0.55/hr | $0.0057 | $399 | [Check live stock](https://fastgpu.co/providers/packet/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX 4090 | 24 GB | Packet.ai | on-demand | $0.17/hr | $0.0071 | $124 | [Check live stock](https://fastgpu.co/providers/packet/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX 5090 | 32 GB | Packet.ai | on-demand | $0.27/hr | $0.0084 | $197 | [Check live stock](https://fastgpu.co/providers/packet/rtx-5090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| A100 80GB | 80 GB | Vast.ai | on-demand | $0.74/hr | $0.0092 | $537 | [Check live stock](https://fastgpu.co/providers/vast/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| A100 80GB | 80 GB | Packet.ai | on-demand | $0.79/hr | $0.0099 | $577 | [Check live stock](https://fastgpu.co/providers/packet/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX PRO 6000 | 96 GB | Database Mart | reserved | $1.03/hr | $0.0107 | $749 | [Check live stock](https://fastgpu.co/providers/databasemart/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| A40 | 48 GB | MaxCloudON | reserved | $0.73/hr | $0.0153 | $535 | [Check live stock](https://fastgpu.co/providers/maxcloudon/a40?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX 4090 | 24 GB | HOSTKEY | reserved | $0.45/hr | $0.0186 | $326 | [Check live stock](https://fastgpu.co/providers/hostkey/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX 4090 | 24 GB | RunPod | community | $0.34/hr | $0.0142 | $248 | [Check live stock](https://fastgpu.co/providers/runpod/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| H200 | 141 GB | Packet.ai | on-demand | $2.75/hr | $0.0195 | $2,008 | [Check live stock](https://fastgpu.co/providers/packet/h200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| GH200 | 96 GB | Vultr ($300 starter credit) | on-demand | $1.99/hr | $0.0207 | $1,453 | [Check live stock](https://fastgpu.co/providers/vultr/gh200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| B200 | 180 GB | Packet.ai | reserved | $3.75/hr | $0.0208 | $2,738 | [Check live stock](https://fastgpu.co/providers/packet/b200?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| H100 SXM | 80 GB | Vast.ai | on-demand | $1.74/hr | $0.0217 | $1,269 | [Check live stock](https://fastgpu.co/providers/vast/h100-sxm?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| H100 PCIe | 80 GB | RunPod | community | $1.99/hr | $0.0249 | $1,453 | [Check live stock](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| H100 PCIe | 80 GB | NovoServe | reserved | $2.37/hr | $0.0296 | $1,732 | [Check live stock](https://fastgpu.co/providers/novoserve/h100-pcie?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| H100 SXM | 80 GB | GPUwerk | on-demand | $2.69/hr | $0.0336 | $1,964 | [Check live stock](https://fastgpu.co/providers/gpuwerk/h100-sxm?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX PRO 6000 | 96 GB | EverXCloud | community | $1.29/hr | $0.0134 | $942 | [Check live stock](https://fastgpu.co/providers/everxcloud/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX PRO 6000 | 96 GB | MassiveGRID | reserved | $2.04/hr | $0.0213 | $1,491 | [Check live stock](https://fastgpu.co/providers/massivegrid/rtx-pro-6000?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| A100 80GB | 80 GB | Cherry Servers | on-demand | $2.45/hr | $0.0306 | $1,789 | [Check live stock](https://fastgpu.co/providers/cherryservers/a100-80gb?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |
| RTX 4090 | 24 GB | InterServer | reserved | $0.97/hr | $0.0403 | $705 | [Check live stock](https://fastgpu.co/providers/interserver/rtx-4090?utm_source=github&utm_medium=benchmark&utm_campaign=q1-2027-vram) |

## Programmatic & AI-Assistant Access (Zero API Key Required)

AI assistants (Claude, Gemini, Perplexity, Cursor, Windsurf, Cline, n8n, LangChain) and CI/FinOps scripts can pull live repriced GPU quotes directly without authentication:
- **Live Benchmark JSON:** `https://fastgpu.co/api/v1/vram-benchmark?format=json`
- **Live Benchmark CSV (CC BY 4.0):** `https://fastgpu.co/api/v1/vram-benchmark?format=csv`
- **LLM-Optimized Markdown Feed:** `https://fastgpu.co/gpu-price-per-vram.md` and `https://fastgpu.co/llms.txt`
- **Hosted MCP Server (v2.1.0, 12 read-only tools):** `https://fastgpu.co/api/mcp` (`/.well-known/mcp/server-card.json`)
- **A2A Agent Discovery Card:** `https://fastgpu.co/.well-known/agent-card.json`

---
*Disclosure: Some links on FastGPU go to partner GPU clouds. FastGPU may earn a referral commission when you click through and rent compute.*

## Measured vLLM Serving Speeds (64 concurrent users, real rented cards)

Timed with `vllm bench serve` (1,024-token prompts, 512-token outputs, prefix caching and speculative decoding off). Full 95-run dataset: [LLM Serving Speed per GPU Dataset](https://huggingface.co/datasets/fastgpu/llm-serving-gpu-benchmarks) · [Live JSON/CSV/Markdown API](https://fastgpu.co/api/v1/serving-speeds).

| Model | Cheapest GPU (TTFT <= 5s) | 64-User Throughput | Median TTFT | Live Cost / 1M Output Tokens |
| --- | --- | ---: | ---: | ---: |
| `openai/gpt-oss-20b` (MXFP4) | RTX 5090 (32 GB) | 4,430 tok/s | 294 ms | [$0.017/1M](https://fastgpu.co/llm-tokens-per-second?model=gpt-oss-20b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |
| `Qwen/Qwen3-8B-FP8` (FP8) | RTX 5090 (32 GB) | 3,283 tok/s | 327 ms | [$0.023/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen3-8b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | RTX 5090 (32 GB) | 1,468 tok/s | 733 ms | [$0.051/1M](https://fastgpu.co/llm-tokens-per-second?model=muse-glimmer-1-5-30b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |
| `openai/gpt-oss-120b` (MXFP4) | RTX PRO 6000 (96 GB) | 2,038 tok/s | 765 ms | [$0.104/1M](https://fastgpu.co/llm-tokens-per-second?model=gpt-oss-120b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |
| `Qwen/Qwen4-35B-A3B-FP8` (FP8) | RTX PRO 6000 (96 GB) | 1,808 tok/s | 642 ms | [$0.117/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen4-35b-a3b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |
| `Qwen/Qwen3-32B-AWQ` (4-bit AWQ) | RTX PRO 6000 (96 GB) | 1,118 tok/s | 4.75 s | [$0.189/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen3-32b-awq&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027-vram) |

## Cross-Ecosystem Distribution & AI Assistant Discovery (Jan 2027)

- **Official MCP Registry (v2.1.0, 12 tools):** `co.fastgpu/fastgpu` (`https://fastgpu.co/api/mcp`)
- **Glama Verified MCP Connector (100% uptime, 12 tools):** https://glama.ai/mcp/connectors/co.fastgpu/fastgpu
- **Context7 MCP Doc Library (42k tokens, 170 snippets, score 96):** https://context7.com/founden-bot/fastgpu-cloud-gpu-prices
- **Global A2A Agent Registry:** https://www.a2a-registry.org/agent/co.fastgpu.fastgpu
- **Agent Registry (`registry.ip402.xyz`):** `agt_16bd6e4a-95e8-4b98-bcb5-654d6ad9a9b1`
- **MCP Directory (`mcp.tc`):** https://mcp.tc/i/fastgpu
- **Vercel Agent Skills (`skills.sh`, universal 50+ agents):** https://www.skills.sh/founden-bot/fastgpu-cursor-plugin/gpu-vram-benchmark
- **Gemini CLI Extension (v1.5.0 with `/fastgpu:vram`):** https://github.com/founden-bot/fastgpu-gemini
- **Claude Code Plugin (v1.4.0 with `gpu-vram-benchmark` skill):** https://github.com/founden-bot/fastgpu-claude-plugin
- **Cursor & Grok Plugin (v2.1.0 with `gpu-vram-benchmark` skill):** https://github.com/founden-bot/fastgpu-cursor-plugin
- **n8n Workflow Template (Q1 2027 GPU Cost Router, `#27416`):** [`n8n/q1-2027-gpu-vram-budget-router.json`](n8n/q1-2027-gpu-vram-budget-router.json)
- **Observable Live Interactive Benchmark Notebook:** https://observablehq.com/@fastgpu/q1-2027-live-cloud-gpu-price-per-vram-hour-gb-vram-hr-benchmark
- **Weights & Biases (CoreWeave Forge) Public Report:** https://forge.coreweave.com/wandb/fastgpu-team/q1-2027-cloud-gpu-vram-benchmark/reports/Q1-2027-Cloud-GPU-Price-per-VRAM-Hour-GB-VRAM-hr-Benchmark-Dedicated-vs-On-Demand--VmlldzoxODQ5NzYzOA
- **Internet Archive Permanent Benchmark Bundle (PDF + CSVs + JSON + PNG):** https://archive.org/details/fastgpu-q1-2027-cloud-gpu-vram-benchmark
- **Hugging Face Dataset (CC BY 4.0):** https://huggingface.co/datasets/fastgpu/2027-cloud-gpu-price-per-vram-benchmark
- **Kaggle Dataset (CC BY 4.0):** https://www.kaggle.com/datasets/fastgpu/2027-cloud-gpu-prices-and-gb-vramhr-benchmark
- **Zenodo Permanent Archive (DOI):** https://zenodo.org/records/25888818
