# P-Z112 — interacting autonomous permutation-sector return and its symmetry-breaking leakage

2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model; P1/G1 OPEN. Manager audit requested; no routine notification.

## Continuity
Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board 7ab48088 through M117, ZERO_EXCLUSION 9dcabf1b, exact P-Z111 ddbb18fb5be0ec61291a6fa638de3a1f9c7b207e read. Cathedral CI at 15:17:40Z PASS for existing checks, not this result. M117 retains this lane's protected degeneracy with energy exchange; its junction spectral counts and Integration's invariant ensemble work are distinct. P-Z111 used externally assigned propagation times; this model replaces them with autonomous noncommuting interactions. Recovered prior conversation summaries: Nov 30 18:42–18:46 prime resonator and log-spiral interface, Dec 1 06:23 arithmetic H, Dec 5 23:05 exchange-inversion protected nonradiating mode, Dec 6 13:22 P-Z111. No full transcripts or complete auxiliary archive retrieval; no novelty claim for standard permutation symmetry or spin return bounds. No old files/gates/workflows/schedules changed.

## Model and exact predictions
Use d>=2 two-level systems (or a linear coupled-mode simulator on 2^d configurations), physical Hamiltonian hbar*Omega*L, dimensionless time t=Omega*t_phys, independently calibrated Omega. Pauli operators X_i,Z_i; L=sum_i g_i X_i + J/(d-1) sum_{i<j} Z_i Z_j, all real. g_i and J dimensionless, finite all-to-all interaction deliberately chosen, no primes/logarithms/zeta input. Initial |0> is all Z_i=+1. Real symmetric L is reciprocal in the configuration basis. Evolution exp(-itL) unitary, conserved total energy, field and interaction contributions need not individually be conserved. For sum g_i^2=d, all profiles at fixed J have identical initial mean Jd/2 and variance d (apply L to |0>, distinct one-flip configurations). This compares more than mean energy alone. The J=0 controls do not match the mean at J=1 and are only interaction-off controls.

For equal g_i, L commutes with every permutation. The symmetric subspace P has dimension d+1, spanned by normalized equal-weight sums of configurations with k flips, k=0,...,d. The diagonal there is J*((d-2k)^2-d)/(2(d-1)), adjacent coupling g*sqrt((k+1)(d-k)). Thus configuration paths related by permutations share dynamical amplitudes, with no prescribed propagation delay. The symmetry is built into the material, not spontaneously selected. This is protected participation in a small invariant sector, not necessarily degeneracy of its eigenvalues.

Let spectral weights w_E=||Pi_E |0>||^2, grouped by equal eigenvalue E. The coherent initial-state return R(t)=|<0|exp(-itL)|0>|^2. Exact infinite-time Cesaro mean A=sum_E w_E^2, by integrating each exponential. The normalized triangular mean B(T)=1/T int_-T^T (1-|t|/T)R(t)dt=sum_E,F w_E w_F sinc^2((E-F)T/2)>=A for every T>0 (sinc x=sin x/x). In symmetric case A>=1/(d+1) by Cauchy-Schwarz, so B(T) has the same lower bound for EVERY finite window and EVERY J, even when energy is exchanged between noncommuting terms. This is a finite-size return floor, NOT an asymptotic temporal decay exponent or arithmetic E(T). At J=0, equal g gives binomial weights and exact A=binom(2d,d)/4^d; independent continuously distributed g_i yield distinct signed sums almost surely (each collision is a proper hyperplane), hence A=2^-d. At J!=0 no general exponential control scaling claimed. An invariant sector does not imply a logarithmic mode hierarchy.

### Sharp finite-time symmetry-breaking bound
Write g_i=gbar+delta_i, sum delta_i=0, D=sum delta_i^2, V=sum delta_i X_i, L0 symmetric. PVP=0 by permutation invariance. On P, all compressed X_i X_j equal for distinct i,j, so P V^2 P = D (P-P X_1 X_2 P). In symmetric X-basis with k minus spins, the latter pair average is ((d-2k)^2-d)/(d(d-1)); minimum equals -1/(d-1) for even d and -1/d for odd d. Thus ||VP||^2 = D*d/(d-1) for even d, D*(1+1/d) for odd d. Duhamel comparing exp(-it(L0+V))|0> to exp(-itL0)|0> yields ||(I-P)psi(t)||^2 <= min(1,t^2||VP||^2), without spectral gaps or small-J assumption. Exact short-time coefficient is D since V|0> is an orthogonal sum of one-flip states, P V|0>=0. The bound is independent of J and improves the crude extensive operator norm bound. A physical discriminator: prepare all spins aligned, quench to measured transverse fields and independently calibrated reciprocal Ising interactions, measure return probability and total-spin maximal-sector population (collective spin tomography), scan zero-mean field inhomogeneity at fixed RMS deviation, compare leakage/t_phys^2 with Omega^2 D at early times. Exchange observable: measure the two energy contributions independently. For a coupled-mode realization measure the equivalent configuration mode projections. No lab validation; all-to-all couplings and identical baseline fields are imposed, no autonomous topology or self-selection. 

## Executed controls
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 24 full symmetric eigensystems (d=4,6,8,10, three profiles, J=0,1), exact spectral propagators at 101 times each. Maximum norm discrepancy 4.8849813e-15, total dimensionless energy discrepancy 2.0428104e-14. All assertions passed, including equal first two energy moments at fixed J, symmetry leakage, known noninteracting returns, and finite-window floor. Numerical energy grouping tolerances 1e-8,1e-9,1e-10 agreed in return to 1e-9; not rigorous eigenvalue intervals. d=10, J=1 flat/power/random A=.1649218032/.0456409983/.0828009214; max sampled absolute interaction-energy changes 4.7703399/4.6815760/4.8016868; max symmetric-sector leakage 2.22e-15/.7306203/.6537937. J=0 d=10 returns .1761970520/.0009765625/.0009765625. Triangular means at T=10,100,1000 for d=10,J=1 flat .16744909,.16495838,.16492206; power .08795191,.04720742,.04572735; random .10519304,.08339524,.08292845. 
18 additional full eigensystems (even d=6,8,10, two centered profiles, eps=.01,.05,.1), six times each; exact compressed perturbation norm matched to 1e-12. All leakage bounds passed; at t=.001 leakage/(eps*t)^2 differed from one by <3.4e-7 in these cases. The second experiment is separately normalized to D=eps^2, not equal RMS g with first. No time-step errors because exact eigensystem propagator is used; finite eigensystem roundoff and finite observation windows remain. No large-d scaling claim for J!=0, no independent replication. Material, samples, seed, tolerance and observation window investigator-selected. No independent arithmetic spectral structure or RH law. This is a generic symmetry mechanism and a controlled extension of P-Z111, not a substantial new fundamental discovery.

## Exact executed replay (two scripts)
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb
rng=np.random.default_rng(112)

def calc(d,g,J):
 N=2**d; i=np.arange(N); b=(i[:,None]>>np.arange(d))&1;k=b.sum(1);z=d-2*k
 diag=J*(z*z-d)/(2*(d-1)); H=np.diag(diag.astype(float))
 for j in range(d): H[i,i^(1<<j)]=g[j]
 assert np.max(abs(H-H.T))==0
 assert abs(H[0,0]-J*d/2)<1e-12 and abs(H[:,0]@H[:,0]-H[0,0]**2-d)<1e-10
 E,U=eigh(H,driver='evd');w=U[0,:]**2
 assert abs(w.sum()-1)<1e-12
 def grouped(tol):
  ix=np.r_[0,np.cumsum(np.diff(E)>tol)];W=np.bincount(ix,weights=w);return W@W,np.sum(W>1e-9)
 A,n=grouped(1e-9);assert abs(A-grouped(1e-10)[0])<1e-9 and abs(A-grouped(1e-8)[0])<1e-9
 maxnorm=maxenergy=0;maxexchange=0;maxleak=0
 for t in np.linspace(0,10,101):
  psi=U@(np.exp(-1j*E*t)*U[0]);norm=np.vdot(psi,psi).real;en=np.vdot(psi,H@psi).real
  maxnorm=max(maxnorm,abs(norm-1));maxenergy=max(maxenergy,abs(en-J*d/2));maxexchange=max(maxexchange,abs(np.dot(abs(psi)**2,diag)-J*d/2))
  p=np.bincount(k,weights=psi.real,minlength=d+1)+1j*np.bincount(k,weights=psi.imag,minlength=d+1)
  leakage=max(0,1-sum(abs(p[j])**2/comb(d,j) for j in range(d+1)));maxleak=max(maxleak,leakage)
 assert maxnorm<1e-10 and maxenergy<1e-9
 delta=E[:,None]-E[None,:]; W=w[:,None]*w[None,:]
 av=[np.sum(W*np.sinc(delta*T/(2*np.pi))**2) for T in [10,100,1000]]
 assert min(av)>=A-1e-10
 return A,n,maxexchange,maxleak,maxnorm,maxenergy,av
for d in [4,6,8,10]:
 for profile in ['flat','power','random']:
  g={'flat':np.ones(d),'power':np.arange(1,d+1)**(-.7),'random':rng.uniform(.5,1.5,d)}[profile];g=g*np.sqrt(d/(g@g))
  for J in [0,1]:
   out=calc(d,g,J);A,n,ex,leak,*_=out
   if profile=='flat':
    assert A>=1/(d+1)-1e-10 and leak<1e-10
    if J==0:assert abs(A-comb(2*d,d)/4**d)<1e-10
   if J==0 and profile=='random':assert abs(A-2.**(-d))<1e-10
   if J==1:assert ex>0.1
   print(d,profile,J,out,flush=True)
~~~
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb
rng=np.random.default_rng(113)
for d in [6,8,10]:
 i=np.arange(2**d);k=((i[:,None]>>np.arange(d))&1).sum(1);z=d-2*k
 P=np.zeros((len(i),d+1));P[i,k]=1/np.sqrt([comb(d,int(j)) for j in k]);Q=np.eye(len(i))-P@P.T
 for kind in ['power','random']:
  delta=np.arange(1,d+1)**(-.7) if kind=='power' else rng.uniform(.5,1.5,d)
  delta-=delta.mean();delta/=np.sqrt(delta@delta)
  V=np.zeros((len(i),len(i)));H=np.diag((z*z-d)/(2*(d-1)))
  for j in range(d):V[i,i^(1<<j)]=delta[j];H[i,i^(1<<j)]=1
  a=np.linalg.norm(Q@V@P,2);assert abs(a-np.sqrt(d/(d-1)))<1e-12
  assert np.linalg.norm(P.T@V@P)<1e-12
  for eps in [.01,.05,.1]:
   E,U=eigh(H+eps*V,driver='evd');out=[]
   for t in [.001,.002,.01,.1,1,2]:
    psi=U@(np.exp(-1j*E*t)*U[0]);leak=np.linalg.norm(psi-P@(P.T@psi))**2
    assert leak<=t*t*eps*eps*a*a+1e-13;out.append(leak/(t*t*eps*eps))
   assert abs(out[0]-1)<1e-4
   print(d,kind,eps,a,out)
~~~

RESUME HERE: P1/G1 remain open. Do not repeat generic symmetry-floor experiments: material symmetry and initial sector are prepared. Next distinct hypothesis is a reciprocal physical mechanism that dynamically restores equality of local frequencies while exchanging energy with its own finite reservoir; test whether equality survives perturbations and whether emergent return lengths are anything beyond ordinary symmetry and counting. Check manager topology and integration lanes for overlap before implementing. No routine notification. Manager audit requested of finite-window bound and compressed perturbation norm.
