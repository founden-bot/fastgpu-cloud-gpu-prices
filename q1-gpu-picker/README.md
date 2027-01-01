# Q1 2027 Cloud GPU Picker CLI (`pick_gpu.py`)

Zero-dependency Python 3 script that pulls live real-time GPU pricing from [FastGPU](https://fastgpu.co/calculator?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker) (`https://fastgpu.co/api/v1/gpus`), sizes VRAM for Q1 2027 open models (`Qwen4-35B-A3B`, `Muse-Glimmer-1.5-30B`, `DeepSeek-V4.1-Flash`, `Llama 3.3 70B`, `FLUX`, `LTX-2.5`, `Wan 2.2`), estimates `$/1M output tokens`, and prints direct interactive links to compare live in-stock On-Demand, Spot (Interruptible), and Flat Monthly GPU clouds.

## Quick start

```bash
# vLLM serving for Qwen4-35B-A3B (INT4, 300 hours/month)
python3 pick_gpu.py --model qwen4-35b-a3b --workload vllm --hours 300

# Offline batch inference for Llama 3.3 70B (100 hours/month)
python3 pick_gpu.py --model llama-3-3-70b --workload batch --quant int4 --hours 100

# Direct 80 GB VRAM budget (24/7 monthly run)
python3 pick_gpu.py --vram 80 --hours 730

# ComfyUI video generation (LTX-2.5, 40 hours/month)
python3 pick_gpu.py --model ltx-2-video --workload comfyui --hours 40

# JSON output for CI or FinOps budget scripts
python3 pick_gpu.py --model llama-3-3-70b --workload batch --json
```

## Full interactive comparison

- **Live Q1 Model / VRAM / Hours Picker (On-Demand, Spot, Flat Monthly, US/EU/Asia & $0 Egress filters):** [fastgpu.co/calculator](https://fastgpu.co/calculator?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker)
- **Live Spot vs On-Demand vs Flat Monthly Flagship Table (B200, H200, H100 SXM, L40S, RTX 5090, RTX 4090, A100 80GB):** [fastgpu.co/spot-vs-on-demand](https://fastgpu.co/spot-vs-on-demand?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker)
- **Hardened One-Click Containers (Open WebUI, vLLM, ComfyUI with pre-downloaded models):** [fastgpu.co/one-click-gpu-setups](https://fastgpu.co/one-click-gpu-setups?utm_source=github&utm_medium=readme&utm_campaign=q1-gpu-picker)
