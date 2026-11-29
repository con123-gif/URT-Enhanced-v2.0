import New.Endgame.ShortAndEnough
import Run121RawToFits
import Lean

/-!
# Positivity RUN122 — accepted B3 core; actual B4 and enough-forms transport
28 November 2026. Native B3 core ACCEPTED from published RUN121 evidence.
This new B4 replacement is PREPARED, not compiled. Compact source
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 /
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e; five lightning checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c consulted.
Peer theta d2d1638f factors mass (not this replacement); URT 520ee07d
attacks trace; Landau 8db560b6 attacks signed prime deficits. Baseline
46167991747 and new RUN121 Actions pick/run/record jobs all success.

## Accepted evidence and independent mask arithmetic
State branch compute/rh-compact-b3-raw-to-fits-core-20261128/
status.json blob 995c915988c1c9912c7d5fe6ae024ba88b65f624, exit 0, 409.92s,
run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46194224776.
outputs/run92/run92_squared_star_results.json blob bf352208fa3d048191eded759687838ec1cdef2c:
all_requested_checks_ok true, kernel 64.96s exit 0, guard observed;
four standard-axiom probes, graph export exit 0. full_RH_replay false,
human_assembly_verified false. Source Run121RawToFits blob
4521409ef311110e88a12c7b879601cb7e0254fb; object SHA256
c5fbc5860d1a509a9a74bc91ec9cc4ef76e23b307c3afe2585ecf801ac058d98.
outputs/run92/six_root_comparison.json blob 5bf3b376afcf517a52e37a0ef838b187710feef6:
18 guards true, original three B3 names absent from replacement Fits,
raw supplier + original sieve, sum_blocks, finite sieve system and crude
energy conversion present. outputs/run92/union_summary.json blob
eb4c7ee293763b023c41f6e5f90aef0753fb7c4f: 121791 union nodes,
4053610 edges, zero missing. audit-4.json blob
8171fbdec38b494a3277fefe17b1481301fcd063: 121745 nodes, 4048562 edges,
zero missing/bodyMissing/unresolved, no sorryAx/unsafe/partial,
three standard axioms; structural collector agrees.
Independent JS mask arithmetic original bit 1 vs replacement bit 16:
121698 shared, 46 old-only, 47 new-only, net +1.
Not graph compression; no terminal dependency retirement.

## Dynamic search and exact next deduction
Optional monotonicity was the independent failed route and is archived.
After local acceptance, recompute: native B3 replay resistance zero;
weighted recurrence still unformalized and not needed to test B caller;
peer trace and mass routes live but not prerequisites for this transport.
Choose three actual immediate consumer declarations, not another B3 replay.
Source FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76, ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a.
Keep original mass D.finrank_rows_le_mass, same D and unit c, same
seesaw/projectedPoincare, actual rank-spread and row positivity.
No extra assumptions. New enough_forms combines original positive column
dimension, positive row dimension and exact existing few-translates theorem.
Seven unique source substitutions; 7/7 round-trip substitutions across
three complete declarations, 7/7 altered-name negative controls rejected
in connector JS. Exact original source recovered by inverse substitutions.
No new Lean execution here, no native rh_scan/prune/reduce/auto/frontier
execution; local accepted RUN121 evidence is distinct from prepared RUN122.
No claim of O(N) general discovery. No protected workflow change.
Keep RUN109/RUN111 baseline and all human A1-C3 obligations. Do not ban
old transitive names until actual caller and terminal masks confirm.

RESUME HERE: compile this as Run122B4Enough in authenticated RUN121 warm
environment (reuse Run121RawToFits, exact object or fresh source check);
check guard and all three axiom reports. Export original/new B4 spread,
row positivity and enough_forms union (six roots); verify actual masks
before integration uses replacement enough_forms in its existing star.
Do not duplicate theta mass route or cold replay. HANDOFF integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

section FillingCaller
open Filling Module Submodule
variable {P} (D : Data P) (c : ℂˣ)

lemma Data.ramifiedColumns_fill_rows_run122 :
  IsSpread (D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ (c.1 • D.ramifyingOp .univ)) (D.b ^ 2)⁻¹ := by
  have := D.hasLogLower_of_le (le_sub_iff_add_le.2 D.le_of_hasLogBound : D.b ^ 9 ≤ D.N - 1)
  have h := Fits.exists_translate_finrank_comap_le_run110 (ρ :=
    .comp (D.principalRep _) (.mk' _ (by tauto))) (fun _ _ _ ↦ Space.inner_formRep ..) (fun _ ↦
    (D.filling_fits.petersson_poincare · · (@reduceFamily_liftResidue ..))) (fun _ ↦
    isCentralProj_sum_tupleIdem) (fun i ↦ (bad_share_le (M := P.Mω D.s) (q := D.g i) _ (9 * D.logB)
    (card_resField_eq_levelPrime _ i) rfl (card_chosenPlaces _ i) D.nat_lt_of_hasLogBound
    D.nat_lt_of_hasLogBound D.le_of_hasLogBound le_rfl D.le_of_hasLogBound).trans
    (filling.eq_1 D ▸ D.le_of_hasLogBound)) (measureReal_pos_of_isLevel (K := D.chosenLevel))
  erw [(?_ : Representation.asAlgebraHom _ _ = (principalRep ..).asAlgebraHom D.e₀), Shape.r,
    card_rowIndex, ← Nat.card_congr (.piCurry _)] at h
  simp_rw [IsSpread, ← D.columnCoords.finrank_eq, ← (D.columnCoords.ofSubmodule' _).finrank_eq] at h
  refine fun F ↦ (h D.finrank_rows_le_mass F).imp' Sigma.uncurry fun _ h ↦
    .trans (mod_cast finrank_mono fun _ ↦ by simpa using!
    id) (((D.ramifyingOp_finrank_comap_and_short .univ _).1.trans (add_le_add h le_rfl)).trans ?_)
  simp [← add_mul, add_assoc, card_piPlaces, filling]; gcongr; use D.le_of_hasLogBound
  open Fint in simp_rw [asAlgebraHom_eq_sum, reindex_equiv (Equiv.piCurry _)]
  simp [e₀, goodTupleFamilies, tupleIdem, Finset.prod_univ_sum, Fintype.prod_sigma]; rfl

lemma Data.finrank_rows_ne_zero_run122 : finrank ℂ D.rows ≠ 0 := fun e ↦ (D.ramifiedColumns_fill_rows_run122 1
  ⊤).rec fun _ ↦ by erw [finrank_top, e]; norm_num [finrank_pos_iff.2 D.columnCoords.nontrivial,
  ← lt_tsub_iff_left]; use D.lt_of_hasLogBound
end FillingCaller

section EnoughCaller
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm
variable {P} (D : Data P)

lemma Data.enough_forms_run122 : 0 < finrank ℂ D.Column ∧ 0 < D.rowDim ∧
  ∃ t, #t * finrank ℂ D.Column ≤ 5 * D.rowDim * log (1 + D.b ^ 2) ∧ (1 - 4 / D.b ^ 2) * D.rowDim ≤
  finrank ℂ ↥(⨆ s ∈ t, (D.projectedPoincare s).range) := have := D.columnCoords.nontrivial
  ⟨finrank_pos, D.finrank_rows_ne_zero_run122.pos, (exists_few_translates (W :=
    D.rows) (HasLogBound.pos D) (D.ramifiedColumns_fill_rows_run122 _)).imp fun _ ↦ .imp (by simp)
    (·.trans (mod_cast finrank_mono (iSup₂_mono fun _ _ _ ⟨φ, e⟩ ↦ ⟨⟨_, φ, rfl⟩, e⟩)))⟩
end EnoughCaller

open Lean in
run_cmd do
  for (a,b) in #[
    (``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_run122),
    (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_run122),
    (``Data.enough_forms, ``Data.enough_forms_run122)] do
    let A ← getConstInfo a
    let B ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq A.type B.type
    unless same && A.levelParams == B.levelParams do
      throwError "RUN122 changed complete original type {a}"
    let axs ← collectAxioms b
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN122 unexpected axiom {b}"
  for (n,need,avoid) in #[
    (``Data.ramifiedColumns_fill_rows_run122, ``Filling.Fits.exists_translate_finrank_comap_le_run110, ``Filling.Fits.exists_translate_finrank_comap_le),
    (``Data.finrank_rows_ne_zero_run122, ``Data.ramifiedColumns_fill_rows_run122, ``Data.ramifiedColumns_fill_rows),
    (``Data.enough_forms_run122, ``Data.ramifiedColumns_fill_rows_run122, ``Data.ramifiedColumns_fill_rows),
    (``Data.enough_forms_run122, ``Data.finrank_rows_ne_zero_run122, ``Data.finrank_rows_ne_zero)] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) | throwError "RUN122 missing body {n}"
    let ds := v.getUsedConstants
    unless ds.contains need && !ds.contains avoid do
      throwError "RUN122 direct supplier guard {n} {need}"
  logInfo "RUN122_B4_ENOUGH_GUARDS_OK"

#print axioms Data.ramifiedColumns_fill_rows_run122
#print axioms Data.finrank_rows_ne_zero_run122
#print axioms Data.enough_forms_run122
