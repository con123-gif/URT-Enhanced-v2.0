import New.Filling.FillingTheorem
import ThetaReferenceMassRun113
import Lean

/-!
Theta RUN115 — accepted mass receipt, shared conditional spread caller.
28 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e
and five URT checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
Baseline run 46167991747 jobs success; joined native terminal accepted in spine.
Peers: URT RUN116 520ee07d attacks Moments trace, integration 2ccf67af
works on C junction, acceleration 4ecbe6bb repairs A2 binder. No duplication.

ACCEPTED native local evidence (not a new execution in this session):
run 46191777239, source commit 8c915a502d96dcb78d5aa0eb4bc1b71b682369c5,
state branch compute/rh-compact-theta-reference-mass-20261128/
status.json blob 0420abbf701b572aebbe86abb08655c12ed95b6d, exit 0, 412.82s;
outputs/run114_queue.json 45311d715afdc7d54150d07a1f23d7a899427f62:
authenticated extended cache, fresh leaf recompiled, no missing modules.
outputs/mass/run113.json 84068196ac78d5afeaf36d51e176c8467b1c8dc5:
kernel/graph/prune true, terminal_audit/full_RH_replay false.
kernel.log 653d344ae009132dd55fd50a430be564d0921855:
exact full mass bridge, standard axioms only for all four roots.
union_summary.json c78c19dbe2dc4a6c44538bb3c888298c30ec4831:
190853 union nodes, 7330723 edges, zero missing.
Actual recomputation of 7 mask buckets in connector JS:
root counts 190825, 190849, 136333, 136336; original vs native bridge
4 old-only, 28 new-only, 190821 shared (net +24).
The isolated reference theorem has 136333 nodes, conditional row bound 136336;
the native rank equality restores the large trace graph. Old neatness
Data.classAut_eq_bot_of_le_chosenLevel and classAut_eq_bot both mask 15:
still reachable in ALL four roots. Not a global deletion, not graph compression.
scan_prune.log 1252dc49ccece857a7ddedca2a0bb820c31a13d5:
four bounded scans, no binder reduction; pending 355,396,336,340 respectively.
The full union graph separately complete; bounded scan is not full coverage.

Dynamic choice: after mass acceptance, drop the separate RUN110 replay
as a prerequisite for this route, NOT as a theorem/dependency retirement.
Reconsider trace bypass: conditional bound already has 136336-node closure
but needs SAME maximal-lift rank inequality; integration weighted trace still
unaccepted. Retain original exact rank equality for current unconditional bridge.
Reconsider moment shortcut: peer RUN116 covers it, so backtrack.
Choose actual FillingTheorem caller (blob 801448ae9b895babd0d69dc4f7967d86eb006e76).
Abstract only explicit hMass argument of Fits.exists_translate_finrank_comap_le;
reuse conditional spread for native mass and future weighted rank routes, rather
than duplicate entire moment-to-spread proof. No new premise for final wrapper.
Retain exact D, c unit, ramifying projection/rank, analytic moment, scales.
Row positivity follows from same spread at c=1,F=top, as native proof.
The candidate below is PREPARED, not compiled. It is not a new RH proof.
Actual JS: four unique source edits, 12/12 negative controls rejected,
reverse edits recovered original body exactly before inserting wrapper.
No new native rh_reduce/auto/frontier, scan/prune or kernel execution here.
No global O(N) proof discovery claim. No protected workflow changes.

RESUME HERE: in the authenticated RUN114 workspace (or restore the same
extended archive), authenticate/recompile exact accepted ThetaReferenceMassRun113
and ThetaLeafRun92 source; compile this file as ThetaSpreadRun115; then export
constructor-inclusive union for original spread, conditional spread, wrapper,
original positivity, replacement positivity; preserve supplier masks and audit
actual terminal after integration. Do not re-run the already accepted mass graph
as a separate prerequisite. Accepted job artifact 15282496771, 43369455 bytes,
SHA256 26e1d23d87f53d0259898a5cc6c678a9a90ce98e637866a8391a6b88237c99f9;
mass object SHA256 eb93e8817101a3c829794c4887a772cea5171312a73ab0a097f1a52da3f13970.
HANDOFF integration/kernel/audit. Keep all original and pending obligations.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Filling Module Submodule
variable {P} (D : Data P) (c : ℂˣ)

-- Elaborate the proposition from the exact native declaration's type.
-- The returned expression is a proposition, NOT the existing proof.
open Lean in
elab "thetaSpreadType%" d:term:max c:term:max : term => do
  let e ← Elab.Term.elabTerm (← `(Data.ramifiedColumns_fill_rows $d $c)) none
  Elab.Term.synthesizeSyntheticMVarsNoPostponing
  instantiateMVars (← Meta.inferType e)


set_option maxSynthPendingDepth 3 in
set_option synthInstance.maxHeartbeats 400000 in
lemma Data.ramifiedColumns_fill_rows_of_mass_run115
    (hMass : D.rowDim ≤ Nat.card D.G * D.filling.besselDegree * mass D.E D.r) :
  thetaSpreadType% D c := by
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
  refine fun F ↦ (h hMass F).imp' Sigma.uncurry fun _ h ↦
    .trans (mod_cast finrank_mono fun _ ↦ by simpa using!
    id) (((D.ramifyingOp_finrank_comap_and_short .univ _).1.trans (add_le_add h le_rfl)).trans ?_)
  simp [← add_mul, add_assoc, card_piPlaces, filling]; gcongr; use D.le_of_hasLogBound
  open Fint in simp_rw [asAlgebraHom_eq_sum, reindex_equiv (Equiv.piCurry _)]
  simp [e₀, goodTupleFamilies, tupleIdem, Finset.prod_univ_sum, Fintype.prod_sigma]; rfl

/-- Restore the complete original spread type using the accepted mass bridge. -/
lemma Data.ramifiedColumns_fill_rows_run115 :
  thetaSpreadType% D c :=
  D.ramifiedColumns_fill_rows_of_mass_run115 c D.theta_mass_native_bridge_run113

/-- For admissible data D, the space of rows has nonzero finite dimension over ℂ.

Translates of the columns fill the rows. -/
lemma Data.finrank_rows_ne_zero_run115 : finrank ℂ D.rows ≠ 0 := fun e ↦ (D.ramifiedColumns_fill_rows_run115 1
  ⊤).rec fun _ ↦ by erw [finrank_top, e]; norm_num [finrank_pos_iff.2 D.columnCoords.nontrivial,
  ← lt_tsub_iff_left]; use D.lt_of_hasLogBound


open Lean in
run_cmd do
  let some cv := (← getConstInfo ``Data.ramifiedColumns_fill_rows_of_mass_run115).value? (allowOpaque := true) |
    throwError "THETA115 missing conditional proof"
  let ds := cv.getUsedConstants
  let ci ← getConstInfo ``Data.ramifiedColumns_fill_rows_of_mass_run115
  unless !ci.type.getUsedConstants.contains ``Data.ramifiedColumns_fill_rows do
    throwError "THETA118 old proof leaked into conditional statement"
  unless ds.contains ``Filling.Fits.exists_translate_finrank_comap_le &&
      ds.contains ``Data.ramifyingOp_finrank_comap_and_short &&
      !ds.contains ``Data.finrank_rows_le_mass &&
      !ds.contains ``Data.theta_mass_native_bridge_run113 &&
      !ds.contains ``Data.ramifiedColumns_fill_rows do
    throwError "THETA115 conditional supplier guard"
  for (old, fresh, next) in
      #[(``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_run115,
         ``Data.ramifiedColumns_fill_rows_of_mass_run115),
        (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_run115,
         ``Data.ramifiedColumns_fill_rows_run115)] do
    let a ← getConstInfo old
    let b ← getConstInfo fresh
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
    unless same && a.levelParams == b.levelParams do
      throwError m!"THETA115 changed complete type {old}"
    let some v := b.value? (allowOpaque := true) | throwError "THETA115 missing proof"
    let deps := v.getUsedConstants
    unless deps.contains next && !deps.contains old do
      throwError m!"THETA115 direct supplier guard {fresh}"
    if old == ``Data.ramifiedColumns_fill_rows then
      unless deps.contains ``Data.theta_mass_native_bridge_run113 &&
          !deps.contains ``Data.finrank_rows_le_mass do
        throwError "THETA115 mass bridge guard"
  for n in #[``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_of_mass_run115,
             ``Data.ramifiedColumns_fill_rows_run115, ``Data.finrank_rows_ne_zero,
             ``Data.finrank_rows_ne_zero_run115] do
    unless (← collectAxioms n).all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError m!"THETA115 unexpected axiom {n}"
  logInfo "THETA115_SPREAD_GUARDS_OK"

#print axioms Data.ramifiedColumns_fill_rows
#print axioms Data.ramifiedColumns_fill_rows_of_mass_run115
#print axioms Data.ramifiedColumns_fill_rows_run115
#print axioms Data.finrank_rows_ne_zero
#print axioms Data.finrank_rows_ne_zero_run115
