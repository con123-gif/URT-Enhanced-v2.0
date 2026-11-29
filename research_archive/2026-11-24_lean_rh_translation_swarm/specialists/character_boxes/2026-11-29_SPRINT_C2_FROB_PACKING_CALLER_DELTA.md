# C2 sprint — one numerical Frobenius packing budget at the actual coefficient caller
29 November 2026, 19:40 GMT cycle. Source-matched conditional human derivation; no new native module or claimed source deletion. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read sprint directive at 6369213f644dce0fd862090490e048b4723ba17e, latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 78602f4facea78dd060d45b9f37e4fea82a5234f, ledger d7b8232b3dd458d476d3a40a54a7c4a1678f7469, spine dc38c9ff578c4d6b0a3ed78b00aa6f476f7a49da, five URT checkpoint excerpts and previous depth-coefficient delta. Follow manager's exact DepthPairs assignment; no duplicate build or overlay.

## Manuscript insertion at Data.exists_isFrobPacking, DepthPairs 34–92
Fix the SAME n and admissible D as depth_indicator_jet. Write w_sigma=nominalWeight sigma, A=a/x1, W=a/x, B2=b2, c=ceil(60b/k), R_sigma=(max(n_sigma-c,0)+1) rising factorial c, D_sigma=2 v_p(R_sigma), and omega=(1-chiK(d,p))/2. Assume p prime nonsplit, w_sigma<=n_sigma<=w_sigma+x^42. Keep the actual scale premises (p>=13, A>=x^42+1, B2>=A, n_sigma<=2b, c>=x^42). Let E be positive odd exponents or all positive exponents if p=d, t_e(sigma)=placeOfInt(-p^e)*sigma, and U_e=(w_sigma/p^e-w_{t_e(sigma)})_+. Thus F_sigma=omega sum_{e in E} U_e and F_p=sum_sigma F_sigma. Let L=F_p+sum_sigma D_sigma, rho=nonsplitWeight(d,p), S=1/(p-1).

**Large p, k<p (inert by the native bound d<=k).** Put u=t_1, i_sigma=1, m_sigma=max(n_sigma-c,0), z_sigma=floor(m_sigma/p), y_sigma=min(n_{u sigma},z_sigma). The native size estimate z_sigma<=c follows from n_sigma<=2b and c>=60b/k. There are no positive odd j<1. At t the unique incoming possible y is y_{u^{-1}t}<=min(n_t,c), while p y_t<=max(n_t-c,0). Hence admissibility including n_t<c. For the valuation, n_sigma<=m_sigma+c implies
    v_p(n_sigma!) <= v_p(m_sigma!)+v_p(R_sigma)
                  = z_sigma+v_p(z_sigma!)+v_p(R_sigma)
                  <= z_sigma+D_sigma.
The final inequality uses z_sigma<=c and c! | R_sigma (binomial divisibility for rising factorial). Since m_sigma<=w_sigma, n_{u sigma}>=w_{u sigma}, z_sigma-y_sigma<=U_1<=F_sigma (inert omega=1). Summing gives the first native alternative, sum(v_p(n_sigma!)-y_sigma)<=L.

**Small p, p<=k.** Put u=placeOfInt(-p). On odd exponents t_e=u^e; do not use this identity for even exponents at p=d. Use a directed arrow sigma -> u^e sigma precisely when 0<e<s (native s), e odd, p!=d, and both places thick. Native three_term and the nonidentity power guard N at DepthPairs 60–65 prohibit two positive distinct exponents i<j<=2s with thick sigma,u^i sigma,u^j sigma. Indeed the two ratios have commuting powers j and i modulo 2^s, so three_term forces the first ratio to be identity, excluded by the native order/scale guard. Keep this order guard, not three_term alone. Nor can a ramified t_e connect two thick places: placeClass_of_thick and ne_d_of_placeClass_eq at 18–22 exclude it. These are the precise group/number-theoretic premises here.

Each source has at most one arrow. If two different arrows share target t, write i<j for the two lengths (equal lengths force equal sources); then the longer source, shorter source and t occur at exponents j-i and j, contradicting N. If an incoming arrow reaches a source of an outgoing arrow, concatenate to get thick places at exponents i and i+j, again contradict N. Thus incoming and outgoing arrows are mutually exclusive and each target has at most one incoming. For the stronger IsFrobPacking exclusion, suppose y_sigma,y_tau nonzero and odd j<i_sigma with u^j tau=u^{i_sigma}sigma. Then tau=u^{i_sigma-j}sigma is thick at an intermediate positive exponent, impossible by N. No assumption that the shorter j is itself an assigned arrow is needed.

Set i_sigma=e and y_sigma=floor(n_sigma/p^e) if an arrow exists; otherwise i_sigma=y_sigma=0. Every positive y requires odd i and inert p. At a source, p^i y<=n_sigma; at a receiving thick t with no outgoing arrow, y_sigma<=n_sigma/p^i<= (W+x^42)/p<=W<=n_t, using A<=W, x^42<=A and p>=2. At any other place the incoming sum is zero. This proves all packing conditions even if an arrow has zero multiplicity.

To pay the valuation budget, use the original scale estimate (DepthPairs 76–77)
    2(B2+A) <= c/(2 p 2^e)  (0<=e<=s).
For the tail use n_sigma<=2b, p>=4, p<=k, c>=60b/k and the native magnitude k^2<=2^s (k log upper 5 logX+3, 2^s=m^22 with m log lower logX/2-2, and native logX>=50). For e>=s, 2bp/c<=k^2/30<=2^s<=2^e, so n_sigma/p^e<=c/(p 2^e). For each active e<s:
- if an arrow exists at e, n_sigma/p^e<=y_sigma+1;
- otherwise source or target is thin (including p=d by the class guard); for thin source n_sigma/p^e<=A+x^42<=2A, and for thin target n_sigma/p^e<=U_e+A+x^42<=U_e+2A.
The scale estimate dominates 1 and 2A. Consequently the single pointwise inequality for all active e is
    n_sigma/p^e <= U_e + 1_{e=i_sigma} y_sigma + (c/p)2^{-e}.
It is also valid with left and U_e zero outside active e. Sum over e>=1 and multiply by omega. Inert omega=1; ramified omega=1/2 and y=0. The native geometric identity hasSum_live_inv_pow then gives
    (S-rho)n_sigma <= F_sigma+y_sigma+c/p.
No loss from counting active exponents; the full geometric error sums to c/p. The squared rising factorial pays this and the additional 4B2: c!|R_sigma, hence
    D_sigma >= 2 floor(c/p) >= 2c/p-2 >= c/p+4B2,
since the e=0 scale bound gives c/p>=4(B2+A), A>=1. Thus
    (S-rho)n_sigma+4B2-y_sigma <= F_sigma+D_sigma.
Sum over sigma for exactly the second native alternative. Do not apply the inert first alternative to the ramified case. This proves the scalar packing interface with the native group/order and magnitude suppliers retained. In particular this is not a proof of existence of the thick set or its three-term property.

## Adaptive route and evidence
At actual packing target, first try the large-p single-step allocation: capacity and factorial remainder merge at the same c. Cannot reuse that allocation for p<=k because z<=c is no longer guaranteed. Backtrack to native short thick arrows, where the three-term restriction eliminates conflicts. Recompute residual: only a geometric scalar error remains; the existing squared rising factorial pays it plus 4B2. Merge both cases at the exact original disjunction, propagate to the already recorded 12-copy depth coefficient argument. Do not select a new n or normalization t, claim any kernel-dependency retirement, or add a standalone alternative module. This is human exposition, not O(N) general proof discovery or measured source reduction.
Direct pinned source inspection:
- New/Curve/DepthPairs.lean d53a0d9e22baa06916be8cc331c4394340483e3e, lines 14–16, 18–22, 29, 34–92; next caller 101–106.
- New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b, localAsk, forcedPart, hasSum_live_inv_pow.
- New/Data/Weights.lean 8749d68da003347685ca36817b32cafda51a3a6a, nominalWeight_mem_Icc and nominalWeight_add_le.
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834, 33–37, 105–109, 133–134.
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e, placeClass_of_thick, m/k/2^s magnitude instances.
The native power/order lemma and deep theta paired coefficient construction remain source suppliers; no independent derivation of the underlying place-order lemma in this run. No new Lean or finite-model tests executed. Direct read of RUN132 persisted status 0113addfc38a85722c7e958cffa2fbde04e62dbb reconfirms pass rc0 at 18:24:03 GMT; read integration's actual acceptance report and manager's independent audit summary (208027 terminal declarations, 8775954 edges, six roots). This run did not re-download or re-audit graph bytes. Original RUN109/RUN119/RUN132 retained; human C2 and overall RH reconstruction OPEN. No new CI dispatch; subtractive RUN133 owned by integration.

RESUME HERE: inspect actual exists_hasLargeSplit_of_pairs (DepthPairs 101 onward), specifically derivative induction and unique lowest term in the six-copy packing construction, preserving the actual theta normal form, residue coefficient and valuation. HANDOFF editor/manager: insert the two-case numerical packing proof at the existing depth coefficient supplier, retaining original order guard and scale inputs; no new competing route.
