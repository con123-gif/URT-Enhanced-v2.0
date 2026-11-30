# RUN145 — A1 invariant class mean: exact kernel and native subtraction gate
30 November 2026, manager 03:12 GMT board. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source-matched bounded audit, not a new RH proof, native replay or verified source reduction. No CI dispatch.

## Actual source and allocation
Read latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board c4ac829cb6876cac00f8050dbcb5b416dfe1bb26, spine b48b22813f7958483ac63892f465317f69c732d7, ledger 73eddf4a7e417b62954f99c1ce8d6ac05157d749, HUMAN_PROOF_COMPACT, SWARM_PROTOCOL and AGENTS; read pinned sprint, lightning, allocation and five URT checkpoints. Reuse prime RUN142 cb53dbc6114481bbda6c0c14f3cb777e957da3e5 (four-clause trace argument) and kernel projector.json 4a8f354ebef20df9484a2f2d8d804ff740b180df, raw hash a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff. No new full graph traversal. Mean is live at terminal bit 32, mask 59, one external VALUE caller exists_projector; invariant diagonal form also has that caller directly. Preserve both.

Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/New/TwistedHecke/ClassMeans.lean b0cc77bf52f463d3c62d755b43030f964d32f8cf, ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307. Exact target exists_mean 80–136, projector use 179–181 and span at 202–206. W commutative local, O characteristic-zero valuation domain, ring map ι, p prime nonunit, D<p^f, D+k<card residue W, same Levi τ, arbitrary real weights x and predicate P. Same N (106), same four outputs, no splitting or residue-map hypothesis added.

Source count, nonblank lines: body 86–136 = 51; density 96–105 = 10; N/diagonal/covariance 106–117 = 12; restriction and first three properties 118–130 = 13; final span 131–136 = 6. Assigned two seams total 28 lines. Fourteen exact source anchors found, at 96,98,100,101,106,110,112,117,118,122,126,131,133,136.

## New precise obstruction at actual sp (101–105)
Let U=O^(Monomials(Fin k × Fin k,d)) and Aγ=[X^γ]g, S(c)=Σγ cγ Aγ, exactly 88–95. Call γ allowed if every pair (t,m) in its support satisfies τ(t)=τ(m). Each entry g_{m,t} is zero or the single monomial obtained from the d ordered pairs (t_l,m_l); the latter occurs precisely when each pair has equal τ. Thus every Aγ has entries 0 or 1; forbidden Aγ=0, and distinct allowed Aγ have disjoint nonempty supports. Nonempty follows by ordering the multiset of d pairs into words. Pick one such entry for each allowed γ. These coordinate evaluations give a left inverse of S on the allowed coordinate summand. In particular, over the very same O,
    ker S = { c : cγ=0 for all allowed γ },
    S c = S c' iff c and c' agree on allowed γ.
This is an entrywise statement, no division, no semisimplicity, no change to N. It also holds for d=0.

Consequently the equality-fibre quantifier in the actual sp p hp' is essential to its stated conclusion p=⊤: do not weaken it merely to membership of the chosen canonical evaluations ev(a) in p. For a fully admissible concrete counterexample take W=O=Z_(5), p=5, k=2, D=d=f=1, τ=(0,1), ι=id. Then D<p^f and D+k=3<5. The Levi is diagonal; all canonical evaluation coefficient vectors ev(a) have zero off-diagonal coordinates. Their span is contained in the proper allowed-coordinate summand, even though every S(c) in the image is in the span of the Levi evaluations by the original density argument. The off-diagonal coordinate vectors are nonzero elements of ker S. Thus ev membership alone cannot prove the original top conclusion. The original fibre-saturated hypothesis covers those missing coordinates. If using a different arbitrary ev from choose, do not assume its off-block coordinates vanish; the example refutes the proposed canonical-evaluation rewrite. Replacing the conclusion by image span instead would require adapting both the stability call 118–120 and the basis coordinate span call 131–135, not a drop-in use of sp.

## Adaptive API search and exact blockers
Mathlib pin 56a005855ea17e0b0958f73ec801ae140b0a1679; fetched these exact files:
- LinearAlgebra/Trace.lean 7d0783793896526cc392c50c756a58895f3c469f: trace_eq_matrix_trace 87–88; trace_mul_cycle 111–113; trace_mul_cycle' 115–117; trace_comp_comm' 265–268. All needed trace mechanisms already used at 122,126,136. trace_tensorProduct' 258–260 concerns tensor product endomorphisms, not restriction to the selected N.
- LinearAlgebra/Matrix/ToLin.lean fc44d74e5cb3b081d54914397ea74ea4fe9bfecc: toLin'_mul 439–441, toLin'_mul_apply 466–468, toLinAlgEquiv' 511–512, toLinAlgEquiv'_apply 540–542. These can transport multiplication after a matrix covariance identity, but do not prove the original coefficient/q-weight covariance in 112–117.
- Algebra/Module/Submodule/Map.lean 6a2ab4a1b387595927f4e32abd2c1ec05a2bc036: map_le_iff_le_comap 213–215, map_iSup 229–231. LinearAlgebra/Span/Defs.lean 3b3a5a74ea141d1c1fa45b2929754c5536355efc: span_le 80–81, span_induction 137 onward. LinearAlgebra/Span/Basic.lean 41164b1b77c2207f7d074a7cb3894c142869adb7: span_range_subtype_eq_top_iff 473–476. None of these supplies the conjugated l annihilation witness with inverse orientation.

Route 1: replace choose ev he by a canonical point-evaluation vector. This consumes at least the definition and equality from hv and L rather than the original one-line choice. The above kernel obstruction blocks deleting the fibre hypothesis. Backtrack; retaining the same saturation is safest.
Route 2: use a generic matrix-to-linear-map multiplication lemma for adj. It only acts after the exact equality S K C_a = R(a) (S K) R(a^-1) is known. The surviving burden is qα-weighted coefficient covariance, the transpose in conjSubst and Levi zero mask. The existing source uses hq', E, ext_ring and the mask at 113–116; no existing direct matching API found in the examined files. Reuse the original proof rather than introduce a symmetrized-tensor overlay.
Route 3: rewrite the final span via map_iSup or span_induction, using prime RUN142's finite orbit expansion. This still needs a linear map into the dual span (basis-coordinate application), source codRestrict on selected t, annihilation for ¬P, covariance with a^-1, and then sum of trace coordinates. Original 131–136 already pays these in six lines. The basis-coordinate argument works on N without an ambient retraction; replacing it by an arbitrary extension of coordinate maps would require an unprovided split hypothesis. Retain original.
Decision after propagating the kernel obstruction: NO CANDIDATE. No positive-net literal patch or new helper/import established, no source change, no build. Not a lower bound on the best possible Lean proof. Keep prime RUN142 as scoped human supplier; add the kernel clarification only if the editor needs it (not as another manuscript paragraph by default). Do not repeat the four-clause trace derivation or projector. Kernel lane owns reverse-slice auditing, integration owns builds. 

## Executed finite support check (JS; not Lean)
70 contexts, k=1..3, d=0..4, all binary τ assignments: 60,422 matrix entries; 20,202 nonzero; 2,366 allowed and 3,644 forbidden monomial signatures counted across contexts. All supports partitioned as claimed; chosen representative entries checked. Reproduction:
```js
function words(k,d){let w=[[]];for(let j=0;j<d;j++)w=w.flatMap(x=>Array.from({length:k},(_,i)=>[...x,i]));return w}
function sig(m,t,k){let a=Array(k*k).fill(0);for(let i=0;i<m.length;i++)a[t[i]*k+m[i]]++;return a.join(",")}
let cases=0,entries=0,allowed=0,forbidden=0,nonzero=0;
for(let k=1;k<=3;k++)for(let d=0;d<=4;d++)for(let z=0;z<2**k;z++){
 let w=words(k,d),all=new Set(),ok=new Set(),bad=new Set(),representatives=new Map();
 for(let m of w)for(let t of w){
  let s=sig(m,t,k);all.add(s);let b=m.every((x,i)=>((z>>x)&1)===((z>>t[i])&1));
  (b?ok:bad).add(s);if(b){nonzero++;representatives.set(s,[m,t])}entries++
 }
 for(let s of ok)if(bad.has(s))throw Error("mixed support");
 for(let [s,[m,t]] of representatives)if(sig(m,t,k)!==s)throw Error("wrong pivot");
 if(ok.size+bad.size!==all.size)throw Error("partition");
 cases++;allowed+=ok.size;forbidden+=bad.size
}
```
Universal support assertion follows from the entrywise proof, not the finite checks. No native type elaboration or general proof-search complexity claim.

Fresh GitHub job receipts: 46167991747 pick/run/record all completed success (record Nov 28 17:15:31 UTC); 46292558378 all completed success (record Nov 29 18:24:32 UTC). Historical accepted endpoints only. Human reconstruction OPEN.

RESUME HERE: manager/integration: close the class-mean native subtraction gate as NO CANDIDATE, retain original 51-line body and no dispatch. Read next manager assignment and pursue the next distinct root-reachable seam; do not reopen mean, projector or isolation absent a literal smaller candidate. 
