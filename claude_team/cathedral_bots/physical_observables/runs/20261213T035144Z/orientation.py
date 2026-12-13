import numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
from pathlib import Path
import hashlib, sys
src=Path(sys.argv[1] if len(sys.argv)>1 else 'nov7.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd'
s='\n'.join(x for x in src.decode().split('# D6 -> H3')[0].splitlines() if not x.startswith(('Delta=','eta=','theta=')))
g={};exec(s,g)
E=g['Eglobal']; I=g['Iico']; C=g['C']; P3=g['P3']; P5=g['P5']; R=C@I
idx=np.concatenate([np.arange(v['offset'],v['offset']+v['V']) for v in g['geom'].values()]); L=(g['D']@g['D']+g['Cbridge'])[np.ix_(idx,idx)]
KA=E.T@L@E; KB=np.linalg.inv(E.T@np.linalg.pinv(L,hermitian=True)@E)
rots=[]
for k in range(3):
 for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
  Q=np.roll(np.eye(3),k,axis=0)@np.diag([a,b,a*b]); pts=g['ico']['points']; p=np.argmin(np.linalg.norm((pts@Q.T)[:,None,:]-pts[None,:,:],axis=2),axis=1); perm=np.eye(12)[p].T
  T=I.T@perm@I; assert np.linalg.norm(T.T@T-np.eye(8))<1e-12
  rots.append(T)
A=2*P3/9+7*P5/32
rng=np.random.default_rng(24013)
def unpack(x):return x[:8]+1j*x[8:]
def pack(z):return np.r_[z.real,z.imag]
def obj(x,K,r):
 z=unpack(x); u=R@z; w=u*u; v=A@w
 return float((.5*np.vdot(z,K@z)+r*r*np.vdot(w,v)).real),pack(K@z+4*r*r*R.T@(u.conj()*v))
def hess(x,K,r):
 z=unpack(x);u=R@z;v=A@(u*u); cols=[]
 for j in range(16):
  dz=unpack(np.eye(16)[j]);du=R@dz
  cols.append(pack(K@dz+4*r*r*R.T@(du.conj()*v+u.conj()*(A@(2*u*du)))))
 return np.column_stack(cols)
def evalmin(x,K,r):
 z=unpack(x); z=z/np.linalg.norm(z);x=pack(z);f,grad=obj(x,K,r);lam=x@grad; tangent=null_space(np.stack([x,pack(1j*z)])); h=tangent.T@(hess(x,K,r)-lam*np.eye(16))@tangent
 stat=np.linalg.norm(grad-lam*x); spec=np.linalg.eigvalsh(h); overlap=np.array([abs(np.vdot(z,T@z)) for T in rots]); order=sum(overlap>1-1e-7)
 return f,stat,spec[0],order,overlap,z
def optimize(K,r,x):
 x=x/np.linalg.norm(x)
 def fun(y):
  norm=np.linalg.norm(y);u=y/norm; f,d=obj(u,K,r);return f,(d-u*(u@d))/norm
 q=minimize(fun,x,jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':400})
 x=q.x/np.linalg.norm(q.x)
 for _ in range(12):
  z=unpack(x);f,d=obj(x,K,r);lam=x@d;V=null_space(np.stack([x,pack(1j*z)])); h=V.T@(hess(x,K,r)-lam*np.eye(16))@V; grad=V.T@d
  if np.linalg.norm(grad)<1e-12:break
  if np.linalg.eigvalsh(h).min()<1e-10:break
  step=V@np.linalg.solve(h,-grad); xx=x+step;xx/=np.linalg.norm(xx)
  if obj(xx,K,r)[0]>f+1e-14:break
  x=xx
 return evalmin(x,K,r)
def main():
 print('K matrices',KA,KB,sep='\n');print('A4 invariance',max(np.linalg.norm(T.T@K@T-K) for T in rots for K in (KA,KB)))
 x=rng.normal(size=16);x/=np.linalg.norm(x);d=rng.normal(size=16);eps=1e-6
 f,grad=obj(x,KA,1.);print('derivative residual',abs((obj(x+eps*d,KA,1.)[0]-obj(x-eps*d,KA,1.)[0])/(2*eps)-grad@d),np.linalg.norm((obj(x+eps*d,KA,1.)[1]-obj(x-eps*d,KA,1.)[1])/(2*eps)-hess(x,KA,1.)@d))
 records=[]
 for label,K in [('A',KA),('B',KB)]:
  ev,U=np.linalg.eigh(K);low=U[:,:3];old=[low@np.array([1,1j,0])/np.sqrt(2),low@np.array([1,np.exp(2j*np.pi/3),np.exp(4j*np.pi/3)])/np.sqrt(3)]
  for r in [.1,.5,.7,.8,.85,.9,1,1.5,2,3,5,10]:
   starts=[pack(z) for z in old]+[rng.normal(size=16) for _ in range(10)]
   cand=sorted([optimize(K,r,x) for x in starts],key=lambda c:c[0]); good=[c for c in cand if c[1]<1e-5 and c[2]>-1e-6];best=good[0] if good else cand[0]; f,stat,h,order,overlap,z=best
   clusters=[]
   for c in good:
    if not any(abs(c[0]-q[0])<1e-8 for q in clusters):clusters.append(c)
   old=[c[-1] for c in clusters[:6]]; records.append((label,r,z));print(label,r,'best',f,'stat',stat,'hmin',h,'stabilizer',order,'converged',len(good),'clusters',[(round(c[0],12),c[3]) for c in clusters[:6]],flush=True)
 np.savez('orientations.npz',label=np.array([x[0] for x in records]),rho=np.array([x[1] for x in records]),z=np.stack([x[2] for x in records]))
if __name__=='__main__':main()
