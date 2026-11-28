# RUN114 — exact rank-sensitive scalar cancellation

28 November 2026. MATH lane. One executable scalar result for the conditional
full-rank C route; not a native caller replay, not a graph deletion, and not an
RH proof.

## Pins and live context

- Compact source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`.
- Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- Mission blob `c894234c49cf82dac100631755fe71fc01127a7b`,
  spine blob `506b7eff35b209c869626443c054e635c799a3d9`,
  obligations blob `e517e448ae42f472c3aded1033299db1d18fba82`.
- Read all five mandatory lightning checkpoints: blobs
  `99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
  `52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
  `e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
  `d1222a0c4b223842a4364dae820ff8caf80e2aee`,
  `da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.
- Retained native endpoint baseline: Actions run `46167991747`. It is a
  checked native reassembly using original deep suppliers, not a completed
  short human proof.

Relevant actual compact sources and immutable blobs:

- `New/Endgame/LongForms.lean`,
  `9eff36cf003ac398fbd24361e80e95a03d0b0e05`;
- `New/Endgame/ShortAndEnough.lean`,
  `b99eea0689be372d84362c58272b705e104b6a3a`;
- `New/Heights/OneDeterminant.lean`,
  `329f004f845b9e2becc896419c8594e82dfef0a6`;
- `New/Rows/RowVolume.lean`,
  `925de9c592b40763516e70ddeae48b4ad1a35b88`.

The source-matched but previously uncompiled full-rank caller is
`specialists/character_boxes/RUN114_FULL_RANK_C_NO_CRUDE_ROWS.lean`, blob
`d77f370896b887762d076442f6a4a7312860dbaf`.

## Dynamic branch record

1. Direct chain nonvanishing was not selected: the executed live-dependency
   experiment at `9d6a5ba4` shows that cutting only that edge removes zero
   declarations from the terminal closure.
2. The cyclotomic nearest-centre descent is a valid separate Galois/Selmer
   branch, but it does not discharge this MATH lane's immediate C caller.
3. The new full-rank route at `dc55e8a7` and character-box candidate
   `338ea99c` removes auxiliary completion rows in the exact context
   `n = rowDim`. Its resistance is concentrated in two live premises:
   full orbit span for one global family, and the uniform local orbit-lattice
   index bound.
4. I selected the source-matched full caller and attempted native replay.
   The local compact workspace lacked `New.Endgame.LongForms.olean`; a cold
   build then failed with `no space left on device` before elaborating the
   candidate. This is an infrastructure failure, not evidence against the
   theorem and not a PASS.
5. After that obstruction I backtracked to the exact scalar junction. This
   state has the same quantified scalar context as the full-rank caller and no
   deep imported suppliers. It can therefore be checked independently now,
   while the complete caller remains live for authenticated replay.
6. While this was running, fresh branch head `8e4c9da1` weakened the route:
   full orbit span and a uniform all-prime quotient constant are unnecessary.
   It retains the original near-rank C inequality and concentrates the index
   cost on served-prime Smith flags. Resistance was recomputed, so I extended
   the certificate to the exact near-rank budget rather than freezing the
   earlier full-rank specialization.

No alternative branch was retired and no original dependency graph was
modified.

## Exact derivation

For the current near-rank interface, let `n` be the dimension of the one
global selected row family and `d=rowDim`. The retained native C inequality is

\[
  d(H-3L) \le n(H-mR+L)+2\delta.
\]

Exact cancellation gives

\[
\begin{aligned}
&d(H-3L)-\bigl(n(H-mR+L)+2\delta\bigr)\\
&\qquad=n(mR)-\bigl((3d+n)L+2\delta-(d-n)H\bigr).
\end{aligned}
\]

Hence C is equivalent to

\[
  n(mR)\le (3d+n)L+2\delta-(d-n)H.
\]

If `n<=d` and the retained crude height input is `-H<=E`, multiplication by
the nonnegative deficit `d-n` yields the exact sufficient bound

\[
  n(mR)\le (3d+n)L+2\delta+(d-n)E.
\]

For `n>0`, the live served-prime budget closes the scalar endpoint precisely
when the right side is at most `n*S`; division then gives `mR<=S`. This is
the scalar form of the latest weighted Smith-flag target. It does not prove
that arithmetic budget.

The earlier full-rank route is the exact `n=d` specialization with a sharper
signed-height input. Put `d = rowDim`, `H = mainHeight`,
`L = logB * budget`, and `mR = m * remainder`. The proposed full-rank
signed-height junction supplies

\[
  d(H-2L) \le d(H-mR+L)+2\delta.
\]

Before any absolute value or norm estimate, subtract the right side:

\[
\begin{aligned}
d(H-2L)-\bigl(d(H-mR+L)+2\delta\bigr)
 &=dH-2dL-dH+dmR-dL-2\delta\\
 &=d(mR-3L)-2\delta.
\end{aligned}
\]

Thus the C inequality is equivalent to

\[
  d\,mR \le 3dL+2\delta.
\]

If `d>0` and the retained local-index premise is
`δ <= c*d*B`, then

\[
  d\,mR \le d(3L+2cB),
\qquad
  mR \le 3L+2cB.
\]

An explicit checked counterexample at `d=0`,
`H=L=δ=0` and `m=R=1`, satisfies the C inequality but violates the
remainder bound. Hence positive row dimension is indispensable; the scalar
route may not divide by `d` silently.

Downstream link: once an actual source-matched full-rank C caller supplies the
first inequality, the existing scale envelope
`3*L + 2*c*B <= logB^2*B` closes the conditional star bound without the
near-rank absolute-height loss. This does not establish the caller's orbit-span
or local-index premises.

## Executed verification

Certificate:
`math/2026-11-28_RUN114_FULL_RANK_SCALAR_CANCELLATION.lean`.

Final command:

```text
lake env lean .../2026-11-28_RUN114_FULL_RANK_SCALAR_CANCELLATION.lean
```

Actual final result: process exit `0`. Lean printed exactly
`propext`, `Classical.choice`, and `Quot.sound` for each of the nine
selected declarations, including the near-rank endpoint and zero-rank
negative control. No
`sorryAx`, `native_decide`, extra axiom, compiler error, or warning was
reported.

The first scalar attempt failed because Lean 4.35's
`mul_le_mul_left` is not the older iff interface. Replacing the invalid
`(mul_le_mul_left hd).mp h` with the exact
`le_of_mul_le_mul_left h hd` produced the successful final replay.

## Status and next action

Meaningful result: both the current near-rank scalar budget and its conditional
full-rank specialization are independently kernel-checked. The essential
positive-rank premise is audited. Remaining mathematics is not scalar: prove
the served-prime and Fourier-preimage Smith-flag image-rank/index estimate for
the same global row family. The full-rank caller remains a viable alternative,
not the preferred live route.

**RESUME HERE:** inspect the actual served-prime marked-Hecke and `p=N`
Fourier-preimage Smith flags named by branch head `8e4c9da1`; prove or refute
their weighted image-codimension bound for the same global row family. Feed the
result into `near_rank_star_of_budget`. Keep the full-rank caller blob
`d77f370896b887762d076442f6a4a7312860dbaf` pending authenticated replay, and
preserve the native near-rank branch until a replacement and terminal audit
both pass.
