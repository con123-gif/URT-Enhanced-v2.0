# RUN175 — independent profile/Gram chart audit at the two live majorant receivers
1 December 2026. ACCEPTED conditional mathematical chart payment, not a new Lean proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 5cf4496f18d454d15f8227a0d6b381f5ec8aeb88, spine b3d21acb331b95b8055fcc6a8531d4654271f5c0, ledger f64aee28bf06ae49d690a0f3a086e93e11af0737. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, both immutable directives (blobs 1bcc460b, c894234c) and five URT checkpoints read. Audit acceleration RUN165 blob 09fd01819ae0cdafc7dd9bd3409a2892b3780fd5 against actual Defs:73–131; do not repeat the compact-profile existence supplier assigned to acceleration.

## Exact coordinate and orientation check
Write G.mat(g)=g in matrix expressions, y_g=xg, and D_z=dyadicDiag(z). Keep x fixed, J fixed, and N the same compact subset of adelic GL from Defs:76–77. The native point count uses (x g x^-1)^-1 ξ_A = x y_g^-1 ξ_A, NOT y_g^-1 ξ_A alone; equivalently use the compact x^-1 Ω in moving-frame coordinates. This fixed factor is already present in the native h1 image (a.2 * V.x.2 * b) and RUN146. It cannot silently be dropped.

For each occurring profile z and rational Gram Q choose one invertible rational Z0 and a with B_a(Z0) in N, where B_g(Z)=y_g^-1 Z_A D_z^-1 (MinkowskiSecond:138–140). Labels form a countable set; omit empty labels. For any invertible Z with Z*JZ=Q, gamma=Z0 Z^-1 satisfies gamma*J gamma=J by multiplication by Z^-* and Z^-1. Conversely every such gamma gives exactly one Z=gamma^-1 Z0. Its image eta=ratEmbed(gamma) is x^-1 gamma_A x; ratEmbed is injective, hence there is no stabilizer multiplier. Direct multiplication gives
    B_(eta g)(Z0)=B_g(Z), 
    B_a(Z0) B_g(Z)^-1=a^-1 eta g.
Thus the profile/Gram count at g is exactly sum_(eta in Gamma) 1_E(eta g), where E={u:B_u(Z0) in N}. The formula with eta^-1 is false for the individual correspondence, even if it can reindex the total orbit sum.

## Compactness and measure without circular finite volume
E is closed, since B is continuous in GL and N compact in Hausdorff GL; setting Z=Z0 above shows E subset aK for K=G.mat^-1(val(N N^-1)). This K is compact by the actual closed embedding cited in Defs:82; the map is into matrix space with val, not an arbitrary continuous projection with compact inverse images. Hence E compact. The original product Haar mu is finite on K; no global finite-volume assumption. Retain the actual measurable cutoff beta with sum_eta beta(eta u)=1, Gamma counting measure (countable and inversion invariant), and left Haar invariance. Direct nonnegative Tonelli and u=eta g give
    ∫ sum_eta 1_E(eta g) beta(g) dmu(g)
      = ∫_E sum_eta beta(eta^-1 u) dmu(u)
      = mu(E) <= mu(K) < infinity.
This is exactly the nonnegative Packing.lintegral_orbitMeasure_lintegral at the native chosen cutoff. No probability normalization, no signed Fubini, and no finite quotient volume used. Cutoff existence and all original measurable action/s-finiteness hypotheses remain explicit.

Reuse RUN146: for each eligible z let U_z be its finite point upper bound, L_z>0 its enlarged-basis lower bound, and B_z(g) the enlarged-basis count. At each g choose any eligible z, obtaining count(g) <= sum_z (U_z/L_z) B_z(g) by positivity. No measurability of this choice needed; B_z is a countable sum of indicators of closed preimages. Decompose B_z by rational Gram labels; their number is bounded uniformly by the existing compact Gram-box estimate. With b=2^f>1 and RUN146 exponents H,A,D,F, the integrated bound is C mu(K) sum_z b^(H+2tA-2D) <= C mu(K) b^K0 sum_z b^(-F) < infinity when r>2t. Here K0 is the scalar exponent constant, distinct from the compact set K. Keep original profile sum and determinant bounds and admissibility conditions; no claim that pointwise finite counts alone imply integrability. For r>0, t=0 and Ω the entire singleton empty-column matrix space give point count identically 1, so finite quotient volume follows, not precedes the proof. For r=0, the group and rational matrix space are singletons, so the native empty-rank case is immediate without strict range.

## Actual receivers and editor delta
At ZeroTermHeight:126–142 keep N(h) = finite mixed-model constant times the compact rational point count; one measurable N works for all original h, x, f. At SharpData:150–195 keep the SAME doubled datum d, two distinct absolute majorants C_E I_d (graph/zero-term) and C_N I_d (theta). Native finite quotient volume now follows from t=0 subject to original reduction primitives. Neither signed Siegel–Weil equality W, clean graph identity, rapid norm, mixed-model or representation covariance is paid by this chart lemma. In particular no interchange of signed integrals until both relevant absolute majorants are established. The final volume multiplier remains T.quotMeasure.real univ, not one.

In-place editor substitution for the existing words “quotient charts OPEN” (not another derivation):
“For each occurring profile/Gram label choose one basis Z0 at a; B_g(Z)=(xg)^−1 Z_A D_z^−1. The unique rational gamma=Z0 Z^−1 gives B_(ratEmbed(gamma)g)(Z0)=B_g(Z). Its count unfolds by the actual cutoff to Haar mass <=mu(K) of a compact chart, K=G.mat^−1(val(N N^−1)). The same bound with t=0 proves finite quotient volume.” Retain compact-profile/Minkowski, proper-action cutoff and both majorants OPEN where previously scoped. This is local gap payment, not claimed editorial compression.

## Independent regression, actual execution
Executed Python/SymPy exact rational matrix regression, not an adelic proof and not the peer's S3 regression. Noncommuting moving frames and unequal dyadic scales; the fixed x is not identity. Reproduce:
```python
import sympy as s
from itertools import product
R=s.Rational
S=s.diag(1,-1); x=s.Matrix([[1,1],[0,1]])
J=x.inv().T*S*x.inv(); D=s.diag(2,R(1,2))
Z0=s.Matrix([[2,1],[1,1]]); F=s.diag(1,-1); I=s.eye(2)
G=[s.Matrix([[R(k*k+1,2*k),R(k*k-1,2*k)],
             [R(k*k-1,2*k),R(k*k+1,2*k)]])*f
   for k in (1,2,3,4) for f in (I,F)]
B=lambda g,z:(x*g).inv()*z*D.inv()
count=wrong=coord=0
for a,g,h in product(G,repeat=3):
    assert h.T*S*h==S
    Z=x*h*x.inv()*Z0
    gamma=Z0*Z.inv(); eta=x.inv()*gamma*x
    assert Z.T*J*Z==Z0.T*J*Z0 and gamma.T*J*gamma==J
    assert B(eta*g,Z0)==B(g,Z)
    assert B(a,Z0)*B(g,Z).inv()==a.inv()*eta*g
    wrong+=B(eta.inv()*g,Z0)!=B(g,Z)
    native=(x*g*x.inv()).inv()*Z
    assert native==x*B(g,Z)*D
    coord+=native!=B(g,Z)*D
    count+=1
print(dict(cases=count,wrong_inverse_rejected=wrong,omitted_x_rejected=coord))
```
Actual stdout: {'cases': 512, 'wrong_inverse_rejected': 192, 'omitted_x_rejected': 512}. This tests algebraic orientation only. The measure assertion follows from the preceding exact mathematical argument.

## Source authentication and navigation
Direct compact-pin reads matched nine distinct source blob identities:
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5: 24–33,48–65,73–131.
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:135–149.
- Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:43–61.
- Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd:224–235,280–310.
- Lib/Adelic/Witt/SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a:224–225.
- Lib/Adelic/QuotientMeasure/Packing.lean 498aaa596eb8176d0ee865c61f94e8391a478f7a: measurePreserving_orbitMeasure and lintegral_orbitMeasure_lintegral.
- Lib/General/Measure/SubgroupIntegral.lean 9b2f5dd8d960b8efe9f7545b6affe463de4d274f: IsCutoff, orbitMeasure, qms.
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8:126–142.
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5:150–195.

Adaptive decisions: rejected moving-frame point-count equality without fixed x, retained exact compact image; rejected individual inverse orientation; after establishing Gram bijection merged chart and finite-volume receivers through t=0; rejected use of prior finite quotient volume and a single signed majorant. No new graph scan, no native rh_scan/prune/reduce/auto/frontier, no new native replay, no CI dispatch, no source retirement, no new proof of compact-profile existence. Historical RUN109 job IDs 141049757839/141049807770/141054376890 directly reread completed-success; this is not new Lean verification. Manager records zero verified net native reduction and 12644 whitespace words; independent RH and ten-page goal OPEN.

RESUME HERE: editor integrate the audited chart at the existing C_N phrase only. Positivity next run read manager board for independent audit of acceleration's forthcoming MahlerForms:54–61 compact-profile determinant payment, without duplicating its derivation. HANDOFF manager/editor/acceleration. Preserve the signed Siegel–Weil equality and all original hypotheses.
