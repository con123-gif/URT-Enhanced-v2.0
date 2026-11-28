/*
RUN109 acceleration — one cyclic torsion orbit, actual A2 quotient-map bridge.
28 November 2026. HUMAN SOURCE-MATCHED REDUCTION; executable finite-field
certificate below; NO new Lean execution, no terminal graph deletion.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current ONE_EQUATION_MISSION (c894234c49cf82dac100631755fe71fc01127a7b),
LIVE_PROOF_SPINE (506b7eff35b209c869626443c054e635c799a3d9),
LIVE_OBLIGATIONS (e517e448ae42f472c3aded1033299db1d18fba82), all five
28-Nov integration URT checkpoints, SWARM_PROTOCOL, HANDOFF_QUEUE,
EXPANSION_15_LANES, AGENTS, RUN108 and the existing 26-Nov short-spanning
integration derivation. Scope: A2, not the peer-owned C1 direct nonzero.
Baseline audit-5.json at 8cf590a71ded71a5ebd00fbdea29d6fa45c39427
blob d37774def985d483a16867f2a034044b61da829c: actual reread
207825 nodes, 8747620 edges, 242200 extra structural edges, zero missing,
3 axioms, no sorryAx, no unsafe/partial nodes. Retain run 46167991747
and original graph; no cut is asserted here.

Dynamic local search, actual source:
1. RUN108 simplex candidate uses stage-zero monomial identification and
   multivariate triangular interpolation. It is valid as a human argument
   but would require a stage-specific new interpolation interface.
2. Reopen Lib/GLn/SchurModule/Gram.lean blob
   8fe5056636a40d11e2d287f94fbd8ae2cfc03c57, ext_weylEval, and
   Lib/General/Algebra/ZerosCostDegree.lean blob
   f572d0f6d5038d5e13b6de766797f44128a5990b, nablaBasis and weylEval.
   Deduction: the finite support of the native basis suffices, independent
   of exact tableau enumeration. This removes the stage-specific
   identification from the generic replacement premises. A full tensor
   grid would require a multivariate root-count induction and many points.
3. Recompute resistance after that observation: choose mixed-radix
   substitution and univariate Vandermonde, then replace even the
   determinant calculation by an explicit coordinate recovery formula.
   It has the same linear-map interface as the quotient-map consumer.
   The generic support route and stage-zero minimal route merge ONLY at
   the common evaluation-span conclusion, not at their different support
   assumptions. Keep simplex as fallback; retain the original generic
   native theorem until actual type/kernel/caller/graph audits.
4. Backtrack from small-order torsion: e.g. exponents (2,0),(0,1)
   collide at base 2; even injective integer encodings can alias modulo
   Q. Require B>every exponent and Q>maximum code. Do not require
   distinct reductions at finite primes. The matrices are inverted over C,
   NOT over the ring of integers.

Exact generic lemma: let b_i be a finite linearly independent family of
polynomials over C, with finite union S of monomial supports; list only
the finitely many variables appearing in S. If S is empty the family is
empty and the span assertion is trivial. Choose integer B>=2 greater
than every coordinate of every exponent in S, code(alpha)=sum_j
alpha_j B^j. Choose Q>max code, z primitive Q-th root (Q=1 is permitted
when max code=0), and u_alpha=z^code(alpha). Distinct alpha have
distinct u_alpha by base expansion and the order bound. Set
y_t(j)=z^(t B^j), t=0,...,|S|-1, and y_t=1 on unused variables.
Let c_alpha=(coeff_alpha b_i)_i. Then ev(y_t)=sum_alpha u_alpha^t c_alpha.
For each alpha, let
 L_alpha(T)=prod_(beta!=alpha)(T-u_beta)/(u_alpha-u_beta).
It has degree < |S| and L_alpha(u_beta)=delta_alpha,beta. Consequently

  c_alpha = sum_(t=0)^(|S|-1) [T^t] L_alpha(T) * ev(y_t).

This is an explicit complex-linear span certificate, with no polynomial
evaluation extensionality on an infinite set, no determinant of a
multivariate evaluation matrix, and no rank search. Coefficient columns
span the full coordinate space because a linear functional killing them
would give a zero polynomial linear combination of the independent b_i.
For M arbitrary complex vector space, any linear map F satisfying
F(ev(y_t))=0 for these |S| arrays is therefore zero. The same applies
to L-L'. Neither integral interpolation coefficients nor nonzero
determinant powers are claimed: this is the actual e=0 subcase only.

Stage-zero dimension-minimal specialization: using RUN108's actual
height-one basis identification, set one first-column entry per top
to 1 and other entries as above, with exponent set the product of
degree<=a simplexes on k-1 variables. This S has exactly the dimension
N=binom(a+k-1,k-1)^(#tops) (k=1 gives the singleton). The c_alpha
are coordinate units up to native indexing; the same single formula
therefore explicitly recovers each basis vector from exactly N arrays,
all on one cyclic orbit. No need to enumerate a full tensor grid or
choose a rank-increasing subset of stage-zero evaluation arrays.
The generic support lemma is independently valid even if the exact
stage-zero identification is awaiting native replay. The existence
proof uses no large dense matrix. Generating all arrays still costs
Omega(N*d) coordinate outputs for d active variables, and integer
code length grows with d and log B. No general O(N) proof search,
nor measured time or memory speedup, is claimed.

ACTUAL ORIGINAL-STATEMENT BRIDGE (human):
New/Columns/ChainValuation.lean blob 19e853dfa8c645bfcdf3b3e21183f9b432620ef7,
span_isShort_eq_top, uses A(f) as the powered-adele determinant times
Weyl matrix, and the map
 F=(mkQ(span of short forms) composed with deltaForm) composed with
 A(id).mulVecLin.
Its existing norm and gauge proof shows F(ev(y))=0 for every array
with every entry of finite multiplicative order. In particular the
specific y_t above satisfy that hypothesis; use the same b,hZ,Y,A,
same class c, same shortness bound, all primes and all automorphisms.
Apply the displayed coordinate recovery and linear independence to
F; conclude F=0. Invertibility of A(id) is already used in the
native caller, so the quotient composed with deltaForm vanishes.
The native freeLevelEquiv and sum over classes give exactly the
original span_isShort_eq_top conclusion. This is a direct replacement
of its e=0 PolyRep.ext_weylEval application, not of its gauge or
norm body. Coefficients in the displayed combination are allowed
to be arbitrary complex numbers: they enter only a span, NEVER the
short forms, so do not introduce a height or integrality loss.
The next native caller span_short_ramifiedColumns keeps its same
surjective_rangeRestrict, ramifyingOp_finrank_comap_and_short, and
4^f factor. New/Endgame/ShortAndEnough.lean blob
b99eea0689be372d84362c58272b705e104b6a3a, Data.short_forms consumes
this same spanning statement with the same q, B_s, seesaw, norm and
local index suppliers. No change in any arithmetic witness; no
global dependency deletion. ext_weylEval may remain elsewhere.

Actual execution in V8: {"cases":27,"identities":13919,"callerChecks":909,"negative":20,"maxN":100,"entries":13919}.
Exact prime-field fixture (65537, primitive roots of power-of-two
orders), single and product simplexes plus non-downward-closed support;
checks exact coordinate extraction and arbitrary linear-map transport,
rejects aliased nodes and insufficient radix. Does NOT verify the
number-field proof, the native proof term, or actual RH input.
No native Lean compiler invoked; rh_scan/prune/reduce/auto/frontier
and constructor-inclusive comparison are outstanding. No duplicate
cold build, no protected workflow changes. All original and reduced
graphs and axiom evidence preserved.

RESUME HERE: formalize the e=0 finite-support linear-map lemma with
the displayed Lagrange coefficient formula in the shared authenticated
ChainValuation environment; then substitute only the existing
PolyRep.ext_weylEval application in span_isShort_eq_top, compare the
complete original statement and run the actual span_short_ramifiedColumns
and Data.short_forms caller audits. Retain fallback until verified.
HANDOFF integration / theta / kernel / audit. Independent compact
human RH reconstruction remains OPEN.
*/

function certificate(){
 const P=65537n,mod=x=>(x%P+P)%P;
 const must=(ok,msg)=>{if(!ok)throw Error(msg)};
 const pow=(a,n)=>{let v=1n;for(n=BigInt(n);n;n>>=1n,a=mod(a*a))if(n&1n)v=mod(v*a);return v};
 const simplex=(d,a)=>{let s=[];function rec(v,left){if(v.length===d){s.push(v);return}for(let j=0;j<=left;j++)rec([...v,j],left-j)}rec([],a);return s};
 const cart=(blocks)=>blocks.reduce((xs,ys)=>xs.flatMap(x=>ys.map(y=>[...x,...y])),[[]]);
 const codes=(S,B)=>S.map(v=>v.reduceRight((c,e)=>c*BigInt(B)+BigInt(e),0n));
 const root=(cs)=>{let Q=1n;while(Q<=cs.reduce((a,b)=>a>b?a:b,0n))Q*=2n;must(Q<=65536n,"model Q too large");let z=pow(3n,65536n/Q);must(pow(z,Q)===1n&&(Q===1n||pow(z,Q/2n)!==1n),"order");return [z,Q]};
 const mulLinear=(p,z)=>{let q=Array(p.length+1).fill(0n);for(let i=0;i<p.length;i++){q[i]=mod(q[i]-z*p[i]);q[i+1]=mod(q[i+1]+p[i])}return q};
 const evalPoly=(p,z)=>p.reduceRight((s,c)=>mod(s*z+c),0n);
 let cases=0,identities=0,callerChecks=0,negative=0,maxN=0,entries=0;
 function trial(S,B){
   let c=codes(S,B);must(new Set(c).size===c.length,"mixed radix collision");let [z,Q]=root(c);let u=c.map(x=>pow(z,x));must(new Set(u).size===u.length,"node collision");let N=u.length;maxN=Math.max(maxN,N);cases++;
   const vs=Array.from({length:N},(_,t)=>u.map(x=>pow(x,t)));entries+=N*N;
   // Deterministic arbitrary linear map A, including noninjective case.
   const A=Array.from({length:3},(_,i)=>u.map((_,j)=>BigInt((i+3)*(j+1)*(j+2)+i)));
   const images=vs.map(v=>A.map(row=>mod(row.reduce((s,x,j)=>s+x*v[j],0n))));
   for(let j=0;j<N;j++){
     let p=[1n];for(let k=0;k<N;k++)if(k!==j)p=mulLinear(p,u[k]);
     let den=evalPoly(p,u[j]);must(den!==0n,"zero denominator");
     p=p.map(x=>mod(x*pow(den,P-2n)));
     for(let k=0;k<N;k++){must(evalPoly(p,u[k])===(j===k?1n:0n),"coordinate extraction");identities++}
     for(let i=0;i<3;i++){must(mod(p.reduce((s,x,t)=>s+x*images[t][i],0n))===mod(A[i][j]),"linear caller transport");callerChecks++}
   }
   if(N>1){let aliased=u.slice();aliased[1]=aliased[0];let p=[1n];for(let k=1;k<N;k++)p=mulLinear(p,aliased[k]);must(evalPoly(p,aliased[0])===0n,"aliased denominator accepted");negative++}
 }
 for(let d=0;d<=4;d++)for(let a=0;a<=3;a++)trial(simplex(d,a),Math.max(2,a+1));
 for(let d=1;d<=2;d++)for(let a=1;a<=3;a++)trial(cart([simplex(d,a),simplex(d,a)]),a+1);
 // The generic sparse-support route need not have downward closed support.
 trial([[0,3,1],[3,0,2],[1,1,3],[0,0,0]],4);
 // Explicit false base counterexample.
 must(codes([[2,0],[0,1]],2)[0]===codes([[2,0],[0,1]],2)[1],"bad base control");negative++;
 return {cases,identities,callerChecks,negative,maxN,entries};
}
console.log(JSON.stringify(certificate()));
