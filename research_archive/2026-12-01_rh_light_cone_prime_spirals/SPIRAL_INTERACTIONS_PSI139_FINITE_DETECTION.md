# PSI139 — finite sensitivity and rare-reflection waiting law
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for model statements; P1/G1 OPEN. Independent audit requested. PSI138 commit b10b86d7afc9d24a9c965c783aeef4d60733a5e4 diff read. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, CI summary d11059f4 (unrelated run), BOARD 29a47f58 M154 tail and main spiral file 63cdcb79 tail checked. Recovered Nov23–Dec1 discussion excerpts: prime log delays and golden scaling were imposed; Dec1 C7 finite network linear counting, C10 bulk vs accessible modes, Dec2 C12 compliance absorption. No prior rare-reflection calculation found; full historical transcripts/receipts incomplete. No other files/gates/schedules changed.

## Model and derivation
PSI138 wheel: four rim vertices, hub, rim admittance 1, spoke admittance 2(1+e), e>=0; transit times tau log2 (spoke), tau log4 (rim), deliberately calibrated. Energy-normalized acoustic scattering S=2uu^T-I, u_i=sqrt(Y_i/sum Y), follows from pressure continuity and volume flow conservation. Rim special reflection R=(e/(2+e))²; spoke/rim transition C=2(1+e)/(2+e)²; normal reflection D=((1+e)/(2+e))²; other rim transition E=1/(2+e)². Hub probabilities all 1/4. R+2C=C+D+E=1.

Define dimensionless pressure s(q,e) by Perron root 1 of path moment matrix with weights P_ij^q exp(-s L_j/tau), q>=0, zero entries remain zero even at q=0. Rotation symmetry and positive Perron eigenvector reduce the full 16 arcs to H (incoming hub), A (rim from hub), B (rim from rim). With x=2^(-s), y=x² the matrix is [[0,4*(1/4)^q*x,0],[R^q*x,0,2*C^q*y],[C^q*x,0,(D^q+E^q)*y]]. At e=0, metric matching P_ij=exp(-L_j/tau)*v_j/v_i on support makes moment matrix at s=1-q diagonally similar to P. Therefore s(q,0)=1-q. For fixed q>0 matrix entries continuous in e, and strict monotonicity in s implies root continuity. q=0 is ideal support counting, s(0,e>0)=log6/(2log2); singular only in that limit.

Joint limit e=exp(-a), q=c/a, a→infinity: weak weight tends to w=exp(-2c); all other nonzero weights tend to 1. Eliminating the three Perron coordinates gives 1-(2+4w)y-8(1-w)y²=0, physical root y=2/[2+4w+sqrt((2+4w)²+32(1-w))], s=-log(y)/(2log2). At c=0 use detuned q=0. Root interpolates continuously from log6/(2log2) to 1 as c increases. No singularity at fixed positive q; no universal half exponent is selected. Moment pressure is not itself a finite detector cutoff.

## Direct observable
For monitored direction-resolved trajectories (or independent phase randomization between junctions in ensemble average), transitions are P=|S|². This is not unmonitored coherent dynamics. P doubly stochastic, uniform directed arcs stationary; reduced law pi=(1/4,1/4,1/2). P3=M(e,1,0); K=P3 with A→H entry R removed. Exact no-special-reflection probability in n steps pi K^n 1. Expected event count nR/4, so union bound Pr(any)<=nR/4. P3 primitive at e=0 (B self-loop and irreducible); near zero a uniform spectral gap persists. First-order perturbation of simple Perron eigenvalue gives lambda(K)=1-R*pi_A+O(R²)=1-R/4+O(R²), uniform remainder from gap. Spectral projector tends to stationary projection; other eigenvalues uniformly within unit circle. If nR→t, survival tends to exp(-t/4). Step timescale 4/R~16/e². In laboratory time average transit is (3/2)tau log2 (8 spoke arcs, 8 rim arcs). Uniform finite-chain mixing implies variance O(n) for accumulated time, so a deterministic-step sandwich proves survival tends to exp[-R t_phys/(6 tau log2)] on the rare-event timescale. Exact finite-time law is semi-Markov, not that exponential.

Coherent control: Householder S_e and S_0 obey ||S_e-S_0||=2 sqrt(1-(u_e·u_0)^2). Telescoping powers of unitaries gives ||(DS_e)^n-(DS_0)^n||<=n||S_e-S_0|| for same propagation phases D. Finite coherent wave observables continuous, interference can be linear in e while intensity is quadratic. Bench: detune spoke cross section holding lengths/fluid fixed; measure direct reflection intensity and monitored survival versus nR, and measure coherent phase response separately. Compare generic and golden delays; no arithmetic signature. Supports PSI138 obstruction to interpreting ideal support jump as physical transition. Not broad falsification of RH physics.

## Local execution
OPENBLAS_NUM_THREADS=1 python /tmp/psi139.py exit 0, first run all assertions passed. 41 pressure roots, 20 finite-chain survival comparisons, 2000 paired coherent propagation steps (4000 updates). Max matched pressure error 1.6653345369377348e-15; final crossover error .008000889789642085 (a=500, finite q); survival error 5.2597399838483216e-05; hazard ratio error .00010668503366415005; norm error 3.097522238704187e-14; operator distance error 1.0603497246908233e-16. c=.05,.2,.5,1,2,4 gives limit s=1.2619955205,1.1877985745,1.0971227085,1.0337532541,1.0044263667,1.0000806692. e=.001 hazard ratio .2499999843, survival error 5.6270590409e-9. Equal/golden/power/random time half-pressure gaps .00964722369,.000516631995,.000494993803,.005190340386. No distinguished golden ratio. Crossover log-domain weak weight avoids underflow at e=exp(-500). Replay below (same computations, output formatting omitted).
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigvals
rng=np.random.default_rng(139)
phi=(1+np.sqrt(5))/2; log2=np.log(2.)
def rho(M):return max(abs(eigvals(M)))
def parts(e):return (e/(2+e))**2,2*(1+e)/(2+e)**2,((1+e)/(2+e))**2,1/(2+e)**2
def M(e,q,s,L=(log2,2*log2)):
 R,C,D,E=parts(e);x,y=np.exp(-s*np.array(L));a=R**q if R else 0.
 return np.array([[0,4*.25**q*x,0],[a*x,0,2*C**q*y],[C**q*x,0,(D**q+E**q)*y]])
def pressure(e,q,L=(log2,2*log2)):
 return brentq(lambda s:rho(M(e,q,s,L))-1,-8,8,xtol=1e-13)
def crossover(c):
 w=np.exp(-2*c);y=2/(2+4*w+np.sqrt((2+4*w)**2+32*(1-w)))
 return -np.log(y)/(2*log2)
maxmatch=maxcross=0.;nroots=0
for q in [0,.01,.1,.25,.5,.75,1,1.5,2]:
 s=pressure(0,q);maxmatch=max(maxmatch,abs(s-(1-q)));nroots+=1
assert maxmatch<1e-12
for c in [.05,.2,.5,1,2,4]:
 errs=[]
 for a in [10,50,200,500]:
  e=np.exp(-a);q=c/a;R,C,D,E=parts(e);w=np.exp(q*(-2*a-2*np.log(2+e)))
  def mat(s):
   x=np.exp(-s*log2);y=x*x
   return np.array([[0,4*.25**q*x,0],[w*x,0,2*C**q*y],[C**q*x,0,(D**q+E**q)*y]])
  s=brentq(lambda s:rho(mat(s))-1,-8,8,xtol=1e-13);errs.append(abs(s-crossover(c)));nroots+=1
 assert errs[-1]<errs[0] and errs[-1]<.012
 maxcross=max(maxcross,errs[-1]);print(c,crossover(c),errs)
maxsurv=maxeig=0.;nprob=0
for e in [.1,.03,.01,.003,.001]:
 R,C,D,E=parts(e);P=M(e,1,0);assert np.max(abs(P.sum(1)-1))<1e-14
 pi=np.array([.25,.25,.5]);assert np.max(abs(pi@P-pi))<1e-14
 K=P.copy();K[1,0]=0;lam=rho(K);ratio=(1-lam)/R;maxeig=max(maxeig,abs(ratio-.25));errs=[]
 for t in [.1,1,4,10]:
  n=int(round(t/R));surv=pi@np.linalg.matrix_power(K,n)@np.ones(3);err=abs(surv-np.exp(-n*R/4));errs.append(err);nprob+=1
  assert err<2*R+2e-7
 maxsurv=max(maxsurv,max(errs));print(e,R,ratio,errs)
assert maxeig<.001
for name,L in [('equal',(1.,1.)),('golden',(1.,phi)),('power',(1.,2**.7)),('random',tuple(rng.uniform(.7,1.6,2)))]:
 h=pressure(0,0,L);r=pressure(0,.5,L);nroots+=2
 assert h/2-r>1e-5
 print(name,h,r,h/2-r)
maxnorm=maxop=0.;steps=0
q0=np.sqrt([.5,.25,.25]);S0=2*np.outer(q0,q0)-np.eye(3)
for e in [.1,.03,.01,.003,.001]:
 q=np.sqrt([(1+e)/(2+e),1/(2*(2+e)),1/(2*(2+e))]);S=2*np.outer(q,q)-np.eye(3)
 R=parts(e)[0];assert abs(S[0,0]**2-R)<1e-15
 delta=2*np.linalg.norm(np.cross(q,q0));err=abs(np.linalg.norm(S-S0,2)-delta);maxop=max(maxop,err);assert err<1e-14
 for name,D in [('equal',np.ones(3)),('golden',np.array([1.,phi,phi**2])),('power',np.arange(1,4)**.7),('random',rng.uniform(.7,2.,3))]:
  U=np.exp(1.7j*D)[:,None]*S;V=np.exp(1.7j*D)[:,None]*S0
  a=rng.normal(size=3)+1j*rng.normal(size=3);a/=np.linalg.norm(a);b=a.copy()
  for n in range(1,101):
   a=U@a;b=V@b;steps+=1;maxnorm=max(maxnorm,abs(np.vdot(a,a).real-1),abs(np.vdot(b,b).real-1));assert np.linalg.norm(a-b)<=n*delta+1e-12
assert maxnorm<1e-12
print(nroots,nprob,steps,maxmatch,maxcross,maxsurv,maxeig,maxnorm,maxop)
~~~
Limitations: selected topology, deliberate delay calibration, ideal nondispersive storage-free junction, monitored ensemble, finite floating-point checks and no independent lab/CI validation. Numerical coherent control is local three-port feedback, not full wheel; analytical telescoping bound applies to any fixed finite-dimensional unitary propagation. Pressure moments are not signed traces.

RESUME HERE: retire this ideal support-based autonomous prime generator. Next distinct test: multi-mode junction with independent transverse cutoff and frequency-dependent scattering derived from local Hamiltonian; test signed coherent returns across increasing channels without arithmetic input; check overlapping lanes. No substantial fundamental discovery or decisive broad falsification; no notification.
