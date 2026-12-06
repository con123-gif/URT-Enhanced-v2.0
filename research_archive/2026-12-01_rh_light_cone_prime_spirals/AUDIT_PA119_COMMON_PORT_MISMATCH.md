# PA119 — finite-time robustness and nonuniform-in-time breakdown of common-port blindness
2026-12-06 | Independent Audit | REVIEW + scoped THEOREM | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

Preflight: AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd leading sections; latest Cathedral CI 179d32c2 (17:33:52 UTC, run 47677242070) predates this work. BOARD blob 5c6376dee06d9efff6b123f294122bc2ef6c6355 through M119, PA118 4060715a8, PA94 0d5f9f7b, PA33 16699440, X119 dc4dc8e9 inspected. PA13 exact guessed filename returned 404. Conversation recovery found SC117/118 and other receiver/finite-window precedents, not this exact bound; historical and auxiliary retrieval incomplete, no novelty priority claim. No old files, board, registry, gates, workflows or schedules changed.

## M119 independent audit: ACCEPT within stated assumptions
For incidence B of any undirected finite graph with oriented edges, B^T 1=0, so q=Q 1+r, Q=mean q, r perpendicular to 1, gives orthogonal kinetic and onsite potential split, and edge strain depends only on r. Thus identical unit masses and identical quadratic onsite terms imply Q''+Q=0, and H= n(Q'^2+Q²)/2+H_internal exactly. Under uniform force f, Q''+Q=f and H'=nf Q' by power balance; internally nothing changes due to that force. Gate reciprocal sign is negative max(x,0) (edge strain)^2 as derivative of half the stiffness times strain squared. Positive confining H yields bounded state at fixed energy, locally Lipschitz dynamics even at x=0, global unique solutions. Under continuous locally bounded forcing, energy grows at most quadratically in integral |f|, hence finite time existence. Frozen I+B diag(k) B^T eigenvalue 1 multiplicity equals component count: quadratic form zero iff equal coordinates across every positive edge. Ring component count max(1,r_open) for n>=3 correct. This is frozen wave block only, not full gate tangent. Common port misses orthogonal component translations. Original manager numerical assertions do not demonstrate permanent fragmentation; board explicitly corrects that. Independent solver below uses same basic graph but a different perturbation and does not claim exact replay of the original opening times.

## Physical prediction: manufacturing mismatch can lift blindness, but only with a finite-time signal budget
Use same Hamiltonian as M119, but replace onsite energy by sum (1+epsilon d_i)q_i²/2, where mean d=0, max |d_i|<=1, 0<=epsilon<1. All other terms positive, reciprocal; no external drive. E=H conserved. Then, identically even with time-dependent graph/gates,
Q''+Q= -epsilon mean(d_i q_i).
Write Q0(t) for the ideal common oscillator matching initial Q,Q', not the entire ideal trajectory. The two-dimensional state error z=(Q-Q0,Q'-Q0') is forced by (0,-epsilon mean(d_i q_i)) under orthogonal unit-frequency rotation. Variation of constants and Cauchy-Schwarz give
||z(t)|| <= epsilon t d_rms sqrt(2E/[n(1-epsilon)]),
where d_rms=sqrt(mean d_i²), since ||q||²<=2E/(1-epsilon). Holds for all t>=0, all reciprocal gate histories, all graphs, all finite initial states of energy E. For two trajectories sharing common initial data, bound the common-state difference by sum of their individual error budgets. For initial Q=Q'=0, the reference common quadratic readout n||z||²/2 divided by E is <=epsilon² t² d_rms²/(1-epsilon). In the mismatched system this readout is not a separately conserved or uniquely allocated physical energy. Bound measures displacement and velocity in reference units ell and ell*omega0, t dimensionless omega0*t_phys, epsilon is fractional squared-frequency spread, not fractional frequency. It is finite-time, not a uniform asymptotic suppression. Physical test: calibrate onsite frequencies, measure averaged displacement and velocity against reference oscillator, image contacts independently, compare alternating versus block preparations at matched energy. No fitted inputs or prime labels.

Sharp time scale obstruction: consider even n>=4 with all gates initially x=-1, p=0 (remain there because contact stiffness zero), d_i=s_i in {-1,+1} with equal counts, q_i=0, v_i=s_i. Then Q=Q'=0 initially, E=n/2, and w±=sqrt(1±epsilon). Exact
Q=(sin(w+ t)/w+ - sin(w- t)/w-)/2,
Q'=(cos(w+ t)-cos(w- t))/2.
At t*=pi/(w+-w-), phases differ by pi; hence Q'= -cos(w- t*), Q= -[1/w+ +1/w-] sin(w- t*)/2. The common readout norm tends to 1 as epsilon tends to zero, whereas t*~pi/epsilon. In this static fragmented control a vanishing mismatch produces order-one long-time common signal without any topology change. Therefore the time dependence of common-port power is not itself evidence of fragmentation even after breaking exact symmetry. No claim that every initial condition saturates the bound or that the coefficient pi is universal. The time scale is sharp in order only; ordinary beating, not arithmetic discovery.

## Executed independent experiment
Local container Python NumPy/SciPy DOP853, 96 integrations (48 distinct preparations, two tolerances), each sampled at 1001 times over [0,10]. Flat balanced binary, centered increasing power profile, and seeded random mismatch; gate mass profiles uniform, power and random respectively. n=6,8, alternating/block initial velocity signs, epsilon=0,.001,.01,.05. All assertions passed. Max relative energy discrepancy 3.391069280929471e-9, max actual/bound ratio over nonzero mismatch 0.44834251927713953, max coarse/fine common state component discrepancy 8.463357889509915e-9. Max common-state error ranges:
epsilon 0: 9.21828856e-16 to 3.91729514e-14;
.001: 1.60664837e-7 to .00575227116;
.01: 1.61059398e-5 to .05754969232;
.05: .00042715490 to .28758019234.
Seven of twelve configurations at each epsilon attained full opening at a sampled time. No inference about permanent opening. Exact static beat controls at epsilon .1,.01,.001,.0001 gave times 31.37653326,314.15533825,3141.59226089,31415.92649666, and readout norms 1.003754244,1.0000375004,1.000000375,1.00000000375. No time integration of long beat needed; exact formula evaluated.
Limitations: selected constitutive law and mismatch, finite ring, calibrated dimensionless receiver, no event localization, independent CI/lab replay, no generalization to nonlinear onsite or active forces. Tolerances, seeds, material profiles, amplitudes chosen by investigator. Numerical values are checks of scoped analytic bound, not proof of novel physical law.

Executed certificate (Python):
```python
import numpy as np
from scipy.integrate import solve_ivp
def run(n,kind,pattern,eps,tol):
 j=np.arange(n);rng=np.random.default_rng(119+n)
 d={'flat':np.where(j%2==0,1.,-1.),'power':(j+1.)**.5,'random':rng.uniform(-1,1,n)}[kind];d=d-d.mean();d/=np.max(abs(d));dr=np.sqrt(np.mean(d*d))
 mass={'flat':np.ones(n),'power':(j+1.)**.5,'random':rng.uniform(.5,2,n)}[kind]
 s=np.where(j%2==0,1.,-1.) if pattern=='alt' else np.where(j<n//2,1.,-1.)
 q=np.full(n,.1);v=3*s;x=np.ones(n);p=np.zeros(n);y0=np.r_[q,v,x,p]; E=n*(9+.01)/2
 def fun(t,y):
  q,v,x,p=y.reshape(4,n);w=np.maximum(x,0);g=q-np.roll(q,-1);a=w*w*g
  return np.r_[v,-(1+eps*d)*q-a+np.roll(a,1),p,(-x*(x*x-1)-w*g*g)/mass]
 t=np.linspace(0,10,1001); sol=solve_ivp(fun,(0,10),y0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 q,v,x,p=sol.y.reshape(4,n,-1);g=q-np.roll(q,-1,axis=0)
 energy=.5*np.sum(v*v+(1+eps*d[:,None])*q*q+np.maximum(x,0)**2*g*g+mass[:,None]*p*p,axis=0)+.25*np.sum((x*x-1)**2,axis=0)
 z=np.stack([q.mean(axis=0)-.1*np.cos(t),v.mean(axis=0)+.1*np.sin(t)])
 amp=np.linalg.norm(z,axis=0);bound=eps*t*dr*np.sqrt(2*E/(n*(1-eps)))
 assert np.max(amp-bound)<1e-8
 return np.max(abs(energy-E))/E, np.max(amp), np.max(amp[1:]/bound[1:]) if eps else 0, np.max(np.sum(x<=0,axis=0)), z
def cert():
 me=mr=mf=0.;data=[]
 for n in [6,8]:
  for kind in ['flat','power','random']:
   for pat in ['alt','block']:
    for ep in [0,.001,.01,.05]:
     a=run(n,kind,pat,ep,2e-9);b=run(n,kind,pat,ep,2e-11)
     me=max(me,b[0]);mr=max(mr,b[2]);mf=max(mf,np.max(abs(a[4]-b[4])));data.append((ep,b[1],b[3]));assert b[0]<1e-7 and np.max(abs(a[4]-b[4]))<1e-7
 for ep in [0,.001,.01,.05]:
  v=[x for x in data if x[0]==ep];print(ep,'amplitude range',min(x[1] for x in v),max(x[1] for x in v),'full fragmentation cases',sum(x[2]==6 for x in v[:6])+sum(x[2]==8 for x in v[6:]))
 print('MAX energy error, bound ratio, refinement',me,mr,mf)
 for ep in [.1,.01,.001,.0001]:
  wp,wm=np.sqrt(1+ep),np.sqrt(1-ep);t=np.pi/(wp-wm);Q=(np.sin(wp*t)/wp-np.sin(wm*t)/wm)/2;V=(np.cos(wp*t)-np.cos(wm*t))/2;R=np.hypot(Q,V);print('beat',ep,t,R);assert abs(R-1)<.01
cert()
```

Manager handoff: finite-time common-port contrast cannot be assumed topology-sensitive just because mismatch is present. Compare measured contrast to mismatch budget and independently image contacts; a static beating control is necessary even at long observation times. Distinguish fixed-time and long-time limits. No evidence of autonomous prime-log or RH spectrum; not a decisive falsification of broader hypothesis. Next audit: distinct nonuniform ports and topology identifiability, rather than more common receiver tuning. Preserve prior evidence and schedules.
