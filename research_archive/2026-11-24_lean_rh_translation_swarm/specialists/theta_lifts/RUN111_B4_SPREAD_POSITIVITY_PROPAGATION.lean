import New.Filling.FillingTheorem
import ThetaRowRun110
import Lean

/-!
RUN111 — source-matched B4 caller propagation (PREPARED, NOT COMPILED).
28 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b, spine
506b7eff35b209c869626443c054e635c799a3d9, ledger e517e448ae42f472c3aded1033299db1d18fba82.
All five URT checkpoint contents read (99916ed1, 52b7e4ba, e3ffa251, d1222a0c, da755b6c).
Native endpoint run 46167991747 receipt blob a8b088f03046dd180861e4427697af3b38b1697a
confirms zero exits for native endpoint and graph, standard axioms, human assembly false.
Preserve that root and its graph. The authenticated ThetaLeafRun92 receipt blob
492e6c7c2590f849ba59eae6f11517b646d72f44 confirms leaf kernel/graph/prune only,
caller_replacements_checked=false. RUN110 row certificate cb86e85e7e3c1126e6999b8d6743aaa3fde64990
is still a prerequisite, not an accepted replacement.

Dynamic local choices, with exact context D:
(1) Check independent row-bound supplier; RUN110 replaces the single freeness application.
(2) Explore replacing moment-to-spread rank conversion; peer centered filling/spectral
    reduction and global-energy caller already cover this. Backtrack rather than duplicate.
(3) Explore rewriting the filling instance and Poincare definition; RUN108/109 cover this
    route, but proof-term verification remains outstanding. Keep as viable alternative.
(4) Recompute resistance on actual FillingTheorem.lean (blob
    801448ae9b895babd0d69dc4f7967d86eb006e76): the sole explicit row-mass
    argument is h D.finrank_rows_le_mass F. Substitute RUN110 here, preserving
    all other premises including the actual analytic moment bound, ramifying rank
    and shortness, c unit, projections and scale guards.
(5) Propagate the same context to positivity: the original nonzero-row proof
    consumes spread ONLY at c=1, F=top. No new analytic estimate or positivity
    premise needed. For d=0 all maps into rows vanish; the preimage of top
    has full column dimension, whereas the native spread inequality at d=0
    has coefficient 1/2+b^-2<1. Nonzero column space yields contradiction.
    Thus the positivity consumer can use the exact replacement spread theorem.
    Do not infer the stronger converse or delete the underlying spread proof.
    Retain old and new roots; the old freeness leaf may survive via filling_fits,
    instance arguments, or elsewhere. No global retirement. No claim of O(N)
    general proof search.

Exact source test actually executed in connector JS: 4 unique substitutions,
12/12 negative controls (removed, duplicated, already-replaced anchors),
reverse substitutions recover complete original source byte for byte.
Algorithm: for each pair (a,b), require exactly one a and no b; replace once;
reject all three damaged inputs; apply reversed pairs in reverse order.
Pinned Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444 confirms hD is an explicit
premise of Fits.exists_translate_finrank_comap_le; do not remove hD.
FillingAdmissible.lean b52e37db6879e90b3592d2bc5d2a78140c79c86d confirms the
separate class-count/instance route. No native scan/prune/reduce/auto/frontier
execution or new graph receipt this run. No new cold build or protected workflow edit.

RESUME HERE: in the existing authenticated compact workspace, stage RUN110 as
ThetaRowRun110, compile it against ThetaLeafRun92, then compile this module only
if its actual receipt passes. Export the four original/replacement roots with
constructor-inclusive masks and retained supplier guards, then hand to integration
for actual star consumer substitution. Do not remove any old mathematics until
terminal audit. HANDOFF kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Filling Module Submodule

variable {P} (D : Data P) (c : ℂˣ)

lemma Data.ramifiedColumns_fill_rows_run111 :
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
  refine fun F ↦ (h D.finrank_rows_le_mass_run110 F).imp' Sigma.uncurry fun _ h ↦
    .trans (mod_cast finrank_mono fun _ ↦ by simpa using!
    id) (((D.ramifyingOp_finrank_comap_and_short .univ _).1.trans (add_le_add h le_rfl)).trans ?_)
  simp [← add_mul, add_assoc, card_piPlaces, filling]; gcongr; use D.le_of_hasLogBound
  open Fint in simp_rw [asAlgebraHom_eq_sum, reindex_equiv (Equiv.piCurry _)]
  simp [e₀, goodTupleFamilies, tupleIdem, Finset.prod_univ_sum, Fintype.prod_sigma]; rfl

/-- For admissible data D, the space of rows has nonzero finite dimension over ℂ.

Translates of the columns fill the rows. -/
lemma Data.finrank_rows_ne_zero_run111 : finrank ℂ D.rows ≠ 0 := fun e ↦ (D.ramifiedColumns_fill_rows_run111 1
  ⊤).rec fun _ ↦ by erw [finrank_top, e]; norm_num [finrank_pos_iff.2 D.columnCoords.nontrivial,
  ← lt_tsub_iff_left]; use D.lt_of_hasLogBound

open Lean in
run_cmd do
  for (old, fresh, oldEdge, newEdge) in
      #[(``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_run111,
          ``Data.finrank_rows_le_mass, ``Data.finrank_rows_le_mass_run110),
        (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_run111,
          ``Data.ramifiedColumns_fill_rows, ``Data.ramifiedColumns_fill_rows_run111)] do
    let a ← getConstInfo old
    let b ← getConstInfo fresh
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
    unless same && a.levelParams == b.levelParams do
      throwError m!"THETA111 changed original type {old}"
    let some av := a.value? (allowOpaque := true) | throwError "THETA111 missing old proof"
    let some bv := b.value? (allowOpaque := true) | throwError "THETA111 missing new proof"
    let ad := av.getUsedConstants
    let bd := bv.getUsedConstants
    unless ad.contains oldEdge && bd.contains newEdge &&
        !bd.contains oldEdge && !bd.contains old do
      throwError m!"THETA111 caller guard failed {fresh}"
    if old == ``Data.ramifiedColumns_fill_rows then
      for n in #[``Filling.Fits.exists_translate_finrank_comap_le,
          ``Data.ramifyingOp_finrank_comap_and_short] do
        unless ad.contains n && bd.contains n do
          throwError m!"THETA111 retained supplier absent {n}"
    let aa ← collectAxioms old
    let ba ← collectAxioms fresh
    let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
    unless aa.all (fun n => allowed.contains n) &&
        ba.all (fun n => allowed.contains n && aa.contains n) do
      throwError "THETA111 unexpected axiom"
    for n in #[old, fresh] do
      let i ← getConstInfo n
      let some v := i.value? (allowOpaque := true) | throwError "THETA111 missing graph value"
      for dep in i.type.getUsedConstants do
        logInfo m!"THETA111_EDGE|{n}|type|{dep}"
      for dep in v.getUsedConstants do
        logInfo m!"THETA111_EDGE|{n}|value|{dep}"
      logInfo m!"THETA111_AXIOMS|{n}|{← collectAxioms n}"
    logInfo m!"THETA111_CHECKED|{fresh}"

#print axioms Data.ramifiedColumns_fill_rows_run111
#print axioms Data.finrank_rows_ne_zero_run111
