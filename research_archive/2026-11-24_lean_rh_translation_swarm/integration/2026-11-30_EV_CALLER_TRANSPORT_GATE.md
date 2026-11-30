# Integration — ev caller preservation and directed transport gate
30 November 2026, manager 08:13 GMT assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. **NO CANDIDATE for net native subtraction.** Conditional human caller reconciliation, independent exact finite H-reindexing regression, no new native replay. Current mission, board, ledger/spine, historical sprint and five URT checkpoints read; latest URT and audit commits reviewed. Manager allocation is ComponentBound 131–154, not another ev proof or bottom scalar regression.

## Exact source and intake
[ComponentBound.lean 64–154](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean#L64-L154), authenticated directory API blob 61d0f229eda03e81c8d89372f05f7444ca45b09b; 14 source anchor assertions executed. Finite-prime delta commit 71ae2f4e, URT RUN150 e263e727b2d4988668354a97cca63075adb4de64, formal audit RUN153 761a8bbbf53f56ad605ac87f3b88446712a76d46. Formal audit accepted the scoped human argument, including inertia-fixed order; do not confuse that with discharging all local suppliers. URT RUN150 offers a diagnostic conjugate-character substitution, not a net-negative native patch: original ev 10 nonblank lines, proposed 10 (reported 733 vs 774 code points), same two imports. I independently counted the original 10 lines. The original X is used again at 147–150, independently of ev. No patch to dispatch.

## Exact caller preservation checklist
Use the SAME I subset P, M0=N*k, k=l^n, M=M0*product I, y, J, mu=rootPowHom Omega k, gamma, F, Λ and original T/X,D,W. Retain all hP,h2,h3, M divisibilities and the original congruences. The cocycle coefficient ring is R=O/kO; it need not be a field or a domain. In the following C_e(g) denotes the action of cycPowDirichlet l e psi g on R.

- Bottom (136–142): ev evaluated at the actual tame generator tau in inertia at B, r with k*r=pi, tau*r-r=mu(1), ord(pi)=1, a=cycCharMod_M(gamma).val, k a residue unit. Q pays the unit hypothesis on k(y-f*r); decomposition fixes mu_M in the empty subset. If kappa_empty kills inertia it kills this tau. The native H at gamma reindexes the f weights. Multiply kappa_empty(tau) by C_e(gamma), not its inverse, to obtain (C_(e+1)(gamma)-1)T0. No division, no arbitrary normalization of tau. k=1 remains valid. ACCEPT caller interface.
- Cocycle (143–150): not an ev application. It uses X/T, the same mu, H with g, and hE. Keep arbitrary shift invariance separately on each actual F_j. The directed transport proof below specifies exactly how H is applied; do not replace X merely because one of its uses in ev can be merged. ACCEPT caller interface.
- Off-support (151–154): ev with additive r=0,b=0, V gives the unit guard at A, k is a unit, inertia fixes mu_N and prime-to-residue factor k*product I, hence fixes mu_M by mem_cycloGalGroup_of_inertia. N itself need not be a residue unit. Exact inertiaOff N l (insert p I) retained. ACCEPT caller interface.
- Continuity/normalization (131–135): no ev or field divisions. One finite Galois extension contains the finitely many y(x) evaluated by Λ; all actions and conjugations on it factor through the finite quotient. F_gamma=0; support restriction hΛ retained. No infinite intersection of neighbourhoods.

## Directed H transport, manuscript-ready caller bridge
For any F on M-torsion, let G(x)=F(a*x), with a representing the actual g action on mu_M. Source H (98–105) states
    C_e(g) Λ_I(d;G) = Λ_I(d + L(a);F),
where L(a)_q=L_q(a mod q); the native d+L sign is PLUS. Indeed t'=at on the base and u'=au at each q; the character weight obeys w(t')=C_e(g)w(t), whereas L_q(u)-d_q = L_q(u')-(L_q(a)+d_q). The permutation is legitimate at every q because the same a is a unit mod M. No shift invariance of arbitrary F is inferred from H.

Let Delta=F_(gi)-F_g. By T and abelian action on torsion, the difference operator gamma-i gamma i^-1 kills the k-torsion root-choice error g^-1 y(a*x)-y(x), so Delta(a*x)=a F_i(x) by the SAME injective mu. Set d=0, F=Delta, G=a F_i in H (not the reverse orientation). Then
    a C_e(g) κ_I(i) = Λ_I(L(a);Delta)
      = Λ_I(L(a);F_(gi))-Λ_I(L(a);F_g)
      = κ_I(gi)-κ_I(g).
The first equality is linearity, the second is subtraction, the third is hE applied individually to F_(gi), F_g in the same I context. Therefore the required cocycle action is C_(e+1)(g)=a C_e(g) on R. This recovers exactly the negative H certificate plus map_cycCharMod_mul in 143–150. No inverse scalar is needed, and the proof works over any O/kO. This bridge is a clarification of the audited local caller, not a new independent theorem. Merge the two ev callers through their common local evaluation; keep the cocycle as a separate H/X/hE branch. Reject attempting to retire X, applying hE to arbitrary F, reversing H, or claiming a global cut from a local residual merge. Resistance recalculated after the local ev simplification: no positive-net patch and X still used, so retain native route; no duplicate dispatch or extra wrapper.

## Executed regression of H, not the previous bottom or distribution tests
A distinct test of arbitrary functions (NOT assumed to satisfy D or hE). Exact small integer operations modulo k. Test both one- and two-coordinate reindexing, nonzero shift, and a nontrivial Dirichlet sign at N=3. This does not verify number-field facts or Lean. Reproduce:
~~~js
function regression(){
 const mod=(x,k)=>((x%k)+k)%k,gcd=(a,b)=>b?gcd(b,a%b):a,pow=(a,e,k)=>{let r=1;while(e--)r=mod(r*a,k);return r},units=m=>Array.from({length:m},(_,i)=>i).filter(i=>gcd(i,m)===1);
 const logs=(q,k)=>{for(let g=2;g<q;g++){let v=1,L=new Map;while(!L.has(v)){L.set(v,L.size%k);v=v*g%q}if(L.size===q-1)return L;}throw Error("generator")};
 let correct=0,wrongShift=0,wrongScalar=0,notInvariant=0;
 for(const [k,N,qs] of [[4,1,[5,13]],[8,1,[17]],[9,1,[19]],[4,3,[13]]]){
  const B=k*N,M=qs.reduce((r,q)=>r*q,B),U=units(B),A=units(M).slice(0,16),L=qs.map(q=>logs(q,k));
  for(let mask=0;mask<1<<qs.length;mask++){
   const I=qs.map((_,i)=>i).filter(i=>mask>>i&1);
   const psi=t=>N===1?1:(mod(t,N)===1?1:-1);
   const F=x=>{x=mod(x,M);return mod(x*x+3*x+Math.floor(x/3),k)};
   const Lambda=(d,e,f)=>{let out=0;function go(j,x,w){if(j===I.length){out=mod(out+w*f(x),k);return}const i=I[j],q=qs[i];for(let u=1;u<q;u++)go(j+1,x+u*M/q,mod(w*(L[i].get(u)-d[i]),k));}for(const t of U)go(0,t*M/B,mod(pow(t,e,k)*psi(t),k));return out};
   for(const a of A)for(let e=0;e<3;e++)for(const d0 of [0,1,k-1]){
    const d=qs.map((_,i)=>mod(d0+i,k)),plus=d.map((x,i)=>mod(x+L[i].get(a%qs[i]),k)),minus=d.map((x,i)=>mod(x-L[i].get(a%qs[i]),k));
    const C=mod(pow(a,e,k)*psi(a),k),left=mod(C*Lambda(d,e,x=>F(a*x)),k),right=Lambda(plus,e,F);
    if(left!==right)throw Error(JSON.stringify({k,N,mask,a,e,d,left,right}));
    correct++;if(left!==Lambda(minus,e,F))wrongShift++;
    if(Lambda(d,e,x=>F(a*x))!==mod(C*right,k))wrongScalar++;
    if(Lambda(d,e,F)!==Lambda(plus,e,F))notInvariant++;
   }
  }
 }
 return {correct,wrongShift,wrongScalar,notInvariant}
}
console.log(regression())
// Observed {correct:1440,wrongShift:48,wrongScalar:0,notInvariant:72}
// Separate basis-vector control for scalar orientation:
const k=9,a=2,mod=x=>((x%k)+k)%k,U=[1,2,4,5,7,8],F=t=>mod(t)===1?1:0;
const sum=f=>mod(U.reduce((s,t)=>s+t*f(t),0)),G=sum(t=>F(a*t)),R=sum(F);
if(mod(a*G)!==R||G===mod(a*R))throw Error("scalar control");
console.log({k,a,G,R,correct:mod(a*G),wrong:mod(a*R)})
// G=5,R=1, correct=1, wrong=2
~~~
Thus 1440 valid comparisons, 48 wrong-shift mismatches, 72 counterexamples to unrestricted shift invariance, plus an explicit reversed-scalar counterexample modulo 9. The initial aggregate produced no reversed-scalar mismatches; the targeted basis-vector control is essential. These are controls for the directed H interface only, not evidence for the full Jacobi or RH theorem.

## Acceptance and next action
Actual job receipts fetched this run: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 each all 3 completed/success. RUN132 state status.json directly read: pass, returncode 0, 1485.24s, 2026-11-29T18:24:03Z. No new native test or scanner/pruner execution; no actual declaration retirement. 76149 vs 81138 code lines inherited, not remeasured. No general O(N) proof discovery claim. Formal audit RUN153 already accepts the local scoped proof; editor can integrate into C1 without adding parallel variants. Full independent RH proof remains OPEN, ten-page goal not achieved. Preserve all accepted baselines and schedules.

RESUME HERE: close ev native gate absent a literal positive-net original-statement patch, hand off directed H and scoped local caller checklist to editor/manager. Select next distinct root-reachable supplier from latest manager board; do not reopen hE/ev or duplicate the finite-prime reciprocity_mod_ell or translator of_finite assignment. No edit to shared spine/ledger in this gate; editor owns scoped intake.
