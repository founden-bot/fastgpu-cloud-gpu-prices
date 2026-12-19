# Installing FastGPU MCP Server

FastGPU (`https://fastgpu.co/api/mcp`) is a **public, zero-authentication remote MCP server** over Streamable HTTP. No local build, API key, or account is required.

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
        "estimate_finetune_cost"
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
- "What is the cheapest live H100 SXM, B200, and RTX 5090 cloud GPU right now?"
- "What GPU setup can serve Llama 3.3 70B at INT4 under $2/hr?"
- "Estimate the QLoRA fine-tuning cost for a 32B model for 8 hours."

All three tools (`list_gpu_prices`, `match_workload`, `estimate_finetune_cost`) are read-only, never require credentials, and never provision or charge anything.

Full docs: https://fastgpu.co/docs
