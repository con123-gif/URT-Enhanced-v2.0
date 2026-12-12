#!/usr/bin/env python3
"""All-five radial overlay, integer chain maps, metric pullback. Requires pinned NOV7 source.
No target constants executed. All embedding choices retained from source. Float topology candidate,
integer boundary and chain identities exact once topology assembled.
"""
import sys, hashlib
import numpy as np
from itertools import combinations
from scipy.spatial import ConvexHull
from scipy.linalg import eigvalsh
from collections import Counter, defaultdict
source=open(sys.argv[1],'rb').read()
assert hashlib.sha256(source).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
s=source.decode().split('# Original six-bit')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=','theta=')))
a={};exec(s,a)
geom=a['geom'];names=a['names']; D=a['D']; Cbridge=a['Cbridge']
# Edge orientations are the original ordered vertex indices.
def unit(x): return x/np.linalg.norm(x)
def angle(x,y): return np.arctan2(np.linalg.norm(np.cross(x,y)),np.dot(x,y))
V=[]; arcs=[]; originals=[]
def insert(x):
    x=unit(x)
    for i,y in enumerate(V):
        if np.linalg.norm(x-y)<1e-9:return i
    V.append(x);return len(V)-1
for name in names:
    g=geom[name]; vv=[insert(p) for p in g['points']]; originals.append(vv)
    for i,j in sorted(set(tuple(sorted((i,j))) for f in g['faces'] for i,j in zip(f,f[1:]+f[:1]))):
        arcs.append((vv[i],vv[j]))
assert len(arcs)==90
base=len(V)
N=[unit(np.cross(V[i],V[j])) for i,j in arcs]
def on_arc(x,i,j):
    return abs(angle(V[i],x)+angle(x,V[j])-angle(V[i],V[j]))<1e-8
for m,n in combinations(range(len(arcs)),2):
    cr=np.cross(N[m],N[n]);
    if np.linalg.norm(cr)<1e-10:continue
    for x in [unit(cr),-unit(cr)]:
        if on_arc(x,*arcs[m]) and on_arc(x,*arcs[n]):insert(x)
# Split every arc at every overlay vertex on it, including collinear overlaps.
paths=[]; edges=set()
for i,j in arcs:
    path=sorted([k for k,x in enumerate(V) if on_arc(x,i,j)],key=lambda k:angle(V[i],V[k]));assert path[0]==i and path[-1]==j
    p=list(zip(path,path[1:]));paths.append(p);edges.update(tuple(sorted(e)) for e in p)
E=sorted(edges); ed={e:i for i,e in enumerate(E)}
neigh=defaultdict(list)
for i,j in E:neigh[i].append(j);neigh[j].append(i)
for i,ns in neigh.items():
    z=V[i];u=unit(V[ns[0]]-np.dot(V[ns[0]],z)*z);w=np.cross(z,u)
    ns.sort(key=lambda j:np.arctan2(np.dot(V[j],w),np.dot(V[j],u)))
# Keep the face on the left, next edge clockwise from incoming reversed edge.
unseen={(i,j) for i,j in E}|{(j,i) for i,j in E}; faces=[]
while unseen:
    start=min(unseen); cur=start; f=[]
    while True:
        assert cur in unseen;unseen.remove(cur);i,j=cur;f.append(i)
        ns=neigh[j];cur=(j,ns[(ns.index(i)-1)%len(ns)])
        if cur==start:break
    assert len(f)>=3;faces.append(f)
B1=np.zeros((len(V),len(E)),dtype=np.int64);B2=np.zeros((len(E),len(faces)),dtype=np.int64)
for k,(i,j) in enumerate(E):B1[i,k]=-1;B1[j,k]=1
for k,f in enumerate(faces):
    for i,j in zip(f,f[1:]+f[:1]):B2[ed[tuple(sorted((i,j)))],k]=1 if i<j else -1
assert not np.any(B1@B2);assert np.all(np.sum(abs(B2),axis=1)==2);assert not np.any(B2.sum(axis=1));assert len(V)-len(E)+len(faces)==2
# Integer maps; face label by ray hitting coarse polyhedron, verified by exact boundaries.
cent=[unit(np.sum([V[i] for i in f],axis=0)) for f in faces]
def normal(p):
    v=unit(np.cross(p[1]-p[0],p[2]-p[0]));return v if np.dot(v,p.mean(axis=0))>0 else -v
# triangle solid angle formula, positive for oriented minor triangles.
def triangle(x,y,z):return 2*np.arctan2(np.dot(x,np.cross(y,z)),1+np.dot(x,y)+np.dot(y,z)+np.dot(z,x))
areas=np.array([sum(triangle(c,V[i],V[j]) for i,j in zip(f,f[1:]+f[:1])) for c,f in zip(cent,faces)])
assert min(areas)>0 and abs(sum(areas)-4*np.pi)<1e-10
maps=[]; idx=0; margin=1.
for si,name in enumerate(names):
    g=geom[name]; nv,ne,nf=(g[k] for k in ('V','E','F'))
    J0=np.zeros((len(V),nv),int);J0[originals[si],range(nv)]=1
    J1=np.zeros((len(E),ne),int)
    for j,p in enumerate(paths[idx:idx+ne]):
        for u,v in p:J1[ed[tuple(sorted((u,v)))],j]=1 if u<v else -1
    idx+=ne
    normals=np.array([normal(g['points'][f]) for f in g['faces']]);offs=np.array([np.dot(n,g['points'][f[0]]) for n,f in zip(normals,g['faces'])]);score=np.array(cent)@(normals/offs[:,None]).T
    labels=np.argmax(score,axis=1);sr=np.sort(score,axis=1);margin=min(margin,np.min(sr[:,-1]-sr[:,-2]));J2=np.zeros((len(faces),nf),int);J2[range(len(faces)),labels]=1
    assert np.array_equal(B1@J1,J0@g['b1']);assert np.array_equal(B2@J2,J1@g['b2']);assert np.all(J2.sum(axis=1)==1)
    assert np.linalg.matrix_rank(J1)==ne and np.linalg.matrix_rank(J2)==nf
    ca=areas@J2;assert np.max(abs(ca-4*np.pi/nf))<1e-10
    maps.append((J0,J1,J2));print(name,'arc splits',dict(sorted(Counter(np.sum(abs(J1),axis=0)).items())),'face splits',dict(sorted(Counter(J2.sum(axis=0)).items())),'area range',ca.min(),ca.max())
print('overlay V,E,F',len(V),len(E),len(faces),'native unique vertices',base,'degree histogram',dict(sorted(Counter(map(len,neigh.values())).items())),'faces',dict(sorted(Counter(map(len,faces)).items())))
print('face assignment score margin',margin,'min area',min(areas),'total area',sum(areas))
# Distinct metric-weighted geometry: chain pushforward, degree-preserving map J.
# Edge length and face solid angle are additive under subdivision. Vertex weights unit.
length=np.array([angle(V[i],V[j]) for i,j in E]); weights=[np.ones(len(V)),length,areas]
for d,w in enumerate(weights):
    J=np.hstack([m[d] for m in maps]); G=J.T@(w[:,None]*J); ev=eigvalsh(G); rank=np.sum(ev>1e-10)
    print('degree',d,'direct-sum columns',J.shape[1],'rank',rank,'nullity',J.shape[1]-rank,'positive eigen interval',ev[-rank],ev[-1]); print('shared overlap block ranks',[[int(np.linalg.matrix_rank(m[d].T@(w[:,None]*n[d]))) for n in maps] for m in maps])
# 4D cylinder extension connecting five copies of one overlay, embedded at t=0..4.
# Chain boundary of prisms: d(p x I)=d p x I + (-1)^deg p x (v1-v0).
# Test exact integer tensor-product chain condition without allocating full matrices.
I=np.array([[-1],[1]],int);assert np.array_equal(B1@B2,np.zeros((len(V),len(faces)),int))
# Independent metric derivative: homogeneous angular geometry is unchanged by any common scale;
# affine shear changes edge angular metric. Derivative by tangent projection, compare central diff.
S=np.diag([1.,-1.,0.]);
def stretch(v,t):return unit(v+t*S@v)
vv=np.array(V); tang=vv@S.T-np.sum(vv*(vv@S.T),axis=1)[:,None]*vv
analytic=np.array([-(np.dot(tang[i],V[j])+np.dot(V[i],tang[j]))/np.sin(l) for (i,j),l in zip(E,length)])
h=1e-6; fd=np.array([(angle(stretch(V[i],h),stretch(V[j],h))-angle(stretch(V[i],-h),stretch(V[j],-h)))/(2*h) for i,j in E]);print('edge angular shear derivative max FD error',max(abs(analytic-fd)))
assert max(abs(analytic-fd))<1e-7
J=np.hstack([m[1] for m in maps]); dg=J.T@(analytic[:,None]*J);print('edge Gram shear derivative Frobenius',np.linalg.norm(dg),'trace',np.trace(dg))
# Independent alternative: radial unit-normalized embedding is scale invariant, actual native Cbridge remains fixed.
# Comparing pullback Gram nullity to Cbridge: not same as a stiffness; exact common geometry is a quotient, not an isometric lift.
print('native Cbridge rank',np.linalg.matrix_rank(Cbridge),'overlay map total rank',sum(np.linalg.matrix_rank(np.hstack([m[d] for m in maps])) for d in range(3)))
# Independent exact ray construction in Z[phi]; avoid any float tolerances for
# intersections, membership, equality, and verify exact rank with modular lower bounds.
from fractions import Fraction as Q
zero=(0,0); one=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def mul(a,b):return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def sign(a):
    # a+b phi=(2a+b+b sqrt(5))/2; exact sign by comparing squares.
    x,y=2*a[0]+a[1],a[1]
    if not y:return (x>0)-(x<0)
    if not x:return (y>0)-(y<0)
    if (x>0)==(y>0):return 1 if x>0 else -1
    return ((x>0)-(x<0)) if x*x>5*y*y else ((y>0)-(y<0))
def dot(a,b):return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def cross(a,b):return tuple(add(mul(a[(i+1)%3],b[(i+2)%3]),neg(mul(a[(i+2)%3],b[(i+1)%3]))) for i in range(3))
def div(a,b):
    norm=b[0]**2+b[0]*b[1]-b[1]**2
    return tuple(Q(z,norm) for z in mul(a,(b[0]+b[1],-b[1])))
def key(v):
    c=next(x for x in v if x!=zero)
    return (sign(c),tuple(div(x,c) for x in v))
def nvec(v):return tuple(neg(x) for x in v)
def fl(v):return unit(np.array([x+y*a['phi'] for x,y in v]))
def raw(v):
    vals=[]
    for x in v:
        z=[(i,j) for i in range(-2,3) for j in range(-2,3) if abs(x-i-j*a['phi'])<1e-12];assert len(z)==1;vals.append(z[0])
    return tuple(vals)
ex={}; exarc=[]
for name in names:
    g=geom[name];vv=[raw(p) for p in g['points']]
    for v in vv:ex[key(v)]=v
    for i,j in sorted(set(tuple(sorted((i,j))) for f in g['faces'] for i,j in zip(f,f[1:]+f[:1]))):
        exarc.append((vv[i],vv[j],cross(vv[i],vv[j])))
def contains(x,arc):
    u,v,n=arc
    return dot(n,x)==zero and sign(dot(cross(u,x),n))>=0 and sign(dot(cross(x,v),n))>=0
for arc,b in combinations(exarc,2):
    v=cross(arc[2],b[2]);
    if all(x==zero for x in v):continue
    for x in [v,nvec(v)]:
        if contains(x,arc) and contains(x,b):ex[key(x)]=x
assert len(ex)==len(V)
ids={};
for k,v in ex.items():
    i=int(np.argmin(np.linalg.norm(np.array(V)-fl(v),axis=1)));assert np.linalg.norm(V[i]-fl(v))<1e-10;ids[k]=i
assert len(set(ids.values()))==len(V)
for arc,p in zip(exarc,paths):
    contained={ids[k] for k,v in ex.items() if contains(v,arc)}
    assert contained==set(sum(([i,j] for i,j in p),[]))
print('exact Q(phi) rays and every arc membership independently certified',len(ex),len(exarc))
# Certify exact cyclic order with sign of the oriented tangent pair for each
# consecutive pair: every local angular gap is strictly below pi.
byid={ids[k]:v for k,v in ex.items()}; count=0
for i,ns in neigh.items():
    for j,k in zip(ns,ns[1:]+ns[:1]):
        assert sign(dot(byid[i],cross(byid[j],byid[k])))>0;count+=1
print('exact positive tangent gaps',count)
# Modular ranks provide rational lower bounds. Degree2 upper bound is four
# independent relations among the five identical fundamental cycles.
def modrank(A,p=1000003):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,j]);
        if not len(nz):continue
        i=r+nz[0];A[[r,i]]=A[[i,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        ix=np.flatnonzero(A[r+1:,j])+r+1;A[ix]=(A[ix]-A[ix,j,None]*A[r])%p;r+=1
        if r==A.shape[0]:break
    return r
J=[np.hstack([m[d] for m in maps]) for d in range(3)]
assert [modrank(x) for x in J]==[38,90,46]
# Image chain ranks, exact upper bounds by inclusion of native direct-sum boundaries.
assert modrank(B1@J[1])==35 and modrank(B2@J[2])==45
assert modrank(B1)==len(V)-1 and modrank(B2)==len(faces)-1
print('exact rational image ranks',[38,90,46],'boundary ranks',[35,45],'image Betti',[3,10,1])
print('full overlay Betti',[1,0,1],'image->full induces H0 rank1 H1 rank0 H2 rank1')
# Native hidden channels under the common-sphere L2 metric (not an elapsed-time law).
# Each solid's face partition has equal areas, so columns normalized by sqrt(area)
# give isometric embeddings into the shared piecewise-constant scalar functions.
I=maps[-1][2];ico=geom['icosahedron'];C=np.zeros((20,12)); A=np.zeros((20,20))
for k,f in enumerate(ico['faces']):
    C[k,f]=1
    for j,g in enumerate(ico['faces']): A[k,j]=len(set(f)&set(g))==2
P=np.eye(20)-C@np.linalg.inv(C.T@C)@C.T; L=3*np.eye(20)-A
P3=P@(5*np.eye(20)-L)/2;P5=P@(L-3*np.eye(20))/2
W=[np.sqrt(areas)[:,None]*m[2]/np.sqrt(4*np.pi/len(m[2][0])) for m in maps]
assert max(np.linalg.norm(w.T@w-np.eye(w.shape[1])) for w in W)<1e-12
R=[]
for name,w in zip(names[:-1],W[:-1]):
    M=W[-1].T@w; T=M@M.T; R.append(T)
    print('L2 transfer',name,'hidden trace3,5,cross Fro',np.trace(P3@T),np.trace(P5@T),np.linalg.norm(P3@T@P5),'channel ranks',np.linalg.matrix_rank(M.T@P3,tol=1e-10),np.linalg.matrix_rank(M.T@P5,tol=1e-10))
# Compare deterministic successive projection (lossy) and incoherent equal mixture.
# Equal mixture is a declared diagnostic, not selected by native evolution.
T=sum(R)/len(R); print('equal other-solid projection', 'hidden mean return',np.trace(P3@T)/4,np.trace(P5@T)/4,'coherent cross',np.linalg.norm(P3@T@P5))
# Geometry-only hidden mixing is independent of angular metric under full-sphere parity.
# Check exact native orientation: all but tetrahedral face partitions are inversion invariant.
inv=[int(np.argmin(np.linalg.norm(np.array(V)+v,axis=1))) for v in V];print('antipodal vertices absent',sum(np.linalg.norm(np.array(V)[i]+v)>1e-10 for i,v in zip(inv,V)))
# Phase-mixed amplitude diagnostic: retain parity rather than discard it by power averaging.
for j in [0,1,2,3]:
    z=P3@R[j]@P5; print('mix singulars',names[j],np.linalg.svd(z,compute_uv=False)[:4].tolist())
