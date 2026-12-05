# PA94 — fragment size thresholds versus actual free-end wave-energy spectrum
2026-12-05 | Independent Audit | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified ideal rod experiment); P1/G1 OPEN.

Preflight: root AGENTS read; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts; latest Cathedral CI summary f576b7f2 reports PASS for 87785e0, NOT this certificate. BOARD blob 4f694501061a03864ba5fc0dfe5b6f0659567373 (M94), manuscript 0be00fa5, PA93 0c8f2d7444a4a0f481754d349b06f174783a7930 inspected. 
Prior context search recovered M94 summary and no earlier affine-velocity free-end receiver result; historical records and auxiliary notes not exhaustively retrieved. M94 manager assigned intensity/compensation audit, no repeat random fragmentation sweep. This note adds deterministic acoustic energy and spectral readout, not a repeat tagged kinetic simulation. No literature-priority claim. No old queue, registry, gate, workflow or manager board changed.

## M94 independent audit: AGREE within scope

For r=kappa t>0, L>0, Campbell intensity of an interior consecutive pair at a,a+x equals r² exp(-rx) da dx; endpoints contribute 2r exp(-rx) dx; uncut atom probability exp(-rL). Thus C_r(x)=exp(-rx)[2r+r²(L-x)] on (0,L). Size bias is x/L times that count measure. Differentiate exp(-rx)(1+rx-rx²/L): its negative derivative is x C_r(x)/L, with boundary value exp(-rL) at L from below. The strict survival at L itself is zero; manager formula explicitly restricted to 0<x<L. Mean tagged length equals (1/L) E sum ell² = 2(rL-1+exp(-rL))/(r² L), by integrating probability two uniform marks are in same piece, times L. Count and tagged negative moment cutoffs -1 and -2 follow from respective constant and linear densities at zero, for r>0 only. For kinetic model with alpha>0, bounded rate lambda m^alpha<=lambda proves nonexplosion. The compensator of sum of nonnegative increments of m^-alpha is lambda [E V^-alpha-1] dt independently of m, so Tonelli gives exact mean (including infinite expectation when the ratio moment diverges and t>0). Uniform U yields density 2v on (0,1) for V; bounded U symmetric on [.2,.8] gives 2v/.6 there. Discrete equal split logs are imposed by the ratio; continuous split logs have no atoms conditional on at least one split because each finite lineage has an absolutely continuous sum of log ratios even after weighting by waiting-time conditions. These are size laws only. Mass conservation does not prove mechanical energy conservation; M94 explicitly distinguishes them. Original stochastic simulations not independently replayed.

## Independent physical discriminator: conserved pulse after instantaneous stress-free separation

Uniform rod, L length, linear mass density rho, sound speed c>0. Small-amplitude longitudinal displacement u(x,t) with wave energy E=(rho/2) integral [u_t²+c² u_x²] dx. At preparation time set u=0 and u_t=a(x-L/2) with gradient a in inverse time. Independently cut into intervals of lengths ell_i>0, sum ell_i=L. Model ideal instantaneous disconnection of linear elastic links at zero strain, with unchanged displacement and velocity. Wave-field energy before and immediately after is identical since it is the same integral over material; subsequently each interval has traction-free ends and conserves its wave energy. No claim that actual fracture work, heat or microscopic scission is zero: cutting is externally prepared, these degrees of freedom are absent. The affine velocity is an intentionally selected calibrated preparation; small a ensures validity of linearized model over the observation range. The velocity need only be L² for the finite-energy Neumann wave solution, not classically compatible at the cut ends. Time here is ordinary physical time; rate r of prior sample preparation is separate.

Within fragment length ell and midpoint b relative to original center, let y in [0,ell]. Initial velocity is a b+a(y-ell/2). The Neumann frequencies are omega_n=n pi c/ell, n>=1, and the constant mode is rigid translation. Orthogonality gives
v_0=a b;
v_n=2a ell[(-1)^n-1]/(n pi)^2;
E_n=rho ell v_n²/4=4 rho a² ell³/(pi n)^4 for odd n, zero for even n.
For t>0, displacement mode v_n sin(omega_n t)/omega_n, so kinetic plus elastic mode energy is E_n exactly. Translation E_cm=rho a² ell b²/2. Sum odd n^-4=pi^4/96 or direct subtraction of mean velocity yields internal vibration E_int=rho a² ell³/24. Overall energy E0=rho a² L³/24 equals sum E_cm+E_int, pathwise. Hence the measured fraction in internal oscillations is exactly F=sum (ell_i/L)^3. Equal m fragments give F=m^-2; positive normalized power-law or arbitrary random lengths give different F. Uniform velocity preparation gives no internal vibration on ANY partition. Geometry alone does not determine spectral weights. The remaining energy is rigid fragment recoil, not dissipated energy.

For M94 independent Poisson cuts of intensity r, expected F exactly
Fbar(R)=6[R-2+(R+2)exp(-R)]/R³, R=rL,
continuously extended to 1 at R=0.
Proof: sum ell³ = 6 integral over x<y within same fragment of (y-x) dx dy. For given separation d, P(no cut)=exp(-rd). Thus expected sum ell³=6 integral_0^L (L-d)d exp(-rd) dd. Equivalently integrate ell³ against M94 count measure including uncut atom. At large R, Fbar~6/R². This is a physical energy partition exponent with an exact conservation ledger, not a fundamental critical exponent; rate of fragmentation is prescribed and wave preparation selects cubic size weighting.

## Actual temporal spectral measure, not a log-size proxy

For each fixed finite partition, the free wave energy spectral measure over positive angular frequencies is pure point, with atoms E_n at n pi c/ell_i. This is the spectral measure of wave energy, not the Fourier amplitude of a particular detector; individual detector sensitivities are additional. The zero-frequency center-of-mass kinetic energy is separately accounted for. Under independent Poisson partitions, the expected positive-frequency measure comprises (i) atoms of weight exp(-R) times the uncut-rod odd-mode energies, (ii) continuous density
S_r(omega) = 4 rho a² c^4 omega^(-5) sum_{n odd>=1, n pi c<omega L} C_r(n pi c/omega).
Proof: push forward C_r(ell) d ell by omega=n pi c/ell, Jacobian n pi c/omega²; ell³/n⁴ cancels n from Jacobian exactly. S has units energy per angular frequency. It vanishes below pi c/L and is positive above that edge for r>0; no prime labels or zeta amplitudes enter. At each fixed r>0,
lim_{omega->infinity} omega^4 S_r(omega) = (2 rho a² c³/pi)(1+R-exp(-R)).
Odd-mode Riemann sum spacing 2 pi c/omega proves the limit using integral C_r=1+R-exp(-R). This is the continuous ensemble component only, not a pointwise limit of a single specimen's delta lines or of the uncut atom component. A single random specimen still has discrete normal modes, but generic inter-fragment length ratios are irrational almost surely conditional on a positive finite count of cuts (joint spacings density on simplex), so no common harmonic base is forced. The high-frequency exponent derives from the chosen affine pulse and free boundary conditions, not from arithmetic. The energy-weighted positive-frequency moment of order q>=0 is finite for q<3 and divergent for q>=3 in this ideal continuum model even on ONE finite rod: odd n series behaves as sum n^(q-4); for q<3 the remaining factor sum ell^(3-q) is finite and its Poisson expectation is finite (bounded by count times max(1,L^(3-q))). This is distinct from M94's count and tagged size exponents. Finite microscopic cutoff and finite bandwidth round all high-frequency divergences. Neither ensemble continuity nor the absence of a common harmonic base rules out all possible arithmetic correlations.

Experimental control: prepare independent samples at independently measured cut intensity (or equal/power-law prescribed segment lengths), inject the same calibrated affine velocity at negligible initial strain, measure length, c, translation and modal vibration energy by spatially resolved velocimetry and strain, compare F and density above; uniform velocity control predicts zero internal energy. Distinguish irreversible fragmentation work from the ideal post-cut acoustic energy ledger. Do not interpret Fbar(R)=1/2 at some rate as a universal critical line, or log size as actual logarithmic time. Next manager discriminator: let scission arise dynamically from local stress and carry its reciprocal energy cost; preserve receiver energy/geometry/recoil/heat ledger and test against the exact prepared baseline above. No autonomous microscopic scission, logarithmic temporal spectrum, or RH-specific law has been established.

## Executed local certificate
Container command OPENBLAS_NUM_THREADS=1 python /tmp/pa94.py, exit 0. 32 partitions (equal, three power-law and four random profiles at each of four fragment counts), 288 exact finite-mode wave snapshots using independent physical-space Gauss quadrature, 45 continuous spectrum band-integral comparisons (five cut intensities, three speeds, three bands), 15 high-frequency Riemann sum checks. No duplicate random Poisson kinetic simulation. All programmed assertions passed.
Maximum absolute errors in normalized units: mode projection 6.62612628e-15; full kinetic/translation/internal energy ledger 1.87350135e-16; finite-mode physical-space energy at propagated snapshots 1.35308431e-16; expected internal energy fraction versus pair and count quadrature 5.32907052e-15; spectral band transform 6.93889390e-18. At R=.5,1,4,16,64 respectively, Fbar=.7836791655160108,.6218299410859618,.19780254687491294,.020507815467236054,.0014190673828125. Tail bound checked for truncated odd modes; high-frequency density relative discrepancy guard 2e-5; no interval-certified numerics, independent CI replay or laboratory result. All lengths, controls and initial profile selected by investigator. Exact formulas, not finite tests, justify asymptotics.

~~~python
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(941206)
q,w=leggauss(160); y=(q+1)/2; w=w/2
n=np.arange(1,32); odd=np.arange(1,256,2)
err=np.zeros(5); cases=0
for m in [2,4,8,16]:
    profiles=[np.full(m,1/m)]
    for p in [.5,1.,2.]:
        l=np.arange(1,m+1,dtype=float)**(-p); profiles.append(l/l.sum())
    for j in range(4):
        l=rng.exponential(size=m); profiles.append(l/l.sum())
    for l in profiles:
        start=np.r_[0,np.cumsum(l)[:-1]]
        mid=start+l/2-.5
        v=mid[:,None]+l[:,None]*(y-.5)
        vn=2*((v*w)@np.cos(np.pi*y[:,None]*n))
        expected=-4*l[:,None]*(n%2)/(np.pi*n)**2
        err[0]=max(err[0],np.max(abs(vn-expected)))
        e0=.5*np.sum(l*((v*v)@w))
        ecom=.5*np.sum(l*mid**2)
        en=4*l[:,None]**3/(np.pi*odd)**4
        eint=np.sum(l**3)/24
        tail=eint-en.sum()
        assert -1e-14<=tail<=4*np.sum(l**3)/(np.pi**4*3*255**3)+1e-14
        err[1]=max(err[1],abs(e0-ecom-eint),abs(e0-1/24))
        mode_energy=.25*np.sum(l[:,None]*vn**2)
        for c in [.7,1.3,2.1]:
            om=c*np.pi*n/l[:,None]
            for t in [.13,.71,2.]:
                vel=mid[:,None]+(vn*np.cos(om*t))@np.cos(np.pi*n[:,None]*y)
                cx=-((vn*np.sin(om*t))@np.sin(np.pi*n[:,None]*y))
                E=.5*np.sum(l*((vel**2+cx**2)@w))
                err[2]=max(err[2],abs(E-ecom-mode_energy))
                cases+=1
for r in [.5,1.,4.,16.,64.]:
    C=lambda x: np.exp(-r*x)*(2*r+r*r*(1-x))
    P=np.exp(-r)
    I=quad(lambda x:x**3*C(x),0,1,epsabs=1e-13)[0]+P
    closed=6*(r-2+(r+2)*P)/r**3
    pair=6*quad(lambda x:x*(1-x)*np.exp(-r*x),0,1,epsabs=1e-13)[0]
    err[3]=max(err[3],abs(I-closed),abs(pair-closed))
    for c in [.7,1.3,2.1]:
        for lo,hi in [(1.1,3.4),(4.1,9.6),(13.2,23.3)]:
            lo*=np.pi*c; hi*=np.pi*c
            ns=np.arange(1,int(hi/(np.pi*c))+1,2)
            def density(om):
                x=ns*np.pi*c/om; x=x[x<1]
                return 4*c**4/om**5*np.sum(C(x))
            points=[k*np.pi*c for k in ns if lo<k*np.pi*c<hi]
            f1=quad(density,lo,hi,points=points,epsabs=1e-13)[0]
            f2=sum(4/(np.pi*k)**4*quad(lambda x:x**3*C(x),k*np.pi*c/hi,min(1,k*np.pi*c/lo),epsabs=1e-13)[0] for k in ns)
            err[4]=max(err[4],abs(f1-f2))
        om=100000.3*np.pi*c; ns=np.arange(1,int(om/(np.pi*c))+1,2)
        d=4*c**4/om**5*np.sum(C(ns*np.pi*c/om))
        limit=2*c**3/np.pi*(1+r-P)
        assert abs(d*om**4/limit-1)<2e-5
    print('rate',r,'expected internal fraction',I,'asymptotic ratio',I*r*r/6)
assert np.max(abs(2*(w@np.cos(np.pi*y[:,None]*n))))<1e-12
assert np.max(err)<1e-11
print('profiles',32,'wave snapshots',cases,'rate-speed-band checks',45,'errors',err)
~~~

Manager handoff: accept M94 scoped mass model; PA94 supplies a distinct wave-energy receiver with exact readout, no broad RH conclusion. No notification recommended. RESUME HERE: use the above no-loss post-cut experiment as baseline against an independently stress-driven, energy-accounted scission process; do not repeat random size statistics.
