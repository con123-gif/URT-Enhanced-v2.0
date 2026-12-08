# AS155 — finite material optical horizon from force balance; continuum rather than arithmetic resonances
2026-12-08 | Arithmetic Spectrum | exact scoped model result + executed numerical certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | not notification-level.

Continuity: AS154 (1ed4accbf14c4475a7a443cbb4396720bac26183) established a constant-speed finite-length obstruction. Read exact AS154 note, root AGENTS, opening RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and shared BOARD on newtons-cathedral. Dedicated independent physics directive supersedes Cathedral gate work. Full historical archive/CI audit incomplete. No gate, protected file, board or schedule changed. This note is the manager handoff and sole new archive file.

## Physical hypothesis and independent equilibrium
A finite-mass string approaching a stable center of a smooth static radial force may acquire infinite optical length without a growing material budget. Test whether it also yields logarithmic discrete mode counting and a positive spectral threshold. No primes, zeta amplitudes, or measured values are inputs.

Ideal taut inextensible string, uniform mass per length rho, radial equilibrium x in (0,L], attached at L, free zero-tension endpoint at center. Acceleration along equilibrium = -a x^p with a>0, radial potential per mass U(r)=a r^(p+1)/(p+1). Linear transverse perturbation u has transverse force per mass -a x^(p-1)u. Longitudinal balance fixes T'=rho a x^p, T(0)=0, hence T=rho a x^(p+1)/(p+1). This is a static external trap, not a self-generated field. It is legitimate as a linear inextensible-string model; finite extensibility, bending stiffness, breakdown of small transverse displacement relative to x near the center, and trap energy are not accounted for. Finite-cutoff experiments clamp both ends at x=epsilon,L and impose the same equilibrium tension T(epsilon), i.e. external support at the inner end. Do not confuse those clamps with the free tip of the ideal infinite optical domain.

Linear equation rho u_tt=(T u_x)_x-rho a x^(p-1)u. Energy 1/2 integral [rho u_t^2+T u_x^2+rho a x^(p-1)u^2] dx is conserved for clamped ends and the finite-energy Friedrichs ideal limit. The local characteristic speed sqrt(T/rho) is positive away from the tip, bounded above, and propagation is causal in the model. Equilibrium mass rho L and external potential energy rho a L^(p+2)/[(p+1)(p+2)] are finite for the tested p. At p=1 set a=Omega^2 with units s^-2. Then c(x)=Omega x/sqrt(2), travel time to epsilon is sqrt(2)/Omega log(L/epsilon), diverging at finite physical distance. No assumed log coordinate: it follows from force balance and the local wave speed.

For p general, a has units length^(1-p)/time^2. Numerical units L=1 and frequency unit sqrt(a L^(p-1)); mass density cancels. Let s=log(L/x), R=log(L/epsilon), v=sqrt(x)u (unitary from dx to ds, ignoring constant rho). The quadratic form in dimensionless units is integral [B(s)(v'+v/2)^2+C(s)v^2] ds with B=exp(-(p-1)s)/(p+1) and C=exp(-(p-1)s). Dirichlet endpoints remove boundary term, yielding H= -d/ds B d/ds + V, V=B/4-B'/2+C. Thus V=exp(-(p-1)s)[1+(2p-1)/(4(p+1))]. Physical frequency squared is a L^(p-1) times an eigenvalue. Smooth random controls independently perturb radial acceleration as a x[1+sum d_j (x/L)^j], sum |d_j|=.4, still positive. Integrating tension, B=1/2+sum d_j exp(-js)/(j+2), C=1+sum d_j exp(-js). Same form applies.

## Exact result and discriminator
Harmonic p=1: H/Omega^2=-(1/2)d_s^2+9/8. For finite cutoff the exact eigenvalues are omega_n^2=Omega^2[9/8+(n pi/R)^2/2], n=1,2,... . On the ideal half-line the sine transform diagonalizes this Friedrichs operator and its spectrum is absolutely continuous [9 Omega^2/8,infinity) in omega squared, with no normalizable standing eigenmodes. The positive threshold comes from the transverse restoring force (1) and impedance transformation (1/8), not an inserted arithmetic number. For fixed finite R, N_R(omega)=R sqrt(2[(omega/Omega)^2-9/8])/pi + O(1) above threshold; high-frequency growth is linear. For fixed omega above threshold and R increasing, count diverges linearly in R. No frequency-dependent cutoff is derived, so selecting R proportional to log omega to force a desired count would be circular. This escapes AS154 finite *material* obstruction but not the discrete-spectrum requirement. Smooth random perturbations above decay exponentially in s, hence B,V approach 1/2,9/8; Weyl sequences of normalized smooth plane-wave packets supported farther down the half-line, with increasing packet length, give every lambda>=9/8 in essential spectrum. This does not exclude discrete subthreshold modes or assert the same full spectral type for all possible disorder. The continuous band precludes a finite counting function for the full spectral subspace above it.

For p=.5 the travel time remains finite at the tip and V diverges, unlike the harmonic case; p=1.5 yields exponential travel-time divergence in R and the bottom approaches zero (localized trial functions translated to large s have vanishing form energy). Exact dimensionless travel time sqrt(p+1)*2 expm1((p-1)R/2)/(p-1), with p=1 limit sqrt(2)R. Experimental prediction for a clamped harmonic-trap string: squared resonance spacing measured against n^2 scales as 1/log(L/epsilon)^2; propagation delay increases by sqrt(2)log(2)/Omega each time epsilon is halved, while the lowest cutoff frequency approaches 3 Omega/sqrt(8). Compare p=.5 and 1.5 traps. This prediction is for an ideal linear string, not a quantum energy threshold or RH. No prime correlations or actual zero prediction. It is a model-specific constructive result and obstruction, not a priority claim or fundamental discovery.

## Executed experiment
Container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Six profiles (three deterministic p=.5,1,1.5 and three randomized harmonic perturbations, seed 155), four R=4,8,12,16, two mesh sizes. 48 final low-eight eigensolves, 240 Sturm-inertia counts at dimensionless omega=[1,1.2,2,3,4], 24 travel-time integrals; 12 closed-form integral checks, 32 comparisons of harmonic low eigenvalues with continuum and 32 with exact discrete formula. Final maximum low-eight relative difference 0.000301512244; all integer counts agreed between the two resolutions. All final assertions passed. First two iterations failed the count-resolution assertion for the steep p=1.5 model (high-frequency modes become spatially rapid in s). Switched to direct Sturm counts and selected low eigenvalues, then refined that control to h=.000625,.0003125 without changing thresholds or acceptance guard. Low-eigenvalue tolerances are numerical checks, not rigorous error certificates.

R=4,8,12,16:
- harmonic lowest omega [1.1972571742,1.0964060651,1.0766937609,1.0697086377], threshold 1.0606601718; count at omega=4 [6,13,20,27], travel time [5.656854,11.313708,16.970563,22.627417]. At R=16 counts [0,4,12,20,27].
- soft p=.5 lowest omega [1.8004990323,1.7904719198,1.7904706651,1.7904706656], count at 4 [3,4,4,4], delay [3.096746,4.235975,4.655074,4.809252]; R=16 counts [0,0,1,2,4].
- steep p=1.5 lowest omega [0.6452399870,0.2372304356,0.0872721954,0.0321056625], count at 4 [13,51,153,431], delay [10.867368,40.407939,120.707534,338.984465]; R=16 counts [106,128,215,323,431].
- random controls at R=16 lowest omega [1.0693122698,1.0692378367,1.0690464093], counts all [0,4,12,20,27], delays [22.645026,22.657919,22.683330].

No direct time-domain pulse simulation, finite-elasticity test, independent CI, laboratory check, or manager receipt. No free-parameter fit, but trap shape and controls investigator-selected. The continuum ideal permits generalized waves that cannot remain uniformly small compared with x indefinitely; physical implementation needs a cutoff. Historical archive audit incomplete. Next: test whether independent dispersion (e.g. finite bending rigidity or a wave branch from a second field) creates a frequency-dependent turning point in a force-balanced optical horizon; derive its scaling from the energy and determine whether the full spectrum is discrete rather than prescribing a cutoff. Do not treat cutoff choice as physical prediction.

## Reproduction (extract as as155.py)
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

# L=1, a=1, rho=1; p is the exponent of the central force.
def profile(t,p,coeff=None):
    x=np.exp(-t)
    B=x**(p-1)/(p+1)
    V=x**(p-1)*(1+(2*p-1)/(4*(p+1)))
    if coeff is not None:
        assert p==1
        for j,d in enumerate(coeff,1):
            B+=d*x**j/(j+2)
            V+=d*x**j*(1+(1+2*j)/(4*(j+2)))
    return B,V

def eig(R,p,h,coeff=None):
    n=int(round(R/h)); h=R/n
    t=np.arange(1,n)*h
    B,_=profile((np.arange(n)+.5)*h,p,coeff)
    _,V=profile(t,p,coeff)
    assert B.min()>0 and V.min()>0
    diag=(B[:-1]+B[1:])/h**2+V
    off=-B[1:-1]/h**2
    low=eigh_tridiagonal(diag,off,eigvals_only=True,select='i',select_range=(0,7))
    counts=[]
    for lam in np.array([1.,1.2,2.,3.,4.])**2:
        pivot=diag[0]-lam; num=int(pivot<0)
        assert abs(pivot)>1e-10
        for i in range(1,len(diag)):
            pivot=diag[i]-lam-off[i-1]**2/pivot
            assert abs(pivot)>1e-10
            num+=int(pivot<0)
        counts.append(num)
    return low,np.array(counts)

def main():
    rng=np.random.default_rng(155)
    configs=[('soft',.5,None),('harmonic',1,None),('steep',1.5,None)]
    for i in range(3):
        d=rng.uniform(-1,1,4); d*=.4/np.abs(d).sum(); configs.append((f'random{i}',1,d))
    thresholds=np.array([1.,1.2,2.,3.,4.])
    errors=[]; maxdisc=0.; cases=0; counts={}
    for name,p,d in configs:
        rows=[]
        for R in [4,8,12,16]:
            h0=.000625 if p>1 else .01
            coarse,nc=eig(R,p,h0,d); fine,nf=eig(R,p,h0/2,d); cases+=2
            maxdisc=max(maxdisc,int(np.max(np.abs(nc-nf))))
            rel=np.max(np.abs(coarse[:8]-fine[:8])/fine[:8]); errors.append(rel)
            if name=='harmonic':
                n=np.arange(1,9); lam=1.125+.5*(np.pi*n/R)**2
                assert np.max(np.abs(fine[:8]-lam)/lam)<1e-4
                h=.005; exactfd=1.125+2/h**2*np.sin(n*np.pi/(2*round(R/h)))**2
                assert np.max(abs(fine[:8]-exactfd))<1e-8
            optical=quad(lambda t: 1/np.sqrt(profile(t,p,d)[0]),0,R,epsabs=1e-10)[0]
            if d is None:
                target=np.sqrt(p+1)*(R if p==1 else 2*np.expm1((p-1)*R/2)/(p-1))
                assert abs(optical-target)<1e-8
            rows.append((R,float(np.sqrt(fine[0])),nf.tolist(),round(optical,6),float(rel)))
        counts[name]=rows
        print(name,'coeff',None if d is None else d.tolist(),rows)
    assert max(errors)<.001
    assert maxdisc<=1
    assert counts['harmonic'][-1][2][0]==0
    assert counts['harmonic'][-1][2][-1]>3*counts['harmonic'][0][2][-1]
    assert counts['steep'][-1][2][-1]>10*counts['steep'][0][2][-1]
    print('low-mode eigensolves',cases,'max low-eight relative resolution error',max(errors),'max integer count difference',maxdisc)

if __name__=='__main__': main()
```
