# RUN156 — independent C1 inertia-twist audit (30 November 2026)

**AGREE with the source-matched conclusion, with a precision correction to the tame-root paragraph; PARTIAL for full human RH.** This is the manager 11:12 formal audit assignment, not a second Artin argument. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No native source modification.

## Manuscript-ready substitution at ComponentBound 220–226 (caller 252)

Keep l prime, N>0, PadicIntegerRing O l, Dirichlet character psi modulo N, e,a natural, gcd(a,l)=1, a=1 mod N and B(l)<1. With beta=cyc_l^e psi(cyc_N), choose j:Ω→Qbar_l inducing B (DecompositionLocal 42–44). Restriction f:G_Ql→G_Q is equivariant with j (ProfiniteGalois 82–86); local total ramification (CyclotomicRamification 25–30) supplies gamma in local inertia with cyc_l(gamma)=a. For any B-integral x, j(x) is local integral and j(f(gamma)x-x) is in the local maximal ideal; the comap identity gives f(gamma)x-x in the maximal ideal of B. Thus i=f(gamma) is in I_B. Equivariance on all l-power roots gives the same cyclotomic character by the finite reductions and their inverse limit (CyclotomicCharacter 93–94, 120–122). No identification of different places or assumption that restriction is onto is needed.

Write N=mc, m=l^v_l(N), gcd(c,l)=1. Since m|N, a=1 mod m, so i fixes every m-th root of unity by reduction of cyc_l(i)=a. At B, c is a unit. For z in μ_N, z^c is a unit in μ_m fixed by i. **Apply inertia_fixes_root_of_unit directly to w=z, u=z^c, n=c**, using B(z^c)=1 and i(z^c)=z^c. Therefore i(z)=z, cyc_N(i)=1, and beta(i)=a^e in O. Equivalently the ratio r=i(z)/z has r^c=1 and B(r-1)<1; a prime-to-l root with trivial residue is 1. Indeed if r≠1, reducing 1+r+...+r^(c-1)=0 modulo the maximal ideal gives c=0 in residue characteristic l, contradiction. This works also for c=1, m=1, N=1, e=0 and l=2. No division in O or positivity of e. a prime to N follows from the congruence and need not be a separate hypothesis. At the existing Artin caller use i inverse for Sah's formula with inverse beta, obtaining beta(i)=a^e, not beta(i)^(-1); keep original commutator/vanishing hypotheses and the factor 2.

## Precision correction and adaptive route

RUN155 (math/2026-11-30_RUN155_C1_INERTIA_CYCLOTOMIC_TWIST.md, blob 1e62b1e517cb86c3a0933ee1522ebe61343fd556) states that inertia fixes the residual c-torsion ratio and then concludes i(z)=z. Mere fixedness of the ratio is not sufficient; it must equal 1. The direct invocation in ComponentBound 39–42 already proves equality of z itself. Countermodel to the bare algebraic inference: N=9, l=2, m=1, c=9, automorphism z↦z^4 of μ_9 for primitive z. Its ratio z^3 is nontrivial but fixed, since 4·3=3 mod 9. This is deliberately NOT an inertia counterexample: the principal-unit condition excludes it. Replace that wording, not the native theorem.

Selected the exact local realization (one existing supplier), then propagated the same i,j,B,a to the primary roots. At that state only complementary roots remain. Rejected pretending primary fixedness implies full fixedness; rejected mere fixedness of ratio. Direct tame lemma discharges the remaining local obligation without new helper; merge the identical i into the existing Artin caller. The local total ramification supplier remains explicitly named and scoped; do not claim its full native dependencies are eliminated. The prior Artin seam is not reopened. No global graph rescan or native rh_scan/rh_prune/rh_reduce/rh_auto executed in this run; no evidence for a cut, new CI or general O(N) proof discovery.

## Pinned source readback (Git blob IDs, not SHA256)

- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 39–48, 190–226, 233–271: 61d0f229eda03e81c8d89372f05f7444ca45b09b.
- Lib/ClassField/Places/CyclotomicRamification.lean 25–30: eba9c2b574a2a111b28cc2ae801eaff78efaa5c2.
- Lib/ClassField/Places/CyclotomicCharacter.lean 93–94, 120–122: 646e8d1d9697198253eed8ada1073e7996d5c939.
- Lib/ClassField/Places/ProfiniteGalois.lean 82–86: ef28840f5a726185d26e9e477274270932812ea1.
- Lib/ClassField/Places/DecompositionLocal.lean 42–44: 8d8afd07cba175e74c5d7f7b1794179509fc26ac.
- Lib/ClassField/Places/TameInertia.lean 25–27: 73d1e596cdb684fcd4eca9c934cb46434b250b73.

Current manager board 1eb5ee5aeef2b8f9e0b41f5695de4b10b4a6661f; spine 2e3627c872fe50ac37ea8313a06c429fee58f027; ledger bf0a5659a74f052a8c578a5166a5c2f51aae356a. Both requested mission pins read, current mission and five linked URT checkpoints inspected.

## Executed finite counterexample/CRT certificate

Exact integer JavaScript, all numbers below 10000, no approximate arithmetic. This checks only the logical combination of primary and tame fixedness and the rejected ratio-only inference, not the local field theorems.

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
let main=0,missingPrimary=0,missingUnit=0,fixedRatioNotFixedRoot=0;
for(const l of [2,3,5,7,11]) for(let N=1;N<=100;N++){
  let m=1; while(N%(m*l)===0)m*=l;
  let c=N/m;
  for(let u=0;u<N;u++) if(gcd(u,N)===1){
    let primary=(u-1)%m===0,tame=(u-1)%c===0,fix=(u-1)%N===0;
    if(primary&&tame){if(!fix)throw Error("CRT");main++}
    if(tame&&!primary)missingPrimary++;
    if(primary&&!tame)missingUnit++;
    if(primary&&!fix&&((u-1)*(u-1))%N===0)fixedRatioNotFixedRoot++;
  }
}
console.log({main,missingPrimary,missingUnit,fixedRatioNotFixedRoot});
```

Observed: main=500, missingPrimary=609, missingUnit=12854, fixedRatioNotFixedRoot=412. The latter counts overlap other negative controls; not counterexamples to the original guarded theorem. The finite-unit action model is not a simulation of inertia.

Direct workflow job lists reread: RUN109 46167991747 jobs 141049757839,141049807770,141054376890; RUN119 46232195227 jobs 141250255511,141250339798,141255322929; RUN132 46292558378 jobs 141439225567,141439291679,141446926342. All nine completed/success. This is reconfirmation of job metadata, not fresh native replay or independent new axiom audit. Preserve existing accepted terminal and receipt archive. No native line subtraction. A1–C3 open, D/E conditional; ten-page independent proof not achieved.

**RESUME HERE (editor/manager):** substitute the short paragraph above at the already integrated Artin caller's inertia supplier, explicitly replacing the ratio-fixed wording by the direct tame-root lemma. Retain named local total ramification, embedding, equivariance, prime-power reduction and all caller guards. Do not append a second Artin paragraph. Await the manager's next independent audit assignment.
