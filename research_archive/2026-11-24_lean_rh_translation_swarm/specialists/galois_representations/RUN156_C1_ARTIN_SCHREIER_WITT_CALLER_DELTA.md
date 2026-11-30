# RUN156 — C1 Artin–Schreier–Witt at the actual crystalline caller

30 November 2026, manager 18:12 GMT cycle. Source-matched human reconstruction, pending independent audit; no native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; this is standard period-ring mathematics, not a new RH discovery.

Read latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five linked checkpoints, manager board 2dd926a74030e80c29fe089c814dcde3042e3ddf, spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4, ledger 310ffc08b1c547e8d75a1e5062b775535905c870, AGENTS and swarm protocols. Follow distinct Galois assignment, not height/comparison work of other lanes.

Exact compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
- Lib/PadicHodge/PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797, 21–42, 61, 209–210: residue lifting and exact Artin–Schreier–Witt theorem.
- Lib/PadicHodge/PeriodRings/Ainf.lean d8c081552c611132f69033129f9a37dbd167484a, 26–32, 98–115: perfect tilt, absolute integral closedness.
- Lib/PadicHodge/PeriodRings/CpIntegers.lean 5bdf800142b60f2e172f68769707df7dd3bae965: OC valuation ring and IsAIC instance.
- Lib/General/Algebra/SuccessiveApprox.lean 1bcb1c8715abfd85113cc5a689fa53efeb9398ac: mem_range_of_approx.
- Lib/PadicHodge/PeriodRings/BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 209–222, specifically 216: supplier e.exists_frobEnd_sub_xi_pow_mul_eq m.
- RUN155_C1_CRYSTALLINE_LOCALIZATION_FUNDAMENTAL_SEQUENCE_DELTA.md blob 3047512f456fd6def1ed26adc7c557c5b646d519: retain its exact caller and denominators; no repeat.

## 1. Pay the tilt root premise, without assuming the tilt is a field

Let O be the valuation ring of the algebraically closed complete field C_p and A=O/pO. A is a nonzero characteristic-p ring, not necessarily reduced. Divisibility is total in A, inherited from O. Frobenius on A is onto (take a p-th root of a lift in the algebraically closed field; its valuation is nonnegative). Every monic polynomial splits over A: lift the polynomial monically to O, split over C_p and use integrality of the roots over the integrally closed valuation ring O; reduce the factors. Let R=lim_{Frob} A=OFlat. Its perfect-ring structure is retained.

For monic F in R[T] of positive degree d, let F_j be its j-th coordinate polynomial in A[T]. Frobenius of coefficients takes F_{j+1} to F_j. Choose a root r_0 of F_0. Given r_j, choose w in A with w^p=r_j and factor F_{j+1}=product_{i=1}^d(T-u_i). Then F_{j+1}(w)^p=F_j(r_j)=0. Total divisibility lets us choose r_{j+1}=u_i so that every (w-u_l) divides (w-u_i). Multiplying yields F_{j+1}(w) | (w-r_{j+1})^d, and thus

    (r_{j+1}^p-r_j)^d = 0.

For fixed i, the elements r_j^{p^{j-i}} (j>=i) are therefore equal at successive steps whenever p^{j-i}>=d. Define b_i to be this eventual constant, not an arbitrary compatible root chosen by fiat. Then b_{i+1}^p=b_i by taking the same sufficiently large j; also F_i(b_i)=0 by coefficient compatibility. Thus b=(b_i) belongs to R and F(b)=0. This reconstructs the nearest-factor and stabilized-coordinate argument of Ainf 100–115; it works in the nonreduced quotient and uses no inverse of a derivative. For the actual polynomial of degree d=p, one may take b_i=r_{i+1}^p, since p>=d. No extra arithmetic scaling in the Witt equation. Retain O's algebraically closed fraction field and valuation ring properties, quotient Frobenius surjectivity, and R's perfectness.

## 2. Exact additive lift for every s,a in W(R)

Write S=W(R)=Ainf; use the original perfect-characteristic-p Witt facts S/pS=R via constantCoeff, p-adic completeness and separation, Frobenius phi reduces to z->z^p, fixes p, and is additive. For arbitrary s,a in S define the additive map L_s(c)=phi(c)-s*c. It satisfies L_s(p^m c)=p^m L_s(c). Its reduction is z^p-s_0 z, s_0=constantCoeff(s). For any e_0 in R, section 1 gives a root of the monic degree-p polynomial T^p-s_0 T-e_0. In particular the reduced additive map is surjective.

Start c_0=0. If a-L_s(c_m)=p^m e_m for some e_m in S, choose z_m in R solving z_m^p-s_0 z_m=constantCoeff(e_m). Put c_{m+1}=c_m+p^m[z_m], where brackets denote the Teichmuller lift. Then the exact residual is

    a-L_s(c_{m+1}) = p^m(e_m-L_s([z_m])) in p^{m+1}S.

The correction is in p^m S. Thus c_m converges to c; L_s is p-adically continuous by its p-linearity, and separation forces L_s(c)=a. This is the concrete version of ThetaKernel 30–42 and its mem_range_of_approx call. Neither injectivity nor invertibility of L_s is required; no division by s, derivative, p in S, or xi. The choice of residual quotient e_m is justified by ideal membership, not by inverting p. Apply with s=xi^n, a=x, and frobEnd=phi (ThetaKernel 61). Then

    for every n>=0 and x in Ainf, there exists c in Ainf with phi(c)-xi^n*c=x.

For n=0 the reduction is T^p-T-e_0, solved by the same monic-root premise. For p=2, degree and compatibility arguments are unchanged. In particular no additional assumption that s_0 is a unit, or that a nonzero derivative is invertible, is needed.

## 3. Manuscript-ready replacement at RUN155's existing crystalline receiver

In Ainf=W(OFlat), solve phi(c)-xi^m c=e integrally: the reduction modulo p is the monic degree-p equation z^p-(xi^m)_0 z=e_0 over the absolutely integrally closed perfect tilt. The tilt root theorem follows by factoring each coordinate polynomial over O_C/p and selecting successive roots with (r_{j+1}^p-r_j)^p=0 by total divisibility; r_{j+1}^p gives the stabilized compatible root coordinates. Lift a residue solution by p^j times its Teichmuller representative to improve the residual from p^j to p^{j+1}; completeness and separation give the exact equation. This includes m=0 and p=2. Feed this same c into BdR 216 and RUN155's common-denominator witness; no extra scalar, no new period-ring construction, and no Frobenius on BdR. Preserve the other independent contraction equation in Amax and every retained localization and approximation premise.

## 4. Adaptive selection and evidence

Initial branches: direct geometric inversion of 1-Frobenius or s-phi rejected (no contracting coefficient for n=0); ordinary derivative Hensel in the tilt rejected (s_0 need not be a unit). Select additive lifting after reducing to a monic polynomial. Recompute: only a residue root is missing, so use the existing quotient factorization and total divisibility instead of developing general tilting equivalence. Once the nilpotent bound is found, choose the stabilized adjacent coordinate at degree p; no arbitrary coherent-choice axiom. Merge both n=0 and n>0 only at the same monic-root state; retain exact quantifiers. Then residual recurrence gives the original witness without reopening RUN155. These are local context-dependent mathematical deductions, not a run of the full native graph engine or an O(N) proof-search guarantee.

Executed Python finite regression below, local file SHA256 23c52f096aba91c7d0541c327372234efa6c101bcbd4becf1699e864ee009e72 (the actual file also imported itertools.product, unused). Output:
    nearest-factor cases 12000 eligible stabilization cases 7200
    integer Witt digit steps 2810 finite-field n=0 obstructions 3

Tests concern exact truncated-polynomial valuation models and W(F_p)=Z_p reductions only, not C_p or its tilt, nor arbitrary Witt-vector surjectivity. The finite-field negative controls show that perfectness alone does NOT suffice for n=0. Reproduce:

```python
from random import Random
from itertools import product
rng=Random(156)
checks=eligible=0
for p,L in [(2,5),(3,5),(5,5)]:
    def add(a,b): return tuple((x+y)%p for x,y in zip(a,b))
    def sub(a,b): return tuple((x-y)%p for x,y in zip(a,b))
    def mul(a,b): return tuple(sum(a[j]*b[i-j] for j in range(i+1))%p for i in range(L))
    z=(0,)*L; one=(1,)+(0,)*(L-1)
    def power(a,n):
        r=one
        for _ in range(n): r=mul(r,a)
        return r
    def val(a): return next((i for i,x in enumerate(a) if x),L)
    def rand(): return tuple(rng.randrange(p) for _ in range(L))
    for _ in range(4000):
        w=rand(); d=p
        roots=[rand() for _ in range(d)]
        # Half of cases include a nilpotent perturbation, not necessarily zero.
        if _%2==0:
            roots[0]=add(w,(0,)+tuple(rng.randrange(p) for _ in range(L-1)))
        ds=[sub(w,r) for r in roots]; i=max(range(d),key=lambda i:val(ds[i]))
        f=one
        for a in ds: f=mul(f,a)
        assert val(power(ds[i],d))>=val(f)
        if power(f,p)==z:
            assert power(sub(power(roots[i],p),power(w,p)),d)==z
            eligible+=1
        checks+=1
print('nearest-factor cases',checks,'eligible stabilization cases',eligible)
lifts=0
for p in (2,3,5):
    for s in range(p*p):
        if (1-s)%p==0: continue
        for x in range(p*p):
            y=0
            for m in range(5):
                r=x-(1-s)*y
                assert r%p**m==0
                b=(r//p**m)*pow(1-s,-1,p)%p
                y+=p**m*b
                assert (x-(1-s)*y)%p**(m+1)==0
                lifts+=1
    assert all((a**p-a-1)%p!=0 for a in range(p))
print('integer Witt digit steps',lifts,'finite-field n=0 obstructions',3)
```

Native smoke check, prepared not executed, in pinned workspace (no additional module in selected route):
```lean
import Lib.PadicHodge.PeriodRings.ThetaKernel
#check Ainf.exists_frobEnd_sub_xi_pow_mul_eq
#print axioms Ainf.exists_frobEnd_sub_xi_pow_mul_eq
#print axioms Witt.artin_schreier_witt
#print axioms OFlat.isAIC
```

Direct job lists rechecked runs 46167991747, 46232195227, 46292558378, 46437806433, each pick/run/record completed success (12/12 historical jobs; not this proof replay). Neither lean nor lake available locally; no rh_scan/rh_prune/rh_reduce/rh_auto/rh_auto_frontier execution, no new native dispatch, no new reachability/axiom result, no retirement. Current canonical spine readback 10413 whitespace words. Manager reports verified net native subtraction zero, original 76149 / matched 76144 code lines under stated accounting, not a proved source reduction. Human C1 and RH assembly remain OPEN. Keep all premises and original graph/evidence. Scope is actual manager-assigned caller, not an independent new RH proof.

RESUME HERE: after the next manager intake, check independent audit of this exact supplier and connect accepted delta once into the existing C1 fundamental sequence paragraph; if assigned a further period-ring frontier, first check whether BdR.lean 35–58 (WittCFlat.eventually_smul_sub_mem) has already been paid. No duplicate derivation or competing manuscript.

HANDOFF TO: manager, editor and independent formal audit.