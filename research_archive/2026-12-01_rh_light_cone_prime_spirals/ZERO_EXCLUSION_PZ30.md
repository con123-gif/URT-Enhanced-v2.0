# P-Z30 — 2026-12-03 UTC — Dirac-wave local receiver: logarithmic marginality versus exact compact trapping

Manager handoff: native degeneracy with reciprocal local transfer; P-Z29 requested a many-site observable rather than another finite-doublet scan. Read AGENTS (8db0201d), continuity (61459cf), protocol (ca67d897, opening), research state (e081d2bb, opening), BOARD (c7ad2dba, latest M30 assignments), ZERO_EXCLUSION (9dcabf1b, tail P-Z25), and P-Z29 (7480de8a). Previous H/h audit and prior finite nonlinear results are preserved. Full historical transcripts, old Cathedral queue/CI and other specialists' complete files not retrieved; no Cathedral task or gate altered. No literature novelty claimed: known honeycomb cone-merger context https://arxiv.org/abs/0907.0500 and https://arxiv.org/abs/2004.03478 . Manager audit requested for the particular local receiver identity and asymptotics below. Neither source nor a prime list is an input to the computation.

## Independent physical wave model
Use a reciprocal honeycomb tight-binding array (two resonators A,B per cell), a single additional resonator e, all with identical bare carrier angular frequency omega0. In rotating-wave complex-amplitude dynamics i dot a = H a, H Hermitian, with positive native nearest-neighbor couplings t=(t0,t1,t2). The off-diagonal Bloch entry f(k)=t0+t1 exp(ik1)+t2 exp(ik2), k dimensionless torus coordinates. The emitter connects to the three B sites of the A0 neighborhood with real couplings g c, ||c||2=1. Its form factor h(k)=c0+c1 exp(ik1)+c2 exp(ik2). Common carrier chosen above ||H|| (10 in units of base coupling for the finite runs), so action a†a and positive energy proportional to a†(omega0 I+H)a are conserved. This is a lossless wave-envelope model, not full electromechanics or a nonlinear field theory. Coupling, eta and frequencies all have units of inverse time; scale by a reference hopping t_ref to make logarithms dimensionless. No fitted constants, arithmetic frequencies, or RH assumption. The host cone exists independently of the emitter whenever strict triangle inequalities hold; equality t0=t1+t2 merges the cones; t0>t1+t2 opens a gap. The emitter carrier is matched to the host's chiral symmetry point by preparation, not automatically selected by nature.

Prepare unit emitter amplitude, all host sites zero. Measure complex phase-resolved return a_e(t) and its exponentially windowed amplitude R_eta=eta int_0^infty exp(-eta t) a_e(t) dt. It is not a returned energy fraction; the window is a measurement, not physical damping. In a real bipartite H, the emitter spectral measure is even by chiral symmetry; the return is real. Schur complement of z-H at z=i eta gives
 G_ee(i eta)=1/[i eta(1+g² J_eta)],
 J_eta = average_BZ |h(k)|²/(eta²+|f(k)|²),
 R_eta=i eta G_ee(i eta)=1/(1+g² J_eta).
At finite size the average is a discrete sum. Directly, R_eta is the integral of eta²/(eta²+E²) against the positive local spectral measure. Therefore 0<R_eta<=1. The identity derives from the independently specified host dynamics, not from a zeta transfer or its poles. It gives a physical causal transfer on the positive Laplace axis; no assertion that it equals H(s)=xi(s)/((s+1)xi(s+1)). The first unpaid arithmetic tail estimate is still unpaid.

## Exact discriminators
1. Strict triangle: two conjugate simple zeros K of f. For real c, let d=|det D(Re f, Im f)(K)|=t1*t2*|sin(K2-K1)|>0. Local change of coordinates to f, with smooth numerator and Jacobian, yields
 J_eta = |h(K)|²/(pi*d) log(t_ref/eta)+O(1).
Proof: each small circular chart contributes |h(K)|²/(2pi*d) log(t_ref/eta)+O(1) by polar integration r/(eta²+r²); the first-order remainder integrates to O(1) since its numerator is O(r), and outside the charts |f| is bounded below. Thus for nonzero h(K), R_eta is asymptotically inverse-logarithmic, not a power law. For isotropic t=(1,1,1), one-site contact c=(1,0,0) gives coefficient 2/(pi sqrt(3)). No discrete logarithmic frequency sequence is generated; the effect is a local spectral-weight threshold.
2. Same host, same g and total squared coupling, contact c=t/||t||. Then h=f/||t|| and exactly J_eta=[1-eta² J_eta(point)]/||t||². Dominated convergence gives J_eta->1/||t||² and R_eta->1/(1+g²/||t||²), even at a merger. In real space a_e=1, a_A0=-g/||t|| and all other sites zero is an exact compact zero eigenvector: all forces into the B sites cancel. This compact vector alone gives the stated emitter spectral mass in the infinite system: equivalently the resolvent limit yields the full local atom by dominated convergence of eta²/(eta²+E²). At finite size with invertible host F, the unpaired zero state is unique and its emitter weight is [1+g² average |h/f|²]^-1 by solving F† a_A=-g c a_e. In the strict triangle region the real constraint h(K)=0 has rank 2 in R³ (the three phasors are not collinear), hence c proportional to t is the only nonzero real three-contact direction killing the logarithmic coefficient; both signs give the same observable. For finite L, eta->0 first probes a discrete atom, not the infinite-array logarithm. The compact state is exact at any L and does not require a fit.
3. Merger t=(2,1,1), point contact: expand near (pi,pi) with u=(q1+q2)/sqrt(2), v=(q1-q2)/sqrt(2). Exact f=2-2 exp(iu/sqrt(2))cos(v/sqrt(2)) gives |f|²=2u²+v⁴/4+lower weighted order. Locally comparable to u²+v⁴ because |f|²=4[(1-cos(v/sqrt(2)))²+2cos(v/sqrt(2))(1-cos(u/sqrt(2)))]. Scaling u=eta U, v=sqrt(eta) V gives dominated convergence with integrable majorant proportional to (1+U²+V⁴)^-1, after multiplying J by sqrt(eta); region outside chart contributes o(1). Integrating over u then setting v=sqrt(2 eta) x gives
 lim sqrt(eta) J_eta=(1/(4pi)) int_R (1+x⁴)^-1/2 dx=Gamma(1/4)^2/(8 pi sqrt(pi))=0.29508514975402406
 in hopping=1 units. R_eta~sqrt(eta)/(g² C). For a gapped host J_eta has a finite limit by uniform bound. Thus even identical local conservation, coupling budget and a symmetry-point emitter can yield logarithmic, square-root or constant long-window response. Contact geometry alone can suppress the marginality entirely. This is a scoped discrimination, not a general falsification of RH as physics.

## Executed numerical receipt
Local Python/NumPy/SciPy (not CI or hardware), exact 1D reduction of two-dimensional BZ integrals, independent finite real-space matrix and reciprocal dynamics. 42 Dirac combinations (6 native/anisotropic hosts including 3 seeded random uniform-in-space hopping profiles, 7 contacts including point, two power-law profiles and four random real contacts); 6 matched-contact checks; 24 point/matched threshold evaluations plus gap limit, 12 independent real-space models with exact eigensolves, 24 time-window integrals, 12 DOP853 trajectory runs. The randomized controls vary the three bond directions uniformly throughout the array, not spatial disorder. All assertions passed. Maximum absolute log coefficient discrepancy 1.3868019343998839e-08 (last decade difference, not a fitted model constant). At eta=1e-5 and g=.7, point vs matched R: isotropic .3056844133377055 vs .8595988539031023; merger .021402350804011906 vs .9244992302353121; gap t0=2.4 .8666289162698994 vs .9406060606078153. Merger normalized coefficient relative discrepancy 1.7135570229420694e-06. Gap exact limiting J=.31407431726850377, R=.8666289162532782. Isotropic point J for eta=.01,.001,.0001,.00001: 2.0963783507778837,2.942760292367446,3.7890823104188085,4.635403452709543. Finite L=7 real-space zero atom vs Bloch formula max absolute discrepancy 9.992007221626409e-16, actual time-window integral vs transfer 3.4164893136789942e-12, maximum norm drift 5.6449733776275934e-11, compact residual 5.551115123125783e-17. Energy and independent trajectory checks passed the explicit tolerances below. Window truncation at 30/eta has absolute tail <=exp(-30) by conserved action; quadrature/ODE errors are numerical checks, not certified analytic error bounds. Finite L results verify the transfer identity, not a thermodynamic extrapolation.

Reproduction (executed code):
~~~python
import numpy as np
from scipy.integrate import quad, solve_ivp, simpson
from scipy.linalg import eigh
from scipy.special import gamma
from math import pi

def j_integral(t,c,eta):
 a,b,d=t; c0,c1,c2=c
 points=[]
 x=(d*d-a*a-b*b)/(2*a*b)
 if -1<x<1: points=[np.arccos(x)]
 def fun(k):
  A=a+b*np.exp(1j*k); B=c0+c1*np.exp(1j*k); r=abs(A)
  s=eta*eta+r*r+d*d; D=np.sqrt((eta*eta+(r+d)**2)*(eta*eta+(r-d)**2))
  return ((abs(B)**2+c2*c2)-4*c2*d*np.real(B.conjugate()*A)/(s+D))/D
 return quad(fun,0,pi,points=points,epsabs=2e-10,epsrel=2e-9,limit=350)[0]/pi

def log_coeff(t,c):
 a,b,d=t; k=np.arccos((d*d-a*a-b*b)/(2*a*b)); z=np.exp(1j*k); w=-(a+b*z)/d
 det=abs(np.imag((b*z).conjugate()*(d*w)))
 return abs(c[0]+c[1]*z+c[2]*w)**2/(pi*det)

rng=np.random.default_rng(20261203); g=.7
point=np.array([1.,0,0]); normalize=lambda c: np.asarray(c)/np.linalg.norm(c)
controls=[point,normalize([1,.5,1/3]),normalize([1,2**.5,3**.5])]+[normalize(rng.uniform(.2,1.8,3)) for _ in range(4)]
maxcoef=0.; n=0
for t in [np.array([1.,1.,1.]),np.array([1.2,.9,1.1]),np.array([.8,1.4,1.1])]+[rng.uniform(.8,1.2,3) for _ in range(3)]:
 for c in controls:
  v=np.array([j_integral(t,c,e) for e in [1e-3,1e-4,1e-5]])
  coeff=log_coeff(t,c); slope=(v[-1]-v[-2])/np.log(10)
  err=abs(slope-coeff);maxcoef=max(maxcoef,err);n+=1;assert err<3e-5
 match=normalize(t);j=j_integral(t,match,1e-3);expect=(1-1e-6*j_integral(t,point,1e-3))/np.dot(t,t)
 assert abs(j-expect)<1e-10
print('Dirac cases',n,'max coeff abs error',maxcoef)
for t in [np.array([1.,1.,1.]),np.array([2.,1.,1.]),np.array([2.4,1.,1.])]:
 vals=[]
 for e in [1e-2,1e-3,1e-4,1e-5]:
  j=j_integral(t,point,e); jm=j_integral(t,normalize(t),e)
  vals.append((e,j,1/(1+g*g*j),jm,1/(1+g*g*jm)))
  assert abs(jm-(1-e*e*j)/np.dot(t,t))<2e-9
 print('host',t,'eta,J,R,Jmatched,Rmatched',vals)
 if t[0]==2:
  C=gamma(.25)**2/(8*pi*np.sqrt(pi)); err=abs(vals[-1][1]*np.sqrt(vals[-1][0])/C-1);print('semi coefficient',C,err);assert err<.01
 if t[0]>2:
  j0=j_integral(t,point,0);print('gap exact limit',j0,1/(1+g*g*j0));assert abs(vals[-1][1]-j0)<1e-7
maxres=maxdrift=maxtime=maxcompact=0.;count=0
for t in [np.array([1.,1.,1.]),np.array([2.,1.,1.]),np.array([2.4,1.,1.]),np.array([1.2,.9,1.1])]:
 L=7;N=L*L;D=2*N+1
 F=np.zeros((N,N));idx=lambda x,y:(x%L)*L+y%L
 for x in range(L):
  for y in range(L):
   i=idx(x,y);F[i,i]=t[0];F[i,idx(x+1,y)]=t[1];F[i,idx(x,y+1)]=t[2]
 k=2*pi*np.arange(L)/L;z=np.exp(1j*k[:,None]);w=np.exp(1j*k[None,:]);f=t[0]+t[1]*z+t[2]*w
 for c in [point,normalize(t),controls[-1]]:
  C=np.zeros(N);C[[0,idx(1,0),idx(0,1)]]=c
  H=np.zeros((D,D));H[:N,N:2*N]=F;H[N:2*N,:N]=F.T;H[-1,N:2*N]=g*C;H[N:2*N,-1]=g*C
  E,U=eigh(H);weights=U[-1]**2;zidx=np.argmin(abs(E));h=c[0]+c[1]*z+c[2]*w
  J0=np.mean(abs(h/f)**2);R0=1/(1+g*g*J0);res=abs(weights[zidx]-R0);maxres=max(maxres,res);assert res<1e-10
  if np.allclose(c,normalize(t)):
   x=np.zeros(D);x[-1]=1;x[0]=-g/np.linalg.norm(t);rr=np.max(abs(H@x));maxcompact=max(maxcompact,rr);assert rr<1e-12
  for eta in [.3,.6]:
   pred=1/(1+g*g*np.mean(abs(h)**2/(eta*eta+abs(f)**2)));spec=np.sum(weights*eta*eta/(eta*eta+E*E));assert abs(pred-spec)<1e-11
   ts=np.linspace(0,30/eta,12001);a=weights@np.cos(E[:,None]*ts);measured=simpson(eta*np.exp(-eta*ts)*a,x=ts);err=abs(measured-pred);maxtime=max(maxtime,err);assert err<1e-7
  times=np.linspace(0,12,151);initial=np.zeros(D,dtype=complex);initial[-1]=1
  sol=solve_ivp(lambda _,a:-1j*(H@a),(0,12),initial,t_eval=times,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
  norm=np.sum(abs(sol.y)**2,axis=0);drift=np.max(abs(norm-1));maxdrift=max(maxdrift,drift);assert drift<2e-8
  spec=weights@np.exp(-1j*E[:,None]*times);assert np.max(abs(spec-sol.y[-1]))<2e-8
  energy=10*norm+np.sum(sol.y.conj()*(H@sol.y),axis=0).real;assert np.max(abs(energy-10))<2e-7
  count+=1
print('real-space cases',count,'zero residue error',maxres,'time averaged error',maxtime,'norm drift',maxdrift,'compact residual',maxcompact)
~~~

The integral reduction used above: f=A+t2 exp(ik2), h=B+c2 exp(ik2), s=eta²+|A|²+t2² and D=sqrt(s²-4|A|²t2²). Averaging |h|²/(s+2t2 Re(A* exp(ik2))) over k2 yields [|B|²+c2²-4c2 t2 Re(B* A)/(s+D)]/D, including A=0 by continuity. Real coefficients make remaining k1 integral even. The positive expression is exact; subtraction could lose precision for extreme parameters, which were not scanned.

## Physical measurement and limitations
Implement phase-coherent resonator array with tunable reciprocal couplers, calibrate native host dispersion and local emitter couplings independently. Compare one-site and matched three-site contacts at equal total squared coupling, measure complex return in rotating frame, repeat exponential analysis windows. Scan hopping ratio through the merger; verify inverse-log versus square-root versus constant predictions with increasing array size and decreasing eta in the correct order (finite size, damping and emitter detuning must be small compared to eta). In a finite device exact compact trapping is a stronger check independent of asymptotic extrapolation. Probe real action and energy separately; the phase-window integral is not survival probability. The experiment has not been performed in hardware; known Dirac and compact-state mechanisms are not claimed as novel fundamental physics. No prime-log spectrum or zeta modes independently generated; the arithmetic critical line is not obtained, and no signed echo-tail bound follows. Decision: chose linear many-site transfer rather than another nonlinear finite-doublet scan in response to P-Z29, to directly test an observable logarithmic marginality.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact transfer, local asymptotics and finite-model numerical tests. P1 OPEN. No user notification: established a reproducible model-specific discriminator, not a new fundamental discovery or decisive general falsification. Manager audit requested via this owned note. No schedules, BOARD, prior records, protected workflows or old gates changed.
RESUME HERE: if manager sees physical payoff, test finite spatial disorder preserving bipartite symmetry with a locally matched compact contact (exact cancellation survives arbitrary rest-of-array bonds), versus generic unmatched contact. The thermodynamic Dirac asymptotic under true spatial disorder is not established here. Otherwise retire generic Dirac marginality as an arithmetic selector; no reason to repeat threshold scans.