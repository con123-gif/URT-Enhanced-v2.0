import Run95A1A2RelativeJoin
import Run119ConfluentA2B4PairedC
import Lean

/-!
RUN96 kernel — 29 November 2026. PREPARED, NOT native replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a and five lightning checkpoints read.
Native baseline 46167991747 retained.

Actual B4 peer receipt 46226576105 PASS 29 Nov 05:14:55 UTC.
State union e9581f8c0de0e89a19b7f95d521507a008362ca1, masks f8acf92cea0971e755b5122e74722cf4184d20c2, audit-6 112e7238894afc7376f59534c8dc0c7a67bc92cd.
Executed independent JS receipt reconciliation: all seven root sizes
207825, 207835, 207845, 207837, 207847, 206956, 207906, 63 named guards, union 207973.
Baseline/terminal shared, removed, added = 207778, 47, 128.
Four corrupt controls rejected (histogram count, family mask, bodyMissing,
nonstandard axiom). Terminal 207906 declarations, 8758341 edges, zero missing,
bodyMissing, unresolved, nonstandard axioms, sorry or unsafe. This is
summary reconciliation, not fresh raw graph traversal or Lean execution.

Dynamic choice: following actual B4 PASS, backtrack from A1/A2-only endpoint
because it leaves out verified B4. RUN95 A1/A2 is prepared; peer RUN120
nine-root confluence queued (74f73a9f), status.json not found this run.
Use one common family, one star and three downstream transports. The family
substitutions at the common A2 family are on distinct constant names with
destinations disjoint from sources. They commute on each expression leaf
with universe instances preserved, hence on the complete expression by
structural recursion. The two parent stars use the SAME q, S, y, delta,
theta and signed-height witnesses, with different proof-only supplier
names. The five merge checks below require actual exact expression equality
after transport, not merely identical constant sets. Full statement, kernel,
axiom and terminal graph checks remain necessary. No new premises.
Executed 10 unique source-anchor checks and 10 removed-anchor controls.
RUN95 3e58d126679e567f3dcd3e1c2ca0c77e36468aaa, RUN126 33d5275cdf302b991f81df751e6b3df68448356e, RUN119 5299c281047529c102906b5db42687943214a31d, RUN114 290245342d3525061a31c27c17f536f709be5a4a.
Old B4 rank remains through C comparison forms; peer 77d1a648 handles that
separately. Preserve Fourier, marked simultaneous integrality and both
signed heights. No new rh_scan/prune/reduce/auto/frontier execution.
No general O(N) proof discovery or global retirement. Human RH remains OPEN.

RESUME HERE: inspect actual peer RUN120 nine-root receipt first. If accepted,
append Run90Jet, Run92Transport, Run94Family stages from RUN94_A1_FAMILY_REPLAY.py
to its authenticated shared stage list; then Run95A1A2RelativeJoin (guard
RUN95_A1_A2_RELATIVE_GUARDS_OK) and this module KernelRun96All (guard
KERNEL_RUN96_ALL_ROOTS_OK). Preserve all nine parent roots, add RUN94 family,
RUN95 endpoint and RUN96 endpoint (twelve roots). Remove replaced names
from REQUIRED, observe masks instead of assuming absence; require new short,
A1 index, B4 enough/rank, paired relative C, new family and terminal chain.
Check no original RH shortcut, standard axioms, no missing/bodyMissing,
constructor-inclusive root closure, parent counts and exact original type.
No competing cold replay: if RUN120 fails repair actual parent first.
Handoff integration, acceleration, positivity, editor, dependency/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def kernelRun96Replace (orig : Expr) (pairs : Array (Name × Name)) : Expr :=
  orig.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none

open Lean in
private def kernelRun96CheckPairs (old : Name) (pairs : Array (Name × Name)) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "KERNEL_RUN96 expected theorem {old}"
  let before := orig.value.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams &&
        before.contains a && !before.contains b &&
        !orig.type.getUsedConstants.contains a do
      throwError "KERNEL_RUN96 invalid proof-only transport {old} {a}"

open Lean in
private def kernelRun96Merge (left right fresh : Name)
    (lp rp : Array (Name × Name)) : Elab.Command.CommandElabM Unit := do
  kernelRun96CheckPairs left lp
  kernelRun96CheckPairs right rp
  let .thmInfo a ← getConstInfo left | throwError "KERNEL_RUN96 missing left theorem"
  let .thmInfo b ← getConstInfo right | throwError "KERNEL_RUN96 missing right theorem"
  let x := kernelRun96Replace a.value lp
  let y := kernelRun96Replace b.value rp
  unless a.type == b.type && a.levelParams == b.levelParams && x == y do
    throwError "KERNEL_RUN96 parent routes disagree at {fresh}"
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := a.levelParams, type := a.type, value := x })
  let .thmInfo checked ← getConstInfo fresh | throwError "KERNEL_RUN96 missing checked theorem"
  let got := checked.value.getUsedConstants
  let expected := x.getUsedConstants
  unless checked.type == a.type && checked.levelParams == a.levelParams &&
      checked.value == x &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      (lp ++ rp).all (fun p => !got.contains p.1 && got.contains p.2) do
    throwError "KERNEL_RUN96 unexpected proof or type delta {fresh}"
  let ax ← collectAxioms fresh
  unless ax.all (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "KERNEL_RUN96 nonstandard axiom {fresh}"
  logInfo m!"KERNEL_RUN96_CONFLUENT_EDGE|{fresh}"

open Lean in
run_cmd do
  kernelRun96Merge `Data.run126_a2_b4_family `Data.kernelRun95_joint_family
    `Data.kernelRun96_all_family
    #[(`Data.run111_short_forms, `Data.kernelRun95_joint_short_forms)]
    #[(`Data.enough_forms, `Data.enough_forms_run122)]
  kernelRun96Merge `run119_a2_b4_paired_relative_star `kernelRun95_joint_star
    `kernelRun96_all_star
    #[(`Data.run126_a2_b4_family, `Data.kernelRun96_all_family)]
    #[(`Data.kernelRun95_joint_family, `Data.kernelRun96_all_family), (`Data.finrank_rows_ne_zero, `Data.finrank_rows_ne_zero_run122), (`Data.dep96_relative_C, `Data.editor128_paired_relative_C)]
  kernelRun96Merge `run119_a2_b4_paired_relative_primeError `kernelRun95_joint_primeError
    `kernelRun96_all_primeError
    #[(`run119_a2_b4_paired_relative_star, `kernelRun96_all_star)]
    #[(`kernelRun95_joint_star, `kernelRun96_all_star)]
  kernelRun96Merge `run119_a2_b4_paired_relative_right_half `kernelRun95_joint_right_half
    `kernelRun96_all_right_half
    #[(`run119_a2_b4_paired_relative_primeError, `kernelRun96_all_primeError)]
    #[(`kernelRun95_joint_primeError, `kernelRun96_all_primeError)]
  kernelRun96Merge `run119_a2_b4_paired_relative_zeta_line `kernelRun95_joint_zeta_line
    `kernelRun96_all_zeta_line
    #[(`run119_a2_b4_paired_relative_right_half, `kernelRun96_all_right_half)]
    #[(`kernelRun95_joint_right_half, `kernelRun96_all_right_half)]
  for (n, required) in #[
    (`Data.kernelRun95_joint_short_forms, #[`Data.kernelRun91_exists_indexDvd_Bmu_divisible, `Data.run111_span_short_ramifiedColumns]),
    (`Data.kernelRun96_all_family, #[`Data.kernelRun95_joint_short_forms, `Data.enough_forms_run122]),
    (`kernelRun96_all_star, #[`Data.kernelRun96_all_family, `Data.finrank_rows_ne_zero_run122, `Data.editor128_paired_relative_C])] do
    let .thmInfo info ← getConstInfo n | throwError "KERNEL_RUN96 missing supplier {n}"
    unless required.all (fun x => info.value.getUsedConstants.contains x) do
      throwError "KERNEL_RUN96 missing dependency {n}"
  let a ← getConstInfo `urt_native_zeta_line
  let b ← getConstInfo `kernelRun96_all_zeta_line
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "KERNEL_RUN96 changed baseline terminal type"
  for n in #[`urt_native_zeta_line,
      `urt_finite_nonzero_zeta_line,
      `run114_a2_zeta_line,
      `dep96_relative_zeta_line,
      `run116_a2_relative_zeta_line,
      `run124_b4_squared_star,
      `run126_a2_b4_relative_zeta_line,
      `editor128_paired_relative_zeta_line,
      `run119_a2_b4_paired_relative_zeta_line,
      `Data.kernelRun94_exists_family_covolumeSq_le,
      `kernelRun95_joint_zeta_line,
      `kernelRun96_all_zeta_line] do
    let .thmInfo _ ← getConstInfo n | throwError "KERNEL_RUN96 invisible root {n}"
    let ax ← collectAxioms n
    unless ax.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "KERNEL_RUN96 bad axiom {n}"
  logInfo "KERNEL_RUN96_ALL_ROOTS_OK"

#print axioms Data.kernelRun96_all_family
#print axioms kernelRun96_all_star
#print axioms kernelRun96_all_primeError
#print axioms kernelRun96_all_right_half
#print axioms kernelRun96_all_zeta_line
