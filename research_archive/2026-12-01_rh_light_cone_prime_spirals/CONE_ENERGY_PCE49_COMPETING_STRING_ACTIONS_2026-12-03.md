# PCE49 — competing native string modes: autonomous equilibrium and ratio nonselection

2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact frozen string theorem, conditional adiabatic dynamics); P1/G1 OPEN. Manager handoff. Actual PCE48 commit 34e712aef75b86b432cb3eeacdf37a35105af0ab patch retrieved, including executed frozen continuum certificate and proposed competing-mode next step. Read AGENTS, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD e51ab789 through M51 (participation derivative exclusion or native inertia-protected ratios), main CONE_ENERGY 66f5f61a. Large files sampled; older auxiliary records not exhaustively searched, separate CI verdict not independently fetched. This is a new single-bead, two-action analysis rather than PCE48 ground-only result or manager chiral wave-map work. No claim of literature priority; no old gates, registry, workflows or schedules changed.

## Physical model and exact frozen spectral equation
Use PCE48 ideal fixed-end taut string. Dimensionless coordinate x=bead position/L, dimensionless mass m=bead mass/(rho L), frequency k=omega L/c with c=sqrt(S/rho). One bead, 0<x<1, m>0. Exact shooting equation for positive k:
F(k,x,m)=sin k-m k sin(kx)sin(k(1-x))=0.
This follows from propagation of the left sine solution across derivative jump [u']=-m k^2 u (dimensionless coordinate). Positive eigenvalues simple: two solutions with zero left endpoint proportional by uniqueness, and characteristic root simple by the Lagrange identity with strictly positive mass norm (for left-normalized shooting solution u, u'(1)*partial_(k^2)u(1)=integral u^2 + m u(x)^2 at a root). Thus ordered k_n are real analytic on the connected open parameter rectangle. Their continuation at m=0 or x=0 is n pi, also simple. Rank-one positive mass perturbation interlaces (n-1)pi <= k_n <= n pi by min-max and restriction to the codimension-one subspace u(x)=0; endpoints can be nodal. For generic positions strict inequalities. Differentiating F:
k_x=m k^2 sin(k(1-2x))/F_k.
At fixed x, d log k/dm=-u(x)^2/(2N) from PCE48, with N=integral u^2 +m u(x)^2.

## Two independent adiabatic actions: measurable symmetry breaking
Assume independently prepared actions J1,J2>0 for two isolated branches (no crossings, sufficiently slow bead, negligible action exchange). Leading effective Hamiltonian H=P^2/(2M)+J1 omega_1(x)+J2 omega_2(x), where M is effective mechanical inertia for the dimensionless coordinate (physical longitudinal inertia times L^2). This is an adiabatic approximation, not the full moving-string PDE. Let r=J2/J1. For branches n=1,2 the midpoint is always an equilibrium by reflection. At midpoint k_1 satisfies 2 cot(k_1/2)=m k_1, k_2=2pi. Since F_x=0 there,
k_n''=-2m k_n^3/F_k(k_n,1/2,m).
At k_2, F_k=1; at k_1, F_k<0 from factorization F=sin(k/2)[2cos(k/2)-m k sin(k/2)] and decreasing bracket across its root. Thus r_c=k_1''/[2m(2pi)^3]>0. Midpoint strict local energy minimum for r<r_c and strict maximum for r>r_c. At equality second derivative alone is inconclusive. Small mechanical displacement evolves at linear order as cos(t sqrt(J1 c |k_1''+r k_2''|/(LM))) below, cosh above (zero initial velocity); no asymptotic capture claim. This gives exact threshold within adiabatic mechanics, independent of M but dependent on mass and prepared actions. Sampled offcenter stable equilibria beyond the threshold are numerical observations, not a global bifurcation theorem.

## Ratio protection exclusion, even with adaptive equilibria
First at fixed positive m, no distinct ratio k_j/k_n is constant on any open interval in x: expand F near x=0, k_n=n pi-m(n pi)^3 x^2+O(x^3), so
k_j/k_n=(j/n)[1-m pi^2(j^2-n^2)x^2+O(x^3)].
Analyticity on (0,1) and nonzero quadratic term prove the claim. The expansion follows by differentiating the implicit equation or multiplying sin(kx)~kx, sin(k(1-x))~(-1)^n(delta-kx), delta=k-n pi=O(x^2).

At fixed x, a distinct ratio constant on a mass interval is possible only for two nodal branches. If one is nodal and the other not, strict mass derivative excludes this. If both nonnodal, k varies on an interval and F gives m=g(k)=sin k/[k sin(kx)sin(k(1-x))]. A constant ratio C>0 would imply g(k)=g(Ck) there; both meromorphic functions agree identically by analytic uniqueness. Their Laurent terms at zero are 1/[x(1-x)k^2] and 1/[C^2 x(1-x)k^2], forcing C=1, contradiction. Nodal pairs are bare harmonics with rational ratio, as in PCE48. This is stronger than excluding absolute protected frequencies.

Now any continuous branch of stationary positions x(m,r) for two distinct independently populated modes n,j, with r in an open interval and m in an open interval, cannot maintain a constant irrational ratio across that open rectangle. Suppose it did. At each fixed m, the level set of the nonconstant real analytic ratio in x is discrete in the interior; a continuous image of the connected r interval in this level set must be a single point x(m). Stationarity k_n,x+r k_j,x=0 for all r then forces both derivatives zero. For x(m) !=1/2, F_x=0 implies k_n(1-2x) and k_j(1-2x) are integer multiples of pi (including nodal cases); neither integer is zero, hence the ratio is rational. Therefore for an irrational protected ratio x(m) must be the midpoint for all m. The fixed-position mass theorem excludes that as well. The argument applies to any pair, not only modes 1,2; it requires independent variation of positive mass and action ratio, a continuous interior equilibrium branch, no additional mechanical potential and fixed string properties. It does not exclude exact isolated irrational ratios, deliberately correlated parameter tuning, other models, collective many-bead equilibrium, or nonadiabatic selection. It does not claim all constant rational equilibrium ratios exist. No prime/phi/zeta input. The physical conclusion is that competing adiabatic branches can create spontaneous positional symmetry breaking of prepared states but cannot autonomously protect an irrational frequency ratio against independent material and population changes in this model.

## Executed certificate
Local Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Seed 491203. 360 first-derivative finite differences, 90 midpoint curvature comparisons, 45 boundary ratio expansion tests across 15 masses including generic power-law and seeded random controls. Maximum scaled first derivative error 4.3246960966113e-08; curvature error 6.333603335536808e-06; boundary leading coefficient relative error .003331350526012189. Ten reduced nonlinear mechanical trajectories above/below threshold, max linear gain discrepancy 1.1359303844438173e-05, max sampled relative energy drift 4.440892098500626e-16. Ten sampled offcenter stationary positions with positive numerical curvature. For m=1, r=2r_c and 5r_c respectively x=.46456807517,.41628594976 and k2/k1=3.52063430297,3.23369045477. Other m values .1,.3,3,10 also changed ratio by >.001. Initial boundary asymptotic step 1e-4 was too large for high m and n; switched to m-dependent smaller step. Direct second frequency difference suffered truncation/cancellation; switched to centered difference of the separately checked analytic first derivative, without relaxing thresholds. All final assertions passed. No PDE time evolution or laboratory test; parameters investigator-selected without fitting, no arithmetic target; finite differences are checks not proof.

Reproduction (executed final script):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(491203)
pi=np.pi

def f(k,x,m): return np.sin(k)-m*k*np.sin(k*x)*np.sin(k*(1-x))
def fk(k,x,m):
 a,b=k*x,k*(1-x)
 return np.cos(k)-m*(np.sin(a)*np.sin(b)+k*(x*np.cos(a)*np.sin(b)+(1-x)*np.sin(a)*np.cos(b)))
def root(n,x,m):
 if x==.5:
  if n%2==0:return n*pi
  return brentq(lambda k:2/np.tan(k/2)-m*k,(n-1)*pi+1e-10,n*pi,xtol=1e-13)
 lo=max((n-1)*pi,1e-9);hi=n*pi
 if abs(f(hi,x,m))<1e-12:return hi
 return brentq(f,lo,hi,args=(x,m),xtol=1e-13)
def grad(n,x,m):
 k=root(n,x,m)
 return m*k*k*np.sin(k*(1-2*x))/fk(k,x,m)
def curv(n,m):
 k=root(n,.5,m);return -2*m*k**3/fk(k,.5,m)
def energy(x,m,r):return root(1,x,m)+r*root(2,x,m)
def force(x,m,r):return grad(1,x,m)+r*grad(2,x,m)
maxder=maxcurv=maxbound=0.;rows=0
masses=np.r_[.1,.3,1.,3.,10., .12*(np.arange(1,6)**1.7), rng.uniform(.15,3,5)]
for m in masses:
 for x in [.113,.217,.367,.451]:
  for n in range(1,7):
   h=2e-6;d=(root(n,x+h,m)-root(n,x-h,m))/(2*h);err=abs(d-grad(n,x,m))/max(1,abs(d));maxder=max(maxder,err);assert err<2e-6;rows+=1
 for n in range(1,7):
  h=1e-6;cv=(grad(n,.5+h,m)-grad(n,.5-h,m))/(2*h)
  err=abs(cv-curv(n,m))/max(1,abs(curv(n,m)));maxcurv=max(maxcurv,err);assert err<1e-4,(m,n,cv,curv(n,m),err)
 for n,j in [(1,2),(2,3),(3,5)]:
  x=1e-4/(1+10*m);rr=root(j,x,m)/root(n,x,m);coef=-m*pi*pi*(j*j-n*n);est=(rr/(j/n)-1)/x**2;err=abs(est/coef-1);maxbound=max(maxbound,err);assert err<.02,(m,n,j,rr,coef,est,err)
print('derivatives',rows,'curvatures',len(masses)*6,'ratio endpoint',len(masses)*3,'errors',maxder,maxcurv,maxbound)
# Dynamic tests around the midpoint. Time units L/c, effective mass and J1 set to 1.
mxE=0.;dr=[];eqs=[]
for m in [.1,.3,1.,3.,10.]:
 rc=-curv(1,m)/curv(2,m)
 for factor in [.5,2.]:
  r=rc*factor;cv=curv(1,m)+r*curv(2,m);assert cv*(1-factor)>0
  d0=1e-5; dur=1/np.sqrt(abs(cv))
  s=solve_ivp(lambda t,z:[z[1],-force(z[0],m,r)],(0,dur),[.5+d0,0],method='DOP853',rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,dur,41),max_step=dur/30);assert s.success
  E=np.array([.5*v*v+energy(x,m,r) for x,v in s.y.T]);err=max(abs(E/E[0]-1));mxE=max(mxE,err);assert err<1e-10
  gain=(s.y[0,-1]-.5)/d0;target=np.cos(1) if factor<1 else np.cosh(1);assert abs(gain-target)<2e-5;dr.append(abs(gain-target))
 for fac in [2.,5.]:
  r=rc*fac;q=brentq(force,.001,.5-1e-5,args=(m,r),xtol=1e-12);h=1e-6;cv=(force(q+h,m,r)-force(q-h,m,r))/(2*h);assert cv>0;eqs.append((m,fac,q,root(2,q,m)/root(1,q,m)))
 assert abs(eqs[-1][3]-eqs[-2][3])>1e-3
print('dynamics',len(dr),'max gain err',max(dr),'energy',mxE)
print('equilibria',eqs)
~~~

Operational prediction: prepare first and second transverse standing modes with independently measured actions (energy/frequency), vary r across r_c while keeping material data fixed, perturb centered bead slightly and measure initial restoring/anti-restoring acceleration and frozen resonance ratio. Repeat with varying bead mass and longitudinal inertia. A robust irrational constant ratio on an open two-parameter region would falsify this model or adiabatic assumptions, not mathematics. Check action leakage, mode isolation, bead friction, tension changes, finite amplitudes and wall contacts. No arithmetic-specific discovery established.

RESUME HERE: ask manager to audit exact ratio theorem and dimensional threshold; no user notification warranted by scoped obstruction. Next distinct question is whether dynamical *exchange* of actions under native nonlinear resonant coupling supplies an additional physical invariant that genuinely locks a noncommensurate ratio, or whether phase-locking selects integer combinations by construction. Derive coupling from a physical energy, not fitted resonance terms; distinguish locking of oscillation phase from frozen eigenfrequency invariance. Do not repeat static bead sweeps.