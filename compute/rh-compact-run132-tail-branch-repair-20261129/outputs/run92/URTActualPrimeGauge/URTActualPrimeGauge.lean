import URTCanonicalHybrid
import URTLevelDirection
import Lean

/-!
RUN129 integration, 29 November 2026. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
New source-matched three-case adapter PREPARED, NOT compiled.
URTLevelDirection is the stage name to assign to audit/
2026-11-29_LEVEL_FOURIER_DIRECTION_AUDIT.lean (f93940ee043aaea47cd6cedb862e80c7fae7bfd3);
reuse its planned shared replay, not a second cold build.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e and five lightning checkpoints consulted.
Actual RUN128 pass: Actions 46221067371, NOT just outer run 46219057507.
State path compute/rh-compact-canonical-exponent-hybrid-20261129/status.json
blob bd2666f4c765dc61d3d5a0eae578a4546f97dd9d; actual compiler receipt
8dd25cb9df7d695a070ff91978d65089bc90c2db: all_requested_checks_ok=true,
joined_candidate_kernel_and_graph_checked=true, full_RH_replay=false,
human_assembly_verified=false. All 13 audit files were fetched and checked:
zero missing/bodyMissing/collectorUnresolved, three axioms in both collectors,
no nonstandard, sorry or unsafe/partial nodes. All 37 masks/guards true,
comparison blob e2ce0b2d03cf7ff63e46feacc8ac5bf5db7510d3.
Short-only root (5): 149911 nodes, 5534779 edges, caaf1f8a06b27a746293a72affc337fece99047b.
Prefix root (6): 152234 nodes, 5694429 edges, 29e00f8264f651076dd6d52c0f300407ffd0fc97.
Canonical hybrid root (12): 149280 nodes, 5487016 edges, a4c6ca6e3e63b8100815ccae5021bc67aca6b6f9.
Marked supplier Data.exists_indexDvd_Bmu_divisible and IndexDvd.sup both
mask 199 = bits 0,1,2,6,7, absent from short-only and canonical hybrid
but present in the prefix and rejoin. This is actual local root separation,
not a terminal deletion: the prefix index is a premise of hybrid.
Original short-form vs original-statement bridge: 152721 shared,
8 old-only, 9 new-only. No global compression claim. Preserve RUN109
46167991747 and later accepted terminal graphs; peer 04579a62 owns the
B4/A2/relative terminal replay, editor owns the paired C join.

Dynamic branch update: math 3ea9557c proposes Fourier preimage; audit
f93940ee correctly backtracks, since the actual gauge needs FORWARD F^j.
Independent pinned source checks:
  LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 lines 244-276, 292-307;
  ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a lines 125-132;
  TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 lines 110-116;
  SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473 lines 25,83-84;
  LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b IsSmallNonsplit;
  CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b integralColumns;
  LValueRatio.lean 6572e057107f38d8ca6a1e057b4b216b730a0bf4 MFoldTwist and instCoeTwsTwist.

New deduction: use the exact integralRamified predicate from the already
kernel-checked short-only supplier to obtain the native integralColumns
membership (comap of subtype) at each p. Keep the actual MFoldTwist
binder for IndexLe but explicitly pass its underlying Twist to LocalStatement
(the pinned coercion is MFoldTwist.toTwist; no new choice or stronger
twist). At small nonsplit primes use the native jet-scaled theorem, at
the level prime use the peer's corrected forward Fourier adapter, elsewhere
use ordinary gauge with both exclusions. S-first classification exactly
matches allowedLoss; no assumption of disjointness. Thus every selected
integral ramified column has the same J and c bound, not just columns
with an additional preimage. The scalar tail consumer can now be stated
for ALL finite selections from the same integralRamified set, with
canonical q, finite-set J budget and numerical exponent margin retained.
No new independent Fourier/collision theorem is asserted; the level
adapter and the code below await native replay. No marked prefix retirement.

Actual connector execution this run: fetched 13 audit JSONs and checked
all 13 for the fields above, all 37 guard booleans, and the marked mask
bits against root order (short-only bit 5, prefix bit 6, canonical bit 12).
Source bodies inspected as listed. No new local Lean/rh_scan/prune/reduce/
auto/frontier run, no O(N) general proof-discovery claim. This is a
human source-matched deduction plus a prepared executable Lean candidate.
RESUME HERE: stage URTLevelDirection with the accepted RUN118 scalar
module, then this module in the existing RUN128 shared runner; audit
the actual prime-gauge and tail roots before connecting nested family.
Keep all three prime cases, finite-set cap and common q premises.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Real Module Submodule Kernel Parameters LevelPlaces.LevelForm

noncomputable def Data.urt_prime_J {P} (D : Data P) (p : ℕ) : ℕ :=
  if p ∈ D.nonsplitPrimes then D.jetCeil p
  else if p = D.N then (D.ϱ + 2) * D.f * D.a else 0

noncomputable def Data.urt_prime_C {P} (D : Data P) (p : ℕ) : ℝ :=
  if p ∈ D.nonsplitPrimes then D.loss p - D.gain p
  else if p = D.N then 3 * D.m * D.f * D.b else 0

lemma Data.urt_actual_prime_gauge {P} (D : Data P)
    (p : ℕ) [hp : Fact p.Prime] [PadicPlace p]
    (ϑ : D.MFoldTwist) (hc : p.Coprime ϑ.levelNorm)
    (φ : D.ramifiedColumns) (hφ : φ ∈ D.integralRamified)
    (Ψ) (G : Data.IsGoodDatum ϑ Ψ) :
    GaugeLe 1 ((p : ℝ)^D.urt_prime_C p)
      (D.Bμ ϑ Ψ ((p : ℂ)^D.urt_prime_J p • φ)) := by
  classical
  have hv : φ.1 ∈ D.integralColumns := hφ p
  have G' : Data.IsGoodDatum ϑ.toTwist Ψ := G
  have hc' : p.Coprime ϑ.toTwist.levelNorm := hc
  by_cases hs : p ∈ D.nonsplitPrimes
  · have small : D.IsSmallNonsplit p := by
      simpa [Data.nonsplitPrimes, Nat.lt_ceil, hp.1, Data.IsSmallNonsplit] using hs
    simpa [Data.urt_prime_J, Data.urt_prime_C, hs] using
      (G'.gaugeLe_pow_jetCeil_smul hc' hv small)
  · by_cases hn : p = D.N
    · subst p
      simpa [Data.urt_prime_J, Data.urt_prime_C, hs] using
        D.audit_level_scaled_gauge G φ hφ
    · have h' : p < D.x₁ → chiK P.d p = 1 := by
        simpa [Data.nonsplitPrimes, Nat.lt_ceil, hp.1] using hs
      have hd : p ≠ P.d := by
        rintro rfl
        simpa [chiK] using h' D.lt_of_hasLogBound
      simpa [Data.urt_prime_J, Data.urt_prime_C, hs, hn] using
        (G'.gaugeLe_one hc' hv hn hd)

lemma Data.urt_integral_selected_tail {P} {D : Data P} {k : ℕ}
    (q : ℚ) (e : ℕ → ℤ)
    (s : Fin k → D.G) (φ : Fin k → D.ramifiedColumns) {z : Fin k → D.rows}
    (hφ : ∀ i, φ i ∈ D.integralRamified)
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    {B : ℝ} (budget : ∀ U : Finset ℕ, ∑ p ∈ U, (D.urt_prime_J p : ℝ)*log p ≤ B)
    (v : ∀ p [Fact p.Prime], ‖(q : ℂ_[p])‖ = ‖(p : ℂ_[p])‖ ^ e p)
    (margin : ∀ p [Fact p.Prime], D.urt_prime_C p ≤ (e p : ℝ)) :
    D.IndexLe z (k*B) := by
  apply Data.audit_scaled_first_tail_of_exponents q D.urt_prime_J e D.urt_prime_C
    s φ hz budget v margin
  intro p _ ι ϑ hc i Ψ G
  exact D.urt_actual_prime_gauge p ϑ hc (φ i) (hφ i) Ψ G

open Lean in
run_cmd do
  for n in #[``Data.urt_actual_prime_gauge,``Data.urt_integral_selected_tail] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "ACTUAL_PRIME_GAUGE missing proof {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "ACTUAL_PRIME_GAUGE old short_forms shortcut"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "ACTUAL_PRIME_GAUGE unexpected axiom {n}"
  let a := ((← getConstInfo ``Data.urt_actual_prime_gauge).value? (allowOpaque := true)).get!
  let b := ((← getConstInfo ``Data.urt_integral_selected_tail).value? (allowOpaque := true)).get!
  unless a.getUsedConstants.contains ``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul &&
    a.getUsedConstants.contains ``Data.audit_level_scaled_gauge &&
    a.getUsedConstants.contains ``Data.IsGoodDatum.gaugeLe_one &&
    b.getUsedConstants.contains ``Data.urt_actual_prime_gauge &&
    b.getUsedConstants.contains ``Data.audit_scaled_first_tail_of_exponents do
    throwError "ACTUAL_PRIME_GAUGE missing intended supplier"
  logInfo "ACTUAL_PRIME_GAUGE_GUARDS_OK"

#print axioms Data.urt_actual_prime_gauge
#print axioms Data.urt_integral_selected_tail
