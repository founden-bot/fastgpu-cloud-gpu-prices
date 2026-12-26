# GPU prices on 19 December 2026

**Kept for the record. Today's prices are in the [README](README.md#cloud-gpu-prices-refreshed-four-times-a-day), refreshed four times a day.**

Cloud GPU rental prices across **76 GPU models** and 45+ tracked clouds, pulled from the open CC BY 4.0 [FastGPU Cloud GPU Prices dataset](https://huggingface.co/datasets/fastgpu/cloud-gpu-prices) (archived on Zenodo under DOI `10.5281/zenodo.24989503`) as of **2026-12-19 09:27 UTC**.

- Live comparison & filters: **[fastgpu.co/gpu-pricing](https://fastgpu.co/gpu-pricing?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Interactive LLM VRAM & monthly cost calculator: **[fastgpu.co/calculator](https://fastgpu.co/calculator?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Fine-tuning cost estimator (QLoRA / LoRA / Full SFT): **[fastgpu.co/fine-tuning-cost-calculator](https://fastgpu.co/fine-tuning-cost-calculator?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027)**
- Zero-auth Remote MCP Server (Claude Desktop, Claude Code, Cursor): `https://fastgpu.co/api/mcp`

## Lowest price per GPU on 19 December 2026

| GPU Model | VRAM | Lowest price / hr | Floor Provider | 1x Monthly (730h) | 8x Node / hr | Live Offers |
|---|---|---|---|---|---|---|
| [NVIDIA H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $1.99/hr | Voltage Park | $1,453/mo | $15.92/hr | 50 |
| [NVIDIA H100 PCIe](https://fastgpu.co/gpus/h100-pcie?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $1.99/hr | RunPod | $1,453/mo | $15.92/hr | 14 |
| [NVIDIA H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 141 GB | $2.75/hr | Packet.ai | $2,008/mo | $22.00/hr | 46 |
| [NVIDIA B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 180 GB | $4.89/hr | DeepInfra | $3,570/mo | $39.12/hr | 37 |
| [NVIDIA B300](https://fastgpu.co/gpus/b300?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 270 GB | $5.89/hr | DeepInfra | $4,300/mo | $47.12/hr | 36 |
| [NVIDIA A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 80 GB | $0.35/hr | Clore.ai | $255/mo | $2.80/hr | 43 |
| [NVIDIA RTX PRO 6000 Blackwell](https://fastgpu.co/gpus/rtx-pro-6000?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 96 GB | $0.73/hr | Hostinger | $533/mo | $5.84/hr | 49 |
| [NVIDIA L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 48 GB | $0.35/hr | Clore.ai | $255/mo | $2.80/hr | 34 |
| [NVIDIA RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 32 GB | $0.29/hr | Clore.ai | $211/mo | $2.31/hr | 28 |
| [NVIDIA RTX 4090](https://fastgpu.co/gpus/rtx-4090?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 24 GB | $0.19/hr | Packet.ai | $139/mo | $1.52/hr | 30 |
| [AMD MI300X](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) | 192 GB | $2.39/hr | RunPod | $1,745/mo | $19.12/hr | 11 |

## Q1 2027 Workload Sizing Quick Reference

- **Llama 3.3 70B QLoRA Fine-Tuning (4-bit):** Fits on 1x [A100 80GB](https://fastgpu.co/gpus/a100-80gb?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) or 1x [H100 SXM](https://fastgpu.co/gpus/h100-sxm?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027). Full guide: [Best Cloud GPU for Fine-Tuning Llama 3.3 70B & Llama 4 (2027)](https://fastgpu.co/blog/best-cloud-gpu-for-fine-tuning-llama-2027?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027).
- **DeepSeek-R1 / V3 (671B MoE) FP8 Serving & Fine-Tuning:** Fits in a single 8x [H200](https://fastgpu.co/gpus/h200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) (1,128 GB HBM3e), 8x [B200](https://fastgpu.co/gpus/b200?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) (1,440 GB HBM3e), or 8x [MI300X](https://fastgpu.co/gpus/mi300x?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) (1,536 GB HBM3). Full guide: [Self-Hosting DeepSeek-R1 & V3 Cloud GPU Cost (2027)](https://fastgpu.co/blog/self-hosting-deepseek-r1-v3-cloud-gpu-cost-2027?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027).
- **Qwen 2.5 / Qwen 3 (14B-32B) & Flux / Video Gen:** [RTX 5090](https://fastgpu.co/gpus/rtx-5090?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) (32 GB GDDR7) and [L40S](https://fastgpu.co/gpus/l40s?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027) (48 GB ECC). Full guide: [RTX 5090 vs RTX 4090 vs L40S Cloud Cost (2027)](https://fastgpu.co/blog/rtx-5090-vs-rtx-4090-vs-l40s-cloud-cost-2027?utm_source=github&utm_medium=benchmarks&utm_campaign=q1-2027).

## Connect FastGPU Directly to Claude, Cursor, or Any MCP Client

Add FastGPU's zero-auth Streamable HTTP MCP server (3 live tools + 30 read-only Q1 2027 pricing and workload resources):

```json
{
  "mcpServers": {
    "fastgpu": {
      "url": "https://fastgpu.co/api/mcp"
    }
  }
}
```

*Some of the links on FastGPU are from our partners. We might earn a commission if you click one.*
