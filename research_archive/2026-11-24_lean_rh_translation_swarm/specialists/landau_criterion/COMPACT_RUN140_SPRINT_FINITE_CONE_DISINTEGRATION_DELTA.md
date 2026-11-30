# RUN140 — finite-place cone disintegration at the existing B3 Gauge.fib caller
30 November 2026, 01 GMT cycle. Source-matched human derivation, conditional on the native content and measure/disintegration inputs. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No new native replay, root-edge removal or RH closure.

Manager board blob 355f82df26d729ba819a6bd4dd269e0626b3dda9 assigns this exact seam; mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 6292351650b581eea630a60fee6f5bba5e41c223, live spine, pinned sprint/lightning directives and five linked checkpoint contents consulted. Reuse RUN139 270f78cc5037cc18d4e53c6d9bdb3b872afb7728, not a new shell calculation.

## Manuscript-ready delta
Let A be the integral place with its original star-stable R, Haar volume(R)=1, skewMeasure nu({x skew : x in R})=1, trace-one tau and skew unit delta with tau,delta^-1 in R. Let n=card iota, mu+1<=n, idealZeta_R(mu)<=2, beta in A^×. Write the full n+1 hyperbolic planes as the outer pair and inner (u,v) in A^n × A^n (empty anisotropic part). Put H(u,v)=sum_j (star(u_j)v_j+star(v_j)u_j), and for x skew let F_v(x) be the nonnegative chart integral over the outer pivot a, inner u and outer skew parameter z of the indicator of the full beta-integral box D. The native flatChart at level x has outer first coordinate
    star(a)^(-1) tau (delta^(-1)x - H(u,v)) + a z,
outer second coordinate a and inner coordinates (u,v). Retain the native inverse convention off the unit locus; the pivot is a unit almost everywhere. The zero-level cone mass is integral F_v(0) dv by the original chart pushforward/Tonelli. In particular F_v is identically zero unless beta v is integral. Select i in the inner v-block using n>=1; v_i is a unit of A a.e. (not necessarily of R).

For each such v, choose the SAME content witness t in A^× and integral row r with r·v=t and (c v integral iff tc integral). Then beta t in R whenever beta v integral. Define the skew set K_t={x: (t star(t))^(-1)x in R}. Native modulus scaling, star invariance of md, and the content equivalence give the exact finite positive normalization
    nu(K_t)=md(t),     contentIndex_i(v)=md(t)^(-1),
    contentIndex_i(v) nu(K_t)=1.
Here the modulus is for the self-adjoint unit (t star(t))^-1, so its square-root factor must not be omitted.

For x in K_t write y=x/(t star(t)) in R. Translate ONLY the inner u coordinates by
    d_j=tau delta^(-1)x star(t)^(-1) star(r_j).
This is the actual translation at FinitePlaceDensity 249. Its scaled coordinates are integral because
    beta d_j=(beta t) tau delta^(-1) y star(r_j) in R.
Since delta^-1 x is self-adjoint, the two terms of the Hermitian pairing change by tau delta^-1 x and star(tau) delta^-1 x, using r·v=t. Thus
    H(u+d,v)-H(u,v)=delta^-1 x.
The outer chart coordinate at level x with u+d is IDENTICAL to its level-0 coordinate with u; a,z,v do not change. Therefore membership of the original beta-integral box is preserved (indeed equivalent because beta d is integral). Translation preserves Haar in u, giving F_v(0)<=F_v(x) (in fact equality on this K_t). No estimate of the inverse outer pivot or cancellation of infinite factors is needed.

Average this inequality over K_t using the preceding normalization, then enlarge the x domain:
    F_v(0) <= contentIndex_i(v) integral_skew F_v(x) dnu(x).
This is pointwise on the selected-unit locus; no measurable choice of t,r is needed because the resulting majorant is measurable independently of the witnesses. When beta v is not integral, both indicators vanish. Integrate in v, then Tonelli and the native disintegration identity for the SAME full hyperbolic form applied to the measurable test 1_D(w) contentIndex_i(v(w)) yield the single caller inequality
    quadricMeasure(T,0)(D)
      <= integral_D contentIndex_i(v(w)) dw
      <= idealZeta_R(mu) md(beta)^(-(2n+1)).
The last bound is exactly RUN139 / lintegral_contentIndex_pow_le with V=1, selected n inner v coordinates, complementary n+2 coordinates (including the outer pair), s=1, k=n-1 and d=2n+1. Reindex using the native sumAssoc/empty coordinate. The hypothesis mu<=k follows from mu+1<=n. Retain original finite-place Haar, ae, measurable chart, disintegration and content existence hypotheses; do not replace the quadric measure by ambient measure. The inequality is valid even when an intermediate extended integral is infinite; the final bound is finite.

At StandardLevel:196 the gauge uses beta=alpha^j, alpha self-conjugate in R, md(alpha)<=1 and Lambda=2/md(alpha)>=2. Native zeta and dimension guard k (in that caller) with nlinarith budget Z give the required Lambda^(99 n0(j+1)) where n0 is the caller's rank parameter. No independent scale assumption or claim of sharpening that exponent. This pays the human cone-integral seam, not the construction of the gauge or complete B3.

## Adaptive route and evidence
Initially considered bounding the singular outer-pivot inverse separately, splitting each finite place independently, and using the existing content witness. The first adds a false uniform inverse bound; the second adds unnecessary product/normalization work. Recompute after the exact translation: the outer coordinate no longer needs any estimate, and the only normalization is md(t) against its reciprocal. Recompute after averaging: selected v, beta and full chart unchanged, so merge with the existing RUN139 s=1 specialization (not another shell proof). The common content existence and native measure/column-clearing suppliers remain live; no native graph traversal/deletion or O(N) general discovery asserted.

Direct source reads:
- Lib/Adelic/Adeles/FinitePlaceDensity.lean d53185b90cb994c0af5ed56e7cf23aba91230271, 143–149, 160–230, 234–258.
- Lib/General/Measure/Place.lean 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975, 116–131, 151–160, 208–242.
- New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4, 146–156, 181–196.
- Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87, import and floor disintegration interface; Lib/DiscreteSeries/Bruhat/EichlerMaps.lean import header.

Executed exact finite split-ring algebra regression in JavaScript (integer numerators, no rounding). A=Q×Q with swap star, tau=(1,0), delta=(1,-1); v,w stand for two inner coordinates after clearing beta component denominators, T1,T2 are the scaled content components, z is the scalar skew parameter after t star(t) is factored. Shift numerators D1,E1 are beta*d first components; second components are zero. Compare the Hermitian shift in the common beta_1 beta_2 denominator. This tests the algebra, not the actual local Haar measure or Lean:
```js
let checks=0,wrong=0;
for(let v1=-2;v1<=2;v1++)for(let v2=-2;v2<=2;v2++)
for(let w1=-2;w1<=2;w1++)for(let w2=-2;w2<=2;w2++)
for(let r1=-1;r1<=1;r1++)for(let r2=-1;r2<=1;r2++)
for(let s1=-1;s1<=1;s1++)for(let s2=-1;s2<=1;s2++){
 const T1=r1*v1+s1*w1,T2=r2*v2+s2*w2;
 if(!T1||!T2)continue;
 for(const z of [-2,-1,0,1,2]){
  const D1=T1*z*r2,E1=T1*z*s2,expected=T1*T2*z;
  if(v2*D1+w2*E1!==expected)throw Error("shift");
  if(v2*T1*z*r1+w2*T1*z*s1!==expected)wrong++;
  checks++;
 }
}
if(!wrong)throw Error("negative control");
console.log({checks,wrong});
```
Actual result: 128000 shift identities, 76800 failures of the incorrect nonconjugate row control. This is a finite split-ring check; no claim of verifying semilocal measure/disintegration, content witness construction or full source. GitHub job API directly reconfirmed all three job conclusions success for frozen run 46167991747 (run job 141049807770) and accepted same-q run 46292558378 (run job 141439291679). No new Lean execution or independent audit; no compression claim. Original Main replay and human RH proof remain OPEN.

HANDOFF editor: place the normalization and exact shift plus the single Fubini inequality directly at B3 finite-place Gauge.fib, linked to RUN139 for the s=1 integral. Do not repeat ideal shells or add a standalone proof wrapper. Preserve every primitive guard.

RESUME HERE: subject to manager's next assignment, audit the shared content witness existence at FinitePlaceDensity:195–201 from valPair.hermite, including the exact inverse-row identity and both directions of c v integral iff tc integral; this supplier is used by both Gauge.com and Gauge.fib and has not been retired. Do not repeat cone or shell integrals.
