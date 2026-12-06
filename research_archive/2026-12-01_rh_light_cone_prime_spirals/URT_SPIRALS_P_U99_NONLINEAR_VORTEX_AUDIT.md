# P-U99 — nonlinear vortex audit
2026-12-06. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite numerical experiment only. U98 commit 7fa40a75c2f3796ef6ff695091f4d234352534e9 and live file read; U97/U98 distinguish global variational escape and stationary sideband instability. Root AGENTS, opening state/log/protocol/continuity, BOARD and URT_SPIRALS read. Latest unrelated Cathedral CI PASS 08:09:55Z, 38ecf8c. Historical/peer tail retrieval incomplete. Physics-first independent mission supersedes Cathedral queue. No gate, schedule, workflow or previous records modified.

## Physical hypothesis and independent evolution
Does U98's predicted quadrupole instability persist in the actual nonlinear field rather than merely in its linearized matrix? Same mass 28, prescribed winding l=1, same untrapped scalar invariant sector i psi_t = -Laplace psi/2 - (K*|psi|^2)psi. Khat=exp(-k²/2) or (1+k²)^(-1). Natural length screening length; time m_particle L_screen²/hbar. Radial stationary profile computed independently at spacing 1/8 and then interpolated onto a Cartesian periodic square. Split step evolution, exact kinetic and density-dependent phase substeps, no imposed zeta, prime, phi or logarithmic frequencies. Monitor quadrupole Q2=|integral rho exp(2i theta)|/M (origin omitted), similarly Q3. Small random orientation amplitude perturbations, no-seed and m3 controls, nonrotating control, alternative screened power law, timestep/domain/Cartesian refinement. Measure absolute discrete mass/energy errors and approximate plane angular momentum (not an exact torus invariant), edge mass fraction outside r=.43L. Fit log Q2 on t=12..30 only for directly seeded m2 vortex cases; values in other cases are printed diagnostics, not meaningful growth rates. Nonlinear evolution is independent of the U98 linear propagator, but shares model and initial profile method.

## Final execution (container, nine runs, 4800 time steps)
Columns: kernel,l,N,L,dt,epsilon,seed,m; fitted rate, Q2(0), Q2(20), Q2(40), Q3(40); max absolute mass, energy, angular momentum errors, max edge mass fraction.
|case|rate|Q2(0)|Q2(20)|Q2(40)|Q3(40)|mass err|energy err|J err|edge|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|G,1,128,64,.1,.001,1,2|.115871443|.000948635|.005115290|.053555826|1.10e-10|2.11e-12|2.24e-7|2.02e-6|4.46e-8|
|G,1,128,64,.05,.001,1,2|.115880988|.000948635|.005115963|.053576092|9.74e-11|4.27e-12|5.95e-8|1.83e-6|4.15e-8|
|G,1,160,80,.1,.001,1,2|.115871385|.000948635|.005115284|.053556416|6.39e-12|6.47e-13|2.25e-7|9.30e-7|1.64e-8|
|G,1,128,64,.1,.001,2,2|.115865367|.000948635|.005115153|.053559138|3.72e-11|2.12e-12|2.24e-7|8.77e-7|4.52e-8|
|G,1,128,64,.1,.001,1,3|n/a|1.22e-13|2.54e-10|4.13e-9|.010363522|2.09e-12|1.51e-7|2.94e-6|5.53e-8|
|G,1,128,64,.1,0,1,2|n/a|2.03e-17|9.48e-16|9.80e-15|3.28e-11|2.15e-12|1.72e-7|1.03e-6|4.01e-8|
|q1,1,128,64,.1,.001,1,2|.063427507|.000967630|.002110049|.008289228|8.55e-10|2.25e-12|2.44e-8|2.00e-5|2.37e-6|
|G,0,256,64,.05,.001,1,2|n/a|.000380103|.000125880|.0000295225|5.83e-9|1.37e-12|1.81e-4|1.69e-6|1.32e-6|
|G,1,192,64,.05,.001,1,2|.115878553|.000948635|.005115909|.053577348|6.49e-11|7.83e-12|5.95e-8|1.84e-6|4.16e-8|

All final script assertions passed. Step count: 6*400+3*800=4800. G quadrupole grows 56.46-fold by t=40, fitted .11587 vs U98 wide disk BdG .11807962 (1.87% lower); generic q1 grows 8.57-fold, fit .06343 vs .07074320 (10.34% lower, likely transient and/or profile discretization, not established). G time refinement reduces energy error 3.76-fold; rate changes <0.009%; grid and box refinements also small. No-seed null remains symmetric in m2; m3-seeded control grows primarily in m3. Nonrotating control ends below initial Q2; oscillations not excluded. First run discovered center pixel assigned arbitrary angle and coarse l0 resolution; corrected by omitting origin and refining l0 control, reran all cases. No claim of nonlinear splitting or complete stability of any branch; terminal Q2 still small. Instantaneous response not relativistically causal. Mass, winding, kernels, perturbation and finite square imposed; no independent arithmetic spectrum, golden selection or critical energy. Ordinary model-specific vortex instability, not a fundamental discovery. No separate CI claimed.

## Reproduction
Run OPENBLAS_NUM_THREADS=1 python script.py. Final executed code:
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,solve_banded
from scipy.special import ive
from scipy.fft import fft2,ifft2,fftfreq
from scipy.interpolate import CubicSpline

def run(q,l,N,L,dt,eps,seed,m=2):
 h=1/8;nr=int(L/2/h);r=(np.arange(nr)+.5)*h;w=np.sqrt(r*h);norm=np.sqrt(28/(2*np.pi))
 d=np.full(nr,2/h**2);d[-1]+=L/2/(r[-1]*h*h);e=-np.arange(1,nr)/(h*np.sqrt(r[:-1]*r[1:]))
 if q=='G':K=h*np.sqrt(r[:,None]*r)*np.exp(-.5*(r[:,None]-r)**2)*ive(0,r[:,None]*r)
 else:
  ab=np.zeros((3,nr));ab[1]=1+d;ab[0,1:]=e;ab[2,:-1]=e;K=solve_banded((1,1),ab,np.eye(nr))
 d=d+l*l/r**2;x=r**l*np.exp(-r*r/8)*w;x*=norm/np.linalg.norm(x)
 for i in range(2500):
  f=x/w;p=K@(w*f*f)/w;mu,y=eigh_tridiagonal(.5*d-p,.5*e,select='i',select_range=(0,0));y=y[:,0];y*=np.sign(y@x)*norm
  err=np.linalg.norm(x-y)/norm
  if err<1e-10:break
  x=.8*x+.2*y;x*=norm/np.linalg.norm(x)
 f=x/w;dx=L/N;xx=(np.arange(N)-N//2)*dx;X,Y=np.meshgrid(xx,xx);R=np.hypot(X,Y);th=np.arctan2(Y,X)
 env=CubicSpline(np.r_[0,r,L/2],np.r_[0 if l else f[0],f,0])(np.minimum(R,L/2));env[R>=L/2]=0
 phase=np.random.default_rng(seed).uniform(0,2*np.pi);u=env*np.exp(1j*l*th)*(1+eps*R**m/(1+R**m)*np.cos(m*th+phase));u*=np.sqrt(28/(np.sum(abs(u)**2)*dx*dx))
 k=2*np.pi*fftfreq(N,dx);kx,ky=np.meshgrid(k,k);k2=kx*kx+ky*ky;K=np.exp(-k2/2) if q=='G' else 1/(1+k2);step=np.exp(-.5j*dt*k2)
 def pot(rho):return ifft2(K*fft2(rho)).real
 def stats(u):
  rho=abs(u)**2;U=fft2(u);mass=rho.sum()*dx*dx;E=.5*dx*dx*((k2*abs(U)**2).sum()/N**2-(rho*pot(rho)).sum());J=dx*dx*np.real(np.sum(u.conj()*(X*ifft2(ky*U)-Y*ifft2(kx*U))))
  return mass,E,J,abs(np.sum(rho*(R>0)*np.exp(2j*th))*dx*dx/mass),abs(np.sum(rho*(R>0)*np.exp(3j*th))*dx*dx/mass),rho[R>L*.43].sum()*dx*dx/mass
 rec=[stats(u)];s=round(1/dt)
 for i in range(round(40/dt)):
  u*=np.exp(.5j*dt*pot(abs(u)**2));u=ifft2(step*fft2(u));u*=np.exp(.5j*dt*pot(abs(u)**2))
  if (i+1)%s==0:rec.append(stats(u))
 a=np.array(rec);rate=np.polyfit(np.arange(12,31),np.log(np.maximum(a[12:31,3],1e-15)),1)[0]
 out=[q,l,N,L,dt,eps,seed,m,float(mu[0]),err,rate,a[0,3],a[20,3],a[-1,3],a[-1,4],*np.max(abs(a[:,:3]-a[0,:3]),axis=0),max(a[:,5])];print(out,flush=True);return out
if __name__=='__main__':
 cases=[('G',1,128,64,.1,.001,1,2),('G',1,128,64,.05,.001,1,2),('G',1,160,80,.1,.001,1,2),('G',1,128,64,.1,.001,2,2),('G',1,128,64,.1,.001,1,3),('G',1,128,64,.1,0,1,2),(1,1,128,64,.1,.001,1,2),('G',0,256,64,.05,.001,1,2),('G',1,192,64,.05,.001,1,2)]
 out=[run(*c) for c in cases]
 assert max(x[15] for x in out)<1e-9
 assert all(x[13]>x[11]*5 for x in out[:4])
 assert out[5][13]<1e-6
 print('assertions passed')
```

## RESUME HERE — manager
U98 nonlinear prediction confirmed in G case, qualitative q1 growth supported. Do not spend further cycles on generic vortex stability absent a discriminating arithmetic prediction. Redirect toward scale-generating conservative oscillator/wave mechanisms: independent mode-count scaling versus generic power laws and random controls, and check prior board results before executing. No routine notification.
