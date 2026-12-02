# PSI19 — 2026-12-02 — local ballistic wave transport generates a continuous logarithmic scale; the half threshold is tunable

Owner: Spiral Interactions; manager handoff. P1 OPEN; scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Preflight: root AGENTS (8db0201d), continuity protocol, BOARD (fe81356a; M25 assignment to dynamically generated scale coordinate), owned SPIRAL_INTERACTIONS (8fe46437, PSI18), LOG_TIME headings and relevant text, supplied conversations. Prior PSI16 logarithmic mediator window and PSI18 rotation selection are distinct. LOG_TIME L28–31 deal with local nonlinear phase, not this transport measurement. Other Cathedral queues/gates and full historical transcripts not reread for separate mission. No protected workflow or peer-file changes. Literature check: the nearest-neighbor continuous-time quantum walk arcsine weak limit is already known (N. Konno, Phys Rev E 72 026113, 2005, https://doi.org/10.1103/PhysRevE.72.026113); no novelty claim for that theorem.

## Independent Hamiltonian and local scale transport

Infinite uniform lattice, spacing a, hopping energy J; dimensionless time t=J t_phys/hbar, momentum k dimensionless, velocity in aJ/hbar. Complex wave amplitude psi_j evolves by i d_t psi=H psi, with H psi_j=sum_{d=1}^D h_d(psi_{j+d}+psi_{j-d}-2psi_j), real h_d. A constant spectral shift can ensure positive energy for arbitrary signed control couplings without changing intensity or current. Norm and <H> exactly conserved. This is a local finite-range one-particle wave / coupled-mode Hamiltonian, not strict relativistic propagation. No arithmetic labels, primes, zeta or phi enter dynamics.

Dispersion E(k)=2 sum h_d(cos(dk)-1), v(k)=E'(k). For normalized initial Fourier amplitude A(k), position law X_t/t converges weakly to v(K) with K density |A(k)|²/(2pi): characteristic function is the integral of conjugate A(k) A(k-u/t) exp(i t[E(k)-E(k-u/t)]), tending to integral |A|² exp(i u v(k)) by smooth bounded derivative and translation continuity in L². Absolute velocity R=|v(K)|; if E is nonconstant analytic with finitely many stationary points, no atom at R=0. Consequently log(|X_t|/t), with zero-site mass omitted, converges in distribution to log R by the mapping theorem (zero-site probability tends to zero). Thus log |X_t| shifts by log t with a stationary continuous profile; this is spatial dilation of an evolving wave packet, not a logarithmic temporal eigenfrequency spectrum.

Independently measure local signed bond current J_{j->j+d}=2 Im(conj(psi_{j+d}) h_d psi_j). The exact lattice continuity law yields d_t sum f_j |psi_j|² = sum_{j,d} J_{j->j+d}(f_{j+d}-f_j) for fixed window. For a smooth outward co-moving window f_j=F(|j|/t), the extra kinematic term is -t^-1 sum r_j F'(r_j)|psi_j|², r_j=|j|/t. Therefore t times outward bond flux minus that weighted density is exactly t d_t window mass. This signed current is a separate observable, not inferred from the histogram. Numerical convergence of its residual below is specific to these preparations, not inferred solely from weak convergence.

## Critical exponent depends on independently controllable band and input

If near each velocity zero k0, v(k)~c(k-k0)^m and A(k)~b(k-k0)^ell (finite orders), the contribution to P(R<epsilon) scales as epsilon^((2ell+1)/m). For finitely many zeros with nonzero leading coefficients, the minimum exponent alpha dominates, all terms positive. Hence the limiting inverse-speed intensity moment integral |A|² |v|^(-2sigma) dk/(2pi) is finite for sigma<alpha/2, divergent for sigma>=alpha/2, logarithmically at equality. This is a postprocessed inverse-speed moment of conserved wave norm, not the energy itself, and has no claim of equivalence to RH. At finite t the zero-site inverse moment is not defined; take the ballistic limit first at fixed positive speed cutoff, then remove cutoff.

Take E(k)=(1-cos k)^p, p=1,2,3 (finite-range hopping, orders m=1,3,5 at k=0, and m=1 at pi). Point injection A=1 yields sigma_c=1/2,1/6,1/10 respectively. Odd injection A=-i sqrt(2) sin k yields sigma_c=3/2,1/2,3/10. The latter is a coherent spatial antisymmetric preparation, with a genuine amplitude zero, not random cancellation. Thus even identical autonomous dispersion and conservation do not protect the half exponent against changing the initial state. Generic random finite-range dispersions typically restore simple stationary points and half threshold for point injection; sampled examples below. No tuning to arithmetic.

Nearest neighbor point injection: R=|sin K|, K uniform. Log-scale Fourier/Mellin readout M(omega)=E[R^(i omega)]=Gamma((1+i omega)/2)/(sqrt(pi) Gamma(1+i omega/2)), obtained by beta integral. Gamma absolute-square identities yield |M|²=tanh(pi omega/2)/(pi omega/2), continuous and strictly decreasing for omega>0 since sinh(2x)>2x. No golden-frequency peak; omega_phi=2pi/log(phi) evaluated only after dynamics. This is the spatial log-radius characteristic function, not the temporal spectral density. Distinct scale frequency phases interfere with a continuous measure, no prime-log hierarchy. Golden phase does not select a discrete line here.

## Executed local numerical certificate

Python NumPy/SciPy, exit 0, exact Fourier propagator on 65536 sites, t=200,800,2400 for 3 bands x 2 inputs (18 states); 2^20 midpoint momentum grid. Six seeded random hopping controls for limiting CDF (not additional evolved trajectories). No CI/laboratory claim. Wrap-edge probability <1e-16 in all evolved states. Maximum norm, energy (normalized by max(1,|E0|)), bond-vs-direct continuity residual respectively 4.44e-16,6.66e-16,6.07e-17. Low-speed CDF slopes measured over first 6 of 13 logarithmic cutoffs from .001 to .1 times max speed, not asymptotic proofs. Point/odd slopes: p1 .999764/2.999293, p2 .341668/1.001291, p3 .208765/.600137. Random point slopes .999969,.999833,.999679,.999229,1.000536,.999971. At t=2400 max CDF errors (16 cutoffs .03.. .8 times max speed) in p1 point/odd, p2 point/odd, p3 point/odd order: .0002614,.0001096,.0002049,.0001136,.0000731,.0000384. Measured t*current versus kinematic term at t=2400 respectively .374227,.2051092,.3099464,.367998,.2631545,.3436817, each agrees at printed 7-decimal resolution; max relative error at t=200 1.24e-5. For p1 point, frequencies (1,4,2pi/log(phi),20), measured log Fourier magnitudes at t=2400 (.7642212,.3991749,.2211412,.1778165), exact (.7641186,.3989409,.2208098,.1784124). Finite spatial cutoff/time and zero-site omission cause differences. These are actual model calculations, not empirical observations.

Executed reproduction:
~~~python
import numpy as np
from scipy.special import ndtr
N=65536
k=2*np.pi*np.fft.fftfreq(N); x=np.rint(np.fft.fftfreq(N)*N).astype(int)
q=2*np.pi*(np.arange(2**20)+.5)/2**20-np.pi
rng=np.random.default_rng(20261202)
models={'quadratic':[-.5], 'quartic':[-1,.25], 'sextic':[-1.875,.75,-.125]}
for i in range(6):models[f'random{i}']=list(rng.uniform(-.6,.6,3))
def disp(k,h):return sum(2*a*(np.cos(d*k)-1) for d,a in enumerate(h,1))
def vel(k,h):return sum(-2*d*a*np.sin(d*k) for d,a in enumerate(h,1))
def amp(k,odd):return -1j*np.sqrt(2)*np.sin(k) if odd else np.ones_like(k)
def wave(k,x,h,t,odd):return np.fft.ifft(amp(k,odd)*np.exp(-1j*t*disp(k,h)))
def cdf(v,w,eps):return np.array([w[v<e].sum()/len(v) for e in eps])
def slope(e,c):return np.polyfit(np.log(e),np.log(c),1)[0]
maxnorm=maxenergy=maxcontinuity=0.
for name,h in models.items():
 v=abs(vel(q,h)); vm=v.max(); e=vm*np.geomspace(1e-3,1e-1,13)
 for odd in ([False,True] if not name.startswith('random') else [False]):
  w=abs(amp(q,odd))**2; exact=cdf(v,w,e); sl=slope(e[:6],exact[:6]); print('CDF',name,odd,'low slope',round(sl,6),'range',exact[0],exact[-1])
  if name=='quadratic':assert abs(sl-(3 if odd else 1))<.015
  if name=='quartic':assert abs(sl-(1 if odd else 1/3))<.07
  if name=='sextic':assert abs(sl-(.6 if odd else .2))<.08
  if name.startswith('random'):continue
  for t in [200.,800.,2400.]:
   z=wave(k,x,h,t,odd); p=abs(z)**2; D=disp(k,h); a=amp(k,odd); H=np.fft.ifft(D*np.fft.fft(z)); E0=np.mean(abs(a)**2*D); err=abs(np.vdot(z,H).real-E0)/max(1,abs(E0)); maxenergy=max(maxenergy,err);maxnorm=max(maxnorm,abs(p.sum()-1))
   e2=vm*np.geomspace(.03,.8,16); cp=np.array([p[abs(x)/t<s].sum() for s in e2]); ca=cdf(v,w,e2)
   r=abs(x)/t; R=.5*vm; width=.08*vm; f=ndtr((r-R)/width); fp=np.exp(-.5*((r-R)/width)**2)/(np.sqrt(2*np.pi)*width)
   bond=0.
   for d,b in enumerate(h,1):
    J=2*np.imag(np.conj(np.roll(z,-d))*b*z)
    bond+=np.sum(J*(np.roll(f,-d)-f))
   direct=np.sum(f*2*np.real(np.conj(z)*(-1j*H)));maxcontinuity=max(maxcontinuity,abs(direct-bond)); adv=np.sum(r*fp*p)
   tail=p[abs(x)>.9*N/2].sum();assert tail<1e-16
   print('wave',name,odd,t,'cdf maxerr',round(max(abs(cp-ca)),7),'t flux',round(t*bond,7),'adv',round(adv,7),'relative',round(abs(t*bond-adv)/max(adv,1e-20),7))
   if name=='quadratic' and not odd:
    omega=np.array([1.,4.,2*np.pi/np.log((1+np.sqrt(5))/2),20.]); valid=x!=0
    m=np.array([sum(p[valid]*np.exp(1j*o*np.log(abs(x[valid])/t))) for o in omega]); target=np.sqrt(np.tanh(np.pi*omega/2)/(np.pi*omega/2)); print('log Fourier abs',np.round(abs(m),7),'exact',np.round(target,7))
 print('')
print('max norm energy continuity residual',maxnorm,maxenergy,maxcontinuity)
assert max(maxnorm,maxenergy,maxcontinuity)<1e-11
~~~

## Falsifiable physical prediction and handoff

A long reciprocal coupled-wave array with independently measured first/second/third-neighbor hoppings and phase-controlled two-site odd launch can distinguish band-flatness from preparation-dependent low-velocity suppression. Measure intensity histograms and bond phase/current independently; normalize distances by propagation time; vary the slow-speed aperture and extrapolate only in the resolved ballistic regime. Predicted CDF exponents and inverse-speed thresholds above shift even with norm conservation intact. For higher-order zeros, any small generic curvature rounds the asymptotic exponent to the simple-zero class, unless another degeneracy survives. The resulting crossover needs independent band calibration. Real finite array boundaries, loss, nonlinearities and preparation mismatch not included. No prime selector or RH law; not a substantial discovery notification. Manager may use this as a negative control distinguishing a logarithmic spatial transport coordinate from actual logarithmic mode frequencies, and a detector moment from energy. RESUME HERE: retire free ballistic dilation as sufficient; next investigate reciprocal local nonlinear scale transfer with actual feedback to the scale coordinate (not another stationary band scan), subject to fresh manager assignment and avoid overlap with critical-threshold forced flux lane.
