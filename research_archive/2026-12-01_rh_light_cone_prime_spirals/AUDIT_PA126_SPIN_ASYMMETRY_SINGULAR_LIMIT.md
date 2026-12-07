# PA126 — asymmetric spin trimer: singular half-power exchange, not an RH threshold
2026-12-07. REVIEW + scoped physical discriminator; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. P1/G1 OPEN. Independent audit lane only, manager handoff here. Sources: BOARD.md blob bc5aad6b665167e869631c3e9ee20caa86d0b0c0, P-M126; PA125 commit 2870c6706749ee9870a16b68fc912bd697e30348. Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd inspected (state/log excerpts). CI summary d02398d8 reports PASS on earlier 590e576, not this certificate. Board searched for asymmetric trimer, unequal central bonds, Gram determinant and spin trimer; no equivalent result found there. Directory listing returned no usable entries; full historical conversations and auxiliary specialist records not recovered, no literature-priority claim. Prior M126 sources: https://arxiv.org/abs/cond-mat/0108213 and https://arxiv.org/abs/2201.11401 (manager cited; not independently read here). Distinct from certification's detector/ensemble measure lane: perturb central couplings, hold initial energy and total spin fixed, examine the singular exchange limit. No changes to manager board, integration files, old queue/gates/registry/workflows.

## Independent M126 audit: AGREE, scoped
For h=J C dot (A+D)+K A dot D and s'=grad_s h cross s, summing outer equations gives B'=J C cross B=J M cross B; C'=J B cross C=J M cross C. In the frame rotating with J M, A'= (K-J) B cross A (because D=B-A); analogous D equation. The bond oscillation amplitude is J times the two perpendicular lengths sqrt(1-b²/4) sqrt(1-c²). Nonzero amplitude is needed to identify the minimal period. At fixed h=-K, B dot C=-K b²/(2J), so m²=1+(1-K/J)b². Differentiating b/sqrt(1+(1-K/J)b²) gives positive derivative. Independent uniform outer orientations make b density b/2; c uniform independent conditional on B. Jacobian dh/dc=Jb cancels b giving 1/(4J). For |K|<J all b in (0,2) are on the target shell. At finite energy window, interval half-clearance is Jb-|K|b²/2 >= (J-|K|)b. Thus q(b)=1 above eps/(J-|K|); the uniform mixture identity yields the stated TV bound. Frequency is uniform, survival pi/(|K-J|p) above the minimum period; mean divergent in the zero-window ensemble, not individual temporal recurrence statistics. Equal bonds remove exchange, not lab rotation. Physical frequencies E0/S times dimensionless ones, energy E0 and work E0²/S. Accepted analytic scope, not independently replaying M126's trajectory/ensemble tests.

## New result: symmetry breaking creates order-one energy exchange on an inverse-square-root time
Take three classical unit spins, with the same Poisson law and physical units as M126. General isotropic energy h=J1 A dot C+J2 C dot D+K A dot D. Let a=J1-K, c=J2-K, d=a-c=J1-J2, assume a>c>0. (Here c is a coupling difference, not M126's angle cosine.) Prepare A=(1,0,0), C=(0,0,1), D=(-1,0,0), exactly independent of d. Thus total spin M=C(0), |M|=1, h=-K, even when J1 differs from J2. No external drive. Compare J1=J+d/2 and J2=J-d/2 at fixed J>K, with d>0 small. The d=0 control has B=0, no bond exchange at all. No arithmetic amplitudes, frequencies, fitted exponents or logarithmic time enter the model.

Let x=A dot C, y=C dot D, z=A dot D, V=A dot (C cross D). Direct cross-product differentiation gives x'=-c V, y'=a V, z'=-(a-c)V. Total spin and energy conservation give x+y+z=-1, J1 x+J2 y+Kz=-K, hence x=c q, y=-a q, z=-1+d q, q'=-V. The Gram determinant is exactly
 V²=1+2xyz-x²-y²-z²=2d q(1-a q)(1+c q).
The initial data give q(0)=q'(0)=0, but direct differentiation of V at the initial state gives V'(0)=-d, so q''(0)=d>0. Away from turning points the first integral gives q''=d(1-2d q-3ac q²); the same polynomial equation extends through the simple turning points by continuity. This is not the spurious constant solution obtained by taking only the first-order square-root equation at q=0. The allowed branch is 0<=q<=1/a; the first positive turning point is simple. The half-cycle time integral is finite at each endpoint, yielding the minimal period of the nonconstant bond x:
 P = 2 integral_0^(1/a) dq/sqrt(2d q(1-a q)(1+c q))
   = 4 K_ell(-c/a)/sqrt(2da),
where K_ell(m)=integral_0^(pi/2) [1-m sin²(theta)]^(-1/2)dtheta uses the parameter, not elliptic modulus. Substitution q=sin²(theta)/a gives the coefficient, including the return leg. x ranges from 0 to c/a and y from 0 to -1; z ranges from -1 to -1+d/a. All bond energies follow by multiplying the independently calibrated J1,J2,K. For d->0+ at fixed J>K, P sqrt(d) -> 4 K_ell(-1)/sqrt(2(J-K)), whereas max x ->1. Thus the limit of arbitrarily weak symmetry breaking is singular in observation duration: exact symmetry gives zero exchange forever; any positive contrast gives macroscopic redistribution after a delay proportional to d^(-1/2). No claim for negative contrast without swapping the outer labels, or for K=J. On a fixed finite time interval smooth dependence instead gives x=O_T(d), consistent with q''(0)=d. No uniform-in-time perturbative inference. This is an exchange frequency threshold scaling for a specifically prepared degenerate orbit, not an RH critical abscissa or universal half exponent. The initial preparation, not a thermalization mechanism, selects the singular trajectory.

Physical test: track three classical macrospins (all three orientations, not a common receiver), independently calibrate J,K and central contrast; prepare antiparallel outers orthogonal to central spin, monitor pair energies and |M|. At each nonzero contrast predict period and full excursion from the above equations, compare against exact symmetric control and generic power-law/random outer-coupling profiles. The physical period is S P/E0. Vary d at fixed J,K rather than fitting a time unit per run. Effects of preparation errors, unequal spin actions, anisotropy, damping, quantum fluctuations and field sources are outside this model; no laboratory realization or asymptotic noise tolerance asserted.

Further scope: for arbitrary isotropic couplings not all equal, fixed energy and fixed total spin impose two independent affine constraints on (x,y,z), so regular shape motion lies on a line with Gram determinant polynomial of degree <=3. A compact nonsingular periodic shape component has one recurrence period. For M!=0 and generic noncollinear configurations, after one shape period the complete orientation differs only by a rotation about the conserved M. This is because matching Gram matrices and triple-product sign determine an SO(3) rotation, which fixes M; rotational covariance repeats it each cycle. Therefore regular such trajectories are periodic or quasiperiodic with at most two generators in the frequency module (one shape frequency and one reconstructed rotation). The observation may contain infinitely many harmonics but cannot contain three rationally independent prime logarithms as exact spectral lines. Indeed an integer relation among log distinct primes exponentiates to a product of prime powers equal to one, which forces all exponents zero. This is restricted to regular isotropic three-spin trajectories, not separatrices, general many-body systems, anisotropic spins or ensemble spectra. No novel fundamental law or global RH conclusion.

## Executed local certificate
Container Python/SciPy /tmp/pa126.py, exit 0. 30 full nine-component trajectories (three material profiles x five contrasts x two refinement settings) and 12 independent reduced Gram ODE integrations; 2001 samples per full trajectory over two exact periods. No model parameter fitted to zeta. Uniform J=1,K=.5; power K=2^(-1.5); seeded random K drawn from [.15,.85]; contrast fractions d/(J-K)=0,.1,.02,.005,.001. K values are chosen material controls, not power-law spectra. At smallest nonzero fraction peak x=.9990004997501 in all profiles (prediction c/a); measured recurrence periods from analytic input P=234.4971733888,181.3739680714,138.6446856142 respectively, validated by the trajectory peak and return plus full reduced waveform. P sqrt(d) = 5.2435162023,4.6114901517,4.0318597993. Maximum full versus reduced bond discrepancy 3.520254013288805e-13, return residual 1.215083537762521e-13, peak residual 1.9872992140790302e-14, absolute conservation diagnostic 3.347322419244847e-13, full trajectory refinement discrepancy 4.5396955639098735e-10. Exact symmetric controls had zero x within tolerance. All programmed assertions passed. These are numerical diagnostics, not rigorous error bounds; the asymptotic period and amplitude follow analytically. No independent CI replay, no ensemble of random coefficients, no experimental measurement. Preparation and choice of coupling controls are investigator decisions. Only a scoped conventional mechanism for a half-power scale; does not constitute evidence for RH as physical law.

Executed replay:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
rng=np.random.default_rng(126)
profiles={'uniform':(1.,.5),'power':(1.,2**(-1.5)),'random':(1.,float(rng.uniform(.15,.85)))}
x0=np.array([[1.,0,0],[0,0,1],[-1.,0,0]])
maxerr=maxper=maxpeak=maxcons=maxref=0.;count=0
for name,(J,K) in profiles.items():
 a0=J-K
 for frac in [0.,.1,.02,.005,.001]:
  d=a0*frac;J1=J+d/2;J2=J-d/2;a=J1-K;c=J2-K
  P=4*ellipk(-c/a)/np.sqrt(2*d*a) if d else 40.
  t=np.linspace(0,2*P,2001)
  def f(t,X):
   A,C,D=X.reshape(3,3)
   return np.cross([J1*C+K*D,J1*A+J2*D,J2*C+K*A],[A,C,D]).ravel()
  def bonds(X):
   A,C,D=X.transpose(1,0,2);dot=lambda x,y:np.einsum('ij,ij->i',x,y)
   return dot(A,C),dot(C,D),dot(A,D)
  sols=[]
  for tol,step in [(2e-10,.25),(2e-12,.12)]:
   s=solve_ivp(f,(0,2*P),x0.ravel(),t_eval=t,rtol=tol,atol=tol/100,method='DOP853',max_step=step);assert s.success;count+=1;sols.append(s.y.T.reshape(-1,3,3))
  X=sols[1];x,y,z=bonds(X);ref=np.max(np.abs(X-sols[0]));maxref=max(maxref,ref)
  co=max(np.max(abs(J1*x+J2*y+K*z+K)),np.max(abs(X.sum(axis=1)-x0.sum(axis=0))),np.max(abs(np.sum(X**2,axis=2)-1)));maxcons=max(maxcons,co);assert co<2e-7 and ref<2e-6
  if d==0:assert np.max(abs(x))<1e-8;continue
  def g(t,Q):
   q,v=Q;return [v,d*(1-2*d*q-3*a*c*q*q)]
  ss=solve_ivp(g,(0,2*P),[0.,0.],t_eval=t,rtol=2e-12,atol=2e-14,method='DOP853',max_step=P/100);assert ss.success
  q=ss.y[0];err=max(np.max(abs(x-c*q)),np.max(abs(y+a*q)),np.max(abs(z+1-d*q)));maxerr=max(maxerr,err);assert err<2e-6
  peak=abs(x[500]-c/a);ret=abs(x[1000]);maxpeak=max(maxpeak,peak);maxper=max(maxper,ret);assert max(peak,ret)<2e-6
  print(name,frac,'P',P,'P sqrt(d)',P*np.sqrt(d),'peak',x[500],'pred',c/a,'err',err,'return',ret)
print('full integrations',count,'reduced',12,'max shape',maxerr,'return',maxper,'peak',maxpeak,'conservation',maxcons,'crossref',maxref)
~~~

RESUME HERE / manager handoff: M126 accepted within scope. Do not infer universal half behavior from the d^(-1/2) law; different conserved sectors and time limits have different observable scaling. Isotropic trimer rank obstruction persists even after removing equal central bonds on regular trajectories. Next test an interacting system with genuinely more internal degrees of freedom and independently generated primitive recurrence statistics; avoid additional trimer sweeps and duplicate specialist lanes. No notification-worthy fundamental discovery; P1/G1 remain OPEN.
