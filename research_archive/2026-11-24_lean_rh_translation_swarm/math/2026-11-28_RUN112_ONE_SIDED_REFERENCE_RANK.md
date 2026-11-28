# Math lane — RUN112 one-sided reference-rank kernel

28 November 2026. **Generic Lean certificate; actual compact trace caller
replay pending.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators
and Claude. Compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## Root-reachable question

Integration RUN112, commit
`f33f9e7b24f676e06db9bc3f992ef1d96bc4575d`, replaces two-sided label
rigidity at the common maximal lift by the following pointwise one-sided
premise.  For source lift `j`, reference lift `j*`, and every occurring
label `q`,

\[
 \dim E_q(W_j)\leq \dim E_q(W_{j_*}).                     \tag{1}
\]

Its first exact consumer is `Data.support_to_reference_run112`; that result
then enters `exists_isFitFamily_reference_run112`.  The total-row consumer
additionally needs the inequalities summed over the finite set of occurring
labels.  The new companion file checks both algebraic steps in a context
strictly weaker than the native arithmetic one.

## Exact reduction

Let `E j q` be arbitrary finite-dimensional complex subspaces.  From (1),
if `E j* q = 0`, then

\[
 0\leq \dim E_q(W_j)\leq \dim E_q(W_{j_*})=0,
\]

so `E j q = 0`.  The case `j=j*` is reflexive and uses no rank premise.
Thus the exact implication is

\[
 \boxed{E_{q}(W_{j_*})=0\quad\Longrightarrow\quad E_q(W_j)=0.} \tag{2}
\]

For every finite label set `F`, termwise summation of (1) also gives

\[
 \boxed{\sum_{q\in F}\dim E_q(W_j)
       \leq\sum_{q\in F}\dim E_q(W_{j_*}).}               \tag{3}
\]

No equality of source and reference ranks, determinant comparison, trace
positivity, pairwise orthogonality, or rigidity of the reference space is
used in (2) or (3).  A checked one-dimensional counterexample
`dim(0) ≤ dim(ℂ)` with unequal dimensions confirms that the one-sided
premise is a genuine weakening rather than a hidden equality.

## Source, premises, and downstream boundary

- Prepared source: `integration/2026-11-28_COMMON_REFERENCE_ONE_SIDED_RUN112.lean`,
  commit `f33f9e7b24f676e06db9bc3f992ef1d96bc4575d`.
- Exact prepared declaration: `Data.support_to_reference_run112`.
- Immediate downstream declaration:
  `exists_isFitFamily_reference_run112`.
- Later conditional caller:
  `Data.finrank_rows_le_mass_reference_run112`.
- Compact native sources retained by RUN112:
  `New/Trace/GoodFormTransfer.lean` blob
  `464999652ab3053d94e62b0da003053ed5820d41`,
  `New/Selmer/FitTwistsExist.lean` blob
  `da769eba595af2f883eed9b82dbd322a521aea14`, and
  `New/Filling/RowDimension.lean` blob
  `5f8292b806de0cc8a11c560b573efb6ec7fe7316`.

This certificate proves only the finite-dimensional algebra after (1).  It
does **not** prove the corrected trace identity, construct the common Hecke
projector, derive (1) from idempotent ranks, identify the finite label set
with the native good-form decomposition, or discharge C1/B4/RH.  Those are
the surviving mathematical and replay obligations.  Original and reduced
graphs remain distinct.

## Verification

The companion file was executed with the pinned local Mathlib cache:

```text
/workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lake env \
  /workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lean \
  .../2026-11-28_RUN112_ONE_SIDED_REFERENCE_RANK.lean
exit 0
support_to_reference axioms: propext, Classical.choice, Quot.sound
sum_finrank_le_reference axioms: propext, Classical.choice, Quot.sound
finite_support_to_reference axioms: propext, Classical.choice, Quot.sound
```

The executed certificate SHA-256 is
`591400de39a4a726f13490ba90d31050b0c2d0ff3dd7c882b59475b08d7739b3`.
There is no `sorry`, `native_decide`, custom axiom, trace theorem, or RH
theorem in the certificate.

The first probe failed only in the `j=j*` branch of (3): `simp [hj]` made
no progress on the reflexive natural-number inequality.  Replacing that
fragile simplification with `subst j; exact le_rfl` gave the checked proof.
A subsequent linter-cleanup attempt placed `omit` between a documentation
comment and its declaration and was rejected by the parser; the final file
instead scopes `FiniteDimensional` only on the two theorems that use it.
Both failed diagnostics are proof-engineering evidence, not mathematical
counterexamples.

No compact-module or full-graph PASS is claimed here.

## RESUME HERE

In the authenticated trace cache, first compile RUN112's
`corrected_trace_run112`; then instantiate the common projector and prove
the pointwise inequality (1) from the corrected trace and idempotent image
ranks.  Feed that theorem to the already checked algebraic kernel (2)–(3)
and replay the exact fit-family and row-mass callers.  **Single next action:**
native-check the corrected trace declaration and stop at its first actual
diagnostic; do not launch a duplicate cold build.
