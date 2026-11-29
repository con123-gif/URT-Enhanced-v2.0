# URT 50% sensitivity stress test — not proof compression
29 November 2026. Follow-up to e768e931b9966bf9f6abab7a293aff537d45952d. Actual local execution on authenticated graph artifact 15296324961, compact pin 72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau and collaborators. Retain verified native endpoint and current consolidation priorities.

Extended the existing theorem-body gate dominator sweep to stop when at least half of original reachable declarations are disconnected, maximum 40 iterations. Same four endpoint wrappers excluded, structural/type edges preserved. Standard dominator analysis, adaptive maximum hypothetical loss; not a demonstration of the original URT algorithm or mathematical least resistance.

Actual results: 207906 original reachable declarations, 8758341 edges, 161780 gates, ten BFS controls pass. Initial scan incl parsing 22.463s, total 36.273s (one run), 25 hypothetical cuts, 104462 original declarations disconnected (50.2448%), 103444 still reachable. No new Lean proof or theorem verification, no actual reductions claimed.

| Step | Gate | Additional disconnection | Cumulative |
|---:|---|---:|---:|
| 1 | sphericalCompat_of_odd | 33567 | 33567 |
| 2 | Data.dep96_relative_C | 8921 | 42488 |
| 3 | Data.ramifiedColumns_fill_rows_run122 | 11096 | 53584 |
| 4 | Data.run126_a2_b4_family | 7791 | 61375 |
| 5 | Data.finrank_rows_ne_zero_run122 | 7175 | 68550 |
| 6 | exists_eq_principalIdele_mul_norm | 6591 | 75141 |
| 7 | Data.iotaAtLevel._proof_3 | 3643 | 78784 |
| 8 | Data.abs_mainHeight_add_remainder_le | 3383 | 82167 |
| 9 | Parameters.relDifferent_spec | 2244 | 84411 |
| 10 | CMLattice.chowla_selberg | 2171 | 86582 |
| 11 | Data.instFiniteComplexSubmoduleElemFormERowIndexTypeKernelParamWPrincipalForms | 1545 | 88127 |
| 12 | _private.Mathlib.Algebra.Category.ModuleCat.Biproducts.0.lequivProdOfRightSplitExact'._proof_6 | 1522 | 89649 |
| 13 | Parameters.exists_isJetConjugate_generator | 1488 | 91137 |
| 14 | Complex.integral_boundary_rect_eq_zero_of_differentiable_on_off_countable | 994 | 92131 |
| 15 | Space.toAlgForm._proof_3 | 901 | 93032 |
| 16 | Space.isForm_ofAlgForm | 1446 | 94478 |
| 17 | ThetaKernel.liftBilin._simp_2 | 1779 | 96257 |
| 18 | Space.exists_isThetaFunctional | 1472 | 97729 |
| 19 | integral_gauss | 1372 | 99101 |
| 20 | pairThetaKer._proof_4 | 1022 | 100123 |
| 21 | entireL_ne_zero_of_primeError_le | 959 | 101082 |
| 22 | Algebra.WeaklyEtale.instOfEtale | 821 | 101903 |
| 23 | PeriodPair.derivWeierstrassP_sq | 704 | 102607 |
| 24 | exists_data | 710 | 103317 |
| 25 | isPolar_primeError | 1145 | 104462 |

Interpretation: important mathematical suppliers are not redundant simply because their proof bodies dominate large dependency sets. In particular this stress test also cuts the analytic criterion, admissible-data existence and polar transform; it does not prove or replace these results. The numbers count declarations, not source lines or mathematical proof length. An arbitrary body cut amounts to an unproved premise until replaced. High hypothetical loss is neither a proof of dispensability nor an effort estimate. Use the early cuts as sensitivity targets only; do not turn them into axioms, edit verified code, divert specialist schedules or repeat expensive builds. For actual reduction compare full dependency closures including all replacement bodies against the same native baseline, require Lean kernel acceptance and original theorem type, unchanged standard axioms and no sorry/circular endpoint. Also report source LOC separately and compare with standard compiler dependency pruning. The accepted B4 transport remains a better low-risk target than this hypothetical sequence.

Reproduction: take full_urt_circuit.py from prior local run, extend four-step loop to 40 and break on 2*remaining<=original or no positive gain. Local executed script SHA256 71b45bad37e63efcb265042db4f10d3f01501d320adb8580445cd5576412f4fb; result JSON SHA256 e4ca2f1e1b9ed6a84f9499b6f4d41fa5b0da37ec617f7e09b84c3d3cdf309193. Files themselves are local, this commit records the result. No native compilation in this run.
