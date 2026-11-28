import C1SingleExclusionRun100
import C2ValueFamilyTransport
import Lean

/-!
RUN101 — 28 November 2026. PREPARED / SOURCE-MATCHED, not native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64, 579ecc1cafdb28eae7d1c97565700c571fa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION and latest peer heads including
01024e9e (theta C row height), d323a4d3 (Landau), b420075b (URT).
Lane directory checked: RUN100 latest; RUN90 connects the different RUN89
budget route and RUN92 independently reduces budget; do not duplicate them.

New result: connect the RUN100 single-exclusion supplier at the actual
common m-fold twist and fit-family consumers, using the already accepted
C2 determinant-family replacements as the baseline. No new construction
of the common witness or choice of a separate twist per row or power.
Source:
  New/Selmer/TwistForRows.lean 802242498ad4530e7f52cc4f14e0a03be2c59f4d
  New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14
  RUN100 1c99ab101443ee8b94077c4b45bcb41f0854aea9 (PREPARED)
  integration/C2_VALUE_FAMILY_TRANSPORT.lean 7e912b212aa0a365106cca2e7a0c30a17eb65ff6
  (native acceptance receipt 413058eacfda8683f5fb28c68148fd45d1bf1770,
   run 46055305146, actual value-family phase exit 0, 12-root graph exit 0,
   82 advertised guards; scope only these existing C2 declarations).

For each fixed D, ell, embedding, finite row family, M, retain the
chosen off-ell place, balanced lattices over the SAME O, all original
finite valuation budgets, gamma and y witnesses, and one Q, psi from
the twist theorem. For every 1<=d<=D.m, RUN100's conclusion is exactly
the original simultaneously quantified inequality, including IsAuxTwist
and the eventual O' length estimate. Thus no post-selection reasoning
in TwistForRows changes: all powers nontrivial at selected places, tame
character inversion, Selmer length transfer via full crystalline
relations, and the inverse ratio bound exp(9*crudeUnit*log ell) remain.
FitTwistsExist then selects the SAME m-fold witness, uses the original
two arithmetic budgets, denominator bound and all original lift/row
choices. This transport is independent of pending RUN92 arithmetic
and RUN94 crystalline coordinate helper, not a new proof of either.
Its new direct route is
  c2_exists_isFitFamily_run101
    -> c2_exists_mFoldTwist_selmerLengthLe_run101
      -> exists_anticyclotomic_twist_run100
and the previous C2 exists_isFamily remains a direct supplier.
No C1 root closure, no new prime-window estimate, no claimed global
dependency deletion. In particular the first line selector and the
tied pencil, sharp Fitting, balanced and crystalline foundations remain.

Actually executed connector JS: four unique reversible source substitutions
(two native source call/stage anchors plus two C2 transport anchors);
12/12 removed, duplicated or already-replaced anchor controls rejected.
Checked original TwistForRows anchors for exists_isFamily,
eventually_isBalanced, length_mono and crysCocycles.map; all present.
The first attempt at the textual reverse checker rejected its own
substring anchor, repaired by including a trailing delimiter; no
proof result from that failed test. These are SOURCE checks only.
Local command -v lean/lake/elan yielded no executable. No new native
rh_scan/prune/reduce/auto/frontier, kernel, graph or axiom execution.
The RUN99 state status.json and outputs/run93/run93_receipt.json
both returned 404 in this run. Actual compute queue 46137707614
pending and previous 46137100917 cancelled when inspected; do not
interpret either as a theorem failure or success. No duplicate job.
All original/reduced graphs and unresolved obligations preserved.

RESUME HERE: read compute/rh-compact-c1-finite-cache-path-repair-20261128/
outputs/run93/run93_receipt.json on cathedral-research-state and act on its
first actual diagnostic (or hand accepted RUN92 fit to the squared C).
Then use the same authenticated cache to stage RUN100 as
C1SingleExclusionRun100 and THIS module as C1SingleExclusionFitTransport.
Require normal kernel exit 0, all original-statement checks and
RUN101_FIT_EDGE markers, standard axioms only, and strict constructor-
inclusive original/new graphs for the twist, m-fold and fit declarations.
Do not rebuild the accepted C2 chain or import New.Main. The prepared
new fit may later replace c2_exists_isFitFamily in the squared C, or
the new m-fold supplier may replace c2_exists_mFoldTwist_selmerLengthLe
in the independently accepted finite RUN92 fit; neither is asserted now.
HANDOFF integration/kernel/audit. C1 and RH remain OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option pp.fullNames true

open Lean in
private def run101Transport (old fresh a b : Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN101 expected theorem"
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  unless same && ai.levelParams == bi.levelParams do
    throwError m!"RUN101 supplier complete type or universe mismatch: {a}"
  let before := orig.value.getUsedConstants
  unless before.contains a && !before.contains b && !orig.type.getUsedConstants.contains a do
    throwError m!"RUN101 not a distinct proof-only edge: {old} -> {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN101 missing checked declaration"
  let after := checked.value.getUsedConstants
  let expected := before.map fun n => if n == a then b else n
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => after.contains n) && after.all (fun n => expected.contains n) &&
      after.contains b && !after.contains a && !after.contains old do
    throwError "RUN101 complete type or direct dependency delta changed"
  let axs ← collectAxioms fresh
  unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
    throwError m!"RUN101 nonstandard axiom: {fresh}"
  logInfo m!"RUN101_FIT_EDGE|{fresh}"

open Lean in
run_cmd do
  run101Transport ``c2_exists_mFoldTwist_selmerLengthLe
    `c2_exists_mFoldTwist_selmerLengthLe_run101
    ``exists_anticyclotomic_twist ``exists_anticyclotomic_twist_run100
  run101Transport ``c2_exists_isFitFamily
    `c2_exists_isFitFamily_run101
    ``c2_exists_mFoldTwist_selmerLengthLe `c2_exists_mFoldTwist_selmerLengthLe_run101
  for (a,b) in #[
    (``exists_anticyclotomic_twist, ``exists_anticyclotomic_twist_run100),
    (``exists_mFoldTwist_selmerLengthLe, ``c2_exists_mFoldTwist_selmerLengthLe_run101),
    (``exists_isFitFamily, ``c2_exists_isFitFamily_run101)] do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams do
      throwError m!"RUN101 original interface changed: {a}"
    let axs ← collectAxioms b
    unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
      throwError m!"RUN101 nonstandard axiom: {b}"
  let .thmInfo mf ← getConstInfo ``c2_exists_mFoldTwist_selmerLengthLe_run101 |
    throwError "RUN101 missing m-fold proof"
  let .thmInfo fit ← getConstInfo ``c2_exists_isFitFamily_run101 |
    throwError "RUN101 missing fit proof"
  let md := mf.value.getUsedConstants
  let fd := fit.value.getUsedConstants
  unless md.contains ``c2_exists_isFamily &&
      !md.contains ``exists_isFamily &&
      !md.contains ``exists_mFoldTwist_selmerLengthLe &&
      !fd.contains ``exists_mFoldTwist_selmerLengthLe &&
      !fd.contains ``exists_isFitFamily do
    throwError "RUN101 stale original C2-family edge"
  logInfo "RUN101_FIT_ORIGINAL_INTERFACES_OK"

#print axioms exists_anticyclotomic_twist_run100
#print axioms c2_exists_mFoldTwist_selmerLengthLe_run101
#print axioms c2_exists_isFitFamily_run101
