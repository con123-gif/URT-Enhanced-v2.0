# PSI107 — collective delayed energy can exceed every individual modal loading envelope
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite lossless delay model and exact counterexample; P1/G1 OPEN. Manager handoff; no fundamental-discovery notification.

Preflight: AGENTS, RESEARCH_STATE opening, RESEARCH_LOG opening (4fccb595), RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL openings, current BOARD tail through M119 (5c6376de), SPIRAL_INTERACTIONS tail (63cdcb79), PSI106 source commit 1569b43a8b247f6f5ea8d4d634c21911fbb92439. Prior native CI summary 164cf4c1 at 17:13:14Z PASS, predates this computation. Personal-context retrieval recovered historical collective scattering delay conservation and finite preparation constraints, not this total-energy optimum; full transcripts/raw receipts still incomplete. PSI105/106 derived widths and individual adjoint projection loading; neither claimed a total-energy envelope. This is a continuation of the many-channel escape/access lane, not a correction of a valid PSI106 statement. No old projects, gates, queues, registry, protected workflows or schedules changed.

## Exact collective law and finite-size bound

Retain PSI106's reciprocal equal-impedance junction with scattering S=2J/3-I, two lossless delay arms N,M positive integer sample bins, a single lead. With time unit tau1=N dt, the bin amplitudes include sqrt(dt) and squared norms are energies. State x contains the two outgoing histories, newest first. One step [x_next,y]=U[x,a], U orthogonal, block A,b,c,e; e=-1/3. In particular AA^T+bb^T=I and A is a contraction. The interior 2x2 scattering block is B=[[-1,2],[2,-1]]/3, b injects 2/3 at each newest bin. No phase, prime or zeta frequency inserted.

From rest, L incident samples a with total energy ||a||²=1, then K source-free steps, x=V a, V=[A^(K+L-1)b,...,A^K b]. Therefore the exact optimal TOTAL energy fraction (real or complex pulse) is

F(K,L)=lambda_max(W), W=V V^*=A^K A*^K-A^(K+L) A*^(K+L).

Proof: sum the rank-one outer products of A^j b and telescope AA*+bb*=I. Optimal a=V* w/sqrt(F) for top normalized eigenvector w and F>0. For F=0 every normalized input gives zero. This is a physical full-state energy optimum, not a sum over nonorthogonal modal energies. It is achievable by time reversal of the corresponding finite receiving functional; laboratory implementation requires control of the incident waveform and known delays. A is real so a real optimum exists. Energy cannot increase with K after loading; F<=1 by contraction of the joint input-state map. Each normalized left-eigenmode projection bound from PSI106 is a lower bound on F when optimized over pulse, not an upper bound.

For normal A, spectral diagonalization gives F=max_lambda (1-|lambda|^(2L)) |lambda|^(2K), hence the PSI106 single-mode envelope B(K,L)=L/(K+L)*(K/(K+L))^(K/L), K>0, bounds total energy too. Normality is indispensable to this argument. In general W has off-diagonal terms in modal coordinates; a collective pulse can exceed B. There is no contradiction with individual projection bounds.

Let r be dimension of reachable subspace Hc=span{A^j b:j>=0}. Hc is invariant under A and its orthogonal complement is invariant under A*. On that complement b*=0, AA*+bb*=I implies A* is isometric, hence unitary there in finite dimension; Hc reduces A. On Hc all eigenvalues have modulus <1: any unit-modulus adjoint eigenvector w would have b*w=0 and w*A^j b=0 for every j, contradicting reachability. Telescoping and decay give sum_{j>=0}||A^j b||²=r. The sequence f_j=||A^j b||² is nonincreasing by contraction. Thus for K>=0,L>=1,

F<=min(1,tr W,L f_K, L r/(K+L)).

The final bound follows because the average of the last L terms of the prefix of length K+L is no larger than that prefix's average; the prefix sum is <=r. This is an all-input finite-dimensional bound, not a uniform physical continuum bound (r may diverge as dt decreases). For fixed finite model the reachable component actually decays exponentially up to polynomial Jordan factors, with geometry-dependent constants. Dark states prepared internally are excluded by the from-rest incident condition.

For this junction, dim dark = g=gcd(N,M) if N/g and M/g both odd, else zero. Indeed an eigenvector at |lambda|=1 loses no lead energy, so its two oldest entries are opposite. The update then sends each oldest entry to its own newest with minus sign and shifts histories, giving lambda^N=lambda^M=-1. Conversely such roots give an opposite-oldest eigenvector and no leakage. Write N=g n,M=g m with coprime n,m. If both odd then lambda^g=-1 is precisely the common root condition (Bezout exponents summing to an odd number); if opposite parity the equations are inconsistent (raise each equation to the other's reduced exponent). Each common root gives a one-dimensional dark eigenspace. The unitary part is diagonalizable, so r=N+M-dim dark. This parity effect is ordinary commensurate delay physics, not prime-specific.

Equal arms N=M supply a separate exact control. The symmetric bright sector is an N-bin shift with roundtrip multiplier 1/3; the antisymmetric sector is dark. At L=l N and K=k N, F=(1-9^(-l))*9^(-k). This is measured from the lead only.

## Exact counterexample beyond the longest single delay

Take N=1,M=2,L=1. Unit single-bin incident pulse gives b=(2/3,2/3,0). A maps (x,y,z) to ((-x+2z)/3,(2x-z)/3,y). At K=5 (five times the short delay and 2.5 times the long delay), direct rational recurrence gives A^5 b=(166,-188,150)/729. Therefore F=85400/531441=0.1606951665..., whereas B(5,1)=3125/46656=0.0669795953... . Exact rational inequality; not numerical extrapolation. This falsifies extension of the single-mode envelope to all reciprocal lossless networks, even after both individual arm delays have elapsed. It does not falsify RH as a physical hypothesis. No assertion of arbitrarily long violation at fixed geometry.

Laboratory discriminator: three equal-impedance transmission lines with two reflecting delay stubs; independently measure roundtrip times tau and 2tau and junction scattering coefficients. Inject one calibrated flat real quadrature pulse of duration tau, starting from empty arms. Wait 5 tau after pulse, integrate both arms' internal traveling-wave energy. In ideal nondispersive limit predict 16.0695% stored versus the incorrect 6.698% upper bound obtained by applying single-mode optimization to total energy. Measure lead emission simultaneously (83.9305% total). Control equal arms, varied ratio, attenuation and bandwidth; finite pulse edges, impedance mismatch and finite propagation dispersion change ideal prediction. Larger geometries: use matched collective real pulse and compare to individual-mode receiver. The packet need not be prime-labelled. Bin resolution means a specific ideal piecewise-constant drive basis, not a claim of arbitrary continuous waveform equivalence.

## Executed certificate

Container Python NumPy/SciPy (OPENBLAS_NUM_THREADS=1). 8 finite geometries x 3 load lengths x 4 wait lengths = 96 complete normalized optimal-pulse histories with independent direct scattering/shift recurrence, 96 Gramian telescoping checks and 96 eigenspectrum/dark-count checks. Exact Fraction recurrence for K=0,...,8, with strict counterexample at K=5. Geometry list: (13,21),(34,55) golden approximations; (17,27) approximates 2^(2/3); (12,17) approximates sqrt2; seeded random (19,26); equal-delay (13,13); odd/odd (11,17); opposite parity (13,20). Golden 13/21 approximation itself has one exact dark state, which is inaccessible; don't treat as irrational. All final assertions passed. Preliminary exploratory loop had a duplicate geometry label and an unnormalized fallback when optimum was numerically negligible; corrected both before final execution and retained this disclosure. Final inputs always unit norm. For opt<=1e-22 fallback normalized first-bin pulse agrees to absolute tolerance, not relative optimality.

Final measured max total energy-budget discrepancy 5.218048215738236e-15; max entrywise Gramian telescoping discrepancy 7.771561172376096e-16; max final stored energy versus optimum absolute discrepancy 5.551115123125783e-16. 50/96 cases numerically exceeded continuous single-mode envelope by >1e-8; maximum factor 3.8365485952690657. Example values (geometry, load/tau1, wait/tau1, total optimum, best eigenprojection, single-mode envelope):
- golden 13,21: 1,2, .567216335, .147544197, .1481481481.
- golden 34,55: 1,40, .009442425468, .009067984482, .009083673749.
- generic power 17,27: 1,2, .564617524, .1475248072, .1481481481.
- random 19,26: 1,10, .04468017846, .03500664413, .03504938995.
- equal 13,13: 1,2, .0109739369, .0109739369, .1481481481.

No golden-specific advantage; controls and time windows investigator-selected, not statistically sampled populations except one seeded finite ratio. No interval-enclosed eigenvalues, continuum/bandwidth convergence, attenuation experiment this cycle, independent audit or laboratory validation. Exact rational counterexample and finite-dimensional theorem do not require numerical tolerances. Ordinary passive control and nonnormal transient physics; no scientific novelty claimed. No autonomous prime spectrum or fundamental RH-related physical law derived.

Replay (executed final):
~~~python
import numpy as np
from scipy.linalg import eigvals, eigh
from math import gcd
from fractions import Fraction as F

def matrices(N,M):
 d=N+M; A=np.zeros((d,d)); b=np.zeros(d); b[[0,N]]=2/3
 for i,n in [(0,N),(N,M)]:
  A[i+1:i+n,i:i+n-1]=np.eye(n-1)
 A[np.ix_([0,N],[N-1,d-1])]=np.array([[-1,2],[2,-1]])/3
 c=np.zeros(d);c[[N-1,d-1]]=2/3
 U=np.block([[A,b[:,None]],[c[None,:],np.array([[-1/3]])]])
 assert np.max(abs(U.T@U-np.eye(d+1)))<1e-14
 return A,b,c

def calc(N,M,L,K):
 A,b,c=matrices(N,M);d=len(b);V=np.empty((d,L));Q=np.linalg.matrix_power(A,K);v=Q@b
 for j in range(L):
  V[:,L-1-j]=v;v=A@v
 W=V@V.T; R=np.linalg.matrix_power(A,K+L)
 resid=np.max(abs(W-Q@Q.T+R@R.T)); assert resid<2e-12
 val,w=eigh(W,subset_by_index=[d-1,d-1]);opt=val[0];u=V.T@w[:,0]/np.sqrt(opt) if opt>1e-22 else np.eye(1,L)[0]
 assert abs(u@u-1)<1e-10
 x=np.zeros(N);z=np.zeros(M);out=0.;err=0.;inc=0.
 for a in np.r_[u,np.zeros(K)]:
  p,q=x[-1],z[-1];y=(-a+2*p+2*q)/3
  x=np.r_[(2*a-p+2*q)/3,x[:-1]];z=np.r_[(2*a+2*p-q)/3,z[:-1]]
  out+=y*y;inc+=a*a;err=max(err,abs(x@x+z@z+out-inc))
 e=x@x+z@z;assert abs(e-opt)<1e-11 and err<1e-10
 q=np.minimum(1,np.abs(eigvals(A))**2);g=gcd(N,M);dark=g if (N//g)%2 and (M//g)%2 else 0
 assert np.count_nonzero(abs(q-1)<1e-9)==dark
 modal=np.max((1-q**L)*q**K);env=L/(L+K)*(K/(L+K))**(K/L) if K else 1
 assert modal<=opt+1e-10 and opt<=1+1e-12
 tr=np.trace(W);assert opt<=min(1,tr,L*np.linalg.norm(Q@b)**2,L*(d-dark)/(K+L))+1e-11
 if N==M:assert abs(opt-(1-9.**(-L/N))*9.**(-K/N))<1e-11
 return opt,modal,env,err,resid,tr,abs(e-opt)

if __name__=='__main__':
 v=[F(2,3),F(2,3),F(0)];exact=[]
 for k in range(9):
  e=sum(x*x for x in v);env=F(k**k,(k+1)**(k+1));exact.append((e,env));x,y,z=v;v=[(-x+2*z)/3,(2*x-z)/3,y]
 assert exact[5][0]==F(85400,531441)>exact[5][1]==F(3125,46656)
 rng=np.random.default_rng(107);sets=[('gold',13,21),('gold',34,55),('power',17,27),('sqrt2',12,17),('random',19,int(rng.integers(25,39))),('equal-delay-dark',13,13),('odd-odd-dark',11,17),('opposite',13,20)]
 rows=[]
 for name,N,M in sets:
  for lt in [1,4,8]:
   for kt in [2,10,40,160]:
    a=calc(N,M,lt*N,kt*N);rows.append((name,N,M,lt,kt,*a));print(name,N,M,lt,kt,*[f'{x:.10g}' for x in a], 'ratio',a[0]/a[2])
 print('SUMMARY',len(rows),sum(x[5]>x[7]+1e-8 for x in rows),max(x[5]/x[7] for x in rows),max(x[8] for x in rows),max(x[9] for x in rows),max(x[11] for x in rows))
 print('EXACT',exact[5])
~~~

RESUME HERE: P1/G1 remain open. Next distinct physical question: replace sample-bin model by actual continuous-time finite-bandwidth pulse preparation, and derive a delay-resolution-independent access/retention constraint or demonstrate its failure using ordinary reciprocal geometry, comparing power-law/random controls. Avoid merely repeating finite Gramian parameter sweeps; check manager board and prior scattering lane first. No changes to historic evidence or schedules.
