# RUN123 — fixed-power determinant norm exponential repair

Date: 29 November 2026  
Lane: MATH / compact character-box index junction  
Compact pin: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`

Fresh mission/spine/ledger blobs:
`c894234c49cf82dac100631755fe71fc01127a7b`,
`7cf933971cff3eb7d48a6923e7741ccce16db415`,
`ff05be6e277abc5f9b955c52e1577d8712f0a86e`.  All five mandatory
lightning checkpoints were reread at their unchanged blobs.  Native endpoint
run `46167991747` remains the preserved baseline; no original graph is
retired.

## Fresh replay split

Integration RUN127, Actions `46214617002`, status blob
`a2db3c54100ccd4ba42260bb81777d9aaec72a73`, is **ERROR** after 270.59 s.
The previous nested-comment repair succeeded: the staged fixed-power source
is balanced and Lean reached the proof.  The authenticated phase logs show:

* `URTHybridIndexJunction` compiled with standard axioms only.
* The repaired `URTCommonQNormalizationTransport` again compiled; all three
  selected declarations have only `propext`, `Classical.choice`, and
  `Quot.sound`.
* `URTFixedPowerTailIndex` failed at the single equality proving the norm of
  the scalar diagonal.  The later fixed-power and split/hybrid modules and
  all graph comparisons were not reached.

The exact failing goal is

```lean
((l : ℝ)⁻¹) ^ J l = Real.exp (-((J l : ℝ) * Real.log l))
```

under `hl : 0 < (l : ℝ)`.  The attempted line began with `rw [neg_mul, ...]`.
Lean's `neg_mul` rewrites a term already shaped `(-a) * b`; the goal contains
the negation of a product, so no such occurrence exists.  The ensuing
declaration received `sorryAx`, and the axiom guard correctly rejected it.

## Exact proof repair

Do not change the theorem statement, scalar, exponent, determinant estimate,
or any margin.  Replace only the final equality proof by

```lean
      _ = _ := by
        rw [show -((J l : ℝ) * Real.log l) =
              (J l : ℝ) * (-Real.log l) by ring,
          Real.exp_nat_mul, Real.exp_neg, Real.exp_log hl]
```

The first rewrite is the exact ring identity `-(n*x)=n*(-x)`.  The remaining
steps are directional and close the goal without heuristic normalization:

```text
exp (J*(-log l))
= (exp (-log l))^J
= ((exp (log l))⁻¹)^J
= (l⁻¹)^J.
```

The existing failed run confirms all referenced theorem names elaborate at
the pinned Mathlib version; the failure occurred only before the exponential
rewrite.  This replacement is source-level and has not yet been replayed, so
it is **PREPARED**, not PASS.  No `simp` set, native mathematical supplier,
or dependency context changes.

## Dynamic frontier

Re-optimizing the level or collision margins has higher resistance and cannot
repair this proof-text failure.  Reopening the common-q binder or lexer branch
would duplicate completed work.  The least-resistance valid move is the
single explicit equality above.  If it compiles, the next nonduplicate
mathematics is still the three-case supplier for the conditional hybrid
premise `H`: level prime via RUN118 and `gaugeLe_Bmu_at_N`, small nonsplit
primes via `gaugeLe_pow_jetCeil_smul`, and all other primes via
`gaugeLe_one`, always with the same `q`, rows, and coprime twist.

## RESUME HERE

Apply only the displayed exponential rewrite to the repaired RUN122 source
and replay the existing `rh-compact-scaled-first-lexical-split-20261129`
pipeline under a repair job.  Inspect the complete compiler and axiom output;
do not call the fixed-power or hybrid theorem verified until exit zero, and
do not begin terminal dependency retirement before the exact three-case
supplier and constructor-inclusive audit pass.
