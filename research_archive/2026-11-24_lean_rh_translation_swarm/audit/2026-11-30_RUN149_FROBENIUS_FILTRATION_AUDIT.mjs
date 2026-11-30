/*
RH AUDIT 30 November 2026 — RUN143 A1 signed Gauss filtration, manager 04:13 assignment.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Direct source blobs:
New/TwistedHecke/FrobeniusFactors.lean c6cb25c36279a298cf4de03a6b788786354e00f3 (58–83,88–96,102–138)
New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 (167–178)
New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 (25–34,53–82,108–109)
New/TwistedHecke/RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7 (36–68)
Lib/General/Algebra/ZerosCostDegree.lean f572d0f6d5038d5e13b6de766797f44128a5990b (247–252).
Audited specialists/prime_window/RUN143_SPRINT_FROBENIUS_COEFFICIENT_FILTRATION_DELTA.md.
Read current mission, pinned sprint directive, board, spine, ledger, SWARM_PROTOCOL,
AGENTS and five URT checkpoints. Frozen RUN109 46167991747 and RUN132 46292558378
job lists directly reread: pick/run/record completed success in each.

AGREE with scoped human coefficient filtration, clarifying strict threshold.
Let K=N*n*k*(ell+2)/(2 P^ell) <= 1/2. Same hypotheses as
pow_dvd_coeff_conj_frobOperator: a'=a+1, ell<=N, N>0, original commutative O,
local commutative W, prescribed twisting data, h and psi, same i,beta,gamma,nu
and unmarked block row/column balance. No domain or cancellation of w.
Choose epsilon with eps(E-L)=|E-L|.

Set u=1/(2P^ell), A_m(b)=eps I(b) P^m/(2q).
With j=s-d and v=[j-i]_N, alpha(s,d+1,b)-alpha(s,d,c)
equals P^d omega(j,b,c) except at v=0 where it equals
P^d omega(j,b,c)-P^d A_0(c). Extra term has absolute value <=u.
Entry bound valid even at d=ell=N. Positive root variable is deep:
exponent ell+1+[s-1-i-ell]_N; negative root variable shallow:
ell+[s-i-ell]_N. After division by P^ell this is exactly native excessWeight
including wrap to P^N. Both choices of initial parity allowed.

Modulo (p), iterated Frobenius and inverse conjugation imply
psi(s,d)_{bc}=X_(s-d,b,c)^{P^d}; coefficients of homogeneous error
are multiples of p=w^2. Every error monomial has omega-weight >=-1,
so grade >=1 meets same entry threshold as pure term.
All inequalities are subgroup inclusions, no valuation domain needed.
Product grades telescope; m=0 identity uses |alpha(s,0,b)|<=u.
For odd letters the TRANSPOSED adjugate's (b,c) entry deletes row b,
column c from original matrix; row-sum bound is
-alpha(s,m,b)-(k-1)(m+1)u. Length m depends on output row b and is
held fixed in cofactor. symPowMatrix n is coefficient beta of substitution
into monomial gamma (ZerosCostDegree 249–250); output row, not input
column, must drive bound. Multiplicativity and sum closure give grade
eps E/2-K. Balance leaves omega.nu=eps L/2, so coefficient belongs to
(w^{max(ceil(|E-L|/2-K),0)}).
This pays actual caller's w^c and preserves independent degree guard.

MANUSCRIPT DELTA: original strict test |E-L|>2c+1 implies w^(c+1).
Equality |E-L|=2c+1 is NOT an obstruction to requested w^c: grade >=c suffices.
More generally c>=1, same proof yields w^c whenever |E-L|/2-K>c-1,
in particular |E-L|>2c-1. At equality in this last relaxed bound,
estimate alone pays only c-1 when K=1/2. c=0 is trivial.
Scoped human premise weakening, NOT an accepted native patch or permission
to change projector threshold: other guards may need stronger gap.
At actual caller retain original 2c+1 and all three projector outputs.
Native conjugation transport at 44–56 separate assigned prime-window task.

Adaptive path: reject termwise expansion as general proof; use quotient
error once, recompute remaining obligations (cofactor row, endpoint wrap),
merge exact signed grades, propagate to existing coefficient caller.
Recompute slack using ceiling before weakening strict test.
No native dependency retired, no general O(N) discovery claim, no new CI.
Native scanner/pruner not executed here.
Finite polynomial model p=P=13,N=2,k=2,n=1,ell=1:
W=(Z/169)[t]/(t^2-2), O=W[w]/(w^2-13), iota0 identity, iota1 t->-t;
2 nonsquare mod 13, residue cardinal 169, scalar h so both embeddings agree.
Nonzero scalar coefficients have exact w-order 0 or 2 in O.
Both initial parities, two shears and a Levi diagonal, polynomial sparse
arithmetic modulo 169; balanced and unbalanced monomials tested.
Finite tests do not replace universal algebra. Executed JavaScript V8.
Output: {"endpoint":49536,"entry":732672,"wrap":732672,"operatorCoefficients":27032,"rowGrades":108128,"columnMutant":168,"balanced":11608,"weakerOnly":4288,"strictOriginal":0,"degree":54064,"boundary":30}
RESUME HERE: editor substitute exact coefficient grade at A1 existing
caller; keep original strict guard and remaining cone/intertwiner obligations.
Manager intake only; no native replay absent literal candidate.
Verdict AGREE scoped human derivation; PARTIAL A1 and RH reconstruction.
*/
function certificate(){
 const assert=(v,m)=>{if(!v)throw Error(m)}, mod=(x,N)=>(x%N+N)%N, abs=x=>x<0n?-x:x;
 let out={endpoint:0,entry:0,wrap:0,operatorCoefficients:0,rowGrades:0,columnMutant:0,balanced:0,weakerOnly:0,strictOriginal:0,degree:0,boundary:0};
 for(const P of [5n,7n,13n])for(const N of [2,4,6])for(let l=0;l<=N;l++)for(let i=0;i<N;i++)for(const phase of [0,1])for(let r=1;r<4;r++)for(const eps of [-1n,1n]){
  const D=2n*P**BigInt(l+N),u=P**BigInt(N),A=(m,b)=>eps*BigInt((b===r?1:0)-(b===r-1?1:0))*P**BigInt(m),alpha=(s,d,b)=>A(d+mod(s-d-i,N),b),omega=(j,b,c)=>j===i?A(N,b):A(mod(j-i,N),b)-A(mod(j-i,N),c);
  for(let s=0;s<N;s++)for(let b=0;b<4;b++){
   const even=(s+phase)%2===0,deep=even===(b>=r)?1:0,root=even?r:r-1,op=even?r-1:r;
   const ex=eps*P**BigInt(l)*((b===root?P**BigInt(1+mod(s-1-i-l,N)):0n)-(b===op?P**BigInt(mod(s-i-l,N)):0n));
   assert((even?1n:-1n)*alpha(s,l+deep,b)===ex,"endpoint");out.endpoint++;
   for(let d=0;d<=l;d++)for(let c=0;c<4;c++){
    const j=mod(s-d,N),z=P**BigInt(d)*omega(j,b,c),diff=alpha(s,d+1,b)-alpha(s,d,c);
    assert(diff-z===(j===i?(-1n)*P**BigInt(d)*A(0,c):0n),"wrap");out.wrap++;
    assert(diff-u<=z&&abs(z)<=D&&abs(omega(j,b,c))*P**BigInt(l)<=D,"entry");out.entry++;
   }
  }
 }
 const p=13,q=p*p,D=2*p*q,M=q;
 const norm=x=>((x%M)+M)%M,C=x=>new Map(norm(x)?[[0,norm(x)]]:[]),X=j=>new Map([[32**j,1]]);
 const add=(f,g)=>{let h=new Map(f);for(const [m,c] of g){let z=norm((h.get(m)||0)+c);if(z)h.set(m,z);else h.delete(m)}return h};
 const scale=(f,c)=>new Map([...f].map(([m,v])=>[m,norm(v*c)]).filter(x=>x[1]));
 const mul=(f,g)=>{let h=new Map();for(const [m,c] of f)for(const [n,d] of g){let z=norm((h.get(m+n)||0)+c*d);if(z)h.set(m+n,z);else h.delete(m+n)}return h};
 const pow=(f,n)=>{let z=C(1);for(let j=0;j<n;j++)z=mul(z,f);return z};
 const mat=f=>Array.from({length:2},(_,b)=>Array.from({length:2},(_,c)=>f(b,c))),mm=(A,B)=>mat((b,c)=>add(mul(A[b][0],B[0][c]),mul(A[b][1],B[1][c]))),idx=(j,b,c)=>j*4+b*2+c;
 const digits=m=>Array.from({length:8},(_,j)=>Math.floor(m/32**j)%32),order=c=>c%p===0?2:0,adjT=A=>[[A[1][1],scale(A[1][0],-1)],[scale(A[0][1],-1),A[0][0]]],asMat=A=>mat((b,c)=>C(A[b][c]));
 const roots=(s,b,phase,i)=>b===((s+phase)%2===0?1:0)?p**(1+mod(s-2-i,2)):(-1)*p**mod(s-i-1,2);
 for(const [h,hi] of [[[[1,1],[0,1]],[[1,-1],[0,1]]],[[[1,0],[2,1]],[[1,0],[-2,1]]],[[[2,0],[0,1]],[[85,0],[0,1]]]]){
  const generic=j=>mat((b,c)=>X(idx(j,b,c))),psi=(s,d)=>{let v=mm(mm(asMat(hi),generic(mod(s-d,2))),asMat(h));return mm(mm(asMat(h),mat((b,c)=>pow(v[b][c],p**d))),asMat(hi))};
  const factors=Array.from({length:2},(_,s)=>[psi(s,0),mm(psi(s,1),psi(s,0))]);
  for(const phase of [0,1]){
   const rows=Array.from({length:2},(_,s)=>mat((b,c)=>{const even=(s+phase)%2===0,A=factors[s][even===(b>=1)?1:0];return (even?A:adjT(A))[b][c]}));
   for(let beta=0;beta<4;beta++)for(let gamma=0;gamma<4;gamma++){
    const bb=[beta>>1,beta&1],gg=[gamma>>1,gamma&1],poly=mul(rows[0][bb[0]][gg[0]],rows[1][bb[1]][gg[1]]);
    for(const [m,v] of poly){
     const z=digits(m);out.operatorCoefficients++;
     for(let j=0;j<2;j++){assert(z.slice(j*4,j*4+4).reduce((s,x)=>s+x,0)<=12*p,"degree");out.degree++}
     for(let i=0;i<2;i++){
      const e=roots(0,bb[0],phase,i)+roots(1,bb[1],phase,i),eCol=roots(0,gg[0],phase,i)+roots(1,gg[1],phase,i),row=j=>-z[idx(j,0,0)]-z[idx(j,0,1)]+z[idx(j,1,0)]+z[idx(j,1,1)],col=j=>-z[idx(j,0,0)]-z[idx(j,1,0)]+z[idx(j,0,1)]+z[idx(j,1,1)];
      for(const eps of [-1,1]){
       const wt=eps*(q*row(i)+p*(row(1-i)-col(1-i)));
       assert(order(v)*D+wt>=eps*e*p-12*q,"row grade");out.rowGrades++;
       if(order(v)*D+wt<eps*eCol*p-12*q)out.columnMutant++;
      }
      if(row(1-i)===col(1-i)){
       out.balanced++;const gap=Math.abs(e-p*row(i));
       for(let c=1;c<=3;c++){
        if(gap>(2*c+1)*q){assert(order(v)>=c+1,"strict");out.strictOriginal++}
        if(gap>(2*c-1)*q){assert(order(v)>=c,"relaxed");if(gap<=(2*c+1)*q)out.weakerOnly++}
       }
      }
     }
    }
   }
  }
 }
 for(let c=1;c<=30;c++){assert(Math.max(0,Math.ceil(((2*c-1)-1)/2))===c-1,"boundary");out.boundary++}
 return out;
}
console.log(JSON.stringify(certificate()));
