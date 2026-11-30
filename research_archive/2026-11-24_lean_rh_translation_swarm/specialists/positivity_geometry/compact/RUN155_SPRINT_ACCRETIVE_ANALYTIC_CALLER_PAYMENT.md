# RUN155 — pay the analytic and covariance premises at the actual accretive splitting caller

30 November 2026, positivity geometry; manager 07:12 assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint pin 1bcc460bf4a9049ab7897dba26b610ab463236ec; board d7df1201eefa2a71d914173a955836ee761a124a; spine 134f9443b6a925068df117fb40c928f5476345c2; ledger 3e0b0ddbb33da08a50a69986d154d6db8cbe2d4e. Reuse RUN153 (82f2d8446d19d1e61c6c794eade02b8424a4c143) and RUN154 (blob 18495ef0b1dcd8d97e45b0b1fcf8084a797b43a9); no repeat interval count. Five URT checkpoints consulted.

## Manuscript-ready replacement at FlenstedJensenInvariance.lean 67–116 and 33–43

Let m_w(X) be the native finite-support product of principal minors on I_t={i:w_i>=t}, divided by det X for t<=0. Let K be the block unitary group of probability Haar, l an original HasGap parameter, μ=paramAddRho l, Λ=lowestKType l. RUN154 establishes both dominance conditions in order -l, retaining HasGap in the full caller.

**Minor covariance, now elementary at this context.** For a block-diagonal invertible upper Borel matrix B in an injective order o, w K-dominant in o, if i is outside I_t and j inside I_t in the same sign block, w_i<w_j forces o_j<o_i; hence B_ij=0. Different blocks give zero directly. Thus (XB)_{I_t,I_t}=X_{I_t,I_t} B_{I_t,I_t}. The determinant of the second factor is its diagonal product, since it is triangular in the induced order. Also det(XB)=det X det B. Multiplying the normalized factors gives exactly
    m_w(XB)=m_w(X) ∏_i B_ii^{w_i}.
Transpose proves the left opposite-Borel version (no conjugation of the diagonal character). This does not divide by any possibly zero principal minor of X; only det X must be nonzero. The threshold count uses the same finite range as RepresentationDefs.weightMinors, with all factors outside it equal to 1.

**Exact inversion orientation (clarifies RUN153's ambiguous wording).** For invertible X, Jacobi's complementary principal-minor identity gives det((X^-1)_{I,I})=det(X_{I^c,I^c})/det X. It follows first by the block inverse/Schur determinant on the dense open set where the complementary principal block is invertible, then by continuity on GL_n. For -w at threshold t the complementary set is I_{1-t} for w; the full determinant normalizer changes side because t<=0 iff 1-t>0. Consequently m_{-w}(X^-1)=m_w(X), NOT its reciprocal. For unitary k, m_w(k^-1)=conj(m_w(k)) by conjugate transpose. At the actual source denominator X=k^-1 a^-1 g k, substitution gives m_{-μ}(X)=m_μ(k^-1 g^-1 a k), as in RUN153's displayed integrand.

**The first analytic premise, compact differentiation, is paid without a global growth estimate.** The admissible domain consists of block-diagonal a with g^-1 a accretive (the original a^-1 g accretive is equivalent by Re(M^-1)=M^{-*}Re(M)M^-1). Both a,g are invertible under the original premise. At each fixed admissible a0, the positive Hermitian part of g^-1 a0 has smallest eigenvalue δ>0 (empty matrix case is constant). For every k∈K and every principal subset I, the restriction of Re(k^-1 g^-1 a0 k) to I is >=δI. Cauchy–Schwarz gives ||M_I v||>=δ||v||, hence |det M_I|>=δ^{|I|}, including empty determinant 1. Thus all principal denominators stay nonzero. All other denominators in the rational products are full determinants of invertible a or k. Finite products, continuity and compactness of K provide one sufficiently small complex neighbourhood of a0, and one of x=1 for kx, valid uniformly for all k. On smaller closed polydiscs the rational expressions and their derivatives are uniformly bounded. Integrate the locally uniformly convergent holomorphic Taylor series (Cauchy estimates on a larger polydisc, Haar finite) term by term. This proves the complex derivative/interchange for both Φ(a,k) and P_ij(kx) required by lines 70–75 and 89–93, and is not an application of noncompact dominated convergence. In particular, differentiating right invariance only along real skew-Hermitian directions is legal; complex linearity then extends the vanishing derivative to all block matrices. No Haar change of variable by a nonunitary matrix is made.

**Substitute RUN153 and RUN154 in the same caller.** Define Φ=m_Λ(ak)m_Λ(k^-1)/m_μ(k^-1 g^-1 a k), Y=(ak)^-1 X k for a block direction X, S={(i,j):ε_i=ε_j,l_i<l_j}. The just-proved covariance gives the complementary derivative diag(Λ−μ) and the opposite-Borel transformation on S. Use RUN153's exact conjugation entry Y_ij+t(Y_ii−Y_jj)−t²Y_ji. Differentiating ∫Φ(a,kx)Y_ij(a,kx) dk at x=1 along E_ij gives
    ∫[Y_ij ∂_ijΦ+(Y_ii−Y_jj)Φ] dk=0.
The root-incidence identity Σ_S(Y_ii−Y_jj)=Σ_i(Λ_i−μ_i)Y_ii cancels the diagonal derivative, with RUN154 supplying the two dominance orientations. Thus D_a∫Φ dk=0. The admissible set is convex in a (Re(g^-1 a)>0 is linear), so integrate on its straight segment. Divide by the same β=∫|m_Λ(k)|²dk, positive since m_Λ(1)=1, continuity and full support of probability Haar. This is the original flenstedJensen_eq_of_accretive with arbitrary g and original HasGap, not a unitary-only weakening.

**Pay the canonical-splitting analyticity used immediately downstream at 33–43.** For g∈U(diag ε), write g=[[A,B],[C,D]] in the two sign blocks. From gJg*=J obtain AA*−BB*=I, DD*−CC*=I, AC*=BD*. Thus A,D invertible, T=A^-1 B=C*D^{-*}; with a=blockDiagPart g,
    a^-1 g = [[I,T],[T*,I]],    I−TT*=A^-1 A^{-*}>0.
Its quadratic form is x*(I−TT*)x+||y+T*x||², hence strictly positive. This is the precise canonical accretivity used by the source simp, including empty blocks. For any analytic a(x) with a(g)=blockDiagPart g, the same compact-neighbourhood argument gives holomorphy of the normalized integral at g, without assuming x itself unitary nearby. This proves the local analytic family and coefficient analyticity at the source's arbitrary integer parameter scope (no HasGap needed for this analyticity part). The normalization is positive for every integer weight by the same identity-neighbourhood argument.

## Scope, adaptive choice and evidence
Direct compact source: Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean 46f4a4931a139742e73fc43f519da651ed680233 (33–43, 67–116, dsCoeff_eq_flenstedJensen); RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea; Holomorphic/MinorEquivariance.lean 062b3ebed0519f48edeb7853533ed8ccdda4370a; FlenstedJensen/PsiBasic.lean d888fafb9db9b1a5e78aa2551a1480f0cf057d20; KTypeProjection.lean f6c936f970a93a7318e5ea3ebe61f8c7dae77d2a, integral_conj_weightMinors_mul_dsCoeff. This pays the splitting and local analyticity suppliers, not all of KTypeProjection's analytic-path and torus factorization argument. No new representation existence or infinite-volume integration is inferred.

Adaptive selection: start at lines 76–80, replace dominance by RUN154 and merge both same-order minor covariance uses into the threshold-stability identity. This leaves the derivative interface at 70–75/89–93. Reject trying to import global coefficient integrability (unnecessary on compact K) and direct complex unipotent Haar invariance (false premise). Positivity gives a common local denominator bound and eliminates separate convergence conditions. After that, propagate the same local analytic argument to lines 33–43, where the only extra premise is positivity of the canonical splitting; block Schur complement pays it. The next remaining distinct analytic supplier in KTypeProjection is the actual analytic path and uniform torus factorization near its identity endpoint, not another splitting proof. No full native graph traversal in this run; no rh_scan/prune execution, no new Lean replay or literal net-negative patch. This is a human caller substitution, not a global dependency removal.

Exact regression executed in local Python 3 / SymPy 1.14.0, seed 155, script SHA256 33ee270f810b6cd8ac61ac791437d3efcb92784b2868a55017482f42ab02cdf9:
```python
import sympy as s
from itertools import product
from random import Random
R=Random(155)
def minor(X,I): return X.extract(I,I).det()
def wm(X,w):
    d=X.det(); assert d!=0
    z=s.S.One
    for t in range(min(0,min(w))+1,max(0,max(w))+1):
        I=[i for i,v in enumerate(w) if t<=v]
        z*=minor(X,I)/(d if t<=0 else 1)
    return z
def char(B,w): return s.prod(B[i,i]**w[i] for i in range(len(w)))
cov=jac=0
for trial in range(120):
    n=4; eps=[1,-1,1,-1]; o=list(range(n)); R.shuffle(o)
    w=[0]*n
    for e in (1,-1):
        I=sorted((i for i in range(n) if eps[i]==e),key=lambda i:o[i]); a=sorted([R.randrange(-3,4) for _ in I],reverse=True)
        for i,v in zip(I,a): w[i]=v
    while True:
        X=s.Matrix(n,n,lambda i,j:R.randrange(-3,4))
        if X.det()!=0: break
    B=s.Matrix(n,n,lambda i,j:R.randrange(-3,4) if eps[i]==eps[j] and o[i]<o[j] else (R.choice([-3,-2,-1,1,2,3]) if i==j else 0))
    assert wm(X*B,w)==wm(X,w)*char(B,w)
    assert wm(B.T*X,w)==char(B,w)*wm(X,w)
    cov+=2
    assert wm(X.inv(),[-v for v in w])==wm(X,w);jac+=1
# exact J-unitaries, composed noncommuting rational boosts and block rotations
n=4;J=s.diag(1,1,-1,-1); count=0
for trial in range(60):
    G=s.eye(n)
    for _ in range(6):
        i=R.randrange(2);j=R.randrange(2,4);r=s.Rational(R.choice([-3,-2,-1,1,2,3]),5)
        H=s.eye(n);H[i,i]=H[j,j]=(1+r*r)/(1-r*r);H[i,j]=H[j,i]=2*r/(1-r*r);G=G*H
    assert G*J*G.T==J
    A=G[:2,:2];B=G[:2,2:];C=G[2:,:2];D=G[2:,2:];T=A.inv()*B
    M=s.diag(A,D).inv()*G
    assert D.inv()*C==T.T
    assert s.eye(2)-T*T.T==A.inv()*A.inv().T
    assert M==M.T and all(M[:i,:i].det()>0 for i in range(1,5));count+=1
assert wm(s.Matrix([[2]]).inv(),[-1])==2!=s.Rational(1,2)
print(f'covariance={cov} Jacobi={jac} positive_splitting={count} scalar_wrong_reciprocal_rejected=1')
```
Output: covariance=240 Jacobi=120 positive_splitting=60 scalar_wrong_reciprocal_rejected=1. These finite exact checks are of matrix identities, not proofs of analytic convergence or Lean verification.

All three accepted native workflow job lists directly reread: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342): nine completed/success. No new native dispatch (manager gate), no new kernel proof, no retirement. Manager 07:12: 7551-word conditional spine, original 76149 vs alternate 81138 code lines, zero accepted subtraction, A1–C3 OPEN and D/E conditional. The deadline has passed without an independent ten-page proof.

## RESUME HERE
At the manager-approved next cycle, inspect the actual KTypeProjection.lean call to eventually_exists_torus_entire_factor and exists_analytic_path, preserving the same parameter, compact variables, accretivity and constant-term conditions. Determine whether RUN152's specialized lowest-weight path already pays this exact supplier or whether a gap remains; no duplicate proof. Editor/audit: insert the above compact analytic and minor-covariance payment at RUN153/RUN154's actual caller after scoped review; retain all native baselines and broader open obligations. No canonical file, workflow, schedule or other lane modified.
