#!/usr/bin/env node
/**
 * Zero-dependency CLI & independent math verifier for short, repeated GPU jobs.
 *
 * Usage:
 *   node check.mjs --preset ci-cuda-eval
 *   node check.mjs --preset comfyui-ltx-burst --runs 60 --verify-math
 *   node check.mjs --gpu h100-sxm --work-seconds 150 --overhead-seconds 30 --runs 40 --verify-math
 *   node check.mjs --preset t4-burst-inference --json
 *
 * Fetches live prices and verified billing meters from FastGPU's keyless API
 * (https://fastgpu.co/api/v1/short-job-cost), with automatic fallback to the open
 * live CSV dataset (https://fastgpu.co/api/v1/dataset/gpu-prices-current.csv) plus
 * meters.json. Independently recomputes every provider's billed seconds and total
 * bill locally (--verify-math) to confirm zero discrepancy.
 */
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const API_BASE = process.env.FASTGPU_API_BASE || "https://fastgpu.co";

const PRESETS = {
  "ci-cuda-eval": { label: "CI / PR CUDA test & eval run", gpu: "h100-sxm", gpus: 1, work: 150, overhead: 30, runs: 40 },
  "comfyui-ltx-burst": { label: "ComfyUI LTX-2.5 5s video clip burst", gpu: "rtx-pro-6000", gpus: 1, work: 20, overhead: 31, runs: 40 },
  "whisper-short-batches": { label: "Whisper large-v3 10-min audio batch", gpu: "a100-80gb", gpus: 1, work: 9, overhead: 20, runs: 60 },
  "paddleocr-pdf-batch": { label: "PaddleOCR-VL 250-page PDF batch", gpu: "rtx-4090", gpus: 1, work: 217, overhead: 30, runs: 30 },
  "b200-short-eval": { label: "B200 checkpoint & kernel eval burst", gpu: "b200", gpus: 1, work: 150, overhead: 30, runs: 30 },
  "t4-burst-inference": { label: "T4 30-second burst inference / embedding", gpu: "t4", gpus: 1, work: 20, overhead: 10, runs: 100 },
};

function parseArgs(argv) {
  const out = { verifyMath: true, json: false, limit: 12 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--json") out.json = true;
    else if (a === "--no-verify-math") out.verifyMath = false;
    else if (a === "--verify-math") out.verifyMath = true;
    else if (a === "--help" || a === "-h") out.help = true;
    else if (a.startsWith("--")) {
      const key = a.slice(2);
      const val = argv[++i];
      if (val === undefined) throw new Error(`Missing value for --${key}`);
      out[key] = val;
    }
  }
  return out;
}

function recomputeBilledSeconds(actualSeconds, increment, minimumSeconds, rounding) {
  if (!(actualSeconds > 0)) return 0;
  const step = increment === "per-second" ? 1 : increment === "per-minute" ? 60 : 3600;
  const units = actualSeconds / step;
  const whole = rounding === "down" ? Math.floor(units + 1e-9) : Math.ceil(units - 1e-9);
  return Math.max(Math.max(whole, 1) * step, Number(minimumSeconds) || 0);
}

function shownUsd(n) {
  return Math.ceil(n * 100 - 1e-9) / 100;
}

function fmtMoney(n) {
  return n > 0 && n < 0.01 ? "<$0.01" : `$${shownUsd(n).toFixed(2)}`;
}

function verifyRowMath(p, actualSeconds, runs) {
  const expectedBilled = recomputeBilledSeconds(actualSeconds, p.meter_increment, p.minimum_seconds, p.rounding);
  if (expectedBilled !== p.billed_seconds_per_run) {
    throw new Error(`Math mismatch on ${p.provider}: API billed_seconds=${p.billed_seconds_per_run}, local audit=${expectedBilled}`);
  }
  const rawTotal = (Number(p.machine_usd_hr) * expectedBilled * runs) / 3600;
  const roundedTotal = shownUsd(rawTotal);
  if (Math.abs(roundedTotal - Number(p.total_bill_usd)) > 0.02) {
    throw new Error(`Bill mismatch on ${p.provider}: API total=${p.total_bill_usd}, local audit=${roundedTotal.toFixed(2)}`);
  }
}

function parseCsvLine(line) {
  const out = [];
  let cur = "", q = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') { if (q && line[i + 1] === '"') { cur += '"'; i++; } else q = !q; }
    else if (ch === "," && !q) { out.push(cur); cur = ""; }
    else cur += ch;
  }
  out.push(cur);
  return out;
}

async function computeFromOpenCsv(args) {
  const meters = JSON.parse(readFileSync(join(HERE, "meters.json"), "utf8")).meters;
  const preset = args.preset ? PRESETS[args.preset] : (!args.gpu ? PRESETS["ci-cuda-eval"] : null);
  const gpuSlug = args.gpu || preset?.gpu || "h100-sxm";
  const gpus = Number(args.gpus || preset?.gpus || 1);
  const work = Number(args["work-seconds"] ?? preset?.work ?? 150);
  const overhead = Number(args["overhead-seconds"] ?? preset?.overhead ?? 0);
  const runs = Number(args.runs ?? preset?.runs ?? 40);
  const actual = work + overhead;

  const res = await fetch(`${API_BASE.replace(/\/$/, "")}/api/v1/dataset/gpu-prices-current.csv`);
  const lines = (await res.text()).trim().split(/\r?\n/);
  const hdr = parseCsvLine(lines[0]);
  const byProv = new Map();
  let updatedAt = null;
  let gpuName = gpuSlug;
  for (const line of lines.slice(1)) {
    const cols = parseCsvLine(line);
    const r = Object.fromEntries(hdr.map((h, i) => [h, cols[i] || ""]));
    if (r.offer_type !== "on-demand" && r.offer_type !== "community") continue;
    if (r.gpu_slug !== gpuSlug) continue;
    gpuName = r.gpu_model || gpuName;
    const rate = Number(r.price_usd_hr);
    const minG = Math.max(1, Number(r.min_gpu_count || 1));
    if (!(rate > 0) || minG < gpus) continue;
    if (r.fetched_at && (!updatedAt || r.fetched_at > updatedAt)) updatedAt = r.fetched_at;
    const machineHr = shownUsd(shownUsd(rate) * minG);
    if (!byProv.has(r.provider) || machineHr < byProv.get(r.provider).machine_usd_hr) {
      byProv.set(r.provider, { provider: r.provider, provider_label: r.provider_label || r.provider, gpus_billed: minG, machine_usd_hr: machineHr });
    }
  }

  const incLabels = { "per-second": "Per second", "per-minute": "Per minute", "per-hour": "Per hour" };
  const rows = [];
  for (const row of byProv.values()) {
    const m = meters[row.provider];
    if (!m) continue;
    const bs = recomputeBilledSeconds(actual, m.increment, m.minimumSeconds, m.rounding);
    const perRun = (row.machine_usd_hr * bs) / 3600;
    const total = perRun * runs;
    rows.push({
      ...row,
      meter_increment: m.increment,
      meter_label: incLabels[m.increment] || m.increment,
      minimum_seconds: m.minimumSeconds || 0,
      minimum_label: m.minimum || null,
      rounding: m.rounding || "up",
      billed_seconds_per_run: bs,
      per_run_usd: perRun,
      total_raw: total,
      total_bill_usd: shownUsd(total),
      total_bill_formatted: fmtMoney(total),
      rent_url: `${API_BASE.replace(/\/$/, "")}/go/${row.provider}?gpu=${gpuSlug}${row.gpus_billed > 1 ? `&count=${row.gpus_billed}` : ""}&src=cli-short-jobs`,
    });
  }
  const byHr = [...rows].sort((a, b) => a.machine_usd_hr - b.machine_usd_hr || a.provider_label.localeCompare(b.provider_label));
  const hrRank = new Map(byHr.map((r, i) => [r.provider, i + 1]));
  rows.sort((a, b) => a.per_run_usd - b.per_run_usd || a.machine_usd_hr - b.machine_usd_hr || a.provider_label.localeCompare(b.provider_label));
  rows.forEach((r, i) => { r.hourly_rank = hrRank.get(r.provider); r.bill_rank = i + 1; });

  let headline = null;
  const revs = [];
  for (const l of rows) {
    if (l.hourly_rank > 8) continue;
    const w = rows.find((x) => x.provider !== l.provider && x.machine_usd_hr > l.machine_usd_hr + 1e-9 && x.total_raw < l.total_raw - 1e-9 && l.total_raw / x.total_raw >= 1.05);
    if (w) revs.push({ w, l, mult: l.total_raw / w.total_raw });
  }
  revs.sort((a, b) => (a.l.hourly_rank === 1 ? 0 : 1) - (b.l.hourly_rank === 1 ? 0 : 1) || b.mult - a.mult);
  if (revs[0]) {
    const { w, l, mult } = revs[0];
    headline = {
      explanation: `${l.provider_label} is cheaper per hour ($${l.machine_usd_hr.toFixed(2)}/hr, #${l.hourly_rank} hourly) than ${w.provider_label} ($${w.machine_usd_hr.toFixed(2)}/hr, #${w.hourly_rank} hourly), yet costs ${mult.toFixed(1)}x more for ${runs} starts of ${actual}s (${l.total_bill_formatted} vs ${w.total_bill_formatted}) because it bills ${l.billed_seconds_per_run}s per start.`,
    };
  }
  return {
    updated_at: updatedAt,
    calculator_url: `${API_BASE.replace(/\/$/, "")}/gpu-cost-calculator?gpu=${gpuSlug}&minutes=${Number((work / 60).toFixed(2))}&overhead=${overhead}&runs=${runs}`,
    workload: { label: preset?.label || `${gpus}x ${gpuName}`, gpu: gpuName, gpus, work_seconds: work, overhead_seconds: overhead, actual_seconds_per_run: actual, runs },
    summary: { headline_reversal: headline },
    providers: rows.slice(0, Number(args.limit) || 12),
  };
}

function pad(s, width, right = false) {
  const text = String(s ?? "");
  return right ? text.padStart(width) : text.padEnd(width);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(
      [
        "Usage: node check.mjs [options]",
        "  --preset <id>            ci-cuda-eval | comfyui-ltx-burst | whisper-short-batches | paddleocr-pdf-batch | b200-short-eval | t4-burst-inference",
        "  --gpu <slug>             GPU slug (e.g. h100-sxm, a100-80gb, rtx-4090, rtx-pro-6000, b200, t4)",
        "  --gpus <1|2|4|8>         GPUs per run (default 1)",
        "  --work-seconds <n>       Active GPU compute seconds per run",
        "  --overhead-seconds <n>   Startup / container / model load seconds per run",
        "  --runs <n>               Number of repeated starts (default 40)",
        "  --limit <n>              Rows to show (default 12)",
        "  --verify-math            Independently audit every row's meter arithmetic (default)",
        "  --json                   Print raw verified JSON",
      ].join("\n"),
    );
    return;
  }

  const qs = new URLSearchParams({ src: "cli-short-jobs" });
  if (args.preset) qs.set("preset", args.preset);
  if (args.gpu) qs.set("gpu", args.gpu);
  if (args.gpus) qs.set("gpus", args.gpus);
  if (args["work-seconds"]) qs.set("work_seconds", args["work-seconds"]);
  if (args["overhead-seconds"]) qs.set("overhead_seconds", args["overhead-seconds"]);
  if (args.runs) qs.set("runs", args.runs);
  qs.set("limit", String(args.limit));

  const url = `${API_BASE.replace(/\/$/, "")}/api/v1/short-job-cost?${qs.toString()}`;
  let data = null;
  try {
    const res = await fetch(url, { headers: { accept: "application/json", "user-agent": "fastgpu-short-job-cli/1.0" } });
    if (res.ok) data = await res.json();
  } catch { /* fallback below */ }
  if (!data || data.error) {
    data = await computeFromOpenCsv(args);
  }

  const w = data.workload;
  if (args.verifyMath) {
    for (const p of data.providers) verifyRowMath(p, w.actual_seconds_per_run, w.runs);
  }

  if (args.json) {
    console.log(JSON.stringify(data, null, 2));
    return;
  }

  console.log(`\nWorkload : ${w.label}`);
  console.log(`GPU      : ${w.gpus}x ${w.gpu} | ${w.work_seconds}s compute + ${w.overhead_seconds}s startup = ${w.actual_seconds_per_run}s/start x ${w.runs} runs`);
  console.log(`Updated  : ${data.updated_at || "live"} | Math audit: ${args.verifyMath ? "VERIFIED" : "skipped"}`);

  if (data.summary?.headline_reversal) {
    console.log(`\nRanking reversal:\n  ${data.summary.headline_reversal.explanation}`);
  }

  console.log("\n" + [
    pad("Bill#", 6), pad("Hr#", 5), pad("Provider", 18), pad("$/hr", 9, true),
    pad("Meter", 24), pad("Billed", 9, true), pad("Total", 10, true), "Rent URL",
  ].join(" "));
  console.log("-".repeat(120));

  for (const p of data.providers) {
    const meter = p.minimum_label ? `${p.meter_label} (${p.minimum_label})` : p.meter_label;
    console.log([
      pad(`#${p.bill_rank}`, 6), pad(`#${p.hourly_rank}`, 5), pad(p.provider_label.slice(0, 17), 18),
      pad(`$${Number(p.machine_usd_hr).toFixed(2)}`, 9, true), pad(meter.slice(0, 23), 24),
      pad(`${p.billed_seconds_per_run}s`, 9, true), pad(p.total_bill_formatted, 10, true), p.rent_url,
    ].join(" "));
  }

  console.log(`\nInteractive calculator: ${data.calculator_url}`);
  console.log("Some of the links are from our partners. We might earn a commission if you click one.\n");
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
