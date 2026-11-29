import Run126B4A2RelativeJoin
import Run116A2RelativeJoin
import Lean

/-!
RUN118 acceleration, 29 November 2026. Audit import umbrella, PREPARED,
not replayed. Compact source 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Actual A2/relative RUN117 terminal PASS, 46219789188 (03:34:59Z),
status 856c6f8115b8249b076c3056c5efdeccc9c234ec. All five audits
passed. Joint 207847 nodes, 8750399 edges, no missing/bodyMissing/
unresolved/sorry/unsafe, standard three axioms. Against native baseline
45 old-only, 67 new-only. Old A2 short_forms/family mask 11 and old
C reciprocal height/volume factorization mask 7: absent from joint bit
16. Generic cost helpers, first signed row height and quantitative
relative split survive. No claim to have eliminated their mathematics.
Union 13b19ef2a2dadac7b107bd9049bea473300c5a07; comparison
327841a79bd1f2064ae7a103806991e2441b0f82; delta
d67d4aa0b3cdf66eb4d2c34c53f0831fe65c5828; audit-4
d192b1a66bb605f076c5de586361e27af85534f1. Independent connector
receipt reconciliation executed: 5 root counts, 5 pair deltas, 55
named guards, 12 observed masks, 6 corrupt controls all rejected.
Histogram: 0 names lost by both parents but recovered in joint;
0 names retained by both parents but absent in joint; 8 names newly
present in only one parent but absent in joint; 4 joint-only names
outside both parents. Thus simply unioning added-name counts would
overcount. These are aggregate sets, not a proof that this property
holds for arbitrary substitutions.

New actual B4 peer replay 46222557162 status error
e537b5c1793c8da64273dd71a9441e032e77cf2c (04:08:26Z).
Run126B4A2RelativeJoin.log 2e253c1d52db048e280179e03a0b0181f064267f
contains all five transport guards and standard axioms.
Graph.log 64d1190e4184c10391dbe2c1306ed5efefc6197e:
"Root theorem not present as checked theorem: run116_a2_relative_zeta_line".
Peer module 33d5275cdf302b991f81df751e6b3df68448356e imports Run124B4Star,
Run114A2JoinedTerminal, Dep96RelativeTerminalTransport, Lean, not
Run116A2RelativeJoin. Peer driver 3d7aeada6f36e5dcf880d041ff2e5f8677258441
selects Run126B4A2RelativeJoin as sole export module. The compiled
sibling module need not be visible in that imported environment.
This is an audit visibility obstruction, not a failed mathematical
transport. Do not remove the comparison root to make audit pass.

Dynamic route: after accepted A2/C join, follow peer B4 junction.
Backtrack from re-proving B4, changing any theorem body, dropping a
root, or importing an old RH conclusion as proof. Add only an import
umbrella for the independent exporter, with all seven exact root
visibility and axiom guards. Imported siblings are available for
comparison but not automatically reachable from the new theorem.
Retain the original graph and all peer proofs. Recompute resistance:
one audit-only module, no new arithmetic premise, then actual export
and constructor-inclusive audit. Coordinate with positivity, not a
second cold replay. No new native rh_scan/prune/reduce/auto/frontier
execution or O(N) general proof search claim in this run.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  for n in #[`urt_native_zeta_line, `urt_finite_nonzero_zeta_line,
      `run114_a2_zeta_line, `dep96_relative_zeta_line,
      `run116_a2_relative_zeta_line, `run124_b4_squared_star,
      `run126_a2_b4_relative_zeta_line] do
    let .thmInfo _ ← getConstInfo n |
      throwError "RUN118 audit root is not a checked theorem: {n}"
    let ax ← collectAxioms n
    unless ax.all (fun a => #[`propext, `Classical.choice, `Quot.sound].contains a) do
      throwError "RUN118 unexpected axioms: {n}"
  logInfo "RUN118_ALL_SEVEN_AUDIT_ROOTS_VISIBLE"

#print axioms urt_native_zeta_line
#print axioms urt_finite_nonzero_zeta_line
#print axioms run114_a2_zeta_line
#print axioms dep96_relative_zeta_line
#print axioms run116_a2_relative_zeta_line
#print axioms run124_b4_squared_star
#print axioms run126_a2_b4_relative_zeta_line

/- RESUME HERE: use RUN118_B4_GRAPH_VISIBILITY_REPLAY.py in the existing
positivity replay queue (do not register duplicates). Require all seven
roots, exact prior parent counts, and full constructor-inclusive audit.
HANDOFF positivity/integration/dependency/audit. Human RH remains OPEN. -/
