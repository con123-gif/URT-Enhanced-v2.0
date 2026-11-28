# RUN116 — exact evaluation-minor criterion for the actual determinant-only C interface
28 November 2026. Human source-matched conditional reduction and executed exact rational model; NOT Lean-replayed. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau, Claude and collaborators. Mission blob c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e; five URT checkpoints read. Baseline run 46167991747 and joined 46180107827 both returned completed successful jobs on fresh inspection; use existing independent terminal receipts, not job names alone. No new terminal replay. RUN115 4a50baeebda8594b7a4e601eb1f3a5acbfd2bcbd remains prepared. Peer invariant quotient dc55e8a7 and nested prefix 59fae0d3/98bd89dc preserved. No root dependencies retired.

## 1. Dynamic branch selection at actual local integrality
Full orbit modular quotient ratio remains obstructed (dc55e8a7 gives counterexample to generic-rank substitution). Prefix/tail route is live with independent peer repair, do not duplicate. RUN115 relaxes the recombination matrix to arbitrary complex entries. Instead of attempting to compute Smith factors of a possibly non-finitely-generated preimage lattice, backtrack to the actual coordinate tests defining integralForms. This eliminates finite generation and does not require modular orbit spread. Context key: SAME D, ordered independent global y, prime l, PadicPlace iota, twist theta with coprime conductor; never merge different contexts. Exact old IndexLe supplies boundedness of these tests but not the desired improved cap. New candidate is a scalar bound on evaluation minors, rather than an existence assertion about an entire module.

Sources:
- New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, Data.IndexLe and short_forms (same q normalization).
- New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05, heightLe_volume_rows, integral_forms_long.
- Lib/Adelic/CuspForms/LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896, integralForms: for every g, gauge <=1.
- Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33, weylGauge_le_one_iff and weylGauge_le_one_of_integralAbove give exact equivalence to ordinary coordinate tests at g integral above l. No use of surjectivity of C -> C_l. Native rational translation (exists_mul_mem_integralAbove and equivariance) is retained.
- New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88, Theta and injectivity (nonzero volume). Local index source New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547.

## 2. Exact local minimax identity
Let K=C with the nonarchimedean absolute value |x|=||iota(x)||, O=embValRing. Put n=length y>0. For each test j=(g,a) with g integral above l and a a Weyl coordinate, define row f_j=((Theta_theta y_k)(g)_a)_k in K^n. A coefficient row c gives integral lift iff all f_j c^T lie in O, by the exact gauge equivalence above. These tests span K^n: if a coefficient vector annihilates all such evaluations then its lifted form vanishes at all integral-above-l points and hence everywhere by rational translation equivariance, and injectivity of Theta and independence of y imply it is zero. Define
    M(l,iota,theta;y) = sup_{j_1,...,j_n} |det [f_{j_1};...;f_{j_n}]| .
Assume M finite. It is positive by spanning. The old IndexLe indeed implies finiteness: if U is an admissible recombination, each evaluation matrix A satisfies A U^T entrywise integral, hence |det A| |det U|<=1. This also proves the NECESSARY cap M<=exp(e_l) whenever |det U|>=exp(-e_l).

If the maximum is attained by A, let U=A^(-T). Cramer's rule implies every coordinate of f_j A^(-1) is a determinant obtained by replacing one row of A divided by det A, hence has absolute value <=1. Thus U is admissible and |det U|=1/M. No requirement U entrywise integral. This is the exact optimum, not an upper estimate. Rank-deficient abstract test sets would have a common kernel and allow arbitrary determinants in that direction; native independent y excludes that case.

If only a supremum exists, fix eta>0 and choose A with r=M/|det A|<exp(eta/(2n)). All f_j A^(-1) have coordinates of norm <=r. Since K contains arbitrary roots of the rational prime l, its value group is dense on the positive reals. Choose t with exp(-eta/(2n))/r < |t| <=1/r and U=t A^(-T). Then all tests are integral and
    |det U| = |t|^n / |det A| > exp(-eta/2) r^(-(n-1))/M >= exp(-eta)/M.
The exact SUPREMUM of admissible determinant norms is 1/M, even without a maximizing minor. No finite basis, completed coefficient field or attaining supremum premise. n=0 is trivial with empty determinant 1.

## 3. Feed the actual C consumer without a new finite support or attainment obligation
Suppose for the SAME independent global y that a single e:N->R satisfies sum_{l in F} e_l<=delta for every finite F and M(l,iota,theta;y)<=exp(e_l) uniformly in iota and coprime theta. Replace e by its positive part if desired; the sum bound is preserved by filtering F. For every eps>0 use local slack eta_l=eps*2^(-l-1)>0, so all finite sums eta_l<=eps, and choose the above local U. This gives D.DetIndexLe y (delta+eps) in RUN115's exact interface. No need to decide whether a maximal minor exists, even at infinitely many zero-cost primes. Keep same archimedean V and same near-rank hypothesis. RUN115's conditional C consumer then gives
    d(H-3L) <= V+2(delta+eps)   for EVERY eps>0.
Take eps down to zero (or choose eps=(d(H-3L)-V-2delta)/4 if the difference is positive), obtaining exactly
    d(H-3L) <= V+2delta.
Thus a uniform scalar maximal-minor budget is sufficient, with no loss at the final scalar step. The converse to exact local attainment is not asserted; this is equivalence at the optimal cost/closure level. This does not bound the actual native M, and still retains crude rows, both signed heights, and the original fit family. All old baseline dependencies remain intact. For native Lean prepare the coordinate characterization and the finite determinant witness first, then approximate-supremum and summable-slack bridge; use the exact existing C2 caller. No local Lean/lake executable here, no rh_scan/rh_prune/rh_reduce/rh_auto execution claimed.

## 4. Adaptive finite evaluation model: exact maximum without enumerating minors
For a finite m-by-n test matrix of full column rank over a valued field, repeatedly select the nonzero entry of largest norm in the CURRENT residual matrix, swap its row and column into pivot position, subtract multiples of the pivot row from the remaining rows. Each multiple is integral because the pivot is largest. Recompute residual costs after each successful pivot, rather than rank initial rows statically. The chosen pivot row at each stage differs from its original row by an O-linear combination of earlier chosen rows. After n pivots every unchosen residual row is zero; hence all original rows are O-linear combinations of the original selected rows (column permutation changes no absolute determinant). Every other maximal minor is therefore the selected determinant times an integral determinant. This proves global maximality, even when n=1, and rank failure if the residual vanishes before n steps. It is dynamic elimination in a finite valuation model, not proof search complexity. No general O(N) discovery claim; dense elimination has O(m n^2) field operations. The rank-only branch is rejected by diag(p,p) followed by the identity rows, where first independent rows fail the integral ratio test. This is a model negative control, not actual RH data.

## 5. Actual sandbox execution
Python Fraction, seed 28112026. 1280 finite matrices, 1144 full rank, 136 rank deficient; 969 with negative minimum minor valuation; 14341 Cramer integrality checks; 28585 residual pivot entry inspections; 15501 exhaustive maximal minors; 4 rank-only negative controls; zero failures. Entry inspections and determinant evaluations are different units, not a measured speedup. These are exact rational models, NOT actual lifted evaluation rows. Original executed script SHA256 7583e34f78d053ea6dbe8bcd7af10d9a09bf8f71ea36fd5ed73b2e0ecd2cc974. Reproduction below (extract code into Python file). No CI or kernel verification claimed.

```python
from fractions import Fraction as Q
from itertools import combinations
from random import Random

def val(x,p):
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    v=0
    while a%p==0: a//=p;v+=1
    while b%p==0: b//=p;v-=1
    return v

def det(A):
    A=[list(map(Q,r)) for r in A]; n=len(A); d=Q(1)
    for k in range(n):
        i=next((i for i in range(k,n) if A[i][k]),None)
        if i is None:return Q(0)
        if i!=k:A[i],A[k]=A[k],A[i];d=-d
        t=A[k][k];d*=t
        for i in range(k+1,n):
            c=A[i][k]/t
            for j in range(k+1,n):A[i][j]-=c*A[k][j]
            A[i][k]=0
    return d

def greedy(A,p):
    B=[list(r) for r in A]; m,n=len(B),len(B[0]); ids=list(range(m)); visits=0
    for k in range(n):
        options=[(val(B[i][j],p),i,j) for i in range(k,m) for j in range(k,n)]
        visits+=len(options)
        v,i,j=min(options)
        if v==float('inf'):return None,visits
        B[i],B[k]=B[k],B[i];ids[i],ids[k]=ids[k],ids[i]
        for r in B:r[j],r[k]=r[k],r[j]
        t=B[k][k]
        for i in range(k+1,m):
            c=B[i][k]/t;assert val(c,p)>=0
            for j in range(k+1,n):B[i][j]-=c*B[k][j]
            B[i][k]=0
    return [A[i] for i in ids[:n]],visits

rng=Random(28112026); total=full=rankdef=neg=checks=visits=oracle=0
for p in (2,3,5,7):
    for n in range(1,5):
        for rep in range(80):
            m=n+rng.randrange(0,5)
            A=[[Q(rng.randrange(-4,5))*Q(p)**rng.randrange(-4,5) for _ in range(n)] for _ in range(m)]
            if n>1 and rep%10==0:
                for row in A:row[-1]=2*row[0]
            elif n==1 and rep%10==0:A=[[Q(0)] for _ in range(m)]
            vals=[val(det([A[i] for i in s]),p) for s in combinations(range(m),n)];oracle+=len(vals)
            chosen,w=greedy(A,p);visits+=w;total+=1
            if min(vals)==float('inf'):
                assert chosen is None;rankdef+=1;continue
            assert chosen is not None
            d=det(chosen);assert val(d,p)==min(vals);full+=1;neg+=val(d,p)<0
            for a in A:
                for j in range(n):
                    C=[r[:] for r in chosen];C[j]=a[:]
                    assert val(det(C)/d,p)>=0;checks+=1
# Reject picking independent rows by rank only instead of updated valuation.
for p in (2,3,5,7):
    A=[[Q(p),Q(0)],[Q(0),Q(p)],[Q(1),Q(0)],[Q(0),Q(1)]]
    d=det(A[:2]);assert val(det([A[2],A[1]])/d,p)<0
print(dict(cases=total,full_rank=full,rank_deficient=rankdef,negative_min_valuation=neg,cramer_integrality_checks=checks,pivot_entry_inspections=visits,exhaustive_minors=oracle,rank_only_negative_controls=4,failures=0))
```

RESUME HERE: on the authenticated shared C2 workspace replay RUN115's weakened consumer, then derive the exact native coordinate-minor cap from marked local operator data on the SAME normalized rows, starting with finite test matrices and extending via the uniform supremum argument. Coordinate with local-index/theta and integration; do not duplicate hybrid block repair or accepted terminal transports. No proof completion or global deletion claimed.
