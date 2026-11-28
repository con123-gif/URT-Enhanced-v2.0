# RUN117 — weighted orbit-rank profile for the actual local evaluation minors
28 November 2026. HUMAN conditional bound with exact finite-model execution; not native-replayed, no global supplier retired. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau, Claude and collaborators. Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e and five linked URT checkpoints consulted. Latest peer head 3d627d11af947bc90244064ecfa42385d1898594: retain prime RUN113 direct pairing minor (35e826bd), URT RUN115 Bessel collision (8df02214), Galois affine Hermite, hybrid prefix 59fae0d3/98bd89dc and invariant quotient dc55e8a7. No duplicate terminal transport. Both baseline 46167991747 and joined 46180107827 jobs freshly returned success; actual immutable baseline audit blob d37774def985d483a16867f2a034044b61da829c independently retrieved: 207825 nodes, 8747620 edges, zero missing or unexpected axioms. No new native execution here (lean/lake absent).

## 1. Dynamic pivot
RUN116 d8896f5a reduces local C to M, the supremum of evaluation-minor norms for the SAME normalized global rows. Direct construction of all evaluation tests is expensive; reopen the actual common column index supplier rather than enumerate them. The rank-only orbit quotient is obstructed by dc55e8a7. The scalar tail (59fae0d3) and determinant-only C (4a50baee) are retained. After deriving a block Cauchy-Binet bound, recompute the live cost from the rank of expensive directions across ALL translates, not independent costs per translate. Merge only common D, q, y, chosen local place, source basis and index witness; the same marked supplier works for every coprime twist. This is a new sufficient bound, not a replacement for proof of the native local supplier.

Source: New/Columns/LocalStatement.lean blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547, Data.exists_indexDvd_Bmu_divisible, gives l <= allowedLoss(p)*columnDim and one S with IndexDvd integralColumns S (p^l) that works for every coprime twist and good datum; gaugeLe_Bmu_of_isMarked and gaugeLe_pow_jetCeil_smul supply its marked and scalar pieces. New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508: IndexDvd is universal finite-family determinant divisibility. New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a: short_forms uses q fixed by its floor normalization, seesaw and goodProjTranslate_mem_integralForms to make the image of S integral at every coprime twist, then IndexDvd.sup multiplies by #t. New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 actual C consumer. Keep the source q, not an arbitrary existential q.

## 2. Common finite lattice and weighted evaluation bound
Fix p, iota; use v_p(p)=1 on K=C and its valuation domain O. Fix the actual global independent y_i=B_(s_i) phi_i, i=1..n, all phi_i integral ramified and s_i in t. Let L be the O-span of these finitely many phi_i inside the ramified column space; it is finite free: clear denominators of their finite K-coordinate matrix and use finite valuation-domain diagonal elimination. Its rank r<=columnDim. This avoids assuming the full native integralColumns lattice is finite free.

Apply the SAME native IndexDvd witness on an O-basis of L; the resulting integral recombination has nonzero determinant dividing p^l. Its output span L0 is contained in S and L. By finite diagonal elimination (Smith form over valuation domain), there is an O-basis b_j of L such that a_j b_j form an O-basis of L0, with a_j in O nonzero. Put e_j=v_p(a_j)>=0; sum_j e_j<=l. All b_j are still ramified. No discreteness or attainment assumption. For every translate s and every coprime twist theta, all evaluations of a_j B_s b_j are integral by exactly the original short_forms seesaw/good projection proof. Define z_(s,j)=B_s b_j (actual global row, no twist in z); give it weight e_j. The matrix of any n evaluation functionals at a fixed theta on z has columns each bounded in norm by p^e_j. The chosen y_i are integral linear combinations of z, because phi_i in L; the coefficient matrix has entries in O.

For any n evaluation functionals, Cauchy-Binet expresses their determinant on y as sum over n-element subsets I of z of det(E_I)*det(C_I). If z_I linearly dependent over K, det(E_I)=0 before taking norms, for EVERY theta. Otherwise |det(E_I)|<=p^(sum_I e_j) by scaling each column and using ultrametric determinant integrality. |det C_I|<=1. Therefore
    log_p M(p,iota,theta;y) <= W_n
    W_n = max_{I independent, #I=n} sum_{(s,j) in I} e_j.
All sets finite and some independent I exists since y independent. M denotes RUN116's actual supremum, not assumed attained. This cap is uniform over all coprime twists for the fixed iota, because the source witness and global rank test do not depend on theta. W_n is an upper bound, not equality to the evaluation supremum.

## 3. Exact adaptive rank profile and actual improvement criterion
For u>0 put R(u)=rank_K span{z_(s,j): e_j>=u}. Then
    W_n = integral_0^infty min(n,R(u)) du
        <= min(#t * sum_j e_j, n * max_j e_j).
Proof: every independent n-set meets each threshold in at most min(n,R(u)) elements, so integration gives <=. Conversely process weights descending; within equal weight group accept a vector only if it increases the span, until n accepted. After any whole group the accepted cardinality is min(n,rank of processed vectors): induct on group, since every rejected vector was already in span at rejection, and the span can only grow. After n reached no future additions. Thus the same chosen independent set attains every threshold bound simultaneously. This uses live rank updates, not static rank-only choice. Equal thresholds merged in identical local context. It is standard weighted linear matroid optimization, not O(N) arbitrary proof discovery. Exact rank computation has its own cost.

The sharper cap saves precisely where expensive column directions repeat across translates (rank saturation); unlike the invariant quotient route, it assumes no modular spread. E.g. two copies of the same two independent vectors weighted 4,1, n=2: W=5, old combined cap=min(2*5,2*4)=8. If their high-weight vectors instead span two independent directions the improvement can vanish. Neither model is a claim about actual RH input. The optional native scalar cap J from the peer hybrid route, once connected to the SAME q, allows replacing a_j by p^J when e_j>J: the scalar good output is already integral. For nonsplit primes this uses the native jetCeil scaling; do not assume the pending level-prime scalar certificate. This caps the profile without requiring the original full S to be finitely generated.

For final C choose e(p)=(log p)*sup_iota W_n(p,iota) (or inf over admissible witnesses first with approximation slack). The native bound ensures finite and <= #t*allowedLoss(p)*columnDim*log p; outside allowedLoss support W=0. RUN116 summable slack then supplies exact same C inequality. To reduce the global budget need an actual uniform upper bound on R(u) for marked Hecke bad directions, not just model improvement. No proof of a sharper uniform global bound here; both signed heights and old root dependencies survive. The same universal local bound recovers native cost even if improvement is zero. Native Lean proof of rank profile and actual caller replay pending. No rh_scan/rh_prune/rh_reduce/rh_auto run claimed.

## 4. Executed independent exact regression
Local Python Fraction script SHA256 be1cf7b8d5b7261ed5ca5c2e2de7e89d7c99b6faf2354a339ad53b4859655d33. Seed 281117, primes 2,3,5; 540 finite models, 4788 exhaustive candidate independent subsets, 1543 evaluation minors, 60 strict improvements over combined cap, zero failures. These are illustrative finite valuation models, NOT measured RH matrices, no speedup claim. Reproduce the arithmetic with the following equivalent Python (same seed and generation).

```python
from fractions import Fraction as Q
from itertools import combinations
from random import Random
def rank(cols):
    piv={}
    for col in cols:
        v=list(map(Q,col))
        for i,u in sorted(piv.items()):
            c=v[i]
            if c:v=[a-c*b for a,b in zip(v,u)]
        i=next((i for i,a in enumerate(v) if a),None)
        if i is not None:piv[i]=[a/v[i] for a in v]
    return len(piv)
def det(cols):
    a=[list(map(Q,c)) for c in cols]; n=len(a); d=Q(1)
    for i in range(n):
        j=next((j for j in range(i,n) if a[j][i]),None)
        if j is None:return Q(0)
        if i!=j:a[i],a[j]=a[j],a[i];d=-d
        p=a[i][i];d*=p
        for j in range(i+1,n):
            c=a[j][i]/p
            for k in range(i+1,n):a[j][k]-=c*a[i][k]
    return d
def val(x,p):
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
def greedy(cols,weights,n):
    basis=[];cost=0
    for i in sorted(range(len(cols)),key=lambda i:-weights[i]):
        if rank([cols[j] for j in basis+[i]])>len(basis):
            basis.append(i);cost+=weights[i]
            if len(basis)==n:return cost
    raise ValueError('rank deficient')
rng=Random(281117);cases=deficient=checks=strict=oracle=0
for p in (2,3,5):
 for rep in range(180):
    d=rng.randrange(2,5);r=rng.randrange(1,4);t=rng.randrange(1,4)
    e=[rng.randrange(5) for _ in range(r)];w=e*t
    cols=[[Q(rng.randrange(-2,3),p**a) for _ in range(d)] for a in w]
    if rep%3==0:
        for j in range(r,len(cols)):cols[j]=cols[j%r][:]
    k=rank(cols)
    if not k:deficient+=1;continue
    n=rng.randrange(1,k+1);cases+=1
    cap=greedy(cols,w,n)
    levels=sorted(set([0]+w));profile=sum((b-a)*min(n,rank([c for c,h in zip(cols,w) if h>=b])) for a,b in zip(levels,levels[1:]))
    assert cap==profile
    opts=[]
    for I in combinations(range(len(cols)),n):
        oracle+=1
        if rank([cols[j] for j in I])==n:opts.append(sum(w[j] for j in I))
    assert cap==max(opts)
    old=min(t*sum(e),n*max(e));assert cap<=old;strict+=cap<old
    ys=[[sum((c[i]*rngcoeff[j] for j,c in enumerate(cols)),Q(0)) for i in range(d)] for rngcoeff in [[rng.randrange(-2,3) for _ in cols] for _ in range(n)]]
    for I in combinations(range(d),n):
        a=det([[y[i] for i in I] for y in ys]);assert val(a,p)>=-cap;checks+=1
print(dict(cases=cases,zero_rank=deficient,exhaustive_subsets=oracle,strict_vs_combined_cap=strict,evaluation_minors=checks,failures=0))
```

RESUME HERE: connect the threshold subspace R(u) to the actual marked operator image plus scalar jetCeil in LocalStatement and its HasType elementary-divisor witness, to prove a uniform rank-profile cap on the SAME selected global row family (or exhibit a source-specific obstruction); coordinate with prime lane RUN113. Do not repeat generic finite-model tests or terminal transport. HANDOFF TO: integration, prime, theta; preserve existing receipts, native and human flags unchanged.
