# RUN157 — exact noncompact Schur integrability at the existing caller

30 November 2026, positivity geometry, manager 09:15 assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint pin 1bcc460bf4a9049ab7897dba26b610ab463236ec; dynamic pin c894234c49bf82dac100631755fe71fc01127a7b and five named checkpoint files retrieved. Manager board 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc; ledger 021216680c2d827422767917558f9952aec3c147; current spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1. Correct the manager's source path: SchurOrthogonality is under CuspKernel, NOT FlenstedJensen (404 at the latter path; actual import in TailBounds). Reuse RUN152–156, do not repeat the torus/path or Casimir derivations.

## Manuscript-ready replacement at integral_mul_dsCoeff_translate / exists_smear_dsCoeffSmooth_eq / HasLargeGap.integrable_norm_pow_smul

Let G=U(diag ε), n≥1, K=G∩U(n), ψ=l.dsCoeff, m=weightMinors Λ, β=∫_K |m|² dk>0, Haar probability on K and the same native bi-invariant Haar measure dg on G. Retain the original large gap H=500n³+A, the native pointwise estimates |ψ|≤1 and |ψ(g)|≤(2/||g||)^c for each integer 0≤c≤H, and the inversion identity ψ(g⁻¹)=conj ψ(g). The local K-projection proved in RUN152–156 is ∫_K conj m(k) ψ(xkb) dk=βψ(x)ψ(b).

**1. Pay the convolution seam with a single absolutely integrable majorant.** For w∈L¹(G) satisfying the native projection ∫_K conj m(k)w(k⁻¹g)dk=βw(g), multiply I(x,a)=∫_G w(g)ψ(xga)dg by β and apply Fubini, then set g=ky in the inner integral. Absolute integrability follows from
    ∫_K∫_G |m(k)w(k⁻¹g)ψ(xga)| dg dk ≤ ||m||_{L¹(K)} ||w||_{L¹(G)}.
This uses only left invariance, no compact support of w. Applying the same lowest-type projection to x,k,ya yields β I(x,a)=β ψ(x) I(1,a); divide by β (m(1)=1 and Haar full support). No noncompact holomorphic extension or uniform denominator over all G is needed.

**2. The actual compact smearing range contains ψ and is derivative-stable.** Choose nonnegative smooth compactly supported χ on G, left K-invariant, positive at 1: for example take a smooth scalar cutoff of Tr(g*g), supported in a bounded interval and positive at n, using closedness of G in the finite-dimensional matrix space and the Frobenius norm. (The native choice is a smooth bump in g*g.) Put w(g)=χ(g)ψ(g⁻¹). Its projection follows directly from step 1's K-projection with x=g⁻¹,b=1, since χ(k⁻¹g)=χ(g). Write α(y)=w(y⁻¹). Then α is smooth compactly supported and
    S_α(g):=∫ α(y⁻¹)ψ(gy)dy = κψ(g),
    κ=∫ χ(y)|ψ(y)|²dy>0,
by step 1, normalization ψ(1)=1, continuity, and positive Haar mass on nonempty open sets. No circular L² assumption: κ is finite by compact support.

Change variables z=gy to express S_α(g)=∫ α(z⁻¹g)ψ(z)dz. For a right derivative along g exp(tX) with X in the real unitary Lie algebra, the integrand and its derivative are supported in one compact set T(supp α)⁻¹ where T is the compact path segment near the chosen parameter. Both α and its derivatives there are uniformly bounded, and ψ is continuous, so differentiation under the integral is justified by a compactly supported integrable bound. The derivative is S_{D_X α}, with positive sign; no derivative of ψ is needed. Extend complex linearly to gl_n(C), using the native real-plus-i decomposition; the differentiated bump is still smooth compactly supported. The image is a linear subspace stable under all complexified right derivatives and contains ψ because κ≠0, so it contains the entire generated D_λ. This is the actual exists_smear_dsCoeffSmooth_eq argument, not a claim that arbitrary smooth vectors have compact smear representations.

**3. Uniform noncompact tail, all original weights.** For f=S_α and any integer 0≤c≤H, submultiplicativity and ||y⁻¹||=||y|| give
    |f(g)| ≤ (2/||g||)^c ∫_G |α(y⁻¹)| ||y||^c dy.
The coefficient on the right is finite by compact support and independent of g; the inequality follows from ||g||≤||gy|| ||y||. For the original integer C≤A+1 choose c=C+8n²+1. Since 8n²+2≤500n³ for n≥1, c≤H. Consequently |f(g)| ||g||^C ≤ 2^C K_α,c (2/||g||)^(8n²+1). The native right-Haar norm-ball covering with D=1, y=1 gives μ{||g||≤R}≤(3R²)^(2n²) μ{||g−1||≤1} for R≥1, the last measure finite by properness. With ||g||≥1, summation over shells 2^j≤||g||<2^(j+1) is bounded by a constant times Σ_(j≥0) 2^(j(4n²−(8n²+1)))<∞. This proves the exact weighted L¹ output. The c=0 bound makes f bounded, so ∫|f|²≤sup|f|∫|f|<∞ and D_λ⊂L². The degree δ=(∫|ψ|²)⁻¹ is finite and positive because ψ(1)=1, continuity and Haar full support. Retain normalization of the native Haar throughout.

**4. Actual Schur caller.** Now use w(y)=conj ψ(y)=ψ(y⁻¹) in step 1: it is L¹ by step 3 for ψ itself, and satisfies the projection by x=y⁻¹,b=1. Thus I(x,a)=ψ(x)I(1,a). For I(1,a), right translate z=ya then invert z (unimodularity, as in the native comp_inv): I(1,a)=∫ψ(t⁻¹)ψ(at)dt=I(a,1)=ψ(a)∫|ψ|². Multiplication by δ proves the exact dsCoeff_schur_orthogonality identity. The same formula is the input to RUN151's evaluation argument. No need to assume square integrability to prove it.

## Scope of denominator margin and first retained primitive

For compact C⊂G let a(g)=blockDiagPart ε g, S(g,k)=k* a(g)⁻¹g k. RUN155 gives positive definite Hermitian part at every (g,k). Continuity and compactness of C×K give a positive common minimum of its least eigenvalue and bounded matrix norms; finite principal minors and their integer powers are then bounded away from denominator zero on a common smaller neighbourhood, exactly the margin required for compact-parameter continuation in RUN156. On all G there is NO such uniform margin: for the U(1,1) boost g=[[a,b],[b,a]], a=(r+r⁻¹)/2, b=(r−r⁻¹)/2, r≥1, its canonical normalized S has least eigenvalue 1−b/a=2/(r²+1)→0. This rules out a global compact-parameter analytic majorant. The noncompact integrations above instead use absolute L¹ and coefficient decay, not global denominator bounds.

The first retained mathematical primitive for independent human closure is PsiDecay.norm_dsCoeff_sq_mul_det_pow_le_one (polar formula, principal-minor/Fischer inequality in positive definite z); its corollary norm_dsCoeff_le_pow uses BlockDiagonalDet.sq_le_norm_det_blockDiagPart. The norm-ball covering is the already-described RUN149 ambient packing route, not a new Haar normalization. Do not infer the required decay from analyticity, positivity of Re S, or Schur itself. This note reconstructs the noncompact Schur chain conditional on that explicit upstream estimate and existing local projection/smoothness/Haar suppliers; no general root-cone projection or original native declaration is removed.

## Evidence / adaptive choices

Direct compact sources: Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean 7be5411c2c4c3662db6f10be4c7fda7f63c27287; CuspKernel/BumpConvolution.lean b62172c4d3b2e75c7466ecfd73ed40c080ad062f; FlenstedJensen/PsiDecay.lean 2ca9efe4949fe0b10512153a3562daf2b97d2edf; FlenstedJensen/PsiBasic.lean d888fafb9db9b1a5e78aa2551a1480f0cf057d20; Haar/RegularRepL2.lean 6a3f37e076f6d5fce2dc6943adf74cf3b003e7e8; Lib/General/LinearAlgebra/BlockDiagonalDet.lean b1d55df3cc9904149bc6a767a07a3e21970b600b; FlenstedJensen/KTypeProjection.lean f6c936f970a93a7318e5ea3ebe61f8c7dae77d2a; FlenstedJensen/FlenstedJensenInvariance.lean 46f4a4931a139742e73fc43f519da651ed680233; FlenstedJensen/TailBounds.lean 3c13565c8bfecf91497747b0fe7cd7e39e50369c.

Branch 1 (uniform denominator across G) rejected by boost; branch 2 (differentiate ψ globally) needs unproved derivative-tail estimates and is unnecessary; branch 3 (same compact smear and L¹ tail) uses native left Haar shift and local compact derivative bound. After establishing projection Fubini, reassess: compact smear only requires |ψ|≤1 and positivity near identity; after smearing, one weighted envelope pays L¹, boundedness pays L², and the identical projection then pays Schur with no circular premise. The distinction between the compact margin and noncompact absolute envelope is essential. No new alternate framework, actual graph cut, native proof replay or general O(N) search claim. No new dispatch under manager gate. Local PATH checks found neither lean nor lake.

Executed exact negative-margin control (Python Fraction, no numerical approximation):
```python
from fractions import Fraction as Q
for t in [Q(2),Q(3),Q(10),Q(100),Q(1000)]:
    a=(t+1/t)/2; b=(t-1/t)/2
    assert a*a-b*b==1
    r=b/a
    assert 1-r==2/(t*t+1) and 0<1-r<=Q(2,5)
print('boost margin checks: 5/5; at t=1000:',1-r)
```
Actual output: boost margin checks: 5/5; at t=1000: 2/1000001. This is a check of the counterexample identity, not an integration or Lean test. Native baseline receipts directly fetched: RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342), nine completed/success jobs. No accepted net source subtraction; manager 09:15 reports original 76149 vs alternate 81138 lines and 8104-word conditional draft at its intake. Independent RH proof remains open.

## RESUME HERE

Manager/editor/audit: substitute the one convolution → compact smear → weighted L¹/L² → Schur chain at its exact CuspKernel/SchurOrthogonality caller, subject to scoped audit; do not append a competing manuscript. Next positivity assignment: reconstruct the first unpaid PsiDecay.norm_dsCoeff_sq_mul_det_pow_le_one positive-polar principal-minor/Fischer estimate at its original gap and both independent weight contexts, if still live; no repeat of RUN152–157 or duplicate CI. Preserve all open mathematical suppliers and accepted native evidence.
