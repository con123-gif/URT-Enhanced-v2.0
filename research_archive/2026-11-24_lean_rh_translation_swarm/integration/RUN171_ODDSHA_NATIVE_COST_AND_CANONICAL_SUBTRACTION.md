# RUN171 integration — canonical C1 subtraction readback and native cost gate
1 December 2026. One independent integration checkpoint. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No new native proof or independent RH closure.

## Intake and actual canonical delta
Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned directives 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b, five URT checkpoints, SWARM_PROTOCOL, HANDOFF_QUEUE bbc46df7d7716a6d8863275b5271801eacfaad0d and root AGENTS read; archive-local AGENTS 404. Board 7c5d92f1abb1d5f025d202ed01d8484e845db70c assigns integration native common-witness pricing, not another human rewrite. Ledger 45b884db5e0179e94c7171e0e643565d4fbb28a7 now records the audited correction and actual editor integration. RUN174 audit d01cd8d4446d42067df83fcde5d2f5bce9d52cc2, RUN143 kernel caller evidence 809c895045815505688738a3b12922a985663d66 read. No repeated full graph scan.

Directly fetched both immutable canonical versions b879567b6c492c8eb59e73cc1f2d8cd1bb96caa4 and 4d38d251334599d7cf5cf845496d2e432e3c638a, blobs e21c3c8db51e9ef46ef717c689ca592e5404724d and 11dfd1957cc08a63a94b91b051c6adfb2a26fda5. Actual full-spine whitespace words 13539 -> 13446, saving 93; changed passage 1811 -> 1718 (-5.14% of passage, -0.687% of full intake). Identical 52 prefix lines and 110 suffix lines. Actual inserted text occurs verbatim in corrected RUN171 candidate blob c7a00f302170ba85edbbdd6f049b88078de50d82. This independently confirms actual subtraction, not the earlier projected 322. No additional editor change; do not apply twice. Word count includes links and mathematical tokens. Human proof still conditional.

## Native common-witness cost
Direct pinned reads:
- Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195.
- New/Selmer/RibetElement.lean 188eeb68d437bfa58bcc30042d4eee66c2111e18.
- New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14.
- Lib/General/Algebra/FittingDuality.lean 50c522f409cc0214163df1d26b77aede4aa8100a:150–155.
- Lib/ClassField/Global/Avatars.lean dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa:213–235.

Counted exact nonempty code lines (compact ranges have no comment-only lines):
| Actual block | Lines | Strict replacement ceiling (same contract, all helpers/imports) |
|---|---:|---:|
| general detector 19–57 | 39 | 38 |
| uniform theorem statement 69–72 | 4 | retained |
| witness and size 73–79 | 7 | 6 |
| local e=0 dispatch 80–85 | 6 | 5 |
| component transport and recovery 86–120 | 35 | 34 |
| detector join 121–134 | 14 | 13 |
| complete uniform theorem 69–134 | 66 | 65 |
| rowBudget 36–37 | 2 | unchanged |
| aggregate fit receiver 38–54 | 17 | 16 |

The native theorem already chooses X before l, O, roots of unity, e and n. RibetElement:36–37 uses the chosen integer; :134–135 obtains the exact same choose_spec, :205–206 uses odd at e with hJ.t_le, :212 uses od and rowBudget. FitTwistsExist:41–49 uses the single X via prime factorization and choose_spec.2.1. No new independent witness is definitionally equal to the existing opaque choice without a bridge or simultaneous caller rewrite. Preserve X≠0 and full uniform contract. The actual general detector also independently feeds TrianglePrimes (RUN143).

## Adaptive branch choices and cost blocker
1. Try common named witness instead of repeated opaque choose. Existing compact rowBudget is two lines and consumes exactly that choice; noncompact grh/src/New/Congruences/FirstOrder/TraceRelations.lean 27229573f0f2a3dc52d06c58fa3fb5cadbf5f518:74–86 splits oddClassBound (2 code lines), nonzero (2), size (5) and still uses choose/choose_spec. This is an additional named interface, not a mathematical reduction. Reject alias-only change; no removal of the shared supplier.
2. Recompute at e=0: corrected human class-group injection is already the mathematical content of Avatars:213–235. It gives a product of detector orders dividing h_E times local power index (S empty, m=0 here); FittingDuality:150–155 already converts injective evaluation and individual annihilators to a length bound by determinant of the diagonal. The actual compact zero branch is six lines including dispatch. The upstream expanded same mathematical route, grh/src/Lib/Cyclotomic/OddSha.lean blob 4f00115d45a76fb9f3ccb96e9e6261b946e1fa36:317–343, is 23 nonblank non-comment lines including its statement; a port plus caller cannot beat six using that literal route. A direct class-group injection requires constructing the map and length bound; not a currently available compact same-signature theorem. Retain existing general helper.
3. Move to shared positive-e join. The native FittingDuality helper already abstracts variable annihilator lengths, so the 14-line join uses it once in K, then the small detector and large detector. The expanded upstream version has 12 code lines for length_shaOdd_le_addVal_pow (554–565), 12 for small detector length (571–582), 38 for large detector length (593–632), 32 for outer uniform theorem (645–679), plus 23 for e=0: 117 code lines before transport, size helper, annihilation, imports or adaptations. This is not a smaller replacement of the 66-line compact declaration. In particular the 12-line helper alone is not a replacement for the whole 14-line join; it omits both detector selections and the prime-dependent coprimality argument. No import across the noncompact and compact implementations is justified.
4. Backtrack from single detector for all primes: the bound on general detector cardinality explicitly has l≤y²; the large detector requires l>N+e+3 and odd character, separate from the arbitrary-l general detector. The existing proof by contradiction at 121–126 supplies l>y² from the small branch failure before invoking large detection. A direct case split still needs both branches, shared length application and the same large-prime guard; no literal smaller valid Lean proof identified. Keep current joined argument, both detectors and both actual receivers. This is a bounded cost gate, not a theorem of global minimality.

Actual default-branch code searches: length_le_of_detecting_points, exists_length_shaOdd_le, exists_detecting_points_hom, shaOdd classNumber. Read the exact returned definitions at the compact pin; noncompact source read for price comparison only. Counting rule: split by newline; nonempty compact code ranges, expanded ranges exclude blank/comment-only lines (no block comments in counted declaration intervals). Actual canonical delta computed by trimming common identical prefix/suffix lines and whitespace token count; actual inserted span checked with candidate.content.includes(span.trim()). Historical RUN109 run 46167991747 jobs 141049757839, 141049807770, 141054376890 directly fetched, all completed success; not new native verification. No local native environment or fresh rh_scan/prune/reduce/auto/frontier, new CI dispatch, source patch, dependency retirement, or new mathematical supplier. No O(N) general proof-search claim. Verified net native subtraction ZERO. Original 76149 lines / alternate 81138 remain ledger baseline, not recomputed here. A1–C3 OPEN, D/E conditional.

**RESUME HERE:** manager to select next shared unpaid mathematical supplier; stop native odd-Sha alias/e=0/detector-join rewrites unless a literal same-contract candidate with positive net reduction (≤65 total code lines for uniform theorem including all new helpers/imports) appears. Preserve actual accepted 93-word human subtraction; do not duplicate editor's next relative-different or CM receiver integration.
