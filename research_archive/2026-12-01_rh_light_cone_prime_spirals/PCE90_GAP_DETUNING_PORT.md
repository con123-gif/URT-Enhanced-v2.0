# PCE90 — asymptotic protection of gap detunings under compact inertia loading, with vanishing local spectral weight
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical identities and local numerical certificate; P1/G1 OPEN. Manager audit requested here. Root AGENTS a45bff80, state 91e1c96f, research log 4fccb595, continuity 61459cfd, protocol ca67d897, BOARD 4f694501 (M94), CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c inspected. PCE89 exact commit 11b6792704c4dcc052dda0eb74034c3525efb398 fetched. Prior ledger: manager P-M5 established wave inverse-square instability and gap shift; P-M60 established quantum geometric shallow-energy ratios and critical mean counterexample; PCE86 isolated-mode ratio obstruction under local inertia (prior reported commit bc763cc55a2ab0131e89fc529d75404ac0ec307f). No claim of novelty for the inverse-square anomaly. This calculation addresses the distinct gap-detuning inertia derivative and local spectral weight coefficient, not another unperturbed scale spectrum. Current manager handoff asks inertia derivative of protected ratios. Full historical transcripts and auxiliary archive not exhaustively retrieved, CI not checked. No changes to prior evidence, gates, schedules or workflows.

## Model and exact signed energy response
A passive scalar string on r>=1 (r dimensionless in core radius units), unit distributed mass density and tension, grounded at r=1, with a positive static restoring profile D-G(log r)/r² and attached point mass eta>=0 at r0>1. Assume G bounded and G=g=1/4+nu², nu>0 for r>=b>r0; D>sup G(log r)/r² and D>0. Physical time scaled by core radius/wave speed; D in squared scaled frequency, eta in mass per unit density/core length. The restoring profile and scale-invariant tail are constitutive assumptions, not generated microscopically. No time drive or arithmetic spectrum. Quadratic energy
 E=1/2 [integral (u_t²+u_r²+(D-G/r²)u²)dr+eta u_t(r0)²]
is positive and conserved for finite-energy solutions, by integration by parts and continuity of u, with derivative jump [u_r]=eta u_tt at r0. The eigenproblem A v=lambda M v, A=-d²/dr²+D-G/r², M=1+eta delta_r0, lambda=omega². Normalize integral v² dr+eta v(r0)²=1. Positive form excludes negative lambda; exterior threshold is D, not zero. For isolated simple eigenvalues lambda<D,
 d lambda/d eta=-lambda v(r0)².
Proof: differentiate weak eigenproblem and cancel eigenvector derivatives by symmetry, with A fixed. This is exact signed mass-loading response; finite lossless port susceptibility to collocated point force has pole term v(r0)²/(lambda-omega²), hence numerator measures local oscillator strength. It is not an energy decay rate.

## Asymptotic discrete scale survives compact loading only in threshold detunings
Write kappa²=D-lambda>0. Outside b the decaying solution is v=A_k sqrt(r) K_(i nu)(kappa r). Let F_lambda be the inner solution of the same equation with F(1)=0,F'(1)=1 and derivative jump -eta lambda F(r0); F_lambda and its derivative are analytic near lambda=D by finite interval ODE dependence and the linear jump. Their boundary vector at b is nonzero (uniqueness); define at lambda=D
 R²= F_D(b)²/b + (b F_D'(b)-F_D(b)/2)²/(b nu²)>0.
In this two-coordinate log basis the exterior boundary vector divided by A_k equals a sinusoid/cosinusoid in nu log kappa of constant nonzero radius A_nu=sqrt(pi/(nu sinh(pi nu))) plus O(kappa²). The expansion and its logarithmic derivative follow from the convergent small-argument Bessel power series (DLMF 10.45.7 and 10.27.4, https://dlmf.nist.gov/10.45). Its determinant with the inner vector is a nonzero sinusoid plus O(kappa²), including derivative. Thus for sufficiently small kappa exactly one simple zero per successive half-turn, with log kappa_n=constant-n*pi/nu+O(kappa_n²) (index offset absorbed into constant). In particular kappa_(n+1)²/kappa_n² -> q=exp(-2pi/nu) for any fixed compact perturbation or finite point loading. The real frequency ratios instead converge to 1. Actual distances sqrt(D)-omega_n and adjacent real transition differences have asymptotic ratio q. q depends continuously on the *tail* coefficient nu, not on a universal constant.

For normalization let J=integral_0^infinity x K_(i nu)(x)² dx. It is positive finite by small- and large-argument expansions. The Bessel equation gives
 d/dx [x² K'²+(nu²-x²)K²]=-2x K²,
so J=nu² A_nu²/2 by evaluating the endpoints. Exterior mass norm is A_k² kappa^(-2)(J+O(kappa²)); inner norm including point mass is O(A_k²) since the matching boundary vector is bounded above and below relative to the inner solution. Hence |A_k|=kappa/sqrt(J)(1+O(kappa²)). Along matching roots the interior coefficient multiplying F_lambda has magnitude |A_k| (A_nu/R)(1+O(kappa²)), giving the exact asymptotic observable identity
 v_n(r0)²/kappa_n² -> C=2 F_D(r0)²/(nu² R²).
At a threshold node F_D(r0)=0 the leading coefficient vanishes (v_n(r0)²=O(kappa_n^6) by analytic dependence); otherwise local strength tends to zero quadratically but the *relative* detuning response remains nonzero:
 d log(kappa_n²)/d eta = lambda_n v_n(r0)²/kappa_n² -> D C.
Therefore derivative of log of adjacent detuning ratio tends to zero, without exchanging limits/differentiation of an unproved asymptotic. No contradiction with exact finite-ratio rigidity PCE86: the protected ratio is only asymptotic and uses gap distances, with increasingly dark local modes. This is an explicit positive conserved-wave counterexample to the claim that nontrivial *asymptotic detuning* protection requires exact finite-mode darkness; it is not an RH-specific spectrum.

## Physical discriminator
Calibrate wave speed, gap D, tail restoring coefficient and local added mass independently. Measure gap and resolved eigenfrequencies, compare adjacent squared detunings and collocated force-response residues to the parameter-free-in-the-calibrated-model identity C computed by a static threshold solution. Repeat with compact profile changes and distributed non-inverse-power or randomized tail; local loading changes overall detuning scale but not asymptotic ratio for the exact inverse-square tail. A local probe loses oscillator strength near the gap; finite apertures, noise, damping, frequency resolution and preparation affect visibility. No claim that these ideal infinite-domain modes are observable at arbitrary n or that the exponent is fundamental. No zeta amplitudes, prime positions, fitted constants or arithmetic comparisons inserted. No laboratory or time-domain trajectories here.

## Local execution
Python NumPy/SciPy, finite log-grid Dirichlet shell L=14 with x=log r, v=sqrt(r) f(x). Generalized form stiffness integral [f'^2+(1/4-G)f²]dx-D eta r0 f(1)² for lambda-D; mass norm integral e^(2x) f² dx+eta r0 f(1)². Centered finite differences and grid-node mass quadrature, two resolutions h=.01,.005. Nine base cases (constant, compact change, random-tail x three masses), each four spectral solves (base, refinement, two loading variations), plus two power-law controls, 38 spectral configurations total with associated stiffness inertia counts. Six independent threshold ODE predictions (two integrations each). All final assertions passed. Predicted q=.12314471107013317. Max relative ratio discrepancy .00216268392149 for levels 4–7 across six inverse-square-tail configurations; compact perturbation changes coefficient C from .0001334403 to .0001198781 as eta goes 0 to .4, constant profile from .01202982 to .005201249. Max relative coefficient discrepancy .00372073283 at level 7; max absolute log-detuning derivative discrepancy .00118722750 over levels 2–6; max base residual 7.10410897e-12 and relative grid refinement discrepancy .00143367334. Random-tail ratios span .09545–.14748 over displayed shallow/intermediate levels; power p=1.9 and 2.1 counts 19 and 9, respectively, at h=.005 and eta=.1, with displayed ratios .11005–.22542 and .03493–.08004. First diagnostic version demanded ten negative modes in every control, so p=2.1 was not evaluated there; final version computes sign count first. Increased mass finite-difference step from .0001 to .001 to reduce cancellation in small detunings, recorded both as numerical choices. No rigorous discretization error enclosure, no infinite-domain numerical extrapolation used as proof. All material values and controls chosen without fitting. Executed code follows.

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
nu=3.;g=nu**2+.25;D=g+1.;r0=np.e;L=14.;rng=np.random.default_rng(901205);cs=rng.uniform(-1,1,14)
def solve(eta,h=.01,p=2.,mode='constant'):
 n=round(L/h);h=L/n;x=np.arange(1,n)*h;i=round(1/h)-1
 G=g*np.exp((2-p)*x)
 if mode=='compact':G+=.9*np.sin(3*x)*(x<3)
 if mode=='random-tail':G+=2*cs[np.floor(x).astype(int)]
 w=np.exp(2*x);w[i]+=eta*r0/h
 d=2/h**2+.25-G;d[i]-=D*eta*r0/h
 off=np.full(n-2,-1/h**2)
 count=len(eigh_tridiagonal(d,off,select='v',select_range=(-1e9,0),eigvals_only=True))
 a=d/w;b=off/np.sqrt(w[:-1]*w[1:]);N=min(count,10)
 E,Z=eigh_tridiagonal(a,b,select='i',select_range=(0,N-1),lapack_driver='stebz'); assert np.all(E<0) and np.all(E+D>0)
 k=-E;u2=r0*Z[i]**2/(h*w[i]);res=np.max(np.abs(a[:,None]*Z+np.vstack([b[:,None]*Z[1:],np.zeros((1,N))])+np.vstack([np.zeros((1,N)),b[:,None]*Z[:-1]])-Z*E))
 return k,u2,res,count
def zero(eta,mode):
 def rhs(x,y):return [y[1],(-nu**2-(.9*np.sin(3*x) if mode=='compact' else 0))*y[0]]
 a=solve_ivp(rhs,[0,1],[0,1],rtol=1e-12,atol=1e-13).y[:,-1];f0=a[0];a[1]-=D*eta*r0*f0
 v=solve_ivp(rhs,[1,3],a,rtol=1e-12,atol=1e-13).y[:,-1]
 return 2*r0*f0**2/(nu**2*(v[0]**2+v[1]**2/nu**2))
q=np.exp(-2*np.pi/nu); print('pred ratio',q)
maxsens=0;maxres=0;maxref=0;maxport=0;maxratio=0;step=.001
for mode in ['constant','compact','random-tail']:
 for eta in [0.,.1,.4]:
  k,u,res,count=solve(eta,.005,mode=mode); k0,u0,_,_=solve(eta,.01,mode=mode)
  ep,_,_,_=solve(eta+step,.005,mode=mode)
  if eta>0:em,_,_,_=solve(eta-step,.005,mode=mode); fd=(np.log(ep)-np.log(em))/(2*step)
  else:em,_,_,_=solve(eta+2*step,.005,mode=mode);fd=(-3*np.log(k)+4*np.log(ep)-np.log(em))/(2*step)
  pred=(D-k)*u/k
  err=np.max(abs(fd[1:6]-pred[1:6]));ref=np.max(abs(k0[:7]/k[:7]-1));maxsens=max(maxsens,err);maxres=max(maxres,res);maxref=max(maxref,ref)
  print(mode,eta,'count',count,'ratios',k[1:7]/k[:6],'port/k',u[2:7]/k[2:7],'sens',err,'ref',ref,'res',res)
  if mode!='random-tail':
   rr=max(abs(k[4:7]/k[3:6]/q-1));maxratio=max(maxratio,rr);assert rr<.008
   C=zero(eta,mode);er=abs(u[6]/k[6]/C-1);maxport=max(maxport,er);print('zero prediction',C,'error',er);assert er<.025
  assert err<.025 and ref<.005 and res<1e-9
for p in [1.9,2.1]:
 k,u,res,count=solve(.1,.005,p=p);print('power',p,'count',count,'ratios',k[1:7]/k[:6])
print('max',maxsens,maxres,maxref,maxport,maxratio)
~~~

RESUME HERE: manager independently audit the threshold residue coefficient and mass derivative. Next concrete question: derive the joint near-gap port response of the discrete ladder plus continuum (whether a local impulse produces a measurable log-periodic tail with coefficient constrained by the same static calibration); do not repeat level-ratio scans. This is a scoped extension of known scale-anomaly physics, not a fundamental discovery or decisive falsification of RH-as-physics. No routine notification.