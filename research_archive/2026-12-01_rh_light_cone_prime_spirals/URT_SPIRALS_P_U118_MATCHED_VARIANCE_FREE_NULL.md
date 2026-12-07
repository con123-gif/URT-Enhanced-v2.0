# P-U118 — matched kinetic variance spiral coherence and free propagation null
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model and exact free null. P1/G1 OPEN. Manager handoff. Prior U117 f293d1ae retrieved in full: leading differential mass fidelity loss depends only on initial kinetic variance, but previous geometries had unequal variance. U116 relative contrast invariant for identical shared Hamiltonians (as reported in U117). Read AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager M132 BOARD 89d05835; manager maintains screened nonlocal orbital rotation lane. Native CI summary 0c23a5f5 PASS for da9a93e is unrelated to this test. U118 commit search returned no matches; incomplete broader historical retrieval, no novelty priority claim. No native gate/workflow edits.

Hypothesis: golden spiral phase protects two coupled waves from finite-time coherence loss beyond the kinetic variance effect. Same autonomous reciprocal Hamiltonian as U117, i d_t psi_j=[(1 +/- eps) T-K rho]psi_j, T=-Delta/2, K=(1-Delta)^(-1), rho=sum |psi|². Units length L0, time m0 L0²/hbar, energy hbar²/(m0 L0²). Positive inverse masses, independent conserved component norms, total E=sum c_j <psi_j,T psi_j> - <rho,K rho>/2. No arithmetic amplitudes, external forcing or fitted physical constants. Equal initial radial density and component norm P=24, eps=.04; vary smooth angular phase modulation amplitude to match the initial kinetic variance of the golden reference (amplitude .25) numerically, not a prediction of that amplitude. Straight control has angular modulation but no radial winding. Generic log, sqrt2 quarter-turn, radial power and four randomized radial phase profiles. U117 leading loss F=4 eps² Var(T)t²+o(t²). Exact free control at K=0: F_free(t)=1-|sum_k w_k exp(2i eps t T_k)|², w_k=|FFT(z)_k|²/sum |FFT(z)|². This follows from unitary propagation in the kinetic eigenbasis. It holds for all times and depends only on the spectral distribution, not phase correlations at fixed Fourier magnitudes. Thus matching variance alone does NOT match free finite-time dynamics. An independent momentum spectrum and interferometric fidelity permit direct measurement of the interacting-minus-free residual; the residual includes all nonlinear effects, not a unique measure of spiral physics. Free prediction evaluated analytically on each discrete grid, not a second integration. Equal initial density also fixes initial interaction energy; mean kinetic energy and higher kinetic moments are not constrained.

Executed local container OPENBLAS_NUM_THREADS=1 python /tmp/u118.py, exit 0. 13 split-step trajectories, 9 baseline geometries (4 random seeds 0..3), 4 refined/domain checks. Target variance .22218449131712 at N96 matched to relative 1e-10. At t=.02 every observed F agrees with quadratic prediction to <.04%. At t=2 baseline N96 L24 dt=.01, table (geometry, matched amplitude, interacting F, analytic free F):
gold .25 .004389863471 .005262755932
sqrt2 .1575720716 .004186651993 .005076874175
generic .4328026896 .004673315333 .005403161666
straight .9432040697 .004435253599 .005549646097
power .1781902968 .004607597317 .005479349086
random0 .1637308665 .003417134670 .004114473936
random1 .1412455364 .003458226970 .004160149442
random2 .2091581867 .003686411448 .004406157946
random3 .1392290633 .004145949831 .005044241549
All four random controls have lower late loss than gold. The straight control has slightly greater absolute F than golden but greater interaction-induced suppression relative to its own free null: ~20.08% versus ~16.59%. At t=.5 gold interacting F=.000357615228 vs free .000352970321 (increase), so a late-time suppression is not a time-uniform protection theorem. At N128 L24 dt=.005 gold F=.004389922344, straight .004435629349; L36 N192 dt=.005 values .004389922360 and .004435629538 respectively. Joint refinement changes straight F ~.0085%, gold ~.0013%; energy drift approximately fourfold lower. Max absolute sampled E error 2.33745e-5, component norm error 7.305e-12. All programmed assertions passed; no independent solver or CI replay. The matching procedure chooses a root near the target and amplitudes differ widely, no equal total energy constraint, so not a test isolating pitch alone; not full spectrum matching, finite sample and time, smooth prescribed phase rather than spontaneous geometric generation, quasistatic screening, periodic boundary, selected material parameters. No logarithmic arithmetic spectrum, threshold, or laboratory verification. No substantial fundamental discovery; no notification.

## Executed replay
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
from scipy.optimize import brentq
phi=(1+np.sqrt(5))/2; gold=np.pi/(2*np.log(phi)); P=24.; eps=.04

def case(N,L,dt,kind,seed=0,T=2.):
 h=L/N;x=(np.arange(N)-N//2)*h; X,Y=np.meshgrid(x,x);r=np.hypot(X,Y);th=np.arctan2(Y,X);q=np.log(np.sqrt(r*r+.25));k=2*np.pi*fftfreq(N,h);K2=k[:,None]**2+k[None,:]**2;K=1/(1+K2);kin=K2/2
 env=r*np.exp(-r*r/4);gate=r*r/(1+r*r)*np.exp(-r*r/36);env*=np.sqrt(P/(h*h*np.sum(env**2)))
 def norm(z):return h*h*np.sum(abs(z)**2,axis=(-2,-1))
 def phase(kind):
  if kind=='gold':return gold*q
  if kind=='sqrt2':return np.pi/(2*np.log(np.sqrt(2)))*q
  if kind=='generic':return 2*q
  if kind=='straight':return 0*q
  if kind=='power':return gold*(np.sqrt(r*r+.25)/2)**1.5
  rng=np.random.default_rng(seed);return gold*q+sum(.5*np.sin(j*q+a) for j,a in enumerate(rng.uniform(0,2*np.pi,4),1))
 def zmake(a,p):return env*np.exp(1j*(th+a*gate*np.cos(th-p)))
 def var(z):
  u=ifft2(kin*fft2(z));mean=(h*h*np.vdot(z,u)/P).real;return norm(u-mean*z)/P
 target=var(zmake(.25,phase('gold')));p=phase(kind);a=brentq(lambda a:var(zmake(a,p))-target,0,2,xtol=1e-13);z=zmake(a,p);v=var(z)
 assert abs(v/target-1)<1e-10
 def pot(s):return -ifft2(K*fft2(np.sum(abs(s)**2,axis=0))).real
 def E(s):return np.sum(c[:,0,0]*norm(ifft2(np.sqrt(kin)*fft2(s))))+.5*h*h*np.sum(np.sum(abs(s)**2,axis=0)*pot(s))
 def loss(s):
  a,b=s;return norm(b-a*(h*h*np.vdot(a,b)/norm(a)))/norm(b)
 c=np.array([1+eps,1-eps])[:,None,None];D=np.exp(-.5j*dt*c*kin);s=np.stack([z,z]);e0=E(s);maxe=maxn=0.;w=abs(fft2(z))**2;w/=w.sum();out=[]
 for i in range(round(T/dt)+1):
  if i in [round(.02/dt),round(.5/dt),round(1/dt),round(2/dt)]:
   t=i*dt;f=loss(s);free=1-abs(np.sum(w*np.exp(2j*eps*t*kin)))**2;out.append((t,f,free))
  if i%round(.1/dt)==0:
   maxe=max(maxe,abs(E(s)-e0));maxn=max(maxn,np.max(abs(norm(s)-P)))
  if i==round(T/dt):break
  s=ifft2(D*fft2(s));s*=np.exp(-1j*dt*pot(s));s=ifft2(D*fft2(s))
 assert maxn<1e-8 and maxe<.01 and abs(out[0][1]/(4*eps**2*v*.02**2)-1)<.005
 print(kind,seed,N,L,dt,'amp',a,'var',v,'samples',out,'Eerr',maxe,'Nerr',maxn,flush=True)
 return np.array(out)
if __name__=='__main__':
 for k in ['gold','sqrt2','generic','straight','power']:case(96,24,.01,k)
 for seed in range(4):case(96,24,.01,'random',seed)
 for k in ['gold','straight']:
  a=case(128,24,.005,k);b=case(192,36,.005,k);assert abs(a[-1,1]/b[-1,1]-1)<.005
 print('all assertions passed',flush=True)
~~~

Manager handoff / RESUME HERE: retire repeated prepared spiral coherence comparisons as direct evidence of unique golden selection. Next distinct experiment use independently calculated radial stationary vortex and a relative angular perturbation, quantify transfer to the common unstable branch under small kinetic mismatch, with common/relative projection and energy ledger, compare with zero-mismatch invariant null. Do not claim spontaneous geometry from the current preparations. Prior evidence and schedules unchanged.
