# P-G154 — Nonlinear spatial partition bound and observation-window covariance dimension
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact spatial participation and necessary coherence bounds; finite numerical experiment only for covariance scaling. P1/G1 OPEN. Manager handoff: no notification, no broad fundamental discovery.

Preflight: root AGENTS, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897, latest BOARD M154 and exact P-G153 commit 3f87a36b5ce61beeec4bfe212cabeeb6be9f644c read. P-G152 bdda967f established preparation dependence in a different spin model; PG153 derived extensive early instability. Manager's open-traction assignment overlaps prior PG143–147; following PG153's explicit next step, distinguished from general broadband mixing by scale-dependent partition dimension and exact spatial concentration bound. Relevant PRIME_GEOMETRY excerpts checked but auxiliary files, full historical conversations and unrelated Cathedral CI not fully recovered. No literature-novelty claim.

## Exact physical obstruction
Use PG153's focusing conservative coupled-wave model i dz/dt=Kz-g(|z|²-1)z, real symmetric positive graph Laplacian K, g>0; S=sum n_j=N, n_j=|z_j|², H=z* Kz - (g/2) sum (n_j-1)². Dimensionless time in inverse reference hopping rate, amplitude in background units, physical H in action times reference angular frequency. Independently fixed couplings with fixed range/strength give uniform spectral bound L=||K||, e.g. L<=2 maximum weighted degree. No prime labels, frequencies or arithmetic inputs. Let e=H/N, conserved.

Exact identity sum n_j²=N+(2/g)(z* Kz-H). Thus for all times and all initial preparations at S=N and H=eN,
sum n_j² <= N B, B=1+2(L-e)/g.
The effective spatial participation P_site=(sum n_j)^2/sum n_j² satisfies P_site/N>=1/B. More strongly, for EVERY subset A of m sites, Cauchy-Schwarz gives sum_(j in A)n_j/N <= sqrt(B m/N). In particular a set of o(N) sites cannot carry a nonvanishing fraction of total action, even after nonlinear saturation, provided e,g,L remain fixed with N. If one proposes that persistent spatial prime channels correspond to pi(N) sites under the fixed site/label mapping, their maximal fraction is O(1/sqrt(log N)); this follows from ordinary prime density, not RH. The result also excludes any other subextensive site selection carrying fixed positive fraction. It does not exclude sparse extended coherent modes, unbounded couplings, changing g or energy density, open systems, or other scale maps. Local peaks can be large and the result is not a pointwise density bound.

A distinct measurable dimension for delocalized channels: for any time-window probability average of the raw complex field, C=<z z*> is positive semidefinite, tr C=N and effective rank R=(tr C)^2/tr(C²), basis invariant. Jensen gives sum C_jj² <= <sum n_j²> <= BN. Therefore sum_(j!=k)|C_jk|²/N >= N/R - B. A subextensive covariance rank R=O(N/log N) requires an unbounded per-site squared coherence volume at least order log N. Conversely if correlations have uniform square-summable spatial envelope (sum over separations of |C_jk|² uniformly bounded, e.g. exponential decay with fixed length and bounded prefactor), then R=Omega(N). This is a necessary test, not a proof that such clustering holds in nonlinear dynamics. Raw covariance includes coherent uniform mode; also record uniform-projected covariance separately, but do not apply the raw trace/diagonal formula to projected data. Low rank is not necessarily a set of independent conserved oscillators, and neither rank nor site participation is an RH observable without an independent map.

## Executed nonlinear experiment
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/pg154.py, exit 0. g=.75, N=32,64,128, nearest unit hopping, finite range 4 power d^-2, seeded random bounded positive weights (.5 to 1.5)d^-2 (seed154), as PG153. Three independent Gaussian phase preparations per geometry, normalized action exactly N, common H/N=1e-8 set by scalar root solve on phase amplitude; energy matching is preparation control, not fitting to arithmetic. All have initially uniform intensities. No external drive or arithmetic in integration. Two Strang splitting steps 1/64 and 1/128, exact graph spectral linear step and exact onsite nonlinear phase step, 54 final trajectories (9 geometries x 3 seeds x 2 resolutions, simultaneous batched columns). Sampling interval 1/8; record post-instability windows starting t=20 with duration 16, N/2 and N. Fixed duration is a negative control for observation-window bias, and proportional windows deliberately increase both duration and sample count with size. All final assertions passed. Sampled conservation error max .0005908447091992844 at coarse step, .00016793728771030166 at fine step (absolute H/N error, not relative to tiny initial energy; phase split not exact energy conservation). Max normalized rank difference between resolutions .040314721388899605; long-time trajectories are chaotic and this is a diagnostic comparison, not pointwise convergence. Minimum sampled site participation/N fine .10946 in initial fixed-window experiment and .11297219453216029 in final scaled-window experiment; all sampled site bounds tested using instantaneous numerical H, so does not certify exact energy preservation. The analytical bound uses actual conserved H and is independent of discretization.

Final full-window raw rank/N (3 independent preparations), minimum sampled site participation/N (fine), analytic lower bound at e approximately zero:
N kind | raw ranks | min site | bound
32 nearest .1899 .1640 .1406 | .2039701 | .0857143
32 power .1820 .1857 .1466 | .1129722 | .0778098
32 random .2127 .1384 .1674 | .1223124 | .0595155
64 nearest .2177 .1820 .2083 | .2000070 | .0857143
64 power .1340 .1693 .1399 | .1259350 | .0778098
64 random .1830 .1544 .1786 | .1293473 | .0622730
128 nearest .2145 .2088 .2372 | .2117338 | .0857143
128 power .1135 .1697 .1347 | .1329149 | .0778098
128 random .1499 .1397 .1654 | .1393543 | .0618016

At fixed window 16, N128 raw ranks/N .0465-.0774 across controls; full window N gives .1135-.2372. At N32 fixed window raw ranks/N .1060-.1802. This substantial observation-window effect makes fixed-window apparent sparsification a poor indicator of asymptotic channel count. Full-window fractions remain appreciable but finite sizes and window scaling cannot distinguish N, N/log N or other asymptotics. No prime spectrum or universal threshold established. Preliminary fixed-40-window run (same 54 trajectories, samples 321) showed normalized full raw rank at N128 .0842-.1241 and N32 .1647-.2122 except power/random lower .1528; motivated scaled-window control; no failed numerical assertions. Final comparison uses same method, two resolutions; no independent integrator, only three seeds, no interval or empirical validation. Selected g and coupling class, measurement start and windows are experimental controls.

Replay (final executed Python; samples and outputs as above; one duplicate window at N32 is intentional):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
G=.75; E0=1e-8; seeds=3
rng=np.random.default_rng(154)
def build(N,kind):
 W=np.zeros((N,N))
 for d in range(1,2 if kind=='nearest' else 5):
  for j in range(N):
   k=(j+d)%N;w=1 if kind=='nearest' else d**-2 if kind=='power' else rng.uniform(.5,1.5)*d**-2
   W[j,k]=W[k,j]=w
 return np.diag(W.sum(1))-W
def run(K,lam,V,z0,dt):
 N=len(K); U=(V*np.exp(-.5j*dt*lam))@V.T
 Ks=csr_matrix(K); z=z0.copy(); inv=0; mins=1; stats=[]; snap=[]
 for j in range(round((20+N)/dt)+1):
  if j%round(.125/dt)==0:
   n=abs(z)**2; q=np.sum((z.conj()*(Ks@z)).real,axis=0); h=q-G/2*np.sum((n-1)**2,axis=0)
   inv=max(inv,np.max(abs(n.sum(axis=0)/N-1)),np.max(abs(h/N-E0)))
   P=N/np.sum(n*n,axis=0); mins=min(mins,P.min()); bound=1/(1+2*(lam[-1]-h/N)/G)
   assert np.all(P>=bound-2e-10)
   if j*dt>=20-1e-8: snap.append(z.copy())
  if j==round((20+N)/dt):break
  z=U@z;z*=np.exp(1j*dt*G*(abs(z)**2-1));z=U@z
 snaps=np.array(snap); assert len(snaps)==8*N+1
 for a,b in [(0,129),(0,4*N+1),(0,8*N+1)]:
  X=snaps[a:b]; Y=X-X.mean(axis=1,keepdims=True)
  ranks=[]
  for T in [X,Y]:
   R=[]
   for k in range(T.shape[2]):
    A=T[:,:,k]; C=A.T@A.conj(); R.append(np.trace(C).real**2/np.sum(abs(C)**2)/N)
   ranks.append(R)
  stats.append(ranks)
 return inv,mins,np.array(stats),z
for N in [32,64,128]:
 for kind in ['nearest','power','random']:
  K=build(N,kind);lam,V=eigh(K); phases=rng.normal(size=(N,seeds)); phases-=phases.mean(axis=0)
  z0=[]
  for p in phases.T:
   def e(a):
    z=np.exp(1j*a*p);return np.vdot(z,K@z).real/N
   a=brentq(lambda a:e(a)-E0,0,.01,xtol=1e-15); z0.append(np.exp(1j*a*p));assert abs(e(a)-E0)<1e-13
  z0=np.array(z0).T
  a=run(K,lam,V,z0,1/64); b=run(K,lam,V,z0,1/128)
  dif=np.max(abs(a[2]-b[2]));print(N,kind,'inv',a[0],b[0],'min site participation/N',a[1],b[1],'theory',1/(1+2*lam[-1]/G),'ranks/N fine',np.round(b[2],4).tolist(),'rank diff',dif,flush=True)
  assert max(a[0],b[0])<.003 and dif<.15
~~~

Physical discriminator: coupled focusing guides at fixed density and independently measured K, nonlinear shift g and action. Record site intensities and complex field correlations over equal and size-proportional windows. For any hypothesized sparse persistent spatial channel set, measure total action carried; bound applies to arbitrarily chosen subsets, not merely a thresholded detector. If covariance dimension is subextensive, test for growing integrated off-diagonal squared coherence independently; distinguish a single prepared global mode, detector time-bandwidth and nonlinear generation. Loss, drive, higher nonlinearities and size-dependent calibration change applicability. No laboratory data.

RESUME HERE: exact spatial concentration bound rules out finite-action subextensive site channels in this class. Delocalized covariance mechanism remains open; next derive a nontrivial dynamical coherence-volume bound or test a genuinely different mechanism that has long-range phase coherence generated without encoding arithmetic. Avoid repetitive size sweeps; coordinate with manager to distinguish broadband mixing lane. No old gates, workflows, schedules or historical files altered.
