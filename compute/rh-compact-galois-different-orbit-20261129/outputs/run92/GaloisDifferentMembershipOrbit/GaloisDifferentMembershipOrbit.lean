import GaloisDifferentOrbit
import Mathlib.NumberTheory.RamificationInertia.Galois

/-!
# Galois RUN118 — actual Galois action, no fractional-ideal automorphism
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read latest mission, spine, ledger, five URT directive checkpoints,
AGENTS, SWARM_PROTOCOL, HANDOFF_QUEUE and EXPANSION_15_LANES.
RUN117 source cbf5a94ac6cd6cb58e19fa21c0f450975da3efd4.
Confirmed RUN116 state receipt 7fa8f9a34fc469f39dab725b49109457e9751ad4:
exit 0, 240.89s, 46216807527. Baseline 46167991747 jobs pick/run/record
all completed success. Editor RUN128 addresses C2, integration RUN127 A1/A2;
no collision. The exact SelmerBasic upstream path attempted returned 404;
retain RUN117 caller citation as previous evidence, not newly verified.
No local Lean execution or new PASS.

Dynamic deductions:
1. Fractional-ideal automorphism route would require compatibility of inverse,
   coercions, localization and semilinear maps. Backtrack before introducing it.
2. Different.lean already exports coeSubmodule_differentIdeal and the
   pointwise universal membership of a submodule quotient. Combine these
   with traceDual membership: for b in B, D(b) iff
     for every x in L, (for every y in B, Tr(xy) in A) implies bx in B.
   This is a single nested predicate, no new fractional ideal constructions.
3. Having obtained the predicate, only invariance of B and trace under sigma
   remains. Merge both occurrences of B membership, in dual and in product.
   Both transport directions follow by bijectivity and multiplicativity.
4. Recompute remaining obligations: prime orbit already native in
   exists_comap_galRestrict_eq, so do not construct a Galois action on primes
   or prove transitivity anew. The scalar extension of the base ideal is
   fixed by map composition and AlgEquiv.commutes. Then the RUN117 single
   multiplicity transport is the same context for both ideals.
   Remaining after this prepared bridge: native replay of RUN117+118,
   discriminant norm and unramified support, Hermite and actual caller.
No actual terminal cuts, native rh_prune/scan/auto execution, or general O(N)
proof-search claim. Preserve original and reduced graphs.

Human proof, finite separable number-field extension L/K, A=O_K, B=O_L:
Let C=traceDual_A(B). The native formula for D is D=B intersect (B:C),
where (B:C)={z in L: zC subset B}. Let sigma in Gal(L/K). Its restriction
to B is bijective and fixes A. For any x in L, sigma(x) belongs to C iff
Tr(sigma(x)y) belongs to A for all y in B; write y=sigma(z), z in B,
and use Tr(sigma(xz))=Tr(xz). Thus C(sigma(x)) iff C(x).
For b in B, sigma(b) belongs to D iff for all x in C, sigma(b)x belongs
to B. Write x=sigma(z), z in C, and use sigma(bz) in B iff bz in B.
Therefore D(sigma(b)) iff D(b). This proves actual fixed-different
membership directly, without defining a map of fractional ideals.
For p nonzero maximal in A and P,Q above p, the existing native
exists_comap_galRestrict_eq returns sigma with comap_sigma(P)=Q.
Applying map_sigma gives map_sigma(Q)=P. Both D and pB are fixed.
Consequently the actual Galois hypotheses imply the orbit premise of
RUN117; apply its factor-count witness at k=v_p(n)+1 for the stated
d_P <= e_P(v_p(n)+1)-1. No assumption on the sign of a valuation beyond
integrality of the positive degree. No proof of RH is claimed.

Exact source APIs (fresh reads):
Different.lean 8a1ac338950f35554fcbb3690b5f866e4a495c36 lines 70-72,504-505.
FractionalIdeal/Basic.lean e18541d09f76d25de7c5d0fdb12a1f5d6f555ff3
mem_coeSubmodule, Operations.lean 4dad0a65d39b8c422fdfccf39fb9be6027ec5605
uses Submodule.mem_div_iff_forall_mul_mem.
Trace/Basic.lean 0f3dab3748929dbbfe01c523ad549a594e016b5e trace_eq_of_algEquiv.
IntegralClosure/IntegralRestrict.lean da5c35110fbdc71a1fc8d88a807589f788da65c8
galRestrict, algebraMap_galRestrict_apply.
RamificationInertia/Galois.lean c1dd822750b482c7602c8637d37a40070131e1cb
lines 345-360 exists_comap_galRestrict_eq.
DedekindDomain/Ideal/Lemmas.lean 992a93d96481bd85ed33084ec308739a8c60c937
mem_primesOver_iff_mem_normalizedFactors.
Ideal/Maps.lean 9370931ed58a09673948a3443a03ba5d9bf9a3cf
map_comap_eq_self_of_equiv, map_le_iff_le_comap, map_map.
All below are PREPARED, not compiled. Use previous immutable RUN117 as
module GaloisDifferentOrbit in the shared RUN116 environment; do not
declare its conditional orbit root accepted until actual execution.

RESUME HERE: in authenticated RUN116 workspace compile RUN117 as
GaloisDifferentOrbit, then this module, audit the actual Galois factor
root with original factor witness and forbidden old Selmer/RH guards.
Repair first actual diagnostic, retain both human routes and all previous
receipts. HANDOFF TO integration/editor/audit: this is a candidate local
C1 supplier, no terminal dependency deletion, human A1-C3 OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Algebra Submodule UniqueFactorizationMonoid Ideal IsLocalization
open scoped Pointwise

namespace RHGaloisRun118

variable {A K B L : Type*} [CommRing A] [IsDomain A] [Field K]
  [CommRing B] [IsDomain B] [Field L]
  [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
  [IsScalarTower A K L] [IsScalarTower A B L]
  [IsFractionRing A K] [IsFractionRing B L]
  [FiniteDimensional K L] [Algebra.IsSeparable K L]
  [IsIntegralClosure B A L] [IsDedekindDomain A] [IsDedekindDomain B]
  [Module.IsTorsionFree A B] [DecidableEq (Ideal B)]

lemma one_mem_transport (σ : L ≃ₐ[K] L) (x : L) :
    σ x ∈ (1 : Submodule B L) ↔ x ∈ (1 : Submodule B L) := by
  rw [Submodule.mem_one, Submodule.mem_one]
  change (∃ b : B, algebraMap B L b = σ x) ↔
    (∃ b : B, algebraMap B L b = x)
  constructor
  · rintro ⟨b, hb⟩
    refine ⟨(galRestrict A K L B σ).symm b, σ.injective ?_⟩
    rw [← algebraMap_galRestrict_apply A σ,
      AlgEquiv.apply_symm_apply, hb]
  · rintro ⟨b, rfl⟩
    exact ⟨galRestrict A K L B σ b, algebraMap_galRestrict_apply A σ b⟩

lemma dual_mem_transport (σ : L ≃ₐ[K] L) (x : L) :
    σ x ∈ Submodule.traceDual A K (1 : Submodule B L) ↔
      x ∈ Submodule.traceDual A K (1 : Submodule B L) := by
  rw [Submodule.mem_traceDual, Submodule.mem_traceDual]
  constructor
  · intro h y hy
    have h' := h (σ y) ((one_mem_transport (A := A) (B := B) σ y).2 hy)
    simpa only [Algebra.traceForm_apply, ← map_mul,
      Algebra.trace_eq_of_algEquiv] using h'
  · intro h y hy
    obtain ⟨z, rfl⟩ := σ.surjective y
    have h' := h z ((one_mem_transport (A := A) (B := B) σ z).1 hy)
    simpa only [Algebra.traceForm_apply, ← map_mul,
      Algebra.trace_eq_of_algEquiv] using h'

lemma mem_different_iff_predicate (b : B) :
    b ∈ differentIdeal A B ↔ algebraMap B L b ∈
      (1 / Submodule.traceDual A K 1 : Submodule B L) := by
  rw [← coeSubmodule_differentIdeal A K B, FractionalIdeal.mem_coeSubmodule]
  constructor
  · intro hb
    exact ⟨b, hb, rfl⟩
  · rintro ⟨a, ha, hab⟩
    have e : a = b := (FaithfulSMul.algebraMap_injective B L) hab
    simpa only [e] using ha

lemma different_mem_transport (σ : L ≃ₐ[K] L) (b : B) :
    galRestrict A K L B σ b ∈ differentIdeal A B ↔ b ∈ differentIdeal A B := by
  rw [mem_different_iff_predicate (K := K) (L := L),
    mem_different_iff_predicate (K := K) (L := L),
    algebraMap_galRestrict_apply A σ,
    Submodule.mem_div_iff_forall_mul_mem, Submodule.mem_div_iff_forall_mul_mem]
  constructor
  · intro h x hx
    have h' := h (σ x) ((dual_mem_transport (A := A) (B := B) σ x).2 hx)
    rw [← map_mul] at h'
    exact (one_mem_transport (A := A) (B := B) σ _).1 h'
  · intro h x hx
    obtain ⟨y, rfl⟩ := σ.surjective x
    have h' := h y ((dual_mem_transport (A := A) (B := B) σ y).1 hx)
    rw [← map_mul]
    exact (one_mem_transport (A := A) (B := B) σ _).2 h'

lemma map_different_fixed (σ : L ≃ₐ[K] L) :
    (differentIdeal A B).map (galRestrict A K L B σ).toRingEquiv =
      differentIdeal A B := by
  apply le_antisymm
  · rw [Ideal.map_le_iff_le_comap]
    intro b hb
    exact (different_mem_transport (A := A) σ b).2 hb
  · intro b hb
    obtain ⟨a, rfl⟩ := (galRestrict A K L B σ).surjective b
    exact Ideal.mem_map_of_mem (galRestrict A K L B σ).toRingEquiv
      ((different_mem_transport (A := A) σ a).1 hb)

lemma map_base_ideal_fixed (σ : L ≃ₐ[K] L) (p : Ideal A) :
    (p.map (algebraMap A B)).map (galRestrict A K L B σ).toRingHom =
      p.map (algebraMap A B) := by
  rw [Ideal.map_map]
  congr 1
  ext a
  exact (galRestrict A K L B σ).commutes a

lemma actual_galois_factor_bound [IsGalois K L] (p : Ideal A) [p.IsMaximal]
    (hp : p ≠ ⊥) (k : ℕ) (hD0 : differentIdeal A B ≠ ⊥)
    (hn : (Module.finrank K L : A) ∉ p ^ k)
    (P : Ideal B) (hP : P ∈ normalizedFactors (p.map (algebraMap A B))) :
    (normalizedFactors (differentIdeal A B)).count P <
      k * (normalizedFactors (p.map (algebraMap A B))).count P := by
  apply RHGaloisRun117.different_count_lt_of_fixed_orbit
    (K := K) (L := L) p hp k hD0 hn P hP
  intro Q hQ
  have hP' := (Ideal.mem_primesOver_iff_mem_normalizedFactors B hp).2 hP
  have hQ' := (Ideal.mem_primesOver_iff_mem_normalizedFactors B hp).2 hQ
  obtain ⟨σ, hs⟩ := Ideal.exists_comap_galRestrict_eq A K L B hP' hQ'
  let f := (galRestrict A K L B σ).toRingEquiv
  refine ⟨RHGaloisRun117.idealMapMulEquiv f, ?_, ?_, ?_⟩
  · change Q.map f = P
    rw [← hs]
    exact Ideal.map_comap_eq_self_of_equiv f P
  · change (differentIdeal A B).map f = differentIdeal A B
    exact map_different_fixed (A := A) σ
  · change (p.map (algebraMap A B)).map f = p.map (algebraMap A B)
    exact map_base_ideal_fixed σ p

end RHGaloisRun118

#print axioms RHGaloisRun118.one_mem_transport
#print axioms RHGaloisRun118.dual_mem_transport
#print axioms RHGaloisRun118.mem_different_iff_predicate
#print axioms RHGaloisRun118.different_mem_transport
#print axioms RHGaloisRun118.map_different_fixed
#print axioms RHGaloisRun118.map_base_ideal_fixed
#print axioms RHGaloisRun118.actual_galois_factor_bound
