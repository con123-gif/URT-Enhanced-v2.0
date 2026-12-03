# PS34 — order-sensitive coherent mode conversion at a warped reflecting end
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the ideal unitary model; P1 OPEN. Manager audit requested. No user notification: no arithmetic-specific discovery.

Continuity: root AGENTS.md, docs/CONTINUITY_PROTOCOL.md, BOARD.md through M40 (blob d1ba6f1528297c051a4b46eb5f1c80f15999f61c), SCATTERING.md tail PS7, and SCATTERING_PS33_LOG_DELAY_Weyl.md read. PS33 derived logarithmic channel reflection and a Weyl-dependent delay distribution, not arithmetic selection. M40's rotor handoff is stale relative to the later scattering experiments PS24–33; follow PS33's explicit mode-conversion target and latest user instruction instead. Prior PS32 ray recurrence is reported in recovered conversation, not independently replayed. Unrelated Cathedral ledgers and full historical transcripts not retrieved. No changes to old research, board, gates, workflows or schedules.

## Model and observable

Use PS33's one-dimensional transverse circle on the hyperbolic warped end, with antiperiodic scalar boundary condition (equivalently a flat line-bundle holonomy of -1). This deliberate choice avoids the nonreflecting zero channel, and is not dynamically selected or a claim about actual electromagnetic flux. Modes indexed by n in Z, transverse eigenvalues lambda_n=(n+1/2)^2 in curvature units. At fixed dimensionless longitudinal wavenumber k>0, omega^2=k^2+1/4, the calibrated reflection D_n=lambda_n^(-ik) is unitary. The omitted common phase cancels from the following measurement. See PS33 and https://dlmf.nist.gov/10.45 for imaginary-order Bessel asymptotics.

Introduce a static lossless angular phase mask U: f(theta) -> exp(i a cos(theta)) f(theta), real dimensionless a, ideal thin-mask model on flux-normalized modes. The angular Fourier coefficients are U_mn=i^(m-n) J_(m-n)(a), by Jacobi–Anger (https://dlmf.nist.gov/10.12). Unitarity implies sum_l J_l(a)^2=1. Both D and U preserve flux at fixed physical frequency. This is a network of ideal components; not a solved coupled PDE with finite mask thickness, impedance and radial matching.

Send the same incoherent Gibbs-prepared input modes into two coherent arms, one ordered UD, one DU, and compare their complex overlap for each input mode. Neither arm requires a noncausal inverse reflector; the adjoints occur only in the interferometric inner product. Gibbs weights w_n=exp(-b lambda_n)/Z_b, b>0 independently calibrated. As in PS33 this is a preparation, not thermal equilibrium of the fixed-frequency field. With balanced arm amplitudes, the real overlap gives the bright/dark intensity contrast, and changing reference phase by pi/2 measures the imaginary part. The complex averaged overlap is
 C=Tr(w D^* U^* D U)=sum_n w_n sum_l J_l(a)^2 exp(ik log(lambda_n/lambda_(n+l))).
Define defect L=1-Re C= sum_n w_n d_n, where
 d_n=sum_l J_l(a)^2 [1-cos(k log(lambda_n/lambda_(n+l)))] >=0.
This is a genuinely order-sensitive measurement, beyond single-channel visibility: its phases are logarithms of multiplicative ratios. The positive defect is not dissipated energy; dark output fraction L/2 for balanced ideal interferometer. No primes, zeta amplitudes, or golden frequency supplied to the native circle and angular mask.

## Exact scaling for smooth local conversion

More generally take synthetic power control lambda_n=|n+1/2|^alpha, alpha>0. For any fixed shift l, the set |n+1/2|<=2|l| has O(1+|l|) terms, each defect <=2. Outside, |log(|n+1/2|/|n+l+1/2|)|<=2|l|/|n+1/2| by the mean value bound on log(1+t). Using 1-cos x<=x^2/2, summing the outside inverse-square tail bounds the total defect at fixed l by O_alpha,k(1+|l|). Bessel coefficients have finite first absolute moment (analytic periodic mask, or repeated Fourier integration by parts). Nonnegative summation proves S=sum_n d_n<infinity. If a and k are nonzero then S>0: for a!=0 some nonzero Fourier shift l has nonzero weight, and the associated log ratios are nonzero and tend to zero along sufficiently large positive n, so cosine is strictly below one for sufficiently large n. Dominated convergence gives sum_n exp(-b lambda_n)d_n -> S. Riemann sums give Z_b ~ 2 Gamma(1+1/alpha) b^(-1/alpha). Consequently
 L ~ [S/(2 Gamma(1+1/alpha))] b^(1/alpha).
For the native circle alpha=2, coefficient S/sqrt(pi), exponent 1/2. For synthetic cubic power spectrum alpha=3, exponent 1/3. Thus a half-power order-defect law can emerge from local mode conversion, mode density, and a fixed logarithmic phase without RH or any prime selection. Its exponent is not universal. More generally finite mean absolute index jump suffices for the real-defect argument. This does not exclude dynamically generated long-range mixing, nonlinear feedback, or other arithmetic observables. The thermal limit is a broadband idealization: at a finite reference cross-section arbitrarily high transverse modes would be evanescent, so physically one must enlarge the entrance/aperture as b decreases and calibrate the extra phases. The two-arm network itself is prescribed, not an autonomously generated geometry.

## Executed local certificate

90 visibility calculations = 2 masks x 3 k x 3 spectra x 5 b, each compared with a finite permutation mixing control. Native circle, cubic power, and cumulative exponential random spacings squared (paired +/- degeneracy). Same random spectrum and permutation across parameter choices; only one seeded realization. The finite permutation is a flux-unitary nonlocal control; no physical device or infinite-system limit claimed. Mode cutoff N=12000 each side; mask shifts +/-32; Bessel mass error <1e-14. Separate 128-mode FFT mask propagation on all input basis vectors at 6 parameter sets, 768 basis cases. Max diagonal overlap discrepancy from direct weighted expression 2.92e-16; maximum matrix infinity norm unitary residual 6.08e-15. FFT is a finite periodic truncation, not a converged continuum PDE. No CI or laboratory execution.

Representative a=2,k=1, b=.01 -> .000001 real defect:
 circle .3848419067 -> .004593856247;
 cubic power .9098736964 -> .06705301698;
 seeded random .3316604009 -> .003176620121.
Nonlocal permutation at b=.000001 respectively .9902128507, 1.0312622505, .9853636682. Its finite-band result is only a contrast to local mixing, not universal.
For native circle at b=1e-6, (a,k): L/sqrt(b) versus finite sum S/sqrt(pi):
 (.5,.5) .1208015968 vs .1209207281
 (.5,1) .3922140910 vs .3926904463
 (.5,3) 1.124798468 vs 1.129078813
 (2,.5) 1.555414829 vs 1.557321495
 (2,1) 4.593856247 vs 4.601476437
 (2,3) 12.54749870 vs 12.61588978.
Finite S cutoff is not an interval-certified infinite sum; convergence follows from the proof, not from the six comparisons. The synthetic random level spectrum also yields strong reduction of the defect at smaller b, with no arithmetic input. No independent lab, finite-aperture propagation, or autonomous generation of the phase mask established.

Reproduction (executed local Python; OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.special import jv
from scipy.fft import fft,ifft
rng=np.random.default_rng(20261203)
ks=[.5,1.,3.]; bs=[1e-2,1e-3,1e-4,1e-5,1e-6]; N=12000; M=32
n=np.arange(-N,N); x=np.abs(n+.5); idx=(x-.5).astype(int)
random_levels=(.5+np.cumsum(rng.exponential(size=N+M)))**2
perm=rng.permutation(len(n))
def spec(n,case):
    x=np.abs(n+.5)
    if case=='circle': return x*x
    if case=='power': return x**3
    return random_levels[(x-.5).astype(int)]
for a in [.5,2.]:
    shifts=np.arange(-M,M+1); p=jv(shifts,a)**2
    assert abs(p.sum()-1)<1e-14
    for k in ks:
        for case in ['circle','power','random']:
            lam=spec(n,case); d=np.zeros(len(n)); im=np.zeros(len(n))
            for l,pl in zip(shifts,p):
                delta=k*(np.log(lam)-np.log(spec(n+l,case)))
                d+=pl*2*np.sin(delta/2)**2; im+=pl*np.sin(delta)
            for b in bs:
                w=np.exp(-b*lam); w/=w.sum(); loss=w@d; phase=w@im
                rand=w@(2*np.sin(k*(np.log(lam)-np.log(lam[perm]))/2)**2)
                if b in [bs[0],bs[-1]]: print(a,k,case,b,loss,phase,rand)
                if case=='circle' and b==bs[-1]: print('scaled/pred',loss/np.sqrt(b),d.sum()/np.sqrt(np.pi))
L=128; n=np.arange(-L//2,L//2); lam=(n+.5)**2; th=2*np.pi*np.arange(L)/L
I=np.eye(L,dtype=complex); maxerr=0.; maxflux=0.
for a in [.5,2.]:
    U=fft(np.exp(1j*a*np.cos(th))[:,None]*ifft(I,axis=0),axis=0)
    for k in ks:
        D=np.exp(-1j*k*np.log(lam)); W=D.conj()[:,None]*(U.conj().T@(D[:,None]*U))
        pred=(abs(U)**2).T@D*D.conj()
        maxerr=max(maxerr,np.max(abs(np.diag(W)-pred)));maxflux=max(maxflux,np.linalg.norm(W.conj().T@W-I,ord=np.inf))
print('fft checks',maxerr,maxflux);assert maxerr<1e-12 and maxflux<1e-11
~~~

RESUME HERE: P1 OPEN. Manager independently audit positivity, order-interference normalization, asymptotic domination and finite-aperture limitation. Retire fixed local phase-mask/warped-end half-power coherence as standalone arithmetic-selection route; generic spectra reproduce it. If continuing mode conversion, investigate a genuinely autonomous local dynamical geometry with backreaction that creates nonlocal-in-index scattering (not a prescribed permutation), after checking overlap with other lanes. Do not repeat Gibbs visibility scans. No RH proof or new fundamental physical law claimed.
