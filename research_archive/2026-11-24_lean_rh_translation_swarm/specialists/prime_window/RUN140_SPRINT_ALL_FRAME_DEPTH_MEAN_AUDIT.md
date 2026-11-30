# RUN140 — exact all-frame depth mean at U' (30 November 2026)
Human source audit and manuscript-ready consolidation; independent review pending, no new native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 12e57bc31aafe8913aa26b79869991c9a122b0b6, spine 9d3c69c4fc777b2a6b65b10c6a81c94fbc4527a5, ledger 2635c05c0fd858cf70883b5d58b955c432e1c986. Both immutable directives and five lightning checkpoint excerpts consulted. Manager assigned U' only; preserve RUN139's U flag-volume proof. The previous all-frame derivation is actually COMPACT_RUN58_AMPLIFICATION_WEIGHTED_VANISHING.lean sections 2–4 (blob fa7eb97ace200058d3926fa3d22fd6b5ce107689), not RUN59_STAGE_SUPPORT (which is marked-stage arithmetic). Reuse RUN58 rather than another variant.

## Manuscript-ready delta at the actual U' caller
Counting.lean 210–233 (blob 42f70c497698b45ac20533664cb50929222151b9), DeepFormCost.lean 11–92 (f6c6a6f69b83d7b59e4b2de375e9407ca92f80d8), TwistingData.lean 25–34, 53–74, 84–96,108–109 (fd376cc6956e23a5cc117093e5f4083238cbc144), ZerosCostDegree.lean 266–313 (f572d0f6d5038d5e13b6de766797f44128a5990b), ElementaryDivisors.lean 217–259 (1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307). Fix the SAME characteristic-p datum T, P>=5, q=P^N, degree n, r>0, 2r<=k, N=2ell, h>=1 and all HeckeSizes. The ninth conjunct implies P^(3r)<=n (its left side is at least P^(3r), and n/h<=n); the sixth gives n<P^ell. Thus 3r<ell, hence 2r<N, exactly sufficient for the existing all-frame lemma. Do not replace the native stronger size guard by an unrelated parameter choice.

Let C=binom(n+k-1,k-1)^N, V_d=T.deepForms k n r d, and w(beta)=sum_(b,s) beta_(b,s) deepIndicator(b,s)/P^e(b), with e(b)=1 for b<2r and 2r otherwise. RUN58's all-frame interpolation lemma gives a nonzero coefficient of weight >=d in EVERY nonzero F in V_d. Therefore restricting the ORIGINAL F coefficients to w(beta)>=d is an injective linear map (not a claim that all low-weight coefficients of F vanish). For any integer M>=0,
  sum_(0<=d<M) dim V_d <= sum_beta min(M,1+floor w(beta))
                       <= C(1+E_beta w(beta)).
The +1 is essential: d=0 contributes the full ambient dimension when M>=1; M=0 gives zero. No need to average cyclic row permutations separately. Uniformly choose the entire family beta of degree-n monomials, so symmetry in each letter gives E beta_(b,s)=n/k. Alternating parity pairs every row with exactly N/2 deep letters. Consequently the exact mean is
  E w = N n/(2k) [ 2r/P + (k-2r)/P^(2r) ]
      <= N n [ 1/P^(2r) + r^2/(kP) ] <= z.
Here r>=1, k>=2r, and the last inequality is the tenth HeckeSizes conjunct. This proves the same U' <= (1+z) C used at ElementaryDivisors 232 and 255, by a single finite mean, without re-opening the weighted interpolation or adding a new Lean overlay. The first inequality has genuine slack for n>0; it does not imply any improvement to the final global error until the actual caller is replaced and audited.

## Independent audit of RUN58 (no new competing derivation)
- Residue lifts: around the N-letter circle each iota_s(x)^q=iota_s(x). For a nonunit x, 1-x^(q-1) is a unit in W, so its image cannot be zero and the identity forces iota_s(x)=0. Units do not map to zero; hence the kernel is the maximal ideal and residue maps embed. Frobenius powers apply to the SAME lift, not independent choices for different letters.
- Recovery: write m0=k-2r and I={(a,u):0<=a<r,0<=u<=m0}; sigma(a,0)=a+r, sigma(a,u)=k-u for u>0. RUN58's specialization x_(b,s)=1 if b>=floor(((i-s) mod N)/2), else 0, gives exactly the upper triangular matrix in lex order. For u=0, even i identifies a+r uniquely, odd i identifies a and allows only u'>=0. For u>0 choose j in {2a,2a+1} with i-j even, so same u and a'>=a; j<=2r-1<N. Diagonal entries are units (+/-1), including characteristic 2. Recovery costs P^j/P^e<1: u=0 uses e=1,j=0; u>0 uses e=2r. Thus the genuine rational-function matrix is invertible and recovers all residue entries, not just a generic rank claim.
- Exact number of points: kappa_v=P^e on deep variables and 1 on shallow. The product is P^((N/2)(2r+2r(k-2r)))=q^(r(m0+1)), the size of the injectively parametrized point set. Shallow variables are frozen into the coefficient fraction field, not set to zero in the original polynomial; shallow point coordinates are zero. Original nonzero coefficients remain detectable by evaluating the remaining variables at the independent indeterminates.
- Multiplicity: A=sum y_t^lift E_(a,sigma) has A^2=0, hence g=1+A and g^-1=1-A. In even letters the inverse action shifts the deep target variables by -z; in odd letters its inverse-transpose is (1+A)^T and shifts the deep source variables by -z with the opposite sign already in c. Shallow variables are fixed. All-frame depth at THIS g implies membership in the d-th power of the ideal of THIS point, including d=0. RUN58's weighted basis x^a prod (X_v^kappa_v-g_v)^gamma, a_v<kappa_v, has distinct highest-weight monomials, and lower terms strictly smaller; rational weights are discrete. Thus quotient dimension is prod kappa_v. CRT and the exact point count identify the generated ideal with the vanishing ideal; pairwise comaximal powers give the claimed multiplicity statement. The transfer back preserves the deep exponents; cancellation cannot create an exponent without a contributing original nonzero coefficient. This independently checks the logical interfaces of RUN58, not a native formal replay.

## Executed evidence and limits
Direct job lists re-read for 46167991747 (RUN109) and 46292558378 (RUN132): pick/run/record all completed success (3/3 each). No new Lean compilation, root audit, code reduction or dependency retirement. Prior accepted endpoints frozen. Exact integer convolution regression in JS executed 72 parameter cases, 72 moment equalities, 360 capped-count identities and bounds, 54 strict mean comparisons (all positive n cases); negative control d=0 rejects omitting the +1. These are finite combinatorial tests, not tests of admissible D or of the actual polynomial interpolation theorem. Reproduction:
```js
const comps=(k,n)=>k===1?[[n]]:Array.from({length:n+1},(_,a)=>comps(k-1,n-a).map(v=>[a,...v])).flat();
let cases=0,moments=0,caps=0,strict=0;
for(const P of [5,7])for(const N of [8,14])for(let r=1;3*r<N/2;r++)for(let k=2*r;k<=2*r+2;k++)for(let n=0;n<=3;n++){
 const D=P**(2*r), v=comps(k,n), one=[new Map(),new Map()];
 for(let parity=0;parity<2;parity++)for(const a of v){let w=a.reduce((t,x,b)=>t+((parity===0)===(b>=r)?x*(b<2*r?D/P:1):0),0);one[parity].set(w,(one[parity].get(w)||0n)+1n);}
 let mass=new Map([[0,1n]]);
 for(let s=0;s<N;s++){let m=new Map();for(const [a,c] of mass)for(const [b,e] of one[s%2])m.set(a+b,(m.get(a+b)||0n)+c*e);mass=m;}
 const C=BigInt(v.length)**BigInt(N), sum=[...mass].reduce((t,[w,c])=>t+BigInt(w)*c,0n);
 if([...mass.values()].reduce((a,b)=>a+b,0n)!==C)throw Error("card");
 if(2n*BigInt(k)*sum!==C*BigInt(N*n*(2*r*D/P+k-2*r)))throw Error("mean");
 cases++;moments++;
 const znum=BigInt(N*n*(k+r*r*D/P));
 if(BigInt(k)*sum>C*znum)throw Error("bound");
 if(n>0&&BigInt(k)*sum<C*znum)strict++;
 for(const M of [0,1,2,5,N*n+2]){
 let lhs=0n,rhs=0n;
 for(let d=0;d<M;d++)for(const [w,c] of mass)if(w>=d*D)lhs+=c;
 for(const [w,c] of mass)rhs+=BigInt(Math.min(M,Math.floor(w/D)+1))*c;
 if(lhs!==rhs||BigInt(k*D)*lhs>C*(BigInt(k*D)+znum))throw Error("cap");
 caps++;
 }
}
if(Math.min(1,Math.floor(0)+1)!==1)throw Error("zero-depth");
console.log({cases,moments,caps,strict}); // 72,72,360,54
```
Adaptive URT: prior RUN58 already supplies the expensive interpolation route, so backtrack from building a second proof. Audit residue embedding, triangular recovery, multiplicity at the same point and coefficient transfer as a shared context; after those checks the only local remaining U' seam is the counting restriction and first moment. The direct exact mean merges separate row permutations and averaging into a single symmetry identity. Propagate U' to its actual HasType consumer; original U, projector, depth factorization, pairing and marked intertwining still required. This is human exposition compression, not measured source reduction or general O(N) proof discovery. Native engine not executed in this cycle; no new overlays or duplicate builds. Independent editor/auditor review requested.

RESUME HERE: inspect the existing projector derivation and its exact divisibility interface at ElementaryDivisors.lean 153–216 (exists_projector), reused at 232 and 237–245; select only the first still-open same-context premise after checking peer work. Do not repeat U, U', scalar sizes or weighted interpolation. HANDOFF editor: integrate the compact U' paragraph alongside RUN139 U, retain projector, pairing and depth-factorization hypotheses and OPEN status. Manager coordinates next assignment.
