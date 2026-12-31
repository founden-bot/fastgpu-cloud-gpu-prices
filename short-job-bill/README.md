# Short & Repeated GPU Job Bill Verifier

When a team runs dozens of short GPU jobs per day (pull-request CUDA tests, Whisper audio batches, ComfyUI video clip bursts, document OCR runs, or short eval sweeps), a minimum billing charge on every start can reverse the hourly price ranking.

These zero-dependency scripts query FastGPU's live keyless API (`GET https://fastgpu.co/api/v1/short-job-cost`), **independently recompute every cloud's billed seconds and total bill locally** from the raw rate and documented billing increment, and highlight where a higher hourly rate actually produces a lower invoice.

## Quick start (zero dependencies)

### Node 20+

```bash
# 40 pull-request CUDA eval runs on H100 SXM (2m30s compute + 30s startup)
node short-job-bill/check.mjs --preset ci-cuda-eval

# 40 ComfyUI LTX-2.5 5s video clips on RTX PRO 6000 (timed: 20s clip + 31s load)
node short-job-bill/check.mjs --preset comfyui-ltx-burst

# 60 Whisper large-v3 10-min audio batches on A100 80GB (Open ASR Leaderboard timing)
node short-job-bill/check.mjs --preset whisper-short-batches

# 100 T4 30-second bursts (60s hyperscaler minimum vs per-second clouds)
node short-job-bill/check.mjs --preset t4-burst-inference

# Any custom GPU, compute duration, startup overhead, and run count
node short-job-bill/check.mjs --gpu rtx-4090 --work-seconds 25 --overhead-seconds 10 --runs 100
```

### Python 3 (stdlib only)

```bash
python3 short-job-bill/check.py --preset ci-cuda-eval
python3 short-job-bill/check.py --preset b200-short-eval --runs 30
python3 short-job-bill/check.py --gpu a100-80gb --work-seconds 9 --overhead-seconds 20 --runs 60
```

### Plain `curl`

```bash
curl -s "https://fastgpu.co/api/v1/short-job-cost?preset=ci-cuda-eval" | jq '.summary.headline_reversal, .providers[:5]'
```

## Real timed presets included

| Preset ID | Workload | GPU | Timing per start | Basis |
|---|---|---|---|---|
| `ci-cuda-eval` | CI / PR CUDA test & eval run | H100 SXM | 150s work + 30s startup (3 min) | Standard PR GPU test workflow |
| `comfyui-ltx-burst` | ComfyUI LTX-2.5 5s video clip burst | RTX PRO 6000 | 20s clip + 31s load (51 s) | Timed by FastGPU on rented RTX PRO 6000 |
| `whisper-short-batches` | Whisper large-v3 10-min audio batch | A100 80GB | 9s compute + 20s load (29 s) | Open ASR Leaderboard (arXiv:2510.06961v4) |
| `paddleocr-pdf-batch` | PaddleOCR-VL 250-page PDF batch | RTX 4090 | 217s OCR + 30s startup (4m 7s) | PaddleOCR-VL paper (arXiv:2510.14528v4) |
| `b200-short-eval` | B200 checkpoint & kernel eval burst | B200 | 150s work + 30s startup (3 min) | Flagship short eval workflow |
| `t4-burst-inference` | T4 30-second burst inference | T4 | 20s inference + 10s cold start (30 s) | Hyperscaler 60s min vs per-second |

## Interactive web & agent tools

- **Interactive calculator on FastGPU:** [fastgpu.co/gpu-cost-calculator](https://fastgpu.co/gpu-cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=short-gpu-jobs)
- **Hugging Face Space:** [fastgpu/short-gpu-job-bill](https://huggingface.co/spaces/fastgpu/short-gpu-job-bill)
- **MCP server (Claude, Cursor, Windsurf, Gemini):** tool `compare_short_gpu_jobs` at `https://fastgpu.co/api/mcp`
- **Guide:** [Why minimum charges reverse hourly rankings on short repeated GPU jobs](https://fastgpu.co/blog/short-repeated-gpu-jobs-minimum-charges?utm_source=github&utm_medium=readme&utm_campaign=short-gpu-jobs)
