# RUN159 integration — denominator matched cost and reverse-import gate

30 November 2026, 18:00 GMT cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint revision 6369213f644dce0fd862090490e048b4723ba17e (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec); lightning revision 915f23bed902066111065dbdf0c5c3342d15fb52 (c894234c49cf82dac100631755fe71fc01127a7b); five linked checkpoints fetched; SWARM_PROTOCOL and root AGENTS read. Manager board f4335e6be305c5701cc6f5f55588cc44d882ff71, latest ledger bf175b08ae4d2ff68950fb7b401d77b004074fbf and canonical spine 704360e15b419c81cc3e71a1dd01b40a3a94d5a4 (direct whitespace count 10413). This note is integration feasibility, not another proof variant.

## Actual local cost and unchanged consumers

Read the pinned DenominatorBound.lean blob 5889d96fe1a6ad7926e0df09a7d183232f91c534 in full. Reuse kernel RUN130 census (75868a0ac609f5d7dfc8a3cb7acf17b5c135ba50) and RUN131 source-range gate fa0a99036906b5538a1821b0f64cb7cd1a05e858. URT RUN159 commit 5085619d4435578c0e456fd540797ca0ddaac172 reports spread spectral tail unpaid, pivots to the same-context monic exclusion polynomial. Translator RUN162 4330144c2132006090a2f07abf5dd0ac9c9608a3 owns prime triangle/diagonal transport. Do not repeat either derivation.

The actual old local code budget (nonblank, noncomment lines; no multiline comments in these slices):
- 78–80: cp, three lines.
- 83: eigensystem split s, one line.
- 84–93: W, ten lines, generic regular normaliser.
- 94–97: choose theta,z',hθ,hz', four lines, including pointwise evaluation transport.
- 81: cyclotomic divisibility choice, one line.
- 78–97 total: nineteen code lines (82 is a comment).

For an exclusion-only change to save at least one matched code line, replacement cost plus ALL net additional lines elsewhere must be <=3. For joint cp/exclusion change (7 old lines), <=6. For the entire W/exclusion section (14 old lines), <=13. No candidate satisfying any gate has been supplied, and no lower bound on arbitrary possible Lean encodings is claimed.

The stable lattice proof at Lib/General/NumberTheory/StableLattice.lean blob 8165cdfad2f03d05b46757617472288d3c7276dc:78–90 indeed provides a simultaneous conjugator and charpoly transport. However, cp at the actual caller uses that existential *inside* the proof of a norm inequality; it does not expose a lattice or conjugator as a local hypothesis in scope. RUN159's human monic argument is sound at this interface conditional on the same stable lattice and coefficient inclusion. Native implementation must retain/recover that witness, transport the determinant of the finitely supported normaliser, construct the polynomial, prove the constant term is nonzero and export pointwise evaluations. Cannot count those as already elaborated just because cp uses the lattice theorem. The monic condition is not required by the receiver: OnePrimeTie.lean d161966411413f049b0ae5a6baee8fdd4bcc0a26:190–195 uses the valuation of the nonzero constant coefficient, and the original hθ/hz' suffice. Keep W's finite-family witness: theta itself is consumed by ribet_columns at 129–132 (RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18:122–132). hθ/hz' are consumed at 124–129. Changing polynomial changes the valuation budget but ν is chosen only afterward; no uniform bound or unit constant term is needed. Preserve both exact denominatorLe_rowBudget uses in FitTwistsExist:57 and 62 (general good lift and rank-one trivial lift). Neither caller becomes unreachable from local exclusion simplification.

## Confirmed reverse import path and cost decision

Direct exact import checks on five pinned modules, caller -> supplier:
- New.Selmer.FitTwistsExist -> New.Selmer.DenominatorBound, da769eba595af2f883eed9b82dbd322a521aea14.
- New.Endgame.LongForms -> New.Selmer.FitTwistsExist, 9eff36cf003ac398fbd24361e80e95a03d0b0e05.
- New.Main -> New.Endgame.LongForms, 198ed5bf26aa294898931e0649bc2b88f1389f65.
- Main -> New.Main, a5d8389131c985a0b54ce5b0e778ee5c8126a997.

Code search for the first two exact imports returned those two files, independently fetched at the pin. This is not a complete all-module scan. Reverse propagation from DenominatorBound reaches five modules (545 physical newline-split slots, including trailing empty entries). If only that module changes and the original import paths remain, at least five original modules must be invalidated/rebuilt; at most 789 may be reusable, not a guaranteed exact scope. The comparator projects the same literal RH root as RUN157. Native direct imports, generated declaration range map and cache checks remain mandatory; do not delete from a lexical search. Spread's previously confirmed minimum is nine modules, but a smaller rebuild cone is not evidence of mathematical savings.

Adaptive choice: raw spread spectral tail remains unpaid; backtrack to denominator. Check monic substitution against actual cp witness and theta receiver; merge only exact hθ/hz' conclusions, not their differing proof costs. Recompute resistance from graph hypothetical 2103 lost / 586 named to actual four-line exclusion cost. Reject scheduling a speculative monic overlay or retirement of W, and retain current native code. No positive-net candidate. Do not sum theoretical graph losses. No general O(N) proof search claim.

## Executed verification and reproduction

In connector JS environment, fetched five pinned source texts and executed 15 assertions: four exact import edges, four slice counts (78–97=19,84–93=10,94–97=4,78–80=3), W-univ invocation, hz' transport, both FitTwistsExist callers, theta receiver, hθ/hz' receiver, reverse closure size 5, and remaining exclusion budget (4-1-extra, for extra=0,2,3 gives 3,1,0). Reproduce counts by splitting on LF, using one-based inclusive slices, filtering blank lines and lines whose trimmed prefix is --; all these slices have no block comments. Reverse BFS on the four pinned import edges gives the five modules above. All 15 assertions succeeded. Direct job API lists for 46167991747,46232195227,46292558378,46437806433: each 3/3 completed success (12/12 historical jobs). Last is original cached export, not clean rebuild. No fresh native Lean execution, graph export, source deletion or candidate-specific closure audit. Original 76149 / matched 76144 code lines; verified net reduction zero. Current manuscript count increased to 10413 from 9796 (editor's audited local exposition, not compression); A1–C3 OPEN, D/E conditional, independent assembly OPEN.

**RESUME HERE:** manager to assign the next distinct high-gain shared junction (kernel census candidate Data.heightLe_liftVolume_ratio / actual exists_comparison_forms at New/Rows/LiftVolumeHeight:103–108) if neither spread nor denominator has a complete positive-net candidate. Integration should trace its actual common-fit caller and exact cost only after assignment, then use existing RUN157/RUN158 staging and native crosscheck for one approved candidate. Keep all four baseline receipts, no duplicate build, no protected workflow change.
