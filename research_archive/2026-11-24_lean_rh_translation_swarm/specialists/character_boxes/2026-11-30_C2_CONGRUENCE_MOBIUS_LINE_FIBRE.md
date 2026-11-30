# C2: one-line fibre cancellation at the actual integral-model receiver

30 November 2026. Manager board ab28c0fdbe643232e1635ff1853e01716bbc14b3, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine ba29faf539250996d1d3825b45ed74a2c507e60f. Continues the level-section transport note 9fff7af252a4942efc81f9050297721af033e375; not its independent audit. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude; classical subspace Möbius cancellation/Weisner. Human caller proof with finite regression, not native replacement or RH closure.

## Manuscript-ready payment (one existing caller, not a new framework)

At ModelExistence.lean:87–101 fix the original k-point x of the SAME Hecke cover C_i killing the given prime set, safe split place w of residue size q=p^f, and ALL Hecke legs u_A. The countable residue point z of x and valuation arc α centred at z supply a common characteristic-p residue field K. Use m_A=(n−dim A)f, so p^m_A=q^(n−dim A), and the actual full-structure/safe/good hypotheses of congruence_step. Its conclusion gives W≠0 and the reduced twisted neighbour y_A=Frob_K^m_A followed by reduction of α and u_A, constant on A+W.

Choose just one line L⊆W (possible since W≠0). Then y_A factors through A+L, since (A+L)+W=A+W. For each B⊇L of dimension b≥1, the fibre {A:A+L=B} is B itself and all complements of L in B. There are exactly q^(b−1) complements: choose B=L⊕C and identify them with graphs of all linear maps C→L. With the ORIGINAL integer Hecke weight μ(A)=(-1)^dim A q^binom(dim A,2), their total is

    μ(B)+q^(b−1)μ(C)=0,

because binom(b,2)=binom(b−1,2)+b−1. Hence the sum of μ(A)[A+L] is zero in the free abelian group. Push forward through y_A and through the actual twisted k-points: Frobenius commutes with the field embeddings from the residue field of z into K and k, and Spec of a field embedding is epi, so equality over K descends to z and ascends to k. This proves the exact Model.congruence field, with unchanged exponents and multiplicities, for every original x. Do not replace the pointwise formal sum by equality of maps or assume reduction injective. Preserve the arc-existence, centre and good-place hypotheses; no proof of the geometric congruence_step supplied here.

## Original route, provenance and adaptive decision

- First external literal caller found by source search and direct pinned read: Lib/Shimura/IntegralModel/ModelExistence.lean fc9ac013a589a298a1f5139d4107a0647abf1949, lines 87–101, inside exists_model. At 90–91 it invokes congruence_step, 92–96 takes two Cancels.mono transports around the original Möbius argument, 97–98 establishes the kernel of the central baseHom using the original point killing the prime set, 99–101 transports equality via Frobenius naturality and epi cancellation.
- Lib/Shimura/CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159, 23–32, 104–122. W chosen by geometry, not by the cancellation; line L is chosen AFTER W.
- Lib/Shimura/Uniformisation/RiemannFormAdelic.lean 0eff57ba126347876b3697fffaa11308ad6de073, 80–83: exact integer μ, rank, q and exponents of Model.congruence.
- Lib/General/Geometry/LocalTerms.lean e924464dc0410fb445bc48e63ba53458755d47e1, 90–94: congruence for all k-points killing the prime set. Lib/Cohomology/Etale/Defs.lean 03e6459a8cecc33498c8feeb3df1b06da807f6c3, 188–193: Cancels and pushforward along FactorsThrough.
- Original Möbius proof uses F(B)=Σ_(A+W=B) μ(A). Its lower sum Σ_(C≤B) F(C) is 0 if W not≤B (empty), otherwise Σ_(A≤B) μ(A)=∏_(j<dim B)(1−q^j)=0 because dim B>0. Möbius inversion gives F(B)=0. This is exactly the compact 93–96 q_binomial_submodule route, not an arithmetic estimate. Lib/Adelic/Adeles/IdeleHilbert90.lean a2136c7b9d7e7f4ab291bbab633e46958e71bb23, 30–52 supplies the q-binomial identity. Expanded-source corroboration only, NOT substituted for compact evidence: grh/src/Lib/Shimura/IntegralModel/TowerExistence.lean f378846c366a60e6200495d9fc28e23501ed5a3f, 104–135.
- Adaptive navigation: first trace actual receiver and exact μ, then test original lower-sum inversion, which is valid but needs two general combinatorial tools; after identifying W≠0 recompute local resistance and refine to L. It gives direct two-term fibre cancellation using only complement counting, then reuses native transport. Reject W=0 (fibres singletons, nonzero weights), pairing each complement with B separately (would overcount B), deduplicating reduced points before summing, and replacing field descent by point injection in the wrong direction. Merge only the common context of same x, arc, w, W and all legs. Selected human local proof; original native route frozen. No claim q-binomial is globally removable (other literal consumers exist), or that a Lean replacement would have fewer lines.

## Executed regression (finite prime fields, not proof)

Enumerated actual subspaces by closure under adding one vector, and grouped the integer weights by A+W for coordinate W of every dimension 1..n. Coordinate W represents each possible dimension by GL symmetry; the calculation did not enumerate every possible W or extension field. All 93 positive-W fibres had sum zero; all 394 W=0 singleton controls had nonzero weight. Per (q,n): subspaces / positive-W fibres: (2,1) 2/1; (2,2) 5/3; (2,3) 16/8; (2,4) 67/24; (3,3) 28/9; (3,4) 212/37; (5,3) 64/11. Exact BigInt weights, floating logarithm used only to recover dimension of these tiny powers (not a numerical cancellation test). Reproduce with Node JS:

```js
function test(q,n){
 const mod=x=>((x%q)+q)%q;
 const vecs=Array.from({length:q**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/q**j)%q));
 const enc=v=>v.reduce((s,x,j)=>s+x*q**j,0);
 const add=(a,b,c)=>a.map((x,j)=>mod(x+c*b[j]));
 const key=S=>[...S].sort((a,b)=>a-b).join(",");
 const extend=(S,v)=>new Set([...S].flatMap(x=>Array.from({length:q},(_,c)=>enc(add(vecs[x],v,c)))));
 let all=new Map([["0",new Set([0])]]), todo=[all.get("0")];
 for(let i=0;i<todo.length;i++){let S=todo[i];for(let v=1;v<vecs.length;v++){if(S.has(v))continue;let T=extend(S,vecs[v]),k=key(T);if(!all.has(k)){all.set(k,T);todo.push(T)}}}
 let count=0, neg=0;const weight=S=>{let d=Math.round(Math.log(S.size)/Math.log(q));return BigInt((-1)**d)*BigInt(q)**BigInt(d*(d-1)/2)};
 for(let d=1;d<=n;d++){
 let sums=new Map();for(let S of todo){let T=S;for(let j=0;j<d;j++)T=extend(T,vecs[q**j]);let k=key(T);sums.set(k,(sums.get(k)||0n)+weight(S))}
 if([...sums.values()].some(x=>x!==0n))throw Error("nonzero fibre");
 count+=sums.size;
 }
 for(let S of todo)if(weight(S)!==0n)neg++;
 return {q,n,subspaces:todo.length,positive_W_fibres:count,W_zero_nonzero_fibres:neg};
}
console.log([[2,1],[2,2],[2,3],[2,4],[3,3],[3,4],[5,3]].map(([q,n])=>test(q,n)))
```

Actual execution in tool JS isolate, same code except output via text; no native Lean compilation. RUN109 status.json b79fa2f7645c9a43ba4568bea712d13dbb1a847c directly read: returncode 0, 928.49 s, run 46167991747; jobs API 3/3 success. Current mission and manager board, both pinned sprint/lightning directives, five checkpoint excerpts and live spine/ledger consulted. No source lines removed, no graph update, no O(N) proof-search claim. Keep A1–C3 OPEN, independent assembly and clean candidate build OPEN. Manager owns native scheduling; do not dispatch another build or edit canonical manuscript.

RESUME HERE: independent audit/editor intake of the single-line complement cancellation at ModelExistence 92–96, preserving the exact 97–101 descent. If approved and shorter, replace only this local human explanation; integration decides whether a native in-place proof is economical. Do not repeat previous level-section transport. HANDOFF manager/editor/audit.
