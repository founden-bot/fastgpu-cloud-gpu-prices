# Q1 2027 Hyperscaler-to-GPU-Cloud Migration TCO CLI

Zero-dependency Python CLI that reads FastGPU's live CC BY 4.0 GPU price feed (`https://fastgpu.co/api/v1/dataset/gpu-prices-current.json`) and computes exact 90-day compute plus outbound egress savings when moving 24/7 LLM inference, fine-tuning sprints, or video-generation pipelines off AWS, Google Cloud, or Azure onto independent GPU clouds.

## Quick start

```bash
# 24/7 8x H200 LLM inference (AWS baseline, 730 hrs/mo, 5 TB/mo egress)
python3 q1_migration_tco.py --gpu "H200" --gpus 8 --hours 730 --egress-tb 5

# Q1 8x H100 SXM fine-tuning sprint (240 hrs/mo, 3 TB/mo egress)
python3 q1_migration_tco.py --gpu "H100 SXM" --gpus 8 --hours 240 --egress-tb 3

# Video & image generation node on 96 GB Blackwell RTX PRO 6000 (360 hrs/mo, 8 TB/mo egress)
python3 q1_migration_tco.py --gpu "RTX PRO 6000" --gpus 1 --hours 360 --egress-tb 8 --hyperscaler gcp
```

## Live web tools

- [Q1 2027 Hyperscaler Migration & 90-Day TCO Planner](https://fastgpu.co/q1-gpu-migration?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)
- [Q1 2027 Migration Engineering Playbook](https://fastgpu.co/blog/migrate-aws-gcp-azure-gpu-q1-2027-tco?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)
- [GPU Cloud Hidden Costs (Egress, SLA & Billing Terms)](https://fastgpu.co/gpu-cloud-hidden-costs?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)
- [GPU Server Acceptance Test Checklist](https://fastgpu.co/test-gpu-server?utm_source=github&utm_medium=readme&utm_campaign=q1-2027-migration)
