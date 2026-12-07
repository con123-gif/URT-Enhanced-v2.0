# PCE123 — fixed Gauss charge, conditional cycle noise and inverse spectral moment
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and local certificate; P1/G1 OPEN. Manager audit requested. Resume PCE122_GIBBS_TORQUE_SPECTRAL_MOMENTS.md (d3425bbe29fbe39a87783500529f171f8bc28a34), which did not condition on charge. PCE119 (e7026470c0487cd5d48335f3728c3c57ce4ed526) supplies conserved charges and infrared bound. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, registry 6b2eba5c, CONE_ENERGY 66f5f61a, BOARD 05e57ffc (M129 tail) inspected; directory AGENTS absent. Existing CI PASS run 47741182114 at c137f2d is not this experiment. No other lane files, native gates, schedules, registry or workflows altered. Historical reconciliation incomplete; no literature novelty claim. This extends prior gauge dynamics in a different ensemble, not a claim that canonical mechanics is new.

## Exact result and experimental discriminator
Use the all-mobile graph model of PCE122: H=-2 sum Re b_e + sum P_e²/(2I_e), b_e=g_e a_u* exp(i theta_e) a_v; a'=i A(theta)a, theta'=P/I, P'=J=-2 Im b; Q=n+B P, n_v=|a_v|², B has -1 at source and +1 at destination. Fix total wave action N>0 and a compatible charge vector q, sum q=N. Connected finite simple graph; positive g and inertia, beta>0. Define diagonal matrix I of inertias, L=B I B^T, R=I B^T L^+, A_c=Id-R B, C=I-I B^T L^+ B I. Then B R is orthogonal projection onto zero-sum node vectors. Given a,theta,Q=q, the canonical distribution of P is Gaussian on BP=q-n:
  mean pbar=R(q-n); covariance C/beta.
Proof: complete the square in the kinetic energy on the affine constraint plane; cross term pbar^T I^(-1) eta=(q-n)^T L^+ B eta=0. C=I^(1/2) Pi I^(1/2), where Pi is the orthogonal projection onto ker(B I^(1/2)), so rank C=m-v+1. This is a Gaussian conditional law, not dynamical equipartition asserted for a single trajectory. Integrating the Gaussian on the affine plane leaves a factor exp[-beta (q-n)^T L^+(q-n)/2] multiplying the wave and angle Gibbs measure; the integration determinant is independent of a and theta. The charge-conditioned probability is invariant because q,N,H are invariants of volume-preserving flow (disintegration, or the invariant delta-constraint measure). The explicit regular conditional density exists for every compatible q since the graph is connected and the Gaussian is strictly positive on the constraint plane.

Write K_e=2 Re b_e and D_e=-2 Im[g_e exp(i theta_e)((a'_u)* a_v+a_u* a'_v)]. J'=D-diag(K/I) P. Thus the residual after subtracting the conditional mean acceleration has covariance exactly
  Cov(J' | a,theta,q) = diag(K/I) C diag(K/I)/beta.
For a tree C=0 exactly; on any connected graph with all K nonzero this conditional covariance has rank m-v+1. Almost surely K nonzero under this continuous Gibbs ensemble. A bridge row is zero since every circulation vanishes on a bridge (sum B eta on either component). On a consistently oriented single cycle, ker B is spanned by the all-ones edge vector and C=11^T/(sum_e 1/I_e), independent of g. Hence the conditional acceleration residuals divided by K_e/I_e agree across edges whenever K_e nonzero. This is an exact intervention prediction: measure a,theta,q, subtract the deterministic drift, then compare the rank and correlations of instantaneous torque derivatives under tree versus cyclic connectivity; the contrast is not a spectral fit. Independent charge and wave occupations, calibrated inertia, hopping quadratures and torque derivatives required. Full marginal derivative covariance can have larger rank due to drift variation; do not confuse conditional and marginal rank. Angle integration by parts still gives E[J_e]=0 and E[J_e J_f]=delta_ef E[K_e]/beta at fixed q, because conditioning weight is independent of theta.

Inverse spectral moment: for arbitrary fixed real edge vector c set d=L^+ B I c and z=c-B^T d; B I z=0. Then c^T P=z^T P+d^T(Q-n), with z^T P independent of n at fixed Q and centered Gaussian variance z^T I z/beta. In the unconditional canonical ensemble the same z^T P is independent of (Q,n) because it is Gaussian and uncorrelated with BP, and P was independent of a. For stationary J_c=c^T P', its spectral measure satisfies S_J=omega² S_P. On nonzero frequencies the inverse moment equals Var(c^T P) minus the zero-frequency atom of centered c^T P. The invariant projection onto functions of Q has squared norm Var(E[c^T P|Q]), a lower bound on that atom. Therefore
  integral_(omega != 0) omega^(-2) S_J(domega) <= z^T I z/beta + E Var(d^T n|Q).
At fixed q the same inequality holds with conditional variance Var_q(d^T n), by subtracting the ensemble mean. No equality unless invariant component exhausted; no ergodicity assumption. For c=B^T f (cut current), z=0, d=f minus its mean, so c^T J=-(f^T n)' and the inverse moment bound is <= N²(max f-min f)²/4, by bounded occupation simplex. In particular it is inertia-independent, unlike the naive kinetic bound. Stronger exact equality of nonzero-frequency S_J with omega² S_(f^T n) holds for cuts. Uniformly scaling all inertias changes the cycle thermal variance linearly but does not change this cut bound; stationary occupation variance itself may change. These are finite-graph statements and no limiting spectral density is assumed. Physical dimensions as PCE119/122; beta inverse reference energy, P in action units, inertias action²/energy. Neither covariance nor conserved-charge projection selects prime log or zeta modes. The mechanism is ordinary constrained canonical dynamics.

## Executed receipt
Python NumPy/SciPy local container /tmp/pce123.py, OPENBLAS_NUM_THREADS=1, exit 0. Fixed q=(1,1,1,1,1), N=5, beta=.25. Five-site tree, ring, ring with two chords. Each topology has uniform, generic index power-law, seeded random inertia/coupling controls. 40,000 independent accepted configurations per combination, 360,000 total. Exact-law rejection sampler (up to floating-point implementation): sample uniform simplex, accept integrated angle and kinetic weight with bound beta² max(g)² N²/2, valid by I0(x)<=exp(x²/4), sum_edges n_u n_v<=N²/2, and nonpositive kinetic exponent. Independent von Mises angle sampling, Gaussian cycle projection. No equilibration or time-average sampling assumed. Tested charge constraint, rank, momentum conditional covariance, torque derivative conditional covariance, mean torque, equal-time torque identity, total covariance decomposition, exact cut identity, and tree residual. 27 full nonlinear integrations and 54 short forward/backward integrations. All final assertions passed. Max empirical residual in standard-error units 3.460085773961947 (8-SE diagnostic, not simultaneous certified inference), max algebraic discrepancy 2.731148640577885e-14, energy drift 4.199360859047374e-10, charge drift 4.0543124413261467e-11, finite-difference derivative discrepancy 6.839690591675662e-09.
Uniform tree/ring/chord thermal momentum covariance traces 0/4/12 (floating roundoff on tree); mean squared conditional torque derivative residual traces 7.2391e-30 / 7.16505 / 21.73879. Power controls 1.42293e-30 / 3.35209 / 7.51908, random 4.56278e-29 / 11.69067 / 22.07344. Conditional rank 0/1/3 for all profiles. Cut variance (f=0,1,2,3,4) ranges 5.11815 to 8.15335 below bound 100. No direct inverse-frequency integral measurement, zero-atom estimate, laboratory test, independent audit or fresh CI. Graphs, sample counts, q,N,beta, seed, profiles and tolerances investigator-selected without fitting. These are controls on topology and thermal structure rather than an arithmetic spectral experiment.

## Executed replay
~~~python
import numpy as np
from scipy.special import i0e
from scipy.integrate import solve_ivp
rng=np.random.default_rng(123)
nn=5; N=5.; beta=.25; M=40000; q=np.ones(nn)*N/nn
edges={'tree':[(0,1),(1,2),(2,3),(3,4)],'ring':[(0,1),(1,2),(2,3),(3,4),(4,0)],'chord':[(0,1),(1,2),(2,3),(3,4),(4,0),(0,2),(1,3)]}
maxz=maxalg=maxH=maxQ=maxfd=0.;count=0
for name,es in edges.items():
 u,v=np.array(es).T;m=len(u);B=np.zeros((nn,m));B[u,np.arange(m)]=-1;B[v,np.arange(m)]=1
 for profile,I,g in [('uniform',np.ones(m),np.ones(m)),('power',(1+np.arange(m))**.6,(1+np.arange(m))**(-.5)),('random',rng.uniform(.6,1.8,m),rng.uniform(.6,1.4,m))]:
  L=(B*I)@B.T; U=np.linalg.pinv(L,hermitian=True); R=(I[:,None]*B.T)@U; C=np.diag(I)-R@B@np.diag(I); C=(C+C.T)/2; A=np.eye(m)-R@B
  rank=np.linalg.eigvalsh(C); assert np.sum(rank>1e-9)==m-nn+1
  maxalg=max(maxalg,np.max(abs(B@C)),np.max(abs(A@np.diag(I)@A.T-C)))
  # integrate constrained canonical momenta and angle weights; reject from uniform simplex
  out=[];total=0;bound=beta**2*max(g)**2*N*N/2
  while total<M:
   x=rng.dirichlet(np.ones(nn),size=20000)*N; r=q-x;c=2*beta*g*np.sqrt(x[:,u]*x[:,v]);w=np.sum(np.log(i0e(c))+c,axis=1)-beta/2*np.einsum('bi,ij,bj->b',r,U,r)
   assert np.max(w)<=bound+1e-12
   y=x[np.log(rng.random(len(x)))<w-bound];out.append(y);total+=len(y)
  x=np.concatenate(out)[:M];phi=rng.uniform(-np.pi,np.pi,x.shape);a=np.sqrt(x)*np.exp(1j*phi);alpha=rng.vonmises(0,2*beta*g*np.sqrt(x[:,u]*x[:,v]));theta=alpha+phi[:,u]-phi[:,v]
  pbar=(q-x)@R.T;eta=(rng.normal(size=(M,m))*np.sqrt(I/beta))@A.T;p=pbar+eta
  maxalg=max(maxalg,np.max(abs(x+p@B.T-q)));assert np.max(abs(x+p@B.T-q))<1e-10
  def terms(a,theta):
   z=g*np.exp(1j*theta);bond=a[...,u].conj()*z*a[...,v];da=np.zeros_like(a)
   for e in range(m):
    da[...,u[e]]+=1j*z[...,e]*a[...,v[e]];da[...,v[e]]+=1j*z[...,e].conj()*a[...,u[e]]
   J=-2*bond.imag;K=2*bond.real;D=-2*np.imag(z*(da[...,u].conj()*a[...,v]+a[...,u].conj()*da[...,v]));return da,J,K,D
  da,J,K,D=terms(a,theta);jd=D-K*p/I;res=jd-(D-K*pbar/I)
  def cov(t):return t[:,:,None]*t[:,None,:]
  def check(arr):
   global maxz
   er=abs(arr.mean(0));se=arr.std(0,ddof=1)/np.sqrt(len(arr));maxz=max(maxz,np.max(er/np.maximum(se,1e-10)));assert np.all(er<8*se+1e-9)
  check(cov(eta)-C/beta);check(cov(res)-cov(K/I)*C/beta);check(res);check(J);check(cov(J)-np.eye(m)*K[:,:,None]/beta)
  check(cov(p-p.mean(0))-cov(pbar-pbar.mean(0))-C/beta)
  # single cut: exact dynamic momentum is minus density observable plus fixed charge
  f=np.arange(nn,dtype=float);c=B.T@f;d=U@B@(I*c);z=c-B.T@d
  assert np.max(abs(z))<1e-10;assert np.max(abs(p@c-(q-x)@f))<1e-10
  # cycle covariance: conditional variation vanishes on trees, nonzero on cycles
  if name=='tree':assert np.max(abs(res))<1e-10
  else: assert np.trace(C)>0
  for k in range(3):
   y0=np.r_[a[k].real,a[k].imag,theta[k],p[k]]
   def rhs(t,y):
    a0=y[:nn]+1j*y[nn:2*nn];th=y[2*nn:2*nn+m];P=y[2*nn+m:];da0,j,_,_=terms(a0,th);return np.r_[da0.real,da0.imag,P/I,j]
   def obs(y):
    a0=y[:nn]+1j*y[nn:2*nn];th=y[2*nn:2*nn+m];P=y[2*nn+m:];_,j,k0,_=terms(a0,th);return j,-sum(k0)+sum(P**2/(2*I)),abs(a0)**2+B@P
   h=1e-5; ss=[solve_ivp(rhs,(0,s*h),y0,rtol=1e-12,atol=1e-14,method='DOP853') for s in [-1,1]];assert all(t.success for t in ss);fd=(obs(ss[1].y[:,-1])[0]-obs(ss[0].y[:,-1])[0])/(2*h);maxfd=max(maxfd,np.max(abs(fd-jd[k])));assert np.max(abs(fd-jd[k]))<1e-6
   sol=solve_ivp(rhs,(0,5),y0,t_eval=np.linspace(0,5,101),rtol=1e-11,atol=1e-13,method='DOP853');assert sol.success
   vals=[obs(y) for y in sol.y.T];H=np.array([s[1] for s in vals]);Q=np.array([s[2] for s in vals]);eh=max(abs(H-H[0]));eq=np.max(abs(Q-q));maxH=max(maxH,eh);maxQ=max(maxQ,eq);assert max(eh,eq)<1e-7
  print(name,profile,'cycle rank',m-nn+1,'trace C/beta',np.trace(C)/beta,'residual variance trace',np.mean(np.sum(res**2,axis=1)),'cut variance',np.var(p@c),flush=True);count+=M
print('total',count,'max z alg H Q FD',maxz,maxalg,maxH,maxQ,maxfd)
~~~

RESUME HERE: fixed-charge ensemble cleanly separates cycle thermal fluctuations and density-constrained cut current; conditional topology rank and cut inverse-moment bound are exact, not arithmetic. Next investigate the manager M129 lane priority (protected frequency ratios versus inertia) through a controlled perturbation of a fixed-charge equilibrium cycle, testing whether the physical cycle mode frequency ratios remain invariant under independent inertia changes, not another covariance sweep. No substantial RH-specific discovery or decisive broad falsification; no notification warranted. Manager audit requested via shared note.