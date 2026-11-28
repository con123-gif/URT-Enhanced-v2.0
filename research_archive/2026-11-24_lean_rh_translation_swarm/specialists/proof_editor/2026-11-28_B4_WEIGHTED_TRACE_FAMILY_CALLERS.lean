import RHWeightedTraceRun113
import New.Endgame.LongForms
import Lean

/-!
# Editor — B4 weighted trace at the actual A+B family and row-positivity callers
28 November 2026. SOURCE-MATCHED / PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission 3adc76221a978016e3505cdf3e36ad688354d7d7;
spine 506b7eff35b209c869626443c054e635c799a3d9;
ledger e517e448ae42f472c3aded1033299db1d18fba82.
Read AGENTS, SWARM, HANDOFF and expansion. Latest integration c20959b9
accepts RUN109 native alternate baseline. Prefer the weighted shared trace
2671a132 (blob 4d0739b3da2034a2644f0a9d09629dfade7bf526) over duplicate editor rank
2561b00d. Both are prepared only. Keep previous evidence.

The original moment theorem takes only an upper bound on row dimension;
it does not require equality with the reference-space dimension.
The RUN113 weighted trace supplies the same row-mass upper bound from
source rigidity alone. Transport this to both uses of the actual spread
theorem: row nonvanishing at c=1 and greedy filling at the original
seesaw scalar c. Preserve the exact same D, moment bounds, ramifying map,
eta=b^-2, finite translate count, lower span dimension, short column
supplier, index and all-conjugate Hadamard bound. No new premises.

Original direct path:
  Data.exists_family_covolumeSq_le -> Data.enough_forms
  -> Data.finrank_rows_ne_zero and Data.ramifiedColumns_fill_rows
  -> Data.finrank_rows_le_mass.
New path uses the weighted replacement in BOTH spread consumers and
retains the original A supplier. Avoid changing only the greedy consumer:
that leaves the original row-mass path via row nonvanishing. The star
also separately consumes row positivity; both replacement endpoints
are provided for that future joint substitution. C1/C2 and other
indirect uses of rigidity are not deleted. No claim of global deletion.

Exact source blobs:
New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05
Connector JS verified 9 unique substitutions, four exact reverse
round trips and 18 missing/duplicate anchor negative controls.
These are source transformations, not Lean execution. Local lean/lake
unavailable; no native rh_scan/prune/reduce/auto/frontier or new graph
verdict. The checks below are executable but not yet run.

Native accepted baseline independently fetched from immutable state commit
8cf590a71ded71a5ebd00fbdea29d6fa45c39427, run 46167991747:
compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
run92_squared_star_results.json (a8b088f03046dd180861e4427697af3b38b1697a),
audit-5.json (d37774def985d483a16867f2a034044b61da829c),
six_root_comparison.json (5bd15b64a5b166d36a60433f6058b9c767e68722).
Kernel exits 0 for squared-star and terminal, graph exit 0; 207825
terminal nodes, 8747620 edges, zero missing, three standard axioms,
no sorryAx/unsafe/partial, all 25 masks/guards true. Original A/B/C
suppliers retained, no original Main terminal shortcut. Human assembly
and full original replay flags false. This is a checked native alternate
terminal, not a new independent proof; no claim this extension is verified.

RESUME HERE: in authenticated warm compact environment compile existing
RHCommonReferenceRun112 then RHWeightedTraceRun113 then this file,
checking the first diagnostic or, on success, exact types, standard
axioms and eight-root old/new graph export. Check BOTH row positivity and
family consumers in the next joint star graph before claiming removal.
Do not duplicate cold jobs or change schedules. HANDOFF integration,
kernel, audit. Independent human reconstruction remains OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

section Fill
open Filling Module Submodule
variable {P} (D : Data P) (c : ℂˣ)

lemma Data.ramifiedColumns_fill_rows_weighted_editor :
  IsSpread (D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ (c.1 • D.ramifyingOp .univ)) (D.b ^ 2)⁻¹ := by
  have := D.hasLogLower_of_le (le_sub_iff_add_le.2 D.le_of_hasLogBound : D.b ^ 9 ≤ D.N - 1)
  have h := Fits.exists_translate_finrank_comap_le (ρ :=
    .comp (D.principalRep _) (.mk' _ (by tauto))) (fun _ _ _ ↦ Space.inner_formRep ..) (fun _ ↦
    (D.filling_fits.petersson_poincare · · (@reduceFamily_liftResidue ..))) (fun _ ↦
    isCentralProj_sum_tupleIdem) (fun i ↦ (bad_share_le (M := P.Mω D.s) (q := D.g i) _ (9 * D.logB)
    (card_resField_eq_levelPrime _ i) rfl (card_chosenPlaces _ i) D.nat_lt_of_hasLogBound
    D.nat_lt_of_hasLogBound D.le_of_hasLogBound le_rfl D.le_of_hasLogBound).trans
    (filling.eq_1 D ▸ D.le_of_hasLogBound)) (measureReal_pos_of_isLevel (K := D.chosenLevel))
  erw [(?_ : Representation.asAlgebraHom _ _ = (principalRep ..).asAlgebraHom D.e₀), Shape.r,
    card_rowIndex, ← Nat.card_congr (.piCurry _)] at h
  simp_rw [IsSpread, ← D.columnCoords.finrank_eq, ← (D.columnCoords.ofSubmodule' _).finrank_eq] at h
  refine fun F ↦ (h D.finrank_rows_le_mass_weighted_run113 F).imp' Sigma.uncurry fun _ h ↦
    .trans (mod_cast finrank_mono fun _ ↦ by simpa using!
    id) (((D.ramifyingOp_finrank_comap_and_short .univ _).1.trans (add_le_add h le_rfl)).trans ?_)
  simp [← add_mul, add_assoc, card_piPlaces, filling]; gcongr; use D.le_of_hasLogBound
  open Fint in simp_rw [asAlgebraHom_eq_sum, reindex_equiv (Equiv.piCurry _)]
  simp [e₀, goodTupleFamilies, tupleIdem, Finset.prod_univ_sum, Fintype.prod_sigma]; rfl

lemma Data.finrank_rows_ne_zero_weighted_editor : finrank ℂ D.rows ≠ 0 := fun e ↦ (D.ramifiedColumns_fill_rows_weighted_editor 1
  ⊤).rec fun _ ↦ by erw [finrank_top, e]; norm_num [finrank_pos_iff.2 D.columnCoords.nontrivial,
  ← lt_tsub_iff_left]; use D.lt_of_hasLogBound
end Fill

section Enough
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm
variable {P} (D : Data P)

lemma Data.enough_forms_weighted_editor : 0 < finrank ℂ D.Column ∧ 0 < D.rowDim ∧
  ∃ t, #t * finrank ℂ D.Column ≤ 5 * D.rowDim * log (1 + D.b ^ 2) ∧ (1 - 4 / D.b ^ 2) * D.rowDim ≤
  finrank ℂ ↥(⨆ s ∈ t, (D.projectedPoincare s).range) := have := D.columnCoords.nontrivial
  ⟨finrank_pos, D.finrank_rows_ne_zero_weighted_editor.pos, (exists_few_translates (W :=
    D.rows) (HasLogBound.pos D) (D.ramifiedColumns_fill_rows_weighted_editor _)).imp fun _ ↦ .imp (by simp)
    (·.trans (mod_cast finrank_mono (iSup₂_mono fun _ _ _ ⟨φ, e⟩ ↦ ⟨⟨_, φ, rfl⟩, e⟩)))⟩
end Enough

section Family
open Finset LinearMap Real Submodule LevelPlaces.LevelForm

lemma Data.exists_family_covolumeSq_le_weighted_editor (D : Data P) : ∃ n, ∃ y : Fin n → _, LinearIndependent ℂ y ∧
    (1 - 4 / D.b ^ 2) * D.rowDim ≤ n ∧
  (∃ δ ≤ 5 * D.rowDim * log (1 + D.b ^ 2) * D.budget, D.IndexLe y δ) ∧ ∀ σ,
  covolumeSq (D.Θ 1 ∘ y) σ ≤ exp (n * (D.mainHeight - D.m * D.remainder + D.logB * D.budget)) := by
  obtain ⟨⟨q, q0, B, hB, ⟨S, hS, sp, size⟩, index⟩, -, -, t, ht, big⟩ :=
    D.short_forms, D.enough_forms_weighted_editor
  -- the family: a basis among the translates
  let Y := Set.image2 (B ·) t S
  obtain ⟨y, hy, -, i⟩ := exists_fun_fin_finrank_span_eq ℂ Y
  rw [(by simp [Y, ← Set.iUnion_image_left, span_iUnion₂, sp]
          simp [hB, range_smul, q0.ne'] : iSup _ = span ℂ Y)] at big
  -- index and length
  exact ⟨_, y, i, big, ⟨_, mul_le_mul_of_nonneg_right ht (HasLogBound.pos D).le, index t _ y
    (Set.image2_subset_left hS <| hy ·)⟩, fun σ ↦ covolumeSq_le
    (have ⟨s, _, φ, h, e⟩ := hy ·; by simpa [e] using size φ h s σ)⟩
end Family

#print axioms Data.ramifiedColumns_fill_rows_weighted_editor
#print axioms Data.finrank_rows_ne_zero_weighted_editor
#print axioms Data.enough_forms_weighted_editor
#print axioms Data.exists_family_covolumeSq_le_weighted_editor

open Lean in
run_cmd do
  let pairs := #[ 
    (``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_weighted_editor),
    (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_weighted_editor),
    (``Data.enough_forms, ``Data.enough_forms_weighted_editor),
    (``Data.exists_family_covolumeSq_le, ``Data.exists_family_covolumeSq_le_weighted_editor)]
  for (a,b) in pairs do
    let .thmInfo x ← getConstInfo a | throwError "missing original {a}"
    let .thmInfo y ← getConstInfo b | throwError "missing replacement {b}"
    unless x.levelParams == y.levelParams && x.type == y.type do
      throwError "editor type mismatch {a} {b}"
    unless (← collectAxioms b).all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
      throwError "editor unexpected axiom {b}"
  let guards := #[
    (``Data.ramifiedColumns_fill_rows_weighted_editor, ``Data.finrank_rows_le_mass_weighted_run113, ``Data.finrank_rows_le_mass),
    (``Data.finrank_rows_ne_zero_weighted_editor, ``Data.ramifiedColumns_fill_rows_weighted_editor, ``Data.ramifiedColumns_fill_rows),
    (``Data.enough_forms_weighted_editor, ``Data.finrank_rows_ne_zero_weighted_editor, ``Data.finrank_rows_ne_zero),
    (``Data.enough_forms_weighted_editor, ``Data.ramifiedColumns_fill_rows_weighted_editor, ``Data.ramifiedColumns_fill_rows),
    (``Data.exists_family_covolumeSq_le_weighted_editor, ``Data.enough_forms_weighted_editor, ``Data.enough_forms)]
  for (root,yes,no) in guards do
    let .thmInfo t ← getConstInfo root | throwError "missing root {root}"
    unless t.value.getUsedConstants.contains yes && !t.value.getUsedConstants.contains no do
      throwError "editor supplier mismatch {root}: {yes} / {no}"
  let .thmInfo f ← getConstInfo ``Data.exists_family_covolumeSq_le_weighted_editor |
    throwError "missing family"
  unless f.value.getUsedConstants.contains ``Data.short_forms do
    throwError "editor original A supplier missing"
  logInfo "EDITOR_WEIGHTED_TRACE_B4_FAMILY_LOCAL_GUARDS_OK"
