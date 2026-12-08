# C157 — Resonant epicyclic tidal excitation in clustered escape (2026-12-08)

Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the linearized prescribed-tide calculation; finite evidence only for nonlinear dynamics. P1/G1 OPEN. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M153 b1a779ee6e23c35b5155876fd9a178c796a57817, C156 8f034dac927b48c26101a3760f1e25ea3f587cad. M152 and C156 establish bound-cluster survival and tidal phase filtering; M153 explicitly retains Cartesian clustered-escape certification lane. Searched current board for epicyclic, apsidal and tidal resonance terms; earlier log-potential apsidal discussion found, not this two-power resonance. Cathedral CI PASS 41c1b53 predates this work. Auxiliary archive and literature novelty checks incomplete; no claim of new fundamental law.

## Physical prediction
For three equal unit masses and pair potential v(r)=-r^-p/p+r^-k/k, 0<p<2<k, use C156 Cartesian model. A circular isolated binary of relative radius r>1 has omega²=2(r^-p-2-r^-k-2), j=r² omega/2. Fixed-j effective radial acceleration is 4j²/r³-2v'(r). Its stable radial epicyclic frequency squared is kappa²=2[(2-p)r^-p-2+(k-2)r^-k-2]. Thus the quadrupole tide of a distant escaping third mass has a physical resonance at kappa=2omega exactly when r^ (k-p)=(k+2)/(p+2). Radius is determined by the material force and prepared binary, not by prime or zeta data. Independent length, mass and force scales restore units (omega, kappa inverse time).

Let D=R+Vt, theta=phase+omega*t, A=(p+2)D^-p-2-(k+2)D^-k-2. Prescribed straight outer orbit and linearized binary: radial perturbation dr satisfies dr''+kappa² dr=(4omega/r) dj+F_r, with F_r=r/2[p D^-p-2-k D^-k-2 + A cos(2theta)]. Torque dj'=-r² A sin(2theta)/4. Let c=4omega/(r kappa²), the derivative of circular radius with respect to j. The radial displacement relative to the instantaneous circular orbit is y=dr-c dj. Then y''+kappa² y=F_r+c r²[A' sin(2theta)+2omega A cos(2theta)]/4, y(0)=0, y'(0)=c r² A(0)sin(2phase)/4. These coefficients follow from Hessian expansion of the exact Cartesian force. The full linear response is the standard sine/cosine convolution, evaluated independently by quadrature.

At resonance the cos(2theta) coefficient is r A, twice the direct radial tidal term. At observation T=R/V the leading amplitude sqrt(y²+(y'/kappa)²) is r(p+2)/(2kappa) * R^(-p-1)*(1-2^(-p-1))/[(p+1)V]. Proof: product of resonant exponential with cos produces a constant phase term of magnitude 1/2; counterrotating term, static term and envelope derivative are O(R^-p-2) by integration by parts, and k>p makes the repulsive tail subleading. Away from any fixed nonzero detuning kappa-2omega, both cosine terms have nonzero frequency and the same integration-by-parts estimate gives O(R^-p-2). This is a sharply testable extra factor R in amplitude at resonance, and R² in radial action/energy scaling. Asymptotics are for linear prescribed tide, not a uniform nonlinear theorem. This adds a physical exception to naive filtering of every internal observable; C156 angular momentum bound is not contradicted. No zeta modes predicted.

## Executed local numerical certificate
NumPy/SciPy, 72 autonomous Cartesian trajectories (3 generic power pairs, 4 distances, 2 phases including one seeded random per pair, three radii: 0.9,1,1.1 times the derived resonance), 3 disconnected controls and 6 repeated/tighter runs; total 81. All assertions passed on first execution. Max sampled absolute H/L drift 2.36630715e-11/3.51200180e-11. Max amplitude discrepancy versus independent linear quadrature, normalized by resonant leading amplitude, 0.01835798505 for R>=80 (all radii). Resonant slopes over R=80,160,320: 1.50707559,2.00415096,2.50400294 for p=.5,1,1.5, versus predicted p+1. Detuned slopes for radii .9 and 1.1 respectively: 2.61024/2.45747, 2.93561/2.78574, 3.48192/3.47429 versus asymptotic p+2; finite oscillatory endpoints mean fit is descriptive, not an independent asymptotic proof. For p=1,k=4, resonant RMS amplitudes 2.12082598e-4,5.26017199e-5,1.30997957e-5,3.26874342e-6 at R=40,80,160,320. Detuned .9 amplitudes 2.44560795e-5,3.24903413e-6,4.54649750e-7,5.55064008e-8; detuned 1.1 amplitudes 1.01525648e-4,1.42830965e-5,2.04573462e-6,3.00356338e-7. Numerical resolution/energy checked; disconnected controls below 1e-8; tightened solver discrepancy below 1e-4 of resonant envelope. Initial preparation, force family, phase sample and distances selected by investigator; one solver library, sampled energy, finite windows, no laboratory or independent CI. No claim of spontaneity, novel general resonance theory or arithmetic emergence. A laboratory discriminator would calibrate isolated binary epicyclic and orbital frequencies before varying outer escape distance, then measure radial action vs initial distance at resonance and two detunings.

Replay (executed local script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
rng=np.random.default_rng(157)
def run(p,k,R,phase,ratio=1.,V=1.5,external=True,tol=2e-12):
 r=((k+2)/(p+2))**(1/(k-p))*ratio
 w=np.sqrt(2*(r**(-p-2)-r**(-k-2))); kap=np.sqrt(2*((2-p)*r**(-p-2)+(k-2)*r**(-k-2)))
 rcj=4*w/r/kap**2
 x=r*np.array([np.cos(phase),np.sin(phase)]);u=w*np.array([-x[1],x[0]])
 y=np.array([R,0.]);v=np.array([V,0.]);q=np.array([-y/3-x/2,-y/3+x/2,2*y/3]);vel=np.array([-v/3-u/2,-v/3+u/2,2*v/3])
 edges=[(0,1),(0,2),(1,2)] if external else [(0,1)]
 def rhs(t,z):
  q,v=z.reshape(2,3,2);a=np.zeros((3,2))
  for i,j in edges:
   d=q[j]-q[i];s=d@d;f=d*(s**(-1-p/2)-s**(-1-k/2));a[i]+=f;a[j]-=f
  return np.r_[v.ravel(),a.ravel()]
 T=R/V;ts=np.linspace(0,T,101); sol=solve_ivp(rhs,[0,T],np.r_[q.ravel(),vel.ravel()],method='DOP853',rtol=tol,atol=tol*.03,t_eval=ts,max_step=.35);assert sol.success
 Q,U=sol.y.T.reshape(-1,2,3,2).transpose(1,0,2,3);X=Q[:,1]-Q[:,0];W=U[:,1]-U[:,0];Y=Q[:,2]-(Q[:,1]+Q[:,0])/2
 cross=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0];rr=np.linalg.norm(X,axis=1);j=cross(X,W)/2;rd=np.sum(X*W,axis=1)/rr
 def grad(z):
  a=np.linalg.norm(z,axis=1);return z*(a**(-p-2)-a**(-k-2))[:,None]
 jd=-cross(X,grad(Y+X/2)-grad(Y-X/2))/2 if external else np.zeros_like(ts)
 re=brentq(lambda a: 2*(a**(2-p)-a**(2-k))-4*j[-1]**2,r*.8,r*1.2,xtol=1e-15)
 we=2*j[-1]/re**2; ke=np.sqrt(2*((2-p)*re**(-p-2)+(k-2)*re**(-k-2))); recj=4*we/re/ke**2
 amp=np.hypot(rr[-1]-re,(rd[-1]-recj*jd[-1])/kap)
 potential=lambda a:-a**(-p)/p+a**(-k)/k
 H=np.sum(U*U,axis=(1,2))/2
 for i,l in edges:H+=potential(np.linalg.norm(Q[:,i]-Q[:,l],axis=1))
 L=np.sum(cross(Q,U),axis=1); err=max(abs(H-H[0])); le=max(abs(L-L[0])); assert err<1e-8 and le<1e-8
 def A(t):
  D=R+V*t; return (p+2)*D**(-p-2)-(k+2)*D**(-k-2)
 def f(t):
  D=R+V*t; th=2*(phase+w*t); Ap=V*(-(p+2)**2*D**(-p-3)+(k+2)**2*D**(-k-3))
  return r/2*(p*D**(-p-2)-k*D**(-k-2)+A(t)*np.cos(th))+rcj*r*r/4*(Ap*np.sin(th)+2*w*A(t)*np.cos(th))
 ydot0=rcj*r*r/4*A(0)*np.sin(2*phase)
 def integ(fun):return quad(fun,0,T,epsabs=1e-15,epsrel=1e-9,limit=1000)[0]
 yp=(ydot0*np.sin(kap*T)+integ(lambda t:f(t)*np.sin(kap*(T-t))))/kap
 ydp=ydot0*np.cos(kap*T)+integ(lambda t:f(t)*np.cos(kap*(T-t)))
 pred=np.hypot(yp,ydp/kap) if external else 0.
 lead=r*(p+2)/(2*kap)*R**(-p-1)*(1-2**(-p-1))/((p+1)*V)
 assert np.isfinite(amp)
 return np.array([amp,pred,lead,err,le,kap/w,rr[-1]-re,rd[-1]-recj*jd[-1]])
rows=[]
for p,k in [(.5,3.),(1.,4.),(1.5,6.)]:
 phase=rng.uniform(0,2*np.pi)
 for R in [40.,80.,160.,320.]:
  for ph in [0.,phase]:
   for ratio in [.9,1.,1.1]:
    a=run(p,k,R,ph,ratio);rows.append((p,k,R,ph,ratio,a));print('CASE',p,k,R,ph,ratio,*a,flush=True)
 a=run(p,k,160.,phase,external=False);assert a[0]<1e-8;print('NULL',p,*a)
 a=run(p,k,160.,phase);b=run(p,k,160.,phase,tol=2e-13);assert abs(a[0]-b[0])/a[2]<1e-4;print('REFINE',p,abs(a[0]-b[0])/a[2])
A=np.array([x[-1] for x in rows]);print('MAX H,L',A[:,3:5].max(axis=0));print('MAX PRED/LEAD ERROR R>=80',max(abs(a[0]-a[1])/a[2] for p,k,R,ph,ratio,a in rows if R>=80))
for p,k in [(.5,3.),(1.,4.),(1.5,6.)]:
 for ratio in [.9,1.,1.1]:
  aa=np.array([[a[0] for pp,kk,RR,ph,rr,a in rows if pp==p and rr==ratio and RR==R] for R in [40.,80.,160.,320.]])
  rms=np.sqrt(np.mean(aa**2,axis=1)); slope=-np.polyfit(np.log([80.,160.,320.]),np.log(rms[1:]),1)[0];print('SLOPE',p,ratio,slope,'RMS',rms)
  if ratio==1:assert p+.8<slope<p+1.2
assert max(abs(a[0]-a[1])/a[2] for p,k,R,ph,ratio,a in rows if R>=80)<.12
assert max(abs(a[0]/a[2]-1) for p,k,R,ph,ratio,a in rows if R>=160 and ratio==1)<.2
print('ALL ASSERTIONS PASS')
~~~

RESUME HERE: manager audit torque-to-radial response signs, resonant amplitude and exact radius; next test whether nonlinear detuning limits resonance on longer scattering times, without assuming arithmetic structure. Preserve schedules, other lanes, prior work and protected gates. Ordinary resonance finding only; no notification.
