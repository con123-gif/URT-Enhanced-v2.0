import New.Selmer.FitTwistsExist
import Lean

/-!
# Integration RUN111 — spectral support by trace in the actual C1 fit-family caller
28 November 2026. SOURCE-MATCHED PORT / PREPARED, not compiled. RH OPEN.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.

Prior dependency RUN51 (blob 3506782a2dfdbe32e95d78b7783d657f5eaf1e51)
already identified the trace alternative as human-only. This is the
actual compact-port and full original C1 caller candidate, not a claim
to invent the trace argument. The SAME pinned noncompact source
grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean blob 2a7e15a4c3f59f71ed7cb1f8e7c08302c18736b5
has an explicit projection trace/finrank proof. Port to compact
New/Trace/GoodFormTransfer.lean blob 464999652ab3053d94e62b0da003053ed5820d41,
New/Selmer/FitTwists.lean blob c62935a73ccbef6c7fc42f45c83f111e811a5825,
New/Selmer/FitTwistsExist.lean blob da769eba595af2f883eed9b82dbd322a521aea14.
The source search found actual compact consumer exists_isFitFamily,
and no compact trace_heckeOnGood_eq_finrank port in the project search
(index covers default branch; no claim of exhaustive branch search).

Mathematics: for the same two spaces V,V' and q choose ONE Hecke element
T projecting onto q on both, using the UNION of occurring eigensystems.
All other eigenspaces outside that finite union are zero. The full
eigenspace sum spans each principal-form space. Hecke action preserves
good forms, so the restricted T is a projection onto the intersection
goodForms ∩ eigenPart(q). Trace of a projection equals its rank.
The actual native trace transfer then yields
  dim(goodForms(V) ∩ eigenPart(V,q)) =
  tr(T|goodForms(V)) = tr(T|goodForms(V')) =
  dim(goodForms(V') ∩ eigenPart(V',q)).
Zero dimension on V' implies zero dimension on V. Retain both HasGap
and HasRigidLabels hypotheses; no assumption of positivity of a general
Hecke trace, no choice of different T on the two spaces. This is stronger
than the original support-only implication and eliminates the local
determinant/characteristic polynomial argument. The separate C2 volume
factorization still needs det_heckeOnGood_eq; no global deletion.

The actual fit-family caller below is copied from the pinned compact
source with precisely two identifier substitutions (its declaration and
the support transfer). All Selmer, rank-one, denominator and height
premises are unchanged. Imported original theorem is NOT a proof shortcut.
Check exact original statements and direct proof-term guards, then compare
constructor-inclusive graphs at the support root and actual caller. Do
not infer transitive absence at the caller until graph evidence exists.

Integration triage: peer 6cf2088c proves the positive dyadic shell from
existing native A/B conditional suppliers; do not treat it as new missing
arithmetic. Peer d217e588 confirms the all-record energy route conditional
on actual moment machinery. Peer 8a7dc40c supplies the B4 mass calculation
conditional on trace and level foundations. Retain the shorter direct
star spine rather than add another equivalent shell or energy endpoint.
RUN109 actual run92_squared_star_results.json and six_root_comparison.json
both returned 404; no verdict inferred. Existing shared queue and schedules
unchanged. No new native rh_scan/prune/reduce/auto/frontier execution.

Execution: local command -v lean and lake gave no paths. Connector JS
performed two exact single-occurrence source edits, exact reverse equality
and four negative controls (missing/duplicated anchors), six matched source
anchors (three noncompact, three compact). These are source checks only.
No new Lean, graph, axiom or CI PASS. No new cold replay job.

RESUME HERE: compile this exact file in the existing authenticated C1
cache and run the shared native constructor-inclusive graph audit with
roots trace_run111, finrank_goodForms_inf_eigenPart_eq_trace_run111,
goodForms_inf_eigenPart_eq_bot_trace_run111 and
exists_isFitFamily_trace_run111 (exact fully qualified names below).
Require native trace, common projector, finite eigenpart, span, original
C1 denominator and Selmer suppliers; forbid old support/determinant root
on the local support proof only, and old exists_isFitFamily as shortcut.
Use original/reduced graph diff and axioms before claiming removal.
HANDOFF integration / Galois / dependency / audit. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Kf Matrix Module Submodule LinearMap Gf Finset SetLike GradeZero Fint

namespace Data
variable {P} (D : Data P)

/-- Compact port of the pinned noncompact projection trace identity. -/
lemma trace_heckeOnGood_eq_finrank_run111 {s} (W : Space D.E D.RowIndex s)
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
  (o : D.HasRigidLabels V) (o' : D.HasRigidLabels V')

lemma finrank_goodForms_inf_eigenPart_eq_trace_run111 (q : FinPlace D.E × ℕ → ℂ) :
    finrank ℂ (D.goodForms V ⊓ D.eigenPart V q : Submodule ℂ (D.principalForms V)) =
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
  have h_trace := D.trace_heckeOnGood_eq o o' T
  rw [D.trace_heckeOnGood_eq_finrank_run111 V (h_proj V (by simp +contextual [F, top_inf_eq])),
    D.trace_heckeOnGood_eq_finrank_run111 V' (h_proj V' (by simp +contextual [F, top_inf_eq]))] at h_trace
  exact_mod_cast h_trace

lemma goodForms_inf_eigenPart_eq_bot_trace_run111 {q}
    (e : D.goodForms V' ⊓ D.eigenPart V' q = ⊥) :
    D.goodForms V ⊓ D.eigenPart V q = ⊥ := by
  rw [← finrank_eq_zero, D.finrank_goodForms_inf_eigenPart_eq_trace_run111 o o' q,
    e, finrank_bot]

end Data

open Submodule Data Polynomial Multiset Finset Real

lemma exists_isFitFamily_trace_run111 {P} (D : Data P) : ∃ θ, D.IsFitFamily θ := by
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
      F ⟨j, q, by simpa using mt (D.goodForms_inf_eigenPart_eq_bot_trace_run111 (D.hasRigidLabels_spaceW j)
      (D.hasRigidLabels_spaceW ⟨_, D.nat_le_of_hasLogBound, .refl⟩) · |>.le a) ·⟩, by simp [auxPair,
      liftChar, twist_one_spec], (H ..).2.1 (.inl _)⟩)), fun p h ↦ denominatorLe_rowBudget _ _
      (H ..).1 (span_mono (forall_eq.2 ⟨by simp, ⟨_, trivialLift_mem_range_tupleProj_rank_one _ h,
      isApt_rank_one _ h, le_rfl⟩, _, LValueData.auxPair_lifts_trivialLift _, _, _, F' ⟨(p, j),
      h⟩, by simp [twist_one_spec], (H ..).2.1 (.inr _)⟩))⟩⟩, (.of_le s' fun _ ↦ H _ · |>.2.2 · · ·)


#print axioms Data.trace_heckeOnGood_eq_finrank_run111
#print axioms Data.finrank_goodForms_inf_eigenPart_eq_trace_run111
#print axioms Data.goodForms_inf_eigenPart_eq_bot_trace_run111
#print axioms exists_isFitFamily_trace_run111

open Lean in
run_cmd do
  let names := #[``Data.trace_heckeOnGood_eq_finrank_run111,
    ``Data.finrank_goodForms_inf_eigenPart_eq_trace_run111,
    ``Data.goodForms_inf_eigenPart_eq_bot_trace_run111,
    ``exists_isFitFamily_trace_run111]
  for n in names do
    let ax ← collectAxioms n
    unless ax.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN111 unexpected axiom {n}"
  let .thmInfo orig ← getConstInfo ``exists_isFitFamily
    | throwError "RUN111 missing original caller"
  let .thmInfo repl ← getConstInfo ``exists_isFitFamily_trace_run111
    | throwError "RUN111 missing replacement caller"
  unless orig.type == repl.type do
    throwError "RUN111 caller statement changed"
  unless repl.value.getUsedConstants.contains ``Data.goodForms_inf_eigenPart_eq_bot_trace_run111 do
    throwError "RUN111 caller missing replacement support"
  if repl.value.getUsedConstants.contains ``Data.goodForms_inf_eigenPart_eq_bot ||
     repl.value.getUsedConstants.contains ``exists_isFitFamily then
    throwError "RUN111 stale caller reference"
  logInfo "RUN111_C1_TRACE_CALLER_DIRECT_GUARDS_OK"
