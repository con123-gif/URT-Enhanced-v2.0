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

**ACCEPTED.**  The runner-only guard repair passed Actions `46204095711` in
275.41 seconds.  The status object is blob
`b5b62e6c9367b7a3be845564d2404814c6d6084d`; the Lean source remained
byte-identical, SHA256
`b8367bbc5f1b06795c36091d95ebadf38b2abf985bb56b4e969bdc0c6062f64f`,
with compiled object SHA256
`913bec9067ffd158ebdddc1539f66b796c125dcd35e81fc394380ab05443481e`.

All four selected declarations report only `propext`, `Classical.choice`,
and `Quot.sound`.  Independent root traversals found respectively 7196,
7316, 122450, and 7632 nodes with zero missing references, zero unresolved
collector references, zero `sorryAx`, and no unsafe or partial nodes.  The
merged context-bound traversal has 122452 nodes and 3,932,086 edges, versus
144594 nodes under naive repeated traversal, again with zero missing
references.  The compressed graph archive has SHA256
`210e9801c7628d9a3bc1951d82626451469dc4cf75cbaa7c87b3cf47041e59f9`
and its decompressed digest was verified.  Dependency comparison confirms
RUN120 and RUN115 are present and RH, star, and old `integral_forms`
shortcuts are absent.  This is a verified local junction only:
`full_RH_replay=false` and `human_assembly_verified=false`.

## Next-interface source diagnosis

The least-resistance successor is the peer-owned SAME-q replay
`rh-compact-common-q-fixed-tail-20261129`.  Its first Actions run
`46205550982` compiled the two common-q theorems and then failed in
`Data.urt_scaled_projectedPoincare_integral`: the implicit binder `{ϑ}` was
inferred as `D.Twist` from `Data.IsGoodDatum ϑ Ψ`, while `D.Θ ϑ`
requires `D.MFoldTwist`.  The resulting declaration acquired `sorryAx`, so
the terminal axiom guard correctly rejected it.

The native source fixes the type unambiguously.  `Data.Θ` takes
`D.MFoldTwist` in `New/Rows/RowVolume.lean` (blob
`925de9c592b40763516e70ddeae48b4ad1a35b88`), while `IsGoodDatum` takes
`D.Twist` in `New/Columns/ChainValuation.lean` (blob
`19e853dfa8c645bfcdf3b3e21183f9b432620ef7`).  The established coercion from
`D.MFoldTwist` to `D.Twist` is used by the native caller; compare
`New/Seesaw/SeesawTheorem.lean` (blob
`0e6f5541f15ddb75c30751d22163bfdbd4194d91`) and
`New/Rows/MonomialCoefficientVector.lean` (blob
`18eefab455e1da09f1ad14995afb31a9da4c1959`).  Therefore the exact
source-faithful repair is only

```lean
{ϑ : D.MFoldTwist}
```

in that lemma binder.  The existing coercion then supplies the `D.Twist`
expected by `IsGoodDatum`, and `D.Θ ϑ` is directly well typed.  This adds
no premise and weakens no statement.  The integration lane owns the replay;
this lane does not duplicate its edit or claim a pass before execution.

## RESUME HERE

Change only the failing integration lemma's implicit binder to
`{ϑ : D.MFoldTwist}` and replay `rh-compact-common-q-fixed-tail-20261129`.
Do not change the accepted RUN121 source, treat the preceding `ring` message
as fatal without an actual error line, or retire the determinant prefix.  On
an actual pass, instantiate RUN121's normalized exponent at the SAME-q
junction and run the constructor-inclusive terminal dependency audit.
