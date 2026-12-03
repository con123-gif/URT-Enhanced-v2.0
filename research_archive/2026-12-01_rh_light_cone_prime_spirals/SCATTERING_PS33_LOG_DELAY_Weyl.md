# PS33 — logarithmic reflection delays without arithmetic: transverse-mode Gibbs preparation and Weyl control
2026-12-03. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (analytic warped-end result); P1 OPEN. Manager audit requested. No user notification: standard spectral ingredients; no autonomous arithmetic emergence.

Continuity: read root AGENTS, CONTINUITY_PROTOCOL, BOARD through M39, SCATTERING.md PS7 and PS32_RAY_FLUX_COMPOSITION (commit ead362e574281d59cbd93925315f7bf6b150efdb). PS32 establishes continuant correction to ray-label multiplication, not coherent wave phases. PS26 previously calibrated gamma phase (conversation summary; raw note not reread). This study is a different observable: distribution of independently prepared transverse channels' relative delays, rather than another gamma calibration or mechanical rotor. Board retains stale rotor assignment, retired in PS23–24; follow latest physics-first direction and PS32 wave follow-up. Full historical transcripts, unrelated Cathedral queue and all auxiliary reports not retrieved. No changes to other files, gates, schedules or workflows.

## Native wave law
Take the complete warped product with dimensionless metric dr²+exp(-2r)g_Y, r real, compact flat transverse torus Y of dimension d; curvature radius ell, scalar wave speed c. d=1 circle, d=2 flat anisotropic torus. The narrowing end is r→+infty; r→-infty is a flared end, NOT the full modular quotient. Transverse positive Laplacian eigenvalues lambda>0. For field u=e^(dr/2) v(r) phi_lambda(y) exp(-i omega t) the separated positive Laplacian is -v''+[d²/4+lambda exp(2r)]v=omega² v. Dimensionless time ct_phys/ell. The zero transverse mode is excluded at preparation and does not reflect on this ideal end. k=sqrt(omega²-d²/4)>0. No arithmetic, primes, zeta amplitudes or golden parameters in the generator. Scalar wave energy and flux are conserved by the static positive Laplacian. The continuum threshold d²/4 is not a resonance decay theorem.

Decaying solution K_(ik)(sqrt(lambda) exp r). From its small-argument expansion (DLMF 10.30.2, 10.27.4; https://dlmf.nist.gov/10.27), incoming exp(+ikr) and outgoing exp(-ikr) give
 S_lambda(k)=Gamma(ik)/Gamma(-ik) * (sqrt(lambda)/2)^(-2ik).
It has unit modulus at real k, by gamma conjugation, independent of lambda. Calibrate with lambda=1 (or remove a common analytically known phase): S_lambda/S_1=lambda^(-ik). Relative phase slope wrt k is -log lambda exactly, so the relative physical group delay wrt omega_phys is -(ell/c)(omega/k) log lambda. Negative relative delay is referenced to a slower reference channel, not negative flight time. The reference plane is a common asymptotic flared-end phase convention; finite entrance requires additional calibration. This logarithmic delay is produced by geometric translation of the potential, not arithmetic composition.

## Falsifiable observable with independently specified preparation
Prepare flux-normalized incoming modes with diagonal probabilities w_j=exp(-b lambda_j)/Z_b for positive lambda_j, same k, b>0. This is a specified transverse Gibbs sampler (dimensionless b), NOT equilibrium of the total fixed-frequency wave; the latter would not enforce these weights. The experiment requires mode-resolved source and receiver, or an interferometer comparing each channel with calibrated reference. Trace of relative reflection operator against this mixture is measurable by summing calibrated complex visibilities (not by summing unreferenced orthogonal modes). Independently determine b and the transverse geometry. Define Y_b=b lambda, U_b=-log Y_b, centered delay in units ell omega/(c k) after subtracting log b. Centered complex visibility
 C_b(k)=sum_j w_j exp(ik U_b)=b^(-ik) sum_j w_j S_j(k)/S_1(k).
All output reflected energy remains one. Loss of visibility is averaging across orthogonal channels, not dissipation.

If N(L)~A L^a, a=d/2>0 (Weyl law), then Y_b converges in distribution as b→0 to Gamma(a,scale 1). Proof: scaled counting measures b^a dN(y/b) converge vaguely on y>0 to A a y^(a-1)dy, by convergence of cumulative counts. N(L)<=C(1+L^a) gives uniformly negligible weighted large-y tails by integration by parts and small-y tails by N(epsilon/b). Weight by exp(-y), normalize by limiting A Gamma(a+1), then apply bounded test exp(-ik log y) away from zero and control omitted small-y mass. Thus
 C_b(k) → Gamma(a-ik)/Gamma(a), and density of U = exp(-a U-exp(-U))/Gamma(a).
The limit is never zero at real k. Delay tail P(U>u)~exp(-a u)/Gamma(a+1), exponent a=d/2 (dimension, not a prime critical line). Positive exponential moments of U in limiting distribution exist exactly for exponents h<a, by gamma integral. Finite b has a positive first lambda and bounded upper U, so the limiting threshold is not a physical instability. The limiting variance is trigamma(a): pi²/2 for d=1, pi²/6 for d=2. The finite-model positive energy and continuum threshold remain separate from the delay moment threshold. Same conclusion holds for any positive power-law spectrum with N(L)~A L^a, including seeded random cumulative exponential spacings transformed by exponent 1/a (asymptotic law follows from strong law). These latter controls are synthetic transverse channels, not purported actual hyperbolic quotient Laplacians. No fitted constants; b, spectral scale, random seed and sampled k are declared model choices. Weyl anchor https://doi.org/10.1007/s10455-023-09922-z (Weyl asymptotic); no novelty claim for Weyl or Bessel expansions.

## Executed local numerical certificate
48 independent radial ODE solves (6 lambda × 4 k × 2 tolerances), plus 24 finite Gibbs spectral ensembles × 5 k and distribution measurements. DOP853 backward from forbidden region with approximate decaying Robin at z=24+4k, common r=-16; finite right-wall and reference-plane truncations not independently refined. Max complex S error 1.78871137e-7 at tolerance 1e-8 and 1.75935498e-10 at 1e-11, flux modulus error 2.22044605e-16 both. Circle degeneracy two cancels; torus both signs counted; random cumulative exponential generated independently, common realization across dimensions, not an ensemble over seeds. Keep b lambda<40; no interval error estimate for finite tails, lattice size checked by bounds. All runs completed exit 0 in local container, no CI.

Target visibility magnitudes at k=.25,.5,1,2,4:
 d=1 .86887267,.63129772,.29371200,.06111360,.00264096
 d=2 .95086156,.82617761,.52156405,.15318962,.00936197.
Max complex visibility error at b=.1,.01,.001,.0001:
 circle .52614726,.16302070,.05008414,.01567340
 d1 power .81658158,.28197768,.08613636,.02670653
 d1 random 1.00424082,.43071913,.13886820,.07339830
 anisotropic torus .09226273,.01106672,.00112160,.00011291
 d2 power .12075612,.01463723,.00141274,.00015548
 d2 random .25836932,.06246599,.02350278,.00825315.
At smallest b, empirical U variance and CDF sup discrepancy from limiting Y gamma:
 circle 4.26763911,.01128342; d1 power 4.00714418,.01918060; d1 random 3.33191519,.05800764;
 torus 1.64037989,.00074318; d2 power 1.63661980,.00016999; d2 random 1.68333805,.00663295.
Limiting variance convergence slower in d1 due low modes; finite sample not asymptotic proof. No time-domain pulse or lab measurement, no full modular quotient and no autonomous selection of geometry or Gibbs input.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import loggamma
from scipy.integrate import solve_ivp
from scipy.stats import gamma

def refl(lam,k,tol):
    lo=-16.; zhi=24+4*k; hi=np.log(zhi/np.sqrt(lam))
    def f(r,v):return [v[1],(lam*np.exp(2*r)-k*k)*v[0]]
    sol=solve_ivp(f,(hi,lo),[1.,-zhi-.5],method='DOP853',rtol=tol,atol=tol*.01)
    assert sol.success
    u,v=sol.y[:,-1];s=np.exp(2j*k*lo)*(1j*k*u-v)/(1j*k*u+v)
    exact=np.exp(loggamma(1j*k)-loggamma(-1j*k)-2j*k*np.log(np.sqrt(lam)/2))
    return abs(s-exact),abs(abs(s)-1)
for tol in [1e-8,1e-11]:
    a=np.array([refl(l,k,tol) for l in [1.,2.,9.,47.,997.,1e4] for k in [.3,1.,3.,7.]])
    print('radial',tol,a.max(axis=0),flush=True)
    assert a[:,0].max()<2e-7
rng=np.random.default_rng(20261203)
ks=np.array([.25,.5,1.,2.,4.]); bs=[.1,.01,.001,.0001]
n=np.arange(1.,500001.); r=np.cumsum(rng.exponential(size=n.size))
q=np.arange(-700,701); L=(q[:,None]**2+np.sqrt(2)*q[None,:]**2).ravel();L=L[L>0]
for d,cases in [(1,{'circle':n[:2000]**2,'power':(1.7*n[:2000])**2,'random':r[:2000]**2}),(2,{'torus':L,'power':1.7*n,'random':r})]:
    a=d/2;target=np.exp(loggamma(a-1j*ks)-loggamma(a+0j))
    print('d target',d,abs(target),flush=True)
    for name,lam in cases.items():
        for b in bs:
            y=b*lam;y=y[y<40];w=np.exp(-y);w/=w.sum(); t=-np.log(y)
            c=np.array([np.dot(w,np.exp(1j*k*t)) for k in ks]); mean=np.dot(w,t);var=np.dot(w,(t-mean)**2)
            ix=np.argsort(y);cdf=np.cumsum(w[ix]);g=gamma.cdf(y[ix],a=a);D=max(np.max(abs(cdf-g)),np.max(abs(cdf-w[ix]-g)))
            print(d,name,b,len(y),np.max(abs(c-target)),mean,var,D,flush=True)
~~~

RESUME HERE: P1 OPEN. Manager audit phase and delay units, Weyl limit and preparation caveat. Half-exponent delay threshold occurs without prime selection, and shifts with transverse dimension. Do not promote ordinary logarithmic delay or gamma visibility to arithmetic-specific physics. Next ask whether independently generated mode conversion can produce multiplicative correlations not reducible to transverse density; if no concrete physical mechanism, retire this warped-end model rather than another Gibbs scan. No change to schedules or prior files.
