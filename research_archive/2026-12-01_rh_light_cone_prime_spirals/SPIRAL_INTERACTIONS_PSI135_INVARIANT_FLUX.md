# PSI135 — invariant crossing flux removes tuned half-rate
2026-12-07. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact invariant measure and conditional limiting law; P1/G1 OPEN. Preflight AGENTS.md, state 91e1c96f head, log 4fccb595 head, protocol ca67d897, continuity 61459cfd, BOARD 60453fca (M149 tail), SPIRAL_INTERACTIONS 63cdcb79 opening; PSI133 commit 1c3e2461c05b96a8665178cae8497b37ed5498c1 and PSI134 e76071843f2dafb60cb28a5c5a36d86c7310ee86 full relevant patches. Dedicated folder AGENTS unavailable. Cathedral CI summary 0c1b4f9b reports previous PASS not this experiment. Full old ledgers, historic transcripts and all of long board not exhaustively recovered. M149 gravitational longitudinal instability distinct. No old project/registry/gate/workflow/schedule changes.

## Exact invariant flux, not an assumption of independent random phases

Use PSI133 autonomous H=(P²-sin² z)/2+(p^T p+q^T(D+C sin² z)q)/2, D=diag(w²), uniformly positive stiffness, take z modulo pi. This is the same periodic system (or one cell identified periodically). At E>0 its energy shell is compact and regular: a stationary point must have P=p=q=0 and sin z cos z=0, hence energy 0 or -1/2. On the oriented saddle crossing sections z=0, P=±sqrt(2(E-B0)), B0=(p²+|wq|²)/2<E. The natural crossing measure is canonical volume dq dp on each orientation: integrating |P| delta(H-E) dP cancels the energy-shell Jacobian. Equivalently the restriction of the symplectic form to either section is the canonical bath form, so the exact Hamiltonian first-return map preserves its volume on every smooth transverse branch. The two orientations together have finite total flux. Almost every point of this section returns in positive and negative time: apply finite-volume Poincare recurrence to a countable local flow-box cover, whose measure is crossing flux times time; returns to an open flow box imply another crossing of its section. Thus the full first-return map on both orientations is defined and invertible up to flux-null sets, and normalized flux is invariant. This is not proof of ergodicity, mixing or convergence from a single phase or a prepared circle. It does not require repeated crossings to be independent; every crossing of the stationary ensemble has this same marginal. Time-weighted sampling is a different measure.

Scale v=(q,p)/sqrt(E), L=diag(w1,w2,1,1), x=Lv/sqrt(2). The crossing ensemble has x uniform in the four-dimensional unit ball; for d oscillators the dimension is 2d, b=|x|² has density d b^(d-1) on [0,1], and direction u=x/|x| independent uniform on S^(2d-1). This replaces PSI134's specially prepared fixed radius and single phase circle. The incoming free rotation R(h(E,1-b)), h=log(4/sqrt(2E(1-b))), preserves this law exactly because LR(t)L^-1 is orthogonal for each t and t depends only on radius. Thus no phase resetting is needed to get this marginal.

Let S be PSI133's separatrix transfer, A=L S L^-1, det A=1. Outgoing limiting scaled bath energy Y=b Q(u), Q=|Au|². For 0<eps<1 the exact limiting band probability is
P(|1-Y|<eps) = E_u[min(1,((1+eps)/Q)^d)-min(1,((1-eps)/Q)^d)]
<= (1+eps)^d-(1-eps)^d.
Proof of bound: A preserves Euclidean volume (det=1); the preimage of the spherical annulus intersected with the incoming unit ball has at most the annulus's volume. For d=2 this is exactly <=4 eps. More generally a bounded absolutely continuous density on the incoming ball gives O(eps) by the same argument. The radial twist is volume preserving, so it does not spoil the bounded-density obstruction.

If A is not orthogonal, its squared singular values have product 1 and at least one is strictly >1 and one <1. Q=1 has zero sphere measure because it is a nonzero quadratic equation; the set Q>1 has positive sphere measure. Dominated convergence in the band formula (Q bounded below) gives P(|1-Y|<eps)~ c eps with c=2d E[1_{Q>1} Q^(-d)]>0. For orthogonal A, Y=b and the exact band probability is 1-(1-eps)^d~d eps. Hence full-dimensional stationary crossing flux gives exponent 1, even at oscillator parameters where the fixed-circle tangent ensemble of PSI134 gave exponent 1/2. A singular launch measure is required for that previous construction; this does not rule out all singular invariant measures.

Conditional on PSI133's compact-margin asymptotic, the actual first center-to-center gap after a saddle launch, centered by log(8/E), tends in distribution to -log|1-Y|. To see uniformity, first restrict b<=1-eta and |1-Y|>=eta. PSI133's proof applies to all bath vectors in this compact margin, not just one oscillator's phase: its Gronwall constants bound the full positive quadratic bath energy and Duhamel transfer. The excluded probabilities tend to zero as eta->0 by the exact radial law and annulus bound. Orthogonal free propagation preserves the law at each E. This proves distributional convergence by bounded continuous tests; equivalently couple initial x to a radius-dependent inverse rotation. The limiting delay survival is asymptotic to c exp(-t), with time in inverse saddle rate. It is NOT the total first-return time (which can include arbitrarily many reflections), nor a uniform far-tail bound at fixed E, nor proof of a spectral law for a long trajectory. In physical units rate is saddle rate lambda, and energy unit MR² lambda². Experimental discriminator: sample flux uniformly at a crossing, compare with PSI134's calibrated fixed-phase-circle ensemble at same stiffness; half exponent disappears in the full flux limiting law. No fitted constants, but g, stiffness, topology and detector chosen. No arithmetic frequency enters.

## Executed replay and controls
Local container OPENBLAS_NUM_THREADS=1 python /tmp/psi135.py exit 0. 24 matrix integrations, 12 profiles, two independent scrambled Sobol directional quadratures per profile (2^18 and 2^19 directions; 9,437,184 directional evaluations, radial probabilities integrated exactly). Golden, 2^.7, one seeded random ratio 1.9127021284355317 and integer 2, mixing/diagonal/free controls. Band/e at eps=1e-4: golden mix 1.8297677908, power mix 1.8297122602, random mix 1.8360272537, integer mix 1.8400293867, diagonal 1.9011–1.9035, free 1.9999. The two decades of band ratios approximate 10, not sqrt(10); no golden distinction. Predicted limiting reflection probabilities mix .08528788, .08526389, .08205194, .08000364 respectively; free zero. 204 autonomous launch integrations (each two segments), 12 candidate phase-energy pairs prospectively excluded at |1-Y|<.02, 24 observed reflections, all included branch signs agreed. 8 full-ball draws and 4 deliberately near-rim probes per physical profile, same draws at both energies, not an empirical stationary-return sample; only golden diagonal physically integrated, other diagonals are limiting transfer controls. Max symplectic residual 3.31346e-12, cutoff discrepancy 9.63596e-12, normalized quadrature difference .00048326534, coefficient discrepancy .00010410919, absolute energy error 1.01580e-13, centered delay prediction max error 5.58714e-5 at E=1e-5 and 2.58727e-5 at E=1e-7. No repeated-trajectory ergodicity test or independent solver/CI/lab validation. No new fundamental RH law or broad falsification. The exact invariant measure is conventional Hamiltonian mechanics, not a novelty claim.

Replay (local executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import qmc
from math import pi,sqrt,log
rng=np.random.default_rng(135)
ratios=[(1+sqrt(5))/2,2**.7,float(rng.uniform(1.2,2.5)),2.]
J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
def R(t,w):
 c=np.diag(np.cos(w*t));s=np.diag(np.sin(w*t));return np.block([[c,s/w[None,:]],[-s*w[None,:],c]])
def scatter(w,C,L):
 D=np.diag(w*w)
 def rhs(u,y):return (np.block([[np.zeros((2,2)),np.eye(2)],[-D-C/np.cosh(u)**2,np.zeros((2,2))]])@y.reshape(4,4)).ravel()
 s=solve_ivp(rhs,[-L,L],R(-L,w).ravel(),method='DOP853',rtol=2e-12,atol=2e-14,max_step=.12);assert s.success
 return R(-L,w)@s.y[:,-1].reshape(4,4)
def sphere(m,seed):
 a,b,c=qmc.Sobol(3,scramble=True,seed=seed).random_base2(m).T
 return np.array([np.sqrt(a)*np.cos(2*pi*b),np.sqrt(a)*np.sin(2*pi*b),np.sqrt(1-a)*np.cos(2*pi*c),np.sqrt(1-a)*np.sin(2*pi*c)])
def band(Q,e):return np.mean(np.minimum(1,((1+e)/Q)**2)-np.minimum(1,((1-e)/Q)**2))
def ev(f,d):f.direction=d;f.terminal=True;return f
def run(E,v,w,C,tol=3e-14):
 D=np.diag(w*w);b=.5*(np.sum((w*v[:2])**2)+v[2:]@v[2:]);assert b<1
 def rhs(t,y):
  z,p=y[:2];q=y[2:4];r=y[4:];return np.r_[p,np.sin(z)*np.cos(z)*(1-E*q@C@q),r,-(D+np.sin(z)**2*C)@q]
 kw=dict(method='DOP853',rtol=tol,atol=tol/100,max_step=.08)
 s=solve_ivp(rhs,[0,100],np.r_[0,sqrt(2*E*(1-b)),v],events=ev(lambda t,y:y[0]-pi/2,1),**kw);assert s.success and len(s.t_events[0])==1
 a=solve_ivp(rhs,[s.t[-1],s.t[-1]+120],s.y[:,-1],events=[ev(lambda t,y:y[0]-3*pi/2,1),ev(lambda t,y:y[0]-pi/2,-1)],**kw);assert a.success and sum(map(len,a.t_events))==1
 y=np.c_[s.y,a.y];z,p=y[:2];q,r=y[2:4],y[4:];H=(p*p-np.sin(z)**2)/2+E*(np.sum(r*r,axis=0)+np.sum((w[:,None]*q)**2,axis=0)+np.sin(z)**2*np.einsum('it,ij,jt->t',q,C,q))/2
 return (1 if len(a.t_events[0]) else -1),a.t[-1]-s.t[-1],max(abs(H-E))
u=sphere(18,135);uf=sphere(19,136);maxsym=maxcut=maxquad=maxcoef=maxH=0.;n=skipped=reflections=0;maxerr={1e-5:0.,1e-7:0.}
for j,ratio in enumerate(ratios):
 w=np.array([1.,ratio]);L=np.diag(np.r_[w,np.ones(2)]);Li=np.linalg.inv(L)
 for kind in ['mix','diag','free']:
  C=.45*(np.array([[0.,1.],[1.,0.]]) if kind=='mix' else np.diag([1.,-.5]) if kind=='diag' else np.zeros((2,2)))
  S=scatter(w,C,18);Sc=scatter(w,C,14);A=L@S@Li
  maxsym=max(maxsym,np.max(abs(S.T@J@S-J)));maxcut=max(maxcut,np.max(abs(S-Sc)))
  assert abs(np.linalg.det(A)-1)<1e-9
  Q=np.sum((A@u)**2,axis=0);Qf=np.sum((A@uf)**2,axis=0)
  e=1e-4
  if kind=='free':
   assert np.max(abs(Q-1))<1e-9;coef=2.
  else:coef=4*np.mean((Qf>1)/Qf**2)
  p=band(Q,e);pf=band(Qf,e);maxquad=max(maxquad,abs(p-pf)/e);maxcoef=max(maxcoef,abs(pf/e-coef))
  assert p<=4*e+1e-12
  assert abs(pf/e-coef)<.01
  ps=[band(Qf,x) for x in [1e-2,1e-3,1e-4]]
  print('PROFILE',ratio,kind,'coef',coef,'band/e',pf/e,'reflection',np.mean(1-np.minimum(1,Qf**-2)),'ratios',ps[0]/ps[1],ps[1]/ps[2])
  if kind=='diag' and j!=0:continue
  bdraw=np.r_[np.sqrt(rng.random(8)),np.full(4,.98)]
  V=sphere(4,200+j*3+['mix','diag','free'].index(kind))[:,:12]
  for E in maxerr:
   for b,x in zip(bdraw,V.T):
    v=sqrt(2*b)*Li@x;d=1-.5*np.sum((L@S@R(log(4/sqrt(2*E*(1-b))),w)@v)**2)
    if abs(d)<.02:skipped+=1;continue
    s,t,h=run(E,v,w,C);n+=1;reflections+=s<0;maxH=max(maxH,h)
    assert s==np.sign(d),(j,kind,b,E,d,s)
    maxerr[E]=max(maxerr[E],abs(t-log(8/(E*abs(d)))))
print('SUMMARY',n,skipped,reflections,maxsym,maxcut,maxquad,maxcoef,maxH,maxerr)
assert maxsym<1e-9 and maxcut<1e-8 and maxquad<.02 and maxcoef<.01 and maxH<1e-10 and maxerr[1e-5]<.04 and maxerr[1e-7]<.005
~~~

RESUME HERE: retire this finite-mode escape family as a generic arithmetic selector (not a universal no-go). Next pivot to an independently generated infinite-mode or increasing-size wave system: passive wave network with geometry-generated scattering lengths, test log spectral density, signed pair statistics and periodic-path primitive multiplicities versus random/power-law/geometric controls before comparing any zeta data. Check existing lane and manager notes for duplication; no prescribed prime frequencies. Manager audit requested of exact flux return invariance, radial averaging and distinction between centered first-gap law and global first-return tail. No notification warranted.
