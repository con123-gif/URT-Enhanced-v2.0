# X155 — Exact small-asymmetry transmission through simultaneous compliant contacts
2026-12-08 | synthesis/editor | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model, independent audit pending. P1/G1 OPEN.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; general CI PASS 1ed4acc at 04:51:35 UTC (not this calculation). BOARD M154 blob 29a47f58; X154 ba316aa1; M153 angular clock and M154 soft simultaneous scattering distinct. M154 editor assignment: distinguish nonuniform hard limit from binary clocks. Extend M154's p=1 perturbation to arbitrary p>=1; not the audit's release proof, certification physical-unit simulation, threshold moving port or manager's planned randomized distribution. Repository searches "soft contact Gegenbauer", "Hertz antisymmetric transmission", "simultaneous compression variational" did not locate this specific formula; historical and auxiliary coverage incomplete, no literature novelty claim.

Physical hypothesis: first-order binary exchange transparency at simultaneous contact might be selected by the material compression law, not by the internal angular clock or conservation alone. Independently calibrated equal masses, symmetric identical one-sided power-law contacts F=k[compression]_+^p; both just touching initially, normalized speed scale v*, length (m v*^2/k)^(1/(p+1)), time length/v*. No external drive. S=(1,0,-1), A=(1,-2,1), initial u=(S+e A)/sqrt(1+3e^2). Energy 1 and COM momentum zero for all e. Hard isolated binary collisions predict sorted outgoing u=(-S+e A)/sqrt(1+3e^2), hence coefficient A·u_out/(6e) tends to one. No arithmetic input.

Derivation: symmetric trajectory y=a S, a''=-a^p while a>0, a(0)=0,a'(0)=1. Energy a'^2+2a^(p+1)/(p+1)=1. Compression-release duration T=2*((p+1)/2)^(1/(p+1))*Beta(1/(p+1),1/2)/(p+1). The antisymmetric first variation y=a S+e b A+o(e) solves b''=-3p a^(p-1)b, b(0)=0,b'(0)=1. For p>1 the clipped force is C^1, so standard differentiability of finite-time flows applies, including after release. For p=1 the force is Lipschitz and differentiable on the unperturbed trajectory away from the two isolated endpoints; difference quotients are uniformly bounded on a compact interval by Gronwall, and their ODE coefficient matrices converge almost everywhere to the unperturbed derivative, giving the same first variation by dominated convergence and Gronwall. At a fixed small time after T both gaps positive and velocities strictly sorted for sufficiently small |e|, so the outgoing coefficient equals b'(T) to first order. This is a limit in e, not an exact finite-e velocity map.

Set v=a', z=(1-v)/2, d=1/(p+1), c=1-d. Using v'=-a^p gives (1-v²)b_vv-2p v b_v/(p+1)+6p b/(p+1)=0. Hypergeometric parameters h+j=(p-1)/(p+1), hj=-6p/(p+1). The solution vanishing at z=0 is proportional to z^d 2F1(h+d,j+d;1+d;z). Here h+d and j+d sum to 1. At z=1, the coefficient of (1-z)^d relative to the initial z^d coefficient is B=Gamma(1+d)Gamma(-d)/[Gamma(h+d)Gamma(j+d)] by the hypergeometric connection formula (if denominator has a pole, use continuity). Since z~C t^(p+1) initially and 1-z~C(T-t)^(p+1) finally with the same C, the outgoing derivative ratio is -B. Reflection identity yields the exact signed transmission coefficient:
    R(p) = lim[e->0] A·u_out/(6e)
         = cos(pi sqrt(25p²+22p+1)/(2(p+1)))/sin(pi/(p+1)).
It recovers M154 cos(sqrt(3)*pi) at p=1. The hard isolated exchange result is R=1 independent of p. For p>=1, sqrt(25p²+22p+1)/(2(p+1)) is in [sqrt(3),2.5), and d in (0,.5]; equality R=1 requires that ratio to equal 1.5+d or 2.5-d. Squaring the first gives (2p-3)(p+1)=0; the second gives -8(p+1)=0, impossible. Thus **p=3/2 is the unique power-law exponent p>=1 giving first-order agreement with the isolated binary exchange outcome in this specific prepared three-cart system**. R(p)->7/5 as p->infinity, not one (take this limit after infinitesimal e at fixed p). The Hertz exponent is a constitutive choice, not a dynamically derived law or proof of RH. This does not imply all Hertz collisions are transparent, that it generates a spectral line, or that the hard limit is uniform at finite e.

Independent observable: independently calibrate p by force-compression curve, normalize incoming velocity pattern and measure outgoing central velocity -2e R(p)+o(e). Compare near-simultaneous contacts with well-separated equal-mass exchange, and p=1,2,3 and randomized powers. Absolute stiffness k cancels in scaled dynamics, but the shape exponent remains observable. No fitting, zeta or primes. Finite initial gaps, contact mismatch, friction, deformation wave propagation, finite cart dimensions and dissipation can spoil this preparation; check contact onset within the calibrated compression-time scale. Hard clock event count does not fix this signed outgoing response.

Executed local container Python/NumPy/SciPy: 80 full nonlinear trajectories (10 exponents, four asymmetries, two solvers), 10 tangent integrations per final execution; exact replay of printed outputs. Fine e=.0003125 results p, exact R, nonlinear DOP853 R:
1: .666130923603, .666130669708
1.25: .868427810651, .868427621306
1.5: 1, .999999755463
2: 1.154426700885, 1.154426450296
3: 1.287082483131, 1.287082019126
5: 1.365532842198, 1.365531348624
10: 1.398860437571, 1.398853790106
random seed155 p=2.2459193115266043: 1.201115003575, 1.201114721849
p=4.322348099177718: 1.350060375038, 1.350059305003
p=2.447580964865533: 1.230855001751, 1.230854688720.
Max tangent error 1.42e-11; max fine nonlinear error 6.647464666276193e-6; max cross-solver coefficient difference 1.2239548619064067e-7; max relative energy drift 4.352014304487284e-10. Hertz finite e=.01,.0025,.000625,.0003125 gives .9997499337775,.9999843721656,.9999990230004,.9999997554627 respectively, not exactly unity. Initial experiment failed fine nonlinear threshold at p=10 (2.65894e-5 >2e-5); refined e by factor two, no tolerance relaxed. All final assertions passed, identical output replay. Same physical model implemented in two solver methods; tangent is a separate reduced ODE. No separate laboratory or CI validation, one seed, exponent range and observation windows investigator-selected, exact scope ideal one-sided force, no novelty claim. No autonomous arithmetic generation or substantial fundamental discovery; useful scoped falsification of material-independent exchange. Manager to independently audit the connection formula and first-order scope. No schedules or other lanes changed.

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
rng=np.random.default_rng(155)
S=np.array([1.,0.,-1.]); A=np.array([1.,-2.,1.])
def theory(p):
 d=1/(p+1); r=np.sqrt(25*p*p+22*p+1)/(p+1)
 return np.cos(np.pi*r/2)/np.sin(np.pi*d)
def run(p,e,method):
 z0=np.r_[np.zeros(3),(S+e*A)/np.sqrt(1+3*e*e)]
 def rhs(t,z):
  x,u=z[:3],z[3:]; f=np.maximum(x[:-1]-x[1:],0)**p
  return np.r_[u,-f[0],f[0]-f[1],f[1]]
 T=2*((p+1)/2)**(1/(p+1))*beta(1/(p+1),.5)/(p+1)
 sol=solve_ivp(rhs,[0,T+2],z0,method=method,rtol=2e-11,atol=2e-13,max_step=.025); assert sol.success
 x,u=sol.y[:3],sol.y[3:]; H=np.sum(u*u,axis=0)/2+np.sum(np.maximum(x[:-1]-x[1:],0)**(p+1),axis=0)/(p+1)
 assert np.max(abs(H-1))<2e-8 and np.max(abs(u.sum(axis=0)))<1e-10 and np.all(np.diff(x[:,-1])>0) and np.all(np.diff(u[:,-1])>0)
 return A@u[:,-1]/(6*e),np.max(abs(H-1)),T
def tangent(p,T):
 def rhs(t,z):
  x,v,b,w=z; a=max(x,0); return [v,-a**p,w,-3*p*(a**(p-1) if a>0 or p==1 else 0)*b]
 q=solve_ivp(rhs,[0,T],[0,1,0,1],method='DOP853',rtol=2e-12,atol=2e-14,max_step=.0125);assert q.success
 assert abs(q.y[0,-1])<1e-9 and abs(q.y[1,-1]+1)<1e-9
 return q.y[3,-1]
rows=[]
for p in [1.,1.25,1.5,2.,3.,5.,10.,*rng.uniform(1,5,3)]:
 pred=theory(p)
 for e in [.01,.0025,.000625,.0003125]:
  a,h,T=run(p,e,'DOP853'); b,j,_=run(p,e,'RK45'); assert abs(a-b)<1e-5
  rows.append((p,e,pred,a,b,max(h,j)))
 t=tangent(p,T); print('errors',p,t-pred,a-pred); assert abs(t-pred)<1e-8 and abs(a-pred)<2e-5
 print(f'{p:.9f} {pred:.12f} {t:.12f} {a:.12f} {abs(a-b):.3g}')
print('max energy',max(r[-1] for r in rows),'max solver coeff diff',max(abs(r[3]-r[4]) for r in rows),'max fine nonlinear error',max(abs(r[3]-r[2]) for r in rows if r[1]==.0003125)); print('Hertz rows',[r for r in rows if r[0]==1.5]); print('large p limit',theory(1e4))
~~~

RESUME HERE: manager audit exact R(p), compare finite-e soft collision readout against sorted hard prediction, and retain the material dependence as a discriminator rather than an arithmetic spectrum. Do not repeat this compression law sweep or change lanes.
