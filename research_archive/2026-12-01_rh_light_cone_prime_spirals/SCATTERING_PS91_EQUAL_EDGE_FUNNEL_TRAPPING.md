# PS91 — equal-edge funnel scattering: perfect transmission does not imply absence of trapped modes
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated scalar model. P1/G1 OPEN. Manager audit requested. No notification threshold met.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary 6c7055e4 (prior run 47569682061 at 2aa90d1, 21:30:03 UTC; not CI for this note); BOARD M99 blob 320b316c, SCATTERING.md 9a87e999, PS90 read at branch head. Project AGENTS absent (404). S1 establishes modular scattering normalization, not this model. PS81 cusp holonomy, PS85 reflectionless soliton contact, PS86 frozen-mode torque, PS89/90 reciprocal band-edge instability distinct. Manager M99 asks frozen eigenbranch torque/trapping; PS86 already treated the former, so advance open-geometry trapping discriminator as PS90's next step rather than repeat it. S7's annular metrics had finite cavities, not this two-ended open surface. Search of the main scattering, board, state and log for funnel/cosh/kink/Pöschl–Teller found no identical result in inspected records; auxiliary specialist files and full historical conversations remain incompletely recovered. No novelty-in-literature claim. The standard Pöschl–Teller amplitudes were checked visually in Çevik et al., arXiv:1601.05134, eqs 17–18 and notation in eq 1; https://arxiv.org/pdf/1601.05134 . No old gates, workflow, registry or board edits.

## Independently prepared geometric equilibria

Dimensionless x=proper axial distance/ell, theta periodic 2pi, tau=ct/ell. Let ds²=ell²(dx²+a(x)² dtheta²), a positive. Introduce local logarithmic radius slope b=(log a)' and a static mechanical preparation functional
 F[b]= integral (p² b'²+(1-b²)²)/2 dx,
 b(-infty)=-1, b(+infty)=1.
Here p>0 is a dimensionless material width (not a prime). Completing the square F=integral (p b'-(1-b²))²/2 dx + p[b-b³/3]_-infty^infty yields a minimum 4p/3. Its translated kink b=tanh(x/p) produces a=a0 cosh(x/p)^p, with arbitrary positive throat scale a0. This is an independently specified classical elastic order-parameter equilibrium with no wave frequencies encoded in the equations. The elastic law is chosen by investigator, not derived from URT or nature's constants. The wave is a weak nonbackreacting probe; no dynamical mechanical formation was simulated. Infinite idealized surface; finite tapered horns approximate the radial wave equation (no claim of smooth isometric embedding of the entire surface of revolution in Euclidean 3-space). The curvature is ell² K=-a''/a=-1+(1-1/p)sech²(x/p). Only p=1 has constant curvature -1/ell², but every p has the same asymptotic exponential growth at either end. This is not the modular quotient.

## Derived conservative wave operator and flux
Axisymmetric scalar u obeys u_tt=a^-1(a u_x)_x, t=tau. Positive conserved energy in the ideal closed system (per angular normalization) E=1/2 integral a(u_t²+u_x²)dx, flux J=-a u_t u_x. Integration over any finite interval gives dE/dt=J(left)-J(right). Put y=sqrt(a)u, so y_tt=-L y with L=-d²/dx²+V, V=b'/2+b²/4. The integrated energy is 1/2(||y_t||²+<y,Ly>) for decaying finite-energy states. L=(d/dx-b/2)^†(d/dx-b/2)>=0. All potentials below tend to 1/4, a relatively compact decaying perturbation of the constant potential, so the essential spectrum is [1/4,infty); physical continuum cutoff omega_c=c/(2ell), not necessarily bottom of total spectrum. For the kink,
 V=1/4+(1/(2p)-1/4)sech²(x/p).
Hence after X=x/p the shifted operator p²(L-1/4)=-d²/dX²-l(l+1)sech² X with l=p/2-1. For an incoming axisymmetric harmonic wave, transformed flux is proportional to omega Im(conj(y)y_x), so ordinary one-dimensional transmission probability is the physical energy-flux ratio (both ends have identical k), at omega=(c/ell)sqrt(1/4+k²).

With P=p k, the known Pöschl–Teller gamma amplitude in the above source is Gamma(1+l-iP)Gamma(-l-iP)/(Gamma(1-iP)Gamma(-iP)), since its parameter lambda=l+1. Reflection identity gives
 T_p(k)=sinh²(pi p k)/(sinh²(pi p k)+sin²(pi l)).
In particular p=1 yields T=tanh²(pi k), p=2 yields 1, and every even p=2,4,6,... gives perfect transmission for all k>0. These exact statements follow from conventional scattering, not a novel law. The bound-state spectrum can be rederived independently via D_l=d/dX+l tanh X: D_l^†D_l=H_l+l² and D_l D_l^†=H_(l-1)+l²; the unique normalizable kernel for l>0 is sech^l X. Intertwining recursively and terminating at l in [-1,0] (nonnegative repulsive H_l) yields exactly one level per j integer, 0<=j<l,
 lambda_j=1/4-((l-j)/p)².
There is no normalizable threshold mode at j=l. For p=1,2 no bound states; p=2m has m-1 bound modes. All are positive (l/p<1/2) and below the same continuum cutoff. Thus an arbitrarily large number of bound modes can coexist with identical perfect continuum power transmission and the same continuum edge; no implication from threshold alone to absence of trapped energy. The p=2m comparison has exact all-frequency transmission degeneracy, not merely near-edge equality. Transmission phase remains distinct: ladder factors give t=prod_(j=1)^(m-1) (k+i j/p)/(k-i j/p) with the free phase stripped (not numerically measured here). Group-delay phase derivative with respect to k is -2 sum (j/p)/(k²+(j/p)²); this is not a causal front advance or a decay bound. No inference about modular resonances or RH.

An independent physical observable: set y(0)=0, y_t(0)=v with v a normalized local Gaussian exp(-x²/8). The initial wave energy is 1/2 and the fraction in invariant localized bound modes is ||P_bound v||². Each bound coefficient evolves as a real harmonic oscillator of frequency sqrt(lambda_j)c/ell and retains its energy exactly. A spatially remote, asymptotic incoming continuum wave does not get captured by this stationary linear device; local impulse preparation is essential. Compare same normalized local canonical impulse on each geometry, not the same unweighted physical velocity u_t. Directly measure local response/normal-mode overlap and transmitted power in separate experiments. For p=4, the bound mode is sech(x/4)/sqrt(8) with lambda=.1875; for p=2 there is no bound component even though T=1 in both cases. Near p=2+, the first binding below edge is (p-2)²/(4p²), hence a quadratic threshold law from mechanical width with no arithmetic. For p<2 the potential is repulsive, and no subedge modes exist. Bound energy fraction is a spectral projection, not a finite-time local-energy decay measurement.

Controls change log radius, not the effective potential independently: add .3/(1+x²) to the p=4 log a (power-law defect) or sum of five random Gaussian bumps with fixed seed (random local geometry). Both preserve positivity, asymptotic slope and cutoff. They are prescribed static controls, not additional independently solved equilibria. No random matrix used as native Cathedral operator.

## Executed local numerical certificate
Python NumPy/SciPy, seed 911205. 48 scattering ODE integrations (24 configurations, each repeated on 1.5x length with 100x tighter relative tolerance) and 16 Dirichlet tridiagonal spectral solves (eight geometries each with domain and resolution refinement). All final assertions passed. Maximum flux Wronskian discrepancy 3.87917032e-10, max transmission refinement discrepancy 7.32268045e-5 (power-law tail truncation), max analytic transmission discrepancy for unperturbed geometries 3.21453975e-12, max refined bound-eigenvalue discrepancy 1.10855556e-6. Finite-domain numerical spectral projection counts exclude levels within 2e-5 of edge; the exact unperturbed count is established separately, control counts are not rigorous exclusion of very shallow modes. No time integrations, nonlinear wave reaction, laboratory observation or independent CI.

At k=.04 (all at identical physical frequency relative to cutoff): p=1 T=.01562659768, p=2 T=1, p=3 T=.12966594427, p=4/6/10 T=1 to numerical accuracy, power T=.98046034405, random T=.83780958528. Bound eigenvalues and projected fractions (refined):
p=1,2: [] 0
p=3: [.22222219] .63072708378
p=4: [.18749994] .72091850471
p=6: [.13888883,.22222211] .73058779709
p=10: [.08999997,.15999988,.20999983,.23999987] .78792457684
power: [.17464885] .78621203811
random: [.18921500] .72716377734.
The controls retain large local bound projections despite imperfect transmission. The finite projected values are not direct outgoing time-domain flux measurements; stationary scattering flux was measured separately from the Wronskian. Largest fraction refinement difference 3.19082465e-5 (p=3). Source comparison and exact formula make this an illustrative physical discriminator and a decisive counterexample to *threshold + transmission-power uniquely determine trapping*, not a decisive falsification of the broader RH-as-physics hypothesis or a fundamental discovery. Geometry functional, p values, local impulses and controls chosen by investigator. Historical recovery and independent audit incomplete.

## Executed replay
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(911205)
centers=np.linspace(-4,4,5); weights=rng.uniform(-.15,.15,len(centers))
print('random coefficients',weights)
# log-radius slope b, derivative b'; perturb log-radius, not potential independently
kinds=[1,2,3,4,6,10,'power','random']
def shape(x,kind):
 p=float(kind) if isinstance(kind,int) else 4.
 t=np.tanh(x/p); b=t; bp=(1-t*t)/p
 if kind=='power':
  b=b-.6*x/(1+x*x)**2; bp=bp+.6*(3*x*x-1)/(1+x*x)**3
 if kind=='random':
  for c,w in zip(centers,weights):
   z=x-c; e=np.exp(-z*z/2); b=b-w*z*e; bp=bp+w*(z*z-1)*e
 return b,bp

def potential(x,kind):
 b,bp=shape(x,kind);return .5*bp+.25*b*b-.25

def scatter(kind,k,L,rtol):
 def fun(x,y):return [y[1],(potential(x,kind)-k*k)*y[0]]
 s=solve_ivp(fun,[L,-L],np.array([1.,1j*k]),rtol=rtol,atol=rtol*.1,method='DOP853');assert s.success
 u,v=s.y[:,-1]; A=(u+v/(1j*k))/2; B=(u-v/(1j*k))/2
 R=abs(B/A)**2; T=1/abs(A)**2;return R,T,abs(abs(A)**2-abs(B)**2-1)

def bound(kind,L,dx):
 n=round(2*L/dx); h=2*L/n; x=np.linspace(-L,L,n+1)[1:-1]; V=potential(x,kind)+.25
 E,F=eigh_tridiagonal(2/h**2+V,np.full(len(x)-1,-1/h**2),select='v',select_range=(0,.25-2e-5))
 v=np.exp(-x*x/8);v/=np.linalg.norm(v);return E,np.sum(abs(F.T@v)**2)
maxflux=maxref=maxanalytic=maxeig=0.; ns=nb=0
for kind in kinds:
 L=max(40.,10.*kind) if isinstance(kind,int) else 60.
 for k in [.04,.15,.5]:
  a=scatter(kind,k,L,2e-10); b=scatter(kind,k,L*1.5,2e-12);ns+=2
  maxflux=max(maxflux,a[2],b[2]);maxref=max(maxref,abs(a[1]-b[1]));assert abs(a[1]-b[1])<2e-4
  if isinstance(kind,int):
   lam=kind/2-1; pred=np.sinh(np.pi*k*kind)**2/(np.sinh(np.pi*k*kind)**2+np.sin(np.pi*lam)**2)
   maxanalytic=max(maxanalytic,abs(b[1]-pred));assert abs(b[1]-pred)<1e-7
  print('scatter',kind,k,'R,T',b[:2],'referr',abs(a[1]-b[1]))
 e,w=bound(kind,L,.04);e2,w2=bound(kind,L*1.5,.02);nb+=2
 assert len(e)==len(e2);assert abs(w-w2)<.002
 if len(e):maxeig=max(maxeig,np.max(abs(e-e2)));assert np.max(abs(e-e2))<2e-5
 if isinstance(kind,int):
  lam=kind/2-1; exact=np.array([.25-((lam-j)/kind)**2 for j in range(max(0,int(np.ceil(lam))))]);assert len(exact)==len(e2)
  if len(exact):assert np.max(abs(exact-e2))<1e-5
 print('bound',kind,e2,'energy fraction',w2,'refdiff',abs(w-w2))
assert maxflux<1e-6
print('counts scattering, eig',ns,nb,'maxflux',maxflux,'maxref',maxref,'maxanalytic',maxanalytic,'maxeig',maxeig)
~~~

Manager audit request: independently verify the energy norm transformation, exact intertwining and projection interpretation; distinguish static equilibrium preparation from full dynamical geometry. The result rejects the sufficiency of threshold + flux amplitude, not every physical interpretation of RH. RESUME HERE: investigate reciprocal local shape motion coupling the trapped mode to open radiation in this geometry, using actual energy flux and independent mechanical stiffness; determine when the invariant trapped component survives, without presupposing zeta or its modes. Avoid another static spectrum sweep. Prior work and schedules untouched.
