/*
RH AUDIT RUN114 — independently checked terminal receipt, 28 Nov 2026.
Credit Levent Alpöge, Luke Sernau, Claude and collaborators.
Read mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484,
SWARM, AGENTS, HANDOFF, relevant research-state/protocol, prior b115cf39
and peer RUN113 e6f4d2d9 / 2671a132. Previous endpoint receipt lookup 404
is superseded by the actual published successful job:
https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46167991747
Job source f61768e67e7bc19f2933eb41b292acc62b1e90cd; immutable state below.

RESULT: the alternate native proof has a genuinely unconditional terminal
RiemannZetaZerosOnLine theorem, no new unproved A/B/C hypotheses, since
original proved upstream suppliers are consumed. This is NOT an independent
reconstruction of those suppliers. It is a checked reassembly of the
original proof with the squared C/star replacement, not use of original
Main/GRH/RH/star as a black box.

Decisive chain:
  D.m * D.remainder <= D.logB^2 * D.budget
  -> eventual primeError <= x^(8 eps - 1/2)
  -> DirichletLNonvanishingRightOfHalf
  -> RiemannZetaZerosOnLine.
The star's source body differs only in name and actual C supplier;
the analytic source bodies preserve all premises, including all moduli,
data selection, polar-window guard, twist avoidance and Landau. No new
proof of these primitives or ten-page human assembly is claimed.

Compiler exits: squared star 0 (32.51s), endpoint 0 (14.26s), graph 0
(412.56s), 13 authenticated module objects, no missing original modules.
Terminal graph: 207825 nodes, 8747620 edges, no missing/body-missing/
unresolved, sorryAx, nonstandard axiom, unsafe or partial nodes reported.
Six-root union: 207835 nodes, 8753140 edges. Terminal bit=32. Revised
star mask=60, new C=61, original A/B=62, original reciprocal heights=63,
remainder/data/window=56, Landau=48, reflection=32. Original star
control=2, not reachable from terminal root. All forbidden old endpoints
and original star mask=0. No claim of global removal of original C,
label-rigidity or other remaining deep suppliers.

Executed independent connector JS audit of actual pinned sources and
receipts: 5 full source-body comparisons, 6 reconstructed root sizes,
6 closure receipts, 20 masks, 25 named guards, 16 reported axiom sets.
Nine negative controls rejected: stale GRH root; dropped data supplier;
changed histogram count; sorryAx; added nonstandard axiom; altered
prime-error exponent; added false root premise; substituted control star;
false human-assembly flag. All positive assertions succeeded. The script
below reproduces these exact categories of checks using local Git clones.
The raw 586950134-byte graph was not downloaded/retraversed by this lane;
published compressed graph receipt and independent verifier reports were
inspected. Receipt consistency is distinct from a fresh graph export.
Neither lean nor lake was available locally. No new rh_scan/prune/reduce/
auto/frontier or kernel execution in this audit. No duplicate job or
changes to schedules/workflows. Prior prepared B4 trace audit survives.

The original Statements and pinned Mathlib target definitions agree:
all complex zeta zeros other than negative even integers and s=1 have
real part 1/2. The natural number coercion into C is implicit in Mathlib.
Original Main uses the two statements interchangeably. A one-line direct
Mathlib bridge is PREPARED, not replayed here:
    import URTNativeEndpointFallback
    set_option debug.skipKernelTC false
    theorem urt_audit_mathlib_RH : RiemannHypothesis := urt_native_zeta_line
    #print axioms urt_audit_mathlib_RH
The existing terminal kernel receipt proves the equivalent upstream
statement regardless of this additional bridge.

Scope flags full_RH_replay=false (not a replay of original Main),
human_assembly_verified=false. Keep all human A1-C3 obligations open.
The original all-moduli endpoint retained for safe native reassembly is
not yet the human RH-only shortest proof.

RESUME HERE: in existing authenticated endpoint workspace kernel check
the explicit Mathlib bridge above with direct terminal dependency and
axiom guard; hand this accepted receipt to editor/integration. Do not
duplicate the completed RUN109 or reopen it without specific discrepancy.
AGREE: published alternate terminal formal proof receipt.
PARTIAL: independent human reconstruction, required audits and user closure.
No assertion of independently solving RH without upstream proof.

Reproduce with pinned objects present in local Git clones:
node THIS_FILE /path/to/URT-Enhanced-v2.0 /path/to/grh-lean /path/to/mathlib4
*/
"use strict";
const state="8cf590a71ded71a5ebd00fbdea29d6fa45c39427";
const pin="72fead102f663d5c7a407964a13dc0cf9d977207";
const mpin="56a005855ea17e0b0958f73ec801ae140b0a1679";
const base="compute/rh-compact-urt-native-endpoint-join-20261128/",out=base+"outputs/run92/";
const manifest={
 status:[0,state,base+"status.json","b79fa2f7645c9a43ba4568bea712d13dbb1a847c"],
 result:[0,state,out+"run92_squared_star_results.json","a8b088f03046dd180861e4427697af3b38b1697a"],
 comparison:[0,state,out+"six_root_comparison.json","5bd15b64a5b166d36a60433f6058b9c767e68722"],
 union:[0,state,out+"union_summary.json","44c3fda9444baa10cfbecc736c7e6556aacad275"],
 roots:[0,state,out+"root_audits.json","651c4746f807fbe3b65028fbe978a68600fe0305"],
 archive:[0,state,out+"graph_archive_receipt.json","246168366a170254972e2303a5099dc513e05221"],
 endpoint:[0,state,out+"URTNativeEndpointFallback/URTNativeEndpointFallback.lean","1e2430169b5806ae30cc0758d1575b6e7ee1a730"],
 star:[0,state,out+"C2SquaredStarMinimal/C2SquaredStarMinimal.lean","1bd5f9339e7a588439173ccb8be396f208cfb120"],
 elog:[0,state,out+"URTNativeEndpointFallback.log","1764b75d430453bf8586b42dfe05be877b9652cf"],
 slog:[0,state,out+"C2SquaredStarMinimal.log","42dd3c04e86aefe259140ec74c7113c48bec33ab"],
 main:[1,pin,"grh-compact/src/New/Main.lean","198ed5bf26aa294898931e0649bc2b88f1389f65"],
 statements:[1,pin,"grh-compact/src/Statements.lean","1cd1bce93344065936b2b392b23306254e0785ef"],
 originalRoot:[1,pin,"grh-compact/src/Main.lean","a5d8389131c985a0b54ce5b0e778ee5c8126a997"],
 mathlib:[2,mpin,"Mathlib/NumberTheory/LSeries/RiemannZeta.lean","e95eeb3463f021e719c6318dc346dca28d9522b9"]
};
["f46071bf77402fdffd4b4d0c233f161d7c374177","68e4e323cc018ff1a4f38444b71d433e02392864","b2e4b362cfc7fbf84284db6d21f1b9f83e8ab647","9149f783c322daa0836c33091ece443598766549","af746194438b7a9bda2b9be673327059c569053c","d37774def985d483a16867f2a034044b61da829c"].forEach((b,i)=>manifest["audit"+i]=[0,state,out+"audit-"+i+".json",b]);
function audit(d){
 const req=(x,s)=>{if(!x)throw Error(s)};
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const ax=["Classical.choice","Quot.sound","propext"];
 const axok=a=>Array.isArray(a)&&eq([...a].sort(),ax);
 const segment=(s,a,b)=>{let i=s.indexOf(a);req(i>=0,"missing start "+a);let j=b===null?s.length:s.indexOf(b,i+a.length);req(j>i,"missing end "+b);return s.slice(i,j).trim()};
 const {status,result,comparison,union,roots,archive}=d;
 req(status.status==="pass"&&status.returncode===0&&status.run_url.endsWith("/46167991747"),"wrong run status");
 req(result.all_requested_checks_ok&&result.new_Lean_execution&&result.joined_candidate_kernel_and_graph_checked&&!result.full_RH_replay&&!result.human_assembly_verified,"scope flags");
 req(result.input_manifest.pin===pin&&result.input_manifest.mathlib===mpin&&result.artifact_module_objects_authenticated===13&&result.missing_original_modules.length===0,"pin/cache");
 const names=["Data.run90_squared_witness_integral_forms_long","run91_original_star_control","run91_squared_star_inequality","urt_native_primeError","urt_native_right_half","urt_native_zeta_line"];
 req(eq(union.roots,names)&&eq(result.graph_receipt.roots,names),"root order");
 req(union.nodes===207835&&union.edges===8753140&&union.missing===0&&result.graph_receipt.nodes===union.nodes&&result.graph_receipt.edges===union.edges&&result.graph_receipt.missing===0,"union counts");
 let hist=Object.entries(union.mask_histogram).map(([k,v])=>[Number(k),v]);req(hist.every(([k,v])=>k>0&&k<64&&Number.isSafeInteger(v)&&v>0),"hist domain");
 req(hist.reduce((a,[k,v])=>a+v,0)===union.nodes,"hist union sum");
 let total=0;for(let i=0;i<6;i++){let name=names[i],n=hist.reduce((a,[k,v])=>a+((k&(1<<i))?v:0),0),r=roots[name],a=d["audit"+i];total+=n;
 req(n===r.nodes&&r.exit===0&&r.missing===0&&eq(r,union.per_root[name])&&eq(r,result.graph_receipt.per_root[name]),"root histogram "+name);
 req(a.status==="REFERENCE_CLOSURE_AND_AXIOM_AGREEMENT"&&a.nodes===n&&a.collectorNodes===n&&a.missing===0&&a.bodyMissing===0&&a.collectorUnresolved===0&&a.leanAxiomCount===3&&a.collectorAxiomCount===3&&["absent","unexpected","structuralOnlyAxioms","nonstandardAxioms","unsafeOrPartialNodes"].every(k=>Array.isArray(a[k])&&a[k].length===0)&&a.sorryAxInBuiltin===false&&a.sorryAxInStructuralClosure===false,"independent closure "+name);
 }
 req(total===union.naive_repeated_nodes&&total===1240930,"repeated counts");
 const masks={"run91_squared_star_inequality":60,"Data.remainder_eq":56,"Data.finrank_rows_ne_zero":63,"exists_data":56,"New.zeta_zeros_on_line":0,"Data.exists_family_covolumeSq_le":62,"urt_native_primeError":56,"urt_native_reflection":32,"Data.run90_squared_witness_integral_forms_long":61,"New.grh":0,"riemannHypothesis":0,"entireL_ne_zero_of_primeError_le":48,"Data.heightLe_volume_rows":63,"Data.heightLe_volume_ratio_sq":63,"star_inequality":0,"run91_original_star_control":2,"urt_native_zeta_line":32,"riemannZeta_eq_zero_re":0,"IsPolar.exists_window_sub_mul_le":56,"urt_native_right_half":48};
 req(Object.keys(comparison.masks).length===Object.keys(masks).length&&Object.entries(masks).every(([k,v])=>comparison.masks[k]===v),"terminal masks");
 req(Object.keys(comparison.checks).length===25&&Object.values(comparison.checks).every(v=>v===true)&&!comparison.human_assembly_verified,"comparison guards");
 for(const [key,count] of [["C2SquaredStarMinimal",6],["URTNativeEndpointFallback",4],["graph_export",6]]){const s=result.steps[key];req(s.returncode===0&&s.axiom_audit_ok===true&&Object.keys(s.axioms).length===count&&Object.values(s.axioms).every(axok),"compiler/graph axioms "+key)}
 req(result.steps.C2SquaredStarMinimal.guard_observed&&result.steps.URTNativeEndpointFallback.guard_observed&&result.steps.graph_export.native_graph_execution,"native guards");
 for(const [key,log] of [["C2SquaredStarMinimal",d.slog],["URTNativeEndpointFallback",d.elog]]){req(Object.keys(result.steps[key].axioms).every(n=>log.includes("'"+n+"' depends on axioms: [propext, Classical.choice, Quot.sound]")),"log axiom match "+key)}
 req(d.elog.includes("URT_NATIVE_ENDPOINT_GUARDS_OK")&&d.slog.includes("RUN91_SQUARED_STAR: exact C and star statements"),"actual log markers");
 req(archive.decompressed_sha256_verified===true&&archive.raw_bytes===586950134&&archive.archive_bytes===48289720&&!archive.full_RH_replay,"archive receipt");
 let oldstar=segment(d.main,"lemma star_inequality","\n/-- One-sided bound:");
 let ctrl=segment(d.star,"lemma run91_original_star_control","\nlemma run91_squared_star_inequality");
 let newstar=segment(d.star,"lemma run91_squared_star_inequality","\nopen Lean in");
 req(oldstar.replace("star_inequality","run91_original_star_control")===ctrl,"control star source");
 req(oldstar.replace("star_inequality","run91_squared_star_inequality").replace("(integral_forms_long i","(Data.run90_squared_witness_integral_forms_long i")===newstar,"new star source");
 let op=segment(d.main,"lemma eventually_primeError_le_rpow","\n/-- The generalised");
 let np=segment(d.endpoint,"lemma urt_native_primeError","\nlemma urt_native_right_half");
 req(op.replaceAll("eventually_primeError_le_rpow","urt_native_primeError").replaceAll("star_inequality","run91_squared_star_inequality")===np,"prime-error source");
 let oh=segment(d.main,"lemma New.grh","\n/-- Assume h: no Dirichlet L-function");
 let nh=segment(d.endpoint,"lemma urt_native_right_half","\nlemma urt_native_reflection");
 req(oh.replaceAll("New.grh","urt_native_right_half").replaceAll("eventually_primeError_le_rpow","urt_native_primeError")===nh,"right-half source");
 let or=segment(d.main,"lemma New.zeta_zeros_on_line",null);
 let nr=segment(d.endpoint,"lemma urt_native_reflection","\ntheorem urt_native_zeta_line");
 req(or.replaceAll("New.zeta_zeros_on_line","urt_native_reflection")===nr,"reflection source");
 req(segment(d.endpoint,"theorem urt_native_zeta_line","\nopen Lean in")==="theorem urt_native_zeta_line : RiemannZetaZerosOnLine :=\n  urt_native_reflection urt_native_right_half","unconditional terminal");
 req(segment(d.statements,"def RiemannZetaZerosOnLine","\ndef DirichletLNonvanishingRightOfHalf")==="def RiemannZetaZerosOnLine : Prop :=\n  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2","upstream target");
 req(segment(d.mathlib,"def RiemannHypothesis","\n/-!")==="def RiemannHypothesis : Prop :=\n  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2","Mathlib target");
 req(d.originalRoot.includes("theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh")&&d.originalRoot.includes("theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis"),"original definitional bridges");
 req(!/^\s*import (New\.Main|Main)(\s|$)/m.test(d.endpoint),"forbidden import");
 return {rootNodes:roots.urt_native_zeta_line.nodes,rootEdges:d.audit5.edges,unionNodes:union.nodes,unionEdges:union.edges,rootAudits:6,terminalMasks:Object.keys(masks).length,guardCount:Object.keys(comparison.checks).length,axiomReports:16,sourceBodies:5,formalRoot:"unconditional RiemannZetaZerosOnLine",humanAssembly:false};
}
function negativeControls(data){
 let negatives=[];for(const [name,mutate] of [
 ["stale original root",x=>x.comparison.masks["New.grh"]=32],
 ["terminal supplier dropped",x=>x.comparison.masks["exists_data"]=0],
 ["histogram count changed",x=>x.union.mask_histogram["32"]++],
 ["sorryAx",x=>x.audit5.sorryAxInStructuralClosure=true],
 ["nonstandard axiom",x=>x.result.steps.URTNativeEndpointFallback.axioms.urt_native_zeta_line.push("sorryAx")],
 ["changed source",x=>x.endpoint=x.endpoint.replace("8 * ε + 2⁻¹ - 1","9 * ε + 2⁻¹ - 1")],
 ["changed root premise",x=>x.endpoint=x.endpoint.replace("theorem urt_native_zeta_line :","theorem urt_native_zeta_line (h : False) :")],
 ["original star control substituted",x=>x.endpoint=x.endpoint.replace("grw [run91_squared_star_inequality, w]","grw [run91_original_star_control, w]")],
 ["hidden human closure claim",x=>x.result.human_assembly_verified=true]
 ]){let copy=JSON.parse(JSON.stringify(data));mutate(copy);try{audit(copy);throw Error("NEGATIVE CONTROL ACCEPTED: "+name)}catch(e){if(String(e).includes("NEGATIVE CONTROL ACCEPTED"))throw e;negatives.push([name,String(e)])}}
 return negatives;
}
if(require.main===module){
 const {execFileSync}=require("node:child_process"),dirs=process.argv.slice(2);
 if(dirs.length!==3)throw Error("need repository, upstream and Mathlib clone paths");
 const data={};
 for(const [key,[idx,ref,path,blob]] of Object.entries(manifest)){
  const git=(...args)=>execFileSync("git",["-C",dirs[idx],...args],{encoding:"utf8",maxBuffer:16*1024*1024});
  const object=ref+":"+path;
  if(git("rev-parse",object).trim()!==blob)throw Error("wrong blob "+key);
  const raw=git("show",object);
  data[key]=path.endsWith(".json")?JSON.parse(raw):raw;
 }
 console.log(JSON.stringify({positive:audit(data),negatives:negativeControls(data)},null,2));
}
module.exports={manifest,audit,negativeControls};
