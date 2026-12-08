# P-G153 — Autonomous unstable wave channels grow extensively, not with prime density
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linearized channel-count theorem and executed nonlinear wave experiment. P1/G1 OPEN. No notification: this is a scoped candidate rejection, not a fundamental discovery.

Preflight: root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M153 2e3d347d and PRIME_GEOMETRY c633efb8 relevant excerpts inspected. Prior P-G152 exact commit bdda967f2ab7693a33483ef06ea05061ed8a5d2d established preparation memory and proposed new autonomous mode multiplicity mechanism. M43 counterflow, M94 stochastic fragmentation, M107 strain instability, M119 fragmented oscillator receiver and PG41 transverse instability checked at summary level. This experiment instead derives a uniform-in-system-size count bound for autonomous scalar modulational instability under finite-range coupling disorder. Ordinary focusing lattice instability is standard, no literature-priority claim. Manager's M153 geometry traction assignment overlaps earlier PG143–147 threshold work; following the most recent specialist handoff to test a distinct mechanism rather than repeat winding refinements. Historical full transcripts, auxiliary files and CI not exhaustively checked. No protected files, old gates or schedules edited.

## Physical system and exact prediction

A conservative focusing array of complex amplitudes z_j (e.g. optical coupled guides, in propagation-coordinate interpretation, or effective oscillator time dynamics). Let K be a real connected positive-weight graph Laplacian with K1=0. Fixed site spacing; increase ring circumference by adding sites. Normalize amplitude by uniform background amplitude and time by inverse reference hopping angular frequency, so K and g are dimensionless rates; dimensional energy is the Hamiltonian times the reference action and frequency. Dynamics in a rotating frame:
i dz/dt=K z - g (|z|^2-1)z, g>0,
H=z†Kz - g/2 sum_j(|z_j|²-1)², S=sum_j |z_j|².
These conserve H,S by Hamiltonian and U(1) symmetry; finite-dimensional global solution follows from S bounding z. No driving, prime data, zeta frequencies, golden ratio or prescribed channel partition. The uniform z=1 is an exact solution, not a selected attractor. A weak broadband perturbation seeds spontaneous growth (exact unperturbed state does not break symmetry).

Write z=1+u+iv with u,v real. At first order u'=Kv, v'=(2gI-K)u. On a K-eigenvector of eigenvalue lambda, growth rates are ±sqrt(lambda(2g-lambda)); strictly unstable iff 0<lambda<2g. Lambda=0 or 2g is marginal, not counted. The growing eigenvector has v/u=(2g-lambda)/gamma. The projected growing coordinate A=(u+v gamma/(2g-lambda))/2 obeys A'=gamma A in the linearization. Thus maximum rate <=g independently of geometry; exact maximum g occurs only if lambda=g. The edge has ordinary square-root growth gamma~sqrt(2g)*sqrt(2g-lambda) as lambda approaches 2g below. This half exponent in *frequency detuning* is a generic Hamiltonian instability and NOT the Dirichlet half-plane threshold. Linear eigenchannels describe early perturbations, not conserved nonlinear populations or laboratory frequencies equal to arithmetic log primes.

For nearest-neighbor unit hopping on an N-ring, eigenvalues 4 sin²(pi m/N). For 0<g<2 the strict unstable count (real eigenvector multiplicity) is C_N=2 #{integer m: 0<m<N/pi arcsin sqrt(g/2)}. Therefore C_N/N -> (2/pi)arcsin sqrt(g/2), not a sparse N/log N sequence. This is an exact mode count; growing real directions count once per spatial eigenvector. For g=.75 the limit is .4195693767448337.

**Uniform count bound for random and power controls.** Let L be the unit nearest-neighbor Laplacian and K have symmetric weights w_(j,j+d) with distances d<=r, fixed r<N/2, all nearest weights >=a>0 and all distance-d weights <=b_d. For any real/complex vector x, nearest edges give a L <= K as quadratic forms. Telescoping x_(j+d)-x_j over d nearest edges and Cauchy-Schwarz give sum_j |x_(j+d)-x_j|² <= d² sum_j |x_(j+1)-x_j|². Thus K <= B L, B=sum_(d=1)^r b_d d². Ordered eigenvalues satisfy a lambda_m(L)<=lambda_m(K)<=B lambda_m(L) by min-max. Consequently C_N(B L)<=C_N(K)<=C_N(a L) with common unique uniform null removed and the strict threshold respected. In the fixed-range, fixed-coefficient regime, C_N(K)=Theta(N) for every realization, even arbitrarily correlated bounded disorder; a positive asymptotic lower density is (2/pi)arcsin sqrt(min(1,g/(2B))). At the saturated endpoint a possible highest marginal mode changes count by O(1). For r=4, power weights d^-2, B=4 gives lower density .19810604275632643. For random weights in [.5,1.5]d^-2, B=6 and a=.5 give lower density .16086124651033248 and upper density .6666666666666666. No probabilistic independence needed for the theorem. Model parameters selected to show a nontrivial instability band, not fitted to arithmetic.

Under the explicit hypothesis that prime channels correspond one-to-one to unstable directions and N is the number of microscopic sites/possible integer labels, the prime-count scale pi(N)=o(N) is incompatible with this count law. That identification is an additional hypothesis, not a physical consequence, and this result does not exclude a sparse nonlinear subset or a different scale map. It does establish a robust extensive early mode-generation mechanism without a prime hierarchy. The operator norm is bounded uniformly under these assumptions, so its early growth rates cannot themselves yield an unbounded log-prime spectrum with fixed units. Neither result proves or disproves RH.

## Executed nonlinear experiment

Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg153.py, exit 0. g=.75, N=32,64,128,256, nearest unit hopping; r=4 distance^-2 weights; randomized weights uniform .5–1.5 times distance^-2. Seed 153. Mean-zero independent complex site noise normalized to RMS 1, initial perturbation amplitude 1e-7 and S normalized to N. Two ODE solvers DOP853 (rtol 3e-11) and RK45 (rtol 3e-10) per case, 24 trajectories. Early t=8 growing-coordinate check includes all unstable eigenchannels with initial |A|>1e-8; late t=28 nonlinear deviation and modal-action partition diagnostic. All final assertions passed. N=32,64,128,256 unstable counts respectively: nearest 12,26,52,106; power 6,14,28,58; random 6,14,28,60. Max measured early relative growing-coordinate discrepancy .002544967887943228; max per-site invariant residual 3.0122180498659702e-9 (H normalized by N, S by N); maximum sampled two-solver absolute field difference .0001963337522675477. Late RMS deviation from uniform rotating-frame state between 1.24538 and 1.68711, indicating non-negligible nonlinear evolution; no claim of equilibration. Late excited modal-action defect 1-sum p_j² ranged .86038–.98591, excluding the uniform mode; this diagnostic depends on eigenbasis choices in degenerate subspaces and is not a prime statistic or physical energy cone. Values below reproduced from final script output (defect from RK45, RMS from DOP853).

N | coupling | count | max gamma | late RMS deviation | late action defect
32 nearest 12 .7370333 1.2730392 .8897188
32 power 6 .7257613 1.6854562 .8603769
32 random 6 .7328577 1.2467719 .8881025
64 nearest 26 .7497647 1.6871093 .9243494
64 power 14 .7455424 1.2453844 .9395219
64 random 14 .7482208 1.3687539 .9558024
128 nearest 52 .7497647 1.4280301 .9329693
128 power 28 .7477878 1.4217879 .9721118
128 random 28 .7479149 1.5483048 .9740802
256 nearest 106 .7497647 1.4416383 .9859110
256 power 58 .7499161 1.4602595 .9837848
256 random 60 .7499039 1.4501639 .9854630

Replay (executed):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
rng=np.random.default_rng(153)
g=.75
rows=[]; maxlin=maxinv=maxcross=0.; count=0
for N in [32,64,128,256]:
 for typ in ['nearest','power','random']:
  W=np.zeros((N,N))
  for d in range(1,2 if typ=='nearest' else 5):
   for j in range(N):
    k=(j+d)%N; w=1. if typ=='nearest' else d**-2 if typ=='power' else rng.uniform(.5,1.5)/d**2
    W[j,k]=W[k,j]=w
  K=np.diag(W.sum(1))-W
  lam,V=eigh(K); sel=(lam>1e-10)&(lam<2*g-1e-10); l=lam[sel]; gamma=np.sqrt(l*(2*g-l)); Q=V[:,sel]; B=(2*g-l)/gamma
  if typ=='nearest':
   pred=2*np.count_nonzero(np.arange(1,N//2)<N/np.pi*np.arcsin(np.sqrt(g/2)))
   assert len(l)==pred
  noise=rng.normal(size=N)+1j*rng.normal(size=N);noise-=noise.mean();noise/=np.linalg.norm(noise)/np.sqrt(N)
  z0=1+1e-7*noise;z0*=np.sqrt(N)/np.linalg.norm(z0)
  def rhs(t,z):return -1j*(K@z-g*(abs(z)**2-1)*z)
  def energy(z):return np.vdot(z,K@z).real-g/2*np.sum((abs(z)**2-1)**2)
  def amp(z):return (Q.T@z.real+(Q.T@z.imag)/B)/2
  a0=amp(z0); keep=abs(a0)>1e-8
  assert keep.any()
  E=energy(z0); ts=np.array([0.,2.,4.,6.,8.,12.,16.,20.,24.,28.]); outs=[]
  for meth,tol in [('DOP853',3e-11),('RK45',3e-10)]:
   sol=solve_ivp(rhs,[0,28],z0,t_eval=ts,method=meth,rtol=tol,atol=tol*.01);assert sol.success; count+=1
   z=sol.y.T; growth=amp(z[4]); lin=np.max(abs(growth[keep]/(a0[keep]*np.exp(8*gamma[keep]))-1)); maxlin=max(maxlin,lin)
   inv=max(max(abs(np.vdot(q,q).real/N-1),abs(energy(q)-E)/N) for q in z);maxinv=max(maxinv,inv)
   coeff=z@V[:,1:]; pop=abs(coeff)**2; pop/=pop.sum(axis=1)[:,None]; defect=1-np.sum(pop**2,axis=1)
   outs.append(z)
  cross=np.max(abs(outs[0]-outs[1]));maxcross=max(maxcross,cross)
  row=(N,typ,len(l),len(l)/N,float(max(gamma)),float(np.linalg.norm(outs[0][-1]-1)/np.sqrt(N)),float(defect[-1]),float(lin),float(inv),float(cross));rows.append(row);print(row,flush=True)
print('summary',count,maxlin,maxinv,maxcross,flush=True)
assert maxlin<.02 and maxinv<1e-7 and maxcross<.02
~~~

## Physical discriminator and manager handoff

Build a focusing coupled-guide/oscillator ring, independently calibrate linear K by small-signal spectroscopy and nonlinear shift g via amplitude sweep. At fixed site spacing, background density and couplings, enlarge circumference; seed weak broadband fluctuations, measure both quadratures, compare early growing projection and number of exponential directions against the predicted band and extensive count. Compare finite-range power couplings and independently randomized bounded couplings. Distinguish temporal growth rate (or propagation growth per unit length for optical realization) from real oscillation frequency and from log time. Loss, saturation, finite aperture and nonidentical onsite frequencies are not included. Finite simulations, one noise draw per case, no interval certification, both solvers same RHS/library, no laboratory or independent replay. No fundamental discovery or broad RH-as-physics falsification. Next: test whether nonlinear secondary selection can generate a reproducible subextensive number of persistent independent channels, using a basis-invariant time-window covariance rank and matched-energy broadband preparations, rather than interpreting a large early instability count or square-root edge as arithmetic. Coordinate with manager to avoid duplicating broadband mixing lane; geometry focus is scale dependence of partition dimension. Previous research and schedules preserved.
