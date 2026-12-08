# P-G150 — Nonlinear internal charge, local continuity and a purity-production discriminator
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic model; P1/G1 OPEN. Independent audit pending. No notification: not a decisive falsification of the broad RH-as-physics hypothesis.

Preflight: root AGENTS.md, leading RESEARCH_STATE and RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD (blob dfd032f042b0a85b4a1e31b21a49a5e288734e1b, latest M150), PRIME_GEOMETRY (c633efb86fb11afc81cf054021b7eac90838d17e), exact PG149 commit 1057a8e42f2f4c5c3cb95547e5cb92962a16278c read. PG149 was finite-range averaged quadratic resolution, not a nonlinear local charge result. Board and main geometry file searched for Manakov, Schmidt, Gram conservation, spin-independent, non-Abelian charge terms; prior binary counterflow and mixing studies are distinct. Root CI summary 16668b0093617e1c23275ec32bea835a46359051 reports earlier PASS at 8ee20b4, not this work. Full historical conversations, all auxiliary peer files and literature priority not established. Separate project only; no changes to board, prior files, gates, schedules or protected workflows.

## Independent Hamiltonian and local charges
Take N sites, M internal components, complex amplitude matrix A (rows a_j), and Hermitian common hopping K (in experiment real graph Laplacian). Let B be a fixed dimensionless Hermitian internal material anisotropy, n_j=a_j a_j^*, m_j=a_j B a_j^*. In units with action one, the frequency Hamiltonian is
H=tr(A^* K A)+(g/2) sum n_j^2+(epsilon/2) sum m_j^2,
i dot A=K A+g diag(n) A+epsilon diag(m) A B.
A is dimensionless and K,g,epsilon have units of angular frequency in this normalization, physical energy is a fixed action unit times H. This is an autonomous nonlinear conservative multicomponent lattice (e.g. polarization or spin-component coupled modes); coefficients are chosen controls, no arithmetic spectrum. H and total action S=tr Q, Q=A^* A, are conserved. Work in the basis diagonalizing B. Define Q_j=a_j^* a_j and Z=sum m_j Q_j. Direct differentiation gives
dot Q_j=sum_k i(K_kj a_k^* a_j - K_jk a_j^* a_k)+i epsilon m_j [B,Q_j],
dot Q=i epsilon [B,Z].
The edge current is Hermitian and antisymmetric in j,k. Every diagonal entry of Q in this basis is conserved even with anisotropy. For epsilon=0 all entries are conserved with an exact local continuity law, including coherences; this is the internal unitary symmetry charge. No assumption of weak interaction, identical site densities or translation invariance.

Two different cone analogues must not be conflated: C_diag=1-sum Q_aa^2/S^2 (basis-dependent component action partition) and C_inv=1-tr(Q^2)/S^2 (basis invariant internal coherence partition). Neither is energy partition in general; nonlinear energy contains joint density terms. Physical energy is separately conserved. C_inv is the squared-Schmidt-weight defect of A, nonnegative by positivity. With epsilon=0 the entire Q spectrum is fixed, so any initial internal partition is retained exactly. In particular a rank-one preparation cannot produce new orthogonal internal channels despite nonlinear and spatial mixing. Any PSD Q of rank <=N can be prepared via a matrix factorization and persists: no unique critical distribution can be selected by the symmetric dynamics alone. With epsilon !=0 diagonal populations still do not redistribute, but C_inv can change because spatially varying relative phases generate internal/spatial nonseparability. It is not evidence of new energy channels, prime selection or an RH threshold.

## Quantitative physical discriminator (analytic)
Normalize S=1 and start A0=u v^* with ||u||=||v||=1. Put p_j=|u_j|^2, b=v^* B v, V_B=v^* B^2 v-b^2, V_p=sum p_j^3-(sum p_j^2)^2 (variance of p_j when sampling j with probability p_j). Then
C_inv(t)=2 epsilon^2 b^2 V_B V_p t^2+O(t^3).
Proof: C_inv=2 sum of squared absolute 2x2 minors of A for S=1 by Cauchy-Binet. In orthonormal spatial/internal bases with first vectors u,v, the initial matrix has only A_11=1; only minors containing this element contribute at quadratic order. Their linear coefficients form P_u^perp dot A(0) P_v^perp. Both hopping and common cubic nonlinearity vanish under this double projection. The anisotropic term gives -i epsilon b P_u^perp diag(p)u v^* B P_v^perp, whose squared Frobenius norm is epsilon^2 b^2 V_p V_B. This proves the coefficient for arbitrary common Hermitian K. For real initial A, real K and real diagonal B, complex conjugation is time reversal so C_inv is even and the remainder is O(t^4). No assertion of long-time universality. If b=0, all m_j vanish on the rank-one solution of the common scalar equation, so uniqueness makes the initial rank-one manifold trajectory exact even with epsilon !=0. If V_B=0 the internal state is a B eigenvector and stays rank one. If p is spatially uniform the quadratic coefficient vanishes; for a graph Laplacian and uniform u, the uniform rank-one manifold is invariant (common eigenvector and uniform local shifts). In general V_p=0 at one instant is not a global rank-one guarantee. This predicts a controllable, independently observable distinction between symmetry-protected internal coherence and anisotropic mixing; it cannot generate the arithmetic spectrum without a further mechanism.

## Executed local experiment
Container command OPENBLAS_NUM_THREADS=1 python /tmp/pg150.py, exit 0. 45 DOP853 nonlinear evolutions and 45 symmetric split-step replays with exact linear and onsite subflows. N=24, M=3, B=diag(-1,0,1), g=.7; eps=0,.4,1.1; nearest, finite power-law and seeded random positive graph weights; biased, balanced, B-eigenstate, arbitrary mixed and spatially uniform preparations. The split uses independent integration algorithm but same equations/library. Max sampled energy/diagonal-charge residual 4.4896308892816705e-12; max full Q change for symmetric case 1.1299849944635885e-12; max local/global continuity derivative residual 1.6653349278508405e-16; max split-vs-ODE norm difference 5.3243512586591194e-08; max relative quadratic-coefficient error at t=.002 1.1089282448972781e-06. All assertions passed. The biased eps=1.1 coefficient is .0019526176790357287 for all hopping profiles; measured coefficients .0019526170402794918, .0019526158467897403, .001952615513722833. At t=4 C_inv differs substantially (.014188156951921327, .006514776221587915, .006176422616938293). Thus same leading local production and different later dynamics. Null preparations retain rank-one to tested tolerance. No physical experiment, no continuum limit or certified error enclosure; prepared initial channels, selected g and epsilon, no emergent prime spectrum. The derivative residual is an algebraic numerical check using the same RHS, not a separate flux measurement.

Replay (executed algorithm):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(150)
B=np.array([-1.,0.,1.]);g=.7
N=24
max_cons=max_q=max_flux=max_solver=max_short=0.;count=0; rows=[]
for typ in ('nearest','power','random'):
 W=np.zeros((N,N))
 for j in range(N):
  for d in range(1,2 if typ=='nearest' else 4):
   k=(j+d)%N;w=.4 if typ=='nearest' else .4/d**1.5 if typ=='power' else rng.uniform(.1,.5)/d
   W[j,k]=W[k,j]=w
 K=np.diag(W.sum(1))-W
 lam,U=eigh(K)
 def moments(A):
  n=np.sum(abs(A)**2,axis=1);m=abs(A)**2@B
  return n,m
 def energy(A,eps):
  n,m=moments(A);return np.vdot(A,K@A).real+g/2*(n@n)+eps/2*(m@m)
 def defect(A):
  Q=A.conj().T@A;return 1-np.trace(Q@Q).real/np.trace(Q).real**2
 def rhs(A,eps):
  n,m=moments(A);return -1j*(K@A+g*n[:,None]*A+eps*m[:,None]*A*B)
 for label in ('biased','balanced','eigen','mixed','uniform'):
  u=np.exp(-((np.arange(N)-N/2)/3)**2);u=u/np.linalg.norm(u)
  if label=='uniform':u=np.ones(N)/np.sqrt(N)
  v=np.sqrt([.12,.21,.67] if label in ('biased','mixed','uniform') else [.35,.3,.35] if label=='balanced' else [0,0,1])
  A0=np.outer(u,v).astype(complex)
  if label=='mixed':
   A0=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3));A0/=np.linalg.norm(A0)
  p=abs(u)**2;b=abs(v)**2@B;varB=abs(v)**2@(B**2)-b*b;varp=np.sum(p**3)-np.sum(p**2)**2
  for eps in (0.,.4,1.1):
   times=np.array([0.,.002,.004,.008,.5,2.,4.])
   sol=solve_ivp(lambda t,z:rhs(z.reshape(N,3),eps).ravel(),(0,4),A0.ravel(),t_eval=times,rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
   Q0=A0.conj().T@A0;es=energy(A0,eps);cs=[]
   for zz in sol.y.T:
    A=zz.reshape(N,3);Q=A.conj().T@A;dA=rhs(A,eps);n,m=moments(A);Z=A.conj().T@(m[:,None]*A)
    max_flux=max(max_flux,np.max(abs(dA.conj().T@A+A.conj().T@dA-1j*eps*(B[:,None]*Z-Z*B))))
    for j in range(N):
     rho=np.outer(A[j].conj(),A[j]);dr=np.outer(dA[j].conj(),A[j])+np.outer(A[j].conj(),dA[j]);J=1j*sum(K[j,k]*(np.outer(A[k].conj(),A[j])-np.outer(A[j].conj(),A[k])) for k in range(N));torque=1j*eps*m[j]*(B[:,None]*rho-rho*B)
     max_flux=max(max_flux,np.max(abs(dr-J-torque)))
    max_cons=max(max_cons,abs(energy(A,eps)-es),np.max(abs(Q.diagonal()-Q0.diagonal())))
    if eps==0:max_q=max(max_q,np.max(abs(Q-Q0)))
    cs.append(defect(A))
   dt=.002;L=(U*np.exp(-1j*lam*dt/2))@U.T;A=A0.copy()
   for _ in range(round(4/dt)):
    A=L@A;n,m=moments(A);A*=np.exp(-1j*dt*(g*n[:,None]+eps*m[:,None]*B));A=L@A
   max_solver=max(max_solver,np.linalg.norm(A-sol.y[:,-1].reshape(N,3)))
   if label!='mixed':
    c2=2*eps**2*b*b*varB*varp
    if c2>1e-12:
     est=cs[1]/times[1]**2;err=abs(est/c2-1);max_short=max(max_short,err);assert err<.002
    else: assert max(abs(np.array(cs)))<2e-10
    if label=='biased' and eps==1.1:rows.append((typ,c2,cs[1]/times[1]**2,cs[-1]))
   count+=1
print('cases',count,'energy/channel conservation',max_cons,'symmetric Gram',max_q,'continuity',max_flux,'split-vs-ODE',max_solver,'short relative error',max_short)
print('biased rows',rows)
assert max_cons<2e-10 and max_q<2e-10 and max_flux<1e-12 and max_solver<2e-5
~~~

## Manager handoff / resume
Physical test: coherently excite the same internal polarization across a multicomponent conservative waveguide array with known nonuniform site intensities. Independently calibrate differential nonlinear phase per action and B, measure integrated polarization coherence Q via site-resolved interferometry and separately verify channel populations and energy. Predict early coherence-defect quadratic coefficient independent of common hopping, and zero at balanced b=0 or pure B eigenstate. Match initial action and intensity profile across hopping controls, quantify loss and calibration errors. Later behavior is material-dependent. This is a scoped exclusion of symmetric local cubic dynamics as a selector of internal partition, not a new fundamental law. Next: test an autonomous symmetry-breaking interaction that actually transfers channel action (noncommuting local nonlinear charge axes), rather than merely dephases; derive which invariants survive and measure whether the partition depends on preparation. Avoid duplicate conventional winding and nonlinear Fourier recoil work. No user notification.
