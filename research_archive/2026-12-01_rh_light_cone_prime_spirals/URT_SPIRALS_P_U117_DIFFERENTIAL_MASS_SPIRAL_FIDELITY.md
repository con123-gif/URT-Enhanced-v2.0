# P-U117 — differential inverse mass, spiral fidelity and conserved energy
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the short-time identity and finite numerical certificate. P1/G1 OPEN. Manager handoff. Prior U116 review 4b8d508 retrieved in full; it establishes exact Gram invariance for identical shared Hamiltonian, and common-mode instability, not differential mass response. Read root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager M131 BOARD blob 3525a638 (screened nonlocal orbital rotation retained); commit search U117 returned no matches at preflight. Historical retrieval incomplete; no priority claim. Native gates and protected workflows untouched. Board M131 reports unrelated native CI PASS; no independent replay for this calculation.

Physical hypothesis: does genuine logarithmic spiral phase protect two interacting wave components against coherence loss when the symmetry of their kinetic coefficients is physically broken? Use reciprocal autonomous Hamiltonian i d_t psi_j = [(1 +/- epsilon) T - K rho] psi_j, T=-Delta/2, rho=sum |psi_j|^2, K=(1-Delta)^(-1). Positive inverse masses 1 +/- epsilon, |epsilon|<1. Conserved norms P in each component and energy sum (1 +/- epsilon)<psi_j,T psi_j> - <rho,K rho>/2. Length unit L0, time m0 L0²/hbar; epsilon dimensionless. No external forcing, no zeta amplitudes or arithmetic constraints. Scalar screening is quasistatic, not relativistically causal. Two components start with identical normalized shape z; use phase-invariant fidelity loss F=1-|<psi1,psi2>|²/P², not raw phase difference. For any sufficiently regular initial field, differentiating the normalized vectors at t=0 gives their relative derivative 2i epsilon T z/sqrt(P); the common real potential cancels, including all nonlinear dependence. Project orthogonally to z: F(t)=4 epsilon² Var_z(T)t²+o(t²), where Var_z(T)=|| (T-<T>)z ||²/P. This follows directly from F=|| (I-|psi1><psi1|/P)psi2 ||²/P and differentiation at coincident initial vectors. No stationary state assumption. In physical units coefficient is 4 epsilon² Var(T_phys)/hbar² with T_phys=-hbar² Delta/(2m0). This is an exact local discriminator, not exponential irreversible decoherence, a new fundamental law, or a long-time stability theorem. Measurable with coherent two-component interference and independent initial momentum distribution. Equal-mass exact null from U116. Changing epsilon sign exchanges component labels, leaving F invariant. Geometry only affects leading loss through initial kinetic variance; equal variance implies equal leading loss irrespective of spiral pitch. A kinetic eigenstate is a zero-leading-loss exception. Any claim of universal golden protection at leading order requires a separately established special variance mechanism.

Executed in local container OPENBLAS_NUM_THREADS=1 python /tmp/u117.py, final run exit 0 with pipefail. 15 split-step simulations including one duplicate deterministic baseline, 5 mismatch values, nonspiral, golden quarter-turn radius ratio phi, sqrt(2), generic log pitch 2, seeded random pitch, radial power 1.5 and randomized radial-phase controls; grid/time refinement and enlarged box. The phase is a smooth regularized logarithmic spiral modulation, not a spiral amplitude or autonomous spiral formation. P=24 each, t=2, default L=24, seed117. At epsilon=.04, N96 dt=.01: nonspiral variance .125, F(2)=.002604986; golden .2221844913, .00438986347; sqrt2 .3702842757, .00657618889; generic b=2 .1572839232, .00329590599; random pitch b=5.3750588004 .5434580971, .00887285377. At N128 dt=.005, golden F=.00438992234; power radial phase .00654100752, randomized modulation .00493225229. Golden has higher loss than nonspiral and b=2, lower than several other prepared profiles. No evidence for unique golden protection. Controls deliberately share initial envelope and modulation amplitude, not equal kinetic variance; one random seed, not an ensemble. At t=.02 measured F/t² agrees with independent predicted coefficient within .04% in every nonzero mismatch run. Equal mass final F=6.28e-31. Golden epsilon=.01,.02,.04,-.04 final F=.00029145056,.00114726295,.00438986347,.00438986347. Nonlinear evolution gives finite-time departures from exact quadratic scaling. N192 dt=.005 F=.00438993276; enlarged L36 N192 same spacing as N128 yields .00438992236. Energy drift maximum 4.37e-5 absolute; golden drift reduced from 2.23e-5 to 5.58e-6 under joint refinement. Max absolute component norm drift 7.24e-12. All scripted guards passed. The early comparison uses finite t=.02 rather than extrapolation; no independent solver, laboratory or CI replay, no long-time recurrence, angular spectral transfer, independently generated log spectrum, or threshold. Initial phase regularization and material parameters chosen by investigator. No direct measurement of radiated flux. Fidelity loss reversible and not entropy production.

## Reproducible executed script
~~~python
import numpy as np
from scipy.fft import fft2,ifft2,fftfreq
phi=(1+np.sqrt(5))/2
# Common screened attraction, different inverse masses; no arithmetic spectrum.
def run(N,dt,b,eps,T=2.,seed=117,kind="log",L=24.):
 h=L/N;x=(np.arange(N)-N//2)*h;X,Y=np.meshgrid(x,x);r=np.hypot(X,Y);theta=np.arctan2(Y,X);k=2*np.pi*fftfreq(N,h);K2=k[:,None]**2+k[None,:]**2;K=1/(1+K2);P=24.
 # smooth compactly localized vortex with spiral phase in its annulus
 envelope=r*np.exp(-r*r/4);gate=r*r/(1+r*r)*np.exp(-r*r/36)
 radphase=b*np.log(np.sqrt(r*r+.25))
 if kind=="power":radphase=b*(np.sqrt(r*r+.25)/2)**1.5
 if kind=="random":radphase=b*np.log(np.sqrt(r*r+.25));theta_seed=np.random.default_rng(seed).uniform(0,2*np.pi,3);radphase+=sum(.3*np.sin(j*np.log(np.sqrt(r*r+.25))+a) for j,a in enumerate(theta_seed,1))
 phase=.25*gate*np.cos(theta-radphase)
 if b==0:phase=0*phase
 z=envelope*np.exp(1j*(theta+phase));z*=np.sqrt(P/(h*h*np.sum(abs(z)**2)));s=np.stack([z,z]);c=np.array([1+eps,1-eps])[:,None,None];D=np.exp(-.25j*dt*c*K2)
 def norm(z):return h*h*np.sum(abs(z)**2,axis=(-2,-1))
 def potential(s):return -ifft2(K*fft2(np.sum(abs(s)**2,axis=0))).real
 def energy(s):return np.sum(c[:,0,0]*norm(ifft2(np.sqrt(K2/2)*fft2(s))))+.5*h*h*np.sum(np.sum(abs(s)**2,axis=0)*potential(s))
 def fidelity_loss(s):
  # stable projection residual rather than subtracting nearly equal numbers
  a,b=s;g=h*h*np.vdot(a,b)/norm(a);return norm(b-g*a)/norm(b)
 u=ifft2(.5*K2*fft2(z));mean=(h*h*np.vdot(z,u)/P).real;var=norm(u-mean*z)/P;pred=4*eps**2*var
 E=energy(s);maxe=maxn=0.;early=None;history=[]
 for i in range(round(T/dt)+1):
  if i==round(.02/dt):early=fidelity_loss(s)/(.02**2)
  if i%max(1,round(.1/dt))==0:
   maxe=max(maxe,abs(energy(s)-E));maxn=max(maxn,np.max(abs(norm(s)-P)));history.append(fidelity_loss(s))
  if i==round(T/dt):break
  s=ifft2(D*fft2(s));s*=np.exp(-1j*dt*potential(s));s=ifft2(D*fft2(s))
 last=fidelity_loss(s);print('case',N,dt,b,eps,kind,L,'var',var,'pred',pred,'early',early,'final',last,'Eerr',maxe,'Nerr',maxn,flush=True)
 assert maxn<1e-8 and maxe<.01
 if eps==0:assert max(history)<1e-25
 else:assert abs(early/pred-1)<.025
 return last,var
if __name__=='__main__':
 rng=np.random.default_rng(117);gold=np.pi/(2*np.log(phi));ctrl=np.pi/(2*np.log(np.sqrt(2)));random=rng.uniform(1,6)
 for b in [0,gold,ctrl,2.,random]:run(96,.01,b,.04)
 for e in [0,.01,.02,.04,-.04]:run(96,.01,gold,e)
 a=run(128,.005,gold,.04);b=run(192,.005,gold,.04);assert abs(a[0]/b[0]-1)<.05
 for kind in ["power","random"]:run(128,.005,gold,.04,kind=kind)
 c=run(192,.005,gold,.04,L=36.);assert abs(c[0]/a[0]-1)<.05
~~~

Manager handoff / RESUME HERE: retain kinetic-variance identity as conventional control, not a fundamental discovery. Next distinct test: use independent stationary reference vortex and compute the forced relative angular response and its transfer to common unstable modes under differential masses, or use matched-variance spiral and nonspiral preparations to discriminate finite-time mode coupling. Avoid another unmatched-pitch fidelity sweep. No substantial discovery or broad falsification. No notification. Existing schedules unchanged.
