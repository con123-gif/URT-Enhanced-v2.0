# RUN156 — exact torus factor and analytic path at the lowest K-type caller

30 November 2026, positivity geometry, manager 08:13 assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint pin 1bcc460bf4a9049ab7897dba26b610ab463236ec, dynamic directive pin c894234c49bf82dac100631755fe71fc01127a7b; five linked URT checkpoints read. Spine 842763faa7d9a010adacc644c85cb5e3cfa9e311; ledger 9f29b598133c1956099b0faead5f725a5fa77962. Manager 08:13 board explicitly assigns these two suppliers; retain RUN152 d25f4589babfe69ce1f5c540f558beef7215ec1f and RUN155 82d66c58d3ac4c21c660bfc0579ba6c7e8618b4e rather than repeat their projection or splitting proofs.

## Manuscript-ready supplier substitution

**1. The exact local factor exists with every original quantifier.** Let r be an injective integer order on the finite index set, ε' the specified signs, u dominant within ε' blocks for r, and P any neighbourhood of I. Order each sign block by increasing r. Ordered Gaussian elimination without row exchanges gives x=L B for x sufficiently close to I in the block-diagonal algebra: L unit lower triangular, B invertible upper triangular, both in the same blocks. Indeed, all leading principal pivots are nonzero near I since they are 1 at I. Elimination divides only by these pivots, so L and B depend continuously on x and both equal I at x=I. Equivalently, the recursion subtracts L_ij times pivot row j from row i for r_j<r_i, with L_ij the current entry divided by the current pivot. Cross-block coefficients vanish throughout. This proves the precise local factor without using the inverse-function chart.

Put d_r(s)=diag(s^{r_i}) for |s|=1 and
    A_x(s)=I+Σ_{r_i>r_j} L_ij s^{r_i-r_j} E_ij.
This is an entire polynomial matrix, unit lower triangular for all complex s, with A_x(0)=I and det A_x(s)=1. On the circle,
    d_r(s)x=A_x(s)d_r(s)B.
Since ||A_x(s)-I||_F² ≤ Σ_{r_i>r_j}|L_ij|² for every |s|≤1, A_x(s) belongs to P uniformly on the closed disc after shrinking the neighbourhood of x=I. By the two original dominant minor covariance identities (elementary proof RUN155), m_u(LB)=m_u(L)χ_u(B)=χ_u(B): L is opposite Borel with all diagonal entries 1, so m_u(L)=1. No negative power of s appears in A, and the assertion never extends d_r(s) itself to s=0. This gives the full conclusion of eventually_exists_torus_entire_factor, not merely an asymptotic equality on the circle.

**2. The actual path can be paid directly by the same polar decomposition as the native supplier.** J=diag(ε), G={g:g*Jg=J}, K=G∩U(n). For b∈G, b^-1=Jb*J, hence J(b*b)J=(b*b)^-1. Let P_b=(b*b)^(1/2)>0 and Y=log P_b. The positive spectral functional calculus gives JP_bJ=P_b^-1 and JYJ=-Y; since Y*=Y, Y*J+JY=0. Thus exp(tY) lies in G for every real t. Let U=bP_b^-1. U*U=I and U∈G, so U commutes with J. In each sign block diagonalize U unitarily, choose a real argument for each eigenvalue, and obtain a skew-Hermitian block-diagonal X with exp X=U. Then X*J+JX=0 and
    c(t)=exp(tX)exp(tY), c(0)=I, c(1)=b.
The entries are entire in complex t and c(t) lies in G for real t. If ε'=1, the required block condition is vacuous. If ε'=ε and b is in its block algebra, b commutes with J and is unitary (b*Jb=J implies b*b=I), so P_b=I, Y=0, and the same path stays in K, hence in that block algebra. This covers both branches of exists_analytic_path, including empty sign blocks; the empty index set is the constant identity path. No simultaneous logarithm of b itself, and no claim that c(t) stays accretive.

**3. Exact insertion at integral_conj_weightMinors_mul_dsCoeff.** Choose ν=Λ and o=-l (injective by HasGap) so the native circle exponent N=0. Retain Λ dominance in ε blocks for o and -μ dominance in ONE full block for -o, μ=paramAddRho l. For x fixed, z=(blockDiagPart ε x)^-1 x and S_j=j^-1 z j, RUN155 gives strict accretivity. Compactness of K gives a common δ=min_j λ_min(Re S_j)>0 and M=max_j ||S_j||; in fact conjugation is unitary, so both can be read at z. If ||A-I||<δ/(2 max(1,M)), Re(S_j A)≥(δ/2)I for every j by the operator norm bound on Re(S_j(A-I)). Use this SAME neighbourhood in (1) for y_k=k^-1 c(t) k, with r=-o, ε'=1, u=-μ. Uniformly in k, y_k→I as t→0; shrink t once to meet the pivot and disc conditions. The numerator circle-mean uses the other context r=o, ε'=ε, u=Λ and a compact endpoint j^-1; do not identify the two dominance contexts or assume y_k is ε-block diagonal. This establishes the joint accretivity, entire A_k, constant term and unchanged Borel diagonal hypotheses of the actual source call (Z and P in the native proof). The denominator reciprocal is holomorphic on a neighbourhood of the closed disc because all principal minors of the accretive matrices are nonzero there; the margin and compactness give an open neighbourhood. RUN152 already performs the resulting two constant terms and Haar changes. Use its formula unchanged. For the outer continuation use (2) in the ε'=1 branch; for the compact numerator continuation use ε'=ε. For every real t0, the integrand along c(t) has local complex analytic extensions at xkc(t0) for k∈K by RUN155. Compactness and the finite-dimensional rational formula locally give a common smaller complex parameter disc, bounded derivatives and termwise Taylor integration. Thus the equality of real-analytic functions near 0 extends to t=1. No accretivity along the entire path is required. The scoped RUN152 derivation now has explicit proofs of both named analytic-path/torus suppliers. Keep the general ν/root-cone branch and arbitrary coefficient-map theorem in the native baseline.

## Evidence and boundaries
Direct compact source: Lib/DiscreteSeries/FlenstedJensen/KTypeProjection.lean f6c936f970a93a7318e5ea3ebe61f8c7dae77d2a (the sole assigned caller); Lib/DiscreteSeries/Holomorphic/HolomorphicExtension.lean 2cfbf29e001ad5906736dcadbecc9a3cde9b538d (exists_analytic_path, eventually_exists_torus_entire_factor, circle_mean_weightMinors); Lib/General/LinearAlgebra/ExpSurjective.lean deeeab7538decdb54fc968a3ca9d762ca75b94e8 (exists_polar, exists_expU_eq_maxCompactU, exists_eq_expU_mul_expU, analyticAt_weightMinors); Holomorphic/MinorEquivariance.lean 062b3ebed0519f48edeb7853533ed8ccdda4370a; FlenstedJensen/FlenstedJensenInvariance.lean 46f4a4931a139742e73fc43f519da651ed680233. These are standard linear algebra/analysis derivations of native suppliers, not a new RH discovery. No assertion that a generic holomorphic extension for arbitrary coefficient maps has been reconstructed or removed.

Adaptive choice: at the caller, start with the local Borel chart route and the already-present RUN152 elimination route. Match all output quantifiers (arbitrary P, entire A, uniform closed disc, exact character, same signs); elimination pays them directly, so avoid reopening the inverse-function chart. Recompute remaining obligations: the compact and full-group path are distinct, but the spectral polar construction supplies both after specialization; reject a single principal matrix logarithm without proof of membership in the indefinite Lie algebra. Merge the common local denominator bound with RUN155 only in the full-order denominator context. Propagate to the already-selected double integral and real-analytic continuation, retaining the non-lowest case and global consumers. No native graph traversal or rh_scan/prune in this run, no general O(N) proof discovery. The source already uses polar decomposition; no claimed original-statement literal negative-line patch.

Executed exact regression, local Python/SymPy, seed 156, checking elimination and the actual circle factor (not a test of analytic continuation):
```python
import sympy as s
from random import Random
r=Random(156); factor=0; wrong=0
for n in range(1,6):
 for trial in range(20):
  o=r.sample(range(-8,9),n); e=[r.choice([-1,1]) for _ in range(n)]
  L=s.eye(n); B=s.diag(*[r.choice([-3,-2,1,2,3]) for _ in range(n)])
  for i in range(n):
   for j in range(n):
    if e[i]==e[j] and o[i]>o[j]: L[i,j]=r.randint(-2,2)
    if e[i]==e[j] and o[i]<o[j]: B[i,j]=r.randint(-2,2)
  X=L*B
  Q=s.eye(n); U=X.copy()
  order=sorted(range(n),key=o.__getitem__)
  for a,j in enumerate(order):
   assert U[j,j]!=0
   for i in order[a+1:]:
    q=U[i,j]/U[j,j]; Q[i,j]=q
    for k in range(n): U[i,k]-=q*U[j,k]
  assert Q==L and U==B
  for z in [s.S.One,-s.S.One,s.I,-s.I,s.Rational(3,5)+s.Rational(4,5)*s.I]:
   A=s.eye(n); W=s.eye(n)
   for i in range(n):
    for j in range(n):
     if o[i]>o[j]:
      A[i,j]=L[i,j]*z**(o[i]-o[j]); W[i,j]=L[i,j]*z**(o[j]-o[i])
   d=s.diag(*[z**k for k in o])
   assert (d*X-A*d*B).applyfunc(s.expand_complex).applyfunc(s.simplify)==s.zeros(n)
   factor+=1
   if (d*X-W*d*B).applyfunc(s.expand_complex).applyfunc(s.simplify)!=s.zeros(n): wrong+=1
print('ordered_LU=100, circle_factor=',factor,' reversed_sign_rejected=',wrong)
```
Actual output: ordered_LU=100, circle_factor= 500  reversed_sign_rejected= 154. Wrong sign may agree in degenerate examples, so the control is rejection count, not universal failure. Neither lean nor lake found on local PATH. No new Lean compilation, no dispatch (manager gate), no dependency retirement. Actual direct job list query: RUN109 46167991747 IDs 141049757839/141049807770/141054376890; RUN119 46232195227 IDs 141250255511/141250339798/141255322929; RUN132 46292558378 IDs 141439225567/141439291679/141446926342; all nine completed/success. Prior source comparison 76149 vs 81138, zero accepted native subtraction, 8016-word conditional manuscript at manager 08:13. Independent RH proof still OPEN.

## RESUME HERE
Handoff to manager/editor/audit: reuse RUN152 at the exact lowest-type Schur caller with RUN153–156 as its named local suppliers; independently check the two distinct sign/order contexts and the uniform denominator margin before editorial substitution. On next assigned cycle inspect the remaining noncompact Schur integrability supplier in SchurOrthogonality.lean only if still unpaid on the shared ledger; otherwise take the manager's next exact live caller. No repeat of splitting, dominance or analytic path; no new variant or general holomorphic-extension deletion without terminal evidence. Preserve all native and human obligations.
