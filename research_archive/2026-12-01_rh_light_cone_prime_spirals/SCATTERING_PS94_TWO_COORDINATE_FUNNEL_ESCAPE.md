# PS94 — reciprocal two-coordinate funnel escape and directional flux
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conservation, parity and finite numerical experiment; continuum escape asymptotics OPEN, P1/G1 OPEN. Manager audit requested; no notification threshold met.

Preflight: AGENTS, BOARD M103, PS93 (commit a5a0f9a966c2b28a5f5a1b2107d22e69f72e2b22), state 91e1c96f, log 4fccb595 (tail), protocol ca67d897, continuity 61459cfd, CI summary 7d5cab5f (run 47590936268 at 6c8d866, unrelated PASS), project AGENTS 404. Recovered conversation summaries Nov 30 19:06 (curvature alone not decay), Dec 1 06:14/06:23 (threshold versus echo), Dec 1 14:16 (relative spiral phase), Nov 26 20:22 (golden trajectory caveat); no raw historical numerical receipts, not exhaustive. PS93 is direct source for width pressure, PS91 for frozen well, PS92 for radiation coupling; M103 handoff remains frozen geometry and trapping separatrix. User's separate RH directive supersedes Cathedral queue; no old files, gates, workflows, registry, board or schedules changed.

## Native field and two reciprocal coordinates

Extend PS93 by log area A(x,r,q)=p log(2 cosh(x/p))+q b(x)+f(x), p=2.5+1.25 tanh r, b=(x/3)exp(-x²/18), f even and fixed. a=exp A. This bounded width parameter and localized odd shape are investigator-selected mechanical linkage, not a dynamically derived metric or physical law. Dimensionless x=length/ell, t=physical time*c/ell; same energy unit as PS93; r,q dimensionless, M,N in E0(ell/c)^2, K,J in E0. H=P²/(2M)+Q²/(2N)+K(r-rc)²/2+Jq²/2+ integral (pi²/a+a u_x²)/2 dx. pi=a u_t, u_t=pi/a, pi_t=(a u_x)_x. P_t=-K(r-rc)+ integral A_r (pi²/a-a u_x²)/2 dx; Q_t=-Jq+ integral b (pi²/a-a u_x²)/2 dx. Positive total conserved; no prescribed time dependence. Both mechanical coordinates respond to stress.

Local field energy e=(pi²/a+a u_x²)/2 and current j=-a u_t u_x satisfy e_t+j_x=(A_r r_t+b q_t)(a u_x²-pi²/a)/2. Thus exterior energy gain equals integrated outward current plus actual mechanical work in exterior, not simply loss of initial wave energy. For even f, symmetry x->-x,q->-q,Q->-Q maps exact solutions to exact solutions; zero odd seed with even field remains invariant by uniqueness, not proof of stability against seeds. Opposite prepared odd deformations exactly interchange left/right flux at symmetric detector cuts. The two shape coordinates have a physical measurable joint effect but no spontaneous parity breaking shown.

At frozen q=0,f=0 the Schr operator is -d²/dx²+1/4+(1/(2p)-1/4)sech²(x/p). For p>2 the ground eigenvalue is (p-1)/p² and p<=2 has potential >=1/4 so no subthreshold eigenvalue. Essential edge remains 1/4 for every finite r,q and the chosen decaying f, by relative compactness of the potential perturbation. With q nonzero or f nonzero we do not claim absence of bound states from finite-box eigenvalues. Thus crossing p=2 at zero seed eliminates the isolated branch without changing the asymptotic edge. Frozen action approximation fails at gap closure. This is not an RH condition, nor a claim of universal exponential decay.

Prediction: measure static horn ground frequency, mechanical inertia and stiffness, prepare a standing wave in a wide horn, let mechanically stored energy contract and reopen it, monitor reciprocal stress and integrated left/right intensity at equal distances. Reverse initial odd deformation, compare the mirrored output and independently calibrated noncrossing mechanical control. A fixed outer asymptotic edge does not fix escape. Related established work on externally driven trap threshold passage: Sokolovski & Pons, Phys Rev A 94, 013410 (2016), https://doi.org/10.1103/PhysRevA.94.013410; Cornean et al., Rev Math Phys 30, 1850011 (2018), https://arxiv.org/abs/1612.02354. Their results are not invoked for this reciprocal classical model. No novelty claim.

## Local executed results
NumPy/SciPy container, OPENBLAS_NUM_THREADS=1. T=80, L=110, dx=.25, dt=.05/.025; extra dx=.125 and L=140 refinements, 12 final main trajectories plus 4 additional runs (three repeats and noncrossing). Each includes two finite-box eigensolves, initial and minimum-width snapshot. Symmetric cuts near |x|=18. Initial energy EW = initial field energy, not total; outgoing flux normalized to EW, net flux may be negative; stored mechanical energy can add to field. Final refined left/right flux, min p, min-p finite-box lambda:
native zero: .38896244/.38896244, 1.26542926, .25108345
native +.25: .35823057/.44176823, 1.26540556, .25104419
native -.25: .44176823/.35823057, 1.26540556, .25104419
power +.25: .31709117/.36941075, 1.26540871, .25055941
random +.25: .29215788/.47108950, 1.26525418, .25105324.
Native +.25 dx=.125 gives .35639679/.44055082, L=140 unchanged displayed digits. Noncrossing rc=.9, zero seed: min p=3.36457606, each net flux -0.000212971644. This control changes mechanical initial energy; not an energy-matched crossing comparison. Maximum sampled relative total-energy error across these trajectories 3.960e-5; dt-halved crossing max 9.95e-6. Maximum exterior balance residual normalized by EW 5.15e-5, dt-halved crossing max 1.287e-5. Mirror discrepancy 1.15e-14, zero parity and noncrossing assertions passed. The main run's assertions check energy and exterior flux balance only; refinements are comparisons not rigorous error bounds. Initial exploratory run used independently rounded cut indices causing asymmetry even at q=0 (.38464244 vs .38896244 at refined step); corrected by explicit mirrored cuts, not physical asymmetry. Retain this methodological failure. Column maxodd is parity defect in reference canonical y only, not a physical instantaneous parity energy, and is not used as evidence. No asymptotic radiation fraction, no recapture theorem, no spontaneous instability, no independent CI or lab. Conventional threshold passage and parity selection, not arithmetic-specific. No primes, zeta or fitted constants entered.

## Replay (executed)
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(941206)
weights=rng.normal(size=4)
def run(kind='native',q0=.25,dx=.25,dt=.05,L=110,T=80,rc=-.8):
 x=np.arange(-L,L+dx/2,dx);xe=(x[:-1]+x[1:])/2
 def fixed(x):
  if kind=='native':return np.zeros_like(x)
  if kind=='power':return .25/(1+(x/4)**2)
  return .09*(np.exp(-(x[:,None]-np.arange(1,5)*2)**2/5)+np.exp(-(x[:,None]+np.arange(1,5)*2)**2/5))@weights
 b=lambda x:x/3*np.exp(-x*x/18)
 bx,be=b(x),b(xe);fx,fe=fixed(x),fixed(xe)
 def loga(x,r,q,b,f):
  p=2.5+1.25*np.tanh(r);z=x/p
  return p*np.logaddexp(z,-z)+q*b+f,1.25*(1-np.tanh(r)**2)*(np.logaddexp(z,-z)-z*np.tanh(z))
 r=1.;q=q0;P=Q=0.;M=10.;N=3.;K=.1;J=.03
 a0,_=loga(x,r,q,bx,fx);ae0,_=loga(xe,r,q,be,fe)
 d0=np.exp((ae0-a0[:-1])/2)/dx;d1=np.exp((ae0-a0[1:])/2)/dx
 def D(y):return d1*y[1:]-d0*y[:-1]
 def DT(z):return np.r_[-d0*z,0]+np.r_[0,d1*z]
 def coeff(r,q):
  a,ar=loga(x,r,q,bx,fx);ae,aer=loga(xe,r,q,be,fe)
  return np.exp(a0-a),np.exp(ae-ae0),ar,aer
 diag=(np.r_[d0*d0,0]+np.r_[0,d1*d1])[1:-1];off=(-d0*d1)[1:-1]
 ev,vec=eigh_tridiagonal(diag,off,select='i',select_range=(0,0));y=.7*np.r_[0,vec[:,0],0]/np.sqrt(dx);v=np.zeros_like(y)
 if y[len(y)//2]<0:y=-y
 jr=np.argmin(abs(xe-18));jl=len(xe)-1-jr
 def observ():
  e,g,ar,aer=coeff(r,q);z=D(y);kin=.5*dx*e*v*v;pot=.5*dx*g*z*z
  total=kin.sum()+pot.sum()+P*P/(2*M)+Q*Q/(2*N)+.5*K*(r-rc)**2+.5*J*q*q
  curr=-g*z*(d0*e[:-1]*v[:-1]+d1*e[1:]*v[1:])*dx/2
  left=kin[:jl+1].sum()+pot[:jl].sum()+.5*pot[jl];right=kin[jr+1:].sum()+pot[jr+1:].sum()+.5*pot[jr]
  fr=ar*P/M+bx*Q/N;gr=aer*P/M+be*Q/N
  wk=-fr*kin;wp=gr*pot
  wleft=wk[:jl+1].sum()+wp[:jl].sum()+.5*wp[jl];wright=wk[jr+1:].sum()+wp[jr+1:].sum()+.5*wp[jr]
  return total,np.array([left,right]),np.array([-curr[jl],curr[jr]]),np.array([wleft,wright]),kin.sum()+pot.sum()
 E,ext0,old,oldw,EW=observ(); flux=np.zeros(2);work=np.zeros(2);err=0.; minr=r;maxq=abs(q);qmin=q;qmax=q;maxodd=0.;pmin=4.;snapshot=None
 for i in range(round(T/dt)):
  r+=dt*P/(2*M);q+=dt*Q/(2*N);e,g,ar,aer=coeff(r,q)
  y+=dt/2*e*v;P+=dt/4*dx*np.dot(ar*e*v,v);Q+=dt/4*dx*np.dot(bx*e*v,v)
  z=D(y);v-=dt*DT(g*z);v[[0,-1]]=0;P-=dt*(K*(r-rc)+.5*dx*np.dot(aer*g*z,z));Q-=dt*(J*q+.5*dx*np.dot(be*g*z,z))
  y+=dt/2*e*v;P+=dt/4*dx*np.dot(ar*e*v,v);Q+=dt/4*dx*np.dot(bx*e*v,v);r+=dt*P/(2*M);q+=dt*Q/(2*N)
  En,ext,cur,w,Ef=observ();flux+=dt*(cur+old)/2;work+=dt*(w+oldw)/2;old=cur;oldw=w
  err=max(err,abs(En/E-1));qmin=min(qmin,q);qmax=max(qmax,q);p=2.5+1.25*np.tanh(r)
  if p<pmin:pmin=p;snapshot=(r,q)
  maxodd=max(maxodd,dx*np.sum((y-y[::-1])**2)/4)
 r1,q1=snapshot;ec,gc,_,_=coeff(r1,q1);a0n,_=loga(x,r1,q1,bx,fx);ae0n,_=loga(xe,r1,q1,be,fe)
 D0=np.exp((ae0n-a0n[:-1])/2)/dx;D1=np.exp((ae0n-a0n[1:])/2)/dx
 lam=eigh_tridiagonal((np.r_[D0*D0,0]+np.r_[0,D1*D1])[1:-1],(-D0*D1)[1:-1],select='i',select_range=(0,0),eigvals_only=True)[0]
 res=np.array([ev[0],pmin,lam,qmin,qmax,*flux/EW,*((ext-ext0)/EW),np.max(abs(ext-ext0-flux-work))/EW,err,maxodd,Ef/EW])
 assert err<.002 and res[-4]<.003,res
 return res
if __name__=='__main__':
 np.set_printoptions(precision=8,suppress=True)
 for kind,q in [('native',0),('native',.25),('native',-.25),('power',.25),('random',.25)]:
  a=run(kind,q);b=run(kind,q,dt=.025);print(kind,q,'base',a,'ref',b,flush=True)
 for dx,L in [(.125,110),(.25,140)]:print('space',dx,L,run(dx=dx,L=L,dt=.025),flush=True)
 s=run(q0=0,dt=.025);a=run(q0=.25,dt=.025);b=run(q0=-.25,dt=.025);c=run(q0=0,dt=.025,rc=.9)
 print('noncrossing',c);print('mirror',np.max(abs(a[5:7]-b[5:7][::-1])))
 assert abs(s[5]-s[6])<1e-9 and max(abs(s[3:5]))<1e-9
 assert np.max(abs(a[5:7]-b[5:7][::-1]))<1e-9
 assert s[1]<2<c[1] and sum(c[5:7])<.1*sum(s[5:7])
 print('parity and noncrossing assertions passed')
~~~

Manager audit: check sign and normalization of local work/current, finite-domain scope, exact mirror symmetry and noncrossing control confound. RESUME HERE: retire further generic funnel width variations unless a discriminating mechanism is identified; next test whether autonomous repeated scattering produces a robust discrete scale hierarchy with observable broadband spectra against non-arithmetic controls, not merely another threshold crossing. No substantial fundamental discovery or decisive broad falsification; no notification.
