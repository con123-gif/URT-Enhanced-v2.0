#!/usr/bin/env node
/*
RUN110 character boxes — 28 November 2026. SOURCE-MATCHED / PREPARED.
Independent post-audit for existing RUN109; no duplicate queue or schedule change.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and recent lane/peer commits inspected.
RUN109 source 86adeb690aaa88941e8d4114513b01a510d31647, endpoint 1e2430169b5806ae30cc0758d1575b6e7ee1a730,
RUN91 1bd5f9339e7a588439173ccb8be396f208cfb120.
Native New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65;
Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997;
Statements.lean 1cd1bce93344065936b2b392b23306254e0785ef;
LongForms 9eff36cf003ac398fbd24361e80e95a03d0b0e05;
ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a;
OneDeterminant 329f004f845b9e2becc896419c8594e82dfef0a6;
LiftVolumeHeight 87938141d4103b485fd5a7125721798f65f973f1.
Read actual declarations and caller bodies. No new assumptions.

Finding: RUN109 checks 13 terminal supplier names and forbids six names.
It does not explicitly forbid original eventually_primeError_le_rpow or all
remaining native terminal aliases, nor require several retained product-formula,
crude completion and A/B primitive suppliers. A synthetic mask can remove a
required edge or insert a stale terminal and still satisfy every old guard.
This is an acceptance-test coverage defect, NOT a demonstrated invalid
mathematical proof or actual native graph omission. Retain the original
guards, add the names below; report older C paths without banning them
indirectly. Same D, y, n, index, conjugate volume bound, fit family, nonzero
volume ratio and signed height budgets; no supplier premises weakened here.

The endpoint uses RiemannZetaZerosOnLine, whereas the original top-level
theorem states Mathlib RiemannHypothesis. Original Main uses definitional
conversion, so emit the exact typed bridge for the same authenticated
cache without importing original Main or copying its proof root.
No full human reconstruction claim.

Actual checks: source guard rosters extracted; connector JS executed the same
guards and selfTest below: {"synthetic_controls":19,"old_guards_missed":19,"new_guards_rejected":19,"native_graph_executed":false}.
Initial test included one already watched name (Data.heightLe_volume_ratio_sq);
corrected the extra roster before the successful 19-control run.
No new native Lean/graph/axiom or rh_scan/prune/reduce/auto/frontier execution.
Actual RUN102 receipt blob 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831:
normal kernel accepted RUN91, graph failed on permission. RUN109 receipt
directory returned 404; shared run 46155395176 was on C1 finset diagnostic
repair, not RUN109. No inference of new RUN109 failure/pass.

Usage in retained workspace:
  node RUN110_ENDPOINT_TERMINAL_AUDIT.mjs --self-test
  node RUN110_ENDPOINT_TERMINAL_AUDIT.mjs --emit-lean > Run110MathlibTarget.lean
  node RUN110_ENDPOINT_TERMINAL_AUDIT.mjs /path/to/run92
Compile emitted Lean in same verified LEAN_PATH with ordinary kernel checking;
retain actual compiler log and axioms. Audit its own root in native exporter.
The post-audit reads original RUN109 membership, not condensed masks.
RESUME HERE: apply this independent post-audit to the full RUN109 membership
stream and compile the typed bridge once the existing job actually succeeds;
preserve all receipts and report first real diagnostic. No duplicate cold
build. RH reconstruction OPEN. HANDOFF integration/kernel/audit.
*/
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
const roots=[
  "Data.run90_squared_witness_integral_forms_long",
  "run91_original_star_control",
  "run91_squared_star_inequality",
  "urt_native_primeError",
  "urt_native_right_half",
  "urt_native_zeta_line"
];
const oldRequired=[
  "Data.run90_squared_witness_integral_forms_long",
  "run91_squared_star_inequality",
  "urt_native_primeError",
  "urt_native_right_half",
  "urt_native_reflection",
  "Data.exists_family_covolumeSq_le",
  "Data.finrank_rows_ne_zero",
  "Data.heightLe_volume_rows",
  "Data.heightLe_volume_ratio_sq",
  "Data.remainder_eq",
  "exists_data",
  "IsPolar.exists_window_sub_mul_le",
  "entireL_ne_zero_of_primeError_le"
];
const oldBanned=[
  "New.grh",
  "New.zeta_zeros_on_line",
  "star_inequality",
  "riemannHypothesis",
  "riemannZeta_eq_zero_re",
  "run91_original_star_control"
];
const extraRequired=[
  "Data.volume_iota_eq_prod_liftVolume",
  "c2_exists_isFitFamily",
  "c2_heightLe_nonneg_arch",
  "Data.short_forms",
  "Data.enough_forms",
  "Data.crude_rows",
  "one_determinant",
  "HeightLe.pow",
  "HeightLe.mul",
  "HeightLe.mono",
  "log_product_formula",
  "Data.abs_mainHeight_add_remainder_le",
  "Data.heightPerRow_le",
  "Data.heightLe_liftVolume_ratio"
];
const extraBanned=[
  "eventually_primeError_le_rpow",
  "New.zeros_on_line",
  "LFunction_ne_zero_of_half_lt_re",
  "LFunction_eq_zero_re",
  "LFunction_eq_zero_re_of_isPrimitive"
];
const required=[...oldRequired,...extraRequired],banned=[...oldBanned,...extraBanned];
function guards(masks,required,banned,roots) {
 const bit=1<<(roots.length-1), has=(n,b)=>Boolean((masks.get(n)||0)&b), failures=[];
 for(const n of required)if(!has(n,bit))failures.push("missing terminal supplier: "+n);
 for(const n of banned)if(has(n,bit))failures.push("forbidden terminal supplier: "+n);
 for(let i=0;i<roots.length;i++)if(!has(roots[i],1<<i))failures.push("missing root: "+roots[i]);
 return failures;
}
function selfTest(roots,oldRequired,oldBanned,extraRequired,extraBanned) {
 const required=[...oldRequired,...extraRequired],banned=[...oldBanned,...extraBanned],bit=1<<(roots.length-1);
 const valid=new Map(roots.map((n,i)=>[n,1<<i]));
 for(const n of required)valid.set(n,(valid.get(n)||0)|bit);
 if(guards(valid,required,banned,roots).length)throw Error("valid fixture rejected");
 let oldMiss=0,newReject=0;
 for(const [n,insert] of [...extraRequired.map(n=>[n,false]),...extraBanned.map(n=>[n,true])]){
  const m=new Map(valid);m.set(n,insert?(m.get(n)||0)|bit:(m.get(n)||0)&~bit);
  if(!guards(m,oldRequired,oldBanned,roots).length)oldMiss++;
  if(guards(m,required,banned,roots).length)newReject++;
 }
 const count=extraRequired.length+extraBanned.length;
 if(oldMiss!==count||newReject!==count)throw Error("negative control mismatch");
 return {synthetic_controls:count,old_guards_missed:oldMiss,new_guards_rejected:newReject,native_graph_executed:false};
}
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
function need(ok,message){if(!ok)throw Error(message);}
async function audit(dir){
 const prior=read(path.join(dir,"run92_squared_star_results.json"));
 const summary=read(path.join(dir,"union_summary.json"));
 const comparison=read(path.join(dir,"six_root_comparison.json"));
 need(prior.all_requested_checks_ok===true && prior.joined_candidate_kernel_and_graph_checked===true && prior.new_Lean_execution===true,"RUN109 not accepted by original driver");
 need(prior.full_RH_replay===false && prior.human_assembly_verified===false,"unexpected scope");
 need(JSON.stringify(prior.input_manifest.roots)===JSON.stringify(roots),"different root order");
 need(summary.missing===0 && Object.keys(summary.per_root).length===roots.length && Object.values(summary.per_root).every(x=>x.exit===0),"incomplete graph summary");
 need(Object.values(comparison.checks).length>0 && Object.values(comparison.checks).every(x=>x===true),"original guards failed");
 const watch=new Set([...roots,...required,...banned,"Data.integral_forms_long","exists_isFitFamily","HeightLe.nonneg"]);
 const masks=new Map();let rows=0;
 const hist={};
 for await(const line of readline.createInterface({input:fs.createReadStream(path.join(dir,"root_membership.jsonl")),crlfDelay:Infinity})){
   const row=JSON.parse(line);rows++;
   need(Number.isInteger(row.root_mask)&&row.root_mask>0&&row.root_mask<(1<<roots.length),"invalid root mask");
   hist[row.root_mask]=(hist[row.root_mask]||0)+1;
   if(row.id.every(x=>x[0]==="s")){
     const name=row.id.map(x=>String(x[1])).join(".");
     if(watch.has(name)){need(!masks.has(name),"duplicate watched name "+name);masks.set(name,row.root_mask);}
   }
 }
 need(Object.keys(hist).length===Object.keys(summary.mask_histogram).length && Object.entries(hist).every(([m,v])=>summary.mask_histogram[m]===v),"membership histogram mismatch");
 const failures=guards(masks,required,banned,roots);
 console.log(JSON.stringify({rows,failures,accepted:failures.length===0,watched:Object.fromEntries(masks),human_assembly_verified:false,full_RH_replay:false},null,2));
 if(failures.length)process.exitCode=1;
}
const args=process.argv.slice(2);
if(args[0]==="--self-test"){console.log(JSON.stringify(selfTest(roots,oldRequired,oldBanned,extraRequired,extraBanned)));}
else if(args[0]==="--emit-lean"){process.stdout.write("import URTNativeEndpointFallback\nimport Lean\nset_option debug.skipKernelTC false\nset_option Elab.async false\ntheorem run110_mathlib_RH : RiemannHypothesis := urt_native_zeta_line\nopen Lean in\nrun_cmd do\n  let info ← getConstInfo ``run110_mathlib_RH\n  let some v := info.value? (allowOpaque := true) | throwError \"RUN110 missing proof\"\n  unless v.getUsedConstants.contains ``urt_native_zeta_line do\n    throwError \"RUN110 wrong immediate supplier\"\n  unless (← collectAxioms ``run110_mathlib_RH).all (fun a =>\n      #[``propext, ``Classical.choice, ``Quot.sound].contains a) do\n    throwError \"RUN110 nonstandard axiom\"\n  logInfo \"RUN110_MATHLIB_TARGET_OK\"\n#print axioms run110_mathlib_RH\n");}
else if(args.length===1){await audit(args[0]);}
else{throw Error("use --self-test, --emit-lean, or run92 directory");}
