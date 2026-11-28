# URT verified-root cut audit — 28 November 2026
Actual graph calculation, not proof of replaceability. Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators. User wants the ten-page human proof, not just a valid source-based integration.

Downloaded actual GitHub Actions run 46167991747 artifact 15272791896, ZIP SHA256 5a58a52ba6f329e71b488951204e706e15c7d4af52cf1975ea551e853ea04750, and streamed joined_root_graph.jsonl.gz from ZIP. Decompressed graph SHA256 047578a68f9006c70646450d82317b04d50664b6f90d24caabc0f3fe2f257ae1 matched saved receipt. Local Python/orjson: typed Lean names interned; union every type/value/constructor/parent/mutual/quotient/projection/literal and recursor rule edge. Verified exactly 207835 graph declarations, 8753140 unique per-owner edges, no missing nodes; terminal urt_native_zeta_line closure 207825 matches native receipt. Mathlib 160624, Init 9335, New 11814, Lib 25707, other 345. Counts are declarations not lines or human theorems.

Method: for each chosen cut theorem, suppress its value_constants, value_literals, value_projections only, retaining its type and structural edges including recursor rules. Traverse terminal closure with all other edges unchanged. Difference from 207825 measures existing dependencies that become unreachable in this counterfactual, NOT actual proof deletion; replacement would need to prove same theorem, may reintroduce dependencies, and counts overlap. No assumed theorem inserted into Lean. This is a prioritization calculation, not a proof shortcut.

| Body-cut interface | Exclusive lost reachability | New/Lib subset |
|---|---:|---:|
| star alone | 83203 | 32529 |
| family + row positivity + squared C | 68469 | 27959 |
| family + row positivity | 8522 | 6809 |
| squared C | 8137 | 5904 |
| c2_exists_isFitFamily | 4853 | 3587 |
| family alone | 2668 | 2195 |
| both height ratios | 2560 | 1990 |
| reciprocal height | 1893 | 1397 |
| lift-volume ratio | 1889 | 1393 |
| ramifiedColumns_fill_rows | 1797 | 1439 |
| Fits.exists_translate_finrank_comap_le | 1734 | 1390 |
| short_forms | 1476 | 1086 |
| crude_rows | 576 | 531 |
| sum_le_of_positive_type | 489 | 386 |
| energy_fixingSet_le | 432 | 350 |
| enough_forms alone | 12 | 6 |
| abs_mainHeight_add_remainder_le | 7 | 7 |
| row positivity alone | 2 | 2 |

Critical insight: family cut alone removes 2668; family plus positivity removes 8522 because old filling has shared live paths. Cutting a single theorem or optimizing an already small estimate will not remove the shared machinery. Combined A/B/C cut is an opportunity, not evidence that its underlying mathematics is redundant. Aim for a direct proof of the governing inequality; preserve the verified native root and all premises. For RH only the modulus-18480 specialization is already prepared (RUN50/RUN82) and may remove some generality; its quantitative reachability benefit has not been measured here. Next: use the actual graph to identify shared suppliers of the family/positivity pair and C fit-twist branch, then pursue shorter conventional replacements with exact original-type or justified weaker-interface Lean proofs. Do not equate graph sizes to page counts, mathematical necessity or progress percentages. No new Lean execution in this audit; verified existing root still retains deep original A/B/C.