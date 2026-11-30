# RUN148 — one exponent budget at the actual sparse-theta weighted tail caller
30 November 2026, positivity geometry. Human source-matched derivation, conditional on the exact native chamber/decay/tail suppliers, no fresh Lean replay or retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; manager 00:12 assignment. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, URT directive c894234c49cf82dac100631755fe71fc01127a7b; spine 9d3c69c4fc777b2a6b65b10c6a81c94fbc4527a5, ledger 2635c05c0fd858cf70883b5d58b955c432e1c986.

## Manuscript-ready insertion at SparseThetaSum.integral_mul_holMinorsPi_le (30–56)
Fix the original E, sign s, positive-first order o, n nonempty with rank r=card n, f=numInfPlaces E>=1, 2fr^3<=m<=B, B>=10^13. Both k_tau and w_tau must be K-dominant and separately satisfy HasHolGap(s,weight,300m); only k has |k_tau(i)|<=B. For continuous A on GInf with ||A(h)||<=C maxOpNorm(h)^N, N<=6m natural, C>=0 follows by evaluating at identity. Write u_tau=||h_tau||>=1, c=10r^3, L=2 floor(B)+r. The same chamber theorem with extra gap 8m applies to each of the two weights separately: 500r^3+8m+r+1 <=259m <300m (r+1<=2r^3<=m). Their parameters are l_v=2v+twoRho(-o) with |l_k(i)|<=L and gap >=500r^3+8m. No bound on w coordinates is needed. Since c>8r^2 and c+N<=500r^3+8m, the k-formal-degree tail and w-coefficient decay are applicable at exactly these exponents.

Let d_tau=formalDegree(l_k_tau)>0, D=prod d_tau. Product Haar with the original normalizations and the definition of formal degree give I=integral ||holMinorsPi(s,k,h)||^2 = D^(-1)>0. At any h choose a place a attaining max u_tau. Apply w-coefficient decay at c+N at a and at c elsewhere. Multiplying by u_a^N cancels the extra denominator exactly; there is no sum over a, no measurable choice needed. Thus
    ||A(h) holMinorsPi(s,w,h)|| <= C 2^N I prod_tau [d_tau (2/u_tau)^c].
The right side is a nonnegative integrable envelope by integral_tail_le on each k-parameter, and finite product Fubini. Integrability of the actual integrand follows by continuity and domination, and the norm of its integral is at most
    C I 2^N [8 (2000 (r+L+1)^6)^(2r^2) 2^c]^f.
One scalar payment now replaces nested exponent estimates. Since r<=m<=B, r+L+1<=5B, and 2000*5^6=31250000<2^25,
    2^N [8 (2000 (r+L+1)^6)^(2r^2) 2^c]^f
      <= 2^(N+3f+50fr^2+10fr^3) B^(12fr^2)
      <= 2^(38m) B^(6m)
      <= B^(7m).
Indeed N<=6m, 3f<=2m, 50fr^2<=25m, 10fr^3<=5m and 12fr^2<=6m; 2^38<10^13. The same estimate covers r=1, B real (floor B retained) and C=0. This gives the exact original conclusion, no additional f factor, no norm of an unknown inverse matrix, no changed measure. The proof of isolation subsequently uses this bound for the two original integrands; do not collapse the quantifiers over x or theta in that caller.

## Actual source trace
All pinned source blobs retrieved in this run:
- New/Rows/SparseThetaSum.lean 7c3ab33ebfb2e34b81e79db63a2decc029146d53: integral_mul_holMinorsPi_le (30–56), isolation immediately following. Exact two weight hypotheses and exponent c=2*r^3*5.
- Lib/DiscreteSeries/Holomorphic/HolomorphicChamber.lean 40b0c1c4f678a012baee14defd3144bcd92299fd: dsCoeff_eq_holMinors, same weight parameter and chamber threshold.
- Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean 94fea15fbc65ed74c2a44e83dda2cd423d39fbea: gapThreshold=500r^3+A; formalDegree=(integral |dsCoeff|^2)^(-1); holMinorsPi.
- Lib/DiscreteSeries/FlenstedJensen/PsiDecay.lean 2ca9efe4949fe0b10512153a3562daf2b97d2edf: norm_dsCoeff_le_pow, applies exponent <=gapThreshold, not just <=8m.
- Lib/DiscreteSeries/FlenstedJensen/TailBounds.lean 3c13565c8bfecf91497747b0fe7cd7e39e50369c: integral_tail_le, with integrability and exact constant 8(2000(r+L+1)^6)^(2r^2)2^c.
- New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d: 199–236 detector calls isolation with near-max, approximation, reproducing formula and original integral tests. New/Rows/ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a: exists_comparison_forms uses detector for kappa!=0 and surjectivity. Source reachability per manager's accepted route, not a new graph extraction.

## Adaptive local route and remaining premises
Initial branches: repeat vacuum/Rallis convergence (different caller, reject for current assignment); apply tail to w (blocked by missing bound on w, do not add it); apply tail to k and exact pointwise cancellation to w (succeeds). After cancellation, residual is a single scalar budget instead of a sum over places. Tried paying 2000*5^6 by B in every factor (consumes all 7m at r=1 before paying 2^N); backtrack and factor out the numerical constant as 2^25. Aggregate exponent now <=38m, so the target follows with margin. Context-bound states are merged only within the same k,w, Haar and f,r,m,B. No retirement; all chamber, coefficient-decay, formal-degree positivity, square integrability, tail-ball covering, Casimir estimates, near-max, sparse approximation, reproduction and measure prerequisites remain open for independent human reconstruction unless independently accepted. C_E/C_N from RUN142–147 remain separate, not used as substitutes for this real-place tail. No global O(N) search claim; no new graph export, native compilation or source reduction. Accepted RUN132 jobs pick/run/record directly fetched, all successful. Native baseline 46167991747 unchanged.

## Executed exact scalar regression (JS BigInt)
12288 tuples passed, covering r=1..64, f=1..16, m=2fr^3+{0,1,100,1000000}, N=0,1,6m at B=10^13 (all m<=B). Checked strict chamber threshold, c>8r^2, c+N<=500r^3+8m, both aggregate exponent bounds, and r+L+1<=5B. Also checked numerical constants and negative control 2^38>10^11 (we do not claim the displayed payment at arbitrary lower B). This is a finite scalar regression, not analytic verification. Reproduce:
```js
let tests=0;const B=10n**13n;
if(!(2000n*5n**6n<2n**25n && 2n**38n<B))throw Error("constants");
for(let r=1n;r<=64n;r++)for(let f=1n;f<=16n;f++)
for(const extra of [0n,1n,100n,1000000n]){
let m=2n*f*r**3n+extra,c=10n*r**3n;
for(const N of [0n,1n,6n*m]){
if(!(500n*r**3n+8n*m+r+1n<300n*m&&c>8n*r**2n&&
c+N<=500n*r**3n+8n*m&&12n*f*r**2n<=6n*m&&
3n*f+50n*f*r**2n+c*f+N<=38n*m&&2n*r+2n*B+1n<=5n*B))
throw Error("failure");tests++;
}}
if(!(tests===12288 && 2n**38n>10n**11n))throw Error("control");
```
RESUME HERE: at TailBounds.lean measure_ball_le_integral_dsCoeff -> integral_tail_le, audit the precise Haar covering and layer-integral constant against Lib/Adelic/QuotientMeasure/Packing.lean; keep separate from the k/w caller now derived. Follow manager's next allocation if it changes. HANDOFF TO editor/manager/audit: replace the weighted-tail seam in the canonical detector exposition with the paragraph above, retaining every supplier; no new native dispatch.
