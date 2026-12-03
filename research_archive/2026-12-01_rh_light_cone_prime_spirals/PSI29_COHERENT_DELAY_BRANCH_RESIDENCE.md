# PSI29 — 2026-12-03 — coherent multichannel return, gcd interference and dark-tail singularity

Preflight: root AGENTS 8db0201d, continuity 61459cfd, BOARD 27d4a1a3 (M35 assignment many-channel escape/return), SPIRAL_INTERACTIONS 63cdcb79, actual PSI23 e9df728c (90cfb42d), PSI24 b50fad9b (c3d5d303), PSI28 7018ab73 (49412d84); searched board and main scattering, arithmetic spectrum, cone energy, spiral files for delay lines, Kac, dark modes, first return, commensurability. PSI28 retires classical saddle and orbiting repeats. This is coherent wave reinjection on actual delay loops, not manager's graph volume/dark-mode counting or static slabs, nor PSI25 serial interfaces or PSI26 moving mirror recoil. Static local junction is a deliberate simplifying choice; no scatterer backreaction. Full historical transcripts, auxiliary notes and unrelated Cathedral records not exhaustively recovered. Literature preflight: Grünbaum et al., Recurrence for Discrete Time Unitary Evolutions, Commun. Math. Phys. 320 (2013) 543–569, https://arxiv.org/abs/1202.3903, establishes integer mean quantum return and winding relation. Near dark-state transitions also studied, e.g. https://arxiv.org/abs/2607.27045 (abstracts checked, not full papers). Do NOT claim novelty of integer mean or singular dark-mode recurrence. This note derives a specific calibrated physical delay network and branch-resolved residence discriminator, not an RH equivalence.

## Physical model

A passive, lossless local reciprocal junction feeds K closed one-way delay paths (e.g. circulator-supported or directed photonic network; the junction is reciprocal, the directed transport need not be reciprocal). Each delay tau_i=d_i*tau_0, integer d_i>=1, independently prepared; phase theta_i measured at the input carrier, frequency-flat over ideal pulse bandwidth. Pulses short compared with tau_0; normalized complex amplitude squared is energy in a packet, assuming a narrow fractional carrier bandwidth and no frequency conversion. Slots represent successive tau_0 intervals. No external drive after injection, no primes or zeta amplitudes; commensurate delays imposed by geometry, not selected dynamically. One external lead carries outgoing packets away without return; include them in conservation. D=sum d_i internal slots. Let P be unitary circulation within each loop: shift forward one slot and wrap with e^(i theta_i); let v be supported on first slots with v_i=sqrt(w_i), w_i>0, sum w_i=1. A real orthogonal Householder reflection at junction about (1,v)/sqrt(2) implements external+internal mixing, and propagation gives the full step

U = [0, -v^dagger; -Pv, P(I-vv^dagger)].

Write b=-Pv, c=-v^dagger, M=P(I-vv^dagger). All off-junction slots simply propagate. U unitary by product construction. At step zero inject a unit external packet, leaving x_0=b; at subsequent n>=1, p_n=|c M^(n-1)b|² is emitted energy fraction at t=n*tau_0. No prompt reflection. S_n=||M^n b||², S_0=1; p_n=S_(n-1)-S_n exactly. Thus this is a conservative branching network with repeated coherent mixing, not a stochastic resetting procedure. Under single-photon idealization these are detection probabilities; classical pulse energy measurement suffices. Logarithmic clock is NOT assumed or generated here.

## Exact signed-interference law

P eigenphases on loop i are Lambda_i={lambda:lambda^d_i=e^(i theta_i)}. Each individual loop eigenvector has equal modulus 1/sqrt(d_i) on its slots and nonzero projection of v. For distinct lambda in union Lambda define Q_lambda=E_lambda v/||E_lambda v|| where E_lambda is the orthogonal spectral projector of P. Let B be span of these orthonormal bright vectors, N=|Lambda|. B and B-perp reduce P, vv^dagger and M. B-perp is dark and never excited by b. On B, M has spectral radius strictly less than one: if My=lambda' y with |lambda'|=1 then contraction equality implies v^dagger y=0 and Py=lambda' y; in B the eigenspace of P for that lambda' is one-dimensional and not orthogonal to v. Contradiction. Finite dimensions then give S_n->0 and eventual output 1. From unitarity MM^dagger+bb^dagger=I, telescope on B to obtain the exact integrated internal covariance

sum_(k>=0) M^k b b^dagger (M^dagger)^k = projector_B.

Trace gives sum_n n p_n = sum_(k>=0) S_k = N. Mean physical residence time is N*tau_0 (not the number of scatterings or a logarithmic time). Moreover the integrated energy in loop i in units of input energy times tau_0 is

R_i = sum_(lambda in Lambda_i) (w_i/d_i) / [sum_(j:lambda in Lambda_j) w_j/d_j].

This follows by taking the loop block trace of projector_B, since ||E_lambda v||²=sum_(j containing lambda) w_j/d_j. This branch occupancy is not a joint classical path probability; phase-sensitive interference is included before squaring. Local taps must be extrapolated to vanishing disturbance, or reconstruct field using calibrated coherent tomography. Sum_i R_i=N.

Zero phases: Lambda_i are d_i-th roots of unity. Intersection of any subset is the set of gcd(d_i) roots, by Bezout. Inclusion-exclusion yields N=sum_nonempty subsets J (-1)^(|J|+1) gcd(d_i:i in J). Pairwise coprime lengths, whether prime or composite, give N=D-K+1. Equal lengths give N=d. For independently continuously distributed phases, coincidences have measure zero, hence N=D almost surely. The same physical network therefore exhibits exact integer arithmetic via geometric degeneracy and coherent cancellation, but not prime selection; arithmetic is supplied by commensurate travel times and disappears as a discriminant under generic phase detuning. No claim that primes emerge or that RH encodes this system. Generic positive delay lengths are not necessarily commensurate, and then this finite-slot proof does not apply.

Incoherent control: independently dephase every slot on every step (or replace coherent evolution by classical routing with transition probabilities |U_ab|²). Internal transition R_ab=|M_ab|², injection q=|b|². By unitarity R*1+q=1. From each internal slot positive probability reaches the output (deterministic circulation to first slot, output w_i>0), hence finite substochastic R has spectral radius<1; sum R^k q=1. Mean=D*tau_0 and each R_i=d_i in this control regardless of geometric degeneracy. This explicitly isolates interference, not merely a count of path lengths. Dephasing is an external experimental control preserving total energy in this ideal intensity model; it is not the autonomous coherent model.

## Singular dark tail: two equal one-slot loops

w_1=w_2=1/2, theta_1=delta, theta_2=-delta. Let u=(1,-1)/sqrt(2), then M=P u u^dagger; u^dagger P u=cos(delta), v^dagger P u=i sin(delta). Direct recurrence yields p_1=cos²(delta), p_n=sin^4(delta) cos^(2(n-2))(delta) for n>=2. For 0<|delta|<pi/2 the rare delayed fraction is sin²(delta), conditional mean n=1+csc²(delta), exponential intensity lifetime in ticks [-2 log cos(delta)]^-1. Their product in the small-delta limit remains finite; total mean is exactly 2, while at delta=0 all exits occur at n=1. For any fixed observation horizon the distribution approaches a point mass at 1, but means do not converge. This is a precise physical warning against finite-band/time evidence for stable spectral cancellation: an arbitrarily weak symmetry breaking unlocks a tail with O(delta²) weight and O(delta^-2) lifetime. It is not an RH zero argument. In an apparatus independently calibrate phase offsets and lifetime, measure late output energy and integrated occupancy, compare complete dephasing and matched geometry. Loss accumulated over O(delta^-2) returns can obscure the jump; finite bandwidth can also resolve/destroy nominal coincidences. Predicted product and branch occupancy are independent of target arithmetic.

## Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 12 geometry sets (7 specified equal, mixed, square/powers-of-two, coprime controls and 5 random four-loop arrays), each tested at zero and random phases with the SAME randomly chosen positive weights; 5 additional two-loop phase splits. Thus 29 final cases, each with full-slot time evolution, projected Lyapunov calculation, incoherent Markov solve and branch trace formula. Exact rational root count checked for zero phases. Maximum residuals: unitary 2.22052e-16, projected covariance 3.84486e-11, per-step energy flux 3.33067e-16, branch formula 1.77636e-15, incoherent occupancy 1.11023e-15. All final assertions passed; 3 randomized-phase trajectories hit cap 200000 steps and were NOT counted as converged means. The largest deficit: lengths [2,5,11], predicted 18, partial mean 17.967262808841305, residual energy 1.3750566347301592e-7; virtually complete return mass is not sufficient to establish mean. Other capped cases [6,2,5,4] partial mean 16.99991590589822 vs 17, [7,5,5,7] 23.99517604670532 vs 24. Initial run varied weights as well as phases, confounding matched control; reran with identical weights and added independent incoherent and occupancy checks, final receipts here. Initial run also exposed 3 capped tails including a nearly one-tick mean deficit; no claim those finite sums converged. No CI, independent audit or lab run claimed.

Examples (D, predicted coherent zero-phase mean, random-phase mean, incoherent mean): [4,4,4]=(12,4,12,12), [3,4,5]=(12,10,12,12), [2,4,8]=(14,8,14,14), [1,4,9]=(14,12,14,14), [2,3,6]=(11,6,11,11), [3,5,7]=(15,13,15,15). For last phase split delta=.0125, direct full-slot sum 1.999999999829965, delayed fraction .0001562418621487069, conditional mean 6401.333343750258, delta² times exponential lifetime .9999739579270787. At delta=.2, corresponding fraction .039469502998557456, conditional mean 26.336017026526743, scaled lifetime .9933064528685001. The exact formula, not a fit, establishes the singular limit. Numeric grouping threshold 1e-10 is only a test tolerance, not a criterion for exact physical degeneracy; rational zero-phase counts independently checked. No exact near-degeneracy classification claimed for arbitrary floating inputs.

Reproduction (executed final logic):
~~~python
import numpy as np
from fractions import Fraction
from scipy.linalg import solve_discrete_lyapunov
rng=np.random.default_rng(20261203)
def run(ds, phases, weights):
    D=sum(ds); P=np.zeros((D,D),complex); v=np.zeros(D,complex); cols=[]; angles=[]
    s=0
    for d,theta,weight in zip(ds,phases,weights):
        v[s]=np.sqrt(weight)
        for j in range(d-1): P[s+j+1,s+j]=1
        P[s,s+d-1]=np.exp(1j*theta)
        for k in range(d):
            lam=np.exp(1j*(theta+2*np.pi*k)/d); col=np.zeros(D,complex)
            col[s:s+d]=lam**(-np.arange(d))/np.sqrt(d); cols.append(col);angles.append(lam)
        s+=d
    assert max(abs(P.conj().T@P-np.eye(D)).ravel())<1e-12
    M=P@(np.eye(D)-np.outer(v,v.conj())); b=-P@v; c=-v.conj()
    U=np.block([[np.zeros((1,1)),c[None,:]],[b[:,None],M]])
    unitarity=np.max(abs(U.conj().T@U-np.eye(D+1)))
    F=np.array(cols).T; groups=[]
    for i,lam in enumerate(angles):
        g=next((g for g in groups if abs(lam-angles[g[0]])<1e-10),None)
        if g is None: groups.append([i])
        else:g.append(i)
    Q=np.array([F[:,g]@(F[:,g].conj().T@v) for g in groups]).T
    Q=Q/np.linalg.norm(Q,axis=0); C=Q.conj().T@M@Q; B=Q.conj().T@b
    N=len(groups); residual=np.max(abs(M@Q-Q@C)); assert residual<1e-12
    rho=max(abs(np.linalg.eigvals(C)));assert rho<1
    gram=solve_discrete_lyapunov(C,np.outer(B,B.conj())); err=np.max(abs(gram-np.eye(N)))
    x=b.copy(); mass=0.; mean=0.; fluxerr=0.; occ=np.zeros(D)
    for n in range(1,200001):
        occ+=abs(x)**2; f=abs(c@x)**2; y=M@x; fluxerr=max(fluxerr,abs(np.vdot(x,x).real-np.vdot(y,y).real-f));mass+=f;mean+=n*f; x=y
        if np.vdot(x,x).real<1e-15:break
    rem=np.vdot(x,x).real
    assert unitarity<1e-12 and err<1e-6 and fluxerr<1e-12 and abs(mass+rem-1)<1e-10
    if n<200000:
        assert abs(mean-N)<1e-5
        assert max(abs(occ-np.sum(abs(Q)**2,axis=1)))<1e-6
    R=abs(M)**2; source=abs(b)**2
    incoherent=np.linalg.solve(np.eye(D)-R,source)
    assert max(abs(incoherent-1))<1e-9
    branch=np.array([sum(np.sum(abs(Q)**2,axis=1)[a:a+d]) for a,d in zip(np.cumsum([0]+list(ds)[:-1]),ds)])
    bidx=np.repeat(np.arange(len(ds)),ds); wpd=np.array(weights)/np.array(ds); exactbranch=np.zeros(len(ds))
    for g in groups:
        idx=bidx[g]; z=wpd[idx]; exactbranch[idx]+=z/z.sum()
    assert max(abs(branch-exactbranch))<1e-10
    if max(abs(np.array(phases)))==0:
        exact=len(set(Fraction(k,d) for d in ds for k in range(d)));assert exact==N
    return (D,N,rho,n,mean,rem,unitarity,err,fluxerr,float(max(abs(branch-exactbranch))),float(max(abs(incoherent-1))))
rows=[]
sets=[[4,4,4],[2,3,6],[3,4,5],[1,4,9],[2,4,8],[2,5,11],[3,5,7]]+[list(rng.integers(1,10,size=4)) for _ in range(5)]
for ds in sets:
    w=rng.uniform(.5,1.5,len(ds));w/=w.sum()
    for randomphase in [False,True]:
        ph=rng.uniform(-np.pi,np.pi,len(ds)) if randomphase else np.zeros(len(ds));r=run(ds,ph,w); rows.append(r);print(ds,randomphase,r,flush=True)
for delta in [.2,.1,.05,.025,.0125]:
    r=run([1,1],[delta,-delta],[.5,.5]);rows.append(r)
    t=np.arange(2,200001); p=np.sin(delta)**4*np.cos(delta)**(2*(t-2));mean=np.cos(delta)**2+np.dot(t,p)
    assert abs(mean-r[4])<1e-8
    print('split',delta,r,'rare probability',np.sin(delta)**2,'conditional mean',1+1/np.sin(delta)**2,'lifetime scaled',delta**2/(-2*np.log(np.cos(delta))),flush=True)
print('max residuals',np.max(np.array(rows)[:,6:],axis=0),'truncations',sum(r[3]==200000 for r in rows))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for specified finite-slot law, branch occupancy and exact two-loop tail; independent audit pending. P1/G1 OPEN. No notification warranted: specific derived physical predictions, related known return quantization, not fundamental discovery or decisive general falsification. Manager handoff: real coherent branching creates gcd inclusion-exclusion via degeneracy, and infinitesimal phase detuning changes infinite-time mean discontinuously. This shows that integer recurrence can be physical without prime specificity and finite energy capture does not control delay. Do not promote to arithmetic generation. Retire further ideal fixed-delay parameter sweeps. RESUME HERE: check board, then if distinct from manager/other lanes consider a native local reciprocal phase degree of freedom (e.g. an energy-conserving optomechanical junction) and test whether backreaction protects or destroys the degeneracy without preset phase locking; compare frozen, dephased and dynamical controls, include mechanical energy. No schedule, protected workflow, old evidence, or manager board edits.
