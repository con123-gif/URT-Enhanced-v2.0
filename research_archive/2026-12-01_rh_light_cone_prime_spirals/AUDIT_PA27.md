# PA27 — 2026-12-02 — native Maxwell flux stress: exact shape-selection obstruction and controls

Manager handoff: BOARD.md blob 8872d454d1dc5de21fbe52bef20d40681d9eb3c8, P-M26 RESUME HERE, and AUDIT_PA26.md c1fd857bb1bc3690af098f887962b631ebd17; AGENTS.md 8db0201d and CONTINUITY_PROTOCOL.md 61459cfd read. M26/PA26 completed the ideal static spectral detector; this run audits a necessary physical premise of the next manager route, not a new manager queue or duplicate spectral sweep. No M27 was present at recheck. Prior user corrections available in current context; complete November discussions and unrelated Cathedral queues not retrieved. Standard uniformization, conformal invariance of the 2D one-form Hodge star and source-free Maxwell equations used; derivation below, no priority claim.

## Exact native field model, including moving metric

Take the marked once-punctured torus, complete curvature -1/R² spatial slices with fixed R. The conformal compactification adds the cusp point, yielding C/(Z+tau Z), tau=x+i y, y>0. Write z=u+tau v in periodic coordinates (u,v), remove one point. A spatial metric in this conformal class is g=f(u,v) G, G=[[1,x],[x,x²+y²]], f>0 on the punctured torus. In curvature units its hyperbolic conformal factor is not assumed constant. The Hodge star on one-forms is independent of f. For the curvature-fixed family of metrics this is exactly the same conformal structure as the marked complete hyperbolic surface. The standard conformal compactification and uniformization are assumptions about the topology/model, not derived physical topology.

Use source-free Maxwell in 2+1 dimensions, unit wave speed and lapse, zero shift, metric -dt²+g(t), coupling weights k_j>0 with energy units per squared flux unit. Independent fields, each F_j=dt wedge E_j, B_j=0. Define the dual electric flux one-form a_j=*_(g) E_j with sign chosen consistently, so E_j=-*_(g) a_j. Maxwell dF=0 and d(*_3 F)=0 reduce to spatial dE_j=0, spatial da_j=0, and time derivative of a_j=0. In this model a_j=q_{jA}du+q_{jB}dv is closed and its periods are independently conserved; E_j=-* a_j has spatially constant coefficients because the conformal factor cancels, hence is closed. This is an EXACT Maxwell solution even for externally prescribed smooth x(t),y(t),f(t,u,v), not a quasistatic ansatz relying on instantaneous redistribution. The time component of the metric has been chosen explicitly; not a solution of coupled Einstein-Maxwell. Finite energy follows directly from the conformal cancellation and unit coordinate area. On a static slice every finite-energy harmonic one-form is of this type: combine the form and its Hodge dual to form a holomorphic differential, whose squared norm is the flat local L² norm in a conformal chart. Laurent terms with negative powers have divergent norm, so the cusp singularity is removable; the resulting holomorphic differential on the compact torus is constant in z. No point charges, magnetic monopoles, cusp boundary drive or gauge-flux tunnelling. All fields are real. A purely magnetic static field with constant B has U_B=k B² Area/2; fixed flux and area give no shape stress and do not remove the obstruction below. Flat spatial holonomy alone has F=0 as in PA26; it is not this electric sector.

Define U=(1/2)sum_j k_j integral a_j wedge *a_j, Q=sum_j k_j q_j q_j^T=[[a,b],[b,d]]. Directly sqrt(det g) g^(-1)=G^(-1)y, so

 U(x,y) = [a(x²+y²)-2 b x+d]/(2 y).

This is the actual local Maxwell energy integrated over the entire punctured torus, independent of R at fixed flux units. No prime data, zeta modes, golden angle or fitted constants enter. q_A,q_B are dual-flux periods, NOT spatial Wilson angles, and changing marking transforms Q together with the metric. In a fixed flux sector one must NOT hold Q fixed while declaring arbitrary marking transformations physical symmetries.

## Rank-one obstruction; exact rank-two conditional selection

If Q has rank one and is nonzero, U has no stationary point in the upper half-plane. If a>0, choose x=b/a and y down to zero: U=a y/2 tends to zero, while dU/dy=a/2 never vanishes there. The x stationarity condition already forces x=b/a. If a=0 then b=0, d>0 and U=d/(2y) tends to zero at y infinity. These are degeneration or escaping marked-modulus sequences, not claims that every irrational slope degenerates in the unmarked modular quotient. In particular the rational unit flux examples correspond to cusp degeneration, with no universal finite-neck restoring stress. A single Maxwell species in this harmonic electric sector is rank one regardless of the number of independently labelled spatial cycles; its energy contains the cross term of the two periods. One cannot replace that outer product by the sum of two rank-one contributions without specifying independent fields or a justified ensemble.

If Q is positive definite, the exact unique minimum in marked Teichmueller space is
 x*=b/a, y*=sqrt(det Q)/a, U*=sqrt(det Q).
Exact global difference:
 U-U*=a[(x-x*)²+(y-y*)²]/(2y).
Hessian at the minimum is (a/y*) times identity in (x,y). Determinant Q = sum_{j<k} k_j k_k (q_{jA}q_{kB}-q_{jB}q_{kA})². It is the independent transverse fluxes that create stiffness. Neither existence of the minimum nor its location requires arithmetic geodesics. If an ensemble is used instead of independent simultaneous fields, this formula applies only to fixed averaged covariance/mean energy, not a thermal free energy with changing probabilities.

In the marking of M26 the triple A,B,A+B equal-onset conformal shape is tau_hex=-1/2+i sqrt(3)/2: multiplication by tau_hex cycles the primitive classes A,B,-(A+B), and uniformization preserves this symmetry. Conversely equality forces the trace triple (3,3,3) by M26's Markov equation and unique marked positive trace character. Thus the Maxwell minimum occurs at that comparison shape if and only if b=-a/2 and d=a. This condition is on conserved flux covariance; it is NOT an emergent law of Maxwell. Two independently conserved equal unit fluxes (1,0),(0,1) give the square conformal shape, not the triple equal-onset point. Three unit fluxes (1,0),(0,1),(1,-1) give the hex shape by construction. Unequal weights 1,4 in the two axial sectors give tau=2i. Any prescribed upper-half-plane shape can be the unique minimum for a suitable positive Q; continuous nonquantized random flux controls therefore generate generic shapes. Do not infer nonarithmeticity of a particular square or rational control merely from inequality of these onsets. Even quantized integer fluxes with equal weights produce distinct minima; no universal selector. The same conformal energy formula holds on a flat compact torus, which is a matched conformal control excluding dependence on hyperbolic orbit counting.

## Local stress and work, not just potential fitting

For pure electric fields in signature (-,+,+), the spatial Maxwell stress is T^ij=sum_j k_j(a_j^i a_j^j - g^ij |a_j|²/2), where a_j denotes the dual one-form, and repeated spatial indices in this expression are understood as tensor slots (not the species index). Equivalently T=sum k[(a sharp) tensor (a sharp)-g inverse |a|²/2]. The time-time energy density is positive. Its local trace in spatial dimension two vanishes. At the positive-definite minimum Q is proportional to G, so summed spatial stress vanishes pointwise, not just after integration, although energy density need not be constant. A single nonzero electric flux cannot have vanishing local stress. For the moving metric solution above, Maxwell stress conservation gives exactly
 dU/dt = -1/2 integral sqrt(det g) T^ij partial_t g_ij du dv.
There is no Poynting flux (B=0) or energy leakage at the removed point. This is also obtained by differentiating the exact field energy at fixed a_j. Conformal scale work vanishes, while shape work is generally nonzero. Thus the applied shape drive supplies/removes precisely the electric energy. For dynamical geometry a separate mechanical/gravitational kinetic energy and reciprocal equation are required; they are not derived here. Conservative evolution alone does not imply convergence to the minimum. Static magnetic fields are shape-neutral at fixed area but may exert conformal pressure; no moving magnetic solution claimed.

Falsifiable measurement: prepare a 2D Maxwell analog with fixed conserved independent flux periods, measure the integrated stress as shape is varied and compare one flux, two equal axial fluxes, three symmetric fluxes, and unequal weights. Predictions are no rank-one stationary shape, square versus hex minima, prescribed Hessian, and radius-independent normalized energy at fixed flux. Measure work over a driven shape path and check the formula independently. Conformal-factor independence is exact in the specified 2+1 vacuum model, not a generic 3D waveguide property. Engineering the gauge analog, maintaining cusp topology and independently calibrating field energies are outstanding. No prime statistics or critical-line emergence.

## Executed certificate (local Python NumPy/SciPy, not lab/CI)

24 positive-definite sectors (four deterministic, 20 seeded continuous random), independent unconstrained BFGS in (x,log y) versus analytic minimizer: maximum shape error 1.522e-7, energy agreement <1e-9. The four minima (x,y,U) are (0,1,1), (-.5,.8660254038,1.7320508076), (0,2,2), (-1/3,.9428090416,2.8284271247). 72 pointwise stress/conformal-scale tests at predicted minima, max scaled residual 1.3072e-13; 120 off-minimum native metric energy comparisons, max error 3.9968e-15. 64 rank-one degeneration evaluations across 16 flux sectors; 24 independent stress-work quadratures including a time-varying conformal factor, max error 2.22045e-15; 120 power-law shape path controls check exact global difference. All final assertions passed. These are finite checks of exact algebra and a native field solution, not full numerical Einstein-Maxwell evolution.

Reproduction (executed in /tmp/pa27.py, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad
rng=np.random.default_rng(20261202)
def energy(tau,q,w):
 x,y=tau; return np.sum(w*((q[:,1]-x*q[:,0])**2/y+y*q[:,0]**2))/2
def pred(q,w):
 Q=(q.T*w)@q;a,b,c=Q[0,0],Q[0,1],Q[1,1];return np.array([b/a,np.sqrt(np.linalg.det(Q))/a]),np.sqrt(np.linalg.det(Q))
def metric(x,y):return np.array([[1,x],[x,x*x+y*y]])
def native(tau,q,w,fac):
 g=fac*metric(*tau);iv=np.linalg.inv(g);vol=np.sqrt(np.linalg.det(g));v=q@iv
 norms=np.einsum('ij,ij->i',q,v)
 T=np.einsum('n,ni,nj->ij',w,v,v)-iv*np.dot(w,norms)/2
 return vol*np.dot(w,norms)/2,vol*T
cases=[(np.array(q,dtype=float),np.array(w,dtype=float)) for q,w in [([[1,0],[0,1]],[1,1]),([[1,0],[0,1],[1,-1]],[1,1,1]),([[1,0],[0,1]],[1,4]),([[1,1],[1,-1]],[1,2])]]
for i in range(20):
 q=rng.normal(size=(3,2));w=rng.uniform(.5,2,3);cases.append((q,w))
max_e=max_x=max_stress=0
for idx,(q,w) in enumerate(cases):
 t,u=pred(q,w)
 res=minimize(lambda v:energy((v[0],np.exp(v[1])),q,w),[0.,0.],method='BFGS',tol=1e-9)
 z=np.array([res.x[0],np.exp(res.x[1])]);err=np.linalg.norm(z-t);max_x=max(max_x,err);assert err<2e-5
 assert abs(res.fun-u)<1e-9
 for f in (.03,1.,17.):
  e,T=native(t,q,w,f);max_stress=max(max_stress,np.linalg.norm(T)*f);assert abs(e-u)<1e-10;assert np.linalg.norm(T)*f<1e-10
 for j in range(5):
  x,y=t+rng.normal(size=2)*.1;t1=(x,abs(y)+.05);f=np.exp(rng.normal());e,T=native(t1,q,w,f);max_e=max(max_e,abs(e-energy(t1,q,w)));assert abs(e-energy(t1,q,w))<1e-10
 if idx<4:print('sector',idx,'minimum',t,u,'numerical',z)
print('rank2 controls',len(cases),'max shape err',max_x,'max energy err',max_e,'max stress residual',max_stress)
for q in [np.array([[1.,0.]]),np.array([[1.,1.]]),np.array([[2.,-3.]]),np.array([[0.,1.]])]+[rng.normal(size=(1,2)) for _ in range(12)]:
 for y in (1.,.1,.01,.001):
  a,b=q[0];t=(b/a,y) if a else (0,1/y);expected=(a*a if a else b*b)*y/2
  assert abs(energy(t,q,np.ones(1))-expected)<1e-10
print('rank1 sectors',16,'points',64)
max_work=0
for q,w in cases[:4]+cases[4:12]:
 for offset in (.1,.7):
  def shape(s):return (.3*np.sin(s+offset),1.1+.2*np.cos(2*s-offset))
  def work(s):
   x,y=shape(s);dx=.3*np.cos(s+offset);dy=-.4*np.sin(2*s-offset);f=np.exp(.5*np.sin(3*s+offset));df=f*1.5*np.cos(3*s+offset)
   dg=df*metric(x,y)+f*np.array([[0,dx],[dx,2*x*dx+2*y*dy]])
   _,T=native((x,y),q,w,f)
   return -np.sum(T*dg)/2
  a,b=.2,2.3;got=quad(work,a,b,epsabs=1e-10,epsrel=1e-10)[0];want=energy(shape(b),q,w)-energy(shape(a),q,w);max_work=max(max_work,abs(got-want));assert abs(got-want)<1e-9
print('stress-work integrations',24,'max error',max_work)
for q,w in cases:
 t,u=pred(q,w);Q=(q.T*w)@q
 for y in (.1,.5,1.,2.,5.):
  x=t[0]+.2*y**.7
  rhs=Q[0,0]/(2*y)*((x-t[0])**2+(y-t[1])**2)
  assert abs(energy((x,y),q,w)-u-rhs)<1e-10
print('power-law checks',120,'all final assertions passed')
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Maxwell solution and fixed-sector shape-energy theorem. Universal selection by classical harmonic electric flux alone is excluded within this model; full RH physical hypothesis remains OPEN. Manager: if pursuing reciprocal gauge stress, audit independence of flux species, charge selection and mechanical shape equation before treating a hex minimum as autonomous. No new spectral scans needed. Next audit: test manager's next actual candidate, especially dynamical charges and ensemble versus fixed-sector variations. No changes to old files, protected workflows, gates or schedules. No substantial fundamental discovery notification.
