import GaloisDifferentContraction

/-!
# RUN115 Galois — accepted contraction and direct factor-count bridge
29 November 2026. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; Lean 4.35.0.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read current mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and five lightning checkpoints.
The independent RUN111 joined native terminal 46180107827 is preserved along
with baseline 46167991747. No terminal transport duplicated.

ACTUAL RUN114 RECEIPT:
https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46208701234
state branch compute/rh-compact-galois-different-contraction-repair-20261129/
status.json blob c3f879b88317cc0a9b0125062103a1882794c8f3: pass, 260.88s;
outputs/run92/GaloisDifferentContraction.log blob 6d300013070313bf8498e45058df23e008179a54:
standard three axioms, RUN114_DIFFERENT_CONTRACTION_GUARDS_OK.
audit-0.json blob f9ed23734d8dc9755b10145bf9af9a3d0109f4fc:
29696 nodes, 627395 edges, 33608 extra structural edges, zero missing,
zero nonstandard axioms, no sorryAx or unsafe/partial nodes.
six_root_comparison.json blob a7bb3af1550b0d970e863077647b1e9d1523e6af:
11/11 guards true; old Selmer and RH/star endpoints absent from this leaf.
This is accepted native contraction, NOT a replacement of Selmer finiteness.

Actual open consumer selmerZ1.finite_unramified_cocycles,
grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean
blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e, requires finiteness of actual
continuous cocycles, not only cohomology. RUN111 affine action yields bounded
degree Galois fields; inertia outside S must also act trivially on the
coefficient module, a fixed finite-image action whose ramification set
must be added to S. No removal of the original idelic supplier yet.

Dynamic branch movement after confirmed RUN114: abandon local uniformizers
and direct relative discriminant exponent calculations as preferred
presentation (retain archived alternatives). A new search through factor
count APIs found that all prime-power containment tests share one
multiset inequality. Merge these states before invoking trace contraction.
Unlike RUN112's numerical scalar estimate, this bridge applies the
accepted theorem to actual normalizedFactors of the two ideals. No
Galois premise needed until the final uniformity substitution.

Human proof (finite separable L/K, integer rings A,B as in RUN114):
D = differentIdeal A B != 0; p != 0 an ideal of A, I=pB != 0,
n=[L:K], k a natural integer. Let c_P(J) count P in normalizedFactors J.
If n is not in p^k then some P in normalizedFactors I has
c_P(D) < k*c_P(I).
Otherwise for every P in I the opposite inequality holds, and outside I
the RHS k*c_P(I) is zero. Unique ideal factorization implies I^k divides D,
equivalently D subset I^k=(p^k)B. Apply the accepted RUN114 contraction
with J=p^k to get n in p^k, contradiction. This is a quantified
contrapositive and does not require an explicit choice of a uniformizer.
For p prime and Galois L/K, counts are constant on all primes above p:
e by conjugacy of ramification, d by invariance of trace dual and different.
With k=v_p(n)+1 the exact bound is d<e(v_p(n)+1), hence
d<=e*v_p(n)+e-1. For n>0, k exists. For finite places outside the allowed
ramification set, d=0 by dvd_differentIdeal_iff. The global relative
different divides (n*q)B, q product of rational primes below S, since
v_P(q)>=e(P/p) for P above allowed p. Then Norm(D)<=Norm((n*q)B);
the discriminant tower identity supplies the uniform absolute bound.
This is not a new proof of Hermite or of the needed Galois/fixed field
and inertia transports. No new terminal dependency deletion.

Source-matched APIs read:
Mathlib/RingTheory/UniqueFactorizationDomain/NormalizedFactors.lean
d53faa3e641622940dc765f15966b0c05450fdd4: normalizedFactors_pow,
dvd_iff_normalizedFactors_le_normalizedFactors.
Mathlib/Data/Multiset/Count.lean c9ab37c39aad3579086a86cfd53cc9a909f062fa:
le_iff_count, count_eq_zero_of_notMem.
Mathlib/RingTheory/Ideal/Maps.lean 9370931ed58a09673948a3443a03ba5d9bf9a3cf:
Ideal.map_pow.
Mathlib/RingTheory/DedekindDomain/Ideal/Lemmas.lean
992a93d96481bd85ed33084ec308739a8c60c937:
mem_primesOver_iff_mem_normalizedFactors, Ideal.count_le_of_ideal_ge.
Mathlib/RingTheory/RamificationInertia/Ramification.lean
128938836ddee57f598ab86c12f9ad072467d4d1: ramificationIdx_eq_normalizedFactors_count.
Mathlib/NumberTheory/RamificationInertia/Galois.lean
c1dd822750b482c7602c8637d37a40070131e1cb: ramificationIdx_eq_of_isGaloisGroup.
Mathlib/RingTheory/DedekindDomain/Different.lean
8a1ac338950f35554fcbb3690b5f866e4a495c36: dvd_differentIdeal_iff.
Mathlib/NumberTheory/NumberField/Discriminant/Different.lean
cff57534c75dcc2e20a85edf32b5c5dde8b8c79c:
natAbs_discr_eq_absNorm_differentIdeal_mul_natAbs_discr_pow.

New declarations below PREPARED, not compiled or audited in this run.
The prior accepted leaf is reused, not re-proved. No claim of O(N)
general discovery. No synthetic regression claimed; actual prior CI
receipt checked. No protected workflow changed.

RESUME HERE: extend RUN114_DIFFERENT_CONTRACTION_REPLAY.py stages with
this file as module GaloisDifferentFactorBound, retaining the exact
RUN114 stage and its accepted hash b0231497e28683ea345ea89ca02f9bfafd6b8c9d.
Audit both new roots, require degree_mem_of_different_le_map, and ban
selmerZ1.finite_unramified_cocycles / New.grh / riemannHypothesis /
star_inequality. Register in existing shared queue (not registered yet).
HANDOFF TO integration/editor/audit: accepted local leaf with all 11
guards; new factor bridge candidate only. Keep original A1–C3 and all
terminal graphs.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open nonZeroDivisors UniqueFactorizationMonoid

namespace RHGaloisRun115

private lemma count_nsmul_aux {X : Type*} [DecidableEq X]
    (P : X) (s : Multiset X) (k : ℕ) :
    (k • s).count P = k * s.count P := by
  induction k with
  | zero => simp
  | succ k ih => rw [succ_nsmul, Multiset.count_add, ih, Nat.succ_mul]

section
variable {A K B L : Type*} [CommRing A] [IsDomain A] [Field K]
    [CommRing B] [IsDomain B] [Field L]
    [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
    [IsScalarTower A K L] [IsScalarTower A B L]
    [IsFractionRing A K] [IsFractionRing B L]
    [FiniteDimensional K L] [Algebra.IsSeparable K L]
    [IsIntegralClosure B A L] [IsDedekindDomain A] [IsDedekindDomain B]
    [Module.IsTorsionFree A B] [DecidableEq (Ideal B)]

/-- Quantified factor-count form of the accepted trace contraction. -/
lemma exists_different_count_lt_of_degree_notMem
    (p : Ideal A) (hp : p ≠ ⊥) (k : ℕ)
    (hD0 : differentIdeal A B ≠ ⊥)
    (hn : (Module.finrank K L : A) ∉ p ^ k) :
    ∃ P ∈ normalizedFactors (p.map (algebraMap A B)),
      (normalizedFactors (differentIdeal A B)).count P <
        k * (normalizedFactors (p.map (algebraMap A B))).count P := by
  by_contra h
  have hI0 : p.map (algebraMap A B) ≠ ⊥ :=
    (Ideal.map_eq_bot_iff_of_injective
      (FaithfulSMul.algebraMap_injective A B)).not.mpr hp
  have hdvd : (p.map (algebraMap A B)) ^ k ∣ differentIdeal A B := by
    apply (dvd_iff_normalizedFactors_le_normalizedFactors
      (pow_ne_zero _ hI0) hD0).mpr
    rw [Multiset.le_iff_count]
    intro P
    rw [normalizedFactors_pow, count_nsmul_aux]
    by_cases hP : P ∈ normalizedFactors (p.map (algebraMap A B))
    · exact Nat.le_of_not_gt (fun hlt => h ⟨P, hP, hlt⟩)
    · rw [Multiset.count_eq_zero_of_notMem hP, mul_zero]
      exact Nat.zero_le _
  have hle : differentIdeal A B ≤ (p ^ k).map (algebraMap A B) := by
    rw [Ideal.map_pow]
    exact Ideal.dvd_iff_le.mp hdvd
  exact hn (RHGaloisRun113.degree_mem_of_different_le_map
    (K := K) (L := L) (p ^ k) (pow_ne_zero _ hp) hle)

/-- Galois application: substitute the two uniform count suppliers.
The suppliers are not proved in this declaration. -/
lemma different_count_lt_of_uniform
    (p : Ideal A) (hp : p ≠ ⊥) (k d e : ℕ)
    (hD0 : differentIdeal A B ≠ ⊥)
    (hn : (Module.finrank K L : A) ∉ p ^ k)
    (hD : ∀ P ∈ normalizedFactors (p.map (algebraMap A B)),
      (normalizedFactors (differentIdeal A B)).count P = d)
    (hE : ∀ P ∈ normalizedFactors (p.map (algebraMap A B)),
      (normalizedFactors (p.map (algebraMap A B))).count P = e) :
    d < k * e := by
  obtain ⟨P, hP, hlt⟩ := exists_different_count_lt_of_degree_notMem
    (K := K) (L := L) p hp k hD0 hn
  simpa only [hD P hP, hE P hP] using hlt

end
end RHGaloisRun115

#print axioms RHGaloisRun115.exists_different_count_lt_of_degree_notMem
#print axioms RHGaloisRun115.different_count_lt_of_uniform

open Lean in
run_cmd do
  let env ← getEnv
  for n in [``RHGaloisRun115.exists_different_count_lt_of_degree_notMem,
      ``RHGaloisRun115.different_count_lt_of_uniform] do
    unless env.contains n do throwError "missing factor-count declaration {n}"
  logInfo "RUN115_DIFFERENT_FACTOR_BOUND_GUARDS_OK"
