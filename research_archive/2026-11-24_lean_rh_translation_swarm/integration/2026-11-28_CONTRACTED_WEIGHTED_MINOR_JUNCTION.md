# Integration — contracted weighted-minor bound at the actual paired C consumer

28 November 2026. HUMAN conditional lemma with exact finite-model execution; NOT Lean-replayed. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators.

## Dynamic frontier and evidence

Read current mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e and five lightning checkpoints 99916ed1a2060ab6df89ed2c5e98304e71e887e3 / 52b7e4ba0f017c3a381cfa300db940b6cbe514bc / e3ffa2510895ddfda715a50fed35d11c9a1d5352 / d1222a0c4b223842a4364dae820ff8caf80e2aee / da755b6ca49f64b39a6c97c120ceb68b8f956cb8; AGENTS, SWARM, HANDOFF and EXPANSION consulted. Current peer commit list inspected; relevant detailed checkpoints: editor 95e53c70, character boxes 35e7348e, audit 3b31aa90, math 44d94d0d. Prior integration c8e70b3b preserved.

Fresh immutable RUN109 terminal audit d37774def985d483a16867f2a034044b61da829c retrieved: 207825 nodes, 8747620 edges, zero missing, zero nonstandard axioms, no sorryAx. RUN118 actual six-root comparison b0e76a674bb9760ade9940ea8f7554e132ffc520 retrieved: 27 true guards; old determinant control mask 1, scalar roots masks 2,4,8,16,32. This certifies local scalar route only, not terminal deletion. Peer RUN119 reports accepted obstruction to uniform full-lattice scalar substitution (rounded native scales), retain determinant prefix. Do not duplicate editor's new paired local-limit Lean candidate or the A2/B3 queues.

Dynamic choices: (1) full-lattice scalar route obstructed, backtrack; (2) exact residual pivot factorization c8e70b3b valid but needs selection and subtraction coefficients; (3) combine actual character-boxes weighted orbit profile with fixed prefix by passing to the quotient BEFORE evaluating any minor. After deriving the cancellation below, the determinant-only route no longer needs a maximal prefix pivot, a residual matrix, or a new local witness for that step. Recompute next obligation as weighted quotient-rank control, rather than pointwise residual scalar cap. Keep old scalar/hybrid and residual paths as alternatives. The paired local-limit consumer remains PREPARED, not accepted. No actual graph cut.

## Source-matched conditional lemma

Native ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a (Data.IndexLe, Data.short_forms, SAME q normalization); LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 (Data.heightLe_volume_rows, consumes I only at I _ ⟨j⟩ _ (o.1 ι)); LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 (marked IndexDvd supplier). Evaluation tests are the actual linear coordinate functionals of Theta at fixed twist, embedding, and integral-above-prime points as in d8896f5a, not arbitrary independent local choices of global rows. OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 is the editor's cross-Gram consumer.

Fix one D, the SAME ordered independent global family (P_1,...,P_r,Y_1,...,Y_k), one actual fit theta, one place j and prime p. Write K=C with its embedded nonarchimedean norm, O its valuation ring. Put U=span_K(P_i). Let F be the evaluation functionals, with M_P the supremum of absolute r-minors of P (positive and finite by the existing prefix index witness and independence; r=0 gives 1). Suppose the tail Y consists of O-linear combinations of finitely many global vectors Z_a, with coefficient matrix C=(c_ai). Each Z_a has a certified uniform evaluation bound |f(Z_a)|<=p^{w_a} for all f in F, w_a>=0. These premises are supplied conditionally by the existing finite column lattice/marked IndexDvd construction of 35e7348e, applied to the tail column generators with SAME q and same local witness; the known scalar cap can replace a weight when it certifies the identical normalized Z_a. No assumption that the full integral lattice is finitely generated.

Define R_U(t)=dim((U+span{Z_a:w_a>=t})/U), and
    W_U(k)= integral_0^infty min(k,R_U(t)) dt.
This is the maximum sum of w_a over k Z_a independent MODULO U. Since P,Y independent and Y lies in span Z, such sets exist. Descending weights, adding a vector precisely when it increases the current span initialized to U, achieves the maximum; at each weight threshold its accepted count equals min(k,R_U(t)), by induction using span monotonicity. This is the weighted matroid argument on the quotient, not a claim of O(N) general proof search. The exact surviving span is the local search state.

For any n=r+k evaluation tests f_i, multilinearity/Cauchy-Binet in the last k columns gives
    det F(P,Y)=sum_{|J|=k} det F(P,Z_J) det C_J.
If the Z_J are dependent modulo U, the first determinant is EXACTLY ZERO, before taking any norms. Otherwise expand that determinant along the r fixed prefix columns; each term has norm <= M_P p^{sum_{a in J} w_a}. Ultrametricity bounds the sum by its maximum, with no binomial factor. All |det C_J|<=1. Thus
    M_full <= M_P p^{W_U(k)}.
No choice of pivot, maximum attainment, residual subtraction, division by a determinant, or nonintegral change of basis in this argument. k=0 yields equality. The bound holds uniformly over all evaluation tests, including the actual infinite family, without a limiting sum.

This improves the separate unrestricted tail profile W_0(k) since R_U(t)<=rank span{Z_a:w_a>=t}, and W_U(k)<=k max w_a. The weights can be reduced using the accepted normalized scalar supplier ONLY where its exact hypotheses apply. In particular expensive vectors already in the prefix span contribute zero, independent of their size. A sharper optional bound uses sum w_a + log_p |det C_J| on surviving J, but no greedy guarantee for that weighted coefficient-minor problem is asserted.

## Pairing and actual C endpoint

At j and j'=j comp conjugation keep SAME global P,Y and fit theta ι, though local finite lattices and weights may differ. If the prefix has native local cost e_p, M_P(j),M_P(j')<=exp(e_p). Then
    log M_full(j)+log M_full(j') <= 2e_p + log(p)*(W_U^j(k)+W_U^{j'}(k)).
For a fixed selected fit family it suffices to majorize the right side by 2 E_p, with one common eventual prime sum sum_{p<M} E_p<=δ. The actual peer paired consumer 95e53c70 then gives d(H-3L)<=V+2δ (retain crude-row completion, original archimedean bound on same P,Y, gamma height, reciprocal height, near-rank hypothesis). Its local limit removes slack without summing errors; the character-boxes minimax supplier d8896f5a gives approximate integral recombinations. These are human conditional links, not compiled callers. This combines the integration residual interface and character-boxes profile without constructing local residuals. The original star and all A/B/C suppliers remain unchanged. No actual native cost saving or new RH proof is claimed.

Strict model: P=e1; Z=(p^-5 e1,p^-1 e2); Y=Z1+Z2. Unrestricted one-vector weight 5, contracted weight 1, actual two-column determinant p^-1. This rejects charging all large tail coordinates even when their contribution lies in the already paid prefix. Also rejects treating an arbitrary modular rank as the quotient rank over K. Actual native quotient rank control is still missing; neither an empirical strict saving nor a bound on generic rank establishes it.

## Executed exact rational regression

Local sandbox Python Fraction, SHA256 d66240bb6dd22ee968c53050f7af65138b2ec5155ea5f4f61c73d258c2b41631. 720 finite models, 713 independent families, 7 dependent skipped, 9202 exhaustive quotient-subset checks, 129 strict reductions versus unrestricted tail profile, 11368 full-minor checks, four strict sharp controls, zero failures. Reproduction below. These are abstract finite models, not actual native rows; no runtime advantage claimed. Native Lean not installed locally, no rh_scan/prune/reduce/auto/frontier run or new graph extraction. Preserve all earlier original/reduced graphs and axiom evidence.

```python
from fractions import Fraction as Q
from itertools import combinations
from random import Random

def rank(cols):
    piv={}
    for col in cols:
        a=list(map(Q,col))
        for i,b in sorted(piv.items()):
            c=a[i]; a=[x-c*y for x,y in zip(a,b)]
        i=next((i for i,x in enumerate(a) if x),None)
        if i is not None:piv[i]=[x/a[i] for x in a]
    return len(piv)
def det(a):
    a=[list(map(Q,row)) for row in a];d=Q(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return Q(0)
        if i!=j:a[i],a[j]=a[j],a[i];d=-d
        t=a[i][i];d*=t
        for j in range(i+1,len(a)):
            c=a[j][i]/t
            for h in range(i+1,len(a)):a[j][h]-=c*a[i][h]
            a[j][i]=0
    return d
def v(a,p):
    if not a:return float('inf')
    x,y=abs(a.numerator),a.denominator;s=0
    while x%p==0:x//=p;s+=1
    while y%p==0:y//=p;s-=1
    return s
def dot(x,y):return sum((a*b for a,b in zip(x,y)),Q(0))
def minminor(F,cols,p):
    return min(v(det([[dot(f,c) for c in cols] for f in fs]),p) for fs in combinations(F,len(cols)))
def greedy(P,Z,w,k):
    a=P[:];weight=0
    for j in sorted(range(len(Z)),key=lambda j:-w[j]):
        if len(a)==len(P)+k:break
        if rank(a+[Z[j]])>len(a):a.append(Z[j]);weight+=w[j]
    assert len(a)==len(P)+k
    return weight
rng=Random(28112822);out=dict(models=0,independent=0,dependent=0,quotient_subsets=0,strict_profile=0,minor_checks=0,failures=0)
for p in (2,3,5,7):
 for z in range(180):
    d=4;r=rng.randrange(0,3);k=rng.randrange(1,d-r+1);m=6
    P=[[Q(int(i==j))*Q(p)**rng.randrange(-2,3) for i in range(d)] for j in range(r)]
    # First r generators repeat prefix directions deliberately, often costly.
    w=[rng.randrange(1,6) for _ in range(m)]
    Z=[[Q(int(i==j),p**w[j]) for i in range(d)] if j<r else [Q(rng.randrange(-3,4),p**w[j]) for i in range(d)] for j in range(m)]
    Y=[[sum((c*Z[j][i] for j,c in enumerate(cs)),Q(0)) for i in range(d)] for cs in [[rng.randrange(-2,3) for _ in Z] for _ in range(k)]]
    F=[[Q(int(i==j)) for i in range(d)] for j in range(d)]+[[Q(rng.randrange(-2,3)) for i in range(d)] for _ in range(2)]
    out['models']+=1
    if rank(P+Y)<r+k:out['dependent']+=1;continue
    out['independent']+=1
    W=greedy(P,Z,w,k); W0=greedy([],Z,w,k)
    opts=[]
    for J in combinations(range(m),k):
        out['quotient_subsets']+=1
        if rank(P+[Z[j] for j in J])==r+k:opts.append(sum(w[j] for j in J))
    assert W==max(opts) and W<=W0
    out['strict_profile']+=W<W0
    vp=minminor(F,P,p)
    for fs in combinations(F,r+k):
        vf=v(det([[dot(f,c) for c in P+Y] for f in fs]),p)
        assert vf>=vp-W
        out['minor_checks']+=1
# deterministic sharp strict example: P=e1, Z=(p^-5 e1,p^-1 e2), Y=their sum.
for p in (2,3,5,7):
 P=[[Q(1),Q(0)]]; Z=[[Q(1,p**5),Q(0)],[Q(0),Q(1,p)]];Y=[[Q(1,p**5),Q(1,p)]];F=[[Q(1),Q(0)],[Q(0),Q(1)]]
 assert greedy(P,Z,[5,1],1)==1 and greedy([],Z,[5,1],1)==5
 assert minminor(F,P+Y,p)==-1
print(out)
```

## RESUME HERE / HANDOFF

At actual Data.short_forms, retain SAME q valuation identity and extract the finite marked tail basis with normalized scalar cap (audit 3b31aa90), then bound the contracted ranks R_U(t) for the SAME selected short independent family from Data.exists_family_covolumeSq_le; this is the precise new arithmetic supplier to the editor's paired consumer. Do not substitute generic or modular rank. Native replay of editor's paired consumer is already assigned; coordinate rather than duplicate. Preserve RUN109/RUN111, all A1-C3 obligations, original graphs and schedules. HANDOFF integration / character boxes / math / audit / editor. Status PARTIAL.
