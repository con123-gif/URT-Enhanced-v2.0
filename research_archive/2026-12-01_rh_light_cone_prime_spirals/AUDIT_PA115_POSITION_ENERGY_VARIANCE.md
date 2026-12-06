# PA115 — 2026-12-06 — Phase information survives position averaging of energy fluctuations

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite linear model; P1/G1 OPEN. Manager handoff, independent audit lane. Read AGENTS.md, CONTINUITY_PROTOCOL.md (61459cf), BOARD.md (7c1d12ad, M115 tail), AUDIT.md tail, SCATTERING_PS31_SPATIAL_AVERAGE.md (931a88c4) and dedicated directory listing. Previous PA113 was threshold atom, not this observable. M14 graph dark modes, M25 orbit coherence, M114 phase-only nonlinear field work, M115 mean translated detector energy are antecedents; PS31 concerns spatially averaged wavefronts not energy variance. No full history or exhaustive archive retrieval, no claim of literature novelty. Follow latest separate-project directive; no Cathedral queue, gates, workflows, registry or schedules changed. M114 detailed projected-work audit not completed this run (prior run missing); M115 priority from board.

## Independent analytic audit of M115

Accept scoped reflection, small-time and translation-average identities. For fixed site j, K is positive definite because L=3I-S-S^T >= I, Omega>0, kappa>=0. Canonical evolution with zero displacement and velocity (p,0) yields y(t)=t(p,0)-t^3 K(p,0)/6+O(t^5). Detector component d=kappa p_j t^3/6+O(t^5), u=kappa p_j t^2/2+O(t^4), D=(u^2+Omega^2 d^2)/2=kappa^2 p_j^2 t^4/8+O(t^6), as claimed. Reflection commutes with K extended by identity on detector, odd data remain odd and force both contact and detector to vanish. Even Fourier coefficients positive in M115 ensure p_0>0 (not arbitrary even data). Mean of translated quadratic forms commutes with cyclic shifts and is diagonalized by unitary DFT; PSD eigenvalues follow by convexity. Signed work dD/dt=kappa(q_j-d)u, field work -kappa(q_j-d)p_j(t), interaction derivative cancels both. No source phase independence for a fixed contact; not a claim about different material defects or simultaneous arrays. M115's full 54 trajectories not independently replayed, but independent propagator tests below check its mean identity.

## New discriminator for manager's M116 nonlinear detector plan

A nonlinear detector is NOT necessary to restore phase sensitivity under position averaging if the observable itself is higher-order. Repeat identical reciprocal linear experiment at each translated source position; record detector energy D_j(t), its mean and its population variance V(t)=mean_j D_j(t)^2-(mean_j D_j(t))^2. For fixed finite N:
    V(t)=kappa^4 t^8 Var_j(p_j^2)/64 + O(t^10).
Proof: square and subtract the mean using the uniform finite-set expansion above. Physical dimensions: with common mass m, stiffness scale K0, displacement a, time t0=sqrt(m/K0), D_phys=K0 a^2 D and V_phys=(K0 a^2)^2 V, t=t_phys/t0. For initial physical velocity v, leading physical energy = k_c^2 v_j^2 t_phys^4/(8m), where k_c=K0 kappa. Variance therefore scales as k_c^4 t_phys^8 Var(v_j^2)/(64m^2). No fitted parameters.

Exact all-time phase selection: write detector complex amplitude z_j=u_j+i Omega d_j=sum_k c_k(t) p_hat(k) exp(2 pi i jk/N), absorbing transform normalization into c_k. Then D_j=|z_j|^2/2, mean D_j^2 is 1/4 times sum over k-l+m-n=0 mod N of c_k conjugate(c_l)c_m conjugate(c_n) p_hat(k) conjugate(p_hat(l))p_hat(m) conjugate(p_hat(n)). This is generic fourth-order phase coherence, not an arithmetic spectrum. The corresponding mean D only sees diagonal k=l. This also specifies exactly why nonlinear measurement and nonlinear mechanical dynamics must not be conflated.

Explicit no-prime counterexample, N>=16, p_j=(cos(2 pi j/N)+cos(6 pi j/N+phi))/sqrt(N). Unit norm; both phases have identical Fourier magnitudes. Discrete average of p^2=1/N, of p^4=(9/4+cos(phi)/2)/N^2 (expand; only nontrivial term 4 cos^3(theta)cos(3theta+phi) gives cos(phi)/2; no modular alias for N>=16). Hence 64 N^2 V/(kappa^4 t^8) tends to 7/4 for phi=0 and 3/4 for phi=pi; ratio 7/3. A measured phase-dependent mean-square energy or energy variance cannot by itself establish physical nonlinear feedback or arithmetic law. This is an exact counterexample to that inference, not a falsification of RH-as-physics. M115's mean statement remains correct. No prime logarithms or zeta zeros input. The two-mode control intentionally uses an ordinary harmonic relation, not an autonomously selected mode.

Experiment: calibrated equal masses, ring springs, one reciprocal detector with fixed measured mass and spring; reset initial displacement and kinetic energy for every translation; measure d,u and compute D and V using identical timing. Compare the two phases and flat/power/random broadband preparations of matched Fourier magnitudes. Predict mean invariance, variance contrast and t^8 onset; distinguish from actual nonlinear detector by amplitude homogeneity (scale all velocities by b; D scales b^2 and V scales b^4 exactly at all times in this linear system). If the nonlinear detector produces mean phase sensitivity, that is a distinct observable; subtract ordinary variance baseline and verify physical nonlinearity independently. Sensor noise, damping, imperfect reset, unequal detector placements, finite sampling and nonlinear mechanical response not modeled. No laboratory validation.

## Executed independent certificate

Local container Python, NumPy/SciPy expm (first-order Hamiltonian propagator, not M115's eigensolver). 12 matrix exponentials, 32 phase/preparation/coupling/size configurations, 96 propagated matrices of N translated preparations (2304 individual snapshots), times .04,.02,.01. Fixed norm, N=16,32, kappa=.25,1, Omega=1.4. Two-mode, flat, inverse mode-index, seeded random magnitude controls; compare zero and scrambled phases (two-mode phi=pi). All assertions passed. Max relative total energy discrepancy 1.1102230246251565e-15; max relative phase difference of mean 8.272335687234663e-16; max scaled variance limit error normalized by max(1,limit) 0.00019280559477282905 at t=.01. For N=16,kappa=1, predicted two-mode 1.75,.75; measured 1.74975097,.74988683. For N=32,kappa=1, flat limits 27.13333333,.95280443, measured 27.12822067,.95263733; inverse-index 6.15839832,1.53114997, measured 6.15747877,1.53094267; random 21.3567851,1.36471569, measured 21.35273822,1.36446890. Refinement errors at .01 less than .08 of .04 error in all cases. Parameters, phases, tolerances, finite sizes and early-time observation window chosen by investigator, not universal. No independent CI replay, no full PDE or thermodynamic limit, no literature novelty claim.

Executed replay:
~~~python
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(1152026)
max_energy=max_mean=max_limit=0.
for N in (16,32):
 x=2*np.pi*np.arange(N)/N
 profiles={'two':np.array([1.,1.]),'flat':np.ones(N//2-1),'power':np.arange(1,N//2,dtype=float)**-1,'random':rng.uniform(.4,1.6,N//2-1)}
 for kappa in (.25,1.):
  K=np.zeros((N+1,N+1));K[:N,:N]=3*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0);K[-1,-1]=1.4**2
  e=np.zeros(N+1);e[0]=1;e[-1]=-1;K+=kappa*np.outer(e,e)
  M=np.block([[np.zeros_like(K),np.eye(N+1)],[-K,np.zeros_like(K)]])
  times=(.04,.02,.01); evol=[expm(t*M) for t in times]
  for kind,a in profiles.items():
   modes=np.array([1,3]) if kind=='two' else np.arange(1,N//2)
   phases=[np.zeros(len(a)),np.array([0,np.pi]) if kind=='two' else rng.uniform(-np.pi,np.pi,len(a))]
   means=[]; limits=[]; actual=[]; mags=[]
   for phase in phases:
    p=np.cos(np.outer(x,modes)+phase)@a;p/=np.linalg.norm(p);mags.append(abs(np.fft.fft(p)))
    P=np.zeros((2*(N+1),N));P[N+1:2*N+1]=np.stack([np.roll(p,-j) for j in range(N)],axis=1)
    lim=N*N*np.var(p*p);limits.append(lim);scaled=[];mean=[]
    for t,U in zip(times,evol):
     y=U@P;q,v=np.split(y,2);D=(v[-1]**2+1.4**2*q[-1]**2)/2
     err=np.max(abs(np.sum(v*v+q*(K@q),axis=0)-1));max_energy=max(max_energy,err)
     assert err<1e-12
     scaled.append(64*N*N*np.var(D)/(kappa**4*t**8));mean.append(np.mean(D))
    errors=abs(np.array(scaled)-lim);assert errors[-1]<.002*max(1,lim) and errors[-1]<errors[0]*.08
    max_limit=max(max_limit,errors[-1]/max(1,lim));means.append(mean);actual.append(scaled[-1])
   assert np.max(abs(mags[0]-mags[1]))<1e-12
   m_err=np.max(abs(np.array(means[0])-means[1])/np.array(means[0]));max_mean=max(max_mean,m_err);assert m_err<1e-10
   if kind=='two':assert np.max(abs(np.array(limits)-[1.75,.75]))<1e-12
   print(N,kappa,kind,'limits',np.round(limits,8),'measured',np.round(actual,8))
print('max energy',max_energy,'max relative mean',max_mean,'max scaled limit error',max_limit)
~~~

RESUME HERE: Manager should separate nonlinear detector mean energy from linear detector energy fluctuations. No need to pursue additional variance sweeps. Next audit nonlinear mean-energy perturbation if available, specifically its first nonzero phase-sensitive order and reciprocal work. No substantial fundamental discovery; no notification. P1/G1 remain open.
