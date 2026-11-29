import Dep94DirectRelativeChainHeight
import Lean

/-!
RUN100 dependency lane, 29 November 2026. Candidate PREPARED, not replayed.
Credit Alpöge, Sernau, Claude and collaborators. Compact source
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Parent source RUN99 blob cfc2dad2f9f41f893978b17cd0ee98986d67ff54; retain its full derivation and tests.
Actual RUN99 run 46200642117, state status blob 943792ed4636f27b411304bc9b0d3407689ada3c;
Dep95 log e7f765b5df61e066e0e46b98374e3113f1cd4d06:
line 158 unknown Data.Twist.levelNorm; line 171 signed-power unit unsolved,
guard rejects sorryAx. Dep94 standard axioms and guards re-confirmed
(log 8ae423eb5b111f7df37844c23cbdaeed8664a90f; identical checked object
9b0cd295d9a43ed2abc42ccb4e888cf08868afb1a6705ccd5c09538246940a2e).
No terminal graph from this run. Do not mark Dep95 passed.
Dynamic branches: (1) remove fit premise: rejected (local norm not one at
dividing primes); (2) expand integer exponent via cases: avoid extra
arithmetic; (3) inspect actual type and use group-with-zero map_zpow₀.
After first diagnosis, exact definition confirmed at New/Seesaw/IndexTypes.lean
blob 10e0416c5d653fedde38fcd6bf895a2127a3e1a0:195, Data.TameChar.levelNorm,
product over Q. Identity twist has empty Q by twist_one_spec. Merge with
same θ,ι,d,l,κ,K,q,Z; no changed statement or premise. Norm_zpow is
explicitly proved by map_zpow₀ in pinned Mathlib/Analysis/Normed/Field/Basic.lean
blob b6352ad10ddbbf4b3b3d4e49e2024113dfe4aab1. 
The actual log marks map_zpow, norm_zpow, hunit unused in attempted simp.
Use signed-power map law before norm, then unit hunit and one-power laws.
Human identity: |ι(((N^l)^d)^(-1))^2|=|ι(N)|^(-2ld)=1
(with outer square interpreted on the field element before norm).
No need for extra nonzero hypothesis: unit norm already implies nonzero.
No new scalar model tests. Three unique source anchors replaced, original
statement and direct/axiom guard preserved verbatim (checked by connector).
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and five URT checkpoints read.
Peer HEAD 9c8e0e9ee522f1b6676be62a3bb03956f36f1602 concerns A1 jet split, not this repair.
No native Lean locally; no rh_scan/prune/reduce/auto or graph deletion.
RESUME HERE: inspect state compute/rh-compact-relative-terminal-zpow-repair-20261129/status.json
and actual Dep95 log; on pass continue Dep96 and six-root comparison,
otherwise repair first native diagnostic. HANDOFF integration/kernel/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fintype LinearMap Module Real Submodule LevelPlaces.LevelForm

lemma dep95_ratio_cancel {a b q n u v z w : ℂ} {d : ℕ}
    (hz : z = (a*q)^d*u) (hw : w = (b*q*n)^d*v) (hw0 : w ≠ 0) :
    z^2/w^2 = ((n^d)⁻¹)^2 * ((u/v)^2 * ((a/b)^2)^d) := by
  have h : (b*q*n)^d*v ≠ 0 := by simpa only [← hw] using hw0
  have hb : b^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hq : q^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hn : n^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hv : v ≠ 0 := by intro e; apply h; simp [e]
  have hr : z/w = (n^d)⁻¹ * (u/v) * (a/b)^d := by
    rw [hz,hw,div_pow]
    simp only [mul_pow]
    field_simp [hb,hq,hn,hv] <;> ring
  rw [← div_pow,hr]
  simp only [mul_pow]
  rw [pow_right_comm (a/b) d 2]
  ring

lemma Data.dep95_heightLe_volume_ratio_sq {P} {D : Data P}
    {θ} (o : D.IsFitFamily θ) : HeightLe (2 * D.rowDim *
  (2 * (D.logB * D.budget) - D.mainHeight)) fun ι ↦ D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2 := by
  obtain ⟨κ,K,q,l,Z⟩ := D.dep94_split_volume_factor
  have lifts : HeightLe (D.rowDim * (D.logB * D.budget - D.mainHeight))
      (∏ j ∈ Icc 1 D.m, fun ι ↦ D.liftVolume 1 j / D.liftVolume (θ ι) j) :=
    (HeightLe.prod fun j h ↦ by exact heightLe_liftVolume_ratio o ⟨j, mem_Icc.1 h⟩).mono
      (by simp [mainHeight]; field_simp [(HasLogBound.pos D).ne']; rfl) fun _ ↦ le_rfl
  have consts : HeightLe (2 * (D.logB * D.budget))
      (fun ι ↦ (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹) :=
    (K θ o).mono (by simpa using D.le_of_hasLogBound) (by
       intro ι
       simp only [Complex.ofReal_pow] <;> exact le_rfl)
  refine ((lifts.pow 2).mul (consts.pow D.rowDim)).mono (by grind) ?_
  intro ι
  have h0 : D.𝔷 1 =
      ((‖κ 1‖ : ℂ) * (‖q‖ : ℂ))^D.rowDim * ∏ j ∈ Icc 1 D.m, D.liftVolume 1 j := by
    simpa [norm_mul,norm_zpow,Data.card_𝔪,Nat.card_eq_fintype_card,
      twist_one_spec,Data.TameChar.levelNorm,-Nat.cast_prod] using (Z 1).2
  have h1 : D.𝔷 (θ ι) =
      ((‖κ (θ ι)‖ : ℂ) * (‖q‖ : ℂ) * ((θ ι).levelNorm : ℂ)^l)^D.rowDim *
        ∏ j ∈ Icc 1 D.m, D.liftVolume (θ ι) j := by
    simpa [norm_mul,norm_zpow,Data.card_𝔪,Nat.card_eq_fintype_card,
      -Nat.cast_prod,mul_assoc] using (Z (θ ι)).2
  have hr := dep95_ratio_cancel h0 h1 (Z (θ ι)).1
  have hk : ((‖κ 1‖ : ℂ) / (‖κ (θ ι)‖ : ℂ))^2 =
      (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹ := by
    simp [norm_div, div_pow, inv_div]
  have hunit : ‖ι.2 ((θ ι).levelNorm : ℂ)‖ = 1 := by
    simp [(o.1 ι).norm_natCast_eq_one,-Nat.cast_prod]
  -- Map the signed power with the group-with-zero hom law, not map_zpow.
  have hu : ‖ι.2 (((((θ ι).levelNorm : ℂ) ^ l) ^ D.rowDim)⁻¹ ^ 2)‖ = 1 := by
    simp only [map_pow,map_inv₀,map_zpow₀,norm_pow,norm_zpow,norm_inv,
      hunit,one_zpow,one_pow,inv_one]
  rw [hr,hk,map_mul,norm_mul,hu,one_mul]
  simp [map_mul,map_pow,map_zpow₀,map_inv₀,norm_mul,norm_pow,norm_zpow,norm_inv,
    Finset.prod_div_distrib,-Nat.cast_prod]

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.heightLe_volume_ratio_sq
  let b ← getConstInfo ``Data.dep95_heightLe_volume_ratio_sq
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "DEP95 original type changed"
  let some v := b.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.dep94_split_volume_factor &&
      ds.contains ``dep95_ratio_cancel && ds.contains ``Data.heightLe_liftVolume_ratio &&
      !ds.contains ``Data.heightLe_volume_ratio_sq &&
      !ds.contains ``Data.volume_iota_eq_prod_liftVolume &&
      !ds.contains ``Data.dep94_relative_height_consumer &&
      !ds.contains ``Data.IsFitFamily.heightLe_of_eq_zpow_mul do
    throwError "DEP95 direct supplier guard failed"
  for n in #[``dep95_ratio_cancel,``Data.dep95_heightLe_volume_ratio_sq] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "DEP95 unexpected axiom {n}"
  logInfo "DEP95_DIRECT_GUARDS_OK"

#print axioms dep95_ratio_cancel
#print axioms Data.dep95_heightLe_volume_ratio_sq
