# C87 — independent M80 wave-tail audit and moment-interference crossover (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted free-wave results. P1/G1 OPEN. Manager handoff. Preflight: root AGENTS, current research-state opening, protocol and continuity openings, C86, full returned BOARD blob acb2baed9e8977a83aa70c3757927ff95ff2e5b9 (latest M80). M80 already derives free 2D monopole/dipole/quadrupole tails and proposes contamination test; do not claim those exponents as new. C87 independently evaluates nonpolynomial pulses and derives the directional contamination crossover. Separate RH lane; full historical auxiliary search, Cathedral queue and fresh CI verdict not completed; no protected files, old records, workflows, gates or schedules changed. No literature-novelty claim.

## Exact audit and physical hypothesis

Accept M80 local and far field formulae: compact support and t>|x|+1 justify differentiation and uniform expansion, and t=r+s, s>1 makes D=2r(s+n dot y)+s²-|y|² uniformly positive for large r. The signs of the time and radial derivatives are opposite in the radiation limit. The leading local gradient for zero monopole is nonzero for nonzero dipole; discarding it would give the wrong energy exponent. Q nonzero with vanishing M,P gives a local t^-8 energy tail, but the far directional projected second moment can vanish. 1D/3D controls follow from d'Alembert/Kirchhoff for compact velocity. No arithmetic spectrum.

Hypothesis: weak monopole contamination of a dipole pulse can make a far-field energy notch purely by ordinary wave interference, while local energy cannot vanish at the corresponding leading-order crossover. Quantify the contamination dependence, not a fit to an arithmetic pattern.

Normalize lengths by the initial support radius R, time by R/c, wave energy as in M80. Let B be a smooth positive bump in the unit disk, even in each coordinate; B0=int B>0, P=int X² B>0. Initial velocity f=B(X+epsilon)/N with N²=int B²(X+epsilon)², initial displacement zero. Then M=epsilon B0/N, dipole (P/N,0). No zeta inputs, linear wave equation, total energy 1/2. epsilon is dimensionless, selected as a contamination control. In direction +/-x set s=lambda/epsilon, lambda>0. The dimensionless signed radiation amplitude with common prefactors removed is

 F_+(lambda,epsilon)=int B(X+epsilon)(1+epsilon X/lambda)^(-3/2)/(epsilon B0).
 F_-(lambda,epsilon) uses -X in the kernel.

Taylor expansion uniformly on compact positive lambda intervals, parity, and compact support give F_±=1 ∓ 3P/(2B0 lambda)+O(epsilon²), also in the first lambda derivative (convergent analytic series at epsilon=0 after removing the removable singularity). At lambda0=3P/(2B0), F_+(lambda0,0)=0, derivative=1/lambda0>0. The implicit function theorem gives a unique local root lambda(epsilon)=lambda0+O(epsilon²) for sufficiently small epsilon, with opposite-direction amplitude tending to 2. Far-field power is the square of this signed amplitude times a positive common factor. Consequently a directional power zero and opposite nonzero power occur without arithmetic or selection of a universal threshold. In physical units the leading delay is 3R P/(2c B0 epsilon) with dimensionless moments as defined here. The zero is of the limiting radiation field, not an assertion of zero finite-radius power; limit r->infinity at fixed epsilon must precede epsilon->0.

At a fixed receiver x, t=lambda/epsilon, M80 compact expansion gives N t³ u_t -> -lambda B0/(2pi), N t³ grad u -> -(P,0)/(2pi) in epsilon->0. Thus 8pi² N² t^6 e -> lambda² B0²+P², strictly positive, no cancellation even at lambda0. At nonzero fixed receiver the relative correction can be O(epsilon) due to the subleading dipole term in u_t and monopole gradient; do not infer O(epsilon²) convergence of local energy. Compare local energy and outgoing angular flux separately. All energy is conserved for the full plane by the usual wave continuity equation; a directional notch is redistribution, not absorption. No claim of a unique root globally or of structural persistence under arbitrary pulse shape, nonlinear transport, finite sheet or dispersion.

## Executed independent replay

Local Python/NumPy/SciPy, Cartesian tensor Gauss quadrature n=100,180 (not M80 polar rule), smooth nonpolynomial bump exp(-1/(1-r²)), four anisotropy settings including three seeded random controls, four contaminations, monopole/dipole/balanced quadrupole controls. 32 mixed profile-resolution cases and 24 pure profile-resolution cases, 24 local continuity finite-difference tests. All assertions passed. At fine resolution local pure energy exponents across settings: monopole 4.00034451, dipole 6.00076710–6.00077038, quadrupole 8.00089180–8.00090132. At epsilon=.001 predicted scaled root lambda0=.188418898–.198235988; relative root shift 4.65336e-6–5.11971e-6, opposite signed amplitude 2.00001261–2.00001327, local normalized energy at lambda=2lambda0 .998099646–.998193281, far signed amplitudes near .5000002 and 1.500003. At epsilon=.03 the root shift .00418913–.00460906, approximately quadratic with contamination. Max normalized continuity finite-difference residual 2.17114e-9 (single step, not a full grid energy ledger). Max absolute reported-array quadrature refinement difference 4.18969e-11; max slope difference 4.67040e-11. All data generated without prime/zeta amplitudes. Numerical root not interval certified; exact local existence is analytic. Quadrupole balancing implemented by quadrature, exact continuous counterpart uses exact B-weighted radial moment. No finite-radius notch test, laboratory validation, independent CI replay, or PDE time-stepping. Shape, seed, epsilon values, units, tolerances and receiver selected by investigator. No substantial new fundamental discovery or broad decisive falsification.

Exact executed replay (OPENBLAS_NUM_THREADS=1 python; NumPy/SciPy):
~~~python
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from math import pi
# Cartesian tensor quadrature, independently of M80's polar quadrature.
def run(n):
 x,w=leggauss(n); X,Y=np.meshgrid(x,x,indexing='ij'); W=np.outer(w,w); R=X*X+Y*Y
 b=np.zeros_like(R); inside=R<1; b[inside]=np.exp(-1/(1-R[inside]))
 X=X.ravel(); Y=Y.ravel(); W=W.ravel(); b=b.ravel(); rng=np.random.default_rng(871205)
 out=[]; slopes=[]; conservation=[]
 for k in [0., *rng.uniform(-.6,.6,3)]:
  B=b*(1+k*(X*X-Y*Y)); B0=np.dot(W,B); P=np.dot(W,B*X*X); lam0=1.5*P/B0
  def profile(e,kind='mixed'):
   f=B*(X+e) if kind=='mixed' else (B if kind=='mono' else B*X if kind=='dip' else B*(R.ravel()-np.dot(W,B*R.ravel())/B0)); norm=np.sqrt(np.dot(W,f*f));return W*f/norm,norm
  def field(A,t,x,y):
   dx=x-X;dy=y-Y;D=t*t-dx*dx-dy*dy; assert np.min(D)>0
   v=A*D**(-1.5)/(2*pi)
   return np.array([-t*v.sum(),np.dot(v,dx),np.dot(v,dy)])
  def eflux(A,t,x,y):
   a=field(A,t,x,y); return np.r_[.5*np.dot(a,a),-a[0]*a[1:]]
  for kind in ['mono','dip','quad']:
   A,_=profile(0,kind); a=eflux(A,64,.3,.2)[0]; c=eflux(A,128,.3,.2)[0]
   slopes.append(-np.log2(c/a))
   t=4.;h=1e-4;x=.3;y=.2
   dt=(eflux(A,t+h,x,y)[0]-eflux(A,t-h,x,y)[0])/(2*h)
   dx=(eflux(A,t,x+h,y)[1]-eflux(A,t,x-h,y)[1])/(2*h)
   dy=(eflux(A,t,x,y+h)[2]-eflux(A,t,x,y-h)[2])/(2*h)
   conservation.append(abs(dt+dx+dy)/(abs(dt)+abs(dx)+abs(dy)))
  for eps in [.03,.01,.003,.001]:
   A,N=profile(eps)
   # far signed amplitude, scaled to remove the vanishing prefactor
   def far(lam,sign=1):
    s=lam/eps; return np.dot(A,(1+sign*X/s)**(-1.5))*N/(eps*B0)
   root=brentq(far,.65*lam0,1.4*lam0,xtol=1e-13)
   lam=2*lam0;t=lam/eps
   local=eflux(A,t,.3,.2)[0]*t**6*8*pi*pi*N*N/(B0*B0*lam*lam+P*P)
   opposite=far(root,-1)
   out.append([k,eps,lam0,root/lam0-1,local,opposite,far(lam),far(lam,-1)])
 return np.array(out),np.array(slopes),np.array(conservation)
a,s,c=run(100);b,t,d=run(180)
print('rows k eps lambda0 root_rel local_ratio opposite_at_root far_at_2lambda0 reverse_at_2lambda0');print(b)
print('slopes',t.reshape(-1,3));print('max continuity',max(d));print('max refinement',np.max(abs(a-b),axis=0));print('slope refinement',max(abs(s-t)))
assert np.max(abs(t-np.tile([4,6,8],4)))<.01
assert max(d)<1e-5
assert np.max(abs(a-b))<2e-6
assert np.max(abs(b[b[:,1]==.001,3]))<1e-4
assert np.max(abs(b[b[:,1]==.001,4]-1))<.005
assert np.max(abs(b[b[:,1]==.001,5]-2))<.001
assert np.max(abs(b[b[:,1]==.001,6]-.5))<.001
assert np.max(abs(b[b[:,1]==.001,7]-1.5))<.001
~~~

Manager handoff: M80 independently supported. A notch moving inversely with contamination is an ordinary-wave null control for any purported universal critical spectral cancellation; compare opposite directions and fixed receiver energy, calibrating moments rather than fitting the notch. Next follow M80 redirection to local energy exchange between wave and dynamical medium, not more homogeneous Green-function sweeps. No user notification recommended. Prior evidence and schedules preserved.
