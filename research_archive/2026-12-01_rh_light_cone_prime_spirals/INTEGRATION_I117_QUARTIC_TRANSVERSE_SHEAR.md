# I117 — finite-amplitude transverse shear in the reciprocal quartic chain
2026-12-06. WRITE-AHEAD / NOT VERIFIED. Board M118 (blob f420bad6) assigns this lane finite-amplitude departure from I116 synchronous orbit; I116 audited ACCEPT for analytic scope. P1/G1 OPEN. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board f420bad6, manuscript ee8a9bbd, obligations 7af2c366, I116 03ffcd68. Latest Cathedral CI 27fd357e (16:54Z) predates this test. Recovered conversation excerpts include original arithmetic cone, prime phases and M40 unit-circle Jordan shear, but not this finite-amplitude chain bound; not exhaustive. M118 gate parity is different, no duplication. I116 is source Hamiltonian, not a native Cathedral operator. No changes to protected records or schedules.
Task: compare equal-total-energy near-synchronous kicks in I116 against zero-bond independent oscillator control, uniform, inverse-power and seeded random positive quartic bonds. Derive nonlinear finite-time secular amplification bound via variation of constants against the uncoupled flow, not merely defective Floquet multipliers (M40 precedent). Test scaling at fixed physical times and at t proportional to epsilon^(-1/2), measure distance from synchronous subspace and bond energy, energy conservation, step refinement. Do not infer nonlinear Lyapunov instability from an infinitesimal Jordan block. No arithmetic inputs or fitted constants.
RESUME HERE: derive precise bootstrap, then run dimensionless physical Hamiltonian integration with independently calibrated quartic potential; checkpoint script and results, request manager audit. Integrate audited I116 into manuscript and obligations only.

## Exact finite-amplitude result (pending audit)
Use I116 dimensionless Hamiltonian H=sum(p_i^2/2+q_i^4/4)+sum b_i(q_(i+1)-q_i)^4/4, fixed N even and fixed finite nonnegative bonds, periodic indices. Onsite energy unit k0 a^2 and time unit sqrt(m/k0), as I116. Let synchronous q=Q(t), p=Q'(t), Q(0)=0, Q'(0)=sqrt(2)=v0, onsite energy 1. Its period P=4 K(1/2)/sqrt(2), with K using elliptic parameter m. Initial q_i=0, p_i=v0(1+epsilon a_i)/sqrt(1+epsilon^2), a_i=(-1)^i, 0<epsilon<1. Exactly H=N for every kick; mean-zero first-order transverse perturbation. Let R(t)=sqrt(mean_i (q_i-mean_j q_j)^2). Distinct physical observable from I116 kinetic variance: loss of synchronization measured at independently calibrated clock periods.

Linear tangent obeys y''+3Q^2 y=0 for every spatial direction (quartic bonds have zero Hessian at synchronous state). Scaling Q_v(t)=sqrt(v/v0) Q(sqrt(v/v0)t) gives derivative with respect to relative initial speed y=(Q+t Q')/2; at t=mP, y=v0 t/2 and y'=v0. Thus unit multipliers with nontrivial shear, not exponential instability. M40 already warned about this type of Jordan block; NEW scope here is a uniform finite-amplitude interval and sublinear-amplitude lower bound beyond a fixed-time linearization.

Theorem: for fixed N,b there exist A,C,c,epsilon0>0 such that, for 0<epsilon<epsilon0 and 0<=t<=c/sqrt(epsilon), the exact coupled flow z(t)=(q,p) and exact independent-oscillator flow r(t) from the SAME kicks obey
||z(t)-r(t)||_infty <= C epsilon^3 (1+t)^5,
||z(t)-Z_sync(t)||_infty <= A epsilon(1+t).
Moreover at t_epsilon=P floor(c/(P sqrt(epsilon))) for sufficiently small epsilon (reducing c if necessary), R(t_epsilon) is bounded above and below by strictly positive multiples of sqrt(epsilon). No claim of a nonzero limiting departure or nonlinear Lyapunov instability.

Proof: on any compact positive onsite-energy annulus of the scalar quartic oscillator, its time-u flow derivative is bounded by C0(1+|u|), uniformly in starting phase. Parameterize scalar states by energy and periodic phase (smooth invertible on compact annulus; nonzero energy gradient and nonvanishing flow), use the homogeneity frequency omega(e)=omega(1)e^(1/4), differentiate phase shift omega(e)u and bounded periodic coordinate map. Product independent flow Phi has same bound in max norm. Exact reference from velocity scaling and smoothness gives ||r(t)-Z_sync(t)||_infty <= A0 epsilon(1+t) for all t>=0. Bootstrap ||z-r||_infty<=A0 epsilon(1+t). On bootstrap interval each local energy remains in [1/2,2] for small enough epsilon and t<=c/sqrt(epsilon); the onsite energy function is uniformly continuous near the compact unit orbit. The vector field difference G(z) is zero in q components and cubic in neighbor differences in p components, so ||G(z(s))||<=C1 epsilon^3(1+s)^3 with C1 depending only on bonds and A0. Nonlinear variation-of-constants identity z(t)-Phi_t(z(0))=integral_0^t D Phi_(t-s)(z(s)) G(z(s)) ds follows by differentiating Phi_(t-s)(z(s)); the derivative estimate applies on the above onsite annulus for every s. Therefore ||z-r||<=C2 epsilon^3 integral_0^t (1+t-s)(1+s)^3 ds <= C epsilon^3(1+t)^5. For t<=c/sqrt(epsilon), ratio to epsilon(1+t) <=C(sqrt(epsilon)+c)^4; take c small enough and then epsilon small for strict improvement, closing bootstrap by continuity. This proves both bounds without assuming ergodicity, random phase, or linear validity at diverging times. For independent reference at strobe, Taylor expansion in relative speed uses bounded derivatives of periodic orbit and scaling, second derivative bounded C3(1+t)^2, and normalization correction O(epsilon^2). Thus r_q,i(mP)=epsilon a_i v0 t/2+O(epsilon^2(1+t)^2) uniformly while epsilon small. Centering is norm-nonincreasing in normalized Euclidean norm, hence |R(t)-epsilon v0 t/2|<=C3 epsilon^2(1+t)^2+C epsilon^3(1+t)^5. At t_epsilon~c/sqrt(epsilon), first error O(epsilon), second <= approximately C c^5 sqrt(epsilon), leading term ~v0 c sqrt(epsilon)/2. Choose c smaller once more to make the second error less than one quarter of leading; then epsilon small makes first less than one quarter. This proves finite-amplitude amplification from O(epsilon) initial transverse velocity mismatch to order sqrt(epsilon) transverse displacement, excludes a uniform-in-time Lipschitz bound relative to initial mismatch on this family, but does NOT exclude Lyapunov stability (departure itself vanishes). The result is not a universal saturation theorem, nor a new fundamental law. No arithmetic or RH inserted or generated.

Physical test: construct reciprocal oscillators with calibrated pure quartic onsite and neighbor restoring forces (linear stiffness must be measured, residual linear term can change shear), match total energy and alternating velocity mismatch; use uncoupled reference, flat, inverse-index and randomized bonds. Measure synchronized baseline period, spatial RMS displacement at integer periods and simultaneous total/bond energy. Vary mismatch by factors four: prediction for sufficiently small fixed scaled observation c is time multiplier two and RMS divider two, even though initial mismatch divider four. Compare profile dependence beyond early regime. Finite residual quadratic stiffness, damping, drive, frequency disorder and imperfect preparations invalidate exact assumptions; no laboratory data.

## Executed local numerical certificate
Container Python SciPy DOP853, 24 coupled cases (N=4,8; three positive bond profiles; epsilon=.01,.0025,.000625,.00015625) each integrated at two tolerances and max steps; 48 integrations, 24 analytic uncoupled reference evaluations per resolution. Same total initial energy, alternating kicks. Strobe samples through floor(4/(P sqrt(epsilon))) periods; early index floor(.75/(P sqrt(epsilon))). Numerical early c=.75 is investigator-chosen, not certified by abstract proof constants. All programmed assertions passed on first execution. P=5.244115108584239. Fine early ratio R/(epsilon*v0*t/2) .993339935–.998742607; coupled vs independent position RMS error normalized by linear prediction .00126114627–.00668070467. Fine peak sampled R/sqrt(epsilon) .976325338–1.11140657 across all cases; independent peaks 2.5951828–2.82746371. At smallest kick, coupled normalized peaks by N/profile: N4 uniform 1.02265386, power 1.097275, random 1.00254104; N8 uniform 1.02265386, power 1.11040593, random 1.01369039. Max fine strobe bond energy per site /epsilon^2 .772527799–.874993126 across cases. Maximum absolute sampled state refinement difference 7.594402749e-7, max relative energy discrepancy 1.316170317e-8 across both resolutions, fine max ~3.007e-11. Independent scalar reference evaluated analytically using elliptic functions. Uniform alternating mode for even sizes gives identical trajectories up to numerical precision, not independent size evidence. Both solvers use same method, no independent code replay; one random profile per size, no generic perturbations, continuous-time peak or long-time stability established; finite samples do not prove late-time saturation or scaling beyond theorem. No lab or CI validation. No new fundamental physics or decisive broad falsification.

Executed replay:
~~~python
import numpy as np
from scipy.special import ellipk,ellipj
from scipy.integrate import solve_ivp
K=ellipk(.5);P=4*K/np.sqrt(2);v0=np.sqrt(2)
EPS=np.array([.01,.0025,.000625,.00015625]);CS=(.75,4.)
def reference(v,t):
 A=np.sqrt(np.sqrt(2)*v);z=t[:,None]*A-K
 sn,cn,dn,_=ellipj(z,.5)
 return A*cn,-A*A*sn*dn
def rms(x):return np.sqrt(np.mean(x*x,axis=-1))
def centered(x):return x-x.mean(axis=-1,keepdims=True)
def integrate(N,b,eps,rtol,atol,max_step):
 a=(-1.)**np.arange(N);v=v0*(1+eps*a)/np.sqrt(1+eps*eps)
 M=int(np.floor(CS[-1]/(P*np.sqrt(eps))));ts=np.arange(M+1)*P
 def f(t,y):
  q,p=y.reshape(2,N);d=b*(np.roll(q,-1)-q)**3
  return np.r_[p,-q**3+d-np.roll(d,1)]
 sol=solve_ivp(f,(0,ts[-1]),np.r_[np.zeros(N),v],method='DOP853',rtol=rtol,atol=atol,max_step=max_step,t_eval=ts)
 assert sol.success
 q,p=sol.y.T.reshape(-1,2,N).transpose(1,0,2)
 e=(np.sum(p*p,axis=1)/2+np.sum(q**4+b*(np.roll(q,-1,axis=1)-q)**4,axis=1)/4)/N
 r,s=reference(v,ts)
 er=np.max(abs(e-1));assert er<3e-8
 early=int(np.floor(CS[0]/(P*np.sqrt(eps))));assert early>=1
 R=rms(centered(q));R0=rms(centered(r));D=rms(q-r);B=np.sum(b*(np.roll(q,-1,axis=1)-q)**4,axis=1)/(4*N)
 lin=eps*v0*ts/2
 assert abs(R0[early]/lin[early]-1)<.08
 assert R[early]/lin[early]>.75 and R[early]/lin[early]<1.10
 return np.array([R[early]/lin[early],D[early]/lin[early],R.max()/np.sqrt(eps),R0.max()/np.sqrt(eps),B.max()/eps**2,er]),q,p
mx=0;em=0
for N in [4,8]:
 for kind,b in [('uniform',np.full(N,.2)),('power',.2/(1+np.arange(N)/N)),('random',np.random.default_rng(117+N).uniform(.1,.3,N))]:
  for eps in EPS:
   c,q,p=integrate(N,b,eps,1e-9,1e-11,.15);f,Q,U=integrate(N,b,eps,1e-11,1e-13,.075)
   delta=max(np.max(abs(q-Q)),np.max(abs(p-U)));mx=max(mx,delta);em=max(em,c[-1],f[-1]);assert delta<2e-6
   print(N,kind,eps,'early ratio, correction ratio, peak/sqrt eps, independent peak/sqrt eps, max bond/eps^2, Eerr',*[f'{i:.9g}' for i in f],'ref',f'{delta:.4g}',flush=True)
print('MAX state refinement, energy',mx,em,'P',P)
~~~

RESUME HERE: ask manager to independently audit compact annulus flow derivative bound, nonlinear variation formula, bootstrap and centered strobe estimate, separately inspect numerical receipts. Avoid another shear sweep; next only if manager identifies a distinct physical observable, e.g. independently derive nonlinear slow exchange law including residual linear stiffness control, without claiming long-time stability from finite windows. P1/G1 OPEN. No notification.