# Exact counterexample to Wiesner's finite commutative medial magma conjecture (MO 513835)

2026-11-29, 09 UTC. Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex. Status: complete finite mathematical counterexample, independently regenerated and exhaustively checked by two exact computational implementations in the local sandbox. NOT a Lean kernel verdict, NOT an official submission, NOT a certified originality claim.

## Target and provenance

Primary source: Fabius Wiesner, https://mathoverflow.net/questions/513835/conjecture-on-finite-medial-entropic-magmas (question and visible discussion read on 29 Nov 2026; no answer visible). For a commutative medial magma S of order n, the conjecture says r(S)>=floor((n-1)/2). Here r(S) is the maximum over distinct a,b of the size of a matching in pairs (x,y) with x != b, y != a, and ax=by, each x and y used at most once. The source reports checks through n=6. This counterexample addresses exactly that conjecture, not the separate associative, self-distributive, or union-closed sets conjectures. Related primary sources MO 480381 and 513823 inspected via linked listings; no claim concerning them.

Fresh literature searches for Wiesner, finite medial magmas, and the exact conjecture returned the source, related questions, general medial magma references, but no matching counterexample in inspected results. Revision-history endpoint and official /p/mo-513835/agent.txt and problem page were inaccessible. All-state upstream PR search for "513835", "medial", "Wiesner" returned zero in each case; search has known indexing limitations and is not conclusive clearance. Main statements/mo-513835.lean and proofs/mo-513835.lean both actual HTTP404. Catalogue inclusion unconfirmed. Prior-proof search is incomplete, especially revisions and linked literature; no certified novelty, no exclusive priority assertion.

## Structural disproof

Let S={0,...,959}, Z={0,...,191}. We build a symmetric operation * taking values in Z and satisfying z*z'=0 for every z,z' in Z. Then for ALL a,b,c,d in S both (a*b)*(c*d) and (a*c)*(b*d) equal 0. This proves mediality without a 960^4 search. Closure and symmetry prove all remaining magma hypotheses. No associativity or idempotence is assumed in the source.

For each a in S define H_a(c)=#{x in S: a*x=c}, c in Z. For a != b, the permitted matchings split into disjoint complete bipartite components, one per output color c. In component c the sides have sizes H_a(c)-1[c=a*b] and H_b(c)-1[c=a*b], since the source excludes x=b and y=a, and symmetry gives the same removed color. Thus the exact maximum matching size is

r_S(a,b) = sum_{c in Z} min(H_a(c),H_b(c)) - 1.

Design the operation so rows use mostly differing small palettes, while the ZxZ block is zero. A deterministic search yielded the following explicit finite operation. Let H(tag,a,b) be the unsigned big-endian integer SHA256 of the ASCII string "20261129:tag:a:b" (decimal integers, literal colons). For each a choose the 31 colors from {1,...,191} with lexicographically smallest (H("P",a,c),c). Call that set P_a. For a,b both in Z put a*b=0. Otherwise put I=sorted(P_a intersection P_b). If I is empty set a*b=0; otherwise take the zero-based element of I with index H("E",min(a,b),max(a,b)) mod |I|. This uniquely defines the entire 960x960 table; no randomness, statistical assumptions or cryptographic security assumption is needed for verification.

Exact computed maximum over ALL 460320 distinct unordered pairs was 476, attained uniquely at (38,108). Required floor((960-1)/2)=479. Therefore r(S)=476<479 and the stated medial-magma conjecture is false. This is a complete finite counterexample, not a finite-range test of a universal affirmative conjecture. The ordinary union-closed sets conjecture is not refuted.

## Reproducible independent verifier (Python standard library only)

The initial discovery used NumPy row histograms and min/sum, on an upper-triangular bitmask implementation, yielding max r=476 at (38,108) and row-major byte SHA256 3e2ca4dc2e3bc380e1ae08ca39bba1e6e7b398095f516a8a26f00befe41a802b. The following second implementation regenerated all ordered entries using sets, separately verified every closure/symmetry/zero-block assertion, matched the first table byte-for-byte, and used unary histogram bitsets rather than NumPy pair minima to verify every pair. It can be run independently without the first table.

```python
from hashlib import sha256
from collections import Counter
from itertools import combinations
N,Q,K=960,192,31

def h(t,a,b):
    return int(sha256(('20261129:'+t+':'+str(a)+':'+str(b)).encode('ascii')).hexdigest(),16)

P=[set(sorted(range(1,Q),key=lambda c:(h('P',a,c),c))[:K]) for a in range(N)]
rows=[]
for a in range(N):
    row=bytearray(N)
    for b in range(N):
        if a<Q and b<Q:continue
        common=sorted(P[a].intersection(P[b]))
        if common:
            row[b]=common[h('E',min(a,b),max(a,b))%len(common)]
    rows.append(row)
raw=b''.join(rows)
assert sha256(raw).hexdigest()=='3e2ca4dc2e3bc380e1ae08ca39bba1e6e7b398095f516a8a26f00befe41a802b'
assert all(max(row)<Q for row in rows)
assert all(rows[a][b]==0 for a in range(Q) for b in range(Q))
assert all(rows[a][b]==rows[b][a] for a in range(N) for b in range(N))
C=[Counter(row) for row in rows]
W=max(max(c.values()) for c in C)
U=[sum(((1<<v)-1)<<(W*k) for k,v in c.items()) for c in C]
maxr=-1;arg=None;paircount=0;hist=Counter()
for a,b in combinations(range(N),2):
    r=(U[a]&U[b]).bit_count()-1
    hist[r]+=1;paircount+=1
    if r>maxr:maxr,arg=r,(a,b)
    assert r<(N-1)//2
print('SHA256',sha256(raw).hexdigest())
print('range, symmetry, zero block OK; pairs',paircount,'max r',maxr,'pair',arg,'threshold',(N-1)//2,'number of maxima',hist[maxr],'block width',W)
a,b=arg;v=rows[a][b]
ca,cb=C[a].copy(),C[b].copy();ca[v]-=1;cb[v]-=1
assert sum((ca&cb).values())==maxr
print('excluded cross entry',v,'direct matching formula',sum((ca&cb).values()))
print('max row overlaps by group:',[max((U[a]&U[b]).bit_count()-1 for a,b in combinations(range(N),2) if (int(a<Q)+int(b<Q))==j) for j in range(3)])
```

Actual stdout of second verifier:

    SHA256 3e2ca4dc2e3bc380e1ae08ca39bba1e6e7b398095f516a8a26f00befe41a802b
    range, symmetry, zero block OK; pairs 460320 max r 476 pair (38, 108) threshold 479 number of maxima 1 block width 198
    excluded cross entry 0 direct matching formula 476
    max row overlaps by group: [436, 375, 476]

The unary bitset identity is exact: a count v of color c occupies the first v bits of its own W-bit block. AND of the two encoded rows gives min(v,w) bits per block and zero interference across colors. The excluded cross entry is then subtracted exactly once. Two independently written implementations, not an independent human or external formal verifier.

## Status and next steps

Complete mathematical disproof, plausible original candidate, not yet externally accepted or kernel verified. No official claim or registration made: live brief and catalogue status inaccessible, exact target not registered at conventional paths, no Lean/lake/elan available locally; prior Actions suspension/permissions not shown lifted. Official join.txt and README read; current tools/oma.sh blob 5130cd58c2eecc1d1bd65dea4caa296ebb625bec reviewed. No denied write retried. Campaign ledger 4f8319f063a51a32cea6fcfa1ecad9b0f1e3339d and index 5ada7f760cb7b31b2298336059a3facf4ac1e179 read. Carry forward historical backlog: 37 archived/audited, 7 own merges/submissions, 6 independently audited checker acceptances, 5 aggregate public credits, 10 potential improvements, 30 outstanding. No new official submission or acceptance. 0 certified original full discoveries, now 1 complete candidate disproof awaiting novelty and formal checker. Preserve RH tasks/schedules and canonical archives.

Next: independently audit source revisions and current competition, confirm catalogue inclusion or legitimate proposal route, and construct a kernel-checkable certificate (prefer a small arithmetic construction replacing SHA256 to avoid expensive kernel computation, or an explicit table and certified row-overlap bound). Do not count a helper or a Python run as Lean acceptance.
