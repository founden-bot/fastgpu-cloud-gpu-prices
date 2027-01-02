# Installing FastGPU MCP Server

FastGPU (`https://fastgpu.co/api/mcp`) is a **public, zero-authentication remote MCP server** over Streamable HTTP. No local build, API key, or account is required.

<!-- workload-budget -->
## Estimate a quarter before ordering GPUs

For one dense model, [compare fine-tuning, an online endpoint and offline batches](https://fastgpu-gpu-workload-budget.static.hf.space/#from=github). Include training tokens across all epochs and separate the input from the output tokens processed in each batch. Set a limit and download the plan as JSON to [check it before a job](workload-budget/#check-in-github-actions).

The [Claude Code plugin](https://github.com/founden-bot/fastgpu-claude-plugin), [Cursor project skill](https://github.com/founden-bot/fastgpu-cursor-plugin) and [Gemini CLI extension](https://github.com/founden-bot/fastgpu-gemini) each include the same calculator. You can ask for a new price by supplying the saved plan link. It includes the workload and any costs you entered.

For assistants using only the hosted connector, try this example.

> Use FastGPU’s plan_gpu_job twice, for QLoRA and batch inference, and plan_monthly_inference for serving. Price an 8B dense model. Allow 13 fine-tunes of 50M tokens each. Serve 8 concurrent streams with 8K context in BF16 for 24 hours per day over 90 days. Run 90 batches of 50M input and 10M output tokens each. Compare restartable jobs with one interruption per run against uninterrupted rentals. Add 10 minutes of setup to each batch and tune. Show the machine price, billing increment, stock, assumptions, taxes or storage excluded, and a source for each quote. Link to the in-stock rentals and the GPU's on-demand price alert. Do not book or pay.

Use the [interactive comparison](https://fastgpu-gpu-workload-budget.static.hf.space/#from=perplexity) to check the combined total, change the region or add disk and transfer charges.
<!-- /workload-budget -->

## Perplexity

When your plan supports [custom remote connectors](https://www.perplexity.ai/changelog/what-we-shipped---march-13-2026), add FastGPU as a remote MCP connector with open authentication. The server URL is

```text
https://fastgpu.co/api/mcp?src=mcp-perplexity
```

Try asking “I need one H100 SXM for a short job. Which offers report available stock? Show me the minimum hourly machine cost, separately billed resources, when the price was checked, and the rental link.” If the available results cannot confirm a single GPU or its availability, ask for a price comparison without a stock guarantee.

[Run your own hourly budget comparison in Colab](https://colab.research.google.com/github/founden-bot/fastgpu-cloud-gpu-prices/blob/main/notebooks/single_gpu_budget.ipynb).

## Cline (VS Code / Cursor)

Add the following entry to your `cline_mcp_settings.json` (open Cline -> MCP Servers -> Configure MCP Servers):

```json
{
  "mcpServers": {
    "fastgpu": {
      "url": "https://fastgpu.co/api/mcp",
      "type": "streamableHttp",
      "disabled": false,
      "autoApprove": [
        "list_gpu_prices",
        "match_workload",
        "benchmark_gpu_vram_price",
        "estimate_finetune_cost",
        "plan_gpu_job",
        "plan_monthly_inference",
        "list_llm_serving_speeds",
        "get_model_gpu_matrix"
      ]
    }
  }
}
```

## Claude Code

```bash
/plugin install fastgpu --marketplace founden-bot/fastgpu-claude-plugin
```

Or add the remote MCP server directly:

```bash
claude mcp add --transport http fastgpu https://fastgpu.co/api/mcp
```

## Gemini CLI

```bash
gemini extensions install https://github.com/founden-bot/fastgpu-gemini
```

Includes `/fastgpu:price`, `/fastgpu:budget`, and `/fastgpu:vram` (Q1 2027 `$/GB-VRAM/hr` and dedicated-monthly vs on-demand benchmark).

## n8n AI Agents & Workflows

Add an **MCP Client Tool** node pointing to `https://fastgpu.co/api/mcp` (Streamable HTTP, no authentication), or import FastGPU's ready-to-run workflow template [`n8n/q1-2027-gpu-vram-budget-router.json`](n8n/q1-2027-gpu-vram-budget-router.json) (submitted on n8n Creator Portal as workflow `#27416`).

## Cursor / Windsurf / Claude Desktop / Codex

Add to your MCP config file (`.cursor/mcp.json`, `claude_desktop_config.json`, or `~/.codeium/windsurf/mcp_config.json`):

```json
{
  "mcpServers": {
    "fastgpu": {
      "url": "https://fastgpu.co/api/mcp"
    }
  }
}
```

## Verify Installation

Ask your assistant:
- "Rank Q1 2027 cloud GPUs by $/GB-VRAM/hr for >= 80GB VRAM using `benchmark_gpu_vram_price`, comparing elastic hourly clouds against 24/7 flat-monthly dedicated bare metal."
- "What is the cheapest live H100 SXM, H200, B200, RTX PRO 6000, and RTX 5090 cloud GPU right now?"
- "What GPU setup can serve Llama 3.3 70B at INT4 under $2/hr?"
- "Estimate the QLoRA fine-tuning cost for a 32B model for 8 hours."

All 12 tools on FastGPU MCP Server v2.1.0 (`/.well-known/mcp/server-card.json` and `/.well-known/agent-card.json`) are read-only, never require credentials, and never provision or charge anything.

Full docs: https://fastgpu.co/docs | Live `$/GB-VRAM/hr` benchmark: https://fastgpu.co/gpu-price-per-vram
