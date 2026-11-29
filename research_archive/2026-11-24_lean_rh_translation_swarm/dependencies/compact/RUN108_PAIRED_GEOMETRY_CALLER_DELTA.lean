import Editor128PairedRelativeTerminal
import Dep105UngradedLiveTransport
import Lean

/-!
RUN108, 29 November 2026 — consolidation only, PREPARED_NOT_COMPILED.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, live ledger
82cde4e8320b751e9972b5b0bebe4fccd3b8ada9, spine
b55b97803890ff1bc33b99f66d3b693350c1d753. Five lightning checkpoints read.
RUN107 handoff 2aa24f5bd39636103028eb47b82f3ce1c160fbd3 retained.
RUN132 stage ee77e557f4894bf9188dbb429eb29e411f559882 read; the
state path compute/rh-compact-run132-same-q-terminal-20261129/status.json
returned 404 at this check. No native outcome inferred. Do not duplicate
or modify its registered replay, or edit editor's ledger/spine.

Actual accepted inputs (state branch cathedral-research-state):
* RUN119 confluence 46232195227, comparison blob
  39a271d8e5f1e7e279765c62a93b0bf7fa781c98, all 74 guards true.
  At terminal bit 256 old crude_rows and urt_chain_volume_ne_zero,
  paired first-height, paired height caller, paired C, finite-fit and
  dep95 relative height are all reachable.
* RUN106 geometry 46232703813, status 1a3860b4937e6eba0d387fdd43032f2f763abf52
  exit 0, comparison feff9ec223f59addb2de50bff322d15818fd68b2,
  all 38 guards true; log 2993884168cab014be9ea0b71133e96823ad7ee9.
  At terminal bit 32 new crude rows and chain nonzero are reachable,
  their old counterparts absent; finite-fit, dep95 and CostsSquares.mul
  still reachable. Old relative terminal and geometry terminal retained.
* Actual archived source blobs: EditorPairedFitLongFormsCaller
  fd3d545283ab85e01f9e74dbb7d5473808f87b1e,
  Editor128PairedRelativeTerminal 405d3368b1fe7be586615a0213f93f5d65351f34,
  Dep105UngradedLiveTransport 986bddee82e3de32878a0a6f98fbc55c1a1dbfee.
  Paths are outputs/run92/MODULE/MODULE.lean in the respective state jobs.

Executed connector JS preflight: 21/21 checks passed, 3/3 malformed
anchor controls rejected. Re-read both comparison JSONs, all 112 parent
guards; bit tests for 14 supplier-presence/absence claims, exact unique
reversible source substitutions for D.crude_rows at paired height and
paired height at its bridge, four accepted direct C guard strings,
accepted geometry type-guard strings and compiler guard/EDGE log.
Negative controls: missing, duplicated, already replaced crude_rows
anchor. This is source/receipt verification, not new Lean compilation
or raw graph traversal. No native rh_scan/prune/reduce/auto/frontier
executed. No O(N) general discovery claim.

Adaptive selection: wholesale dep105_relative_C discards the accepted
paired height, reject; only swapping chain nonzero leaves crude_rows
live; recompute with crude_rows -> paired height -> paired bridge and
merge at the SAME relative C theorem. Both terminal inputs already have
accepted exact types. Retain all old roots. The two replacement paths
share the original D, y, I, theta, e, t, gamma and conjugate embeddings;
there is no extra witness or quantitative premise. The following
three proof-only substitutions implement precisely that caller join.
Do not start another cold endpoint or replay a competing proof variant.

Manuscript section 4 delta: use RUN107's qualitative weighted descent
for both the chain nonvanishing and the grid reachability inside crude
rows; the crude row quantitative estimates and integral completion
remain required. The paired determinant proof is unchanged, as are its
finite-fit and relative second-height premises. This is a scoped
citation of accepted geometric ingredients, not independent proof of
C1-C3. All quantitative CostsSquares, comparison/lift-height, arithmetic
and deep A/B inputs remain OPEN.

RESUME HERE (integration): after actual RUN132 receipt or first
diagnostic, use the accepted geometry modules in the authenticated
shared environment (rebuild from the identical pinned source, not
mixed oleans). Compile this delta as Dep108PairedGeometryCaller before
URTHybridIndexJunction, replacing only its staged supplier
Data.editor128_paired_relative_C with Data.dep108_paired_relative_C;
update its direct and type guards and rebuild existing descendants in
manifest order. If an actual kernel edge differs, stop and inspect it.
Audit constructor-inclusive roots against RUN109, RUN119, RUN106 and
the actual RUN132 parent; record old/new masks at the new terminal.
Do not assume old graded triangle or any quantitative supplier absent.
No new queue, registry or protected workflow edit. No retirement until
the shared terminal audit passes. HANDOFF integration/editor/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × List (Name × Name)) := [
    (`Data.editor_paired_fit_heightLe_volume_rows, `Data.dep108_paired_fit_height,
      [(`Data.crude_rows, `Data.dep105_crude_rows)]),
    (`Data.editor_paired_first_height_bridge, `Data.dep108_paired_first_height_bridge,
      [(`Data.editor_paired_fit_heightLe_volume_rows, `Data.dep108_paired_fit_height)]),
    (`Data.editor128_paired_relative_C, `Data.dep108_paired_relative_C,
      [(`Data.editor_paired_first_height_bridge, `Data.dep108_paired_first_height_bridge),
       (`Data.urt_chain_volume_ne_zero, `Data.dep105_chain_volume_ne_zero)])]
  for (old, fresh, replacements) in stages do
    let .thmInfo orig ← getConstInfo old | throwError "DEP108 expected theorem {old}"
    let before := orig.value.getUsedConstants
    let mut revised := orig.value
    let mut expected := before
    for (a,b) in replacements do
      let ai ← getConstInfo a
      let bi ← getConstInfo b
      let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
      unless same && ai.levelParams == bi.levelParams && before.contains a &&
          !before.contains b && !orig.type.getUsedConstants.contains a do
        throwError "DEP108 expected proof-only edge {old} {a}"
      revised := revised.replace fun e =>
        match e with
        | .const n us => if n == a then some (.const b us) else none
        | _ => none
      expected := expected.map fun n => if n == a then b else n
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "DEP108 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        checked.value == revised &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) do
      throwError "DEP108 unexpected dependency/type delta {fresh}"
    for (a,b) in replacements do
      unless got.contains b && !got.contains a do
        throwError "DEP108 edge not replaced {fresh} {a}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "DEP108 unexpected axiom {fresh}"
    logInfo m!"DEP108_EDGE|{fresh}"
  let .thmInfo h ← getConstInfo `Data.dep108_paired_fit_height |
    throwError "DEP108 missing paired height"
  let hd := h.value.getUsedConstants
  unless hd.contains `Data.dep105_crude_rows &&
    hd.contains ``editor_one_determinant_paired_eventual &&
    !hd.contains ``Data.crude_rows do
    throwError "DEP108 wrong paired height"
  let .thmInfo c ← getConstInfo `Data.dep108_paired_relative_C |
    throwError "DEP108 missing C"
  let ds := c.value.getUsedConstants
  unless ds.contains ``Data.dep95_heightLe_volume_ratio_sq &&
    ds.contains ``exists_isFitFamily_finite_fused_run92 &&
    ds.contains `Data.dep105_chain_volume_ne_zero &&
    ds.contains `Data.dep108_paired_first_height_bridge &&
    !ds.contains ``Data.urt_chain_volume_ne_zero &&
    !ds.contains ``Data.editor_paired_first_height_bridge &&
    !ds.contains ``Data.heightLe_volume_rows &&
    !ds.contains ``Data.heightLe_volume_ratio_sq do
    throwError "DEP108 wrong same-context C suppliers"
  logInfo "DEP108_PAIRED_GEOMETRY_GUARDS_OK"

#print axioms Data.dep108_paired_fit_height
#print axioms Data.dep108_paired_first_height_bridge
#print axioms Data.dep108_paired_relative_C
