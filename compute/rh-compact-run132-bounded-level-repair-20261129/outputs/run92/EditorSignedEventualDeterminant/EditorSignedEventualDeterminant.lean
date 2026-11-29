import New.Endgame.LongForms
import Lean

/-!
# Editor: signed eventual prime budget at the actual C determinant consumer
28 November 2026. Human derivation, source adaptation PREPARED, NOT native replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
506b7eff35b209c869626443c054e635c799a3d9, ledger e517e448ae42f472c3aded1033299db1d18fba82,
AGENTS, SWARM, HANDOFF, EXPANSION and the five lightning checkpoints
99916ed1, 52b7e4ba, e3ffa251, d1222a0c, da755b6c. Fresh terminal audit
d37774def985d483a16867f2a034044b61da829c (run 46167991747):
207825 declarations, 8747620 edges, zero missing, standard three axioms,
no sorryAx or unsafe/partial nodes. C1/C2 local joint status
00c8c577d06eeb5482f58dd421f12e19413b9a61 passes, run 46174290770.
Keep terminal baseline, no new native verification in this note.

Dynamic route:
1. Last editor e146cb3c obtained conditional weighted orbit-basis witness.
   No actual native Smith budget; do not claim that route complete.
   Peer 59fae0d3 hybrid and 71da7390 scalar budget retain near-rank; audit
   0bcb9830 repairs scalar tail; theta c30f2c52 handles B4 mass. Do not redo.
2. Peer 4a50baeebda8594b7a4e601eb1f3a5acbfd2bcbd determinant-only C removes
   coefficient integrality but keeps every finite subset sum. Recompute
   after reading actual Heights.lean: HeightLe only consumes sufficiently
   large prime INITIAL segments. one_determinant's he is used once,
   in the constructed height witness. Backtrack from demanding each cost
   nonnegative and from the extra modular orbit-rank assumption.
3. With the SAME normalized y, same theta and completion gamma, weaken
   he to eventual sum over primes below M. Keep uniform e_l across all
   embeddings and coprime twists; no new arithmetic assumption. This is a
   strictly weaker interface, not proof that actual D achieves a smaller
   budget. Existing finite-subset witnesses imply it immediately.
   Do not retire any old root until actual replay + terminal audit.

Human proof: put A=det Gram(Theta_1 x), A != 0. For each p-adic iso i,
let j=complexToCp(i), and choose matrices m_j, m_(j comp conj) giving
integral lifted rows and determinant magnitudes >= exp(-e_p)|j gamma|^k
at the respective embeddings. The cross Gram matrix of these rows is
integral; its determinant has norm <=1. Factor before taking norms:
 |j(det Gram(Theta_theta x))| * |(j comp conj)(det m_left)| *
 |j(det m_right)| <=1.
Therefore |j(det Gram(Theta_theta x))| <= exp(2 e_p) *
 |j(gamma * conjugate gamma)|^(-k).
This is the exact local step of one_determinant. Use A as the global
HeightLe witness with arch bound alpha, local bounds 2e_p, and the
eventual inequality alpha+sum_(p<M)2e_p <= alpha+2delta.
Combine with existing gamma height and the native basis completion to
recover V+2delta+d*b. Squared reciprocal height then recovers original C
without change. No individual e_p >=0 assumption is necessary.

Strictness at interface: choose finite support e_2=-log 2, e_3=log 2,
all else 0. Every sufficiently large initial segment sums to 0, but
the singleton {3} is positive. This shows strictness of the budget
predicate, not existence of those particular costs on actual D.
Actual realizability example with n=1, y=1/2 in Q, target Z_p:
det cost at p=2 is +log 2, at p=3 use identity (cost 0).
For y'=3/2, the signed local determinant cost at p=3 is -log 3
and at p=2 +log 2; all other costs 0. The eventual sum is log(2/3).
The maximum finite-subset cost is log 2. Both choices use valid local
recombination into Z_p; a negative cost is not a free saving in V+2delta.
Rational change y -> q y changes arch Gram bound V by 2n log|q|,
local determinant costs by n log|q|_p, and their sum by -n log|q|;
hence the combined bound is invariant by product formula. Do not optimize
by arbitrary basis rescaling, or assume unrelated embeddings can be merged.

A further valid human weakening (not implemented here): need only a
bound on the PRODUCT of the two conjugate-place determinant magnitudes,
not each separately. The same inequality above proves this immediately,
with one e_p uniform for all actual paired places. This branch may help
asymmetric local data, but there is no actual paired witness from D yet.
Retain both branches and prioritize the executable eventual interface.

Exact source OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6, Heights.lean
a18a99e1f76a6e963113cae8f906ddc99814f518, LongForms.lean
9eff36cf003ac398fbd24361e80e95a03d0b0e05. Caller based on peer
RUN115 blob bae4654bf445e308dc42f7d6552f7f6775085303; the three source substitutions each reversible,
nine damaged/duplicate/already-edited controls rejected; three caller
substitutions reverse exactly before namespace rename.
Executed connector JS integer-exponent models: 1331 signed triples,
1115 strictly weaker finite-subset bounds, 37268 scaling checks,
2 signed-order controls. Reproduce:
for x,y,z in -5..5, compare x+y+z with max(x,0)+max(y,0)+max(z,0);
for n=1..4, k=-3..3, check 11+2*x=(11-2*n*k)+2*(x+n*k).
This verifies coefficient identities, not p-adic native inputs.
No native Lean/rh_scan/rh_prune/rh_reduce/auto executed; no complexity
or dependency deletion claim. Native guard code below is unexecuted.

RESUME HERE: compile the eventual determinant and actual C caller in
the authenticated shared C1/C2 workspace after the peer determinant-only
bridge is replayed; check original complete type and all axiom/graph
guards. Then bound actual signed local determinant costs of the SAME
normalized near-rank y, not model lattice data. No cold build.
HANDOFF integration / character boxes / audit / local-index.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

section
open Module InnerProductSpace Finset EuclideanSpace Complex Matrix WithLp Fintype AddChar Submodule
  OrthonormalBasis LinearMap Real NormedField Filter
variable {Θ V W S : Type} [AddCommGroup V] [Module ℂ V] [NormedAddCommGroup W]
  [InnerProductSpace ℂ W] [Module.Finite ℂ V] [Module.Finite ℂ W]

lemma editor_one_determinant_eventual {θ : _ → Θ} {H : Θ → Type} [∀ ϑ, NormedAddCommGroup (H ϑ)] [∀ ϑ,
  InnerProductSpace ℂ (H ϑ)] (u : ∀ ϑ, W →ₗ[ℂ] H ϑ) {o} (hu : (⇑(u o)).Injective) [Fintype S] {x :
  S → W} (i : LinearIndependent ℂ x) (hk : finrank ℂ W = card S) {α δ g} (hα : ∀ σ : ℂ ≃+* ℂ, ‖σ
  (gram ℂ (u o ∘ x)).det‖ ≤ Real.exp α) {γ : _ → ℂ} (γ0 : ∀ ι, γ ι ≠ 0) (hγ : HeightLe g fun ι ↦ (‖γ
  ι‖ ^ 2 :)⁻¹) {e : ℕ → ℝ} (he : ∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) (Λ : ∀ ι : PrimePadicIso, (ℂ →+* ℂ_[ι.1]) →
  Set (H (θ ι))) (k : ℕ) (w : ∀ ι j, ∀ x ∈ Λ ι (j.comp (starRingEnd ℂ)), ∀ y ∈ Λ ι j, ‖j ⟪x, y⟫_ℂ‖ ≤
  1) (l : ∀ ι j, ∃ m, Real.exp (-e ι.1) * ‖j (γ ι)‖ ^ k ≤ ‖j (det m)‖ ∧ ∀ i, ∑ l, m i l • u _ (x
  l) ∈ Λ ι j) : HeightLe (α + 2 * δ + k * g) fun ι ↦ (u (θ ι)).normDet ^ 2 / (u o).normDet ^ 2 := by
  have Z := det_gram_ne_zero_iff_linearIndependent.2 (i.map_injOn _ hu.injOn)
  refine (IsUnit.div_mul_cancel (by simp [Pi.isUnit_iff, *]) _).subst
    (.mul ⟨_, α, 2 • e, Z, hα, fun ι ↦ ?_, by
      filter_upwards [he] with M hM
      simpa [← mul_sum, nsmul_eq_mul] using
        add_le_add_left (mul_le_mul_of_nonneg_left hM (by norm_num : (0 : ℝ) ≤ 2)) α⟩ (hγ.pow k))
  -- at `ι`, the products of the integral combinations for `j ∘ conj` and for `j` are integral
  choose m a b using l ι
  let j := complexToCp ι.2
  have : ‖j (_ᴴᵀ * (_ * (m j)ᵀ)).det‖ ≤ 1 := IsIntMatrix.det_mem (R := valuation.integer.comap j)
    fun i k ↦ star_dotProduct_gram_mulVec (u _ ∘ x) (m _ i) _ ▸ w ι j _ (b ..) _ (b ..)
  -- the Gram determinant is the squared volume (`⟨.neg _⟩`: minus the standard orthonormal basis)
  simp [gram, ← by simpa [normDet_comp_of_finrank_eq, gram, *] using (u · ∘ₗ
    (PiLp.basisFun 2 ..).constr ℂ x |>.normDet_sq_eq_det_gram ⟨.neg _⟩), ← (γ ι).conj_mul'] at *
  grw [← j.comp_apply, ← a, ← a] at *
  simp [j, Z, field, mul_pow, Real.exp_neg, ← Real.exp_nsmul] at *; bound

end

open Finset LinearMap Real Submodule LevelPlaces.LevelForm Filter

/-- Only the determinant and integrality of the lifted outputs matter. -/
def Data.EditorEventualDetIndexLe {P} (D : Data P) {n} (y : Fin n → D.rows) (δ : ℝ) :=
  ∃ e : ℕ → ℝ, (∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) ∧
    ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ, l.Coprime ϑ.levelNorm →
      ∃ u : Matrix (Fin n) (Fin n) ℂ,
        (-e l).exp ≤ ‖ιₚ u.det‖ ∧
        ∀ i, D.Θ ϑ (∑ k, u i k • y k) ∈ integralForms ι

lemma Data.editor_eventual_detIndex_of_index {P} {D : Data P} {n}
    {y : Fin n → D.rows} {δ : ℝ} (I : D.IndexLe y δ) :
    D.EditorEventualDetIndexLe y δ := by
  obtain ⟨e, he, hindex⟩ := I
  refine ⟨e, Filter.Eventually.of_forall (fun M ↦ he (filter Nat.Prime (range M))), fun l _ ι ϑ c ↦ ?_⟩
  obtain ⟨u, hu, hm⟩ := hindex l ι ϑ c
  refine ⟨(algebraMap embValRing ℂ).mapMatrix u, ?_, ?_⟩
  · simpa [← RingHom.map_det, -RingHom.mapMatrix_apply] using hu
  · intro i
    change D.Θ ϑ (∑ k, (algebraMap embValRing ℂ (u i k)) • y k) ∈ integralForms ι
    simpa only [IsScalarTower.algebraMap_smul] using hm i

section

variable {P} {D : Data P} {n} {y : Fin n → _} {δ V}
  (i : LinearIndependent ℂ y)
  (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
  (I : D.EditorEventualDetIndexLe y δ)
  (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
include i hn I hV

lemma Data.editor_eventual_heightLe_volume_rows_detIndex {θ} (o : D.IsFitFamily θ) :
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
    fun ι j ↦ (I _ ⟨j⟩ _ (o.1 ι)).imp' (· |>.fromBlocks 0 0 ((γ (θ ι) /
    γ 1 : ℂ) • 1)) fun _ ↦ .imp (by grw [·]; simp)
    (by simpa [Matrix.one_apply] using! And.intro · fun a ↦ ez a ▸
    goodProjTranslate_mem_integralForms ⟨j⟩ ((hψ a).1 _ _ ⟨j⟩ (o.1 ι)) 1)).mono (by
    rw [add_right_comm V, add_assoc]; simp [c, field] at *
    grw [(D.le_of_hasLogBound : _ + _ ≤ 4⁻¹ * D.b ^ 3)]; nlinarith [D.logB.exp_pos]) fun _ ↦ le_rfl
  simpa using (norm_inner_le_one _ _ ⟨j⟩
    (fun g ↦ by erw [D.classAut_eq_bot_of_le_chosenLevel (Subgroup.map_mono fun _ h ↦
    funext fun _ ↦ (h (.inl _) ⟨⟩).2) (by bound [D.card_Y_le .refl])]) a b :)

lemma Data.editor_eventual_integral_forms_long_detIndex :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := exists_isFitFamily D
  have Z (ϑ : D.MFoldTwist) : D.𝔷 ϑ ≠ 0 := by
    simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]
  have formula : 0 ≤ 2 * (V + _ + _) + _ :=
    ((((Data.editor_eventual_heightLe_volume_rows_detIndex i hn I hV o).pow 2).mul
      (heightLe_volume_ratio_sq o)).mono le_rfl
      (by simp [field]; simp [Z _])).nonneg
  linarith [(by gcongr; exact D.le_of_hasLogBound :
    D.rowDim * D.b ≤ D.rowDim * (D.logB * D.budget))]

end

lemma Data.editor_eventual_integral_forms_long_original_bridge {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ :=
  Data.editor_eventual_integral_forms_long_detIndex i hn
    (Data.editor_eventual_detIndex_of_index I) hV


open Lean in
run_cmd do
  let a ← getConstInfo ``Data.integral_forms_long
  let b ← getConstInfo ``Data.editor_eventual_integral_forms_long_original_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "EDITOR_EVENTUAL original statement mismatch"
  for nm in #[``editor_one_determinant_eventual,
      ``Data.editor_eventual_detIndex_of_index,
      ``Data.editor_eventual_heightLe_volume_rows_detIndex,
      ``Data.editor_eventual_integral_forms_long_detIndex,
      ``Data.editor_eventual_integral_forms_long_original_bridge] do
    let info ← getConstInfo nm
    let some v := info.value? (allowOpaque := true) | throwError "missing proof"
    let ds := v.getUsedConstants
    for old in #[``one_determinant,``Data.heightLe_volume_rows,``Data.integral_forms_long,``sorryAx] do
      if ds.contains old then
        throwError "EDITOR_EVENTUAL unexpected original dependency {old}"
    let axs ← collectAxioms nm
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "EDITOR_EVENTUAL unexpected axiom {nm}"
  let some v := (← getConstInfo ``Data.editor_eventual_heightLe_volume_rows_detIndex).value? (allowOpaque := true) |
    throwError "missing caller"
  unless v.getUsedConstants.contains ``editor_one_determinant_eventual do
    throwError "missing replacement determinant"
  logInfo "EDITOR_EVENTUAL_GUARDS_OK"

#print axioms editor_one_determinant_eventual
#print axioms Data.editor_eventual_integral_forms_long_original_bridge
