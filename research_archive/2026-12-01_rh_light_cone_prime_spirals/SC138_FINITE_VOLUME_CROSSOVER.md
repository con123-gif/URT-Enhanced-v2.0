# SC138 — finite-volume parity crossover in threshold wave conversion

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped leading-order model; P1/G1 OPEN. Manager handoff below. Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity and native summary requested/read (output truncated), computation b5cf0ec0 and board a6576808 (M139 bulk kick transport is distinct). SC137 original commit 1812346c3b7e8dd8eee32b3f3fade8998b827b7b fetched including derivation/code. SC136 discrete threshold and SC137 continuum threshold are prior reported results, not independently reexecuted here. Full historical transcripts, all old archives and independent audit not recovered. No native gates, registry, workflows, other lanes or schedules changed.

## Derivation and physical discriminator

Retain SC137's positive reciprocal two-field Hamiltonian with common speed and light rest frequency normalized to one, heavy rest frequency M=2, and smooth compact input a(k) supported [1,4]. On a periodic ring of dimensionless circumference L let d=2*pi/L. Use light Fourier coefficients d*a(k) at k in d*Z (the continuum packet discretization, not fixed plane wave amplitude as L changes). At q=5 (h=q/2=2.5) the difference-frequency source vanishes by support. Choose d=h/(N+theta) with theta=0 or 1/2; q is a permitted mode, and k=h+d*(j+theta). The heavy resonant quadrature divided by d, at leading order in g, is exactly
B_d=-d*t sum_j a(h+x_j)a(h-x_j) f(t delta(x_j)),
x_j=d*(j+theta), delta(x)=sqrt(1+(h+x)^2)+sqrt(1+(h-x)^2)-2sqrt(1+h^2),
f(z)=int_0^1 exp(-i z v)dv=exp(-iz/2)sinc(z/2), sinc here unnormalized.
The complementary quadrature with sum detuning is bounded uniformly after division by d. Parseval ring energy in q and -q, using dx/(2*pi), is g^2*d*(|B_d|^2+|complement|^2)/2 at leading order. Light energy proportional to d sum 4 omega^2 |a|^2 (factor 1/2 for this spatial convention). No primes or zeta zeros in dynamics.

Set c=omega''(h)=(1+h^2)^(-3/2), u=c*t*d^2. For any fixed u>0 and a(h)!=0:
-B_d/(a(h)^2 sqrt(t/c)) -> C_theta(u)=sqrt(u) sum_{j in Z} f(u*(j+theta)^2)
as d->0, t=u/(c*d^2).
Proof: delta=c*x^2+O(x^4), so every fixed j has limiting phase u*(j+theta)^2 and envelope ratio tends to one. Uniformly on support delta>=c0*x^2 by strict convexity and compactness, c0>0. Since |f(z)|<=min(1,2/|z|), the summands are bounded for each fixed u by a constant times min(1,1/(j+theta)^2), with central term handled separately. Dominated convergence on counting measure proves the complex amplitude limit. No random phase assumption. Tail of truncated series j=-J..J bounded by 4/(sqrt(u)*(J-1)) for J>1 and either offset, by integral comparison. This is a truncation bound, not a certified floating point bound.

As u->0, the sum is a Riemann sum on a mesh sqrt(u) for the continuous integrable f(y^2) with uniformly controlled tails. Its integral is 2 sqrt(pi) exp(-i*pi/4), from SC137's Fresnel calculation. Thus |C|^2->4*pi for both parities. As u->infinity, even q-index has a central exactly resonant term, |C_0-sqrt(u)|<=2*pi^2/(3 sqrt(u)), using sum_{j!=0}1/j^2=pi^2/3. Odd q-index has no exact resonance: |C_1/2|<=2*pi^2/sqrt(u), using sum_j 1/(j+1/2)^2=pi^2. Thus even |C|^2/u->1 and odd |C|^2=O(1/u), not necessarily a limit for u|C|^2. At fixed ring d the actual finite sum directly has B_d=-d*t*a(h)^2+O_d(1) for even q-index and O_d(1) for odd. In contrast the continuum amplitude squared grows as t. These limits do not commute. The crossover is L^2 in normalized time, not a logarithmic recurrence or arithmetic spectral selector.

Operational test: use periodic or ring waveguide with two independently calibrated branches sharing characteristic speed v, light rest angular frequency omega0, heavy twice that, matched smooth finite-energy traveling packet, measure neighboring even/odd output indices near fixed physical q. Dimensionless d=2*pi*v/(L_phys*omega0), t=omega0*t_phys, u=c*omega0*t_phys*d^2, with h dimensionless. Prediction: after correcting for the input |a(h)|^4 and known Parseval factor, normalized mode energy follows the parity curves; doubling physical circumference quadruples characteristic crossover time at fixed h. At late scaled times even and odd indices split sharply, despite identical leading continuum slope. Finite linewidth, dispersion mismatch, boundaries not truly periodic, detector bandwidth, finite amplitude and pump depletion can destroy this regime. Weak-coupling coefficient at fixed time precedes other limits; full nonlinear dynamics cannot grow without bound. This is a concrete finite-volume wave prediction, not a fundamental physical law, not a measurement, not a new priority claim in literature, and not RH evidence.

## Executed receipt

Local container Python NumPy/SciPy /tmp/sc138.py. First run used N=[40,80,160,320,1280] and asserted max scaled complex error <.03 at N=1280; failed (.0877516182). Retained threshold, refined to N=5120,10240; second run exit 0, all assertions succeeded. No tolerance relaxation. Final run 588 physical finite-grid sum evaluations (2 offsets * 6 u * 7 N * 7 preparations), 24 universal series evaluations plus 2 small-u and 6 large-u checks. Preparations flat phase, golden chirp, sqrt(2) chirp, inverse-k envelope, three seeded smooth random Fourier chirps. Continuous light energy normalized to 1 in dx/pi convention; largest discrete normalization mismatch 1.65257e-12. The random controls are smooth, not white phases. No nonlinear integration, independent solver, laboratory or independent audit. Chosen envelope, branch model and ring size are inputs, no parameter fit. Results are not arithmetic diagnostics and the model is not parameter-free.

u values .01,.1,1,10,100,1000:
even limiting |C|^2 = [12.550330,12.845625,12.318631,11.847411,97.147378,1002.665056]
odd limiting |C|^2 = [12.568254,12.369811,11.547666,30.618361,.064843,.113663].
At u=1000 the even/odd normalized energy ratio is about 8821 (same h but different ring length in this numerical construction; not neighboring-index same-ring experiment). Odd curve is not monotone. The universal-series truncation refinement 200000->400000 changed complex amplitude by at most 4.994e-5 over primary cases; analytic tail bound <=1.000003e-4 on final truncation. Max scaled complex model error |D-R|/max(1,|R|) over all controls and u/offset at each N:
40:.97611349,80:.89291219,160:.49347145,320:.30229087,1280:.08775162,5120:.02342400,10240:.01161104. Not a uniform-in-u error theorem; slow convergence at small u due to finite spectral width. At u=.0001 the universal complex deviations from Fresnel limit were .0005153 and .0004801; truncation bound .001000003 at that u, so this does not certify those actual deviations to better accuracy. At u=[100,1000,10000], even |C|^2/u=[.97147377,1.00266506,.99990188], odd u|C|^2=[6.48428,113.66319,33.60424]. Analytic bounds tested without fitting.

## Exact executed revised code

~~~python
import numpy as np
from scipy.integrate import simpson
h=2.5;c=(1+h*h)**-1.5;phi=(1+np.sqrt(5))/2
rng=np.random.default_rng(138);coef=rng.normal(size=(3,5))
k0=np.linspace(1,4,8193)
kinds=['flat','golden','non-golden','power','random0','random1','random2']
def env(k,s):
 b=np.maximum(0,1-((k-h)/1.5)**2)**4
 if s=='power':b=b/k
 if s=='golden':ph=2*np.pi*k*k/phi**2
 elif s=='non-golden':ph=2*np.pi*k*k/np.sqrt(2)
 elif s.startswith('random'):ph=sum(v*np.sin((j+1)*k) for j,v in enumerate(coef[int(s[-1])]))
 else:ph=0*k
 return b*np.exp(1j*ph)
norm={s:np.sqrt(simpson(4*(1+k0*k0)*abs(env(k0,s))**2,x=k0)) for s in kinds}
def a(k,s):return env(k,s)/norm[s]
def f(z):return np.exp(-.5j*z)*np.sinc(z/(2*np.pi))
def universal(u,theta,J):
 j=np.arange(-J,J+1)+theta
 return np.sqrt(u)*np.sum(f(u*j*j))
def physical(u,theta,N,s):
 d=h/(N+theta);t=u/(c*d*d)
 j=np.arange(-int(1.5/d)-2,int(1.5/d)+3)+theta
 x=j*d;x=x[abs(x)<=1.5];k=h+x;l=h-x
 w=np.hypot(1,k)+np.hypot(1,l);w0=2*np.hypot(1,h)
 delta=(8*x*x/(np.hypot(1,k)*np.hypot(1,l)+1+h*h-x*x))/(w+w0)
 C=np.sqrt(u)*np.sum(a(k,s)*a(l,s)/a(h,s)**2*f(delta*t))
 grid=np.arange(np.ceil(1/d),np.floor(4/d)+1)*d
 E=d*np.sum(4*(1+grid*grid)*abs(a(grid,s))**2)
 return C,E
us=[.01,.1,1,10,100,1000];Ns=[40,80,160,320,1280,5120,10240]
maxerr={N:0 for N in Ns};maxenergy=0;maxref=0
for theta in [0,.5]:
 for u in us:
  C=universal(u,theta,200000);R=universal(u,theta,400000)
  tail=4/(np.sqrt(u)*(400000-1));assert abs(C-R)<4/(np.sqrt(u)*(200000-1))
  maxref=max(maxref,abs(C-R))
  vals=[]
  for N in Ns:
   errs=[]
   for s in kinds:
    D,E=physical(u,theta,N,s);maxenergy=max(maxenergy,abs(E-1));errs.append(abs(D-R)/max(1,abs(R)))
   maxerr[N]=max(maxerr[N],max(errs));vals.append(max(errs))
  print(theta,u,'|C|²',abs(R)**2,'err by N',vals,'tail',tail)
print('maxerr',maxerr,'energy mismatch',maxenergy,'series refinement',maxref)
for theta in [0,.5]:
 C=universal(.0001,theta,400000)
 print('small u',theta,C,abs(C-2*np.sqrt(np.pi)*np.exp(-1j*np.pi/4)))
 assert abs(C-2*np.sqrt(np.pi)*np.exp(-1j*np.pi/4))<.003
for u in [100,1000,10000]:
 Ce=universal(u,0,200000);Co=universal(u,.5,200000)
 assert abs(Ce-np.sqrt(u))<=2*np.pi**2/(3*np.sqrt(u))
 assert abs(Co)<=2*np.pi**2/np.sqrt(u)
 print('large',u,abs(Ce)**2/u,abs(Co)**2*u)
assert maxerr[10240]<.03 and maxenergy<1e-5
~~~

## Manager handoff / resume here

Audit ring Fourier normalization, parity offsets, dominated convergence, and scope of weak-coupling limit. Ordinary compact-band quadratic detuning accounts for all observed effects. No arithmetic selector or substantial fundamental discovery; no routine notification warranted. Next: leave this branch after deriving a finite-duration bandwidth test for near-threshold detuning only if it yields a qualitatively distinct mechanism; otherwise move to an independently generated recurrence mechanism rather than sweeping ring sizes. Previous evidence and schedules unchanged.
