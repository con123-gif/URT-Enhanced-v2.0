# AS135 — microscopic quantum transition weights from local acoustic dynamics
2026-12-07 | Arithmetic Spectrum lane | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified model). P1/G1 remain open.

## Continuity and hypothesis
Read AGENTS, leading state/log/protocol/continuity, BOARD.md opening and AS133/AS134 exact commit contents (edd299e1e68edfb1828051c0b410a034b1439853, bdb986f776eb9ec2f38bbe3db3f0352144ff8906). AS134 RESUME HERE explicitly requests microscopic transition amplitudes at fixed material species rather than another classical prestress scan. AS130 used linear probe weights; here use a quantum local impulse with all multiphonon transitions, independent of arithmetic. Latest unrelated Cathedral CI PASS 47776534777 at 9a7f0f9, not validation of AS135. Full archive and board tail not exhaustively audited. No edits to existing notes, board, gates, registry or schedules. Manager may audit this note; direct receipt not confirmed.

Physical hypothesis: could a local quantum scattering probe generate a universal critical exponent from conservation-protected acoustic modes, independently of arithmetic? Consider N equal masses M on a periodic chain, stiffness K, spacing a, nearest-neighbour harmonic Hamiltonian, centre of mass fixed. Frequency unit sqrt(K/M), displacement unit sqrt(hbar/(M sqrt(K/M))), energy unit hbar sqrt(K/M). All numerics in these units. Local momentum impulse U=exp(i q u_j) with dimensionless q (physical momentum transfer divided by hbar/displacement unit), projected onto relative coordinates so no centre-of-mass recoil. Hamiltonian conservative, ground state initially; the pulse does external work, subsequent Hamiltonian evolution conserves energy. No primes, zeta amplitudes or RH used. Controls: independent positive random bond stiffness, local pinning gap .25, bending-only chain with squared acoustic dispersion. Same mass, units, probe.

## Exact physical prediction
In real normal coordinates of frequency w_m>0 and orthonormal eigenvectors e_jm, the impulse sends each oscillator vacuum into a coherent state. Occupation n_m is independent Poisson with mean lambda_m=q² |e_jm|²/(2 w_m). For degenerate clean modes the same weight can be summed in a complex Fourier basis (the generating function depends only on the summed squared projection). Thus the normalized probability measure for deposited dimensionless energy E=sum_m n_m w_m has Laplace transform
C(t)=exp[-sum_m lambda_m (1-exp(-t w_m))].
This is a measurable energy-loss distribution for the specified pulse, not a count of levels; t is a Laplace variable, NOT physical propagation time. P_el=C(infinity)=exp(-q² V_j), V_j=sum |e_jm|²/(2w_m). Exact mean E=q²(1-1/N)/2 (completeness on relative subspace); variance E=sum lambda_m w_m². The unitary pulse normalization and energy sum rule are independent checks.

Clean nearest-neighbour w_k=2 sin(pi k/N), k=1..N-1, and Fourier weights 1/N. Subtract the endpoint singularities 1/x+1/(1-x) from pi csc(pi x): remainder bounded on [0,1]; harmonic sum then gives V=(log N)/(2pi)+O(1). Thus P_el=N^(-q²/(2pi)) times bounded positive factors. In the thermodynamic limit at fixed t, the integrable factor (1-e^-tw)/w gives a continuum integral. For t large the two endpoint regions have w~2pi x; integrating (1-e^-tw)/w yields log t with coefficient 1/(2pi), so -log C(t)=q² log(t)/(2pi)+O(1). For a fixed finite N this ceases to hold once t resolves the lowest gap. The exponent is tunable by the physically independent impulse q, rather than locked to 1/2. No universal arithmetic threshold follows. A direct discriminator is elastic fraction versus chain length at two probe momenta; the ratio of the exponents is the squared momentum ratio. The pinned control has bounded V and nonzero elastic limit; bending control w=4 sin²(pi k/N) has V=(N²-1)/(24N) by the cosecant-square sum, hence exponential-in-N suppression rather than a logarithm. These are ordinary harmonic quantum physics predictions, not a novel fundamental law.

For any bounded positive random bond stiffness K_j in [kmin,kmax], graph quadratic forms satisfy kmin D0 <= D <= kmax D0. On the relative subspace the function x^(-1/2) is operator monotone decreasing (positive resolvent integral). Consequently V_clean/sqrt(kmax) <= V_j <= V_clean/sqrt(kmin) at every site, so logarithmic variance survives bounded disorder. This does not establish the exact homogenized coefficient; the numerical harmonic-mean sound-speed comparison below is exploratory.

## Executed evidence
Local Python NumPy/SciPy, single BLAS thread. 30 clean spectral evaluations (ten sizes 64 to 32768, three dispersion laws), nine independent real-space random-chain eigendecompositions (128,256,512; seeds 17,43,89), 4913 explicitly enumerated quantum occupation configurations in the N=4 control. The initial N<=4096 run failed the preselected 5% Laplace-slope tolerance (6.90% deviation at t=64..128), corrected by increasing N to 32768 with tolerance unchanged. Final all programmed assertions passed.

Clean acoustic V at N=32768: 1.674762107662; final octave slope .159154943180 vs 1/(2pi)=.159154943092. For q=.5,1,2 measured Laplace exponents at t=64..128: [.03943891,.15775564,.63102256], theoretical [.03978874,.15915494,.63661977], about .88% lower due to finite t/N. Mean energies [.12499619,.49998474,1.99993896] in all three dispersion models; variance energies acoustic [.15915494,.63661977,2.54647909], pinned [.16407842,.65631367,2.62525467], bending [.25,1,4]. Pinned V=.550007451331; bending V=1365.333332061736. Random chain N=512 mean V [1.059626697936,1.058323144634,1.063380625360]; last octave slopes [.160387764110,.172593717575,.159485991120]; corresponding effective-speed estimates [.167493522520,.167348493384,.168175108075]. No precise coefficient claimed from finite sizes. Explicit N=4 occupation sum normalization 1.0, mean .37500000000000006, variance .603553390593274, elastic fraction .7871970385178084; all moment and transform comparisons within 1e-12.

Limitations: selected harmonic chain and probe, fixed centre of mass, no genuine interactions between phonons, ideal ground state and instantaneous pulse, arbitrary dimensionless impulse/gap controls, finite numerical sizes, three disorder realizations, no independent CI or laboratory validation, no exhaustive literature novelty check. Logarithmic dependence is infrared displacement fluctuations, not intrinsic high-energy arithmetic spectral density. No substantial new fundamental discovery or decisive falsification of the general RH-as-physics hypothesis. No routine user notification.

## Executable certificate
Save as as135.py; run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as135.py.

~~~python
import numpy as np
from scipy.linalg import eigh
# Units: mass, spacing, spring, hbar all one. Fixed centre of mass.
Q=np.array([.5,1.,2.]); Ns=[64,128,256,512,1024,2048,4096,8192,16384,32768]; ts=np.array([8.,16.,32.,64.,128.]);
def clean(N,kind):
 k=2*np.pi*np.arange(1,N)/N; s=2*np.sin(k/2)
 w={'acoustic':s,'pinned':np.sqrt(s*s+.25**2),'bending':s*s}[kind]
 return w,np.full(N-1,1/N)
def observe(w,b):
 # local vertex exp(i q u_j), projected off uniform mode
 lam=Q[:,None]**2*b[None,:]/(2*w[None,:]);
 var=np.sum(b/(2*w)); E=lam@w; E2=lam@(w*w)
 logP=-lam.sum(1); logC=-lam@(-np.expm1(-w[:,None]*ts[None,:]));
 return var,logP,logC,E,E2
for kind in ('acoustic','pinned','bending'):
 rows=[]
 for N in Ns:
  w,b=clean(N,kind); v,P,C,E,E2=observe(w,b);rows.append(v)
  assert np.max(abs(E-Q**2/2*(1-1/N)))<2e-12
  if N==Ns[-1]:
   print(kind,'N',N,'var',v,'logP',P,'mean energy',E,'variance energy',E2,'logC',C,flush=True)
 print(kind,'variances',np.array(rows),'last logN slope',(rows[-1]-rows[-2])/np.log(2),flush=True)
 if kind=='acoustic':
  assert abs((rows[-1]-rows[-2])/np.log(2)-1/(2*np.pi))<1e-6
  slopes=-(C[:,-1]-C[:,-2])/np.log(2);print('acoustic imaginary-time slopes',slopes,'expected',Q**2/(2*np.pi));assert np.max(abs(slopes/(Q**2/(2*np.pi))-1))<.05
 if kind=='pinned':assert abs(rows[-1]-rows[-2])<1e-3 # projected zero mode correction O(1/N)
 if kind=='bending':assert abs(rows[-1]-(Ns[-1]**2-1)/(24*Ns[-1]))<1e-8
# Independent real-space random nearest-neighbour chain. Same species, random bonds only.
for seed in (17,43,89):
 vals=[]
 for N in (128,256,512):
  K=np.random.default_rng(seed).uniform(.5,1.5,N); i=np.arange(N); j=(i+1)%N
  D=np.zeros((N,N));D[i,i]+=K;D[j,j]+=K;D[i,j]-=K;D[j,i]-=K
  e,U=eigh(D);assert abs(e[0])<1e-12 and e[1]>0
  w=np.sqrt(e[1:]); B=U[:,1:]**2
  v=B@(1/(2*w)); E=B.sum(1)/2
  assert np.max(abs(E-(1-1/N)/2))<1e-12
  assert np.max(abs(D@U-U*e))<1e-11
  vals.append(v.mean())
  if N==512:
   c=np.sqrt(1/np.mean(1/K)); print('random',seed,'var mean/min/max',v.mean(),v.min(),v.max(),'effective c',c,'predicted slope',1/(2*np.pi*c),'last slope',(vals[-1]-vals[-2])/np.log(2),flush=True)
 print('random sizes',seed,vals,flush=True)
# independent finite exact spectral weights by summing Poisson occupation probabilities
# for 3 nonzero modes on N=4, q=1, truncate each occupation at 16.
from itertools import product
from math import factorial
w,b=clean(4,'acoustic');lam=b/(2*w); weights=[];energies=[]
for ns in product(range(17),repeat=3):
 n=np.array(ns); weights.append(np.prod(np.exp(-lam)*lam**n/np.array([factorial(int(x)) for x in n])));energies.append(n@w)
weights=np.array(weights);energies=np.array(energies);v,P,C,E,E2=observe(w,b)
assert abs(weights.sum()-1)<1e-12 and abs(weights@energies-E[1])<1e-12
assert abs(weights@(energies-E[1])**2-E2[1])<1e-12
assert np.max(abs(np.log(weights@np.exp(-energies[:,None]*ts))-C[1]))<1e-12
print('enumerated',len(weights),'states; normalization',weights.sum(),'mean',weights@energies,'variance',weights@(energies-E[1])**2,'elastic',weights[0]);print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: AS135 tested microscopic transition weights and shows why the exponent is not universal for a local impulse. Next examine a fully autonomous recoil degree of freedom instead of externally fixed q; test whether a stable Hamiltonian selects a dimensionless momentum transfer independently, against mass-ratio and random-medium controls. Do not reuse a manager-owned recoil calculation without checking scope.