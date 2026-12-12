# All common Euclidean orientations of the actual five registered solid embeddings.
from itertools import permutations,product,combinations
from pathlib import Path
import sys,numpy as np
src=Path(sys.argv[1] if len(sys.argv)>1 else 'nov7.py').read_text().split('# The same 64 histories')[0]
exec('\n'.join(l for l in src.splitlines() if not l.startswith(('Delta=','eta='))))
vid=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in geom.values()]);K=(D@D+Cbridge)[np.ix_(vid,vid)];F=C@Plinear
fc=np.array([points[f].mean(axis=0) for f in faces]);W=np.zeros((20,20))
for v in range(12):
    ix=np.flatnonzero(C[:,v])
    for i,j in combinations(ix,2):
        if face_adj[i,j]:continue
        a=np.sign(points[v]@np.cross(fc[i],fc[j]));W[i,j]+=a;W[j,i]-=a
J=W/np.sqrt(15)
count={k:0 for k in names};common=[];errs=[];allflags=[]
for perm in permutations(range(3)):
    parity=(-1)**sum(perm[i]>perm[j] for i,j in combinations(range(3),2))
    for signs in product([-1,1],repeat=3):
        R=np.diag(signs)@np.eye(3)[list(perm)];maps={};flags=[]
        for name in names:
            a=geom[name]['points'];b=a@R.T;d=np.linalg.norm(b[:,None,:]-a[None,:,:],axis=-1);ok=np.max(d.min(axis=1))<1e-10
            if ok:count[name]+=1;maps[name]=d.argmin(axis=1)
            flags.append(ok)
        assert flags==[np.prod(signs)==1,True,True,parity==1,parity==1]
        if all(flags):
            common.append(R);Pv=np.zeros((50,50))
            for name in names:
                m=maps[name];o=geom[name]['v_offset'];Pv[o+m,o+np.arange(len(m))]=1
            m=maps['icosahedron'];Pf=np.zeros((20,20));lk={frozenset(f):i for i,f in enumerate(faces)}
            for i,f in enumerate(faces):Pf[lk[frozenset(m[f])],i]=1
            errs.append([np.linalg.norm(K@Pv-Pv@K),np.linalg.norm(F@Pv-Pf@F),np.linalg.norm(J@Pf-Pf@J),np.linalg.norm(P3@Pf-Pf@P3),np.linalg.norm(P5@Pf-Pf@P5)])
            assert round(np.linalg.det(R))==1
print('signed permutation counts by solid',count,'common',len(common),'max residuals K, F, J, P3, P5',np.max(errs,axis=0))
assert len(common)==12
def key(R):return tuple(R.astype(int).ravel())
G={key(R) for R in common};assert all(key(a@b) in G for a in common for b in common)
orders={}
for R in common:
    a=np.eye(3);k=0
    while True:
        a=a@R;k+=1
        if key(a)==key(np.eye(3)):break
    orders[k]=orders.get(k,0)+1
print('common orientation group order census',orders)
assert orders=={1:1,2:3,3:8}
rng=np.random.default_rng(20261212);v=rng.normal(size=50);d=Eglobal[:,:3]@Eglobal[:,:3].T@v;q=Eglobal[:,3:]@Eglobal[:,3:].T@v
h=Ph@(F@(d+q))**2;hrev=Ph@(F@(-d+q))**2
print('dipole reversal source exact law residual',np.linalg.norm(hrev-(-P3+P5)@h),'geometry stiffness cross dKq',d@K@q,'energy difference',.5*((-d+q)@K@(-d+q)-(d+q)@K@(d+q)))
