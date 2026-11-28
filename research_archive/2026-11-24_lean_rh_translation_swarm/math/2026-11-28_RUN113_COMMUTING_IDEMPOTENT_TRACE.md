# Math lane — RUN113 commuting-idempotent trace equation

28 November 2026. **Generic Lean certificate; actual compact trace caller
replay pending.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators
and Claude. Compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## Root-reachable equation

Integration RUN113, commit
`2671a13223b25b6953883deb385e709431be78a4`, uses the corrected trace
identity to compare the same source and reference spaces that feed
`Data.referenceLiftRank_run113`, `exists_isFitFamily_weighted_run113`, and
`Data.finrank_rows_le_mass_weighted_run113`.  Its remaining algebraic sign
step is termwise: the target correction is a sum of products `A_i B_i`,
where both factors are idempotent and commute.

Cancel before taking any norm or real part:

\[
 (AB)^2=A(BA)B=A(AB)B=A^2B^2=AB.                         \tag{1}
\]

Thus `AB` is itself a projection in the algebraic sense, with no
self-adjointness premise.  Mathlib's image/kernel splitting gives the one
decisive equation

\[
 \boxed{\operatorname{tr}(AB)=
   \dim_{\mathbf C}\operatorname{range}(AB).}             \tag{2}
\]

The right side is a nonnegative natural number cast into `ℂ`, hence
`Re tr(AB) ≥ 0`.  Trace linearity then yields for every finite correction
set `F`

\[
 \boxed{0\leq\operatorname{Re}\operatorname{tr}
   \left(\sum_{i\in F}A_iB_i\right).}                     \tag{3}
\]

This is exactly the sign used after RUN112's corrected trace equality.  It
does not claim that the whole correction sum is idempotent, and it does not
require pairwise orthogonality between distinct summands.

## Premise reduction and source trace

The executable theorem assumes only:

- a finite complex module;
- `A_i²=A_i` and `B_i²=B_i`;
- `A_i B_i=B_i A_i` for each individual index.

It does **not** assume Hermitian operators, positive semidefiniteness,
pairwise commutation, trace positivity as an axiom, or equality of source and
reference ranks.  In RUN113 the factors are respectively the common spectral
projector `(p * π q)` and the represented central tuple idempotent.  Their
individual idempotence and commutation remain native caller obligations.

Exact prepared source:
`integration/2026-11-28_WEIGHTED_COMMON_TRACE_RUN113.lean`, commit
`2671a13223b25b6953883deb385e709431be78a4`.  Native retained sources are
`New/Trace/GoodFormTransfer.lean` blob
`464999652ab3053d94e62b0da003053ed5820d41` and RUN112's prepared corrected
trace core blob `3e983930d61e29766e972ff78a6d9806895a7af2`.

The checked generic equation does not establish RUN113's common projector,
local label correction, source vanishing, trace identity, or exact native
caller elaboration.  It closes only the independent finite-dimensional
algebra between those premises and the required sign.  C1/B4/RH remain open;
original and reduced dependency graphs are preserved.

## Verification

The companion file was executed against the pinned local Mathlib cache:

```text
/workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lake env \
  /workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lean \
  .../2026-11-28_RUN113_COMMUTING_IDEMPOTENT_TRACE.lean
exit 0
all four named declarations: propext, Classical.choice, Quot.sound
```

The executed certificate SHA-256 is
`749748f325125d7f1e9bcb9e23bb3dd30d3043b0bba8e12fe015875d10e9b1d6`.
There is no `sorry`, `native_decide`, custom axiom, trace-positivity axiom,
or RH theorem.

The first probe already checked (1), (2), and the single-term sign, but the
finite aggregation failed because this Mathlib pin has no declaration named
`Complex.sum_re`.  The unresolved goal was exactly the difference between
`Re (∑ z_i)` and `∑ Re z_i`; no mathematical sign premise was missing.
Rewriting through the existing real-part linear map `Complex.reLm` and
`map_sum` repaired the exact statement and produced the exit-0 result.

No compact-module or constructor-inclusive graph PASS is inferred.

## RESUME HERE

Compile RUN112's `corrected_trace_run112`, then RUN113's weighted trace file
in the authenticated compact trace cache.  On success require (2) at each
actual correction term, exact original-statement bridges for both fit-family
and row-mass callers, standard axioms, and constructor-inclusive old/new
graphs.  **Single next action:** native-check the weighted RUN113 file after
the corrected trace module and stop at its first actual diagnostic.
