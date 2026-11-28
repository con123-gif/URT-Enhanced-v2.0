# Math lane — all-record energy collapse equation

28 November 2026. **Independent source-matched reduction and scalar Lean
check; compact RH replay remains open.** Credit Levent Alpöge, Luke Sernau,
Anthropic collaborators and Claude. Compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## Result

The current selected-record/count-escape route is unnecessary on the stronger
retained native-moment branch.  For one admissible record `D`, set

\[
 E=\sum_s\operatorname{energy}_D(\{s\}),\quad
 M=\operatorname{mainEnergy}(D),\quad
 \eta=(4b x^{200})^{-1},\quad
 a_0=5b^{-4}+\frac f{N-1}.
\]

RUN101 proposes the retained native moment estimate

\[
 E\le(1+9b^{-4})M,\qquad M\ge0,
\]

while the native scale comparison is `a₀ ≤ η/2`.  Since both summands of
`a₀` are nonnegative, the decisive inequality is

\[
 \boxed{9b^{-4}\le2(\eta-a_0)}.                              \tag{1}
\]

Indeed `a₀ ≥ 5b⁻⁴` and `η ≥ 2a₀`, so
`2(η-a₀) ≥ 2a₀ ≥ 10b⁻⁴`.  Thus, on the **same** `D`,

\[
 E\le(1+9b^{-4})M\le(1+2(\eta-a_0))M,
\]

which is exactly `RUN100.EnergyAt D`.  RUN100 then gives
`mR ≤ (log b)^2 budget`, and RUN94 transports the resulting all-record star
grid to the zeta-line conclusion.  The exact reduced quantifier equation is

\[
 \boxed{
 (\forall D,\ \mathrm{NativeEnergy}(D))
 \Longrightarrow(\forall D,\ \mathrm{Star}(D))
 \Longrightarrow \mathrm{RUN94Endpoint}.}                    \tag{2}
\]

Consequently this branch needs neither a weighted lower bound for a subset of
auxiliary primes nor a measurable/simultaneous record selection.  This is a
strict premise weakening only because the energy estimate is universal in
`D`.  The executable Boolean negative control confirms that existence of one
selected record does **not** imply the universal premise.

At the later prime-error caller, exact cancellation remains

\[
 \frac{B^2(faB^3)}{maH}=\frac{fB^5}{mH};                     \tag{3}
\]

the certificate proves (3) before any norm or inequality.

## Exact source trace and status

- `specialists/on_acceleration/compact/RUN101_NATIVE_ENERGY.lean`,
  `Data.run101_global_energy` and `Data.run101_energy_with_reserve`.
- `specialists/on_acceleration/compact/RUN100_SELECTED_ENERGY.lean`,
  blob `50a2507ead3f59943fbc7a3656609ea74f833448`, `EnergyAt` and
  `star_of_energy`.
- `specialists/on_acceleration/compact/RUN101_NATIVE_ENERGY.lean`, blob
  `3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6`,
  `run101_global_energy` and `run101_energy_with_reserve`.
- `specialists/on_acceleration/compact/RUN102_NATIVE_ENERGY_CLASS_GRID.lean`,
  blob `2d83d36ced21046024237619a9d23cac20d602b1`, `energy_interface`,
  `class_grid_of_energy`, and
  `zeta_line_native_fallback`.  RUN102 already proposed the source-level
  junction; this note independently audits its premise weakening and records
  the minimal equation (1), rather than creating another endpoint.
- `specialists/prime_window/COMPACT_RUN94_NATIVE_WINDOW_STAR_GRID.lean`,
  blob `bb5b6bb13884b9d161481e38da357d5fee9a10c8`,
  `zeta_line_from_star`; its recorded native receipt is conditional on the
  arithmetic star premise.
- Compact source `src/New/Data/AdmissibleData.lean`, `Data.budget`, and
  `src/New/Main.lean`, `eventually_primeError_le_rpow`.

The retained moment theorem still imports the full B1--B3 arithmetic,
realization and moment machinery, and RUN100 still imports the star consumer.
Equations (1)--(3) do not prove those suppliers.  RUN100/101/102 are marked
prepared rather than accepted at the current branch head; no RH or compact
native PASS is claimed.

## Executed verification and failed route

The companion Lean file was executed with
`lake env lean 2026-11-28_ALL_RECORD_ENERGY_COLLAPSE_EQUATION.lean` in the
pinned local Lean/Mathlib environment, exit code 0.  It checks (1),
coefficient monotonicity, exact cancellation (3), the universal quantifier
bridge (2), and the selected-record negative control.  The first three
declarations report only `propext`, `Classical.choice`, and `Quot.sound`;
the quantifier bridge reports no axioms, and the Boolean control reports only
`propext`.  Lean file SHA256:
`8fde69456dc75e84fbde26565f577f6f7ba2c8e8fd60ae36fbda9ee8d92bbbb7`.

The first execution failed honestly on a coefficient-order mismatch
(`kappa+1` versus `1+kappa`), one already-closed `field_simp` goal, and a
mistyped `Goal : Type*`.  These were repaired by an explicit coefficient
inequality, deleting the redundant tactic, and requiring `Goal : Prop`; the
second execution is the exit-0 result above.  No failed run is relabelled.

An attempted fresh research-only worktree failed while materializing large
historical backups because the workspace had only about 12 MB free.  The
existing compact cache contains `New.Data.Different` but not a built
`New.Filling.FillingTheorem`; therefore a truthful local replay of RUN101 was
not possible in this run.  This infrastructure failure is not evidence for
or against RUN101.

## RESUME HERE

In the existing authenticated shared compact cache, compile
`RUN101_NATIVE_ENERGY.lean` first and inspect its first actual diagnostic.
If it passes with standard axioms, compile the already prepared RUN100 and
RUN102 modules and run the existing constructor-inclusive graph audit.
**Single next action:** native-compile `Data.run101_energy_with_reserve`; do
not queue a duplicate cold build or add another endpoint reformulation.

