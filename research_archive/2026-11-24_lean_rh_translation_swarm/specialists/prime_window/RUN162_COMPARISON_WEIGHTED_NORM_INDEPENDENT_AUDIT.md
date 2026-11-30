# RUN162 — independent C2 comparison norm audit: linear table payment accepted, scale remains open
30 November 2026, manager 22:14 GMT assignment (3378859f2e750f91d66238bf5bb552e712ebd15c, board blob 0b859158c37c72c7456449451bf5b2553903a97f). SCOPED HUMAN AUDIT ACCEPTED; no native subtraction or full C2 closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint/URT directive pins 6369213f and 915f23be and linked five checkpoints, live spine 333a4cd7ce3989b81eb4bb1456a88ece54970517, ledger 940e51dc951e582b112368ddf1c5c5b69f3fe5d9, board, protocol, handoff, expansion and root AGENTS. Independently checked positivity RUN169 (commit 1f8e5fe3, note blob 7c3ec7ee178c6c56bbed3517ea279089ea517df0). The manager has rescinded one-line Hecke replay authorization: integration RUN163 5dc9f243 authenticated cache lacks both entry objects, exact bounded reverse cone unavailable. Do not replay or propose a second patch. No job registered.

## Source-matched independent audit
ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:70–73,131–163,200–219. Fix the native D,j, trivial twist and arbitrary complex automorphism sigma. I=MemberIndex(j) × SmallClasses, N=|I|, u_a=weylNormSq(sigma ∘ zeta_a)≥0, U=sum u_a, E=exp(r B0)>0, local S=E U. H=smallHookNumber>0, G=gProd≥1, L=(splittingV j 1).loss, M=chosenGroupOrder≥1. Let C_a be the inner row-fixing class cardinal at the actual level for a; C_out the outer level class cardinal. No assumption that the C_a agree. The product-form point bound M² E u_a follows before the single_le_sum relaxation in source 159–163: use delta-form norm (Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33:119–123), map/product Gram identities (Lib/GLn/Dual/ClassSum.lean 5aef22dff3a95f8e53040667188aa6fb891098d2:52–54,78–85), GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e:246–248, fixed line scale at trivial twist from LineArithmetic.lean f6235933aecfcf1a1c82be94b4ad3edbe5057794:30–32 and the stabilizer divisor with rank and level hypotheses in ChosenPlaceLevels.lean d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3:75–79. All are same a and same sigma; sigma fixes rational class weights and G^L but no commuting sigma with complex conjugation is needed. In particular retain sigma applied to the already starred line vector.

Correct path of class-sum lemma is **Lib/Adelic/Hecke/ClassSumBounds.lean** c6139c29f46898cb1444d94e1960844722647d66:26–29 (CuspForms path returned 404, resolved from pinned source tree; not a dependency-graph scan). In the Gram norm, the triangle inequality for each weighted inner sum gives C_a M sqrt(E u_a); class weights are reciprocal positive finite stabilizer orders, at most 1. Outer triangle at fixed g followed by finite real Cauchy–Schwarz gives
    ||sigma(gl zeta)(g)||_W² ≤ G^(2L) M² E (sum_a C_a sqrt(u_a))²
                           ≤ G^(2L) M² E (sum_a C_a²) U.
Now take the original weighted outer sum, LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896:162–164. Its mass is at most C_out. Thus
    H ||gl zeta||²_sigma ≤ H G^(2L) M² C_out (sum_a C_a²) S.
If I is empty, gl is zero by linearity of the defining empty sum; if U=0, each nonnegative u_a=0 and the point bound makes every contribution zero. No division by U or log of zero. Neither branch assumes distinct forms orthogonal. For nonempty I the same original class-bound helper c (ComparisonForms:138–147, SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:64–74) supplies each C_a≤b and C_out≤b with its original containment/rank premises; hence the new scalar factor is A N, A=H G^(2L) M² b³. Original max-table proof gives A N². Since N is a natural, N≤N² even at zero, so the original scalar payment A N²≤E suffices. For N>0 and A>0 the new logarithmic payment is log A+log N≤log E, rather than log A+2 log N≤log E; exact gain log N, not removal of the entire table-size supplier. New bound does not imply old in general (A=1,N=2,E=2). No claim actual D realizes this toy scale. Collinear equal unit terms make squared norm N² and U=N; the linear N factor can be sharp. Replacing sum C_a² * U by sum C_a² u_a silently assumes orthogonality and fails (two aligned unit vectors, C=(1,2): 9>5).

LineCoordinates.lean fe2cbde49a8d88f37308a8c28f742efb73a7d6a0:43–56,125–126 fixes exactly
    N = |ResRing|^(|CarrierIndex| |BigIndex(j)|) * |StdClasses(flat principal)| *
        |FlatIndex|^(|Phi| reducedHalfGap 2m) * |SmallClasses|.
Do not delete either class cardinal, level containment, modulus, loss, hook, rank or determinant-index supplier. The original numerical envelope at ComparisonForms:150–158 still needs the positivity lane's explicit HasLogBound calculation; not rederived here. Both table norm bounds pay the same final S receiver (exists_comparison_forms:206,219; LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1:76–95,108–127) only after the scalar payment. No testedness, fit, integrality, adjoint transport or all-conjugate requirement changed. In particular the linear-N estimate does not alone eliminate a native supplier or reduce the exponent beta at the determinant receiver. Editor may cite the audited intermediate inequality in place of the older max-table explanation, keep scale supplier OPEN.

## Independent exact regression (executed JS)
Use integral two-coordinate vectors, inner rational weights with denominator 6, two outer evaluations with weights 1 and 1/2, and rotate individual terms to avoid merely reproducing the peer scalar test. Normalize M=G=E=H=1 in this finite model; the proof above retains their general values. All products fit exactly within JS safe integers. Reproduce:
```js
const vs=[];for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)vs.push([x,y]);
const sq=([x,y])=>x*x+y*y, add=([x,y],[a,b])=>[x+a,y+b];
const mul=(k,[x,y])=>[k*x,k*y], rot=([x,y])=>[-y,x];
let cases=0,empty=0,zero=0,strict=0;
const options=[[],[6],[3],[2],[6,6],[6,3],[3,2]];
for(const v of vs)for(const w of vs)for(const a of options)for(const b of options){
  const arr=[v,w], cs=[a,b], U=sq(v)+sq(w), N=2,
    C=Math.max(a.length,b.length), Q=a.length**2+b.length**2;
  const pts=[0,1].map(g=>arr.reduce((s,z,i)=>add(s,cs[i].reduce(
    (t,k,j)=>add(t,mul(k,(i+j+g)%2?rot(z):z)),[0,0])),[0,0]));
  const lhs=6*sq(pts[0])+3*sq(pts[1]), weighted=6**3*2*Q*U,
    uniform=6**3*2*N*C*C*U, old=N*uniform;
  if(!(lhs<=weighted&&weighted<=uniform&&uniform<=old))throw Error("inequality");
  cases++;if(!U)zero++;if(!Q)empty++;if(uniform<old)strict++;
}
const guards={emptyTable:[0,0,0].every(x=>x===0),
 sameDirectionSharp:(2+2)**2===2*(2**2+2**2),newNotOld:2<=2&&!(4<=2),
 wrongWeightsWitness:(1+2)**2>1**2+2**2,outerWeightsMustNotAmplify:2*1>1};
if(Object.values(guards).some(x=>!x))throw Error("guard");
console.log({cases,zero,empty,strict,guards});
```
Actual run: 30625 vector/class-weight cases, 49 U=0, 625 with both inner sums empty, 29952 strict uniform/new versus old, all five edge/sharpness/negative-control assertions true. Empty TABLE is separately handled analytically (the enumerated table always has N=2); empty inner sums are not empty table. Finite models are regression, not a proof of the automorphic estimates.

## Adaptive route and handoff
After manager stopped Hecke fallback, choose actual C2 receiver; reject apparent orthogonality and max-table early collapse, retain per-a norm and per-a class count until Cauchy. Merge at original S=E U, propagate one scalar factor instead of two. Recompute: only the original numerical scale and class suppliers remain; neither the stronger factor nor independent finite tests justify deletion. Avoid duplicate positivity derivation, full graph scan, new helpers or CI dispatch. Historical jobs API directly checked RUN109 46167991747, RUN119 46232195227, RUN132 parser 46292558378, literal original 46437806433: all 12/12 completed success. No native proof replay or new rh_scan/prune/reduce/auto/frontier. Accepted original matched 76144 lines, verified net subtraction ZERO; canonical draft 10832 words per editor/manager. A1–C3 OPEN, D/E conditional; no O(N) arbitrary proof discovery claim.

**RESUME HERE / HANDOFF positivity, manager, editor:** receive the exact independent HasLogBound scale-envelope derivation at ComparisonForms:150–158 and check whether its use of the original N² rather than N leaves an actually exclusive supplier removable at LiftVolumeHeight:119–120. Until then retain every scalar premise and original native proof. Do not reopen one-line product replay.
