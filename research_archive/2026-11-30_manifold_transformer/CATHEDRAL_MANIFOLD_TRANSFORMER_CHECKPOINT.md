# Cathedral manifold, spectral transformer and Hopf geometry — 2026-11-30

User-directed interactive research checkpoint. Status: CLOSED INTERNALLY for the explicitly defined finite geometric identities below; OPEN for seed-free geometry, historical transformer provenance and physical identification. No canonical gates changed; no existing files replaced. This is not a claim to have executed the full native engine.

## Existing source and continuity
- `cathedral_core/urt.py`: historical scalar controller and native engine factories.
- `docs/NATIVE_URT_FULL_STATE_V2_2026_11_08.md`: full native positive/action-decreasing 190×24 geometry and 64×24 histories on fixed geometry.
- `cathedral_core/native_urt.py`: original source portal and nonlinear KMS/Schur gradient.
- `research_archive/2026-10-16_urt_manifold_photon_koide/URT_MANIFOLD_PHOTON_KOIDE_AUDIT.md`: exact spiral/cotangent transport, not a derived complete five-dimensional physical metric.
- The conversation catalog records “Cathedral Transform Analysis” on 2026-04-05. The chat-reported historical QR basis, four coherent/nine exhaust modes and rail parameter need exact original source recovery; do not conflate this with the new spectral construction.

## Exact finite results
For the existing centered regular icosahedral graph, let X be the 13×3 matrix of unit shell positions with zero center row, A the adjacency with central spokes and 30 shell edges, L=diag(A1)-A. The spectrum is 0(1), 6−√5(3), 7(5), 6+√5(3), 13(1). Thus the lowest four modes and remaining nine split as (1+3)+(5+3+1). X^T X=4I, X^T1=0 and LX=(6−√5)X. Hence the orthogonal spectral projector P4=J/13+XX^T/4 and
```
G = XX^T = 4(P4 - J/13).
```
The Gram matrix determines the original positions up to orthogonal transformation; the spatial rank is three. This construction is equivariant and commutes with the transfer if that transfer is a function of L. It is not a proof that every native Cathedral transfer commutes with L. A basis change alone cannot select a geometry. Golden chord ratio follows from the inner products ±1/√5. Minimum angular separation is arccos(1/√5). With unit sphere radius, 30 pairs each have inner products ±1/√5 and six antipodal pairs. The raw inverse-square pair energy is 39 and inverse-sixth pair energy is 23.53125.

For a closed triangulated genus-zero surface, Euler and 3F=2E give Σ(6−q)=12. Integer squares imply Σ(6−q)^2≥12, equality precisely when all deficits are 0 or 1. At least twelve vertices are then required; the regular icosahedron attains the lower bound with twelve. Minimum frustration followed by minimum vertex count is a proposed selection criterion, not a derivation from the scalar URT. The sphere/topology was assumed. Optimized maximum minimum angular separation cannot increase with N (delete a point), so the earlier apparent 11→12 increase is NOT evidence of global optimization.

The spinor chart z=(exp(iθ1),exp(t+iθ2))/sqrt(1+exp(2t)) covers S³ away from its two limiting circles; completing it with the appropriate phase collapses yields S³. Hopf projection yields S², with |<zi,zj>|²=(1+ni·nj)/2. The inverse overlap-gap repulsion equals 4 times inverse-square chord repulsion. For a regular icosahedron, each oriented spherical triangular face has area 4π/20, and the Bargmann phase has magnitude π/10, total 2π for consistent orientation. This is geometric phase, not a derivation of 15° Cathedral tracks, 30° chromatic spacing, or 3–6–9 vortex physics. Common scalar spiral multiplication followed by normalization leaves projective spinor states unchanged. The chat-proposed T²×R³ manifold identification still needs original provenance; the chart uses only T²×R.

## Local executable regression (run in ChatGPT sandbox 2026-11-30)
Python/NumPy below was executed on explicit coordinates, not on the full native 190×64×24 engine. Observed maximum Gram reconstruction residual 1.9984014443252818e−15; rank 3; X^T X residual 4.440892098500626e−16; angle 63.43494882292201°; pair energies 39.000000000000014 and 23.531250000000004; 20 faces; phase residual 1.6653345369377348e−16. Explicit fail-on-error assertions passed. No GitHub CI result is asserted.

```python
import numpy as np
from itertools import product, combinations
p=(1+np.sqrt(5))/2
x=np.array([np.roll([0,a,b*p],k) for k in range(3)
            for a,b in product([-1,1],repeat=2)]) / np.sqrt(1+p*p)
X=np.vstack([np.zeros(3),x]); G=X@X.T
A=np.zeros((13,13)); A[0,1:]=A[1:,0]=1
A[1:,1:]=np.isclose(G[1:,1:],1/np.sqrt(5))
L=np.diag(A.sum(1))-A
w,U=np.linalg.eigh(L); P=U[:,:4]@U[:,:4].T
print('eigenvalues',w)
print('Gram residual',np.max(abs(G-4*(P-np.ones((13,13))/13))))
print('rank',np.linalg.matrix_rank(G))
print('projector covariance',np.max(abs(X.T@X-4*np.eye(3))))
print('min angular separation',np.degrees(np.arccos(np.max(G[1:,1:]-2*np.eye(12)))))
for s in (2,6):
    print('s, raw energy',s,np.sum((2-2*G[1:,1:][np.triu_indices(12,1)])**(-s/2)))
assert np.max(abs(G-4*(P-np.ones((13,13))/13)))<1e-12
z=np.empty((12,2),complex); z[:,0]=np.sqrt((1+x[:,2])/2)
z[:,1]=(x[:,0]+1j*x[:,1])/(2*z[:,0]); H=z.conj()@z.T
assert np.max(abs(abs(H)**2-(1+x@x.T)/2))<1e-12
faces=[(i,j,k) for i,j,k in combinations(range(12),3)
       if A[i+1,j+1] and A[j+1,k+1] and A[k+1,i+1]]
ph=[abs(np.angle(H[i,j]*H[j,k]*H[k,i])) for i,j,k in faces]
print('faces',len(faces),'phase residual',max(abs(np.array(ph)-np.pi/10)))
assert len(faces)==20 and max(abs(np.array(ph)-np.pi/10))<1e-12
```

## Previous chat numerical claims — retained only as unverified leads
Earlier messages reported 160 repulsive optimizations; 184 dimension/site sweeps; 40 connectivity runs (39 minimum-frustration, one icosahedron); 48 spinor runs (16 twelve-site icosahedra); 100 QR tests (reconstruction 8.58e−16, unitarity 1.24e−15, sector fractions 30.23%/69.77%); a pre-QR condition number 2.81e12; and 300 synchronization trials (100 each in three variants). No corresponding execution artifacts were recovered; these are NOT certified results and must be rerun before use. In particular the earlier claim of executing the 48-run trial is not substantiated. The explicit sandbox check above is separate and does not validate those trials. Repulsion alone cannot favor rank three over higher dimensions without a further law: lower-dimensional configurations embed isometrically in higher dimensions.

## RESUME HERE
Recover the exact April transformer code and earlier manifold definition. Derive, rather than fit, a native interaction that competes with synchronization; use the actual 190/64/24 source and demonstrate the relevant projector embedding before replacing any named operator. Test against alternative dimensions, site counts and topologies without inserting the targets; record seeds, code, results and controls. Keep music, torus and vortex links as hypotheses until derived. Do not divert RH workers. No change to queue, registry, historical transform or canonical physical status in this archival checkpoint.
