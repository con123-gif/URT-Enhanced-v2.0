import GaloisDifferentFactorBound
import Mathlib.NumberTheory.RamificationInertia.Galois

/-!
# Galois RUN117 — verified factor-count junction; merge uniformity via orbit
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five directive checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c. Current peer integration
RUN127 79c0ce46 is working on A1/A2, not this C1 arithmetic leaf.

ACTUAL RUN116 RECEIPT: 46216807527, state branch
compute/rh-compact-galois-different-factor-bound-20261129/status.json
blob 7fa8f9a34fc469f39dab725b49109457e9751ad4, status pass, exit 0,
240.89 seconds. Factor module log blob 1420048821b3e51cb2de346e021ca8a570df54a6:
both requested declarations standard three axioms, guard marker present;
only overlapping-instance warnings. Three root audit blobs f9ed2373,
850ca6bd,f3e90674: zero missing, no sorryAx, no unsafe/partial nodes,
no nonstandard axioms. Union 5482e7f11b53807a1476b763a1a796ffc4aa82d9:
29827 nodes, 630984 edges; mask 7=29696, 6=130, 4=1.
All 13 guards true, comparison blob 2c3fdbc0c6c8d4a8241c8d11cde13c9c63e5ca53.
Shared contraction already in all three roots; the two factor proofs add
only 131 reachable declarations to that local union. This is local
closure, not terminal savings. Baseline 46167991747 retained.

DYNAMIC BRANCH UPDATE: with the accepted factor witness, do not replay
its proof or prove two unrelated uniform-count lemmas. Alternative 1:
use native ramificationIdx_eq_of_isGaloisGroup for e, separately transport
d via fractional ideals. Alternative 2: both counts are multiplicities
under ONE ideal automorphism; reuse that transport twice. Source inspection
found emultiplicity_map_eq, removing any need to reconstruct multiset
permutation, repeated count bounds or a new factorization induction.
Choose alternative 2; the first remains viable if the formal orbit interface
fails. Recompute after this shared supplier: remaining genuine native
obligations are different invariance, actual orbit construction, discriminant
and fixed field/inertia transports. No actual global body cut authorized.

HUMAN PROOF of the shared orbit supplier, complete under ordinary finite
Galois number-field hypotheses (A=O_K, B=O_L):
For sigma in Gal(L/K), sigma(B)=B by integrality. Write
C={x in L : Tr(xB) subset A}, the codifferent.
For x in C and b in B,
Tr(sigma(x)b)=Tr(sigma(x sigma^-1(b)))=Tr(x sigma^-1(b)) in A.
Here trace invariance is under a K-algebra automorphism, NOT the
incorrect identity Tr(x)=n*x for arbitrary x in L.
Applying sigma^-1 gives sigma(C)=C. Since D=C^-1 in the group of
nonzero fractional B-ideals, sigma(D)=D. Also sigma(pB)=pB as sigma
fixes K. For each prime P over a nonzero prime p of A and any other
Q over p, Galois transitivity provides sigma with sigma(P)=Q.
For J equal to D or pB and every k>=0,
 P^k | J iff sigma(P)^k | sigma(J) iff Q^k | J.
Consequently c_P(J)=c_Q(J) by unique ideal factorization, including
c_P(D)=0. Apply the accepted RUN115 quantified witness to the SAME
fixed p,k and then transport both counts from its witness to any P:
 if n notin p^k, d_P < k e_P.
With k=v_p(n)+1 obtain d_P <= e_P(v_p(n)+1)-1.
The proof establishes both uniformity premises without a local
uniformizer, an extra extension, or a separate ramification index
transport. It is a human supplier proof, not yet a verified Lean
Galois instantiation. The discriminant and U-restriction route in
RUN116 remains unchanged. Actual Selmer caller is
selmerZ1.finite_unramified_cocycles, SelmerBasic.lean
blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e (re-read).
It requires finiteness of actual cocycles, not just H^1.

PINNED APIs:
Mathlib/RingTheory/Multiplicity.lean 742875f0e3dcbc7a0cf24e10d29e9660fc094d9b:
emultiplicity_map_eq, multiplicity_map_eq.
Mathlib/RingTheory/DedekindDomain/Ideal/Lemmas.lean 992a93d96481bd85ed33084ec308739a8c60c937:
emultiplicity_eq_count_normalizedFactors usage with normalize_eq,
mem_primesOver_iff_mem_normalizedFactors.
Mathlib/RingTheory/Ideal/Maps.lean 9370931ed58a09673948a3443a03ba5d9bf9a3cf:
RingEquiv.idealComapOrderIso, Ideal.map_mul, Ideal.map_map.
Mathlib/NumberTheory/RamificationInertia/Galois.lean c1dd822750b482c7602c8637d37a40070131e1cb:
Ideal.exists_smul_eq_of_isGaloisGroup, ramificationIdx_eq_of_isGaloisGroup.
Mathlib/RingTheory/Trace/Basic.lean 0f3dab3748929dbbfe01c523ad549a594e016b5e:
Algebra.trace_eq_of_algEquiv.
Mathlib/RingTheory/DedekindDomain/Different.lean 8a1ac338950f35554fcbb3690b5f866e4a495c36:
Submodule.mem_traceDual, coeIdeal_differentIdeal, fractional dual.
No synthetic tests, native rh_prune/scan/reduce/auto execution, general
O(N) proof-search bound or new native PASS claimed for declarations below.
They are PREPARED; existing accepted results were independently read.

RESUME HERE: instantiate this orbit certificate using the actual Galois
automorphism on B, prove the fixed different equation from trace-dual
membership and inverse fractional ideal transport (the human argument above),
then queue a single shared replay including this module. Do not queue a
duplicate factor witness. Audit the resulting root and exact Selmer caller.
HANDOFF TO integration/editor/audit: the factor junction is native accepted;
both count premises now have one human orbit proof, still pending native
instantiation. Retain all original and reduced graphs and open A1–C3.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open UniqueFactorizationMonoid Ideal

namespace RHGaloisRun117

section Orbit

variable {B : Type*} [CommRing B] [IsDedekindDomain B] [DecidableEq (Ideal B)]

/-- The same multiplicative ideal transport works for both fixed ideals. -/
lemma count_eq_of_fixed_orbit (f : Ideal B ≃* Ideal B)
    {P Q J : Ideal B} (hP : Irreducible P) (hQ : Irreducible Q)
    (hJ : J ≠ ⊥) (hpq : f P = Q) (hfix : f J = J) :
    (normalizedFactors J).count P = (normalizedFactors J).count Q := by
  have h : emultiplicity Q J = emultiplicity P J := by
    simpa only [hpq, hfix] using (emultiplicity_map_eq f (a := P) (b := J))
  rw [emultiplicity_eq_count_normalizedFactors hQ hJ,
      emultiplicity_eq_count_normalizedFactors hP hJ, normalize_eq, normalize_eq] at h
  exact_mod_cast h.symm

/-- The ideal automorphism is the inverse of the existing comap order iso. -/
noncomputable def idealMapMulEquiv (f : B ≃+* B) : Ideal B ≃* Ideal B :=
  { f.idealComapOrderIso.symm.toEquiv with
    map_mul' := fun I J => Ideal.map_mul f I J }

end Orbit

section Different
variable {A K B L : Type*} [CommRing A] [IsDomain A] [Field K]
    [CommRing B] [IsDomain B] [Field L]
    [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
    [IsScalarTower A K L] [IsScalarTower A B L]
    [IsFractionRing A K] [IsFractionRing B L]
    [FiniteDimensional K L] [Algebra.IsSeparable K L]
    [IsIntegralClosure B A L] [IsDedekindDomain A] [IsDedekindDomain B]
    [Module.IsTorsionFree A B] [DecidableEq (Ideal B)]

/-- A single orbit hypothesis supplies both uniform counts. Its actual
Galois instantiation and fixed-different equation remain to be replayed. -/
lemma different_count_lt_of_fixed_orbit
    (p : Ideal A) (hp : p ≠ ⊥) (k : ℕ)
    (hD0 : differentIdeal A B ≠ ⊥)
    (hn : (Module.finrank K L : A) ∉ p ^ k)
    (P : Ideal B) (hP : P ∈ normalizedFactors (p.map (algebraMap A B)))
    (orbit : ∀ Q ∈ normalizedFactors (p.map (algebraMap A B)),
      ∃ f : Ideal B ≃* Ideal B, f Q = P ∧
        f (differentIdeal A B) = differentIdeal A B ∧
        f (p.map (algebraMap A B)) = p.map (algebraMap A B)) :
    (normalizedFactors (differentIdeal A B)).count P <
      k * (normalizedFactors (p.map (algebraMap A B))).count P := by
  have hI0 : p.map (algebraMap A B) ≠ ⊥ :=
    (Ideal.map_eq_bot_iff_of_injective
      (FaithfulSMul.algebraMap_injective A B)).not.mpr hp
  obtain ⟨Q, hQ, hlt⟩ := RHGaloisRun115.exists_different_count_lt_of_degree_notMem
    (K := K) (L := L) p hp k hD0 hn
  obtain ⟨f, hf, hD, hI⟩ := orbit Q hQ
  have hPirr := (prime_of_normalized_factor _ hP).irreducible
  have hQirr := (prime_of_normalized_factor _ hQ).irreducible
  rw [count_eq_of_fixed_orbit f hQirr hPirr hD0 hf hD,
      count_eq_of_fixed_orbit f hQirr hPirr hI0 hf hI] at hlt
  exact hlt

end Different
end RHGaloisRun117

#print axioms RHGaloisRun117.count_eq_of_fixed_orbit
#print axioms RHGaloisRun117.idealMapMulEquiv
#print axioms RHGaloisRun117.different_count_lt_of_fixed_orbit
