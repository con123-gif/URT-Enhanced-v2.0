#!/usr/bin/env python3
"""Nonlinear spatial-slice reduction, manager review requested. 2026-12-08.
Reproduce OPENBLAS_NUM_THREADS=1 python certificate.py REPO_ROOT.
Python numpy scipy, original Q125 dependencies.
Native sources: Q125_NATIVE_WEDGE_CHARGED_COUPLING.py SHA256
3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943;
Newton_Cathedral_Full_v61.py e6bd037ffd706150dd9fe8eeeca8908a7c1a88c71a21f589b7eb05ce93128d75
(hashes from prior worker). Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py.
Previous uniform certificate blob 9f6beae824850b5b3557452b36166ce2aa3648b3.
Read AGENTS, STATE, leading RESEARCH_STATE; seven Dec8 archive report
openings, original Q125/Q161, prior gauge 162240Z, manager 162127Z and
physical_observables 165302Z. Historical reconciliation incomplete.

For A_j(x), partial Fourier in t,y,z is exact: blocks of size 4 N_x.
Forward hop gamma5 F_j exp(i p_perp d_perp + i q A_j(x)) from x to
x+d_x plus adjoint. S/V=-sum_q c_q sum_{p,a,m} log(lambda_a²+m)/(2V).
Gradient = -sum_q c_q Tr[h(h²+m)^-1 dh]/V. This is a nonlinear
compact slice solver with all 888 native masses (round to 1e-12 after
scaling). Gauge phases telescope. kappa=1/200 is an unselected numerical
control, not a derived physical scale. No bare curvature, no target
insertion or charge rescaling. Upstream source prints archived quantities
not used in this objective.

Local executed first-attempt outputs (before quadrature timeout):
mass moment 108799.20496127623
slice checks 2 gradient error 4.517341949394904e-07 uniform error 7.275957614183426e-12
opt 2 True action -100133.26551411644 grad 2.395737111805798e-12 iters 0
opt 2 True action -99818.29973385562 grad 0.00036884298980470237 iters 69
opt 2 True action -38749.05927728402 grad 2.4103140037182636e-12 iters 0
opt 2 False action -100133.26551411551 grad 0.0013811618068612181 iters 135
opt 2 False action -100133.26551408418 grad 0.002706015401135448 iters 150
best slice 2 uniform -100133.26551411644 slice -100133.26551411644 A/pi [[0.75, 0.75, 0.75, -0.25, 0.5, 0.5, 1.25, 0.5, 1.25, 1.25, 2.0], [0.75, 0.75, 0.75, -0.25, 0.5, 0.5, 1.25, 0.5, 1.25, 1.25, 2.0]]
slice Hessian 2 min 1.0311617650027305e-08 negative 0 null 1 minpositive 0.016567965412635964

Scope: exact Astar is previously known finite stable branch. New solver
checks restricted nonlinear descent, NOT global minimum or new proof of
full stability. Previous multistart found a lower NS2 branch. Adaptive
one-coordinate compact integral timed out before result; subsequent
localized Gauss attempt timed out during import. NS4 not reached.
The code below reproduces the executed solver part, retains original
arithmetic and random starts, but skips timed-out integration by default;
raw original scripts and outputs preserved in private checkpoint.
Next: cache source spectrum, use combined objective/gradient once per
optimizer call, continue at NS4 and NS6, then integrate periodic rectangle
coordinate with certified peak coverage. Unit-charge Wilson rectangle
variance is local, not a photon pole. No independent CI or manager
reproduction; no physical gate closure. No RH work.
"""
import sys, numpy as np, hashlib
from pathlib import Path
from scipy.optimize import minimize, minimize_scalar
from scipy.integrate import quad
src=next(Path(sys.argv[1]).rglob('Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py'))
raw=src.read_text().split('# Exact original Q125 chiral spectrum')[0]
raw=raw.replace('k_KMS=float(v.DELTA)/(1.0+float(v.DELTA)**2)','k_KMS=1/200')
ns={'__file__':str(src)};exec(compile(raw,str(src),'exec'),ns)
D,F,B,g5,r,M=map(ns.get,('D','F','B','g5','r','M')); mu=np.r_[ns['er'],ns['el']]**2
assert len(mu)==888 and sum(mu<1e-12)==196
assert abs(sum(mu)-4*(16896+4608*np.sqrt(5)))<1e-7
print('mass moment',sum(mu),flush=True)
pairs=[(1.,6),(2/3,18),(1/3,18)]; rng=np.random.default_rng(812)
class Slice:
 def __init__(self,n,kappa):
  self.n=n; self.V=6*n**3; self.p=2*np.pi*(np.array(list(np.ndindex(6,n,n)))+[.5,0,0])/[6,n,n]; self.z=np.exp(1j*self.p@D[:,[0,2,3]].T); self.P=g5@F; self.Q=g5@B
  self.m=mu*kappa*kappa; self.mm,self.w=np.unique(np.round(self.m,12),return_counts=True); assert max(abs(self.m-np.round(self.m,12)))<1e-12
 def blocks(self,A,q):
  n=self.n; H=np.broadcast_to(np.kron(np.eye(n),(3*r+1-M)*g5),(len(self.p),4*n,4*n)).copy().astype(complex); z=self.z[:,None,:]*np.exp(1j*q*A)[None,:,:]
  for x in range(n):
   a=slice(4*x,4*x+4)
   for j in range(11):
    y=(x+D[j,1])%n;b=slice(4*y,4*y+4); T=z[:,x,j,None,None]*self.P[j];H[:,a,b]+=T;H[:,b,a]+=T.conj().transpose(0,2,1)
  return H,z
 def obj(self,A,grad=True):
  A=A.reshape(self.n,11); S=0.; G=np.zeros_like(A)
  for q,c in pairs:
   H,z=self.blocks(A,q); assert np.max(abs(H-H.conj().transpose(0,2,1)))<1e-12
   if grad: e,U=np.linalg.eigh(H)
   else: e=np.linalg.eigvalsh(H)
   den=e[:,:,None]**2+self.mm; S-=.5*c*np.sum(np.log(den)*self.w)/self.V
   if grad:
    f=e*np.sum(self.w/den,axis=2); R=(U*f[:,None,:])@U.conj().transpose(0,2,1)
    for x in range(self.n):
     a=slice(4*x,4*x+4)
     for j in range(11):
      y=(x+D[j,1])%self.n;b=slice(4*y,4*y+4); T=1j*q*z[:,x,j,None,None]*self.P[j];G[x,j]-=2*c*np.sum((R[:,b,a]*T.transpose(0,2,1)).real)/self.V
  return (S,G.ravel()) if grad else S
 def uniform(self,A):
  f,g=self.obj(np.tile(A,(self.n,1)));return f,g.reshape(self.n,11).sum(0)
 def gauge(self,A,theta):return A+theta[:,None]-theta[(np.arange(self.n)[:,None]+D[:,1])%self.n]
 def test(self):
  A=rng.normal(size=(self.n,11));u=rng.normal(size=A.size);u/=np.linalg.norm(u);f,g=self.obj(A);e=1e-5;fd=(self.obj(A.ravel()+e*u,False)-self.obj(A.ravel()-e*u,False))/(2*e);assert abs(fd-g@u)<1e-3,(fd,g@u)
  assert abs(f-self.obj(self.gauge(A,rng.normal(size=self.n)),False))<1e-7
  assert abs(f-self.obj(A+6*np.pi*np.eye(self.n,11),False))<1e-7
  a=A[0]; p=2*np.pi*(np.array(list(np.ndindex(6,self.n,self.n,self.n)))+[.5,0,0,0])/[6,self.n,self.n,self.n]; ss=0
  for q,c in pairs:
   t=p@D.T+q*a;co=np.cos(t);si=np.sin(t);E=(3*r+1-M-r*co[:,:3].sum(1)-co[:,3:].mean(1))**2+(si[:,:3]**2).sum(1)+si[:,3:].mean(1)**2;ss-=2*c*np.sum(np.log(E[:,None]+self.mm)*self.w)/self.V
  assert abs(ss-self.uniform(a)[0])<1e-7
  print('slice checks',self.n,'gradient error',abs(fd-g@u),'uniform error',abs(ss-self.uniform(a)[0]),flush=True)
 def opt(self,a,uniform):
  fun=self.uniform if uniform else self.obj
  z=minimize(lambda x:(fun(x)[0]/1e4,fun(x)[1]/1e4),a.ravel(),jac=True,method='L-BFGS-B',options={'gtol':1e-9,'ftol':1e-14,'maxiter':150});x=z.x;f,g=fun(x);print('opt',self.n,uniform,'action',f,'grad',np.linalg.norm(g),'iters',z.nit,flush=True);return f,x
 def integrate(self,A):
  # Exploratory only, not a certified full-period quadrature.
  d=np.zeros((self.n,11));d[::2,3]=1; f0=self.obj(A,False); V=self.V
  def energy(t):return V*(self.obj(A+t*d,False)-f0)
  grid=np.linspace(-3*np.pi,3*np.pi,121); vals=np.array([energy(t) for t in grid]);mins=[]
  for i in range(1,len(grid)-1):
   if vals[i]<=min(vals[i-1],vals[i+1]):
    z=minimize_scalar(energy,bounds=(grid[i-1],grid[i+1]),method='bounded',options={'xatol':1e-10});mins.append((z.x,z.fun))
  base=min(v for t,v in mins); points=list(grid); peaks=[]
  for t,v in mins:
   eps=1e-4; h=(energy(t+eps)+energy(t-eps)-2*v)/eps**2
   if h>0 and v-base<40:
    w=h**-.5;peaks.append((t,v-base,h));points.extend([t,t-10*w,t+10*w,t-w,t+w])
  pts=sorted(set(t for t in points if -3*np.pi<=t<=3*np.pi))
  def integral(fun):
   return sum(quad(lambda t:np.exp(-max(-1e-5,energy(t)-base))*fun(t),a,b,epsabs=1e-10,epsrel=1e-7,limit=40)[0] for a,b in zip(pts[:-1],pts[1:]))
  Z=integral(lambda t:1); c=integral(np.cos)/Z;s=integral(np.sin)/Z;var=1-c*c-s*s
  print('conditional compact rectangle',self.n,'peaks',peaks,'Zshift',Z,'mean',c,s,'connected',var,'gaussian',1/peaks[0][2],flush=True)
  assert 0<=var<=1
Astar=np.pi*np.array([.75,.75,.75,-.25,.5,.5,1.25,.5,1.25,1.25,2.]);Aprev=np.pi*np.array([-2.6225068,-2.6225068,2.6224935,2.09300701,-.53141273,-1.28003309,2.09296964,-1.28003309,2.09296964,-1.16600309,-1.28008367])
for n in ((2,4) if '--extended' in sys.argv else (2,)):
 model=Slice(n,1/200);model.test();sol=[model.opt(a,True) for a in (Astar,Aprev,np.zeros(11))]; val,a=min(sol,key=lambda x:x[0]);A=np.tile(a,(n,1)); candidates=[(val,A.ravel())]
 for amp in (.2,1.):
  perturb=rng.normal(size=A.shape)*amp; candidates.append(model.opt(A+perturb,False))
 f,x=min(candidates,key=lambda x:x[0]); A=x.reshape(n,11);print('best slice',n,'uniform',val,'slice',f,'A/pi',np.round(A/np.pi,6).tolist(),flush=True)
 eps=1e-5; H=np.column_stack([(model.obj(x+eps*u)[1]-model.obj(x-eps*u)[1])/(2*eps) for u in np.eye(x.size)]);assert np.max(abs(H-H.T))<.01;ev=np.linalg.eigvalsh((H+H.T)/2);print('slice Hessian',n,'min',ev[0],'negative',sum(ev<-1e-5),'null',sum(abs(ev)<=1e-5),'minpositive',min(ev[ev>1e-5]),flush=True)
 if '--integrate' in sys.argv and n==2:model.integrate(A)
