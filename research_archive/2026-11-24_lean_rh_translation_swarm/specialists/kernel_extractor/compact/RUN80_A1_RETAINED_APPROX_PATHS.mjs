#!/usr/bin/env node
/*
RUN80 — retained adelic approximation bypasses in actual A1 chain.
28 November 2026. Source-matched, NOT native verified. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Compact 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7 /
4cf51182430d4eb527a76c329ef1269d7fe6dc34 / 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read protocol, expansion, handoff, AGENTS and latest live peer evidence.

The actual old leaf invokes exists_mul_mem_integralAbove p directly for
a single marked place. RUN79 replaces ONLY that occurrence with rational
local matrix approximation. But both original and replacement leaf call
exists_reps_integralAbove (K := D.columnLevel 0) p, whose unchanged proof
uses exists_mul_mem_integralAbove p c.out 1. This is a distinct need:
simultaneous integrality at every finite place above p for class reps.
Thus local matrix density does NOT establish deletion of the old adelic
supplier, even at the new marked leaf. Separately the final transported
Data.exists_indexDvd_Bmu_divisible retains the level-prime branch
Data.exists_indexDvd_fourierOp_pow, which calls the same old supplier
with its nontrivial d. Replacing the marked-prime path alone cannot
delete that branch. No new hypotheses or stronger bounds claimed.

Exact premises: original CM field, finite index type, prime p, global
unitary rational-point weak approximation over all finite places above
p, and class-level quotient in the representative theorem. For reps
d=1, the two integral conditions coincide: a single open Kf preimage
suffices by density (g^-1 is its witness). This removes a redundant
conjugate condition in that supplier, not global weak approximation.
The level-prime Fourier operator index retains its nontrivial d and
both integrality conditions. Do not replace it with the marked-place
lemma or weaken the all-place condition. No global cut inferred.

Source pins (all five matched; 12 unique exact anchors):
grh-compact/src/Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33
grh-compact/src/New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48
grh-compact/src/New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547
grh-compact/src/New/Seesaw/LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45
research_archive/2026-11-24_lean_rh_translation_swarm/specialists/kernel_extractor/compact/RUN79_A1_EXACT_TYPE_VALUATION.lean 016db93d3c7a35af3e0006321150fe89a8748649
RUN58 graph checks only the four old/new root names and the private
replacement helper; absence of those old roots does not imply absence
of their former suppliers. This independent postprocessor consumes the
existing audited union, masks and direct value-edge rows; no new Lean
compilation or queue. Original graphs are never modified. A mask bit
means reachability from that root, not direct dependence. Test the two
specific bypasses separately. Actual connector tests: 3 synthetic graph
controls, 4 malformed-summary controls rejected. No native test.
RUN79 state status, log and receipts returned 404 on inspection; RUN109
endpoint receipts also 404. This is not a terminal failure. Do not submit
duplicate jobs. No native rh_scan/prune/reduce/auto/frontier run here.
RESUME HERE: after RUN79 actual receipt, if its eight-root graph is
accepted, execute:
  node RUN80_A1_RETAINED_APPROX_PATHS.mjs /path/to/outputs/a1/a1_graph
Save stdout separately with the original graph/receipt; if leaf fails
first repair its actual diagnostic. Keep old supplier if any new-root
mask bit is set. HANDOFF integration/theta/acceleration/audit.
A1/star/RH OPEN.
*/
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
const roots=["Columns.hasType_markOperator","Columns.hasType_markOperator_run55","Data.IsMarked.hasType_markOperator","Data.IsMarked.hasType_markOperator_run57","Data.IsMarked.hasType_prod_markOperator_pow","Data.IsMarked.hasType_prod_markOperator_pow_run57","Data.exists_indexDvd_Bmu_divisible","Data.exists_indexDvd_Bmu_divisible_run57"];
const old="exists_mul_mem_integralAbove",rep="exists_reps_integralAbove",fourier="Data.exists_indexDvd_fourierOp_pow";
const expected=[["Columns.hasType_markOperator","exists_mul_mem_integralAbove"],["Columns.hasType_markOperator","exists_reps_integralAbove"],["Columns.hasType_markOperator_run55","exists_reps_integralAbove"],["exists_reps_integralAbove","exists_mul_mem_integralAbove"],["Data.exists_indexDvd_Bmu_divisible","Data.exists_indexDvd_fourierOp_pow"],["Data.exists_indexDvd_Bmu_divisible_run57","Data.exists_indexDvd_fourierOp_pow"],["Data.exists_indexDvd_fourierOp_pow","exists_mul_mem_integralAbove"]];
function req(x,m){if(!x)throw Error(m)}
function key(id){req(Array.isArray(id)&&id.length>0&&id.every(x=>Array.isArray(x)&&x.length===2&&(x[0]==="s"&&typeof x[1]==="string"||x[0]==="n"&&Number.isSafeInteger(x[1]))),"bad name");return JSON.stringify(id)}
function nm(n){return key(n.split(".").map(s=>["s",s]))}
function audit(summary, masks, values){
 req(JSON.stringify(summary.roots)===JSON.stringify(roots)&&summary.missing===0&&Number.isSafeInteger(summary.nodes)&&summary.nodes>=roots.length,"bad union summary");
 req(roots.every(n=>summary.per_root[n]?.exit===0&&summary.per_root[n]?.missing===0),"root audit not accepted");
 req(masks.size===summary.nodes,"incomplete membership roster");
 for(let i=0;i<roots.length;i++)req((masks.get(nm(roots[i]))&(1<<i))!==0,"root own mask missing");
 const edges=expected.map(([a,b])=>({caller:a,supplier:b,present:values.get(nm(a))?.has(nm(b))===true}));
 const retained=masks.get(nm(old))??0;
 const reps=masks.get(nm(rep))??0;
 const level=masks.get(nm(fourier))??0;
 const removedDirect=values.has(nm(roots[1]))&&!values.get(nm(roots[1])).has(nm(old));
 return {scope:"A1 eight-root local dependency only",sourcePaths:edges,sourcePathsConfirmed:edges.every(e=>e.present),oldSupplierMask:retained,oldSupplierRoots:roots.filter((_,i)=>retained&(1<<i)),representativeMask:reps,levelPrimeMask:level,oldDirectLeafEdgeAbsent:removedDirect,oldSupplierAbsentFromNewLeaf:(retained&2)===0,oldSupplierAbsentFromAllNewRoots:(retained&170)===0,globalDependencyDeletion:false,fullRHReplay:false};
}
function controls(){
 const ns=[...roots,old,rep,fourier],m=new Map(ns.map(n=>[nm(n),255])),v=new Map(ns.map(n=>[nm(n),new Set()]));
 const sum={roots,missing:0,nodes:m.size,per_root:Object.fromEntries(roots.map(n=>[n,{exit:0,missing:0}]))};
 for(const [a,b] of expected)v.get(nm(a)).add(nm(b));
 let a=audit(sum,m,v);req(a.sourcePathsConfirmed&&a.oldDirectLeafEdgeAbsent&&!a.oldSupplierAbsentFromNewLeaf&&!a.oldSupplierAbsentFromAllNewRoots,"retained route control");
 v.get(nm(roots[1])).add(nm(old));req(!audit(sum,m,v).oldDirectLeafEdgeAbsent,"direct edge control");v.get(nm(roots[1])).delete(nm(old));
 v.get(nm(rep)).delete(nm(old));req(!audit(sum,m,v).sourcePathsConfirmed,"missing bypass control");v.get(nm(rep)).add(nm(old));
 const bad=[{...sum,missing:1},{...sum,nodes:sum.nodes+1},{...sum,roots:roots.slice().reverse()},{...sum,per_root:{...sum.per_root,[roots[0]]:{exit:1,missing:0}}}];let rejects=0;
 for(const b of bad){try{audit(b,m,v)}catch{rejects++}}req(rejects===bad.length,"negative summary controls");
 return {syntheticGraphControls:3,negativeSummaryControlsRejected:rejects,nativeVerified:false};
}
async function main(){
 const dir=process.argv[2];
 if(dir==="--self-test"){console.log(JSON.stringify(controls()));return}
 req(dir&&process.argv.length===3,"usage: node RUN80_A1_RETAINED_APPROX_PATHS.mjs graph-dir");
 const read=n=>JSON.parse(fs.readFileSync(path.join(dir,n),"utf8"));
 const state=read("a1_graph_result.json");
 req(state.graph_audited===true&&state.new_paths_present===true,"original graph not accepted");
 const summary=read("union_summary.json");
 const masks=new Map(),values=new Map();
 const stream=n=>readline.createInterface({input:fs.createReadStream(path.join(dir,n)),crlfDelay:Infinity});
 for await(const line of stream("root_membership.jsonl")){
  const row=JSON.parse(line),id=key(row.id);
  req(!masks.has(id)&&Number.isSafeInteger(row.root_mask)&&row.root_mask>0&&row.root_mask<256,"invalid mask row");
  masks.set(id,row.root_mask);
 }
 const watched=new Set([...roots,old,rep,fourier].map(nm));
 let header=false,footer=false,nodes=0;
 for await(const line of stream("a1_union.jsonl")){
  const row=JSON.parse(line);req(!footer,"data after footer");
  if(row.record==="header"){req(!header&&nodes===0&&row.schema==="compact-kernel-union-v1"&&JSON.stringify(row.roots.map(key))===JSON.stringify(roots.map(nm)),"bad header");header=true;continue}
  req(header,"missing header");
  if(row.record==="footer"){req(row.missing===0&&row.nodes===nodes,"bad footer");footer=true;continue}
  req(row.record==="node","missing/invalid graph record");nodes++;
  const id=key(row.id);
  req(masks.has(id),"graph node absent from membership");
  if(watched.has(id)){req(!values.has(id),"duplicate watched node");values.set(id,new Set(row.value_constants.map(key)))}
 }
 req(header&&footer&&nodes===summary.nodes,"incomplete union stream");
 const result=audit(summary,masks,values);
 console.log(JSON.stringify({...result,graphReceiptAccepted:true,independentNativeExecution:false},null,2));
 req(result.sourcePathsConfirmed,"source-predicted paths require inspection");
}
main().catch(e=>{console.error(e);process.exitCode=1});
