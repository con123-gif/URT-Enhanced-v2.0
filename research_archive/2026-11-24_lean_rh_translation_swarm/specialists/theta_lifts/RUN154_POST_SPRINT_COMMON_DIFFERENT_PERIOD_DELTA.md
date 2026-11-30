# RUN154 — one explicit cyclotomic valuation at the period/frame caller
30 November 2026. HUMAN SOURCE-MATCHED derivation; independent audit pending, no native replacement or deletion. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Manager board 97eb241a110598707c2a74f28659c6e1962e1619 assigns Theta to the common relative-different norm. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, live spine 52f97ca182b9a78a03852ad63f8ab0cffe5c88fa, ledger 9d03274548a052e1fb219ffef968a0830d88dbc5 consulted; A3 and actual frame remain on the A1–A3 route. Continue RUN153 3b467d11b24ed3fb2ddcebc819be3e1413919a88 with corrected inverse finiteImage. Reuse RUN62 character_boxes (blob 143daa85884ceeded34503a28f12e250ffe168ca) section 1, not another frame construction; RUN76 82672996 concerns the separate archimedean scale.

## Manuscript replacement paragraph: exact common norm

Put N=P.N1(s), D=Phi_N'(zeta), E=K(zeta), j_tau(x)=iota(Phi_tau(bar x)), w_tau the induced place. All weight embeddings restrict to the SAME map on K; in particular j_tau(c0)=iota(bar c0), since each Phi_tau fixes K. Hence c0 belongs to all w_tau or none. For each rational p, set a=v_p(N). With additive valuation normalized v_p(p)=1, the exact cyclotomic calculation below gives, for every tau,
    v_p(j_tau(D)) = e_p(N) := 0 if a=0, else a-1/(p-1).
This is independent of tau and of the prime of E above p. The native idele alpha has component D^(-1) when c0 lies in w_tau and 1 otherwise. Thus its norm A_tau is constant, equal to p^e_p(N) or 1, respectively. For f=card(P.Phi s)>0, the original vacuum root s0^f=chiFin(alpha)^(-1), the fixed chosen Chowla–Selberg unit u0 with |iota(u0)|=1, and the original character norm identity |iota(chiFin(alpha))|=prod_tau A_tau give
    |iota(s1)|^f = (prod_tau A_tau)^(-1) = A_tau^(-f).
Taking the unique positive f-th root,
    |iota(s1)| = A_tau^(-1) =
       p^(-e_p(N)) if c0 lies in w_tau, else 1.
This is the full norm_iota_periodFactor conclusion at TightFrameExists 36–43, not a claim of equality of field elements or a change of s1=s0/u0. At 45–48, evaluate the SAME finiteImage id y = alpha^(-1) y, integral at w_tau. Then |iota(s1 conj(Phi_tau(y)))|=|alpha_tau^(-1) j_tau(y)|<=1. At 52–55, if p does not divide N, the explicit exponent is zero in both branches. Keep the native all-embedding quantifier, original chosen iota, frame and CM datum. Reuse RUN62's selected vector and RUN153's corrected inverse; no new frame witness.

## Why the relative-different norm is common (one existing polynomial identity)

Correct source location: Parameters.valuation_map_relDifferentGen is New/Data/WeilDataOfE.lean 189–196, not Different.lean itself. The original proof takes an arbitrary injective ring endomorphism g of O_E. It maps the primitive zeta to another primitive Nth root and commutes with the integral polynomial derivative, so g(D)=Phi_N'(g(zeta)). Both generate the same ideal by Different.relDifferent_spec; equality of principal ideals implies equality of all multiplicative valuations. For the human local valuation argument the stronger exact number above can instead be obtained without invoking monogenicity or the identification of that ideal with the different.

Reuse RUN62 section 1's already-derived elementary polynomial identity (NOT a call to the later native TightFrameExists theorem from its earlier import):
    D (zeta^(N/p)-1) M = N V,     V|M,     M=N/p^a, p∤M.
The identity is valid for any primitive Nth root; the polynomial proof precedes any different-ideal use. For a>0 put xi=zeta^(N/p), a primitive pth root. In the residue field of characteristic p every pth root reduces to 1. For 1<=k<p the quotient (1-xi^k)/(1-xi)=1+...+xi^(k-1) reduces to k, a unit. Since prod_(1<=k<p)(1-xi^k)=p, (p-1)v_p(1-xi)=1, also for p=2. M is a unit at every place above p, and V|M forces V to be a unit. Taking valuations of the EXACT identity yields v_p(D)=a-1/(p-1). All factors nonzero because N>0, primitive xi !=1, M and V nonzero. If p∤N, D|N by the elementary differentiated factorization X^N-1=Phi_N(X)H(X), which gives D H(zeta)=N zeta^(-1). Both D and H(zeta) are integral, so D is a local unit. This proof works at any finite place using its additive order divided by ord_w(p)>0; translating to native multiplicative valuation preserves equality. It also applies to g(zeta), without surjectivity of g or requiring g to fix K. The same-K condition is needed separately for the c0 branch, not for this derivative valuation.

The proof does not establish relDifferent_spec's monogenicity or ideal-identification clauses and does not remove them where used by herm_mem_quadInt, Weil construction, or other consumers. Do not edit native imports or introduce a downstream circular reference. This is a human consolidation reusing the algebra already necessary for the actual frame, not a new standalone Lean wrapper. The original ideal proof remains fallback.

## Exact character norm supplier (reuse RUN76 power, now at p-adic caller)

SplittingCharOnU1 67–82 supplies n>0 and y in E^times with equal valuations of alpha^n and principalIdele(y) at EVERY finite place and chiFin(alpha)^n=prod_tau Phi_tau(bar y). Apply iota and norms: |iota(chiFin(alpha))|^n=prod_tau |j_tau(y)|=prod_tau A_tau^n. The second equality is valuation equivalence for the same j_tau, not equality of ideles. Positive n-th root proves the required norm identity. This uses the original class-number principalization and splitting character, not a norm-preserving assumption on an arbitrary automorphism of C. Retain these suppliers and CMLattice.chowla_selberg (same chosen u0, all p and PadicPlace), not merely complex norm of u0. RUN76 already derived the exact principal-idele product; only its p-adic use is consolidated here.

## Dynamic route and evidence

Initial candidate: reproduce the original equal-principal-ideal proof. It succeeds but retains relDifferent_spec's stronger ideal/monogenicity machinery for this scalar alone. On reading actual TightFrameExists and RUN62, recompute: the existing polynomial identity is already paid on the frame route; its p-local valuation yields the same supplier and explicit exponent with only the primitive-root norm. A separate product-of-all-roots expansion is not needed in the manuscript; retain it as an independent regression. Merge the period norm and chosen-frame local guard at the same j_tau and c0 branch, then backtrack from repeating the frame construction. No quantified state merged across different iota, P,s,N,p or y. No full graph scan, rh_prune/rh_auto run, or O(N) general proof-search claim.

Executed exact integer enumeration in JavaScript: 4,000 (N,p) cases N=1..500, p in [2,3,5,7,11,13,17,19]. Independent product expansion Phi_N'(zeta)=prod_(u in units mod N,u!=1)(zeta-zeta^u) counts factors whose ratio root has pure p-power order. For j<a there are phi(p^j) factors of order p^j; at j=a there are (p-2)p^(a-1); every other ratio contributes zero valuation (prime-to-p part survives residue reduction). Test code below verifies counts and the summed rational exponent with a common integer denominator. 6,674 pure-p factors counted; 600 cases have positive exponent; all 125 p=2,a=1 cases have exponent zero. These are finite combinatorial checks, NOT computations in C_p or Lean kernel proofs.

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ps=[2,3,5,7,11,13,17,19];
let checks=0,nonunit=0,zeroAtTwo=0,terms=0;
for(let N=1;N<=500;N++)for(const p of ps){
 let m=N,a=0;while(m%p===0){m/=p;a++}
 let counts=Array(a+1).fill(0);
 for(let u=1;u<N;u++)if(gcd(u,N)===1&&u!==1){
  const o=N/gcd(N,u-1);let t=o,j=0;while(t%p===0){t/=p;j++}
  if(t===1&&j>0){counts[j]++;terms++}
 }
 for(let j=1;j<=a;j++){
  const expected=j<a?(p-1)*p**(j-1):(p-2)*p**(a-1);
  if(counts[j]!==expected)throw Error("count mismatch");
 }
 const denom=a?(p-1)*p**(a-1):1;
 const total=counts.slice(1).reduce((s,c,i)=>s+c*(denom/((p-1)*p**i)),0);
 const expected=a?a*denom-p**(a-1):0;
 if(total!==expected)throw Error("valuation mismatch");
 checks++;if(total>0)nonunit++;if(p===2&&a===1&&total===0)zeroAtTwo++;
}
console.log({checks,nonunit,zeroAtTwo,terms});
```

Source blobs directly read: New/Data/Different.lean 44f64349db3642e89b752cc92979999edac5c185; New/Data/WeilDataOfE.lean 8baa0621fbd228428a1226da1a8e98aa1251740d (189–217); New/Curve/TightFrameExists.lean 4f2e76afa45ba54fe9040704b505b2da1865f2b4 (25–55,68–85,131–139); New/Curve/PeriodDefs.lean 7dcfa329642087071f8bc9f1976e004eb7fb20ef (13,44–47); Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean 12af091740ccb57e363bf3b37c208f9b95fe059e (67–82); Lib/CM/FormalGroup/FormalHeight.lean 640cabefca81dde25d092fd6ac057c3bcdd3516e (82–94). Actual RUN109 baseline workflow 46167991747 jobs 141049757839,141049807770,141054376890 returned success. No new native build; no dependency or axiom retired. No new claim of global compression. Integration owns replay and editor owns spine.

RESUME HERE: at the actual New/Curve/TightFrameExists.lean herm_mem_quadInt (15–23), consolidate the relative trace-dual pairing using the same alpha conjugate local ideal identity, retaining relDifferent_spec (unlike scalar caller) and the exact integral finiteImage hypotheses. First compare prior RUN76 local ideal proof and RUN62 frame; do not redo either. Human RH remains OPEN.
