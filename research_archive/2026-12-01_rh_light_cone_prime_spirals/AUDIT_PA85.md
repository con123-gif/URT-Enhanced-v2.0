# PA85 — 2026-12-05 — free reciprocal soft mode: exact retained kinetic energy
Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped theorem and executed certificate; P1/G1 OPEN. Manager handoff through this separate file. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, current BOARD M85, OBLIGATIONS f1b44be5, AUDIT e667c91f, AUDIT_PA84 da1e0eae, INTEGRATION_I84_AUTONOMOUS_SOURCE_LINEWIDTH 51fbca6f. Directory listing inspected for recent audit/integration notes. Not all historical records, recent conversations or CI recovered. No old gate, registry, queue, workflow or other owner's file edited.

## Peer audit M85 — accept scoped statements, not autonomous critical selection
For exp(-i omega t), A=K-omega² M-i omega Z; multiplying by u* gives Im(f* u)=omega u*Zu (since f real or complex with conjugate convention). Schur complement on normalized translation vector has leading -i omega z/N, so at most simple Laurent pole; F=0 removes pole, and next constant is uniquely fixed by Z-weighted gauge. At D=0, Zv=0, first Taylor correction constant, and summed equation fixes its coefficient i(m^T v)/z. Coefficients and signs for P~omega² and P~omega⁴ agree. Source potential completing square is valid because f is orthogonal to translation; k0>=f^T K^+f is necessary and sufficient for PSD potential. Equality introduces a relative flat direction; it is not a stable harmonic oscillator with nonzero restoring force. Distinguish PA84 absolute displacement Drude drive, M85 neutral harmonic port, and the free initial-value problem below. I84 balanced linewidth limit has correct sign and normalization; compact convergence to a probability density implies weak convergence of full scaled probability measures, not merely local convergence. No independent peer script replay.

## Exact autonomous counterexample to interpreting soft criticality as radiative decay
Use M85 finite connected positive spring graph, masses M, two ideal outgoing strings impedances Z, internal coordinate q with inertia I>0 and translation-neutral f=Kv. Choose v gauge with Z-weighted mean zero. Units as M85 (reference mass, stiffness, length); q a displacement coordinate. Let delta=k0-v^T K v>=0. Potential exactly (u-vq)^T K(u-vq)/2+delta q²/2. It is reciprocal and translation invariant in u; q is internal. No time modulation, forcing, arithmetic data or externally imposed damping of q. The graph-string model is conservative; for initially stationary unexcited semi-infinite strings outgoing boundary force is exactly -Z udot. String power is udot^T Z udot. Thus finite-body E'= -udot^T Z udot and E plus time integral of flux is conserved. Initial u=q=0, udot=0, qdot=1 (one reference velocity unit).

At delta=0 and D=0 (hence both v ports zero), b=(v,1) is a joint null vector of the extended stiffness and damping matrices. In particular the exact internal generalized momentum
J=v^T M udot+I qdot
is constant, since differentiating yields -v^T Z udot-delta q=0. This is distinct from total spatial momentum, and symmetry is displacement along b with strings fixed. Cauchy-Schwarz in kinetic metric gives E(t)>=J²/[2(I+v^T M v)]. With the specified initial source velocity, J=I and E(0)=I/2, giving exact retained fraction B=I/(I+v^T M v) at ALL times and radiated fraction <=1-B. More strongly, subtract the exact drift trajectory (u,q)=t b J/(I+v^T M v); its kinetic energy is constant and kinetic cross term with remaining motion vanishes identically by J conservation. Potential and port velocity unchanged by drift. This is a zero-frequency ballistic relative deformation, not a persistent finite-frequency oscillation, logarithmic clock, or prime spectrum. In a finite linear regime only finite times may be physical. The bound is not necessarily equality at infinity: remaining undamped positive-frequency modes may exist. No assumption of their absence is needed.

For delta=0 but D!=0 the null stiffness space span{(1,0),(v,1)} has strictly positive damping form (two different port values); therefore it has no nonzero undamped constant-velocity drift. This does NOT exclude positive-frequency dark modes. For delta>0 even the relative flat stiffness mode is absent; ordinary translation remains. These are precise discriminators, not proof all such systems radiate completely. For the doubly balanced port, the same inertia is visible independently in harmonic response: write u(omega)=v+omega w+omega² a+..., with w constant and Zv=0. K a=Mv+iZw; f^T a=v^T Mv, since v^TZ=0. The source stiffness k0-I omega²-f^T u is delta-(I+v^T M v)omega²+O(omega³), with negative cubic imaginary coefficient given by M85 (may vanish). Thus the free drift inertia is exactly the leading reactive inertia, not a fitted linewidth. For generic D!=0 leading imaginary stiffness is -i omega Z_L Z_R D²/z, as M85. Setting delta=0 by construction does NOT solve the manager's autonomous selection problem.

## Executed experiment
Local Python/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pa85.py, exit 0. 10 positive five-site chain profiles (five power law incl uniform, five seeded random), three preparations/material configurations each, two tolerances, 60 time integrations through t=800. Identical initial source kick; dark soft, ordinary neutral soft (changed static D), dark detuned delta=.2. Flux integrated as independent state. Exact retained fraction range .1968400037 to .4418704768; dark soft terminal fraction differed from analytic lower bound by at most 3.9758e-5 (not asserted exact equality). Ordinary neutral soft terminal fractions <=6.90672e-7; dark detuned <=.000410334. Max energy+flux residual 5.213326992326017e-9, normalized J residual 3.9968028886505635e-15, refinement discrepancy 1.9818321872477895e-8. All assertions passed. Controls intentionally engineered, not fitted to arithmetic; no interval error certificate, no laboratory test, and no CI replay. Numerical observations not used to prove asymptotic equality or absence of dark modes. Exact replay:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(851205)
profiles=[]
for p in [-2,-1,0,1,2]:
 x=np.linspace(.8,1.2,5);profiles.append((x**p,x[:-1]**(-p),np.ones(3),.8,1.2,1.0))
for j in range(5):profiles.append((rng.uniform(.7,1.5,5),rng.uniform(.7,1.5,4),rng.uniform(.5,1.3,3),*rng.uniform(.7,1.5,3)))
maxbal=maxmom=maxref=0.; vals=[[],[],[]]; bounds=[]; nrun=0
for m,k,a,zl,zr,I in profiles:
 n=len(m); B=np.diff(np.eye(n),axis=0); K=B.T@(k[:,None]*B); Z=np.zeros(n); Z[[0,-1]]=[zl,zr]
 for mode in range(3):
  v=np.r_[0.,a,0.];delta=0. if mode!=2 else .2
  if mode==1:
   v[-1]=.7;v-=Z@v/Z.sum()
  f=K@v; k0=v@K@v+delta
  def run(tol):
   def rhs(t,s):
    y=s[:n];w=s[n:2*n];r,q=s[2*n:2*n+2];F=K@y
    return np.r_[w-v*r,(-F-Z*w)/m,(v@F-delta*q)/I,r,Z@(w*w)]
   s=np.zeros(2*n+3);s[2*n]=1
   sol=solve_ivp(rhs,(0,800),s,t_eval=np.linspace(0,800,401),rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
   y=sol.y[:n];w=sol.y[n:2*n];r,q,R=sol.y[2*n:]
   E=.5*(np.sum(y*(K@y),axis=0)+m@(w*w)+I*r*r+delta*q*q)
   P= (m*v)@w+I*r
   return E/(I/2),R/(I/2),P/I,r
  E,R,P,r=run(2e-9);e2,r2,p2,v2=run(2e-11);nrun+=2
  maxref=max(maxref,np.max(abs(E-e2)),np.max(abs(R-r2)),np.max(abs(r-v2)))
  maxbal=max(maxbal,np.max(abs(E+R-1)),np.max(abs(e2+r2-1)))
  if mode==0:
   b=I/(I+np.dot(m,v*v));bounds.append(b);maxmom=max(maxmom,np.max(abs(P-1)),np.max(abs(p2-1)))
   assert min(E)>b-1e-8 and abs(r[-1]-b)<.02,(b,E[-1],r[-1])
  vals[mode].append(E[-1]);assert maxbal<1e-6
print('runs',nrun,'bounds',bounds,'terminal energy fractions',vals,'max energy residual',maxbal,'max normalized conserved momentum residual',maxmom,'max refinement',maxref)
assert maxmom<1e-8 and maxref<1e-5
~~~

Physical discriminator: measure static deformation shape v with ports fixed at zero, masses and internal inertia; prepare small source impulse, then disconnect drive and independently measure kinetic energy and both outgoing string fluxes. Calibrated bound applies until linear regime ceases or reflected waves return. Change one interior mass at fixed v, predict retained fraction from exact kinetic metric. Measure drift separately from oscillation. Detune relaxed source stiffness or break boundary displacement balance as controls. The constructed soft mode is not self-selected and linear potential has unbounded flat displacement; finite physical devices eventually invalidate it. No novel fundamental law or decisive broad falsification. Manager: if proposing autonomous zero mode, distinguish compact cyclic symmetry (angle) from noncompact deformation drift; the latter cannot produce a bounded oscillator clock simply because its stiffness vanishes. Next audit a native compact cyclic coordinate with recoil and radiative coupling, testing phase winding against conserved generalized momentum without inserting a tuned critical stiffness. Previous research and schedules unchanged. No notification.
