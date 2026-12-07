# PCE135 — passive flared waveguides: identical cutoff and transmission power, distinct trapped modes

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal wave equation theorem and executed numerical checks. P1/G1 OPEN. Manager audit requested through this lane-owned record. No routine notification. This pivots away from the pendulum continuation series PCE125–134.

Preflight: AGENTS.md a45bff80, docs/RESEARCH_STATE.md opening, research log and protocol openings, continuity protocol, CONE_ENERGY.md opening, PCE134_SECTION_MULTIPLIER_COLLISIONS.md 7a19fe35, BOARD.md 48863250 (M141 tail and horn/impedance/reflectionless searches). Prior M83–85 passive lines, M98 equal acoustic speed and unequal spectral moments, I113 layered acoustic transfer, I135 source pole versus threshold, M140 pulse transit are related but distinct. M141 manager owns marked winding statistics; no overlap with this horn model. Native CI summary read at 15:45:10 UTC, run 47853621703 PASS for c254a19, not this certificate. Auxiliary files/full historical conversations not exhaustively retrieved. Literature background for the ordinary Webster equation: https://pmc.ncbi.nlm.nih.gov/articles/PMC3316681/ (lossless plane-wave model). No literature novelty claimed for Darboux/Pöschl–Teller solutions. No native Cathedral gates or workflows changed.

## Exact conservative physical model

Let x be axial position divided by length ell, tau=ct/ell, c constant wave speed. A positive smooth area profile S=S0 y(x)^2 defines the ideal lossless 1D Webster velocity-potential equation S phi_tau,tau=(S phi_x)_x. The conserved dimensionless energy (up to a positive dimensional prefactor) is E=1/2 int S(phi_tau²+phi_x²) dx, flux -S phi_tau phi_x. For compact-support data the continuity equation and finite propagation imply conservation. Its finite-energy extension follows by the energy norm. For harmonic fields use psi=y phi and L=-d²/dx²+y''/y; then psi_tau,tau+L psi=0. On compact test functions, <psi,L psi>=int |psi'-(y'/y)psi|², nonnegative. Smooth bounded potentials below give self-adjoint operators on H²(R). This exact transformation preserves the spatial mass norm and integrated energy; physical velocity potential is psi/y, not psi. The dimensional angular frequency is (c/ell) sqrt(eigenvalue). This is an ideal 1D wave law, not an exact full 3D acoustics solution.

Fix a>0. Baseline y0=cosh(ax); alternative y_b=a cosh(ax)-b tanh(bx)sinh(ax), 0<b<a. Both positive (y_b >= (a-b)cosh(ax)); overall area can be renormalized to match far-field prefactors, without changing operator. Both flares have d log S/dx -> ±2a as x->±infinity. The baseline L0=-d²+a². Define D=d/dx+b tanh(bx), D*= -d/dx+b tanh(bx). DD*=-d²+b²; D*D=-d²+b²-2b² sech²(bx). Hence L_b=D*D+a²-b², and L_b D*=D* L0. Since y_b=-D* sinh(ax) and L0 sinh(ax)=0, L_b y_b=0, so the proposed positive area produces exactly V_b=y_b''/y_b=a²-2b² sech²(bx). No prime lengths or zeta amplitudes.

L_b has exactly one L² bound eigenfunction proportional to sech(bx), eigenvalue a²-b²>0, as D annihilates it. If another L² eigenfunction existed, applying D would produce a nonzero L² eigenfunction of L0 (intertwining, H² regularity), impossible. Essential spectrum [a²,infinity) by bounded decaying perturbation; baseline has no bound state. Thus positive conserved energy and the SAME continuum cutoff omega_c=ca/ell do not exclude trapped modes. A pure bound preparation has no radiation to infinity and oscillates indefinitely at omega_b=(c/ell)sqrt(a²-b²). The ratio omega_b/omega_c varies continuously from 1 to 0. This is a physical counterexample to the proposed inference from gap/energy to unique or nontrapping dynamics, not a counterexample to RH.

For a right-traveling scattering wave at eigenvalue a²+k², k>0, apply D* to exp(ikx). Normalize at right, giving psi_R=exp(ikx)(ik-b tanh(bx))/(ik-b). At left it is pure right-going with amplitude (ik+b)/(ik-b); thus reflection r=0, transmission t=(k+ib)/(k-ib), |t|²=1. Flux proportional to k times amplitude squared in the transformed field, equal k on both sides. Baseline also r=0, t=1. Energy-only transmission measurements over the ENTIRE passband and the same cutoff cannot distinguish the presence of a trapped mode; phase-sensitive data can: arg t=2 arctan(b/k). The phase derivative with respect to dimensional angular frequency is -2b omega ell²/[c² k(k²+b²)]. This is relative to the free transformed-wave phase, not a causal signal-front speed or an absolute transit time.

The propagating potential amplitude far down either flare scales as S^(-1/2) exactly for fixed normalized traveling amplitude asymptotically. It is a flux normalization exponent in log area, not an RH neutrality condition, nor proof of any log-prime frequencies. The gap and trapped mode depend on independent geometric parameters. The profile is chosen using an exactly solvable conservative operator, not spontaneously selected by dynamics.

## Executed numerical certificate and physical discriminator

Container Python NumPy/SciPy, /tmp/pce135.py, exit 0. a=1, L=20, three analytic geometries b=0,.5,.8 and two same-asymptotic-flare controls: y=cosh(x) exp(g), g=.2/(1+x²)^2 (power-law localized perturbation) or g=sum_j c_j exp(-(x-z_j)^2/2), five centers from -4 to 4 and c_j uniform[-.15,.15] seed 135. All positive; same wave speed and cutoff. Two Dirichlet finite-difference eigensolves per geometry at dx=.04,.02 (10 solves), four lowest eigenvalues; five wavenumbers .2,.5,1,2,4 at two ODE tolerances (50 complex scattering integrations). All assertions passed. Fine-grid lowest squared frequencies: baseline 1.00616850; b=.5 .74999903 (exact .75); b=.8 .35999363 (exact .36); power .96105483; random .95541836. Finite interval eigenvalues are numerical checks, not proofs of infinite-domain spectral counts for controls. Max flux error 3.058e-12; max analytic-family complex transmission error 2.062e-8; max reflection amplitude 5.446e-9; max tolerance refinement difference 2.143e-9. At k=.2 power/random reflected power .49737847/.63660639; b=.5,.8 analytical transmission phases 2.38057988/2.65163533 radians measured numerically, baseline ~0. The finite cutoff truncation is especially visible in b=.5 scattering (exponentially small tails). Power control has slowly decaying tails, no domain refinement performed.

Physical prediction: independently calibrate length ell, material c, density, axial area and loss, and measure cutoff and power transmission in a narrow, effectively one-mode line with engineered impedance/area. Measure phase after subtracting propagation through the same baseline. Use internal localized excitation with overlap onto sech(bx) in normalized coordinate, then measure free ringdown (bound amplitude in the ideal infinite line). Expected trapped frequency ratios for b/a=.5,.8 are sqrt(.75)=.8660254 and .6. Compare the baseline and localized power/random controls, with common asymptotic flare. Ideal bound mode has no outgoing energy; finite lines can leak and boundaries create other resonances. A real exponentially flared 3D acoustic horn eventually violates the plane-wave approximation, so an engineered 1D variable-coefficient line or finite tapered approximation with controlled higher modes is needed. The current run solves stationary equations, not time-domain ringdown or laboratory data. No fitted constants, but geometries, dimensionless scales, grids and controls investigator-selected. No independent audit, fresh CI, exhaustive continuity or RH-specific physics claim.

## Replay (executed)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
A=1.; L=20.; rng=np.random.default_rng(135)
cs=rng.uniform(-.15,.15,5); zs=np.linspace(-4,4,5)
sech2=lambda x: 1/np.cosh(x)**2
def potential(x,kind):
 if kind=='flat':return np.ones_like(x)*A*A
 if isinstance(kind,float):return A*A-2*kind**2*sech2(kind*x)
 if kind=='power':
  g1=-.8*x/(1+x*x)**3; g2=-.8*(1-5*x*x)/(1+x*x)**4
 else:
  u=np.asarray(x)[...,None]-zs; e=np.exp(-u*u/2)
  g1=np.sum(-u*e*cs,axis=-1);g2=np.sum((u*u-1)*e*cs,axis=-1)
 return A*A+2*A*np.tanh(A*x)*g1+g1*g1+g2
def scatter(kind,k,tol):
 def f(x,z):return [z[1],(potential(x,kind)-A*A-k*k)*z[0]]
 s=solve_ivp(f,(L,-L),np.array([np.exp(1j*k*L),1j*k*np.exp(1j*k*L)]),rtol=tol,atol=tol*.1,method='DOP853',max_step=.3)
 assert s.success
 u,v=s.y[:,-1];inc=(u+v/(1j*k))*np.exp(1j*k*L)/2;ref=(u-v/(1j*k))*np.exp(-1j*k*L)/2
 return ref/inc,1/inc
kinds=['flat',.5,.8,'power','random']; ks=[.2,.5,1.,2.,4.]
maxflux=0.;maxT=0.; maxR=0.;maxref=0.
for kind in kinds:
 vals=[]
 for dx in [.04,.02]:
  x=np.linspace(-L,L,round(2*L/dx)+1)[1:-1]; V=potential(x,kind)
  e=eigh_tridiagonal(2/dx**2+V,np.full(x.size-1,-1/dx**2),select='i',select_range=(0,3),eigvals_only=True)
  vals.append(e)
 print('eigen',kind,vals[0],vals[1],flush=True)
 assert vals[1][0]>0
 if isinstance(kind,float):
  assert abs(vals[1][0]-(1-kind**2))<2e-5 and vals[1][1]>1
 if kind=='flat':assert vals[1][0]>1
 for k in ks:
  r,t=scatter(kind,k,2e-10);r2,t2=scatter(kind,k,2e-12)
  maxref=max(maxref,abs(r-r2),abs(t-t2)); flux=abs(abs(r2)**2+abs(t2)**2-1);maxflux=max(maxflux,flux)
  if isinstance(kind,float) or kind=='flat':
   b=kind if isinstance(kind,float) else 0.; target=(k+1j*b)/(k-1j*b)
   maxT=max(maxT,abs(t2-target));maxR=max(maxR,abs(r2))
  print('scatter',kind,k,'R2',abs(r2)**2,'Tphase',np.angle(t2),'fluxerr',flux,flush=True)
assert maxflux<1e-7 and maxT<1e-6 and maxR<1e-6 and maxref<1e-7
print('random coefficients',cs,'max flux defect',maxflux,'max transmission complex error',maxT,'max reflection amplitude',maxR,'max refinement',maxref)
~~~

RESUME HERE: Next test time-domain excitation and extraction of the discrete trapped component using a source with matched input energy but distinct spatial phase, including finite-line absorbing boundaries and convergence in line length. Determine whether logarithmic-coordinate normalization contributes any additional invariant beyond ordinary scattering data. Avoid repeating prior static spectral results or claiming a fundamental arithmetic mechanism. No user notification justified by this conventional counterexample.
