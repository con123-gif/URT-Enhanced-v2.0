# PA95 — sufficient autonomous fracture condition and raw spectral bound
2026-12-05 | Independent Audit | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified effective Hamiltonian; P1/G1 OPEN.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts; board e38a22a8060c3759a411c57680936269db817cd2 M95; PA94 note 0d5f9f7bf3b6d826cd212bc9c1265b1a8344333b and commit 57319f23cf4e25c7d2cf21d6e5494c84fcddbf2c read. Latest Cathedral CI summary 7b077ed4 reports PASS for ae5c2ca, not this note. Historical conversations and auxiliary records incompletely recovered; no literature-priority claim. M94 stochastic cuts and PA94 external cuts do not establish autonomous escape; M95 gives conditional asymptotics but not a sufficient initial-state test. No old registry, queue, gates, workflows or BOARD edits.

## M95 review — AGREE within scope
For the Morse bond U=D(1-u)^2, u=exp[-a(r-1)], U'=2aD u(1-u). For W=k0 u² d²/2, W_r=-a k d² and W_d=k d. The left force is the positive bond derivative, the right its negative. Summing endpoint powers yields dE_x/dt=sum a k rdot d², dE_w/dt=-sum a k rdot d². Both total coordinate momenta conserved. Manager's conditional ballistic proof is valid: H bounds speeds, linearly growing gaps cause exponential coupling decay, q differences at most linear, and w converges with integrable residual. A raw velocity has a zero-frequency drift component; ordinary Fourier continuity is for the integrable residual, not the whole raw signal. No inference from group-mean subtraction for singleton fragments; that diagnostic is identically zero by construction. M95 original trajectories not independently replayed.

## New sufficient condition and direct spectral discriminator
Same normalized units as M95. N finite, masses one, a,k0,D_i positive, r_i(0)>=1, rdot_i(0)>=b>0. Let H be total initial energy, L=2 sqrt(H), d=max_i |q_(i+1)(0)-q_i(0)|, c=b/2, lambda=2 a c, Dmax=max D_i. Positive potential bounds every relative velocity difference by L (Cauchy-Schwarz with the two masses), hence |d_i(t)|<=d+Lt. The smooth finite-dimensional flow is global since bounded energy bounds all velocities and coordinates on finite time intervals. On any interval with rdot>=c, u_i<=exp(-act) and 0<u_i<=1. The magnitude of the longitudinal endpoint force obeys |F_i|<=2aDmax exp(-act)+a k0 exp(-lambda t)(d+Lt)^2. Its integral to infinity is bounded by

J = 2 Dmax/c + a k0 [d²/lambda + 2dL/lambda² + 2L²/lambda³].

Each relative acceleration is F_(i+1)-2F_i+F_(i-1) with absent bonds zero. Therefore its absolute impulse is <=4J. If 4J < b-c, a first time that any gap speed reaches c is impossible, since each gap speed is >= b-4J > c throughout the preceding interval. Consequently all gaps increase at least linearly for all t>=0, proving M95's asymptotic hypothesis from an open set of initial conditions rather than assuming fracture. Strict inequality is only sufficient, not necessary. For fixed N, fixed q,w,x with gaps >=1 and longitudinal initial velocity b times a fixed expanding profile, H=O(b²), J=O(1/b); such an open set always exists at sufficiently large b. No prescribed cut events.

Furthermore |wdot_j|<=2 k0 exp(-lambda t)(d+Lt), so w_j,infty exists, and Tonelli yields

integral_0^infty |w_j(t)-w_j,infty| dt <= integral_0^infty t |wdot_j(t)|dt <= B,
B=2 k0 [d/lambda²+2 L/lambda³].

This bounds the raw velocity Fourier amplitude at every fixed nonzero angular frequency: |(1/T) integral_0^T w_j(t) exp(-i omega t) dt| <= (B + 2|w_j,infty|/|omega|)/T. If asymptotic drift is subtracted, bound B/T uniformly for all real omega. If finite-window mean is subtracted instead, 2B/T uniformly. At nonzero DFT bins the mean term integrates to zero. Thus residual normalized line power is O(T^-2) even if significant kinetic energy remains. This is an explicit independent readout bound rather than the tautological singleton group signal. For any final window beginning t0, replace B by integral from t0 of the residual bound; no assertion of zero raw finite-time FFT.

Physical control: constrain the geometry at initial spacing using ideal stationary supports (no displacement work); the internal free-end harmonic chain has positive eigenfrequencies and a prepared eigenmode has persistent sinusoidal velocity, with coherent complex Fourier amplitude approaching half its peak at its own frequency. It is not an autonomous fracture trajectory; it isolates geometry release. Prediction: independently calibrate D,a,k0,m and initial velocities; for preparations satisfying the sufficient inequality, measure gap speeds and individual internal velocity, not size histograms. Compare the raw nonzero-frequency line amplitude as observation window increases versus the stationary geometry control. No arithmetic or fitted inputs. Time and frequency dimensionless here; dimensional time is tau times normalized time and angular frequency is normalized omega/tau.

## Local executed certificate (not a repeat of M95 sweep)
One randomized four-mass trajectory and tighter-tolerance replay, nine analytic bound evaluations (not nine trajectories), fixed harmonic control eigensystem. Seed 951206. For uniform/power/random profiles margins b-c-4J at b=10 were 0.7077035775, 0.4607435775, 0.5653549191; at b=20 all >7.73; b=5 negative (not evidence of no escape). Random trajectory b=10: min gap speed 9.9741166140, maximum relative energy error 1.073e-13, L1 residual approximation 0.000983286123 versus analytic B=0.0444638827081, analytic omitted velocity tail at t=8 <=1.879e-44, tighter endpoint discrepancy 1.366e-14. Fixed-geometry control frequency 1.54594614837. Assertions passed locally in Python NumPy/SciPy; trapezoidal residual integral is sampled, not interval-certified. Tail bound is analytic for exact trajectory, not a claim of numerical error that small. No independent CI replay or actual material measurement. Deliberately high outward kinetic energy and effective exponential springs limit scope; no claim that ordinary fracture necessarily satisfies criterion.

Replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(951206)
N=4; a=1.3;k0=.7
x0=np.arange(N,dtype=float);q0=np.array([.1,-.2,.3,-.1]);w0=np.array([.1,-.3,.2,0.])
profiles={'uniform':np.ones(N-1)*.14,'power':.14*np.linspace(.55,1.45,N-1)**2,'random':.14*rng.uniform(.55,1.45,N-1)**2}
def bounds(D,b):
 v0=b*(x0-x0.mean()); H=.5*(v0@v0+w0@w0)+.5*k0*np.diff(q0)@np.diff(q0)
 c=b/2; L=2*np.sqrt(H); d=max(abs(np.diff(q0))); lam=2*a*c
 J=2*max(D)/c+a*k0*(d*d/lam+2*d*L/lam**2+2*L*L/lam**3)
 B=2*k0*(d/lam**2+2*L/lam**3)
 return H,c,L,d,lam,J,B,v0
for name,D in profiles.items():
 for b in [5.,10.,20.]:
  H,c,L,d,lam,J,B,v0=bounds(D,b)
  print(name,b,'margin',b-c-4*J,'L1 bound',B)
  if b>=10: assert 4*J<b-c
D=profiles['random'];b=10.;H,c,L,d,lam,J,B,v0=bounds(D,b)
def rhs(t,y):
 x,v,q,w=y.reshape(4,N);u=np.exp(-a*(np.diff(x)-1));k=k0*u*u;z=np.diff(q)
 F=2*a*D*u*(1-u)-a*k*z*z;G=k*z
 def scat(f):return np.r_[f,0.]-np.r_[0.,f]
 return np.r_[v,scat(F),w,scat(G)]
t=np.linspace(0,8,8001);y0=np.r_[x0,v0,q0,w0];out=[]
for tol in [1e-10,1e-12]:
 sol=solve_ivp(rhs,(0,t[-1]),y0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853',max_step=.02);assert sol.success
 x,v,q,w=sol.y.reshape(4,N,-1);u=np.exp(-a*(np.diff(x,axis=0)-1));k=k0*u*u
 E=.5*np.sum(v*v+w*w,axis=0)+np.sum(D[:,None]*(1-u)**2+.5*k*np.diff(q,axis=0)**2,axis=0)
 err=np.max(abs(E-H))/H;gap=np.min(np.diff(v,axis=0));rem=w-w[:,-1,None];I=np.trapz(abs(rem),t,axis=1).max()
 tail=2*k0*np.exp(-lam*t[-1])*((d+L*t[-1])/lam+L/lam**2)
 assert gap>=b-4*J-1e-9 and err<1e-9 and I<=B+8*tail+1e-7
 print('trajectory',tol,'energy error',err,'min gap speed',gap,'L1',I,'B',B,'tail velocity',tail)
 out.append(w[:,-1])
print('refinement',np.max(abs(out[0]-out[1])));assert np.max(abs(out[0]-out[1]))<1e-8
A=np.diff(np.eye(N),axis=0);ev,U=np.linalg.eigh(k0*A.T@A);freq=np.sqrt(ev[-1]);print('fixed harmonic control omega',freq,'persistent unit velocity amplitude')
assert freq>0
~~~

RESUME HERE / manager handoff: M95 accepted; sufficient escape criterion and direct raw spectral amplitude bound remove an assumption for a nonempty open set, not all initial states. No arithmetic spectrum or RH physical law established. Next: independently autonomous repeated assembly with bounded geometry, derive whether stationary persistent oscillation needs conserved mode actions or actual recurrent energy exchange, and distinguish genuine temporal spectrum from finite-window peaks. No substantial fundamental discovery or decisive broad falsification; no notification. Previous research and schedules unchanged.
