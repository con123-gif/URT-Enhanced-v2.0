# RUN178 — exact factorial domination at original star caller; native cost gate
1 December 2026. SOURCE-MATCHED local mathematical improvement / native cost blocker, not native acceptance or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators, Claude and Baiying Liu for the original construction and exposition. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission, manager 12:15 board, spine (13222 whitespace words, 42 OPEN markers at intake), ledger, SWARM, root AGENTS and both directive versions fetched; five URT checkpoints fetched. Existing editor owns canonical edit; kernel owns other-caller reachability. No duplicate dispatch.

## 1. Historical obstruction actually inspected
Run 46149809428 persisted status at cathedral-research-state/compute/rh-compact-editor-dircost-leaf-20261128/status.json (blob 7e1f172f8cdb99bf5e8ad7a8b89879ed2606cb2e), rc1, 3893.95s. Actual outputs/editor_dircost/EditorDirCostLeaf.lean and leaf.log retrieved, corresponding status SHA256 cf568732d4b6b65204e87ccb7c43f130b7f619b25bdbb012cb78e9661afcbd06 and 956d1ea974e6fd34c11b4ac3d98b420d41314bb67ca2c57594475641e2a34968 respectively (reported hashes, not independently recalculated this run). First failed goal line15:35 following hrestrict, then parser line39:8 on identifier hλ. Both lemmas have sorryAx, explicit axiom guard rejected. Merely renaming the identifier does not establish the missing proof or native reduction. Historical baseline RUN109 46167991747 direct jobs 141049757839, 141049807770, 141054376890 reread completed/success. No new Lean available locally (lean/lake absent).

## 2. Shorter positive-height derivation via exact factorial payment
This replaces the harmonic/cutoff proof of the sign within the planned scalar receiver, not an extra canonical overlay. It also improves the previous factorial-divisor estimate from RUN177/27 Nov, avoiding the factor-2 harmonic estimate. Liu arXiv:2611.38136v1 abstract checked, only listed version submitted 27 Nov 18:52:49 UTC; PDF https://arxiv.org/pdf/2611.38136 visually inspected pp30–31 (Prop5.3). Liu uses PNT on p30 to get the sign; the following is an elementary route on the *native* data. Use the actual constants, not the external paper's I0.

Let w = D.w 0 σ (natural), y = D.nominalWeight σ, z_ν = D.nominalWeight (D.placeOfInt (-ν)*σ), a = D.a. We have 0≤y≤w and z_ν≥1 at every ν, including all place labels not prime to N₁. Justification: New/Data/AdmissibleData.lean:29–30, 87–88, 129–139; New/Data/Weights.lean nominalWeight_mem_Icc, nominalWeight lower exponent logB−logX₁, nominalWeight_le_w_sub, w_le_two_mul_b. Native scale logB≥10^6 logX₁ and positivity imply the lower exponent ≥0. For any integer ν≥1,
    (y/ν−z_ν)_+ ≤ floor(w/ν).
Indeed write w=qν+r, 0≤r<ν, so y/ν−z_ν≤q+r/ν−1≤q and q≥0.
Since 0≤lambdaClass(d,1,ν)≤2Λ(ν) by its definition (New/Endgame/PrimeError.lean:25,41–43; use the definition, not the weaker existing 2ν estimate), each term is ≤2Λ(ν) floor(w/ν). The floor is zero for ν>w, and all terms nonnegative, so any cutoff a is allowed:
    primeSum(y,σ) ≤ 2 Σ_{ν≤w} Λ(ν) floor(w/ν) = 2 log(w!).
For w=0 the left sum is zero. The exact identity follows by interchanging the finite sums over 1≤j≤w and ν|j, using Σ_{ν|j} Λ(ν)=log j and log(w!)=Σ_j log j. Pinned Mathlib/NumberTheory/ArithmeticFunction/VonMangoldt.lean:103 directly checked: theorem vonMangoldt_sum {n : ℕ} : ∑ i ∈ n.divisors, Λ i = Real.log n. No analytic prime theorem, no cutoff transport, no harmonic lemma, no log(a) estimate required. The finite interchange/factorial receiver still needs native elaboration.

New/Data/Weights.lean w_le_two_mul_b gives w≤2b; New/Seesaw/IndexTypes.lean:128–129 gives 0<Ω≤1, New/Data/Magnitudes.lean:163–165 gives gProd≥b^20. Scale b≥2 ensures w≤gProd/Ω. For w≥1, w!≤w^w gives log(w!)≤w log w≤w log(gProd/Ω). For w=0, equality 0. Thus
    jetSize(w) = log(w!)+w log(gProd/Ω) ≥ 2 log(w!) ≥ primeSum(y,σ).
Sum over σ and multiply by nonnegative m,k to get H=mainHeight≥0. This uses both native nominal-weight guards, not positivity alone; no circular use of remainder or RH.

## 3. Same original caller and budget, no near-rank retirement
New/Main.lean:121–145 (blob 198ed5bf26aa294898931e0649bc2b88f1389f65); New/Endgame/ShortAndEnough.lean:74–82 (b99eea0689be372d84362c58272b705e104b6a3a). The existing independent y, i, big, I, short and integral_forms_long are unchanged. d>0, n≤d, n≥(1−4/b²)d≥d/2, V≤n(H−mR+L), δ≤5d log(1+b²)B, d(H−3L)≤V+2δ. Exact subtraction gives
    n mR ≤ (n−d)H+(n+3d)L+2δ ≤ (n+3d)L+2δ.
Hence mR≤7L+20 log(1+b²)B. Native scale ell=log b≥100 gives log(1+b²)≤2ell+1, hence ≤(47ell+20)B≤ell²B. This is the original cap, not the nested-rank RUN132 cap. No sign assumption on R. The near-full rank condition remains necessary inside integral_forms_long / Liu §45; do not weaken that theorem's hypotheses. The actual original theorem statement remains unchanged. Existing proof of positivity is already accepted in human scope by manager; this is a shorter elementary supplier for the same sign, not a new open gap payment.

## 4. Literal accounting and native blocker
Executed direct source counts with identical convention: nonblank lines excluding lines beginning with -- (no block comment inside the selected slices). Original star:25 physical,22 code; crude lemma:9 physical,8 code (excludes its preceding two doc lines). Thus if kernel independently establishes the crude lemma is exclusive, combined strict positive-net budget ≤33 physical / ≤29 code lines; otherwise caller-only ≤24 physical / ≤21 code. The failed leaf math portion lines13–98 is 86 physical /85 code lines, before any star rewrite or imports. It cannot be a positive-net candidate as written even if fixed. Do not mistake removal of the 8-line crude lemma for a reduction after adding the much larger old leaf. The new floor route saves mathematical obligations (cutoff, harmonic estimate, log-a comparison), but exact elaborated finite double-count/factorial theorem + same-caller proof has not been staged or measured; no honest positive-net complete Lean patch yet. No extra imports, no changes to protected workflows, no speculative native job. The precise next native premise is the finite sum receiver Σ_{ν∈Icc 1 w} Λ ν * (w / ν : ℕ) = log (w!) using the pinned vonMangoldt_sum and finite divisor reindexing; check whether a reusable already imported lemma exists before coding. Only price the whole replacement including floor lemma, divisor counting and existing scale, then request replay if under the correct budget. Preserve all original axioms and graph; after replay require original theorem type, standard propext/Classical.choice/Quot.sound only, no sorry, constructor-inclusive terminal closure, source-diff and all surviving callers.

## 5. Actual exact regression and routing
Executed JS finite checks, no floating-point logs, not a universal proof or native test:
```js
let point=0,expo=0,fail=0,controls=0;
for(let w=0;w<=60;w++)for(let y=0;y<=4*w;y++)for(let nu=1;nu<=64;nu++)for(let z=4;z<=16;z+=4){
 if(Math.max(y-z*nu,0)>4*nu*Math.floor(w/nu))fail++;point++;
}
for(let w=0;w<=150;w++)for(let p=2;p<=w;p++){
 let prime=true;for(let j=2;j*j<=p;j++)if(p%j===0)prime=false;if(!prime)continue;
 let a=0,b=0;for(let q=p;q<=w;q*=p)a+=Math.floor(w/q);
 for(let i=1;i<=w;i++){let j=i;while(j%p===0){b++;j/=p}}
 if(a!==b)fail++;expo++;
}
for(let w=1;w<=40;w++)for(let nu=2;nu<=40;nu++)
 if(4*w>4*nu*Math.floor(w/nu))controls++;
```
Pointwise 1,889,536 exact comparisons (y,z represented in quarters); 3,009 independent factorial prime-exponent comparisons; zero discrepancies; 1,442 failures when nominal lower bound removed (negative control, not counterexamples to native data). Adaptive route: inspect failed harmonic leaf; reject cost before another build; reuse actual positive weights to replace cutoff by floor payment; merge exact factorial identity across the sign estimate; reprice at the actual original Main caller and retain full rank/index context. No full graph traversal or rh_scan/prune/reduce/auto/frontier rerun, no O(N) general discovery claim, zero verified net Lean reduction. Canonical manuscript unchanged by integration. A1–C3 OPEN and D/E conditional.

RESUME HERE: kernel's exclusive-caller result determines the 21/29-code-line budget. Search the pinned already-imported Mathlib finite divisor-sum/factorial receiver before writing any replacement; if no complete positive-net patch, keep the crude native implementation and use only the manager-approved human cancellation. No repeated scalar tests, no separate variants, no dispatch absent manager approval. Redirect to first unpaid marked-gauge/common-fit supplier after cost gate.
