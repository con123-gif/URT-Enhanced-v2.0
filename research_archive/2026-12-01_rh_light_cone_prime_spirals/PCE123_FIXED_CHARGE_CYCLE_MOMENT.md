# PCE123 — fixed-charge cycle equipartition versus cut-sector spectral bound
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and executed sandbox checks. P1/G1 OPEN. Manager audit requested. Resume PCE122 (d3425bbe29fbe39a87783500529f171f8bc28a34); its Gibbs mixture did not fix Gauss charges. PCE119 (e7026470c0487cd5d48335f3728c3c57ce4ed526) provided derivative spectral bound, not fixed-charge cycle decomposition. Earlier CONE_ENERGY.md (66f5f61a) static phase screening uses a different stiffness metric, not the present nonlinear inertia metric. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 84860041 tail M128, prior PCE122 and PCE119 read. Directory AGENTS absent. CI summary f2f54d6c PASS at f9ad71c, run 47734235502, unrelated to current certificate. Historical transcripts and auxiliary ledgers not exhaustively retrieved. No novelty priority claim. No older files, native gates, workflows, registry or schedules changed.

## Exact constrained equilibrium and physical discriminator
Use PCE119 all-mobile Hamiltonian H=-2 sum_e Re(g_e a_u* exp(i theta_e) a_v)+sum_e P_e²/(2 I_e), with connected finite simple graph and positive g,I. N=sum_v |a_v|²>0 fixed. B oriented incidence (source -1), J=Pdot=-2 Im(b), n_v=|a_v|², ndot=-BJ, Q=n+BP exactly conserved. Units as PCE119. Set D=diag(I), Y=D^(-1/2)P, R=B D^(1/2), L=RR^T, A=R^T L^+, C=Id-AR. C is orthogonal projection onto ker R, dimension d=m-n_vertices+1. Fixed Q with sum Q=N is allowed since R maps onto the sum-zero subspace. For every state on that charge surface,
Y=A(Q-n)+CY,
||Y||²=||A(Q-n)||²+||CY||².
The first term is the cut component; second is the inertia-normalized circulation. With fixed Q, beta>0, disintegrate the invariant fixed-N Gibbs law on Q. Equivalently impose independent n_vertices-1 linear charge constraints using delta functions on the momenta. Their coarea factor is constant (R restricted to its cut subspace is nonsingular) and norm restriction gives flat simplex measure in occupations and independent uniform wave phases. This explicitly defined conditional ensemble is invariant: Liouville flow preserves density and constraints; equivalently use the delta restriction and regular submersion on the norm shell. No ergodicity presumed.

The exact occupation density on simplex sum n=N is proportional to
exp[-beta (Q-n)^T L^+ (Q-n)/2] product_e I0(2 beta g_e sqrt(n_u n_v)).
Conditioned on occupations, gauge-invariant angles alpha_e have independent von Mises densities exp(2 beta g_e sqrt(n_u n_v) cos(alpha_e))/[2pi I0(...)]. Wave phases are uniform. For any orthonormal basis U of ker R, z=U^T Y is independent of all occupation and angle variables, Gaussian N(0,Id_d/beta). This is exact even for nonlinear Hamiltonian and spatially nonuniform inertia, couplings and conserved Q. Hence beta E||CY||²=d, independent of Q; the mean cut kinetic energy is instead determined by Q and occupations. The centered cut covariance is A Cov(n|Q) A^T. Full covariance of Y is C/beta + A Cov(n|Q) A^T. At beta->0 for fixed finite graph, I,g,N,Q, bounded simplex weights tend uniformly to 1 and occupation law tends to uniform simplex (Dirichlet(1,...,1) times N); thus centered cut covariance tends to N² A A^T/[n_vertices(n_vertices+1)] since A annihilates the constant vector. Cycle covariance diverges as C/beta. This separation is not a universal frequency ratio; it is equilibrium kinetic fluctuation equipartition in the actual constrained physical model.

Let f=c^T Y, j_f=c^T D^(-1/2)J=f_dot, c any fixed edge vector. In this stationary ensemble the spectral measures satisfy mu_j(domega)=omega² mu_f(domega), using mean-square derivative (bounded wave amplitudes, finite momentum moments). Consequently integral over omega != 0 of omega^(-2) mu_j(domega) = Var(f) - mu_f({0}) <= Var(f). In particular if c lies in the cut subspace, f=c^T A(Q-n) is a bounded occupation observable, so the inverse-frequency torque moment is <= (N²/4)[max_v(A^T c)_v-min_v(A^T c)_v]^2 at all beta. Proof: interval length of f is N times the range of A^T c, and variance <= range²/4. In the cycle subspace the upper bound is ||c||²/beta instead. Neither bound is claimed attained. For a cycle component, the zero-frequency momentum atom is not necessarily absent even at fixed Q: the uniform ring Bloch invariant orbit of PCE119 obeys I theta_ddot=-2g sin(k+theta) at unit occupations. A rotational pendulum energy above 2g gives one-direction winding and nonzero mean P=+/-2pi I/Trot; a stationary mixture of the two opposite running orbits has a nonzero centered momentum atom even though Q is identically the uniform vector. This example is a singular invariant orbit mixture, not the constrained canonical law. Thus even removing static charge contributions does not justify saturating a dynamical spectral sum rule. For the unconditional PCE122 Gibbs ensemble an additional exact lower bound on the centered momentum atom is Var(E[f|Q]), by orthogonal projection onto the invariant functions; cycle conditional mean vanishes. This is a lower bound, not a complete characterization of invariants.

Physical test: prepare ensembles with measured fixed wave norm, charges Q, temperature and calibrated rotor inertias. Measure the instantaneous kinetic covariance projected by U and A; alter temperature and charge preparation independently. Predicted total cycle kinetic energy is d/(2 beta) and is independent of Q; at high temperature the centered cut kinetic energy saturates to the finite graph-dependent value above. Simultaneously measure occupation and projected current; cut impulse over a finite interval is exactly -c^T A (n(t)-n(0)), and its stationary inverse-frequency spectral mass cannot exceed the corresponding bounded occupation variance. Tree graphs have d=0, so no independently fluctuating cycle momentum in this model. This distinguishes a genuine gauge-constrained dynamical sector from a zero-frequency ensemble contribution, without using primes, zeta, or golden scales. Lab equilibration, realizability, calibration and long-time spectral atom estimates remain open. No RH-specific physical law or prime spectrum generated.

## Executed receipt
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pce123.py, exit 0. Five vertices, seven edges (ring plus two chords, cycle dimension three). Three material profiles (uniform, generic inverse-power g and I, seeded random; no matched-total assumption), two beta values (.04,.4), two charges (uniform and [2,1.5,1,.5,0]), 40000 independent constrained Gibbs configurations each, total 480000 samples; 24 full nonlinear trajectories, 792 projected derivative evaluations (33 per trajectory). Exact-law rejection up to numerical floating-point: I0(x)<=exp(x²/4) by its series; sum over simple edges n_u n_v<=N²/2, charge penalty nonpositive. Conditional sampling verifies the stated Gaussian and angle laws and actual nonlinear conservation, not an independent physical equilibrium experiment. All assertions passed. Maximum empirical identity discrepancy 4.01650654264 SE (7-SE diagnostic not a simultaneous confidence theorem); maximum energy drift 1.61692099709e-8, charge drift 1.20355991839e-9, projection discrepancy 1.27897692437e-13, differential projection error 1.14214193658e-14. beta times cycle variance trace ranged [2.98024344,3.01358941], against exact 3. At beta=.04, uniform charge, cut variance traces uniform 1.05462321, power .48925876, random 1.07173800; at beta=.4: .90953737,.45585420,.90212088. Finite temperatures only, not a numerical asymptotic proof. No long-duration stationary spectral integration, spectral line statistic, or fixed-charge equilibration experiment executed. The projected impulse and spectral inequalities are analytical. Model, graph, controls, Q, temperature, seed and numerical tolerances investigator-selected without fitting. Independent audit and fresh CI not done.

## Executed replay
~~~python
import numpy as np
from scipy.special import i0e
from scipy.linalg import null_space
from scipy.integrate import solve_ivp
rng=np.random.default_rng(123); n=5; N=5.; M=40000
u=np.array([0,1,2,3,4,0,1]);v=np.array([1,2,3,4,0,2,3]);m=len(u)
B=np.zeros((n,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
profiles={'uniform':(np.ones(m),np.ones(m)), 'power':((1+np.arange(m))**(-.5),(1+np.arange(m))**.6), 'random':(rng.uniform(.6,1.4,m),rng.uniform(.6,1.4,m))}
maxz=maxH=maxQ=maxproj=maxfd=0.
for name,(g,I) in profiles.items():
 R=B*np.sqrt(I); Lp=np.linalg.pinv(R@R.T); A=R.T@Lp; U=null_space(R); C=U@U.T
 assert np.max(abs(C+A@R-np.eye(m)))<1e-12
 for beta in [.04,.4]:
  for Q in [np.ones(n),np.array([2.,1.5,1.,.5,0.])]:
   accepted=[];k=0;bound=beta**2*max(g)**2*N*N/2
   while k<M:
    x=rng.dirichlet(np.ones(n),size=20000)*N; y=(Q-x)@A.T
    c=2*beta*g*np.sqrt(x[:,u]*x[:,v]); w=np.sum(np.log(i0e(c))+c,axis=1)-beta*np.sum(y*y,axis=1)/2
    assert max(w)<=bound+1e-12
    z=x[np.log(rng.random(len(x)))<w-bound];accepted.append(z);k+=len(z)
   x=np.concatenate(accepted)[:M]; phi=rng.uniform(-np.pi,np.pi,x.shape); a=np.sqrt(x)*np.exp(1j*phi)
   th=rng.vonmises(0,2*beta*g*np.sqrt(x[:,u]*x[:,v]))+phi[:,u]-phi[:,v]
   cyc=rng.normal(size=(M,U.shape[1]))/np.sqrt(beta); Y=(Q-x)@A.T+cyc@U.T;P=Y*np.sqrt(I)
   err=max(np.max(abs(x+P@B.T-Q)),np.max(abs(Y@(np.eye(m)-C)-(Q-x)@A.T)));maxproj=max(maxproj,err);assert err<1e-11
   def check(z):
    global maxz
    score=np.max(abs(z.mean(0))/np.maximum(z.std(0,ddof=1)/np.sqrt(M),1e-13));maxz=max(maxz,score);assert score<7,score
   V=Y@U;cut=(Q-x)@A.T; check(V); check(np.einsum('bi,bj->bij',V,V)-np.eye(U.shape[1])/beta);check(np.einsum('bi,bj->bij',V,cut-cut.mean(0)))
   J=-2*np.imag(a[:,u].conj()*g*np.exp(1j*th)*a[:,v]);K=2*np.real(a[:,u].conj()*g*np.exp(1j*th)*a[:,v]);check(J);check(J*J-K/beta)
   for idx in range(2):
    def rhs(t,y):
     aa=y[:n]+1j*y[n:2*n];tt=y[2*n:2*n+m];pp=y[-m:];zz=g*np.exp(1j*tt);da=np.zeros(n,complex);np.add.at(da,u,1j*zz*aa[v]);np.add.at(da,v,1j*zz.conj()*aa[u]);j=-2*np.imag(aa[u].conj()*zz*aa[v]);return np.r_[da.real,da.imag,pp/I,j]
    t=np.linspace(0,8,513);sol=solve_ivp(rhs,(0,8),np.r_[a[idx].real,a[idx].imag,th[idx],P[idx]],t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
    aa=sol.y[:n]+1j*sol.y[n:2*n];tt=sol.y[2*n:2*n+m];pp=sol.y[-m:];xx=abs(aa)**2; yy=pp/np.sqrt(I[:,None]); zz=g[:,None]*np.exp(1j*tt);jj=-2*np.imag(aa[u].conj()*zz*aa[v]);H=-2*np.real(aa[u].conj()*zz*aa[v]).sum(0)+.5*np.sum(yy*yy,axis=0)
    eh=np.max(abs(H-H[0]));eq=np.max(abs(xx+B@pp-Q[:,None]));maxH=max(maxH,eh);maxQ=max(maxQ,eq);assert max(eh,eq)<1e-6
    for j in range(0,len(t),16):
     d=rhs(t[j],sol.y[:,j]);xd=2*np.real(aa[:,j].conj()*(d[:n]+1j*d[n:2*n]));e=np.max(abs((np.eye(m)-C)@(jj[:,j]/np.sqrt(I))+A@xd));maxfd=max(maxfd,e);assert e<1e-11
   print(name,beta,Q[0], 'cycle var',np.trace(np.cov(V,rowvar=False)), 'cut var',np.trace(np.cov(cut,rowvar=False)), 'scaled cycle',beta*np.trace(np.cov(V,rowvar=False)),flush=True)
print('max z,H,Q,projection,derivative',maxz,maxH,maxQ,maxproj,maxfd)
~~~
Only comments omitted from executed code.

RESUME HERE: fixed-charge cut/cycle kinetic fluctuation law and nonzero-frequency moment upper bounds now distinguished from static charge contribution; no universal frequency pattern. Do not repeat equilibrium covariance sweeps. Per board protected-frequency-ratio lane, next test exact reduced linear modes on a charge-fixed all-mobile graph under independent inertia perturbations, particularly whether any frequency ratios stay invariant outside purely symmetry-forced multiplicities. Require distinct physical observable. Manager audit via this note. No substantial RH-specific fundamental discovery or broad decisive falsification; no notification warranted.
