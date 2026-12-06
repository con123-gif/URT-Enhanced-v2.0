# P-Z116 — Bose exchange cycles, gap-resolved arithmetic partition match and real-time discriminator
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite ideal model and derived crossover, P1/G1 OPEN. Manager audit requested. No routine notification: known exchange-cycle mechanism, not a new fundamental law.

Preflight: root AGENTS, dedicated BOARD (latest P-M122, M1 arithmetic mean/variance and PD(1) law), ZERO_EXCLUSION.md (P-Z25 tail), prior P-Z115 exact commit 8462f02946ff6d83a1d3d30467ec60dfa41a2310 (finite quantum pump, symmetric pair occupations fail both arithmetic moments), docs/RESEARCH_STATE.md 91e1c96f, separate log 4fccb595 and protocol ca67d897 opening, continuity protocol checked. Board keyword search found no explicit Bose permutation-cycle model; full auxiliary records and historical transcripts not recovered. This is the complementary mechanism, not a rerun of pair creation: *exchange cycles*, rather than mode populations, match the arithmetic partition in an independently defined equilibrium Hamiltonian. This connection to uniform permutations in an ideal condensate is established physics; see Ueltschi https://arxiv.org/abs/math-ph/0605002 and https://arxiv.org/abs/0712.2443, Betz/Ueltschi https://arxiv.org/abs/0711.1188. No novelty claim for uniform-cycle or PD laws. Dedicated lane record only; old Cathedral queue, gates and workflows untouched.

## Independent Hamiltonian and exact cycle statistics
N identical ideal bosons, finite set of orthogonal one-particle eigenmodes of energies epsilon_i >=0, ground energy shifted to zero, canonical fixed N and inverse temperature beta. H=sum_i epsilon_i n_i, number and energy conserved under unitary dynamics; beta specifies preparation, not a clock. Put e_i=beta epsilon_i dimensionless and z_k=Tr exp(-k beta h)=sum_i exp(-k e_i). Symmetrization of the N-particle tensor trace gives Z_N=(1/N!) sum_{permutations pi} product_{cycles c} z_|c|: tracing in product eigenbasis forces each cycle to a single mode. Conditional on its occupation counts n_i, the colored permutation consists of independent uniform permutations of n_i objects. All weak compositions are weighted by exp(-sum_i e_i n_i)/Z_N; this follows by counting colored permutations, whose multiplicity after normalization is one for each composition. No arithmetic inserted. This is the auxiliary exchange-cycle probability in the canonical trace, not a directly measurable particle trajectory.

For one uniform permutation on m objects, let S=sum_c |c|^2. E count of k-cycles =1/k, and E ordered distinct cycles of lengths k,l =1/(kl) if k+l<=m (otherwise zero), by direct label selection. Hence A_m=E S=m(m+1)/2 and B_m=E S^2=sum_{k<=m} k^3+sum_{k+l<=m} kl=m(m+1)(7m^2+7m-2)/24. Both zero for m=0. For fixed occupations n_i the independent colors add: E S=sum A_i and E S^2=sum B_i+2 sum_{i<j} A_i A_j. Compare U=S/N^2 to arithmetic M1 U=sum_p (v_p(n) log p/log n)^2, whose limiting mean and variance are 1/2,1/24. With one ground mode and any finite collection of fixed positive excited gaps at fixed beta, excited occupations remain tight as N->infinity: their independent geometric weights conditioned on total<=N converge in total variation by monotone normalization. Therefore U's first two moments converge to 1/2,7/24, giving variance 1/24. Uniform-permutation cycle convergence to PD(1) is established separately; only the moments are rederived here. More than one exactly degenerate ground mode instead gives uniform weak compositions in the ground sector and different moments. In particular four degenerate modes give limiting mean 1/5, from the uniform simplex moments.

## Gap crossover and physical clock discriminator
Two modes, energies 0,Delta >=0. At fixed N, probability n_-=j is proportional to exp(-beta Delta j), j=0..N. At a=N beta Delta fixed, x=j/N converges by Riemann sums to density exp(-a x)/integral_0^1 exp(-a u)du. The first two limiting U moments are integrals under this density of
 m1(x)=[x^2+(1-x)^2]/2;
 m2(x)=7/24 [x^4+(1-x)^4]+x^2(1-x)^2/2.
At a=0 the pair is (1/3,2/15), variance 1/45; as a->infinity the arithmetic pair (1/2,7/24) is recovered. Thus a genuine independent spectral splitting controls the *auxiliary* arithmetic-like statistic; no arithmetic coupling required. The crossover is at beta Delta~1/N, not a universal fixed energy scale. Fixed positive gaps, including generic power and randomized controls, yield the same limiting statistic, so a match is not discriminating evidence of RH. This is stronger than matching the mean alone as in P-Z115.

Use an actual reciprocal two-mode oscillator Hamiltonian H=Delta/2 [N-(a_L^dag a_R+a_R^dag a_L)] on a fixed-N sector. Eigenmodes are symmetric/antisymmetric, energies 0,Delta. Its canonical coherence C=<a_L^dag a_R+a_R^dag a_L>/N=1-2E x can be independently measured by interference; Var(x) follows from number measurements in the antisymmetric mode. In the finite system E U = E[(x^2+(1-x)^2)/2]+1/(2N), exactly = (1+C^2)/4+Var(x)+1/(2N). Here U is still an auxiliary statistic calculated from the trace, not a measured real-time cycle. At beta Delta=0, coherence zero and exchange Hamiltonian vanishes. In a distinct coherent preparation |N,0>_LR, number-conserving unitary dynamics gives <n_R(t)>/N=sin^2(Delta t/(2 hbar)); proof by evolving each creation operator under the one-particle 2x2 Hamiltonian. The distribution is binomial, total number and energy expectation exactly conserved. Physical return period 2pi hbar/Delta; in the crossover family Delta=a/(N beta) it grows linearly with N at fixed a>0, not logarithmically. At fixed gap the partition match coexists with a single real-time frequency. Thus even a full known PD(1) match does not supply the prime-log spectrum, H(s), h(T) or the echo tail. No new arithmetic spectral claim. Physical discriminator: calibrate N, temperature, normal-mode splitting and coherent transfer period independently, measure eigenmode occupations and coherence across the 1/N crossover. Test the thermal population prediction separately from the coherent transfer; do not interpret imaginary-time permutation cycles as elapsed time or assert that cycle lengths are direct detector observables. Ideal noninteracting fixed-N assumptions, preparation of canonical ensemble, loss, interactions and finite mode truncation are key limitations.

## Executed certificate
Local Python/NumPy/SciPy, 32 canonical configurations (four N and eight spectral profiles), two independent recurrences (occupation convolution and distinguished-label cycle recursion), plus 303 exact diagonalization time samples in 3 fixed-N quantum systems. No CI or laboratory execution. Maximum relative partition/absolute normalized moment discrepancy 6.661338147750939e-16. Maximum conservation or analytic population error 8.104628079763643e-15. N=2048 mean/variance:
four-degenerate .200390625/.007648829487817636; power .49539259258332397/.040912910303515126; random .4979295315176039/.04132638428896998; two-fixed .49804954681662184/.04134803126340056;
cross a=0 .3336588541666667/.02226563028266859; a=1 .33637734542866965/.022777550249930875; a=4 .3660515230183186/.027565890035047252; a=16 .4457700111342051/.035318532278761944.
All assertions passed locally. These are finite checks of independently derived exact formulas, not evidence of a new law. Parameters, random seed, mode count and N chosen by investigator, not fitted.

Reproduction (executed):
```python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad

def occ(N,e):
 n=np.arange(N+1,dtype=float); A=n*(n+1)/2; B=n*(n+1)*(7*n*n+7*n-2)/24
 Z=np.zeros(N+1);Z[0]=1;M=Z*0;Q=Z*0
 for x in e:
  w=np.exp(-x*n);c=lambda a,b:np.convolve(a,b)[:N+1]
  Z,M,Q=c(Z,w),c(M,w)+c(Z,w*A),c(Q,w)+2*c(M,w*A)+c(Z,w*B)
 return np.array([M[N]/Z[N]/N**2,Q[N]/Z[N]/N**4]),Z

def cyc(N,e):
 k=np.arange(1,N+1,dtype=float);z=np.exp(-k[:,None]*e).sum(1)
 Z=np.ones(N+1);A=np.zeros(N+1);B=A.copy()
 for n in range(1,N+1):
  a=k[:n];w=z[:n]*Z[n-1::-1];Z[n]=w.sum()/n;w=w/w.sum()
  A[n]=w@(a*a+A[n-1::-1]);B[n]=w@(a**4+2*a*a*A[n-1::-1]+B[n-1::-1])
 return np.array([A[N]/N**2,B[N]/N**4]),Z

def lim(a):
 z=quad(lambda x:np.exp(-a*x),0,1)[0]
 return np.array([quad(lambda x:np.exp(-a*x)*(x*x+(1-x)**2)/2,0,1)[0],quad(lambda x:np.exp(-a*x)*(7/24*(x**4+(1-x)**4)+x*x*(1-x)**2/2),0,1)[0]])/z
rng=np.random.default_rng(116);random=np.r_[0,rng.uniform(.1,1.,3)]
worst=0
for N in [32,128,512,2048]:
 for label,e in [('degenerate',np.zeros(4)),('power',np.r_[0,.2*np.arange(1,4)**.5]),('random',random),('two-fixed',np.array([0,.2]))]+[(f'cross-{a}',np.array([0,a/N])) for a in [0,1,4,16]]:
  p,Z=occ(N,e);q,Y=cyc(N,e);err=max(np.max(abs(p-q)),np.max(abs(Z/Y-1)));worst=max(err,worst);assert err<1e-10
  if N==2048:
   print(N,label,p[0],p[1]-p[0]**2, 'lim',lim(float(label[6:])) if label.startswith('cross-') else '')
   if label.startswith('cross-'):assert max(abs(p-lim(float(label[6:]))))<.001
   elif label=='degenerate':assert abs(p[0]-.2)<.001
   else:assert max(abs(p-np.array([.5,7/24])))<.01
print('max recurrence discrepancy',worst)
maxerr=0
for N in [8,32,128]:
 j=np.arange(N+1);off=-.5*np.sqrt((j[:-1]+1)*(N-j[:-1]));H=np.diag(np.full(N+1,N/2))+np.diag(off,1)+np.diag(off,-1)
 E,V=eigh(H); assert np.max(abs(E-j))<1e-10
 for t in np.linspace(0,2*np.pi,101):
  u=V@(np.exp(-1j*t*E)*V[0,:]);p=abs(u)**2
  err=max(abs(p.sum()-1),abs(p@j/N-np.sin(t/2)**2),abs(np.vdot(u,H@u).real/N-.5));maxerr=max(maxerr,err);assert err<1e-10
print('max dynamics error',maxerr)
```

RESUME HERE: do not rerun Bose partition fits. The arithmetic unsigned partition is independently reproduced by exchange symmetry and is therefore nondiagnostic; the real-time transfer remains nonarithmetic. Next seek a physically measurable phase-sensitive exchange-loop response with genuinely derived multiple return frequencies (rather than imaginary-time cycle statistics), or retire this family if no such discriminator is available. G1 H(s) tail estimate unpaid. Manager requested to audit exact colored-cycle and crossover identities. No schedule modifications.
