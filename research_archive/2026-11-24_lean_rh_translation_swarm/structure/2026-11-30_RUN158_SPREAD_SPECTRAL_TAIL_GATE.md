# RUN158 — exact spectral-tail gate at the original spread caller (30 November 2026)

Status: source-matched conventional mathematics; **conditional replacement of one scalar input, not a proved new Filling estimate, not native replay, not source subtraction**. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Manager 16:15 board 6fc8ae429a2ea42d67af12d4a62a9f746aa2a6c8 followed (supersedes previous crude_rows next action). Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 2852bd0d5cbdd37cf62f776f25b02c030664adff, live spine 19355e83564bf4f7b4dfc13125449bb10f8ec054, detailed manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7, SWARM_PROTOCOL 4b77b161d6876915c15cea5a4d4a519beaf5de74 and root AGENTS read; five lightning checkpoints fetched; three historical directive versions checked. RUN130 source-owned census and the existing spine's moment receiver already establish the Hilbert–Schmidt route; do not duplicate it as a new result.

## 1. Actual source and context

New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 301–345: Fits.exists_translate_finrank_comap_le. Its sole original caller New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76 lines 22–40, and downstream finrank_rows_ne_zero at 45–47, unchanged. New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 lines 56–92 defines dyadSum, the rank receiver and IsSpread. New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 268–276 gives columnDim and mainEnergy. Preserve S.IsAdmissible, WeilData, finite complex module, unitary coefficient hρ, amplitude hQ, both central projectors hg, both bad shares hb, c>0, rank/mass hD, all quantifiers. Native conclusion IsSpread with η=(19/2)b^-4, not the later relaxed b^-2.

Let n=columnDim, e=b^-4, G=S.GRes, M=besselDegree·mass>0, P=Q/sqrt(cν) for ν=unipCovolume>0, Π=ρ.asAlgebraHom(piTensorElem g), m=rank Π. Set T=|G|^-1 Σ_s ρ(s)PP*ρ(s)* and A=ΠTΠ restricted to im Π. The native normalization and central projection identities give δ=Σ_j||(P*P-I)e_j||≤en (Moments 320–327), and β=tr((I-Π)PP*)≤4en (317–318,338–345). Both remain essential. The original mass bound m≤|G|M remains. The source already uses the raw energy supplier sum_le_of_positive_type at 333, with A(empty) in its fixing-set notation, giving tr(T²)≤(1+9e)n²/(|G|M). These are inputs, not new results of this run.

## 2. New exact alternative gate at the SAME receiver

For each F⊂im Π, f=dim F, let K_s=(Πρ(s)Q)^-1 F, equivalently using P since cν>0. On K_s, ρ(s)P takes values in F⊕ker Π, an orthogonal sum. For its orthonormal basis, squared norm sum differs from dim K_s by at most δ: write the difference as tr((I-P*P)Π_K), then expand in the standard column basis and use ||Π_K e_j||≤1. Extend each of the two projected squared norm sums to a full domain basis by nonnegativity. Thus

    dim K_s ≤ δ + ||Π_F ρ(s)P||_HS² + ||(I-Π)ρ(s)P||_HS².

Average, using commutation Πρ(s)=ρ(s)Π and cyclic trace:

    mean_s dim K_s ≤ δ+β+tr(Π_F A).

If n=0 the result is immediate. If m=0 and n>0, Π=0, β=tr(PP*)≥n-δ, impossible since δ+β≤5en<n (b≥1000). Hence m>0 in the nontrivial case; no division by zero.

For α=n/(2m), define the positive spectral part H_+=(H+|H|)/2 of a Hermitian H. Spectral decomposition gives the EXACT identity

    max_{F⊂im Π} {tr(Π_F A) - α dim F} = tr((A-α I)_+).

Indeed the left trace is Σ_j (λ_j-α)||Π_F v_j||² in an orthonormal eigenbasis, each weight between 0 and 1; choose F spanned by eigenvectors of positive coefficients. Therefore the following single scalar gate suffices for the *original* IsSpread conclusion:

    tr((A - n/(2m) I)_+) ≤ n/2 + (9/2)e n.                (S)

Combine with δ+β≤5en to get mean dim K_s≤n[(1+f/m)/2+(19/2)e], then choose a translate no greater than the mean. More precisely the RHS in (S) may be replaced by n/2+(19/2)en-δ-β. No change of quantifier or of the same P, Π, F, both original norm/energy interfaces, or final spread coefficient.

This gate is equivalent to the uniform *averaged trace upper bound* at the receiver, not equivalent to IsSpread itself (which may hold without this averaging estimate). It is weaker than the raw second-moment input. For x≥0, (x-1/2)_+≤x²/2, since x²/2≥0 and x²/2-(x-1/2)=(x-1)²/2. Apply to x=mλ/n. Then

    tr((A-αI)_+) ≤ (m/(2n)) tr(A²)
                  ≤ (m/(2n)) tr(T²)
                  ≤ (1+9e)n/2.

The middle inequality follows by block matrix HS orthogonal decomposition in im Π⊕ker Π. This recovers (S) using the original energy and mass bound, so **no mathematical dependency has been removed** by the deduction alone.

A lower spectral tail formulation of (S), via tr(H_+)=tr(H)+tr((-H)_+), is

    tr((αI-A)_+) ≤ n-tr(A)+(9/2)en.

Since tr(A)≤tr(PP*)≤(1+e)n, a sufficient (not equivalent) direct low-spectrum bound is tr((αI-A)_+)≤(7/2)en. This is the precise smaller alternative to pursue if a direct coefficient/representation-theoretic estimate exists. It does not follow from the known trace alone.

## 3. Dynamic branch controls and independent ordinary-math proof

Trace-only branch rejected: G=C2 acting trivially on V=C², both g_i=1 (take the other group factor trivial), Π=I, P: C→C² maps 1 to (1,0). n=1, m=2, M=1, |G|=2; δ=β=0, bad shares zero, rank bound exact, unitary. F=span(1,0) gives dim K_s=1 for every s; desired RHS=3/4+19/(2b^4)<1 for b≥1000. Even positive type holds for Θ(s)=||P*ρ(s)P||² (constant 1). This is a countermodel to the abstract trace/rank/unitarity-only inference, **not** an example of admissible native Filling data or a contradiction to hQ or the native energy theorem.

Strict weakening control: use G=C2 acting by diag(1,-1), same n,m,M,Π, P1=(sqrt(3)/2,1/2). Then δ=β=0, A=T=diag(3/4,1/4). (S) holds because positive part trace=1/2. But tr(T²)=5/8>(1+9e)/2 for b≥1000. Therefore even in exact-Gram unitary finite models the spectral-tail gate is genuinely weaker than the energy bound; this does not establish it for native coefficients.

Adaptive route: follow the actual rank receiver → try trace only → explicit countermodel → retain both native norm/trace premises → merge all F into the single spectral gate using their common A and exact quantifier → compare original energy and alternative by scalar inequality → strict weakening example → backtrack from assuming (S) free. No repeated full-graph scan, no generic O(N) claim. The exact missing mathematics is (S) for actual normalized Petersson coefficient A, or the original positive-type energy bound. The current spine's existing argument remains the preferred proven conditional receiver; do not append duplicate rank exposition.

Possible next direct estimate in actual representation: decompose im Π=⊕_π W_π⊗C^{k_π}, d_π=dim W_π. Schur orthogonality of finite unitary representations identifies the group twirl A on each block as I_W⊗B_π/d_π, with B_π the partial trace over W_π of the diagonal π block of ΠPP*Π. Thus the left side of (S) is exactly Σ_π tr((B_π-d_πα I)_+). To bypass raw moment/sieve, one needs a genuinely quantitative estimate of these same multiplicity matrices (not mere centrality or Schur's lemma; multiplicities are not assumed one). No such estimate was proved here. Neither rank/mass nor known global bad shares imply it.

## 4. Actual checks, accounting, handoff

Executed JavaScript exact integer controls in this run, reproducible:
```js
let scalar=0,spectra=0,subsetChecks=0;
for(let q=1;q<=100;q++)for(let p=0;p<=400;p++){
 if(Math.max(2*p-q,0)*q>p*p)throw Error("scalar");scalar++;
}
for(let m=1;m<=5;m++)for(let code=0;code<5**m;code++){
 let a=Array.from({length:m},(_,i)=>Math.floor(code/5**i)%5),
 s=a.map(v=>2*v-4),pos=s.reduce((x,y)=>x+Math.max(y,0),0),max=-Infinity;
 for(let mask=0;mask<2**m;mask++){
  let t=s.reduce((x,y,i)=>x+((mask>>i)&1)*y,0);
  if(t>pos)throw Error("subset");max=Math.max(max,t);subsetChecks++;
 }
 if(max!==pos)throw Error("max");spectra++;
}
const B=1000n**4n;
if(!(5n*B>4n*(B+9n)))throw Error("strict weakening");
if(!(3n*B+38n<4n*B))throw Error("trace control");
console.log({scalar,spectra,subsetChecks});
```
Actual counts: scalar 40,100; spectra 3,905; subset comparisons 111,110; both negative/strict controls passed. Enumeration is a diagonal finite-model arithmetic check, not verification of native matrices or the proof itself. Direct GitHub jobs receipts 46167991747, 46292558378, 46437806433 all 9/9 completed/success (last is cached-entry literal acceptance, not clean rebuild). No new Lean build or scanner. Source accounting: original theorem lines 301–345 span 45 physical lines including signature, 38 body lines (308–345). No complete native replacement, no kernel source map used to assert savings. **Zero approved deletions and zero verified net source reduction**. Do not stage or dispatch.

Re-rank: the spread gate is now blocked at an actual quantitative spectral-tail estimate, not abstract rank algebra. Keep manager's denominatorLe_rowBudget alternative (source DenominatorBound.lean 5889d96fe1a6ad7926e0df09a7d183232f91c534 lines 47–130, common eigensystem/normaliser/base-level/prime-triangle chain) and Data.crude_rows alternative (CrudeRows.lean e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c, first surjective grid/period source at 19–39). Neither has a proved direct bypass; denominator conditional 586 apparently named is an opportunity count, crude_rows 531 project declarations from RUN157 not a comparable named count. Do not replace either merely on graph size. All original premises and native routes preserved. A1–C3 OPEN, independent human proof OPEN.

**RESUME HERE:** inspect the actual same projected principal representation and Petersson coefficients for an independent bound of Σ_π tr((B_π-d_πα I)_+)≤(1+9e)n/2, without invoking the original raw moment. If no quantitative multiplicity bound is available, hand off this precise blocker and pivot to manager-selected denominator junction, not another rank-only reformulation. No alternative manuscript, duplicate CI or protected workflow edits.
