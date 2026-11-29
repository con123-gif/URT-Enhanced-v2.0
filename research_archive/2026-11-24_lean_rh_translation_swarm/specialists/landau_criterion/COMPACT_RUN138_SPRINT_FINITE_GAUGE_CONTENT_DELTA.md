# RUN138 — finite-place Gauge.com at the same B3 caller
29 November 2026, 23:18 GMT cycle. PARTIAL: source-matched human derivation; preserve native geometric and measure suppliers. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read current mission, pinned sprint directive 6369213f644dce0fd862090490e048b4723ba17e, five URT checkpoints, current spine, ledger, 23:12 manager assignment and RUN137. No independent RH proof or compression claim.

## Exact dispatch and pointwise derivation for editor intake
The non-complex instance is NOT a real Euclidean disk: New/Filling/GlobalToLocal.lean:47–54 defines IsFillingLevel on LocProd T, a conjugation-stable finite set of finite places, extending IntegralPlace.IsStdLevel. New/Filling/FiniteSystem.lean:235–264 actually uses hF.gauge in the finite sieve; TopFloor.lean imports StandardLevel and LocalTheorem. New/Filling/StandardLevel.lean:146–196 defines IntegralPlace.IsStdLevel.gauge with self-conjugate alpha in R, alpha a unit of A, size j iff alpha^j x is integral, Lambda=2/md(alpha). Keep IsStdLevel.integral_data, box_eq, zeta_rank, unimodular and all original Level, Place and semilocal hypotheses, especially integral Hermitian g (not necessarily an R-unit), same x in box, y' in positions and arbitrary v of rho rows. The universal Gauge.com callers are WeightPlancherel.lean:35–45, 62–90 and 98–138.

Write y'=y^{-1}u_0 y k with u_0 in besselU, k in K(g), as in the native positions. Put E=orthonormalPart and N=y x^{-1} E. Retain the simultaneous column-clearing theorem valPair.exists_mul_clear_cols of the native matrix made from v, the indicated N rows and (u_0^{-1}-1)N rows (StandardLevel:160–174). It provides the SAME V in GL_iota(R) and selected column matrix Y=V[:,sigma(inr j)], with sigma: SplitIndex rho (Fin rho) + Fin(s+m+5) ≃ iota, s=F.volumeExponent, F has m+1 further pairs. Then vY=0 and (u_0^{-1}-1)NY=0. Together with the native integral E and x^{-1}, and congruence k^{-1}=1 mod g, this gives Y R^{s+m+5} subset W: both x^{-1}Ew and g^{-1}(x^{-1}Ew-(xy')^{-1}Ew) are integral for w=Yt with t integral. Indeed (xy')^{-1}Ew=k^{-1}y^{-1}u_0^{-1}NYt=k^{-1}x^{-1}Ew, so the divided difference is integral. This uses the native BesselU row identity in the column-clearing step; do not assume an arbitrary unipotent has it.

For the SAME Y put p=Y* u (adjoint) and phi(u)=P.contentIndex 0 p, defined as vol{c: cp integral} if p_0 is a unit of A and infinity otherwise. In the first case the native content lemma gives t_0 in A^× and an integral row r with r·p=t_0 and cp integral iff t_0 c in R. The image of W by star(u)·w contains star(t_0) R, by w=Y(star(r) a) for a in R. Normalized volume of R is 1, and md respects star. Thus inverse image volume is at most md(t_0)^(-1)=phi(u). In the nonunit branch phi=infinity, no need to choose content or assume any coordinate invertible.

For the second clause, let c obey the original universally quantified coefficient condition. Test it on each w=Y e_j. For the two close pairs write z=(a,a-g b), z'=(d,d-g e), a,b,d,e integral. Let H(r,s)=r* J s. Since J is integral, R is star-stable and star(g)=g, exact cancellation gives

    g^(-1)[H(a,d)-H(a-g b,d-g e)]
       = H(a,e)+H(b,d)-g H(b,e) in R.

No bound on g^(-1) is required. The left side of the native coefficient equality is star(c u)·Y e_j=star(c p_j); hence c p_j in R for every selected coordinate j. The full coefficient set is contained in the content set defining phi, giving volume <= phi by monotonicity (and trivially if p_0 is nonunit). This proves both pointwise clauses using one measurable majorant, conditional on the original column-clearing and integral geometry suppliers.

The remaining size integrals use exactly the native FinitePlaceDensity lemmas, not RUN136's polar argument. Set n=rho+1, beta=alpha^j. Here card iota - s=3n+m+2=d, the omitted block has 3rho coordinates and the retained block has s+m+5. Since zeta_R(m)^n<=1+2^(-n), zeta_R(m)<=2 and k=m+5>=m; invoke lintegral_contentIndex_pow_le to get integral phi^s<=zeta_R(m) md(beta)^(-d). Likewise for the actual Gauge.fib range m+1<=card sigma<=m+1+rho, invoke quadricMeasure_cone_le with exponent 2 card sigma+1. With m<9n, d<=12n+1 and 2 card sigma+1<=20n-1; md(alpha)<=1 gives Lambda>=2. Both budgets are bounded by Lambda^(99n(j+1)) since j d+1 and j(2 card sigma+1)+1 <=99n(j+1). These invocations preserve the native ideal-zeta integration, quadric disintegration, Haar normalization, and content lemma as OPEN human suppliers, not independently proved here. The measure bound on the cone is not a probability normalization.

## Source evidence and limits
- New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4:75–88,146–196.
- New/Filling/GlobalToLocal.lean:47–54; New/Filling/FiniteSystem.lean 1c169e04852f767f1d1a0140448d902c16dd04e7:235–264; New/Filling/TopFloor.lean 9762970967aef90b3a4e025b7f2891d892c70111:1–2,291–316,447–451.
- Lib/Adelic/Adeles/FinitePlaceDensity.lean d53185b90cb994c0af5ed56e7cf23aba91230271:195–258, content, measurable content, ideal-zeta integral and cone measure.
- New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e:66–81,283–301; WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd:35–45,62–90,98–138.
- ComplexGauge.lean 86c2d26bfaf34292de7d1e79c1634b020b26c1f3:158–214 read for dispatch contrast only. Do not reuse its Euclidean disk or polar density at finite places.

## Adaptive navigation and executed regressions
Rejected Euclidean disk route (wrong field/measure). Column clearing opens a common integral subspace and its content majorant. After obtaining W inclusion, inverse image volume reduces to one content witness. Recompute for the second clause: reject bounding g^-1 separately (g need not be an integral unit); expand before division, obtain exact integrality and merge the two pointwise bounds on the same Y. For fib/com integrals reuse exact native ideal-zeta suppliers rather than an alternate measure proof. No dependency retirement or O(N) general discovery.

Executed JavaScript finite exact-integer regressions; all values are within safe integer range:
```js
const h=(a,b)=>a[0]*b[1]+a[1]*b[0], vals=[-2,-1,0,1,2];
const vs=vals.flatMap(a=>vals.map(b=>[a,b]));
let cancellation=0,content=0,exponents=0;
for(const g of [2,3])for(const a of vs)for(const b of vs)
for(const c of vs)for(const d of vs){
  const a2=a.map((x,i)=>x-g*b[i]),c2=c.map((x,i)=>x-g*d[i]);
  if(h(a,c)-h(a2,c2)!==g*(h(a,d)+h(b,c)-g*h(b,d)))throw Error("sign");
  cancellation++;
}
for(const q of [2,3,5])for(let a=0;a<=5;a++)for(let b=0;b<=5;b++)
for(let c=-50;c<=50;c++){
  const t=q**Math.min(a,b),p=[q**a,q**b];
  if(p.every(x=>(c*x)%q**5===0)!==((t*c)%q**5===0))throw Error("content");
  content++;
}
for(let n=1;n<=25;n++)for(let m=0;m<9*n;m++)for(let j=0;j<=20;j++){
  const d=3*n+m+2,cone=2*(m+n)+1;
  if(j*d+1>99*n*(j+1)||j*cone+1>99*n*(j+1))throw Error("budget");
  exponents++;
}
const a=[1,0],b=a,c=[0,1],d=c,g=2;
const diff=h(a,c)-h(a.map((x,i)=>x-g*b[i]),c.map((x,i)=>x-g*d[i]));
if(diff!==g*(h(a,d)+h(b,c)-g*h(b,d))||diff===g*(h(a,d)+h(b,c)+g*h(b,d)))throw Error("control");
console.log({cancellation,content,exponents,diff});
```
Actual counts: 781250 bilinear cancellation cases, 10908 content divisibility cases, 61425 exponent pairs; explicit wrong-sign control returns 8 instead of 0. These finite tests do not establish semilocal column clearing, measure disintegration or ideal-zeta integration. Actual GitHub job API directly reconfirmed pick/run/record all success for 46167991747 and 46292558378; no new Lean run or graph scan, no new native acceptance. Current manager spine 5457 words per 23:12 board; no page claim or source deletion.

HANDOFF editor: replace generic other-place Gauge.fib/com OPEN description with the scoped finite-place content argument plus explicit remaining column-clearing, content integral and cone measure suppliers; preserve actual original caller and same g, x, y', v, Y. Do not modify canonical spine from this lane. Original Main replay and independent RH assembly remain OPEN.

RESUME HERE: if manager retains this lane, reconstruct the exact finite-place ideal-zeta shell integral at FinitePlaceDensity.lean:216–230 using one common content ideal and Haar-preserving V*, retaining ae selected-unit guard, beta and the ideal counting lemma; do not reopen pointwise gauge or complex polar calculation.
