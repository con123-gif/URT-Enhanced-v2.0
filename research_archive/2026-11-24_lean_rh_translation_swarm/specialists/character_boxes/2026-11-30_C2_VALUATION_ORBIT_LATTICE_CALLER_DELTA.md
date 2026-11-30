# C2 — valuation-ring orbit lattices, one common maximum and scalar

30 November 2026, 07:40 cycle. Scoped human derivation of existing supplier, not a new native body or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager 07:12 board d7df1201eefa2a71d914173a955836ee761a124a; spine 134f9443b6a925068df117fb40c928f5476345c2. Read current mission, ledger, spine, manager and prior conjugation-span delta, five linked lightning checkpoints.

## Source gate and exact interface

Correct path (manager's ComplexTheta path returned 404): Lib/Shimura/GoodReduction/ThetaOrthogonality.lean, blob 759f783ca424063e815a89a9626fed7be4eba028, 209–250; declaration IsAppellHumbert.exists_proportional_orbit_lattice. Direct pinned caller ComplexComparison.lean (ThetaGroup), blob c793a64ee6c2dfc39e5d47f28dc611056a1b1aad, 69–92: exists_sections_of_translation_stable, using the SAME scalar for all sections and all stable modules, including the orbit-vanishing submodule. Another direct pinned caller ThetaNormality/NormalGeneration.lean, blob 90c68d7979dae05f271a4421aa6f90a72176adfc, 142–154: HasGoodReduction.exists_smul_thetaNorm_eq. Actual source chain via mem_of_mem_normBall, normBall_pow, normBall_pow_pow, ThetaModuli/ThetaTorus.formSpan_eq_normBall to RiemannRelation.lean 131–138 (blob 37fdb825dc9315adc224ca4bda0deac6cf128eb9), isCutOutAt_reduction; code search also identifies its use in UniversalFamily and FamilyFromPoints. ComplexComparison is called by Extension/ArcExtension.lean 29–40 (26b4e18b5b6ca8cc1c1b9b2b10883bd921e64e8f) and ThetaGroup/RigidFibres.lean 71–73 (14bbae52b66264c378408640299431ed179755ca). These are source call edges, not a freshly authenticated terminal bit. Manager assigned this C2 supplier; exact RUN132 terminal membership not independently read here. Hold editorial integration pending that gate.

Let O be a valuation domain with fraction field C, B positive, L the original full lattice, A=B.dualLattice, H its theta space with original multiplier chi. Let N in positive integers be a unit in O and NA⊂L. Keep finite families f_i and g_j with a specified nonzero member each. Keep all c(a)c(-a) in O^×, not c(a) individually. Let M be any O-submodule of the original ambient functions stable under all c(a)U_a for a in A. Claim: there is one gamma in C^×, chosen independently of M, such that all g_j belong to M iff all gamma f_i belong to M.

## Manuscript-ready derivation (conditional on existing Frobenius and Schur supplier)

Choose z with the specified f_i(z) nonzero. Put G=A/L, K=|G|, h=dim H; choose one representative a_r per coset (same representatives for both families). Frobenius gives h²=K>0. Since G has exponent dividing N, elementary finite abelian group decomposition gives K|N^d for some finite d; hence K is a unit in O. No division by h in the argument.

For any family F with some nonzero F_j define u_{j,r}=c(-a_r)(U_{-a_r}F_j)(z). They cannot all vanish: if they did, c(-a_r) nonzero and Schur orthogonality with the fixed f_i (nonzero at z) would imply K f_i(z) F_j(w)=0 for all w,j. This is impossible. Select q_F=u_{j0,r0} of maximal valuation SIZE (minimum additive order); the valuation-ring total divisibility property gives u_{j,r}/q_F in O simultaneously for all j,r. This uses finiteness of the families and the SAME z, no discreteness or completeness of O.

For any x in H such that c(a_r)U_{a_r}(q_F x) belongs to M for all r, apply the earlier exact orthogonality identity at z,w. As an identity of functions of w:

    K x(z) F_j = h sum_r [(u_{j,r}/q_F)/(c(a_r)c(-a_r))] c(a_r) U_{a_r}(q_F x).

Every bracket lies in O, hence x(z)F_j belongs to M, dividing only by the unit K. This is precisely the reusable local implication in native lines 236–246; no new choice for j or M.

Write q=q_f, p=q_g, and let A_r=c(-a_r)U_{-a_r}. Choose maximizers (i0,r0),(j0,s0). Set gamma=p/q. If all g_j are in M, then q x=A_{s0}g_{j0} is in M for x=A_{s0}g_{j0}/q. Stability gives the premise of the f-family implication, hence x(z) f_i=gamma f_i belongs to M. Conversely if all gamma f_i are in M, set x=A_{r0}(gamma f_{i0})/p. Now p x belongs to M and x(z)=gamma q/p=1. The g-family implication yields all g_j in M. These are the two exact directions of lines 247–250. Equivalently the stable orbit spans are homothetic; do not weaken the assertion to a scalar depending on M.

Actual callers: ComplexComparison uses the same gamma both for the prescribed module of sections and for the orbit-vanishing submodule, so the universal M quantifier is essential. NormalGeneration uses it both in the norm balls and in the intersection of translated preimages of M, so no weakening to a single module or independent coordinate rescaling. Preserve good reduction, same theta data and all caller guards.

## Adaptive route and negative control

Initially considered using arbitrary endomorphism span to pick coefficients: this leaves an unbounded denominator integrality obligation. Move to exact Schur sum and recompute: only the unit K and common maximum remain, both discharged by existing exponent and valuation hypotheses. The forward direction reuses the same local implication; reverse changes family but shares z and representatives, and x(z)=1 removes any second scalar. Rejected division by h or assuming each c(a) integral. No new native lemma, graph cut, or general O(N) discovery claim.

N unit cannot simply be dropped: in the rational 2-dimensional Weyl model over Z_(2), X swaps coordinates, Z changes the second sign, c=1, f=(1,0), g=(1,1). The orbit spans are O² and {(x,y):x-y in 2O}; the latter is stable, contains g, and cannot be a scalar multiple of O². Indeed containment of gamma f in the parity lattice forces gamma in 2O; M=2O² then contains gamma f but not g. This model concerns the finite operator interface, not a counterexample to the original theorem or RH.

## Reproducible exact model regression (executed locally)

The following uses rational Weyl operators with inverse on the chosen negative lift, including nonunit individual c values whose products are units. It checks the displayed integral coefficient identity, not the upstream complex theta construction or Lean kernel.

```python
from fractions import Fraction as F
from itertools import product
G=list(product(range(2),repeat=2))
def U(r,x):
 a,b=r; y=(x[0],(-1)**b*x[1]); return y[::-1] if a else y
def V(r,x):
 a,b=r; y=x[::-1] if a else x; return (y[0],(-1)**b*y[1])
def mul(c,x):return tuple(c*t for t in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def val(x,p):
 if not x:return 10**9
 n,d=abs(x.numerator),x.denominator; v=0
 while n%p==0:n//=p;v+=1
 while d%p==0:d//=p;v-=1
 return v
vec=[tuple(map(F,x)) for x in product(range(-2,3),repeat=2)]
count=integral=0
for p in (3,5,7):
 c=[F(p)**e for e in (-2,-1,1,2)]
 cm=[(-1)**i/c[i] for i in range(4)]
 for g in vec:
  if g==(0,0):continue
  for z in (0,1):
   u=[cm[i]*V(r,g)[z] for i,r in enumerate(G)]
   q=min(u,key=lambda x:val(x,p)); assert q
   for x in vec:
    total=(F(0),F(0))
    for i,r in enumerate(G):
     coeff=(u[i]/q)/(c[i]*cm[i])
     assert val(coeff,p)>=0;integral+=1
     total=add(total,mul(coeff,mul(c[i],U(r,mul(q,x)))))
    assert mul(2,total)==mul(4*x[z],g);count+=1
print('exact reconstruction identities',count,'integral coefficients',integral)
assert all((U(r,(1,1))[0]-U(r,(1,1))[1])%2==0 for r in G)
assert {U(r,(1,0)) for r in G}>={(1,0),(0,1)}
print('nonunit exponent counterexample verified (parity invariant and basis orbit)')
```

Actual output: exact reconstruction identities 3600 integral coefficients 14400; nonunit exponent counterexample verified (parity invariant and basis orbit). The symbolic proof above supplies arbitrary families; model loops use a single vector per family (not a test of all family quantifiers).

RUN109 46167991747 and RUN132 46292558378 job lists reread: pick/run/record all completed success (6/6). Prior baseline only. No lean executable in local environment, no rh_prune/rh_scan/rh_reduce/rh_auto/frontier executed, no new CI or dependency retirement, zero verified subtraction inherited. Existing native statement retained. Prepared source-native audit command for authorized pinned environment: import Lib.Shimura.GoodReduction.ThetaOrthogonality; #check IsAppellHumbert.exists_proportional_orbit_lattice; #print axioms IsAppellHumbert.exists_proportional_orbit_lattice. These commands are unexecuted; they audit existing declaration, not verify the new exposition.

RESUME HERE: obtain exact declaration terminal mask and caller roles for IsAppellHumbert.exists_proportional_orbit_lattice from authenticated RUN132 artifact 15323328748, before editorial intake; if live, review ComplexComparison 79–92's transport to the same orbit-vanishing module, not another Frobenius variant. HANDOFF TO manager/kernel/editor/audit. No protected or canonical files modified.
