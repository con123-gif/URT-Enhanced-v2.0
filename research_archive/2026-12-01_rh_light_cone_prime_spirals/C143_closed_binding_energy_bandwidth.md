# C143 — binding-energy bandwidth obstruction to autonomous pair formation (2026-12-07)

Exact Certification lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite-Hamiltonian bound and numerical certificate. P1/G1 OPEN. Manager handoff here, not a board edit. Preflight: AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, current board 8509b52a through M138; M127/M128 already fulfilled by C131/C132. C141/C142 established static paired transparency and thermal clustering obstruction. AS105 concerns a symmetry-protected staggered on-site doublon, AS118 concerns two-body binding threshold/contact spectroscopy, AS50/51 include an explicit binding-energy receiver. The present model instead tests formation of ANY adjacent pair in an isolated finite-bandwidth hard-core matter sector, with extra particles available to carry kinetic energy. No claim of literature novelty; history search is incomplete. Native CI PASS at 81ac6ab run 47821513685, unrelated to this certificate. No new workflows, gate changes, schedule changes or old-file edits.

## Hypothesis and all-time prediction

Stronger attraction may not increase formation of the paired material needed for C141's protected wave response, if no independent degree of freedom absorbs binding energy. Consider n hard-core bosons on a ring of L sites. In the fixed-n occupation basis H=K-U B, where K is real symmetric hopping of particles to unoccupied sites (hard-core bosons, no fermionic signs), B=sum_j n_j n_(j+1) counts occupied nearest-neighbor bonds, U>0. H is time independent; energy, all energy moments, particle count and norm are exactly conserved. No prime, zeta, golden ratio or prescribed pair correlations. Units J (hopping energy), hbar/J (time), lattice pitch (length); U denotes binding energy in the same units as K. For each single-particle site sum of absolute hopping coefficients <=2J, maximum row sum of |K| <=2nJ, hence spectral norm <=2nJ (symmetric matrix). Write kappa for actual maximum many-body row sum.

Prepare normalized psi0 with B psi0=0, so H psi0=K psi0. Under autonomous evolution psi(t), ||H psi(t)||=||H psi0||=||K psi0||=h0. Since U B psi=K psi-H psi, triangle inequality gives U ||B psi||<=kappa+h0. Because B is a nonnegative integer-valued diagonal operator, projection onto any adjacent pair obeys

P_t(B>=1) <= <B^2>_t <= (kappa+h0)^2/U^2,

uniformly at all times, and P_t(B>=b)<= (kappa+h0)^2/(b U)^2 for integer b>=1. This is stronger at large U than a bound from first energy moment alone. The inequality holds without a small-time approximation, regardless of the hopping graph or the presence of other particles within the fixed finite sector. At nearest-neighbor hopping J with all initial particles at distance >=3, the 2n single-hop destinations are distinct, so h0=sqrt(2n)J. In contrast, an initially bound state is not covered. The bound need not be sharp, nor does it hold with the same numerator for an externally driven or energy-exchanging matter sector. It becomes weak at large n for fixed U/J; no thermodynamic-limit conclusion. An adjacent pair is a geometric event, not a spectrally bound eigenstate or even-run transparency guarantee.

Physical discriminator: prepare two to four spatially separated hard-core particles in a finite optical lattice, calibrate hopping, attraction and preparation energy second moment independently, and measure nearest-neighbor occupancy correlations over time for increasing attraction. The probability of even a single adjacent pair is suppressed at least quadratically in J/U once binding energy exceeds the finite kinetic/initial-energy-moment budget. Extra finite particles increase that budget but do not remove the all-time bound. A bath or additional band with sufficient energy capacity could alter this prediction; test with an independently calibrated energy sink in a future distinct model. This experiment does not generate or test an emergent logarithmic spectrum and is not a general pairing or RH no-go.

## Executed numerical receipt

Local container Python NumPy/SciPy 1.17.0, seed 143. 12 sites, n=2,3,4 (66,220,495 basis states), uniform nearest-neighbor, normalized inverse-square distance hopping and normalized random nearest-neighbor strengths. All controls share maximum single-particle row sum 2; actual many-body maximum is used in the bound. Initial occupied sites 0,3,...,3(n-1). Five strengths U/J=0,2,8,32,128. 45 sparse exponential propagations each at 121 samples over dimensionless time 0..6; 15 independent dense eigensystem propagations for n=2. All assertions passed. Max norm, absolute energy expectation, absolute second energy moment, and cross-method state discrepancy respectively 2.10831352e-13, 2.00839350e-13, 1.51345603e-12, 2.72327182e-14. U=0 is a no-attraction control; time averages and maxima are finite sampled values, not infinite-time limits.

Selected peak adjacent-pair probabilities (U/J 0,2,8,32,128):
n=2 uniform .268390978,.204444388,.024603682,.001025004,.000056095; power .224262579,.148219898,.012930645,.000655754,.000024683; random .297920776,.105517485,.009330296,.000444606,.000026412.
n=3 uniform .592092609,.414804436,.049473424,.002187447,.000118248; power .530417948,.314487586,.025838088,.001438576,.000071049; random .595827053,.421123495,.035704818,.001916374,.000107809.
n=4 uniform .894157006,.730300716,.098159569,.004626138,.000250246; power .825205851,.566706849,.051591635,.003016697,.000140984; random .828877972,.557819561,.044638991,.002500713,.000142882.
At U/J=128 the nine analytic probability caps range .001757179 to .007156667; none of the sampled second bond moments exceeded the cap. The upper bound (not a fitted exponent) is exact all-time; the numerical maxima are merely a finite-grid illustration.

Limitations: selected sizes, binding strengths, initial Fock states, one random hopping realization; ideal hard-core single-band model, no receiver, bath, preparation dynamics, wave transmission or laboratory validation. Inverse-square control includes nonlocal hopping, not literal relativistic propagation. SciPy issued a dtype-casting FutureWarning for integer diagonal input (float output in this version); no numerical assertion failed. Independent dense method only on n=2; no CI replay of this certificate. No substantial fundamental discovery or decisive falsification of the broader RH-as-physics hypothesis; do not notify user. Manager audit requested for norm/energy-second-moment bound and scope. Next: compare with prior AS50/51 before introducing any new sink; avoid duplicate receiver sweeps.

Executed replay:
~~~python
import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
L=12; rng=np.random.default_rng(143)
# Single-particle kinetic adjacency, row-sum <=2 in units of J.
base=np.zeros((L,L))
for i in range(L):base[i,(i+1)%L]=base[(i+1)%L,i]=1
power=np.zeros_like(base)
for i in range(L):
 for j in range(i+1,L):power[i,j]=power[j,i]=min(j-i,L-j+i)**-2
rand=base.copy()
for i in range(L):rand[i,(i+1)%L]=rand[(i+1)%L,i]=rng.uniform(.3,1.7)
for M in (power,rand):M*=2/np.max(M.sum(1))
errs=np.zeros(4);count=0
for n in (2,3,4):
 states=list(combinations(range(L),n)); index={s:i for i,s in enumerate(states)}
 B=np.array([sum((i+1)%L in s for i in s) for s in states]);start=index[tuple(range(0,3*n,3))];assert B[start]==0
 psi=np.zeros(len(states));psi[start]=1
 for name,M in [('uniform',base),('power',power),('random',rand)]:
  rr=[];cc=[];vv=[]
  for col,s in enumerate(states):
   for i in s:
    for j in np.flatnonzero(M[i]):
     if j not in s:rr.append(index[tuple(sorted((set(s)-{i})|{int(j)}))]);cc.append(col);vv.append(-M[i,j])
  K=coo_matrix((vv,(rr,cc)),shape=(len(states),)*2).tocsr();assert (K-K.T).nnz==0
  kn=float(np.max(np.asarray(abs(K).sum(axis=1)).ravel()));h0=np.linalg.norm(K@psi);assert kn<=2*n+1e-12
  for U in (0.,2.,8.,32.,128.):
   H=K-U*diags(B);tt=np.linspace(0,6,121)
   Y=expm_multiply(-1j*H,psi,start=0,stop=6,num=len(tt),traceA=-1j*H.diagonal().sum());HY=(H@Y.T).T
   p=abs(Y)**2;prob=p[:,B>0].sum(1);bb=p@(B*B); norm=max(abs(p.sum(1)-1));energy=max(abs(np.sum(Y.conj()*HY,axis=1)));second=max(abs(np.sum(abs(HY)**2,axis=1)-h0*h0));bound=min(1,((kn+h0)/U)**2) if U else 1.
   assert np.isfinite(Y).all() and norm<1e-9 and energy<1e-8 and second<1e-7
   if U:assert max(bb)<=((kn+h0)/U)**2+1e-10
   # independent spectral replay on the smallest two-particle sector
   if n==2:
    e,V=eigh(H.toarray());ref=(np.exp(-1j*tt[:,None]*e)*(V.T@psi))@V.T;cross=np.max(abs(Y-ref));assert cross<1e-8;errs[3]=max(errs[3],cross)
   errs[:3]=np.maximum(errs[:3],[norm,energy,second]);count+=1
   print(n,name,U,'kn',round(kn,6),'h0',round(h0,6),'peak',round(max(prob),9),'mean',round(np.mean(prob),9),'bound',round(bound,9),flush=True)
print('count',count,'max norm energy H2 cross',errs)
~~~
