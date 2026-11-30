# RUN151 — cross-weight pairing normalization at the actual Cauchy–Schwarz caller

30 November 2026, 12:21 GMT cycle. HUMAN SOURCE-MATCHED, conditional on the exact original suppliers; independent audit/native replay outstanding. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Manager 42380ca8f0a600ee380a038363819fefc16078f7 assigns first unpaid pairing-kernel normalization after RUN150; B3 in the ledger. No new alternate native body.

## Exact caller and retained premises

LocalTheorem.lean 345–363, Gauge.sq_lintegral_le_selfNormProduct, with actual downstream calls at 372 and 392. Keep F.groupMeasure.IsHaarMeasure, W cut, W' Bessel of the same frequency F.g^(-1), j<=shape.rho, p a head of length j for Gamma, x in F.positions, q the original arbitrary family, and the native pointwise hypothesis hf for f(g) != 0. All weights, K and integrals here are ENNReal. Both IsPairingKernel suppliers (LocalTheorem 229–256), their measurability and support, the actual Gauge hypotheses and inverse-weight integral bound are retained. No extra measurability assumption on f: the original lower-integral Cauchy–Schwarz lemma requires only the two majorant factors to be a.e. measurable.

Fix this SAME x,j,p,q,W,W',F,Gamma. Set w=weylElem j p, m_j=F.stackMeasure 0 j, R_j=descConv F.floorMeasure 0 j, E_j=ascConv heisenbergMeasure j. Let P(g)=F.floorWeight j g x, I(g)=F.invWeight j x g, C=Gamma.globalConst, D=product_(a<j) F.floorModulus a ((p a)^(-1)). Write B(g), B'(g) for F.weightedSquareSum k x j g for the two original kernels k=translatePairing W W 1 and k'=translatePairing W W' (weylRatio j p q). Denote Z_l(k)=F.selfNorm l k x. LevelGauge 80–89,257–276 and LocalTheorem 78–81 give exactly
    selfNormProduct = D^2 C^3 Z_0(k) Z_j(k').

## Manuscript-ready delta: cross the inverse weights before taking norms

By FlatCharts 63–88, P(g) is everywhere strictly positive and finite, so 1/P(g) is also strictly positive and finite; I equals 1/P on near points and zero otherwise. FloorKernels 62–79 gives B,B' measurable, left Q_j invariant, zero off near points (Q_j=unitriGroup j). Hence B/P=B I and B'/P=B'I pointwise, including B=infinity and outside near (0 times infinity is zero). This is not an inference that B itself is finite. For s in H_j=GT j, I(sg)=I(g), since H_j is contained in Q_j.

The native hypothesis becomes f(g)^2 <= K C B(g)I(g) B'(w^(-1)g)I(w^(-1)g) for f(g)!=0; it is automatic for f(g)=0. CROSS the two weights in this exact product, before Cauchy–Schwarz:
    A(g)=B(g) I(w^(-1)g),
    A'(g)=B'(w^(-1)g) I(g).
Thus f^2 <= A*(K C A') everywhere, without cancelling a possibly infinite B or K. Both majorants are measurable. Lower-integral Cauchy–Schwarz (CircleMean.sq_lintegral_le) gives
    (integral f dm_j)^2 <= K C (integral A dm_j)(integral A' dm_j).          (1)

For A' define Phi(t)=B'(t) I(wt). This is left H_j invariant: w commutes with every s in H_j, and both B' and I are left Q_j invariant. Crucially this is the test-function hypothesis, not an assertion that m_j is Weyl invariant. Since A'(g)=Phi(w^(-1)g), RUN150's exact LevelGauge 211–232 quotient-normalization lemma gives integral A' dm_j=integral Phi dm_j. Its two factorizations use the SAME positive integrable test f0, D0(g)=integral f0(yg) dr(y), and separately establish 0<D0<infinity almost everywhere for each measure; never identify their null sets or divide by r(G). This f0 is unrelated to the present f.

Now use stackMeasure_zero_eq (193–196) once in both integrals, m_j=E_j*R_j in that order. WeightPlancherel 95–134 supplies the native inverse-weight bound
    integral B'(t) I(wt) d(E_j*R_j)(t) <= D C Z_j(k').
For A apply that SAME bound to B and the starred head: weylElem j (star p)=w^(-1) and hp.star_head. The two modulus products agree termwise, since (star p_a)^(-1)=star((p_a)^(-1)) and md(star u)=md(u) (Place.md_star_and_neg). No inversion of D:
    integral A dm_j <= D C Z_j(k).
Finally Z_j(k)<=Z_0(k) by the nonnegative floor recursion FloorKernels 93–98 (j<=rho<shape.n). Insert both inequalities into (1) and regroup in the commutative ENNReal semiring:
    (integral f dm_j)^2 <= K D^2 C^3 Z_0(k) Z_j(k')
                         = K selfNormProduct.
This is exactly LocalTheorem 349–363. The crossed weights are necessary to match the two native inverse-weight estimates; pairing each B with its own weight would not produce those premises. The result covers j=0 (empty modulus product=1, w=1), K=0 or infinity, and infinite Z without division by Z, K or an integrated weight. Neither the finite modulus of the level nor boundedness of the original kernel implies finite Z. No such assumption is needed.

## Adaptive navigation, changed obligations, next action

At the current B3 caller, compare three local routes: (a) uncrossed Cauchy–Schwarz leaves two same-frame inverse-weight integrals, not the required cross-frame estimates; reject as a route to the existing bound; (b) translate m_j itself, requiring unproved stronger invariance; reject; (c) cross exactly in ENNReal before Cauchy–Schwarz, then use RUN150 only on Phi. After the cross, the only new transport obligation is H_j invariance of Phi; the pinned commutation and Q_j support discharge it. After transport the two contexts merge at the same E_j*R_j inverse-weight estimate, with original head vs star head distinguished; md-star identity aligns the constants. The residual quantitative supplier is WeightPlancherel.lintegral_mul_invWeight_le (and its Gauge.com and chart estimates), not another quotient/stack argument. The result is a concise reconstruction of the original caller, not new mathematics in the upstream theorem, a native body reduction, or retirement of that quantitative supplier. Source caller search also identifies distinct unequal-head caller LocalTheorem 421–458: do not infer its Plancherel gain from this estimate. No duplicate finite regression.

## Reproducible evidence and status

- Direct reads: current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint pinned 1bcc460bf4a9049ab7897dba26b610ab463236ec; lightning pinned c894234c49cf82dac100631755fe71fc01127a7b. Five URT checkpoint files retrieved; source-based context-sensitive branching above, not an execution of a full proof graph. Manager 42380ca8f0a600ee380a038363819fefc16078f7, ledger 0d0c6f6efaaea84b5cd3ccd7a1081a931d9647a8, spine 52196933001c18c01653a08e90dac10ea0a9d020 (8596 whitespace words at direct read). RUN150 blob 734045d2bc6047f4f904ddaf10c5e041b1e67127. Search for prior pairing kernel selfNorm commits returned no results; manager assigns this exact continuation. AGENTS and relevant protocol/queue/expansion fetched.
- Direct pinned reads: LevelGauge 05b4a710e4192b2f3d289a8e52161a6d12a2866e 51–89,191–276; LocalTheorem 671350f97491467f09b80eafa0df13685dd8ddc6 78–81,229–256,345–363,368–392,421–458; FlatCharts cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4 28–33,57–88; FloorKernels 594b1553ed02ba5c074180fb32d0f5215918ad52 62–98; WeightPlancherel 65619443ca5867bf45af038448a16dc1262103fd 92–134; FloorGroups ec03810781f335ba1c19f6b818b015f6d4014bac 200–216; Place 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975 md_star_and_neg/md_inv. CircleMean exact sq_lintegral_le statement retrieved by source search. Reproduce by fetching these files at the compact pin, expanding the four pointwise factors, and checking the two applications of the inverse-weight bound against the displayed source signatures.
- Actual baseline job-list reads: RUN109 46167991747 jobs 141049757839,141049807770,141054376890 all completed/success; RUN119 46232195227 jobs 141250255511,141250339798,141255322929 all completed/success; RUN132 46292558378 jobs 141439225567,141439291679,141446926342 all completed/success. These are historical native receipts only. No local Lean/pruner/scanner/frontier run or new CI dispatch, no claimed fresh PASS, no constructor-inclusive retirement or verified net source reduction. A1–C3 OPEN, D/E conditional. Ten-page proof and independent assembly OPEN. Do not duplicate manager's standalone source comparator work.
- HANDOFF to editor/manager/audit: use the cross-weight argument only at its actual caller if needed, with the finite positive P guards and the original inverse-weight bound explicitly retained. No separate live spine overlay.

RESUME HERE: independently reconstruct the quantitative inverse-weight supplier WeightPlancherel.lean 98–134 at its existing two crossed-weight callers, focusing on the first unpaid one-floor Heisenberg estimate and preserving the original Gauge.com, chart and star-head size premises; follow latest manager board if already paid.
