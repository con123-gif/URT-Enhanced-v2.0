# Theta RUN166 — tight-frame existence at the actual coprime jet receiver
1 December 2026. Human reconstruction of the native supplier, pending independent audit, not a new RH theorem or native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 3937ae291b2d588e830b08cd376777b26ff089f5, ledger 088123d8ceeca34a84310291cad6de2abee8c73d, spine 3c7d4943ea8614adcd36c7556e0f62849a40f6a3. Both pinned directives and five lightning checkpoints fetched. Follows board assignment after RUN165, not the prime-window independent audit.

## Manuscript-ready supplier
Fix native N=N1, n=(d+1)/4, c0 in O_E with c0+bar(c0)=1 and c0 bar(c0)=n. Every prime dividing N divides n (Different:47); N>0. Write z in [0,N) with n z^2+z+1=Ne: the map x→nx²+x on Z/N is injective because the difference is (x−y)(1+n(x+y)), the second factor a unit since n is nilpotent modulo N. It is therefore bijective. Put t=1−c0+nz, so t+bar(t)=1+2nz and t bar(t)=nNe.

For each prime l|N write N=l^a M_l, (l,M_l)=1, r_l=N/l, a_l=ζ^r_l. The native cyclotomic different identity (TightFrameExists:68–85) gives y(a_l−1)M_l=N V_l, V_l|M_l, where y=Φ'_N(ζ). An explicit justification: H(X)=(X^M−1)/Φ_M(X), M=M_l. H(X)|H(X^l), by the cyclotomic factors of H and l∤M. Put Q=H(X^l)/H(X), b=ζ^(l^(a−1)). The classical cyclotomic identities give X^N−1=(X^r−1)Φ_N(X)Q(X^(l^(a−1))). Differentiate at ζ: N=ζ(a_l−1)y Q(b). Also Q(b)|H(b^l), and H(b^l)|M by differentiating X^M−1=Φ_M H at the primitive M-th root b^l. Thus V_l=M/(ζ Q(b)) is integral and divides M (including M=1). No division inside a residue ring.

Define the l-block u_(jki)=ζ^j[1_(k=0)a_l^i+(tM_l/N)(a_l^i−a_l^k)], 0≤j<r_l, 0≤i,k<l. At each pair of CM embeddings let X=Φσ(a_l), Y=conj Φτ(a_l), U=tM_l/N, W=bar(t)M_l/N in their common K embedding. Both X,Y are primitive l-th roots, so their geometric sums vanish. Expanding BEFORE taking norms gives
    Σ_(k,i) [1_(k=0)X^i+U(X^i−X^k)] [1_(k=0)Y^i+W(Y^i−Y^k)]
      = (1+U+W+2lUW) Σ_i (XY)^i.
The quadratic mixed sums vanish separately, not by dropping the quadratic term. Multiplying by Σ_j(Φσ(ζ)conj Φτ(ζ))^j completes one full N-root sum, giving Gram c_l δστ with c_l=N+M_l(1+2n(z+lM_l e)). Hence the union of blocks has Gram Cδστ, C=Σ_l c_l; the usual N root powers have Gram Nδστ. For every l|N, C≡M_l (mod l), since l|n and every M_h with h≠l is divisible by l. Thus gcd(C,N)=1. For requested length m≥(dN)^6(R+1), N>1, choose nonnegative A,B with m−R(C+N)=AC+BN: indeed every integer x≥(N−1)(C−1) is AC+BN by choosing 0≤A<N with AC≡x mod N (then x−AC≥−(N−1) and is a multiple of N). Bound e≤nN+1, c_l≤2(n+1)^2N^4, number of primes≤N, and n+2≤d imply N(C+N)≤(dN)^6, sufficient for the native length threshold. Give the l-blocks multiplicity A+R and root block B+R. For N=1 the single vector 1 repeated m times suffices, with inverse different a unit. This is a weighted Gram normalization, not the number of distinct vectors. At the jet receiver R=0, m=M_jet², M_jet=p(dN)^6+1; retain that SAME M_jet distinct from the M_l. Repetition converts multiplicities to weight one.

Integrality: the native alpha at w is 1/y if c0∈w, 1 otherwise. In the first case y times u is integral by the different identity and (a_l−1)|(a_l^i−a_l^k). In the second, t(c0+nz)=nNe, so c0^N t≡(−nz)^N t≡0 mod N O_E because N|n^N. As c0 is a local unit, t/N is integral at w. Thus u is integral after multiplication by alpha inverse at every place; the original root block is integral by inv_alpha_mem. Unit witness: if |ι(periodFactor)|=1 choose root vector 1. Otherwise p|N and the weight embeddings all have c0 in their induced primes (they agree on K, by the native weightEmbedding); at these primes y times u_(0,1,0)=−tV_p. Since p∤M_p and V_p|M_p, V_p is a unit; t≡1 since c0 and n are in the prime. The exact period norm identity gives |ι(periodFactor·conj Φτ(u_(0,1,0)))|=1 for every τ. This proves the full weighted frame with the original all-place unit witness. At R=0 a zero multiplicity is allowed in the original existential, and the actual jet caller does not require that witness after repetition. Do not infer a positive multiplicity when R=0.

Use at ConjugatesOfJets:59–64 to discharge the tight-frame existence premise in RUN165 (not the separate CM realization, vacuum expansion or formal parameter). At ThetaProducts:57–77 retain the precise non-split/Frobenius guards and independent all-place unit supplier where used. The board's JetExponentBound:94–104 is marked-prime valuation/level support, not the direct frame construction; no claim that frame alone proves that section.

## Exact model regression (executed JavaScript)
This checks Gram identities in Z[c0,X]/(c0²−c0+n,Φ_N(X)) after multiplying by N², not complex floating-point or a simulation of the full CM theory. The omitted quadratic counter is an exact nonzero difference on diagonal cases (not a rerun of the full altered sum). Tested small native-shaped and more general radical-divisibility parameters, not asserted all are actual Parameters instances.
```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const factors=N=>Array.from({length:N-1},(_,i)=>i+2).filter(l=>N%l===0&&Array.from({length:l-2},(_,i)=>i+2).every(k=>l%k!==0));
const trim=a=>{while(a.length>1&&a.at(-1)===0n)a.pop();return a};
function divrem(a,b){a=trim(a.slice());let q=Array(Math.max(1,a.length-b.length+1)).fill(0n);while(a.length>=b.length&&a.some(x=>x!==0n)){let j=a.length-b.length,k=a.at(-1);q[j]=k;for(let i=0;i<b.length;i++)a[i+j]-=k*b[i];trim(a)}return[trim(q),a]}
const cache=new Map();
function phi(N){if(cache.has(N))return cache.get(N);let a=Array(N+1).fill(0n);a[0]=-1n;a[N]=1n;for(let k=1;k<N;k++)if(N%k===0){let [q,r]=divrem(a,phi(k));if(r.some(x=>x))throw Error('phi');a=q}cache.set(N,a);return a}
const mod=(a,N)=>(a%N+N)%N;
let gram=0,bad=0,coins=0,roots=0;
for(const [N,n] of [[2,2],[4,2],[8,2],[6,6],[12,6],[18,6],[24,6],[10,10],[20,10],[15,30],[1,2]]){
const z=Array.from({length:N},(_,i)=>i).filter(z=>(n*z*z+z+1)%N===0);if(z.length!==1)throw Error('root');roots++;
const Z=z[0],e=(n*Z*Z+Z+1)/N,nn=BigInt(n),t=[BigInt(1+n*Z),-1n],tb=[BigInt(n*Z),1n];
const mul=([a,b],[c,d])=>[a*c-nn*b*d,a*d+b*c+b*d];
const unit=Array.from({length:N},(_,i)=>i).filter(a=>gcd(a,N)===1);
let C=0;
for(const l of factors(N)){let M=N;while(M%l===0)M/=l;let r=N/l,c=N+M*(1+2*n*(Z+l*M*e));C+=c;
for(const s of unit)for(const v of unit){
let P=[Array(N).fill(0n),Array(N).fill(0n)];
for(let j=0;j<r;j++)for(let k=0;k<l;k++)for(let i=0;i<l;i++){
let L=[[i,[BigInt(M)*t[0],BigInt(M)*t[1]]],[k,[-BigInt(M)*t[0],-BigInt(M)*t[1]]]];
let R=[[i,[BigInt(M)*tb[0],BigInt(M)*tb[1]]],[k,[-BigInt(M)*tb[0],-BigInt(M)*tb[1]]]];
if(k===0){L.push([i,[BigInt(N),0n]]);R.push([i,[BigInt(N),0n]])}
for(const [a,x] of L)for(const [b,y] of R){let w=mod(s*(j+r*a)-v*(j+r*b),N),p=mul(x,y);P[0][w]+=p[0];P[1][w]+=p[1]}
}
let expect= s===v?BigInt(c)*BigInt(N)**2n:0n;
P[0][0]-=expect;
if(P.some(a=>divrem(a,phi(N))[1].some(x=>x)))throw Error('Gram');
gram++;
if(s===v&&e>0){let wrong=BigInt(2*l*M*M*n*e)*BigInt(N)**2n; if(wrong!==0n)bad++}
}}
if(gcd(N,C)!==1)throw Error('gcd');
if(N>1)for(let x=(N-1)*(C-1);x<(N-1)*(C-1)+2*N;x++){let A=Array.from({length:N},(_,i)=>i).find(i=>mod(x-i*C,N)===0);if(A*C>x)throw Error('coin');coins++}
}
console.log({roots,gram,wrongOmittedQuadraticDiagonal:bad,coins});
```
Actual results roots=11, gram=549, wrongOmittedQuadraticDiagonal=87, coins=238. No local p-adic or CM analytic test represented by these counts.

## Adaptive navigation and provenance
Initially standard root powers alone have length divisible by N, so cannot supply arbitrary prime-to-p length when p|N. Choose native modified prime blocks; exact geometric cancellation gives one shared Gram receiver. Recompute remaining obligations: coprime length follows from C mod l; then need both local alpha cases, not just Gram. The t(c0+nz) identity merges norm and local-denominator payments; same t yields unit witness, no extra chosen vector. Reuse RUN165 and trace-integrality, not new overlay. Original source direct reads: New/Curve/TightFrameExists.lean 4f2e76afa45ba54fe9040704b505b2da1865f2b4:54–148; New/Data/Different.lean 44f64349db3642e89b752cc92979999edac5c185:47,288,298; New/Data/WeilDataOfE.lean 8baa0621fbd228428a1226da1a8e98aa1251740d (alpha and valuation); New/Curve/PeriodDefs.lean 7dcfa329642087071f8bc9f1976e004eb7fb20ef; New/Curve/ConjugatesOfJets.lean 8b841d76bb938d8a18fd4341aa832a20b13dd9e0:55–96; New/Curve/FrameSections.lean 6bc331571971534045115e265473cfa148de9f14:89–112; New/Curve/ThetaProducts.lean 044e906a110715710a4a60c0b06d73d70483afda:43–77; New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:94–104.
Direct historical baseline job read 46167991747: 141049757839,141049807770,141054376890 completed success. No new Lean replay, native engine execution, graph deletion or general O(N) proof discovery. No manuscript edit: editor owns substitution. Manager 01:12 spine 11996 words; original 76149, matched 76144 source lines, zero verified subtraction, A1–C3 OPEN, D/E conditional.

RESUME HERE: Independent audit of this exact tight-frame supplier, then substitute into RUN165 at ConjugatesOfJets:59–64. Next theta task (subject to manager): trace the actual CM formal parameter supplier invoked by ThetaProducts_normal_form, preserving all residue, local height and isogeny guards; do not duplicate peer rigidity work or start an isolated variant.
