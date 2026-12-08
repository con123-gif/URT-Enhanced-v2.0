# P-G157 — Quantitative open-traction obstruction for reciprocal coupled waveguide
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the explicitly specified compact-support two-channel waveguide; P1/G1 OPEN. Manager handoff: scoped analytic bound, no fundamental discovery, no notification.

Preflight: AGENTS, continuity 61459cfd, research state 91e1c96f, protocol ca67d897, live BOARD M157, PRIME_GEOMETRY.md c633efb8 (PG49–50), PG156 cfb83d277c385a26f37d38620427c1828b2f7526 at d57bdbd95272427ad176095a0ba53590e23ce1c9. Board assigns homogeneous open traction, and PG156 recommends returning to it. PG50 proved forced source null does not imply a homogeneous mode; manager's M52 audit describes PG51 omitted traction criterion and monotone exterior map. Here derive an explicit positive LOWER bound on the omitted traction, rather than testing whether it vanishes at sampled native constrained eigenpairs. This uses a deliberately simplified independently specified straight two-field medium, NOT the native winding texture. Historical full transcripts, PG51 full auxiliary (abbreviated commit lookup failed), other auxiliary records, unrelated Cathedral log/registry/CI not recovered this cycle. No literature novelty claim. No prime/zeta quantities inserted.

## Exact physical model and result
Two real displacement fields u,v on the real line, same constant wave speed c>0, common mass per length normalized to one. Closed channel gap Omega>0. Real bounded coupling g(x), supported on [0,L], units frequency squared. Define a(x)=g(x)^2/Omega^2. Positive conserved wave energy for finite-energy solutions:
H=1/2 int [u_t²+v_t²+c²(u_x²+v_x²)+(Omega v+g u/Omega)²] dx.
Reciprocal equations u_tt-c²u_xx+a u+g v=0, v_tt-c²v_xx+Omega²v+g u=0; energy current -c²(u_t u_x+v_t v_x), no drive. The square completion is a model choice that guarantees nonnegative energy, not a universal material identity. Discontinuous bounded g is allowed because it is a zeroth-order coefficient. For harmonic modes with real angular frequency 0<w<Omega, set k=w/c, kappa=sqrt(Omega²-w²)/c, G=ess sup |g|. Full-line square-integrable open field vanishes identically outside [0,L] since exterior solves u''+k²u=0. Thus both endpoint values AND derivatives must vanish for a genuine bound mode embedded in the open continuum. The closed field decays outside, with Robin data v'(0)=kappa v(0), v'(L)=-kappa v(L).

Consider first the constrained real problem: u vanishes at both endpoints but its derivatives are not constrained, v has the above exterior continuations. Extend u by zero to the full line in the closed equation. Positivity of -c² d²/dx²+Omega²-w² (or its Fourier multiplier) yields ||v||_R <= G ||u||_[0,L]/(Omega²-w²). In particular u cannot vanish identically for a nontrivial solution. The open equation inside is u''+k²u=(a u+g v)/c². Integrating backward from x=L with d=u'(L), u(L)=0 gives
u(x)= d sin(k(x-L))/k + int_x^L sin(k(y-x))/k [a(y)u(y)+g(y)v(y)]/c² dy.
This sign follows by differentiating twice. The Volterra kernel has absolute value at most min(y-x,1/k) for y>=x. Both maximum row and column absolute integrals are at most M=min(L²/2,L/k), so Cauchy-Schwarz with the kernel weight (Schur bound) gives L² operator norm <=M. Define
B=(M/c²) G² [1/Omega²+1/(Omega²-w²)],
S²=int_0^L sin²(kx)/k² dx=(L/2-sin(2kL)/(4k))/k².
Triangle inequality then yields (1-B)||u|| <= |d| S. The reflected integration from x=0 gives the same inequality for |u'(0)|. Thus for B<1 each endpoint traction c²|u'| has an independently calibrated positive lower bound c²(1-B)||u||/S. Even a perfectly real constrained eigenfrequency cannot be a homogeneous full-line embedded bound mode in this entire analytic weak-coupling subgap regime. A finite constrained eigenvalue scan is not required for the exclusion. The inequality is sharp at g=0 for ordinary Dirichlet sine modes. It is sufficient, not necessary, and loses strength as w approaches Omega; it does not exclude BICs at strong coupling, long-range backgrounds or other angular/polarization sectors. For a finite full displacement mass normalization, ||u|| >= sqrt(||u||²+||v||²)/sqrt(1+[G/(Omega²-w²)]²), so a nonzero normalized observable bound also follows without separately measuring open occupancy.

Dimensional check: M has length², G²/(Omega²-w²) has inverse time², hence B is dimensionless; S has length^(3/2), so |u'| and ||u||/S have the same units. Physical traction additionally multiplies common mass per length if not normalized to one. The wave energy flux identity does not imply a positive uniform ringdown rate from this static traction bound alone.

## Local executed experiment
Nondimensional c=Omega=1, L=10. Uncoupled control and independently chosen maximum couplings .025,.04 for constant, power-law-shaped and seeded random smooth-interior profiles truncated at [0,L]. Solve constrained real problem using shooting, not prescribing zeta frequencies: v'(0)=kappa v(0), choose initial open derivative 1 and eliminate free closed amplitude by right Robin equation, then root find right open displacement in the first three free-mode brackets. These brackets check known free branches, not a search for all eigenvalues. Two adaptive integrators DOP853/RK45 for each root, 21 paired mode calculations (42 final eigenmode integrations, additional shooting evaluations not counted). Both solve same differential equations; no independent model implementation. All assertions passed. Maximum difference between paired reported observables 9.77140590663339e-12; maximum final boundary residual 2.2026824808563106e-13. Minimum traction-to-lower-bound ratio 0.9999999999999998 (roundoff in uncoupled control). B ranged 0 to .1686620645. Example strongest flat control: three angular frequencies .3141063909,.6281895918,.9420153063; right derivative/open L2 ratios .1405778062,.2811763194,.4218704331; predicted lower bounds .1253680105,.2619328737,.3504974239. Random coefficients [-.47381657,.72396384,-.21211062,-.60858024]. Closed L2 norm includes both exact exterior tails. No interval numerics, laboratory measurement, independent replay or CI verification; no arithmetic selection.

Replay (executed locally, NumPy/SciPy, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,simpson
from scipy.optimize import brentq
rng=np.random.default_rng(157)
L=10.; O=1.
a=rng.uniform(-1,1,4)
profiles={'free':lambda x:0.,'flat':lambda x:1.,'power':lambda x:(1+4*(x/L-.5)**2)**-1,'random':lambda x:(1+sum(a[j]*np.cos(2*np.pi*(j+1)*x/L) for j in range(4))/sum(abs(a)))/2}
maxdiff=0.; minratio=np.inf;maxres=0.; rows=0
for name,p in profiles.items():
 for g0 in ([0.] if name=='free' else [.025,.04]):
  def calc(w,method,full=False):
   k=w;kap=np.sqrt(1-w*w)
   def rhs(x,y):
    u,du,v,dv=y.reshape(4,2);g=g0*p(x)
    return np.array([du,(g*g-w*w)*u+g*v,dv,g*u+kap*kap*v]).ravel()
   Y0=np.array([[0.,0.],[1.,0.],[0.,1.],[0.,kap]])
   sol=solve_ivp(rhs,(0,L),Y0.ravel(),method=method,rtol=2e-11,atol=2e-13,dense_output=full,max_step=.1)
   assert sol.success
   Y=sol.y[:,-1].reshape(4,2);r=Y[3]+kap*Y[2];b=-r[0]/r[1];end=Y@np.array([1.,b])
   if not full:return end[0]
   x=np.linspace(0,L,2001);y=np.einsum('ijm,j->im',sol.sol(x).reshape(4,2,-1),[1.,b]);u,du,v,dv=y
   U=np.sqrt(simpson(u*u,x=x));V=np.sqrt(simpson(v*v,x=x)+(v[0]**2+v[-1]**2)/(2*kap));B=min(L*L/2,L/k)*g0*g0*(1+1/(1-w*w));S=np.sqrt((L/2-np.sin(2*k*L)/(4*k))/(k*k));lower=(1-B)*U/S
   res=max(abs(end[0]),abs(end[3]+kap*end[2]));assert B<1 and abs(end[1])>=lower*(1-1e-7) and V<=g0*U/(1-w*w)+1e-8 and res<1e-6
   return np.array([w,B,abs(end[1])/U,lower/U,V/U,res])
  for n in (1,2,3):
   vals=[]
   for method in ('DOP853','RK45'):
    w=brentq(lambda w:calc(w,method),n*np.pi/L-.018,n*np.pi/L+.018,xtol=1e-13);vals.append(calc(w,method,True))
   x,y=vals;maxdiff=max(maxdiff,np.max(abs(x-y)));minratio=min(minratio,x[2]/x[3]);maxres=max(maxres,x[-1],y[-1]);rows+=1
   print(name,g0,n,*[f'{z:.10g}' for z in x])
print('summary',rows,'paired diff',maxdiff,'min traction/lower',minratio,'max residual',maxres,'random coeffs',a)
assert maxdiff<1e-7
~~~

Bench discriminator: calibrate c, gap, upper coupling and patch length without spectral fitting; temporarily clamp open displacement at both patch boundaries, measure eigenfrequency and traction normalized by interior open L2 amplitude. Release clamps and independently measure outgoing waves; absence of a true embedded bound state in B<1 is predicted, but not a specific ringdown linewidth. Finite exterior reflections, nonuniform mass/speed and material constraints matter.

Manager next step: extend the backward estimate to the actual noncompact winding-background coefficients with explicit tail errors or demonstrate where the bound becomes vacuous; do not repeat a finite aperture scan. Independent audit should check both endpoint signs, Schur bound and distinction between traction and outgoing energy. No old research, protected workflows, gates, manager board or schedules changed.