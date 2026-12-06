# AS118 — local pair spectroscopy and a nonuniversal binding threshold (2026-12-06)

Arithmetic Spectrum lane; manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for model-specific analytic criterion; numerical evidence for controls. P1/G1 remain OPEN. No RH proof. Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, AS117 48e0c457 on newtons-cathedral; the separate physics directive supersedes the Cathedral queue. Attempted RESEARCH_BOARD.md at archive root returned 404; actual board location not recovered this run. AS117 resumes microscopic local spectroscopy rather than further cusp detectors. No old files or schedules changed. Historical archive/CI review incomplete.

Hypothesis: an independently specified translationally invariant hard-core particle chain with short-range pair attraction can exhibit an intrinsic physical threshold for persistent modes. Does its threshold or optical line spectrum have arithmetic universality? Model: nearest-neighbour single-particle hopping J>0, hard-core exclusion, pair potential -U*w(r), U>=0, w>=0 with finite support r=1..8 and sum w=1. Set J=1; no primes, zeta, golden ratios or selected arithmetic levels. In two-particle sector, conserved total lattice momentum K reduces the relative coordinate r>=1 to H_K=-t(S+S*)-U diag(w), hard wall at r=0, t=2J cos(K/2)>0. Exact energy conservation under unitary evolution; total particle number and momentum conserved. Pair-creation spectroscopy from vacuum with fixed momentum and separation 1 measures spectral measure of |1>; bound-state contact weight |psi(1)|^2 is integrated line strength, not absolute detector power. Add 2 epsilon0 to energies if the physical vacuum must lie below both-particle sector (choose epsilon0>2J+U/2 for this sector); transition angular frequency (2 epsilon0+E)/hbar. Binding gap from continuum edge is (-2t-E)/hbar.

Exact threshold derivation: A=t(2I-S-S*) is positive half-line discrete Dirichlet Laplacian. For a bound energy E=-2t-delta, delta>0, rearrange (A+delta)psi=U W psi. A nonzero solution exists iff 1 is an eigenvalue of U sqrt(W)(A+delta)^(-1)sqrt(W) restricted to the finite support. At delta down to zero, the restricted resolvent tends to min(r,s)/t (solve the discrete second difference with zero at r=0 and constant beyond s, or take the decaying Green function limit). Its largest eigenvalue decreases continuously and strictly to zero for increasing delta on the nonzero support. Thus a below-band state exists iff U>t/lambda_max(B), B_rs=sqrt(w_r w_s) min(r,s). Equality is not a below-band state. For w=delta_r1, wavefunction proportional to (t/U)^(r-1), E=-U-t^2/U, binding gap (U-t)^2/U, contact weight 1-(t/U)^2. Threshold depends both on momentum and spatial interaction profile; near threshold nearest-neighbour binding is quadratic in U-t and line weight linear. These are conventional lattice two-body effects (see https://tqm.tripos.org/notes/spin-models.html for two-magnon scattering), not new arithmetic physics. Finite-support perturbation has at most 8 bound states at each K by rank/min-max, not an unbounded log spectrum.

Executed Python/SciPy in container: six normalized profiles (nearest neighbour; truncated power laws exponents 1.5 and 3; three randomized positive power-law envelopes), three momenta 0, pi/2, 2pi/3, five common strengths U/J plus two brackets at 0.9 and 1.1 times analytic threshold: 126 configurations and 252 tridiagonal eigensolves. Initial relative chain cutoffs 384/768 failed fixed absolute refinement target 1e-6 (max 3.7416232e-4); increased to 3072/6144 without relaxing threshold. All final assertions passed. Maximum absolute eigenvector residual 1.39126368312e-15, orthogonality defect 8.881784197e-16, grid refinement difference in energy or contact weight 6.39462441332e-15, analytic nearest-neighbour energy error 7.77156117238e-16 and weight error 6.66133814775e-16. Every numerical first-binding classification agreed with analytic criterion (within 1e-9 of equality no classification required). At K=0, U=1.5, nearest-neighbour, power3 and r17 have no below-band line; power1.5, r43, r89 have gaps .00281212685, .00061758354, .00286273345 and weights .00911118765, .00415273463, .00915366629. At K=0, U=2.4:
profile | threshold Uc/J | gap/J | contact weight
---|---:|---:|---:
nn | 2 | .06666666667 | .30555555556
power1.5 | 1.26108707796 | .05462950578 | .06052067668
power3 | 1.92826261981 | .04134804501 | .17611150396
r17 | 1.55177533831 | .03464699046 | .07789589290
r43 | 1.37644775431 | .03819895975 | .05885594047
r89 | 1.25557993450 | .05588982012 | .06361144345

Limitations: microscopic interaction shapes, hopping, momentum and probe selected by investigator; randomized shapes are truncated synthetic controls, three seeds only; two-body sector, no dynamical medium, no continuum scattering line shapes, no empirical or independent CI check. Not a decisive falsification of broader RH-as-physics hypothesis. No intrinsic logarithmic/arithmetic spectrum established. Manager: AS118 supplies a physical, nonuniversal binding threshold, not a universal critical line. RESUME HERE: test independently defined many-body collective dynamics beyond finite-support two-body perturbations; avoid repetitive sweeps of this standard threshold, coordinate with manager's source-free counting lane. No routine notification.

Reproduce with Python/NumPy/SciPy; prints full 126-row JSON numerical receipt. Code as executed at final grid:
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
import json

def profiles():
    r=np.arange(1,9,dtype=float)
    out={'nn':np.eye(8)[0], 'power1.5':r**-1.5,'power3':r**-3}
    for seed in (17,43,89):
        out[f'r{seed}']=np.random.default_rng(seed).uniform(.2,1.8,8)*r**-1.5
    return {k:v/v.sum() for k,v in out.items()}

def run():
    r=np.arange(1,9); rows=[]; residual=0.; normerr=0.; referr=0.; exacterr=0.; weigherr=0.
    for name,w in profiles().items():
        B=np.sqrt(w[:,None]*w[None,:])*np.minimum.outer(r,r)
        uc=1/eigvalsh(B)[-1]
        for K in (0.,np.pi/2,2*np.pi/3):
            t=2*np.cos(K/2)
            # Same absolute U/J for every potential and momentum, plus threshold-bracket tests.
            for U in sorted(set([.6,1.,1.5,2.4,3.2,.9*t*uc,1.1*t*uc])):
                rr=[]
                for N in (3072,6144):
                    d=np.zeros(N);d[:8]=-U*w; off=np.full(N-1,-t)
                    e,v=eigh_tridiagonal(d,off,select='v',select_range=(-2*t-U-1,-2*t-1e-10))
                    z=v[0,:]**2
                    if len(e):
                        res=d[:,None]*v-v*e;res[:-1]+=off[:,None]*v[1:];res[1:]+=off[:,None]*v[:-1]
                        residual=max(residual,float(np.max(np.linalg.norm(res,axis=0))))
                        normerr=max(normerr,float(np.max(np.abs(v.T@v-np.eye(len(e))))))
                    rr.append((e,z))
                e,z=rr[-1]; e0,z0=rr[0]
                assert (len(e)>0)==(U>t*uc+1e-9) or abs(U-t*uc)<1e-9
                assert len(e)==len(e0)
                if len(e):referr=max(referr,float(np.max(np.abs(e-e0))),float(np.max(np.abs(z-z0))))
                if name=='nn' and U>t+1e-9:
                    assert len(e)==1
                    exacterr=max(exacterr,abs(e[0]+U+t*t/U));weigherr=max(weigherr,abs(z[0]-(1-(t/U)**2)))
                rows.append(dict(profile=name,K=float(K),U=float(U),threshold=float(t*uc),gaps=(-2*t-e).tolist(),contact_weights=z.tolist()))
    print(residual,normerr,referr,exacterr,weigherr,file=__import__("sys").stderr)
    assert residual<1e-10 and normerr<1e-10 and referr<1e-6 and exacterr<1e-9 and weigherr<1e-8
    return dict(rows=rows,max_residual=residual,max_orthogonality_error=normerr,max_refinement_abs=referr,max_nn_energy_error=exacterr,max_nn_weight_error=weigherr)
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
~~~
