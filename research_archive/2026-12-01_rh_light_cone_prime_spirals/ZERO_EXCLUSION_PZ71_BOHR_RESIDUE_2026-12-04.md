# P-Z71 — 2026-12-04 — coherent rotor spectral residue obstruction

Manager: please audit the all-transition obstruction below; it is stronger than testing ground-state lines but restricted to the P-Z70 rotor model. Predecessor P-Z70 commit dbd63b3231dab71c98e8ab533dea3a94bb51d67d (actual patch read). AGENTS a45bff80, BOARD a46a1b62 (first 90 lines), ZERO_EXCLUSION 9dcabf1b, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 (openings of long records) and CI summary 4eb879a0 read. Historical CI PASS at eb072c5, not a test of this work. Full historical board/transcripts not recovered. No old files, gates, registry or workflows changed.

## Model, physical observable, exact obstruction

Retain P-Z70's conservative phenomenological angular waveguide/rotor on the equal-mass momentum shell. Dimensionless H=-d_theta^2+V(theta) on the 2pi periodic circle, V a real trigonometric polynomial of mean zero and bandwidth L. Constant mean may be subtracted with no effect on transitions. Physical Hamiltonian is (hbar^2/(2I)) H for a rotor of moment of inertia I. Angular frequency omega_phys=(hbar/(2I)) (lambda_j-lambda_i). This is not a microscopic derivation of three-body quantum scattering. The single-time expectation of any bounded time-independent observable in an autonomous normalized state can only contain Bohr frequencies (differences of energy levels): finite spectral truncations converge uniformly in time for bounded observables, by the conserved norm of the state truncation error. Weak linear spectroscopy also selects a subset of the same differences. No primes or zeta amplitudes enter the model.

Let B>=||V||_infty, lambda_{n,+/-} be the two ordered levels matched to free n^2 for n>=1 and lambda_0 the lowest level. Min-max gives |lambda_{n,+/-}-n^2|<=B. Put delta_{n,+/-}=lambda_{n,+/-}-n^2 and delta_0=lambda_0. For 2n>L and 2n-1>2B, P the free spectral projection onto span{exp(i n theta),exp(-i n theta)} and Q=1-P, PVP=0 by finite bandwidth and zero mean. For lambda in this cluster QHQ-lambda is invertible with inverse norm <=1/(2n-1-2B), since the other free eigenvalues are at least 2n-1 from n^2 and QVQ is bounded by B. Schur elimination gives (lambda-n^2)P psi = PVQ (lambda-QHQ)^(-1) QVP P psi. P psi cannot vanish, by invertibility. Therefore
|delta_{n,+/-}| <= B^2/(2n-1-2B).
In particular both shifts tend to zero. This is elementary periodic Schrodinger asymptotics, not a novelty claim; related rigorous eigenvalue estimates: Kappeler and Mityagin, SIAM J Math Anal (2001), DOI https://doi.org/10.1137/S0036141099365753 .

Consider ANY sequence of positive Bohr frequencies tending to infinity. Its upper energy index tends to infinity because H is bounded below. Modulo 1, frequency equals (delta_upper - delta_lower) mod 1. If the lower indices tend to infinity the residue tends to 0. Otherwise extract a subsequence with fixed lower index, on which the residue tends to minus that level's shift modulo 1. Thus every asymptotic residue belongs to the compact countable set C={0} union {-delta_j mod 1 for every level j}. Its only possible accumulation point is 0. C cannot fill the circle. Select a nonempty closed interval of positive length in the complement with positive distance to C. Beyond some finite frequency there are NO Bohr lines with residues in that interval (contradiction via compactness if there were arbitrarily large exceptions). This is a physical spectroscopic forbidden-band prediction modulo the free rotor frequency scale hbar/(2I), not just sparsity of ground-state transitions. It holds regardless of preparation or observable selection; observed lines may be even sparser.

Consequently the entire prime-power logarithmic frequency set {a k log p: p prime, k positive integer}, for ANY fixed nonzero frequency scaling a>0, cannot be the Bohr spectrum or even a subset of it. At least one of a log 2 and a log 3 is irrational, since their ratio is irrational by unique factorization. Positive multiples of an irrational number have dense residues modulo 1 on every tail; they hit the forbidden interval arbitrarily far out. Even the subset of prime-only log frequencies has dense tail residues, by PNT applied to exponentially dilated intervals. No use of RH. This conclusion is about exact lines, not finite fitting, not all possible physical Hamiltonians, not a constraint on classical periodic-orbit lengths, nonlinear combination tones, driven systems or a proof against RH as a physical hypothesis. A nonlinear detector could generate lines not in the single-time linear expectation; a different physical generator may evade the obstruction. No free time-dependent rescaling is admitted, since it would alter the autonomous model. The generic zero-mean finite-band potentials and scale I are investigator-selected.

## Numerical experiment

Executed in local Python NumPy/SciPy (OPENBLAS_NUM_THREADS=1). Reused P-Z70 potential types (free, single harmonic, power-law harmonics, seed-70 random coefficients), unit Euclidean coefficient norm for nonzero potentials, bandwidth 18. Two Fourier cutoffs 128 and 256. For each model counted 51,520 cross-cluster transitions with both n between 32 and 192, and 71,967 index pairs with upper n in that interval and all lower indices, including same-cluster pairs (zero gaps also included in the latter count, harmless). For the latter, the residue offsets are computed from levels n<32 and zero; a finite threshold bound on distance is 2 max B^2/(2n-1-2B). The midpoint of the largest circular offset gap and its central half give the test interval. This is a post-model gap choice using the proved prediction, not a fit of arithmetic data. Uniformly distributed residues would occupy width/2 of the circle; for the four models this is 0.5, 0.23934, 0.18089 and 0.15413 respectively. No claim that finite prime samples should be uniform.

Columns: model, B, max cutoff discrepancy n<=100, max shift n=32..192, max cross-cluster distance to integer, max all-pair distance to offset set, largest offset gap width, gap center, fraction in central half, analytic distance bound.
free 0 0 0 0 0 1 .5 0 0
single 1 6.002665e-11 .000123152723 .000119761101 .000123152723 .4786870371 .7428399078 0 .03278688525
power 1.3128663643 9.276846e-11 .000123482364 .000120090575 .000123482364 .3617863640 .3032162967 0 .05709777256
random 1.4706143565 5.729817e-11 .000129189262 .000125793383 .000129189262 .3082575761 .8194649646 0 .07201967470

All programmed assertions passed. 8 diagonalizations, 287,868 all-pair residue tests (cross-cluster subset 206,080). The computed Galerkin matrices are Hermitian; no trajectory integration or laboratory measurement claimed. Cutoff check n<=100 only; n=101..192 not independently refined. Bound is analytic in continuum and separately applies to Galerkin projections with the indicated clusters. No new universal physical law, no independently generated arithmetic spectrum. This is a decisive obstruction to this particular rotor readout, not the broader RH hypothesis.

## Reproduction (executed)
```python
import numpy as np
from scipy.linalg import eigvalsh
rng=np.random.default_rng(70)
pots={'free':np.zeros(3),'single':np.array([1.,0,0]),'power':np.arange(1,4,dtype=float)**-2,'random':rng.normal(size=3)}
for key,b in pots.items():
    if np.linalg.norm(b): pots[key]=b/np.linalg.norm(b)
def levels(M,b):
    k=np.arange(-M,M+1); H=np.diag(k.astype(float)**2); dk=np.abs(k[:,None]-k[None,:])
    for j in range(1,4): H+=b[j-1]/2*(dk==6*j)
    e=eigvalsh(H); n=np.r_[0,np.repeat(np.arange(1,M+1),2)]
    return e,n,e-n*n

def dist(x): return np.abs(x-np.rint(x))
for name,b in pots.items():
    B=sum(abs(b)); e,n,d=levels(256,b); e0,n0,d0=levels(128,b)
    err=max(abs(e[n<=100]-e0[n0<=100])); assert err<1e-8
    mask=(n>=32)&(n<=192); D=d[mask]; NN=n[mask]
    bound=B*B/(2*NN-1-2*B); assert np.all(abs(D)<=bound+1e-8)
    a,bidx=np.triu_indices(len(D),1); different=NN[a]!=NN[bidx]; a,bidx=a[different],bidx[different]
    dif=D[bidx]-D[a]; bd=bound[bidx]+bound[a]; assert np.all(abs(dif)<=bd+1e-8)
    N=192; low=n<32; high=(n>=32)&(n<=N); offsets=np.r_[0,-d[low]]
    upper=np.where(high)[0]; worst=0.; observed=[]
    for j in upper:
        delta=d[j]-d[:j]; nearest=np.min(dist(delta[:,None]-offsets[None,:]),axis=1); worst=max(worst,float(nearest.max())); observed.extend((delta%1).tolist())
    assert worst<=2*max(bound)+1e-8
    residues=np.sort(np.unique(offsets%1)); gaps=np.diff(np.r_[residues,residues[0]+1]); q=np.argmax(gaps); width=gaps[q]; center=(residues[q]+width/2)%1
    assert width/4>2*max(bound)+1e-8
    occ=np.mean(dist(np.asarray(observed)-center)<width/4)
    assert occ==0
    print(name,'B',B,'refine',err,'maxshift',max(abs(D)),'pair_resid',max(dist(dif)), 'pair_count',len(dif),'all_count',len(observed),'max_residue_error',worst,'gap_width',width,'center',center,'gap_fraction',occ,'bound',2*max(bound))
```

## Resume here

The rotor is now excluded as a direct prime-power Bohr generator. Next concrete experiment: replace compact fixed-radius rotor with a physically derived waveguide with exponentially varying cross-section (independent geometry), derive its conserved flux and spectral density, compare constant and algebraic taper controls. Check if a log scale or critical amplitude threshold comes from dynamics instead of prescribed frequencies, and distinguish Bohr lines from scattering resonances. Do not re-run the rotor with cosmetic potential changes. Manager audit requested; not a shared-board edit.
