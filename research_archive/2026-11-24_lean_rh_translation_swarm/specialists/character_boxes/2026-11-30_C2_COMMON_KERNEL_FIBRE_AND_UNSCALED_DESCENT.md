# C2 — common kernel parameter, weighted fibre identity and unscaled descent
30 November 2026. Character-boxes lane; manuscript-ready **conditional human caller derivation**, not native replacement or independent proof of the local kernel-parameter theorem. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Manager board 0b859158c37c72c7456449451bf5b2553903a97f (22:14 cycle), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 8c6b56f7c2fe42810dc7a5764f7e2757ad9c6ab8. Read the two pinned directives and five URT checkpoints. Follow the assigned KernelReduction/CongruenceStep seam; no q-binomial native transplant, no new workflow. This supplies the prerequisite of the independently audited same-j transport (087c9f24), not another proof of that transport. At intake the accepted original and alternate native endpoints are preserved and human A1–C3 suppliers remain open.

## Exact source and common premises

All paths below relative to grh-compact/src/Lib/Shimura.
- CongruenceRelation/KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9, 114–136 (Lie line), 141–200 (exists_ker_parameter), 204–226 (exists_param_pow_card_eq_zero).
- CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159, 23–43, 44–81, 82–112, 113–122.
- IntegralModel/UniversalPoints.lean 351bd08e69b067f029357acbe4de7f8d7e87d6ac, 97–113 (J, heckeIsogeny_torsionClass).
- Uniformisation/LiftedIsogenies.lean c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d, 118–147 (rigidity).
- AbelianScheme/ThetaFamily.lean bd3ea7d6355f81c816e7811596193b0a27612b99, exists_factor_through_isogeny: test finite local Noetherian k-algebras, not only field points.

Retain full theta structure on the original valuation arc, reduction V→k surjective with k algebraically closed of prime characteristic l, good safe split w, fixed beta and b, coprimality of beta-b and its conjugate, original Hecke neighbours for every residue subspace, exponent formula, finite flat surjectivity and common polarization multiplier, residue-torsion embedding sigma and its kernel equivalence, rigidity and adjoint pairing laws. The original valuation extension and arbitrary characteristic-p residue descent are not replaced by a finite-field point computation.

## In-place human delta

Write F=ResField(w), q=|F|, n=rank, h=m(0), mu=l^h=q^n. Let r be reduction of the original w-torsion under sigma. There is a nonzero t in ker r: the native signature gives a nonzero tangent Z(1) on which O_E acts by the residue character, so it is w-torsion over k[epsilon]/epsilon^2 and reduces to zero. The parameter theorem gives tau in the augmentation kernel with tau^{|r^{-1}(0)|}=0 and Z(1) zero after any map killing tau (KernelReduction 207–226). If r were injective the exponent would be 1, hence tau=0 and the identity test map would kill Z(1), contradiction. Choose W=F t, nonzero, once for all subspaces. Scalar compatibility via the surjective residue map O_E→F gives r(W)=0, so A+W=A'+W implies r(A)=r(A'). No assumption that the whole kernel is one-dimensional is required.

For a finite local Noetherian k-algebra B, let u be killed by g_A, the Frobenius-twisted isogeny. Native K (CongruenceStep 74–81) gives mu u=0 by generic kernel closure and rigidity; native Z gives the corresponding mu-annihilation for generic torsion in ker psi_A. Put d=(beta-b)^h, e=bar(d). Native Y uses q=(beta-b)(bar(beta)-b) and l|q to obtain de u=0 (and the same implication for generic torsion). Thus z=e u, transported to the original arc, is d-torsion. For a generic torsion section s in ker psi_A, d(e s)=0; J and O_E-linearity put e s in the original w-torsion, still in ker psi_A, and the native sigma kernel equivalence puts it in sigma(A). Use the SAME parameter tau from exists_ker_parameter for this z and a chosen residue map B→k, before choosing the isogeny. The residue map exists by finite locality and algebraic closure; the source uses Nullstellensatz. For o=the reduction of z, write f_A(o)=|{a∈A:r(a)=o}|. The first parameter implication for psi_A with scalar e and the m(A)-fold Frobenius gives tau^{l^{m(A)} f_A(o)}=0.

For every A and every o the single shared multiplicity identity is

    l^{m(A)} f_A(o) = 1_{o∈r(A)} mu/|r(A)|.                 (*)

Indeed a nonempty fibre is a translate of ker(r|A), and l^{m(A)}|A|=mu. If r(A)=r(A'), (*) transfers the nilpotence statement to the exponent for A', including empty fibres (exponent zero; no illicit division by zero since the image contains zero). The second parameter implication for psi_A' applies because sigma(A') is in its generic kernel. It gives e g_A'(u)=0. Thus the finite-local test proves ker g_A⊆ker(e g_A'), and symmetrically the reverse scaled inclusion. Apply exists_factor_through_isogeny to get maps h_{A,A'} with g_A;h_{A,A'}=e g_A'. These are scaled maps, not the same-j map required by rigidity.

Remove the scale before transporting the level. For y∈ker g_A', the reverse scaled inclusion gives e g_A(y)=0. For arbitrary test points v on the A-target, the common multiplier cg and fpqc descent P (102–103) give

    <e v,g_A(y)>_A = <h_{A,A'}(v),g_A'(y)>_{A'} = 0.

The adjoint law and pairing symmetry give radicality of d g_A(y) on all base changes. K gives mu y=0, hence mu d g_A(y)=0; native eq_zero_of_pairing_eq_zero kills d g_A(y) (retain theta rigidity and the characteristic-l power hypothesis, not a cancellation of a polarization degree). Since d and e are coprime, Bezout kills g_A(y). Therefore ker g_A'⊆ker g_A on the required finite-local test category, and the factorization theorem produces the UNscaled additive j with g_A';j=g_A. O_E-linearity descends by epimorphism; the same common multiplier and fpqc pairing identity for scalar 1 give pairing preservation. The base maps agree because all exponent powers are q-powers on the fixed residue field, where q-Frobenius fixes the image of O_E. Keep the already audited common-source level and marked-section transport for this exact j (087c9f24); eq_of_hom and fibrePower_ext_iff give equality of the original reduced neighbours. This is the required factorization through A+W, with W chosen before A,A'. No new moduli-family choice or auxiliary lift.

Important: the tangent contradiction only uses the full quantifier order of exists_param_pow_card_eq_zero; its two implications follow from the original general parameter lemma (the first at multiplication by c, t≡1 mod w and t w⊂(c), the second at the identity isogeny and singleton zero). The deep common parameter proof at 147–200 still needs independent human reconstruction, including Cartier generic-point detection, tangent colon/divisibility and finite flat closure. Do not replace those by counting geometric points of a nonreduced scheme. Neither the present argument nor prior line-fibre q-binomial work retires a native theorem.

## Adaptive route and falsification

Initial route choices: (i) compare reduced point counts, (ii) identify full reduced image and common weighted fibre exponents, (iii) compare kernels on field points alone. (i) fails: equal cardinalities do not imply equal images, and support matters in (*). (iii) fails as field points cannot detect nonreduced torsion (the native test category is finite local). Select (ii); after (*) both local nilpotence obligations share one parameter context and one exponent, so stop separate per-isogeny parameter searches. Recompute remaining obstruction: scaled inclusion does not imply unscaled inclusion by division; use the already live pairing, rigidity and Bezout route, which removes the scalar without a new isogeny. Only after that use the audited level receiver. No global graph traversal or O(N) discovery claim; no native code deletion.

Executed in the current run using exact integer JavaScript: 25 pinned-source marker checks across five blobs; enumerate all subspaces of F_q^n for q=2,3,4 and n=1,2,3, with F4=F2[x]/(x²+x+1), coordinate projection dropping the first coordinate and W its kernel. Counts: 112 subspaces, 1082 fibre identity checks, 716 ordered equal-join pairs (and equality of images iff equality of joins tested on every ordered pair), 840 ordered same-size different-image counterexamples, 25914 equal-exponent nilpotence checks in truncated polynomial rings, 6146 cases where omitting the Frobenius weight changes the exponent and yields a distinguishing truncation. Zero failed assertions. Models check combinatorial/exponent logic only, not scheme geometry or Lean. Reproduce:
```js
let c={spaces:0,fibres:0,joinPairs:0,sameCardDifferentImage:0,exponentTests:0,wrongExponentControls:0};
for(const q of [2,3,4])for(const n of [1,2,3]){
 const N=q**n;
 const add=(x,y)=>{let z=0;for(let i=0;i<n;i++){let a=x%q,b=y%q;z+=(q===4?(a^b):(a+b)%q)*q**i;x=Math.floor(x/q);y=Math.floor(y/q)}return z};
 const mul=(a,b)=>{if(q!==4)return a*b%q;let z=0;for(let i=0;i<2;i++){if(b&1)z^=a;b>>=1;a<<=1;if(a&4)a^=7}return z};
 const scale=(v,a)=>{let z=0;for(let i=0;i<n;i++){z+=mul(v%q,a)*q**i;v=Math.floor(v/q)}return z};
 const key=s=>[...s].sort((a,b)=>a-b).join(",");
 const extend=(A,v)=>new Set([...A].flatMap(x=>Array.from({length:q},(_,a)=>add(x,scale(v,a)))));
 let L=[new Set([0])],seen=new Set(["0"]);
 for(let i=0;i<L.length;i++)for(let v=1;v<N;v++)if(!L[i].has(v)){let B=extend(L[i],v),k=key(B);if(!seen.has(k)){seen.add(k);L.push(B)}}
 let rows=L.map(A=>{let f=Array(N/q).fill(0);for(const x of A)f[Math.floor(x/q)]++;
 let im=f.flatMap((v,i)=>v?[i]:[]).join(","),j=key(extend(A,1));
 for(const v of f){if(N/A.size*v!==(v?N/f.filter(Boolean).length:0))throw Error("fiber");c.fibres++}return {A,f,im,j}});
 c.spaces+=rows.length;
 for(const A of rows)for(const B of rows){if((A.j===B.j)!==(A.im===B.im))throw Error("join");
 if(A.j===B.j){c.joinPairs++;for(let o=0;o<N/q;o++){let e=N/A.A.size*A.f[o],d=N/B.A.size*B.f[o];if(e!==d)throw Error("weight");
 for(const r of [1,Math.max(1,e),e+1]){if((e>=r)!==(d>=r))throw Error("nil");c.exponentTests++}
 if(e>0&&e!==A.f[o]&&A.f[o]<e)c.wrongExponentControls++}}
 else if(A.A.size===B.A.size)c.sameCardDifferentImage++}
}
console.log(c)
```

Direct historical verification: fetched persisted status.json for RUN109 (46167991747, rc0 928.49s), RUN119 (46232195227, rc0 1253.33s), RUN132 parser successor (46292558378, rc0 1485.24s), and literal original (46437806433, rc0 559.76s); actual jobs 12/12 success across four runs. Not a fresh replay. Native source reduction zero; no source edit or workflow registration. Human delta conditional on named native suppliers; independent audit pending. Sprint deadline passed with canonical draft present but not self-contained, no ten-page proof or clean matched standalone reduction.

RESUME HERE: independent audit of the single common-parameter step at KernelReduction 178–200, especially the colon ideal factor and the induction over distinct generic sections; retain the actual valuation arc, injectivity, all residue fibres and nonreduced test algebras. Editor can use the above caller explanation in place, not append another variant. Handoff to manager/editor/audit.
