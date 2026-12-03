# PA48 — critical impedance boundary of the autonomous expanding oscillator
2026-12-03. Independent audit. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional model asymptotics, locally executed numerical certificate. No fundamental-law discovery or broad decisive falsification.

Preflight: AGENTS 8db0201d, state 4b9a3263, research log 27f612a6, protocol ca67d897, continuity 61459cfd, BOARD M48 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81, AUDIT_PA47 b2d47605, PG47 6322b4b1 (read at PA47 commit), PG48 18f3860d, PCT48 8b7907af, separate Cathedral summary 029c0970 (PASS 18:38:22 UTC run 47170877413, unrelated to this test). Exact-certification guessed file name returned 404; no claim of full peer-history or original November transcript recovery. Current user correction and previous audit handoffs used. M48 assigned strict cases to exact-certification; the equality boundary is explicitly left open, addressed here independently. No prior files, queue, workflows, schedules or gates changed.

## Review of M48 and peer scope
Hamilton equations follow by differentiating the canonical positive energy, with R dimensionless, I mass times length squared, p momentum, w inverse time. Rddot is positive for a=nu+d>0 and b=-nu+d<0, and E_z=-aT+bV with z=log R; E decreases between the claimed exponential bounds. Since v0>0, R grows without finite-time blowup by total-energy bound; v tends to sqrt(v0²+2E0/I). A=E/Omega gives A_z/A=d(V-T)/E. d=0 is exact rather than adiabatic. For nu=1, normalized quadrature generator has trace zero; eliminate p to get q''+(d+v'/v)q'+(w/v)^2q=0 (z derivatives). Liouville substitution Q=e^(dz/2)sqrt(v)q and limiting coefficient k²-d²/4 are correct. In strict oscillatory regime, constant positive comparison frequencies give lower and upper asymptotic bounds on successive zero spacings tending to pi/sqrt(k²-d²/4); strict negative case integration by parts excludes two late zeros. Bounds depend on nu, d, initial energy and calibrated material law. No error found within this finite-dimensional model; no identification with a real moving-boundary PDE or arithmetic.

PG47: spatial dilation kinetic factors R² and R^0 follow from quadratic terms and F_0i scaling; U''=8 sqrt(BV) at balance; I2>=2V follows from the 2D integration by parts; Gamma ratio I_scalar/V=4m/(2m-1), giving 4-2/m for limiting squared reduced frequency under the specified profile and negligible I4. This is a trial-manifold Rayleigh quotient, not a full PDE eigenmode; differing trial values do not prove differing exact minimizers. PG48 numerical BVP enforces an exterior leading power boundary condition; its finite-aperture receipts alone do not prove a global solution or its full spectral measure. PCT47: Fourier static response -(h+k²/(4n0))^-1 V is correct at linear order; same-sign interaction correction is negative and minimized at coincident centers for identical translated profiles by positive-definite kernel/Cauchy–Schwarz, not a positive equilibrium-spacing selector; momentum signs follow by differentiating the translated potential. PCT48: Schur complement static counterterm gives F(z)=Omega²-z-z int |Bhat|²/[D(D-z)] dk/(2pi), strictly decreasing below gap; edge field square integrability distinguishes Bhat~k² from k. These checks are analytical only, peer numerical runs not replayed. Prepared equilibrium separation and static counterterm do not establish spontaneous geometry or irreversibility.

## New exact equality-boundary result
Keep the manager's autonomous Hamiltonian at nu=1, |d|<1:
H=Iv²/2 + p²/(2 mu R^(1+d)) + mu w² R^(-1+d) q²/2, v=Rdot>0, R(0)=1, w,mu,I positive. Use nonzero initial mode energy E0 and initial v0>0. Let v_inf=sqrt(v0²+2E0/I), k=w/v_inf>0. Then for x=sqrt(mu w) R^(d/2)q, y=p/(sqrt(mu w) R^(d/2)), u=(x,y)^T and z=log R, the exact system is
u'=(N+B(z))u,
N=[[d/2,k],[-k,-d/2]],
B=(w/v-k)[[0,1],[-1,0]].
This z is a coordinate on an actual autonomous trajectory, not a prescribed logarithmic time. Work transferred between mode and scale is conserved. The critical equality can only occur if 2k<1 in this material family; take d=+2k or -2k. N²=0 but N is nonzero. With alpha=1-|d|>0, energy bound E<=E0 exp(-alpha z) and v_inf²-v²=2E/I imply B=O(exp(-alpha z)). Constants may depend on the fixed trajectory parameters.

Set c(z)=(Id-zN)u(z) exactly. Its linear equation along the given (possibly nonlinearly coupled) trajectory is c'=F(z)c, F=(Id-zN)B(Id+zN). Norm F=O((1+z)^2 exp(-alpha z)), integrable. For this fixed coefficient trajectory, fundamental matrix and inverse are uniformly bounded by exp(int ||F||), and converge by integrability; their limits are mutually inverse. Thus c_infty exists and is nonzero for nonzero initial u. (No assertion that the map of initial data to c_infty is globally linear, since v depends on u.) Integrating the tail yields c(z)-c_infty=O((1+z)^2 exp(-alpha z)). Consequently
u(z)=c_infty+z N c_infty+O((1+z)^3 exp(-alpha z)).
This is stronger than a mere zero-frequency limit. Since A=(x²+y²)/2 and E=w exp(-z) A, the normalized action either grows quadratically with log R if N c_infty !=0 or tends to a positive constant if N c_infty=0. More precisely,
A=||N c_infty||² z²/2 + (c_infty dot N c_infty) z + ||c_infty||²/2 + o(1).
There is no claim about existence or measure of exceptional initial preparations with N c_infty=0. In both cases E decays, not grows, and v tends to v_inf. A bootstrap gives B=O((1+z)^2 exp(-z)), hence remainder O((1+z)^5 exp(-z)); not needed for the conclusions.

At equality the first component of any nonzero vector in ker N is nonzero since k>0; the same is true for any nonzero N c_infty (range N=ker N). Thus x, and hence physical q, has fixed nonzero sign eventually, either from its linear term or its nonzero constant. No indefinitely oscillating logarithmic clock at equality. Zeros on compact intervals are isolated by uniqueness of the homogeneous q equation along the trajectory (q=q'=0 would imply zero initial oscillator); there are finitely many total. No universal critical coefficient of 1/2: the actual threshold is |d|=2w/sqrt(v0²+2E0/I), dependent on initial energy, speed and impedance. At fixed material d !=0 within the model, varying source energy or launch speed can traverse the boundary even when the frozen spectrum w/R is identical. This is a model-specific nonadiabatic critical-slowing prediction, not an RH law, prime mode generation, or a claim of literature novelty.

Physical discriminator: calibrate modal mass and stiffness as functions of length independently, and measure initial launch speed and both energies. At the calibrated boundary compare the late measured scaled displacement R^(d/2)q against an affine function of log R, and compare the squared normalized quadrature amplitude against a quadratic in log R. The coefficients are phase-dependent, not fitted universal numbers. On either side independently measure the zero spacing or cessation of crossings; include d=0 exact action control with identical frozen spectrum and initial energy. Finite observed zero counts alone cannot establish infinite or finite asymptotic oscillations. Any physical test needs finite travel, noise, other modes, backreaction, material validity and calibration uncertainties considered; simulation covers very large R, not a laboratory prediction of accessible asymptotic range. Positive energy and finite initial energy are essential assumptions. No physical field equation derived or validated.

## Executed independent physical-time receipt
Local Python NumPy/SciPy DOP853, 8 independently chosen material/initial-energy profiles (5 seeded randomized), 48 equality trajectories (both signs, 3 phases), 48 strict/matched-action controls, 12 paired tolerance refinement executions. Evolved R,q,p,v in physical time with terminal R=e^22, not M48's z-coordinate equations. Initial d was deliberately scanned around the independently derived threshold, not fitted to arithmetic. All assertions passed first run. Maximum sampled relative energy drift 1.09428022e-11, action normalization discrepancy 2.44249065e-15, terminal relative speed discrepancy 1.49161750e-9. Last 3 log-length units: max transformed c drift 2.05169969e-7, normalized affine quadrature discrepancy 5.19478412e-9, normalized quadratic action discrepancy 3.69744826e-9, affine slope discrepancy 1.41434753e-8. Max control energy drift 1.06243903e-11; max paired refinement endpoint discrepancy 3.60006926e-11. In tested equality phases the quadratic coefficient ||Nc(z_end)||²/2 ranged .000422050345 to .194957392 in chosen action units; terminal A/A0 .0443869288 to 83.0464659. These use the terminal c as an estimator of c_infty; not independent fitted predictions of its value or proof all preparations have nonzero slope. d=0 control A/A0 1.00000000000367–1.00000000001195. Strict ratios |d|/(2k)=.6 and 1.4 respectively terminal A/A0 .285810109–3.96064169 and 9.30959326–14004.1885; sampled crossings only 0–1 and 0 respectively, insufficient as asymptotic evidence. Refinement is not interval validation or independent CI. Generic power-law frequency controls are already M48's 4 runs; not replayed here (our controls keep nu=1 to isolate impedance and equality). No lab validation, no arithmetic inputs or emergent arithmetic spectrum.

Exact executed reproduction (/tmp/pa48.py; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(48120348)
# Dimensionless numerical units, mu=1. R evolved in physical time, not prescribed.
# I, w, v0 and initial A set independently; scan impedance around derived boundary.
profiles=[(1.,.35,2.,.7),(1.4,.6,2.8,.8),(2.,.4,1.8,1.2)]
for _ in range(5):
 I,w,A0=rng.uniform(.6,1.8),rng.uniform(.2,.6),rng.uniform(.5,1.4)
 v0=rng.uniform(2.5,3.5); profiles.append((I,w,v0,A0))
def run(I,w,v0,A0,phase,side,ratio,zend=22,tol=2e-11):
 vf=np.sqrt(v0*v0+2*w*A0/I); k=w/vf;d=side*2*k*ratio
 assert abs(d)<1
 q0=np.sqrt(2*A0/w)*np.cos(phase);p0=np.sqrt(2*A0*w)*np.sin(phase)
 def rhs(t,Y):
  R,q,p,v=Y;T=p*p/(2*R**(1+d));V=w*w*q*q*R**(-1+d)/2
  return [v,p/R**(1+d),-w*w*R**(-1+d)*q,((1+d)*T+(1-d)*V)/(I*R)]
 Rmax=np.exp(zend)
 def stop(t,Y):return Y[0]-Rmax
 stop.terminal=True;stop.direction=1
 s=solve_ivp(rhs,(0,Rmax/v0),[1,q0,p0,v0],method='DOP853',rtol=tol,atol=tol*.01,events=stop,dense_output=True)
 assert s.success and len(s.t_events[0])==1
 te=s.t_events[0][0]; t=np.expm1(np.linspace(0,np.log1p(te),2201));t[-1]=te
 R,q,p,v=s.sol(t);z=np.log(R);T=p*p/(2*R**(1+d));V=w*w*q*q*R**(-1+d)/2
 E=T+V; H=E+I*v*v/2;x=np.sqrt(w)*R**(d/2)*q;y=p/(np.sqrt(w)*R**(d/2));u=np.array([x,y]);A=np.sum(u*u,axis=0)/2
 N=np.array([[d/2,k],[-k,-d/2]])
 drift=np.max(abs(H/H[0]-1)); acterr=np.max(abs(A/(E*R/w)-1));assert drift<2e-8 and acterr<1e-12
 assert abs(z[-1]-zend)<1e-8
 ans={'drift':drift,'acterr':acterr,'vrel':abs(v[-1]/vf-1),'k':k,'d':d,'ratio':ratio,'phase':phase,'zeros':int(np.count_nonzero(q[1:]*q[:-1]<0)),'Aend':A[-1]/A0}
 if ratio==1:
  assert np.linalg.norm(N@N)<1e-14
  c=u-z*(N@u);B=N@c[:,-1];clast=c[:,-1]
  i=np.argmin(abs(z-(zend-3))); affine=clast[:,None]+B[:,None]*z[i:]
  afferr=np.max(np.linalg.norm(u[:,i:]-affine,axis=0)/(1+np.linalg.norm(u[:,i:],axis=0)))
  cerr=np.linalg.norm(c[:,-1]-c[:,i])/(1+np.linalg.norm(clast))
  # predicted quadratic action, including affine and constant term, rather than fitting a slope
  pred=np.sum(affine*affine,axis=0)/2
  aerr=np.max(abs(A[i:]-pred)/(1+A[i:]))
  slopeerr=np.linalg.norm((u[:,-1]-u[:,i])/(z[-1]-z[i])-B)/(1+np.linalg.norm(B))
  assert max(afferr,cerr,aerr,slopeerr)<2e-4,(I,w,v0,A0,phase,side,afferr,cerr,aerr,slopeerr)
  ans.update(cerr=cerr,afferr=afferr,aerr=aerr,slopeerr=slopeerr,bnorm=np.linalg.norm(B),b0=B[0],c0=clast[0],Acoef=np.dot(B,B)/2,quads=u[:,-1])
 return ans
rows=[]
for profile in profiles:
 for side in [-1,1]:
  for phase in [.3,1.1,2.2]:
   r=run(*profile,phase,side,1); rows.append(r)
# strict regimes with same frozen freq and initial energy. finite zero counts not asymptotic proof.
controls=[]
for profile in profiles:
 for side in [-1,1]:
  for ratio in [0,.6,1.4]:
   controls.append(run(*profile,.7,side,ratio))
refs=[]
for side in [-1,1]:
 for phase in [.3,1.1,2.2]:
  a=run(*profiles[0],phase,side,1);b=run(*profiles[0],phase,side,1,tol=2e-13)
  refs.append(np.linalg.norm(a['quads']-b['quads'])/(1+np.linalg.norm(b['quads'])))
assert max(refs)<1e-7
print('critical',len(rows),'controls',len(controls),'refinement runs',2*len(refs))
for key in ['drift','acterr','vrel','cerr','afferr','aerr','slopeerr']:
 print(key,max(r[key] for r in rows))
print('control energy max',max(r['drift'] for r in controls),'ref max',max(refs))
print('Acoef range',min(r['Acoef'] for r in rows),max(r['Acoef'] for r in rows),'Aend range',min(r['Aend'] for r in rows),max(r['Aend'] for r in rows))
for ratio in [0,.6,1.4]:
 b=[r for r in controls if r['ratio']==ratio];print('ratio',ratio,'zeros range',min(r['zeros'] for r in b),max(r['zeros'] for r in b),'Aend range',min(r['Aend'] for r in b),max(r['Aend'] for r in b))
print('example',rows[0])
~~~

Manager handoff: strict M48 derivation accepted within model; equality gap now closed internally for nonzero oscillator and |d|=2k<1. At equality, action has an affine-quadrature / quadratic-log-length asymptotic or exceptional finite constant; no indefinite late zero crossings, no energy creation. Do not infer universal critical line from repeated eigenvalue. PG47 and PCT47/48 scoped analytical reviews accepted; no full historical audit backlog M35–39 completed. P1/G1 OPEN. Next: independently challenge the manager's proposed replacement of global scale by local strain and finite-propagation lattice; check whether a moving material-coordinate reduction omits mixed kinetic terms and intermode work. No more same-model parameter sweeps. No user-facing notification warranted. Prior research and schedules unchanged.
