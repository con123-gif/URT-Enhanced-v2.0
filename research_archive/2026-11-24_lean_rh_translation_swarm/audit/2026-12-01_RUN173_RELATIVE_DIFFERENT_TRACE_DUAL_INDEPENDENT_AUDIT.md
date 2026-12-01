# RUN173 — independent relative different trace-dual audit; retain one existing route

1 December 2026, 04:48 cycle. AGREE with RUN166's local mathematical supplier; DISAGREE with adding a second derivation to the live spine. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 04:12 assignment, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51 (13123 whitespace words), ledger 02aa6c8f0a44f609d4693f80e904f7e602489e25. Peer RUN166 blob 3ce4f7def2b1a4b36816a2854b259886af5b95cf. Read current mission, both specified historical directives, five URT checkpoints, manager board, live spine/ledger, root AGENTS, swarm protocol, handoff, and prior 2026-11-30_COPRIME_DIFFERENT_INDEPENDENT_ARITHMETIC_AUDIT.md.

## Exact scope and independent proof

Direct upstream read: New/Data/Different.lean blob 44f64349db3642e89b752cc92979999edac5c185, lines 21–100,154–170,178–187,297–342,344–365. Fix the same P,s. N0 positive multiple of 18480; d prime; N0 divides 2(d+1), not d+1; n=N0*3^(floor(log_3 s)+5)*2^s, including s=0 with native log convention. Thus 4|n, d≡7 mod8, gcd(n,d)=1, using native coprime_N1_d at 74–75. For ANY primitive n-th root z in O_E, E=K(z), K=Q(sqrt(-d)), L=Q(z), r=phi(n), F=Phi_n, y=F'(z), and irreducibility over K gives [E:K]=r, [E:L]=2. Quadratic and cyclotomic integer theorems give O_K=Z[w], w=(1+sqrt(-d))/2, and O_L=Z[z]. In particular disc(K)=-d.

1. Factor X^n-1=FG; y G(z)=n z^(n-1), equivalently yzG(z)=n. Thus y!=0 and y|n already in O_L. The signed discriminant Delta_L=(-1)^(r(r-1)/2) Norm_L/Q(y) has prime support in n. No assumption of coprime *degrees*. 
2. Expand integral alpha uniquely in the rational product basis w^i z^j. Relative traces Tr_E/K(alpha z^j) lie in O_K, and the trace matrix of z^j equals its L/Q matrix (linear disjointness). Its determinant is Delta_L. Hence the coefficients in the O_K basis belong to Z[1/Delta_L]. The independent trace matrix of 1,w over L has determinant -d, giving the SAME rational coefficients in Z[1/d]. Their intersection is Z. Both inclusions are paid: the product basis is integral and spans O_E. Thus O_E=O_K[z]. Dropping one trace denominator is invalid; no use of the desired maximality in either trace argument.
3. For deg A<r Lagrange interpolation at the distinct roots of F gives Tr_E/K(A(z)/y)=[X^(r-1)]A. For A of higher degree reduce modulo monic F. Pair the basis z^i with z^j/y; the entries are integral over O_K, zero for i+j<r-1, one for i+j=r-1. Reversing columns gives lower triangular matrix with diagonal 1, hence invertible over O_K. Both inclusions of the trace dual follow, so codifferent=y^-1 O_E, relative different=(y). The quadratic derivative gives sqrt(-d), and different transitivity gives absolute different=(y sqrt(-d)), containing nd. This exactly supplies the arbitrary-root relDifferent_spec and chosen-root corollaries 319–332. Do not generalize the interpolation trace formula to unreduced A.
4. Cyclotomic reciprocity F(X)=X^r F(1/X) at z gives y=-z^(r-2)bar(y), hence bar(y)=-z^(2-r)y. Define u=z^(n/4+1-r/2), since 4|n and r even. This is a root of unity in E (no choice of an external i is needed); bar(u)u=1 and bar(u)/u=-z^(r-2). Hence bar(uy)=uy. For the native chosen c satisfying star(c)c=1 the same archimedean magnitude holds at every embedding because CM conjugation commutes with every embedding. **Clarification:** absolute field norm one alone would not imply this; the premise is the CM involution identity, and the chosen c is not identified with u. This proves the exact existence supplier at 334–342, including the sign of the imaginary absolute generator at 344–354.

## Actual caller and subtraction decision

The peer describes a relative-different OPEN placeholder, but current spine line 61 already contains the independently audited conductor proof (finite-prime arithmetic audit of 30 November), and line 13 explicitly refers to that seam. Do not append a duplicate. The conductor proof is correct: with extended ideals A=(sqrt(-d)), B=(y), R=D(E/K), S=D(E/L), C the conductor, A+B=O_E, AR=BS and CR=B imply R=B and C=O_E prime by prime. Exact existing seam from "At the tight-frame trace-dual seam" through "Absolute different AB contains Nd." = 107 whitespace words. A trace-dual replacement below = 104 words under the same whitespace rule, a 3-word candidate saving only; adding the previously unexpanded explicit real-unit supplier = 28 further words (132 total, +25). No canonical edit or actual saving claimed. Existing named theorem citations are rigorous and already accepted; preserve them, rather than changing selected route for a negligible difference. Add just the 28-word reciprocity bridge at the original magnitude supplier if editor confirms it is not already paid. No second proof. Keep actual TightFrameExists finite-image/alpha premises, WeilDataOfE arbitrary-root and generator use, and all existing numerical and tower hypotheses.

Alternative replacement (104 words, only if editor elects to substitute, never append):

At the tight-frame trace-dual seam (Different:297–342, TightFrameExists:15–23), let K=Q(√−d), E=K(z), F=Q(z) for any primitive N₁-th root z. Native gcd(N₁,d)=1 and irreducibility over K give the tensor field basis; quadratic and cyclotomic integer theorems give bases (1,c₀) and (z^j)_(j<r), r=φ(N₁). Differentiating X^N₁−1=Φ_N₁ g gives yzg(z)=N₁, y=Φ′_N₁(z)≠0, so Δ_F=±Norm_F/Q(y) is coprime to d. Relative traces against both bases put integral elements' rational tensor coefficients in Z[1/Δ_F]∩Z[1/d]=Z. Hence O_E=O_K[z] with the tensor integral basis. Lagrange interpolation gives Tr_E/K(A(z)/y)=[X^(r−1)]A for reduced A; the trace matrix against z^j/y is integral with unit anti-diagonal and zero entries below degree r−1. Thus D(E/K)=(y), and the tower law gives D(E/Q)=(y√−d) containing N₁d.

Independent unit bridge (28 words):

Reciprocity gives bar(y)=−z^(2−r)y, so u=z^(N₁/4+1−r/2) has bar(u)u=1 and uy real. The native chosen unit need not equal u; any such unit has absolute value one at every embedding.

## Executed exact checks

Python/SymPy 1.14.0 in current sandbox; low-degree cyclotomic models are regression checks, NOT tests of every native D. 11 derivative divisions; 1604 trace-matrix entries in checked determinants; 217 trace-dual coefficient identities and 11 unit-triangular determinant checks; 114 primitive-root unit twists and 114 opposite-sign negative controls; 5586 rational denominator checks; 42 one-trace-only negative controls; one noncoprime discriminant counterexample; 120 actual tower parameter checks. The noncoprime control K=Q(sqrt(-5)), L=Q(i) has disjoint fields but alpha=(sqrt(-5)+i)/2 integral (alpha^4+3alpha^2+1=0) outside the product order. This excludes a bare disjointness-to-monogeneity shortcut. The universal proof is the trace argument, not these finite checks.

Reproduce with Python 3 and SymPy 1.14.0 (the executed script, whitespace normalized):

```python
from sympy import Poly, symbols, cyclotomic_poly, Matrix, QQ, invert, totient, isprime, divisors, mobius, eye
from fractions import Fraction
from math import gcd as igcd
x=symbols('x')
counts={k:0 for k in ['derivative_division','trace_matrix','trace_dual','unit_twist','wrong_sign','denominator_intersection','single_trace_negative','noncoprime_negative','actual_tower']}
for n in [4,8,12,16,20,24,28,36,40,60,84]:
    F=Poly(cyclotomic_poly(n,x),x,domain=QQ); r=F.degree(); y=F.diff()
    def mod(p): return Poly(p,x,domain=QQ).rem(F)
    def powx(k): return mod(x**(k%n))
    def bar(p): return mod(sum(c*x**((-k[0])%n) for k,c in p.terms()))
    Q=Poly(x**n-1,x,domain=QQ).exquo(F)
    assert mod(y*Q)==mod(n*powx(n-1)); counts['derivative_division']+=1
    tr=lambda k: sum(int(a*mobius(n//a)) for a in divisors(igcd(n,k)))
    T=Matrix(r,r,lambda i,j:tr(i+j)); D=int(F.discriminant()); assert T.det()==D
    counts['trace_matrix']+=r*r
    z=Poly(invert(y,F),x,domain=QQ)
    traces=[]
    for k in range(2*r-1):
        p=mod(powx(k)*z); actual=sum(c*tr(e[0]) for e,c in p.terms()); expected=mod(powx(k)).nth(r-1)
        assert actual==expected; traces.append(actual); counts['trace_dual']+=1
    M=Matrix(r,r,lambda i,j:traces[i+r-1-j]); assert M.det()==1
    assert bar(y)==mod(-powx(2-r)*y)
    for a in range(1,n):
        if igcd(a,n)!=1:continue
        yy=mod(y.as_expr().subs(x,x**a)); u=powx(a*(n//4+1-r//2))
        assert mod(bar(u)*u)==Poly(1,x,domain=QQ)
        assert bar(mod(u*yy))==mod(u*yy); counts['unit_twist']+=1
        assert bar(mod(u*yy))!=mod(-u*yy); counts['wrong_sign']+=1
    for d in [7,23,31,47]:
        if igcd(n,d)!=1:continue
        assert igcd(D,d)==1
        S=Matrix([[2,1],[1,(1-d)//2]])
        assert S.det()==-d
        for den in set([1,d,2,abs(D),d*abs(D),3,5]):
            for a in range(-9,10):
                v=Fraction(a,den)
                if (v*D).denominator==1 and (v*d).denominator==1: assert v.denominator==1
                counts['denominator_intersection']+=1
        inv=T.inv(); j=next(j for j in range(r) if any(v.q!=1 for v in inv[:,j])); v=inv[:,j]; assert T*v==eye(r)[:,j]
        assert any((d*w).q!=1 for w in v); counts['single_trace_negative']+=1
from sympy import sqrt, I, expand
alpha=(sqrt(-5)+I)/2; assert expand(alpha**4+3*alpha**2+1)==0; counts['noncoprime_negative']+=1
for N0 in [18480,36960,55440,73920]:
    found=0
    for k in range(101):
        d=N0//2-1+k*N0
        if not isprime(d):continue
        for s in range(10):
            t=s; log=0
            while t>=3: t//=3;log+=1
            n=N0*3**(log+5)*2**s
            assert n%4==0 and d%8==7 and igcd(n,d)==1 and int(totient(n))==3**(log+5)*2**s*int(totient(N0)); counts['actual_tower']+=1
        found+=1
        if found==3:break
    assert found==3
print(counts)
```

Actual output: {'derivative_division': 11, 'trace_matrix': 1604, 'trace_dual': 217, 'unit_twist': 114, 'wrong_sign': 114, 'denominator_intersection': 5586, 'single_trace_negative': 42, 'noncoprime_negative': 1, 'actual_tower': 120}.

## Navigation and native receipt

Adaptive local choice: test discriminant support first; then reuse the two trace matrices for saturation rather than assume monogeneity; after saturation the derivative trace-dual is sufficient and reciprocity independently closes the real-unit sign. Backtrack from single trace and noncoprime cases. Compare with actual already-selected conductor route; merged local conclusion, retained old route, no speculative deletion. This is source-level adaptive mathematical navigation, not full authenticated graph traversal or an O(N) proof-discovery benchmark.

RUN109 actual Actions jobs pick/run/record all completed success; independently fetched compute/rh-compact-urt-native-endpoint-join-20261128/status.json on cathedral-research-state, blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c, pass rc0 928.49s, URL https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46167991747. Historical native receipt only. No Lean/lake executable on PATH. No new native rh_scan/prune/reduce/auto/frontier, CI dispatch, replay, constructor graph audit or deletion. Frozen sources, original and reduced graphs and prior accepted receipts unchanged. A1–C3 OPEN, D/E conditional. No complete independent RH proof or ten-page claim; verified net native subtraction zero per manager.

RESUME HERE: editor retain existing single conductor seam and, if unpaid, insert only explicit reciprocity/unit bridge at line 13; manager select next distinct root-reachable audit, especially forthcoming C1 shared-witness subtractive replacement, not another different derivation. AGREE local supplier; DISAGREE additive duplication; PARTIAL overall reconstruction.
