"""Harmonic covariance and Q161 A4 flavor test. No frozen mismatch imported.
Usage python vacuum.py /path/to/pinned/NOV7.py
"""
import sys,hashlib,itertools
import numpy as np
from scipy.linalg import eigh
from pathlib import Path
np.set_printoptions(precision=14,suppress=True,linewidth=160)
src=Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(src).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
s=src.decode().split('# The same 64 histories')[0]
s='\n'.join(x for x in s.splitlines() if not x.startswith(('Delta=','eta=','theta=')))
g={};exec(s,g)
C,P3,P5,Ph=[g[x] for x in ('C','P3','P5','Ph')]; points=g['points'];faces=g['faces'];R=C@g['Plinear']
inds=np.concatenate([np.arange(x['offset'],x['offset']+x['V']) for x in g['geom'].values()]);K=(g['D']@g['D']+g['Cbridge'])[np.ix_(inds,inds)]
lam,V=eigh(K);sel=lam>1e-10;assert np.linalg.norm(R@V[:,~sel])<1e-11
B=C.T@(P3*P5)@C; vals,vec=eigh(B);lo=vec[:,np.abs(vals-(5-2*np.sqrt(5))/15)<1e-10];hi=vec[:,np.abs(vals-(5+2*np.sqrt(5))/15)<1e-10]
assert lo.shape==hi.shape==(12,3)
O=[]
for f in faces:
    i,j,k=f
    if np.dot(np.cross(points[j]-points[i],points[k]-points[i]),points[i])<0:j,k=k,j
    a=np.zeros((12,12))
    for v,w in [(i,j),(j,k),(k,i)]:a[v,w]+=1;a[w,v]-=1
    O.append(a)
O=np.array(O); T=np.einsum('ia,fij,jb->abf',lo,O,hi); S=np.einsum('ia,ib->abi',lo,hi)
cent=C@points/3;W=np.zeros((20,20))
for i,j in itertools.combinations(range(20),2):
    common=set(faces[i])&set(faces[j])
    if len(common)==1:
        v=next(iter(common)); W[i,j]=np.sign(np.dot(points[v],np.cross(cent[i],cent[j]))); W[j,i]=-W[i,j]
assert np.linalg.norm(W@W+15*Ph)<1e-10
np.testing.assert_allclose(T.reshape(9,20).T@T.reshape(9,20),1.5*P3,atol=1e-12)
np.testing.assert_allclose(S.reshape(9,12).T@T.reshape(9,20),0,atol=1e-12)
F=np.stack([S@C.T,T@P3,T@W@P5/np.sqrt(15)])
rot=[]
for perm in [(0,1,2),(1,2,0),(2,0,1)]:
    for sign in itertools.product((-1,1),repeat=3):
        if np.prod(sign)!=1:continue
        rot.append(np.diag(sign)@np.eye(3)[list(perm)])
perms=[]
for A in rot:
    p=np.array([np.argmin(np.linalg.norm(points-A@v,axis=1)) for v in points]);assert np.max(np.linalg.norm(points[p]-points@A.T,axis=1))<1e-10
    pf=np.array([next(i for i,f in enumerate(faces) if set(f)==set(p[list(f0)])) for f0 in faces]);perms.append((p,pf))
L=np.array([lo.T@np.eye(12)[:,p]@lo for p,_ in perms]); H=np.array([hi.T@np.eye(12)[:,p]@hi for p,_ in perms])
Q4=np.mean([np.eye(20)[:,p] for _,p in perms],axis=0)
print('A4 invariant ranks P3/P5',np.trace(P3@Q4),np.trace(P5@Q4));print('flavor representation character',np.round(np.trace(L,axis1=1,axis2=2),10),np.round(np.trace(H,axis1=1,axis2=2),10))
print('A4 flavor fixed dimension',np.mean(np.trace(L,axis1=1,axis2=2)*np.trace(H,axis1=1,axis2=2)))
for typ,w in [('static inverse',1/lam[sel]),('canonical real vacuum',.5/np.sqrt(lam[sel]))]:
    Z=(R@V[:,sel]*w)@(R@V[:,sel]).T;f=np.diag(Z);Cov=2*Z**2
    print('\n',typ,'face variance min/max',f.min(),f.max(),'invariance error',max(np.linalg.norm(Z-Z[np.ix_(p,p)]) for _,p in perms))
    print('mean projected norm P3,P5',np.linalg.norm(P3@f),np.linalg.norm(P5@f));print('mean face A4 residual',np.linalg.norm(Q4@f-f))
    print('mean raw flavor norms',np.linalg.norm(F@f,axis=(1,2)))
    for a in range(3):
        y=F[a]@f; print('channel',a,'mean Y singular values',np.linalg.svd(y,compute_uv=False),'A4 covariance residual',max(np.linalg.norm(l@y@h.T-y) for l,h in zip(L,H)))
    print('flavor combined response left Gram cross: coefficients for any species weights')
    for a in range(3):
        for b in range(a,3):
            corr=np.einsum('ijf,ljg,fg->il',F[a],F[b],Cov+np.outer(f,f))
            conn=np.einsum('ijf,ljg,fg->il',F[a],F[b],Cov)
            print(a,b,'full scalar',np.trace(corr)/3,'non-scalar norm',np.linalg.norm(corr-np.eye(3)*np.trace(corr)/3),'connected scalar',np.trace(conn)/3,'non-scalar norm',np.linalg.norm(conn-np.eye(3)*np.trace(conn)/3))
    p3=Q4@P3; p5=Q4@P5
    print('source connected singlet variances',np.trace(p3@Cov),np.trace(p5@Cov),'total',np.trace(P3@Cov),np.trace(P5@Cov))
print('PASS')
w=np.sqrt(lam[sel]); A=(R@V[:,sel])/np.sqrt(2*w)
terms=[]
for i in range(len(w)):
    for j in range(i,len(w)):
        v=A[:,i]*A[:,j]*(2 if i!=j else np.sqrt(2))
        terms.append((w[i]+w[j],v))
terms.sort(key=lambda t:t[0]);groups=[]
for e,v in terms:
    if not groups or abs(groups[-1][0]-e)>1e-9:groups.append((e,[]))
    groups[-1][1].append(v)
print('\ncanonical vacuum: line-resolved 2-quantum response')
whole=np.zeros((20,20));err=0.;err_cov=0.;rows=[];flav=[]
for e,vs in groups:
    X=np.array(vs).T;J=X@X.T;whole+=J
    err_cov=max(err_cov,max(np.linalg.norm(J-J[np.ix_(p,p)]) for _,p in perms))
    powers=np.array([np.trace(p@J) for p in (P3,P5)])
    if sum(powers)>1e-10:rows.append((e,len(vs),*powers))
    for a in range(3):
        for b in range(3):
            B=np.einsum('ijf,ljg,fg->il',F[a],F[b],J)
            err=max(err,np.linalg.norm(B-np.trace(B)/3*np.eye(3)))
    if sum(powers)>1e-10:
        G=np.array([[np.einsum('ijf,ijg,fg->',F[a],F[b],J)/3 for b in range(3)] for a in range(3)])
        flav.append((e,G))
print('mode pairs',len(terms),'distinct numeric energies',len(groups),'visible hidden lines',len(rows))
print('all line A4 residual',err_cov,'all flavor residue nonscalar residual',err)
print('sum rule residual',np.linalg.norm(whole-Cov));assert np.linalg.norm(whole-Cov)<1e-11
assert err<1e-11
for row in rows[:12]:print('line',row)
for e,G in flav[:4]: print('line weight coefficient matrix',e,G)
