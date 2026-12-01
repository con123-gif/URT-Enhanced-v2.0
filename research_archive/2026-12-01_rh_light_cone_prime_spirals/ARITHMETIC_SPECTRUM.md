# Arithmetic spectrum — nonlinear resonance and resolution hierarchy (2026-12-01)

Independent light-cone/prime-spiral project, first redirected cycle. Analytic derivations A1–A3 below; independent audit pending. Finite integer-product sanity checks executed locally, not Lean or CI. No proof of RH, physical identification or literature-novelty claim. Read AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, docs/CONTINUITY_PROTOCOL.md, BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a, SPIRAL_INTERACTIONS.md blob 10545d3a3e4e5332518d8ab3dd07d376ea281efc, URT_SPIRALS.md blob e9b238bf01d394a4e2bc670b0fe2f655333ecb59, ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d and PRIME_GEOMETRY.md blob 1d38f748d7cd71d9e0556ef016c3b826498837b4. Owned file absent from initial directory listing. Conversation retrieval recovered earlier unsigned cone identity, energy threshold and reported finite spiral controls, not raw receipts or a higher-degree collision proof. No older work or peer files changed. The new user directive supersedes old translation and physical queue selection.

## A1. Exact nonlinear frequencies and degeneracies

For X>=2 let B_X={n=p^k : X<n<=2X}, with d=|B_X|. Define a_n=Lambda(n)n^(-sigma)>0, F(t)=sum_B a_n exp(-it log n), D=sum_B a_n^2, A=sum_B a_n. At most one power of each prime belongs to B_X (ratio of consecutive powers >=2, and lower endpoint excluded). Thus for integer exponent vectors alpha,beta on B_X,

sum alpha_n log n = sum beta_n log n iff alpha=beta,

by exponentiating and unique factorization (clear negative powers if present). In particular a nonzero difference log n-log m, m!=n, has a unique ordered pair representation within this block: its exponent vector is e_n-e_m. For the r-fold product F^r, each frequency log M is associated to one multiset of r block members, with multiplicity r!/prod alpha_n!; no further exact coincidences. More explicitly,

F(t)^r = sum_M b_M exp(-it log M), 
M=prod_B n^alpha_n, sum alpha_n=r,
b_M=(r!/prod alpha_n!) prod_B a_n^alpha_n.

There are binom(d+r-1,r) distinct M (d>0). These frequencies add along the log-time monoid; the beat frequencies subtract to log(M/N). They do not supply new rationally independent generators beyond prime logarithms. Differences of products need not have unique representations, because common factors cancel: the precise difference collision condition is alpha-beta=alpha'-beta', not equality of the ordered product pairs. This is an exact arithmetic constraint on nonlinear interactions, not a stochastic axiom.

Take the normalized nonnegative window w_H(v)=sinc^2(v/(2H))/(2 pi H), H>0, as in peer S1, with Fourier transform (1-H|u|)_+. With center tau,

I_r(H,tau)=int_R w_H(t-tau)|F(t)|^(2r)dt
 = sum_M b_M^2 + 2 sum_{M<N} b_M b_N (1-H log(N/M))_+ cos(tau log(N/M)).

All sums are finite. Distinct M,N <=(2X)^r have log(N/M)>=(N-M)/N>=1/(2X)^r. Consequently H>=(2X)^r gives exact diagonalization for every tau. This extends peer S1 from degree one to arbitrary fixed nonlinear order without assuming statistical independence.

## A2. Long-resolution law: persistent instantaneous intensity fluctuations

Write J_r=sum_M b_M^2 and w_n=a_n^2/D when D>0. For each alpha, b_M^2=(r!/prod alpha!) times its contribution to the multinomial expansion of D^r. Thus J_r<=r! D^r. The distinct-index terms alone yield J_r>=r!D^r times the probability that r independent draws from the finite probability weights w_n have no repeated index. A union bound gives

1-binomial(r,2) sum_n w_n^2 <= J_r/(r!D^r) <= 1.

The lower bound can be negative, in which case nonnegativity is stronger. In degree 2, J_2=2D^2-sum_n a_n^4 exactly. Hence for H>=(2X)^2 the mean normalized intensity |F|^2/D is 1, but its variance is 1-sum_n w_n^2, not zero. This is deterministic time averaging, not an imposed random phase law.

At sigma=1/2 the unconditional PNT gives A~2(sqrt(2)-1)sqrt(X), D~(log 2)log X as established by partial summation in peer S2. Independently max a_n^2 <= log^2(2X)/X, hence max w_n=O(log X/X), so sum w_n^2<=max w_n->0. Thus the mean-square fluctuation of the normalized intensity tends to 1. For each fixed r the normalized moment tends to r! whenever H(X)>=(2X)^r eventually; the relative error bound is also effective for growing r provided r^2 log X/X->0 and H meets the corresponding resolution condition.

In particular if H(X) grows faster than every fixed power of X, then the law of |F(t)|^2/D under w_H(t-tau)dt converges weakly to Exp(1), uniformly in the sense that the conclusion holds for every choice of tau(X). Proof: all integer moments converge to r!; the first moment gives tightness; the bounded (r+1)st moments give uniform integrability of rth moments on subsequences. The only probability law on [0,infty) with these moments is Exp(1): for 0<=z<1, monotone expansion gives its moment generating function 1/(1-z), which uniquely determines the law. Thus every subsequential limit agrees. This is a long-window finite-sum limit; it is not a law for analytically continued zeta in the strip. It also rules out an argument that infinite-time diagonal averaging makes instantaneous spiral intensity deterministic.

## A3. Near collisions and the opposite resolution regime

The number Q_r=binom(d+r-1,r) of distinct log products is large but all lie in an interval of length r log 2. For Q_r>=2, some nonzero separation is at most r log 2/(Q_r-1) by sorting and averaging successive gaps. Since d~X/log X by PNT (higher prime powers O(sqrt X log X)), for fixed r the minimum gap is O_r((log X/X)^r); integer spacing supplies the lower bound (2X)^(-r). Thus exact independence does not furnish a cutoff-uniform separation.

Moreover, at H>=1 and |tau|<=H all supported cosine factors in A1 are >=cos(1)>0. Partition the product log interval into B=ceil(2Hr log 2) equal bins. Within any bin the triangular factor is >=1/2. The exact expression, including the diagonal, and Cauchy-Schwarz imply

I_r(H,tau) >= (cos(1)/(2B)) (sum_M b_M)^2
             = (cos(1)/(2B)) A^(2r).

Divide by J_r<=r!D^r. For fixed r and sigma=1/2, use the above A,D asymptotics to obtain a constant c_r>0 independent of H,tau,X such that, for all sufficiently large X,

I_r(H,tau)/J_r >= c_r (X/log X)^r / H     (H>=1, |tau|<=H).

For H=o((X/log X)^r) the normalized moment diverges uniformly in those centers, rather than approaching the diagonal value 1. This is a higher-order resolution hierarchy: degree r has order (X/log X)^r near-coherent product frequencies, whereas H>=(2X)^r guarantees complete resolution. It makes no claim about the intermediate regime, generic centers outside |tau|<=H, or the centered signed residual. The estimates explain why exact multiplicative uniqueness is insufficient for replacing finite windows by torus averages at all interaction orders. For the echo bound G1 the signed continuum cancellation remains unpaid; neither positive coherence nor the exponential intensity law proves RH.

External input: ordinary PNT only for the critical asymptotics, e.g. Carneiro, Formalization of the prime number theorem and Dirichlet's theorem, https://arxiv.org/abs/1608.02029 ; partial summation as in peer S2. Remaining arguments are finite identities and elementary probability/analysis.

## Executed reproducibility check (local Python, exact integers)

This is an unweighted collision/multiplicity sanity check, not a test of analytic asymptotics or actual log amplitudes. Executed Python 3:

```python
from collections import Counter
from itertools import product, combinations_with_replacement
from math import factorial, prod, isqrt
for X in (20,100,300):
    P=[p for p in range(2,2*X+1) if all(p%d for d in range(2,isqrt(p)+1))]
    B=sorted(p**k for p in P for k in range(1,(2*X).bit_length()) if X<p**k<=2*X)
    for r in (2,3):
        C=Counter(prod(t) for t in product(B,repeat=r))
        expected={}
        for t in combinations_with_replacement(B,r):
            m=prod(t); assert m not in expected
            expected[m]=factorial(r)//prod(factorial(v) for v in Counter(t).values())
        assert C==expected
        d=len(B); moment=sum(v*v for v in C.values())
        assert moment<=factorial(r)*d**r
        assert 2*moment==2*(2*d*d-d) if r==2 else True
        print(X,r,d,len(C),moment)
```

Actual stdout (X, r, block size, distinct products, unweighted diagonal moment):
```
20 2 7 28 91
20 3 7 84 1645
100 2 25 325 1225
100 3 25 2925 88225
300 2 51 1326 5151
300 3 51 23426 772701
```
Exit code 0, six exact test cases. No CI/Lean run claimed. No arbitrary fitted constant or random-phase premise.

## RESUME HERE

A1–A3 analytic, independent audit pending. Single next action: derive a multiplicative frequency-collision formula with the *signed* arithmetic coefficients after continuum subtraction or echo convolution (coordinate with CONE_ENERGY and SPIRAL_INTERACTIONS); test if cancellation improves the order-of-resolution bound without assuming a zero-free strip. G1 remains OPEN. Manager owns BOARD, integration owns manuscript; this lane owns this file only. No old project/gate/workflow changes.


## A4 (2026-12-01, second redirected cycle): rational Bessel waves, square-root denominator localization

Status: analytic result, independent audit pending. Read fresh BOARD.md blob 809fdef2bc5a986ea7bffa681c156f68173a9b8a (M2 revised handoff), AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, own previous blob d35fcc2b56abcd48960d7e37536bce26382a6426, CONE_ENERGY.md c457c368e7ec59c5a7a1e70e322506a230f95bd0, AUDIT.md 13ce6d7ecf85bd1a320240c77e9ff9778c75a50a. Previous conversation and board supply earlier prime-log results; full historic raw receipts not recovered. Use manager M2 exact rational regrouping, conditional on its independent audit. No repetition of A1–A3. No old files, workflows or physical gates changed.

Define, for Y>=2, 1<=D<=Y and Y<=y<=2Y,

L_D(y)=sum_{b<=D} c_b(y) sum_{a>=1,(a,b)=1} [J1(2pi a y/b)/(a b) -(1-J0(2pi a y/b))/(pi y a^2)],
c_b(y)=sum_{l<=y/b} mu(bl)/l^2.

This is the low reduced-denominator sector of the ACTUAL echo, not its nonoscillatory term or a standalone Mertens model. Use the normalized window norm ||f||_Y^2=Y^(-1) int_Y^{2Y}|f(y)|^2 dy. All constants below absolute.

**Result:**
||L_D||_Y <= C [ log(2D)/sqrt(Y) + D sqrt(log(2D))/Y + D/Y + (D/Y)^(3/2) ].
In particular D=floor(sqrt(Y)) gives
int_{log Y}^{log(2Y)} |L_D(exp T)|^2 dT = O(log^2(Y)/Y).
This improves the manager's absolute pointwise bound O(sqrt(D/Y)+D/Y) on that logarithmic-time window, from squared size O(Y^(-1/2)) at D=sqrt(Y) to O(Y^(-1)log^2 Y). It is an unconditional bound for the specified partial sector (no RH, no random phases). It does NOT bound the full echo, because high denominators and constant term remain, nor does the varying D establish a single fixed-component global tail.

Proof: fixed-order real Bessel asymptotics (NIST DLMF 10.17.2–3, https://dlmf.nist.gov/10.17.E3) give uniformly x>=2pi
J1(x)=sqrt(2/(pi x)) cos(x-3pi/4)+O(x^(-3/2)), J0(x)=O(x^(-1/2)).
Thus J1(2pi a y/b)/(ab) has leading term cos(2pi a y/b-3pi/4)/(pi sqrt(y) sqrt(b) a^(3/2)). Its error, summed using |c_b(y)|<=zeta(2), is O(Y^(-3/2) sum_{b<=D}sqrt(b) sum_a a^(-5/2))=O((D/Y)^(3/2)). The J0 term has the same error bound and the -1 term is O(D/Y). All series converge absolutely for fixed y,D.

For dyadic B,A>=1, restrict b to [B,2B) intersect [1,D] and a to [A,2A), with gcd=1. Frequencies f=a/b are distinct reduced rationals; for two distinct entries |f-f'|>=1/(4B^2), because the cross determinant is a nonzero integer. Sort the N<=AB frequencies (a,b integer, complete dyadic blocks). Then |f_i-f_j|>=|i-j|/(4B^2). Crucially, retain the moving cutoff in c_b(y) by expanding the sum over l. For fixed l write z_i=mu(bl)/(sqrt(b) a^(3/2)), real and signed. The oscillatory block for this l is
F_l(y)=sum_i z_i 1_{y>=bl} exp(2pi i f_i y).
The exact Gram entry is Y^(-1) int_{max(Y,bl,b'l)}^{2Y} exp(2pi i(f_i-f_j)y)dy, interpreted as zero if the lower bound exceeds 2Y. The diagonal is <=1 in absolute value, off-diagonal <=min(1,1/(pi Y |f_i-f_j|)). Hence the absolute row sum is <=1+C B^2 log(2AB)/Y, by the harmonic sum over sorted indices. For any z, the inequality 2|z_i z_j|<=|z_i|^2+|z_j|^2 now proves
||F_l||_Y^2 <= (1+C B^2 log(2AB)/Y) sum_i |z_i|^2.
Here sum_i |z_i|^2<=C/A^2, since |mu|<=1, sum_{b block}1/b<=1 and sum_{a block}a^(-3)<=1/A^2. This controls the actual signed coefficients even with varying activation, not a frozen y cutoff. Use Minkowski to sum l with weights 1/l^2 (only l<=2Y/B active). Taking the real part after multiplication by exp(-3pi i/4), and multiplying by 1/(pi sqrt(y)), gives the leading block bound
C/(A sqrt(Y)) sqrt(1+C B^2 log(2AB)/Y).
Summing over A=2^j via Minkowski costs at most C/sqrt(Y) [1+B sqrt(log(2B)/Y)], because sum 2^(-j) sqrt(j+1)<infinity. Absolute uniform convergence justifies passing to all numerators. Then sum over dyadic B<=D, using sum B<=2D and O(log(2D)) blocks, and add the pointwise errors. This proves the displayed result. Finally dT=dy/y<=dy/Y proves the local logarithmic-time bound. This derivation requires only M2 and the standard Bessel expansion, not an unproved uniform rational equidistribution law.

### A5. Near-collision obstruction at high denominators and actual signed arithmetic
The quadratic spacing scale is not a proof artifact. For 1<=B<=Y and m=max(1,floor(B^2/(32Y))), take a=1 and b=B,...,B+m-1 (B integer). On [Y,2Y], after rotating by the common exp(2pi i y/B), every phase differs from 0 by at most 4pi Y(m-1)/B^2<=pi/8. Therefore with unit test coefficients
||sum_{b=B}^{B+m-1} exp(2pi i y/b)||_Y^2 / m >= m cos^2(pi/8).
For B^2/Y->infinity this Gram norm grows without bound: no bound uniform in denominator can follow from distinct rational frequencies alone. Unit coefficients here are an explicit deterministic linear-algebra counterexample, NOT the coefficients of the echo or a synthetic physical operator.

The exact signed arithmetic that must defeat this obstruction is visible: the absolutely convergent coefficient limit
c_b(infty)=sum_{l>=1}mu(bl)/l^2=mu(b)/zeta(2) * product_{p|b}(1-p^(-2))^(-1)
for every b>=1 (if b not squarefree both sides are zero; otherwise mu(bl)=mu(b)mu(l) 1_{gcd(b,l)=1}). For y>=b, |c_b(y)-c_b(infty)|<=C b/y by the elementary tail sum. Hence in the intermediate zone b=o(Y), adjacent rational waves have signed amplitudes governed by weighted mu(b)mu(b+r), not independent random phases. This observation does NOT pay a correlation estimate, and the approximation is not small for b comparable to Y. In the latter sector the exact c_b(y) and joint constant term must be retained.

### Executed local controls
Python 3, NumPy; exact fraction spacing checks and floating quadrature for the deterministic unit-coefficient counterexample. These are controls, not a numerical verification of the asymptotic or actual high-denominator echo. Command:
```python
from fractions import Fraction as F
from math import gcd,pi
import numpy as np
for B in (4,12,32,64):
 for A in (1,3,8):
  f=sorted(F(a,b) for b in range(B,2*B) for a in range(A,2*A) if gcd(a,b)==1)
  assert len(set(f))==len(f)
  assert all(v-u>=F(1,4*B*B) for u,v in zip(f,f[1:]))
  for j in range(len(f)):
   for k in (0,len(f)-1):
    if j!=k: assert abs(f[j]-f[k])>=F(abs(j-k),4*B*B)
  print('spacing',B,A,len(f))
for Y,B in ((1024,256),(4096,1024),(16384,4096),(65536,16384)):
 m=max(1,B*B//(32*Y))
 b=np.arange(B,B+m,dtype=float); y=np.linspace(Y,2*Y,1001)
 z=np.exp(2j*pi*y[:,None]*(1/b-1/B)).sum(axis=1)
 ratio=np.trapz(abs(z)**2,y)/Y/m
 assert ratio>=m*np.cos(pi/8)**2-1e-10
 print('coherence',Y,B,m,format(ratio,'.9f'))
```
Actual stdout:
```
spacing 4 1 4
spacing 4 3 8
spacing 4 8 19
spacing 12 1 12
spacing 12 3 24
spacing 12 8 57
spacing 32 1 32
spacing 32 3 63
spacing 32 8 149
spacing 64 1 64
spacing 64 3 126
spacing 64 8 301
coherence 1024 256 2 1.988866275
coherence 4096 1024 8 7.941955720
coherence 16384 4096 32 31.764727577
coherence 65536 16384 128 127.058394590
```
Exit 0; NumPy trapz deprecation warning only. 12 exact finite spacing cases, 4 deterministic floating coherence controls; no CI/Lean or physical validation. No claim of literature novelty.

## RESUME HERE — supersedes A3 next action
G1 remains OPEN. A4 localizes the actual rational-wave echo to high denominators b>sqrt(Y) plus the joint nonoscillatory term; the low sector already meets the desired local rate up to log factors. A5 shows precisely why generic frequency resolution cannot pay the remainder. Single next question for this lane: exploit exact signed c_b(y) correlations along close rational pairs (nonzero cross determinant small), without assuming RH, and check whether an arithmetic identity cancels the coherent contribution jointly with the constant sector. Coordinate with Cone Energy; manager owns BOARD and integration owns manuscript. Do not claim independent RH proof or change earlier research.
