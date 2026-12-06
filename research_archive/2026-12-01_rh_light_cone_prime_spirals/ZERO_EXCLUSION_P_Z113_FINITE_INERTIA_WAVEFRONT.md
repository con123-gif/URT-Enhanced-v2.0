# P-Z113 — finite-inertia detector obstruction from exact arithmetic wavefronts
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; P1/G1 OPEN. Manager audit requested; no routine notification.

## Continuity
Read root AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, ZERO_EXCLUSION 9dcabf1b and BOARD through M119, including exact P-Z112 commit a42acd707f9e5ac292133739b1e2ca0fe76aab0d and P-Z107 commit a3a674eeb1f0c4633a7a2793b009f0e2f8d5dc6a. The latter requires increasingly many independent delay generators for fixed-delay wavefront networks; this note removes the fixed-network restriction but imposes a positive-inertia displacement readout instead. P-Z106 excluded collocated passive transfer by a work sign; here noncollocated ports, moving geometries and active drives with finite energy budgets are included under the stated kinetic-energy assumption. M119 concerns common-port blindness, not this singularity. Z1 and M2 already establish the exact kernel and transform. Earlier conversation summaries are accessible, not full originals or all auxiliary peer records. Latest unrelated Cathedral CI summary 2026-12-06 17:13:14Z run 47675298987, da5067c, predates this calculation; no old gates or files altered. No priority claim. NIST DLMF https://dlmf.nist.gov/36.14 discusses ideal ray caustics and diffraction smoothing; it is background, not evidence of a specific arithmetic law.

## Exact local detector restriction
Use dimensionless T, with measured clock t=t0*T, t0>0 seconds; candidate displacement q(t)=Q*h(t/t0), Q nonzero length. From the supplied K convolution (or M2), for x>=0,
K(x)=4u arccos(u)-2 sqrt(1-u²), u=exp(-x).
K(x)=2 sqrt(2x)+O(x^(3/2)), K'(x)=-4u arccos(u)+2u²/sqrt(1-u²)=sqrt(2/x)+O(sqrt(x)). The formula follows directly by substituting y=exp(-v) in the convolution, integrating the elementary arcsine antiderivative; equivalently differentiate the displayed kernel and use K(0)=0. h(T)=sum_{n<=exp T} a_n K(T-log n), a_n=totient(n)/n>0. On any sufficiently small right neighborhood of T_n=log n, the earlier terms are smooth, later terms are absent. Consequently h(T_n+x)-h(T_n)=2 sqrt(2) a_n sqrt(x)+O_n(x), h'(T_n+x)=sqrt(2) a_n/sqrt(x)+O_n(1). No interference of earlier wavefronts can cancel this coefficient. Each individual nonzero onset excludes h from H^1 on a neighborhood containing it (also on [0,epsilon] for n=1). This is independent of RH and any long-time tail bound.

Independent physical model: a localized mechanical detector of fixed positive mass m, or a readout coordinate with a positive effective inertia lower bound m, such that physical total energy bounds its kinetic energy m qdot²/2 from above, after subtracting a finite lower bound on other energy contributions. Allow arbitrary finite internal dynamics, conservative exchange, or external work with locally bounded available energy; require no collocated-port assumption. On finite intervals with available energy <= E_max, |qdot|<=sqrt(2E_max/m) almost everywhere, so q is Lipschitz. Even the weaker locally integrable kinetic-energy condition implies q in H^1_loc. Thus no such detector can exactly reproduce Q*h(t/t0). This is a regularity restriction, not a proof that every formal scalar scattering amplitude is impossible. An ideal massless output, nonlinear/singular readout coordinate, distribution-valued wavefield trace, infinite incident energy, vanishing effective inertia or an abstract impulse transfer is outside the theorem. A finite-energy impulse response to a mathematically ideal unit impulse is not assumed. The detector model is independent of primes; primes enter only the target compared against it.

At finite time resolution epsilon (dimensionless), the endpoint secant velocity has leading value (Q/t0)*2 sqrt(2) a_n/sqrt(epsilon). If the two endpoint displacements are reproduced exactly by a finite-inertia detector, the mean value bound demands E_max >= (m Q²/t0²)*(4 a_n²/epsilon+O_n(epsilon^(-1/2))). More generally if each displacement is measured with absolute error <=delta, use [max(0,|Q(h(T_n+epsilon)-h(T_n))|-2delta)/(t0 epsilon)]² times m/2 as an explicit lower bound. It is a necessary energy budget, not an assertion that the secant equals instantaneous velocity. The time resolution must be shorter than the next onset gap, and the asymptotics are at fixed n. This provides a calibrated measurement criterion, not a physical source of arithmetic onsets.

## Exact finite-resolution kinetic action coefficient
For fixed N choose disjoint right windows of lengths w_n=(log(n+1)-log n)/3, n<=N. Define D_N(epsilon)=sum_n int_epsilon^{w_n} |h'(T_n+x)|² dx for epsilon<min w_n. Locally the integrand is 2 a_n²/x+O_n(x^-1/2)+O_n(1), so
D_N(epsilon)=2 log(1/epsilon) sum_{n<=N} a_n²+O_N(1).
The truncated time integral of actual kinetic energy for the displacement target equals m Q²/(2t0) times D_N. It is action (energy*time), not accumulated dissipated energy. The O_N(1) is not claimed uniform as N grows. At fixed N, differences D_N(epsilon/100)-D_N(epsilon) approach 2 log(100) sum a_n²; finite nonzero arithmetic amplitudes merely set the coefficient. Interference cannot remove this ultraviolet divergence.

Also sum_{n<=N} a_n² ~ C N, where C=product_p (1-2/p²+1/p³)>0. Proof: a_n²=product_{p|n}(1-1/p)²=sum_{d|n} b(d), with b squarefree multiplicative, b(p)=-2/p+1/p². Since sum_d |b(d)|/d converges by Euler product, N^-1 sum_{d<=N} b(d) floor(N/d) tends by dominated convergence to sum b(d)/d=C. Thus the sequential limit (epsilon->0 at fixed N, then N->infty) of the log-divergence coefficient per onset is 2C. In terms of end-time T=log N, the coefficient grows as 2C exp T. No joint two-limit estimate asserted.

For generic independent onset shapes K_alpha(x)=2 sqrt(2) x^alpha exp(-x), alpha>0, a nonzero isolated onset has derivative ~2 sqrt(2) alpha x^(alpha-1). Local squared-velocity integral converges for alpha>1/2, logarithmically diverges for alpha=1/2, power diverges for alpha<1/2. Smooth background cross term is integrable for all alpha>0. In a hundredfold refinement shell [epsilon/100,epsilon], the kinetic action ratio between consecutive shells tends to 100^(1-2alpha). Thus the half exponent here is a generic local regularity threshold, not arithmetic critical-line selection, not the earlier prime-energy exponent and not a time decay law. A stronger uniform energy budget excludes any alpha<1 even when integrated kinetic energy is finite.

## Independently derived reciprocal physical control and test
Two identical semi-infinite taut strings of tension S and mass per length mu joined by a point mass m>0. Wave speed c=sqrt(S/mu), mechanical impedance Z=S/c. Incident displacement f(t-x/c) on left, reflected r(t+x/c), outgoing right q(t-x/c) in appropriate half-line coordinates; continuity q=f+r at x=0. Tension force difference at the mass gives m qddot+2Z qdot=2Z fdot. For initially resting signals, q(s)=f(s)/(1+m s/(2Z)). This is displacement, not a fitted frequency-domain response. Incident power Z fdot², reflected Z(qdot-fdot)² and transmitted Z qdot²; subtract outgoing powers to get m qdot qddot exactly. For any finite incident energy, mass kinetic energy cannot exceed that budget. If an idealized input had a square-root onset f=f0 sqrt(t) (infinite incident energy, only a formal benchmark), the convolution with exp(-t/tau)/tau, tau=m/(2Z), gives q~2 f0 t^(3/2)/(3tau), not a square-root displacement. Finite-energy input controls use e.g. smoothed ramps or alpha>1/2 with exponential envelopes. Physical prediction: independently measure m, Z, incident/reflected/transmitted velocities and q; vary m and rise time at fixed incident energy, compare actual q to the endpoint energy inequality. Do not use an ideal infinite-energy signal as a laboratory preparation. Generic alpha and weighted controls below test the target diagnostic, not actual hardware or autonomous arithmetic generation. A direct detector exclusion survives arbitrary topology changes if positive effective inertia and bounded energy hold. To avoid this obstruction an arithmetic theory would need a different observable map (e.g. a suitably smoothed field amplitude rather than a displacement). Such a map must be physically derived, not inserted to match H.

## Local numerical certificate (executed)
Container Python NumPy/SciPy: 18 final profile/size/exponent combinations, each two adjacent hundredfold shells with 64- and 96-node Gauss-Legendre quadrature in logarithmic distance from each onset. Arithmetic weights computed by gcd count; controls flat, generic power n^-0.3 and seeded uniform random weights, with alpha=.25,.5,.75 for flat. All final assertions passed. Two earlier sweeps with coarser shell endpoints failed the asymptotic ratio criterion for alpha=.75, N=256, because smooth-background cross terms still contribute; the first also subtracted nearly equal cumulative integrals. Final code integrates shells directly and uses smaller local x with log delays formed separately (no claim that this tiny resolution is achievable experimentally). At N=256, arithmetic shell slopes (normalized by log 100) 218.98296801 and 218.98318609 vs exact 218.98321032385; flat half slopes 512.00260127 and 512.00026013 vs 512; power half 42.07860501 and 42.07850520 vs 42.07849410485; random half 233.42053473 and 233.41957554 vs 233.41946896250. Flat .25 shell slopes 5.00307243e9 and 5.00307243e10; flat .75 4.59377410e-5 and 4.53140263e-6. Maximum relative 64/96 quadrature discrepancy <2.3e-15, not a certified error bound. The arithmetic half slope relative discrepancy on the finest shell <1.2e-7. Prescribed logarithmic onsets, finite N, selected control weights and extreme resolution are limitations. No independent time evolution or laboratory test. This is a local mathematical obstruction backed by a diagnostic, not a physical discovery of primes or a decisive rejection of all RH-as-physics hypotheses.

Executed final code:
~~~python
import numpy as np
from scipy.special import roots_legendre
from math import gcd
rng=np.random.default_rng(113)
for N in [16,64,256]:
 a=np.array([sum(gcd(k,n)==1 for k in range(1,n+1))/n for n in range(1,N+1)])
 logs=np.log(np.arange(1,N+1)); w=np.log1p(1/np.arange(1,N+1))/3
 profiles={'arithmetic':a,'flat':np.ones(N),'power':np.arange(1,N+1,dtype=float)**(-.3),'random':rng.uniform(.25,1,N)}
 for name,b in profiles.items():
  for alpha in ([.25,.5,.75] if name=='flat' else [.5]):
   def deriv(x):
    if name=='arithmetic':
     u=np.exp(-x); d=-np.expm1(-2*x);return -4*u*np.arctan2(np.sqrt(d),u)+2*u*u/np.sqrt(d)
    return 2*np.sqrt(2)*np.exp(-x)*x**(alpha-1)*(alpha-x)
   def integral(eps,order,upper=None):
    z,wt=roots_legendre(order);total=0.
    for i in range(N):
     lo,hi=np.log(eps),np.log(w[i] if upper is None else upper);x=np.exp((hi+lo)/2+(hi-lo)*z/2)
     delays=(logs[i]-logs[:i+1])[None,:]+x[:,None]
     v=deriv(delays)@b[:i+1]
     total+=(hi-lo)/2*np.sum(wt*x*v*v)
    return total
   eps=[1e-14,1e-16,1e-18];vals=np.array([integral(e,64,u) for u,e in zip(eps,eps[1:])]);ref=np.array([integral(e,96,u) for u,e in zip(eps,eps[1:])]);err=np.max(abs(vals-ref)/ref);assert err<1e-9
   slope=ref/np.log(100); expected=2*np.sum(b*b)
   if alpha==.5: assert abs(slope[-1]/expected-1)<.003
   elif alpha==.25: assert 9.8<slope[1]/slope[0]<10.2
   else: assert .09<slope[1]/slope[0]<.11
   print(N,name,alpha,'slope',slope,'expected half',expected,'ref',err)
~~~

RESUME HERE: P1/G1 open. Do not repeat cusp or finite-delay count diagnostics. Investigate actual finite-energy autonomous generation of multiple causal return scales in a new physical model, or a physically derived field (not displacement) readout whose wavefront amplitudes can be calibrated independently. Check M16–29 and existing scattering lane before geodesic proposals. Manager audit requested through this owned note. No old gate, schedule, workflow, registry or prior archive edit.
