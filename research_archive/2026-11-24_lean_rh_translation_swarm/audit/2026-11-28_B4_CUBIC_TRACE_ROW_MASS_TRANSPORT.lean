import New.Filling.RowDimension
import Lean

/-!
# B4 audit: direct cubic leaf transported into the actual trace-to-row-mass caller
28 November 2026. SOURCE-MATCHED / PREPARED, not native-replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read SWARM, AGENTS and HANDOFF, relevant research-state excerpts,
latest peer RUN112 f33f9e7 / 7b4b9c3 and prior trace support RUN111 59736a7.
This is the exact two-sided fallback, not a duplicate one-sided rank
derivation. The existing cubic proof from a007d118 is reused verbatim
below (blob 2d5934fb85eabe3434fdb40df762b8489f73576d); no new scalar regression claims.

Actual original source:
  New/Trace/GoodFormTransfer.lean 464999652ab3053d94e62b0da003053ed5820d41
  New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316
  New/Trace/BadShare.lean c11125394c77115db75179ba513fbcfce13e5d39.
The previous elementary cubic replacement has the same quantified
statement as the native avoidance leaf. If it elaborates, using it in
the SAME choose Q l c step preserves a common corrected tuple for V,V'
and all off-irreducible coefficient equalities. No change to either
HasGap, either rigidity hypothesis, projector decomposition, the
irreducible-support argument, or Space.exists_trace_eq.
At p=1 trace of identity is dimension, so the original row-dimension
identity follows with the new trace supplier; the original row-mass
bound then follows with the new dimension supplier, all other
Harish-Chandra degree and mass inputs retained. This is the actual
B4 mass bound, not a generic scalar test.

Executed connector source checks: 6 unique reversible identifier
edits, 3 complete inverse declaration comparisons, 12 negative
controls (missing or duplicated anchors) correctly rejected.
No test of an elaborated Lean term is implied by these checks.
Prior leaf exact text appended unchanged. Section setup from original
trace file; row-mass body differs only by declaration and supplier
names. Original and reduced dependency evidence retained. The new
direct-chain checks below are executable assertions, not observed PASS.
Local command -v lean and lake found neither. RUN109 output paths
run92_squared_star_results.json and six_root_comparison.json returned
404 on cathedral-research-state; no inference of success/failure.
Orchestrator 46164435201 is unrelated physical/integrity evidence.
No new duplicate queue job, no native rh_scan/rh_prune/rh_reduce/
rh_auto/rh_auto_frontier execution and no changes to schedules/workflows.

RUN112 one-sided common reference remains the preferred stronger
weakening if its actual corrected trace and idempotent-rank supplier
are replayed. This conservative two-sided bridge tests whether the
cubic leaf really reaches B4; it does NOT establish reference
rigidity deletion, C1 closure, global absence of generic Frobenius
theorem, or RH. In particular native LabelledColumns has a separate
use of that generic theorem. Do not count these prepared declarations
as eliminated mathematical obligations.

RESUME HERE: replay this standalone module in the existing authenticated
compact trace workspace, stop at first actual Lean diagnostic, and if
successful export constructor-inclusive graph for old/new mass roots,
checking the new cubic path and any surviving old paths (including
generic period and original trace). Do not initiate duplicate cold CI.
HANDOFF audit/integration/kernel. PARTIAL; RH OPEN.
-/

section CubicLeaf
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Polynomial Finset Nat Fint Fintype Real minpoly ComplexOrder AlgebraicClosure

namespace RHAuditCubicTrace

theorem cubic_gap {q r j : ℕ} (hq : 4 ≤ q) (hj : 0 < j) (hjr : j < r) :
    0 < 3*(q^j-1) ∧ 3*(q^j-1) < q^r-1 := by
  have hlo : q ≤ q^j := calc
    q = q^1 := by simp
    _ ≤ q^j := by gcongr <;> omega
  have hpow : q^(j+1) ≤ q^r := by gcongr <;> omega
  rw [pow_succ] at hpow
  have hm : 4*q^j ≤ q^j*q := calc
    4*q^j = q^j*4 := Nat.mul_comm _ _
    _ ≤ q^j*q := Nat.mul_le_mul_left _ hq
  omega

theorem cubic_period_zero {G : Type*} [GroupWithZero G] {ξ : G}
    {q r j : ℕ} (hq : 4 ≤ q) (hjr : j < r)
    (hξ : IsPrimitiveRoot ξ (q^r-1))
    (heq : (ξ^3)^(q^j) = ξ^3) : j = 0 := by
  by_contra hj
  have hj0 : 0 < j := by omega
  have hg := cubic_gap hq hj0 hjr
  have hN : q^r-1 ≠ 0 := by omega
  have hξ0 : ξ ≠ 0 := by
    intro hz
    have h := hξ.1
    rw [hz, zero_pow hN] at h
    exact zero_ne_one h
  have hqj : 0 < q^j := by positivity
  have he : ξ^(3*(q^j-1))*ξ^3 = ξ^3 := calc
    _ = ξ^(3*(q^j-1)+3) := (pow_add _ _ _).symm
    _ = ξ^(3*q^j) := by congr 1 <;> omega
    _ = (ξ^3)^(q^j) := pow_mul _ _ _
    _ = ξ^3 := heq
  have hp : ξ^(3*(q^j-1)) = 1 := by
    apply mul_right_cancel₀ (pow_ne_zero 3 hξ0)
    simpa only [one_mul] using he
  exact (not_le_of_gt hg.2) (Nat.le_of_dvd hg.1 (hξ.2 _ hp))

end RHAuditCubicTrace

lemma exists_labelIdem_eq_off_irreducible_direct_cubic_audit {k n a} [Field k] [Finite k] [Fintype n] (hr :
  Fintype.card n = 3 ^ (a + 1)) (hq : 9 ∣ .card k - 1) c {S T : Set k[X]} (hS : S.Subsingleton)
  (hT : T.Subsingleton) : ∃ P, (IsPrimitiveLabel (Fintype.card n) c →
  IsPrimitiveLabel (Fintype.card n) P ∧ P ∉ S ∪ T) ∧ ∀ g, ¬Irreducible g.1.charpoly →
  (labelIdem n c).coeff g = (labelIdem n P).coeff g := by_cases (fun ⟨hc, hi, ξ, hξ,
  h⟩ ↦ have ⟨χ, m, hx⟩ := (reindex_equiv (charName (faithfulChar k))).2.1.1 (by_contra fun _ ↦
    (@Nat.card_le_card_of_injective (rootsOfUnity 3 k) _ _ (c.scaleRoots ·.1 ∈ S) fun x y _ ↦ by
    choose l hl e using exists_pow_card_pow_eq_of_root (hi.map (scaleRootsEquiv _))
      (scaleRoots_aeval_eq_zero hξ) ((by grind
      [Set.Subsingleton] : c.scaleRoots x.1 = c.scaleRoots y.1) ▸ scaleRoots_aeval_eq_zero hξ)
    have hq4 : 4 ≤ Nat.card k := by
      have hq1 := @one_lt_card k _ _
      obtain ⟨m, hm⟩ := hq
      omega
    have hz : l = 0 := RHAuditCubicTrace.cubic_period_zero hq4
      (by simpa [scaleRootsEquiv, hc.2, hr] using hl) (hr ▸ h)
      (by simpa [mul_pow, ← map_pow, (mem_rootsOfUnity' ..).1] using (e ▸ pow_right_comm _ 3 _ :))
    cases hz
    aesop (add simp [IsLabel, aeval_def])).not_gt (by
    erw [IsCyclic.card_powMonoidHom_ker, Nat.card_units, gcd_eq_right (by lia)]; simp) :
    ∃ x ∈ rootsOfUnity 3 k, c.scaleRoots x ∉ _)
  ⟨_, (⟨·.scaleRoots _ congr($m) hq, hx⟩), fun g _ ↦ .symm (by_contra fun z ↦ by
  simp_all [MulEquiv.map_eq_one_iff, ← map_pow, ← labelChar_mul_det hc, mul_right_eq_self₀,
    labelIdem, IsLabel.scaleRoots, hc.1]
  choose P j i p using isCuspidal_greenTau.exists_charpoly_eq_pow z.1.2
  obtain ⟨⟨_ | _⟩⟩ := (dvd_prime_pow prime_three).1 ⟨_, by simpa [hr] using congr(natDegree $p)⟩,
    g.det_ne_zero <;> simp_all [Matrix.det_eq_sign_charpoly_coeff, pow_add, pow_mul',
    coeff_zero_eq_eval_zero, ← χ.pow_apply', MulChar.one_apply])⟩) (⟨c, ·.elim, by simp⟩)

#print axioms RHAuditCubicTrace.cubic_gap
#print axioms RHAuditCubicTrace.cubic_period_zero
#print axioms exists_labelIdem_eq_off_irreducible
#print axioms exists_labelIdem_eq_off_irreducible_direct_cubic_audit

open Lean in
run_cmd do
  let a := ``exists_labelIdem_eq_off_irreducible
  let b := ``exists_labelIdem_eq_off_irreducible_direct_cubic_audit
  let .thmInfo x ← getConstInfo a | throwError "missing original theorem"
  let .thmInfo y ← getConstInfo b | throwError "missing replacement theorem"
  unless x.levelParams == y.levelParams && x.type == y.type do
    throwError "AUDIT_CUBIC_TRACE exact type guard failed"
  unless x.value.getUsedConstants.contains ``frobenius_conj_pow_injOn &&
      !y.value.getUsedConstants.contains ``frobenius_conj_pow_injOn &&
      y.value.getUsedConstants.contains ``RHAuditCubicTrace.cubic_period_zero do
    throwError "AUDIT_CUBIC_TRACE direct value guard failed"
  for n in #[a,b,``RHAuditCubicTrace.cubic_gap,``RHAuditCubicTrace.cubic_period_zero] do
    let ax ← collectAxioms n
    unless ax.all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
      throwError "AUDIT_CUBIC_TRACE unexpected axiom {n}"
  logInfo "AUDIT_CUBIC_TRACE_LOCAL_GUARDS_OK"
end CubicLeaf

namespace Data

open Kf Matrix Module Submodule LinearMap Gf Finset SetLike GradeZero Fint
attribute [-instance] instCommRing instSemiring instCommSemiring GradeZero.instRing OneMemClass.one
  AddSubgroupClass.sub
seal eigenPart
variable {P} (D : Data P) {s s'} {V : Space D.E _ s} {V' : Space D.E _ s'}
  [∀ v, (toHCParam s (D.paramW v)).HasGap D.h] [∀ v, (toHCParam s' (D.paramW v)).HasGap D.h] (o :
  D.HasRigidLabels V) (o' : D.HasRigidLabels V')

include o o'

lemma trace_heckeOnGood_eq_cubic_audit p : trace ℂ _ (D.heckeOnGood V p) = trace ℂ _ (D.heckeOnGood V' p) := by
  let F := ((D.finite_eigenPart V ⊤).union (D.finite_eigenPart V' ⊤)).toFinset
  choose π hb using (D.exists_hecke_proj_eigenPart · F)
  choose b e using (p * π · |>.2)
  choose Q l c using fun q w ↦ (exists_labelIdem_eq_off_irreducible_direct_cubic_audit (D.card_rowIndex.trans
    D.r_pow.choose_spec) (D.dvd_card_resField_sub_one w).1 · (o q w) (o' q w))
  have E {s} W [Module.Finite ℂ (@D.principalForms _ s W)] (m : D.occurringLabels W ≤
    D.occurringLabels V ⊔ D.occurringLabels V' ∧ ∀ d ∉ F,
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
  simp [E V, E V', trace_eq_sum_inner _ (stdOrthonormalBasis ..), ← e, asAlgebraHom_eq_sum_support,
    inner_sum, inner_smul_right, univ.sum_comm, ← mul_sum, -MulMemClass.coe_mul]
  congr! 5 with q _ g h k
  let ⟨i, hi⟩ : ∃ i, Irreducible (g i).1.charpoly := by contrapose! h; simp [e₀, tupleIdem, ← c, h]
  refine (Space.exists_trace_eq (h := k.1 * _) (B := D.h₂) (by cases D.m_pow; simp [towerDeg,
    P.card_infinitePlace_E, parity_simps, *]) (finrank_eq_two_mul_card_infinitePlace D.E ▸
    D.nat_le_of_hasLogBound) ?_ _ D.h D.le_of_hasLogBound).elim fun _ Z ↦ by
    simp at Z; erw [Z, Z] <;> apply_rules [isCuspKernel_paramW]
  rintro _ ⟨_, ⟨b, hb, ⟨⟩⟩, ⟨⟩⟩
  obtain ⟨t : GL _ (LocInt _), ht⟩ := mem_Kf_iff.1 (liftResidue g * b).2 (D.chosen i)
  erw [← mul_one g, ← hb, ← reduceFamily_liftResidue g, ← map_mul, show reduceFamily _ _ i =
    _ from reduceAt_eq_of_atPlace ht.symm, charpoly_map] at hi
  constructor; erw [← ht.trans (c := Gf.atPlace _ _) (by simp [mem_trivialOn.1 k.2]), charpoly_map]
  exact t.1.charpoly_monic |> fun m ↦
    m.irreducible_iff_irreducible_map_fraction_map.1 (m.irreducible_of_irreducible_map _ _ hi)

omit o o'

lemma finrank_rows_eq_finrank_goodForms_cubic_audit (j : D.LiftIndex) : D.rowDim =
    finrank ℂ (D.goodForms (D.spaceW j)) := by
  simpa using D.trace_heckeOnGood_eq_cubic_audit D.hasRigidLabels_spaceY_zero (D.hasRigidLabels_spaceW j) 1

end Data

variable {P} (D : Data P)

lemma Data.finrank_rows_le_mass_cubic_audit : D.rowDim ≤
  Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  obtain ⟨⟨_, _, h⟩, A⟩ := exists_isHCParam_of_hasGap D.hasGap_signsY_paramW,
    D.classAut_eq_bot_of_le_chosenLevel (n := D.RowIndex) le_rfl D.nat_le_of_hasLogBound
  grw [D.finrank_rows_eq_finrank_goodForms_cubic_audit ⟨_, D.nat_le_of_hasLogBound, le_rfl⟩,
    Submodule.finrank_le]
  erw [← (Space.algFormEquiv _ h _).finrank_eq, finrank_levelSpace_smoothFormRep A, Nat.cast_mul,
    card_classes_eq_classSum A, classSum_one_of_le levelOf_le_Kf, relIndex_levelOf,
    classSum_stdRatPoints_eq_mass, Module.finrank_pi, ← h.prod_formalDegree]
  simpa [Filling.besselDegree, (D.filling_fits.1 _).1, ↓card_rowIndex,
    Orbital.harish_chandra_degree_and_orbital, h.hasGap] using by linarith

open Lean in
run_cmd do
  for (a,b) in #[
      (``Data.trace_heckeOnGood_eq, ``Data.trace_heckeOnGood_eq_cubic_audit),
      (``Data.finrank_rows_eq_finrank_goodForms, ``Data.finrank_rows_eq_finrank_goodForms_cubic_audit),
      (``Data.finrank_rows_le_mass, ``Data.finrank_rows_le_mass_cubic_audit)] do
    let .thmInfo x ← getConstInfo a | throwError "missing original {a}"
    let .thmInfo y ← getConstInfo b | throwError "missing replacement {b}"
    unless x.levelParams == y.levelParams && x.type == y.type do
      throwError "B4 cubic transport exact type mismatch {a} {b}"
    for n in #[a,b] do
      unless (← collectAxioms n).all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
        throwError "B4 cubic transport unexpected axiom {n}"
  for (root, old, new) in #[
      (``Data.trace_heckeOnGood_eq_cubic_audit, ``exists_labelIdem_eq_off_irreducible,
        ``exists_labelIdem_eq_off_irreducible_direct_cubic_audit),
      (``Data.finrank_rows_eq_finrank_goodForms_cubic_audit, ``Data.trace_heckeOnGood_eq,
        ``Data.trace_heckeOnGood_eq_cubic_audit),
      (``Data.finrank_rows_le_mass_cubic_audit, ``Data.finrank_rows_eq_finrank_goodForms,
        ``Data.finrank_rows_eq_finrank_goodForms_cubic_audit)] do
    let .thmInfo t ← getConstInfo root | throwError "missing root {root}"
    unless t.value.getUsedConstants.contains new && !t.value.getUsedConstants.contains old do
      throwError "B4 cubic transport direct edge mismatch {root}"
  logInfo "AUDIT_B4_CUBIC_ROW_MASS_DIRECT_GUARDS_OK"

#print axioms Data.trace_heckeOnGood_eq_cubic_audit
#print axioms Data.finrank_rows_eq_finrank_goodForms_cubic_audit
#print axioms Data.finrank_rows_le_mass_cubic_audit
