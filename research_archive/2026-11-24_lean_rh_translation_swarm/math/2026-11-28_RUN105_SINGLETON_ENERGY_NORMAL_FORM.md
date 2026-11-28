# Math lane — RUN105 singleton-energy normal form

28 November 2026. **Native generic finite-sum certificate; compact source
replay still pending.** Credit Levent Alpöge, Luke Sernau, Anthropic
collaborators and Claude. Compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

## Nonduplicate result

Acceleration RUN105 (`e9a1a9579e2b0f42a1dc02fec91be788d33a09c2`)
correctly isolates the first two RUN101 roots from `FillingTheorem`, but its
first root is still prepared rather than compiled.  The exact algebraic
content of that root is now independently kernel-checked for arbitrary
finite types, arbitrary normed additive values, arbitrary `Omega : Set G`,
and arbitrary real `nu`:

\[
 \boxed{
 \sum_{s\in\Omega}E(\{s\})=E(\Omega),\qquad
 E(\Omega)=\sum_{c,c'}\sum_{t\in\Omega}
 \frac{\lVert A(c,t,c')\rVert^2}{\nu^2}.}                    \tag{1}
\]

The proof is only finite-sum reordering and singleton-filter reduction.  It
does **not** need `S.IsAdmissible`, `WeilData`, positivity of energy,
`nu ≠ 0`, positive type, or any moment estimate.  The empty-set boundary is
included.  A one-point calculation confirms the normalization is exactly
`nu^-2`, not `nu^-4`.

This strictly weakens the proof context of the source-level root without
changing its statement.  The successful generic certificate deliberately
uses the same source-shaped reduction as RUN105: first prove the singleton
normal form, then commute the finite `G` sum past the two class sums.  The
relevant body is

```lean
by
  classical
  have hsingle (s : S.GRes) :
      energy (S.amplitudeSum .univ) ({s} : Set S.GRes) =
        ∑ c : S.Classes, ∑ c' : S.Classes,
          ‖S.amplitudeSum .univ c s c'‖ ^ 2 / S.unipCovolume ^ 2 := by
    simp [energy, sum_filter]
  simp only [hsingle, energy]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro c hc
  rw [Finset.sum_comm]
```

This is the body already preserved in RUN105; the new contribution is an
independent executable reduction to its exact generic algebraic kernel, not
a proposed source rewrite.  The existing editor lemma
`editor_sum_singleton_energy` proves only the `Omega = Set.univ` instance;
(1) covers the arbitrary subset demanded by `sum_le_of_positive_type`.

## Source and caller trace

- RUN105 moment-only candidate, blob
  `8727493c8ed574a8f5a70078db2fd2ebf8bdba54`, declaration
  `Filling.run101_energy_singleton_sum` and caller
  `Fits.run101_global_energy_of_realization`.
- RUN101 original candidate, blob
  `3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6`.
- Compact `New/Filling/SchurTest.lean`, definition `energy`, blob
  `bcb1fd28783bdeb4d0e3c7d83559d0ef99cecdea`.
- Compact `New/Filling/Moments.lean`, declaration
  `sum_le_of_positive_type`, blob
  `ec2cb964ede0d5eeae41a077dc6dbfface9c0444`.

The downstream graph remains
`singleton decomposition -> positive-type moment -> Data realization ->
reserve -> all-record star -> analytic endpoint`.  Only the first arrow is
checked here.  No moment, Data, star, RH, dependency deletion, or graph PASS
is claimed.

## Verification and blocker

The companion file was executed with the pinned local Mathlib cache:

```text
/workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lake env \
  /workspace/scratch/fd93126e52da/lean-4.35.0-linux/bin/lean \
  .../2026-11-28_RUN105_SINGLETON_ENERGY_NORMAL_FORM.lean
exit 0
singleton_energy_sum axioms: propext, Classical.choice, Quot.sound
singleton_energy_empty axioms: propext, Classical.choice, Quot.sound
```

It checks (1), its empty boundary, and the one-point normalization.  No
`sorry`, `native_decide`, custom axiom, or RH theorem occurs.
The executed certificate SHA-256 is
`9f03ee7877e2db42876f46419688069728d7b2c6ab6cae43da92c5e25a212f65`.

Two failed attempts are retained as evidence rather than silently erased.
The first model omitted RUN105's file-level `open Classical`, so elaboration
correctly rejected the filtered-set notation for lack of a `DecidablePred`;
this was a modeling error, **not** a defect in RUN105.  With the exact open
set restored, an overcompressed one-line `simp` still left the genuine
three-sum permutation goal.  Restoring the singleton normal form followed by
the two explicit `Finset.sum_comm` steps produced the exit-0 result above.

The workspace has approximately 5 MB free, and no `Moments.olean` or
`SchurTest.olean`; compiling the actual source module locally would require
the retained authenticated shared cache.  That resource limitation is not a
mathematical verdict.

## RESUME HERE

In the existing authenticated Moments workspace, compile the unchanged
source-shaped singleton body in `Run105MomentOnly`.  Record the first actual
diagnostic or exit-0 standard-axiom receipt, then audit the two roots with the
existing constructor-inclusive exporter.  **Single next action:**
native-compile RUN105 in the retained Moments cache; do not launch a duplicate
cold build.
