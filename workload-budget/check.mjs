// Composite action. Keep the plan and links out of logs. Return totals to the caller.
import { realpath, readFile, appendFile, stat } from "node:fs/promises";
import { isAbsolute, relative, resolve, extname, sep } from "node:path";
import { collect, price, inputs } from "./budget.mjs";

async function check({GITHUB_WORKSPACE:root,GITHUB_OUTPUT:output,PLAN_FILE:file}){
  if(!root || !output || !file || isAbsolute(file) || extname(file)!==".json") return 1;
  const dir=await realpath(root), src=await realpath(resolve(dir,file));
  const inside=relative(dir,src);
  if(inside===".." || inside.startsWith(".."+sep) || isAbsolute(inside) || extname(src)!==".json") return 1;
  const info=await stat(src);
  if(!info.isFile() || info.size>65536) return 1;
  const raw=JSON.parse(await readFile(src,"utf8"));
  if(!["size","hours","tunes","batches","cap"].every(k=>Object.hasOwn(raw,k))) return 1;
  const p=inputs(raw);
  if(!p.cap) return 1;
  const result=price(p,await collect(p,AbortSignal.timeout(25000)),{from:"github"});
  if(!result.best) return 3;
  const {best,headroom}=result;
  if(!Number.isSafeInteger(best.total) || !Number.isSafeInteger(headroom)) return 1;
  await appendFile(output,"total_cents="+best.total+"\nheadroom_cents="+headroom+"\n");
  return headroom<0?2:0;
}
const code=await check(process.env).catch(()=>1);
console.log([
  "GPU estimate fits the quarterly limit.",
  "Check the plan file, positive cap and availability of current prices.",
  "GPU estimate exceeds the quarterly limit.",
  "No complete set of in-stock rentals for this plan."
][code]);
process.exitCode=code;
