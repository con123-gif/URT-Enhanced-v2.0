# RUN145 — C1: integral cyclotomic congruence, with explicit cofinality at the Fontaine-period caller

30 November 2026, 07:28 GMT cycle. Source-matched human proof, conditional on the named original ring and cyclotomic foundations; independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board d7df1201eefa2a71d914173a955836ee761a124a (07:12 assignment), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 134f9443b6a925068df117fb40c928f5476345c2, ledger 3e0b0ddbb33da08a50a69986d154d6db8cbe2d4e. Five lightning checkpoints consulted. This pays the congruence premise in RUN144 (e1a017721b0b18bd32d8fc0d895b223eb302e713), not a second period construction.

## Actual source and retained hypotheses
- grh-compact/src/Lib/PadicHodge/PeriodRings/BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5, 69–87: Lift.pow_p_pow_sub_mem_of_xi_dvd and Lift.mu_sq_dvd_smul_mu_sub; 96–108 exists_tPeriod uses the latter.
- PeriodRings/Ainf.lean d8c081552c611132f69033129f9a37dbd167484a, 60–93: epsPow, epsRoot, epsTilt=epsRoot^p, tau=[epsRoot]-1, mu=[epsTilt]-1, xi=sum_(i=0)^(p-1)[epsRoot]^i; Teichmuller lifts multiplicative.
- PeriodRings/ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797: 23 p_dvd_iff, 47 mem_span_pair_iff, 53 onward Witt.dvd_of_mem_of_constantCoeff_dvd, 154 constantCoeff_mu_ne_zero, 159 theta_eq_zero_iff_xi_dvd, 204 prime_p, 214–224 dvd_of_approx, 230 prime_xi.
- Lib/ClassField/Places/CyclotomicCharacter.lean 646e8d1d9697198253eed8ada1073e7996d5c939: 49 cycCharMod_spec, 96 pow_dvd_cycChar_sub_iff, 120 cycChar_eq_of_equivariant.

Work in A=A_inf=W(O^flat), before inverting p, with its original p-adic completeness/separation, prime p and prime xi (in particular both nonunits), reduction A/pA=O^flat via constantCoeff, nonzero reduction of mu, theta kernel (xi), theta(mu)=0, theta and Teichmuller equivariance, perfect tilt Frobenius automorphism and original cyclotomic character compatibility. Here g is arbitrary in G_p, chi is the image of the p-adic cyclotomic scalar, I=(p,xi), delta=mu^2. Keep all native hypotheses, including primality of xi although only nonunit status is used by the general approximation supplier. No continuity of the crystalline cocycle assumed.

## 1. Same m-level root, then exact binomial cancellation
For every m>=0 put u_m=[Frob^(-m)(epsTilt)] and a_m=the canonical natural representative of cycCharMod(C_p,p^m,g). Multiplicativity and perfectness give u_m^(p^m)=1+mu, and theta(u_m)^(p^m)=1. The original finite cyclotomic action therefore gives theta(g(u_m))=theta(u_m)^a_m, so g(u_m)-u_m^a_m belongs to (xi) by the exact kernel theorem. The mod-p^m scalar comparison gives chi-a_m in p^m A. No primitivity of theta(u_m) needs to be added, and the same m and the same g are used in both congruences.

If x-y belongs to I^r with r>=1 then x^p-y^p belongs to I^(r+1): intermediate binomial coefficients are divisible by p and the last term is in I^(pr), with pr>=r+1. Iteration gives (g(u_m))^(p^m)-(u_m^a_m)^(p^m) in I^(m+1), hence in the required I^m. This includes p=2 and m=0. Thus 1+g(mu)-(1+mu)^a_m belongs to I^m. The finite binomial expansion defines q_m=sum_(j=2)^a_m binom(a_m,j) mu^(j-2) (empty sum for a_m<2). Consequently

    g(mu)-chi*mu - mu^2*q_m
      = 1+g(mu)-(1+mu)^a_m + (a_m-chi)*mu in I^m.

The second summand belongs to p^m A, hence I^m. This is exactly the input to the native dvd_of_approx, with both prime nonunit hypotheses and p not dividing delta (by constantCoeff_mu_ne_zero and the residue domain).

## 2. Make the approximation-to-divisibility step explicit in this caller
Instead of a general radical/finitely-generated ideal argument, use the actual cyclotomic data. In A/pA write T=overline(tau)=epsRoot-1. Then

    overline(xi)=T^(p-1),   overline(mu)=T^p,
    overline(xi)^4=overline(delta)*T^(2p-4).

Indeed in characteristic p the polynomial ((1+T)^p-1)/T is T^(p-1); this is a polynomial identity, not division by an element of A. Since p>=2, the last exponent is nonnegative even at p=2. Lift the identity to xi^4 in (p,delta). In A/(delta), therefore xi^4 lies in (p), and every monomial p^i xi^j of degree i+j=4n belongs to (p^n) since i+floor(j/4)>=n. Hence the exact cofinality bound

    I^(4n) subset (p^n,delta)   for all n>=1.

This is a specialized explicit witness for the radical argument in the native dvd_of_approx; it is not a replacement of that general theorem at its other callers. Apply §1 with m=4n to y=g(mu)-chi*mu. Choose x_n with y-delta*x_n in p^n A. Comparing successive approximations gives delta*(x_(n+1)-x_n) in p^n A. Since p is prime and p does not divide delta, repeated prime cancellation gives x_(n+1)-x_n in p^n A. Thus x_n converges p-adically to x in A, and y=delta*x by separatedness. No division by mu or p inside A and no assumed mu-adic completeness of a localization. In particular

    mu^2 | g(mu)-chi(g)*mu in A_inf.

The original general dvd_of_approx can still be cited directly; this paragraph explains its closure mechanism at the exact caller with a concrete exponent, rather than hiding the divisibility limit behind an informal Taylor expansion. This discharges RUN144's integral congruence conditional on the named original ring construction and scalar equivariance. The same t and both frame callers are retained. No independent proof of all C1 or native dependency deletion.

## Manuscript-ready replacement at the existing Fontaine seam
For each m choose the same Teichmuller p^m-root u of 1+mu and the finite cyclotomic representative a modulo p^m. Then theta(g u)=theta(u)^a, so g u-u^a lies in (xi). Raising to p^m improves I=(p,xi)-divisibility by at least m; subtract the binomial linear term and use a-chi in p^m A to obtain g(mu)-chi mu in (mu^2)+I^m. Modulo p, writing T=epsRoot-1 gives xi=T^(p-1) and mu=T^p, hence xi^4 belongs to (p,mu^2) in A. It follows I^(4n) is contained in (p^n,mu^2). The p-adic approximating quotients are compatible modulo p^n by primality of p and nonvanishing of mu mod p; completeness yields an integral quotient. This proves the required congruence without a new logarithm, retaining the original theta, Witt, cyclotomic and completeness foundations.

## Dynamic navigation and actual verification
Rejected a formal p-adic binomial power of 1+mu without its convergence hypotheses; instead select the native finite roots. After matching theta and scalar reductions, resistance drops to one binomial lift, then to closure of the single ideal (mu^2). General radical containment is available in the source; recompute using the actual residue identity to obtain the explicit 4n bound and a Cauchy quotient, avoiding a general ideal-topology detour in this human caller. Merge only the identical g,m,A context. Do not remove general dvd_of_approx: PeriodMatrixBasis.lean and ThetaKernel.lean use it elsewhere. No O(N) proof-discovery claim. No new Lean body, no native lean executable present, no rh_scan/prune/reduce/auto/frontier run or dispatch, no native source reduction.

The following finite exact regression was executed locally in Python; 11 primes and 20,300 monomial comparisons passed. It checks algebra only, not p-adic completeness or the Lean theorem:
```python
from math import comb
for p in (2,3,5,7,11,13,17,19,23,29,31):
    xi=[comb(p,i+1)%p for i in range(p)]
    assert xi==[0]*(p-1)+[1]
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]=(c[i+j]+x*y)%p
        return c
    mu=[0]+xi
    assert mul(mul(xi,xi),mul(xi,xi))==[0]*(2*p-4)+mul(mu,mu)
count=0
for n in range(1,101):
    for i in range(4*n+1):
        j=4*n-i
        assert i+j//4>=n
        count+=1
assert count==20300
```

Direct GitHub job-list reads: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342), all nine completed/success. These are old accepted receipts, not a new replay. Manager 07:12 checkpoint: A1–C3 OPEN, D/E conditional, 7551-word conditional draft at recorded snapshot, independent ten-page proof not achieved, zero verified subtraction. No new native claim.

RESUME HERE: at the same C1 period seam, trace ThetaKernel.lean 91–105 and 131–163, specifically theta_eq_zero_iff_dvd_of_untilt_dvd, untilt_constantCoeff_xi_dvd_p and theta_xi; discharge the exact generator-of-theta-kernel supplier or isolate the first unpaid untilt/primitive residue identity. Do not repeat the congruence or reopen period construction. HANDOFF manager/editor/audit: one scoped paragraph above; preserve all ring foundations and the native general approximation lemma pending caller-level replay and terminal audit.
