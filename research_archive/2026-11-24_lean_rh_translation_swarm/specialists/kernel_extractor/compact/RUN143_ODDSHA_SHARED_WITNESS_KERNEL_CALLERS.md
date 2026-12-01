# RUN143 — one odd-Sha witness, two independent consumers, two live detector branches
1 December 2026. Actual pinned kernel-record query, not new Lean verification or a theorem replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, 04:12 manager 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70, live ledger 434b22303a08cc9421650619671fea274f28a9a1 and spine e21c3c8db51e9ef46ef717c689ca592e5404724d (13,539 whitespace words at direct intake; manager's earlier 13,123 is historical). Prior RUN142 theta retention complete, not repeated. Pinned sprint and lightning blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; five linked checkpoints, root AGENTS, protocol/queue/expansion consulted. Follow current manager's C1 assignment.

## Exact direct incidences (original literal Main, not alternate RUN132)
All named declarations and callers below have root_mask=3 (both riemannHypothesis and New.grh). V = value_constants, T = type_constants. Exhaustive direct explicit T/V reference query in the authenticated union, excluding self. No inferred proof deletions or claims about unqueried structural/projection paths.

| Supplier | Direct consumers and role |
|---|---|
| exists_length_shaOdd_le | exists_isFitFamily V; ribet_columns V; rowBudget._proof_3 V |
| rowBudget._proof_3 | rowBudget V; exists_isFitFamily V; ribet_columns V |
| rowBudget | exists_isFitFamily V; denominatorLe_rowBudget T+V; ribet_columns T+V |
| ribet_columns | denominatorLe_rowBudget V |
| exists_detecting_points_cocycles | exists_length_shaOdd_le V; exists_isPrimeTriangle V |
| exists_isPrimeTriangle | denominatorLe_rowBudget V |
| nsmul_component_eq_zero | exists_length_shaOdd_le V |
| exists_detecting_points_component | exists_length_shaOdd_le V |
| exists_kolyvagin_cocycles | exists_detecting_points_component V |
| sum_floorDiff_dvd | exists_detecting_points_component V; nsmul_component_eq_zero V |
| reciprocity_mod_ell | exists_detecting_points_component V |
| exists_jacobi_family | exists_kolyvagin_cocycles V; nsmul_component_eq_zero V |

All roles except the two rowBudget T incidences are exclusively V in the query. The exact declaration is global rowBudget, not Data.rowBudget (first query included the latter erroneously; resolved by a second narrow query). This is a named declaration versus elaborator-generated witness distinction, not a second mathematical witness.

Actual reverse paths (each arrow is the named consumer's V reference to the previous node):
- exists_length_shaOdd_le → exists_isFitFamily → Data.integral_forms_long → star_inequality → eventually_primeError_le_rpow → New.grh → riemannHypothesis.
- exists_length_shaOdd_le → ribet_columns → denominatorLe_rowBudget → exists_isFitFamily → same terminal suffix.
- exists_detecting_points_cocycles → exists_isPrimeTriangle → denominatorLe_rowBudget → same suffix, independently of odd-Sha.
- exists_jacobi_family → nsmul_component_eq_zero → exists_length_shaOdd_le, and exists_jacobi_family → exists_kolyvagin_cocycles → exists_detecting_points_component → exists_length_shaOdd_le.
- sum_floorDiff_dvd → nsmul_component_eq_zero and → exists_detecting_points_component. Both survive if only one proof is replaced. reciprocity_mod_ell and exists_kolyvagin_cocycles each have exactly one observed direct consumer, the large-prime detector; that does not establish their full exclusive transitive closures or license removal.

## Manuscript contract for the actual C1 callers
OddShaBound.lean:69–72 states one natural X≠0 with X≤2^(4(N+t+3)^27) classNumber(E), THEN for every prime l, coefficient ring O with PadicIntegerRing and enough roots of unity of order exp((Z/N)×), each e<t and every n, length_O(shaOdd l E O e n)≤addVal_O X. E is a CM number field embedded in Ω with image in cycloField N, N≠0. Fix the SAME chosen X_D for the admissible D. RibetElement:36–37 uses its padicValNat l in rowBudget; 134–135 and 205–206 consume its length conclusion; FitTwistsExist:44–49 consumes the global size bound on that chosen X_D in the aggregate budget. Choosing independent X_l or X_{l,O,e,n} cannot justify this aggregate step. The prime-triangle receiver (TrianglePrimes:31) requires its own uniform detector independent of this length statement, so do not replace the general detector by odd-Sha length.

The proof selects X=(∏_{0<e<t}Y_e)^(N+t+3)^20 · classNumber(E), Y_e=16 φ(N) X_e² (OddShaBound:73–79). Preserve e=0 separate (80–85); positive e uses the hΦ reconstruction identity after applying 4 X_e² to odd components only, with no division by 2 or φ(N) (86–119). Small-prime detection uses the general cocycle detector and cardinal guard; large-prime detection uses v_l(X_e)+1 points per component, with l>N+e+3, odd character and e>0. Distinguish normalized l-adic detector count from addVal_O length. Retain all original coefficient ring, local conditions and derivative-family hypotheses. ComponentBound:64–195 supplies the actual derivative family, :337–360 the floorDiff divisibility, :367–378 annihilation, :387–452 detection using reciprocity, Frobenius selection and decreasing induction. GaussSums:96–100 supplies the common Jacobi family including distribution, Galois covariance, outside-p units, valuation and archimedean unit properties; retain its remaining clauses. Do not assert its annihilator consequence implies the family or detector.

Adaptive choices: (A) local Ribet rewrite alone fails to remove the size-bound path; backtrack to one common witness contract shared by Ribet and fit. (B) merging detector and annihilator as if identical fails: the general detector remains independently live at TrianglePrimes, and floorDiff/Jacobi are shared by annihilator and large-prime detector. (C) use one quantifier-ordered X_D statement with separate size and local-length conclusions and one cited/proved general detector, then reference common floorDiff/Jacobi premises once where justified. This is the appropriate human compression seam for URT/editor, not a source patch. The explicit derivative-family existence and reciprocity remain unpaid human mathematics; do not hide them in a citation to the whole upstream proof. Keep zero native deletions. No new standalone alternate proof or modified live spine.

## Reproduction and actual checks
Artifact 15389471717, run 46437806433, retrieved from GitHub; ZIP SHA256 independently matched API digest 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5. job/job-result.json rc0 PASS, 559.76s; literal_main_receipt.json direct pin and two original roots, original_root_export_verified=true, human_assembly_verified=false, matched_candidate_replayed=false. Read original_statement_guard.log: LITERAL_MAIN_TYPES_AND_EDGES_OK, both roots exactly propext, Classical.choice, Quot.sound. union_summary.json 207754 nodes, 8738614 total edges, zero missing, mask histogram {3:207741,1:13}. Direct jobs API checked 46167991747, 46437806433, 46292558378: all nine completed success; no new native compilation.

Executed Python query: open ZIP job/outputs/literal/root_membership.jsonl.gz, map tuple(tuple(t) for t in row["id"]) to root_mask. Stream literal_main_union.jsonl.gz bytes and hash uncompressed data; for every record=="node", check ID in masks, compare exact structured target IDs (each dotted named component encoded ["s",component]) against type_constants and value_constants, exclude self. For project reverse BFS keep New, Lib, Main module prefixes, explicit T/V edges only, and traverse reverse from each target to the two root IDs. Found 207754 matching node/mask records, 37558 project nodes, 633354 directed project role incidences (T and V counted separately), raw SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb. First query elapsed 25.878s; second narrow exact-name correction rowBudget, rowBudget._proof_3, exists_isPrimeTriangle elapsed 7.434s. No re-export, no new axiom claim, no constructor-inclusive replacement audit. For second query compare target record's suppliers as well as reverse references; mask=3 for all listed. Root paths above use exact edges, not merely common module imports.

Pinned source blobs read: OddShaBound 71e1148ba135da7530abe211af57ba8a0d63f195; ComponentBound 61d0f229eda03e81c8d89372f05f7444ca45b09b; RibetElement 188eeb68d437bfa58bcc30042d4eee66c2111e18; FitTwistsExist da769eba595af2f883eed9b82dbd322a521aea14; TrianglePrimes b827965b6067ce391e85efd83fcc919fcd75848c; DenominatorBound 5889d96fe1a6ad7926e0df09a7d183232f91c534; GaussSums b242e0965fdabcf6a8dcc3da33511507bf8bd4bf. Reuse existing accepted human partial derivations and peer audits, not new mathematical tests.

RESUME HERE / HANDOFF URT, editor, manager: check the proposed in-place C1 replacement against the single X_D size/length contract and independent TrianglePrimes detector; preserve both derivative-family/annihilation branches and exact hypotheses. No repeated kernel scan without a changed candidate or new indexed target. Verified native source subtraction ZERO; A1–C3 OPEN; D/E conditional; ten-page proof incomplete. No O(N) general proof-discovery claim.
