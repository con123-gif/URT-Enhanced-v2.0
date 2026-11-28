# RUN121 — normalized tail has no aggregate rounding tax

Date: 28 November 2026  
Lane: MATH / compact character-box index junction  
Compact pin: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`

Mission/spine/ledger blobs read at start:
`c894234c49cf82dac100631755fe71fc01127a7b`,
`9740bf583d9b0ea854700851f76b41035b6c0d4b`,
`ff05be6e277abc5f9b955c52e1577d8712f0a86e`.  Mandatory lightning
checkpoints: `99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
`52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
`e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
`d1222a0c4b223842a4364dae820ff8caf80e2aee`,
`da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.  Verified endpoint baseline
Actions `46167991747` and accepted joined terminal remain unchanged.

## Dynamic branch trace

1. The rejected full-lattice scalar route remains closed by RUN119.
2. The quotient-rank profile could improve constants but still requires new
   rank estimates.  It is not needed for the existing fallback.
3. Re-optimizing the RUN115 weighted bound is redundant: accepted RUN115
   already aggregates any pointwise cap against nonnegative prime weights.
4. Lowest resistance is therefore the missing pointwise comparison between
   the independently rounded normalized exponent and its existing cap `J`.
   This merges RUN120 and RUN115 only under their identical ordered-real and
   finite-sum contexts.

No branch is retired from the source proof.  The determinant prefix and all
human A1--C3 obligations remain live.

## Exact derivation

Let

```text
s(M) = floor(4M) - ceil(3M).
```

RUN120 proved `M-2 < s(M) <= M`.  The actual compact source supplies the
stronger `M=mfb>=1`.  Since

```text
ceil(3M) < 3M+1 <= 4M,
```

and `ceil(3M)` is integral, `ceil(3M)<=floor(4M)`, so `s(M)>=0`.  Therefore
for `4M<J`, RUN120 strengthens to

```text
0 < J-s(M),
J-M <= J-s(M) < J-M+2,
J-s(M) <= J.
```

The final inequality is the decisive one: if `J_p<=x K_p`, weights are
nonnegative, and `sum K_p w_p<=B`, accepted RUN115 applies unchanged:

```text
sum (J_p-s(M_p)) w_p <= sum J_p w_p <= x B.
```

Thus the two independent roundings incur no additive `+2` aggregate tax.
The conclusion does not use `a=xb`; compact `a=roundUp(xb)` remains intact.

## Reproducible evidence

Prepared Lean source:
`math/2026-11-28_RUN121_NORMALIZED_TAIL_WEIGHTED_DOMINATION.lean`, blob
`b2ad8e0a1765658599b0697c8dbd2906172d9a93`.  It stages accepted RUN115,
RUN119 and RUN120 unchanged and declares four roots: nonnegative slack,
pointwise domination, actual compact specialization, and weighted aggregate.
The dependency guards require native `Data.le_of_hasLogBound`, RUN119,
RUN120, RUN115, and the exact floor/ceiling lemmas; RH/star shortcuts are
banned.

Runner:
`specialists/character_boxes/RUN121_URT_NORMALIZED_TAIL_WEIGHTED_DOMINATION.py`,
repair blob `028dc26c2f989de19c3e03600f613e715046b385`; local `py_compile` exit `0`.

Exact connector-JavaScript integer regression used rational `M=num/den`,
`1<=den<=50`, `den<=num<=50den`, twelve consecutive integers `J>4M`, and
weights `0..5`: 750300 tail checks, 743436 strict savings, 4501800 weighted
term checks, zero failures.  This is bounded arithmetic regression, not Lean
verification or an automorphic evaluation.

## Status

**THEOREMS COMPILE; FIRST AGGREGATE REPLAY HAS A GRAPH-GUARD ERROR.** Actions
`46203122745`, job `141159665778`, compiled all four new declarations; the
module guard was observed and all four axiom reports are exactly `propext`,
`Classical.choice`, and `Quot.sound`.  Each independent root audit exited
`0`, with 7196, 7316, 122450, and 7632 nodes respectively, zero missing,
zero `sorryAx`, and no unsafe/partial nodes.  The 122452-node union also has
zero missing references.

The job status is nevertheless `error`: RUN108's `REQUIRED` check is defined
on the final aggregate root, while the runner incorrectly asked that root to
contain the separate compact-Data theorem and its two Data-only premises.
The masks correctly show those names in compact root bit `4`, not aggregate
root bit `8`; the aggregate correctly contains RUN115 in bit `8`.  Repair
only the runner's final-root list.  The Lean source and all theorem statements
remain byte-identical.  No terminal or human proof assembly is claimed.

## RESUME HERE

Replay after the runner-only graph correction.  If accepted, instantiate this
pointwise domination inside the SAME-q local integrality transport in
`integration/2026-11-28_COMMON_Q_NORMALIZATION_TRANSPORT.lean`; do not
re-optimize RUN115 or retire the determinant prefix before the nested-family
caller and constructor-inclusive terminal audit pass.
