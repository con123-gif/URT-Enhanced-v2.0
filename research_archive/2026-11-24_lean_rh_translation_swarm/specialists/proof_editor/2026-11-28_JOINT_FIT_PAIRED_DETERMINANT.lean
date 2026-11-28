import EditorSignedEventualDeterminant
import Lean

/-!
# Editor: choose local determinant witnesses jointly with the actual fit family
28 November 2026. Source-matched human deduction; native candidate PREPARED,
NOT compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five lightning checkpoints;
AGENTS, SWARM, HANDOFF, EXPANSION, continuity. Fresh jobs for RUN109
46167991747 and RUN111 46180107827 both completed successfully; actual
terminal audit previously accepted per 7d8b9f8c. No new native replay.
RUN111 retains both signed heights; do not duplicate relative terminal
transport 4b4badf7, B3 RUN118 or scalar gauge RUN117.

Dynamic route:
A. Previous editor signed eventual determinant bd985b4f and character
boxes RUN116 d8896f5a supply complementary interfaces. Do not repeat
local minor maximization or assume the native budget improved.
B. In the actual row-height proof, the index hypothesis is consumed
EXACTLY ONCE, at I _ ⟨j⟩ _ (o.1 ι), i.e. at the already chosen fit
twist θ ι, never at all coprime twists. Inspect FitTwistsExist.lean
da769eba595af2f883eed9b82dbd322a521aea14: it chooses τ pointwise from
exists_mFoldTwist_selmerLengthLe and retains separate summed budgets.
Recompute: the actual target can be a JOINT existence of θ with
IsFitFamily and determinant bound at those θ ι, on the SAME y.
No interchange of existential quantifiers. The two native C heights
must use exactly this θ. This weakens the search target, not the proven
actual cost. Original all-twist index implies new criterion.
C. Explore paired rather than uniform single-place cost, using actual
one_determinant cross Gram pairing and peer RUN116 evaluation minors.
For j=complexToCp ι.2 and j'=j comp conj, let M_j,M_j' be the positive,
finite maximal-minor suprema of the native evaluation tests on y
at θ ι (n=0 uses M=1). Only require
    log M_j + log M_j' <= 2 e_p
uniformly for these paired embeddings at each prime p and the selected
θ, with eventual prime sum e_p <= δ.
By peer RUN116, for every ε>0 there are integral recombinations U_j,U_j'
of y with respective determinant norms > exp(-ε)/M_j and
> exp(-ε)/M_j'. Complete y by the SAME native crude rows, giving
block diagonal matrices with auxiliary scalar γ(θ ι)/γ(1) in the k
remaining coordinates. Write γ for this scalar in the next identity.
The cross Gram determinant obeys
    |j(det G)| |j'(det U_j')| |j(det U_j)|
        |j(γ conj γ)|^k <= 1,
because all completed row inner products are integral by native
norm_inner_le_one and det_mem. Therefore
    |j(det G)| <= exp(2ε) M_j M_j' |j(γ conj γ)|^(-k).
Take ε down to zero LOCALLY for each ι, before forming HeightLe.
No global summable slack, no maximum-attainment or finite-generation
premise. With the paired cap the precise native local bound
exp(2e_p)|j(γ conj γ)|^(-k) follows. Keep the same global untwisted
Gram witness, arch bound, crude-row completion and γ height, and use
eventual sum of 2e_p. The same reciprocal-height product gives
d(H-3L)<=V+2δ. This is a human proof of a weaker sufficient criterion,
not a Lean-checked paired replacement. The executable caller below
implements the fit-only (uniform e across j) part, retaining the
prior determinant lemma. Do not claim the paired path compiled.
D. Strictness and backtracking: at a split prime p=x²+y² in Q(i), the
1D test α=(x+iy)/(x-iy) has conjugate valuations +1,-1, while
α conj α=1. Uniform per-place cost needs log p; paired cost zero.
This is a genuine algebraic model with conjugation, NOT actual native
automorphic rows. If one minimizes separately over twists for the two
places, the minimizers can disagree: exponents (0,2) and (2,0)
give sum of separate minima 0 but min paired sum 2. Reject this route.
Fit and determinant feasibility must also be simultaneous. No
claimed universal improvement or actual deep dependency removal.

Executed source adaptation: original prior row-height body extracted
by two declaration anchors; 2 unique reversible substitutions;
6 damaged/duplicate/already-edited controls rejected.
Actual JS exact Gaussian rational model: 168 cases, 140 strict
paired savings; p=5,13,17,29; (x,y)=(2,1),(3,2),(4,1),(5,2);
k=0..5, q=-3..3. Lift a root r of -1 from mod p to mod p^12 by
testing r+a*p^h for a=0..p-1. Compute Gaussian powers of (x+iy)
and (x-iy) to k; evaluate numerator/denominator at ±r, subtract
their integer p-valuations. Check v1+v2=0, |v1|=k.
For p^q scaling, a=v1+q,b=v2+q; paired cost in log p units
=-(a+b), separate uniform doubled cost=2max(-a,-b); check
pair=-2q and gap=2k. All tests actually executed, not native D.
No rh_scan/prune/reduce/auto executed, no general O(N) claim.
No actual graph cuts. Preserve original RUN109 and RUN111 audits.

RESUME HERE: compile this fit-only caller in the existing authenticated
shared C1/C2 workspace (stage prior file as EditorSignedEventualDeterminant),
after prior eventual determinant verification. Check exact original
type and full terminal graph; then implement paired local limit
at one_determinant, using RUN116's local evaluation-minor supplier.
The remaining arithmetic is a joint fit-and-paired-minor budget for
actual D, not model lattices. HANDOFF integration / character boxes /
Galois / local-index / audit. No cold build or workflow changes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm Filter

/-- Selected twists only; the same global y and e are retained. -/
def Data.EditorFitDetIndexLe {P} (D : Data P) {n} (y : Fin n → D.rows)
    (δ : ℝ) (θ : PrimePadicIso → D.MFoldTwist) :=
  ∃ e : ℕ → ℝ, (∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) ∧
    ∀ (ι : PrimePadicIso) (j : ℂ →+* ℂ_[ι.1]),
      ∃ u : Matrix (Fin n) (Fin n) ℂ,
        (-e ι.1).exp ≤ ‖j u.det‖ ∧
        ∀ i, D.Θ (θ ι) (∑ k, u i k • y k) ∈ integralForms ⟨j⟩

lemma Data.editor_fitDetIndex_of_eventual {P} {D : Data P} {n}
    {y : Fin n → D.rows} {δ : ℝ} {θ} (o : D.IsFitFamily θ)
    (I : D.EditorEventualDetIndexLe y δ) : D.EditorFitDetIndexLe y δ θ := by
  obtain ⟨e, he, hI⟩ := I
  exact ⟨e, he, fun ι j ↦ hI ι.1 ⟨j⟩ (θ ι) (o.1 ι)⟩

section
variable {P} {D : Data P} {n} {y : Fin n → _} {δ V}
  (i : LinearIndependent ℂ y)
  (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
  (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
include i hn hV

lemma Data.editor_fit_heightLe_volume_rows {θ} (o : D.IsFitFamily θ)
    (I : D.EditorFitDetIndexLe y δ θ) :
    HeightLe (V + 2 * δ + D.rowDim * D.b) fun ι ↦ D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by
  obtain ⟨⟨e, he, I⟩, γ, hγ, s⟩ := I, D.crude_rows
  -- the basis: `z a` is the good part of the auxiliary form `ψ a`
  choose k z ψ J c using exists_extend_basis_of_span_eq_top i ((s ▸ span_image
    (D.goodProjTranslate 1)).trans (by simp [range_smul, NeZero.ne, Module.End.one_eq_id]; rfl))
  choose ψ hψ ez using ψ
  -- size and completion; the matrices of the index, extended by the scalar of the auxiliary forms
  refine (editor_one_determinant_eventual D.Θ (by simp) J (by simpa) (fun _ ↦ norm_map_det_gram_le fun σ ↦
    Sum.comp_elim .. ▸ covolumeSq_elim_le (ez · ▸ normSqAt_goodProjTranslate_le ((hψ _).2 σ))
    (hV σ)) (by simp) (hγ θ o) he (fun _ j ↦ (integralForms ⟨j⟩).carrier) k (fun ι j _ a _ b ↦ ?_)
    fun ι j ↦ (I ι j).imp' (· |>.fromBlocks 0 0 ((γ (θ ι) /
    γ 1 : ℂ) • 1)) fun _ ↦ .imp (by grw [·]; simp)
    (by simpa [Matrix.one_apply] using! And.intro · fun a ↦ ez a ▸
    goodProjTranslate_mem_integralForms ⟨j⟩ ((hψ a).1 _ _ ⟨j⟩ (o.1 ι)) 1)).mono (by
    rw [add_right_comm V, add_assoc]; simp [c, field] at *
    grw [(D.le_of_hasLogBound : _ + _ ≤ 4⁻¹ * D.b ^ 3)]; nlinarith [D.logB.exp_pos]) fun _ ↦ le_rfl
  simpa using (norm_inner_le_one _ _ ⟨j⟩
    (fun g ↦ by erw [D.classAut_eq_bot_of_le_chosenLevel (Subgroup.map_mono fun _ h ↦
    funext fun _ ↦ (h (.inl _) ⟨⟩).2) (by bound [D.card_Y_le .refl])]) a b :)

lemma Data.editor_fit_integral_forms_long {θ} (o : D.IsFitFamily θ)
    (I : D.EditorFitDetIndexLe y δ θ) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  have Z (ϑ : D.MFoldTwist) : D.𝔷 ϑ ≠ 0 := by
    simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]
  have formula : 0 ≤ 2 * (V + _ + _) + _ :=
    ((((Data.editor_fit_heightLe_volume_rows i hn hV o I).pow 2).mul
      (heightLe_volume_ratio_sq o)).mono le_rfl
      (by simp [field]; simp [Z _])).nonneg
  linarith [(by gcongr; exact D.le_of_hasLogBound :
    D.rowDim * D.b ≤ D.rowDim * (D.logB * D.budget))]
end

lemma Data.editor_fit_integral_forms_long_original_bridge {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := exists_isFitFamily D
  exact Data.editor_fit_integral_forms_long i hn hV o
    (Data.editor_fitDetIndex_of_eventual o (Data.editor_eventual_detIndex_of_index I))

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.integral_forms_long
  let b ← getConstInfo ``Data.editor_fit_integral_forms_long_original_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "EDITOR_FIT changed original complete statement"
  for nm in #[``Data.editor_fitDetIndex_of_eventual,
      ``Data.editor_fit_heightLe_volume_rows,
      ``Data.editor_fit_integral_forms_long,
      ``Data.editor_fit_integral_forms_long_original_bridge] do
    let info ← getConstInfo nm
    let some v := info.value? (allowOpaque := true) | throwError "missing proof"
    let ds := v.getUsedConstants
    for old in #[``Data.integral_forms_long,``Data.heightLe_volume_rows,``sorryAx] do
      if ds.contains old then
        throwError "EDITOR_FIT unexpected original dependency {old}"
    if nm == ``Data.editor_fit_heightLe_volume_rows &&
        !ds.contains ``editor_one_determinant_eventual then
      throwError "missing eventual determinant"
    if nm == ``Data.editor_fit_integral_forms_long &&
        !(ds.contains ``Data.editor_fit_heightLe_volume_rows &&
          ds.contains ``Data.heightLe_volume_ratio_sq) then
      throwError "missing signed suppliers"
    let axs ← collectAxioms nm
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "unexpected axiom {nm}"
  logInfo "EDITOR_FIT_GUARDS_OK"

#print axioms Data.editor_fit_integral_forms_long_original_bridge
