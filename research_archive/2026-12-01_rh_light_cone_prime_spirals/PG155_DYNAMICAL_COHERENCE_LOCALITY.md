# P-G155 — Autonomous coherence generation, its sign, and a finite-time locality obstruction
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ensemble identities and locality bound; finite simulation certificate. P1/G1 OPEN. Manager handoff: no notification; do not identify covariance rank with an arithmetic spectrum.

Preflight: root AGENTS a45bff80, continuity 61459cfd, exact PG154 commit 5a0f58ceecd744d1f62758b20666cb7d394d1d52 (full note), latest board M155 e0ca41f7, PRIME_GEOMETRY c633efb8 relevant excerpts and keyword scan, state 91e1c96f/log 4fccb595/protocol ca67d897 inspected, separate CI summary e4c337a2 reports prior 4523fdd pass (not this experiment). PG153 extensive early instability, PG154 exact spatial participation and necessary coherence volume. M-board contains a distinct spin-operator Lieb-Robinson arrival bound; present result is classical nonlinear field ensemble coherence and signed local generation, not that operator result. Board retains open traction assignment; following PG154's explicit next step in geometry lane, not the computation lane's broadband mixing. Auxiliary records, older full conversations, and all related literature not exhaustively recovered. No literature novelty claim.

## Physical model and independent preparations
Same conservative focusing guide lattice as PG154: i dz_j/dt=(Kz)_j-g(|z_j|²-1)z_j, real symmetric graph Laplacian K, finite site range R, J=max_j sum_(k!=j)|K_jk| bounded independently of N. Time in inverse calibrated hopping angular frequency, intensity in reference action units, g in corresponding nonlinear frequency shift units. Allow either sign of g and g=0 for control. S=sum |z|², H=z* Kz-(g/2)sum(|z_j|²-1)² are conserved. Prepare each z_j(0)=exp(i theta_j) with independent uniform theta_j. No global phase-coherent preparation; S=N exactly; individual energies vary, but the same draws are used across g signs and g=0 and H(0) is identical for every g on each draw. No arithmetic data or scale-dependent fitted coefficient.

Ensemble C(t)=E[z(t)z(t)*], not single-trajectory time covariance. Initially C=I; its trace remains N. Exact equation C'=-i[K,C]+ig E[(n_j-n_k)z_j conj(z_k)] entrywise, where n_j=|z_j|². Therefore C'(0)=0. At t=0 n'_j=2 Im(conj(z_j) sum_l K_jl z_l). For j!=k, independence gives E[n'_j z_j conj(z_k)]=-i K_jk, and E[n'_k z_j conj(z_k)]=+i K_jk. Thus
C''(0)=2g (K-diag K).
Conjugation plus time reversal and conjugation-invariant initial law make Re C even in t, Im C odd; the leading real offdiagonal coherence is g K_jk t²+O(t⁴) at fixed N. Focusing g>0 and negative offdiagonal hopping produce anticorrelation, defocusing the opposite. For g=0, unitary propagation of I makes C=I for all times exactly. No universal sign without material law. A measured nonlinear change in coherence thus exists without preparing a global coherent mode but is initially local and material-dependent.

## Exact fixed-time upper bound on ensemble coherence volume
For any initial vector with each modulus <=1, including one with selected sites zeroed, M(t)=exp(J |t|) bounds every modulus: real diagonal and onsite terms rotate phase only, and the upper Dini derivative of max modulus is at most J times that max. Conservation of S also ensures global finite-dimensional existence. For two such solutions let d_j=|z_j-w_j|, and A_jk=|K_jk| offdiagonal, zero diagonal. The onsite cubic has Lipschitz bound 3 M(t)² on the complex disk by the real Jacobian. Common real linear diagonal terms can be removed in the scalar modulus estimate. For t>=0, componentwise upper Dini inequality d'<=A d + 3|g| M(t)² d. Positive comparison gives
d(t)<=exp(B(t)) exp(t A) d(0), B(t)=3|g| (exp(2Jt)-1)/(2J).
For J=0 use B=3|g|t. This also holds for reversed time using absolute values.

To approximate z_j(t), evolve the full nonlinear equation starting from the original initial data inside the graph-distance-r ball about j and zero outside (not an altered Hamiltonian). At j, the initial differences vanish on that ball and have modulus <=1 outside. Terms A^m with m<=r cannot connect the center to the outside. Thus the worst pointwise approximation error is
epsilon_r(t)=exp(B(t)) sum_(m>=r+1) (Jt)^m/m!.
If j and k have disjoint radius-r balls, the two truncated solutions depend on independent initial data, and each has zero ensemble mean by global U(1) equivariance. Their cross moment vanishes exactly. Expanding the difference of the two products, using the M bound, gives
|C_jk(t)| <= min(M(t)², 2 M(t) epsilon_r(t)).
In a 1D periodic guide array with maximum physical edge range R in site spacings, for cyclic site distance d>=1 choose r=floor((d-1)/(2R)). The balls are disjoint. There are at most two sites at any positive cyclic distance. Consequently
tr(C²)<=N L(t),
L(t)=M(t)^4+2 sum_(d>=1) min(M(t)², 2 M(t) epsilon_floor((d-1)/(2R))(t))².
The sum converges by factorial tails for every finite t; L independent of N at fixed J,R,g,t. Effective ensemble covariance rank >=N/L(t). The same argument applies to the raw covariance averaged over independent preparations and a time interval inside [-t,t] because the entrywise bounds are uniform and trace stays N. It does NOT bound the rank of a single realization or a finite-sample covariance matrix, and the bound worsens rapidly with t. It excludes autonomous generation of an ensemble rank O(N/log N) at uniformly bounded time in this model with initially independent phases, without invoking RH. Long-time or growing-time limits, nonlocal range, prepared correlations, and other physics remain possible. This is a necessary physical distinction, not a law of prime selection.

## Executed numerical experiment
Local container, NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg155.py, exit 0. N=32, 4096 independent phase preparations per nearest, range-4 power d^-2, and bounded random weighted power geometry, seed155. g=+.75,0,-.75, t=.01,.02,.04, paired forward/backward evolution, RK4 8 steps each. Use even-time covariance and subtract matched linear control before division by t² to suppress sample noise; compare entire matrix with g K_off, not just edge averages. 221184 propagated short trajectories (3 geometries x 4096 preparations x 3 times x 3 g values x 2 signs); 128 per geometry reused for locality test: 3 full ensembles and 24 truncated ensembles (16+4+4 radii, 3456 trajectories). Locality t=.25, RK4 64 steps. Short-run maximum normalized action/energy residual 1.6577850203702837e-10. Max relative Frobenius coefficient errors nearest .0875842, power .0861895, random .0923472; slopes against theory across all controls .9898476 to 1.0070741. Finite sample errors remain; no claim of exact numerical coefficient agreement. For nearest, radius 0,2,4,6 measured max center difference .5660911,.00558161,1.72221e-5,2.60257e-8, vs bounds 1.70537,.0623589,.000745981,4.34450e-6. Power at r=3: 1.13539e-6 vs .0431531; random at r=3: 6.45779e-7 vs .104187. All final assertions passed, including every measured locality bound with additive 1e-11 floating tolerance. Bounds are deliberately loose and not numerical certificates for exact flows. Numerical test does not measure asymptotic rank itself, which is analytically bounded. One integrator, no convergence replay, finite N, selected g, finite-range controls and one seed; not laboratory data. No zeta modes or prime spectrum emerged or was fitted.

Replay (executed final):
~~~python
import numpy as np
from scipy.sparse import csr_matrix
from scipy.special import gammainc
from scipy.sparse.csgraph import shortest_path
rng=np.random.default_rng(155)
N=32; M=4096; g=.75
def build(kind):
 W=np.zeros((N,N))
 for d in range(1,2 if kind=='nearest' else 5):
  for i in range(N):
   j=(i+d)%N; W[i,j]=W[j,i]=1 if kind=='nearest' else d**-2 if kind=='power' else rng.uniform(.5,1.5)*d**-2
 return np.diag(W.sum(1))-W
def cov(z):return z@z.conj().T/z.shape[1]
def run(K,z,t,g,steps):
 K=csr_matrix(K); x=z.copy(); dt=t/steps
 def f(x):return -1j*(K@x-g*(abs(x)**2-1)*x)
 for _ in range(steps):
  a=f(x); b=f(x+dt*a/2); c=f(x+dt*b/2); d=f(x+dt*c); x+=dt*(a+2*b+2*c+d)/6
 return x
def invariants(K,z,g):
 return np.sum(abs(z)**2,axis=0),np.sum((z.conj()*(csr_matrix(K)@z)).real,axis=0)-g/2*np.sum((abs(z)**2-1)**2,axis=0)
for kind in ['nearest','power','random']:
 K=build(kind); off=K-np.diag(K.diagonal()); J=max(-off.sum(1)); z=np.exp(2j*np.pi*rng.random((N,M))); C0=cov(z)
 ts=[.01,.02,.04]; errors=[]; i0=invariants(K,z,g); maxinv=0
 for t in ts:
  cs=[]
  for gg in [g,0.,-g]:
   a=run(K,z,t,gg,8); b=run(K,z,-t,gg,8); cs.append((cov(a)+cov(b))/2)
   x=invariants(K,a,gg); y=invariants(K,z,gg);maxinv=max(maxinv,*[np.max(abs(u-v))/N for u,v in zip(x,y)])
  for idx,gg in [(0,g),(2,-g)]:
   empirical=(cs[idx]-cs[1])/t**2; target=gg*off
   er=np.linalg.norm(empirical-target)/np.linalg.norm(target); slope=np.vdot(target,empirical).real/np.vdot(target,target).real
   errors.append(er); print(kind,t,gg,'rel error',er,'slope',slope)
 D=shortest_path(csr_matrix(off!=0),directed=False,unweighted=True); z=z[:,:128]; t=.25
 full=run(K,z,t,g,64); A=np.exp(J*t); B=3*g*np.expm1(2*J*t)/(2*J)
 vals=[]
 for r in range(0,int(D[0].max())):
  zz=z.copy();zz[D[0]>r]=0; trunc=run(K,zz,t,g,64)
  err=np.max(abs(full[0]-trunc[0])); bound=np.exp(B+J*t)*gammainc(r+1,J*t)
  vals.append((r,err,bound)); assert err<=bound+1e-11
 print(kind,'invariant max/N',maxinv,'locality',vals,'max relative coefficient err',max(errors))
 assert maxinv<1e-6 and max(errors)<.2
~~~

Physical discriminator: independently calibrate finite-range hopping matrix, nonlinear frequency shift sign, and reference intensity. Prepare equal intensities with independently randomized phases repeatedly; measure complex cross correlations in calibrated carrier frame. Early real covariance divided by physical time squared must equal (in dimensionless variables) g K_off; compare linear and sign-reversed nonlinear media at matched preparation energy. In physical units with reference angular rate omega0, the dimensionless coefficient multiplies omega0² and the reference action. For locality, repeat matched phase preparations with outer channels unexcited beyond r while preserving the guide couplings and measure central field difference. Ensemble covariance dimension must remain extensive at fixed observation time as size grows, although finite sample count can impose a fake rank cutoff. Loss, drive, long-range couplings, sampling biases and initial correlations change scope. No lab validation. Generic controls reproduce the local coherence mechanism, not a unique arithmetic signature.

RESUME HERE: fixed-time local Hamiltonian coherence cannot generate subextensive ensemble rank from independent preparations. Avoid more local coherence sweeps: if retaining this mechanism, derive an independently motivated growing physical time scale or compare genuinely different long-range conservative couplings with fixed energy extensivity and no arithmetic inputs. Board retains open traction lane; manager may prefer returning to a new open-channel mechanism rather than prolonging lattice work. No old gates, workflows, schedules or files altered.
