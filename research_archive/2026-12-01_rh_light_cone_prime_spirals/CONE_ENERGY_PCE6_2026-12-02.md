# PCE6 — a conservative logarithmic trap has a thermal spectral threshold without prime structure
2026-12-02 UTC. Internal handoff to RH Light Cone Manager. Read AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through P-M6 and prior PCE5 commit 5e7b5ed6597f6869d80b7c28a5a5c289567e50e3. PCE4/5 rotor Hessian already executed, no repeat. Board P-M2 previously tested quantum log-trap level counts and kinematic mixing; this is a DISTINCT classical canonical time-correlation and physical frequency-weight calculation, not another eigenvalue fit. P-M6 passive spring transverse kernel and prime spiral ensemble lane address different models (this trap has a noncompact energy-dependent period, not compact rotors). Existing conversation recovery is limited to supplied context and board. No old project, board, gate or workflow changes. Status: exact model derivation, local executed finite quadrature, independent audit and physical identification pending. No novelty claim for logarithmic oscillators (Campisi, Zhan, Talkner, Hänggi, PRL 108 250601 (2012), https://doi.org/10.1103/PhysRevLett.108.250601); our specific signed coordinate readout is derived below.

## Model, physical prediction and threshold
Take a particle of mass m in an attractive logarithmic trap V(x)=g log(sqrt(1+(x/a)^2)), g>0. This is the potential along a straight guide displaced by a from a long charged line, with charge product sign chosen attractive. Ideal guide constraints do no work; infinite line and perfect confinement along the guide are approximations. Time unit a sqrt(m/g), energy unit g, dimensionless inverse temperature b=g/(k_B Tphys), x in units a, momentum in sqrt(mg). Dimensionless H=p²/2+0.5 log(1+x²), stable at origin and conservative, every finite positive energy orbit bounded. Canonical ensemble is stationary, not an ergodicity assertion about one particle; prepare independently distributed orbits with uniform time phases. Distinguish physical temperature from log-time T. No primes, golden ratio or zeta input.

Turning point A=sqrt(exp(2E)-1). The full classical period P(E)=4 A integral_0^1 [2(E-V(Au))]^(-1/2) du. Divide by exp(E): integrand tends to (-2 log u)^(-1/2). For A>=1, log((1+A²)/(1+A²u²)) >= A²(1-u²)/(1+A²) >= (1-u²)/2 (log(1+x)>=x/(1+x)), giving an integrable majorant. Hence P(E)~C exp(E), C=4 sqrt(pi/2); dimensionless angular fundamental Omega(E)~B exp(-E), B=2pi/C. This is a REAL TIME oscillation clock, not energy levels relabeled as frequencies. Density of states int dx dp delta(E-H)=P(E), obtained by doing p integral over both signs. Canonical partition function Z(b)=sqrt(2pi/b)*sqrt(pi)*Gamma((b-1)/2)/Gamma(b/2), finite iff b>1 (integrate momentum and position separately). Thus energy normalizability threshold is entirely due to real-space phase volume. It occurs at b=1, NOT a universal zeta half-line. Setting b=2sigma reproduces a formal half-line threshold by convention only. Stable finite-energy trajectories persist even when the infinite canonical ensemble is nonnormalizable.

Observable S(t)=sign(x(t)), a signed two-region occupancy readout. Reflection symmetry makes each sign occupy half of the period, so for uniform time phase its conditional autocorrelation is sum over odd j>=1 of 8/(pi² j²) cos(j Omega(E)t). This follows from the square wave Fourier series with mean zero, total weight 1. The positive angular-frequency probability measure (one-sided cosine convention) for canonical initial states is
  F_b(w)=Z^-1 sum_{j odd>=1} [8/(pi² j²)] int_{j Omega(E)<=w} P(E) exp(-bE) dE.
For small w>0, since Omega(E)~B exp(-E), and the frequency is positive and bounded away from 0 on any compact E interval (including E=0 by the harmonic limit), the fundamental contribution int_{Omega(E)<=w} P exp(-bE) ~ C/(b-1)*(w/B)^(b-1), by sandwiching threshold E between log((1+-eps)B/w). The same squeeze is uniform for w/j<=w as w->0, permitting summation. Therefore for b>1:
  F_b(w) ~ [8 C/(pi² Z(b)(b-1))] (1-2^(-b-1)) zeta(b+1) (w/B)^(b-1).
Zeta here is an ordinary positive real harmonic sum; the factor is not an arithmetic input and does not measure primes or zeros. In particular F_b is continuous at 0, not a discrete zeta mode spectrum. For b down to 1 the spectrum puts its weight at progressively lower physical frequencies, but the normalized ensemble ceases to exist at b=1. This is a candidate physical observable of a critical thermal threshold; the exponent can be varied continuously by independently changing temperature. The signed occupancy is not signed energy flux and no indefinite wave energy is implied. The measure is positive because it is an autocorrelation, not because RH was assumed.

Controls: replace V by (exp(p l)-1)/p, l=0.5 log(1+x²), p=.5. All b>0 normalize; P ~ const A^(1-p/2), E~A^p/p, so low-frequency weight is stretched-exponentially suppressed (at most polynomial factor times exp(-c b w^(-p/(1-p/2)))), not a log-trap power. Also perturb V=f(l)=l+0.06 sum_k [sin(k l+phase_k)-sin(phase_k)] for k=.7,1.3,2.1; bounded random phase, derivative >=.754>0, no selected prime frequencies. Then V-l bounded and f' bounded above/below, so by period integral P comparable to exp(E), Omega comparable to exp(-E), and F_b(w) comparable to w^(b-1) with bounded modulation. Same normalizability threshold, same exponent in log-log limit; ordered log trap is not necessary for it. This is a scoped counterexample to interpreting a physical threshold and a zeta factor as evidence of RH, not a decisive falsification of RH-as-law.

## Local executed physical-model quadrature
OPENBLAS_NUM_THREADS=1 python /tmp/pce6.py, exit 0. Six potentials, five b each, four frequency cutoffs, 120 spectral cumulative evaluations; 5 exact Z comparisons relative error <2e-6, 5 high-energy period limit checks rel error <1e-4. No stochastic orbit/time integration or material measurement; phase-average exact reduction used. Midpoint turning-log grid spacing .004, 0<l<160, 256 Gauss-Legendre nodes for period. Harmonic cutoff 2001: replace cumulative by 1 beyond cutoff, excess <= sum odd j>2001 of 8/(pi²j²) <0.000203, actual excess further weighted by rare high-energy states. Tail l>=160 in log control at b>=1.1 exponentially small, near b=1 would require extension. Coarse repeat: 128 nodes, .008 grid, initially failed too strict fine-grid Z tolerance at b=2 (3.76e-6); changed only coarse check to 1e-5 and completed all controls. No concealment of initial failure; no interval arithmetic. At b=2.5 coarse/fine F(1e-4) 5.1907153e-7 / 5.2212212e-7. Values:
b    F(.1)          F(.01)         F(.001)        F(.0001)       last-decade slope
1.1  .74064467      .587569        .46680494      .37075038      .100053843
1.25 .47881143      .2684051       .15100654      .084890003     .250139194
1.5  .23761706      .074671759     .023637486     .0074698532    .500289219
2    .061947389     .0061195592    .00061333584   .000061248771  1.000600962
2.5  .016783956     .00052137123   .000016545779  5.2212212e-7  1.500915131
At .0001 exact asymptotic ratio F/pred rounded [1,1,1,1.0001,1.0002]. Power control b=1.5 F(.1)=2.2276747e-5, F(.01)=5.3544739e-29, F(.001)=5.9640044e-142; .0001 underflow/truncation, NOT an exact zero. Random control b=1.5 slopes over last decade [.50733256,.49550453,.54736931,.52562758]; F(.0001) [.0077339131,.0073428713,.0070821806,.0071270894]. No statistical universality claim beyond analytic comparability. Physical test: independently measure g,a,m and initial bath temperature, disconnect bath and measure phase-averaged left/right occupancy spectrum across many independently prepared orbits. Compare varying b, power trap and bounded force-ripple controls. Finite trap length truncates slow orbits, finite observation time limits spectral resolution, interactions may invalidate independent-particle preparation. In dimensionful angular units replace w by w a sqrt(m/g). No lab evidence. P1 remains OPEN; no user notification.

Executed fine-grid reproduction:
~~~python
import numpy as np
from scipy.special import gamma,zeta,roots_legendre
z,w=roots_legendre(256);th=(z+1)*np.pi/4;w=w*np.pi/4;u=np.sin(th);c=np.cos(th)
l=np.arange(.002,160.002,.004); a=-np.expm1(-2*l); logA=l+.5*np.log(a)
d=-.5*np.log1p(-a[:,None]*c[None,:]**2)
def get(kind,seed=0):
 if kind=='log': E=l;de=d;der=np.ones_like(l)
 elif kind=='power':
  p=.5; E=np.expm1(p*l)/p;de=np.exp(p*l[:,None])*(-np.expm1(-p*d))/p;der=np.exp(p*l)
 elif kind=='random':
  rng=np.random.default_rng(seed);freq=np.array([.7,1.3,2.1]);phase=rng.uniform(0,2*np.pi,3);amp=.06
  E=l.copy();de=d.copy();der=np.ones_like(l)
  for k,b in zip(freq,phase):
   E+=amp*(np.sin(k*l+b)-np.sin(b));der+=amp*k*np.cos(k*l+b)
   de+=2*amp*np.cos(k*(l[:,None]-d/2)+b)*np.sin(k*d/2)
 else:raise ValueError(kind)
 assert np.all(de>0) and np.all(der>0)
 logP=np.log(4)+logA+np.log((c/np.sqrt(2*de))@w)
 return E,der,logP
j=np.arange(1,2002,2);cum=np.r_[0,np.cumsum(8/(np.pi*j)**2)]
for kind,seed in [('log',0),('power',0),('random',1),('random',2),('random',3),('random',4)]:
 E,der,logP=get(kind,seed);logOm=np.log(2*np.pi)-logP
 for beta in [1.1,1.25,1.5,2.0,2.5]:
  mass=np.exp(logP-beta*E)*der*.004; Z=mass.sum(); vals=[];pred=[]
  Zexact=np.sqrt(2*np.pi/beta)*np.sqrt(np.pi)*gamma((beta-1)/2)/gamma(beta/2)
  C=4*np.sqrt(np.pi/2); B=2*np.pi/C; alpha=beta-1
  for cut in [1e-1,1e-2,1e-3,1e-4]:
   ratio=np.exp(np.clip(np.log(cut)-logOm,-745,30));idx=np.searchsorted(j,ratio,side='right');f=cum[idx];f=np.where(ratio>2001,1.,f)
   vals.append(np.dot(mass,f)/Z)
   pred.append(C/(Zexact*alpha)*(cut/B)**alpha*8/np.pi**2*(1-2**(-alpha-2))*zeta(alpha+2,1))
  if kind=='log':
   assert abs(Z/Zexact-1)<2e-6,(beta,Z,Zexact)
   assert abs(np.exp(logP[-1]-l[-1])/C-1)<1e-4
  print(kind,seed,beta,'Z',round(Z,8),'F', ['%.8g'%v for v in vals],'asym ratio', ['%.5g'%(v/p) for v,p in zip(vals,pred)] if kind=='log' else '', 'slope',np.log(vals[-2]/vals[-1])/np.log(10) if vals[-1]>0 else None)
~~~

RESUME HERE: manager audit analytic observable and distinguish phase-volume threshold from RH. Do not repeat equilibrium power-law sweeps. Next question: can a local conservative interaction between two such independently calibrated traps produce a measurable cross-spectrum whose nontrivial frequency selection survives randomized log-force controls? Coordinate with prime spiral ensemble specialist before doing that; if overlapping, instead derive finite physical confinement cutoff on this observable without asserting arithmetic. Preserve all prior evidence.
