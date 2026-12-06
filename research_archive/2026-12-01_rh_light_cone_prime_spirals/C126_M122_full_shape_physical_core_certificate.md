# C126 — M122 full angular phase volume and physical hard-core certificate (2026-12-06)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for ideal three-body mechanical phase volume; local numerical certificate executed. Manager assignment: M122, BOARD.md blob 84d9e91ddccb40331f89354598b0220d295d1a73. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and prior C125 inspected (selected excerpts of long Cathedral records; no new native Cathedral calculation). No arithmetic in generator. M122 local collision result precedes this full-volume calculation. No workflow or schedule edits.

## Hypothesis and independent derivation

Can a physical minimum pair separation regularize the manager's logarithmic energy-shell instability, and how does its observable cutoff dependence distinguish the marginal and supercritical regimes? Use equal unit masses, planar COM-zero orthonormal Jacobi coordinates, no fixed angular momentum, pair attractions g_i>0, G=sum g_i, length reference one, potential sum g_i log r_i. Hard walls exclude r_i<a, with ideal elastic reflection if dynamics is considered; the calculation here is static phase volume, not reflected trajectories. No soft-core substitution or angular cutoff.

Write q=R n, n on S^3, d_i=r_i/R, h_i=g_i/G, U=sum g_i log d_i. At fixed energy E, momentum sublevel volume in four dimensions is 2 pi^2 (E-U-G log R)^2 when positive. The permitted radial interval is a/min d_i <= R <= exp((E-U)/G). Substitution t=log(exp((E-U)/G)/R) gives the full phase-space volume
Omega_a(E) = (pi^4 G^2/8) exp(4E/G) * J(a exp(-E/G)),
J(b) = average_{S^3} [product_i d_i^(-4h_i) * P(3,4 max(0,log(min_i d_i/b)-sum_i h_i log d_i))],
where P is the regularized lower incomplete gamma function; for b=0 replace P by 1. This follows from int_0^infty exp(-4t)t^2 dt=1/32 and sphere area 2 pi^2. J is a dimensionless phase volume after dividing out the indicated prefactor; not a normalized probability. The energy-dependent b means a fixed physical core breaks the pure exponential energy law. This is a sublevel volume, not shell density; differentiating the core-dependent expression would be needed for shell observables.

Independent partition: choose the nearest pair i; in its Jacobi chart u=|x|^2/R^2 is uniform on [0,1], angle difference theta uniform on [0,2pi]. Squared distances are 2u, A+B cos theta, A-B cos theta, A=1.5-u, B=sqrt(3u(1-u)). Nearest sector is 0<=u<=1/2, |cos theta| <= (1.5-3u)/B, all angles for u<=1/4. The three sectors partition the sphere up to measure-zero ties, so integrate each in its own chart with no double-counting. Area test equals one. This independently includes all collision circles, not just one local integral.

At a dominant pair h, near u=0 the angular density including du is asymptotic to C u^(-2h)du, C=2^(-2h)(3/2)^(-2(1-h)). The hard-core factor has t_max=(1-h)log(u)/2-log b+O(1), so the lower allowed u is of order b^(2/(1-h)), unlike an imposed normalized shape cutoff. For h>1/2, substitute u=b^(2/(1-h))v: the rescaled integral converges to a finite positive constant (bounded below support in v by the hard-core condition, integrable tail v^(-2h), smooth bounded other-pair factors in a fixed small-u neighborhood). Remaining sectors finite. Thus J(b) scales as b^(-(4h-2)/(1-h)). For h=1/2, C=1/3, the same change of variables or integration over the transition region gives J(b)=(4/3)log(1/b)+O(1). In fact J(b)-(4/3)log(1/b) tends to a finite limit: subtract the constant-density step in log u at u=b^4; the transition difference is integrable in log v because P approaches one exponentially for large log v and vanishes below a finite log v. The smooth density correction is integrable at u=0. For h<1/2 for all pairs, monotone convergence yields finite J(0), reproducing M122. The half threshold is specific to planar three-body logarithmic interactions and unconstrained angular momentum, not RH.

## Executed local certificate

Python/NumPy/SciPy, two angular Gauss-Legendre resolutions 48 and 96, adaptive quadrature in log u, split at u=1/4, 30 profile/cutoff configurations at two resolutions (60 full-volume evaluations, one area check). At zero core divergent sectors are analytically classified, not integrated. All programmed assertions passed. Maximum normalized discrepancy between resolutions 6.452476319641731e-16; this is a refinement check, not rigorous error enclosure. Cutoffs b=0, 1e-2,1e-3,1e-4,1e-5,1e-6.

- Uniform bonds: 2.581056539840464, 2.509948702092614, 2.5739454294226642, 2.58034542872954, 2.5809854287250635, 2.5810494287293584.
- Inverse-square-root power-law bonds: 3.812009367819051, 3.297521346789111, 3.632082826784318, 3.7475132797902493, 3.7887779008566866, 3.803633233723163.
- Random positive bonds (seed 122): 2.755647525502091, 2.6451074630720237, 2.7391046170000646, 2.752984670386022, 2.7552016022089534, 2.755571338779144.
- Marginal g=(2,1,1): infinity, 6.054731468101149, 9.134086613422081, 12.204629182939517, 15.27476255789337, 18.344876938911234. Last increment 3.070114381017864; predicted (4/3)log 10 = 3.070113457325394.
- Supercritical g=(1,1/2,1/3): infinity, 14.561950956570325, 40.84963491695144, 106.8604890939177, 272.67120854722555, 689.1688493171793. Last-decade slope 0.40268635590187307, predicted 0.4.

The power-law and random controls concern bond strengths, not a separate homogeneous radial force; M122 already tested that different force law. Numerical choices (core profile, cutoff range, masses, seed, quadrature tolerance) investigator-selected. No outer wall, no fixed-L constraint, no sampled dynamics, no smooth finite-core force, no quantization, no field theory, no laboratory or independent CI replay. The hard-core cutoff is in physical pair separation in reference units, not in angular shape. No fundamental arithmetic spectrum or broad RH falsification.

## Replay (executed)

```python
import numpy as np
from scipy.special import roots_legendre, gammainc
from scipy.integrate import quad
rng=np.random.default_rng(122)
profiles={'flat':[1,1,1], 'power_bonds':(1+np.arange(3))**(-.5), 'random':rng.uniform(.8,1.2,3), 'equal_threshold':[2,1,1], 'strong':[1,.5,1/3]}
def sector(g,i,core,n,mode='hard'):
    h=np.roll(np.asarray(g,dtype=float),-i); h/=h.sum(); alpha=2*h
    x,w=roots_legendre(n)
    def angular(z):
        u=np.exp(z); b=np.sqrt(3*u*(1-u)); A=1.5-u
        c=np.clip((1.5-3*u)/b,0,1); lo=np.arccos(c); width=np.pi-2*lo
        cs=np.cos(lo+(x+1)*width/2)
        ds=np.stack((np.full(n,2*u), A+b*cs,A-b*cs))
        if mode=='area': return np.exp(z)*width/(2*np.pi)*sum(w)
        base=np.exp((1-alpha[0])*z-alpha[0]*np.log(2)-alpha[1:]@np.log(ds[1:]))
        if core:
            t=.5*(np.log(2*u)-h@np.log(ds))-np.log(core)
            base*=gammainc(3,4*np.maximum(t,0))
        return width/(2*np.pi)*np.dot(w,base)
    if not core and mode!='area' and alpha[0]>=1: return np.inf
    if core:
        L=max(60., -2*np.log(core)/(1-h[0])+10)
    elif mode=='area': L=60.
    else: L=max(60., 60/(1-alpha[0]))
    return sum(quad(angular,a,b,epsabs=2e-9,epsrel=2e-9,limit=200)[0] for a,b in [(-L,np.log(.25)),(np.log(.25),np.log(.5))])
def total(g,core,n,mode='hard'): return sum(sector(g,i,core,n,mode) for i in range(3))
if __name__=='__main__':
    assert abs(total([1,1,1],0,64,'area')-1)<1e-10
    worst=0
    for k,g in profiles.items():
        vals=[]
        for a in [0,1e-2,1e-3,1e-4,1e-5,1e-6]:
            v=total(g,a,48); ref=total(g,a,96)
            if np.isfinite(v):
                e=abs(v-ref)/max(1,abs(ref)); worst=max(worst,e); assert e<2e-7
            else: assert np.isinf(ref)
            vals.append(ref)
        print(k,'g=',g,'volume ratios=',vals)
        assert np.all(np.diff(vals[1:])>0)
        if np.isfinite(vals[0]): assert vals[-1]<vals[0]+1e-8
        if k=='strong':
            h=max(g)/sum(g); exponent=(4*h-2)/(1-h)
            slope=np.log10(vals[-1]/vals[-2]); print('strong slope',slope,'pred',exponent); assert abs(slope-exponent)<.02
        if k=='equal_threshold':
            dif=np.diff(vals[1:]); print('critical increments',dif); assert abs(dif[-1]/dif[-2]-1)<.02
    print('max rel quadrature difference',worst)
```

For finite core the lower z truncation is below the support: at u<=1/4 other squared distances >=1/2, hence t <= (1-h)log(2u)/2 + (1-h)log 2/2 - log(core). The chosen L ensures t<0 there. At zero core subcritical tails are exponentially small in (1-2h)L=at least 60, with bounded other-pair factors, but no interval quadrature was used.

Manager handoff: M122 full normalization independently supported; physical hard core produces logarithmic marginal growth and a different supercritical exponent than a shape cutoff. Distinguish phase volume from density and actual trajectories. No reason to infer fundamental RH law. Next: use calibrated independent observable only if core or finite-box sensitivity resolves a separate physical question; otherwise retire this ideal family as direct arithmetic generator. Preserve earlier evidence. No user notification warranted.
