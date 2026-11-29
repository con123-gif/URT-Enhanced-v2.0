# RUN146 — independent theta majorant at the Rallis/Siegel–Weil caller
29 November 2026. Source-matched human derivation, conditional on identified reduction-theory and mixed-model primitives; exact finite integer regression executed, no new Lean replay or source deletion. Credit Alpöge, Sernau, Anthropic collaborators and Claude for upstream argument. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 199a2808af0952b8ac299ec873067525b621750b, ledger 2eee97c796ed7e1ceba5a522203e419f63072293. Follow 22:14 manager assignment and RUN145, not a new competing route.

## Manuscript-ready delta at existing C_N, separate from C_E
Write M=card m, t=card p, f_E=numInfPlaces E, b=2^f_E>1. Retain the same complete splitting P, target T, Weil representation and datum norm. Let D_x=dyadicDiag(x), A_x=b^(-M sum x_i) omega(P.levi(D_x,1),1). The CM idele determinant is b^(2 sum x_i), so the sourceTerm_levi factor in absolute value is exactly b^(M sum x_i), cancelled by A_x. The mixed-model covariance under (1,h) then evaluates the original f at
    phi_(h,x)(xi)=vec((T.toRatCoords h)^(-1) xi_A D_x).
Use the additive homomorphism on ALL rational M-by-t matrices, not only full-rank ones. The theta expansion and triangle inequality, then the bounded functional theta of the zero-dimensional complement and the original exists_tsum_mixedTerm_le, give
    |theta(omega(1,h) A_x f)| <= ||theta_0|| M_0 ||f|| # {xi : phi_(h,x)(xi) in B},
where B is one compact set of mixed coordinates, M_0 finite, chosen before h,x,f. No assumption that this operator is unitary in the native norm. These are exactly ZeroTermHeight 126–142; retain the mixed-model Wiener/vacuum estimate as an input, not a consequence of compactness alone.

Let Q be the matrix closed unit archimedean ball times integral finite adeles; it contains D_x^(-1) for every x>=0. Set Omega=mat(B) Q, compact by continuity. Thus phi in B implies (T.toRatCoords h)^(-1) xi_A in Omega. Define
    N(h)=||theta_0|| M_0 # {xi rational : (T.toRatCoords h)^(-1) xi_A in Omega}.
The count is measurable, since E is countable and the individual membership functions are indicators of closed preimages under the continuous matrix map; use the nonnegative extended sum. Each fixed h count is finite by discreteness of the rational lattice and compactness. This is one N for all x and f, not a datum-dependent or torus-dependent sequence. The finite integral C_N = integral N d T.quotMeasure follows from the following counting argument. The finite C_E from RUN144/145 is a different supplier and must not be substituted for C_N. At SharpData 166–167 and 189–191 use x=0, A_0=1, and the very same doubled datum d(g,g') of the previous RUN142 norm budget. At SiegelWeilFormula 26–60 retain N for all x for dominated convergence.

## Reduction-theoretic counting: shorter exponent argument at Defs 73–127
Use r=card n for the rank of the unitary space V, t for the number of columns (at T above r=M). Actual caller r>2t, hence r>=1. Choose the compact reduced-basis set M_c and integer c by MahlerForms.exists_isCompact_profileBases. For the moving adele matrix y=(V.move g).x, |det y|_A=1 (Defs 61–65), so there is a rational basis Y and integer profile z=(z_i) with y^(-1)Y D_z^(-1) in M_c and s=sum z_i<=c. As in Defs 76–82 enlarge M_c to the same compact M_c union M_c times the compact determinant>=1 bounded-matrix set. MahlerForms.exists_compact_gram_entry applied to the enlarged set yields a uniform compact box for the rescaled Gram entries, and its rational vanishing threshold d. Since the Gram of Y is nonsingular, some determinant permutation sigma has all entries nonzero, hence z_i+z_sigma(i)>=d for every i. This is Defs 94–98, not an assumed symmetric profile. In particular s>=rd/2 and z_i+z_sigma(i)<=2c-(r-1)d.

Define A=sum_i (-z_i)_+, D=sum_ij (z_i-z_j)_+, H=sum_ij(z_i+z_j)_+, F=sum_i floor(|z_i|/2). The original three estimates at this exact same profile are:
* Rational point count <= C_1 b^(2t A), by injecting xi into the rational coordinates Y^(-1)xi and applying MinkowskiSecond.encard_le_of_dyadic_box to the compact image in Defs 80–81,99–100. The minus sign is essential: the source applies h1 to -z, not z.
* Possible rational Hermitian Grams in the enlarged compact normalized box <= C_2 b^H (Defs 48–57, 79–80), with the Hermitian condition halving the exponent of unrestricted complex-matrix counting. No new scalar packing hypothesis.
* Number of rational bases in the enlarged profile set at this same y >= C_3^(-1) b^(2D). Indeed use the rational parameters u_ij with dyadic scaling 2^(-(z_i-z_j)_+) into the closed unit ball/integral box. Minkowski first gives the latter lattice count lower bound (CM determinant b^(2D)). When z_i<=z_j, the source small-conjugate/integral vanishing forces u_ij=0 (Defs 118–119). Thus U=I+(u_ij)^T is unitriangular after ordering the profile, det U=1, and D_z U D_z^(-1) lies in the bounded-matrix determinant-one compact. Y U gives distinct enlarged profile bases, because Y is invertible. This is the actual orientation and determinant normalization of Defs 110–125; no independent choice of y or z.

The quotient count is now the weighted sum over the original reduced-basis charts, not a bound on an unweighted global lattice count. In each nonempty profile z and Gram J' choose one representative basis and adelic chart at which it occurs. A second basis with the same Gram differs by a rational isometry, uniquely (gram_mul_of_gram_eq). If the two normalized bases lie in the enlarged compact, the corresponding g is in the rational translate of a single fixed compact chart (closed-embedding preimage of the compact product in Defs 82,102–106). The map from bases to (Gram, rational isometry) is injective. Unfold the orbit indicators against V.quotMeasure, using lintegral_orbitMeasure_lintegral, then Tonelli; each Gram chart contributes at most the fixed finite Haar mass. Multiplying the point upper bound by the normalized profile-basis count (>=1 after its denominator) and summing over admissible profiles therefore bounds the integral by
    C sum_z b^(H+2t A-2D).
Here C is finite and independent of z; the sum may be restricted to profiles admitting the original c,d inequalities, then extended to all integer profiles only AFTER domination. Retain the precise source quotient/cutoff normalization and chart construction (Defs 83–112); no claim of a new independent reduction theorem or of Haar probability measure.

A short alternative to the nested exponent inequality at Defs 113–117: put L=max(|d|,|2c-(r-1)d|). Since |z_j+z_sigma(j)|<=L, and positive-part is 1-Lipschitz, H<=D+r^2 L by permuting the second index. Also D>=sum_{j:z_j<0}sum_i(z_i-z_j)=r A+#negative*s>=r A-r max(0,-rd/2). Consequently
    2D-H-2t A >= (r-2t) A - r^2 L - r max(0,-rd/2).
As r-2t>=1 and F<=sum |z_i|/2=A+s/2<=A+c/2, this gives
    H+2t A-2D <= K-F,
    K=r^2 L+r max(0,-rd/2)+max(0,c/2).
Hence the whole integral is bounded by C b^K [sum_{j in Z} b^(-floor(|j|/2))]^r, finite (one-dimensional sum = 3+4/(b-1)). This last equality follows by j=0, ±1, then ±2k and ±(2k+1), k>=1. This proves the convergence mechanism with elementary aggregate bounds and the exact source strict range. At r=2t=2 and z=(-u,u), the exponent is identically zero for all u>=0; the strict range cannot be removed from this domination argument. The general source r=0 branch is not needed at the actual caller (r>2t), and is left unchanged.

## Adaptive decisions and status
First considered reusing C_E; rejected because C_E bounds a sum over Lagrangians, not the theta integral over h. Read the mixed-model estimate; moved the torus normalization inside before norms and used D_x^(-1) compactness, making the surviving C_N problem independent of x. Then compared a direct count at every g with the native quotient-chart argument; pointwise finiteness alone cannot give integrability. Reused the chart multiplicity and Hermitian exponent; after the approximate-pairing bound, replaced the longer mixed exponent calculation by H-D and Jensen/positive-part estimates above. Both consumers of N reuse this same state; no need for a separate torus majorant at the Rallis x=0 caller. No alternate wrapper or graph retirement; local navigation only, not an O(N) general proof-search claim.

OPEN primitives for independent human assembly: exact mixed-model Wiener bound (ZeroTerm.exists_tsum_mixedTerm_le), underlying sourceTerm_levi/theta covariance, native adelic Minkowski/compact-profile and chart/unfolding suppliers, and the final Siegel–Weil equality. The counting argument here supplies their human combination and a shorter exponent proof; it does not independently reprove those classical foundations, nor replace their original hypotheses. References explicitly cited by upstream Defs: Borel, Some finiteness properties of adele groups over number fields, Publ. IHES 16 (1963), §§4.5–5.8; Weil, Sur la formule de Siegel dans la théorie des groupes classiques, Acta Math. 113 (1965), Prop. 8; Bombieri–Vaaler, On Siegel's lemma, Invent. Math. 73 (1983). These attributions are from upstream, not claims of direct external paper inspection.

Pinned sources directly read:
- Lib/SiegelWeil/Formula/ZeroTermHeight.lean 0a910704dae028b30156fc8ab362d3425e50ada8, 116–142.
- Lib/Weil/MixedModel/ZeroTerm.lean e26a6037c53efb630f1dd8cf959aef3e0855fc5d, exists_tsum_mixedTerm_le, hasSum_theta_mixedTerm.
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5, 48–127.
- Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124, 14–24,43–61.
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e, profileBases, dyadicDiag, minkowski_first, 201–213.
- Lib/SiegelWeil/Formula/SiegelWeilFormula.lean 4277ff0a84d10e7e1f73516d9ff76505072899ea, 26–60.
- Lib/SiegelWeil/RallisInner/SharpData.lean ea9f665a9a89411f1353d098ff2e0a4e59a719f5, 150–195.

Executed exact integer regression in JS, r=1..5, z_i=-3..3, c=2,d=-2, reverse-sorted matching witnesses, all t>=0 with 2t<r: 28,269 cases, minimum slack 1. (Half integers here are exactly representable.) Reproduce:
```js
let count=0,minSlack=Infinity;
for(let r=1;r<=5;r++){
 let z=Array(r).fill(0);
 function rec(i){
  if(i<r){for(let a=-3;a<=3;a++){z[i]=a;rec(i+1)}return}
  const c=2,d=-2,s=z.reduce((a,b)=>a+b,0);
  if(s>c)return;
  const q=z.slice().sort((a,b)=>a-b);
  if(q.some((a,i)=>a+q[r-1-i]<d))return;
  const L=Math.max(Math.abs(d),Math.abs(2*c-(r-1)*d));
  let A=0,D=0,H=0,F=0;
  for(const a of z){A+=Math.max(-a,0);F+=Math.floor(Math.abs(a)/2);
   for(const b of z){D+=Math.max(a-b,0);H+=Math.max(a+b,0)}}
  for(let t=0;2*t<r;t++){
   const K=r*r*L+r*Math.max(0,-r*d/2)+Math.max(0,c/2);
   const slack=2*D-H-2*t*A-F+K;
   if(slack<0)throw Error(JSON.stringify({z,t,slack}));
   count++;minSlack=Math.min(minSlack,slack)
  }
 }
 rec(0)
}
console.log(count,minSlack)
```
This regression is not Lean verification or proof of the adelic premises. Directly reread RUN132 job list 46292558378: pick/run/record success, run completed 18:24:11 UTC. Acceptance note blob 37e4ee3ae599bfbebc7365056f7509e6900e85cb records independent graph audit, not a new audit this run. No new compilation or verified source removal. Preserve RUN109, RUN119, RUN132.

RESUME HERE: at the surviving mixed-model supplier in Lib/Weil/MixedModel/ZeroTerm.lean, inspect exists_tsum_mixedTerm_le -> wiener_bound with exact vacuum and additive-map hypotheses, seeking a shorter direct source-matched envelope, not another counting proof. HANDOFF editor/manager: replace C_N placeholder by the compact envelope and weighted-profile count above; preserve separate C_E and all open classical and representation suppliers. No independent RH closure.
