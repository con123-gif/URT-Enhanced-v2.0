/*
RH Human Proof Editor — local Smith-flag orbit basis with explicit IndexLe witness
28 November 2026. Human derivation and executed finite-model regression.
Credit Alpöge, Sernau, Anthropic collaborators and Claude for upstream mathematics.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight read mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 506b7eff35b209c869626443c054e635c799a3d9, ledger e517e448ae42f472c3aded1033299db1d18fba82,
AGENTS, SWARM, HANDOFF, EXPANSION and five mandatory lightning checkpoints
99916ed1a2060ab6df89ed2c5e98304e71e887e3,
52b7e4ba0f017c3a381cfa300db940b6cbe514bc,
e3ffa2510895ddfda715a50fed35d11c9a1d5352,
d1222a0c4b223842a4364dae820ff8caf80e2aee,
da755b6ca49f64b39a6c97c120ceb68b8f956cb8.

Baseline RUN109 independently fetched audit-5 blob d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, zero missing, no nonstandard axioms/sorryAx/unsafe/partial.
New joint C1/C2 run 46174290770 actual receipt blob 9dc89fcedd0de6c7469d7f9387b8df3620577065
and masks c2f2a985f0dfc9627ac02858642335b89f66adad pass; graph local, full_RH_replay=false,
human_assembly_verified=false. Integration 31f6f7f5 owns terminal transport; don't duplicate.
Previous editor weighted B4 family candidate 098161cf remains PREPARED, not replayed.

Dynamic route:
1. Joint finite-star endpoint now has native local evidence: leave its terminal
   transport to integration; no new mathematical derivation needed on that branch.
2. Full orbit span was refuted as a consequence of IsSpread in peer fadbb9cb.
   Backtrack to peer 8e4c9da1's actual near-rank orbit context; retain original C.
   Do not re-prove scalar cancellation (587b6e01), complex trace rank, or global
   uniform invariant quotient ratio (dc55e8a7). Those do not prove integral flags.
3. In the local weighted-flag route, target Smith decomposition of N in M and
   enumeration of all group elements are unnecessary for a sufficient witness.
   Recompute: after source Smith basis and residue action are supplied, only a
   nested invariant span and one weighted basis are needed; no target Smith
   certificate, no universal quotient-subspace optimization. Explore candidate
   orbit directions and propagate only independent directions. A rejected
   dependent vector's generator images are already in the span of the generator
   images of the accepted basis; no need to branch from it. Equal valuations
   are merged only in the same p, embedding, Lambda, T, Gamma, group context.
4. Reject stronger equality with actual target index: higher-valuation terms
   can improve index (negative control below). Reject automatic native budget:
   no actual source Smith flags or residue action data were obtained in this run.
   Keep original A/B/C and all live graphs; no global retirement.

Exact source (read actual bodies):
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a:
Data.IndexLe, Data.short_forms (common q, B_s, IndexDvd.sup).
New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:
Data.exists_indexDvd_Bmu_divisible (uniform good submodule for every coprime
twist and good datum; served marked Hecke, N Fourier, zero-cost other cases).
New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508:
IndexDvd.of_det_dvd, IndexDvd.comap and IndexDvd.sup.
New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:
allowedLoss and sum_allowedLoss_mul_log_le.
New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6:
IsSpread. Source matched with peer orbit derivation, same near-rank context.

THEOREM (explicit weighted orbit-basis certificate).
Let O be a valuation ring with fraction field K, maximal ideal m, valuation
v normalized by v(p)=1, and residue field k. Let Lambda be a finite free
source lattice, T:Lambda -> W O-linear into a K-vector space with a finite
group G acting K-linearly. Let M=sum_g g T(Lambda), a finite free O-lattice
of rank n. Assume Gamma has a source Smith basis e_i with Gamma=sum_i
O a_i e_i, a_i nonzero in O, w_i=v(a_i)>=0. The actual native Gamma is
chosen within the good source submodule using its IndexDvd on a basis.
Let N=sum_g g T(Gamma); all its elements have integral lifts for every
coprime twist at this embedding by the original gauge/seesaw hypotheses.
Let F_t=span_k{overline(g T(e_i)): w_i<=t, g in G} in M/mM.

Choose a residue basis incrementally by increasing distinct w_i:
at each weight add independent residue images of source vectors of that
weight and their group translates, retaining all earlier basis elements.
At each threshold it spans F_t. For each selected vector retain its source
index i_j and group word g_j. Its lift u_j=g_j T(e_i_j) lies in M, and the
n lifts form an O-basis of M: their coordinate determinant in any M-basis
is nonzero modulo m, hence a unit. Thus a_i_j u_j lies in N. The diagonal
matrix A with entries a_i_j in that basis has det valuation
    C = sum_j w_i_j = sum_t t * (dim F_t - dim F_(t-))
      = integral_0^infinity (n-dim F_t) dt.
Here the last equality is the elementary tail-sum identity for finitely
many weights; for discrete valuations use the normalized layer sum.
The greedy construction minimizes C among all residue bases selected
from these labelled orbit images: any other basis has at most dim F_t
vectors of weight <=t, so its tail integral is >=C.

This gives an explicit sufficient determinant witness, without calculating
Smith exponents of the target N: in u-coordinates, A(O^n) is contained in N.
Apply native IndexDvd.of_det_dvd with z=det A, then pull back along the
coordinate map O^n -> M, c -> sum_j c_j y_j, for the SAME globally selected
short independent family y_j (each in M). Apply IndexDvd to the standard
coefficient basis. Its determinant divides z and its row combinations
lie in N. Consequently their lifts are integral and
    norm_iota(det recombination) >= exp(- C log p).
No need that y be a basis of M over O. No need to replace the global y
or use the local u_j for its archimedean estimate. Local u_j, a_i and
recombination matrices may vary with iota, but the source flags are
independent of the coprime twist in the original good submodule; in
Data.IndexLe use e(p)=log(p) times a uniform bound on C over iota.
Take e=0 at zero-cost primes (original native l=0), retain exact normalized
q, N prime and served-prime flags. The resulting sum must satisfy the
peer near-rank residual budget from 8e4c9da1:
    sum_p e(p) <= [n Kstar - (3d+n)L - (d-n) b^2 x^99]/2
where d=rowDim, Kstar=(logB)^2 budget, L=logB budget.
No proof here of that numeric inequality or native input extraction.
Only one target Smith operation is removed from the conditional proof;
actual native replacement still needs a Lean basis/IndexDvd transport.

GENERATOR CLOSURE, not enumeration of G.
Given finite generators S of G acting on M/mM, keep one row-echelon
basis across ascending weights. Queue newly independent vectors only.
For each queued vector apply every generator, append only independent
results, retain the original source label and word. At the end of a
weight, the span contains the seeds and is invariant: previously
accepted basis images were already processed; all newly accepted
images have been processed; dependent vectors add no direction.
For a finite group, closure under generators implies closure under
inverses, hence it equals F_t by minimality. Every accepted vector
causes at most |S| generator applications, with at most n accepted
vectors total. At most v source tests and n*|S| generator tests
(v here is number of source basis vectors, not valuation). Dense
modular elimination may cost O(n^2) per test, generator actions have
their own costs, and input Smith/residue/action construction is NOT
included. Sorting weights costs O(v log v); no claim of O(N) general
proof discovery or linear bit complexity. This is propagation of
nested exact live subspaces, not a static ranking of arbitrary lemmas.

Strict negative control: trivial group, O=Z_(2), T(e1)=2, T(e2)=1,
Gamma=O e1 + 4 O e2. M=O, N=2O. C=2 while actual target index is 1.
Do not confuse weighted residue-basis optimum with exact target index.
Also full residue rank cannot itself force a cheap cost when all
source weights are large. No assumption on whether p divides |G|.

Actual tests below use exact small finite-field arithmetic (p<=7) and
independent p-adic pivot elimination modulo p^(n*maxWeight+1) with BigInt.
All cases have full M=O^n by including standard basis seeds; groups are
cyclic, symmetric (two generators), a two-coordinate swap subgroup, and
trivial; no semisimplicity assumption. Exhaustive oracle enumerates group
elements and independently rebuilds rank at every threshold. Pivot oracle
computes target index of all weighted orbit generators; a pivot of minimum
valuation divides every residual entry in the truncated DVR, row elimination
isolates its column, column elimination isolates its row without changing
the residual block. The modulus exceeds n*maxWeight, an index upper bound
from the scaled standard basis seeds. Tests are not actual native D data.
Observed output:
{
  "cases": 768,
  "layerChecks": 2901,
  "witnessChecks": 2688,
  "exactIndexChecks": 768,
  "strictBounds": 57,
  "groupActions": 3360,
  "seedTests": 4992,
  "rejected": 5664,
  "exhaustiveLayerImages": 163871,
  "negativeControls": 3
}

No native Lean/lake on sandbox PATH; rh_scan/prune/reduce/auto/frontier not
executed this run. No new CI registration or compilation PASS claimed.
No root graph changed. Keep accepted RUN109 and all peer alternatives.

RESUME HERE: extract actual served-prime source Smith basis and induced
residue action on M from TwistedHeckeType / marked operators at one fixed
native admissible D and embedding (or provide a source-level uniform rank
proof); use the explicit diagonal IndexDvd witness above instead of
diagonalizing N. If no actual data extraction, prove the weighted flag
inequality symbolically, not by more synthetic regressions. Coordinate
with integration/Galois/kernel; N Fourier prime remains separately open.
*/

function experiment(){
  const assert=(x,m)=>{if(!x)throw Error(m)};
  let seed=28112026;
  const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
  const mod=(x,p)=>((x%p)+p)%p;
  const inv=(x,p)=>{for(let i=1;i<p;i++)if(mod(x*i,p)===1)return i;throw Error("inverse")};
  const apply=(g,v)=>g.map(i=>v[i]);
  const basis=(n,p)=>{
    const piv=Array(n).fill(null);
    let rank=0;
    return {add(v){let u=v.map(x=>mod(x,p));for(let i=0;i<n;i++){if(!u[i])continue;if(piv[i]){let k=u[i];u=u.map((x,j)=>mod(x-k*piv[i][j],p))}else{let k=inv(u[i],p);piv[i]=u.map(x=>mod(x*k,p));rank++;return true}}return false},rank:()=>rank};
  };
  const group=(gens,n)=>{
    let id=Array.from({length:n},(_,i)=>i), q=[id],seen=new Set([id.join(",")]);
    for(let i=0;i<q.length;i++)for(const g of gens){let h=apply(g,q[i]),key=h.join(",");if(!seen.has(key)){seen.add(key);q.push(h)}}
    return q;
  };
  const closure=(cols,weights,gens,n,p)=>{
    let B=basis(n,p),chosen=[],layers=[],actions=0,seedTests=0,rejected=0;
    for(const w of [...new Set(weights)].sort((a,b)=>a-b)){
      let queue=[];
      function visit(v,source,word){if(B.add(v)){let r={v,source,word,w};queue.push(r);chosen.push(r)}else rejected++}
      for(let i=0;i<cols.length;i++)if(weights[i]===w){seedTests++;visit(cols[i].map(x=>mod(x,p)),i,[])}
      for(let j=0;j<queue.length;j++)for(let k=0;k<gens.length;k++){actions++;let r=queue[j];visit(apply(gens[k],r.v),r.source,[...r.word,k])}
      layers.push([w,B.rank()]);
    }
    return {chosen,layers,actions,seedTests,rejected,cost:chosen.reduce((a,x)=>a+x.w,0)};
  };
  const vp=(x,p)=>{if(x===0n)return Infinity;let e=0;while(x%p===0n){e++;x/=p}return e};
  const pIndex=(columns,n,p,maxExp)=>{
    let P=BigInt(p),K=n*maxExp+1,M=P**BigInt(K);
    const red=x=>(x%M+M)%M;
    const unitInv=(x,m)=>{let a=x,b=m,u=1n,v=0n;while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n,"nonunit");return (u%m+m)%m};
    let A=Array.from({length:n},(_,i)=>columns.map(c=>red(BigInt(c[i])))),s=0;
    for(let k=0;k<n;k++){
      let e=Infinity,r=-1,c=-1;
      for(let i=k;i<n;i++)for(let j=k;j<columns.length;j++){let t=vp(A[i][j],P);if(t<e){e=t;r=i;c=j}}
      assert(Number.isFinite(e),"rank or modulus bound");
      [A[k],A[r]]=[A[r],A[k]];
      for(let i=0;i<n;i++)[A[i][k],A[i][c]]=[A[i][c],A[i][k]];
      const d=P**BigInt(e),u=unitInv(A[k][k]/d,M/d);
      for(let i=k+1;i<n;i++){let z=(A[i][k]/d*u)%(M/d);for(let j=k;j<columns.length;j++)A[i][j]=red(A[i][j]-z*A[k][j]);assert(A[i][k]===0n,"pivot elimination")}
      s+=e;
    }
    return s;
  };
  let result={cases:0,layerChecks:0,witnessChecks:0,exactIndexChecks:0,strictBounds:0,groupActions:0,seedTests:0,rejected:0,exhaustiveLayerImages:0,negativeControls:0};
  for(const p of [2,3,5,7])for(let n=2;n<=5;n++)for(let kind=0;kind<4;kind++)for(let trial=0;trial<12;trial++){
    const id=Array.from({length:n},(_,i)=>i);
    const cycle=id.map(i=>(i+1)%n),swap=id.slice();[swap[0],swap[1]]=[swap[1],swap[0]];
    const split=id.map(i=>i<2?1-i:i);
    let gens=[ [cycle],[cycle,swap],[split],[id] ][kind];
    let cols=Array.from({length:n},(_,i)=>id.map(j=>+(i===j)));
    for(let j=0;j<3;j++)cols.push(id.map(()=>rnd(2*p+1)-p));
    let weights=cols.map(()=>rnd(5)),G=group(gens,n),r=closure(cols,weights,gens,n,p);
    assert(r.chosen.length===n,"not full rank");
    let prev=0,cost=0;
    for(const [w,k] of r.layers){
      const B=basis(n,p);
      for(let i=0;i<cols.length;i++)if(weights[i]<=w)for(const g of G){B.add(apply(g,cols[i]));result.exhaustiveLayerImages++}
      assert(B.rank()===k,"layer disagreement");cost+=w*(k-prev);prev=k;result.layerChecks++;
    }
    assert(cost===r.cost,"weighted cost");
    let B=basis(n,p);
    for(const z of r.chosen){let v=cols[z.source];for(const k of z.word)v=apply(gens[k],v);assert(z.w===weights[z.source]&&v.every((x,i)=>mod(x,p)===z.v[i]),"word witness");assert(B.add(v),"witness dependent");result.witnessChecks++}
    let target=cols.flatMap((v,i)=>G.map(g=>apply(g,v).map(x=>x*p**weights[i])));
    let exact=pIndex(target,n,p,Math.max(...weights));
    assert(exact<=r.cost,"invalid index upper bound");
    result.exactIndexChecks++;result.strictBounds+=+(exact<r.cost);
    result.groupActions+=r.actions;result.seedTests+=r.seedTests;result.rejected+=r.rejected;result.cases++;
    assert(r.actions<=n*gens.length,"repeat action");
  }
  let r=closure([[2],[1]],[0,2],[[0]],1,2);
  assert(r.cost===2&&pIndex([[2],[4]],1,2,2)===1,"strict counterexample");result.negativeControls++;
  r=closure([[1,0],[0,1]],[0,3],[[1,0]],2,2);
  assert(r.cost===0&&r.layers[0][1]===2,"closure needed");result.negativeControls++;
  r=closure([[1,0],[0,1]],[3,3],[[1,0]],2,2);
  assert(r.cost===6&&pIndex([[8,0],[0,8]],2,2,3)===6,"positive obstruction");result.negativeControls++;
  return result;
}
console.log(JSON.stringify(experiment(),null,2));
