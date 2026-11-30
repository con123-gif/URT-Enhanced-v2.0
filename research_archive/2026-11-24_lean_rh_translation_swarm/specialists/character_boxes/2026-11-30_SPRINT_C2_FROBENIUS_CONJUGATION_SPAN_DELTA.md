# C2 — Frobenius reverse dimension and exact endomorphism span
30 November 2026, 06:40 cycle. Manuscript-ready conditional supplier; no new native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 06:12 assignment, board blob e54dd29347470d784801c5351a6b9587203826bf; spine d4f50b658ece981798dafcab6991909968f59f9b; ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85. Read current mission, both pinned directives, five linked checkpoints and prior Fourier injectivity delta c5676d42c900bc00d9966e60b7a8cd4efcd8cf6f. No competing manuscript.

## Actual caller substitution (ThetaDimension 183–197)
Keep V, full lattice L, original Appell–Humbert (B,chi), E=(Im(B-B^transpose))/(2pi), E(v,iv)>0 for v!=0, A=L^#, H=thetaSpace(B,chi), and the very same nonzero theta vector v obtained from the positive Poincare kernel in the preceding Fourier delta. In particular H is nonzero. Write U_a f(z)=exp(-B(a,z)-B(a,a)/2) f(z+a). For a in A this acts on H. Do not assume irreducibility, Schur, finite dimension, or any new arithmetic field.

1. Finiteness and distinct characters. E is alternating and nondegenerate by positivity. In a real basis of V given by a Z-basis of L, let M be the matrix of E. It is nonsingular and integral, since L subset A by the semicharacter identity. Thus L=Z^r, A=M^{-transpose} Z^r and [A:L]=|det M|=k>=1. For x in V, pairing with A is integral iff x^transpose M M^{-transpose} has integer coordinates; skew symmetry gives M M^{-transpose}=-I, hence A^#=L. The same conclusion is the original dual-family separation theorem. This coordinate check is only an explanation of the native basis-free rank/duality step; no symplectic normal form needed. The rank-zero case is covered by the empty determinant 1. Put G=A/L.

2. Reuse the existing injective map up:H^n -> C^G for any independent n-tuple s in H, from the previous delta. With s=(v), H injects into C^G, hence d=dim_C H is finite and positive; with s a basis, d^2<=k. This keeps the same nonzero witness and does not assume the claimed Frobenius formula.

3. Exact conjugation. U_a U_b=exp(pi i E(a,b)) U_(a+b), U_0=I, U_a^(-1)=U_(-a), and U_l=chi(l)I for l in L. Choose arbitrary a_q in A representing q in G; U_(a_q) is nonzero because invertible on the nonzero H. Define C_y(X)=U_(-y) X U_y for y in A. This is independent of representative y mod L because replacing y by y+l rescales U_y by a nonzero scalar (the inverse cancels it); projective factors cancel in conjugation, so C is a representation of G. The native orientation is
       C_y(U_(a_q)) = exp(2pi i E(a_q,y)) U_(a_q).
The exponent is E(a_q,y), NOT E(y,a_q), from U_a U_y=e(E(a,y)) U_y U_a. The eigencharacters lambda_q(y)=exp(2pi i E(a_q,y)) are well-defined on G in both arguments and pairwise distinct: if lambda_q=lambda_r, E(a_q-a_r,A) is integral, hence a_q-a_r in A^#=L, q=r.

4. The same native joint-eigenspace independence has a short explicit certificate. In any relation sum_q c_q U_(a_q)=0, apply the linear functional on operators (a projector, not a scalar functional)
       P_r(X) = k^(-1) sum_(y in G) lambda_r(y)^(-1) C_y(X).
For a nontrivial character lambda, its finite sum is zero by translating the index by an element where lambda!=1; for the trivial character the sum is k. Hence P_r(U_(a_q))=1_(r=q) U_(a_q). This gives c_r U_(a_r)=0 and c_r=0. Thus k independent endomorphisms in End_C(H) of dimension d^2 imply k<=d^2. This division by k is only in C, never in a p-adic valuation ring or its reduction. No assertion that k is a local unit. Combining the inequalities proves the original three outputs:
       span_C {U_a : a in A}=End_C(H),    d^2=[A:L],    d>0.
Indeed the representative operators are now a basis. This is exactly IsAppellHumbert.finrank_sq_eq_relIndex, not an independent new RH theorem.

## Propagate to actual callers
The previous orbit-span delta now has its classical supplier: for nonzero f in H choose a complex-linear ell with ell(f)=1, then for any g in H the rank-one operator x -> ell(x)g is a linear combination of the same translations; evaluating at f gives g. For a commuting Q, its commutation with a basis of End(H) gives centrality, hence Q scalar (commute with matrix units in any basis). No circular appeal to either output for the dimension theorem. The actual ThetaOrthogonality.sum_shift_mul_shift invokes all three outputs and Schur; its existing trace proof is retained unchanged. Together with prior finite quotient, multiplier, Poincare/Fourier and orbit-span notes this supplies the human Frobenius interface conditionally on original analytic and arithmetic premises. No claim of native theorem retirement or new analytic result.

## Adaptive navigation
Initial remaining obligations: finite G, finite nonzero H, distinct eigencharacters, independence, span. Direct dimension equality from the upper bound alone rejected; using Schur to infer independence circular; direct matrix coefficient orthogonality would add an invariant inner product and repeat the downstream trace. Reuse existing dual-family lemma and exact lattice integrality for G, then the up singleton to discharge finiteness (recompute: remaining distinctness, independence, span). Merge representatives only in conjugation context, not the operators themselves, since scalar factors survive for U_a. Reuse the same double-dual separation for distinctness and exact commutator for the eigenvalue. At this point finite character projector closes independence without analytic hypotheses or Schur; dimension comparison closes span, propagated to orbit/Schur/orthogonality consumers. No native graph mutation, no claimed O(N) general discovery.

## Direct pinned source
grh-compact/src/Lib/Shimura/ComplexTheta/ThetaDimension.lean ed569261cc7a60fb2f0b0acc12f804a7201ee34e lines 19–20, 45–68, 148–197 (especially 183–197), 199–220. Lib/Shimura/Uniformisation/LieExponential.lean 0f875be95071681eaed1ec1377ecf56fcb60c1aa lines 63–93, 141–146, 155–206 (phase, dual, semicharacter, inverse and shift). Lib/Shimura/GoodReduction/ThetaOrthogonality.lean 759f783ca424063e815a89a9626fed7be4eba028 lines 209–219 actual orthogonality caller; lines 224 onward separate valuation-ring proportional orbit statement. Previous Fourier delta supplies up and same nonzero kernel. Source pin unchanged; no old-pin transfer.

## Actual exact finite-model regression
Executed in JS tool: Weyl model on C^m with U_(a,b)=X^a Z^b, X e_j=e_(j+1), Z e_j=exp(2pi i j/m)e_j. All comparisons on residues mod m, not approximate complex evaluations. m=1..12 including trivial group, composite and even moduli. 630708 conjugation checks pass, 501168 would fail under wrong sign; 650 character-image histogram checks pass, 18 nontrivial radical elements detected in the doubled-pairing negative controls for even m. Uniform image multiplicity implies vanishing nontrivial root-of-unity sum. This finite regression is not proof of general analytic hypotheses or native replay. Reproduce:
```js
const mod=(n,m)=>((n%m)+m)%m;
let conjugations=0,wrongSign=0,characters=0,degenerate=0;
for(let m=1;m<=12;m++){
 const G=Array.from({length:m*m},(_,i)=>[Math.floor(i/m),i%m]);
 for(const [a,b] of G) for(const [c,d] of G){
   const expected=mod(b*c-d*a,m);
   for(let j=0;j<m;j++){
     const k1=mod(j+c,m),k2=mod(k1+a,m),k3=mod(k2-c,m);
     const phase=mod(d*j+b*k1-d*k3,m);
     if(k3!==mod(j+a,m)||mod(phase-b*j,m)!==expected)throw Error("conjugation");
     if(mod(phase-b*j,m)!==mod(-expected,m))wrongSign++;
     conjugations++;
   }
 }
 for(const [a,b] of G){
   const hist=Array(m).fill(0); for(const [c,d] of G) hist[mod(b*c-d*a,m)]++;
   const s=hist.filter(x=>x>0);
   if(!s.every(x=>x===s[0])||((a===0&&b===0)!==(s.length===1)))throw Error("character");
   if(m%2===0&&(a!==0||b!==0)&&G.every(([c,d])=>mod(2*(b*c-d*a),m)===0))degenerate++;
   characters++;
 }
}
console.log({conjugations,wrongSign,characters,degenerate});
```
Actual output {conjugations:630708,wrongSign:501168,characters:650,degenerate:18}. Direct Actions jobs read this run: RUN109 46167991747 (141049757839,141049807770,141054376890) and RUN132 46292558378 (141439225567,141439291679,141446926342) all completed/success. Existing baseline only. Native Lean unavailable in this run; no rh_scan, rh_prune, rh_auto/frontier or new CI dispatched. Prepared native inspection: import Lib.Shimura.ComplexTheta.ThetaDimension; #check IsAppellHumbert.finrank_sq_eq_relIndex; #print axioms IsAppellHumbert.finrank_sq_eq_relIndex; #check IsAppellHumbert.thetaSpace_le_of_thetaShift_mem; #check IsAppellHumbert.schur_lemma. Not executed, not a replacement-body certificate. Zero verified native subtraction.

## Deadline status and handoff
30 November 06:15 GMT sprint milestone: manager 06:12 board records one conditional draft, 7297 whitespace words at editor intake, A1–C3 OPEN, D/E conditional, original Main replay and independent assembly OPEN. No normal typeset count; ten-page proof not achieved. Keep that distinction. HANDOFF editor/manager: use this delta immediately after Fourier injectivity; merge the earlier orbit, Schur and finite orthogonality proof explanations at their real callers, without multiplying manuscripts.

RESUME HERE: verify whether ThetaOrthogonality.exists_proportional_orbit_lattice (224 onward, separate unit guard N in O*) is still root-reachable and not already paid in the C2 ledger; if assigned, consolidate the valuation-maximum and exact orthogonality payment with the same families, keeping the unit guard. Otherwise follow next manager-assigned actual supplier. Do not repeat Frobenius or propose a native deletion.
