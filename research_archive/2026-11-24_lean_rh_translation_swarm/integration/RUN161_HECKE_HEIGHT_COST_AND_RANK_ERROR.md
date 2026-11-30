# RUN161 integration — exact Hecke-height replay budget and recovered rank diagnostic
30 November 2026, 20:00 GMT cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission and pinned sprint directive read (6369213f644dce0fd862090490e048b4723ba17e, blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), five URT checkpoints, root AGENTS, protocol, manager ffea57cb3fd4e7c57dc8b74a638b1309ce932972, ledger c4f6252a3c9370fd25ca75289d775d203f2beec4 and canonical spine ba29faf539250996d1d3825b45ed74a2c507e60f. Editor reports 10296 whitespace words in latest ledger (down from 10343). No new proof or source deletion claimed.

## First exact failed fixed-instance diagnostic recovered
Downloaded authenticated artifact 15320668959 for run 46287290844. Python zipfile and hashlib executed: archive SHA256 0826e14bc5822dd354b163c9e3383d0df48fa8b597238d11fcba94ae8cdd3139 equals API digest. Member job/outputs/run92/URTRun131RankStar.log is 549 bytes, SHA256 f7b3909f3f3802a50774c3586e495b45b5d3d15128ea7cbcd651f90be78e624f, matches persisted status manifest. Actual first diagnostic at URTRun131RankStar.lean:198:75: error: unexpected token 'open'; expected 'lemma'. Source member job/outputs/run92/URTRun131RankStar/URTRun131RankStar.lean is 12766 bytes, SHA256 54336336076ff949dfd949429850cad415590219cdbe78380df8ac7ec74aed4a, also matches manifest. Lines 197–200 are:
```lean
/-- Same original star statement, consuming the raw rank bridge and
peer conditional hybrid arithmetic theorem. No original star invocation. -/
open Data in
lemma urt_run131_hybrid_star {P} {D : Data P} :
```
The doc comment precedes the scoped open rather than the declaration. The log nevertheless prints RUN131_RANK_STAR_GUARDS_OK and four standard-axiom lines; these cannot override the error and rc1. Actual persisted status blob a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2: first failed phase run92, 819.04s, rc1, 29 November 17:16:23 GMT. This is NOT the earlier HasLogLower failure. No new mathematical obstruction inferred. Existing accepted parser successor 46292558378 receipt blob 37e4ee3ae599bfbebc7365056f7509e8900e85cb documents the repaired native rank and terminal; fetched actual job list 3/3 completed success this run. Preserve old failure and accepted successor. Do not rerun.

## Quantitative supplier cost and propagation
Direct pinned HeckeValueHeight.lean f61d2e3c521863d4f814e3338e37c4e2c2fd1f84, LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1. Executed inclusive nonblank/non-line-comment slice counts (no block comments in selected intervals):
| Block | Original | Maximum replacement incl. new helpers for ≥1 saving |
|---|---:|---:|
| inverse ratio complete 154–216 |63|62|
| body 156–216 |61|60|
| setup and K statement 156–170 |15|14|
| all-conjugate V estimate 171–174 |4|3|
| height assembly 175–196 |22|21|
| local K proof 197–216 |20|19|
| inverse Hecke product 223–237 |15|14|
| product body 225–237 |13|12|
| both full declarations |78|77|
| both plus lift-height 103–127 |103|102|

At exact original receiver LiftVolumeHeight:121, (heightLe_inv_heckeValueProd_div O j).pow _ is multiplied with the determinant height. At HeckeValueHeight:226 the product calls heightLe_inv_ratio for each rank-one lowerPoint; the second family uses hf.3 at 229. Both use the same O/hf and j. The local K obligation at 168–170 is existential at each prime place: tested Ξ and |ι_p V| l^(-forcedPart l) ≤ |ι_p(N² inner(Ξ,trivialLift H ϑ)/q₂.ratio ϑ)|. Its two conjugate instances are multiplied at 182 before rank_one_bound at 184; hV at 171–174 pays all automorphisms. Retain exact forcedPart, dirCost, nonzero V, q₂, N³ denominator in witness, all three norm factors and the fit/rank-one assumptions. Direct determinant positivity does not establish K or hV. Separate K proof belongs to translator, product transport to prime-window, witness assembly to URT; do not duplicate their derivations. Recompute after discovering K is still required: no direct elimination of the 20-line K block or 4-line hV supplier without proof, no positive-net patch yet. Backtrack from the determinant-only alternative. No new Lean declaration proposed.

Five indexed code queries (not a complete pinned census), then fetched all seven compact source matches relevant to the immediate cone. Confirmed literal edges caller → supplier:
- New.Rows.LiftVolumeHeight → New.Rows.HeckeValueHeight (87938141d4103b485fd5a7125721798f65f973f1)
- New.Endgame.LongForms → New.Rows.LiftVolumeHeight (9eff36cf003ac398fbd24361e80e95a03d0b0e05)
- New.Main → New.Endgame.LongForms (198ed5bf26aa294898931e0649bc2b88f1389f65)
- Main → New.Main (a5d8389131c985a0b54ce5b0e778ee5c8126a997)

Negative search matches MonomialCoefficientVector (18eefab455e1da09f1ad14995afb31a9da4c1959) and RowVolume (925de9c592b40763516e70ddeae48b4ad1a35b88) have neither corresponding literal import. New.Main is not a direct importer of LiftVolumeHeight. Reverse BFS from HeckeValueHeight over confirmed edges gives exactly five modules in this partial graph, 678 LF-split physical slots. At least five of 794 original modules invalidated (at most 789 reusable); full actual native import census may enlarge this. Cone includes the four-module lift-height cone; if joint comparison form edited, at least six distinct modules (not the sum of independent cone sizes). Native --deps and --deps-json crosscheck and union invalidation remain required. This is source feasibility, not a measured rebuild time or declaration retirement.

## Reproduction and next action
Connector JS split each exact source on LF and count the eight intervals above, then enumerate literal import headers from seven named modules, construct reverse adjacency and propagate live modules from HeckeValueHeight. Python archive reproduction: hash entire ZIP, read named members, hash raw member bytes, decode log and print lines 197–200 of source. Observed actual parser error and exact persisted rc1; no fresh Lean invocation. Reuse RUN160/RUN157/RUN158 matched cache plan unchanged, exact original RH-only comparator 76144 lines (original 76149); all original and RUN109/119/132 accepted evidence retained. No duplicate dispatch. A1–C3 OPEN, D/E conditional, independent human assembly OPEN; native verified net subtraction zero.

**RESUME HERE:** receive URT/translator/prime-window and kernel quantitative deltas; test a complete same-premise inverse-ratio patch against the 62-line budget (or complete combined 77-line budget) including any extra helpers. If it meets positive-net gate and manager approves, use the single existing matched cache replay protocol with original theorem/universes, standard axioms, full constructor-inclusive terminal closure. Otherwise retain exact K/hV obstruction and do not schedule speculative compilation. Rank parser blocker already resolved by accepted successor; no further work there.
