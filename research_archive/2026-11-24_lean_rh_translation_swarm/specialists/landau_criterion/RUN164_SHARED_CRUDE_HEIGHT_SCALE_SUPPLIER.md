# RUN164 — shared quantitative height supplier at the existing A/star callers
1 December 2026, 01:18 GMT intake. SOURCE-MATCHED human mathematical derivation; not native replay, not an independent RH proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake board 3937ae291b2d588e830b08cd376777b26ff089f5 (01:12), live spine 3c7d4943ea8614adcd36c7556e0f62849a40f6a3, ledger 088123d8ceeca34a84310291cad6de2abee8c73d, mission d659bda372380d2f4ce11ced0abb469a0bff9e64; both pinned directives and five URT checkpoints inspected. Prior RUN163 b82e598f7125c4092bf16cc2be4322e44ea2e793 is already integrated. Do not repeat the scalar star receiver or fixed-d endpoint.

## Actual common supplier
ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a lines 48–70 uses a last opaque magnitude payment for heightPerRow_le (A shortness, lines 148–153); lines 74–82 uses primeSum and magnitude typeclass inference for abs_mainHeight_add_remainder_le (Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65 lines 128–130, and selected hybrid scalar caller RUN163). Pay both at the same D with one shared scale envelope; keep the stronger original absolute statement, avoiding a different half-rank or sign-dependent proof. Exact original hypotheses and scales, no RH premise.

Let ell=log b, u=log x, c=P.c, C=chowlaSelbergConst(P.d), G=log(gProd*rootDisc/(2*pi)). The scale guards at AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:29–30 and Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e:21–22 yield ell>=7, x>=4, c<=log ell<=u/100, ell<=x, ell>=10^12 u. For positivity, first log ell>0 implies u>0 and log x1>0, then ell>0 from the fourth guard; thus no issue with Real.log on negative arguments. From Magnitudes:131–155,177, m<=2 sqrt(x)<=x, k<=r<=3x^5, f<=exp(c)x^11 ell^(1/5)<=x^12 (exp(c)<=ell and ell^(6/5)<=x^(3/250)), xb<=a<=exp(1)xb<3xb. Weights.lean 8749d68da003347685ca36817b32cafda51a3a6a:14–41 gives 1<=nominalWeight(sigma)<=2b and 1<=w_0(sigma)<=2b: lower from a/x1>=x using x1<=b, and w_0>=nominalWeight. Consequently log a and each log nominalWeight/log w_0 lie in [0,2ell] (log(3x)<=ell). Tops count <=f.

Different.lean 44f64349db3642e89b752cc92979999edac5c185:87 gives Omega=exp(C)*2pi/rootDisc. IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0:19–33,132–141 provides the original rootDisc bounds x^10<=rootDisc<=x^12 and level-target formula. gProd in [b^20,b^22] (Magnitudes:165) gives 2ell<=G<=27ell: lower from b^20/8>=b^2, upper from 22ell+12u<=27ell since 2pi>=1. |C|<=c<=ell by AdmissibleData:15–17. Hence |log(Omega/gProd)|=|C-G|<=28ell.

For every real y>=0 and every sigma, 0<=primeSum(y,sigma)<=2ay: the sum is over 1<=nu<=a, 0<=lambdaClass<=2nu (PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2:41–43), and 0<=(y/nu-nominalWeight)^+<=y/nu. No PNT, absolute prime error or number of nonsplit primes estimate used.

## Pay the existing crude supplier (same exact conclusion)
By 0<=log(j!)<=j log j for j>=1 and the bound on log(Omega/gProd), |jetSize(w_0)|<=60b ell. Also primeSum(nominalWeight)<=12xb^2. Therefore |dirCost|<=f(60b ell+12xb^2)<=72f x b^2. Since H=m k dirCost,
    |H| <=216 x^19 b^2.
Writing wbar=f^(-1)sum log nominalWeight, we have 0<=wbar<=2ell and
    |mainAsk|=a|log a-1-C-wbar|<=6a ell<=18 x^2 b.
Since primeSum(a)<=2a^2<=18x^2 b^2 and #tops<=f,
    m|R| <=36 m f x^2 b^2 <=36 x^15 b^2.
In particular
    |H|+m|R| <=252 x^19 b^2 <=x^99 b^2,
because x>=4 (already x>=2 suffices for 252<=x^80). This pays the exact original stronger crude estimate, and hence -h<=x^99 b^2 with L>=0. No positive H, positive R, full rank, or changed D presumed. No change to existing star scalar proof.

## Same envelope pays the remaining line of heightPerRow_le
Retain the original Stirling upper bound and level window (no change to selection of N). At ShortAndEnough:62–70 exact cancellation of ma(wbar+G) leaves the nonnegative error at most
    #tops [m(1+log a/2)+a(G+15ell/2)]
    <= f a [(2+27+15/2)ell] = (73/2)fa ell <=fa ell^3=B,
since m<=x<=a, log a<=2ell, ell>=7. Thus the same quantitative supplier closes the final budget comparison used at A shortness. The full original Stirling, actual level, chain norm and local index premises are not discharged by this scale argument.

## Adaptive choices and scope
Start at the current missing crude quantitative payment, try a one-sided H route, backtrack because the existing accepted scalar receiver needs -h rather than -H and signed R can be positive. Reuse the actual abs statement and a single magnitude envelope shared with A. After deriving the common primeSum bound and log-period bound, both old magnitude calls reduce to direct inequalities; merge the shared scale contexts (one D, not independently chosen data). Reject weakening to just h>=0 or assuming R<=0. No source pruning claim: the underlying weights, discriminant and period identities are still required, and the original 9-line magnitude proof is shorter in Lean than this explicit human expansion. No additional standalone variant or competing manuscript; editor may link this audit at the existing crude sentence and heightPerRow sentence, without duplicating the derivation. The live spine is not edited by this lane. First named shared upstream geometric magnitude supplier if expanding further: IndexTypes:19–33 hasLogBound_varpi / hasLogBound_rootDisc, specifically the cyclotomic derivative and relative different product identity; coordinate with theta lane rather than duplicate its work.

Arithmetic spot certificate (executed in JS, exact integer checks except the explicitly displayed rational/scale comparisons; not Lean and not evidence of general proof discovery):
    const checks=[12/10<=100,22+12/1e12<=27,2*(2+28)===60,2*3*2===12,3*(60+12)===216,1+5+12+1===19,3*(2+1+1+2)===18,18+2*3*3===36,1+12+2===15,216+36===252,2n**80n>=252n,2*7*7>=73];
    if(checks.some(x=>!x))throw Error("check failed");
Actual result: 12/12 true. These are coefficient/scale consistency checks, not a test of the underlying geometry or an empirical proof.

Frozen RUN109 persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c directly read: rc0, 928.49s, run 46167991747; all three jobs directly queried completed success. No new Lean execution, no rh_scan/prune/reduce/auto/frontier run, no graph rescan, no new CI dispatch, no native source lines or dependencies retired. Independent audit of this derivation pending. A1–C3 OPEN; D/E conditional. Board reports 11996 whitespace words, no ten-page closure; no new manuscript count inferred.

RESUME HERE / HANDOFF manager/editor: check the shared explicit magnitude proof against ShortAndEnough:70,74–82, retain the exact original hypotheses and existing canonical scalar junction. If accepted, cite it once at the two existing callers (do not append variants); then coordinate a single independent audit of IndexTypes:19–33 different/derivative envelope only if it remains unpaid and is not already assigned to another lane. Preserve baseline and schedule.
