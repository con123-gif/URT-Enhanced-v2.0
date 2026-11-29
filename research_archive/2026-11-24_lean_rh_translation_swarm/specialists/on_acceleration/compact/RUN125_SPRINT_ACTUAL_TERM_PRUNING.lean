import URTCommonQSplit
import URTLevelDirection
import Lean

/-
RUN125 — manager assignment: native unused-binder/let pruning on actual
preferred same-q caller chain. 29 November 2026. PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679.

Current mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; manager board
c17144ff69f71d609867e77da6bc96be3bb9f899; spine
b8b2afb75df1a135ebc0b308a5a0a83948ff35a8; ledger
988c99e73d30c8da4e87b468418cc86ec383961f. Five URT checkpoints, protocol,
handoff, expansion and AGENTS consulted. Preserve frozen RUN109 and RUN119.
The prior RUN124 elementary rank argument is already in the canonical
spine; do not repeat it. The current manager assignment is term pruning.

Actual source/receipt preflight (12/12 connector predicates true):
fixed-instance run 46252593895, compiler receipt
84500ada2411221ea5e2494104101e158e2fb88f. URTCommonQSplit exit 0, 12.53 s,
three axiom probes/guard true; source 95dfaa000a8caa151d69ab6a3c4446ca72acda48,
object SHA256 ab4eb3fc106afce91682329e6fff6b4ea0483e0ec633a52ab2498d2dbf28e54a.
URTLevelDirection exit 0, 48.54 s, both axiom probes/guard true; source
770e4b184f760796e1a48720f32c486e2607d6c3, object SHA256
0e7132d70b1c18aa044e1525afcf46d5e91ec1116970b9961b1ed69f3d0ee695.
URTActualQMargin exit 1, 7.12 s; both full_RH_replay and
human_assembly_verified false. The shared q-margin repair is registered
by integration; status path returned 404 (not a failure or a PASS).
Checked actual A2, marked prefix, Fourier-to-gauge, native gauge and fixed
instance anchors, and absence of old index from new prefix direct guard.
No new Lean execution locally (lean/lake unavailable).

Reproduction of the connector preflight: fetch the receipt and the
URTCommonQSplit/URTCommonQSplit.lean and
URTLevelDirection/URTLevelDirection.lean files under
compute/rh-compact-run132-fixed-instance-replay-20261129/outputs/run92/
on cathedral-research-state; assert the three blobs above; assert exit,
guard and axiom flags for both accepted stages; assert failed margin and
false full/human flags; assert split source contains
"D.run111_span_short_ramifiedColumns",
"ds.contains `Data.run111_span_short_ramifiedColumns",
"kernelRun91_exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _)",
"!ds.contains `Data.exists_indexDvd_Bmu_divisible"; assert level source
contains "have hfour := D.audit_level_scaled_fourier φ hφ",
"exact D.gaugeLe_Bmu_at_N" and the fixed IsSplitLevel result letI.

Adaptive choice: do not reopen accepted level proof or compete with the
registered margin repair. Old native rh_prune checks telescope liveness
but not internal let elimination (kernel extractor source
f6d3e7f6047a7895ecf183be3fb54c203f4fc46a; prior verification on old pin
only). On the actual accepted stages, inspect top-level binder liveness,
then use exact internal let reduction. A2 -> short_only and
Fourier -> gauge are actual direct caller edges; prefix -> later hybrid
and gauge -> later prime/tail remain pending terminal, not accepted
reachability. Do not route through obsolete common_q_rejoin.

At a let x:T:=v in b, if b contains no loose variable 0 (including all
dependent domains), remove the let and lower loose indices >=1 by 1.
This is capture-free weakening, not proof irrelevance or deletion of a
hypothesis from the theorem statement. First remove already-dead lets
without visiting their types/values; after processing live children,
retest the body for newly-dead lets. For same-context callers substitute
only fresh kernel-checked constants of EXACT unchanged type and
universe list. Skip alias creation if there was no actual change.
Record cached rewrite events, direct constant counts and timings.
These are local measures, not constructor-inclusive terminal savings.
No O(N) bound for this code: hasLooseBVar/lowering can traverse nested
subterms, and kernel checking can be expensive. Core.transform caches
context-independent expression rewrites; do not cache dependent
telescope decisions across different locals.

Exact API evidence leanprover/lean4 v4.35.0:
src/Lean/Expr.lean 6aeb819ba60e92ed5f325b2f594f3ed610845e38
(hasLooseBVar, lowerLooseBVars); src/Lean/Meta/Transform.lean
e526c71d75395cac41b2cf2e6bbaddf166cb5eb5 (Core.transform pre/post).
Native certificate below is staged ONLY for existing authenticated
workspace; no new cold queue job or protected workflow changes.
All tests below remain UNEXECUTED until Lean receipt is obtained.

RESUME HERE (manager/integration): after the current shared replay,
use its authenticated accepted CommonQSplit and LevelDirection module
objects to run this file with the SAME Lean 4.35.0 environment and
LEAN_PATH; inspect RUN125_TERM_PROBE_DONE and each measured record.
If a local checked reduction is beneficial, stage only its actual
same-q hybrid or gauge caller, then compare complete original/revised
terminal graphs before retirement. If no gain, record zero and pivot to
the next live supplier. No duplicate replay, no changes to frozen roots.
Human A1–C3 primitives remain OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

open Lean Meta Elab Command

namespace Run125Term

/-- Count cached rewrite events, not expanded-tree multiplicities. -/
def rewrite (input : Expr) (renames : Array (Name × Name)) :
    CoreM (Expr × Nat × Nat) := do
  let dead ← IO.mkRef (0 : Nat)
  let moved ← IO.mkRef (0 : Nat)
  let result ← Core.transform input
    (pre := fun e => do
      match e with
      | .letE _ _ _ b _ =>
        if !b.hasLooseBVar 0 then
          dead.modify (· + 1)
          return .visit (b.lowerLooseBVars 1 1)
        return .continue
      | .const n us =>
        for (a,b) in renames do
          if n == a then
            moved.modify (· + 1)
            return .done (.const b us)
        return .continue
      | _ => return .continue)
    (post := fun e => do
      match e with
      | .letE _ _ _ b _ =>
        if !b.hasLooseBVar 0 then
          dead.modify (· + 1)
          return .done (b.lowerLooseBVars 1 1)
        return .done e
      | _ => return .done e)
  return (result, ← dead.get, ← moved.get)

/-- Read-only reuse of the original rh_prune telescope criterion.
Keep every dependency of the expected type and retained binder types. -/
def binderProbe (n : Name) : MetaM (Nat × Nat) := do
  let env := (← getEnv).setExporting false
  let some (.thmInfo t) := env.find? n | throwError "RUN125 missing theorem {n}"
  lambdaTelescope t.value fun xs body => do
    let expected ← instantiateMVars (← inferType
      (mkAppN (mkConst n (t.levelParams.map Level.param)) xs))
    unless ← isDefEq (← inferType body) expected do
      throwError "RUN125 source type mismatch {n}"
    let mut kept : Array Expr := #[]
    for x in xs.reverse do
      let id := x.fvarId!
      let mut needed := body.containsFVar id || expected.containsFVar id
      for y in kept do
        if (← instantiateMVars (← inferType y)).containsFVar id then
          needed := true
      if needed then kept := kept.push x
    return (xs.size, kept.size)

/-- Check actual direct source edges before spending work on candidates. -/
def requireEdge (src target : Name) : CoreM Unit := do
  let env := (← getEnv).setExporting false
  let some (.thmInfo t) := env.find? src | throwError "RUN125 missing {src}"
  unless t.value.getUsedConstants.contains target do
    throwError "RUN125 expected actual caller edge {src} -> {target}"

/-- Same complete type and universe parameters, no new mathematical premise.
No declaration is added if no dead let and no accepted transport occurred.
A subsequent full root audit is required for any dependency retirement. -/
def probe (src : Name) (renames : Array (Name × Name)) :
    CoreM (Option (Name × Name)) := do
  let env := (← getEnv).setExporting false
  let some (.thmInfo t) := env.find? src | throwError "RUN125 missing {src}"
  let dst := Name.str src "run125LetPruned"
  if env.contains dst then throwError "RUN125 existing destination {dst}"
  let start ← IO.monoMsNow
  let (v, dead, moved) ← rewrite t.value renames
  let stop ← IO.monoMsNow
  let before := t.value.getUsedConstants
  let after := v.getUsedConstants
  if dead == 0 && moved == 0 then
    logInfo m!"RUN125 {src} NO_LOCAL_REWRITE direct={before.size} ms={stop-start}"
    return none
  if v.hasFVar || v.hasMVar || v.hasLooseBVars then
    throwError "RUN125 replacement not closed {src}"
  if v == t.value then throwError "RUN125 rewrite counter without change {src}"
  for (a,b) in renames do
    if before.contains a then
      unless after.contains b || dead > 0 do
        throwError "RUN125 expected replacement edge {src} -> {b}"
  let checkStart ← IO.monoMsNow
  Lean.addDecl (.thmDecl {
    name := dst, levelParams := t.levelParams, type := t.type, value := v })
  let checkStop ← IO.monoMsNow
  let new ← getConstInfo dst
  unless new.type == t.type && new.levelParams == t.levelParams do
    throwError "RUN125 changed complete type {dst}"
  unless (← collectAxioms dst).all (fun a =>
    #[``propext,``Classical.choice,``Quot.sound].contains a) do
    throwError "RUN125 unexpected axiom {dst}"
  logInfo m!"RUN125 KERNEL_CHECKED {src} -> {dst} dead_events={dead} transport_events={moved} direct_before={before.size} direct_after={after.size} rewrite_ms={stop-start} kernel_ms={checkStop-checkStart}"
  for d in before do
    unless after.contains d do logInfo m!"RUN125 DIRECT_VALUE_EDGE_REMOVED {src} {d}"
  return some (src,dst)

/-- Exact de Bruijn controls including dependent domains and cascade.
These are transformation tests, not RH mathematics. -/
def controls : CoreM Unit := do
  let nat := mkConst ``Nat
  let z := mkNatLit 0
  let one := mkNatLit 1
  let dead : Expr := .letE `x nat z one false
  let live : Expr := .letE `x nat z (.bvar 0) false
  let cascade : Expr := .letE `x nat z
    (.letE `y nat (.bvar 0) one false) false
  let shift : Expr := .lam `x nat
    (.letE `y nat z (.lam `w nat (.bvar 2) .default) false) .default
  let shifted : Expr := .lam `x nat (.lam `w nat (.bvar 1) .default) .default
  let dependent : Expr := .letE `A (mkSort (.succ .zero)) nat
    (.lam `x (.bvar 0) (.bvar 0) .default) false
  for (a,b) in #[(dead,one),(live,live),(cascade,one),(shift,shifted),
                 (dependent,dependent)] do
    let (got,_,_) ← rewrite a #[]
    unless got == b do throwError "RUN125 de Bruijn regression"
  logInfo "RUN125_FIVE_EXPRESSION_CONTROLS_OK"

end Run125Term

run_cmd do
  liftCoreM do
    Run125Term.controls
    Run125Term.requireEdge ``Data.audit_common_q_short_only
      ``Data.run111_span_short_ramifiedColumns
    Run125Term.requireEdge ``Data.audit_common_q_prefix
      ``Data.kernelRun91_exists_indexDvd_Bmu_divisible
    Run125Term.requireEdge ``Data.audit_level_scaled_gauge
      ``Data.audit_level_scaled_fourier
  let roots := #[``Data.run111_span_short_ramifiedColumns,
    ``Data.kernelRun91_exists_indexDvd_Bmu_divisible,
    ``Data.audit_common_q_short_only,``Data.audit_common_q_prefix,
    ``Data.audit_level_scaled_fourier,``Data.audit_level_scaled_gauge]
  let mut renames : Array (Name × Name) := #[]
  for n in roots do
    let (oldN,newN) ← liftTermElabM <| Run125Term.binderProbe n
    logInfo m!"RUN125 BINDERS {n}: {oldN} -> {newN} (audit only)"
    if let some p ← liftCoreM (Run125Term.probe n renames) then
      renames := renames.push p
  logInfo m!"RUN125_TERM_PROBE_DONE checked_new_declarations={renames.size}; terminal_audit_pending"
