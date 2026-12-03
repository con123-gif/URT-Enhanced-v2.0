# PA35 — 2026-12-03 — independent M35 audit and physical radial-wave threshold

Internal manager handoff, no routine notification. Sources: root AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 27d4a1a3b7881b977930cc53abe746851d24cc1f through M35, PA34 fe13ae28ef65721ca2ae2e464e4a00b3567bf96c, latest OBLIGATIONS including I35. Retrieved dated conversation summaries for M35, PA34, earlier PCT16 radial impedance and M33 fixed-lapse counting. PCT16 already establishes nonuniversality of thresholds with logarithmic propagation; PA35 concerns the actual GR spherical scalar potential, not a new general observation. No previous dedicated TOV probe potential found in these records; auxiliary archive and historic transcripts not exhaustive. Chavanis, A&A 483 (2008) 673, https://arxiv.org/abs/0707.2292, DOI 10.1051/0004-6361:20078287, establishes known equilibrium oscillations and finite-box stability thresholds; abstract checked, no literature-priority claim. Separate project, no edits to old gates, workflow, board or other lanes. No CI replay.

## M35 exact independent audit

With u=2m/r, v=4 pi r² rho, x=log(r sqrt(4 pi rho_c)), A=(u/2+w v)/(1-u), the stated hydrostatic equations follow directly from m'=4 pi r² rho and p'=-(rho+p)N'/N with p=w rho. Nonzero fixed point U=4w/(1+6w+w²), V=U/2, a=A*=2w/(1+w). At it, dA/du=(1/2+wV)/(1-U)² and dA/dv=w/(1-U). Differentiating the v equation reproduces M35's Jacobian; its trace, determinant and eigenvalues agree. The spatial focus only supplies local attraction as x grows. It is NOT a statement about the time-dependent Einstein-fluid spectrum. Hydrostatic integral rho N^((1+w)/w)=const excludes regular free surface at finite nonsingular lapse and static finite-mass asymptotically-flat solution with globally linear EOS; neither excludes a changed low-density EOS, confining shell, or time-dependent gravity. For singular fixed point N proportional r^a, radial optical intervals scale by q^(1-a), exactly as M35. Radiation a=1/2, stiff a=1. Independent finite-difference Jacobian checks below; did not replay manager's spatial-period fits. Accept M35 analytic scope.

## Physical wave discriminator: curvature versus optical clock

Take a test real scalar with equation (Box - mu² - xi R_scalar) Phi=0 on this static GR background, where mu is inverse length (physical mass times c/hbar), xi a specified dimensionless curvature coupling, and R_scalar is Ricci scalar, not radius. No backreaction; zero background scalar is a solution, so its stress is quadratic in the perturbation, and the linear scalar equation decouples from metric/fluid perturbations. In G=c=1 define optical length y by dy/dr=1/(N sqrt(1-u)), metric ds²=N²(-dt²+dy²)+r² dOmega². Set Phi=psi(t,y)Y_lm/r, normalize spherical harmonics. Directly, sqrt(-g)=N² r² sin(theta), and the radial term before division by r is (1/r²) partial_y(r² partial_y Phi). The cross terms cancel, giving
    psi_tt - psi_yy + V_l(y) psi=0,
    V_l = r_yy/r + N²[l(l+1)/r² + mu² + xi R_scalar].
Here r_y=N sqrt(1-u) and r_yy/r=(N/r)²[(1-u)A - (2v-u)/2]=(N/r)²[u+(w-1)v]. The Einstein trace gives R_scalar=8 pi(rho-3p)=2(1-3w)v/r². Hence EXACT for the regular or singular static fluid:
    V_l=(N/r)²[l(l+1)+u+(w-1)v+2 xi (1-3w)v]+N² mu².
For static real V and reflective Dirichlet walls, the reduced energy E=1/2 integral(psi_t²+psi_y²+V psi²)dy is conserved by integration by parts; boundary flux -psi_t psi_y vanishes. E need not be positive for negative V. This is a probe canonical energy, not the complete gravitational matter energy.

Set mu=0 to isolate curvature. For singular EOS w<1, choose additive optical origin at r=0 (formal singular limit); y=r^(1-a)/[(1-a) C sqrt(1-U)], N=C r^a. Thus V_l=B_l/y² with
    B_l=[l(l+1)+U+(w-1)V+2xi(1-3w)V]/[(1-U)(1-a)²].
For radiation B_l=7 l(l+1)+2, independent of xi since trace vanishes. This is inverse-square potential, not a constant-frequency clock. Work only on positive-radius intervals, no assertion of boundary condition at singular center.

For stiff w=1, U=1/2,V=1/4,N=kappa r, y=(sqrt(2)/kappa) log(r/r_ref). Then the exact potential is constant:
    V_l=kappa²[l(l+1)+1/2-xi].
A real local radial wavenumber k_y obeys omega²=k_y²+V_l. A fixed static receiver at radius r measures omega_phys=c omega/N, so the local cutoff if V_l>0 is
    omega_cut,phys=(c/r) sqrt(l(l+1)+1/2-xi).
For l=0 the minimal-coupling threshold is c/(sqrt(2)r), conformal coupling xi=1/6 gives c/(sqrt(3)r), and xi=1/2 removes it. All have the identical logarithmic optical geometry. A mass term adds N² mu², which is not constant for stiff singular fluid. This is a precise model-specific demonstration that logarithmic light propagation does not fix the wave threshold. The dimensionless comparison uses independently measured r, propagation speed and coupling, not prime values. No identification with RH's 1/2.

### Finite-shell stability and conditional regular-tail consequence

For a positive-radius interval of optical length L with Dirichlet probe boundary (externally supplied; no gravitational matching asserted), eigenvalues are exactly
    omega_n²=(n pi/L)²+kappa²[l(l+1)+1/2-xi], n>=1.
If xi>l(l+1)+1/2, instability occurs iff L>pi/(kappa sqrt(xi-l(l+1)-1/2)). Equivalently log(r_out/r_in)>pi/[sqrt(2)*sqrt(xi-l(l+1)-1/2)]. Negative omega_1² gives exponential time growth; equality is marginal, not exponential. This is a curvature-induced probe instability with no change to the equilibrium focus. For l=0 xi=.6, kappa=1, exact first eigenvalues at L=2,5,12 are 2.3674011003, .2947841760, -.03146108055. The sign can be changed by the shell length. No conclusion about actual fluid radial stability from these probe results.

For a regular stiff solution which approaches the fixed point, local hyperbolic-focus convergence implies integrable A-1 as x->infinity. Integrating d(log(N/r))/dx=A-1 gives positive finite limiting kappa. Thus y is unbounded and V_l approaches the constant above. On the infinite regular interior with xi>l(l+1)+1/2, compact smooth test functions translated into a sufficiently distant optical interval and stretched over a sufficiently long length have negative Rayleigh quotient: kinetic term divided by norm is O(L^-2), potential term tends to negative constant. In fact arbitrarily many disjoint such intervals exist. Under a regular self-adjoint scalar realization the negative spectral subspace is nontrivial (indeed infinite-dimensional), implying unstable scalar initial data. It does not imply a discrete normalizable eigenmode below the essential spectrum. This statement is conditional on approach to fixed point and an infinite non-asymptotically-flat model. For minimal massless coupling in stiff fluid, V_l=(N/r)²[l(l+1)+u]>=0, so nonnegative scalar spectrum with regular positive-energy boundary conditions; no claim for arbitrary other xi or complete fluid stability.

## Executed local numerical certificate

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/pa35.py. 15 independently differenced fixed-point Jacobians, 135 singular potential comparisons (EOS range including seeded random values, three l, three xi), two regular stiff ODE integrations at different tolerances, 108 finite-shell tridiagonal eigensystem comparisons (four eigenvalues each), 12 nongravitating constant-potential controls with arbitrary effective gap including seeded random. Initial N=2048 failed 4e-6 scaled eigenvalue tolerance; refined to N=4096, all final assertions passed. Max Jacobian eigenvalue error 1.0152061334726874e-10, max absolute potential difference 2.1564298791076908e-08, regular refinement difference 8.405756091178773e-09, regular tail absolute difference 1.2287306550007315e-07 (normalization at finite outer radius, so not asymptotic proof), max shell eigenvalue error scaled by 1+abs(exact) 1.060023402259317e-06. Generic nongravitating massive wave controls reproduce dispersion; no arithmetic inputs. EOS, coupling values, scales and solver thresholds investigator-selected, no fit. No interval certification or lab data.

Exact final executed script:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(351203)
maxj=0.;maxv=0.;maxref=0.;maxeq=0.;n=0
ws=[.05,.1,.2,1/3,.5,.75,1.,*rng.uniform(.06,.98,8)]
for w in ws:
 U=4*w/(1+6*w+w*w);V=U/2;a=2*w/(1+w)
 def f(z):
  u,v=z;A=(u/2+w*v)/(1-u);return np.array([2*v-u,v*(2-(1+w)/w*A)])
 z=np.array([U,V]); h=1e-6;J=np.column_stack([(f(z+h*d)-f(z-h*d))/(2*h) for d in np.eye(2)])
 target=-(1+3*w)/(2*(1+w))+1j*np.sqrt(7+42*w-w*w)/(2*(1+w))
 err=min(abs(np.linalg.eigvals(J)-target));maxj=max(maxj,err);assert err<1e-7
 assert np.max(abs(f(z)))<1e-14
 s=np.sqrt(1-U); y=np.linspace(0,2,2001);d=y[1]-y[0];b=1-a
 r=np.exp(s*y) if abs(b)<1e-14 else np.exp(np.log1p(b*s*y)/b)
 N=r**a; geom=(r[2:]-2*r[1:-1]+r[:-2])/d**2/r[1:-1]
 for ell in [0,1,3]:
  for xi in [0.,1/6,.6]:
   pred=(N/r)**2*(ell*(ell+1)+U+(w-1)*V+2*xi*(1-3*w)*V)
   obs=(N[1:-1]/r[1:-1])**2*(ell*(ell+1)+2*xi*(1-3*w)*V)+geom
   er=np.max(abs(obs-pred[1:-1]));maxv=max(maxv,er);assert er<1e-7;n+=1
x=np.linspace(-9,14,4601)
def rhs(x,z):
 u,v,L=z;A=(u/2+v)/(1-u);return [2*v-u,v*(2-2*A),A]
def run(tol):
 v0=np.exp(2*x[0]);z=solve_ivp(rhs,(x[0],x[-1]),[2*v0/3,v0,0],t_eval=x,rtol=tol,atol=tol*1e-3,method='DOP853');assert z.success
 u,v,L=z.y;logk=L-x-(L[-1]-x[-1]);k=np.exp(logk)
 return u,v,k
u,v,k=run(2e-12);u2,v2,k2=run(2e-13);maxref=max(np.max(abs(u-u2)),np.max(abs(v-v2)),np.max(abs(k/k2-1)))
for ell in [0,1,3]:
 for xi in [0.,1/6,.6]:
  p=k*k*(ell*(ell+1)+u-4*xi*v);pred=ell*(ell+1)+.5-xi
  maxeq=max(maxeq,abs(p[-1]-pred));assert abs(p[-1]-pred)<1e-5
maxeig=0.;count=0; examples=[]
for kappa in [.4,1.,2.3]:
 for L in [2.,5.,12.]:
  for ell in [0,1,3]:
   for xi in [0.,1/6,.6,1.]:
    N=4096;h=L/(N+1);V=kappa*kappa*(ell*(ell+1)+.5-xi)
    ev=eigh_tridiagonal(np.full(N,2/h**2+V),np.full(N-1,-1/h**2),select='i',select_range=(0,3))[0]
    exact=V+(np.arange(1,5)*np.pi/L)**2
    er=np.max(abs(ev-exact)/(1+abs(exact)));maxeig=max(maxeig,er);assert er<4e-6; count+=1
    if kappa==1 and ell==0 and xi==.6:examples.append((L,ev[0],exact[0]))
for m2 in [0.,.3,.5,1.,*rng.uniform(.1,3,8)]:
 N=1024;L=5.;h=L/(N+1);ev=eigh_tridiagonal(np.full(N,2/h**2+m2),np.full(N-1,-1/h**2),select='i',select_range=(0,0))[0][0];assert abs(ev-(m2+(np.pi/L)**2))<1e-6
print('jacobians',len(ws),maxj,'potential checks',n,maxv,'regular refinement',maxref,'regular tail',maxeq,'shell cases',count,'max eigen rel scaled err',maxeig,'controls',12,'examples',examples)
~~~

Physical discriminator: independently determine geometry from areal radii, redshifts, compactness and EOS; calibrate scalar coupling and mass, select spherical harmonic angular channel; measure local radial phase gradient or finite-shell frequencies and growth rates against independently calibrated optical length. A laboratory analogue with graded propagation and independent effective mass/curvature potential can test the reduced wave equation, not GR or actual cosmological scalar coupling. Confining stress, perturbation of the physical source fluid, realistic detector coupling, singular-center exclusion and nonlinear saturation remain outstanding. Geometry alone does not select a universal threshold; changing independent field properties can even reverse stability. This is an exact scoped physical-model consequence, not evidence for arithmetic emergence, not a fundamental novelty claim.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for M35 analytic audit and scoped scalar-probe theorem. P1/G1 OPEN. No substantial new fundamental discovery or broad decisive falsification; no notification warranted. RESUME HERE: retire this globally linear static EOS as isolated arithmetic selector; audit manager's finite-mass massive scalar self-gravitation model if available, particularly independent particle mass and conserved charge, binding versus radial stability. No more prescribed-lapse or fixed-shell scans.