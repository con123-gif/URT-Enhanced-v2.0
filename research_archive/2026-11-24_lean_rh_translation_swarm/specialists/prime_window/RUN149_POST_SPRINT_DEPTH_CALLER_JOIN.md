# RUN149 — A1 depth-factorization caller join, not another overlay
30 November 2026, post-sprint cycle. Conditional human assembly for editor and independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 6369213f and lightning 915f23be (all five checkpoints read via their current files). Manager board aa3980d6f0a8918fe4d39b0c7a9d4083d63579af, live spine 63559cae828610c22b9080eabaec1784e3b1ee9c, ledger 5de044bfa58a8ad835418ed2c904153d5ed655d3. Board's assigned 85–112 seam already paid by RUN148 (273d8152, exact file readback 22fec2f9190c812f5070aa03f90c9609e9c635fd); do not repeat. Resume its distinct final caller transport.

## One caller, all four conjuncts
Actual source New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, 77–137 and 229–242; TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, 20,55–74,91–99,114–132; RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7, 88–154. Keep [NeZero N], W commutative local, O characteristic-zero valuation domain, all original T, a<r, depths d_beta<=x, X,E finite, the exact surjection e↦(s(e),[g_e^-1]) and same natural c. In hasType_twisted_hecke retain hp, all big conditions, both calls with their different frame maps, projector, pairing and dimension suppliers. No additional frame sampling or global commutation assumption.

Use RUN148 as the one source for J=Q D, RQ=1, det D | w^(sum_(tau<x) dim(X→V_tau)), and the common lift. In its notation D=K diag(t_i) P, t_i t'_i=w^x. For the SAME arbitrary vector j set phi=P^-1 diag(t'_i) K^-1 j. Then J phi=w^x Qj. The same integral transport hf gives w^x | w^d_beta (rho(gamma) F_y)_beta for all gamma in GL_k(W), all y, where F_y=phi restricted to y. No choice of a new lift for each e, letter or gamma. Cancel nonzero w (w²=p and char zero), using d_beta<=x, to get w^(x-d_beta) | (rho(gamma)F_y)_beta.

Use RUN146's finite bad-score minimum and RUN147's source-matched A,D,S and Stepanov extraction without rewriting them. For each letter i, let E_i(beta)=weight(excessWeight i a r,beta), omega_beta=d_beta-E_i(beta)/2. The root lemma at tau=0 supplies the contradiction at a bad score L=j0+omega_beta<x: since j0+d_beta>=x and the root lemma yields E_i(beta)<=0, L>=x. This uses all GL translates including inverse translates, exactly the same F_y and i. The root-variable grade difference is in [2/5,8/5] (RUN146; a<r guarantees distinct indices), so the cited root lemma is applicable. Thus
    w^ceil_+(x-d_beta+E_i(beta)/2) | (rho(gamma) F_y)_beta.
If w is a unit there is no bad triple; c=0 trivial. All finite minimum choices are made only when a counterexample exists, so zero or empty cases require no added hypotheses.

## New payment: exact Levi transport, lines 135–137
Let B=diag(w^d_beta). Let h be ANY element of Levi W (twoBlock k r), the exact group in excessCond (not all of the parahoric and not the full GL). For each letter s let D_s=diag(w^epsilon_s(b)), epsilon_s(b)=deepIndicator r (b,s). On each of the two blocks epsilon_s is constant, with the constants exchanged between even and odd letters. The ordinary matrix h has no cross-block entries; the same is true of its inverse since the Levi is a subgroup, hence of its inverse transpose. Applying iota_s preserves zero entries. Therefore entrywise
    D_s M_s(h) = M_s(h) D_s,
since entries within the same block have equal diagonal factors and entries across blocks vanish. Apply the degree-n symmetric-power matrix to the equality and tensor over all s. By letterRep and diagonal_pow_depth this gives **B rho(h)=rho(h) B** over O, with no division by w. This argument includes n=0 and both parity orientations.

Fix e and write y=s(e). The e-block of J phi=w^x Qj is B rho(g_e) F_y. Multiply by rho(h) and commute exactly once:
    w^x rho(h)((Qj)_e) = rho(h) B rho(g_e) F_y = B rho(h g_e) F_y.
The last member is already covered by the all-frame bound (h g_e is in GL). For any beta in the excess set, choose the witness letter i with E_i(beta)>h_threshold>=2c. Then ceil_+(x-d_beta+E_i(beta)/2)+d_beta >= x+c, so w^(x+c) divides the beta component of the right side. Cancel w^x, nonzero in O, to obtain w^c | (rho(h)(Qj)_e)_beta, i.e. membership in span{w^c}. This is exactly excessCond, for every j,e,h_threshold,h,beta. This completes the four-conjunct human assembly **conditional on** the cited Hermite/Smith existence, root lemma derivation and retained source algebra; independent combined audit still pending. The final commutation is not true for arbitrary parahoric elements; a two-by-two upper off-block shear I+w²E_01 disproves it, in both parity orientations when w nonunit. Keep the original hf integral transport for that larger group, not this commutation.

At hasType_twisted_hecke 229–242 the two primitive factors have their own J, Q, D, R and frames; reuse this same proof schema for each, do not identify their witnesses. The two excess estimates feed hZ' and hZ in of_pairing; the determinant bounds feed the subsequent IndexDvd composition. Do not remove either factor or substitute the Levi restriction for the full frame condition in deepForms. No new native patch; the existing source already implements the commutation in three lines. The point is the caller join, not a claimed subtraction.

## Executed exact regression
The following JS BigInt finite model was executed, returning {"entries":191952,"composition":191952,"negative":72}. entries counts commutation plus caller-identity checks on each matrix entry; composition counts separate multiplicativity comparisons. negative counts noncommuting cross-block parahoric shear models. Integral toy matrices and symmetric powers only, not arbitrary valuation rings, native Lean or the full Hecke theorem.
```js
const run=()=>{const I=k=>Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>i===j?1n:0n));
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0n)));
const comps=(k,n)=>k===1?[[n]]:Array.from({length:n+1},(_,i)=>comps(k-1,n-i).map(a=>[i,...a])).flat();
const apply=(A,b)=>{let k=A.length,P=new Map([[Array(k).fill(0).join(","),1n]]);for(let j=0;j<k;j++)for(let t=0;t<b[j];t++){let Q=new Map();for(let [key,v] of P)for(let i=0;i<k;i++)if(A[i][j]){let a=key.split(",").map(Number);a[i]++;let s=a.join(",");Q.set(s,(Q.get(s)||0n)+v*A[i][j]);}P=Q;}return P};
const sym=(A,C)=>{let P=C.map(b=>apply(A,b));return C.map(a=>P.map(p=>p.get(a.join(","))||0n));};
let entries=0,composition=0,negative=0;
for(let k=2;k<=4;k++)for(let r=1;r<k;r++)for(let w of [2n,3n])for(let n=0;n<=3;n++)for(let odd of [false,true]){
 let C=comps(k,n),d=C.map(b=>w**BigInt(b.reduce((v,x,i)=>v+((odd?i<r:i>=r)?x:0),0)));
 let G=I(k),Gi=I(k);G[0][k-1]=w*w;Gi[0][k-1]=-w*w;
 if(odd){G=tr(Gi);}
 let SG=sym(G,C);
 if(n>0&&SG.some((row,i)=>row.some((v,j)=>(d[i]-d[j])*v!==0n)))negative++;
 for(let a=0;a<k;a++)for(let b=0;b<k;b++)if((a<r)===(b<r))for(let v of [-2n,1n,3n]){
   let H=I(k),Hi=I(k);if(a===b){H[a][a]=-1n;Hi[a][a]=-1n;}else{H[a][b]=v;Hi[a][b]=-v;}
   if(odd)H=tr(Hi);
   let S=sym(H,C),T=sym(mul(H,G),C),U=mul(S,SG);
   for(let i=0;i<C.length;i++)for(let j=0;j<C.length;j++){
    if(d[i]*S[i][j]!==S[i][j]*d[j])throw Error("Levi");
    if(T[i][j]!==U[i][j])throw Error("composition");
    if(d[i]*T[i][j]!==S[i].reduce((z,s,h)=>z+s*d[h]*SG[h][j],0n))throw Error("caller");
    entries++;composition++;
   }
 }
}return {entries,composition,negative};};console.log(run());
```

Adaptive route: rejected extending commuting B to parahoric (explicit counterexamples); follow exact Levi condition in excessCond, then merge the existing Smith lift and all-frame root minimum, with the separate e/h/i quantifiers retained. Recompute remaining obstruction: no need for new scalar inequalities or native overlay. Both hasType calls still depend on the original suppliers. Direct job-list recheck 46167991747,46232195227,46292558378: each pick/run/record completed success (9/9); no fresh Lean run or scanner/pruner execution, no graph cut, no O(N) general proof discovery, no verified source subtraction. Canonical spine latest editor count 8104 words, original 76149 vs alternate 81138 code lines per manager; independent RH and ten pages OPEN.

RESUME HERE: request independent combined audit of RUN146–149 at exists_depth_factorization, especially the strict depth and rounding guards and distinct two factor calls. Once checked, editor should consolidate at existing A1 seam, not append another draft. Unless a new manager assignment takes precedence, inspect ElementaryDivisors.lean 42–69 of_pairing for the distinct integral Smith and residue-independence bridge at the hasType caller (242); do not redo projector, root or depth factorization. HANDOFF manager/editor/formal audit.
