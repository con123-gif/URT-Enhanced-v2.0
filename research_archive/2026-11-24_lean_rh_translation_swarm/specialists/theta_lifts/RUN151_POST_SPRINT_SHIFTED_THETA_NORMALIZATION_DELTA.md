# Theta RUN151 — shifted theta addition and cubic from one normalized identity

30 November 2026. Source-matched human proof delta for independent audit, not native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board blob 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697 assigns CurveTheta 322–351. Current spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1 and ledger f7054ddac31dbd2a37422135f112e13960862c8d read. Mission current and sprint pin 6369213f644dce0fd862090490e048b4723ba17e read, five lightning checkpoints inspected. Reuse RUN150 a6d2d8a25395a391aa8fedd778269961a1c050ca and its half-period derivative, not another independent normalization.

## Manuscript-ready delta (original callers)

Source: Lib/CM/Sigma/CurveTheta.lean blob cd276f383c2768ee6039051e407ecac800a7f0d7 lines 81–122, 264–325, 342–361; Lib/CM/Sigma/SigmaFunction.lean blob 08de17d5fa2f0e4c4cbc61c22d99a85ec367294e lines 152–183. Fix ONE normalized CM datum C (no additional PrimeSevenModEight assumption for these identities), lattice Lambda, nonlattice t with 2t in Lambda, a=a1 with a²=12P(t), g2=12P(t)²−4. Write s=σ, P=℘, H(z,t)=π z conjugate(t)/area, f=θ, X(z)=P(z+t)−P(t), Y=(P'(z+t)−aX)/2, G= s(s'f−sf'−(a/2)sf). All derivatives complex; X,Y only used on U={z:z+t outside Lambda}. Inputs: sigma addition, oddness, s'(0)=1, lattice zero locus, exact sigma automorphy, P cubic and derivative (RUN150), all for the original lattice. Do not assume classical sigma has the same exponential normalization without accounting for H.

The defined twisted shift and its value at zero give f(z)=exp(−H(z,t))s(z+t)/s(t), since s(t)≠0. Automorphy at 2t has sign −1 (t outside Lambda) and gives s(z+t)=−exp(2H(z,t))s(z−t). Oddness therefore makes f even. Also f(0)=1, f(±t)=0. For w outside Lambda, multiply f(w)f(−w) and use the original sigma addition with u=w,v=t and oddness to obtain f(w)²=(P(w)−P(t))s(w)² (CurveTheta 293–294).

For z in U and w outside Lambda, multiplying f(z+w)f(z−w) cancels the two w-dependent exponential factors. Apply sigma addition with u=z+t,v=w and use the preceding identity:
    f(z+w)f(z−w)
      = f(z)² (P(w)−P(z+t))s(w)²
      = f(z)² [f(w)²−X(z)s(w)²].                    (A)
Both outer expressions are entire in w for fixed z in U. Extend by continuity across the discrete lattice, so (A) holds for EVERY w, including w in Lambda. No P(w) evaluated at a lattice point in the intermediate formula. This is the exact scope of theta_add_mul_theta_sub 323–325.

At w=−t, (A) reads f(z−t)f(z+t)=−X(z)f(z)²s(t)². Compute the left side BEFORE normalizing: using s(z+2t)=−exp(2H(z,t)+2H(t,t))s(z) gives
    f(z−t)f(z+t)=−exp(2H(t,t))s(z)²/s(t)².
Consequently s(z)²=c X(z)f(z)² on U with c=s(t)^4 exp(−2H(t,t)), a single nonzero constant, not assumed to be one. Since 0 belongs to U, X(0)=X'(0)=0 and X''(0)=P''(t)=2 by RUN150 and the given g2 normalization. Compare the quadratic Taylor coefficients at zero: s'(0)=1 and f(0)=1 imply 1=c. Thus
    s²=X f² on U.                                   (B)

Differentiate (B) on U, then multiply by f and subtract 2s²f'. This gives the cancellation 2s(s'f−sf')=X'f³ without dividing by s or f. Using X'=2Y+aX and (B), obtain
    2G=(X'−aX)f³=2Y f³, hence G=Y f³ on U.          (C)
Division is only by 2 in C, never by 2 in a residue ring. In particular (B),(C) hold at z=0 even though s(0)=0. These are both outputs of the actual phiThetaCube_spec 342–350, with original hypotheses.

Two immediate actual downstream callers, without a new construction: multiply Y²+aXY=X³+X by f⁶ and apply (B),(C) to get G²+a s²fG=s⁶+s²f⁴. Entire expressions extend across the shifted discrete lattice by continuity (phiThetaCube_sq_add 354–356). In (A) put w=z, so f(0)=1 gives f(2z)=f(z)^4−s(z)^4 on U by (B), then extend both entire sides to every z (θ_two_mul 360–361). The cubic equation itself is the original CurveTheta 319–321 supplier, not an arithmetic integrality theorem derived by analytic continuation.

## Adaptive local navigation / retained obligations

Candidate 1: quotient s²/f² first, then identify P(z+t)−P(t) from its poles. This needs a fresh elliptic-function comparison and can conceal a zero denominator; backtrack. Candidate 2: reuse original sigma addition with z+t and w; once shifted exponent cancellation proves (A), update the remaining tasks to a single scalar c and derivative. Candidate 3: set w=z directly for duplication; initially this leaves Xf² unresolved, so use w=−t first. The nonzero shift constant follows from the same 2t automorphy already needed for evenness; recompute after evaluating the second Taylor coefficient and merge the two callers in the identical C,t,H context. Differentiate the identity before forming G, with no cancellation by a vanishing theta or sigma. This supplies both cubic and duplication using the same normalization. Preserve analytic foundation, automorphy, half-period, original cubic and arithmetic valuation suppliers; do not infer integral coefficients at p=2 from complex division.

No general O(N) proof-discovery claim; local adaptive source-level reasoning, not new full-graph URT execution. No new numerical regression (not a test of entire identities; manager prohibits repetitive local tests). Exact pinned source and manager/ledger/spine inspected; previous source identities used with stated domains, hand-derived product/chain and Taylor calculation above. Actual GitHub job-list reads for RUN109 46167991747, RUN119 46232195227, RUN132 46292558378: all 9 jobs completed/success, including primary jobs 141049807770,141250339798,141439291679. These are existing native receipts only, not validation of this human delta. No local Lean, rh_scan/rh_prune/rh_auto execution, new CI dispatch, source edit, dependency deletion or verified compression. Independent human assembly remains OPEN; A1/A2 still conditional; canonical editor intake 8415 words, accepted native comparator 76149 vs 81138 inherited, zero verified net subtraction. Preserve frozen endpoints and all archived variants.

RESUME HERE: at CurveTheta.lean 363–388 reconstruct multiplier_quadGen_mul, mul_mem_or_mul_sub_t_mem and multiplier_eq_canonicalMultiplier at the actual comp_mul_mem_sections caller, retaining d prime 7 mod 8, conjugate generator, lattice and isogeny degree/area hypotheses; first check manager/ledger for reassignment. HANDOFF editor/audit/integration/manager: audit this delta once and consolidate at original A-chain CM height/jet caller, not a new competing manuscript.
