# RUN165 — signed graph zero-term at its existing Rallis receiver
1 December 2026; character-boxes lane; PARTIAL / source-matched conditional human derivation, independent audit pending. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 1bcc460bf4a9049ab7897dba26b610ab463236ec and lightning c894234c49cf82dac100631755fe71fc01127a7b; five linked checkpoints fetched. Manager board 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51, ledger 02aa6c8f0a44f609d4693f80e904f7e602489e25. Previous RUN164 cutoff accepted locally and preserved. No new alternative Rallis proof or duplicate majorant.

## Exact existing equality e, not a norm comparison
At SharpData:150–195 retain the original strict 2 rk S < rk T, clean f, arbitrary f', both rapid automorphic y,y', characters a,b and WeilData, and original Haar. Use the same rational height-reduction elements η_g in Γ and bounded sesquilinear doubleDatum. Put U(t)=pairWeil(S,T,1,b;(t,1)), A=η_g g, B=η_g' g'. The swapped kernel in u from :156 has exactly this action; do not put a in U. In the native d(g,g')=doubleDatum(y'(g') U(B)f',y(g) U(A)f), the first argument is conjugate-linear. The graph labelled δ^{-1} has zero-term functional E_{δ^{-1}}. Source zeroTerm_graphSplitting :95–109 evaluates it at U(ratEmbed δ), not U(ratEmbed δ^{-1}). Write δ for its rational embedding in the following calculation.

By the exact graph pairing and unitary representation law (PairDefs:294–297, PairSplitting:168–169), with inner product conjugate-linear first,
    E_{δ^{-1}}(d)
      = conj(y'(g')) y(g) <U(B) f', U(δ A) f>
      = conj(y'(g')) y(g) <f', U(B^{-1} δ A) f>.
Set ε=η_g'^{-1} δ η_g and t=g'^{-1} ε g. Then B^{-1} δ A=t, and y(g't)=y(ε g)=y(g) by left Γ-invariance. Thus the exact COMPLEX equality is
    E_{δ^{-1}}(d)=weilMatrixCoeff_b(f,f',t) conj(y'(g')) y(g't)=Φ(g',t).
For each g,g' the reindexing δ↦ε is a bijection onto Γ, independent of f/f' and without assuming measurable η. This pays the explicit local algebra at :171–174 under the original graph pairing, not the original analytic doubling theorem. The graph-support restriction and graph injectivity remain separate :115–143. No cancellation of a possibly zero coefficient, no positivity, no absolute values in the equality.

## One in-place handoff (editor)
At the existing line 77 Rallis paragraph, when invoking the graph identity, use: "With A=η_g g, B=η_g' g', graph evaluation at δ^{-1} and unitarity give conj(y'(g'))y(g)⟨f',U(B^{-1}δA)f⟩. Writing t=g'^{-1}(η_g'^{-1}δη_g)g, automorphy replaces y(g) by y(g't). The rational reindexing is bijective." This is the exact signed seam of the already chosen unfolding, not a competing formulation or a measured compression.

Reuse (do not reprove) integration/2026-11-27_INTERACTIVE_RALLIS_SHARED_UNFOLDING.md blob 1d99b971038e2c6f9427f84fe611ed7563c7113d (states e, does not expand the unitary scalar step); specialists/literature_provenance/RUN73_COMPACT_NEGATION_MULTIPLIER_AUDIT.lean blob 8f9b1889147487d2f36a7b1f68687392078481cf (pays graph pairing and q's phase conditional on the original construction); specialists/positivity_geometry/compact/RUN143_SPRINT_RALLIS_ORBIT_MEASURE_CALLER_DELTA.md blob fa77ef716bf20a153f942ccc165097d19adf50fe (the actual cutoff-weight measure P and absolute unfolding). Same Φ, same d, same measure, no new quotient normalization. First still unpaid signed-integral inputs at this receiver: the exact native Siegel–Weil equality W, and the full operator-norm sum V and independent integrable theta envelope N from ZeroTermHeight:126–142 (not merely pointwise convergence of each term), needed respectively at SharpData:181–186 and :188–195. For N, keep rank M>2p, compact chart, actual T.quotMeasure, mixed-term summability, and the integral count majorant; not another derivation of the chart. Signed integral substitution follows only after both separate absolute bounds C_E I_d and C_N I_d on the same d. Preserve q's exact negation/box identities, all sharp mass/limit assumptions and the nonzero target volume for cancellation. No unconditional RH or native retirement.

## Executed exact regression / receipts
Six pinned source blobs and 34 literal guards checked in live connector, no misses. Source guards (path, blob, strings):
[
  [
    "Lib/SiegelWeil/RallisInner/SharpData.lean",
    "ea9f665a9a89411f1353d098ff2e0a4e59a719f5",
    [
      "def doubleDatum",
      "lemma zeroTerm_graphSplitting",
      "S.ratEmbed δ⁻¹",
      "let u (y : _ → ℂ)",
      "let d g g'",
      "let Φ :=",
      ".mulLeft ⟨_, hη g'⟩⁻¹",
      "(.mulRight ⟨_, hη g⟩)",
      "have e g g' δ",
      "← dataInner_pairWeil",
      "hy.1.2",
      "have P :=",
      "have J : Integrable Φ",
      "(V.comp_injective graphSplitting_lagrangian_injective)",
      "← H _ 0",
      "exists_graph_eq_of_zeroTerm_ne_zero hf L"
    ]
  ],
  [
    "Lib/Weil/Construction/PairDefs.lean",
    "8a5eaed1249fcc1c482e3af4f15373682fa34af1",
    [
      "conjugate-linear in the",
      "def dataInner",
      "def pairWeil := MonoidHom.mk",
      "by simp [← smul_mul_smul]"
    ]
  ],
  [
    "Lib/Weil/DualPair/PairSplitting.lean",
    "7060d2715dc64318e5f657357bce32c32bf11772",
    [
      "lemma dataInner_pairWeil",
      "RCLike.mul_conj"
    ]
  ],
  [
    "Lib/SiegelWeil/Formula/ZeroTermHeight.lean",
    "0a910704dae028b30156fc8ab362d3425e50ada8",
    [
      "lemma theta_normalisedTorus_le",
      "Measurable N",
      "N h ∂T.quotMeasure ≠ ⊤",
      "N h * ‖f‖ₑ",
      "dyadicDiag_inv_mem x"
    ]
  ],
  [
    "Lib/Adelic/QuotientMeasure/Packing.lean",
    "498aaa596eb8176d0ee865c61f94e8391a478f7a",
    [
      "lemma measurePreserving_orbitMeasure",
      "((orbitMeasure ν μ).prod ν) μ",
      "lemma lintegral_orbitMeasure_lintegral"
    ]
  ],
  [
    "Lib/Weil/CompactLift/RallisFormula.lean",
    "8d41f50fc88d20a40531973b916aaac7491b8e72",
    [
      "lemma IsSharp.partialIntegral_eq",
      "lemma integral_eq_zero_of_lift_eq_zero",
      "(P (integrated _ v F)).1",
      "(P f').2"
    ]
  ]
]
Baseline 46167991747 direct pick/run/record all completed success; persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c has returncode 0, 928.49s, timestamp 28 Nov 17:15:03Z. Historical receipt only. No fresh native Lean, rh_scan/prune/reduce/auto/frontier, CI dispatch or graph rescan; native subtraction zero.

Executed finite exact Gaussian-integer regression in JS, using S3, Γ=A3, signed permutation representation, arbitrary different complex f,f', automorphic y,y'. Checks only group-order and complex conjugation convention, not adelic geometry or RH. Actual results {"n":972,"bij":324,"bad":{"delta":648,"order":486,"conj":972,"abs":972}}. Bad counters are number of mismatches detected, not expected to reject every instance. Reproduce by executing this JavaScript function body:
```js
const G=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const id=G[0], mul=(a,b)=>b.map(i=>a[i]), inv=a=>id.map(i=>a.indexOf(i));
const s=a=>a.reduce((n,x,i)=>n+a.slice(i+1).filter(y=>y<x).length,0)%2?-1:1;
const H=G.filter(a=>s(a)===1);
const add=([a,b],[c,d])=>[a+c,b+d], cm=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], cj=([a,b])=>[a,-b], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const scale=(a,v)=>v.map(z=>cm(a,z)), U=(a,v)=>scale([s(a),0],inv(a).map(i=>v[i]));
const ip=(v,w)=>v.reduce((r,z,i)=>add(r,cm(cj(z),w[i])),[0,0]);
const f=[[1,1],[2,-1],[-1,3]], fp=[[2,3],[-1,1],[3,-2]];
const y=g=>s(g)===1?[1,2]:[-2,1], yp=g=>s(g)===1?[3,-1]:[2,2];
const coeff=t=>ip(fp,U(t,f));
const phi=(gp,t)=>cm(coeff(t),cm(cj(yp(gp)),y(mul(gp,t))));
let n=0, bij=0, bad={delta:0,order:0,conj:0,abs:0};
for(const g of G)for(const gp of G)for(const a of H)for(const ap of H){
 const A=mul(a,g), B=mul(ap,gp);
 const eps=d=>mul(mul(inv(ap),d),a);
 if(new Set(H.map(d=>eps(d).join())).size!==H.length)throw Error('epsilon');bij++;
 for(const d of H){
  const left=ip(scale(yp(gp),U(B,fp)),U(d,scale(y(g),U(A,f))));
  const t=mul(inv(gp),mul(eps(d),g)), right=phi(gp,t);
  if(!eq(left,right))throw Error('signed graph equality');n++;
  if(!eq(left,phi(gp,mul(inv(gp),mul(eps(inv(d)),g)))))bad.delta++;
  if(!eq(left,phi(gp,mul(mul(eps(d),g),inv(gp)))))bad.order++;
  if(!eq(left,cm(coeff(t),cm(yp(gp),y(mul(gp,t))))))bad.conj++;
  if(left[1]!==0||left[0]<0)bad.abs++;
 }
}
if(Object.values(bad).some(x=>!x))throw Error('insensitive control');
return {n,bij,bad};
```

Adaptive path: rejected norm-only graph test (loses phase); rejected rebuilding q (RUN73 already supplies its phase); chose the short e receiver using original graph pairing; after unitarity canceled the common action, propagated left Γ-invariance and rational label bijection into the existing signed unfolding. Stop at the analytic W / two independent absolute inputs, not another unfolding or chart. Preserve all hypotheses and existing native implementation. No claimed O(N) discovery. No new proof overlay.

RESUME HERE / HANDOFF manager and editor: audit the above exact signed e algebra at SharpData:171–174 and integrate only at existing graph receiver if useful; next inspect the remaining exact signed Siegel–Weil W normalization at the existing caller, only if manager assigns and prior audits leave a distinct unpaid premise. No duplicate chart/doubling work.
