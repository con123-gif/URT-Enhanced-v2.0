import C2SquaredStarMinimal
import Run94StarGrid
import EditorNativeRemainderJunction
import Lean

/-!
# Editor — join two separately kernel-accepted segments at the exact star interface
28 November 2026. PREPARED, NOT compiled as a joined module.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF/EXPANSION/continuity read. Recent peer results
ba03414f (C2 graph permission), 228b1f2e (bottom product), 62c41c7c
(tail failure mass), 61678a49 (signed cumulative cost) inspected.

ACTUAL independent receipts retrieved from cathedral-research-state:
1. compute/rh-compact-c2-path-repair-20261128/outputs/run92/
   run92_squared_star_results.json blob 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831,
   C2SquaredStarMinimal.log blob 42dd3c04e86aefe259140ec74c7113c48bec33ab.
   Run 46131256694: native compiler returncode=0 (24.33 s), exact C/star
   statement guards true, six standard axiom reports. Object SHA256
   43b73705c4daa31ccad233793dcd94a0df73ba09ad8f36633f325ea7e6d9bc93.
   Aggregate ERROR solely at graph launch (Permission denied native_graph).
   Six-root audit NOT accepted. RUN102 permission repair already registered;
   do not repeat. Original A/B/C native suppliers still used, not separately
   reconstructed or independently human-audited.
2. compute/rh-compact-prime-star-grid-20261128/outputs/
   run95_star_grid_receipt.json blob b58fac802d12d1f3313fe5dc65ab06520577b841,
   run 46102281476, status blob e26d76e3373fd74a31da5350487f898a8843c7da:
   new_module_checked=true, graph_checked=true, all_requested_checks_ok=true.
   124661 union declarations, 4046494 edges, zero missing, 5 independent
   root audits exit zero; all 15 reachability guards true, four new
   axiom reports standard. Object SHA256
   b08e8b708fedfb4de3e25dfd09c72323ecaeac8911ca313b2e3e4ec99d8f620c.
   Old GoodGrid, TailGrid and ClassGridInputs absent at new conditional root.
   Native star, New.grh and riemannHypothesis absent. This removes the
   separate tail/grid assumption at this accepted conditional interface.
   original_definition_native_bridge_checked=false and
   arithmetic_premise_proved=false, full_RH_replay=false.
3. Editor sign-leaf status and output receipt returned 404 at inspection;
   do not infer failure or success. No need for that pending sign module
   or RUN101 strengthened C for the already accepted RUN91 baseline.

Exact source anchors (connector checks 9/9 present in three blobs):
1bd5f9339e7a588439173ccb8be396f208cfb120, bb5b6bb13884b9d161481e38da357d5fee9a10c8, bf3cb5e27f3f3b688c84e06d3c6e46a36ed4198e.
Source original New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65,
LongForms 9eff36cf003ac398fbd24361e80e95a03d0b0e05. No Main import.
The earlier editor remainder junction is still PREPARED; reuse its
original-to-light-star lemma, do not reproduce its definitional probes.

Mathematical join:
  For all P and all admissible D, S(D)=m R(D) <= logB^2 budget.
  By the exact remainder bridge the same holds with run90Remainder.
  Therefore for each fixed P in the specified class it holds on all
  sufficiently large quartic x and every D at that x (indeed all x).
  This is precisely ClassStarGrid. The accepted RUN94 endpoint selects
  its own native second scale after D1, uses the SAME adjusted data,
  and invokes the quartic/reflection proof. No external PNT tail or
  independently chosen base record. No new arithmetic premise is added.
  The two separately accepted endpoints do not imply a native joined
  proof until this exact bridge and common environment have been checked.
  The human A/B/C supplier frontier remains open even if this join compiles.

Unlike previous GoodGrid+TailGrid or unaccepted signed star candidates,
this is the shortest interface join of actual RUN91 and actual RUN94
receipts. The first lemma remains parametrized by the original star so
the future signed/both-energy star can replace the baseline unchanged.
Do not claim global dependency deletion: original A/B/C, local C graph,
remainder bridge and joined root graph remain to audit. No native Lean
binary locally; no new rh_scan/prune/reduce/auto/frontier run in this
session. All previous graphs, partial failures and premises preserved.

RESUME HERE: use the retained authenticated RUN102 C2 extended workspace
(after its graph acceptance), replay the exact accepted Run88Endpoint,
Run90Adapter, Run91PrincipalBridge and Run94StarGrid source modules there
if not already compiled; compile EditorNativeRemainderJunction, then this
single join as EditorSquaredStarNativeEndpoint. Require both axiom
reports, direct guards, and a constructor-inclusive union graph with the
six existing C roots, five RUN95 roots and the two new join roots. Check
that the new terminal root reaches the actual revised star, actual C,
original family and RUN94 endpoint; reject any path to New.grh,
riemannHypothesis or native star_inequality, and report any remaining
old C/fit/height paths rather than assuming their removal. Reuse compiled
objects and the existing runner; no duplicate cold project build.
Inspect first actual diagnostic, not job label. RH reconstruction OPEN.
HANDOFF TO integration / character boxes / prime / kernel / audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module

theorem editor_class_grid_of_original_star
    (h : ∀ (P : Parameters) (D : Data P),
      D.m * D.remainder ≤ D.logB ^ 2 * D.budget) :
    RHPrimeWindow94.ClassStarGrid := by
  have hl := editor_original_to_light_star h
  unfold RHPrimeWindow94.ClassStarGrid RHPrimeWindow94.StarGrid
  intro P hP hc
  exact Filter.Eventually.of_forall (fun x hx D hD => hl P D)

/-- Native upstream-dependent assembly candidate, not yet replayed.
The accepted RUN91 star retains the original A/B supplier. -/
theorem editor_zeta_line_from_squared_star : RiemannZetaZerosOnLine :=
  RHPrimeWindow94.zeta_line_from_star
    (editor_class_grid_of_original_star (fun P D => @run91_squared_star_inequality P D))

open Lean in
run_cmd do
  for (n, req) in #[
    (``editor_class_grid_of_original_star, #[``editor_original_to_light_star]),
    (``editor_zeta_line_from_squared_star,
      #[``editor_class_grid_of_original_star, ``run91_squared_star_inequality,
        ``RHPrimeWindow94.zeta_line_from_star])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "EDITOR_SQUARED_ENDPOINT unexpected axiom {n}"
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) |
      throwError "EDITOR_SQUARED_ENDPOINT missing theorem value {n}"
    let ds := v.getUsedConstants
    unless req.all (fun k => ds.contains k) do
      throwError "EDITOR_SQUARED_ENDPOINT missing direct supplier {n}"
    for forbidden in [`New.grh, `star_inequality, `riemannHypothesis,
        `run91_original_star_control, `RHPrimeWindow91.zeta_line_from_class_inputs] do
      if ds.contains forbidden then
        throwError "EDITOR_SQUARED_ENDPOINT stale direct supplier {forbidden}"
  logInfo "EDITOR_SQUARED_ENDPOINT_OK"

#print axioms editor_class_grid_of_original_star
#print axioms editor_zeta_line_from_squared_star
