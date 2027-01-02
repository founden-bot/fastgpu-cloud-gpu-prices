# 2027 Cloud GPU Price-per-VRAM/Hour Benchmark CLI (`vram_price_benchmark.py`)

Zero-dependency Python 3 CLI that queries [FastGPU's live VRAM price benchmark API](https://fastgpu.co/gpu-price-per-vram?utm_source=github&utm_medium=readme&utm_campaign=vram-benchmark-2027) (`GET https://fastgpu.co/api/v1/vram-benchmark`) to rank whole-card cloud GPUs (NVIDIA B300, B200, H200, H100 SXM/PCIe/NVL, RTX PRO 6000, A100 80GB, L40S, RTX 5090, RTX 4090, AMD MI300X/MI355X) by live `$/GB-VRAM/hr`, 730-hour `$/GB-VRAM/month`, and memory bandwidth per dollar (`GB/s per $/hr`).

## Quick start

```bash
# Live 2027 flagship & full catalog ranked by lowest $/GB-VRAM/hr
python3 vram_price_benchmark.py

# Best 80 GB+ GPUs for LLM decode speed (memory bandwidth per dollar)
python3 vram_price_benchmark.py --min-vram 80 --sort bandwidth_per_dollar

# Flagship spot pricing per GB of VRAM
python3 vram_price_benchmark.py --tier flagship --pricing spot

# Clean GFM Markdown table for docs, PRs, or AI assistants
python3 vram_price_benchmark.py --tier flagship --format markdown

# Live CSV export (CC BY 4.0)
python3 vram_price_benchmark.py --format csv > gpu-vram-benchmark-2027.csv
```

## Live endpoints & AI assistant connectors (keyless)

- **Interactive Benchmark:** [fastgpu.co/gpu-price-per-vram](https://fastgpu.co/gpu-price-per-vram?utm_source=github&utm_medium=readme&utm_campaign=vram-benchmark-2027)
- **Markdown Feed:** [fastgpu.co/gpu-price-per-vram.md](https://fastgpu.co/gpu-price-per-vram.md)
- **REST API (JSON / Markdown / CSV):** `GET https://fastgpu.co/api/v1/vram-benchmark`
- **Remote MCP Server:** `https://fastgpu.co/api/mcp` (tool `benchmark_gpu_vram_price`, resources `fastgpu://benchmarks/gpu-price-per-vram` and `fastgpu://benchmarks/gpu-price-per-vram-markdown`)
