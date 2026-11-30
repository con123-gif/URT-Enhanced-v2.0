# RUN149 — exact Haar covering and layer payment at the formal-degree tail caller
30 November 2026, positivity geometry, manager 01:12 allocation. Human source-matched argument conditional on original coefficient regularity and square-integrability suppliers; no new Lean execution. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec; URT c894234c49cf82dac100631755fe71fc01127a7b; spine 15d4770bc95aa38083e3d91d790166a2c5791e50, ledger 6292351650b581eea630a60fee6f5bba5e41c223. Reuse RUN148 (51fbf249); no repeat aggregate exponent calculation, no isolation replacement.

## Manuscript-ready insertion at TailBounds.integral_tail_le (49–66)
Put n=card n>=1, beta=n+L+1, d=2n², D=200 beta^5. The original HC parameter l has HasLargeGap B and |l_a|<=L. Write psi=l.dsCoeff, J0=integral_G |psi|² dmu, delta=l.formalDegree=1/J0>0, for the SAME Haar measure mu used in the sparse-theta caller. The original norm at 1 is 1, coefficient square-integrability and formalDegree_pos give 0<J0<infinity. The native Lipschitz bound gives |psi(g)-psi(1)|<=100 beta^5 ||g-1||, hence |psi(g)|>=1/2 on Q={g:||g-1||<=1/D}. Thus mu(Q)<=4 J0 by integrating the nonnegative function 4|psi|², no probability normalization.

For the exact covering supplier, allow the original group S with measurable multiplication, right invariant measure nu, homomorphism j:S -> U(J), J Hermitian involution, and fixed y in U(J). For R>=1 and D>=1 put f(s)=j(s)y and A_R={s:||f(s)||<=R}. Choose a maximal 1/(DR)-separated family f(s_i) with s_i in A_R. It is finite: disjoint open ambient operator-norm balls of radius 1/(2DR) fit inside the ball of radius R+1/(2DR), and real dimension of complex n-by-n matrices is d=2n². Taking Lebesgue volumes in this ambient normed vector space gives N<=(1+2DR²)^d<=(3DR²)^d. This argument does not require j injective, discrete or surjective. Maximality gives for every s in A_R some i with ||f(s)-f(s_i)||<1/(DR) (if A_R empty, trivial). Since J is a Hermitian involution, ||f(s_i)^(-1)||=||f(s_i)||<=R. Multiply the difference on the RIGHT by f(s_i)^(-1):
    ||j(s s_i^(-1))-1|| = ||(f(s)-f(s_i)) f(s_i)^(-1)|| <= 1/D.
The fixed y cancels exactly. Therefore A_R is covered by the right translates Q_j s_i, where Q_j={s:||j(s)-1||<=1/D}. Right invariance and finite subadditivity give nu(A_R)<=(3DR²)^d nu(Q_j). This is the original RegularRepL2.measure_ball_le_covering, valid even without a measurable j (the measure bound on sets uses outer-measure subadditivity and right-translation invariance as in the native source). In TailBounds.measure_ball_le_integral_dsCoeff use y=1 and 3D=600 beta^5<=2000 beta^6, with the original integrability of |psi(j(s))|². Hence nu{||j(s)||<=R} <= (2000 beta^6 R²)^d * integral 4|psi(j(s))|² dnu. No kernel-count factor or change of Haar measure.

Now specialize S=G=U(diag epsilon), j=id, nu=mu and set u=||g||>=1, K=2000 beta^6. With c>8n²=4d, the pointwise layer identity is u^(-c)=integral_1^infinity c R^(-c-1) 1_{u<=R} dR. Measurability of u and finite sublevel bounds give sigma-finiteness (sublevels exhaust G), so Tonelli applies. Combining the preceding bounds and integrating the single power yields
    integral_G delta (2/u)^c dmu
       <= delta 2^c * 4 J0 K^d * c/(c-2d)
       = 4 K^d 2^c * c/(c-2d)
       <= 8 K^d 2^c.
The exact cancellation delta J0=1 occurs before the numerical estimate; c>4d gives c/(c-2d)<2. The nonnegative majorant has finite integral, hence integrable. This proves the precise integrability and numerical conclusion at the original TailBounds.integral_tail_le, conditional on the retained coefficient suppliers. It uses the same degree and Haar normalization at each place; it does not replace the independent w-decay estimate or assume the two weights agree. No use of Schur orthogonality beyond the original coefficient inputs is needed in this local exposition. The stronger numerical margin 3D=600 beta^5 is not proposed as a competing native theorem.

## Exact source trace and evidence
- Lib/DiscreteSeries/FlenstedJensen/TailBounds.lean 3c13565c8bfecf91497747b0fe7cd7e39e50369c, 18–47 norm_dsCoeff_sub_le and half_le_norm_dsCoeff; 49–55 measure_ball_le_integral_dsCoeff; 59–66 integral_tail_le.
- Lib/DiscreteSeries/Haar/RegularRepL2.lean 6a3f37e076f6d5fce2dc6943adf74cf3b003e7e8, 35–51 measure_ball_le_covering, fixed y, right invariance, inverse norm identity.
- Lib/Adelic/QuotientMeasure/Packing.lean 498aaa596eb8176d0ee865c61f94e8391a478f7a, 95–113 integral_rpow_neg_le_of_layers and 115–125 encard_le_of_separated.
- Lib/DiscreteSeries/CuspKernel/SchurOrthogonality.lean 7be5411c2c4c3662db6f10be4c7fda7f63c27287, HCParam.HasLargeGap.memLp and formalDegree_pos, exact same coefficient and measure.
- New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53, 30–56 actual weighted-tail caller, two separate weights (RUN148).
All five direct blobs retrieved at the compact pin. Original reachability per current manager and ledger, not a new graph extraction.

## Adaptive route and surviving frontier
Initial branches: dyadic annuli (unneeded geometric-series factor, not the exact native constant), quotient Haar normalization (unnecessary and wrong for arbitrary j), exact separated packing + right translate (succeeds). After obtaining the sublevel mass, remaining cost reduces to one scalar layer integral, not another compactness or representation theorem. Merge only the same G, mu, l, c and delta with RUN148 k-side. Reject using a left translate under right invariance and imposing properness on general j. Exact positivity of J0 is essential before reciprocal cancellation. For the general layer exponent c<=2d the comparison integral diverges, and c>2d alone does not give factor 2. Retain original Lipschitz/Casimir derivative bound, inverse-norm identity, square-integrability/degree positivity, chamber and w-decay inputs as open human suppliers. The explicit packing and layer argument is a human reconstruction, not a verified native replacement. No graph retirement or measured compression, no general O(N) proof discovery. Native baseline 46167991747 and RUN132 46292558378 jobs pick/run/record directly retrieved and successful, no new replay or dispatch. No new Lean verification.

Executed exact scalar regression in JS BigInt: 3072 cases n=1..64, L=0,1,17,10^13, R=1,2,100, c=8n²+a for a=1,2,10,1000. Checked the cover constant, D>=1 and strict layer ratio via cross-multiplication. Boundary c=2d has zero denominator (n=1,d=2,c=4). Finite scalar regression only, not analytic/native verification. Reproduce:
```js
let count=0;
for(let n=1n;n<=64n;n++)for(const L of [0n,1n,17n,10n**13n])
for(const R of [1n,2n,100n])for(const a of [1n,2n,10n,1000n]){
  const beta=n+L+1n,D=200n*beta**5n,K=2000n*beta**6n*R*R,d=2n*n,c=8n*n+a;
  if(!(3n*D*R*R<=K&&D>=1n&&D+1n<=2n*D&&c>2n*d&&c<2n*(c-2n*d)))throw Error("scalar failure");
  count++;
}
if(count!==3072)throw Error("count");
```

RESUME HERE: at TailBounds.lean 18–42 norm_dsCoeff_sub_le, reconstruct the actual Cayley path derivative bound with the same coefficient action, Neumann inverse and Casimir filtration, or identify its precise remaining primitive. Follow manager if reassigned. HANDOFF editor/manager/audit: substitute the packing-and-layer paragraph at the existing sparse-tail seam; no repeat of RUN148, no isolation proof variant, no native dispatch.
