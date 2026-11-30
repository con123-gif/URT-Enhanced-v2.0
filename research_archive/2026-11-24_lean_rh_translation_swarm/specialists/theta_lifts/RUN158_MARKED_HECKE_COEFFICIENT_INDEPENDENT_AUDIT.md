# RUN158 — independent audit of marked Hecke coefficient seam

30 November 2026. **ACCEPT, scoped human identity only**; full hY conditional on actual coset coverage. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 17:12 assigns independent audit of prime-window RUN156 (blob a86ba0f34572a140a448640d3f4c72d73dbb9ba5), not another Frobenius derivation. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, both historical directives and five linked checkpoints inspected; spine 9093cd6ecb98b7e939daff973023add022038f5f (9796 whitespace words), ledger and AGENTS read. No edits to canonical spine or ledger.

## Exact receiver and proof

Direct compact reads: New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, actual theorem Columns.hasType_markOperator at 146 onward; 173–174 hψ, 184–202 δ,G,hγ,hε,hm,J and convert; 218–235 coefficient; **236–239 coverage** (RUN156's reference 233–235 for coverage is three lines early in this pinned blob). New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 at 55–74,131–133; New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 at 217–224. Independent crosscheck expanded grh/src/New/UpperBound/Divisibility/HeckeEdges.lean a51b9244899ca040b5b62a64dd2006f0fabeba44 at 512–559,568–579,590–623 (same identities, not imported). Keep all native premises T,hp,e,t,hS,hc,hA,big, level, reps and hψ. Fix actual edge (x,b). Set β=b.out, g=g(x,b), d=diag(p if q(i)<r else 1), r=ceilLogM p, n=D.a; γ=jw(β)d jw(g) by hγ. In the field let C_s=(Φ(t s)∘conj)(γ)^T in q numbering, c_s=p for even and 1 otherwise. Let L_s be the letterMatrix after coefficient inclusion. Then

    c_s C_s = L_s(g⁻¹) D_s L_s(β⁻¹),
    D_s=diag(p^(deepIndicator(i,s))).

Even: unitarity gives conjugate transpose γ⁻¹; inverse reverses factors, and p d⁻¹ has 1 below r and p at/above r. Odd: direct transpose reverses factors; the inverse in the odd letterMatrix cancels each inverse input, leaving g^T and β^T under Φ∘conj and the original d. The scalar uses p≠0 in the field only; p stays a nonunit in O, and all factors on RHS belong to O by their original definitions. No inversion of p in O and no commuting of a diagonal past a general matrix.

For multi-index a=(a_i) of degree n, Sym^n(D_s) has diagonal entry p^(Σ_i a_i deepIndicator(i,s)), by its action on the monomial X^a. Tensoring adds the exponents, giving exactly diagonal(p^depth) by the native definition; Sym multiplicativity and entrywise coefficient inclusion commute with products. For hψ use the actual one-row Schur equivalence, not an arbitrary identification with the dual: its coefficient at (i,j) equals the symmetric-power coefficient at (ψ(j),ψ(i)) after transpose and multiplication by c_s^n. The decomposition J at 200–202 therefore gives the combined formula (RHS mapped to C):

    p^markExponent Schur_all(γ)_{ij}
      = u_e[(J i).2,(J j).2] ·
        [letterRep(n,g⁻¹) diag(p^depth) letterRep(n,β⁻¹)]_{(J j).1,(J i).1}.

Indeed ∏_s c_s^n=p^(n #even)=p^markExponent by hA. Unmarked τ: hm supplies m(e,τ) in GL over embValRing, not an assumed common lift. When τ is a top use the original integrality of γ at its conjugate-induced place through H,hKw,r1; when outside tops the zero-degree Schur action is 1, as hψ gives. The unmarked product is u=(weylRep _ 0).toHomUnits∘m, with original (i,j) order. The marked product has the REVERSED order only, exactly as ElementaryDivisors hY. Multiplying by the same F(src(e),j), summing j and b and using hε and G gives hY once the original coset cover is paid. No division of coefficient identities by a possibly vanishing Schur value, no extra factorial normalization, no surjectivity of coefficient inclusion, no identification of two local frames.

**Manuscript intake:** the displayed two identities plus the monomial depth observation suffice to replace duplicate parity/weight coefficient prose at the existing A1 hY paragraph. The one-row equivalence and unmarked integrality suppliers retain their exact source scope. Full coset coverage, actual projectors, depth and other A1 obligations stay OPEN. No separate variant or wrapper.

Adaptive local search: choose hY receiver; inspect direct coefficient expansion versus letter identity versus moving depth globally. Reject moving diagonal globally and identical parity normalization. Solve even with field unitarity, then recompute: odd only needs transpose and inverse-letter cancellation. Merge at the context-bound L_s identity; after this, symmetric power/tensor homogeneity replaces full coefficient expansion. Recompute: remaining seam is hψ and unmarked hm, then actual cover. No full graph scan, no O(N) proof discovery claim or branch retirement.

## Independent integer regression (executed JS)
Use unimodular integer g,β (det ±1), p=2,3,5, r=0,1,2; no modular field inverse of p. In even case clear the field denominator det γ using adjugate, then check symmetric degree 0..3 via independent binomial coefficient formula and mixed even/odd tensor entry indices. Odd uses direct transpose. These are algebra-only auxiliary models after unitarity, not native unitary matrices or proofs of hψ/hm. End block sizes are negative/boundary algebra controls, not HeckeSizes claims.

```js
function audit(){
const mul=(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]];
const tr=A=>[A[0],A[2],A[1],A[3]],adj=A=>[A[3],-A[1],-A[2],A[0]],det=A=>A[0]*A[3]-A[1]*A[2],sc=(A,c)=>A.map(x=>x*c),inv=A=>sc(adj(A),det(A)),eq=(A,B)=>A.every((x,i)=>x===B[i]);
const choose=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
const sym=(A,n)=>Array.from({length:(n+1)**2},(_,ij)=>{let i=Math.floor(ij/(n+1)),j=ij%(n+1),s=0n;for(let t=0;t<=j;t++){let u=i-t;if(u<0||u>n-j)continue;s+=choose(j,t)*choose(n-j,u)*A[0]**BigInt(t)*A[2]**BigInt(j-t)*A[1]**BigInt(u)*A[3]**BigInt(n-j-u)}return s});
const mm=(A,B,n)=>Array.from({length:(n+1)**2},(_,ij)=>{let i=Math.floor(ij/(n+1)),j=ij%(n+1),v=0n;for(let t=0;t<=n;t++)v+=A[i*(n+1)+t]*B[t*(n+1)+j];return v});
const G=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){let A=[a,b,c,d].map(BigInt);if(det(A)===1n||det(A)===-1n)G.push(A)}
const H=G.filter((_,i)=>i%5===0);let letters=0,symmetric=0,tensorEntries=0,badOrder=0,badIndex=0;
for(const p of [2n,3n,5n])for(const g of H)for(const b of H)for(let r=0;r<=2;r++){
const d=[r>0?p:1n,0n,0n,r>1?p:1n],de=[r>0?1n:p,0n,0n,r>1?1n:p],gamma=mul(mul(b,d),g),D=det(gamma),Pe=mul(mul(inv(g),de),inv(b)),Po=mul(mul(tr(g),d),tr(b));
if(!eq(sc(adj(gamma),p),sc(Pe,D))||!eq(tr(gamma),Po))throw Error("letter");letters+=2;
if(!eq(Pe,mul(mul(inv(b),de),inv(g))))badOrder++;
for(let n=0;n<=3;n++){const e=mm(mm(sym(inv(g),n),sym(de,n),n),sym(inv(b),n),n),o=mm(mm(sym(tr(g),n),sym(d,n),n),sym(tr(b),n),n),ae=sym(adj(gamma),n),ao=sym(tr(gamma),n),pn=p**BigInt(n),dn=D**BigInt(n);
if(!eq(sc(ae,pn),sc(e,dn))||!eq(ao,o))throw Error("sym");symmetric+=2;
for(let i=0;i<=n;i++)for(let j=0;j<=n;j++)for(let k=0;k<=n;k++)for(let l=0;l<=n;l++){let a=j*(n+1)+i,bb=l*(n+1)+k;
if(pn*ae[a]*ao[bb]!==dn*e[a]*o[bb])throw Error("tensor");
if(pn*ae[a]*ao[bb]!==dn*e[i*(n+1)+j]*o[k*(n+1)+l])badIndex++;
tensorEntries++;}
}}
return {matrices:G.length,sample:H.length,letters,symmetric,tensorEntries,badOrder,badIndex}}
console.log(audit())
```
Actual output {"matrices":104,"sample":21,"letters":7938,"symmetric":31752,"tensorEntries":1405026,"badOrder":3686,"badIndex":881812}. The last two counts are mismatches against deliberately wrong alternatives, not distinct native counterexamples. Existing native jobs 46167991747 and 46437806433 directly fetched, six completed/success; latter cached original entry, not a clean full replay. No new Lean compilation, rh_scan/prune/reduce/auto/frontier, graph retirement, or source reduction. No native dispatch; preserve baseline. Full RH and ten-page assembly OPEN.

RESUME HERE: handoff independent scoped acceptance to manager/editor and prime-window; prime-window owns original coverage at TwistedHeckeType 236–239, so do not duplicate that work. Theta next follow manager board; if no reassignment, check prior notes then WeilDataOfE 59–91 residue-degree receiver conditional on independent RUN157 audit. Preserve primitive-order and n=0 guards.
