/* RUN139 — 30 November 2026, detector shared-supplier intake.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; current manager
12e57bc31aafe8913aa26b79869991c9a122b0b6; spine 6acdff919b52ed00f5255e14a3f52134714d1f7f;
ledger 9813d83df5eb685f149c5937375c1003872d6152. RUN132 workflow API
freshly checked: completed/success, 46292558378. No new Lean dispatch.
Kernel RUN114 commit 86695fb7b966ce2376deacd5f937e3b2c22c9092 contains
ONLY RUN114_DETECTION_REVERSE.py. Directory listing has no projection JSON,
local /mnt/data empty. The script's reported output 42442 bytes and SHA256
45e1f0f710a59fffe38645a94b86aa365bc3cf12d39782101cd960a62a213245
are peer evidence, NOT independent authentication by this lane.
No full duplicate scan or synthetic marginal estimate. Actual projected
marginal counts UNAVAILABLE until these precise bytes are handed over.
Fresh pinned source reads and executed JS span/anchor census:
Separation cbd60ebb20b771dc6107f3d54df0397ee7707e4d 199–236: 38 code lines;
NearMaximum dbbca26cdd462dedf352f136a493f43596ba68f1 80–118: 39;
SparseThetaSum 7c3ab33ebfb2e34b81e79db63a2decc029146d53 62–81: 20;
same SparseThetaSum 30–56: 27; NaturalFormNear 2393479c4efe2c146f1251298992c00021cba4c8
65–130: 66 (partial span, not entire theorem).
Exact actual source mentions: Separation 203 approximation, 216 near-max,
220 isolation, 222 reproduction; NaturalFormNear 76 near-max, 92 reproduction,
86 weighted majorant; SparseThetaSum 67 weighted majorant (30 declaration,
58 doc comment not a proof edge). Hence replacing detector alone while
retaining approximation cannot retire near-max or reproduction; replacing
isolation alone while retaining approximation cannot retire weighted majorant.
This independently checks source sharing, not exhaustive kernel consumers.
RUN114 reports isolation sole direct caller detector; near-max/reproducer
each shared by detector and approximation, all mask 51. Preserve distinct
carrierForm and F near-max contexts, original all-x approximation, strict
4 epsilon B^(7m)+epsilon < |K0(1)|, weights, measures and all six comparison
clauses. Prefer in-place isolation or K reduction only if actual body smaller.
At fixed imports and unchanged rest, 20 and 39 are local maximum possible
line budgets, NOT transitive savings; no replacement candidate authorized.
Original 76149 vs accepted alternate 81138 lines; zero verified subtraction.
Below is a prepared projection-only consumer, NOT executed on authentic data
in RUN139. It authenticates exact peer output before analyzing any edges.
It uses full three-role incoming lists for selected declarations, protects
root IDs and external live consumers, and leaves cycles conservatively live.
A cut means hypothetical removal of a VALUE edge, not proof or source deletion.
No full transitive closure, no original Main reachability claim, no O(N)
general proof search claim. Time/space O(Vs+Es) per fixed scenario on supplied
selected projection, with hashing linear in projection bytes.
RESUME HERE: kernel lane persist the exact RUN114 detection.json (42442 bytes,
SHA above) under its existing evidence path and send path to acceleration;
execute node RUN139_DETECTION_PROJECTION_INTAKE.mjs detection.json, retain
output and re-evaluate isolation/near-max only after authentic shared edges.
HANDOFF TO manager, kernel, URT, integration/editor. All proof gaps remain.
*/
import fs from "node:fs";
import crypto from "node:crypto";
const need=(p,m)=>{if(!p)throw Error(m)};
const key=id=>JSON.stringify(id);
const roles=["type","value","structural"];
const label=r=>r.id.map(x=>x[1]).join(".");
const rawPin="a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff";
function analyze(p){
  need(p.raw_sha256===rawPin&&p.terminal_bit===32&&p.verified_net_reduction===false,"graph scope");
  const bit=p.terminal_bit, roots=new Set(p.root_order.map(key));
  const records=[p.detector,...p.suppliers];
  const all=new Map(records.map(r=>[key(r.id),r]));
  need(all.size===records.length,"duplicate selected id");
  const active=new Map([...all].filter(([,r])=>r.mask&bit));
  const find=name=>{const matches=records.filter(r=>r.id.at(-1)[1]===name);
    need(matches.length===1,"missing or ambiguous "+name);return key(matches[0].id)};
  const d=find("eq_zero_of_integral_fNatural_tableTheta"), a=find("exists_fNatural_approx"),
    n=find("exists_near_max"), i=find("isolation"), r=find("reproducing_formula_modKernel");
  need(key(p.detector.id)===d,"wrong detector");
  const edges=[], ext=new Set(), roleCounts=new Map();
  for(const [t,row] of active){
    need(row.reverse&&typeof row.mask==="number","record schema");
    roleCounts.set(t,Object.fromEntries(roles.map(role=>[role,0])));
    for(const role of roles){
      need(Array.isArray(row.reverse[role]),"missing role "+role);
      const seen=new Set();
      for(const from of row.reverse[role]){
        const s=key(from.id);
        need(!seen.has(s),"duplicate incoming edge");seen.add(s);
        if(all.has(s))need(all.get(s).mask===from.mask,"mask mismatch");
        if(!(from.mask&bit)||s===t)continue;
        if(!active.has(s))ext.add(s);
        edges.push({s,t,role});roleCounts.get(t)[role]++;
      }
    }
  }
  function simulate(cuts){
    const cutSet=new Set(cuts.map(([s,t])=>JSON.stringify([s,t,"value"])));
    const count=new Map([...active.keys()].map(k=>[k,0])), out=new Map();
    const found=new Set();
    for(const e of edges){
      const ek=JSON.stringify([e.s,e.t,e.role]);
      if(cutSet.has(ek)){found.add(ek);continue}
      count.set(e.t,count.get(e.t)+1);
      if(active.has(e.s)){if(!out.has(e.s))out.set(e.s,[]);out.get(e.s).push(e.t)}
    }
    need(found.size===cutSet.size,"scenario edge not present");
    const q=[], dead=new Set();
    function enqueue(k){if(!roots.has(k)&&count.get(k)===0&&!dead.has(k)){dead.add(k);q.push(k)}}
    for(const [,t] of cuts)enqueue(t);
    for(let h=0;h<q.length;h++)for(const t of out.get(q[h])||[]){
      count.set(t,count.get(t)-1);need(count.get(t)>=0,"count underflow");enqueue(t)
    }
    return {conditional_selected_dead:[...dead].map(k=>active.get(k).id),count:dead.size};
  }
  const scenarios=[
    ["detector-isolation",[[d,i]]],["detector-near-max",[[d,n]]],
    ["detector-reproducer",[[d,r]]],["detector-approximation",[[d,a]]],
    ["detector-near-max-and-reproducer",[[d,n],[d,r]]],
    ["all-four-detector-edges",[[d,n],[d,r],[d,a],[d,i]]]
  ].map(([name,cuts])=>({name,...simulate(cuts)}));
  return {raw_sha256:p.raw_sha256,root_order:p.root_order,terminal_bit:bit,
    selected_live:active.size,external_live_consumers:ext.size,
    incoming_roles:[...active].map(([t,x])=>({id:x.id,counts:roleCounts.get(t)})),
    scenarios,verified_net_reduction:false,scope:"selected projection only; hypothetical value edge cuts"};
}
try{
  need(process.argv.length===3,"projection path required");
  const b=fs.readFileSync(process.argv[2]);
  need(b.length===42442,"projection byte length");
  need(crypto.createHash("sha256").update(b).digest("hex")==="45e1f0f710a59fffe38645a94b86aa365bc3cf12d39782101cd960a62a213245","projection SHA256");
  console.log(JSON.stringify(analyze(JSON.parse(b.toString("utf8"))),null,2));
}catch(e){console.error("BLOCKED: "+e.message);process.exitCode=2}
