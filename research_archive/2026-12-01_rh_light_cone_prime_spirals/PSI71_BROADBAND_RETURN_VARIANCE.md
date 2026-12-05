# PSI71 — broadband escape variance grows under delay refinement, despite finite mean
2026-12-05. Spiral Interactions lane / manager handoff. Read root AGENTS, state/log openings, research and continuity protocols, current BOARD tail M83, main SPIRAL_INTERACTIONS tail, exact PSI70 unequal-delay commit 13c3e71257464f02b53c5e37267c4fe2ac9a3a41, directory listing, PSI29, PSI32, PSI51 and other PSI70 directional escape. PSI29 already established gcd-dependent mean and covariance for a Householder junction and a singular two-slot phase-detuning tail; PSI32 already established continuous-time port/bulk survival derivative. Neither is new here. New scoped result is second moment divergence under fixed-total-physical-length coprime refinement, at nonzero prompt reflection, and independently measured output moments rather than narrow-pole counts alone. Related known return quantization: Grünbaum et al., CMP 320 (2013) 543–569, https://arxiv.org/abs/1202.3903 (abstract checked). No claim of literature priority. Full historical transcripts, all auxiliary records and native CI not retrieved; old queue/registry/gates excluded by user's separate-project instruction.

## Physical system and exact observable
Use PSI70 lossless folded two-arm coupler, r in (0,1), b=(1+r)/2, internal junction C=[[b,b-1],[b-1,b]]. Delays L and M positive integer time bins of duration dt; N=L+M. Complex slot amplitudes normalized to packet energy. Shift all slots forward each tick; last slot in each arm enters the junction; junction also accepts one external input, produces one outgoing packet; full (N+1)-dimensional step is orthogonal. In block form x_(k+1)=A x_k+B u_k, y_k=Cout x_k-r u_k. B on first slots and Cout on last slots have both entries sqrt((1-r²)/2). Full norm ledger ||x_next||²+|y|²=||x||²+|u|². Prepare x_0=0, u_0=1, other u=0. Return energy probabilities p_0=r², p_k=|Cout A^(k-1)B|² for k>=1. They are classical energy fractions; no quantum measurement assumption. Actual power-normalized impulse requires an increasingly broad bandwidth as dt shrinks, a decisive limitation below.

Dark subspace D has dimension g=gcd(L,M): unit-modulus eigenvectors must have opposite last-slot amplitudes (Cout x=0); shifts then enforce both lambda^L=lambda^M=1, and each common root has exactly one dark combination. Conversely such vectors exist by backward propagation. These eigenvectors span the sequences periodic modulo g in each arm with opposite signs. For a contraction, a unit-modulus eigenvector also satisfies A* x=conj(lambda)x (equality of norm implies A*A x=x), hence this subspace reduces A. B is orthogonal to D by AA*+BB*=I. On D-perp, dimension d=N-g, the restriction a has spectral radius strictly less than one. Denote u the restricted B. Then all injected energy exits, no external excitation of exact dark states. In the following matrices are restricted to D-perp.

Let S_j=||a^j u||²=P(K>j), T_j=Tr(a^j(a*)^j). Unitarity gives uu*=I-aa*, so S_j=T_j-T_(j+1), exact even for nonnormal a; telescoping uses a^j aa*(a*)^j. For internally prepared uniform incoherent mixture over accessible modes, survival is T_j/d; the externally prepared impulse survival is its discrete derivative times d. This does NOT require random phase for propagation. The integrated external mean E K=sum S_j=d, which is the old PSI29 identity in this nonzero-r setting. New observable:
E K² = sum_(j>=0)(2j+1) S_j = 2 sum_(j>=0) T_j-d = 2 Tr W-d,
where W=I+aWa* is the unique positive Stein solution W=sum a^j(a*)^j. All moments finite at fixed finite N. The mean internal residence for the accessible isotropic preparation is Tr(W)/d, so E K²=2d E_bulk -d with E_bulk=sum of bulk survival over j>=0 (tick convention). This is an exact joint preparation/escape measurement, not an assumption that all resonances are equally excited by the port.

For any eigenvalue lambda of a, ||a^j||_F² >= ||a^j v||²=|lambda|^(2j) with normalized eigenvector v. Therefore E K² >= 2/(1-|lambda|²)-d. Importantly the lower bound applies to external impulse output, not arbitrary trapped initial history. No modal independence or normality invoked.

## Coprime refinement, fixed physical round-trip sum
Set dt=tau/N, fixed tau>0, r fixed; choose coprime positive L,M with N increasing (e.g. consecutive Fibonacci numbers, or consecutive integers). Bezout gives mL-nM=1. At omega_0=2pi(n+m)/N in rad/tick, the two phases are +theta,-theta mod 2pi, theta=2pi/N. This frequency is not a common dark mode modulo 2pi because (n+m)L-nN=1 cannot hold for n+m multiple N. PSI70 local determinant after scaled z=N(s-i omega_0) is
1-b[exp(-L z/N-i theta)+exp(-M z/N+i theta)]+r exp(-z)=0.
Derivative in z at origin is (1-r)/2; analytic implicit function yields Re z=-kappa theta²+O(theta^4), kappa=(1+r)/(1-r). Uniform in length fraction L/N on a compact interior interval by analytic implicit function theorem with parameters (finite covering; nonzero derivative independent of ratio, bounded exponential coefficients). Hence an actual pole of the time-bin matrix has amplitude decay gamma=-log|lambda|=4pi² kappa/N³+O(N^-5), positive for sufficiently large N. Not a dark eigenvalue, therefore in a. A nonzero determinant root gives the two boundary amplitudes and their slot propagation as eigenvector; lambda=exp(s). The second moment lower bound then yields liminf E K²/N³ >= 1/(4pi² kappa), and
E physical time = tau(1-1/N), but liminf E[(dt K)²]/N >= tau²/(4pi² kappa).
Thus the physical return-time variance diverges at least linearly along this idealized coprime broadband refinement while the mean remains finite. No claim of upper bound or exact coefficient. Same effect for nongolden coprime sequences; even near equal arms L=N0, M=N0+1. Contrast fixed rational ratio refined by multiplying both lengths: the scalar transfer depends only on z^g, so the physical distribution is unchanged if dt is divided by g. Exact equal arms are not a limit of the infinite-time second moment along this coprime broadband family. Narrow resonance existence alone would not establish this result; impulse/trace identity makes its contribution unavoidable for the stated preparation.

Independently derive scalar transfer H(z)= [-r+b(z^L+z^M)-z^(L+M)]/[1-b(z^L+z^M)+r z^(L+M)] by eliminating two returning arm amplitudes, with z the tick delay variable. It has modulus 1 on unit circle after removable factors at dark roots, from conservation, and coefficients are output impulse amplitudes. Used below to compute directly measured moments, separately from matrix eigenvalues and W. Input is one time bin, not fixed smooth physical pulse. As dt→0 the bandwidth expands; real device dispersion, losses, finite carrier bandwidth, noise and finite observation can defeat this divergence. No inference for a fixed-bandwidth continuum pulse, no universal RH threshold, no prime frequency generation. Arithmetic coprimality is imposed by chosen device lengths, not spontaneously selected.

Physical discriminator: build programmable passive delay network with matched total travel time, vary integer arm lengths and bin duration using calibrated coupler, measure actual returned energy histogram and integrated storage using internal taps. Compare coprime approximants, fixed rational ratio dilation, generic power ratio and random lengths/couplings; vary pulse duration independently and measure the finite-bandwidth cutoff. At each fixed setting compare measured mean and second moment to independent delay and Stein prediction, include prompt reflection; estimate missing tail via calibrated late-time decay, not mere total energy convergence. Bright/dark projection must not be inferred by loss alone. In optical hardware finite carrier and dispersion preclude unbounded ideal bandwidth; this is a finite-device prediction and singular model limit, not experimentally established physics.

## Execution receipts
Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/psi71.py, exit 0. 20 devices: five Fibonacci, four consecutive integer, three rational/equal controls, two generic ratio approximants to 2^.8, six seeded random length/coupling devices. All checked full unitary step and reducing dark subspace, two independent Stein solves, 64-step trace/port survival difference and eigenvalue lower bound; 12 independent scalar impulse filters for N<=45 with horizon min(1e6, ceil(25/gamma)), actual observed zeroth/first/second moments compared against matrix prediction. Max normalized Gramian residual 1.6868511201819e-11; max normalized W equation residual 1.641473593942473e-11; max telescope point residual 1.0635936575909e-12. Max relative direct scalar output errors [4.44089210e-16,1.22124533e-15,4.81326090e-12]. All programmed assertions passed; no failed run. Numeric check on spectral radius compares narrowest decay to 1.5 times asymptotic branch prediction; it does not identify the exact pole branch. No independent CI or lab replay. Examples at r=.35: (L,M)=(8,13),(13,21),(21,34),(34,55),(55,89): second moments 821.334147,2788.632311,9902.910956,36824.630174,142307.746271 ticks²; E K²/N³=.08868741,.07095034,.05952163,.05223581,.04765858. Consecutive integer (8,9),(13,14),(21,22),(34,35) ratios .09588581,.07644499,.06342248,.05484116. The analytic lower asymptotic coefficient at r=.35 is (1-r)/(4pi²(1+r)), not fitted. Equal (12,12): mean 12 and second moment 184.205128; not comparable at fixed dt as a continuum limit. No large-N fit asserted.

Reproduction (executed):
~~~python
import numpy as np
from math import gcd, sqrt, pi
from scipy.linalg import null_space, solve_discrete_lyapunov
from scipy.signal import lfilter
rng=np.random.default_rng(711205)

def matrices(L,M,r):
    N=L+M; b=(1+r)/2; A=np.zeros((N,N)); B=np.zeros(N); C=np.zeros(N)
    for i in list(range(1,L))+list(range(L+1,N)): A[i,i-1]=1
    A[np.ix_([0,L],[L-1,N-1])]=[[b,b-1],[b-1,b]]
    B[[0,L]]=C[[L-1,N-1]]=sqrt((1-r*r)/2)
    g=gcd(L,M); D=np.zeros((N,g))
    for i in range(L): D[i,i%g]=1
    for i in range(M): D[L+i,i%g]=-1
    D/=np.sqrt(N/g); V=null_space(D.T); a=V.T@A@V; u=V.T@B
    U=np.block([[A,B[:,None]],[C[None,:],np.array([[-r]])]])
    assert np.linalg.norm(U.T@U-np.eye(N+1))<1e-12
    assert np.linalg.norm(V.T@A@D)<1e-12 and np.linalg.norm(D.T@A@V)<1e-12 and np.linalg.norm(D.T@B)<1e-12
    assert np.linalg.norm(np.eye(N-g)-a@a.T-np.outer(u,u))<1e-12
    return a,u,N-g

def pulse(L,M,r,K):
    b=(1+r)/2; num=np.zeros(L+M+1); den=num.copy();num[0]=-r;den[0]=1
    for j in [L,M]: num[j]+=b; den[j]-=b
    num[-1]=-1;den[-1]=r
    x=np.zeros(K+1);x[0]=1; h=lfilter(num,den,x); k=np.arange(K+1,dtype=float);p=h*h
    return np.array([p.sum(),k@p,(k*k)@p])

cases=[(8,13,.35),(13,21,.35),(21,34,.35),(34,55,.35),(55,89,.35),
       (8,9,.35),(13,14,.35),(21,22,.35),(34,35,.35),
       (8,14,.35),(12,18,.35),(12,12,.35),(15,26,.35),(19,33,.35),
       *[(int(L),int(M),float(r)) for L,M,r in zip(rng.integers(5,24,6),rng.integers(25,40,6),rng.uniform(.15,.8,6))]]
maxerr=0; maxlyap=0; maxpulse=np.zeros(3); npulses=0
for L,M,r in cases:
    a,u,d=matrices(L,M,r); ev=np.linalg.eigvals(a); rho=max(abs(ev)); assert rho<1
    I=np.eye(d); W=solve_discrete_lyapunov(a,I); G=solve_discrete_lyapunov(a,np.outer(u,u))
    gram=np.linalg.norm(G-I)/sqrt(d); lyap=np.linalg.norm(W-a@W@a.T-I)/sqrt(d)
    assert gram<2e-6 and lyap<2e-6, (L,M,gram,lyap)
    maxerr=max(maxerr,gram);maxlyap=max(maxlyap,lyap)
    m2=2*np.trace(W)-d; lower=2/(1-rho*rho)-d; assert m2>=lower*(1-1e-7)
    if gcd(L,M)==1:
        T=L+M; kappa=(1+r)/(1-r); pred=4*pi*pi*kappa/T**3
        assert -np.log(rho)<1.5*pred,(L,M,r,-np.log(rho),pred)
    if L+M<=45:
        K=min(1000000,int(np.ceil(25/(-np.log(rho)))))
        obs=pulse(L,M,r,K); e=abs(obs/np.array([1,d,m2])-1);maxpulse=np.maximum(maxpulse,e);npulses+=1
        assert max(e)<1e-6,(L,M,r,K,obs,d,m2,e)
    P=np.eye(d); v=u.copy(); tel=0; max_tel=0
    for n in range(64):
        Q=a@P; s=v@v; diff=np.sum(P*P)-np.sum(Q*Q); max_tel=max(max_tel,abs(s-diff));tel+=s;P=Q;v=a@v
    assert max_tel<1e-10 and abs(tel-(d-np.sum(P*P)))<1e-10
    print(L,M,round(r,6),'d',d,'mean2',round(m2,6),'mean2/T^3',round(m2/(L+M)**3,8),'gamma',-np.log(rho),'gram',gram,'lyap',lyap,'telescope',max_tel)
print('cases',len(cases),'pulse cases',npulses,'max gram',maxerr,'max lyap',maxlyap,'pulse relative errors',maxpulse)
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model identities and lower bound, independent audit pending. P1/G1 OPEN. Prior mean law explicitly not a new result. Manager audit request: verify scaled near-dark pole uniformity, impulse second moment and bandwidth qualification. RESUME HERE: do not repeat fixed-delay sweeps. If board permits, examine fixed physical bandwidth/smooth impulse with finite loss and actual high-frequency excitation suppression, and whether a physically measurable singularity survives without unbounded-bandwidth preparation. No new fundamental law or decisive broad falsification; no user notification. Previous files, physical gates, workflows and schedules unchanged.
