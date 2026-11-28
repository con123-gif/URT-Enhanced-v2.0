#!/usr/bin/env python3
"""RUN92 dependency lane — finite-cutoff arithmetic selection, NOT RH.

28 November 2026. Source-matched human derivation; finite CRT/sign
certificate below executed locally. No Lean replay or new global deletion.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, state/log/protocol/continuity and recent branch
commits read; head at inspection 39d434c555fd2651ee429ddcb688e32e86c63cbc.
Peer fixed-class mass 0476c663, cost positivity c71fef20, contamination
17fd8c263, warm terminal e4b891dc and own RUN88/91 inspected. Search for
Legendre pattern, quadratic reciprocity average, finite prime kernel,
moving block, finite character pattern found no matching commits.

ACTUAL ARITHMETIC ATTEMPT. Source PrimeError.lean blob
63eb3d79d95ad815878e623b96f237240058c8e2, lambdaClass and primeError_eq_sum;
RUN88_SIGNED_PRIMITIVE_WINDOW.lean blob 5b6f3b12f54d2c12d9de8d90b2a41b639c5aadbc,
section 4. Fix M=18480, a=9239, integer x>=3, finite real y>=x.
Let P={p prime: p<=y, p=1 mod M}. Put c_p=(log p)j_p where RUN88's
nonnegative exact kernel is
 j_p=1-1/p-(x-1)/y+log(x/p) for p<=x;
 j_p=(x-1)(1/p-1/y) for x<p<=y.
Let J0=sum_P c_p and J_d=sum_P c_p(1-(p/d)), the actual RUN88 prime-only
kernel at one eligible d>y, no unknown log derivative constant.
For a dyadic window (D,2D] of primes d=a mod M, D>y, use normalized
weights log(d)/d, exactly the existing audit's convention.

THEOREM (fixed finite x,y; D tends to infinity FIRST):
 E_D J_d -> J0; E_D (J_d-J0)^2 -> sum_P c_p^2.
Proof: every p in P is odd, p=1 mod4, and coprime to M and every other
p in P. Quadratic reciprocity gives (p/d)=(d/p). For each pattern
sigma in {-1,1}^P, precisely prod_P (p-1)/2 unit classes modulo
Q=M*prod_P p satisfy d=a mod M and (d/p)=sigma_p, by CRT. The total
eligible unit classes number prod_P(p-1). The ordinary PNT in each
FIXED reduced class modulo Q and Abel summation give dyadic weight
log(2)/phi(Q)+o(1) per class. Thus normalized pattern weights tend to
2^(-|P|), with independent symmetric signs. Expand the square BEFORE
bounding: distinct-p cross terms vanish; diagonal terms equal c_p^2.
No uniform PNT in Q has been assumed; no claimed RH theorem imported.

Variance bound uniform in the finite cutoff y: j_p<=1+log(x/p) for
p<=x and j_p<=x/p for p>x. For the first sum, bound log p<=log x,
replace primes by all integers, and use decreasing f(t)=(1+log(x/t))^2:
 sum_{n<=x} f(n)<=integral_0^x f(t)dt=5x.
For the second sum, log^2(t)/t^2 decreases for t>=x>=3, so
 x^2 sum_{n>x} log^2(n)/n^2 <= x^2 integral_x^infty log^2(t)/t^2 dt
 = x*(log^2 x+2 log x+2)<=5x log^2 x.
Consequently sum c_p^2<=10x log^2 x. For any epsilon>0, Chebyshev gives
 limsup_{D->infty} weight_fraction{J_d<J0-x^(1/2+4epsilon)}
 <= min(1, 10 log^2(x)/x^(8epsilon)).
This is genuine finite-scale selection at the required fluctuation
exponent, relative to the UNTWiSTED kernel, not the target main term.
In particular if J0>=L(x,y)-U, then outside the indicated exceptional
fraction J_d>=L(x,y)-U-x^(1/2+4epsilon), where L is RUN88 section 4.
For a finite list of (x,y), a union bound is available; for one fixed
finite list use the common CRT modulus. No asymptotic budget proved.

EXACT FAILURE OF TWO SHORTCUTS. (1) Centering does not prove a lower
bound on J0 itself. Its discrepancy from L is not controlled here.
(2) Even the all-split pattern has positive limiting relative mass
2^(-|P|); for such d, J_d=0 at this cutoff, so uniform-in-d finite-scale
replacement is false whenever the proposed lower target is positive.
All-nonsplit gives J_d=2J0. Moving d to infinity before y or x is not
RUN88's fixed-block condition. Even a vanishing exceptional proportion
at each x does not yield a fixed finite block good for all large x.
A countable-intersection inference is invalid: sets {d>=n} have
asymptotic relative mass one for every n and empty intersection.
Do not exchange limits or promote the finite result to Landau closure.
Retain all original A/B/C, residue, real-zero and fixed-block premises.

Native RUN109 expected receipts still 404 at inspection; queue run
46163213500 in progress, do not duplicate. Latest physical summary
7429a93d8edc78e8aefd7ce0e4f0dcfc47c6b2fb is not a Lean receipt.
Local lean/lake unavailable. RUN91 warm pipeline not executed, nor
rh_scan/prune/reduce/auto/frontier. Existing source and graphs retained.
Below: exact finite sign and CRT counts (not tests of PNT or RH).
RESUME HERE: on the actual fixed-block kernel J0, identify a proved
bound for its signed discrepancy from L at every sufficiently large
quartic x, with y unbounded while x fixed; audit source callers and
avoid moving-family limit interchange. If no such supplier exists,
retain this obstruction and reuse the native star route. HANDOFF prime,
audit, integration. RH OPEN.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

M=18480
A=9239

def prime(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))

def sign_counts(p):
    residues={i*i%p for i in range(1,p)}
    return len(residues), p-1-len(residues)

def crt_pair(a,m,b,p):
    return a+m*((b-a)*pow(m,-1,p)%p)

def verify():
    ps=[]
    for n in range(M+1,2_000_000,M):
        if prime(n):
            ps.append(n)
            if len(ps)==6: break
    assert len(ps)==6 and gcd(A,M)==1
    counts=[sign_counts(p) for p in ps]
    assert all(p%4==1 and gcd(M,p)==1 and c==((p-1)//2,)*2
               for p,c in zip(ps,counts))
    patterns=list(product((-1,1),repeat=len(ps)))
    sizes=[prod(c[(s+1)//2] for c,s in zip(counts,sig)) for sig in patterns]
    assert len(set(sizes))==1 and sum(sizes)==prod(p-1 for p in ps)
    # Construct a representative of every actual sign cell via CRT.
    nonres=[next(r for r in range(2,p) if pow(r,(p-1)//2,p)==p-1) for p in ps]
    for sig in patterns:
        r,q=A,M
        for p,u,s in zip(ps,nonres,sig):
            r=crt_pair(r,q,1 if s==1 else u,p); q*=p
        assert r%M==A and gcd(r,q)==1
        assert all(pow(r,(p-1)//2,p)==(1 if s==1 else p-1) for p,s in zip(ps,sig))
    # Exact rational test vectors, arbitrary coefficients; real log coefficients
    # are covered by the algebraic proof, not approximated here.
    for c in ([F(i+1,p) for i,p in enumerate(ps)], [F(i*i-7,3*i+1) for i in range(6)]):
        center=sum(c); js=[sum(a*(1-s) for a,s in zip(c,sig)) for sig in patterns]
        assert sum(js)/len(js)==center
        assert sum((j-center)**2 for j in js)/len(js)==sum(a*a for a in c)
        assert js[0]==2*center and js[-1]==0
    print('CRT_SIGN_CELLS_OK', 'actual_primes=',ps,'patterns=',len(patterns),
          'exact_moment_vectors=2', 'native_lean=False', 'RH=False')

if __name__=='__main__': verify()
