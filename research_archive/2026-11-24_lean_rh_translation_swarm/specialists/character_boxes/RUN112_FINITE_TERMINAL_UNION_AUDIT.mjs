#!/usr/bin/env node
/*
RUN112 character boxes — 28 Nov 2026. PREPARED native terminal post-audit.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Source RUN104 d79b3c4d35340d17d248bbb3c0955534d2ba1874, RUN110 0189bcb46b7d911be266da4d17491e9cf11e03f6, RUN111 bb210dcfe1fc6ddcc3d185033d263b804cb67ed2,
RUN103 a5729ddf68e323d53a64910ff1f8fb5935eb886d; RUN106 b8740fe064ed9d67ef28bdcdbb2e6223a802b13a.
RUN106 provides a joint 11-root C1/C2/star replay, not the terminal.
Here retain those 11 original/control/replacement roots, append both
three-root endpoint chains and exact Mathlib target. Require the same D,
independent rows, simultaneous fit family, original A/B, signed height
and product formula, finite arithmetic budget, unchanged analytic
window/remainder/Landau/reflection. No additional mathematical assumptions.
Exact proof-only direct edge replacement at each caller and final singleton
conversion. Test both baseline endpoint and finite exact target. Root
value-edge masks must be consistent with reachability, not just histogram;
preserve and report indirect old nonterminal paths. No Main import.
Actual connector JS ran same compareAll and selftest: {"synthetic_positive":2,"synthetic_negative_rejected":58,"native_graph_executed":false}.
These are synthetic controls, not a native graph or axiom audit.
RUN109 state status.json, run92_squared_star_results.json and
six_root_comparison.json all returned 404 this run; no failure/success
inferred. RUN106 peer prepared, no duplicate job or schedule change.
No new rh_scan/prune/reduce/auto/frontier or Lean execution.
Prerequisite: authenticated warm native objects, successful RUN106/RUN109,
RUN111 compiler log with three edge guards and exact Mathlib target,
standard axiom reports and strict constructor-inclusive RUN26 union
audit. This comparator never substitutes for that audit.
RESUME HERE: after RUN106/RUN109 actual receipts, compile RUN111 and
export these exact 18 roots in one native union. Run
 node RUN112_FINITE_TERMINAL_UNION_AUDIT.mjs graph.jsonl.gz union_summary.json root_membership.jsonl
and preserve source objects, raw graph, membership and output. If first
real diagnostic fails, repair it in the warm cache. No new cold build.
HANDOFF integration/Galois/kernel/audit. Human assembly and RH OPEN.
*/
import fs from "node:fs";
import readline from "node:readline";
import {createGunzip} from "node:zlib";
const roots=["exists_isFitFamily","c2_exists_isFitFamily","fit_budget_finite_run92","exists_isFitFamily_finite_late_run92","exists_isFitFamily_finite_fused_run92","Data.integral_forms_long","Data.run90_squared_witness_integral_forms_long","Data.run103_finite_integral_forms_long","run91_original_star_control","run91_squared_star_inequality","run103_finite_squared_star"];
const edges=[[3,4,"exists_mFoldTwist_selmerLengthLe","c2_exists_mFoldTwist_selmerLengthLe"],[6,7,"c2_exists_isFitFamily","exists_isFitFamily_finite_fused_run92"],[9,10,"Data.run90_squared_witness_integral_forms_long","Data.run103_finite_integral_forms_long"]];
const C=["HeightLe.pow","HeightLe.mul","HeightLe.mono","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume","c2_heightLe_nonneg_arch"];
const S=["Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.abs_mainHeight_add_remainder_le","Data.le_of_hasLogBound"];
const must=["exists_isFitFamily_finite_fused_run92","Data.run103_finite_integral_forms_long","fit_budget_finite_run92","RHGaloisRun92.finite_prime_log_tail","c2_exists_mFoldTwist_selmerLengthLe","denominatorLe_rowBudget","HeightLe.pow","HeightLe.mul","HeightLe.mono","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume","c2_heightLe_nonneg_arch","Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.abs_mainHeight_add_remainder_le","Data.le_of_hasLogBound","log_product_formula"];
const controls=[[0,"exists_mFoldTwist_selmerLengthLe"],[1,"c2_exists_mFoldTwist_selmerLengthLe"],[3,"fit_budget_finite_run92"],[4,"fit_budget_finite_run92"],[5,"exists_isFitFamily"],[6,"c2_exists_isFitFamily"],[7,"exists_isFitFamily_finite_fused_run92"],[8,"Data.integral_forms_long"],[9,"Data.run90_squared_witness_integral_forms_long"]];
const baseline=["urt_native_primeError","urt_native_right_half","urt_native_zeta_line"];
const revised=["run111_finite_primeError","run111_finite_right_half","run111_finite_zeta_line"];
const terminal="run111_finite_mathlib_RH";
const unionRoots=["exists_isFitFamily","c2_exists_isFitFamily","fit_budget_finite_run92","exists_isFitFamily_finite_late_run92","exists_isFitFamily_finite_fused_run92","Data.integral_forms_long","Data.run90_squared_witness_integral_forms_long","Data.run103_finite_integral_forms_long","run91_original_star_control","run91_squared_star_inequality","run103_finite_squared_star","urt_native_primeError","urt_native_right_half","urt_native_zeta_line","run111_finite_primeError","run111_finite_right_half","run111_finite_zeta_line","run111_finite_mathlib_RH"];
const te=[[11,14,"run91_squared_star_inequality","run103_finite_squared_star",["exists_data","IsPolar.exists_window_sub_mul_le","Data.remainder_eq"]],[12,15,"urt_native_primeError","run111_finite_primeError",["entireL_ne_zero_of_primeError_le"]],[13,16,"urt_native_right_half","run111_finite_right_half",["urt_native_reflection"]]];
const baselineMust=["Data.run90_squared_witness_integral_forms_long","run91_squared_star_inequality","urt_native_primeError","urt_native_right_half","urt_native_reflection","Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.remainder_eq","exists_data","IsPolar.exists_window_sub_mul_le","entireL_ne_zero_of_primeError_le","Data.volume_iota_eq_prod_liftVolume","c2_exists_isFitFamily","c2_heightLe_nonneg_arch","Data.short_forms","Data.enough_forms","Data.crude_rows","one_determinant","HeightLe.pow","HeightLe.mul","HeightLe.mono","log_product_formula","Data.abs_mainHeight_add_remainder_le","Data.heightPerRow_le","Data.heightLe_liftVolume_ratio"];
const terminalMust=["Data.run103_finite_integral_forms_long","run103_finite_squared_star","run111_finite_primeError","run111_finite_right_half","urt_native_reflection","Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero","Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq","Data.remainder_eq","exists_data","IsPolar.exists_window_sub_mul_le","entireL_ne_zero_of_primeError_le","Data.volume_iota_eq_prod_liftVolume","exists_isFitFamily_finite_fused_run92","c2_heightLe_nonneg_arch","Data.short_forms","Data.enough_forms","Data.crude_rows","one_determinant","HeightLe.pow","HeightLe.mul","HeightLe.mono","log_product_formula","Data.abs_mainHeight_add_remainder_le","Data.heightPerRow_le","Data.heightLe_liftVolume_ratio","fit_budget_finite_run92","RHGaloisRun92.finite_prime_log_tail","c2_exists_mFoldTwist_selmerLengthLe","denominatorLe_rowBudget","Data.le_of_hasLogBound","run111_finite_zeta_line"];
const banned=["New.grh","New.zeta_zeros_on_line","star_inequality","riemannHypothesis","riemannZeta_eq_zero_re","run91_original_star_control","eventually_primeError_le_rpow","New.zeros_on_line","LFunction_ne_zero_of_half_lt_re","LFunction_eq_zero_re","LFunction_eq_zero_re_of_isPrimitive","Main.riemannHypothesis","sorryAx","urt_native_primeError","urt_native_right_half","urt_native_zeta_line"];
const expectedTerminal=17;
const key=n=>JSON.stringify(n.split(".").map(s=>["s",s]));
function compareAll(summary,direct,masks){
 const need=(v,m)=>{if(!v)throw Error(m)};
 const has=(i,n)=>!!((masks.get(key(n))||0)&(1<<i));
 need(JSON.stringify(summary.roots)===JSON.stringify(unionRoots)&&summary.missing===0,"strict 18-root roster");
 need(Object.keys(summary.per_root).length===unionRoots.length&&unionRoots.every(n=>summary.per_root[n]?.exit===0&&summary.per_root[n]?.missing===0),"incomplete native union");
 for(let i=0;i<unionRoots.length;i++){need(has(i,unionRoots[i]),"root missing "+unionRoots[i]);for(const n of ["sorryAx","Main.riemannHypothesis","riemannHypothesis"])need(!has(i,n),"forbidden reachable "+n)}
 // The original RUN104 predicates, lifted to the full root order.
 for(const [i,j,x,y,retained] of [...edges.map(([i,j,x,y])=>[i,j,x,y,i===6?C:i===9?S:[]]),...te]){
   const before=direct.get(key(unionRoots[i])),after=direct.get(key(unionRoots[j]));
   need(before&&after&&before.has(key(x))&&!before.has(key(y))&&after.has(key(y))&&!after.has(key(x))&&!after.has(key(unionRoots[i])),"incorrect substituted edge "+unionRoots[j]);
   const expected=new Set(before);expected.delete(key(x));expected.add(key(y));
   need(expected.size===after.size&&[...expected].every(k=>after.has(k)),"unexpected direct value delta "+unionRoots[j]);
   for(const n of retained)need(before.has(key(n))&&after.has(key(n)),"lost direct supplier "+n);
 }
 for(const [i,n] of controls)need(has(i,n),"lost finite control supplier "+n);
 for(const n of must)need(has(10,n),"lost finite star supplier "+n);
 for(const n of baselineMust)need(has(13,n),"lost baseline endpoint supplier "+n);
 for(const n of terminalMust)need(has(expectedTerminal,n),"lost exact terminal supplier "+n);
 for(const n of banned)need(!has(expectedTerminal,n),"stale terminal supplier "+n);
 const final=direct.get(key(terminal));
 need(final&&final.size===1&&final.has(key(revised[2])),"Mathlib target is not exact single-theorem conversion");
 // Each actual direct value dependency must be reachable from its root and
 // from every other root reaching that root. This binds the watched edges
 // to the original membership evidence, not just a histogram.
 for(const n of unionRoots){const own=masks.get(key(n)),ds=direct.get(key(n));need(ds,"missing root proof value "+n);for(const k of ds)need(((masks.get(k)||0)&own)===own,"inconsistent root/value reachability "+n+" -> "+k)}
 const watch=[...new Set([...unionRoots,...terminalMust,...banned,"Data.integral_forms_long","exists_isFitFamily","c2_exists_isFitFamily","HeightLe.nonneg", "exists_mFoldTwist_selmerLengthLe"])];
 return {all_comparison_guards_ok:true,scope:"native post-audit only; not kernel execution",human_assembly_verified:false,full_RH_replay:false,root_count:unionRoots.length,watch:Object.fromEntries(watch.map(n=>[n,masks.get(key(n))||0])),old_nonterminal_paths:Object.fromEntries(roots.slice(0,10).map(n=>[n,has(expectedTerminal,n)]))};
}
function fixture(){
 const summary={roots:unionRoots,missing:0,per_root:Object.fromEntries(unionRoots.map(n=>[n,{exit:0,missing:0}]))},direct=new Map(unionRoots.map(n=>[key(n),new Set()])),masks=new Map();
 const add=(i,n)=>masks.set(key(n),(masks.get(key(n))||0)|(1<<i));
 unionRoots.forEach((n,i)=>add(i,n));for(const [i,n] of controls)add(i,n);for(const n of must)add(10,n);for(const n of baselineMust)add(13,n);for(const n of terminalMust)add(expectedTerminal,n);
 for(const [i,j,x,y,retained] of [...edges.map(([i,j,x,y])=>[i,j,x,y,i===6?C:i===9?S:[]]),...te]){direct.set(key(unionRoots[i]),new Set([x,...retained].map(key)));direct.set(key(unionRoots[j]),new Set([y,...retained].map(key)))}
 direct.set(key(terminal),new Set([key(revised[2])]));
 let changed=true;while(changed){changed=false;for(const n of unionRoots){const m=masks.get(key(n));for(const k of direct.get(key(n))){const before=masks.get(k)||0,after=before|m;if(before!==after){masks.set(k,after);changed=true}}}}
 return {summary,direct,masks,add};
}
function selftest(){
 let z=fixture();compareAll(z.summary,z.direct,z.masks);z.add(expectedTerminal,roots[5]);compareAll(z.summary,z.direct,z.masks);
 const mutations=[
 z=>z.summary.roots=[...unionRoots].reverse(),z=>z.summary.missing=1,z=>z.summary.per_root[terminal].exit=1,
 z=>z.direct.get(key(revised[0])).add(key(roots[9])),z=>z.direct.get(key(revised[1])).delete(key("entireL_ne_zero_of_primeError_le")),
 z=>z.direct.get(key(terminal)).add(key("extra_cast")),z=>z.direct.delete(key(terminal)),
 z=>z.masks.delete(key(revised[2])),z=>z.masks.set(key("Data.remainder_eq"),(z.masks.get(key("Data.remainder_eq"))||0)&~(1<<14)),
 ...terminalMust.map(n=>z=>z.masks.set(key(n),(z.masks.get(key(n))||0)&~(1<<expectedTerminal))),
 ...banned.map(n=>z=>z.add(expectedTerminal,n))
 ];let rejects=0;for(const f of mutations){z=fixture();f(z);try{compareAll(z.summary,z.direct,z.masks)}catch{rejects++}}
 if(rejects!==mutations.length)throw Error("negative control accepted "+rejects+"/"+mutations.length);
 return {synthetic_positive:2,synthetic_negative_rejected:rejects,native_graph_executed:false};
}
async function* lines(p){let s=fs.createReadStream(p);if(p.endsWith(".gz"))s=s.pipe(createGunzip());for await(const l of readline.createInterface({input:s,crlfDelay:Infinity}))if(l.trim())yield JSON.parse(l)}
if(process.argv.length===3&&process.argv[2]==="--self-test")console.log(JSON.stringify(selftest(),null,2));
else if(process.argv.length===3&&process.argv[2]==="--roots")console.log(JSON.stringify(unionRoots));
else {
 if(process.argv.length!==5)throw Error("usage: node file.mjs graph.jsonl[.gz] union_summary.json root_membership.jsonl");
 const summary=JSON.parse(fs.readFileSync(process.argv[3],"utf8"));
 let header=null,footer=null,direct=new Map(),masks=new Map(),ids=new Set();const wanted=new Set(unionRoots.map(key));
 for await(const row of lines(process.argv[2])){
  if(footer)throw Error("data after footer");
  if(row.record==="header"){if(header||ids.size)throw Error("duplicate/misplaced header");header=row}
  else if(row.record==="footer")footer=row;
  else if(row.record==="node"){if(!header)throw Error("node before header");const k=JSON.stringify(row.id);if(ids.has(k))throw Error("duplicate graph node");ids.add(k);if(wanted.has(k))direct.set(k,new Set(row.value_constants.map(x=>JSON.stringify(x))))}
  else throw Error("missing or unknown graph record");
 }
 if(!header||header.schema!=="compact-kernel-union-v1"||JSON.stringify(header.roots)!==JSON.stringify(unionRoots.map(n=>JSON.parse(key(n))))||!footer||footer.nodes!==ids.size||ids.size!==summary.nodes||footer.missing!==0)throw Error("incompatible native stream");
 for await(const row of lines(process.argv[4])){const k=JSON.stringify(row.id);if(!ids.has(k)||masks.has(k)||!Number.isSafeInteger(row.root_mask)||row.root_mask<=0||row.root_mask>=2**unionRoots.length)throw Error("invalid membership");masks.set(k,row.root_mask)}
 if(masks.size!==ids.size)throw Error("membership identity mismatch");
 const hist={};for(const m of masks.values())hist[m]=(hist[m]||0)+1;
 if(Object.keys(hist).length!==Object.keys(summary.mask_histogram).length||Object.entries(hist).some(([k,v])=>summary.mask_histogram[k]!==v))throw Error("membership histogram mismatch");
 console.log(JSON.stringify(compareAll(summary,direct,masks),null,2));
}
