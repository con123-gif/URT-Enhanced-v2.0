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
