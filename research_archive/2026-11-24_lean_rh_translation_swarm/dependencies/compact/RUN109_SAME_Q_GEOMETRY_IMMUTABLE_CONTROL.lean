import Run132SameQTerminal
import Dep108PairedGeometryCaller
import Lean

/-!
RUN109 dependency-lane checkpoint (NOT the frozen integration RUN109).
29 November 2026, consolidation sprint. PREPARED, NOT NATIVE COMPILED.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine
006ae266ebf2cac8db186f5730fe23d343e9cf94, live ledger read; five lightning
checkpoints, SWARM/HANDOFF and AGENTS consulted.

RESULT: correct a comparison hazard in our RUN108 handoff.
Rebuilding URTHybridIndexJunction and all descendants under the SAME
declaration names changes what run132_same_q_zeta_line denotes in the
new environment. That name is then not an immutable control for the
original RUN132 proof. Equal declaration counts would not establish
identity. Instead keep the actual checked RUN132 environment unchanged,
append the accepted geometry suppliers and RUN108 join, and propagate
one proof-only edge through seven exact consumers, under fresh names.
This is a single actual caller integration, not a separate mathematical
variant or another cold job. Original RUN132 remains a real graph root
in the same environment. Rebuild the appended suppliers from authenticated
sources; no mixed oleans. If RUN132 fails, repair it first, do not use
this file to bypass the failed prerequisite.

Actual RUN132 job 46241500852 / 141279176007 still in progress when
checked; status.json on cathedral-research-state returned 404.
RUN106 receipt 46232703813, status blob 1a3860b4937e6eba0d387fdd43032f2f763abf52,
comparison feff9ec223f59addb2de50bff322d15818fd68b2, all 38 guards true.
Geometry terminal bit 32 contains both new qualitative suppliers and
retains dep95 relative second height and CostsSquares.mul.
Original geometry terminal 207860 declarations; not the same-q parent.
RUN109 frozen integration baseline 46167991747 and RUN119 confluence
46232195227 remain unchanged.

Executed source preflight: 31 checks (10 source pins, seven exact
source edge anchors, reversible staged C replacement, imports and
actual guards/root, geometry receipt and selected masks, topological
order); 4 malformed controls rejected (missing and duplicate
anchor, reversed dependent stage, repeated fresh name).
The exact source inputs (path relative to swarm):
- math/2026-11-28_RUN116_HYBRID_INDEX_DIAGNOSTIC_REPAIR.lean  c6ca847357c5bb9db54507afaa646ea1910213b7
- integration/RUN132_SAME_Q_CALLER_STAGE.py  ee77e557f4894bf9188dbb429eb29e411f559882
- integration/2026-11-28_URT_NESTED_HYBRID_FAMILY.lean  d0efb13078a11f5c35c8b628ef73f6fbde023416
- audit/2026-11-29_SAME_Q_RANK_FAMILY_JUNCTION.lean  f548f859c87069975ad2a2aeb07da7ecdfe00782
- integration/2026-11-29_RUN131_DIRECT_FULL_RANK_STAR.lean  f212a090edb0aef061f68467c6d680295f4ea5e5
- dependencies/compact/RUN108_PAIRED_GEOMETRY_CALLER_DELTA.lean  30cebaa9d77401fb1196127354ff43b9d3a7d895
- dependencies/compact/RUN103_UNGRADED_TRIANGLE_CALLERS.lean  068c353aee6fe0947d96e16361c0f0ac8f072463
- dependencies/compact/RUN105_UNGRADED_LIVE_TRANSPORT.lean  986bddee82e3de32878a0a6f98fbc55c1a1dbfee
- integration/RUN132_SHARED_REPLAY.py  bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4
- specialists/proof_editor/RUN128_PAIRED_RELATIVE_TERMINAL.lean  405d3368b1fe7be586615a0213f93f5d65351f34
Reproduction: split each named lemma at the next lemma/theorem or
open Lean in; count its stated call once; for first edge use the
RUN132 exact C string substitution and reverse it. Last three edges
are the RUN132 TERMINAL run132Transport calls. Check each fresh name
once, and if a replacement is itself fresh require earlier creation.
See the transport table below. These are source checks, not a
kernel edge audit; no native engine executed in this run.

Adaptive choice: original proposed in-place rebuild rejected for
control identity; recompute after locating common budget caller and
the three intermediate nested/same-q/rank consumers. One forward
propagation suffices for the seven exact candidate edges, if native
guards confirm each edge. No assumption of global proof-search O(N).
Preserve same D, q, shortness, prefix/tail, y, I, theta, rank and
quantitative C premises. The determinant pair and finite-fit stay live.

RESUME HERE (integration/audit): first inspect actual RUN132 receipt.
If accepted, append only missing geometry modules in order:
Dep103UngradedTriangle (068c353aee6fe0947d96e16361c0f0ac8f072463),
Dep105UngradedLiveTransport (986bddee82e3de32878a0a6f98fbc55c1a1dbfee),
Dep108PairedGeometryCaller (30cebaa9d77401fb1196127354ff43b9d3a7d895),
then this module as Dep109SameQGeometryTransport. Dep96 and Editor128
already in the shared parent's import chain. Use the existing runner,
not a new independent job. Keep RUN132's actual root unchanged.
Audit at least roots:
urt_native_zeta_line, run119_a2_b4_paired_relative_zeta_line,
dep105_relative_zeta_line, run132_same_q_zeta_line, dep109_same_q_zeta_line.
Expected control counts first three 207825,207937,207860 and edges
8747620,8760375,8752286; fourth from actual RUN132 receipt.
For the fresh root require all seven fresh transport names and:
Data.dep108_paired_relative_C
Data.dep108_paired_first_height_bridge
Data.dep108_paired_fit_height
Data.dep105_chain_volume_ne_zero
Data.dep105_crude_rows
Data.dep103_iotaAtLevel_injective
Data.dep103_gridLevelForms_eq_map_iotaPlus
Data.dep95_heightLe_volume_ratio_sq
exists_isFitFamily_finite_fused_run92
editor_one_determinant_paired_eventual
Data.finrank_rows_ne_zero_run122
Data.kernelRun91_exists_indexDvd_Bmu_divisible
Data.run111_span_short_ramifiedColumns
Data.urt_integral_selected_tail_budget
Data.urt_actual_nested_raw_ranks
Data.CostsSquares.mul
Data.heightLe_liftVolume_ratio
Retain audit peer's additional tail/rank guards. Do NOT require the
old RUN132 intermediate route names at the fresh root; observe and
trace any surviving old caller instead. In particular observe old
crude_rows, urt_chain_volume_ne_zero, old injectivity, graded triangle
and all deep arithmetic suppliers, not assume their global absence.
Check old control counts AND exact graph membership/digest and
constructor-inclusive axioms, no unresolved/sorry/unsafe.
If a direct edge is missing, stop and inspect that exact diagnostic.
No dependency retirement or human proof completion claim. Handoff to
integration/editor/audit; no schedule, registry or protected changes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`Data.urt_star_from_index_budget, `Data.dep109_star_from_index_budget, `Data.editor128_paired_relative_C, `Data.dep108_paired_relative_C),
    (`Data.urt_hybrid_star_of_sets, `Data.dep109_hybrid_star_of_sets, `Data.urt_star_from_index_budget, `Data.dep109_star_from_index_budget),
    (`Data.audit_same_q_hybrid_star, `Data.dep109_same_q_hybrid_star, `Data.urt_hybrid_star_of_sets, `Data.dep109_hybrid_star_of_sets),
    (`urt_run131_hybrid_star, `dep109_same_q_star, `Data.audit_same_q_hybrid_star, `Data.dep109_same_q_hybrid_star),
    (`run132_same_q_primeError, `dep109_same_q_primeError, `urt_run131_hybrid_star, `dep109_same_q_star),
    (`run132_same_q_right_half, `dep109_same_q_right_half, `run132_same_q_primeError, `dep109_same_q_primeError),
    (`run132_same_q_zeta_line, `dep109_same_q_zeta_line, `run132_same_q_right_half, `dep109_same_q_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old |
      throwError "DEP109 expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "DEP109 expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh |
      throwError "DEP109 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        checked.value == revised && expected.all (fun n => got.contains n) &&
        got.all (fun n => expected.contains n) && got.contains b && !got.contains a do
      throwError "DEP109 unexpected proof/type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "DEP109 unexpected axiom {fresh}"
    logInfo m!"DEP109_EDGE|{fresh}"
  logInfo "DEP109_SAME_Q_GEOMETRY_GUARDS_OK"

#print axioms dep109_same_q_star
#print axioms dep109_same_q_zeta_line
