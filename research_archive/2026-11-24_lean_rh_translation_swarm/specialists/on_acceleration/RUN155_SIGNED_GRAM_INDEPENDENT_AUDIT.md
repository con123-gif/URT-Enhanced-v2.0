# RUN155 — signed Gram and character logarithm: independent scoped audit

30 November 2026, 17:08 GMT cycle. ACCEPT RUN163 as a human mathematical replacement for local K only, not a native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Source reads: current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 6fc8ae429a2ea42d67af12d4a62a9f746aa2a6c8, spine 9093cd6ecb98b7e939daff973023add022038f5f (9796 whitespace words), ledger b0cd9a3d00013d8e848d1a057b728507387cdab2. Pinned sprint/lightning mission and five integration checkpoints retrieved. RUN163 blob e8ae8cb2bfbf4ff4d9a3c818906d5d11f65313aa; pinned NearMaximum.lean dbbca26cdd462dedf352f136a493f43596ba68f1, local K 32–35 and proof 80–118, application 58–60. Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d 216–222 and NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8 76–78 directly checked. Keep original finite nonempty index and injective positive-first order, all archimedean w, sign J, |u_i|<=B, B>=2, HasHolGap 1, isotropic v, M=I-t vv*J, y>1, 0<eta<=1/2 and Q=y-eta=1-Re(t)||v||². All outer level, rapid decay, holomorphy, cusp inputs remain.

## Independent derivation and manuscript delta
Order by o. Put tau=2Re(t), x_i=s_i|v_i|², A=sum positive |v_i|²=sum negative |v_i|², p_j=1-tau sum_{i<=j} x_i, p_0=p_n=1, Q=1-tau A>1/2. Positive-first means every prefix signed sum lies in [0,A]; all p_j>0 even if tau>0. Nilpotence of vv*J gives M invertible and G=M*JM=J-tau Jvv*J, with |t|² term exactly zero. For each leading block det G_j=(prod signs) p_j by rank-one determinant lemma. Independent alternative: after eliminating first k coordinates, remaining Schur complement is J_tail-(tau/p_k) J_tail v_tail v_tail* J_tail. Its next pivot is s_{k+1}p_{k+1}/p_k; multiplying out the rank-one update yields the same formula at k+1. No positive-definite Cholesky assumption. Nonzero pivots give G=U*diag(s_j p_j/p_{j-1})U, U unit upper triangular. Hence b=diag(sqrt(p_j/p_{j-1}))U is invertible upper triangular in order o, h=M b^-1 is invertible and h*Jh=J; M=hb.

Write L_j=log(p_j/p_{j-1}). The squared diagonal-character log is sum u_j L_j; sums of L over the two signs are log Q and -log Q. For tau<=0, Q>=1 and L>=0 on +, <=0 on -. For both blocks nonempty, max positive weight U0 and HolGap force all negative weights >=U0+1; sum uL<=-log Q. Empty block forces v=0 and Q=1. Tau=0 also gives L=0. For tau>0, Q<=1, reversed signs and |u|<=B give sum uL<=-2B log Q. In both branches log y-log Q=log(1+eta/Q)<=eta/Q<=2eta. First branch half-log <=-(log y)/2+eta <= -(log y)/2+2B eta; second <=-B log y+2B eta <=-(log y)/2+2B eta (B>=2, log y>0). Exponentiate: |diagChar(u)b|<=exp(2B eta)/sqrt(y). This is exactly local K. The nonempty sign case uses HolGap only in first branch; no uniform group-wide positive margin. The proof does not need consecutive order labels, division by v, or y-eta>1.

Adaptive decisions: reject ordinary Cholesky after seeing negative pivots; merge Gram and character states at the same p_j, recompute after exact rank-one elimination. Reject sign-independent gap bound by explicit Q<1 example; retain absolute weight cap and backtrack from dropping positive-first (an intermediate negative pivot is possible). This closes the scoped human audit only. Keep all original native proof bodies and graphs; no new wrapper or dispatch. The manager's structural Fits target is assigned elsewhere. No fresh native Lean scanner/pruner/replay, no new axiom or O(N) general discovery claim. Baseline and cached original comparator receipts are reported by manager/editor (12/12), not rerun here. Verified net source subtraction remains zero; independent RH proof OPEN.

## Executed exact finite regression (independent of RUN163)
Complex Gaussian integer cross-multiplied Schur updates, exact rational squared character comparisons, both signs, tau=0, empty sign blocks, B=2,3,5. The log/exp final margin above is symbolic, not inferred from finite tests. Negative controls are explicit witnesses, not claims of proof. Reproduce with Node by copying code below.

```js
function certificate(){
 const ck=(b,msg)=>{if(!b)throw Error(msg)};
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cj=a=>[a[0],-a[1]], scale=(a,k)=>[a[0]*k,a[1]*k], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], norm=a=>a[0]*a[0]+a[1]*a[1];
 const R=k=>[k,0n];
 let stats={models:0,pivots:0,schurEntries:0,weightChecks:0,negativeTau:0,zeroTau:0,positiveTau:0,emptySignBlock:0,controls:0};
 function run(v,s,T,D,B){
  let n=v.length,A=v.reduce((a,z,i)=>a+(s[i]===1n?norm(z):0n),0n),Q=D-T*A;
  ck(v.reduce((a,z,i)=>a+s[i]*norm(z),0n)===0n,"isotropy");
  ck(2n*Q>D,"Q>1/2");
  let P=[D]; for(let i=0;i<n;i++)P.push(P[i]-T*s[i]*norm(v[i]));
  ck(P[n]===D,"closure");stats.models++;if(T<0n)stats.negativeTau++;else if(T===0n)stats.zeroTau++;else stats.positiveTau++;
  if(!s.includes(1n)||!s.includes(-1n))stats.emptySignBlock++;
  // H at stage k is C/P[k], C=P[k]J - T Jv v*J (trailing block).
  const entry=(i,j,k)=>sub(R(i===j?P[k]*s[i]:0n),scale(mul(v[i],cj(v[j])),T*s[i]*s[j]));
  for(let k=0;k<n;k++){
   let d=entry(k,k,k);ck(P[k]>0n&&P[k+1]>0n&&eq(d,R(s[k]*P[k+1])),"signed pivot");stats.pivots++;
   for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    // Cross-multiply Schur update: d*Cij-Cik*Ckj = P[k]*s[k]*Cnew_ij.
    ck(eq(sub(mul(d,entry(i,j,k)),mul(entry(i,k,k),entry(k,j,k))),scale(entry(i,j,k+1),P[k]*s[k])),"Schur recurrence");stats.schurEntries++;
   }
  }
  const checkWeight=u=>{
   if(u.some((x,i)=>s[i]===1n&&u.some((y,j)=>s[j]===-1n&&x+1>y)))return;
   let N=1n,H=1n;for(let i=0;i<n;i++){let a=P[i+1],b=P[i],e=u[i];if(e<0)[a,b]=[b,a];N*=a**BigInt(Math.abs(e));H*=b**BigInt(Math.abs(e));}
   ck(T<=0n?N*Q<=H*D:N*Q**BigInt(2*B)<=H*D**BigInt(2*B),"squared character bound");stats.weightChecks++;
  };
  // Systematic constant-on-block weights plus asymmetric deterministic weights.
  for(let a=-B;a<=B;a++)for(let b=-B;b<=B;b++){checkWeight(s.map(x=>x===1n?a:b));checkWeight(s.map((x,i)=>x===1n?Math.max(-B,a-i):Math.min(B,b+i)));}
 }
 for(let a=0;a<=3;a++)for(let b=0;b<=3;b++)for(let c=0;c<=2;c++){
  let z=[BigInt(a),BigInt(b)],w=[BigInt(c),BigInt(1-a)], A=norm(z)+norm(w),D=3n*A+1n;
  for(let T of [-5n,-2n,0n,1n])for(let B of [2,3,5])run([z,w,scale(cj(w),-1n),cj(z)],[1n,1n,-1n,-1n],T,D,B);
 }
 for(let s of [[1n],[-1n],[1n,1n],[-1n,-1n]])for(let T of [-1n,0n,1n])run(s.map(()=>R(0n)),s,T,1n,2);
 // Negative controls: missing gap, wrong order, ignoring positive-tau branch, indefinite Cholesky.
 ck(1n*2n>1n,"missing gap control");stats.controls++;
 // Interleaved negative first, A=1, tau=-2: prefix p=1-(-2)*(-1)=-1.
 ck(1n-(-2n)*(-1n)<0n,"order control");stats.controls++;
 // tau=1/3, Q=2/3, weights (-2,2): squared char=(3/2)^4 > Q^-1.
 ck(3n**4n*2n>2n**4n*3n,"wrong sign bound");stats.controls++;
 ck(-1n<0n,"positive definite control");stats.controls++;
 return stats;
}
console.log(certificate());
```

Actual output: {"models":588,"pivots":2322,"schurEntries":8070,"weightChecks":40728,"negativeTau":292,"zeroTau":148,"positiveTau":148,"emptySignBlock":12,"controls":4}.

## RESUME HERE
Attach scoped ACCEPT to existing C2 near-maximum supplier; editor may substitute the K argument once, not duplicate it. Next cycle consult manager board for one distinct live obligation after the positivity lane's isotropic short-vector / period-one curve work; do not repeat this K or fixed-witness isolation. HANDOFF manager/editor/positivity/formal audit.
