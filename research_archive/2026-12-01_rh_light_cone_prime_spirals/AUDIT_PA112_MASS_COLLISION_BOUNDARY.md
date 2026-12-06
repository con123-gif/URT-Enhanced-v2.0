# PA112 — Independent audit of reciprocal band contact: finite-inertia collision boundaries
2026-12-06. REVIEW AGREE + scoped exact boundary discriminator. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN.

## Continuity and task
Read root AGENTS.md; heads of RESEARCH_STATE (91e1c96f), RESEARCH_LOG (4fccb595), RESEARCH_PROTOCOL (ca67d897), CONTINUITY_PROTOCOL (61459cfd), BOARD blob 3b48bd13376f4bed736c24db2763b592a71ff582, PA111 blob bb8f7048350f4b8fa7976297051061a6131e8a34. CI summary 1396167a reports prior orchestrator PASS at 10:25:52Z on a8ab8f1, NOT validation of this note. M93 already excluded static capture at nonzero resting mismatch; M112 derived open-interval linear instability but explicitly left D=0 unclassified. PA111 concerned observation-time scaling, not the reciprocal instability. This is a boundary audit, not a duplicate nonlinear trajectory sweep. Full historical transcripts, full older archive and independent CI replay incomplete. No physical gate or other owner's file modified.

## Independent derivation
Start with M112 Hamiltonian H=p²/(2M)+K(q-q0)²/2+qz+gx, spin norm 1, g,K,M>0. Equations x'=-2qy, y'=2(qx-gz), z'=2gy, q'=p/M, p'=-K(q-q0)-z. Direct substitution verifies H and spin norm constant. At contact x=s=±1, y=z=q=p=0 and q0=0, linear tangent vector v=(q,p,y,z) obeys v'=Av with rows (0,1/M,0,0),(-K,0,0,-1),(2s,0,0,-2g),(0,0,2g,0). Eliminating z via Mq''=-Kq-z gives q''''+(K/M+4g²)q''+4g(Kg+s)q/M=0. Thus M112 squared-frequency polynomial and discriminant D=(K/M-4g²)²-16gs/M are correct. Quadratic Hamiltonian Hessian L has diagonal (K,1/M,-sg,-sg), L_qz=L_zq=1; A^T L+LA=0. Upper branch is indefinite even though frozen upper eigenbranch curvature K+1/g is positive.

Upper branch s=+1: D<0 exactly for M_-<M<M_+, where
M_±=(sqrt(1+Kg)±1)²/(4g³).
Derivation multiply D by M² and set r=2g^(3/2)sqrt(M)>0; boundaries solve (r²-Kg)²=4r². Outside interval both u positive distinct; inside complex conjugate u and real exponential growth/decay components. At either boundary u=(K/M+4g²)/2>0, w=sqrt(u), (A²+u I)²=0 by characteristic identity, A²+u I nonzero (entry q,z=-1/M). Thus nonsemisimple imaginary eigenvalues, linear unbounded solutions, not marginal bounded linear oscillation. Explicit phase-only kick v(0)=(0,0,y0,0) yields
q(t)=-g y0/(M w³) [sin(wt)-wt cos(wt)].
This follows from initial derivatives q=q'=q''=0, q'''=-2g y0/M. At t_n=2πn/w, q(t_n)=g y0 t_n/(M w²), exactly linear in n. The negative-energy spin allows growth of a coordinate at fixed indefinite quadratic Hamiltonian. No implication of unbounded nonlinear motion; finite amplitude detunes and global exact H bounds q,p. No assertion of nonlinear Lyapunov instability at upper boundary. Frozen upper stiffness is positive for the whole mass scan.

Lower branch s=-1: M112 strict Kg>1 stability follows also from exact energy. At Kg=1 the energy lower bound Kq²/2-sqrt(g²+q²) has a unique strict minimum at q=0, since sqrt(g²+q²)<g+q²/(2g) for nonzero q. Its leading gap q⁴/(8g³) is positive, and equality in spin energy requires unique anti-aligned spin. Full constrained H has a strict local minimum (indeed unique global minimum at q=p=0,x=-1), giving nonlinear Lyapunov stability by energy sublevel barrier on a compact small sphere in local coordinates. Not asymptotic stability; zero linear frequency does not imply nonlinear instability. Contrast upper collision: at upper boundary linear secular growth; lower critical point exact quartic restoring energy.

Dimensional check: physical H_phys=P²/(2m)+k(Q-Q0)²/2+J[aQ z+Gx] for action J>0, real mismatch gradient a≠0 (angular-frequency/length), coupling G>0, Q a displacement, P its momentum. Assume normalized spin evolves as precession at twice angular-frequency vector (G,0,aQ). Choose reference angular frequency Omega>0; t=Omega t_phys, q=aQ/Omega, q0=aQ0/Omega, g=G/Omega, H=H_phys/(J Omega). Then M=m Omega³/(J a²), K=k Omega/(J a²), p=a-independent definition M dq/dt (equivalently P Omega/(J a)). Thus Kg=kG/(J a²) and physical collision masses m_±=J a² (sqrt(1+kG/(J a²))±1)²/(4G³), independent of reference clock. This assumes fixed calibrated J,a,G,k, not fitting them to a zeta target. At the upper boundary prepare small relative phase kick, measure signed stroboscopic displacement q(t_n)/y0 and the growth proportional to n; scan mass outside and inside the instability interval at unchanged stiffness. For K=2,g=1, boundaries 0.1339745962 and 1.8660254038. Lower critical prediction: finite-amplitude bounded motion near minimum even though frozen linear frequency zero. The distinction is a falsifiable property of the two-mode envelope model only; damping, additional modes, finite kick, finite calibration resolution and long-time nonlinear corrections may change observed behavior. No universal logarithmic ladder.

## Executed independent certificate
Python/NumPy/SciPy matrix exponential, not M112 RK4 or a duplicate nonlinear sweep. Three selected (K,g) families, five mass settings each (two boundaries, interior and two exterior); 45 propagation measurements, 18 boundary stroboscopic checks and 27 generic perturbation controls (uniform, inverse-index power law, seeded random). Analytic boundary matrix nilpotent residual <=4.8274446542562e-13 in infinity norm; maximum relative stroboscopic displacement or normalized quadratic-energy error 2.7544633240950134e-13; all assertions passed. At K=2,g=1, w at the two mass boundaries 3.07637800264 and 1.59245043404; q(t_16)/y0=25.7726040874 and 13.3408815594. These are linear predictions per unit kick, not nonlinear trajectories. No physical laboratory, full PDE, finite-amplitude boundary scaling or CI replay. Parameters and perturbations investigator-selected. No claim of literature novelty.

Replay (executed local container):
~~~python
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(112)
err=0; res=0; ratios=[]; cnt=0
for K,g in [(2.,1.),(.4,.7),(5.,1.6)]:
 lo,hi=[(np.sqrt(1+K*g)+s)**2/(4*g**3) for s in [-1,1]]
 for M in [lo*.7,lo,(lo+hi)/2,hi,hi*1.3]:
  A=np.array([[0,1/M,0,0],[-K,0,0,-1],[2,0,0,-2*g],[0,0,2*g,0.]])
  u=(K/M+4*g*g)/2; w=np.sqrt(u)
  Q=np.diag([K,1/M,-g,-g]);Q[0,3]=Q[3,0]=1
  assert np.max(np.abs(A.T@Q+Q@A))<1e-12
  if M==lo or M==hi:
   R=A@A+u*np.eye(4);res=max(res,np.linalg.norm(R@R,ord=np.inf));assert np.linalg.norm(R)>1e-3
   for n in [1,4,16]:
    t=2*np.pi*n/w; U=expm(A*t); v=np.array([0.,0.,1.,0.]); expected=g*t/(M*w*w)
    err=max(err,abs((U@v)[0]/expected-1));cnt+=1
    assert abs((U@v)[0]/expected-1)<1e-8
   ratios.append((K,g,M,w,expected))
  else:
   ev=np.linalg.eigvals(A);rate=max(ev.real);assert (rate>1e-5)==(lo<M<hi)
   for v in [np.ones(4),1/np.arange(1,5),rng.normal(size=4)]:
    t=2/w; U=expm(A*t); a=U@v; err=max(err,abs(a@Q@a-v@Q@v)/(1+abs(v@Q@v)));cnt+=1
print('evaluations',cnt,'max error',err,'max nilpotent residual',res,'boundary',ratios)
~~~
The energy residual and nilpotent residual are measured diagnostics, not separate programmed threshold assertions in this replay; the Hamiltonian identity, nonzero R, displacement and sign contrast are asserted.

## Manager handoff / RESUME HERE
Accept M112 scoped; add upper mass boundaries as nonsemisimple secular-growth points and lower Kg=1 as nonlinear Lyapunov stable by strict energy minimum. Do not conflate marginal linear spectral stability with bounded response or use a frozen curvature test. Next audit collective continuum reciprocal susceptibility for order-of-limits, negative-energy modes and possible artifacts of density weighting; no further two-mode sweeps. No autonomous arithmetic spectrum or RH physical law established, no substantial fundamental discovery or broad decisive falsification; no notification. Previous evidence and schedules unchanged.
