import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import roots_legendre, logsumexp
from itertools import product
from time import perf_counter
z=np.load('native.npz'); D,F,B,g5=(z[k] for k in ('D','F','B','g5')); r,M=(float(z[k]) for k in ('r','M'))
# Diagnostic regulator inherited from C1, not original physical selection.
kappa=1/256
m2=(kappa*np.r_[z['er'],z['el']])**2
_,idx=np.unique(np.round(m2,13),return_inverse=True); mult=np.bincount(idx); m=np.bincount(idx,weights=m2)/mult
assert len(m2)==888 and np.max(abs(m2-m[idx]))<6e-14
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); G=np.kron(I,g5); diag=(3*r+1-M)*np.eye(8)
P=6*np.pi; pairs=[(1.,6),(2/3,18),(1/3,18)]
class Model:
 def __init__(self,L):
  self.L=L; self.theta=np.pi*np.array([0 if L==4 else 3,1.5,1.5,1.5]); self.base=D@self.theta/L
  p=np.array([(np.pi*(2*t+1)/L,2*np.pi*x/L,2*np.pi*y/L,2*np.pi*z/L) for t,x,y,z in product(range(L),range(L//2),range(L),range(L))]); pp=p.copy();pp[:,1]+=np.pi
  self.ph=np.exp(1j*np.stack([p@D.T,pp@D.T],axis=-1)); self.n=len(p); self.ref=[self.eigs(q,0,0) for q,c in pairs]
 def eigs(self,q,a,b):
  H=np.broadcast_to(diag,(self.n,8,8)).astype(complex).copy()
  for j in range(11):
   v=a if j in (3,4) else b if j in (5,6) else 0
   E=np.exp(1j*q*self.base[j])*(np.cos(q*v)*I+1j*np.sin(q*v)*X)
   U=E[None,:,:]*self.ph[:,j,None,:]
   H+=np.einsum('pij,kl->pikjl',U,F[j]).reshape(-1,8,8)+np.einsum('pij,kl->pikjl',U.conj().transpose(0,2,1),B[j]).reshape(-1,8,8)
  H=G@H
  assert np.max(abs(H-H.conj().transpose(0,2,1)))<1e-12
  return np.linalg.eigvalsh(H)**2
 def action(self,a,b):
  ans=0.
  for (q,c),ref in zip(pairs,self.ref):
   eig=self.eigs(q,a,b)
   eig=np.sort(eig,axis=1); rr=np.sort(ref,axis=1)
   ans-=.5*c*np.sum(np.log1p((eig-rr)[:,:,None]/(rr[:,:,None]+m))*mult)
  return float(ans)
 def scan(self):
  b=np.linspace(-P/2,P/2,97,endpoint=False); s=np.array([self.action(0,x) for x in b])
  roots=[]; step=P/len(b)
  for i,x in enumerate(b):
   if s[i]<=min(s[i-1],s[(i+1)%len(b)]):
    o=minimize_scalar(lambda v:self.action(0,v),bounds=(x-step,x+step),method='bounded',options={'xatol':1e-10}); roots.append((o.fun,(o.x+P/2)%P-P/2))
  roots.sort(); print('L',self.L,'grid minimum',s.min(),'minima',roots,flush=True)
  return roots
 def integ(self,roots,n,h):
  # finite windows +-12 Gaussian widths; omitted mass not certified.
  x,w=roots_legendre(n); points=[]; logs=[]; base=roots[0][0]
  for s,b in roots:
   if s-base>60:continue
   dd=1e-4; K=(self.action(0,b+dd)+self.action(0,b-dd)-2*s)/dd**2
   width=min(12/np.sqrt(K),P/len(roots)/4); print('patch',self.L,b,K,width,flush=True)
   points.extend(b+width*x);logs.extend(np.log(w*width/P))
  points=np.array(points);logs=np.array(logs)
  s0=np.array([self.action(0,b) for b in points]); sp=np.array([self.action(h,b) for b in points]); sm=np.array([self.action(-h,b) for b in points])
  Z=logsumexp(logs-s0); prob=np.exp(logs-s0-Z); J=(sp-sm)/(2*h); K=(sp+sm-2*s0)/h**2
  mean=prob@J; var=prob@(J-mean)**2; dia=prob@K; eff=dia-var
  fd=-(logsumexp(logs-sp)+logsumexp(logs-sm)-2*Z)/h**2
  W=prob@np.exp(-1j*points); result=dict(L=self.L,n=n,h=h,points=len(points),mean=mean,diamagnetic=dia,covariance=var,effective=eff,free_energy_fd=fd,relative_error=abs(fd-eff)/max(1,abs(eff)),Wreal=W.real,Wimag=W.imag,charge_one_W_var=1-abs(W)**2,logZ=Z)
  print(result,flush=True); return result
if __name__=='__main__':
 import sys
 for L in map(int,sys.argv[1:] or ['4']):
  start=perf_counter(); model=Model(L); roots=model.scan()
  h=1e-4; p0=model.action(0,0); aa=(model.action(h,0)+model.action(-h,0)-2*p0)/h**2;bb=(model.action(0,h)+model.action(0,-h)-2*p0)/h**2;ab=(model.action(h,h)+model.action(-h,-h)-model.action(h,-h)-model.action(-h,h))/(4*h*h)
  print('saddle 2x2 Hessian',aa,ab,bb,'Schur',aa-ab**2/bb,flush=True)
  for n,h in [(32,2e-5),(64,1e-5)]: model.integ(roots,n,h)
  print('seconds',perf_counter()-start,flush=True)
