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

open Lean in
run_cmd do
  for n in #[``kernelRun88_conj_only, ``kernelRun88_integral_only] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN89 helper unexpected axiom"
    let some v := (← getConstInfo n).value? (allowOpaque := true) | throwError "missing proof"
    if v.getUsedConstants.contains ``exists_mul_mem_integralAbove then throwError "old supplier shortcut"
  logInfo "RUN89_HELPER_GUARDS_OK"
#print axioms kernelRun88_conj_only
#print axioms kernelRun88_integral_only
