import Lib.ClassField.GreenbergWiles.SelmerBasic
import Mathlib.NumberTheory.NumberField.Discriminant.Different
import Lean

/- RUN114, 29 November: exact same statement as RUN113 (blob 39daf547fe004574663cc9a5783d80b89952e58f).
Actual receipt 46202373732: first compiler diagnostic unknown unqualified IsTorsionFree, later unknown theorem names are downstream. Qualified Module.IsTorsionFree matches pinned Mathlib FractionalIdeal/Operations.lean (4dad0a65d39b8c422fdfccf39fb9be6027ec5605). Use the existing algebraMap injectivity API for final contraction instead of a localization-specific invocation. No premise or mathematical proof strategy changed. NOT compiled yet. Original failed source and receipt remain preserved. -/

/-!
# RUN113 Galois: contract the different directly into the base degree ideal
28 November 2026. Human derivation, source-matched native candidate NOT yet
compiled. Compact pin lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Read live mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five URT checkpoint files
and prior RUN112 b6b829921d9ce1097080d6a1a729fc859ce30295.
Native baseline 46167991747 actual job conclusions: pick, endpoint, record
success. No changes to the terminal baseline or protected workflow.

Actual open supplier: selmerZ1.finite_unramified_cocycles, SelmerBasic.lean
blob 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e. RUN111 affine actions
reduce to bounded-degree unramified-away-from-finite-set extensions;
RUN112 proves a relative discriminant estimate in human mathematics but
its native candidate stopped at inverse-ideal membership.

Dynamic choices: first inspect pinned Different.lean for an existing upper
bound. Its final lemmas give the LOWER bound e-1 and prime support, not
the required upper bound. Retain its dvd_differentIdeal_iff for support.
A second route uses individual elements in inverse powers of each prime;
this adds local membership and repeated exponent transport. Recompute
after finding FractionalIdeal.coe_extendedHom_eq_span, map_inv and
extendedHom_coeIdeal_eq_map in Extended.lean: the whole nonzero base
ideal J works, independent of Galois or primality. Merge all prime-power
instances at this single quantified interface. This is a genuine
generalization of the pending RUN112 scalar trace leaf, not a second
discriminant numerical experiment.

Human theorem: let A=O_K, B=O_L for finite separable L/K, D the relative
different, J a nonzero integral ideal of A, n=[L:K]. If D ⊆ JB then
n ∈ J. In fact there is the exact stronger equivalence
D ⊆ JB iff Tr_{L/K}(B) ⊆ J.
Proof: D^(-1)={y : Tr(yB) ⊆ A}. Since (JB)^(-1)=J^(-1)B,
D ⊆ JB iff J^(-1)B ⊆ D^(-1) iff for every x∈J^(-1), b∈B,
x Tr(b)∈A. Invertibility of J says the last condition is exactly
Tr(B) ⊆ J. Taking b=1 gives n∈J. This proof does not need Galois
symmetry, prime ideals, localization at individual primes, or local
uniformizers. The native candidate below proves the sufficient
one-way degree membership, without claiming the stronger equivalence
has been formalized. For J=p^floor(d/e), relative Galois symmetry
from RUN112 supplies D⊆JB, and we recover floor(d/e)≤v_p(n).
The trace-ideal equality also identifies the exact floor of d/e
in the Galois case: J=p^k works iff k≤v_p(Tr(B)).
This adds no RH premises and cannot replace the entire Selmer argument
until the actual finite-field/inertia and discriminant transports close.

Exact APIs inspected at pinned Mathlib:
Different.lean 8a1ac338950f35554fcbb3690b5f866e4a495c36,
differentialIdeal_le_iff, dvd_differentIdeal_iff;
FractionalIdeal/Extended.lean a56c4a1a12411d6f4cbdd2d0d4b5644b6eda08e6,
coe_extendedHom_eq_span, extendedHom_coeIdeal_eq_map;
FractionalIdeal/Operations.lean 4dad0a65d39b8c422fdfccf39fb9be6027ec5605,
mem_div_iff_of_ne_zero; FractionalIdeal/Basic.lean mem_coeIdeal, mem_coe.
Local lean/lake absent. No native execution, no mathematical dependency
deletion, no O(N) general discovery claim in this checkpoint. The queue
uses an authenticated shared compact cache and records actual diagnostics.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open nonZeroDivisors

namespace RHGaloisRun113

/-- The nonzero base ideal containing the different after extension
must contain the extension degree. No Galois assumption. -/
lemma degree_mem_of_different_le_map
    {A K B L : Type*} [CommRing A] [IsDomain A] [Field K]
    [CommRing B] [IsDomain B] [Field L]
    [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
    [IsScalarTower A K L] [IsScalarTower A B L]
    [IsFractionRing A K] [IsFractionRing B L]
    [FiniteDimensional K L] [Algebra.IsSeparable K L]
    [IsIntegralClosure B A L] [IsDedekindDomain A] [IsDedekindDomain B]
    [Module.IsTorsionFree A B]
    (J : Ideal A) (hJ : J ≠ ⊥)
    (h : differentIdeal A B ≤ J.map (algebraMap A B)) :
    (Module.finrank K L : A) ∈ J := by
  letI : Algebra.IsIntegral A B := IsIntegralClosure.isIntegral_algebra _ L
  let j : FractionalIdeal A⁰ K := J
  have hj : j ≠ 0 := by simpa [j] using hJ
  have hMap : J.map (algebraMap A B) ≠ ⊥ :=
    (Ideal.map_eq_bot_iff_of_injective
      (FaithfulSMul.algebraMap_injective A B)).not.mpr hJ
  have hTrace := (differentialIdeal_le_iff (K := K) (L := L) hMap).mp h
  have hs (x : K) (hx : x ∈ j⁻¹) :
      (Module.finrank K L : K) * x ∈ (1 : FractionalIdeal A⁰ K) := by
    have he : algebraMap K L x ∈ (j⁻¹).extendedHom L B := by
      rw [← FractionalIdeal.mem_coe, FractionalIdeal.coe_extendedHom_eq_span]
      exact Submodule.subset_span ⟨x, hx, rfl⟩
    rw [map_inv₀] at he
    change algebraMap K L x ∈
      (FractionalIdeal.extendedHom L B (J : FractionalIdeal A⁰ K))⁻¹ at he
    rw [FractionalIdeal.extendedHom_coeIdeal_eq_map] at he
    have ht : Algebra.trace K L (algebraMap K L x) ∈ (1 : Submodule A K) := by
      apply hTrace
      exact ⟨algebraMap K L x, he, rfl⟩
    rw [← FractionalIdeal.mem_coe, FractionalIdeal.coe_one]
    simpa only [Algebra.trace_algebraMap, nsmul_eq_mul] using ht
  have hn' : (Module.finrank K L : K) ∈ 1 / j⁻¹ :=
    (FractionalIdeal.mem_div_iff_of_ne_zero (inv_ne_zero hj)).mpr hs
  have hn : (Module.finrank K L : K) ∈ (J : FractionalIdeal A⁰ K) := by
    simpa only [← inv_eq_one_div, inv_inv, j] using hn'
  obtain ⟨a, ha, he⟩ := (FractionalIdeal.mem_coeIdeal A⁰).mp hn
  have ha' : a = (Module.finrank K L : A) :=
    (FaithfulSMul.algebraMap_injective A K) (by simpa using he)
  exact ha' ▸ ha

end RHGaloisRun113

#check selmerZ1.finite_unramified_cocycles
#print axioms RHGaloisRun113.degree_mem_of_different_le_map

open Lean in
run_cmd do
  let n := ``RHGaloisRun113.degree_mem_of_different_le_map
  let axs ← collectAxioms n
  unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
    throwError "RUN113 unexpected axiom {n}"
  logInfo "RUN114_DIFFERENT_CONTRACTION_GUARDS_OK"

/- RESUME HERE: read actual receipt for
rh-compact-galois-different-contraction-20261128 on cathedral-research-state.
Repair first genuine diagnostic if any, otherwise specialize J=p^k and
connect the Galois-invariant exponent and support lemma to the relative
discriminant/Hermite finiteness interface. Preserve original graph and
RUN108–112, send exact scope to integration/editor/kernel/audit. -/
