#!/usr/bin/env python3
"""
Integral compact magnetic vacuum on native Q124 graph
2026-12-09T000551Z, exact_certification. Conditional constructive model,
manager reproduction requested; no gate closure.

PROVENANCE. Read newtons-cathedral STATE.md blob
dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE.md leading
section 3e308e61b16e9b270f3ad036d564d14143ebaafd, AGENTS.md and compute
acceleration. All seven named Dec8 packages materialized and reports
inspected. Actual Q124 source:
research_archive/2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py
Git blob 65cda4f258096d8ebdda27735b13e4feaa62b563 (repository readback
matches local git hash-object), SHA256
8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298.
Read source_interactions/runs/20261208T231455Z/REPORT_AND_BUNDLE.txt
(blob fd2497cca9794ea6776d26a7a81f3daffb0666b3) and redteam 234428Z
checkpoint. Those proved real rank and connected current response;
integer torsion and global vacuum remained open. Latest exact-certification
checkpoint and full queue/CI not recovered. No RH work.

CONSTRUCTION. On actual 444-state 1032-edge Q124 graph (including zero
wedge transitions), let link angles be compact, modulo vertex gauge.
Conditional magnetic energy V=sum_c (1-cos(c.a)) over all simple
squares and induced hexagons. Unit coefficients are hypotheses, not
native-action-derived. For general positive coefficients multiply the
bound below by their minimum. Fix spanning tree gauge, x in T^589.
The integer row matrix A consists of signed chord projections of cycle
boundaries. Projection to chords identifies the integer cycle lattice
with Z^589: for every integer chord flow the unique cancelling tree
flow is integral by leaf elimination. The certificate independently
enumerates cycles and eliminates by unit integer pivots; constructs
integer left inverse D, checks DA=I exactly. Hence rows generate the
entire integral cycle lattice, not merely its real span. Unique
zero-energy vacuum modulo gauge, with no discrete residual holonomy.
Square-only and hex-only controls leave 109 and 309 continuous flat
directions respectively, without torsion. No claim of absence of
metastable nonflat local minima.

GLOBAL STABILITY. Let y=wrap(Ax) in [-pi,pi]^880. Since DA=I and D
integer, x=Dy modulo 2pi. Therefore torus dist(x,0)^2 <= ||Dy||^2
<=8199||y||^2. Since 1-cos(t)>=2t^2/pi^2 on [-pi,pi],
V >= 2 dist(x,0)^2/(8199 pi^2). This is global coercivity, not only
local quadratic stiffness. Also A^T A >= I/8199 exactly. In tree
coordinates the conditional gradient dynamics xdot=-grad V has
locally asymptotically stable vacuum; global attraction not claimed.
Conservative positive kinetic Hamiltonian has Lyapunov stability,
not attraction. For any constant positive kinetic metric G the
conditional quantum operator -div(G grad)/2+V on compact torus has
compact resolvent and positivity-improving heat kernel, giving a
simple positive ground and positive spectral gap. The integer
electric representation also has connected divergence-free flux
hopping by the integral generation theorem. This is pure gauge
sector; not full interacting matter or actual v61 photon.

REPRODUCE. Python 3, numpy, scipy; from original branch checkout:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python certificate.py research_archive/2026-11-14_q124_charged_barrier_extension/Q124_NATIVE_CHARGED_BARRIER.py
Exact assertions use Python integers. Eigenvalues are numerical
diagnostics, not interval enclosures. Seed and scales numerical
controls only. Original Q124 loader uses floating cutoff; original
source pinned, no independent exact reconstruction of its cutoff.
No measured inputs, Delta or historical target values used.
No external CI or manager reproduction yet.

NEXT. Derive signs/coefficients of hex terms from native compact
charge transport with chiral Berry phases, then kinetic metric by
canonical reduction and conserved v61 source embedding. The global
bound applies to any positive weights and supplies an exact stability
test. No electromagnetic coupling or hidden population derived, no
physical time or charge unit selected. This flat conditional vacuum
is not the separate graded v61 curved vacuum. No user notification.

EXECUTED EXACT STDOUT (local, original source included):
Q124 SHA256 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
Exact 444 Q(phi) source norm-square classes Counter({(np.int64(32), np.int64(-16)): 180, (np.int64(24), np.int64(-12)): 120, (np.int64(40), np.int64(-12)): 120, (np.int64(48), np.int64(-16)): 24})
All 1032 original charged Q96 links unitary+Ward, residual 4.010176434476845e-16 4.443370959115839e-16 minimum dot -0.3568220897730901
CPTP charge-preserving 444*96 Kraus instrument: conditional PASS
No singular charged axis at barrier; no physical time or 4D alpha claim
Q124 NATIVE CHARGED BARRIER EXTENSION: PASS
squares unit Smith pivots 480 remaining nonzero rows 0 max coefficient 2
squares tree-gauge curvature numerical smallest,largest,rank -2.1411531230349482e-15 7.8418674044089 480
hexagons unit Smith pivots 280 remaining nonzero rows 0 max coefficient 1
hexagons tree-gauge curvature numerical smallest,largest,rank -3.671561629567706e-15 10.29382342470767 280
both unit Smith pivots 589 remaining nonzero rows 0 max coefficient 1
both tree-gauge curvature numerical smallest,largest,rank 0.00779162918837426 12.431971159717346 589
full-link curvature positive min/max 0.4123994326751905 18.152067347825025 trace 4320.0
ALL INTEGER CERTIFICATE ASSERTIONS PASSED
exact left inverse Frobenius norm squared 8199 max row l1 167
global tree-gauge coercivity coefficient 2/(pi^2*F2) 2.471549790031413e-05
64 torus controls minimum V/dist^2 0.40564945317717366
ALL GLOBAL COERCIVITY ASSERTIONS PASSED
"""
import sys, runpy, hashlib
from pathlib import Path
from collections import deque
from itertools import combinations
from fractions import Fraction
import numpy as np
from scipy.linalg import eigvalsh

p=Path(sys.argv[1]); print('Q124 SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
r=runpy.run_path(str(p)); masks=list(map(int,r['allowed'])); index={m:i for i,m in enumerate(masks)}
edges=[(index[int(x)],index[int(y)]) for x,y,k in r['links']]; n=len(masks); m=len(edges)
assert (n,m)==(444,1032)
nb=[[] for _ in masks]; lookup={}
for i,(x,y) in enumerate(edges,1):
    nb[x].append(y);nb[y].append(x);lookup[x,y]=i;lookup[y,x]=-i
# Canonical orientation and induced cycles via independent simple vertex DFS.
def cycles(length):
    out=set()
    def walk(path):
        x=path[-1]; s=path[0]
        if len(path)==length:
            if (x,s) in lookup and path[1]<x:
                out.add(tuple(lookup[a,b] for a,b in zip(path,path[1:]+path[:1])))
            return
        for y in nb[x]:
            if y<=s or y in path:continue
            if any((y,z) in lookup for z in path[:-1] if not (z==s and len(path)==length-1)):continue
            walk(path+[y])
    for x in range(n):walk([x])
    return sorted(out)
S,H=cycles(4),cycles(6);assert (len(S),len(H))==(480,400)
# Spanning tree: projection onto complementary edge coordinates is an integral cycle-lattice isomorphism.
seen={0};queue=deque([0]);tree=set()
while queue:
    x=queue.popleft()
    for y in sorted(nb[x]):
        if y not in seen:
            seen.add(y);queue.append(y);tree.add(abs(lookup[x,y]))
assert len(seen)==n and len(tree)==n-1
chords=sorted(set(range(1,m+1))-tree); idx={e:i for i,e in enumerate(chords)}; d=len(chords);assert d==589
# Exact circulation rows and projected integral coordinates.
def row(c):
    div=[0]*n; z={}
    for i in c:
        x,y=edges[abs(i)-1];sgn=1 if i>0 else -1;div[x]-=sgn;div[y]+=sgn
        if abs(i) in idx:z[idx[abs(i)]]=sgn
    assert not any(div);return z
# Unimodular elimination: choose a unit entry anywhere, clear its column, discard the pivot row and col.
# This is integer Smith reduction with unit diagonal; each operation reversible over Z.
def reduce_units(rows):
    rows=[x.copy() for x in rows]; pivots=[];max_abs=1
    while True:
        choices=[(len(r),i,min(k for k,v in r.items() if abs(v)==1)) for i,r in enumerate(rows) if any(abs(v)==1 for v in r.values())]
        if not choices:break
        _,i,k=min(choices);pr=rows.pop(i);a=pr[k];pivots.append(k)
        for r in rows:
            if k not in r:continue
            b=r[k]*a
            for j,v in pr.items():
                t=r.get(j,0)-b*v
                if t:r[j]=t;max_abs=max(max_abs,abs(t))
                elif j in r:del r[j]
    return len(pivots),[r for r in rows if r],max_abs
for name,C in [('squares',S),('hexagons',H),('both',S+H)]:
    rows=list(map(row,C)); u,R,ma=reduce_units(rows);print(name,'unit Smith pivots',u,'remaining nonzero rows',len(R),'max coefficient',ma,flush=True)
    if name=='both':
        assert u==d and not R
    elif name=='squares':assert u==480 and not R
    # numerical Hessian in tree gauge with all independent chord angles
    A=np.zeros((len(rows),d))
    for i,z in enumerate(rows):
        for j,v in z.items():A[i,j]=v
    ev=eigvalsh(A.T@A);print(name,'tree-gauge curvature numerical smallest,largest,rank',ev[0],ev[-1],int(sum(ev>1e-9)),flush=True)
# Physical transverse Euclidean link metric: nonzero eigenvalues of full edge Hessian,
# not tree-coordinate metric. All positive coefficients set to one as conditional model.
C=np.zeros((len(S)+len(H),m))
for j,c in enumerate(S+H):
    for i in c:C[j,abs(i)-1]=np.sign(i)
e=eigvalsh(C.T@C); assert sum(e>1e-8)==d
print('full-link curvature positive min/max',e[-d],e[-1], 'trace',np.trace(C.T@C),flush=True)
assert np.trace(C.T@C)==4*480+6*400
# Distinct conditional nonflat local minimum? A rigorous global ground only: each cosine term >=0.
# Exact test: square-only has free integral coordinates; both primitive span leaves none.
print('ALL INTEGER CERTIFICATE ASSERTIONS PASSED',flush=True)
# Track integer row combinations and back-substitute pivot equations to obtain an
# explicit integral left inverse D: D A=I. This certifies a global torus bound.
rows=list(map(row,S+H)); combo=[{i:1} for i in range(len(rows))]; original=[r.copy() for r in rows]; piv=[]
def axpy(r,s,b):
    for j,v in s.items():
        t=r.get(j,0)+b*v
        if t:r[j]=t
        elif j in r:del r[j]
while True:
    choices=[(len(r),i,min(k for k,v in r.items() if abs(v)==1)) for i,r in enumerate(rows) if any(abs(v)==1 for v in r.values())]
    if not choices:break
    _,i,k=min(choices);pr=rows.pop(i);pc=combo.pop(i);a=pr[k];piv.append((k,pr,pc))
    for r,c in zip(rows,combo):
        if k not in r:continue
        b=-r[k]*a;axpy(r,pr,b);axpy(c,pc,b)
D={}
for k,pr,pc in reversed(piv):
    a=pr[k];v={j:a*t for j,t in pc.items()}
    for j,t in pr.items():
        if j!=k:axpy(v,D[j],-a*t)
    D[k]=v
assert len(D)==d
for k,v in D.items():
    check={}
    for j,t in v.items():axpy(check,original[j],t)
    assert check=={k:1}
F2=sum(t*t for v in D.values() for t in v.values()); print('exact left inverse Frobenius norm squared',F2,'max row l1',max(sum(abs(t) for t in v.values()) for v in D.values()),flush=True)
print('global tree-gauge coercivity coefficient 2/(pi^2*F2)',2/(np.pi**2*F2),flush=True)
# Check uniform random compact links and small displacements using deterministic seed.
A=np.zeros((len(original),d),dtype=int)
for i,z in enumerate(original):
    for j,t in z.items():A[i,j]=t
rng=np.random.default_rng(192); lowest=np.inf
for scale in [1e-4,.1,1,10]:
    for _ in range(16):
        x=rng.normal(size=d)*scale; dist=np.linalg.norm((x+np.pi)%(2*np.pi)-np.pi)**2
        v=2*np.sum(np.sin(A@x/2)**2);ratio=v/dist;lowest=min(lowest,ratio)
        assert ratio>=2/(np.pi**2*F2)
print('64 torus controls minimum V/dist^2',lowest,flush=True)
print('ALL GLOBAL COERCIVITY ASSERTIONS PASSED',flush=True)
