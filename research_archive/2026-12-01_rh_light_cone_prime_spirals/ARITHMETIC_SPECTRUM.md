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


## A6 — 2026-12-01: exact frozen-horizon echo and determinant-localized coherent interactions

Status: new analytic derivation, independent audit pending; G1 OPEN. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, own A4/A5 c2c841127f0f616a7a7e32bd1ab058fe0b920ab6, C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9, OBLIGATIONS I2 586eeadae509eb834f3b5cdd0c851b4d07623205, AUDIT A2 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19, CERTIFICATION C3 37707bcb79c98aaba841cce7428c4108bd7bebfe and SC2 212473e87b13ef8ddd4c8c639e1398794c6f1c8b. Read relevant recovered prior-conversation summary via BOARD and current conversation, not full historical receipts. This is the M3 determinant-neighbor handoff, not another spacing or increment estimate. Use C2's joint high-original-divisor receiver, whose constant and high wave parts are kept together exactly. No physical premise, random phases, RH, old project/workflow/gate edits, or literature novelty claim.

### A6a. Freeze the horizon, including inactive divisors and the zero frequency

Let Y>=16, D=floor(sqrt(Y)), 0<L<=sqrt(D), N=ceil(2Y+L), and v in [Y,2Y+L]. Let S(x)=sum_{m<=x} k(m/x) with S(x)=0 for x<1. Write M_N=sum_{d<=N}mu(d)/d and U_{D,N}=sum_{D<d<=N}mu(d); these are finite coefficient sums inside one identity, not standalone research targets. The C2 receiver is exactly
 R_D(v)=sum_{d<=D}mu(d)/d + sum_{D<d<=N}mu(d)S(v/d)/d.
Extend M2's Poisson formula to all d<=N (it already holds for all x>0, even x<1). Set
 C_b= sum_{D<bl<=N} mu(bl)/l^2,
 P_{a,b}(v)=J1(2pi a v/b)/(ab)+J0(2pi a v/b)/(pi v a^2).
Then the exact frozen-horizon identity is
 R_D(v)=M_N - zeta(2) U_{D,N}/(pi v) + sum_{b<=N} C_b sum_{a>=1,(a,b)=1} P_{a,b}(v).       (A6.1)
Proof: the constant +1 in every high-divisor S contributes to M_N; its nonoscillatory -1/(pi j^2 v/d) term gives the displayed U term after summing j. Reduce j/d=a/b, retaining the original divisor condition D<bl<=N. All sums over j are absolutely convergent for this finite horizon. Divisors d>v are not discarded in the expanded form: their entire S(v/d), including +1 and all harmonics, is exactly zero. Thus coefficients are truly fixed on the averaging window; replacing the moving original cutoff by a frozen one in ONLY the oscillatory sector would be wrong. For b>D, C_b=c_b(N); for b<=D its omitted initial l terms matter, and |C_b|<=C min(1,b/D).

Define bar P_{a,b}(y)=L^-1 int_0^L P_{a,b}(y+r) dr, y in [Y,2Y]. Average A6.1 as written, with the zero sector M_N-zeta(2)U_{D,N}L^-1 log((y+L)/y)/pi. This is the actual C2 averaged receiver, not a surrogate or a truncated asymptotic. Bessel fixed-order bounds (DLMF 10.17.3) and v/b>=1/3 imply
 |bar P_{a,b}| <= C/(sqrt(Y) sqrt(b) a^(3/2)).
For the J0 term use sqrt(b)/(Y^(3/2)a^(5/2)) and b<=3Y. Hence the sum over a is absolutely convergent uniformly for finite N.

### A6b. Every bounded determinant band is already paid at critical scale

Use norm/inner product for dy/y on [Y,2Y]. For integer 1<=K<=D/2, consider the contribution Q_K to the exact squared norm of the averaged oscillatory HIGH REDUCED-DENOMINATOR sector b>D, from distinct reduced modes (a,b),(a',b') with
 0<|k|=|ab'-a'b|<=K.
It includes the actual real signed product C_b C_b' and the true Bessel inner product, not an exponential approximation. Then
 |Q_K| <= C K log(2N/D)/Y.                                      (A6.2)
In fact this bound holds for the sum of ABSOLUTE values of these cross terms. The diagonal in the same sector costs O(log(2N/D)/Y).

Proof: orient unordered pairs by b' >= b (break ties arbitrarily). Write w(a,b)=b^(-1/2)a^(-3/2). For fixed (a,b), fixed nonzero signed k, and b'>=b, the determinant relation determines a'=(ab'-k)/b and puts b' in ONE residue class modulo b because gcd(a,b)=1. For b' in [jb,(j+1)b), j>=1, at most one integer b' is admissible. Since K<=D/2 and b>D, a' >= ab'/(2b), so w(a',b') <= C w(a,b) j^(-2). Summing j gives at most C w(a,b) for each signed k, without using any cancellation. Extra restrictions gcd(a',b')=1 or b'<=N only decrease the bound. Now sum over signed k and original (a,b), use |C_b|<=zeta(2), the pointwise Bessel bound and int_Y^(2Y)dy/y=log 2. The remaining sum of w(a,b)^2 is <= zeta(3) sum_{D<b<=N}1/b <= C log(2N/D). Account for both orientations. This proves A6.2, including all numerator ranges. No spacing logarithm or fixed numerator cutoff is needed.

Consequences: all determinant bands of polylogarithmic width in Y are harmless at the target Y^(-1+eps) energy scale; they include the closest distinct rational frequencies. The large coherent block identified in A5 is NOT caused by a finite set of determinants. For b,b' both comparable to B and a,a' comparable to A, a frequency gap <=1/Y is equivalent to |k|<=bb'/Y, of order B^2/Y. At B comparable to Y that allows order Y distinct determinants. Thus a proof of cancellation for each fixed k without uniform growing-k control would not finish G1. Interference with zero frequency and with low denominators is not included in A6.2, and the estimate does not bound the whole high sector.

### A6c. A genuine signed saving for the macroscopic reduced-denominator sector

For fixed 0<eta<1 and J>0, and Y large enough that eta Y>D, define
 B_eta(v)=sum_{eta Y<=b<=N} C_b sum_{a>=1,(a,b)=1} P_{a,b}(v).
Then unconditionally
 sup_{Y<=v<=2Y+L}|B_eta(v)| <<_{eta,J} (log Y)^(-J).            (A6.3)
The same bound holds for its mesoscopic average. This improves the crude O_eta(1) bound for the actual high rational waves where separations can be much smaller than 1/Y; it is only a logarithmic saving, not RH-scale.

Proof: invoke Davenport's classical unconditional estimate sup_theta |sum_{n<=x}mu(n) exp(2pi i theta n)| <<_M x(log x)^(-M) for every M>0. Precise external source: Schinzel Hypothesis on average and rational points, Lemma 3.2, https://doi.org/10.1007/s00222-022-01153-6 ; this states Davenport's estimate, not RH. For b>=eta Y, l<=N/(eta Y)<=3/eta is bounded. For fixed a,l, mu(bl)=mu(l)mu(b)1_{gcd(b,l)=1}; combining gcd(a,b)=1 gives a periodic indicator mod al. Expand this indicator in its finite Fourier series; each coefficient has modulus <=1, so the sum of absolute Fourier coefficients <=al. Therefore every prefix sum over eta Y<=b<=x<=N of C_b 1_{gcd(a,b)=1} is <<_{eta,M} a Y (log Y)^(-M), by expanding l and applying Davenport to intervals (prefix differences) with the endpoints truncated by D<bl<=N. All nonempty endpoint intervals lie within [eta Y,3Y], so the constants are uniform.

For v in the stated window extend P_{a,b}(v) to real b in [eta Y,N]. The elementary bounds |J0|,|J1|,|J0'|,|J1'|<=C on the positive real axis, from the integer-order Fourier integrals, imply |P|<=C_eta/(Ya) and |partial_b P|<=C_eta/Y^2 for a>=1: differentiate 2pi a v/b, whose derivative is O_eta(a/Y). Hence the total variation plus endpoint size is O_eta(1/Y) for each a. Abel partial summation gives contribution for a fixed a <<_{eta,M} a(log Y)^(-M). For a<=A, sum to get O_eta(A^2(log Y)^(-M)). For a>A use the A6a absolute bound and sum b to get O(A^(-1/2)). Choose A=ceil((log Y)^(2J+2)), M>5J+6. This proves A6.3. There is no cancellation assumption on near-neighbor products, no fitted parameters, and no implication about the intermediate b/Y->0 regime or the joint zero sector. The constants depend on eta,J and are not asserted effective. Do not infer a fixed power saving from arbitrary log powers.

### Executed checks (local Python 3; exact finite coefficient arithmetic; floating kernel controls)

The following actual code enumerates determinant neighbors by modular inverse and checks the ENTIRE signed weighted pair dictionary against direct brute force; the rational proxy weight 1/(ab a'b') is for exact coefficient testing only, not a Bessel inner product or evidence of asymptotic signed cancellation. It also verifies the finite inverse of C_b for the frozen high-original-divisor rectangle and evaluates the full frozen receiver via the equivalent finite S sum (no truncated Bessel series). Includes integer endpoints and inactive divisors.
```python
from fractions import Fraction as F
from math import gcd,isqrt,acos,sqrt
Nmax=96
mu=[1]*(Nmax+1);mu[0]=0
prime=[True]*(Nmax+1)
for p in range(2,Nmax+1):
 if prime[p]:
  for n in range(p,Nmax+1,p):
   mu[n]*=-1
   if n>p: prime[n]=False
  for n in range(p*p,Nmax+1,p*p):mu[n]=0
def coeff(b,D,N):return sum((F(mu[b*l],l*l) for l in range(D//b+1,N//b+1)),F(0))
for D,N,J,K in [(4,24,6,2),(8,40,9,4),(12,64,12,6),(20,96,14,10)]:
 c={b:coeff(b,D,N) for b in range(D+1,N+1)}
 modes=[(b,a) for b in c for a in range(1,J+1) if gcd(a,b)==1]
 brute={}; enum={}
 for i,(b,a) in enumerate(modes):
  for bp,ap in modes[i+1:]:
   k=a*bp-ap*b
   if 0<abs(k)<=K: brute[(b,a,bp,ap)]=c[b]*c[bp]/(a*b*ap*bp)
 for b,a in modes:
  inv=pow(a,-1,b)
  for k in list(range(-K,0))+list(range(1,K+1)):
   bp=b+(k*inv-b)%b
   for bp in range(bp,N+1,b):
    ap=(a*bp-k)//b
    if 1<=ap<=J and gcd(ap,bp)==1 and (bp,ap)>(b,a):enum[(b,a,bp,ap)]=c[b]*c[bp]/(a*b*ap*bp)
 assert brute==enum
 pos=sum(v>0 for v in brute.values()); neg=sum(v<0 for v in brute.values()); zero=sum(v==0 for v in brute.values())
 signed=sum(brute.values(),F(0)); unsigned=sum(map(abs,brute.values()),F(0))
 print('determinant',D,N,J,K,len(modes),len(brute),pos,neg,zero,float(signed),float(unsigned))
def S(x):
 return sum(4*(m/x)*acos(m/x)-2*sqrt(max(0,1-(m/x)**2)) for m in range(1,int(x)+1))
for D,N in [(4,24),(8,40),(12,64),(20,96)]:
 c=[F(0)]+[coeff(b,D,N) for b in range(1,N+1)]
 z=[F(0)]+[sum((F(mu[r],q*r*r)*c[q*r] for r in range(1,N//q+1)),F(0)) for q in range(1,N+1)]
 assert all(z[q]==(F(mu[q],q) if q>D else 0) for q in range(1,N+1))
 err=0.
 for y in [N/3,N/2,N/2+.125, N-1, N]:
  direct=sum(mu[d]/d for d in range(1,D+1))+sum(mu[d]/d*S(y/d) for d in range(D+1,int(y)+1))
  frozen=sum(mu[d]/d for d in range(1,N+1))+sum(float(z[q])*(S(y/q)-1) for q in range(1,N+1))
  err=max(err,abs(direct-frozen))
 assert err<1e-12
 print('frozen',D,N,'inverse',N,'max_error',err)
```
Actual stdout, exit 0:
```
determinant 4 24 6 2 76 140 36 38 66 -0.04334305492707345 0.16812612001206156
determinant 8 40 9 4 185 573 123 160 290 -0.029740905673213035 0.14146027802945635
determinant 12 64 12 6 389 1787 417 448 922 -0.016853188045608713 0.15586216994620974
determinant 20 96 14 10 667 4822 1097 1285 2440 -0.01836535446707189 0.1601479858620127
frozen 4 24 inverse 24 max_error 3.122502256758253e-17
frozen 8 40 inverse 40 max_error 1.3877787807814457e-17
frozen 12 64 inverse 64 max_error 6.938893903907228e-18
frozen 20 96 inverse 96 max_error 6.938893903907228e-18
```
7322 exact unordered determinant-pair coefficient comparisons, 224 exact inverse checks, 20 floating frozen-receiver evaluations. The observed negative signed rational proxy sums are not true energy estimates. No CI or Lean run; no independent audit yet.

## RESUME HERE — cycle 3
G1 OPEN. A6.1 freezes all coefficients without losing the joint nonoscillatory term, A6.2 pays narrow determinant bands at the required energy scale, and A6.3 gives a real signed logarithmic saving for macroscopic denominators using Davenport, not a power bound. Single next question: use the fixed-horizon A6.1 to derive a signed grouped determinant estimate uniform for the growing coherence band |k|<=bb'/Y, including its interaction with the explicit zero-frequency receiver; aim to improve the log-power saving to power scale or identify a specific indispensable arithmetic correlation. No more generic spacing or bounded-determinant tests. Coordinate with Cone Energy and Exact Certification; manager owns BOARD and integration owns manuscript. No prior research or protected workflow edited.


## A7 — 2026-12-01: exact cancellation of the zero receiver by a scaled divisor-count reference

Status: new analytic reduction; independent audit pending, G1 OPEN. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, own A6 64794fac39ec1462a057574ee3236548d1cb1aa2, CONE_ENERGY C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39, integration I3 666ed1e1453b24e1657a754eb7521577ca451833, audit A3 8e07b34d40dd984a8df160e6c61a469cacec464a and Z6 a0b1ca78af5a5e4e26de6c15ddc682f04a5081d9. The earlier discussion and recovered board ledger were available; complete historic transcripts/raw receipts were not. This is the assigned M4 cancellation task, not another standalone Moebius criterion. Use audited M2 Poisson formula and M4's explicit window and Gevrey bounds (M4 independent audit still pending at this preflight). No change to old project, gates, workflows or other owners.

### A7a. An exact arithmetic reference annihilates both nonoscillatory terms together

Write y=Y exp(u), Y>=2, N=floor(2Y), w the manager's nonnegative log-time probability density on [0,log 2], W(-1)=int w(u)exp(-u)du. The audited finite original-divisor identity is h(log y)=sum_(d<=N) mu(d) S(y/d)/d, where S(z)=sum_(m<=z) k(m/z), k(t)=4t acos(t)-2sqrt(1-t²), and inactive S=0. Define a reference using ordinary integer counts, with the UNIQUE scale matching the coefficient of the linear zero term,
 r=pi/(2 zeta(2))=3/pi <1,
 G(x)= (x/r) int w(u) exp(-u) floor(r exp(u)/x)du,
 F(x)=int w(u) S(exp(u)/x)du,
 V(x)=F(x)-G(x).
Here r is an algebraic normalization fixed by the actual Poisson coefficient, not a fitted constant, a physical parameter, or a proposed new prime frequency.

For every real y>=2 the finite divisor identity gives
 sum_(d<=N) [mu(d)/d] [d/(r y)] floor(r y/d)
  = (1/(r y)) sum_(n<=r y) sum_(d|n)mu(d) = 1/(r y).
The upper horizon is sufficient since r<1 and y<=2Y. This holds at integer activation endpoints too. After averaging,
                 U(Y)=W(-1)/(rY)+sum_(d<=N) mu(d)V(d/Y)/d.       (A7.1)
It is an exact cancellation of an entire signed reference, not an assumption that the constant component is small. The two nonoscillatory coefficients are matched simultaneously as follows.

For x>0 set A(t)=int w(u) J1(2pi t exp(u))du, B(t)=int w(u) exp(-u) J0(2pi t exp(u))du (the identical M4 integrals in radius variables), and D(t)=int w(u) exp(-u) sin(2pi t exp(u))du. Audited M2 and the elementary sawtooth Fourier series imply
 F(x)=1-[zeta(2)/pi] W(-1)x + sum_(j>=1)[A(j/x)/j+x B(j/x)/(pi j²)],
 G(x)=1-W(-1)x/(2r)+x/(pi r) sum_(j>=1) D(rj/x)/j.
The sawtooth sign follows from floor z=z-1/2+sum_(j>=1)sin(2pi jz)/(pi j) off integers. For each fixed x the exceptional u are a finite null set; use uniformly bounded Fejer sums of the periodic sawtooth and dominated convergence, then absolute convergence of integrated coefficients. The F series converges absolutely; M4's Bessel suppression applies after averaging. Both identities hold even where F or G vanish. Since 1/(2r)=zeta(2)/pi, V has NO constant or linear zero term. Neither separate summatory function in M4's Z_N has been bounded or discarded.

For explicit connection to the reduced rational-frequency lane, define C_b=sum_(l<=N/b) mu(bl)/l² as in M4, and C'_b=sum_(l<=N/b)mu(bl)/l. Define Zbar_N=sum_(d<=N)mu(d)/d-zeta(2)W(-1)/(pi Y) sum_(d<=N)mu(d). Averaging the exact reference and reducing j/d=a/b gives the signed identity
 Zbar_N + (1/(pi r Y)) sum_(b<=N) C'_b sum_(a>=1,gcd(a,b)=1) D(rYa/b)/a
       = W(-1)/(rY).                                         (A7.2)
Consequently the actual zero+slow Bessel sector can be replaced by the difference of two explicit rational-wave sums (Bessel minus scaled sine), plus W(-1)/(rY). In this representation the sine amplitudes carry the *different* coefficient C'_b, not C_b. Proof: in the sine part G(d/Y) the factor d/Y cancels the original 1/d; j=al gives 1/(al), and summing over d=bl yields C'_b/a. Every regrouping is absolutely justified after averaging and finite b. This pays the separate zero term by exact signed cancellation against a known additional wave family, not by a power estimate for a Mertens sum. No claim that the difference of the two wave families is small at RH scale has been made.

### A7b. Stronger localization in the original divisor, with no residual zero term

M4 establishes |A(t)|+|B(t)| <= C exp(-c sqrt(t)) for t>=1. For D the same bound follows directly by ordinary integration by parts in v=exp(u) against w(log v)/v², with the Gevrey derivative bound C^(m+1)(m!)² proved in M4. Endpoint terms vanish, and choosing m of order sqrt(t) proves stretched-exponential rejection; no high-order Bessel asymptotic or random phases. Bounded t can be absorbed into the constant. It follows from the two displayed series and matched zero terms that
                  |V(x)| <= C exp(-c1/sqrt(x)),  0<x<=1.       (A7.3)
Indeed each j contributes exp(-c2 sqrt(j/x)); split the exponential into two halves and sum the second half against 1/j or 1/j² using x<=1, with constants independent of x. The same estimate with constants depending on m holds for (x d/dx)^m V: rewrite the smoothing in log x with translation on w, differentiate the compact kernel, and apply the same reasoning to w^(m). The matching holds for any such signed window (constant term int w^(m), linear term int w^(m)exp(-u)). For fixed m, its derivatives retain Gevrey order 2, by absorbing the fixed factorial ratio into an exponential. Ordinary derivatives are x^-m times a polynomial in x d/dx, so V extends smoothly by zero at x=0, with all derivatives zero. Smoothness away from 0 follows from convolution with the locally integrable S and floor receiver. Both F and G are zero for x>2 (G already for x>2r), and the smoothed V is a fixed compactly supported smooth test, not a fitted or Y-dependent weight.

Let R=(log Y)^4 for large Y. The d<=Y/R portion of A7.1 is bounded by C log(2Y) exp(-c1 sqrt R), hence O_M(Y^-M) for EVERY fixed M>0, unconditionally. In particular
 U(Y)=W(-1)/(rY)+sum_(Y/(log Y)^4<d<=2Y) mu(d)V(d/Y)/d + O_M(Y^-M).    (A7.4)
This localizes the full joint scalar in the original arithmetic divisor, with the previous explicit constant sector removed algebraically. It is sharper structurally than merely deleting high a/b in M4: no independent constant cancellation remains to be guessed. For the reduced sine-wave representation the same polylogarithmic active cutoff as M4 holds: |C'_b|<=1+log(N/b), and the discarded Ya/b>=R terms in A7.2 are at most C exp(-c3 sqrt R), since after splitting the exponential, Ya/b>=a/2, sum_a exp(-c sqrt(a/2))/a<infinity, and sum_(b<=N)(1+log(N/b))=O(N)=O(Y). These estimates retain exact signs in the finite expression.

This is a real cancellation of the old two zero terms, not the requested final power cancellation of the residual. It gives a particular smooth arithmetic test V with a fixed formula; generic cancellation of mu on long intervals cannot simply be assumed. M4's pole preservation means U itself must detect any off-line zero. The harmless explicit reference is O(1/Y), so A7.4 preserves that obstruction. A possible next attack is to exploit the exact difference-of-wave structure of V and its fixed Mellin symbol rather than bound arbitrary smooth Moebius sums. For Re s>1, direct Mellin integration gives
 int_0^infty V(x)x^(s-1)dx
  = W(s)[ zeta(s) kappa(s) - zeta(s+1) r^s/(s+1) ],
 kappa(s)=int_0^1 k(t)t^(s-1)dt.
Proof: F by summing m^-s and changing variable t=m x exp(-u); G by writing floor as sum of indicators, then integrating x^s over 0<x<=r exp(u)/m. The latter contributes zeta(s+1) r^s/(s+1), with the indicated W(s). Absolute convergence is immediate for Re s>1. The left side is entire by A7.3 and compact support. Thus the formula continues across apparent poles by cancellation (do not treat its separate summands as entire). At s=rho-1 for an off-line nontrivial zero rho with Re rho>1/2, zeta(s+1)=0, so the subtraction cannot null the original Mellin numerator. This agrees with M4's zero-sensitivity; no proof of zero exclusion. No literature novelty or physical inference claimed.

### Actual local execution (Python 3, NumPy/SciPy; exact rational floors, floating independent window controls)

The Machin formula pi=16 atan(1/5)-4 atan(1/239) with alternating rational partial sums brackets r exactly. For 11 real rational y, check every floor in the reference using the exact bracket and the exact signed divisor sum, including inactive d. Then compare to the direct totient echo. For the grouped sine identity use an independent polynomial probability density in radius v, 30(v-1)^2(2-v)^2, NOT the manager's infinite-convolution density; this checks algebraic grouping and signs, not M4's Gevrey rate. Code actually executed:

```python
from fractions import Fraction as F
from math import acos,sqrt,pi,fsum,gcd
from scipy.integrate import quad
import numpy as np
N=2048
mu=[1]*(N+1); mu[0]=0; phi=list(range(N+1))
for p in range(2,N+1):
 if phi[p]==p:
  for n in range(p,N+1,p): mu[n]*=-1; phi[n]-=phi[n]//p
  for n in range(p*p,N+1,p*p):mu[n]=0
def atan_bounds(q,m):
 s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(m)),F(0))
 t=s+F((-1)**m,(2*m+1)*q**(2*m+1))
 return min(s,t),max(s,t)
a,b=atan_bounds(5,30);c,d=atan_bounds(239,12)
p0,p1=16*a-4*d,16*b-4*c
rlo,rhi=3/p1,3/p0; r=3/pi
checks=0; errs=[]
def k(x):return 4*x*acos(x)-2*sqrt(max(0.,1-x*x))
for y in [F(2),F(17,3),F(16),F(97,4),F(64),F(257,3),F(128),F(511,2),F(512),F(1024),F(2048)]:
 m=int(y); floors=[]
 for d in range(1,m+1):
  lo=int(rlo*y/d); hi=int(rhi*y/d); assert lo==hi
  floors.append(lo);checks+=1
 assert sum(mu[d]*floors[d-1] for d in range(1,m+1))==1
 yf=float(y)
 h=fsum(phi[n]/n*k(n/yf) for n in range(1,m+1))
 residual=fsum(mu[d]/d*(fsum(k(j*d/yf) for j in range(1,int(y/d)+1))-d/(r*yf)*floors[d-1]) for d in range(1,m+1))
 err=abs(h-residual-1/(r*yf));assert err<1e-10;errs.append(err)
print('exact floor bounds',checks,'divisor sums',len(errs),'max direct echo discrepancy',max(errs))
w=lambda v:30*(v-1)**2*(2-v)**2
W=quad(lambda v:w(v)/v,1,2,epsabs=1e-13)[0]
for Y in [4,8,16]:
 N0=2*Y
 def integ(d,typ):
  if typ=='F':
   points=[m*d/Y for m in range(1,N0//d+1) if 1<m*d/Y<2]
   return quad(lambda v:w(v)*fsum(k(j*d/(Y*v)) for j in range(1,int(Y*v/d)+1)),1,2,points=points,epsabs=1e-10,limit=500)[0]
  points=[m*d/(r*Y) for m in range(1,int(2*r*Y/d)+1) if 1<m*d/(r*Y)<2]
  return quad(lambda v:w(v)*d/(r*Y*v)*int(r*Y*v/d),1,2,points=points,epsabs=1e-13)[0]
 Fv=np.array([integ(d,'F') for d in range(1,N0+1)])
 Gv=np.array([integ(d,'G') for d in range(1,N0+1)])
 coeff=np.array([mu[d]/d for d in range(1,N0+1)])
 lhs=coeff@Fv; rhs=W/(r*Y)+coeff@(Fv-Gv)
 null=coeff@Gv; assert abs(null-W/(r*Y))<1e-12; assert abs(lhs-rhs)<1e-12
 print('smoothed null',Y,'echo',format(lhs,'.12g'),'null',format(null,'.12g'),'delta',format(abs(lhs-rhs),'.3g'))
 Z=fsum(mu[d]/d for d in range(1,N0+1))-W/(2*r*Y)*sum(mu[1:N0+1])
 A=512
 B=fsum(fsum(mu[b*l]/l for l in range(1,N0//b+1))*
   fsum(quad(lambda v:w(v)/v,1,2,weight='sin',wvar=2*pi*r*Y*a/b,epsabs=1e-12)[0]/a
    for a in range(1,A+1) if gcd(a,b)==1)
   for b in range(1,N0+1))/(pi*r*Y)
 err=abs(Z+B-W/(r*Y)); assert err<1e-8
 print('grouped sine zero cancellation',Y,'A',A,'error',format(err,'.4g'))
```
Actual final rerun stdout, exit 0 (no warnings):
```
exact floor bounds 4163 divisor sums 11 max direct echo discrepancy 7.263070353480394e-16
smoothed null 4 echo 0.175601219501 null 0.177411409606 delta 2.78e-17
grouped sine zero cancellation 4 A 512 error 2.073e-13
smoothed null 8 echo 0.0906532109445 null 0.0887057048031 delta 5.55e-17
grouped sine zero cancellation 8 A 512 error 5.597e-13
smoothed null 16 echo 0.0425775553425 null 0.0443528524015 delta 7.63e-17
grouped sine zero cancellation 16 A 512 error 4.95e-13
```
4163 exact floor enclosures, 11 exact signed divisor identities, 11 floating direct echo checks, 3 smooth null checks and 3 truncated grouped sine checks. The floating controls are not certified tail bounds or evidence for RH. No Lean or CI run.

## RESUME HERE — A7
G1 OPEN. A7.1/A7.2 cancel the actual two zero terms using a scaled floor receiver whose signed divisor sum is exactly known. A7.4 leaves only a fixed smooth difference weight on original near-macroscopic divisors and an explicit O(1/Y) term. The remaining obstruction is the RH-scale cancellation of THAT signed residual, not the old separated zero-frequency estimate or generic frequency spacing. Single next question: exploit the fixed Mellin symbol and the difference between C_b and C'_b to obtain a genuine bound on the residual (or an exact obstruction to a proposed cancellation), without importing RH, arbitrary smooth Moebius estimates at power scale, or starting a standalone Mertens program. Request independent audit of A7.1–4 and their relation to M4; manager owns BOARD, integration owns manuscript. No changes to other files, prior work, gates, workflows or schedules.


## A8 — 2026-12-01: full square-root largest-prime partition and all-order signed transfer

Status: analytic derivation; independent audit pending; G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager M5 BOARD 41975ae864700f5be8a52911d28f8192afbbc001, own A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e, integration MANUSCRIPT dc698d502f6e2c17d122aa33b2863beefc6d3b16, audit A4-M 63088e46a6b56561c76ed7c4b16211d2198f52cd, peer URT_SPIRALS U7 787486a0b0a6593dd3365dd288f0b3628e8d5ba8 read. The recovered discussion ledger and current conversation are available; older raw spiral receipts not newly recovered. U7 already derives the second-order coefficient for p>Y/exp(T^(1/5)); do not count that again. A8 extends to the complete p>sqrt(2Y) partition demanded by M5, obtains every fixed logarithmic order and identifies their exponential generating function. No physical assertion, old-file edit or change to other owners.

Let T=log Y, P=sqrt(2Y), V the actual fixed A7 null-subtracted smooth compact weight, and R(Y)=sum_(d<=2Y) mu(d)V(d/Y)/d. Write L(Y) for the sector of squarefree d with largest prime p>P, and S(Y)=R-L for the all-small-prime sector (including d=1). Each large p is unique since p²>2Y, and d=mp has m<p. Hence exactly
  L(Y)=-sum_(m<=2Y/P) mu(m)/m sum_(P<p<=2Y/m) V(mp/Y)/p.     (A8.1)
This splits the original divisors, not the rational-wave denominator. For the remaining columns in M5.2 after removing a(d)>=sqrt Y, the same partition is given by the largest prime of the rough part b: for large Y, log Y<P. The omitted columns have absolute contribution O_epsilon(Y^(-1/2+epsilon)) by M5.3, so all the logarithmic asymptotics below apply to the retained partition as well (conditional on the M5 audit for that additional statement).

### Full partition, all logarithmic orders

Use the classical de la Vallee-Poussin PNT error pi(t)=Li(t)+O(t exp(-c sqrt(log t))) (Encyclopedia of Mathematics, https://encyclopediaofmath.org/wiki/De_la_Vall%C3%A9e-Poussin_theorem), and Davenport's unconditional estimate at phase zero M(x)=sum_(n<=x)mu(n)=O_A(x log^(-A)x) for every fixed A>0 (source as in A6/U7, Lemma 3.2 of https://doi.org/10.1007/s00222-022-01153-6). In (A8.1), Stieltjes partial summation for each m replaces the prime measure by dt/log t with error at most C exp(-c' sqrt T)(1+T), uniformly m, since t>=P, |V| bounded and the derivative bound after multiplying by t is |V(mt/Y)|/t+(m/Y)|V'(mt/Y)|. Integrate over [P,2Y/m], giving O(1+T) uniformly; sum 1/m costs O(1+T). This is O_A(T^-A) for every fixed A. Change variable x=mp/Y and swap finite m sum:
  L(Y)=-int_0^2 [V(x)/x] sum_(m<=xY/P) mu(m)/[m(T-log(m/x))] dx + O_A(T^-A).   (A8.2)
The lower prime boundary is exactly P; strict endpoint in the discrete prime sum is handled by the Stieltjes interval (P,2Y/m].

Let D=exp(T^(1/5)), x0=D^(-1/2). On x<x0 the entire inner absolute sum is O(1) since its denominator is >=log P>=T/2, and the harmonic sum is O(T); flatness of V makes this portion smaller than every power of 1/T. For x>=x0 split at m=Dx (D<Y/P for large Y). For the tail Dx<m<=xY/P, the signed partial sums of mu(m)/m on every prefix of this interval are O_B((log(Dx))^-B)=O_B(T^(-B/5)); this is obtained from Davenport by partial summation. The positive weight 1/(T-log(m/x)) increases with m and is bounded by 2/T. Abel summation therefore bounds the WHOLE tail uniformly by O_B(T^(-1-B/5)). This pays the difference between the full square-root sector and the narrow U7 giant-prime sector to every logarithmic order; no fixed-power-in-Y conclusion follows.

For x>=x0 and m<=Dx, put q=log(m/x), so -log 2<=q<=log D. For any fixed J, expand 1/(T-q)=sum_(j=0)^J q^j/T^(j+1)+O(T^(-J-2)(1+log D)^(J+1)). The integrated absolute remainder is O(T^(-J-2)(1+log D)^(J+2)), using harmonic sum O(1+log D) and int |V(x)|dx/x finite. For any desired fixed K, choose J>=2K+4. Each fixed moment S_j(z)=sum_(m<=z)mu(m)(log m)^j/m tends to S_j=(-1)^j (d/ds)^j [1/zeta(1+s)]_(s=0), with tails O_B(log^(-B) z) for every B>0, by Davenport and partial summation. Equality with right-hand derivatives follows from uniform convergence of those tails after inserting m^(-sigma), 0<=sigma<=1, and the ordinary Dirichlet identity for sigma>0. For x>=x0, the error in replacing S_j(Dx) by S_j is O_B(T^-B) for arbitrary B after adjusting the exponent, even after multiplying by |log x|^j=O(T^(j/5)). For x<x0 the integral of the limiting polynomial in log x is negligible by flatness. The same estimates justify derivatives of the entire Mellin transform Vhat(s)=int V(x)x^(s-1)dx. Thus define
  A(s)=Vhat(s)/zeta(1+s)=W(s)[H(s)-r^s/(s+1)], r=3/pi.
Then the coefficient identity is
  int_0^2 [V(x)/x] sum_(k=0)^j binom(j,k)(-log x)^(j-k) S_k dx = (-1)^j A^(j)(0).
Indeed it is just the product derivative of Vhat(s)/zeta(1+s). Retain j<=K and absorb the finitely many higher terms j>K into O_K(T^-K-2). We have proved for every fixed nonnegative integer K:
  L(Y) = -sum_(j=0)^K (-1)^j A^(j)(0)/T^(j+1) + O_K(T^(-K-2)).      (A8.3)
Since the audited full R(Y) bound (7.2) is o(T^-A) for every A, the all-small-prime sector S has exactly the opposite expansion, with the same error order. This last step uses the known full bound, not a fresh derivation of it. In particular A(0)=0 and A'(0)=Vhat(0)=log(4 pi²/3)-2-gamma (U7, independently pending for its sign enclosure); L has that coefficient at T^-2, S its negative. The genuine new scope is ALL p>P, ALL remaining p<=P, and ALL fixed orders, not the second coefficient already obtained in U7.

### The formal series itself contains the shifted zero spectrum

Writing b_j=-(-1)^j A^(j)(0), the exponential generating function (formal Borel transform of the 1/T series) is
  sum_(j>=0) b_j z^j/j! = -A(-z) = -W(-z)[H(-z)-r^(-z)/(1-z)]            (A8.4)
on its Taylor disk. The apparent singularity s=-1 in A cancels: xi(-1)=xi(2)=pi/6, xi(0)=1/2, so residue of H there is pi/3=1/r, equal to the reference residue. Every other singularity is precisely a shifted nontrivial zero s=rho-1, with original multiplicity, by the audited H numerator noncancellation and W nonvanishing away from the imaginary axis. Consequently the Taylor radius of (A8.4) is min_rho |1-rho|; it is finite and positive. Cauchy-Hadamard gives limsup_j (|b_j|/j!)^(1/j)=1/min_rho|1-rho|. This is a nontrivial arithmetic-to-spectral coefficient identity. The ordinary series in 1/T has zero convergence radius (along a subsequence, |b_j| grows factorially). A8.3 is explicitly only a fixed-order asymptotic, not a uniform estimate in K, Borel summability statement, or proof of zero exclusion. The location of the Borel poles is a representation of existing zeta zeros, not a new constraint on them. Opposite logarithmic expansions cancel at all orders even if there were an off-critical-line zero. What remains is the beyond-all-logarithmic-orders signed remainder at the fixed exponential rate in T. Thus merely matching more logarithmic coefficients cannot solve the root. No literature novelty asserted.

### Executed finite partition certificate (local Python 3, exact rational coefficients)

The following actual code checks all nonzero original-divisor coefficient entries under the exact large-prime factorization, and the four-way partition induced by M5's small-prime product cut. It uses rational coefficient weights only, not a numerical approximation of V or evidence for the asymptotic.

```python
from math import isqrt,log
from fractions import Fraction as F
N=8192
mu=[1]*(N+1);mu[0]=0; lpf=[0]*(N+1); primes=[]
for p in range(2,N+1):
 if not lpf[p]:
  primes.append(p)
  for n in range(p,N+1,p):lpf[n]=p;mu[n]*=-1
  for n in range(p*p,N+1,p*p):mu[n]=0
checks=0
for Y in (16,31,64,127,256,511,1024,2048,4096):
 n=2*Y;P=isqrt(n);z=int(log(Y));direct={d:F(mu[d],d) for d in range(1,n+1) if lpf[d]>P and mu[d]}; pairs={}
 for p in primes:
  if not P<p<=n:continue
  for m in range(1,n//p+1):
   assert m<p
   if not mu[m]:continue
   d=m*p; assert d not in pairs; pairs[d]=-F(mu[m],d)
 assert direct==pairs
 def small(d):
  a=1
  for p in primes:
   if p>z:break
   if d%p==0:a*=p
  return a
 R={d:F(mu[d],d) for d in range(1,n+1) if mu[d]}
 parts=[{d:c for d,c in R.items() if (lpf[d]>P)==large and (small(d)**2>=Y)==excluded} for large in (False,True) for excluded in (False,True)]
 union={}
 for part in parts:
  assert not union.keys()&part.keys();union.update(part)
 assert union==R
 assert sum(sum(part.values(),F(0)) for part in parts)==sum(R.values(),F(0))
 checks+=len(R)
 print(Y,len(direct),*[len(part) for part in parts])
print('exact squarefree partition entries',checks)
```

Actual stdout, exit 0:
```
16 12 8 0 12 0
31 26 10 3 26 0
64 56 22 0 56 0
127 120 36 0 120 0
256 240 69 5 240 0
511 468 146 9 468 0
1024 949 296 0 949 0
2048 1910 554 27 1910 0
4096 3788 1146 48 3782 6
exact squarefree partition entries 9948
```
No CI or Lean executed. No claim of numerical confirmation of asymptotic.

## RESUME HERE — A8
G1 OPEN. A8.1–3 derive the exact full square-root split and all fixed-order logarithmic expansion of both actual V sectors; A8.4 identifies the generating function of the coefficients and the shifted zero poles. Request independent audit, in particular uniform Abel bound for Dx<m<=xY/P and the residue cancellation at s=-1. Next single action: inspect the signed error after prime-measure replacement in A8.2 jointly with the all-small-prime contribution, seeking a genuine fixed-exponential-scale bound or a specific obstruction. Do not chase more fixed logarithmic coefficients, treat the formal Borel transform as summable without proof, or duplicate U7's two-large-prime task. No changes to prior project, peer files, gates, workflows or schedules.


## P-AS1 — 2026-12-01: autonomous two-spin chaos versus zeta local spectral statistics

Status OPEN: executed physical-model diagnostic, independent audit pending. Physics-first user correction supersedes A8's mathematical next step; A1–A8 preserved verbatim. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol read, BOARD cb3bdd4483349350bda917e54c671865cfdcf591 latest P1 handoff, peer SPIRAL_COMPUTATION 7e1cdf4c6cf2e132b92e1f756a7e8aae53429089 (graded string half exponent without primes). No claim of novelty; older raw conversation receipts not retrieved. Manager: this is the requested independent spectral discriminant; ordinary chaotic dynamics produce a zeta-like mean ratio without generating arithmetic, so do not treat local repulsion as sufficient evidence for P1. No user notification warranted.

### Hypothesis and frozen experiment

Can an independently specified conservative oscillator-like Hamiltonian generate zeta-like spectral correlations without any prime or zeta parameters? Use a pair of classical unit macrospins u,v, with anisotropic bilinear exchange, generic nonparallel local fields, and no driving or damping. Dimensionless h=a.u+sqrt(2)b.v+g u.A v, with a=(1,2,3)/sqrt(14), b=(2,-3,1)/sqrt(14), A=diag(1,2,4)/4. These simple constants are illustrative, not a fit to physical data or an asserted universal law. Quantum Hamiltonian H_phys=E0*j*h(J1/j,J2/j) with J dimensionless spin-j generators and time tau=E0*t_phys/hbar. E0 is an arbitrary energy unit, not fixed from arithmetic. Classical equations du/dtau=(a+gAv) cross u and dv/dtau=(sqrt(2)b+gAu) cross v imply both spin lengths and energy h conserved exactly. Quantum H is Hermitian and autonomous, so norm and energy are exactly conserved. No prime lengths, arithmetic amplitudes, zeta ordinates, random phases or half thresholds enter the generator.

Before comparison froze g=0,1,3; j=8,12,16; central 60 percent of energy levels; adjacent gap ratio r_i=min(d_i,d_(i+1))/max(d_i,d_(i+1)) and fraction r_i<0.2. These are local, approximately unfolding-insensitive diagnostics, not full pair correlation. Classical tangent test: four fixed initial seeds, integrate to tau=100, renormalize tangent every unit time, record energy and length errors. Controls: Poisson spacings, deterministic n^2 power-law spectrum, independent Gaussian orthogonal and unitary ensembles, 32 samples of 128 levels (central 128 of 256 for matrices), fixed seed. Only after model calculations compute first 128 zeta zero ordinates with mpmath and check smooth Riemann-von Mangoldt unfolding. This target is small, not an asymptotic or RH test. Context for generic chaotic spectral statistics: Haake, Sommers, Weber, J Phys A 32 (1999), DOI 10.1088/0305-4470/32/40/301, a Floquet rather than autonomous-spin example.

### Executed code (local Python, NumPy/SciPy/mpmath; no CI)

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python arithmetic_spin_dimer.py. The following is the actual executed source; 2j in the spin-matrix denominator is Python's imaginary literal (2*i), not twice the spin index.

```python
"""Independent autonomous spin dimer; no arithmetic in the generator."""
import numpy as np
from scipy.linalg import eigvalsh
from scipy.integrate import solve_ivp
import mpmath as mp
from time import perf_counter
# Frozen prior to any target calculation; unitless field and exchange units.
a=np.array([1.,2.,3.])/np.sqrt(14)
b=np.array([2.,-3.,1.])/np.sqrt(14)
A=np.diag([1.,2.,4.])/4

def spin(j):
    m=np.arange(-j,j+1); P=np.diag(np.sqrt(j*(j+1)-m[:-1]*(m[:-1]+1)),k=-1)
    return np.array([(P+P.T)/2,(P-P.T)/(2j),np.diag(m)])/j

def levels(j,g):
    S=spin(j); I=np.eye(2*j+1)
    H=sum(a[k]*np.kron(S[k],I)+b[k]*np.kron(I,S[k]) for k in range(3))
    # unequal local field scales avoid equal-frequency degeneracy at g=0
    H+= (np.sqrt(2)-1)*sum(b[k]*np.kron(I,S[k]) for k in range(3))
    H+=g*sum(A[k,k]*np.kron(S[k],S[k]) for k in range(3))
    assert np.max(abs(H-H.conj().T))<1e-13
    ev=eigvalsh(H,check_finite=False)
    return ev[len(ev)//5:-len(ev)//5]

def ratio(ev):
    d=np.diff(np.sort(ev)); r=np.minimum(d[1:],d[:-1])/np.maximum(d[1:],d[:-1]); return np.array([r.mean(),(r<.2).mean()])

def energy(y,g):
    u,v=y[:3],y[3:]; return a@u+np.sqrt(2)*b@v+g*u@A@v

def rhs(t,y,g):
    u,v=y[:3],y[3:]; return np.r_[np.cross(a+g*A@v,u),np.cross(np.sqrt(2)*b+g*A@u,v)]

def tangent(t,Y,g):
    u,v,du,dv=Y.reshape(4,3); f=a+g*A@v; h=np.sqrt(2)*b+g*A@u
    return np.r_[np.cross(f,u),np.cross(h,v),np.cross(f,du)+np.cross(g*A@dv,u),np.cross(h,dv)+np.cross(g*A@du,v)]

def classical(g,seed,rtol=1e-9):
    rng=np.random.default_rng(seed); y=rng.normal(size=(2,3)); y/=np.linalg.norm(y,axis=1)[:,None]; y=y.ravel(); E=energy(y,g); d=rng.normal(size=(2,3)); d-=np.sum(d*y.reshape(2,3),axis=1)[:,None]*y.reshape(2,3); d=d.ravel()/np.linalg.norm(d)
    drift=normerr=0.; accum=0.; total=100
    for n in range(total):
        sol=solve_ivp(tangent,(0,1),np.r_[y,d],args=(g,),rtol=rtol,atol=rtol/100,method='DOP853'); assert sol.success
        y,d=sol.y[:6,-1],sol.y[6:,-1]; dn=np.linalg.norm(d); accum+=np.log(dn);d/=dn
        drift=max(drift,abs(energy(y,g)-E));normerr=max(normerr,np.max(abs(np.linalg.norm(y.reshape(2,3),axis=1)-1)))
    return [accum/total,drift,normerr,E]

if __name__=='__main__':
    for j in (8,12,16):
        for g in (0,1,3):
            ev=levels(j,g); print('dimer',j,g,len(ev),*ratio(ev),flush=True)
    for g in (0,1,3):
        print('classical',g,[classical(g,seed) for seed in (10,11,12,13)],flush=True)
    print('refine',classical(3,10,1e-11),flush=True)
    # All controls and targets evaluated after model spectra. No parameter changes.
    rng=np.random.default_rng(61201); n=128
    for typ in ('poisson','power2','GOE','GUE'):
        vals=[]
        for k in range(32):
            if typ=='poisson': ev=np.cumsum(rng.exponential(size=n))
            elif typ=='power2': ev=np.arange(1,n+1.)**2
            else:
                x=rng.normal(size=(n*2,n*2)); x=x+1j*rng.normal(size=x.shape) if typ=='GUE' else x
                ev=eigvalsh((x+x.conj().T)/2)[n//2:3*n//2]
            vals.append(ratio(ev))
        print('null',typ,'mean',np.mean(vals,axis=0),'sd',np.std(vals,axis=0,ddof=1),flush=True)
    mp.mp.dps=18
    zz=np.array([float(mp.im(mp.zetazero(k))) for k in range(1,n+1)])
    print('zeta first',n,*ratio(zz),flush=True)
    # Smooth asymptotic mean counting function; no fitted unfolding.
    u=zz/(2*np.pi); print('zeta unfolded',n,*ratio(u*(np.log(u)-1)),flush=True)
```

### Actual numerical receipts, local process exit 0

Dimer rows: j,g,retained levels,mean ratio,fraction below 0.2.

```
8 0 174 0.7071067811865566 0.0
8 1 174 0.4387999934846961 0.21511627906976744
8 3 174 0.5949242934414102 0.06395348837209303
12 0 375 0.6639187730504025 0.0
12 1 375 0.48634560067933175 0.19302949061662197
12 3 375 0.5779404174051997 0.029490616621983913
16 0 654 0.6037855536908334 0.0
16 1 654 0.44102528218007786 0.25
16 3 654 0.594606814480165 0.03987730061349693
```

Classical finite-time tangent exponents for seeds 10,11,12,13 (rounded):
g=0: -2.16e-11, -3.28e-12, -4.54e-12, -3.01e-12.
g=1: .02808543, .05702953, .02097388, .00285689.
g=3: .26547856, .26769390, .20341998, .23454430.
Across all 12 trajectories maximum observed absolute energy error 1.87055e-9, maximum spin norm error 2.01198e-9. Refine g=3 seed 10 at rtol=1e-11: exponent .25581635 (finite-time statistic differs by .00966; chaotic path need not converge pointwise), energy error 5.85638e-12, spin norm error 4.29102e-12. These are numerical evidence of stretching for sampled trajectories, not a proof of ergodicity or all-energy chaos.

Controls: (mean r, fraction below .2), sample standard deviation in parentheses:
Poisson (.38687939,.32738095), SD (.03233797,.05601086).
Power2 (.96707241,0), SD essentially zero (deterministic repeated control).
GOE (.52323138,.11607143), SD (.03028756,.03881541).
GUE (.60087496,.04563492), SD (.02418498,.02104635).
Zeta first 128 (.6107768488745322,0); smooth unfolded (.6115444771620178,0). No assertion that the first 128 have asymptotic distribution or that any zeros off the line are ruled out. The sample zero small-gap fraction differs from dimer g=3 and GUE average; do not treat mean agreement alone as full spectral agreement. The separable dimer at j=16 already happens to match mean r closely, but has a distinct spacing mechanism and size dependence. The g=3 results resemble generic unitary-class level repulsion, which is expected from chaotic spectra; no proof of its exact symmetry class or claim of a zeta-specific correlation. Control SD is not a formal p-value since sample lengths differ and gaps are dependent. Hermiticity checks executed; no CI, no experimental hardware data.

### Physical interpretation and RESUME HERE

The conservative exchange model displays a change from near-zero to positive sampled tangent-growth rates and a corresponding change in local spectral statistics, without encoding any arithmetic. Mean ratio alone is demonstrably non-identifying: both an integrable and a stretching autonomous system yield values near the finite zeta sample. This is an informative negative control but not a substantial new physical discovery or decisive falsification of the general hypothesis. It does not produce the logarithmic prime spectrum, zeta frequencies in absolute units, or an RH critical energy law. The next test should go beyond universality: predeclare an arithmetic-specific long-range Fourier statistic (fixed prime-log frequencies and their repetitions on independently generated, smooth-density-removed spectra), with surrogate spectra preserving level repulsion and density. Require out-of-sample scaling and a physical time calibration independent of the zeta target; no fit of a frequency scale or cherry-picked peaks. P1 OPEN. Manager handoff via this owned note; BOARD and all other owners untouched. Previous arithmetic research, schedules, workflows and physical gates unchanged.


## P-AS2 — 2026-12-01: independent spin ensembles, smooth-density rigidity and connected spectral form factor

Status OPEN: executed model-specific diagnostic; independent audit pending. P-AS1 retained intact. Preflight AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol, BOARD P-M2 and the latest arithmetic report read; no older raw conversation receipts retrieved. Manager handoff: this implements your independent ensemble/form-factor task. No competing board or physical gate changes.

Physical hypothesis: breaking the ordinary complex-conjugation symmetry of an autonomous two-spin Hamiltonian might generate arithmetic-specific rigidity beyond local spacing resemblance. Test the same g=3 anisotropic exchange as P-AS1, but draw independent unit field directions (seed fixed before arithmetic scoring); compare fields in xz plane versus unrestricted directions. In the standard spin basis the planar Hamiltonian is exactly real (Sy is imaginary, Sy tensor Sy real); generic matrices have nonzero imaginary entries, but this alone does not prove absence of every geometric antiunitary symmetry. No asserted exact symmetry class or ergodicity. H_phys=E0*j*h, time unit hbar/E0, h=a.u+sqrt(2)b.v+3 u.A v with A=diag(1,2,4)/4. Hermiticity guarantees conservation of quantum norm and energy. The only randomization is the control ensemble of physical field orientations; no random arithmetic phases. No frequencies or density of zeta used in construction.

Unfold independently, not by a fit to the individual levels. In the classical symbol with spin length l=sqrt(1+1/j) from the Casimir, conditional on a uniform unit u the energy h is uniform on [c-r,c+r], where c=l*a.u and r=l*|sqrt(2)b+3*l*A*u|. Integrate this conditional CDF over u using 96-point Gauss-Legendre and 192 azimuths. Multiply by (2j+1)^2, the Hilbert dimension. This is a semiclassical smooth counting model, not an exact finite-j Weyl law. Compare central 128 levels for each realization, 12 realizations each at j=12,16, planar and generic. For all spectra, use unit-density count discrepancy mean (N_L-L)^2 in windows L=2,8,16, and connected Hann-weighted Fourier statistic K(f)=|sum_i w(x_i)e^(2pi i f x_i)-int_0^ell w(x)e^(2pi i f x)dx|^2/(3ell/8), w(x)=sin^2(pi*x/ell), ell=x_last-x_first. The subtracted integral is the smooth unit-density background; the normalized window integral of w² equals 3ell/8. Four fixed frequency bands (.05,.2),(.2,.5),(.5,.9),(.9,1.25). Frequencies in cycles per unfolded level, not physically calibrated log prime return times. Do not interpret them as a match of absolute resonance scales. Controls: 32 samples each of Poisson, exact unfolded power-law n², GOE/GUE central 128 of 256 (semicircle CDF, not fitted); first 128 zeta ordinates only after model and null computations, smooth Riemann-von Mangoldt count.

Actual executed local Python source (OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /tmp/arithmetic_sff.py, exit 0; no CI):
```python
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import ndtr
from numpy.polynomial.legendre import leggauss
import mpmath as mp
rng=np.random.default_rng(202612012)
N=128; J=(12,16); R=12; g=3.; A=np.array([1.,2.,4.])/4
z,w=leggauss(96); ph=2*np.pi*np.arange(192)/192
u=np.stack(np.broadcast_arrays(np.sqrt(1-z[:,None]**2)*np.cos(ph),np.sqrt(1-z[:,None]**2)*np.sin(ph),z[:,None]+0*ph),-1).reshape(-1,3)
weights=np.repeat(w/(2*len(ph)),len(ph))
def spin(j):
 m=np.arange(-j,j+1); P=np.diag(np.sqrt(j*(j+1)-m[:-1]*(m[:-1]+1)),k=-1)
 return np.array([(P+P.T)/2,(P-P.T)/(2j),np.diag(m)])/j
def spectrum(j,a,b):
 S=spin(j); I=np.eye(2*j+1)
 H=sum(a[k]*np.kron(S[k],I)+np.sqrt(2)*b[k]*np.kron(I,S[k])+g*A[k]*np.kron(S[k],S[k]) for k in range(3))
 assert np.max(abs(H-H.conj().T))<1e-13
 e=eigvalsh(H,check_finite=False); mid=len(e)//2; e=e[mid-N//2:mid+N//2]
 l=np.sqrt(1+1/j); cen=l*(u@a); rad=l*np.linalg.norm(np.sqrt(2)*b+g*l*u*A,axis=1)
 x=np.array([weights@np.clip((1+(E-cen)/rad)/2,0,1) for E in e])*(2*j+1)**2
 return x, np.max(abs(H.imag))
def metric(x):
 x=x-x[0]; length=x[-1]
 d=np.diff(x); rr=np.minimum(d[1:],d[:-1])/np.maximum(d[1:],d[:-1])
 out=[]
 for L in (2,8,16):
  starts=np.linspace(0,length-L,1024); n=np.searchsorted(x,starts+L,side='left')-np.searchsorted(x,starts,side='left');out.append(np.mean((n-L)**2))
 q=np.linspace(0,length,4097); wt=np.sin(np.pi*x/length)**2; wq=np.sin(np.pi*q/length)**2
 f=np.linspace(.025,1.25,197); p=np.exp(2j*np.pi*f[:,None]*x)@wt; bg=np.trapz(np.exp(2j*np.pi*f[:,None]*q)*wq,q,axis=1); k=abs(p-bg)**2/(3*length/8)
 return np.r_[d.mean(),rr.mean(),out,[k[(f>=a)&(f<b)].mean() for a,b in ((.05,.2),(.2,.5),(.5,.9),(.9,1.25))]]
def unit(v):return v/np.linalg.norm(v)
for j in J:
 for typ in ('planar','generic'):
  rows=[]; im=[]
  for k in range(R):
   a=rng.normal(size=3);b=rng.normal(size=3)
   if typ=='planar':a[1]=b[1]=0
   x,i=spectrum(j,unit(a),unit(b)); rows.append(metric(x));im.append(i)
  print('spin',j,typ,'mean',np.mean(rows,axis=0),'sd',np.std(rows,axis=0,ddof=1),'max_imag',max(im),flush=True)
for typ in ('Poisson','power2','GOE','GUE'):
 rows=[]
 for k in range(32):
  if typ=='Poisson':x=np.cumsum(rng.exponential(size=N))
  elif typ=='power2':x=np.sqrt(np.arange(1,N+1.)**2)
  else:
   n=2*N; m=rng.normal(size=(n,n));m=m+1j*rng.normal(size=(n,n)) if typ=='GUE' else m
   M=(m+m.conj().T)/np.sqrt(2*n*(2 if typ=='GUE' else 1)); e=eigvalsh(M)[n//4:3*n//4]; t=np.clip(e/2,-1,1); x=n*(.5+(np.arcsin(t)+t*np.sqrt(1-t*t))/np.pi)
  rows.append(metric(x))
 print('null',typ,'mean',np.mean(rows,axis=0),'sd',np.std(rows,axis=0,ddof=1),flush=True)
mp.mp.dps=18
zz=np.array([float(mp.im(mp.zetazero(i))) for i in range(1,N+1)]); t=zz/(2*np.pi);x=t*(np.log(t)-1)+7/8
print('zeta first',N,metric(x),flush=True)
```

Actual stdout summarized to eight decimals; each row is [mean spacing, mean adjacent ratio, discrepancy L=2,8,16, four connected Fourier bands], then corresponding ensemble SD. np.trapz emitted a deprecation warning, no calculation failure.

```
spin 12 planar mean [1.00279477 .48193529 .95377604 1.91585286 2.03011068 .49968564 .65442226 .83991665 .88829652]
sd [.01053496 .04751226 .35536345 .86624790 .74703089 .39596041 .23965800 .13487169 .13430578]
spin 12 generic mean [.99905655 .57289406 .50887044 .73364258 .67252604 .19455798 .40473947 .74908396 .88242487]
sd [.00714909 .03464755 .10640862 .36267245 .27823895 .08846042 .10865700 .15074525 .16259443]
spin 16 planar mean [1.00104997 .49471893 .82470703 1.66389974 2.07185872 .33842665 .61349574 .88096583 .86486104]
sd [.01347414 .04455557 .15464513 .58705177 .87539609 .15776710 .15361713 .13759463 .22304814]
spin 16 generic mean [.99787442 .53889522 .61295573 .97941081 1.04565430 .23212845 .52010865 .77466999 .96849074]
sd [.00692124 .05127991 .15463271 .44236869 .54944561 .09791478 .17637003 .13560120 .21992684]
Poisson mean [1.00594439 .38519073 1.90359497 7.56838989 14.69055176 .98425363 .93812684 .96226921 .98245926]
sd [.08254607 .03369096 .27380304 2.25546865 6.05037055 .31265601 .18682403 .22767040 .18689513]
power2 mean [1 1 0 0 0 8.40158047e-13 1.71258926e-11 5.19442645e-8 2.85714280]
sd essentially zero
GOE mean [1.00381404 .53963649 .57418823 .85748291 1.02261353 .20619405 .47514316 .79114988 .89446269]
sd [.00912070 .02255449 .06235289 .15097961 .18237978 .06344665 .09160755 .09456969 .12457169]
GUE mean [.99948513 .61026223 .39923096 .54705811 .59262085 .12349573 .35645622 .63950876 1.04476997]
sd [.00564664 .01837434 .04089351 .08255515 .08776351 .04236896 .08248384 .09036685 .19898186]
zeta first 128 [1.00007118 .61154448 .30371094 .29296875 .24121094 .01582369 .32498989 .63186076 1.09560896]
```

Maximum imaginary entry is exactly zero for both planar ensembles, .7319137967532143 (j12 generic) and .7082939693230696 (j16 generic). All 48 Hermiticity assertions executed. Mean unfolded spacings are within .003 of unity at ensemble level, without fitting. The generic ensembles have lower low-frequency fluctuations than planar at both sizes, but the first band is .1946/.2321 versus zeta .01582 and GUE .12350. At L=16 generic count discrepancies .6725/1.0457 versus zeta .2412 and GUE .5926. Generic j16 is actually close to GOE across these metrics; not consistent evidence for convergence to GUE. The low-zeta sample is especially rigid; this cannot be extrapolated to high zeros, and is not an arithmetic-specific test by itself (the perfectly regular power-law control is even more rigid). Ensemble SD is descriptive, not a significance test, as windows and frequency bands are correlated, zeta is a single sequence, and no convergence in j or quadrature has been established. The same data do not establish an absence of all prime structure, a universal physical no-go, or a physical law. No absolute time calibration or lab observation. No routine notification.

RESUME HERE: P1 OPEN. The next single task is to seek an independent physical mechanism whose return-time distribution can be tested in absolute dimensionless units set by the Hamiltonian, not after level unfolding or fitting log-prime frequencies. In particular test a bounded autonomous system's classical return-time spectrum against frequency-matched smooth-density random controls before comparing any prime-log target; avoid duplicating the hyperbolic quotient geometry lane. No further generic local ratio matching. Manager handoff via this note; no changes to BOARD, other lanes, old research, schedules or protected workflows.


## P-AS3 — 2026-12-01 21:32 UTC: absolute classical return-time discriminant

Status OPEN; model-specific negative control, independent audit pending. Manager handoff P-M3 (absolute classical return times), AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b, continuity protocol and P-AS1/2 inspected. Old arithmetic results preserved. No old gates, workflows, board or schedules changed. No raw older conversation receipts recovered.

Hypothesis: autonomous spin exchange could generate preferential return times at log primes in the fixed physical time coordinate tau=E0*t_phys/hbar, where E0 is the independent first local field energy scale. Use precisely P-AS1 fields and couplings g=0,1,3; no time dilation/fit, arithmetic coefficients or imposed dispersion. Measure successive upward crossings of the first spin's laboratory z=0 plane in a 24-initial-state ensemble. This observable is a section crossing interval, NOT a full phase-space periodic-orbit return, and an arbitrary fixed section. Exact h=a.u+b.v+g*u.A*v (b includes sqrt(2)), norms and energy are conserved. Compare absolute time intervals in [.5,6) to prime-log targets (79 primes), with fixed tolerance .015. Model generated before target generation. Three independent kinds of controls match the target count in every .5-wide time bin: independent draws with smooth density exp(t)/t, randomly shifted regular quantiles of generic power-law density in original n (constant dN/dn), and uniform-in-time random draws. 512 realizations per kind. The lattice control is important: prime spacings are more regular than iid local draws and a generic regular comb can do better by covering more of the interval. Use nearest target distance and hit fraction; rank diagnostics compare target sets conditional on the simulated trajectories, not independent samples or a general hypothesis test. No user-facing discovery notification warranted.

Actual executed local CPU script (OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u /tmp/as3.py; exit 0, no CI):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expi
from scipy.optimize import brentq
A=np.array([1.,2.,4.])/4; a=np.array([1.,2.,3.])/np.sqrt(14); b=np.sqrt(2)*np.array([2.,-3.,1.])/np.sqrt(14)
R=24; T=240.; BURN=20.; rng=np.random.default_rng(202612013)
y0=rng.normal(size=(R,2,3));y0/=np.linalg.norm(y0,axis=2,keepdims=True)
def dyn(g,rtol):
 def rhs(t,y):
  u,v=y.reshape(R,2,3).transpose(1,0,2)
  return np.stack([np.cross(a+g*A*v,u),np.cross(b+g*A*u,v)],1).ravel()
 def energy(y):
  u,v=y[:,:,0,:],y[:,:,1,:];return u@a+v@b+g*np.sum(u*A*v,axis=-1)
 sol=solve_ivp(rhs,(0,T),y0.ravel(),method='DOP853',rtol=rtol,atol=rtol*.01,dense_output=True,max_step=.2);assert sol.success
 q=np.linspace(0,T,1201); y=sol.sol(q).T.reshape(-1,R,2,3);h=energy(y)
 de=np.max(abs(h-h[0]));dn=np.max(abs(np.linalg.norm(y,axis=-1)-1));assert max(de,dn)<2e-6
 t=np.arange(BURN,T+.00001,.04);z=sol.sol(t).reshape(R,2,3,-1)[:,0,2,:]
 rows=[]; rooterr=0
 for i in range(R):
  k=np.flatnonzero((z[i,:-1]<0)&(z[i,1:]>=0));f=lambda s: sol.sol(s)[6*i+2]
  tc=np.array([brentq(f,t[j],t[j+1],xtol=1e-11) for j in k])
  if len(tc): rooterr=max(rooterr,max(abs(f(s)) for s in tc))
  rows.append(np.diff(tc))
 p=np.concatenate(rows);print('dynamics',g,rtol,'cross intervals',len(p),'active',sum(len(x)>0 for x in rows),'quantiles',np.quantile(p,[0,.1,.5,.9,1]),'energy',de,'norm',dn,'root',rooterr,flush=True)
 return rows
runs=[(g,1e-9,dyn(g,1e-9)) for g in [0,1,3]]
runs.append((3,1e-11,dyn(3,1e-11)))
lo,hi,dt,tol=.5,6.,.5,.015; edges=np.arange(lo,hi+.001,dt)
ps=np.array([n for n in range(2,int(np.exp(hi))+1) if all(n%d for d in range(2,int(n**.5)+1))]);target=np.log(ps);target=target[(target>=lo)&(target<hi)]
rng=np.random.default_rng(202612014); null=[]; powers=[]; uni=[]
for k in range(512):
 x=[];y=[];z=[]
 for l,h in zip(edges[:-1],edges[1:]):
  n=np.sum((target>=l)&(target<h)); q=np.linspace(l,h,4097);cdf=(expi(q)-expi(l))/(expi(h)-expi(l))
  x.extend(np.interp(rng.random(n),cdf,q))
  if n:
   u=(np.arange(n)+rng.random())/n;y.extend(np.log(np.exp(l)+u*(np.exp(h)-np.exp(l))))
   z.extend(l+(h-l)*rng.random(n))
 null.append(np.sort(x));powers.append(np.sort(y));uni.append(np.sort(z))
print('target',len(target),'counts',np.histogram(target,edges)[0],flush=True)
def score(x,targ):
 k=np.searchsorted(targ,x);d=np.minimum(abs(x-targ[np.maximum(k-1,0)]),abs(x-targ[np.minimum(k,len(targ)-1)]));return np.array([np.mean(d<tol),np.mean(d)])
for g,rtol,rows in runs:
 sel=[x[(x>=lo)&(x<hi)] for x in rows];p=np.concatenate(sel)
 if not len(p):print('score',g,rtol,'no intervals in fixed band',flush=True);continue
 obs=score(p,target);print('score',g,rtol,'eligible',len(p),'traj',sum(len(x)>0 for x in sel),'actual hit/dist',obs,'per-trajectory hit median',np.median([score(x,target)[0] for x in sel if len(x)]),flush=True)
 for name,targets in [('smooth',null),('power lattice',powers),('uniform bin',uni)]:
  s=np.array([score(p,t) for t in targets]);print(name,'mean',s.mean(0),'q05/95',np.quantile(s,[.05,.95],axis=0),'upper hit rank',(1+sum(s[:,0]>=obs[0]))/(len(s)+1),'lower dist rank',(1+sum(s[:,1]<=obs[1]))/(len(s)+1),flush=True)
```

Executed receipts (rounded; four conservation assertions passed):
| g,rtol | all intervals / active trajectories | interval median | max energy drift | max norm drift |
|---|---:|---:|---:|---:|
|0,1e-9|511/15|6.28318531|9.55e-15|1.39e-10|
|1,1e-9|546/19|6.18652094|4.02e-9|8.94e-9|
|3,1e-9|904/23|4.83054948|1.25e-8|1.12e-8|
|3,1e-11|873/23|4.82452477|9.03e-11|7.34e-11|

Maximum sampled root residual 5.07e-12. g=0 matches analytic 2*pi period exactly to shown digits for those trajectories that cross; no intervals in the selected band. For g=1 the actual intervals ranged 4.4434–40.5236; g=3 ranged .7688–33.0938 and .9552–33.0940 on refinement. Target bin counts [1,1,2,1,3,3,5,8,10,19,26].

|g,rtol | eligible | prime hit / distance | smooth iid mean | power lattice mean | uniform iid mean |
|---|---:|---|---|---|---|
|1,1e-9|210|.909524/.006626|.786189/.009927|.983752/.005133|.772470/.010349|
|3,1e-9|624|.408654/.048319|.336786/.058311|.424188/.045344|.339262/.058322|
|3,1e-11|602|.377076/.048683|.336856/.059529|.422063/.046936|.337994/.059560|

Upper hit rank fractions (smooth, power lattice, uniform) respectively g1 (.01559,1,.01365), g3 (.001949,.92008,.001949), refined g3 (.03314,.99805,.03509). Lower distance ranks g1 (.005848,1,.001949), g3 (.11306,.71345,.13450), refined g3 (.07018,.66862,.09162). Power lattice 5–95% hit ranges g1 [.97143,.99524], g3 [.40224,.44551], refined g3 [.39701,.44518]. Per-trajectory median prime hit fractions .91288, .37143, .42308. Strong apparent prime enrichment over iid null disappears (and reverses in hit rate) when compared to an equally sized generic regular target comb, including on integration refinement. No arithmetic-specific inference is warranted. Sampled section crossings can miss tangential or very closely spaced events, and no step-size convergence for event completeness is claimed; long chaotic trajectories diverge on refinement. E0 is an illustrative reference, not measured from a physical system or fixed by a universal law. This rejects the simple interpretation of hit enrichment against random points, not the general physical-RH hypothesis. No lab observation, no proof, no claimed new physical discovery. 

RESUME HERE: P1 OPEN. Next single experiment: use actual full-state recurrence (both spin angular distances, not section alone) with two fixed resolution radii and independent trajectories, compare the *weighted return excess* at prime logs to regular comb and density-matched jitter controls; predeclare the observable before arithmetic comparison. If no arithmetic-specific excess survives, retire this spin mechanism as a generator candidate rather than repeatedly matching generic spectral statistics. Manager handoff in owned note only.


## P-AS4 — 2026-12-01 22:32 UTC: simultaneous two-spin recurrence, matched regularity nulls

Status: RETIRED / SUPERSEDED as a current candidate mechanism (only this bounded spin model and absolute recurrence diagnostic); broader physical discovery P1 OPEN. Independent manager audit pending. Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M4 0518986a9902be448477ca10f61f3b86c1d25380, prior P-AS1–3 in this file inspected. Current conversation corrections followed; older raw discussions not retrieved. No Cathedral state/gate/registry/workflow changes. Manager requested full-state recurrence and retirement if specificity fails.

Hypothesis: if autonomous exchange generates a genuinely arithmetic clock, simultaneous return of both spins should exhibit an excess at log-prime times beyond density- and regularity-matched targets, not just single-coordinate crossings. Test same independent dimensionless Hamiltonian h=a.u+b.v+g*u.A*v, with time tau=E0*t_phys/hbar, g=0,1,3, conserved h and each spin norm (cross products of gradients and spins). No log spectrum or zeta amplitudes in dynamics. Frozen statistic before arithmetic comparison: take 32 independent initial spin pairs, anchors 20,22,...,160, search local minima of D(t)=max(|u(t0+t)-u(t0)|,|v(t0+t)-v(t0)|) in [.5,6); radii .25,.5 (dimensionless chord distance); weight each return by 1-(D/radius)^2. Score weighted triangular nearest-target proximity max(0,1-dist/.015). Compare 79 prime logs to 512 each smooth iid exp(t)/t density, generic regular power-law n-space strata, and density-matched jittered smooth quantiles, all matching counts per .5 time bin. No adjustment of time scale, coupling, tolerances or radii to prime score. This is a local full-state recurrence diagnostic, not an exhaustive periodic-orbit census. Multiple anchors per trajectory are correlated.

Actual executed local CPU code, command OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u /tmp/as4.py (exit 0, no CI):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expi
A=np.array([1.,2.,4.])/4; a=np.array([1.,2.,3.])/np.sqrt(14); b=np.sqrt(2)*np.array([2.,-3.,1.])/np.sqrt(14)
R=32; T=166.; radii=(.25,.5); rng=np.random.default_rng(202612015)
y0=rng.normal(size=(R,2,3));y0/=np.linalg.norm(y0,axis=2,keepdims=True)
# Frozen before scoring: anchors 20,22,...,160; simultaneous chord distance max of both spins.
# Local minima only, no initial neighborhood; use quadratic interpolant of squared max distance.
def dynamics(g,rtol,dt):
 def rhs(t,y):
  u,v=y.reshape(R,2,3).transpose(1,0,2)
  return np.stack([np.cross(a+g*A*v,u),np.cross(b+g*A*u,v)],1).ravel()
 sol=solve_ivp(rhs,(0,T),y0.ravel(),method='DOP853',rtol=rtol,atol=rtol*.01,dense_output=True,max_step=.2); assert sol.success
 ts=np.arange(20,T+dt/4,dt); y=sol.sol(ts).T.reshape(-1,R,2,3)
 u,v=y[:,:,0,:],y[:,:,1,:]; E=u@a+v@b+g*np.sum(u*A*v,axis=-1)
 de=np.max(abs(E-E[0])); dn=np.max(abs(np.linalg.norm(y,axis=-1)-1));assert max(de,dn)<1e-6
 step=round(2/dt); m=round(6/dt); lo=round(.5/dt); out=[]
 for j in range(0,round(140/dt)+1,step):
  D=np.max(np.sum((y[j:j+m+1]-y[j])**2,axis=-1),axis=-1)
  k,r=np.where((D[1:-1]<D[:-2])&(D[1:-1]<=D[2:]));k+=1
  ok=k>=lo;k,r=k[ok],r[ok]; L,C,U=D[k-1,r],D[k,r],D[k+1,r]; denom=L-2*C+U
  off=.5*(L-U)/denom; assert np.max(abs(off),initial=0)<=.5000001
  t=(k+off)*dt; d=np.sqrt(np.maximum(0,C-(L-U)**2/(8*denom)))
  out.extend(zip(r,t,d))
 out=np.asarray(out).reshape(-1,3); print('dyn',g,rtol,dt,len(out),de,dn,flush=True);return out
runs=[(g,1e-9,.02,dynamics(g,1e-9,.02)) for g in (0,1,3)]
runs.append((3,1e-11,.01,dynamics(3,1e-11,.01)))
# Target and scoring constructed after dynamics. Identical counts in fixed .5 bins.
lo,hi=.5,6.; edges=np.arange(lo,hi+.001,.5); tol=.015
ps=np.array([n for n in range(2,int(np.exp(hi))+1) if all(n%d for d in range(2,int(n**.5)+1))]); p=np.log(ps);p=p[(p>=lo)&(p<hi)]
rng=np.random.default_rng(202612016); controls={k:[] for k in ('smooth','regular','jitter')}
for i in range(512):
 v={k:[] for k in controls}
 for l,h in zip(edges[:-1],edges[1:]):
  n=np.sum((p>=l)&(p<h));q=np.linspace(l,h,4097); cdf=(expi(q)-expi(l))/(expi(h)-expi(l))
  v['smooth'].extend(np.interp(rng.random(n),cdf,q))
  if n:
   v['regular'].extend(np.log(np.exp(l)+(np.arange(n)+rng.random())/n*(np.exp(h)-np.exp(l))))
   v['jitter'].extend(np.interp((np.arange(n)+rng.random())/n,cdf,q))
 for k in controls: controls[k].append(np.sort(v[k]))
def score(t,w,target):
 j=np.searchsorted(target,t); d=np.minimum(abs(t-target[np.maximum(j-1,0)]),abs(t-target[np.minimum(j,len(target)-1)]));return np.average(np.maximum(0,1-d/tol),weights=w)
for g,rtol,dt,rows in runs:
 for rad in radii:
  rr,t,d=rows.T;keep=(d<rad)&(t>=lo)&(t<hi);rr,t,d=rr[keep],t[keep],d[keep];w=1-(d/rad)**2
  if not len(t):print('score',g,rtol,rad,'empty');continue
  obs=score(t,w,p); print('score',g,rtol,rad,'count',len(t),'traj',len(np.unique(rr)),'weight',sum(w),'prime',obs,flush=True)
  for k,c in controls.items():
   s=np.array([score(t,w,x) for x in c]);print(k,'mean',s.mean(),'q05/95',np.quantile(s,[.05,.95]),'rank',(1+sum(s>=obs))/(len(s)+1),flush=True)
```

Actual receipts, rounded:
|g,rtol,dt|sampled minima|maximum energy drift|maximum norm drift|
|---|---:|---:|---:|
|0,1e-9,.02|3266|1.00e-14|1.11e-10|
|1,1e-9,.02|3616|3.91e-9|9.23e-9|
|3,1e-9,.02|7707|9.77e-9|1.10e-8|
|3,1e-11,.01|7682|9.96e-11|9.09e-11|

|g,rtol,radius|returns / distinct trajectories|prime score|smooth iid mean|regular mean|jitter mean|
|---|---:|---:|---:|---:|---:|
|0,1e-9,.25|71/1|.785993|.247912|.259805|.285988|
|0,1e-9,.5|497/7|.489007|.350368|.446372|.449555|
|1,1e-9,.25|12/2|.075108|.119627|.138137|.139823|
|1,1e-9,.5|237/14|.177920|.222292|.271940|.270997|
|3,1e-9,.25|199/30|.288574|.200028|.251388|.250884|
|3,1e-9,.5|772/32|.272813|.218177|.275189|.274682|
|3,1e-11,.25|188/27|.263048|.202144|.255191|.253882|
|3,1e-11,.5|741/32|.262597|.219770|.278617|.278397|

Upper rank fractions (1+#null>=actual)/513, smooth/regular/jitter:
g0 .25 (.11891,.11306,.10526); g0 .5 (.15789,.32749,.34113);
g1 .25 (.34113,.38402,.38791); g1 .5 (.90448,1,1);
g3 .25 (.03899,.15984,.14230); g3 .5 (.001949,.56920,.56140);
refined g3 .25 (.08382,.32359,.29825); refined g3 .5 (.01559,.91033,.93372).
At g3, refined radius .5 regular null 5–95% [.260911,.298911], jitter [.260723,.297096]. At radius .25 refined regular [.219052,.317407], jitter [.218421,.314892]. All conservation and interpolation-offset assertions executed. g0 tight-radius apparent high score is one repeated trajectory and is not exceptional against nulls. At g3 radius .5 the refined arithmetic score is below both stratified control means; at .25 modest excess is not exceptional. Randomization ranks describe comparison conditional on fixed simulated trajectories and target-generating controls, not an independent-sample p-value. Quadratic interpolation of a max of two smooth functions is only an approximation near a cusp; sample minima can miss short events. Chaotic trajectory divergence under refinement is expected. Numerical conservation is not a rigorous uniform convergence bound. No lab data, absolute physical identification of E0, universal impossibility result or RH proof.

RESUME HERE: manager P-M4 retirement criterion met for the tested dimer mechanism: four diagnostics P-AS1–4 failed to establish arithmetic-specific selectivity after matched controls. Retain all receipts; do not spend more cycles on the dimer unless a new physical symmetry independently predicts arithmetic. P1 OPEN. Next distinct candidate for this lane: conservative collision cascade of independent elastic resonators, whose travel times multiply through repeated geometric dilation; derive the physically generated time distribution and phase spectrum from measured/model constitutive parameters before prime comparison, and use matched regular and smooth controls. Do not encode a log-prime spectrum by construction or duplicate tree/trap geometry lanes. Manager handoff via this note, no board edits. No notification warranted for this scoped negative test.


## P-AS5 — 2026-12-01 23:32 UTC cycle: independently generated logarithmic arrival times from elastic inertia taper; causal cutoff

Status: OPEN for physical/arithmetic identification; exact scoped classical model derivation, independent audit pending. Preflight AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M5 blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39, owned P-AS1–4, LOG_TIME L14 and SCATTERING PS3 inspected. Dimer retired, no competing tree or chiral mediator investigation. Current user physics-first directive controls. Prior full raw conversation receipts not recovered beyond current context and repository ledger. No old gates, workflows, registry, board or schedules changed.

Hypothesis: a conservative mechanical collision front through a geometrically tapered inertia profile can generate logarithmic physical arrival times without a log Hamiltonian or an arithmetic list. Consider equal-length, same-density cylindrical sliders with radii r_n=r_1/n (chosen reciprocal geometric taper, not derived from fundamental physics); their masses are m_n=m_1/n^2. Idealized frictionless 1D point impacts with initial equal clear gap d>0, all initially at rest except the first with velocity v0>0. Units m1, d, v0 and time d/v0; no fit to primes. Model is Newtonian, with special-relativistic elastic collision control below. Hard-point impacts are exact for this idealization, not exact for Hertzian finite-duration contacts. Relevant prior literature on tapered granular chains: Harbola et al., Phys Rev E 80 031303 (2009), https://doi.org/10.1103/PhysRevE.80.031303 ; Machado et al., Granular Matter 15 735–746 (2013), https://arxiv.org/abs/1307.1191 . These report binary collision approximations and limitations for Hertz contacts. No claim of literature novelty.

**Exact scoped derivation.** Let u_n denote the incoming front speed divided by v0, tau_n the first arrival at particle n in units d/v0. Newtonian momentum and kinetic energy conservation give
u_(n+1)=A_n u_n, A_n=2(n+1)^2/[n^2+(n+1)^2],
postcollision speed w_n=B_n u_n, B_n=(2n+1)/[n^2+(n+1)^2].
The target initially stationary; no recollision premise needed for this specific taper: w_(n+1)/w_n = 2(n+1)^2(2n+3)/[(2n+1)(2n^2+6n+5)] = 1+1/[(2n+1)(2n^2+6n+5)] >1. At every impact the transmitted front is faster than the residual w_n. Induction: already processed particles have increasing residual velocities, no processed pair reencounters before next impact, and at the next impact the new residual exceeds the previous residual. Thus the complete classical collision history through arrival n consists of exactly n-1 adjacent binary collisions; tau_(n+1)-tau_n=1/u_n with u_1=1,tau_1=0. Equal clear gaps for the slider picture can be realized by equal-length sliders of different radius; instantaneous hard-impact assumption remains explicit.

Rewrite
u_n/n = product_(k=1)^(n-1) sech(log(1+1/k)).
The infinite product is strictly positive because log cosh(log(1+1/k))=O(k^-2). Its limit C=Gamma(3/2+i/2) Gamma(3/2-i/2)=pi/[2 cosh(pi/2)]; derive by factoring k^2+k+1/2=(k+1/2+i/2)(k+1/2-i/2) and applying Gamma recurrence and ratio asymptotics. Reflection and recurrence give the stated real constant. Tail expansion log(u_n/(Cn))=sum_(k>=n) log cosh(log(1+1/k))=1/(2n)+O(n^-2). Hence
1/u_n=(1/C)(1/n-1/(2n^2)+O(n^-3)).
Subtract the identical first two terms of log(1+1/n)/C and sum the absolutely convergent O(n^-3) differences:
**C tau_n = log n + b + O(n^-2)**, b fixed by the dynamics, not fitted.
The independently predicted time to double the front index is log(2)/C in dimensionless units. Energy fraction in the front tends to C^2, and collision impulse into the next stationary particle J_n/(m1 v0)=m_(n+1)u_(n+1)/m1 ~ C/(n+1). Since delta tau_n~1/(Cn), the impulse train has asymptotically constant coarse-grained impulse per unit dimensionless time, C^2, not a demonstrated prime-specific wave source. The clock generates ALL integer logs, not primes selectively.

Generic first-pass mass taper m_n/m1=n^-alpha gives u_n=n^(alpha/2) product sech((alpha/2)log(1+1/k)), positive product limit for any fixed alpha. Consequently the first-pass model gives power-law time for alpha<2, logarithmic time at alpha=2, finite limiting time for alpha>2. Do not assert absence of rear collisions for other powers; event simulation checks finite controls independently. The log law is a marginal balance of declining inertia and equal travel distances, not a universal constant. For a relativistic causal control, use rapidities y_i=atanh(v_i/c) and COM Y=.5 log[(m_i exp(y_i)+m_j exp(y_j))/(m_i exp(-y_i)+m_j exp(-y_j))], outgoing rapidities 2Y-y_i and 2Y-y_j. Exact special-relativistic energy and momentum conserved; numerical kinetic energy uses 2mc^2 sinh^2(y/2) to avoid rest-energy subtraction. For any finite signal speed c, tau_n>=(n-1)/(c/v0) by successive traversals of the initially stationary gaps, incompatible with asymptotic log n regardless of recollisions. This is a causal obstruction to interpreting the unbounded Newtonian cascade as a universal clock on an indefinitely extended equally spaced chain. No universal no-go for different geometry. Physical prediction: a finite tapered slider chain in nonrelativistic regime has equal index-doubling flight times and a front energy fraction approaching C^2; alternative tapers change the scaling. Vary the taper while holding gap, density and initial speed fixed. Finite impact duration, friction, packing and finite speed must be calibrated before experiment; no claim of empirical realization.

**Executed experiment.** Twice executed deterministic JavaScript in the local V8 compute environment; all event/conservation assertions returned normally. Full collision chronology (including rear events) for 256 particles, four powers and eight monotone randomly jittered taper profiles, plus three relativistic controls. Long exact classical cascade to 2^20 sites using proven one-pass recurrence. Prime labels are generated only after dynamics, with absolute residual from the common n=4096 reference, and impulse normalization from C. Compare 510 primes in [256,4096] against 512 random subsets and 512 generic regular subsets of identical counts per fixed dyadic bin. No random-phase axiom. These statistics test clock accuracy and impact strength, not exhaustive phase-spectrum correlations. The last regular-bin upper quantile is slightly below the observed impulse statistic, but random subsets bracket it, it is a smooth deterministic index effect, no independent significance inference. No zeta modes computed or claimed.

Reproduction: save the following as a JS file, run with node (the executed environment was V8, not a Node/CI run).
```javascript
function experiment() {
  const assert=(b,m)=>{if(!b)throw Error(m)};
  const sum=a=>a.reduce((s,x)=>s+x,0);
  let seed=20261201;
  function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  const C=Math.PI/(2*Math.cosh(Math.PI/2));
  function full(m,c=Infinity){
    const n=m.length,x=Array.from({length:n},(_,j)=>j),v=new Array(n).fill(0),y=new Array(n).fill(0),arr=new Array(n).fill(NaN);
    v[0]=1;arr[0]=0;if(isFinite(c))y[0]=Math.atanh(1/c);
    function ep(){
      if(!isFinite(c))return [sum(m.map((a,i)=>a*v[i]*v[i]/2)),sum(m.map((a,i)=>a*v[i]))];
      return [sum(m.map((a,i)=>2*a*c*c*Math.sinh(y[i]/2)**2)),sum(m.map((a,i)=>a*c*Math.sinh(y[i])))];
    }
    const [e,p]=ep();let de=0,dp=0,t=0,events=0,front=0;
    while(front<n-1){
      let dt=Infinity,k=-1;
      for(let i=0;i<n-1;i++){
        const gap=x[i+1]-x[i];assert(gap>-1e-7,"overlap");
        if(v[i]-v[i+1]>1e-12){const d=Math.max(0,gap)/(v[i]-v[i+1]);if(d<dt){dt=d;k=i}}
      }
      assert(k>=0&&events<200000,"no event or event budget");
      t+=dt;for(let i=0;i<n;i++)x[i]+=v[i]*dt;
      x[k+1]=x[k];
      const a=m[k],b=m[k+1],u=v[k],w=v[k+1];
      if(!isFinite(c)){
        v[k]=((a-b)*u+2*b*w)/(a+b);
        v[k+1]=(2*a*u+(b-a)*w)/(a+b);
      } else {
        const Y=.5*Math.log((a*Math.exp(y[k])+b*Math.exp(y[k+1]))/(a*Math.exp(-y[k])+b*Math.exp(-y[k+1])));
        y[k]=2*Y-y[k];y[k+1]=2*Y-y[k+1];v[k]=c*Math.tanh(y[k]);v[k+1]=c*Math.tanh(y[k+1]);
      }
      if(k===front){front++;arr[front]=t}
      const [ee,pp]=ep();de=Math.max(de,Math.abs(ee-e)/e);dp=Math.max(dp,Math.abs(pp-p)/p);events++;
    }
    assert(de<1e-8&&dp<1e-8,"conservation");
    const doubling=[16,32,64,128,256].filter(j=>j<=n).map(j=>arr[j-1]-arr[j/2-1]);
    return {events,de,dp,t,doubling,frontSpeed:v[n-1],arrival:arr};
  }
  function pass(m,c=Infinity){
    const a=[0];let v=1,y=isFinite(c)?Math.atanh(1/c):0,t=0;
    for(let i=0;i<m.length-1;i++){
      t+=1/v;a.push(t);
      if(isFinite(c)){y=Math.log((m[i]*Math.exp(y)+m[i+1])/(m[i]*Math.exp(-y)+m[i+1]));v=c*Math.tanh(y)}
      else v*=2*m[i]/(m[i]+m[i+1]);
    }
    return {a,v};
  }
  const out={C,predictedDoubling:Math.log(2)/C,controls:[],long:[],rel:[],prime:null};
  const N=256;
  for(const alpha of [0,1,2,3]){
    const m=Array.from({length:N},(_,i)=>(i+1)**(-alpha));
    const r=full(m),q=pass(m);const err=Math.max(...r.arrival.map((t,i)=>Math.abs(t-q.a[i])));
    if(alpha===2)assert(r.events===N-1&&err<1e-9,"binary cascade proof check");
    delete r.arrival;out.controls.push({alpha,...r,firstPassError:err});
  }
  for(let j=0;j<8;j++){
    const m=[1];for(let i=1;i<N;i++)m.push(m[i-1]*Math.exp(-(1+2*rand())*Math.log((i+1)/i)));
    const r=full(m);delete r.arrival;out.controls.push({jitter:j,...r});
  }
  for(const n of [256,4096,65536,1048576]){
    let v=1,t=0,half=0;
    for(let i=1;i<n;i++){if(i===n/2)half=t;t+=1/v;v*=2*(i+1)**2/(i*i+(i+1)**2)}
    out.long.push({n,vOverN:v/n,energyFraction:(v/n)**2,doubling:t-half,offset:C*t-Math.log(n)});
  }
  for(const c of [10,100,1000]){
    const m=Array.from({length:N},(_,i)=>(i+1)**(-2));
    const r=full(m,c),q=pass(m,c);const err=Math.max(...r.arrival.map((t,i)=>Math.abs(t-q.a[i])));
    assert(r.t>=(N-1)/c,"causal bound");delete r.arrival;
    out.rel.push({c,...r,firstPassError:err});
  }
  const K=4096,m=Array.from({length:K},(_,i)=>(i+1)**(-2)),q=pass(m);
  let v=1;const res=[],imp=[];
  for(let i=1;i<K;i++){v*=2*(i+1)**2/(i*i+(i+1)**2);res[i+1]=C*q.a[i]-Math.log(i+1);imp[i+1]=C? (i+1)*m[i]*v/C:0}
  const isPrime=n=>{for(let j=2;j*j<=n;j++)if(n%j===0)return false;return n>=2};
  const bins=[256,512,1024,2048,4097],P=[],B=[];
  for(let k=0;k<bins.length-1;k++){
    const b=Array.from({length:bins[k+1]-bins[k]},(_,i)=>bins[k]+i),p=b.filter(isPrime);P.push(...p);B.push({b,count:p.length});
  }
  const score=a=>[sum(a.map(n=>Math.abs(res[n]-res[K])))/a.length,sum(a.map(n=>imp[n]))/a.length];
  const random=[],regular=[];
  for(let r=0;r<512;r++){
    const a=[],b=[];
    for(const {b:bin,count} of B){
      const q=bin.slice();
      for(let i=0;i<count;i++){const j=i+Math.floor(rand()*(q.length-i));[q[i],q[j]]=[q[j],q[i]];a.push(q[i])}
      const u=rand();for(let i=0;i<count;i++)b.push(bin[Math.floor((i+u)*bin.length/count)]);
    }
    random.push(score(a));regular.push(score(b));
  }
  const stats=a=>[0,1].map(i=>{const s=a.map(x=>x[i]).sort((a,b)=>a-b);return {mean:sum(s)/s.length,q05:s[25],q95:s[486]}});
  out.prime={n:P.length,score:score(P),random:stats(random),regular:stats(regular)};
  return out;
}
console.log(JSON.stringify(experiment(),null,2));
```

Actual rerun receipt (JSON, numerical roundoff environment dependent):
```json
{
  "C": 0.6260201656260738,
  "predictedDoubling": 1.1072281990576753,
  "controls": [
    {
      "alpha": 0,
      "events": 255,
      "de": 0,
      "dp": 0,
      "t": 255,
      "doubling": [
        8,
        16,
        32,
        64,
        128
      ],
      "frontSpeed": 1,
      "firstPassError": 0
    },
    {
      "alpha": 1,
      "events": 269,
      "de": 1.1102230246251565e-15,
      "dp": 5.551115123125783e-16,
      "t": 34.090506737498885,
      "doubling": [
        2.672616094350815,
        3.7595886978889475,
        5.302455115784106,
        7.488544691779886,
        10.58312245019513
      ],
      "frontSpeed": 14.186556141314027,
      "firstPassError": 7.105427357601002e-15
    },
    {
      "alpha": 2,
      "events": 255,
      "de": 1.1102230246251565e-15,
      "dp": 6.661338147750939e-16,
      "t": 8.709204692220347,
      "doubling": [
        1.1052513158230584,
        1.1067366477461853,
        1.107105776871279,
        1.107197659743024,
        1.1072205730004008
      ],
      "frontSpeed": 160.57447795731193,
      "firstPassError": 0
    },
    {
      "alpha": 3,
      "events": 255,
      "de": 4.440892098500626e-16,
      "dp": 8.881784197001252e-16,
      "t": 4.225120372270649,
      "doubling": [
        0.5457209627865409,
        0.39393758539905166,
        0.28121082265728603,
        0.19974844426160843,
        0.14155593241030306
      ],
      "frontSpeed": 1501.5188055699975,
      "firstPassError": 1.7763568394002505e-15
    },
    {
      "jitter": 0,
      "events": 269,
      "de": 8.881784197001252e-16,
      "dp": 5.551115123125783e-16,
      "t": 8.390526278383135,
      "doubling": [
        1.0648435752235774,
        1.0575966895642406,
        1.028910360636746,
        1.055084010724939,
        1.0786038632254762
      ],
      "frontSpeed": 164.34590595345946
    },
    {
      "jitter": 1,
      "events": 261,
      "de": 1.5543122344752192e-15,
      "dp": 7.771561172376096e-16,
      "t": 8.04914214010595,
      "doubling": [
        0.9958797320127473,
        0.9364184881405091,
        0.9659539794455148,
        0.9613322894904996,
        0.9610584305515246
      ],
      "frontSpeed": 189.11477247942713
    },
    {
      "jitter": 2,
      "events": 270,
      "de": 1.9984014443252818e-15,
      "dp": 4.440892098500626e-16,
      "t": 8.041729527896496,
      "doubling": [
        1.019353926790191,
        1.0204003517052285,
        1.0603414652113452,
        1.013716746736355,
        0.9925714997964921
      ],
      "frontSpeed": 179.13466155950914
    },
    {
      "jitter": 3,
      "events": 271,
      "de": 1.3322676295501878e-15,
      "dp": 7.771561172376096e-16,
      "t": 11.103058965074151,
      "doubling": [
        1.3945094435195733,
        1.5264949520632873,
        1.510508536479076,
        1.5369724577777522,
        1.4857829063315808
      ],
      "frontSpeed": 119.05560383331212
    },
    {
      "jitter": 4,
      "events": 266,
      "de": 8.881784197001252e-16,
      "dp": 4.440892098500626e-16,
      "t": 11.16356689654137,
      "doubling": [
        1.4757984307279663,
        1.518672084422656,
        1.506832022597008,
        1.4960656509242636,
        1.4620269097360978
      ],
      "frontSpeed": 122.69215613952647
    },
    {
      "jitter": 5,
      "events": 262,
      "de": 1.3322676295501878e-15,
      "dp": 2.220446049250313e-16,
      "t": 8.319312938301179,
      "doubling": [
        0.9481592500760705,
        1.008393660990956,
        1.0488806160855342,
        1.096895872524228,
        1.0981398447881308
      ],
      "frontSpeed": 160.79383708630948
    },
    {
      "jitter": 6,
      "events": 277,
      "de": 1.1102230246251565e-15,
      "dp": 1.1102230246251565e-15,
      "t": 10.30985323980105,
      "doubling": [
        1.3508505699539572,
        1.335744648563507,
        1.4042288697708942,
        1.4543917163899316,
        1.443254392286482
      ],
      "frontSpeed": 122.78650398844752
    },
    {
      "jitter": 7,
      "events": 267,
      "de": 2.220446049250313e-15,
      "dp": 4.440892098500626e-16,
      "t": 9.257920422445233,
      "doubling": [
        1.1687355738653178,
        1.1759448324198383,
        1.1558606572082946,
        1.2101902517690695,
        1.2475662012645987
      ],
      "frontSpeed": 141.31240777983416
    }
  ],
  "long": [
    {
      "n": 256,
      "vOverN": 0.6272440545207498,
      "energyFraction": 0.3934351039316294,
      "doubling": 1.1072205730003999,
      "offset": -0.09303968058440226
    },
    {
      "n": 4096,
      "vOverN": 0.6260965887673478,
      "energyFraction": 0.39199693846610933,
      "doubling": 1.1072281693016848,
      "offset": -0.09304126465369222
    },
    {
      "n": 65536,
      "vOverN": 0.62602494179911,
      "energyFraction": 0.391907227754579,
      "doubling": 1.1072281989417974,
      "offset": -0.09304127083818514
    },
    {
      "n": 1048576,
      "vOverN": 0.6260204641344971,
      "energyFraction": 0.39190162151517116,
      "doubling": 1.1072281990582553,
      "offset": -0.09304127086074132
    }
  ],
  "rel": [
    {
      "c": 10,
      "events": 255,
      "de": 4.187179636908154e-15,
      "dp": 2.2093159237770886e-15,
      "t": 28.86259457407687,
      "doubling": [
        1.310040276754969,
        1.83867919207544,
        3.2659477850381293,
        6.411453346827006,
        12.801577074452137
      ],
      "frontSpeed": 9.999732917428558,
      "firstPassError": 0
    },
    {
      "c": 100,
      "events": 255,
      "de": 3.063985729884104e-14,
      "dp": 1.931691471029774e-14,
      "t": 9.396320512793755,
      "doubling": [
        1.10741088752322,
        1.1155739659100101,
        1.142525496260438,
        1.245382727194384,
        1.6091370186692018
      ],
      "frontSpeed": 89.98031451760994,
      "firstPassError": 0
    },
    {
      "c": 1000,
      "events": 255,
      "de": 2.1249652754072652e-13,
      "dp": 1.1191042492696134e-13,
      "t": 8.716864592791444,
      "doubling": [
        1.1052729238748595,
        1.1068252374825596,
        1.1074635208686239,
        1.1086341054819018,
        1.112970108487814
      ],
      "frontSpeed": 159.0428160688014,
      "firstPassError": 0
    }
  ],
  "prime": {
    "n": 510,
    "score": [
      1.1056370300171274e-7,
      1.0003907360238362
    ],
    "random": [
      {
        "mean": 1.099816574670063e-7,
        "q05": 1.0354102277613395e-7,
        "q95": 1.1664826768822804e-7
      },
      {
        "mean": 1.000389801488673,
        "q05": 1.0003827512759271,
        "q95": 1.000396834849851
      }
    ],
    "regular": [
      {
        "mean": 1.0983092359550245e-7,
        "q05": 1.0878078118281565e-7,
        "q95": 1.1092955534882283e-7
      },
      {
        "mean": 1.0003895991461043,
        "q05": 1.0003885915747233,
        "q95": 1.000390661968549
      }
    ]
  }
}
```

Key results: C=.6260201656260738, predicted doubling 1.1072281990576753, classical 2^20-site doubling 1.1072281990582553, energy fraction .3919016215, offset -.09304127086. Classical alpha2 full 256-site simulation has exactly 255 collisions and energy relative drift 1.11e-15; alpha1 has rear events, validating need for chronological check. Last doubling for alpha0/1/2/3: 128,10.58312245,1.10722057,.14155593. Eight jitter controls last doubling spans .96106–1.48578. Relativistic c/v0=10,100,1000 last doubling 12.80157707,1.60913702,1.11297011; speed bounded, relative kinetic energy drift <=2.13e-13. Prime mean residual 1.105637e-7 vs random mean 1.099817e-7, regular 1.098309e-7; no preferential timing relative to smooth all-index clock. Prime impulse normalized mean 1.000390736 vs random 1.000389801. Small observational/statistical comparisons, not proofs of absence of every arithmetic structure. No laboratory measurement, no native CI, no RH proof. The physical clock is real within a deliberately chosen ideal model but the log dependence does not imply primes and is not asymptotically relativistically causal. Do not notify user as a fundamental physics discovery. 

RESUME HERE: P1 OPEN. Next single task: investigate whether a *passive finite-speed* conservative continuum can produce logarithmic travel delays through an independently generated spatial contraction (rather than an unbounded acceleration); test constant-length/generic power and jitter controls, and distinguish coordinate relabeling from a measured transfer response. Coordinate with manager and avoid duplicating transverse mediator, taper spectral count and velocity-locking lanes. Keep all prior arithmetic and mechanical evidence; no board edits.


## Physics AS11 — 2026-12-02 UTC: hydrostatic mass-coordinate logarithmic clock, causal and flux conserving, but no prime spectrum

**Continuity and scope.** Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), manager BOARD.md P-M6 (db3069dbc314f467ddf9502c6384aca9370c0433), and prior own lane (c46f79fb140399eb97d63a9693ad61619f27887b). AS10 found a Newtonian log arrival clock with unbounded velocity; finite speed on fixed gaps precludes that asymptote. This run tests independently generated *spatial contraction* of equal-mass cells and an actual wave transfer, not the manager's transverse mediator or integration's discrete bistable lattice. No old files, board, gates, workflows, schedule changes or claimed RH proof. This is a familiar hydrostatic/acoustic model, no literature novelty claim.

**Physical hypothesis and prediction.** An equilibrium isothermal ideal gas in a vertical constant external gravitational field, with downward coordinate x, cross-sectional area fixed, satisfies P_x=rho*g, P/rho=P0/rho0=gH. Thus rho=rho0 exp(x/H), P=P0 exp(x/H), with H=P0/(rho0*g). Thermal equilibration prepares the background; wave perturbations are adiabatic and conservative. For gamma>1 entropy log(P/rho^gamma) decreases downward, stably stratified. The actual equal-mass-per-area gauges are determined by m(x)=int_0^x rho dx=rho0 H(exp(x/H)-1). With arbitrary gauge mass unit rho0 H (not chosen by arithmetic), dimensionless label n=m/(rho0 H) has location X=x/H=log(1+n), hence the physical *separation* of consecutive mass gauges contracts, rather than redefining time. Gravity, temperature and density at origin determine H; wave speed c0=sqrt(gamma P0/rho0) is finite and independent of x. A general gauge mass mu replaces n by n mu/(rho0 H). No primes enter material parameters.

For purely longitudinal small adiabatic displacement xi in constant g, Eulerian perturbations delta P=-gamma P xi_x-xi P_x, delta rho=-(rho xi)_x. Linearized momentum rho xi_tt=-delta P_x+g delta rho cancels hydrostatic terms exactly, yielding rho xi_tt=(gamma P xi_x)_x. Energy 1/2 int(rho xi_t^2+gamma P xi_x^2) dx is positive and conserved for zero boundary flux, with local flux -gamma P xi_t xi_x. For isothermal equilibrium, set dimensionless X=x/H, tau=c0 t/H. Then xi_tau_tau=xi_XX+xi_X. Substitute psi=exp(X/2)xi: psi_tau_tau=psi_XX-psi/4. This is a local Klein-Gordon wave equation, with characteristic speed 1, cutoff angular frequency 1/2 in these units. Physical cutoff c0/(2H). For real dimensionless omega>1/2, outgoing k=sqrt(omega^2-1/4), the exact transfer between the top and equal-mass gauges is

    xi(n,omega)/xi(0,omega)=(1+n)^(-1/2) exp(i k log(1+n)).

Thus a conservative causal system generates *both* a logarithmic phase and a half-power displacement amplitude without prime or zeta input. However it does so for ALL integer labels, and the square-root factor is local density/flux normalization, not a critical-line law or evidence of a prime spectrum. The mean harmonic energy flux is (gamma P omega_phys k_phys/2)|xi|^2, constant through the column, and the normalized field psi has no geometric amplitude decay. Earliest possible arrival for compactly supported initial/boundary data is tau=X by hyperbolicity; group delay for a narrow outgoing frequency packet is tau=X*omega/k. Physical tau units restore H/c0. For the same n and varied T0 or g the measured delays and cutoff shift as H/c0 and c0/(2H), independent of any arithmetic scale. In a finite column with both displacements clamped, actual cavity frequencies are omega_j=sqrt((pi*j/L)^2+1/4), L=log(1+n_max), NOT a log spectrum. A travelling log phase indexed by equal masses is different from a spectrum of eigenfrequencies.

**Null controls and independent observables.** Same g,P0,rho0,gamma, mass coordinate n. Hydrostatics gives P/P0=1+n for any density profile; choose rho/rho0=(1+n)^a for a=.6,.8,.9,1.1,1.2, and eight smooth seeded bounded perturbations of isothermal log-density. These are alternative constitutive backgrounds, not dynamics fitted to prime statistics. Stable/neutral entropy gradient for a>=1/gamma, checked for jitter. Let y=log(1+n), l(y)=log(rho/rho0). Then dX/dy=exp(y-l), d tau_front/dy=exp((y-l)/2). For constant a, tau_front=2[(1+n)^((1-a)/2)-1]/(1-a) (or log(1+n) at a=1). The controls change the index clock without changing the basic conservation or hydrostatic law. For a>1 the mathematical column can have finite limiting depth with divergent density as n tends to infinity; here only finite columns tested, not claimed physically realizable at infinite density. Bounded oscillatory jitter can retain approximately logarithmic delays. High-frequency WKB constant flux would give displacement proportional to (rho*c)^(-1/2) or (1+n)^(-(a+1)/4), showing that 1/2 is not generic for other stratifications (not claimed as exact outside isothermal). Controls for front times are quadrature of actual characteristics, not full scattered wave fields. The exact outgoing isothermal packet is band-limited/analytic (no compact onset); its centroid tests group delay, not the causal-front bound. The finite cavity formula is separate from this outgoing boundary experiment.

**Executed local Python/NumPy/SciPy experiment, exit 0.** 131073-point integration grid, 2^20 column-mass units; FFT with 65536 frequencies dw=.01, Gaussian frequency amplitude centered at 6 with width .55, zero below cutoff. Eight random backgrounds; matched prime, regular-density and random subsets generated AFTER dynamics, 512 subsets of each per profile. Numerical packet centroid compared to spectral mean X*<omega/k> with weight |A|^2; flux constancy checked at six depths. No CI or laboratory data. Numerical diagnostics (not error enclosures):
- last doubling delay at n=2^20: iso .693146227, previous .693145273; a=.6,.8,.9,1.1,1.2 give 10.3559436,2.67867703,1.36254507,.352648728,.179433384. Ratios to previous doubling 1.14869961,1.07177478,1.03526627,.965937727,.933034409 respectively. Jitter last doublings .682389908 to .721559504; ratios .980116258 to 1.02229403. Iso X=13.862944564872768, stable entropy derivative -2/3. All jitter entropy slopes strictly negative; neutral control gradient numerical roundoff <=1.68e-11.
- Actual FFT outgoing packet centroid at n=2^20: 13.911962954762874, predicted 13.911962954762858; maximum absolute centroid error 1.9539925233402755e-14 at six gauges. Weighted mean inverse group speed 1.0035359291570924. Geometric-amplitude-normalized packet peak .9999928482 at deepest gauge (small dispersive change); maximum relative spectral flux discrepancy 7.856278843608511e-16. This is verification of the analytic propagation and normalization, not an independent empirical observation.
- Mean absolute delay residual relative to log(n), 510 prime gauges from n=256..4096: iso .0007806324467731486, random control 5/50/95 percentiles [.00076367,.00077855,.00079349], regular [.00077655,.00077841,.00078050]. a=.9 prime 1.5923435569 vs random [1.58799251,1.59385970,1.60050889]; a=1.1 prime 1.2356911541 vs random [1.23244650,1.23652532,1.24100727]; jitter0 prime .2081329008 vs random [.20788237,.20821393,.20851117]. Smooth deterministic residual, no arithmetic selectivity; with exact log(1+n) iso phase/delay residual is zero for every gauge, not only primes. No statistical inference beyond this fixed comparison.
- Finite clamped isothermal cavity at L=13.86294456: first three angular frequencies [.54895875,.67485025,.84392027], gap between 1023 and 1024 is .22661746495296597, asymptotic pi/L=.22661799150162196. Thus the propagation law does not produce an arithmetic eigenfrequency spectrum.

Reproducible core of the executed script (local Python, not CI):
~~~python
import numpy as np
from scipy.integrate import cumulative_trapezoid
gamma=5/3
y=np.linspace(0,np.log1p(2**20),2**17+1)
rng=np.random.default_rng(20261202)
profiles={'iso':y}
for a in [.6,.8,.9,1.1,1.2]: profiles[f'a={a}']=a*y
for i in range(8):
    phases=rng.uniform(0,2*np.pi,4); weights=rng.uniform(-.05,.05,4); f=np.arange(1,5)/3
    d=np.sum(weights[:,None]*(np.sin(f[:,None]*y+phases[:,None])-np.sin(phases[:,None])),axis=0)
    deriv=1+np.sum((weights*f)[:,None]*np.cos(f[:,None]*y+phases[:,None]),axis=0)
    assert deriv.min()>=1/gamma
    profiles[f'jitter{i}']=y+d
for name,lr in profiles.items():
    xx=cumulative_trapezoid(np.exp(y-lr),y,initial=0)
    tt=cumulative_trapezoid(np.exp((y-lr)/2),y,initial=0)
    T=np.interp(np.log1p(np.array([2**18,2**19,2**20])),y,tt); d=np.diff(T)
    print(name,xx[-1],d[-1],d[0],d[-1]/d[0],np.max(np.gradient(y-gamma*lr,y)))
    if name=='iso': assert np.max(abs(tt-y))<1e-12 and np.max(abs(xx-y))<1e-12
N=2**16; dw=.01; w=np.arange(N)*dw
t=np.arange(N)*2*np.pi/(N*dw); t=np.where(t>np.pi/dw,t-2*np.pi/dw,t)
A=np.exp(-.5*((w-6)/.55)**2); A[w<=.5]=0
k=np.sqrt(np.maximum(0,w*w-.25)); vg=np.zeros_like(w); good=w>.5; vg[good]=k[good]/w[good]
mean_slowness=np.dot(A[good]**2,1/vg[good])/np.sum(A[good]**2)
base=np.fft.fft(A); ref=np.dot(t,abs(base)**2)/np.sum(abs(base)**2)
max_err=0
for n in [1,16,256,4096,65536,1048576]:
    x=np.log1p(n); U=A*np.exp(1j*k*x-x/2); u=np.fft.fft(U)
    cent=np.dot(t,abs(u)**2)/np.sum(abs(u)**2)-ref; pred=x*mean_slowness
    amp=np.max(abs(u))/np.max(abs(base))*np.exp(x/2)
    flux=w*k*abs(A)**2; flux_x=np.exp(x)*w*k*abs(U)**2
    err=np.max(abs(flux_x-flux))/np.max(flux); max_err=max(max_err,abs(cent-pred))
    assert err<1e-12 and abs(cent-pred)<1e-9
    print(n,x,cent,pred,amp,err)
print('centroid max error',max_err,'mean slowness',mean_slowness)
K=4096; n=np.arange(K+1); x=np.log1p(n); primes=np.ones(K+1,dtype=bool); primes[:2]=False
for p in range(2,int(np.sqrt(K))+1):
    if primes[p]: primes[p*p::p]=False
for name in ['iso','a=0.9','a=1.1','jitter0']:
    lr=profiles[name]; tt=cumulative_trapezoid(np.exp((y-lr)/2),y,initial=0)
    delay=np.interp(x,y,tt); resid=np.abs(delay-np.log(np.maximum(1,n)))
    bins=[np.arange(a,b) for a,b in zip([256,512,1024,2048],[512,1024,2048,4097])]
    P=np.concatenate([b[primes[b]] for b in bins]); counts=[np.sum(primes[b]) for b in bins]
    rr=[]; reg=[]
    for _ in range(512):
        R=np.concatenate([rng.choice(b,c,replace=False) for b,c in zip(bins,counts)])
        Q=np.concatenate([b[np.floor((np.arange(c)+rng.random())*len(b)/c).astype(int)] for b,c in zip(bins,counts)])
        rr.append(np.mean(resid[R]));reg.append(np.mean(resid[Q]))
    print('labels',name,len(P),np.mean(resid[P]),np.quantile(rr,[.05,.5,.95]),np.quantile(reg,[.05,.5,.95]))
L=np.log1p(2**20); j=np.arange(1,1025); om=np.sqrt((np.pi*j/L)**2+.25)
print('cavity',L,om[:3],np.diff(om)[-1],np.pi/L)
~~~

**Manager handoff and limitation.** This is a constructive, parameter-derived causal log phase + half-power amplitude example, but the half-power is exactly cancelled in energy flux, and the actual eigenfrequencies are nonarithmetic. Constant-g external field, ideal isothermal preparation, adiabatic linear response, unbounded density for an infinite column, arbitrary equal-mass gauge unit, no self-gravity or transverse dynamics: all are explicit. It does not derive primes or zeta modes. No fundamental discovery or broad falsification; suppress routine notification. P1 remains open. RESUME HERE: stop pursuing isolated logarithmic clock/half-amplitude analogies; next investigate whether nonlinear conservative *mixing of physically distinguishable mass parcels* generates a measurable selection rule beyond the smooth all-index transfer, with controls that preserve local hydrodynamic conservation. If mixing only yields ordinary additive acoustic resonances, retire this candidate rather than relabel integer sites as primes. Manager to independently audit this scope; do not edit BOARD.md.


## Physics AS12 — 2026-12-02 UTC: nonlinear mass-parcel acoustics generates tunable ordinary triads, not arithmetic selection

**Continuity.** Read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), latest BOARD.md P-M7 (2100a17d0be461ab72791ab14ecd9a8feb80a28a), and own AS11 (prior commit d07b3ccff8ab0b5492d5c889cf25db9c60390b4e; current pre-write blob 1125168e1e305676d222c5df751832b7e484c850). Follow exclusive assignment: local nonlinear mass-parcel mixing, not manager's transverse mediator or merger model. Historical full conversation transcripts not recovered; current directives and durable lane evidence sufficient. No old queue/gate/workflow/board edits. No RH proof, physical identification or novelty claim.

**Physical hypothesis.** The conservative hydrostatic model AS11 produces causal log phase and half-power displacement for all gauges, not just primes. Could its intrinsic nonlinear pressure law select a new arithmetic class of resonances? Test sum-frequency generation by the actual parcel dynamics rather than imposing a product rule or a logarithmic spectrum.

Take the downward dimensionless material coordinate X=x/H, time tau=c0*t/H, H=P0/(rho0*g), c0²=gamma*P0/rho0. Let displacement q(X,tau) be measured in H. For a one-dimensional adiabatic parcel with no crossing, its volume ratio is J=1+q_X>0. Eulerian pressure of that parcel is P_eq(X) J^(-gamma). Density and pressure backgrounds normalized by rho0,P0, satisfy P'=rho under constant gravity. Clamped q=0 at both ends. In units gamma P0 H per unit area, subtract the equilibrium energy and use hydrostatic balance to cancel the gravity term against the linear internal-energy term. Exact nonlinear Hamiltonian is
 H=integral_0^L [rho q_tau²/2 + P (J^(1-gamma)-1+(gamma-1)(J-1))/(gamma*(gamma-1))] dX.
This is positive for J>0 by convexity (gamma>1), with exact conservation for smooth clamped solutions. Momentum equation in material coordinates is rho q_tautau = partial_X[P*(1-J^(-gamma))/gamma]. Characteristic speed is sqrt(P/rho)*J^(-(gamma+1)/2) in material units; finite on a compact column while J stays bounded away from zero. No assumption of global shock-free continuum dynamics. A finite Galerkin truncation preserves the Hamiltonian exactly in continuous time by construction, and the integration below measures numerical drift, not continuum convergence after shock formation. Internal energy expansion is P[q_X²/2-(gamma+1)q_X³/6+O(q_X^4)].

Isothermal rho=P=exp(X). The orthonormal-in-mass linear eigenfunctions are B_n=sqrt(2/L) exp(-X/2) sin(pi*n*X/L), frequencies omega_n=sqrt((pi*n/L)^2+1/4). Set D_n=B_n'. Cubic potential overlap C_ijk=integral P D_i D_j D_k dX. For two weak pumps q_i=A_i cos(omega_i*tau), q_j=A_j cos(omega_j*tau), the leading mixed forcing of receiver k is (gamma+1)C_ijk A_i A_j cos(omega_i*tau)cos(omega_j*tau). Thus direct sum-frequency transfer needs both nonzero overlap and omega_k=omega_i+omega_j (within finite bandwidth). In a homogeneous g=0 cavity the cosine triple integral vanishes unless one index is the sum of the others; in this stratified cavity the exp(-X/2) factor and sine derivative terms permit non-additive index overlaps. This is ordinary nonlinear frequency mixing, not multiplicative unique factorization.

**Exact discriminating prediction.** Write r=L/(2*pi)>0. For k<=i+j, sqrt(i²+r²)+sqrt(j²+r²)>sqrt(k²+r²); square and compare, using sqrt((i²+r²)(j²+r²))>ij. Hence no exact positive-frequency additive-index triad in the isothermal cavity. For every k>i+j, the difference sqrt(i²+r²)+sqrt(j²+r²)-sqrt(k²+r²) starts negative at r=0, grows strictly (derivative r*(1/sqrt(i²+r²)+1/sqrt(j²+r²)-1/sqrt(k²+r²))>0), and tends to +infinity. There is exactly one resonant length per such triple, regardless of prime/composite labels; a nonzero cubic overlap is a separate condition. The union of exact positive-frequency triad lengths is at most countable. In particular (i,j,k)=(1,2,4) gives r²=-7+2sqrt(21), L0=9.245363743389884; no zeta/prime quantity used. Physical resonance length is H*L0 and frequencies scale as c0/H. At exact resonance leading mixed receiver displacement has a secular term (gamma+1) C_ijk A_i A_j*tau*sin(omega_k*tau)/(4 omega_k); valid only before appreciable pump depletion or other nonlinear corrections. Away from resonance the forced term is bounded at leading order with denominator omega_k²-(omega_i+omega_j)². A lab test would vary column length and measure the narrow resonance and its change with H, not expect a universal prime-log comb.

**Executed local container Python/NumPy/SciPy certificate (exit 0).** 12 modes, Gauss-Legendre 192 points; full nonlinear Hamiltonian, not a cubic-only unstable energy. Pump strain max .008 per mode, integrate to tau=360. DOP853 rtol=2e-10, atol=2e-12, max_step .4. For each case run both pumps and each pump separately. Receiver mixed diagnostic is the squared energy norm of the *difference* of the three trajectories at mode 4 divided by initial both-pump energy; not an additive energy decomposition or conserved fraction. Also report actual total receiver linear modal energy, normalized likewise. Stable stratified controls use rho=exp(aX), P=1+(exp(aX)-1)/a, a=.8,1.2; four seeded smooth jittered log-density profiles with hydrostatic P independently integrated, stable entropy slopes checked. Uniform g=0 control is a different equilibrium with ordinary acoustic exact additive triads. Length controls at .9 and 1.1 times L0. All model parameters chosen from constitutive physics or illustrative perturbations, not fitted to arithmetic. Numerical receipts (detuning, peak mixed diagnostic, peak total receiver, relative energy drift):
- Isothermal L0: 1.10e-14, .01703761149, .01737344477, 6.20e-10. omega=(.60453732,.84371883,1.44825615), |C124|=.01594568996.
- Isothermal .9 L0: .05866145215, .00031196346, .00031262708, 9.22e-10.
- Isothermal 1.1 L0: -.04955520166, .00012348256, .00014931497, 3.77e-10.
- Uniform: .33980195272, .06956103169, .02396591427, 6.50e-9. Direct C124 numerical zero (2.99e-16); large late mixed signal arises in fully nonlinear multichannel dynamics, not direct 1+2->4 coupling. No attribution of all higher-order processes to one channel.
- Power .8: .10758573395, .00012127374, .00012437020, 4.80e-10.
- Power 1.2: -.09635726513, .00002573199, .00005062477, 7.00e-10.
- Jitter seeds 0..3: detunings [-.0006391144,.0065177952,.0039841481,.0041260072]; mixed peaks [.01796652778,.01066386713,.01405196982,.01456365644]; total peaks [.01801321361,.01059976493,.01386318722,.01426831310]; drift <=6.16e-10. Similar ordinary resonance survives density disorder within linewidth. No prime-selective preference.
- Refined 20 modes, 320 quadrature points, rtol=2e-12: isothermal mixed .01703033260, total .01736600832, relative drift 5.91e-12. Max strain .01652. Across main cases max strain <.021. Not an error enclosure or native CI.
- 1128 ordered additive-index triads with i+j<=48 checked via numerical eigenvalues; minimum positive gap .02296437939, maximum .36535580057, consistent with exact proof.
- Weak-pump scale controls to tau=180: strains .004,.002,.001, mixed peaks iso [.001076513059,.0002693657081,.00006735664889], approximately factor four per halving (second-order displacement, normalized energy proportional to strain squared); uniform [.001292339262,.00008720269979,.00000554812355], approximately factor 15-16 per halving (higher-order mixed displacement, consistent with vanishing direct cubic channel). No claim to isolate every nonlinear term.
This is a reproducible nonlinear physical-model experiment with a scoped selection-law result. It rules out identifying this simple hydrostatic log transfer with a universal arithmetic resonance generator; it does not rule out all nonlinear media or the broad RH-as-law hypothesis. The cavity length is tuned to a constitutive sum-frequency resonance as a diagnostic, not fitted to primes or any zeta zero.

Executed reproduction script (same equations, controls and diagnostic; eigenvector signs may differ across LAPACK versions):
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import solve_ivp,quad
G=5/3
r=brentq(lambda r:np.hypot(1,r)+np.hypot(2,r)-np.hypot(4,r),0,10)
L0=2*np.pi*r
def setup(L,kind,a=1,seed=0,N=12,Q=192):
    z,w=roots_legendre(Q); x=(z+1)*L/2; w=w*L/2
    if kind=='uniform': rho=P=np.ones_like(x)
    else:
        if kind=='jitter':
            rng=np.random.default_rng(seed); b=rng.uniform(-.06,.06,3); f=np.arange(1,4)/2; p=rng.uniform(0,2*np.pi,3)
            def lr(t):return t+np.sum(b*(np.sin(f*t+p)-np.sin(p)))
            rho=np.exp([lr(t) for t in x]); P=1+np.array([quad(lambda t:np.exp(lr(t)),0,v,epsabs=1e-9)[0] for v in x]); slope=1+np.sum((b*f)[:,None]*np.cos(f[:,None]*x+p[:,None]),axis=0)
        else:
            rho=np.exp(a*x); P=1+np.expm1(a*x)/a; slope=a
        assert np.max(rho/P-G*slope)<1e-10
    k=np.pi*np.arange(1,N+1)/L; s=np.sin(x[:,None]*k); c=np.cos(x[:,None]*k)
    envelope=1 if kind=='uniform' else np.exp(-x[:,None]/2)
    B=envelope*s; D=envelope*(c*k-(0 if kind=='uniform' else .5)*s)
    M=B.T@((w*rho)[:,None]*B); K=D.T@((w*P)[:,None]*D)
    om2,U=eigh(K,M); om=np.sqrt(om2); D=D@U; W=w*P
    C=np.dot(W,D[:,0]*D[:,1]*D[:,3])
    return om,D,W,C
def run(L,kind,a=1,seed=0,N=12,Q=192,amp=.008,rtol=2e-10,tend=360):
    om,D,W,C=setup(L,kind,a,seed,N,Q)
    def rhs(t,y):
        q,v=y[:N],y[N:]; e=D@q
        return np.r_[v,D.T@(W*np.expm1(-G*np.log1p(e))/G)]
    def energy(y):
        q,v=y[:N],y[N:]; e=D@q
        return .5*np.sum(v*v,axis=0)+W@((np.expm1((1-G)*np.log1p(e))+(G-1)*e)/(G*(G-1)))
    t=np.linspace(0,tend,1801); outputs=[]; maxdr=0; maxstrain=0
    for inds in [(0,1),(0,),(1,)]:
        y=np.zeros(2*N)
        for i in inds:y[i]=amp/np.max(abs(D[:,i]))
        E0=energy(y); sol=solve_ivp(rhs,(0,tend),y,t_eval=t,method='DOP853',rtol=rtol,atol=rtol*1e-2,max_step=.4)
        assert sol.success
        dr=np.max(abs(energy(sol.y)-E0))/E0; maxdr=max(maxdr,dr)
        maxstrain=max(maxstrain,np.max(abs(D@sol.y[:N])))
        outputs.append((sol.y,E0))
    mixed=outputs[0][0]-outputs[1][0]-outputs[2][0]
    E4=.5*(mixed[N+3]**2+om[3]**2*mixed[3]**2)/outputs[0][1]
    total4=.5*(outputs[0][0][N+3]**2+om[3]**2*outputs[0][0][3]**2)/outputs[0][1]
    assert maxdr<1e-5 and maxstrain<.15
    det=om[3]-om[0]-om[1]
    print(kind,round(L,8),a,seed,N,Q,'omega',om[[0,1,3]],'det',det,'C',C,'mixed max/final',E4.max(),E4[-1],'total max',total4.max(),'energy drift',maxdr,'strain',maxstrain,flush=True)
    return det,E4.max(),maxdr
if __name__=='__main__':
    print('resonant L',L0,'r',r,flush=True)
    for L,kind,a,seed in [(L0,'iso',1,0),(.9*L0,'iso',1,0),(1.1*L0,'iso',1,0),(L0,'uniform',1,0),(L0,'power',.8,0),(L0,'power',1.2,0)]+[(L0,'jitter',1,s) for s in range(4)]:run(L,kind,a,seed)
    run(L0,'iso',N=20,Q=320,rtol=2e-12)
    om,*_=setup(L0,'iso',N=48,Q=384)
    gaps=[om[i-1]+om[j-1]-om[i+j-1] for i in range(1,48) for j in range(1,49-i)]
    print('additive triads',len(gaps),min(gaps),max(gaps),flush=True)
    assert min(gaps)>0
    for kind in ['iso','uniform']:
        for a in [.004,.002,.001]:run(L0,kind,amp=a,tend=180)
~~~

**Manager handoff / RESUME HERE.** P1 OPEN. Retire this simple hydrostatic clock/pressure-mixing candidate as a direct arithmetic generator. It produces a physical log coordinate, a flux-normalized half exponent, and ordinary geometry-dependent nonlinear triads; these are not independent signatures of prime arithmetic. No substantial new fundamental discovery or decisive broad falsification, suppress routine notification. Next distinct lane action: test whether a conservative *scattering composition* (rather than mode frequencies of a fixed resonator) can generate a multiplicative family through autonomously interacting propagating pulses, with energy and independent physically observed labels; reject any design that names factors as primes in advance. Compare noninteracting and shuffled collision controls. Manager may audit AS12; do not edit manager board. Prior useful evidence preserved.


## AS13 — 2026-12-02 UTC: autonomous nonlinear multiport pulse composition

P1 OPEN; manager handoff. Status: analytic model result and executed numerical certificate, PHYSICAL IDENTIFICATION PENDING; not fundamental discovery, not RH proof, not CI. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD 9b179049b18b19544a0de88bc3c0f664dc9ff40b (P-M8 explicitly assigns multiport composition), AS12 lane tail, SCATTERING 9a87e9996518b22effdd7c7beec0081ad5611d57 (distinct metric rotor model), continuity 61459cfddab270c187cf628ed60b84749d290a0c, old state/log/protocol headers. Prior recorded acoustic/hydrostatic and spin results preserved, not re-executed. Full historical transcripts not available here. Manager already studied integrable two-kink shifts and generic half exponent; this is distinct. No protected files or gates altered.

**Physical hypothesis.** Autonomous conservative serial nonlinear wave junctions with multiple independent output channels might produce a scalar multiplicative transmission law, hence additive logarithmic gain independent of ordering, as a necessary first ingredient for an Euler-product-like description. Do not label ports with primes or assume that ordered histories are commutative. Test wave action and energy independently. A scalar factorization is only one candidate, not a requirement of all possible physical arithmetic laws.

Take a main discrete waveguide and two side leads, with weighted graph Laplacian L and positive onsite V at each junction. With dimensionless amplitudes z_j and dimensionless time t = J0 t_phys/hbar (J0 a positive hopping energy, or use an independently measured inverse coupling time for classical coupled-mode envelopes), take

    H = sum_edges w_ij |z_i-z_j|^2 + sum_j V_j |z_j|^2 + (1/2) sum_j g_j |z_j|^4,
    i dz/dt = (L+V)z + g |z|^2 z.

H>=0, N=sum |z|^2; H and N exactly conserved by Hamilton equations and global phase invariance, respectively. Local action continuity d|z_i|^2/dt= -2 sum_j w_ij Im(conj(z_i) z_j), i.e. outward current J_ij=2 w_ij Im(conj(z_i)z_j), antisymmetric. No externally switched junction, absorption, random phase assumption or spectral input. This is a discrete nonlinear Schrödinger coupled-mode model, not a strictly relativistic field (tails are not identically zero outside a light cone). N fractions below are integrated action fractions, not frequency-resolved energy fractions; total H is checked separately. Leads initially unexcited, packet incident from left; main hopping and side lead hopping 1, junction parameters A=(w,V,g)=(.7,.3,35), B=(1.2,.1,65), declared dimensionless test choices not fits. Side lead coupling w, independent port identity by geometric connection. Pulse norm 1 and wave-number 1.15; all spacings integers 8..13 examined without selecting a preferred one. Compare uncoupled-nonlinearity linear control, order swap at same input norm and energy (pulse initially far away), single-junction multiplication and downstream input-norm-matched single junction. These controls have the same local dispersion; a power-law spectral control is not relevant to this local factorization test because no spectral scaling law is measured.

**Exact linear control.** For w,V at one junction, E=2-2cos k, k in (0,pi), side outgoing amplitude relative to junction a is w/(1+w-E-exp(ik)). Eliminating side gives U=w+V-w^2/(1+w-E-exp(ik)), t=2i sin k/(2i sin k-U), r=t-1. For two junctions separated by d, the amplitude (up to free propagation phase convention) is

    t_AB = t_A t_B / (1-r_A r_B exp(2ikd)).

This follows from summing repeated reflections (or solving the two linear equations), |r_A r_B|<1 for these open channels. Same t for BA in this reciprocal linear geometry, but reflection and side fractions can differ for an incident left packet. No scalar multiplicativity in general, even though the full multichannel scattering matrix is flux-conserving. In a random relative round-trip phase control, uniform phi averaging yields |t_A t_B|^2/(1-|r_A r_B|^2), by the geometric series with conjugate cross terms integrated out; this is not |t_A t_B|^2. Thus removing coherent cross terms alone does not remove repeated traversal probabilities. The random phase control is a deliberate analytic null, not autonomous nonlinear physics.

**Executed local experiment.** NumPy/SciPy DOP853 finite graph main 850, side 400 per port, initially Gaussian envelope sigma=26 around main site 200 and first junction at 400, final t=220, 45 sampled invariant checks, 2e-9 relative tolerance, 6e-11 absolute. Boundaries monitored, terminal 20 sites of every lead/main combined action <4e-10 in refined runs; this is a finite-domain proxy, not an analytic no-reflection bound. Outgoing R,T measured outside 40 sites of junction region, side action summed separately, residual main near junction <=2.5e-7 of initial norm at final time. Four refinement/time checks at d=10, rtol=2e-11 and tf=220 or 230. First execution and random null command both exit 0. 34 total ODE cases (2 linear singles + 12 linear pairs + 2 nonlinear singles + 2 norm-matched singles + 12 nonlinear pairs + 4 refinement/time checks). Max sampled relative energy drift <6.53e-8 baseline and <3.93e-10 refined; action drift <6.48e-8 baseline and <3.90e-10 refined. These are numerical sampled invariant drifts, no interval guarantee.

Single-junction transmitted action linear A .518773741, B .376951479, naive product .195552529. Nonlinear A .489796983, B .362173032, product .177391258. Nonlinear downstream norm-matched isolated products: AB .181273881, BA .184007343. Norm matching does not reproduce full incident waveform; deliberately tests the scalar gain approximation.

d | linear AB=BA | nonlinear AB | nonlinear BA
---|---:|---:|---:
8 | .265600944 | .257232006 | .258841207
9 | .145608099 | .128170497 | .129436890
10 | .220546928 | .208022871 | .216932700
11 | .222516602 | .210251485 | .210005476
12 | .147064675 | .128261349 | .132312890
13 | .258650627 | .253572640 | .256346624

Analytic linear formula averaged over initial Fourier probability weight agrees with all 12 simulations to absolute 1.07e-7 or better. The nonlinear order change at d=10 survives refinement: AB .208022880, BA .216932710 (absolute difference .008909830), unchanged to shown precision when tf extended to 230. For AB at d=10, output action fractions R .11248555, T .20802288, side A .43030710, side B .24918446; BA R .11964454, T .21693271, side B .53785482, side A .12556793. The varying transmission and noncommutation are ordinary coherent backscatter/nonlinear state dependence. They are far larger than invariant errors, but do not establish arithmetic specificity. Seed 20261202, 1024 uniform round-trip phases applied to the *linear analytic* formula, same momentum density: mean .2026322332, MC SE .0016235927; exact phase-averaged prediction .2018072204 versus single-pass spectral product .1955480700; observed range .141372523.. .288076370. Not 1024 physical evolutions. The phase-randomized average still does not equal scalar multiplication.

Reproduction (executed in local Python; run with OPENBLAS_NUM_THREADS=1, NumPy/SciPy; not CI):

~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.integrate import solve_ivp
A=(.7,.3,35.); B=(1.2,.1,65.)
N=850; M=400; X=200; J=400; K=1.15; SIG=26.; TF=220.
def run(seq,d=10,scale=1.,linear=False,rtol=2e-9,tf=TF):
    n=N+M*len(seq); rows=[]; cols=[]; vals=[]; diag=np.zeros(n); g=np.zeros(n)
    def edge(a,b,w=1.):
        diag[a]+=w;diag[b]+=w;rows.extend([a,b]);cols.extend([b,a]);vals.extend([-w,-w])
    for i in range(N-1):edge(i,i+1)
    for q,(w,v,gg) in enumerate(seq):
        j=J+q*d; b=N+q*M;edge(j,b,w);diag[j]+=v;g[j]=0 if linear else gg
        for i in range(b,b+M-1):edge(i,i+1)
    ids=np.arange(n);rows.extend(ids);cols.extend(ids);vals.extend(diag)
    L=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsr()
    z=np.zeros(n,complex); x=np.arange(N);z[:N]=np.exp(-(x-X)**2/(4*SIG**2)+1j*K*x);z*=np.sqrt(scale/np.vdot(z,z).real)
    def H(z):return np.vdot(z,L@z).real+.5*np.dot(g,abs(z)**4)
    def f(t,z):return -1j*(L@z+g*abs(z)**2*z)
    h0=H(z);sol=solve_ivp(f,(0,tf),z,method='DOP853',rtol=rtol,atol=rtol*.03,t_eval=np.linspace(0,tf,45));assert sol.success
    ed=max(abs(H(s)/h0-1) for s in sol.y.T);nd=max(abs(np.vdot(s,s).real/scale-1) for s in sol.y.T)
    s=sol.y[:,-1];p=abs(s)**2/scale;lo=J-40;hi=J+(len(seq)-1)*d+40
    out=np.array([sum(p[:lo]),sum(p[hi:N]),*(sum(p[N+q*M:N+(q+1)*M]) for q in range(len(seq))),sum(p[lo:hi])])
    boundary=sum(p[:20])+sum(p[N-20:N])+sum(sum(p[N+(q+1)*M-20:N+(q+1)*M]) for q in range(len(seq)))
    print(('L' if linear else 'NL'),str(seq),d,scale,tf, 'out',np.round(out,9),'drift',ed,nd,'boundary',boundary,flush=True)
    assert ed<2e-6 and nd<2e-6 and boundary<1e-4
    return out,ed,nd
def coeff(spec,k):
    w,v,_=spec;E=2-2*np.cos(k);U=w+v-w*w/(1+w-E-np.exp(1j*k));r=U/(2j*np.sin(k)-U);return 1+r,r
def predicted(seq,d):
    k=np.linspace(K-8/SIG,K+8/SIG,20001); weight=np.exp(-2*SIG**2*(k-K)**2);weight/=weight.sum()
    t,r=coeff(seq[0],k)
    if len(seq)==2:
        u,s=coeff(seq[1],k);t=t*u/(1-r*s*np.exp(2j*k*d))
    return np.dot(weight,abs(t)**2)
if __name__=='__main__':
    for linear in [True,False]:
        oneA,*_=run([A],linear=linear);oneB,*_=run([B],linear=linear)
        print('single transmissions',oneA[1],oneB[1], 'product',oneA[1]*oneB[1],flush=True)
        if not linear:
            BA,*_=run([B],scale=oneA[1]);AB,*_=run([A],scale=oneB[1]);print('matched cascade',oneA[1]*BA[1],oneB[1]*AB[1],flush=True)
        for d in [8,9,10,11,12,13]:
            for seq in [[A,B],[B,A]]:
                out,*_=run(seq,d,linear=linear)
                if linear:
                    ex=predicted(seq,d);print('linear predicted',ex,'diff',out[1]-ex,flush=True);assert abs(out[1]-ex)<.008
    for seq in [[A,B],[B,A]]:
        run(seq,10,rtol=2e-11,tf=220);run(seq,10,rtol=2e-11,tf=230)
    k=np.linspace(K-8/SIG,K+8/SIG,20001);w=np.exp(-2*SIG**2*(k-K)**2);w/=w.sum()
    a,r=coeff(A,k);b,s=coeff(B,k);q=abs(a*b)**2
    avg=np.dot(w,q/(1-abs(r*s)**2));prod=np.dot(w,q)
    rng=np.random.default_rng(20261202);ph=rng.uniform(0,2*np.pi,1024)
    v=np.array([np.dot(w,q/abs(1-r*s*np.exp(1j*p))**2) for p in ph])
    print(avg,prod,v.mean(),v.std(ddof=1)/32,v.min(),v.max())
~~~

**Interpretation and prediction.** A calibrated conservative coupled-mode waveguide can measure the order-sensitive transmitted action at fixed pulse input and junction positions, and the exact linear repeated-reflection control. No arithmetic labels or observed logarithmic prime spectrum arise in this model. Conservation alone cannot justify commuting scalar transmission factors. This is a scoped exclusion of the naive product mechanism, not decisive evidence against RH-as-physics or a new universal law. Do not send routine notification. Manager may audit.

**RESUME HERE AS13.** Retire scalar transmission multiplication for ordinary reflective serial multiports. Next distinct test: independently constrained reflectionless/chiral multiport routing with unitary mode mixing and autonomous local nonlinear terms, determine whether a physically protected commuting *observable* (not assumed commuting amplitudes) survives rearrangement, with matched scrambled channel control. If only total norm is protected, reject this direct product route; explore dynamical selection of elementary cycles instead, coordinate with manager to avoid feedback-loop duplicate. Prior records, schedules and protected gates unchanged.


## AS14 — 2026-12-02 UTC: reflectionless chiral multiport composition

P1 OPEN. Manager handoff per latest BOARD P-M9, arithmetic lane; AS13 baseline blob e9d2db22d79f6ebba7f117919e9d34e1be77654d. Preflight read root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, latest BOARD including P-M9, lane tail, old continuity/state/log/protocol headers. No Cathedral native or CI claim; old research untouched. Prior AS13 results repository-reported, not rerun. Full old conversation records not retrieved. Status analytic model result plus executed local numerical certificate, PHYSICAL IDENTIFICATION PENDING.

**Hypothesis.** Removing backward scattering might protect a nontrivial, order-independent multiplicative scalar observable that could support arithmetic structure without assuming commuting amplitudes. Test two forward-only polarization channels, fixed positive travel times and static Kerr sections, not a feedback loop. The channel model is an ideal chiral coupled-mode approximation: no backwards channel by construction, experimentally testable in a unidirectional waveguide; not a model of arbitrary relativistic fields. Units t=t_phys/t0, omega=omega_phys t0; delays d>0 in t0, field amplitude measured in a fixed action-density unit; nonlinear coefficients dimensionless phase per normalized intensity, chosen test values, not fits. No primes/zeta/golden constants prescribed. Finite forward causal support follows from each delay and time-local phase/mixing operation (idealized zero-thickness phase sections can be realized in retarded time by a finite common-delay Kerr section, adding common delays only).

For one element A let U_A(omega)=R_A diag(exp(-i omega d_Aj)) R_A† using Fourier convention exp(-i omega t), and D_A=R_A diag(d_Aj) R_A† positive. In the linear limit, Q_A=i U_A† dU_A/domega=D_A (Wigner-Smith delay with this sign convention). Then for chronological AB, U=U_B U_A and
Q_AB=D_A+U_A† D_B U_A, det U_AB=exp(-i omega (tr D_A+tr D_B)), tr Q_AB=tr D_A+tr D_B.
The trace delay and determinant phase are protected, even though individual delays and polarized transmission are generally order dependent. Q_AB positive; spectral trace is independent of frequency for this pure-delay model. In any continuous scalar group character chi on U(2), positive real-valued chi is trivial (compact image in positive reals). For a unit-circle character, every SU(2) element is conjugate to its inverse, so chi on SU(2) takes values in {+1,-1}; connectedness makes it 1. Thus chi factors through determinant and is det^k for integer k (continuous circle characters). This classification is only for multiplicative scalar functions on the entire U(2), not arbitrary state-dependent or multielement observables. Protected phase exists but is a generic additive delay, not a mechanism selecting elementary prime factors or logarithmic spacings. Arbitrarily varying positive delays preserves all these identities. No universal identification of the arithmetic half threshold follows.

Nonlinear section in local basis: p_j=|a_j|², a_j -> a_j exp(-i lambda(g_j p_j+c p_other)), then rotate back. This is the exact Hamiltonian flow of local density lambda*(sum g_j p_j²/2+c p_1 p_2) for unit propagation interval in retarded frame, with reciprocal cross-Kerr c, no external time switching. Norm/action N=int sum p dt exactly conserved; spectral first moment P=int Im(a† partial_t a)dt also conserved: change is -lambda int sum p_j partial_t(g_j p_j+c p_other)dt = -lambda int partial_t(sum g_j p_j²/2+c p_1 p_2)dt =0 for decaying or periodic pulses. Linear mixing and shifts preserve both by unitarity at each frequency. In narrowband envelope interpretation carrier plus first moment is the frequency-weighted action; do not identify the propagation generator with a common conserved longitudinal Hamiltonian across dissimilar static sections or assert exact full electromagnetic energy for this effective model. Nonlinear phase can change spectra while preserving N,P; no nonlinear frequency-by-frequency U(2) scattering matrix is presumed.

**Executed certificate.** Local container, NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/as14.py, exit 0. Linear 2001 frequencies [-4,4], two deterministic rotations, identical-axis control, 256 seeded scrambled axes/angles (not claimed Haar), and power-law delay controls d_j=j^p for j=1..4, p=.5,1,2. Pulse sampled on 128 time units, 2048,8192,16384 grid points, initial unit-action Gaussian exp(-t²/18+i .35t)*(1,.42 exp(.4i)), same input AB/BA. Positive delays [.65,1.45] and [.9,2.1], rotations exp(-i .47 sigma_y), exp(-i .68 (sigma_x+sigma_z)/sqrt(2)); self-Kerr [2.2,3.1] and [3.4,1.7], cross .8 and 1.1; gains 0,1,3. No chosen arithmetic labels.

Linear generic max polarized |U00|² order difference .8212647848557926, max |(Q_AB-Q_BA)00| .540615042009867, sampled minimum delay eigenvalue 1.631072772579606. Max determinant and trace errors 4.03e-15 and 1.56e-15, unitarity error 8.89e-16. Shared-axis control polarized and delay differences below 6.7e-16. Note: trace equality is exact analytic, sampling just verifies implementation. Pulse at Ngrid=8192:
gain | output channel 0 AB | BA | centroid AB | BA | overlap magnitude AB/BA
---|---:|---:|---:|---:|---:
0 | .671442318 | .712564986 | 1.90436888 | 1.87745360 | .996288640
1 | .757622889 | .771456102 | 1.88787416 | 1.87779549 | .998325922
3 | .881117736 | .867124169 | 1.84615814 | 1.91330518 | .982733159
All displayed values reproduce at 2048 and 16384. Relative interferometric phase arg<BA,AB> at gain 3 = -.0970434773 rad. Shared-axis nonlinear control still yields small channel-0 difference .000186045 and nonidentical waveforms (overlap .999999644), whereas shared-axis linear control is identical. Kerr cross-channel phase modulation samples different retarded times under differing delays; removing reflections and aligning linear axes does not force nonlinear waveform composition to commute. Scrambled controls median abs channel-0 order difference .01584760538, 5th/95th percentiles .00167647/.03195497. Max errors in N,P for controls 6.67e-16,3.34e-16; pulse edge action |t|>50 below 7e-32 (periodic-grid boundary proxy only). Across scrambled linear controls maximum determinant/trace/uncertainty errors 4.44e-15,3.13e-15,1.34e-15 respectively (last is unitarity, not physical uncertainty); minimum delay eigenvalue >1.55. Power-law delay controls have max polarized order differences .4894263,.8663846,.8565704 and trace errors <=1.26e-14. No arithmetic-specific measurement exists: protected trace has the identical sum rule in every control.

Reproduction (same executed script, compact):
~~~python
import numpy as np
rng=np.random.default_rng(20261202)
I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1.,-1.]);Y=np.array([[0,-1j],[1j,0]])
def rot(n,a):
 n=np.array(n)/np.linalg.norm(n);return np.cos(a)*I-1j*np.sin(a)*(n[0]*X+n[1]*Y+n[2]*Z)
A=(np.array([.65,1.45]),rot([0,1,0],.47),np.array([2.2,3.1]),.8)
B=(np.array([.9,2.1]),rot([1,0,1],.68),np.array([3.4,1.7]),1.1)
w=np.linspace(-4,4,2001)
def U(s,w):
 d,R,*_=s;return (R[None,:,:]*np.exp(-1j*w[:,None,None]*d[None,None,:]))@R.conj().T
def D(s):
 d,R,*_=s;return (R*d)@R.conj().T
def linear(a,b):
 ua,ub=U(a,w),U(b,w);v=ub@ua;u=ua@ub
 q=D(a)+ua.conj().transpose(0,2,1)@D(b)@ua
 p=D(b)+ub.conj().transpose(0,2,1)@D(a)@ub
 de=max(np.max(abs(np.linalg.det(v)-np.exp(-1j*w*(sum(a[0])+sum(b[0]))))),np.max(abs(np.linalg.det(v)-np.linalg.det(u))))
 te=max(np.max(abs(np.trace(q,axis1=1,axis2=2)-sum(a[0])-sum(b[0]))),np.max(abs(np.trace(q-p,axis1=1,axis2=2))))
 ue=np.max(abs(v.conj().transpose(0,2,1)@v-I))
 return np.max(abs(abs(v[:,0,0])**2-abs(u[:,0,0])**2)),np.max(abs((q-p)[:,0,0])),np.min(np.linalg.eigvalsh(q)),de,te,ue
def wave(a,b,N=8192,gain=1):
 t=np.arange(N)*128/N-64;dt=128/N;f=2*np.pi*np.fft.fftfreq(N,dt)
 z0=np.exp(-t*t/18+1j*.35*t)[None,:]*np.array([[1.],[.42*np.exp(.4j)]])
 z0=z0/np.sqrt(dt*np.sum(abs(z0)**2))
 def obs(z):
  p=abs(z)**2;F=np.fft.fft(z,axis=1)
  return np.array([dt*p.sum(),dt/N*np.sum(f*abs(F)**2),dt*p[0].sum(),dt*np.sum(t*p),dt*np.sum(p[:,abs(t)>50])])
 def step(z,s):
  d,R,g,c=s;local=R.conj().T@z;local=np.fft.ifft(np.fft.fft(local,axis=1)*np.exp(-1j*d[:,None]*f),axis=1);p=abs(local)**2
  local*=np.exp(-1j*gain*(g[:,None]*p+c*p[::-1]));return R@local
 z=step(step(z0,a),b);y=step(step(z0,b),a);o=obs(z0);q=obs(z);p=obs(y)
 phase=np.angle(dt*np.vdot(y,z))
 return np.array([q[2],p[2],q[3],p[3],abs(dt*np.vdot(y,z)),phase,max(abs(q[0]-o[0]),abs(p[0]-o[0])),max(abs(q[1]-o[1]),abs(p[1]-o[1])),max(q[-1],p[-1])])
C=(B[0],A[1],B[2],B[3]);print('linear generic',linear(A,B));print('linear commute',linear(A,C))
for n in [2048,8192,16384]:
 for gain in [0,1,3]:print('pulse',n,gain,wave(A,B,n,gain))
print('commuting pulses',wave(A,C),wave(A,C,gain=0))
vals=[];ls=[]
for k in range(256):
 R=rot(rng.normal(size=3),rng.uniform(0,np.pi));s=(B[0],R,B[2],B[3])
 vals.append(wave(A,s,2048));ls.append(linear(A,s))
v=np.array(vals);l=np.array(ls)
print('scrambled',np.median(abs(v[:,0]-v[:,1])),np.quantile(abs(v[:,0]-v[:,1]),[.05,.95]),v[:,6:].max(axis=0))
print('linear controls',np.median(l,axis=0),l.min(axis=0),l.max(axis=0))
for p in [.5,1,2]:
 a=(np.array([1.,2**p]),A[1],A[2],A[3]);b=(np.array([3**p,4**p]),B[1],B[2],B[3]);print('power-delay',p,linear(a,b),wave(a,b))
assert max(v[:,6])<1e-12 and max(v[:,7])<1e-11 and max(v[:,8])<1e-12
assert np.max(l[:,3:])<1e-12 and np.min(l[:,2])>0
~~~

**Physical prediction:** calibrate the two passive delay matrices separately by polarization-resolved coherent measurements. Swap serial sections and measure the determinant phase derivative (identical sum of four calibrated delays), the polarized spectral response (generically different) and time-resolved nonlinear output at the same incident action/first moment. A robust prime-specific delay spectrum cannot be attributed to this trace identity, since it survives generic arbitrary delays. This model is not a lab test, and does not exclude other physical mechanisms or prove RH.

**RESUME HERE / manager handoff:** retire direct scalar multiplication of chiral multiport transmission as arithmetic generator. A protected scalar does exist, but only an ordinary determinant phase character for the linear group, with no arithmetic selection; positive scalar group characters trivial. Nonlinear observable ordering still differs. No substantial novel fundamental law, no routine notification. Next distinct direction subject to manager board: open chiral branching/recombining wave network in which path *counts* (not transmission amplitude) are measured by distinguishable emissions, test growth of irreducible path families against generic branching and scrambled controls. Avoid closed-feedback lane; if no autonomous discrete elementary labels, do not relabel paths as primes. Preserve prior records and schedules.


## AS15 — 2026-12-02 UTC: open branching/recombining path counts, which-path tags and irreducible histories

P1 OPEN. Manager handoff BOARD P-M10, blob c587efd534f8c7af18ef78d7f5d66f929ea09b6b; arithmetic lane AS14 blob 8b9c227af85b639a7a0b787ebd83f0be9c817651. Root AGENTS and old state/log/protocol/continuity headers read. Old research untouched, historical full conversations not independently recovered. AS14 is repository-reported, not rerun. Status: exact model derivation plus executed numerical certificate, physical identification pending. No Cathedral native or CI claim.

**Hypothesis.** Static conservative forward branching with recombination may generate elementary distinguishable path families and a physically protected factorization law without imposing prime labels. Test a finite open chain of spatially separated two-port couplers with positive delays, no feedback loops and no external time-dependent switching. This is the feed-forward version of standard time-multiplexed quantum walks (background: https://doi.org/10.1088/1367-2630/18/6/063017 ; which-path and dephasing context https://doi.org/10.1088/1367-2630/16/12/123052). No novelty claimed for quantum walks. Units t=t_phys/tau, delay d_i tau, lengths c_g d_i tau with finite calibrated group velocity c_g, identical carrier frequency. The ideal pulses occupy orthogonal time bins (e.g. compact disjoint envelope duration less than tau); coin/delay matrices are lossless and frequency independent apart from linear phase on the relevant bandwidth. Real filters/dispersion and tag implementation require separate calibration. Real orthogonal coin C(theta)=[[cos theta,sin theta],[sin theta,-cos theta]], delays (1,1+d_i) in units tau. All theta tested strictly between 0 and pi/2, so both branches accessible. Start single pulse port 0 time 0.

Coherent operation a'_j(t+d_j)=sum_k C_jk a_k(t). Coin and conditional time translation are each unitary on the full time-bin/port space; hence total wave action conserved and, for static ideal elements, summed frequency-resolved energy also conserved. Every path has positive propagation delay. Which-path control attaches an orthogonal record to each successive output port (a controlled unitary into degenerate ancilla registers; no measurement/postselection of transmitted probability). On tracing records, p'_j(t+d_j)=sum_k |C_jk|² p_k(t). This is a model of perfect path tagging, not a claim that the detector is energy-free. Untagged counts and monitored probabilities are different observables: integer c'_j=sum_k c_k; probability p depends on calibrated coin. With unbiased Hadamard coins p=c/2^N, but coherent amplitude is signed sum divided by 2^(N/2), not square root of count. The exact norm, all tagged-record probabilities and their time/port marginal sum to one; no prime statistics or zeta spectral amplitudes were input.

**Irreducibility test.** With homogeneous delays a,b>0 for output ports 0,1, define an elementary return word to port 0 as having no intermediate port 0. There is one such word 1^(k-1)0 for each integer k>=1, of length k and duration a+(k-1)b. Every word starting at port 0 and ending there decomposes uniquely into an ORDERED sequence of these excursions (cut after every zero). At fixed N, there are 2^(N-1) such words and choose(N-1,m-1) with exactly m elementary returns. This is ordinary ordered composition, not multiplicative unique factorization. Words 010 and 100 have different excursion orders [1,2] and [2,1], but the same total delay 2a+b and same final port. At unbiased coins their combined coherent probability is 1/2, versus tagged marginal 1/4 (N=3, a=1,b=2); each amplitude is +2^(-3/2). If excursions are declared unordered, the words are identified by hand, not by the optical dynamics. Multiple unrelated partitions can also have equal duration. Homogeneous positive integer delays yield a count generating function across all depths, G(z)=1/(1-z^a/(1-z^b))=(1-z^b)/(1-z^a-z^b), including empty word. Equivalently G(z)=1+z^a/(1-z^a-z^b). For a=1,b=2 the coefficient for t>=1 is the Fibonacci number F_t: golden growth factor phi arises from these chosen two commensurate delays alone, without any prime structure. For coprime a,b, nonnegative count growth factor is 1/r where r^a+r^b=1, 0<r<1. Proof: r is a simple root, no denominator roots inside |z|<r by triangle inequality, and equality on |z|=r requires both z^a and z^b positive real, forcing z=r by coprimality; numerator at r positive. The coefficient leading asymptotic is a positive constant times r^(-t). Changing the delay ratio changes the factor; this is not a golden universal law. G is a count over a collection of different-depth chains, not a measured stationary eigenfrequency spectrum, not an energy divergence. A tapped experiment would need to account for tap fractions and depth-resolved counts rather than sum unweighted intensities over all depths.

For nonuniform delays d_i=2^i, unique subset sums distinguish all 2^N paths in arrival bins (apart from the independent final-port label). For arbitrary independent continuous delay increments, distinct subset sums coincide with probability zero: each equality is a nonzero linear relation defining a measure-zero hyperplane, finitely many for fixed N. Then tagged and untagged output probabilities agree for any coins because each time bin has at most one history; no interference between histories. This restores path identity by stage-specific geometric labels, NOT a common intrinsic multiplicative alphabet. Generic integer increments instead cause substantial degeneracy. No new physical prime selection arises in these open-chain models.

**Executed certificate** in JS isolate (no external input). 391 full walk configurations: 3 homogeneous, 3 power tapers, 1 unique subset-sum control, 128 each of independent random integer delays, scrambled linear-delay order and random coin angles. Fixed seed 20261202 LCG; controls are deterministic pseudorandom, not a claim of random-prime phases. Exact integer counts through N=32 (below 2^53) and integer signed Hadamard count for amplitudes; exact BigInt growth counts through t=90; 4095 ending-zero histories enumerated independently through depth 12. The code asserts conservation at each layer, binomial identities, signed amplitudes, uniform probability weights, unique control and ordered composition identity. Inverse participation number is 1/sum p² on joint (time,port) bins, TV is half the L1 difference between monitored and coherent marginals, dark for unbiased coins is exactly zero signed integer count in occupied bins (for nonuniform coins only a numeric threshold 1e-24). No fitting. At N=32, 4,294,967,296 histories reduce to 64 joint bins for homogeneous delays; largest bin has 300,540,195 histories. TV .7332602823, monitored effective bins 19.81695, coherent 13.73704. Random-delay TV median .48564; shuffled linear-delay median .48577; random-coin homogeneous median .54874. Deterministic p=.5,1,2 taper TV .64628,.56846,.48780; exact dark bins 2,6,284. For N=12 uniquely addressed histories, TV 1.68e-16 and multiplicity one. Maximum action discrepancy across all configurations <=1.56e-15. Delay-count growth factors for (1,2),(1,3),(2,3),(1,4) respectively 1.61803398875,1.46557123188,1.32471795724,1.38027756910; ratio of counts at t=90 and 89 matches these to floating accuracy (not an asymptotic proof; analytic root argument above). Delay ratio is varied as an experimental control, no golden parameter fitted.

Reproduce with Node or any standard JS engine (call console.log(JSON.stringify(experiment(),null,2)); exact executed function follows):
~~~javascript
function experiment(){
 let state=20261202;
 const rng=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);
 const sum=a=>a.reduce((x,y)=>x+y,0);
 const choose=(n,k)=>{if(k<0||k>n)return 0;let a=1;for(let j=1;j<=k;j++)a=a*(n-j+1)/j;return Math.round(a)};
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 function walk(ds,angles){
  const n=ds.length,L=1+n+sum(ds),alloc=()=>[new Float64Array(L),new Float64Array(L)];
  let A=alloc(),P=alloc(),C=alloc(),S=alloc();A[0][0]=P[0][0]=C[0][0]=S[0][0]=1;let maxerr=0;
  const uniform=angles.every(a=>a===Math.PI/4);
  for(let i=0;i<n;i++){
   let a=alloc(),p=alloc(),c=alloc(),s=alloc(),x=Math.cos(angles[i]),y=Math.sin(angles[i]),d=1+ds[i];
   for(let t=0;t<L-d;t++){
    a[0][t+1]=x*A[0][t]+y*A[1][t];a[1][t+d]=y*A[0][t]-x*A[1][t];
    p[0][t+1]=x*x*P[0][t]+y*y*P[1][t];p[1][t+d]=y*y*P[0][t]+x*x*P[1][t];
    c[0][t+1]=c[1][t+d]=C[0][t]+C[1][t];
    if(uniform){s[0][t+1]=S[0][t]+S[1][t];s[1][t+d]=S[0][t]-S[1][t];}
   }
   A=a;P=p;C=c;S=s;maxerr=Math.max(maxerr,Math.abs(sum(a[0].map(z=>z*z))+sum(a[1].map(z=>z*z))-1),Math.abs(sum(p[0])+sum(p[1])-1));
   check(sum(c[0])+sum(c[1])===2**(i+1),"path count");
  }
  let support=0,mult=0,tv=0,iq=0,ip=0,dark=0,entropy=0;
  for(let j=0;j<2;j++)for(let t=0;t<L;t++){let q=A[j][t]**2,p=P[j][t],c=C[j][t];if(c){support++;mult=Math.max(mult,c);if(uniform?S[j][t]===0:q<1e-24)dark++;}tv+=Math.abs(p-q)/2;iq+=q*q;ip+=p*p;if(p>0)entropy-=p*Math.log(p);}
  check(maxerr<2e-12,"conservation");
  if(ds.every(d=>d===1))for(let k=0;k<=n;k++){check(C[0][n+k]===choose(n-1,k),"binomial 0");check(C[1][n+k]===choose(n-1,k-1),"binomial 1");}
  if(uniform)for(let j=0;j<2;j++)for(let t=0;t<L;t++){
   check(Math.abs(P[j][t]-C[j][t]/2**n)<2e-14,"uniform path probability");
   check(Math.abs(A[j][t]-S[j][t]/2**(n/2))<2e-13,"exact signed count amplitude");
  }
  return {support,maxMultiplicity:mult,tv,coherentIPR:1/iq,monitoredIPR:1/ip,dark,maxerr,entropy,port0:sum(P[0])}
 }
 const N=32,H=n=>Array(n).fill(Math.PI/4),hom=n=>Array(n).fill(1);
 const baseline=[8,16,32].map(n=>({n,...walk(hom(n),H(n))}));
 const powers=[.5,1,2].map(p=>({p,...walk(Array.from({length:N},(_,i)=>Math.round((i+1)**p)),H(N))}));
 const unique=walk(Array.from({length:12},(_,i)=>2**i),Array.from({length:12},()=>.2+1.15*rng()));
 check(unique.support===4096&&unique.maxMultiplicity===1&&unique.tv<2e-13,"distinct delays");
 let random=[],scrambled=[],coins=[];
 for(let k=0;k<128;k++){
  random.push(walk(Array.from({length:N},()=>1+Math.floor(32*rng())),H(N)));
  let d=Array.from({length:N},(_,i)=>i+1);for(let i=N-1;i>0;i--){let j=Math.floor((i+1)*rng());[d[i],d[j]]=[d[j],d[i]];}scrambled.push(walk(d,H(N)));
  coins.push(walk(hom(N),Array.from({length:N},()=>.2+1.15*rng())));
 }
 const summary=a=>Object.fromEntries(["support","maxMultiplicity","tv","coherentIPR","monitoredIPR","dark","maxerr"].map(k=>{let v=a.map(r=>r[k]).sort((a,b)=>a-b);return [k,[v[0],(v[63]+v[64])/2,v[127]]]}));
 function counts(a,b){
  let w=Array(91).fill(0n);w[0]=1n;for(let t=1;t<=90;t++)w[t]=(t>=a?w[t-a]:0n)+(t>=b?w[t-b]:0n);
  let lo=0,hi=1;for(let i=0;i<70;i++){let z=(lo+hi)/2;if(z**a+z**b>1)hi=z;else lo=z}
  let g=t=>t>=a?w[t-a]:0n;return {a,b,growth:1/((hi+lo)/2),observed:Number(g(90))/Number(g(89)),counts:[g(10),g(20),g(30)].map(String)}
 }
 let enumerated=0;
 for(let n=1;n<=12;n++){let hist=Array(n+1).fill(0);for(let w=0;w<2**(n-1);w++){let s=w.toString(2).padStart(n-1,"0")+"0";if(n===1)s="0";let pieces=s.split("0");let list=pieces.slice(0,-1).map(x=>x.length+1);check(sum(list)===n,"factorization");let delay=sum(list.map(x=>2*x-1));check(delay===n+s.split("1").length-1,"delay");hist[list.length]++;enumerated++;}for(let j=1;j<=n;j++)check(hist[j]===choose(n-1,j-1),"ordered excursions")}
 return {baseline,powers,unique,random:summary(random),scrambled:summary(scrambled),coins:summary(coins),growth:[[1,2],[1,3],[2,3],[1,4]].map(([a,b])=>counts(a,b)),enumerated};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Full executed result (random control summaries min/median/max):
~~~json
{
  "baseline": [
    {
      "n": 8,
      "support": 16,
      "maxMultiplicity": 35,
      "tv": 0.5468749999999999,
      "coherentIPR": 5.826458036984355,
      "monitoredIPR": 9.547785547785551,
      "dark": 0,
      "maxerr": 2.220446049250313e-16,
      "entropy": 2.3890286259216165,
      "port0": 0.49999999999999994
    },
    {
      "n": 16,
      "support": 32,
      "maxMultiplicity": 6435,
      "tv": 0.6456909179687498,
      "coherentIPR": 7.584897558918027,
      "monitoredIPR": 13.84423660202923,
      "dark": 0,
      "maxerr": 5.551115123125783e-16,
      "entropy": 2.772527147805586,
      "port0": 0.49999999999999994
    },
    {
      "n": 32,
      "support": 64,
      "maxMultiplicity": 300540195,
      "tv": 0.7332602823153135,
      "coherentIPR": 13.737041961059504,
      "monitoredIPR": 19.816953506045394,
      "dark": 0,
      "maxerr": 6.661338147750939e-16,
      "entropy": 3.1358391537582944,
      "port0": 0.4999999999999999
    }
  ],
  "powers": [
    {
      "p": 0.5,
      "support": 234,
      "maxMultiplicity": 76886262,
      "tv": 0.6462772819213568,
      "coherentIPR": 66.65463822541395,
      "monitoredIPR": 78.57131828722555,
      "dark": 2,
      "maxerr": 4.440892098500626e-16,
      "entropy": 4.511873993781995,
      "port0": 0.5
    },
    {
      "p": 1,
      "support": 994,
      "maxMultiplicity": 16547220,
      "tv": 0.5684619722887873,
      "coherentIPR": 50.07107171882921,
      "monitoredIPR": 364.40069228301076,
      "dark": 6,
      "maxerr": 3.3306690738754696e-16,
      "entropy": 6.0441789424054475,
      "port0": 0.5
    },
    {
      "p": 2,
      "support": 20710,
      "maxMultiplicity": 707194,
      "tv": 0.4878045883961022,
      "coherentIPR": 3139.528645079872,
      "monitoredIPR": 8914.5167799612,
      "dark": 284,
      "maxerr": 0,
      "entropy": 9.237359897272226,
      "port0": 0.5
    }
  ],
  "unique": {
    "support": 4096,
    "maxMultiplicity": 1,
    "tv": 1.6789484739824796e-16,
    "coherentIPR": 450.4685880358206,
    "monitoredIPR": 450.4685880358204,
    "dark": 0,
    "maxerr": 8.881784197001252e-16,
    "entropy": 6.853734794837774,
    "port0": 0.49999998091789444
  },
  "random": {
    "support": [
      740,
      1025,
      1272
    ],
    "maxMultiplicity": [
      13661972,
      15985054,
      20779789
    ],
    "tv": [
      0.4402858261018991,
      0.4856408126652241,
      0.5240003876388072
    ],
    "coherentIPR": [
      99.32763100379134,
      131.62193498647304,
      179.04739087257053
    ],
    "monitoredIPR": [
      289.1306548473961,
      377.3385295188698,
      442.0338891149923
    ],
    "dark": [
      0,
      0,
      17
    ],
    "maxerr": [
      2.220446049250313e-16,
      2.220446049250313e-16,
      4.440892098500626e-16
    ]
  },
  "scrambled": {
    "support": [
      994,
      1028,
      1052
    ],
    "maxMultiplicity": [
      15796439,
      15946052,
      16547220
    ],
    "tv": [
      0.44857852440327406,
      0.4857695624232292,
      0.530059571377933
    ],
    "coherentIPR": [
      88.46684363494997,
      129.82498230701077,
      167.9237606451436
    ],
    "monitoredIPR": [
      364.40069228301064,
      378.12192211369404,
      381.79173454780465
    ],
    "dark": [
      0,
      1,
      15
    ],
    "maxerr": [
      2.220446049250313e-16,
      2.220446049250313e-16,
      4.440892098500626e-16
    ]
  },
  "coins": {
    "support": [
      64,
      64,
      64
    ],
    "maxMultiplicity": [
      300540195,
      300540195,
      300540195
    ],
    "tv": [
      0.3879958162429857,
      0.5487382094500663,
      0.7168009788028528
    ],
    "coherentIPR": [
      5.198390718885362,
      13.476742358753258,
      22.123412676549933
    ],
    "monitoredIPR": [
      14.012194636254403,
      19.770165321006466,
      29.73046645108785
    ],
    "dark": [
      0,
      0,
      0
    ],
    "maxerr": [
      3.3306690738754696e-16,
      6.661338147750939e-16,
      1.5543122344752192e-15
    ]
  },
  "growth": [
    {
      "a": 1,
      "b": 2,
      "growth": 1.6180339887498947,
      "observed": 1.6180339887498947,
      "counts": [
        "55",
        "6765",
        "832040"
      ]
    },
    {
      "a": 1,
      "b": 3,
      "growth": 1.465571231876768,
      "observed": 1.465571231876768,
      "counts": [
        "19",
        "872",
        "39865"
      ]
    },
    {
      "a": 2,
      "b": 3,
      "growth": 1.324717957244746,
      "observed": 1.324717957244746,
      "counts": [
        "4",
        "65",
        "1081"
      ]
    },
    {
      "a": 1,
      "b": 4,
      "growth": 1.3802775690976141,
      "observed": 1.3802775690976168,
      "counts": [
        "10",
        "250",
        "6272"
      ]
    }
  ],
  "enumerated": 4095
}
~~~

**Physical prediction and scope.** Calibrate two positive path delays and coin angles independently, send a single pulse through N=3 or a longer open interferometer, compare time-bin/port probabilities with and without orthogonal path tagging at fixed incident action. At N=3, two-history arrival t=4 tau, port 0 has probability .5 untagged and .25 tagged for a=1,b=2, while total probability remains one in ideal lossless model. At N=32, repeated-delay joint histogram has exact binomial tagged distribution and strong coherent redistribution; changing incremental delays to a noncolliding subset-sum geometry eliminates this redistribution irrespective of coin angles. These predictions concern path indistinguishability, not arithmetic resonances. A separately measured Fibonacci count of paths would be explainable by two-delay combinatorics alone. These are established model consequences and scoped exclusions of a naive identification, no laboratory test or broad RH falsification. Do not send routine user notification.

**RESUME HERE / manager handoff:** open serial branching path histories have ordered composition, not a dynamical commutative unique-factor law; time-label projection loses information and golden growth depends on delay ratio. Retire naive identification of elementary returns with primes. Next distinct test if manager agrees: genuinely spatial exchange-symmetric branching of identical excitations, where commuting occupation numbers arise physically (not from deleting order of distinguishable trajectories); test whether symmetry can select primitive species or only reflect independently specified one-particle modes. Do not duplicate manager's equilibrium state-counting experiment: focus on scattering/exchange interference and observable occupation factorization, no arbitrary prescribed arithmetic spectrum. Preserve schedules and old files.


## AS16 — 2026-12-02 UTC: exchange symmetry, pair spectroscopy and the failure of independent factorization

P1 OPEN. Read root AGENTS, state/log/protocol/continuity headers, manager BOARD P-M11 (blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4), previous arithmetic lane AS15 (blob 39dcf8086c65e8a335ab55e7207f4708be6e0600). AS15 is a repository-reported result, not rerun. Separate research lane only; no old project gates, CI, or workflow edits. Full historical conversations not recovered. Status: exact model consequences with executed local numerical checks; physical identification pending. Known experimental background: Winkler et al., repulsively bound pairs in an optical lattice, https://arxiv.org/abs/cond-mat/0605196 ; Deuchert et al., https://arxiv.org/abs/1202.4111 . No claim to rediscover these known pair states as novel physics.

**Physical hypothesis.** Identical particles genuinely eliminate distinguishable ordering in occupation space, unlike AS15's distinguishable paths. Could exchange and local scattering jointly protect an independent elementary-excitation factorization of *measured* energies, rather than just state labels? Use two identical bosons on a local 10-site ring, fixed particle number, static Hamiltonian, nearest-neighbor real tunneling, on-site interaction. Contrast with distinguishable particles under the same Hamiltonian, homogeneous, geometric power taper, golden and non-golden modulation, seeded randomized controls. No prime/zeta values in the Hamiltonian, no equilibrium rank counting, no spectral fits. Units J0 is an independently calibrated energy, dimensionless time t=J0*t_phys/hbar, physical transition frequencies are J0*DeltaE/hbar. Tight-binding approximation: single-band, closed system, no losses/driving during evolution; not a relativistic field theory.

Let h_ij=-J_i on neighboring sites of the ring, symmetric, h_ii=v_i, 0.5<=J_i<=1, |v_i|<=0.5. On ordered coordinates H_full=h tensor I+I tensor h+U P, where P=sum_i |ii><ii|. S swaps particle labels, [H_full,S]=0, and P annihilates antisymmetric states. The identical-boson model is H_full restricted to S=+1, equivalent to the two-particle Bose-Hubbard model with onsite U/2 sum_i n_i(n_i-1). It is Hermitian; norm, energy, and total particle number are conserved. In the normal-mode basis of h, free bosons have additive energies eps_i+eps_j (i<=j), one unordered occupation per pair. This exact commutativity is independent of what the eps_i are, and is shared by all geometry controls. It does NOT force the eps_i to be prime logs. A nonzero local interaction instead generally couples occupations of free modes; the conserved particle count does not protect independent mode energies. Exact trace shift tr(H_bos(U))-tr(H_bos(0))=UL (P has rank L on the symmetric sector), so the full bare additive spectrum cannot persist at fixed calibrated energy zero for any nonzero U. A global shift alone is not a spectroscopic test, hence use the separate band below.

**Exchange vs genuine pair scattering: exact all-time test.** For distinct sites i,j, |ij>=(|ij>_+ + |ij>_-)/sqrt(2). The coincidence detector P sees no antisymmetric amplitude at any time, so D_dist(t)=D_bos(t)/2 exactly for a distinguishable initial ordered pair versus the normalized symmetric initial pair. For same-site initial pair |ii>, D_dist(t)=D_bos(t) exactly. For spinless identical fermions D_ferm(t)=0. These identities hold for any swap-invariant two-particle Hamiltonian (for the same detector and corresponding initial states), irrespective of U, h, golden geometry, random controls or arithmetic. Exchange doubles the distinct-site total coincidence probability relative to the specified distinguishable control, but the new pair resonances are equally accessible with distinguishable particles prepared on the same site. Thus this coincidence signature cannot by itself certify arithmetic species or prime factorization.

**Interaction band: exact model exclusion of bare independent-mode factorization.** h has norm <=2.5 by maximum absolute row sum. Therefore all free two-particle energies lie within [-5,5]. On the L-dimensional doublon subspace, compression of H_bos is diagonal with entries U+2v_i (the one-body hopping changes one coordinate, thus exits this subspace). At U=8 the minimum Rayleigh quotient on that subspace is >=7. Min-max gives at least L eigenvalues >=7. Rank-L positive perturbation gives at most L eigenvalues above the maximum free eigenvalue: on ker P the quadratic form is that of H_bos(0), at most the free maximum. Consequently exactly L upper-band modes are outside the entire free additive spectrum, separated from it by >=2 J0. This is not merely a trace offset or arbitrary rank relabeling. For uniform infinite chain, Fourier transform center-of-mass coordinate, relative separation r obeys E f_r=-2 cos(K/2)(f_(r+1)+f_(r-1))+U delta_(r,0) f_0. For U>0 and cos(K/2) nonzero a decaying ansatz f_r=lambda^|r| gives U=2 cos(K/2)(lambda-lambda^(-1)), E=sqrt(U^2+16 cos^2(K/2)), with |lambda|<1 and the sign chosen by that equation. At zero hopping in this relative channel E=U directly. The finite-ring numerical test below uses no infinite-chain approximation. The resulting pair modes are ordinary interaction-dependent composite excitations. They are not universal logarithmic primitive frequencies and do not require exchange-specific symmetry as a physical origin. No assertion that all possible interactions destroy factorization of dressed quasiparticles.

**Executed certificate:** local Python/NumPy/SciPy CPU, exit 0, 38 independent spatial profiles x 3 interaction strengths = 114 model configurations. Each solved 55-dimensional symmetric and independently 100-dimensional ordered-coordinate Hamiltonians by Hermitian diagonalization. Two independent initial states evolved over 401 time samples 0<=t<=20, no integration step error, floating eigensolver/phase error only. Random controls use fixed seed 20261202. Golden and non-golden profiles have identical amplitude; no inference from random-phase assumptions. For each U=8 profile exactly 10 upper modes lay outside free energy maximum, with band-gap lower bound satisfied; for U=0 no upper modes and sorted energies matched additive free spectrum. For each sample the exchange coincidence identities above hold. The max discrepancies across all runs were: free additive energy 1.37667655e-14, probability normalization 6.68354261e-14, dimensionless energy conservation 1.16573418e-14, independently evolved coincidence identities 5.59552404e-14, trace identity 5.68434189e-14. These are direct execution receipts, not laboratory validation.

Representative U=8 measurements (gap from upper band's lowest energy to free maximum; spectral overlap of normalized same-site pair with all upper-band modes; mean coincidence from same-site pair over 401 times; peak coincidence from adjacent symmetric pair over 401 times):
| Profile | gap/J0 | upper spectral weight | mean same-site coincidence | peak adjacent coincidence |
|---|---:|---:|---:|---:|
| uniform | 4.000000 | .945006 | .895724 | .162903 |
| golden | 3.389192 | .955983 | .900429 | .164065 |
| non-golden | 3.363541 | .954173 | .894656 | .164694 |
| taper p=.5 | 4.445278 | .959746 | .922507 | .082801 |
| taper p=1 | 4.640364 | .963533 | .929365 | .060356 |
| taper p=2 | 4.856071 | .965026 | .932118 | .051843 |
| random median | 4.159662 | .968864 | .932478 | .101793 |

Random U=8 min/max gap 3.568868/4.721310; upper weight .942139/.980435; mean same-site coincidence .903521/.962641; adjacent peak .055375/.178029. Random U=0 median same-site mean .210192; U=1 .288293; U=8 .932478. U=1 has 1 to 3 modes outside the free band in random controls, not the strong-band min-max statement. The uniform same-site mean at U=0,.1e1,8 is .269384,.343463,.895724; corresponding adjacent peak .475928,.467978,.162903. Sorted energy RMS shift for uniform U=8 is 2.398641 J0; random median 2.561059. Finite sample mean/peak are not infinite-time limits. No golden advantage over generic controls. No arithmetic-target matching was performed, since the mechanism already fails to protect even the hypothesized bare independent-species energy addition; no claims about accidental finite matches to prime logs or about zero distributions.

Reproduce the actual executed code with OPENBLAS_NUM_THREADS=1 python as16.py (requires numpy/scipy):
~~~python
import numpy as np
from scipy.linalg import eigh
L=10
rng=np.random.default_rng(20261202)
I=np.eye(L); F=np.eye(L*L).reshape(L,L,L*L); pairs=[(i,j) for i in range(L) for j in range(i,L)]
B=np.stack([F[i,j] if i==j else (F[i,j]+F[j,i])/np.sqrt(2) for i,j in pairs],axis=1)
D=np.array([k for k,(i,j) in enumerate(pairs) if i==j]); Q=np.zeros(len(pairs)); Q[D]=1
s=np.zeros(len(pairs));s[pairs.index((0,1))]=1
s0=np.zeros(len(pairs));s0[pairs.index((0,0))]=1
x=F[0,1]; x0=F[0,0]; dt=np.linspace(0,20,401)
phi=(1+np.sqrt(5))/2
configs=[('uniform',np.ones(L),np.zeros(L)),('golden',np.ones(L),.5*np.cos(2*np.pi*np.arange(L)/phi)),('non-golden',np.ones(L),.5*np.cos(2*np.pi*np.arange(L)/np.sqrt(2)))]
for p in [.5,1,2]: configs.append(('power'+str(p),.5+.5*((np.arange(L)+1)/L)**p,np.zeros(L)))
for i in range(32):configs.append(('random'+str(i),rng.uniform(.5,1,L),rng.uniform(-.5,.5,L)))
rows=[];errors=np.zeros(5)
def evolve(e,V,a):return V@((V.T@a)[:,None]*np.exp(-1j*e[:,None]*dt))
for name,J,v in configs:
 h=np.diag(v)
 for i,j in enumerate(J):h[i,(i+1)%L]=h[(i+1)%L,i]=-j
 H0=np.kron(h,I)+np.kron(I,h); S=B.T@H0@B
 ep=eigh(h,eigvals_only=True); add=np.sort([ep[i]+ep[j] for i,j in pairs]);free=eigh(S,eigvals_only=True)
 errors[0]=max(errors[0],np.max(abs(add-free)))
 for U in [0,1,8]:
  H=S+U*np.diag(Q); e,V=eigh(H); a=evolve(e,V,s); a0=evolve(e,V,s0)
  obs=np.sum(abs(a[D])**2,axis=0); obs0=np.sum(abs(a0[D])**2,axis=0)
  errors[1]=max(errors[1],np.max(abs(np.sum(abs(a)**2,axis=0)-1)),np.max(abs(np.sum(abs(a0)**2,axis=0)-1)))
  energy=np.einsum('it,ij,jt->t',a.conj(),H,a).real
  errors[2]=max(errors[2],np.max(abs(energy-energy[0])))
  # independently solve distinguishable dynamics, including nonsymmetric initial state
  Hfull=H0+U*np.diag(np.sum(F[np.arange(L),np.arange(L)],axis=0)); ef,Vf=eigh(Hfull)
  af=evolve(ef,Vf,x); af0=evolve(ef,Vf,x0); diagonal=np.arange(L)*(L+1)
  errors[3]=max(errors[3],np.max(abs(obs-2*np.sum(abs(af[diagonal])**2,axis=0))),np.max(abs(obs0-np.sum(abs(af0[diagonal])**2,axis=0))))
  # trace shift is exact, test additive two-particle spectrum vs actual spectrum
  errors[4]=max(errors[4],abs(sum(e)-sum(free)-U*L))
  high=e>free[-1]+1e-9
  if U==8:
   assert sum(high)==L and e[-L]>=7-1e-10 and free[-1]<=5+1e-10
  if U==0:assert not np.any(high)
  rows.append((name,U,int(sum(high)),float(e[-L]-free[-1]),float(np.sum(abs(V[:,high].T@s0)**2)),float(np.mean(obs0)),float(np.max(obs)),float(np.sqrt(np.mean((e-free)**2)))))
assert np.max(errors)<1e-10
print('columns: name,U,high_count,gap_E_L_from_free_top,local_pair_high_weight,time_mean_initial_pair_coincidence,adjacent_peak_coincidence,sorted_energy_RMS_shift')
for row in rows:
 if not row[0].startswith('random'):print(row)
for U in [0,1,8]:
 a=np.array([r[2:] for r in rows if r[0].startswith('random') and r[1]==U]);print('random',U,'min/median/max',np.array([a.min(0),np.median(a,axis=0),a.max(0)]).tolist())
print('errors',errors.tolist(),'models',len(rows))
~~~

**Falsifiable physical prediction:** independently calibrate J_i,v_i,U and prepare two particles either on adjacent sites or the same site in a closed single-band ring. Compare number-resolved coincidence histories with a distinguishable pair with matched single-particle and interspecies parameters. After accounting for detector efficiency, the adjacent boson coincidence curve must be twice the distinguishable curve, and same-site curves coincide, under the stated assumptions. A calibrated two-particle spectral injection from vacuum, or pair spectroscopy relative to a calibrated reference, can reveal the upper interacting band; vacuum-to-pair energy is not the same as arbitrary internal Bohr frequency. At U=8J0 the upper band has exactly L levels (counting multiplicity, not necessarily L resolved spectral lines) above the free band. Breaking particle-exchange symmetry, loss, multiband mixing or unequal interactions invalidates the simple comparison and must be tested separately. This is known local many-body physics, not a newly identified law of nature. It decisively excludes exchange symmetry *alone* as a mechanism for protecting arithmetic-specific bare energy factorization in this model, not the overarching RH-as-physics hypothesis. No routine notification.

**RESUME HERE / manager handoff:** AS16 establishes two distinct points: genuine unordered boson occupations do occur; exchange coincidence enhancement is exact but generic, and interactions introduce composite modes which need not obey bare independent addition. Retire exchange-only primitive selection and do not repeat equilibrium rank counting. Next distinct candidate: physically integrable elastic scattering with independently derived dressed quasiparticle dispersion and factorized many-body scattering; test whether factorized collisions actually constrain the set of elementary rapidities or simply preserve freely specified rapidities. Compare with nonintegrable local perturbation at same particle number/energy. No prescribed prime logs or zeta modes. P1 remains open, no schedule changes.


## AS17 — 2026-12-02 UTC: independently generated logarithmic scattering shifts versus spectral selection

P1 OPEN. Continuity preflight: root AGENTS, Cathedral state/log/protocol headers and continuity protocol, manager BOARD P-M12 (blob 7b17a2e90ceea8d3722d742a3ea8949e73d852e7), AS16 (blob 5f39c29f747e485385907fcbf93ceff701c8a3e0). Prior AS16 exchange and bare-mode exclusion is recorded, not rerun. Separate independent RH physics lane, no Cathedral gate, registry or workflow changes. Full historical conversations not retrieved. Known background: Moser open Toda scattering, see https://vu-ff.github.io/integrability/en/lectures/12/ and https://integrable.org/classical-mechanics/the-toda-lattice-and-integrable-particle-systems/ ; no claim to discover known integrable scattering. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model consequences, P1 OPEN. Numerical certificate executed in local Python/SciPy container, not CI.

**Physical hypothesis:** Can elastic, factorized many-body scattering generate a fixed logarithmic elementary spectrum instead of simply conserving a continuously variable input spectrum? Independently specified short-range conservative open chain, eight equal masses, exponential pair repulsion. No prime or zeta quantities in the Hamiltonian or initial conditions. Compare incoming speed profiles of equal kinetic energy and momentum (uniform, three generic power profiles, golden/non-golden phase modulations, 24 seeded random controls) and local integrability-breaking repulsion. The golden modulation is a control hypothesis, not an inferred constant. Physical units: choose mass m, length ell, potential energy E0; dimensionless q=x/ell, p=v/sqrt(E0/m), t=t_phys sqrt(E0/m)/ell. This is nonrelativistic classical mechanics, not a quantum spectrum or a relativistic causal cone. For an experimental analog, calibrate forces and units independently.

H_g = sum p_i^2/2 + sum [exp(q_i-q_(i+1)) + g exp(2(q_i-q_(i+1)))], g=0,.1,.5. With a_i=exp((q_i-q_(i+1))/2), qdot=p, pdot_i=a_(i-1)^2-a_i^2+2g(a_(i-1)^4-a_i^4), with missing endpoint bonds zero. Total momentum and H_g exactly conserved. At g=0 the symmetric tridiagonal L=diag(p)+offdiag(a) obeys Ldot=[B,L] for the skew matrix B_(i,i+1)=-a_i/2, B_(i+1,i)=a_i/2. Diagonal entries give the force, first off-diagonal gives adot_i=a_i(p_i-p_(i+1))/2, further off-diagonals cancel. Consequently all eigenvalues of L, not just H_0=tr(L^2)/2 and P=tr(L), are conserved. For g>0 the same L is a diagnostic, not a claimed invariant. No universal nonintegrability theorem for every g is asserted; observed nondiffractive scattering is lost.

**Logarithmic effect and physical meaning.** In a two-particle g=0 encounter, relative velocity magnitude d>0 and relative position r=q_2-q_1 obey rdot^2/4+exp(-r)=d^2/4. Solution r=2 log[(2/d) cosh(d(t-t0)/2)]. Incoming and outgoing trajectories of a given velocity label have dimensionless intercept shifts ±2 log d, fast label negative, slow positive. For the integrable N-body case, the known factorized scattering law gives the displacement of sorted velocity label lambda_k as D_k=-2 sum_(j != k) sign(lambda_k-lambda_j) log|lambda_k-lambda_j|. No phase or logarithmic frequency has been imposed. The physical displacement is ell D_k; argument of log is physical relative speed divided by sqrt(E0/m). This is a real logarithmic collision displacement, not time quantization, prime factorization or a zeta phase. It depends on independently varied velocity gaps. The experiment compares actual intercepts of outgoing trajectories with this law rather than fitting them.

**Exact scoped obstruction to autonomous selection.** For any strictly ordered real N-tuple lambda and positive normalized weights w, orthonormalize 1,x,...,x^(N-1) in the discrete measure sum w_j delta_(lambda_j). Multiplication by x in that basis is a symmetric Jacobi matrix with strictly positive subdiagonal: tridiagonality follows by orthogonality to lower degrees and the ratio of positive leading coefficients gives positive offdiagonal. Its spectrum is precisely the support, since it is the multiplication operator on all functions of the N points. Set p_i=L_ii, q_1 arbitrary and q_(i+1)=q_i-2log L_(i,i+1). Thus every such spectrum is realizable by the *same* open Toda dynamics, with no change to its force law. In particular for N>=3, any ordered simple tuple with fixed sum and sum of squares is admissible at fixed total momentum and energy, a continuum for generic values. The actual asymptotic outgoing velocities are these eigenvalues by the open Toda scattering theorem (also follows from isospectrality once a_i tend to zero). Hence neither energy/momentum conservation nor factorized elastic scattering can independently select a universal discrete velocity spectrum in this model. This argument does not exclude quantized boundary conditions, new independent selection mechanisms, other Hamiltonians or the RH-as-physics hypothesis. A logarithmic collision shift does not establish a physical critical energy threshold. No rank fitting or target-conditioned prime initialization was used.

**Executed physical-model numerical experiment.** 30 independent speed profiles (6 deterministic and 24 seeded random) times 3 couplings, plus 12 tolerance-refinement runs = 102 integrations. Eight masses launched from well-separated positions q=-600p+offset, p standardized to zero sum and unit rms, random offsets independently uniform [-2,2] with fixed seed 20261202, reused at all g for each profile. Finite starting interaction exponentially small, so energy is approximately 4 in all cases (not asserted exactly equal). Evolve from t=-600 to 1200, DOP853, rtol 2e-10 (refined 2e-12), atol .05 rtol, max_step=4, 1801 equally spaced output samples. An initial exploratory shorter interval of [-100,200] was inadequate for the smallest power2 velocity gaps, yielding finite-input shift errors; extended time fixed this. No numerical claim of zero finite-time interaction. At g=0 all coarse and fine runs obeyed max sampled L drift <1e-7, final velocity-multiset change <1e-6 and phase-shift prediction error <1e-3, with actual errors much smaller. All 102 runs passed fail-on-error energy (<1e-7 relative), momentum (<1e-9), and the selected refinement comparisons (<1e-6). Outgoing bond energies are negligible in the reported examples. No arbitrary rescaling of outgoing data.

| profile | g | sampled L drift | final max velocity-multiset change | max intercept error vs Toda law | relative energy drift |
|---|---:|---:|---:|---:|---:|
| uniform | 0 | 3.058e-10 | 5.517e-11 | 1.183e-9 | 5.394e-11 |
| uniform | .1 | .0530752 | .0228786 | .805685 | 7.522e-11 |
| uniform | .5 | .1795993 | .0648031 | 2.802146 | 2.574e-11 |
| power2 | 0 | 4.010e-10 | 5.383e-11 | 1.069e-9 | 5.906e-11 |
| power2 | .5 | .2741354 | .0524709 | 3.595044 | 2.932e-10 |
| golden | 0 | 1.614e-10 | 4.292e-11 | 3.940e-10 | 1.022e-10 |
| golden | .5 | .1764573 | .0412774 | 3.184198 | 2.607e-11 |
| non-golden | .5 | .2272936 | .0766743 | 3.031078 | 6.342e-11 |
| random median | 0 | 3.446e-10 | 5.717e-11 | 8.674e-10 | 4.833e-11 |
| random median | .1 | .0591427 | .0299206 | .881734 | 6.247e-11 |
| random median | .5 | .1873017 | .0748445 | 3.011999 | 5.676e-11 |

Random min/max outgoing changes for g=0: 2.282e-11/1.075e-10; g=.1: .0147559/.0431886; g=.5: .0471286/.1042196. Random g=.5 minimum/maximum phase errors 2.73519/3.43334. Uniform refined g=.5 outgoing change .0648031304187, relative energy drift 3.273e-13; power2 refined g=.5 outgoing change .0524708737891, relative drift 2.122e-12; random0 refined g=.5 change .1042196102446, relative drift 1.547e-12. Uniform g=0 L spectrum [-1.52752523,-1.09108945,-.65465367,-.21821789,.21821789,.65465367,1.09108945,1.52752523]; power2 g=0 [-1.04910864,-.98915957,-.80931238,-.50956705,-.08992360,.44961799,1.10905770,1.88839555]. Both have the same dimensionless P=0 and H≈4 yet differing spectra. Golden and non-golden controls obey the same exact scattering law; no evidence of a universal golden selection. This is a comparison of prescribed incoming profiles, not a statistical claim about primes, and no direct prime-match score was attempted because the exact realizability result already establishes the selection failure.

Reproduce actual executed code (OPENBLAS_NUM_THREADS=1 python as17.py; numpy/scipy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
N=8; T=600.; x=np.arange(N)/(N-1)
# Independent incoming speed profiles, all zero total momentum, unit rms.
raw=[('uniform',x),('power.5',x**.5),('power2',x**2),('power1.5',x**1.5),('golden',x+.05*np.sin(2*np.pi*np.arange(N)/((1+np.sqrt(5))/2))),('nongolden',x+.05*np.sin(2*np.pi*np.arange(N)/np.sqrt(2)))]
for i in range(24):raw.append(('random'+str(i),np.r_[0,np.cumsum(rng.uniform(.7,1.3,N-1))]))
rows=[]
def energy(q,p,g):
 a=np.exp(-np.diff(q)); return .5*np.sum(p*p)+np.sum(a+g*a*a)
def spectrum(q,p):return eigh_tridiagonal(p,np.exp(-np.diff(q)/2),eigvals_only=True)
def run(name,v,offset,g,tol):
 p=(v-v.mean())/v.std(); p=p[::-1]; q=-T*p+offset
 y=np.r_[q,p]; E=energy(q,p,g); l=spectrum(q,p)
 def fun(t,y):
  a=np.exp(-np.diff(y[:N])); f=a+2*g*a*a
  return np.r_[y[N:],np.r_[0,f]-np.r_[f,0]]
 sol=solve_ivp(fun,(-T,2*T),y,method='DOP853',rtol=tol,atol=tol*.05,max_step=4.,t_eval=np.linspace(-T,2*T,1801))
 assert sol.success
 qq,pp=sol.y[:N].T,sol.y[N:].T
 # comparison of conserved spectrum, final velocity multiset, total displacement
 ls=np.array([spectrum(a,b) for a,b in zip(qq,pp)])
 drift=np.max(abs(ls-l)); em=max(abs(energy(a,b,g)-E) for a,b in zip(qq,pp))/E
 pm=np.max(abs(pp.sum(1)-p.sum()))
 outgoing=np.sort(pp[-1]); dv=np.max(abs(outgoing-np.sort(p)))
 dp=l[:,None]-l[None,:]; np.fill_diagonal(dp,1.)
 phase=-2*np.sum(np.sign(dp)*np.log(abs(dp)),axis=1)
 # incoming intercepts reversed, outgoing sorted if fully separated.
 phaseerr=np.max(abs(qq[-1]-2*T*pp[-1]-offset[::-1]-phase))
 tail=np.max(np.exp(-np.diff(qq[-1])))
 assert em<1e-7 and pm<1e-9
 return [drift,dv,phaseerr,tail,em,pm],l
for name,v in raw:
 offset=rng.uniform(-2,2,N)
 for g in [0,.1,.5]:
  a,l=run(name,v,offset,g,2e-10);rows.append((name,g,a))
  if g==0:assert a[0]<1e-7 and a[1]<1e-6 and a[2]<1e-3
  if name in ['uniform','power2','golden','random0']:
   b,_=run(name,v,offset,g,2e-12);rows.append((name+' refined',g,b));assert max(abs(np.array(a[:2])-b[:2]))<1e-6
  if name=='uniform' and g==0: print('uniform L',l)
  if name=='power2' and g==0: print('power2 L',l)
print('columns L_drift, outgoing_max_change, phase_error, residual_max_bond, rel_energy_drift, momentum_error')
for n,g,a in rows:
 if not n.startswith('random') or n.startswith('random0'): print(n,g, np.array(a).tolist())
for g in [0,.1,.5]:
 a=np.array([a for n,h,a in rows if h==g and n.startswith('random') and 'refined' not in n]);print('random min median max',g,np.array([a.min(0),np.median(a,0),a.max(0)]).tolist())
print('models',len(rows))
~~~

**Falsifiable physical prediction:** a classical experimental emulator of eight equal masses interacting by the independently calibrated exponential force should preserve the asymptotic velocity multiset while its trajectory intercepts change logarithmically with relative speed. At g=.5 the numerical uniform-profile example predicts observable velocity rearrangement at the few-percent calibrated velocity scale despite conserved total momentum and energy, and a 2.80 ell maximum discrepancy from the integrable displacement formula for the stated preparation. Controls with the same measured input speeds but different force law distinguish selection from conservation. Real systems have finite interaction range, damping and finite time resolution, not modeled. The logarithm is an established mechanical scattering effect; no new fundamental law or broad RH falsification.

**RESUME HERE / manager handoff:** AS17 closes the narrow open-chain factorized scattering hypothesis as an autonomous spectrum selector: continuum of exact admissible spectra at fixed H,P, with genuine but generic logarithmic shifts. No need to rerun the same open scattering model. Investigate instead whether independent confinement and quantum boundary conditions can create a robust discrete logarithmic resonance ladder in a local many-body system; contrast physical transition frequencies and calibrated length dependence with ordinary power-law potentials, not rank-unfolded energies or manager's spin-edge probe. Distinguish from equilibrium counting, topological species and rotor-wave lanes. P1 OPEN, no schedule change, no routine notification.


## AS18 — 2026-12-02 UTC: confined quantum scattering, scale symmetry and observable breathing spectra

P1 OPEN. Read root AGENTS, Cathedral state/log/protocol and continuity headers; latest manager BOARD P-M13 blob 8d91a45ee059771b97ceab1ae0c8c9796df54a91; previous AS17 blob bc866d03cc4bdf728042d35e184a53bb44ff6952. AS17 open Toda result is recorded, not rerun. Manager explicitly assigns independent confinement and calibrated quantum transitions in this lane. Separate RH physics research, no Cathedral gates or protected workflows modified. Full historic conversations not recovered. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model identities, P1 OPEN. Numerical execution local Python/SciPy, not CI or laboratory.

**Physical hypothesis.** Quantization of a genuinely interacting, scale-invariant relative coordinate in confinement might select a universal discrete logarithmic spectrum, unlike freely specified classical Toda rapidities. Use two equal-mass particles with inverse-square repulsion and harmonic confinement (the known two-body Calogero oscillator), independently vary strength and confinement shape. Separate relative from center-of-mass coordinate; restrict to ordered particles on the half-line with regular/Friedrichs boundary. No arithmetic in Hamiltonian. If the fundamental physical hypothesis is correct in this particular mechanism, the observable ground-state excitation frequencies should show a robust nontrivial arithmetic ladder instead of a single ordinary collective mode. Contrast linear/quartic confinement, golden and non-golden spatial modulation, and 16 seeded randomized wave numbers.

Let mu be reduced mass, ell an independently calibrated length, E0=hbar^2/(2 mu ell^2), r=physical separation/ell. Dimensionless relative Hamiltonian H=-d²/dr²+g/r²+r^p[1+a cos(kr)], g>=0, p>0, |a|<1. Physical transition angular frequency E0 times dimensionless energy difference/hbar. The closed unperturbed system is self-adjoint with Friedrichs boundary and conserves norm and energy; the weak spectroscopy drive proportional to r² is a probe, not part of the autonomous law. This is a nonrelativistic two-body model, not a physical vacuum or spacetime cone.

**Exact physical result / discriminator.** For p=2,a=0, set s=(1+sqrt(1+4g))/2, so s(s-1)=g. Substitute psi_n=r^s exp(-r²/2) L_n^(s-1/2)(r²) into H psi=E psi. The remaining Laguerre equation is x y''+(s+1/2-x)y'+[(E-2s-1)/4]y=0; normalizable regular solutions require n=0,1,..., giving E_n=4n+2+sqrt(1+4g). In particular the entire ground-to-excited energy-difference ladder is equally spaced, independent of repulsive strength g, not logarithmic. Moreover r² times the ground state lies in span{psi_0,psi_1}, by L_1^alpha(x)=alpha+1-x and orthogonality. Thus a weak relative-size drive from the ground state has just one nonzero positive transition line, angular frequency 4E0/hbar. For physical harmonic V=mu omega² r_phys²/2, ell²=hbar/(mu omega), and this is 2 omega. In a full two-body harmonic trap the center of mass separates; the stated measurement is the relative size, not a generic center-of-mass probe. These are known oscillator/scale symmetry consequences, not a claimed discovery of new physics.

Independently, the double-commutator identity gives the energy-weighted spectral sum sum_(n>0)(E_n-E_0)|<n|r²|0>|²=1/2 <[r²,[H,r²]]>=4<r²> in the continuum (g>=0 and the above boundary, ground state has all needed moments). For a finite difference tridiagonal H with off-diagonal -1/h² and real ground eigenvector u, the exact finite-grid sum rule is sum_i u_i u_(i+1)(r_(i+1)²-r_i²)²/h². This tests actual line weight and completeness, not just energy ranks. At harmonic symmetry all continuum weight is in n=1. Therefore quantization plus repulsive scale-invariant interaction and harmonic confinement cannot produce an independent arithmetic line sequence in the relative-size response. A non-arithmetic quantized spectrum may still arise in other observables, or different microscopic models; no claim about all confinement or RH itself.

**Executed numerical receipt.** 21 spatial profiles x 3 repulsion strengths (g=0,2,6)=63 base eigensolves, 18 doubled-resolution checks, plus 3 enlarged-box checks. NumPy/SciPy tridiagonal symmetric diagonalization of lowest 40 levels, uniform grid; R=12, N=2400 (linear case R=24,N=4800). Refined N doubled. Initial exploratory linear R=12 was inadequate for high excited levels (up to .4722 energy difference against R=24), so enlarged that box before final full rerun. R=36 at almost same mesh spacing then changes first 9 linear energies by at most 8.23e-9. Base/refined norm and orthogonality checks and gap/weight assertions all passed; final complete local execution exit 0. All truncated spectral sums captured the exact discrete sum to relative 2e-5 tolerance; maximum relative discrepancy of discrete sum vs continuum 4<r²> was 2.933e-5. This is a static Hermitian spectral check, not numerical time evolution. No claim of measured time integration drift. The first 8 absolute harmonic levels differed from exact values by at most .000751 coarse, .000188 fine. Harmonic first transition carried >.99999999990 of the discrete sum in all 3 couplings.

Post-run comparison only: normalize the first eight gaps by the first gap (one unit, no further fit), compare RMS distance to log(first 8 primes)/log2, log(2..9)/log2, sqrt(1..8), and 1..8. This is a specific hypothesized ordering, not a test of every possible arithmetic spectral transform or RH zeros. Comparison on eigenvalues is secondary to actual transition weights.

| profile | g | first gap/E0 | first line fraction | prime-log RMS | linear RMS |
|---|---:|---:|---:|---:|---:|
| linear | 0 | 1.74983735 | .98320374 | .628971 | 1.384335 |
| linear | 2 | 1.52319358 | .98897182 | .889651 | 1.121619 |
| harmonic | 0 | 3.99996878 | .999999999901 | 2.008540 | .000088 |
| harmonic | 6 | 3.99997234 | .999999999932 | 2.008540 | .000088 |
| quartic | 2 | 8.92404332 | .98083683 | 3.672635 | 1.665878 |
| golden | 0 | 3.80310774 | .99441682 | 2.183505 | .220423 |
| golden | 2 | 3.66250048 | .98901742 | 2.368757 | .391876 |
| golden | 6 | 3.93948273 | .97131530 | 2.013654 | .120124 |
| non-golden | 6 | 4.27148793 | .98979158 | 1.697379 | .342372 |
| randomized median | 0 | 3.95107593 | .99548464 | 2.044777 | .181791 |
| randomized median | 2 | 3.98033363 | .99250653 | 2.028780 | .400143 |
| randomized median | 6 | 3.95611690 | .98237228 | 2.013178 | .203500 |

Columns in random medians taken separately, not a single realization. Random g=6 first-gap min/max 3.432425/4.704291, first line fraction .946632/.997807; prime-log RMS 1.295809/2.797374. Golden modulation has no demonstrated advantage and does not protect the breathing line. Linear confinement has closer prime-log scores than other tested reference ladders for g=0,2, but actual higher line weight is tiny and score depends on g; not evidence for arithmetic selection. No formal p-value or multiple-hypothesis correction; descriptive controls only. Changing physical trap frequency scales the harmonic breathing frequency exactly, so no independent absolute arithmetic energy threshold is found. No RH claim.

Reproduce final main executed code with OPENBLAS_NUM_THREADS=1 python as18.py (numpy/scipy):

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
phi=(1+np.sqrt(5))/2
profiles=[('linear',1,0,0),('harmonic',2,0,0),('quartic',4,0,0),('golden',2,.2,2*np.pi/phi),('nongolden',2,.2,2*np.pi/np.sqrt(2))]
for j in range(16): profiles.append((f'random{j}',2,.2,float(rng.uniform(2,6))))
def solve(g,p,a,k,N,R=12):
 if p==1 and R==12: R=24;N*=2
 h=R/(N+1);r=h*np.arange(1,N+1); V=r**p*(1+a*np.cos(k*r));d=2/h**2+g/r**2+V;off=np.full(N-1,-1/h**2)
 E,U=eigh_tridiagonal(d,off,select='i',select_range=(0,39)); f=r*r; A=U.T@(f*U[:,0]); gap=E-E[0];w=gap*A*A
 total=np.sum(U[:-1,0]*U[1:,0]*np.diff(f)**2)/h**2
 assert abs(np.linalg.norm(U[:,0])-1)<1e-12 and np.max(abs(U.T@U-np.eye(40)))<1e-10
 assert abs(np.sum(w)/total-1)<2e-5
 return E, w, total, np.dot(f,U[:,0]**2)
rows=[]
for name,p,a,k in profiles:
 for g in [0,2,6]:
  E,w,total,r2=solve(g,p,a,k,2400)
  ratio=(E[1:9]-E[0])/(E[1]-E[0]); frac=w[1]/total
  logprime=np.log([2,3,5,7,11,13,17,19])/np.log(2)
  loginteger=np.log(np.arange(2,10))/np.log(2)
  pow05=np.sqrt(np.arange(1,9)); lin=np.arange(1,9)
  errors=[np.sqrt(np.mean((ratio-x)**2)) for x in [logprime,loginteger,pow05,lin]]
  if name=='harmonic':
   exact=4*np.arange(40)+2+np.sqrt(1+4*g)
   assert np.max(abs(E[:8]-exact[:8]))<.003 and frac>.99999
  rows.append((name,g,E[1]-E[0],frac,*errors,abs(total/(4*r2)-1)))
  if name in ['linear','harmonic','quartic','golden','nongolden','random0']:
   F,v,t,s=solve(g,p,a,k,4800)
   assert abs((F[1]-F[0])-(E[1]-E[0]))<.001 and abs(v[1]/t-frac)<.0001
   if name=='harmonic':print('harmonic g',g,'max first 8 level err coarse/fine',np.max(abs(E[:8]-exact[:8])),np.max(abs(F[:8]-exact[:8])))
   print(name,g,'gap',E[1]-E[0],'f1',frac,'ratio',np.round(ratio,6),'errors',np.round(errors,6),'refined gap diff',abs((F[1]-F[0])-(E[1]-E[0])))
for g in [0,2,6]:
 a=np.array([r[2:] for r in rows if r[0].startswith('random') and r[1]==g]);print('random min/median/max g',g,np.array([a.min(0),np.median(a,0),a.max(0)]).tolist())
print('max continuum sum rule discrepancy',max(r[-1] for r in rows),'models',len(rows),'refinements',18)
# Separately executed enlarged-box check:
for g in [0,2,6]:
 a,w,t,_=solve(g,1,0,0,2400);b,v,s,_=solve(g,1,0,0,7200,36)
 print(g,'box first 9 energies diff',max(abs(a[:9]-b[:9])),'gap diff',abs(a[1]-a[0]-b[1]+b[0]),'frac diff',abs(w[1]/t-v[1]/s))
~~~

**Falsifiable physical prediction:** with a calibrated harmonic two-body trap and repulsive inverse-square interaction over the relevant separation range, excite small relative-size oscillations from the ground state; the sole ideal positive breathing line is 2 omega even while absolute ground energy changes with g. For a fixed dimensionless golden modulation amplitude .2 and g=2, the first gap instead predicts 3.66250 E0/hbar with approximately 98.90% of the energy-weighted r² response. Non-golden controls produce other shifts. Distinguish finite-range regularization, trap anharmonicity, temperature, relative versus center-of-mass drive, linewidth and finite observation time; not modeled here. The exact single line falsifies this specific ideal scale-invariant harmonic ladder proposal, but is known physics and not a substantial new fundamental discovery. No user notification.

**RESUME HERE / manager handoff:** AS18 eliminates the naive claim that simply quantizing an independently confined scale-invariant elastic interaction produces arithmetic resonances. Exact harmonic breathing response plus controlled non-harmonic perturbations. Next distinct hypothesis: scale anomaly rather than scale symmetry, e.g. a finite-core regulated attractive inverse-square relative Hamiltonian; test whether physical near-threshold bound-state energy ratios arise from the force without prescribing prime or zeta numbers, vary core and coupling, compare generic finite-depth controls, explicitly distinguish the dimensionless critical coupling from RH and check lower boundedness. Only pursue if not already tested by another lane. P1 OPEN; no schedule change.


## AS19 — 2026-12-02 UTC: regulated scale breaking and observable breathing spectral moments

P1 OPEN. Preflight: root AGENTS 8db0201d, state/log/protocol/continuity headers, latest Cathedral CI PASS at 2c08891 (unrelated to this local calculation), BOARD 724c5791033872bf825afee08a34f04711cafcd1, own AS18 9871be57b57b195952bc28229141ef361b7729bc, and peer PRIME_GEOMETRY, SPIRAL_INTERACTIONS, ZERO_EXCLUSION read. Manager P-M5 already tested exterior inverse-square negative modes and geometric near-threshold ratios, so do not duplicate. Latest manager P-M14 specifically assigns regulated trapped breathing response, not bare gap fits; certification lane handles multi-bound-state carriers. Literature check: Bauch et al. (2010) https://doi.org/10.1088/1742-6596/220/1/012013 studies regularized inverse-power breathing, McDonald et al. (2013) https://doi.org/10.1103/PhysRevLett.111.256801 studies breathing diagnostics. No novelty claim for scale breaking. Separate independent RH physics project; no Cathedral gates or workflows touched.

Hypothesis: physical finite-range breaking of the exact breathing symmetry might generate a protected multi-line resonance or threshold independently of arithmetic input. Test observable spectral moments, not bare levels. Use the AS18 half-line relative-coordinate convention H=p²+V, p=-i d/dr, Dirichlet at r=0, oscillator length ell, E0=hbar²/(2 mu ell²). Dimensionless potential V=r²+g(1+a²)/(r²+a²), a>0 is physical core radius / ell and g is interaction at r=1 in E0 units. Independently vary sign/strength and core; controls are powers p_i=1,3,4 and positive random mixtures of exponents 0.5–4.5 with weights sum 1, calibrated at r=1, no prime or zeta input. All potentials smooth bounded below for fixed a, even strong attraction; H self-adjoint and conservative, no assertion of stability of singular attractive limit a->0. This is explicit scale breaking by a physical core, not demonstration of a genuine quantum anomaly.

Exact discriminator: let F=r², D=(rp+pr)/2 and Delta_n=E_n-E_ground. Define m_j=sum_{n>0} Delta_n^j |<n|F|0>|². From [H,F]=-4iD, m1=4<r²>, m3=16 sum Delta_n |<n|D|0>|²=8<[D,[H,D]]>. The latter double commutator equals 4p²+rV'+r²V''. The virial theorem 2<p²>=<rV'> therefore gives m3=8<3rV'+r²V''>. These identities hold for the smooth fixed-core trap and Dirichlet boundary (dilation preserves it). The positive energy-weighted RMS frequency in E0/hbar units satisfies
m3/m1 = 16 - 16 g(1+a²)a² < r²/(r²+a²)^3 > / <r²>.
Hence finite-core repulsion strictly lowers the RMS breathing frequency below 4 (physical 2 omega), and attraction strictly raises it. For g>0 at least one active line lies below 4; the attractive inequality does NOT imply every line above 4. This is a measured spectral-moment discriminator independent of numerical line truncation. For power q=p_i/2, coefficient A=g w_i(1+a²)^q, the interaction contribution to 3rV'+r²V'' is 4q A r²[(q-1)r²-2a²]/(r²+a²)^(q+2); sign protection is not generic. For every fixed a the interaction is a bounded perturbation of the oscillator and its nondegenerate discrete levels vary continuously with g, including across the formal unregulated critical coupling -1/4. No universal fixed-core spectral energy threshold follows from this regularization. Exact model-specific result, not RH proof or fundamental discovery.

Executed local Python/SciPy 75 baseline models, 23 doubled-grid checks, 2 enlarged-box checks, 9 targeted large-basis checks, total 109 eigensolves. Base N=2400, R=12, 80 states. Main refinements N=4800, box R=18,N=7200; targeted strongest attraction a=.2 N=2400/4800/9600 and K=80/160/320 for powers 2,3,4. For discrete H define b=(H-E_ground) F u0, m1=(Fu0)^T b, m3=b^T(H-E_ground)b, exact algebraic finite-grid identities independent of truncated eigensum; no time evolution. Norm and orthogonality errors bounded by asserted 1e-12/1e-10. Lower energy bound min(V) checked. For main refined cases max relative discrete vs continuum m1 and m3 errors 2.414e-5 and 1.844e-4; coarse steep attractive p=4 at a=.2 is much harder: missing m3 4.59% and continuum m3 error .593%, so explicitly reran with 320 states and 9600 grid, reducing to 1.74e-8 and .0372%, respectively. Strongest inverse2 refined missing m3 3.13e-11, continuum m3 discrepancy 2.25e-5. Main enlarged-box inverse2 changes first gap by at most 5.13e-9, RMS by 3.19e-8. No claim of uniform continuum convergence of all random controls.

Selected refined inverse2 results (a,g, first gap, first line fraction of m1, RMS sqrt(m3/m1)):
.2,-2: 7.261155194, .841386157, 9.863909683 (targeted N=9600: 7.261127010, .841384258, 9.864081808)
.4,-2: 5.287451372, .960874867, 5.742667993
.8,-2: 4.744311127, .989608721, 4.833148538
.2,-.2: 4.051862602, .999817595, 4.054656816
.4,-.2: 4.058699954, .999826056, 4.060547189
.8,-.2: 4.057107316, .999904028, 4.057873781
g=0: 3.999992191, essentially 1, 3.999992191
.2,.2: 3.967148970, .999914626, 3.968482561
.4,.2: 3.952097139, .999869235, 3.953459780
.8,.2: 3.946725161, .999908489, 3.947443190
.2,2: 3.933991827, .999576358, 3.941667912
.4,2: 3.806764361, .997070973, 3.836717422
.8,2: 3.627452138, .993655456, 3.673380334.

Controls at a=.4, g=+2 (base): p=1 first gap 3.688352 and RMS 3.712215; p=3 4.054838 and 4.062796; p=4 4.265400 and 4.282282. Twelve random mixtures RMS min/median/max 3.747922/4.040726/4.161314. At g=-2 the same controls give RMS 4.567279,12.794386,44.757875; random min/median/max 4.907727/13.044413/24.277838. Strong attraction activates many lines but generic controls do too. No prime-specific statistic is asserted: no robust candidate arithmetic ladder in observed response and no posthoc assignment of weak eigenlines to arithmetic labels. Sign of regulated inverse-square moment shift is specific to stated interaction, not a universal selection mechanism. No physical lab data.

Reproduction (local OPENBLAS_NUM_THREADS=1 python as19.py, NumPy/SciPy; both main and extra execution exit 0):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
shapes={'inverse2':[(1.,2.)],'inverse1':[(1.,1.)],'inverse3':[(1.,3.)],'inverse4':[(1.,4.)]}
for j in range(12):
 w=rng.dirichlet([1,1,1]);p=rng.uniform(.5,4.5,3);shapes[f'random{j}']=list(zip(w,p))
def solve(g,a,shape,N=2400,R=12,K=80):
 h=R/(N+1);r=h*np.arange(1,N+1);f=r*r;u=f+a*a;V=f.copy();B=8*f.copy();rv=2*f.copy()
 for w,p in shape:
  q=p/2;A=g*w*(1+a*a)**q;v=A*u**(-q)
  V+=v;rv+=-2*q*v*f/u;B+=4*q*v*f*((q-1)*f-2*a*a)/u**2
 d=2/h**2+V;o=np.full(N-1,-1/h**2)
 E,U=eigh_tridiagonal(d,o,select='i',select_range=(0,K-1));z=U[:,0];z2=z*z;D=E-E[0];W=D*(U.T@(f*z))**2
 def apply(x):
  y=(d-E[0])*x;y[1:]+=o*x[:-1];y[:-1]+=o*x[1:];return y
 b=apply(f*z);m1=np.dot(f*z,b);m3=np.dot(b,apply(b));c1=4*np.dot(f,z2);c3=8*np.dot(B,z2)
 T=np.sum(np.diff(np.r_[0,z,0])**2)/h**2
 assert abs(z@z-1)<1e-12 and np.max(abs(U.T@U-np.eye(K)))<1e-10
 assert E[0]>=min(V)-1e-6 and m1>0 and m3>0
 return np.array([E[0],D[1],W[1]/m1,np.sqrt(m3/m1),np.sqrt(c3/c1),1-W.sum()/m1,1-(W*D**2).sum()/m3,abs(m1/c1-1),abs(m3/c3-1),abs(2*T-np.dot(rv,z2))]),D[1:9]/D[1]
rows=[];ref=[]
for a in [.2,.4,.8]:
 for g in [-2,-.2,0,.2,2]:
  for name,shape in shapes.items():
   if g==0 and name!='inverse2':continue
   if name.startswith('random') and not(a==.4 and g in [-2,2]):continue
   z,rat=solve(g,a,shape);rows.append((a,g,name,z,rat))
   if name=='inverse2' or (a==.4 and g in [-2,2] and name in ['inverse1','inverse3','inverse4','random0']):
    y,_=solve(g,a,shape,4800);ref.append((a,g,name,z,y))
    assert abs(y[1]-z[1])<.02 and abs(y[3]-z[3])<.02
    if name=='inverse2':print('inverse2',a,g,*np.round(y[:7],9),'errors',y[7:].tolist())
for a,g,name,z,y in ref:
 if name=='inverse2' and g!=0:
  assert (y[4]-4)*g<0
  assert y[1]<=y[3]+1e-7
for g in [-2,2]:
 print('controls',g)
 for a,gg,name,z,rat in rows:
  if a==.4 and gg==g and not name.startswith('random'):print(name,np.round(z[:7],9).tolist())
 q=np.array([z[:7] for a,gg,name,z,rat in rows if a==.4 and gg==g and name.startswith('random')]);print('random min median max',np.array([q.min(0),np.median(q,0),q.max(0)]).tolist())
print('n',len(rows),len(ref),'max base error',np.max([z[7:] for a,g,n,z,r in rows],axis=0),'max fine error',np.max([y[7:] for a,g,n,z,y in ref],axis=0),'max missing m1/m3',np.max([abs(z[5:7]) for a,g,n,z,r in rows],axis=0),'max refine',np.max([abs(y[:5]-z[:5]) for a,g,n,z,y in ref],axis=0))
for g in [-2,2]:
 z,_=solve(g,.2,shapes['inverse2'],7200,18);y,_=solve(g,.2,shapes['inverse2'],4800);print('box',g,abs(z[:5]-y[:5]))
for name in ['inverse2','inverse3','inverse4']:
 for N,K in [(2400,80),(4800,160),(9600,320)]:
  z,_=solve(-2,.2,shapes[name],N,K=K)
  print(name,N,K,z.tolist())
~~~

Falsifiable physical prediction: measure the relative-size response of independently calibrated trapped particles, energy-weight each line and compare RMS frequency with independently measured trap frequency. At fixed dimensionless a=.4, g=2 the RMS should be .959181 times 2 omega, whereas g=-2 gives 1.435680 times 2 omega. This is a moment of the full ideal weak-drive spectrum, not a single fitted peak; missing high-frequency response biases it. The exact sign reversal, power-law control contrast, and continuous dependence on g distinguish explicit scale breaking from a putative protected arithmetic threshold. Practical finite-temperature, preparation, linewidth, probe bandwidth, and physical realization limitations remain. No substantial fundamental discovery or decisive broad falsification; no notification.

RESUME HERE / manager handoff: AS19 fulfills P-M14 assignment and excludes a universal fixed-core threshold in this trapped model, not all possible physical scale anomalies. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for moment identity, P1 OPEN. Do not repeat P-M5 inverse-square log ladders, AS18 bare confinement or AS19 regulated breathing sweeps. Next distinct candidate if board permits: dynamical core scale rather than a prescribed regulator, e.g. conservative trapped relative coordinate coupled reciprocally to a massive internal breathing coordinate, determine actual avoided crossings, response sum rule and energy exchange vs frozen-core and decoupled controls; check overlap with rotor-wave and exciton-strain lanes before work. No schedule changes, no routine user update.


## AS20 — 2026-12-02 UTC: autonomous core oscillator hybridization, local breathing response and controls

P1 OPEN. Preflight: root AGENTS, state/log/protocol/continuity headers, latest Cathedral CI PASS at 1ce1822 (unrelated to this computation), board through P-M15, AS19 commit fe5e028e and its current preserved lane file. P-M15 assigns exactly dynamical core scale and avoided crossings versus frozen regulator; other lanes address rotor mediation, strain patterns and wave conversion, not this relative-coordinate spectral response. AS18 and AS19 already rule out naive scale-symmetric breathing ladder and fixed-core protected threshold. Manager prioritizes independent modular scattering; no duplication of that PDE or geodesic work. Separate RH physics project, not Cathedral gates. Background literature check: breathing spectral response is established physics, e.g. https://doi.org/10.1103/PhysRevLett.110.015302 (different impurity/bath Hamiltonian); no claim of novelty for avoided crossings.

Hypothesis: a dynamically generated internal scale might split the original breathing resonance into a protected arithmetic spectral structure without imposing frequencies from primes. A conservative autonomous test is
H = -d_r² + r² + eta(-d_q²+q²) + g[(1+a²)/(r²+a² exp(2 lambda q))]^(p/2)
on r>0 (Dirichlet) and q in R, eta>0, g=2, a=.4. r and q are dimensionless coordinates in fixed reference lengths; E0=hbar²/(2 mu ell²) and physical frequencies are gap*E0/hbar. The independent internal oscillator has gap 2 eta in these units. Its mass and stiffness can both be changed while keeping the coordinate reference length fixed. Actual core radius is ell*a*exp(lambda q), not a prescribed time function. For g>0 all contributions are nonnegative as quadratic forms; confining harmonic terms give discrete spectrum, and the Friedrichs form realization is conservative. No attractive singular limit asserted. Coupling is reciprocal, no pump, no zeta or prime input. Controls lambda=0 (factorized frozen regulator), p=1,3,4, and 12 random (p,lambda) pairs. The range of eta is chosen from the independently computed bare r gap, not an arithmetic target.

Exact moment: F=r² commutes with q kinetic and q trap. m_j=sum_{n>0} (E_n-E_0)^j |<n|F|0>|². On the regular finite-core domain use the AS19 r-dilation commutators and r virial, with expectation now over both coordinates: m1=4<r²>, m3=8<3r V_r+r² V_rr>. For p=2 the result is m3/m1=16-16g(1+a²)<r² A/(r²+A)^3>/<r²>, A=a² exp(2 lambda q). In particular the positive repulsive term reduces RMS below 4 even with a mobile core. For the full unbounded q domain these identities use the finite moment/dilation domain; the integrand correction is bounded in magnitude by a constant times the positive interaction, hence finite in the ground form state. This does not prove a universal scale law. General p uses z=p/2, B=3rV_r+r²V_rr=8r²+4z V_int r²[(z-1)r²-2A]/(r²+A)². For X=q, first moment m1(X)=eta; cross first moment is zero because F and X act on separate coordinates. These sum rules test spectral completeness and not just bare gaps.

Small lambda prediction: at eta=(E_r1-E_r0)/2 the factorized states |r1,q0> and |r0,q1> cross. First-order degenerate perturbation splits them by sqrt(2)|lambda <r1|C(r)|r0>|, C(r)=-2 z g(1+a²)^z a²/(r²+a²)^(z+1). The diagonal first-order terms vanish since <q>=0 in oscillator eigenstates and <q0|q|q1>=1/sqrt(2). For p=2 the separately executed N=5400 frozen-coordinate calculation gives coefficient .8297098349371, predicted gaps .1244564752, .2489129505, .3733694257 at lambda=.15,.30,.45. Thus ordinary adjustable mode hybridization predicts the dominant new line splitting. This is a local perturbative result, not a global nonperturbative gap bound.

Executed NumPy/SciPy calculation, local OPENBLAS_NUM_THREADS=1, exit 0. Frozen r eigenbasis from Dirichlet finite difference, internal oscillator basis via Gauss-Hermite quadrature; dense real symmetric projected H diagonalized for 7 deterministic sweeps (31 eta each plus bounded minimization), 12 independent random shape/coupling sweeps via bounded minimization, and two enlarged basis checks at the central p=2 lambda=.3 avoided crossing. Ground residual max checked <1e-9 in projected H, norm <1e-10; internal first moment relative discrepancy <.01. No time-domain energy-drift measurement: time-independent Hermitian H guarantees norm/energy conservation within projection. Do not claim numerical uniform convergence of the full higher moments.

Selected results (p,lambda,eta at minimum separation, gap, r-probe fraction on first two positive lines):
1,.3,1.853311966,.117034232,.996893335
2,0,1.903364005,0,.997070390 (degenerate basis allocation arbitrary; total invariant)
2,.15,1.906458824,.124835845,.996883247
2,.3,1.915536031,.251316122,.996351971
2,.45,1.929690945,.378401429,.995588234
3,.3,2.040645394,.325115380,.997762729
4,.3,2.147613083,.340458084,.992640350.
Twelve random p=.5..4.5 and lambda=.15..45 controls give gaps .064738786 to .464666093, and first-two r weights .991688442 to .998927195. This demonstrates the split and near half-and-half weight is generic to coupled modes, not arithmetic selection. At central p=2 case eta sweep lower endpoint r line weights (.0123165,.9833806), q line weights (.9866454,.0127076); upper endpoint r weights (.9824085,.0142183), q (.0136322,.9842576). Hence actual physical probe character exchanges as resonance is crossed.

Numerical refinement important: for central p=2 lambda=.3 fixed eta=1.9155360307272329, (N,K,Q,J)=(1800,24,12,40), (3600,36,18,64), (5400,48,24,80) give first gaps (3.675567670,3.926883791), (3.675568714,3.926869771), (3.675570136,3.926866333). Refined split .251296197, r weights .497006915,.499465406, q weights .498706303,.500158311. Continuum sum-rule RMS estimated independently using ground expectation: 3.835329528,3.835326093,3.835324099. But direct projected spectral RMS is 3.978290200,3.921623256,3.859025913, i.e. even finest m3 relative error 1.24%; coarse p=4 error 239%. These high moments are NOT certified by the projected eigensum; no claim that observed first two lines saturate m3 or that numerical spectra establish the exact continuum identity. Low-line results converge well for the central case only. m1 relative error there drops from .0001052 to .00000209. Random controls and other powers are coarse, suitable for observed low-line behavior not precise high moments.

Reproduction (same executed script with redundant overwritten initialization removed):
~~~python
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.special import roots_hermite
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(20261202)

def setup(p=2,g=2,a=.4,lam=.3,N=1800,K=24,Q=12,J=40):
 h=12/(N+1);r=h*np.arange(1,N+1);f=r*r;v0=g*((1+a*a)/(f+a*a))**(p/2)
 E,U=eigh_tridiagonal(2/h**2+f+v0,np.full(N-1,-1/h**2),select='i',select_range=(0,K-1))
 q,w=roots_hermite(J);P=np.zeros((J,Q));P[:,0]=np.pi**(-.25)
 if Q>1:P[:,1]=np.sqrt(2)*q*P[:,0]
 for n in range(1,Q-1):P[:,n+1]=np.sqrt(2/(n+1))*q*P[:,n]-np.sqrt(n/(n+1))*P[:,n-1]
 P*=np.sqrt(w[:,None]);assert np.max(abs(P.T@P-np.eye(Q)))<1e-12
 aa=a*a*np.exp(2*lam*q);v=g*((1+a*a)/(f[:,None]+aa))**(p/2)
 W=np.array([U.T@((v[:,j]-v0)[:,None]*U) for j in range(J)])
 H=np.einsum('jkl,jm,jn->kmln',W,P,P,optimize=True).reshape(K*Q,K*Q)+np.diag(np.repeat(E,Q))
 F=U.T@(f[:,None]*U);F=np.kron(F,np.eye(Q));X=np.kron(np.eye(K),P.T@(q[:,None]*P))
 z=p/2;B=8*f[:,None]+4*z*v*f[:,None]*((z-1)*f[:,None]-2*aa)/(f[:,None]+aa)**2
 def solve(eta,full=False):
  A=H+np.diag(np.tile(eta*(2*np.arange(Q)+1),K));e,V=eigh(A);D=e-e[0];u=V[:,0];b=V.T@(F@u);x=V.T@(X@u);w=D*b*b;wx=D*x*x
  psi=U@u.reshape(K,Q)@P.T;prob=psi*psi
  c1=4*np.sum(prob*f[:,None]);c3=8*np.sum(prob*B);m1=w.sum();m3=w@(D*D)
  assert np.max(abs(A@u-e[0]*u))<1e-9 and abs(prob.sum()-1)<1e-10
  assert abs(wx.sum()/eta-1)<.01
  return np.r_[D[1:3],w[1:3]/m1,wx[1:3]/eta,np.sqrt(m3/m1),np.sqrt(c3/c1),m1/c1-1,m3/c3-1,w[1:3].sum()/m1]
 return solve, E[1]-E[0]

if __name__=='__main__':
 for p in [1,2,3,4]:
  for lam in [0,.15,.3,.45] if p==2 else [.3]:
   s,fr=setup(p=p,lam=lam)
   xs=np.linspace(.72*fr/2,1.28*fr/2,31);rows=np.array([s(x) for x in xs]);i=np.argmin(rows[:,1]-rows[:,0]);opt=minimize_scalar(lambda x: np.diff(s(x)[:2])[0],bounds=(xs[max(0,i-1)],xs[min(len(xs)-1,i+1)]),method='bounded',options={'xatol':1e-9});z=s(opt.x)
   print('p lam frozen eta gap row',p,lam,fr,opt.x,z[1]-z[0],z.tolist(),flush=True)
   print('ends',rows[0,:6].tolist(),rows[-1,:6].tolist(),flush=True)
   if p==2 and lam==.3:
    for N,K,Q,J in [(3600,36,18,64),(5400,48,24,80)]:
     ss,_=setup(p=p,lam=lam,N=N,K=K,Q=Q,J=J);zz=ss(opt.x);print('refine',N,K,Q,J,zz.tolist(),'difference',np.max(abs(zz[:8]-z[:8])),flush=True)
 for j in range(12):
  p=rng.uniform(.5,4.5);lam=rng.uniform(.15,.45);s,fr=setup(p=p,lam=lam);opt=minimize_scalar(lambda x:np.diff(s(x)[:2])[0],bounds=(.72*fr/2,1.28*fr/2),method='bounded');z=s(opt.x);print('random',p,lam,opt.x,z[1]-z[0],z[2:4].tolist(),z[-1],flush=True)
 N=5400;h=12/(N+1);r=h*np.arange(1,N+1);a=.4;g=2;f=r*r;v=g*(1+a*a)/(f+a*a)
 E,U=eigh_tridiagonal(2/h**2+f+v,np.full(N-1,-1/h**2),select='i',select_range=(0,1))
 C=-2*g*(1+a*a)*a*a/(f+a*a)**2
 coef=np.sqrt(2)*abs(U[:,1]@(C*U[:,0]));print('slope',coef,'prediction',coef*np.array([.15,.3,.45]))
~~~

Physical prediction: independently calibrated mobile-core oscillator and relative-coordinate trap, weak size and core-coordinate drives, vary internal frequency through the bare breathing frequency. Two peaks with exchanging spectral weights and splitting approximately linear in core-displacement coupling distinguish autonomous reciprocal hybridization from a frozen regulator. At the central parameters predicted resolved peaks are 3.67557 and 3.92687 E0/hbar, not a protected numerical ratio; line separation must exceed linewidth. Separate energy-weighted RMS from low peak position; finite temperature, probe bandwidth, regulator realization, finite basis and anharmonic internal potential limit physical identification. No lab data, no arithmetic-specific discovery. Generic controls reproduce the feature. No user notification.

RESUME HERE / manager handoff: AS20 fulfills P-M15 assignment; status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped first-order hybridization and r-dilation identity; numerical low lines converged at central case, full projected m3 INCONCLUSIVE. P1 OPEN. Do not repeat fixed-core or isolated avoided-crossing sweeps. Next distinct candidate if board permits: use independently generated geometric quantization on a finite noncompact-cusp surrogate or other open-boundary spectral response, but avoid overlap with priority PS13/manager geodesic lanes; a concrete alternative is a repulsive two-particle quantum billiard with deformable boundary, probe boundary force and density response vs matched rigid geometry, test for arithmetic-specific correlations only after independent dynamics and unfolding, distinguish universal level repulsion from zeta-specific effects. Check board before selecting. No schedule or protected-file edits.


## AS21 — 2026-12-02 UTC: mobile soft-wall two-boson confinement, force spectral weight versus density

P1 OPEN. Preflight: AGENTS 8db0201d, state 81eb3257, log 1310dd58, protocol ca67d897, continuity 61459cfd, board P-M16 2445f8e9, AS20 lane 92bf206e; P-M16 specifically assigns deformable two-body billiard force and density responses against matched rigid geometry. AS20 already found ordinary core hybridization. This is distinct: independently quantized boundary pressure, exact full force moment and its spatial/internal kinetic decomposition versus low-line density response, not another inverse-square regulator. No geodesic/cusp calculation, no Cathedral gate edits. CI not re-executed for this separate RH note. Standard double-commutator energy-weighted sum rule is established physics (background https://en.wikipedia.org/wiki/Sum_rule_in_quantum_mechanics); no novelty claim for that identity.

Hypothesis: a mobile confining geometry might produce a common protected resonance pattern in independent force and density observables, without arithmetic input. Test a conservative two-identical-boson one-dimensional soft-wall billiard surrogate, not a hard-wall or two-dimensional chaos claim. With x,y in (-3,3), q in (-4.5,4.5), Dirichlet outer boundaries and dimensionless energy E0=hbar^2/(2m ell^2):
H = -d_x²-d_y²-eta d_q² + eta q² + g exp(-(x-y)^2/(2*.3²)) + K[(|x|-a(q))_+^p+(|y|-a(q))_+^p].
a(q)=a0+A tanh q+b tanh(2q), a0=1.1, A=.22, b=0, g=2, eta>0, p=4, K=4/.4^p. Boundary mass M=m/eta if q uses ell as reference; physical frequency = gap E0/hbar. K chosen by common potential height at penetration .4; not fitted to zeta or spectra. Positive time-independent Hamiltonian conserves energy and norm, confining in all coordinates in the finite box. Symmetric under exchange and simultaneous particle-space reflection. Restrict to boson/even sector which contains the ground state and all transitions for these probes. Rigid control freezes radius at mobile ground-state mean <a>, leaves independent q oscillator (dark for force/density). Vary eta 1..6, p=2,3,5 and eight random p in [2,5], b in [-.09,.09], A=.22-b. No prime, golden or zeta encoding.

Independent physical probes: density size D=x²+y², boundary generalized force F=-dH/da0=Kp(u^(p-1)+v^(p-1)), u=(|x|-a)_+, v=(|y|-a)_+. F in units E0/ell, D in ell². q-coordinate probe independently identifies wall oscillator. Let m1(B,C)=sum_{n>0}(E_n-E0_ground) Re[<0|B|n><n|C|0>]. Real multiplication observables on finite box satisfy the quadratic-form identity m1(B,C)=<B_x C_x+B_y C_y+eta B_q C_q>; follows by integration by parts or half of the mixed double commutator. For p>=2, F has bounded weak derivatives on this finite box. Thus:
m1(D,D)=4<D>,
m1(F,F)=(Kp(p-1))² <u^(2p-4)1_{u>0}+v^(2p-4)1_{v>0}+eta (a')² [u^(p-2)1_{u>0}+v^(p-2)1_{v>0}]²>,
m1(F,D)=2Kp(p-1)<|x|u^(p-2)1_{u>0}+|y|v^(p-2)1_{v>0}>.
The internal-coordinate contribution is positive for nonconstant a with positive wall penetration and exactly zero for rigid control. This term is not an additive difference between two distinct ground states; changing mobility also changes the spatial expectation. Mixed force-density moment lacks this internal-coordinate term but is not generally invariant. No claim that the kinetic partition is separately measurable without calibrated ground distribution. This exact identity is for the full response, not low peak fitting.

Executed local Python/NumPy/SciPy sparse second-order finite differences, 27 Hamiltonians, 18 lowest levels in the even bosonic sector each. Full discrete first moment obtained without high-level truncation from (B psi)^T(H-E_ground)(B psi). Exact discrete kinetic identity sum over unordered nearest-neighbor grid links (coefficient 1/h² or eta/d²) times psi_i psi_j(B_i-B_j)², derived using ground eigenvector equation; separate x,y,q contributions checked for F,D,q. Ground residual max 8.4246869685e-12; norm and discrete moment checks passed, local exit 0. No time-domain numerical energy drift test; Hermitian static H guarantees projected unitary dynamics. No hard-wall limit, no full many-body level statistic inferred.

Selected coarse mobile vs rigid data (eta, mobile F m1, internal fraction, rigid F m1, mobile force capture by 17 lines, mobile D capture):
1,5098.33087,.028843,4792.54978,.02317,.87849
2,5407.76857,.055430,4897.77323,.10759,.96295
3,5635.86583,.079989,4934.68538,.12001,.96971
4,5838.10623,.102906,4953.45551,.13485,.97337
5,6027.27225,.124411,4964.81071,.13275,.97497
6,6208.27299,.144676,4972.41627,.14559,.97827.
The wall contribution grows with eta in this sweep, not a universal monotonic theorem. Rigid internal fraction is zero in all cases. At eta=3, p=2,3,5 controls yield internal fractions .089555,.081902,.079655; force moment 492.14090,1686.74910,16281.50671; force capture .70106,.32707,.04773. Strong dependence of spectral visibility on force-law smoothness. Eight randomized profiles yield internal fractions .065572..105441 and force capture .05925..69221. No arithmetic-specific signature; ordinary geometric hybridization and probe dependence survive generic controls.

Refinement at eta=3, p=4, N,Q=(33,23),(45,31),(57,39):
mobile first three positive gaps (4.69438,5.66220,6.63872), (4.72266,5.70889,6.69742), (4.73530,5.73009,6.72384).
mobile F m1 5635.86583,5813.16628,5895.35374; rigid 4934.68538,5089.94434,5162.59166.
mobile internal fraction .079989,.079832,.079766; force capture .12001,.12118,.12161; density capture .96971,.97026,.97048. Finest density weights of first three lines .04239,.25162,.58299, whereas force weights .00049,.00213,.01642. Thus low-line response is probe dependent: a substantial density peak need not capture the actual boundary force moment. Finest rigid gaps 4.69133,5.96179,6.41986; q excitation near 5.96 is dark under both particle probes; density weights .03378,0,.83884. Finest mobile and rigid mixed moments 51.17058,51.17024 happen to agree closely here, but no equality proven or expected generally. Finest mobile force moment still changes 1.41% from preceding mesh; relative internal partition and low-line fractions more stable. No error bound for continuum or box truncation; finite-size and weak-probe approximation limits remain. Low lines vary with eta and constitutive powers, not a protected common ladder. A finite handful of low gaps is insufficient for statistical prime/RH comparison or unfolded level repulsion.

Reproduction: run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as21.py. Same executed source:
~~~python
import numpy as np
from scipy.sparse import diags, eye, kron, coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import expit

def solve(N,Q,eta,p=4,amp=.22,b=0.,g=2.,a0=1.1,k=18,rigid=None):
    x=np.linspace(-3,3,N+2)[1:-1]; h=x[1]-x[0]
    q=np.linspace(-4.5,4.5,Q+2)[1:-1]; d=q[1]-q[0]
    def lap(n,dx):return diags([-np.ones(n-1),2*np.ones(n),-np.ones(n-1)],[-1,0,1],format='csr')/dx**2
    X,Y,Z=np.meshgrid(x,x,q,indexing='ij'); a=a0+amp*np.tanh(Z)+b*np.tanh(2*Z)
    if rigid is not None:a=np.full_like(Z,rigid)
    u=np.maximum(abs(X)-a,0); v=np.maximum(abs(Y)-a,0); K=4/.4**p
    F=K*p*(u**(p-1)+v**(p-1)); D=X*X+Y*Y
    W=K*(u**p+v**p)+g*np.exp(-((X-Y)/.3)**2/2)+eta*Z*Z
    ix,iy,iz=np.indices((N,N,Q)); idx=np.arange(N*N*Q).reshape(N,N,Q)
    root=np.minimum.reduce([idx,idx[iy,ix,iz],idx[N-1-ix,N-1-iy,iz],idx[N-1-iy,N-1-ix,iz]]).ravel()
    roots,inv,cnt=np.unique(root,return_inverse=True,return_counts=True)
    S=coo_matrix((1/np.sqrt(cnt[inv]),(np.arange(len(inv)),inv)),shape=(len(inv),len(roots))).tocsr()
    tx=kron(kron(lap(N,h),eye(N)),eye(Q),format='csr'); ty=kron(kron(eye(N),lap(N,h)),eye(Q),format='csr'); tq=eta*kron(eye(N*N),lap(Q,d),format='csr')
    H=(S.T@(tx+ty+tq+diags(W.ravel()))@S).tocsr()
    e,U=eigsh(H,k=k,which='SA',tol=2e-10,v0=np.ones(H.shape[0])); ix=np.argsort(e);e=e[ix];U=U[:,ix];psi=U[:,0];full=(S@psi).reshape(N,N,Q); prob=full**2; gaps=e[1:]-e[0]
    assert np.linalg.norm(H@psi-e[0]*psi)<1e-7 and abs(prob.sum()-1)<1e-10
    def response(A):
        ar=A.ravel()[roots]; w=gaps*(U[:,1:].T@(ar*psi))**2
        m1=(ar*psi)@(H@(ar*psi)-e[0]*(ar*psi))
        parts=[]
        for axis,scale in enumerate([1/h**2,1/h**2,eta/d**2]):
            lo=[slice(None)]*3;hi=lo.copy();lo[axis]=slice(0,-1);hi[axis]=slice(1,None);lo=tuple(lo);hi=tuple(hi)
            parts.append(scale*np.sum(full[lo]*full[hi]*(A[hi]-A[lo])**2))
        assert abs(sum(parts)-m1)<1e-7*max(1,m1)
        return np.array(parts),w/m1
    pf,wf=response(F);pd,wd=response(D);pq,wq=response(Z)
    ar=F.ravel()[roots]*psi;br=D.ravel()[roots]*psi
    cross=ar@(H@br-e[0]*br)
    assert cross>0
    out=dict(N=N,Q=Q,eta=eta,p=p,amp=amp,b=b,rigid=rigid,a=float(np.sum(prob*a)),force=float(np.sum(prob*F)),F_m1=float(pf.sum()),F_qfrac=float(pf[2]/pf.sum()),D_m1=float(pd.sum()),cross=float(cross),gaps=gaps[:6].tolist(),F_w=wf[:6].tolist(),D_w=wd[:6].tolist(),q_w=wq[:6].tolist(),F_capture=float(wf.sum()),D_capture=float(wd.sum()),res=float(np.linalg.norm(H@psi-e[0]*psi)))
    assert (rigid is None or pf[2]<1e-20) and pf[2]>=-1e-10
    return out
if __name__=='__main__':
    import json
    rng=np.random.default_rng(20261202)
    for eta in [1,2,3,4,5,6]:
        r=solve(33,23,eta); print(json.dumps(r),flush=True)
        print(json.dumps(solve(33,23,eta,rigid=r['a'])),flush=True)
    for p in [2,3,5]: print(json.dumps(solve(33,23,3,p=p)),flush=True)
    for j in range(8):
        p=rng.uniform(2,5); b=rng.uniform(-.09,.09); print(json.dumps(solve(33,23,3,p=p,amp=.22-b,b=b)),flush=True)
    for N,Q in [(45,31),(57,39)]:
        r=solve(N,Q,3,k=18);print(json.dumps(r),flush=True); print(json.dumps(solve(N,Q,3,k=18,rigid=r['a'])),flush=True)
~~~

Physical prediction: in calibrated soft confinement with reciprocal mobile wall and two repelling bosons, independently weakly modulate a0 and a quadratic particle potential and measure energy-weighted force and density spectra in the same bandwidth. Predicted at central parameters: within first three positive lines density captures about .877 of full density moment, force only .019 of force moment; the two probes share poles but not spectral weights. The first 17 computed transitions capture .9705 density and .1216 force (actual common upper frequency must be matched using the complete printed spectrum; here count only, not fixed cutoff across geometries). A broadband force measurement and independently measured constitutive shape are required. Missing high-frequency force response can masquerade as a new spectral law; no real apparatus measured. Nonrelativistic two-particle model does not address causal light-cone construction.

RESUME HERE / manager handoff: AS21 fulfills P-M16 assignment, exact scoped moment identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, finite-grid numerical result, P1 OPEN. Ordinary local force spectral redistribution rather than arithmetic selection; no discovery warranting notification. Do not repeat AS20/21 bound-state hybridization. Next distinct experiment if board permits: physically open escape-channel threshold with energy-resolved force versus emitted flux, independently calibrated finite-depth potential and barrier; compare Weyl/threshold law against generic/random boundary, do not duplicate PS14 cusp scattering or C22 causal carrier. If no distinct prediction, retire this subroute and take manager assignment. No schedule or protected file edits.


## AS22 — 2026-12-02 UTC: escape-channel threshold, local force response versus emitted flux

P1 OPEN. Preflight AGENTS, state 81eb3257, log 1310dd58, protocol ca67d897, continuity 61459cfd, board P-M17 eb517b14, AS21 08394cec. Board explicitly assigns finite-depth escape channel with force/flux comparison. AS21 confined response, AS20 reciprocal regulator; this uses a true open line with analytic exterior and no box-discretized continuum. Not PS15 cusp propagation or manager modular multiport. Standard 1D half-bound scattering background https://arxiv.org/abs/quant-ph/9608032 ; no novelty claim for threshold laws. No Cathedral changes; separate RH task, no CI claim.

Physical hypothesis: the same half-power critical threshold might occur in independent force and escape flux measurements, and its stability may distinguish arithmetic physics from ordinary threshold phenomena. No primes, zeta, or golden parameters used. H=-d²/dx²+V, units E0=hbar²/(2m ell²), x in ell, V=-g f(|x|) for |x|<=1 and 0 outside. f(x)=(1-x²)^p[1+a cos(2pi x)+b cos(4pi x)], p>=1, |a|+|b|<1. Potential continuous, piecewise differentiable. Even ground state represented normalized on half-line, Neumann at 0; odd final states Dirichlet at 0. Half-line states correspond to full-line normalized parity states under sqrt(2) rescaling, odd probe matrix elements unchanged. Free exterior continuum E=k²>=0; incident driving energy is k²-Eb, Eb<0. F=-V' in E0/ell, X=x in ell. Hamiltonian conserves norm and energy without external drive; weak periodic probe supplies energy, emitted flux is a response, not spontaneous energy generation.

Exact derivation: odd regular solution u(0)=0,u'(0)=1, write U=u(1,k),D=u'(1,k). Exterior u=U cos(kt)+D sin(kt)/k with t=x-1. Delta(k-k') normalized continuum state is sqrt(2/pi)*k*u/sqrt(D²+k²U²). For source f_B=B psi_bound, I_B=int_0^infty u f_B dx, the energy spectral density is rho_B(E)=k |I_B|²/[pi(D²+k²U²)] (Jacobian dE/dk=2k). For compact force source, solve (H-E)w=f_F, w(0)=0, outgoing w=A exp(ik(x-1)) beyond 1. Wronskian with u gives A=I_F/(D-ikU) (overall sign depends on source convention; with stated equation this is positive). Probability flux j=2k|A|²=2pi rho_F. For a physical real periodic drive include its positive-frequency amplitude squared and E0/hbar for rate; emitted kinetic energy flux further multiplies by E0*k². Conservation does not fix absolute threshold amplitude. Outgoing response is not a stationary normalizable state.

For H=-d²+V, [H,[H,X]]=2V'=-2F, so on a bound-to-continuum transition F_k=-(k²-Eb)² X_k/2 (dimensionless); integrations by parts legitimate with exponentially decaying bound and continuous piecewise smooth V, boundary terms vanish at 0 because odd final/Neumann initial and X=0. Thus rho_F=(k²-Eb)^4 rho_X/4. This exact relationship means agreement of two probes is not independent arithmetic evidence in this model. Note this differs from AS21 force versus quadratic density: X is a linear displacement and F is total force.

Near k=0, U,D,I_F analytic in k² by regular ODE and compact force. Generic D0 !=0, I0 !=0 gives rho_F~k I0²/(pi D0²); tuned D0=0 has U0!=0 by ODE uniqueness, I0!=0 gives rho_F~I0²/(pi U0² k). Thus exponents in excess energy E are +1/2 and -1/2 respectively. At critical first odd threshold, u0 positive on (0,infty) with constant exterior, ground psi positive, so I_X(0)>0; commutator implies I_F(0)!=0 since Eb<0. Exact divergence integrable in E; no discrete spectral delta at zero because exterior constant is not square integrable. Detuned crossover k_c~|D0/U0| when near threshold and U0 nonzero; not exact at larger k. The pole condition at k=iq is D(iq)+qU(iq)=0, q>0 bound, q<0 virtual on continued sheet, q=0 threshold. The half-power can therefore be switched by changing ordinary well depth, without altering the physical dimension or imposing arithmetic amplitudes. Threshold position in drive frequency depends on ground binding, not a universal constant. Width ell rescales E0; density has physical units force²/energy or length²/energy respectively.

Executed local Python scipy DOP853 shooting with analytic exterior, independent inhomogeneous driven ODE, continuum overlap, analytic dipole tail and pole matching. 39 runs, 31 k values each (1,209 force/flux pairs), 4 power-law shapes + 8 seeded randomized shapes, depth g/gc=.9,1,1.1, three refined central repeats. g_c computed from odd zero-energy derivative root, not fitted to zeta; resonance intentionally tuned for mechanism discrimination, not emergent. Initial uniform-x Simpson quadrature failed force/flux comparison for p=1.00975 (relative .000517/.001035), traced to edge derivative regularity; transformed quadrature x=1-(1-t)^4, with Jacobian, resolved it. Final local exit 0, maximum force commutator relative error 3.85566046e-9; emitted flux versus 2pi rho discrepancy 6.83068357e-9. No time-domain energy-drift claim.

Measured low-k slopes across controls: g/gc=.9: .9999997425.. .9999998773; g/gc=1: -1.000000000493..-.999999999861; g/gc=1.1: .9999997043.. .9999998605. g_c ranged 5.1216693..13.1552432. Critical rho*k ranged 3.48450..38.51395, not universal. Detuned crossover scale .140821.. .244368. Pole q below threshold -.2222395..-.1534499, above .1431651.. .2084041; at tuned threshold |q|<4e-15 in computed matching. All 12 shapes show the exponent reversal, including every random control. Numerical pole roots found in specified search interval, not proof of exhaustive pole classification.

Central p=2 refined (rtol 2e-12, N=2001):
ratio .9: Eb=-3.8043084264596754, q=-.1806686847775504, rho(k=1e-5)=.0024778782703363833, crossover=.16181559062791617.
ratio 1: Eb=-4.372044993616948, q=6.12e-16, rho=898140.59015075, rho*k=8.9814059015075.
ratio 1.1: Eb=-4.9506650677546515, q=.16893395840180442, rho=.003447945906586297, crossover=.18941420658180458.
Refined g_c=7.7953626580977335 versus 7.795362658340756 at coarse tolerance; central critical rho relative change about 6.1e-10. Refined force error <=1.08e-11 and flux error <=3.41e-11. These checks are numerical, no interval bounds. Arbitrarily close to zero, solver root error and finite resolution invalidate the computed asymptotic fit; exact law established separately under hypotheses.

Reproduce OPENBLAS_NUM_THREADS=1 python as22.py. Executed source:

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.optimize import brentq
from math import pi

def experiment(p,a,b,ratio=1.,tol=2e-10,N=1001):
    def profile(x): return (1-x*x)**p*(1+a*np.cos(2*pi*x)+b*np.cos(4*pi*x))
    def dprofile(x):
        c=1+a*np.cos(2*pi*x)+b*np.cos(4*pi*x)
        return -2*p*x*(1-x*x)**(p-1)*c+(1-x*x)**p*(-2*pi*a*np.sin(2*pi*x)-4*pi*b*np.sin(4*pi*x))
    def ode(g,E,y0,dense=False):
        return solve_ivp(lambda x,y:[y[1],(-g*profile(x)-E)*y[0]],(0,1),y0,rtol=tol,atol=tol*.01,dense_output=dense,method='DOP853')
    def edge(g):return ode(g,0,[0,1]).y[1,-1]
    hi=1.
    while edge(hi)>0:hi*=1.25
    gc=brentq(edge,hi/1.25,hi,xtol=1e-13)
    g=gc*ratio
    def match(E):
        u,d=ode(g,E,[1,0]).y[:,-1];return d+np.sqrt(-E)*u
    Eb=brentq(match,-g*(1+abs(a)+abs(b))-.01,-1e-10,xtol=1e-13)
    ground=ode(g,Eb,[1,0],True); t=np.linspace(0,1,N); x=1-(1-t)**4; jac=4*(1-t)**3; h=ground.sol(x)[0];kap=np.sqrt(-Eb)
    norm=np.sqrt(simpson(h*h*jac,x=t)+h[-1]**2/(2*kap));h/=norm
    k=np.geomspace(1e-5,.2,31);n=len(k)
    y0=np.zeros((4,n));y0[1]=1
    def rhs(t,z):
        u,d,w,e=z.reshape(4,n);v=-g*profile(t)-k*k;f=g*dprofile(t)*ground.sol(t)[0]/norm
        return np.array([d,v*u,e,v*w-f]).ravel()
    s=solve_ivp(rhs,(0,1),y0.ravel(),rtol=tol,atol=tol*.01,method='DOP853',t_eval=x)
    u,d,w,e=s.y.reshape(4,n,N);U,D=u[:,-1],d[:,-1];W,E=w[:,-1],e[:,-1]
    I=simpson(u*(g*dprofile(x)*h)*jac,x=t,axis=1)
    J=simpson(u*x*h*jac,x=t,axis=1)
    z=1/(kap-1j*k)+1/(kap-1j*k)**2
    J+=h[-1]*(U*z.real+D/k*z.imag)
    den=D*D+k*k*U*U
    rho=k/pi*I*I/den; rhoX=k/pi*J*J/den
    A=W+U*(1j*k*W-E)/(D-1j*k*U)
    flux=2*k*abs(A)**2
    frc=np.max(abs(I/(-.5*(k*k-Eb)**2*J)-1)); flx=np.max(abs(flux/(2*pi*rho)-1))
    assert frc<3e-6 and flx<3e-6,(p,a,b,ratio,frc,flx)
    slope=np.polyfit(np.log(k[:9]),np.log(rho[:9]),1)[0]
    u0,d0=ode(g,0,[0,1]).y[:,-1]
    if ratio==1:assert abs(slope+1)<.001
    else:assert abs(slope-1)<.001
    def pole(q):
        v,d=ode(g,-q*q,[0,1]).y[:,-1];return d+q*v
    qpole=brentq(pole,-.8,.8,xtol=1e-13)
    assert abs(qpole)<1e-9 if ratio==1 else np.sign(qpole)==np.sign(ratio-1)
    return dict(qpole=qpole,p=p,a=a,b=b,ratio=ratio,gc=gc,Eb=Eb,slope=slope,rho0=rho[0],rho_end=rho[-1],crossover=abs(d0/u0),force_error=frc,flux_error=flx,threshold_amplitude=rho[0]*k[0] if ratio==1 else rho[0]/k[0])
if __name__=='__main__':
    import json
    rng=np.random.default_rng(20261202)
    shapes=[(p,0.,0.) for p in [1,2,3,4]]+[(float(rng.uniform(1,4)),float(rng.uniform(-.35,.35)),float(rng.uniform(-.25,.25))) for _ in range(8)]
    for p,a,b in shapes:
        for ratio in [.9,1.,1.1]:print(json.dumps(experiment(p,a,b,ratio)),flush=True)
    for ratio in [.9,1.,1.1]:print('refine',json.dumps(experiment(2,0,0,ratio,2e-12,2001)),flush=True)
~~~

Physical prediction: cold atom in an independently calibrated symmetric finite-depth 1D trap. Sweep odd ionization channel through zero binding by adjusting depth, use weak dipole and trap translation drives, detect atom number flux energy-resolved. Threshold excess energy exponent changes from +1/2 to -1/2 only at tuned half-bound state; dipole/force ratios fixed by squared energy gap in amplitude. Kinetic-energy flux instead adds one power of excess energy, so measuring atom count vs kinetic power matters. Need finite drive duration/strength and resolution, sufficiently low transverse excitation and temperature; weak-drive result cannot predict unlimited emission from a single bound particle. No lab data, no relativistic causal model, no evidence of RH law. Generic controls show the half-power is not an arithmetic discriminator. This is standard threshold physics with a concrete probe comparison, not substantial novel discovery.

RESUME HERE / manager handoff: AS22 fulfills P-M17. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped probe relation and asymptotic continuum flux; P1 OPEN. Retire simple tuned threshold as independent arithmetic selection. No user notification. Next distinct candidate pending board: reciprocal multichannel threshold mixing with symmetry-protected dark channel, investigate whether an exponent is robust under symmetry-preserving perturbations rather than externally depth-tuned, using independently calibrated local force and escape response; avoid manager multi-cusp and PS scattering assignments. No schedule or protected edits.


## AS23 — 2026-12-02 UTC — symmetry-protected dark escape channel: line protection versus critical energy

P1 OPEN. P-M18 board e201b242 explicitly assigns AS22 multichannel escape threshold with symmetry-protected dark channel and calibrated force/emission. Read AGENTS 8db0201d, state 81eb3257, log 1310dd58, protocol ca67d897, continuity 61459cfd, AS22 current lane and AS21 commit c5f94ae. AS22 single-channel tuned half-bound state is not repeated: this is a two-channel, symmetry-protected embedded discrete mode with finite, distinct band edges. No Cathedral or protected-file changes. Standard BIC background: Longhi (2007), https://doi.org/10.1140/epjb/e2007-00143-2 ; radiative linewidth scaling under symmetry breaking is known, e.g. https://arxiv.org/abs/1809.00330. No novelty claim for BIC or quadratic linewidth.

Physical hypothesis: symmetry might independently protect a critical energy and its half-power emission law, not just suppress radiation. Test a reciprocal Hermitian coupled-mode model with two internal modes b,d, each attached to the endpoint of its own semi-infinite tight-binding lead. In units E0, dimensionless Hamiltonian entries b,d (onsite), eps (real off-diagonal mixing), gb,gd (real internal-to-lead couplings), and lead diagonal L_j+2t_j with nearest-neighbor hopping +t_j>0. Bright lead L_b=0, odd lead L_d=L>0. Evolution i da/dtau=H a, tau=E0 t_phys/hbar; conserved norm and quadratic energy for undriven evolution. This is a quantum single-excitation or classical lossless rotating-wave envelope model, not a full relativistic wave equation. Physical force means a calibrated external source on the odd internal envelope, not a mechanical total force derivative of H. Parity acts by + on b/its lead and - on d/its lead. eps=0 is exactly parity preserving; arbitrary independent changes within the two sectors preserve it. Parameters independent of primes, golden constants, or zeta. Positive energy can also be ensured by adding a common constant reference, which does not affect response relative to band edges.

Exact lead elimination: retarded endpoint resolvent m_j(z) solves m=1/(z-L_j-2t_j-t_j² m); choose m~1/z, Im m<=0 for Im z>0. For real E inside band, m=(E-L_j-2t_j-i sqrt(4t_j²-(E-L_j-2t_j)²))/(2t_j²). Below band the square-root term has positive real sign. Define B=z-b-gb² m_b, D=z-d-gd² m_d. Local retarded resolvent is G=[[B,-eps],[-eps,D]]^-1. At eps=0, E*=root D(E*)=0 below L can lie strictly inside bright band. It is a true square-integrable eigenvector (geometric decay in odd lead), embedded in continuous spectrum of other parity. Odd local residue Z=1/(1-gd² m_d'(E*)) in (0,1), since m_d'=-<endpoint|(E-H_dlead)^-2|endpoint><0. Exact dE*/dd=Z by implicit differentiation. Thus the symmetry protects absence of radiative decay, not the energy or proximity to threshold. In the tested parameter neighborhood the simple pole and separation from both edges persist under small parity-preserving changes.

If eps!=0, continue bright resolvent to outgoing sheet locally across bright band, keep closed odd sheet unchanged. Pole solves D(z)-eps²/B(z)=0. Analytic implicit function theorem away from thresholds and B(E*)=0 yields z=E*+eps² Z/B(E*)+O(eps^4); radiative full width Gamma=-2 Im z=C eps²+O(eps^4), C=-2Z Im(1/B(E*))>0. Coefficient depends on independently calibrated Hamiltonian, not universal. The pole is a continued-resolvent resonance, not a complex eigenvalue of the Hermitian H. For unit source in odd internal mode, amplitudes u=eps/(BD-eps²), v=B/(BD-eps²). Lead endpoint amplitude is g_j m_j a_j. Propagating group-velocity magnitude is sqrt(4t_j²-(E-L_j-2t_j)²); closed channel carries no steady flux. Since |m_j|=1/t_j inside band, outgoing J_j=(-2g_j² Im m_j)|a_j|². Summing gives J_b+J_d=-2 Im G_dd at regular real energies (use inverse difference identity). Physical emitted action per time scales by E0/hbar and squared source amplitude; power also depends on excitation energy and reference convention. The equality does not include point spectral masses at a truly bound pole: at eps=0 the local spectral measure contains Z delta(E-E*) but emitted flux is zero in that neighborhood. Exactly on the bound pole a resonantly driven steady solution does not exist. At small nonzero eps the narrow radiating line has local spectral mass approaching Z, though pointwise flux at fixed off-pole E tends to zero. The shrinking window of +/-100 pole half-widths has limiting mass Z*2 atan(100)/pi; this is a spectral, infinitely long steady-drive limit, not finite-time spontaneous emission.

At either lower band edge, emitted flux in the opening channel generically scales as sqrt(E-L_j) provided G and projected source amplitude finite and nonzero there. Bright emission under strictly odd source vanishes identically below odd threshold at eps=0 (except the isolated local pole, where steady response is undefined); nonzero mixing restores ordinary square-root onset at bright edge. Odd-channel onset has ordinary square-root exponent even in exact parity. Symmetry alone does not enforce a half-bound pole at a continuum edge. The AS22 inverse square-root singularity needs separate tuning; no arithmetic-specific implication.

Executed local Python SciPy/NumPy, OPENBLAS_NUM_THREADS=1 python as23.py, exit 0. 17 independent Hamiltonian configurations: central, four power-law coupling rescalings, 12 seeded random couplings/lead thresholds/onsite controls. 51 independent finite odd-chain eigensolves at 16/32/64 sites, 68 continued complex pole solves, 68 narrow-line quadratures, and 2142 energy points (17*3 mixing*2 edges*21) for local/escape consistency. Central E*=.8407487685585407, Z=.9658481579599673, C=.36764524596949805; Gamma/eps² for eps=.04,.02,.01,.005: .3661576859924732,.3672723892142066,.36755197117111227,.3676219234788739. Across cases E* .6264387174.. .9849414730, Z .9166116475.. .9867113629, C .0618671156..1.0578496069. All have E* between bright and odd lower edges. Maximum relative narrow pole coefficient discrepancy .0001048142 at eps=.005. Maximum finite-chain energy/residue error for N=16,32,64 respectively 2.15355e-10,2.55351e-15,2.22045e-15. Max absolute flux discrepancy normalized by max(1,|spec|) 4.64906e-16; this is independent endpoint-current evaluation on the same analytically eliminated amplitudes, not time-domain propagation. Fitted log-log energy slopes .4999976324.. .5000010208; at zero mixing bright channel identically dark. Narrow window mass/Z at eps=.005 ranges .9936043446.. .9936252189 vs limiting .9936340145. Central .9936178391. Pole roots are local, no claim of all poles. No interval error bound or lab data.

Executed source:
~~~python
import numpy as np
from scipy.optimize import brentq, root
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

def surface(E,L,t):
    x=np.asarray(E)-L-2*t
    return (x-np.where(abs(x)<2*t,1j*np.sqrt(np.maximum(4*t*t-x*x,0)),np.sign(x)*np.sqrt(np.maximum(x*x-4*t*t,0))))/(2*t*t)

def test(par):
    L,tb,td,b,d,gb,gd=par
    mb=lambda z:(z-2*tb-1j*np.sqrt(4*tb*tb-(z-2*tb)**2))/(2*tb*tb)
    md=lambda z:(z-L-2*td+np.sqrt((z-L-2*td)**2-4*td*td))/(2*td*td)
    B=lambda z:z-b-gb*gb*mb(z)
    D=lambda z:z-d-gd*gd*md(z)
    E=brentq(lambda x:D(x).real,0,L-1e-8,xtol=1e-14)
    x=E-L-2*td
    Z=1/(1-gd*gd*(1+x/np.sqrt(x*x-4*td*td))/(2*td*td))
    coeff=-2*Z*(1/B(E)).imag
    finite=[]
    for N in [16,32,64]:
        en,vec=eigh_tridiagonal(np.r_[d,np.full(N,L+2*td)],np.r_[gd,np.full(N-1,td)],select='i',select_range=(0,0))
        finite.append((abs(en[0]-E),abs(vec[0,0]**2-Z)))
    widths=[]; areas=[]
    for eps in [.04,.02,.01,.005]:
        def eq(q):
            z=complex(*q);v=D(z)-eps*eps/B(z);return [v.real,v.imag]
        z=root(eq,[E+(eps*eps*Z/B(E)).real,-eps*eps*coeff/2],tol=1e-10)
        assert np.linalg.norm(eq(z.x))<1e-11
        widths.append(-2*z.x[1]/eps**2)
        center=z.x[0]; hw=-z.x[1]
        def area(y):
            v=1/(D(center+hw*y)-eps*eps/B(center+hw*y))
            return -hw*v.imag/np.pi
        areas.append(quad(area,-100,100,epsabs=1e-10)[0]/Z)
    errs=[]; slopes=[]
    for eps in [0,.03,.08]:
        for edge in [0,L]:
            k=np.geomspace(1e-8,1e-4,21); w=edge+k
            m1=surface(w,0,tb);m2=surface(w,L,td)
            a=w-b-gb*gb*m1;c=w-d-gd*gd*m2
            den=a*c-eps**2; u=eps/den;v=a/den
            J=[]
            for m,g,h,t,l in [(m1,gb,u,tb,0),(m2,gd,v,td,L)]:
                vel=np.sqrt(np.maximum(0,4*t*t-(w-l-2*t)**2))
                J.append(vel*abs(g*m*h)**2)
            total=J[0]+J[1];spec=-2*v.imag
            errs.append(np.max(abs(total-spec)/np.maximum(1,abs(spec))))
            j=J[0 if edge==0 else 1]
            if np.all(j>0):slopes.append(np.polyfit(np.log(k[:12]),np.log(j[:12]),1)[0])
            else: assert edge==0 and eps==0
    assert max(errs)<1e-9 and max(abs(np.array(slopes)-.5))<1e-3
    assert abs(widths[-1]/coeff-1)<1e-3 and max(finite[-1])<1e-10
    assert abs(areas[-1]-2*np.arctan(100)/np.pi)<1e-3
    return E,Z,coeff,widths,finite,max(errs),slopes,areas

if __name__=='__main__':
    rng=np.random.default_rng(20261202)
    cases=[(1.5,1.,.9,2.,.9,.5,.35)]
    for p in [.5,1,2,3]:
        cases.append((1.5,1.,.9,2.,.9,.5*(.8**p),.35*(1.2**p)))
    for _ in range(12):
        cases.append((rng.uniform(1.3,1.8),rng.uniform(.9,1.2),rng.uniform(.7,1.2),rng.uniform(1.7,2.2),rng.uniform(.65,1.1),rng.uniform(.3,.65),rng.uniform(.2,.45)))
    r=[test(p) for p in cases]
    print('central',r[0]); print('E range',min(x[0] for x in r),max(x[0] for x in r)); print('Z range',min(x[1] for x in r),max(x[1] for x in r)); print('coeff range',min(x[2] for x in r),max(x[2] for x in r));print('max narrow pole relative error',max(abs(x[3][-1]/x[2]-1) for x in r)); print('max flux error',max(x[5] for x in r)); print('slope range',min(min(x[6]) for x in r),max(max(x[6]) for x in r));print('max finite errors N16,32,64',[max(max(x[4][j]) for x in r) for j in range(3)]);print('area ratios range',min(x[7][-1] for x in r),max(x[7][-1] for x in r));print('cases',len(r))
~~~

Physical test: reciprocal coupled resonators and two parity-resolved waveguide continua with different passband edges; independently measure isolated onsite shifts and coupling, vary small symmetry-breaking mixing. Central prediction for a .005 mixing in E0 units: Gamma/E0 about 9.19e-6; vary symmetric odd onsite by a small amount and measure slope .96585, independently measure local residue. Local storage signal remains at zero mixing, emitted flux disappears; for nonzero mixing linewidth scales quadratically. Separate intrinsic loss, finite lead recurrences, source bandwidth and drive durations (resolution requires durations much greater than hbar/Gamma). In a physical rotating-wave implementation finite counter-rotating corrections and band structure must be calibrated. Generic controls reproduce the mechanism, no evidence of RH law. Exact statements scoped to this model, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. No CI rerun claimed.

RESUME HERE / manager handoff: AS23 fulfills P-M18. Do not repeat simple BIC linewidth or half-bound depth tuning. Symmetry protects lifetime, not location or arithmetic threshold; comparison against generic controls decisive within this model but known physics, not broad falsification or new discovery. No user notification. Next candidate only if manager permits: independently specified chiral-symmetric bipartite finite junction coupled to a continuum, test whether spectral symmetry can pin an energy *and* provide a protected measurable escape law, distinguishing an arbitrary energy reference and dark local mode from an observable propagating threshold. Otherwise take manager's next assignment. No protected edits or schedule changes.


## AS24 — 2026-12-02 UTC — chiral pinning, local spectral weight and escape across a closing dimer gap

P1 OPEN. P-M19 BOARD blob 8cca8650 explicitly assigns AS23 successor: chiral-symmetric bipartite junction with continuum, distinguish pinned energy, reference and dark mode, derive escape law. Read root AGENTS 8db0201d, continuity 61459cfd, Cathedral state head 6aadf8a7, log head 66c9e3b6, protocol ca67d897, lane a5364b8d and board. This is independent RH lane, not a Cathedral gate calculation; no protected files, workflows or schedules changed. AS22 tuned half-bound threshold and AS23 protected lifetime but not energy are preserved. Dimer/SSH zero modes and chiral spectral pairing are standard; no claim of priority. Prior full conversation archive not independently recovered.

Hypothesis: a dynamical symmetry may protect both a mode's energy and a measurable critical emission law under ordinary positive coupling variation, without zeta, prime or golden inputs. Model: a three-site chain A0--B0--A1 with real positive bonds a,b, coupled by g from A1 to the first B of a semi-infinite dimer lead, whose bonds alternate t1 (B to A within cell), t2 (A to next B). No onsite term relative to independently selected common reference Eref. In units E0, i da/dtau=H a, tau=E0 t_phys/hbar, H real symmetric, norm and energy conserved in undriven evolution. Bipartite sign S (A positive, B negative) obeys SHS=-H. In a physical rotating-wave realization Eref can be a large positive carrier frequency; pinning is relative to this reference, not an absolute energy. This is a conservative single-excitation/linear coupled-mode model, not relativistic field dynamics.

Exact zero recurrence: finite lead N complete B,A cells has N+2 A and N+1 B sites. All positive bonds imply exactly one zero eigenvector by recursion, entirely on A: set A0=1, A1=-a/b, lead A at j=0 equals -g A1/t1, subsequent A_j=(-t2/t1)^j A_0lead. All B vanish. Local normalized weight at source A0 is
 W_N=[1+(a/b)^2+(ag/(bt1))^2 sum_{j=0}^{N-1}(t2/t1)^{2j}]^{-1}.
Thus r=t2/t1<1 gives a normalizable zero eigenstate with local weight W_inf=[1+(a/b)^2(1+g^2/(t1^2-t2^2))]^{-1}; r=1 gives W_N~(bt1/(ag))^2/N and no square-integrable zero state; r>1 gives W_N exponentially small and no square-integrable zero state (finite-chain mode migrates to far termination). To see absence of any other zero state on half-infinite chain, leftmost A equation forces first B amplitude zero and all other B by recursion; if initial A vanishes all A vanish. Pinning persists in every finite odd chain, yet is not sufficient for finite local weight in continuum. At r<1, W_inf vanishes linearly in t1^2-t2^2 on approaching closure at fixed nonzero a,b,g,t1; it is not a universal number. This exact prediction differs from AS23 lifetime-only symmetry.

Continuum: lead Bloch bands E=+/-sqrt(t1^2+t2^2+2t1*t2*cos q); no prime dependence. Retarded lead endpoint resolvent m satisfies m=1/[z-t1^2/(z-t2^2*m)], hence z*t2^2*m^2-(z^2+t2^2-t1^2)*m+z=0, with Im m<0 on upper half-plane. For positive E in the interior of the upper band,
 m(E)=[E^2+t2^2-t1^2-i sqrt(((t1+t2)^2-E^2)*(E^2-(t1-t2)^2))]/(2 E t2^2).
For r=1 this reduces to uniform-chain m(E)=(E-i sqrt(4t1^2-E^2))/(2t1^2), finite nonzero at zero. Let h=E-g^2 m, D=E*(E*h-b^2)-a^2*h. For unit coherent external source on A0, local retarded G00=(E*h-b^2)/D and lead-connected amplitude G20=ab/D. Outgoing action flux J=-2g^2 Im(m)|G20|^2=-2 Im G00, by resolvent difference or direct substitution. This is the emitted continuum part only, not the delta spectral weight of an isolated pole, and assumes a steady weak drive at regular real energies. At a nonzero lower band edge E_g=|t1-t2| with D nonzero, J~constant sqrt(E-E_g), not a symmetry-protected inverse-square-root threshold. At r=1, the bands meet at E=0 inside the uniform-chain continuum: J(0+)=2b^2*t1/(a^2*g^2)>0, not a branch-edge half-power. For r<1 local zero delta is in a gap and carries no outgoing steady flux. For r>1 the zero delta vanishes locally in the infinite limit; any separate finite-energy bound states are outside this statement. A separately tuned D=0 at a nonzero edge is not excluded; the generic edge law requires nonzero denominator and all positive a,b,g.

Executed local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python as24.py, exit 0. 17 independent parameter sets (central, four power-law junction controls, 12 seeded random positive junction/lead controls); r=.8,1,1.25 in each. 204 finite-chain eigensolves (N=16,64,256,1024), 1530 continuum energy/flux evaluations, exact finite norm versus independent tridiagonal eigensolve, retarded flux versus local spectral response. Max absolute eig energy/weight discrepancy 3.3306690738754696e-16; max flux discrepancy normalized by max(1,abs(local)) 9.109948913021488e-16. These are floating-point checks, not interval or time-domain error bounds. At extremely small local weights only absolute eigensolver error is tested; exact recurrence supplies the exponential law. Slopes for r=.8: .4999994091.. .4999997322; r=1: -6.18e-12..-7.97e-14; r=1.25: .4987428904.. .4999990676. The continuum points are calculated by exact lead elimination, not time propagation or empirical measurements. All controls show same qualitative separation.

Central a=.8,b=.9,g=.6,t1=1:
r=.8 W_N=.3876538583054855,.3875598086124869,.38755980861244016,.38755980861244016.
r=1 W_N=.15769799859824005,.05001358393637782,.013403406119895952,.0034122561500651316; asymptotic N*W_N=3.515625; continuum J(0+)=7.03125 in dimensionless source units.
r=1.25 W_N=.0015636211898518225,7.791900639415889e-13,4.766486977065525e-50,6.674495282071885e-199 (analytic weights).
Across all 17 gapped r=.8 local residues .2024920203880293.. .6784031670744349; at critical r=1 N*W_N for N=1024 ranges 1.3875936007524539..11.698151254198196; r=1.25 analytic weights at N=1024 2.643165414611229e-199..2.2639383481915793e-198. No universality of amplitudes.

Reproduction (executed locally):

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import pi

def zero_weight(a,b,g,t1,t2,N):
    j=np.arange(N,dtype=float); r=t2/t1
    terms=2*j*np.log(r)
    s=np.logaddexp.reduce(terms)
    return np.exp(-np.logaddexp(np.log1p((a/b)**2),2*np.log(a*g/(b*t1))+s))

def spectrum(a,b,g,t1,t2,N):
    e=np.r_[a,b,g,np.tile([t1,t2],N)[:-1]]
    d=np.zeros(2*N+3)
    assert len(e)==len(d)-1
    E,V=eigh_tridiagonal(d,e,select='i',select_range=(N+1,N+1))
    return E[0],abs(V[0,0])**2

def emission(a,b,g,t1,t2,E):
    rad=((t1+t2)**2-E*E)*(E*E-(t1-t2)**2)
    m=(E*E+t2*t2-t1*t1-1j*np.sqrt(np.maximum(0,rad)))/(2*E*t2*t2)
    h=E-g*g*m
    den=E*(E*h-b*b)-a*a*h
    G00=(E*h-b*b)/den
    G20=a*b/den
    J=-2*g*g*m.imag*abs(G20)**2
    return J,-2*G00.imag

def run(a,b,g,t):
    errors=[]; weights={}; slopes=[]; fluxerr=[]
    for r in [.8,1.,1.25]:
        t1=t;t2=t*r
        vals=[]
        for N in [16,64,256,1024]:
            w=zero_weight(a,b,g,t1,t2,N); E,v=spectrum(a,b,g,t1,t2,N)
            errors.append(max(abs(E),abs(v-w)))
            vals.append(w)
        weights[r]=vals
        if r<1:
            z=1/(1+(a/b)**2*(1+g*g/(t1*t1-t2*t2)))
            assert abs(vals[-1]/z-1)<1e-12
        elif r==1:
            assert abs(vals[-1]*1024/(b*t/(a*g))**2-1)<.05
        else:
            assert vals[-1]<1e-100
        delta=np.geomspace(1e-8,1e-5,30)*t
        E=abs(t1-t2)+delta
        J,S=emission(a,b,g,t1,t2,E)
        slopes.append(np.polyfit(np.log(delta[:15]),np.log(J[:15]),1)[0])
        fluxerr.append(np.max(abs(J-S)/np.maximum(1,abs(S))))
        if r==1:
            target=2*b*b*t/(a*a*g*g)
            assert abs(J[0]/target-1)<1e-7
    assert max(errors)<1e-9 and max(fluxerr)<1e-10
    assert max(abs(np.array(slopes)-[.5,0,.5]))<.002
    return errors,weights,slopes,fluxerr

if __name__=='__main__':
    rng=np.random.default_rng(20261202)
    cases=[(.8,.9,.6,1.)]+[(.8*.9**p,.9*1.1**p,.6,1.) for p in [.5,1,2,3]]+[tuple(rng.uniform([.55,.65,.4,.8],[1.05,1.2,.8,1.25])) for _ in range(12)]
    results=[run(*x) for x in cases]
    print('central',results[0]);print('cases',len(results));print('max eig absolute error',max(max(x[0]) for x in results));print('max flux normalized error',max(max(x[3]) for x in results));print('slopes ranges',[(min(x[2][i] for x in results),max(x[2][i] for x in results)) for i in range(3)]);print('central gapless limiting flux',2*.9**2/(.8*.6)**2);print('gapped residue range',min(x[1][.8][-1] for x in results),max(x[1][.8][-1] for x in results));print('critical N*weight range',min(x[1][1.][-1]*1024 for x in results),max(x[1][1.][-1]*1024 for x in results));print('other gapped finite weight range',min(x[1][1.25][-1] for x in results),max(x[1][1.25][-1] for x in results))
~~~

Physical test: photonic or mechanical coupled resonator array (valid envelope approximation), with alternating independently calibrated coupling rates. Sweep ratio through unity while maintaining common onsite carrier reference. Measure local mode oscillator strength by weak narrowband injection and calibrated local detector, independently detect outward action flux through a matched termination. Finite array zero mode remains at carrier, but local weight transitions constant -> inverse length -> exponential, while gapless infinite-lead outgoing flux stays finite. Finite resolution, losses, end reflection and possible chiral-breaking onsite disorder must be measured; finite array long-time spectrum consists of discrete modes, so continuum flux requires matched escape or infinite-length limit before spectral resolution. No absolute critical energy and no RH-specific spectrum. Known chiral physics, no substantial fundamental discovery or broad falsification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped statements, no lab data and no CI rerun claimed.

RESUME HERE / manager handoff: AS24 fulfills P-M19. Retire finite chiral energy pinning alone as an arithmetic generator. P1 OPEN; no user notification. Next distinct candidate subject to board: off-diagonal disorder preserving chiral symmetry in a gapless one-dimensional chain, test whether zero-mode visibility and return-time statistics jointly develop a robust logarithmic scaling without inserted primes; compare independent disorder with correlated dimer and smooth power-law controls. Do not infer arithmetic from a generic disorder-induced singularity. Avoid overlapping other lanes' dynamic coordinate or scattering assignments.


## AS25 — 2026-12-02 UTC — chiral disorder, matched bond permutations and local return statistics

P1 OPEN. P-M20 BOARD blob 4111064a explicitly assigns off-diagonal disorder with local return observable. Prior AS24 blob f30ffbc5 accepted by manager; its uniform/dimer zero recurrence and distinction between reference energy and escape threshold preserved. Read root AGENTS, Cathedral state/log/protocol, continuity, current CI summary (prior run 46897491716 PASS at 22b13fa, not a replay of AS25), main lane and board. This is independent RH research, not a Cathedral gate calculation. Known random hopping/Dyson singularities are not new discoveries; background: Krishna & Bhatt, https://arxiv.org/abs/2107.08518 and https://arxiv.org/abs/2004.00064; Markovic & Schulz-Baldes https://arxiv.org/abs/2609.28688 (logarithmic transport, preprint). No claim to reproduce their thermodynamic asymptotics.

Hypothesis: chiral symmetry plus disorder might dynamically protect both a reference-energy resonance and a robust logarithmic physical return observable. Test against EXACT same coupling multiset arranged as adjacent equal pairs vs randomly shuffled, independent uniform log bonds and smooth power-law profiles. No primes, golden factors or zeta data supplied. Model is finite path of 2N+1 sites, real symmetric H_{j,j+1}=b_j>0, diagonal zero. Units E0, dimensionless tau=E0 t_phys/hbar; i dpsi/dtau=H psi. Norm and energy conserved, S H S=-H with S alternating signs. Static bounded random positive hopping is an autonomous linear evolution after preparation; no stochastic time-dependent forcing. The physical reference carrier remains arbitrary. Not a claim that the infinite random system is spectrally gapped or that physical signals propagate with strict relativistic support.

Exact finite result: unique zero mode (all positive bonds, recursion starting at left endpoint) has amplitudes psi_{2k}=(-1)^k exp(S_k) psi_0, psi_{2k+1}=0 with S_0=0, S_k=sum_{j=0}^{k-1}(log b_{2j}-log b_{2j+1}). Local zero residue W=1/sum_{k=0}^N exp(2S_k). For M_N=max S_k, 2 M_N <= -log W <= 2 M_N+log(N+1). In adjacent equal-pair control S_k=0 for every k, W=1/(N+1) exactly for ANY positive pair values. Reordering the identical multiset changes S_k and in general W, with no breaking of chiral symmetry or change in mean, variance, histogram, or total bond sum. This is an exact matched control, not an assertion that all other structural properties remain fixed.

For iid log b uniform[-a,a], increments are iid mean zero, variance sigma^2=2a^2/3. Functional CLT and continuous maximum map give (-log W)/sqrt(N) converging in distribution to 2 sigma max_{0<=u<=1} B(u), B standard Brownian motion. The latter maximum is distributed as |N(0,1)| by reflection. Thus typical zero visibility has stretched-exponential finite-size suppression, not a universal inverse-size or logarithmic law. This is a distributional scaling of local zero-mode weight, not time evolution and not an almost-sure asymptotic equivalence. Mean W cannot be inferred from this convergence because rare low maxima dominate; report it separately. For smooth controls b_j=(1+j/32)^(-p), p>=0, sum log ratios gives S_k=(p/2)log k+O(1) as k grows, and W is of order N^(-p-1), demonstrating yet another finite-size scaling. No arithmetic enters any of these exact results.

Physical return test: prepare boundary excitation e_0; return probability R(tau)=|<e_0,exp(-iH tau)e_0>|^2. Eigenweights w_i=|v_i(0)|^2. The exponential observation-time average with independent positive observation time of mean T is
 A(T)=integral_0^infty exp(-tau/T) R(tau) d tau/T = sum_ij w_i w_j/[1+T^2(E_i-E_j)^2].
This is real time, not imaginary-time evolution. Positive hopping irreducible tridiagonal H has simple eigenvalues, so A(infty)=sum_i w_i^2; A(T) decreases monotonically to that plateau. Local low-frequency spectral weight L(T)=sum_{|E_i|<1/T} w_i is separately measurable by spectroscopy; it tends to W for each finite chain, not to the return plateau. In finite samples a pinned zero energy and local return intensity therefore are distinct quantities; the plateau includes ordinary localization of nonzero modes. Formula evaluated via spectral diagonalization, not an independent time-domain integrator. Exponential sampling is a measurement protocol, not intrinsic dissipation or a claim of exact log dynamics.

Executed OPENBLAS_NUM_THREADS=1 python as25.py in local NumPy/SciPy, exit 0. Static ensemble: 4096 each iid, paired and exactly multiset-matched shuffled per N=16,64,256,1024 (49152 recurrence evaluations plus 12 deterministic smooth checks). Dynamics: 24 each iid, paired and matched shuffled plus four deterministic controls at each N=64,256 (152 full tridiagonal eigensolves). Maximum spectral check discrepancy 2.968458812091512e-14 across normalized source spectral weights, first/second source energy moments, zero eigenvalue and independent recurrence residue. Absolute floating-point discrepancy, not interval proof or long-time integration error. Pair permutation equality asserted exactly. Exact bound on -log W checked for all realizations.

Static results (N, median -log W for iid / paired / shuffled, mean W for iid / paired / shuffled):
16: 3.4650393 / 2.8332133 / 3.4552755; .0929590 / .05882353 / .09261239.
64: 6.4910314 / 4.1743873 / 6.4196787; .04243083 / .01538462 / .04267792.
256: 11.3862550 / 5.5490761 / 11.9585664; .01967712 / .00389105 / .02057378.
1024: 23.1235264 / 6.9324479 / 22.4482233; .00850260 / .00097561 / .00980812.
At N=1024 iid 10th/90th quantile of -log W 5.4635992 / 54.1257825; shuffled 5.4814695 / 53.0620596; paired both 6.9324479. For a=.6 asymptotic median coefficient 2 sigma Phi^{-1}(.75) approximately .66086; finite median /sqrt(N) at N=1024 .72261 (finite-size log correction not fitted). Paired control W exact .00097561; smooth p=.5,1,2 W=.000177755734,.0000291194402,.000000661271710. This illustrates sharp changes even within all-positive symmetry-preserving bonds. Mean and median W are very different in disordered cases.

N=256 dynamic ensemble median W / plateau:
iid .0002514191 / .1284658379; paired .0038910506 / .0646337611; same multiset shuffled .00000741036 / .1391838275; smooth p=.5 .0013430791 / .0060540953; p=1 .0004263764 / .0154044766; p=2 .00003689476 / .0359039012; uniform .0038910506 / .0029182879.
Median A(T) at T=1,10,100,1000,10000:
iid .6027947661,.2000958090,.1349804109,.1293616753,.1288020177;
paired .5093842757,.1267443229,.0674900851,.0646877615,.0646343540;
shuffled .5206932782,.2059319711,.1452560720,.1395978975,.1392030414;
uniform .5315423119,.0802467502,.0085011091,.0030027604,.0029191395.
Median L(10000) iid .0002767524; paired .0038910506; shuffled .00000741036; uniform .0038910506. Median at each T is taken separately (not necessarily same realization). At N=64 median A(10000) iid .1500568498, paired .0660250562, shuffled .1454704612, uniform .0115386732. Smooth taper controls have different bandwidths and no histogram matching to iid; the paired/shuffled comparison does have exact matching. No statistical significance or thermodynamic-limit real-time exponent inferred from 24 realizations per dynamic case, and no arbitrary fit of log-law made. The numerical results decisively separate symmetry and histogram from spatial ordering within this model, but are ordinary chiral localization physics. No prime- or zeta-specific observable established.

Executed source:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import logsumexp
from scipy.stats import norm
rng=np.random.default_rng(20261202)
a=.6
Ns=[16,64,256,1024]
Ts=np.array([1,10,100,1000,10000.])

def logw(logb):
    s=np.r_[0,np.cumsum(logb[...,::2]-logb[...,1::2],axis=-1)] if logb.ndim==1 else np.c_[np.zeros(len(logb)),np.cumsum(logb[:,::2]-logb[:,1::2],axis=1)]
    lw=-logsumexp(2*s,axis=-1); m=np.max(s,axis=-1)
    assert np.all(-lw>=2*m-1e-12) and np.all(-lw<=2*m+np.log(s.shape[-1])+1e-12)
    return lw

def smooth(n,p): return -p*np.log1p(np.arange(2*n)/32)

def dyn(logb):
    b=np.exp(logb); n=len(b)+1
    E,V=eigh_tridiagonal(np.zeros(n),b,lapack_driver='stev'); w=V[0]**2
    z=n//2; lw=logw(logb)
    err=max(abs(w.sum()-1),abs(w@E),abs(w@(E*E)-b[0]**2),abs(E[z]),abs(w[z]-np.exp(lw)))
    assert err<1e-8,err
    delta=(E[:,None]-E[None,:])**2; W=w[:,None]*w[None,:]
    plateau=w@w
    ret=np.array([np.sum(W/(1+T*T*delta)) for T in Ts])
    assert np.all(ret>=plateau-1e-12) and np.all(np.diff(ret)<=1e-12)
    mass=np.array([w[abs(E)<1/T].sum() for T in Ts])
    return np.r_[np.exp(lw),plateau,ret,mass],err

def main():
    for n in Ns:
        x=rng.uniform(-a,a,(4096,2*n)); paired=rng.uniform(-a,a,(4096,n)); paired=np.repeat(paired,2,axis=1)
        shuffled=np.array([rng.permutation(row) for row in paired])
        assert np.array_equal(np.sort(shuffled,axis=1),np.sort(paired,axis=1))
        print('static',n,'iid,paired,shuffled logW median/meanW/q10,q90',[(float(np.median(-v)),float(np.mean(np.exp(v))),np.quantile(-v,[.1,.9]).tolist()) for v in map(logw,[x,paired,shuffled])], 'smooth',[(p,float(np.exp(logw(smooth(n,p))))) for p in [.5,1,2]])
    mx=0
    for n in [64,256]:
        D={k:[] for k in ['iid','paired','shuffled','smooth.5','smooth1','smooth2','uniform']}
        for i in range(24):
            p=np.repeat(rng.uniform(-a,a,n),2); s=rng.permutation(p)
            assert np.array_equal(np.sort(p),np.sort(s))
            for k,b in [('iid',rng.uniform(-a,a,2*n)),('paired',p),('shuffled',s)]:
                r,e=dyn(b); D[k].append(r); mx=max(mx,e)
        for k,p in [('smooth.5',.5),('smooth1',1),('smooth2',2),('uniform',0)]:
            r,e=dyn(smooth(n,p)); D[k].append(r); mx=max(mx,e)
        for k,v in D.items():
            print('dyn',n,k,'median',np.median(v,axis=0).tolist(),'mean',np.mean(v,axis=0).tolist())
    print('max spectral check error',mx)
if __name__=='__main__':main()
~~~

Physical test: nearest-neighbor identical-carrier resonator chain, independently calibrate all positive couplings; arrange exact same set in equal pairs and in randomized order; prepare unit action at one end, measure time-resolved return intensity and separately weak-drive source spectral weight near carrier. Compare averaged returns with exponential observation-time sampling and independently measure line areas. Equal-pair W=1/(N+1) versus sample-dependent W under shuffled order; this exact contrast survives any common scaling of couplings (time axis rescales). Require onsite disorder/loss below resolved mode separations; many near-zero modes may be experimentally indistinguishable, finite loss truncates large T. The ideal conservative finite-chain plateau is not an infinite open-system emission law. Results CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model claims, no lab data, no CI rerun claimed.

RESUME HERE / manager handoff: AS25 fulfills P-M20. Retire chiral disorder alone as an arithmetic-spectrum generator. Logarithmic transport in disordered chains is known; finite boundary residue and local return are not evidence of RH law. No user notification. Next distinct candidate only if manager assigns: nonlinearly self-organized reciprocal hopping correlations, test whether matched local coupling statistics but different equilibrium ordering produce a stable physical spectral feature, without externally chosen adjacent pairs. Avoid overlapping threshold lane's material redistribution and manager's moduli selection. P1 OPEN. No protected edits or schedule changes.


## AS26 — 2026-12-02 — self-organized bond order, bulk gap versus boundary visibility

P1 OPEN. BOARD blob 753a93f9 assigns local self-organized hopping correlations with matched reordered statistics; AS25 is manager-accepted (preserved). Read root AGENTS, current state/log/protocol/continuity and lane/board. AS25 showed imposed bond ordering changes local zero weight; AS26 replaces imposed order by reciprocal electron-lattice forces. This is ordinary Peierls/SSH physics, not a novelty claim (background https://arxiv.org/abs/2110.00559 and https://arxiv.org/abs/2407.03046). No Cathedral gate work, no primes, golden ratio or zeta targets inserted.

Hypothesis: spontaneous local bond correlations could produce a protected spectral threshold independent of local coupling histogram and boundary placement. Test an even periodic ring N=4m+2 with N bonds, dimensionless deformation q_j, sum q_j=0, hopping b_j=1+q_j, nearest-neighbor spinless Hamiltonian h_{j,j+1}=-b_j=h_{j+1,j}. Electrons occupy lowest F eigenstates (adiabatic zero-temperature Born-Oppenheimer approximation). Effective mechanical Hamiltonian H=p²/2+U, U=sum_{l<F} e_l(h)+K sum q²/2+g sum q^4/4. Energy units J, q dimensionless (physical displacement divided by coupling scale), time sqrt(M_eff/J) where M_eff is inertia for dimensionless q; K,g dimensionless. Local bond force -dU/dq_j uses electronic projector P onto occupied subspace: dU/dq_j=-2P_{j,j+1}+Kq_j+gq_j³, projected to zero-sum tangent. Conservative reduced dynamics; adiabatic following and instantaneous electronic ground state are assumptions, not a full causal electron-phonon evolution or a mechanism for cooling. Independent equilibria by minimization, no claim of global optimality or trajectory convergence.

Exact restricted curvature at half filling F=N/2: put q_j=(-1)^j d, k=2pi l/(N/2). Bloch energies +/- sqrt(4 cos²(k/2)+4d² sin²(k/2)). Thus U''(0)/N=K-Kc(N), Kc=(4/N) sum sin²(k/2)/(2|cos(k/2)|). Odd cell count excludes exact k=pi. The logarithmic growth of Kc with size is due to the near-Fermi denominators (leading 2/pi log N+O(1), via harmonic sums around k=pi), not a logarithmic energy ladder. Negative curvature gives a genuine unstable direction; positive curvature alone is not a global stability proof. The infinite periodic band gap for d!=0 is 4|d|, while finite ring gap is twice the minimum positive Bloch energy. Changing K,g or occupation changes the selected pattern and gap. At non-half-filling the numerical Fourier maximum occurs at index F, consistent with ordinary 2k_F selection, not arithmetic selection.

For an independent boundary probe, freeze the equilibrium bond multiset and put it on an open chain of N+1 sites. Compare alternating placement, its exact reversal (unitarily equivalent full spectrum), random permutations, and sorted contiguous weak-to-strong domains. This is a static probe on the frozen structure, not a new self-consistent open-chain equilibrium. All positive bonds imply exactly one zero eigenvalue and boundary weight W as in AS25. For exact alternating bonds a<b and M=N/2, W_left=(1-r²)/(1-r^{2(M+1)}), r=a/b; W_right=r^{2M} W_left. Reversal leaves every eigenvalue unchanged but exchanges these residues. Hence even a spontaneously selected bulk gap and pinned zero frequency do not select a unique local oscillator response. Return plateau sum w_i² independently computed from boundary eigensystem. Sorted and shuffled controls preserve histogram exactly; smooth constitutive comparison via quartic elasticity (not a literal smooth power-law spatial taper).

Executed OPENBLAS_NUM_THREADS=1 python as26.py locally, exit 0. Initial trial incorrectly compared finite ring gap to infinite band gap; corrected to finite Bloch formula and reran from identical seed. 75 minimizations (five seeded independent starts per 15 configurations), 9 curvature finite differences, 603 open-chain eigensolves (9 groups of 64 permutations plus alternating, reversed, sorted), 3 symplectic Verlet trajectories (same initial perturbation, refinement). Max stationarity residual 4.4137535148980334e-7; maximum curvature discrepancy 5.970497940488428e-8. No numerical CI replay asserted. No fitted target.

N=30,62,94 Kc=2.04893007,2.51182010,2.77688436. At K=1.2,g=0, half-filled equilibrium |d|=.238756269,.238931243,.238931293, ring gap 1.037750725,.975762461,.964497630, Fourier pi fraction >.99999999999999. At K=1.6, |d|=.117495787,.122090386,.122146977. K=3.5 returns near-uniform (|d|<=1.75e-9); g=2 at K=1.2 gives |d|=.206002758,.206343734,.206344024. At fillings F=9,19,29 the peak index exactly F in all three sizes and pi Fourier fraction <1.2e-13. No special number implied. Spread of converged energies across five starts <=5.84e-12 in these tests.

Matched frozen boundary controls at N=94,K=1.2,g=0: alternating weak-first W=.6226422428542293, reversed W=7.973390657174586e-21, median shuffle W=.005205120826078493, sorted W=.030251158176645084. Corresponding smallest positive energy .4820688131711985,.48206881317119654,.04954902294305684,.06505842195526683; plateaus .3899083450593287,.015624999922878392,.09310126405941219,.02030806178567002. N=30 weak-first/reverse W=.6223620626848059/2.819545055008073e-7; N=62 .6226421433946857/4.716211070194605e-14. N=94 K=1.6 W=.3880102612144859 vs reversed 3.679741825249095e-11 vs median shuffle .012687307904284033; g=2 K=1.2 W=.5671651113984805 vs reversed 4.579881333290627e-18 vs median shuffle .006586884042137321. These are finite ensemble medians, not inference of universal shuffle exponents.

Conservative reduced trajectory N=30,K=1.2,g=0, initial q random amplitude .001, initial p=0; dt=.04,.02,.01: max absolute energy drift 3.548694742860903e-5,8.871407164434686e-6,2.2178759202517995e-6 in units J. At finest resolution |d| at t=4,8,12,16,20,24 is .0005371915747,.0213161636532,.3419625230134,.1156915137851,.00322913195393,.00000373683204523. Max |d|=.3884870379325. Thus autonomous instability grows from random perturbation and recurs instead of relaxing to the minimum: mechanical energy conservation does not by itself imply equilibration. Mean q and p preserved to 1e-12.

Executed code (save as as26.py):
~~~python
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh_tridiagonal
from scipy.special import logsumexp
rng=np.random.default_rng(26120226)

def energy(x,K,g,F):
    n=len(x); i=np.arange(n); j=(i+1)%n
    q=x-x.mean(); b=1+q
    H=np.zeros((n,n)); H[i,j]=H[j,i]=-b
    E,V=np.linalg.eigh(H); P=V[:,:F]; Pedge=np.sum(P[i]*P[j],axis=1)
    u=E[:F].sum()+K*(q@q)/2+g*np.sum(q**4)/4+n*x.mean()**2/2
    G=-2*Pedge+K*q+g*q**3; G=G-G.mean()+x.mean()
    return u,G,E

def obs(b):
    E,V=eigh_tridiagonal(np.zeros(len(b)+1),-b,lapack_driver='stev'); w=V[0]**2
    s=np.r_[0,np.cumsum(np.log(b[::2]/b[1::2]))]; lw=-logsumexp(2*s)
    assert abs(w[len(b)//2]-np.exp(lw))<1e-9
    assert abs(E[len(b)//2])<1e-12 and abs(w.sum()-1)<1e-12
    return np.array([np.exp(lw),E[len(b)//2+1],w@w])

def main():
    maxgrad=0; cases=0; maxfd=0
    for n in [30,62,94]:
        k=2*np.pi*np.arange(n//2)/(n//2); kc=4*np.sum(np.sin(k/2)**2/(2*abs(np.cos(k/2))))/n
        d=(-1.)**np.arange(n); eps=1e-5
        for K in [1.2,1.6,3.5]:
            h=(energy(eps*d,K,0,n//2)[1]-energy(-eps*d,K,0,n//2)[1])@d/(2*eps*n)
            maxfd=max(maxfd,abs(h-(K-kc))); assert abs(h-(K-kc))<1e-6
        for K,g,F in [(1.2,0,n//2),(1.6,0,n//2),(3.5,0,n//2),(1.2,2,n//2),(1.2,0,2*(n//6)-1)]:
            best=None; vals=[]
            for _ in range(5):
                r=minimize(lambda x:energy(x,K,g,F)[:2],rng.normal(0,.03,n),jac=True,method='L-BFGS-B',options={'gtol':1e-10,'ftol':1e-14,'maxiter':2000})
                q=r.x-r.x.mean(); U,G,E=energy(q,K,g,F); err=max(abs(G)); maxgrad=max(maxgrad,err); cases+=1
                assert err<1e-5 and min(1+q)>0
                vals.append(U)
                if best is None or U<best[0]:best=(U,q,E)
            U,q,E=best; b=1+q; spec=abs(np.fft.rfft(q)); peak=np.argmax(spec[1:])+1
            delta=abs(q@d/n); frac=spec[n//2]**2/max(1e-28,np.sum(spec[1:]**2)); gap=E[F]-E[F-1]
            if F==n//2 and K<kc:
                assert frac>.99999 and abs(gap-2*np.min(np.sqrt(4*np.cos(k/2)**2+4*delta**2*np.sin(k/2)**2)))<1e-5
                b=np.roll(b,int(b[0]>b[1])); A=obs(b); B=obs(b[::-1]); null=[]
                for _ in range(64):
                    z=rng.permutation(b); assert np.array_equal(np.sort(z),np.sort(b)); null.append(obs(z))
                smooth=obs(np.sort(b)); r2=(b[0]/b[1])**2; pred=(1-r2)/(1-r2**(n//2+1))
                assert abs(A[0]-pred)<1e-5
                print('match',n,K,g,'W,gap,plateau',A.tolist(),B.tolist(),np.median(null,axis=0).tolist(),smooth.tolist())
            print('eq',n,K,g,F,'kc',round(kc,8),'delta',delta,'gap',gap,'peak',peak,'pi_frac',frac,'energy gain/site',(energy(np.zeros(n),K,g,F)[0]-U)/n,'start spread',max(vals)-min(vals))
    print('optimizations',cases,'max residual',maxgrad,'max curvature err',maxfd)
    n=30; K=1.2; g=0; d=(-1.)**np.arange(n); x=rng.normal(0,1e-3,n); x-=x.mean(); x0=x.copy()
    for dt in [.04,.02,.01]:
        x=x0.copy(); v=np.zeros(n); U,G,_=energy(x,K,g,n//2); total=U; drift=0; maxd=0; rows=[]
        for j in range(round(24/dt)):
            v-=dt*G/2; x+=dt*v; U,G,_=energy(x,K,g,n//2); v-=dt*G/2
            drift=max(drift,abs(U+v@v/2-total)); maxd=max(maxd,abs(x@d/n))
            if (j+1)%round(4/dt)==0: rows.append(abs(x@d/n))
        assert drift<.01 and max(abs(x.mean()),abs(v.mean()))<1e-12
        print('trajectory',dt,'max drift',drift,'dimer at t4..24',rows,'max dimer',maxd)
if __name__=='__main__':main()
~~~

Physical test: ring with tunable electron-lattice coupling, fixed mean bond length, calibrate mechanical stiffness, carrier hopping and particle density independently. Measure initial growth/restoring force of staggered distortion, band gap and distortion Fourier peak while varying filling and stiffness; distinguish quasi-static low-temperature equilibrium from isolated dynamics. Freeze calibrated bonds into odd resonator chain and swap endpoints, measure zero line integrated area and bulk gap separately. Reversal predicts identical eigenfrequencies but exponentially different endpoint line areas in dimer phase. Thermal fluctuations, finite electron relaxation, quantum lattice motion, real atomic displacement inertia rather than independent bond inertia, and loss can change the effective dynamics. No lab data. Exact model relations CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical observations finite only.

RESUME HERE / manager handoff: AS26 fulfills latest BOARD arithmetic spectrum assignment. Retire spontaneous Peierls bond order alone as arithmetic generator; the logarithmic instability susceptibility, energy gap and endpoint spectral response have separate causes and none is RH-specific. No user notification. Next candidate only if board agrees: coupled electronic/lattice finite-frequency response beyond instantaneous ground-state assumption, measure whether genuinely retarded reciprocal feedback changes the selected bulk frequencies or merely shifts the conventional 2k_F feature; avoid duplicating Cone Energy mobile polarizer and Log Time mediator lanes. P1 OPEN. Preserve history and schedules.


## AS27 — 2026-12-02 — finite-rate reciprocal electron-lattice feedback

P1 OPEN. Preflight: AGENTS, state, log, protocol, continuity, BOARD blob 264d7018 and AS26 a5f627a4. Board assigns AS26 finite-frequency feedback; lane last completed AS26 static Peierls, so numbered AS27 here. No Cathedral gate work. Background conventional Peierls/Kohn anomaly https://doi.org/10.1103/PhysRevB.48.4552 ; no novelty claim for ordinary linear response. Hypothesis: independently evolving electron and lattice modes, rather than instantaneous electronic adjustment, might create an autonomous critical spectral selector. No arithmetic labels, zeta amplitudes or golden constants in dynamics.

Model: N=4m+2 periodic sites, odd closed-shell spinless F particles, E(k)=-2J[cos k+t2 cos 2k+t3 cos 3k]. Dimensionless displacement u, bonds J(1+u f_j), real f_j=sqrt(2)cos(Qj) except Q=pi where f_j=(-1)^j; sum f²=N. Elastic energy per site K u²/2 (units J), effective inertia M in units hbar²/J, time hbar/J. Linearize the conservative mixed classical lattice / quantum density evolution i dP/dt=[h,P] around the uniform Fermi projector. For occupied j, empty l, gap D=E_l-E_j>0 in J, bond matrix element V_lj=-fhat_(l-j)(exp(ik_j)+exp(-ik_l)); |V|²=4|fhat|²cos²((k_j+k_l)/2). Electronic particle-hole quadratures can be rescaled into real unit-mass oscillators x with coupling c²=2D|V|²/N (rotate complex phase of V independently). Equations x''+D²x=c u, M u''+K u=sum c x. Exact conserved quadratic energy per site H=(M u'²+K u²+sum(x'²+D²x²))/2-u sum c x. Valid for small perturbations of specified mixed quantum/classical model, not fully quantized phonons.

Exact scoped result: complete square in H to obtain curvature K-chi(0), chi(lambda)=sum c²/(D²+lambda²). Thus if K>=chi(0), quadratic potential is positive semidefinite and no exponentially growing linear eigenmode; equality has a zero mode. If K<chi(0) there is exactly one negative squared frequency in the coupled real sector by Schur complement (inertia), and unique positive growth rate solves M lambda²+K=chi(lambda), strictly increasing LHS and decreasing RHS. Retardation cannot create an instability absent in static stiffness, and necessarily reduces growth relative to instantaneous chi(0), for M>0 and nonzero coupling. Degenerate sine sectors duplicate the cosine result by translation invariance. This does not constrain nonlinear or externally pumped instability. Observable rate and wavevector depend on physical density, dispersion, elastic stiffness and inertia.

For half filling Q=pi, nearest neighbor, continuum at fixed lambda>0: chi(lambda)=(2/pi) integral_0^1 y²/(1+(lambda/4)²-y²)dy=(2/pi)[b atanh(1/b)-1], b=sqrt(1+(lambda/4)²). As lambda goes to zero: chi=(2/pi)[ln(8/lambda)-1]+O(lambda² ln(1/lambda)), whereas finite N static sum diverges only as ln N. Finite growth rate regulates the log susceptibility; not a logarithmic energy ladder. K and M select rate continuously, no independent arithmetic threshold. Random controls are translationally invariant extra hoppings t2 in [-.08,.08], t3 in [-.04,.04], no target fitting; monotonic dispersion preserved since 4|t2|+9|t3|<1. Generic power-law stiffness controls K(Q)=K[1+.6 sin(Q/2)^p] for p=.5,1,2,4 (dimensionless positive Fourier stiffness, may be spatially nonlocal). K=1.2 throughout scan, vary filling, size and M. Independent time integration of linear reciprocal oscillator equations with zero electronic displacement, u=1 as arbitrary linear normalization; not finite-amplitude dynamics. Energy residual normalized to instantaneous absolute sum of energy terms, NOT relative to initial energy under large unstable cancellation.

Executed JavaScript certificate. First attempted run had JS unary exponent syntax error; corrected. Second run flagged overly strict continuum comparison at N=16382 (error 2.497735e-5 at lambda=.05), so increased N to 65534 and used explicit finite-size tolerance 2e-6 (not claiming exact finite sum equality). 18 baseline scans, 72 power-law, 32 random, 18 continuum sums to N=65534, 4 Verlet refinements. No lab/CI claim. Complete code and receipt below.

~~~js
function experiment(){
 const pi=Math.PI,rng=(()=>{let s=26120227;return()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)})();
 function transitions(N,F,m,t2=0,t3=0){
  const k=Array.from({length:N},(_,j)=>2*pi*(j<=N/2?j:j-N)/N), E=k.map(x=>-2*(Math.cos(x)+t2*Math.cos(2*x)+t3*Math.cos(3*x)));
  const occ=new Set(Array.from({length:N},(_,j)=>j).sort((a,b)=>E[a]-E[b]).slice(0,F));
  const shifts=m===N/2?[m]:[m,N-m],w=m===N/2?1:.5,out=[];
  for(const j of occ)for(const d of shifts){const l=(j+d)%N;if(!occ.has(l)){const D=E[l]-E[j];if(!(D>0))throw Error("closed shell");out.push([D,2*D*4*w*Math.cos((k[j]+k[l])/2)**2/N]);}}
  return out;
 }
 const chi=(a,z)=>a.reduce((s,[D,c])=>s+c/(D*D+z*z),0);
 function rate(a,K,M){if(chi(a,0)<=K)return 0;let l=0,h=1;while(chi(a,h)>K+M*h*h)h*=2;for(let j=0;j<55;j++){let z=(l+h)/2;if(chi(a,z)>K+M*z*z)l=z;else h=z;}return (l+h)/2;}
 function scan(N,F,K,M,p=0,t2=0,t3=0){let arr=[];for(let m=1;m<=N/2;m++){let a=transitions(N,F,m,t2,t3),km=K*(1+(p?0.6*Math.sin(pi*m/N)**p:0));arr.push({m,static:chi(a,0)-km,rate:rate(a,km,M)});}let best=arr.reduce((a,b)=>a.rate>=b.rate?a:b),stat=arr.reduce((a,b)=>a.static>=b.static?a:b);return {best:best.m,staticBest:stat.m,rate:best.rate,unstable:arr.filter(x=>x.rate>0).length};}
 const inf=z=>{let b=Math.sqrt(1+(z/4)**2);return 2/pi*(b*Math.atanh(1/b)-1)};
 let continuum=[],maxInf=0;for(let N of [62,254,1022,4094,16382,65534]){let a=transitions(N,N/2,N/2);for(let z of [.05,.2,.8]){let c=chi(a,z),err=Math.abs(c-inf(z));continuum.push({N,z,c,err});if(N===65534)maxInf=Math.max(maxInf,err);} }
 if(maxInf>2e-6)throw Error("continuum "+maxInf);
 let base=[],powers=[],random=[];for(let N of [30,62,94])for(let F of [N/2,2*Math.floor(N/6)-1])for(let M of [.1,1,10]){base.push({N,F,M,...scan(N,F,1.2,M)});for(let p of [.5,1,2,4])powers.push({N,F,M,p,...scan(N,F,1.2,M,p)});}
 for(let i=0;i<32;i++){let t2=.08*(2*rng()-1),t3=.04*(2*rng()-1),N=62,F=i%2?31:19;random.push({t2,t3,F,...scan(N,F,1.2,1,0,t2,t3)});}
 function trajectory(N,F,m,K,M,dt){let a=transitions(N,F,m),D=a.map(x=>x[0]),c=a.map(x=>Math.sqrt(x[1])),x=D.map(()=>0),v=x.slice(),u=1,p=0;
  function force(){let f=-K*u;for(let i=0;i<x.length;i++)f+=c[i]*x[i];return f/M;}
  function energy(){let t=M*p*p/2+K*u*u/2,scale=Math.abs(t);for(let i=0;i<x.length;i++){let e=(v[i]**2+D[i]**2*x[i]**2)/2,w=c[i]*x[i]*u;t+=e-w;scale+=e+Math.abs(w);}return [t,scale];}
  let E=energy()[0],err=0,obs=[];for(let j=0;j<Math.round(40/dt);j++){
   p+=dt*force()/2;for(let i=0;i<x.length;i++)v[i]+=dt*(-(D[i]**2)*x[i]+c[i]*u)/2;
   u+=dt*p;for(let i=0;i<x.length;i++)x[i]+=dt*v[i];
   p+=dt*force()/2;for(let i=0;i<x.length;i++)v[i]+=dt*(-(D[i]**2)*x[i]+c[i]*u)/2;
   let [e,s]=energy();err=Math.max(err,Math.abs(e-E)/Math.max(1,s));if((j+1)%Math.round(20/dt)===0)obs.push(u);
  }return {dt,pred:rate(a,K,M),observed:Math.log(Math.abs(obs[1]/obs[0]))/20,err,obs};}
 let trajectories=[.04,.02,.01,.005].map(dt=>trajectory(62,31,31,1.2,1,dt));
 if(Math.abs(trajectories.at(-1).pred-trajectories.at(-1).observed)>.001||trajectories.at(-1).err>1e-4)throw Error(JSON.stringify(trajectories));
 return {continuum,maxInf,base,powerSummary:{count:powers.length,selectedF:powers.filter(x=>x.best===x.F&&x.unstable).length,stable:powers.filter(x=>!x.unstable).length,shift:powers.filter(x=>x.unstable&&x.best!==x.F)},randomSummary:{count:random.length,selectedF:random.filter(x=>x.best===x.F&&x.unstable).length,min:Math.min(...random.map(x=>x.rate)),max:Math.max(...random.map(x=>x.rate))},trajectories,powers,random};
}
console.log(JSON.stringify(experiment()));
~~~

~~~json
{"continuum":[{"N":62,"z":0.05,"c":2.435040245131607,"err":0.15957325850424953},{"N":62,"z":0.2,"c":1.8279437081284864,"err":0.11281818609801442},{"N":62,"z":0.8,"c":0.8718745534525068,"err":0.007196159406754221},{"N":254,"z":0.05,"c":2.704799429089628,"err":0.11018592545377137},{"N":254,"z":0.2,"c":1.7219495514506158,"err":0.006824029420143818},{"N":254,"z":0.8,"c":0.8650853304134806,"err":0.0004069363677280391},{"N":1022,"z":0.05,"c":2.6013520774706866,"err":0.00673857383483023},{"N":1022,"z":0.2,"c":1.715527634016701,"err":0.00040211198622897015},{"N":1022,"z":0.8,"c":0.8647034633357257,"err":0.00002506928997314528},{"N":4094,"z":0.05,"c":2.5950144317749944,"err":0.000400928139137946},{"N":4094,"z":0.2,"c":1.7151505177001607,"err":0.000024995669688721023},{"N":4094,"z":0.8,"c":0.8646799560335425,"err":0.0000015619877899997192},{"N":16382,"z":0.05,"c":2.5946384809852154,"err":0.000024977349359023293},{"N":16382,"z":0.2,"c":1.71512708287359,"err":0.0000015608431180869076},{"N":16382,"z":0.8,"c":0.8646784915975023,"err":9.755174978920422e-8},{"N":65534,"z":0.05,"c":2.594615064193345,"err":0.0000015605574885668716},{"N":65534,"z":0.2,"c":1.7151256195643607,"err":9.753388874322866e-8},{"N":65534,"z":0.8,"c":0.8646784001416138,"err":6.095861260213553e-9}],"maxInf":0.0000015605574885668716,"base":[{"N":30,"F":15,"M":0.1,"best":15,"staticBest":15,"rate":0.5059018780687083,"unstable":1},{"N":30,"F":15,"M":1,"best":15,"staticBest":15,"rate":0.4145866994591484,"unstable":1},{"N":30,"F":15,"M":10,"best":15,"staticBest":15,"rate":0.23148461636019751,"unstable":1},{"N":30,"F":9,"M":0.1,"best":9,"staticBest":9,"rate":0.10257280906939027,"unstable":1},{"N":30,"F":9,"M":1,"best":9,"staticBest":9,"rate":0.09583423523905425,"unstable":1},{"N":30,"F":9,"M":10,"best":9,"staticBest":9,"rate":0.06436236197677685,"unstable":1},{"N":62,"F":31,"M":0.1,"best":31,"staticBest":31,"rate":0.4594932352287857,"unstable":3},{"N":62,"F":31,"M":1,"best":31,"staticBest":31,"rate":0.3827265494274753,"unstable":3},{"N":62,"F":31,"M":10,"best":31,"staticBest":31,"rate":0.22925471755333837,"unstable":3},{"N":62,"F":19,"M":0.1,"best":19,"staticBest":19,"rate":0.13582321112348633,"unstable":1},{"N":62,"F":19,"M":1,"best":19,"staticBest":19,"rate":0.1308889126089201,"unstable":1},{"N":62,"F":19,"M":10,"best":19,"staticBest":19,"rate":0.10316168144729214,"unstable":1},{"N":94,"F":47,"M":0.1,"best":47,"staticBest":47,"rate":0.4493290083088872,"unstable":4},{"N":94,"F":47,"M":1,"best":47,"staticBest":47,"rate":0.37344767455037853,"unstable":4},{"N":94,"F":47,"M":10,"best":47,"staticBest":47,"rate":0.22277595608198403,"unstable":4},{"N":94,"F":29,"M":0.1,"best":29,"staticBest":29,"rate":0.12757160053203975,"unstable":1},{"N":94,"F":29,"M":1,"best":29,"staticBest":29,"rate":0.12383907973074,"unstable":1},{"N":94,"F":29,"M":10,"best":29,"staticBest":29,"rate":0.10188085020756825,"unstable":1}],"powerSummary":{"count":72,"selectedF":45,"stable":27,"shift":[]},"randomSummary":{"count":32,"selectedF":32,"min":0.09983633053676956,"max":0.40057829912159826},"trajectories":[{"dt":0.04,"pred":0.3827265494274753,"observed":0.38277690900103145,"err":0.0006153356593860933,"obs":[310.2259389537117,655293.8548451338]},{"dt":0.02,"pred":0.3827265494274753,"observed":0.38277995497872047,"err":0.00015407630092358586,"obs":[310.24182306459437,655367.3305063458]},{"dt":0.01,"pred":0.3827265494274753,"observed":0.3827807164360664,"err":0.000038515767174647045,"obs":[310.2457946676774,655385.7011698945]},{"dt":0.005,"pred":0.3827265494274753,"observed":0.3827809067979656,"err":0.000009628734944380084,"obs":[310.2467876051517,655390.2939450488]}],"powers":[{"N":30,"F":15,"M":0.1,"p":0.5,"best":15,"staticBest":15,"rate":0.13620755000447754,"unstable":1},{"N":30,"F":15,"M":0.1,"p":1,"best":15,"staticBest":15,"rate":0.13620755000447754,"unstable":1},{"N":30,"F":15,"M":0.1,"p":2,"best":15,"staticBest":15,"rate":0.13620755000447754,"unstable":1},{"N":30,"F":15,"M":0.1,"p":4,"best":15,"staticBest":15,"rate":0.13620755000447754,"unstable":1},{"N":30,"F":15,"M":1,"p":0.5,"best":15,"staticBest":15,"rate":0.12752439454682624,"unstable":1},{"N":30,"F":15,"M":1,"p":1,"best":15,"staticBest":15,"rate":0.12752439454682624,"unstable":1},{"N":30,"F":15,"M":1,"p":2,"best":15,"staticBest":15,"rate":0.12752439454682624,"unstable":1},{"N":30,"F":15,"M":1,"p":4,"best":15,"staticBest":15,"rate":0.12752439454682624,"unstable":1},{"N":30,"F":15,"M":10,"p":0.5,"best":15,"staticBest":15,"rate":0.08645869048756079,"unstable":1},{"N":30,"F":15,"M":10,"p":1,"best":15,"staticBest":15,"rate":0.08645869048756079,"unstable":1},{"N":30,"F":15,"M":10,"p":2,"best":15,"staticBest":15,"rate":0.08645869048756079,"unstable":1},{"N":30,"F":15,"M":10,"p":4,"best":15,"staticBest":15,"rate":0.08645869048756079,"unstable":1},{"N":30,"F":9,"M":0.1,"p":0.5,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":0.1,"p":1,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":0.1,"p":2,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":0.1,"p":4,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":1,"p":0.5,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":1,"p":1,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":1,"p":2,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":1,"p":4,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":10,"p":0.5,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":10,"p":1,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":10,"p":2,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":30,"F":9,"M":10,"p":4,"best":1,"staticBest":9,"rate":0,"unstable":0},{"N":62,"F":31,"M":0.1,"p":0.5,"best":31,"staticBest":31,"rate":0.1753801893802026,"unstable":1},{"N":62,"F":31,"M":0.1,"p":1,"best":31,"staticBest":31,"rate":0.1753801893802026,"unstable":1},{"N":62,"F":31,"M":0.1,"p":2,"best":31,"staticBest":31,"rate":0.1753801893802026,"unstable":1},{"N":62,"F":31,"M":0.1,"p":4,"best":31,"staticBest":31,"rate":0.1753801893802026,"unstable":1},{"N":62,"F":31,"M":1,"p":0.5,"best":31,"staticBest":31,"rate":0.16909801320713747,"unstable":1},{"N":62,"F":31,"M":1,"p":1,"best":31,"staticBest":31,"rate":0.16909801320713747,"unstable":1},{"N":62,"F":31,"M":1,"p":2,"best":31,"staticBest":31,"rate":0.16909801320713747,"unstable":1},{"N":62,"F":31,"M":1,"p":4,"best":31,"staticBest":31,"rate":0.16909801320713747,"unstable":1},{"N":62,"F":31,"M":10,"p":0.5,"best":31,"staticBest":31,"rate":0.13384911651176923,"unstable":1},{"N":62,"F":31,"M":10,"p":1,"best":31,"staticBest":31,"rate":0.13384911651176923,"unstable":1},{"N":62,"F":31,"M":10,"p":2,"best":31,"staticBest":31,"rate":0.13384911651176923,"unstable":1},{"N":62,"F":31,"M":10,"p":4,"best":31,"staticBest":31,"rate":0.13384911651176923,"unstable":1},{"N":62,"F":19,"M":0.1,"p":0.5,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":0.1,"p":1,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":0.1,"p":2,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":0.1,"p":4,"best":19,"staticBest":19,"rate":0.01771307269502133,"unstable":1},{"N":62,"F":19,"M":1,"p":0.5,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":1,"p":1,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":1,"p":2,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":1,"p":4,"best":19,"staticBest":19,"rate":0.017443270392586682,"unstable":1},{"N":62,"F":19,"M":10,"p":0.5,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":10,"p":1,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":10,"p":2,"best":1,"staticBest":19,"rate":0,"unstable":0},{"N":62,"F":19,"M":10,"p":4,"best":19,"staticBest":19,"rate":0.015289839652588524,"unstable":1},{"N":94,"F":47,"M":0.1,"p":0.5,"best":47,"staticBest":47,"rate":0.16479783568459688,"unstable":1},{"N":94,"F":47,"M":0.1,"p":1,"best":47,"staticBest":47,"rate":0.16479783568459688,"unstable":1},{"N":94,"F":47,"M":0.1,"p":2,"best":47,"staticBest":47,"rate":0.16479783568459688,"unstable":1},{"N":94,"F":47,"M":0.1,"p":4,"best":47,"staticBest":47,"rate":0.16479783568459688,"unstable":1},{"N":94,"F":47,"M":1,"p":0.5,"best":47,"staticBest":47,"rate":0.15993238243646835,"unstable":1},{"N":94,"F":47,"M":1,"p":1,"best":47,"staticBest":47,"rate":0.15993238243646835,"unstable":1},{"N":94,"F":47,"M":1,"p":2,"best":47,"staticBest":47,"rate":0.15993238243646835,"unstable":1},{"N":94,"F":47,"M":1,"p":4,"best":47,"staticBest":47,"rate":0.15993238243646835,"unstable":1},{"N":94,"F":47,"M":10,"p":0.5,"best":47,"staticBest":47,"rate":0.13157031868467817,"unstable":1},{"N":94,"F":47,"M":10,"p":1,"best":47,"staticBest":47,"rate":0.13157031868467817,"unstable":1},{"N":94,"F":47,"M":10,"p":2,"best":47,"staticBest":47,"rate":0.13157031868467817,"unstable":1},{"N":94,"F":47,"M":10,"p":4,"best":47,"staticBest":47,"rate":0.13157031868467817,"unstable":1},{"N":94,"F":29,"M":0.1,"p":0.5,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":0.1,"p":1,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":0.1,"p":2,"best":29,"staticBest":29,"rate":0.0041381243507409154,"unstable":1},{"N":94,"F":29,"M":0.1,"p":4,"best":29,"staticBest":29,"rate":0.053789613190494315,"unstable":1},{"N":94,"F":29,"M":1,"p":0.5,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":1,"p":1,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":1,"p":2,"best":29,"staticBest":29,"rate":0.004110479029937622,"unstable":1},{"N":94,"F":29,"M":1,"p":4,"best":29,"staticBest":29,"rate":0.05325723278856277,"unstable":1},{"N":94,"F":29,"M":10,"p":0.5,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":10,"p":1,"best":1,"staticBest":29,"rate":0,"unstable":0},{"N":94,"F":29,"M":10,"p":2,"best":29,"staticBest":29,"rate":0.003861445837418695,"unstable":1},{"N":94,"F":29,"M":10,"p":4,"best":29,"staticBest":29,"rate":0.048804290391097585,"unstable":1}],"random":[{"t2":-0.04904976703226566,"t3":-0.022849253173917533,"F":19,"best":19,"staticBest":19,"rate":0.15682753500872182,"unstable":2},{"t2":-0.028507754504680634,"t3":0.003851986061781645,"F":31,"best":31,"staticBest":31,"rate":0.384508990636633,"unstable":3},{"t2":-0.028030150160193446,"t3":-0.02396226016804576,"F":19,"best":19,"staticBest":19,"rate":0.14780627341906943,"unstable":1},{"t2":-0.004441557079553605,"t3":0.03748651584610343,"F":31,"best":31,"staticBest":31,"rate":0.3997960306908779,"unstable":3},{"t2":-0.0366516537219286,"t3":-0.018070308770984412,"F":19,"best":19,"staticBest":19,"rate":0.15073014513945865,"unstable":1},{"t2":0.03635683000087738,"t3":-0.03488595696166158,"F":31,"best":31,"staticBest":31,"rate":0.3663918185433658,"unstable":2},{"t2":0.06274765618145466,"t3":-0.01991184426471591,"F":19,"best":19,"staticBest":19,"rate":0.09983633053676956,"unstable":1},{"t2":0.03262142315506935,"t3":0.006074033733457327,"F":31,"best":31,"staticBest":31,"rate":0.3855348280351204,"unstable":3},{"t2":-0.00022875823080539703,"t3":0.031988372150808575,"F":19,"best":19,"staticBest":19,"rate":0.1253519742555419,"unstable":1},{"t2":0.048079524934291844,"t3":0.004506063889712095,"F":31,"best":31,"staticBest":31,"rate":0.3848111400566422,"unstable":3},{"t2":-0.010237078294157983,"t3":0.002511646170169115,"F":19,"best":19,"staticBest":19,"rate":0.13542852019691132,"unstable":1},{"t2":-0.006546322852373124,"t3":-0.00013748535886406898,"F":31,"best":31,"staticBest":31,"rate":0.3826628374852723,"unstable":3},{"t2":-0.057863050773739814,"t3":-0.028409141805022957,"F":19,"best":19,"staticBest":19,"rate":0.16139956438765646,"unstable":2},{"t2":-0.055755136013031004,"t3":-0.010000607389956713,"F":31,"best":31,"staticBest":31,"rate":0.37807678560657,"unstable":3},{"t2":-0.004260659739375115,"t3":0.03155909614637494,"F":19,"best":19,"staticBest":19,"rate":0.12749415423626603,"unstable":1},{"t2":-0.07320303484797477,"t3":0.03809527521952987,"F":31,"best":31,"staticBest":31,"rate":0.4000668341737217,"unstable":3},{"t2":-0.0062595484405756,"t3":0.03145141327753663,"F":19,"best":19,"staticBest":19,"rate":0.12852485746659303,"unstable":1},{"t2":0.005142458975315094,"t3":-0.025351618994027377,"F":31,"best":31,"staticBest":31,"rate":0.370886054839777,"unstable":2},{"t2":0.030558808818459512,"t3":0.009509710986167192,"F":19,"best":19,"staticBest":19,"rate":0.11297763174850271,"unstable":1},{"t2":-0.05887062445282936,"t3":-0.034198235068470244,"F":31,"best":31,"staticBest":31,"rate":0.36671666897011346,"unstable":2},{"t2":-0.07668381519615651,"t3":-0.004859253372997046,"F":19,"best":19,"staticBest":19,"rate":0.16607520071712467,"unstable":2},{"t2":-0.01967050015926361,"t3":0.03924663869664073,"F":31,"best":31,"staticBest":31,"rate":0.40057829912159826,"unstable":3},{"t2":-0.019676072522997856,"t3":-0.038422733675688506,"F":19,"best":19,"staticBest":19,"rate":0.14628973585962285,"unstable":1},{"t2":0.036227824836969375,"t3":0.038953816052526236,"F":31,"best":31,"staticBest":31,"rate":0.40044830916694296,"unstable":3},{"t2":0.039100538119673726,"t3":0.010492262784391642,"F":19,"best":19,"staticBest":19,"rate":0.10776961944648415,"unstable":1},{"t2":0.02519325464963913,"t3":-0.02001671688631177,"F":31,"best":31,"staticBest":31,"rate":0.37339168834877323,"unstable":2},{"t2":0.026420499458909036,"t3":0.009816358108073473,"F":19,"best":19,"staticBest":19,"rate":0.1152555818327826,"unstable":1},{"t2":-0.015269442349672318,"t3":-0.005378106329590082,"F":31,"best":31,"staticBest":31,"rate":0.3802297716833791,"unstable":3},{"t2":0.052894353792071344,"t3":0.006008311603218317,"F":19,"best":19,"staticBest":19,"rate":0.10016584329818186,"unstable":1},{"t2":-0.07248643040657043,"t3":-0.03890081049874425,"F":31,"best":31,"staticBest":31,"rate":0.36449331025877885,"unstable":2},{"t2":0.014580031111836434,"t3":0.03202865259721875,"F":19,"best":19,"staticBest":19,"rate":0.11745059405237675,"unstable":1},{"t2":0.0636996467411518,"t3":-0.03386865431442857,"F":31,"best":31,"staticBest":31,"rate":0.3668723120364876,"unstable":2}]}
~~~

Physical prediction: prepare a closed-shell low-temperature conducting ring, measure independently calibrated hopping dispersion and elastic stiffness, use weak bond-modulation drive to measure electronic susceptibility vs frequency and subsequently quench stiffness just below threshold. At fixed K and filling, increase mechanical inertia: growth slows without changing the static threshold in this model. Measure short-time exponential rate before nonlinear saturation and independently monitor the spatial Fourier mode, electronic occupation and energy budget. Finite temperature, phonon quantization, electron relaxation, open boundaries and nonlinear saturation can change this result. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for linearized exact model, no evidence of RH-specific physical law. No user notification. Manager handoff: AS27 completes requested finite-frequency test; retire this linear Peierls feedback as autonomous arithmetic selector, not the broader hypothesis. Next only with board agreement: nonlinear coupled electron-lattice quench and conserved energy redistribution with independently calibrated lattice stiffness, test whether secondary frequencies carry a new structural invariant rather than conventional harmonics; avoid repeating AS26 or other lanes. Preserve schedules and prior records.


## AS28 — 2026-12-02 UTC — nonlinear reciprocal electron-lattice quench and translation-protected secondary modes

P1 OPEN. Preflight: AGENTS 8db0201d, state c5e6349c, log c0004434, protocol ca67d897, continuity 61459cf, board P-M23 dc0758a7, AS27 c95e3e46. Latest Cathedral CI summary f56634d5 (run 46929341407, PASS before this note, not a test of this note). P-M23 assigns nonlinear electron-lattice quench at fixed filling and secondary spectral energy. AS27 found ordinary linear Peierls feedback, not arithmetic selection. Current work is finite-amplitude, not another linear response calculation. No protected or Cathedral gate files or schedules changed.

Hypothesis: nonlinear reciprocal energy transfer could independently generate a new arithmetic-like spectral support or invariant. Use a periodic N=30 site spinless noninteracting electron band coupled to N classical bond extensions u_j and their conjugate momenta p_j with fixed total extension and total momentum zero. Time hbar/J, energy J; u is dimensionless bond-hopping modulation and M is dimensionless effective inertia. h(u)=h0-sum_j u_j (|j><j+1|+h.c.); h0 dispersion -2(cos k+t2 cos 2k+t3 cos 3k). Hamiltonian H=Tr(hP)+sum p_j²/(2M)+u^T A u/2+beta sum u_j^4/4 with P the spinless rank-F one-body projector. A positive circulant stiffness has Fourier eigenvalues K or K[1+.6 |sin(k/2)|^power]. Mixed quantum/classical dynamics i Pdot=[h,P], udot=p/M, pdot=Pi[2 Re P_(j+1,j)-Au-beta u³] where Pi removes uniform component. Fixed filling, no reservoir or prescribed time-varying clock after preparation. Norm, projector rank and H conserved exactly in continuous time: Tr(h Pdot)=0, Tr(hdot P) cancels electronic force work, elastic and kinetic changes cancel because p lies in range Pi. The quadratic spectral energy (kinetic plus harmonic stiffness) is an observable, NOT the full conserved energy, since quartic energy and electron energy are separate. Fermi projector prepared at uniform chain; stiffness K=.65 after preparation, M=1, beta=2, seed displacement .001 cos(2pi m j/N) at t=0 unless stated. This is a model quench, not a claimed experimentally calibrated material.

Exact scope: for g=gcd(m,N), d=N/g, the initial pure m seed is invariant under shift by d sites, as is the uniform closed-shell P. Hamiltonian vector field is equivariant under simultaneous shifts of u,p and conjugation of P by the site-shift unitary. Uniqueness of finite smooth ODE solutions then preserves this symmetry. A positive quartic/elastic potential and bounded electronic rank imply no finite-time blowup (negative electronic term grows at most linearly with ||u||). Fourier support of u,p consequently lies in indices divisible by g. Nonlinear dynamics may populate these allowed harmonics, not necessarily all of them. For half filling with m=N/2, only the staggered mode is allowed, since the uniform mode is constrained out. This invariant is ordinary translation symmetry of the prepared state, not multiplicative prime factorization; it applies equally to all seeds and translation-invariant random hopping controls. Exact symmetry need not be stable against perturbations, nor does it select m by itself. The result is not a statement about temporal resonances or the zeta zero spectrum.

Executed 31 local Python/SciPy trajectories T=60, sampled every .2. Strang splitting: half drift u at fixed p; full frozen-u electronic unitary with exact time-integrated electronic force and fixed-u elastic kick; half drift. Fixed-u kick is exact for its split Hamiltonian: diagonalize h=V diag(e)V^T and integrate density matrix in eigenbasis with sinc of half energy gap times step. No external damping. Final assertions on projector and per-site absolute energy error passed. A first version of the certificate overconstrained numerical leakage for off-target pure seeds; it failed at m=5 where the exact sector had very small energy and roundoff/unstable amplification can contaminate a relative fraction. Do not suppress this result; corrected assertion covers only the physically seeded m=F cases and reports all off-target leakage. Exact equivariance statement is independent of numerical tolerance. No CI or laboratory replication.

Results, time-integrated quadratic spectral energy fractions on t in [30,60], denominator all lattice Fourier energy in that interval:
- m=F=5,7,9,15: secondary allowed fractions .09851875,.57290012,.17323914,1.36e-29 respectively. Outside symmetry fraction <=1.30e-19 (g=1 makes outside empty). Peak late-time mode m in all four.
- F=m=9, steps .04,.02,.01: secondary .1732391365,.1732387508,.1732386541; max absolute H error per site 4.24145e-7,1.06065e-7,2.65182e-8; electronic energy peak-to-peak per site .03751156,.03751390,.03751448, lattice total energy ranges .03751127,.03751383,.03751446. Approximate second-order convergence of energy error, no rigorous time-discretization error bound.
- Four stiffness powers .5,1,2,4: secondary .00500776,.01198145,.01867996,.06040965. beta=0,.5,5 controls: .04288163,.02580389,.11076895. Eight random t2,t3 controls: secondary .07252777 to .17604852, allowed support retained.
- Symmetry-breaking noise RMS parameter 1e-8,1e-5,1e-3 at F=m=9: outside fractions 1.65585e-12,1.65072e-6,.01046514; first two approximately quadratic in seed amplitude, not an all-time law.
- Same filling F=9 but alternative pure m=5,7,8,10: strongest late modes 10,9,8,10. Outside fractions 1.97370e-6,0,2.44620e-14,7.80245e-11. For m=5 absolute electronic energy transfer range only 9.45057e-7 per site; relative outside fraction not evidence against exact symmetry. For m=7 no sector restriction, m=9 wins; for m=8 or 10, sector excludes m=9. This demonstrates preparation dependence, not universal mode selection. Three unbiased broadband noise-only preparations, F=9, seeds 12/13/14, all selected strongest late mode 9 but outside-g=3 fractions .12338848,.06274352,.12792060; this is ordinary filling-linked instability followed by imperfect nonlinear selection. The exact g=3 invariant does not apply to these preparations.
- Max across 31 runs: absolute energy error per site 1.21419e-5 (half filling, dt=.04), projector/trace residual max 1.57240e-11. These are not relative conservation errors. Positive total elastic energy varies substantially, compensated by electronic energy. No prime labels or zeta amplitudes in evolution, no arithmetic-specific signal.

Reproduce: save as as28.py and run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as28.py. Actual executed final source:

~~~python
import numpy as np
import json
from scipy.linalg import eigh

def run(F=9,N=30,K=.65,M=1.,beta=2.,power=0.,t2=0.,t3=0.,noise=0.,dt=.04,T=60.,seed=12,m=None,amp=1e-3):
    j=np.arange(N); jp=(j+1)%N; k=2*np.pi*j/N
    U=np.exp(1j*j[:,None]*k[None,:])/np.sqrt(N)
    e=-2*(np.cos(k)+t2*np.cos(2*k)+t3*np.cos(3*k)); occ=U[:,np.argsort(e)[:F]]; P=occ@occ.conj().T
    h0=(U*e)@U.conj().T; h0=h0.real
    stiffness=K*(1+(.6*np.abs(np.sin(k/2))**power if power else 0))
    m=F if m is None else m; g=np.gcd(N,m); d=N//g; rng=np.random.default_rng(seed)
    u=amp*np.cos(k[m]*j)+noise*rng.normal(size=N); u-=u.mean(); p=np.zeros(N)
    def Ku(u):return np.fft.ifft(stiffness*np.fft.fft(u)).real
    def h(u):
        H=h0.copy(); H[j,jp]-=u; H[jp,j]-=u; return H
    def energy(u,p,P):return np.sum(h(u)*P.T).real+np.dot(p,p)/(2*M)+np.dot(u,Ku(u))/2+beta*np.sum(u**4)/4
    E0=energy(u,p,P); err=0; proj=0; times=[]; prim=[]; sec=[]; leak=[]; electronic=[]; lattice=[]; mode_sum=np.zeros(N); band=np.arange(N)%g==0; primary=(j==m)|(j==N-m)
    for step in range(round(T/dt)):
        u+=dt*p/(2*M)
        ev,V=eigh(h(u),check_finite=False); A=V.T@P@V; diff=ev[:,None]-ev[None,:]; z=diff*dt/2
        integ=V@(A*(dt*np.exp(-1j*z)*np.sinc(z/np.pi)))@V.T
        P=V@(A*np.exp(-2j*z))@V.T
        impulse=2*integ[jp,j].real-dt*(Ku(u)+beta*u**3); p+=impulse-impulse.mean()
        u+=dt*p/(2*M)
        if (step+1)%round(.2/dt)==0:
            energy_now=energy(u,p,P); err=max(err,abs(energy_now-E0)/N)
            proj=max(proj,np.linalg.norm(P@P-P),abs(np.trace(P)-F))
            uh=np.fft.fft(u)/N; ph=np.fft.fft(p)/N; w=(stiffness*abs(uh)**2+abs(ph)**2/M)/2
            if (step+1)*dt>=T*.5: mode_sum+=w
            times.append((step+1)*dt);prim.append(w[primary].sum());sec.append(w[band&~primary].sum());leak.append(w[~band].sum()); electronic.append(np.sum(h(u)*P.T).real/N);lattice.append((np.dot(p,p)/(2*M)+np.dot(u,Ku(u))/2+beta*np.sum(u**4)/4)/N)
    times=np.array(times); prim=np.array(prim);sec=np.array(sec);leak=np.array(leak);late=times>=T*.5
    return dict(F=F,N=N,m=m,amp=amp,best=int(np.argmax(mode_sum[:N//2+1])),K=K,M=M,beta=beta,power=power,t2=t2,t3=t3,noise=noise,dt=dt,g=int(g),period=int(d),err=float(err),proj=float(proj),primary_max=float(prim.max()),secondary_fraction=float(sec[late].sum()/np.sum((prim+sec+leak)[late])),outside_fraction=float(leak[late].sum()/np.sum((prim+sec+leak)[late])),electron_range=float(np.ptp(electronic)),lattice_range=float(np.ptp(lattice)))

if __name__=='__main__':
    cases=[dict(F=f) for f in [5,7,9,15]]+[dict(F=9,dt=h) for h in [.02,.01]]+[dict(F=9,power=p) for p in [.5,1,2,4]]+[dict(F=9,beta=b) for b in [0.,.5,5.]]+[dict(F=9,noise=s) for s in [1e-8,1e-5,1e-3]]
    rng=np.random.default_rng(26120228)
    cases += [dict(F=9,t2=float(rng.uniform(-.08,.08)),t3=float(rng.uniform(-.04,.04))) for _ in range(8)]
    cases += [dict(F=9,m=m) for m in [5,7,8,10]]+[dict(F=9,amp=0.,noise=1e-3,seed=s) for s in [12,13,14]]
    for c in cases:
        r=run(**c); assert r["proj"]<1e-8 and r["err"]<2e-5
        if r["noise"]==0 and r["m"]==r["F"]: assert r["outside_fraction"]<1e-12
        print(json.dumps(r),flush=True)
~~~

Physical prediction: in a closed finite electron-lattice ring with fixed total length, prepare a spatially periodic weak bond deformation, quench effective stiffness below the measured instability and resolve lattice momentum occupation while monitoring electronic and lattice energy. With pure period-d preparation, no forbidden momentum sector can appear in deterministic equivariant dynamics. Controlled weak symmetry breaking allows leakage; at F=9,N=30 the finite-time simulated allowed secondary fraction is .17324 but broadband perturbations give 6–13% outside support. Compare same filling with different seed periods and same period with varying stiffness. This distinguishes translation-symmetry memory from intrinsic arithmetic selection. Real electron interactions, finite temperature, quantum phonons, dissipation, disorder, nonuniform ring, finite observation time and model parameters limit translation to apparatus. No test of the prime counting law or zeta zeros claimed; only spatial Fourier mode support was measured, not frequency ladder. No literature-priority claim for standard equivariance.

RESUME HERE / manager handoff: AS28 fulfills P-M23 assignment. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conservation and prepared symmetry invariant of specified finite Hamiltonian; numerical results local only. Retire linear and nonlinear electron-lattice branch as autonomous arithmetic selector within tested models; no need for further stiffness sweeps. P1 OPEN. Next distinct candidate subject to manager board: independently generated localized nonlinear excitation with a directly measured collision/return spectrum and matched integrable versus nonintegrable controls; avoid existing vortex, cusp, cone and thermal lanes. No substantial discovery or decisive broad falsification warrants user notification. Preserve schedules and all earlier records.


## AS29 — 2026-12-02 UTC — autonomous Toda pulse collisions, logarithmic displacement and isospectral memory

P1 OPEN. Manager board P-M24 (ed4c34b1) assigns localized nonlinear excitation collision/return spectrum with matched integrable/nonintegrable controls; AS28 (4a61207c) retired electron-lattice selection. Preflight AGENTS 8db0201d, continuity 61459cf, state c5e6349c, log c0004434, protocol ca67d897, current Cathedral summary 2509882d (run 46937203133 PASS, not a test of AS29). No Cathedral gates/queue/registry or peer files changed; independent RH physics lane only. Related standard prior work: M. Toda, Problems in Nonlinear Dynamics, Rocky Mountain J Math 8 (1978), equations (12)–(18), doi:10.1216/RMJ-1978-8-1-197, https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-8/issue-1-2/Problems-in-nonlinear-dynamics/10.1216/RMJ-1978-8-1-197.full ; H. Flaschka, On the Toda Lattice II (1974), https://doi.org/10.1143/PTP.51.703. These standard soliton and Lax laws are not original research claims. New local project test: discriminate nonlinear logarithmic displacement, isospectral memory and observable time spectrum under matched controls, without putting prime labels or zeta modes into evolution.

Hypothesis: autonomous elastic collision of stable localized excitations could generate an invariant logarithmic spectral structure not imposed in the preparation. Use N-site nearest-neighbor classical chain of mass m, displacement scale l, harmonic stiffness K0, energy K0*l², time sqrt(m/K0), dimensionless displacement q and conjugate scaled p. Dimensionless Hamiltonian H=sum_j [p_j²/2+V_j(r_j)], r_j=q_(j+1)-q_j; allow fixed twist q_(j+N)-q_j=sum r_j, periodic r,p. Equations rdot_j=p_(j+1)-p_j; pdot_j=V'_j(r_j)-V'_(j-1)(r_(j-1)). H, total p, total r conserved by telescoping sums and cancellation of force work. Test V_T=exp(-r)+r-1 against V_F=r²/2-r³/6+r⁴/24 (matches through fourth order), K_j V_F with independent K_j uniform on [.88,1.12], and V_p=r²/2+.5|r|^p/p for p=3,4,6. All time independent and bounded below. Random stiffness modifies local harmonic speed; no claim these controls have rigorously established mathematical nonintegrability. Same initial r,p across matched cases, not exactly same energy because potentials differ.

Exact physical mechanism: Toda tau ansatz q_j=log(tau_(j-1)/tau_j). The bilinear identity tau*tau_tt-tau_t²=tau_(j-1)tau_(j+1)-tau² implies equations by substitution. Single tau=1+exp(eta), eta=2k(j-x)-omega*t, omega=2 sigma sinh(k), sigma=+/-1, k>0. Substitution gives e^-r-1=sinh²(k) sech²(k(j-x)-omega*t/2). Speed sigma*sinh(k)/k in sites per time unit, free continuous k. For two pulses tau=1+exp(eta1)+exp(eta2)+A exp(eta1+eta2); equating exp(eta1+eta2) coefficients gives A=[4 sinh²(k1-k2)-(omega1-omega2)²]/[(omega1+omega2)²-4 sinh²(k1+k2)]. Other mixed terms reduce to the individual dispersion relations. For opposite directions this simplifies to A=[cosh((k1-k2)/2)/cosh((k1+k2)/2)]². Far before and after encounter, factoring dominant exponent shifts the pulse center by Delta x_right=-log(A)/(2k1), Delta x_left=log(A)/(2k2). This is an independently generated logarithm in an actual collision observable, but it is a smooth function of amplitudes, not log integers selected by dynamics. Head-on pulses with fixed k1 and freely varied k2 have continuously varying shifts; log A does not define a discrete spectral ladder. Infinite-line exact formula, finite ring test uses well-separated pulses and stops before second encounter, not an exact periodic two-soliton formula.

Exact isospectral result at finite periodic N>=5: a_j=.5 exp(-r_j/2), b_j=-p_j/2. Define symmetric L with diagonal b and periodic neighboring off-diagonal a, and skew B with B_(j,j+1)=a_j, B_(j+1,j)=-a_j (wrap orientation included). Direct substitution yields adot_j=a_j(b_(j+1)-b_j), bdot_j=2(a_j²-a_(j-1)²); hence Ldot=[B,L], including cancellation of second-neighbor entries. Orthogonal evolution of L preserves every eigenvalue exactly. This is an auxiliary reconstructed Lax spectrum, not the temporal Fourier frequencies of measured strain. No arithmetic spectrum is selected: L(0) depends continuously on preparation; e.g. constant r=R, p=P gives eigenvalues -P/2+exp(-R/2)cos(2pi m/N), m integer. Numerical two-pulse eigenvalue extrema also vary continuously with prepared k, matching +/-cosh(k) to displayed precision in tested well-separated examples. No claim that fixed total energy/twist/momentum uniquely fix L; the tested amplitude sweep changes those charges. The presence of a unitary/orthogonal spectrum alone cannot establish an RH physical law. Exact conservation is time independence of prepared spectral data, not an attraction to a universal spectrum.

Executed 22 parameter cases (66 trajectories: interacting pair plus two separately propagated preparations for each), N=256 or 384, timestep .04/.02/.01, velocity Verlet in strain/momentum, sampling .2. At time 100*N/256 compare pair state to sum of independently evolved solitary preparations with fitted Fourier-interpolated translations and separately to the analytically predicted outgoing Toda profiles with no fitted shift. At sensor j=7N/8 in window [110N/256,165N/256], measure actual strain FFT with Hann taper, discard DC and calculate nonzero-bin power centroid (cycles per dimensionless time, NOT Lax eigenvalues or intrinsic modes), and peak arrival. This is a postcollision passage spectrum, not a full-circuit return spectrum or a stationary resonance measurement. Left-only probe may have essentially zero signal in this window, so ignore its centroid and peak. FFT translation has finite lattice/Nyquist interpolation error; fitted residual is not radiated energy and is not an exact elastic/inelastic classifier. Analytic-profile residual is independent of this interpolation. First attempted final assertion exactresid<.005 for all Toda dt failed at coarse step; record this instead of hiding it. Refined result shows second-order convergence; final assertion covers invariants and records residuals without a coarse tolerance on waveform.

Results:
- Baseline Toda k1=.7,k2=.9: predicted shifts +.4082312450,-.3175131906 sites. Fitted shifts at dt=.01 +.4076341246,-.3175000982. Exact predicted profile relative norm error .0069664673,.0017396933,.0004348030 at dt=.04,.02,.01, second-order reduction; fitted FFT residual .01939815 at finest, dominated at least in part by interpolation (do not read it as radiation). Max sampled relative H discrepancy .0001124464,.0000280622,.00000701234; auxiliary spectral max drift 8.99489e-6,2.24914e-6,5.62301e-7. Initial extrema -1.25516900563,+1.43308638545; final fine -1.25516901568,+1.43308612569. Sensor predicted right arrival 147.26685777, sampled 147.2; isolated 147.6. Pair/right-only power centroids .08513326/.08513999 at finest. N=384 predicted arrival 221.08864 vs sampled 221.0; same initial extrema within 2e-15.
- Matched quartic FPU at dt=.01: L drift 1.72358e-4 (increases toward nonzero as time step refined), fitted shifts .38371129,-.29558910, analytic Toda-profile error .3117022, fitted FFT residual .01633434 (smaller than Toda, demonstrates why this is not a robust integrability classifier). Pair centroid .08422468, arrival 147.4. Near-Toda collision remains very similar in measured timing despite loss of exact L invariance.
- Generic powers 3,4,6: L drifts .00710859,.0139507,.0567109; fitted residual .01514735,.03650549,.10948358; pair centroids .07731219,.05631687,.05590769; arrival 149.2,157.2,161.8. Same harmonic normalization, no fitted parameters. Six seeded stiffness controls: L drift .00244647 to .0224904, fitted residual .1101081 to .1494255, pair centroids .0771561 to .0931399, arrival 147.0 to 148.0. These controls can retain near-baseline transit times despite imperfect profile preservation.
- Independent Toda amplitudes (.45,.55),(.55,.7),(.85,1): exact shifts (+.2641445,-.2161182),(+.3290401,-.2585315),(+.4412687,-.3750784); sampled right arrivals 154.4,151.8,141.8; centroids .05765018,.06848285,.10252491. Initial L extrema (-1.10297017,+1.15510141),(-1.15510141,+1.25516901),(-1.38353089,+1.54308063). Matched FPU centroids .05753477,.06817327,.10047500. Physical pulse spectrum and auxiliary spectral invariants track amplitude instead of selecting an arithmetic-specific fixed sequence.
- Across all 66 trajectories max sampled relative energy discrepancy 1.7120693e-4, max absolute total strain or momentum discrepancy 2.442491e-14. Local execution only, no laboratory verification or CI reexecution. No uniform finite-time discretization theorem. No prime counting or zeta matching claim.

Reproduce actual executed final source: save as as29.py; OPENBLAS_NUM_THREADS=1 python as29.py. Each row includes all parameters and numerical metrics, with three trajectories evolved in parallel.

~~~python
import numpy as np
from scipy.optimize import minimize
import json

def run(kind='toda', k1=.7,k2=.9,N=256,dt=.04,seed=1,power=4):
    j=np.arange(N,dtype=float); rng=np.random.default_rng(seed)
    K=1+.12*rng.uniform(-1,1,N) if kind=='random' else np.ones(N)
    def vp(r):
        if kind=='toda': return -np.expm1(-r)
        if kind in ('fpu','random'): return K*(r-r*r/2+r**3/6)
        return r+.5*np.sign(r)*abs(r)**(power-1)
    def V(r):
        if kind=='toda': return np.expm1(-r)+r
        if kind in ('fpu','random'):return K*(r*r/2-r**3/6+r**4/24)
        return r*r/2+.5*abs(r)**power/power
    def pulse(k,x,sgn):
        z=2*k*(j-x); l=lambda z:np.logaddexp(0,z); s=lambda z:np.exp(-np.logaddexp(0,-z))
        return (2*l(z)-l(z+2*k)-l(z-2*k),2*sgn*np.sinh(k)*(s(z)-s(z-2*k)))
    r1,p1=pulse(k1,N/4,1);r2,p2=pulse(k2,3*N/4,-1)
    # rows: pair, isolated right, isolated left. Twisted fixed total strain, periodic p.
    r=np.array([r1+r2,r1,r2]);p=np.array([p1+p2,p1,p2]); energy=lambda:np.sum(p*p/2+V(r),axis=1)
    def lax(r,p):
        a=.5*np.exp(-r/2); L=np.diag(-p/2); jj=np.arange(N); kk=(jj+1)%N; L[jj,kk]=a; L[kk,jj]=a
        return np.linalg.eigvalsh(L)
    ev0=lax(r[0],p[0]); E0=energy(); r0=r.sum(1); p0=p.sum(1); err=0.; cerr=0.; sample=[]; ts=[]; snap=None
    def force(r):
        a=vp(r);return a-np.roll(a,1,axis=1)
    def shift(a,s):return np.fft.irfft(np.fft.rfft(a)*np.exp(-2j*np.pi*np.fft.rfftfreq(N)*s),n=N)
    for i in range(round(165*N/256/dt)):
        p+=dt/2*force(r);r+=dt*(np.roll(p,-1,axis=1)-p);p+=dt/2*force(r)
        if (i+1)%round(.2/dt)==0:
            t=(i+1)*dt;err=max(err,np.max(abs(energy()/E0-1)));cerr=max(cerr,np.max(abs(r.sum(1)-r0)),np.max(abs(p.sum(1)-p0)))
            sample.append(r[:,int(7*N/8)].copy());ts.append(t)
            if abs(t-100*N/256)<.101:snap=(r.copy(),p.copy())
    r,p=snap; ev1=lax(r[0],p[0]); target=np.r_[r[0],p[0]]
    def obj(s):
        pred=np.r_[shift(r[1],s[0])+shift(r[2],s[1]),shift(p[1],s[0])+shift(p[2],s[1])];return np.linalg.norm(target-pred)**2/np.linalg.norm(target)**2
    v1=np.sinh(k1)/k1; v2=np.sinh(k2)/k2
    A=(np.cosh((k1-k2)/2)/np.cosh((k1+k2)/2))**2
    exactshift=[-np.log(A)/(2*k1),np.log(A)/(2*k2)]
    t_snap=100*N/256
    a1,b1=pulse(k1,N/4+v1*t_snap+exactshift[0],1);a2,b2=pulse(k2,3*N/4-v2*t_snap+exactshift[1],-1)
    exactresid=np.linalg.norm(target-np.r_[a1+a2,b1+b2])/np.linalg.norm(target)
    opt=minimize(obj,[0,0],method='Powell',bounds=[(-12,12)]*2,options={'xtol':1e-9,'ftol':1e-12})
    # temporal strain spectrum in same postcollision window; normalized PSD and centroid, no prime inputs.
    ts=np.array(ts); a=np.array(sample); mask=(ts>=110*N/256)&(ts<=165*N/256); a=a[mask]; w=np.hanning(len(a)); f=np.fft.rfftfreq(len(a),.2)
    spec=abs(np.fft.rfft(a*w[:,None],axis=0))**2; spec[0]=0; centroid=(f[:,None]*spec).sum(0)/spec.sum(0)
    # actual peak arrival times at sensor, separated from the second encounter for baseline N.
    times=ts[mask][np.argmax(abs(a),axis=0)]
    return dict(kind=kind,k1=k1,k2=k2,N=N,dt=dt,seed=seed,power=power,exactshift=exactshift,exactresid=float(exactresid),expected_arrival=float((int(7*N/8)-N/4-exactshift[0])/v1),lax_drift=float(np.max(abs(ev1-ev0))),extreme0=ev0[[0,-1]].tolist(),extreme1=ev1[[0,-1]].tolist(),err=float(err),conservation=float(cerr),resid=float(np.sqrt(opt.fun)),raw=float(np.sqrt(obj([0,0]))),shifts=opt.x.tolist(),centroid=centroid.tolist(),arrival=times.tolist(),E=E0.tolist())
if __name__=='__main__':
    cases=[{},dict(dt=.02),dict(dt=.01),dict(N=384,dt=.04),dict(kind='fpu'),dict(kind='fpu',dt=.02),dict(kind='fpu',dt=.01)]
    cases += [dict(kind='power',power=p) for p in [3,4,6]]+[dict(kind='random',seed=s) for s in range(1,7)]
    cases += [dict(kind=k,k1=a,k2=b) for k in ['toda','fpu'] for a,b in [(.45,.55),(.55,.7),(.85,1.)]]
    for c in cases:
        r=run(**c);assert r['err']<.02 and r['conservation']<1e-9
        if r['kind']=='toda': assert r['lax_drift']<2e-5
        print(json.dumps(r),flush=True)
~~~

Physical protocol: calibrate dimensionless spring law and initial pulse amplitude/width, measure local strain and velocity before and after opposite-direction collision, reconstruct auxiliary L from independently measured instantaneous r,p (not FFT), separately resolve measured arrival times and strain power spectrum. Vary launch k while holding material fixed: Toda predicts the above smooth logarithmic shift, rather than a discrete universal timing ladder. Repeat with a calibrated matched polynomial spring law; close timing alone cannot validate integrability or arithmetic. Account damping, transverse modes, finite chain reflections, prestrain, excitation errors and finite detector aperture; ideal model only.

RESUME HERE / manager handoff: AS29 fulfills P-M24 collision task. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite Toda isospectral invariance and continuous infinite-line head-on phase shift, standard known dynamics; numerical comparison local only. Retire stable soliton collision/isospectral memory alone as an autonomous selector of an arithmetic-specific universal spectrum in this tested family. No broad falsification of RH-as-physics, no user notification. Next distinct candidate only if manager permits: independently generated many-pulse steady state with fixed energy and stretch, test whether boundary-free statistical transport selects a new dimensionless spectral law, with amplitude/initial-state ensemble controls; distinguish genuine physical frequency density from conserved Lax data and avoid duplicating manager thermal geometry or synthesis reservoir lane. P1 OPEN. Existing schedules and previous records preserved.

## AS30 / P-M25 — fixed-invariant collective chain, measured temporal spectral density (2026-12-02)

Manager BOARD blob fe81356a60377363e69642cdf1f6926f767b424b explicitly permits this distinct experiment provided physical frequency density differs from Lax data and energy/stretch checked. AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972 read; prior AS29 at c7f67cb561f6f11990b41459f197c51e979dbe8a retires two-soliton collision as selector. This is a collective temporal measurement, not repetition of pair collision, static spectral scans or manager thermal orbit geometry. Prior Cathedral-specific queue not invoked under independent RH directive.

Hypothesis: at fixed energy, total stretch and momentum, collective conservative pulse interactions might autonomously select an initial-state-independent physical temporal frequency density. A necessary discriminator is convergence between distinct preparation bands, robust to time window and step size. No primes, log amplitudes or zeta frequencies supplied. A failure of this necessary condition is not a test of all RH-as-physics models. No claim that ordinary mixing itself is arithmetic.

Periodic chain with 64 masses, displacement q_i, r_i=q_(i+1)-q_i, conjugate p_i; m=1, lattice spacing=1, harmonic spring constant=1 (units: frequency sqrt(k/m), time sqrt(m/k)). Energy H=sum(p_i²/2+V_i(r_i)), force p'_i=V'_i(r_i)-V'_(i-1)(r_(i-1)), q'_i=p_i. Energy is exactly conserved by the differential equations, sum p conserved by telescoping, sum r=0 identically. V_Toda=exp(-r)+r-1; controls V_harm=r²/2; V_power=r²/2+r⁴/8; V_random=K_i r²/2, K_i uniform [.7,1.3] seeded. All have same energy per site .3; q=0, velocity superpositions with random phases at spatial modes 2..5, 13..16, or 1..31, normalized to energy. These are preparation controls, not stationary ensemble draws. Temporal velocity power averaged over all sites, Hann window, mean removed, positive angular frequencies normalized by total power. This is a physical kinetic-motion spectral density, not auxiliary conserved Lax eigenvalues. Compare coarse-bin total variation (TV=.5 sum absolute bin differences) of ensemble mean spectra, bin width .15, two windows t=(128,256], (384,512], sample .125; four seeds per type and band at dt=.025 (48 trajectories), seed zero at dt=.0125 (12 trajectories). Velocity Verlet. Executed locally Python/NumPy, no CI claim.

Results, coarse dt: low/high TV; low/high/broad centroids (angular frequency units); early-vs-late window TV for low/high/broad.
- Toda: .17345; 1.11439,1.27633,1.31334; .08936,.12821,.07773.
- Harmonic: .99998; .34141,1.30441,1.28183; <.00001,.00001,<.00001.
- Power4: .37786; 1.17674,1.77557,1.48886; .15208,.14021,.06993.
- Random: .99575; .34126,1.31254,1.27906; .00003,.00001,.00004.
Refined single seed low/high TV respectively .14927,.99998,.39045,.99595. Max observed energy relative error 2.94485e-4 coarse, 6.08228e-5 fine; momentum max absolute 2.01e-13, stretch 3.11e-15. Per-seed late spectrum step-refinement TV maximum .19734, median .000248 across 12 comparisons. Nonlinear finite-window spectral shapes are not robust enough to infer universality; smaller ensemble, longer window and thermodynamic limit not established. Harmonic peaks independently calibrated by omega_j=2 sin(pi j/N) for positive spatial indices. Coarse low/high peak frequencies .19635,1.27627 agree within half Fourier bin with members of respective exact bands. Toda shows substantial mixing relative to linear controls but no universal density established; peak locations also depend on seed and resolution. No log-law fit or arithmetic-specific spectral comparison justified before passing necessary preparation/time/step robustness gate.

Reproduce (exact local Python script):
~~~python
import numpy as np
# m=a=k=1; E/N=.3, periodic stretch and momentum zero.
N=64; e=.3; T=512.; seeds=range(4); kinds=['toda','harmonic','power4','random']
rows=[(k,b,s) for k in kinds for b in ['low','high','broad'] for s in seeds]
def run(rows,dt):
    M=len(rows); x=np.arange(N); q=np.zeros((M,N)); p=q.copy(); K=np.ones_like(q)
    toda=np.array([k=='toda' for k,b,s in rows]); power=np.array([k=='power4' for k,b,s in rows])
    for i,(k,b,s) in enumerate(rows):
        rng=np.random.default_rng(2602+s)
        modes={'low':np.arange(2,6),'high':np.arange(13,17),'broad':np.arange(1,32)}[b]
        p[i]=np.cos(2*np.pi*modes[:,None]*x/N+rng.uniform(0,2*np.pi,(len(modes),1))).sum(axis=0)
        p[i]-=p[i].mean(); p[i]*=np.sqrt(2*N*e/(p[i]@p[i]))
        if k=='random':K[i]=np.random.default_rng(952+s).uniform(.7,1.3,N)
    def force(q):
        r=np.roll(q,-1,axis=1)-q; g=K*r
        g[toda]=-np.expm1(-r[toda]); g[power]+= .5*r[power]**3
        return g-np.roll(g,1,axis=1)
    def energy(q,p):
        r=np.roll(q,-1,axis=1)-q; v=.5*K*r*r
        v[toda]=np.expm1(-r[toda])+r[toda]; v[power]+=.125*r[power]**4
        return (.5*p*p+v).sum(axis=1)
    stride=round(.125/dt); assert abs(stride*dt-.125)<1e-12
    f=force(q); err=np.zeros(M); mom=0.; stretch=0.; buf=[]; spectra=[]
    for step in range(1,round(T/dt)+1):
        p+=.5*dt*f; q+=dt*p; f=force(q); p+=.5*dt*f
        if step%stride==0:
            t=step*dt
            if 128<t<=256 or 384<t<=512:buf.append(p.copy())
            if t in (256,512):
                a=np.array(buf); buf=[]; a-=a.mean(axis=0); a*=np.hanning(len(a))[:,None,None]
                S=(abs(np.fft.rfft(a,axis=0))**2).sum(axis=2).T; S[:,0]=0; S/=S.sum(axis=1)[:,None]; spectra.append(S)
            if step%(stride*16)==0:
                err=np.maximum(err,abs(energy(q,p)/(N*e)-1)); mom=max(mom,abs(p.sum(axis=1)).max()); stretch=max(stretch,abs((np.roll(q,-1,axis=1)-q).sum(axis=1)).max())
    w=2*np.pi*np.fft.rfftfreq(1024,.125)
    edges=np.arange(0,26,.15); ids=np.digitize(w,edges); B=np.array([[np.bincount(ids,weights=z,minlength=len(edges)+1) for z in S] for S in spectra])
    return w,np.array(spectra),B,err,mom,stretch

def report(rows,out):
    w,S,B,err,mom,stretch=out; tv=lambda a,b: .5*abs(a-b).sum(axis=-1)
    print('max energy, momentum, stretch',err.max(),mom,stretch)
    for k in kinds:
        ids=[[i for i,r in enumerate(rows) if r[:2]==(k,b)] for b in ['low','high','broad']]
        if not all(ids):continue
        means=[B[1,j].mean(axis=0) for j in ids]
        peak=[w[S[1,j].mean(axis=0).argmax()] for j in ids]
        centroid=[(S[1,j]@w).mean() for j in ids]
        window=[tv(B[0,j].mean(axis=0),B[1,j].mean(axis=0)) for j in ids]
        print(k,'low/high TV',round(tv(means[0],means[1]),5),'peak',np.round(peak,5),'centroid',np.round(centroid,5),'window TV',np.round(window,5),'energy error',err[sum(ids,[])].max())
    return B
if __name__=='__main__':
    a=run(rows,.025); report(rows,a)
    sub=[r for r in rows if r[2]==0]; b=run(sub,.0125); report(sub,b)
    idx=[rows.index(r) for r in sub]; print('refinement TV max/median',np.max(.5*abs(a[2][1,idx]-b[2][1]).sum(axis=1)),np.median(.5*abs(a[2][1,idx]-b[2][1]).sum(axis=1)))
    # Harmonic angular eigenfrequencies, a direct independent calibration.
    w=a[0]; print('harmonic peak allowed frequencies low/high',2*np.sin(np.pi*np.arange(2,6)/N),2*np.sin(np.pi*np.arange(13,17)/N)); assert a[3].max()<.01 and b[3].max()<.003
~~~

Physical protocol: prepare equal kinetic energy and zero net momentum on a closed 64-mass mechanical chain with calibrated spring potential, compare low/high spatial-band launch against broad phases, measure velocities with equal time resolution and independently calibrate energy conservation; quantify late-window binned power distances. Temperature, damping, sensor errors, finite ring, finite time, single-seed refinement and additional Toda integrals prevent equilibrium inference. Do not identify phase-space memory with arithmetic selection.

RESUME HERE / manager handoff: AS30 fulfills manager P-M25 collective spectral test. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite model conservation; numerical finite-time robustness test INCONCLUSIVE as to autonomous equilibrium spectrum, not a decisive falsification of full model or RH-as-physics. No new physics notification. Avoid another generic mixing sweep absent an independently specified selection mechanism. Next candidate subject to manager lane review: derive observable temporal spectrum of a locally calibrated scale-dependent acoustic impedance, testing whether physical scale invariance and flux conservation yield any discrete structure beyond ordinary continuum power-law behavior; no imposed log frequency lattice, no duplicate of logarithmic-time geometry or compact scattering port. P1 OPEN. Existing schedules and previous records unchanged.


## AS31 — local acoustic impedance, flux-conserving spectral threshold (2026-12-02)

Manager BOARD blob 8872d454d1dc5de21fbe52bef20d40681d9eb3c8 explicitly assigns local acoustic impedance, measured temporal spectrum and continuum scaling. Prior AS30 blob 0356325f6b490c02ab49cc4a0fd3132b59f2b4d1 was inconclusive, no more generic mixing sweep. AGENTS read; independent RH directive supersedes Cathedral-specific queue. This is a constant physical sound-speed inhomogeneous material, not a prescribed logarithmic clock, compact scattering port, or quantum inverse-square bound-state repeat. Hypothesis: local conservative scale-dependent wave impedance could yield a universal critical frequency or logarithmically spaced observable resonances without supplying arithmetic. Test independently calibrated exponential gradient, power-law impedance with equal endpoint ratio, randomized positive gradients, uniform and abrupt step. Standard exponential horn cutoff is known physics (compare https://www.grc.com/acoustics/an-introduction-to-horn-theory.pdf and Loudspeaker and Headphone Handbook, 3rd ed., ch.1); do not claim it as novel or as RH evidence.

Model: fixed cross-sectional area, positive static density rho(x), bulk modulus K(x), fixed c=sqrt(K/rho), impedance Z=rho c. Hence rho=Z/c, K=c Z. Real acoustic pressure p and particle velocity u obey p_t=-K u_x, rho u_t=-p_x. Direct multiplication yields exact positive energy density e=p²/(2K)+rho u²/2 and e_t+(pu)_x=0. Causal wave speed c is constant; no claim of logarithmic travel time. With e^(-i omega t), normalized pressure P=p/sqrt(Z), velocity U=sqrt(Z)u, g=d log Z/dx (inverse length), k=omega/c. Then P'=-gP/2+ikU, U'=gU/2+ikP. Define f=(P+U)/2, b=(P-U)/2; f'=ikf-gb/2, b'=-gf/2-ikb. The time-average flux is (|f|²-|b|²)/2, conserved exactly. In constant external media take unit incident f at left and no incoming b at right. Transfer M has determinant 1 and preserves diag(1,-1) by differentiation; T=1/|M22|² and R=|M21/M22|². For real g M21=conj(M12), so second-column norm gives R. For constant g each segment has generator square (g²/4-k²)I; q=sqrt(k²-g²/4). Exact M=cos(qL)I+sin(qL)/q * generator. Therefore T=[1+(g/2)² |sin(qL)/q|²]^(-1), analytic continuation below threshold and q=0 interpreted by continuity. For fixed g>0 as L->infty, k<g/2 gives -log T/(2L)->sqrt(g²/4-k²), at k=g/2 gives T=1/(1+g²L²/4), and k>g/2 has lower bound 1/(1+(g/2q)²)>0 (oscillates, does not converge). Thus true infinite-length propagation threshold depends on local dimensional gradient, omega_c=c|g|/2; no parameter-free half. Finite slab never has exactly zero T at real finite k; unity resonances omega_j=c sqrt(g²/4+(j pi/L)²), j>=1; high-j spacing tends to c pi/L, not logarithmic spacing. At zero frequency for any finite piecewise-smooth Z, all generators commute and T(0)=sech²(log(Zout/Zin)/2). This endpoint property is shared by randomized and power profiles, not arithmetic. For a sharp single interface same endpoint contrast yields this T at every frequency (ideal 1D interface). No prime, zeta mode, or arithmetic scale used. Ordinary evanescence is a spatial propagation phenomenon, not an energy instability or RH zero exclusion. Model valid for linear acoustics and static material; no feedback law dynamically selects g.

Executed local Python/NumPy/SciPy transfer simulations, 4001 angular frequencies (units c=1 and arbitrary reference length=1, hence dimensionless omega), [0,4], step .001; 4 lengths, 3 constant gradients (one baseline duplicate), 3 power profiles at 256 and 512 cells, 32 random piecewise profiles plus reversal and exact subdivision, uniform. Physical incident pulse energy density proportional to omega² exp(-omega²/.8²) over tested band (truncated positive-frequency spectrum of a differentiated Gaussian; no prime input). Actual transmitted temporal Fourier energy is incident spectrum times T by linearity, not auxiliary eigenvalues. Integrals restricted to band; no time-domain waveform execution. Report T(.25), T(.5), T(.75), integrated transmitted fraction F, transmitted centroid (angular units), max flux discrepancy. Baseline L=8,g=1: .002936399,.058823529,.569896543,F=.676633846,centroid=1.05002311. L=4,16,24 T(.25)=.09096685,2.879784e-6,2.821499e-9 respectively; apparent decay rates .2996575,.3644107,.3986811,.4101249 for L=4,8,16,24 approach predicted .43301270 (finite prefactor). At cutoff T=.2,.05882353,.01538462,.00689655 exactly as predicted. First unity resonance .93104794,.63577714,.53717143,.51685078 respectively. For gradient .5,1,2 at L=8, cutoff .25,.5,1; F=.906960618,.676633846,.209611387, centroid=.943714137,1.05002311,1.37609211. With equal total log contrast 8 and length 8, power impedance Z=Z0*(1+r*x/L)^(8/log(1+r)), r=1,4,16, F=.605413453,.403340762,.172561725; T(.75)=.450482674,.212878132,.083770193. Max pointwise transfer refinement errors 2.32e-6,1.12e-5,7.15e-5. 32 seeded independent positive random gradients (mean exactly 1, 32 cells): T(.5) range .02919993-.25507905, F=.50172084-.70366538 (median .61934833), centroid=.99663164-1.08508763. Thus even fixing endpoint contrast does not fix measured spectrum. Reversed gradients preserve intensity to max 6.89e-15 (reciprocity; phase not measured), exact subdivision agrees <1e-12. Uniform T=1, incident centroid .90270333. Sharp interface T=.00134095068. Constant-gradient exact expression agrees max 1.43e-14, flux conservation max 1.49e-14 across listed calculations. This numerical discrepancy is conservation of stationary flux, not a time integration energy error. Random controls are descriptive, not a statistical discovery significance test. No laboratory or CI reexecution.

Exact executed local script, save as as31.py, OPENBLAS_NUM_THREADS=1 python as31.py:
~~~python
import numpy as np
from scipy.integrate import trapezoid
w=np.linspace(0,4,4001); inc=w*w*np.exp(-w*w/.8**2); inc/=trapezoid(inc,w)
def solve(g,L):
    # transfer acting left -> right, track second column only
    a=np.zeros(w.size,complex); b=np.ones(w.size,complex); dx=L/len(g)
    for h in g:
        q=np.sqrt((w*w-h*h/4).astype(complex)); C=np.cos(q*dx); S=dx*np.sinc(q*dx/np.pi)
        a,b=(C+1j*w*S)*a-h*S*b/2,-h*S*a/2+(C-1j*w*S)*b
    T=1/abs(b)**2; R=abs(a/b)**2
    return T,R,max(abs(T+R-1))
def exact(h,L):
    q=np.sqrt((w*w-h*h/4).astype(complex));return 1/(1+(h*L/2)**2*abs(np.sinc(q*L/np.pi))**2)
def metrics(g,L):
    T,R,err=solve(g,L); f=trapezoid(inc*T,w); cen=trapezoid(w*inc*T,w)/f
    return T,np.array([T[250],T[500],T[750],f,cen,err])
def power(L,n,r):
    x=np.linspace(0,L,n+1); return n*np.diff(np.log1p(r*x/L))/np.log1p(r) # mean g=1
if __name__=='__main__':
    for L in [4,8,16,24]:
        T,m=metrics([1.],L); e=max(abs(T-exact(1,L))); assert e<1e-12 and m[-1]<1e-12
        print('length',L,m,'rate at .25',-np.log(T[250])/(2*L),'exacterror',e)
    for h in [.5,1,2]:
        T,m=metrics([h],8); print('gradient',h,'cutoff',h/2,m)
    for r in [1,4,16]:
        T,m=metrics(power(8,256,r),8); t2,_=metrics(power(8,512,r),8); print('power',r,m,'refine',max(abs(T-t2)))
    arr=[]; dif=[]
    for seed in range(32):
        g=np.random.default_rng(seed).uniform(.15,1.85,32);g/=g.mean(); T,m=metrics(g,8); arr.append(m)
        rev,_=metrics(g[::-1],8); dif.append(max(abs(T-rev)))
        assert max(abs(T-solve(np.repeat(g,2),8)[0]))<1e-12
    print('random min',np.min(arr,axis=0),'max',np.max(arr,axis=0),'median',np.median(arr,axis=0),'reversal',max(dif))
    T,m=metrics([0.],8);print('uniform',m)
    # endpoint ratio same as exponential, abrupt step transfer = sech^2(4)
    print('step T',1/np.cosh(4)**2,'incident centroid',trapezoid(w*inc,w),'expected decay exponent',np.sqrt(.25-.25**2))
    for L in [4,8,16,24]:
        g=np.array([1.]); T,_=metrics(g,L); print('first unity resonance',L,np.sqrt(.25+(np.pi/L)**2))
~~~

Physical discriminator: calibrate local density and bulk modulus independently, measure transmitted/reflected pressure and velocity with matched external media, check flux balance; varying constant g should shift cutoff in direct proportion, varying length should alter resonance frequencies but not infinite-length cutoff. Finite-size transmission, damping, realizability of large impedance contrasts, transverse modes, imperfect interface matching and finite detector bandwidth limit experimental applicability. No inference of universal physical law from g=1 normalization, and no logarithmic spectral sequence. Above threshold continuum is propagating, not necessarily reflectionless. This necessary discriminator fails for arithmetic specificity in the stated family; exact known model obstruction is not a broad RH-as-physics falsification.

RESUME HERE / manager handoff: AS31 fulfills assigned local acoustic impedance task. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact positive energy, flux, finite slab transfer and continuum threshold; controls executed locally. Retire static scalar impedance gradient as a parameter-free arithmetic selector, not general dynamical geometry. No substantial new fundamental discovery; no user notification. Next only with distinct manager assignment: independently generated reciprocal medium dynamics with a calibrated length scale and a genuinely new selection mechanism; avoid duplicating spiral scale-coordinate, rotor, manager gauge stress, or already retired static wave thresholds. P1 OPEN. Previous records and schedules unchanged.


## AS32 — reciprocal internal acoustic resonators and accidental golden gap ratio (2026-12-02)

Prior AS31 commit 686f4c28b78d3d20985de016dabf417b1ae9305b retires static impedance gradient. AGENTS and continuity protocol read, BOARD blob 8872d454d1dc5de21fbe52bef20d40681d9eb3c8 still lists AS31 assignment; no new manager assignment available at preflight. Chose distinct local resonating medium as provisional continuation in arithmetic-spectrum lane, not prescribed log coordinate, compact scattering port, noncompact symmetry or shape selection. Search of full AS note found no previous mass-in-mass/local-resonator entry; other specialist archives not exhaustively searched. Known local resonance physics, see https://doi.org/10.1063/1.4963648 and https://arxiv.org/abs/1701.02431; no novelty claim for band gap or golden identity. Hypothesis: reciprocal internal motion rather than imposed static gradient might fix a universal dimensionless band ratio. Test whether any apparently special ratio survives independently calibrated mass partition and spring changes, and whether a physical excitation sees the same spectral exclusion with fixed mean oscillator frequency squared. No prime or zeta inputs. No imposed phi in dynamics.

Model: periodic N-cell chain, physical outer and inner displacements u_j,y_j, masses M,m>0, neighbor spring K>0, local spring k_j>0. H=sum_j [M u_dot²/2 +m y_dot²/2+K(u_(j+1)-u_j)²/2+k_j(y_j-u_j)²/2]. Reciprocal forces M u_ddot=K(u_(j+1)+u_(j-1)-2u_j)+k_j(y_j-u_j), m y_ddot=-k_j(y_j-u_j). Exactly conserve nonnegative H and P=sum(M u_dot+m y_dot) by differentiation/telescoping. No external drive, damping or parameter adjustment. Units lattice spacing 1, reference angular frequency 1, total cell mass 2. M=2-m, mean k_j/m=1; baseline M=m=K=k=1 is a convenient equal-component calibration, not a dynamically selected condition.

Uniform model with Bloch angle q, d=4K sin²(q/2), mass-normalized D(q)=[[ (d+k)/M,-k/sqrt(Mm)],[-k/sqrt(Mm),k/m]]. Eigenvalues lambda±=[A+h ± sqrt((A-h)²+4k²/(Mm))]/2, A=(d+k)/M,h=k/m. Both branches increase with d (positive rank-one increment, strictly increasing for nonzero coupling). Acoustic maximum at d=4K, optical minimum at d=0, omegaL=sqrt(lambda-(4K)), omegaU=sqrt(h+k/M). For finite even N endpoints attained exactly. At M=m=K=k=1, lambdaL=3-sqrt(5)=2/phi², lambdaU=2; hence omegaU/omegaL=phi EXACTLY. This is an ordinary mechanically measurable ratio of two band edges, not a prime/log spacing law. It is not protected: at M=m=k=1 varying K yields lambdaL=2K+1-sqrt(4K²+1), omegaU=sqrt(2), a strictly decreasing edge ratio from infinity to sqrt(2). Even with mean h and total cell mass fixed, redistributing M,m changes both edges. This supplies an explicit counterexample to an invariant phi ratio in the stated class. All squared frequencies are nonnegative; forbidden frequency interval is absence of Bloch modes, not instability or RH critical line. No arithmetic-specific spectral selection.

Physical excitation: unit energy adjacent opposite mass-normalized outer velocity impulses (zero net momentum), initial q=0. For each eigenmode v_a of real symmetric mass-normalized D, its conserved energy fraction is |v_a dot p0|²/2. Average over impulse placement j for an observable distribution of energy over actual normal frequencies, not a count of auxiliary Lax eigenvalues. Finite ring with all displacements/velocities measurable; no statement of transmission through infinite leads. Measure fraction of this energy in OPEN baseline interval (omegaL,omegaU), strict numerical margin 1e-9; degeneracies harmless for summed weights. Time evolve one localized impulse exactly via cosine/sine mode functions, t=0..80 sampled .25, verify H via independently reconstructed physical bond/local strain energies and total physical momentum. Inner kinetic fraction is time average over sampled trajectory, not equilibrium. Random positive h_j uniform .3..1.7 renormalized to sample mean 1; generic power profile h_j=(linspace(.5,1.5,N))^p renormalized, p=.5,1,2,4; these are disorder/material controls, not fitted. Ring power profile has a discontinuity at wrap, explicitly not smooth infinite medium.

Executed local NumPy/SciPy eigensolves and exact time evolution: 39 cases each N=64,128 (78 total), 11 uniform calibrations including baseline, 24 random, 4 power. Baseline edges .8740320488976422,1.4142135623730951, ratio 1.618033988749895. Vary inner mass m=.25,.5,.75,1,1.25,1.5,1.75, keeping M+m=2 and k/m=1: edge ratios 1.12303334,1.25592606,1.41421356,1.61803399,1.90604123,2.37607898,3.41421356. Fix equal masses and vary K=.25,.5,1,2,4: ratios 2.28824561,1.84775907,1.61803399,1.51022396,1.46040481. No universal ratio. Baseline gap mode count and impulse energy weight exactly zero at both sizes; mean inner kinetic fraction .08798935 and .08790634. N=128 random controls place 35-44 modes in the baseline gap (out of 256), mean-location energy fractions .05033471-.06677109 (median .05621888); N=64 fractions .04618504-.06933753 (median .05625069). Power controls N=128 gap fractions .02650209,.04462481,.07531069,.11174853, counts 32,40,45,44; N=64 fractions .02486200,.04493880,.07662156,.11200611. Disordered systems may retain other gaps; this result concerns the specified fixed golden interval, not global absence of gaps. Maximum physical energy discrepancy 1.3788969965844444e-13 (H0=1), momentum discrepancy 6.150635556423367e-14, eigensystem residual entry max 2.7533531010703882e-14. Uniform eigenvalues independently verified against exact Bloch formula in every uniform case. Initial script had syntax typo in reporting ratio, corrected before successful run; no failed numerical result used.

Reproduce exact corrected local calculation, OPENBLAS_NUM_THREADS=1 python as32.py (no CI or lab execution claimed):
~~~python
import numpy as np
from scipy.linalg import eigh
phi=(1+np.sqrt(5))/2
def edges(m,K=1,h=1):
    M=2-m; k=m*h
    def eig(d):
        return np.linalg.eigvalsh([[ (d+k)/M,-k/np.sqrt(M*m)],[-k/np.sqrt(M*m),h]])
    return np.sqrt([eig(4*K)[0],eig(0)[1]])
lo,hi=edges(1)
def run(N,m=1,K=1,kind='uniform',seed=0,power=1):
    M=2-m; h=np.ones(N)
    if kind=='random': h=np.random.default_rng(seed).uniform(.3,1.7,N)
    if kind=='power': h=(np.linspace(.5,1.5,N))**power
    h/=h.mean(); k=m*h
    D=np.zeros((2*N,2*N)); j=np.arange(N); z=j+N
    D[j,j]=(2*K+k)/M; D[j,(j+1)%N]=-K/M; D[(j+1)%N,j]=-K/M
    D[z,z]=h; D[j,z]=D[z,j]=-k/np.sqrt(M*m)
    ev,V=eigh(D); assert ev[0]>-1e-11
    w=np.sqrt(np.maximum(ev,0)); err=np.max(abs(D@V-V*ev))
    amps=V[:N,:]-np.roll(V[:N,:],-1,axis=0)
    weight=np.mean(amps**2,axis=0)/2; assert abs(weight.sum()-1)<1e-12
    in_gap=(w>lo+1e-9)&(w<hi-1e-9)
    a=amps[N//2]; t=np.linspace(0,80,321); v=(np.cos(t[:,None]*w)*a)@V.T
    pot=.5*np.sum((np.sin(t[:,None]*w)*a)**2,axis=1)
    E=.5*np.sum(v*v,axis=1)+pot
    inner=.5*np.sum(v[:,N:]**2,axis=1)
    f=np.divide(np.sin(t[:,None]*w),w,out=np.broadcast_to(t[:,None],(len(t),len(w))).copy(),where=w>1e-7)
    q=(f*a)@V.T; u=q[:,:N]/np.sqrt(M); y=q[:,N:]/np.sqrt(m)
    Ephys=.5*np.sum(v*v,axis=1)+.5*K*np.sum((np.roll(u,-1,axis=1)-u)**2,axis=1)+.5*np.sum(k*(y-u)**2,axis=1)
    out=dict(N=N,m=m,K=K,kind=kind,seed=seed,power=power,gap_modes=int(in_gap.sum()),gap_weight=float(weight[in_gap].sum()),mean_inner=float(inner.mean()),energy_error=float(max(abs(Ephys-1))),eig_error=float(err),momentum_error=float(max(abs(v[:,:N].sum(axis=1)*np.sqrt(M)+v[:,N:].sum(axis=1)*np.sqrt(m)))))
    if kind=='uniform':
        d=4*K*np.sin(np.pi*np.arange(N)/N)**2
        exact=np.sort(np.concatenate([np.linalg.eigvalsh([[ (x+m)/M,-m/np.sqrt(M*m)],[-m/np.sqrt(M*m),1]]) for x in d]))
        out['dispersion_error']=float(max(abs(ev-exact))); out['edge_ratio']=float(edges(m,K)[1]/edges(m,K)[0]); assert out['dispersion_error']<1e-11
    assert out['energy_error']<1e-9 and out['momentum_error']<1e-8
    return out
if __name__=='__main__':
    print('baseline',lo,hi,hi/lo,phi)
    for m in [.25,.5,.75,1,1.25,1.5,1.75]: print('mass',m,edges(m),edges(m)[1]/edges(m)[0])
    for K in [.25,.5,1,2,4]:print('K',K,edges(1,K),edges(1,K)[1]/edges(1,K)[0])
    cases=[dict(m=m) for m in [.25,.5,.75,1,1.25,1.5,1.75]]+[dict(K=k) for k in [.25,.5,2,4]]+[dict(kind='random',seed=s) for s in range(24)]+[dict(kind='power',power=p) for p in [.5,1,2,4]]
    results=[run(64,**c) for c in cases]; fine=[run(128,**c) for c in cases]
    for k in ['uniform','random','power']:
        a=[r for r in results if r['kind']==k]; b=[r for r in fine if r['kind']==k]
        for name in ['gap_weight','gap_modes','mean_inner','energy_error','momentum_error','eig_error']:
            print(k,name,'64 min med max',np.min([r[name] for r in a]),np.median([r[name] for r in a]),np.max([r[name] for r in a]),'128 min med max',np.min([r[name] for r in b]),np.median([r[name] for r in b]),np.max([r[name] for r in b]))
    for i in [3,11+24,11+25,11+26,11+27]:print('case',results[i],fine[i])
    print('max physical energy error',max(r['energy_error'] for r in results+fine),'max momentum error',max(r['momentum_error'] for r in results+fine),'max eigen residual',max(r['eig_error'] for r in results+fine))
~~~

Physical prediction: independently calibrate masses and springs, launch opposite impulses and measure both inner and outer motions. A golden edge ratio occurs at equal components but changing K by factor two predicts 1.51022396 rather than phi, while the optical onset stays sqrt(2) in these units. A nonzero observed gap weight under calibrated disorder is expected, not anomalous. Actual experimental damping, finite-size detector resolution, stiffness nonlinearity, external coupling and thermodynamic limit not established. The gap ratio is not a fundamental discovery; no arithmetic-specific mechanism or physical identification of RH emerged. The model has internal dynamical coordinates but externally specified material parameters; it is not autonomous selection of geometry. 

RESUME HERE / manager handoff: AS32 provisionally extends AS31; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for explicit uniform band edges, conservation and executed finite controls. RETIRED as universal arithmetic selector: local linear resonant mass motion alone. Do not confuse exact phi at equal calibrated components with parameter-free physical law. No substantial discovery notification. Manager review requested via this shared record; next work should be a genuinely new autonomous material selection mechanism only after lane coordination, not another imposed linear resonance spectrum. P1 OPEN, previous results and schedules preserved.


## AS33 — annealed mass composition versus independently measured phonon transmission (2026-12-02)

Preflight AGENTS, continuity protocol and AS32 (commit 003d14bba504d840cab134b81fd147c59333730d) read; BOARD blob 6449b529e14332ea37837fe8952a6ee5653eec78 P-M28 explicitly assigns autonomous material composition selection with independent local transport observable. Search of full owned lane and board for isotope/mass ordering found no duplicate; not all peer archives or old Cathedral records searched, since independent RH physics mission supersedes old queue. Literature precedent: Domb, Maradudin, Montroll, Weiss, Phys Rev 115,24 (1959), https://doi.org/10.1103/PhysRev.115.24 explicitly compares zero-point energies of ordered, disordered and phase-separated isotopic chains. No novelty claim for isotope ordering. Test hypothesis: does passive vibrational feedback select a composition arrangement whose physical wave transmission has a special spectrum independently of material parameters? Retire any claim of universal composition selection from classical harmonic mass-only dynamics; allow quantum vibrational feedback, but test whether thermodynamic selection tracks transport. No primes, zeta, phi, or RH encoded.

Model: periodic N-site chain, H=sum_j [p_j²/(2m_j)+K(u_(j+1)-u_j)²/2]. Fixed positive mass multiset, equal K, no direct chemical ordering interaction. Displacements and momenta obey Hamilton equations, total energy and momentum conserved for each frozen composition. Translation zero mode removed by fixing center-of-mass coordinate and momentum; mass-normalized dynamical matrix D=M^-1/2 L M^-1/2 with L cycle spring Laplacian, positive on nontranslation modes. Consider a separate slow annealing protocol allowing adjacent label exchanges with heat bath at beta=1/(k_B T), phonons equilibrated between exchanges. Detailed balance rates can be chosen symmetric-proposal Metropolis with acceptance min(1,exp(-beta deltaF)); adjacent swaps connect all fixed-multiset arrangements. This is an explicitly specified thermal ensemble, not derivation of microscopic exchange kinetics or an isolated Hamiltonian for composition. A frozen phonon chain cannot rearrange its own masses. Energy exchanged with heat bath in this protocol is not simulated; scattering after freezing uses an exactly flux-conserving lossless chain. No kinetic timescale claim.

EXACT classical obstruction: by matrix tree theorem, every principal cofactor of L is N K^(N-1). Hence product of positive eigenvalues of D is sum of its (N-1)-principal minors = N K^(N-1) (sum m_j)/(prod m_j). Thus classical oscillator partition factor prod_(a>0) 1/(beta hbar omega_a) is constant over permutations, independent of the arrangement. (hbar only a classical phase-space normalization.) Same zero-mode constraints for each permutation. The exact classical annealed equilibrium is uniform over all distinct arrangements, at every temperature. No autonomous classical selection of a distinguished order, regardless of differences in physical transmission.

Quantum phonons with E_a=hbar omega_a(n_a+1/2) have log Z=-sum log(2 sinh(beta hbar omega_a/2)). Set K=m_light=hbar=1 as units, not special calibrations. In dimensionless b=beta hbar sqrt(K/m_light), expansion for fixed finite N is log Z = -(N-1)log b -1/2 log det' D -b² tr D/24 + b⁴ tr D²/2880 + O(b⁶). At fixed mass multiset, tr D is constant and tr D²=4 sum_j m_j^-2+2 sum_j (m_j m_(j+1))^-1 in these units (N>=4). For binary masses, each unlike bond reduces sum_j inv_m_j inv_m_(j+1) by (inv_m_light-inv_m_heavy)²/2 relative to sum inv_m_j², so the leading arrangement-dependent log Z term favors fewer domain walls, not alternating order. This is an asymptotic high-temperature sign and not an all-temperature analytic theorem. Direct numerical evaluation tests low-temperature behavior. At fixed arrangement, the phonons still have externally specified K and masses; no autonomous selection of species ratio.

Independent transport discriminator: freeze a sampled periodic composition and use its N entries as a segment coupled by the same K to identical semi-infinite uniform leads of mean mass. For unit incoming complex displacement wave, q=acos(1-m_mean omega²/(2K)), and site transfer [[2-m_j omega²/K,-1],[1,0]]. P=ordered product maps (u_1,u_0) to (u_(N+1),u_N); use wave basis B=[[exp(iq),exp(-iq)],[1,1]], C=B^-1 P B. Determinant one gives transmission amplitude of modulus |1/C22| and reflection |-C21/C22|. Identical lead group velocities imply T=|1/C22|², R=|C21/C22|², T+R=1 from reciprocal flux conservation. Mean T over uniform frequency interval [.15,.8] is a directly measurable flat incident flux-weighted average. Segment interfaces and cut position matter; all permutations included in binary ensemble, so all cyclic cuts appear equally. Ring free energy refers to preparation before attachment; not a claim of annealing in the open scattering apparatus. The frequency interval is a chosen common propagating measurement band, not a zeta fit or universal threshold.

Executed local Python NumPy/SciPy /tmp/as33.py twice, corrected one misleading code comment before final exit 0. Enumerated all 70 arrangements at N=8 and 924 at N=12 for each heavy/light ratio 1.5,2,4 (2982 binary arrangements total), five inverse temperatures b=.5,2,8,32,128; 161 and 321 frequency grids. Four generic power-law multisets (97 arrangements each, including sorted control), uniform matched lead control; 3371 arrangements overall, not 3371 independent molecular dynamics trajectories. All six finite binary ground energy minima have two walls (phase separation); no thermodynamic-limit theorem. N=12 ground energy spans for ratios 1.5,2,4 respectively .006594057,.017811554,.058204636. Maximum log pseudodeterminant spread 3.109e-14; high-temperature expansion residual at b=.05 <=3.631e-12; independent R+T discrepancy <=4.641e-14, maximum grid refinement difference .000425704 (not a rigorous quadrature bound). Matched uniform medium T=1 to machine precision.

N=12 uniform-classical mean walls =6.5454545, cluster probability =12/924=.01298701; mean T for ratios 1.5,2,4 is .95473415,.86285000,.52951597. Quantum b=128 mean walls 6.29176054,5.85004312,4.23537867; probability of two-wall arrangement .01968056,.03795756,.23053466; mean T .95403065,.86129196,.56934124. Cluster mean T .96715153,.90986926,.66857645; alternating mean T .99616925,.98672596,.76691348, greater in each case despite higher zero-point energy. Low-temperature ensemble does not necessarily improve transmission over classical: slight degradation at ratios 1.5 and 2, improvement at 4. This is a useful discriminating counterexample to identifying annealed energy minimization with transport optimization. Maximum-probability configuration still below .02 at b=128 for N=12 in every tested ratio; no concentration on one ordered material. Generic p=.5,1,2,4 mass power-law samples show uniform candidate mean T .791568,.728016,.684254,.676707 and b=128 means .794883,.736369,.703754,.700536; sorted T .904480,.897634,.897844,.868196. These are restricted candidate controls, not complete thermal ensembles. Sampled power-law zero-point energy spans .008343,.016051,.021351,.022028, so composition-dependent vibrational feedback not unique to binary mass. No prime statistics or arithmetic-specific frequency law inferred from these results.

Reproduce locally, OPENBLAS_NUM_THREADS=1 python as33.py (no CI or laboratory execution claimed). Code SHA256 of executed file 899adca44b5af66fe233977911b33476710bbdcb39a5c9720ff44f6bc81c478a:
~~~python
import numpy as np
from itertools import combinations
from scipy.special import logsumexp
from scipy.integrate import trapezoid
B=np.array([.5,2.,8.,32.,128.]); W=np.linspace(.15,.8,161)
def calc(m,w=W):
    m=np.asarray(m,float); n=m.shape[-1]; m=m.reshape(-1,n); L=2*np.eye(n)-np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1)
    D=L[None,:,:]/np.sqrt(m[:,:,None]*m[:,None,:]); ev=np.linalg.eigvalsh(D); assert max(abs(ev[:,0]))<1e-11 and ev[:,1:].min()>0
    z=np.sqrt(ev[:,1:]); logdet=np.log(ev[:,1:]).sum(1); exact=np.log(n*m.sum(1))-np.log(m).sum(1); assert max(abs(logdet-exact))<1e-10
    x=B[:,None,None]*z[None,:,:]; logZ=-(x/2+np.log(-np.expm1(-x))).sum(2)
    # identical leads for each fixed multiset; P maps (u_1,u_0) to (u_N+1,u_N)
    q=np.arccos(1-m.mean(1)[:,None]*w[None,:]**2/2); e=np.exp(1j*q)
    a=np.ones_like(q); b=np.zeros_like(q); c=b.copy(); d=a.copy()
    for j in range(n):
        h=2-m[:,j,None]*w[None,:]**2; a,b,c,d=h*a-c,h*b-d,a,b
    C22=(-a/e-b+c+d*e)/(2j*np.sin(q)); C21=(-a*e-b+c*e**2+d*e)/(2j*np.sin(q)); T=1/abs(C22)**2; R=abs(C21/C22)**2
    flux=max(abs(T+R-1).ravel()); assert flux<1e-10
    avg=trapezoid(T,w,axis=1)/(w[-1]-w[0]); return z,logZ,avg,flux,logdet

def binary(n,r):
    ids=list(combinations(range(n),n//2)); m=np.ones((len(ids),n)); m[np.arange(len(ids))[:,None],np.array(ids)]=r; walls=(m!=np.roll(m,1,axis=1)).sum(1)
    z,l,t,err,ld=calc(m); _,_,t2,err2,_=calc(m,np.linspace(.15,.8,321)); assert max(abs(t-t2))<.001
    E=z.sum(1)/2; low=E.min(); mask=abs(E-low)<1e-10
    P=np.exp(l-logsumexp(l,axis=1)[:,None]); print('binary',n,r,'configs',len(m),'wall range',walls.min(),walls.max(),'Emin walls',np.unique(walls[mask]),'E span',np.ptp(E),'logdet span',np.ptp(ld),'flux',max(err,err2),'grid',max(abs(t-t2)))
    print('uniform walls,T',walls.mean(),t2.mean(),'cluster T',t2[walls==2].mean(),'alternate T',t2[walls==n].mean())
    print('annealed walls',P@walls,'T',P@t2,'cluster probability',P[:,walls==2].sum(1),'maxconfig',P.max(1))
    # log Z arrangement term at high temperature is b^4 tr D^2 /2880
    # equivalently logZ diff ~ b^4 tr D^2/2880, fixed trace D; independent small-b check
    bb=.05; xx=bb*z; logz=-(xx/2+np.log(-np.expm1(-xx))).sum(1); inv=1/m; tr2=4*(inv**2).sum(1)+2*(inv*np.roll(inv,1,axis=1)).sum(1); pred=bb**4*tr2/2880
    resid=max(abs((logz-logz[0])-(pred-pred[0]))); print('highT abs residual',resid); assert resid<1e-9
    assert np.all(walls[mask]==2)

def controls(n=12):
    rng=np.random.default_rng(20261202)
    for p in [.5,1,2,4]:
        v=1+3*np.linspace(0,1,n)**p; m=np.stack([rng.permutation(v) for _ in range(96)]+[v]); z,l,t,err,ld=calc(m); P=np.exp(l-logsumexp(l,axis=1)[:,None]); print('power',p,'random T range',t[:-1].min(),t[:-1].max(),'sorted T',t[-1],'candidate weighted T',P@t,'energy span',np.ptp(z.sum(1)/2),'flux',err,'logdet span',np.ptp(ld))
    m=np.ones((1,n))*2.5; z,l,t,err,ld=calc(m); assert abs(t[0]-1)<1e-12; print('uniform matched lead T',t[0],err)
if __name__=='__main__':
    for n in [8,12]:
        for r in [1.5,2,4]:binary(n,r)
    controls()
~~~

Physical prediction: prepare identical mass multisets with mobile isotope labels and equal springs, measure equilibrium domain-wall statistics at varying temperature and, after freezing, transmission with identical leads. In the classical harmonic approximation the equilibrium arrangements are exactly uniform even when their measured scattering differs. Quantum fluctuations bias toward clustering in the tested finite rings, not toward the higher-transmission alternating configurations. Actual isotopic diffusion barriers, anharmonicity, chemistry, thermal contact, finite coherence and distinct experimental preparation/transport geometry are material limitations. No real-world apparatus, direct exchange dynamics, thermodynamic limit, arithmetic-specific law or broad falsification demonstrated.

RESUME HERE / manager handoff: AS33 completes M28 composition assignment. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for classical determinant obstruction, high-temperature quantum term, exact finite lead flux and executed finite controls. RETIRED classical harmonic mass-only rearrangement as autonomous universal arithmetic selector; quantum harmonic feedback gives ordinary material-dependent clustering, not an arithmetic selection result. Independent manager audit requested. No substantial new fundamental discovery notification. P1 OPEN. Next only on distinct manager assignment or a new physically justified non-harmonic material mechanism with a genuinely independent discriminator, not another fitted composition sweep. Old research, gates, schedules and protected workflows unchanged.


## AS34 — classical nonlinear composition selection and finite-amplitude energy transfer (2026-12-02)

Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL.md, complete owned lane blob 3d2d8877bdaa6d1652f6a1b9e596aa091c99ee27, BOARD blob 84d09393e1ad40c265b0e2129ca1a9ec0e1e5a5d, latest P-M29 assignment: independent anharmonic composition selection only with physical transport discriminator. AS33 classical harmonic fixed-mass permutation obstruction and AS29 Toda/FPU collisions are antecedents, not duplicates of the present classical nonlinear equilibrium/finite-amplitude receiver comparison. Other peer archives not exhaustively searched; older Cathedral queue not used by explicit independent RH directive. Established FPU energy transport context: Lepri, Livi, Politi, https://arxiv.org/abs/cond-mat/9709156 ; no literature-priority claim. Hypothesis: thermal mechanical fluctuations select a material configuration which also enhances nonlinear energy transport even though all small-amplitude frequencies can be identical. Test reciprocal local interactions, no arithmetic frequencies, golden ratio, primes or zeta amplitudes input.

**Exact extension of AS33, not restricted to harmonicity.** For any classical mass-independent, translation-invariant, confining relative-coordinate potential U(u), with H=sum p_j²/(2m_j)+U(u), fix center of mass and total momentum. On integrating momenta with delta(sum p), the mass factor is proportional to sqrt(prod m_j / sum m_j) (Gaussian total momentum has variance sum m_j/beta). Use center coordinate and N-1 relative coordinates: translation coordinate integration is removed and the remaining Jacobian is independent of mass permutation (for a chain use X=sum m_j u_j/sum m_j and bond differences). Position integral then independent of the permutation as well. Thus annealed equilibrium at fixed mass multiset is uniform over all permutations for arbitrary classical nonlinear U, not only the quadratic potential in AS33. Assumes position domain/constraints are mass independent after quotienting translations, no additional mass-dependent forces or measure, canonical equilibrium rather than kinetics. Does not extend automatically to quantum, microcanonical time averages of nonergodic dynamics or external mass-dependent traps. It is a standard classical factorization, not an arithmetic law.

**New model with species-dependent nonlinearity**: open N-site chain, mobile binary labels s_j in {0,1} with fixed counts N/2, equal masses m and equal harmonic stiffness K. For frozen labels, V_j(r)=K r²/2+G_j r⁴/4, r=u_(j+1)-u_j, G_j=G_like or G_unlike, both positive. Use units m0,K0,L0, E0=K0 L0², time sqrt(m0/K0), g=G L0²/K0, b=beta E0, dimensionless m=m_phys/m0; set K/K0=1. All frozen compositions have identical tangent normal frequencies when masses equal: omega_k=2 sqrt(K/m) sin(pi k/(2N)), k=1..N-1. No equilibrium harmonic ordering or new logarithmic spectrum. Annealed preparation allows adjacent label swaps with symmetric proposals and detailed balance against the free energy after vibrational equilibration, not derived microscopic exchange kinetics; then freeze labels and cool to u=0 before injecting controlled pulse. Heat bath preparation and cooling not simulated. Open chain chosen to avoid a periodic bond closure constraint; all N-1 bond coordinates are independent after removing translation. Exact equilibrium weight of a label string is proportional to z(g_unlike,b)^w z(g_like,b)^(N-1-w), w=number unlike neighboring bonds and z(g,b)=integral exp[-b(r²/2+g r⁴/4)]dr. d_g log z= -b <r^4>/4 <0. Hence the softer bond is favored entropically, sign reverses when material coefficients swapped, and no unique universal composition is selected. At b→infinity z~sqrt(2pi/b) independent of g; b→0, g>0 fixed, z~constant*(bg)^(-1/4), finite bond weight ratio set by calibrated material coefficients. These are equilibrium statements, not a proof of relaxation or zero-temperature quantum order.

Independent receiver: freeze s, prepare rest coordinates and equal opposite momenta on first two sites, chosen so initial total energy E and total momentum zero for each mass profile. Derive local energy e_j=p_j²/(2m_j)+(V_(j-1)+V_j)/2, with absent end bonds zero. Let f_j=V'_j(r), v_j=p_j/m_j, F_j=f_j-f_(j-1); direct differentiation gives de_j/dt=J_(j-1)-J_j, J_j=-f_j(v_j+v_(j+1))/2. Thus right-half energy equals integrated signed local current across the middle bond for zero initial right-half energy. Measure R=E_right(t=N/2+1)/E in dimensionless time (chosen fixed before execution, not optimized; finite-time receiver, not asymptotic conductivity or irreversible transmission). This observable is independent of the annealed free-energy weighting. Control low excitation E=.02, nonlinear E=2, matched uniform bond, swapped coefficients, reduced contrast, mass-only arbitrary anharmonic potential, 32 permutations of each generic power-law coefficient multiset with sorted control. No prime-specific target fitting.

Executed local Python /tmp/as34.py. First run failed at integer mass-array cast in mass-only control after completing N=10 equal-mass cases; corrected by explicitly converting m to float and reran full script to exit 0. Enumerated all 252 and 924 fixed-count strings N=10 and 12, five coefficient pairs, two pulse energies, dt=.01/.005; mass-only control and 264 power-law cases at fine step. Total 24,960 trajectories including both refinements and repeated identical profiles; not independent physical trials. Max fine-step relative energy drift 5.03123e-5; independently integrated current discrepancy 3.36057e-5 of injected energy; max total momentum residual 2.87629e-14; max coarse/fine receiver difference 1.48509e-4. No assertion failures after dtype correction. Local numerical convergence is not a rigorous global error bound. No lab or independent CI run claimed.

N=12, b=.1, like/unlike g=.25/4: mean walls 4.52433413 vs uniform 6; swapped gives 7.47566587. At b=10 means 5.62850587 and 6.37149413; uniform g=1 gives exactly 6. Maximum configuration probability .01148167 at b=.1, so no unique arrangement. E=2 mean receiver R for .25/4: uniform .12890817, annealed .12271437; swapped 4/.25: uniform .12129382, annealed .11739259. For lower contrast .25/1: uniform .08814300, annealed .09326963; swapped 1/.25: uniform .09396766, annealed .09931691. Both signs of the effect appear without changing the tangent frequencies. At E=.02 and .25/4, uniform .13659050, annealed .13596118; matched g=1 R=.13470599 (E=.02), .05878516 (E=2). N=10 E=2 .25/4 gives .16379478 uniform vs .16121615 annealed, swapped 4/.25 gives .15263429 vs .15485979: size-dependent sign for swapped high contrast. N=12 mass-only g=1, masses 1 and 3: uniform walls exactly 6 but receiver ranges .00018606936 to .41084676681. Generic power-law exponents .5,1,2,4 N=12 random-permutation mean R=.04578932,.07913005,.09603015,.07750353; sorted R=.90986417,.30898682,.15873490,.13112273. Sorted profiles are not thermodynamic ensembles, and contrasts are external material inputs. Thus passive entropic selection does not universally enhance finite-amplitude transfer, and mass-only kinetics differs despite no equilibrium order. No evidence of arithmetic selection, zeta modes or RH threshold.

Reproduce with OPENBLAS_NUM_THREADS=1 python as34.py. Executed source:
~~~python
import numpy as np
from itertools import combinations
from scipy.integrate import quad
from scipy.special import logsumexp

def logbond(g,b):
    # x=sqrt(b)*r, common factor 1/sqrt(b) omitted
    return np.log(2*quad(lambda x: np.exp(-x*x/2-g*x**4/(4*b)),0,np.inf,epsabs=1e-12)[0])

def pulse(g,m,E,dt):
    g=np.asarray(g); m=np.broadcast_to(np.asarray(m,float),(len(g),g.shape[1]+1)); n=m.shape[1]; j=n//2-1
    t=n/2+1; steps=round(t/dt); dt=t/steps
    u=np.zeros_like(m); p=u.copy(); p[:,0]=np.sqrt(2*E/(1/m[:,0]+1/m[:,1])); p[:,1]=-p[:,0]
    def fields(u):
        r=np.diff(u,axis=1); f=r+g*r**3; F=np.zeros_like(u); F[:,:-1]+=f; F[:,1:]-=f
        return f,F,r*r/2+g*r**4/4
    def obs(p,f,V):
        K=p*p/(2*m); v=p/m
        return K.sum(1)+V.sum(1),K[:,j+1:].sum(1)+V[:,j+1:].sum(1)+V[:,j]/2,-f[:,j]*(v[:,j]+v[:,j+1])/2
    f,F,V=fields(u); H,R,J=obs(p,f,V); R0=R.copy(); Q=np.zeros(len(g)); drift=0; mom=0
    for k in range(steps):
        p+=dt/2*F; u+=dt*p/m; f,F,V=fields(u); p+=dt/2*F
        H,R,Jnew=obs(p,f,V); Q+=dt*(J+Jnew)/2; J=Jnew
        drift=max(drift,np.max(abs(H/E-1))); mom=max(mom,np.max(abs(p.sum(1))))
    flux=np.max(abs(R-R0-Q))/E
    return R/E,drift,flux,mom

def run():
    rng=np.random.default_rng(20261202); count=0
    for n in [10,12]:
        ids=np.array(list(combinations(range(n),n//2))); s=np.zeros((len(ids),n),int); s[np.arange(len(ids))[:,None],ids]=1; unlike=s[:,1:]!=s[:,:-1]; walls=unlike.sum(1); m=np.ones_like(s,float)
        for gl,gu in [(.25,4),(4,.25),(1,1),(.25,1),(1,.25)]:
            g=np.where(unlike,gu,gl); lw=np.array([logbond(gu,b)-logbond(gl,b) for b in [.1,1,10]])[:,None]*walls; P=np.exp(lw-logsumexp(lw,axis=1)[:,None]); print('ensemble',n,gl,gu,'wall means',P@walls,'uniform',walls.mean(),'maxprob',P.max(1))
            for E in [.02,2.]:
                R,d,f,pm=pulse(g,m,E,.01); R2,d2,f2,pm2=pulse(g,m,E,.005); count+=2*len(g); print('pulse',E,'uniform',R2.mean(),'weighted',P@R2,'range',R2.min(),R2.max(),'cluster',R2[walls==1].mean(),'alternating',R2[walls==n-1].mean(),'drift',d2,'flux',f2,'momentum',pm2,'refine',max(abs(R-R2)))
                assert d2<.002 and f2<.002 and pm2<1e-10 and max(abs(R-R2))<.002
        # mass-only equal potential, identical annealed weights by exact identity; transport still depends on mass
        g=np.ones_like(unlike,float); m=1+2*s; R,d,f,pm=pulse(g,m,2,.005); count+=len(g);print('mass-only',n,'uniform walls',walls.mean(),'receiver range',R.min(),R.max(),'drift',d,'flux',f,'momentum',pm);assert d<.002 and f<.002 and pm<1e-10
        # random bond order at fixed generic power-law coefficient multisets; no label equilibrium inferred
        for a in [.5,1,2,4]:
            v=.25+3.75*np.linspace(0,1,n-1)**a; g=np.stack([rng.permutation(v) for _ in range(32)]+[v]); R,d,f,pm=pulse(g,np.ones((1,n)),2,.005); count+=len(g);print('power',n,a,'random mean/range',R[:-1].mean(),R[:-1].min(),R[:-1].max(),'sorted',R[-1],'drift',d,'flux',f,'momentum',pm);assert d<.002 and f<.002 and pm<1e-10
    print('trajectory count including refinements',count)
if __name__=='__main__':run()
~~~

Physical prediction: identical harmonic springs and equal masses but independently calibrated different quartic stiffness by neighboring species; measure thermal composition before freezing, then apply equal opposite impulse pair and calorimetric right-half energy at fixed time. Switching the softer bond type reverses wall bias; changes to quartic coefficients affect nonlinear transport despite identical tangent spectra. Preparation assumes fully equilibrated mobile labels and independent cooling without label rearrangement. Finite boundaries, real material chemistry, nonlinear damping, microscopic label exchange, thermodynamic limit and quantum anharmonicity not modeled. The result is a specific equilibrium/transport separation, not a general falsification of RH physics or a new fundamental physical discovery.

RESUME HERE / manager handoff: AS34 completes P-M29 conditional anharmonic assignment. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for classical permutation factorization, open-chain annealed bond integral, local energy continuity and executed finite controls. RETIRED / SUPERSEDED: mass-only classical nonlinear equilibrium as universal selector under stated constraints; species-dependent quartic entropy/transport alone not a universal arithmetic selector. No user-facing substantial-discovery notification warranted. P1 OPEN, prior evidence, existing schedules and protected workflows unchanged. Next only distinct manager assignment or a genuinely new mechanism with independent observable, not more composition permutations. Manager audit requested.


## AS35 — conservation-constrained composition memory and independent pulse receiver (2026-12-03)

P-M30 assignment: audit AS34 and identify a genuinely new composition constraint rather than another generic annealed sweep. Preflight AGENTS 8db0201d, continuity protocol, owned lane bc5214fdd7ae03a2aa9a838bf33bc6cf4f382406, BOARD c7ad2dba, PRIME_GEOMETRY b16a4a23; no dipole-conserving/pair-hopping/fragmentation match in these three checked files. Other peer archives not exhaustively searched; Cathedral queue is not this independent RH lane. Established background: Sala et al. https://arxiv.org/abs/1904.04266 ; Lydzba et al. https://arxiv.org/abs/2401.17097 ; no novelty claim for fragmentation.

AS34 analytical audit: with r=u_(i+1)-u_i, f=V'(r), dot r=v_(i+1)-v_i and dot p_i=f_i-f_(i-1), differentiate e_i=p_i²/(2m_i)+(V_(i-1)+V_i)/2 to obtain dot e_i=J_(i-1)-J_i with J_i=-f_i(v_i+v_(i+1))/2, so the stated receiver identity and sign are correct. The first pulse deposits no energy in the right half for N>=8. The canonical momentum constrained integral has mass factor sqrt(prod m/sum m), independent of permutations; this assumes the stated translational quotient and mass-independent configuration measure, not nonergodic time averages. The exact annealed bond factor requires open boundaries and independent bonds. The prior numeric receipt is not an independent full rerun; the pulse integrator below independently reimplements the conservation test.

New hypothesis: a physically constrained material exchange may preserve preparation memory in a mechanical energy receiver even if total composition, dipole and sublattice populations agree. Native effective label exchange on an open integer-spaced chain: 1001 <-> 0110, corresponding to the Hermitian pair-exchange term J(|1001><0110|+h.c.). Each move exactly conserves Q=sum s_j, D=sum j*s_j and even-site occupation Q_e; J has energy units, physical dipole is a times D for lattice spacing a (times charge if applicable). These conserved quantities are not sufficient to identify a connected component; diagonal interactions do not join components. For classical symmetric exchange in contact with an infinite-temperature bath, the uniform distribution on an accessible component is stationary; connectivity gives a unique stationary distribution on each finite component for positive continuous-time rates. Quantum coherent hopping shares the exact invariant subspaces but does not imply uniform equilibration. The constraint is a model premise, not a derived universal microscopic law. The independent receiver freezes labels and prepares the AS34 mechanical pulse with E=2, K=1 and dimensionless time T=N/2+1; equal opposite momenta enforce P=0. Two species have equal mass and different quartic neighboring stiffness .25/4 or swapped 4/.25, or mass-only m=1,3 and uniform quartic stiffness. Mechanical evolution is reciprocal, autonomous and energy-conserving after the freeze. This is a two-stage preparation/readout protocol, not a joint autonomous matter-field Hamiltonian. The finite time receiver is not DC conductivity.

Exact discriminator: uniform sampling within each accessible component gives mean receiver R_C. Across uniform initial states, the variance of these conditional means divided by total receiver variance is the fraction B of preparation-dependent receiver variation remaining after complete uniform within-component equilibration (not a claim of quantum equilibration). B is between zero and one by total variance. Controls: random partitions of the same size profile (128 seeded permutations), extended pair exchange within span six with all three charges held fixed, generic spatial power-law quartic profiles with 32 permutations per exponent and size. Graph enumeration uses all half-filled strings with D=N(N-1)/4 and Q_e=N/4, so even trivial conserved charges cannot explain component differences. No primes, golden pitch or zeta amplitudes supplied. Physical prediction: compare preparation-specific ensemble receiver means after label exchange equilibration; changing accessible exchange range changes protection. At N=16, nearest exchange gives B=.492,.742,.844 for quartic, mass and swapped; longer exchange gives .000804,.001457,.007325, respectively. Random size-matched null maxima for nearest exchange .328,.407,.341. At N=20, graph components 513 versus 27 and largest component 252 versus 3612 out of 3656. Thus range changes receiver memory despite matching conserved charges; no universal arithmetic law. No prime-log spectrum measured, no evidence of arithmetic selection, and no broad falsification. Random partition is a statistical null, not a realizable exchange Hamiltonian; generic stiffness controls are independent pulse transport controls, not annealed label models. Laboratory, coherent many-body relaxation, finite-temperature exchange rates, and thermodynamic scaling remain unverified. The graph enumeration N=20 is not a pulse simulation at that size.

Executed twice in local JavaScript V8, 3072 trajectories per execution including refinement and controls. First execution succeeded numerically but write rejected because an unsupported argument was passed to update_file; corrected on retry. Complete numeric receipt (random controls deterministic given seed; values around 1e-32 are roundoff for single-component cases):
~~~json
{
  "graphs": [
    {
      "n": 8,
      "span": 4,
      "states": 8,
      "components": 3,
      "frozen": 2,
      "largest": 6,
      "edges": 6,
      "moves": 5
    },
    {
      "n": 8,
      "span": 6,
      "states": 8,
      "components": 1,
      "frozen": 0,
      "largest": 8,
      "edges": 14,
      "moves": 11
    },
    {
      "n": 12,
      "span": 4,
      "states": 48,
      "components": 13,
      "frozen": 6,
      "largest": 20,
      "edges": 48,
      "moves": 9
    },
    {
      "n": 12,
      "span": 6,
      "states": 48,
      "components": 3,
      "frozen": 2,
      "largest": 46,
      "edges": 116,
      "moves": 23
    },
    {
      "n": 16,
      "span": 4,
      "states": 390,
      "components": 81,
      "frozen": 36,
      "largest": 70,
      "edges": 472,
      "moves": 13
    },
    {
      "n": 16,
      "span": 6,
      "states": 390,
      "components": 5,
      "frozen": 4,
      "largest": 386,
      "edges": 1246,
      "moves": 35
    },
    {
      "n": 20,
      "span": 4,
      "states": 3656,
      "components": 513,
      "frozen": 142,
      "largest": 252,
      "edges": 5314,
      "moves": 17
    },
    {
      "n": 20,
      "span": 6,
      "states": 3656,
      "components": 27,
      "frozen": 16,
      "largest": 3612,
      "edges": 14466,
      "moves": 47
    }
  ],
  "pulses": [
    {
      "n": 8,
      "mode": "quartic",
      "span4": {
        "Rmean": 0.07756319095520897,
        "Rmin": 0.013553485286848809,
        "Rmax": 0.2216528731245039,
        "componentMeanMin": 0.029533296898777334,
        "componentMeanMax": 0.2216528731245039,
        "between": 0.9513323569462516,
        "nullMean": 0.279557394804488,
        "nullMin": 0.013732750486599494,
        "nullMax": 0.9513323569462516,
        "nullGE": 3
      },
      "span6": {
        "Rmean": 0.07756319095520897,
        "Rmin": 0.013553485286848809,
        "Rmax": 0.2216528731245039,
        "componentMeanMin": 0.07756319095520897,
        "componentMeanMax": 0.07756319095520897,
        "between": 0,
        "nullMean": 4.7571419234317504e-33,
        "nullMin": 0,
        "nullMax": 2.647452896518538e-32,
        "nullGE": 128
      }
    },
    {
      "n": 8,
      "mode": "mass",
      "span4": {
        "Rmean": 0.08383431295547511,
        "Rmin": 0.002281965485870166,
        "Rmax": 0.3622516432735216,
        "componentMeanMin": 0.002281965485870166,
        "componentMeanMax": 0.3622516432735216,
        "between": 0.8710468950499011,
        "nullMean": 0.3328867308641651,
        "nullMin": 0.0029287612104708714,
        "nullMax": 0.9151356382361685,
        "nullGE": 22
      },
      "span6": {
        "Rmean": 0.08383431295547511,
        "Rmin": 0.002281965485870166,
        "Rmax": 0.3622516432735216,
        "componentMeanMin": 0.08383431295547512,
        "componentMeanMax": 0.08383431295547512,
        "between": 1.480872833395697e-32,
        "nullMean": 7.982830117523687e-33,
        "nullMin": 0,
        "nullMax": 5.923491333582788e-32,
        "nullGE": 63
      }
    },
    {
      "n": 8,
      "mode": "swapped",
      "span4": {
        "Rmean": 0.21958622296095648,
        "Rmin": 0.014795145511591027,
        "Rmax": 0.3392348684797535,
        "componentMeanMin": 0.014795145511591027,
        "componentMeanMax": 0.2878499154440783,
        "between": 0.8853429303774079,
        "nullMean": 0.31957622441062145,
        "nullMin": 0.00009016197064391005,
        "nullMax": 0.8853429303774079,
        "nullGE": 5
      },
      "span6": {
        "Rmean": 0.21958622296095648,
        "Rmin": 0.014795145511591027,
        "Rmax": 0.3392348684797535,
        "componentMeanMin": 0.21958622296095645,
        "componentMeanMax": 0.21958622296095645,
        "between": 4.878779536569828e-32,
        "nullMean": 1.982004186731494e-32,
        "nullMin": 0,
        "nullMax": 1.9515118146279312e-31,
        "nullGE": 43
      }
    },
    {
      "n": 12,
      "mode": "quartic",
      "span4": {
        "Rmean": 0.06661348680804986,
        "Rmin": 0.0014763583976766552,
        "Rmax": 0.2916004415130852,
        "componentMeanMin": 0.007967567329445441,
        "componentMeanMax": 0.2916004415130852,
        "between": 0.7442459205299925,
        "nullMean": 0.25026118033585776,
        "nullMin": 0.09048113766823497,
        "nullMax": 0.47135436022800614,
        "nullGE": 0
      },
      "span6": {
        "Rmean": 0.06661348680804986,
        "Rmin": 0.0014763583976766552,
        "Rmax": 0.2916004415130852,
        "componentMeanMin": 0.06436306197791412,
        "componentMeanMax": 0.11837325790117248,
        "between": 0.014771985179549658,
        "nullMean": 0.036991230643660916,
        "nullMin": 0.010126345715090669,
        "nullMax": 0.2017733184057803,
        "nullGE": 120
      }
    },
    {
      "n": 12,
      "mode": "mass",
      "span4": {
        "Rmean": 0.020877247370332152,
        "Rmin": 0.00018864684219082283,
        "Rmax": 0.26538315210411567,
        "componentMeanMin": 0.00020603653227939029,
        "componentMeanMax": 0.1947215911229252,
        "between": 0.7518690577115635,
        "nullMean": 0.27084142863680416,
        "nullMin": 0.04537471772545836,
        "nullMax": 0.9369646819480377,
        "nullGE": 2
      },
      "span6": {
        "Rmean": 0.020877247370332152,
        "Rmin": 0.00018864684219082283,
        "Rmax": 0.26538315210411567,
        "componentMeanMin": 0.00020603653227939029,
        "componentMeanMax": 0.035377710460279155,
        "between": 0.004703870114994624,
        "nullMean": 0.043745782584129665,
        "nullMin": 0.0005736096313465984,
        "nullMax": 0.460607986287334,
        "nullGE": 62
      }
    },
    {
      "n": 12,
      "mode": "swapped",
      "span4": {
        "Rmean": 0.13163908140778222,
        "Rmin": 0.0045585522180584094,
        "Rmax": 0.5259440638408399,
        "componentMeanMin": 0.0045585522180584094,
        "componentMeanMax": 0.5259440638408399,
        "between": 0.7747408329844256,
        "nullMean": 0.26426152053173174,
        "nullMin": 0.09208229620479984,
        "nullMax": 0.5935797156413481,
        "nullGE": 0
      },
      "span6": {
        "Rmean": 0.13163908140778222,
        "Rmin": 0.0045585522180584094,
        "Rmax": 0.5259440638408399,
        "componentMeanMin": 0.0045585522180584094,
        "componentMeanMax": 0.13716432180733537,
        "between": 0.050359228535023795,
        "nullMean": 0.04621135782709916,
        "nullMin": 0.00009861333916641778,
        "nullMax": 0.25876228561756154,
        "nullGE": 15
      }
    },
    {
      "n": 16,
      "mode": "quartic",
      "span4": {
        "Rmean": 0.05809444699153925,
        "Rmin": 0.0003238107479015367,
        "Rmax": 0.49939612126430705,
        "componentMeanMin": 0.0003711490090144394,
        "componentMeanMax": 0.3186344562930252,
        "between": 0.49195252299429515,
        "nullMean": 0.20503068397816798,
        "nullMin": 0.114281000240384,
        "nullMax": 0.3283185904003391,
        "nullGE": 0
      },
      "span6": {
        "Rmean": 0.05809444699153925,
        "Rmin": 0.0003238107479015367,
        "Rmax": 0.49939612126430705,
        "componentMeanMin": 0.057864871836036606,
        "componentMeanMax": 0.09047533836882231,
        "between": 0.000803799650391357,
        "nullMean": 0.010906148636650074,
        "nullMin": 0.0010898185833033362,
        "nullMax": 0.0775210530175813,
        "nullGE": 128
      }
    },
    {
      "n": 16,
      "mode": "mass",
      "span4": {
        "Rmean": 0.0029783564002705,
        "Rmin": 0.00006739584781671375,
        "Rmax": 0.04749797539992008,
        "componentMeanMin": 0.00007043079775822191,
        "componentMeanMax": 0.047497970098053566,
        "between": 0.7422861128195589,
        "nullMean": 0.21117501919703682,
        "nullMin": 0.10241454330365109,
        "nullMax": 0.4070624476877171,
        "nullGE": 0
      },
      "span6": {
        "Rmean": 0.0029783564002705,
        "Rmin": 0.00006739584781671375,
        "Rmax": 0.04749797539992008,
        "componentMeanMin": 0.00008849464298495839,
        "componentMeanMax": 0.005736381488681462,
        "between": 0.0014566419775621869,
        "nullMean": 0.010933409592643878,
        "nullMin": 0.00043311451825634177,
        "nullMax": 0.10368693046733427,
        "nullGE": 52
      }
    },
    {
      "n": 16,
      "mode": "swapped",
      "span4": {
        "Rmean": 0.0842642744648308,
        "Rmin": 0.00032437435723040655,
        "Rmax": 0.5000245952324848,
        "componentMeanMin": 0.00032437435723040655,
        "componentMeanMax": 0.5000245952324848,
        "between": 0.8439676145974697,
        "nullMean": 0.2057927689531127,
        "nullMin": 0.11891737177919913,
        "nullMax": 0.3414845793367733,
        "nullGE": 0
      },
      "span6": {
        "Rmean": 0.0842642744648308,
        "Rmin": 0.00032437435723040655,
        "Rmax": 0.5000245952324848,
        "componentMeanMin": 0.00032437435723040655,
        "componentMeanMax": 0.08512774151705035,
        "between": 0.007325042954117877,
        "nullMean": 0.01127520643630118,
        "nullMin": 0.0001082953367184707,
        "nullMax": 0.06474395943720043,
        "nullGE": 41
      }
    }
  ],
  "controls": [
    {
      "n": 8,
      "a": 0.5,
      "randomMean": 0.2554780063931738,
      "randomMin": 0.023749037401442387,
      "randomMax": 0.9089624694004499,
      "sorted": 0.7946677106623661
    },
    {
      "n": 8,
      "a": 1,
      "randomMean": 0.1808687830730703,
      "randomMin": 0.013878607866404604,
      "randomMax": 0.8687015191646859,
      "sorted": 0.4864366993980105
    },
    {
      "n": 8,
      "a": 2,
      "randomMean": 0.2834717428249917,
      "randomMin": 0.013109526218835654,
      "randomMax": 0.8383368185422393,
      "sorted": 0.30843827485454894
    },
    {
      "n": 8,
      "a": 4,
      "randomMean": 0.225128112644554,
      "randomMin": 0.012388158140142531,
      "randomMax": 0.6290060636155453,
      "sorted": 0.24688122390601025
    },
    {
      "n": 12,
      "a": 0.5,
      "randomMean": 0.1614425332508091,
      "randomMin": 0.0022157872547545997,
      "randomMax": 0.9483411443750072,
      "sorted": 0.9098641677866737
    },
    {
      "n": 12,
      "a": 1,
      "randomMean": 0.15616263698505944,
      "randomMin": 0.0011486022733645431,
      "randomMax": 0.7379194242544406,
      "sorted": 0.3089868184093333
    },
    {
      "n": 12,
      "a": 2,
      "randomMean": 0.12293691806001161,
      "randomMin": 0.00445314875186187,
      "randomMax": 0.7679163467050272,
      "sorted": 0.1587348983639522
    },
    {
      "n": 12,
      "a": 4,
      "randomMean": 0.09645373073552066,
      "randomMin": 0.003019036660130801,
      "randomMax": 0.41211640597450966,
      "sorted": 0.13112272524956545
    },
    {
      "n": 16,
      "a": 0.5,
      "randomMean": 0.07053922030794575,
      "randomMin": 0.0007068231201244783,
      "randomMax": 0.868375075662564,
      "sorted": 0.8472003028112963
    },
    {
      "n": 16,
      "a": 1,
      "randomMean": 0.12171093614739235,
      "randomMin": 0.0005510782199009366,
      "randomMax": 0.7934654271459345,
      "sorted": 0.18310055694331526
    },
    {
      "n": 16,
      "a": 2,
      "randomMean": 0.06563531983441734,
      "randomMin": 0.001361782524011148,
      "randomMax": 0.5158797395068169,
      "sorted": 0.0852444337157508
    },
    {
      "n": 16,
      "a": 4,
      "randomMean": 0.04774299626008462,
      "randomMin": 0.004568870418224029,
      "randomMax": 0.17814587376935714,
      "sorted": 0.07432869432301485
    }
  ],
  "count": 3072,
  "maxDrift": 0.00020245307731037165,
  "maxFlux": 0.00004593206573316744,
  "maxMomentum": 2.4977235880052176e-14,
  "maxRefine": 0.00011630726439681993
}
~~~

Executable source: save as as35.js and run node as35.js.
~~~javascript
function experiment(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let seed=20261203;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 function graph(n,span){
  const D=n*(n-1)/4,states=[];
  for(let x=0;x<2**n;x++){let c=0,d=0,e=0;for(let j=0;j<n;j++)if((x>>j)&1){c++;d+=j;e+=1-j%2}if(c===n/2&&d===D&&e===n/4)states.push(x)}
  const map=new Map(states.map((s,i)=>[s,i])),edges=states.map(()=>[]),moves=[];
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++)if(d-a<span&&a+d===b+c&&(a%2+d%2===b%2+c%2))moves.push([(1<<a)|(1<<d),(1<<b)|(1<<c)]);
  for(let i=0;i<states.length;i++)for(const [a,b] of moves){const v=states[i]&(a|b);if(v===a||v===b){const j=map.get(states[i]^a^b);assert(j!==undefined,"conservation");edges[i].push(j)}}
  const seen=new Set(),comps=[];
  for(let i=0;i<states.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(const k of edges[q[j]])if(!seen.has(k)){seen.add(k);q.push(k)}comps.push(q)}
  assert(comps.reduce((a,c)=>a+c.length,0)===states.length,"partition");
  return {states,comps,moves:moves.length,edges:edges.reduce((a,x)=>a+x.length,0)/2};
 }
 function pulse(g,m,E,dt){
  let n=m.length,j=n/2-1,T=n/2+1,steps=Math.round(T/dt);dt=T/steps;
  let u=new Float64Array(n),p=new Float64Array(n),f=new Float64Array(n-1),F=new Float64Array(n),v=new Float64Array(n-1);
  p[0]=Math.sqrt(2*E/(1/m[0]+1/m[1]));p[1]=-p[0];
  function fields(){F.fill(0);for(let i=0;i<n-1;i++){let r=u[i+1]-u[i];f[i]=r+g[i]*r**3;v[i]=r*r/2+g[i]*r**4/4;F[i]+=f[i];F[i+1]-=f[i]}}
  function obs(){let H=0,R=v[j]/2,P=0;for(let i=0;i<n;i++){let K=p[i]**2/(2*m[i]);H+=K;P+=p[i];if(i>j)R+=K;if(i<n-1){H+=v[i];if(i>j)R+=v[i]}}return [H,R,-f[j]*(p[j]/m[j]+p[j+1]/m[j+1])/2,P]}
  fields();let [H,R,J,P]=obs(),R0=R,Q=0,drift=0,mom=0;for(let k=0;k<steps;k++){for(let i=0;i<n;i++){p[i]+=dt*F[i]/2;u[i]+=dt*p[i]/m[i]}fields();for(let i=0;i<n;i++)p[i]+=dt*F[i]/2;let o=obs();Q+=dt*(J+o[2])/2;[H,R,J,P]=o;drift=Math.max(drift,Math.abs(H/E-1));mom=Math.max(mom,Math.abs(P))}
  return {R:R/E,drift,flux:Math.abs(R-R0-Q)/E,mom};
 }
 const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
 function varianceBetween(y,comps){let mu=mean(y),den=y.reduce((a,b)=>a+(b-mu)**2,0);return comps.reduce((a,c)=>a+c.length*(mean(c.map(i=>y[i]))-mu)**2,0)/den}
 function summary(y,comps){let sizes=comps.map(c=>c.length),b=varianceBetween(y,comps),nulls=[];for(let r=0;r<128;r++){let perm=shuffle(y.map((_,i)=>i)),k=0;nulls.push(varianceBetween(y,sizes.map(s=>{let c=perm.slice(k,k+s);k+=s;return c})))}
 let means=comps.map(c=>mean(c.map(i=>y[i])));return {Rmean:mean(y),Rmin:Math.min(...y),Rmax:Math.max(...y),componentMeanMin:Math.min(...means),componentMeanMax:Math.max(...means),between:b,nullMean:mean(nulls),nullMin:Math.min(...nulls),nullMax:Math.max(...nulls),nullGE:nulls.filter(x=>x>=b).length}}
 let out={graphs:[],pulses:[],controls:[],count:0,maxDrift:0,maxFlux:0,maxMomentum:0,maxRefine:0};
 function track(o){out.count++;out.maxDrift=Math.max(out.maxDrift,o.drift);out.maxFlux=Math.max(out.maxFlux,o.flux);out.maxMomentum=Math.max(out.maxMomentum,o.mom);assert(o.drift<.002&&o.flux<.002&&o.mom<1e-10,"pulse audit");return o.R}
 for(let n of [8,12,16,20]){
  const A=graph(n,4),B=graph(n,6);
  for(const [span,G] of [[4,A],[6,B]]){let sizes=G.comps.map(x=>x.length);out.graphs.push({n,span,states:G.states.length,components:sizes.length,frozen:sizes.filter(x=>x===1).length,largest:Math.max(...sizes),edges:G.edges,moves:G.moves})}
  assert(A.states.every((s,i)=>s===B.states[i]),"same sector");
  if(n>16)continue;
  for(let mode of ["quartic","mass","swapped"]){
   let y=[];
   for(let s of A.states){let bits=Array.from({length:n},(_,j)=>(s>>j)&1),g=Array.from({length:n-1},(_,j)=>mode==="mass"?1:((bits[j]!==bits[j+1])===(mode==="quartic")?4:.25)),m=bits.map(b=>mode==="mass"?1+2*b:1);
    let R=track(pulse(g,m,2,.01)),R2=track(pulse(g,m,2,.005));out.maxRefine=Math.max(out.maxRefine,Math.abs(R-R2));assert(Math.abs(R-R2)<.002,"refinement");y.push(R2)}
   out.pulses.push({n,mode,span4:summary(y,A.comps),span6:summary(y,B.comps)});
  }
  for(let a of [.5,1,2,4]){let g=Array.from({length:n-1},(_,j)=>.25+3.75*(j/(n-2))**a),m=Array(n).fill(1),r=[];for(let k=0;k<32;k++)r.push(track(pulse(shuffle(g),m,2,.005)));out.controls.push({n,a,randomMean:mean(r),randomMin:Math.min(...r),randomMax:Math.max(...r),sorted:track(pulse(g,m,2,.005))})}
 }
 return out;
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite graph enumeration, exact conservation and finite receiver certificate; fragmentation is established literature, this calculation tests a particular receiver not a new fundamental law. No user-facing discovery warranted. P1 OPEN. Manager handoff: distinguish conservation-constrained preparation memory from canonical bias; AS34 analytical audit consistent, complete independent AS34 rerun not performed. The decision to test dipole-constrained exchange was made within the manager's assignment, not a user-specified physical law. No generic further composition sweeps unless independent observable/physical constraint warrants them. Previous evidence and schedules unchanged.


## AS36 — direct quantum density receiver, without frozen material encoding (2026-12-03)

P-M31 assignment: pause fragmentation sweeps; determine whether constrained exchange has a direct observable without encoding the binary pattern in the mechanical material, then retire the family if generic. Preflight: root AGENTS 8db0201d, docs/CONTINUITY_PROTOCOL 61459cfd, BOARD 54756110, owned AS35 d5ecba10, LOG_TIME 161a7293, PRIME_GEOMETRY b603d328. Checked those three specialist records for dynamic structure factor, density moment/commutator and quadrupole form factor; no direct duplicate found (one unrelated q^4 quartic hit). Other specialist archives and historical chats not exhaustively recovered. Initial attempt to read lane-local CONTINUITY_PROTOCOL returned 404; correct root docs protocol retrieved. Established background, not novelty: Feldmeier et al., Phys. Rev. Lett. 125, 245303 (2020), https://doi.org/10.1103/PhysRevLett.125.245303 (higher-moment conservation and anomalous hydrodynamics). The following short-time spectral moment is NOT a derivation of the late-time hydrodynamic exponent.

Hypothesis: direct, pattern-independent density spectroscopy discriminates constrained dynamics from ordinary hopping. Take open N-site homogeneous lattice of spacing a, hard-core mobile identical particles, fixed Q=N/2, energy unit J0 and time unit hbar/J0. Quantum Hamiltonian H/J0=sum_j J_j (|1001><0110|+h.c.) + sum_j K_j (|10><01|+h.c.) + V sum_j n_j n_(j+1). Local moves act as identity on other sites. All couplings real; H Hermitian, exact energy and Q conservation. For K=0, D=sum j*n_j and even-site number are conserved. No binary mass/stiffness map, prepared pattern, primes or zeta amplitudes supplied. Infinite-temperature trace over the entire fixed-Q sector, not a claim of ergodicity within it. Readout R(q)=sum_j exp(i q j)(n_j-Q/N), with q=physical wavenumber times a; a weak spatially sinusoidal probe or density-correlation measurement does not require knowing the preparation pattern. At infinite temperature use symmetric fluctuation spectroscopy, not net absorption (net linear response vanishes in this state). Both quadratures of R can be measured; no apparatus assumed to measure complex density directly.

Define dimensionless S(q,w)=1/d sum_ab |<a|R(q)|b>|² delta(w-(E_a-E_b)), energies dimensionless, d=binom(N,Q), physical angular frequency w*J0/hbar. Exact second moment M2 = Tr([H/J0,R]^dagger [H/J0,R])/d, also -C''(0) for the density autocorrelation with dimensionless time. In the occupation basis R diagonal and each allowed exchange contributes its squared hopping and squared density change. Distinct local flips connect distinct ordered state pairs, so no interference cross-terms in this trace. Pair displacement change = +/-exp(iqj)(1-exp(iq))(1-exp(2iq)); single-hop change = +/-exp(iqj)(1-exp(iq)). Two orientations of each move occur with probabilities p4=2 binom(N-4,Q-2)/d and p2=2 binom(N-2,Q-1)/d. Consequently

M2(q)=16 A sin²(q/2) sin²(q) + 4 B sin²(q/2),
A=p4 sum J_j², B=p2 sum K_j².

This is exact at fixed filling, for any diagonal interaction and arbitrary real hopping amplitudes. For pair-only M2~4A q^4; for ordinary hopping M2~B q². At q=pi pair-only is strictly dark at ALL nonzero transition frequencies, a consequence of even-site-number conservation (not a critical energy threshold). Mixed hopping gives M2(pi)=4B; crossover where both contributions equal is sin²(q)=B/(4A), if B<=4A; for weak leakage q_cross~sqrt(B/(4A)). At N=10 uniform J=1 and K=eps, A=10/9, B=5 eps², so q_cross~1.06066 eps. The fourth/second moment ratio is an independently observable squared frequency averaged with second-moment weights; it need not be protected when M2 is. No inference about zeros or prime multiplicities from the form factor.

Executed Python NumPy/SciPy full Hermitian diagonalization, OPENBLAS_NUM_THREADS=1 python /tmp/as36.py, exit 0. 34 Hamiltonians (N=8,10, sector dimensions 70,252), each at seven q values, 238 spectral moment evaluations; 8 seeded random and 4 power-law profiles per size with matched RMS pair hopping and V=.7; uniform pair, uniform single-hop and 3 mixed controls. All checked Hermiticity, pure-pair charge commutators, static density sum and exact independent second moment. Maximum absolute M2 discrepancy 7.105427357601002e-15. At N=10 q=.025,.05,.1,.2 pair M2 = [1.7356590497019012e-6,2.7748855610017677e-5,.0004425959224377586,.00699344236148111], hop [0.0031248372429741405,.01249739605033755,.0499583472197424,.1993342215875839]. Small-q doubling exponent 3.9988727946875953 vs 1.9997745730292757. Pair-only M2(pi) below numerical roundoff scale (8.81e-30 uniform; controls similar), hop exactly 20 to precision. Mixed eps=.01,.05,.2 gives doubling exponents 3.82359,2.62729,2.05782, and M2(pi)=.002,.05,.8. At q=.2, N=10 pure pair M4/M2=3.68047407647; power controls .5,1,2,4 give 4.72153198433,6.21909790417,9.55628369432,15.97797618894; all power/random control range 4.72153–15.97798. Uniform hop gives .55075602929. At N=8 combined power/random range 4.27692–14.73824. The matched second moments but different higher moments demonstrate lack of protected resonance energy, even under exact conserved charges. At small finite q a large static component arises in open chains because R overlaps conserved D and other operators; do not infer thermodynamic localization from that. No explicit finite-speed continuum limit, probe backreaction, microscopic mechanism enforcing constrained hopping, low-temperature state, or laboratory validation. No arithmetic-specific prediction or prime-log spectrum established.

Executed reproduction:
~~~python
import numpy as np
from itertools import combinations
from scipy.linalg import eigh
from math import comb

def run():
 rng=np.random.default_rng(361203)
 qs=np.array([.025,.05,.1,.2,.4,.8,np.pi]); rows=[]
 for n in (8,10):
  k=n//2; states=[sum(1<<j for j in c) for c in combinations(range(n),k)]; idx={s:i for i,s in enumerate(states)}; d=len(states)
  bits=np.array([[(s>>j)&1 for j in range(n)] for s in states]); D=bits@np.arange(n); even=bits[:,::2].sum(axis=1)
  P=np.exp(1j*np.arange(n)[:,None]*qs); rho=(bits-k/n)@P
  pairP=2*comb(n-4,k-2)/d; hopP=2*comb(n-2,k-1)/d
  cases=[('pair',np.ones(n-3),np.zeros(n-1),0),('hop',np.zeros(n-3),np.ones(n-1),0)]
  for p in (.5,1,2,4):
   a=(np.arange(1,n-2)/(n-3))**p; a/=np.sqrt(np.mean(a*a)); cases.append(('power'+str(p),a,np.zeros(n-1),.7))
  for j in range(8):
   a=rng.uniform(.15,2,n-3); a/=np.sqrt(np.mean(a*a)); cases.append(('random'+str(j),a,np.zeros(n-1),.7))
  for eps in (.01,.05,.2):cases.append(('mixed'+str(eps),np.ones(n-3),np.full(n-1,eps),.7))
  for name,J,K,V in cases:
   H=np.diag(V*(bits[:,:-1]*bits[:,1:]).sum(axis=1).astype(float))
   for i,s in enumerate(states):
    for j,a in enumerate(J):
     if a and ((s>>j)&15) in (6,9): H[i,idx[s^(15<<j)]]=a
    for j,a in enumerate(K):
     if a and ((s>>j)&3) in (1,2): H[i,idx[s^(3<<j)]]=a
   assert np.max(abs(H-H.T))==0
   if not np.any(K):assert np.max(abs(H*(D[:,None]-D)))==0 and np.max(abs(H*(even[:,None]-even)))==0
   E,U=eigh(H); gap=E[:,None]-E; m2=[]; m4=[]; static=[]; zero=[]
   for r in rho.T:
    B=U.T@(r[:,None]*U); W=abs(B)**2/d
    m2.append(np.sum(W*gap**2));m4.append(np.sum(W*gap**4));static.append(np.sum(W));zero.append(np.sum(W[abs(gap)<1e-9]))
    assert abs(np.sum(W)-np.mean(abs(r)**2))<1e-11
   m2=np.array(m2); pred=pairP*np.sum(J*J)*16*np.sin(qs/2)**2*np.sin(qs)**2+hopP*np.sum(K*K)*4*np.sin(qs/2)**2
   err=np.max(abs(m2-pred));assert err<1e-10
   ex=np.log(m2[1]/m2[0])/np.log(2);rows.append(dict(n=n,name=name,m2=m2.tolist(),m4_over_m2=float(m4[3]/m2[3]),static=static[3],zero_fraction=zero[3]/static[3],err=err,exponent=ex))
 return rows
if __name__=='__main__':
 import json
 print(json.dumps(run(),indent=2))
~~~

Physical prediction: use a uniform chain quantum simulator with pair exchange, calibrated independently from density measurement. Sample unbiased fixed-charge preparations, track density correlations in both sine/cosine channels and extract curvature at zero time or second moment of symmetric spectral noise. Compare a small ordinary hopping perturbation with equal RMS pair hopping and calibrated random/power-law controls. The quartic vs quadratic suppression and the exact staggered-density dark channel distinguish the conservation law, but are generic; the nonuniversal weighted frequency exposes the absence of a protected resonance selector. This is a candidate laboratory discrimination of imposed conservation, not evidence for RH as a law.

RESUME HERE / manager handoff: P-M31 assigned direct density discrimination; completed without pattern-encoded material. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact trace and executed finite controls. RETIRED / SUPERSEDED for this constrained-exchange family as an autonomous universal arithmetic selector: moment only measures imposed local conservation and higher spectral moment varies with generic controls. Do not repeat fragmentation or composition sweeps. P1/G1 OPEN; no broad falsification or new fundamental discovery. Next only new manager assignment with independently generated physical observable. Prior evidence, existing schedules and protected workflows unchanged. Independent CI and empirical validation not performed; manager audit requested.


## AS37 — magnetic collective dipole: protected incommensurate lines without arithmetic encoding (2026-12-03)

P-M32 assignment: retire constrained exchange, identify independently justified symmetry supporting noncommensurate lines with a distinct observable before simulating. Preflight root AGENTS 8db0201d, continuity 61459cfd, latest BOARD f300ec7b (P-M32), own AS36 and LOG_TIME 161a7293, PG cc90306e and OBLIGATIONS; searched own/BOARD/OBLIGATIONS for magnetic oscillator, cyclotron, Fock–Darwin, Penning, Kohn, gyroscopic and center-of-mass. Earlier AS33–34 center-of-mass removal concerns mass ordering, AS Calogero breathing is harmonic ladder, P-M7 gyroscopic line/radial field is a different observable. Full other-lane archives and historical conversations not recovered. AS36 retired as directed. Established prior physics: generalized Kohn theorem, e.g. experimental report Gudmundsson et al. (2002), https://iris.landsbokasafn.is/en/publications/excitations-below-the-kohn-mode-fir-absorption-in-quantum-dots/ and Darnhofer et al. (1995) https://doi.org/10.1103/PhysRevB.52.R14376. Not a novelty claim for Kohn modes.

Hypothesis: a genuine collective continuous symmetry can protect noncommensurate physical spectral lines even in interacting nonlinear matter; does protection also choose their values without tuning? Observable is both circular polarizations of the collective electric dipole, not an eigenvalue relabeling or a prepared pair of target frequencies. Consider N identical mass m, charge q, confined planar particles in a common isotropic harmonic trap of angular frequency w0>0 with uniform perpendicular static magnetic field B. Use t in 1/w0, length l from an independent preparation, energy m*w0²*l²; b=qB/(m*w0). Model uses arbitrary reciprocal pair potentials U_ij(|r_i-r_j|), optionally different pair coefficients for distinguishable particles (not identical-particle quantum exchange). Each internal force cancels against its reciprocal; magnetic Lorentz force is perpendicular to velocity and does no work. In dimensionless variables r_i''=-r_i+b J r_i' - sum_j grad_i U_ij, J(x,y)=(y,-x). Energy E=sum (|v_i|²+|r_i|²)/2+sum_{i<j} U_ij conserved. External fields and confinement are prescribed, not dynamically generated. The uniform trap is not translationally invariant; the relative interactions are. Exact collective separation follows by summing, not assuming an interaction-independent spectrum: R''=-R+b J R'. A spatially uniform electric force excites R, with dipole N q R in physical units.

Writing z=R_x+i R_y gives z''+i b z'+z=0. Thus z=c+ exp(i w_- t)+c- exp(-i w_+ t), w_±=(sqrt(b²+4)±b)/2. In dimensional units Omega_+ Omega_-=w0²; Omega_+-Omega_-=qB/m. The ratio Omega_+/Omega_-=(sqrt(b²+4)+b)²/4 strictly increases with b; every positive ratio is accessible for signed b (ratios >=1 for b>=0). Rational ratios occur only on a countable set b=sqrt(r)-1/sqrt(r); incommensurability is generic, not a prime fingerprint. At the independently specified control b=1, w_+=phi and w_-=1/phi, hence phi² ratio, exact even with strong relative interactions. But equality of the two bare rates w0 and qB/m has not been physically selected. Even though the product is protected, the ratio and the dimensionless normalized threshold w_- vary continuously, and the linear dipole has only two lines. A nonlinear function of R might show sums/differences but does not establish log-prime lines or a protected RH threshold. No primes, zeta frequencies, fitted amplitudes or arithmetic labels enter dynamics.

Symmetry-breaking controls: quartic external confinement a sum_i |r_i|⁴/4 adds a force -a mean_i |r_i|² r_i to the collective equation; unequal b_i adds mean_i (b_i-b) J v_i. Both preserve total mechanical energy, but closure fails generally. Unequal b_i is a synthetic charge-to-mass control; mean coordinate is measured, not the charge-weighted physical dipole in this control. A lab can independently measure both circular components of center-of-mass position by imaging, or dipole spectroscopy for equal charges; calibrate trap frequency and magnetic field independently, vary internal interaction while monitoring both circular lines and their product. The exact protected ratio phi² is predicted only at b=1, shifts with b, and protection fails when the common trap or charge-to-mass hypothesis is broken. No finite-speed Maxwell field, radiation damping, quantum/statistical thermodynamic limit or autonomous material field is modeled.

Executed local Python NumPy/SciPy /tmp/as37.py with OPENBLAS_NUM_THREADS=1, exit 0 after one failed spectral peak-selection assertion (initially selected strongest two peaks without polarization; at b=1.3 a stronger sidelobe of the positive-frequency peak masked the weak negative-frequency line. Corrected to independently choose strongest peak in each measured circular channel, no target frequency used, reran complete experiment). 36 trajectories (33 base plus 3 tolerance refinements), N=5, 3 magnetic calibrations b=.7,1,1.3; free, quartic, three generic power profiles p=2,3,5, four independent random positive quartic couplings and two symmetry breaking controls each. No matching of relative energy across different potentials is asserted. Identical initial particle positions/velocities across cases. Full 120 dimensionless time units per run, sampled .05; DOP853 reltol 2e-10 and 2e-12 refinements. Max relative energy range 2.19554372e-8, max pointwise COM error in protected runs 1.14674706e-10; max absolute FFT peak discrepancy .00190910. FFT estimates signed peaks for b=.7 (-1.41126232,.70946611), b=1 (-1.61834973,.61742727), b=1.3 (-1.84077695,.54456318); theoretical (-1.409481005,.709481005), (-1.618033989,.618033989), (-1.842686044,.542686044). Finite-window FFT resolution is limited; zero padding improves grid interpolation, not independent resolution. At b=1 trapbreak peaks (-1.87145656,.69796126), relative L2 trajectory difference 1.43691394; chargebreak peaks (-1.59534002,.61359232), relative difference .24976776. Refined residuals 1.43691393 and .24976777. Across b, trapbreak residual 1.43452509–1.45427613; chargebreak .20408329–.38105134. Same arithmetic-free universal product/difference relations for all symmetry-preserving random and power controls; no independently selected numerical ratio or logarithmic spectrum. No independent CI or empirical execution. 

Executed reproduction:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks

def run():
 rng=np.random.default_rng(371203); n=5; i,j=np.triu_indices(n,1)
 r=rng.normal(0,.45,(n,2));r-=r.mean(0);r+=[.7,-.2]
 v=rng.normal(0,.4,(n,2));v-=v.mean(0);v+=[.1,.35]; y0=np.r_[r.ravel(),v.ravel()]
 rows=[]
 for b in (.7,1.,1.3):
  cases=[('free',np.zeros(len(i)),2.,0.,0.),('uniform',np.ones(len(i))*.2,4.,0.,0.)]
  for p in (2.,3.,5.):cases.append(('power'+str(p),np.full(len(i),.2),p,0.,0.))
  for k in range(4):cases.append(('random'+str(k),rng.uniform(.04,.36,len(i)),4.,0.,0.))
  cases += [('trapbreak',np.full(len(i),.2),4.,.15,0.),('chargebreak',np.full(len(i),.2),4.,0.,.25)]
  for name,K,p,a,d in cases:
   B=b+d*np.linspace(-1,1,n); wplus=(np.sqrt(b*b+4)+b)/2; wminus=1/wplus
   def f(t,y):
    R,V=y.reshape(2,n,2);D=R[i]-R[j];s=np.linalg.norm(D,axis=1);F=-K[:,None]*s[:,None]**(p-2)*D
    A=-R-a*np.sum(R*R,axis=1)[:,None]*R+B[:,None]*V[:,::-1]*[1,-1]
    np.add.at(A,i,F);np.add.at(A,j,-F);return np.r_[V.ravel(),A.ravel()]
   def calc(tol):
    t=np.arange(0,120.0001,.05);sol=solve_ivp(f,(0,120),y0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
    R,V=sol.y.T.reshape(-1,2,n,2).transpose(1,0,2,3);z=R.mean(1)@np.array([1,1j]);zz=V.mean(1)@np.array([1,1j]);c=(zz[0]+1j*wplus*z[0])/(1j*(wminus+wplus));pred=c*np.exp(1j*wminus*t)+(z[0]-c)*np.exp(-1j*wplus*t)
    E=.5*np.sum(V*V+R*R,axis=(1,2))+a/4*np.sum(np.sum(R*R,axis=2)**2,axis=1)+np.sum(K*np.linalg.norm(R[:,i]-R[:,j],axis=2)**p,axis=1)/p
    energy=np.ptp(E)/E[0];err=max(abs(z-pred));assert energy<2e-6
    S=abs(np.fft.fft(z*np.hanning(len(t)),n=32768));w=2*np.pi*np.fft.fftfreq(len(S),.05);pk=find_peaks(S)[0];pk=pk[abs(w[pk])>.1];q=[zpk[np.argmax(S[zpk])] for zpk in (pk[w[pk]<0],pk[w[pk]>0])];freq=w[q];frac=np.linalg.norm(z-pred)/np.linalg.norm(z)
    return dict(b=b,name=name,energy=float(energy),max_error=float(err),residual=float(frac),peaks=freq.tolist(),expected=[-wplus,wminus])
   row=calc(2e-10);rows.append(row)
   if not a and not d:
    assert row['max_error']<2e-6 and max(abs(np.array(row['peaks'])-row['expected']))<.005
   if b==1 and name in ('uniform','trapbreak','chargebreak'):
    ref=calc(2e-12);rows.append(dict(refinement=True,**ref));assert abs(ref['residual']-row['residual'])<2e-6
 return rows
if __name__=='__main__':
 import json
 print(json.dumps(run(),indent=2))
~~~

Manager handoff / RESUME HERE: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this exact classical collective separation and finite local verification; established physics, not a new fundamental discovery. RETIRED / SUPERSEDED as an autonomous arithmetic selector: unlike the passive harmonic-comb obstruction, incommensurate protected lines really do occur, but protection by relative-translation symmetry does not select their ratio. The b=1 golden relationship is conditional on matching two external frequencies, a distinction from AS32's calibrated linear resonator ratio. P1/G1 OPEN. The decision to investigate magnetic dipole was investigator-selected within P-M32, not a user-specified model. Stop magnetic parameter sweeps; next only a distinct independently justified dynamical mechanism that could select dimensionless bare ratios rather than protecting externally set ones. Manager audit requested via this owned shared note. No notification warranted, schedules and prior evidence preserved.


## AS38 — autonomous orbital equilibrium: dimensionless shape modes and stability (2026-12-03)

P-M33 assignment: independently fixed dimensionless bare ratio from equilibrium constraints, with distinct physical observable, not relative translation, local composition or pumped feedback. Read root AGENTS 8db0201d, continuity 61459cfd, current BOARD 096a9973, own AS37 blob 61170630, OBLIGATIONS, CONE_ENERGY, SPIRAL_INTERACTIONS, PRIME_GEOMETRY, SCATTERING; searched relevant records for Routh, Lagrange points, three-body, triangular orbit, central configuration and co-orbital. No direct duplicate found. Earlier AS18–20 breathing experiments and AS37 prescribed magnetic frequencies are different mechanisms. Two guessed board paths and README returned 404 before correct BOARD was located. Other historical archives and Cathedral-specific queue/CI not exhaustively retrieved; independent RH mission takes priority and no old gates touched. Established background: Santoprete, Celestial Mechanics and Dynamical Astronomy 94 (2006), DOI 10.1007/s10569-005-2288-9, https://arxiv.org/abs/0909.4907, general homogeneous Routh criterion. No novelty claim for that criterion.

Hypothesis: a free gravitational central configuration generates its own orbital clock (unlike AS37), and equilibrium geometry plus conservation might select dimensionless internal frequency ratios. Distinct observable: three physical pair separations, measured over orbital time, including growth of a shape perturbation, not receiver postprocessing or arithmetic inputs. Three positive masses with total M, physical potential -G_p sum_{i<j} M_i M_j / r_ij^p, 0<p<2; G_p dimensions L^(p+2)/(M T²); p=1 Newtonian gravity. Equilateral circular orbit of side a, angular frequency Omega²=p G_p M/a^(p+2), obtained by summing pair forces toward barycenter. Normalize lengths by independently measured a, time by 1/Omega, mass by M, energy by M a² Omega²; m_i sum to 1. In rotating coordinates q_i, v_i=q_i', J counterclockwise quarter-turn, q_i''=q_i-2Jv_i-sum_{j != i}m_j(q_i-q_j)/|q_i-q_j|^(p+2). The triangle is an exact stationary solution after removing the barycenter. No external trap, prescribed rotation force, fitted constant, prime log or zeta line. Rotation of coordinates merely measures the inertial isolated orbit; the inertial velocities are v_i+Jq_i. Energy E=sum m_i |v_i+Jq_i|²/2 - sum m_i m_j/(p r_ij^p) and inertial angular momentum H=sum m_i q_i cross (v_i+Jq_i) are conserved.

Exact linear shape calculation: in mass-normalized coordinates, restrict to the 4D relative subspace orthogonal to sqrt(m) in each planar component. Effective displacement Jacobian K=(p+2) sum w_ij w_ij^T, with w_ij having sqrt(m_j)e_ij in slot i and -sqrt(m_i)e_ij in slot j, e_ij=q_i-q_j a unit edge vector. The negative isotropic force derivative cancels the centrifugal term on this relative subspace. K/(p+2) sends radial mass-weighted q to itself, sends Jq to zero, and the radial-rotation plane is J-invariant. Its orthogonal 2D shape plane is also invariant under K and J. Put beta=sum_{i<j}m_i m_j. The rank-one Gram trace is 2; squared trace (trace of the square) is sum(m_i+m_j)^2 + (1/2)beta = 2-(3/2)beta, since edge angle cosine magnitude is 1/2. The two shape eigenvalues of K/(p+2) thus have sum 1 and product 3beta/4. In each invariant 2-plane the gyroscopic characteristic is det(lambda² I+2lambda J-K_2)=lambda^4+(4-tr K_2)lambda²+det K_2. Full reduced characteristic is

lambda²(lambda²+2-p)[lambda^4+(2-p)lambda²+3(p+2)² beta/4].

The first factor is rotation/phase degeneracy, the second is radial epicycle. Strict shape spectral stability for beta<beta_c=(2-p)²/[3(p+2)²]; beta>beta_c has a growing complex quartet. Equality not claimed stable (repeated roots need Jordan analysis), nor is strict spectral stability a nonlinear all-time stability theorem. The shape frequencies in orbital units are nu_±²=[(2-p)±sqrt((2-p)²-3(p+2)² beta)]/2. Thus nu_+²+nu_-²=2-p independent of mass distribution, but their ratio is not selected: with f=beta/beta_c, r=sqrt((1+sqrt(1-f))/(1-sqrt(1-f))). Varying masses spans every r>1 in the strict stable family; in particular r=phi occurs at f=4/5, and r=phi³ at f=1/5, both conditional on selecting a mass invariant, not a new physical selection law. At fixed f all power-law controls have the same ratio function; absolute dimensionless thresholds differ. This is an exact physical stability transition with independently generated clock, not a critical-line proof or a log-prime spectrum.

Executed local Python NumPy/SciPy /tmp/as38.py, OPENBLAS_NUM_THREADS=1, exit 0. 63 independent Hessian constructions (three exponents .5,1,1.5, five fractions f=.2,.5,.9,1.1,2 each, 12 seeded Dirichlet random mass triples and 4 randomized stable mass splits per exponent); 27 nonlinear trajectories and six additional refined trajectories. Direct separation observable compared with a first-order shape eigenmode, no target frequency extraction or fitted amplitude. Maximum normalized characteristic determinant discrepancy 2.788409680873052e-15 at five real test points (not a formal polynomial certificate, analytical derivation above); max relative L2 separation discrepancy 2.412242624080978e-5, max relative energy range 5.594157949373353e-14, angular momentum range 9.243907722611034e-15. For f=.2,.5,.9 the ratios are 4.23606797750,2.41421356237,1.38742588672 for all three exponents. beta_c = .12, .037037037037, .006802721088 for p=.5,1,1.5. At f=1.1, growth rates are .135289755946,.110463623164,.078109577014 in units Omega, with pair separation perturbations reaching 3.04e-5,3.22e-5,3.32e-5; initial projected amplitude 1e-7. At f=2, growth rates .394119380252,.321797126453,.227544930281. Stable trajectories at time 80 remain around 1e-7 with a chosen single eigenmode perturbation. Refined errors at f=.5 were 5.14e-7,6.81e-7,8.99e-7; f=1.1 1.28e-5,1.82e-5,2.41e-5 (finite amplitude nonlinear error remains). Random mass controls were independent synthetic distributions, not physical empirical populations. No long-time nonlinear stability, general relativity, finite-size bodies, radiation, observational data or independent CI execution. Chosen model and perturbations are investigator decisions within assignment.

Reproduction (executed Python):
~~~python
import numpy as np
from scipy.linalg import null_space,eig
from scipy.integrate import solve_ivp
rng=np.random.default_rng(381203)
J=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2); pairs=[(0,1),(0,2),(1,2)]
tri=np.array([[0.,0.],[1.,0.],[.5,np.sqrt(3)/2]])
def test(p,m,simulate=False,tol=2e-11):
 m=np.array(m);m/=m.sum();q=tri-m@tri;B=np.kron(null_space(np.sqrt(m)[None,:]),I);sm=np.repeat(np.sqrt(m),2)
 D=np.zeros((6,6))
 for i,j in pairs:
  d=q[i]-q[j];A=-I+(p+2)*np.outer(d,d)
  D[2*i:2*i+2,2*i:2*i+2]+=m[j]*A;D[2*j:2*j+2,2*j:2*j+2]+=m[i]*A
  D[2*i:2*i+2,2*j:2*j+2]-=m[j]*A;D[2*j:2*j+2,2*i:2*i+2]-=m[i]*A
 K=B.T@(sm[:,None]*D/sm[None,:]+np.eye(6))@B;C=-2*B.T@np.kron(np.eye(3),J)@B
 L=np.block([[np.zeros((4,4)),np.eye(4)],[K,C]])
 ev,U=eig(L); beta=sum(m[i]*m[j] for i,j in pairs);crit=(2-p)**2/(3*(p+2)**2)
 disc=(2-p)**2-3*(p+2)**2*beta
 roots=np.roots([1.,2-p,3*(p+2)**2*beta/4]);expected=np.r_[0,0,1j*np.sqrt(2-p),-1j*np.sqrt(2-p),np.sqrt(roots.astype(complex)),-np.sqrt(roots.astype(complex))]
 err=max(abs(np.linalg.det(x*np.eye(8)-L)-np.prod(x-expected))/max(1,abs(np.prod(x-expected))) for x in (-2.,-.5,0.,.7,1.3))
 assert err<2e-12
 growth=max(ev.real); assert abs(growth-max(expected.real))<2e-7
 ratio=None if disc<0 else np.sqrt((2-p+np.sqrt(disc))/(2-p-np.sqrt(disc)))
 row=dict(p=p,m=m.tolist(),beta=beta,crit=crit,ratio=ratio,growth=growth,err=err)
 if not simulate:return row
 candidates=np.where(ev.imag>1e-5)[0]
 k=min(candidates,key=lambda i:abs(ev[i]-(max(expected,key=lambda z:(z.real,z.imag)) if disc<0 else 1j*np.sqrt((2-p-np.sqrt(disc))/2))))
 lam=ev[k];u=U[:,k];dq=(B@u[:4]/sm).reshape(3,2);dv=(B@u[4:]/sm).reshape(3,2)
 proj=np.array([(q[i]-q[j])@(dq[i]-dq[j]) for i,j in pairs]);assert np.linalg.norm(proj)>1e-5
 a=1e-7/np.linalg.norm(proj);T=min(80.,6/max(lam.real,1e-12));t=np.linspace(0,T,1001)
 def rhs(t,z):
  R,V=z.reshape(2,3,2);F=R-2*V@J.T
  for i,j in pairs:
   d=R[i]-R[j];f=-d/np.linalg.norm(d)**(p+2);F[i]+=m[j]*f;F[j]-=m[i]*f
  return np.r_[V.ravel(),F.ravel()]
 z0=np.r_[(q+a*dq.real).ravel(),(a*dv.real).ravel()];sol=solve_ivp(rhs,(0,T),z0,t_eval=t,method='DOP853',rtol=tol,atol=tol*.001);assert sol.success
 R,V=sol.y.T.reshape(-1,2,3,2).transpose(1,0,2,3);vel=V+R@J.T
 dist=np.array([np.linalg.norm(R[:,i]-R[:,j],axis=1) for i,j in pairs]).T
 E=.5*np.sum(m[None,:,None]*vel**2,axis=(1,2))-sum(m[i]*m[j]/p/dist[:,k]**p for k,(i,j) in enumerate(pairs))
 H=np.sum(m[None,:]*(R[:,:,0]*vel[:,:,1]-R[:,:,1]*vel[:,:,0]),axis=1)
 pred=a*np.real(np.exp(lam*t[:,None])*proj[None,:]);res=np.linalg.norm(dist-1-pred)/np.linalg.norm(pred)
 ed=np.ptp(E)/abs(E[0]);hd=np.ptp(H)/abs(H[0]);assert ed<1e-8 and hd<1e-8 and res<.025
 row.update(res=res,ed=ed,hd=hd,lam=[lam.real,lam.imag],T=T,shape_max=np.max(abs(dist-1)))
 return row
rows=[]
for p in (.5,1.,1.5):
 crit=(2-p)**2/(3*(p+2)**2)
 for f in (.2,.5,.9,1.1,2.):
  b=f*crit;s=(1-np.sqrt(1-3*b))/3
  rows.append(test(p,[1-2*s,s,s],True))
 for _ in range(12):
  m=rng.dirichlet([1.,.3,.3]);rows.append(test(p,m))
 for _ in range(4):
  b=crit*rng.uniform(.15,.8);f=rng.uniform(.1,.9);s=(1-np.sqrt(1-4*(1-f*(1-f))*b))/(2*(1-f*(1-f)))
  rows.append(test(p,[1-s,s*f,s*(1-f)],True))
ref=[]
for p in (.5,1.,1.5):
 for f in (.5,1.1):
  b=f*(2-p)**2/(3*(p+2)**2);s=(1-np.sqrt(1-3*b))/3
  ref.append(test(p,[1-2*s,s,s],True,2e-13))
sims=[r for r in rows if 'res'in r];print('rows',len(rows),'sims',len(sims),'ref',len(ref),'max determinant',max(r['err'] for r in rows),'max residual',max(r['res'] for r in sims+ref),'energy',max(r['ed'] for r in sims+ref),'ang',max(r['hd'] for r in sims+ref))
for r in rows[:5]+rows[21:26]+rows[42:47]:print(r)
for r in ref:print('ref',r['p'],r['beta'],r['res'])
~~~

Physical prediction: infer masses, orbital period and distance separately in a co-orbital gravitational configuration or controlled central-force analogue. Measure small shape librations from all three separations, resolve both shape modes by generic small excitations, and compare squared frequency sum to orbital frequency squared for Newtonian gravity; independently vary mass ratios in analog experiments. Test growth for beta>1/27. Spectral degeneracy at equality, nonlinear stability/resonances, environmental perturbations, inverse-force calibration and finite observational baselines require separate tests. No evidence of prime-specific dynamics in this finite model. Distinct from AS37: orbital clock is generated by forces with no independently applied clock, but conserved masses still set the dimensionless internal ratio. The shape-mode transition is known celestial mechanics. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear result and finite numerical certificate; RETIRED / SUPERSEDED as a universal arithmetic selector. P1/G1 OPEN; manager audit requested. RESUME HERE: no repeat of orbital ratio sweeps, no arithmetic-law promotion. Seek equilibrium that selects the material/mass invariant itself by an independent physical process only if a genuinely distinct observable and manager assignment exist; no reuse of retired composition family. No substantial new discovery or broad falsification; no notification, prior records and schedules unchanged.


## AS39 — charged fluid fragmentation: material invariant selected by surface/capacitance competition (2026-12-03)

Assignment from latest manager BOARD blob 82f66b32: find an independent mechanism selecting the material invariant itself rather than assuming equal masses; no generic gravitational ratios or reuse of retired composition-family mechanism. Read AGENTS 8db0201d, continuity 61459cfd, own AS38 blob 090b40bb, BOARD, OBLIGATIONS a0f1f01a, CONE_ENERGY 66f5f61a, PRIME_GEOMETRY e928fe2f, SCATTERING 9a87e999; searched for charged droplet, Rayleigh fission, liquid drop, fissility, capillary, surface tension, Coulomb fission: no matches in these six research records. Other Cathedral-specific queues/archives not exhaustively retrieved, and no claim of novelty. Known background explicitly checked: Muratov and Novaga, Proc. R. Soc. A 472 (2016), https://doi.org/10.1098/rspa.2015.0808 (classical conducting charged-drop energy ill-posed); Muratov, Novaga and Zaleski, https://arxiv.org/abs/2303.05460 (charge discreteness regularizes the problem). This is a scoped independent calculation and control of an established obstruction, not a new law.

Physical hypothesis: competing surface and electrostatic energy in freely fragmenting charged fluid may select a dimensionless fissility and corresponding capillary resonance frequency without equal masses being imposed. Observable: satellite radii/charges and individual quadrupolar capillary mode frequencies. Model: spherical perfectly conducting droplets at infinite separation (self energy only, no mutual capacitance), common surface tension gamma, surrounding permittivity eps, liquid density rho; fixed total volume 4pi R0^3/3 and charge Q>0. Allow charge redistribution when comparing trial equilibria, not actual instantaneous transfer between isolated droplets. Surface energy 4pi gamma R0^2 times sum r_i^2, r_i=R_i/R0; electrostatic self energy Q_i^2/(8pi eps R_i). For charge fractions y_i, sum y_i=1, volume fractions x_i=r_i^3, sum x_i=1; dimensionless lambda=Q^2/(32pi^2 eps gamma R0^3). All terms have energy units before division. Minimizing the sum of self energies gives y_i=r_i/sum r_j by Cauchy-Schwarz, or equal potential. Reduced energy E=sum x_i^(2/3)+lambda/sum x_i^(1/3). No primes/zeta frequencies or golden target encoded.

In the restricted equal-radius ansatz E(N)=N^(1/3)+lambda N^(-2/3), whose continuous minimum is N=2lambda (if >=1). Equal droplets then each have Rayleigh fissility X_i=Q_i^2/(64pi^2 eps gamma R_i^3)=lambda/(2N)=1/4. Tempting apparent universal material invariant, but the equal ansatz suppresses volume-transfer perturbations. At fixed N, let dx sum to zero. The tangent second derivative of E is [2/9 N^(1/3)(lambda-N)] sum dx_i^2; at N=2lambda it is strictly negative. Thus equal-radius energy optimal count is unstable as an energy minimizer against mass redistribution, even though each individual spherical droplet is below the small smooth quadrupole Rayleigh instability threshold X=1. No statement that separated droplets dynamically exchange mass spontaneously; this is a feasible variation of the equilibrium search, not a time evolution.

Generic power-law null: E=sum x_i^u+lambda/sum x_i^v with 0<v<u<1. Equal ansatz E(N)=N^(1-u)+lambda N^(v-1); stationary count satisfies lambda=(1-u)/(1-v)*N^(2-u-v). On the tangent volume hyperplane, second derivative at equal x is [-u(1-u)N^(2-u)+lambda v(1-v)N^v] sum dx_i^2. Substitute stationary count: (v-u)(1-u)N^(2-u) sum dx_i^2<0. Thus the equal-count variational failure is generic in this exponent class, not arithmetic-specific.

Stronger physical obstruction for ideal continuum: for integer n satellites of radius r=n^(-k), 1/2<k<2/3, and main radius R=(1-n r^3)^(1/3), common-potential charge fractions proportional to radii, all constraints exact. E=R^2+n r^2+lambda/(R+n r) tends to 1 since total satellite volume n^(1-3k) tends to zero, area n^(1-2k) tends to zero and capacitance n^(1-k) diverges. E>1 for every finite admissible partition and Q>0 (sum x^(2/3)>=1 and electrostatic term positive), so no finite global minimizer. Nearly all charge is carried by arbitrarily small-volume satellites; X_main tends to zero, X_sat=lambda/[2r(R+nr)^2] ~ (lambda/2)n^(3k-2) tends to zero as well. For the independently measurable small-amplitude quadrupole mode of each ideal isolated inviscid drop, omega_2^2=8gamma/(rho R_i^3)*(1-X_i), the neutral large-drop frequency tends to sqrt(8gamma/(rho R0^3)), whereas satellite frequencies scale as n^(3k/2), not selected by the equilibrium principle (k is free). This known Rayleigh formula concerns smooth shape modes, not global stability or dynamical fission. The fact that each droplet is eventually subcritical does not repair the collective variational instability. This family requires unbounded separation or domain size in the large-count limit, arbitrarily small radii, continuum charge and comparisons between hypothetical equilibria; finite screening, charge quantization, interfacial physics and actual transfer kinetics could remove it. In particular a minimum radius a=R_min/R0 bounds total capacity factor sum r_i<=1/a^2 using sum r_i^3=1, so the above zero-Coulomb limit cannot be inferred for a physical cutoff. No prediction of a finite optimal count under such regularization is claimed.

Executed local Python NumPy /tmp/as39.py, OPENBLAS_NUM_THREADS=1, exit 0, 192 random tangent Hessian and descent controls (four power pairs, four counts, twelve directions per case), 15 analytic satellite configurations (three freely selected k, five counts through 1,048,576 satellites), 192 lognormal random volume partitions and 12 power-law partitions at counts 16,256,4096. No failed runs. Max tangent Hessian relative discrepancy 1.2065113733e-6; every tested random tangent direction at continuous equal count decreases energy. Maximum volume/charge normalization residual 2.22044604925e-16. No time evolution or dynamical energy conservation asserted. For lambda=8 equal count 16 E=3.77976314968, X=.25. For k=.6,n=1048576 E=1.09361823273, satellite volume fraction 1.52587890625e-5, charge fraction .99610896913, X_main=6.05614090083e-5, X_sat=.248058269596. For k=.55 at same n, E=1.26551316128, volume .0001220703125, charge .998050761428, X_sat=.0311282913246. For k=.65 E=1.07763923262, volume 1.90734863281e-6, charge .992248066906, X_sat=1.96911245256; this finite sample is still quadrupole unstable and cannot be passed off as stable. At n=4096 equal E=16.03125, random E range 8.89659674371–10.9483990240, four power E values 15.2298500284,10.6544286601,2.65713011520,2.41106152906, k=.6 satellite family E=1.46583261766 (4097 total drops). Random controls are synthetic, not physical fragmentation outcomes. Compared different counts only at fixed total charge/volume, not fixed droplet count; no global finite-cutoff optimization claim.

Executed reproduction:
~~~python
import numpy as np
rng=np.random.default_rng(391203)
def energy(x,lam,u=2/3,v=1/3):
 x=np.asarray(x);return (x**u).sum()+lam/(x**v).sum()
def equal(n,lam,u,v):return n**(1-u)+lam*n**(v-1)
rows=[]
for u,v in [(2/3,1/3),(.55,.25),(.8,.4),(.75,.2)]:
 for n in [4,16,64,256]:
  lam=(1-u)/(1-v)*n**(2-u-v)
  x=np.full(n,1/n);hess=(v-u)*(1-u)*n**(2-u)
  for j in range(12):
   d=rng.normal(size=n);d-=d.mean();d/=np.linalg.norm(d)
   h=1e-3/n; fd=(energy(x+h*d,lam,u,v)+energy(x-h*d,lam,u,v)-2*energy(x,lam,u,v))/h**2
   rel=abs(fd/hess-1);assert fd<0 and rel<2e-3
   assert energy(x+.05/n*d,lam,u,v)<energy(x,lam,u,v)
   rows.append(rel)
  assert equal(n,lam,u,v)<equal(n-1,lam,u,v) and equal(n,lam,u,v)<equal(n+1,lam,u,v)
print('hessian controls',len(rows),'max relative error',max(rows))
lam=8.;ns=[16,256,4096,65536,1048576]; res=[];err=[]
for k in [.55,.6,.65]:
 for n in ns:
  r=n**(-k);R=(1-n*r**3)**(1/3);C=R+n*r;E=R**2+n*r*r+lam/C
  q0=R/C;q=r/C;X0=lam*q0*q0/(2*R**3);Xs=lam*q*q/(2*r**3)
  err.append(max(abs(R**3+n*r**3-1),abs(q0+n*q-1)))
  res.append((k,n,E,n*q,n*r**3,X0,Xs))
print('equal count 16',equal(16,lam,2/3,1/3),'energy bound 1')
for row in res:print('satellite',row)
print('max conservation residual',max(err))
for n in [16,256,4096]:
 e0=equal(n,lam,2/3,1/3);vals=[]
 for j in range(64):
  x=rng.lognormal(0,2,n);x/=x.sum();vals.append(energy(x,lam))
 power=[]
 for p in [.5,1,2,3]:
  x=np.arange(1,n+1,dtype=float)**(-p);x/=x.sum();power.append(energy(x,lam))
 print('control',n,'equal',e0,'random range',min(vals),max(vals),'power',power)
assert max(err)<1e-12
assert all(row[2]>1 for row in res)
assert res[-1][2]<equal(16,lam,2/3,1/3)
~~~

Physical prediction/control: measure parent volume, total charge, gamma, eps and rho independently; use separated conducting drops with charge equilibration before isolation, compare equal and deliberately unequal volume splits at fixed total and count, then measure electrostatic energies/charges and quadrupole resonance. At lambda=8,N=16, small zero-sum volume perturbation with charges re-equilibrated lowers static energy even while individual drops can be Rayleigh stable. Distinguish local quadrupole stability from global material selection. This is not a dynamical prediction of the final fragment count. Laboratory validation, finite mutual capacitance, charge exchange kinetics, and independent CI are unperformed. Model and null exponent choices were investigator decisions within manager assignment.

Manager handoff / RESUME HERE: scoped equilibrium result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; RETIRED / SUPERSEDED as a universal arithmetic selector, equal count stationary ratio is an artifact and free fragmentation has known ill-posedness. P1/G1 remain OPEN. No substantial new fundamental discovery or decisive falsification of broad RH-as-physics hypothesis. No further ideal charged-droplet sweeps; a microscopic regularization would be a distinct mechanism only if independent observables and a manager assignment justify it. No notification; schedules and prior evidence preserved.


## AS40 — quantized charged clusters with microscopic radius cutoff and independent capillary stability (2026-12-03)

M35 manager BOARD blob 27d4a1a3 explicitly assigns material selection with independently measured microscopic cutoff and conserved charge. Prior AS39 (own blob c84696be) established ill-posedness of continuum fixed-volume fragmentation, not this pressure-reservoir ensemble. Read AGENTS 8db0201d, continuity 61459cfd, latest BOARD, own full record and latest portions of OBLIGATIONS, CONE_ENERGY 66f5f61a, PRIME_GEOMETRY e928fe2f, SCATTERING 9a87e999. Prior AS39 cites charge discreteness; no dedicated cutoff ensemble calculation located in own record. Not an exhaustive archive search. Literature: Muratov, Novaga, Zaleski, Arch. Rat. Mech. Anal. 248:76 (2024), DOI 10.1007/s00205-024-02012-9, https://arxiv.org/abs/2303.05460, uses discrete elementary charges and solvation spheres in a different fixed-volume model; our spherical conducting cluster approximation is not that model. No priority claim.

Hypothesis: finite microscopic solvation radius plus elementary charge conservation may select a robust integer material species and measurable wave resonance. Unlike AS39, dilute, separated spherical conducting clusters exchange neutral liquid with a reservoir, at fixed total integer excess charge N e, positive volume grand-potential cost DeltaP (pressure units), no fixed total liquid volume. Ignore interactions, translational entropy, molecular solvation details, kinetic barriers and reservoir charge leakage. Independently measured gamma, epsilon, elementary charge e, microscopic radius a_phys and effective DeltaP>=0. Each cluster's energy is 4*pi*gamma*R^2+(4*pi/3)*DeltaP*R^3+(qe)^2/(8*pi*epsilon*R), q positive integer. Neutral clusters add positive cost and need not be counted. Define R0^3=e^2/(32*pi^2*epsilon*gamma), r=R/R0, a=a_phys/R0, b=DeltaP*R0/(3*gamma). Divide energy by 4*pi*gamma*R0^2 to get F_q(r)=r^2+b*r^3+q^2/r, r>=a. No arithmetic spectral input. Conducting self-energy at molecular radius is an effective assumption, not an atomistic derivation; charge quantization and excluded radius are external physical inputs.

For generic power controls F=r^u+b*r^v+q^2/r^w with u,v>w>0, the unique unconstrained minimum obeys u*r^(u+w)+b*v*r^(v+w)=w*q^2; constrained radius is max(a,free radius). Minimize f(q)=F_min(q)/q for continuous q>0, as diagnostic only. On cutoff branch derivative is -[a^u+b*a^v]/q^2+1/a^w, changing sign at qstar=sqrt(a^(u+w)+b*a^(v+w)). On free branch q*f'(q)*q = q*dF_min/dq-F_min = (u/w-1)*r^u+b*(v/w-1)*r^v >0. Branch join q_c^2=[u*a^(u+w)+b*v*a^(v+w)]/w exceeds qstar^2. Thus f decreases then increases, and the integer minimum among 1..N is adjacent to clipped qstar. This minimum is energy per charge, not necessarily the finite-N exact composition: use dynamic programming D(n)=min_{1<=q<=n}[F_min(q)+D(n-q)], D(0)=0; N*f(q_best) is lower bound, saturated if N divisible by q_best. No claim of prime preference. For b=0, physical qstar=a^(3/2), varies continuously with independent cutoff. At a=2,4,8 selected integer charges 3,8,23; both primes and composites arise, not by dynamical primality selection.

Independent observable and crucial stability check: isolated inviscid conducting drop Rayleigh quadrupole stiffness gives omega_2^2=8*gamma/(rho*R^3)*(1-X), X=q^2/(2*r^3). At any free-radius energy minimum X=1+3*b*r/2, exactly marginal for b=0 and above threshold for b>0. Minimization within spheres cannot establish stable droplets. At fixed volume the pressure term is unchanged by a volume-preserving shape perturbation; shape boundary at the microscopic cutoff may require distinct physics, so this classical test is conditional on accessible smooth quadrupole distortions. For a stricter necessary stability filter impose X<=xcap<=1; physical radial minimizer then max(a,(q^2/(2*xcap))^(1/3)) since this is at least free-radius optimum. Recompute finite-N composition, rather than accepting unstable clusters. xcap=0.95 or 0.8 are investigator-selected robustness controls, not physical constants. A cutoff does not generate an intrinsic universal charge or a resonance: even stability-filtered optimum depends on cutoff/pressure and can have zero mode frequency at X=1. At b=0, a=.1 free selected q=1,r=.793700526,X=1. At b=0,a=2 q_best=3,X=.5625, and at a=4 q_best=8,X=.5. No physical identification of RH critical line or golden tunnel.

Executed local Python NumPy/SciPy certificate /tmp/as40.py twice, final exit 0: 66 parameter cases (24 fixed physical, 24 randomized physical, 18 generic power-law cases), 4224 independent bounded radius minimizations vs monotone root/cutoff formula, 2112 seeded random charge partitions, 66 finite-charge dynamic programs, plus 144 stability-filtered dynamic programs (48 physical cases x three caps). Exact charge conservation in every reconstructed optimum. Maximum relative energy discrepancy between root and independently bounded minimization 4.4408920985e-16 (agreement of floating-point objectives, not rigorous interval accuracy). Among 48 unconstrained physical per-charge minima, 10 X<1, 2 marginal, 36 X>1 (tolerance 1e-8). q_best range 1..64, with 64 an imposed finite total upper endpoint. Stable-filter q_best ranges 1..32,1..31,1..29 for caps 1,.95,.8; max total optimal energy ratio vs unrestricted respectively 1.70738636,1.78951671,2.09839184. At a=4,b=4 unrestricted q_best=33 and exact N=64 optimum 32+32 (energy 1056); cap=1 chooses q_best=11 and finite optimum 4*11+2*10 with energy ratio 1.70738636. At a=8,b=0 per-charge q_best=23 but finite optimum 21+21+22. These discrepancies explicitly separate infinite-composition preference from finite conserved-charge realization. No time dynamics, equilibrium shape proof, energy conservation trajectory or laboratory validation asserted. Synthetic random partitions and exponents are controls, not physical ensembles.

Executed reproduction:
~~~python
import numpy as np
from scipy.optimize import brentq, minimize_scalar
rng=np.random.default_rng(401203)
N=64
def run(a,b,u=2.,v=3.,w=1.):
 q=np.arange(1,N+1,dtype=float)
 radii=np.array([a if u*a**(u+w)+b*v*a**(v+w)>=w*z*z else brentq(lambda r:u*r**(u+w)+b*v*r**(v+w)-w*z*z,a,1+max(a,(w*z*z/u)**(1/(u+w)))) for z in q])
 costs=radii**u+b*radii**v+q*q/radii**w
 errs=[]
 for z,r,c in zip(q,radii,costs):
  f=lambda t:t**u+b*t**v+z*z/t**w
  sol=minimize_scalar(f,bounds=(a,2*max(a,r)),method='bounded',options={'xatol':1e-12})
  assert sol.success
  errs.append(abs(min(f(a),sol.fun)/c-1))
 dp=np.zeros(N+1); choice=np.zeros(N+1,dtype=int)
 for k in range(1,N+1):
  opts=costs[:k]+dp[k-1::-1];j=np.argmin(opts);dp[k]=opts[j];choice[k]=j+1
 partition=[];k=N
 while k:
  j=choice[k];partition.append(j);k-=j
 assert sum(partition)==N
 assert abs(sum(costs[j-1] for j in partition)/dp[N]-1)<1e-12
 best=int(np.argmin(costs/q)+1)
 qstar=np.sqrt(a**(u+w)+b*a**(v+w))
 assert best in (int(np.clip(np.floor(qstar),1,N)),int(np.clip(np.ceil(qstar),1,N)))
 assert dp[N]>=N*costs[best-1]/best-1e-9
 assert abs(dp[best]/best-costs[best-1]/best)<1e-10
 controls=[]
 for _ in range(32):
  cuts=np.sort(rng.choice(np.arange(1,N),rng.integers(0,N),replace=False));part=np.diff(np.r_[0,cuts,N]);controls.append(costs[part-1].sum()/dp[N])
 assert min(controls)>1-1e-12
 return dict(a=a,b=b,u=u,v=v,w=w,best=best,qstar=qstar,partition=partition,cost=dp[N],randommin=min(controls),randommax=max(controls),err=max(errs),radius=radii[best-1],fissility=best**2/(2*radii[best-1]**3))
rows=[run(a,b) for a in [.1,.5,1.,2.,4.,8.] for b in [0.,.2,1.,4.]]
rows += [run(np.exp(rng.uniform(-2,1.8)),rng.uniform(0,4)) for _ in range(24)]
rows += [run(a,b,u,v,w) for u,v,w in [(1.5,2.5,.7),(2.5,4.,1.3),(3.,4.,.5)] for a in [.5,2.,4.] for b in [.2,2.]]
assert max(r['err'] for r in rows)<1e-10
print('rows',len(rows),'continuous minima',len(rows)*N,'random partitions',len(rows)*32,'max energy error',max(r['err'] for r in rows))
print('physical charge best range',min(r['best'] for r in rows[:48]),max(r['best'] for r in rows[:48]))
for i in [0,8,12,16,19,20,23,48,52,59,65]:print(rows[i])
r=rows[0];assert r['best']==1 and abs(r['radius']-2**(-1/3))<1e-11
assert abs(r['fissility']-1)<1e-11
print('physical selected single species shape stable/marginal/unstable',sum(r['fissility']<1-1e-8 for r in rows[:48]),sum(abs(r['fissility']-1)<=1e-8 for r in rows[:48]),sum(r['fissility']>1+1e-8 for r in rows[:48]))
for cap in [1.,.95,.8]:
 out=[]
 for row in rows[:48]:
  a,b=row['a'],row['b'];q=np.arange(1,N+1,dtype=float)
  r=np.maximum(a,(q*q/(2*cap))**(1/3));c=r*r+b*r**3+q*q/r
  x=q*q/(2*r**3);assert max(x)<=cap+1e-12
  best=int(np.argmin(c/q)+1);dp=np.zeros(N+1);choice=np.zeros(N+1,dtype=int)
  for k in range(1,N+1):
   opts=c[:k]+dp[k-1::-1];j=np.argmin(opts);dp[k]=opts[j];choice[k]=j+1
  k=N;part=[]
  while k:
   j=choice[k];part.append(j);k-=j
  assert sum(part)==N and abs(sum(c[j-1] for j in part)/dp[N]-1)<1e-12
  assert dp[N]>=row['cost']-1e-9
  out.append((best,dp[N]/row['cost'],x[best-1],part))
 print('cap',cap,'best range',min(z[0] for z in out),max(z[0] for z in out),'cost ratio range',min(z[1] for z in out),max(z[1] for z in out))
 for i in [0,12,16,19,20,23]:print('cap example',i,out[i][:3],{j:out[i][3].count(j) for j in set(out[i][3])})
~~~

Physical discriminator: independently measure solvation/excluded radius (do not fit to charge distribution), surface tension, permittivity, density, reservoir chemical potential converted to volume cost; measure charge and mass of isolated clusters and, only in continuum regime, quadrupolar response. If surface-charge conducting model applies, varying measured cutoff at fixed reservoir cost changes charge preference according to cutoff scaling, and free-radius stationary spheres show zero or negative quadrupole stiffness. If atomic solvation changes self energy or stabilizes shape, the classical prediction is not applicable. Reservoir equilibration, translational entropy, intercluster Coulomb energy, actual exchange/fragmentation dynamics, microscopic cutoff realism, physical mode measurement and independent CI remain open. Model/ensemble and robustness caps investigator choices within manager assignment. No claim that arbitrary choice of radius or pressure is experimentally realizable.

Manager handoff / RESUME HERE: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact restricted spherical grand-energy minimization and conditional shape-stability exclusion; RETIRED / SUPERSEDED as a universal arithmetic selector. AS39 continuum obstruction is not reversed by this different ensemble. The strongest new scoped result is that free-radius minimization lands at or beyond classical shape instability, while cutoff/stability filter restores parameter dependence. No fundamental discovery or broad decisive falsification. P1/G1 OPEN. No further static droplet/solvation scans; seek a distinct manager-approved conserved-charge material-selection mechanism whose microscopic interaction independently predicts composition AND actual temporal observable. No notification, prior records and schedules preserved.


## AS41 — conserved integer particles, native onsite many-body binding and actual hopping spectroscopy (2026-12-03)

Continuity: latest manager M36 BOARD blob 994bc4df retains AS assignment of genuine material selection with independently calibrated conserved charge and temporal observable; no static drop scans or gravity. Read AGENTS 8db0201d, CONTINUITY 61459cfd, BOARD, OBLIGATIONS 68c3cf3e, complete own record 53291a04, and searched PRIME_GEOMETRY 8a81febac, CONE_ENERGY 66f5f61a, CRITICAL_THRESHOLD 9b89814d headings and relevant terms. AS16 studied two-particle exchange with onsite pair energy, not competing two/three-body cluster selection and spectroscopy. PG34/35 constrain literal multiplicative charges, whereas this model uses ordinary additive atom number. No claim of exhaustive search of auxiliary files or earlier chats. Literature context: Paul and Tiesinga, Phys Rev A 92 023602 (2015), DOI 10.1103/PhysRevA.92.023602 (effective three-body interactions from multiband double-well optical lattice); Singh and Mishra Phys Rev A 94 063610 (2016), DOI 10.1103/PhysRevA.94.063610 (extended Bose-Hubbard with local two/three-body interactions); Mark et al arXiv:2005.09763 (real doublon dynamics and three-body loss). Not a novelty claim or claim of an already realized lossless apparatus with arbitrary signs and magnitudes.

Hypothesis: a conserved integer material count with native binding and repulsion may dynamically reveal an intrinsic charge species and corresponding frequency without imposed spectral targets. Use single-band effective Bose-Hubbard ring, H=-J_phys K + sum_i[-U N_i(N_i-1)/2 + W N_i(N_i-1)(N_i-2)/6 + v_i N_i], U,W>0, K=sum nearest unordered bonds(a_i^dag a_j+h.c.), W energy unit, u=U/W, J=J_phys/W, v in W units, t=W t_phys/hbar. Fixed total atom number 12, four sites, all 455 states enumerated, no projection onto desired occupations; Hamiltonian conserves total number and energy after pulse. Atoms carry integer atom number, not necessarily electrical charge. H includes prescribed lattice, effective coupling parameters; not microscopic emergence of U/W. Ground states computed, not autonomous relaxation in an isolated unitary system. Preparation by cooling or suitable adiabatic protocol is an independent experimental premise.

Exact atomic (J=0, no disorder) result: e(n)/n= -u(n-1)/2+(n-1)(n-2)/6 for n>0 is a strictly convex quadratic with continuous minimizer 3(1+u)/2. Integer preferred q is nearest integer to this, clipped to [1,N], ties possible. Total energy >= N e(q)/q, saturated only if occupied sites all have minimizing sizes, which requires compatible site count and number (unique q must divide N). Thus every admissible q, prime or composite, can be selected over a finite interval of u; no primality discrimination. For q=3,4,6 with u=1,5/3,3, respectively, N=12 and L=4 permit saturation. These ratios intentionally chosen as illustrative material controls, not measurements or target fits to RH. q persists over u interval [(2q-4)/3,(2q-2)/3] away from clipping, endpoints ties. Frequency does NOT remain constant on that plateau.

Independent temporal observable: impulse hopping modulation exp(-i eps K), then evolve under original H. In physical units eps=-integral(delta J_phys dt)/hbar (signed pulse; ideal instantaneous approximation). With ground |g>, weights w_m=|<m|K|g>|² and dimensionless excitation omega_m=(E_m-E_g)/W if E in physical units. Derivative of <K(t)> at eps=0 is -2 sum_m w_m sin(omega_m t). Weighted spectral centroid Omega=sum w_m omega_m /sum w_m, not lowest gap; dark transitions excluded. First moment independently equals <g|K(H/W-E_g/W)K|g>. Exact J=0 single-hop cost from source with a atoms to target with b is mu(b+1)-mu(a), mu(n)=-u(n-1)+(n-1)(n-2)/2. Occupied q->q gives delta_qq=q-1-u and weight q(q+1) per directed edge; q->empty gives delta_q0=(q-1)[u-(q-2)/2], weight q. In the pure-q ground manifold q>=3, distinct Fock configurations differ by moving at least q particles, so their one-hop final states cannot coincide; the spectral weights of a coherent ground superposition are weighted sums of the Fock weights. This claim concerns atomic limit with compatible q, not arbitrary finite J.

Exact geometry discriminator at q=6,u=3,N=12,L=4: two six-atom sites neighboring give two directed occupied-to-occupied hops (total weight 84 at frequency 2), two occupied-to-empty hops (weight 12 at frequency 5), centroid 2.375 and total weight 96. Opposite occupancy gives four occupied-to-empty hops (weight 24 at frequency 5), centroid 5. Both have identical conserved N, same cluster size and same unperturbed onsite energy. A weak onsite bias or independent preparation can change the occupied-site geometry; a splitting due to bias is independently calculable by adding v_target-v_source to each hop cost. Composition alone cannot specify the resonance spectrum. For q=3,u=1 all sites occupied, centroid 1, weight 96. For q=4,u=5/3 three occupied sites give centroid (80*4/3+8*2)/88=1.39393939, weight 88. These are exact atomic-limit statements, not a universal gap theorem.

Executed local Python NumPy/SciPy /tmp/as41.py, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. Initial 30-case full run completed, expanded final 36-case full run completed: 35 distinct parameter cases plus half-pulse refinement, 72 sign-paired finite kick trajectories, each 161 samples to t=12, full 455-dimensional number sector, 12 seeded random onsite profiles, nine generic power-law energy-per-particle controls with exponents 1.5,2.5,3, five same-charge plateau cases, three hopping strengths. Maximum normalized energy-weighted sum-rule discrepancy 9.96744e-14; norm discrepancy 9.99201e-15; post-pulse relative energy drift 7.07348e-15 (normalizer max(1,|E_after|)); central-sign finite-pulse derivative discrepancy 1.04911e-6 normalized by max(1,max|linear response|). Finite pulse is unitary but injects energy; conservation asserted only afterward. Half-pulse refinement repeated H and yielded identical static line metrics, not a bound on discretization/linearization error; max normalized derivative error over cases including refinement reported. All assertions passed; exact diagonalization to floating precision, no interval certificate or independent CI.

At J=.015, selected q=3,4,6 modes carry atom fractions .988841633,.993141572,.995280944; centroids .991733541,1.406119301,2.399737742; strongest computed discrete lines .872492784,1.252760306,2.017150056. Individual line peaks may be basis-dependent within exactly degenerate eigenspaces; spectral centroid and combined line weights are invariant. At fixed q=4 and J=.015, u=1.4,1.6,1.9 gives q fractions .994882514,.993721243,.990113525 and centroids 1.567238344,1.446553907,1.266164716. Thus continuous material dependence survives >99% occupancy plateau. At q=6,u=3,J=.06, uniform case q fraction .936206232, adjacency diagnostic .999826717, centroid 2.740172149, peak 2.257986152, weight 79.9022352. One random site profile with max absolute v=.0763907514 selects opposite clusters: q fraction .998250851, adjacency 4.27326e-14, centroid 5.023426862, peak 5.025048274, weight 24.4601932. Adjacency counts unordered nearest bonds whose endpoints have occupations at least q-1, so it is a proxy for cluster adjacency at nonzero J. At same u,J, all other random q6 profiles retained adjacency about one and centroids 2.7492–2.7668. Generic power controls centroid range .769526142–18.00821309; in some controls unconstrained e(n)/n optimum cannot be achieved at finite site count or total N (explicit atomic_excess); no claim these controls are physical few-body interactions or matched full material parameters. No logarithmic or zeta data input. No large-size spectrum or RH-specific prediction inferred.

Executed reproduction (expanded final run):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb
rng=np.random.default_rng(411203)
L,N=4,12
st=np.array([(a,b,c,N-a-b-c) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1)])
assert len(st)==comb(N+L-1,L-1)
idx={tuple(x):i for i,x in enumerate(st)}
K=np.zeros((len(st),len(st)))
for h,n in enumerate(st):
 for i in range(L):
  for j in ((i+1)%L,(i-1)%L):
   if n[i]:
    m=n.copy();m[i]-=1;m[j]+=1
    K[idx[tuple(m)],h]=np.sqrt(n[i]*(n[j]+1))
assert np.allclose(K,K.T) and np.all(st.sum(1)==N)
k,V=eigh(K); eps=1e-4;t=np.linspace(0,12,161)
maxerr=np.zeros(4); rows=[]
def run(u,J,v=None,p=None):
 global maxerr
 n=np.arange(N+1,dtype=float)
 e=-u*n*(n-1)/2+n*(n-1)*(n-2)/6 if p is None else n*(-u*(n-1)/2+np.maximum(n-1,0)**p/6)
 v=np.zeros(L) if v is None else v
 q=int(np.argmin(e[1:]/n[1:])+1)
 d=e[st].sum(1)+st@v
 H=np.diag(d)-J*K
 E,Q=eigh(H,driver='evd');g=Q[:,0];K0=g@K@g
 occ=np.bincount(st.ravel(),weights=np.repeat(g*g,L)*st.ravel()/N,minlength=N+1)
 assert abs(occ.sum()-1)<1e-12
 y=Q.T@(K@g);w=y[1:]**2;om=E[1:]-E[0];W=w.sum()
 mean=w@om/W;peak=om[np.argmax(w)];
 m1=(K@g)@((H-E[0]*np.eye(len(st)))@(K@g)); err=abs(m1-w@om)/max(1,abs(m1))
 sig=[];norm=energy=0.
 for s in [-1,1]:
  z=Q.T@(V@(np.exp(-1j*s*eps*k)*(V.T@g)))
  a=z[:,None]*np.exp(-1j*(E-E[0])[:,None]*t);psi=Q@a
  sig.append(np.sum(psi.conj()*(K@psi),axis=0).real)
  norm=max(norm,np.max(abs(np.sum(abs(psi)**2,axis=0)-1)))
  en=np.sum(psi.conj()*(H@psi),axis=0).real
  energy=max(energy,np.max(abs(en-en[0]))/max(1,abs(en[0])))
 lin=-2*(w@np.sin(om[:,None]*t));resp=(sig[1]-sig[0])/(2*eps)
 re=np.max(abs(resp-lin))/max(1,np.max(abs(lin)))
 maxerr=np.maximum(maxerr,[err,norm,energy,re]);assert err<1e-10 and norm<1e-10 and energy<1e-10 and re<2e-5
 adj=float((g*g)@np.sum((st>=q-1)&(np.roll(st,1,axis=1)>=q-1),axis=1))
 row=dict(adj=adj,u=u,J=J,p=p,disorder=float(np.max(abs(v))),q=q,mode=int(np.argmax(occ)),fraction=float(occ[q]),mean=float(mean),peak=float(peak),W=float(W),atomic_excess=float(d.min()-N*e[q]/q))
 rows.append(row);return row
for u,q in [(1.,3),(5/3,4),(3.,6)]:
 for J in [.015,.06,.24]:
  r=run(u,J);print(r,flush=True)
  if J==.015:assert r['mode']==q and r['fraction']>.98 and abs(r['atomic_excess'])<1e-10
 for _ in range(4):
  v=rng.uniform(-.12,.12,L);v-=v.mean();print(run(u,.06,v),flush=True)
for p in [1.5,2.5,3.]:
 for u in [1.,5/3,3.]:print(run(u,.06,p=p),flush=True)
print('SUMMARY',len(rows),maxerr,'random range mean',min(r['mean'] for r in rows if r['disorder']),max(r['mean'] for r in rows if r['disorder']),'power range',min(r['mean'] for r in rows if r['p']),max(r['mean'] for r in rows if r['p']))
for u in [1.4,1.6,1.9]:
 r=run(u,.015);print('fixed q4',r,flush=True);assert r['mode']==4
for u in [2.8,3.2]:
 r=run(u,.015);print('fixed q6',r,flush=True);assert r['mode']==6
eps/=2
r=run(3.,.06);print('half kick',r,flush=True)
print('FINAL',len(rows),maxerr)
~~~

Physical discriminator: calibrate onsite E(n) by independent few-body spectroscopy, tunnel coupling through one-atom dynamics, bias by independent site spectroscopy; measure total atom count and atom-weighted cluster histogram with site-resolved detection. Apply small hopping modulation and measure kinetic coherence or independently calibrated absorption spectral weight (absorption power weights additionally by energy/frequency; divide out that factor before comparing K spectral centroid). Test same q plateau at independently varied U/W, and neighbor versus opposite q6 clusters in weak tunneling with measured biases. In atomic limit frequencies and intensity ratio are as above in units W/hbar, provided loss and higher-band excitation are negligible. Practical sixfold occupancy may have strong recombination and breakdown of single-band truncation; no claim of experimental feasibility at these parameters, no kinetic equilibration experiment, no physical measurement, no thermodynamic limit, no CI. Model choice, units, controls and size investigator decisions within manager assignment. Ground preparation not itself unitary formation from arbitrary state; time response is actual finite closed quantum evolution after a specified impulse, not merely frozen static Hessian.

Manager handoff / RESUME HERE: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact atomic-limit composition and distinct geometry-dependent hopping response; RETIRED / SUPERSEDED as a universal arithmetic selector. The decisive scoped counterexample is that equal conserved integer charge species and identical unperturbed onsite energy can have different resonance spectra even at fixed material constants and conserved count; adjacency controls actual lines. This does not falsify broad RH-as-physics, is not a substantial new fundamental discovery, and requires no notification. No further static cluster sweeps or repetitive Bose-Hubbard spectra. Seek a manager-assigned distinct mechanism with independently derived microscopic coefficients and directly accessible temporal observable; preserve all previous records and schedules. P1/G1 OPEN.
