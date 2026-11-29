# RUN139 — actual flag/cone caller: cyclic padding and rational margin
29 November 2026, 23:13 GMT cycle. Human proof refinement and independent source audit; no native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission, board, spine and ledger, five URT checkpoints, AGENTS and earlier RUN60_FLAG_CONE_CALLER.lean (3392d9c7), RUN62 (12c745a4), RUN138 (86612495). Manager's sixth-size target already supplied by RUN138. The actual next caller is TwistingData.hasType_twisted_hecke (ElementaryDivisors.lean 217–261, blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307), specifically its U supplier, index_mul_finrank_excessCond_le (Counting.lean 173–203, 42f70c497698b45ac20533664cb50929222151b9). Reuse RUN60 flag volume, root lemma/amplification and shift, not a competing derivation. This delta independently audits the padding normalization and replaces the final exponential comparison by a finite rational inequality. Retain U' deep-form estimate, both depth factorizations, original projector, pairing and actual marked intertwining.

## Manuscript-ready replacement (within existing RUN60 route)
Fix the SAME twisting datum, characteristic-p field, n,k,N,r, a=r−1, h=y, kappa, z and HeckeSizes at the native caller. In the Frobenius amplification let M=q^t, q=P^N, P>=5. Each nonzero coefficient of a translated amplified polynomial arises from at least one summand with exponent alpha=M delta+epsilon, where delta has native excess <=h at the crossing and epsilon has nonnegative coordinates with sum per letter in [kM,(k+1)M). The positive coefficient in excessWeight at rootVar(a,r,s) is 1 when s=i and P^((s−i) mod N)/q otherwise (TwistingData.lean 76–82, 144–152, blob fd376cc6956e23a5cc117093e5f4083238cbc144). Its sum over all letters is 1+(q−P)/((P−1)q)<1+1/(P−1)<=5/4. Negative coefficients can only reduce the padding contribution. Consequently excess(epsilon)/M <=(5/4)(k+1)<=N(k+1) since N=2ell>=2. This supplies the original crossing bound with slack; internal roots still require the exact least-weight/root-lemma argument, not this crossing estimate. The source's cyclic weight must not be replaced by an arbitrary coefficient vector merely bounded by 1.

By RUN60's already derived full-flag cancellation and same nonnegative cone translation of size H=h+N(k+1), with upper slab degrees D_j=n+k+1+H sum_b sigma_(b,j), we have [GL:P_h]dim E <= vol(slab(k,D_j)). Here P_h denotes the original two-block parahoric (not the prime power P). The ninth HeckeSizes guard H k P^(3r)+k+2<=n/h gives D_j<=n(1+1/h). The product of single-letter simplex slabs is at most [n^(k−1)/(k−1)!]^N (1+1/h)^A, A=N(k−1). Cancel the common monomial dimension bound C=binom(n+k−1,k−1)^N >=[n^(k−1)/(k−1)!]^N before estimating the last scalar factor. Set u=A/h<=kappa/2<=1/2, using the original eighth guard 2(N+2)k/h<=kappa<=1. The entire remaining estimate is the finite binomial inequality
    (1+1/h)^A = sum_{j=0}^A binom(A,j)/h^j
                 <= sum_{j=0}^A u^j <= 1/(1−u)
                 = 1+u/(1−u) <= 1+2u <= 1+kappa.
Here binom(A,j)<=A^j by counting ordered j-tuples, including j=0. No exponentials or additional analytic estimate needed. Hence precisely [GL:P_h]dim E <= (1+kappa) C, the original U consumed alongside U' in ElementaryDivisors.lean 231–255. Keep all original hypotheses; do not claim these inequalities prove the cone volume or the root lemma independently.

## Adaptive navigation / scope
First considered rebuilding the signed cone volume; RUN60 already proves it and the common caller is identical, so backtrack. The remaining crossing padding audit uses the exact cyclic coefficients rather than a new cone construction; once that inequality is supplied, the remaining margin is a single scalar product, not another measure theorem. The geometric series comparison bypasses RUN60's exp comparison at that last human seam only; this is a replacement paragraph, no new Lean overlay or verified source deletion. Existing full-flag cancellation, amplification coefficient injection, root lemma, U' and all original downstream suppliers are retained. No general O(N) proof-search claim. Reuse the same native baseline and no duplicate CI.

## Executed evidence
Direct job lists for runs 46167991747 and 46292558378: pick/run/record each completed success (3/3 each). These are existing accepted baseline and alternate endpoint jobs, not a new native verification of this delta. Direct pinned source reads also include InterlacingCone.lean 17–23,111–116, blob 23d3fd2c39ef5ee3c3ce7e908436b86cff7e2676e, and TwistedHeckeType.lean blob ccae44b8b21d1bface80bc3c8b10370a48c8ea48.
Executed exact BigInt regression in JS: 144 padding cases, 576 rational margin cases. Reproduce:
```js
let padding=0, margin=0;
for (const P of [5,7,13,25]) for (const N of [2,4,6,8])
for (let k=2;k<=10;k++) {
  const p=BigInt(P), q=p**BigInt(N), pos=q+(q-p)/(p-1n);
  if (4n*pos>5n*q) throw Error("padding");
  padding++;
  for (const c of [1,2,3,10]) {
    const h=BigInt(2*(N+2)*k*c), A=BigInt(N*(k-1));
    if ((h+1n)**A*BigInt(c)>h**A*BigInt(c+1)) throw Error("margin");
    margin++;
  }
}
console.log(padding, margin); // 144 576
```
These are elementary regression controls, not verification of the quantified Lean theorem or the RH root. Counterexamples to dropping guards: arbitrary positive weights 1 on two letters with degree 3 give padding 6>15/4; A=4,h=2 gives (1+1/h)^A=81/16>1+2A/h=5. Exact derivations above, not the tests, establish the scoped claims. No native compilation performed; no dependency retirement. Independent audit requested.

RESUME HERE: read the existing RUN59 U' derivation (sum_finrank_deepForms_le) and independently audit its actual all-frame coefficient restriction through exists_le_weight_of_mem_deepForms, preserving the common n,r, N and the original three-r versus ell size condition at Counting.lean 210–233. Do not repeat flag volume or the ninth scalar guard. HANDOFF editor: replace the current flag-volume margin with the above finite inequality and retain the original primitive OPEN labels.
