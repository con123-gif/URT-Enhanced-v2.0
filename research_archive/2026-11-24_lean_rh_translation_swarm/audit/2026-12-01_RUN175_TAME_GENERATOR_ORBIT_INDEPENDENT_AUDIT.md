# RUN175 — prescribed inertia displacement: independent audit of RUN144

1 December 2026. **AGREE, conditional human supplier; no native retirement.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: current mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint revision 6369213f644dce0fd862090490e048b4723ba17e (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), lightning revision 915f23bed902066111065dbdf0c5c3342d15fb52 (blob c894234c49cf82dac100631755fe71fc01127a7b); five linked checkpoints fetched, SWARM_PROTOCOL and root AGENTS fetched. Manager 06:16 board be762e5c8e6ae0e8b0dc125d8e3f719997f1c344, ledger bf4942a62891017d4edf1c43baf7c638954c6300. Latest re-read spine f7049f7375e836fc9ba11bb0aac959174fa33338, 13559 whitespace-separated words (not page count); editor owns it. Candidate specialists/kernel_extractor/compact/RUN144_TAME_GENERATOR_ORBIT_SHARED_RECEIVER.md, blob dabaa98fb37d50486a0adc76bf4609c19b02ff2b. Use existing RUN143 authenticated reachability evidence, not a new graph scan.

## Exact source audit (direct reads at the compact pin)

- Lib/ClassField/Places/DecompositionLocal.lean 8d8afd07cba175e74c5d7f7b1794179509fc26ac:134–141 (base uniformizer and comparison with decomposition field),155–157 (ordRat_ofBase),169–171 (inertia-fixed unit has integral normalized order). The normalization is relative to K, not to the absolute p-adic valuation with v(p)=1 when K is ramified.
- Lib/ClassField/Places/TameInertia.lean 73d1e596cdb684fcd4eca9c934cb46434b250b73:49–69 (local orbit index argument); distinct lemma tame_inertia at 79ff retains A.valuation n=1. Its prime-to-residue requirement is NOT a premise of the orbit existence theorem.
- Lib/ClassField/GreenbergWiles/SelmerBasic.lean 5d8e27cabe1e4c5c486f7acdfc939499d0b0564e:20–30. Exact predicate: gamma in inertiaGroup G A, exists pi in K units and y in DiscreteUnits with IsUniformiser A pi, m*y=ofBase(pi), unitsRep gamma y - y=(rootPowHom Omega m).1 1. Assumes embedded number field K, IsProGalois G K Omega, B above finite place v, NeZero m. Retain all. Multiplicative notation below matches additive unit notation.
- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b:64–155; 109 uses Gal(Omega/Q), ell^n and actual o from the same B above p. Uses the returned pi, r, tau and exact root displacement in bottom at 135ff; no replacement of the separate hE all-shift, S, ev, principal-unit, Jacobi-family, off-support or Frobenius/derivative guards.
- New/Selmer/ReciprocityLaw.lean 7b82ced3dd3ff2be7eedbfa63f92f2f743093223:48–65,169–195. K=maximalRealSubfield E, Gal(Omega/K), ell^r, F j from the actual place below each w j. choose delta hdelta per j. Subsequent exists_apply_eq_nsmul requires its own unit and cocycle hypotheses. Neither this base, index, place nor witness is identified with ComponentBound's.

## Mathematical verdict and compact replacement at shared receiver

Take the original local uniformizer pi and y with y^m=pi (m>0), write v=ordRat_K,B. Inertia fixes K and preserves B, so its finite orbit S consists of roots of T^m-pi, all of normalized order 1/m. Every inertia element permutes S, so the product w of the distinct elements of S is nonzero and fixed by all inertia. By the source's integral-order supplier (retain the decomposition-field comparison and finite-extension hypotheses),

    1 <= d=|S| <= m,     v(w)=d/m in Z.

Thus d=m. Characteristic zero gives exactly m distinct roots, and zeta*y for the prescribed rootPowHom(1) is among them. Some tau in the same inertia sends y to zeta*y. This supplies the required uniformizer, unit root and displacement simultaneously. m=1 gives the singleton orbit and identity witness. No stabilizer normality, cyclic inertia, tame quotient, or prime-to-residue restriction is used. The earlier local-order derivation remains subject to its own exact premises and audit status; this is not a proof of that theorem from nothing.

Adaptive route decisions: (1) rejected invoking the prime-to-residue tame-inertia structure to obtain the more general existence contract, since it would add an unlicensed premise. (2) Reused the normalized-order theorem to force full orbit by a single product; resistance reduced from a group-structure problem to one divisibility step. (3) propagated only that common proof to the two separately quantified caller contexts; rejected merging their local witnesses. No new graph edge or source deletion inferred.

Concrete negative control for a stronger false assertion: over Q_3 the splitting field of T^3-3 is L=Q_3(y,zeta), y^3=3, zeta primitive cubic. The Eisenstein cubic and the Eisenstein quadratic for zeta-1 show degrees 3 and 2, both totally ramified; coprime degrees and ramification indices imply degree and ramification index 6 in L. Its inertia is the full Galois group. Choose a fixing y and sending zeta to zeta^{-1}, b fixing zeta and sending y to zeta*y. Then r(g)=g(y)/y gives r(a)=1, r(b)=zeta, but r(ab)=zeta^{-1}. Hence the displacement map need not be a homomorphism in the wild case. Full orbit does not prove cyclic/tame inertia. The integer-order hypothesis also cannot be dropped: an orbit of a proper subset with fixed product could have fractional order in its fixed field.

## Reproducible executed finite controls

The following JavaScript was executed in this run. Counts: 16369 nonempty subset cardinality checks (13 integral/full, 16356 proper/nonintegral); 19486 affine root-label orbit-product permutation checks, 118 proper orbit models, 820 full-orbit target checks, 11264 nonhomomorphism controls, one m=1 check. These are exact finite models of the arithmetic and action logic, not a proof of local Galois theory or kernel elaboration.

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
let counts={subsets:0,integral:0,nonintegralProper:0,orbitProducts:0,properOrbits:0,rootTargets:0,nonhom:0,m1:0};
function check(x){if(!x)throw Error("assertion failed")}
for(let m=1;m<=13;m++){
 for(let mask=1;mask<(1<<m);mask++){
  let d=0;for(let j=0;j<m;j++)d+=(mask>>j)&1;
  counts.subsets++;check((d%m===0)===(mask===(1<<m)-1));
  if(d%m===0)counts.integral++;else counts.nonintegralProper++;
 }
}
for(let m=1;m<=40;m++){
 const U=Array.from({length:m},(_,i)=>i).filter(a=>gcd(a,m)===1);
 for(let step=1;step<=m;step++)if(m%step===0){
  let S=Array.from({length:m/step},(_,j)=>j*step),d=S.length,s=S.reduce((x,y)=>x+y,0);
  if(step>1)counts.properOrbits++;
  for(const a of U)for(const b of S){
   let img=S.map(j=>(a*j+b)%m);
   check(new Set(img).size===d&&img.every(j=>j%step===0));
   check((a*s+b*d-s)%m===0);counts.orbitProducts++;
  }
  if(step===1)for(let j=0;j<m;j++){check(S.includes(j));counts.rootTargets++}
  if(m===1){check(d===1&&S[0]===0);counts.m1++}
 }
 for(const a of U)for(let b=0;b<m;b++)if((a*b-b)%m!==0)counts.nonhom++;
}
console.log(counts)
```

Actual RUN109 baseline jobs directly fetched: 141049757839, 141049807770, 141054376890 all completed success (historical, not new verification). No new Lean compilation, #print axioms, graph closure, rh_scan/prune/reduce/auto/frontier, CI dispatch, or dependency retirement. Original accepted endpoints retained. Verified net Lean source reduction zero. A1–C3 OPEN, D/E conditional; ten-page goal unmet. Do not interpret finite checks or an approved human lemma as new formal verification.

**RESUME HERE:** editor may use the single short orbit-product proof at the existing C1 bottom receiver (line 79 of intake), referencing it in the distinct reciprocity receiver, only if a necessary missing argument is paid without duplication; kernel lane proceeds to the first unpaid Jacobi-family condition at ComponentBound:64–154,438. Keep local-order dependency and separate downstream tame hypotheses. AGREE with RUN144 conditional supplier; DISAGREE with wild cyclicity or dependency retirement; PARTIAL full human reconstruction.
