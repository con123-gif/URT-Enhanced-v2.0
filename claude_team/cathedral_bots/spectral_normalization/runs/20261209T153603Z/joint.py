import numpy as np
from scipy.special import roots_hermitenorm,logsumexp
from itertools import product
from probe import Model,D,F,B,g5,r,M,pairs
# Independent full position-space operator, AP time boundary.
def direct(L,q,a,b,base):
 sites=list(product(range(L),repeat=4)); ind={s:j for j,s in enumerate(sites)}; H=(3*r+1-M)*np.eye(4*len(sites),dtype=complex)
 for i,s in enumerate(sites):
  s=np.array(s); sg=(-1)**s[1]
  for j,d in enumerate(D):
   t=s+d; k=ind[tuple(t%L)]; ap=(-1.)**(t[0]//L); v=a if j in (3,4) else b if j in (5,6) else 0
   u=ap*np.exp(1j*q*(base[j]+sg*v)); H[4*i:4*i+4,4*k:4*k+4]+=u*F[j];H[4*k:4*k+4,4*i:4*i+4]+=u.conjugate()*B[j]
 H=np.kron(np.eye(len(sites)),g5)@H;assert np.max(abs(H-H.conj().T))<1e-12
 return np.sort(np.linalg.eigvalsh(H)**2)
mod=Model(2);rng=np.random.default_rng(20261209);err=0
for a,b in rng.uniform(-np.pi,np.pi,(4,2)):
 for q,_ in pairs:
  f=np.sort(mod.eigs(q,a,b).ravel());d=direct(2,q,a,b,mod.base);err=max(err,np.max(abs(f-d)))
assert err<1e-11;print('folded vs real-space, 12 cases max absolute eigenvalue squared error',err,flush=True)
for L in (4,6):
 model=Model(L);h=1e-4;s=model.action;aa=(s(h,0)+s(-h,0))/h**2;bb=(s(0,h)+s(0,-h))/h**2;ab=(s(h,h)+s(-h,-h)-s(h,-h)-s(-h,h))/(4*h*h);H=np.array([[aa,ab],[ab,bb]]);C=np.linalg.inv(H);chol=np.linalg.cholesky(C);wvec=np.array([1,-1]);gv=wvec@C@wvec
 print('L',L,'H eigenvalues',np.linalg.eigvalsh(H),'Gaussian var triangle angle',gv,flush=True)
 for n in (12,20):
  nodes,ws=roots_hermitenorm(n);t=np.array(list(product(nodes,repeat=2)));a=t@chol.T
  lws=np.log(np.outer(ws,ws).ravel());act=np.array([s(x,y) for x,y in a]);logw=lws-act+np.sum(t*t,axis=1)/2;logw-=logsumexp(logw);p=np.exp(logw);phase=a@wvec
  W=p@np.exp(1j*phase);odd=np.sin(phase);chi=p@(odd-p@odd)**2
  source=0.1;fd=(logsumexp(logw+source*odd)+logsumexp(logw-source*odd))/source**2
  print(dict(L=L,n=n,points=len(t),Wreal=W.real,Wimag=W.imag,connected_odd_W=chi,source_fd=fd,volume_times_chi=L**4*chi,Gaussian_relative_difference=chi/gv-1),flush=True)
  assert abs(chi-fd)<1e-10 and abs(W.imag)<1e-9
