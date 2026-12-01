# RUN146 — exact root-defect distribution and all-shift cancellation at the existing Kolyvagin caller

1 December 2026. Kernel lane; manuscript-ready mathematical delta, independent audit pending. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 1f04329041521cf99e919039b0447bbca12e812d (Kernel row), ledger 4a132ea223ef5c09c842d09470bcabfea157f7e8, spine fde2f4bbce5329014b5f52d376492f6da5fffafa (13501 whitespace words). Both pinned directives and five lightning checkpoints fetched, root AGENTS and protocol/queue/expansion consulted. Reuse RUN143 original kernel trace: exists_jacobi_family → exists_kolyvagin_cocycles → exists_detecting_points_component → exists_length_shaOdd_le, and distinct nsmul_component_eq_zero path, all mask 3. RUN145 Jacobi quotient awaits separate audit; use native D/T contracts here, not assumed acceptance of that candidate. Current spine:79,83 explicitly retains H,hE and distribution D. The already-audited bottom and Frobenius branches are not rederived.

## Manuscript-ready delta (ComponentBound:78–120)

Write k=ℓ^n, M₀=Nk, M=M₀∏_{q∈I}q, and use the SAME J,y,γ,μ and Λ as the existing derivative-family construction. In additive notation ky(x)=J(x). Put A_g=γ−gγg⁻¹ as an endomorphism of the additive multiplicative group of algebraic numbers. Since the Galois action on every finite root-of-unity group is abelian, A_g kills ALL torsion, not just μ_k. Covariance T and abelianness on μ_M imply A_g J(x)=0 for Mx=0, so A_g y(x)∈μ_k and μF_g(x)=A_g y(x) for the fixed isomorphism μ:ℤ/k→μ_k. For r|M, gcd(c,r)=1 and Mx=0, D says kE is torsion for E=Σ_{b mod r}y(x+b/r)−y(rx). Therefore E is torsion (if h kE=0 with h>0 then hk>0), and A_gE=0. Injectivity of μ gives the **exact** distribution
    Σ_{b mod r} F_g(x+b/r)=F_g(rx).
No compatible choice of radicals is required, no division by k, and the Jacobi defect itself need not vanish.

For S⊆I, Λ_{S,d}(F) is the native sum over a∈(ℤ/M₀)× with weight a^eψ(a) and u_q∈(ℤ/q)× with weights ∏_{q∈S}(L_q(u_q)−d_q), applied to F(a/M₀+Σ u_q/q). Here coefficients are in O/(k); L_q is additive logarithm on units valued in ℤ/k. Fix F=F_g. For r∈S, J'=S∖{r}, subtract the expression with d_r=0 from the one with arbitrary d_r. By exact distribution the difference is
    −d_r [Λ_{J',d}(F∘[r])−Λ_{J',d}(F)],
where [r] is multiplication by r on ℚ/ℤ. Since r≡1 mod M₀ and r≠q for q∈J', reindex u'_q=r u_q mod q, giving Λ_{J',d}(F∘[r])=Λ_{J',d'}(F) with d'_q=d_q+L_q(r). Strong induction on |S|, with empty S independent of d, makes this difference zero for EVERY shift. Set the coordinates to zero one at a time to obtain Λ_{S,d}(F_g)=Λ_{S,0}(F_g). Retain the source hP,h2,h3, positivity/nonzero moduli, r|M, q≠r, original logarithm maps and coefficient module. No assumption that all shifts or all F are equal pointwise.

This pays the exact D transfer and hE mechanism under the existing Jacobi and root/covariance premises. It is a local human derivation, not full proof of H (arbitrary cyclotomic-scalar covariance), of the six Jacobi outputs, or of the full derivative-family existence. H still required for cocycle construction: same F and shifts as in source :98–109,143–150. The audited Frobenius receiver :161–186 reuses hE and a separate principal-unit/weighted defect argument, not a second distribution proof. At :372 the small-prime annihilator uses its independently chosen J and does not require this hE argument; :438 invokes the full family and all three clauses, not just hE.

## Adaptive route and evidence

Initially considered forcing the Jacobi product defect to be zero or choosing compatible roots. Neither is needed and neither is supplied. Recompute after observing A_g annihilates every torsion order: exact distribution follows for arbitrary root choices, so merge all q-shift subproblems at the single induction invariant hE. Reindexing yields a SHIFTED lower-cardinality sum, not pointwise invariance; using induction only for all-zero shift would leave a gap. The known Frobenius and bottom derivations already use this exact interface; no repeat, no competing family, no full graph rescan. The current large-prime detector and independent annihilator paths are retained.

Pinned direct reads: ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b, lines 64–72,74–92,94–120,143–154,155–186,372–378,438–450; GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf, lines 90–103,117–138. Historical RUN109 job list actually fetched: 141049757839,141049807770,141054376890 completed success. No new native replay or fresh axiom audit.

Executed JS exact bounded modular regression of the shift identity and the reindexing with nontrivial examples: k=M₀=3, q∈{7,13,19}, all subsets, shifts in ℤ/3, e=0,1,2,3, c∈{2,4,5}, trivial ψ and F=floorDiff c mod 3. 768 all-shift comparisons (252 nonzero results), 576 scaled/reindexed comparisons, zero failures. Small integral operations representable exactly. This tests hE only, not algebraic-number roots, native Lean, or RH. Reproduce:
```js
const k=3,M0=3,qs=[7,13,19],mod=(x,n)=>((x%n)+n)%n;
function logtable(q){for(let g=2;g<q;g++){let a=1,T={};for(let i=0;i<q-1;i++){T[a]=i%k;a=a*g%q;}if(Object.keys(T).length===q-1)return T;}throw Error("primitive");}
const L=Object.fromEntries(qs.map(q=>[q,logtable(q)]));
function f(x,M,c){return Math.floor(c*mod(x,M)/M)-Math.floor(c*mod(-x,M)/M);}
function lam(M0,S,d,e,scale=1,c=2){
 const M=S.reduce((a,b)=>a*b,M0);let v=0;
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 function walk(j,x,w){if(j===S.length){v=mod(v+w*f(scale*x,M,c),k);return;}
 let q=S[j];for(let u=1;u<q;u++)walk(j+1,x+u*(M/q),mod(w*(L[q][u]-d[j]),k));}
 for(let a=1;a<M0;a++)if(gcd(a,M0)===1)walk(0,a*(M/M0),mod(a**e,k));return v;
}
let tests=0,nonzero=0,reindex=0;
for(let mask=0;mask<8;mask++){let S=qs.filter((q,i)=>mask>>i&1);
for(let e=0;e<4;e++)for(let c of [2,4,5]){if(S.some(q=>c%q===0))continue;
let base=lam(M0,S,S.map(()=>0),e,1,c);
for(let t=0;t<k**S.length;t++){let d=S.map((q,i)=>Math.floor(t/k**i)%k);
let x=lam(M0,S,d,e,1,c);tests++;if(base!==x)throw Error("shift");if(x!==0)nonzero++;
for(let r of qs.filter(q=>!S.includes(q))){let a=lam(M0,S,d,e,r,c);
let b=lam(M0,S,S.map((q,i)=>mod(d[i]+L[q][r%q],k)),e,1,c);
if(a!==b)throw Error("reindex");reindex++;}}}}
if(tests!==768||nonzero!==252||reindex!==576)throw Error("counts");
```
No new rh_scan/prune/reduce/auto/frontier execution (no native candidate or manager-approved replay); no actual source subtraction or retired kernel nodes; historical graph and all premises retained. No O(N) general proof discovery. The ten-page independent reconstruction remains open.

## RESUME HERE

Manager/formal audit: audit the exact torsion-defect transfer and all-shift induction at ComponentBound:84–120 independently, then editor replace the hE placeholder at current spine:79/83 once, retaining all hypotheses and accounting net word change. Next kernel step, if not paid by a peer, is the arbitrary-scalar H reindexing at :98–109 (including coefficient twist and additive log shifts), not another Jacobi or local Frobenius proof. HANDOFF manager, formal audit, editor. Preserve accepted native fallback.
