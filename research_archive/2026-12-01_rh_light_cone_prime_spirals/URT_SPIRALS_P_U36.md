# P-U36 — material-dependent strong-nonlocal spectrum (2026-12-03)

P1 OPEN. Manager handoff, continuation of P-U35 (5ec17337306a13382db3b2d2b693073610f6a207). Read root AGENTS, BOARD M39 tail, U35, and first portions of Cathedral continuity, protocol, state, log and CI summary. The Cathedral CI summary read reported FAIL at 99be482 (run 47070632953); this independent RH lane does not repair unrelated Cathedral checks under latest user directive. No CI claim, no protected files/gates touched. No exhaustive history read. Related established strong-nonlocal width scaling and smooth-vs-exponential distinction: Ouyang, Guo, Hu, Phys Rev E 74 036622 (2006), https://doi.org/10.1103/PhysRevE.74.036622 (abstract inspected); this is not a novelty claim.

## Physical hypothesis and prediction

Does the self-generated waveguide produce a material-independent discrete normalized frequency ladder in the strongly nonlocal limit? No prime, zeta, golden angle or frequency inputs. Start from U35 Hamiltonian paraxial slab with unit power, i psi_z = -psi_xx/2 - g(K*|psi|²)psi, K(x)=C_q/ell exp(-|x/ell|^q), C_q=q/[2 Gamma(1/q)], q>0. This is reciprocal real even response, not relativistic time evolution. Norm and Hamiltonian conserved exactly in continuum by global phase and z-translation symmetry.

Let a=(ell^(q+1)/(2g C_q))^(1/(q+2)), eps=a/ell, y=x/a, s=z/(2a²). Remove the spatially uniform phase due to -g C_q/ell, set psi=a^(-1/2) v times that phase. Then i v_s=-v_yy+(D_eps*|v|²)v, D_eps(r)=[1-exp(-|eps r|^q)]/eps^q. This is an exact rescaling, not a fitted spectrum. At fixed r, D_eps -> |r|^q; difference bounded by eps^q |r|^(2q)/2. Hamiltonian in scaled variables is integral |v_y|² + (1/2) double integral D_eps rho(y)rho(y'), with norm one. Convergence of stationary states in continuum not proved here. A limiting self-consistent state solves (-d²/dy²+V)u=mu u, V=D_0*u². Far-field V(y)~|y|^q for localized finite-moment states. Guide eigenvalues have the standard 1D semiclassical count N(E)~(2/pi) E^(1/2+1/q) integral_0^1 sqrt(1-t^q)dt, hence E_n grows as n^(2q/(q+2)), not a universal logarithmic ladder. This is a frozen-guide observable, not the collective linearized spectrum.

For q=1, with centered u of finite first moment, |V(y)-|y|| is bounded by integral |y'|u²; indeed it tends to zero as |y| grows by dominated convergence. Min-max then bounds each guide eigenvalue's shift from the Airy potential |y| by that uniform bound. Airy energies are sorted negative zeros of Ai and Ai'. For q=2 and centered u, V=y²+variance, so the limit is exact harmonic oscillator, ground u=pi^(-1/4) exp(-y²/2), variance=1/2, guide energies 2n+3/2. Collective perturbations obey a_s=Lminus c, c_s=-Lplus a. Lminus=guide-mu; Lplus=Lminus+2u D*(u .). On u-perp the constant and y² contributions to the projected convolution vanish for q=2, leaving -4|yu><yu|, which subtracts exactly the n=1 translation eigenvalue (||yu||²=1/2). Thus collective positive frequencies are exactly 4,6,8,... in the limiting model after removing phase/translation. No assumption of RH. For q=1 there is no harmonic reduction; compare numerical collective modes separately from guide levels. Exact q=2 limiting result is conditional on limiting model, not a physical discovery.

Testable prediction: independently measure g and response width ell; strongly nonlocal beam width scales as a times a q-dependent constant, small-amplitude physical propagation frequencies as scaled frequencies/(2a²) in the chosen diffraction units. For Gaussian q=2 the first two nontranslation frequencies approach ratio 3/2; for exponential q=1 numerical ratio ~1.47054, not 3/2. Compare breathing and higher-mode excitations in independently characterized materials at fixed power. An optical propagation length is not elapsed physical time. The mixed-response controls below are dimensionless positive combinations of response differences, equivalent at finite eps to positive mixtures with independently adjusted coefficients, not random matrices.

## Executed numerical receipts

Local Python NumPy/SciPy, 15 stationary plus projected collective eigenvalue solves, including two grid/domain/basis refinements and three seeded random mixtures. Nonperiodic Dirichlet finite differences and linear FFT convolution; no imposed external guide. Normalized SCF residual max 2.25e-12, norm error <=4.5e-16. Positive frequencies selected by omega²>0.001 and omega<.99 times continuum onset when finite. Finite-basis eigenvalues are not certified continuum eigenvalues; translation mode excluded via threshold, max translation squared magnitude 2.612e-5. No time-domain integration this run (U35 previously did width response), no empirical evidence. At finite eps some near-threshold modes may be box artifacts.

|q or mixture|eps|first five collective frequencies|first ratio|guide gap log slope|
|---|---:|---|---:|---:|
|1|.2|1.344653,1.915247,2.337712,2.676071,2.949611|1.424343|insufficient|
|1|.05|1.719811,2.514217,3.182666,3.783588,4.334721|1.461915|.576487|
|1|.01|1.827189,2.683832,3.421797,4.097313,4.727602|1.468831|.687734|
|1|0|1.854500,2.726852,3.482452,4.176916,4.827330|1.470398|.715067|
|1 refined|0|1.855293,2.728288,3.484672,4.180001,4.831345|1.470543|.716387|
|2|.2|3.639374,5.446884,7.142775,8.771321,10.334136|1.496654|insufficient|
|2|.05|3.970116,5.951456,7.922910,9.888184,11.847306|1.499063|.960125|
|2|.01|3.991591,5.983624,7.972845,9.959399,11.943282|1.499057|.982257|
|2|0|3.992487,5.984964,7.974926,9.962366,11.947280|1.499057|.983131|
|2 refined|0|3.998124,5.996248,7.993745,9.990617,11.986861|1.499765|.995959|
|.75|0|1.352084,1.960375,2.461572,2.908416,3.316538|1.449891|.618398|
|1.5|0|2.901089,4.331992,5.671772,6.963258,8.219358|1.493230|.870421|
|w=.24450647|.01|3.624873,5.433659,7.223981,9.004109,10.776852|1.498993|.975175|
|w=.41858941|.01|3.328604,4.988119,6.616432,8.228413,9.829093|1.498562|.967314|
|w=.81506592|.01|2.456833,3.666248,4.803435,5.904241,6.980271|1.492266|.916998|

Mixed D=w D_1+(1-w)D_2. Refined q=1 width .96265841 and mu 1.35313772; q=2 width .70699626 and mu 1.49968744 (exact 1/sqrt(2), 1.5). Refined q=1 guide absolute eigenvalues indices 20..40 differ from exact Airy energies by max relative .0008565 (coarse .0029484). Refined q=2 first frequency error .00046895 relative to exact 4. Guide slope uses gaps E_n-E_0 at indices 12..45, not absolute high-n asymptotic E_n, so differs from WKB exponent due to offset, finite window and discretization. Do not infer high-n collective spectrum from this slope. Finite eps plateau is sum w/eps^q, continuum onset plateau-mu. Independent refinement of basis and grid not separated, no interval arithmetic. Investigator chose kernel powers, unit norm, widths, numerical grid and random mixture controls.

## Reproduction (executed local Python)
```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigvalsh
from scipy.signal import fftconvolve
from scipy.special import ai_zeros
def run(parts,eps,R=50,h=.1,M=64):
    n=round(2*R/h)-1; h=2*R/(n+1); x=-R+h*np.arange(1,n+1)
    r=h*np.abs(np.arange(-n+1,n))
    D=sum(w*(r**q if eps==0 else -np.expm1(-(eps*r)**q)/eps**q) for w,q in parts)
    conv=lambda f:fftconvolve(f,D[:,None] if f.ndim==2 else D,mode='same',axes=0)*h
    d=np.full(n,2/h**2); e=np.full(n-1,-1/h**2)
    u=np.exp(-x*x/2);u/=np.sqrt(h*(u@u))
    for i in range(400):
        V=conv(u*u); E,U=eigh_tridiagonal(d+V,e,select='i',select_range=(0,0)); v=abs(U[:,0])/np.sqrt(h)
        err=np.sqrt(h*np.sum((v-u)**2));u=.5*(u+v);u/=np.sqrt(h*(u@u))
        if err<1e-12:break
    assert err<1e-10
    V=conv(u*u);E,U=eigh_tridiagonal(d+V,e,select='i',select_range=(0,M)); gap=E[1:]-E[0]; B=U[:,1:]; F=u[:,None]*B
    P=np.diag(gap)+2*(F.T@conv(F)); root=np.sqrt(gap); S=root[:,None]*P*root[None,:]; vals=eigvalsh(S)
    threshold=np.inf if eps==0 else sum(w/eps**q for w,q in parts)-E[0]
    freq=np.sqrt(vals[vals>1e-3]);freq=freq[freq<threshold*.99]
    idx=np.arange(1,M+1); sel=(idx>=12)&(idx<=45)&(gap<threshold*.7)&(np.sum(U[np.abs(x)>.85*R,1:]**2,axis=0)<1e-7)
    slope=np.polyfit(np.log(idx[sel]),np.log(gap[sel]),1)[0] if np.sum(sel)>5 else np.nan
    airy=np.sort(np.r_[-ai_zeros(M+1)[0],-ai_zeros(M+1)[1]])[:M+1]
    airerr=np.max(abs(E[20:41]/airy[20:41]-1)) if eps==0 and parts==[(1,1)] else np.nan
    norm=h*u@u; resid=np.linalg.norm((d+V-E[0])*u+np.r_[0,e*u[:-1]]+np.r_[e*u[1:],0])*np.sqrt(h)
    print(parts,eps,R,h,M,'mu',round(E[0],8),'width',round(np.sqrt(h*np.sum(x*x*u*u)),8),'trans_sq',round(vals[0],8),'freq',np.round(freq[:5],7).tolist(),'ratio',round(freq[1]/freq[0],7) if len(freq)>1 else None,'threshold',round(threshold,5),'slope',round(slope,6),'airerr',round(airerr,7),'resid',resid,'norm',norm,flush=True)
    return freq
if __name__=='__main__':
    for q in [1,2]:
        for eps in [.2,.05,.01,0]:run([(1,q)],eps)
        run([(1,q)],0,R=60,h=.05,M=90)
    for q in [.75,1.5]:run([(1,q)],0)
    rng=np.random.default_rng(36)
    for w in rng.uniform(.1,.9,3):run([(float(w),1),(1-float(w),2)],.01)
```

## Manager handoff and resume

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scaled equation and q=2 limiting harmonic collective ladder; numerical q=1 contrast and finite-eps convergence are approximations. Strong nonlocal slab self-guiding alone not a universal arithmetic selector; retire this restricted route, retain prior evidence. No substantial fundamental discovery, no broad falsification, no RH solved, no direct interacting RH/golden spirals because not independently generated. Next geometry-lane test: two-dimensional self-generated optical guide with angular winding and independently measured radial/azimuthal excitations; compare smooth and cusp response, determine whether simultaneous radial and angular scale invariance generates a logarithmic phase relation rather than prescribed spiral. Check overlap with other specialists first. No routine notification warranted. Independent audit pending. No CI verification claimed.
