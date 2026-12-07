# P-U121 — nonlinear angular redistribution and radial scale selection
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite numerical result); P1/G1 OPEN. Manager handoff. U120 source and result retrieved at 5bbd54916fa5f044a2a5b344c85127ba5f25e95b. U121 commit search returned no hits. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD b3962cfd (including tail M135), CI 829e6575 PASS at unrelated d1acae6. Historical retrieval incomplete. Dedicated independent wave lane, not native Cathedral. No protected file, schedule or gate changes.

Hypothesis: nonlinear breakup of a self-bound screened two-component vortex can generate a robust radial scale hierarchy without a prescribed pitch, and symmetry breaking transfers substantial occupation out of the original angular mode. Test whether independently evolving modes form more than one persistent radial kinetic-energy peak. Same U120 Hamiltonian, i d_t psi_j = [c_j(-Delta/2) - K rho] psi_j, c_j=1 +/- .01, K=(1-ell^2 Delta)^(-1), rho=sum |psi_j|^2. Dimensionless time m0 L0^2/hbar, ell in L0 units; P is dimensionless component norm squared. Selected ell, P and perturbation amplitude are model inputs, not predictions. Initial independently solved m=1 backgrounds with negative mu, small common broadband density modulation l=1..6, no selected growing eigenvector. Random, flat, golden radial phase, generic power-law phase and zero-seed controls. All nonzero seeds equal total weighted perturbation norm before component renormalization, not equal kinetic energy or modal overlap. No primes, zeta or RH inserted into evolution. Golden phase only in one control.

Physical observables: fraction of norm outside m=1, total Hamiltonian, total angular momentum J=sum m|b_jm|^2, positive kinetic energy per radial shell (radial edges split between cells, angular term local). Shell energy sums to independent quadratic-form kinetic energy, checked every sampled time. Late-time average over last third; interpolate shell density into log radius and smooth by two bins on 128-bin grid, peaks with prominence >12% of maximum. This is a descriptive diagnostic, not a basis-induced proof of discrete scale invariance. No fixed ratio used to locate peaks.

Executed in local container with OPENBLAS_NUM_THREADS=1. First exploratory t=30: 9 completed runs (one baseline plus 8 from a timed-out batch; no claim about uncompleted cases). Fatal angular aliasing at late times: M32 baseline max J error 89.76 (initial J about 48); M48 refined max 27.91. Norm and energy alone are insufficient guards. At t=16 baseline side occupation .71046 / refined .71663, J errors .004107 / 5.53e-7, at t=18 J errors .0759 / .00002, at t=22 baseline J error -38.0. Discard late t=30 radial peak estimates for unresolved runs. ell=1.4 exploratory run was much better resolved (J error .000441, high angular kinetic fraction .001230, t=30 mean side occupation .35074, peak 3.4338). This is a single unrefined run. No statement of true late saturation.

Corrective shorter-window 11 runs completed; each has one detected averaged radial peak, so no measured adjacent peak ratio. Table: N,R,M,dt,ell,P,kind/seed,end,first sampled time side>10%,side final,peak radius,max J error,max absolute energy error:
80,16,32,.025,1,24,random17,16,12,.710455,2.589513,.004107,.00148247
120,16,48,.0125,1,24,random17,16,12,.716629,2.545183,5.53e-7,.000368029
100,20,48,.025,1,24,random17,16,12,.710457,2.570525,2.08e-6,.00148229
80,16,48,.025,1,24,gold17,16,13,.783964,2.397692,2.00e-9,.00122952
80,16,48,.025,1,24,power17,16,13.5,.507077,2.336964,3.94e-11,.00110271
80,16,48,.025,1,24,flat17,16,12,.704550,2.589513,6.11e-7,.00149980
80,16,48,.025,1,24,random18,16,12.5,.738524,2.459999,9.62e-8,.00208991
80,16,32,.025,1,24,zero,16,none,0,2.397692,6.72e-11,1.49e-7
80,16,48,.025,.7,24,random17,10,6,.863313,2.796679,.0196367,.0130246
80,16,48,.025,1,30,random17,13,8.5,.781317,2.336964,.00015717,.00590397
80,16,48,.025,1,20,random17,21,17,.727095,3.098908,4.49e-10,.00067340

Refined baseline maximum angular high-mode kinetic share 8.64e-6; enlarged-domain 9.39e-6. Max norm error across shortened runs 1.016e-10. Baseline energy error decreases factor 4.03 with combined refinement; side transfer and peak location reproduced to ~1% and ~2%. Baseline late radial kinetic quartiles (1.3266,2.0701,2.7397), refined (1.3518,2.1025,2.7716). All executed norm/finite and shell quadratic-form assertions passed; angular momentum failure was diagnosed separately, not an asserted guard in initial script. No golden-specific hierarchy in tested window. Golden final transfer exceeds both random examples but growth onset is later than both; unequal eigenmode overlaps and only two random seeds preclude ranking geometry. Parameter sweep onset varies between 6 and 23 (sampled at .5 intervals); different end times prevent fixed-time comparative conclusions. Shorter ell=.7 profile has non-negligible conservation errors and needs refinement. Unseeded rotational symmetry remains exact to rounding. No evidence of a fundamental law, spontaneous logarithmic spectrum, arithmetic statistics, universal critical energy threshold, or genuine golden tunnel. No independent CI/lab verification. Scope: nonlinear transfer on finite screened PDE discretization, not asymptotic saturation, no causal relativistic propagation because screening instantaneous.

## Executed replay
Save as u121.py, run with NumPy/SciPy. Original exploratory command python u121.py 0 then python u121.py 1 2 3 4 5 6 7 8 9 10 11 (second process timed out after case 8). Corrected command below code. JSON records contain energy and J at every half-unit.

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import root
from scipy.fft import fft,ifft
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
import json,sys

def run(N=80,R=16,M=32,dt=.025,end=30,ell=1.,P=24.,eps=.01,kind='random',seed=17):
 h=R/N;r=(np.arange(N)+.5)*h;w=np.sqrt(2*np.pi*r*h);c=np.array([1+eps,1-eps]);d=np.full(N,2/h**2);d[-1]+=R/(r[-1]*h*h);e=-np.arange(1,N)/(h*np.sqrt(r[:-1]*r[1:]));
 modes=np.rint(np.fft.fftfreq(M)*M).astype(int);th=np.arange(M)*2*np.pi/M
 def K(m):
  s,U=eigh_tridiagonal(d+m*m/r**2,e);return (U/(1+ell*ell*s))@U.T
 K0=K(0);T=(np.diag(d+1/r**2)+np.diag(e,1)+np.diag(e,-1))/2
 x=np.tile(w*r*np.exp(-r*r/8),(2,1));x*=np.sqrt(P)/np.linalg.norm(x,axis=1)[:,None]
 def V(x):return -(K0@(np.sum(x*x,axis=0)/w))/w
 def H(x,j):return c[j]*T+np.diag(V(x))
 for _ in range(350):
  z=np.array([eigh_tridiagonal(c[j]*(d+1/r**2)/2+V(x),c[j]*e/2,select='i',select_range=(0,0))[1][:,0] for j in range(2)])*np.sqrt(P)
  z*=np.sign(np.sum(z*x,axis=1))[:,None];x=.6*x+.4*z
 mu=np.array([x[j]@H(x,j)@x[j]/P for j in range(2)])
 def fun(a):
  z=a[:-2].reshape(2,N);u=a[-2:];return np.r_[np.concatenate([H(z,j)@z[j]-u[j]*z[j] for j in range(2)]),(np.sum(z*z,axis=1)-P)/np.sqrt(P)]
 sol=root(fun,np.r_[x.ravel(),mu],tol=1e-10);res=np.linalg.norm(fun(sol.x));assert res<1e-7
 x=sol.x[:-2].reshape(2,N);mu=sol.x[-2:];assert np.all(mu<0)
 rng=np.random.default_rng(seed);q=np.log(np.sqrt(r*r+.25));phi=(1+np.sqrt(5))/2
 phases=rng.uniform(-np.pi,np.pi,6)
 if kind=='random': radial=sum(np.sin(j*q+b) for j,b in enumerate(rng.uniform(-np.pi,np.pi,4),1))
 elif kind=='gold':radial=np.pi*q/(2*np.log(phi))
 elif kind=='power':radial=r**1.5
 elif kind=='flat':radial=np.zeros(N)
 elif kind=='zero':radial=np.zeros(N)
 else:raise ValueError(kind)
 pat=sum(np.cos(l*th[None,:]+phases[l-1]-l*radial[:,None]/2)/l for l in range(1,7))
 z=x[:,:,None]*np.exp(1j*th);p=z*pat[None,:,:]*r[None,:,None]/(1+r[None,:,None]);p*=np.sqrt(2*P)/np.sqrt(np.sum(abs(p)**2)/M)
 state=z+(0 if kind=='zero' else .003)*p;state*=np.sqrt(P/(np.sum(abs(state)**2,axis=(1,2))/M))[:,None,None]
 ks=np.array([K(m) for m in modes]);prop=[]
 for j in range(2):
  pp=[]
  for m in modes:
   s,U=eigh_tridiagonal(c[j]*(d+m*m/r**2)/2,c[j]*e/2);pp.append((U*np.exp(-.5j*dt*(s-mu[j])))@U.T)
  prop.append(pp)
 prop=np.array(prop)
 def kin(s):return ifft(np.einsum('jmrk,jkm->jrm',prop,fft(s,axis=-1),optimize=True),axis=-1)
 def potential(s):return -ifft(np.einsum('mrk,km->rm',ks,fft(np.sum(abs(s)**2,axis=0)/w[:,None],axis=-1),optimize=True),axis=-1).real/w[:,None]
 def obs(s):
  b=fft(s,axis=-1)/M;pop=abs(b)**2;f=b/w[None,:,None]
  ang=c[:,None,None]*pop*modes[None,None,:]**2/(2*r[None,:,None]**2)
  edge=c[:,None,None]*np.pi*np.arange(1,N)[None,:,None]*abs(np.diff(f,axis=1))**2
  outer=c[:,None]*2*np.pi*R/h*abs(f[:,-1,:])**2
  shell=ang.sum(axis=(0,2));shell[:-1]+=.5*edge.sum(axis=(0,2));shell[1:]+=.5*edge.sum(axis=(0,2));shell[-1]+=outer.sum()
  kin_mode=ang.sum(axis=(0,1))+edge.sum(axis=(0,1))+outer.sum(axis=0)
  ek=shell.sum(); pe=.5*np.sum(np.sum(abs(s)**2,axis=0)*potential(s))/M
  mat=sum(c[j]/2*(np.sum((d[:,None]+modes[None,:]**2/r[:,None]**2)*pop[j])+2*np.sum(e[:,None]*(b[j,:-1,:].conj()*b[j,1:,:]).real)) for j in range(2))
  assert abs(mat-ek)<1e-8*max(1.,ek)
  norm=pop.sum(axis=(1,2));J=np.sum(pop*modes[None,None,:]); side=1-pop[:,:,1].sum()/norm.sum(); high=kin_mode[abs(modes)>=M//3].sum()/ek
  return ek+pe,norm,J,side,high,shell,kin_mode
 E,n,J,_,_,_,_=obs(state);de=dn=dj=high=0.; records=[]; shells=[]; km=[]
 for step in range(round(end/dt)+1):
  if step%round(.5/dt)==0:
   t=step*dt;en,no,j,side,hi,sh,mode=obs(state);de=max(de,abs(en-E));dn=max(dn,np.max(abs(no-n)));dj=max(dj,abs(j-J));high=max(high,hi);records.append([t,side,en,j]);
   if t>=end*2/3:shells.append(sh);km.append(mode)
  if step==round(end/dt):break
  state=kin(state);state*=np.exp(-1j*dt*potential(state)[None,:,:]);state=kin(state)
 sh=np.mean(shells,axis=0);mode=np.mean(km,axis=0);cum=np.cumsum(sh)/sh.sum();quant=np.interp([.25,.5,.75],cum,r)
 logr=np.linspace(np.log(max(3*h,.35)),np.log(R-2*h),128); dens=np.interp(np.exp(logr),r,sh/h)*np.exp(logr);dens=gaussian_filter1d(dens,2);pk,_=find_peaks(dens,prominence=.12*dens.max());peaks=np.exp(logr[pk]);
 a=np.array(records); out=dict(N=N,R=R,M=M,dt=dt,ell=ell,P=P,eps=eps,kind=kind,seed=seed,mu=mu.tolist(),res=res,E=E,energy_error=de,norm_error=dn,J_error=dj,high_angular_kinetic_fraction=high,side_max=float(a[:,1].max()),side_late=float(a[a[:,0]>=end*2/3,1].mean()),side_final=float(a[-1,1]),first_side_10pct=next((float(t) for t,v,*_ in records if v>.1),None),kinetic_r_quantiles=quant.tolist(),kinetic_r_IQR_ratio=float(quant[2]/quant[0]),log_radial_peaks=peaks.tolist(),peak_ratios=(peaks[1:]/peaks[:-1]).tolist(),late_mode_top=[int(modes[i]) for i in np.argsort(mode)[-5:][::-1]],records=records)
 print(json.dumps(out),flush=True)
 assert dn<1e-7 and np.all(np.isfinite(a))
 return out
if __name__=='__main__':
 cases=[{},dict(N=120,M=48,dt=.0125),dict(N=100,R=20,M=32),dict(ell=.7),dict(ell=1.4),dict(P=30),dict(P=20),dict(kind='gold'),dict(kind='power'),dict(kind='flat'),dict(seed=18),dict(kind='zero')]
 for i in map(int,sys.argv[1:] or range(len(cases))):run(**cases[i])
~~~

Corrected run (executed):
~~~python
from u121 import run
for kw in [dict(end=16),dict(N=120,M=48,dt=.0125,end=16),dict(N=100,R=20,M=48,end=16),dict(M=48,end=16,kind='gold'),dict(M=48,end=16,kind='power'),dict(M=48,end=16,kind='flat'),dict(M=48,end=16,seed=18),dict(M=32,end=16,kind='zero'),dict(M=48,end=10,ell=.7),dict(M=48,end=13,P=30),dict(M=48,end=21,P=20)]:run(**kw)
~~~

Manager handoff / RESUME HERE: nonlinear transfer confirmed in resolved early window, no stable discrete radial hierarchy found by diagnostic. Do not interpret late underresolved dynamics as saturation. Next distinct experiment: angular Fourier-Galerkin dealiased nonlinear convolution with conservation of J, test longer-time radiation versus coherent breakup; impose explicit fail/stop on J error and spectral tail. Consider independent Cartesian solver and causal material field if this conventional model still lacks arithmetic signature. Avoid further small prepared-pitch variations. No notification warranted, all gates remain open.