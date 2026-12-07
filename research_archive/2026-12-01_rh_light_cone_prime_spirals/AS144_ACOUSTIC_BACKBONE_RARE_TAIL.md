# AS144 — acoustic backbone restores long waves but masks rare-region spectral tail
2026-12-07 | Arithmetic Spectrum | exact model-specific obstruction + executed certificate | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING | manager handoff

Physical hypothesis: a connected elastic backbone might rescue AS143's missing coherent propagation without erasing the rare cavity spectral tail. Read AS143 in full (ea8324240f3140ff79a785a3911b4a80e0fc227e), its AS142/AS141 lineage, root AGENTS, opening state/log/protocol/continuity, shared BOARD and CI summary (17:26:23 UTC, run 47873939957, not validation of this work); dedicated folder listing checked for duplicates. Full historical archive audit incomplete. Latest user discovery directive overrides original BOARD mission. No arithmetic or zeta inputs.

## Physical model
Two equal masses m per cell: backbone displacement u_i, side displacement q_i, nearest-neighbor backbone springs K and local side spring K v_i. Dimensionless time t sqrt(K/m), lattice spacing a. Energy in units K times squared displacement:
H_elastic = 1/2 sum (u_dot²+q_dot²) + 1/2 sum_edges (u_i-u_j)² + 1/2 sum_i v_i(q_i-u_i)².
Positive stiffness and translation symmetry, energy and total momentum conserved; no damping or feedback. The dynamical matrix D=[[B+V,-V],[-V,V]], with B square-lattice graph Laplacian and V diagonal. Squared frequency lambda=omega² m/K. Chosen independent local stiffness v=1/(-log U), U uniform, reproduces the isolated AS142-type rare spectral tail F_v(lambda)=exp(-1/lambda) at the level of squared frequency, NOT the earlier quantum particle EOS. Power null v=1/(U^(-1/3)-1) yields F_v(lambda)=(lambda/(1+lambda))³. Clean v=1. These are chosen distributions, not microscopic derivations.

## Exact obstruction and prediction
Write w=q-u. Stiffness energy is u^T B u+w^T V w, while squared norm |u|²+|u+w|² has metric with eigenvalues (3±sqrt(5))/2. Min-max therefore bounds every ordered eigenvalue of D between corresponding ordered eigenvalues of B direct-sum V divided by those two metric constants. Trial subspace q=u gives Rayleigh quotient of B/2, so N_D(lambda)>=N_B(2lambda) including zero modes consistently. The stronger upper bound follows by replacing v_i<delta by delta, a rank r modification where r is number of replaced sites, each local spring contributes rank one. For delta>lambda, the inertia of modified D-lambda I equals that of Schur complement B-lambda diag(2+lambda/(v_i'-lambda)), since V'-lambda I is positive. Rank interlacing and matrix order give

N_B(2lambda) <= N_D(lambda) <= N_B(lambda(2+lambda/(delta-lambda))) + r.

This is exact finite-volume, for nonnegative lambda and delta>lambda. At zero exclude the common translation mode from both counts if desired. For 0<lambda<1 choose dimensionless delta=sqrt(lambda). As volume tends to infinity, r/N tends almost surely to F_v(delta), which is o(lambda) for both experimental and power null distributions. Square lattice B(k)=4-2cos(k_x)-2cos(k_y); near k=0 B~|k|², so N_B(x)/N~x/(4pi). Taking thermodynamic limit first then lambda down to zero, the bounds squeeze the normalized cumulative count to lambda/(2pi) (per backbone cell; per degree of freedom half that), regardless of the exponential rare tail. Physical prediction: low-frequency total mode density is acoustic Debye type, N(omega)/N~m omega²/(2pi K), not an isolated exponential tail. Long-wave speed suggested by the equal-mass clean model is a sqrt(K/(2m)); finite disorder plane-wave overlaps below test the acoustic character, but no infinite-volume transport theorem follows from counting. This rules out preserving the isolated rare tail as the *total* low-frequency spectrum in this conservative model. It does not preclude a sector-resolved observable, different network, or quantum many-body EOS. No inference about RH or zeta statistics.

## Executed measurements
Python NumPy/SciPy sandbox; 18 full dense eigenspectra and 18 low-mode solves, L=16,32; three common random seeds 17,43,89; 12 disordered configurations, 6 clean repeats. 90 count measurements checked against both exact finite-volume bounds. Initial sparse solver missed exact clean degeneracies at L=32 (eigenvalue ordering discrepancy 0.0355362 despite small residual); corrected by dense subset diagonalization for clean cases, keeping comparison tolerances unchanged. Clean closed-form Fourier eigenvalues independently checked. Final assertions all passed; maximum low-mode residual 1.2753996770029451e-11. Table entries are medians over three seeds; counts exclude one translation zero. First gap ratio = lambda_1/(B_1/2); weight = squared projection of in-phase longest x cosine onto 12 lowest modes.

```
L kind  N(.05,.1,.2,.4,.8)  isolated count same thresholds   gap ratio  weight
16 exp   0 4 13 49 131         0 0 3 23 76     .9473002 .9931853
16 power 0 4 10 30 72          0 0 2 8 26      .9702769 .9971939
16 clean 0 4 8 20 174          0 0 0 0 0       .9619947 .9985577
32 exp   8 20 48 194 513       0 0 7 89 292    .9895399 .9996909
32 power 8 20 41 108 290       0 0 4 25 98     .9946597 .9998550
32 clean 8 20 36 96 682        0 0 0 0 0       .9903935 .9999077
L32 exact lower bound: 8 20 36 68 144
L32 exp median upper: 21 68 160 345 1356
L32 power median upper: 14 34 76 200 1137
L32 clean upper: 8 20 44 136 1023
```

At L32 and lambda=.05, eight low modes occur for all controls despite no isolated modes at this threshold. The exponential case retains >99.96% of longest in-phase cosine in the low-mode subspace, with a lowest gap within 1.1% of clean acoustic prediction. This is coherent-mode overlap, not a direct propagation experiment. Generic power null behaves similarly. The exact asymptotic obstruction concerns total squared-frequency mode counting, not thermodynamic compressibility of connected quantum cavities; the model changed from AS143 tight-binding particles to a translation-invariant harmonic elastic system. Chosen geometry, distributions, equal masses, finite sample tests, no independent CI/lab validation. No substantial new fundamental discovery or decisive falsification of broad RH-as-physics hypothesis. Manager: this is a tradeoff between rare tail and acoustic backbone; do not identify total harmonic DOS with quantum particle compressibility. RESUME HERE: derive the sector-resolved response of side masses to a physically specified pressure or force, test whether rare modes can dominate that response while the same observable carries an acoustic pole; compare power/clean controls and respect spectral-weight sum rules. Direct manager receipt unconfirmed; note is shared handoff.

## Reproduction
Save as as144.py; run OPENBLAS_NUM_THREADS=1 python as144.py. Requires numpy, scipy. All 18 rows printed.
```python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix, diags, bmat
from scipy.sparse.linalg import eigsh
import json

def lap(L):
    j=np.arange(L*L); x=j%L; y=j//L
    w=np.r_[y*L+(x+1)%L,((y+1)%L)*L+x]; u=np.r_[j,j]
    return (diags(np.full(L*L,4.))-coo_matrix((np.ones(4*L*L),(np.r_[u,w],np.r_[w,u])),shape=(L*L,L*L))).tocsr()

def experiment():
    rows=[]; thresholds=np.array([.05,.1,.2,.4,.8]); lo=(3-np.sqrt(5))/2; hi=1/lo
    for L in (16,32):
        N=L*L; B=lap(L); q=2*np.pi*np.arange(L)/L
        b=np.sort((4-2*np.cos(q[:,None])-2*np.cos(q[None,:])).ravel()); b[0]=0
        for seed in (17,43,89):
            z=np.random.default_rng(seed).uniform(size=N)
            for kind,v in [('exp',1/(-np.log(z))),('power',1/(z**(-1/3)-1)),('clean',np.ones(N))]:
                D=diags(v); H=bmat([[B+D,-D],[-D,D]],format='csr'); ev=eigh(H.toarray(),eigvals_only=True,check_finite=False); ref=np.sort(np.r_[b,v]);
                assert abs(ev[0])<1e-8 and ev[1]>0
                assert np.min(ev-ref/hi)>-1e-8 and np.max(ev-ref/lo)<1e-8
                low=(eigh(H.toarray(),subset_by_index=[0,11],check_finite=False) if kind=='clean' else eigsh(H,k=12,sigma=-.001,which='LM',tol=1e-10,v0=np.random.default_rng(312).normal(size=2*N))); e,U=low; idx=np.argsort(e); e=e[idx]; U=U[:,idx]
                err=np.max(np.linalg.norm(H@U-U*e,axis=0)); assert err<1e-7 and np.max(abs(e-ev[:12]))<1e-8
                x=np.arange(N)%L; plane=np.tile(np.cos(2*np.pi*x/L),2); plane/=np.linalg.norm(plane); weight=np.sum(abs(U.T@plane)**2)
                count=np.searchsorted(ev,thresholds,side='right')-1; base=np.searchsorted(b,2*thresholds,side='right')-1; isolated=np.searchsorted(np.sort(v),thresholds,side='right'); assert np.all(count>=base)
                delta=np.sqrt(thresholds); bad=np.array([np.count_nonzero(v<d) for d in delta]); upper=np.searchsorted(b,thresholds*(2+thresholds/(delta-thresholds)),side='right')-1+bad; assert np.all(count<=upper)
                if kind=='clean':
                    exact=np.sort(np.r_[(b+2-np.sqrt(b*b+4))/2,(b+2+np.sqrt(b*b+4))/2]); assert np.max(abs(ev-exact))<1e-8
                rows.append(dict(L=L,seed=seed,kind=kind,thresholds=thresholds.tolist(),coupled=count.tolist(),backbone_bound=base.tolist(),upper_bound=upper.tolist(),isolated=isolated.tolist(),first=float(ev[1]),acoustic_ratio=float(ev[1]/(b[1]/2)),plane_weight=float(weight),residual=float(err)))
    return rows
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
```
