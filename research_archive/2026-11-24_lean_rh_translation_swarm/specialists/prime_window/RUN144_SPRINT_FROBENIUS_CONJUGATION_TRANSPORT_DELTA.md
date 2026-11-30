# RUN144 — A1 Frobenius conjugation transport at the actual projector
30 November 2026. Source-matched human derivation; no new native Lean body or independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Actual interface and exact scope
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. New/TwistedHecke/FrobeniusFactors.lean c6cb25c36279a298cf4de03a6b788786354e00f3, 19–56: frobOperator_map; TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, letterMatrix, letterRep, deepIndicator, twoBlock, map; ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf, 21–28: conjSubst and map_C_mul_mul_C; ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, 167–178: key in exists_projector. Original N≠0, finite k, natural r,ℓ,n, W commutative local, O,R commutative, twisting data T, h∈levi W (twoBlock k r), arbitrary ring map χ:R→O and arbitrary matrices ψ(s,d) over R. No invertibility of ψ, no domain/valuation/characteristic-zero premise for this particular transport. At the actual projector retain its stronger original ring and all degree/excess/divisibility hypotheses.

## One row calculation covers both orientations
Fix letter s. Put H=ι_s(h), J=ι_s(h⁻¹)=H⁻¹, X_d=χ(ψ(s,d)), P_m=X_(m−1)⋯X_0, P_0=I. The reverse order is essential. Applying χ to the original product gives P_m. Products of conjugated factors are H P_m J by exact cancellation of adjacent JH, including m=0. Write f_s(M)=M for even s and adj(M)^T for odd s. With L=letterMatrix(s,h) and L⁻¹=letterMatrix(s,h⁻¹), both cases give
    f_s(H P_m J) = L f_s(P_m) L⁻¹.                         (1)
Even: L=H, L⁻¹=J. Odd: L=J^T, L⁻¹=H^T. Over any commutative ring adj(AB)=adj(B)adj(A), and adj(H)=det(H)J, adj(J)=det(J)H. Since det(H)det(J)=1, transposing gives adj(H P_m J)^T=J^T adj(P_m)^T H^T. This uses no inverse of P_m; χ commutes with adjugate by the cofactor polynomial formula.

Crucial row-dependent length: m_b=ℓ+deepIndicator(r,(b,s)). Define B_s(b,c)=f_s(P_(m_b))(b,c), and C_s analogously after conjugating every X_d. H,J,H^T,J^T have zero entries between the original two Levi blocks (h and h⁻¹ belong to the same Levi). Thus L_(b,u)≠0 implies m_u=m_b, including the parity reversal of depth. Apply (1) separately to the row:
    C_s(b,c)=Σ_(u,v) L_(b,u) f_s(P_(m_b))(u,v) (L⁻¹)_(v,c)
            =Σ_(u,v) L_(b,u) B_s(u,v) (L⁻¹)_(v,c).
Hence B_s=L⁻¹ C_s L.                         (2)
This is the only nontrivial row-mixing step; no claim for general GL conjugators. The equality holds for empty block cases as well. Do not exchange row and column depth or use the even orientation in the odd letter.

Take the degree-n symmetric-power substitution matrices (multiplicative, polynomial in entries, hence natural for χ), then the finite Kronecker product over the SAME letters. Both operations preserve ordered products; letterRep(s) factors are exactly the L and L⁻¹ above. This yields the original orientation, not its inverse:
    χ(frobOperator(T,ψ)) =
      ρ(h⁻¹) frobOperator(T, (s,d)↦ι_s(h)χ(ψ(s,d))ι_s(h⁻¹)) ρ(h).     (3)
No divisibility by p is needed for (3). It works even for singular P_m and rings with zero divisors.

## Exact insertion at key, not a new projector
Let g be the SAME original Levi element in ElementaryDivisors.lean 167–178. The ring map is χ=eval₂Hom C with variable image in the polynomial ring of all letters given by renaming conjSubst(ι_j,g)(X_(b,c)). On the generic variable matrix X_j, this is H_j⁻¹ X_j H_j, H_j=ι_j(g), not H_j X_j H_j⁻¹. Consequently χ sends each generic Frobenius factor at j=s−d to entrywise P^d powers of H_j⁻¹ X_j H_j. Formula (3) supplies precisely
    ψ'(s,d)=H_s (H_(s−d)⁻¹ X_(s−d) H_(s−d))^[P^d] H_s⁻¹,
the family required by pow_dvd_coeff_conj_frobOperator in RUN143. Powers here are entrywise, not matrix powers. Apply the same tensor mean S(l), O-linear, to (3). Constants ρ(g⁻¹),ρ(g) pass outside the mean by map_C_mul_mul_C. Therefore the tested vector pairing is exactly
    y^T Z(m) F = (y^Tρ(g⁻¹)) [S(l) entrywise applied to frobOperator(ψ')] (ρ(g)F).
The source equality m_j(f)=l_j(conjSubst(ι_j,g)f) ensures the left side is the actual mean, not a new choice of g or S. Expanding only the tensor mean gives the products of l_j(monomial ν_j) in the original key. Their zero-or-weight conditions and RUN143 divisibility, including strict threshold and all row/column orientations, give the ideal membership termwise. This transport is shared by both image and pairing tests; the distinct diagonal intertwiner is still required and is NOT paid by (3).

**Editor intake (replace rather than append):** conjugation of ordered products cancels interior factors; even letters use H_s, odd adjugate-transpose letters use H_s^{-T}, with determinant factors cancelling. The original two-block Levi preserves row lengths ℓ+deepIndicator, so the row-selected matrix has the same conjugation law. Symmetric powers and Kronecker products transport it to ρ(g⁻¹)Qρ(g); the actual inverse-conjugate variable substitution and O-linear tensor mean give the same coefficient family and tested row y^Tρ(g⁻¹). Keep all original coefficient and mean hypotheses and the independent diagonal intertwiner.

## Executed exact finite regression (JavaScript, not Lean)
Reproduce by invoking check() below. All calculations use small integers modulo 4,8,9,11; no floating approximation of identities. This checks row assembly with both parity choices, variable depths, ordered products, singular zero products, and two deliberate wrong routes.
```js
function check(){
let pass=0,zero=0,nonLevi=0,wrongOdd=0;const k=3;
for(const q of [4,8,9,11]){
 const m=x=>(x%q+q)%q, mat=f=>Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>m(f(i,j)))),I=mat((i,j)=>+(i===j)),mul=(A,B)=>mat((i,j)=>A[i].reduce((s,v,l)=>s+v*B[l][j],0)),tr=A=>mat((i,j)=>A[j][i]),eq=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
 const adjT=A=>mat((i,j)=>{let u=[0,1,2].filter(x=>x!==i),v=[0,1,2].filter(x=>x!==j);return (-1)**(i+j)*(A[u[0]][v[0]]*A[u[1]][v[1]]-A[u[0]][v[1]]*A[u[1]][v[0]])});
 for(const r of [1,2])for(const odd of [false,true])for(const l of [0,1,2,3])for(let t=0;t<q;t++)for(let z=0;z<8;z++){
  const a=r===1?1:0,b=a+1,H=mat((i,j)=>I[i][j]+(i===a&&j===b?t:0)),J=mat((i,j)=>I[i][j]-(i===a&&j===b?t:0));
  const Q=Array.from({length:l+1},(_,d)=>mat((i,j)=>z===0?0:(d+1)*(i+2)*(j+1)+z*(i===j)+i+j*j+z*d*j));
  const depth=i=>+(odd?i<r:i>=r),f=A=>odd?adjT(A):A,prod=(Q,u)=>Q.slice(0,u).reduce((P,A)=>mul(A,P),I),mix=Q=>mat((i,j)=>f(prod(Q,l+depth(i)))[i][j]);
  const B=mix(Q),C=mix(Q.map(A=>mul(mul(H,A),J))),L=odd?tr(J):H,R=odd?tr(H):J;
  if(!eq(C,mul(mul(L,B),R)))throw Error("transport");pass++;if(z===0)zero++;
  const Hx=mat((i,j)=>I[i][j]+(i===0&&j===2?t:0)),Jx=mat((i,j)=>I[i][j]-(i===0&&j===2?t:0));
  if(!eq(mix(Q.map(A=>mul(mul(Hx,A),Jx))),mul(mul(odd?tr(Jx):Hx,B),odd?tr(Hx):Jx)))nonLevi++;
  if(odd&&!eq(C,mul(mul(H,B),J)))wrongOdd++;
 }
}
return {pass,zero,nonLevi,wrongOdd};
}
console.log(check());
```
Actual output: pass=4096, zero=512 (zero-input cases, may have empty product), nonLevi=2888, wrongOdd=1330. Negative counts are counterexamples to proposed broader identities, not failures of the correct theorem. Finite check is at the row-matrix level, not a universal proof or native caller check.

## Adaptive selection, scope, evidence
Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board c4d53920367e2473425169112ae2f152156b1298 (04:13), spine bd4e2cede1f7a3ca45c49f50fc61a72533aa56a3, ledger 3118befcccad9340d8e39519bd4fa4e9803fba6f, five URT checkpoints, AGENTS, and prior RUN143 b322c62694c483d25b2986292501dbf927fa1204. Manager assigned the transport, not repeating filtration. Initially try direct cancellation: works for full products but row selector blocks general conjugation. Backtrack to actual Levi zero pattern, then merge even/odd into (1) and reuse (2) in symmetric power/Kronecker. This closes local transport without determinant or polynomial expansion of the full operator. Follow same g into the existing key, then stop before the independent diagonal supplier. No independent audit correction to RUN143 retrieved in this cycle; leave its audit status unchanged. No new full dependency scan, source deletion, native engine execution, runtime gain or general O(N) claim. Source-matched conditional human argument, independent audit requested. Keep original native theorem body.
Fresh actual GitHub job lists RUN109 46167991747 and RUN132 46292558378 both pick/run/record completed success (6 jobs total). No new native compilation or CI dispatch; no verified source reduction. Canonical manuscript and ledger remain editor-owned; all deep A1–C3 open as in latest board.

RESUME HERE: inspect the actual diagonal-intertwiner supplier ClassMean.exists_invariant_diagonal_form (ClassMeans.lean 57 onward) and its use in ElementaryDivisors.lean 155–166, 207–208; reuse earlier audited derivations if present, otherwise derive the scoped tensor intertwiner and retain the original nonunit/degree/scaling guards. HANDOFF editor/manager/audit: replace the transport sentence at A1 with (1)–(3) and the exact caller substitution above; independently check block orientation and inverse variable substitution, without repeating filtration.
