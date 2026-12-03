# PCT52 — continuum local footprint, exact period observability and narrow-contact lifetime

2026-12-03. Manager handoff M52. Exact model result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical spectral roots are floating-point checks, not certified intervals. P1/G1 OPEN. No notification.

Preflight: root AGENTS 8db0201d, research state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD 591ef679 M52 specifically assigns continuum limit or nonlocal coherent transfer. Read PCT51 f413a68e (finite truncation extinction for independent local footprints; instantaneous nodal loss; coherent protection), PCT50 a3434d52 and PCT49 main record 64f1e0be. This session addresses continuum uniformity and actual eigenmode lifetime, not another mobile finite modal sweep. Other specialist archives and dated conversations not exhaustively recovered. Latest unrelated Cathedral CI FAIL 4f3e3517, run 47208567788 at 22:17:31 UTC, many gating failures; flagged for manager; no diagnosis or repair claimed, separate RH physics directive takes precedence. No changes to Cathedral or schedules. Known continuum exponential stabilization: https://link.springer.com/article/10.1007/s40818-025-00230-2 (Theorem 5); time-dependent control domain context https://msp.org/apde/2017/10-4/apde-v10-n4-p07-s.pdf (not analyzed here). No literature priority claim.

Hypothesis: finite physical contact widths may eliminate nodal wave protection even at continuum resolution, but an arbitrarily narrow footprint may create a slow physical sector. Can its decay law discriminate arithmetic from ordinary nodal geometry? Choose a passive scalar ring with independently calibrated local damping, no external drive, no prescribed arithmetic. Stationary contact only; not the full moving-contact model of PCT51. Dimensionless x=angle, t=c*t_phys/R, ring length 2pi; wave speed 1. PDE u_tt-u_xx+a(x)u_t=0, a>=0 bounded, periodic. Physical decay rates multiply by c/R. Energy E=(integral (u_t^2+u_x^2))/2 modulo constant displacement; exact E'=-integral a u_t^2. Pure viscous footprint, no contact stiffness, no reciprocal motion or outgoing field. a=g/(2w) on |x|<=w and zero elsewhere, fixed dimensionless integrated damping g>0, 0<w<=pi/4.

Exact uniform-in-cutoff observability. For any undamped wave v over T=2pi, temporal Fourier orthogonality separates n>=1 pairs; spatial damping Gram matrix on normalized cos(nx),sin(nx) has eigenvalues g/(2pi)[1 +/- sinc(2nw)]. Since 2w<=pi/2, sinc(2w)>=2/pi, sinc decreases on [0,pi], and |sinc(z)|<=1/pi beyond pi, so min across n>=1 is b=g/(2pi)[1-sinc(2w)]>0. Mean velocity mode also satisfies lower bound (its energy is purely kinetic). For each n>=1 the full-period unweighted integrated kinetic norm squared equals T times modal energy. Therefore integral_0^T integral a v_t^2 >= T b E(0), for all energy data, by Parseval and bounded multiplication. Equality is attainable for the lowest odd free standing mode. This bypasses finite trigonometric analyticity and applies to the true continuum, and to Fourier Galerkin with exact projected damping (not arbitrary grid discretization).

Compare damped solution u with v of same initial data; z=v-u solves free wave forced by a u_t with zero initial data. Set D=integral_0^T integral a u_t^2, A=ess sup a. Duhamel energy inequality gives ||z_t(t)||_2 <= integral_0^t ||a u_t||_2 <= sqrt(A t D). Thus integral_0^T ||sqrt(a) z_t||_2^2 <= A^2 T^2 D/2. Triangle inequality gives T b E(0) <= (1+A T/sqrt(2))^2 D. Consequently E(T)<=(1-d)E(0), d=T b/(1+A T/sqrt(2))^2>0, and E(t)<=(1-d)^floor(t/T) E(0). Identical argument for any nonnegative bounded damping bounded below on an interval (using that interval for b and full A in comparison), and exact Fourier Galerkin (projected forcing norm no greater). This is a conservative bound, not sharp exponent; for fixed g it degenerates as O(w^4). Excludes positive-energy stationary-patch dark waves in continuum, not a uniform result as width ->0, and not moving footprints, dispersion, nonlinear waves or coherent readouts.

Actual odd-mode physical prediction at fixed total damping g, including arbitrarily high local damping as w shrinks. For even a supported on [-w,w], a(x)=(g/w) times a fixed nonnegative symmetric profile normalized to total g; define mu2=(integral a x^2)/g. Seek u=e^(lambda t) psi(x), odd about 0, Dirichlet at 0 and pi on half ring. psi''=lambda(lambda+a) psi, psi(0)=0, psi'(0)=1. Matching function psi(pi;lambda) converges locally uniformly in lambda to sinh(pi lambda)/lambda as w->0: Volterra integral on [0,w] gives psi(x)=x[1+O(w)] uniformly (bounded lambda, fixed g; integral a on half interval g/2), psi'(w)=1+O(w). Then free propagation on [w,pi] gives uniform convergence. By simple-root continuity/Rouche each fixed n>=1 has root lambda_n(w)->i n. Imaginary part nonzero for small width. Multiply eigen-equation by conjugate psi, integrate by parts; imaginary part of lambda^2 ||psi||^2+lambda integral a |psi|^2+||psi'||^2=0 gives exact energy decay exponent for complex eigenmode r=-2 Re(lambda)=integral a |psi|^2/||psi||^2. Real physical oscillation can have periodic modulation of energy; stroboscopic/envelope exponential rate r. Full norm tends pi/n^2, numerator=g mu2[1+O(w)], so r_n ~ g n^2 mu2/pi. For uniform footprint mu2=w^2/3. No small-g assumption, but fixed g,n and scaled shape in the limit; not uniform in mode number or damping. Point model odd standing waves are dark; width introduces a lifetime ~pi/(g n^2 mu2). This is an eigenbranch rate, not a proof of the global optimal decay rate. Width and second moment determine rate, composite and prime modes follow the same law. Uniform profile prediction is distinct from PCT51 instantaneous rate: here a continuum damped eigenvalue and long-time modal envelope, not initial heating.

Executed local Python/NumPy/SciPy exact piecewise-constant spatial propagators with complex root solve and independent eigenfunction energy quadrature, 216 roots (3 profiles, 3 g values, n=1..6, 4 widths) plus 28 independent free-wave spatial Gram checks and six zero-loss roots. Random profile is seeded and mirrored, fixed across width and g; power profile approximated by eight bins and mirrored. At w=.0025 maximum relative prediction deviation .000276308589 (all profiles, g,n); maximum matching residual 1.14713545345e-14; maximum relative spectral energy identity discrepancy 1.84360084620e-12. Uniform g=1,n=1 rates for widths .08,.025,.008,.0025: .000678035876, .0000663046491, .00000679050658, .000000663144600. At narrowest width, rates for n=1..6: 6.63144600075e-7, 2.65256644670e-6, 5.96822967973e-6, 1.06100745345e-5, 1.65780173451e-5, 2.38719505490e-5; ratios to predicted n^2 law .999998498,.999993991,.999986481,.999975966,.999962448,.999945926. Power profile and random profile n=1,g=1 narrow rates 1.18537018e-6 and 7.75295910e-7, consistent with differing independently calibrated moments. At g=1 the rigorous period fractional energy-loss lower bounds d for w=.025,.1,.3,.7: 5.15969788924e-8,1.23459534251e-5,.000834209926746,.0170000761739. Zero damping odd eigencondition residual 1.22464679915e-16. All assertions succeeded. No root-completeness or real-time PDE simulation claimed; transfer solves the continuum spatial matching without Fourier cutoff. Fixed patch, scalar nondispersive wave, finite selected modes, symmetric shapes, no actual bath, laboratory validation or independent audit. Investigator selected all parameters and profiles without zeta or arithmetic targets. No substantial fundamental discovery or decisive falsification of broad RH hypothesis.

Reproduction (executed local Python, scipy/numpy):
~~~python
import numpy as np
from scipy.optimize import root
from scipy.integrate import quad
rng=np.random.default_rng(521203)
def prop(z,a,d):
 q=np.sqrt(z*(z+a)+0j); c=np.cosh(q*d); s=np.sinh(q*d)/q if abs(q)>1e-12 else d
 return np.array([[c,s],[q*q*s,c]])
def config(w,g,weights):
 edges=np.linspace(0,w,len(weights)+1); ds=np.diff(edges); aa=g*np.asarray(weights)/(2*np.dot(weights,ds)); m2=2*np.dot(aa,np.diff(edges**3)/3)/g
 return ds,aa,m2
def solve(w,g,weights,n):
 ds,aa,m2=config(w,g,weights)
 def match(z):
  y=np.array([0.,1.],complex)
  for d,a in zip(ds,aa): y=prop(z,a,d)@y
  return (prop(z,0,np.pi-w)@y)[0]
 def fun(v):
  f=match(complex(*v));return [f.real,f.imag]
 guess=[-g*n*n*m2/(2*np.pi),n]; r=root(fun,guess,tol=1e-11); z=complex(*r.x); residual=abs(match(z));assert residual<2e-10 and abs(z.imag-n)<.2 and z.real<0,(w,g,n,r.message,z,residual)
 y=np.array([0.,1.],complex); den=num=0.
 for d,a in zip([*ds,np.pi-w],[*aa,0]):
  integral=quad(lambda x: abs((prop(z,a,x)@y)[0])**2,0,d,epsabs=1e-15,epsrel=1e-10)[0];den+=integral;num+=a*integral;y=prop(z,a,d)@y
 rate=-2*z.real; pred=g*n*n*m2/np.pi; ledger=abs(rate-num/den)/rate
 assert ledger<2e-5,(w,g,n,ledger)
 return [w,g,n,rate,pred,rate/pred,residual,ledger]
rows=[]
profiles={'uniform':[1.], 'power':(np.arange(8)+.5)**2,'random':rng.uniform(.2,2,8)}
for kind,weights in profiles.items():
 for g in [.3,1.,3.]:
  for n in [1,2,3,4,5,6]:
   for w in [.08,.025,.008,.0025]: rows.append([kind,*solve(w,g,weights,n)])
for k in profiles:
 r=[x for x in rows if x[0]==k and x[2]==1 and x[3]==1];print(k, np.array([x[1:] for x in r]));print('small-width max ratio error',max(abs(x[6]-1) for x in rows if x[0]==k and x[1]==.0025))
print('total',len(rows),'max residual',max(x[7] for x in rows),'max relative energy ledger',max(x[8] for x in rows));print('n comparisons',[(x[3],x[4],x[6]) for x in rows if x[0]=='uniform' and x[1]==.0025 and x[2]==1])
assert max(abs(x[6]-1) for x in rows if x[1]==.0025)<.002
for w in [.025,.1,.3,.7]:
 g=1.;c=g/(2*np.pi)*(1-np.sin(2*w)/(2*w))
 for n in [1,2,3,5,10,40,100]:
  a=g/(2*w);s=quad(lambda x:a*np.sin(n*x)**2,-w,w,epsabs=1e-12)[0]/np.pi;co=quad(lambda x:a*np.cos(n*x)**2,-w,w,epsabs=1e-12)[0]/np.pi
  assert min(s,co)>=c-1e-12
 T=2*np.pi; q=T*c/(1+a*T/np.sqrt(2))**2;print('bound',w,q)
print('zero damping control odd roots',max(abs((prop(1j*n,0,np.pi)@np.array([0,1]))[0]) for n in range(1,7)))
~~~

Manager audit requests: check Fourier Gram normalization and mean velocity, Duhamel energy norm, simple-root continuity with concentrated bounded-at-each-width damping and eigenfunction norm; distinguish eigenbranch from global spectral bound. RESUME HERE: retire stationary passive nodal protection as an arithmetic selector. If manager assigns a distinct route, investigate mobile continuum damping with a physically derived reciprocal contact force, including a possible sonic relative-velocity obstruction; do not extrapolate stationary GCC or finite modal LaSalle, and check overlap with moving aperture/PG/AS lanes before proceeding. Previous evidence and schedules unchanged.
