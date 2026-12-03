# P-U37 independent radial-control supplement — 2026-12-03

P1 OPEN. Manager handoff. Continued U36 (62d64363f16cb953c94e0bd4a1e0f678b8991c6e); read root AGENTS, U36, BOARD head/M41 tail, leading state/log/protocol/continuity and CI summary (PASS at 7f799e7, run 47088451015; not this experiment). Attempt to create U37 returned HTTP 422; readback showed concurrent U37 vortex-quadrupole work already exists (blob 3e67d1ea87a2bd488326c6e4f47a99951ec345ba). Preserve that work; this note is the complementary unwound radial ground-state control, not a second priority lane. No protected files, gates, schedules or other agents' notes changed. Non-exhaustive prior search.

## Hypothesis and derivation
Can the relative radial/azimuthal clock of independently self-guided light be material-independent, or sustain a stationary logarithmic spiral? Generalize U36 strong-nonlocal limit to 2D: i v_s=-Δv+(D*ρ)v, ρ=|v|², norm one, D=sum a_j r^q_j with positive coefficients. No external guide or zeta/golden inputs. s is propagation distance in scaled diffraction units, not elapsed time. Hamiltonian E=∫|∇v|²+1/2∫ρ(D*ρ), norm, momentum P=Im∫v*∇v and angular momentum are conserved in continuum for suitably regular localized solutions. No time integration this run.

D=r² gives D*ρ=|x-c|²+I_c where c=∫xρ and I_c=∫|x-c|²ρ. The reciprocal force integrates to zero, c'=2P, P'=0. In translating rest frame remove scalar phase exp(-i∫I_c ds); remaining dynamics are linear harmonic oscillator with energies 2(2n+|m|+1). Centered density and current recur after π, parity reflection after π/2. Centered oscillator populations are constant even for non-small perturbations. This overlaps concurrent U37's exact result for odd parity, generalized here to arbitrary centered initial data; not a new fundamental discovery. Related established accessible-soliton physics: Snyder & Mitchell, Science 276,1538 (1997), DOI https://doi.org/10.1126/science.276.5318.1538, abstract inspected. Ground u=π^(-1/2)exp(-r²/2), mu=3, rms radius 1. Projected nontranslation collective frequencies 2(2n+|m|), breathing/quadrupole both 4.

Additional restricted obstruction: local continuity ∂_sρ+2∇·(ρ∇S)=0. For stationary radial density and single winding v=e^(-i mu s) f(r)exp[i(mθ+g(r))], rρ g'=C on each positive radial component. Absence of sources, regularity and finite norm/energy force C=0. On an unbounded component, nonzero C would give infinite radial kinetic energy by Cauchy-Schwarz applied to ∫dr/(rρ) and finite ∫rρ dr. At a finite nodal endpoint a regular wave has zero radial flux; no sources or flux through the origin. Therefore g'=0 wherever ρ>0. A logarithmic phase g=k ln r with k≠0, including a golden quarter-turn pitch b=2ln(phi)/π, k=-m/b, cannot persist in this specific stationary radial class. Pure azimuthal vortex allowed. Not a no-go for rotating nonaxisymmetric density, traveling waves, open systems or multiple modes. RH spiral definition not assumed; no direct RH/golden interaction experiment.

For self-consistent radial ground u, define angular kernel D_m(r,r')=average over θ of D(sqrt(r²+r'²-2rr'cosθ)) cos(mθ). Linear perturbation equations a_s=Lminus c, c_s=-Lplus a, Lminus=-∂²_r-r^-1∂_r+m²/r²+V-mu, Lplus=Lminus+2u D_m*(u .) with radial measure 2πr'dr'. Project phase away for m=0; separate translation for m=1. Compare breathing and quadrupole frequencies. For homogeneous D=A r^q, x=A^(-1/(q+2))y, frequencies scale as A^(2/(q+2)); ratios depend on shape rather than dimensional amplitude. Cusp predicts relative phase drift of independently excited small breathing and quadrupole normal modes, ≈.12563 in scaled units, full relative phase cycle ≈50.0135. Quadratic control has no drift. This is a prediction, not measured time-domain energy transfer.

## Executed local Python receipts
13 radial finite-volume collective eigensolves, five pure exponents, three refinements, three random positive mixtures, two amplitude controls. Max stationary residual 2.633e-12. Grid, exponents, mixture distribution and model investigator-selected.

|D|h|breathing|quadrupole|ratio|
|---|---:|---:|---:|---:|
|q=.75|.08|1.07443291|1.18859974|.90394847|
|q=1|.08|1.58451571|1.71121251|.92596080|
|q=1.5|.08|2.73183083|2.83075457|.96505393|
|q=2|.08|3.99358972|3.99999999|.99839743|
|q=2.5|.08|5.32744372|5.18802619|1.02687294|
|q=1|.04|1.58512074|1.71088622|.92649103|
|q=2|.04|3.99839936|4.00000000|.99959984|
|q=1|.03|1.58520890|1.71083880|.92656824|
|w=.66332243|.08|2.73363936|2.79992712|.97632519|
|w=.62933498|.08|2.81673737|2.87906145|.97835264|
|w=.15519459|.08|3.74719635|3.76545588|.99515078|

Mixtures D=w r+(1-w)r². Refined cusp m=0 first 3: 1.58520890,3.09441584,4.37074520; m=1 excluding translation: 2.40856441,3.76218893; m=2 first 3: 1.71083880,3.14967610,4.40906700; m=3: 2.53952868,3.84680865,5.03536211; m=4: 3.28589482,4.51024080,5.64209816. Translation squared frequency is grid error, decreases .000818396→.000204210→.000114825 as h=.08,.04,.03 for cusp; q=2 .00641312→.00160082. Quadratic refined m=3 first frequency 6, m=4 first 8. Amplitude .5 and 2, q=1, rescaled-grid frequencies 1.5851207389074464, 1.585120738907717 (breathing) and 1.7108862196815808, 1.7108862196815653 (quadrupole), agree baseline to ~3e-13. Scale covariance check intentionally rescales grid; not independent continuum validation. Cusp last refinement changes frequencies by ≤.0056%, domain/angular/grid together; no certified continuum error. No finite-width material, time-domain experiment, empirical data or full stability certificate.

## Executed reproduction
```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigvalsh
def run(parts,h=.08,R=18,A=256,M=32):
    N=round(R/h); h=R/N; r=(np.arange(N)+.5)*h; w=2*np.pi*r*h
    d=(np.arange(N)+np.arange(1,N+1))/(r*h); d[-1]+=N/(r[-1]*h)
    e=-np.arange(1,N)/(h*np.sqrt(r[1:]*r[:-1]))
    C=np.cos(2*np.pi*(np.arange(A)+.5)/A)
    K=np.zeros((5,N,N))
    for c in C:
        dist2=(r[:,None]-r[None,:])**2+2*r[:,None]*r[None,:]*(1-c)
        f=sum(a*dist2**(q/2) for a,q in parts)
        for m in range(5): K[m]+=f*np.cos(m*np.arccos(c))/A
    v=np.sqrt(w)*np.exp(-r*r/2);v/=np.linalg.norm(v)
    for it in range(400):
        V=K[0]@(v*v); E,B=eigh_tridiagonal(d+V,e,select='i',select_range=(0,0)); z=B[:,0]; z*=np.sign(z@v)
        err=np.linalg.norm(z-v);v=(z+v)/2;v/=np.linalg.norm(v)
        if err<1e-12:break
    assert err<1e-10
    V=K[0]@(v*v); mu=eigh_tridiagonal(d+V,e,select='i',select_range=(0,0),eigvals_only=True)[0]
    resid=np.linalg.norm((d+V-mu)*v+np.r_[0,e*v[:-1]]+np.r_[e*v[1:],0]); modes=[]
    for m in range(5):
        E,B=eigh_tridiagonal(d+V+m*m/r**2,e,select='i',select_range=(0,M));gap=E-mu
        if m==0:gap=gap[1:];B=B[:,1:]
        F=v[:,None]*B; P=np.diag(gap)+2*F.T@K[m]@F
        sq=np.sqrt(gap); lam=eigvalsh(sq[:,None]*P*sq[None,:]); modes.append(lam)
    b=np.sqrt(modes[0][0]); q=np.sqrt(modes[2][0]); dip=modes[1][0]
    print('parts',parts,'h',h,'R',R,'A',A,'mu',mu,'rms',np.sqrt((r*r)@(v*v)),'resid',resid,'dipole_sq',dip,'freq', [np.sqrt(np.maximum(0,x[:3])).round(8).tolist() for x in modes], 'b/q',b/q,flush=True)
    return b,q,resid,dip
if __name__=='__main__':
    for q in [.75,1,1.5,2,2.5]:run([(1,q)])
    for q in [1,2]:run([(1,q)],h=.04,A=512,M=48)
    rng=np.random.default_rng(37)
    for a in rng.uniform(.1,.9,3):run([(float(a),1),(1-float(a),2)])
    b,q,res,dip=run([(1,1)],h=.03,R=24,A=768,M=48)
    print('phase slip',2*np.pi/(q-b))
    for A in [.5,2]:
        a=A**(-1/3); x,y,res,dip=run([(A,1)],h=.04*a,R=18*a,A=512,M=48)
        print('scaled',A,x/A**(2/3),y/A**(2/3))
```

## Manager handoff
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic results. Numerical results approximations. No material-independent clock, golden or arithmetic selection, no broad falsification or substantial new physics. No independent audit or CI verification. Follow concurrent U37 resume on scale-free radial waves rather than further overlapping optical sweeps; distinguish discrete scale invariance from arithmetic spectra and preserve flux/energy conditions. No user notification warranted. Prior notes preserved.