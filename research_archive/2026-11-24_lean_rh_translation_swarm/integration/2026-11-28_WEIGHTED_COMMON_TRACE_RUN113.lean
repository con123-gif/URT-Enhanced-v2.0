import RHCommonReferenceRun112
import Lean

/-!
# Integration RUN113 — weighted trace junction for C1 and B4
28 November 2026. SOURCE-MATCHED / PREPARED, NOT native replayed. RH OPEN.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34; latest ledger read.
Read AGENTS, SWARM, HANDOFF, expansion, research-state/protocol excerpts.
Peer 7b4b9c3 generic rank kernel reports native exit 0; editor 2561b00d
total rank and audit b115cf39 cubic fallback are prepared, not replayed.
Native GoodFormTransfer 464999652ab3053d94e62b0da003053ed5820d41,
LabelRigidity 029e19bd0d69fc081a6edb9feb2702260134e0d1,
FitTwistsExist da769eba595af2f883eed9b82dbd322a521aea14,
RowDimension 5f8292b806de0cc8a11c560b573efb6ec7fe7316.
RUN112 core blob 3e983930d61e29766e972ff78a6d9806895a7af2, editor 3abeeb1158c25a894878d9ebdbd2b17ae35e45ac, RUN111 e5ae9e5cd02ba1eecb1f9637b5376443eec640c7.

Math: choose common Hecke projectors pi_q on the finite union F of
occurring eigensystems. Let p act on each target eigenvector by zero
or identity. Then (p*pi_q) is idempotent on target, since eigenspaces
span and each vector in one is fixed or killed. As in the original
trace proof choose local corrected labels avoiding the source labels
(the same source set in both avoidance slots). Source correction is
zero independently of p. On target each represented central tuple
idempotent commutes with p*pi_q. Its product with that idempotent
has trace equal to its image dimension. Thus

 Re tr(heckeOnGood V' p) - Re tr(heckeOnGood V p)
    = sum_(q,c) rank((p*pi_q)|V' * rho_V'(corrected c)) >= 0.

p=1 gives total row rank (B4); p=one common spectral projector gives
pointwise rank (C1). Off-reference j use source rigidity W_j only,
j=m is reflexive. This supplies ReferenceLiftRankRun112 and its
actual fit-family caller. No new arithmetic premise; general p
restriction is essential (p=-1 reverses the sign for nonzero correction).
No Hermitian hypothesis. C2 two-sided determinant and all native
primitive trace, label, Selmer, rank-one, denominator, mass suppliers
remain. No claim of global dependency deletion or full RH.

Executed 13 exact source anchor/extraction and reversible edit
checks in connector JS. Initial write got branch-head conflict 409;
reread head 3c071d55 (nonoverlapping acceleration commit) and source
blobs before retry. lean/lake unavailable. Native assertions below
are unexecuted. No rh_scan/prune/reduce/auto/frontier, graph or CI PASS.
No duplicate cold queue, no schedule change. Preserve old/new graphs.

RESUME HERE: in authenticated compact trace cache compile existing
RUN112 corrected_trace module, then this exact file named
RHWeightedTraceRun113; stop at first actual diagnostic, or on success
export old/new fit-family and mass constructor-inclusive dependency
graphs with original statement/axiom evidence. HANDOFF integration,
editor, audit, kernel. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Kf Matrix Module Submodule LinearMap Gf Finset SetLike GradeZero Fint
attribute [-instance] instCommRing instSemiring instCommSemiring GradeZero.instRing OneMemClass.one
  AddSubgroupClass.sub

namespace RHIntegrationRank113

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

end RHIntegrationRank113

namespace Data
seal eigenPart
variable {P} (D : Data P)

/-- Compact port of the pinned noncompact projection trace identity. -/
lemma trace_heckeOnGood_eq_finrank_run113 {s} (W : Space D.E D.RowIndex s)
    [∀ v, (toHCParam s (D.paramW v)).HasGap D.h]
    {T : D.heckeAlgebra} {q : FinPlace D.E × ℕ → ℂ}
    (hT : ∀ d : FinPlace D.E × ℕ → ℂ, ∀ y ∈ D.eigenPart W d,
      T.1 W y = if d = q then y else 0) :
    trace ℂ (D.goodForms W) (D.heckeOnGood W T) =
      finrank ℂ (D.goodForms W ⊓ D.eigenPart W q : Submodule ℂ (D.principalForms W)) := by
  classical
  have h_le : ⨆ d, D.eigenPart W d ≤ (D.eigenPart W q).comap (T.1 W) := by
    refine iSup_le fun d y hy ↦ ?_
    rw [mem_comap, hT d y hy]
    aesop
  have h_proj : IsProj ((D.goodForms W ⊓ D.eigenPart W q).comap (D.goodForms W).subtype)
      (D.heckeOnGood W T) := by
    refine ⟨fun y ↦ mem_inf.2 ⟨(D.heckeOnGood W T y).prop,
      h_le ((D.iSup_eigenPart W).ge mem_top)⟩,
      fun y ⟨_, hy_eigen⟩ ↦ Subtype.ext ?_⟩
    change T.1 W y = (y : D.principalForms W)
    rw [hT q y hy_eigen, if_pos rfl]
  rw [h_proj.trace, (comapSubtypeEquivOfLe inf_le_left).finrank_eq]

variable {s s'} {V : Space D.E _ s} {V' : Space D.E _ s'}
  [∀ v, (toHCParam s (D.paramW v)).HasGap D.h]
  [∀ v, (toHCParam s' (D.paramW v)).HasGap D.h]
  (o : D.HasRigidLabels V)
include o

lemma trace_heckeOnGood_re_le_sourceRigid_run113 (p : D.heckeAlgebra)
    (hP : ∀ d : FinPlace D.E × ℕ → ℂ, ∀ v ∈ D.eigenPart V' d,
      p.1 V' v = 0 ∨ p.1 V' v = v) :
    (trace ℂ _ (D.heckeOnGood V p)).re ≤
      (trace ℂ _ (D.heckeOnGood V' p)).re := by
  classical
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
  have hp (q) : IsIdempotentElem ((p * π q).1 V') := by
    change (p * π q).1 V' * (p * π q).1 V' = (p * π q).1 V'
    refine eqLocus_eq_top.1 (top_unique (D.iSup_eigenPart V' ▸ iSup_le fun d v ev ↦ ?_))
    have hv : (p * π q).1 V' v = 0 ∨ (p * π q).1 V' v = v := by
      by_cases hd : d ∈ F
      · have hh := hb q d (Finset.mem_insert_of_mem hd) v ev
        change p.1 V' ((π q).1 V' v) = 0 ∨ p.1 V' ((π q).1 V' v) = v
        rw [hh]
        split_ifs
        · exact hP d v ev
        · simp
      · have hm : D.eigenPart V' d = ⊥ := by
          by_contra hn
          exact hd (by simp [F, top_inf_eq, hn])
        have hz : v = 0 := by simpa [hm] using ev
        simp [hz]
    change ((p * π q).1 V' * (p * π q).1 V') v = (p * π q).1 V' v
    rw [Module.End.mul_apply]
    rcases hv with hv | hv <;> simp [hv]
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
    exact RHIntegrationRank113.trace_mul_re_nonneg (hp q) hi
      (D.commute_heckeAlgebra_principalRep V' (p * π q) (tupleIdem D.RowIndex fun w ↦ Q q w (a w)))
  have T := D.corrected_trace_run112 (V := V) (V' := V') p F π Q c
  rw [← E V] at T
  simp only [map_sub, mul_sub, sum_sub_distrib] at T
  rw [← E0 V'] at T
  have hr := congrArg Complex.re T
  simp only [Complex.sub_re] at hr
  have hle : (trace ℂ _ (D.heckeOnGood V p)).re ≤
      (trace ℂ _ (D.heckeOnGood V' p)).re := by linarith
  exact hle

lemma finrank_goodForms_inf_eigenPart_le_sourceRigid_run113 (q : FinPlace D.E × ℕ → ℂ) :
    finrank ℂ (D.goodForms V ⊓ D.eigenPart V q : Submodule ℂ (D.principalForms V)) ≤
    finrank ℂ (D.goodForms V' ⊓ D.eigenPart V' q : Submodule ℂ (D.principalForms V')) := by
  classical
  let F := ((D.finite_eigenPart V ⊤).union (D.finite_eigenPart V' ⊤)).toFinset
  obtain ⟨T, hT⟩ := D.exists_hecke_proj_eigenPart q F
  have h_proj {s : D.RowIndex → ℤˣ} (W : Space D.E D.RowIndex s)
      (hF : ∀ d ∉ F, D.eigenPart W d = ⊥) (d : FinPlace D.E × ℕ → ℂ) :
      ∀ y ∈ D.eigenPart W d, T.1 W y = if d = q then y else 0 := fun y hy ↦ by
    by_cases hd : d ∈ F
    · exact hT d (Finset.mem_insert_of_mem hd) y hy
    · simp [(Submodule.mem_bot ℂ).1 ((hF d hd).le hy)]
  have hV := h_proj V (by simp +contextual [F, top_inf_eq])
  have hV' := h_proj V' (by simp +contextual [F, top_inf_eq])
  have hT' : ∀ d : FinPlace D.E × ℕ → ℂ, ∀ v ∈ D.eigenPart V' d,
      T.1 V' v = 0 ∨ T.1 V' v = v := by
    intro d v hv
    rw [hV' d v hv]
    split_ifs <;> simp
  have h_trace := D.trace_heckeOnGood_re_le_sourceRigid_run113 o T hT'
  rw [D.trace_heckeOnGood_eq_finrank_run113 V hV,
    D.trace_heckeOnGood_eq_finrank_run113 V' hV'] at h_trace
  exact_mod_cast h_trace

omit o

lemma referenceLiftRank_run113 : D.ReferenceLiftRankRun112 := by
  intro j hj q
  exact D.finrank_goodForms_inf_eigenPart_le_sourceRigid_run113
    (V := D.spaceW j) (V' := D.spaceW D.refLiftRun112) (D.hasRigidLabels_spaceW j) q

lemma finrank_rows_le_mass_weighted_run113 : D.rowDim ≤
    Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  apply D.finrank_rows_le_mass_reference_run112
  have h := D.trace_heckeOnGood_re_le_sourceRigid_run113
    (V := D.spaceY 0) (V' := D.spaceW D.refLiftRun112)
    D.hasRigidLabels_spaceY_zero 1 (by intro d v hv; simp)
  simpa using h
end Data

lemma exists_isFitFamily_weighted_run113 {P} (D : Data P) : ∃ θ, D.IsFitFamily θ :=
  exists_isFitFamily_reference_run112 D D.referenceLiftRank_run113

#print axioms Data.trace_heckeOnGood_re_le_sourceRigid_run113
#print axioms Data.finrank_goodForms_inf_eigenPart_le_sourceRigid_run113
#print axioms Data.referenceLiftRank_run113
#print axioms Data.finrank_rows_le_mass_weighted_run113
#print axioms exists_isFitFamily_weighted_run113

open Lean in
run_cmd do
  for (a,b) in #[
    (``exists_isFitFamily, ``exists_isFitFamily_weighted_run113),
    (``Data.finrank_rows_le_mass, ``Data.finrank_rows_le_mass_weighted_run113)] do
    let .thmInfo x ← getConstInfo a | throwError "missing original {a}"
    let .thmInfo y ← getConstInfo b | throwError "missing candidate {b}"
    unless x.levelParams == y.levelParams && x.type == y.type do
      throwError "RUN113 type mismatch {a} {b}"
  for n in #[``Data.trace_heckeOnGood_re_le_sourceRigid_run113,
    ``Data.finrank_goodForms_inf_eigenPart_le_sourceRigid_run113,
    ``Data.referenceLiftRank_run113, ``Data.finrank_rows_le_mass_weighted_run113,
    ``exists_isFitFamily_weighted_run113] do
    unless (← collectAxioms n).all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
      throwError "RUN113 unexpected axiom {n}"
  let .thmInfo t ← getConstInfo ``Data.trace_heckeOnGood_re_le_sourceRigid_run113 |
    throwError "missing weighted trace"
  unless t.value.getUsedConstants.contains ``Data.corrected_trace_run112 &&
    !t.value.getUsedConstants.contains ``Data.trace_heckeOnGood_eq do
    throwError "RUN113 stale weighted trace"
  logInfo "RUN113_LOCAL_GUARDS_OK"
