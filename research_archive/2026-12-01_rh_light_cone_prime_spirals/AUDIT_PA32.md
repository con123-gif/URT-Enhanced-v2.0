# PA32 — 2026-12-03 — rigorous finite-lattice optical cone and clock-energy audit

Preflight: root AGENTS, CONTINUITY_PROTOCOL, BOARD through M32, AUDIT_PA31, AUDIT.md, LOG_TIME and OBLIGATIONS retrieved; current recovered conversation contains prior audit checkpoints. M31 external probe normalization and local classical gauge closure already audited in PA31 (commit 30356c6ce6ac98d7a31d7c63273bf9025b71b0aa); no unpaid duplication. M32 explicitly acknowledges lattice precursors, but supplies pulse peak tests rather than an energy-tail enclosure. BOARD has an earlier spin-chain Lieb-Robinson application, not this inhomogeneous mechanical optical-distance estimate. Full Nov23-Dec1 transcripts, separate notes and CI not independently recovered. Only separate audit file written; no protected workflow, Cathedral gate, schedule or manager board changed.

## M32 independent analytic audit: proper energy vs reference energy

Set c=1 for this paragraph. X=x cosh(kappa t), t_M=x sinh(kappa t) gives ds²=-(kappa x)²dt²+dx², v=kappa x. Local proper time dτ=v dt, proper acceleration 1/x; radar time from a fixed emitter x=a is a log(b/a) rather than common-coordinate kappa^-1 log(b/a). The normalization at x*=1/kappa is correct. For a right-going solution u=F(t-s(x)), s'=1/v, the proper orthonormal-frame scalar energy density and outward flux are both F'²/v² (unit scalar normalization). The conserved reference-time energy density is v times that density, and the reference flux is v² times the local flux: precisely F'². The total local energy transported by the packet through a fixed-x receiver, integrated over that receiver's proper time, is (1/v) int F'²dt. Thus local power scales as x^-2, pulse fluence and local carrier frequency as x^-1, with invariant fluence/frequency; the scalar amplitude is unchanged. A half-power amplitude obtained by taking square roots of local fluence is a receiver normalization, not an independently derived decay of u. This is a classical 1+1 massless result, not quantum vacuum thermality, a general higher-dimensional dilution law, or a laboratory measurement. M32's conserved positive boost-energy and ordinary Dirichlet comb derivations are accepted; inertial energy at moving supported boundaries is not the same conserved charge. Its specific Gaussian pulse simulations have not been independently replayed. The converse delay theorem is valid for all admissible a,b,q on a connected interval, not merely a measured finite collection of equal ratios.

## New scoped analytic result: optical-distance finite-chain energy enclosure

Use M32's static, positive constant-impedance string discretization with fixed endpoint displacement, h=(b-a)/(N+1), masses m_j=Zh/v(x_j), springs K_e=Zv(x_e)/h. Here v>0 is smooth on a finite interval, Z>0, x_e are edge midpoints. Define canonical energy variables p_j=sqrt(m_j) u_dot_j, r_e=sqrt(K_e)(u_{e+1}-u_e), ordered r_0,p_1,r_1,...,p_N,r_N. Energy H=||y||²/2, y=(r,p in this order). Exact semidiscrete equations y_dot=A y with real skew tridiagonal A, positive upper diagonal g_(2j)=sqrt(K_j/m_(j+1)), g_(2j+1)=sqrt(K_(j+1)/m_(j+1)) in zero-based indexing j=0,...,N-1; lower diagonal negative. The edge difference compatibility is preserved; initial p at a single site with r=0 is a physical state. This is an isolated mechanical chain, not an exactly relativistic lattice.

Assign optical coordinate s_i=int_a^{x_i} dx/v to both edges and sites, strictly increasing in the ordering. s has units time. For alpha>0 (inverse time), weight W=diag(exp(alpha s_i)). The symmetric part of W A W^-1 has off-diagonal entries -g_i sinh(alpha(s_(i+1)-s_i)); no diagonal. Define the exact, directly calibratable row bound

C_alpha = max_i [g_(i-1) sinh(alpha(s_i-s_(i-1))) + g_i sinh(alpha(s_(i+1)-s_i))],

omitting nonexistent endpoint terms. Its units are inverse time. By the row-sum operator norm bound and Gronwall, ||W y(t)||² <= exp(2 C_alpha t)||W y(0)||² for t>=0. If initially all energy variables are supported at s<=s0, then the fraction of total energy supported at s>=S at later time is bounded by

H_{s>=S}(t)/H(0) <= min(1, exp[-2 alpha (S-s0) + 2 C_alpha t]).

Taking the minimum over any finite set of positive alpha is valid, with no probabilistic assumptions or fit. The same bound holds for leftward propagation with reversed weights. It concerns node kinetic and midpoint bond energy in this discretization; a detector of a physical spatial region must account for any intersecting bonds. For smooth positive v and fixed alpha, each incident term is alpha/2 (1+O(h)+O((alpha h/min v)^2)) uniformly, because g=sqrt(v_e v_j)/h and adjacent optical distance=(h/2)/v_j (1+O(h)); therefore C_alpha/alpha tends to 1. More strongly choose alpha proportional to h^-1/2 with fixed dimensionful reference length/time: alpha→infinity, alpha h/min v→0, and C_alpha/alpha→1. For fixed strictly outside-cone optical separation S-s0>t, this produces a vanishing upper energy bound along refinements. This conclusion does not require a numerical peak measurement or exact convergence of a particular field profile.

Conversely, for a single initial nonzero p and any target energy coordinate d graph edges away, the first nonzero Taylor coefficient of (exp(tA))_(target,start) is exactly the unique signed path product of g divided by d!, times t^d. It is nonzero for sufficiently small positive t, including at optical distance larger than t. Thus a finite continuous-time chain does not satisfy strict compact causal support even when v proportional to x; positive conservative nearest-neighbor interactions are insufficient to impose an exact relativistic light cone. This certifies the caveat in M32 and makes it quantitatively testable. No claim of a sharp lower bound at arbitrary time, or of operational detectability of arbitrarily small tails.

## Executed local certificate

Python/SciPy local sandbox, OPENBLAS_NUM_THREADS=1, exit 0. 13 profiles (five powers including constant and linear, eight seeded smooth perturbations), 127 and 511 masses; 208 independent time/receiver energy bound checks, 65 exact shortest path coefficient checks (floating arithmetic for products). Unit x and time reference scales, Z=1, initial single momentum coordinate nearest 0.1 total optical travel time. Numerical optical coordinate from dense trapezoidal quadrature; analytic enclosure uses exact coordinates and exact calibrated coefficients, numerical evaluations are not directed-rounding continuum bounds. Max observed norm drift 1.2068124277675452e-12. No positive bound violation. Maximum C_alpha/alpha across both grids 1.1405545410986315. At N=511 for v=x, C_alpha/alpha = 1.00002615, 1.00011030, 1.00044693, 1.00179411 for alpha D = 4,8,16,32. For constant speed corresponding ratios 1.00000254, 1.00001017, 1.00004069, 1.00016277. Fine-grid v=x, start near .1D: at t=.45D and receiver s>=.7D, observed fraction 5.59148e-49, upper bound 7.36335e-5; at t=.6D, s>=.85D, observed fraction 1.90332e-47, bound 7.49127e-5. The bound is deliberately conservative, not an estimate of the actual tail. Some computed tails underflow to zero; this is not evidence of strict zero, and the exact Taylor argument establishes the opposite. At t=.6D, s>=.7D, fraction .02254665, bound 1. All assertions passed. No external empirical claim.

Reproduction (executed; printed output streamlined):
~~~python
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(20261203)
cases=[(p,0,0) for p in [0,.5,1,1.5,2]]+[(1,*rng.uniform(-.2,.2,2)) for _ in range(8)]
def setup(N,pars):
 p,a,b=pars;v=lambda x:x**p*np.exp(a*np.sin(np.log(x))+b*np.sin(2*np.log(x)))
 h=7/(N+1);x=1+h*np.arange(N+2);e=(x[:-1]+x[1:])/2
 xx=np.linspace(1,8,65537);ss=cumulative_trapezoid(1/v(xx),xx,initial=0);D=ss[-1]
 z=np.empty(2*N+1);z[::2]=np.interp(e,xx,ss);z[1::2]=np.interp(x[1:-1],xx,ss)
 m=h/v(x[1:-1]);K=v(e)/h
 upper=np.empty(2*N);upper[::2]=np.sqrt(K[:-1]/m);upper[1::2]=np.sqrt(K[1:]/m)
 return diags([upper,-upper],[1,-1],format='csr'),upper,z,D
rows=[];max_drift=max_violation=0.;max_c=0.;counts=0
for pars in cases:
 for N in [127,511]:
  A,g,z,D=setup(N,pars);start=np.argmin(abs(z[1::2]-.1*D))*2+1
  y=np.zeros(len(z));y[start]=1;alphas=np.array([4,8,16,32])/D;C=[]
  for alpha in alphas:
   off=g*np.sinh(alpha*np.diff(z));r=np.r_[off,0]+np.r_[0,off];C.append(max(r))
  C=np.array(C);max_c=max(max_c,max(C/alphas));assert np.all(C/alphas>0)
  for tf in [.15,.3,.45,.6]:
   t=tf*D;Y=expm_multiply(A*t,y,traceA=0);drift=abs(np.dot(Y,Y)-1);max_drift=max(max_drift,drift)
   for frac in [.7,.85]:
    cut=frac*D;actual=np.sum(Y[z>=cut]**2);bound=min(1.,np.min(np.exp(2*C*t-2*alphas*(cut-z[start]))))
    max_violation=max(max_violation,actual-bound);assert actual<=bound+1e-10;counts+=1
    if pars==(1,0,0) and N==511:rows.append((tf,frac,actual,bound))
  if N==511:print('case',pars,'C/alpha',C/alphas)
print('linear fine',rows)
print('checks',counts,'max drift',max_drift,'max violation',max_violation,'max C/alpha',max_c)
for pars in cases:
 A,g,z,D=setup(15,pars);y=np.zeros(len(z));j=3;y[j]=1
 for d in range(1,6):
  target=j+d;r=y.copy()
  for k in range(d):
   assert r[target]==0
   r=A@r
  assert np.isclose(r[target],(-1)**d*np.prod(g[j:target]),rtol=1e-14)
print('65 unique path coefficient checks')
~~~

Physical prediction: prepare compactly supported node momentum in a calibrated lossless mass/spring line, measure all receiver kinetic/bond energy above a chosen optical coordinate, compare the absolute receiver fraction to the bound computed solely from measured masses, springs and delays. At linear speed the bound follows logarithmic receiver distance; use constant speed, other power profiles and seeded perturbations with otherwise identical preparation and matched fractional optical positions/times. A signal above the bound, including instrument/coupling uncertainties, falsifies the specified isolated nearest-neighbor model. A below-bound precursor does not imply a violation of relativistic causality: the chain is an effective nonrelativistic model. Detector resolution, calibration, boundary support and dissipative effects need independent treatment. The general positive-weight locality technique is established mathematics, no literature-priority claim. No primes, zeta frequencies, golden ratios, fitted constants or arithmetic constraints were encoded, and the generic controls reproduce the optical-bound mechanism.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-chain enclosure and clock-energy audit; no broad decisive falsification of RH-as-physics or autonomous arithmetic emergence. Manager handoff: do not equate proper-clock fluence normalization to intrinsic half-power scalar damping; distinguish measured peak, finite-chain energy bound and exact continuum support. P1/G1 remain OPEN. No user notification warranted. RESUME HERE: audit manager's forthcoming native massive/transverse accelerated-field spectral and turning-point claims, especially boost energy, proper mass and the high-frequency comparison; no duplicate simulation. Preserve old evidence and assignments.
