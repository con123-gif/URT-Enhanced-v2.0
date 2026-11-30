# RUN143 — fixed-angle isolation at the actual detector, source gate
30 November 2026, 01:24 GMT cycle. Human source-matched argument / source-count correction / exact finite regression; NO CANDIDATE / NO SAVING for native compression. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 355f82df26d729ba819a6bd4dd269e0626b3dda9, live ledger 6292351650b581eea630a60fee6f5bba5e41c223; RUN142 7af3cfbe55e97e87345642c5a3e6d54d716c4e65 closed K intake. Read current mission and pinned directive revisions, five lightning checkpoints, spine, supporting manuscript and protocol. No new graph extraction: manager's reported detection projection is still unavailable as authenticated bytes in this run. Use assigned detector edge, not a claimed independently measured full closure.

## Exact source correction for manager/integration
Direct pinned fetch New/Rows/SparseThetaSum.lean blob 7c3ab33ebfb2e34b81e79db63a2decc029146d53:
- 30–55 weighted integral estimate; 62–66 isolation header, 67–84 proof body.
- The assigned 62–81 range has 20 nonblank/non-line-comment physical lines, BUT ends before the concluding triangle/reproduction steps at 82–84. Complete isolation declaration 62–84 has **23** such lines; proof after the header has **18**. Do not approve a patch against an incomplete theorem span. Counted directly with split newline and filter trim/non-line-comment. No source deletion follows from this correction.
- Actual caller New/Rows/Separation.lean cbd60ebb20b771dc6107f3d54df0397ee7707e4d, Data.eq_zero_of_integral_fNatural_tableTheta 199–232, isolation at 220–229. Actual approximation supplier New/Rows/NaturalFormNear.lean 2393479c4efe2c146f1251298992c00021cba4c8, Data.exists_fNatural_approx 65–68 and construction 90–125: strict bound 4 epsilon (5b)^(7 nu)+epsilon < |K0(1)|, bounded K0, same depth (sqrt(5b*b^23))^-1; does NOT export continuity, measurability or holomorphicity of K0. Preserve same nu=nStar D, B=5b and all weight/level conditions.

## Manuscript substitution, no extra premise
Write M_w=holMinorsPi s w, M_k=holMinorsPi s k, I=int |M_k|^2>0, T(h)=maxOpNorm(h)^(6m)>=1, a=|F(z)|>0, D=B^(7m). Retain hn,hm,hB,ho,hu,hd,hw,hk,hk', IsCMField, hF,c,ha,h2,g,H in full. The existing integral lemma for continuous A with |A|<=c*T gives integrability and |int A M_w|<=c D I. With A=1,N=0 it gives integrability of M_w. Let x_theta be the original diagonal-circle rotation of z, W_theta(h)=conj F(x_theta*(h,1)). The unit character gives |F(x_theta)|=a; the native circle mean gives int_theta W_theta(h)=conj(F(z) M_k(h)). Each angle has a holomorphic K_theta of weight k-w with |K_theta-K0|<=epsilon*T and int W_theta K_theta M_w=0. At theta=0 choose ONE L=K_0angle (not the approximant K0). The error at h=1 implies epsilon>=0; boundedness at 1 gives C>=0. Then |L|<= (C+epsilon)T, and L M_w is integrable. Since W is continuous and bounded by 2a, W_theta(h)L(h)M_w(h) is integrable on the probability-circle x group product. Fubini, native circle mean and holomorphic reproducer (L M_w has weight k) give
    int_theta J(theta) = conj(F(z)) L(1) I,
    J(theta)=int_h W_theta(h)L(h)M_w(h).
For each angle, choose its witness only inside that fiber. Subtract its zero integral before estimating:
    J(theta)=int_h W_theta(h)(L(h)-K_theta(h))M_w(h),
    |W_theta(h)(L(h)-K_theta(h))|<= 4 a epsilon T(h).
The existing weighted estimate applies because W_theta, L and K_theta are continuous. Thus |J(theta)|<=4a epsilon D I (ae suffices), and triangle on probability Haar gives a|L(1)|I<=4a epsilon D I. Cancel aI>0 and apply |K0(1)-L(1)|<=epsilon: |K0(1)|<=4epsilon D+epsilon. This is the original isolation bound; at the original caller it contradicts the STRICT NaturalFormNear inequality. No use of a joint measurable theta->K_theta, no integral of the merely bounded K0, no replacement of the holomorphic weight k reproducer by an arbitrary bounded function, and no inference that one fixed L annihilates every angle.

## Adaptive choices and precise source/API blocker
A. Attempt use only the angle-zero annihilation. Fails: rotation average uses all fibers. Finite negative control below.
B. Recompute: use K0 itself in Fubini to pay only one approximation error. Fails at original signature: boundedness g is not measurability, and reproduction requires a holomorphic weight-k product; neither is exported by NaturalFormNear. Do not insert those as assumptions or change the theorem.
C. Recompute: choose one L for product integrability, use fiber-local comparison for all theta. Succeeds mathematically; this is EXACTLY native 67–84, using comp_snd/mul_bdd, integral_prod_right/integral_prod_symm/integral_prod, norm_integral_le_of_norm_le_const with prod_right_ae, integral_sub and the existing weight-k reproducer. The proposed path merges with existing context-bound state, not a new proof. A universal integrability/reproduction shortcut for merely bounded K0 is invalid; no shorter exact existing fixed-angle comparison API found in inspected source, no claim of exhaustive Mathlib search. Extracting a wrapper or compressing whitespace is not matched source subtraction. No local Lean/lake/elan executable found; no equivalent smaller literal replacement established. Stop here: retain original isolation and quantitative tail supplier. Positivity lane owns tail, kernel/acceleration own detection projection. No extra CI dispatch or proposed code overlay.

## Actual exact regression
Executed connector JavaScript integer calculation:
    let n=0,sharp=0;
    for(let e=0;e<=6;e++)for(let t=1;t<=4;t++)for(let w=-2;w<=2;w++)
      for(let d0=-e*t;d0<=e*t;d0++)for(let d1=-e*t;d1<=e*t;d1++){
        let l=Math.abs(w*(d0-d1)),r=4*e*t;
        if(l>r)throw Error("bound");n++;if(e>0&&l===r)sharp++;
      }
    // n=58940, sharp=96; zero mismatches.
This is a finite scalar regression of the two-error bound (a normalized to 1), not certification of the analytic suppliers. In particular 4 is sharp at the pointwise comparison level: w=2,d0=e*t,d1=-e*t. No assertion of optimality in the full holomorphic problem.
Negative control: two fibers with W0=(1,-1), W1=(1,1), L=(1,1), K1=(1,-1), K0=(1,0), uniform two-point h measure, T=epsilon=1. Unnormalized dot products W0.L=0, W1.K1=0, W1.L=2, and both approximation errors <=1; average fixed pairing nonzero. This is only an abstract comparison counterexample, not a counterexample to native holomorphic isolation. It verifies why one cannot replace the existential fiber choice by universal annihilation of L.
GitHub Jobs API reread for baseline 46167991747 and accepted RUN132 46292558378: pick/run/record all completed success; no new Lean or terminal graph audit. No source/dependency retired; no general O(N) proof discovery claim.

RESUME HERE: manager/integration mark isolation NO CANDIDATE / NO SAVING, correct approved span to 62–84 (18-line body), retain the original theorem; editor may substitute the fixed-angle paragraph into the existing C2 detection passage rather than append another variant. Next URT action: use recovered hash-bound detector projection if available and choose next manager-assigned nonduplicate live supplier; do not repeat K/isolation absent a new concrete smaller API. Independent human RH remains OPEN.
