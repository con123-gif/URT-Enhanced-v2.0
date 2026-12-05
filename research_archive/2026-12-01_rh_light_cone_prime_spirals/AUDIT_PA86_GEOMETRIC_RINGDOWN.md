# PA86 — independent audit of M86 and infinite-cycle physical discriminator
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped ODE asymptotic); P1/G1 OPEN. No claim of priority in nonlinear oscillator theory. No notification requested for scoped progress.

## Continuity
Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, AUDIT e667c91f, BOARD 028cba40602ee97af11c58cb1c79acebed547875 (M86 and preceding M85, I85 audit). The board's original ledger and the available conversation summaries identify the arithmetic hypothesis; raw full historical transcripts and all auxiliary files not recovered. Directory API listing returned truncated/non-JSON content; no exhaustive novelty or concurrent lane audit. Previous PA85 conservation result is distinct (protected ballistic soft mode). M86 establishes one-cycle quartic dynamics, explicitly leaves infinite-cycle asymptotics formal. Here address that gap, not an alternative stiffness-tuning scheme. The user redirects RH work away from Cathedral's gates; no shared board, registry, old workflow or gate changes.

## M86 audit: AGREE within the specified relative-coordinate ODE
Let q transverse, y longitudinal, v=qdot,w=ydot, r=sqrt((ell+y)^2+q^2), V=k(r-ell)^2+K y^2/2, positive ell,k,K,m,M,Z. m vdot=-V_q, M wdot=-V_y-Zw; Edot=-Zw². Write d=2k+K, b=k/(ell d), C=kK/(4ell²d). Local static minimizer y*=-bq²+O(q^4); relaxed V=Cq^4+O(q^6). Derive by completing square in k(y+q²/(2ell))²+Ky²/2. No fitted cancellation. M86 tracking estimates hold: on initial energy O(A^4), q=O(A), v,y,w=O(A²); qddot=O(A³), so z=y-y* obeys a fixed exponentially stable damped oscillator perturbed by O(A²) stiffness and O(A³) forcing. With prepared z=zdot=0, obtain z,zdot=O(A³). Then q'''=O(A^4), y*''=O(A^4), y*'''=O(A^5); removing z0=-Z y*'/d leaves O(A^4) forcing and initial O(A^4) data, proving w=-2bqv+O(A^4). Rescaled conservative oscillator has period coefficient T0=B(1/4,1/2)sqrt(m/(2C)); the quarter-cycle integral of q²|v|dq gives radiation coefficient L0=4Zb² sqrt(2C/m) B(3/4,3/2). Both signs and factors agree.

Recoil does not automatically invalidate the Hessian: two equal endpoint masses mu at (X±(ell+y),Y), central mass mc at (X,Y+q), with ideal internal symmetric translation-invariant holonomic constraints, yield relative kinetic masses M=2mu, m=2mu mc/(2mu+mc) after COM separation; two natural-length springs plus a backbone between endpoints with stiffness K/4 and rest length 2ell produce the stated potential. In an isolated constrained realization the additional radiation coupling must be an internal differential port, with opposite reaction forces, not a lab-frame damping of the whole body. A fully unconstrained free material and vector elastic radiation geometry are NOT verified. Absolute stiffness and guide forces may alter the conclusion. This simple kinematic example is not a replacement for the certification lane's detailed realization.

## New: actual infinite-time ringdown, not formal averaging
For any sufficiently small initial data of the M86 reduced ODE with (q,v) nonzero, define physical energy E= m v²/2+M w²/2+V. Let N(t) count descending q=0 crossings from a fixed start. Then
  E(t)^(-1/2)/t -> L0/(2 T0 C^(3/2)),
  N(t)/sqrt(t) -> sqrt(8 C/(T0 L0)),
  (period at descending crossing t_j) * (E(t_j)/C)^(1/4) -> T0.
The exclusion q=v=0 matters: pure longitudinal decay is a counterexample to the universal statement without it. Constants depend on materials, no arithmetic input. Positive h q²/2 is a harmonic control, not included in theorem.

Proof:
1. The positive local sublevel is compact and contained in r>0, ell+y>0 because V is comparable to q^4+(y-y*)². LaSalle: any invariant subset of w=0 has y constant and V_y=0; V_y is strictly increasing in q² locally (derivative k ell(ell+y)/r³>0). Thus q² constant, q constant, and equilibrium forces imply q=y=0. Therefore every sufficiently small solution tends to the origin. The plane q=v=0 is invariant and uniqueness prevents any nontrivial transverse trajectory hitting it in finite time.
2. Use standard finite-dimensional C^5 local center manifold existence (e.g. Carr, Applications of Centre Manifold Theory, Springer 1981). Linear center variables (q,v) have q'=v,v'=0; the stable (y,w) block B=[[0,1],[-d/M,-Z/M]] is strictly Hurwitz. A local C^5 graph (y,w)=H(q,v) is tangent to zero. Assign weights q=1,v=2, and a=(q^4+v²)^(1/4). Its Taylor expansion begins at weight 2. On the graph v'=O(a³), so differentiation along the reduced flow increases weighted order by at least one. From y'=w it follows that H_w has no weight 2; from M w'=-V_y-Zw the weight-2 equation yields H_y=-bq²+O(a³). Differentiating H_y gives H_w=-2bqv+O(a^4); hence v'=-4C q³/m+O(a^4). Taylor remainder and derivative bounds follow from C^5 regularity; weights here are estimates in a, not a physical time rescaling imposed on the dynamics.
3. The exact graph residual R=(y,w)-H(q,v) along any small convergent trajectory satisfies R'=(B+o(1))R by invariance and smoothness (integrate the Jacobian along the transverse segment). A fixed positive Lyapunov matrix for B proves |R|=O(exp(-lambda t)) for some lambda>0 at late time. This does not require assuming an exact shadow trajectory. Furthermore q''=-c(t)q with c(t)=2k(r-ell)/(mr)->0. For any eps>0 and all sufficiently large t, |c(t)|<=eps², so the norm of (eps q,v) has logarithmic derivative bounded in absolute value by eps (the matrix [[0,eps],[-c/eps,0]] has operator norm <=eps). Its norm is nonzero; thus it is bounded below by a positive constant times exp(-eps t). Since a dominates that norm up to a fixed factor for small states, choosing eps<lambda/j shows R=o(a^j) for every fixed j. This justifies using the graph asymptotics along the actual inertial trajectory, not merely on a special preparation.
4. Consequently E=Cq^4+m v²/2+O(a^5), w=-2bqv+O(a^4), v'=-4Cq³/m+O(a^4) uniformly at late times. At any sufficiently late time t*, let A=(E(t*)/C)^(1/4). Monotonic energy bounds q=O(A), v=O(A²) for all subsequent t. On bounded scaled intervals tau=A(t-t*), Q=q/A satisfies m Q''=-4C Q³+O(A), with normalized initial data asymptotically on the compact unit-energy quartic orbit. Uniform continuous dependence proves a descending crossing within bounded scaled time from any phase, and at each descending crossing the next descending crossing has scaled separation T0+o(1), by transversality. In particular crossings continue indefinitely. Integration of -Edot=Zw² over each cycle gives E_j-E_(j+1)=(L0+o(1)) A_j^5, since w/A_j³ -> -2b Q Q' uniformly on that cycle. E_j=C A_j^4, hence A_(j+1)/A_j->1 and by the mean value theorem
  A_(j+1)^(-1)-A_j^(-1) -> L0/(4C).
Cesaro gives A_j^(-1)/j -> L0/(4C); the periods satisfy (t_(j+1)-t_j)/j -> T0 L0/(4C), hence t_j/j² -> T0 L0/(8C). The claimed crossing and energy limits follow at crossings and between crossings by monotonicity and t_(j+1)/t_j->1. No interchange of amplitude limit and infinite-cycle integration is assumed; estimates are uniform on each shrinking energy shell. No RH, zeta spectrum or prime input in proof.

Physical discriminator: calibrated transverse guided actuator at zero prestress, relative radiation port with known impedance, initial small transverse excitation and no incoming radiation. Track crossing times and independently calorimetric stored energy (or calibrated potential and kinetic energy). Test the two constants above, not just exponents. A fixed harmonic transverse stiffness should maintain finite period; a pure longitudinal preparation must not generate transverse crossings. Square-root crossing count, not logarithmic count, is the exact prediction in this model; t^-2 stored energy is likewise not a universal RH critical line. Measured residual prestress, wave return and guide compliance are relevant limitations.

## Executed certificate
Local Python/NumPy/SciPy/Numba fixed step RK4, six positive material profiles (three deterministic, three seeded random), six h=.12 harmonic controls, six half-step refinements: 18 full trajectories. Initial A=.16 (dimensionless), y relaxed, no initial velocities. Integration endpoint selected from analytic scale to target inverse squared amplitude growth 120; not a fit. Descending crossing interpolation linear. All final assertions passed. First attempt failed Numba typing for list of arrays; replaced by list of tuples, unchanged physics and numerical tolerances. Results per profile: [cycle count, late slope of E^-1/2 vs t divided by predicted slope, last scaled period ratio, finite-time count ratio, max half-step statistic difference, max sampled energy+work relative error across base/refined/harmonic, harmonic last/first period].
0: 120, 1.00007804, 1.00384242, .91028610, 1.18712e-11, 6.32797e-7, 1.02320123
1: 66, 1.00007089, 1.00705011, .90826350, 6.77236e-12, 5.93707e-7, 1.02034099
2: 423, 1.00013913, 1.00109015, .91146032, 1.90143e-11, 4.46240e-6, 1.01874771
3: 131, 1.00005173, 1.00351588, .91086818, 4.14468e-12, 4.61088e-7, 1.01694136
4: 94, 1.00014683, 1.00492561, .90927314, 2.48501e-11, 1.10961e-6, 1.03445488
5: 119, 1.00002873, 1.00387145, .91078486, 4.45621e-12, 4.37058e-7, 1.02191551
Count ratio is deliberately reported with its finite initial transient, not corrected by fitting an offset; not near one to high precision. Max sampled quartic base/refined energy residual 1.20422e-8. No interval numerical certification, no peer CI or laboratory replay. This tests conventional quartic damping, not fundamental law or decisive broad falsification.

Exact executed script (save as pa86.py, run OPENBLAS_NUM_THREADS=1 python pa86.py; requires numba, numpy, scipy):
~~~python
import numpy as np
from scipy.special import beta
from scipy.optimize import brentq
from numba import njit
@njit
def rhs(s,p,h):
 l,k,K,m,M,Z=p;q,v,y,w,W=s;r=np.sqrt((l+y)**2+q*q);e=(2*l*y+y*y+q*q)/(r+l)
 return np.array([v,-(2*k*e*q/r+h*q)/m,w,-(2*k*e*(l+y)/r+K*y+Z*w)/M,Z*w*w])
@njit
def energy(s,p,h):
 l,k,K,m,M,Z=p;q,v,y,w,W=s;r=np.sqrt((l+y)**2+q*q);e=(2*l*y+y*y+q*q)/(r+l)
 return k*e*e+K*y*y/2+h*q*q/2+m*v*v/2+M*w*w/2
@njit
def integrate(p,s,h,dt,n):
 E0=energy(s,p,h);err=0.;cross=[];samples=[]
 for i in range(n):
  a=rhs(s,p,h);b=rhs(s+dt*a/2,p,h);c=rhs(s+dt*b/2,p,h);d=rhs(s+dt*c,p,h);r=s+dt*(a+2*b+2*c+d)/6
  if s[0]>0 and r[0]<=0:
   f=s[0]/(s[0]-r[0]);z=s+f*(r-s);cross.append(((i+f)*dt,energy(z,p,h),z[1]))
  if i%(n//10)==0:
   err=max(err,abs((energy(r,p,h)+r[4])/E0-1));samples.append(((i+1)*dt,energy(r,p,h)))
  s=r
 return np.array(cross),err,np.array(samples)
rng=np.random.default_rng(862026)
profiles=[np.ones(6),np.array([1,2,.7,1.3,.8,1.2]),np.array([1.3,.8,2,.7,1.4,.8])]+[rng.uniform(.8,1.3,6) for _ in range(3)]
for i,p in enumerate(profiles):
 l,k,K,m,M,Z=p;b=k/(l*(2*k+K));C=k*K/(4*l*l*(2*k+K));T=beta(.25,.5)*np.sqrt(m/(2*C));L=4*Z*b*b*np.sqrt(2*C/m)*beta(.75,1.5);g=L/(2*T*C**1.5)
 A=.16; y=brentq(lambda y: 2*k*(np.hypot(l+y,A)-l)*(l+y)/np.hypot(l+y,A)+K*y,-2*A*A/l,0);s=np.array([A,0.,y,0.,0.])
 end=120/(A*A*np.sqrt(C)*g); dt=.12
 def run(h,dt):return integrate(p,s.copy(),h,dt,int(end/dt))
 a,err,_=run(0,dt); r,err2,_=run(0,dt/2); u,err3,_=run(.12,dt)
 def stats(a):
  t=a[:,0];E=a[:,1];j=len(t)//2
  slope=np.polyfit(t[j:],E[j:]**(-.5),1)[0]/g
  ratio=(t[-1]-t[-2])*(E[-2]/C)**.25/T
  count=(len(t)-1)/(2/T*np.sqrt(2*C*T/L)*np.sqrt(t[-1]))
  return np.array([slope,ratio,count])
 x,z=stats(a),stats(r);hperiod=(u[-1,0]-u[-2,0])/(u[1,0]-u[0,0]);ref=np.max(abs(x-z))
 print(i,'cycles',len(a),'stats',x,'ref',ref,'energy',err,err2,err3,'harmonic period ratio',hperiod,flush=True)
 assert abs(x[0]-1)<.025 and abs(x[1]-1)<.025 and .75<x[2]<1.05 and ref<.002 and max(err,err2,err3)<.003 and .85<hperiod<1.1
~~~

RESUME HERE / manager handoff: M86 accepted, including prepared-cycle constants; long-time prediction now derived with precise exclusion of longitudinal-only invariant plane. Independent audit requested of weighted Taylor and fast-residual estimates. Next independently test whether a different native symmetry can enforce a higher leading order of stiffness or lower-order radiation coupling, without picking powers to fit a logarithmic clock. A logarithmic phase would require a different balance; do not infer universal arithmetic spectra from this square-root clock. No other project edits or schedule changes.
