# X145 — Spatial return clock versus physical-time magnetic frequency
2026-12-07 | Research Synthesis/Exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped quadrature and local numerical verification; P1/G1 OPEN.

Preflight: AGENTS, first 60 lines of state/log/protocol/continuity, latest CI summary PASS at 18:46 UTC (113a0dc, run 47889018509, unrelated); manager M144 b2a8ca0d937bb88deb195f01b826d9eea7d5e7f6 and X144 7d1095b497de0b623dbd3a7d7f5328a8116caefa; recent 25 branch commits and commit searches "magnetic channel", "magnetic frequency", "magnetic period". M144 asks editor to separate finite channel confinement, elliptic/hyperbolic stability and physical-time spectral lines. X144 already distinguished focusing and attraction. C147 strip separatrix certificate and PA144 matched-profile stability are separate; no repeat of these or manager moving-boundary simulations. Full historical archives and other specialist notes not exhaustively retrieved; no novelty claim.

Physical hypothesis: a conservative magnetic channel's spatial return-map frequency is not its laboratory temporal frequency; varying kinetic energy can make them shift in opposite directions even when transverse restoring gradient is unchanged. This is a calibration discriminator for arithmetic-spectrum claims, not a new arithmetic generator.

Let B(y) denote signed gyrofrequency in s^-1 (charge/mass times static perpendicular field). Cartesian equations xdot=vx, ydot=vy, vxdot=-B vy, vydot=B vx. Constant speed v, energy mv²/2. For B=-U'(y), U has speed units, and vx-U(y) is exactly conserved. With initial (x,y,vx,vy)=(0,A,v,0), define d=U(A)-U(y). Then vx=v-d, |vy|=sqrt(d(2v-d)). For even U, strictly increasing for 0<y<A and d<v, the transverse motion is periodic and the longitudinal drift always positive. Physical period T=4 integral_0^A dy/sqrt(d(2v-d)); distance advanced in one period X=4 integral_0^A (v-d)dy/sqrt(d(2v-d)). Thus omega=2pi/T and spatial wavenumber q=2pi/X obey omega/q=X/T (mean drift), not universally v, and q is not a temporal spectral frequency. A transverse coordinate on a single particle trajectory is a periodic physical-time signal, not the spectrum of a stationary detector ensemble, and recurrence modulo a longitudinal period need not be exact. Linearizing B=-kappa y+O(y³) gives omega -> sqrt(kappa v), q -> sqrt(kappa/v). kappa has units s^-1 length^-1, so these have distinct dimensions. At fixed measured gradient, multiplying speed by 16 (energy by 256) multiplies the temporal frequency by 4 and divides spatial wavenumber by 4 in the small-amplitude limit. Elliptic transverse linear stability does not create attraction: magnetic forces do no work. No logarithmic spectrum or RH used or inferred.

Controls: use nondimensional reference length L and speed V, time L/V, then kappa=2pi*.025 as in the static M144 channel; compare linear restoring gradient, sinusoidal channel, quartic power-law U=kappa(y²/2+y⁴), positive weighted Fourier control with seeded coefficients normalized to the same curvature. Speeds .25,1,4; amplitudes .005,.05,.15. These are selected test inputs, not fitted physical constants. The random control is a shaped smooth field, not random dynamics. For these amplitudes all sampled d positive and vx positive; numerical event integrations confirm first quarter passage. The analytic period statement requires monotonicity and forward propagation, not arbitrary profiles. Field externally maintained; no reciprocal material dynamics, radiation, collective coupling or lab data.

Executed local container Python NumPy/SciPy twice, 36 cases each with 32/64 node independent quadrature resolutions and 36 physical-time Cartesian ODE quarter-crossing integrations per execution. Exact stdout comparison succeeded. No CI execution of this new note. Maximum relative quadrature disagreement 3.141931159689193e-13; ODE/quadrature discrepancy 7.622791287076325e-13; relative squared-speed drift 1.3100631690576847e-14. All assertions passed. For amplitude .005 largest departure from small-amplitude laws 0.000418211748 (0.04182%); speed ratio 16 gives omega ratios 4.000003679 to 4.000003682 and q ratios .24999930966 to .24999931024. At .15 and v=1 the temporal frequencies are linear .396245158, sinusoidal .374347768, power .409360372, random .270981660. Maximum finite-amplitude discrepancy from linearized law .316506418 (31.65%). Equal local gradient is not equal global nonlinear frequency. One seed; finite amplitudes, no independent laboratory or CI validation, no interval certification. No stationary-receiver spectrum or nonlinear trapping measure computed.

Replay:
~~~python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp
rng=np.random.default_rng(145)
kappa=2*np.pi*.025
ks=2*np.pi*np.arange(1,5)
w=rng.uniform(.1,1.,4);w/=w.sum()
def drop(y,A,name):
 if name=='linear':return kappa*(A-y)*(A+y)/2
 if name=='power':return kappa*(A-y)*(A+y)*(.5+A*A+y*y)
 K,W=(ks[:1],np.ones(1)) if name=='cos' else (ks,w)
 return kappa*sum(2*wi*np.sin(ki*(A+y)/2)*np.sin(ki*(A-y)/2)/ki**2 for ki,wi in zip(K,W))
def B(y,name):
 if name=='linear':return -kappa*y
 if name=='power':return -kappa*(y+4*y**3)
 K,W=(ks[:1],np.ones(1)) if name=='cos' else (ks,w)
 return -kappa*sum(wi*np.sin(ki*y)/ki for ki,wi in zip(K,W))
def period(v,A,name,n):
 z,h=roots_legendre(n);theta=np.pi/4*(z+1);y=A*np.sin(theta)
 d=drop(y,A,name);vx=v-d;assert np.min(vx)>0 and np.min(d)>0
 dt=A*np.cos(theta)/np.sqrt(d*(2*v-d));return np.pi*np.dot(h,dt),np.pi*np.dot(h,dt*vx)
def ode(v,A,name,T):
 def rhs(t,u):
  x,y,vx,vy=u;b=B(y,name);return [vx,vy,-b*vy,b*vx]
 def event(t,u):return u[1]
 event.terminal=True;event.direction=-1
 r=solve_ivp(rhs,[0,T],[0,A,v,0],events=event,rtol=2e-12,atol=1e-14,max_step=T/100)
 assert len(r.t_events[0])==1
 return 4*r.t[-1],4*r.y[0,-1],np.max(abs(np.sum(r.y[2:]**2,axis=0)-v*v))/v**2
maxquad=maxode=maxenergy=maxsmall=0.;maxfinite=0.;print('weights',w)
for name in ['linear','cos','power','random']:
 for A in [.005,.05,.15]:
  omegas=[];spatial=[]
  for v in [.25,1.,4.]:
   T,X=period(v,A,name,32);TT,XX=period(v,A,name,64);To,Xo,e=ode(v,A,name,TT)
   maxquad=max(maxquad,abs(T/TT-1),abs(X/XX-1));maxode=max(maxode,abs(To/TT-1),abs(Xo/XX-1));maxenergy=max(maxenergy,e)
   omega=2*np.pi/TT; q=2*np.pi/XX;omegas.append(omega);spatial.append(q)
   err=max(abs(omega/np.sqrt(v*kappa)-1),abs(q/np.sqrt(kappa/v)-1))
   if A==.005:maxsmall=max(maxsmall,err)
   maxfinite=max(maxfinite,err)
  print(name,A,'omega',*[round(x,9) for x in omegas],'q',*[round(x,9) for x in spatial],'ratios',omegas[-1]/omegas[0],spatial[-1]/spatial[0])
print('maxquad maxode maxenergy maxsmall maxfinite',maxquad,maxode,maxenergy,maxsmall,maxfinite)
assert maxquad<1e-9 and maxode<1e-9 and maxenergy<1e-9 and maxsmall<.002
~~~

RESUME HERE / manager handoff: M144 section trace characterizes spatial linear stability, not an energy-independent physical-time spectral line. Independently vary kinetic energy at fixed mapped magnetic gradient, measuring temporal period and spatial recurrence distance simultaneously; opposite frequency shifts and finite-amplitude material sensitivity are conventional controls. For manager's moving-boundary direction require the same independent temporal/transport clock distinction plus energy ledger; do not duplicate manager work. No gates, shared board or schedules changed. No substantial fundamental discovery or decisive broad falsification; no notification.
