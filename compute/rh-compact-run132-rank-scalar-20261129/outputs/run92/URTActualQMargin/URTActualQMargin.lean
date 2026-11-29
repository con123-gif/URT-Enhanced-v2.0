import URTCanonicalHybrid
import Lean

/-!
# RUN125 MATH — source exponent discharges RUN129's actual-prime margin

29 November 2026. Compact source pin
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission/spine/obligations and all five mandatory lightning checkpoints were
read before this step.  The preserved native baseline is Actions run
46167991747.  RUN128 is now an actual compiler pass: Actions 46221067371,
status blob `bd2666f4c765dc61d3d5a0eae578a4546f97dd9d`, return code 0;
its terminal audit reports the standard three axioms only.  It does not say
that the independent human RH assembly is complete.

## Dynamic least-resistance update

Integration RUN129 (`82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c`)
has already joined the three source gauge branches.  Its scalar-tail consumer
still accepts two numerical premises: a finite-set `urt_prime_J` budget and
the pointwise margin

    urt_prime_C p <= (e p : Real).

The corrected level-prime audit `0a5d1bdd890370060c4478890e3be12bd6398034`
removes the previously proposed Fourier-preimage premise: forward linearity
gives `F^(rho+1) (N^J phi)` directly.  Recomputing resistance therefore makes
the pointwise exponent margin the cheapest unowned premise.  It is not a new
estimate: unfold the exact source `allowedLoss`, preserve its S-first branch
priority, and reuse the already accepted abstract floor lemmas.

Write S for `p in nonsplitPrimes`, M=m*f*b, L=loss(p), g=gain(p).  The actual
source formula is

    allowedLoss(p) = if S then 3L else if p=N then 4M else 0,
    C(p)           = if S then L-g else if p=N then 3M else 0,
    E(p)           = floor(allowedLoss(p) - if S then g else 0).

On S, native source code establishes L>=1, hence
`L-g <= floor(3L-g)`.  Off S at p=N, native source code establishes M>=1,
hence `3M <= floor(4M)`.  Else both sides are zero.  Crucially this remains
valid when abstract booleans S and p=N overlap because both `allowedLoss` and
RUN129's `urt_prime_C` choose S first.  An N-first rewrite is false in general.

The theorem below uses the literal `Data.allowedLoss`; it neither assumes
nonnegative E nor changes q, rows, twists, columns, or any automorphic
hypothesis.  After staging RUN129 under the import name
`URTActualPrimeGauge`, its remaining premise is closed by the one-line bridge

    simpa [Data.urt_prime_C] using D.audit_actual_prime_margin_from_source p

and the common-q exponent is exactly
`floor (D.allowedLoss p - ite (p in D.nonsplitPrimes) (D.gain p) 0)`.

## Executed checks

The exact pinned `SizeEstimates.lean` source was reread: `allowedLoss` is
S-first and `sum_allowedLoss_mul_log_le` is unchanged.  The exact pinned
`LocalStatement.lean` source was reread: its proof obtains

    D.le_of_hasLogBound (F := 1) |>.trans (D.le_loss p)

in the S branch and `D.le_of_hasLogBound : 1 <= D.m*D.f*D.b` in the level
branch.  The imported abstract theorem
`audit_native_exponent_cases` was already part of RUN128's actual successful
replay.

An exact rational regression covered both branch booleans, half-integer
M,L in [1,20], and half-integer g in [-40,40]: 979,524 source-margin checks,
zero failures.  The discriminating overlap control M=L=1,g=10 gives E=-7,
source C=-9 (valid), while wrong N-first C=3 fails.  This is a branch-priority
regression, not evidence for RH and not a repeated scalar range search.

No local `lean` or `lake` executable is present.  Consequently the following
source-matched certificate is PREPARED, NOT reported as compiled.  No native
rh_scan/prune/reduce/auto/frontier run was executed here, and no general O(N)
proof-discovery claim is made.  Preserve all RUN109/RUN128 graphs and the
marked prefix until a terminal replacement audit succeeds.

RESUME HERE — single next action: in the existing shared RUN129 replay, stage
this file immediately after `URTCanonicalHybrid`, compile
`Data.audit_actual_prime_margin_from_source`, insert the one-line bridge above
to remove RUN129's `margin` argument, and audit both roots.  If that passes,
the only remaining numerical premise at this junction is the finite-set
`urt_prime_J` budget; discharge it separately from the native
`sum_allowedLoss_mul_log_le` rather than changing J.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Real Module Submodule LevelPlaces.LevelForm

lemma Data.audit_actual_prime_margin_from_source {P} (D : Data P) (p : ℕ) :
    (if p ∈ D.nonsplitPrimes then D.loss p - D.gain p
      else if p = D.N then 3 * D.m * D.f * D.b else 0) ≤
    (⌊D.allowedLoss p -
      (if p ∈ D.nonsplitPrimes then D.gain p else 0)⌋ : ℝ) := by
  classical
  simpa [Data.allowedLoss, mul_assoc] using
    (audit_native_exponent_cases (p ∈ D.nonsplitPrimes) p D.N
      (D.m * D.f * D.b) (D.loss p) (D.gain p)
      (fun h ↦ by
        have hsmall : (p : ℝ) < D.x₁ := by
          simpa [Nat.lt_ceil] using (Finset.mem_range.mp (Finset.mem_filter.mp h).1)
        have hp : Nat.Prime p := (Finset.mem_filter.mp h).2.1
        letI : Fact p.Prime := ⟨hp⟩
        letI : NeZero p := ⟨hp.ne_zero⟩
        have := D.hasLogUpper_of_le_of_nonneg hsmall.le
        exact (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p))
      (fun _ _ ↦ D.le_of_hasLogBound))

open Lean in
run_cmd do
  let n := ``Data.audit_actual_prime_margin_from_source
  let some v := (← getConstInfo n).value? (allowOpaque := true) |
    throwError "ACTUAL_Q_MARGIN missing proof"
  if v.getUsedConstants.contains ``Data.short_forms then
    throwError "ACTUAL_Q_MARGIN imported original theorem shortcut"
  unless v.getUsedConstants.contains ``audit_native_exponent_cases &&
      v.getUsedConstants.contains ``Data.allowedLoss &&
      v.getUsedConstants.contains ``Data.le_loss do
    throwError "ACTUAL_Q_MARGIN missing source suppliers"
  unless (← collectAxioms n).all (fun a ↦
      #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
    throwError "ACTUAL_Q_MARGIN unexpected axiom"
  logInfo "ACTUAL_Q_MARGIN_GUARDS_OK"

#print axioms Data.audit_actual_prime_margin_from_source
