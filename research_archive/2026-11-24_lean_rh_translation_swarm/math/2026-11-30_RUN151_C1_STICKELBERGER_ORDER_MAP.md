# RUN151 — the weak Stickelberger order map is an inertia/Gauss-sum argument

Date: 2026-11-30  
Lane: MATH translator  
Status: **source-matched human derivation; source/finite audit passed; Lean replay
and independent audit pending; no RH closure**

## Exact theorem, revision, and downstream caller

Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
The source file is

```text
grh-compact/src/Lib/Cyclotomic/Stickelberger/GaussSums.lean
SHA256 f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270
lines 65--89, theorem stickelberger
```

Retain every original quantifier.  Let `r` be nonzero, `p` prime, `B` a
closure place with `B.valuation p < 1`,

```text
chi : AddChar (ZMod r) (MulChar (ZMod p) (O Omega)),
g   : ZMod r -> DiscreteUnits Omega.
```

Assume

1. `hg`: `g(t)` is the Gauss sum of `chi(t)` against `psi` for every `t`;
2. `hpsi`: the additive character `psi` is primitive;
3. `w`: the family `chi` is primitive, so `chi(t)=1` exactly when `t=0`;
4. `cp`: `p` and `r` are coprime.

Then there is an injective additive homomorphism

\[
 S:\mathbf Z/r\mathbf Z\longrightarrow \mathbf Q/\mathbf Z
\]

such that, for every `t`,

\[
 \operatorname{fracRep}(S(t))
   =\operatorname{ord}_{B}(g(t)).                         \tag{1}
\]

The direct consumer is `exists_jacobi_family` at the same file, lines
102--123.  Line 113 obtains this `S`; lines 114--116 use its injectivity to
put every required torsion point in `S.range`; lines 117--123 extend a
Gauss-sum expression along `S` and obtain the equivariance, unit, and
`floorDiff` clauses consumed by the component annihilator.  Thus this is a
root-reachable C1 supplier, not an isolated reformulation.

## 1. Normalize the place and define the candidate map

`exists_isPlaceOver_prime hB` supplies a rational finite place `v` below
`B` and an `IsPlaceOver` witness `hv`, normalized by

\[
 \operatorname{ord}_{B}(p)=1.                              \tag{2}
\]

`smul_gaussSum g hg` supplies an additive map `K_sigma` for every
`sigma in Gal(Omega/Q)` and the exact covariance law

\[
 \sigma g(t)=K_\sigma(a_\sigma t)\,g(a_\sigma t),          \tag{3}
\]

where `a_sigma=cycCharMod(Omega,r,sigma)`.  Multiplication in
`DiscreteUnits` is written additively in the Lean source.

Define

\[
 S(t)=\big[\operatorname{ord}_{B}(g(t))\big]\pmod{\mathbf Z}.\tag{4}
\]

The difficult point is not the definition but its additivity.

## 2. Why the order defect is an integer

For `a,b in Z/rZ`, put, in multiplicative notation,

\[
 d(a,b)=\frac{g(a+b)}{g(a)g(b)}.                            \tag{5}
\]

Let `sigma` lie in the inertia group at `B`.  Coprimality and `hB` give

\[
 B.\operatorname{valuation}(r)=1,
\]

by `Nat.Coprime.valuation_eq_one`.  Therefore
`cycCharMod_of_mem_inertiaGroup` gives `a_sigma=1` modulo `r`.  Applying
(3) to the three factors of (5), the `K_sigma` terms cancel because
`K_sigma` is additive:

\[
 \sigma d(a,b)
 =\frac{K_\sigma(a+b)g(a+b)}
        {K_\sigma(a)g(a)K_\sigma(b)g(b)}
 =d(a,b).                                                   \tag{6}
\]

The local ramification lemma
`IsPlaceOver.ordRat_int_of_inertia_fixed` now gives

\[
 \operatorname{ord}_{B}d(a,b)\in\mathbf Z.                 \tag{7}
\]

Since order is additive on `DiscreteUnits`, (7) is precisely

\[
 \operatorname{ord}_{B}g(a+b)-\operatorname{ord}_{B}g(a)
 -\operatorname{ord}_{B}g(b)\in\mathbf Z.                  \tag{8}
\]

Taking classes modulo the integers proves `S(a+b)=S(a)+S(b)`.  This is the
entire `AddMonoidHom.mk'` obligation at lines 74--77.  No ideal
factorization or Davenport--Hasse product is used here.

## 3. Put every order in the fundamental interval

Write

\[
 v_t=\operatorname{ord}_{B}(g(t)),\qquad \chi_t=\chi(t).
\]

First, every Gauss sum is an algebraic integer, so
`hv.ordRat_nonneg_iff` gives

\[
 v_t\ge 0.                                                  \tag{9}
\]

If `chi_t` is nontrivial, each value of the additive character is a
`p`-th root of unity.  `residue_eq_one_of_pow_prime_eq_one` reduces every
such value to `1` modulo the centre prime of `B`.  Consequently

\[
 \tau(\chi_t,\psi)\equiv\tau(\chi_t,1)=0\pmod{\mathfrak p_B},\tag{10}
\]

where the last equality is `gaussSum_one_right` for a nontrivial
multiplicative character.  Because `g(t)` is a `DiscreteUnit`, it is
nonzero.  Equations (9)--(10) and `ordRat_eq_zero_iff` therefore sharpen
to

\[
 v_t>0\quad\text{when }\chi_t\ne1.                         \tag{11}
\]

For the upper bound, the standard Gauss-sum product identity
`gaussSum_mul_gaussSum_eq_card` identifies `p/g(t)`, up to the root-of-unity
factor already normalized by the identity, with the Gauss sum for the
inverse nontrivial character.  Applying (11) to that inverse character and
using (2) yields

\[
 0<\operatorname{ord}_{B}(p/g(t))=1-v_t,
 \qquad\text{hence }v_t<1.                                 \tag{12}
\]

If `chi_t=1`, primitivity of `psi` and `gaussSum_one_left` give
`g(t)=-1`, hence `v_t=0`.  Combining both cases,

\[
 0\le v_t<1\quad\text{for every }t.                        \tag{13}
\]

By (4), `S(t)` is the class of `v_t`; (13) says that `v_t` itself is the
unique representative in `[0,1)`.  This proves (1), exactly the local lemma
`L` at lines 83--86.

## 4. Injectivity

Suppose `S(t)=0`.  Equation (1) gives `v_t=0`.  If `t` were nonzero,
primitivity `w.zmod_char_eq_one_iff` would give `chi_t != 1`, and (11) would
give `v_t>0`, a contradiction.  Hence `t=0`, so `ker S=0` and `S` is
injective.  This is lines 87--89.  Notice that primitivity of `chi` is used
only here (and to translate `t ne 0` into nontriviality); it is not silently
replaced by mere nontriviality of the family.

## 5. Correction to the earlier interpretation

RUN150 correctly identified `stickelberger` as the first named classical
supplier, but its description as requiring the full Stickelberger
factorization was too coarse.  The actual source body at lines 70--89 uses:

1. the already proved Galois covariance `smul_gaussSum`;
2. inertia-fixed order integrality;
3. algebraic integrality of Gauss sums and reduction of `p`-th roots to one;
4. the trivial-character Gauss-sum identities; and
5. the inverse-character Gauss-sum product identity.

It does **not** invoke the later Davenport--Hasse distribution clause, the
principal-unit shift, complex norms, or an explicit ideal factorization.
The file attributes the surrounding known theory to Washington, section
6.2, but this derivation does not use an additional unstated statement from
that section.  The exact Lean proof is therefore a short consequence of the
five named local inputs above.  For an independent human reconstruction,
those inputs still require proofs; they have not been converted into axioms
or declared retired.

The first remaining backward supplier on this route is

```text
Lib/ClassField/Places/DecompositionLocal.lean:169--171
IsPlaceOver.ordRat_int_of_inertia_fixed
```

whose source proof descends an inertia-fixed unit to the decomposition
fixed field and applies integrality of the normalized discrete valuation.
That is the next human step.  The Gauss-sum product identity is a separate
parallel primitive; neither is missing from the native Lean source.

## Adaptive-route record

- Full Davenport--Hasse reconstruction: retained for the separate detector,
  but backtracked for this order-map caller because no distribution output is
  consumed.
- Full Stickelberger ideal factorization: not selected; the actual theorem
  body already proves the weaker result from local inertia and elementary
  Gauss-sum identities.
- Component annihilator algebra: merged with RUN150 and not repeated.
- Selected state: equations (5)--(13), because they discharge the precise
  `stickelberger` interface used at `exists_jacobi_family:113--116`.

## Verification and limitations

Executed `verify_run151_c1_stickelberger_order.py` against the pinned compact
checkout.  It verifies five exact source SHA256 hashes, 25 theorem/dependency
anchors, the exact downstream use, exhaustive formal `K`-cancellation in the
inertia-fixed defect, rational fundamental-interval arithmetic, cyclic
injectivity models, and three negative controls (nontrivial inertia action,
nonprimitive character, and loss of strict inverse positivity).

Observed output:

```text
RUN151 source/finite audit PASS
source_hashes=5 anchors=25
inertia_cancellation=473882 interval_checks=3240
cyclic_injectivity=203085 downstream_anchors=4
negative_controls=3
scope=human weak-Stickelberger derivation; not Lean, full Jacobi, detector, or RH proof
```

No `lake` or `lean` executable is present locally.  This is a reproducible
source/finite certificate, not a Lean replay, an independent proof of every
named imported lemma, a Jacobi-family proof, or an RH proof.  The shared
detector still needs the distribution and principal-unit clauses identified
by the manager/kernel audit.

## RESUME HERE — single next action

Derive `IsPlaceOver.ordRat_int_of_inertia_fixed` at
`DecompositionLocal.lean:169--171` in human terms: identify the inertia-fixed
element in the decomposition fixed field, normalize its discrete valuation,
and prove the value is integral with every field/place hypothesis retained.
Do not repeat the component annihilator or discard the detector's separate
Davenport--Hasse and principal-unit dependencies.

