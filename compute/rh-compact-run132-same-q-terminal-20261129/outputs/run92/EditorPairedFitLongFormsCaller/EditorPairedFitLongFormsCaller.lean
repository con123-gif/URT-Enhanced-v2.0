import EditorPairedDeterminantLocalLimit
import Lean

/-!
# Editor: actual LongForms paired fit completion
28 November 2026. HUMAN conditional derivation and executable candidate,
NOT compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
five mandatory lightning checkpoints, SWARM, HANDOFF, EXPANSION, AGENTS.
Fresh actual jobs for 46167991747 and 46180107827 completed successfully;
their independent terminal audits are retained. Current branch peer
6a621024858845ccd2d49b17dc060c7d557e940a records RUN120 rounded-tail
correction (distinct from this C caller). Do not reopen it.
Exact native LongForms.lean blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05; prior fit caller blob
c582c7406d98842955623a172fca9e739d02151b; local paired limit 0d23bd53f015d4c25a41b0beb9f669420b313de0.
No new native Lean, rh_scan/prune/reduce/auto or terminal audit executed;
lean/lake absent. No graph deletion or general O(N) claim.

Dynamic search: first considered using the old per-place completion
twice with independent bounds. Backtrack: the paired premise cannot
imply either separate bound. Keep both witnesses and use a single
basis completion. On the same D,y,theta, fix iota and t>1. Set
j=complexToCp iota.2, j'=j comp conjugation. Row matrices U_L,U_R
satisfy exp(-2e_p)<=t |j'(det U_L)| |j(det U_R)| and the respective
integral-row conditions. The crude-row supplier provides ONE completion
of y, with k additional rows and g=gamma(theta iota)/gamma(1) nonzero.
Use M_L=diag(U_L,g I_k), M_R=diag(U_R,g I_k), same auxiliary rows.
Their determinants are det U_L*g^k, det U_R*g^k, including k=0 and n=0.
The source's goodProjTranslate_mem_integralForms supplies the additional
row integrality at each embedding separately. Multiply the given row
inequality by |j'(g)|^k |j(g)|^k, then substitute the two exact block
identities. This is precisely the paired local-limit premise, not
a new arithmetic hypothesis about the complement. The prior lemma
therefore yields the first signed height V+2delta+d*b with its original
crude-row archimedean and gamma-height budgets. The second signed height
is unchanged and applies to the SAME theta. Multiply reciprocal heights
as in original LongForms, using direct chain nonzero, to obtain
d(H-3L)<=V+2delta. The old uniform determinant input implies the new
paired condition by multiplication; the original IndexLe bridge thus
preserves the exact original C statement, if the Lean candidate checks.

Recomputed resistance: completion is algebraically resolved under the
paired near-row premise. The remaining substantive arithmetic obstacle
is to find the same y and fit theta with the eventual signed paired
budget; there is no new independent completion cost to optimize.
Merge both branches at the unchanged C statement only after verification;
do not retire the uniform branch or any deep supplier. Reject any
attempt to choose theta separately for j and j' or to assert actual
paired savings from a model example. The native actual caller remains
prepared, not accepted.

Executed source checks: 8/8 native/prior common anchors,
1 exact reversible caller-block replacement, 3/3 malformed source
controls rejected. Exact integer block determinant checks: 320 cases,
n,k=0..3, g=-2,-1,1,2, z=0..4, A_ij=((i+1)(j+2)+z(i+2j+1)+i²+j²)
mod 11 - 5 (zero-based); recursive Laplace determinant, empty determinant
1. Checks det diag(A,gI_k)=det A*g^k, including zero dimensions and
singular matrices. Not a native or p-adic row test. Source guards below
are prepared, unexecuted.

RESUME HERE: in the existing shared C1/C2 environment stage the signed,
fit and local limit files as EditorSignedEventualDeterminant,
EditorJointFitPairedDeterminant, EditorPairedDeterminantLocalLimit;
compile this caller and report actual diagnostics/axioms. Only on success
transport the original-statement bridge to the accepted RUN111 star and
compare constructor-inclusive terminal masks. Keep original graphs,
both reciprocal heights and all human A1–C3 obligations.
HANDOFF integration / character boxes / audit / local index.
No new cold build or protected workflow edits.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset LinearMap Real Submodule LevelPlaces.LevelForm Filter

/-- Joint determinant test at the two actual conjugate places, for the same fit family. -/
def Data.EditorPairedFitDetIndexLe {P} (D : Data P) {n} (y : Fin n → D.rows)
    (δ : ℝ) (θ : PrimePadicIso → D.MFoldTwist) :=
  ∃ e : ℕ → ℝ, (∀ᶠ M in atTop, ∑ l ∈ range M with l.Prime, e l ≤ δ) ∧
    ∀ (ι : PrimePadicIso) (t : ℝ), 1 < t →
      let j := complexToCp ι.2
      ∃ ml mr : Matrix (Fin n) (Fin n) ℂ,
        Real.exp (-2 * e ι.1) ≤ t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖) ∧
        (∀ i, D.Θ (θ ι) (∑ k, ml i k • y k) ∈ integralForms ⟨j.comp (starRingEnd ℂ)⟩) ∧
        (∀ i, D.Θ (θ ι) (∑ k, mr i k • y k) ∈ integralForms ⟨j⟩)

lemma Data.editor_pairedFitDetIndex_of_fit {P} {D : Data P} {n}
    {y : Fin n → D.rows} {δ : ℝ} {θ}
    (I : D.EditorFitDetIndexLe y δ θ) : D.EditorPairedFitDetIndexLe y δ θ := by
  obtain ⟨e, he, I⟩ := I
  refine ⟨e, he, ?_⟩
  intro ι t ht
  let j := complexToCp ι.2
  obtain ⟨ml, al, bl⟩ := I ι (j.comp (starRingEnd ℂ))
  obtain ⟨mr, ar, br⟩ := I ι j
  refine ⟨ml, mr, ?_, bl, br⟩
  calc
    _ = Real.exp (-e ι.1) * Real.exp (-e ι.1) := by
      rw [show -2 * e ι.1 = -e ι.1 + -e ι.1 by ring, Real.exp_add]
    _ ≤ ‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖ :=
      mul_le_mul al ar (by positivity) (norm_nonneg _)
    _ ≤ t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖) := by
      simpa using mul_le_mul_of_nonneg_right ht.le (by positivity :
        0 ≤ ‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖)

section
variable {P} {D : Data P} {n} {y : Fin n → _} {δ V}
  (i : LinearIndependent ℂ y)
  (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
  (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V)
include i hn hV

lemma Data.editor_paired_fit_heightLe_volume_rows {θ} (o : D.IsFitFamily θ)
    (I : D.EditorPairedFitDetIndexLe y δ θ) :
    HeightLe (V + 2 * δ + D.rowDim * D.b) fun ι ↦ D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by
  obtain ⟨⟨e, he, I⟩, γ, hγ, s⟩ := I, D.crude_rows
  -- the basis: `z a` is the good part of the auxiliary form `ψ a`
  choose k z ψ J c using exists_extend_basis_of_span_eq_top i ((s ▸ span_image
    (D.goodProjTranslate 1)).trans (by simp [range_smul, NeZero.ne, Module.End.one_eq_id]; rfl))
  choose ψ hψ ez using ψ
  -- size and completion; the matrices of the index, extended by the scalar of the auxiliary forms
  refine (editor_one_determinant_paired_eventual D.Θ (by simp) J (by simpa) (fun _ ↦ norm_map_det_gram_le fun σ ↦
    Sum.comp_elim .. ▸ covolumeSq_elim_le (ez · ▸ normSqAt_goodProjTranslate_le ((hψ _).2 σ))
    (hV σ)) (by simp) (hγ θ o) he (fun _ j ↦ (integralForms ⟨j⟩).carrier) k (fun ι j _ a _ b ↦ ?_)
    ?_).mono (by
    rw [add_right_comm V, add_assoc]; simp [c, field] at *
    grw [(D.le_of_hasLogBound : _ + _ ≤ 4⁻¹ * D.b ^ 3)]; nlinarith [D.logB.exp_pos]) fun _ ↦ le_rfl
  simpa using (norm_inner_le_one _ _ ⟨j⟩
    (fun g ↦ by erw [D.classAut_eq_bot_of_le_chosenLevel (Subgroup.map_mono fun _ h ↦
    funext fun _ ↦ (h (.inl _) ⟨⟩).2) (by bound [D.card_Y_le .refl])]) a b :)
  · intro ι t ht
    let j := complexToCp ι.2
    obtain ⟨ml, mr, hm, hl, hr⟩ := I ι t ht
    let g : ℂ := γ (θ ι) / γ 1
    refine ⟨ml.fromBlocks 0 0 (g • 1), mr.fromBlocks 0 0 (g • 1), ?_, ?_, ?_⟩
    · calc
        _ = Real.exp (-2 * e ι.1) *
            (‖(j.comp (starRingEnd ℂ)) g‖ ^ k * ‖j g‖ ^ k) := rfl
        _ ≤ (t * (‖(j.comp (starRingEnd ℂ)) ml.det‖ * ‖j mr.det‖)) *
            (‖(j.comp (starRingEnd ℂ)) g‖ ^ k * ‖j g‖ ^ k) :=
          mul_le_mul_of_nonneg_right hm (by positivity)
        _ = _ := by simp [g, j, mul_assoc, mul_left_comm, mul_comm]
    · simpa [g, Matrix.one_apply] using! And.intro hl fun a ↦ ez a ▸
        goodProjTranslate_mem_integralForms ⟨j.comp (starRingEnd ℂ)⟩
          ((hψ a).1 _ _ ⟨j.comp (starRingEnd ℂ)⟩ (o.1 ι)) 1
    · simpa [g, Matrix.one_apply] using! And.intro hr fun a ↦ ez a ▸
        goodProjTranslate_mem_integralForms ⟨j⟩ ((hψ a).1 _ _ ⟨j⟩ (o.1 ι)) 1

lemma Data.editor_paired_fit_integral_forms_long {θ} (o : D.IsFitFamily θ)
    (I : D.EditorPairedFitDetIndexLe y δ θ) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  have Z (ϑ : D.MFoldTwist) : D.𝔷 ϑ ≠ 0 := by
    simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot]
  have formula : 0 ≤ 2 * (V + _ + _) + _ :=
    ((((Data.editor_paired_fit_heightLe_volume_rows i hn hV o I).pow 2).mul
      (heightLe_volume_ratio_sq o)).mono le_rfl
      (by simp [field]; simp [Z _])).nonneg
  linarith [(by gcongr; exact D.le_of_hasLogBound :
    D.rowDim * D.b ≤ D.rowDim * (D.logB * D.budget))]
end

lemma Data.editor_paired_fit_integral_forms_long_original_bridge {P} {D : Data P}
    {n} {y : Fin n → D.rows} {δ V}
    (i : LinearIndependent ℂ y)
    (hn : (1 - 4 / D.b ^ 2) * D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp V) :
    D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤ V + 2 * δ := by
  obtain ⟨θ, o⟩ := exists_isFitFamily D
  exact Data.editor_paired_fit_integral_forms_long i hn hV o
    (Data.editor_pairedFitDetIndex_of_fit
      (Data.editor_fitDetIndex_of_eventual o (Data.editor_eventual_detIndex_of_index I)))

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.integral_forms_long
  let b ← getConstInfo ``Data.editor_paired_fit_integral_forms_long_original_bridge
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "EDITOR_PAIRED_CALLER complete original type mismatch"
  for nm in #[``Data.editor_pairedFitDetIndex_of_fit,
      ``Data.editor_paired_fit_heightLe_volume_rows,
      ``Data.editor_paired_fit_integral_forms_long,
      ``Data.editor_paired_fit_integral_forms_long_original_bridge] do
    let some v := (← getConstInfo nm).value? (allowOpaque := true) |
      throwError "missing proof"
    let ds := v.getUsedConstants
    for old in #[``Data.integral_forms_long, ``Data.heightLe_volume_rows,
        ``Data.editor_fit_heightLe_volume_rows, ``Data.editor_fit_integral_forms_long,
        ``one_determinant, ``editor_one_determinant_eventual, ``sorryAx] do
      if ds.contains old then throwError "unexpected old direct dependency {old}"
    if nm == ``Data.editor_paired_fit_heightLe_volume_rows &&
        !ds.contains ``editor_one_determinant_paired_eventual then
      throwError "missing paired determinant supplier"
    if nm == ``Data.editor_paired_fit_integral_forms_long &&
        !(ds.contains ``Data.editor_paired_fit_heightLe_volume_rows &&
          ds.contains ``Data.heightLe_volume_ratio_sq) then
      throwError "missing actual reciprocal height junction"
    let axs ← collectAxioms nm
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "unexpected axiom {nm}"
  logInfo "EDITOR_PAIRED_CALLER_GUARDS_OK"

#print axioms Data.editor_paired_fit_integral_forms_long_original_bridge

/-!
RUN127 editor, 29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine 7cf933971cff3eb7d48a6923e7741ccce16db415;
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e; five URT checkpoints read.
Actual RUN126 status b5f7f864f4bcbb6236856a3fa46147292466d7c4, run 46213485174, 02:01:57 UTC: ERROR.
Actual run92 result: signed eventual, joint fit and paired local limit each exit 0,
guards observed, all requested axioms standard; paired local limit log e145f876be19a5bb04d85737cea314735e1818fd.
Caller log ec0653c32c986dd6ce5b01514ab9bae107504639: line 148 residual goal differs only by
local let j := complexToCp iota.2 versus coerced iota.snd; subsequent sorryAx guard correctly fails.
At the exact common-basis block determinant equality, unfold the local let j explicitly
before simplification. No mathematical premise change, no changes to either integral row proof,
no changes to theta, g, e, t or their quantifiers. Both sides are the same product under the
same embedding, so no cancellation of t (or proof that t != 0) is required. Alternative route
of case-splitting t=0 is rejected: the desired equality holds without it. Recompute resistance:
three accepted suppliers now share one live blocked caller; repair only its definitional alias,
not the arithmetic budget or the entire upstream proof. Preserve RUN109/RUN111 and accepted
relative terminal run 46206535867. No terminal transport until caller and four-root audit pass.
JS executed unique exact source substitution, reverse equality and 3/3 negative controls
(already patched, missing and duplicated anchor). No native Lean execution for NEW repair;
no new native rh_scan/prune/reduce/auto run or general O(N) claim. Existing RUN126 source
and logs retained. Latest peers ba675cf5 (prime margin), 8dfd9239 (joint terminal) and
2c9448d6 (Frobenius index) concern distinct obligations; no duplication of these jobs.
RESUME HERE: inspect compute/rh-compact-editor-paired-c-alias-20261129/status.json and
outputs/run92/EditorPairedFitLongFormsCaller.log plus six_root_comparison.json. If all pass,
join original-type C bridge to current accepted relative terminal and audit full dependency graph.
If not, inspect first actual diagnostic. No human A1-C3 closure or retirement claimed.
HANDOFF integration / audit / character boxes.
-/
