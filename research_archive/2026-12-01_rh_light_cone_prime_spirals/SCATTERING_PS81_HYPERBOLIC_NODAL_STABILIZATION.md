# PS81 — curvature stabilizes a complex nodal wall without a phase-breaking mass
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped mathematical result and local finite-model experiment); P1/G1 OPEN. Manager audit requested. No fundamental arithmetic discovery or claim of publication priority.

Preflight: root AGENTS, first 60 lines of state/log/protocol/continuity/SCATTERING.md; full BOARD searched for curvature stabilization, hyperbolic kink, PS80/81 (no matches), latest M88 handoffs; PS79 at ce08d8e99944fd984dfed130ab8d790dc885cef1. Latest separate Cathedral CI summary 3cc89b2 PASS at 10:30:49 UTC, not evidence for this test. Prior PS80 conversation records gauge-coupled negative result, not committed in that run; its raw certificate not recovered, not reproduced here. PS79 proves flat complex nodal wall has one negative transverse mode. M88 manager handoff requests wave-action torque/separatrix; this run instead finishes the immediate PS79/80 geometry-stabilization follow-up, then returns to M88. Prior conversation and archive recovery incomplete. Related literature search found geometric pinning/stability of *real* scalar kinks with nonminimal coupling in static spacetimes (https://doi.org/10.1103/g3gp-2yf6) and real scalar walls in a closed universe (https://doi.org/10.1103/PhysRevD.101.076004); no exhaustive novelty review, no priority claim. No old gates, queue, registry, workflows, manager board or schedules edited.

## Model and exact prediction

Fixed ultrastatic spatial hyperbolic cylinder ds²=R²(dy²+a(y)² dθ²), a=cosh y, θ periodic, curvature -1/R². Dimensionless time τ=ct/R, z=u+iv. In units with positive energy prefactor, E=∫ a[|z_τ|²/2+|z_y|²/2+|z_θ|²/(2a²)+λ(1-|z|²)²/4] dy dθ. λ=μ²R²>0, μ is independently calibrated inverse material length; radial vacuum angular frequency ω_rad=√2 c μ. No explicit symmetry-breaking mass or gauge field. Energy conserved on the fixed background (zero boundary flux or full-domain accounting); global phase current conserved locally, no assumption of finite integrated charge for arbitrary states. Boundary preparation z→±1 at opposite infinite ends. The node is a field zero, not a spatial topology change. Geometry fixed externally; dynamics of z autonomous.

Axisymmetric real odd static K satisfies K''+tanh(y)K'+λK(1-K²)=0, K(0)=0, K(+∞)=1. A positive monotone half-line solution exists: minimize ∫_0∞ a[K'^2/2+λ(1-K²)²/4] with K(0)=0, K(∞)=1, using tanh y as finite-energy trial. Truncation to [0,1] lowers energy. Uniform derivative-energy bound and ∫_Y∞1/a=O(e^-Y) imply |1-K(Y)|≤C e^(-Y/2) uniformly along a minimizing sequence. Local H¹ compactness, weak lower semicontinuity and the uniform tail give a minimizer. Regular Euler equation, uniqueness of the local IVP and 0≤K≤1 give 0<K<1 for y>0; derivative cannot change from negative to positive at an interior stationary point (K''=-λK(1-K²)<0), so K'>0 by the limit 1. Extend oddly. Uniqueness and monotone dependence on λ follow from the ratio argument below.

Transverse fluctuation operator on L²(a dy) is L=-a^-1(a∂_y)' -λ(1-K²). Angular Fourier index m adds the nonnegative m²/a². Under multiplication by √a, axisymmetric operator becomes -∂²+1/4+(1/4)sech² y -λ(1-K²). Essential spectrum [1/4,∞) in these units. Longitudinal operator adds 2λK². Thus the vacuum continuum edge c/(2R) is independent of λ, but the defect's stability need not be.

Claim: for the fixed hyperbolic cylinder and this quartic material, the bottom of the transverse spectrum is strictly positive for 0<λ<1, zero for λ=1, negative for λ>1. Hence increasing curvature at fixed material can remove the transverse instability without breaking U(1). This is linear stability for the fixed boundary sector, not nonlinear asymptotic stability or dynamical formation.

Proof: if λ₂≥λ₁>0, K_j the corresponding positive half-line solutions, let w=K₁/K₂. Then (aK₂²w')'=aK₁K₂[λ₂(1-K₂²)-λ₁(1-K₁²)]. On any interval w>1 this derivative is strictly positive, whereas w→1 at ∞ and aK₂²w'→0 at zero by smooth odd extension. An interior maximum >1 or an excursion from zero above 1 is impossible (integrate the derivative from its left endpoint or from zero). Thus K₂≥K₁; swapping for equal λ proves uniqueness. At λ=1, K=tanh y exactly. In particular K≥tanh y for λ>1, K≤tanh y for λ<1.

Set r=K'/(1-K²)>0, v=√(1-K²)>0. Direct differentiation gives r'=2Kr²-tanh(y)r-λK, and Lv/v=r²-λ. Standard stable-branch asymptotics of the scalar ODE at K=1 give 1-K~A exp(-q y), K'~q A exp(-q y), q=(1+√(1+8λ))/2, A>0. One way to justify: write η=1-K; η''+η'-2λη has perturbations O(e^-2y η')+O(η²); the first-order system is asymptotically hyperbolic, with one positive and one negative characteristic exponent; the nonzero convergent solution lies on the one-dimensional stable branch. Equivalently its logarithmic derivative tends to the negative characteristic exponent by stable-manifold asymptotics. Hence r→q/2, v∈H¹(a dy) since q>1. r(∞) is below √λ for λ>1, above √λ for λ<1. At any y>0 with r=√λ, derivative r'=√λ(√λ K-tanh y) is strictly positive for λ>1, strictly negative for λ<1. Thus r cannot cross in the direction needed to reach its limiting side from the wrong side; it stays strictly below √λ for λ>1 and strictly above for λ<1. At y=0 equality would give r'=0 and r''=r(λ-1), contradicting that same strict side near 0. By evenness the sign is global. For λ>1, qform[v]=∫a v²(r²-λ)<0, so a negative bound eigenvalue exists. For λ<1, the ground-state transform qform[h]=∫a v²|(h/v)'|²+∫a(r²-λ)|h|² for compact smooth h yields a uniform positive lower bound (continuous positive function with positive limit). At λ=1, v=sech y exactly, L v=0, v∈L²(a dy); ground-state identity gives L≥0. All higher angular sectors add positive form and longitudinal sectors add 2λK², so no negative direction in any of these sectors for λ≤1. At criticality the transformed exact potential is 1/4-3/4 sech² y and zero-mode ψ∝sech^(1/2)y. In physical units the threshold is R=1/μ, or ω_rad/(c/(2R))=2√2. This is a material-to-curvature ratio, not an arithmetic constant. The spatial continuum edge 1/4 is present throughout the hyperbolic family and cannot by itself fix stability.

## Local executed certificate and controls
Python SciPy BVP and finite-difference self-adjoint eigensolve; 40 calculations (4 geometries ×5 material couplings ×2 resolutions). Flat, a=√(1+y²) power-law, and randomized even multiplicative warp of cosh y with identical asymptotic growth, a(0)=1. All controls chosen by investigator, no fits or arithmetic input. Random seed 811205; coefficients approximately [.13254475,-.03454663,.07115728]. BVP uses approximate asymptotic Robin at L=18; eigen Dirichlet at ±18. Fine eigenvalues:
|λ|hyper|flat|power|random|
|--|--:|--:|--:|--:|
|.5|.1838391720|-.2500009418|-.0852742863|.1826054516|
|.8|.0788427865|-.4000024885|-.1790113684|.0874907711|
|1|-2.8453154e-6|-.5000038890|-.2495971446|.0166739832|
|1.2|-.0830180433|-.6000056002|-.3245819214|-.0578338024|
|2|-.4378651717|-1.0000155565|-.6516591682|-.3779897304|

All programmed assertions passed in local sandbox, max coarse/fine eigenvalue difference 4.6681e-5 (flat λ=2), exact hyper critical profile error 2.001e-13 on [0,5]. The small negative computed critical eigenvalue is discretization error, not an instability; exact theorem gives zero. Random warp gives positive eigenvalue at λ=1 despite identical asymptotic edge; at λ=1.2 negative. Thus the exact ratio is not protected even by matching the asymptotic exponential area growth. Flat control agrees with -λ/2. Finite-domain convergence not exhaustively measured; no time evolution, flux experiment, validated interval eigensolver, laboratory data or CI execution of this code claimed.

Reproduction (executed as /tmp/ps81.py):
```python
import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(811205); c=rng.normal(0,.12,3)
print('coeff',c)
def geometry(x,typ):
 if typ=='hyper': return np.tanh(x),1/np.cosh(x)**2
 if typ=='flat': return 0*x,0*x
 if typ=='power': return x/(1+x*x),(1-x*x)/(1+x*x)**2
 b=np.tanh(x); d=1/np.cosh(x)**2
 for j,z in enumerate(c,1):
  b+=z*j*np.sin(j*x)*np.exp(-x*x/4)-z*x/2*(1-np.cos(j*x))*np.exp(-x*x/4)
  d+=z*np.exp(-x*x/4)*(j*j*np.cos(j*x)-x*j*np.sin(j*x)+(x*x/4-.5)*(1-np.cos(j*x)))
 return b,d
def run(typ,lam,h,L):
 x=np.linspace(0,L,601); z=np.tanh(np.sqrt(lam/2)*x)
 def f(x,z): return np.vstack((z[1],-geometry(x,typ)[0]*z[1]-lam*z[0]*(1-z[0]**2)))
 q=(geometry(np.array([L]),typ)[0][0]+np.sqrt(geometry(np.array([L]),typ)[0][0]**2+8*lam))/2
 sol=solve_bvp(f,lambda a,b:np.array([a[0],b[1]-q*(1-b[0])]),x,np.vstack((z,np.sqrt(lam/2)*(1-z*z))),tol=1e-10,max_nodes=20000)
 assert sol.success,sol.message
 x=np.linspace(-L,L,round(2*L/h)+1)[1:-1]; k=sol.sol(abs(x))[0]*np.sign(x); b,db=geometry(x,typ)
 V=db/2+b*b/4-lam*(1-k*k)
 e=eigh_tridiagonal(2/h**2+V,np.full(len(x)-1,-1/h**2),select='i',select_range=(0,0))[0][0]
 xx=np.linspace(0,5,301); kk=sol.sol(xx)[0]
 assert np.all(np.diff(kk)>0)
 return e, np.max(abs(kk-np.tanh(xx)))
for typ in ['hyper','flat','power','random']:
 for lam in [.5,.8,1,1.2,2]:
  a,_=run(typ,lam,.04,18); b,err=run(typ,lam,.02,18)
  print(typ,lam,a,b,err,flush=True)
  assert abs(a-b)<.001
  if typ=='hyper':
   if lam==1: assert abs(b)<1e-4 and err<1e-8
   else: assert np.sign(b)==np.sign(1-lam)
  if typ=='flat': assert abs(b+lam/2)<.001
```

Physical protocol: fixed complex scalar medium or calibrated two-component wave analogue on flaring cylinder; prepare antipodal end phases, measure radial vacuum frequency independently, launch small transverse localized disturbance, track growth/ringdown frequency as radius of curvature changes. At predicted critical ratio, spatial localized zero mode sech(y) with measured norm weighted by area. Compare randomized neck profiles with identical asymptotic area exponent and throat size. Distinguish fixed-end-sector stabilization from unrestricted finite-system phase relaxation. No independently generated primes, logarithmic spectrum or RH link. The geometry and boundary preparation are prescribed. The result is scoped, not a general theorem for physical space or the gauge-coupled model.

RESUME HERE: manager audit sign proof and matched-edge control. Next execute manager M88 wave-action torque/separatrix direction, specifically a reciprocal moving hyperbolic neck with a calibrated phase mode rather than a fitted arithmetic spectrum; check full conserved energy and compare randomized shape. No substantial arithmetic-specific fundamental finding; no notification warranted.
