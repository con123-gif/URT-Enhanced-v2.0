# PSI28 — 2026-12-03 — two-channel orbiting scattering: joint dwell time, winding and signed phase coherence

Preflight: root AGENTS.md (8db0201d), CONTINUITY_PROTOCOL.md (61459cfd), manager BOARD.md (096a9973), SPIRAL_INTERACTIONS.md (63cdcb79), PSI27_LOCAL_COLLECTIVE_ESCAPE.md (26d1d253; commit 76b9be017ee213e909ef5c38b6d80a979e48aca8), supplied conversation. Board M33 assigns multichannel escape/return with calibrated rates. PSI21 treated oscillator-dependent saddle recurrence; PSI23/24 independent/mean-field competing saddle channels; PSI27 local collective instability. Here two *outgoing channels of a single central-force scattering experiment* share the same unstable orbit; we measure their joint signed angular phase, not another preparation-only growth law. Searched board for central orbiting, saddle, soliton and tree overlap; manager's sine-Gordon collision and waveguide work are distinct. Full older transcripts and all auxiliary specialist notes not recovered. Literature search identifies orbiting as established classical physics (Goldstein, Classical Mechanics, sec. 3.10, https://www.math.toronto.edu/khesin/biblio/GoldsteinPooleSafkoClassicalMechanics.pdf ; Batic et al., https://arxiv.org/abs/1212.0422 abstract for related wave scattering). Search excerpts/abstract only, no literature novelty assertion.

## Model and exact prediction

Planar particle of mass m in a time-independent central potential U(r), with energy H=m rdot²/2+L²/(2mr²)+U(r), conserved angular momentum L>0 and angle velocity L/(mr²). The model is valid on a detector annulus a<r*<b, not a claim of globally regular inverse-power matter or relativistic dynamics. The potential can be smoothly regularized beyond the detector annulus without affecting the first-crossing result. A fixed external central field is assumed; no dynamic field recoil, wave interference or quantum mechanics. Let V=L²/(2mr²)+U, V'(r*)=0, V''(r*)=-m lambda²<0, Omega=L/(m r*²). Assume V has no additional stationary points on the detector annulus and is monotone on either side. Incoming at b with energy E*=V(r*) plus signed excess delta E. For negative excess it turns at r_t>r* then returns to b (channel -). For positive excess it crosses to a (channel +). All measurements stop at first outgoing detector event; not an infinite-time return claim. Fix an independently calibrated energy unit E0; write d=abs(delta E)/E0.

T_- = 2 integral_(r_t)^b dr/sqrt(2(H-V)/m); T_+ = integral_a^b dr/sqrt(2(H-V)/m). Angle Theta has the identical time integral weighted by L/(mr²), including both legs with positive angular velocity for reflection.

For both channels as d ->0,
T_b(d) = -(log d)/lambda + C_b + o(1),
Theta_b(d) = Omega T_b(d) + D_b + o(1),
where D_- = 2 integral_(r*)^b (L/(mr²)-Omega)/sqrt(2(E*-V)/m) dr, D_+ = integral_a^b of the same integrand. Channel label b here is a subscript, not the outer detector radius.

Proof: use local smooth Morse coordinate x=sign(r-r*) sqrt(2(E*-V)/m)/lambda, so dr/dx=1+O(x), x=0 at orbit. Put epsilon=sqrt(2 E0 d/m)/lambda. For transmission the singular constant-Jacobian integrals across the two sides give lambda^-1 [asinh(x_right/epsilon)+asinh(abs(x_left)/epsilon)]; reflection gives 2 lambda^-1 acosh(x_right/epsilon). Each yields -(log d)/lambda plus a finite constant. For the O(x) Jacobian correction and weighted angle difference the integrands have numerators O(x); the positive side reflection contribution on [epsilon,h] has an absolute bound C integral_epsilon^h x/sqrt(x²-epsilon²) dx <= C h, while transmission has the bound C h on either side. Away from zero there is ordinary dominated convergence. This establishes both finite limits, including nonsingular pieces outside the local coordinate. No fitted parameters or phase independence assumption.

Asymptotically reducing excess energy by exp(-2pi lambda/Omega) advances winding by 2pi in *either* channel. This is a recurrence in a continuous preparation parameter, not discrete energy quantization. In the pure potential U=-g r^-p with p>2, the circular orbit condition is g p=L² r*^(p-2)/m and lambda/Omega=sqrt(p-2). Thus the ratio is independent of m, g and L within each fixed p family, but varies continuously with p. In a positive mixture of inverse powers, let w_j denote each force component divided by total inward force at r*, so sum w_j=1. The curvature ratio is lambda²/Omega²=sum_j w_j(p_j-2), not universal. This is a direct physical curvature measurement; p_j are not prime labels. Golden recurrence would require special curvature and is not selected by the equations.

## Signed cross-channel coherence prediction

For a smooth prepared input distribution, suppose the branch densities for d>0 satisfy q_b(d)~c_b d^(alpha-1), c_b>0, alpha>0 common to both. Then the late exit tail in channel b is P(T>t, b)~(c_b/alpha) exp(alpha lambda C_b) exp(-alpha lambda t). This follows by sandwiching T asymptotic with errors ±eta uniformly for all sufficiently small d, then integrating q. Restrict preparations to a sufficiently small fixed interval of d (no other trapping events). The conditional residual delay T-t given T>t and b converges weakly to Exp(alpha lambda), via ratios of the same tail at t+u. The conditional channel weights tend to pi_b proportional to c_b exp(alpha lambda C_b).

For integer harmonic j, the *complex* conditional phase (not an intensity or an arithmetic zeta amplitude) consequently obeys
lim_(t->infty) E[exp(i j(Theta-Omega t)) | T>t] =
[alpha lambda/(alpha lambda-i j Omega)] sum_b pi_b exp(i j D_b).

Bounded continuous test functions of residual time justify the expectation; the angle residual converges uniformly to D_b on the small-d tail. This is a signed interference statistic generated by conservative deterministic dynamics with specified preparation randomness, not a random-phase assumption. In particular coherent harmonics need not cancel, nor be fully coherent. Even mixing the two branches cannot force zero: shrinking the detector annulus toward r* makes both D_b tend to zero and all phase vectors for fixed j align, regardless of the positive mixture weights. For fixed finite detector positions relative D_+-D_- depends on geometry; c_b depends on preparation. Distinct alpha by branch makes the slowest exponential dominate, not an equal-weight cancellation. The measured coherence magnitude within a channel is alpha lambda/sqrt((alpha lambda)^2+j² Omega²), a power-law harmonic rolloff at large j in this sequential limit, not a prime-log spectrum. This is a conditional statistic of particle angles, not quantum wave scattering amplitude or a proof about zeta zeros.

## Executed controls and measurements

Local container Python/NumPy/SciPy, OPENBLAS_NUM_THREADS=1, /tmp/psi28.py, final exit 0. Dimensionless r*=1, Omega=1, m=1, energy unit m r*² Omega²; a=.8, outer b=1.25. Six power controls p=2.25,2.5,3,4,5,6; eight seeded random three-component force mixtures p_j in [2.3,6], Dirichlet weights; no numerical targets from zeta or phi. For each both channels d=1e-7 and 1e-8 (56 quadrature cases) verify time and angle slopes and finite D limit: max normalized time slope error 4.40603332e-6, phase slope error 4.17268940e-6, angular-offset error 4.45299842e-6 radians. Predicted one-turn d ratio for pure controls respectively .04321391826,.01176198053,.001867442732,.000138344186,.00001877853332,.000003487342356; random mixtures also differ. No root sequence of actual fixed phases measured; slopes test logarithmic law only.

24 independent DOP853 trajectory integrations (six parameter sets, two channels, two tolerances, d=1e-5) versus energy quadrature; max time difference 5.22832444e-10, angle difference 5.23938226e-10, normalized absolute energy difference 9.57870895e-12. Energy difference is in the independently chosen unit, not divided by tiny excess d. Angular momentum is fixed by reduction, not an independent numerical test.

Conditional coherence: uniform d on [0,dmax] per branch, alpha=1; compute each branch's observable exp(i j(Theta-T(dmax)-D_b)) for j=1,2. For small dmax the logarithmic law converts u=-log(d/dmax) to the Exp(1) weight; the limiting prediction is lambda/(lambda-i j). This is a branchwise preparation integral, not an executed common-time mixed-channel tail. First 16-node Laguerre quadrature (24 harmonic comparisons across three models, two branches, two dmax) had up to .0085223 error, including .0063415 at dmax=1e-6 for the smaller curvature and j=2; this is retained, not interpreted as model discrepancy. Refinement: truncate u at 14, missing absolute mass <= exp(-14)=8.31528719e-7, integrate with 32 and 64 Gauss-Legendre nodes for six branch configurations, dmax=1e-6, two harmonics. Max complex error against limiting formula 7.27632667e-5; max 32/64 difference 8.01495798e-11. This is a numerical finite-window check, not certified quadrature error. No laboratory or CI execution, no manager independent replay.

Reproduction (same executed logic; output condensed; initial low-order coherence diagnostic preserved):
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_laguerre
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20261203)
A,B=.8,1.25
def make(p,w):
 p=np.array(p);w=np.array(w);lam=np.sqrt(w@(p-2));E=.5-np.sum(w/p)
 def D(r):
  l=np.log(r);return -.5*(np.expm1(-2*l)+2*l)+np.sum(w/p*(np.expm1(-p*l)+p*l))
 def acc(r):return r**-3-np.sum(w*r**(-p-1))
 def calc(d,branch):
  if branch==1:
   scale=np.sqrt(2*d)/lam
   def f(z):
    r=1+scale*np.sinh(z);return scale*np.cosh(z)/np.sqrt(2*(d+D(r)))*np.array([1.,r**-2-1])
   z0,z1=np.arcsinh((A-1)/scale),np.arcsinh((B-1)/scale)
   return np.array([quad(lambda z:f(z)[j],z0,z1,epsabs=1e-9,epsrel=1e-9)[0] for j in range(2)])
  rt=brentq(lambda r:D(r)-d,1,B,xtol=1e-15)
  def f(y):
   r=rt+y*y;l=np.log1p(y*y/rt)
   diff=-.5*rt**-2*np.expm1(-2*l)+np.sum(w/p*rt**-p*np.expm1(-p*l))
   if y==0:return 4/np.sqrt(2*acc(rt))*np.array([1.,rt**-2-1])
   return 4*y/np.sqrt(2*diff)*np.array([1.,r**-2-1])
  return np.array([quad(lambda y:f(y)[j],0,np.sqrt(B-rt),epsabs=1e-9,epsrel=1e-9)[0] for j in range(2)])
 def lim(branch):
  def f(r):return (r**-2-1)/np.sqrt(2*D(r))
  out=quad(f,1,B,epsabs=1e-10)[0]
  return 2*out if branch==-1 else out+quad(f,A,1,epsabs=1e-10)[0]
 return lam,E,D,acc,calc,lim
sets=[([p],[1.]) for p in [2.25,2.5,3,4,5,6]]+[(rng.uniform(2.3,6,3),rng.dirichlet(np.ones(3))) for i in range(8)]
maxs=np.zeros(3)
for p,w in sets:
 lam,E,D,acc,calc,lim=make(p,w)
 for b in [-1,1]:
  u=calc(1e-7,b);v=calc(1e-8,b);s=lam*(v[0]-u[0])/np.log(10);err=abs(v[1]-lim(b))
  maxs=np.maximum(maxs,[abs(s-1),err,abs((v-u).sum()*lam/np.log(10)-1)])
  assert abs(s-1)<.003 and err<.001
 print(lam,np.exp(-2*np.pi*lam))
print('max slopes and offset',maxs)
err=np.zeros(3)
for p,w in sets[:3]+sets[-3:]:
 lam,E,D,acc,calc,lim=make(p,w)
 for b in [-1,1]:
  d=1e-5;pred=calc(d,b);ref=pred[0];theta=ref+pred[1]
  for tol in [2e-10,2e-12]:
   def rhs(t,z):r,v,th=z;return [v,acc(r),r**-2]
   def ex(t,z):return z[0]-(A if b==1 else B)
   ex.terminal=True;ex.direction=-1 if b==1 else 1
   sol=solve_ivp(rhs,[0,1000],[B,-np.sqrt(2*(D(B)+b*d)),0.],events=ex,method='DOP853',rtol=tol,atol=tol/100,max_step=.15)
   assert sol.success and len(sol.t_events[0])==1
   r,v,th=sol.y;energy=np.array([vv*vv/2-D(rr) for rr,vv in zip(r,v)])
   err=np.maximum(err,[abs(sol.t[-1]-ref),abs(th[-1]-theta),np.max(abs(energy-b*d))])
print('ODE',err);assert max(err[:2])<.0005 and err[2]<1e-8
for p,w in [sets[1],sets[2],sets[-1]]:
 lam,E,D,acc,calc,lim=make(p,w)
 for b in [-1,1]:
  for dmax in [1e-4,1e-6]:
   x,wt=roots_laguerre(16);keep=x<18;x=x[keep];wt=wt[keep];start=calc(dmax,b)[0]
   for j in [1,2]:
    out=sum(a*np.exp(1j*j*(calc(dmax*np.exp(-u),b).sum()-start-lim(b))) for u,a in zip(x,wt))
    print('low-order coherence',lam,b,dmax,j,abs(out-lam/(lam-1j*j)),1-sum(wt))
errs=[];refs=[]
for p,w in [sets[1],sets[2],sets[-1]]:
 lam,E,D,acc,calc,lim=make(p,w)
 for b in [-1,1]:
  dmax=1e-6;start=calc(dmax,b)[0];outputs=[]
  for N in [32,64]:
   x,wt=leggauss(N);x=7*(x+1);wt=7*wt*np.exp(-x)
   angles=np.array([calc(dmax*np.exp(-u),b).sum()-start-lim(b) for u in x])
   outputs.append(np.array([np.sum(wt*np.exp(1j*j*angles)) for j in [1,2]]))
  pred=np.array([lam/(lam-1j*j) for j in [1,2]])
  errs.append(np.max(abs(outputs[-1]-pred)));refs.append(np.max(abs(outputs[0]-outputs[1])))
  print('refined',lam,b,errs[-1],refs[-1],outputs[-1])
print('refined max',max(errs),max(refs),'tail bound',np.exp(-14));assert max(errs)<.0003 and max(refs)<.00001
~~~

## Manager handoff and resume

Physical discriminator: measure radial force slope and orbit angular speed before preparing near-separatrix scattering trajectories; independently calibrate input energy excess and its density. Record both first outgoing detector channels, actual dwell time, unwrapped angle and complex harmonic averages conditioned on common late-time cutoff. Move detectors and vary the force exponent/mixture without retuning to arithmetic. Distinguish deterministic winding from a stationary mode spectrum and coherent particle-angle statistic from wave amplitude. The analytical mixed-channel prediction remains to be tested with a common cutoff; the executed branchwise preparation integral is a narrower check. No stationary arithmetic frequencies, zeta weights, universal golden pitch or RH critical energy selected. This is generic classical orbiting, a scoped control of signed phase coherence, not a novel fundamental discovery or broad no-go. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for derivations and stated numerical certificate; P1 OPEN. No notification warranted. Retire repeated saddle/escape/return parameter sweeps absent a qualitatively new mechanism. Next subject to board: consider coherent *wave* return with a self-consistent dynamical scatterer and phase-sensitive channel mixing rather than reinterpret classical angle as a wave. Check PSI25/26 and manager moving-boundary lane first to avoid duplication. Manager owns board; this separate note is handoff. Previous research, physical gates, protected workflows and schedules unchanged.
