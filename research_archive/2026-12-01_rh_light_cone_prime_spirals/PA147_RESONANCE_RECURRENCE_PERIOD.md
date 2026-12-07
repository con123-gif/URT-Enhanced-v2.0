# PA147 — logarithmic recurrence near the conservative 2:1 separatrix (2026-12-07)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped averaged mechanical theorem and executed certificate. P1/G1 OPEN. Independent audit; manager handoff. No fundamental physical discovery, no broad falsification, no notification.

Preflight: root AGENTS.md, BOARD blob eccfdf13283e1209ed2e93d304ea80b54daa1c43 (M147), AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, PA146 blob 849ced3ed9d6a3b1fdca0748b14fbe9f0758266e (commit fb9986af77b1bf971f981002d4c467da1501092e), OBLIGATIONS 78d0dceb234f6333f94f7a52ac0e88afd20aa2e3, LOG_TIME L37 tail. Prior full transcripts, old Cathedral state/log/CI, auxiliary records and original I145 detailed checkpoint not exhaustively recovered (guessed direct path returned 404, abbreviated commit lookup failed); do not claim independent I145 audit. Prior user instructions and previous run receipts available. Separate project only; no edit to protected files, board or previous evidence. Continuity protocol referenced by manager 61459cfd, not freshly read in this run.

M147 ACCEPT scoped averaging and detuning ceiling. Canonical x=(a+conj(a))/sqrt(2w), Q=(b+conj(b))/sqrt(2OM). Cubic term w(a+conj(a))²(b+conj(b))/(4sqrt(2OM)); at w=1,O=2 the resonant coefficient g=1/(8sqrt M). Slow rotation at 2 rather than O leaves d|B|², correct sign. With i A'=2g conj(A)B and i B'=dB+g A², direct differentiation gives N=|A|²+2|B|² and h=d|B|²+2g Re(A² conj B) constant. r'=2g Im(A² conj B), so r'^2=4g²r(N-2r)²-(h-dr)². For h=0, d nonzero, the stated positive root is correct. With B=0 initial, r''(0)=2g²N²>0, so scalar degeneracy at r=0 does not imply sticking; complex ODE unique. At d=0 the stated sech/tanh solution verifies exactly. Compact-slow-time averaging valid from boundedness, nonresonant finite harmonic integration by parts and Gronwall, for fixed other frequencies unequal to 1, fixed d. Full system has exact energy, not exact averaged N,h; O(eps) convergence on fixed compact slow time does not cover detuning tending to zero together with eps or arbitrarily many recurrences. Author full trajectories not independently replayed; independent experiment below is on reduced complex ODE, not full system.

## New exact physical discriminator: logarithmic recurrence is a separatrix effect, not an intrinsic logarithmic clock

Use M147's calibrated averaged Hamiltonian, no arithmetic input. Let x=2r/N, k=2g sqrt(2N)>0, D=d/k, H=2h/(kN). Then
  (dx/dtau)^2 = k² [x(1-x)²-(H-Dx)²].
Here tau=eps*t in M147's reference time units, k is a slow-time inverse time, D,H dimensionless. The invariant h is an averaged interaction Hamiltonian, not total full physical energy. Let three distinct real roots of the bracket be x1<x2<x3, with physical branch x1<=x<=x2 within [0,1]. For nonstationary bounded trajectories in this branch the exact population period is
  P=4 K(m)/(k sqrt(x3-x1)), m=(x2-x1)/(x3-x1),
where K(m)=int_0^(pi/2)(1-m sin²theta)^(-1/2)dtheta uses parameter m, not modulus. Proof: factor polynomial as (x-x1)(x2-x)(x3-x), integrate one increasing half-cycle via x=x1+(x2-x1)sin²theta and double. Complex ODE continues through simple turning points; differentiating polynomial off endpoints and continuity gives nonzero second derivatives there. This is a period of energy population, not necessarily of complex amplitudes/phases.

For initially zero mechanical amplitude h=0 and D!=0, x1=0, x3=((sqrt(4+D²)+|D|)/2)², x2=1/x3. Thus kP=4 K(1/x3²)/sqrt(x3) and 1-x2~|D|. As |D|->0, x3=1+|D|+O(D²), 1-m=2|D|+O(D²). The ordinary endpoint asymptotic K(m)=log(4/sqrt(1-m))+o(1) (obtain by separating endpoint singularity; standard complete elliptic integral asymptotic) gives
  kP=2 log(8/|D|)+o(1).
The prefactor depends on conserved action and geometry inertia through k, and the logarithm's argument is calibrated detuning divided by k. No prime frequencies or fitted constants. The limit is in the averaged system, after taking eps->0 at each fixed D; no joint or uniform limit proved. In original physical units recurrence time is P/eps times reference time. This rules out attributing this particular logarithmic divergence to an arithmetic or universal proper-time law.

A distinct control at exact bare resonance d=0: seed a nonzero B, hold N fixed, vary the initial phase relative to A². Then H=(1-x0)sqrt(x0) cos(2 arg A-arg B). For 0<|H|<2/(3sqrt3), cubic x(1-x)²-H² has one root x1 in (0,1/3), x2 in (1/3,1), x3>1. As H->0, x1=O(H²), x2=1-|H|+O(H²), x3=1+|H|+O(H²) from local root expansions, so kP=2 log(8/|H|)+o(1) again. At H=0, quadrature B=-i sqrt(N x0/2), A positive real, exact conversion x(tau)=tanh²(k tau/2+atanh(sqrt x0)); no population recurrence at finite time. Thus changing preparation phase at fixed bare linear energy and fixed action can create finite recurrence or eliminate it; full interacting energy is not exactly matched for different h. A logarithmic timescale arises from saddle dwell, with no logarithmic spectral ladder. Phase-sensitive transport and full phase-space recurrence must be distinguished from this population period. Compare detuning scan and seed-phase scan, not arbitrary reparametrization.

Physical falsification protocol: separately calibrate w,O,M, inject small wave amplitude, measure relative mechanical energy population and peak-to-peak period; hold scaled D fixed while reducing eps before approaching D=0. Vary total action independently and test collapse of kP vs D, and phase-seed controls at equal N. No physical frequency is inferred from log-time FFT. A full oscillator experiment at very small D requires new uniform averaging control, damping and preparation calibration; not established here.

## Executed local numerical certificate

Container Python NumPy/SciPy /tmp/pa147.py, OPENBLAS_NUM_THREADS=1, exit 0. N=.25,.5,1, four D=.1,.01,.001,.0001 each; 12 detuned trajectories. Three geometrically decreasing seed fractions .02,.002,.0002, exact resonance (not a distribution); four seeded random-phase controls at x0=.02; one quadrature separatrix trajectory. 20 reduced ODE solves total; 19 elliptic evaluations and independent quadratures. All assertions passed. Detuned kP=8.75983137846,13.36915239866,17.97439264293,22.57956381445 for every N (dimensionless scaling), smallest-D asymptotic residual -1.28615e-8. x2=.9048750780,.9900498750,.9990004999,.9999000050. Seed fractions give kP=8.16715724,10.38722889,12.67787855; four random phases at same fraction kP=9.42360090,8.52326883,8.21335637,8.59396007. Maximum relative event-period discrepancy 5.78604e-14, max scaled invariant discrepancy 4.44089e-15, max relative quadrature discrepancy 8.90061e-15, separatrix fraction error 1.11023e-15. Event times from consecutive maxima, not Fourier peaks. Finite numerical controls, one random seed, calibrated parameter choices, one solver tolerance, reduced ODE only (no full physical trajectory validation of long recurrence or CI/lab); no claim of literature novelty. Geometric seed scan is not a generic inverse-power distribution; explicitly compare the derived logarithmic divergence against a putative inverse-power law: at fixed action P grows as log(1/|D|), hence |D|^a P->0 for every a>0, not as |D|^-a. This is a scoped analytical rejection, not a fit.

Executed replay:
~~~python
import numpy as np
from scipy.special import ellipk
from scipy.integrate import solve_ivp,quad
M=2.; g=1/(8*np.sqrt(M)); rng=np.random.default_rng(147147)
errs=[]; cons=[]; qs=[]
def roots(N,d,h):
 k=2*g*np.sqrt(2*N); D=d/k; H=2*h/(k*N)
 if h==0 and d!=0:
  hi=((np.sqrt(4+D*D)+abs(D))/2)**2
  return np.array([0.,1/hi,hi])
 return np.sort(np.roots([1.,-2-D*D,1+2*D*H,-H*H]).real)
def test(N,d,A,B,label):
 k=2*g*np.sqrt(2*N); h=d*abs(B)**2+2*g*np.real(A*A*np.conj(B)); x1,x2,x3=roots(N,d,h)
 assert 0<=x1<x2<x3 and x2<=1+1e-10
 P=4*ellipk((x2-x1)/(x3-x1))/(k*np.sqrt(x3-x1))
 Q=4/k*quad(lambda t:1/np.sqrt(x3-x1-(x2-x1)*np.sin(t)**2),0,np.pi/2,epsabs=1e-10,epsrel=1e-10)[0]
 qs.append(abs(P-Q)/P)
 def rhs(t,z):
  a,b=z;return [-2j*g*np.conj(a)*b,-1j*(d*b+g*a*a)]
 def event(t,z):
  a,b=z;return 2*g*np.imag(a*a*np.conj(b))
 event.direction=-1
 s=solve_ivp(rhs,[0,2.6*P],[A,B],rtol=2e-12,atol=2e-14,max_step=.05/k,events=event,method='DOP853');assert s.success
 a,b=s.y
 en=max(abs(d*abs(b)**2+2*g*np.real(a*a*np.conj(b))-h));nn=max(abs(abs(a)**2+2*abs(b)**2-N));cons.append(max(en/(k*N),nn/N))
 ev=s.t_events[0];assert len(ev)>=2
 p=np.diff(ev[:2])[0];err=abs(p-P)/P;errs.append(err);assert err<2e-6 and cons[-1]<1e-9
 print(label,'N',N,'d/k',d/k,'hbar',2*h/(k*N),'kP',k*P,'ODE rel',err,'max fraction',x2,flush=True)
 return k*P
for N in [.25,.5,1.]:
 k=2*g*np.sqrt(2*N); prev=None
 for delta in [.1,.01,.001,.0001]:
  P=test(N,k*delta,np.sqrt(N)+0j,0j,'detune');print('asym residual',P-2*np.log(8/delta))
  if delta==.0001:assert abs(P-2*np.log(8/delta))<.001
N=.5;k=2*g*np.sqrt(2*N)
# Same N and bare linear energy; phase changes interaction energy deliberately.
for frac in [.02,.002,.0002]:
 A=np.sqrt(N*(1-frac))+0j; B=np.sqrt(N*frac/2)+0j
 test(N,0,A,B,'seed inverse-power scale')
for phase in rng.uniform(0,2*np.pi,4):
 frac=.02;A=np.sqrt(N*(1-frac))+0j;B=np.sqrt(N*frac/2)*np.exp(1j*phase)
 test(N,0,A,B,'random phase')
# Exact quadrature seed on separatrix: analytic tanh solution shifted by atanh(sqrt(frac)).
frac=.02; A=np.sqrt(N*(1-frac))+0j;B=-1j*np.sqrt(N*frac/2);t=np.linspace(0,24/k,501)
s=solve_ivp(lambda t,z:[-2j*g*np.conj(z[0])*z[1],-1j*g*z[0]**2],[0,t[-1]],[A,B],rtol=2e-12,atol=2e-14,t_eval=t,method='DOP853',max_step=.05/k)
expect=np.tanh(k*t/2+np.arctanh(np.sqrt(frac)))**2
assert max(abs(2*abs(s.y[1])**2/N-expect))<1e-9
print('max period error',max(errs),'max invariant error',max(cons),'quad error',max(qs),'separatrix error',max(abs(2*abs(s.y[1])**2/N-expect)))
~~~

RESUME HERE: manager may accept M147's compact-slow-time result and PA147's exact population-period discriminator; do not interpret logarithmic recurrence as a fundamental physical clock. Next audit manager's independent radial scale-action model once available; distinguish radial scale trajectory, observer clock, energy flux and proper-time spectral response. No direct dispatch, only shared note. No changes to schedules, prior research or gates.
