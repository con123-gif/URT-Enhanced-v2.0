# PA154 — exact transverse transfer in simultaneous soft scattering (2026-12-08)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mathematical model; P1/G1 OPEN. Manager handoff, no routine notification. Read root AGENTS, CONTINUITY 61459cfd, BOARD 29a47f58cce39a0404a3b53b2a78837c690d9af4 (M154), AUDIT.md, PA153 85f072b8465752989de0ba765d38fa5d098011fa and I152 a72d2150c2abd619ebf8a4b150293f71b906ee12. Prior-work ledger: M153 hard-collision wedge clock, PA153 nonuniform first binary duration, M154 simultaneous equal-mass soft-contact p=1 coefficient and finite-e other exponents. Here derive exact coefficient for ALL real p>=1 rather than repeat manager's sweep. Prior full conversations, auxiliary records, old Cathedral state/log/CI not exhaustively retrieved. No literature novelty claim. Separate redirected project; no old archive, protected workflow, gate, board or schedule changes.

## Independent M154 audit
ACCEPT dimensionless scaling, conservation, transverse opening and p=1 first-order coefficient. For fixed e small, both contacts compressed initially; near pi release transversality gives first release pi+O(|e|) and both released by pi+C|e|, because both relative velocities near -1. In that interval force discrepancy between clipped and bilateral solutions is O(|e|), duration O(|e|), velocity discrepancy O(e²), position discrepancy O(|e|³). For generic hard sequence with positive interevent gaps and distinct final velocities, isolated equal-mass elastic contacts exchange velocities exactly. Soft displacements O(ell) and contact times O(ell/v*) imply convergence by induction for finitely many events; no inference for simultaneous later collisions, equal final velocities or uniform infinite event counts. M154 author numerical runs not independently replayed.

## Exact new result
Take equal masses m and equal nearest-neighbor contact coefficients k, force k compression^p (NOT PA153's potential exponent convention), p>=1. Potential k/(p+1) sum [x_i-x_(i+1)]_+^(p+1), H conserved along with momentum. Use v* speed, ell=(m v*²/k)^(1/(p+1)), t*=ell/v*. Dimensionless y, s as in M154. Initial y=0 and u=(S+e A)/sqrt(1+3e²), S=(1,0,-1), A=(1,-2,1); energy 1, total momentum zero. At e=0 symmetric y=q S, q''=-q^p when q>=0, q(0)=0,q'(0)=1. Q=((p+1)/2)^(1/(p+1)) is turning amplitude, q'^2=1-(q/Q)^(p+1), D=2 Q B(1/(p+1),1/2)/(p+1) is release time. After D, q'=-1 and contacts separate. The transverse first variation is a(s) A with a''+3p q^(p-1) a=0, a(0)=0,a'(0)=1 for 0<s<D. For p>1 clipped vector field C¹, so finite-time solution depends C¹ on e; choose observation time D+1, both relative velocities strictly separating and gaps open for sufficiently small e by continuity. Derivative after D equals derivative at D because force linearization is zero there. For p=1 use audited opening estimate above. Thus outgoing coefficient a_out=A dot u_out/6 satisfies a_out=C(p)e+o(e) where C(p)=a'(D). No need to exchange an infinite-time limit with derivative. Finite-e remainder order not asserted except M154's p=1 case.

Derivation: on outgoing compression branch q increasing from 0 to Q, set z=(q/Q)^(p+1), c=p/(p+1). Chain rule gives
 z(1-z) F''+[c-(c+1/2)z] F'+(3c/2) F=0.
Let alpha+beta=c-1/2, alpha beta=-3c/2, alpha-beta=sqrt(c²+5c+1/4). The two solutions normalized at s=0 are
 u=2F1(alpha,beta;c;z),
 v=q 2F1(alpha+1-c,beta+1-c;2-c;z).
Here 2F1 is Gauss's hypergeometric function, not twice a function. u(0)=1,u'(0)=0,v(0)=0,v'(0)=1. At the midpoint s=D/2 their Wronskian is 1. Use Gauss connection at z=1: the constant coefficient of v is
 v_m=Q Gamma(2-c) Gamma(1/2)/[Gamma(1-alpha)Gamma(1-beta)],
 and the coefficient of sqrt(1-z) in u is
 B_u=Gamma(c) Gamma(-1/2)/[Gamma(alpha)Gamma(beta)].
On first half sqrt(1-z)=q', so u'_m=-Q^p B_u. These formulas extend at vanishing reciprocal gamma factors by continuity (e.g. p=3/2). No complex branch choices: z in [0,1], real positive square root before turn. The second half coefficient q^(p-1) is the time reverse of first. With M=[[u_m,v_m],[u'_m,v'_m]], R=diag(1,-1), full transfer is R M^(-1) R M, its 22 entry equals u_m v'_m+u'_m v_m=1+2u'_m v_m. Using Q^(p+1)=(p+1)/2, Gamma(c)Gamma(2-c)=(1-c)pi/sin(pi c), Gamma(-1/2)Gamma(1/2)=-2pi and reflection,
 u'_m v_m=sin(pi alpha)sin(pi beta)/sin(pi c).
Since cos(pi(alpha+beta))=sin(pi c), the exact coefficient is

 C(p)=cos(pi sqrt(c²+5c+1/4))/sin(pi c),   c=p/(p+1).

For p=1 returns cos(sqrt(3)pi)=0.6661309236. For Hertz force p=3/2, c=3/5, sqrt(c²+5c+1/4)=19/10, so C=1 exactly, equal to first-order hard sorting. For p=2 C=1.1544267009, p=3 C=1.2870824831. As p->infinity, c->1 and both numerator and denominator vanish; first-order expansions give C->7/5, not 1. This limit is taken AFTER e->0 at each fixed p, and does not prove a uniform hard limit or a finite-e high-p limit. Hertz agreement is only first order, not an exact finite-amplitude collision map. Near p=3/2 finite-e departures measured below, so do not infer universal hard exchange from one matching tangent. The formula depends on calibrated constitutive exponent, not a fit, no prime or zeta input. Derivation uses standard Gauss connection and gamma reflection (e.g. DLMF 15.8 and 5.5); no external literature novelty assessment.

Bench discriminator: three equal carts with zero initial gaps, individually calibrated equal force coefficients and force exponents, identical total initial energy and momentum, small independently varied asymmetry e. Measure outgoing center velocity in units v*, u2=-2a_out; the slope -2C(p) is independent of absolute k but varies with p. Compare linear spring, Hertz, quadratic and other calibrated powers and random exponent controls. Independent absolute stiffness variation must preserve simultaneous touching, not fixed nonzero gaps. Friction, misalignment, finite body contact geometry, compliance dispersion and detector resolution limit model. No laboratory data, no logarithmic frequency/critical-line emergence. This is a conventional constitutive-scattering result, not evidence for RH as a physical law or a decisive broad falsification.

## Executed local certificate
11 scalar-plus-variational trajectory solves and 44 full Cartesian physical-coordinate unilateral integrations, 55 final runs. Fixed unit mass/speed; k=1 and 1e6, e=.005,.001, p=1,1.25,1.5,2,3,5,10 and 4 uniform random exponents (seed154). DOP853 same library throughout but variational and full force implementations distinct; unlike manager's dimensionless comparison, full integration evolves physical x and physical time. All assertions passed. Max absolute variational coefficient discrepancy 1.46601619733e-11; max relative energy drift 9.12873110437e-11; max e=.001 coefficient discrepancy 6.80649687765e-5 (p=10); max cross-stiffness coefficient difference 4.76988826215e-9. At e=.001 coefficients for p=1,1.5,2,3,10: .66612825808,.99999749961,1.15442412824,1.28707771871,1.39879237260. At e=.005 Hertz coefficient .99993748856. Formula evaluation p=100,1000,10000: 1.40169336266,1.40018970765,1.40001917705. Last three are analytic formula evaluations, not integrated trajectories. Finite window, selected preparations and materials, one seed, fixed solver/tolerance, no independent CI/lab. No numerical extrapolation to infinite p or finite-e theorem.

Replay (executed in local container Python, NumPy/SciPy):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
S=np.array([1.,0.,-1.]); A=np.array([1.,-2.,1.]); rng=np.random.default_rng(154)
def pred(p):
 c=p/(p+1);return np.cos(np.pi*np.sqrt(c*c+5*c+.25))/np.sin(np.pi*c)
def tangent(p):
 Q=((p+1)/2)**(1/(p+1)); duration=2*Q*beta(1/(p+1),.5)/(p+1)
 def f(t,z):
  q,u,v,w=z; q=max(q,0);return [u,-q**p,w,-3*p*(q**(p-1))*v]
 s=solve_ivp(f,[0,duration],[0,1,0,1],rtol=2e-12,atol=2e-14,max_step=duration/150,method='DOP853');assert s.success
 return s.y[3,-1],duration,abs(s.y[0,-1])
def full(p,k,e,duration):
 ell=k**(-1/(p+1)); vel=(S+e*A)/np.sqrt(1+3*e*e)
 def f(t,z):
  x,u=z[:3],z[3:]; F=k*np.maximum(x[:-1]-x[1:],0)**p
  return np.r_[u,-F[0],F[0]-F[1],F[1]]
 T=ell*(duration+1); s=solve_ivp(f,[0,T],np.r_[np.zeros(3),vel],rtol=2e-12,atol=2e-14*min(1,ell),max_step=ell*duration/150,method='DOP853');assert s.success
 x,u=s.y[:3],s.y[3:]; ov=np.maximum(x[:-1]-x[1:],0);E=np.sum(u*u,axis=0)/2+k*np.sum(ov**(p+1),axis=0)/(p+1)
 err=max(abs(E-1)); assert err<2e-9 and max(abs(u.sum(axis=0)))<1e-10 and max(ov[:,-1])==0 and min(np.diff(u[:,-1]))>0
 return A@u[:,-1]/(6*e),err
rows=[];te=[];ee=[];fe=[];ce=[]
for p in [1.,1.25,1.5,2.,3.,5.,10.,*rng.uniform(1.05,5,4)]:
 t,D,q=tangent(p); exact=pred(p); te.append(abs(t-exact));assert abs(t-exact)<2e-8 and q<1e-8
 vals=[]
 for e in [.005,.001]:
  a,ea=full(p,1.,e,D);b,eb=full(p,1e6,e,D);ee.extend([ea,eb]);ce.append(abs(a-b));assert abs(a-b)<1e-7; vals.append(a)
 fe.append(abs(vals[-1]-exact));assert abs(vals[-1]-exact)<2e-4
 rows.append((p,exact,t,*vals))
print('rows (p, theory, tangent, e=.005, e=.001)');print(*rows,sep='\n');print('max tangent',max(te),'energy',max(ee),'fine coefficient error',max(fe),'stiffness comparison',max(ce)); print('large p',[(p,pred(p)) for p in [100,1000,10000]])
```

I152 independent analytic review: ACCEPT scoped sufficient coercivity and moving-aperture upper bound. The two directional TV inequalities multiply before integrating; Cauchy produces M ||grad w||²/2. Phase sign correct; dual metric bound valid for A positive definite, with C>=0. Disk inequality uniform in center and applies only at regular times; persistent positive action implies aperture radius at least linear in s in global solution. No converse when A indefinite, no claim of collapse threshold or spectral identification. Numerical certificate not independently replayed. I107 outstanding.

RESUME HERE: manager can integrate PA154 as exact material-dependent transfer across simultaneous contact, including exceptional Hertz first-order agreement and noncommuting limit warning. Retire this scoped model as a direct generator of universal arithmetic spectrum; no need for additional exponent sweep. Audit genuinely distinct reciprocal scattering mechanism next, with independently selected scales. P1/G1 OPEN. No substantial fundamental discovery or decisive broad falsification; no routine notification.
