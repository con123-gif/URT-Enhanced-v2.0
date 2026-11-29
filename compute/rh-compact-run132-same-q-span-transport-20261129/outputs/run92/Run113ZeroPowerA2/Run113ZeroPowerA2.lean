import New.Endgame.ShortAndEnough
import New.Columns.ChainValuation
import Lean

/-!
RUN111 acceleration lane (not integration RUN111): actual A2 three-caller
transport, PREPARED not compiled. 28 November 2026.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 /
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
9740bf583d9b0ea854700851f76b41035b6c0d4b; ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e. Read five URT checkpoints.
Gram 8fe5056636a40d11e2d287f94fbd8ae2cfc03c57; ChainValuation 19e853dfa8c645bfcdf3b3e21183f9b432620ef7;
ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a. Latest peers: eb78fd8b scalar repair,
c8e70b3b residual-minor fit junction, be958368 editor determinant;
separate contexts, do not duplicate. Baseline runs 46167991747 and
46180107827: fetched jobs, all three jobs in each completed success.
Their accepted audit graphs retained; no new terminal replay.

Dynamic branch search on the A2 caller: RUN110 finite difference proof
is valid on distinct encoded support nodes, but native transport still
needs finite support extraction, injective radix coding, roots of unity
and coefficient-vector span. Recompute resistance from the actual
ChainValuation caller: its only invocation uses e=0 and already proves
shortness for EVERY torsion array, so finite support extraction is not
needed for a proof-only specialization. Backtrack from the finite orbit
as immediate native replacement (keep RUN108–110 as human alternatives).
Use the native ordinary polynomial extensionality and independent
nabla basis, no determinant factor and no nonzero-det side condition.
The two routes merge at equality of the SAME linear maps, not at a
new premise. Keep generic Free and IsDomain assumptions in this native
candidate to minimize elaboration risk. Retain all norm/gauge/level
hypotheses, exact same q, B, S, index bound. No arithmetic supplier
discarded. This is a smaller native candidate, not a new number-theory
theorem or proof of global minimality.

Human proof: let b_i be the independent native Weyl basis. If L and L'
agree on evaluation vectors over the torsion grid, apply an arbitrary
linear functional to their difference. The polynomial sum of its
coordinate values times b_i vanishes on that grid, so it is zero by
ordinary polynomial extensionality on an infinite Cartesian product.
Independence makes each coordinate zero, and dual separation gives
L=L'. At e=0 the factor detPow is identically one; its regularity and
nonvanishing gate are unnecessary for this invocation. RUN110 gives an
alternative finite-support proof of the polynomial step but is not
imported here. No claimed O(N) proof discovery or measured speedup.

Actual source checks executed in V8: 13 assertions including
6 deliberately missing/duplicate anchor controls. All three caller
bodies are exactly recoverable by reversing two unique substitutions
(declaration name and supplier call); no other proof text changed.
To reproduce, fetch the pinned blobs above, extract the three lemmas
from their lemma lines up to the next doc-comment/variable declaration,
replace the names and the exact supplier tokens indicated below; reverse
the substitutions and assert byte equality (ignoring trailing whitespace).
For each supplier anchor test both removing it and appending a second
copy; require the unique-replacement function to reject both.
No Lean executable in local environment. rh_scan/prune/reduce/auto/
frontier not run; no new kernel or dependency PASS. Source-text checks
are not elaborated dependency checks. Preserve original graph.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

section ZeroPower
open MvPolynomial Module PolyRep ComplexOrder Sigma Function Fintype Equiv Finset Matrix
variable {Φ R : Type} [CommRing R] [Fintype Φ] {n : Φ → Type}
  [∀ τ : Φ, Fintype (n τ)] {κ : Φ → ℕ → ℕ}
attribute [local simp] comp_def weylEval Fin.val_inj ite_and permArray Matrix.mul_apply mul_sum
  minor linearCombination_apply dotProduct Matrix.map mulVec RingHom.map_det detPow tableauPoly
  AlgHom.map_det

namespace PolyRep

lemma run111_ext_weylEval_zero [IsDomain R] {M} [AddCommGroup M] [Module R M] [Free R M]
    {L L' : (WeylIndexFam n κ → R) →ₗ[R] M} {s : Set R}
    (h : ∀ y ∈ Set.univ.pi fun _ ↦ s, L (weylEval n κ y) = L' (weylEval n κ y))
    (hs : s.Infinite := by exact Set.infinite_univ) : L = L' := by
  ext i; exact eval_apply_injective R (LinearMap.ext fun φ ↦
    linearIndependent_nablaBasis.eq_coords_of_eq
    (funext_set _ (by tauto) fun y k ↦ by simpa [← mul_assoc, ← sum_mul, mul_comm _ (φ _)]
      using (congrArg φ <| pi_eq_sum_univ' (weylEval n κ y) ▸ h y k :)) i)

end PolyRep
end ZeroPower

section ShortColumns
seal Finset.univ Finset.sum Finset.prod
open Module Finset Fintype Matrix MvPolynomial NumberField Representation Space Submodule Valued
variable {E n : Type} [Field E] [CMType E] [Fintype n] {κ} {e :
  InfinitePlace E → ℤ} {P} (D : Data P) {j : ℕ} (w :
  D.piPlaces) {K} [IsLevel (E := E) (n := n) K] (ϑ)

open Norms.L2Operator in
lemma run111_span_isShort_eq_top [Nonempty n] (free : ∀ g, classAut stdRatPoints K g = ⊥) {N M} [NeZero N]
  (h : ↑N ∈ differentIdeal ℤ (𝓞 E)) (hM : Fintype.card n * Fintype.card (InfinitePlace E) + boxes κ
  (Fintype.card n) ≤ M) {B} (hB : (shortBasisConst E n N : ℝ) ^ (6 * M) ≤ B) :
  span ℂ {φ : levelSpace (algFormRep κ e) K | IsShort B φ.1} =
  ⊤ := top_unique fun φ _ ↦ (freeLevelEquiv _ _ 1 free).3 φ ▸ sum_mem fun c _ ↦ by
  choose Y b hZ using exists_short_basis_stdSpace (n := n) h
  let A {R} [NormedField R] (f : ℂ →+* R) := (∏ τ, ((Y (c.out ^ e τ)).map
    (weightEmbedding f τ)).det) • weylRep κ 0 ((Y c.out).map <| weightEmbedding f ·)
  use (ker_mkQ _).le ((A (.id _)).mulVecLin.range_le_ker_iff (g := mkQ _ ∘ₗ deltaForm ..).2
    (PolyRep.run111_ext_weylEval_zero (fun y o ↦ (ker_mkQ _).ge (subset_span ?_))
    ((Set.Ioi_infinite 0).preimage (⟨_, Complex.isPrimitiveRoot_exp · ·.ne' |>.eq_orderOf.symm⟩)))
    (mulVec_surjective_iff_isUnit.2 (((Group.isUnit _).map _).smul _) _))
  have m {R} [NormedField R] (f : ℂ →+* R) : f ∘ (A (.id _) *ᵥ weylEval n κ y) =
    A f *ᵥ weylEval n κ (f ∘ y)
    ∧ ∀ x, ‖f _‖ ≤ 1 := ⟨by simp [funext_iff, A, Units.smul_def, f.map_det, weylRep_map, weylEval,
    mulVec_apply_eq_sum, map_eval], fun x ↦ (f.isOfFinOrder (by simpa using o x)).norm_eq_one.le⟩
  use fun p _ _ g ↦ ?_, fun σ g ↦ ?_
  grw [mul_one, weylGauge_deltaForm_le (by simp)]; erw [weylGauge, (m _).1]; simp [weylRep,
    Units.smul_def, A,
    -map_inv, norm_smul, ← mul_assoc, ← prod_mul_distrib, ← map_zpow, -coe_units_zpow]
  grw [Finset.prod_le_one₀ (by bound) fun τ ↦ ?_, norm_schur_mulVec_le .refl fun τ ↦ by
    simpa [mul_apply] using (norm_adeleExtension_le_one (weightEmbedding ιₚ τ) <| b c.out · ·)]
  simpa [pi_norm_le_iff_of_nonneg, weylEval, ← map_nablaBasis (Int.castRingHom ℂ_[p]),
    -map_nablaBasis] using! fun _ ↦ eval₂_mem (s := NormedField.valuation.integer) (by simp) (m _).2
  simpa [mul_comm, ↓RingHom.map_det, Function.comp_def, -coe_units_zpow] using!
    norm_adeleExtension_le_one (weightEmbedding ιₚ τ) (b _).det_mem
  set R := (shortBasisConst E n N : ℝ)
  have r : Fintype.card n ≤ R :=
    Nat.mono_cast (Nat.le_of_dvd Fin.pos' (by simp [sq, Dvd.dvd.mul_left]))
  have : 1 ≤ R := Nat.one_le_cast.2 Fin.pos'
  choose ρ hρ H using weylNormSq_schur_le (κ := κ) .refl (PolyRep.squarePart (PolyRep.rowPos n) _)
  grw [weylNormSq_deltaForm_le (by simp)]; erw [free, (m σ.toRingHom).1, smul_mulVec,
    weylNormSq_smul]; simp [weylRep]
  grw [schur_mulVec_weylEval_of_detExp_zero .refl (by simp), ← PolyRep.schur_squarePart_mulVec, H,
    PolyRep.weylNormSq_weylEval_permArray, ← hB, ← hM]
  simp [pow_add, ← FitsRanks.refl.sum_diagramWeight_eq_boxes, ← prod_pow_eq_pow_sum, pow_mul,
    ← prod_pow, prod_prod_type, prod_range]
  erw [← prod_const]; gcongr
  grw [norm_det_le_norm_pow, l2_opNorm_le_of_apply (by apply hZ _ (weightEmbedding σ _)), ← sq,
    r]; linear_combination
  grw (transparency := default) [(NNReal.coe_mono (single_le_sum_of_canonicallyOrdered (by
    simp))).trans (hρ _), norm_sum_le, norm_mul_le, hZ _ (weightEmbedding σ _), (m σ.toRingHom).2]
  simp [field]; bound

namespace Data
lemma run111_span_short_ramifiedColumns : span ℂ {φ : D.ramifiedColumns | IsShort D.budget.exp φ.1.1} =
  ⊤ := comap_injective_of_surjective (D.ramifyingOp _).surjective_rangeRestrict (eq_top_mono
  (span_le.2 fun φ h ↦ subset_span (by simpa [card_piPlaces, mul_div_cancel₀] using!
  (D.ramifyingOp_finrank_comap_and_short univ ⊥).2 _ φ h))
  (run111_span_isShort_eq_top D.classAut_columnLevel_eq_bot P.cycloConductor_mem_different (by grw [boxes,
  sum_height_mul_kappa_le]) (B := _ / 4 ^ D.f)
  (by simpa [le_div_iff₀', ↓card_X, n] using Real.le_exp_of_log_le D.le_of_hasLogBound)))
end Data
end ShortColumns

section Endgame
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm
variable {P} (D : Data P)
lemma Data.run111_short_forms : ∃ q > (0 : ℚ), ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) ∧ ∀ (t : Finset D.G) n (y : Fin n → _), (∀ i, y i ∈
  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  -- `q` divides out the gains, less the allowed losses
  obtain ⟨q, q0, e, v⟩ := exists_rat_log_eq_and_padic_norm_eq (D.nonsplitPrimes ∪ {D.N})
    (fun l ↦ ⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes)
    (D.gain l) 0⌋) (by grind [N_prime]) (by grind [allowedLoss, Int.floor_zero])
  choose Ψ G S using D.seesaw.choose_spec
  refine ⟨q, q0, _, rfl, ⟨_, fun φ k l _ _ ↦ ⟨φ.1.2, k.1 l⟩, D.run111_span_short_ramifiedColumns,
    fun φ k s σ ↦ (map_smul (D.projectedPoincare s) .. ▸ normSqAt_goodProjTranslate_le
    (S .. ▸ weylNormSq_Bmu_le (B := 2 * log q + D.budget)
    (G 1) (by simpa [two_mul, exp_add, exp_log, q0, sq] using k.2 σ ·) ·)).trans (by
    grw [e, heightPerRow_le, Int.floor_le]
    simp [sub_mul, -mem_filter, -union_singleton]
    grw [sum_allowedLoss_mul_log_le]; ring; simpa using D.le_of_hasLogBound)⟩, fun t n y h ↦
    ⟨fun l ↦ #t * finrank ℂ D.Column * (_ * log l),
    fun U ↦ by grw [← mul_sum, sum_allowedLoss_mul_log_le], fun l _ ι ϑ c ↦
    (exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _)).elim fun n a ↦ a.2.elim fun _ b ↦
    (IndexDvd.sup (N' := (integralForms ι).comap ((D.Θ ϑ).restrictScalars embValRing)) (f :=
    ((q : ℂ) • D.projectedPoincare · |>.restrictScalars embValRing)) (fun s ↦ b.1.comap
    (D.ramifiedColumns.subtype.restrictScalars _) le_rfl fun φ _ h ↦ congr($((D.Θ ϑ).map_smul ..) ∈
    integralForms ι).mpr (goodProjTranslate_mem_integralForms ι (fun g ↦ by
    erw [weylGauge_smul, congr($(S ..).1 g)]
    simpa [v, weylGauge_smul, ← Int.floor_neg] using (b.2 _ _ (G ϑ) c _ h φ.2).2 g) s)) t _ y
    fun k ↦ subset_span (.inl (Set.image2_subset_left (by exact fun _ ↦ (· l)) (h k)))).imp
    fun u ⟨k, h⟩ ↦ ⟨?_, h⟩⟩⟩
  · apply (Valuation.valuationSubring.integers _).le_of_dvd at k
    simp [norm_p_eq_inv, ← NNReal.coe_le_coe] at k
    grw [← k, ← le_log_iff_exp_le] <;> simp [NeZero.pos]
    linarith [mul_le_mul_of_nonneg_right a.1 (mul_nonneg (#t).cast_nonneg (log_natCast_nonneg l))]
end Endgame

open Lean in
run_cmd do
  for (old, fresh, req, banned) in #[
    (`span_isShort_eq_top, `run111_span_isShort_eq_top,
     `PolyRep.run111_ext_weylEval_zero, `PolyRep.ext_weylEval),
    (`Data.span_short_ramifiedColumns, `Data.run111_span_short_ramifiedColumns,
     `run111_span_isShort_eq_top, `span_isShort_eq_top),
    (`Data.short_forms, `Data.run111_short_forms,
     `Data.run111_span_short_ramifiedColumns, `Data.span_short_ramifiedColumns)] do
    let a ← getConstInfo old
    let b ← getConstInfo fresh
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
    unless same && a.levelParams == b.levelParams do
      throwError "A2 original type changed: {fresh}"
    let some v := b.value? (allowOpaque := true) | throwError "missing value"
    let ds := v.getUsedConstants
    unless ds.contains req && !ds.contains banned && !ds.contains old do
      throwError "A2 supplier guard failed: {fresh}"
    let axs ← collectAxioms fresh
    unless axs.all (fun x => #[`propext, `Classical.choice, `Quot.sound].contains x) do
      throwError "unexpected axioms: {fresh}"
  let e ← getConstInfo `PolyRep.run111_ext_weylEval_zero
  let some v := e.value? (allowOpaque := true) | throwError "missing zero proof"
  let ds := v.getUsedConstants
  unless ds.contains `linearIndependent_nablaBasis &&
      !ds.contains `linearIndependent_nablaBasis_mul_detPow &&
      !ds.contains `PolyRep.ext_weylEval do
    throwError "zero-power supplier guard failed"
  let axs ← collectAxioms `PolyRep.run111_ext_weylEval_zero
  unless axs.all (fun x => #[`propext, `Classical.choice, `Quot.sound].contains x) do
    throwError "unexpected zero-power axioms"
  logInfo "A2_RUN111_ZERO_POWER_CALLERS_OK"

#print axioms PolyRep.run111_ext_weylEval_zero
#print axioms run111_span_isShort_eq_top
#print axioms Data.run111_span_short_ramifiedColumns
#print axioms Data.run111_short_forms

/- RESUME HERE: compile this exact four-root module in the authenticated
compact ChainValuation/ShortAndEnough environment, repair actual diagnostics
if any, compare all three original types and inspect root graphs including
structural/constructor edges. Only then transport into the joined star
and perform terminal comparison. Use shared runner, no duplicate cold
build. HANDOFF theta / integration / kernel / audit. Human RH OPEN. -/
