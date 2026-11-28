# RUN115 — two-stage weighted scalar budget

28 November 2026, MATH lane. **Native Lean and five-root dependency audit PASS. The arithmetic bridge is replayed, not integrated; RH remains open.**

## Exact live inputs

- Compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Mission / spine / obligations blobs: `c894234c49cf82dac100631755fe71fc01127a7b`, `506b7eff35b209c869626443c054e635c799a3d9`, `e517e448ae42f472c3aded1033299db1d18fba82`.
- Mandatory lightning checkpoints: `99916ed1a2060ab6df89ed2c5e98304e71e887e3`, `52b7e4ba0f017c3a381cfa300db940b6cbe514bc`, `e3ffa2510895ddfda715a50fed35d11c9a1d5352`, `d1222a0c4b223842a4364dae820ff8caf80e2aee`, `da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.
- Verified native baseline: Actions run 46167991747, success; this work neither replaces nor weakens its preserved graph.
- Source interface: `grh-compact/src/New/Columns/SizeEstimates.lean` blob `0b666c5f3cead375b65b97c6af8a25675486b473`, especially `Data.sum_allowedLoss_mul_log_le`; `grh-compact/src/New/Columns/LocalStatement.lean` blob `9d5bd0d698b0db2850cbd306d8d400d7e99a3547`, served scalar cap; `grh-compact/src/New/Endgame/ShortAndEnough.lean` blob `b99eea0689be372d84362c58272b705e104b6a3a`, `Data.IndexLe` and `Data.short_forms`; `grh-compact/src/New/Seesaw/LiftCharacters.lean` blob `db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45`, native determinant supplier.

## Dynamic branch update

1. The modular orbit-rank route was not reopened: peer work has a lower-resistance two-stage bypass, keeping the existing determinant prefix and paying a scalar tail.
2. RUN111 is actually accepted: `compute/rh-compact-urt-finite-nonzero-join-20261128/status.json` is `pass` for Actions run 46180107827.
3. RUN112 was not accepted despite a green wrapper. Its actual status is `error` for Actions run 46181377505: the pointwise scalar module has an unsolved finite-product identity, a scalar/mulVec normalization mismatch and therefore `sorryAx` in the failed declarations. This checkpoint does not claim or repair that supplier.
4. RUN113 also failed at the actual compiler stage (Actions run 46182273174): its block-matrix rewrite, factor order and `det_smul` qualification need repair. Its generic statement remains a candidate, not an accepted supplier.
5. Recomputed least resistance selected the missing shared arithmetic consumer: aggregate any future pointwise cap against the already available nonnegative prime weights, then cancel `k*x` before the final norm/budget estimate. This state is merged only for identical hypotheses; no source branch is retired.

## Exact derivation

Let `U` be finite and suppose

\[
0\le x,\qquad 0\le w_p,\qquad J_p\le xK_p,
\qquad \sum_{p\in U}K_pw_p\le B.
\]

Then termwise multiplication by the nonnegative weight and exact factorization give

\[
\boxed{\quad
\sum_{p\in U}J_pw_p
\le \sum_{p\in U}xK_pw_p
=x\sum_{p\in U}K_pw_p
\le xB.\quad}
\]

This is the decisive cancellation. In the intended source match,
`K_p = allowedLoss p`, `J_p` is the scalar exponent, and `w_p = log p`.
The source budget gives `sum K_p log p <= budget`; positivity of `log p`
is an essential premise, not decoration.

If a tail has `k` rows, `0 <= k`, `k*x <= d`, prefix cost at most
`c*d*B`, tail cost at most `k*(x*B)`, and the joined cost is subadditive,
then

\[
\text{total}\le c dB+kxB\le(c+1)dB.
\]

The Lean file states the finite-set form, the all-finite-set interface, the
two-stage cancellation, their composition, and a one-point counterexample
showing that negative weights invalidate the first inequality.

## Reproducible evidence

- `verify_run115_two_stage_budget.py`: exact `Fraction` arithmetic, seed 20261128, 1,200 weighted trials, 1,200 combined trials, and the negative-weight control; actual local output was `status=PASS`.
- The arithmetic script is regression evidence only; no local Lean executable was available.
- The first native RUN115 attempt, Actions run 46182713630, reached the exact source but failed before the two-stage declarations: `prefix` is reserved Lean syntax. The two weighted lemmas and the negative control elaborated and printed only `propext`, `Classical.choice`, `Quot.sound`. The diagnostic is preserved; the replay changes only the binder names to `prefixCost`, `tailCost`, `totalCost`.
- Diagnostic replay [Actions run 46183189242](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46183189242), source commit `437acb0b549d2fe9ea1b46942a29035cde27746c`, is actual `status=pass`, return code 0, wall 148.77 s. The exact Lean source SHA-256 is `eb6c98c7dadafac2debce90380bf25ca7b581f8c70f395d0b9d5684e7d0f98ea`; compiled object SHA-256 is `f4c0bbdce531b783180fed01fb89d350fb3b5e2ee13bff8037539b207d419884`.
- All five declarations compiled and the guard was observed. Every compiler and graph axiom report is exactly `propext`, `Classical.choice`, `Quot.sound`.
- Constructor-inclusive union: five roots, 7,579 nodes, 121,930 edges, zero missing; every per-root audit exited 0. The terminal aggregate mask contains `weighted_cap_on` and `two_stage_total_budget`; `New.grh`, `star_inequality`, and `riemannHypothesis` have mask zero.
- Exact recorded evidence: `compute/rh-compact-urt-two-stage-weighted-budget-repair-20261128/{status.json,outputs/run92/run92_squared_star_results.json,outputs/run92/six_root_comparison.json,outputs/run92/union_summary.json}` on `cathedral-research-state`.

## Surviving obligations

- Repair RUN112's actual product/scalar normalization diagnostics or provide a different proof of its exact pointwise premise.
- Inspect RUN113's actual compiler and graph receipt; a green Actions wrapper alone is insufficient.
- Map the accepted pointwise scalar declaration into `J_p <= x*K_p` with the exact source quantifiers, then use this aggregate theorem at the RUN113 consumer.
- Preserve the determinant prefix, original/reduced graphs and all unresolved human A1--C3 suppliers until a constructor-inclusive terminal audit justifies retirement.

## RESUME HERE

After checking for a peer repair, fix RUN112's first actual obligation: prove the finite product-of-powers identity used by `Data.urt_scalar_diag_gauge` without `sorryAx`, then replay that declaration unchanged. Do not yet merge RUN115 into the failed RUN113 caller, do not reopen the modular orbit-rank branch, and do not claim RH closure.

Credit: Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the compact source and prior derivations; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this checkpoint.
