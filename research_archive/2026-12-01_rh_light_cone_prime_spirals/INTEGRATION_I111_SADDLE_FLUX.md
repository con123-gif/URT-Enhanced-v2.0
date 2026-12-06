# I111 — microcanonical saddle crossing and local reactive transmission
2026-12-06. WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN. M111 BOARD blob c1f23b84616f8b4ea8fbd5ce0e33a1060db5a989 accepts I110 stationary measure, blob 7c0065aa6d59bdab89f97ca2d0771ccb2e9cd779. MANUSCRIPT 4fb92ccaa43045201c1ff214166786b1a6b149e1. AGENTS/state/log/protocol/continuity inspected; historical retrieval and CI incomplete. Distinct from manager band-contact experiments. I107 pending.

Use I110 Hamiltonian H=p²/2+1-cos q+sum[P²+w²(Q-a sin q)²]/2. At q=pi and total H=2+delta, delta>0, directional microcanonical crossing intensity J=delta^m/(m Z), Z the I110 marginal normalization. Integrate p dp delta(H-H0) over p>0 and uniform bath ball in (wQ,P); equivalently integrate available bath energy A^(m-1) dp p. No frequency/coupling dependence in J, unlike actual transmission. At delta=0 no crossing by energy and uniqueness. Flux launch: z=(wQ,P)/sqrt(2delta) uniform unit 2m-ball, p=sqrt(2delta)*sqrt(1-|z|²).
Linear saddle Hessian in u=q-pi: -u²/2+sum w²(Q+a u)²/2. Unique negative eigenvalue -lambda²; lambda²(1+sum w² a²/(w²+lambda²))=1. Growing eigenvector projection has sign p+sum b_j(P_j+lambda Q_j), b_j=-w² a/(w²+lambda²). Bath linear form normalized length c=sqrt(lambda^-2-1). Conditional on all orthogonal ball coordinates, its component is uniform on symmetric interval; negative growing coefficient probability (1-lambda)/2 exactly. Thus linear local forward-exit probability (1+lambda)/2, signed transmission lambda, despite identical raw flux. Not asserted global reaction rate or arithmetic law. Physical prediction: compare equal-energy directional crossing launches and local exits for independently calibrated bath couplings and frequencies. Test exact linear prediction against nonlinear autonomous trajectories at delta decreasing, fixed local exit radius, uncoupled, flat, power and random controls. Record recrossing and time censoring, conservation and refinement. No zeta inputs.
RESUME HERE: execute flux-launch simulation and exact prediction, then integrate audited I110 only.

## Executed result (local container Python, NumPy/SciPy)
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact microcanonical directional crossing intensity and linear saddle exit sign, pending independent manager audit. Nonlinear exit data finite only.

Proof details: the Hessian has inertia (one negative, m positive) by congruence under Q->Q+a u. Negative eigenvector components relative to its positive u component are b_j=-w_j² a_j/(w_j²+lambda²). Substitution gives the displayed root equation, whose left side strictly increases from zero to infinity. The growing amplitude is proportional to the initial projection of velocity plus lambda times position. In flux-ball coordinates its normalized sign is sqrt(1-|z|²)+c z_1 after an orthogonal rotation, c²=lambda^-2-1; conditional on z_perp, z_1 is uniform on [-sqrt(1-|z_perp|²),sqrt(1-|z_perp|²)]. A negative sign requires z_1<-lambda sqrt(1-|z_perp|²), giving the exact probability. If c=0 the sign is positive almost surely. Linear stable oscillations are bounded and the decaying component vanishes, so for almost every launch the eventual sign and the first exit sign agree for all sufficiently large scaled radii. For nonlinear trajectories use the order delta->0 at fixed scaled radius L, then L->infinity for the linear prediction; no fixed-radius nonlinear asymptotic claimed. Finite-time scaled nonlinear flow converges locally to linear flow by smoothness; transferring an exit statement requires transverse first exit. The quantity 2P_forward-1 is a signed local fate statistic, not a global rate or a guarantee of no later recrossing. Raw crossing intensity J counts all positive crossings, including repeated ones; it is an invariant ensemble mean per dimensionless time, not a claim about time averages. At H0=2 the point q=pi forces p=Q=P=0 and the equilibrium cannot be crossed. Physical time unit sqrt(I/U); lambda multiplied by sqrt(U/I), J likewise. No prime/zeta inputs.

Historical recovery: targeted 23 Nov–1 Dec conversation search returned 30 Nov finite prime-wave group-delay/spreading and 1 Dec golden-tunnel interference discussions, not a reciprocal saddle flux derivation. A later Dec 4 I74 record reported uncoupled saddle passage logarithmic clocks; distinct observable here is directional microcanonical flux versus bath-dependent local recrossing. Earlier raw transcripts/certificates remain incomplete. Literature check identifies conventional Grote–Hynes reactive-frequency equation, e.g. https://link.springer.com/article/10.1140/epje/s10189-025-00488-1 Appendix D; here memory kernel sum w_j² a_j² cos(w_j t) reproduces that root. No novelty claim.

Initial experiment fixed physical radius .08, dt=.005 and delta=1e-4,1e-6,1e-8; uncoupled runs all exited positive, but relative excess-energy errors .000206215,.0201378,2.01356 failed preset .1 tolerance at smallest delta. Stopped. Cancellation of large kinetic and potential terms relative to tiny excess energy makes this fixed-radius test unsuitable at chosen dt. Revised *observable* to scaled radius L sqrt(2delta), L=12; tighter .02 energy-error criterion, same other assertions. This is not a successful fixed-radius refinement. Twelve nonlinear flux-launch ensembles (4096 shared random initial points each) and two half-step refinements. For each profile, lambda, exact forward probability, observed fraction at every delta, median exit times at delta 1e-4/1e-6/1e-8:
uncoupled 1,1,1,4.09/4.09/4.09;
flat .786151377757,.893075688879,.8935546875,5.22/5.22/5.22;
power .748371299217,.874185649608,.879150390625,5.615/5.62/5.62;
random .770044427985,.885022213992,.884521484375,5.37/5.37/5.37.
Zero censored exits or disagreements with individually predicted linear growing sign across all twelve revised ensembles. Maximum sampled excess-energy relative error .00091383858; half-step flat/random .00012825160/.00012595970, zero changed exit signs and median times. All revised assertions passed. Shared launch points across profiles and deltas not independent replications; finite sampled exit radius and time, no rare-event or stationary crossing-count validation, no full nonlinear asymptotic theorem, lab or CI. Selected couplings and profiles, no fitted arithmetic parameters. Equal raw flux does not imply equal local forward fate; already conventional barrier physics. No independent arithmetic spectrum.

Replay of revised experiment (initial fixed-radius failure reproduced by replacing radius assignment with .08 and energy assertion threshold with .1):
~~~python
import numpy as np
from scipy.optimize import brentq
N=4096;m=4;T=30
rng=np.random.default_rng(111); z=rng.normal(size=(N,2*m));z*= (rng.random(N)**(1/(2*m))/np.linalg.norm(z,axis=1))[:,None];s=np.sqrt(1-np.sum(z*z,axis=1))
profiles={'uncoupled':(np.ones(m),np.zeros(m)), 'flat':(np.ones(m),np.ones(m)/np.sqrt(m)), 'power':(np.sqrt(np.arange(1,m+1)),np.ones(m)/np.sqrt(m)), 'random':(np.random.default_rng(211).uniform(.7,1.8,m),np.ones(m)/np.sqrt(m))}
def run(kind,d,dt,L=12):
 radius=L*np.sqrt(2*d)
 w,a=profiles[kind];lam=brentq(lambda l:l*l*(1+np.sum(w*w*a*a/(w*w+l*l)))-1,.01,1.01);b=-w*w*a/(w*w+lam*lam)
 predict=s+np.sum(b*(z[:,m:]+lam*z[:,:m]/w),axis=1)>0
 u=np.zeros(N);p=np.sqrt(2*d)*s;Q=np.sqrt(2*d)*z[:,:m]/w;P=np.sqrt(2*d)*z[:,m:];out=np.zeros(N,dtype=int);times=np.full(N,np.nan)
 def f(u,Q):
  B=w*w*(Q+a*np.sin(u[:,None]));return np.sin(u)-np.cos(u)*np.sum(a*B,axis=1),-B
 def energy(u,p,Q,P):return p*p/2-2*np.sin(u/2)**2+np.sum(P*P+w*w*(Q+a*np.sin(u[:,None]))**2,axis=1)/2
 F,G=f(u,Q);err=0
 for j in range(round(T/dt)):
  ix=np.flatnonzero(out==0)
  if not len(ix):break
  p[ix]+=dt*F[ix]/2;P[ix]+=dt*G[ix]/2;u[ix]+=dt*p[ix];Q[ix]+=dt*P[ix];F[ix],G[ix]=f(u[ix],Q[ix]);p[ix]+=dt*F[ix]/2;P[ix]+=dt*G[ix]/2
  hit=ix[abs(u[ix])>=radius];out[hit]=np.sign(u[hit]).astype(int);times[hit]=(j+1)*dt
  if j%100==0 or len(hit):err=max(err,np.max(abs(energy(u[ix],p[ix],Q[ix],P[ix])-d))/d)
 ok=out!=0; mismatch=np.mean((out[ok]>0)!=predict[ok]);return lam,predict.mean(),np.mean(out>0),np.mean(~ok),mismatch,np.nanmedian(times),err,out,times
if __name__=='__main__':
 out={}
 for kind in profiles:
  for d in [1e-4,1e-6,1e-8]:
   a=run(kind,d,.005);out[kind,d]=a;print(kind,d,a[:7],flush=True)
   assert abs(a[1]-(1+a[0])/2)<.025 and a[3]<.005 and a[4]<.015 and a[6]<.02
 for kind in ['flat','random']:
  d=1e-6;a=out[kind,d];b=run(kind,d,.0025);print('ref',kind,b[:7], 'out diff',np.mean(a[7]!=b[7]),'median diff',abs(a[5]-b[5]),flush=True)
  assert np.mean(a[7]!=b[7])<.003 and abs(a[5]-b[5])<.02
 print('ALL CHECKS PASSED')
~~~
RESUME HERE: manager audit of directional shell flux, growing-mode sign, limit order and distinction from global rate. Retire near-saddle sweeps as candidate arithmetic selector absent new observable; next distinct possibility autonomous repeated crossings with independently measured return-map entropy and comparison to generic integrable/chaotic controls, only if not already covered. P1/G1 OPEN. No notification.
