import numpy as np
from itertools import product
phi=(1+np.sqrt(5))/2
v=np.array(list(product([-1,1],repeat=3))+[(0,a/phi,b*phi) for a,b in product([-1,1],repeat=2)]+[(b*phi,0,a/phi) for a,b in product([-1,1],repeat=2)]+[(a/phi,b*phi,0) for a,b in product([-1,1],repeat=2)])
v/=np.sqrt(3); A=(np.isclose(v@v.T,np.sqrt(5)/3)).astype(float); L=3*np.eye(20)-A
l,U=np.linalg.eigh(L); P=[U[:,np.isclose(l,k)]@U[:,np.isclose(l,k)].T for k in (3,5)]; assert all(np.isclose(np.trace(p),4) for p in P)
S=np.exp(1j*v@v.T); lam=[2j*(np.sin(1)-3*np.sin(1/3)),2*(np.cos(1)+np.cos(1/3)-2*np.cos(np.sqrt(5)/3))]
assert max(np.linalg.norm(S@p-a*p) for p,a in zip(P,lam))<1e-13
rng=np.random.default_rng(20261212)
N=40000; R=100.; gain=10000.; theta=np.arange(4)*np.pi/2
for i,p in enumerate(P):
 d=p[:,0]/np.linalg.norm(p[:,0]); other=P[1-i][:,0]/np.linalg.norm(P[1-i][:,0])
 b=(rng.random(N)<2/21); amplitude=np.sqrt([.00018109194897968177,.00024068225496840018][i])
 h=b[:,None]*amplitude*d; base=.1*other
 def sample(F):
  mu=np.abs(F[:,:,None]+R*np.exp(1j*theta))**2
  C=rng.poisson(mu); f=(C[:,:,0]-C[:,:,2]+1j*(C[:,:,1]-C[:,:,3]))/(4*R); var=C.sum(axis=2)/(16*R**2)
  return f,var
 Fplus=gain*(base+h)@S.T; Fminus=gain*(base-h)@S.T
 fp,vp=sample(Fplus); fm,vm=sample(Fminus); diff=(fp-fm)/2; vhat=(vp+vm)/4
 a=(diff@p)/(gain*lam[i]); aother=(diff@P[1-i])/(gain*lam[1-i])
 correction=vhat@np.diag(p)/(gain**2*abs(lam[i])**2); correctionother=vhat@np.diag(P[1-i])/(gain**2*abs(lam[1-i])**2)
 t=(abs(a)**2).sum(1)-correction; z=(abs(aother)**2).sum(1)-correctionother
 coherent=(np.linalg.norm(a.sum(0))**2-(abs(a)**2).sum())/(N*(N-1))
 exp_total=2/21*amplitude**2; exp_coh=(2/21)**2*amplitude**2
 print('channel',i,'total',t.mean(),'SE',t.std(ddof=1)/np.sqrt(N),'target',exp_total,'coherent',coherent,'target',exp_coh,'ratio',t.mean()/coherent,'null',z.mean(),'null SE',z.std(ddof=1)/np.sqrt(N))
 assert abs(t.mean()-exp_total)<5*t.std(ddof=1)/np.sqrt(N)
 assert abs(z.mean())<5*z.std(ddof=1)/np.sqrt(N)
