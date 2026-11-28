import New.Endgame.LongForms
import ThetaLeafRun92
import Lean

/-!
RUN104 — actual C row-volume freeness argument cut. 28 November 2026.
SOURCE-MATCHED / PREPARED; no new native verification.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7 /
1c4608f2190154fd4bc4b38fc77db10ec5e60e64 /
579ecc1cafdb28eae7d1c97565700c571dfa7484. AGENTS, SWARM, HANDOFF,
EXPANSION and latest peer commits inspected. RUN103 receipt and status
both returned 404; compute queue run 46137707614 pending at inspection.
Do not claim downstream acceptance or launch a duplicate job.
Accepted RUN102 leaf receipt 492e6c7c2590f849ba59eae6f11517b646d72f44
re-read: native_verified=true, graph_audited=true, prune_executed=true,
caller_replacements_checked=false, full_RH_replay=false.
Accepted leaf source blob a8ea0f3e42fe99aabaa04e0cf675fcda8183e59e.
Accepted object SHA256 09cfb2c1db343b5f6d5369927ac018c5745e9141b0e5266ae2144937c7fc15ce.

Actual missed path: New/Endgame/LongForms.lean (blob
9eff36cf003ac398fbd24361e80e95a03d0b0e05), Data.heightLe_volume_rows,
directly calls Data.classAut_eq_bot_of_le_chosenLevel when proving the
norm_inner_le_one premise for one_determinant. RUN85 and RUN103 route
through A and B, not this C path. The preferred character-boxes RUN91
minimal squared C explicitly RETAINS this row-height supplier
(blob 1bd5f9339e7a588439173ccb8be396f208cfb120). Consequently even a
successful A/B replacement cannot by itself eliminate the original
freeness theorem from the whole star.

Mathematics: K <= chosenLevel suffices for classAut stdRatPoints K g=bot,
by the already accepted two-residue-prime torsion argument. In the actual
row-inner-product proof retain the same K, g and subgroup inclusion;
the old proof of card(Y)<=2*n_m (supplied by bound using D.card_Y_le)
is unnecessary IN THIS APPLICATION. Keep all row independence,
rank-deficit, index, fit family, crude rows, determinant, and volume
premises. No global removal of D.card_Y_le or rank hypotheses elsewhere.
The original C theorem statement and signed height budget are unchanged.
Unlike a same-signature adapter, actually delete the unused argument
from the elaborated application: old(P,D,n,inst,K,hK,hn,g) becomes
new(P,D,n,inst,K,hK,g). The accepted adapter itself is not imported
as a proof dependency of the replacement application.
Check the telescope and result types before transforming; fail closed
on any partially applied old constant. No Main import.

Actual connector JS checks: 3 exact input blobs, 1 unique old source
application, exact reverse substitution, 2/2 missing/duplicated-anchor
controls rejected, 5 retained source anchors, 3 accepted/peer supplier
anchors. The replacement text used for this source check was:
  ThetaRun82.chosenLevel_free (D := D) (Subgroup.map_mono fun _ h ↦
    funext fun _ ↦ (h (.inl _) ⟨⟩).2)
This is NOT an elaborated source replay. The certificate below instead
transforms actual proof terms and requires normal kernel checking.
Original source and prior original/reduced graph evidence retained.
No new rh_scan/prune/reduce/auto/frontier execution or axiom claim.
The A cache lacks LongForms (RUN96); reuse authenticated shared C cache
15234434421 with exact source/Mathlib and compatible leaf object, or
build only absent original closure. Do not redo the accepted leaf.
No URT assumption or root closure.

RESUME HERE: inspect RUN103 receipt first; on the shared authenticated
LongForms environment compile THIS file as ThetaCRowRun104 using accepted
ThetaLeafRun92.olean; require exit 0 and both THETA104_CHECKED markers,
standard axiom reports, strict original/reduced four-root graph and
bounded rh_scan/rh_prune. Record actual old leaf and card_Y_le reachability
rather than asserting absence. Then use ThetaRun104.transport on
Data.run90_squared_witness_integral_forms_long (from C2SquaredStarMinimal)
with (Data.heightLe_volume_rows,Data.heightLe_volume_rows_run104), not
the baseline C variant, at integration's preferred minimal signed star.
Keep the fit/archimedean replacement and all other suppliers; do not
import incompatible older C2 variants. HANDOFF kernel/character boxes/
integration/audit. A2, C, star and RH remain OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

namespace ThetaRun104
open Lean

def audit (old fresh : Name) : Elab.Command.CommandElabM Unit := do
  let a ← getConstInfo old
  let b ← getConstInfo fresh
  unless a.type == b.type && a.levelParams == b.levelParams do
    throwError "THETA104 exact statement changed"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  unless oa.all (fun x => allowed.contains x) &&
      na.all (fun x => allowed.contains x && oa.contains x) do
    throwError "THETA104 new or nonstandard axiom"
  for n in #[old,fresh] do
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) |
      throwError "THETA104 missing proof"
    for dep in info.type.getUsedConstants do
      logInfo m!"THETA104_EDGE|{n}|type|{dep}"
    for dep in v.getUsedConstants do
      logInfo m!"THETA104_EDGE|{n}|value|{dep}"

def transport (old fresh a b : Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo info ← getConstInfo old |
    throwError "THETA104 expected original theorem"
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  unless same && ai.levelParams == bi.levelParams do
    throwError "THETA104 supplier mismatch"
  let before := info.value.getUsedConstants
  unless before.contains a && !before.contains b &&
      !info.type.getUsedConstants.contains a do
    throwError "THETA104 expected proof-only edge"
  let val := info.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  let after := val.getUsedConstants
  let expected := before.map (fun n => if n == a then b else n)
  unless expected.all (fun n => after.contains n) &&
      after.all (fun n => expected.contains n) && !after.contains old do
    throwError "THETA104 unexpected proof edges"
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := info.levelParams, type := info.type, value := val })
  audit old fresh
  logInfo m!"THETA104_CHECKED|{fresh}"

run_cmd do
  let old := ``Data.classAut_eq_bot_of_le_chosenLevel
  let new := ``ThetaRun82.chosenLevel_free
  let oi ← getConstInfo old
  let ni ← getConstInfo new
  unless oi.levelParams == ni.levelParams && oi.levelParams.isEmpty do
    throwError "THETA104 unexpected leaf universes"
  let telescopeOK ← Elab.Command.liftTermElabM do
    Meta.forallTelescope oi.type fun xs result => do
      if xs.size != 8 then return false
      let args := xs.extract 0 6 ++ xs.extract 7 8
      let actual ← Meta.inferType (mkAppN (.const new []) args)
      Meta.isDefEq result actual
  unless telescopeOK do throwError "THETA104 leaf telescope changed"
  let caller := ``Data.heightLe_volume_rows
  let fresh := `Data.heightLe_volume_rows_run104
  let .thmInfo orig ← getConstInfo caller |
    throwError "THETA104 missing row height"
  let before := orig.value.getUsedConstants
  unless before.contains old && !before.contains new &&
      !orig.type.getUsedConstants.contains old do
    throwError "THETA104 expected direct row freeness proof edge"
  let revised := orig.value.replace fun e =>
    match e.getAppFn with
    | .const n us =>
      if n == old && e.getAppArgs.size >= 7 then
        let args := e.getAppArgs
        some (mkAppN (.const new us) (args.extract 0 6 ++ args.extract 7 args.size))
      else none
    | _ => none
  let after := revised.getUsedConstants
  unless !after.contains old && after.contains new &&
      !after.contains ``ThetaRun82.chosenLevel_free_original &&
      !after.contains caller &&
      after.all (fun n => n == new || before.contains n) do
    throwError "THETA104 partial application, stale edge or novel dependency"
  for n in #[``one_determinant, ``Data.crude_rows, ``norm_inner_le_one] do
    unless before.contains n && after.contains n do
      throwError "THETA104 lost determinant/row supplier"
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams,
    type := orig.type, value := revised })
  audit caller fresh
  logInfo m!"THETA104_CARD_Y_LE|before={before.contains ``Data.card_Y_le}|after={after.contains ``Data.card_Y_le}"
  logInfo m!"THETA104_CHECKED|{fresh}"

run_cmd do
  transport ``Data.integral_forms_long `Data.integral_forms_long_run104
    ``Data.heightLe_volume_rows ``Data.heightLe_volume_rows_run104

end ThetaRun104

#print axioms Data.heightLe_volume_rows
#print axioms Data.heightLe_volume_rows_run104
#print axioms Data.integral_forms_long
#print axioms Data.integral_forms_long_run104
