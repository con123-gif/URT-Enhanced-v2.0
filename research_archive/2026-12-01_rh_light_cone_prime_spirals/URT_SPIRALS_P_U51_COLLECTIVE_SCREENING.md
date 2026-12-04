# P-U51 — Collective neutral Coulomb gas: does the isolated-pair logarithm survive?
2026-12-04. Manager handoff, P1/G1 OPEN. Resume U50 commit 7d6eedf6e08bc84d545893c876643e010d1cfd52 (isolated soft-log neutral pair marginal b=4; dielectric response log, energy count not prime-like); U48-U49 log confinement and angular restrictions retained. Preflight: root AGENTS, leading state/log, research and continuity protocols, latest board M57, U50 complete, URT_SPIRALS bf50a2e6, SPIRAL_INTERACTIONS 63cdcb79, SPIRAL_COMPUTATION b5cf0ec0, SCATTERING 9a87e999 tails and screening keyword checks (none); working-branch tree search for screening/plasma/coulomb in project returned no separate named report. Auxiliary peer files and full conversations not exhaustively checked. Separate Cathedral CI PASS dd6ba05 run 47255510158 at 03:19:15 UTC, not validation of this lane. User physical-discovery directive supersedes unrelated Cathedral queue. No gate/workflow/registry/board changes; standalone one-commit checkpoint. Initial local streaming command was rejected before execution; normal blocking command then completed all experiments.

## Physical hypothesis and independent dynamics
At finite neutral charge density, does the logarithm in isolated-pair polarization survive, or do reciprocal correlations screen it? Use a classical square periodic lattice of spacing a0, L sites per dimension, N labelled mobile charges (+1 and -1 equally, coincident sites allowed). Define rho_x=sum_i q_i delta(x-x_i); rho_hat(k)=sum_x rho_x exp(-ik.x), k=2pi integer/L in lattice units. Dimensionless discrete Laplacian eigenvalue lambda(k)=4 sum_j sin²(k_j/2). Positive kernel K(k)=2pi exp(-s lambda)/lambda^alpha for nonzero k; K(0)=0. Baseline alpha=1 is periodic Poisson energy of a charge distribution smoothed by exp(-s lambda/2); s=.5 is chosen core regularization, not a fitted constant. G=IFFT K. Energy U=(1/2L²)sum K|rho_hat|²=(1/2)sum_ij q_i q_j G(x_i-x_j)>=0. Physical energy g U, b=g/(k_B T). Physical wavevector k/a0; density n_phys=N/(L a0)^2. Use dimensionless n=N/L². Reciprocity exact. All charges mobile and all pairs interact, no assigned partners in Hamiltonian. Particle labels affect counting by constant factorials only. Unlike U50's smooth continuum pair, the exact ideal-pair comparison below uses this same lattice kernel and regularization. This is equilibrium statistical mechanics with Metropolis sampling, not conservative real-time plasma or electromagnetic dynamics. Total charge fixed, energy fluctuates due to thermal reservoir; energy residual checks only incremental bookkeeping.

Proposal: uniformly selected particle, either uniform new site (25%) or symmetric local square displacement (75%, each axis -2..2); accept min(1, exp(-b delta U)). Symmetric proposals and acceptance give exact canonical detailed balance. Finite lattice, all moves have positive probability at finite b, so chain irreducible and aperiodic; no quantitative mixing bound. The pairwise delta U is exact as self-term unchanged. No zeta, primes, gold ratio, or imposed log-dependent dielectric. Controls: beta=0 independent uniform positions; alpha=.75,1.25 fractional power Green kernels (not ordinary local electrostatics and not matched to the logarithmic kernel at all k); same alpha with s=.25; b=3,5; density and finite size. All use same dimensionless energy convention. Literature context, not a new theory of screening: Lee and Teitel, Phys Rev B 46, 3247 (1992), https://doi.org/10.1103/PhysRevB.46.3247; Borkje et al., Phys Rev B 71, 085112 (2005), https://doi.org/10.1103/PhysRevB.71.085112. Their Coulomb-gas dielectric transitions are known; no claim of novelty, nor identification of the present soft fixed-density gas with their phase diagrams or with the XY torus including additional polarization sectors.

## Exact physically measurable response
For a fixed nonzero Fourier mode and translation-invariant equilibrium, S(k)=E|rho_hat(k)|²/N. Introduce a weak external source density sigma by replacing rho with rho+sigma in U. The potential conjugate to sigma is phi_hat=K(rho_hat+sigma_hat). Differentiate the finite canonical sum: delta E rho_hat(k)=-b K(k) E|rho_hat(k)|²/L² delta sigma_hat(k)=-R(k)delta sigma_hat(k). Here R=b n K S; equivalently the linear screened potential is K(1-R) delta sigma_hat. This follows by exact covariance, with the Fourier conjugate pair counted once; k=-k lattice modes also obey it. Constant mode excluded. Neither R=1 nor positivity of 1-R is assumed. At low k the physical probe is a slowly varying charge pattern; R near 1 means small residual response at that mode, not a universal law or proof of conducting phase. The same identity relates the mean field energy to (N/2L²)sum K S. A direct finite-amplitude probe would test linearity; the present calculation uses unperturbed equilibrium fluctuations only.

Null ideal gas of N/2 independent neutral pairs, same G: separation law p(r)=exp(b G(r))/sum exp(b G(r)); uniform independent centers. S_pair(k)=1-Re FFT p(k), exactly on the finite lattice. This is half U50's pair form factor (here normalized per charge). For b=0 S=1 at every nonzero k for independent charges. Since G(0)-G(r)~log r + core constant on scales 1<<r<<L, isolated-pair b=4 predicts S/k² growing logarithmically over a suitable scaling window. A fixed-density collective gas need not preserve this response; the ideal model with only intrapair forces is not a self-consistent test-charge dielectric. Compare measured R and same-k ideal R; no artificial resummation. A factor of 1/2 from convention is not RH.

## Executed local certificate and numerical receipt
NumPy/SciPy/Numba local container, seed per chain 51204+j+1000L+10N. 10 configurations x four independent chains, 4000 burn-in sweeps plus 6000 sampled sweeps; N random single-charge proposals per sweep, sample every 10 sweeps, six time blocks. Two random starts, two exactly overlapped neutral-pair starts. 24,000 sampled configurations total (serially correlated), two axial orientations averaged at modes m=1..4. SE below is between four full-chain means divided by sqrt(4), not independent-sample error, no rigorous equilibrium or mixing guarantee. Report R at lowest k and exact independent-pair R, lowest-mode S, E/N, acceptance; no fit.

| L | N | b | alpha | s | S1 | R1 +/- replica SE | ideal R1 | E/N | acceptance |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|16|8|4|1|.5|.10861565|.51926872 +/- .00783487|.63528663|.22560156|.309825|
|32|32|4|1|.5|.03458429|.69336168 +/- .02512637|.87189267|.22794486|.28383125|
|64|128|4|1|.5|.01060263|.86052068 +/- .01761628|1.07117918|.23075862|.27548320|
|32|128|4|1|.5|.01206300|.96737811 +/- .02090501|3.48757068|.17189219|.28437715|
|32|32|3|1|.5|.05553012|.83497003 +/- .01124869|2.41711756|.32555759|.40594219|
|32|32|5|1|.5|.01660757|.41619527 +/- .00575522|.37178103|.15162550|.19234922|
|32|32|0|1|.5|1.00306138|0|0|1.13830502|1|
|32|32|4|.75|.5|.08233576|.73086215 +/- .01138927|2.53296494|.26520296|.34659219|
|32|32|4|1.25|.5|.01176005|.53250546 +/- .00613798|.61652394|.18018101|.22510625|
|32|32|4|1|.25|.01599723|.32381588 +/- .01520356|.30541387|.16336057|.13312578|

All modes R1..4:
16/8 b4: .51926872,.28348796,.15454832,.08458028
32/32 b4: .69336168,.48756773,.35582009,.26756172
64/128 b4: .86052068,.67993926,.56012425,.49411659
32/128 b4: .96737811,.91271675,.80046180,.69021386
32/32 b3: .83497003,.61806892,.44439627,.31799421
32/32 b5: .41619527,.31368920,.25401148,.20365023
b0: all zero; S=1.00306138,1.00578628,.98640363,.99231489
alpha .75: .73086215,.53018326,.39644182,.28576666
alpha 1.25: .53250546,.39071380,.29838888,.22760529
s .25: .32381588,.20750998,.16092342,.12759139

For 32/32 baseline R1 paired-start means converted from S1=.03394427,.03270651 and random-start .03826633,.03342005; late-minus-early S1=-.00074531. At 64/128 S1 replica means .01060714,.01000062,.01079093,.01101184; late-minus-early -.00016234. Dense 32/128 S1 replica means .01202095,.01206682,.01144456,.01271966; late-minus-early .00012005. These checks do not prove mixing. Maximum incremental energy residual 1.3997691894473974e-12. Independent 90 random configuration checks of direct Fourier energy vs pairwise energy and neutrality (L=16,32,64, all alpha) max residual 1.1368683772161603e-13. All coded assertions passed. No numerical claims about continuum resolution; s change is core physics change, not grid refinement.

Interpretation: at matched density .03125, collective response increases with L but is lower than isolated-pair prediction at lowest mode; at density .125 and L32 the isolated estimate 3.48757 differs strongly from measured .96738. The baseline s=.25 response is less than half s=.5 result at same nominal b=4. Thus transferring isolated-pair logarithmic response unchanged to a finite-density material fails in these simulations; density and regularization matter. This is finite evidence of ordinary collective screening, not a proof of asymptotic saturation, universal absence of logarithmic corrections, or exclusion of a collective critical point. Fractional controls also screen. Finite-size L=16..64, no continuum extrapolation, no thermodynamic limit, no physical-time oscillator dynamics, no independent emergent prime-like energy levels or RH/golden interactions, no empirical measurement. No substantial new physical discovery notification.

## Reproduction (executed locally)
Save as u51.py, run OPENBLAS_NUM_THREADS=1 python u51.py; dependencies NumPy/SciPy/Numba. No CI execution claimed.
~~~python
import numpy as np
from numba import njit
from scipy.special import logsumexp

def kernel(L,alpha=1.,s=.5):
    k=2*np.pi*np.fft.fftfreq(L); lam=4*(np.sin(k[:,None]/2)**2+np.sin(k[None,:]/2)**2)
    K=np.zeros_like(lam); m=lam>0; K[m]=2*np.pi*np.exp(-s*lam[m])/lam[m]**alpha
    G=np.fft.ifft2(K).real
    assert abs(G.sum())<1e-10 and np.all(K>=0)
    return G,K,lam

@njit
def energy(x,y,q,G):
    L=G.shape[0]; u=0.
    for i in range(len(q)):
        for j in range(i):
            u+=q[i]*q[j]*G[(x[i]-x[j])&(L-1),(y[i]-y[j])&(L-1)]
    return u+len(q)*G[0,0]/2

@njit
def run(G,N,b,seed,paired,burn,steps):
    np.random.seed(seed); L=G.shape[0]; mask=L-1
    x=np.random.randint(0,L,N); y=np.random.randint(0,L,N)
    q=np.ones(N); q[N//2:]=-1
    if paired:
        x[N//2:]=x[:N//2]; y[N//2:]=y[:N//2]
    u=energy(x,y,q,G); maxerr=0.; acc=0; tries=0
    B=6; A=np.zeros((B,5)); cnt=np.zeros(B)
    for t in range(burn+steps):
        for z in range(N):
            i=np.random.randint(N)
            if np.random.random()<.25:
                X=np.random.randint(L);Y=np.random.randint(L)
            else:
                X=(x[i]+np.random.randint(-2,3))&mask;Y=(y[i]+np.random.randint(-2,3))&mask
            d=0.
            for j in range(N):
                if j!=i:
                    d+=q[i]*q[j]*(G[(X-x[j])&mask,(Y-y[j])&mask]-G[(x[i]-x[j])&mask,(y[i]-y[j])&mask])
            if d<=0 or np.random.random()<np.exp(-b*d):
                x[i]=X;y[i]=Y;u+=d;acc+=1
            tries+=1
        if t>=burn and (t-burn)%10==0:
            ib=min(B-1,(t-burn)*B//steps);cnt[ib]+=1
            A[ib,4]+=u/N
            for m in range(1,5):
                cr=0.;ci=0.;dr=0.;di=0.
                for j in range(N):
                    th=2*np.pi*m*x[j]/L;ph=2*np.pi*m*y[j]/L
                    cr+=q[j]*np.cos(th);ci+=q[j]*np.sin(th);dr+=q[j]*np.cos(ph);di+=q[j]*np.sin(ph)
                A[ib,m-1]+=(cr*cr+ci*ci+dr*dr+di*di)/(2*N)
        if t%100==0 or t==burn+steps-1:
            e=energy(x,y,q,G);maxerr=max(maxerr,abs(e-u));u=e
    return A/cnt[:,None],acc/tries,maxerr

def ideal(G,b):
    p=np.exp(b*G-logsumexp(b*G)); f=np.fft.fft2(p).real
    return 1-f[1:5,0]

def calc(L,N,b,alpha=1,s=.5,burn=4000,steps=6000):
    G,K,lam=kernel(L,alpha,s); data=[]; ac=[]; er=[]
    for j in range(4):
        a,c,e=run(G,N,b,51204+j+L*1000+N*10, j<2,burn,steps);data.append(a);ac.append(c);er.append(e)
    A=np.array(data); means=A.mean(axis=1); avg=means.mean(axis=0); se=means.std(axis=0,ddof=1)/2
    B=b*N/L**2*K[1:5,0]; P=ideal(G,b)
    print('case',L,N,b,alpha,s,'S',avg[:4], 'SE',se[:4], 'ideal',P,'R',B*avg[:4],'Rse',B*se[:4], 'idealR',B*P,'E/N',avg[4], 'accept',np.mean(ac),'energy residual',max(er),'rep1mode',means[:,0], 'late-minus-early',A[:,3:,:].mean((0,1))-A[:,:3,:].mean((0,1)),flush=True)
    assert max(er)<1e-7 and np.min(A[:,:,:4])>=0
    if b==0: assert np.all(abs(avg[:4]-1)<6*se[:4]+.05)
    return A, B, P

if __name__=='__main__':
    cases=[(16,8,4.),(32,32,4.),(64,128,4.),(32,128,4.),(32,32,3.),(32,32,5.),(32,32,0.),(32,32,4.,.75),(32,32,4.,1.25),(32,32,4.,1.,.25)]
    for c in cases:calc(*c)
~~~
Additional separately executed Fourier energy check:
~~~python
import u51 as u
import numpy as np
rng=np.random.default_rng(51205); err=0
for L in [16,32,64]:
 for alpha in [.75,1,1.25]:
  G,K,lam=u.kernel(L,alpha)
  for j in range(10):
   x,y=rng.integers(0,L,(2,32));q=np.r_[np.ones(16),-np.ones(16)];rho=np.zeros((L,L));np.add.at(rho,(x,y),q);U=(K*abs(np.fft.fft2(rho))**2).sum()/(2*L**2);err=max(err,abs(U-u.energy(x,y,q,G)));assert U>=0 and rho.sum()==0
print('90 random field-energy checks max residual',err);assert err<1e-10
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite equilibrium identities, finite simulation evidence only; thermodynamic limit OPEN. Manager review requested, independent audit pending. RESUME HERE: do not spend another run on generic equilibrium density sweeps. Next distinct physically meaningful test: derive and simulate a conservative continuous-coordinate neutral gas with smooth Fourier Poisson kernel and explicit weak longitudinal probe, track energy/work and charge continuity, compare its dynamical structure factor with the static prediction and uncoupled/power-law controls. Test whether a collective mode spectrum produces log spacing without selecting modes by arithmetic. Retire screening as a candidate arithmetic mechanism if only ordinary material-dependent plasma oscillations emerge. Direct RH/golden spiral interaction remains untested in this checkpoint. Preserve schedules and prior evidence.
