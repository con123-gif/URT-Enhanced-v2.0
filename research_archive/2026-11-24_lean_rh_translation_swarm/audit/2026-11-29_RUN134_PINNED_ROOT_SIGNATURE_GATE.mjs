#!/usr/bin/env node
// RH formal audit — manager 21:12 GMT handoff, 29 Nov 2026, PARTIAL.
// Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
// Source: lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/Main.lean blob a5d8389131c985a0b54ce5b0e778ee5c8126a997,
// Statements.lean blob 1cd1bce93344065936b2b392b23306254e0785ef. Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
// Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 21:12, ledger a0dfa4500483292c08964c0dd2a3e6f9f19ffc5a.
// Actual corrected selection status and selection_results.json directly read:
// run 46310078274 at 21:05:32 UTC, rc0 selection-only, 794 files and 76149
// code lines both sides, zero candidates; graph_authenticated=false,
// eligible_for_cold_replay=false, verified_net_reduction=false. No candidate
// to audit. Do not dispatch, reopen lexical cuts, or retire mathematics.
// Preserve RUN132 and all human OPEN gaps. This is an acceptance guard, not
// additional proof mathematics, nor a claim of native compilation.
//
// Execute: node THIS_FILE /absolute/path/to/empty/audit-directory
// Build RHAuditPinnedSignatures.lean in a separate trusted environment
// containing ONLY the pinned toolchain and pinned Mathlib (no candidate
// modules or candidate elaborator extensions). Record its source/object
// SHA256 and toolchain/Mathlib object manifest. Compile native controls in
// that same environment; require clean rc0 and exact control marker.
// Import that authenticated signature object alongside candidate Main into
// RHAuditRootCheck.lean (audit directory first in LEAN_PATH; reject shadow
// modules). The original Main theorem types are named closed propositions:
// all five are monomorphic. The direct proof bridge forces kernel
// definitional conversion to a separate trusted copy of the expanded
// original proposition. Its exact value is checked to rule out an inserted
// cast, coercion, typeclass search proof or a fresh unrelated proof.
// For riemannHypothesis additionally require the exact Mathlib type head
// RiemannHypothesis, with immutable Mathlib objects. The other four
// signature copies are generated from exact original Statements.lean,
// including all quantifiers, NeZero instance, principal-character guard,
// nontrivial zero exclusions and primitive-character premise.
// Do NOT compile trusted signature copy using candidate notation/instances.
// Require byte-identical authenticated Mathlib/toolchain object manifests
// used by both native builds; source pin alone is insufficient. No candidate
// imports in trusted module; reject same-name modules or declarations.
// Record source and object hashes, exact native command/rc/log,
// guard marker and axiom/graph reports bound to the new candidate queue,
// transform, actual source manifest and raw graph digest. If proof value
// is not exact, fail closed; do not weaken checker to pretty-print equality.
// Also run existing independent graph and matched-source gates (positive
// same-scope reduction, no missing/unsafe/partial/sorry/nonstandard axioms).
// Root-specific roster must be explicitly reviewed before any RH-only
// variant; this file checks original FIVE-root scope, not RUN132.
// 
// Actual execution this run: generated files in JS, source/roster checks,
// rejected three deliberately modified source inputs and two de Bruijn
// binding models; alpha-renamed positive model accepted. 10 JS assertions.
// Local command -v lean/lake returned no executable. Native Lean controls,
// native guard and Python graph adapter remain UNEXECUTED. The model does
// not decide Lean defeq. No claim of successful native comparison.
// RESUME HERE: for the next positive manager-reviewed candidate, execute
// the native control module and the isolated pinned-signature/bridge gate;
// authenticate receipts before interpreting any graph or count as compression.
import {mkdirSync,writeFileSync} from "node:fs";
import {join} from "node:path";
const main="import New.Main\n-- The proof is Levent Alpöge's, with Claude.\n\ntheorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh\n\ntheorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := riemannHypothesis\n\ntheorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := New.grh\n\ntheorem LFunction_eq_zero_re : DirichletLZerosOnLine := New.zeros_on_line New.grh\n\ntheorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine :=\n  fun N _ χ _ ↦ LFunction_eq_zero_re N χ\n";
const statements="import Mathlib\n\ndef RiemannZetaZerosOnLine : Prop :=\n  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2\n\ndef DirichletLNonvanishingRightOfHalf : Prop :=\n  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),\n    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0\n\ndef DirichletLZerosOnLine : Prop :=\n  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),\n    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2\n\ndef PrimitiveDirichletLZerosOnLine : Prop :=\n  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →\n    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2\n";
const roots=[["riemannHypothesis","RiemannHypothesis","RiemannZetaZerosOnLine"],["riemannZeta_eq_zero_re","RiemannZetaZerosOnLine","RiemannZetaZerosOnLine"],["LFunction_ne_zero_of_half_lt_re","DirichletLNonvanishingRightOfHalf","DirichletLNonvanishingRightOfHalf"],["LFunction_eq_zero_re","DirichletLZerosOnLine","DirichletLZerosOnLine"],["LFunction_eq_zero_re_of_isPrimitive","PrimitiveDirichletLZerosOnLine","PrimitiveDirichletLZerosOnLine"]];
function generate(main,statements,roots){
 const actual=[...main.matchAll(/^theorem\s+(\w+)\s*:\s*(\w+)\s*:=/gm)].map(m=>[m[1],m[2]]);
 if(JSON.stringify(actual)!==JSON.stringify(roots.map(r=>r.slice(0,2))))throw Error("pinned root roster mismatch");
 if(!statements.startsWith("import Mathlib\n"))throw Error("signature import drift");
 const defs=statements.slice("import Mathlib\n".length);
 const defNames=[...defs.matchAll(/^def (\w+) : Prop :=/gm)].map(m=>m[1]);
 if(JSON.stringify(defNames)!==JSON.stringify([...new Set(roots.map(r=>r[2]))]))throw Error("pinned signature roster mismatch");
 const ns="RHAuditPinnedSignatures";
 const pinned=`import Mathlib\n\nnamespace ${ns}\n${defs}\nend ${ns}\n`;
 const guard=`import Main\nimport RHAuditPinnedSignatures\n\nopen Lean Elab Command\nnamespace RHAuditRootCheck\n\n`+roots.map(([r,t,p],i)=>`theorem bridge${i} : ${ns}.${p} := _root_.${r}\n`).join("\n")+`
-- Exact root type head, universe roster and literal bridge value, not a
-- pretty-printed proposition, reference set, cast or a newly proved theorem.
run_cmd do
  let env ← getEnv
  let roster : List (Name × Name × Name) := [
${roots.map(([r,t,p],i)=>"    ("+"``"+r+", ``"+t+", ``RHAuditRootCheck.bridge"+i+")").join(",\n")}]
  for (root, expected, bridge) in roster do
    let some (.thmInfo r) := env.find? root
      | throwError m!"root is not a theorem: {root}"
    unless r.levelParams.isEmpty && r.type == mkConst expected do
      throwError m!"original root type or universe roster changed: {root}"
    let some (.thmInfo b) := env.find? bridge
      | throwError m!"bridge is not a theorem: {bridge}"
    unless b.levelParams.isEmpty && b.value == mkConst root do
      throwError m!"bridge did not use exact root constant: {root}"
  logInfo "RH_FIVE_ROOT_SIGNATURE_GUARD_OK"
end RHAuditRootCheck\n`;
 const controls=`import Mathlib
open Lean Meta Elab Command
namespace RHAuditTypeControls

theorem left (x y : Nat) : x = x := rfl
theorem right (x y : Nat) : y = y := rfl
theorem fewer (x : Nat) : x = x := rfl
theorem rename (a b : Nat) : a = a := rfl
universe u
theorem polymorphic (α : Type u) (x : α) : x = x := rfl
theorem mono (α : Type) (x : α) : x = x := rfl

run_cmd do
  let env ← getEnv
  let some (.thmInfo a) := env.find? \`\`left | throwError "missing left"
  let some (.thmInfo b) := env.find? \`\`right | throwError "missing right"
  let some (.thmInfo c) := env.find? \`\`fewer | throwError "missing fewer"
  let some (.thmInfo d) := env.find? \`\`rename | throwError "missing rename"
  let some (.thmInfo p) := env.find? \`\`polymorphic | throwError "missing poly"
  let some (.thmInfo q) := env.find? \`\`mono | throwError "missing mono"
  unless p.levelParams.length == 1 && q.levelParams.isEmpty do
    throwError "universe negative control failed"
  liftTermElabM do
    if ← withTransparency .all (isDefEq a.type b.type) then
      throwError "same-reference-set changed body accepted"
    if ← withTransparency .all (isDefEq a.type c.type) then
      throwError "changed binder roster accepted"
    unless ← withTransparency .all (isDefEq a.type d.type) do
      throwError "alpha-renamed positive control rejected"
  logInfo "RH_ROOT_TYPE_NEGATIVE_CONTROLS_OK"
end RHAuditTypeControls
`;
 return {"RHAuditPinnedSignatures.lean":pinned,"RHAuditRootCheck.lean":guard,"RHAuditTypeControls.lean":controls};
}
if(!process.argv[2])throw Error("output directory required");
mkdirSync(process.argv[2],{recursive:true});
for(const [file,source] of Object.entries(generate(main,statements,roots)))writeFileSync(join(process.argv[2],file),source,{flag:"wx"});
console.log("Generated three native audit sources; no native verification executed.");
