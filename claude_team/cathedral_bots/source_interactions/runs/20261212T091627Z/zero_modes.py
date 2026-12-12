"""Q125 current support graph: no frozen mass scale enters.
Usage: python zero_modes.py PATH_TO_Q125
"""
import sys, pathlib, runpy, math, hashlib
from collections import Counter
import numpy as np, scipy.linalg as la, networkx as nx
src=pathlib.Path(sys.argv[1]);print('Q125 SHA256',hashlib.sha256(src.read_bytes()).hexdigest())
a=runpy.run_path(str(src)); masks=a['masks']; j=a['jfield']; S=a['S'];axis=a['axis']; n=len(masks)
g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from((i,k) for (i,k),x in j.items() if any(x))
H=np.zeros((n,n),complex);L=H.copy(); u=np.linalg.eigh(S)[1][:,:,1]
for i,k in g.edges:
    if i>k:i,k=k,i
    x,y=j[i,k]; c=float(x)+math.sqrt(5)*float(y)
    H[i,k]=1j*c;H[k,i]=H[i,k].conjugate()
    T=(np.eye(2)+S[i]@S[k])/math.sqrt(2*(1+axis[i]@axis[k]));z=np.vdot(u[i],T@u[k]);L[i,k]=1j*c*z;L[k,i]=L[i,k].conjugate()
# Native edges flip one bit, so parity grades each component.
par=np.array([int(x).bit_count()%2 for x in masks]);assert all(par[i]!=par[k] for i,k in g.edges)
ct=Counter(); bound=0; imbalance=0; hr=hl=0
for c in nx.connected_components(g):
    v=sorted(c);A=[i for i in v if par[i]==0];B=[i for i in v if par[i]==1]
    m=len(nx.algorithms.bipartite.maximum_matching(g.subgraph(v),top_nodes=A))//2 if A and B else 0
    rr=np.linalg.matrix_rank(H[np.ix_(A,B)],tol=1e-9) if A and B else 0
    rl=np.linalg.matrix_rank(L[np.ix_(A,B)],tol=1e-9) if A and B else 0
    ct[(len(A),len(B),m,rr,rl)]+=1
    bound+=len(v)-2*m;imbalance+=abs(len(A)-len(B));hr+=len(v)-2*rr;hl+=len(v)-2*rl
print('components (even,odd,matching,rankR,rankL):', sorted(ct.items()))
print('isolates',len(list(nx.isolates(g))),'imbalance bound',imbalance,'structural null bound',bound,'observed null R,L',hr,hl)
assert (hr,hl)==(112,84)
# Rank lower bound exact finite-field certificate for HR. Entries scaled by 5,
# field Q(sqrt5) specializes to F_1009 using sqrt5=244 (check).
p=1009;s=next(i for i in range(p) if i*i%p==5);print('prime/root',p,s)
def rank_mod(a):
    a=a.copy()%p;r=0
    for col in range(a.shape[1]):
        k=next((k for k in range(r,len(a)) if a[k,col]),None)
        if k is None:continue
        a[[r,k]]=a[[k,r]];a[r]=a[r]*pow(int(a[r,col]),-1,p)%p
        a[r+1:]=(a[r+1:]-a[r+1:,col,None]*a[r])%p;r+=1
        if r==len(a):break
    return r
F=np.zeros((n,n),dtype=np.int64)
for (i,k),(x,y) in j.items():
    assert (5*x).denominator==(5*y).denominator==1
    F[i,k]=(int(5*x)+s*int(5*y))%p; F[k,i]=-F[i,k]%p
A=np.where(par==0)[0];B=np.where(par==1)[0]
r=rank_mod(F[np.ix_(A,B)]);print('HR offdiag modular rank lower bound',r,'null upper bound',n-2*r)
assert r==(n-112)//2
# Explicitly distinguish matching bound and actual nullity, and rank of
# zero-mode projector overlap with gauge transformations: charge acts as scalar.
print('excess above structural bound R,L',hr-bound,hl-bound)
print('PASS: graph-protected and additional numerical nullity separated; no quotient applied')
# Exact rank over Q(sqrt(5)), not just a one-prime lower bound.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
K=sp.QQ.algebraic_field(sp.sqrt(5));rt=K.from_sympy(sp.sqrt(5))
# A bipartite block without the common factor i. Q125 coefficients exact.
for comp in nx.connected_components(g):
    if len(comp)==1:continue
    aa=sorted(i for i in comp if par[i]==0);bb=sorted(i for i in comp if par[i]==1)
    cols={b:k for k,b in enumerate(bb)}; rows={a:k for k,a in enumerate(aa)}; entries={}
    for i,k in g.subgraph(comp).edges:
        if i>k:i,k=k,i
        x,y=j[i,k];v=K.convert(sp.Rational(x.numerator,x.denominator))+rt*K.convert(sp.Rational(y.numerator,y.denominator))
        if par[i]:i,k=k,i;v=-v
        entries.setdefault(rows[i],{})[cols[k]]=v
    d=DomainMatrix(entries,(len(aa),len(bb)),K); r=d.rank();print('exact HR component rank',d.shape,r);assert r==83
# HL: independent spinor chart, intervals certify a right inverse for each
# rectangular block. Normalization of the local t spinor is a nonzero
# diagonal scaling and hence irrelevant to rank.
import mpmath as mp
mp.iv.dps=45
iv=mp.iv; rt5=iv.sqrt(5);phi=(1+rt5)/2
Wcoef=a['charge']['Wcoef']; coords=[];spin=[]
for mask in masks:
    w=[iv.mpf(int(x))+phi*int(y) for x,y in Wcoef[mask]]; norm=iv.sqrt(sum(x*x for x in w)); v=[x/norm for x in w];coords.append(v)
    x,y,z=v
    t=[1+z,iv.mpc(x,y)] if axis[len(spin),2]>=0 else [iv.mpc(x,-y),1-z]
    t=[iv.mpc(1+z,0),iv.mpc(x,y)] if axis[len(spin),2]>=0 else [iv.mpc(x,-y),iv.mpc(1-z,0)];spin.append(t)
for comp in nx.connected_components(g):
    if len(comp)==1:continue
    aa=sorted(i for i in comp if par[i]==0);bb=sorted(i for i in comp if par[i]==1)
    if len(aa)>len(bb):aa,bb=bb,aa
    rows={a:k for k,a in enumerate(aa)};cols={b:k for k,b in enumerate(bb)}; entries=[{} for i in aa]
    F=np.zeros((len(aa),len(bb)),complex)
    for i,k in g.subgraph(comp).edges:
        if i>k:i,k=k,i
        x,y=j[i,k];cur=iv.mpf(x.numerator)/x.denominator+rt5*iv.mpf(y.numerator)/y.denominator
        dot=sum(x*y for x,y in zip(coords[i],coords[k]));over=sum(iv.mpc(x.real,-x.imag)*y for x,y in zip(spin[i],spin[k]))
        val=2*iv.mpc(0,1)*cur*over/iv.sqrt(2*(1+dot))
        if i not in rows:i,k=k,i;val=iv.mpc(val.real,-val.imag)
        rr,cc=rows[i],cols[k];entries[rr][cc]=val; F[rr,cc]=complex(float(val.real.mid),float(val.imag.mid))
    R=np.linalg.pinv(F);scale=2**40
    # dyadic exact coefficients, interval multiplication (no BLAS in proof)
    ri=np.rint(R.real*scale).astype(np.int64);ii=np.rint(R.imag*scale).astype(np.int64)
    V=[[iv.mpc(iv.mpf(int(ri[i,j]))/scale,iv.mpf(int(ii[i,j]))/scale) for j in range(len(aa))] for i in range(len(bb))]
    err=[]
    for i,e in enumerate(entries):
        ss=iv.mpf(0)
        for jj in range(len(aa)):
            v=sum(x*V[k][jj] for k,x in e.items())-int(i==jj)
            # complex infinity bound by |Re|+|Im|, both interval-enclosed.
            ss+=abs(v.real)+abs(v.imag)
        err.append(float(ss.b));assert ss.b<iv.mpf('0.000001')
    print('HL interval-certified full row rank',F.shape[0],'max residual bound',max(err),'numeric min singular',np.linalg.svd(F,compute_uv=False)[-1])
print('EXACT HR rank and certified HL rank PASS')
# Second route: distinguish same-support reweighting from lifting zero-current
# links via the separately declared Q124 transport graph. No physical coefficient
# selected: integer values are rank witnesses for a polynomial family.
for ratio in [0,1,2,3,4]:
    F=np.zeros((n,n),dtype=np.int64)
    for (i,k),(x,y) in a['jfield'].items():
        if not (x or y):continue
        # two magnitude classes, sign from b; common overall factor dropped.
        F[i,k]=(1 if y>0 else -1)*(ratio if x else 1);F[k,i]=-F[i,k]
    print('two-class real rank witness hi/lo',ratio,'rank',rank_mod(F[np.ix_(A,B)]))
full=nx.Graph();full.add_nodes_from(range(n));full.add_edges_from((i,k) for i,k,b in a['links'])
ct2=Counter()
for c in nx.connected_components(full):
    aa=[i for i in c if par[i]==0];bb=[i for i in c if par[i]==1];m=len(nx.bipartite.maximum_matching(full.subgraph(c),top_nodes=aa))//2
    ct2[(len(aa),len(bb),m)]+=1
print('full 1032-link support component sizes/matching',sorted(ct2.items()))
# Add real Hermitian adjacency for precisely the previously zero-current links.
# In F_1009 both sqrt5 and i exist, so a nonzero determinant specialization
# certifies nonzero determinant over Q(sqrt5,i) (and polynomial generic rank).
iunit=next(i for i in range(p) if i*i%p==p-1)
W=np.zeros((n,n),dtype=np.int64);Adj=W.copy()
for (i,k),(x,y) in a['jfield'].items():
    if x or y:
        W[i,k]=iunit*(int(5*x)+s*int(5*y))%p;W[k,i]=-W[i,k]%p
    else:Adj[i,k]=Adj[k,i]=5
for t in [0,1,2,3]:
    r=rank_mod((W+t*Adj)[np.ix_(A,B)]);print('zero-link adjacency family witness t',t,'modular rank',r,'null upper',n-2*r)
# Exact kernel of graph parity commutator for native and generic family:
# every component is bipartite even after new links, so index persists where
# imbalance remains. A one-point rank witness is not a physical coefficient.
# Hall obstruction for every parity-odd matrix supported on all original links.
from collections import deque
left=set(A.tolist());right=set(B.tolist());matching=nx.bipartite.maximum_matching(full,top_nodes=left)
for side in [left,right]:
    reached=set(x for x in side if x not in matching); queue=deque(reached); opposite=set()
    while queue:
        x=queue.popleft()
        for y in full[x]:
            if matching.get(x)==y:continue
            if y not in opposite:
                opposite.add(y)
                if y in matching and matching[y] not in reached:reached.add(matching[y]);queue.append(matching[y])
    neigh=set().union(*(set(full[x]) for x in reached));assert neigh==opposite
    print('Hall witness sizes',len(reached),len(neigh),'deficiency',len(reached)-len(neigh))
    assert len(reached)-len(neigh)==18
# Positive covariant graph Dirichlet operator, an explicit new mass-squared
# term (not the original Q161 factorized action). Its kernel consists of
# parallel sections, so no coefficient fitting is needed for gap existence.
Dr=np.diag([full.degree(i) for i in range(n)]).astype(complex);Dl=Dr.copy();edge_z={}
for i,k in full.edges:
    if i>k:i,k=k,i
    T=(np.eye(2)+S[i]@S[k])/math.sqrt(2*(1+axis[i]@axis[k]));z=np.vdot(u[i],T@u[k]);edge_z[i,k]=z;edge_z[k,i]=z.conjugate()
    Dr[i,k]=Dr[k,i]=-1;Dl[i,k]=-z;Dl[k,i]=-z.conjugate()
# Exact check of HR constant vector using rational current pairs.
from fractions import Fraction
row=[[Fraction(0),Fraction(0)] for _ in range(n)]
for (i,k),(x,y) in a['jfield'].items():
    row[i][0]+=x;row[i][1]+=y;row[k][0]-=x;row[k][1]-=y
print('HR nonzero exact row sums',sum(any(x) for x in row))
# Find a nonflat Wilson cycle and certify by interval arithmetic using the
# gauge-invariant product of unnormalized spinor overlaps (positive scales
# cannot change sign of imaginary part).
for cy in nx.cycle_basis(full):
    zz=np.prod([edge_z[i,k] for i,k in zip(cy,cy[1:]+cy[:1])])
    if abs(zz.imag)>0.1:
        val=iv.mpc(1,0)
        for i,k in zip(cy,cy[1:]+cy[:1]):val*=sum(iv.mpc(x.real,-x.imag)*y for x,y in zip(spin[i],spin[k]))
        assert val.imag.a>0 or val.imag.b<0
        print('nontrivial HL holonomy cycle masks',[masks[i] for i in cy], 'Wilson',zz,'certified unnormalized imaginary interval',val.imag)
        break
else:raise AssertionError('no certified loop')
print('Dirichlet numeric smallest eigenvalues R,L',la.eigvalsh(Dr)[:3],la.eigvalsh(Dl)[:3])
print('mass-squared diagnostic Hch^2+D smallest eigenvalues R,L',la.eigvalsh(H@H+Dr)[:3],la.eigvalsh(L@L+Dl)[:3])
# Any positive coefficient of D has same kernel intersection; the value one
# is only a numerical witness, not a chosen physical relative scale.
# Static spectral functional of the explicit extension in dimensionless source
# units, NOT the v61 Maxwell coefficient. t=1 diagnostic only.
for name,M,D in [('R',H,Dr),('L',L,Dl)]:
    x=la.eigvalsh(M@M); y=la.eigvalsh(M@M+D)
    for E in [0.1,1.,10.]:
        a0=np.sum(1/(E+x));a1=np.sum(1/(E+y));assert a1<a0
        print('dimensionless source resolvent',name,E,'original',a0,'extended',a1,'ratio',a1/a0)
# B2: commutant of all fixed Q124 link holonomies on a connected graph.
# A single nonreal loop separates eigenlines; all preserve the local S.
# Q96 representations: 3 generations + conjugates. Count joint eigenlabels
# using integer units 1/3 of the archived charge; holonomy +/- or trivial.
labels=Counter()
for gen in range(3):
    for Y3 in [0,0,0,-2]: # q_plus*3 =2 or 0; q_minus*3=-1 or -3
        qp=Y3+2;qm=Y3-1
        labels[('+',qp)]+=1;labels[('-',qm)]+=1
        labels[('-',-qp)]+=1;labels[('+',-qm)]+=1
    for q in [2,2,2,-1,-1,-1,-3,0]:
        labels[('0',q)]+=1;labels[('0',-q)]+=1
assert sum(labels.values())==96
print('fixed background joint holonomy/charge multiplicities',sorted(labels.items()))
print('fixed background charge-preserving parallel unitary Lie dimension',sum(v*v for v in labels.values()))
