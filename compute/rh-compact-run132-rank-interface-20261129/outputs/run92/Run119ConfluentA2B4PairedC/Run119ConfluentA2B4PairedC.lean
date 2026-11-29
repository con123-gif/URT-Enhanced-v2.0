import Run118B4AuditUmbrella
import Editor128PairedRelativeTerminal
import Lean

/-!
RUN119 acceleration — 29 November 2026. PREPARED, not compiled.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a; five lightning checkpoints read.
Preserve native baseline 46167991747 and every parent graph.

Actual new peer evidence: editor RUN128 status bcb5229fd7627717fe856471c2351ee8105659a9,
run 46222971575, PASS at 04:26:55Z, 1034.63s, exit 0. Peer receipt checkpoint
c75f25ee63629850c31f66acb6e608fd385f7368 records terminal 207868 declarations,
8751301 edges, zero missing and standard axioms. Relative-parent old-only 13,
new-only 44. Old first height absent from that terminal. This is a peer
native receipt, not new Lean execution by this lane.
B4 visibility repair already registered by positivity b30bed2ffdb1f3e4354c0a58123223b9be4d2b
and running in Actions 46226576105, actual job 141233688788.
Do not duplicate that replay or treat its pending graph as accepted.

Dynamic next move: after the previous missing-sibling import obstruction,
use the audit umbrella explicitly. The new accepted paired-C result changes
the first signed height in the SAME fit family, whereas the A2/B4 route changes
the family and rank proof-only constants. Rather than independently create
another full C proof (would risk undoing relative/finite fit), or rebuild
the A/B family (already checked locally), combine at the actual relative star.
The two routes commute at the proof-expression level: replacement sources
are distinct constant names, destinations are distinct and disjoint from
the sources. Each constant leaf is unchanged or maps once to its matching
destination, preserving universe instances. By structural induction the
whole expression is identical under either order, with no binder changed.
Below check this equality on the actual theorem bodies, including every
downstream transport, before installing ONE fresh declaration per step.
This is stronger than comparing only used-constant sets. Exact type and
universe-parameter equality, proof-only replacement, standard axioms and
constructor-inclusive terminal graph are still required. Recompute
resistance: one common star and three transports, no arithmetic premise
added; no more independent bridges needed at this junction. Do not claim
the net graph shrinks; only actual graph masks decide. Human A1-C3 OPEN.

Source anchors inspected via connector JS on three pinned blobs:
RUN126 33d5275cdf302b991f81df751e6b3df68448356e, RUN128 405d3368b1fe7be586615a0213f93f5d65351f34,
RUN118 umbrella 7b0f7de84e1c8c045684f4125ca10937e8404e01.
17 anchor checks and 17 altered-anchor controls executed, all rejected as expected.
These are static source checks, not elaborated proof or kernel checks.
No rh_scan/prune/reduce/auto/frontier run, no general O(N) proof-discovery claim.
-/ 

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def run119Replace (orig : Expr) (pairs : Array (Name × Name)) : Expr :=
  orig.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none

open Lean in
private def run119CheckPairs (old : Name) (pairs : Array (Name × Name)) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN119 expected theorem {old}"
  let before := orig.value.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams &&
        before.contains a && !before.contains b &&
        !orig.type.getUsedConstants.contains a do
      throwError "RUN119 invalid proof-only transport {old} {a}"

open Lean in
private def run119Merge (left right fresh : Name)
    (lp rp : Array (Name × Name)) : Elab.Command.CommandElabM Unit := do
  run119CheckPairs left lp
  run119CheckPairs right rp
  let .thmInfo a ← getConstInfo left | throwError "RUN119 missing left theorem"
  let .thmInfo b ← getConstInfo right | throwError "RUN119 missing right theorem"
  let x := run119Replace a.value lp
  let y := run119Replace b.value rp
  unless a.type == b.type && a.levelParams == b.levelParams && x == y do
    throwError "RUN119 parent routes disagree at {fresh}"
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := a.levelParams, type := a.type, value := x })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN119 missing checked theorem"
  let got := checked.value.getUsedConstants
  let expected := x.getUsedConstants
  unless checked.type == a.type && checked.levelParams == a.levelParams &&
      checked.value == x &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      (lp ++ rp).all (fun p => !got.contains p.1 && got.contains p.2) do
    throwError "RUN119 unexpected proof or type delta {fresh}"
  let ax ← collectAxioms fresh
  unless ax.all (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "RUN119 nonstandard axiom {fresh}"
  logInfo m!"RUN119_CONFLUENT_EDGE|{fresh}"

open Lean in
run_cmd do
  run119Merge `run126_a2_b4_relative_star `editor128_paired_relative_star
    `run119_a2_b4_paired_relative_star
    #[(`Data.dep96_relative_C, `Data.editor128_paired_relative_C)]
    #[(`Data.exists_family_covolumeSq_le, `Data.run126_a2_b4_family),
      (`Data.finrank_rows_ne_zero, `Data.finrank_rows_ne_zero_run122)]
  run119Merge `run126_a2_b4_relative_primeError `editor128_paired_relative_primeError
    `run119_a2_b4_paired_relative_primeError
    #[(`run126_a2_b4_relative_star, `run119_a2_b4_paired_relative_star)]
    #[(`editor128_paired_relative_star, `run119_a2_b4_paired_relative_star)]
  run119Merge `run126_a2_b4_relative_right_half `editor128_paired_relative_right_half
    `run119_a2_b4_paired_relative_right_half
    #[(`run126_a2_b4_relative_primeError, `run119_a2_b4_paired_relative_primeError)]
    #[(`editor128_paired_relative_primeError, `run119_a2_b4_paired_relative_primeError)]
  run119Merge `run126_a2_b4_relative_zeta_line `editor128_paired_relative_zeta_line
    `run119_a2_b4_paired_relative_zeta_line
    #[(`run126_a2_b4_relative_right_half, `run119_a2_b4_paired_relative_right_half)]
    #[(`editor128_paired_relative_right_half, `run119_a2_b4_paired_relative_right_half)]
  let .thmInfo s ← getConstInfo `run119_a2_b4_paired_relative_star |
    throwError "RUN119 missing star"
  let d := s.value.getUsedConstants
  unless #[`Data.run126_a2_b4_family, `Data.finrank_rows_ne_zero_run122,
      `Data.editor128_paired_relative_C].all (fun n => d.contains n) do
    throwError "RUN119 missing actual common supplier"
  for n in #[`urt_native_zeta_line, `urt_finite_nonzero_zeta_line,
      `run114_a2_zeta_line, `dep96_relative_zeta_line,
      `run116_a2_relative_zeta_line, `run124_b4_squared_star,
      `run126_a2_b4_relative_zeta_line, `editor128_paired_relative_zeta_line,
      `run119_a2_b4_paired_relative_zeta_line] do
    let .thmInfo _ ← getConstInfo n | throwError "RUN119 invisible audit root {n}"
    let ax ← collectAxioms n
    unless ax.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN119 bad axiom {n}"
  logInfo "RUN119_BOTH_ROUTES_CONFLUENT_ALL_NINE_ROOTS_VISIBLE"

#print axioms run119_a2_b4_paired_relative_star
#print axioms run119_a2_b4_paired_relative_primeError
#print axioms run119_a2_b4_paired_relative_right_half
#print axioms run119_a2_b4_paired_relative_zeta_line

/- RESUME HERE: after actual RUN118 B4 visibility graph PASS, stage this exact
   module in a shared authenticated workspace containing the accepted editor
   and positivity modules; replay four confluence checks and export all nine
   roots using THIS module as the audit umbrella. If a parent fails, repair
   first diagnostic instead of accepting this candidate. Do not discard
   original graphs, unresolved human suppliers or prior parent branches.
   HANDOFF positivity/editor/integration/dependency/audit; no duplicate job. -/
