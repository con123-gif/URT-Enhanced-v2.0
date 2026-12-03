# PA30 — 2026-12-03 — nonlinear reopening of the symmetry-dark scalar pair channel

Preflight: root AGENTS.md, continuity protocol, latest BOARD P-M30, PA29, OBLIGATIONS I30 and AUDIT.md inspected. Prior PA29 relative regularization already audited, no claim of full apparatus subtraction. Full historical November transcripts and all separate specialist reports not recovered. Dedicated independent physics lane only; no edits to old queue, gates, schedules, protected workflows or manager board.

## Independent analytic audit of M30
Accepted for the uniform semiclassical gauge mode with neutral Gaussian complex scalar, fixed bias and externally calibrated inertia. For one real oscillator the ground state width obeys b''+w(theta)^2 b=w0^2/b^3. Two real degrees give energy (b'^2+w0^2/b^2+w(theta)^2 b²)/(2w0), as stated. Linearization b=1+sqrt(w0)Q gives Q''+4w0² Q=-(2k/sqrt(w0))x. The fixed-width quadratic x coefficient per complex mode is 1/w0, whereas after the square completion it is 1/w0-k²/w0³=mu²/w0³. Thus the stated renormalized static stiffness is the relaxed one, not the frozen-width curvature. The sum of relaxed curvatures is convergent but has mean 1/pi under holonomy period 2pi: integrate mu²/(mu²+k²)^(3/2) over the real line and divide by 2pi. Subtracting this constant gives the zero-mean periodic second derivative of the continuum-subtracted vacuum potential. The nonzero Fourier transform of sqrt(mu²+k²) is -2mu K1(mu|j|)/|j|, in the distributional sense away from j=0. This verifies the periodic Bessel stiffness and normalization; it does not authorize subtracting arbitrary frequency-dependent material terms.

Eliminating the scalar coordinate in the completed square gives the stated D(v). The dynamic correction terms are O(n^-3) on bounded frequency intervals away from poles, hence a tail O(N^-2), not uniform near arbitrarily high resonances. Strict decrease below first active pole and the inertia bound follow termwise; a dark scalar mode may lie below the gauge-visible root. The n=0 coupling vanishes exactly at theta=0 for even dispersion; the small-bias residue c0²=4theta²/sqrt(mu²+theta²) is correct for the matter contribution to inverse gauge susceptibility (not literally the residue of its reciprocal, the dressed gauge response). Physical units are hbar*c/L for energy and c/L for frequencies. No full local gauge quantization or nonlinear threshold inferred.

## New physical discriminator: the dark line is only linearly dark
At zero mean holonomy the n=0 mode of the native complex field obeys the exact linear-in-field equation q''+[mu²+theta(t)²]q=0 for each of its two real coordinates. An independently prescribed weak sinusoidal holonomy theta=A cos(Omega t) drives the scalar frequency at 2 Omega, with amplitude A²/2. This is an externally driven probe, not an autonomous closed-system instability prediction. The probe requires no zeta amplitudes, arithmetic spectrum or fitted constants. Assume mu>0, A/mu small. The Mathieu equation after u=Omega t is

q_uu+[1+delta+epsilon cos(2u)]q=0,
delta=(mu²+A²/2)/Omega²-1, epsilon=A²/(2 Omega²).

At delta=0, the exact mean-frequency tuning Omega²=mu²+A²/2 is derived from the coefficient (not fitted). In the rotating frame of the unperturbed oscillator, the first-order perturbation averaged over u in [0,pi] is the matrix with zero diagonal and offdiagonal -epsilon/4. This follows from averaging cos(2u)sin²u=-1/4, cos(2u)cos²u=1/4, cos(2u)sin u cos u=0. The monodromy in the rotating frame is I+pi times this matrix+O(epsilon²), by the convergent time-ordered expansion on a fixed period. The eigenvalues of the first-order matrix are distinct at nonzero epsilon. Therefore the amplitude Floquet exponent per physical dimensionless time is

g=A²/(8 Omega)+O(A⁴/Omega³).

With detuning delta=O(epsilon), the averaged offdiagonals become delta/2-epsilon/4 and -delta/2-epsilon/4, yielding first-order eigenvalues ±sqrt(epsilon²/16-delta²/4). For fixed ratios strictly interior to the leading instability tongue |delta|<epsilon/2, the real exponent has an O(epsilon² Omega) error; near the boundary the expansion is not uniform. For fixed ratios strictly outside, the real Hamiltonian monodromy has a complex conjugate pair of unit modulus at sufficiently small amplitude (determinant 1). Leading tongue width is |mu²+A²/2-Omega²|<A²/4, with higher-order corrections. In a quantized oscillator, a periodic drive in this tongue squeezes a Gaussian state; the classical growth exponent corresponds to an occupation envelope proportional to exp(2gt) at long time, not spontaneous energy creation. Exactly zero classical initial q,p remain zero.

This reopens the nominally dark lowest pair channel at drive frequency approximately mu, half its bare pair frequency 2mu, via a two-drive-quantum parametric process. It does not contradict M30's explicitly linear dark rule. An absolute forbidden-low-frequency interpretation is false. At fixed mu=1 and amplitude A=.02,.04,.08,.16, measured Floquet exponents are 4.999500068e-5, 1.999200442e-4, 7.987228257e-4, 3.179699655e-3, respectively. This offers an independent measurable discriminator: vary drive amplitude, resolve the quadratic growth exponent and shrinking tongue; compare off-resonance at equal amplitude. The actuator work satisfies dE/dt=theta theta' q² per real oscillator, directly from E=(p²+(mu²+theta²)q²)/2. With an autonomous gauge coordinate, this energy is exchanged with the gauge sector; depletion can stop the growth, and this result does not assert indefinitely growing closed-system dynamics. Dimensional rate is c*g/L.

The same leading effect occurs for positive even dispersion mu²+k²+eta k⁴+zeta k⁶, eta,zeta>=0; higher powers contribute O(A⁴) at fixed coefficients. Generic power controls therefore reject arithmetic specificity. This is standard parametric resonance derived here for the specified readout, not a literature-priority claim, laboratory observation, autonomous prime generator or new RH physical law.

## Executed certificate
Local container Python/SciPy, exit 0. 25 static periodic stiffness checks against independent subtracted native mode sums: maximum discrepancy 1.0316364186524485e-8, periodicity 6.661338147750939e-15. 16 native center and 32 detuned monodromies: maximum relative growth discrepancy 4.679395051554458e-6, maximum absolute detuned rate 1.6363681563060122e-13, maximum determinant error 2.5224267119483557e-13. 24 seeded random positive higher-power dispersions: maximum leading growth relative discrepancy .009615182896165697. Three independent time-domain work integrations: maximum relative residual 1.2002236811252505e-9. All final assertions passed. Finite numerical confirmation only, no rigorous floating-point enclosure or CI claim.

Reproduction (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import k1
from scipy.linalg import eigvals
from math import pi,sqrt
rng=np.random.default_rng(20261203)
static=0.; cov=0.
for m in [.2,.7,1.,2.,4.]:
 j=np.arange(1,2001,dtype=float)
 for th in [0.,.13,.7,1.5,3.]:
  K=2*m/pi*np.sum(j*k1(m*j)*np.cos(j*th))
  k=2*pi*np.arange(-2500,2501)+th
  B=np.sum(m*m/(m*m+k*k)**1.5)-1/pi
  static=max(static,abs(B-K))
  K2=2*m/pi*np.sum(j*k1(m*j)*np.cos(j*(th+2*pi)))
  cov=max(cov,abs(K2-K));assert abs(B-K)<1e-7 and abs(K2-K)<1e-12
print('static and periodic checks 25',static,cov)
def floquet(m,A,d=0.,eta=0.,zeta=0.):
 mean=m*m+A*A/2+3*eta*A**4/8+5*zeta*A**6/16
 O=sqrt(mean+d*A*A)
 def rhs(u,y):
  x=A*np.cos(u); f=(m*m+x*x+eta*x**4+zeta*x**6)/O**2
  return (np.array([[0.,1.],[-f,0.]])@y.reshape(2,2)).ravel()
 sol=solve_ivp(rhs,[0,pi],np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853'); assert sol.success
 M=sol.y[:,-1].reshape(2,2); det=abs(np.linalg.det(M)-1); assert det<2e-10
 vals=eigvals(M); g=O/pi*np.log(max(abs(vals)));return g,O,det
mx=0.;dm=0.;outside=0.
for m in [.4,1.,2.,4.]:
 for rel in [.02,.04,.08,.16]:
  A=m*rel; g,O,det=floquet(m,A); target=A*A/(8*O)
  mx=max(mx,abs(g/target-1));dm=max(dm,det);assert abs(g/target-1)<.001
  for d in [-1.,1.]:
   gg,_,det=floquet(m,A,d);outside=max(outside,abs(gg));dm=max(dm,det);assert abs(gg)<1e-10
  if m==1.:print('m,A,g,pred',m,A,g,target)
print('native centered 16 detuned 32 max relative error',mx,'outside rate',outside,'det error',dm)
ctrl=0.
for _ in range(24):
 m=float(rng.uniform(.5,3));A=.03*m;eta=float(rng.uniform(0,2));zeta=float(rng.uniform(0,2))
 g,O,_=floquet(m,A,eta=eta,zeta=zeta);target=A*A/(8*O);ctrl=max(ctrl,abs(g/target-1));assert abs(g/target-1)<.03
print('random positive even dispersion controls 24 max relative error',ctrl)
we=0.
for m in [.5,1.,2.]:
 A=.2*m;O=sqrt(m*m+A*A/2)
 def rhs(t,y):
  x=A*np.cos(O*t);xp=-A*O*np.sin(O*t);q,p,W=y
  return [p,-(m*m+x*x)*q,x*xp*q*q]
 T=80*pi/O
 sol=solve_ivp(rhs,[0,T],[1.,0.,0.],rtol=1e-10,atol=1e-12,method='DOP853',t_eval=np.linspace(0,T,2001));assert sol.success
 q,p,W=sol.y;E=.5*(p*p+(m*m+(A*np.cos(O*sol.t))**2)*q*q)
 err=max(abs(E-E[0]-W))/E[0];we=max(we,err);assert err<1e-7
print('energy-work runs 3 max relative residual',we)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped M30 audit and weak externally driven instability. Manager handoff: preserve the distinction between dark linear susceptibility and nonlinear pair excitation; correct residue terminology if necessary. No substantial fundamental physical discovery or decisive falsification of P1. No notification. RESUME HERE: audit next manager nonflat pair-transition sum rule, particularly covariant derivative domains and physical charge constraint; do not duplicate the manager's implementation. Previous research unchanged.
