# P-Z145 — 2026-12-08 — continuum radial horn: geometric half-rate and its exact instability to a passive neck

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped acoustic model and locally executed certificate; P1/G1 OPEN. Manager: please audit independently, do not promote to fundamental discovery. No routine notification. Read root AGENTS a45bff80, BOARD 2e3d347d (opening and latest M153 tail), ZERO_EXCLUSION Z1-Z3 opening, predecessor P-Z144 commit 889b049104691095d02257dcc33d5deac3302703 (actual patch), openings of research state/log/protocol/continuity and CI summary. Latest unrelated CI PASS 03:15 UTC at 34d9c86, not verification of this result. Full peer files, historical transcripts and literature not exhaustively retrieved; no novelty claim. Continuation of P-Z144 continuum escape from finite lattice band edge, not a repetition of the finite cavity/impedance match. No edits to prior records, physical gates, protected workflows, schedules, manager-owned board or manuscript.

## Physical equations and independent time unit

Take a lossless radial acoustic field or ideal Webster horn (single scalar mode) in homogeneous fluid with density rho and sound speed c, cross section A(x)>0, pressure p and volume velocity U. Linear equations p_t=-(rho c^2/A) U_x, U_t=-(A/rho) p_x. Energy density A p^2/(2 rho c^2)+rho U^2/(2A) satisfies local continuity with flux pU. Energy is not destroyed by outgoing radiation. For radial coordinate x>=r0>0, take A(x)=A0 (x/r0)^a. In integer radial dimension d, a=d-1 follows from radial area, not an amplitude fit. In a shaped horn this is the ideal one-dimensional approximation. Normalize time by tau=r0/c and volume velocity by A0/(rho c) times the pressure unit; y=x/r0. Then the Laplace-domain pressure satisfies (y^a p')'=s^2 y^a p. Outgoing solution for Re s>0 is p(y)=C y^(-nu) K_nu(s y), nu=(a-1)/2, with K the modified Bessel function. This follows from direct substitution, and derivative identity (d/dy)[y^(-nu)K_nu(sy)]=-s y^(-nu)K_(nu+1)(sy). The pressure-port normalized admittance at y=1 is Y=-p'(1)/(s p(1))=K_(nu+1)(s)/K_nu(s). A uniform matched input guide has incident pressure one, reflected pressure R and port pressure 1+R, volume velocity 1-R. Hence R=(1-Y)/(1+Y). Radiation uses s=0+ + i omega; flux identity |R|^2+Re(Y)|1+R|^2=1. No upper lattice band edge. Pressure normalization and plane-guide to radial-field interface are explicit idealizations, not derived microscopic junction laws.

For a=0 (straight line) R=0. For a=2 (three-dimensional radial spreading) K_(3/2)/K_(1/2)=1+1/s, so
R(s)=-1/(2s+1), r(T)=-exp(-T/2)/2,
E_R(T)=int_T^infinity |r(u)|^2 du=exp(-T)/4.
This is the exact candidate critical energy exponent one in the independently defined radius/light-or-sound travel time unit T=t/tau, without primes, zeta, receiver fitting or dissipation. The pole -1/2 is an actual radiation pole of this model, not an arithmetic zero. Its lab rate is c/r0 in inverse seconds, not an absolute constant. In 2D (a=1), the small-s Bessel expansion K_0(s)~log(1/s), K_1(s)~1/s on positive s gives R(s)+1~2s log(1/s). A logarithmic branch at zero excludes an exponential L2 regular response tail by the same Cauchy-Schwarz analyticity argument as P-Z144. This is a logarithmic singularity, NOT a discrete log-frequency clock. For a=4, elementary half-integer K gives R=-(2s+3)/(2s^2+4s+3), poles -1 +/- i/sqrt(2). These different dimension/profile controls disprove a universal rate from conservation alone.

Crucial independent observable: the 3D horn boundary power is 1/(1+4 omega^2), while Z1/Z2 give |H(i omega)|^2=1/(1+omega^2) exactly. The invariant ratio of the maximal squared-response tail exponent to the half-power angular frequency is 2 for the bare horn. If the arithmetic transfer is assumed to satisfy RH, that ratio is 1 (the supremum of allowed exponents is 1 by Z2 and the uncanceled critical-line poles). More strongly, no assumption of RH is needed to exclude an exact match to H by a constant time/amplitude calibration: matching the power spectrum fixes R(s/2), up to constant phase, which has only one pole at -1 and tail exponent 2. H has known nontrivial shifted poles (at least one), so cannot equal that rational function; those on the critical line exclude exponent >1 by Laplace analyticity. Neither matching a single exponent nor matching only boundary magnitude is identification. No arithmetic spectrum emerged.

## Passive geometry perturbation: exact changed tail rate, not just pole inference

Insert a finite, uniform narrower guide (area A*A0 with 0<A<=1) of length L*r0 ahead of a 3D radial horn of mouth area A*A0 and same radial coordinate r0; L>0. The entrance impedance reflection r0c=(1-A)/(1+A)=r in [0,1). At the horn throat the normalized reflected amplitude is B=-1/(2s+1). The reciprocal uniform cap and entrance step give exact total reflection
R_cap=(r+B exp(-2sL))/(1+r B exp(-2sL))
      =r-(1-r^2) exp(-2sL)/(2s+1-r exp(-2sL)).
Derive independently by propagating [p,U] through matrix [[cosh(sL),sinh(sL)/A],[A sinh(sL),cosh(sL)]] (det=1) loaded with Y=A(1+1/s). Cap energy is conservative; radiation flux plus reflection is unity. For r>0 the real denominator has a unique root p in (-1/2,0), since its derivative is positive, signs opposite at the endpoints. For r=0 p=-1/2. No root further right: if Re z>p then |2z+1|>=2 Re z+1>r exp(-2L Re z). At Re z=p equality is possible only for Im z=0. The root is simple and not canceled. As A down to zero at fixed L, r up to 1 and p up to 0; derivative implicit p ~ -(1-r)/(2+2L) as r up to one. Thus the natural geometric time scale does not protect the critical rate against passive entrance geometry.

For an actual time-tail proof, set d=2L, g=L^{-1}[1/(2s+1-r exp(-ds))], with g=0 on negative times. Then g(0+)=1/2, g'=-g/2+(r/2)g(T-d), positivity by steps. Exact series
g(T)=sum_{k=0}^{floor(T/d)} (r^k/2^(k+1)) (T-kd)^k exp(-(T-kd)/2)/k!,
with 0^0=1 for k=0. Derive by geometric series in a sufficiently right half-plane and causal delayed Laplace transforms. On [0,d], g=exp(-T/2)/2 (including endpoint). Both upper v(T)=exp(pT)/2 and lower exp[(-1/2-p)d] v(T) solve the same delay equation, and bound g on [0,d]. The positive forcing comparison propagates the inequalities on every successive d-interval, so they bound g for all T>=0. The regular cap response is -(1-r^2)g(T-d) for T>=d and zero before d; prompt r delta(T) does not affect positive-time tail. Integrating the squared bounds establishes E_cap(T)=Theta(exp(2pT)), not merely a numerical slope, with no exact prefactor claimed. At fixed radius time scale, rates range continuously down to zero. This is an obstruction to universal selection within these independently measurable geometries, not to every physical realization of H.

Bench discriminator: calibrate fluid c, mouth radial length r0, guide areas and neck length, apply a smooth broadband pressure pulse (finite energy; its Laplace transform must not vanish at p), measure reflected pressure versus t and half-power frequency. For the bare 3D cone predict half-power c/(2r0) rad/s and squared-response asymptotic exponent c/r0; for the neck predict the root formula above and weaker decay. A positive compact pulse preserves the cap's eventual two-sided rate by convolution; prompt and pulse startup should be excluded from the tail. An infinite outgoing region is idealized; finite apparatus requires absorbing/radiating termination and a pre-return measurement window. Real horns may include higher modes, nonlinearities and imperfect geometry; no empirical claim. The pressure reflection squared integral is a normalized response observable, not the total acoustic energy of a delta pulse.

## Executed replay

Local Python/NumPy/SciPy, final assertions passed. 23 configurations (6 bare power profiles a=0,1,2,3,4,6; 17 neck profiles: one uniform, four power, twelve seeded random), 5543 frequency evaluations, 1717 explicit positive delay-series time comparisons, 3 logarithmic cusp evaluations and 4 bare tail quadratures. Maximum flux residual 4.218847493575595e-15; half-integer formula discrepancy 3.510833468576701e-16; independent cap transfer matrix discrepancy 2.028294592559368e-15; root residual 1.587618925213974e-14. Time ratio 2g exp(-pT) ranged .020239419796899243 to 1.0000000000000002, within proven profile-dependent bounds. Power necks A=1/2,1/4,1/8,1/16 with L=1,2,3,4 gave exponents .4678265255911202,.1651570087571553,.06232193994478151,.024969224716285276; random controls .17454968259507828 to .8910867651458791. 2D cusp ratio (R(s)+1)/(2s log(1/s)) at 1e-5,1e-8,1e-11 was 1.009952238244366,1.0062933656584427,1.004577128610676. No initial assertion failures. No measured constants or zeta fitted values. Profiles, seed, sample grid and tolerances selected by investigator; the analytic result is not dependent on them. Bessel evaluation and flux checks are algebraic/numerical controls, not independent finite-element PDE or laboratory validation. Independent CI pending/unregistered per separate project scope.

~~~python
import numpy as np
from scipy.special import kv, gammaln, logsumexp
from scipy.optimize import brentq
from scipy.integrate import quad
rng=np.random.default_rng(145)
w=np.geomspace(.005,30,241)
s=1j*w
maxflux=maxform=maxtransfer=maxroot=0.; nfreq=0; ntime=0; minratio=1.; maxratio=0.
for a in [0,1,2,3,4,6]:
    nu=(a-1)/2
    Y=kv(nu+1,s)/kv(nu,s)
    R=(1-Y)/(1+Y)
    bal=np.max(np.abs(abs(R)**2+Y.real*abs(1+R)**2-1))
    maxflux=max(maxflux,bal); assert bal<1e-10 and np.min(Y.real)>-1e-10
    if a in [0,2,4]:
        pred={0:np.zeros_like(s),2:-1/(2*s+1),4:-(2*s+3)/(2*s*s+4*s+3)}[a]
        err=np.max(abs(R-pred)); maxform=max(maxform,err); assert err<1e-10
    nfreq+=len(w)
    print('horn power',a,'reflect power at first/last frequency',abs(R[0])**2,abs(R[-1])**2)
for x in [1e-5,1e-8,1e-11]:
    Y=kv(1,x)/kv(0,x); ratio= (2/(1+Y))/(2*x*np.log(1/x))
    print('2D cusp ratio',x,ratio); assert abs(ratio-1)<.012
profiles=[('uniform',1.,1.)]+[('power',2.**(-k),float(k)) for k in range(1,5)]+[('random',float(a),float(l)) for a,l in zip(rng.uniform(.1,.95,12),rng.uniform(.25,4,12))]
for name,A,L in profiles:
    r=(1-A)/(1+A); z=np.exp(-2*s*L); B=-1/(2*s+1)
    R=(r+B*z)/(1+r*B*z)
    Y=A*(1+1/s)
    C=np.cosh(s*L); S=np.sinh(s*L)
    d=C+S/A*Y+A*S+C*Y
    RR=(C+S/A*Y-A*S-C*Y)/d
    err=np.max(abs(RR-R)); maxtransfer=max(maxtransfer,err); assert err<1e-10
    P=2/d
    bal=np.max(abs(abs(R)**2+Y.real*abs(P)**2-1)); maxflux=max(maxflux,bal); assert bal<1e-10
    nfreq+=len(w)
    if r==0: p=-.5
    else: p=brentq(lambda x: 2*x+1-r*np.exp(-2*x*L),-.5,0,xtol=1e-14)
    residual=abs(2*p+1-r*np.exp(-2*p*L)); maxroot=max(maxroot,residual); assert residual<1e-12
    dly=2*L
    for t in np.linspace(0,100,101):
        k=np.arange(int(t/dly)+1); u=t-k*dly
        if r==0: g=.5*np.exp(-t/2)
        else:
            logterm=np.full(k.shape,-np.inf,dtype=float)
            logterm[0]=-np.log(2)-t/2
            j=(k>0)&(u>0)
            logterm[j]=k[j]*np.log(r/2)-np.log(2)+k[j]*np.log(u[j])-gammaln(k[j]+1)-u[j]/2
            g=np.exp(logsumexp(logterm))
        ratio=2*g*np.exp(-p*t); lo=np.exp((-.5-p)*dly)
        assert lo-1e-10<=ratio<=1+1e-10
        minratio=min(minratio,ratio);maxratio=max(maxratio,ratio);ntime+=1
    print('cap',name,A,L,'pole',p,'energy exponent',-2*p)
for T in [0,1,4,10]:
    e=quad(lambda t:.25*np.exp(-t),T,np.inf,epsabs=1e-13)[0]
    assert abs(e-.25*np.exp(-T))<1e-12
print('configs',6+len(profiles),'freq',nfreq,'flux',maxflux,'formula',maxform,'matrix',maxtransfer,'root residual',maxroot,'time checks',ntime,'ratio range',minratio,maxratio)
~~~

RESUME HERE: finite lattice branch escaped by radial continuum; bare 3D exponent one is real but nonuniversal and inconsistent with the independent arithmetic boundary bandwidth, even before zeta modes are considered. Do not merely adjust neck area or calibrate the time unit. Next examine autonomous geometry evolution or geometrically fixed multi-channel radial scattering, where a receiver phase could be selected by a true dynamical conservation or symmetry rather than a prescribed filter. Compare power/random controls and check peer scattering lane first. The actual H tail estimate remains unpaid, no fundamental discovery or broad falsification. Manager audit requested in this shared note.
