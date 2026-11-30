# RUN154 — marked Hecke coset coordinates at the actual caller

30 November 2026. Source-matched human derivation, conditional on the original global class/approximation suppliers; not native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 97eb241a110598707c2a74f28659c6e1962e1619, spine 1a4bf60644a5bc147f91b205e538f98bf6a34e45, ledger e8e52915e0124f37063db7f9bd25fff9fbbe0eab read. RUN153 dc8e250e15d6ceaf274fa7f05a9528d0b52eddb5 already supplies image/index 247–261; do not duplicate. Manager assigns independent h/hn audit to acceleration lane; leave RUN152–153 pending separate review. Both immutable mission versions fetched and five lightning checkpoints consulted. Continue at actual Columns.hasType_markOperator, rather than a further elementary-divisor variant.

## One stabilizer identity, three uses in the original caller

Source grh-compact/src/New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, lines 146–172, 178–189, 209–220, 236–239. Let r=D.ceilLogM(p), q:D.X 0 ≃ Fin D.k be the basis equivalence (NOT the common rational scaling). Retain all original hypotheses of Columns.hasType_markOperator, including marked l, hW identifying W with the valuation subring of D.E, p prime, L.p_mem, L.valuation_p, both places distinct, column level inclusion, the exact class representatives and finite residue field. Use additive normalized valuation v at l with v(p)=1, equivalently native multiplicative valuation p=exp(-1). Let K be the local maximal compact (integral matrix AND integral inverse), j_l the original completion map, B(β)=j_l(jw β), and d_l=j_l(d) with d=diag(p on q(i)<r, 1 otherwise). Put P=parahoric W (twoBlock k r). The valuation has integer values; p is a uniformizer, not merely any nonunit.

For β in GL_k(W), write the four blocks for q(i)<r and its complement. Suppress the reindexing in the display:
    d_l^(-1) B(β) d_l = [ β00     p^(-1) β01 ]
                         [ p β10          β11 ].
All entries except the upper-right block are integral automatically. The upper-right block is integral iff β01 belongs to pW, the maximal ideal, i.e. iff β belongs to P. This equivalence also holds for β^(-1); P is a subgroup, so β^(-1) belongs to P iff β does. Consequently
    d_l^(-1) B(β) d_l ∈ K  iff  β ∈ P.                 (hP)
No determinant division by a nonunit, no assumption that W is a field or that an arbitrary nonunit generates its maximal ideal. This is lines 164–172 directly, using twoBlock 21 and parahoric 178–181 of the pinned definitions.

Three uses, same d_l and P:

1. Let C_x=(ρ x).atPlace l for the original integral-above-p representative ρ(x), so C_x∈K. For δ(x,β)=C_x^(-1)B(β)d_l we have
       δ(x,β)^(-1)δ(x,β') = d_l^(-1) B(β^(-1)β') d_l.
   Hence equal right-K cosets of δ correspond exactly to equal βP classes. This is the hP input of heckeFun_eq_sum_pullback (218–220). The diagonal d_l belongs to the basic double coset of index r, by the existing diagGL_mem_basicDoubleCoset with the same uniformizer and q^{-1}({0,...,r-1}) of cardinal r; no arbitrary rank parameter. C_x and B(β) lie in K, so δ is in K d_l K.

2. For the injectivity proof at 209–217, retain the native condition g^T(g'^T)^(-1)∈P obtained from equality of the inverse-transpose coset classes. The automorphism iT(A)=(A^(-1))^T preserves K (both matrix and inverse integral), and iT(d_l)=d_l^(-1). Applying it to hP gives
       iT(d_l^(-1) B(g^T(g'^T)^(-1)) d_l)
           = d_l B(g^(-1)g') d_l^(-1) ∈ K.
   This is the exact local compact-membership input, NOT d_l^(-1)B(g^(-1)g')d_l. The remaining global class/stabilizer argument (eq_and_eq_one_of_doubleCoset_rep, classAut_columnLevel_eq_bot, level conditions) is retained and not discharged by this identity.

3. Surjectivity of the same coset chart (236–239) uses the native weak-approximation supplier, not surjectivity of the rational embedding onto the completion. Given z in K d_l K, write z=k1 d_l k2 with k1,k2∈K. The original exists_mul_mem_integralAbove applied to ρ(x)*atSplit(hl,k1), atSplit(hl,d_l^(-1)) gives γ such that A=j_l(γ) C_x k1 and d_l^(-1) A d_l both lie in K, by the two integral-above-p clauses evaluated at l using p_mem. Since C_x,k1∈K, j_l(γ)∈K, hence γ=jw(β) for β∈GL_k(W) by the original hw' (hM and the valuation-subring range/reindex equivalence). It follows that
       δ(x,β^(-1))^(-1) z = d_l^(-1) A d_l k2 ∈ K.
   This is precisely the β^(-1) witness in line 239. It uses the SAME γ for both compact conditions; separate approximations would not establish the claimed identity. Together with (1), this is the bijective parametrization of the actual right-K cosets, conditional on the retained approximation, integral representative and range suppliers. No extra independent global class witness and no density assumption.

## Source provenance and verification

Direct compact reads: TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 (twoBlock and letter convention); Lib/General/LinearAlgebra/ExtendColumns.lean 78e4142cc81dbb52e50f39dcb2be4ab1a6c41dc5 (parahoric 178–181); Lib/Weil/Unramified/HeckeGL.lean 923db13430eeb318ab80421c84b9a18a3d021ad3 (93–97); New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a (94–104, v(p)=exp(-1)). The expanded grh/src/New/UpperBound/Divisibility/HeckeEdges.lean a51b9244899ca040b5b62a64dd2006f0fabeba44 at SAME repo pin already gives parallel explanatory lemmas at 139–201, 228–276; credit this existing argument. Used for cross-reading, not imported as compact proof or claimed novel. All conclusions above are reconstructed from the compact caller itself.

Executed 12 literal source anchors against the pinned compact caller: have hP {β}, H β⁻¹, let d := diagGL, have hw', have hD, let δ x β, j l (jw β) * j l d, invTransposeGL_mem_intGL, heckeFun_eq_sum_pullback, exists_mul_mem_integralAbove p, use β⁻¹, by simpa [*] using a l hpl. Executed finite residue-model check below (534 GL2 matrices, 232740 ordered pairs, 146 counterexamples to reversed block condition, 62220 to wrong transpose orientation). This is only a residue-level sign/orientation test, not verification of general local fields or weak approximation. Existing workflow job lists freshly checked: 46167991747, 46232195227, 46292558378 all three jobs each completed/success; existing baseline only. No new native replay, scanner/pruner execution, constructor audit or source deletion. No general O(N) proof-search claim. No independent audit yet.

Reproduce finite test with Node.js (all entries in F_p, representative integer lifts; only the mod-p divisibility checks are modeled):
```js
function regression(){
 let matrices=0,wrongBlock=0,pairs=0,wrongTranspose=0;
 for(const p of [2,3,5]){
 const mod=x=>((x%p)+p)%p;
 const mul=(A,B)=>[mod(A[0]*B[0]+A[1]*B[2]),mod(A[0]*B[1]+A[1]*B[3]),mod(A[2]*B[0]+A[3]*B[2]),mod(A[2]*B[1]+A[3]*B[3])];
 const tr=A=>[A[0],A[2],A[1],A[3]];
 const inv=A=>{const d=mod(A[0]*A[3]-A[1]*A[2]);const t=Array.from({length:p},(_,i)=>i).find(i=>mod(i*d)===1);return [A[3],-A[1],-A[2],A[0]].map(x=>mod(x*t))};
 const G=[];
 for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let d=0;d<p;d++){
  if(mod(a*d-b*c)===0)continue;
  const B=[a,b,c,d],Bi=inv(B);G.push(B);
  const integral=b%p===0&&Bi[1]%p===0;
  if(integral!==(b===0))throw Error("parahoric");
  matrices++;if(integral!==(c===0))wrongBlock++;
 }
 for(const g of G)for(const h of G){
  const A=mul(tr(g),inv(tr(h))),C=mul(inv(g),h);
  if((A[1]===0)!==(C[2]===0))throw Error("transpose orientation");
  if(!tr(inv(A)).every((x,i)=>x===C[i]))throw Error("identity");
  if((A[1]===0)!==(C[1]===0))wrongTranspose++;pairs++;
 }
 }
 return {matrices,wrongBlock,pairs,wrongTranspose};
}
console.log(regression());
```

Adaptive URT: after RUN153 image closure, reuse actual parent and trace the three hP consumers rather than expand another Smith/projector branch. Entry integrality gives a shared state with identical q,W,l,d,P. Recompute: local coset uniqueness is immediate by cancellation; transpose transport requires the automorphism not ordinary transpose; coverage needs a single approximation witness, so backtrack from claiming local completion surjectivity. The remaining global injectivity/representation obligations stay live. No extra assumptions or actual proof body retired. The canonical editor can replace repeated coset exposition with the displayed shared identity and its three uses. Do not append a parallel manuscript.

RESUME HERE: at TwistedHeckeType.lean 185–189, 209–217, use the now explicit inverse-transpose compact identity to reconstruct the remaining global class/stabilizer cancellation yielding injectivity of (src,[(g^T)^(-1)]), with the same representatives, u and γ; preserve the native eq_and_eq_one_of_doubleCoset_rep supplier until its precise hypotheses are paid. HANDOFF manager/editor/audit. RUN152–153 independent review still pending; no duplicate CI.
