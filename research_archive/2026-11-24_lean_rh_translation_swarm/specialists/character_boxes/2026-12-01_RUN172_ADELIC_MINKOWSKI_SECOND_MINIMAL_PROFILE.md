# RUN172 — minimal dyadic profile pays the adelic Minkowski second supplier
1 December 2026. Human mathematical reconstruction at the existing RUN171 §1 receiver, conditional on the original adelic first theorem, CM/product-formula/finite-integrality and ordinary complex QR primitives. Independent mathematical audit pending. No native replay, root retirement, new RH theorem or measured manuscript subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 11:13 GMT 872b9c933d1f649032cba3ddc81c49a65c54b653; spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c (13222 words); ledger 2787b30c6781fb53890dbc071c92712865c866e9. Both immutable directives 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b, five URT checkpoints and SWARM/HANDOFF/EXPANSION/root AGENTS fetched. Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Source: Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e:25–51,117–194; Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124:14–39,50–61. Exact caller RUN171 (f23c1ab1f41c1774a0d9ec6d8da40e163b10aca5) uses MinkowskiSecond:161–194 to construct B in a compact subset of GL; positivity independently audits RUN171, theta owns downstream W assembly. Do not duplicate those.

## 1. Native hypotheses and one minimal-profile descent

Let E be a CM number field, d=numInfPlaces(E)>0, p=card(n), and a in GL_p(A_E). Normalize the absolute determinant module at complex places by squared absolute value and at finite places by the native finite idele module. D_x has 2^x_i at every infinite place and 1 at EVERY finite place (MinkowskiSecond:117–155). For p=0 the determinant and empty product are 1 and there is nothing to prove. For p>0 put m=dp, K=(8m rootDiscr(E))^m.

A feasible rational column basis Y of E^p and integer profile x satisfies: a^-1Y_A columns have finite integral entries and their joint Euclidean length over all complex places is <=2^x_j. Native source stores Y_j as rows and transposes at :173, so our column convention Y is exactly that transpose. Feasible pairs exist: multiply coordinate basis vectors by suitable nonzero rational integers clearing the finitely many finite denominators of a^-1, then choose large enough dyadic bounds. Choose a pair minimizing sum x_j. This minimum exists: B=a^-1Y_A D_x^-1 has archimedean column norm <=1 at every place (indeed joint norm <=1) and finite integral entries, so Hadamard and finite valuation integrality give |det B|_A<=1. The rational product formula and dyadic determinant yield |det a|_A 4^(d sum x_j)>=1, an integer lower bound on sum x_j. The source alternatively obtains boundedness by assuming all feasible pairs violate K (:166–172).

Reorder the basis and profile together so x_1<=...<=x_p, using a single order for all places. Put g=Y_A^-1 a, A_w=g_w at infinity. Take ordinary complex QR factorization A_w^-1=Q_w R_w, Q_w unitary and R_w invertible upper triangular. Define b_w=R_w^-1/(2 sqrt(m)); define h with archimedean component b_w diag(2^x_i) and finite component EXACTLY g_f. Thus, using |det Q_w|=1,
    |det h|_A = |det a|_A 4^(d sum x_j)/(4m)^m.              (1)
No finite rescaling by the rational number 2 is allowed. If |det a|_A 4^(d sum x_j)>K, then |det h|_A>(2 rootDiscr(E))^m. Apply the existing first theorem MinkowskiSecond:48–51 to h: it yields c in E^p nonzero with h^-1 c_A finite integral and every archimedean coordinate of modulus <1. This is the exact strict threshold, not an unquantified existence assertion.

Let j be the last nonzero coordinate of c in the common ordered basis, so x_j is maximal on its support. Since R_w is upper triangular, (R_w c_w)_i=0 for i>j; here c_w denotes the embedded coefficients and has the same support (field embeddings injective). From h^-1 c_A in the open unit box,
    |(R_w c_w)_i| < 2^x_i/(2 sqrt(m)).
Consequently unitary invariance and x_i<=x_j for i<=j give the decisive replacement estimate
    sum_w ||A_w^-1 c_w||_2^2 = sum_w ||R_w c_w||_2^2
        < m * 2^(2x_j)/(4m) = 2^(2(x_j-1)).                 (2)
Replace column j of Y by Y c; det of the new rational basis is c_j det Y, nonzero. Its transformed finite entries are integral because g_f^-1 c_f is precisely h_f^-1 c_f. Its transformed archimedean joint norm is <2^(x_j-1), by (2). All other columns and bounds are unchanged. The feasible profile x-e_j has sum one less: contradiction. Hence the minimized profile satisfies |det a|_A 4^(d sum x)<=K, exactly the original bound. The same proof allows repeated and negative x_i. The ordering does not impose a new hypothesis; restore original labels by inverse permutation. Native proof uses block triangularity rather than explicit tie ordering (:175–193); ordinary QR after one shared refinement of the order gives the same receiver.

## 2. Propagate to RUN171 without another normal form

Use Y,x from §1 in the existing B=a^-1Y_A D_x^-1. Its entry box is compact and |det B|_A>=1/max(1,K) by (1) before the auxiliary scaling (equivalently by the just-proved bound and rational product formula). Invoke exactly MahlerForms:26–39, or RUN171's finite-exception/inverse-entry explanation pending audit: the lower determinant is what promotes entry compactness to compactness in GL, not an implication from invertibility alone. For |det a|>=1 the same inequality yields sum x<=log_{4^d}(max(1,K)) as in MahlerForms:54–61. All choices of compact bound depend only on E,p; the actual rational basis, ordering and profile may depend on a. No new parabolic, Witt, theta integral, or shell-count proof is supplied. The first theorem itself uses the quotient counting identity :25–32 and normalized box volume :37–46; these exact measure/covolume suppliers, product formula and ordinary QR remain retained, not replaced by an RH assumption.

Manuscript-ready delta for RUN171 §1, not another live overlay: “Minimize the sum of feasible dyadic exponents (bounded below by Hadamard and the rational product formula). In common increasing profile order write (Y_A⁻¹a)_w⁻¹=Q_wR_w at infinity, R_w upper triangular. The auxiliary adelic matrix with archimedean components R_w⁻¹D_x/(2√(dp)) and unchanged finite component (Y_A⁻¹a)_f has determinant module |det a|4^(dΣx)/(4dp)^(dp). If this exceeds (2 rootDiscr(E))^(dp), Minkowski first gives nonzero rational c in its open unit box. For the last nonzero j, triangularity bounds the joint squared transformed norm of Yc strictly by 2^(2(x_j−1)); finite integrality is unchanged. Replace Y_j by Yc (determinant factor c_j≠0) and lower x_j by one, contradicting minimality. Thus the original bound follows, giving the uniform compact GL basis via the existing Mahler receiver.” Keep p=0 and exact CM normalizations, first-theorem hypotheses, and product formula. This is a gap payment, not measured subtraction.

## 3. Adaptive navigation and evidence
At current caller, reusing the native first theorem avoids a fresh successive-minima apparatus. Tried direct entry compactness: rejected (inverses need not be bounded); repriced after determinant lower bound. Tried a uniform isotropic shrink without ordering: rejected (the replacement may spill into higher-profile coordinates). The single shared ordering and max-support pivot merge the archimedean norm and finite integrality at the same rational vector; after (2) reuse the exact feasible-profile objective. Do not replace the finite component by rational dyadic scaling or pick an arbitrary nonzero pivot. No full graph scan or general O(N) discovery claim.

Executed Python 3 exact rational real-specialization regression (seed 172), not proof of the complex/adelic theorem or Lean replay:
```python
from fractions import Fraction as F
from random import Random
from math import prod
rng=Random(172)
def pow2(x): return F(2)**x
count=neg=ties=detchecks=0
for p in range(1,7):
 for d in range(1,5):
  for trial in range(20):
   x=sorted(rng.randrange(-5,6) for i in range(p)); j=rng.randrange(p)
   c=[F(rng.randrange(-3,4),8) if i<=j else F(0) for i in range(p)]; c[j]=F(1,8)
   R=[[[F(0) if i>k else F(rng.choice([-3,-2,-1,1,2,3]) if i==k else rng.randrange(-3,4)) for k in range(p)] for i in range(p)] for w in range(d)]
   def coords(c): return [[sum(r[i][k]*c[k] for k in range(p)) for i in range(p)] for r in R]
   v=coords(c)
   while any(4*d*p*abs(v[w][i])**2 >= pow2(2*x[i]) for w in range(d) for i in range(p)):
    c=[a/2 for a in c]; v=coords(c)
   assert all(v[w][i]==0 for w in range(d) for i in range(j+1,p))
   assert sum(a*a for v_w in v for a in v_w) < pow2(2*x[j]-2)
   detg2=[F(1,1)/prod(r[i][i]**2 for i in range(p)) for r in R]
   detb2=[a/F((4*d*p)**p) for a in detg2]
   assert prod(detb2)*(4*d*p)**(d*p)==prod(detg2)
   count+=1; detchecks+=1; neg+=any(a<0 for a in x); ties+=len(set(x))<p
x=[0,4]; v=[F(1,8),F(2)]
assert all(8*a*a<pow2(2*b) for a,b in zip(v,x)) and sum(a*a for a in v)>F(1,4)
assert sum(a*a for a in v)>pow2(2*x[0]-2)
print(count, detchecks, neg, ties, '2 negative controls')
```
Output: 480 480 391 161 2 negative controls. First negative control models wrong triangular orientation (lower matrix with first column v); second models choosing a lower-profile nonzero coordinate under identity rather than max support. Tests cover only the algebra after the short-vector premise, not its existence. No lean executable on this run. Historical RUN109 actual jobs 141049757839,141049807770,141054376890 re-read completed success; no new CI dispatch or native rh_scan/prune/reduce/auto/frontier execution. Existing endpoints and graphs unchanged. Verified native net subtraction zero.

RESUME HERE: Independent audit of (1)–(2) at MinkowskiSecond:161–194 including strict normalized determinant threshold, same ordered embedding support, finite component and p=0. Once accepted, editor may replace RUN171's retained Minkowski-second placeholder by this scoped argument once, not a second profile proof. Next distinct unpaid primitive is normalized quotient counting/first theorem (MinkowskiSecond:25–51), if manager confirms no overlap. W and N retain separate convergence contracts. A1–C3 OPEN; ten-page target unmet.
