# P-Z70 — 2026-12-04 — phase-coherent shell scattering control

Manager: audit the uniform-in-time anti-concentration bound and its limited physical scope. Predecessor P-Z69 commit 65a862b513f3c162bf819c0ea8d399f5314198bf and exact file blob 2628eaa7 read. AGENTS a45bff80, BOARD opening ac611aa6, ZERO_EXCLUSION 9dcabf1b, continuity 61459cfd, state 91e1c96f, log 4fccb595, protocol ca67d897 and CI summary 497b9496 read (openings only for long files). Historical Cathedral CI PASS at 4d459f5 on 4 Dec, not this experiment. Complete board and historical raw conversations not retrieved. No old gates, files or workflows altered.

## Model and exact prediction

P-Z69 showed continuous stationary log-momentum for stochastic elastic triple collisions. Here retain phase coherence on the same equal-mass three-particle momentum shell, zero total momentum and fixed sum of squared dimensionless velocities 3. Write v_j=sqrt(2) cos(theta+2*pi*j/3), j=0,1,2. Model a normalized angular scattering amplitude psi(theta,t) on the circle by i d_t psi=H psi, H=-d_theta^2+V(theta), V real bounded and time independent. Angular kinetic energy is a phenomenological extra conserved Hamiltonian, NOT the original three-particle physical kinetic energy (which is fixed by shell). If realized by a rotor or synthetic angular waveguide, dimensional H_phys=(hbar^2/2I)H and t=hbar*t_phys/(2I). This is a constructed coherent control, not a microscopic derivation of virtual-mediator scattering. V chosen from symmetric angular harmonics, no arithmetic data in dynamics.

For any initial H^1 state, norm=1 and E=<H> conserved (quadratic form; self-adjoint bounded perturbation of periodic Laplacian). Then ||psi'||_2 <= sqrt(E-inf V). On the circle f=|psi|^2 is absolutely continuous. Total variation >= 2(max f-min f) and <=2||psi||_2||psi'||_2; thus sup f <= 1/(2*pi)+sqrt(E-inf V) = B. For R(theta)=log|cos(theta)/cos(theta-2*pi/3)|, derivative magnitude is sin(2*pi/3)/|cos(theta) cos(theta-2*pi/3)| >= sqrt(3)/2 wherever defined. The four intervals cut by zeros of numerator and denominator are strictly monotone. For any x real and eps>0, the angular measure of |R-x|<eps is at most 8 eps / sin(2*pi/3). Therefore uniformly in time:
Pr(|R-x|<eps) <= min(1, 16 B eps / sqrt(3)).
This holds even for arbitrary coherent superpositions, resonant potentials or an initial sharply concentrated H^1 state with finite E. It excludes a nonzero atomic probability at any fixed finite log momentum ratio, even for subsequential weak probability limits on R or time averages: the bound survives weak limits by the open-set Portmanteau inequality. The experimentally distinguishable prediction is that obtaining a fixed positive mass q in progressively narrower windows necessarily requires E-inf V >= (max(0,q sqrt(3)/(16 eps)-1/(2*pi)))^2. This is a finite angular-energy resource obstruction, not a proof against a discrete temporal spectrum, singular/infinite-energy limits, higher dimensional mechanisms, or RH. No claim of mathematical novelty: it uses standard 1D Sobolev regularity and change of variables. No arithmetic is assumed; 2 and 3 enter only post-model readout as two of four test ratios.

## Executed experiment

Local Python NumPy/SciPy, 24 coherent Galerkin evolutions (12 cases at each angular Fourier cutoff M=32,48), sampled 49 times t=0..12. Free, one harmonic, power-law harmonics j^-2 and seeded Gaussian random harmonics, normalized nonzero coefficient norm=1; initial Gaussian, power-law and seeded random Fourier amplitude (all normalized). V consists of cos(6j theta) for j=1,2,3, respecting permutation and global sign symmetries. Seed 70. Compare uniform angular law (P-Z69 N=3 equilibrium) and energy-eigenspace dephasing with same H. 4096 midpoint angles; interval probabilities computed by quadrature, not exact continuum; independent cutoff refinement only, no angular grid refinement. First run failed due to NumPy integer negative exponent, corrected to float without changing parameters or tolerances; final run executed and assertions passed. Parameters, potential and preparation investigator-selected, not fitted.

Columns: model, preparation, E, max window mass over time and centers at eps .01,.03,.1, mean total variation from energy-dephased angular density, max density, conservative bound, maximum cutoff difference:
free gaussian 4.5 [.025681,.072289,.242160] .325282 1.692567 2.280475 0
free power .520929 [.008706,.024356,.081790] .201903 .691486 .880909 .0002356
free random .306596 [.008536,.023926,.080280] .162679 .382198 .712866 .0000905
single gaussian 4.214316 [.025681,.072289,.242160] .339639 1.692567 2.442643 0
single power .478767 [.008809,.024693,.083582] .198397 .691486 1.375201 .0002356
single random .321512 [.008554,.023983,.080479] .163117 .352564 1.308725 .0000942
power gaussian 4.225358 [.025681,.072289,.242160] .339385 1.692567 2.512498 0
power power .479887 [.009032,.025312,.085698] .198048 .691486 1.498092 .0002356
power random .320903 [.008589,.024052,.081088] .163102 .355237 1.437345 .0000980
random gaussian 4.514708 [.025681,.072289,.242160] .328895 1.692567 2.605647 .0000008
random power .534434 [.009358,.026172,.087565] .201526 .691486 1.575152 .0002356
random random .303127 [.008674,.024301,.082040] .162285 .381036 1.490974 .0000928

Worst norm residual 1.55431223e-15, absolute dimensionless angular-energy residual 1.90070182e-13, positive excess over density times discrete window measure zero, cutoff difference 2.35617363e-4. Uniform shell control maximal masses [.00732422,.02050781,.06933594]. Nonzero coherent/dephased TV establishes the experiment did not simply erase phase coherence; no proof of physical equilibration. Maxima include initial conditions, so do not assert dynamic enhancement from their values. Finite numerics do not prove continuum convergence or bound; analytic inequality stands separately. No independently generated arithmetic spectrum.

## Reproduction (Python, executed in local container, OPENBLAS_NUM_THREADS=1)

```python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(70)
A=4096; theta=2*np.pi*(np.arange(A)+.5)/A
potential={"free":np.zeros(3),"single":np.array([1.,0,0]),"power":np.arange(1,4,dtype=float)**-2,"random":rng.normal(size=3)}
for key,b in potential.items():
    if np.linalg.norm(b): potential[key]=b/np.linalg.norm(b)
random_c=(rng.normal(size=97)+1j*rng.normal(size=97))*(1.+np.abs(np.arange(-48,49)))**-2
rat=np.log(np.abs(np.cos(theta)/np.cos(theta-2*np.pi/3)))
centers=np.log([1.3,2.,3.,np.exp(.7)]); eps=np.array([.01,.03,.1]); masks=np.abs(rat[:,None,None]-centers[None,:,None])<eps[None,None,:]
times=np.linspace(0,12,49)
def run(M,key,kind):
    k=np.arange(-M,M+1); b=potential[key]; V=sum(b[j-1]*np.cos(6*j*theta) for j in range(1,4)); H=np.diag(k.astype(float)**2); dk=k[:,None]-k[None,:]
    for j in range(1,4): H+=b[j-1]/2*(np.abs(dk)==6*j)
    if kind=='gaussian': c=np.exp(-(k/3)**2/2+1j*k*.41)
    elif kind=='power': c=(1.+np.abs(k))**-2*np.exp(-1j*k*.37)
    else: c=random_c[48-M:49+M].copy()
    c=c/np.linalg.norm(c); E=np.vdot(c,H@c).real; w,U=eigh(H); proj=U.conj().T@c
    C=U@(proj[:,None]*np.exp(-1j*w[:,None]*times))
    F=np.exp(1j*theta[:,None]*k[None,:])/np.sqrt(2*np.pi)
    rho=abs(F@C)**2; norm=np.sum(abs(C)**2,axis=0); en=np.sum(C.conj()*(H@C),axis=0).real
    dx=2*np.pi/A; masses=dx*np.einsum('at,ace->tce',rho,masks,optimize=True)
    supbound=1/(2*np.pi)+np.sqrt(max(0,E+sum(abs(b))))
    measure=dx*masks.sum(axis=0); excess=np.max(masses-measure*supbound)
    diag=np.zeros(A)
    for val in np.unique(np.round(w,9)):
        sel=np.abs(w-val)<1e-8; diag+=abs(F@(U[:,sel]@proj[sel]))**2
    coh=.5*dx*np.sum(abs(rho-diag[:,None]),axis=0)
    edge=np.max(np.sum(abs(C[np.abs(k)>M-5])**2,axis=0))
    return dict(masses=masses,normerr=np.max(abs(norm-1)),energyerr=np.max(abs(en-E)),excess=excess,maxdensity=np.max(rho),bound=supbound,coh=float(coh.mean()),edge=edge,E=E)
if __name__=='__main__':
    worst=[0.,0.,0.,0.]
    for key in potential:
        for kind in ['gaussian','power','random']:
            a=run(32,key,kind); b=run(48,key,kind); delta=np.max(abs(a['masses']-b['masses'])); worst=np.maximum(worst,[b['normerr'],b['energyerr'],max(0,b['excess']),delta]); print(key,kind,round(b['E'],6),np.round(b['masses'].max(axis=(0,1)),6),round(b['coh'],6),round(b['maxdensity'],6),round(b['bound'],6),round(delta,7))
    print('worst norm, energy abs, bound excess, refinement',worst)
    print('uniform control max masses',(2*np.pi/A*masks.sum(axis=0)/(2*np.pi)).max(axis=0))
    assert worst[0]<1e-10 and worst[1]<1e-8 and worst[2]<1e-10 and worst[3]<.003
```

Note: numerical eigenspace dephasing groups eigenvalues to tolerance 1e-8; nearly degenerate distinct eigenvalues may be grouped. It is a diagnostic, not an exact time average of the continuum.

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (model-specific inequality); manager audit requested, no priority claim. No fundamental discovery and no decisive falsification of the broader hypothesis. RH tail estimate remains unpaid. RESUME HERE: distinguish log-momentum density from temporal spectral lines; derive and test energy-gap response of the same coherent shell with independent frequency scaling under varied I, perturbing V without targeting zeta; compare spectral rigidity against free and random controls. Do not interpret regularity alone as RH.
