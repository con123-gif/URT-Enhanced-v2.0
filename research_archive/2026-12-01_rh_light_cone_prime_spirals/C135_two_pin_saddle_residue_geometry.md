# C135 — two-pin geometry and surviving resonant atoms, 2026-12-07

Exact Certification lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped elastic lattice; P1/G1 OPEN. M131 board blob 3525a638 repeats M128 and M127 assignments already completed in C132 (blob ae2ba8b4) and C131 (f1838893). No duplication of manager piston model. Independently selected extension of C134 (local pinning) and C132 (finite saddle atom). Root AGENTS, state/log/protocol/continuity excerpts and board searched; not exhaustive historical retrieval; no native CI check for this result. No protected files or schedules altered. Conventional elastic-wave physics, not literature-priority claim.

## Physical hypothesis and exact prediction

Can the same amount of local positive stiffness remove a degenerate physical resonance independently of geometric placement? Consider mass-one periodic even N by N square lattice, N>=8, H=5I-A with nearest-neighbor adjacency A, unit springs and unit ground spring. Time tau=Omega*t, stiffness unit m Omega^2. Two positive ground springs of arbitrary strengths k1,k2 are added at distinct sites. Collocated drive and receiver at origin. No arithmetic inputs. Undriven Hamiltonian (||v||^2+q^T(H+UKU^T)q)/2 is conserved and positive, where U columns are unit vectors at pins and K=diag(k1,k2). The receiver frequency is sqrt(5) in normalized units, selected from clean dispersion, not zeta.

Clean saddle eigenspace E=ker(H-5I) has dimension 2N-2. Its orthogonal projector is P. Summing Fourier phases along the two saddle index lines and subtracting their two intersections gives
P_(0,(x,y))=(-1)^y [1_(x-y=0 mod N)+1_(x+y=0 mod N)]/N - [(-1)^x+(-1)^y]/N^2.
The unperturbed point residue M=P_00=2(N-1)/N^2.

Let C=U^T P U, b=U^T P e0. In the three tested patterns C is positive definite. If (H-5I+UKU^T)v=0, projection by P gives PU K U^T v=0. Independence of columns PU and invertibility of K imply U^T v=0, hence v in E. Conversely each vector in E with U^T v=0 remains an exact eigenvector. Thus exactly two saddle directions are removed, and no new eigenvector at that eigenvalue appears. The new projector is P-PU C^(-1) U^T P and point spectral weight W=M-b^T C^(-1)b. This is independent of positive pin strength but not position. No claim for singular C.

Predicted ratios W/M for fixed N (then zero damping):
* pins (1,1),(-1,-1): 1-(N-2)^2/[(N-1)(3N-4)] -> 2/3;
* pins (1,1),(1,-1): 1-(N-2)^2/[(N-1)(2N-4)] -> 1/2;
* pins (1,0),(0,1): 1 exactly (opposite checkerboard parity gives b=0).

First two patterns have equal distances to receiver and identical total added stiffness. Their difference is orientation along the saddle diagonals, not a total-energy effect. Third control changes the radius as well as parity. All three remove exactly two eigenvectors, yet have different receiver residue. Positive pin strength tending to zero and damping tending to zero need not commute. The limits 2/3 and 1/2 are limits of ratios of vanishing atoms, not an infinite-lattice absorption coefficient.

Observable: drive at w=sqrt(5) with unit force and uniform viscous d>0, eta=d*w. Complex displacement Q=(H+UKU^T-5I-i eta I)^(-1)e0. Absorbed average power w Im Q0/2=d*w^2||Q||^2/2; normalized power unit m L0^2 Omega^3. For fixed finite N, eta Im Q0 -> W. Swap pins without changing stiffness; compare measured peak weight versus independently calibrated damping, maintaining periodic boundaries and equal isotropic springs. Also compare independent local modal imaging with receiver response. Finite disorder can split degeneracy; finite damping, boundary conditions and compliance limit applicability. No lab or independently executed CI. This is a concrete null against identifying local resonance weight with a unique microscopic spectrum; no autonomous prime logarithms, RH threshold or broad falsification.

## Local executed certificate

Python/NumPy/SciPy, /tmp/c135.py, OPENBLAS_NUM_THREADS=1, exit 0. N=8,16,32,64; three patterns, three profiles with total stiffness 2 (uniform, inverse power, seed-135 random), three damping values. 108 independent sparse real-space linear solves and 12 Fourier projector comparisons. All programmed assertions passed. Maximum Fourier/projector difference 5.346606372937158e-17. Maximum low-damping residue error normalized by clean M 1.4001526569555854e-11; maximum normalized power ledger discrepancy 5.252658821542076e-15. Ratios by N, columns same/cross/axial:
8: .7428571428571429, .5714285714285714, 1
16: .7030303030303031, .5333333333333333, 1
32: .6844319775596074, .5161290322580645, 1
64: .6754474839581223, .5079365079365079, 1.
Profiles [1,1], [1.47759225,.52240775], [1.17884114,.82115886].
Numerics use investigator-selected sizes, geometries, strengths, damping, ideal periodic lattice and float64. The analytic result does not rely on numerical extrapolation. No tolerance relaxation or failed assertion observed.

Executed replay:
~~~python
import numpy as np
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import spsolve
rng=np.random.default_rng(135)
profiles=[np.ones(2),np.arange(1,3.)**-1.5,rng.uniform(.4,1.6,2)]
profiles=[2*k/k.sum() for k in profiles]
patterns={'same_diag':[(1,1),(-1,-1)],'cross_diag':[(1,1),(1,-1)],'axial':[(1,0),(0,1)]}
errP=errW=errLedger=errRank=0.;nr=0
for N in (8,16,32,64):
 def P(a,b):
  x,y=(a[0]-b[0])%N,(a[1]-b[1])%N
  return ((-1)**y)*((int((x-y)%N==0)+int((x+y)%N==0))/N)-(((-1)**x)+((-1)**y))/N**2
 pts=np.array([(x,y) for x in range(N) for y in range(N)])
 k=2*np.pi*pts/N; k=k[np.abs(np.cos(k[:,0])+np.cos(k[:,1]))<1e-12]
 assert len(k)==2*(N-1)
 def idx(p):return (p[0]%N)*N+p[1]%N
 rows=np.repeat(np.arange(N*N),4);cols=np.array([idx((x+dx,y+dy)) for x,y in pts for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))]);H=5*eye(N*N,format='csc')-coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(N*N,N*N)).tocsc();e=np.zeros(N*N);e[0]=1
 for name,pins in patterns.items():
  q=[(0,0)]+pins;G=np.array([[P(a,b) for b in q] for a in q]);F=np.exp(1j*np.array(q)@k.T)/N;J=F@F.conj().T;errP=max(errP,np.max(abs(G-J)));assert np.max(abs(G-J))<1e-12
  C=G[1:,1:];b=G[1:,0];assert np.linalg.eigvalsh(C).min()>0
  W=G[0,0]-b@np.linalg.solve(C,b);M=G[0,0];expected={'same_diag':2/3+1/(3*(3*N-4)), 'cross_diag':.5+1/(2*(N-1)), 'axial':1}[name]
  # explicit ratio formulas independently derived from G, compare rational expression below
  if name=='same_diag':expected=1-2*(N-2)**2/(2*(N-1)*(3*N-4))
  if name=='cross_diag':expected=1-2*(N-2)**2/(2*(N-1)*(2*N-4))
  assert abs(W/M-expected)<1e-12
  print(N,name,'weight ratio',W/M, 'saddle dimension',len(k)-2)
  for strength in profiles:
   d=np.zeros(N*N);d[[idx(p) for p in pins]]=strength
   for eta in (1e-3,1e-5,1e-7):
    Q=spsolve(H+diags(d-5-1j*eta,format='csc'),e);w=eta*Q[0].imag;led=abs(Q[0].imag-eta*np.vdot(Q,Q).real)/max(1,abs(Q[0].imag));errLedger=max(errLedger,led);nr+=1
    if eta==1e-7:errW=max(errW,abs(w-W)/M);assert abs(w-W)/M<1e-5
    assert led<1e-7
print('solves',nr,'projector discrepancy',errP,'normalized residue error',errW,'power ledger discrepancy',errLedger,'profiles',profiles)
~~~

RESUME: manager may audit independence of projected pin directions and order of limits; next certification should prioritize any genuinely outstanding manager assignment, otherwise test whether autonomous changes of geometry can select scale ratios without inserting them, rather than another static pin sweep. No substantial fundamental discovery or decisive broad falsification; no user notification.
