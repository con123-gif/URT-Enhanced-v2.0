import IntegrationBothEnergyStar
import C2RowFitJoin
import EditorDirCostLeaf
import Lean

/-!
# Editor — join normalized C and sign at the same A/B family
28 November 2026. SOURCE-MATCHED human derivation; PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF/EXPANSION read; peer 0476c663 (fixed-class failure
mass), a94c86d6 (weighted exact quartic cost), b9c36e09 (weighted sieve),
7887fae5 (normalized C row/fit join) inspected. No competing prime
endpoint, convex sieve, or fit-witness derivation.

Source New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05:
Data.exists_family_covolumeSq_le returns SAME D, n, y, independence, near
rank, index and all-conjugate bound. Source New/Main.lean
198ed5bf26aa294898931e0649bc2b88f1389f65 (not imported).
Input blobs: editor height df8004136c1140907f6f15372cc3b256544e9a70, joined family 26a1965f8ef58960b7045fcc32ab65f795a9d22b,
normalized C row/fit join f5f18867d3a2625ac09f8710d26a86fe19939055, isolated sign runner f8f8683b641fd94d6660ad9b23ef3d2b71388abf.
Prior integration a990894e independently derived H>0 by the
von Mangoldt divisor sum; 440d4d62 gives the 7L scalar consequence with
ordinary C. Do not claim the sign itself as a new result.

The existing signed common star 1e116310 uses C with 3L. RUN101
uses C with L, but its scalar star still uses the crude height norm.
This is the precise alternate junction of these two routes, using
the same joined both-energy A/B family and RUN101's strengthened C
with its actual row and fit suppliers. Let H=mainHeight, S=mR,
L=logB*budget, d=rowDim, J=10 log(1+b²)*budget. The isolated sign
leaf gives H>=0. Actual C gives
  d(H-L) <= n(H-S+L)+2delta.
Cancel exactly BEFORE taking norms:
  n(S-L) <= d L + 2delta - (d-n)H <= d(L+J).
Since n>=d/2 and L+J>=0, this gives
  S <= 3L + 2J = 3L+20 log(1+b²)*budget <= logB²*budget.
The old sign-only bound with ordinary C was 7L+2J; RUN101's
crude-height star contains 4x^99. This candidate removes both
at once at the FINAL scalar caller. Near-full rank remains
mandatory for C; half rank is used only AFTER C. No assumption
of positive remainder, no independent choice of rows or Data.
The tightened C route is an ALTERNATIVE to RUN87's determinant
route; do not claim that its transitive determinant suppliers are
identical or absent. Compare both complete graphs before choosing.
This is a supplier assembly, not a new proof of the geometric inputs.

Actual connector checks: seven source anchors in four fetched blobs
and the original family statement read. State branch dircost status
and editor_dircost_receipt both returned 404: no verdict. Independently
inspected B3 shell actual receipt ced03da74831bbc7ae37622698002e8dcedb03cd,
run 46092592569: shell_compile returncode 0, graph returncode 0,
four original/replacement roots, standard axioms only, 73765 union nodes,
2088097 edges, zero missing, all 14 guards true. This is a local shell
replacement, not B3 or star closure. Earlier generic status tail is not
the authoritative requested-shell result. Existing five-caller job
a12acead is already queued; do not duplicate. No new native Lean or
rh_scan/prune/reduce/auto/frontier or new graph run for THIS module.
Original and reduced graphs and pending obligations preserved.

RESUME HERE: after actual acceptance of EditorDirCostLeaf,
IntegrationBothEnergyStar and C2RowFitJoin (independent prerequisite
receipts required), compile this module as EditorNormalizedSignedStar
in the retained compact workspace; audit its original-statement
bridge, standard axioms and old/new constructor-inclusive graphs.
Inspect first actual diagnostic rather than duplicate a cold build.
In particular compare transitive determinant-line and fit-family
supplier paths against EditorSignedBothEnergyStar before choosing it
in the live spine. Do not import rejected C1 or polar mean objects.
No RH closure, no root retirement. HANDOFF integration/kernel/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open DirichletCharacter Filter Data Parameters ZMod Module Real Finset Submodule

lemma editor_normalized_signed_star_bound {P} {D : Data P} :
    D.m * D.remainder ≤ 3 * (D.logB * D.budget) +
      20 * log (1 + D.b ^ 2) * D.budget :=
  D.integration_both_family.elim fun n ⟨y,i,big,⟨δ,index,I⟩,short⟩ ↦ by
  have d0 : (0 : ℝ) < D.rowDim := mod_cast D.integration_both_rows.pos
  set d := (D.rowDim : ℝ)
  set L := D.logB * D.budget
  set J := 10 * log (1 + D.b ^ 2) * D.budget
  have hn : (n : ℝ) ≤ d := mod_cast Fintype.card_fin n ▸ i.fintype_card_le_finrank
  have hb2 : 0 < D.b ^ 2 := HasLogBound.pos D
  have half : d/2 ≤ (n : ℝ) := by
    have q : 4 / D.b ^ 2 ≤ (1/2 : ℝ) := (div_le_iff₀ hb2).2 (by
      linarith [show (8 : ℝ) ≤ D.b ^ 2 from D.le_of_hasLogBound])
    linarith [mul_le_mul_of_nonneg_right q d0.le]
  have n0 : (0 : ℝ) < n := by linarith
  have hH : 0 ≤ D.mainHeight := by
    unfold Data.mainHeight
    exact mul_nonneg (by positivity) D.editor_dirCost_nonneg
  have hgap := mul_nonneg (sub_nonneg.mpr hn) hH
  have L0 : 0 ≤ L := (HasLogBound.pos D).le
  have J0 : 0 ≤ J := by
    have hlog : 0 ≤ log (1 + D.b ^ 2) := Real.log_nonneg (by linarith [sq_nonneg D.b])
    have hbud : 0 ≤ D.budget := (HasLogBound.pos D).le
    exact mul_nonneg (mul_nonneg (by norm_num) hlog) hbud
  have hlong : d * (D.mainHeight - L) ≤
      (n : ℝ) * (D.mainHeight - D.m * D.remainder + L) + 2 * δ :=
    Data.run101_joined_near_rank i big I short
  have hindex : 2 * δ ≤ d * J := by
    dsimp [d,J]
    nlinarith only [index]
  have hbound : (n : ℝ) * (D.m * D.remainder - L) ≤ d * (L + J) := by
    nlinarith only [hlong,hgap,hindex]
  have hmul := mul_le_mul_of_nonneg_right half (add_nonneg L0 J0)
  have hfinal : D.m * D.remainder ≤ 3 * L + 2 * J := by
    apply le_of_mul_le_mul_left _ n0
    nlinarith only [hbound,hmul]
  calc
    _ ≤ 3 * L + 2 * J := hfinal
    _ = _ := by dsimp [L,J]; ring

lemma editor_normalized_signed_star {P} {D : Data P} :
    D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
  editor_normalized_signed_star_bound.trans D.le_of_hasLogBound

open Lean in
run_cmd do
  let fresh := ``editor_normalized_signed_star_bound
  let .thmInfo i ← getConstInfo fresh | throwError "missing normalized signed bound"
  let deps := i.value.getUsedConstants
  for req in #[``Data.integration_both_family,``Data.integration_both_rows,
    ``Data.run101_joined_near_rank,``Data.editor_dirCost_nonneg] do
    unless deps.contains req do
      throwError "EDITOR_NORMALIZED_SIGNED missing direct supplier {req}"
  for old in #[``Data.abs_mainHeight_add_remainder_le,``Data.integral_forms_long,
    ``Data.exists_family_covolumeSq_le,``run101_joined_star,
    ``integration_both_energy_star] do
    if deps.contains old then throwError "EDITOR_NORMALIZED_SIGNED stale direct supplier {old}"
  let orig ← getConstInfo ``run100_original_star_control
  let out ← getConstInfo ``editor_normalized_signed_star
  let eq ← Elab.Command.liftTermElabM do Meta.isDefEq orig.type out.type
  unless eq && orig.levelParams == out.levelParams do
    throwError "EDITOR_NORMALIZED_SIGNED changed native full star statement"
  for n in #[fresh,``editor_normalized_signed_star] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "EDITOR_NORMALIZED_SIGNED unexpected axiom {n}"
  logInfo "EDITOR_NORMALIZED_SIGNED_OK"

#print axioms editor_normalized_signed_star_bound
#print axioms editor_normalized_signed_star
