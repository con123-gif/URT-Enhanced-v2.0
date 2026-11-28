import Lib.ClassField.GreenbergWiles.SelmerBasic
import Mathlib.NumberTheory.NumberField.Discriminant.Different
import Lean

/-!
# RUN112 Galois — trace-dual bound replaces local different calculation
28 November 2026. Human derivation, exact executed arithmetic regression,
source-matched Lean primitive PREPARED, not compiled. Credit Alpöge,
Sernau, Anthropic collaborators and Claude for original source.

Compact pin lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e. Live spine, all five URT
checkpoints, AGENTS, SWARM_PROTOCOL, HANDOFF_QUEUE and expansion
read; latest lane directory checked, RUN111 d8f75e418988effd40c4f1e14c61e991f1987d5a
is predecessor. Baseline 46167991747 job steps fetched: pick, native
endpoint and record each completed success. Preserve original graph;
latest integration ledger records 46180107827 accepted terminal
transports, no deep A/B/C retirement. Do not duplicate that replay.

## Dynamic local alternatives
Actual target remains selmerZ1.finite_unramified_cocycles in
grh-compact/src/Lib/ClassField/GreenbergWiles/SelmerBasic.lean,
5d8e27cabe1e4c5c486f7acdfc939499d0b0564e. Its original proof uses
idele and local cocycle finiteness. RUN111 affine action establishes
a uniformly bounded family of Galois extensions L_c/K, all
unramified outside a fixed finite T. Remaining native obstruction:
uniform discriminant bound before applying Mathlib Hermite.

A: try native local Eisenstein derivative bound. Pinned
Mathlib/RingTheory/DedekindDomain/Different.lean
8a1ac338950f35554fcbb3690b5f866e4a495c36 has the derivative membership
theorem but the sought upper bound was not located. This route also
needs local monogeneity, unramified subextension, completion and
different comparison. Backtrack, retain as classical alternative.

B: absolute Galois closure would let one average all primes over a
rational prime, but adds normal closure, factorial degree and
compositum ramification obligations. Recompute after recognizing that
the RUN111 affine kernel is ALREADY normal over K; use relative
Galois invariance directly. No normal closure or local completion.

C: the same pinned Different.lean exposes coeIdeal_differentIdeal,
differentialIdeal_le_iff, FractionalIdeal.mem_dual. The trace-dual
definition alone gives the following uniform bound, then the exact
relative discriminant identity feeds the existing Hermite theorem.
This branch has fewer remaining native interfaces than A; no
assumption of globally optimal proof discovery. RUN108–110 remain
valid candidate routes. Merge only at exact Selmer target with same
K,V,S; do not remove any existing declaration or graph path.

## Human derivation: one ideal divisibility

Let L/K be finite Galois of degree n>0, A=O_K, B=O_L, and
D=D_{L/K} the nonzero relative different ideal. For any nonzero
prime ideal p of A, all primes P of B above p have the same
ramification index e and same different exponent d. The latter
follows because the Galois action preserves trace, hence D and the
prime exponents; transitivity on primes above p gives equality.

Set k=floor(d/e). Unique factorization of ideals gives
D ⊆ p^k B: at primes above p the right-hand exponents are ek<=d,
and at all others they are zero. Inverting fractional ideals gives
p^(-k)B ⊆ D^(-1), the trace dual of B. For every x in p^(-k)
(viewed in K), x is in that trace dual, so evaluating against 1:
                 Tr_{L/K}(x*1) = n*x ∈ A.
Thus (n) p^(-k) ⊆ A, or equivalently (n) ⊆ p^k.
It follows that k<=v_p(n) and d<e*(1+v_p(n)).
No unramified-subfield construction, uniformizer, derivative,
ramification-filtration sum or local reciprocity is needed.
This proof is relative and allows n divisible by residue
characteristic. It does not presume tameness.

If L/K is unramified outside T, d=0 outside T, hence
        D_{L/K} divides ((n) product_{p in T} p) B.
Let q be the product of DISTINCT rational primes below T (q=1 if
empty). Each p in T divides qA, and their product divides qA.
Consequently the following deliberately weaker principal bound holds:
                   D_{L/K} divides (n*q) B.
By absolute ideal norms, |disc L| divides
|disc K|^n (n*q)^[L:Q]. In particular if n<=M, the common bound
       |disc L| <= (|disc K|*(M*q)^[K:Q])^M
is independent of the individual cocycle. Here M>=1 integer;
disc K nonzero, q>=1. This follows from the relative different norm
identity and multiplicativity of ideal norm, not from a presumed
monotonic divisibility of n into M. The bound is sufficient for
Hermite finiteness in the fixed ambient algebraic closure, with
restriction of scalars from K to Q. Combining with RUN111 finite
affine quotient gives the original Selmer finiteness claim under
classical number-field results, not merely scalar cohomology.

This route avoids RUN111's Eisenstein/different estimate and its
logarithmic cutoff. The Galois condition is used exactly for common
e,d across primes. The trace argument itself needs no Galois premise.
All field and ramification conditions from RUN111 retained; no RH
assumption. This is a source-matched human replacement, not a
kernel-verified original-statement bridge.

## Pinned native interfaces
Different.lean 8a1ac338950f35554fcbb3690b5f866e4a495c36:
- coeIdeal_differentIdeal = inverse of FractionalIdeal.dual A K 1.
- differentialIdeal_le_iff (I != bot) turns ideal inclusion into
  trace of inverse fractional ideal mapping into scalar submodule 1.
- Submodule.mem_traceDual, FractionalIdeal.mem_dual evaluate trace.
Trace/Defs.lean 05e3ba286c7d35e68ddba5378661976324804aef:
- Algebra.trace_algebraMap returns finrank K L • x.
Discriminant/Different.lean cff57534c75dcc2e20a85edf32b5c5dde8b8c79c:
- NumberField.natAbs_discr_eq_absNorm_differentIdeal_mul_natAbs_discr_pow
- NumberField.not_dvd_discr_iff_isUnramifiedIn
Discriminant/Basic.lean 38c2a61ae3ac659097dc4b137c80f3b3f9d4096e:
- NumberField.finite_of_discr_bdd: finite subset of the subtype
  {F : IntermediateField Q A // FiniteDimensional Q F}.
These are inspected exact pinned sources, not compiled new declarations.
The remaining formal work is Galois invariance of the different,
prime-factor exponent conversion, extension/inversion of base
fractional ideals and the actual inertia/fixed-field transport.

## Actual arithmetic regression (Python 3, SymPy 1.14.0)
147 field presentations: cyclotomic m=1..60, and quadratic squarefree
d in [-70,70] excluding 0,1. Some fields repeat. 31230 trace-matrix
entries, 252 ramified prime comparisons, two negative controls.
No assertion failures. Uses exact integral power basis in cyclotomic
fields, trace via Ramanujan sums, and standard integral quadratic basis.
Checks determinant against classical discriminant, trace ideal gcd,
floor(v_p(disc)/n) = v_p(trace ideal) in these Galois fields,
trace ideal divides n, and disc divides (n*q)^n. Not a test of the
actual Selmer fields or the relative degree bound in all fields.
Reproduce locally:
from sympy import Matrix, factorint, totient, mobius
from math import gcd, prod
from functools import reduce
def vp(a,p):
    assert a
    a=abs(a); k=0
    while a%p==0: k+=1; a//=p
    return k
def ram(m,j):
    g=gcd(m,j); q=m//g
    return int(mobius(q)*totient(m)/totient(q))
def check(T,expected):
    n=T.rows; disc=abs(int(T.det(method='domain-ge'))); assert disc==expected
    trace_ideal=reduce(gcd,(int(T[0,i]) for i in range(n)),0)
    assert n%trace_ideal==0
    P=list(factorint(disc)); q=prod(P)
    assert (n*q)**n%disc==0
    for p in P:
        assert vp(trace_ideal,p)==vp(disc,p)//n
        assert vp(disc,p)<n*(1+vp(n,p))
    return len(P),n*n
fields=prime_checks=entries=0
for m in range(1,61):
    n=int(totient(m)); T=Matrix(n,n,lambda i,j:ram(m,i+j))
    d=m**n//prod(p**(n//(p-1)) for p in factorint(m))
    a,b=check(T,d); fields+=1; prime_checks+=a; entries+=b
for d in range(-70,71):
    if d in (0,1) or any(k>1 for k in factorint(abs(d)).values()): continue
    if d%4==1:
        T=Matrix([[2,1],[1,(d+1)//2]]); D=abs(d)
    else:
        T=Matrix([[2,0],[0,2*d]]); D=4*abs(d)
    a,b=check(T,D); fields+=1; prime_checks+=a; entries+=b
assert vp(5,5)>2*vp(2,5) # missing +1 is false
assert 2**2 % 5 != 0 # missing ramification support is false
print(dict(field_presentations=fields,ramified_prime_checks=prime_checks,
           trace_matrix_entries=entries,negative_controls=2,failures=0))
Actual output {'field_presentations': 147, 'ramified_prime_checks': 252,
'trace_matrix_entries': 31230, 'negative_controls': 2, 'failures': 0}.
Local command -v lean / lake gave no paths. No native replay,
rh_scan/prune/reduce/auto/frontier execution or terminal graph deletion
this turn. No claimed O(N) discovery, runtime acceleration, or RH closure.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open nonZeroDivisors

namespace RHGaloisRun112

/-- Core trace evaluation; no Galois or arithmetic assumptions needed
beyond the named trace-dual membership. -/
lemma scalar_trace_integral_of_traceDual
    {A K B L : Type*} [CommRing A] [Field K] [CommRing B] [Field L]
    [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
    [IsScalarTower A K L] [IsScalarTower A B L]
    (x : K)
    (hx : algebraMap K L x ∈
      Submodule.traceDual A K (1 : Submodule B L)) :
    Module.finrank K L • x ∈ (algebraMap A K).range := by
  have ht := (Submodule.mem_traceDual.mp hx) (1 : L) (by simp)
  simpa only [Algebra.traceForm_apply, mul_one, Algebra.trace_algebraMap] using ht

/-- At the exact pinned different API: any base-field scalar in the
inverse of an ideal containing the different has integral degree multiple.
Base fractional ideal extension membership is the remaining input. -/
lemma scalar_trace_integral_of_different_le
    {A K B L : Type*} [CommRing A] [Field K] [CommRing B] [Field L]
    [Algebra A K] [Algebra B L] [Algebra A B] [Algebra K L] [Algebra A L]
    [IsScalarTower A K L] [IsScalarTower A B L]
    [IsDomain A] [IsFractionRing A K] [FiniteDimensional K L]
    [Algebra.IsSeparable K L] [IsIntegralClosure B A L]
    [IsIntegrallyClosed A] [IsDedekindDomain B] [IsTorsionFree A B]
    [IsFractionRing B L]
    (I : Ideal B) (hI : I ≠ ⊥) (hle : differentIdeal A B ≤ I)
    (x : K)
    (hx : algebraMap K L x ∈
      ((I : FractionalIdeal B⁰ L)⁻¹ : Submodule B L)) :
    Module.finrank K L • x ∈ (algebraMap A K).range := by
  have ht := (differentialIdeal_le_iff (A := A) (K := K)
    (L := L) hI).mp hle
  have hx' : Algebra.trace K L (algebraMap K L x) ∈ (1 : Submodule A K) := by
    apply ht
    exact ⟨algebraMap K L x, hx, rfl⟩
  simpa only [Submodule.mem_one, Algebra.trace_algebraMap] using hx'

end RHGaloisRun112

#check selmerZ1.finite_unramified_cocycles
#check coeIdeal_differentIdeal
#check differentialIdeal_le_iff
#check NumberField.natAbs_discr_eq_absNorm_differentIdeal_mul_natAbs_discr_pow
#check NumberField.finite_of_discr_bdd
#print axioms RHGaloisRun112.scalar_trace_integral_of_traceDual
#print axioms RHGaloisRun112.scalar_trace_integral_of_different_le

open Lean in
run_cmd do
  for n in #[``RHGaloisRun112.scalar_trace_integral_of_traceDual,
      ``RHGaloisRun112.scalar_trace_integral_of_different_le] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN112 unexpected axiom {n}"
  logInfo "RUN112_TRACE_DUAL_GUARDS_OK"

/- RESUME HERE: in the retained authenticated compact workspace,
compile RUN111 and RUN112 together without a cold build:
lake env lean RUN112_COMPACT_TRACE_DUAL_HERMITE.lean
(after staging the file in the workspace). Check exact axiom receipts;
then use FractionalIdeal.extendedHom/map_inv to supply the missing
base fractional ideal membership for I=p^k B. Native Galois
invariance and prime-exponent transport remain open. Handoff to
kernel/editor/integration; use this shorter classical bound for
human C1 if independently audited, not as a replacement for the
entire Selmer construction. No global dependency retirement before
original-statement replacement and constructor-inclusive endpoint audit.
-/
