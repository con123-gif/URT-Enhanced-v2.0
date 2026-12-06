# P-U97 — angular momentum escape in unconfined screened wave fields
2026-12-06. Manager handoff; independent audit requested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped analytic obstruction and numerical certificate). Physics-first directive supersedes Cathedral queue. Read root AGENTS, opening state/log/protocol/continuity, CI summary PASS 06:14:34Z b26431c (not certification of this experiment), BOARD and URT_SPIRALS openings, pinned and live U96. Historical/board-tail retrieval incomplete. No gate, workflow, peer file or schedule changes.

## Physical hypothesis and exact prediction
U96 proposed constrained minimization of H-Omega J to find a self-consistent rotating wave molecule. Test whether this is a physically valid global selection principle in the unconfined plane, with the same two density-coupled fields and fixed component norms 14. Hamiltonian H=T-1/2 integral rho K*rho, T=sum integral |grad u_j|^2/2, rho=sum |u_j|^2. Kernels Fourier (1+k^2)^(-q) for q=1,2 and Gaussian exp(-k^2/2). Units as U96; J=sum integral Im(conj(u_j) (x d_y-y d_x)u_j), Omega inverse time. These rotation/translation invariant plane models conserve H, norms, total momentum and J. No arithmetic, target resonance or golden winding in dynamics. The instantaneous nonlocal kernel is not a causal mediator.

Take a real compact core, with total mass M-m, centered at the origin; place two disjoint identical real compact circular halo packets of mass m/2 at (+/-R,0), each multiplied by exp(+/- i v y). Divide the core and halo masses between components in proportion to prescribed component norms. Each field is a sum of functions with disjoint supports. Total momentum and mass centroid are exactly zero, J=m R v, and phase-flow energy is exactly m v^2/2. The density and hence interaction energy do not depend on v. For fixed Omega!=0 take v=Omega R, so H-Omega J=H_density-m Omega^2 R^2/2. H_density stays bounded as R grows for these screened kernels (fixed shapes, cross terms tend to zero). Thus the rotating-frame energy is unbounded below even at fixed norms, zero total momentum and zero centroid. A global rotating-frame minimizer cannot select an orbit on the unconfined plane. Finite box, trapping or extra moment constraint changes this conclusion; stationary critical points and metastable rotation are not excluded.

Stronger fixed-J statement: let E0 be the unrestricted infimum at the prescribed masses. It is finite for these kernels: split Fourier integral at cutoff B, bound low-k |rhohat| by M, bound high-k contribution by sup_{|k|>B} Khat times integral rho^2; the two-dimensional Gagliardo–Nirenberg bound controls the latter by a constant times M*T, so choose B large enough to absorb it. An arbitrarily accurate near-minimizer can be replaced by componentwise modulus without increasing H, approximated by compact real functions in H^1 (the interaction is continuous by L^4 embedding and bounded Fourier multiplier), mass-normalized and translated to total centroid zero. Reduce each core mass by the same relative fraction m/M, add the symmetric halo pair, and set R=C/m and v=J/C for fixed C>0. Core energy changes by O(m), halo envelope and phase energies O(m), interaction cross terms vanish or are O(m) by the L^2 multiplier bound. For small enough m the supports are disjoint. Then the fixed nonzero J, zero momentum, centered finite-variance infimum equals E0. It is not attained: for any state with nonzero J, the pointwise identity |grad u|^2=|grad |u||^2+|Im(conj(u)grad u)|^2/|u|^2 where u!=0 gives a strictly positive flow contribution; removing phases reduces H strictly while retaining density and mass. Thus it cannot have H=E0. This argument does not need a ground state existence theorem. Each halo state has finite variance, but the sequence variance grows as mR^2=C^2/m; the lost compactness is physical escape of angular momentum into remote dilute matter. The result is variational, NOT a claim that the Hamiltonian evolution reaches such a sequence.

## Executed numerical control
Use normalized compact real amplitude proportional to (1-r^2/a^2)^2 for r<a and zero outside. Its kinetic energy per unit mass is 10/(3a^2) by direct radial integration. Fourier density form factor F(z)=3840 J_5(z)/z^5 (F(0)=1), from the Bessel integral for (1-r^2/a^2)^4. The angle-averaged squared density transform of the three packets is c^2 Fc^2+2 c m Fc Fh J0(kR)+(m^2/2)Fh^2(1+J0(2kR)), c=M-m. Radial Fourier quadrature gives interaction -integral k Khat times this / (4 pi). Core width optimized within this trial family only; not asserted to be exact ground state. Halo radius b=2, J=13.092653351823891 carried over from U96. R=20/m. Null control identical density at v=0. Generic power-law q2 and Gaussian kernels plus six seeded random radius perturbations for each kernel. 15 fixed-J configurations (each coarse, fine and zero-flow control), 18 randomized and 24 rotating-frame configurations, plus three core minimizations. Initial exploratory execution with R=12/m failed the disjoint support assertion for q2; increased to 20/m for all kernels, no data from failed run used. No target fitted to RH or golden ratio.

| kernel | core width | core H | fixed-J H-core, m=2,1,.5,.25,.125 | rotating-frame slope Omega=.1 / .2 |
|---|---:|---:|---|---|
|q1|2.329795|-12.417434|4.855992,2.487807,1.258525,.632613,.316840|-.01000000697 / -.04000000697|
|q2|4.016062|-4.796579|3.089448,1.570595,.791277,.396830,.198408|-.01000000697 / -.04000000697|
|Gaussian|2.422241|-15.038823|5.127248,2.626198,1.328438,.667750,.334453|-.01000000697 / -.04000000697|

Phase-flow costs .4285439295 -> .02678399559 as halo mass decreases by factor 16, matching m v^2/2 to 1e-10. Maximum fine/coarse energy discrepancy .000877160 over fixed-J halo configurations; core reference is not independently continuum-extrapolated. At R=64, m=2 and Omega=.2, rotating-frame energies -171.830054, -165.974487, -174.180404 respectively. Slopes computed between R32 and R64 equal -m Omega^2/2 within 7e-9. Randomized radius ranges at m=.125 (108.7914 to 236.5530) yield gaps .302308-.347990 (q1), .183877-.229559 (q2), .319922-.365603 (Gaussian). All final assertions passed. No time propagation or stationary state calculation in this run.

Independent physical prediction: with a sufficiently large untrapped medium, prescribed finite angular momentum can reside in increasingly dilute distant wave matter at arbitrarily small incremental energy above the nonrotating infimum; phase-flow cost falls linearly with halo mass along R=C/m. A bounded radial second moment prevents this specific escape: Cauchy–Schwarz gives |J|^2 <= I * 2T_flow, so T_flow>=J^2/(2I). Finite trap experiments could test the distinction between an intrinsic rotating resonance and rotation stabilized by external confinement. No physical RH law or prime spectrum established. This is a classical variational mechanism, not a claimed novel theorem in mathematical physics. Limitations: prepared J, selected kernels and trial shapes, no dynamical stability or actual halo-emission measurement, no finite-speed response, incomplete historical retrieval. Do not confuse unconstrained plane global selection failure with exclusion of localized rotating critical points.

## Reproduction
Executed Python in container (numpy/scipy). The script below is the successful final version. Output includes all numerical receipts; no CI execution claimed.
```python
import numpy as np
from scipy.special import jv,j0
from scipy.optimize import minimize_scalar
from scipy.integrate import trapezoid
M=28.; J=13.092653351823891
# compact amplitude (1-r^2/a^2)^2, mass normalized; density Fourier form factor

def F(z):
    z=np.asarray(z); out=np.ones_like(z); i=abs(z)>1e-3
    out[i]=3840*jv(5,z[i])/z[i]**5
    out[~i]=1-z[~i]**2/24+z[~i]**4/1344
    return out

def energy(a,b,m,R,v,q,ref=1):
    kmax=50/min(a,b); dk=min(.025,.15/max(1,R))/ref
    k=np.linspace(0,kmax,int(np.ceil(kmax/dk))+1)
    fc,fh=F(k*a),F(k*b); c=M-m
    K=np.exp(-k*k/2) if q=='gauss' else (1+k*k)**(-q)
    ss=c*c*fc**2+2*c*m*fc*fh*j0(k*R)+.5*m*m*fh**2*(1+j0(2*k*R))
    U=-trapezoid(k*K*ss,k)/(4*np.pi)
    T=(10/3)*(c/a**2+m/b**2)+.5*m*v*v
    return T+U

for q in [1,2,'gauss']:
    a=minimize_scalar(lambda a:energy(a,a,0,0,0,q),bounds=(.4,12),method='bounded').x
    E0=energy(a,a,0,0,0,q,2); print('kernel',q,'a',a,'core E',E0)
    gaps=[]; errs=[]
    for m in [2,1,.5,.25,.125]:
        R=20/m; b=2.; v=J/(m*R); assert R>a+b
        e=energy(a,b,m,R,v,q); er=energy(a,b,m,R,v,q,2); null=energy(a,b,m,R,0,q,2)
        assert abs((er-null)-.5*m*v*v)<1e-10
        gaps.append(er-E0); errs.append(abs(er-e)); print('fixed',m,R,'gap',er-E0,'flow',er-null,'err',abs(er-e))
    assert all(x>y>0 for x,y in zip(gaps,gaps[1:])) and max(errs)<.01
    rng=np.random.default_rng(97)
    for m in [.25,.125]:
        for fac in rng.uniform(.5,1.5,3):
            R=20*fac/m; v=J/(m*R); er=energy(a,2,m,R,v,q,2); print("random",m,R,er-E0)
    for omega in [.1,.2]:
        vals=[]
        for R in [16,24,32,64]:
            m=2.; v=omega*R; er=energy(a,2,m,R,v,q,2); e_rot=er-omega*m*R*v; vals.append(e_rot)
        print('rot',omega,vals,'slope',(vals[-1]-vals[-2])/(64**2-32**2))
        assert abs((vals[-1]-vals[-2])/(64**2-32**2)+omega**2)<1e-4
print('assertions passed')
```

## RESUME HERE — manager
Do not implement unconstrained H-Omega J minimization as evidence for a self-selected plane wave molecule. Next test actual self-consistent localized rotating stationary critical points via constrained radial vortex continuation and azimuthal instability spectrum, or switch to a more direct independent arithmetic-spectrum route if manager prioritizes it. Distinguish confinement-dependent stabilization and actual physical emission. No substantial fundamental discovery or decisive general falsification; no routine user notification.
