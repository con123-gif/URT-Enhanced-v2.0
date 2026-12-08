'''Independent neutral contact replay and sequential two-sign shell Hamiltonian.
OPENBLAS_NUM_THREADS=1 python certificate.py /path/to/nov7.py
Requires numpy scipy git; no target values or measured inputs.
'''
import sys, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad_vec
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator,eigsh
p=Path(sys.argv[1]); assert subprocess.check_output(['git','hash-object',str(p)],text=True).strip()=='7f21bb5e0dc44ab0ba6a7b84106e344f8c092348'
d={};exec('\n'.join(l for l in p.read_text().split('# For any 50-component')[0].splitlines() if not l.startswith(('Delta=','eta='))),d)
idx=[i for g in d['geom'].values() for i in range(g['offset'],g['offset']+g['V'])]
K=(d['D']@d['D']+d['Cbridge'])[np.ix_(idx,idx)];R=d['C']@d['Plinear'];w,U=eigh(K);X=R@U
keep=np.linalg.norm(X,axis=0)>1e-10;w=w[keep];X=X[:,keep]
# Rebuild each quartet from original history eigenspaces, not face projector eigenvectors.
Q=[]
for E,P in [(18,d['P3']),(16,d['P5'])]:
    z,v=eigh(d['Hbits']);Y=P@d['Uh'].T@v[:,abs(z-E)<1e-8];u,s,_=np.linalg.svd(Y,full_matrices=False);u=u[:,:4];assert np.linalg.norm(u@u.T-P)<1e-10;Q.append(u)
Q=np.column_stack(Q);T=np.einsum('fa,fi,fj->aij',Q,X,X);N,r,theta=d['N'],d['r'],d['theta'];ks=np.arange(N);c=lambda q,k:abs(r*(1-np.exp(1j*(q*theta-2*np.pi*k/N))))**2
from scipy.sparse.linalg import expm_multiply
# Independently compress unordered spatial pairs by SVD, then clock exchange orbits.
i,j=np.triu_indices(len(w));a=w[i]+w[j];A=T[:,i,j]*np.sqrt(np.where(i==j,2.,4.));M=A@A.T;geom=[]
for x in np.unique(np.round(a,9)):
 mask=np.round(a,9)==x;b=A[:,mask];v,z,_=np.linalg.svd(b,full_matrices=False);keep=z>1e-9
 if keep.any():geom.append((a[mask].mean(),v[:,keep]*z[keep]))
assert np.linalg.norm(sum(b@b.T for _,b in geom)-M)<1e-10
print('spatial shells, rank sum, Gram',len(geom),sum(b.shape[1] for _,b in geom),np.linalg.eigvalsh(M),flush=True)
def model(m,th,c):
 k=2*np.pi*m/N;d=[];bs=[];js=[];used=set()
 for l in range(N):
  q=(m-l)%N
  if l in used:continue
  used.update((l,q));v=2*np.pi*np.array([l,q])/N-th
  shift=2*r*r*np.sum(1-np.cos(v));slope=-2*r*r*np.sin(v).sum()/N
  for E,b in geom:
   z=b.shape[1];bs.append(b*np.sqrt((1 if l==q else 2)/N));d.extend([E+shift]*z);js.extend([slope]*z)
 B=np.concatenate(bs,axis=1);d=np.array(d);h=np.repeat([18.,16.],4)+2*r*r*(1-np.cos(k-2*th))
 assert np.linalg.norm(B@B.T-M)<1e-10
 J=np.r_[np.repeat(-4*r*r*np.sin(k-2*th)/N,8),js]
 def mm(y):
  u=y[:8];v=y[8:];b=B@v
  return np.vstack((h[:,None]*u-b,d[:,None]*v+B.T@(-u+c*b)))
 H=LinearOperator((len(d)+8,)*2,matvec=lambda x:mm(x[:,None]).ravel(),rmatvec=lambda x:mm(x[:,None]).ravel(),matmat=mm,rmatmat=mm,dtype=float)
 return H,B,J,h.sum()+d.sum()+c*np.trace(M)
lam,V=eigh(M);assert lam.min()>0
W=(V*lam**(-.25))@V.T;n1=np.trace(M);n2=np.trace(M@M)
def obs(Y,J):
 G=Y.conj().T@Y;D=Y.conj().T@(J[:,None]*Y);D2=Y.conj().T@((J*J)[:,None]*Y)
 tr=lambda A,B:float(np.trace(A@B.T).real)
 n=tr(G,G);mean=tr(D,G);second=tr(D2,G);cross=tr(D,D)
 P=[];Pb=[]
 for sl in [slice(0,4),slice(4,8)]:
  A=Y[sl].conj().T@Y[sl];P.append(tr(A,G));Pb.append(tr(A,A))
 v=2*(second-cross);assert abs(n-1)<1e-9 and v>-1e-10
 return np.array([mean,2*(second-mean*mean),v,*P,*Pb])
rng=np.random.default_rng(71);Y=rng.normal(size=(10,3))+1j*rng.normal(size=(10,3));Y/=np.sqrt(np.linalg.norm(Y@Y.T));J=rng.normal(size=10);C=abs(Y@Y.T)**2
assert abs(obs(Y,J)[2]-np.sum(C*(J[:,None]-J[None,:])**2))<1e-12
for m,th,c0 in ([] if "--zero" in sys.argv else [(18,theta,.5),(18,theta,0.),(0,0.,.5),(6,theta,.5)]):
 H,B,J,tr=model(m,th,c0);F=np.vstack((np.zeros((8,8)),B.T));I=np.vstack((np.eye(8),np.zeros_like(B.T)))
 Z=expm_multiply(-1j*H,np.column_stack((I,F)),start=0,stop=12,num=49,traceA=-1j*tr)
 err=max(np.linalg.norm(z.conj().T@z-Z[0].conj().T@Z[0]) for z in Z);assert err<1e-7
 u=np.array([[np.linalg.norm(z[8:,:4])**2,np.linalg.norm(z[8:,4:8])**2] for z in Z]);l=np.array([[np.linalg.norm(z[:4,8:])**2,np.linalg.norm(z[4:8,8:])**2] for z in Z]);assert max(abs(l[-1]-[np.linalg.norm(B@Z[-1,8:,:4])**2,np.linalg.norm(B@Z[-1,8:,4:8])**2]))<1e-8
 o=np.array([obs(z[:,8:]@W/n1**.25,J) for z in Z]);rho=np.sum(abs(Z[:,:,8:])**2,axis=2)/n1;pv=2*(rho@(J*J)-(rho@J)**2);assert max(abs(pv-o[:,1]))<1e-9
 print('replay',m,c0,'uniform5',u[24:,1].sum()/u[24:].sum(),'local5',l[24:,1].sum()/l[24:].sum(),'product/purified Jvar',pv[24:].mean(),o[24:,2].mean(),'error',err,flush=True)
for th in ([0.] if "--zero" in sys.argv else [theta]):
 data=[];maxerr=0
 for m in range(N):
  H,B,J,tr=model(m,th,.5);F=np.vstack((np.zeros((8,8)),B.T))/n2**.25
  Z=expm_multiply(-1j*H,F,start=0,stop=12,num=13,traceA=-1j*tr)
  G=F.conj().T@F;energy=F.conj().T@(H@F)
  err=max(max(np.linalg.norm(z.conj().T@z-G),np.linalg.norm(z.conj().T@(H@z)-energy)) for z in Z);maxerr=max(maxerr,err);assert err<1e-7
  data.append([obs(z,J) for z in Z])
 avg=np.array(data).mean(0)
 print('local neutral phase',th,'all winding norm/energy error',maxerr,flush=True)
 for t in [0,1,6,12]:print('t',t,'mean+',avg[t,0],'block-product/coherent var',avg[t,1:3],'P3 P5',avg[t,3:5],'both3 both5',avg[t,5:7],flush=True)
 print('tail P5 among hidden',avg[6:,4].sum()/avg[6:,3:5].sum(),'tail var ratio',avg[6:,2].sum()/avg[6:,1].sum(),flush=True)
print('PASS conditional full-winding contact; no autonomous preparation or local Gauss dynamics')
