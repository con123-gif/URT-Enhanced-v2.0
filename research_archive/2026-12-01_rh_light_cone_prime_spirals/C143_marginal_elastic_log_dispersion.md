# C143 — marginal distance coupling produces a logarithmic dispersion, but not a selected arithmetic spectrum
2026-12-07. Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped asymptotic and finite simulation); P1/G1 OPEN. Manager handoff for audit, not a discovery notification. Prior C142 (82e2575437186e90a92419ce248b6c1558ced7be) tested thermal clustering; this is a different physical model. M139 board (1821ac9cd30340fb7fa0f330eb0f00c07eefcc58) retains M127/M128 assignments, previously completed by C131/C132. Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (initial sections), recent commits and M139 diff. Latest pre-run Cathedral CI PASS at 4727329, run 47832888123, unrelated to this calculation. Historical commit searches long-range, Kac, marginal spring: PSI86 (0a8840ba3997187a667579be1993184dea4e76b9) uses recursive spring trees, not normalized ring distance couplings; AS128, PA102, SC44 concern other physical settings based on commit titles. Not an exhaustive literature or historical search. No changes to protected files or schedules.

## Hypothesis and physical test

Can an independently specified conservative distance-dependent spring medium yield a logarithmic normal-mode spectrum without arithmetic inputs? Odd ring N=2R+1, equal masses M, pitch a, pair springs at distance r pitches with stiffness K_r=K r^(-p)/(2 sum_{s=1}^R s^(-p)), for p>=0. H=sum_j M v_j^2/2 + sum_{j,r} K_r (q_{j+r}-q_j)^2/2; every unordered bond is counted once. Positive Hamiltonian, exact conserved energy and total momentum. K is the fixed total stiffness incident on each site, not a fitted spectrum. Time unit sqrt(M/K), dimensionless eigenvalue lambda=omega^2 M/K. The model uses instantaneous long-distance springs; it is not a causal relativistic medium. A real implementation must account for propagation delays and material constraints.

Fourier modes m=0,...,N-1 have lambda_m=1-sum_{r=1}^R r^(-p)cos(2 pi m r/N)/sum_{r=1}^R r^(-p). The trace per site is exactly 1. No primes, golden parameters or zeta modes inserted. Test m=floor(N^alpha), 0<alpha<1, and compare p across the marginal exponent.

At p=1, write theta=2 pi m/N and H_R=sum 1/r. The ordinary convergent cosine series at theta not multiple of 2pi has sum -log(2 sin(theta/2)) for 0<theta<2pi (Abel limit of -log(1-z), followed by Dirichlet convergence). Finite-sum tail magnitude <=1/[(R+1)sin(theta/2)] by summation by parts using geometric partial sums and decreasing 1/r. Therefore
lambda_m = 1 + log(2 sin(pi m/N))/H_R + epsilon,
|epsilon| <= 1/[(R+1) sin(pi m/N) H_R].
Since H_R=log N+gamma_E-log 2+o(1), this implies lambda_floor(N^alpha) -> alpha. Equivalently omega/sqrt(K/M) -> sqrt(alpha), not log m itself. A logarithmic law in squared frequency appears only after accounting for the system-size-dependent offset and normalization. In particular raw fixed pair coefficient K0/r instead of normalization produces divergent incident stiffness ~2 K0 log N.

For 0<p<1, split the cosine sum at floor(1/theta): early terms O(theta^(p-1)), later terms same bound by Dirichlet partial sums. Divide by sum r^-p of order N^(1-p), giving O(m^(p-1)) -> 0, hence lambda -> 1. For p=0 the exact nonzero-mode lambda=N/(N-1). For p>1, summability and dominated convergence at theta->0 give lambda->0. Thus the intermediate log scaling is specific to the assumed marginal exponent in this family, not selected dynamically. For randomly permuted p=1 distance weights the stiffness multiset and trace are preserved but geometry is lost. For m nonzero, expected lambda=N/(N-1), using sum cos=-1/2. With a_r=(1/r)/H_R, the random weighted cosine sum has variance (sum(a_r-1/R)^2) sum(cos_r-mean)^2/(R-1) <= R/(R-1) sum a_r^2 = O(1/log^2 N). Hence randomized lambda tends to 1 in probability rather than alpha. This is a translation-invariant distance-weight permutation, not independent random bonds.

Bench discriminator: independently calibrate total stiffness and distance law, excite spatial Fourier profiles at fixed subextensive mode ranks across ring sizes, measure squared frequencies, compare with exact finite correction and equally weighted or randomized-distance rings. Do not fit the exponent to spectral observations. This is a conventional marginal-summability mechanism, not evidence for arithmetic dynamics. It supplies no zeta-level spacing, fundamental alpha=1/2 selector, microscopic causal mediation or absolute time unit.

## Executed results
Local container Python NumPy/SciPy, seed 143, single BLAS thread. 15 deterministic and 48 shuffled large-ring FFT spectra, plus 18 small-ring independent dense eigensystem/direct cosine sum crosschecks and 18 independent site-space DOP853 integrations against Fourier evolution. Equal-energy opposite adjacent impulses, zero initial total momentum. All final assertions passed. Max eigensystem discrepancy 2.88658e-15, max sampled absolute energy defect relative to H0=1 3.07984e-9, max absolute trajectory discrepancy 1.61205e-9.

At N=262145, alpha=(.25,.5,.75), m=(22,512,11585):
p=0: (1.00000381,1.00000381,1.00000381)
p=.5: (.92654315,.98636444,.99872814)
p=1: (.38939451,.64399673,.89608016)
p=1.5: (.01996145,.10439405,.50149404)
p=2: (.00049886,.01169123,.25343695)
random permutation p=1, 16 draws: mean (1.01527333,1.01638307,.99525106), std (.06144082,.07501108,.05663920).
At N=1025 and 16385, p=1 rows (.48813546,.76082506,1.00764226) and (.42959170,.68562279,.93729935).
Finite-correction max errors N=1025,16385,262145: 5.81095565e-4,8.69012361e-5,1.69148244e-5, each below respective analytic tail bounds .018661267,.006035658,.002341057.
First run failed an investigator-selected assertion that the asymptotic limit should already be within .08 at N=262145. Do NOT claim this convergence tolerance passed: actual error .14608. Replaced the inappropriate asymptotic finite-size assertion with an analytic finite-N tail bound (not a relaxed tolerance). Slow logarithmic convergence is physically material. Finite-size offset explains the failure.

Limitations: prescribed exponent and size normalization, nonlocal instantaneous springs, ideal harmonic dynamics, selected sizes and seed, finite integration, floating point, no independent CI or lab replay. No broad RH-as-physics falsification or substantial fundamental discovery. Next: do not repeat passive ring spectra; ask whether a causal local mediator produces the same marginal distance law and finite total stiffness without size-dependent tuning. Manager to audit asymptotics, energy normalization and random-control variance. No notification.

## Executed replay (final)
~~~python
import numpy as np
from scipy.linalg import circulant
from scipy.integrate import solve_ivp
rng=np.random.default_rng(143)
A=np.array([.25,.5,.75]); ps=[0.,.5,1.,1.5,2.]
def kernel(N,p,shuffle=False):
 r=np.arange(1,(N+1)//2,dtype=float);w=r**(-p)
 if shuffle:w=rng.permutation(w)
 w=w/(2*w.sum());return np.r_[1.,-w,-w[::-1]]
def spec(c):
 l=np.fft.rfft(c);assert max(abs(l.imag))<1e-12;assert min(l.real)>-1e-12;return l.real
for N in (1025,16385,262145):
 m=np.floor(N**A).astype(int)
 for p in ps:
  c=kernel(N,p);l=spec(c);print('spectrum',N,p,m,l[m], 'trace',np.mean(np.fft.fft(c).real))
  assert abs(np.mean(np.fft.fft(c).real)-1)<1e-12
  if p==1:
   R=(N-1)//2;H=np.sum(1/np.arange(1,R+1,dtype=float));z=np.sin(np.pi*m/N)
   pred=1+np.log(2*z)/H;bound=1/((R+1)*z*H)
   assert np.all(abs(l[m]-pred)<=bound+1e-12)
   print('finite correction',N,'max error',max(abs(l[m]-pred)), 'max bound',max(bound))
 for p in (1.,):
  out=np.array([spec(kernel(N,p,True))[m] for i in range(16)])
  print('shuffled',N,out.mean(0),out.std(0))
err=drift=traj=0.
for N in (33,65,129):
 for p,shuffle in [(0,False),(.5,False),(1,False),(1.5,False),(2,False),(1,True)]:
  c=kernel(N,p,shuffle);L=circulant(c);l=spec(c);eig=np.linalg.eigvalsh(L)
  target=np.sort(np.r_[l,l[1:]])
  err=max(err,max(abs(eig-target)));assert err<1e-12
  r=np.arange(1,(N+1)//2);direct=2*(-c[r])@(1-np.cos(2*np.pi*r[:,None]*np.arange((N+1)//2)/N));assert max(abs(direct-l))<1e-12
  q0=np.zeros(N);v0=np.zeros(N);v0[0]=1;v0[1]=-1
  def f(t,y):return np.r_[y[N:],-L@y[:N]]
  times=np.linspace(0,25,11);s=solve_ivp(f,[0,25],np.r_[q0,v0],t_eval=times,rtol=1e-10,atol=1e-12,method='DOP853');assert s.success
  om=np.sqrt(np.maximum(l,0));vhat=np.fft.rfft(v0)
  for t,y in zip(times,s.y.T):
   q,v=y[:N],y[N:];refq=np.fft.irfft(vhat*t*np.sinc(om*t/np.pi),n=N);refv=np.fft.irfft(vhat*np.cos(om*t),n=N)
   traj=max(traj,np.max(abs(q-refq)),np.max(abs(v-refv)));drift=max(drift,abs(.5*(v@v+q@L@q)-1));assert abs(v.sum())<1e-10
assert traj<1e-8 and drift<1e-8
print('max eig',err,'energy',drift,'traj',traj,'all assertions passed')
~~~
