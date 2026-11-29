import Run122B4Enough
import C2SquaredStarMinimal
import Lean

/-!
# Positivity RUN124 — accepted B4; actual family and squared-star join
29 November 2026. New declarations PREPARED, not kernel checked.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c, spine 9740bf58, ledger ff05be6e; lightning checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c consulted.
AGENTS and continuity read. Peer integration 05c78ab5 (same-q IndexLe)
and theta f7308f36 (explicit spread map repair) are distinct live routes.
Preserve them and the editor's both-energy route; no duplicate cold job.

## Accepted evidence — actually inspected
RUN123 status 2e4342eb74b368411dbcd8336372a7bcc8587608, run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46203745800,
returncode 0, wall 691.81s, dated 2026-11-29T00:05:41Z.
Six-root comparison 6a7a959f4dfa32bf9f9637dc1be96598ba432cb5, 28 true guards;
union afd05270c4409d3e6181426745701c46d1fcd250, 195975 declarations, 7780948 edges, zero missing.
Run122B4Enough.log cfc3f0ff58cd986612b03cd07d4bd8cf7eb9ae24:
three standard axiom reports and RUN122_B4_ENOUGH_GUARDS_OK.
Independent connector JS recomputed all 9 shared/old-only/new-only counts
from the actual 8-mask histogram, matching receipt. Old/new enough roots:
195914/195915, shared 195854, old-only 60, new-only 61. Net +1:
structural substitution, NOT proof-size reduction.
audit-5 cad30064499353dbdcded10acaa9316be58b06c1 inspected. All original mass and raw sieve suppliers
survive as in receipt; native endpoint RUN109 remains immutable.

## Dynamic deduction
B4 replay now discharged, so move to the two immediate callers rather
than reopening weighted energy or waiting for theta's independent mass
interface. LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 actual family uses D.short_forms
and D.enough_forms together for the SAME q, B, S, t, y, n, delta, D,
and all complex automorphisms. New B4 theorem has exactly original type,
so no need to rebuild the determinant/index or choose another family.
Squared star module 1bd5f9339e7a588439173ccb8be396f208cfb120 (the actual RUN123 staged file)
uses the family and row positivity directly; replace BOTH (otherwise the
old spread may survive via the unmodified row-positivity route).
Preserve C, crude height, rank deficit, scale bound. Same D everywhere:
  m*remainder <= logB^2*budget.
This joins verified B3/B4 and verified C at their actual A/B/C junction.
New Lean module below transports exact elaborated proof terms with
type/universe guards, no proof search axiom or new mathematical premise.
Executed JS source checks: 3 unique caller substitutions reversible,
6 mutated-anchor controls rejected. No new native execution or
rh_scan/prune/reduce/auto/frontier execution locally. Actual kernel replay
and terminal constructor-inclusive audit remain pending. No general O(N)
proof-discovery or global dependency deletion claim.

RESUME HERE: register a paired 4-root family/star replay using the existing
RUN123/RUN108 authenticated runner, stage Run121RawToFits, Run122B4Enough
and THIS module as Run124B4Star. Require RUN124_B4_STAR_GUARDS_OK,
standard axioms and old/new family + squared-star full union masks,
including old B4 routes (observe, do not blindly ban). If accepted,
send exact star to integration for RUN109 endpoint adapter, preserving
all original graphs and independent human A1-C3 obligations.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def run124Transport (old fresh : Name) (pairs : Array (Name × Name)) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN124 expected theorem {old}"
  let before := orig.value.getUsedConstants
  let ty := orig.type.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams do
      throwError "RUN124 changed supplier statement {a}"
    unless before.contains a && !before.contains b && !ty.contains a do
      throwError "RUN124 expected proof-only edge {old} -> {a}"
  let value := orig.value.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := value })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN124 missing checked proof"
  unless checked.type == orig.type && checked.levelParams == orig.levelParams do
    throwError "RUN124 changed complete statement {fresh}"
  let expected := before.map fun n =>
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let got := checked.value.getUsedConstants
  unless expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) do
    throwError "RUN124 unintended direct graph delta {fresh}"
  unless !got.contains old && pairs.all (fun p => !got.contains p.1 && got.contains p.2) do
    throwError "RUN124 stale direct supplier {fresh}"
  let axs ← collectAxioms fresh
  unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
    throwError "RUN124 nonstandard axiom {fresh}"

open Lean in
run_cmd do
  run124Transport ``Data.exists_family_covolumeSq_le `Data.exists_family_covolumeSq_le_run124
    #[(``Data.enough_forms, ``Data.enough_forms_run122)]
  run124Transport ``run91_squared_star_inequality `run124_b4_squared_star
    #[(``Data.exists_family_covolumeSq_le, `Data.exists_family_covolumeSq_le_run124),
      (``Data.finrank_rows_ne_zero, ``Data.finrank_rows_ne_zero_run122)]
  for (n,required) in #[
    (`Data.exists_family_covolumeSq_le_run124, #[``Data.short_forms]),
    (`run124_b4_squared_star, #[``Data.run90_squared_witness_integral_forms_long,
      ``Data.abs_mainHeight_add_remainder_le])] do
    let .thmInfo info ← getConstInfo n | throwError "RUN124 missing theorem"
    unless required.all (fun x => info.value.getUsedConstants.contains x) do
      throwError "RUN124 lost retained A/C supplier {n}"
  logInfo "RUN124_B4_STAR_GUARDS_OK"

open Real Data Parameters in
example {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
  run124_b4_squared_star

#print axioms Data.exists_family_covolumeSq_le_run124
#print axioms run124_b4_squared_star
