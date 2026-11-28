# RUN119 — uniform Fourier scalar budget obstruction

Date: 28 November 2026  
Lane: MATH / compact character-box index junction  
Compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`  
Mission blobs read this run: `ONE_EQUATION_MISSION.md` `c894234c49cf82dac100631755fe71fc01127a7b`; `LIVE_PROOF_SPINE.md` `9740bf583d9b0ea854700851f76b41035b6c0d4b`; `LIVE_OBLIGATIONS.md` `ff05be6e277abc5f9b955c52e1577d8712f0a86e`.  
Native baseline retained: run `46167991747`.

## Dynamic-search decision

RUN118 is a valid local theorem: after `j` Fourier steps, the uniform scalar
exponent `(j+1)fa` restores integrality coordinatewise.  The attempted next
join was to feed that scalar into RUN116 `Data.urt_indexLe_two_stage` at the
source power `j = ϱ+1`.

That join is not budget preserving.  For every admissible datum,

```text
4 m f b < (ϱ+2) f a.
```

Indeed the exact compact-source identity and hypotheses give
`m = 2ϱ+2`, `xb ≤ a` (because `a = roundUp(xb)`), `x ≥ 8`, and
`fb > 0`; hence

```text
4m = 8ϱ+8 < 8ϱ+16 ≤ (ϱ+2)x,
```

and multiplication by `fb`, followed by `xb ≤ a`, proves the displayed
inequality.  Thus the
uniform coordinate cap is strictly larger than the level-prime allowance
`4mfb`.  This is a proved obstruction to this adapter, not a refutation of
RUN118 and not a claim that all scalar refinements fail.

## Why the native source still closes locally

The pinned source theorem
`New/Seesaw/LiftCharacters.lean:Data.exists_indexDvd_fourierOp_pow` does not
replace the tableau weights by their coordinatewise maximum.  It keeps the
sum `t`, passes it through `det_diagonal` / `prod_pow_eq_pow_sum`, and uses
the aggregate tableau-weight bound only after determinant/index formation.
`New/Columns/LocalStatement.lean:Data.exists_indexDvd_Bmu_divisible` consumes
that exact aggregate theorem at the level prime.  This dimension/average
information is precisely what the uniform scalar route discarded.

Therefore dynamic URT backtracks from the RUN118→RUN116 pointwise join and
propagates the still-live dependency: a replacement must retain the
coordinate-sensitive tableau-weight sum, or the original `IndexDvd`
aggregation must remain.  No determinant prefix is retired.

## Executable evidence

- Lean source: `2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean`
  repaired Git blob `82583a96d6f447e5ce7f9a1375156f1f2eaced79`
  (initial failed-diagnostic blob `6c864ef9fb80a810baa77b0206fbcf08ec03343a`).
- Runner: `RUN119_URT_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.py`, repaired
  Git blob `4d7ab7c27a4fc23e10ce8127355743cba7c0b903`.
- Initial queue commit: `e51ecd2db8b0302dcc56ce33dbbdc3309bd06d47`.
- Rounded-scale repair commit: `cec9c62b7dec80107a26085b7d5f85603730cede`;
  replay-registration commit: `4f117cc915a09abdd3ad63b574fe8509b0605acd`.
- Failed diagnostic replay: Actions `46193063822`, job `141128085678`.
- First replay verdict: **ERROR, not PASS**.  Actions `46193063822`, job
  `141128085678`, reached the RUN119 compiler.  It exposed that the initial
  draft incorrectly treated real `b` as natural and imported the unavailable
  non-compact equality `Data.cast_a`; log blob
  `b7fd68881e946533cdc07136413a9074acfc1f92`.  The repair uses the actual
  compact `Data.roundUp_mem_Icc` inequality and retains the same mathematical
  obstruction.
- Repaired replay: **PASS**, Actions `46193752550`, job `141130227928`,
  actual job exit `0`, wall time `350.21s`, artifact `15282951932`, artifact
  ZIP SHA-256
  `c1fab2713e52a47cc23ce7a58e588d4278c59d5f04a51a4a49203723af9e41c5`.
- Exact compiled object SHA-256:
  `3ad85cdb5086e7595dfc350e895e3186ac0560c3e5cbfc3c28307f7969bfcf0c`.
- Both selected theorems print exactly the standard axiom set
  `propext`, `Classical.choice`, `Quot.sound`; compiler-log Git blob
  `081b6c512f552823564370f1b62a54457f15db45`.
- Independent constructor audits: exits `0`, `missing=0`, no `sorryAx`, no
  unsafe/partial nodes.  The union has `122438` nodes and `3930772` edges;
  context-bound merging reduced `244875` naive repeated nodes to `122438`.
- Required dependencies `Data.m_eq_two_mul_varrho_add_two` and
  `Data.roundUp_mem_Icc` are present in both root masks; `New.grh`,
  `riemannHypothesis`, `star_inequality`, and `Data.integral_forms_long` are
  absent.  Full RH replay and human assembly remain false.

## Failed route preserved

The failed mathematical route is the assumption that a single scalar valid
for every coordinate can replace the determinant/index supplier without
changing the native loss budget.  RUN119 records the strict reverse budget
inequality, so future searches should not rescan this state under the same
context.

## RESUME HERE

Backtrack to the shortest coordinate-sensitive aggregate adapter from
`Data.exists_indexDvd_fourierOp_pow` into the RUN116 index interface.  Reuse
the determinant/index tableau-weight sum already consumed by
`Data.exists_indexDvd_Bmu_divisible`; do not rescan the now-closed uniform
scalar state, do not weaken the native loss budget, and do not retire the
determinant prefix until a replacement and terminal dependency audit pass.
