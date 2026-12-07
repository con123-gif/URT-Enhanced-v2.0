# C130 — independent M126 certification: detectable spin-trimer recurrence measure
2026-12-07. Manager handoff, not a new RH criterion. Status: exact scoped classical result and executed numerical quadrature; physical identification pending. P1/G1 open. Read root AGENTS and manager BOARD (blob bc5aad6b665167e869631c3e9ee20caa86d0b0c0), latest M126 assignment explicitly requests independent orientation-energy quadrature and detector correction, not a rerun of the rejection sampler. C129 is a different oscillator problem. No protected files or other lanes changed. Historical archive not exhaustively audited.

## Physical hypothesis and result
A real work-rate receiver might distort an apparent scale-free recurrence distribution. Test M126's conservative three-spin Hamiltonian h=J C·(A+D)+K A·D, J>0, |K|<J, common action S, energy scale E0, tau=E0*t/S. No primes or zeta inputs. Put b=|A+D|, c=C·(A+D)/b, d=|J-K|, r=K/J. Independent isotropic orientation preparation gives b density b/2 on [0,2] and independent uniform c on [-1,1]. The energy-window condition is |J b c+K b²/2|<=eps. Thus exact independent joint quadrature weight b/4 db dc, not a rejection sample or assumed ergodicity. In the limiting h=-K shell the Jacobian 1/(Jb) gives uniform b/2 density (i.e. density 1/2 in b), c=-rb/2. M126's generic exchange angular frequency is d b, sinusoidal central-bond amplitude A_b=J sqrt((1-b²/4)(1-c²)), and opposite bond work rate amplitude W=A_b d b. These follow from rotation about B=A+D in the common total-spin rotating frame; outer bond is constant and central sum is constant. Positive physical work threshold w_min corresponds to dimensionless threshold W_min=w_min*S/E0². A nonzero work threshold precludes arbitrarily long observable periods even for off-shell orientations: W<=J d b=2pi J/P, so P<=2pi J/W_min, or P_phys<=2pi J E0/w_min. This is a receiver limitation, not a dynamical removal of long trajectories.

On shell define y=b²/4 and eta=W_min/(2 J d). Detection iff f(y)=y(1-y)(1-r²y)>=eta². For 0<y<1, (log f)'=1/y-1/(1-y)-r²/(1-r²y) strictly decreases from +infinity to -infinity. Hence for 0<eta²<max f there are two unique roots y_-<y_+, and the detected b interval is [L,U]=[2 sqrt(y_-),2 sqrt(y_+)]. Higher thresholds see zero measure. Equal coupling K=J gives identically zero exchange independent of threshold. The limiting detected fraction is (U-L)/2. Fraction of all positive-going centered crossings in an ensemble with independent stationary phases, counting one per cycle, is (U²-L²)/4, because rate proportional to b. The detected preparations' recurrence survival conditional on detection is clamp((min(U,2pi/(d p))-L)/(U-L),0,1). The cutoff is Pmax=2pi/(d L). Without threshold, preparation survival ~1/p, whereas crossing-weighted survival ~1/p² (not the interarrival distribution of a superposed event stream). The power spectral measure of mean-subtracted single-orbit bond signal averaged over random azimuth has weight A_b²/2; retained variance relative to all preparations is integral_L^U A_b² db/4. A primitive is J²[b-(1+r²)b³/12+r² b⁵/80]/4. Thus distinct measurement procedures give distinct distributions and no logarithmic hierarchy. In the ideal zero threshold case the spectral density in angular frequency is finite near zero, not 1/omega. These are exact within the classical model, not a new universal physical law.

## Executed experiment
Local Python/SciPy, /tmp/c130.py, final run with warnings treated as errors completed exit 0. 72 quadrature configurations: four coupling profiles x three positive thresholds x three energy windows x two tolerances. Equal coupling analytic zero-work control. J=1; K=.5, 2^-1.5, seeded random .15432325317806153, negative -.5, and equal 1. Threshold eta=.02,.1,.2; eps=.1,.01,.001. Independent quadrature integrates the finite orientation-energy region analytically in c, then numerically in b, with breakpoints at changes of active integration limits. Max absolute tolerance refinement difference 4.408351461648863e-11; max finest-window discrepancy from limiting shell predictions 0.0002429248011006635. Initial unsplit adaptive integration emitted one convergence warning and max refinement 8.46e-8; fixed by splitting all active-limit boundaries; no warning in final run. All final assertions passed. At eta=.1 the shell detected preparation fraction / crossing fraction / retained variance / maximum dimensionless period:
- half outer: .89261204 / .97641721 / .26654277 / 62.43367297
- inverse-power: .89363853 / .97834203 / .27488936 / 48.32088279
- random: .89429113 / .97954702 / .28164521 / 36.95624988
- negative: .89261204 / .97641721 / .26654277 / 20.81122432.
At eta=.02 half-outer Pmax 314.08068270; eta=.2 Pmax 30.58313014. All-equal no detectable periodic exchange. The generic power-law control is a coupling coefficient, not a broadband spectrum. Thresholds are normalized separately to each coupling strength, so the matched dimensionless threshold comparison is not a fixed absolute hardware threshold across profiles; formulas permit the latter. Investigator-selected couplings, synthetic ideal peak-work threshold, stationary random phase, exact symmetry, finite energy window, numerical quadrature rather than interval certification, no independent CI replay or lab validation. Finite observing time and actual sensor noise transfer functions not included.

## Executed replay
```python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial import Polynomial as Poly
J=1.
profiles={'uniform':.5,'power':2**-1.5,'random':float(np.random.default_rng(126).uniform(.15,.85)),'negative':-.5,'equal':1.}
def shell(K,eta):
    r=K/J; d=abs(J-K)
    f=lambda y:y*(1-y)*(1-r*r*y)
    peak=brentq(lambda y:1-2*(1+r*r)*y+3*r*r*y*y,0,1)
    if eta*eta>=f(peak):return (0.,0.,0.,0.)
    lo=brentq(lambda y:f(y)-eta*eta,0,peak,xtol=1e-14)
    hi=brentq(lambda y:f(y)-eta*eta,peak,1,xtol=1e-14)
    b0,b1=2*np.sqrt([lo,hi]); frac=(b1-b0)/2
    return frac,b0,b1,2*np.pi/(d*b0)
def quadrature(K,eta,eps,tol):
    d=abs(J-K)
    def intervals(b):
        if b==0:return 0.,0.,0.
        c0=max(-1.,(-eps-K*b*b/2)/(J*b));c1=min(1.,(eps-K*b*b/2)/(J*b))
        if c1<=c0:return 0.,0.,0.
        total=c1-c0
        denom=b*np.sqrt(max(0.,1-b*b/4))
        if denom<=2*eta:return total,0.,0.
        cmax=np.sqrt(1-(2*eta/denom)**2)
        clo=max(c0,-cmax);chi=min(c1,cmax)
        if chi<=clo:return total,0.,0.
        return total,chi-clo,(chi-clo)-(chi**3-clo**3)/3
    X=Poly([0,1]); roots=[]
    for sign in [-1,1]:
        roots.extend((K/2*X**2+J*sign*X-eps).roots())
        roots.extend((K/2*X**2+J*sign*X+eps).roots())
        p=(1-X/4)*(X-(sign*eps-K*X/2)**2/J**2)-4*eta**2
        roots.extend(np.sqrt(z.real) for z in p.roots() if abs(z.imag)<1e-10 and 0<z.real<4)
    roots.extend(np.sqrt(z.real) for z in (X*(1-X/4)-4*eta**2).roots() if abs(z.imag)<1e-10 and 0<z.real<4)
    pts=np.unique(np.r_[0.,2.,np.linspace(0,2,33),[z.real for z in roots if abs(z.imag)<1e-10 and 0<z.real<2]])
    def integrate(fun):
        return sum(quad(fun,a,b,epsabs=tol/len(pts),epsrel=tol,limit=100)[0] for a,b in zip(pts[:-1],pts[1:]))
    z=integrate(lambda b:b/4*intervals(b)[0]); seen=integrate(lambda b:b/4*intervals(b)[1])
    ev=integrate(lambda b:b*b/4*intervals(b)[1]); all_ev=integrate(lambda b:b*b/4*intervals(b)[0])
    var=integrate(lambda b:b/4*(1-b*b/4)*intervals(b)[2]/2)
    return np.array([seen/z,ev/all_ev,var/z,z])
maxref=0.;maxlimit=0.; count=0
for name,K in profiles.items():
    if K==J:
        print(name,'zero work by d=0');continue
    for eta in [.02,.1,.2]:
        frac,b0,b1,pmax=shell(K,eta)
        ev=(b1*b1-b0*b0)/4
        r=K/J
        F=lambda b:.5*(b-(1+r*r)*b**3/12+r*r*b**5/80)
        var=(F(b1)-F(b0))/2
        lim=np.array([frac,ev,var]);print(name,'eta',eta,'shell',lim,'b',b0,b1,'Pmax',pmax)
        for eps in [.1,.01,.001]:
            a=quadrature(K,eta,eps,2e-8);b=quadrature(K,eta,eps,2e-10);count+=2
            ref=np.max(abs(a-b));maxref=max(maxref,ref);assert ref<2e-5
            print(' eps',eps,'conditional',b,'err',np.max(abs(b[:3]-lim)))
            if eps==.001:
                err=np.max(abs(b[:3]-lim));maxlimit=max(maxlimit,err);assert err<.002
        assert pmax<=2*np.pi*J/(2*J*abs(J-K)*eta)
print('quadratures',count,'max refinement',maxref,'max finest shell discrepancy',maxlimit)
```

Manager handoff: distinguish preparation, crossing-weighted and amplitude-weighted spectra. No finite-threshold receiver can establish the ideal divergent recurrence mean by this measurement alone. M126 retirement as direct arithmetic generator is supported; do not reinterpret the ideal heavy tail as RH evidence. No substantial new fundamental discovery or decisive falsification of broader hypothesis. Preserve existing schedules and evidence.
