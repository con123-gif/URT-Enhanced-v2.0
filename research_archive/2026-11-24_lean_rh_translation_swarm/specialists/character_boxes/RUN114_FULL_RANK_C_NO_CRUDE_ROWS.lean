import New.Endgame.LongForms
import Lean

/-!
28 November 2026 — character-boxes RUN114. Human deduction / source-matched
Lean candidate, NOT compiled. Credit Alpöge, Sernau, Claude and collaborators.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Mission, live spine, ledger and all five linked URT checkpoints read.
Retain run 46167991747: independently retrieved six_root_comparison.json
at state commit 8cf590a71ded71a5ebd00fbdea29d6fa45c39427, all 25 entries true;
it retains the actual old row-height and reciprocal-ratio suppliers.
RUN110 direct-nonzero state receipt and joint state receipt returned 404
at inspection (not a failed compiler or a new pass). Do not duplicate jobs.

Dynamic local branches:
1. Direct nonzero only: peer 9d6a5ba4 measures zero terminal reachability
   saving when only that direct edge is cut; prepared replay already queued.
   Defer further isolated factorisation work.
2. Exact completion RUN95: if n<d, the actual matrix has auxiliary
   completion block gamma I and cost (d-n)U. Merely setting d-n=0 in the
   final bound does NOT remove the call to crude_rows in the proof term.
3. Peer dc55e8a7 gives a new conditional full-rank A-to-C route. Recompute
   resistance in its EXACT context n=d: no extra rows are necessary.
   Reuse the native one_determinant theorem with k=0, gamma=1, g=0;
   use the IndexLe matrix alone, without the auxiliary block. This
   removes the local proof dependency on crude_rows, completion,
   CostsSquares and gamma selection, while retaining the original
   integral pairing and all-conjugate Gram bound.
4. After this simplification, the remaining mathematical obstruction is
   full orbit span and the uniform local index for the SAME global y.
   Do not merge this context with general near-rank C, or assume the
   generic complex rank implies integral orbit quotient control (peer
   counterexample). Keep both routes; do not delete any global dependency.
   The row-height conclusion now has budget V+2delta, so no rank loss.

Pinned actual sources inspected:
New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05
  Data.heightLe_volume_rows, Data.integral_forms_long
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
  Data.IndexLe (exists e, every finite sum <= delta, every place/twist
  coprime to ell has recombination matrix over embValRing)
New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6
  one_determinant (alpha + 2 delta + k g)
New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518
  HeightLe.of_le, pow, mul, mono, nonneg
Lib/Adelic/CuspForms/LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896
  norm_map_det_gram_le, norm_inner_le_one
New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88
  direct nonvanishing via injectivity and definition of 𝔷.

Human derivation: n=d and i imply y is a basis. At each ell, fit family
ensures the coprimality needed for BOTH j and j∘conj. The two matrices
from IndexLe have determinant norms >= exp(-e_ell). Pair their integral
lifts; the pairing is integral by the original trivial-class-stabilizer
argument, so the determinant of the paired Gram matrix has norm <=1.
Taking determinants gives |j(G_theta)| <= exp(2e_ell).
The fixed nonzero G_1 is the global HeightLe witness; all its conjugates
have norm <=exp(V) by norm_map_det_gram_le. Since a full basis is used,
G_theta/G_1 = 𝔷(theta)/𝔷(1); basis determinant factors cancel exactly.
Thus HeightLe(V+2delta,r). The SAME fit family supplies the original
HeightLe(2d(2L-H),r^-2). Multiply the first squared by the second and
use the product formula: 0 <= 2(V+2delta)+2d(2L-H).
Hence d(H-2L) <= V+2delta. No sign restrictions on H,V,delta.
With V=d(H-mR+L), d>0, delta<=c*d*B, this gives mR<=3L+2cB.
The final logarithmic scale envelope is an explicit retained premise.

Scope: conditional full-rank C only; original native near-rank C is not
replaced. The actual native A only provides index per selected translate;
the stronger full rank amortized index is NOT established for actual D.
The reciprocal ratio, fit-family, all-conjugate Gram and class-aut
suppliers stay live. No native compilation, rh_scan/prune/reduce/auto/
frontier or recursive dependency graph execution claimed on this turn.
The checks below are prepared native guards, NOT executed.
RESUME HERE: compile this standalone candidate in the retained authenticated
compact workspace and graph-audit the full-rank row-height/C roots against
the existing native C; if accepted, hand the exact full-rank interface to
integration for the marked Smith-flag orbit-index supplier, preserving the
general near-rank branch. No cold rebuild. No RH closure.
HANDOFF: integration / theta / kernel / audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm

lemma Data.run114_full_rank_row_height {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y) (hn : D.rowDim = n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
    {θ} (o : D.IsFitFamily θ) :
    HeightLe (V + 2 * δ) fun ι ↦ D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by
  obtain ⟨e, he, hindex⟩ := I
  have hg : HeightLe 0 (fun _ : PrimePadicIso ↦
      ((‖(1 : ℂ)‖ ^ 2 : ℝ) : ℂ)⁻¹) := by
    apply HeightLe.of_le (e := fun _ ↦ 0)
    · simp
    · simp
  have h := one_determinant D.Θ (by simp) i (by simpa using hn)
    (fun _ ↦ norm_map_det_gram_le hV) (by simp) hg he
    (fun _ j ↦ (integralForms ⟨j⟩).carrier) 0
    (fun ι j _ a _ b ↦ by
      simpa using (norm_inner_le_one _ _ ⟨j⟩
        (fun g ↦ by erw [D.classAut_eq_bot_of_le_chosenLevel
          (Subgroup.map_mono fun _ h ↦
            funext fun _ ↦ (h (.inl _) ⟨⟩).2) (by bound [D.card_Y_le .refl])]) a b :))
    (fun ι j ↦ by
      obtain ⟨u, hu, hm⟩ := hindex _ ⟨j⟩ _ (o.1 ι)
      refine ⟨(algebraMap embValRing ℂ).mapMatrix u, ?_, ?_⟩
      · simpa [← RingHom.map_det, -RingHom.mapMatrix_apply] using hu
      · simpa [← LinearMap.map_sum, ← LinearMap.map_smul] using hm)
  simpa [Data.𝔷] using h

lemma Data.run114_full_rank_C {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y) (hn : D.rowDim = n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 2 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := exists_isFitFamily D
  have Z (ϑ : D.MFoldTwist) : D.𝔷 ϑ ≠ 0 := by
    simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]
  have h : 0 ≤ 2 * (V + 2 * δ) +
      2 * D.rowDim * (2 * (D.logB * D.budget) - D.mainHeight) :=
    ((((Data.run114_full_rank_row_height i hn I hV o).pow 2).mul
      (heightLe_volume_ratio_sq o)).mono le_rfl (by simp [field]; simp [Z _])).nonneg
  linarith only [h]

lemma Data.run114_full_rank_star {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ c : ℝ}
    (i : LinearIndependent ℂ y) (hn : D.rowDim = n)
    (hd : 0 < (D.rowDim : ℝ)) (I : D.IndexLe y δ)
    (hδ : δ ≤ c * D.rowDim * D.budget)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
      exp (D.rowDim * (D.mainHeight - D.m * D.remainder + D.logB * D.budget)))
    (hscale : 3 * (D.logB * D.budget) + 2 * c * D.budget ≤ D.logB ^ 2 * D.budget) :
    D.m * D.remainder ≤ D.logB ^ 2 * D.budget := by
  have hC := Data.run114_full_rank_C i hn I hV
  have h : (D.rowDim : ℝ) * (D.m * D.remainder) ≤
      D.rowDim * (3 * (D.logB * D.budget) + 2 * c * D.budget) := by
    nlinarith only [hC, hδ]
  exact ((mul_le_mul_left hd).mp h).trans hscale

open Lean in
run_cmd do
  for nm in #[``Data.run114_full_rank_row_height,``Data.run114_full_rank_C,
      ``Data.run114_full_rank_star] do
    let info ← getConstInfo nm
    let some v := info.value? (allowOpaque := true) | throwError "RUN114 missing proof"
    let ds := v.getUsedConstants
    for forbidden in #[``Data.crude_rows,``exists_extend_basis_of_span_eq_top,
        ``Data.heightLe_volume_rows,``Data.integral_forms_long,``sorryAx] do
      if ds.contains forbidden then
        throwError "RUN114 unwanted direct dependency {forbidden}"
    if nm == ``Data.run114_full_rank_row_height && !ds.contains ``one_determinant then
      throwError "RUN114 missing determinant"
    if nm == ``Data.run114_full_rank_C &&
        !(ds.contains ``Data.run114_full_rank_row_height &&
          ds.contains ``Data.heightLe_volume_ratio_sq) then
      throwError "RUN114 missing signed suppliers"
    if nm == ``Data.run114_full_rank_star && !ds.contains ``Data.run114_full_rank_C then
      throwError "RUN114 missing full-rank C"
    let axs ← collectAxioms nm
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN114 unexpected axiom {nm}"
  logInfo "RUN114_FULL_RANK_C_GUARDS_OK"

#print axioms Data.run114_full_rank_row_height
#print axioms Data.run114_full_rank_C
#print axioms Data.run114_full_rank_star
