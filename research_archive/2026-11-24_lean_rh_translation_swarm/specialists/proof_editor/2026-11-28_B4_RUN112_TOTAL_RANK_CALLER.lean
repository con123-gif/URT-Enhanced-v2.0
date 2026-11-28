import RHCommonReferenceRun112

/-!
# Editor — actual total rank supplier for RUN112 row mass

28 November 2026. SOURCE-MATCHED / PREPARED; NOT compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Native GoodFormTransfer 464999652ab3053d94e62b0da003053ed5820d41; RowDimension 5f8292b806de0cc8a11c560b573efb6ec7fe7316.
Reuse RUN112 integration 3e983930d61e29766e972ff78a6d9806895a7af2
(commit f33f9e7b24f676e06db9bc3f992ef1d96bc4575d).
The peer generic rank kernel 7b4b9c3 is checked by that lane; audit
b115cf39 prepares the conservative two-rigidity fallback. Neither
contains this proposed native total-rank supplier. Do not repeat them.

## Mathematical proof and implementation
Use the SAME native common Hecke elements pi_q and the SAME all-place
label correction as the original trace argument. Feed the source
occurring-label set into BOTH avoidance slots: S union S = S.
This preserves the exact source proof of vanishing (E, one identifier
change), with no reference-side rigid-label hypothesis. On the
target do NOT try to prove the correction vanishes. The uncorrected
trace decomposes over the finite union F of occurring systems.
The target correction has nonnegative real trace because each term
pi_q rho(tupleIdem corrected) is a product of commuting idempotents.
Trace of that term is its image dimension (Mathlib IsProj.trace).
The whole correction sum is not necessarily idempotent.
Use RUN112 corrected_trace_run112 directly for the difference,
then take real parts and subtract the nonnegative correction:
  dim goodForms(V) = dim goodForms(V') - sum_(q,c) rank correction(q,c).
No new arithmetic hypothesis. Exact row-mass caller now uses the
new total-rank inequality as its sole hRow premise. No claim of
reference rigidity removed globally; C1 still requires pointwise
support; C2 retains two-sided determinant transfer. All original
trace, arithmetic, gap, projector and class-mass suppliers preserved.

## Reproduction
In the existing authenticated compact trace workspace, copy the
exact RUN112 integration file to RHCommonReferenceRun112.lean, compile
it to RHCommonReferenceRun112.olean on LEAN_PATH, then compile this file
with the same lake env lean. Do not import Main or the claimed RH.
This is an extension, not a duplicate replay registration.
The local container has no lean/lake executable. Shared RUN109 receipt
paths both returned 404; no verdict. Source comparison executed in
connector JS: 8/8 anchors and 1 reversible exact source edit passed.
No native tests or new axiom/graph evidence. The executable assertions
below are pending, not observed results. No new job or schedule changes.
RESUME HERE: compile this extension after existing RUN112 corrected trace
module, stop at first diagnostic, export old/new row-mass constructor-
inclusive dependency graphs on success. HANDOFF integration/kernel/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Kf Matrix Module Submodule LinearMap Gf Finset SetLike GradeZero Fint
attribute [-instance] instCommRing instSemiring instCommSemiring GradeZero.instRing OneMemClass.one
  AddSubgroupClass.sub

namespace RHProofEditorRank

theorem trace_mul_re_nonneg {M : Type*} [AddCommGroup M] [Module ℂ M]
    [Module.Finite ℂ M] {A B : End ℂ M} (ha : IsIdempotentElem A)
    (hb : IsIdempotentElem B) (hc : Commute A B) :
    0 ≤ (trace ℂ M (A * B)).re := by
  have hi : IsIdempotentElem (A * B) := by
    change (A * B) * (A * B) = A * B
    calc
      (A * B) * (A * B) = A * (B * A) * B := by simp only [mul_assoc]
      _ = A * (A * B) * B := by rw [hc.eq]
      _ = (A * A) * (B * B) := by simp only [mul_assoc]
      _ = A * B := by rw [ha.eq, hb.eq]
  rw [hi.isProj_range.trace]
  simp

end RHProofEditorRank

namespace Data

seal eigenPart
variable {P} (D : Data P) {s s'} {V : Space D.E _ s} {V' : Space D.E _ s'}
  [∀ v, (toHCParam s (D.paramW v)).HasGap D.h]
  [∀ v, (toHCParam s' (D.paramW v)).HasGap D.h] (o : D.HasRigidLabels V)

include o

lemma finrank_goodForms_le_sourceRigid_editor :
    finrank ℂ (D.goodForms V) ≤ finrank ℂ (D.goodForms V') := by
  let p : D.heckeAlgebra := 1
  let F := ((D.finite_eigenPart V ⊤).union (D.finite_eigenPart V' ⊤)).toFinset
  choose π hb using (D.exists_hecke_proj_eigenPart · F)
  choose Q l c using fun q w ↦ (exists_labelIdem_eq_off_irreducible (D.card_rowIndex.trans
    D.r_pow.choose_spec) (D.dvd_card_resField_sub_one w).1 · (o q w) (o q w))
  have E {s} W [Module.Finite ℂ (@D.principalForms _ s W)] (m : D.occurringLabels W ≤
    D.occurringLabels V ⊔ D.occurringLabels V ∧ ∀ d ∉ F,
    D.eigenPart W d = ⊥ := by simp +contextual [F, top_inf_eq]) : trace ℂ _ (D.heckeOnGood W p) =
    trace ℂ _ (∑ q ∈ F, (p * π q).1 W * (D.principalRep W).asAlgebraHom
    (D.e₀ - ∑ c ∈ D.goodTupleFamilies, tupleIdem D.RowIndex fun w ↦ Q q w (c w))) :=
    ((trace_comp_comm' (rangeRestrict _) ((goodForms ..).subtype ∘ₗ _)).trans (congrArg
    _ (ext fun _ ↦ (D.isCentralProj_e₀.1.map _).isProj_range.codRestrict_apply_cod _))).symm.trans
    (congrArg _ (eqLocus_eq_top.1 (top_unique (D.iSup_eigenPart W ▸ iSup_le fun d v e ↦ by
    cases em' (d ∈ F); simp_all
    simp [-map_sub, hb _ d, principalRep_mem_eigenPart, *, apply_ite]
    simp; rw [← map_sum, sum_eq_zero fun c h ↦ ((mem_filter.1 (Fintype.mem_piFinset.1
      (mem_map_equiv.1 h) 0)).2.2.imp (l d ⟨0, ·⟩ _)).elim fun w a ↦ piTensorElem_apply_eq_zero _
      (by_contra (a.2 <| m.1 d _ ⟨a.1, v, e, ·⟩))]; simp; rfl))))
  have E0 {s} W [Module.Finite ℂ (@D.principalForms _ s W)]
      (m : ∀ d ∉ F, D.eigenPart W d = ⊥ := by simp +contextual [F, top_inf_eq]) :
      trace ℂ _ (D.heckeOnGood W p) =
      trace ℂ _ (∑ q ∈ F, (p * π q).1 W * (D.principalRep W).asAlgebraHom D.e₀) :=
    ((trace_comp_comm' (rangeRestrict _) ((goodForms ..).subtype ∘ₗ _)).trans (congrArg
    _ (ext fun _ ↦ (D.isCentralProj_e₀.1.map _).isProj_range.codRestrict_apply_cod _))).symm.trans
    (congrArg _ (eqLocus_eq_top.1 (top_unique (D.iSup_eigenPart W ▸ iSup_le fun d v e ↦ by
    cases em' (d ∈ F) <;> simp_all [hb _ d, principalRep_mem_eigenPart, apply_ite]))))
  have hp (q) : IsIdempotentElem ((π q).1 V') := by
    change (π q).1 V' * (π q).1 V' = (π q).1 V'
    refine eqLocus_eq_top.1 (top_unique (D.iSup_eigenPart V' ▸ iSup_le fun d v ev ↦ ?_))
    by_cases hd : d ∈ F
    · have hh := hb q d (Finset.mem_insert_of_mem hd) v ev
      change ((π q).1 V' * (π q).1 V') v = (π q).1 V' v
      rw [Module.End.mul_apply, hh]
      split_ifs <;> simp_all
    · have hm : D.eigenPart V' d = ⊥ := by
        by_contra hn
        exact hd (by simp [F, top_inf_eq, hn])
      have hv : v = 0 := by simpa [hm] using ev
      simp [hv]
  have Cnonneg : 0 ≤ (trace ℂ _ (∑ q ∈ F, (p * π q).1 V' *
      (D.principalRep V').asAlgebraHom
        (∑ a ∈ D.goodTupleFamilies, tupleIdem D.RowIndex fun w ↦ Q q w (a w)))).re := by
    change 0 ≤ Complex.reLm (trace ℂ _ (∑ q ∈ F, (p * π q).1 V' *
      (D.principalRep V').asAlgebraHom
        (∑ a ∈ D.goodTupleFamilies, tupleIdem D.RowIndex fun w ↦ Q q w (a w))))
    simp only [map_sum, mul_sum]
    apply Finset.sum_nonneg
    intro q hq
    apply Finset.sum_nonneg
    intro a ha
    have hi := (isCentralProj_tupleIdem (n := D.RowIndex) (fun w ↦ Q q w (a w))).1.map
      (D.principalRep V').asAlgebraHom
    simpa [p] using RHProofEditorRank.trace_mul_re_nonneg (hp q) hi
      (D.commute_heckeAlgebra_principalRep V' (π q) (tupleIdem D.RowIndex fun w ↦ Q q w (a w)))
  have T := D.corrected_trace_run112 (V := V) (V' := V') p F π Q c
  rw [← E V] at T
  simp only [map_sub, mul_sub, sum_sub_distrib] at T
  rw [← E0 V'] at T
  have hr := congrArg Complex.re T
  simp only [Complex.sub_re] at hr
  have hle : (trace ℂ _ (D.heckeOnGood V p)).re ≤
      (trace ℂ _ (D.heckeOnGood V' p)).re := by linarith
  simpa [p] using hle

omit o

end Data

lemma Data.finrank_rows_le_mass_sourceRigid_editor {P} (D : Data P) : D.rowDim ≤
    Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  apply D.finrank_rows_le_mass_reference_run112
  exact D.finrank_goodForms_le_sourceRigid_editor
    (V := D.spaceY 0) (V' := D.spaceW D.refLiftRun112) D.hasRigidLabels_spaceY_zero

#print axioms RHProofEditorRank.trace_mul_re_nonneg
#print axioms Data.finrank_goodForms_le_sourceRigid_editor
#print axioms Data.finrank_rows_le_mass_sourceRigid_editor

open Lean in
run_cmd do
  let .thmInfo a ← getConstInfo ``Data.finrank_rows_le_mass | throwError "original mass missing"
  let .thmInfo b ← getConstInfo ``Data.finrank_rows_le_mass_sourceRigid_editor |
    throwError "new mass missing"
  unless a.levelParams == b.levelParams && a.type == b.type do
    throwError "editor mass original type mismatch"
  let .thmInfo c ← getConstInfo ``Data.finrank_goodForms_le_sourceRigid_editor |
    throwError "rank supplier missing"
  unless c.value.getUsedConstants.contains ``Data.corrected_trace_run112 &&
      !c.value.getUsedConstants.contains ``Data.trace_heckeOnGood_eq &&
      !c.value.getUsedConstants.contains ``Data.hasRigidLabels_spaceW do
    throwError "editor rank direct supplier guard"
  unless b.value.getUsedConstants.contains ``Data.finrank_goodForms_le_sourceRigid_editor &&
      !b.value.getUsedConstants.contains ``Data.finrank_rows_eq_finrank_goodForms do
    throwError "editor mass direct supplier guard"
  for n in #[``RHProofEditorRank.trace_mul_re_nonneg, ``Data.finrank_goodForms_le_sourceRigid_editor,
      ``Data.finrank_rows_le_mass_sourceRigid_editor] do
    unless (← collectAxioms n).all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
      throwError "editor unexpected axiom {n}"
  logInfo "EDITOR_SOURCE_RIGID_ROW_MASS_LOCAL_GUARDS_OK"
