import C1FiniteFitSquaredStar
import URTNativeEndpointFallback
import Lean

/-!
28 November 2026. INTEGRATION — PREPARED, NOT compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
506b7eff35b209c869626443c054e635c799a3d9,
e517e448ae42f472c3aded1033299db1d18fba82. Read five lightning
checkpoints, AGENTS, SWARM, HANDOFF and recent peers.

Actual joint replay 46174290770 now PASS; prior 404 superseded.
State branch compute/rh-compact-c1-c2-eleven-root-joint-20261128/outputs/run92/run92_squared_star_results.json
blob 9dc89fcedd0de6c7469d7f9387b8df3620577065, eleven_root_comparison.json c2f2a985f0dfc9627ac02858642335b89f66adad.
Three native modules and graph export return zero; 11-root comparison
passes, standard axioms only. New star audit-10 b15105303dfb53c714b4ef757383df7c2eba0d06:
206904 declarations, 8688581 edges, zero missing, no sorryAx or
unsafe/partial nodes. Baseline squared star audit-9 b2e4b362cfc7fbf84284db6d21f1b9f83e8ab647:
206897 declarations, 8687335 edges. Net local change +7 declarations,
+1246 edges: NOT graph compression. Eight old fit/C/star and related
roots absent at finite star; not a full terminal audit. Original deep
A/B/C inputs and the quantitative signed heights remain necessary.

Dynamic branch choice: direct nonzero already queued RUN110; 9d6a5ba4
shows isolated edge cut removes zero terminal nodes. Do not duplicate.
Orbit rank route 8e4c9da1 and 587b6e01 needs near-rank and weighted Smith
budgets, not full rank; leave open. Joint C1/C2 no longer blocked, exact
same star interface with checked proof: only three endpoint edge
substitutions remain. Select this route for integration, not because
graph size falls. Reuse reflection unchanged; retain RUN109 and all
old graphs. No general O(N) proof discovery claim. No new premise.
No Main import or original terminal theorem used as a lemma.

Executed connector checks (16): four blob pins; joint scope; four execution receipts; joint root masks; both star audit receipts; net local delta; source urt_native_primeError; single noncomment supplier urt_native_primeError; reverse replacement urt_native_primeError; source urt_native_right_half; single noncomment supplier urt_native_right_half; reverse replacement urt_native_right_half; source urt_native_zeta_line; single noncomment supplier urt_native_zeta_line; reverse replacement urt_native_zeta_line; joint exact interface guard source.
Initial source scan rejected a reference duplicated in a comment;
reran on comment-free source bodies. Native Lean absent in sandbox;
no new native compilation, graph, rh_scan/prune/reduce/auto/frontier.
Registry checked, no finite-star terminal job at inspected revision.
No duplicate queue registration.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`urt_native_primeError, `urt_finite_primeError, `run91_squared_star_inequality, `run103_finite_squared_star),
    (`urt_native_right_half, `urt_finite_right_half, `urt_native_primeError, `urt_finite_primeError),
    (`urt_native_zeta_line, `urt_finite_zeta_line, `urt_native_right_half, `urt_finite_right_half)]
  for (original, fresh, src, dst) in stages do
    let .thmInfo orig ← getConstInfo original |
      throwError "FINITE_TERMINAL expected theorem {original}"
    let ai ← getConstInfo src
    let bi ← getConstInfo dst
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams &&
      before.contains src && !before.contains dst &&
      !orig.type.getUsedConstants.contains src do
      throwError "FINITE_TERMINAL not an exact proof-only edge {src}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == src then some (.const dst us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams,
      type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh |
      throwError "FINITE_TERMINAL missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == src then dst else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) &&
      got.all (fun n => expected.contains n) &&
      got.contains dst && !got.contains src && !got.contains original do
      throwError "FINITE_TERMINAL direct dependency set changed {fresh}"
    let oa ← collectAxioms original
    let na ← collectAxioms fresh
    let allowed := #[``propext,``Classical.choice,``Quot.sound]
    unless oa.all (fun n => allowed.contains n) &&
      na.all (fun n => allowed.contains n && oa.contains n) do
      throwError "FINITE_TERMINAL added axiom {fresh}"
    logInfo m!"FINITE_TERMINAL_EDGE|{fresh}"
  let .thmInfo root ← getConstInfo `urt_finite_zeta_line |
    throwError "FINITE_TERMINAL missing terminal"
  unless root.value.getUsedConstants.contains ``urt_native_reflection do
    throwError "FINITE_TERMINAL reflection not preserved"
  logInfo "FINITE_TERMINAL_GUARDS_OK"

#print axioms urt_finite_primeError
#print axioms urt_finite_right_half
#print axioms urt_finite_zeta_line

/- RESUME HERE: extend authenticated joint 46174290770 workspace with
already checked RUN109 endpoint module; compile this single module and
run strict constructor-inclusive root comparison for urt_native_zeta_line
and urt_finite_zeta_line. Require three edge guards, standard axioms,
exact interfaces; compare root sets and retained A/B, signed heights,
denominator, data, polar and Landau suppliers. Do not infer indirect
absence. Preserve original graphs. Update live spine/ledger with joint
local acceptance and terminal PREPARED status. Human A/B/C remains open.
HANDOFF integration/kernel/audit/Galois. -/
