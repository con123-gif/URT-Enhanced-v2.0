import Lib.ClassField.Places.DecompositionLocal
import Mathlib.RingTheory.DedekindDomain.Factorization
import Mathlib.RingTheory.DedekindDomain.AdicValuation

/-!
RUN110, 28 November 2026. Source-matched human derivation and PREPARED native
certificate, not elaborated. Credit Alpöge, Sernau, Anthropic collaborators
and Claude. Pin lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Latest mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b,
ff05be6e277abc5f9b955c52e1577d8712f0a86e; read five URT checkpoints,
protocol/handoff/expansion and AGENTS. Peer joined-terminal reconciliation
blob d2236eb1aa6c03674744f88c316572e528a1fad5 records accepted RUN111
(46180107827). Baseline 46167991747 and all graphs retained; do not
duplicate terminal transport. This is a local C1 supplier, not terminal
closure or claim of O(N) general proof discovery.

Actual target: selmerZ1.finite_unramified_cocycles,
grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean
5d8e27cabe1e4c5c486f7acdfc939499d0b0564e. Its current proof uses
exists_sup_idelesUnitOff_eq_top, finite_Z1_local and
QZChar.eq_zero_of_unramified_off. RUN109 f007527e gives ordinary class
group finite cover and cyclic Kummer fields. The exact missing interface
is that every unramified Kummer radicand has principal divisor exponents
divisible by m outside T. RUN66 f3101086 already used integrality of
inertia-fixed roots for a different Artin-law caller; reuse that fact,
do not rederive the Artin reciprocity argument.

Dynamic search and backtracking:
1. Native FinPlace is DEFINITIONALLY HeightOneSpectrum (𝓞 K) in
   Lib/Adelic/Adeles/CoprimeValuation.lean dfbe623d47a503fc1fc654731005fda8c9fa1dea.
   No new place bijection is necessary; merge these contexts.
2. DecompositionLocal.lean 8d8afd07cba175e74c5d7f7b1794179509fc26ac
   supplies ramification_in_tower, whose second component gives e=1
   from inertia inclusion. This route would require a second field,
   finite tower typeclasses and valuation_liesOver. Retain as fallback.
3. Recompute resistance after the place identification: SAME file
   supplies ordRat_int_of_inertia_fixed and ordRat_ofBase, so bypass
   the finite-extension valuation scaling entirely. If y^m=a∈K* and
   inertia fixes y, then ordRat(K,A)(y)=n∈Z, and additivity gives
       -(v.valuation K a).log = ordRat(K,A)(a) = m*n.
   This uses the actual root in the fixed algebraic closure, including
   negative valuations. For an unramified scalar character its kernel
   fixes the root from cyclic Kummer theory, so no choice of character
   orientation, no local reciprocity conclusion and no e/f comparison
   is needed here. m=1 works too. A nonzero a/root is essential.
4. Principal divisor identification: write a=c/d with c,d nonzero
   integral, using IsFractionRing.div_surjective. Its fractional ideal
   is (d)^(-1)(c). FractionalIdeal.count_well_defined identifies the
   signed exponent as count_v(c)-count_v(d). The adic valuation is
   exp(-count_v(c))/exp(-count_v(d)), so negative log is precisely
   that same signed integer. No positivity of the exponent is needed.
   This merges the two branches at the ordinary-class cover's exact
   input, not an absolute value or a comparison up to units.
   The two source/API hashes: Mathlib/RingTheory/DedekindDomain/
   Factorization.lean b5129c5282a75f2dd34ce3eca243dbfc1cf1e36a;
   AdicValuation.lean 7118f8af153d610ef827397c0bbf929270a5c2bd.
   FractionalIdeal/Operations.lean 4dad0a65d39b8c422fdfccf39fb9be6027ec5605
   supplies coeIdeal_span_singleton and spanSingleton_ne_zero_iff.
5. Propagate shared interface: both numerator/denominator and all
   unramified places feed one signed-count lemma. The old tower route
   stays archived; no deletion until terminal proof-body audit.

Actual verification this run: fetched pinned sources and inspected
definitions/theorem bodies (including source use of exp_sub and
valuation_of_algebraMap). command -v lean/lake both returned no path.
No new Lean compilation, reduction-engine execution, or CI result.
Candidate below isolates the two interfaces, with named premises and
axiom probes; compiler syntax/instance adaptation may still be needed.
No new mathematical premise is inserted into the desired Selmer theorem.
-/

noncomputable section
open NumberField IsDedekindDomain
open scoped nonZeroDivisors
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

/-- Signed principal divisor, including denominators. The fraction
hypotheses are supplied by IsFractionRing.div_surjective at the caller. -/
lemma run110_principal_count_fraction {R K : Type*}
    [CommRing R] [IsDomain R] [IsDedekindDomain R]
    [Field K] [Algebra R K] [IsFractionRing R K]
    (v : HeightOneSpectrum R) (c d : R) (hc : c ≠ 0) (hd : d ≠ 0) :
    FractionalIdeal.count K v
      (FractionalIdeal.spanSingleton R⁰ (algebraMap R K c / algebraMap R K d))
      = -(v.valuation K (algebraMap R K c / algebraMap R K d)).log := by
  have hc' : algebraMap R K c ≠ 0 :=
    fun h => hc ((IsFractionRing.injective R K) (by simpa using h))
  have hd' : algebraMap R K d ≠ 0 :=
    fun h => hd ((IsFractionRing.injective R K) (by simpa using h))
  have hI : FractionalIdeal.spanSingleton R⁰
      (algebraMap R K c / algebraMap R K d) ≠ 0 :=
    FractionalIdeal.spanSingleton_ne_zero_iff.mpr (div_ne_zero hc' hd')
  have hf : FractionalIdeal.spanSingleton R⁰
      (algebraMap R K c / algebraMap R K d) =
      FractionalIdeal.spanSingleton R⁰ (algebraMap R K d)⁻¹ *
      (↑(Ideal.span {c} : Ideal R) : FractionalIdeal R⁰ K) := by
    rw [FractionalIdeal.coeIdeal_span_singleton, ← map_mul, div_eq_mul_inv, mul_comm]
  rw [FractionalIdeal.count_well_defined K v hI hf, map_div₀,
    v.valuation_of_algebraMap, v.valuation_of_algebraMap,
    v.intValuation_if_neg hc, v.intValuation_if_neg hd,
    ← WithZero.exp_sub, WithZero.log_exp]
  ring

lemma run110_principal_count {R K : Type*}
    [CommRing R] [IsDomain R] [IsDedekindDomain R]
    [Field K] [Algebra R K] [IsFractionRing R K]
    (v : HeightOneSpectrum R) (a : K) (ha : a ≠ 0) :
    FractionalIdeal.count K v (FractionalIdeal.spanSingleton R⁰ a)
      = -(v.valuation K a).log := by
  obtain ⟨c, d, hd, rfl⟩ := IsFractionRing.div_surjective R a
  have hc : c ≠ 0 := by
    intro h
    simp [h] at ha
  exact run110_principal_count_fraction v c d hc
    (nonZeroDivisors.coe_ne_zero ⟨d, hd⟩)

/-- Pure exact scalar junction for the actual ordRat map. No local
ramification theory beyond the supplied integer witness. -/
lemma run110_inertia_integer_dvd {M : Type*} [AddCommGroup M]
    (ord : M →+ ℚ) (m : ℕ) (y a : M) (z n : ℤ)
    (hpow : m • y = a) (hy : ord y = n) (ha : ord a = z) :
    (m : ℤ) ∣ z := by
  have h := congrArg ord hpow
  rw [map_nsmul, hy, ha] at h
  refine ⟨n, ?_⟩
  exact_mod_cast (show (z : ℚ) = (m : ℚ) * (n : ℚ) by
    simpa [nsmul_eq_mul] using h.symm)

#check IsPlaceOver.ordRat_int_of_inertia_fixed
#check IsPlaceOver.ordRat_ofBase
#print axioms run110_principal_count_fraction
#print axioms run110_principal_count
#print axioms run110_inertia_integer_dvd

/- RESUME HERE: in the retained compact native environment, compile
these three declarations, adapting syntax only as necessary, then
instantiate run110_inertia_integer_dvd with ordRat K A,
a = DiscreteUnits.ofBase Γ Ω (.ofMul a), the SAME Kummer root y and
the two IsPlaceOver source lemmas. Check complete source premises and
axioms before transporting into finite_unramified_cocycles. Retain
original graph and all unresolved finite-cover/Kummer/restriction
interfaces. HANDOFF editor/integration/kernel/audit: this supplies
signed divisibility at each unramified place, not global Selmer
finiteness or retirement of class-field dependencies. -/
