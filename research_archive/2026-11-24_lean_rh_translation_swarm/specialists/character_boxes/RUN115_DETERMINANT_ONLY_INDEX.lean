import New.Endgame.LongForms
import Lean

/-!
# RUN115 — determinant-only index at the actual near-rank C consumer
28 November 2026. Source-matched human deduction and executable candidate,
NOT compiled. Credit Alpöge, Sernau, Claude and collaborators.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Latest mission c894234c49cf82dac100631755fe71fc01127a7b, spine
506b7eff35b209c869626443c054e635c799a3d9 and ledger
e517e448ae42f472c3aded1033299db1d18fba82; five URT checkpoints read.
Prior work: RUN114 full rank conditional shortcut; peer 59fae0d3 hybrid
near-rank family, 98bd89dc nested family, dc55e8a7 orbit index. Keep all.
Fresh joint receipt state compute/rh-compact-c1-c2-eleven-root-joint-20261128:
status blob 00c8c577d06eeb5482f58dd421f12e19413b9a61, run 46174290770,
returncode 0; eleven_root_comparison c2f2a985f0dfc9627ac02858642335b89f66adad,
all guards true; union e2c2b92cb4c76071eeb32ac8870e11ad60800bba,
11 roots 206933 nodes 8699353 edges zero missing. Finite fit joined star
accepted, but both signed heights still present. This is not terminal
transport or human reconstruction. Existing terminal 46167991747 retained.

Dynamic branches in exact contexts:
1. Full rank C (RUN114): obstruction full span + uniform index; peer
   hybrid establishes a conditional near-rank route without full span.
   Backtrack from requiring full rank, keep that branch archived.
2. Inspect actual native C consumer, LongForms.lean
   9eff36cf003ac398fbd24361e80e95a03d0b0e05, and one_determinant
   329f004f845b9e2becc896419c8594e82dfef0a6. IndexLe in ShortAndEnough
   b99eea0689be372d84362c58272b705e104b6a3a demands entries in embValRing;
   C immediately maps them to COMPLEX entries, and one_determinant
   requires only complex recombination + determinant lower bound +
   integral lifted outputs. No integrality of coefficients is used
   afterwards. Recompute resistance: weaken the index interface without
   changing n, y, theta, pairing, archimedean bounds or completion.
3. With new interface, consider local bases varying with prime AND
   embedding AND twist, but all recombinations of the SAME global y.
   This removes the requirement of an integral change of coordinates;
   it does not remove the requirement of a controlled determinant.
   The old prefix/tail construction gives the new premise automatically.
   New search target below is relative determinant rather than index of
   intersection. No claim that actual native rows exhibit cancellation.

Human proof of a strictly weaker local criterion:
Over a discretely valued field K with ring O and uniformizer pi, take
a fixed basis y of an n-dimensional span W and reference lattice A=Oy.
Let J be a full lattice of vectors having integral lifts (or any full
lattice contained in that set), with bases realized over the coefficient
field of y. In coordinates of A, write J=P diag(pi^s_i) O^n, P in
GL_n(O), s_i signed integers. A basis of J has recombination matrix
with determinant valuation sum_i s_i. Thus determinant-only cost is
max(0,sum_i s_i) log p for |pi|=p^-1 (adjust for ramification otherwise).
The old coefficient-integral condition forces rows in A intersect J,
whose determinant valuation is sum_i max(0,s_i). The latter can be
strictly larger; signs cancel only WITHIN the same prime/place/twist,
not across primes. A single bound e_l must majorize the former cost
uniformly for every embedding and coprime twist at l, and all finite
sums of e_l must remain <=delta. Even if signed e are supplied, they
can be clamped to their positive parts because every finite subset
of the positive support is already covered by the sum premise.

Example: y=(p^-a e1,p^b e2) and integral target O^2, a,b>=0.
Then diag(p^a,p^-b) maps y to (e1,e2), determinant p^(a-b).
Every old coefficient-integral matrix giving integral outputs has
first column divisible by p^a, hence determinant divisible by p^a;
diag(p^a,1) attains equality. At a=b>0 new cost zero, old cost a log p.
This is an exact example of strict weakening, not evidence for actual D.

Alternative frame route: for a finite generating set S in W, in any
fixed coordinates choose local minor I maximizing |det T_I|. For
each global independent y selected from S, |det T_I/det T_y|>=1.
If this local maximizing basis can be recombined into integral lifts
with determinant cost e_l, multiplying by the transition to y gives
DetIndexLe for ANY chosen global y. More generally maximize
|det T_I| times the lower bound on its local recombination determinant
and compare with |det T_y|; this permits different local prefix/tail
choices. A rank guarantee alone gives no such weighted minor bound.
This is the next substantive local arithmetic obstruction; do not
replace it by assumed full orbit span or uniform lattice equality.

Actual sandbox execution: JS BigInt diagonal rational valuation
regression 324 cases, 256 strict improvements; no failures.
Reproduce: p in [2,3,5,7], a,b in 0..8, reduce p^a/p^b by gcd,
count factors p in numerator minus denominator, compare a-b and a.
The strict condition is max(0,a-b)<a. This does not test native D.
Actual source adaptation checked 3 unique reversible substitutions
on the complete pinned row-height declaration, exact reverse recovered.
Prepared Lean guards below NOT executed; native Lean/lake absent here.
No rh_scan/prune/reduce/auto execution or graph cuts claimed.
The full-rank branch remains open; near-rank C still retains crude_rows.
No global dependencies retired until terminal audit.

RESUME HERE: in the authenticated existing C1/C2 workspace compile the
determinant-only bridge and actual near-rank row-height/C declarations;
then hand the weakened interface to marked local-index lane to bound
the signed determinant uniformly using the SAME normalized short rows.
Do not cold-build, duplicate the joint terminal transport, or delete
the verified baseline.
HANDOFF: integration / theta / local-index / kernel / audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm

/-- Only the determinant and integrality of the lifted outputs matter. -/
def Data.DetIndexLe {P} (D : Data P) {n} (y : Fin n → D.rows) (δ : ℝ) :=
  ∃ e : ℕ → ℝ, (∀ U, ∑ l ∈ U, e l ≤ δ) ∧
    ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ, l.Coprime ϑ.levelNorm →
      ∃ u : Matrix (Fin n) (Fin n) ℂ,
        (-e l).exp ≤ ‖ιₚ u.det‖ ∧
        ∀ i, D.Θ ϑ (∑ k, u i k • y k) ∈ integralForms ι

lemma Data.run115_detIndex_of_index {P} {D : Data P} {n}
    {y : Fin n → D.rows} {δ : ℝ} (I : D.IndexLe y δ) :
    D.DetIndexLe y δ := by
  obtain ⟨e, he, hindex⟩ := I
  refine ⟨e, he, fun l _ ι ϑ c ↦ ?_⟩
  obtain ⟨u, hu, hm⟩ := hindex l ι ϑ c
  refine ⟨(algebraMap embValRing ℂ).mapMatrix u, ?_, ?_⟩
  · simpa [← RingHom.map_det, -RingHom.mapMatrix_apply] using hu
  · simpa using hm

section

variable {P} {D : Data P} {n} {y : Fin n → _} {δ V}
  (i : LinearIndependent ℂ y)
  (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
  (I : D.DetIndexLe y δ)
  (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
include i hn I hV

lemma Data.run115_heightLe_volume_rows_detIndex {θ} (o : D.IsFitFamily θ) :
    HeightLe (V + 2 * δ + D.rowDim * D.b) fun ι ↦ D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by
  obtain ⟨⟨e, he, I⟩, γ, hγ, s⟩ := I, D.crude_rows
  -- the basis: `z a` is the good part of the auxiliary form `ψ a`
  choose k z ψ J c using exists_extend_basis_of_span_eq_top i ((s ▸ span_image
    (D.goodProjTranslate 1)).trans (by simp [range_smul, NeZero.ne, Module.End.one_eq_id]; rfl))
  choose ψ hψ ez using ψ
  -- size and completion; the matrices of the index, extended by the scalar of the auxiliary forms
  refine (one_determinant D.Θ (by simp) J (by simpa) (fun _ ↦ norm_map_det_gram_le fun σ ↦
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

lemma Data.run115_integral_forms_long_detIndex :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := exists_isFitFamily D
  have Z (ϑ : D.MFoldTwist) : D.𝔷 ϑ ≠ 0 := by
    simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]
  have formula : 0 ≤ 2 * (V + _ + _) + _ :=
    ((((Data.run115_heightLe_volume_rows_detIndex i hn I hV o).pow 2).mul
      (heightLe_volume_ratio_sq o)).mono le_rfl
      (by simp [field]; simp [Z _])).nonneg
  linarith [(by gcongr; exact D.le_of_hasLogBound :
    D.rowDim * D.b ≤ D.rowDim * (D.logB * D.budget))]

end

lemma Data.run115_integral_forms_long_original_bridge {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ :=
  Data.run115_integral_forms_long_detIndex i hn
    (Data.run115_detIndex_of_index I) hV

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.integral_forms_long
  let b ← getConstInfo ``Data.run115_integral_forms_long_original_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN115 original statement mismatch"
  for nm in #[``Data.run115_detIndex_of_index,
      ``Data.run115_heightLe_volume_rows_detIndex,
      ``Data.run115_integral_forms_long_detIndex,
      ``Data.run115_integral_forms_long_original_bridge] do
    let info ← getConstInfo nm
    let some v := info.value? (allowOpaque := true) | throwError "RUN115 missing proof"
    let ds := v.getUsedConstants
    for old in #[``Data.heightLe_volume_rows,``Data.integral_forms_long,``sorryAx] do
      if ds.contains old then
        throwError "RUN115 unexpected original dependency {old}"
    if nm == ``Data.run115_heightLe_volume_rows_detIndex &&
        !ds.contains ``one_determinant then
      throwError "RUN115 missing determinant"
    if nm == ``Data.run115_integral_forms_long_detIndex &&
        !(ds.contains ``Data.run115_heightLe_volume_rows_detIndex &&
          ds.contains ``Data.heightLe_volume_ratio_sq) then
      throwError "RUN115 missing signed suppliers"
    let axs ← collectAxioms nm
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN115 unexpected axiom {nm}"
  logInfo "RUN115_DET_INDEX_GUARDS_OK"

#print axioms Data.run115_detIndex_of_index
#print axioms Data.run115_heightLe_volume_rows_detIndex
#print axioms Data.run115_integral_forms_long_detIndex
#print axioms Data.run115_integral_forms_long_original_bridge
