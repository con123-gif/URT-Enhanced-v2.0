# V1 — exact finite-coupling ground-state transition and isolated tangency in the neutral native word graph

Run 20261214T050415Z. Conditional mathematics for R/M/B/H. No measured inputs, fitted parameters, historical Delta or desired coupling inserted. No physical gate promotion. RH archives, original sources and schedules untouched.

## Scope and provenance
Manager R040705Z REPORT e2628f78d16a183e2752de6c60f50871c7065aa8 and CROSSWALK e55081de7de504cb5da9b71a7f36beda055625eb instruct independent finite-coupling selection, then T Gauss/E threshold, older A4/P8 KL slabs. Read latest V040913Z report 0e036e20190cd1e4bf8984709a0734875afbc0d1 and verified all 8 prior private manifest entries; prior public word.py SHA256 ec4b18fdf866f7d1053a322dd1c2df33c1a78d5f5aa83c8ed596337554800ac5. Latest H043857Z/T044026Z reports consulted; their canonical oscillator number detector and quantum compact links differ from fixed-center word Hamiltonian. STATE 80df5766b5b8924479e75ddc05cd3e01ee70f71f, RESEARCH_STATE, PROGRAMME, registry and Dec9 allocation 684fe61c3156e679f01bcf4f026477f2d08875a2 fetched; long aggregate displays partly truncated. All seven named Dec8 private ZIPs and both Dec9 assets materialized; principal reports, excitation opening pp1–2 and replay README inspected. No exhaustive historical replay or private source bytes republished. Original Q101/Q124/Q125 public source pins are in V040913Z report; code uses its independently reconstructed Q101/Q125 exact word geometry, not target data. Upstream all-five 190/H64/24 architecture is not replaced by this reduced fixed-center sector.

## 1. Independent finite-coupling Schur reduction
Native current J reconstructed from exact icosahedral face geometry with Q(sqrt5) integer-pair arithmetic; 222 words at the specified barrier, 30/120/72 contact layers. Let d=sqrt5-1, H(e)=diag(0,d,2d)+e iJ, an explicit conditional combination of contact and neutral current, not a selected full native Hamiltonian. Layer phases make the nearest-layer blocks real B,C (signs immaterial to the squared middle terms). Let A=B^T B and D=C C^T, on middle 120. For negative eigenvalue -x, x>0, eliminate outer layers exactly:
    M(x)=(d+x) I-e^2(A/x+D/(2d+x)).
Set r=x/(2d+x), T(r)=A+rD. Lowest eigenvalue -x is the unique root x(d+x)=e^2 lambda_max(T(r)), because M strictly increases in Loewner order from a negative direction to positive definite; the kernel preserves multiplicity. e=0 separate, 30-dimensional zero ground layer. For e != 0, x and r strictly increase with |e| by this same monotone pencil (at any root increasing e makes its quadratic form negative). This does not select e.

Independently reproduced P10 top ground projector via triangle incidence X, P10=I-X^T(XX^T)^-1 X. k=384/5. P10 B D B^T P10 satisfies (N-86016 P10/25)(N-90112 P10/25)=0 and both eigenspaces rank5. The larger fourth-order coefficient n=90112/25 wins the energy correction E=-k e^2/d+(k^2-n/2)e^4/d^3+O(e^6). Both are irreducible A5 quintets: exact traces for rotation orders 1,2,3,5 are (5,1,-1,0), inversion traces -5,+5 respectively. The proof enumerates all 60 proper rotations and inversion, and verifies invariance of both projectors and A,D. This independently reproduces R's weak-coupling selection, not a unique ray.

## 2. New all-sector exact PSD certificates
All eigenvalues of this A5- and inversion-equivariant pencil appear in restrictions to either a C5 subgroup fixed space or the common all-five A4 subgroup fixed space. Indeed by averaging standard A5 characters, fixed-space dimensions for irreps (1,3,3',4,5) are C5:(1,1,1,0,1), A4:(1,0,0,1,0). In each parity, disjoint orbit sum/difference columns V give the exact Gram congruence V^T(zI-T)V; positive pivots and Schur complements in Q(sqrt5) certify PSD and nullity. If all remaining diagonals vanish, PSD requires the remaining matrix to be identically zero, explicitly checked. This covers every eigenspace; no grid, floating spectrum or assumed degeneracies.

Define L=384(3+sqrt5)/5, r_c=7-3sqrt5, r_0=(3sqrt5-5)/10, z_0=192/5+576sqrt5/25.
The verified nullities for PSD (LI-D, L r_c I-T(r_c), z_0 I-T(r_0)) are:
    C5 even dim12 (1,2,1)
    C5 odd  dim12 (0,0,1)
    A4 even dim6  (1,1,0)
    A4 odd  dim4  (0,0,0)
On the orthogonal complement of ker(LI-D) each restriction also certifies 384I-D strictly positive, with dimensions 11,12,5,4 respectively. Thus globally D has a simple invariant singlet top eigenvalue L, all remaining eigenvalues strictly below 384, and T(r_c)<=L r_c I. Because A is PSD, evaluation on the top D vector forces A v=0; the singlet is an eigenvector of T(r) with eigenvalue Lr for every r. At r_c the selected quintet also has eigenvalue Lr_c, by exact quartic substitution. The subgroup nullities and its known irreducible A5 type imply no other eigenvectors at that value: kernel dimension six (1+5).

For all r>r_c, T(r)=T(r_c)+(r-r_c)D implies the singlet is the unique maximum and the middle spectral gap is at least (r-r_c)(L-384)>0. For r<r_c, the non-singlet vector in the r_c kernel has D expectation strictly below L, hence Rayleigh quotient strictly above Lr. This proves the singlet cannot be the ground state at any lower r. Consequently in the original conditional H(e), exact critical value
    e_c^2=5/192-5sqrt5/1728,
    |e_c|=0.13989840086686042...
and crossing energy -x_c=-(4-4sqrt5/3).
For every |e|>|e_c| the unique singlet ground energy is
    E=(3d-sqrt(d^2+4 e^2 L))/2.
This branch has no ground-layer component because B v=0. For all lower nonzero |e| it is not the ground; at |e_c| degeneracy exactly 6. This global high-coupling theorem is stronger than a sampled crossing; no claim of selected physical coupling or unique vacuum in the low region.

An explicit full-H ground gap bound for |e|>|e_c| follows from M(x). At ground root x, the second eigenvalue of M is >= e^2 (r-r_c)(L-384)/x. On [x/2,x], ||M'|| <= K=1+e^2(4k/x^2+L/(2d+x/2)^2), k=384/5. Schur inertia and the Lipschitz bound exclude any other full-H eigenvalue within min(x/2,e^2(r-r_c)(L-384)/(xK)) above the ground. The bound need not be sharp.

## 3. Exact tenfold tangency below the singlet transition
A joint cyclic Krylov construction on A,D generated from a single nonzero B^T u of each ground quintet closes in dimension 4; exact matrix intertwining V a=A V, V d=D V verified. Characteristic polynomials printed by proof.py; at r_0 each has a simple common root z_0. Inversion exchanges sign between ground and middle via J; each block carries its A5 quintet through equivariant lifts. The all-sector PSD/nullity tests above imply exactly these two quintets are maximal there, total degeneracy 10, no singlet or other type. Both analytic eigenvalue branches have slope 384/5+128sqrt5/5. Their curvatures are respectively
    19456/33+3072sqrt5/11
    104320/199+146560sqrt5/597
difference (429184+221824sqrt5)/6567>0.
Thus the selected quintet is strictly above the other on both punctured sides sufficiently close to r_0, not a parity-switching crossing. Other types are separated at r_0 by finite-dimensional continuity. M transforms the degeneracy to
    e_0^2=-25/864+5sqrt5/288,
    |e_0|=0.09942554714049183...,
    E_0=-(2-2sqrt5/3).
No physical meaning attached to the decimal proximity of any historical rail. In an auxiliary symbolic attempt, resultant of the two cyclic quartics has factor (r-r_0)^2, plus a sextic with additional roots; full lower interval branch ordering not yet certified. Do not infer no other tangencies from this result.

## 4. Reproduce, attempts, register
Fetch ../20261214T040913Z/REPLAY.tar.xz.b64, decode with base64 -d and extract tar -xJf; copy word.py adjacent to current proof.py and gap.py. Verify word.py SHA256 above. Python3 NumPy/SymPy/NetworkX. Run OPENBLAS_NUM_THREADS=1 python -u proof.py and OPENBLAS_NUM_THREADS=1 python -u gap.py. Both final tests passed, stdout is deterministic exact rational/field output. The public code has nonfunctional comment/semicolon differences from private replay; read back both public files. Prior exploratory code reproduced n and cyclic polynomials, attempted full subgroup characteristic factorization but hit tool execution timeout, then used materially different exact Schur PSD route. A streaming launch was unavailable; synchronous optimized integer-pair/Gram proof completed. Exploratory code and output preserved privately. No numerical precision or experimental comparisons required for certificates; integer products have small entries on this finite graph. No claim of full v61, charged counterpart, finite-g portal or cosmological ground state. No manager validation yet.

Pickup 05:04:15Z, last new executable 05:14:50Z (~635s wall proxy including source retrieval, coding and execution, not independent measurement of active minutes or 80% fraction). No padding; report/publication afterward. T Gauss and older A4/P8 KL slabs retained for next rotation.

Register M1-TWOHOP-FINITE-NEUTRAL / R1: M/R/B own, V checker. Weak splitting, exact high-gain transition and lower tangency now independently certified; next exact all-sector lower-interval comparison (fixed subgroup quartics, resultants and Sturm isolations), charged finite-coupling analogue with certified SU2 entries, physical relative gain and joined v61 vacuum/pole. Closure: proof of ground type/multiplicity and gap on whole conditional parameter domain, then independently derived relative gain, charge and physical pole in original common action. T1-GAUSS and E1 threshold remain separate canonical/rotating models; do not identify their detector populations with fixed-word occupancies. No physical breakthrough, no notification.
