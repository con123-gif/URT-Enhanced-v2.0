import C2SquaredStarMinimal
import Lean

/-!
28 November 2026. URT live-dependency propagation candidate.
Source-matched, NOT compiled. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88 proves
nonvanishing directly by simp on the injective chain, before the
volume factorisation. LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05
uses the factorisation at the final C junction only for that nonvanishing.
Do not call that expensive theorem just to recover its first component.
This removes a direct proof edge only; heightLe_volume_ratio_sq still
uses the actual quantitative factorisation. No global deletion claim.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm

lemma Data.urt_chain_volume_ne_zero {P} (D : Data P) (ϑ : D.MFoldTwist) :
    D.𝔷 ϑ ≠ 0 := by
  simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]

lemma Data.urt_direct_nonzero_integral_forms_long {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := c2_exists_isFitFamily D
  have Z (ϑ : D.MFoldTwist) := D.urt_chain_volume_ne_zero ϑ
  have formula : 0 ≤ 2 * (V + _ + _) + _ :=
    c2_heightLe_nonneg_arch
      ((((heightLe_volume_rows i hn I hV o).pow 2).mul
        (heightLe_volume_ratio_sq o)).mono le_rfl (by simp [field]; simp [Z _]))
  linarith [(by gcongr; exact D.le_of_hasLogBound :
    D.rowDim * D.b ≤ D.rowDim * (D.logB * D.budget))]

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.integral_forms_long
  let b ← getConstInfo ``Data.urt_direct_nonzero_integral_forms_long
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "URT_NONZERO changed original complete statement"
  let some v := b.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.urt_chain_volume_ne_zero &&
    ds.contains ``Data.heightLe_volume_ratio_sq &&
    ds.contains ``Data.heightLe_volume_rows &&
    ds.contains ``c2_exists_isFitFamily &&
    !ds.contains ``Data.volume_iota_eq_prod_liftVolume do
    throwError "URT_NONZERO direct supplier guard failed"
  for n in #[``Data.urt_chain_volume_ne_zero,``Data.urt_direct_nonzero_integral_forms_long] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "URT_NONZERO unexpected axiom {n}"
  logInfo "URT_NONZERO_GUARDS_OK"

#print axioms Data.urt_chain_volume_ne_zero
#print axioms Data.urt_direct_nonzero_integral_forms_long

/- Resume in authenticated RUN109 environment. Compile and verify exact
type before transport to star. If reciprocal-height factorisation is
later independently bypassed, this direct junction no longer keeps its
old body alive for nonvanishing alone. Audit full reachability then.
Preserve verified RUN109 baseline. -/
