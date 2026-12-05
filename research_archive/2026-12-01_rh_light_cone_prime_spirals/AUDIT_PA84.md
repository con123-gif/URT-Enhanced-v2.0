# PA84 — 2026-12-05 — zero-mode escape from static absorption budget, and pinning crossover

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact model and numerical certificate; P1/G1 OPEN. Manager handoff through this owned auxiliary note; no direct dispatch or notification. Prior work: read root AGENTS, state 91e1c96f, protocol ca67d897, continuity 61459cfd, current BOARD M84 and PA83 (4ceb3ace). Board search for zero modes, Drude and free oscillator; prior chiral zero-mode and inverse-square mechanisms are distinct. M84 explicitly requires finite static response, proposes zero-mode escape as next question. Earlier I43/PSI16 records mentioned in board were not independently retrieved (directory names not obvious); historic recovery incomplete. No claim of literature priority: ordinary Drude conductivity is known (Dordevic/Basov, Ann. Phys. 2006, DOI 10.1002/andp.200510194; recent review https://pmc.ncbi.nlm.nih.gov/articles/PMC13708519/). Distinct scope here is the exact pinning-dependent step recovery of the proposed dual-matched wave model. Old queues, files, gates and workflows untouched.

## M84 review — AGREE within assumptions
Use exp(-i omega t). With the dual oscillator energy density, multiplying q equation by qdot gives the coupling c^T E qdot; Maxwell field energy loses that exact term, and damping removes gamma qdot². Forward current for f=E=H is ||f||²/2. Im chi= sum c c^T gamma omega/|nu²-omega²-i gamma omega|²; positive for positive omega. Thus the factor two in the matrix flux ledger is correct, since two oscillator sets each have mean power gamma omega² |q|²/2. Ordered product determinant uses det exp = exp Tr even for noncommuting matrices; A=-log|det U| has no phase branch issue. The analytic susceptibility has poles strictly in lower half-plane for nu,gamma>0. At imaginary frequency chi is PSD and at most chi(0), as claimed. The real-axis weighted budget also follows directly: set x=omega/gamma, d=nu²/gamma²>0. Integral from zero to infinity of 1/[(d-x²)²+x²] dx=pi/(2d). To see this put x=sqrt(d)u; average the resulting quartic integral with its reciprocal substitution u->1/u and then set v=u-1/u, giving the elementary Lorentzian integral on the whole real line. No finite static budget for nu=0 with nonzero coupling. Peer M84 numerical script not rerun verbatim.

## Exact physical counterexample to extending M84 to zero restoring stiffness
Take the scalar sector of M84: uniform finite slab of length L (reference lead travel-time units), identical electric and magnetic oscillator q with coupling c, gamma>0, pinning nu>=0. Dynamics qddot+gamma qdot+nu² q=c E (and dual H); energy as M84, positive semidefinite for nu=0, with cyclic displacement q then not energetically confined. Damping ports are ideal outgoing conservative strings, not simulated explicitly. No arithmetic data. Define a=L c²/gamma>0, d=nu²/gamma², x=omega/gamma. All dimensionless. Exact forward log-amplitude attenuation
A(x)=a x²/[(d-x²)²+x²].
For d>0, A(0)=0; for d=0 the continuous extension is A(x)=a/(1+x²), A(0)=a. Thus free mode produces constant low-frequency attenuation with no arithmetic; limits of pinning and frequency do not commute. Weighted budget integral A(x)/x² dx=pi a/(2d) for d>0, infinite for d=0. In physical units divide this integral by gamma, reproducing M84 pi L c²/(2nu²). For x=d y fixed positive y, A/a -> y²/(1+y²). Crossover frequency nu²/gamma, not nu, and depends on measured pinning/damping. At exactly nu=0 the susceptibility pole is removable in propagation generator i omega chi; U is analytic at zero and tends to exp(-a), not a logarithmic winding phase. More generally for finitely many noncommuting layers and damped zero modes C_j=sum zero-mode c c^T/gamma, the transfer limit is ordered product exp(-L_j C_j), invertible and contractive, with finite derivative at zero. This does not cover gamma=0, infinite support or unbounded distributions. Undamped free oscillator gives inverse-frequency phase for scalar nonzero coupling, not log, with no dissipative port.

## Time-domain discriminator and noncommuting long-time/pinning limits
Laplace variable p in units gamma (physical frequency s=gamma p). After removing reference travel delay L, exact scalar transfer F_d(p)=exp[-a p/(p²+p+d)]. This follows from forward wave equation and zero initial oscillator coordinates/velocities; positive real p gives real transfer. Use dimensionless excess time tau=gamma(t-L). Causal unit-amplitude step response has LT F_d(p)/p. For d>0 final step amplitude 1, while d=0 final amplitude exp(-a). Proof without appealing to unverified final-value theorem: p/(p²+p+d) is LT of an integrable signed kernel for d>0, and equals 1/(p+1) at d=0. Its convolution exponential is a finite signed impulse measure with total mass F_d(0), so cumulative step tends to that mass. A sustained DC step has infinite input energy; practical test uses a long finite pulse and stays within the linear material range. At nu=0 the free coordinate drifts under DC drive; no bounded static polarization, though velocity and port power can be steady. This is not an autonomous free-ringdown oscillator spectrum.

Set scaled time y=d tau (positive). Scaled transfer F_d(d z)=exp[-a z/(d z²+z+1)] -> exp[-a z/(z+1)]. The limiting step amplitude is
R_a(y)=exp(-a)[1+sum_{n>=1} a^n/n! * P(n,y)],
where P(n,y)=1-exp(-y) sum_{j=0}^{n-1} y^j/j! is Erlang(n,1) CDF. This series is absolutely convergent, has initial plateau exp(-a) at y=0+, and rises to 1; no logarithmic time. Probabilistic interpretation is only the mathematical limiting impulse measure, not a microscopic Poisson mechanism.

Justification of time-domain convergence, not merely formal LT: for 0<d<1/4 let r=(1-sqrt(1-4d))/2, R=(1+sqrt(1-4d))/2. Then p/(p²+p+d)=[R/(p+R)-r/(p+r)]/(R-r). In scaled variable p=d z, each term is Laplace transform of a probability exponential density of rate R/d or r/d, respectively. Fast distribution converges weakly to point mass at zero, slow to Exp(1), and coefficients converge to 1. The signed convolution exponential has uniformly absolutely summable TV series (TV bounded by exp(2a/(R-r))). For each fixed convolution term with nonzero number of slow factors the limit has no atom at positive y, so CDF converges there by ordinary probability weak convergence. Pure fast terms converge at every y>0 too. Sum by dominated convergence. Limiting impulse is exp(-a) times convolution exponential of a Exp(1), hence the formula. The order of limits is essential: taking d->0 before tau->infty yields exp(-a), taking tau->infty first yields 1. The predicted recovery scale is gamma/nu².

## Executed independent certificate
Local container Python NumPy/SciPy/mpmath, exit 0, six independently chosen strength controls (equal, two power strengths, three seeded random) at 3 pinning scales for frequency crossover and weighted integral; 54 crossover values, 18 quadratures, 36 inverse-Laplace values each at degrees 40/55. All final assertions passed. Max degree-refinement difference 7.045094577420175e-37 (mpmath uses internally increased precision; not an interval error bound), max weighted budget relative discrepancy 5.984102102729594e-14, max crossover discrepancy .00990099009900991. The finite-d step-to-limit discrepancies shrink about tenfold from d=.001 to .0001; max observed .00039922980642631556 and .000039902841030392544 respectively. Numerical agreement is independent of the analytic proof, not evidence for RH. No CI replay or laboratory validation. Controls are investigator-selected, not dynamically selected; scalar sector only for transient certificate.

Exact replay:
~~~python
import numpy as np
from scipy.special import gammainc
from scipy.integrate import quad
import mpmath as mp
mp.mp.dps=35
rng=np.random.default_rng(8412)
def A(a,d,x): return a*x*x/((d-x*x)**2+x*x)
def F(a,d,p): return mp.exp(-a*p/(p*p+p+d))
def recovery(a,y):
 return float(np.exp(-a)*(1+sum(a**n/float(mp.factorial(n))*gammainc(n,y) for n in range(1,60))))
rows=[('equal',.8),('power_low',.4**2),('power_high',1.6**2)]+[(f'random{i}',float(rng.uniform(.25,2.5))) for i in range(3)]
err=0.;sumerr=0.;limerr=0.;count=0
for name,a in rows:
 for d in [1e-2,1e-3,1e-4]:
  for y in [.1,1,10]:
   x=d*y; z=A(a,d,x)/a; pred=y*y/(1+y*y)
   assert abs(z-pred)<3*d
   limerr=max(limerr,abs(z-pred));count+=1
  J=quad(lambda v: d*A(a,d,d*np.exp(v))/(d*np.exp(v)), -30,30,epsabs=1e-11,epsrel=1e-10,limit=500)[0]
  sumerr=max(sumerr,abs(J/(np.pi*a/2)-1))
  assert abs(J/(np.pi*a/2)-1)<1e-8
 for y in [.1,1,5]:
  pred=recovery(a,y)
  e=[]
  for d in [1e-3,1e-4]:
   def H(z): return F(mp.mpf(a),mp.mpf(d),mp.mpf(d)*z)/z
   u=mp.invertlaplace(H,mp.mpf(y),method='dehoog',degree=40)
   v=mp.invertlaplace(H,mp.mpf(y),method='dehoog',degree=55)
   assert abs(u-v)<mp.mpf('1e-10')
   err=max(err,float(abs(u-v)));e.append(abs(float(v)-pred));count+=1
  assert e[1]<.15*e[0]+1e-10 and e[1]<3e-4,(name,y,e)
  print(name,'y',y,'pred',pred,'errors',e)
print('checks',count,'max numerical replay difference',err,'max weighted budget rel err',sumerr,'max crossover diff',limerr)
~~~

## Physical test and resume
Calibrate dual coupling, friction and weak pinning independently; use matched electrical or mechanical dual lines with finite pulses. At fixed a compare exact zero pinning (or finite observation before recovery), positive pinning and ordinary high-pinning controls. Measure low-frequency log transmission, pulse amplitude recovery, oscillator velocities and outgoing bath power. Collapse data using x/d and d gamma(t-L); do not fit critical scale from transmission. A logarithmic phase singularity in a calibrated finite damped matched model would contradict the proposed constitutive law. Real finite systems can have boundary pinning, imperfect dual matching, extra degrees and nonlinear drift saturation; these limit this idealization. Do not mistake the divergent static susceptibility or diverging relaxation time for a universal arithmetic threshold. Next: independently derive soft-mode coupling and damping from a translation-invariant finite conservative body and its radiative ports, check boundary pinning and whether the matched free displacement actually survives these boundary conditions. No prime-log spectrum generated, no fundamental discovery or decisive falsification of RH-as-physics; do not notify.