import New.Columns.SizeEstimates
import New.Seesaw.IndexTypes
import New.Endgame.PrimeError
import Lean

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Nat ArithmeticFunction Finset NeZero NumberField Real Space Subgroup
open vonMangoldt

lemma Data.editor_primeSum_harmonic_le {P} (D : Data P) (σ : D.Φ)
    {y : ℝ} (hy0 : 0 ≤ y) (hy : y ≤ D.a) :
    D.primeSum y σ ≤ y * D.logB := by
  have hx0 : 0 < D.x₁ := HasLogBound.pos D
  have hx1 : 1 ≤ D.x₁ := D.le_of_hasLogBound
  have hU : 0 ≤ D.logX₁ := (HasLogBound.pos D).le
  have hcut : ⌊D.x₁⌋₊ ≤ D.a := by
    exact Nat.floor_le_of_le (D.le_of_hasLogBound : D.x₁ ≤ D.a)
  have hs : Icc 1 ⌊D.x₁⌋₊ ⊆ Icc 1 D.a :=
    fun k hk ↦ mem_Icc.mpr ⟨(mem_Icc.mp hk).1,(mem_Icc.mp hk).2.trans hcut⟩
  have hrestrict : D.primeSum y σ = ∑ ν ∈ Icc 1 ⌊D.x₁⌋₊,
      lambdaClass P.d 1 ν *
        (y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ))⁺ := by
    rw [Data.primeSum]
    symm
    apply Finset.sum_subset hs
    intro ν hv hnot
    have hv1 := (mem_Icc.mp hv).1
    have hvx : D.x₁ < (ν : ℝ) := lt_of_not_ge fun h ↦
      hnot (mem_Icc.mpr ⟨hv1,(Nat.le_floor_iff hx0.le).2 h⟩)
    have hdiv : y / ν ≤ D.a / D.x₁ := calc
      _ ≤ y / D.x₁ := div_le_div_of_nonneg_left hy0 hx0 hvx.le
      _ ≤ _ := div_le_div_of_nonneg_right hy hx0.le
    have hz : y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ) ≤ 0 :=
      sub_nonpos.mpr (hdiv.trans (D.nominalWeight_mem_Icc _).1)
    rw [posPart_of_nonpos hz,mul_zero]
  have hλ (ν : ℕ) : lambdaClass P.d 1 ν ≤ 2 * Real.log ν := by
    simp [lambdaClass, chiK, Set.indicator, quadraticCharFun, sub_ite]
    grind [vonMangoldt_nonneg, vonMangoldt_le_log]
  have hh : ∑ ν ∈ Icc 1 ⌊D.x₁⌋₊, (ν : ℝ)⁻¹ ≤ 1 + D.logX₁ := by
    simpa [harmonic_eq_sum_Icc] using harmonic_floor_le_one_add_log D.x₁ hx1
  have hscale : 2 * D.logX₁ * (1 + D.logX₁) ≤ D.logB :=
    D.le_of_hasLogBound
  calc
    D.primeSum y σ = _ := hrestrict
    _ ≤ ∑ ν ∈ Icc 1 ⌊D.x₁⌋₊, (2 * y * D.logX₁) * (ν : ℝ)⁻¹ := by
      apply Finset.sum_le_sum
      intro ν hv
      have hv0 : (0 : ℝ) < ν := by exact_mod_cast (mem_Icc.mp hv).1
      have hvx : (ν : ℝ) ≤ D.x₁ := (Nat.le_floor_iff hx0.le).1 (mem_Icc.mp hv).2
      have hl : Real.log (ν : ℝ) ≤ D.logX₁ := by
        simpa using Real.log_le_log hv0 hvx
      have hpos : (y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ))⁺ ≤ y / ν := by
        rw [posPart_def]
        exact max_le (sub_le_self _ (D.nominalWeight_nonneg _)) (div_nonneg hy0 hv0.le)
      calc
        _ ≤ lambdaClass P.d 1 ν * (y / ν) :=
          mul_le_mul_of_nonneg_left hpos (lambdaClass_nonneg_and_abs_le P.d 1 ν).1
        _ ≤ (2 * D.logX₁) * (y / ν) :=
          mul_le_mul_of_nonneg_right ((hλ ν).trans (by linarith)) (div_nonneg hy0 hv0.le)
        _ = _ := by ring
    _ = (2 * y * D.logX₁) * ∑ ν ∈ Icc 1 ⌊D.x₁⌋₊, (ν : ℝ)⁻¹ := by rw [Finset.mul_sum]
    _ ≤ (2 * y * D.logX₁) * (1 + D.logX₁) :=
      mul_le_mul_of_nonneg_left hh (by positivity)
    _ = y * (2 * D.logX₁ * (1 + D.logX₁)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hscale hy0

lemma Data.editor_dirCost_nonneg {P} (D : Data P) : 0 ≤ D.dirCost := by
  have hOmega : 0 < P.bigOmega D.s := HasLogBound.pos D
  have hg : (0 : ℝ) < D.gProd := HasLogBound.pos D
  have hB : 0 ≤ D.logB := (HasLogBound.pos D).le
  have hb : D.b ≤ (D.gProd : ℝ) / P.bigOmega D.s := D.le_of_hasLogBound
  have hlog : D.logB ≤ Real.log ((D.gProd : ℝ) / P.bigOmega D.s) :=
    (Real.le_log_iff_exp_le (div_pos hg hOmega)).2 hb
  have hnegative : Real.log (P.bigOmega D.s / (D.gProd : ℝ)) ≤ -D.logB := by
    rw [Real.log_div hg.ne' hOmega.ne'] at hlog
    rw [Real.log_div hOmega.ne' hg.ne']
    linarith
  have hcost : 0 ≤ D.dirCost := by
    unfold Data.dirCost
    apply Finset.sum_nonneg
    intro σ _
    have hy0 := D.nominalWeight_nonneg σ
    have hy : D.nominalWeight σ ≤ D.a := D.le_of_hasLogBound
    have hw := D.nominalWeight_le_w_sub 0 σ
    have hw' : D.nominalWeight σ ≤ D.w 0 σ := by
      linarith [show (0 : ℝ) ≤ D.h₂ by positivity]
    have hf : 0 ≤ Real.log (Nat.factorial (D.w 0 σ) : ℝ) :=
      Real.log_nonneg (by exact_mod_cast Nat.factorial_pos (D.w 0 σ))
    have hjet : D.nominalWeight σ * D.logB ≤ D.jetSize (D.w 0 σ) := by
      unfold Data.jetSize
      have h1 := mul_le_mul_of_nonneg_left hnegative (show (0 : ℝ) ≤ D.w 0 σ by positivity)
      have h2 := mul_le_mul_of_nonneg_right hw' hB
      linarith only [hf,h1,h2]
    exact sub_nonneg.mpr ((D.editor_primeSum_harmonic_le σ hy0 hy).trans hjet)
  exact hcost

#print axioms Data.editor_primeSum_harmonic_le
#print axioms Data.editor_dirCost_nonneg
open Lean in
run_cmd do
  for (n, req) in #[
    (``Data.editor_primeSum_harmonic_le,
      #[``harmonic_floor_le_one_add_log, ``Data.nominalWeight_mem_Icc]),
    (``Data.editor_dirCost_nonneg, #[``Data.editor_primeSum_harmonic_le])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "EDITOR_DIRCOST unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "missing proof {n}"
    unless req.all (fun k => v.getUsedConstants.contains k) do
      throwError "EDITOR_DIRCOST missing direct supplier {n}"
  logInfo "EDITOR_DIRCOST_LEAF_OK"
