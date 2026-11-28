import C1FiniteFitSquaredStar
import URTNativeEndpointFallback
import Lean

/-!
RUN111 character boxes — 28 November 2026. SOURCE-MATCHED / PREPARED.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and newest peer commits inspected.
RUN110 audit remains pending: RUN109 status and all three requested output
paths returned 404; this is not a proof failure or success. Do not duplicate
its queue. Local command -v lean/lake returned empty.

NEW actual caller junction: Galois RUN103 already prepares the finite fit
to squared C to star transport, but stops at the star. Connect that exact
star to the retained native endpoint and exact Mathlib RH statement,
without introducing the stronger unaccepted RUN100 bound, new analytic
premises, or a new independent construction of the fit family.
Source blobs:
  Galois RUN103 a5729ddf68e323d53a64910ff1f8fb5935eb886d
  C2 RUN91 1bd5f9339e7a588439173ccb8be396f208cfb120
  endpoint 1e2430169b5806ae30cc0758d1575b6e7ee1a730
  native New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65
  native Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997
  Statements.lean 1cd1bce93344065936b2b392b23306254e0785ef.
Original Main was read, not imported.

ACTUAL new evidence independently fetched: C1 native receipt
447dfb202116177af689b7197b0f396503d567ea and compile.log
edb84cfdcd6e73c3f059e7cd9158e0ea4ae0197e in run 46155395176,
compute/rh-compact-c1-finset-diagnostic-repair-20261128/outputs/run93/.
Compiler exit 0 (28.54s), all eight named reports standard axioms only,
13 authenticated modules; candidate 1fb1b9013462ff0a8124f81b16187d8dae5f3d2d.
Aggregate all_requested_checks_ok=false: native_graph permission denied.
Galois RUN105 already repairs that distinct graph; no duplicate job here.
C2 RUN91 native compiler accepted separately in 46131256694 with graph
permission failure. Neither these nor the source checks verify RUN103
or the endpoint join. Integration RUN111 common-projector trace route
is a distinct prepared fit supplier; do not silently combine both.

Mathematics: same admissible D and original independent family. Retain
finite simultaneous Selmer/denominator budget, same fit theta, exact
r^2*r^-2=1 cancellation, original A/B and C lower bound. The finite
star has the SAME type mR <= logB^2 budget. At D' with the polar-selected
logX1, the original remainder identity and fixed positive normalizers
give the same primeError <= x^(8 eps - 1/2). The modulus/twist avoidance,
Landau and reflection suppliers remain unchanged. Thus the only intended
direct proof-edge replacements are:
  urt_native_primeError: run91_squared_star_inequality -> run103_finite_squared_star
  urt_native_right_half: urt_native_primeError -> run111_finite_primeError
  urt_native_zeta_line: urt_native_right_half -> run111_finite_right_half.
The terminal uses the exact RiemannHypothesis type via definitional
conversion, not an already established RH theorem. No extra premise;
the deep geometric/arithmetic A/B/C foundations and human assembly remain.

Actual connector JS: exact endpoint, Galois, RUN91 and native Main blobs
read; three reversible single proof-source substitutions after stripping
line comments, nine missing/duplicate/already-replaced negative controls
rejected; six retained textual anchors checked. Initial attempt used
namespace IsPolar rather than its actual method call name; corrected
to exists_window_sub_mul_le. Static source checks only. No new native
Lean, axiom, graph, rh_scan/prune/reduce/auto/frontier execution.
This certificate uses exact elaborated proof terms rather than
re-elaborating the original analytic arguments. Direct and recursive
dependency claims stay separate. No schedule/queue changes.

RESUME HERE: after actual C1 and C2 graph receipts and RUN103/RUN109
acceptance, compile this file as C1FiniteFitTerminalJoin in the SAME
authenticated warm workspace. Require all three RUN111_FINITE_EDGE
markers and exact Mathlib target guard, standard axioms and full
constructor-inclusive graph at original and revised endpoint roots,
including run111_finite_mathlib_RH. Adapt RUN110 terminal guard roster
by replacing the three old endpoint roots and the baseline fit/star/C
names with the new direct chain; keep all original graphs and every
other arithmetic/analytic required supplier. Require finite log tail,
fit_budget_finite_run92, exists_isFitFamily_finite_fused_run92,
Data.run103_finite_integral_forms_long, run103_finite_squared_star,
original A/B, product formula, remainder, window, Landau, reflection.
Report rather than ban indirect old nonterminal paths; forbid original
Main/RH, New.grh, star_inequality and old terminal roots. Inspect
the first actual diagnostic; do not trigger another cold build.
HANDOFF integration/Galois/kernel/audit. Full RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Lean in
private def transportTerminalFinite (old fresh a b : Name)
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN111 expected theorem {old}"
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  let before := orig.value.getUsedConstants
  unless same && ai.levelParams == bi.levelParams && before.contains a &&
      !before.contains b && !orig.type.getUsedConstants.contains a do
    throwError "RUN111 not an exact proof-only supplier {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN111 missing new proof"
  let got := checked.value.getUsedConstants
  let expected := before.map fun n => if n == a then b else n
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      got.contains b && !got.contains a && !got.contains old &&
      retained.all (fun n => before.contains n && got.contains n) do
    throwError "RUN111 changed interface or direct supplier set {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  let allowed := #[``propext,``Classical.choice,``Quot.sound]
  unless oa.all (fun n => allowed.contains n) &&
      na.all (fun n => allowed.contains n && oa.contains n) do
    throwError "RUN111 added or nonstandard axiom {fresh}"
  logInfo m!"RUN111_FINITE_EDGE|{fresh}"

open Lean in
run_cmd do
  transportTerminalFinite ``urt_native_primeError
    `run111_finite_primeError
    ``run91_squared_star_inequality ``run103_finite_squared_star
    #[``exists_data,``IsPolar.exists_window_sub_mul_le,``Data.remainder_eq]
  transportTerminalFinite ``urt_native_right_half
    `run111_finite_right_half
    ``urt_native_primeError `run111_finite_primeError
    #[``entireL_ne_zero_of_primeError_le]
  transportTerminalFinite ``urt_native_zeta_line
    `run111_finite_zeta_line
    ``urt_native_right_half `run111_finite_right_half
    #[``urt_native_reflection]

theorem run111_finite_mathlib_RH : RiemannHypothesis := run111_finite_zeta_line

open Lean in
run_cmd do
  let .thmInfo target ← getConstInfo ``run111_finite_mathlib_RH |
    throwError "RUN111 missing exact Mathlib target"
  let ds := target.value.getUsedConstants
  unless ds.contains ``run111_finite_zeta_line do
    throwError "RUN111 wrong final supplier"
  for bad in [`riemannHypothesis,`New.grh,`New.zeta_zeros_on_line,`star_inequality,
      `urt_native_zeta_line] do
    if ds.contains bad then throwError "RUN111 forbidden direct terminal {bad}"
  unless (← collectAxioms ``run111_finite_mathlib_RH).all
      (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "RUN111 nonstandard terminal axiom"
  logInfo "RUN111_FINITE_MATHLIB_TARGET_OK"

#print axioms exists_isFitFamily_finite_fused_run92
#print axioms run103_finite_squared_star
#print axioms run111_finite_primeError
#print axioms run111_finite_right_half
#print axioms run111_finite_zeta_line
#print axioms run111_finite_mathlib_RH
