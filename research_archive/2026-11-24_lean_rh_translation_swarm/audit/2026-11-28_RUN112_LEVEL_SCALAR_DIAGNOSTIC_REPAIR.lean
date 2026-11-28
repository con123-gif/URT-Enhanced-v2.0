import New.Seesaw.LiftCharacters
import Lean

/-!
# Scalar level-prime correction without class representatives or determinants
28 November 2026. PREPARED, not compiled.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
Original LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45.
ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33.
The scalar tail of the two-stage proof needs only this pointwise gauge
comparison. No class representative, weak approximation, determinant
index or integral orbit-rank lemma is needed for that scalar comparison.
The original prefix determinant estimate remains necessary.
-/
/-!
AUDIT RUN 11 — 28 November 2026. PARTIAL: exact source repair candidate,
NOT compiled. No terminal graph deletion, no new kernel PASS.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
506b7eff35b209c869626443c054e635c799a3d9; obligations
e517e448ae42f472c3aded1033299db1d18fba82; all five mandatory URT checkpoints read.
Baseline native endpoint 46167991747 preserved.
Input 478c61a953575c497ee5a241b1379c678118cc59 (integration original, commit 0c0961d58f8b919de119f1a24d5cde6bf072390f).
Actual failed run 46181377505, receipt 389a27850f40c69831ec61145bab6397e2834568;
log blob 175d475713a49947610d623bbeab6da2ba5325a5, errors at 58, 68, 75.
Tableau bound and Fourier move have only propext/Classical.choice/Quot.sound.
Gauge and both descendants contain sorryAx in failed run; reject them pending replay.

Dynamic search: original orbit-rank branch fadbb9cb remains conditional.
Peer hybrid 59fae0d3 uses relaxed prefix rank and scalar tail, lowering resistance
by avoiding the additional modular orbit-rank requirement. Peer 4a50baeebd
determinant-only C and 71da7390 weighted budget (binder repair 437acb0b) are
separate contexts. Reuse, do not redo. Pivot to this single failing gauge
supplier. Backtrack from global simp: actual goal at line 58 is product of
conditional powers. Convert the right-hand power to a product and use
factorwise cases. Line 68 is an elaboration issue, use typed intermediate.
Line 75 has scalar inside matrix action, not outside; use the native
weylGauge_smul law and norm_smul, with an explicit coordinate norm bound.
The two successfully checked helper statements and their proof bodies
remain unchanged. Both descendant lemmas and the five original statements
are unchanged. Only three proof-text substitutions.

Math proof: for each i, w_i = sum of selected nonnegative tableau weights
and 0 <= w_i <= E=f*a. Diagonal action gives |N^w_i z_i| <=1.
Since |N|<=1, |N^E z_i|=|N|^(E-w_i)|N^w_i z_i|<=1.
The gauge is the sup norm after matrix action, and scalar homogeneity
identifies the desired norm without changing the order of the action.
All original finite-set, place, vector and gauge assumptions retained.
This proves the scalar inequality conditional on the native diagonal
action and tableau bound; no claim of new arithmetic supplier beyond this.
Source compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, LiftCharacters
db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45, ClassReps
ae1cca5dba16666224c91ff6a90eaaec2e1e5b33 (weylGauge_smul).
Lean/lake not available locally. rh_scan/rh_prune/rh_reduce not executed;
no native proof term or terminal audit for this candidate. Exact bounded
integer regression executed in JS (not a Lean test): {"product":7200,"coordinates":46896,"negative":8}.
Reproduce JS body with node via function wrapper:
let product=0,coordinates=0,negative=0;
for(const p of [2n,3n,5n,7n]){
 for(let a=0;a<=4;a++)for(let u=0;u<=a;u++)for(let v=0;v<=a;v++)for(let w=0;w<=a;w++)for(let mask=0;mask<8;mask++){
  const ws=[u,v,w], selected=ws.map((x,j)=>(mask&(1<<j))?x:0), W=selected.reduce((a,b)=>a+b,0), E=3*a;
  const lhs=selected.reduce((a,b)=>a*p**BigInt(b),1n);
  if(lhs!==p**BigInt(W)||W>E)throw Error("product");
  product++;
  for(let k=-W;k<=3;k++){
   // v_p(z)=k; old gauge exponent W+k >=0; new E+k >=0.
   if(W+k<0||E+k<0)throw Error("cap");
   coordinates++;
  }
 }
 // At z=p^-3, old exponent 3 is integral. Smaller cap 2 fails.
 if(3-3!==0||2-3>=0)throw Error("negative control");
 // Inverse orientation is invalid: p^-3 times p^3 yields unit, not vice versa.
 if(-3-3>=0)throw Error("orientation");
 negative+=2;
}
return {product,coordinates,negative};
RESUME HERE: replay this full five-lemma candidate in the existing RUN112
compact job/cache, not a duplicate cold build; check exact statements,
all five axiom lists and six-root graph, then notify hybrid lane. If any
failure, use actual log, retain previous graph. No general O(N) proof-search
claim, no deletion of prefix determinant supplier.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fintype Gf IsSplitLevel Matrix NeZero Valued WithZero Equiv

variable {P} (D : Data P) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N]

/-- Individual tableau degree is bounded by the total number of boxes. -/
lemma Data.urt_tableau_weight_sum_le (i : WeylIndex (D.X 0) D.κ)
    (a : D.X 0) : (∑ τ : D.Φ, tableauWeight i τ a) ≤ D.f * D.a := by
  classical
  calc
    _ ≤ ∑ τ : D.Φ, D.a := sum_le_sum fun τ _ ↦ by
      calc
        tableauWeight i τ a ≤ ∑ j : D.X 0, tableauWeight i τ j :=
          single_le_sum (fun _ _ ↦ Nat.zero_le _) (mem_univ a)
        _ = ∑ h ∈ range (Fintype.card (D.X 0)), h * D.κ τ h := by
          simpa [rankAt] using sum_tableauWeight i τ
        _ ≤ D.a := D.sum_height_mul_kappa_le τ
    _ = _ := by simp

/-- An inverse diagonal shift is paid once by a scalar, pointwise.
This is the exact gauge comparison needed for the level-prime tail. -/
lemma Data.urt_scalar_diag_gauge (b : Finset (FinPlace D.E))
    (g : Gf D.E (D.X 0)) (ξ : WeylIndex (D.X 0) D.κ → ℂ)
    (h : weylGauge D.κ (D.lastEntry 0)
      (g * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹) ξ ≤ 1) :
    weylGauge D.κ (D.lastEntry 0) g ((D.N : ℂ) ^ (D.f * D.a) • ξ) ≤ 1 := by
  classical
  let A := fun τ : D.Φ ↦
    GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ))
      (l.embedGL (diagN (D.InitIndex 0) b)).1
  let B := fun τ : D.Φ ↦
    GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ)) g⁻¹.1
  let z := weylRep D.κ (D.lastEntry 0) B *ᵥ (ιₚ ∘ ξ)
  let w := fun i : WeylIndex (D.X 0) D.κ ↦
    ∑ τ : D.Φ, if star (inducedPlace τ) ∈ b then tableauWeight i τ (.inr ()) else 0
  have hw i : w i ≤ D.f * D.a := (sum_le_sum fun τ _ ↦
    by split_ifs <;> simp).trans (D.urt_tableau_weight_sum_le i (.inr ()))
  have hA : weylRep D.κ (D.lastEntry 0) A =
      diagonal (fun i ↦ (D.N : ℂ_[D.N]) ^ w i) := by
    simp [A, w, D.adeleExtension_map_diagN, weylRep, lastEntry,
      schur_diagonal, diagonal_apply, prod_pow_eq_pow_sum, apply_ite, Units.val_mk0]
    intro i
    rw [← prod_pow_eq_pow_sum]
    apply Finset.prod_congr rfl
    intro τ hτ
    by_cases ht : star (inducedPlace τ) ∈ b <;> simp [ht]
  have hpoint : weylGauge D.κ (D.lastEntry 0)
      (g * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹) ξ =
      ‖weylRep D.κ (D.lastEntry 0) A *ᵥ z‖ := by
    simp [weylGauge, A, B, z, ← Pi.mul_def, ← mulVec_mulVec]
  rw [hpoint, hA] at h
  have hz : ∀ i, ‖(D.N : ℂ_[D.N]) ^ w i * z i‖ ≤ 1 := by
    intro i
    have hi := norm_apply_le_norm
      (diagonal (fun i ↦ (D.N : ℂ_[D.N]) ^ w i) *ᵥ z) i
    exact (by simpa [mulVec_diagonal] using hi.trans h)
  have hcoord : ∀ i, ‖(D.N : ℂ_[D.N]) ^ (D.f * D.a) * z i‖ ≤ 1 := by
    intro i
    rw [← Nat.sub_add_cancel (hw i), pow_add, mul_assoc, norm_mul]
    exact mul_le_one₀ (by simp [norm_pow, norm_p_lt_one.le, pow_le_one₀])
      (norm_nonneg _) (hz i)
  have hs : ‖((D.N : ℂ_[D.N]) ^ (D.f * D.a)) • z‖ ≤ 1 := by
    rw [pi_norm_le_iff_of_nonneg (by norm_num : (0 : ℝ) ≤ 1)]
    intro i
    simpa [Pi.smul_apply, smul_eq_mul] using hcoord i
  rw [weylGauge_smul]
  simpa [norm_smul, z, B, weylGauge] using hs

/-- A scalar repairs the shift on the entire source module. -/
lemma Data.urt_scalar_diag_integral (b : Finset (FinPlace D.E))
    {φ : D.Stage 0}
    (hφ : φ ∈ integralFormsAt D.Column
      (D.diagPointN 0 * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹)) :
    (D.N : ℂ) ^ (D.f * D.a) • φ ∈ integralFormsAt D.Column (D.diagPointN 0) := by
  refine ⟨D.Column.smul_mem _ hφ.1, fun g ↦ ?_⟩
  simpa [mul_assoc] using D.urt_scalar_diag_gauge b (g * D.diagPointN 0)
    (φ.1 g) (by simpa [mul_assoc] using hφ.2 g)

/-- The Fourier step is the identical integrality move of the native
determinant proof, but used as a pointwise membership lemma. -/
lemma Data.urt_fourier_integral_move {φ : D.Stage 0}
    (H : φ ∈ integralFormsAt D.Column (D.diagPointN 0)) :
    fourierOp (D.nonInducedRep 0) φ ∈ integralFormsAt D.Column
      (D.diagPointN 0 * (l.embedGL (diagN (D.InitIndex 0) D.nonInducedPlaces))⁻¹) := by
  refine ⟨D.fourierOp_mem_column H.1, ?_⟩
  intro
  conv in fourierOp .. => unfold fourierOp
  simp; apply weylGauge_sum_le; simp; intros
  erw [weylGauge_smul, P.norm_map_psi₀,
    ← weylGauge_mul _ (mem_integralAbove_of_inclGL_eq (l.atPlaces_embedGL _).symm)]
  simpa [conjEmbedGL, ← mul_assoc] using! H.2 (_ / D.diagPointN 0)

/-- Uniform scalar bound, with no determinant sum over class coordinates. -/
lemma Data.urt_fourier_scalar_cap {φ : D.Stage 0}
    (hφ : φ ∈ integralFormsAt D.Column 1) (j : ℕ) :
    (D.N : ℂ) ^ ((j + 1) * D.f * D.a) •
      (fourierOp (D.nonInducedRep 0) ^ j) φ ∈
        integralFormsAt D.Column (D.diagPointN 0) := by
  induction j with
  | zero =>
    simpa [pow_zero, one_mul, mul_assoc] using
      D.urt_scalar_diag_integral D.piPlaces (φ := φ) (by simpa using hφ)
  | succ j ih =>
    have h := D.urt_scalar_diag_integral D.nonInducedPlaces
      (D.urt_fourier_integral_move ih)
    simpa [Nat.succ_eq_add_one, add_mul, mul_add, pow_add, pow_succ',
      smul_smul, map_smul, mul_assoc, mul_left_comm, mul_comm] using h

open Lean in
run_cmd do
  for n in #[``Data.urt_tableau_weight_sum_le, ``Data.urt_scalar_diag_gauge,
      ``Data.urt_scalar_diag_integral, ``Data.urt_fourier_integral_move,
      ``Data.urt_fourier_scalar_cap] do
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) |
      throwError "URT_SCALAR missing proof {n}"
    if v.getUsedConstants.contains ``Data.exists_indexDvd_fourierOp_pow then
      throwError "URT_SCALAR used the old determinant bound {n}"
    unless (← collectAxioms n).all
      (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "URT_SCALAR nonstandard axiom {n}"
  logInfo "URT_SCALAR_LEVEL_GUARDS_OK"

#print axioms Data.urt_tableau_weight_sum_le
#print axioms Data.urt_scalar_diag_gauge
#print axioms Data.urt_scalar_diag_integral
#print axioms Data.urt_fourier_integral_move
#print axioms Data.urt_fourier_scalar_cap
