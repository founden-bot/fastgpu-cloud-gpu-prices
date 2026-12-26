# Q1 2027 Cloud GPU Pricing & Measured vLLM Serving Benchmarks (FastGPU)

Live benchmark snapshot derived from the [FastGPU Cloud GPU Prices Dataset](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices) (Zenodo DOI `10.5281/zenodo.24989503`) and the [LLM Serving Speed per GPU Dataset](https://huggingface.co/datasets/fastgpu/llm-serving-gpu-benchmarks) (95 real vLLM runs across 5 GPUs, Zenodo DOI `10.5281/zenodo.25646179`) as of **2026-12-26 03:19 UTC**.

- Live comparison & filters: **[fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Measured vLLM tokens/sec & $/1M tokens: **[fastgpu.co/llm-tokens-per-second](https://fastgpu.co/llm-tokens-per-second?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Live Model-to-GPU Cost & Throughput Matrix (15 models x 5 GPUs): **[fastgpu.co/model-gpu-matrix](https://fastgpu.co/model-gpu-matrix?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Clean Markdown price feed for AI assistants: **[fastgpu.co/gpu-prices.md](https://fastgpu.co/gpu-prices.md)**
- Zero-auth Remote MCP Server v2.0.0 (10 live tools + 32 read-only resources): `https://fastgpu.co/api/mcp`

## Lowest single-GPU on-demand price (2026-12-26 03:19 UTC)

| GPU Model | VRAM | Lowest price / hr | Floor Provider | 1x Monthly (730h) | 8x Rate / hr | Live Offers |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| [NVIDIA B300](https://fastgpu.co/gpus/b300?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 270 GB | $5.89/hr | DeepInfra | $4,300/mo | $47.12/hr | 25 |
| [NVIDIA B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 180 GB | $3.99/hr | Packet.ai | $2,913/mo | $31.92/hr | 25 |
| [NVIDIA H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 141 GB | $2.75/hr | Packet.ai | $2,008/mo | $22.00/hr | 36 |
| [NVIDIA H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $1.48/hr | OctaSpace | $1,080/mo | $11.84/hr | 39 |
| [NVIDIA H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $2.33/hr | Vast.ai | $1,703/mo | $18.66/hr | 14 |
| [NVIDIA A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $0.79/hr | Packet.ai | $577/mo | $6.32/hr | 36 |
| [NVIDIA RTX PRO 6000 Blackwell](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 96 GB | $0.73/hr | Hostinger | $533/mo | $5.84/hr | 50 |
| [NVIDIA L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 48 GB | $0.57/hr | Vast.ai | $420/mo | $4.60/hr | 29 |
| [NVIDIA RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 32 GB | $0.27/hr | Packet.ai | $197/mo | $2.16/hr | 24 |
| [NVIDIA RTX 4090](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 24 GB | $0.17/hr | Packet.ai | $124/mo | $1.36/hr | 31 |
| [AMD MI300X](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 192 GB | $2.59/hr | Paperspace | $1,891/mo | $20.72/hr | 6 |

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
