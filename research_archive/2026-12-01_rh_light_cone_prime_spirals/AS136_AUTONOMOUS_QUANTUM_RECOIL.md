# AS136 — autonomous quantum recoil coordinate: non-universal momentum fluctuations
2026-12-07 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified harmonic model) | manager handoff

## Continuity and hypothesis
Read AGENTS, leading sections of state/log/protocol/continuity and manager BOARD.md; AS135 exact commit e88c8720df2caab495f134bd15e505cada4a0412. AS135 showed externally chosen impulse q gives tunable exponent q²/(2π), with clean and disorder controls. Its next task was an autonomous recoil degree of freedom. Recoil commit search identified other specialists' repeated-passage, Doppler and classical energy-ledger lanes; this note instead examines quantum ground-state momentum and relative-coordinate spectral weights. Their full texts and full archive were not reviewed. Latest Cathedral CI run 47783521316 passed at d1acae6, not an AS136 validation. Do not alter manager board, gates, workflows, registry, earlier notes or schedules.

Physical hypothesis: does adding a mobile quantum degree of freedom remove the arbitrary momentum scale and produce a universal fluctuation threshold? In units host mass, spacing, reference stiffness and ħ = 1, use N host masses in a periodic acoustic chain, plus mobile mass M joined to site 0 by a relative spring κ. Hamiltonian H = Σ p_j²/2 + P²/(2M) + Σ K_j(u_{j+1}-u_j)²/2 + κ(X-u_0)²/2. Common translation is a symmetry, total momentum conserved; remove the free centre-of-mass mode by working at zero total momentum. Positive K_j, κ imply only that zero mode. No arithmetic inputs. Controls: independent uniform random K_j∈[.5,1.5], M and κ varied independently, bending-only host with squared clean Laplacian (quadratic long-wave dispersion). Model is autonomous but ground-state fluctuations are not a scattering event or a momentum-transfer distribution.

## Derivation and physical discriminator
Let D be mass-weighted stiffness, e_a its orthonormal eigenvectors, ω_a² its positive eigenvalues, x_a=e_{Na}/√M, r_a=x_a-e_{0a}. Equation of motion gives κ r_a=M ω_a² x_a. Ground-state spectral measures for the impurity momentum P and relative displacement r have weights M² ω_a x_a²/2 and r_a²/(2ω_a), respectively. Thus exactly dμ_r(ω)=ω² dμ_P(ω)/κ², with no model of zeta required. Laplace weights C_P(t), C_r(t) therefore obey κ² C_r=C_P'' (t inverse frequency, not propagation time). The relative probe is suppressed by two additional powers of frequency compared with the momentum probe, even though both refer to the same autonomous dynamics. Completeness gives Σ x_a²=1/M−1/(N+M).

More decisively, the mass-weighted local spring is κ vvᵀ with v=e_N/√M−e_0. D≥κ vvᵀ. By operator monotonicity of square root, the ground-state variance P²=(M/2)(√D)_{NN} ≥ (1/2)√(κ M/(1+M)). Zero mode contributes nothing. At fixed finite N and M, as κ→0, the isolated impurity has zero entry in √D and the variance tends to zero by continuity; as κ→∞ the bound diverges. The dimensionless momentum fluctuation cannot be universal under changes of the autonomous local spring. This is a rigorous model-specific obstruction, not a claim about all autonomous scattering laws. No unique scattering transfer is derived from a ground-state variance.

For clean acoustic long waves in the infinite host, a finite attached mass follows the host at sufficiently low ω; the finite local inertial defect vanishes in the zero-frequency scattering limit. With local displacement density proportional to 1/ω, the momentum density is proportional to ω and relative displacement density to ω³, giving Laplace powers t^-2 and t^-4. For clean bending dispersion ω~k², local displacement density scales ω^-3/2, giving momentum and relative powers t^-3/2 and t^-7/2 if the low-frequency local density follows that of the host. These are physical asymptotic predictions supported by finite-window data, not proved uniform thermodynamic-limit estimates. The exact spectral identity holds for all three tested host types. Measurable discriminator: momentum and relative displacement spectral weights under changed local bond stiffness, mass and host dispersion. A logarithmic displacement fluctuation by itself is not an arithmetic spectral law.

## Executed evidence
Local Python NumPy/SciPy with single BLAS thread. Final run: 20 eigendecompositions (9 parameter grid, 3 disorder, 4 size, 2 bending, 2 refinement including repeats). Initial 512→1024 refinement failed the unchanged .5% tolerance (0.9426737%); doubled to 1024→2048, final 0.2373493%. The initial bending control also failed the 1e-12 completeness check because the nearly degenerate free translation mode was not explicitly projected; replaced that step by Householder projection of the known common-translation vector, retained all tolerances. Final all programmed assertions passed.

Each row below: M,κ (or seed/size), momentum variance, impurity displacement variance, relative displacement variance, momentum Laplace exponent, relative Laplace exponent over t=16..32.
~~~text
clean 0.25 0.25 0.121062102 2.694486791 2.172360215 2.076403551 4.253918804
clean 0.25 1.0 0.237640723 1.782225131 1.102432025 2.029841533 4.054621613
clean 0.25 4.0 0.465998364 1.350787617 0.555944927 2.019897259 4.020282843
clean 1.0 0.25 0.233190826 1.578856137 1.253579414 2.382547209 5.175828605
clean 1.0 1.0 0.443954448 1.166315072 0.662201476 2.066173855 4.185041508
clean 1.0 4.0 0.83516134 0.986616564 0.343596034 2.023239306 4.030616141
clean 4.0 0.25 0.43513037 0.951512747 0.837204115 2.500409902 4.184058182
clean 4.0 1.0 0.785265516 0.778190864 0.476091229 2.086725005 4.106956194
clean 4.0 4.0 1.370866483 0.71132093 0.260280188 1.969156341 3.85767095
random 17 0.446967271 1.184617174 0.65645322 1.989067423 4.136101226
random 43 0.440207907 1.22771363 0.665518894 2.108497153 4.381923381
random 89 0.44050889 1.213880969 0.666899592 2.104153041 4.190628842
size 128 0.443924986 0.946555176 0.662201483 2.265932865 4.179620742
size 256 0.443948511 1.056296629 0.662201476 2.107194216 4.184498675
size 512 0.443954448 1.166315072 0.662201476 2.066173855 4.185041508
size 1024 0.443955939 1.276480339 0.662201476 2.055807774 4.185080234
bending 512 0.44259436 21.209129369 0.645980323 1.480482816 3.5637561
bending 1024 0.44259436 42.487418868 0.645980323 1.480482762 3.5637561
refinement rel 0.0023734934647545725
ALL ASSERTIONS PASSED
~~~
Limitations: harmonic tether (not unbound autonomous collision), arbitrary masses and stiffness, selected periodic geometry, ground state, fixed total momentum sector, three bounded random controls, bending finite-size sensitivity, finite frequency windows, no real-time or laboratory measurement, no independent CI or literature novelty assessment, incomplete archive review. No substantial new fundamental discovery or decisive falsification of broader RH-as-physics hypothesis. No routine notification. Manager can read this handoff; direct receipt unconfirmed.

## Executable certificate
Save as as136.py and run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python as136.py.
~~~python
import numpy as np
from scipy.linalg import eigh
# hbar=host mass=host spacing=reference stiffness=1
# periodic host chain + mobile attached mass; remove common translation.
def run(N,M,kappa,seed=None,kind="acoustic"):
    K=np.ones(N) if seed is None else np.random.default_rng(seed).uniform(.5,1.5,N)
    L=np.zeros((N+1,N+1)); i=np.arange(N); j=(i+1)%N
    L[i,i]+=K; L[j,j]+=K; L[i,j]-=K; L[j,i]-=K
    if kind=="bending": L=L@L
    L[0,0]+=kappa; L[N,N]+=kappa; L[0,N]-=kappa; L[N,0]-=kappa
    m=np.r_[np.ones(N),M]; root=np.sqrt(m); D=L/root[:,None]/root[None,:]
    # Exact common-translation projection via Householder reflection.
    z=root/np.linalg.norm(root); v=z.copy();v[0]-=1;v/=np.linalg.norm(v)
    d=D@v; A=D-2*np.outer(v,d)-2*np.outer(d,v)+4*(v@d)*np.outer(v,v)
    f,V=eigh(A[1:,1:]); B=np.vstack((np.zeros(N),V));B-=2*np.outer(v,v@B)
    e=np.r_[0.,f];U=np.column_stack((z,B));assert e[1]>0
    assert np.max(abs(D@U-U*e))<1e-11
    assert np.linalg.norm(D@root)<1e-12
    w=np.sqrt(e[1:]); x=U[N,1:]/np.sqrt(M); r=x-U[0,1:]
    assert np.max(abs(kappa*r-M*w*w*x))<1e-11
    # physical momentum of attached mass, dimensionless in host units
    p2=M*M*np.sum(w*x*x)/2; x2=np.sum(x*x/w)/2; r2=np.sum(r*r/w)/2
    assert p2+1e-12>=.5*np.sqrt(kappa*M/(1+M))
    assert abs(np.sum(x*x)-(1/M-1/(N+M)))<1e-12
    # weighted Laplace spectra, t inverse frequency, not physical time
    T=np.array([2.,4.,8.,16.,32.]); b=np.exp(-w[:,None]*T)
    P=(M*M*w*x*x/2)@b; R=(r*r/(2*w))@b
    assert np.all(P>0) and np.all(R>0)
    return p2,x2,r2,-np.log(P[-1]/P[-2])/np.log(2),-np.log(R[-1]/R[-2])/np.log(2),P,R
if __name__=='__main__':
    for M in (.25,1.,4.):
        for k in (.25,1.,4.):
            a=run(512,M,k); print('clean',M,k,*[round(v,9) for v in a[:5]],flush=True)
    for seed in (17,43,89):
        a=run(512,1.,1.,seed);print('random',seed,*[round(v,9) for v in a[:5]],flush=True)
    for N in (128,256,512,1024):
        a=run(N,1.,1.);print('size',N,*[round(v,9) for v in a[:5]],flush=True)
    for N in (512,1024):
        a=run(N,1.,1.,kind="bending");print("bending",N,*[round(v,9) for v in a[:5]],flush=True)
    # resolution adequate at fixed Laplace times: check full curves against doubled grid
    a,b=run(1024,1.,1.),run(2048,1.,1.)
    err=max(np.max(abs(a[i]/b[i]-1)) for i in (5,6));print('refinement rel',err)
    assert err<.005
    print('ALL ASSERTIONS PASSED')
~~~

RESUME HERE: do not equate ground-state momentum variance with collision transfer. Next, distinguish autonomous unbound quantum scattering energy transfer from harmonic attachment, checking specialist recoil notes first; focus on microscopic transition probabilities with a fully specified incident state and independently varied mass ratio. Do not repeat externally tuned classical recoil experiments.
