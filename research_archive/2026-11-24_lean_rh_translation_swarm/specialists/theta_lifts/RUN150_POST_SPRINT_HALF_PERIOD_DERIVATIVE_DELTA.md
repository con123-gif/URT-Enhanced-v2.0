# Theta RUN150 — one sigma identity pays the half-period derivative and CM scale

30 November 2026, post-sprint. Source-matched human delta, pending independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager 09:15 assignment (board blob 6a9d3fc8bee3679270e2c8ed3077d2504d5327dc), CurveTheta 49–62. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine f9a4e97ff848ae980ba0546fd0eb7bed354308e4, ledger 021216680c2d827422767917558f9952aec3c147; pinned directive revisions 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 and five lightning checkpoints read. Resume RUN149 03dd8206; do not repeat its finite matrix experiment.

## Exact source and common context

Lib/CM/Sigma/CurveTheta.lean blob cd276f383c2768ee6039051e407ecac800a7f0d7, 43–62: any period pair L, z outside its closed lattice Lambda. Put U=C minus Lambda, P=wp_L, Q=wp'_L, s=sigma_L, g2,g3 the original invariants. The original analytic suppliers give holomorphic P,Q on U, P'=Q there, and Q²=4P³-g2 P-g3 there (derivWeierstrassP_sq). SigmaFunction.lean blob 08de17d5fa2f0e4c4cbc61c22d99a85ec367294e, 112–135 and 150–183 supplies sigma entire, odd, s'(0)=1, zeros exactly Lambda and s'(l) nonzero at every l in Lambda. Keep the original positive Appell–Humbert lattice and canonical multiplier, degree-two span and cubic suppliers. These are existing inputs, not independently derived foundations in this delta.

## Selected derivation (manuscript-ready)

Fix v in U. The function F(u)=s(u+v)s(u-v) belongs to the degree-two theta space: multiplying the original two automorphy factors cancels the +v and -v exponents. The space is spanned by T and s², where T(u)=P(u)s(u)² on U and T(l)=s'(l)² on Lambda. Write F=A T+B s². At u=0, oddness and normalization give A=-s(v)². At u=v, F(v)=0 and s(v) nonzero give B=s(v)² P(v). Consequently for u,v in U,
    s(u+v)s(u-v)=(P(v)-P(u))s(u)²s(v)².
Differentiate in v on the open set U with u=z fixed, then set v=z. The left derivative is -s(2z)s'(0)=-s(2z); the right derivative is Q(z)s(z)^4 because the coefficient P(v)-P(z) vanishes at v=z. Hence
    s(2z)=-Q(z)s(z)^4.                                      (1)
Since s(z) is nonzero, Q(z)=0 iff 2z belongs to Lambda. No assumption that Q(z) is everywhere nonzero.

Differentiate the cubic on U, obtaining Q(2Q'-(12P²-g2))=0. At Q(z) nonzero, cancel immediately. At Q(z)=0, differentiate (1) on U, obtaining at that point
    2s'(2z)=-Q'(z)s(z)^4.
The left side is nonzero by the simple-zero property at 2z in Lambda. Thus Q'(z) is nonzero. Differentiate the product identity on U; at Q(z)=0 only the term Q'(z)(2Q'(z)-(12P(z)²-g2)) survives. Cancel Q'(z), not Q(z). Both branches give the same exact theorem
    Q'(z)=6P(z)²-g2/2,  z in U.                            (2)
No division at a zero of Q, no connectedness claim needed. Differentiation is over C, not after p-adic reduction. In particular at any nontrivial half-point t, Q'(t)=-2s'(2t)/s(t)^4 is nonzero. Equivalently, one can extend (2) by continuity from the dense complement of the half-lattice (countable set), since both sides are continuous on U; the direct argument is preferred because it also supplies the nonzero derivative for the normalization.

## Propagate to actual callers without another construction

At CurveTheta 216–222, RUN149's fourth-root scaling can use u^4=Q'(t)/2=(12P(t)²-g2)/4, now known nonzero directly from (1) and simple lattice zeros. Thus the separate global discriminant-nonzero theorem is not needed solely to show this fourth-root scale is nonzero in the human exposition. Do NOT retire that native theorem: it remains used in RUN148's valuation cycle and other source callers; no constructor-inclusive cut audit or Lean replay was done.

At CurveTheta 127 and 296–297 the very same Q(t)=0 gives translatedWpDeriv(0)=0 and g3=4P(t)^3-g2 P(t). At 313–315, put e=P(t), X=P(z+t)-e and Y=(Q(z+t)-a1 X)/2 for z+t in U. With g2=12e²-4 and a1²=12e, X'=2Y+a1 X and
    Y'=(6(X+e)²-g2/2-a1(2Y+a1 X))/2
      =1+3X²-a1 Y.
At z=0, X=Y=0 hence Y'(0)=1 (337–338). This is the actual normalized formal-parameter caller and shares the very same derivative theorem with the representative existence. Keep the original exact shift and off-lattice hypotheses and the normalized CM fields. No new scaling or theta function is introduced.

## Adaptive navigation and verification

First candidate: differentiate cubic and cancel Q globally. Rejected at half-points, precisely the current target. Second candidate: prove nonvanishing on a dense open set using the sigma zero locus and extend analytically; legitimate but gives only (2), not the explicit nonzero half-period derivative needed by RUN149. After (1), re-evaluate the common local obligations: differentiating it pays Q'(t) nonzero using the already required simple-zero lemma; then one derivative of the product identity supplies (2) at the missing points. Merge the two pointwise branches in identical L,z,U context, then propagate to the normalization and formal-parameter equations. No separate discriminant estimate in the local scaling step; global discriminant retained. This is local source-matched adaptive deduction, not a new execution of the full URT graph engine or a proof of O(N) general discovery.

Reproducible evidence: exact pinned file reads above (SigmaFunction 112–135,150–183 and CurveTheta 43–62,127,216–222,296–315,337–338); derive by ordinary product/chain rules and the original cubic. No numerical or symbolic regression claimed this run: no finite experiment can discharge the analytic premises, and manager prohibits repetitive scalar tests. Direct GitHub job-list reads for RUN109 46167991747, RUN119 46232195227 and RUN132 46292558378 all nine jobs completed/success (run jobs 141049807770, 141250339798, 141439291679). These are the accepted existing native baselines, not verification of a replacement. No fresh native compile, rh_scan/rh_prune or graph audit performed; manager owns dispatch, no duplicate build. No additional Lean wrapper or actual dependency retirement. Original Main and independent human assembly OPEN; zero verified net native subtraction.

RESUME HERE: reconstruct the actual shifted theta relation at CurveTheta.lean 322–351 (theta_add_mul_theta_sub then phiThetaCube_spec) from the same sigma addition and translation multiplier, retaining z+t outside Lambda and the all-w extension across lattice points; explicitly track the normalization constant at w=-t before any division. HANDOFF editor/audit/integration/manager; canonical spine and ledger stay under editor ownership.
