# P-U98 — self-consistent vortex sideband stability
2026-12-06. Manager handoff / independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite numerical model only. Prior U97 commit 44d7376 verified and live file read. U97 excludes global rotating-frame energy selection but not stationary vortices. Root AGENTS, opening state/log/protocol/continuity, BOARD and URT_SPIRALS read; current unrelated Cathedral CI PASS 07:12:20Z c631d80. Historical search/board tail incomplete. Physics-first mission supersedes Cathedral queue; no gates, workflows, schedules or peer records modified.

## Hypothesis and model
Can a conserved, unconfined wave field independently support a stable rotating phase structure? Use U97 density-coupled fields in their invariant proportional-component sector: u1=u2=psi/sqrt(2), total mass M=28. i psi_t = [-Laplace/2 + V - K*|psi|²]psi; H = integral (|grad psi|²/2+V rho) - integral rho(K*rho)/2. Khat=(1+k²)^(-q), q=1,2, or exp(-k²/2). Units length=screening length, time=m_particle L²/hbar; rates in inverse natural time. V=0 or V=trap² r²/2. Rotationally symmetric continuum conserves mass, energy, angular momentum; instantaneous nonlocal response not causal. No prime, zeta, phi or RH inputs. Winding l=1 prescribed rather than selected. Find stationary psi=e^(il theta-i mu t)f(r), real positive radial envelope. Solve self-consistent lowest eigenfunction of H_l= -D_l/2+V-K0 f², at fixed mass (here D_l denotes radial Laplacian with angular barrier). In code D is its negative. Finite radial disk, zero outer boundary, cell-centered finite volume weighted by sqrt(r dr). Helmholtz K_m=(I-D_m)^(-q) in continuum; Gaussian radial angular convolution kernel exp(-(r²+s²)/2) I_m(rs) s ds. Numerical discretization not claimed exact plane solution.

Linear perturbation psi=e^(il theta-i mu t)[f+u(r)e^(im theta-i omega t)+v*(r)e^(-im theta+i omega* t)]. In weighted radial coordinates B=diag(f) K_m diag(f), A_j= -D_j/2+V-K0 f²-mu. BdG operator [[A_(l+m)-B,-B],[B,-A_(l-m)+B]]. Positive imaginary omega predicts exponential growth. Only proportional-component perturbations tested; an instability in this invariant sector suffices for instability of full model, whereas stability there does not guarantee stability elsewhere.

## Executed results
15 stationary solves, 75 full dense sideband eigensystems (m=0..4), 18 seeded random initial sideband projection evolutions. Final combined script executed in container with all assertions passing. Max normalized stationary residual 2.45e-10. q1 vortex iterations hit cap with iterate difference below 8.3e-10 but residual below 9e-11; no claim of exact convergence. Table: rates m=1,2,3 at R=24,N=180; m=2 at finer grid and wider disk; trapped m=2.
|kernel|mu|rms radius|m1|m2|m3|m2 N300|m2 R32 N240|m2 trap .3|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|q1|-.04596736|7.14239|.04279342|.07102347|.04639281|.07091944|.07074320|.19762338|
|q2|-.02421139|9.67658|.02320201|.03653151|.02203241|.03651576|.03274814|0|
|Gaussian|-.07636629|5.56431|.07130236|.11808746|.07755964|.11788560|.11807962|.19692891|

m=2 dominant among tested m in every untrapped vortex. Nonrotating l=0 nulls: mu -1.79204,-.621859,-1.80296; no growth above 3.61e-7 among m=0..4. All m=4 rates zero at printed precision. m=0 tiny rates at most 2.90e-6, treated as numerical neutral modes, not physical instability. Refining radial grid changes m2 by <0.18%; enlarging disk changes q2 by 10.36%, q1 <0.40%, Gaussian <0.01%; q2 remains unstable on tested disks but plane convergence unresolved. Trap .3 suppresses tested growth for q2 but increases m2 growth for q1/Gaussian. Physical prediction: small azimuthal density perturbation with twofold structure grows in unconfined tested vortex branches; e-fold times ~14.08,27.37,8.47. Random complex vectors projected onto left growing eigenmode at t=20 give factors 4.139063,2.076389,10.609494; trapped 52.063685,1,51.345549. This checks linear algebra and generic overlap, NOT independent nonlinear time integration. No dynamical emission demonstrated.

Limitations: imposed winding, mass and kernels, finite disk and tested sidebands only, scalar invariant sector, no full time-dependent field integration, no direct energy-conservation trajectory test, no independent arithmetic spectrum, golden geometry or critical energy threshold. Ordinary vortex splitting mechanism, no novelty claim. No substantial fundamental discovery or decisive general falsification. Historical/peer tail retrieval incomplete. No CI execution of this embedded script claimed.

## Reproduction (executed final script)
Run with OPENBLAS_NUM_THREADS=1 python script.py.
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigvals,solve_banded,eig
from scipy.special import ive
from functools import lru_cache

def run(R,N,q,l,M=28,trap=0):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(r*h);norm=np.sqrt(M/(2*np.pi))
 @lru_cache(None)
 def D(m):
  d=np.full(N,2/h**2)+m*m/r**2;d[-1]+=R/(r[-1]*h*h)
  e=-np.arange(1,N)/(h*np.sqrt(r[:-1]*r[1:]));return d,e
 @lru_cache(None)
 def K(m):
  if q=='G':return h*np.sqrt(r[:,None]*r)*np.exp(-.5*(r[:,None]-r)**2)*ive(m,r[:,None]*r)
  d,e=D(m);ab=np.zeros((3,N));ab[1]=1+d;ab[0,1:]=e;ab[2,:-1]=e
  a=solve_banded((1,1),ab,np.eye(N));return a if q==1 else a@a
 d,e=D(l);v=.5*trap**2*r*r; f=r**l*np.exp(-r*r/8);x=f*w;x*=norm/np.linalg.norm(x)
 for i in range(2000):
  f=x/w;pot=(K(0)@(w*f*f))/w
  mu,y=eigh_tridiagonal(.5*d+v-pot,.5*e,select='i',select_range=(0,0));y=y[:,0];y*=np.sign(y@x)*norm
  err=np.linalg.norm(x-y)/norm
  if err<1e-10:break
  x=.8*x+.2*y;x*=norm/np.linalg.norm(x)
 f=x/w;pot=(K(0)@(w*f*f))/w;mu=mu[0]
 def H(j):
  a,b=D(j);return np.diag(.5*a+v-pot-mu)+np.diag(.5*b,1)+np.diag(.5*b,-1)
 res=np.linalg.norm(H(l)@x)/norm; rms=np.linalg.norm(r*x)/norm
 rates=[];spin=[]
 for m in range(5):
  B=f[:,None]*K(m)*f; A=H(l+m);C=H(l-m)
  z=eigvals(np.block([[A-B,-B],[B,-C+B]]),check_finite=False);rates.append(float(max(abs(z.imag))))
  if m==2 and N==180 and l==1:
   L=np.block([[A-B,-B],[B,-C+B]])
   z,left,right=eig(L,left=True,right=True,check_finite=False)
   k=np.argmax(z.imag); a=left[:,k].conj(); rng=np.random.default_rng(98)
   # exact finite matrix evolution of random initial sideband, via eigendecomposition
   for seed in range(3):
    y=rng.normal(size=2*N)+1j*rng.normal(size=2*N); y/=np.linalg.norm(y)
    coeff=np.linalg.solve(right,y); t=20.; yt=right@(np.exp(-1j*z*t)*coeff)
    ratio=abs(a@yt)/abs(a@y); expected=np.exp(z[k].imag*t)
    assert abs(ratio/expected-1)<1e-6
    print('random',q,trap,seed,'ratio',ratio,'expected',expected,flush=True)
 print(q,l,R,N,trap,'iter',i,'err',err,'res',res,'mu',mu,'rms',rms,'growth',rates,flush=True)
 return mu,rms,res,rates
if __name__=='__main__':
 for q in [1,2,'G']:
  a=run(24,180,q,0);b=run(24,180,q,1)
  c=run(24,300,q,1);d=run(32,240,q,1);e=run(24,180,q,1,trap=.3)
  assert max(t[2] for t in [a,b,c,d,e])<1e-8
  assert max(a[3])<1e-5
  assert all(t[3][2]>0.02 and np.argmax(t[3])==2 for t in [b,c,d])
  assert abs(c[3][2]/b[3][2]-1)<.003
  assert abs(d[3][2]/b[3][2]-1)<.12
  assert (max(e[3])<1e-5 if q==2 else e[3][2]>.19)
 print('assertions passed')
```

## RESUME HERE — manager
U97 global minimization obstruction and U98 stationary instability are distinct. Do not infer all rotating states are excluded. Next independent check: nonlinear 2D time evolution of q1/G stationary profiles with m2 perturbations and conservation audit, or manager redirect toward independent log-spectrum prediction to avoid a long generic vortex detour. No routine user notification.
