import New.Filling.RowDimension
import ThetaLeafRun92
import Lean

/-!
RUN112 THETA — factor the common definite-side mass bound, independent of trace.
28 November 2026. SOURCE-MATCHED / PREPARED, NOT native-replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Preflight: latest mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 506b7eff35b209c869626443c054e635c799a3d9,
ledger e517e448ae42f472c3aded1033299db1d18fba82.
Read the five URT checkpoints (99916ed1, 52b7e4ba, e3ffa251, d1222a0c, da755b6c).
Authenticated native endpoint receipt a8b088f03046dd180861e4427697af3b38b1697a
at immutable state 8cf590a71ded71a5ebd00fbdea29d6fa45c39427:
run 46167991747 all_requested_checks_ok=true, joined kernel/graph accepted,
human_assembly_verified=false. Theta leaf receipt
492e6c7c2590f849ba59eae6f11517b646d72f44: kernel, graph, prune true,
caller_replacements_checked=false. RUN106 receipt still 404 at previously
queried output path; no new native caller acceptance inferred. lean/lake/elan
not installed in local environment. Preserve all actual and pending graphs.

Dynamic search and peer coordination:
* RUN111's spread -> positivity -> enough_forms -> family transport is
  already covered in the integration common-map and editor weighted
  paths. Backtrack instead of writing another duplicate downstream chain.
* Audit's cubic trace fallback (ead2513c61045910dbf4ee352183d3bb6cc1fb78)
  retains the original freeness call. It is viable but has the two-sided
  trace premise. Integration's RUN112 common reference
  (3e983930d61e29766e972ff78a6d9806895a7af2) and RUN113 weighted trace
  (4d0739b3da2034a2644f0a9d09629dfade7bf526) use one-sided rank but still
  call that same old freeness supplier. Both trace candidates are pending.
* Recompute after inspecting the three exact mass tails: the native
  RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316,
  RUN110 b62280cff507791d8502470802811bbc0d5e651b and peer RUN112 have
  byte-identical tails from the algFormEquiv rewrite onwards. The
  reference space is W_m, same admissible D, same LiftIndex witness
  (m, 1<=m, m<=m). Merge their common definite-side state rather than
  maintaining separate proofs of the identical class-count calculation.
* The lowest new mathematical obligation is now just the definite-side
  bound, without ANY trace comparison. Let R=dim goodForms(W_m) and
  M=|G|*besselDegree*mass(E,r). Freeness at the SAME chosen level
  enables the unweighted class sum, the algebraic forms equivalence,
  rank of finite products, and the Harish-Chandra formal degree identity.
  Thus R<=M by subspace inclusion and the native mass calculation.
  For any d=rowDim, d<=R implies d<=M. Exact two-sided rank equality
  is not required at this interface. Retain all actual gap, parameter,
  mass, filling_fits, and class count suppliers; no new hypothesis.
  The trace step is a separate proof of d<=R. This factors the
  arithmetic tail once, supports the old equality and the new inequality,
  and allows local replay before the expensive trace proof is accepted.
  It does not itself prove d<=R. No global deletion or O(N) general
  proof-discovery claim.

Actual connector JS checks:
- compared full arithmetic tail (starting "  erw [← (Space.algFormEquiv")
  across three pinned source declarations; all three byte-identical;
- two unique edits of peer conditional mass body (replace old leaf by
  chosenLevel_free, remove hRow from grw), reverse exactly;
- one exact weighted caller edit (replace conditional mass supplier),
  reverse exactly; 9/9 removed/duplicated/already-edited controls rejected.
No native rh_scan/prune/reduce/auto/frontier execution this run.
The Lean code below is a candidate, not a reported kernel PASS.
Source-check algorithm: require one occurrence of old and none of new;
replace once; reject damaged variants; apply inverse pairs in reverse order.

RESUME HERE: compile the standalone module below in the existing
authenticated ThetaLeafRun92 workspace. If accepted, use the exact
conditional-mass type comparison and single weighted caller edit
recorded at the bottom after peer RUN112/113 are accepted; export
constructor-inclusive original/new roots and actual terminal masks.
Do not launch a duplicate cold build or change protected workflows.
HANDOFF integration / editor / audit / kernel.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

variable {P} (D : Data P)

/-- Same maximal lift used by native RowDimension and peer refLiftRun112. -/
abbrev Data.thetaRefRun112 : D.LiftIndex :=
  ⟨D.m, D.nat_le_of_hasLogBound, le_rfl⟩

/-- The common definite-side mass calculation, not a row-transfer theorem. -/
lemma Data.theta_reference_mass_bound_run112 :
    (Module.finrank ℂ (D.goodForms (D.spaceW D.thetaRefRun112)) : ℝ) ≤
      Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  obtain ⟨⟨_, _, h⟩, A⟩ := exists_isHCParam_of_hasGap D.hasGap_signsY_paramW,
    ThetaRun82.chosenLevel_free (D := D) (n := D.RowIndex) le_rfl
  grw [Submodule.finrank_le]
  erw [← (Space.algFormEquiv _ h _).finrank_eq, finrank_levelSpace_smoothFormRep A, Nat.cast_mul,
    card_classes_eq_classSum A, classSum_one_of_le levelOf_le_Kf, relIndex_levelOf,
    classSum_stdRatPoints_eq_mass, Module.finrank_pi, ← h.prod_formalDegree]
  simpa [Filling.besselDegree, (D.filling_fits.1 _).1, ↓card_rowIndex,
    Orbital.harish_chandra_degree_and_orbital, h.hasGap] using by linarith

lemma Data.finrank_rows_le_mass_reference_theta112
    (hRow : D.rowDim ≤ Module.finrank ℂ (D.goodForms (D.spaceW D.thetaRefRun112))) :
    D.rowDim ≤ Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  calc
    (D.rowDim : ℝ) ≤ (Module.finrank ℂ (D.goodForms (D.spaceW D.thetaRefRun112)) : ℝ) := by
      exact_mod_cast hRow
    _ ≤ _ := D.theta_reference_mass_bound_run112

open Lean in
run_cmd do
  let .thmInfo h ← getConstInfo ``Data.theta_reference_mass_bound_run112 |
    throwError "THETA112 missing mass proof"
  let .thmInfo c ← getConstInfo ``Data.finrank_rows_le_mass_reference_theta112 |
    throwError "THETA112 missing conditional bridge"
  let ds := h.value.getUsedConstants
  unless ds.contains ``ThetaRun82.chosenLevel_free &&
      !ds.contains ``Data.classAut_eq_bot_of_le_chosenLevel &&
      !ds.contains ``Data.finrank_rows_eq_finrank_goodForms &&
      !ds.contains ``Data.finrank_rows_le_mass &&
      !ds.contains ``Data.trace_heckeOnGood_eq do
    throwError "THETA112 mass direct dependency mismatch"
  unless c.value.getUsedConstants.contains ``Data.theta_reference_mass_bound_run112 do
    throwError "THETA112 missing factored supplier"
  for n in #[``Data.theta_reference_mass_bound_run112,
      ``Data.finrank_rows_le_mass_reference_theta112] do
    unless (← collectAxioms n).all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "THETA112 unexpected axiom {n}"
  logInfo "THETA112_REFERENCE_MASS_GUARDS_OK"

#print axioms Data.theta_reference_mass_bound_run112
#print axioms Data.finrank_rows_le_mass_reference_theta112

/- Separate integration probe AFTER peer RUN112/113 acceptance, not compiled here.
   Stage this file as ThetaReferenceMassRun112; import it alongside the peer
   modules. Check conditional full types and universe parameters via Meta.isDefEq.
   Explicit reference identity:
     example {P} (D : Data P) : D.thetaRefRun112 = D.refLiftRun112 := rfl
   Replacement body of weighted mass, new declaration name:
     lemma Data.finrank_rows_le_mass_weighted_theta112 {P} (D : Data P) :
         D.rowDim ≤ Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
       apply D.finrank_rows_le_mass_reference_theta112
       have h := D.trace_heckeOnGood_re_le_sourceRigid_run113
         (V := D.spaceY 0) (V' := D.spaceW D.refLiftRun112)
         D.hasRigidLabels_spaceY_zero 1 (by intro d v hv; simp)
       simpa using h
   Require exact original statement; retain the actual weighted trace proof
   and all other suppliers. Use strict constructor-inclusive exporter:
   the old leaf may survive indirectly through filling_fits, definitions
   or C. Never confuse direct-edge guard with terminal absence.
-/


lemma Data.theta_mass_native_bridge_run113 {P} (D : Data P) :
    D.rowDim ≤ Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  apply D.finrank_rows_le_mass_reference_theta112
  exact le_of_eq (D.finrank_rows_eq_finrank_goodForms D.thetaRefRun112)

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.finrank_rows_le_mass
  let b ← getConstInfo ``Data.theta_mass_native_bridge_run113
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "THETA113 changed full mass statement"
  let some v := b.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.finrank_rows_le_mass_reference_theta112 &&
      ds.contains ``Data.finrank_rows_eq_finrank_goodForms &&
      !ds.contains ``Data.finrank_rows_le_mass do
    throwError "THETA113 direct supplier guard failed"
  unless (← collectAxioms ``Data.theta_mass_native_bridge_run113).all
      (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
    throwError "THETA113 unexpected axiom"
  logInfo "THETA113_EXACT_MASS_BRIDGE_OK"

#print axioms Data.finrank_rows_le_mass
#print axioms Data.theta_mass_native_bridge_run113
