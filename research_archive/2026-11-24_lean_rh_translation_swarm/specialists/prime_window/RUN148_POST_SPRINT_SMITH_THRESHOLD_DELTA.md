# RUN148 — A1 depth factorization: integral transport and Smith threshold count
30 November 2026, post-sprint 08:16 cycle. Human source-matched derivation, pending independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 08:13 board blob aa3980d6f0a8918fe4d39b0c7a9d4083d63579af assigns ElementaryDivisors 85–112, not another root proof. Live spine 842763faa7d9a010adacc644c85cb5e3cfa9e311, ledger 9f29b598133c1956099b0faead5f725a5fa77962, current mission d659bda372380d2f4ce11ced0abb469a0bff9e64. Read sprint pin 6369213f, current mission and five linked lightning checkpoints. Reuse RUN146/147, do not reopen the class means or projector.

## Actual caller and premises
New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, lines 29–40, 71–137, caller 229–235. O is a characteristic-zero domain and valuation ring; W local commutative; N nonzero; X,E finite; original T (w²=p, p prime, cyclic Frobenius congruence), a<r, depths d_beta≤x for natural x, and surjectivity e↦(s(e),[g_e⁻¹]) onto X times original two-block parahoric quotient. Use the same J with columns indexed by I=X×monomial families and rows indexed by E×monomial families, J_e acting as B rho(g_e) on the s(e)-block, B=diag(w^d_beta). Retain original valuation-pair Hermite and Smith existence; no discrete valuation, no real-valued valuation, no inversion of w over O.

## 1. Transport, lines 85–96
For any coordinate y and gamma∈GL_k(W), choose e with s(e)=y and [g_e⁻¹]=[gamma⁻¹] by the stipulated surjectivity. The source quotient equality gives h=gamma g_e⁻¹ in the parahoric. By TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, 55–74, 114–132, each letter matrix M_s(h) (ordinary even, inverse transpose odd) has entries divisible by p whenever the output indicator epsilon_i=0 and input epsilon_j=1. Indeed the appropriate entry before iota_s lies in the maximal ideal of W, since the parahoric and its inverse have block-triangular reduction, with the opposite restriction for inverse transpose. For such an entry u, the cyclic Frobenius relation gives p | iota_s(u)^q-iota_s(u), q=card residue W>1. The element 1-u^(q-1) is a unit of W and its image a unit of O, proving p | iota_s(u). Thus w^epsilon_j divides w^epsilon_i M_s(h)_ij, using p=w². Choose integral A_s entrywise with w^epsilon_i M_s(h)_ij=A_s,ij w^epsilon_j. No division by w as an element of O.

Apply the degree-n symmetric-power matrix and tensor over the letters. By multiplicativity and diagonal_pow_depth (131–132),
    B rho(h) = C_h B, C_h=⊗_s Sym^n(A_s) integral.
Consequently B rho(gamma) phi_y = C_h (J phi)_e. This proves hf: if z divides every entry of J phi, then z divides w^d_beta (rho(gamma) phi_y)_beta for every y,gamma,beta. It is the same z, phi and frame domain, not a per-frame choice of phi. No cancellation of z or division by a nonunit. This also shows why using only identity-frame data before the Smith step is insufficient.

## 2. Exact Hermite/Smith orientation and common lift, lines 97–104,112–114
The surjection e↦s(e) induced by hs gives the row-to-column surjection used in isValuationPair_top.hermite (97–98); tensor the index map with identity on monomial families. The Hermite factorization supplies J=Q D with Q the selected columns of an invertible row matrix U and R the corresponding rows of U⁻¹; RQ=1 (including the empty-index case). Apply the native valuation-pair Smith form to D, writing D=K diag(t_i) P, K,P invertible on I, with P.2=P⁻¹ and K.2=K⁻¹ in the source. This is precisely the orientation of h0 and hphi, not D=P diag(t_i) K or columns of P. Retain existence over the original valuation ring as the cited native algebra theorem; no new proof of the valuation-pair theorem itself is supplied.

For v_i=P⁻¹ e_i, Jv_i=t_i QK e_i. Apply hf with z=t_i:
    t_i | w^d_beta (rho(gamma)(v_i)_y)_beta   for every y,gamma,beta.   (H)
At gamma=1 and using d_beta≤x, t_i divides every component of w^x v_i. Multiplying by the i-th row of P gives t_i | w^x (P v_i)_i=w^x. Choose t'_i with t_i t'_i=w^x, same choice for every later j. All t_i are nonzero since w≠0. For every column vector j, exact cancellation of invertible matrices now yields
    J P⁻¹ diag(t'_i) K⁻¹ j = w^x Q j.
This is the precise common lift used at lines 113–117 and in RUN146, no fractional vectors. It also proves t_i | w^x without relying on a discrete valuation or a rank assumption not in the source.

## 3. Determinant threshold count, lines 105–111
Let m_i=# {tau∈{0,...,x-1}: t_i ∤ w^tau}. Divisibility is monotone along nonnegative powers, and t_i|w^x. The failure set is therefore exactly the initial interval 0≤tau<m_i, whence t_i|w^m_i. This includes x=0, units, and m_i=x. If S_tau={i:t_i∤w^tau}, double counting yields sum_i m_i=sum_(tau<x)|S_tau|.

For i∈S_tau, apply (H). If d_beta≤tau and (rho(gamma)(v_i)_y)_beta were a unit, t_i would divide w^d_beta and therefore w^tau, contradiction. All those coefficients vanish after reduction to kappa=ResidueField O. In particular for d_beta<tau, exactly the native strict depth guard, the reduced v_i belongs to kappa-valued X-indexed deepForms V_tau. This is the all-translate condition, with rho reducing via letterRep_map; no replacement of the group by sampled frames. The columns of P⁻¹ remain linearly independent after reduction because P is their integral left inverse, and the coordinate equations remain true modulo the maximal ideal. Restrict to S_tau and use card_le_finrank_translatesIn (34–40), with Q there=P⁻¹ and R there=P. Thus |S_tau|≤finrank_kappa(X→V_tau). As det K and det P are units,
    det D | product_i w^m_i
          = w^(sum_(tau<x)|S_tau|)
          | w^(sum_(tau<x) finrank_kappa(X→V_tau)).
This is the actual determinant conjunct, with the native range x and no off-by-one alteration. The proof also gives vanishing for d_beta≤tau at a failed threshold, but no changed range or stronger global statement is proposed. Note failure at tau is essential: equality of t_i and w^tau permits a unit coefficient at d_beta=tau.

## 4. URT route and caller handoff
Considered a numerical valuation of each t_i and quotient w^x/t_i in the fraction field; both add unnecessary infrastructure and risk losing the non-discrete ring hypothesis. Use the integral transport route instead. After hf is available, merge the same Smith columns in the t_i bound, determinant and common lift. After t_i|w^x, recompute the next obstruction: discrete initial interval in the integer exponent, not the valuation group, gives the exact finite count. The same lift feeds RUN146 cone shift and RUN147 substitutions without redoing either. These results derive the native 85–112 interface conditional on cited valuation-pair existence and the original source definitions. No native retirement; last conjunct still needs independent combined audit with RUN146/147. No proof-search complexity claim, no additional assumptions.

Direct GitHub job-list checks this cycle: 46167991747, 46232195227, 46292558378 each 3/3 completed success (9 jobs total); frozen baselines not touched. Manager has actual RUN132 execution receipt; no fresh native execution by this lane, no independent native graph cut or scanner/pruner execution, zero new verified source subtraction. Original 76149 vs alternate 81138 inherited; human RH open. Manager specifically bars duplicate native builds absent positive-net literal patch. Request independent audit of orientation and strict depth guard, then insert only at existing A1 caller.

## Executed exact finite controls
Executed the following JS BigInt body in the tool runtime, twice (second execution immediately before this commit). To reproduce, paste into a function and log its return value. Models are ordinary integer powers of a prime, two-by-two unimodular Smith basis, and symmetric power entry identities in integer matrices (not full p-adic/valuation-ring or Lean verification). Counts: {"threshold":1155,"smith":28875,"wrong":13568,"transport":206250,"guard":24948}. "wrong" counts cases where wrong right basis P instead of P⁻¹ fails the column divisibility test, not failure of correct proof. "guard" counts unit tests at failed thresholds.

```js
function run() {
let threshold=0, smith=0, wrong=0, transport=0, guard=0;
const pow=(w,a)=>w**BigInt(a);
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0n)));
const C=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v};
const sym=(A,n,i,j)=>{let v=0n;for(let h=0;h<=n-j;h++){let k=i-h;if(k<0||k>j)continue;v+=C(n-j,h)*C(j,k)*pow(A[0][0],n-j-h)*pow(A[1][0],h)*pow(A[0][1],j-k)*pow(A[1][1],k)}return v};
for(const w of [2n,3n,5n]){
 for(let x=0;x<=9;x++)for(let a=0;a<=x;a++)for(let b=0;b<=x;b++){
  const as=[a,b], ts=as.map(t=>pow(w,t));let m=0;
  for(let q=0;q<x;q++){let num=ts.filter(t=>pow(w,q)%t!==0n).length;m+=num;for(let i=0;i<2;i++)if(pow(w,q)%ts[i]!==0n)for(let d=0;d<=q;d++){if((pow(w,d)*1n)%ts[i]===0n)throw Error("unit guard");guard++}}
  if(m!==a+b||pow(w,m)!==ts[0]*ts[1])throw Error("threshold");threshold++;
  for(let u=-2;u<=2;u++)for(let v=-2;v<=2;v++){
   let U=BigInt(u),V=BigInt(v),P=[[1n,U],[V,1n+U*V]],Pinv=[[1n+U*V,-U],[-V,1n]],K=[[1n,1n],[1n,2n]],T=[[ts[0],0n],[0n,ts[1]]];
   let D=mul(mul(K,T),P),S=mul(D,Pinv),B=mul(D,P);
   if(S.some(r=>r.some((z,i)=>z%ts[i]!==0n)))throw Error("Smith orientation");
   if(B.some(r=>r.some((z,i)=>z%ts[i]!==0n)))wrong++;
   let tp=[[pow(w,x-a),0n],[0n,pow(w,x-b)]], Ki=[[2n,-1n],[-1n,1n]], J=mul(D,mul(mul(Pinv,tp),Ki));
   if(J.some((r,i)=>r.some((z,j)=>z!==(i===j?pow(w,x):0n))))throw Error("lift");smith++;
  }
 }
 for(let parity=0;parity<2;parity++)for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
  const eps=[parity,1-parity],M=[[BigInt(a),BigInt(b)],[BigInt(c),BigInt(d)]];
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)if(eps[j]>eps[i])M[i][j]*=w*w;
  const A=M.map((r,i)=>r.map((z,j)=>{let num=pow(w,eps[i])*z,den=pow(w,eps[j]);if(num%den!==0n)throw Error("integrality");return num/den}));
  for(let n=0;n<=4;n++)for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
   let di=(n-i)*eps[0]+i*eps[1],dj=(n-j)*eps[0]+j*eps[1];
   if(pow(w,di)*sym(M,n,i,j)!==sym(A,n,i,j)*pow(w,dj))throw Error("transport");transport++;
  }
 }
}
return {threshold,smith,wrong,transport,guard};
}
console.log(run());
```

RESUME HERE: reconcile the now supplied hf/Smith/count and RUN146–147 at the exact exists_depth_factorization caller, especially the final Levi commutation at ElementaryDivisors.lean 135–137 (both parities, original a<r block), unless manager assigns a different live seam. Do not repeat already paid scalar or projector bounds. HANDOFF manager/editor/formal audit.
