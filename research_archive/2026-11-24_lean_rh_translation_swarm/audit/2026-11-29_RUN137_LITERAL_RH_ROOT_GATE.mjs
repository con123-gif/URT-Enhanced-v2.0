#!/usr/bin/env node
// RH formal audit — 29 Nov 2026, manager 22:14 GMT assignment. PARTIAL.
// Credit Alpöge, Sernau, Anthropic collaborators and Claude.
// Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
// Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64; spine 199a2808af0952b8ac299ec873067525b621750b;
// ledger 2eee97c796ed7e1ceba5a522203e419f63072293; board f83fd77a9237a06a58284c16a4a2f4bd659905aa.
// Continuation of five-root gate 7f22b15c68f31745b26a94316af4a754d6c0c599.
// Actual direct source reads: Main.lean, Statements.lean and pinned Mathlib/NumberTheory/LSeries/RiemannZeta.lean.
// Original literal Mathlib RH has same explicit trivial-zero exclusion, pole guard and 1/2 conclusion as Statements.
// Adaptive branch decision: reuse five-root approach where needed; for RH-only select exact original literal root,
// reject alias-only or GRH roster substitution, and use independent Mathlib and Statements bodies, not same-name candidate defs.
// No change to proof mathematics or accepted baselines. No native job dispatched. Actual corrected selection
// 46310078274 job statuses success and persisted selection_results.json reread: 76149 -> 76149,
// zero cuts, graph_authenticated=false, eligible_for_cold_replay=false; RUN132 46292558378 jobs success.
// This is a selection-only receipt, no new compression. No approved positive candidate in latest board.
// Actual execution in JS tool isolate: generate and selfTest below, 12 assertions passed, including six rejected
// source/scope perturbations. Node CLI wrapper and native Lean control/bridge compilation NOT executed.
// Local command -v lean/lake absent. No general O(N) proof-discovery claim.
// Usage: node THIS_FILE /path/to/pinned/Main.lean /path/to/pinned/Statements.lean /path/to/pinned/RiemannZeta.lean /empty/output
// The CLI authenticates Git blob SHA1 over exact source bytes (not candidate files). Independently require
// pinned toolchain and Mathlib object manifests identical in isolated trusted and candidate environments.
// Build RHAuditOriginalRH.lean and RHAuditLiteralControls.lean ONLY in trusted pinned Mathlib environment;
// no candidate modules/notation/elaborator plugins. Record source/object SHA256, commands, rc and exact marker.
// Then build RHAuditLiteralRoot.lean against actual candidate Main and authenticated trusted .olean.
// Reject shadow modules and altered LEAN_PATH; check exact source/object manifests, graph closure, axiom ledger,
// clean native rc0, and both native control/guard markers. Bind receipts to same candidate transform and scope.
// The root-only gate does not certify four omitted GRH/alias roots, and is not a substitute for five-root gate
// when claiming five-root scope. Match original RH-only baseline LOC rules and include all necessary non-Mathlib source.
// Axiom subset check permits fewer standard axioms; independent graph/actual #print axioms comparison still required.
// Native controls intentionally compare proposition types, not proof values (proof irrelevance would mask changes).
// RESUME HERE: in next manager-approved positive candidate workspace, run this literal single-root native gate
// and native controls with exact source/object fingerprints, then apply full constructor-inclusive graph and source-count audit.
// No retirement or new build until approved. Human A1-C3 remain OPEN.
import {readFileSync,mkdirSync,writeFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {join} from "node:path";

function generate(main,statements,mathlib,roots){
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const roster=[["riemannHypothesis","RiemannHypothesis"],["riemannZeta_eq_zero_re","RiemannZetaZerosOnLine"],["LFunction_ne_zero_of_half_lt_re","DirichletLNonvanishingRightOfHalf"],["LFunction_eq_zero_re","DirichletLZerosOnLine"],["LFunction_eq_zero_re_of_isPrimitive","PrimitiveDirichletLZerosOnLine"]];
  if(!eq([...main.matchAll(/^theorem (\w+) : (\w+) :=/gm)].map(m=>m.slice(1)),roster))throw Error("original Main roster changed");
  if(!eq(roots,["riemannHypothesis"]))throw Error("not literal RH-only root scope");
  const rh=mathlib.match(/^def RiemannHypothesis : Prop :=\n  (.+)$/m)?.[1];
  const stmt=statements.match(/^def RiemannZetaZerosOnLine : Prop :=\n  (.+)$/m)?.[1];
  if(rh!=="∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2")throw Error("Mathlib RH definition mismatch");
  if(stmt!=="∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2")throw Error("Statements RH definition mismatch");
  const trusted=`import Mathlib\nset_option debug.skipKernelTC false\nnamespace RHAuditOriginalRH\n\ndef OriginalRH : Prop :=\n  ${rh}\n\ndef OriginalStatementsRH : Prop :=\n  ${stmt}\n\n-- Kernel conversion of the two independent source signatures to pinned Mathlib.\ntheorem mathlibBridge (h : RiemannHypothesis) : OriginalRH := h\ntheorem statementsBridge (h : OriginalStatementsRH) : OriginalRH := h\nend RHAuditOriginalRH\n`;
  const guard=`import Main\nimport RHAuditOriginalRH\nset_option debug.skipKernelTC false\nopen Lean Elab Command\nnamespace RHAuditLiteralRoot\n\ntheorem exactRH : RHAuditOriginalRH.OriginalRH := _root_.riemannHypothesis\ntheorem exactStatementsRH : RHAuditOriginalRH.OriginalStatementsRH := _root_.riemannHypothesis\n\nrun_cmd do\n  let env ← getEnv\n  let root := @@riemannHypothesis\n  let some (.thmInfo r) := env.find? root | throwError "literal original root missing or not theorem"\n  unless r.levelParams.isEmpty && r.type == mkConst @@RiemannHypothesis do\n    throwError "original RH type head or universe roster changed"\n  for bridge in [@@RHAuditLiteralRoot.exactRH, @@RHAuditLiteralRoot.exactStatementsRH] do\n    let some (.thmInfo b) := env.find? bridge | throwError "literal bridge missing"\n    unless b.levelParams.isEmpty && b.value == mkConst root do\n      throwError "bridge not the exact root constant"\n  let axs ← collectAxioms root\n  unless axs.all (fun n => [@@propext, @@Classical.choice, @@Quot.sound].contains n) do\n    throwError "unexpected root axiom"\n  logInfo "RH_LITERAL_SINGLE_ROOT_SIGNATURE_OK"\nend RHAuditLiteralRoot\n#print axioms riemannHypothesis\n`;
  const controls=`import RHAuditOriginalRH\nset_option debug.skipKernelTC false\nopen Lean Meta Elab Command\nnamespace RHAuditLiteralControls\n\ndef renamed : Prop :=\n  ∀ (z : ℂ) (_ : riemannZeta z = 0) (_ : ¬∃ k : ℕ, z = -2 * (k + 1)) (_ : z ≠ 1), z.re = 1 / 2\n\ndef shiftedTrivial : Prop :=\n  ∀ (z : ℂ) (_ : riemannZeta z = 0) (_ : ¬∃ k : ℕ, z = -2 * (k + 2)) (_ : z ≠ 1), z.re = 1 / 2\n\ndef extraBinder : Prop := ∀ (_ : Nat), RHAuditOriginalRH.OriginalRH\n\ndef noPoleGuard : Prop :=\n  ∀ (z : ℂ) (_ : riemannZeta z = 0) (_ : ¬∃ k : ℕ, z = -2 * (k + 1)), z.re = 1 / 2\n\nuniverse u\ntheorem poly (α : Type u) (x : α) : x = x := rfl\ntheorem mono (α : Type) (x : α) : x = x := rfl\n\nrun_cmd do\n  let env ← getEnv\n  let some (.thmInfo p) := env.find? @@poly | throwError "missing poly"\n  let some (.thmInfo q) := env.find? @@mono | throwError "missing mono"\n  unless p.levelParams.length == 1 && q.levelParams.isEmpty do\n    throwError "universe control failed"\n  liftTermElabM do\n    let orig := mkConst @@RHAuditOriginalRH.OriginalRH\n    unless ← withTransparency .all (isDefEq orig (mkConst @@renamed)) do\n      throwError "alpha-renaming rejected"\n    for n in [@@shiftedTrivial, @@extraBinder, @@noPoleGuard] do\n      if ← withTransparency .all (isDefEq orig (mkConst n)) then\n        throwError m!"changed statement accepted: {n}"\n  logInfo "RH_LITERAL_ROOT_CONTROLS_OK"\nend RHAuditLiteralControls\n`;
  return {"RHAuditOriginalRH.lean":trusted,"RHAuditLiteralRoot.lean":guard.replaceAll("@@","``"),"RHAuditLiteralControls.lean":controls.replaceAll("@@","``")};
}
function selfTest(inputs){
  let count=0;
  const assert=(x,m)=>{if(!x)throw Error(m);count++};
  const roots=["riemannHypothesis"];
  const output=generate(...inputs,roots);
  assert(Object.keys(output).length===3,"file count");
  assert(!output["RHAuditOriginalRH.lean"].includes("import Main"),"trusted isolation");
  assert(output["RHAuditLiteralRoot.lean"].includes("r.type == mkConst ``RiemannHypothesis"),"literal type");
  assert(output["RHAuditLiteralRoot.lean"].includes("b.value == mkConst root"),"literal value");
  assert(output["RHAuditLiteralRoot.lean"].includes("r.levelParams.isEmpty"),"universe guard");
  assert(!output["RHAuditLiteralRoot.lean"].includes("LFunction_eq_zero_re"),"no GRH root requirement");
  const negative=[
    [inputs[0].replace("riemannHypothesis : RiemannHypothesis","riemannHypothesis : True"),inputs[1],inputs[2],roots],
    [inputs[0],inputs[1].replace("s ≠ 1 →",""),inputs[2],roots],
    [inputs[0],inputs[1],inputs[2].replace("(_ : s ≠ 1), s.re = 1 / 2",", s.re = 1 / 2"),roots],
    [...inputs,["riemannZeta_eq_zero_re"]],
    [...inputs,["riemannHypothesis","LFunction_eq_zero_re"]],
    [inputs[0],inputs[1],inputs[2].replace("s = -2 * (n + 1)","s = -2 * (n + 2)"),roots]
  ];
  for(const n of negative){let rejected=false;try{generate(...n)}catch{rejected=true}assert(rejected,"negative source/scope control accepted")}
  return {count,output};
}

const expected=["a5d8389131c985a0b54ce5b0e778ee5c8126a997","1cd1bce93344065936b2b392b23306254e0785ef","e95eeb3463f021e719c6318dc346dca28d9522b9"];
const args=process.argv.slice(2);
if(args.length!==4)throw Error("expected three pinned source paths and empty output directory");
const inputs=args.slice(0,3).map((path,i)=>{
  const b=readFileSync(path);
  const sha=createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
  if(sha!==expected[i])throw Error("pinned Git blob mismatch: "+path);
  return b.toString("utf8");
});
const {count,output}=selfTest(inputs);
mkdirSync(args[3],{recursive:true});
for(const [file,source] of Object.entries(output))writeFileSync(join(args[3],file),source,{flag:"wx"});
console.log(JSON.stringify({sourceBlobs:expected,jsAssertions:count,nativeExecuted:false,files:Object.keys(output)}));
