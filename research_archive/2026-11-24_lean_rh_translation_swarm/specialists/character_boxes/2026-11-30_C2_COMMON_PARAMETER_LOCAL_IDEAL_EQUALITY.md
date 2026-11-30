# C2 — common kernel parameter as one localized ideal equality
30 November 2026, 23:41 GMT cycle. **Human proof delta, under the original finite-flat, signature and full-level suppliers; independent peer audit and native replay pending.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake manager board 1a6680476104f81921610e3d82e2b0d95d7b80bd (23:14), mission d659bda372380d2f4ce11ced0abb469a0bff9e64, live spine fde268a162f0f7e028957b11e7b9f2f9bbfc6e60, ledger d85764c33fe042f727063ecbef51828fb6b77a27. Read the pinned sprint, URT and lane-6 directives, five checkpoints, protocols and previous common-fibre result 9fb04f5a. Assigned actual caller: grh-compact/src/Lib/Shimura/CongruenceRelation/KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9, 147–200; consumer CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159, 84–112. Direct tangent supplier Lib/General/Algebra/TangentNakayama.lean 0e6c3dc255ebaf4a8c99724d17cb7c063814ac99, exists_mem_colon_of_tangent. The expanded source at the same commit grh/src/Lib/Shimura/CongruenceRelation/KernelReduction.lean 55e106c969158b3ea7f6378073e092ed47779274 confirms the two directional section arguments; only the compact pin is authoritative.

## One in-place mathematical explanation

Keep V a valuation subring of C, reduction phi:V→k to a field, y the full theta object over V, x its pullback, original signature and O_E action, a=beta-b annihilated by x.baseHom, c=star(beta)-b coprime to a. For the fixed local k-algebra B with k-algebra retraction pi:B→k, fix z killed by a^M. The nonzero a gives the original finite flat isogeny a^(M+1); its affine finite flat kernel K=Spec S is a closed subgroup of A_y. Lift z to gamma:S→B, and set o=pi gamma, P=ker o. All base maps agree with phi; S is a finite type V-algebra. Retain the full torsion-section injection and generic-point density from KernelReduction 20–55, 90–102 (Cartier in characteristic zero plus finite flat closure), not density of special-fibre field points.

**Common tangent coordinate.** A tangent point v of K at o is translated by the base point p to an infinitesimal point v-p of A_y. It is killed by a^(M+1). By coprimality, write r a^(M+1)+s c=1; then v-p=c(s(v-p)). The signature lemma exists_lie_line (114–136) makes this image a vector Z(m) in the one-dimensional residue line. Z(1) is nonzero and killed by a, hence p+Z(1) lies in K and differs from p. The monomorphism of K and affine description give T∈S with nonzero epsilon coefficient on p+Z(1). By the native scaling law that coefficient on p+Z(m) is m times the same nonzero coefficient. Thus every dual-number point over o killing the derivative of T is constant. Define tau=gamma_base(o(T))-gamma(T)∈ker pi, where gamma_base:k→B is the given structure map. This choice uses z only, before any isogeny, section family or target test map.

Fix ANY injective family of original w-torsion sections, w=ker x.baseHom. Each lifts to a distinct V-algebra section theta_i:S→V since a kills it and the full structure and kernel embedding are injective. The family is finite by the source's finite free algebra argument (also by embedding the distinct sections into the finitely many characteristic-zero points). Write J_i=ker theta_i and J=∩_i J_i, with empty intersection S. Let I be the indices with phi theta_i=o, equivalently J_i⊆P: the converse follows since s-theta_i(s) belongs to J_i and o is a V-map. Put N=|I| and g_i=theta_i(T)-T (scalars understood in S).

**Tangent colon, with no reducedness assumption.** For i∈I, g_i∈J_i and any V-dual-number lift of o killing g_i kills the derivative of T, hence is constant. To see the native tangent-Nakayama step directly, set H=(g_i)⊆J_i. A nonzero S-linear functional lambda:J_i/H→k (S acts via o) gives a nonconstant lift s↦o(s)+epsilon lambda(s-theta_i(s)). The product rule follows by expanding st-theta_i(st), since lambda is S-linear and o=phi theta_i; the lift kills H. Conversely any nonzero residue of (J_i/H)_P has such a functional over the residue field k(P), then into k via its natural embedding (a nonzero functional after extending scalars); localization identifies the same S-linear map. Hence this residue must vanish. The ideal J_i is finitely generated, by differences of finitely many V-algebra generators and their theta_i values. Nakayama gives (J_i)_P=H_P, and clearing a finite common denominator yields rho∉P with rho J_i⊆(g_i). This proves exactly the native colon witness. No Noetherian hypothesis on V is needed for this finite-generation step.

For i∉I, (J_i)_P=S_P. For i∈I, (J_i)_P is prime, since S/J_i≅V is a domain; these primes remain distinct and incomparable after localization because their contractions are J_i and the maps split the same V-algebra structure. If J_i⊆J_j, applying theta_j to s-theta_i(s) shows theta_i=theta_j, a contradiction. In particular g_j∉(J_i)_P for i≠j in I. Now the original generic-section induction is a single prime-factor induction: for f in every (J_i)_P, write f=g_j h; for each other i primality forces h∈(J_i)_P. Repeat. This works in S_P even with zero divisors, and uses no cancellation of g_j. Finite intersections commute with localization. Therefore

    J S_P = ∩_(i∈I) (J_i)_P = ∏_(i∈I) (g_i) S_P.

The map gamma sends S\P to units in B, because pi is a surjective local map onto k. It extends to S_P, and gamma(g_i)=tau for i∈I. Extending the ideal to B gives the **single common-parameter equation**

    B gamma(J) = (tau^N).                                      (*)

This is equality of ideals, not equality of point sets or just nilpotence on fields. It includes N=0 (unit ideal), arbitrary nonreduced B, arbitrary test ring B' and even the zero ring. It is a human reformulation of the original two directional arguments, not a claim of historical novelty.

## Actual two callers

Let psi:A_y→A be any original isogeny and G:B→B' any ring map with the source-compatible test arrow.

1. If u satisfies upsilon u=z and every full torsion section in ker psi maps by upsilon to one of the chosen sections, the morphism [upsilon] sends ker psi into the closed union Spec(S/J) inside A_y. Indeed it does so on all generic torsion sections, and the native ker_factors_of_torsionPoint extends that closed condition to every scheme point. If psi(u) vanishes on the test, z on that test thus factors through S/J. So G gamma(J)=0; by (*) G(tau)^N=0. No generic section of an arbitrary non-flat scheme was presumed dense.
2. Conversely if all chosen sections lie in ker psi, the pullback ideal I_psi of its zero section to S is contained in every J_i, hence in J. If G(tau)^N=0, (*) shows G gamma kills I_psi; the closed-kernel factorization means psi(z) vanishes on the test. No converse claim that I_psi=J is made.

These are the exact universal implications at 147–200, with tau chosen independently of psi, upsilon, u, family and test map. Use (*) in the already selected weighted-fibre argument at CongruenceStep 84–112 and the singleton/zero-line argument at KernelReduction 204–226. This closes the local section induction in the human explanation under the stated native geometry, not the independent proof of the full signature, full-level structure, finite-flat isogeny theorem or Cartier density. Do not reopen weighted fibre, scaled descent or marked-level transport here.

## Adaptive navigation, exact model check and limits

Started from previous common weighted fibre and manager's unresolved common parameter. Route 1: field-point equality — rejected because nilpotents are undetected. Route 2: interpolate and divide distinct generic section coordinates in S globally — rejected: differences may be nonunits over V and generic separation does not imply integral comaximality. Route 3: tangent colon at the SAME o, localize, then use prime-factor induction — once the colon is paid, all section-family and test-map branches share (*). The proof uses no regularity of g_i in the ambient ring and does not need a DVR or completion; it retains the domain quotients of the sections and their injectivity. Recompute remaining obstruction: primitive signature/Cartier/full-structure suppliers and independent audit; no second parameter per isogeny. No full dependency graph rescan, no O(N) general proof search or retirement.

Executed exact integer JavaScript checks of split polynomial algebras Z_(p)[X]/prod(X-r) and their local special-fibre tests B=F_p[X]/X^d. These are finite-flat monogenic examples, not the Shimura scheme itself. 84 root families, 702 subfamilies, 1458 power/truncation checks, 4980 integral vanishing-polynomial checks, 48 nonreduced controls, 3 repeated-section controls. No failed assertions. In particular duplicate section counting would falsely demand X^2 for the singleton ideal (X); field test at X=0 cannot detect nonzero X in B when d≥2. Reproduce:
```js
let counts={families:0,subfamilies:0,productChecks:0,vanishingChecks:0,nonreducedControls:0,duplicateControls:0};
function mul(a,b){let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
const prod=rs=>rs.reduce((a,r)=>mul(a,[-r,1]),[1]);
const ev=(a,r)=>a.reduceRight((v,x)=>v*r+x,0);
const mod=(a,p)=>((a%p)+p)%p;
function order(a,p){let i=a.findIndex(x=>mod(x,p)!==0);return i<0?Infinity:i}
function* subsets(a){for(let m=0;m<2**a.length;m++)yield a.filter((_,i)=>(m>>i)&1)}
for(const p of [2,3,5])for(const R of subsets([-p,0,1,p,p+1])){if(!R.length||!R.some(r=>r%p===0))continue;counts.families++;
 const h=R.filter(r=>r%p===0).length;
 for(const A of subsets(R)){counts.subfamilies++;const e=A.filter(r=>r%p===0).length;const P=prod(A);if(order(P,p)!==e)throw Error("product");
 for(let d=1;d<=h;d++){if((order(P,p)>=d)!==(e>=d))throw Error("truncation");counts.productChecks++;}
 for(let v=0;v<3**R.length;v++){let w=v;let f=R.map(()=>{let x=w%3-1;w=Math.floor(w/3);return x});if(A.every(r=>ev(f,r)===0)){if(order(f,p)<e)throw Error("intersection");counts.vanishingChecks++;}}
 }
 if(h>=2){if(order([0,1],p)!==1||!(ev([0,1],0)===0))throw Error("nonreduced");counts.nonreducedControls++;}
}
for(const p of [2,3,5]){if(order([0,1],p)>=2)throw Error("dup");counts.duplicateControls++}
console.log(counts)
```

Direct historical job receipt rechecked: RUN109 46167991747 pick/run/record all success (3/3). No new Lean/lake binary available locally (command -v both empty); no new native test, prune, replay, source deletion or dispatch. Manager's matched positive-net gate remains unsatisfied; this is a human in-place receiver, not another native wrapper. The existing baseline is frozen. A1–C3 human open, D/E conditional; no RH or ten-page closure claim.

RESUME HERE: independent audit of (*) and the tangent residue argument against KernelReduction 178–200, in particular non-surjective V→k, empty fibre, localization at P and arbitrary B' map. Then integrate this one local explanation into the selected shared weighted-fibre receiver, not another alternative proof path. HANDOFF manager/editor/formal audit/URT compression.
