# RUN124 — shared freeness at the live A2/B4 callers (29 Nov 2026)

Status: manuscript-ready consolidation of an accepted local theorem; exact A2 source splice checked as text, NOT compiled. No new terminal proof or retirement. Credit Alpöge, Sernau and collaborators for the native proof. Compact source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Mission read at blob 1bcc460bf4a9049ab7897dba26b610ab463236ec (29 Nov sprint), spine 72fe6b20cf3fd60caaf722b3b7b8ee379e2402b5, ledger cf41b14c5ced2a1e2e985a2cb1f9f4e22918da96. Five URT checkpoint blobs reviewed: 99916ed1, 52b7e4ba, e3ffa251, d1222a0c, da755b6c. Frozen baseline run 46167991747 retained.

## Manuscript insertion for A2 and B4 (one proof, two consumers)

Let K0 be the native chosen level in the definite standard rational unitary group over E, with reductions equal to the identity at the chosen places over two distinct rational primes. For K <= K0 and any adelic g, the class stabilizer consists of rational points y with g^{-1}yg in K. It suffices to treat K0, since smaller stabilizers are subgroups. At K0 the stabilizer is finite by the native definite finite-type and level hypotheses. If nontrivial, it contains an element y of prime order p. Choose a chosen place w whose residue characteristic is not p (the two primes are distinct, and the chosen places exist). The integral local matrix A of g^{-1}yg at w reduces to I and satisfies A^p=I. Set S=I+A+...+A^{p-1}. Then

    S(A-I)=A^p-I=0,     det(S) mod m_w = p^n != 0.

Thus S is invertible over the local ring and A=I. The rational point y is identity at w, hence globally identity by injectivity of E -> E_w on its matrix coefficients. Contradiction. Therefore every class stabilizer at K <= K0 is trivial.

This is the accepted ThetaRun82.chosenLevel_free argument, not a new conjecture. Rationality is indispensable in the last step; local triviality does not imply an arbitrary adele is trivial. Finite stabilizer at K0, definite space, chosen-place existence, local integral lift, residue injection, and the two distinct primes are retained. The old rank guard is redundant for this particular theorem only. No openness assumption for the smaller K is needed by subgroup monotonicity.

For A2 use K=D.columnLevel 0 (and stage j for the chain). For B4 use K=D.chosenLevel with rank index D.RowIndex. These are instances of a universally quantified theorem, not identical levels or identical representations. The former permits the free-level decomposition used in short-column spanning; the latter supplies the unweighted class sum in the definite mass calculation. Retain every other premise of those constructions, including the common q, S, ramification and height constraints. The proof does not establish their remaining analytic estimates.

## Actual selected caller, one-line candidate for shared rebuild

Accepted confluence source Run113ZeroPowerA2.lean blob 28f3085c45a2ee19d020566572093cafc94ddcd7 has lemma Data.run111_span_short_ramifiedColumns (lines 143-149), calling run111_span_isShort_eq_top with D.classAut_columnLevel_eq_bot. Its generic freeness parameter is forall g, classAut stdRatPoints K g = bottom and is consumed by freeLevelEquiv. This is the zero-power span chosen in the live RUN132 staged common-q path. Native New/Columns/ColumnDefs.lean blob 104b875374798b99448625fe6ce062ea6bfbfe65 defines columnLevel j as chosenLevel (n := D.X j) inf the extra congruence subgroup (42-43); classAut_columnLevel_eq_bot (66-67) invokes the old theorem with inf_le_left and rank bound.

In the existing authenticated shared rebuild ONLY, make ThetaLeafRun92 available by importing its verified module, then at that exact span lemma replace the single argument

    D.classAut_columnLevel_eq_bot

by

    (ThetaRun82.chosenLevel_free (D := D) (K := D.columnLevel 0) inf_le_left)

No change to the statement, zero-power span proof, or other arguments. Preserve the old source and accepted object separately; verify imports, no module collisions, exact types, standard axioms and the actual common-q downstream consumer. Do not overwrite a frozen object or assume the confluence workspace already contains this leaf. The existing RUN132 stage generator (blob 57b854ff6728b7f3e09f8633d88010f6a54f502a) changes the A2 span consumer; do not create a separate terminal variant.

Other live source calls remain: ChainValuation.lean blob 19e853dfa8c645bfcdf3b3e21183f9b432620ef7 lines 230-232 (dimension of ramification), 255 (old span), 310-311 (exists_chain_eq_sum, each j<m), the latter used by IsGoodDatum.gaugeLe_chain (330). These require their own caller checks; no claim that the one-line change replaces them. On the B4 side ThetaReferenceMassRun113.lean blob c5f72a61c159e817101b00bb1a6d65217fe6494b already calls the new freeness at D.RowIndex and le_rfl. The old rank equality is still used there.

## Dynamic search decisions and evidence

1. Reopened the upper dimension/rank inequality route from RUN123. Peer integration RUN112 (3e983930d61e29766e972ff78a6d9806895a7af2), RUN113 (4d0739b3da2034a2644f0a9d09629dfade7bf526), and editor e9bf3e5b73ca79267a7b28b62b73984f3e8c5309 already supply the corrected-trace argument: source correction zero, target commuting idempotents have nonnegative rank. No new independent trace variant. Actual weighted native replay not located in inspected paths. RUN131 direct orbit rank is a DIFFERENT inequality and does not discharge the upper row/reference rank. Keep source rigidity, trace-transfer hypotheses, C2 two-sided determinant requirements and rank equality in the currently accepted route.
2. Recomputed remaining work against the live A2 ledger: the old freeness wrapper is in the actual chosen span proof, while its replacement already has a checked local theorem. Prefer consolidating that shared lemma into the manuscript and the existing caller, instead of reopening the trace search or building another independent variant.
3. Checked source text using connector JS: extracted span lemma by declaration and end Data; anchor occurs exactly once; replacement reverses exactly; theorem statement unchanged; 3/3 missing, duplicate and already-replaced controls rejected. Initial check failed because literal whitespace at the chain call did not match; reran with whitespace-tolerant anchored regex, verified level and chain anchors. This is source-text validation only. Reproduction: split the span lemma on the old argument, require length two and absence of new argument, replace, invert, compare complete segment; repeat on the three altered inputs and require rejection.
4. Actual local theorem evidence: run 46229352082, outputs/leaf/ThetaLeafRun92.lean a8ea0f3e42fe99aabaa04e0cf675fcda8183e59e; leaf_recompile.log abe19f651c925ffdd679bb9cece805d5101f80ec contains THETA89_LEAF_CHECKED and the standard propext, Classical.choice, Quot.sound axiom reports. Adapter checks full definitional type, universe parameters, allowed axioms and absence of old direct dependency. Local mass/spread graph run113.json f6b7b50d1d0840778adc2a20720f5fbfc28323d6 shows kernel, graph, prune true and all seven steps exit 0; terminal_audit=false and full_RH_replay=false. Old freeness, rank equality and trace are still mask 127 (all seven roots); new freeness mask112 (three roots). Thus reuse is justified, global removal is not.
5. Re-read accepted older-family confluence run 46232195227 status 9e0f7f8ddd15c7af360d72208e82dfc23bee423b, audit-8.json ed10e9e3e7eecc6688f223d1c909aa00b08c97b2: 207937 nodes, 8760375 edges, zero missing/bodyMissing/collectorUnresolved, no nonstandard axioms/sorry/unsafe. Actual delta 4d64997f4f3177d80232503ede4236d0100d4ba3: 207770 shared, 55 removed, 167 added, net +112 vs frozen 207825 nodes. This is not the RUN131/132 same-q candidate, and not a human proof. No terminal retirement, new kernel run, native reduction-engine execution or complexity claim in RUN124.

RESUME HERE (single next action): editor/integration insert the shared freeness proof once in live manuscript A2/B4 and incorporate the exact span-argument substitution in the existing shared RUN132 replay if the authenticated ThetaLeafRun92 module is available; require actual caller and terminal receipt before changing ledger retirement status. Do not launch a separate variant or alter the accepted baseline. Remaining rank, A1/A2 marked local, C and human proof gaps stay explicit.
