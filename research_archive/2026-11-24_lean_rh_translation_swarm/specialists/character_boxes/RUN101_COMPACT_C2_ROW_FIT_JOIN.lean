import C2NearRankNormalized
import ThetaCRowRun104
import C1SingleExclusionFitTransport
import Lean

/-!
RUN101 character boxes — 28 November 2026. SOURCE-MATCHED / PREPARED.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION read. Latest peer mixed-pairing
single-lift c8cf67c2 is a different, not yet full-chain construction;
do not assume its single-lift hypotheses at the composite.

New: attach BOTH actual peer suppliers to the existing normalized
near-rank C and propagate to its sharp and original star callers.
Source blobs:
  RUN100_COMPACT_C2_NORMALIZED_NEAR_RANK 1c1e2d9ce2fa7b4556c43a4f1e8030241156ebaf
  theta RUN104_C_ROW_FREENESS_ARGUMENT_CUT a2d2476b32ff8962f64d85df2de2f96300953dc8
  Galois RUN101_COMPACT_SINGLE_EXCLUSION_FIT_TRANSPORT d6a2150fcefa42683c89d99e47f3961632b3802a
  native New/Endgame/LongForms 9eff36cf003ac398fbd24361e80e95a03d0b0e05
  native New/Main 198ed5bf26aa294898931e0649bc2b88f1389f65 (read, NOT imported).
The theta peer replaces the chosen-level freeness application at
Data.heightLe_volume_rows using the already accepted two-residue leaf,
dropping its unused rank premise at that application only.
The Galois peer selects one common m-fold witness via the single
cyclotomic exclusion theorem, retaining the simultaneous all-powers
Selmer bounds. Both downstream suppliers are PREPARED, not accepted.

For the SAME D, independent y, near-rank hypothesis, IndexLe y delta and
all-conjugate covolumeSq <= exp V, use the same fit family for the two
signed heights. Exact squared cancellation gives
  d(H-J-E-b) <= V+2delta.
Keep the RUN100 budget J+E+b<L and the exact reciprocal-height and
archimedean product formula proofs. The normalized C gives
  d(H-L)<=V+2delta,
and the unchanged A/B family gives
  mR<=2L+4x^99+10log(1+b^2)B<=logB^2 B.
No new premises at C or star. No claim that either peer is proved anew,
that near-rank is removed, or that all old dependencies are absent
transitively. A/B, C1/C3 and prime endpoint obligations remain.
Do not substitute a different D, y, or a separate fit family per lift.
This joins the two peer reductions at the actual common C caller;
unlike a replacement only at the original C, the tightened RUN100
star consumes both. No need to compile older C2 variants for this join.
The original C and source-control star remain available as graph roots.

Actually executed connector JS: three exact pinned blobs; five unique
reversible source-edge substitutions; 15/15 missing/duplicated/already
replaced anchor controls rejected; seven retained source anchors and
four peer anchors present. First test attempt used a wrong section-end
delimiter and failed; repaired delimiter, no theorem inferred from it.
These are source checks, not kernel dependency evidence.
Local command -v lean/lake/elan returned empty; git DNS failed.
Run 46122658976 actual workflow conclusion cancelled, jobs empty;
state paths for C2 path repair, C1 path repair and A2 accepted callers
all returned 404. Accepted C2 value-family receipt remains separate.
No native rh_scan/prune/reduce/auto/frontier, new graph or axiom check
executed in this session. No duplicate cold build or queue edit.

RESUME HERE: in the existing authenticated compact C2 workspace, first
replay RUN100 as C2NearRankNormalized and both peer modules independently
against exact prerequisite objects. On acceptance compile THIS file as
C2RowFitJoin; require four RUN101_ROW_FIT_JOIN markers, all axiom reports,
complete original type comparisons and strict constructor-inclusive
graphs for original/reduced row-height, fit, C and star, plus bounded
native scan/prune at the actual callers. Inspect first actual diagnostic
if any; retain all old/new graph evidence and indirect paths. Do not
select this joined variant at the live spine until actual receipts.
HANDOFF integration/kernel/theta/Galois/audit. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Lean in
private def joinC2RowFit (old fresh : Name) (pairs : Array (Name × Name))
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN101 expected theorem {old}"
  let before := orig.value.getUsedConstants
  let ty := orig.type.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !ty.contains a do
      throwError "RUN101 not an exact distinct proof-only supplier: {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none
  let expected := before.map fun n =>
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN101 missing checked value"
  let got := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      !got.contains old && pairs.all (fun p => !got.contains p.1 && got.contains p.2) &&
      retained.all (fun n => before.contains n && got.contains n) do
    throwError "RUN101 changed interface or unexpected direct dependency delta {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  let allowed := #[``propext,``Classical.choice,``Quot.sound]
  unless oa.all (fun n => allowed.contains n) &&
      na.all (fun n => allowed.contains n && oa.contains n) do
    throwError "RUN101 new or nonstandard axiom {fresh}"
  logInfo m!"RUN101_ROW_FIT_JOIN|{fresh}"

open Lean in
run_cmd do
  joinC2RowFit ``Data.run100_integral_forms_long_near_rank
    `Data.run101_joined_near_rank
    #[(``Data.heightLe_volume_rows,``Data.heightLe_volume_rows_run104),
      (``c2_exists_isFitFamily,``c2_exists_isFitFamily_run101)]
    #[``run100_heightLe_nonneg_arch,``Data.run100_heightLe_volume_ratio_sq_exact,
      ``Data.volume_iota_eq_prod_liftVolume,``Data.run100_combined_budget_lt]
  joinC2RowFit ``Data.run100_integral_forms_long_original
    `Data.run101_joined_original
    #[(``Data.run100_integral_forms_long_near_rank,`Data.run101_joined_near_rank)] #[]
  joinC2RowFit ``run100_star_sharp_error `run101_joined_sharp_star
    #[(``Data.run100_integral_forms_long_near_rank,`Data.run101_joined_near_rank)]
    #[``Data.exists_family_covolumeSq_le,``Data.finrank_rows_ne_zero,
      ``Data.abs_mainHeight_add_remainder_le]
  joinC2RowFit ``run100_star_inequality `run101_joined_star
    #[(``run100_star_sharp_error,`run101_joined_sharp_star)]
    #[``Data.le_of_hasLogBound]
  for (a,b) in #[
    (``Data.integral_forms_long,`Data.run101_joined_original),
    (``run100_original_star_control,`run101_joined_star)] do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams do
      throwError "RUN101 native original statement changed {a}"

#print axioms Data.heightLe_volume_rows
#print axioms Data.heightLe_volume_rows_run104
#print axioms c2_exists_isFitFamily
#print axioms c2_exists_isFitFamily_run101
#print axioms Data.integral_forms_long
#print axioms Data.run101_joined_near_rank
#print axioms Data.run101_joined_original
#print axioms run101_joined_sharp_star
#print axioms run100_original_star_control
#print axioms run101_joined_star
