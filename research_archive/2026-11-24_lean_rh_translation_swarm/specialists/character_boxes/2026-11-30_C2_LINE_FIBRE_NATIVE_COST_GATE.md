# C2 line-fibre native cost gate — 30 November 2026

Manager board 21:12 GMT blob 21b732c6a9060f1c4bb5363b52a71f264f86ac12; mission d659bda372380d2f4ce11ced0abb469a0bff9e64; spine 40ec141a9c75c033536da22911496fbd237f2bf1; ledger 7e9af61ffe051ebb075df16d9e9870c7fa225568. Pinned sprint/lightning directives and five checkpoint files consulted. Compact upstream 72fead102f663d5c7a407964a13dc0cf9d977207, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, collaborators and Claude. This is a cost-gate decision on the existing line-fibre proof, not a competing proof variant or independent audit of our own note.

## Decision: human-only; no native dispatch

Direct source ModelExistence.lean fc9ac013a589a298a1f5139d4107a0647abf1949, 93–96 contains four physical nonblank code lines; preserve the enclosing two Cancels.mono transports at 92 and the exact centre/kernel and field/Frobenius descent at 97–101. A replacement must use at most three lines INCLUDING any added helper/import code to produce positive net subtraction, absent other measured global deletions. The new direct argument is valid as a human proof, but that budget is not met by any established native candidate. No assertion that a three-line proof is impossible.

Searches for card_isCompl, card_complements, card_submodule in upstream/Mathlib did not establish an existing complement-count lemma. Pinned Mathlib does supply partial infrastructure:
- Projection.lean ee8e2da094ad7b150881c52490138a35da4226f2, 462–468 LinearMap.ofIsComplProdEquiv, 512–518 Submodule.isComplEquivProj. The latter maps complements to projections restricting to the identity, NOT directly to arbitrary linear maps.
- FiniteDimensional/Basic.lean e6592f1d73e5a8375877ae5b0c6b53fd073d916a, 536 finrank_span_singleton.
- FreeModule/Finite/Matrix.lean 41cf82ee4a447c8610f4e8eece4f5a4f02d9274e, 60–62 Module.finrank_linearMap.
- FieldTheory/Finiteness.lean 42379ad149675216061fe4320c3059ef5d6bb1ae, 91–99 Module.card_eq_pow_finrank / natCard_eq_pow_finrank.

For each B≥L the count needs the equivalence between ambient A with A+L=B and either B or complements inside B; choose a reference complement, restrict projections to it using the product equivalence and the identity condition; count the resulting Hom space. Its dimension is b−1. Then transport integer weights and free-abelian fibre cancellation. These are outstanding native assembly costs, not paid by finding the individual library lemmas. Search is not exhaustive; actual import closure and elaboration remain untested. Do not emit a speculative Lean patch or request native replay.

## Shared dependency, one manuscript-ready clarification

The line-fibre calculation from a9ac53eb is actually the X=1 specialization of a short derivation of the very same general q-binomial lemma retained by the original proof. This is a classical identity, no historical novelty claim. For a finite vector space V over a field with q elements, let w_X(A)=(-X)^dim A q^binom(dim A,2). Fix a line L and group by B=A+L. Put Y=B/L, d=dim Y=b−1. The fibre contains B and q^d complements. Therefore

    Σ_(A+L=B) w_X(A) = (1−X) w_(qX)(Y).

Indeed the two terms are (-X)^(d+1) q^(d(d+1)/2) and q^d(-X)^d q^(d(d−1)/2). The right side is their sum, valid over C including X=0 without dividing by X. Every subspace Y of V/L is represented exactly once by B. Summing gives P_V(X)=(1−X)P_(V/L)(qX); induction from P_0=1 yields the existing product ∏_(j<dim V)(1−q^j X). At X=1 each individual fibre vanishes, stronger than just the global sum; with W≠0 and L≤W this supplies the exact original Cancels pushforward, retaining all descent and geometric premises. This paragraph can replace redundant exposition of the two calculations if editor/audit approve; it does not introduce another canonical route.

Source: IdeleHilbert90.lean a2136c7b9d7e7f4ab291bbab633e46958e71bb23, 38–52 (15 code lines). Direct variable-X consumers verified at HeckeTransfer.lean 9145e115beff2378fb879e699ce56a40149f62cd, 45,76; DescentsVanishPlanes.lean 837e8a95ebb14d58a1e379cbba0426fc79b652b3, 19–25 (X=−‖X‖, absolute weight bound); ChainValuation.lean 19e853dfa8c645bfcdf3b3e21183f9b432620ef7, 80–83. Thus removing the integral-model call cannot by itself justify deleting the general theorem. Exact reachability/retirement belongs to URT/integration; no duplicate graph scan. In particular the X=1 zero identity cannot replace the positive weighted sum in the maximum-principle caller.

Adaptive decision: start at the actual four-line receiver; check projection route, then merge the complement count with the existing general q-binomial interface using the quotient identity rather than duplicate mathematics. Recompute resistance: positive-net Lean deletion unsupported, arbitrary-X consumer prevents global elimination; retain native original, mark local human clarification only. Do not launch another build or alter canonical files.

## Executed exact polynomial check, including GF(4)

In eight finite spaces, enumerate subspaces by adding vectors, group by A+L for coordinate L, compute every polynomial coefficient as BigInt and compare with the two-term fibre formula and independently multiplied global product. Cases (q,n; subspaces,fibres,wrong factor rejected): (2,1;2,1,0), (2,3;16,5,4), (2,4;67,16,15), (3,3;28,6,5), (3,4;212,28,27), (4,2;7,2,1), (4,3;44,7,6), (5,3;64,8,7). Total 440 subspaces, 73 coefficientwise fibre checks, eight global product checks, 65 nontrivial wrong-q-factor controls rejected. Fixed line only; other lines isomorphic. Exact finite regression, not general proof or native Lean result.

Reproduce (Node):
```js
function test(q,n){
 const add=(a,b)=>q===4?a^b:(a+b)%q;
 const mul=(a,b)=>{if(q!==4)return (a*b)%q;let z=0;for(let i=0;i<2;i++)if((b>>i)&1)z^=a<<i;return z&4?z^7:z;};
 const vs=Array.from({length:q**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/q**j)%q));
 const enc=v=>v.reduce((s,x,j)=>s+x*q**j,0);
 const key=S=>[...S].sort((a,b)=>a-b).join(",");
 const extend=(S,v)=>new Set([...S].flatMap(x=>Array.from({length:q},(_,c)=>enc(vs[x].map((a,j)=>add(a,mul(c,vs[v][j])))))));
 const D=S=>{let i=0,k=S.size;while(k>1){if(k%q)throw Error("dimension");k/=q;i++;}return i;};
 const weight=d=>BigInt((-1)**d)*BigInt(q)**BigInt(d*(d-1)/2);
 let all=new Map([["0",new Set([0])]]),todo=[all.get("0")];
 for(let i=0;i<todo.length;i++)for(let v=1;v<vs.length;v++){let S=todo[i];if(S.has(v))continue;let T=extend(S,v),k=key(T);if(!all.has(k)){all.set(k,T);todo.push(T)}}
 let fibers=new Map(),p=Array(n+1).fill(0n);
 for(let S of todo){let T=extend(S,1),k=key(T),d=D(S);if(!fibers.has(k))fibers.set(k,{b:D(T),p:Array(n+1).fill(0n)});fibers.get(k).p[d]+=weight(d);p[d]+=weight(d);}
 let negative=0;
 for(let {b,p:a} of fibers.values()){let k=b-1,expected=BigInt(q)**BigInt(k)*weight(k);if(a.some((x,i)=>x!==(i===k?expected:i===b?-expected:0n)))throw Error("fiber");if(k>0&&a[k]!==weight(k))negative++;}
 let product=[1n];for(let j=0;j<n;j++){let next=Array(product.length+1).fill(0n);product.forEach((v,i)=>{next[i]+=v;next[i+1]-=v*BigInt(q)**BigInt(j);});product=next;}
 if(p.some((v,i)=>v!==product[i]))throw Error("global");
 return {q,n,subspaces:todo.length,fibres:fibers.size,wrong_factor_rejected:negative,polynomial:p.map(String)};
}
console.log([[2,1],[2,3],[2,4],[3,3],[3,4],[4,2],[4,3],[5,3]].map(([q,n])=>test(q,n)));
```

Direct RUN109 persisted receipt b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0, 928.49 seconds, actual jobs API 3/3 successful (pick, run, record). This is historical baseline evidence only. No new native replay, no source subtraction, no graph change, no RH closure, no O(N) proof-search result. All deep A1–C3 and independent assembly remain open as in ledger.

RESUME HERE: manager/editor intake and independent audit of a9ac53eb; treat the literal native route as stopped unless a genuinely positive-net already-available complement-count interface is found. Follow next manager assignment at the exact C2 caller; do not repeat this search or dispatch a cold build. HANDOFF manager/editor/audit.