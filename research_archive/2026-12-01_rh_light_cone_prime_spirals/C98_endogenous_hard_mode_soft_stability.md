# C98 — endogenous axial vibration shifts the zigzag soft-mode threshold
2026-12-05. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped small-amplitude Floquet asymptotic; finite numerical validation only for full mechanical trajectories. P1/G1 OPEN. Prior ledger: C97_full_ion_soft_mode_amplitude_crossover.md (M91, finite hard seeds O(A²)); C97_M92_full_planar_transverse_sector_audit.md (other primary resonance); BOARD M93 explicitly requests independent M91/M92 hard-mode audit, not another primary tongue scan. AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts inspected, CI summary PASS run 47537327047 at 9db7ec7 predates this work. Board search for Kapitza/dynamic stabilization found no direct match; auxiliary history and prior literature not exhaustively searched. No novelty priority claim; familiar dynamical stabilization mechanism. Separate physics-discovery directive; no native Cathedral operator, protected file, gate or schedule change.

## Physical hypothesis and derivation
Can an independently excited hard mode dynamically protect a soft configuration that is statically unstable, without imposing a periodic external drive? Same three equal masses in static planar harmonic trap as M91/M92. Pair repulsion r^(-p), p>0, dimensionless mass and axial trap frequency 1, length (C/(m wx²))^(1/(p+2)), lambda=wy²/wx². Full H=sum (v²+x²+lambda*y²)/2 + sum r^(-p), conserved. Momentum not conserved in external trap. No arithmetic or golden ladder encoded.

Axial orbit (-a0 u,0),(0,0),(a0 u,0), a0=[p(1+2^(-p-1))]^(1/q), q=p+2; u''=-u+u^(-p-1), launch u=1+e,u'=0. Soft even transverse coordinate Y=(y1-2y2+y3)/sqrt(6) obeys exact linear equation Y''+[lambda-lc*u^(-q)]Y=0 along this orbit, lc=3/(1+2^(-p-1)), as established by C97 full Hessian. At e=0 static threshold lambda=lc. Study delta=lambda-lc=O(e²), not the primary parametric tongues of M92.

Use phase theta=Omega t, Omega=sqrt(q)+O(e²). Expansion u=1+e cos(theta)+e² w(theta)+O(e³) over the period, from w''+w=(p+1)cos²(theta)/2, where derivatives here in theta. Periodic solution with initial correction w(0)=w'(0)=0 has mean (p+1)/4 (homogeneous cosine does not affect mean). Therefore mean u^(-q)=1+q e²/2+O(e³). The first-order stiffness modulation is e B cos(theta), B=lc*q, and second-order mean stiffness is delta-lc*q*e²/2. The mean stiffness alone predicts destabilization, but rapid oscillatory response contributes positive e² B²/(2q).

For a direct Floquet check, let P be actual period, b(t)=lambda-lc*u^(-q), M the fundamental matrix of (Y,Y'). At b=0 the propagator is [[1,t],[0,1]]. Dyson expansion about that propagator gives trace(M)=2-P integral b(t)dt + integral_{0<s<t<P}(t-s)(P-t+s)b(t)b(s) ds dt + O(e³) uniformly for bounded delta/e² and fixed p. Substituting b=e B cos(2pi*t/P)+O(e²), the double integral equals -P² e² B²/[2(2pi/P)²]+O(e³) (integrate first at fixed t-s, then the cosine correlation). Thus
  (2-tr M)/P² = delta + K e² + O(e³),
  K=q*lc*(lc-1)/2 >0.
Det M=1 exactly. For fixed c=delta/(K e²), c>-1 implies elliptic soft block for sufficiently small e, c<-1 hyperbolic, growth e sqrt(-K(c+1))+O(e²). No assertion at c=-1 itself; simple implicit crossing follows by smooth extension of scaled trace in (e,c) and derivative K>0 (at e=0 after factoring e²). Threshold lambda_dyn=lc-K e²+O(e³), genuine shift below static threshold. This is stability of the linear soft sector about an exact conservative axial periodic orbit, not asymptotic attraction, global stability, or immunity to other sector resonances. At fixed nonzero detuning, the shift vanishes with pump amplitude. It is material-dependent, and no arithmetic selection follows. A mean-stiffness-only diagnostic gives the wrong sign of threshold shift.

## Executed numerical certificate
OPENBLAS_NUM_THREADS=1 python /tmp/c98.py, local container exit 0. 8 profiles (.5,1,2,3,5 and seeded random 4.914327400811278,3.414621951440845,1.9324835154449889), 4 launch amplitudes, four fixed scaled detuning controls plus numerical root and refinement: 344 counted soft monodromies (including root evaluations, 32 mean readout replays and 8 tighter replays), 32 ordinary axial period integrations plus 8 tighter period replays, and six full six-coordinate nonlinear force trajectories (three cases with two resolutions; auxiliary period/monodromy calls not included in 344). All final assertions passed. SciPy clamped requested 2e-14 rtol to machine floor 2.220446049250313e-14, recorded not concealed.
Max determinant error 9.38138456e-14, orbit closure 7.48219845e-14; at e=.005 max scaled root discrepancy from -1 .0101893235, max mean-ratio discrepancy .00992846187, max tighter scaled trace discrepancy 1.12324261e-10.
Threshold c ranges across p, e=.04: [-.97402856,-.91013136], .02: [-.98846625,-.95721263], .01: [-.99461200,-.97926282], .005: [-.99740246,-.98981068]. At smallest e, mean u^(-q) increment divided by q e²/2 ranged [.99007154,.99752138], confirming destabilizing mean correction despite net stabilization. Scaled trace (2-tr)/(P² K e²) at c=-1.5, -.5,0,1 ranged respectively [-.51047148,-.50274869], [.48996527,.49749690], [.99000559,.99753653], [1.98973021,1.99744948]. All signs as predicted.
Full p=1, 60 pump periods (~217.63 time units), initial soft norm 1e-12:
* e=.04,c=-.5, statically unstable trap but pump on: stroboscopic soft norm never exceeded initial norm beyond roundoff, final .6241713293 of initial. This statement concerns sampled stroboscopic norm, not maximum between samples.
* e=.04,c=-1.5, pump on but below shifted threshold: norm grew 1.8016930617e6 times, observed growth .0661875274023 vs Floquet .0661875274020.
* e=0 at SAME trap lambda as first case: norm grew 503625.1188 times, observed finite-window growth .06032267459 vs exact static exponent .06349803147; difference due to rest seed containing both growing and decaying components.
Max total-energy-normalized drift 3.00592242e-14, max full observable growth refinement difference 8.96e-13. Energy drift is relative to total energy, not the tiny initial soft seed; no independent certification of seed-energy conservation. Direct full position equations with symmetry-compatible initial conditions, no force projection. Linear instability seed aligned with growing Floquet eigenvector in pump-on unstable control; seed tiny so no depletion. Full stability of all modes and generic capture are NOT shown. In physical units multiply growth by wx. Lab test: calibrate static zigzag threshold and axial amplitude independently, release axial mode with weak transverse noise and observe shift in onset of transverse instability as e², compare no-pump at same trap setting and independently measured average instantaneous stiffness. Damping, pump depletion, micromotion, off-sector noise and finite observation time are limitations. Model, amplitude range, p, seed, solvers and tolerances investigator-selected. No interval certification, CI replay or laboratory realization.

## Replay (executed code)
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(981205)
ps=[.5,1.,2.,3.,5.,*rng.uniform(.4,5.,3)]

def orbit(p,e,tol):
 q=p+2
 def rhs(t,y):return [y[1],-y[0]+y[0]**(-p-1)]
 def turn(t,y):return y[1]
 turn.terminal=True;turn.direction=1
 sol=solve_ivp(rhs,[0,10],[1+e,0],events=turn,method='DOP853',rtol=tol,atol=tol/100,max_step=.12)
 assert sol.success and len(sol.t_events[0])==1
 return 2*sol.t[-1]

def mon(p,e,c,P,tol,sector=None):
 q=p+2;lc=3/(1+2**(-p-1));K=q*lc*(lc-1)/2;lam=lc+c*K*e*e
 if sector is None:sector=lc
 def rhs(t,y):
  u,v=y[:2];M=y[2:6].reshape(2,2);b=lam-sector*u**(-q)
  return np.r_[v,-u+u**(-p-1),(np.array([[0,1],[-b,0]])@M).ravel(),u**(-q)]
 s=solve_ivp(rhs,[0,P],[1+e,0,1,0,0,1,0],method='DOP853',rtol=tol,atol=tol/100,max_step=.12)
 assert s.success
 M=s.y[2:6,-1].reshape(2,2);return M,s.y[-1,-1]/P,abs(np.linalg.det(M)-1),max(abs(s.y[:2,-1]-[1+e,0]))

rows=[];errors=np.zeros(5);n=0
for p in ps:
 q=p+2;lc=3/(1+2**(-p-1));K=q*lc*(lc-1)/2
 for e in [.04,.02,.01,.005]:
  P=orbit(p,e,2e-12)
  def f(c):
   global n
   M,m,det,cl=mon(p,e,c,P,2e-12);n+=1;errors[0]=max(errors[0],det);errors[1]=max(errors[1],cl)
   return (2-np.trace(M))/(P*P*K*e*e)
  vals=[f(c) for c in [-1.5,-.5,0,1]]
  root=brentq(f,-1.5,-.5,xtol=2e-10)
  assert vals[0]<0 and vals[1]>0 and vals[2]>0 and vals[3]>0
  M,m,_,_=mon(p,e,0,P,2e-12);n+=1
  avg=(m-1)/(q*e*e/2)
  rows.append((p,e,root,avg,*vals))
  if e==.005:
   errors[2]=max(errors[2],abs(root+1));errors[3]=max(errors[3],abs(avg-1))
   Pf=orbit(p,e,2e-14);Mf,*_=mon(p,e,-.5,Pf,2e-14);n+=1
   valf=(2-np.trace(Mf))/(Pf*Pf*K*e*e);errors[4]=max(errors[4],abs(valf-vals[1]))
print('p',ps,'monodromies',n,'errors',errors)
for e in [.04,.02,.01,.005]:
 a=np.array([r for r in rows if r[1]==e]);print('eps',e,'root range',a[:,2].min(),a[:,2].max(),'mean u^-q ratio range',a[:,3].min(),a[:,3].max(),'scaled trace ranges',np.min(a[:,4:],axis=0),np.max(a[:,4:],axis=0))
assert errors[0]<1e-9 and errors[1]<1e-9 and errors[2]<.04 and errors[3]<.04 and errors[4]<1e-5
soft=np.array([0,1,0,-2,0,1.])/np.sqrt(6)
ax=np.array([-1,0,0,0,1,0.])/np.sqrt(2)
def full(p,e,c,tol,seed=1e-7):
 q=p+2;h=2**(-p-1);lc=3/(1+h);K=q*lc*(lc-1)/2;lam=lc+c*K*e*e;a0=(p*(1+h))**(1/q)
 P=orbit(p,e,2e-13) if e else 2*np.pi/np.sqrt(q)
 if not e:lam=lc+c*K*.04**2
 def force(z):
  r=z.reshape(3,2);g=-r*np.array([1.,lam]);V=np.sum(r*r*np.array([1.,lam]))/2
  for i,j in [(0,1),(1,2),(0,2)]:
   d=r[i]-r[j];r2=d@d;V+=r2**(-p/2);f=p*d*r2**(-p/2-1);g[i]+=f;g[j]-=f
  return g.ravel(),V
 M,*_=mon(p,e,c,P,2e-13) if e else (None,)
 if e:
  ev,U=np.linalg.eig(M);w=U[:,np.argmax(abs(ev))].real if np.trace(M)>2 else np.array([1.,0.]);w=w/np.linalg.norm(w);gamma=np.log(max(abs(ev)))/P
 else:w=np.array([1.,0.]);gamma=np.sqrt(lc-lam)
 z=np.sqrt(2)*a0*(1+e)*ax+seed*w[0]*soft;v=seed*w[1]*soft
 def rhs(t,y):return np.r_[y[6:],force(y[:6])[0]]
 ts=P*np.arange(61);s=solve_ivp(rhs,[0,ts[-1]],np.r_[z,v],t_eval=ts,method='DOP853',rtol=tol,atol=tol/1000,max_step=.14);assert s.success
 E=np.array([force(zz)[1]+vv@vv/2 for zz,vv in zip(s.y[:6].T,s.y[6:].T)])
 A=np.sqrt((soft@s.y[:6])**2+(soft@s.y[6:])**2)/seed
 return gamma,np.log(A[-1])/ts[-1],A.max(),A[-1],max(abs(E-E[0]))/max(1.,abs(E[0])),ts[-1]
res=[]
for e,c in [(.04,-.5),(.04,-1.5),(0,-.5)]:
 a=full(1.,e,c,2e-12,seed=1e-12);b=full(1.,e,c,3e-14,seed=1e-12);res.append((a,b));print('full',e,c,a,b)
 if e and c==-.5:assert a[2]<5
 else:assert a[1]>0 and abs(a[1]/a[0]-1)<.08
 assert a[4]<1e-9 and abs(a[1]-b[1])<2e-5
print('PASS')
~~~

Manager handoff: independent M91/M92 extension; endogenous hard-mode oscillation can shift a statically unstable soft sector into a bounded linear band, despite opposite mean stiffness prediction. Threshold remains material/amplitude dependent. Retire inference of universal threshold from bare static curvature alone. Next discriminating test: finite soft and hard amplitudes of comparable size, derive averaged backreaction and compare pump depletion against fixed-orbit stabilization; no repeat of primary-tongue sweeps. No substantial fundamental physical discovery or broad falsification, no notification. Prior evidence, protected workflows, gates and schedules preserved.
