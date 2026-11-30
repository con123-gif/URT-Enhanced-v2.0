/*
RUN148 — 30 November 2026, independent termwise projective Schur reindex audit.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Manager board 09:15 blob 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 6369213f644dce0fd862090490e048b4723ba17e;
URT 915f23bed902066111065dbdf0c5c3342d15fb52 and five linked checkpoints read.
Spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1, ledger f7054ddac31dbd2a37422135f112e13960862c8d.
Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Direct source read: grh-compact/src/Lib/Shimura/GoodReduction/ThetaOrthogonality.lean
blob 759f783ca424063e815a89a9626fed7be4eba028, 209–224,
IsAppellHumbert.sum_shift_mul_shift. ThetaDimension.lean 148–212
ed569261cc7a60fb2f0b0acc12f804a7201ee34e (span, positive dimension, square index).
Reuse prior character_boxes/2026-11-30_SPRINT_C2_THETA_ORTHOGONALITY_CALLER_DELTA.md
blob 4242e86630ecf39278f7d2850a7885347032f05b; no novelty claim for rank-one proof.
New independent test is TERM-BY-TERM conjugation under each quotient translation,
not just testing the final sum or repeating C1 bottom regression.

Exact general derivation: for full lattice L, positive Appell–Humbert datum,
A=dual lattice, H=theta space over C, h=dim H>0, h²=[A:L].
For arbitrary finite T, a_s in A, the original premise ha supplies a
permutation e_t with t+a_s-a_(e_t(s)) in L. No bijection T -> A/L
assumed and T may even be empty. Let U_a denote thetaShiftEnd.
Native composition and lattice multiplier laws give U_-a=U_a^-1 and
U_t U_(a_s)=lambda_(t,s) U_(a_(e_t(s))), lambda nonzero.
For P=f tensor ev_z, define Q_s=U_(a_s) P U_(-a_s).
Conjugation gives U_t Q_s U_-t=Q_(e_t(s)) exactly, since the two
factors lambda and lambda^-1 cancel; no separate phase estimate.
Sum and use the actual permutation, so Q=sum_s Q_s commutes with
all U_t. Frobenius span = End_C(H), hence Q=c I; each trace Q_s=f(z).
Therefore h Q=|T| f(z) I, and evaluation on g at w gives
h sum_s (U_-a_s g)(z)(U_a_s f)(w)=|T| f(z)g(w).
Use h from dimension, |T| from original index set, not [A:L] unless
the set is exactly that quotient. No division over valuation rings.

Adaptive route: reject replacing T by A/L (cardinality cost), reject
termwise equality of the individual shifts (nontrivial multiplier),
merge paired forward/inverse factors under identical P,z,H,a_s;
remaining resistance is the actual permutation and Frobenius span.
Both are supplied by original premises. Reuse original trace, propagate
the exact identity to the universal valuation-lattice proof. Do not
retire either orbit-lattice caller; RUN123 kernel gate blob
87155220498278d27bcee8536eb69e24f3aace6b records mask 51 and two live
VALUE consumers of exists_proportional_orbit_lattice. Not a fresh full
dependency scan. Do not weaken N unit, universal M, nonzero family or
c(a)c(-a) unit guards. Distinguish Frobenius span and local valuation
arithmetic from finite-model evidence. No new Lean proof, rh_prune/
rh_scan/rh_reduce/rh_auto/frontier execution, CI dispatch, root cut,
or net native source reduction. Existing 76149 vs 81138 inherited.
Direct RUN132 jobs 46292558378 141439225567,141439291679,141446926342
all completed/success; no fresh native replay. Spine 8415 whitespace
words at intake, independent proof still open. Linear dependency
traversal not general O(N) discovery.

Certificate below: exact F_241 models with primitive 2h root, symmetric
Weyl operators, quotient (Z/N)^2 for N multiple of h, nonconstant
nonzero representative scales, all h² translation classes. The
rescaling inverse is paired, not freely chosen. Wrong inverse and
direction controls intentionally restricted to h>2. No actual complex
theta construction or Lean verification inferred.
Executed output: {"models":18,"permutationChecks":462,"termwiseConjugations":89180,"traceChecks":2156,"scalarIdentityEntries":462,"negativePhase":6,"negativeInverse":5,"negativeDirection":15,"negativeMultiplicity":18,"negativeCardinality":12}
Reproduce: node RUN148_SCHUR_PROJECTIVE_REINDEX.mjs
RESUME HERE: reconcile kernel's distinct sum_shift_mul_shift incoming-role
projection with this termwise audit; assess only an actual positive-net
in-place original-statement patch if the URT lane supplies one.
HANDOFF manager, kernel, URT, integration, editor. No new manuscript.
*/
function run(){
 const P=241,mod=x=>((x%P)+P)%P, rem=(x,n)=>((x%n)+n)%n;
 const pow=(a,n)=>{let r=1;for(;n;n=Math.floor(n/2),a=mod(a*a))if(n%2)r=mod(r*a);return r;};
 const assert=(v,msg)=>{if(!v)throw Error(msg);};
 let c={models:0,permutationChecks:0,termwiseConjugations:0,traceChecks:0,scalarIdentityEntries:0,negativePhase:0,negativeInverse:0,negativeDirection:0,negativeMultiplicity:0,negativeCardinality:0};
 for(const h of [2,3,4,5,6,8]){
  const q=Array.from({length:P-1},(_,i)=>i+1).find(a=>pow(a,2*h)===1&&Array.from({length:2*h-1},(_,i)=>i+1).every(j=>pow(a,j)!==1));
  assert(q!==undefined,"primitive 2h root");
  const phase=e=>pow(q,rem(e,2*h));
  // U_(a,b)e_j=q^(ab+2bj)e_(j+a), so U_-a U_a=I.
  const act=(v,a,b,k=1)=>v.map((_,w)=>mod(k*phase(a*b+2*b*(w-a))*v[rem(w-a,h)]));
  const dual=(l,a,b,k=1)=>l.map((_,w)=>mod(pow(k,P-2)*phase(-a*b-2*b*(w-a))*l[rem(w-a,h)]));
  const conj=([v,l],a,b,k=1)=>[act(v,a,b,k),dual(l,a,b,k)];
  const mat=([v,l])=>v.flatMap(x=>l.map(y=>mod(x*y)));
  const equal=(a,b)=>a.every((x,i)=>x===b[i]);
  const f=Array.from({length:h},(_,i)=>mod(i*i+3*i+7)), l=Array.from({length:h},(_,i)=>mod(2*i*i+5*i+11));
  const state=[f,l], dot=mod(f.reduce((s,x,i)=>s+x*l[i],0));
  assert(equal(act(act(f,1,1),-1,-1),f),"symmetric inverse");
  assert(!equal(act(act(f,1,0),0,1),act(f,1,1)),"nontrivial multiplier undetected");c.negativePhase++;
  assert(!equal(mat([act(f,1,1),l.map((_,w)=>mod(phase(1+2*w)*l[rem(w+1,h)]))]),mat(conj(state,1,1))) || h===2,"positive inverse control");
  if(h>2)c.negativeInverse++;
  for(const N of [h,2*h,3*h]){
   const reps=Array.from({length:N*N},(_,i)=>[Math.floor(i/N),i%N,1+((17*i+13)%240)]);
   const terms=reps.map(([a,b,k])=>conj(state,a,b,k));
   const K=N*N,sum=Array(h*h).fill(0);
   for(const term of terms){const A=mat(term);assert(mod(A.reduce((s,x,i)=>s+(i%(h+1)===0?x:0),0))===dot,"trace invariant");c.traceChecks++;for(let i=0;i<A.length;i++)sum[i]=mod(sum[i]+A[i]);}
   for(let i=0;i<h*h;i++){assert(mod(h*sum[i])===(i%(h+1)===0?mod(K*dot):0),"actual cardinal");c.scalarIdentityEntries++;}
   for(let x=0;x<h;x++)for(let y=0;y<h;y++){
    const seen=new Set();
    for(let i=0;i<K;i++){
     const [a,b]=reps[i],j=rem(a+x,N)*N+rem(b+y,N);seen.add(j);
     assert(equal(mat(conj(terms[i],x,y,7)),mat(terms[j])),"termwise projective reindex");
     c.termwiseConjugations++;
    }
    assert(seen.size===K,"translation not bijective");c.permutationChecks++;
   }
   if(h>2){assert(!equal(mat(conj(terms[0],1,0)),mat(terms[(N-1)*N])),"wrong permutation direction");c.negativeDirection++;}
   const basis=Array.from({length:h},(_,i)=>Number(i===0)), S=[basis,basis];
   const omitted=Array(h*h).fill(0);
   for(const [a,b,k] of reps.slice(1)){const A=mat(conj(S,a,b,k));for(let i=0;i<A.length;i++)omitted[i]=mod(omitted[i]+A[i]);}
   assert(omitted[0]!==omitted[h+1],"nonuniform coverage not caught");c.negativeMultiplicity++;
   if(N!==h){assert(mod(K)!==mod(h*h),"wrong quotient cardinal undetected");c.negativeCardinality++;}
   c.models++;
  }
 }
 return c;
}
const actual=run();
const expected={"models":18,"permutationChecks":462,"termwiseConjugations":89180,"traceChecks":2156,"scalarIdentityEntries":462,"negativePhase":6,"negativeInverse":5,"negativeDirection":15,"negativeMultiplicity":18,"negativeCardinality":12};
if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error('receipt mismatch');
console.log(actual);
