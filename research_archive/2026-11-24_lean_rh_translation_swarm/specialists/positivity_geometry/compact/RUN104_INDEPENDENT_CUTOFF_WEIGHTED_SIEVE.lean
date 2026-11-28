import New.Filling.GlobalSieve

/-!
# RUN104 — remove common-cutoff and convex-closure prerequisites from weighted B3
28 November 2026. Source-matched human proof; native Lean candidate PREPARED,
not compiled. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION and continuity records. Source
GlobalSieve.lean 0ad01a3eec4c5dcd2a51bb1d9773f7834970e372, lines 86–88,
172–179; Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, 133–181.
Prior RUN102 b9c36e09 and RUN103 5dbd8f85 preserved. RUN103 repair job
46146940573 returned no jobs from list-jobs; state status and receipt
both 404 during this run. This is no verification verdict.

## New premise weakening at the actual GlobalSieve interface
RUN102's direct-sum observation extends beyond common normalized systems:
for each j choose its OWN finite star-stable places T_j, A_j, U_j subset A_j,
its OWN admissible finite sieve kernel K_j and its own bottom bound e_j.
Keep the same native admissible Filling S (in particular shape, g, frame
scales, b, Bessel systems, field). Read the RHS of the actual sieve:
volume V, band coefficient B and error d depend on S, not T_j or A_j.
Consequently each exact native Q_j satisfies Q_j <= V*(B*e_j+d).
For every finite index and real c_j>=0, multiply by c_j and sum:
    sum c_j Q_j <= V*(B*sum c_j e_j + d*sum c_j).
Proof: termwise order, distributivity, finite sum linearity. No sign
condition on Q_j/e_j/V/B/d needed for the abstract implication. No
normalization by P=sum c_j, no P>0, no common T/A/U, no convexSystem,
no mixed Gram kernels or label-padding theorem. Empty index and zero
weights are allowed. This is a genuine weakening of the proposed
weighted interface, NOT a deletion of the individual source premises.
The same-S condition is essential for common constants.

For independent limits of finitely many real quantities Q_j(a_j) with
individual convergences to L_j and the same numerical bounds, take each
limit separately in its closed half-line, then apply the weighted bound.
No intersection of unrelated cofinal/frequently sets is justified.
In the original Moments proof retain the paired cutoff for each
individual kernel and head-sum comparison (lines 136–154); the argument
here does NOT remove those individual limiting obligations. In particular
the actual finite prefix family must still be constructed, compared with
the relevant link energy, and transported through ENNReal and packetConst.
Do not confuse independent allowed arithmetic cutoffs with independence
of the native arithmetic datum S.

The two-term Q_j=1, e_j=0, c_j=1, V=d=1, B=0 gives equality 2=2;
replacing d*sum c_j by d would assert 2<=1. Thus dropping the total
frequency-error weight remains invalid even in this simpler route.

## Verification scope and dependency preservation
The new declarations below cite original Filling.sieve, not the claimed
RH theorem. Source-matched, no Lean/lake executable in local PATH, no
new rh_scan/prune/reduce/auto/frontier execution, native axiom verdict or
constructor-inclusive graph pass. Retain original RUN102/103 candidates,
their failed/pending receipts, and all original source graphs. Proposed
dependency delta: weighted_global_independent -> weighted_affine_bound,
Filling.sieve; no dependency on optional convexSystem at this new
interface. Only a native transitive audit and actual caller replacement
can establish a global deletion. No new scalar regression batch;
no B3/B4 or RH closure.

RESUME HERE: use the retained compact workspace and existing shared
runner to compile this exact module against GlobalSieve.olean; require
exit 0, no compiler errors, standard axioms for BOTH declarations, and
constructor-inclusive dependency checks for Filling.sieve reachability
and absence of the optional convex helper. Specialize T,A,U to constants
to compare the exact RUN102 statement (including its stronger hP premise).
Do not enqueue another cold source build while RUN103 is unresolved.
HANDOFF integration / Landau / audit.
-/

noncomputable section
open NumberField ENNReal Finset Fintype MeasureTheory Measure Real
  AddSubgroup Matrix ComplexOrder SemilocalField Complex
open scoped BigOperators
set_option debug.skipKernelTC false
set_option Elab.async false

namespace PositivityIndependentSieve

theorem weighted_affine_bound {I : Type} [Fintype I]
    (c q e : I → ℝ) (V B d : ℝ)
    (hc : ∀ j, 0 ≤ c j)
    (h : ∀ j, q j ≤ V * (B * e j + d)) :
    (∑ j, c j * q j) ≤
      V * (B * (∑ j, c j * e j) + d * (∑ j, c j)) := by
  classical
  calc
    (∑ j, c j * q j) ≤ ∑ j, c j * (V * (B * e j + d)) :=
      Finset.sum_le_sum (fun j _ ↦ mul_le_mul_of_nonneg_left (h j) (hc j))
    _ = ∑ j, V * (B * (c j * e j) + d * c j) := by
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = V * (B * (∑ j, c j * e j) + d * (∑ j, c j)) := by
      simp only [Finset.mul_sum, Finset.sum_add_distrib]

open Filling

variable {E} [Field E] [CMType E] {𝔰}
  (S : Filling E 𝔰) [S.IsAdmissible] [WeilData E]

theorem weighted_global_independent {I : Type} [Fintype I]
    (T : I → Finset (FinPlace E))
    (A U : I → Finset Eˣ)
    (hstar : ∀ j, (T j).StarStable)
    (hA : ∀ j t, t ∈ A j → (↑t : E) ∈ ratIntegralOff (T j) ∧
      (↑t⁻¹ : E) ∈ ratIntegralOff (T j))
    (hg : ∀ j, (↑S.g)⁻¹ ∈ ratIntegralOff (T j))
    (hU : ∀ j, U j ⊆ A j)
    (J : (j : I) → ℕ → (ℕ → (LocProd (T j))ˣ) →
      (ℕ → (LocProd (T j))ˣ) → ℂ)
    (e c : I → ℝ) (hc : ∀ j, 0 ≤ c j)
    (K : ∀ j, SieveSystem unitOrOne (ratToPlaces (T j) S.g⁻¹ * ·⁻¹.1)
      𝔰.ϱ (J j) (S.charOnPlaces (T j)) (e j)
      (finHeadWeight (𝔰.n ^ 6)) (S.frequencyGain (T j))) :
    let x (j : I) v (p : Fin 𝔰.ϱ → A j) t i :=
      unitOrOne (S.frameScaleSq v i * Φ v (padTuple (p · |>.1) t i).1)
    let y (j : I) (p : Fin 𝔰.ϱ → A j) t :=
      Units.map (ratToPlaces (T j)) ∘ padTuple (p · |>.1) t
    (∑ j, c j * (∑ t ∈ U j, ∑ p, ∑ q,
      (∏ v, (S.besselSys v).bandLimit 𝔰.n (x j v p t) (x j v q t)) *
      J j 𝔰.n (y j p t) (y j q t)).re) ≤
      (∏ i ∈ range 𝔰.n, volÔ E / ∏ v, S.frameScaleSq v i ^ 2) *
      ((∏ v, (1 + S.b⁻¹ ^ 10) / (S.besselSys v).deg) *
        (∑ j, c j * e j) +
        (S.besselDegree⁻¹ / S.b ^ (6 * 𝔰.k * numInfPlaces E + 10)) *
        (∑ j, c j)) := by
  classical
  dsimp only
  apply weighted_affine_bound c _ e _ _ _ hc
  intro j
  letI : (T j).StarStable := hstar j
  exact S.sieve (T j) (hA j) (hg j) (K j) (hU j)

#print axioms weighted_affine_bound
#print axioms weighted_global_independent

end PositivityIndependentSieve
