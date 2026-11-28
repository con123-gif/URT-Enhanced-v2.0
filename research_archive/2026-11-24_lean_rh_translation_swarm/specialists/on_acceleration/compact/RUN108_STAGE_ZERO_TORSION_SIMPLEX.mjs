/*
RUN108 — explicit minimal stage-zero torsion evaluation family for the actual A2 short-column span.
28 November 2026. Human mathematical reduction, source-matched; no native Lean replay.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read latest ONE_EQUATION_MISSION, LIVE_PROOF_SPINE, LIVE_OBLIGATIONS, SWARM,
HANDOFF, EXPANSION, AGENTS; checked latest integration/audit and theta
RUN93/RUN107. Existing short-span human proof:
integration/2026-11-26_COMPACT_SHORT_SPANNING_COLUMNS.md, sections 1–4.
Do not repeat its lattice or norm arguments. RUN107 restricted energy is
optional on the newly accepted terminal route, so do not start another
cold build. Independently read immutable RUN109 terminal audit at
8cf590a71ded71a5ebd00fbdea29d6fa45c39427:
compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/audit-5.json.
It reports 207825 nodes, 8747620 edges, zero missing, 3 axioms, no sorryAx,
unsafe or partial nodes. This is upstream-mathematics reassembly, not an
independent human reconstruction. Original and reduced graphs retained.

NEW EXACT STAGE-ZERO SUPPLIER (finite unisolvent witness, no rank search):
New/Data/AdmissibleData.n is k+j(t+1), ColumnDefs.card_X gives k at j=0.
LiveSum.kappa has only height 1 below k, with a columns at tops, 0 elsewhere;
lastEntry at j=0 is zero. For k=1 there are no positive heights below k.
ZerosCostDegree: minor is a determinant with the first h columns, tableauPoly
is their product, StdTableau is the chosen independent spanning set of
ALL tableau minor products, and weylEval evaluates nablaBasis.
Consequently at each top (when k>1) the native height-one coordinate
polynomials are exactly the homogeneous monomials of degree a in the k
first-column entries, up to permutation of the native chosen index.
Every such monomial occurs from a height-one filling, and two equal
monomials cannot belong to the independent set. Off tops the basis is
the singleton constant 1. This uses the actual standard-set span and
independence theorem, not a guessed semistandard indexing.

Fix a single primitive Q-th root z in C, Q=a+1 (Q=1 for a=0).
For a top choose a row ordering, set its first entry to 1, and set
the other k-1 first-column entries to z^{beta_i}, for beta in
I={beta in N^{k-1}: |beta|<=a}. Set all unused array entries to 1.
For k=1 use the singleton array, as also for every off-top block.
All entries are roots of unity, so all conjugate norms are 1 and all
p-adic valuations are 0, including at primes dividing Q.
There is NO assertion about distinct reductions mod p or p-adic
invertibility of the evaluation matrix.

Proof of exact rank over C: after the first entry is set to 1 the
homogeneous basis becomes the monomials x^alpha, alpha in I. Put
  F_alpha(x)=prod_i prod_{r=0}^{alpha_i-1}(x_i-z^r).
Each F_alpha equals x^alpha plus lower-total-degree monomials, so
the F_alpha form a basis by a unitriangular change of coordinates.
Evaluate at x(beta)=(z^{beta_i})_i:
  F_alpha(x(beta))=0 unless beta_i>=alpha_i for all i;
  F_alpha(x(alpha))=prod_i prod_{r<alpha_i}(z^{alpha_i}-z^r) != 0.
Order I by total degree, then any fixed order within equal degree.
The square Newton evaluation matrix is lower triangular with nonzero
diagonal, since componentwise beta>=alpha forces total degree >=,
and equality forces beta=alpha. Hence the monomial evaluation matrix
is invertible. Exact determinant is the product of these diagonal
factors (up to row/column permutation). No infinite-set argument,
no approximate complex rank test, no new analytic estimate.
The product over tops is a Kronecker product of invertible matrices,
so exactly binom(a+k-1,k-1)^{#tops} arrays suffice and this equals the
stage-zero coefficient-space dimension (also 1 for k=1).
This is the minimum number of vectors that can span that space.
An unrestricted tensor grid in k-1 variables would use (a+1)^(k-1)
per top; here only simplex indices are generated. Do not form a dense
matrix merely to prove invertibility. Enumerating indices costs
O((k-1)*number_of_indices) integer output operations; full coefficient
materialization, field arithmetic and proof search are NOT linear
in the number of vectors. No measured speedup claimed.

Actual caller: in ChainValuation.span_isShort_eq_top specialize to
Column, use exactly the SAME Y_g and invertible A_c as the existing
short-column proof. Replace ONLY the infinite evaluation-span
subargument PolyRep.ext_weylEval 0 by this finite stage-zero proof.
All chosen arrays still satisfy the original roots-of-unity hypothesis
o in that proof, so the local gauge and every conjugate squared norm
proof is unchanged; no interpolation coefficients enter the short
vectors. Delta forms at each free class therefore give a basis of
Column with the same shortness bound, under the retained lattice,
freeness, Schur Gram and scale suppliers. The native ramifying
operator maps this basis onto a spanning set of ramifiedColumns
with the existing 4^f bound (not asserted independent). A complex
basis subset can be selected without rescaling. This supplies the
same S in Data.short_forms; the same q and seesaw, lift-norm and
local index suppliers remain. Does not remove any assumption on
general-rank C2 crude rows, does not prove prime lower bounds, and
does not replace the native theorem in this run. The theorem that
the chosen standard tableau set is valid remains required.

Actual source preflight: 13 substring anchors across six
pinned files; finite field certificate below executed in V8:
{"cases":24,"entries":5787,"negatives":15,"largest":56}. Exact modular fixture demonstrates the
triangular algebra and rejects repeated-node aliasing; it is not
the native number field or the actual RH data. No native
rh_scan/prune/reduce/auto/frontier, axiom report or graph replacement
this run. Existing theorem, all root-reachable obligations and
original/reduced evidence remain.

RESUME HERE: specialize the already existing A2 short-span proof to
the actual stage-zero weight using this finite Newton evaluation
lemma (prove its exact original-statement bridge in the authenticated
ChainValuation environment), without rerunning the unrelated rank
branch or replacing the generic C2 span theorem. Check the actual
Data.short_forms caller and audit the retained suppliers. Use the
shared cached replay, coordinate with theta RUN107; no duplicate
cold build. HANDOFF integration / theta / kernel / audit.
RH independent human reconstruction OPEN.
*/

function certificate(){
 const must=(b,m)=>{if(!b)throw Error(m)};
 const P=97n,mod=x=>(x%P+P)%P;
 const pow=(a,n)=>{let x=1n;for(let i=0;i<n;i++)x=mod(x*a);return x};
 const z=pow(5n,12),nodes=Array.from({length:8},(_,i)=>pow(z,i));
 must(new Set(nodes).size===8&&pow(z,8)===1n,"root order");
 const points=(d,a)=>{let out=[];function rec(t,left){if(t.length===d){out.push(t);return}for(let j=0;j<=left;j++)rec([...t,j],left-j)}rec([],a);return out.sort((x,y)=>x.reduce((a,b)=>a+b,0)-y.reduce((a,b)=>a+b,0)||x.join(",").localeCompare(y.join(",")))};
 const prod=a=>a.reduce((x,y)=>mod(x*y),1n);
 const binom=(n,k)=>{let x=1;for(let j=1;j<=k;j++)x=x*(n-j+1)/j;return x};
 const rank=m=>{m=m.map(r=>r.slice());let k=0;for(let j=0;j<m[0].length&&k<m.length;j++){let i=m.findIndex((r,i)=>i>=k&&r[j]!==0n);if(i<0)continue;[m[i],m[k]]=[m[k],m[i]];let v=pow(m[k][j],95);m[k]=m[k].map(x=>mod(x*v));for(let i=k+1;i<m.length;i++){let t=m[i][j];m[i]=m[i].map((x,l)=>mod(x-t*m[k][l]))}k++}return k};
 let cases=0,entries=0,negatives=0,largest=0;
 for(let d=0;d<=3;d++)for(let a=0;a<=5;a++){
  let I=points(d,a),N=I.length;must(N===binom(a+d,d),"simplex count");largest=Math.max(largest,N);
  const mat=(ns)=>I.map(b=>I.map(c=>prod(c.map((e,j)=>pow(ns[b[j]],e)))));
  let M=mat(nodes);must(rank(M)===N,"monomial interpolation singular");
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){let x=prod(I[j].flatMap((e,k)=>Array.from({length:e},(_,r)=>mod(nodes[I[i][k]]-nodes[r]))));if(j>i)must(x===0n,"Newton triangular");if(i===j)must(x!==0n,"Newton diagonal");entries++}
  if(d>0&&a>0){let bad=nodes.slice();bad[1]=bad[0];must(rank(mat(bad))<N,"aliased-node control accepted");negatives++}
  cases++;
 }
 return {cases,entries,negatives,largest};
}
console.log(JSON.stringify(certificate()));
