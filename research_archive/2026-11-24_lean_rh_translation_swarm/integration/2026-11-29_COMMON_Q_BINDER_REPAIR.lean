import New.Endgame.ShortAndEnough
import Lean

/-!
# Integration — common normalization and scalar row transport
28 November 2026. Source-matched human derivation, executable Lean candidate
PREPARED, not compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five mandatory lightning
checkpoints, SWARM/HANDOFF/EXPANSION/AGENTS consulted. Source
ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a; LocalStatement.lean
9d5bd0d698b0db2850cbd306d8d400d7e99a3547; SeesawTheorem.lean
0e6f5541f15ddb75c30751d22163bfdbd4194d91; LongForms.lean
9eff36cf003ac398fbd24361e80e95a03d0b0e05. Latest peers editor 0d9f6158,
math 6a621024, audit ca769f18, positivity 65352b49, marks 7e3f0b8c.
Existing RUN109 terminal receipt d37774def985d483a16867f2a034044b61da829c
freshly read: 207825 nodes, 8747620 edges, zero missing, standard axioms,
no sorryAx. RUN120 repair 46198732737 actual status blob
37f63a900de5b7fe0d9d2028266d433bbc8b1fb3 pass, exit 0, 285.77s; actual
three-root comparison ecba459c0533954bf1cd20b8aee3ba8fe1e6cacb has 15 true
guards. B3 run 46194224776 comparison 5bf3b376afcf517a52e37a0ef838b187710feef6
has 18 true guards, but B4 transport remains prepared. No new terminal
verification or dependency retirement.

Dynamic search: (1) uniform scalar for all rows obstructed by RUN119;
(2) contracted weighted rank route 2ccf67af may improve cost, but needs
native quotient-rank estimates; (3) audit ca769f18 proves normalized
tail exponent j_p <= J_p, and RUN120 confirms corrected rounded level
interval. Recompute: the existing hybrid fallback already fits the
budget with the trivial bound W_U(k) <= k*j_p, so no additional quotient
rank estimate is necessary for that fallback. Retain the weighted profile
as an optional improvement, not a prerequisite. Editor's paired caller
0d9f6158 separately resolves completion conditionally; do not duplicate.
The remaining common interface is the SAME q for shortness, prefix
index and scalar tail. The original short_forms existential hides its
valuation identity even though the proof obtains it at the first line.
Expose that exact witness, without any new choice of q or new premises.
All original proof terms below are retained except the output tuple.
The original-statement bridge forgets only the added witness.

At a local prime p, write e=floor(allowedLoss-1_nonsplit*gain).
For a column phi with integral coordinates, the normalized tail row
a*projectedPoincare(s)(phi) with a=q*p^j is integral if every good
datum satisfies gauge(B_mu phi) <= p^(e+j). Indeed |a|_p=p^(-e-j).
Seesaw and good projection give the transfer in the second candidate.
The actual family remains fixed globally: multiplying a row by p^j
is only the LOCAL index witness, not a change to the global short
family or its archimedean height. This works for every coprime twist
using the same q and same projected map. At small nonsplit primes use
the native collision bound and the audit's ceil/floor j_p; at N use
RUN118's scalar Fourier repair plus the corrected RUN120 interval.
Other primes use gaugeLe_one under its native exclusions. The audit
shows 0<=j_p<=J_p so the existing weighted cap survives unchanged;
with k<=d/x this costs at most d*budget. This reasoning does not prove
the remaining native scalar transport or rank selection, and the
marked determinant prefix remains live. No claim of arbitrary proof
search O(N); no native rh_scan/prune/reduce/auto/frontier executed.

Actual execution in connector JS: 3 unique exact source substitutions,
3 reverse substitutions recover original declaration byte-for-byte
(after trimming its final whitespace), 3 malformed-anchor controls
rejected. No local lean/lake present. The new module and guards below
are unexecuted. All previous graph/axiom evidence preserved.

RESUME HERE: stage this module in the retained authenticated A/C
workspace; compile common_q and original_bridge plus the gauge
transport; then instantiate the scalar transfer at the actual
normalized j_p using RUN118 and RUN120, and pass that same q to the
existing nested-family caller. Report real diagnostics/axioms, never
retire the prefix or original terminal until a complete new terminal
audit. HANDOFF integration / math / audit / character boxes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm

variable {P} (D : Data P)

lemma Data.urt_short_forms_common_q : ∃ q > (0 : ℚ), (∀ l [Fact l.Prime],
  ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
    (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ)) ∧ ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) ∧ ∀ (t : Finset D.G) n (y : Fin n → _), (∀ i, y i ∈
  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  -- `q` divides out the gains, less the allowed losses
  obtain ⟨q, q0, e, v⟩ := exists_rat_log_eq_and_padic_norm_eq (D.nonsplitPrimes ∪ {D.N})
    (fun l ↦ ⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes)
    (D.gain l) 0⌋) (by grind [N_prime]) (by grind [allowedLoss, Int.floor_zero])
  choose Ψ G S using D.seesaw.choose_spec
  refine ⟨q, q0, v, _, rfl, ⟨_, fun φ k l _ _ ↦ ⟨φ.1.2, k.1 l⟩, D.span_short_ramifiedColumns,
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

lemma Data.urt_short_forms_original_bridge : ∃ q > (0 : ℚ), ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) ∧ ∀ (t : Finset D.G) n (y : Fin n → _), (∀ i, y i ∈
  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  obtain ⟨q, hq, _, B, hB, short, index⟩ := D.urt_short_forms_common_q
  exact ⟨q, hq, B, hB, short, index⟩

/-- The SAME seesaw sends a normalized good definite lift to an integral
projected row. This is the local transfer used inside native short_forms. -/
lemma Data.urt_scaled_projectedPoincare_integral {l : ℕ} [Fact l.Prime]
    [iota : PadicPlace l] {ϑ : D.MFoldTwist} (a : ℂ) (φ : D.ramifiedColumns)
    (h : ∀ Ψ, Data.IsGoodDatum ϑ Ψ →
      a • D.Bμ ϑ Ψ φ ∈ integralFormsAt ⊤ 1) (s : D.G) :
    D.Θ ϑ (a • D.projectedPoincare s φ) ∈ integralForms iota := by
  choose Ψ G S using D.seesaw.choose_spec
  exact congr($((D.Θ ϑ).map_smul ..) ∈ integralForms iota).mpr
    (goodProjTranslate_mem_integralForms iota (fun g ↦ by
      erw [weylGauge_smul, congr($(S ..).1 g)]
      simpa [weylGauge_smul] using (h (Ψ ϑ) (G ϑ)).2 g) s)

open Lean in
run_cmd do
  let A ← getConstInfo ``Data.short_forms
  let B ← getConstInfo ``Data.urt_short_forms_original_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq A.type B.type
  unless same && A.levelParams == B.levelParams do
    throwError "COMMON_Q bridge changed native type"
  for n in #[``Data.urt_short_forms_common_q,``Data.urt_short_forms_original_bridge,
      ``Data.urt_scaled_projectedPoincare_integral] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "COMMON_Q missing body {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "COMMON_Q shortcut through old existential {n}"
    unless (← collectAxioms n).all (fun x ↦
      #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "COMMON_Q unexpected axiom {n}"
  logInfo "COMMON_Q_TRANSPORT_GUARDS_OK"

#print axioms Data.urt_short_forms_common_q
#print axioms Data.urt_short_forms_original_bridge
#print axioms Data.urt_scaled_projectedPoincare_integral
