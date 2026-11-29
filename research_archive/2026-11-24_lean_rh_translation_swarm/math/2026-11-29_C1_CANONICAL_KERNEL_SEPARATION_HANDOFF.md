# C1 in-place separation: one canonical kernel, no determinant calculation

29 November 2026. Human mathematical reduction and executed finite check; no Lean replay or measured global deletion. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; native FittingDuality blob 50c522f409cc0214163df1d26b77aede4aa8100a. Manager board 78602f4facea78dd060d45b9f37e4fea82a5234f, mission d659bda372380d2f4ce11ced0abb469a0bff9e64. This is a targeted simplification of the separation supplier in the existing annihilator-flag route (22819b2ee847cc8d90ab8a7761d8ab064a7c725e), not a competing Fitting framework.

## Exact structural identity
Let O be the native DVR, E=O^n, p nonzero, L=Phi^{-1}(N) with pE<=L, and let g:E->L be x |-> px. The composition with the quotient map to L/pL satisfies

    ker(g mod pL) = L.

Indeed px in pL iff px=py for some y in L iff x=y by torsion-freeness of E. Conversely x in L implies px in pL. This is independent of any basis, Smith normal form or determinant calculation.

Since L is a finite free O-module (submodule of the finite free E over a DVR), choose a basis. Reduction of its coordinate forms modulo p separates all nonzero classes in L/pL; coordinatewise zero is equivalent to membership in pL. Thus if x is outside L, some form Psi:E->O/(p), obtained by composing g with a reduced coordinate form, kills L but not x. Identify O/(p) with Unit -> QuotSpan p by the constant-function equivalence. The source's exact mem_of_forall_form_eq_zero follows. This applies to every intermediate lattice J containing pE, so also supplies the strict reversed annihilator chain in the already chosen finite-flag derivation. No finite residue field, rank-one assumption, or new axiom.

## Exact source and scope
FittingDuality.lean lines 255–260 currently invokes exists_matrix_addVal_det_le_length and discards its matrix, row membership and determinant bound. The upstream lemma at 160–176 already constructs g := codRestrict L (a • .id) h and a linear equivalence b from E to L. Reuse precisely those first three lines (with p, hp, hN) and set Psi_j := quotient coordinate j composed with b.symm and g. For y in L, b.symm(g(y))=p*b.symm(y as L); hence Psi_j(y)=0. Applying H at every j gives b.symm(g(x))=p*z for some z:E; lift by b, then cancel p after applying L.subtype. Keep original theorem header, no new public declarations if possible. This is an implementation plan, not compiled Lean syntax. Alternative: directly use any finite basis of L rather than proving equal rank.

RibetFirstOrder.lean blob a05cb18d1ee62520f104d41361099db4b23cbe1f lines 35–46 has two exists_cost_le_relLength invocations and a separate direct mem_of_forall_form_eq_zero in the triangle between them. All three sites keep their exact statements, N, V and shared h3 payment. In-place separation benefits the existing and flag arguments. Crucially, actual code search found other calls to exists_matrix_addVal_det_le_length in Lib/General/Algebra/BlockFittingBound.lean and New/Selmer/LinePointPowers.lean: do NOT delete the global theorem or its imports on the basis of this local substitution. The current short native separation body may even be fewer lines than the direct implementation; assess same-scope cost, not just apparent conceptual simplification. No global reachability or compression claim.

## Executed finite regression
Enumerated triangular integer lattice basis matrices [[a,b],[0,c]], a=ell^i,c=ell^j, 0<=b<a, 0<=i,j<=k, q=ell^k, with ell=2,3 and 1<=k<=3 or ell=5 and 1<=k<=2. Keep only qE<=L (ac divides bq). For every x,y in [0,q), independent membership test c|y and a|(x-b*y/c) compared with both reduced coordinates of q*(basis inverse)*(x,y) vanishing modulo q. Actual JS execution: 215 lattices, 144 non-diagonal, 88274 vector tests, 81219 outside-lattice negative cases, zero disagreements. Reproduce:

```js
let cases=0,vectors=0,violations=0,nonDiagonal=0,negative=0;
for(const p of [2,3,5]) for(let k=1;k<=(p===5?2:3);k++){
 const q=p**k;
 for(let i=0;i<=k;i++)for(let j=0;j<=k;j++){
  let a=p**i,c=p**j;
  for(let b=0;b<a;b++){
   if((b*q)%(a*c))continue;
   cases++;if(b)nonDiagonal++;
   for(let x=0;x<q;x++)for(let y=0;y<q;y++){
    let t1=(q*x*c-b*q*y)/(a*c),t2=q*y/c;
    if(!Number.isInteger(t1)||!Number.isInteger(t2))throw Error("not integer");
    const mod=z=>((z%q)+q)%q;
    let inL=y%c===0&&(x-b*(y/c))%a===0;
    const killed=mod(t1)===0&&mod(t2)===0;
    if(killed!==inL)violations++;
    if(!inL){negative++;if(killed)throw Error("negative failed")}
    vectors++;
   }
  }
 }
}
```

RESUME HERE: translator/URT evaluate the exact in-place body against the existing flag and original direct triangle; use the simpler route only if replay and net source/dependency comparison justify it. No new overlay, no duplicate compute registration. Keep RUN132 verified fallback and all human A1–C3 gaps. Registered subtractive source job status path still returned 404 at this check; no accepted deletion yet. 
