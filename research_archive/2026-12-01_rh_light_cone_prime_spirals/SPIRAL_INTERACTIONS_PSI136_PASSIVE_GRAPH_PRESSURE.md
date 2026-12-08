# PSI136 — passive wave graphs: half-entropy bound is not a universal threshold
2026-12-08. Manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-network identities and strictness result; P1/G1 OPEN. Preflight root AGENTS, continuity, RESEARCH_STATE and old log openings, research protocol, current CI summary (47946411852 for unrelated 8ee20b4), BOARD M149 tail and keyword search of returned full board, SPIRAL_INTERACTIONS tail, PSI135 full report (1844aca2b888ae274d5afa668ff60a41b7f7d2fc). Previous invariant-flux result is prior, not repeated. Manager M149 deals with gravitational escape; earlier manager Kirchhoff work uses a junction or identical confined arms, not this graph pressure comparison. No exhaustive auxiliary archive or full historical transcript retrieval. No literature priority claim; no protected workflows, registry, physical gates, old files or schedules changed.

## Physical model and exact discriminator

Take a finite connected simple undirected d-regular network, d=3 or 4. Each edge is a lossless string of identical wave speed c and impedance, length ell*L_e, with no external drive. Continuity of displacement and vanishing sum of outward derivatives at each massless junction give scattering S_ij=2/d-delta_{reverse}, where incoming bond j ends at the start of outgoing bond i; zero otherwise. Derive by writing the common junction value as incoming plus outgoing amplitudes on each port: sum of outward derivatives gives common value 2/d times sum of incoming amplitudes. The local matrix 2J/d-I is real orthogonal, so S is orthogonal after bond permutation. The wave energy integral (u_t^2+c^2 u_x^2)/2 is conserved, with flux at a node cancelling by the junction law. For angular frequency omega use dimensionless k=omega*ell/c. Propagation U(k)=diag(exp(i*k*L_i))S is unitary for real k; L_i=L_reverse. No primes, zeta amplitudes or arithmetic modes are imposed. Graph topology and metric choices are independent experimental controls. Ideal zero-inertia junctions and equal impedances are assumptions, not empirical facts.

Let C_ij=1 on allowed transitions, P_ij=|S_ij|^2, A(s)_ij=C_ij exp(-s L_i), M(s)_ij=|S_ij| exp(-s L_i). P is doubly stochastic. All allowed transitions including reflections are nonzero for d=3,4. Define h>0 by rho(A(h))=1 and g>0 by rho(M(g))=1. Irreducibility, positive lengths and strictly decreasing spectral radii give unique roots. They are inverse-length pressures for path count and absolute amplitude, NOT rates of actual dissipated wave energy. In physical units multiply by c/ell for rates per flight time. Squared-amplitude transport P weighted by exp(-s L_i) has root exactly s=0 by stochasticity.

These roots describe the abscissae for the positive closed-path generating sums, with primitive cycle meaning not a repetition of a shorter directed cycle, modulo cyclic shift. For any finite matrix B with rho(B)<1, -log det(I-B)=sum_{m>=1} tr(B^m)/m. Expand tr into closed walks: a primitive cycle of period r has r marked cyclic shifts in its j-fold repetition, so dividing by jr leaves weight w^j/j. Thus the series equals sum_primitive sum_{j>=1} w^j/j. For positive matrices here, Perron-Frobenius and a subsequence of powers divisible by the period give divergence at and above radius 1. At s>=0 with individual primitive weight uniformly below 1 (at positive roots h,g, or at s=0 for P), the repeat sum is bounded between w and a constant times w, so primitive sums have the same threshold. Monotonicity gives divergence below it. This does NOT identify weighted cycles with arithmetic primes. A finite graph has arbitrarily many repeated and primitive paths, independently of arithmetic.

Exact half-entropy inequality: M(h/2) is the entrywise geometric mean of P and A(h). With y>0 the PF right vector of A(h) and z_i=sqrt(y_i), Cauchy-Schwarz row by row gives
 (M(h/2) z)_i <= sqrt((P 1)_i (A(h)y)_i)=z_i.
Hence rho(M(h/2))<=1 and g<=h/2. If equality holds, positive left PF vector forces equality in every row; equality in Cauchy-Schwarz requires P_ij=A(h)_ij y_j/y_i for all allowed edges. In particular the product of P around ANY directed closed walk must equal exp(-h times its total length). This is a necessary condition, not just a count heuristic.

For d=3, each two-step bond reversal has probability (1/9)^2=1/81, so equality would require h L_e=log 9 for every edge. It forces all lengths equal; then h L_e=log 3 from rho(C)=3, contradiction. Thus g<h/2 for EVERY such metric 3-regular graph. For d=4, every transition probability is 1/4, so two-step reversals require h L_e=log 4 for every edge. Equality therefore forces equilateral lengths, and conversely equilateral gives h=log4/L, g=log2/L. In an equilateral degree-three graph g=log(5/3)/L, h=log3/L and 2g/h=.9299470414357. These are exact, dimensionally calibrated, unfitted controls. General degree and unequal impedance not covered.

Signed cancellation: at real k the amplitude of a closed walk w of m steps is a_w(k)=product of S entries times exp(i*k*sum L_i). The coherent trace T_m=tr(U(k)^m)=sum_w a_w(k), with marked walks counted. Its square contains explicit signed pair interference sum_{w!=v} (product S_w S_v) exp(i*k*(L_w-L_v)), paired into cosines. The total is bounded by B^2 for B=number of directed bonds, because U is unitary. In contrast the absolute sum tr(|S|^m) grows exponentially along multiples of the graph period, and tr(P^m)<=B. The half-entropy inequality describes absolute weights only; it does not predict signed phase decay or a complex zero line. The coherent trace has no universal half-rate and need not decay with m in a finite closed system.

Mode count is a separate observable: for positive k, U(k) eigenvalue 1 is exactly the wave matching condition on the finite metric graph (including multiplicity; traveling-wave representation on each edge is invertible for k>0). Eigenphase motion is positive because U'(k)=i diag(L) U(k); simple eigenphase derivative is the expectation of diag(L), and in a degenerate subspace the first derivatives are eigenvalues of its positive compression. Consequently for endpoints avoiding eigenvalue 1 the number of mode crossings is
 N(k0,k1)=[(k1-k0) sum_i L_i - (sum principal phases at k1 - sum principal phases at k0)]/(2 pi),
using phases in [0,2pi). Independent Dirichlet/Neumann bracketing by separating all edges bounds the count at k>0 between sum_e floor(k L_e/pi) and sum_e (floor(k L_e/pi)+1) if counting zero eigenvalues in the upper bound; at endpoints off the separated edge spectrum ceil equals floor+1. This follows by form-domain inclusions with Dirichlet imposed or all vertex constraints removed. Thus fixed compact graph Weyl count is k*sum_e L_e/pi+O(number of edges), not k log k (nor a prime-log ladder). In a joint large-graph/high-k limit with bounded edge density per length the normalized density stays linear up to this uniform error. This does NOT exclude specially scaled infinite graphs, unbounded edge density, other dispersions or nonlinear dynamics. Primitive-path proliferation and coherent spectrum are distinct.

## Executed experiment (local Python/NumPy/SciPy, not CI)
N=8,16,32,64 vertices, d=3 ring plus opposite chords, d=4 ring plus next-nearest chords. Four metrics: equal; circle chords from vertex angles 2pi*i/phi^2; generic power-law lengths indexed by sorted edges; independent uniform random lengths seeded 136. All normalized to mean one; the golden control inserts golden geometry, not prime frequencies, and chord coincidences are not suppressed. 32 graph-metric profiles, 64 pressure roots, 96 positive-frequency mode counts, 160 coherent/absolute/energy trace comparisons. All assertions passed. Maximum stochasticity defect 0, unitarity defect 4.441e-16, distance of computed count to integer 9.095e-13; maximum discrepancy from linear mode count per edge .4952363 (all interval bracketing checks pass). For 32 vertices at m=32, k=.713, equilateral d=3: |T|=27.7427767, absolute sum 27961682.3459, energy sum 1.91339568; d=4: |T|=73.5422598, absolute sum 6107339877.40386, energy sum 1.42197587. Coherent-to-absolute ratios 9.92e-7, 1.20e-8; not fitted exponents. For N=64, 2g/h for equal/golden/power/random respectively: d=3 .9299470/.7905034/.3444159/.6642993; d=4 1/.9198699/.7102935/.8426282. Golden metric gives no exact saturation, nor a distinct arithmetic signature. Across all profiles equality only for equilateral degree four, as predicted. One random seed; power profile has shrinking shortest lengths with size, so do not extrapolate a uniform lower-length limit. No comparison to actual zeta modes because already no arithmetic selection is demonstrated by the model; no independent lab/CI or solver replay. Physical test: fabricate two equally impedanced passive networks, change junction degree or one edge length without introducing absorption, measure individual scattering coefficients and propagation delays, reconstruct path count/absolute-amplitude pressures, and compare closed-path pulse interference against the unitary trace bound. Actual energy stays conserved. This refutes a universal half-entropy identification for this class, not the broad RH-as-physics hypothesis.

Replay (executed via OPENBLAS_NUM_THREADS=1 python /tmp/psi136.py, exit 0):
~~~python
import numpy as np
from scipy.optimize import brentq
from math import pi,sqrt
rng=np.random.default_rng(136)
phi=(1+sqrt(5))/2
maxunit=maxcount=maxbracket=maxp=0.;ratios=[];cases=0;trials=0
for N in [8,16,32,64]:
 for d in [3,4]:
  edges=sorted({tuple(sorted((i,(i+j)%N))) for i in range(N) for j in ([1,N//2] if d==3 else [1,2])})
  bonds=[b for u,v in edges for b in [(u,v),(v,u)]]
  a=np.array(bonds);B=len(a);assert B==N*d
  S=np.where(a[:,0,None]==a[None,:,1],2/d-(a[:,1,None]==a[None,:,0]),0.)
  C=(S!=0).astype(float);P=S*S
  assert np.allclose(S@S.T,np.eye(B),atol=1e-14)
  maxp=max(maxp,np.max(abs(P.sum(axis=1)-1)))
  for kind in ['equal','golden','power','random']:
   if kind=='equal':l=np.ones(len(edges))
   elif kind=='golden':l=np.array([abs(2*np.sin(pi*(u-v)/phi**2)) for u,v in edges])
   elif kind=='power':l=(np.arange(1,len(edges)+1)/len(edges))**.7
   else:l=rng.uniform(.25,1.75,len(edges))
   l=l/l.mean();L=np.repeat(l,2)
   def rho(A):return max(abs(np.linalg.eigvals(A)))
   def pressure(A):return brentq(lambda s:rho(np.exp(-s*L)[:,None]*A)-1.,0, max(1.,np.log(d)/min(L)+1),xtol=1e-12)
   h=pressure(C);g=pressure(abs(S));R=2*g/h;ratios.append((N,d,kind,h,g,R));assert R<=1+1e-10
   if d==3 or kind!='equal':assert R<1-1e-6
   else:assert abs(R-1)<1e-10
   if kind=='equal':assert abs(h-np.log(d))<1e-10 and abs(g-np.log(np.sum(abs(S[0]))))<1e-10
   def U(k):return np.exp(1j*k*L)[:,None]*S
   def phases(k):return np.mod(np.angle(np.linalg.eigvals(U(k))),2*pi).sum()
   k0=.0137;ph0=phases(k0)
   for k in [1.137,10.137,100.137]:
    M=((k-k0)*L.sum()-(phases(k)-ph0))/(2*pi);m=round(M);maxcount=max(maxcount,abs(M-m));assert abs(M-m)<1e-7 and m>=0
    lo=np.floor(k*l/pi).sum()-np.ceil(k0*l/pi).sum();hi=np.ceil(k*l/pi).sum()-np.floor(k0*l/pi).sum();assert lo<=m<=hi
    maxbracket=max(maxbracket,abs(m-(k-k0)*l.sum()/pi)/len(edges))
   k=.713;V=U(k);maxunit=max(maxunit,np.max(abs(V@V.conj().T-np.eye(B))))
   e=np.linalg.eigvals(V);aev=np.linalg.eigvals(abs(S));pev=np.linalg.eigvals(P)
   for m in [2,4,8,16,32]:
    s=abs(sum(e**m));a0=sum(aev**m).real;p0=sum(pev**m).real
    assert s<=B+1e-7 and s<=a0+1e-6 and -1e-7<=p0<=B+1e-7
    trials+=1
   if N==32 and kind=='equal':print('TRACE',d,B,s,a0,p0,s/a0)
   cases+=1
for r in ratios:print('PRESSURE',*r)
print('SUMMARY',cases,trials,maxp,maxunit,maxcount,maxbracket)
~~~

RESUME HERE: P1/G1 open. No fundamental RH-related physical law established; no user notification warranted. Next use genuinely open or increasing-length-density wave networks with an independently derived geometric hierarchy, measuring coherent return-time spectral statistics versus path multiplicity at fixed total impedance. Seek an independently derived non-Weyl density or explicit cutoff obstruction, not another finite graph pressure sweep. Audit requested of the PF equality condition, primitive cycle repetition argument and positive-frequency winding count. Manager can use this owned report; BOARD not edited. No broad no-go or physical gate closure.
