import sys, hashlib, pathlib
import numpy as np
from scipy.linalg import eigh
from math import pi,e
p=pathlib.Path(sys.argv[1]); src=p.read_text(); assert hashlib.sha256(p.read_bytes()).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
# Read native geometry, excluding mismatch and equilibrium inputs entirely.
pre=src.split('# D6 -> H3 signed conjugate rates')[0]
pre='\n'.join(x for x in pre.splitlines() if not x.startswith(('Delta=','eta=','r=','theta=')))
ns={}; exec(compile(pre,str(p),'exec'),ns)
E=ns['Eglobal']; D=ns['D']; C=ns['C']; I=ns['Iico']; R=C@I; P=ns['Ph']; R3=ns['P3']; R5=ns['P5']; N=24; r=pi/e; theta=2*pi/((1+np.sqrt(5))/2)**2
vid=np.concatenate([np.arange(g['offset'],g['offset']+g['V']) for g in ns['geom'].values()]); K=(D@D+ns['Cbridge'])[np.ix_(vid,vid)]
w,V=eigh(K); keep=w>1e-9; w=w[keep]; V=V[:,keep]; B=V.T@E; assert np.linalg.norm(B.T@B-np.eye(8))<1e-12
T=np.einsum('af,fi,fj->aij',P,R,R); row=np.einsum('aij,aij->i',T,T); print('T squared x row',row[0]); assert np.max(np.abs(T[:,:3,:3]))<1e-13
s=2*r*r*(1-np.cos(2*pi*np.arange(N)/N-theta)); print('winding min',s.argmin(),s.min()); Cov=sum(B.T@(((w+si)**(-.5))[:,None]*B) for si in s)/N
S=np.einsum('aij,jk,alk->il',T,Cov,T)
print('S eig',eigh(S,eigvals_only=True)); print('Cov eig',eigh(Cov,eigvals_only=True)); print('K compression x', (E.T@K@E)[0,0]); print('Wick scalar',N*.5*np.einsum('aij,ik,jl,akl',T,Cov,Cov,T))
# eliminate ordinary inactive directions exactly at each winding. This minimizer is not E u.
m=int(np.argmin(s)); A=B.T@((1/(w+s[m]))[:,None]*B); Q=np.linalg.inv(A)/2; Pfull=B.T@((w+s[m])[:,None]*B)/2
print('general threshold',eigh(Q,S,eigvals_only=True)[0]); print('pure dipole threshold',eigh(Q[:3,:3],S[:3,:3],eigvals_only=True)[0]); print('quadratic x raw and relaxed',Pfull[0,0],Q[0,0]);
v=1/128; print('trial E x per ring',N*(Pfull[0,0]+v*row[0]),N*(Pfull[0,0]+v*row[0]-S[0,0])); print('relaxed x per ring',N*(Q[0,0]+v*row[0]),N*(Q[0,0]+v*row[0]-S[0,0]));
# Axial C5-fixed vectors in ico source basis; normalized dipole and traceless quadrupole.
axes=ns['unitrows'](ns['ico']['points']); pts=axes; unique=[n for n in axes if next(x for x in n if abs(x)>1e-9)>0]
for n in unique:
    d=I.T@(pts@n); q=I.T@((pts@n)**2-1/3); d/=np.linalg.norm(d); q/=np.linalg.norm(q); U=np.stack([d,q],axis=1)
    dark=np.einsum('aij,ip,jq->apq',T,U,U); assert np.linalg.norm(dark)<1e-13
    ev,vec=eigh(U.T@Q@U,U.T@S@U); u=U@vec[:,0]; print('C5 plane',n,'dark residual',np.linalg.norm(dark),'thresholds',ev,'u',u,'dipole share',np.linalg.norm(u[:3])**2/np.linalg.norm(u)**2)
# Full eigendirection, test whether it is itself dark; if not, use its symmetry orbit.
lam,uu=eigh(Q,S); u=uu[:,0]; print('unrestricted minimizing h norm',np.linalg.norm(np.einsum('aij,i,j->a',T,u,u)))
# candidate exact dark subspace from symmetry about coordinate axis 2-fold: quadrupole only linear mixed kernel.
for k in range(3):
    L=T[:,k,3:]; _,sv,vt=np.linalg.svd(L); print('d axis mixed rank',k,sv)
    Z=vt[sum(sv>1e-12):].T
    if Z.shape[1]:
        if Z.shape[1]==2:
            h=np.einsum('aij,ip,jq->apq',T[:,3:,3:],Z,Z)
            norms=np.linalg.norm(h.reshape(len(h),-1),axis=1); aa=h[norms.argmax()]; roots=np.roots([aa[1,1],2*aa[0,1],aa[0,0]])
            for root in roots:
                q=Z@np.array([1,root]); res=np.linalg.norm(np.einsum('aij,i,j->a',T[:,3:,3:],q,q)); print('axis dark quad complex root',root,'res',res)
crit=eigh(Q[:3,:3],S[:3,:3],eigvals_only=True)[0]; Lcrit=Q-crit*S; print('critical quadratic',np.round(Lcrit,12))
for d in [np.array([1.,1,1]),np.array([1.,2,3]),np.array([1.,2,0]),np.array([1.,0,0])]:
 d/=np.linalg.norm(d); M=np.einsum('aij,i->aj',T[:,:3,3:],d); _,sv,vt=np.linalg.svd(M); q=vt[-1]; print('boundary mixed null d,q',d,q,'res',np.linalg.norm(M@q),'cross',d@Lcrit[:3,3:]@q,'quartic',np.linalg.norm(np.einsum('aij,i,j->a',T[:,3:,3:],q,q))**2)
for d in [np.array([1.,1j,1]),np.array([1.,2j,3]),np.array([1.,1j,0]),np.array([1.,1+1j,2j])]:
 d=d/np.linalg.norm(d); M=np.einsum('aij,i->aj',T[:,:3,3:],d); _,sv,vt=np.linalg.svd(M); q=vt[-1].conj(); print('complex boundary d,q',d,q,'res',np.linalg.norm(M@q),'cross',d.conj()@Lcrit[:3,3:]@q,'quartic',np.linalg.norm(np.einsum('aij,i,j->a',T[:,3:,3:],q,q))**2)
