#!/usr/bin/env node
/* RUN104 28 Nov 2026 — actual RUN103 caller comparison, PREPARED.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7, 4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION, continuity; peer RUN102 C2 receipt and permission repair ba03414f.
C1 repaired status/receipt/log returned 404; run 46149809428 executing editor job, not C1. No new duplicate job.
RUN91 C2 compiler actual exit 0, 24.33s, six standard axiom reports; graph failed permission, receipt 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831.
Source pins RUN103 a5729ddf68e323d53a64910ff1f8fb5935eb886d, RUN91 1bd5f9339e7a588439173ccb8be396f208cfb120, RUN92 850241aa06d82ee40d67b304db42c052e22ad862.
One union of eleven roots compares three proof-only replacements from the same finite fit witness to squared height and star. Exact equality of direct value constants after the three substitutions, with full Lean Name encoding including numeric components. Preserve every old root's transitive membership, even if indirectly retained; no claim of global dependency deletion.
This is a post-audit comparator only, not independent kernel/axiom/constructor verification. Inputs MUST be authenticated outputs from the same native RUN26 audit_union execution, with standard axiom verification and original statement bridges. Do not trust this comparator alone. No Main import.
Actual connector JS execution: 10 source checks true, 2 synthetic positive and 10 synthetic negative controls; earlier fixture failed because test overwrote an existing control mask, repaired by OR. No new Lean, rh_scan/prune/reduce/auto/frontier or native graph execution. No new mathematical closure.
RESUME HERE: after pending C1 and C2 receipts accept, execute RUN103 in authenticated extended workspace, export ROOTS below in exact order, run existing strict RUN26 audit_union then node this_file.mjs union.jsonl union_summary.json root_membership.jsonl. Save all original streams and output. C1/C3 and RH OPEN. HANDOFF integration/kernel/audit.
*/
import fs from "node:fs";
import readline from "node:readline";
import {createGunzip} from "node:zlib";
const roots=["exists_isFitFamily","c2_exists_isFitFamily","fit_budget_finite_run92","exists_isFitFamily_finite_late_run92","exists_isFitFamily_finite_fused_run92","Data.integral_forms_long","Data.run90_squared_witness_integral_forms_long","Data.run103_finite_integral_forms_long","run91_original_star_control","run91_squared_star_inequality","run103_finite_squared_star"],edges=[[3,4,"exists_mFoldTwist_selmerLengthLe","c2_exists_mFoldTwist_selmerLengthLe"],[6,7,"c2_exists_isFitFamily","exists_isFitFamily_finite_fused_run92"],[9,10,"Data.run90_squared_witness_integral_forms_long","Data.run103_finite_integral_forms_long"]],C=["HeightLe.pow","HeightLe.mul","HeightLe.mono","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume","c2_heightLe_nonneg_arch"],S=["Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.abs_mainHeight_add_remainder_le","Data.le_of_hasLogBound"],must=["exists_isFitFamily_finite_fused_run92","Data.run103_finite_integral_forms_long","fit_budget_finite_run92","RHGaloisRun92.finite_prime_log_tail","c2_exists_mFoldTwist_selmerLengthLe","denominatorLe_rowBudget","HeightLe.pow","HeightLe.mul","HeightLe.mono","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume","c2_heightLe_nonneg_arch","Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.abs_mainHeight_add_remainder_le","Data.le_of_hasLogBound","log_product_formula"],controls=[[0,"exists_mFoldTwist_selmerLengthLe"],[1,"c2_exists_mFoldTwist_selmerLengthLe"],[3,"fit_budget_finite_run92"],[4,"fit_budget_finite_run92"],[5,"exists_isFitFamily"],[6,"c2_exists_isFitFamily"],[7,"exists_isFitFamily_finite_fused_run92"],[8,"Data.integral_forms_long"],[9,"Data.run90_squared_witness_integral_forms_long"]];
const key=n=>JSON.stringify(n.split(".").map(s=>["s",s]));
function compare(summary,direct,masks) {
 const need=(ok,msg)=>{if(!ok)throw Error(msg)};
 const has=(i,n)=>!!((masks.get(key(n))||0)&(1<<i));
 need(JSON.stringify(summary.roots)===JSON.stringify(roots)&&summary.missing===0,"strict union roster");
 need(Object.keys(summary.per_root).length===roots.length&&roots.every(n=>summary.per_root[n]?.exit===0&&summary.per_root[n]?.missing===0),"root audit incomplete");
 for(let i=0;i<roots.length;i++){
  need(has(i,roots[i]),"root absent");
  for(const n of ["sorryAx","Main.riemannHypothesis","riemannHypothesis"])need(!has(i,n),"forbidden reachable "+n);
 }
 for(const [i,j,a,b] of edges){
  const x=direct.get(key(roots[i])), y=direct.get(key(roots[j]));
  need(x&&y&&x.has(key(a))&&!x.has(key(b))&&y.has(key(b))&&!y.has(key(a))&&!y.has(key(roots[i])),"wrong direct edge "+roots[j]);
  const expected=new Set(x);expected.delete(key(a));expected.add(key(b));
  need(expected.size===y.size&&[...expected].every(k=>y.has(k)),"unexpected direct dependency delta "+roots[j]);
 }
 for(const [i,j,list] of [[6,7,C],[9,10,S]])for(const n of list)need(direct.get(key(roots[i])).has(key(n))&&direct.get(key(roots[j])).has(key(n)),"lost direct supplier "+n);
 for(const n of must)need(has(10,n),"lost terminal supplier "+n);
 for(const [i,n] of controls)need(has(i,n),"lost control supplier "+roots[i]+" -> "+n);
 const watch=[...new Set([...roots,...must,"HeightLe.nonneg","exists_mFoldTwist_selmerLengthLe","hasSum_coe_mul_geometric_of_norm_lt_one","sum_le_hasSum"])];
 return {all_comparison_guards_ok:true,full_RH_replay:false,human_assembly_verified:false,scope:"post-audit comparison, not kernel verification",masks:Object.fromEntries(watch.map(n=>[n,masks.get(key(n))||0])),old_root_reachability:Object.fromEntries([roots[0],roots[1],roots[5],roots[6],roots[8],roots[9],edges[0][2],"HeightLe.nonneg"].map(n=>[n,has(10,n)]))};
}
function fixture(){
 const summary={roots,missing:0,per_root:Object.fromEntries(roots.map(n=>[n,{exit:0,missing:0}]))},direct=new Map(),masks=new Map();
 const add=(i,n)=>masks.set(key(n),(masks.get(key(n))||0)|(1<<i));
 roots.forEach((n,i)=>add(i,n));for(const [i,n] of controls)add(i,n);for(const n of must)add(10,n);
 for(const [i,j,a,b] of edges){const common=i===6?C:i===9?S:[roots[2],"denominatorLe_rowBudget"];direct.set(key(roots[i]),new Set([...common,a].map(key)));direct.set(key(roots[j]),new Set([...common,b].map(key)))}
 return {summary,direct,masks,add};
}
function selftest(){
 let x=fixture();compare(x.summary,x.direct,x.masks);x.add(10,roots[5]);if(!compare(x.summary,x.direct,x.masks).old_root_reachability[roots[5]])throw Error("indirect old edge not reported");
 const changes=[x=>x.summary.roots=[...roots].reverse(),x=>x.summary.missing=1,x=>x.summary.per_root[roots[4]].exit=1,x=>x.direct.get(key(roots[7])).add(key(roots[1])),x=>x.direct.get(key(roots[10])).delete(key(S[0])),x=>x.masks.delete(key("denominatorLe_rowBudget")),x=>x.add(10,"sorryAx"),x=>x.direct.get(key(roots[4])).add(key("unexpected")),x=>x.add(10,"Main.riemannHypothesis"),x=>x.masks.delete(key(roots[10]))];
 let rejected=0;for(const change of changes){x=fixture();change(x);try{compare(x.summary,x.direct,x.masks)}catch{rejected++}}
 if(rejected!==changes.length)throw Error("negative accepted");return {synthetic_positive:2,synthetic_negative_rejected:rejected,native_graph_executed:false};
}
async function* lines(p){let s=fs.createReadStream(p);if(p.endsWith(".gz"))s=s.pipe(createGunzip());for await(const l of readline.createInterface({input:s,crlfDelay:Infinity}))if(l.trim())yield JSON.parse(l)}
if(process.argv.length===3&&process.argv[2]==="--self-test")console.log(JSON.stringify(selftest(),null,2));
else {
 if(process.argv.length!==5)throw Error("usage: node file.mjs graph.jsonl[.gz] union_summary.json root_membership.jsonl");
 const summary=JSON.parse(fs.readFileSync(process.argv[3],"utf8"));
 let header=null,footer=null,direct=new Map(),masks=new Map(),count=0;const wanted=new Set(roots.map(key));
 for await(const row of lines(process.argv[2])){
  if(footer)throw Error("data after footer");
  if(row.record==="header"){if(header||count)throw Error("duplicate/misplaced header");header=row}
  else if(row.record==="footer")footer=row;
  else if(row.record==="node"){count++;const k=JSON.stringify(row.id);if(wanted.has(k)){if(direct.has(k))throw Error("duplicate root");direct.set(k,new Set(row.value_constants.map(x=>JSON.stringify(x))))}}
  else throw Error("missing or unknown graph record");
 }
 if(!header||header.schema!=="compact-kernel-union-v1"||JSON.stringify(header.roots.map(x=>JSON.stringify(x)))!==JSON.stringify(roots.map(key))||!footer||footer.nodes!==count||count!==summary.nodes||footer.missing!==0)throw Error("incompatible native stream");
 for await(const row of lines(process.argv[4])){const k=JSON.stringify(row.id);if(masks.has(k)||!Number.isSafeInteger(row.root_mask)||row.root_mask<=0||row.root_mask>=2**roots.length)throw Error("invalid membership");masks.set(k,row.root_mask)}
 if(masks.size!==summary.nodes)throw Error("membership size mismatch");
 const hist={};for(const m of masks.values())hist[m]=(hist[m]||0)+1;
 if(Object.keys(hist).length!==Object.keys(summary.mask_histogram).length||Object.entries(hist).some(([k,v])=>summary.mask_histogram[k]!==v))throw Error("membership histogram mismatch");
 console.log(JSON.stringify(compare(summary,direct,masks),null,2));
}
