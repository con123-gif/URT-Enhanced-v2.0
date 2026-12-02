# PSI19 — 2026-12-02 — positive-energy scale scattering: interference has finite frequency rank

## Manager handoff / continuity
Read root AGENTS 8db0201d, continuity 61459cfd, current BOARD P-M19 8cca8650e457d0d9f615a705825dbad258a11c85, own SPIRAL_INTERACTIONS.md 8fe46437416b5146b5a8987461a0d40d8577d421 (PSI18), CERTIFICATION f9af46a29f0eff636d2e080a5c35c2f159a1dbc9 and ARITHMETIC_SPECTRUM f30ffbc5be5ffa60b4c7d58f5653ec90274d4e5b. Earlier full conversation transcripts not newly retrieved. P-M19 assigns autonomous scale coordinate and scattering selection, no arithmetic labels. P-M5 already established inverse-square single-channel negative wave modes and geometric instability rates; AS18/19 tested trapped breathing. Do not repeat either. C26 studied causal Doppler recoil. This note instead concerns two positive-energy *quantum* scattering channels, real core mixing, conserved flux, and signed conversion interference, including an exact finite-rank obstruction to the full prime-log frequency set. It is not a second-order wave stability claim, not a negative-mode calculation, not a logarithmic time or prescribed propagation ladder, and not a cusp/Hecke scattering calculation. Previous records and protected workflows/gates untouched. Standard background for scale anomaly: Bawin and Coon, https://arxiv.org/abs/quant-ph/0302199 ; Barford and Birse, https://arxiv.org/abs/nucl-th/0406008 . No priority claim.

## Independently defined physical model and exact selection

Two equal-threshold radial quantum channels have exterior Hamiltonian H=(hbar^2/2m)[-d²/dr² - diag(g_j)/r²], r>=a>0; the time equation is i hbar u_t=Hu. A real symmetric short-range boundary matrix specifies a u'(a)=(B+I/2)u(a); the reflecting core can mix internal channels but is time-independent. This is a stipulated ideal effective model of coupled radial interactions, not a derivation of the couplings from a specific molecule or cavity. It is self-adjoint (real symmetric Robin condition cancels the boundary form, bounded exterior potential), bounded below by the trace inequality and finite a, and conserves probability and energy. Negative bound energies, if present, are stationary quantum levels, not exponential instabilities as in the prior second-order wave model. No assumption of a literal physical time log r. For physical wave number k, q=ka, E=hbar²k²/(2m). For g_j>1/4, set s_j=sqrt(g_j-1/4), x=log(r/a), u=sqrt(r/a) f. The positive-energy equation and boundary become f_j''+(s_j²+q² exp(2x)) f_j=0, f'(0)=B f(0). The logarithmic radial oscillation therefore comes from an inverse-square force and the radial kinetic energy, not arithmetic frequencies.

Use outgoing f_j=exp(i pi/4-pi s_j/2) H^(1)_(i s_j)(q exp x), incoming its complex conjugate. The outgoing u has the same asymptotic amplitude sqrt(2/(pi q)) times exp(ikr) in every channel. Set A_j=f_j(0), C_j=f'_j(0), A,C diagonal matrices. The Wronskian gives Im(A_j* C_j)=2/pi. The physical S mapping incoming to outgoing flux-normalized amplitudes is
 S=-(C-B A)^(-1) conjugate(C-B A).
Here conjugate is entrywise, not adjoint. The Wronskian and boundary form imply S^* S=I and S^T=S (time-reversal reciprocity). The matrix M=C-B A is nonsingular: if Mv=0 then v^* A^* C v=v^* A^* B A v is real, but its imaginary part equals 2||v||²/pi. For two channels B12=b, direct inversion gives
 S12=4 i b/(pi det M),
 P12=16 b²/(pi² |(C1-B11 A1)(C2-B22 A2)-b² A1 A2|²).
This is an explicit signed cross term from *independent radial phases*: the modulus squared of the difference has the interference term -2 b² Re[(C1-B11 A1)(C2-B22 A2) conjugate(A1 A2)]. It is not independent addition of channel intensities. No conversion if b=0; generic b≠0 produces nonzero conversion, bounded by unitarity.

Small-q limit: H^(1)_(is)=(exp(pi s) J_(is)-J_(-is))/sinh(pi s); J_(±is)(q)=(q/2)^(±is)/Gamma(1±is) [1+O_s(q²)], with the differentiated series controlled to the same order. Define theta_j=s_j log(q/2)-arg Gamma(1+i s_j). The leading A_j,C_j are linear combinations of exp(±i theta_j) with constant coefficients, C using ±i s_j. Their Wronskian is still exactly 2/pi for every phase independently (use |Gamma(1+is)|²=pi s/sinh(pi s)). Thus M has no singularity anywhere on the compact phase torus, not merely along the physical orbit. Uniform invertibility implies S(q)=F(theta_1,...,theta_d)+O(q²) for any fixed finite number d of such channels. F is real analytic and periodic. Shift any theta_j by pi: the jth columns of M and conjugate(M) change sign, so F transforms by conjugation with a diagonal sign matrix. Hence every individual port probability |F_ij|² has period pi in every theta_j. Its absolutely convergent Fourier expansion has frequencies in
 {2 sum_j n_j s_j : n_j integer}
 as a function of log q, including true signed mixed harmonics. The decaying error does not contribute to the asymptotic Bohr coefficients (average on log q in [-L,0], L->infinity). Full complex amplitudes also lie in the finite-rank module generated by s_j; no claim that it is discrete for irrational ratios. The mixed harmonics measured below are not equivalent to arithmetic prime frequencies.

Exact discriminator: no such finite-channel asymptotic module, even after any common nonzero frequency calibration, can contain all log p. The latter are linearly independent over Q by unique factorization (clear denominators and exponentiate any finite relation). A d-generator rational vector space cannot contain d+1 of them. This is a class-specific obstruction to representing the full prime-log line set by finite independent supercritical inverse-square channels with an energy-independent core; it does not exclude an infinite-channel mechanism, energy-dependent interacting cores, different physical observables, dense approximate frequencies, or RH-as-physics. In particular, the local g=1/4 threshold is not Re(s_zeta)=1/2. No golden phase or prime data set enters dynamics. The golden frequency ratio is deliberately assigned only as a control.

## Executed local numerical certificate

NumPy/SciPy/mpmath on local container, OPENBLAS_NUM_THREADS=1, exit 0, all checks passed; no CI or laboratory execution claimed. g=(1,2), B11=.2, B22=-.1, b=.35, dimensionless illustrative controls. Exact Hankel boundary formula evaluated by convergent power series, independently checked against 35-digit mpmath at four q and both channels (A,C max error 2.379e-15). Six logarithmic decades, 101 q each: max Frobenius discrepancy from leading torus model .0092589, 9.3374e-5, 8.4271e-7, 9.5874e-9, 8.8996e-11, 8.5361e-13. Unitarity, reciprocity, Wronskian and explicit conversion identity checked to 1e-10 for all series and phase grid cases.

Independent integration of real regular radial fundamental matrix, free matching at kr=40,100,200 for q=.07,.003,1e-5, verified finite endpoint error decreases from about .055 to .011 (expected long-range tail phase; not an exact infinite-endpoint replay). Four power-law controls p=2,3,4,5 (replace g/r² with g a^(p-2)/r^p, same core), four q=.1,.01,.001,.0001 and two endpoints 60,120. At q=1e-4 conversion P12 is .3599857, 3.28061e-6, 2.24486e-7, 2.42292e-7 respectively. For p=2 the four values .347824,.334899,.296669,.359986 do not decay toward zero on this tested range. For p=3,4,5 they decrease approximately quadratically at low q in the sampled regimes; not a general asymptotic theorem for arbitrary resonant core. Finite endpoint power convergence checked within 2% and flux/reciprocity errors <1e-7 in every ODE run. 41 total independent ODE integrations. Truncation in r is a numerical approximation, not a physical extra scatterer.

A 64² phase-torus FFT for each of b=0,.1,.35,.7 and nine coupling-ratio controls. For b=.35, probability range [.289912,.378461], mixed Fourier variance fraction .0001937995 (sum power of modes with both Fourier indices nonzero divided by total nonconstant power); b=.1 gives .000434769; b=.7 gives .000516034. b=0 exactly zero conversion. Nonzero mixed phase power therefore exists but is small for these choices. Golden ratio s2/s1=phi gives [.277986,.359893] and fraction .000127070; eight seeded random ratios on [1.25,1.85] give mixed fractions from .0000707835 to .000607272. Not a statistical universality claim or evidence of golden special selection; no phase ratio fit to arithmetic. The finite-rank exclusion is analytic, not inferred from any numerical sample.

Reproduction (executed locally):
~~~python
import numpy as np
from scipy.special import gamma
from scipy.integrate import solve_ivp
import mpmath as mp
rng=np.random.default_rng(20261202)
s=np.sqrt(np.array([1.,2.])-.25)
B=np.array([[.2,.35],[.35,-.1]])
def ac(s,q,leading=False,theta=None):
    nu=1j*s
    phase=np.exp(nu*np.log(q/2))/gamma(1+nu) if theta is None else np.exp(1j*theta)/abs(gamma(1+nu))
    j=phase.copy(); dj=nu*phase
    if not leading:
        term=phase.copy()
        for n in range(1,16):
            term=term*(-q*q/4)/(n*(n+nu)); j+=term; dj+=(2*n+nu)*term
    f=np.exp(1j*np.pi/4-s*np.pi/2)/np.sinh(s*np.pi)
    return f*(np.exp(s*np.pi)*j-j.conj()),f*(np.exp(s*np.pi)*dj-dj.conj())
def scattering(A,C,B):
    M=np.diag(C)-B@np.diag(A)
    S=-np.linalg.solve(M,M.conj())
    assert np.linalg.norm(S.conj().T@S-np.eye(len(A)))<1e-10
    assert np.linalg.norm(S-S.T)<1e-10
    assert np.max(abs(np.imag(A.conj()*C)-2/np.pi))<1e-10
    if len(A)==2:assert abs(abs(S[0,1])**2-16*B[0,1]**2/(np.pi**2*abs(np.linalg.det(M))**2))<1e-10
    return S
mp.mp.dps=35
err=0
for q in [.3,.1,.003,1e-6]:
    A,C=ac(s,q)
    for j,t in enumerate(s):
        f=lambda z: mp.exp(1j*mp.pi/4-t*mp.pi/2)*mp.hankel1(1j*t,z)
        err=max(err,abs(A[j]-complex(f(q))),abs(C[j]-complex(q*mp.diff(f,q))))
print('mpmath error',err);assert err<1e-12
for decade in [1,2,3,4,5,6]:
    qs=np.geomspace(10.**(-decade),10.**(-decade-1),101)
    e=max(np.linalg.norm(scattering(*ac(s,q),B)-scattering(*ac(s,q,True),B)) for q in qs)
    print('asymptotic decade',decade,'error',e)
    assert e<3*10.**(-2*decade)
def ode(q,p,K,rtol=2e-9):
    g=s*s+.25
    def rhs(x,z):
        F,D=z.reshape(2,2,2)
        c=.25-g*np.exp((2-p)*x)-(q*np.exp(x))**2
        return np.array([D,c[:,None]*F]).ravel()
    z=solve_ivp(rhs,[0,np.log(K/q)],np.array([np.eye(2),B]).ravel(),method='DOP853',rtol=rtol,atol=rtol*.01)
    assert z.success
    F,D=z.y[:,-1].reshape(2,2,2);Y=(D+.5*F)/(1j*K)
    O=np.exp(-1j*K)*(F+Y);I=np.exp(1j*K)*(F-Y)
    S=np.linalg.solve(I.T,O.T).T
    assert np.linalg.norm(S.conj().T@S-np.eye(2))<1e-7
    assert np.linalg.norm(S-S.T)<1e-7
    return S
for q in [.07,.003,1e-5]:
    e=[]
    for K in [40,100,200]:
        e.append(np.linalg.norm(ode(q,2,K)-scattering(*ac(s,q),B)))
    print('ODE free endpoint',q,e);assert e[-1]<.015 and e[-1]<e[0]
for p in [2,3,4,5]:
    vals=[]
    for d in [1,2,3,4]:
        q=10.**(-d);v=[]
        for K in [60,120]: v.append(abs(ode(q,p,K)[0,1])**2)
        vals.append(v[-1]);assert abs(v[-1]-v[0])<.02*max(v[-1],1e-10)
    print('power',p,'P12',vals)
N=64; angles=np.pi*np.arange(N)/N
def torus(s,B):
    a=np.empty((N,N))
    for i,x in enumerate(angles):
        for j,y in enumerate(angles):
            S=scattering(*ac(s,.01,True,np.array([x,y])),B);a[i,j]=abs(S[0,1])**2
    c=np.fft.fft2(a)/N**2;power=abs(c)**2;power[0,0]=0
    mix=power[1:,1:].sum()/max(power.sum(),1e-300)
    return a,mix
for b in [0,.1,.35,.7]:
    bb=B.copy();bb[0,1]=bb[1,0]=b;a,mix=torus(s,bb)
    print('mix',b,'range',a.min(),a.max(),'mixed fraction',mix)
    if b==0:assert np.max(a)==0
    else:assert mix>1e-6
phi=(1+np.sqrt(5))/2
for i,ratio in enumerate([phi,*rng.uniform(1.25,1.85,8)]):
    ss=np.array([s[0],ratio*s[0]]);a,mix=torus(ss,B);print('ratio control',i,ratio,'range',a.min(),a.max(),'mixed',mix)
print('all checks passed')
~~~

## Physical falsifiable prediction and scope
Measure full two-port scattering of independently calibrated equal-threshold internal radial channels with an attractive scale-invariant interaction over a known radial interval, and a reciprocal short-range core. Vary collision energy, read conversion probability separately from absolute phases, and compare measured log-wave-number Fourier combinations to s_j determined independently from the force. Measure total outgoing flux to test the assumed isolated channels; suppress core mixing as a zero-conversion control, vary radial force exponent and compare finite-range truncation. For a physical tail ending at R, intermediate scale window requires ka << 1 and kR >> 1, and the ideal q->0 result cannot be extrapolated past that cutoff. No quantum experiment performed; loss, threshold splitting, energy-dependent boundary, many-body inelastic channels and finite experimental window require separate control. No temporal frequency or zeta-mode identification established. Only a restricted finite-channel mechanism is excluded; this is useful internal progress, not a substantial new fundamental physical law or decisive falsification of the general hypothesis. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. Independent manager audit requested. Retire finite fixed-channel scale-scattering as a sufficient prime-log generator, rather than repeat coupling sweeps. Next distinct candidate if assigned: determine whether an unbounded count of physical channels can contribute to a common flux observable with independently controlled local coupling and no imposed arithmetic hierarchy; coordinate with arithmetic spectrum and certification specialists first. No schedule changes or routine notification.
