import New.Filling.RowDimension
import ThetaLeafRun92
import Lean

/-!
RUN110 — independent B4 row-dimension freeness cut.
28 November 2026. SOURCE-MATCHED / PREPARED; no native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.

RUN106 actual status blob 322f5942617a64136d650d43ea4f968f30abfdca
reports no_result (run 46163213500, job 141035008964). Job metadata
shows Run job failed before artifact upload; run106.json absent;
job log endpoint returns BlobNotFound. No compiler failure inferred.
Replayed its 16 exact Python patch anchors, 32 negative source controls,
and seven-pair roster in connector JS; all matched, not a Python or Lean run.
Do not repeat the same blind replay or change protected workflows.
Local lean/lake/elan absent and git remote DNS failed.

New/Filling/RowDimension.lean blob 5f8292b806de0cc8a11c560b573efb6ec7fe7316:
Data.finrank_rows_le_mass calls the old freeness theorem DIRECTLY, in
addition to the independent filling_fits path in RUN109. The premise
K = D.chosenLevel is exactly reflexive inclusion. Use accepted
ThetaRun82.chosenLevel_free instead of the old rank-bound invocation.
The other D.nat_le_of_hasLogBound remains in
finrank_rows_eq_finrank_goodForms; it is not redundant here.
No change to HC parameter, formal degree, mass, cardinality, G,
Bessel system, or filling record. No new premise and no dependence
on the unaccepted RUN105/108/109 modules for this local cut.
Actual consumer Data.ramifiedColumns_fill_rows (FillingTheorem.lean
801448ae9b895babd0d69dc4f7967d86eb006e76) uses this dimension bound.
It retains the analytic Fits.exists_translate_finrank_comap_le,
ramification rank/shortness, and all quantitative scale assumptions.
Do not claim B4 closed.

Actual source test: authenticated row source; 2 exact substitutions
(name and leaf application), 6/6 removed/duplicated/already-replaced
controls rejected after correcting initial prefix-only rename anchor,
byte-for-byte reversal, exactly one remaining explicit
nat_le_of_hasLogBound. Native code below checks original type/universes,
axiom subset and old/new direct edges. Recursive old-leaf absence is
NOT asserted (filling_fits etc. can retain it).
No native scan/prune/reduce/auto/frontier or graph receipt this run.
Original source and all previous graphs remain preserved.

RESUME HERE: in the existing shared compact B4 environment with
authenticated ThetaLeafRun92, compile this independent row theorem
and audit its two roots with the constructor-inclusive graph and
native scan/prune. Do not require RUN106 acceptance for this local
cut. Retain the old/new leaf masks and remaining filling_fits path;
handoff the checked row-bound supplier to the actual spread caller.
No new queue/cold build. HANDOFF kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

variable {P} (D : Data P)

lemma Data.finrank_rows_le_mass_run110 : D.rowDim ≤
  Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  obtain ⟨⟨_, _, h⟩, A⟩ := exists_isHCParam_of_hasGap D.hasGap_signsY_paramW,
    ThetaRun82.chosenLevel_free (D := D) (n := D.RowIndex) le_rfl
  grw [D.finrank_rows_eq_finrank_goodForms ⟨_, D.nat_le_of_hasLogBound, le_rfl⟩,
    Submodule.finrank_le]
  erw [← (Space.algFormEquiv _ h _).finrank_eq, finrank_levelSpace_smoothFormRep A, Nat.cast_mul,
    card_classes_eq_classSum A, classSum_one_of_le levelOf_le_Kf, relIndex_levelOf,
    classSum_stdRatPoints_eq_mass, Module.finrank_pi, ← h.prod_formalDegree]
  simpa [Filling.besselDegree, (D.filling_fits.1 _).1, ↓card_rowIndex,
    Orbital.harish_chandra_degree_and_orbital, h.hasGap] using by linarith


run_cmd do
  let old := ``Data.finrank_rows_le_mass
  let fresh := ``Data.finrank_rows_le_mass_run110
  let a ← Lean.getConstInfo old
  let b ← Lean.getConstInfo fresh
  unless a.levelParams == b.levelParams do
    Lean.throwError "THETA110 universe mismatch"
  let ok ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.isDefEq a.type b.type
  unless ok do Lean.throwError "THETA110 type mismatch"
  let some av := a.value? (allowOpaque := true) |
    Lean.throwError "THETA110 old proof missing"
  let some bv := b.value? (allowOpaque := true) |
    Lean.throwError "THETA110 new proof missing"
  let ad := av.getUsedConstants
  let bd := bv.getUsedConstants
  let oldLeaf := ``Data.classAut_eq_bot_of_le_chosenLevel
  let newLeaf := ``ThetaRun82.chosenLevel_free
  unless ad.contains oldLeaf && !bd.contains oldLeaf &&
      bd.contains newLeaf && !bd.contains old do
    Lean.throwError "THETA110 freeness cut failed"
  for n in [``Data.finrank_rows_eq_finrank_goodForms, ``Data.filling_fits] do
    unless ad.contains n && bd.contains n do
      Lean.throwError m!"THETA110 retained supplier absent {n}"
  let aa ← Lean.collectAxioms old
  let ba ← Lean.collectAxioms fresh
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  unless aa.all (fun n => allowed.contains n) &&
      ba.all (fun n => allowed.contains n && aa.contains n) do
    Lean.throwError "THETA110 unexpected axiom"
  for n in #[old, fresh] do
    let i ← Lean.getConstInfo n
    let some v := i.value? (allowOpaque := true) |
      Lean.throwError "THETA110 missing value"
    for d in i.type.getUsedConstants do
      Lean.logInfo m!"THETA110_EDGE|{n}|type|{d}"
    for d in v.getUsedConstants do
      Lean.logInfo m!"THETA110_EDGE|{n}|value|{d}"
    Lean.logInfo m!"THETA110_AXIOMS|{n}|{← Lean.collectAxioms n}"
  Lean.logInfo "THETA110_CHECKED"

#print axioms Data.finrank_rows_le_mass
#print axioms Data.finrank_rows_le_mass_run110
