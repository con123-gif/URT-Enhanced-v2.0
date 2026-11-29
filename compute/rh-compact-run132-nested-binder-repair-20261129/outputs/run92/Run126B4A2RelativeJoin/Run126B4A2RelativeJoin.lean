import Run124B4Star
import Run114A2JoinedTerminal
import Dep96RelativeTerminalTransport
import Lean

/-!
Positivity RUN126, 29 November 2026: ACCEPTED local B3/B4 star; PREPARED combined terminal.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
7cf933971cff3eb7d48a6923e7741ccce16db415; ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e;
all five lightning checkpoints, swarm protocols and continuity preflight read.

Actual RUN125 run 46213521256: status 2c313fcde2d003c043e4975f3b7894bb2f087fb6,
exit 0, 774.86s, 2026-11-29T02:15:59Z. State path
compute/rh-compact-b4-star-20261129/outputs/run92/:
Run124B4Star.log ebf906f68afe2aebcd5ea85c971965be9564176b,
guard RUN124_B4_STAR_GUARDS_OK; both axioms reports standard.
audit-3.json 51c3f1ffbe24128f26f0f8325fce5e3d9734f499:
206956 declarations, 8695277 edges, zero missing/bodyMissing/unresolved,
three standard axioms, no sorry/unsafe. Union 40779777ba69eb3d5ac69cec21a5fa80cafb3d67,
206960 declarations, 8696640 edges. Comparison db10c1ed61f52a2f3fa507f1256d0f5f6c190886,
28 true guards. Independent connector JS recomputed all 4 root counts and both
paired deltas from mask histogram; family 198503 shared, 61 removed, 62 added;
star 206893 shared, 4 removed, 63 added (net +59). Four altered-summary controls
(mask multiplicity, net, old enough mask, RH absence guard) all rejected.
This is receipt reconciliation, not a new raw graph traversal.
Original graph archive receipt 5a5adb078d0b0f779853698bb5b3c83f9b04ec7f retained.
Old enough_forms and old family mask 3, absent from both new roots.
But old finrank_rows_ne_zero and old spread mask 11 (present in new star,
absent in new family); new family and new B4 rank chain mask 12.
Old sieve, short_forms, mass mask 15. Thus original B4 paths still enter via
another star dependency; do NOT assert global deletion or graph compression.

Dynamic deduction after verified star: (1) straight B4-only terminal would
reintroduce the older C and A2 versions, (2) repeat the arithmetic sieve,
already accepted and not the caller obstruction, (3) merge B4 at the
actual same-family junction with the accepted A2 and relative C parents.
Choose (3), after seeing peer 5a4bc8a9 (RUN116_A2_RELATIVE_JOIN, prepared).
No duplicate cold replay: this module is a delta to that peer's shared
integration job, not a separately registered job. Peer a17c75ff studies
triangle cost paths, left intact. Verified RUN109/111/relative/A2 baselines
retained. Exact source blobs: B4 f9d6b68cac74b2bd93f49f91971ec3f7e229e06a,
A2 290245342d3525061a31c27c17f536f709be5a4a,
relative 7317f31443d85b24124bd29b2d4f0b6aa034789d.
Nine source anchor checks executed. The two family substitutions commute
syntactically: their source constants are distinct, and neither replacement
name equals either source. Same argument for family and row positivity at
the relative star. In an expression tree, each const leaf is either one
source, the other, or neither; in all cases both substitution orders give
the same leaf with the original universe instances. Structural induction
extends to the entire proof expression, with no changed binders. This is
conditional on equal complete supplier types and the native addDecl check.
No need to reselect q, D, y, delta, fit twists, or norms.
Prepared certificate below; native execution and terminal audit still open.
No new rh_scan/prune/reduce/auto/frontier execution. No general O(N)
proof-discovery claim. Human A1-C3 remain open.

RESUME HERE: integration/acceleration stage this exact module alongside
RUN116 shared replay (using accepted Run124B4Star, Run114A2JoinedTerminal,
Dep96RelativeTerminalTransport). Audit baseline, relative, A2, B4 star,
and new endpoint; observe old row positivity/spread and both signed
heights via actual masks; require no original RH shortcut and three
standard axioms. No retirements before full audit. HANDOFF integration,
acceleration, dependency/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def run126Transport (old fresh : Name) (pairs : Array (Name × Name)) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN126 expected theorem {old}"
  let before := orig.value.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams &&
        before.contains a && !before.contains b &&
        !orig.type.getUsedConstants.contains a do
      throwError "RUN126 expected exact proof-only edge {old} {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN126 missing checked theorem"
  let expected := before.map fun n =>
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let got := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      pairs.all (fun p => !got.contains p.1 && got.contains p.2) do
    throwError "RUN126 unexpected dependency or statement delta {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  unless na.all (fun n => oa.contains n &&
      #[``propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "RUN126 unexpected axiom {fresh}"
  logInfo m!"RUN126_EDGE|{fresh}"

open Lean in
run_cmd do
  run126Transport ``Data.run114_a2_family `Data.run126_a2_b4_family
    #[(``Data.enough_forms, ``Data.enough_forms_run122)]
  run126Transport ``dep96_relative_star `run126_a2_b4_relative_star
    #[(``Data.exists_family_covolumeSq_le, `Data.run126_a2_b4_family),
      (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_run122)]
  run126Transport ``dep96_relative_primeError `run126_a2_b4_relative_primeError
    #[(``dep96_relative_star, `run126_a2_b4_relative_star)]
  run126Transport ``dep96_relative_right_half `run126_a2_b4_relative_right_half
    #[(``dep96_relative_primeError, `run126_a2_b4_relative_primeError)]
  run126Transport ``dep96_relative_zeta_line `run126_a2_b4_relative_zeta_line
    #[(``dep96_relative_right_half, `run126_a2_b4_relative_right_half)]
  for (n,required) in #[
    (`Data.run126_a2_b4_family, #[``Data.run111_short_forms,``Data.enough_forms_run122]),
    (`run126_a2_b4_relative_star, #[`Data.run126_a2_b4_family,
      ``Data.dep96_relative_C,``Data.finrank_rows_ne_zero_run122])] do
    let .thmInfo info ← getConstInfo n | throwError "RUN126 missing declaration"
    unless required.all (fun x => info.value.getUsedConstants.contains x) do
      throwError "RUN126 lost required shared supplier {n}"
  logInfo "RUN126_A2_B4_RELATIVE_GUARDS_OK"

#print axioms Data.run126_a2_b4_family
#print axioms run126_a2_b4_relative_star
#print axioms run126_a2_b4_relative_primeError
#print axioms run126_a2_b4_relative_right_half
#print axioms run126_a2_b4_relative_zeta_line
