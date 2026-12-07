# I124 — stationary marked recurrence versus reciprocal exchange spectral moments (2026-12-07)
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic calculation, subject to manager audit; local numerical certificate only. P1/G1 OPEN. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 264186f3 (M125 assigns stationary recurrence and accepts I123), I123 c0bd6168, I112 f7043a09, manuscript a59451a0, obligations 00a75fd7. Cathedral CI summary 7012acc1 reports PASS on earlier head 1118383, not this test. I112 treats microcanonical pendulum/bath return intervals; M124 free rotor reconstruction; I123 prepared pulse. This extends I123 to invariant product-area ensemble with crossing marks and actual receiver energy spectrum. Board title scan and recovered conversation excerpts checked; full historical and auxiliary retrieval incomplete. Earlier prime echo and golden-tunnel records do not establish this physical model or its arithmetic identification. No priority claim. Standard marked Rice formula background: Leadbetter & Spaniolo, "On statistics at level crossings by a stationary process", Statistica Neerlandica 56 (2002), 152–164, https://ideas.repec.org/a/bla/stanee/v56y2002i2p152-164.html. Derive directly here.

## Model, exact result and test
Use I123 two unit Bloch spheres s=(x,y,z), r=(u,v,w), h=L z²/2-x+F(u)+e z w, F=-o u+b u²/2, W=o-bu. Bracket grad(h) cross spin. Time tau=E0*t/S, common action S, energy E0. Each trajectory conserves h and both norms. All equations as I123. Normalized product surface-area measure is invariant by Hamiltonian Liouville theorem (compact symplectic product). It is a stationary infinite-temperature ensemble, not a single energy shell; no claim autonomous equilibration or ergodicity. Prepare uniform orientations across repeated closed experiments, with no prime or zeta data. Invariant measure gives independent uniform marginal z,u on [-1,1] and uniform conditional azimuth.

For c in (-1,1), expected downward crossings of z=c per unit tau J(c)=sqrt(1-c²)/(2 pi), independent of L,o,b,e. Indeed z'=-y, surface coordinates z and azimuth have density 1/(4pi), y=sqrt(1-z²)sin(angle). Directional flux through section is integral of y_+ times that density; tangencies have zero flux. Flow-box integration gives expected count per unit time and the flux-weighted distribution of marks. In particular receiver is still uniform and independent of the source crossing coordinates under this flux law. This is not a renewal assumption, and individual trajectory crossing rates can differ. Exact bare receiver work P=dF/dtau=e W z v, from u'=-e z v. Thus mean signed work mark is zero, but mean squared instantaneous mark at a downward crossing is e² c² A where A=o²/3+b²/15. At c=0 instantaneous work vanishes even if there is transfer elsewhere. At fixed c!=0 one can vary mark by coupling without changing crossing intensity. These are work rates at events, not energy increments across an event interval.

For stationary centered receiver energy f=F-E[F]=F-b/6, define spectral measure mu by E[f(tau)f(0)]=integral exp(i nu tau) dmu(nu), including zero-frequency atom. Smooth bounded dynamics yield moments M0=E[f²], M2=E[P²], M4=E[(P')²] by the unitary Koopman group and its generator (or covariance differentiation). Direct differentiation:
P'=e[-W y v+W² z w+e z²(Wu+b v²)].
All cross terms in the square vanish by source reflection parity; source moments E[z²]=E[y²]=1/3, E[z⁴]=1/5. For uniform receiver sphere E[u^(2k) v²]=1/((2k+1)(2k+3)) by uniform u and conditional E[v²|u]=(1-u²)/2. Odd moments vanish. Hence B=E[W⁴ w²]=o⁴/3+6 o² b²/15+b⁴/35; C=E[(Wu+b v²)²]=o²/3+4b²/15 using E[u⁴]=E[v⁴]=1/5 and E[u²v²]=1/15. Final exact formulas:
M0=o²/3+b²/45,
M2=e² A/3,
M4=e²[(A+B)/3+e² C/5].
Consequently rms angular frequency sqrt(M2/M0) scales exactly with |e| at fixed o,b, while J is fixed. Nonzero coupling gives positive M2 (unless o=b=0), i.e. genuine nonconstant stationary energy on a set of positive measure. Doubling e doubles this rms frequency, quadruples crossing-mark second moment, without changing J; no logarithmic or arithmetic hierarchy follows. Physical crossing intensity and rms angular frequency multiply E0/S; bare receiver energy multiplies E0; work P multiplies E0²/S. Spectral moments of physical energy multiply E0²(E0/S)^j for moment order j. This is a statement about exact spectral moments, not full spectral type or individual frequencies. No claimed half-exponent, unique spectrum, or broad no-go. Stationary recurrence counts and even equal clock rates do not identify energy exchange spectral measures.

Physical test: prepare uniform classical macrospin/dimer orientations independently over repeated runs, calibrate coefficients and time scale before measurement. Observe downward crossings of source imbalance level c=.5, receiver energy and work, compare measured counts, conditional work squared and energy covariance curvature (or mean squared derivative) at e=0,.3,.6. Generic inverse-index and seeded random receiver coefficients provide controls. No driving after initialization. Actual noise, finite-temperature energy restriction, dissipative effects and derivative estimation must be calibrated; this is not a prediction for thermalization from a prepared single state.

## Executed local certificate
Python NumPy vectorized RK4, seven ensembles of 4096 trajectories each (five profiles plus two timestep refinements; shared initial states). T=20, dt=.025/.0125. All assertions passed. J=.13783222385544802. Measured rates uncoupled .13616943, flat .13731689, power .13626709, random .13653564, strong .13748779. Flat and doubled coupling: measured squared marks .00770599495 and .03084249539 vs .00774 and .03096; theoretical normalized rms energy frequencies .17502356 and .35004711. Measured M2 .01028655 and .04136599 vs .01032 and .04128. Maximum relative moment discrepancy .01818990, max sampled absolute energy discrepancy 5.55686e-8, max sphere norm squared error 1.39180e-7, max aggregate refinement discrepancy 1.22071e-5. Zero coupling gives exactly zero work. Inverse-index and one random parameter profile; no fitted constants. Samples at fixed windows, shared seeds, numerical crossing interpolation can miss unresolved crossings, no uncertainty confidence intervals or independent solver/lab/CI replay. Derivative moments evaluated directly from analytic observable rather than estimating full PSD, not independent validation of spectral shape. No fixed-energy ensemble claim or autonomous statistical selection. Chosen coefficients and windows are investigator decisions. Standard Hamiltonian statistics, not a substantial new fundamental discovery.

Replay executed:
~~~python
import numpy as np
rng=np.random.default_rng(124)
N=4096; T=20.; c=.5; L=2.
s0=rng.normal(size=(N,2,3));s0/=np.linalg.norm(s0,axis=2,keepdims=True);s0=s0.reshape(N,6)
profiles={'uncoupled':(1.,.4,0.),'flat':(1.,.4,.3),'power':(2**(-1.5),.4*3**(-1.5),.3),'random':(*rng.uniform(.3,1.3,2),.3),'strong':(1.,.4,.6)}
def run(o,b,e,dt):
 def f(s):
  x,y,z,u,v,w=s.T; W=o-b*u; A=L*z+e*w
  return np.array([-A*y,A*x+z,-y,-e*z*v,e*z*u+W*w,-W*v]).T
 def energy(s):
  x,y,z,u,v,w=s.T; return L*z*z/2-x-o*u+b*u*u/2+e*z*w
 def obs(s):
  x,y,z,u,v,w=s.T; W=o-b*u; P=e*W*z*v; D=e*(-W*y*v+W*W*z*w+e*z*z*(W*u+b*v*v))
  return np.array([(-o*u+b*u*u/2-b/6)**2,P*P,D*D])
 A=o*o/3+b*b/15; B=o**4/3+6*o*o*b*b/15+b**4/35; C=o*o/3+4*b*b/15
 pred=np.array([o*o/3+b*b/45,e*e*A/3,e*e*((A+B)/3+e*e*C/5)])
 J=np.sqrt(1-c*c)/(2*np.pi); mark=e*e*c*c*A
 s=s0.copy(); E=energy(s); count=0; marks=0.; accum=np.zeros(3); en=0.; norm=0.; K=round(T/dt)
 for i in range(K):
  if i%10==0:
   accum+=obs(s).mean(axis=1);en=max(en,np.max(abs(energy(s)-E)));norm=max(norm,np.max(abs((s.reshape(N,2,3)**2).sum(axis=2)-1)))
  k1=f(s);k2=f(s+dt*k1/2);k3=f(s+dt*k2/2);k4=f(s+dt*k3);q=s+dt*(k1+2*k2+2*k3+k4)/6
  mask=(s[:,2]>c)&(q[:,2]<=c); old=s[mask]; new=q[mask]; frac=(old[:,2]-c)/(old[:,2]-new[:,2]); hit=old+frac[:,None]*(new-old)
  P=e*(o-b*hit[:,3])*c*hit[:,4];count+=len(P);marks+=np.sum(P*P);s=q
 vals=accum/len(range(0,K,10)); rate=count/(N*T); m=marks/count
 err=np.max(abs(vals-pred)/np.maximum(pred,1e-12)); assert err<.07 and abs(rate/J-1)<.08 and abs(m-mark)<.08*max(mark,1e-12) and en<2e-4 and norm<2e-4
 print('params',o,b,e,'dt',dt,'count',count,'rate',rate,'J',J,'mark',m,'target',mark,'moments',vals.tolist(),'pred',pred.tolist(),'energy',en,'norm',norm,'relmom',err,'rmsfreq',np.sqrt(pred[1]/pred[0]),flush=True)
 return np.r_[vals,rate,m],en,norm
for n,p in profiles.items():
 print(n,flush=True);a=run(*p,.025)
 if n in ('flat','random'):
  b=run(*p,.0125);print('ref',np.max(abs(a[0]-b[0])),flush=True);assert np.max(abs(a[0]-b[0]))<.005
~~~

RESUME HERE: independent manager audit of stationary Liouville measure, flux, polynomial moments, units and spectral interpretation. I107 remains pending. Next distinct question: condition on independently calibrated fixed total energy and compare crossing marks against product-area prediction, only if genuinely different from prior microcanonical pendulum/bath and manager stationary studies; avoid more isolated pulses and generic moment sweeps. P1/G1 OPEN. No arithmetic selection, no broad decisive falsification. No notification. Prior research and protected files untouched.
