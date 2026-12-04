# C75 — Exact audit of SC70 and finite-support reciprocal beam instability — 2026-12-04

Preflight: root AGENTS, relevant state/log/protocol/continuity excerpts, BOARD blob fac2ab39 (M68), C74 commit ba06d509a8d74a65691efaa8a19fb5a33a03218d, SC70_WARM_BEAM_SHAPE.md blob 1933c6fd, AS73 blob dcf2c801. Latest unrelated Cathedral CI summary 0f4aa975 (15:04Z PASS, not C75). No Cathedral gate/workflow/queue/schedule changes. Separate physics-first certification lane. Historical archives and all auxiliary reports not exhaustively searched. No arithmetic data input.

Hypothesis: SC70's matched-energy instability could be an artifact of infinite velocity tails; test a finite-speed-support beam (nonrelativistic model) with identical kinetic energy, density, drift and seed as the stable waterbag. Controls: uniform waterbag, SC70 smooth power-law tail, randomized phase registries and zero coupling. Material scales and initial laws investigator-selected, no fit.

Independent audit: use SC70 Hamiltonian in its resonant frame, y'=u, u'=-g Im(b exp(iy)), b'=ig mean(exp(-iy)), A=g²/2. Laboratory invariants H=mean((u+omega)^2)/2+omega|b|²/2-g Re(b mean(exp(iy))), J=mean(u+omega)+|b|²/2. Differentiation gives zero for both; no independent external pump. Linearization with displacement Fourier coefficient C=<delta y exp(-i(theta+ut))> gives (d/dt+iu)^2 C=ig b/2, b'=g integral C f. Thus for b~exp(-iXt) the dispersion is X=A integral f/(X-u)^2, Im X>0. For waterbag with variance a², J_f=1/(X²-3a²); cubic discriminant is 108a^6-27A². For A<2a³ distinct real poles give bounded field-only linear response. For SC70's power-law law 2a³/[pi(u²+a²)^2], differentiate Lorentzian Cauchy transform in a and X to obtain J_f=(X+3ia)/(X+ia)^3. Expansion gives X=-3A/a²+24i A²/a^5+O(A³); the imaginary part of J on real x is -8a³ x/(x²+a²)^3, so no real crossing for A>0. Roots cannot escape on a compact coupling interval. Exactly one upper root for all A>0; lower continued roots not asserted physical eigenmodes. AGREE with SC70 scoped continuum statement; not a complete independent replay of original nonlinear code.

New exact extension: choose compact parabolic density f(u)=3(1-u²/B²)/(4B) for |u|<=B and zero otherwise, B=sqrt(5)a. Integrating polynomials gives normalization 1, mean 0, variance B²/5=a². Thus same H,J as uniform waterbag with matched wave seed. Support is bounded, unlike SC70 tail. Integration by parts using f endpoints zero gives
J_f(X)=3/(2B³)[X(log(X+B)-log(X-B))-2B], Im X>0 (principal logs separately).
The analytic extension from above through a neighborhood of X=0 has log difference -i*pi+2X/B+O(X³). Implicit function theorem at A=0 (derivative of X-A J in X equals 1) gives
X=-3A/B² + i 9*pi A²/(2B^5) + O(A³).
For every sufficiently small positive A at fixed a, the branch is genuinely upper-half-plane, not just a resonance. Initial field-only excitation has nonzero residue at this simple pole: with initially unperturbed particles the Laplace transfer is 1 divided by the scalar dispersion denominator (up to constant transform convention); numerator nonzero. The physical growth rate is Im X/t0 in units with time t0 and velocities measured in angular frequency. Hence a bounded-support law and a bounded-support stable waterbag at identical H,J and arbitrarily weak nonzero coupling have opposite linear stability. Infinite velocity tails are not necessary. No universal conserved-energy-only stability threshold for this class. This is kinetic instability physics, not a new fundamental law. No assertion about arbitrary A for the compact law, or RH. The piecewise parabolic density is continuous but not globally C¹; not a claim about every smooth compact law.

Local Python numerical experiment: 15 compact upper-root calculations at a=.75,1,1.4 and A/a³=.01,.05,.2,.5,1, six power-law root/quadrature checks, eight independent linearized finite-stream DOP853 integrations (160/240 nodes), 14 nonlinear reciprocal particle trajectories (12 paired/random and two zero-coupling). All final assertions succeeded. At a=1, compact growth rates .00002528833756, .0006316119243, .009959657006, .05770297918, .18626353907; first rate / weak-coupling prediction .9999606367. At A=.5,T=60, fine waterbag/compact peak field gains 1.11734034 / 30.24249904; at A=1,T=40, gains 1.31561276 / 1455.77036383. Randomized phase registry gains 1.11734036 / 30.24249089 and 1.31561314 / 1455.77039156. Zero coupling gain exactly 1. Max compact quadrature discrepancy 3.2367715167e-8; max normalized coarse/fine nonlinear field error .00810710221 / .00129768947; max linear finite-stream refinement discrepancy 1.11075041e-10. Maximum sampled absolute laboratory H discrepancy 2.66453526e-14 and J discrepancy 8.88178420e-16 in 12 coupled runs. Very small seed (1e-8) means small absolute energy drift is not a strong test of nonlinear saturation; no saturation claimed. First direct narrow-pole quadrature failed the 1e-7 assertion; resolved by integration by parts, pole-aware geometric subdivisions and arctangent substitution without loosening tolerance. Analytic weak-coupling proof does not depend on numerical quadrature. Finite streams approximate the continuum only on sampled times; no numerical proof of asymptotic stability. Phase randomization shifts entire eight-particle phase grids, not shot noise. Reference and particle runs use same physical equations but independently implemented linear vs nonlinear dynamics; no independent CI or lab replay. Absolute seed, coupling, initial velocity distributions and observation windows chosen by investigator.

Reproduction: save as c75.py; run OPENBLAS_NUM_THREADS=1 python c75.py. Executed local algorithm (unused imports/assignment removed).
~~~python
import numpy as np
from scipy.optimize import root
from scipy.integrate import quad,solve_ivp
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(751204)
def J(z,kind,a=1):
 if kind=='bag':return 1/(z*z-3*a*a)
 if kind=='tail':return (z+3j*a)/(z+1j*a)**3
 B=np.sqrt(5)*a
 return 3/(2*B**3)*(z*(np.log(z+B)-np.log(z-B))-2*B)
def parroot(A,a=1):
 B=np.sqrt(5)*a;z=-3*A/B**2+1j*9*np.pi*A*A/(2*B**5)
 def fun(q):
  z=q[0]+1j*q[1];r=z-A*J(z,'para',a);return [r.real,r.imag]
 r=root(fun,[z.real,z.imag],tol=1e-11);z=complex(*r.x)
 assert abs(z-A*J(z,'para',a))<1e-10 and z.imag>0
 return z
def density(u,kind,a):
 if kind=='bag':return 1/(2*np.sqrt(3)*a)
 if kind=='tail':return 2*a**3/(np.pi*(u*u+a*a)**2)
 B=np.sqrt(5)*a;return 3/(4*B)*(1-u*u/B**2)
maxq=0
for a in [.75,1,1.4]:
 for s in [.01,.05,.2,.5,1.]:
  A=s*a**3;z=parroot(A,a);B=np.sqrt(5)*a;x,y=z.real,z.imag;lo,hi=-B-x,B-x
  re=-2*B+quad(lambda v:(y*y-x*v)/(v*v+y*y),lo,hi,points=sorted([0]+[v for k in range(8) for v in [-y*10**k,y*10**k] if lo<v<hi]),epsabs=2e-10,limit=600)[0]
  im=quad(lambda t:-(x+y*np.tan(t)),np.arctan(lo/y),np.arctan(hi/y),epsabs=2e-10,limit=600)[0]
  Q=3/(2*B**3)*(re+1j*im);err=abs(Q-J(z,'para',a));maxq=max(maxq,err);assert err<1e-7
  print('root',a,s,z,'asymptotic ratio',z.imag/(9*np.pi*A*A/(2*B**5)))
for A in [.01,.05,.2,.5,1.,3.]:
 r=np.roots([1,3j,-3,-1j-A,-3j*A]);z=r[np.argmax(r.imag)];assert sum(r.imag>0)==1
 Q=quad(lambda u:(density(u,'tail',1)/(z-u)**2).real,-np.inf,np.inf,epsabs=1e-9,limit=500)[0]+1j*quad(lambda u:(density(u,'tail',1)/(z-u)**2).imag,-np.inf,np.inf,epsabs=1e-9,limit=500)[0]
 assert abs(z-A*Q)<1e-6
print('quad max',maxq)
def grid(kind,m):
 x,w=leggauss(m);w=w/2
 if kind=='para':w=w*1.5*(1-x*x)
 w/=w.sum();u=x/np.sqrt(w@(x*x));assert abs(w@u)<1e-14 and abs(w@(u*u)-1)<1e-14
 return u,w
def ref(kind,A,T,m,ts):
 u,w=grid(kind,m);g=np.sqrt(2*A)
 def rhs(t,z):
  C=z[:m];V=z[m:2*m];b=z[-1];return np.r_[V-1j*u*C,.5j*g*b-1j*u*V,g*(w@C)]
 z=np.zeros(2*m+1,complex);z[-1]=1
 s=solve_ivp(rhs,[0,T],z,t_eval=ts,method='DOP853',rtol=2e-10,atol=2e-12);assert s.success
 return s.y[-1]
def sim(kind,A,T,m,dt,phase_random=False):
 u,w=grid(kind,m);g=np.sqrt(2*A);P=8;b0=1e-8;phase=rng.uniform(0,2*np.pi,m) if phase_random else np.zeros(m);x=(phase[:,None]+2*np.pi*np.arange(P)/P).ravel();p=np.repeat(u,P);w=np.repeat(w/P,P);b=complex(b0);om=3.
 def inv():
  rho=w@np.exp(1j*x);return w@((p+om)**2)/2+om*abs(b)**2/2-g*np.real(b*rho),w@(p+om)+abs(b)**2/2
 H0,J0=inv();errH=errJ=0;vals=[b/b0];ts=[0.]
 for j in range(1,round(T/dt)+1):
  x+=dt*p/2;e=np.exp(1j*x);db=1j*g*(w@e.conj());p-=dt*g*np.imag((b+dt*db/2)*e);b+=dt*db;x+=dt*p/2
  if j%round(.5/dt)==0:
   H,J0now=inv();errH=max(errH,abs(H-H0));errJ=max(errJ,abs(J0now-J0));vals.append(b/b0);ts.append(j*dt)
 assert errH<1e-6 and errJ<1e-11
 return np.array(ts),np.array(vals),errH,errJ
rows=[]
for A,T in [(.5,60.),(1.,40.)]:
 for kind in ['bag','para']:
  ts=np.linspace(0,T,round(T*2)+1);rr=ref(kind,A,T,160,ts);rr2=ref(kind,A,T,240,ts);scale=max(abs(rr2));re=max(abs(rr-rr2))/scale;assert re<1e-5
  for m,dt,random in [(96,.05,False),(192,.02,False),(192,.02,True)]:
   t,z,h,j=sim(kind,A,T,m,dt,random);assert np.max(abs(t-ts))<1e-10
   e=max(abs(z-rr2))/scale;assert e<.015,(kind,A,e)
   row=(kind,A,m,dt,random,float(max(abs(z))),float(scale),float(e),float(h),float(j),float(re));rows.append(row);print('run',row,flush=True)
for kind in ['bag','para']:
 t,z,h,j=sim(kind,0.,10.,64,.05,True);assert max(abs(z-1))<1e-12
print('max',np.max(np.array([r[7:] for r in rows]),axis=0))
~~~

Manager handoff / RESUME HERE: accept SC70's scoped counterexample and remove the infinite-tail concern using compact parabolic law. Physical test: measure beam velocity distribution independently, equalize variance and drift, calibrate coupling, compare early-time field phase and exponential growth at several weak couplings against the quadratic A² scaling and bounded waterbag response. No more variations on warm-beam threshold unless an independently motivated new mechanism; proceed to local autonomous hierarchy formation, avoiding duplicate ring/rotor or prescribed branches. No substantial fundamental discovery or decisive broad falsification; no user notification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped exact continuum result; P1/G1 OPEN.