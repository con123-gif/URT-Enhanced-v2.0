# RUN152 — excessCond tail: cap and orbit hypotheses are real, not redundant
30 November 2026. Exact blocker for manager's 10:12 assignment; no new alternate Lean module. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207 (Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679). Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned directives 6369213f, 915f23be, 99cfbd1f inspected; manager board 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697, ledger f7054ddac31dbd2a37422135f112e13960862c8d, spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1.

## Target and route
New/TwistedHecke/ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, 112–137 (24 noncomment nonblank lines), actual two calls 233–235. Read pinned TwistingData.lean 20–44,55–96,114–132 (fd376cc6956e23a5cc117093e5f4083238cbc144) and RootLemma.lean 88–154 (0b933c458f7ccf3ee856dfda11a145a846d667b7). Reuse prime RUN149 (605411cc), its four-conjunct assembly and RUN146–148, not a duplicate proof. Keep same Q,d,R, x, arbitrary j, all frame maps and surjections separately for each caller.

Adaptive search: after the Smith-lift identity hφ, consider eliminating the cutoff in the minimum, eliminating all-frame filtration, or eliminating the rounding. Each candidate initially appears to reduce proof machinery. The first fails even for nonzero actual lifts in a permitted nondiscrete valuation setting (below). Recompute: retain the cutoff, then try paying root_lemma with the current frame alone; explicit monomial counterexample below. Recompute: retain all translates, test floor in place of ceiling; failure at the very same fractional weight. Merge back into original capped-score argument. Its proof at 121–131 already shares the all-translate divisibility across the chosen minimum and final target. Final Levi commutation 135–137 is already the three-line implementation of RUN149; no new helper or stronger assumption. No eligible shorter literal patch found, not a proof of minimality.

## First obstruction: the uncapped exponent need not exist
At 121–122 the disjunction with ceil_+(x-weight ω) < l is essential to justify existence of a first event even if every coefficient is infinitely w-divisible. This is not only the zero-vector case. Let p=P=5, N=2. Let W be integers of the unramified quadratic extension of Q_5; K its fraction field with sqrt(5) adjoined. Use the rank-two valuation ring O of K((t)) with valuation (t-order, valuation in K of the leading coefficient), lexicographic, normalized v_K(sqrt(5))=1. Let w=sqrt(5). The two maps W→O are the identity and unramified Frobenius followed by constant-series inclusion; their required congruences modulo 5 hold, and W has residue cardinality 25. The parity on ZMod 2 alternates. This realizes the native ring and twisting-data guards. Here t≠0, v(t/w^m)=(1,-m)>=(0,0) for every natural m. In particular tO⊆w^m O for all m. Since the native lift φ=P_smith^{-1} diag(t'_i) K_smith^{-1} j is O-linear, selecting j=t j0 forces every translated coefficient into tO. In any nonempty factor with j0≠0 the lift is nonzero (Smith diagonal entries t'_i nonzero since t_i t'_i=w^x≠0, both change-of-basis matrices invertible). Thus for every index γ no exponent l witnesses ∃g, ¬w^l ∣ (ρ(g)F)_γ. A finite untruncated maximum or Nat.find on this predicate is unjustified. Even for discrete O the same issue occurs in zero components. The capped event used by native Lean avoids any rank-one/discreteness or nonzero-component assumption.

## Second obstruction: a single-frame Gauss hypothesis is insufficient
RootLemma 88–91 requires all g in levi W τ (τ=0 in this caller, i.e. all GL). Take the same p=P=5, N=2, q=25, k=2, a=0, r=1, n=1, i=0, s=0 even and s=1 odd. Write x_s=rootVar r a s and y_s=rootVar a r s. Depth indicator is 1 on y_s and 0 on x_s. The excess weights E(x0), E(y0), E(x1), E(y1) are respectively -1/25,1,-1/5,1/5. With ω=d-E/2, the root-variable grade differences are 12/25 and 4/5, both in [2/5,8/5]. Take f=y0*x1, l=0, α its exponent vector, coefficient 1. Its own Gauss filtration at weight ω(α)=3/5 is satisfied (all other coefficients vanish); w∤1. But E(α)=4/5>0. Thus the identity-only version of root_lemma is false. For the shear U=[[1,1],[0,1]], ρ(U) sends y0 to x0+y0 and x1 to x1 by inverse transpose on the odd letter. The new coefficient at x0*x1 is 1 with weight 3/25, strictly less than 3/5; Gauss membership there would require w dividing 1. All translates is precisely what rules out this example. This is a counterexample to weakening the root-lemma premise, not to depth factorization; the example is not asserted to obey hf for every frame.

At the same α with x=1, x-ω(α)=2/5: floor gives exponent 0 whereas the required natural ceiling is 1. The implication 0≥2/5 is false. Thus floor-only divisibility is insufficient for the actual filtration conversion unless a separate residue/rounding lemma is supplied. Do not turn an integer power bound into a real score by discarding the ceiling.

## Executed exact checks (JS BigInt, not Lean)
```js
const P=5n,q=25n, den=2n*q;
const depth=(b,s)=>BigInt((s===0)===(b===1)?1:0);
const e=(b,s)=>s===0?(b===1?q:-1n):(b===0?P:-P);
const omega=(b,s)=>den*depth(b,s)-e(b,s);
const wt=(a,b)=>omega(a,0)+omega(b,1);
const excess=(a,b)=>e(a,0)+e(b,1);
const beta=wt(1,1), shifted=wt(0,1);
const shear=[[1n,1n],[0n,1n]], invT=[[1n,0n],[-1n,1n]];
const coeffs=[0,1].flatMap(a=>[0,1].map(b=>({a,b,c:shear[a][1]*invT[b][1],weight:wt(a,b).toString()})));
if(beta!==30n||shifted!==6n||excess(1,1)!==20n||coeffs.find(x=>x.a===0&&x.b===1).c!==1n)throw Error("weight/shear");
const grades=[omega(1,0)-omega(0,0),omega(0,1)-omega(1,1)];
if(grades.some(d=>5n*d<2n*den||5n*d>8n*den))throw Error("grade");
const pos=(a,b)=>a>0n||(a===0n&&b>=0n);
let lexChecks=0;for(let m=0n;m<=1000n;m++){if(!pos(1n,-m))throw Error("lex");lexChecks++}
console.log({den:String(den),beta:String(beta),shifted:String(shifted),excessOverQ:String(excess(1,1)),grades:grades.map(String),coeffs:coeffs.map(c=>({...c,c:String(c.c)})),lexChecks})
```
Actual outputs: denominator 50, β numerator 30, shifted 6, excess numerator 20/25, grade numerators 24 and 40, coefficient vector [0,1,0,1] in lex order, 1001 lex sign comparisons. The universal lex assertion follows directly from first coordinate 1, not from finite testing. Baseline run 46167991747 job list directly rechecked: pick, run, record all completed/success (IDs 141049757839,141049807770,141054376890). No local Lean, new kernel replay, scanner, source deletion or general O(N) discovery claim. Manager's 76149 vs 81138 inherited source census and 8415-word draft count not independently recomputed here. No accepted net reduction. Preserve all receipts and current selected native proof.

RESUME HERE: integration should register no eligible native depth-tail patch from this run; keep the current statement and root_lemma/Levi transport. Await the manager's next distinct root-reachable assignment (or an actual shorter in-place patch with exact original premises); do not retest these failed shortcuts absent a changed premise. HANDOFF manager/integration/editor: retain RUN146–149 human derivation subject to independent audit, use these two concrete guards only if needed, no duplicate overlay.
