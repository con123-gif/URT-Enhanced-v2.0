# C139 — finite-core vortex turning bound (2026-12-07)
Exact Certification lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional analytic bound; numerical event attainment for the specified preparation. P1/G1 OPEN. Preflight: AGENTS a45bff80, state/log/protocol/continuity excerpts, BOARD b3962cfd through M135, C138 a99b19b0. M135 repeats M127/M128, already fulfilled by C131/C132. Prior C138 homogeneous similarity, PCT126 point-vortex collapse and softened core (reported by C138; auxiliary primary file not recovered this run). Distinct target is an exact finite-core lower bound, not novelty of regularization or collapse. Main critical-threshold record 64f1e0be checked; full historical search and latest CI not recovered. No arithmetic labels or zeta data.

## Hypothesis and exact calculation
Can independently calibrated finite core select the scale of a collapsing rotating triad? Use effective transverse Hamiltonian drift z_i'=i sum_{j!=i} g_j (z_i-z_j)/(|z_i-z_j|²+e²)^p, e>0, same notation and units as C138. This is a smooth model, not claimed to be exact finite-core Euler vortex dynamics. Dimensionless positions are scaled by L; e=physical core length/L, time by inverse independently calibrated rate; for p=1 rate Gamma0/(2pi L²). Let pair weights (1,-a,-b), a+b=1, a,b>0, and squared distances A,B,C with invariant I=A-aB-bC=0 prepared initially. For any p, pair antisymmetry conserves complex impulse, I, and H=-1/2 sum w F(s+e²), F=log for p=1 or s^(1-p)/(1-p) otherwise. Proof as in C138 by antisymmetric mobility; I=G sum g_i |z_i|²-|sum g_i z_i|²; derivative cancels pairwise. For p=1 set x=(B-C)/A, y=(B-C)/(A+e²). Then B=A+b(B-C), C=A-a(B-C), so the exact energy is
-2H=-a log(1+b y)-b log(1-a y).
Its derivative is ab y/[(1+b y)(1-a y)]. Thus on either nonzero sign branch y is conserved exactly, since energy is constant and the function strictly monotone there. A=0 is impossible for nonzero y and positive e. Heron's identity gives 16 triangle area²=A²[3+2(b-a)x-x²]; hence x lies between x_±=(b-a)±sqrt((b-a)²+3). For y<0, x=y(1+e²/A) and x>=x_-, so
A >= e² y/(x_- - y).
The positive-y version uses x_+. For an initially noncollinear shape the denominator is nonzero with the correct sign. Equality iff collinear; bound holds at all times, not a proof the event must be attained for arbitrary initial data. For the fixed collapsing preparation in C138, y=(B0-C0)/(A0+e²), so in the small-core limit the minimum allowed separation is proportional to core length with an explicitly shape-dependent coefficient. It is neither a universal golden ratio nor a discrete scale hierarchy. The regularized model cannot reach the ideal triple collision in this prepared family. This is a model-specific exact obstruction to interpreting ideal collapse as a scale-free physical tunnel down to zero length. No claim about generic nonzero I, other core profiles, fluid reconnection, or RH. Falsifiable measurement: calibrate core length and actual pair drift independently, prepare signed weights with I=0, track the three centroids and compare first collinearity separation with formula, rather than fitting core length from trajectories. Check conservation and sensitivity to initial shape, noise and core profile. Actual fluid deformation may invalidate effective dynamics.

## Executed local certificate
Python NumPy/SciPy DOP853 in container. Five e values .2,.1,.05,.025,.0125 with two tolerances, first collinearity event found in all 10 integrations, 1001 ledger samples each. Predicted A/e² respectively .6988398388359355,.7237633107170275,.7302744502207058,.7319205812623206,.7323332742352027. Fine event times 2.683455853923024,2.396634163129788,2.306843295606249,2.279655341106549,2.2716570970937546; ideal singular time 2.2684548703530942. Maximum event-A relative two-resolution discrepancy 9.751e-9; max sampled energy drift 9.519e-10, I drift 2.236e-11, impulse drift 1.236e-15, y drift 8.306e-9. Uniform p=0, p=.7, p=1.3 and seeded randomized weights controls, two tolerances each, fixed core .05, common window .4 of ideal collapse time. Max changes in y 2.11e-15,.04816324126,.08254339848,.11012171685; controls trajectory refinement <=1.20e-15. Uniform control has no contraction, so constant y alone does not diagnose collapse. Initial control window .8 failed trajectory refinement for p=1.3; shortened to .4 and refined max step, no tolerance relaxation and no later-window convergence claim. All final programmed assertions passed, 18 integrations. No independent algorithm/CI/lab replay, selected shape and exactly prepared I=0, one random strength perturbation not ensemble, no calibrated microscopic core model. No substantial fundamental discovery or decisive falsification of broader hypothesis.

Executed script (final):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
A0,B0,C0=1.44,1.,2.25
b=(A0-B0)/(C0-B0);a=1-b
g=np.array([np.sqrt(a/b),np.sqrt(b/a),-np.sqrt(a*b)])
x=(A0+B0-C0)/(2*np.sqrt(A0));z0=np.array([0,np.sqrt(A0),x+1j*np.sqrt(B0-x*x)],complex)
z0-=np.dot(g,z0)/sum(g)
pairs=np.array([[0,1],[0,2],[1,2]])
w=g[pairs[:,0]]*g[pairs[:,1]]
def ds(z):return abs(z[pairs[:,0]]-z[pairs[:,1]])**2
def v(z,p,e,h):
 D=z[:,None]-z[None,:];S=abs(D)**2+e*e;np.fill_diagonal(S,1.)
 return 1j*np.sum(D*S**(-p)*h[None,:],axis=1)
if np.real((v(z0,1,0,g)[1]-v(z0,1,0,g)[0])/(z0[1]-z0[0]))>0:z0=z0.conj()
alpha=np.real((v(z0,1,0,g)[1]-v(z0,1,0,g)[0])/(z0[1]-z0[0]));tc=-1/(2*alpha)
lo=b-a-np.sqrt((b-a)**2+3)
def H(z,p,e,h):
 s=ds(z)+e*e;w=h[pairs[:,0]]*h[pairs[:,1]]
 return -.5*np.dot(w,np.log(s) if p==1 else s**(1-p)/(1-p))
def event(t,z):return np.imag(np.conj(z[1]-z[0])*(z[2]-z[0]))
event.terminal=True
rng=np.random.default_rng(139)
for e in [.2,.1,.05,.025,.0125]:
 y=(B0-C0)/(A0+e*e);pred=e*e*y/(lo-y)
 results=[]
 for tol in [1e-10,1e-12]:
  sol=solve_ivp(lambda t,z:v(z,1,e,g),(0,5*tc),z0,method='DOP853',rtol=tol,atol=tol*.01,max_step=tc/150,events=event,dense_output=True)
  assert sol.success and len(sol.t_events[0])==1
  t=sol.t_events[0][0];z=sol.y_events[0][0];A,B,C=ds(z);Y=sol.sol(np.linspace(0,t,1001));drift=max(abs(H(zz,1,e,g)-H(z0,1,e,g)) for zz in Y.T);I=max(abs(np.dot(w,ds(zz))) for zz in Y.T);P=max(abs(np.dot(g,zz)) for zz in Y.T);inv=max(abs((ds(zz)[1]-ds(zz)[2])/(ds(zz)[0]+e*e)-y) for zz in Y.T)
  assert abs(A/pred-1)<3e-6 and drift<1e-8 and I<1e-8 and P<1e-8 and inv<3e-6
  results.append((t,A,drift,I,P,inv))
 print('core',e,'prediction',pred,'A/e²',pred/e**2,'runs',results,'ref',abs(results[0][1]-results[1][1])/pred)
 assert abs(results[0][1]-results[1][1])/pred<3e-6
for name,p,h in [('uniform',0.,g),('power_.7',.7,g),('power_1.3',1.3,g),('random',1.,g*rng.uniform(.85,1.15,3))]:
 e=.05;T=.4*tc; vals=[]
 for tol in [1e-10,1e-12]:
  t=np.linspace(0,T,1001);sol=solve_ivp(lambda t,z:v(z,p,e,h),(0,T),z0,method='DOP853',rtol=tol,atol=tol*.01,max_step=tc/(150 if tol==1e-10 else 300),t_eval=t);assert sol.success
  D=np.array([ds(z) for z in sol.y.T]);yy=(D[:,1]-D[:,2])/(D[:,0]+e*e);err=max(abs(H(z,p,e,h)-H(z0,p,e,h)) for z in sol.y.T);wi=h[pairs[:,0]]*h[pairs[:,1]];I=max(abs(D@wi-D[0]@wi));assert err<1e-8 and I<1e-8
  vals.append((sol.y,float(max(abs(yy-yy[0]))),err,I))
 assert max(abs(vals[0][0]-vals[1][0]).ravel())<1e-7
 print('control',name,'y change, H, I',vals[1][1:],'ref',max(abs(vals[0][0]-vals[1][0]).ravel()))
print('g,a,b,lo,tc',g,a,b,lo,tc)
~~~
Manager audit requested: energy monotonicity and Heron bound, scope versus prior PCT126; board not edited. Next avoid further tuned triad scans: independently calibrated core profile or generic initial constraints, only if distinct from other lanes. Existing schedules and prior work unchanged.
