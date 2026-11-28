import RHRun101Fixed
import RHRun92Callers
import New.Filling.Moments
import Lean

/-!
# RUN102 — exact-coefficient multi-place / finite sieve / moment transport
28 November 2026. PREPARED, source-matched, NOT native compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7 /
1c4608f2190154fd4bc4b38fc77db10ec5e60e64 /
579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, continuity, SWARM, HANDOFF, EXPANSION, recent peer commits
6cb0935a (averaged normalized bottom), bd496d07 (packet calibration),
and previous RUN101 read. This is the distinct exact-coefficient path,
not the averaged bottom construction; do not duplicate their work.

RUN101 status.json, outputs/run101_budget_receipt.json and
outputs/fixedlines/run101_fixedlines_receipt.json each returned 404 on
cathedral-research-state at this run. No inference of success or failure.
Retain earlier accepted RUN95 caller audit and its original/reduced graphs.

Actual root-reachable caller chain, sources under grh-compact/src:
FixedLines.lean a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9: one-prime -> exists_intermediateGroup_lines;
FiniteSystem.lean 1c169e04852f767f1d1a0140448d902c16dd04e7: product -> exists_finite_sieveSystem;
Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444: finite sieve -> energy_fixingSet_le;
Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727: pow_chain supplies C<=n^6, 3n^6+12<=n^7<=k.

Mathematical reason the original types can be kept: let c=b^(6k),
and each local nonnegative ENNReal bound be F_i(Z_i) M_i(K_i)c_i
<= F_i(K_i) M_i(Z_i), c_i=c for each some-index, c_i=1 for none.
Multiply by monotonicity of finite products; the SAME Haar factor
t^3 and t from the native H Z identity appear on both sides.
No division by any possibly zero or infinite group quantity is needed.
The product over Option Sg of c_i is exactly c^#Sg.
Thus the old global fixing-mask bound is identical; the native
constructors, partition, surjectivity, phase factorization, common
Haar normalization, containment and all native assumptions survive.
Only the one-prime proof has changed. The normalized finite-sieve
coefficient (1+b^-6)/c^#Sg and the moment coefficient are unchanged.

Crucial dependency junction: original FiniteSystem independently invokes
IsStdLevel.enorm_floorForm_le for frequency, lintegral_formMajorant_ne_top
for head integrability, and floorZeroForm_le_main_term at depth ZERO
for the full-group bottom calibration. Replacing only FixedLines leaves
all these original dependencies. Replace the FOUR direct suppliers
simultaneously from the original theorem rather than serially cloning
RUN94. Retain generic Level.enorm_floorForm_le, all compactness and
frequency/positive semidefinite/continuity and mass-ratio premises.
The final moment retains the actual S.besselSys and separate real
band witness; central re_trace_besselS_le also invokes the depth-zero
bound independently and is covered separately by RUN94, not claimed
removed here. The reduced one-prime theorem must have the exact original
type; otherwise this transport rejects it. The restricted shell estimate
is still conditional on successful RUN101 native replay; no new
mathematical assumption is introduced at these three caller interfaces.

Actual checks: 16/16 JS assertions passed before commit:
fixed_blob, finite_blob, moments_blob, setup_blob, prior_blob, product_one_prime, product_Haar, product_bound, sieve_product, sieve_freq, sieve_finite, sieve_bottom, generic_norm_retained, moment_sieve, rank_chain, transport_reused.
This is exact source and existing helper matching only, not proof-term
inspection or kernel verification. No new native rh_scan/prune/reduce/
auto/frontier or axiom/graph result. Existing native transport helper
source reused from RUN94 blob 36a24847dffcbd3fc5bec568582342171efb2e5e; not a new engine.
Preserve old proofs and graphs; no global old-path deletion claimed.

RESUME HERE: inspect RUN101 exact FixedLines receipt and if accepted,
compile this module in the same authenticated workspace, using RHRun101Fixed
and RHRun92Callers objects; require three RUN102_SYSTEM markers and
six standard-axiom reports, then audit the six original/replacement
roots with the constructor-inclusive exporter: new product must reach
one-prime restricted_depth and not the old one-prime; new sieve must
reach new product and all three directChart suppliers, retain generic
Level.enorm_floorForm_le, and not reach the old product; new moment must
reach the new sieve and not the old sieve. Check other old dependencies
rather than presuming transitive deletion. On rejection, repair the first
actual diagnostic before selecting the path. Do not register duplicate
cold builds or alter protected workflows. HANDOFF integration / audit.
RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

private def run102Transport (pairs : Array (Lean.Name × Lean.Name))
    (oldName newName : Lean.Name) : Lean.Elab.Command.CommandElabM Unit := do
  let old ← Lean.getConstInfo oldName
  let some body := old.value? (allowOpaque := true) |
    Lean.throwError "RUN102 original caller value unavailable"
  let before := body.getUsedConstants
  for (a, b) in pairs do
    let ca ← Lean.getConstInfo a
    let cb ← Lean.getConstInfo b
    unless ca.levelParams == cb.levelParams do
      Lean.throwError m!"RUN102 universe mismatch {a} {b}"
    let same ← Lean.Elab.Command.liftTermElabM do
      Lean.Meta.isDefEq ca.type cb.type
    unless same do Lean.throwError m!"RUN102 type mismatch {a} {b}"
    unless before.contains a do
      Lean.throwError m!"RUN102 {oldName}: {a} not direct; inspect actual auxiliaries"
  let target (n : Lean.Name) : Lean.Name :=
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let value := body.replace fun e ↦
    match e with
    | .const n ls =>
      if target n == n then none else some (.const (target n) ls)
    | _ => none
  let after := value.getUsedConstants
  for (a, b) in pairs do
    unless after.contains b do Lean.throwError m!"RUN102 missing {b}"
    if after.contains a then Lean.throwError m!"RUN102 old direct edge {a}"
  if after.contains oldName || after.contains newName then
    Lean.throwError "RUN102 caller shortcut or cycle"
  for n in before do
    unless after.contains (target n) do
      Lean.throwError m!"RUN102 original direct dependency lost: {n}"
  for n in after do
    unless before.any (fun m => target m == n) do
      Lean.throwError m!"RUN102 unexpected dependency: {n}"
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := newName
    levelParams := old.levelParams
    type := old.type
    value := value
  })
  Lean.logInfo m!"RUN102_SYSTEM: {newName} exact original type; simultaneous supplier substitution only"


set_option maxHeartbeats 4000000 in
run_cmd run102Transport #[
  (``Filling.IsFillingLevel.exists_intermediateGroup_one_prime, ``Filling.IsFillingLevel.exists_intermediateGroup_one_prime_restricted_depth)]
  ``Filling.IsFillingLevel.exists_intermediateGroup_lines
  `Filling.IsFillingLevel.exists_intermediateGroup_lines_restricted_depth

set_option maxHeartbeats 4000000 in
run_cmd run102Transport #[
  (``Filling.IsFillingLevel.exists_intermediateGroup_lines, ``Filling.IsFillingLevel.exists_intermediateGroup_lines_restricted_depth),
  (``IntegralPlace.IsStdLevel.enorm_floorForm_le, ``IntegralPlace.IsStdLevel.enorm_floorForm_le_via_directChart),
  (``IntegralPlace.IsStdLevel.lintegral_formMajorant_ne_top, ``IntegralPlace.IsStdLevel.lintegral_formMajorant_ne_top_via_directChart),
  (``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term, ``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term_via_directChart)]
  ``Filling.IsFillingLevel.exists_finite_sieveSystem
  `Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth

set_option maxHeartbeats 4000000 in
run_cmd run102Transport #[
  (``Filling.IsFillingLevel.exists_finite_sieveSystem, ``Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth)]
  ``Filling.energy_fixingSet_le
  `Filling.energy_fixingSet_le_restricted_depth

#print axioms Filling.IsFillingLevel.exists_intermediateGroup_lines
#print axioms Filling.IsFillingLevel.exists_intermediateGroup_lines_restricted_depth
#print axioms Filling.IsFillingLevel.exists_finite_sieveSystem
#print axioms Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth
#print axioms Filling.energy_fixingSet_le
#print axioms Filling.energy_fixingSet_le_restricted_depth
