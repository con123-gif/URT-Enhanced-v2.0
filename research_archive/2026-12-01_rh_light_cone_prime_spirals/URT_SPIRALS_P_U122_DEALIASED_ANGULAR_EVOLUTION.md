# P-U122 — rotation-conserving nonlinear breakup
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite Galerkin invariants and completed simulations; P1/G1 open. Manager handoff. Prior U121 commit 0e8c63c64bbd2884b4dde5d029eb14bb8aca650d, live blob 7dfcdcf7; U121 found loss of angular momentum in collocation and resolved early breakup, not long-time saturation. Preflight AGENTS a45bff80, research state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 93da496a (head read), CI dd346634 PASS for unrelated 3428805 at 10:09 UTC. Historical retrieval incomplete. Dedicated independent wave lane, not native Cathedral; no gates or protected files edited.

Hypothesis: late apparent angular-momentum loss in vortex breakup is numerical aliasing, not physical escape; removing aliasing may permit genuine outgoing radial redistribution and reveal or reject a persistent discrete radial hierarchy. Same independently solved m=1 two-component screened vortex as U121, i d_t psi_j = [c_j(-Delta/2)-K rho] psi_j, K=(1-Delta)^(-1), c=(1.01,.99), component norm 24, dimensionless units m0 L0^2/hbar. These are chosen model inputs. No primes, zeta, or RH in dynamics. Golden, generic power-law and random radial phase preparations are controls, not autonomous spirals.

Exact discretization fact: retain angular modes -K..K (here K denotes cutoff in the code, not screening operator). Density support is -2K..2K, cubic force support -3K..3K. Sampling on 4K+1 points represents density exactly and any wrap of the cubic product lands outside retained modes. The projected Hamiltonian has continuous angular rotation symmetry. Therefore Re <b, -i grad H>=0 and Re <m b,-i grad H>=0 (component norm and total angular momentum). Implicit midpoint preserves quadratic invariants because Q(y)-Q(a)=2 Re <(y+a)/2, A(y-a)>, with A=I or diag(m). Exact kinetic half-step commutes with m. This proves finite-dimensional invariance in exact arithmetic with converged midpoint, not continuum confinement. Aliased control uses 2K+1 points and only discrete rotations. Energy not exactly conserved by midpoint/Strang; monitor separately.

Executed in local container with OPENBLAS_NUM_THREADS=1. Commands python u122.py 0 1 2 7; python u122.py 3 4 5 6 8. Second command timed out after case 5 completed; no results claimed for cases 6 or 8. Seven completed/guard-terminated records. Each record samples every .5 time unit, explicit guard on component norm >1e-7, J error >1e-6 or high angular kinetic share >.02. Max midpoint iteration difference <2e-12 (asserted). No energy fail guard, so large energy errors are limitations, not accepted high-precision certificates.

Case | t_end | status | final outside m=1 | max absolute J error | max abs energy error | max tail kinetic share | mass fraction r>8 | late log-r peak radius
---|---:|---|---:|---:|---:|---:|---:|---:
0 K16 N48 dt.05 random |21|tail stop|.865190|1.0364e-10|.06863452|.0212468|.0200137|4.13197
1 same aliased |14|J stop|.665438|1.9356e-6|.06863461|3.7931e-6|.000154831|2.36281
2 K24 N48 dt.05 random |24|completed|.816736|1.0374e-10|.06863459|.00193160|.0807923|5.58287
7 K16 N48 dt.05 zero |24|completed|0|2.1991e-10|.00116890|3.1645e-30|2.4591e-7|2.41415
3 K24 N64 dt.025 random |24|completed|.803909|6.1220e-11|.01645450|.00193396|.0820169|5.55909
4 K24 N48 dt.05 golden |24|completed|.877795|1.0989e-10|.07706787|.00187661|.0323658|4.90731
5 K24 N48 dt.05 power |24|completed|.859460|1.2056e-10|.15595899|.000563617|.0394682|4.31349

All runs R=16, seed17. Max component norm error 1.1455e-10; max equilibrium residual 1.03e-14. Refined random run initial E=-7.59358836, initial J=48; baseline E=-7.69849666. Combined temporal/radial refinement reduced energy error factor 4.17, side population changed 1.28 percentage points and outer mass 0.122 percentage points; averaged peak radii differ .43%. This supports radial outward redistribution through t=24 while J is conserved, not proven radiation to infinity. Exactly one detected late peak in every record; no adjacent log ratio. Guard-stopped cases are diagnostic only. Golden and power controls have unequal modal overlaps and kinetic distributions; one seed, power energy error ~2% of |E|, no control refinement. No independent domain expansion, Cartesian solver, CI or laboratory validation. Discrete angular tail small does not prove continuum convergence. Peak diagnostic uses selected smoothing, prominence and finite radial window. No autonomous arithmetic spectrum, critical-line behavior or universal threshold; no substantial discovery warrants notification. Conventional nonlinear wave physics only.

## Reproducible script (u122.py)
~~~python
import numpy as np,json,sys
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import root
from scipy.fft import fft,ifft
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d

def run(K=16,N=48,R=16,dt=.05,end=24,kind='random',seed=17,alias=False):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h);c=np.array([1.01,.99]);P=24.;d=np.full(N,2/h**2);d[-1]+=R/(r[-1]*h*h);e=-np.arange(1,N)/(h*np.sqrt(r[:-1]*r[1:]));m=np.arange(-K,K+1);L=2*K+1 if alias else 4*K+1;dm=np.rint(np.fft.fftfreq(L)*L).astype(int);ix=m%L
 def eig(k):return eigh_tridiagonal(d+k*k/r**2,e)
 def screen(k):s,U=eig(k);return (U/(1+s))@U.T
 K0=screen(0);T=(np.diag(d+1/r**2)+np.diag(e,1)+np.diag(e,-1))/2
 x=np.tile(w*r*np.exp(-r*r/8),(2,1));x*=np.sqrt(P)/np.linalg.norm(x,axis=1)[:,None]
 def V(x):return -(K0@(np.sum(x*x,axis=0)/w))/w
 for _ in range(350):
  z=np.array([eigh_tridiagonal(c[j]*(d+1/r**2)/2+V(x),c[j]*e/2,select='i',select_range=(0,0))[1][:,0] for j in range(2)])*np.sqrt(P);z*=np.sign(np.sum(z*x,axis=1))[:,None];x=.6*x+.4*z
 mu=np.array([x[j]@(c[j]*T@x[j]+V(x)*x[j])/P for j in range(2)])
 def fun(a):
  z=a[:-2].reshape(2,N);u=a[-2:];return np.r_[np.concatenate([c[j]*T@z[j]+V(z)*z[j]-u[j]*z[j] for j in range(2)]),(np.sum(z*z,axis=1)-P)/np.sqrt(P)]
 sol=root(fun,np.r_[x.ravel(),mu],tol=1e-10);res=np.linalg.norm(fun(sol.x));assert res<1e-7;x=sol.x[:-2].reshape(2,N);mu=sol.x[-2:];assert np.all(mu<0)
 rng=np.random.default_rng(seed);q=np.log(np.sqrt(r*r+.25));ph=rng.uniform(-np.pi,np.pi,6)
 radial={'random':lambda:sum(np.sin(j*q+b) for j,b in enumerate(rng.uniform(-np.pi,np.pi,4),1)),'gold':lambda:np.pi*q/(2*np.log((1+np.sqrt(5))/2)),'power':lambda:r**1.5,'zero':lambda:np.zeros(N)}[kind]()
 b=np.zeros((2,len(m),N),complex);b[:,K+1]=x;p=np.zeros_like(b)
 for l in range(1,7):
  a=x*r/(1+r)*np.exp(1j*(ph[l-1]-l*radial/2))/(2*l);p[:,K+1+l]=a;p[:,K+1-l]=a.conj()
 p*=np.sqrt(2*P)/np.linalg.norm(p);b+=(0 if kind=='zero' else .003)*p;b*=np.sqrt(P/np.sum(abs(b)**2,axis=(1,2)))[:,None,None]
 ks=np.array([screen(k) for k in dm],complex);prop=np.empty((2,len(m),N,N),complex)
 for i,k in enumerate(m):
  s,U=eig(k)
  for j in range(2):prop[j,i]=(U*np.exp(-.5j*dt*(c[j]*s/2-mu[j])))@U.T
 def grid(b):
  a=np.zeros((2,L,N),complex);a[:,ix]=b;return ifft(a,axis=1)*L
 def pot(g):
  rho=np.sum(abs(g)**2,axis=0);coef=fft(rho/w,axis=0)/L;return -ifft(np.matmul(ks,coef[...,None])[...,0],axis=0).real*L/w
 def rhs(b):
  g=grid(b);return -1j*(fft(g*pot(g)[None],axis=1)/L)[:,ix]
 def kin(b):return np.matmul(prop,b[...,None])[...,0]
 def obs(b):
  pop=abs(b)**2;f=b/w;ang=c[:,None,None]*pop*m[None,:,None]**2/(2*r**2);edge=c[:,None,None]*np.pi*np.arange(1,N)*abs(np.diff(f,axis=2))**2;outer=c[:,None]*2*np.pi*R/h*abs(f[:,:,-1])**2
  sh=ang.sum((0,1));sh[:-1]+=.5*edge.sum((0,1));sh[1:]+=.5*edge.sum((0,1));sh[-1]+=outer.sum();ek=sh.sum();km=ang.sum((0,2))+edge.sum((0,2))+outer.sum(0);g=grid(b);pe=.5*np.mean(np.sum(np.sum(abs(g)**2,axis=0)*pot(g),axis=1));norm=pop.sum((1,2));J=(pop*m[None,:,None]).sum();return ek+pe,norm,J,1-pop[:,K+1].sum()/norm.sum(),km[abs(m)>=.8*K].sum()/ek,sh,pop[:,:,r>8].sum()/norm.sum()
 E,n,J,*_=obs(b);records=[];shells=[];maxres=0.;status='completed';de=dn=dj=tail=0.
 for i in range(round(end/dt)+1):
  if i%round(.5/dt)==0 or i==round(end/dt):
   en,no,j,side,hi,sh,outer=obs(b);de=max(de,abs(en-E));dn=max(dn,max(abs(no-n)));dj=max(dj,abs(j-J));tail=max(tail,hi);records.append([i*dt,side,en,j,hi,outer]);shells.append(sh.tolist())
   if dn>1e-7 or dj>1e-6 or hi>.02:status='guard_stop';break
  if i==round(end/dt):break
  a=kin(b);y=a.copy()
  for k in range(30):
   z=a+dt*rhs((a+y)/2);err=np.linalg.norm(z-y);y=z
   if err<2e-12:break
  maxres=max(maxres,err);assert err<2e-12;b=kin(y)
 a=np.array(records);s=np.mean(np.array(shells)[a[:,0]>=a[-1,0]*2/3],axis=0);lr=np.linspace(np.log(max(3*h,.35)),np.log(R-2*h),128);dens=gaussian_filter1d(np.interp(np.exp(lr),r,s/h)*np.exp(lr),2);pk,_=find_peaks(dens,prominence=.12*dens.max())
 out=dict(K=K,N=N,R=R,dt=dt,end=end,kind=kind,seed=seed,alias=alias,status=status,res=res,mu=mu.tolist(),E=E,J=J,max_E_error=de,max_N_error=dn,max_J_error=dj,max_tail=tail,max_iteration_error=maxres,final=a[-1].tolist(),peaks=np.exp(lr[pk]).tolist(),records=records);print(json.dumps(out),flush=True);return out
if __name__=='__main__':
 cases=[dict(K=16),dict(K=16,alias=True),dict(K=24),dict(K=24,dt=.025,N=64),dict(K=24,kind='gold'),dict(K=24,kind='power'),dict(K=24,seed=18),dict(K=16,kind='zero'),dict(K=24,R=20,N=60)]
 for i in map(int,sys.argv[1:]):run(**cases[i])
~~~

Manager handoff / RESUME HERE: run case 8 independently and verify outward radial flux with domain/time refinement, explicit energy guard and angular cutoff enlargement. Consider switching to causal dynamical mediator (wave equation with finite signal speed) rather than further pitch tests; instantaneous screening is not a causal propagation model. This was numerical-method repair with a reproducible finite physical observation, not a novel law; preserve earlier U121 rejected cases. No schedule changes or gate promotion.