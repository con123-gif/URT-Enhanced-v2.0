import EditorJointFitPairedDeterminant
import Lean

/-!
# Editor: paired determinant with local slack eliminated BEFORE forming HeightLe
28 November 2026. Human derivation and source-matched native candidate PREPARED,
NOT compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e
and five lightning checkpoints, AGENTS, SWARM, HANDOFF, EXPANSION.
Fresh GitHub jobs for RUN109 46167991747, RUN111 46180107827 and scalar
RUN118 46190387839 all completed successfully; rely on the independently
audited immutable receipts for their actual scope. Preserve both terminal
graphs. RUN118 scalar supplier is not a terminal replacement. No new native
replay or rh_scan/prune/reduce/auto executed here; lean/lake unavailable.

Dynamic route:
1. Prior editor be9583687 supplies joint fit and paired-minor criterion,
   character boxes RUN116 d8896f5a supplies no-attainment approximation,
   RUN117 35e7348e supplies a uniform weighted orbit profile bound.
   Integration c8e70b3b gives exact residual-minor factorization. Audit
   3b31aa90 gives common q scalar tail transport. Do not duplicate those
   constructions, nor dependency RUN97 relative terminal replay b1a2770e.
2. A fixed additive slack in every prime budget is not permissible:
   infinitely many primes, no summability given. Recompute from native
   HeightLe (Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518),
   which requires local inequalities with a common signed e_p and eventual
   initial prime sums. Remove slack locally, not in the global budget.
3. Fix SAME D, y, theta, prime and actual j=complexToCp ι.2, j'=j comp
   conjugation, completed basis x and gamma. For every real t>1 suppose
   there are COMPLETED integral combinations ml,mr at j',j respectively.
   Put Q=exp(-2e_p)|j'(gamma)|^k|j(gamma)|^k and
   B=|j'(det ml)| |j(det mr)|. Only require Q<=t B. Cross-pair integrality
   (the actual one_determinant w premise) gives G B<=1, where
   G=|j(det Gram(u_theta x))|>=0. Hence G Q<=t. If G Q>1, choose
   t=(1+G Q)/2: contradiction. Thus G Q<=1, without a topology
   argument, attainment, any choice of a global sequence of slack,
   or any division by G. Q is positive by gamma nonzero. Divide by Q
   to obtain the precise old local height bound, retain the same
   nonzero untwisted Gram witness and gamma height. No assumptions
   on the sign of e_p. The eventual 2e_p sum is unchanged.
   RUN116 yields Q<=t B at each place by taking both approximate
   minor witnesses at accuracy sqrt(t)>1. No separate cap needed.
4. Recomputed resistance: replace the actual generic determinant
   consumer first, then transport the actual completed pair in
   LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05.
   Prior uniform determinant premise implies the paired one by
   multiplication (t>1). Retain the existing uniform fit branch until
   native checks and root audit. No actual arithmetic saving or cut
   proved for D. Cannot select different twists for j and j'.
   A fixed t>1 alone cannot establish GQ<=1 (e.g. GQ=t).

Exact source OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6; prior signed eventual
module bd985b4ff809bda75c5de0ef27d35b146d5bc5bc; joint fit module c582c7406d98842955623a172fca9e739d02151b.
Executed connector JS: 6/6 exact source anchors;
2 reversible header substitutions, 3/3 damaged/already-edited
negative controls rejected. Scalar proof sanity checks: 420 rational
midpoint cases, 190 explicit strict-obstruction witnesses;
1676 admissible rational product implication cases. Reproduce with
p=0..20,q=1..20, if p>q check 1<(p+q)/(2q)<p/q; g=0..9,b=1..9,
t=2..8,Q=1..9, if g*b<=9 and Q<=t*b check g*Q<=9*t
(G=g/3,B=b/3,Q=Q/3). These are finite arithmetic regressions, not
tests of actual automorphic rows or Lean. No complexity claim.

RESUME HERE: replay generic paired determinant and uniform bridge in
the shared C1/C2 environment (stage previous signed and fit files with
their declared module names). Then adapt actual LongForms completion
to paired near-rank determinant witnesses via two copies of fromBlocks,
and audit terminal reachability. Keep all C1/C2/C3 obligations.
HANDOFF integration / character boxes / audit / local index. No workflow
changes or duplicate builds.
-/

/-!
RUN126 editor repair — 29 November 2026. PREPARED, not replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0.
Read current mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
five lightning checkpoints, AGENTS, SWARM, HANDOFF, EXPANSION, recent peer results.
Actual RUN125 CI 46209559629, status blob 466d11d5b9e72a0fda0d7519a3d0204a4e28eadf,
2026-11-29T01:10:45Z ERROR. First stage log 2b32c0f035c7f8ff396844226788c08c9f9ca1f8
EDITOR_EVENTUAL_GUARDS_OK and both axiom probes standard; second stage log
522220ea98f033d7d79daf28f8761f9c1a4964ae EDITOR_FIT_GUARDS_OK and standard axioms.
Both compiled objects recorded. Stage 3 log 6f27423fa68d025b2ecebeefd67b0e03e885502f:
entrywise cast invalid (metavariables under ▸) at line 121, recursion depth at line 125
in backwards comp_apply simp; sorryAx guard correctly rejected. Stage 4 and graph not reached.
Dynamic search: merge the two now-accepted stage contexts, no changes to their source.
Backtrack from terminal join; resolve exact cross-Gram matrix entry using explicit
ml row a, mr row b and same θ ι; prove integrality by changing to the inner-product norm
and using the existing cross-integrality premise. For det use
det(conj(ml) G mr^T)=star(det ml) det G det mr; the original mlᴴᵀ is entrywise conjugate,
NOT adjoint without transpose. Expand only determinant, map and norm multiplication.
Use commutativity once; no backward comp_apply rewrite. No new premise, same two matrices.
Mathlib pinned Determinant/Basic.lean blob 1c51151d114eb9c0cd40f0f640167585f42e1fe6
contains det_mul, det_transpose, det_conjTranspose. Two exact substitutions reverse
to original blob 0d23bd53f015d4c25a41b0beb9f669420b313de0; three negative controls rejected
(connector JS). No new native execution, no proof-search complexity claim.
Peer relative endpoint accepted: actual run 46206535867, status blob
326820d76acd490cc8807895a7fb203fd3651da4, terminal audit
3577124bf019596e1e688a6f786b4ef5370ff5d7: 207837 nodes, 8749267 edges,
zero missing, three standard axioms, no sorryAx or unsafe/partial. Observed mask blob
baa8e6496294f56d40f0143beede4a196cdd6057: original volume-factor and reciprocal-height
declarations absent (mask 7), replacement split and reciprocal present (56);
original first height still present (51). Do not replace peer accepted relative endpoint
with the older editor C original bridge that calls old reciprocal. On stage3+4 acceptance
prepare exact first-height bridge preserving the selected finite-fit family, then
substitute only that edge in dep96_relative_C and transport five existing callers.
No additional mathematics retired before full terminal audit. All A1–C3 human gaps open.
RESUME HERE: inspect rh-compact-editor-paired-c-entry-20261129/status.json and first failing
stage log, or if local four-root audit passes integrate the first signed height only
into the accepted relative C path. No cold build or protected workflow edits.
HANDOFF integration / audit / dependency / character boxes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

lemma editor_le_one_of_forall_gt {z : ℝ} (h : ∀ t : ℝ, 1 < t → z ≤ t) : z ≤ 1 := by
  by_contra! hn
  have ht : 1 < (1 + z) / 2 := by linarith
  have hh := h ((1 + z) / 2) ht
  linarith

section
open Module InnerProductSpace Finset EuclideanSpace Complex Matrix WithLp Fintype AddChar Submodule
  OrthonormalBasis LinearMap Real NormedField Filter
variable {Θ V W S : Type} [AddCommGroup V] [Module ℂ V] [NormedAddCommGroup W]
  [InnerProductSpace ℂ W] [Module.Finite ℂ V] [Module.Finite ℂ W]

lemma editor_one_determinant_paired_eventual {θ : _ → Θ} {H : Θ → Type} [∀ ϑ, NormedAddCommGroup (H ϑ)] [∀ ϑ,
  InnerProductSpace ℂ (H ϑ)] (u : ∀ ϑ, W →ₗ[ℂ] H ϑ) {o} (hu : (⇑(u o)).Injective) [Fintype S] {x :
  S → W} (i : LinearIndependent ℂ x) (hk : finrank ℂ W = card S) {α δ g} (hα : ∀ σ : ℂ ≃+* ℂ, ‖σ
  (gram ℂ (u o ∘ x)).det‖ ≤ Real.exp α) {γ : _ → ℂ} (γ0 : ∀ ι, γ ι ≠ 0) (hγ : HeightLe g fun ι ↦ (‖γ
  ι‖ ^ 2 :)⁻¹) {e : ℕ → ℝ} (he : ∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) (Λ : ∀ ι : PrimePadicIso, (ℂ →+* ℂ_[ι.1]) →
  Set (H (θ ι))) (k : ℕ) (w : ∀ ι j, ∀ x ∈ Λ ι (j.comp (starRingEnd ℂ)), ∀ y ∈ Λ ι j, ‖j ⟪x, y⟫_ℂ‖ ≤
  1) (l : ∀ (ι : PrimePadicIso) (t : ℝ), 1 < t →
    let j := complexToCp ι.2
    ∃ ml mr : Matrix S S ℂ,
      Real.exp (-2 * e ι.1) * (‖(j.comp (starRingEnd ℂ)) (γ ι)‖ ^ k * ‖j (γ ι)‖ ^ k) ≤
        t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖) ∧
      (∀ a, ∑ b, ml a b • u (θ ι) (x b) ∈ Λ ι (j.comp (starRingEnd ℂ))) ∧
      (∀ a, ∑ b, mr a b • u (θ ι) (x b) ∈ Λ ι j)) : HeightLe (α + 2 * δ + k * g) fun ι ↦ (u (θ ι)).normDet ^ 2 / (u o).normDet ^ 2 := by
  have Z := det_gram_ne_zero_iff_linearIndependent.2 (i.map_injOn _ hu.injOn)
  refine (IsUnit.div_mul_cancel (by simp [Pi.isUnit_iff, *]) _).subst
    (.mul ⟨_, α, 2 • e, Z, hα, fun ι ↦ ?_, by
      filter_upwards [he] with M hM
      simpa [← mul_sum, nsmul_eq_mul] using
        add_le_add_left (mul_le_mul_of_nonneg_left hM (by norm_num : (0 : ℝ) ≤ 2)) α⟩ (hγ.pow k))
  let j := complexToCp ι.2
  have hp : ‖j (gram ℂ (u (θ ι) ∘ x)).det‖ *
      (Real.exp (-2 * e ι.1) * (‖(j.comp (starRingEnd ℂ)) (γ ι)‖ ^ k *
        ‖j (γ ι)‖ ^ k)) ≤ 1 := by
    apply editor_le_one_of_forall_gt
    intro t ht
    obtain ⟨ml, mr, hm, hl, hr⟩ := l ι t ht
    have hd : ‖j (mlᴴᵀ * (gram ℂ (u (θ ι) ∘ x) * mrᵀ)).det‖ ≤ 1 := by
      apply IsIntMatrix.det_mem (R := valuation.integer.comap j)
      intro a b
      have hentry := star_dotProduct_gram_mulVec (u (θ ι) ∘ x) (ml a) (mr b)
      have hw := w ι j _ (hl a) _ (hr b)
      change ‖j ((mlᴴᵀ * (gram ℂ (u (θ ι) ∘ x) * mrᵀ)) a b)‖ ≤ 1
      first
      | change ‖j (star (ml a) ⬝ᵥ (gram ℂ (u (θ ι) ∘ x) *ᵥ mr b))‖ ≤ 1
        rw [hentry]
        exact hw
      | rw [← hentry] at hw
        simpa only [Matrix.mul_apply, Matrix.mulVec, dotProduct,
          Matrix.transpose_apply, Matrix.conjTranspose_apply, Pi.star_apply] using hw
    have hd' : ‖j (gram ℂ (u (θ ι) ∘ x)).det‖ *
        (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖) ≤ 1 := by
      -- Factor determinants before taking norms. No backwards comp_apply simp.
      simp only [Matrix.det_mul, Matrix.det_transpose, Matrix.det_conjTranspose,
        map_mul, norm_mul] at hd
      change ‖j (gram ℂ (u (θ ι) ∘ x)).det‖ *
        (‖j (star ml.det)‖ * ‖j mr.det‖) ≤ 1
      calc
        _ = ‖j (star ml.det)‖ *
          (‖j (gram ℂ (u (θ ι) ∘ x)).det‖ * ‖j mr.det‖) := by ring
        _ ≤ 1 := hd
    calc
      _ ≤ ‖j (gram ℂ (u (θ ι) ∘ x)).det‖ *
          (t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖)) :=
        mul_le_mul_of_nonneg_left hm (norm_nonneg _)
      _ = t * (‖j (gram ℂ (u (θ ι) ∘ x)).det‖ *
          (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖)) := by ring
      _ ≤ t := by
        simpa using mul_le_mul_of_nonneg_left hd' (le_of_lt (lt_trans zero_lt_one ht))
  simp [gram, ← by simpa [normDet_comp_of_finrank_eq, gram, *] using (u · ∘ₗ
    (PiLp.basisFun 2 ..).constr ℂ x |>.normDet_sq_eq_det_gram ⟨.neg _⟩), ← (γ ι).conj_mul'] at *
  simp [j, Z, field, mul_pow, Real.exp_neg, ← Real.exp_nsmul] at *; bound

lemma editor_one_determinant_paired_uniform_eventual {θ : _ → Θ} {H : Θ → Type} [∀ ϑ, NormedAddCommGroup (H ϑ)] [∀ ϑ,
  InnerProductSpace ℂ (H ϑ)] (u : ∀ ϑ, W →ₗ[ℂ] H ϑ) {o} (hu : (⇑(u o)).Injective) [Fintype S] {x :
  S → W} (i : LinearIndependent ℂ x) (hk : finrank ℂ W = card S) {α δ g} (hα : ∀ σ : ℂ ≃+* ℂ, ‖σ
  (gram ℂ (u o ∘ x)).det‖ ≤ Real.exp α) {γ : _ → ℂ} (γ0 : ∀ ι, γ ι ≠ 0) (hγ : HeightLe g fun ι ↦ (‖γ
  ι‖ ^ 2 :)⁻¹) {e : ℕ → ℝ} (he : ∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) (Λ : ∀ ι : PrimePadicIso, (ℂ →+* ℂ_[ι.1]) →
  Set (H (θ ι))) (k : ℕ) (w : ∀ ι j, ∀ x ∈ Λ ι (j.comp (starRingEnd ℂ)), ∀ y ∈ Λ ι j, ‖j ⟪x, y⟫_ℂ‖ ≤
  1) (l : ∀ ι j, ∃ m, Real.exp (-e ι.1) * ‖j (γ ι)‖ ^ k ≤ ‖j (det m)‖ ∧ ∀ i, ∑ l, m i l • u _ (x
  l) ∈ Λ ι j) : HeightLe (α + 2 * δ + k * g) fun ι ↦ (u (θ ι)).normDet ^ 2 / (u o).normDet ^ 2 := by
  apply editor_one_determinant_paired_eventual u hu i hk hα γ0 hγ he Λ k w
  intro ι t ht
  let j := complexToCp ι.2
  obtain ⟨ml, al, bl⟩ := l ι (j.comp (starRingEnd ℂ))
  obtain ⟨mr, ar, br⟩ := l ι j
  refine ⟨ml, mr, ?_, bl, br⟩
  calc
    _ = (Real.exp (-e ι.1) * ‖(j.comp (starRingEnd ℂ)) (γ ι)‖ ^ k) *
          (Real.exp (-e ι.1) * ‖j (γ ι)‖ ^ k) := by
      rw [show -2 * e ι.1 = -e ι.1 + -e ι.1 by ring, Real.exp_add]
      ring
    _ ≤ ‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖ :=
      mul_le_mul al ar (by positivity) (norm_nonneg _)
    _ ≤ t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖) := by
      simpa using mul_le_mul_of_nonneg_right ht.le (by positivity :
        0 ≤ ‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖)

end

open Lean in
run_cmd do
  let a ← getConstInfo ``editor_one_determinant_eventual
  let b ← getConstInfo ``editor_one_determinant_paired_uniform_eventual
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "EDITOR_PAIRED uniform full statement mismatch"
  for nm in #[``editor_le_one_of_forall_gt, ``editor_one_determinant_paired_eventual,
      ``editor_one_determinant_paired_uniform_eventual] do
    let info ← getConstInfo nm
    let some v := info.value? (allowOpaque := true) | throwError "missing proof"
    let ds := v.getUsedConstants
    for old in #[``one_determinant, ``editor_one_determinant_eventual, ``sorryAx] do
      if ds.contains old then throwError "unexpected old dependency {old}"
    let axs ← collectAxioms nm
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "unexpected axiom {nm}"
  let some v := (← getConstInfo ``editor_one_determinant_paired_uniform_eventual).value?
    (allowOpaque := true) | throwError "missing uniform proof"
  unless v.getUsedConstants.contains ``editor_one_determinant_paired_eventual do
    throwError "missing paired replacement"
  logInfo "EDITOR_PAIRED_LOCAL_LIMIT_GUARDS_OK"

#print axioms editor_one_determinant_paired_eventual
#print axioms editor_one_determinant_paired_uniform_eventual
