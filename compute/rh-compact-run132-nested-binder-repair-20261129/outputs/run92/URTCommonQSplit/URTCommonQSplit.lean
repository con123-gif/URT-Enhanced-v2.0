import Run119ConfluentA2B4PairedC
import Run92Transport
import URTCommonQFixedTailHybrid
import Lean

/-!
# AUDIT — separate normalized shortness from the marked index supplier
29 November 2026. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Source-matched candidate, PREPARED, not native-compiled. No new RH closure.

Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e;
five URT checkpoints, SWARM, AGENTS and HANDOFF read. Preserve verified
RUN109 46167991747, RUN111, and peer relative terminal 46206535867
(as reconciled by 447d576802ff4a94db4fe164db3dabf5a92cd577). No new graph cut.

Actual RUN126 46209059858: status 00955abca421e28e80df77df7c110fa5a3875d24
error, 241.55s. CommonQ log 451176f8960a5a9bd0577e1afcc526a197d55432
contains COMMON_Q_TRANSPORT_GUARDS_OK and the three standard-axiom reports.
FixedPower log bff05b67e545585d45e1ff6772a8f47df940b89f contains line 209
unterminated comment. Math peer bc265847068a8b3cf65a3a4fa26a60954c383348
correctly identifies the lexical blocker (literal nested block opener in a
comment). Repair is separate from this mathematical checkpoint; no duplicate
cold job. All downstream scaled-first root graphs not reached.

## Dynamic next deduction
The compiled common-q witness still packages the *entire* marked index
supplier, even if a caller projects only its normalized shortness field.
A proof that consumes this existential may keep the old index path alive
transitively. Recompute: (1) local scalar-gauge replay blocked on lexical
repair, already owned by integration/math; (2) full alternative index
without marked prefix still obstructed by known counterexamples; (3) split
the existing witness at its actual conjunct boundary. The last option
preserves the native normalization and both consumers while permitting
future replacement of one supplier without re-proving the other.

Choose q once by the same rational normalization and archimedean log
identity as the original. Its shortness proof needs only the span, seesaw,
height and norm bounds, not the separate index construction. The original
index proof uses q only through its local norm identity v (not q>0, not
its archimedean log identity, nor a short-set membership). Thus the prefix
can be proved for ANY q satisfying v, and instantiated at the very same
q returned by short_only. This is premise separation, not a claim that the
prefix determinant is unnecessary. No second q and no changes to the row
norm, integral family, twist quantifiers or finite-set index budget.
The rejoin recovers the exact previously compiled common-q type; future
hybrid callers should consume short_only + prefix separately. Avoid the
old existential as a proof dependency for the new witness.

Source: ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a;
accepted integration common-q source 46e8f1e9cb7d4db9a101b698690c79c1f5bd7e77. The bodies below
are an exact split of the compiled source, not independent upstream proofs.
Executed connector JS: unique header and body separator anchors; exact
reverse reconstruction of all 2470 characters (trimmed); 3
malformed-anchor controls rejected; four string-scope checks of
exists_indexDvd_Bmu_divisible and IndexDvd.sup (absent short-only, present
prefix). Reproduce by splitting the declaration at the final lambda
introducing t,n,y,h, dropping the index conjunct and outer tuple closing
from the two components, then restoring both with the unchanged tail.
Check the complete reconstructed text against the pinned original blob.
These are source checks, not Lean execution or transitive absence evidence.
No local Lean/lake; no rh_scan/prune/reduce/auto/frontier executed here.
Keep previous graph and axiom evidence. No general O(N) discovery claim.

RESUME HERE / HANDOFF integration: stage this file after the authenticated
common-q module; verify the rejoin's complete type and four roots
(old common-q, short-only, prefix, rejoin). Inspect exact root masks for
Data.exists_indexDvd_Bmu_divisible and IndexDvd.sup; treat short-only
transitive absence as an observation, not inferred from these source checks.
If accepted, select short_only once and supply prefix via the same v to
the nested hybrid caller. Do not remove old marked prefix or claim any
new terminal cut before full terminal audit. Verdict PARTIAL.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm

variable {P} (D : Data P)

lemma Data.audit_common_q_short_only : ∃ q > (0 : ℚ), (∀ l [Fact l.Prime],
  ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
    (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ)) ∧ ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) := by
  -- `q` divides out the gains, less the allowed losses
  obtain ⟨q, q0, e, v⟩ := exists_rat_log_eq_and_padic_norm_eq (D.nonsplitPrimes ∪ {D.N})
    (fun l ↦ ⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes)
    (D.gain l) 0⌋) (by grind [N_prime]) (by grind [allowedLoss, Int.floor_zero])
  choose Ψ G S using D.seesaw.choose_spec
  refine ⟨q, q0, v, _, rfl, ⟨_, fun φ k l _ _ ↦ ⟨φ.1.2, k.1 l⟩, D.run111_span_short_ramifiedColumns,
    fun φ k s σ ↦ (map_smul (D.projectedPoincare s) .. ▸ normSqAt_goodProjTranslate_le
    (S .. ▸ weylNormSq_Bmu_le (B := 2 * log q + D.budget)
    (G 1) (by simpa [two_mul, exp_add, exp_log, q0, sq] using k.2 σ ·) ·)).trans (by
    grw [e, heightPerRow_le, Int.floor_le]
    simp [sub_mul, -mem_filter, -union_singleton]
    grw [sum_allowedLoss_mul_log_le]; ring; simpa using D.le_of_hasLogBound)⟩⟩

lemma Data.audit_common_q_prefix (q : ℚ) (v : ∀ l [Fact l.Prime],
  ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
    (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ))
    (t : Finset D.G) n (y : Fin n → D.rows)
    (h : ∀ i, y i ∈ Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ)
      t D.integralRamified) :
    D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  choose Ψ G S using D.seesaw.choose_spec
  refine ⟨fun l ↦ #t * finrank ℂ D.Column * (_ * log l),
    fun U ↦ by grw [← mul_sum, sum_allowedLoss_mul_log_le], fun l _ ι ϑ c ↦
    (kernelRun91_exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _)).elim fun n a ↦ a.2.elim fun _ b ↦
    (IndexDvd.sup (N' := (integralForms ι).comap ((D.Θ ϑ).restrictScalars embValRing)) (f :=
    ((q : ℂ) • D.projectedPoincare · |>.restrictScalars embValRing)) (fun s ↦ b.1.comap
    (D.ramifiedColumns.subtype.restrictScalars _) le_rfl fun φ _ h ↦ congr($((D.Θ ϑ).map_smul ..) ∈
    integralForms ι).mpr (goodProjTranslate_mem_integralForms ι (fun g ↦ by
    erw [weylGauge_smul, congr($(S ..).1 g)]
    simpa [v, weylGauge_smul, ← Int.floor_neg] using (b.2 _ _ (G ϑ) c _ h φ.2).2 g) s)) t _ y
    fun k ↦ subset_span (.inl (Set.image2_subset_left (by exact fun _ ↦ (· l)) (h k)))).imp
    fun u ⟨k, h⟩ ↦ ⟨?_, h⟩⟩
  · apply (Valuation.valuationSubring.integers _).le_of_dvd at k
    simp [norm_p_eq_inv, ← NNReal.coe_le_coe] at k
    grw [← k, ← le_log_iff_exp_le] <;> simp [NeZero.pos]
    linarith [mul_le_mul_of_nonneg_right a.1 (mul_nonneg (#t).cast_nonneg (log_natCast_nonneg l))]

lemma Data.audit_common_q_rejoin : ∃ q > (0 : ℚ), (∀ l [Fact l.Prime],
  ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
    (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ)) ∧ ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) ∧ ∀ (t : Finset D.G) n (y : Fin n → _), (∀ i, y i ∈
  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  obtain ⟨q, q0, v, B, rfl, short⟩ := D.audit_common_q_short_only
  refine ⟨q, q0, v, _, rfl, short, ?_⟩
  intro t n y h
  exact D.audit_common_q_prefix q v t n y h

open Lean in
run_cmd do
  let old ← getConstInfo ``Data.urt_short_forms_common_q
  let new ← getConstInfo ``Data.audit_common_q_rejoin
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq old.type new.type
  unless same && old.levelParams == new.levelParams do
    throwError "COMMON_Q_SPLIT type mismatch"
  for n in #[``Data.audit_common_q_short_only,``Data.audit_common_q_prefix,``Data.audit_common_q_rejoin] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "COMMON_Q_SPLIT missing proof {n}"
    if v.getUsedConstants.contains ``Data.urt_short_forms_common_q ||
        v.getUsedConstants.contains ``Data.short_forms then
      throwError "COMMON_Q_SPLIT old witness shortcut {n}"
    unless (← collectAxioms n).all (fun x ↦
      #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "COMMON_Q_SPLIT unexpected axiom {n}"
  let sv := ((← getConstInfo ``Data.audit_common_q_short_only).value? (allowOpaque := true)).get!
  let pv := ((← getConstInfo ``Data.audit_common_q_prefix).value? (allowOpaque := true)).get!
  let rv := ((← getConstInfo ``Data.audit_common_q_rejoin).value? (allowOpaque := true)).get!
  unless !sv.getUsedConstants.contains ``Data.exists_indexDvd_Bmu_divisible &&
    pv.getUsedConstants.contains ``Data.kernelRun91_exists_indexDvd_Bmu_divisible &&
    !pv.getUsedConstants.contains ``Data.exists_indexDvd_Bmu_divisible &&
    rv.getUsedConstants.contains ``Data.audit_common_q_short_only &&
    rv.getUsedConstants.contains ``Data.audit_common_q_prefix do
    throwError "COMMON_Q_SPLIT supplier guard"
  logInfo "COMMON_Q_SPLIT_GUARDS_OK"

#print axioms Data.audit_common_q_short_only
#print axioms Data.audit_common_q_prefix
#print axioms Data.audit_common_q_rejoin

open Lean in
run_cmd do
  let a ← getConstInfo `Data.span_short_ramifiedColumns
  let b ← getConstInfo `Data.run111_span_short_ramifiedColumns
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch: Data.span_short_ramifiedColumns"
  let a ← getConstInfo `Data.exists_indexDvd_Bmu_divisible
  let b ← getConstInfo `Data.kernelRun91_exists_indexDvd_Bmu_divisible
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch: Data.exists_indexDvd_Bmu_divisible"
  logInfo "RUN132_URTCommonQSplit_SUPPLIER_TYPES_OK"

open Lean in
run_cmd do
  let some v := (← getConstInfo `Data.audit_common_q_short_only).value? (allowOpaque := true) |
    throwError "RUN132 missing proof: Data.audit_common_q_short_only"
  let ds := v.getUsedConstants
  unless ds.contains `Data.run111_span_short_ramifiedColumns && !ds.contains `Data.span_short_ramifiedColumns && !ds.contains `Data.exists_indexDvd_Bmu_divisible && !ds.contains `Data.kernelRun91_exists_indexDvd_Bmu_divisible do
    throwError "RUN132 direct supplier mismatch: Data.audit_common_q_short_only"
  let some v := (← getConstInfo `Data.audit_common_q_prefix).value? (allowOpaque := true) |
    throwError "RUN132 missing proof: Data.audit_common_q_prefix"
  let ds := v.getUsedConstants
  unless ds.contains `Data.kernelRun91_exists_indexDvd_Bmu_divisible && !ds.contains `Data.exists_indexDvd_Bmu_divisible do
    throwError "RUN132 direct supplier mismatch: Data.audit_common_q_prefix"
  logInfo "RUN132_URTCommonQSplit_DIRECT_GUARDS_OK"
