# Jan 2027 Cloud GPU $/GB-VRAM/hr & Measured vLLM Serving Benchmarks (FastGPU)

Live benchmark snapshot derived from the [FastGPU 2027 $/GB-VRAM/hr Benchmark Dataset](https://zenodo.org/records/25888266) (Zenodo DOI `10.5281/zenodo.25888266`, CC BY 4.0) and the LLM Serving Speed per GPU Dataset (95 real vLLM runs across 5 GPUs, Zenodo DOI `10.5281/zenodo.25646179`) as of **2027-01-02 03:05 UTC** across **69 live GPU clouds**.

- Live comparison & filters: **[fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027)**
- Runnable Google Colab picker (H100 / A100 / RTX 4090 / RTX 5090): **[Open in Colab](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/2027_vram_price_and_h100_a100_4090_picker.ipynb)**
- Measured vLLM tokens/sec & $/1M tokens: **[fastgpu.co/llm-tokens-per-second](https://fastgpu.co/llm-tokens-per-second?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027)**
- Live Model-to-GPU Cost & Throughput Matrix (15 models x 5 GPUs): **[fastgpu.co/model-gpu-matrix](https://fastgpu.co/model-gpu-matrix?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027)**
- Clean Markdown price feed for AI assistants: **[fastgpu.co/gpu-prices.md](https://fastgpu.co/gpu-prices.md)**
- Zero-auth Remote MCP Server: `https://fastgpu.co/api/mcp`

## Live Cloud GPU $/GB-VRAM/hr & Cloud Comparison (2027-01-02 03:05 UTC)

| GPU Model | VRAM | $/GB-VRAM/hr | GB/s per $ | Packet.ai | Vast.ai | RunPod | Vultr | Spot Floor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [NVIDIA RTX 4090](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 24 GB | **$0.0071** | 5,929 GB/s/$ | [$0.17/hr](https://fastgpu.co/providers/packet/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.31/hr](https://fastgpu.co/providers/vast/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.34/hr](https://fastgpu.co/providers/runpod/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | - | $0.16/hr |
| [NVIDIA RTX PRO 6000](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 96 GB | **$0.0079** | 2,101 GB/s/$ | [$0.76/hr](https://fastgpu.co/providers/packet/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$1.01/hr](https://fastgpu.co/providers/vast/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$1.64/hr](https://fastgpu.co/providers/runpod/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | - | $0.28/hr |
| [NVIDIA RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 32 GB | **$0.0084** | 6,637 GB/s/$ | [$0.27/hr](https://fastgpu.co/providers/packet/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.52/hr](https://fastgpu.co/providers/vast/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.69/hr](https://fastgpu.co/providers/runpod/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | - | $0.21/hr |
| [NVIDIA A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 80 GB | **$0.0099** | 2,581 GB/s/$ | [$0.79/hr](https://fastgpu.co/providers/packet/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.87/hr](https://fastgpu.co/providers/vast/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$1.39/hr](https://fastgpu.co/providers/runpod/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$2.40/hr ($300 credit)](https://fastgpu.co/providers/vultr/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | $0.14/hr |
| [NVIDIA L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 48 GB | **$0.0125** | 1,440 GB/s/$ | - | [$0.60/hr](https://fastgpu.co/providers/vast/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$0.79/hr](https://fastgpu.co/providers/runpod/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$1.67/hr](https://fastgpu.co/providers/vultr/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | $0.40/hr |
| [NVIDIA H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 141 GB | **$0.0195** | 1,745 GB/s/$ | [$2.75/hr](https://fastgpu.co/providers/packet/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$3.20/hr](https://fastgpu.co/providers/vast/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$3.59/hr](https://fastgpu.co/providers/runpod/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | - | $0.66/hr |
| [NVIDIA H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 80 GB | **$0.0217** | 1,925 GB/s/$ | - | [$1.74/hr](https://fastgpu.co/providers/vast/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$2.69/hr](https://fastgpu.co/providers/runpod/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$4.45/hr](https://fastgpu.co/providers/vultr/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | $0.46/hr |
| [NVIDIA B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 180 GB | **$0.0222** | 1,930 GB/s/$ | [$3.99/hr](https://fastgpu.co/providers/packet/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$5.64/hr](https://fastgpu.co/providers/vast/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$5.98/hr](https://fastgpu.co/providers/runpod/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$8.49/hr](https://fastgpu.co/providers/vultr/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | $1.74/hr |
| [NVIDIA H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | 80 GB | **$0.0249** | 1,005 GB/s/$ | - | [$2.27/hr](https://fastgpu.co/providers/vast/h100-pcie?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | [$1.99/hr (#1 lowest)](https://fastgpu.co/providers/runpod/h100-pcie?utm_source=github&utm_medium=benchmarks&utm_campaign=vram-price-2027) | - | $0.67/hr |

Some of the links are from our partners. We might earn a commission if you click one.

## Measured vLLM Serving Speeds (64 concurrent users, real rented cards)

Timed on 2026-12-26 with `vllm bench serve` (1,024-token prompts, 512-token outputs, prefix caching and speculative decoding off). Full 95-run dataset: [`benchmarks/2026-12-26-llm-serving-gpu-benchmarks.csv`](benchmarks/2026-12-26-llm-serving-gpu-benchmarks.csv) · [Interactive Space](https://huggingface.co/spaces/fastgpu/llm-tokens-per-second-by-gpu) · [Live JSON/CSV/Markdown API](https://fastgpu.co/api/v1/serving-speeds).

| Model | Cheapest GPU (TTFT <= 5s) | 64-User Throughput | Median TTFT | Live Cost / 1M Output Tokens |
| --- | --- | ---: | ---: | ---: |
| `openai/gpt-oss-20b` (MXFP4) | RTX 5090 (32 GB) | 4,430 tok/s | 294 ms | [$0.017/1M](https://fastgpu.co/llm-tokens-per-second?model=gpt-oss-20b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |
| `Qwen/Qwen3-8B-FP8` (FP8) | RTX 5090 (32 GB) | 3,283 tok/s | 327 ms | [$0.023/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen3-8b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | RTX 5090 (32 GB) | 1,468 tok/s | 733 ms | [$0.051/1M](https://fastgpu.co/llm-tokens-per-second?model=muse-glimmer-1-5-30b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |
| `openai/gpt-oss-120b` (MXFP4) | RTX PRO 6000 (96 GB) | 2,038 tok/s | 765 ms | [$0.104/1M](https://fastgpu.co/llm-tokens-per-second?model=gpt-oss-120b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |
| `Qwen/Qwen4-35B-A3B-FP8` (FP8) | RTX PRO 6000 (96 GB) | 1,808 tok/s | 642 ms | [$0.117/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen4-35b-a3b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |
| `Qwen/Qwen3-32B-AWQ` (4-bit AWQ) | RTX PRO 6000 (96 GB) | 1,118 tok/s | 4.75 s | [$0.189/1M](https://fastgpu.co/llm-tokens-per-second?model=qwen3-32b&utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) |

## Connect FastGPU Directly to Claude, Cursor, Gemini, or Any MCP Client

Add FastGPU's zero-auth Streamable HTTP MCP server (v2.0.0: 10 live tools including `list_llm_serving_speeds`, `get_model_gpu_matrix`, `match_workload`, and `list_gpu_prices`):

```json
{
  "mcpServers": {
    "fastgpu": {
      "url": "https://fastgpu.co/api/mcp"
    }
  }
}
```

*Some of the links are from our partners. We might earn a commission if you click one.*
