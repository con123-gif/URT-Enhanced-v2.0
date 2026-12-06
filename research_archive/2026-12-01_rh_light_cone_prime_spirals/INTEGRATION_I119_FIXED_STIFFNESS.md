# I119 — fixed residual stiffness versus co-scaled slow shear
2026-12-06. WRITE-AHEAD / NOT VERIFIED. M120 board assigns fixed stiffness vs I118 co-scaled stiffness. I118 blob 3cb42bd7 accepted with initial-action correction in M120. I117 finite shear, M40 Jordan, I101 odd Duffing transverse Floquet are prior precedents. Manuscript cba71f9f; obligations f730df86. Read AGENTS, state/log/protocol/continuity and board; historical and auxiliary retrieval incomplete. No native Cathedral operator or protected edits. 
Plan: derive small positive fixed residual stiffness transverse monodromy at synchronous quartic orbit; distinguish bounded linear response from genuine nonlinear orbital instability in a finite positive stiffness band. Test actual monodromy with flat, inverse-power and random bond controls; compare finite impulse at small fixed stiffness without co-scaling with mismatch. No arithmetic inputs or fitted values. 
RESUME HERE: calculate monodromy trace derivative at zero and compare analytical Lamé gap and actual full-system finite seeds; record exact numerical receipts and I118 audit correction.

## Derivation and executed evidence (pending independent audit)

Model H=sum_i(p_i²/2+q_i⁴/4)+sum_e[κ w_e (B^Tq)_e²/2+b_e(B^Tq)_e⁴/4], positive weights w, b>=0, finite connected ring, dimensionless unit mass, unit onsite quartic coefficient and unit synchronous energy per site. Dimensional time unit sqrt(m/k0), q measured in ell, onsite quartic coefficient k0/ell²; κ w is spring stiffness divided by k0. No arithmetic or fitted coefficient. Q(t)=sqrt(2) cn(sqrt(2)t-K|1/2), p0=sqrt(2), P=4K(1/2)/sqrt(2). Exact synchrony independent of κ. Linearizing along Q gives y''+(3Q²+a)y=0 in each Laplacian eigenmode, a=κλ, λ>0. Quartic bond does not enter tangent dynamics.

At a=0 let f=Q'/p0, g=(Q+tQ')/(2p0) by differentiating the scalar velocity-scaled solution. Their initial states are (1,0),(0,1); Wronskian 1. M0=[[1,P/2],[0,1]]. Variation of fundamental matrix Y gives M'(0)=M0 integral_0^P [[fg,g²],[-f²,-fg]]dt. Trace derivative = -(P/2) integral f² = -P²/3 by quartic virial <p²>=4/3. Thus tr M(a)=2-P² a/3+O(a²), det M=1, θ(a)=P sqrt(a/3)+O(a^(3/2)). Cayley-Hamilton gives [M^j]12=M12 sin(jθ)/sinθ exactly, so at nearest integer j to π/(2θ), sqrt(a)[M^j]12 -> sqrt(3)/2. Fixed sufficiently small nonzero a gives bounded stroboscopic tangent dynamics (and bounded continuous-time tangent via periodicity), but bounds diverge as a tends to zero. Physical prediction: for a modal velocity kick v, peak sampled displacement ~v sqrt(3)/(2 sqrt(κλ)) and first peak time ~π sqrt(3)/(2 sqrt(κλ)); take small kick first at fixed spring stiffness. This is consistent with I118 linear slow frequency sqrt(cλ/3), not an independent arithmetic scale law. Nonuniform control modal frequency is independently measured from spring Laplacian, not a zeta fit.

There is also a genuine *orbital* instability of the synchronous periodic orbit for some positive stiffnesses, not merely nonuniform amplification: with z=sqrt(2)t-K, equation is n=2 Lamé y_zz+[h-3 sn²(z|1/2)]y=0, h=3+a/2. Standard n=2 Lamé band edges 3-sqrt(3), 1.5, 3, 4.5, 3+sqrt(3) follow from the polynomial sn²+c and products cn dn, sn dn, sn cn. Using the established finite-gap Lamé spectrum (not independently deriving absence of further gaps), allowed bands [3-sqrt(3),1.5], [3,4.5], [3+sqrt(3),∞); the positive-a gap is 3<a<2sqrt(3). Literature: https://www.researchgate.net/publication/228551337_The_Lame_equation_in_parametric_resonance_after_inflation (n=2 relevant band 4+m<h<2(1+m+sqrt(m²-m+1))). For a in that interval a transverse Floquet multiplier has modulus >1. The transverse eigenvector is tangent to the energy shell since its coordinate and momentum sums vanish. On a local fixed-energy Poincare section transverse to the synchronous periodic orbit, the derivative retains this multiplier (quotient removes flow direction only). Standard unstable-manifold theorem for a fixed point with expanding spectrum implies orbital instability, including within the energy surface. Does not require loss or external pump; background periodic motion supplies modulation. This is conventional parametric resonance (known in quartic field preheating), not literature novelty. For a in interiors of stable bands we claim linear mode boundedness only, not nonlinear Lyapunov stability, including when all transverse eigenvalues are elliptic. Band edges excluded. No conclusion on all-time nonlinear saturation.

## Local numerical experiment
Python SciPy DOP853 local container. One zero and ten nonzero standalone monodromies plus 18 repeated monodromies associated with 18 full ring integrations (N=6, 3 spring profiles, two calibrated a, two kick sizes plus one refinement each). All programmed assertions passed. For a=.01,.0025,.000625 normalized trace slope .99388202,.99847088,.99961775, scaled near-first-peak .86467631,.86463545,.86587208 (limit .86602540). Gap sample a=2.9,3.1,3.2,3.4,3.5,5,10 classified exactly as predicted; positive growth per time .04215555,.05048242,.03478207 at 3.1,3.2,3.4. Full simulations use fixed a=.0025 or 3.2 at both kick sizes, not co-scaled. For a=.0025 last strobe j=10, normalized predicted q amplitude 17.292709; max relative trajectory mismatch .0002462701 at kick 1e-4, .00001552632 at 2.5e-5. For a=3.2 j=8, normalized last displacement 1.92223198; maximum relative mismatch 5.53459e-7 and 1.40460e-7 at respective kicks. Max relative energy residual 1.52510e-11, max sampled state refinement 1.25805e-10, max normalized other transverse leakage 6.02763e-5. Energy normalization preserves total H=N exactly at t=0. Only one selected eigenmode per profile, a controlled via κ=a/λmax (deliberately matched effective stiffness), N=6 only, one random seed; full-system gap integration covers only eight periods, not departure to finite amplitude or nonlinear saturation. No independent solver, laboratory validation, CI replay, all-mode impulse, or proof of nonlinear stability for elliptic parameters. Known Lamé theorem imported explicitly; no claim of new fundamental law. Historical/auxiliary recovery incomplete. P1/G1 OPEN.

Replay (executed local):
~~~python
import numpy as np
from scipy.special import ellipj,ellipk
from scipy.integrate import solve_ivp
K=ellipk(.5);P=4*K/np.sqrt(2);v0=np.sqrt(2)
def mon(a):
 def f(t,y):
  Q=np.sqrt(2)*ellipj(np.sqrt(2)*t-K,.5)[1]; M=y.reshape(2,2)
  return (np.array([[0,1],[-3*Q*Q-a,0]])@M).ravel()
 r=solve_ivp(f,(0,P),np.eye(2).ravel(),rtol=1e-12,atol=1e-14,method='DOP853',max_step=.06);assert r.success
 return r.y[:,-1].reshape(2,2)
M0=mon(0);assert np.max(abs(M0-np.array([[1,P/2],[0,1]])))<1e-10
for a in [.01,.0025,.000625]:
 M=mon(a); ratio=(2-np.trace(M))/(a*P*P/3);theta=np.arccos(np.trace(M)/2)
 m=round(np.pi/(2*theta));peak=np.linalg.matrix_power(M,m)[0,1]*np.sqrt(a)
 print('small',a,ratio,peak);assert abs(ratio-1)<.06 and abs(peak-np.sqrt(3)/2)<.06
for a in [2.9,3.1,3.2,3.4,3.5,5,10]:
 M=mon(a);tr=np.trace(M);mu=np.log(max(abs(np.linalg.eigvals(M))))/P;print('gap',a,tr,mu);assert (abs(tr)>2)==(3<a<2*np.sqrt(3));assert abs(np.linalg.det(M)-1)<1e-10
def run(n,kind,a,eps,ref=False):
 rng=np.random.default_rng(119+n);w={'flat':np.ones(n),'power':1/(1+np.arange(n)/n),'random':rng.uniform(.5,1.5,n)}[kind];w/=w.mean();B=np.eye(n)-np.roll(np.eye(n),1,axis=0);L=(B*w)@B.T;lam,U=np.linalg.eigh(L);u=U[:,-1];k=a/lam[-1];b=.2*w
 M=mon(a);theta=np.arccos(np.trace(M)/2) if abs(np.trace(M))<2 else None
 m=round(np.pi/(2*theta)) if theta is not None else 8
 t=P*np.arange(m+1);pred=np.array([np.linalg.matrix_power(M,j)[0,1] for j in range(m+1)])
 v=v0*np.ones(n)+eps*u;v*=np.sqrt(2*n/(v@v))
 def f(t,y):
  q,p=y.reshape(2,n);d=B.T@q;return np.r_[p,-q**3-B@(k*w*d+b*d**3)]
 sol=solve_ivp(f,(0,t[-1]),np.r_[np.zeros(n),v],t_eval=t,rtol=2e-13 if ref else 2e-12,atol=2e-15 if ref else 2e-14,method='DOP853',max_step=.06 if ref else .12);assert sol.success
 q,p=sol.y.T.reshape(-1,2,n).transpose(1,0,2);d=q@B;H=np.sum(p*p/2+q**4/4+k*w*d*d/2+b*d**4/4,axis=1);err=np.max(abs(H-n))/n
 out=q@u/eps;mis=np.max(abs(out-pred))/max(abs(pred));leak=np.max(np.linalg.norm(q-q.mean(1)[:,None]-(q@u)[:,None]*u,axis=1))/eps/max(abs(pred))
 return np.array([k,m,err,mis,leak,out[-1],pred[-1]]),sol.y
for kind in ['flat','power','random']:
 for a in [.0025,3.2]:
  prev=None
  for eps in [1e-4,2.5e-5]:
   r,y=run(6,kind,a,eps);print(kind,a,eps,r,flush=True);assert r[2]<1e-9 and r[3]<.02 and r[4]<.02
   if prev is not None:assert r[3]<prev*.7 or r[3]<1e-5
   prev=r[3]
  f,z=run(6,kind,a,eps,True);d=np.max(abs(y-z));print('ref',d);assert d<1e-7
print('ALL ASSERTIONS PASSED')
~~~
RESUME HERE: manager audit trace slope, scaling and fixed-energy Poincare argument; do not promote I119 before review. I118 M120 correction: initial j_i=2*(-1)^i/omega0-epsilon/(2 omega0)+O(epsilon²); preserve original record, correct in manuscript. Retire this quartic synchronization family unless a distinct arithmetic observable emerges; seek a different autonomous scale-generating mechanism after board coordination. No notification.
