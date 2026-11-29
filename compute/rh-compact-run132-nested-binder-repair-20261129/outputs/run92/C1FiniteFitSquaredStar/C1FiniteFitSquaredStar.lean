import C1FiniteBudgetMinimal
import C2SquaredStarMinimal
import Lean

/-!
RUN103 — 28 November 2026. SOURCE-MATCHED / PREPARED, NOT native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION, continuity and recent peer notes read.

Actual evidence: peer RUN91 module has native compiler exit 0 (24.33s)
in 46131256694, receipt blob 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831,
6 standard axiom reports, original-statement guards true, object SHA256
43b73705c4daa31ccad233793dcd94a0df73ba09ad8f36633f325ea7e6d9bc93.
Aggregate failure was PermissionError launching native_graph, NOT a C
theorem rejection. Six-root audit still pending, peer RUN102 already
registered its authenticated permission repair; do not duplicate.
C1 RUN102 state status.json and outputs/run93/{run93_receipt.json,compile.log}
returned 404. Path-specific state commit list empty. No new C1 acceptance
or failure inferred. Previous actual compile failure 46143730317 retained.
Shared compute run 46149809428 was in progress when inspected; no new
duplicate job submitted. The old candidate is not an accepted import.

New integration: attach the pending finite-budget fit to the independently
kernel-accepted squared C and star, not the separate peer RUN101 normalized
near-rank/single-exclusion join. This is the minimal finite route and does
not need either unaccepted single-exclusion or row-freeness modules.
Source blobs: character_boxes/RUN91_COMPACT_C2_SQUARED_STAR_MINIMAL.lean
1bd5f9339e7a588439173ccb8be396f208cfb120; RUN92 finite candidate
850241aa06d82ee40d67b304db42c052e22ad862; RUN102 finite namespace repair
c6393bbcd7aefae0e167ce041bc4255e87536566.
Original New/Endgame/LongForms blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05.
Original FitTwistsExist da769eba595af2f883eed9b82dbd322a521aea14.

Proof transport: for the SAME D and independent y, use one fit family
with the original two finite arithmetic budgets and the same denominator
and m-fold twist hypotheses. Replace only c2_exists_isFitFamily in the
accepted squared C proof body by exists_isFitFamily_finite_fused_run92.
All signed height, row volume, rank, scale and nonzero witnesses remain.
The exact cancellation r^2*r^-2=1 gives d(H-3L)<=V+2delta as before.
Replace only the C supplier in the original-interface squared star:
m*remainder<=logB^2*budget. No new premise, no new analytic/window bound.
No claim of global dependency deletion: old supplier may remain elsewhere
until full constructor-inclusive audit. This saves two independent proof
re-elaborations and preserves exact proof-term context and universe args.

Executed connector JS: all 3 input blobs matched, 2 reversible actual
source edge substitutions, 6/6 missing/duplicated/already-edited controls
rejected, all 15 retained source anchors present. Not kernel checks.
No native compiler, rh_scan/prune/reduce/auto/frontier or graph execution
in this session. All earlier graphs and failure evidence preserved.
Important: the C1 queue uses the same ZIP-extracted graph exporter as
C2; if C1 compilation succeeds but graph launch fails, apply the peer's
validated_executable + owner execute-bit and unchanged SHA256 check,
not a bypass of the audit. Do not rebuild the source.

RESUME HERE: inspect actual RUN102 C1 receipt and compiler log on
cathedral-research-state at compute/rh-compact-c1-finset-diagnostic-repair-20261128/
outputs/run93/. Repair first real diagnostic or, after compiler and
five-root acceptance, stage this module as C1FiniteFitSquaredStar in the
authenticated extended C2 workspace with accepted C1 and C2 objects.
Require 2 RUN103_FIT_STAR_EDGE markers, both original interfaces,
standard axiom probes and strict union graph comparing the original/
baseline/finite C and star and finite fit; check all retained arithmetic
and geometric paths and old/new root masks, preserve indirect paths.
Bounded native scan/prune on the actual callers when available.
No Main import or RH theorem shortcut. C1/C3/human assembly and RH OPEN.
HANDOFF integration/kernel/audit/character boxes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option pp.fullNames true
set_option maxHeartbeats 0

open Lean in
private def transportFiniteFit (old fresh a b : Name)
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN103 expected theorem {old}"
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  let before := orig.value.getUsedConstants
  unless same && ai.levelParams == bi.levelParams && before.contains a &&
      !before.contains b && !orig.type.getUsedConstants.contains a do
    throwError "RUN103 not an exact proof-only replacement {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN103 missing new proof"
  let got := checked.value.getUsedConstants
  let expected := before.map fun n => if n == a then b else n
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      got.contains b && !got.contains a && !got.contains old &&
      retained.all (fun n => before.contains n && got.contains n) do
    throwError "RUN103 changed proof context or direct supplier set {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  let allowed := #[``propext,``Classical.choice,``Quot.sound]
  unless oa.all (fun n => allowed.contains n) &&
      na.all (fun n => allowed.contains n && oa.contains n) do
    throwError "RUN103 nonstandard or added axiom {fresh}"
  logInfo m!"RUN103_FIT_STAR_EDGE|{fresh}"

open Lean in
run_cmd do
  let .thmInfo fit ← getConstInfo ``exists_isFitFamily_finite_fused_run92 |
    throwError "RUN103 missing finite fit"
  let fd := fit.value.getUsedConstants
  unless fd.contains ``fit_budget_finite_run92 &&
      fd.contains ``c2_exists_mFoldTwist_selmerLengthLe &&
      fd.contains ``denominatorLe_rowBudget &&
      !fd.contains ``exists_mFoldTwist_selmerLengthLe &&
      !fd.contains ``c2_exists_isFitFamily do
    throwError "RUN103 wrong finite fit supplier"
  transportFiniteFit ``Data.run90_squared_witness_integral_forms_long
    `Data.run103_finite_integral_forms_long
    ``c2_exists_isFitFamily ``exists_isFitFamily_finite_fused_run92
    #[``HeightLe.pow,``HeightLe.mul,``HeightLe.mono,
      ``Data.heightLe_volume_rows,``Data.heightLe_volume_ratio_sq,
      ``Data.volume_iota_eq_prod_liftVolume,``c2_heightLe_nonneg_arch]
  transportFiniteFit ``run91_squared_star_inequality
    `run103_finite_squared_star
    ``Data.run90_squared_witness_integral_forms_long
    `Data.run103_finite_integral_forms_long
    #[``Data.exists_family_covolumeSq_le,``Data.finrank_rows_ne_zero,
      ``Data.abs_mainHeight_add_remainder_le,``Data.le_of_hasLogBound]
  for (a,b) in #[(``Data.integral_forms_long,`Data.run103_finite_integral_forms_long),
      (``run91_original_star_control,`run103_finite_squared_star)] do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams do
      throwError "RUN103 original interface mismatch {a}"
  logInfo "RUN103_ORIGINAL_INTERFACES_OK"

#print axioms exists_isFitFamily_finite_fused_run92
#print axioms Data.integral_forms_long
#print axioms Data.run90_squared_witness_integral_forms_long
#print axioms Data.run103_finite_integral_forms_long
#print axioms run91_original_star_control
#print axioms run91_squared_star_inequality
#print axioms run103_finite_squared_star
