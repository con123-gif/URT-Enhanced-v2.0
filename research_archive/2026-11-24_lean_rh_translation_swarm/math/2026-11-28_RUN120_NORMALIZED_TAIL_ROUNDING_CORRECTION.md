# RUN120 — normalized level-tail rounding correction

Date: 28 November 2026
Lane: MATH / compact character-box index junction
Compact pin: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`
Mission/spine/ledger blobs: `c894234c49cf82dac100631755fe71fc01127a7b`, `9740bf583d9b0ea854700851f76b41035b6c0d4b`, `ff05be6e277abc5f9b955c52e1577d8712f0a86e`.
Baseline retained: Actions `46167991747`.

## Dynamic correction

RUN119 closed the full-lattice uniform-scalar join but left the normalized
hybrid route open. The peer RUN120 audit correctly returned to the SAME
`q` normalization, yet its level calculation used two false exact
simplifications for the compact source:

1. compact `a` is `roundUp(xb)`, so only `xb <= a <= xb+N1` is available;
2. `floor(4M)-ceil(3M)` is not exactly `M`, because `b` and hence `M=mfb`
   are real.

Put

```text
s(M) = floor(4M) - ceil(3M).
```

The exact floor/ceiling laws give

```text
M - 2 < s(M) <= M.
```

Therefore, whenever RUN119 supplies `4M<J`, the normalized exponent
`j_N = J-s(M)` is positive and satisfies

```text
J-M <= j_N < J-M+2.
```

This preserves the proposed normalized hybrid but replaces the claimed
identity `j_N=J-M` and the claimed exact recovery of `M` units. The
recovered slack is `s(M)`, within two units of `M`. Any weighted budget
must also use `a<=xb+N1`, not `a=xb`.

## Reproducible evidence

Prepared Lean source:
`math/2026-11-28_RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION.lean`, blob
`2d1397a7a53efa74257190d50e44fa5068bfd5c0`.
It stages accepted RUN119 unchanged, proves the generic rounding interval,
the tail interval, and the actual compact `Data` specialization.

Runner:
`specialists/character_boxes/RUN120_URT_NORMALIZED_TAIL_ROUNDING_CORRECTION.py`,
blob `a26963afa3cda3cf2d9dec0ea6f07cf41a9bcd05`; local Python syntax check
exit `0`.

Exact bounded regression in connector JavaScript: rational
`M=num/den`, `1<=num<=400`, `1<=den<=40`, and 25 consecutive integer
`J>4M`: 400000 tail checks, 357550 strict rounding cases, zero failures.
This is arithmetic regression only, not Lean verification.

## First native replay and exact repair

Actions `46198160433`, job `141144064756`, reached the new module but
returned mathematical status `error` (workflow conclusion alone is not a
proof result).  The two generic theorems compiled with exactly
`propext`, `Classical.choice`, and `Quot.sound`.  The compact specialization
failed at the attempted automatic proof of `(0 : ℝ) < D.m`, and therefore
carried `sorryAx`; the axiom guard correctly rejected it.  Compiler log:
`URTNormalizedTailRoundingCorrection.log`, SHA-256
`2bf354cd860c9b3308a7eb27a263ac3ac2899f6358edf1e39749bb866cd8ee96`.

The repair does not change the statement or weaken a premise.  It derives

```text
(m : R) = 2*(varrho : R)+2 > 0
```

from the source theorem `Data.m_eq_two_mul_varrho_add_two`, then reuses the
same positive `f,b` witnesses.  This is the exact missing source dependency.

## Status

**NATIVE PASS for this correction only.** Repair Actions
[`46198732737`](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46198732737),
job `141145852720`, returned mathematical status `pass`, process exit `0`,
and wall time `285.77s`.  The staged source SHA-256 is
`aa4659009d6fcc6d7501c7ed4ad4ef012537e59232ab23c3b5ac13042beb479d`;
the compiled object SHA-256 is
`98133c5204925ce9296ba38e3328d0ea1c0f235b152db1bad1cd6a457bec6369`.

All three selected roots compiled with exactly `propext`,
`Classical.choice`, and `Quot.sound`:

- `urt_floor_four_sub_ceil_three_bounds`: 7260 nodes, 0 missing;
- `urt_normalized_tail_rounding_bounds`: 7310 nodes, 0 missing;
- `Data.urt_level_normalized_tail_rounding_bounds`: 122445 nodes, 0 missing.

The context-sensitive union has 122445 nodes and 3931423 edges, versus
137015 nodes under naive repeated traversal.  All roots have reference
closure and axiom agreement; `bodyMissing=0`, `collectorUnresolved=0`, no
nonstandard axioms, no `sorryAx`, and no unsafe/partial nodes.  Dependency
masks confirm the compact root uses both
`Data.m_eq_two_mul_varrho_add_two` and accepted RUN119.  `New.grh`,
`riemannHypothesis`, `star_inequality`, and `Data.integral_forms_long` are
absent.  The archived graph SHA-256 is
`e70ecbe8ea064cf1d68faaa1ca5b5ac159e3a0df35bde4e3192fc94c5155e86f`,
with decompressed-byte verification true.

This proves only the exact rounded-tail interval and its compact
specialization. `full_RH_replay=false` and `human_assembly_verified=false`.
No source theorem or determinant prefix is retired.

## RESUME HERE

Substitute `J-M <= j_N < J-M+2` and `a<=xb+N1` into the actual weighted
tail sum and derive one explicit total-budget inequality, retaining the
sub-two-unit remainder at every level.  Do not reopen the rejected
full-lattice uniform scalar state or retire the determinant prefix.
