# PA31 — 2026-12-03 — local Maxwell closure obstruction for the harmonic holonomy probe

Preflight: root AGENTS (8db0201d), continuity (61459cfd), BOARD M31 (54756110), PA30 (d52d3543), OBLIGATIONS (315b8d8a), PRIME_GEOMETRY (b603d328), AUDIT.md (e667c91f) read. Recovered conversation summaries confirm the previous cone/echo/golden-tunnel results, PA27 flux covariance obstruction and P-G17 Gauss constraint on a different collective model. No exact earlier collar backreaction result found. Full November transcripts, all separate specialist notes and Cathedral CI not recovered. Dedicated physics lane; no old gates, workflows, schedules or manager board edits.

## M31 independent audit

With scalar Dirichlet boundary and f>0 smooth, multiplication by sqrt(f) maps the weighted radial Hilbert space unitarily to ordinary dr, and gives the stated potential P'/2+P²/4. The dx form is co-closed because its metric dual has only an x-component independent of x; it is tangent at radial boundaries. A=2k/f² is bounded and preserves H^1_0 and H²∩H^1_0. Hence the spectral moment is a genuine quadratic-form identity, with no divergent sum or illegal integration by parts. For the ground state, the moment vanishes iff A constant (positivity of v_0), i.e. k=0 or f constant. The finite edge identity follows for any real symmetric tridiagonal operator with negative off-diagonal entries by applying its ground eigenequation; the coefficient in the general case is minus that off-diagonal entry. This extends the central-difference formula to the conservative finite-volume discretization below.

In a single complex Fourier sector write two real canonical oscillators q_1,q_2 per radial index, with complex field normalization 1/sqrt(2). The perturbation Q=1/2 sum_c q_c^T B q_c has amplitudes B_ii sqrt(2)/(4w_i) for each same-index same-copy final state, B_ij/(2sqrt(w_i w_j)) for each distinct-index same-copy state. Adding orthogonal final-state probabilities gives M31 weights B_ii²/(4w_i²) and B_ij²/(2w_iw_j). In charge basis the same-copy sum becomes a neutral particle-antiparticle combination; the angular sector label n refers to the field Fourier coefficient, not two particles both carrying canonical angular momentum n. Do not double the result by independently counting the real-copy and charge-basis final states. For a full complex field, n and -n are distinct Fourier coefficients (unlike a real field); the antiparticle created by the n coefficient has opposite canonical angular momentum. This is global charge neutrality, not vanishing local current. Audit accepts M31's external probe and moment, not autonomous Maxwell truncation or fully gauge-constrained quantum vacuum states.

## New scoped falsification: harmonic gauge coordinate is not a closed local Maxwell sector even at exactly zero charge density

Take the same fixed metric ds²=-dt²+dr²+f(r)² dx², x periodic 2pi, dimensionless units as M31. Classical Abelian scalar-Maxwell Lagrangian with unit scalar charge, positive gauge coupling g, mass mu>0. Use D=partial+iA, scalar Phi=exp(in x) q(r,t), real q, A=a(r,t) dx, A_t=A_r=0. Dirichlet q at ±R, Neumann a_r=0 at ±R (no radial flux of energy). This is an invariant ansatz of the classical equations: charge density and radial current vanish pointwise, and the only nonzero current is azimuthal and independent of x. In particular Gauss law is exactly satisfied, since the electric field is purely azimuthal with no x dependence. Integrate out x (divide the energy by 2pi). The positive conserved energy is

H=∫[ f(q_t²+q_r²+mu² q²)+(n+a)² q²/f +(a_t²+a_r²)/(2g² f)]dr.

The field equations from the action (kinetic minus potential) are

q_tt=f^-1 (f q_r)_r-[mu²+(n+a)²/f²]q,
a_tt=f(a_r/f)_r-2g²(n+a)q².

The factor 2 arises from the complex scalar normalization here; using canonical real copies gives the same physical source after rescaling. Differentiating H and integrating by parts gives dH/dt=[2f q_t q_r+a_t a_r/(g² f)] at endpoints =0. The scalar and gauge work terms cancel exactly. The metric is fixed, not a gravitational solution. Time unit ell/c and energy unit hbar*c/ell as before; g and q are dimensionless in this normalization.

Set a(r,0)=alpha constant, a_t=0, q(r,0)=a nonzero real Dirichlet ground profile of the scalar operator at k=n+alpha, q_t=0. Initial magnetic field vanishes, but the local Maxwell acceleration is

a_tt(r,0)=-2g² k q(r,0)².

For k≠0 it cannot be spatially constant: q² vanishes at both boundaries and is positive in the interior. Hence no nontrivial scalar ground-profile excitation of this type can evolve in the purely harmonic gauge coordinate. This holds even with identically zero charge density, and even on the ordinary flat cylinder for which M31's external interradial pair matrix elements vanish. A prescribed spatially uniform driven a(t) requires an external spatial current to cancel the nonconstant part; a single collective actuator equation cannot enforce the local Maxwell equation. This counterexample is to a *classical self-consistent harmonic truncation*, not to M31's external probe or to a quantum vacuum with a separately specified renormalized current.

Define harmonic projection P in gauge kinetic inner product ∫dr/f, i.e. P v=(∫v/f)/(∫1/f), constant. The dimensionless observable for k≠0 is

F = ||(1-P) a_tt(0)||² / ||a_tt(0)||²
  = 1-(∫q²/f)² / [(∫1/f)(∫q⁴/f)].

Strict Cauchy-Schwarz gives 0<F<1. It is independent of scalar amplitude and g (at fixed profile); dependence on k and mass is through the profile. By short-time Taylor expansion or differentiability in the gauge kinetic norm, the fraction of electric-field energy outside the harmonic component tends to F as t↓0. Both electric energies vanish as t²; this is a ratio, not finite energy production at t=0. In the flat Dirichlet cylinder q=C cos(pi r/(2R)), hence F=1-(1/2)²/(3/8)=1/3, exactly. At k=0 with this real amplitude ansatz, a remains fixed and no electric field is generated; F is then undefined, not zero by continuity. The code uses zero only as a bookkeeping sentinel and tests the entire gauge field exactly zero. With no external work energy is exchanged, not created. Weak coupling reduces absolute acceleration as g² but does not remove its nonharmonic fraction at initial time.

This provides a concrete reciprocal-field discriminator: prepare a neutral standing scalar amplitude in a flux-biased finite cylindrical waveguide or a classical gauge-field simulator; release the local gauge degrees of freedom with calibrated boundary conditions and measure radial electric field profiles at early times. At flat f the nonharmonic energy fraction approaches 1/3 and the leading spatial pattern is a constant plus cos(pi r/R). Compare unbiased k=0, vary scalar amplitude and coupling, use flat annulus, hyperbolic collar and generic profiles. The preparation is a coherent classical configuration, not an actual quantum pair vacuum; electromagnetic boundary implementation, time resolution and detection calibration remain open. No zeta amplitudes, primes or golden constants encoded. Ordinary flat geometry already produces the effect, so this cannot identify an arithmetic geometry.

## Executed independent certificate (local Python/SciPy, exit 0; no CI/lab claim)

Finite-volume conservative semidiscretization, nodes including endpoints, trapezoidal kinetic masses w*f and w/(g²*f), edge stiffness f_mid/h and 1/(g²*f_mid*h), fixed scalar endpoints and free gauge endpoints. Discrete Hamiltonian exactly conserved by the semidiscrete equations; time integration numerically checked. 20 profiles at 100/200 intervals (flat, hyperbolic, two flat annuli, four power-law, twelve seeded random); 40 independent spectral/edge comparisons and fraction calculations. At N=200 fractions: flat .3333333333333199, hyper .3118510852326402, flat annulus slopes .35 and -.5: .3434168718151128 and .3565995723069238; four powers .3281417753407577, .32318222180582173, .31389646768722274, .29751630713515625. Random range .3137203371284608 to .3559589266454717. Max 100/200 refinement difference 2.3152067928577935e-5 (not rigorous continuum enclosure). 12 coupled integrations at N=48 with early t=.0005, final t=.6: max relative initial acceleration discrepancy 3.253496878095855e-7; max relative energy range 2.714581710963741e-12; early measured fraction agrees within 1e-4 with discrete initial prediction. Four unbiased controls give exactly zero gauge evolution. All final assertions passed. The flat analytical ratio and local closure obstruction are independent of finite numerics.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261203)
def profile(r,kind,p):
 if kind=='flat':return np.ones_like(r)
 if kind=='hyper':return np.cosh(r)
 if kind=='cone':return 1+p*r
 if kind=='power':return (1+r*r)**(p/2)
 a,b,c=p;return np.exp(a*(np.cos(r)-1)+b*np.sin(r)+c*(np.cos(2*r)-1))
def setup(N,kind,p,k=1.15,g=.7):
 r=np.linspace(-1,1,N+1);h=r[1]-r[0];f=profile(r,kind,p);fe=profile((r[1:]+r[:-1])/2,kind,p);w=np.ones(N+1)*h;w[[0,-1]]*=.5
 ms=w*f;ma=w/f/g**2;ks=fe/h;ka=1/(g*g*fe*h)
 diag=(ks[:-1]+ks[1:])/ms[1:-1]+1+k*k/f[1:-1]**2
 off=-ks[1:-1]/np.sqrt(ms[1:-2]*ms[2:-1]);lam,V=eigh_tridiagonal(diag,off);v=V[:,0];v*=np.sign(v[N//2-1]);psi=np.r_[0,v/np.sqrt(ms[1:-1]),0];A=2*k/f[1:-1]**2;b=V.T@(A*v)
 moment=np.dot(lam-lam[0],b*b);edge=np.sum(-off*np.diff(A)**2*v[:-1]*v[1:]);assert abs(moment-edge)<1e-9
 a2=-2*g*g*k*psi**2;mean=np.dot(ma,a2)/sum(ma);res=a2-mean;frac=np.dot(ma,res**2)/np.dot(ma,a2**2) if k else 0.
 if k and kind=='flat':assert abs(frac-1/3)<1e-12
 if k:assert frac>0
 def edgeforce(q,c):
  x=c*np.diff(q);return np.r_[x[0],np.diff(x),-x[-1]]
 def rhs(t,z):
  q,v,a,b=z.reshape(4,N+1);qacc=edgeforce(q,ks)/ms-(1+(k+a)**2/f**2)*q;qacc[[0,-1]]=0
  aacc=edgeforce(a,ka)/ma-2*g*g*(k+a)*q*q
  return np.r_[v,qacc,b,aacc]
 def energy(z):
  q,v,a,b=z.reshape(4,N+1,-1)
  return np.sum(ms[:,None]*(v*v+(1+(k+a)**2/f[:,None]**2)*q*q),axis=0)+np.sum(ks[:,None]*np.diff(q,axis=0)**2,axis=0)+.5*(np.sum(ma[:,None]*b*b,axis=0)+np.sum(ka[:,None]*np.diff(a,axis=0)**2,axis=0))
 z=np.r_[psi,np.zeros(3*(N+1))];return r,ma,a2,res,frac,moment,rhs,energy,z
cases=[('flat',0),('hyper',0),('cone',.35),('cone',-.5)]+[('power',p) for p in [.25,.5,1,2]]+[('random',tuple(rng.uniform(-.22,.22,3))) for _ in range(12)]
maxref=0
for kind,p in cases:
 a=setup(100,kind,p);b=setup(200,kind,p);maxref=max(maxref,abs(a[4]-b[4]));assert abs(a[4]-b[4])<1e-4
 print(kind,p,'nonharmonic fraction',b[4],'pair moment',b[5])
print('20 geometry controls max fraction refinement',maxref)
maxdrift=maxerr=0
for kind,p in cases[:8]+cases[8:12]:
 r,ma,a2,res,frac,mom,rhs,H,z=setup(48,kind,p);t=np.array([0,.0005,.001,.002,.02,.2,.6]);s=solve_ivp(rhs,[0,t[-1]],z,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853');assert s.success
 aa=s.y[2*len(r):3*len(r),1];est=2*aa/t[1]**2;err=np.linalg.norm(est-a2)/np.linalg.norm(a2);en=H(s.y);drift=np.ptp(en)/en[0];maxdrift=max(maxdrift,drift);maxerr=max(maxerr,err);assert err<1e-4 and drift<1e-7
 vel=s.y[3*len(r):,1];rr=vel-np.dot(ma,vel)/sum(ma);fr=np.dot(ma,rr**2)/np.dot(ma,vel**2);assert abs(fr-frac)<1e-4
 print('evolution',kind,'acceleration error',err,'energy drift',drift,'electric fraction',fr)
print('12 coupled integrations',maxerr,maxdrift)
for kind,p in cases[:4]:
 r,ma,a2,res,frac,mom,rhs,H,z=setup(32,kind,p,k=0);s=solve_ivp(rhs,[0,.6],z,rtol=1e-10,atol=1e-12);assert s.success;assert np.max(abs(s.y[2*len(r):]))==0
print('4 zero-bias exact controls')
~~~

## PG scope audit (analytic only, no duplicate array simulation)

For the continuum energy with mixed spatial derivative squared, omega=K|k_x k_y| with K having units length²/time; group velocity component K|k_y| is unbounded. Finite lattice nearest-plaquette dispersion has omega=4K/h² |sin(k_x h/2)sin(k_y h/2)|, group velocity components bounded by 2K/h at fixed h, not uniformly as h→0. Bounded group velocity is not strict compact-support propagation in continuous-time lattice ODEs. With fixed-end L=N+1, the normalized product frequency (2L/pi)^2 sin(pi m/(2L))sin(pi n/(2L)) differs downward from mn by at most mn*pi²(m²+n²)/(24L²), using sin x/x≥1-x²/6. This is a sufficient rounding bound only in the tested low-band region, not exact finite-lattice product degeneracy or a fundamental causal law. PG31 periodic row/column momentum conservation applies to periodic mixed-derivative energy; fixed Dirichlet edges break the global shifts. No new proof of prime-selective nonlinear transfer or independently executed PG trajectory.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for M31 external sum rule and classical local Maxwell counterexample. Manager handoff: do not promote harmonic holonomy to a closed gauge coordinate solely from global neutrality; even flat external dark channels have nonharmonic classical backreaction. Distinguish quantum renormalized local current, which was not calculated. No broad falsification of RH-as-physics or new fundamental law, no literature-priority claim, no notification. P1/G1 OPEN. RESUME HERE: retire generic gauge probe as arithmetic selector; audit manager's next independently calibrated dilation/propagation observable for local conservation and finite-speed assumptions, without duplicating its simulation. Previous research unchanged.
