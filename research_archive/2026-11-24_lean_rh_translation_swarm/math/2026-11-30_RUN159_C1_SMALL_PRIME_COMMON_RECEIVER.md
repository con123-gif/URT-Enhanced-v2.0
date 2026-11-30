# RUN159 — exact small-prime forcing and the common odd-Sha receiver

30 November 2026, MATH lane.  Source-matched human derivation at the
existing C1 caller; not a new class-field theorem, Lean replay, dependency
retirement, or RH proof.  Compact source:
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.  Credit Levent Alpöge,
Luke Sernau, Claude, the cited classical authors, and upstream collaborators.

## Result

The positive-twist proof of `exists_length_shaOdd_le` has one receiver `K`,
not two branch-specific length arguments.  Put

\[
 y=N+t+3,\qquad Y_e=16\varphi(N)X_e^2,\qquad
 A=\prod_{0<j<t}Y_j,\qquad W=A^{y^{20}}h_E.                 \tag{1}
\]

For fixed local data `l,O,e,n` with `0<e<t`, `K` accepts:

1. a finite type `I` and evaluation points `q_i`;
2. a proof `#I <= y^20`;
3. joint detection on the **same** `shaOdd l E O e n`.

The already constructed odd-component identity and annihilator show
`Y_e z(q_i)=0` for every `z` and every point.  Therefore
`length_le_of_detecting_points` and `Y_e | A` give

\[
 \operatorname{length}_O\operatorname{shaOdd}(l,E,O,e,n)
 \leq \operatorname{addVal}_O(Y_e^{\#I})
 \leq \operatorname{addVal}_O(W).                           \tag{2}
\]

In the Lean source `K` is defined inside `by_contra C`; hence (2)
contradicts the assumed failure `C` of the desired uniform bound.

The small-prime detector `p` comes from
`exists_detecting_points_cocycles h l`.  It is chosen once for the prime
`l`, before `O,n,e`, and satisfies

\[
 N\leq y\ \land\ l\leq y^2\quad\Longrightarrow\quad
 \#p\leq y^{20}.                                             \tag{3}
\]

It detects every allowed twisted Selmer cocycle, so restricting its
universal statement to `shaOdd` supplies item 3 for the subtype `I=p`.
Consequently `l<=y^2` makes `K` close the contradiction immediately.
The exact line 126 term is

```lean
mt (Fintype.card_coe p ▸ hp y (by omega))
   (K (↑) · (H · ·.2 ∘ Subtype.forall.1))
```

The first parenthesis is the implication
`l <= y^2 -> #p <= y^20`; the second is
`#p <= y^20 -> False`.  `mt` therefore produces
`not (l <= y^2)`, equivalently `y^2 < l`.  Only then does the source enter
the large-prime component-detector branch.  Thus the earlier phrase “if the
small detector cannot close, its contrapositive forces a large prime” is
literal proof control flow, not a static ranking or an assumed dichotomy.
The large-prime receiver is RUN158 and is assigned to independent audit;
RUN159 does not repeat it.

## Why the small detector has the required quantifiers

At `OddShaBound.lean` 19–57 set `M=N*l^2`, let

\[
 f:G_E\longrightarrow \operatorname{Gal}(\mathbf Q(\mu_M)/\mathbf Q)
\]

be the cyclotomic quotient, and embed the latter Galois group back into
`G_E` using the hypothesis `E <= Q(mu_N)`.  The totally complex cyclotomic
field and the places over `l` feed `exists_detecting_points_hom`.  Its finite
cyclic quotient supplies points `b_i`, weights `m_i>=2`, their divisibility
bound, and detection of locally constant homomorphisms killed by `M` and
unramified off those places.  Add representatives of the actual image of
`f`; the final set is the image of a finite sum type, hence finite.

The source's cardinal calculation uses the local power index, the number of
primes above `l`, the cyclotomic degree/discriminant and the Minkowski class
number bound.  It yields at most `M^4` points.  Under `N<=y` and `l<=y^2`,
`M=N*l^2<=y^5`, so `M^4<=y^20`.  This is the already existing ray-class
supplier, not a new estimate introduced by RUN159.

For detection, a cocycle has values in `O/(l^n)` and is killed by `l^n`.
Induct on that exponent.  Multiplication by `l` remains in the same Selmer
module and vanishes at the same points, so the induction hypothesis reduces
to an `l`-torsion cocycle.  On the kernel of `f`, the inverse Tate twist is
trivial on this torsion, turning the restriction into an additive locally
constant homomorphism.  Its inertia conditions descend from the original
Selmer conditions, so the homomorphism detector kills it.  The finite image
representatives then kill the original cocycle on all of `G_E`.  This keeps
the same twist `e` and level `n`; it does not replace either by the auxiliary
modulus `M`.

The first retained deep input in this small-prime supplier is precisely
`exists_detecting_points_hom` (`Avatars.lean` 209–235), including global
Artin reciprocity, finiteness of the relevant idele quotient and its cyclic
decomposition.  The native proof is present; independent human
reconstruction of those classical inputs remains OPEN.

## The zero twist is separate

For `e=0`, source lines 80–85 do not use `K`, `Y_0`, or the `y^20`
detector budget.  `exists_detecting_points_hom Gal(Omega/E) empty 0`
supplies weights `d_i` whose product divides `h_E`.  The trivial twist turns
the cocycle law into a homomorphism; the `shaLocalSet` inertia condition at
places over `l` and the Selmer unramified condition away from `l` together
pay the theorem's all-place hypothesis.  The same diagonal receiver gives

\[
 \operatorname{length}_O\operatorname{shaOdd}(e=0)
 \leq \operatorname{addVal}_O\!\left(\prod_i d_i\right)
 \leq \operatorname{addVal}_O(h_E)
 \leq \operatorname{addVal}_O(W).                            \tag{4}
\]

This also handles an empty positive-twist product.  Folding (4) into the
positive-twist detector count would lose the class-number divisibility and
is invalid.

## Exact common divisibility state

For positive `e`, `prod_const (Y e)` rewrites the detector-weight product
as `Y_e^(#I)`.  `dvd_prod_of_mem Y` proves `Y_e | A` because `0<e<t`.
`pow_dvd_pow_of_dvd_of_le` uses the supplied cardinal proof, not a hidden
generator count, to obtain

\[
 Y_e^{\#I}\mid A^{y^{20}}.
\]

`mul_right` appends `h_E`, `natCast` transports the divisibility into `O`,
and `addVal_le_iff_dvd` produces the second inequality in (2).  Hence both
prime regimes merge at exactly the same context-bound state: same `e,n`,
same `Y_e`, same `W`, and the normalized `addVal_O`.  The detector set may
depend on `l`; the witness `W` does not depend on `l,O,e,n`.

## Source, evidence, and failed routes

Pinned sources: `OddShaBound.lean` blob
`71e1148ba135da7530abe211af57ba8a0d63f195` lines 19–57 and 69–134;
`Avatars.lean` blob `dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa`
lines 209–235; `FittingDuality.lean` blob
`50c522f409cc0214163df1d26b77aede4aa8100a` lines 133–155; and
`SelmerDefs.lean` blob `ce10f7c03f6155db4ccd49bc228eb03bc23e2347`
lines 83–97.  Downstream, `exists_length_shaOdd_le` supplies the odd-Sha
budget consumed by the C1 Selmer/fit-twist construction.

`verify_run159_c1_small_prime_common_receiver.py` authenticates all four
files and exact control-flow anchors.  Exhaustive finite DVR models check
the common diagonal-kernel inequality for multiple levels and positive
twists, uniform divisibility into one `W`, the distinct zero-twist
class-number branch, the `mt` implication, and failures when a detector
coordinate, one exponent of the budget, or the class-number factor is
dropped.  These models do not prove class field theory, Lean elaboration,
or RH.

Rejected routes: deriving length from annihilation without finite points;
choosing a new detector after `e` or `n`; using the auxiliary `M=N*l^2` as
the coefficient level; merging `e=0` into `Y_e`;
identifying `v_l` with `addVal_O`; and
re-proving the already paid large-prime receiver.

**RESUME HERE:** independently audit the line-126 `mt` specialization and
the restriction of `H` from the full Selmer module to the same twisted
`shaOdd`; then integrate this compact small/large merge at the existing C1
paragraph.  Keep `exists_detecting_points_hom` and its local/global
class-field inputs explicit and OPEN for independent human reconstruction.
