#!/usr/bin/env node
/*
RUN86 — 28 November 2026: accepted A1 exact-context native replay and independent
receipt/mask reconciliation. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine 9740bf583d9b0ea854700851f76b41035b6c0d4b;
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e; five lightning checkpoints read.
RUN109 baseline retained; newer peer RUN111 terminal accepted, do not replay it.

Actual native Actions 46179850211, 2026-11-28T19:18:53Z. State path
compute/rh-compact-a1-diagnostic-branches-20261128 on cathedral-research-state.
status blob 810b63d073caaace3e920ba243c032616d456462; PASS 410.26 s.
run85_supplier.json 68cdf0d0f0803c2996676a981fea7fcd7641254f:
first lake_options branch compiled exit 0 in 33.09 s. Candidate
d71783e30967c3ace6f549f870e3454b793d90d3. Exact project options AS A SET
resolve the observed elaboration obstruction; no claim which option alone.
Explicit-target/map-index branches not executed (unnecessary). 14 source controls
rejected in native job. Supplier-stage statement_bridge_checked=false is NOT
the final bridge result: subsequent MarkedTransportRun57.lean
cdef56739a434142ff7e986bf9f48fa7cffc9f2a compares original leaf type by
isDefEq and exact universes, inserts 3 callers through normal kernel addDecl,
and checks original exact types, direct value-edge substitutions and axioms.
a1_transport.json e9e14fbd2a985d7b90f1a62eb840982c2261e413, exit 0, 6.88 s;
four axiom audits accepted, only propext, Classical.choice, Quot.sound.
run71.json 01941d245ef0cedef557028eeccd9ab25255127e verifies cache,
native_verified=true, strict_graph_accepted=true. full_RH_replay=false.
a1_graph_result e8012d83e891efb9bf6d303dc1ecc298759a414b, graph 107.5 s,
guarded native scan/prune 24.06 s, all eight actual theorem roots no-drop.
Bounded scans have pending nodes; separate full graph closure completes.
union_summary 4f380d5f27ddb9a790ac93ab48efa60a5c7759b6:
131780 union nodes, 4476746 edges, zero missing. Independent JS calculation
on actual connector receipts executed this run: all eight complete root audits
agree with membership histogram, standard axiom counts, no unsafe/partial,
no sorryAx. Pairs old/new/shared/old-only/new-only:
126574/126575/126551/23/24;
126738/126739/126714/24/25;
126765/126766/126740/25/26;
131753/131754/131727/26/27.
All old roots union=131753, all new=131754; shared=131727; old-only=26,
new-only=27. Terminal LOCAL pair edge delta +255. This is not net graph
compression, nor a globally retired dependency. Old four named targets absent
from local new roots; replacement helper reachable from all four new roots.
The 131780-node union is not an RH terminal graph.

Dynamic branch decision, after actual successful first elaboration:
(a) stop header repairs; merge equivalent candidate contexts only after checked
    type/axiom/edge guards; no duplicate native replay.
(b) parse actual multiline value-edge log fc2ba72f63d7ab25b11a68cebf14b7df6e854413:
    original leaf directly uses exists_mul_mem_integralAbove; new leaf does not.
    Both still directly use exists_reps_integralAbove, and new uses
    kernelRun54_local_double_integral. Both final callers directly use
    Data.exists_indexDvd_fourierOp_pow. Exact names parsed, not substring counts.
(c) source-matched surviving paths:
    ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33 lines 95-98
    exists_reps_integralAbove -> exists_mul_mem_integralAbove p c.out 1.
    LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45 line 136
    Data.exists_indexDvd_fourierOp_pow -> exists_mul_mem_integralAbove
    with nontrivial d. LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547
    lines 285-296: final index caller includes level-prime branch.
    Additionally ClassReps line 70 weylGauge_le_one_of_integralAbove uses
    the same supplier with d=1; its reachability from new roots not yet measured.
    Thus do not retire shared approximation. Both direct new-root edges
    confirmed in actual native log; inner bypasses source-matched, full named
    membership artifact not read in this session.
(d) resistance recomputed: no need to repair an accepted header. Next audit the
    retained shared approximation paths in the existing graph, not a cold build
    or a duplicate local simplification. RUN83 determinant candidate remains
    separate and NOT accepted by this replay. Preserve native RUN85 and RUN111.
No native Lean executed in this session; actual earlier CI outputs inspected,
and arithmetic/multiline exact-name audit executed in JS. No general O(N) proof
discovery claim. Human A1/star/RH remain OPEN.
Reproduce this receipt audit: node RUN86_A1_ACCEPTED_MASK_RECONCILIATION.mjs
  /path/to/outputs/a1
RESUME HERE: execute existing RUN80_A1_RETAINED_APPROX_PATHS.mjs on the
retained RUN85 a1/a1_graph artifact (a1_union.jsonl SHA256
c820ac9c94c94e70ba80ea551f431340f05118ca9bfc27743d6f02f75e05a34c,
root_membership.jsonl SHA256
74d62a64281189c91b3ea2d7af354829291a99bd924d87b6c5478bd450dff948);
report exact named masks before attempting terminal transport. No duplicate build.
HANDOFF kernel/theta/acceleration/integration/audit.
*/
import fs from "node:fs";
import path from "node:path";
const dir=process.argv[2];
const req=(b,m)=>{if(!b)throw Error(m)};
req(dir,"provide outputs/a1 path");
const read=f=>fs.readFileSync(path.join(dir,f),"utf8");
const j=f=>JSON.parse(read(f));
const u=j("a1_graph/union_summary.json"), c=j("a1_graph/caller_reachability.json");
const hist=Object.entries(u.mask_histogram).map(([m,n])=>[+m,n]);
req(hist.every(([m,n])=>Number.isInteger(m)&&m>0&&m<256&&Number.isSafeInteger(n)&&n>0),"invalid masks");
const sum=f=>hist.reduce((s,[m,n])=>s+(f(m)?n:0),0);
req(u.roots.length===8&&u.missing===0&&sum(()=>true)===u.nodes,"union mismatch");
const pairs=[];
for(let i=0;i<8;i+=2){
 const a=1<<i,b=2<<i,old=sum(m=>m&a),fresh=sum(m=>m&b),shared=sum(m=>(m&a)&&(m&b));
 req(old===u.per_root[u.roots[i]].nodes&&fresh===u.per_root[u.roots[i+1]].nodes,"root count mismatch");
 pairs.push({old:u.roots[i],fresh:u.roots[i+1],oldCount:old,newCount:fresh,shared,oldOnly:old-shared,newOnly:fresh-shared});
}
for(let i=0;i<8;i++){
 const a=j("a1_graph/audit-"+i+".json");
 req(a.nodes===u.per_root[u.roots[i]].nodes&&a.collectorNodes===a.nodes&&a.missing===0&&a.bodyMissing===0&&a.collectorUnresolved===0&&a.leanAxiomCount===3&&a.collectorAxiomCount===3&&a.nonstandardAxioms.length===0&&!a.sorryAxInBuiltin&&!a.sorryAxInStructuralClosure&&a.unsafeOrPartialNodes.length===0&&a.status==="REFERENCE_CLOSURE_AND_AXIOM_AGREEMENT","bad root "+i);
}
const allOld=sum(m=>m&85),allNew=sum(m=>m&170),shared=sum(m=>(m&85)&&(m&170));
const edges=new Map([...read("a1_transport.log").matchAll(/A1_ROLE\|([^|]+)\|value\|\[([\s\S]*?)\]/g)].map(a=>[a[1],new Set(a[2].split(",").map(v=>v.trim()))]));
req(edges.size===8,"missing direct value roles");
const old=edges.get(u.roots[0]),fresh=edges.get(u.roots[1]);
req(old.has("exists_mul_mem_integralAbove")&&!fresh.has("exists_mul_mem_integralAbove")&&old.has("exists_reps_integralAbove")&&fresh.has("exists_reps_integralAbove")&&fresh.has("kernelRun54_local_double_integral"),"leaf roles changed");
req(edges.get(u.roots[6]).has("Data.exists_indexDvd_fourierOp_pow")&&edges.get(u.roots[7]).has("Data.exists_indexDvd_fourierOp_pow"),"lost level branch");
req(c.all_new_paths_present&&c.all_old_targets_absent_locally&&c.global_dependency_deletion===false,"caller guards");
console.log(JSON.stringify({pairs,allOld,allNew,shared,oldOnly:allOld-shared,newOnly:allNew-shared,completeRootAudits:8,oldDirectApproxAbsent:true,representativeAndFourierDirectRetained:true,globalDependencyDeletion:false,fullRHReplay:false},null,2));
