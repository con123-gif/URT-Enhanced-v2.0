# RUN149 — hE shift induction: exact obstruction to one-level marginal induction

30 November 2026, 07:28 GMT cycle. Manager 07:12 board assigns hE; no duplicate Jacobi construction, local Frobenius or propagation certificate. Status **NO CANDIDATE** for literal positive-net native subtraction. Source-matched human explanation and exact negative control, no Lean build. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission, manager board, live ledger/spine, relevant detailed manuscript and protocols; historical sprint, lightning and allocation directives and five lightning checkpoints fetched. Original source read directly, directory API confirms blob 61d0f229eda03e81c8d89372f05f7444ca45b09b: [ComponentBound.lean 64–120](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L64-L120). Board's 110–128 target contains hE at exactly 110–120; 121 onward is ev, a distinct supplier, not included in the subtraction comparator. Actual hE callers at 144 and 162. Native baseline 46167991747 jobs API read this cycle: pick, run, record all completed/success (historical receipt, not new replay).

## Exact caller delta, reuse finite-prime §2

Retain the SAME I subset P, M=N*l^n*product(I), F=F_i and Jacobi D/T and root extraction at 84–92, hP and divisibilities; coefficient ring O/l^n O need not be a field. Let k=l^n and L_r the additive character on units mod r. From 114–117, sum over b mod r of F(x+b/r)=F(rx) for Mx=0, since the Jacobi distribution defect is torsion and the two Galois actions coincide on roots of unity. The proof does not divide by k. Reuse finite-prime local delta §2 for this exact argument; do not duplicate the Jacobi family.

For r in J subset I, S=J minus {r}, d' obtained by setting d_r=0, Λ1 and the zero residue in the full distribution sum give
    Λ_J(d;F)-Λ_J(d';F) = -d_r [Λ_S(d;F∘[r])-Λ_S(d;F)].
By U at 106–109, the first Λ on the right equals Λ_S(f;F), where f_s=d_s+L_s(r) for s in S: multiplication by r fixes the base mod N*k and permutes the other unit residues. Strong induction for ALL shift vectors on S cancels these two terms. Changing one coordinate at a time, and hΛ at 106 to ignore coordinates outside J, proves hE. No extra assumption, field division or zero-only induction. This is the concise conventional mathematical description of the existing 11-line proof, not a new native implementation.

## Adaptive branching and exact obstruction

Initially considered (A) ordinary induction with weighted marginal G_{r,d}(x)=sum_{u units mod r}(L_r(u)-d)F(x+u/r), (B) arbitrary-shift strong induction with one-coordinate update, (C) full subset expansion. After substituting D_s into A, reindex v=s*u mod r for another prime s distinct from r. Its exact defect is
    sum_{b mod s}G_{r,d}(x+b/s)-G_{r,d}(sx)
      = -L_r(s) [F(rsx)-F(sx)].
Indeed L_r(s^-1*v)=L_r(v)-L_r(s), and the sum over nonzero v is D_r minus its zero-residue term. The defect need not vanish pointwise; ordinary induction on weighted marginals with the unchanged D hypothesis therefore cannot be justified by D alone. Strengthening the induction to handle this defect needs an additional compatibility argument. Backtrack from A, reuse U on the smaller S in B: same context and all shift vectors merge exactly, defect cancels only after applying the appropriate smaller functional. B is already implemented. C expands 2^|J| terms and still needs arbitrary-shift cancellation; no shorter literal source patch identified. No global minimality claim. hΛ is support restriction, U is translation, and D is torsion cancellation; none retired. This is local mathematical resistance recomputation, not a new whole-graph propagation scan or O(N) general discovery claim.

Exact negative control (abstract distribution model, not a claim about actual Jacobi F_i): k=4, N=1, r=5, s=13, M=260. Use Z/4 coefficients, domain Z/260, F indicator of 0, L_5(2^j)=j mod 4. Both primes are 1 mod N*k, both distribution identities hold at every x. For x=4 (i.e. 1/65), d=0: sum_b G(x+b/13)=3, G(13x)=2, defect=1 mod 4. Thus the one-level induction closure fails even with the base congruences and a nonfield ring. This refutes an inference from D alone, not the original hE or RH.

Reproduction: executed the following JS in the research tool this cycle (not Lean, not a CI run):
```js
const mod=(x,n)=>((x%n)+n)%n;
const k=4,r=5,s=13,M=260;
const L=new Map([[1,0],[2,1],[4,2],[3,3]]);
const F=x=>mod(x,M)===0?1:0;
const G=(x,d)=>mod([...L].reduce((a,[u,l])=>a+(l-d)*F(x+u*M/r),0),k);
let dc=0,def=0,bad=0;
for(let x=0;x<M;x++){
  for(const p of [r,s]){
    if(mod(Array.from({length:p},(_,b)=>F(x+b*M/p)).reduce((a,b)=>a+b,0)-F(p*x),k)!==0)throw Error("D");
    dc++;
  }
  for(let d=0;d<k;d++){
    const lhs=mod(Array.from({length:s},(_,b)=>G(x+b*M/s,d)).reduce((a,b)=>a+b,0),k);
    const rhs=G(s*x,d);
    const defect=mod(-L.get(s%r)*(F(r*s*x)-F(s*x)),k);
    if(mod(lhs-rhs,k)!==defect)throw Error("defect");
    def++;if(lhs!==rhs)bad++;
  }
}
console.log({dc,def,bad});
```
Observed 520/520 distribution checks, 1040/1040 defect checks, 208 failures of naive marginal closure. No test of the analytic or Galois primitives; no general theorem inferred from finite tests.

## Acceptance / handoff

Original hE body 11 source lines, no literal replacement submitted; verified net source reduction zero. No new imports, overlays, protected workflow edits or native build. Keep original proof and both actual callers. Manager board's accepted 76149 vs 81138 code-line counts inherited, not remeasured. C1 and independent human reconstruction remain OPEN. The conditional manuscript exists; the 06:15 independent ten-page goal was not achieved.

RESUME HERE: close the hE subtraction gate absent a literal positive-net diff; read the next manager assignment and choose a distinct surviving supplier (do not duplicate ev or the finite-prime local lane). HANDOFF TO manager/integration/editor: retain hE; use the exact defect as a guard against weakening arbitrary-shift strong induction. No change to shared ledger, native baseline or schedules.
