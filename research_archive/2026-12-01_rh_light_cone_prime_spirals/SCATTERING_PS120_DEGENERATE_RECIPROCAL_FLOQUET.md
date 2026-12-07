# PS120 — finite-inertia instability window at a dark-mode eigenbranch contact
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the limiting two-oscillator Floquet model only. P1/G1 OPEN. Manager audit requested. Not a notification-level fundamental discovery.

Continuity: AGENTS.md read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI 44a61cf5 (PASS for unrelated 9e45f79), BOARD 3525a638 tail M131, SCATTERING 9a87e999, PS119 at 802cf2354270623664e060b4b77c169cd89689ad read. Recovered summaries: Dec 1 golden tunnel rotation not uniquely optimal; Dec 5 P-G84 transverse sideband instability and P-M92 amplitude-dependent resonance; Dec 6 P-M112 inertia-driven instability despite positive static curvature, X124 degenerate shape resonance. The new delta is the explicit g^(2/3) detuning/growth scale and oscillatory instability window for a free mechanical coordinate coupled to a dark-mode contact. Overlaps previous general instability results; no claim of literature novelty. Full historical transcripts, P-M112 derivation and raw old receipts not recovered. Separate RH mission supersedes native queue registration; no old files, board, workflows, gates or schedules changed.

## Model and exact conservation
PS119 established adiabatic fixed-action curvature a^2/D, singular at D=0 where a second branch hybridizes. Replace that singular approximation by an autonomous local two-mode normal form: mass-normalized real wave coordinates Q,q; mechanical x with unit inertia; carrier frequency and initial Q amplitude normalized to one. Let g>0 be the small dimensionless slope of the mass-normalized stiffness coupling, and w^2=1+2d g^(2/3)>0. Hamiltonian
H=(P^2+Q^2+p^2+w^2 q^2+v^2)/2 + g sin(x) Q q.
Here P=Q_t,p=q_t,v=x_t. Wave potential is positive for all x if g^2<w^2; the full H is conserved by Hamilton equations. Generalization with spectator modes q_j, w_j, b_j adds sum (p_j^2+w_j^2 q_j^2)/2 and Q sin(x) sum b_j q_j; positivity if sum b_j^2/w_j^2<1. Sin(x) is a bounded investigator-selected extension of the linear contact slope, not an exact geometry derivation. In physical units x is a dimensionless angle (or a displacement normalized by a geometric length), frequencies measured relative to carrier omega0, and the mass-normalized g includes initial carrier amplitude and mechanical inertia; physical growth rate omega0 times the dimensionless rate. No fitted numbers or arithmetic input.

Exact periodic dark orbit x=v=q=p=0, Q=cos t, P=-sin t. Transverse linearization:
x_tt=-g cos(t) q, q_tt+w^2 q=-g cos(t)x.
Carrier perturbation decouples at first order. A frozen x gives wave squared-frequency matrix [[1,g sin x],[g sin x,w^2]]. For nonzero w^2-1, the eigenvalue connected to the dark carrier is 1+g^2 x^2/(1-w^2)+O(x^4); at fixed wave action this predicts restoring curvature for d<0 and anti-restoring for d>0. It cannot describe the two-mode contact or rapid hybridization. Exact conserved total energy is compatible with transverse growth because the prepared carrier supplies energy.

## Singular perturbation: exact limiting monodromy
Set e=g^(2/3), slow time tau=e t, x_t=e y, q=g^(1/3)(u cos t+v_s sin t), q_t=g^(1/3)(-u sin t+v_s cos t) (v_s denotes quadrature, not mechanical velocity). The exact transformed transverse equations, with primes d/dtau, are
x'=y;
y'=-cos t (u cos t+v_s sin t);
u'=sin t [2d(u cos t+v_s sin t)+x cos t];
v_s'=-cos t [2d(u cos t+v_s sin t)+x cos t].
These follow from variation of constants; no rotating-wave assumption in the displayed equations. In physical time the transformed coefficient is e A(t), with A periodic of period 2pi, bounded at fixed d. Picard expansion of its fundamental matrix gives M=I+2pi e Abar+O(e^2); the coordinate change at t=2pi is identical to that at t=0, so Floquet multipliers are preserved. The averaged equations are x'=y, y'=-u/2, u'=d v_s, v_s'=-d u-x/2. The eigenvalues z of Abar satisfy exactly
z^4+d^2 z^2-d/4=0.
Consequently the dimensionless Floquet growth rate divided by e converges to max Re z (continuity of roots of (M-I)/(2pi e)); no uniform bound at coalescence is implied. For d>0 a positive real root exists. For -1<d<0 the discriminant d^4+d<0 and a complex quartet has nonzero real parts: an oscillatory instability on the nominally restoring adiabatic side. For d<-1 both z^2 are negative, so the leading growth vanishes; this is not on its own a proof of finite-g stability. At d=-1 roots coalesce, at d=0 all four leading roots vanish, so higher-order terms are required. In particular the exact degeneracy is not claimed stable. At d=-1/2 the positive real part is .3380483623634891; at d=+1/2 it is .5. The width in squared-frequency detuning is 2g^(2/3) on the negative side to leading order, and physical growth is of the same scaling. This removes the artificial infinite-curvature prediction and falsifies sufficiency of restoring fixed-action curvature within the model. The mechanism is not specifically hyperbolic, arithmetic or a consequence of RH.

Physical discriminator: mechanically free low-friction aperture coupled to two mass-normalized wave modes, one initially populated, other empty. Independently measure slope of stiffness mixing, carrier amplitude, inertia and bare detuning, then vary the latter across negative detunings. At fixed preparation and small coupling test whether a growing oscillatory mechanical envelope occurs on the restoring side and whether the negative-side transition collapses under detuning rescaling g^(2/3). Compare with a clamped aperture, other detuned modes, and far detuning. Measure carrier depletion, total energy accounting, growth before nonlinear saturation, and mechanical friction separately. Radiation, external restoring spring, aperture profile nonlinearity and imperfect dark preparation could change the predicted window; a full hyperbolic horn reduction at contact (including direct second derivatives, background branches and open cusp) is not yet established.

## Executed local certificate
Container Python/NumPy/SciPy /tmp/ps120.py, exit 0. 72 transverse monodromy integrations (four profiles, six detunings, three couplings), including uniform-spaced, power and seeded random off-resonant spectator frequencies, plus no-spectator control. Maximum symplectic defect 2.7713309425081434e-10; max absolute discrepancy in selected scaled growth at smallest g=0.000125 versus two-mode limiting formula 0.00037786879036572074. At d=-.5 the no-spectator scaled rates .34072105,.33870560,.33821200 converge to .33804836; at d=.5 .49999123,.49999947,.49999997 converge to .5. At d=-2 measured rates near zero; at d=0 scaled rates .08264419,.04131911,.02052473, so the actual growth is nonzero at tested g despite vanishing leading term. No analytic next-order coefficient claimed. At d=-1 numerical rates near zero, sensitive to degeneracy; no proof there. Spectator robustness empirical only. Twelve nonlinear autonomous trajectories run to about 18 slow-time units, starting with x=1e-6 and no side-mode population. Maximum relative energy discrepancy 1.747182554190374e-8. Scaled envelope fit on tau 5..14 at d=-.5: .33391.. .33394 across profiles; d=.5: .50157.. .50232; at d=-2 bounded over sampled duration. No negative fitted short-window slope interpreted as damping. All programmed assertions passed. Frequencies, g, initial conditions, and fit window investigator-selected, no interval certificate, full PDE or lab; one random profile, no ensemble inference. Numerical Floquet integrator and nonlinear integrator use same DOP853 library, not independent solvers. CI not run for this embedded script.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from numpy.polynomial.polynomial import polyroots
rng=np.random.default_rng(120)
profiles={'none':np.array([]),'uniform':np.array([1.7,2.4]),'power':np.arange(2.,4.)**.8,'random':rng.uniform(1.5,2.6,2)}
T=2*np.pi

def floquet(g,d,extra,rtol=2e-10):
 e=g**(2/3);w=np.r_[np.sqrt(1+2*d*e),extra];b=g*np.r_[1.,np.full(len(extra),.5)];n=len(w);N=2+2*n
 def rhs(t,z):
  Z=z.reshape(N,N);Y=np.zeros_like(Z);Y[0]=Z[1];Y[1]=-np.cos(t)*(b@Z[2:2+n]);Y[2:2+n]=Z[2+n:];Y[2+n:]=-w[:,None]**2*Z[2:2+n]-np.cos(t)*b[:,None]*Z[0];return Y.ravel()
 sol=solve_ivp(rhs,(0,T),np.eye(N).ravel(),rtol=rtol,atol=rtol*.01,method='DOP853');assert sol.success
 M=sol.y[:,-1].reshape(N,N);lam=eigvals(M);rate=np.log(abs(lam))/T
 J=np.zeros((N,N));J[0,1]=1;J[1,0]=-1;J[2:2+n,2+n:]=np.eye(n);J[2+n:,2:2+n]=-np.eye(n)
 defect=np.max(abs(M.T@J@M-J));assert defect<1e-7
 return max(rate),lam,defect

def prediction(d):
 return max(polyroots([-d/4,0,d*d,0,1]).real)

maxsym=0;errors=[];counts=0
for name,ex in profiles.items():
 for d in [-2.,-1.,-.5,0.,.5,2.]:
  vals=[]
  for g in [.008,.001,.000125]:
   rate,lam,sym=floquet(g,d,ex);maxsym=max(maxsym,sym);counts+=1;vals.append(rate/g**(2/3))
  print(name,'d',d,'prediction',prediction(d),'scaled growth',vals)
  if d in [-.5,.5,2.]:
   err=abs(vals[-1]-prediction(d));errors.append(err);assert err<.015
  if d==-2:assert abs(vals[-1])<1e-6
  if d==0:assert vals[-1]<.15
print('floquet cases',counts,'max symplectic defect',maxsym,'max selected limiting rate absolute discrepancy',max(errors))
for name,ex in profiles.items():
 for d in [-2.,-.5,.5]:
  g=.001;e=g**(2/3);w=np.r_[np.sqrt(1+2*d*e),ex];b=g*np.r_[1.,np.full(len(ex),.5)];n=len(w);assert np.sum(b*b/(w*w))<1
  def f(t,y):
   x,v,Q,P=y[:4];q=y[4:4+n];p=y[4+n:];return np.r_[v,-np.cos(x)*Q*(b@q),P,-Q-np.sin(x)*(b@q),p,-w*w*q-b*np.sin(x)*Q]
  y0=np.r_[1e-6,0.,1.,0.,np.zeros(2*n)]
  ts=np.arange(0,round(18/(e*T))+1)*T
  sol=solve_ivp(f,(0,ts[-1]),y0,t_eval=ts,method='DOP853',rtol=2e-10,atol=2e-12);assert sol.success
  x,v,Q,P=sol.y[:4];q=sol.y[4:4+n];p=sol.y[4+n:];E=(v*v+Q*Q+P*P+np.sum(p*p+(w[:,None]*q)**2,axis=0))/2+Q*np.sin(x)*(b@q)
  err=np.max(abs(E-E[0]))/E[0];assert err<1e-6
  z=np.sqrt(x*x+(v/e)**2+(q[0]**2+p[0]**2)/g**(2/3));tau=e*ts
  mask=(tau>5)&(tau<14);fit=np.polyfit(tau[mask],np.log(z[mask]),1)[0]
  print('nonlinear',name,d,'fit',fit,'pred',prediction(d),'max x',max(abs(x)),'energy rel',err)
  if d==.5:assert abs(fit-prediction(d))<.04
  if d==-.5:assert abs(fit-prediction(d))<.12
  if d==-2:assert max(z)<1e-5
~~~

Manager audit: verify scaled quadrature signs, Picard expansion, discriminant, comparison with P-M112 and P-G84, and distinction between local normal form and actual aperture geometry. RESUME HERE: derive normalized slope and direct mechanical curvature from PS119's exact finite-lead eigenfunctions at D=0; test if positive direct curvature or open leakage removes the singular detuning window. No additional generic oscillator sweeps absent that geometric derivation. No notification-level discovery. Existing schedules unchanged.
