import RHRun102System
import active_b2_fused
import Lean

/-!
# RUN105 — direct six-caller join of accepted B2 and restricted-depth B3
28 November 2026. PREPARED, source-matched, NOT native compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Latest mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION read; latest peer commits include
4715489f (independent arithmetic cutoffs, separate weighted sieve),
8a84d247 (endpoint), 20db3350 (signed primitive Laplace).
No duplicate weighted sieve or analytic endpoint work.

Actual state read this run: RUN94 receipt blob
405ea599a2d965728d45276ea8380aecaface2cd (state branch) reports source build
exit 124, 2700.05 s, new_Lean_execution=false, all_requested_checks_ok=false.
The RUN104 exact multiplace status and six-root receipt both returned 404.
No inference of its failure or success. RUN104's earlier accepted FixedLines
and rank-budget receipts remain intact. Do NOT register another cold build.

The old RUN96 route imports RHRun94System (whose source build timed out)
and B2BothEnergyPaths (an eight-caller module importing downstream
FillingTheorem and ShortAndEnough). It also uses the OLD-depth finite sieve.
The actual Moments source, blob ec2cb964ede0d5eeae41a077dc6dbfface9c0444,
requires neither whole intermediate module to reach Fits. The separate
trace uses only the already accepted depth-zero floor supplier; the two
energy branches use the same accepted fused link-energy theorem.
Construct all six changed theorem values directly from their original
Moments declarations, not from the intermediate RUN96 or B2-only
transports. Import only authenticated RHRun102System (pending receipt)
and active_b2_fused (accepted source blob 46f4fe6655495d3d6a49ff2199f827fef30e7020,
object SHA256 e521f160ce09aa26f22976e1aed07f7c8d0648c2ddd3391500746029e899166f).
The former already imports Moments and RHRun92Callers; no FillingData,
BandLimits or ShortAndEnough target needs to be built solely for this
junction (transitive imports of Moments remain unchanged).

Exact mathematical premises: same admissible S, same Haar, same mainEnergy,
same fixed masks A and D, same positive type vector and Gram identities,
same central idempotents, unitary representation, c>0 and rank bound.
Fixing-set energy <= (1-b^-4)(1+9/b^4)mainEnergy*b^(-6k|A|).
Complement energy <= b^-12*besselEnergy. Keep both central trace estimates
and both occurrences of the complement-norm supplier in Fits. The native
rank loss 19/(2b^4) is unchanged. No new premise, no new mathematical
inequality, no independent completion of the primitive suppliers.
The new local shell uses t=floor(2k/3)+1 through the exact restricted sieve.
The real band-limits witness remains the SAME field of S, and the real
Bessel data producer A2/B3 join (RUN97/98) remains separately required.
No claim of transitive deletion until the actual graph is checked.

Reused RUN96 strict proof-body transport helper (blob
acfcc5706081c0f598b55fb9e7cfaae90fd8e2c8) with only identifier/marker renaming. Actual connector JS
checks: 32/32 source pin, caller anchor, helper and model checks;
9 omitted-substitution negative controls each restore an old
path in the EXPLICIT SOURCE SUBGRAPH only. Not an elaborated graph,
not a Lean test. No native rh_scan/prune/reduce/auto/frontier execution.
Preserve old/new graphs, axioms and all remaining A/B/C obligations.

RESUME HERE: after accepting RUN104's actual six-root receipt, use its
authenticated RHRun102System object and the accepted active_b2_fused
object in ONE retained compact environment to compile this file as
RHRun105RestrictedJoin. Require six RUN105_JOIN markers and twelve
standard axiom reports, then twelve original/new root graphs with
zero missing, exact direct value changes, unchanged statement edges,
restricted sieve, accepted fused B2 and depth-zero trace reachability.
Audit indirect old paths (including real Bessel fields) rather than
assuming absence. No RH or Main import, no repeat of RUN94's cold build.
Only after that acceptance supply the new Fits to the existing RUN98
same-data spread transport. HANDOFF integration / audit / theta.
RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true
open Lean

private def run105Join (old fresh : Name) (pairs : Array (Name × Name))
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN105 expected theorem"
  let before := orig.value.getUsedConstants
  let typeEdges := orig.type.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless ai.levelParams == bi.levelParams && same do
      throwError "RUN105 supplier type/universe mismatch: {a} -> {b}"
    unless before.contains a && !before.contains b && !typeEdges.contains a do
      throwError "RUN105 missing distinct proof-only edge: {old} -> {a}"
  unless retained.all (fun n => before.contains n) do
    throwError "RUN105 missing retained direct supplier: {old}"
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
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN105 missing theorem"
  unless checked.type == orig.type && checked.levelParams == orig.levelParams do
    throwError "RUN105 changed statement"
  let expected := before.map target
  let actual := checked.value.getUsedConstants
  unless expected.all (fun n => actual.contains n) && actual.all (fun n => expected.contains n) do
    throwError "RUN105 direct graph delta mismatch"
  unless !actual.contains old && retained.all (fun n => actual.contains n) &&
      pairs.all (fun p => !actual.contains p.1 && actual.contains p.2) do
    throwError "RUN105 stale or missing supplier"
  let axs ← collectAxioms fresh
  unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
    throwError "RUN105 nonstandard axiom"
  logInfo m!"RUN105_JOIN|{fresh}"

run_cmd do
  run105Join ``Filling.energy_fixingSet_le `Filling.energy_fixingSet_le_restricted_b2
    #[( ``Filling.energy_le_of_linkEnergy_le, ``Filling.b2_fused_energy_le_of_linkEnergy_le),
      ( ``Filling.IsFillingLevel.exists_finite_sieveSystem, ``Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth)] #[]
  run105Join ``Filling.energy_compl_besselS_le `Filling.energy_compl_besselS_le_restricted_b2
    #[( ``Filling.energy_le_of_linkEnergy_le, ``Filling.b2_fused_energy_le_of_linkEnergy_le)] #[]
  run105Join ``Filling.sum_norm_amplitudeSum_le `Filling.sum_norm_amplitudeSum_le_restricted_b2
    #[( ``Filling.energy_compl_besselS_le, ``Filling.energy_compl_besselS_le_restricted_b2)] #[]
  run105Join ``Filling.sum_le_of_positive_type `Filling.sum_le_of_positive_type_restricted_b2
    #[( ``Filling.energy_fixingSet_le, ``Filling.energy_fixingSet_le_restricted_b2)] #[]
  run105Join ``Filling.re_trace_besselS_le `Filling.re_trace_besselS_le_restricted_b2
    #[( ``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term, ``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term_via_directChart)] #[]
  run105Join ``Filling.Fits.exists_translate_finrank_comap_le `Filling.Fits.exists_translate_finrank_comap_le_restricted_b2
    #[( ``Filling.sum_norm_amplitudeSum_le, ``Filling.sum_norm_amplitudeSum_le_restricted_b2),
      ( ``Filling.sum_le_of_positive_type, ``Filling.sum_le_of_positive_type_restricted_b2),
      ( ``Filling.re_trace_besselS_le, ``Filling.re_trace_besselS_le_restricted_b2)] #[]

#print axioms Filling.energy_fixingSet_le
#print axioms Filling.energy_fixingSet_le_restricted_b2
#print axioms Filling.energy_compl_besselS_le
#print axioms Filling.energy_compl_besselS_le_restricted_b2
#print axioms Filling.sum_norm_amplitudeSum_le
#print axioms Filling.sum_norm_amplitudeSum_le_restricted_b2
#print axioms Filling.sum_le_of_positive_type
#print axioms Filling.sum_le_of_positive_type_restricted_b2
#print axioms Filling.re_trace_besselS_le
#print axioms Filling.re_trace_besselS_le_restricted_b2
#print axioms Filling.Fits.exists_translate_finrank_comap_le
#print axioms Filling.Fits.exists_translate_finrank_comap_le_restricted_b2
