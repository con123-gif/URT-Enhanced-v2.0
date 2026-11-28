import New.Selmer.FitTwistsExist
import New.Filling.RowDimension
import Lean

/-!
# Integration RUN112 — common reference-space, one-sided trace transfer
28 November 2026. SOURCE-MATCHED HUMAN DERIVATION / native candidates PREPARED.
RH OPEN. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Mission/spine/ledger blobs
3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,
579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, expansion and latest peer commits.
This follows editor 999dc629 (source-only rigidity for total row rank),
audit a007d118 (cubic separation), and integration C1 trace port 59736a7e.

## Common junction
The reference in BOTH actual callers is the maximal lift j*=m:
LiftIndex is Icc 1 m and the second inequality is reflexivity.
The row mass proof uses Y0 -> W_m; the C1 support proof uses W_j -> W_m.
C1 only needs nonzero source eigenspace implies nonzero reference
eigenspace, not equality of ranks, traces, or determinants. The j=m
case is identity and requires no rigidity at all. Hence one one-sided
label-correction mechanism handles BOTH callers, with source rigidity
only on Y0 and W_j for j != m. Reference W_m rigidity is not required
for these local arguments. C2 determinant transport and other callers
still need the two-sided theorem; no global deletion inferred.

For each q and space X, let P_X be the common Hecke projector onto
the q-part, chosen on the finite union of occurring systems.
For each good tuple c choose corrected tuple Q(q,c), using native
BadShare with target avoidance set empty and source avoidance set
occurringLabels V q w. Use the same all-place choice as native
trace_heckeOnGood_eq: at least one primitive position in each good
tuple makes its corrected product kill the source q-part.
On reducible local charpolys the coefficients are identical at
every position, so the difference has support only where SOME
component is irreducible. This is exactly the original support
proof, independent of either rigidity. The corrected trace theorem
below extracts that actual proof with its coefficient premise.
Use F={q}, p=1, and pi constantly the common projector.

Let A_X=P_X rho_X(e0), B_X=sum_c P_X rho_X(tupleIdem Q(q,c)).
Every summand of B_X is an idempotent: its two factors are
idempotent and commute by commute_heckeAlgebra_principalRep.
They need not be pairwise orthogonal; B_X itself need not be an
idempotent. A_X is idempotent with image goodForms intersect
eigenPart(q). B_V=0. Corrected trace transfer and trace linearity yield

  dim E_q(W_m) - dim E_q(V)
    = sum_c rank(P_W_m rho_W_m(tupleIdem Q(q,c))) >= 0.

The trace of an idempotent is its rank by image/kernel splitting.
No Hermitian or positivity assumption on general Hecke traces.
Sum over the finite union for V=Y0: goodForms is invariant under
the projectors, which resolve identity by iSup_eigenPart, and
eigenspaces outside the union vanish. This gives the total row rank
inequality. For V=W_j use just the single q inequality, with identity
at j=m. The two downstream conditional caller candidates retain ALL
other native premises. ReferenceLiftRankRun112 demands the q-wise
inequality only for j != m; the actual total row rank remains an
explicit premise until the finite sum is natively implemented.

## Source and scope
New/Trace/GoodFormTransfer.lean 464999652ab3053d94e62b0da003053ed5820d41:
the final block of the original proof is extracted with only E V and
E V' rewrites removed, since the new conclusion is the corrected trace
equality itself. All local irreducibility, field and scale guards remain.
New/Trace/BadShare.lean c11125394c77115db75179ba513fbcfce13e5d39,
New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825,
Lib/LocalGL/Green/LabelIdempotents.lean 15901cb83be961651cb7d38dee539d839dd9d91a,
New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0,
New/Trace/LabelRigidity.lean 029e19bd0d69fc081a6edb9feb2702260134e0d1:
local coefficient, common projector, idempotence, good tuple and
retained source rigidity. New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316,
New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14: original bodies
with one explicit conditional premise and one supplier substitution each.
No original RH, trace equality, or original fit/mass theorem as shortcut.
One-sided rank native proof still missing; human derivation given above.

Connector JS executed 5 exact reversible source edits and
10 missing/duplicated-anchor negative controls. Initial generation
rejected a nonunique reverse hRow anchor; tightened to grw [hRow,.
Local command -v lean and lake found neither. RUN109 actual
run92_squared_star_results.json and six_root_comparison.json under
compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
both returned 404: no verdict. No new job, duplicated cold build, native
rh_scan/prune/reduce/auto/frontier, graph, axiom or compilation PASS.
Preserve original/reduced graphs and all remaining A/B/C/D/E gaps.

RESUME HERE: compile corrected_trace_run112 FIRST in authenticated
compact trace cache; compare complete graph with the original trace
support portion. Then implement common projector and source-only
local choice rank proof (F singleton) and feed both conditional
callers. Require standard axioms, exact original-statement bridges
and constructor-inclusive old/new graphs. Report any remaining old
indirect paths, especially reference rigidity.
HANDOFF integration/editor/audit/Galois/kernel. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

namespace Data
open Kf Matrix Module Submodule LinearMap Gf Finset SetLike GradeZero Fint Polynomial
attribute [-instance] instCommRing instSemiring instCommSemiring GradeZero.instRing OneMemClass.one
  AddSubgroupClass.sub

section CorrectedTrace
variable {P} (D : Data P) {s s'} {V : Space D.E _ s} {V' : Space D.E _ s'}
  [∀ v, (toHCParam s (D.paramW v)).HasGap D.h]
  [∀ v, (toHCParam s' (D.paramW v)).HasGap D.h]

/-- Native support-transfer core with no label rigidity premise. -/
lemma corrected_trace_run112 (p : D.heckeAlgebra)
    (F : Finset (FinPlace D.E × ℕ → ℂ))
    (π : (FinPlace D.E × ℕ → ℂ) → D.heckeAlgebra)
    (Q : ∀ (_ : FinPlace D.E × ℕ → ℂ) (w : Σ i, D.ChosenPlace i),
      Polynomial (ResField (D.chosen w)) → Polynomial (ResField (D.chosen w)))
    (c : ∀ q w a (g : GL D.RowIndex (ResField (D.chosen w))),
      ¬Irreducible g.1.charpoly →
      (labelIdem D.RowIndex a).coeff g = (labelIdem D.RowIndex (Q q w a)).coeff g) :
    trace ℂ _ (∑ q ∈ F, (p * π q).1 V * (D.principalRep V).asAlgebraHom
      (D.e₀ - ∑ a ∈ D.goodTupleFamilies, tupleIdem D.RowIndex fun w ↦ Q q w (a w))) =
    trace ℂ _ (∑ q ∈ F, (p * π q).1 V' * (D.principalRep V').asAlgebraHom
      (D.e₀ - ∑ a ∈ D.goodTupleFamilies, tupleIdem D.RowIndex fun w ↦ Q q w (a w))) := by
  choose b e using (p * π · |>.2)
  simp [trace_eq_sum_inner _ (stdOrthonormalBasis ..), ← e, asAlgebraHom_eq_sum_support,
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
end CorrectedTrace

variable {P} (D : Data P)

/-- Both original callers use the maximal lift. -/
abbrev refLiftRun112 : D.LiftIndex := ⟨D.m, D.nat_le_of_hasLogBound, le_rfl⟩

/-- Pointwise rank premise only off the reference itself. -/
def ReferenceLiftRankRun112 : Prop :=
  ∀ (j : D.LiftIndex), j ≠ D.refLiftRun112 → ∀ (q : FinPlace D.E × ℕ → ℂ),
    finrank ℂ (D.goodForms (D.spaceW j) ⊓ D.eigenPart (D.spaceW j) q :
      Submodule ℂ (D.principalForms (D.spaceW j))) ≤
    finrank ℂ (D.goodForms (D.spaceW D.refLiftRun112) ⊓
      D.eigenPart (D.spaceW D.refLiftRun112) q :
      Submodule ℂ (D.principalForms (D.spaceW D.refLiftRun112)))

lemma support_to_reference_run112 (hRank : D.ReferenceLiftRankRun112)
    (j : D.LiftIndex) (q : FinPlace D.E × ℕ → ℂ)
    (e : D.goodForms (D.spaceW D.refLiftRun112) ⊓
      D.eigenPart (D.spaceW D.refLiftRun112) q = ⊥) :
    D.goodForms (D.spaceW j) ⊓ D.eigenPart (D.spaceW j) q = ⊥ := by
  by_cases hj : j = D.refLiftRun112
  · rw [hj]
    exact e
  · have h := hRank j hj q
    rw [e, finrank_bot] at h
    rw [← finrank_eq_zero]
    omega

end Data

open Submodule Data Polynomial Multiset Finset Real

lemma exists_isFitFamily_reference_run112 {P} (D : Data P)
    (hRank : D.ReferenceLiftRankRun112) : ∃ θ, D.IsFitFamily θ := by
  choose R' F' using fun {ℓ} {_ : ThePrime ℓ} {ι : PadicIso ℓ} (p : {p : D.Pair × D.LiftIndex //
    p.1.IsRankOne p.2}) ↦ exists_row_for_all_twists ι (isApt_rank_one 1 p.2) 1 (fun _ ↦ {0}) 1 (by
    have := (@isFiniteTypeAt_char ℓ _ _ D.E _ _ · 1 Unit _ _ continuous_one (by simp))
    simp_rw [← C_1]
    use! continuous_one <;> simp_all [IsTraceNondeg, Matrix.trace, ← Matrix.ext_iff, IsLabelledAt,
      ↓aroots_X_sub_C, isGoodAt_iff]) (by simp) (by use ?_, ?_, ⟨p.1.2, ?_⟩ <;> simp [← cons_zero,
         countP_cons] <;> grind [Pair.IsRankOne,
    Int.units_natAbs, !(D.nat_lt_of_hasLogBound : 2 * D.h₂ ^ 2 + D.t < D.w _ _)])
  choose R F using fun {ℓ} {_ : ThePrime ℓ} {ι} (a : _ × (D.finite_eigenPart _
    (D.goodForms _)).toFinset) ↦ exists_hasRow_auxPair ι ((Set.Finite.mem_toFinset _).1 a.2.2) a.1
  choose τ H using fun κ : PrimePadicIso ↦ @exists_mFoldTwist_selmerLengthLe _ D κ.1 ⟨⟩ ⟨κ.2⟩ _ _
    (·.getRight?.map 0 |> @RowBlockIndex _ 1) _
    (Sum.rec _ _) (Sum.rec (⟨_, F · |>.1⟩) (⟨_, F' · |>.1⟩)) ⌊D.r * rowBudget D κ.1⌋₊.succ
  choose s s' using fun T (hT : ∀ l ∈ T, Nat.Prime l) ↦ show ∑ l ∈ T, rowBudget D l * log l ≤ D.B₀ ∧
      ∑ l ∈ T, 9 * crudeUnit l D * log l ≤ D.x ^ 999 by -- the budgets, summed over the primes
    clear * - hT
    have L {a} : ∑ l ∈ T, padicValNat l a * log l ≤ log⁺ a := by grw [log_of_nat_eq_posLog,
      log_nat_eq_sum_factorization, Finsupp.sum_of_support_subset _ subset_union_right,
      ← T.subset_union_left] <;> simp_all [Nat.factorization_def]
    push_cast [rowBudget, _root_.loss, lambdaLoss, crudeUnit, add_mul, @mul_assoc ℝ,
      sum_add_distrib, ← mul_sum]
    grw [L, sum_le_sum fun _ _ ↦ by grw [mul_comm, log_le_self (by simp)], sum_le_hasSum _ (by simp)
      (hasSum_coe_mul_geometric_of_norm_lt_one (by bound)), L, (exists_length_shaOdd_le
      ..).choose_spec.2.1, classNumber_le, L, L, prod_le_prod' (by simp; tauto), prod_const,
      Nat.card_Ioc, tsub_tsub_le_tsub_add, add_tsub_cancel_left]
    push_cast [↓log_of_nat_eq_posLog, sub_half, Nat.cast_natAbs, abs_discr_eq_rootDiscr_pow,
      finrank_eq_two_mul_card_infinitePlace]
    any_goals exact neg_one_lt_zero.le.trans (Nat.cast_nonneg _)
    exacts [⟨add_halves D.B₀ ▸ add_le_add D.le_of_hasLogBound D.le_of_hasLogBound,
      D.le_of_hasLogBound⟩, D.nat_le_of_hasLogBound, D.algebraMap_mem_cycloField]
  use τ, fun κ ↦ (@coprime_q_of_isAuxiliary _ _ _ ⟨⟩ _ (H κ ⟨1, .refl,
    D.nat_le_of_hasLogBound⟩).1.1).1, fun j ↦ ⟨_, s, fun κ ↦
    have := ThePrime.mk; ⟨denominatorLe_rowBudget _ _ (H ..).1 (D.range_goodLift_le fun q y a c k
      m ↦ dite (y = 0) (by simp [·]) (subset_span ⟨⟨⟨y, a.1⟩, rfl⟩,
      ⟨c, m, isApt_auxPair D _ j k, D.range_tupleIdem_le k⟩, _, D.lifts_auxLift _ a.2, _, _,
      F ⟨j, q, by simpa using mt (D.support_to_reference_run112 hRank j q · |>.le a) ·⟩, by simp [auxPair,
      liftChar, twist_one_spec], (H ..).2.1 (.inl _)⟩)), fun p h ↦ denominatorLe_rowBudget _ _
      (H ..).1 (span_mono (forall_eq.2 ⟨by simp, ⟨_, trivialLift_mem_range_tupleProj_rank_one _ h,
      isApt_rank_one _ h, le_rfl⟩, _, LValueData.auxPair_lifts_trivialLift _, _, _, F' ⟨(p, j),
      h⟩, by simp [twist_one_spec], (H ..).2.1 (.inr _)⟩))⟩⟩, (.of_le s' fun _ ↦ H _ · |>.2.2 · · ·)

variable {P} (D : Data P)

lemma Data.finrank_rows_le_mass_reference_run112
    (hRow : D.rowDim ≤ Module.finrank ℂ (D.goodForms (D.spaceW D.refLiftRun112))) : D.rowDim ≤
  Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  obtain ⟨⟨_, _, h⟩, A⟩ := exists_isHCParam_of_hasGap D.hasGap_signsY_paramW,
    D.classAut_eq_bot_of_le_chosenLevel (n := D.RowIndex) le_rfl D.nat_le_of_hasLogBound
  grw [hRow,
    Submodule.finrank_le]
  erw [← (Space.algFormEquiv _ h _).finrank_eq, finrank_levelSpace_smoothFormRep A, Nat.cast_mul,
    card_classes_eq_classSum A, classSum_one_of_le levelOf_le_Kf, relIndex_levelOf,
    classSum_stdRatPoints_eq_mass, Module.finrank_pi, ← h.prod_formalDegree]
  simpa [Filling.besselDegree, (D.filling_fits.1 _).1, ↓card_rowIndex,
    Orbital.harish_chandra_degree_and_orbital, h.hasGap] using by linarith

#print axioms Data.corrected_trace_run112
#print axioms Data.support_to_reference_run112
#print axioms exists_isFitFamily_reference_run112
#print axioms Data.finrank_rows_le_mass_reference_run112

open Lean in
run_cmd do
  for n in #[``Data.corrected_trace_run112, ``Data.support_to_reference_run112,
      ``exists_isFitFamily_reference_run112, ``Data.finrank_rows_le_mass_reference_run112] do
    unless (← collectAxioms n).all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN112 unexpected axiom {n}"
  let .thmInfo c ← getConstInfo ``Data.corrected_trace_run112 |
    throwError "RUN112 missing corrected trace"
  unless c.value.getUsedConstants.contains ``Space.exists_trace_eq &&
      !c.value.getUsedConstants.contains ``Data.trace_heckeOnGood_eq do
    throwError "RUN112 support core is not direct"
  let .thmInfo f ← getConstInfo ``exists_isFitFamily_reference_run112 |
    throwError "RUN112 missing conditional fit"
  unless f.value.getUsedConstants.contains ``Data.support_to_reference_run112 &&
      !f.value.getUsedConstants.contains ``Data.goodForms_inf_eigenPart_eq_bot &&
      !f.value.getUsedConstants.contains ``exists_isFitFamily do
    throwError "RUN112 stale fit caller"
  let .thmInfo r ← getConstInfo ``Data.finrank_rows_le_mass_reference_run112 |
    throwError "RUN112 missing conditional mass"
  if r.value.getUsedConstants.contains ``Data.finrank_rows_eq_finrank_goodForms ||
      r.value.getUsedConstants.contains ``Data.finrank_rows_le_mass then
    throwError "RUN112 stale mass caller"
  logInfo "RUN112_CONDITIONAL_COMMON_REFERENCE_GUARDS_OK"
