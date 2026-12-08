# P-Z151 — 2026-12-08 — conservative open-cusp ray return times and physical flux weights

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped geometric-optics formulas, asymptotics and local numerical checks. P1/G1 OPEN. Manager audit requested. No user notification: ordinary geometric mechanism, no fundamental discovery or broad decisive falsification.

Preflight: root AGENTS read; CONTINUITY_PROTOCOL 61459cfd, RESEARCH_PROTOCOL ca67d897, RESEARCH_STATE 91e1c96f opening, RESEARCH_LOG 4fccb595 opening, BOARD 540f00d5 (M159 and relevant earlier geodesic records), ZERO_EXCLUSION main record Z1/Z2 and tails, SCATTERING 9a87e999, LOG_TIME cusp references, exact prior P-Z150 commit f7dbfc359d674a055eecb3460df60c18cc020e1e. Native Cathedral CI summary 168fc8a1 PASS for 0c08f3f is unrelated, not certification of this work. M16's closed geodesic lengths, M159's recurrent pendulum and PS cusp wave scattering are not this single-pass open ray flux observable; related mechanisms already exist. Full historical and auxiliary retrieval incomplete. No literature priority claim. Preserve earlier lane work; no old gates, workflows or schedules modified.

## Independent physical dynamics and exact clock

Take a nondispersive ray on the rotationally symmetric cusp with dimensionless metric dr²+f(r)² dx², r>=0, x modulo 1, f(0)=1 strictly decreasing to zero. Physical metric multiplied by ell², ray speed c, time T=c t_phys/ell. This is a prescribed ideal optical metric, not emergent gravity or a full wave calculation. Unit-speed geodesic Hamiltonian H=(p_r²+j²/f²)/2=1/2; cyclic momentum j=f² xdot is conserved. Launch at r=0 inward with j in (0,1); negative j is mirror, j=0 is nonreturning measure zero. Each ray has one turning point f=j and returns to entrance, no exterior reinjection. Set u=-log f, r'(u)=d(u)>0, L=-log j. Hamilton equations in (u,p_r,x): udot=p_r/d, pdot=-j² exp(2u)/d, xdot=j exp(2u). These conserve p_r²+j² exp(2u)=1 exactly. Let W=acosh(1/j). Substitution u=L-log cosh w in the outgoing half gives the exact measured round-trip time and lifted displacement:
T(j)=2 integral_0^W d(L-log cosh w) dw,
X(j)=(2/j) integral_0^W d(L-log cosh w) sech²(w) dw.
No prime labels, zeta frequencies or fitted constants.

For constant curvature f=e^-r, d=1, T=2 acosh(1/j), X=2 sqrt(1-j²)/j, hence T=2 asinh(X/2). At exact angular return X=n (integer), T=2 log n+O(n^-2) as n→infinity. Such exact events have zero continuous flux probability. Finite-width bins of X around n have physical meaning only with a lifted winding counter; no identification with closed periodic orbits, Laplacian spectrum or prime periods. Every positive integer winding occurs, not only primes.

## Flux rather than an arbitrary squared amplitude

Natural isotropic incident ray flux is cos(theta) dtheta, with theta angle from inward radial normal; j=sin(theta), so conditional on j>0 it is uniform dj. Fixed ray energies imply normalized remaining in-cusp ray energy equals fraction not yet returned in an impulsive ensemble. With optional incident angular filters density (q+1) j^q dj, q>=0, the EXACT survival fraction for the exponential cusp is
S_q(T)=sech(T/2)^(q+1), with late exponent (q+1)/2.
Thus natural flux has energy rate 1/2, while an independently prepared linear-in-j flux filter q=1 gives rate 1. Squaring S_0 also gives rate 1 but is not the conserved energy fraction. Physical rates are multiplied by c/ell. No intrinsic selection of q=1 or of a field amplitude interpretation.

Let B_n be the returned energy fraction for |X-n|<=1/2, n>=1. Since j(X)=2/sqrt(4+X²),
B_n=j(n-1/2)^(q+1)-j(n+1/2)^(q+1) ~ (q+1)2^(q+1) n^(-q-2).
Proof by differentiating j(X)^(q+1) and the mean value theorem. This is an ordinary all-integer power-law winding distribution, not arithmetic weighting. Natural flux produces exponent 2 in winding and exponent 1/2 in time from the same conserved mechanics.

For comparison with the lane transfer, the actual arrival density g_q=-S'_q=(q+1)S_q tanh(T/2)/2 is nonnegative, integral 1. Put a=q+1. On T>=1, expand S_q=2^a exp(-aT/2)(1+exp(-T))^(-a) via binomial series, uniformly absolutely convergent there, also after differentiation. Splitting at T=1 shows Laplace(g_q) meromorphic with poles ONLY at real s=-a/2-k (k nonnegative integer): integrate the convergent exponential series on [1,infty); local uniform convergence of meromorphic series off those poles follows from exponential e^-k times polynomial binomial coefficients. The [0,1] integral is entire. This excludes the arrival density as the exact H(s)=xi(s)/((s+1)xi(s+1)), which has nonreal poles at shifted nontrivial zeta zeros (Z1, no cancellation). No RH assumption. Also g_q starts linearly in T whereas K(T)=2 sqrt(2T)+O(T^(3/2)), hence h has square-root onset on 0<T<log 2. No inference against other coherent wave observables; the comparison is only for this physical arrival measure.

## Matched entrance controls and robustness

Power taper f=(1+r/b)^(-b), b>0, matches entrance f and slope of exponential cusp. d(u)=exp(u/b). Exact formulas yield
T ~ B(1/2,1/(2b)) j^(-1/b),
X ~ B(1/2,1+1/(2b)) j^(-1-1/b)
as j→0 (integrate sech powers on [0,infty), monotone convergence). Therefore survival with same incident filter is asymptotically [B(1/2,1/(2b))/T]^(b(q+1)), a power instead of exponential. To justify the tail despite the cutoff: exact T(j)=2 j^(-1/b) integral_0^acosh(1/j) sech^(1/b)w dw is strictly decreasing as j increases. Positive energy conserved in both metrics.

Bounded random shape control: d(u)=1+sum a_k sin(k u), sum |a_k|=.35; all entrance radii/slopes matched. For any fixed bounded coefficients with positive d, r(u)=u+O(1), T=2L+O(1), X between .65 and 1.35 times the unperturbed X. The explicit bound |T-2L|<=4 sum |a_k|/k+2(1+sum|a_k|) log 2 follows by splitting the original time integral 2 int_0^L d(u)(1-exp(-2(L-u)))^(-1/2)du into primitive and positive kernel correction. The integral of the correction kernel is acosh(exp L)-L<=log 2. Even without monotonic T(j), sandwiching the survival event by two j cutoffs proves log S_q(T)/T→-(q+1)/2. Shape jitter does not uniquely remove the generic logarithmic rate. This says nothing about coherent spectral lines or their phases.

## Executed local certificate

Python/NumPy/SciPy in container, /tmp/pz151.py exit 0. 204 main independent quadrature pairs (four geometries, 51 j each), 20 full Hamiltonian DOP853 return-event comparisons (five j per geometry), additional 12 asymptotic pairs, 16 winding-bin checks, 16 survival identities, two limiting beta comparisons. Max exact-formula relative difference 8.881784197001252e-16; max independent trajectory/time/displacement relative discrepancy 1.1644019082268642e-12; max unit-speed energy error 1.156186257844638e-12. All assertions passed. Numerical metrics are finite solver residuals, not rigorous discretization error bounds. At j=1e-6, exponential T=29.017315477047937, X=1999999.999999; power b=1 T*j=3.1415906535897915, X*j²=1.5707963267948961; b=2 T*sqrt(j)=5.2401151085842375, X*j^1.5=1.7480383695280783, beta predictions 5.244115108584239 and 1.7480383695280797. Random coefficients [-.00525088,-.08949137,.13399538,.12126237] (rounded; seed below), T=28.828189282737533, X=1715031.6565507757. At T=32, normalized survival S_q exp((q+1)T/2) for q=0,.5,1,2 respectively 1.9999999999999745, 2.828427124746136, 3.999999999999898, 7.9999999999996945. At n=10000, corresponding winding asymptotic ratios .99999994249882,.9999999336445733,.9999999249990135,.9999999083319521.

Reproduction (core executed calculations, diagnostic prints compacted):
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import beta
rng=np.random.default_rng(151)
ks=np.array([1.,2.,3.,4.]);a=rng.uniform(-1,1,4);a*=.35/sum(abs(a))
models=[('exp',lambda u:1.),('power1',lambda u:np.exp(u)),('power2',lambda u:np.exp(u/2)),('random',lambda u:1+np.dot(a,np.sin(ks*u)))]
def calc(j,d):
 L=-np.log(j);W=np.arccosh(1/j)
 return (2*quad(lambda w:d(L-np.log(np.cosh(w))),0,W,epsabs=1e-10,epsrel=1e-11)[0],2/j*quad(lambda w:d(L-np.log(np.cosh(w)))/np.cosh(w)**2,0,W,epsabs=1e-10,epsrel=1e-11)[0])
maxref=maxen=maxexact=0
for name,d in models:
 for j in np.geomspace(.000001,.95,51):
  t,x=calc(j,d)
  if name=='exp':
   err=max(abs(t/(2*np.arccosh(1/j))-1),abs(x/(2*np.sqrt(1-j*j)/j)-1));maxexact=max(maxexact,err);assert err<1e-12
  if name=='random':
   assert abs(t-2*np.log(1/j))<=4*sum(abs(a)/ks)+2*(1+sum(abs(a)))*np.log(2)+1e-10
 for j in [.12,.23,.47,.72,.91]:
  t,x=calc(j,d)
  def fun(t,z):
   u,p,X=z;return [p/d(u),-j*j*np.exp(2*u)/d(u),j*np.exp(2*u)]
  def event(t,z):return z[0]
  event.terminal=True;event.direction=-1
  sol=solve_ivp(fun,[0,1.1*t],[0,np.sqrt(1-j*j),0],events=event,rtol=2e-11,atol=2e-13,method='DOP853',max_step=.1)
  assert len(sol.t_events[0])==1
  tt=sol.t_events[0][0];xx=sol.y_events[0][0][2];u,p,X=sol.y
  en=max(abs(p*p+j*j*np.exp(2*u)-1));err=max(abs(tt/t-1),abs(xx/x-1));maxref=max(maxref,err);maxen=max(maxen,en)
  assert err<2e-8 and en<2e-8
 for j in [1e-2,1e-4,1e-6]:print(name,j,calc(j,d))
 if name.startswith('power'):
  b=1 if name=='power1' else 2;j=1e-6;t,x=calc(j,d)
  ct=beta(.5,1/(2*b));cx=beta(.5,1+1/(2*b));print('limits',ct,cx,t*j**(1/b)/ct-1,x*j**(1+1/b)/cx-1);assert abs(t*j**(1/b)/ct-1)<.001
jof=lambda x:2/np.hypot(2,x)
for q in [0.,.5,1.,2.]:
 for n in [10,100,1000,10000]:
  w=jof(n-.5)**(q+1)-jof(n+.5)**(q+1)
  rat=w*n**(q+2)/(2**(q+1)*(q+1));assert abs(rat-1)<.2
  if n==10000:print('bin ratio',q,rat)
 for T in [2,8,16,32]:
  j=1/np.cosh(T/2);t,x=calc(j,models[0][1]);assert abs(t-T)<1e-10
  print('survival',q,T,j**(q+1)*np.exp((q+1)*T/2))
print('max',maxexact,maxref,maxen,'a',a)
~~~

Physical discriminator: calibrate geometric optical metric, entrance circumference and speed; inject equal-energy rays with measured incident flux angular density and measure return energy vs time and lifted winding. Compare matched entrance exponential and power tapers and repeat with angular filter independently measured, not fitted from return law. Infinite cusp, perfect geometrical optics, single transit, no diffraction, no lab or CI replay. Finite cutoff, wavelengths comparable to shrinking cross-section, imperfections and unobserved windings matter; scalar coherent waves can have interference and phase poles absent here. Investigator-selected geometry/filter/controls. No proof of global physical law or RH. 

RESUME HERE: retire open ray arrival distribution as direct H realization; ordinary logarithmic geometry generates the clock but not arithmetic poles. A distinct follow-up would derive a causal coherent receiver whose amplitudes are fixed by propagation and independently measured launch/readout, not by applying arithmetic weighting or declaring probability amplitude. Check PS prior records before any overlapping wave cusp calculation. G1 weighted echo estimate remains unpaid. Manager audit requested via this lane-owned note.