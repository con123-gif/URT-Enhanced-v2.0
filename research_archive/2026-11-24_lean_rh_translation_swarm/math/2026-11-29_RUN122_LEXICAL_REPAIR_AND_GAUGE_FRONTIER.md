# RUN122/RUN126 — exact lexical repair and surviving gauge frontier

Date: 29 November 2026  
Lane: MATH / compact character-box index junction  
Compact pin: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`

Mission/spine/ledger blobs read at start:
`c894234c49cf82dac100631755fe71fc01127a7b`,
`9740bf583d9b0ea854700851f76b41035b6c0d4b`,
`ff05be6e277abc5f9b955c52e1577d8712f0a86e`.  All five mandatory
lightning checkpoints were reread at blobs
`99916ed1a2060ab6df89ed2c5e98304e71e887e3`,
`52b7e4ba0f017c3a381cfa300db940b6cbe514bc`,
`e3ffa2510895ddfda715a50fed35d11c9a1d5352`,
`d1222a0c4b223842a4364dae820ff8caf80e2aee`, and
`da755b6ca49f64b39a6c97c120ceb68b8f956cb8`.  The accepted native
endpoint run `46167991747` remains the unchanged baseline.

## Fresh peer reconciliation

Integration commit `364986d6786d560b60c6a73ef6f21dad4f91e264`
applied the exact `D.MFoldTwist` binder repair diagnosed in RUN121 and
staged the audit lane's scaled-first tail.  The resulting Actions run
`46209059858` is **ERROR**, not a theorem failure and not a pass.  Its
authenticated output establishes the following exact phase split:

* `URTHybridIndexJunction` compiled and reports only `propext`,
  `Classical.choice`, and `Quot.sound`.
* `URTCommonQNormalizationTransport` compiled after the binder repair;
  all three selected declarations report only the same standard axioms.
  Thus the observed `D.Twist`/`D.MFoldTwist` obstruction is closed locally.
* `URTFixedPowerTailIndex` did not elaborate.  Its only diagnostic is
  `line 209: error: unterminated comment`.  The scaled-first hybrid module
  and all dependency graphs were therefore not reached.

This preserves the earlier failed RUN125 receipt and does not claim that
the fixed-power theorem or hybrid caller compiled.

## Exact lexical obstruction and minimal repair

The staged audit source is blob
`0d0029de07c27f54c18a6dbc9f4be726b77935c1`.  Its opening module comment
contains the quoted delimiter

```text
"/-- Enough forms:"
```

at source line 103.  Lean block comments nest even when the delimiter is
inside prose quotation marks.  Consequently this token opens a second
comment; the intended outer terminator closes only the nested comment, and
the file reaches EOF with depth one.  This fully explains the line-209
diagnostic.

The unique source-preserving repair is to replace that quoted delimiter by,
for example,

```text
the `Enough forms` docstring
```

inside the prose comment.  A fresh exact scanner found one replacement
site.  Before replacement the file contains four `/-` tokens and three
`-/` tokens, with final nesting depth one.  After replacement it contains
three of each, with final depth zero and no negative prefix depth.  The
entire theorem suffix beginning at `set_option debug.skipKernelTC false` is
byte-identical.  This is a lexer repair only: no import, declaration,
hypothesis, proof term, guard, or root list changes.

## Mathematical frontier after the repair

The run has not yet instantiated the conditional premise `H` of
`Data.urt_indexLe_scaled_first_hybrid`.  Source inspection confirms the
three exact cases that must supply it for the **same** `q`, rows, and twist:

1. At `l=D.N`, use RUN118's verified scalar Fourier repair with
   `J_N=(D.ϱ+2)*D.f*D.a`, then native `Data.gaugeLe_Bmu_at_N`.  The common
   normalization has exponent `floor(4M)`, `M=D.m*D.f*D.b>=1`, and
   `floor(4M)>=3M`, so `|q|_N N^(3M)<=1`.
2. At a small nonsplit `l`, use the native scaled-input theorem
   `Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul`.  With `L=loss(l)>=1` and
   `g=gain(l)`, the common normalization exponent is `floor(3L-g)` and
   `floor(3L-g)>=L-g`; hence `|q|_l l^(L-g)<=1`.
3. Otherwise take `J_l=0` and use `gaugeLe_one`, retaining both exclusions
   `l!=D.N` and `l!=P.d`.  The latter follows only through the native
   nonsplit classification and `D.lt_of_hasLogBound`; it must not be erased.

These cases are source-matched to `TwistedHeckeType.lean` blob
`ccae44b8b21d1bface80bc3c8b10370a48c8ea48`, `LocalStatement.lean` blob
`9d5bd0d698b0db2850cbd306d8d400d7e99a3547`, RUN118 source blob
`001b342b3e7b40156ae21fa129ee5fa96d66371e`, and the now-compiled common-q
transport.  They are not newly verified in one declaration.  Even after the
comment repair passes, this three-case instantiation remains missing
mathematics/replay; the nested rank caller and terminal audit come after it.

## RESUME HERE

Change only the quoted `"/-- Enough forms:"` inside the RUN122 module comment
to prose without a Lean delimiter, then replay the existing
`rh-compact-scaled-first-hybrid-20261129` job.  If and only if it compiles,
stage the exact three-case supplier above for its conditional `H`; do not
report the hybrid as integrated, alter the accepted RUN121 source, or retire
the determinant prefix before the constructor-inclusive terminal audit.
