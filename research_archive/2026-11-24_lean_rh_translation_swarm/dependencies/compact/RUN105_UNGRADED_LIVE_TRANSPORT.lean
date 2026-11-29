import Dep103UngradedTriangle
import Dep96RelativeTerminalTransport
import Lean

/-!
RUN105 dependency lane, 29 November 2026. LOCAL NATIVE REPLAY ACCEPTED;
new caller propagation certificate PREPARED, NOT compiled.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Claude and collaborators.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine
7cf933971cff3eb7d48a6923e7741ccce16db415; ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a. Five lightning checkpoints,
SWARM/HANDOFF/AGENTS and continuity entry read. Peer kernel RUN95
cf70350e57cb11cf8e45ccd63e0a270dd94675a4 and editor RUN128
405d3368b1fe7be586615a0213f93f5d65351f34 have different edits.
Baseline run 46167991747 pick/run/record independently reconfirmed.
Accepted relative terminal audit 3577124bf019596e1e688a6f786b4ef5370ff5d7
207837 nodes, 8749267 edges, zero missing, only three standard axioms.
Do not overwrite it or the other peer roots.

ACTUAL RUN104 native replay: 46225667155, 2026-11-29T04:45:25Z,
exit 0, 393.56 s; all three workflow jobs success. State path
compute/rh-compact-ungraded-triangle-callers-20261129/outputs/run92/.
Dep103UngradedTriangle.log blob 3f4ffcbb04c253e86275f77208718f5caef8bb56:
DEP103_LOCAL_GUARDS_OK and four standard-three-axiom reports.
Union blob 5e6cc2094a16a0cd647fd7431b6832cbe9a85d5a:
139529 nodes, 4948998 edges, zero missing.
Comparison blob 14667b808c5c8264c2b865bd77ee1a66a4b3d05d: 12/12 guards.
Root audit blobs in order:
fa6199836e9d2d11c917aeb88d1bbe027dbe6b95
f848f4c0cb0464d39281652b0951abb09c755cde
732ff7df1d3564945282ab2e81957d346fbf074b
89b97787b42274b67e3233a9bd02fa206e8e3387.
Counts/edges:
  old injectivity 139472 / 4942860; new 138480 / 4879576.
  old row reachability 139375 / 4936111; new 137075 / 4808497.
Paired exact set deltas: 1014 old-only, 22 new-only, 138458 shared;
2327 old-only, 27 new-only, 137048 shared. Net -992 and -2300
respectively; NOT additive terminal savings. All four roots zero
missing/bodyMissing/collectorUnresolved, standard axioms, no sorry/unsafe.
Five old graded names (Data.exists_isTriangle,
Data.exists_isTameFor_costsSquares_one, Data.CostsSquares.mul, .one,
.of_norm_sq_eq_mul_card_zpow) mask 5, absent from BOTH new closures.
New tame and triangle mask 10; generic descent and injection mask 15.
Thus the local graded proof machinery is actually unnecessary for these
two exact theorems. The graded quantitative determinant and row-cost
routes remain live at the previously accepted terminal.

Executed independent JS summary reconciliation: reconstruct each count
by summing histogram multiplicity when its bit is set, reconstruct the
three shared/old-only/new-only counts per pair by bit tests, compare
all four independent root audit files and per_root counts, sum union
and repeated counts, check all 12 guards, exact five old masks, two new
masks, two common masks, both forbidden RH names absent, and four log
axiom lines. Negative controls individually changed histogram 15,
CostSquares.mul mask (5 to 7), new root nonstandard axiom list,
new row root bodyMissing, and first pair old-only count; all 5 rejected.
This was receipt reconciliation, NOT a fresh raw graph traversal or
new native compilation in this session.

Dynamic URT choices:
A. Retire only these two *local* graded routes: their new kernel
statements and transitive audits passed. Do not infer a global deletion.
B. RUN102 actual value-edge paths identified the hidden generated simp
helper between direct chain nonzero and injectivity. Reuse the checked
replacement rather than rerunning all simp or redoing chain induction.
C. Recompute after the first path: changing chain nonzero alone leaves
the independent row-reachability path via exists_isTidy_integral_eq_gridPeriod.
Transport that caller through crude_rows and the original signed height.
D. Merge both updates at the SAME C proof body, not independent choices
of the fit family. Preserve the second signed relative height, finite-fit
supplier and original quantitative cost bounds. Reuse the existing
native proof-only constant substitution pattern (RUN96). The exact
paths are from actual RUN102 artifact 15288636640, not guessed imports.
E. A peer paired-first-height improvement uses a different first-height
wrapper. Do not replace that peer terminal by this control. After
local replay, reuse new crude_rows at the exact peer consumer if live,
and join through the already checked nonzero supplier. Kernel RUN95
A1/A2 edits and acceleration B4 remain independent.

Every step below requires proof-only edge, identical complete type and
universe list for each replacement, checked theorem body, exact expected
direct dependency set and no new axioms. If the generated helper is
not a theorem or a direct edge differs, STOP that route and inspect the
actual diagnostic; no unconditional deletion. All earlier evidence
preserved. No rh_scan/prune/reduce/auto/frontier execution this session.
No O(N) arbitrary proof discovery claim. Human A1-C3 remain OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × List (Name × Name)) := [
    (`Data.iotaAtLevel_injective._simp_1, `Data.dep105_injectivity_simp,
      [(`Data.iotaAtLevel_injective, `Data.dep103_iotaAtLevel_injective)]),
    (`Data.urt_chain_volume_ne_zero, `Data.dep105_chain_volume_ne_zero,
      [(`Data.iotaAtLevel_injective._simp_1, `Data.dep105_injectivity_simp)]),
    (`Data.exists_isTidy_integral_eq_gridPeriod, `Data.dep105_tidy_gridPeriod,
      [(`Data.gridLevelForms_eq_map_iotaPlus, `Data.dep103_gridLevelForms_eq_map_iotaPlus)]),
    (`Data.crude_rows, `Data.dep105_crude_rows,
      [(`Data.exists_isTidy_integral_eq_gridPeriod, `Data.dep105_tidy_gridPeriod)]),
    (`Data.heightLe_volume_rows, `Data.dep105_heightLe_volume_rows,
      [(`Data.crude_rows, `Data.dep105_crude_rows)]),
    (`Data.dep96_relative_C, `Data.dep105_relative_C,
      [(`Data.urt_chain_volume_ne_zero, `Data.dep105_chain_volume_ne_zero),
       (`Data.heightLe_volume_rows, `Data.dep105_heightLe_volume_rows)]),
    (`dep96_relative_star, `dep105_relative_star,
      [(`Data.dep96_relative_C, `Data.dep105_relative_C)]),
    (`dep96_relative_primeError, `dep105_relative_primeError,
      [(`dep96_relative_star, `dep105_relative_star)]),
    (`dep96_relative_right_half, `dep105_relative_right_half,
      [(`dep96_relative_primeError, `dep105_relative_primeError)]),
    (`dep96_relative_zeta_line, `dep105_relative_zeta_line,
      [(`dep96_relative_right_half, `dep105_relative_right_half)])]
  for (old, fresh, replacements) in stages do
    let .thmInfo orig ← getConstInfo old | throwError "DEP105 expected theorem {old}"
    let before := orig.value.getUsedConstants
    let mut revised := orig.value
    let mut expected := before
    for (a,b) in replacements do
      let ai ← getConstInfo a
      let bi ← getConstInfo b
      let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
      unless same && ai.levelParams == bi.levelParams && before.contains a &&
          !before.contains b && !orig.type.getUsedConstants.contains a do
        throwError "DEP105 expected proof-only edge {old} {a}"
      revised := revised.replace fun e =>
        match e with
        | .const n us => if n == a then some (.const b us) else none
        | _ => none
      expected := expected.map fun n => if n == a then b else n
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "DEP105 missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) do
      throwError "DEP105 unexpected dependency/type delta {fresh}"
    for (a,b) in replacements do
      unless got.contains b && !got.contains a do
        throwError "DEP105 edge not replaced {fresh} {a}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "DEP105 unexpected axiom {fresh}"
    logInfo m!"DEP105_EDGE|{fresh}"
  let .thmInfo c ← getConstInfo `Data.dep105_relative_C |
    throwError "DEP105 missing C"
  let ds := c.value.getUsedConstants
  unless ds.contains ``Data.dep95_heightLe_volume_ratio_sq &&
    ds.contains ``exists_isFitFamily_finite_fused_run92 &&
    ds.contains `Data.dep105_chain_volume_ne_zero &&
    ds.contains `Data.dep105_heightLe_volume_rows &&
    !ds.contains ``Data.urt_chain_volume_ne_zero &&
    !ds.contains ``Data.heightLe_volume_rows do
    throwError "DEP105 wrong same-context C suppliers"
  logInfo "DEP105_LIVE_TRANSPORT_GUARDS_OK"

#print axioms Data.dep105_chain_volume_ne_zero
#print axioms Data.dep105_crude_rows
#print axioms Data.dep105_heightLe_volume_rows
#print axioms Data.dep105_relative_C
#print axioms dep105_relative_zeta_line

/- RESUME HERE: add Dep103UngradedTriangle then this file as
   Dep105UngradedLiveTransport to the authenticated accepted RUN101
   relative terminal runner. Compile, require ten DEP105_EDGE lines and
   DEP105_LIVE_TRANSPORT_GUARDS_OK with all standard axiom probes.
   In one constructor-inclusive union audit compare old/new direct
   nonzero, crude_rows and relative terminal (six roots). Check new
   geometry masks at actual terminal, observe old geometry masks
   (not assume globally absent), and preserve both CostsSquares
   suppliers and relative signed heights. On diagnostic failure repair
   the first actual edge only; do not drop any previous comparison root.
   HANDOFF integration/kernel/editor/audit: common geometry now has two
   locally accepted exact interfaces; join only after checked propagation.
-/
