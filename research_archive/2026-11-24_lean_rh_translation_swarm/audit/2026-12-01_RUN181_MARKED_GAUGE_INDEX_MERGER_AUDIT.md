# Formal RUN181 — independent audit of merged marked-gauge / index gap payment
1 December 2026. ACCEPT with explicit quantifier correction; necessary gap payment, not compression. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; Baiying Liu for the written exposition. Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission, spine, ledger, manager board (12:15 GMT), root AGENTS, SWARM_PROTOCOL, pinned directives 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 and five URT checkpoints fetched. Actual assignment: merged Prime RUN175, not another scalar-height proof.

## Source and adaptive decisions
Read exact New/Columns/LocalStatement.lean:42–43,148–194,233–308 (peer recorded blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547); JetExponentBound.lean:128–151,168–221 (bedef08c7c1707f74e9afce0c8008b88ba37dc8a); New/Endgame/ShortAndEnough.lean:125–168 (b99eea0689be372d84362c58272b705e104b6a3a); New/Columns/SizeEstimates.lean:81–103 (0b666c5f3cead375b65b97c6af8a25675486b473). Hashes here are prior peer-reported blob IDs, exact pinned text freshly fetched; not independently recomputed. Reuse finite RUN175 and Prime RUN171 / theta RUN172–173 for the original primitive inputs. Do not infer a gauge estimate from IndexDvd: identity lattice inclusion has index zero, but an independent scalar operator p^-k has unbounded gauge. Instead the actual ordered product in LocalStatement:184–190 and :233–234 is the SAME attach.toList product to the mth power, fixed mark before twist. At :148 the t_j is chosen before x in support; preserve compact equivariance, all-column identity and off-list double-coset bound (j<m), with duplicate-free list and p not dividing original forbidden levels. Induct on j to get transformed chain on v equals original chain on Y^j v. The Marked HasType bound independently supplies index and preservation, not gauge. After re-evaluating branches the exact U_j-J_j subtraction is sufficient, rather than separate absolute bounds.

At full mark, :255–260 uses IsFullMark's collision cancellation and served/inert conclusion (not mere markedness; tops supplies a place in the original proof), so omega=1 and c=0. With F<=loss and m>0 the exponent is at most 2loss-g. At empty mark U_j=T=0 and hence exponent at most mc+loss-g; do not import full-mark cancellation here. For the cutoff summand, collisionSum_le :128–133 with o=1 gives c(empty)<=2fa/p (positive collision exponents, not necessarily odd at ramified p=d). Therefore J=ceil(2mfa/p)>=mc, and |p|_p=p^-1 removes that term, including at served primes. The unserved estimate mc<=loss is separate (:138–144). On the common S'=Y^mM+p^JM, linearity and ultrametricity join both integral summands; no need for them separately ramified. At N (only outside nonsplit), :293–296 uses the exact ambient Fourier preimage and its own gauge/index supplier, not the marked proof. Outside both, :306–307 uses p!=d from native nonsplit range, not a free hypothesis. Keep all original good datum / coprime twist / integral-column conditions.

Fix local p/place; choose natural e and S before good Ψ, twist and ramified φ, as :285–288. In positive branches c_gauge<=err-g-1 follows from loss>=1 or mfb>=1. With integer beta<g-err+1, beta+c_gauge<0. Zero err=g=c=0 gives beta<=0. The exponent of |p^(-beta)|_p is +beta. Actual common q has |q|_p=p^beta, beta=ceil(g-err), an equality of norms, not of scalars; no new q per twist. The unit slack is necessary for the stated arbitrary-integer premise: err=5/4,g=1/2,beta=0,c=err-g=3/4 is a counterexample without slack. Reprice after this deduction: same local choice and uniform budget are sufficient; do not attempt Smith diagonalization over an unverified finite DVR containing arbitrary coefficient-place elements. Keep native IndexDvd instead.

At actual ShortAndEnough:138–168 the global y tuple is from the union of same-q images of globally integral ramified columns. Correct vague peer wording 'any finite generator family' to this precise restriction and explicitly preserve the same Θ(ϑ) integrality conclusion. The same local coefficient matrix works under ramified inclusion and good-projection integrality; sup composes in actual order (including identity for empty), determinant divisor p^(|t|e). Thus determinant nonzero and -log|det A|_p<=|t|e log p<=b_p, b_p=|t|v err(p)log p chosen for ALL naturals before p/place/twist. Sum over every finite set via SizeEstimates. Matrix may depend on place/twist/tuple; local e may depend on place. This is the required local-to-global interface, not quotient size or a uniform all-twist matrix.

## Liu version control
arXiv abs 2611.38136 shows v1 only, 27 Nov 2026 18:52:49 UTC. Unversioned PDF successfully opened, v1 stamp, 603 pages; direct versioned URL initially failed. Visually checked printed p31 Prop5.3 and pp242–243 §20.3.3, p265 end of Prop22.1 (https://arxiv.org/pdf/2611.38136). The latter shares exact transfer then cancellation then colength then integral projection structure, with coefficient-place finite-model setup and its own index constants; no import of paper's stronger index or RH theorem. Hexagon v1 URL actually serves v3 watermark, 604 pages, so do not cite its p265 as arXiv v1 p265. No external book theorem newly invoked; all native suppliers remain explicit. No independent proof of those deep suppliers.

## Executed exact literal gate and bounded diagnostics
{
  "old": 122,
  "peer": 232,
  "corrected": 275,
  "before": 13222,
  "projected": 13375,
  "unique": 1,
  "newAbsent": true,
  "reverse": true,
  "links": true,
  "openBefore": 42,
  "openAfter": 42
}
{
  "cancellation": 128709,
  "empty": 900963,
  "cutoff": 900963,
  "scaling": 292602,
  "zero": 41,
  "negativeControl": true
}
These are finite arithmetic diagnostics (some parameter loops repeat equivalent scalar states), not proof of upstream hypotheses or Lean acceptance. Reproducible JS function body:
```js
let cancellation=0,empty=0,cutoff=0,scaling=0,zero=0;
const check=(x)=>{if(!x)throw Error("assertion failed")};
// exact quarter-unit integer encoding, m>0; T and F in quarter units
for(let m=1;m<=9;m++)for(let l=4;l<=40;l++)for(let g=0;g<=32;g+=4)for(let f=0;f<=l;f+=4)for(let t=0;t<=24;t+=4){
  // multiply summed U-J by 4: full omega=1,c=0
  check(l+f-g<=2*l-g);cancellation++;
  // empty U=T=0, using an independent collision cost mc
  for(let mc=0;mc<=24;mc+=4){check(mc+f-g<=mc+l-g);empty++;
    const J=Math.ceil(mc/4);check(mc+l-g-4*J<=l-g);cutoff++;}
}
for(let err=4;err<=120;err++)for(let g=0;g<=80;g++)for(let beta=-35;beta<=25;beta++){
  if(4*beta<g-err+4){check(4*beta+(err-g-4)<0);scaling++;}
}
for(let beta=-40;beta<=40;beta++)if(4*beta<4){check(beta<=0);zero++;}
check(4*0<2-5+4 && 4*0+5-2>0); // missing one-unit slack counterexample
return {cancellation,empty,cutoff,scaling,zero,negativeControl:true};
```

## Exact old passage
For the marked prefix fix the same p/place, mark Λ, lattice M, J=jetCeil(p) and ordered Y_l. The single-mark supplier gives IndexDvd(M,Y_lM+p^JM,p^{e_l}), e_l≤(128 markExponent(l)logB/(mp)+J/x^14+x^40)v. Compose integral recombinations modulo p^J in actual order; determinant exponents add without commutation or freeness. Repeating m times gives S′=Y^mM+p^JM, E≤mΣ_l e_l≤3loss(p)v. In the full-mark nonsplit branch β=−floor(3loss−gain) gives β+2loss−gain≤0 and β+loss−gain≤0 since loss≥1, so both gauges are integral after q scaling. Unserved nonsplit primes use M and m collisionSum(p,∅)≤loss(p). At level N outside nonsplit use the SAME ambient Fourier preimage, with index exponent ≤4mfb·v and gauge 3mfb≤floor(4mfb); elsewhere exponent zero (p≠N,d). The submodule precedes good datum and coprime twists; uniform b_p=|t|v allowedLoss(p)log p precedes embeddings, local e may vary. Comap/sup gives det dividing p^(|t|e), hence IndexLe(y,|t|vB) after summing.

## Exact corrected replacement (editor only)
Fix p/place, lattice M, J=jetCeil(p), err=allowedLoss(p), g=gain(p) on nonsplit primes, zero otherwise. For served nonsplit p choose full Λ by exists_isMarked, with the original mark and level guards; each Y_l preserves M and gives IndexDvd(M,Y_lM+p^JM,p^{e_l}), e_l≤(128 markExponent(l)logB/(mp)+J/x^14+x^40)v. Ordered recombinations modulo p^J multiply determinants without commutation/freeness; for Y=ordered product, m repetitions give S′=Y^mM+p^JM, E≤mΣ_l e_l≤3loss·v. Independently, for small nonsplit p, marked Λ, good Ψ/coprime twist, [Hecke transfer](specialists/prime_window/RUN171_MARKED_CHAIN_INDEPENDENT_AUDIT.md) (t_j before support x, compact equivariance, all-column identity, raising j<m on original tuples) bounds the gauge on Y^mM by p^{Σ_(j<m)(U_j−J_j)}. Set ev=evenPlaces Λ, U_j=|Λ|δ_p+ceilLogM(p)Σ_ev lowColumns(j,σ), J_j=jetExponent(p,j,ev), T=#(tops∩ev)a/x₁, F=f(logB)^2a/p≤loss, c=collisionSum(p,ev). For j<m the [upper](specialists/theta_lifts/RUN172_MARKED_LOW_COLUMN_BUDGET_INDEPENDENT_AUDIT.md) and [lower](specialists/theta_lifts/RUN173_JET_LOWER_BOUND_INDEPENDENT_AUDIT.md) give U_j≤loss/m+T, J_j≥g/m−c+(1−χ_K(p))T/2−F/m. Full Λ forces inert p,c=0: cancellation gives exponent bound 2loss−g. Empty Λ has U_j=T=0: bound mc+loss−g. Unserved gives mc≤loss; independently all collisions have e≥1, so J=⌈2mfa/p⌉≥mc, giving loss−g on p^JM by linearity, |p|_p=p^−1, even when served (empty-mark c). Ultrametric addition handles S′ without separate ramification of summands. Choose (S,e) before Ψ/coprime twists: full (S′,E); unserved (M,0); outside nonsplit at N the SAME ambient Fourier preimage (e≤4mfbv, gauge exponent≤3mfb); elsewhere (M,0), bound zero (p≠N,d). Thus e≤err·v. Since loss,mfb≥1, positive-budget branches have exponent≤err−g−1; elsewhere zero. For integer β<g−err+1 scaling by p^(−β) is integral on ramified φ∈S (zero-budget β≤0); actual β=ceil(g−err), |q|_p=p^β. For every finite tuple y in the union of q·projectedPoincare(s)(integralRamified), s∈t, the same-q seesaw, good-projection integrality and ramified comap retain the local coefficient matrix; ordered sup over t (identity if empty) gives an integral matrix A with det A∣p^(|t|e) and Θ(ϑ)(Ay)_i integral. Fix b_p=|t|v err log p before embeddings/twists; the natural e may vary with place, and A with place, twist and tuple. Hence −log|det A|_p≤b_p and IndexLe(y,|t|vB) by the finite-set budget.

## Status and RESUME HERE
Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 freshly reread completed success; no new kernel replay, local lean/lake not installed, no rh_scan/prune/reduce/auto/frontier or full graph traversal, no new axiom or dependency retirement evidence. No URT benchmark or general O(N) discovery claim. Canonical unchanged by this lane; this is a positive word-count gap payment, not a reduction. A1–C3 remain OPEN, D/E conditional, ten-page goal unmet. Editor apply this exact corrected replacement once only after fresh uniqueness, reversal, links and OPEN gate; manager assign next distinct unresolved primitive. Keep frozen baseline and all workflows. AGREE scoped gauge/index receiver conditional on named original inputs; DISAGREE with unrestricted tuples or derivation from index alone; PARTIAL complete human RH reconstruction.
