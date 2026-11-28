# RUN116 — exact RUN113 hybrid-index diagnostic repair

28 November 2026, MATH lane. **Native Lean and the six-root constructor-inclusive dependency audit pass.  This proves the generic index junction and its conditional C consumer; it does not supply the missing local scalar hypothesis and does not prove RH.**

## Exact live inputs

- Compact source pin: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Mission / spine / obligations blobs read at the start and before publication: `c894234c49cf82dac100631755fe71fc01127a7b`, `9740bf583d9b0ea854700851f76b41035b6c0d4b`, `ff05be6e277abc5f9b955c52e1577d8712f0a86e`.
- Mandatory lightning checkpoints: `99916ed1a2060ab6df89ed2c5e98304e71e887e3`, `52b7e4ba0f017c3a381cfa300db940b6cbe514bc`, `e3ffa2510895ddfda715a50fed35d11c9a1d5352`, `d1222a0c4b223842a4364dae820ff8caf80e2aee`, `da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.
- Verified native endpoint baseline: Actions run `46167991747`.  No endpoint theorem was imported as an RH shortcut.
- Original failed RUN113 source: `integration/2026-11-28_URT_HYBRID_INDEX_JUNCTION.lean`, Git blob `3bdaf685073ebd25d5d6459452b4a500eadccb8e`; original Actions run `46182273174`.
- Accepted RUN115 arithmetic bridge: source commit `437acb0b549d2fe9ea1b46942a29035cde27746c`, Actions run `46183189242`.  It remains a separate scalar-budget theorem and is not silently treated as the missing local supplier.

## Dynamic least-resistance trace

1. The current spine asked for an exact RUN113 replay after its three concrete compiler diagnostics.  RUN112 was not reopened because a peer repair already exists under `audit/` and has not yet supplied an accepted receipt.
2. The exact four RUN113 theorem statements were copied unchanged into the MATH lane.  The local determinant was unfolded with `simp [W, A]`; the ambiguous determinant theorem was fixed as `Matrix.det_smul`.
3. The first repair tried to expose the coerced determinant product with `rw [map_mul, norm_mul]`.  Actions run `46187812941` actually failed after 191.27 seconds because the expression was `ιₚ ↑(u.det * v.det)`, so the rewrite could not see a direct mapped product.  This failed route is preserved at `compute/rh-compact-urt-hybrid-index-diagnostic-repair-20261128/` and was not called a pass.
4. Resistance was recomputed from that exact diagnostic.  RUN113 had already demonstrated that `simp [map_mul, norm_mul]` normalizes the coercion; its only remaining mismatch was the order of the two exponential factors.  The second replay therefore restored that normalization and added only `mul_comm`.
5. No branch was retired before the terminal audit.  The accepted source blob is `c6ca847357c5bb9db54507afaa646ea1910213b7`; its SHA-256 is `ce0483194b3af2fa12601b1e3bc51d32bb13dbe530e14f7dd83f5118aca65eb8`.

## Exact proved interfaces

For a `Data P` object, all original quantifiers and local integrality hypotheses are preserved.

1. If `y : Fin n → D.rows` has `IndexLe y a` and `z : Fin k → D.rows` has `IndexLe z b`, then the reindexed concatenation

   \[
   \operatorname{Sum.elim}(y,z)\circ\operatorname{finSumFinEquiv}^{-1}
   \]

   has `IndexLe` at `a+b`.  At each prime and twist, the proof uses the block diagonal matrix `fromBlocks u 0 0 v`.  Reindexing both rows and columns preserves its determinant, so the local determinant lower bounds multiply; its two block rows reduce exactly to the two original integrality witnesses.

2. If every finite prime set satisfies `sum e(l) ≤ B`, and each local place supplies one scalar `c` with

   \[
   e^{-e(l)}\le \lVert\iota_p(c)\rVert
   \]

   that makes all `k` tail rows integral, then the scalar diagonal matrix `c • 1` proves `IndexLe z (k*B)`.  Its determinant is `c^k`, hence its norm lower bound is the `k`th power of the scalar inequality.

3. Combining 1 and 2 gives the exact two-stage bound `a+k*B` on the concatenated family.

4. The unchanged conditional C consumer converts any independent family of size at least `(1-4/b^2) rowDim`, its squared-covolume bound, and an index budget `δ ≤ c*rowDim*budget` into

   \[
   m\,\mathrm{remainder}
   \le 4\,\log B\,\mathrm{budget}+4x^{99}+2c\,\mathrm{budget}.
   \]

   The difficult cancellation occurs at `rowDim`, not at the family size: `d-n ≤ 4d/b^2` is combined with the native crude bound `-h ≤ b^2 x^99`, leaving `4d x^99`; positivity of `d` then permits division.

## Reproducible verification

- Accepted source commit: `1e19743e809512ed6148e2f3d75ec64e1a015fcc`.
- Actual Actions run: [46188318028](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46188318028), job `141113193588`.
- Persisted status: `pass`, return code 0, wall 588.44 seconds, at `compute/rh-compact-urt-hybrid-index-diagnostic-repair2-20261128/status.json`.
- All four declarations compiled; the guard `RUN116_HYBRID_INDEX_REPAIR_GUARDS_OK` was observed.  Each declaration's exact axiom report is `propext`, `Classical.choice`, `Quot.sound`.
- Compiled object SHA-256: `bad15d1688008f89e6a634de109999f910c2352be32b25d4cb833ee6d9e71199`.
- Six-root union: 206,902 nodes, 8,688,496 edges, zero missing.  Every per-root audit exited 0.  The repeated scan would visit 1,012,458 nodes; this is evidence for shared graph traversal/caching only, not an O(N) theorem about general proof discovery.
- The terminal two-stage root contains `Data.urt_indexLe_join`, `Data.urt_indexLe_scalar`, `Data.urt_indexLe_two_stage`, and `Data.IndexLe`.  `New.grh` and `riemannHypothesis` have mask zero.  Old family suppliers are absent from the relevant repaired roots; they remain present in their own comparison root and are not deleted.

## RUN118 follow-on — accepted pointwise scalar supplier

After RUN116 passed, the already-prepared audit replay of RUN112 was allowed to run without duplication.  Audit run `46188869067` actually failed after 224.8 seconds at one identifier: `norm_apply_le_norm` was unavailable at the coordinate estimate in `Data.urt_scalar_diag_gauge`.  The mathematical inequality needed there is the Pi supremum projection

\[
  \lVert v_i\rVert\le \lVert v\rVert,
\]

available in the pinned environment as `norm_le_pi_norm v i`.  RUN118 changed only that identifier and preserved all five theorem statements and the other four theorem bodies.

The first RUN118 queue attempt, run `46190096680`, stopped in 0.04 seconds at the source-drift guard: the locally generated file had one extra trailing blank line beyond the final unchanged theorem body.  The byte-level comparison showed identical headers, identical pre-gauge prefix and identical mathematical suffix; only that final newline differed.  Removing it produced source blob `001b342b3e7b40156ae21fa129ee5fa96d66371e`.

The second replay [Actions run 46190387839](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46190387839), source commit `9edd48f2a8f1c9266812d4a10310dc078baee425`, is actual `status=pass`, return code 0, wall 388.47 seconds.  Its exact checks are:

- five exact source headers, four unchanged non-gauge bodies and four rejected mutation controls;
- all five declarations compiled: `Data.urt_tableau_weight_sum_le`, `Data.urt_scalar_diag_gauge`, `Data.urt_scalar_diag_integral`, `Data.urt_fourier_integral_move`, `Data.urt_fourier_scalar_cap`;
- every declaration and every graph root uses exactly `propext`, `Classical.choice`, `Quot.sound`;
- compiled object SHA-256 `d7782ed998f4e4d4e8d53dba0658770cd4d4c559a69e7bb22649437ff3c0a33d`;
- six-root union: 125,083 nodes, 4,063,172 edges, zero missing, every per-root audit exit 0; the naive repeated scan would visit 742,221 nodes;
- the old determinant supplier remains present in its control root but is absent from every scalar root; `one_determinant`, `integral_forms_long`, `star_inequality`, `New.grh`, and `riemannHypothesis` are absent from every scalar root.

Mathematically, RUN118 now proves the exact local sequence needed by the two-stage route: each tableau coordinate weight is at most `f*a`; an inverse diagonal level shift can be repaired by the common scalar `N^(f*a)`; the repair preserves the integral lattice; the native Fourier integrality move can be iterated; and after `j` steps the single scalar `N^((j+1)f*a)` makes the whole Fourier iterate integral.  This removes the old determinant sum from the scalar tail only.  It does not delete or replace the determinant prefix.

## Still open

- RUN118's pointwise scalar supplier and RUN116's generic junction have passed separately, but their exact common Fourier-tail instantiation has not yet been compiled in one environment.
- RUN115's accepted weighted aggregation has not yet been instantiated with the exact source `allowedLoss`/`log p` objects and fed into RUN116's finite-set `he` premise.
- Original A1--C3 human obligations, original/reduced graphs, and all terminal closure requirements remain live.  This checkpoint is not an RH proof.

## RESUME HERE

Build the smallest joint module containing the accepted RUN118 scalar declarations and RUN116 junction, then prove the exact source adapter from `Data.urt_fourier_scalar_cap` to the local scalar premise of `Data.urt_indexLe_two_stage`; instantiate RUN115's weighted cap with the literal `allowedLoss` and `log p` only where the source quantifiers match.  Replay that adapter with a constructor-inclusive terminal graph.  Do not reopen the modular orbit-rank branch, retire the determinant prefix, or claim RH closure before this exact joint replay passes.

Credit: Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the compact source and prior derivations; Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex, for this repair and audit.
