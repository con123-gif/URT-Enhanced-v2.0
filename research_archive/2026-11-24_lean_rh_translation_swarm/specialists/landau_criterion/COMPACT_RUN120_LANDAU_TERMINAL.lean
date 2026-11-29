import Run126B4A2RelativeJoin
import Run118Joined
import Lean

/-!
Landau RUN120, 29 November 2026. PREPARED only, not compiled.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a and five mandatory lightning
checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
Baseline 46167991747 retained; E1 not reopened.

ACTUAL new peer acceptance: visibility replay 46226576105, 29 Nov
05:14:55Z, status 13bf37588556d3cc917cbf22df05e67325bb7864. Seven-root union e9581f8c0de0e89a19b7f95d521507a008362ca1:
207973 nodes, 8773210 edges, zero missing. Terminal audit
112e7238894afc7376f59534c8dc0c7a67bc92cd: 207906 nodes, 8758341 edges, zero missing,
bodyMissing or collectorUnresolved, three standard axioms, no sorry
or unsafe/partial. Delta 8ddb7ea642149ae9a9fb7cc222583f8bf3f7271b: baseline vs combined
207778 shared, 47 old-only, 128 new-only (net +81).
Independent executed JS reconciliation: all seven root counts, all
five paired deltas, terminal audit and named masks; five deliberately
corrupted receipts rejected. This is summary reconciliation, NOT a
fresh raw graph traversal. Masks 604306bd716708b36332a3358fd9af7826114828: old enough_forms
31 (absent at terminal bit 64), old finrank_rows_ne_zero, old spread,
old energy and old sieve 127 (still reached); relative C 88.
Thus do not count local replacements as deletion of the deep B path.

Dynamic branch decision: after actual seven-root acceptance, stop the
visibility repair and do not rebuild the A2/C/analytic arguments. The
theta joined mass job separately failed at mass, status 9a60f6a6;
leave its repair to theta. RUN118 restricted+fused remains pending.
Its two SAME-data B4 inputs can now be propagated to the accepted
RUN126 family/star without reselecting D, q, y, delta, fit family,
Haar or constants. Six proof-only substitutions in five declarations
below preserve exact types and universe parameters; all actual old
proof-body and type-edge guards run inside Lean. Retain the A2 short
forms and relative C suppliers; no RH or Main theorem imported.
Source anchors checked in RUN126 33d5275cdf302b991f81df751e6b3df68448356e and RUN118
1519bbf77d9ab9dcf1db1c3669ce6e14ad9cf0b2: five parent caller blocks, six source/fresh
supplier pairs and topological order. No new mathematics assumed,
no native execution of this module or native reduction engine this turn.

RUN119 intake correction (not a mathematical failure): fused B2
source actually imports active_b2_energy; immutable input manifest
9ec61971377bc887b7043c8bc6245c2d38d0e3eb records its 16860608-byte object SHA256
eeb2f8302b7406fc846ce6ed5dc0f5db1182e0804718d511ac885c86a1040649.
RUN119 dd70033161ae3dff8547f3121abf69893b1c3938 only pins active_b2_fused. Before running
RUN119 add this transitive object to the authenticated intake (unique
unshadowed file, verify digest); the fused object's own hash does not
authenticate an independently supplied import. Obtain the B2 object
from its original authenticated workspace or rebuild only its exact
accepted source in the same pinned workspace. Artifact 15275367223
contains B3 and is distinct. Do not mix mismatched object builds.
RUN119 has not been executed here; not registered for another cold
build. Do not advance this terminal candidate until the 20-root
RUN118/119 receipt actually passes.

RESUME HERE: authenticate active_b2_energy plus all RUN119 listed
objects in the shared pinned workspace, execute RUN119 unchanged
with additional intake verification, then only on its twenty-root
PASS compile this file as Run120LandauTerminal. Audit the accepted
RUN126 terminal and this new terminal together (and retain existing
seven-root and twenty-root graphs), both exact terminal types,
required new leaves, original residual rank/sieve/energy paths and
both signed height inputs. Observe old masks, do not assume absence.
Use one constructor-inclusive union; no retirement before it passes.
HANDOFF integration / positivity / acceleration / audit.
Independent human RH reconstruction remains OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true
open Lean

private def run120Transport (old fresh : Name) (pairs : Array (Name × Name))
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN120 expected theorem"
  let before := orig.value.getUsedConstants
  let typeEdges := orig.type.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless ai.levelParams == bi.levelParams && same do
      throwError "RUN120 supplier type/universe mismatch: {a} -> {b}"
    unless before.contains a && !before.contains b && !typeEdges.contains a do
      throwError "RUN120 missing distinct proof-only edge: {old} -> {a}"
  unless retained.all (fun n => before.contains n) do
    throwError "RUN120 missing retained direct supplier: {old}"
  let target (n : Name) : Name :=
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let value := orig.value.replace fun e =>
    match e with
    | .const n us =>
      if target n == n then none else some (.const (target n) us)
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := value })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN120 missing theorem"
  unless checked.type == orig.type && checked.levelParams == orig.levelParams do
    throwError "RUN120 changed statement"
  let expected := before.map target
  let actual := checked.value.getUsedConstants
  unless expected.all (fun n => actual.contains n) && actual.all (fun n => expected.contains n) do
    throwError "RUN120 direct graph delta mismatch"
  unless !actual.contains old && retained.all (fun n => actual.contains n) &&
      pairs.all (fun p => !actual.contains p.1 && actual.contains p.2) do
    throwError "RUN120 stale or missing supplier"
  let axs ← collectAxioms fresh
  unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
    throwError "RUN120 nonstandard axiom"
  logInfo m!"RUN120_JOIN|{fresh}"


run_cmd do
  run120Transport ``Data.run126_a2_b4_family `Data.run120_landau_family
    #[(``Data.enough_forms_run122, ``Data.enough_forms_run118joined)] #[``Data.run111_short_forms]
  run120Transport ``run126_a2_b4_relative_star `run120_landau_star
    #[(``Data.run126_a2_b4_family, `Data.run120_landau_family),
      (``Data.finrank_rows_ne_zero_run122, ``Data.finrank_rows_ne_zero_run118joined)] #[``Data.dep96_relative_C]
  run120Transport ``run126_a2_b4_relative_primeError `run120_landau_primeError
    #[(``run126_a2_b4_relative_star, `run120_landau_star)] #[]
  run120Transport ``run126_a2_b4_relative_right_half `run120_landau_right_half
    #[(``run126_a2_b4_relative_primeError, `run120_landau_primeError)] #[]
  run120Transport ``run126_a2_b4_relative_zeta_line `run120_landau_zeta_line
    #[(``run126_a2_b4_relative_right_half, `run120_landau_right_half)] #[]
  logInfo "RUN120_LANDAU_TERMINAL_GUARDS_OK"

#print axioms Data.run126_a2_b4_family
#print axioms Data.run120_landau_family
#print axioms run126_a2_b4_relative_star
#print axioms run120_landau_star
#print axioms run126_a2_b4_relative_primeError
#print axioms run120_landau_primeError
#print axioms run126_a2_b4_relative_right_half
#print axioms run120_landau_right_half
#print axioms run126_a2_b4_relative_zeta_line
#print axioms run120_landau_zeta_line
