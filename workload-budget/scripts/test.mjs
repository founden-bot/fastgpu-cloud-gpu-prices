import assert from "node:assert/strict";
import { inputs,example,share,restore,requests,price,days } from "../budget.mjs";
import { test } from "node:test";
const now=Date.now();
const base="https://fastgpu.co/";
const p={...example,tunes:2,batches:0,hours:2,setup:6};
function offer(provider,rate,mode="on-demand") {
  return {provider,provider_label:provider,availability:"in-stock",billing_increment:"per-second",
    usd_per_hr:rate,usd_per_gpu_hr:rate,rent_url:base+"go/"+provider+"?gpu=a100-80gb&src=api"+(mode==="spot"?"&rate=spot":""),
    offer_type:mode,monthly_usd:rate*60,billed_hours:1,expected_hours:2,meets_deadline:true};
}
const card={gpu:"A100 80GB",page_url:base+"gpus/a100-80gb",gpu_count:1,wall_clock_hours:1,meets_deadline:true,replicas:1,gpus_per_replica:1};
const meta={updated_at:new Date(now).toISOString(),stale:false,assumptions:{expected_interruptions:1,checkpoint_interval_min:30}};
function data() {
  return {
    tune:{...meta,workload:{kind:"qlora",params_b:8},configurations:[
      {...card,on_demand:offer("vast",3),spot:offer("vast",1,"spot")},
      {...card,on_demand:offer("runpod",2)}
    ]},
    serve:{...meta,workload:{kind:"llm",params_b:8,hours_per_month:60},configurations:[
      {...card,hourly:offer("vast",0.6)},{...card,hourly:offer("runpod",0.5)}
    ]}
  };
}
test("a quarter uses actual days, whole-node charges and setup once per run",()=>{
  assert.equal(days,90);
  const a=price({...p,cap:94.20},data());
  assert.equal(a.best.total,9420);
  assert.equal(a.headroom,0);
  assert.equal(a.one.total,9440);
  assert.equal(a.onDemand.total,9440);
  assert.equal(a.best.selected[0].mode,"spot");
  assert.equal(price({...p,mode:"one"},data()).best.total,9440);
});
test("fixed charges apply once per chosen provider and change the assignment",()=>{
  const plan={...p,costs:{vast:{fixed:12},runpod:{fixed:5,disk:0.01}}};
  const r=price(plan,data());
  assert.deepEqual(r.best.providers,["runpod"]);
  assert.equal(r.best.total,9440+500+180+2);
  assert.deepEqual(restore(new URL(share(plan,"cursor")).hash),{plan:inputs(plan),from:"cursor"});
  assert.ok(!JSON.stringify(requests(plan)).includes("fixed"));
});
test("exclude stale, unsupported, missing, wrong-card and mismatched links",()=>{
  const d=data();
  assert.throws(()=>price(p,d,{now:now+41*60000}),/fresh/);
  d.tune.configurations[0].spot.rent_url=undefined;
  d.tune.configurations[0].on_demand.availability="unknown";
  d.tune.configurations[1].on_demand.rent_url=base+"go/vast?gpu=a100-80gb";
  assert.equal(price(p,d).best,null);
  d.tune.configurations[1].on_demand.rent_url="https://example.org/go/runpod?gpu=a100-80gb";
  assert.equal(price(p,d).best,null);
  d.tune.configurations[1].on_demand.rent_url=base+"go/runpod?gpu=a100-80gb&count=8";
  assert.equal(price(p,d).best,null);
  d.tune.configurations[1].on_demand.rent_url=base+"go/runpod?gpu=a40";
  assert.equal(price(p,d).best,null);
  d.tune.stale=true;
  assert.throws(()=>price(p,d));
});
test("respect deadlines, stock, billing increments, spot choice and origin",()=>{
  const d=data();
  assert.equal(price({...p,deadline:1},d).best,null);
  assert.equal(price({...p,deadline:2},d).best.total,9440);
  d.tune.configurations[1].on_demand.billing_increment="per-hour";
  const r=price({...p,spot:"no"},d,{onSpace:true,from:"gemini"});
  assert.equal(r.best.total,9660);
  assert.match(r.best.selected[0].rent,/src=hf-budget-tune&via=budget-gemini/);
  assert.equal(price(p,d).best.selected[0].mode,"spot");
  delete d.tune.configurations[0].spot.rent_url;
  assert.equal(price(p,d).best.selected[0].mode,"on-demand");
  d.serve.configurations.forEach(c=>c.hourly.availability="out");
  assert.equal(price(p,d).best,null);
});
test("batch alone, no silent fallback to a different workload",()=>{
  const plan={...p,tunes:0,hours:0,batches:3,setup:0};
  assert.deepEqual(Object.keys(requests(plan)),["batch"]);
  const batch=data().tune;
  assert.throws(()=>price(plan,{batch}));
  batch.workload.kind="batch-inference";
  assert.equal(price(plan,{batch}).best.total,600);
  assert.throws(()=>inputs({...plan,batches:0}));
  assert.throws(()=>inputs({...plan,interruptions:-1}));
  assert.throws(()=>inputs({...plan,typo:2}));
  assert.throws(()=>restore("#size=9&size=8"));
});
test("a snapshot is a reference amount, never an input to live quotes",()=>{
  const saved=restore(new URL(share(p,"claude",9000)).hash);
  assert.equal(saved.previous,9000);
  assert.equal(price(saved.plan,data()).best.total-saved.previous,420);
});
test("monthly server bills every month and attached disk even while idle",()=>{
  const d=data(),row=d.serve.configurations[0];
  row.flat_monthly_server={...offer("unihost",1),term_label:"Monthly",gpu_count:1,server_monthly_usd:10,monthly_usd:10};
  const v=price({...p,costs:{unihost:{disk:0.01}}},d);
  const monthly=v.best.selected[1];
  assert.equal(monthly.mode,"monthly");
  assert.equal(monthly.months,3);
  assert.equal(monthly.compute,3000);
  assert.equal(monthly.disk,2160);
  assert.ok(monthly.rent.includes("review-serve-unihost-1-monthly"));
  assert.ok(price(p,d,{onSpace:true,from:"hf"}).best.selected[1].rent.includes("rate=month"));
  assert.equal(price({...p,monthly:"no"},d).best.total,9420);
  assert.equal(restore("#v=1&hours=2").plan.monthly,"no");
  for(const field of [{term_label:"12-month term"},{gpu_count:2},{monthly_usd:20},{availability:"unknown"}]) {
    const current=data();
    current.serve.configurations[0].flat_monthly_server={...row.flat_monthly_server,...field};
    assert.equal(price(p,current).best.total,9420);
  }
});
test("funding and alert links are for the actual chosen provider and GPU",()=>{
  const r=price(p,data(),{from:"claude"});
  for(const q of r.best.selected) {
    const guide=new URL(q.guide), alert=new URL(q.alert);
    assert.equal(guide.pathname,"/providers/"+q.provider);
    assert.equal(guide.hash,"#start");
    assert.equal(guide.searchParams.get("utm_source"),"claude");
    assert.equal(alert.pathname,"/gpus/"+q.slug);
    assert.equal(alert.hash,"#price-alert");
    assert.equal(alert.searchParams.get("utm_content"),"alert-"+q.kind);
  }
  assert.throws(()=>inputs({...p,cap:.001}));
});
test("an assistant opens the correct live offers without a tracked redirect",()=>{
  for(const from of ["claude","github","gemini","cursor"]) {
    for(const job of price(p,data(),{from}).jobs) for(const row of job.rows) {
      const review=new URL(row.rent);
      assert.equal(review.pathname,"/providers/"+row.provider+"/"+row.slug);
      assert.equal(review.hash,"#offers");
      assert.equal(review.searchParams.get("utm_content"),["review",job.kind,row.provider,row.count,row.mode].join("-"));
      assert.equal(review.searchParams.get("utm_source"),from);
      assert.equal(review.searchParams.get("utm_medium"),"workload-budget");
    }
  }
});
