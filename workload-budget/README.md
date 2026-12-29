# GPU workload budget for Q1 2027

[Compare the schedule online](https://fastgpu-gpu-workload-budget.static.hf.space/#from=github) or run the same calculation locally. The script needs Node.js with built-in fetch. It needs no package install, API key, account or GPU.

From this directory, write the example to a new file, edit the workload sizes and run it.

```sh
node cli.mjs --example > my-plan.json
node cli.mjs my-plan.json --from github
node cli.mjs my-plan.json --json --from github
```

A minimal example for one dense model, in billions of parameters, with a quarterly spending limit in USD follows. The token fields are in millions per run. Set a workload count or the daily serving hours to zero to omit it.

```json
{"size":8,"tunes":13,"method":"qlora","trainM":50,"hours":24,"streams":8,"context":8192,"precision":"bf16","batches":90,"inputM":50,"outputM":10,"setup":10,"spot":"yes","interval":30,"interruptions":1,"cap":500}
```

For a single cloud use `"mode":"one"`. Set `"spot":"no"` for jobs that cannot resume. Supply a per-run `deadline` in hours including setup. Configure charges you know, for instance `"costs":{"vast":{"disk":0.02,"fixed":30}}` for an assumed $0.02 per active machine-hour and $30 for the cloud over the quarter. These are illustration inputs. Fixed charges apply once per selected provider. Unknown charges are excluded.

## Reprice before you rent

Run `node cli.mjs my-plan.json --check` with a positive cap to check a budget before a job. Exit code 0 means the estimate fits, 2 means over budget, 3 means no complete set of rentals, and 1 means an invalid input or price check failure. This does not start a GPU.

Open the printed plan link to compare new quotes with the saved total. You can also pass that entire quoted link instead of the filename. A link includes all plan inputs in the fragment, so keep private cost assumptions out of public issues and logs. A card's email alert watches on-demand prices. Reopen the link for spot rates.

## Calculation

Each fine-tune or batch uses estimated runtime plus initial setup, rounded to the billing unit, multiplied by the returned machine rate and number of runs. The spot runtime already includes restart and checkpoint work. One inference endpoint uses the selected daily hours across the calendar quarter. The calculator compares combinations of the best offer per cloud and rate type for each workload. Only returned pay-as-you-go configurations with stock and rental links qualify. When the best mix spans clouds, include transfer costs in the cloud charges. The fixed fees can change the best mix.

The CLI reports USD. JSON reports totals and budget differences in cents, with machine rates and plan inputs in dollars. For each workload the output includes the public source query and check time. Data comes from [FastGPU's live job and inference APIs](https://fastgpu.co/docs?utm_source=github&utm_medium=workload-budget&utm_campaign=q1-2027). Only sizing parameters are sent. The comparison assumes today's prices and availability, excludes credits, taxes and unentered charges, and makes no guarantee about future spot bids. Review the actual offer before paying.

Some of the links are from our partners. We might earn a commission if you click one.
