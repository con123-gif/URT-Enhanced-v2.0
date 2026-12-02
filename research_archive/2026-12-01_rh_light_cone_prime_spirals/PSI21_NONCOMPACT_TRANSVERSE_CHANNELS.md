# PSI21 — 2026-12-02 — continuous scale channels dephase in a lossless physical scattering model

Preflight: AGENTS.md 8db0201d, continuity 61459cfd, manager BOARD P-M22 264d7018d1243817d94580dad749533fd06893cc, SPIRAL_INTERACTIONS 8fe46437, PSI20 commit f7b329d6a208c3b0e8b904388a204cf7e9d31947 (full diff), supplied conversation. PSI20's compact bounded angular channels have finite active scale rank; manager asks for noncompact transverse channel spectral measure. This is a static interacting spatial cover, not a free Milne/future-cone clock, compact angular repeat, or manager moduli stress. PSI19/20 filenames guessed initially returned 404; PSI20 was subsequently recovered by commit; PSI19 scope recovered from PSI20, not independently reread. Older complete conversations and unrelated Cathedral state not newly retrieved. No old project or peer files changed.

## Conservative continuum and actual source-detector measure

Take a nonrelativistic particle on the universal cover of the exterior of a disk, r>=a>0, y in R, metric ds²=dr²+r²dy², Dirichlet at r=a. y is the unwrapped angle, not a periodic label. Real attractive potential -hbar² G/(2M r²), G>0, stipulated independently of arithmetic. This is an ideal infinite static configuration space, not an ordinary planar particle with periodic angle, and no realization of a fundamental spacetime claimed. Define H=(hbar²/2M)(-Delta-G/r²+G/a²) via the Friedrichs form on measure r dr dy. Its energy is nonnegative (potential plus offset nonnegative), self-adjoint, autonomous; norm and energy conserved. Offset does not change scattering. Far-field continuum energy above offset is hbar² q²/(2Ma²), q>0 dimensionless radial wavenumber. Fourier y momentum k is continuous dimensionless. With radial wave r^-1/2 u, the channel is -u''+(k²-G-1/4)u/r²=(q/a)² u. Supercritical k²<G gives s=sqrt(G-k²). All these channels occur without fitting numbers, primes, golden ratio or zeta. This spatial scale is not physical time.

Using equal outgoing/incoming radial flux, the channel S=-conj(A)/A, A=exp(i*pi/4-pi*s/2) H^(1)_(is)(q). For each s>0, expand J_(is)(q) by its ordinary convergent power series, and use H^(1)_(is)=(exp(pi*s)J_(is)-conj(J_(is)))/sinh(pi*s); see NIST DLMF https://dlmf.nist.gov/10.4 , https://dlmf.nist.gov/10.7 and https://dlmf.nist.gov/10.24. Let T=-log q, theta=s log(q/2)-arg Gamma(1+is), w=exp(-2i theta), b=exp(-pi s). Up to error o(1) pointwise in k as T->infty, the unitary reflection is

    S_as=i (w-b)/(1-b w)
        =-i b+i (1-b²) sum_{n>=1} b^(n-1) exp(2in[s(T+log 2)+arg Gamma(1+is)]).

For each fixed k, the denominator is nonzero and |S_as|=1. This retains all repeated scale harmonics, not a diagonal energy approximation. For |k|>sqrt(G), nu=sqrt(k²-G)>0 real, the Hankel small-argument leading term gives S->exp(-i*pi*(nu+1/2)); the two threshold points are null sets. The exact and asymptotic S differ strongly by dominated convergence on any fixed L² source, using bound 2; not a uniform-in-k assertion.

A fixed normalized incoming angular profile v and coherent detector d are L²(dk) by Plancherel, hence f=conj(d)v in L¹(dk). Normalize total radial incoming flux to 1 (the common radial wavenumber flux factor cancels). The measured return amplitude B(T)=integral f(k) S(k,q) dk; the total outgoing flux remains 1, but |B|² contains signed interference. Under k->s on each half of the active interval, the pushforward of every L¹ density is absolutely continuous: the inverse k=+/-sqrt(G-s²) is smooth on the interior with integrable Jacobian, and endpoints have zero measure. For each n>=1 the harmonic integral tends to zero by the Riemann-Lebesgue lemma. Exchange of sum and integral is justified even near the threshold because sum_{n>=1}(1-b²)b^(n-1)=1+b<=2, so integrated absolute tail tends to zero. Therefore for ALL fixed L² input and detector profiles,

    lim B(T)=integral conj(d)v Sbar dk,
    Sbar=-i exp(-pi sqrt(G-k²)) on k²<G,
    Sbar=exp(-i*pi*(sqrt(k²-G)+1/2)) on k²>G.

The noncompact continuum gives infinitely many independent scale frequencies but no persistent nonzero-frequency line in the fixed-port response. It is a weak scattering limit, not absorption or strong relaxation. In fact by applying the same weak limit to detector Sbar v and using exact unitarity,

    lim ||(S-Sbar)v||² = integral_active |v|²(1-exp(-2pi s)) dk.

For every source with positive active weight this is strictly positive: coherent signal decay and total flux preservation coexist. For the scalar intensity |B|² the limit is |<d,Sbar v>|², not necessarily zero. Ideal delta-function transverse plane waves or energy-dependent shrinking momentum apertures escape the fixed-L²-port assumption. So does compactifying the transverse direction; no claim against singular/atomic spectral measures, nonseparable dynamics or other physical models. This is a stronger obstruction than merely comparing channel counts: the continuum phase distribution itself removes persistent scale-line signals from fixed physical ports. The phases do not encode prime-log amplitudes.

## Executed numerical controls (local Python, exit 0)

G=1, symmetric source/detector supported in |k|<=.9, smooth taper (1-(k/.9)^2)^2 exp(-k²). Initial untapered support to k=1 failed the stated resolution check at the sharp threshold; no converged endpoint numerics claimed. The general analytic argument includes the endpoint without a numerical extrapolation. Dispersion k² is the local metric model. Effective |k|^p with p=1,4 are altered transverse constitutive controls, not the same local Laplacian; their monotone pushforwards likewise have no atoms. Computed exact Hankel-series reflection for nine T values, independently checked 9 values against mpmath Hankel, continuum quadratures 2048 and 4096 nodes, 193 uniformly spaced scale samples in each window, eight seeded smooth random detector phases, pi and golden-angle detector phase gradients. Four discrete atomic channels serve as contrast (not continuum quadrature). Numbers:
- RMS oscillatory deviation from predicted complex limit on T=[16,32], [64,128], [256,512]: p=1 [.13705576,.03419885,.00859408], p=2 [.55200501,.28575338,.14359434], p=4 [.91576965,.76431037,.58949324]. Different decay rates reflect the transverse dispersion and source, not a universal half exponent. For p=2 the predicted limit is -.04811581456807727 i, predicted squared norm residual .997627688350784; measured at T=512 norm residual 1.00833074, still finite. No inference of a convergence rate from nine points.
- Atomic control RMS [.38021535,.48787290,.49700584]: no continuum cancellation. Golden-angle gradient RMS [.46778303,.25950191,.13659822], pi gradient [.44374754,.25188001,.13450790]; random phase median [.58869205,.22848526,.13507466]. No special golden preference. These are detector preparations, not dynamically generated phi.
- Maximum quadrature refinement difference for reported point observables 2.01e-12. Max per-channel flux residual 4.45e-16. Independent mpmath exact Hankel comparison 8.01e-16. For p=2 exact-vs-leading outgoing vector errors at T=2,4,8,16 were .00450598413,7.95342299e-5,2.63719830e-8,3.31392144e-15. No lab or CI replay claimed.

Executed reproduction (unused import omitted):
~~~python
import numpy as np
from scipy.special import roots_legendre, loggamma
rng=np.random.default_rng(20261202)
def compute(N,p=2,phase=0,random=None):
    x,w=roots_legendre(N); k=.9*(x+1)/2; w=.9*w/2
    s=np.sqrt(1-k**p); r=np.exp(-np.pi*s); ga=loggamma(1+1j*s).imag
    src=np.exp(-k*k)*(1-(k/.9)**2)**2; det=src*np.exp(1j*phase*k)
    if random is not None:
        for j,c in enumerate(random): det=det*np.exp(1j*c*np.cos(np.pi*(j+1)*k))
    src/=np.sqrt(np.dot(w,abs(src)**2)); det/=np.sqrt(np.dot(w,abs(det)**2)); f=det.conj()*src
    mean=-1j*r; lim=np.dot(w,f*mean); var=np.dot(w,abs(src)**2*(1-r*r))
    def S(T,exact=False):
        theta=-s*(T+np.log(2))-ga
        z=np.exp(1j*theta)
        if exact:
            term=z.copy(); q2=np.exp(-2*T)/4
            for n in range(1,15):
                term=term*(-q2)/(n*(n+1j*s)); z+=term
        A=np.exp(1j*np.pi/4)*(z-r*z.conj())
        return -A.conj()/A
    flux=0.; errs=[]; out=[]
    for T in [2,4,8,16,32,64,128,256,512]:
        a=S(T); b=S(T,True); flux=max(flux,np.max(abs(abs(b)-1)))
        errs.append(np.sqrt(np.dot(w,abs(src*(a-b))**2)))
        out.append((T,abs(np.dot(w,f*b)-lim),np.dot(w,abs(src*(b-mean))**2)))
    rms=[]
    for T in [16,64,256]:
        vals=np.array([np.dot(w,f*S(t))-lim for t in np.linspace(T,2*T,193)])
        rms.append(np.sqrt(np.mean(abs(vals)**2)))
    return np.array(out),np.array(rms),lim,var,flux,np.array(errs)
for p in [1,2,4]:
    a,b,lim,v,fl,e=compute(2048,p); ar,br,*_=compute(4096,p)
    assert np.max(abs(a-ar))<2e-5 and np.max(abs(b-br))<2e-6
    assert fl<1e-12 and b[-1]<b[0]
    print('power',p,'rms',b,'lim',lim,'var',v,'last',a[-1], 'refine',np.max(abs(a-ar)),'flux',fl,'exact_asym',e[:4])
for phase in [np.pi,2*np.pi/((1+np.sqrt(5))/2)**2]:
    a,b,lim,v,fl,e=compute(2048,2,phase=phase);print('phase',phase,'rms',b)
ran=[]
for j in range(8):
    a,b,*_=compute(2048,2,random=rng.normal(size=4));ran.append(b)
print('random phase rms median',np.median(ran,axis=0),'range',np.min(ran,axis=0),np.max(ran,axis=0))
k=np.array([.12,.36,.6,.84]);s=np.sqrt(1-k*k);r=np.exp(-np.pi*s);ga=loggamma(1+1j*s).imag
mean=-1j*r
for T in [16,64,256]:
    t=np.linspace(T,2*T,193)[:,None]; z=np.exp(2j*(s*(t+np.log(2))+ga)); a=1j*(z-r)/(1-r*z)
    print('atomic rms',T,np.sqrt(np.mean(abs(np.mean(a-mean,axis=1))**2)))
import mpmath as mp
err=0
for s in [.1,.4,.9]:
    for T in [0,2,5]:
        with mp.workdps(35):
            q=mp.exp(-T); A=mp.exp(1j*mp.pi/4-mp.pi*s/2)*mp.hankel1(1j*s,q); ref=complex(-mp.conj(A)/A)
        z=np.exp(1j*(-s*(T+np.log(2))-loggamma(1+1j*s).imag)); term=z
        for n in range(1,15):term*=(-np.exp(-2*T)/4)/(n*(n+1j*s));z+=term
        A=np.exp(1j*np.pi/4)*(z-np.exp(-np.pi*s)*z.conjugate());err=max(err,abs(-A.conjugate()/A-ref))
assert err<1e-12
print('independent hankel max error',err)
~~~

Physical test conditional on realizing the separable noncompact metric and independently calibrated inverse-square interaction, e.g. an analog waveguide with measured radial dispersion and transverse momentum. Measure phase-sensitive projection onto a fixed input/detector mode and separately integrated outgoing flux, vary transverse aperture and compare discretized transverse channel control. Predict lossless dephasing, with coherent limit fixed by transverse momentum distribution and nonvanishing norm residual. Finite transverse size, finite radial tail and nonseparable coupling limit the observable asymptotic window; extremely large T values are mathematical scale controls, not practical laboratory energies. No assumption of a universal geometry, inverse-square interaction or scale source. The exact result is model-specific and does not establish new fundamental physics, RH, or unique arithmetic selection.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this continuum model and fixed-port limit; P1 OPEN. Manager handoff: PSI20 compact bounded channels give finite oscillatory rank; PSI21 noncompact absolutely continuous channel momentum instead dephases all nonzero scale harmonics in every fixed L² coherent detector, even though individual channels and full state remain unitary. This rules out the specified separable continuous route as a sufficient persistent prime-log generator, not general noncompact systems. No user notification. Next distinct mechanism, subject to board: physically generated point/singular spectral measure on noncompact transverse space with localization and independent fixed-port overlap; compare against disorder-induced localization and a continuum, without using arithmetic potentials or choosing parameters to match target frequencies. Avoid further inverse-square phase sweeps. Preserve prior evidence and schedule.
