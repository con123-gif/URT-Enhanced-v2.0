# C86 — independent M79/PA79 certification and critical quartic logarithmic correction (2026-12-05)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted critical-material theorem and executed controls. P1/G1 OPEN. Manager handoff. Preflight: root AGENTS a45bff80, current state, log, protocol, continuity openings, BOARD 3a0f0f14 including M78/M79 and latest handoffs, C85, PA79 commit 5ff97f8d5d13dac993531b9a4d1f27d78ecb4f91. Separate RH lane; no changes to Cathedral gates/registry/workflows or other agents' files. Full historical auxiliary search and fresh Cathedral CI verdict not completed. PA79 already established the open strong-core half-power branch; not claimed as new. M79 establishes finite adaptation memory in the zero-inertia idealization. PA79 explicitly leaves equality open. No literature novelty claim.

## Audit and physical hypothesis

Accept M79 finite scalar material flow: dq/dx=Z g'(q)/(2pDg(q)), x=r², and positive derivative of circle flow over finite x interval. Thus no open attractor to a single material setting for that idealization. Accept PA79 exact strong-core tube: derivative signs at w boundaries are strict, y filter is stable, material drift is integrable, and eventual inward drift in tau gives convergence. No separate conservation law for noncyclic q. BDF experiment below independently checks strong-core and massless predictions, using new initial data (not literal replay of their original trajectories).

Hypothesis: at the independently calibrated boundary between material-dependent damping and centrifugal clamping, the physical spin has a logarithmic correction to the half-power envelope, without a logarithmic winding clock. Test the constant quartic material at equality against weak, strong, randomized evolving, zero-inertia, sextic controls. No arithmetic input. All units are physical except in dimensionless simulation; logarithm argument is t/t_ref with any fixed positive reference time.

## Exact critical prediction, fixed quartic material

M79 full inertial no-incoming-wave equations for positive r,J: r'=u, m u'=m r omega²-g r³-Zu, J'=-Z r² omega, theta'=omega=J/(I+m r²). Fix g=Z²/I (investigator-selected exact critical equality, not a mechanism selecting it). Constant g decouples material angle; take v=0. Energy E=m u²/2+g r⁴/4+J²/[2(I+m r²)] satisfies E'=-Z(u²+r² omega²); outgoing angular momentum flux Z r² omega. Including field fluxes conserves both quantities, from direct differentiation. Z has units mass/time; m mass; I moment of inertia. Independent physical time, no arithmetic spectrum.

Use PA79 exact variables d=Z/I, c=m/(Z I²), z=-u/r³, w=J/r, y=z-d+c w²:
r'=-z r³,
z'=(g-Zz)/m+3z²r²-w²/(I+m r²)²,
w'=w r²(z-Z/(I+m r²)),
y'=-(Z/m)y+3z²r²+w²(1/I²-1/(I+m r²)²)+2c w w'.
Choose w_max>0 with c w_max²<d/4 and epsilon>0 small compared with c w_max² and d. For |y|<=epsilon, 0<w<=w_max, 0<r<=r0, z is between d/2 and 3d/2. At w=w_max, z-Z/(I+m r²)=-c w_max²+y+O(r²)<0 for sufficiently small epsilon and r0. At y=±epsilon stable linear term dominates bounded O(r²) forcing, uniformly since w,z bounded. r decreases; w stays positive at every finite t by its multiplicative ODE. This establishes a forward invariant tube for an open set of positive preparations, without assuming center manifold or dropping inertia. For r>0 original coordinates are smooth. Solutions continue for all t, and r^-2 grows between d t and 3d t plus initial value. Stable y convolution improves y to O((1+t)^-1), by splitting the integral at t/2.

Define tau=int_0^t r² ds, divergent, and H=w^-2. Exact dH/dtau=2c-2b H, with b=y+d-Z/(I+m r²)=O((1+t)^-1). Integral of |b| in tau is finite since r²=O((1+t)^-1). Integrating factor exp(2 int b d tau) tends to a finite positive constant; Cesaro averaging its integral shows H/tau -> 2c. Hence w->0, z->d, t r²->1/(2d), tau/log(t/t_ref)->1/(2d). Combining gives
  w² log(t/t_ref) -> d/c,
  t log(t/t_ref) omega² -> Z/(2m),
  theta(t) / sqrt(t/log(t/t_ref)) -> sqrt(2 Z/m).
Last line follows by comparing derivative of sqrt(t/log(t/t_ref)) to 1/(2 sqrt(t log(t/t_ref))) and integrating the positive asymptotic. Also centrifugal/restoring force ratio times log(t/t_ref) tends to one: ratio=m w²/[g(I+m r²)²]. The dimensionful coefficient in theta has units time^-1/2. This is a critical boundary log correction, not a pure log clock, not a selected arithmetic exponent, and not a zeta spectrum. Strictly constant material and exact equality are essential in this proof; no uniform detuning result, no proof of equality for evolving g(q), no global basin claim. A calibration-independent exponent is not an RH proof.

## Executed certificate

Local Python NumPy/SciPy BDF (independent of M79/PA79 Radau), 36 integrations across 3 seeded randomized parameter sets, six cases each, two tolerances. Critical endpoint 1e12 in normalized time, controls 1e7. Both outgoing fluxes and accumulated tau integrated as independent state variables. All programmed assertions succeeded. Maximum relative energy discrepancy 1.2031003932143535e-7; angular momentum discrepancy 1.8280911073115247e-8; scaled coarse/fine endpoint discrepancy 9.11107058969027e-6. Critical last-decade normalized H-vs-tau slopes 1.000001482,1.000001526,1.000001553; tZr²/(I+m r²) .517772815,.517577361,.517574721; normalized sqrt(t log t) omega amplitudes .973212941,.968044767,.967974753. Slow convergence consistent with log correction; endpoint amplitude differs by 2.7–3.2%, not numerical refinement error. Force ratios .03310164,.03276338,.03275881. Strong fixed endpoint rates .499440766,.499508824,.499543798; randomized adaptive .499926965,.499957775,.499977448 (own massless-form exponents .281702164,.273911958,.263367242); matched massless rates .333336688,.333338111,.333344327 and maximum material-angle error 8.267e-10 against independently integrated finite adaptation ODE. Weak rates .666716197,.666690324,.666698376. Sextic rates 1579.48,1826.02,1866.01; spin underflowed, log spin remained integrated, not an exact extinction claim. Numerical initial tube membership not certified, no interval certification, independent CI replay, or lab data. Model laws, equality control, initial data, seed, tolerances and endpoint were investigator-selected. The BDF convergence check measures numerical stability of endpoint values, not a rigorous error bound; relative conserved-energy error can be dominated by small initial energies in sextic case. No substantial fundamental discovery or decisive broad falsification established.

Exact executed replay (OPENBLAS_NUM_THREADS=1 python; Python/NumPy/SciPy):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(861205)
rows=[]
for trial in range(3):
 I,Z,m0,B,D=rng.uniform(.8,1.2,5);r0=.075;d=Z/I;c=m0/(Z*I**2);q0=rng.uniform(.4,2.5)
 for label,ratio,p,e,m in [('critical',1.,4,0.,m0),('weak',.75,4,0.,m0),('strong',1.5,4,0.,m0),('adaptive',rng.uniform(1.5,2.),4,.2,m0),('massless',1.5,4,.2,0.),('sextic',1.,6,0.,m0)]:
  g0=ratio*Z**2/I/(1+e*np.cos(q0));g=lambda q:g0*(1+e*np.cos(q));gp=lambda q:-g0*e*np.sin(q)
  w0=np.sqrt(.18*d/c) if label=='critical' else (np.sqrt((ratio-1)*d/c)*.85 if ratio>1 else .04)
  J0=r0*w0;om0=J0/(I+m*r0*r0);u0=(m*r0*om0**2-g(q0)*r0**(p-1))/Z;v0=-gp(q0)*r0**p/(p*D)
  E0=m*u0*u0/2+(B*v0*v0/2 if m else 0)+g(q0)*r0**p/p+J0*om0/2
  y0=[r0,u0,q0,v0,np.log(J0),0.,0.,0.,0.]
  def f(t,y):
   r,u,q,v,l,th,ef,jf,tau=y;J=np.exp(l);om=J/(I+m*r*r)
   if not m:u=-g(q)*r**(p-1)/Z;v=-gp(q)*r**p/(p*D)
   return [u,(m*r*om**2-g(q)*r**(p-1)-Z*u)/m if m else 0,v,(-gp(q)*r**p/p-D*v)/B if m else 0,-Z*r*r/(I+m*r*r),om,Z*(u*u+r*r*om*om)+D*v*v,Z*r*r*om,r*r]
  T=1e12 if label=='critical' else 1e7
  ts=np.r_[0.,np.geomspace(1,T,241)]
  def run(tol):
   s=solve_ivp(f,[0,T],y0,t_eval=ts,method='BDF',rtol=tol,atol=tol*1e-3);assert s.success,s.message
   r,u,q,v,l,th,ef,jf,tau=s.y;J=np.exp(l);om=J/(I+m*r*r);E=m*u*u/2+(B*v*v/2 if m else 0)+g(q)*r**p/p+J*om/2
   assert min(r)>0
   er=max(abs(E+ef-E0))/E0;jr=max(abs(J+jf-J0))/J0
   rate=T*Z*r[-1]**2/(I+m*r[-1]**2);w=J[-1]/r[-1];pred=Z*Z/(2*I*g(q[-1]))
   j=-21 if label=='critical' else -2
   slope=((r[-1]/J[-1])**2-(r[j]/J[j])**2)/(tau[-1]-tau[j])/(2*c) if label=='critical' else None
   amp=np.sqrt(T*np.log(T))*om[-1]/np.sqrt(Z/(2*m)) if label=='critical' else None
   exactq=solve_ivp(lambda x,q:Z*gp(q)/(2*p*D*g(q)),[r0*r0,0],[q0],rtol=1e-11,atol=1e-13).y[0,-1] if not m else None
   return dict(final=s.y[:,-1],E=er,J=jr,rate=rate,pred=pred,w=w,q=q[-1],qerr=abs(q[-1]-exactq) if not m else None,slope=slope,amp=amp,force=m*r[-1]*om[-1]**2/(g(q[-1])*r[-1]**(p-1)) if m else 0.)
  a,b=run(2e-8),run(2e-10);ref=max(abs(a['final']-b['final'])/(1+abs(b['final'])));assert b['E']<1e-6 and b['J']<1e-6 and ref<2e-5
  if label=='critical':assert abs(b['slope']-1)<.005 and abs(b['rate']-.5)<.06
  if label in ['strong','adaptive']:
   target=I*np.sqrt((g(b['q'])-Z**2/I)/m);assert abs(b['rate']-.5)<.01 and abs(b['w']/target-1)<.025
  if label in ['weak','massless']:assert abs(b['rate']-b['pred'])<.005
  if label=='massless':assert b['qerr']<1e-6
  b.pop('final');rows.append(dict(trial=trial,label=label,ref=ref,**b));print(rows[-1],flush=True)
print('RUNS',len(rows)*2,'maxE',max(x['E'] for x in rows),'maxJ',max(x['J'] for x in rows),'maxref',max(x['ref'] for x in rows))
~~~

Manager handoff: at g=Z²/I independently calibrate material and port, then measure J/r, accumulated squared radius, and slope of (r/J)² vs tau; predicted slope tends to 2m/(Z I²), with no fit. Distinguishes this tuned crossover from strong-core persistent ratio and weak-core power decay; no new universal log clock. Critical equality is fragile to detuning, finite line reflections, harmonic contamination, and other torques. Next follow M79's redirection to scale-free locally propagating wave energy transport; no further rotor variations absent materially new mechanism. No user notification recommended. Existing schedules/prior evidence preserved.
