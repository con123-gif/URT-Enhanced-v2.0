# RUN167 — independent audit of shared arbitrary-X line-fibre recurrence
30 November 2026. Manager board 0b859158c37c72c7456449451bf5b2553903a97f, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 8c6b56f7c2fe42810dc7a5764f7e2757ad9c6ab8 consulted; current spine and five URT checkpoints consulted. Review of character-box note f8ae5294e8e52ca78fc4ca98306364983c3367b4, not a novel theorem. Upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## AGREE: one human replacement, both interfaces
At Lib/Adelic/Adeles/IdeleHilbert90.lean a2136c7b9d7e7f4ab291bbab633e46958e71bb23:27–52, let V be the subspace W in the theorem, not necessarily the whole ambient space, n=dim V, q=|k|. Define w_X(A)=(-X)^dim(A) q^choose(dim(A),2). For n=0 the only A is zero, giving P_0(X)=1 (including X=0). Otherwise choose a line L in V. For B containing L put Y=B/L and d=dim Y. All A with A+L=B lie in B; either A=B or A is a complement to L. Fix B=L⊕C. Complements are graphs of exactly q^d maps C→L. Consequently
```
sum_(A+L=B) w_X(A)
 = (-X)^(d+1) q^(d(d+1)/2) + q^d (-X)^d q^(d(d-1)/2)
 = (1-X) w_(qX)(B/L).
```
Every quotient subspace occurs once. Hence P_n(X)=(1-X)P_(n-1)(qX)=prod_(i=0)^(n-1)(1-q^i X). Valid as a polynomial identity in Z[X], then evaluate in C, with no division by X or q-1. At X=0 only A=0 contributes (0^0=1). At X=1 every fibre vanishes individually over Z, not merely the whole sum or a reduction mod p. n=0 at the local cancellation receiver is impossible once the geometric W≠0 is supplied; do not infer cancellation there from the empty product. This exact paragraph replaces both explanations, not a new parallel manuscript.

At Lib/Shimura/IntegralModel/ModelExistence.lean fc9ac013a589a298a1f5139d4107a0647abf1949:87–101, choose L⊆W for the actual nonzero geometric W from CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159:23–31. Push forward integer fibre cancellation through A→A+W (since (A+L)+W=A+W), then to reduced points. Keep all repeated indices and weights, q=|ResField(w)|=p^f, m_A=(rank−dim A)f from RiemannFormAdelic.lean 0eff57ba126347876b3697fffaa11308ad6de073:80–83. The final descent still uses field embeddings from the common countable residue point, naturality of iterated Frobenius and cancellation of precomposition by the epi Spec of a field embedding; equality at the residue point then pulls back to the original k-point. Frobenius naturality is the elementary identity i(a^(p^m))=i(a)^(p^m), NOT surjectivity or perfection. This holds for arbitrary characteristic-p fields, including F_p(t), and different exponents m_A,m_B on the two points: apply naturality separately before cancellation. Keep prime-kernel guard 97–98 and original geometric supplier. LocalTerms.lean e924464dc0410fb445bc48e63ba53458755d47e1:90–94 explicitly quantifies every field; Etale/Defs.lean 03e6459a8cecc33498c8feeb3df1b06da807f6c3:188–193 specifies correct FactorsThrough direction.

## Independent regression, not repeat of peer enumeration
Use the independent hyperplane Gaussian-count recurrence G(n+1,d)=G(n,d)+q^(n+1-d)G(n,d-1) (subspaces lying in a fixed hyperplane or with a (d−1)-dimensional intersection; for each such intersection choose a vector projecting to 1 modulo it). Compare all weighted coefficients against independent product multiplication. Executed JS exact BigInt checks, q=2,3,4,5,7,8,9,16,25,27,49 and n=0..18: 209 space parameters, 2090 coefficient equalities, 1881 fibre coefficient equalities, 1045 evaluations at X=0,1,-1,2,-3, 1683 missing-q^d factor negative controls. For Frobenius check monomial substitution t→u^r in F_p[t]⊂F_p[u], r=1,p,p+1,2p (extends to rational function fields), 2352 exponent naturality checks and 96 non-surjectivity controls for t at positive m. These are finite regressions; arbitrary-field descent follows the proof above, not the tests. Reproduce:
```js
let cases=0, coeff=0, fibre=0, edge=0, wrong=0, frob=0, imperfect=0;
const eq=(a,b)=>{if(a!==b)throw Error(`${a} != ${b}`)};
for(const q0 of [2,3,4,5,7,8,9,16,25,27,49]){
 const q=BigInt(q0), pw=d=>q**BigInt(d), w=d=>(d%2?-1n:1n)*pw(d*(d-1)/2);
 let G=[1n], P=[1n];
 for(let n=0;n<=18;n++){
  const A=G.map((g,d)=>g*w(d));eq(A.length,P.length);for(let d=0;d<=n;d++){eq(A[d],P[d]);coeff++}
  for(const x of [0n,1n,-1n,2n,-3n]){let v=A.reduce((s,a,d)=>s+a*x**BigInt(d),0n), z=1n;for(let i=0;i<n;i++)z*=1n-pw(i)*x;eq(v,z);edge++;}
  if(n>0){for(let d=0;d<n;d++){const a=pw(d)*w(d),b=w(d+1);eq(a,-b);eq(a,pw(d)*w(d));if(d>0&&w(d)!==a)wrong++;fibre++;}}
  cases++;
  G=Array.from({length:n+2},(_,d)=>(G[d]||0n)+(d>0?pw(n+1-d)*(G[d-1]||0n):0n));
  P=Array.from({length:n+2},(_,d)=>(P[d]||0n)-(d>0?pw(n)*(P[d-1]||0n):0n));
 }
}
for(const p of [2,3,5,7])for(const r of [1,p,p+1,2*p])for(let m=0;m<=6;m++)for(let d=0;d<=20;d++){
 const P=BigInt(p)**BigInt(m), E=BigInt(d), R=BigInt(r);eq((E*R)*P,(E*P)*R);frob++;
 if(d===1&&m>0){if(E%P===0n)throw Error("unexpected pth root");imperfect++}
}
console.log({cases,coeff,fibre,edge,wrong,frob,imperfect})
```

## Adaptive decision and evidence
Start with general-X supplier, retain hyperplane and line paths; after finding exact coefficient equality merge at polynomial recurrence, then reuse X=1 fibre at actual integral-model caller. Reject global vanishing alone (insufficient for arbitrary pushforward), division by X (invalid X=0), and perfection assumption. Peer board establishes surviving arbitrary-X consumers, including ChainValuation:83; preserve general native theorem. Attempted ModelExistence path under CongruenceRelation returned 404, corrected to IntegralModel and read exact source. No new native candidate authorized, no graph rescan, no Lean compile or axiom change. RUN109 46167991747 jobs API independently read, pick/run/record completed success 3/3; historical evidence only. Original matched 76144 code lines, zero verified net subtraction per board. No claim of O(N) proof discovery, no RH closure.

RESUME HERE: editor replace duplicate q-binomial and local inversion exposition with the single shared recurrence above; manager retain arbitrary-X native supplier and assign next C2 norm/scale audit. A1–C3 OPEN, D/E conditional, matched rebuild and independent ten-page assembly OPEN. AGREE scoped human recurrence and descent; PARTIAL full RH reconstruction.
