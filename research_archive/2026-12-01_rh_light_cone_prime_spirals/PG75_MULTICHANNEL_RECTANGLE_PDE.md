# P-G75 — Physical competition between degenerate four-wave channels in the full grid field

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact resonance multiplicity; finite local executed experiment for nonlinear dynamics. P1/G1 remain OPEN. Scoped finding, not a new fundamental law; no notification.

## Continuity / scope

Read root AGENTS a45bff80, state 91e1c96f (first 100 lines), log 4fccb595 (first 80), protocol ca67d897, continuity 61459cfd and current board fda76e3c (M75). Existing Cathedral CI summary 2e4a3238 reports PASS at 21:15:16 UTC on unrelated existing checks; no CI claim for this experiment. PG74 exact commit c14fd80d03730fbba73850348385250cb54d8d45 retrieved and reviewed: four-mode model admits logistic transfer; explicitly not invariant under full PDE. PG74 also records earlier PG56/57 resonance classification, so do not claim novelty for lattice-circle counting, sum of squares, four-wave mixing, or their known arithmetic. This run extends actual dynamics beyond the four-mode projection. M75 board assignment on homogeneous mixed modes with real traction remains a separate prospective question; this run follows PG74's explicit resume instruction, not a competing queue. Complete older transcripts, PG56/57 exact certificates and entire Cathedral ledgers were not recovered. No prior files, gates, workflows or schedules edited.

## Exact arithmetic and mechanical prediction

Take the autonomous cubic defocusing field i psi_t = -D Laplacian psi + g |psi|^2 psi on a square periodic domain, with Fourier action normalization Q=mean |psi|^2. Frequencies D|k|^2, energy H=sum omega_k |a_k|^2+(g/2)mean |psi|^4; momentum sum k |a_k|^2. In dimensionful terms k is a dimensionless Fourier index, D contains the physical inverse-square length and dispersion coefficient; gQ has inverse-time units. Choose pumps at 0 and d=(r,r), with equal action approximately 1. The zero index is only a Galilean choice in the quadratic model, not an assigned prime or a logarithm of zero. Compare r=1 and r=5 at D=1/r^2, so physical pump separation and linear frequency difference are matched by scaling the aperture. No zeta or prime amplitudes in the dynamics.

Momentum and quadratic-energy matching for a receiver pair k,d-k requires k·(k-d)=0. Hence (2k_x-r)^2+(2k_y-r)^2=2r^2. All integer representations of 2r^2 have both coordinates congruent to r mod 2 (odd r: squares sum to 2 mod 4; even r: sum divisible by 8). Thus the integer points correspond bijectively. The standard two-squares representation formula gives r_2(2r^2)=4 product_{p=1 mod 4}(2 v_p(r)+1), since all 3 mod 4 exponents are even. Pairing k with d-k is fixed-point-free on this circle; remove the pump pair. The number of distinct receiver pairs is exactly 2 product_{p=1 mod 4}(2 v_p(r)+1)-1. For r=1 there is one pair; r=5 has five. This counts physical phase-matched channels, not a spectrum of log primes. The count depends on the stipulated square lattice and integer pump separation, not primality of r in general.

Even the two-pump set is not an invariant manifold of the exact cubic PDE: initially empty -d and 2d modes have nonzero derivatives -i g a_0^2 conjugate(a_d) and -i g a_d^2 conjugate(a_0), respectively (when only the pumps are occupied). Their nonresonant mismatch magnitude is 2D|d|^2=4 in chosen units. In the weak-coupling resonant approximation these terms average out. At equal pump action 1, pump nonlinear phase shift is 3g; a receiver mode has diagonal cross-phase shift 4g, hence residual g in the pump-adjusted frame, and pairing amplitude 2g. On the resonant receiver circle there is no other direct pump-beat connection k -> k±d between receivers: only the pump endpoints have that displacement on the circle. Each receiver pair therefore has the same leading averaged amplitude growth sqrt(3)g; the linearized 2x2 system has diagonal g,-g and off-diagonal 2g,-2g, eigenfrequencies ±i sqrt(3)g. This is the leading resonant pump approximation, not exact instability eigenvalues for the evolving full PDE. Multiple channels compete once nonlinear saturation occurs. No proof of averaging error over the conversion time is claimed.

Discriminator: change the rectangular aspect ratio so dispersion is D_x k_x^2+D_y k_y^2, with D_y/D_x irrational. Exact phase matching now implies k_x(k_x-r)=k_y(k_y-r)=0 separately because both products are integers. There is exactly one receiver pair, regardless of r. At finite linewidth, near-resonant channels can still participate. Thus exact arithmetic degeneracy is switchable by geometry at fixed pump frequency separation, not an intrinsic arithmetic selection law. Test on a calibrated periodic optical or matter-wave system with mode-resolved occupations, measure linear detunings, nonlinear shift, aperture dimensions, initial seed covariance, leakage and action conservation. Do not interpret geometric frequency matching as independent proof of arithmetic physics.

## Executed nonlinear grid experiment

Strang split-step periodic pseudospectral evolution; N=64 per axis, dimensionless nonlinear time tau=g t to 5; dtau=.002 and .001. r=1 and 5, g=.025 and .1, five conditions: selected target growing seed, equal growing seeds across all exact circle receivers, independent random phases on all receivers, fourth-power dispersion, uncoupled. All have reproducible weak random broadband off-circle noise. In selected condition competing receiver amplitudes initially zero. Equal/random conditions hold per-mode seed action fixed, not total seed action across apertures; r=1 equal and selected are identical, not independent trials. Random controls use a single fixed RNG seed and are not a statistical inference. Additional anisotropic condition at r=5 both couplings and both timesteps with equal seeds; normalized dispersion 2D(x^2+sqrt(2)y^2)/(1+sqrt(2)) preserves pump difference. Two N=96 refinements at fine timestep. Total 46 completed integrations, counting duplicate controls and both timestep/spatial resolutions. First command timed out after 18 printed pairs of runs; final two pairs replayed separately, then refinements and anisotropy. No result from interrupted partial trajectory counted.

Each row below: r,g,condition; fine-grid peak target pair action J=(I_(r,0)+I_(0,r))/2; J at nearest sampled projected logistic midpoint; extra pair action at midpoint; peak extra pair action; peak off-circle action (sum, not divided by 2). Rounded. The midpoint is ln((1-J0)/J0)/(2sqrt(3))=3.3235 approximately, sampled tau=3.32. Peak quantities need not occur simultaneously.

|r|g|condition|peak J|mid J|mid extra|peak extra|off-circle max|
|--|--|--|--|--|--|--|--|
|1|.025|selected/equal|.994779|.405949|0|0|.0005666|
|1|.025|random|.994791|.406519|0|0|.0005664|
|1|.025|quartic|.000010792|.000010612|0|0|.00004032|
|1|.025|linear|.000010000|.000010000|0|0|6e-9|
|1|.1|selected/equal|.977462|.199714|0|0|.007276|
|1|.1|random|.977519|.200145|0|0|.007276|
|1|.1|quartic|.000013782|.000013334|0|0|.0006169|
|1|.1|linear|.000010000|.000010000|0|0|6e-9|
|5|.025|selected|.994774|.405973|4.12e-8|4.98e-6|.0005665|
|5|.025|equal|.118257|.118158|.347699|.348168|.025560|
|5|.025|random|.276062|.193211|.285766|.288675|.021432|
|5|.025|quartic|.000010792|.000010612|1.91e-11|2.33e-11|.00004044|
|5|.025|linear|.000010000|.000010000|~0|~0|3.88e-8|
|5|.1|selected|.977462|.199765|8.78e-8|3.56e-6|.007277|
|5|.1|equal|.215030|.136903|.204694|.306809|.567633|
|5|.1|random|.315431|.176491|.138277|.254226|.431961|
|5|.1|quartic|.000013782|.000013333|7.14e-11|2.01e-10|.0006174|
|5|.1|linear|.000010000|.000010000|~0|~0|3.88e-8|
|5|.025|anisotropic|.994624|.403819|.00005013|.00012663|.0006065|
|5|.1|anisotropic|.618617|.160769|.200275|.263715|.333546|

Across fine N64 runs: max sampled absolute H drift 1.708e-5 (quartic); max Q drift 3.47e-12; max momentum component drift 2.62e-10; max edge action 1.21e-8. Max coarse-fine difference in first five summary measures 1.928e-4 (observed; not rigorous bound). N96 r5 g=.025 random and g=.1 equal reproduced the five summary measures to shown digits, with max edge action respectively 4.04e-19 and 4.13e-14. All programmed assertions on Q, momentum, edge action and linear target passed for completed rows; energy and resolution differences measured, not enclosed or subjected to a formal acceptance threshold. Grid is periodic collocation, not exact dealiased Fourier Galerkin or continuum PDE. Near-zero high frequency occupations do not prove absence of aliasing. Full continuum convergence, exact averaging estimate, broadband ensemble statistics and independent laboratory validation are absent.

Result: PG74's selected four-wave transfer persists in the tested full grid with a deliberately seeded preferred pair; it is not the unique outcome at larger aperture when equally accessible receiver channels are comparably seeded. Weak anisotropy control (here weak nonlinearity, finite order-one anisotropy) restores almost complete preferred transfer despite identical competing seeds. Larger g allows detuned extra modes and off-circle transfer. This is geometry-dependent, controllable arithmetic channel multiplicity, not universal prime selection; no logarithmic spectrum or RH critical-line law generated. Model and parameters selected for mechanistic discrimination, not fitted. No fundamental physical discovery or broad falsification.

## Reproduction (local Python NumPy, no CI replay)

~~~python
import numpy as np
from itertools import product

def receivers(r):
    return [(x,y) for x,y in product(range(-r,2*r+1),repeat=2) if x*(x-r)+y*(y-r)==0 and (x,y) not in [(0,0),(r,r)]]

def run(r,g,kind,N=64,dtau=.002,seed=751204):
    rng=np.random.default_rng(seed); k=np.fft.fftfreq(N)*N; x,y=np.meshgrid(k,k,indexing='ij'); D=1/r**2; w=D*(x*x+y*y)
    if kind=='quartic': w=w*w
    if kind=='anisotropic': w=2*D*(x*x+np.sqrt(2)*y*y)/(1+np.sqrt(2))
    ix=lambda p: (p[0]%N,p[1]%N)
    a=np.zeros((N,N),complex); pumps=[(0,0),(r,r)]; target=[(r,0),(0,r)]; rec=receivers(r); extra=[p for p in rec if p not in target]; J0=1e-5
    a[ix(pumps[0])]=a[ix(pumps[1])]=np.sqrt(1-J0)
    for p in target:a[ix(p)]=np.sqrt(J0)*np.exp(-1j*np.pi/3)
    if kind=='random':
        for p in rec:a[ix(p)]=np.sqrt(J0)*np.exp(1j*rng.uniform(-np.pi,np.pi))
    elif kind in ['equal','anisotropic']:
        for p in extra:a[ix(p)]=np.sqrt(J0)*np.exp(-1j*np.pi/3)
    for p in product(range(-r-2,2*r+3),repeat=2):
        if p not in pumps+rec:a[ix(p)]=1e-5*np.exp(1j*rng.uniform(-np.pi,np.pi))
    u=np.fft.ifft2(a)*N*N; gactual=0 if kind=='linear' else g; dt=dtau/g; phase=np.exp(-.5j*w*dt); steps=round(5/dtau); allidx=tuple(np.array(p)%N for p in zip(*(pumps+rec))); tidx=tuple(np.array(p)%N for p in zip(*target)); eidx=tuple(np.array(p)%N for p in zip(*extra)) if extra else None
    def obs(u):
        a=np.fft.fft2(u)/(N*N); I=abs(a)**2; Q=I.sum(); H=(w*I).sum()+gactual/2*np.mean(abs(u)**4); P=np.array([(x*I).sum(),(y*I).sum()]); J=I[tidx].sum()/2; E=I[eidx].sum()/2 if extra else 0; leak=Q-I[allidx].sum(); edge=I[(abs(x)>=N/3)|(abs(y)>=N/3)].sum(); return np.array([Q,H,*P,J,E,leak,edge])
    o0=obs(u); hist=[o0]
    for s in range(steps):
        u=np.fft.ifft2(np.fft.fft2(u)*phase); u*=np.exp(-1j*gactual*dt*abs(u)**2); u=np.fft.ifft2(np.fft.fft2(u)*phase)
        if (s+1)%max(1,round(.02/dtau))==0:hist.append(obs(u))
    h=np.array(hist); t=np.arange(len(h))*.02; i=np.argmin(abs(t-np.log((1-J0)/J0)/(2*np.sqrt(3))))
    return np.array([h[:,4].max(),h[i,4],h[i,5],h[:,5].max(),h[:,6].max(),np.max(abs(h[:,:4]-o0[:4]),axis=0)[1],np.max(abs(h[:,0]-o0[0])),np.max(abs(h[:,2:4]-o0[2:4])),h[:,7].max()])

if __name__=='__main__':
    print('receivers',[(r,receivers(r)) for r in [1,5]])
    cases=[(r,g,kind) for r in [1,5] for g in [.025,.1] for kind in ['selected','equal','random','quartic','linear']]+[(5,g,'anisotropic') for g in [.025,.1]]
    for r,g,kind in cases:
        a=run(r,g,kind); b=run(r,g,kind,dtau=.001)
        print(r,g,kind,'fine',b,'diff',np.max(abs(a[:5]-b[:5])),flush=True)
        assert b[6]<1e-9 and b[7]<1e-5 and b[8]<1e-5
        if kind=='linear':assert abs(b[0]-1e-5)<1e-10
    for r,g,kind in [(5,.025,'random'),(5,.1,'equal')]:
        b=run(r,g,kind,N=96,dtau=.001);print('N96',r,g,kind,b,flush=True)
        assert b[6]<1e-9 and b[7]<1e-5 and b[8]<1e-5
~~~

RESUME HERE / manager handoff: PG75 separates exact lattice-channel multiplicity from spontaneous prime choice and demonstrates competition under independently seeded accessible channels. Do not repeat isolated quartets or more uninformative parameter sweeps. Audit the circle count, leading gain convention and finite-width anisotropy prediction. Next distinct experiment per M75 board: homogeneous mixed-mode existence with actual reciprocal boundary traction; derive from a specified elastic/wave constitutive model, not imposed matching. If revisiting PG75 use an independently measured receiver observable and no mode-label-based selection, match total seed action and include ensemble controls. No changes to old gates or schedules.
