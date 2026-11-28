import Dep95RelativeHeightLocalUnit
import URTFiniteNonzeroTerminal
import Lean

/-!
RUN96 dependency lane, 28 November 2026. Source-level obstruction audit
EXECUTED; exact proof-term transport candidate PREPARED, NOT replayed.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five URT checkpoints,
SWARM, HANDOFF, AGENTS, continuity and research/CI entry sections.
RUN109 jobs independently read as success, retained baseline.
RUN111 terminal audit blob 1babe966adfe0fce3dc87decdc1efd9cb7db0999:
207835 nodes, 8749037 edges, no missing, only three standard axioms,
no sorryAx or unsafe/partial nodes. Six-root mask blob
12044c69a82711238561012ccc612b31fa112a0f confirms that
Data.heightLe_volume_ratio_sq and Data.volume_iota_eq_prod_liftVolume
are present in all six audited contexts (mask 63). RUN111 accepted,
human assembly false. Retain original RUN109 and RUN111 graphs.

DYNAMIC SEARCH / new finding:
A. Independent direct nonzero C route is now integrated in RUN111.
Merge same-context state, do not repeat it.
B. Try to remove generic cost bookkeeping via RUN94/95. Reinspect
actual suppliers before crediting any graph saving:
  dep95_heightLe_volume_ratio_sq
    -> dep94_split_volume_factor
    -> exists_isTriangle
    -> CostsSquares.mul, CostsSquares.one,
       CostsSquares.of_norm_sq_eq_mul_card_zpow.
In New/Exchange/TriangleArrows.lean (blob
cbbd1f5b49f575b5097be80369e485ba5dd42d1e), exists_isTriangle constructs
the triangle with ".one, .mul" and its final proof explicitly uses
CostsSquares.mul and three .of_norm_sq_eq_mul_card_zpow alternatives.
In CostOfSquares.lean (3842be43cd82966d3398d9929f72dd7667a62f4d),
CostsSquares.one itself invokes .of_norm_sq_eq_mul_card_zpow.
Thus removing the direct absolute normalization calls from RowVolume
does NOT eliminate their transitive mathematical need in the proposed
source path. Backtrack from counting those wrappers as global cuts.
This is a source-matched path, not a newly extracted kernel graph.
C. Recompute frontier: the actual value of RUN95 is the shorter local
relative-height argument; testing its exact caller replacement now
has lower resistance than re-proving the entire triangle. Select the
joined RUN111 C caller and transport its existing proof bodies, with
identical full theorem types and same fit family, all old signed
row-height suppliers preserved. No new arithmetic or rank assumptions.
D. Retire old quantitative factorization only if entire new endpoint
closure proves absence; do not require absence of the two generic
cost helpers, whose alternative path is identified above.
No claim of general O(N) proof discovery; no graph mutation done.

EXECUTED source-anchor audit in connector JS on pinned source bodies,
not comments. Reproduce using these source blobs:
  split b7948c1a904e7d8043122323fb4cf2fa0877bbc9
  relative 13ac1bc246fa825189f986c96c11824616be0974
  triangle cbbd1f5b49f575b5097be80369e485ba5dd42d1e
  cost 3842be43cd82966d3398d9929f72dd7667a62f4d
  accepted transport 74625df3fb2d0f2687189c1d85448a24cdd57969
  masks 12044c69a82711238561012ccc612b31fa112a0f.
Slice split from "lemma Data.dep94_split_volume_factor" to next docstring,
relative from "lemma Data.dep95_heightLe_volume_ratio_sq" to "open Lean in",
triangle from "theorem exists_isTriangle", cost from "lemma CostsSquares.one"
to next docstring. Actual checks (all true):
split includes "(exists_isTriangle ..).choose_spec.inner_weightedChain_eq";
relative includes "D.dep94_split_volume_factor";
triangle includes "apply_rules (transparency := .instances) [CostsSquares.mul";
triangle count of "exact .of_norm_sq_eq_mul_card_zpow" is 3;
triangle includes ", .one, .mul, fun i n h";
cost includes ".of_norm_sq_eq_mul_card_zpow";
accepted join includes "deps.contains ``Data.heightLe_volume_ratio_sq";
published mask equals 63 for Data.heightLe_volume_ratio_sq.
Negative controls: redact exists_isTriangle from split, redact all three
zero-cost alternatives from triangle, redact zero-cost call from one.
All three corresponding checks rejected. Eight checks and three
negative controls; not a Lean compilation, not a proof of RH.
No native rh_scan/prune/reduce/auto/frontier execution this session.

Source for proof-term transport: accepted RUN111 module
compute/rh-compact-urt-finite-nonzero-join-20261128/outputs/run92/
URTFiniteNonzeroTerminal/URTFiniteNonzeroTerminal.lean,
blob 74625df3fb2d0f2687189c1d85448a24cdd57969.
Reuse its exact proof-only const substitution pattern. Do NOT edit or
overwrite that accepted module.

RESUME HERE: in shared authenticated RUN111 workspace, replay RUN94
as Dep94DirectRelativeChainHeight, then RUN95 as
Dep95RelativeHeightLocalUnit; if and only if both pass, run this file
and full constructor-inclusive terminal audit against RUN111.
Require actual graph witnesses for both retained cost helpers (if absent,
investigate discrepancy against source); report the factorization
presence/absence as measured, not assumed. No cold build, no workflow
change, no retirement before acceptance. HANDOFF integration/kernel/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`Data.urt_finite_nonzero_C, `Data.dep96_relative_C,
      `Data.heightLe_volume_ratio_sq, `Data.dep95_heightLe_volume_ratio_sq),
    (`urt_finite_nonzero_star, `dep96_relative_star,
      `Data.urt_finite_nonzero_C, `Data.dep96_relative_C),
    (`urt_finite_nonzero_primeError, `dep96_relative_primeError,
      `urt_finite_nonzero_star, `dep96_relative_star),
    (`urt_finite_nonzero_right_half, `dep96_relative_right_half,
      `urt_finite_nonzero_primeError, `dep96_relative_primeError),
    (`urt_finite_nonzero_zeta_line, `dep96_relative_zeta_line,
      `urt_finite_nonzero_right_half, `dep96_relative_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old | throwError "DEP96 expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "DEP96 expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "DEP96 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
        got.contains b && !got.contains a do
      throwError "DEP96 unexpected dependency or type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "DEP96 unexpected axiom {fresh}"
    logInfo m!"DEP96_EDGE|{fresh}"
  let .thmInfo c ← getConstInfo `Data.dep96_relative_C |
    throwError "DEP96 missing C"
  let deps := c.value.getUsedConstants
  unless deps.contains ``Data.urt_chain_volume_ne_zero &&
    deps.contains ``Data.dep95_heightLe_volume_ratio_sq &&
    deps.contains ``Data.heightLe_volume_rows &&
    deps.contains ``exists_isFitFamily_finite_fused_run92 &&
    !deps.contains ``Data.heightLe_volume_ratio_sq &&
    !deps.contains ``Data.volume_iota_eq_prod_liftVolume do
    throwError "DEP96 wrong C suppliers"
  logInfo "DEP96_LOCAL_TRANSPORT_OK"

#print axioms Data.dep96_relative_C
#print axioms dep96_relative_star
#print axioms dep96_relative_primeError
#print axioms dep96_relative_right_half
#print axioms dep96_relative_zeta_line
