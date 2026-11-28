# RUN105 — one uniform full-frame fixer kernel for the averaged B3 moment

28 November 2026. SOURCE-MATCHED human conditional reduction; exact finite rational regression executed locally; no native Lean replay. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7 / 4cf51182430d4eb527a76c329ef1269d7fe6dc34 / 579ecc1cafdb28eae7d1c97565700c571dfa7484. Read AGENTS, SWARM, HANDOFF, EXPANSION, continuity, RUN104 and preceding averaged/calibration notes, peer depth-discounted recursion, relaxed moment endgame and Landau RUN105 restricted join. This is a separate mathematical simplification of the averaged route, not a replay or duplication of that six-caller join.

## 1. Exact source and previous obstruction

New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6, card_mul_sum_det_le; New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, sum_le_of_positive_type and energy_fixingSet_le; New/Filling/CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18, vectorFixer and fixingSet; New/Filling/FixedLines.lean a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9; FiniteSystem.lean 1c169e04852f767f1d1a0140448d902c16dd04e7; GlobalSieve.lean 0ad01a3eec4c5dcd2a51bb1d9773f7834970e372; Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727. Original averaged reduction 079c45753d32f62a7417b78fbf69f3715ebfbbf5 retains an order-dependent mixture indexed by all nonzero vectors at every minor order l. We can remove that order dependence from the arithmetic family, at no extra cost in the previously used crude upper bound for its coefficient.

Let q=levelPrime 0, n=rho+1, r=k+2rho+1, f=number of chosen places above q0, b>=1000. Keep native admissibility, WeilData, frame and group representations, all-subsets energy domination and nonnegative positive type. For a chosen place w and order l=1,...,n, use the actual matrices A_b^l of Moments: frameImage(cond b splitGram 1) times the corresponding inclMatrix. They are nested: A_b^l=A_b^n I_l where I_l pads a vector with zeros through the same ordered frame. This follows from the coordinate definition of the frame inclusion, not from independence of place actions. The native proof's conversion of the two fixers to vectorFixer is retained, including the inverse-adjoint side.

## 2. Replace every order-dependent distribution by one full-frame distribution

For a nonnegative positive-type mass T on the finite native group, M=sum_s T(s). Let F_b^l(v) be its mass on the fixer of A_b^l v under the actual representation on side b. For each w put
    p_w(s) = [sum_{b=0,1} sum_{v in F_q^n, v!=0} 1_{Fix(w,b,n,v)}(s)]/[2(q^n-1)].
These are the exact full-frame fixers, not projective stabilizers (which would allow multiplication by a nontrivial scalar). Each is a subgroup indicator, hence positive type by the permutation representation; p_w is their convex average, 0<=p_w<=1.

Write B_l(s)=(A_true^l)^T pi_w(s) A_false^l and a_w(s)=sum_l (|ker B_l(s)|-1)/(q-1). For a fixed l, additive character orthogonality applied to each nonzero v gives the zero-frequency term (1-q^-l) M/(q-1). For nonzero v,y, the actual two tensor vectors in card_mul_sum_det_le and Cauchy-Schwarz bound the real Fourier contribution by q^(r/2) sqrt(F_false^l(v)F_true^l(y)), hence by q^(r/2)(F_false^l(v)+F_true^l(y))/2. Summing over v,y (each nonzero vector occurs q^l-1 times) yields
    sum_s T(s)(|ker B_l(s)|-1)/(q-1)
    <= (1-q^-l) M/(q-1)
       + q^(r/2)(1-q^-l)/(2(q-1)) sum_{b,v!=0} F_b^l(v).
The nesting and nonnegativity give sum_{b,v!=0} F_b^l(v) <= sum_{b,v!=0} F_b^n(v). No choice of a worst vector and no assumption that fixers at different orders are independent. Sum over l and use 1-q^-l<=1:
    sum_s T(s) a_w(s) <= c M + K_* sum_s T(s) p_w(s),       (UF)
where c=sum_l (1-q^-l)/(q-1), K_*=n q^(r/2)(q^n-1)/(q-1).
Crucially K_* <= n q^(n+r/2)/(q-1), the SAME coarse upper bound previously used for the more complicated order-dependent K. Thus we retain the previously derived numerical slack.

Since vector fixation is unchanged by nonzero scalar multiplication, each full-frame line L has q-1 equivalent labels. Exactly
    p_w(s) = [sum_b sum_{L in P(F_q^n)} 1_{Fix(w,b,L)}(s)]/[2 (q^n-1)/(q-1)].
Here Fix means fixation of any nonzero representative, hence of every vector on the line, NOT preservation of the line setwise. All arithmetic suppliers for a chosen representative are the same predicate as for its multiples. The new family at a place has 2(q^n-1)/(q-1) uniformly weighted labels instead of 2 sum_{l=1}^n(q^l-1) vector/order labels. Their ratio is at least q-1; this is an exact label count, not a measured runtime gain. Uniform weights also avoid special handling of nested duplicate directions. Pointwise evaluation needs only the two nullities d_b of (representation_b(s)-I) A_b^n:
    p_w(s)=(q^d_false+q^d_true-2)/(2(q^n-1)).
This identity follows from injective vector coordinates and rank-nullity. It removes all minor orders from the fixation kernel, NOT from the definition of good(s).

## 3. Connect to the original empty-mask target

Let good(s)=there exists a chosen w for which every leading minor is nonzero, exactly fixingSet(empty). Outside good, at every w, a_w>=1; hence (UF) implies (1-c)M <= sum_good T + K_* sum T p_w.

Fix an ordering w_1,...,w_f and put T_j=Theta product_{i<=j} p_{w_i}; T_j is nonnegative positive type by the tensor product of the actual Gram vectors and the permutation-orbit vectors. Define M_j=sum T_j, H_j=sum_good T_j, d=1-c, L_*=K_*/d. Unroll:
    M_0 <= d^-1 sum_{j=0}^{f-1} L_*^j H_j + L_*^f M_f.
Set h=b^(-6k), E=mainEnergy>=0, delta=b^-4. Native q in [b^10,b^11], n<=b, k>=1000(2rho+2), b>=1000 give n+r/2<=.501k, c<=2b^-9, d>=1/2 and L_* h<=4b^-9 (same prior numerical bounds). Thus the sufficient good-cell supplier is
    sum_s e_s 1_good(s) sum_{j<f} L_*^j product_{i<=j} p_{w_i}(s)
       <= (1+8delta) E,                                    (UF-AVG)
where e_s is actual singleton energy. At full mask, expand the product of p into the genuine full-frame line fixers. Each tuple has the native fixation norm at least q^f, and the full-mask case of energy_le_of_linkEnergy_le with R empty, w=0, C=h^f E bounds its energy by b^-12 h^f E. The original tailScale and besselEnergy guards and omitted-link bound are retained, exactly as in the previous averaged proof. Hence M_f<=b^-12 h^f E. Substitute to obtain M_0<=(1+9delta)E from UF-AVG, including E=0. This is the original empty-mask output.

For proper prefixes, expand the uniform projective labels. Each tuple gives exactly fixingSet(prefix,D), with arbitrary unused D entries filled by native nonzero frame vectors. Every coefficient is nonnegative, and each depth-j distribution sums to one. Therefore the exact independent-cutoff weighted bound in RUN104 applies to the SAME S, each tuple's own local group, cutoffs, Gram, and sieve premises. The normalized bottom bound in actual FiniteSystem is (1+u)/(b^(6k))^j, u=b^-6; exponent j is on the denominator ONLY, not on 1+u. The source is explicit; no correction to RUN101 is required. The packet cancellation and error estimate h^f P<=A from RUN101/102 remain unchanged, now A=sum_{j<f}(L_*h)^j. Alternatively the original individual sharp fixing-set bound immediately implies UF-AVG via the same geometric series. Thus this is a valid simpler *conditional* supplier, not an independent proof of the arithmetic estimate. UF-AVG is not asserted weaker than the old nonuniform AVG; it is sufficient and follows from the native sharp supplier. No deletion of the local one-prime, shell, Bessel or top-kernel estimates. No RH proof or new zero-free region.

## 4. Executed exact regression

Local CPython Fraction tests on all GL(2,F_q), q=3,5, diagonal two-place representation and direct product for q=3, four stabilizer masks; 1180 assertions. Identity frame is only a finite model of the algebra, not native arithmetic data. Transpose and inverse-transpose have the same fixed vectors in this model. Code:

```python
from fractions import Fraction as F
from itertools import product
from math import prod
checks=0
for q in (3,5):
    G=[a for a in product(range(q), repeat=4) if (a[0]*a[3]-a[1]*a[2])%q]
    vectors=[v for v in product(range(q),repeat=2) if any(v)]
    def fix(a,v,b):
        if b: a=(a[0],a[2],a[1],a[3])
        return ((a[0]*v[0]+a[1]*v[1])%q,(a[2]*v[0]+a[3]*v[1])%q)==v
    def p(a): return F(sum(fix(a,v,b) for b in (0,1) for v in vectors),2*len(vectors))
    def p_line(a):
        lines=[v for v in vectors if next(x for x in v if x)!=0 and next(x for x in v if x)==1]
        return F(sum(fix(a,v,b) for b in (0,1) for v in lines),2*len(lines))
    def a_count(a): return F(q-1 if a[0]==0 else 0,q-1)
    c=sum(F(q**l-1,q**l*(q-1)) for l in (1,2)); K=F(q*2*(q**2-1),q-1); L=K/(1-c)
    for a in G:
        assert p(a)==p_line(a); checks+=1
        assert 0<=p(a)<=1; checks+=1
    for diagonal in (True,False):
        if q==5 and not diagonal: continue
        GG=[(a,a) for a in G] if diagonal else list(product(G,repeat=2))
        for mask in range(4):
            rows=[(int(all(fix(ab[j],(1,0),0) for j in range(2) if mask>>j&1)),tuple(p(a) for a in ab),tuple(a_count(a) for a in ab),any(a[0]!=0 for a in ab)) for ab in GG]
            for order in ((0,1),(1,0)):
                M=[sum(t*prod(ps[i] for i in order[:j]) for t,ps,_,_ in rows) for j in range(3)]
                H=[sum(t*g*prod(ps[i] for i in order[:j]) for t,ps,_,g in rows) for j in range(2)]
                for j,w in enumerate(order):
                    A=sum(t*prod(ps[i] for i in order[:j])*aa[w] for t,ps,aa,g in rows)
                    assert A<=c*M[j]+K*M[j+1]; checks+=1
                    assert (1-c)*M[j]<=H[j]+K*M[j+1]; checks+=1
                assert M[0]<=(H[0]+L*H[1])/(1-c)+L**2*M[2]; checks+=1
    assert p((1,0,0,2))==p((2,0,0,1)); checks+=1
    assert fix((1,0,0,2),(1,0),0)!=fix((2,0,0,1),(1,0),0); checks+=1
print(checks)
```

Last two assertions demonstrate that equal full-frame weights do not reconstruct individual prefix fixation, so UF is an inequality, not an identification of all order-dependent distributions. No native Lean/lake in local PATH. Existing RUN103 repair run 46146940573 list-jobs returned empty; state status and receipt returned 404. No verdict, no duplicate cold build. No native rh_scan/prune/reduce/auto/frontier, axiom verdict or graph pass this turn. Preserve previous graphs and all unresolved source suppliers. Candidate dependency delta only: use full-frame mixture in place of order-indexed mixture, still reaches original determinant Fourier proof, stable frame, local subgroup and link-energy bounds. Accepted peer B2 and restricted shell receipts unchanged.

RESUME HERE: in the retained authenticated compact workspace, adapt the original card_mul_sum_det_le two-tensor calculation to the full-frame summed bound (UF), preserving exact nested inclusion and inverse-adjoint conversion. Check actual compiler exit, standard axioms and constructor-inclusive source reachability, then use RUN104 to transport the full-frame prefix family. Do not repeat scalar calibration or launch duplicate cold builds. HANDOFF positivity / Landau / integration / audit. RH OPEN.
