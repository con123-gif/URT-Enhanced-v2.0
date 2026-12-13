import numpy as np, hashlib
from pathlib import Path
from scipy.linalg import eigh
from scipy.stats import chi2
from math import log,sqrt
raw=Path('native.py').read_bytes();assert hashlib.sha256(raw).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
ns={};exec(raw.decode().split('# All 4096 codewords')[0],ns)
R=ns['r']**2;K=ns['D']@ns['D']+ns['Cbridge'];P=np.zeros((20,190))
for name in ns['names']:
 g=ns['geom'][name];o=g['offset'];v=g['V'];n=g['E'];i=g['v_offset'];K[o+v:o+v+n,o+v:o+v+n]-=g['b1'].T@g['b1'];P[:,o:o+v]=ns['C']@ns['Plinear'][:,i:i+v]
k,V=eigh(K);active=[];B=[];spec=[];bands=[];ranks=[]
for val in np.unique(np.round(k,9)):
 ids=np.where(abs(k-val)<1e-8)[0];b=k[ids].mean();U,s,W=np.linalg.svd(P@V[:,ids],full_matrices=True);n=sum(s>1e-9)
 if b<1e-9:assert n==0 and len(ids)==47;continue
 if n:active.extend([b]*n);B.append(U[:,:n]*s[:n]);bands.append(b);ranks.append(n)
 spec.extend([b]*(len(ids)-n))
k=np.array(active);B=np.concatenate(B,axis=1);spec=np.array(spec);assert len(k)==28 and len(spec)==115
P3,P5=ns['P3'],ns['P5'];E=np.array([18.,16.]);a=lambda x:np.arccosh(1+x/(2*R));t=np.exp(-a(k));g_even=min(2*min(a(k)),min(a(E-2)))-4*np.sum(a(E)-a(E-2));print('even norm gap',g_even)
# Fixed rounded variational test, equal gain beta=1, no entropy rail.
F=ns['C']@ns['Iico'];D=F[:,:3];Q=F[:,3:];Pd=D@np.linalg.inv(D.T@D)@D.T;Pq=Q@np.linalg.inv(Q.T@Q)@Q.T
Kp=np.diag(np.repeat([1.9996,2.4168,3.9999,6.0001,6.3021,7.4078,8.4373,8.9999],ranks))+.193*B.T@Pd@B+.5554*B.T@Pq@B
kp,O=eigh(Kp);C=2/np.sqrt(kp*(kp+4*R));T=np.exp(-a(kp));d=2/np.sqrt(E*(E+4*R));u=np.exp(-a(E));F=B@O;M=np.einsum('ib,jb->bij',F,F);W=np.einsum('sij,bij,cij->sbc',np.array([P3,P5]),M,M,optimize=True);x=u[:,None,None]*T[None,:,None]*T[None,None,:]
Q=2*np.einsum('sbc,b,c->s',W,C,C);X=2*np.einsum('sbc,b,c->s',W*(1+x)/(1-x),C,C);L=a(kp).sum()-a(k).sum()-.5*np.dot(np.diag(O.T@(Kp-np.diag(k))@O),C)+Q.sum()/4-np.dot(d,X)/4
print('infinite cyclic Jensen loss',L,'even margin',g_even-L)
# Odd compression on 16 source Gaussian coordinates, bounded sampling + explicit tail.
c=2/np.sqrt(k*(k+4*R));S=B*np.sqrt(c/2);U,s,Vh=np.linalg.svd(S,full_matrices=True);V=Vh[:8].T;S8=S@V;assert np.linalg.norm(S-S8@V.T)<1e-10
rng=np.random.default_rng(12130036);n=2**21;cutoff=90.;fail=1e-9;A=np.zeros((16,16));mean=0.
for j in range(0,n,8192):
 X=rng.normal(size=(8192,16));keep=np.sum(X*X,axis=1)<=cutoff;F=((X[:,:8]+1j*X[:,8:])@S8.T)**2;U0=sum((.25-.5/e)*np.sum(abs(F@Pj)**2,axis=1) for e,Pj in zip(E,[P3,P5]));w=np.exp(-U0)*keep;A+=X.T@(w[:,None]*X);mean+=w.sum()
A/=n;mean/=n;L0=log(16/fail);p=(2/3)*(cutoff+1)*L0/n;eps=(p+sqrt(p*p+8*18*L0/n))/2;wup=mean+sqrt(log(1/fail)/(2*n))+chi2.sf(cutoff,16)
Vr=np.zeros((56,16));Vr[:28,:8]=V;Vr[28:,8:]=V;Aup=Vr@(A+(eps+chi2.sf(cutoff,18))*np.eye(16))@Vr.T+wup*(np.eye(56)-Vr@Vr.T);tt=np.tile(np.sqrt(t),2);a1=np.linalg.eigvalsh(tt[:,None]*Aup*tt[None,:])[-1];g_odd=-log(a1+max(t)**3)
print('odd gap conditional',g_odd,'odd margin',g_odd-L,'mean',mean,'eps',eps);assert min(g_even,g_odd)>L
# Exact two-resolution Gaussian Schur matching, every positive mode.
for k0 in np.unique(np.round(np.r_[k,spec,E,10.],9)):
 R2=R*R/(k0+2*R);k2=k0*(k0+4*R)/(k0+2*R);assert abs(a(k0)*2-np.arccosh(1+k2/(2*R2)))<1e-12
 print('decimation',k0,R2,k2)
# Full interacting midpoint contraction, equal-gain control, exact Gaussian elimination.
rng=np.random.default_rng(12130038);n=2**20;c=2/(k+2*R);U,s,Vh=np.linalg.svd(B*np.sqrt(c/2),full_matrices=False);S8=U[:,:8]*s[:8];den=0.;num=np.zeros(2)
for j in range(0,n,8192):
 X=rng.normal(size=(8192,8));Y=rng.normal(size=(8192,8));F=((X+1j*Y)@S8.T)**2;Q=np.array([np.sum(abs(F@Pj)**2,axis=1) for Pj in [P3,P5]]);w=np.exp(-(.25-.5/(E+2*R))@Q);den+=w.sum();num+=(Q*w).sum(axis=1)
print('midpoint partition',den/n,'Q',num/den,'mixed cubic contraction',-R**3/4*np.sum(num/den/(E+2*R)))
