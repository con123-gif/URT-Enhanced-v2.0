import New.Columns.LocalStatement
import Lean

/-!
RUN88, 28 Nov 2026 — source-matched candidate, NOT compiled.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and five lightning checkpoints.
Preserve RUN109/RUN111 native endpoints and RUN87 authenticated graph.
Source blobs (checked in this run):
Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33
New/Curve/ConjugatesOfJets.lean 8b841d76bb938d8a18fd4341aa832a20b13dd9e0
New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547
New/Seesaw/LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45

Dynamic deduction: RUN87 proposed identity-only jet specialization.
Inspecting the exact general proof changes resistance: the first approximation
discards conjugate membership, the second discards UNCONJUGATED membership.
Therefore even the general marked diagonal case needs only two independent
SINGLE-open-set choices. For fixed d,g, preimage of K under k ↦ d(kg)d⁻¹
is open and contains g⁻¹. The unchanged rational weak approximation
gives a rational point in it. Taking d=1 gives the same one-set supplier
for reps and the first jet point. Distinct rational witnesses, not merged
values; shared theorem schema and context only. Both the marked and
standardData callers can now reuse the exact general jet proof body.
No extra premise, no need to assume d=1, and no need to duplicate the
identity-specialized jet proof. This is a reduction of required simultaneous
conditions, NOT elimination of weak approximation.

Backtrack from identity-only path (would retain general jet anyway);
retain Fourier path: it obtains γ,h,h' and uses both integral and
conjugate integral conditions in the same witness. Two independent
choices cannot replace that conjunction. No global deletion: old
theorem remains in baseline, and Fourier still needs it. Even after
five local statement checks, propagate replacements to actual consumers
and audit constructor-inclusive terminal reachability. No claim of O(N)
general proof search. This file contains proposed Lean proofs and guards;
only source matching performed here (34 unique source anchors,
4 exact blob checks). No native compilation or graph pruning in this run.

RESUME HERE: in existing shared authenticated compact workspace compile
this file with original project settings, inspect five exact statement
bridges and seven axiom guards; audit both general jet proof paths and
reps. If blocked isolate the single-open-set helper before retrying
callers; no cold build. Coordinate theta/kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 4000000
set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3
set_option pp.unicode.fun true

section
open NormedField Space IsUltrametricDist Matrix Function PolyRep
variable {E n} [Field E] [CMType E] [Fintype n] {κ e p} [Fact p.Prime] (g d : Gf E n)
  (σ : E →+* ℂ_[p]) {k}
variable (p) in /-- One conjugated open set, no simultaneous integrality premise. -/

lemma kernelRun88_conj_only (V := stdSpace E n) : ∃ γ, d * (V.embFin γ * g) *
  d⁻¹ ∈ integralAbove n p := ((V.weak_approximation (finite_natCast_mem p)).exists_mem_open
  ((isOpen_Kf.preimage_of_continuous (f := (d * · * d⁻¹))).preimage_of_continuous
  (f := (·.2 * g))) ⟨g⁻¹, by simp⟩).rec (by simp [localLevel, mem_Kf_iff, embFin, Γ]; grind)

variable (p) in
lemma kernelRun88_integral_only (V := stdSpace E n) :
    ∃ γ, V.embFin γ * g ∈ integralAbove n p := by
  simpa only [one_mul, inv_one, mul_one] using
    (kernelRun88_conj_only p g (1 : Gf E n) V)
end

section
variable {E n : Type} [Field E] [CMType E] [Fintype n]
  {K : Subgroup (Gf E n)}
lemma kernelRun88_exists_reps_integralAbove (p : ℕ) [Fact p.Prime] : ∃ r : StdClasses K → _,
    (∀ c, DoubleCoset.mk _ _
  (r c) = c) ∧ ∀ c, r c ∈ integralAbove n p := ⟨_, (·.eq_mk_iff_out.2 (DoubleCoset.rel_iff.2
  ⟨_, ⟨_, rfl⟩, 1, by aesop⟩) |>.symm), (kernelRun88_integral_only p ·.out |>.choose_spec)⟩
end

section
open CMLattice Fintype Function stdLattice LinearMap Matrix MvPowerSeries NeZero Real Space
  Submodule Subtype

variable {P s n n'} [Fintype n] [Fintype n'] {κ e ea eb c K} {a b : AutChar (Parameters.E P s)} {ψ
  ψ'} {ha : a.HasWeight ea ψ} {hb : b.HasWeight eb ψ'} {p : ℕ} [Fact p.Prime] [PadicPlace p] {hκ :
  IsLiftWeight n n' κ eb e} {S} [AddCommGroup S] [Module ℂ S] (k : Kernel n n' κ e ea K S) {ε :
  n → ℤˣ} (V : Space (Parameters.E P s) n ε)
namespace Parameters
lemma kernelRun88_mem_raises_of_jet_bound {Ψ δ} (hΦ : Ψ.1 ∈ standardData _ δ) {x d y} (hx :
  x ∈ integralAbove _ p) (hy : y ∈ integralAbove _ p) {u : _ → _} (hu : ∀ τ, d.1.1.map
  (adeleExtension (weightEmbedding ιₚ τ)) = diagonal (u τ)) {B} (h : ∀ f ∈ standardData _ δ, ∀ i' i,
  (∏ τ, (∏ b, ‖u τ b‖) ^ ea τ * ∏ h, ∏ j, ∏ t, ‖u τ ((i' τ).1 h j t)‖) * ‖ιₚ (schurJet κ
  (((stdSpace _ n).hom (stdSpace ..)).jetSeries c f) i' i)‖ ≤ B) : let k := thetaKernel hκ c ha hb K
  k.ω (1, x * d * y) Ψ ∈ k.raises 1 1 B := fun g g' ξ ↦ by
  obtain ⟨γ, k⟩ := kernelRun88_integral_only p g
  obtain ⟨ε, hd⟩ := kernelRun88_conj_only p (g' * x * d) d
  rw [← weylGauge_embFin, ← Kernel.equivariant _ γ ε, ← weylGauge_mul _ (div_mem hx hd),
    ← weylGauge_embFin _ γ, ← weylGauge_mul _ (inv_mem k)]
  simp_all (maxDischargeDepth := 4) [-smul_mulVec, thetaKernel, rep_apply_apply, ιₚ.map_mulVec,
    ← mul_assoc, weylGauge, comp_def, weylRep, norm_mulVec_le, Units.smul_def, mul_mem,
    schur_diagonal_eq_prod, pairWeil_mem_standardData ha hb]

lemma kernelRun88_mem_raises_of_standardData {Φ δ} (h0 : δ ≠ 0) (hΦ : Φ.1 ∈ standardData _ δ) :
  Φ ∈ (thetaKernel hκ (c * P.jetScale s) ha hb K).raises 1 1 ((‖ιₚ c‖ / ‖ιₚ (star ↑δ * P.d)‖) ^
  boxes κ (card n')) := by
  have := ne P.d; convert kernelRun88_mem_raises_of_jet_bound hΦ (x := 1) (d := 1) (y := 1) (u := 1) _
    _ _ fun _ hf i' i ↦ .trans _ (mul_le_of_le_one_left (a := ‖ιₚ
    (schurJet κ _ i' i)‖) _ (norm_jet_jetSeries_le_one h0 hf (.trans (map_schur hκ.1 (.X ⟨·, ·,
    ·⟩) _ i' i) _))) <;> simp [field, *, mul_pow, div_pow, schurJet_jetSeries_eq_smul hκ (_ * _)]
end Parameters
end

section
open Polynomial Finset Gf Kernel Module Parameters Real Submodule

variable {P} {D : Data P} {p : ℕ} [hp : Fact p.Prime] [PadicPlace p] {Λ} {ϑ : D.Twist} {Ψ}
  (H : Data.IsGoodDatum ϑ Ψ) (hQ : p.Coprime ϑ.levelNorm) {v} (hv : v ∈ Data.integralColumns) (hΛ :
  D.IsMarked Λ)
include H hQ
lemma Data.IsGoodDatum.kernelRun88_mem_raises {x} (h : x ∈ Ψ.support) j {g} (hc : ∀ l, ∃ i ≤ D.ceilLogM p,
  g l ∈ basicDoubleCoset _ _ i) : (D.liftKernel ϑ j).ω (1, atSplits hΛ.1 g) (translateDatum x j) ∈
  (D.liftKernel ϑ j).raises 1 1 (p ^ (∑ l ∈ Λ, markExponent l + liftLoss Λ j)) := by
  obtain ⟨N, p1 : 1 ≤ (p : ℝ)⟩ := hΛ.not_dvd_gProd_mul_N, mod_cast hp.1.pos; choose i hi hc using hc
  choose! J _ hJ using fun l h ↦ exists_subset_card_eq (le_card_of_mem_basicDoubleCoset (hc ⟨l, h⟩))
  choose a ha b hb e using fun l : Λ ↦ DoubleCoset.mem_doubleCoset.1
    ((basicDoubleCoset_eq (diagGL_mem_basicDoubleCoset (ϖ := .mk0 p NeZero.out)
    (by simp [← v_algebraMap_eq_valuation, ← hΛ.valuation_p l.2]) _).1).le (hJ _ l.2 ▸ hc l))
  simp [funext e, ← Pi.mul_def]
  refine Parameters.kernelRun88_mem_raises_of_jet_bound (δ := 1) (H.translateDatum_mem_standardData hQ N.2.1 h j
    (.inr N.1)) (Kf_le_localLevel ?_) (Kf_le_localLevel ?_) (fun _ ↦ (?_ : ∀ w (f : _ →+* ℂ_[p]),
    (atPlace w _).1.map f = .diagonal fun i ↦ p ^ (ite (w ∈ Λ ∧ i ∈ J w) 1 0 - ite (⟨star w,
    i⟩ ∈ Λ.sigma J) 1 0 : ℤ)) _ _) ?_ <;> first | rwa [atSplits_mem_Kf] | clear * - hΛ p1 hJ hi
  intro w; by_cases w ∈ Λ <;> by_cases star w ∈ Λ <;> simp_all [apply_ite, hΛ.1,
    ← map_inv, atPlace_star (star_star w), atPlace_atSplits _ _ ⟨_, _⟩,
    mem_supportedOn.1 (atSplits_mem_supportedOn _ _)]
  intro _ hf _ _; obtain ⟨_, _, u, v, H⟩ := P.thetaProducts_normal_form _ hΛ.4.2
  grw [show ‖ιₚ (schurJet _ _ _ _)‖ ≤ p ^ (_ - D.jetExponent p j _) from norm_jetSeries_le hf _
    (.proj _ ∘ₗ .proj _ ∘ₗ schurJet _) (r := p ^ (_ : ℝ)) fun Θ h ↦ by
    erw [map_schurJet (isLiftWeight_kappa ..)]; simp_rw [jetExponent,
      ← card_X]; exact norm_schurJet_le (ev := evenPlaces Λ) (isLiftWeight_kappa ..).1 u v
      ((fun w h b ↦ ite (w ∈ Λ ∧ h = 1 ∧ b ∉ J w ∨ ⟨star w, b⟩ ∈ Λ.sigma J) 1 0) ∘ inducedPlace) (by
      grind [IsMarked, IsServed, chiK_cases, inducedPlace_neg_pow_mul_of_odd, star_star]) ((H _ (by
      simpa [P.norm_iota_periodFactor_eq_one _ (hΛ.4.2 ∘ P.chiK_eq_one_of_dvd Fact.out)] using
        norm_star_piG_le_one) _ h).1 _), ← zero_add (Λ.sum _),
    hΛ.sum_inducedPlace_sub_star_eq_zero (j + 1) fun c w ↦ #(J w) * ((D.n j / 2 : ℤ) - c)]
  simp (disch := positivity) only [norm_zpow, norm_p_eq_inv, inv_zpow', ← rpow_sum_of_pos, add_sub,
    markExponent, ← rpow_intCast, lastEntry, sum_filter, ← rpow_mul, placeOfEmb_comp_star,
    ← rpow_add, push_cast, ← inducedPlace.eq_1, liftLoss, lowColumns, mul_sum, card_filter,
    ← sum_ite_mem_eq D.tops, ← sum_add_distrib, Λ.sum_comm]
  clear hf H; gcongr _ ^ (∑ τ, ?_ - _)
  by_cases inducedPlace τ ∈ Λ <;> by_cases star (inducedPlace τ) ∈ Λ <;> simp_all [hΛ.1,
    add_assoc]; norm_cast
  rw [show ite .. = ∑ h ∈ range (D.n (j + 1)), ite (h = 1) (D.κ τ h) 0 by simp [κ, n]; grind]
  simp_rw [mul_sum, ← card_X, sum_range, ← sum_add_distrib]; gcongr
  split <;> simp [*, card_filter_add_card_filter_not]
  exact (sum_le_sum fun _ _ ↦ card_le_card_of_injOn _ (mem_filter_univ · |>.1)
    (tableau_col_injective ..).injOn).trans (by simp [*]; grw [hi]; lia)

include hv
lemma Data.IsGoodDatum.kernelRun88_gaugeLe_one (hN : p ≠ D.N) (hd : p ≠ P.d) : GaugeLe 1 1 (Bμ ϑ Ψ v) :=
  GaugeLe.restrictToY D hN
  (by simpa using H.gaugeLe_chain hQ 1 (by simp) 1 (r := 0) (fun _ a _ _ ↦ by
  simpa [((p.coprime_primes hp.1 P.4).2 hd).norm_natCast_eq_one] using! P.kernelRun88_mem_raises_of_standardData
    (c := star D.piG) (by simp) (H.translateDatum_mem_standardData hQ hN a _ (.inl rfl))) hv.2)
end

open Lean in
run_cmd do
  for (a, b, required, forbidden) in #[(``exists_reps_integralAbove, ``kernelRun88_exists_reps_integralAbove, ``kernelRun88_integral_only, ``exists_mul_mem_integralAbove),
    (``Parameters.mem_raises_of_jet_bound, ``Parameters.kernelRun88_mem_raises_of_jet_bound, ``kernelRun88_conj_only, ``exists_mul_mem_integralAbove),
    (``Parameters.mem_raises_of_standardData, ``Parameters.kernelRun88_mem_raises_of_standardData, ``Parameters.kernelRun88_mem_raises_of_jet_bound, ``Parameters.mem_raises_of_jet_bound),
    (``Data.IsGoodDatum.mem_raises, ``Data.IsGoodDatum.kernelRun88_mem_raises, ``Parameters.kernelRun88_mem_raises_of_jet_bound, ``Parameters.mem_raises_of_jet_bound),
    (``Data.IsGoodDatum.gaugeLe_one, ``Data.IsGoodDatum.kernelRun88_gaugeLe_one, ``Parameters.kernelRun88_mem_raises_of_standardData, ``Parameters.mem_raises_of_standardData)] do
    let old ← getConstInfo a
    let new ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq old.type new.type
    unless same && old.levelParams == new.levelParams do
      throwError "RUN88 original statement mismatch {a}"
    let some v := new.value? (allowOpaque := true) | throwError "RUN88 missing proof {b}"
    unless v.getUsedConstants.contains required && !v.getUsedConstants.contains forbidden do
      throwError "RUN88 direct proof guard failed {b}"
  for n in #[``kernelRun88_conj_only, ``kernelRun88_integral_only, ``kernelRun88_exists_reps_integralAbove, ``Parameters.kernelRun88_mem_raises_of_jet_bound, ``Parameters.kernelRun88_mem_raises_of_standardData, ``Data.IsGoodDatum.kernelRun88_mem_raises, ``Data.IsGoodDatum.kernelRun88_gaugeLe_one] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN88 unexpected axiom {n}"
  logInfo "RUN88_SEVEN_AXIOM_FIVE_STATEMENT_GUARDS_OK"
#print axioms kernelRun88_conj_only
#print axioms kernelRun88_integral_only
#print axioms kernelRun88_exists_reps_integralAbove
#print axioms Parameters.kernelRun88_mem_raises_of_jet_bound
#print axioms Parameters.kernelRun88_mem_raises_of_standardData
#print axioms Data.IsGoodDatum.kernelRun88_mem_raises
#print axioms Data.IsGoodDatum.kernelRun88_gaugeLe_one
