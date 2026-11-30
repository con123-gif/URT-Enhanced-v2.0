# RUN162 — denominator prime-triangle to diagonal-operator caller audit

**Date:** 30 November 2026 (post-deadline continuation)
**Lane:** MATH translator; manager-assigned audit of the exact denominator caller
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

The transport at `New/Selmer/DenominatorBound.lean:98–132` from the prime-triangle theorem to
`BaseLevel.exists_diagOp_mem_ellIntegralForms` is mathematically complete **conditional on its
imported native theorems**.  Its two apparent gaps are in fact discharged at the caller:

1. the neighbourhood used to choose the Taylor–Wiles Frobenii covers both possible base-level
   eigensystem states (all normalised characteristic polynomials have root `1`, or a regular Ribet
   normaliser exists); and
2. the exponent is chosen one level deeper, `ℓ^(ν+1)`, after `ν` strictly exceeds the finite
   valuation of the exact Higman/denominator factor required by the diagonal-operator theorem.

This is a source-matched human proof of the **transport**, not a new proof of the prime-triangle,
Hecke-string, one-prime tie, Ribet-column, or diagonal-operator theorems.  The native declarations
remain in place.  No Lean replay, source subtraction, terminal dependency audit, or RH closure is
claimed.

## Authenticated source and exact premises

- `New/Selmer/DenominatorBound.lean`: blob
  `5889d96fe1a6ad7926e0df09a7d183232f91c534`, SHA-256
  `263b44d5501b1da008d0597dbcbcbbbe9baecabcafa1b7ed67f14ef5e8265f10`.
- `New/Selmer/TrianglePrimes.lean`: blob
  `b827965b6067ce391e85efd83fcc919fcd75848c`, SHA-256
  `a68cff86f891cf84a3562fcf4a54301bc7f0ce49c17ffac0d07f9471e4024409`.
- `New/Selmer/HeckeString.lean`: blob
  `e687e4e029036374decd6f30a289c0f709212cc2`, SHA-256
  `b0ab39c1906229999542644d755abe4b347d6a357eca5f47077bc31ac410cbd2`.
- `New/Patching/OnePrimeTie.lean`: blob
  `d161966411413f049b0ae5a6baee8fdd4bcc0a26`, SHA-256
  `850c82f6e1861c4dffb4299b7d6af165b4f15ef249ccb400e7f077a23749b2de`.
- `New/Selmer/Corepresentable.lean`: blob
  `3e401695d96b8ea826d60dadf0174d366f85d37c`, SHA-256
  `6d5e2df61ac7698c9de9f2412dea83047dfdfa52cab65985d90dea68efaa3be0`.

The original theorem `denominatorLe_rowBudget` retains every quantified input: `P,D,ℓ,ι,ϑ,hq`,
the finite index types `r,n`, `O,E,Z`, and the cut hypothesis `hw`.  Inside that context the exact
inputs to `exists_isPrimeTriangle` are:

1. `t = O.rankDiff`;
2. the cyclotomic-field embedding `D.algebraMap_mem_cycloField`;
3. `N + O.rankDiff < D.h₂`, obtained only after rewriting with `hc.rank_le.2` and then applying
   `D.nat_lt_of_hasLogBound`;
4. the full family
   `(cycChar Ω ℓ g₁ ^ a).1 - 1 ∣ ℓ^h` for `0 < a < O.rankDiff`, again after the same rank rewrite;
5. `ℓ ≤ D.h₂² ∨ h = 0` from `exists_cycChar_pow_sub_one_dvd`; and
6. `4 ≤ numInfPlaces D.E` from `D.nat_le_of_hasLogBound`.

Nothing in this caller weakens or drops the hypotheses of `exists_isPrimeTriangle`.

## The shared Frobenius neighbourhood

Put

\[
  s=\{x:\text{base eigensystem}\mid
      \forall g,\ \operatorname{charpoly}(N_x(g))(1)=0\}.
\]

For each requested power `ν` and element `g`, `exists_eventually_no_eigenvalue_one` is applied to
the continuously twisted representation
`hq.2.1.isLocallyConstant.continuous.smul (continuous_val.comp (hR h𝓧).continuous)` and to the
sequence `γ^i`.  The displayed equality at the caller uses all of:

- `γ` lies in the relevant inertia set (`hγ`);
- the auxiliary inverse avatar is `1` there (`hq.2.1.eq_one_of_mem_inertiaAbove`);
- the scalar-inertia identity `h₀`; and
- the unit-separation estimates `hy ν` for powers `1,…,4·card n+2`.

It returns an index `i` and a neighbourhood `hσ` of `γ^i` where the characteristic polynomial at
`1` has norm at least `1`.  The element supplied to the prime-triangle theorem is exactly
`δ=γ^i`.  Its cyclotomic character is `1`: the source proves this with
`cycChar_eq_one_of_mem_inertiaAbove`, after transporting the same inertia membership through
`hγ`.  Thus the required equation `cyc(δ)=1` is not inferred merely from a power.

The set `W` whose Frobenii are requested is the intersection of three live conditions:

1. the place is off `badPlaces D ℓ`, off its conjugate, and off the base level;
2. for every `x∈s`, the generic Hecke-string conclusion of
   `eventually_heckePoly_eq_string_mul` holds; and
3. its Frobenius lies in the preimage of `hσ`.

`inter_mem_inf` combines (1)–(2) with (3) once.  Consequently the returned
`Q.frobData k ∈ W` shares the same place and context across both later branches; the caller does
not rescan for separate primes.

## Exhaustive eigensystem split at the diagonal-operator caller

The hypothesis `he` of `exists_diagOp_mem_ellIntegralForms` is proved for an arbitrary
auxiliary-level eigensystem `x` under four exact premises: base-level membership `m`,
`aeval (b x) z' ≠ 0`, and the Hecke-separation condition saying that every Hecke operator vanishing
at `x` has value of norm `<1` at the distinguished system `π`.

First, apply the separation condition to the Hecke-algebra element

\[
  u_{g,k}=\operatorname{coeff}_k\!\bigl(\operatorname{charpoly}N_x(g)\bigr)
          -\operatorname{coeff}_k\!\bigl(\operatorname{charpoly}N_{x_0}(g)\bigr).
\]

Membership of `u_{g,k}` in the Hecke algebra is exactly
`charpoly_mem_heckeAlgebra`; evaluation at `x` is `sub_self`.  Hence every coefficient is within
norm `<1` of the corresponding coefficient at `x₀`.  This is the congruence consumed by the
selected Frobenius datum `s₅ k`.

Second, `x` must lie in `s`.  If it did not, the already selected normaliser `θ` has nonzero
determinant at `x`.  The algebraic relation `hz'` then gives `aeval (b x) z'=0`, contradicting the
explicit nonvanishing premise.  This is the `by_contra (h₀ <| hz' …)` term at lines 124–126.
Therefore the `x∈s` Hecke-string event applies and produces an integral polynomial `e(k,x)` with

\[
  \operatorname{HasRootString}(x,k,e(k,x)),\qquad e(k,x)(1)=1.
\]

The polynomial required by the diagonal theorem is the finite product over all base eigensystems.
The selected factor divides that product (`Finset.univ.dvd_prod_of_mem`), and `Polynomial.map_dvd`
preserves this divisibility after coefficient extension.  Transitivity therefore upgrades the
individual `HasRootString` witness to the product witness.  Also

\[
  \left(\prod_x e(k,x)\right)(1)=\prod_x e(k,x)(1)=1,
\]

which is the exact final premise passed to `ribet_columns`.  There is no missing third
eigensystem case: nonmembership in `s` is ruled out by `aeval (b x) z'≠0`, while membership in `s`
is handled by the shared generic Hecke-string event.

## Exact valuation threshold

The diagonal-operator theorem asks for

\[
 (2(\operatorname{card}n)!)
   \bigl(z'.\operatorname{coeff}(0)\,c^2\bigr)^{\operatorname{card}J+1}
 \mid \ell^{\nu_Q}.
\]

The algebraic-polynomial choice supplies a nonzero coefficient (`hθ`), so the valuation used in
`ENNReal.exists_nat_gt` is finite.  The caller chooses a natural `ν` strictly larger than that
valuation, then invokes the prime-triangle family at `ν.succ_pos`.  Thus its Taylor–Wiles set has
modulus `ℓ^(ν+1)`, not merely `ℓ^ν`.  The source term

```lean
dvd_iff_ellVal_le.2 <|
  (hν ...).le.trans <| by simp [w]
```

first converts strict domination to a weak valuation bound and then compares with
`ellVal(ℓ^(ν+1))`.  This proves the exact divisibility above at exponent `ν_Q=ν+1`.  Nonzeroness is
essential: if the denominator factor were zero its `ellVal` would be `∞`, and no natural exponent
could dominate it.

Finally, `ribet_columns hc hq hh tri …` consumes the *same* prime triangle `tri`, the product
polynomials whose evaluations at `1` are `1`, the row data `hR/hS₀/hL`, the regular normaliser
`θ`, and the trace-ideal premise.  Its returned Ribet element and valuation bound supply the last
hypothesis of `exists_diagOp_mem_ellIntegralForms`.  The latter then returns the scalar system `s`,
its required valuation bound, and the stated preservation of `BaseLevel.ellIntegralForms`.

## Adaptive branch decision and verification

Three local routes were checked: (a) re-prove the prime-triangle theorem, (b) build separate
Frobenius sets for `s` and `sᶜ`, or (c) audit the existing shared intersection and transport at the
actual diagonal caller.  Route (a) duplicates an imported theorem; route (b) loses the single
context-bound Frobenius datum required downstream.  Route (c) closes the caller transport and is
therefore the least-resistance root-reachable result.  After the non-`s` state is obstructed by
`hz'`, resistance is recomputed and the live `s` state is propagated directly into the already
selected Hecke-string event.

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run162_denominator_prime_triangle_diag.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run162_denominator_prime_triangle_diag.py
```

The verifier authenticates the five pinned source files and exact caller/theorem anchors.  It also
exhaustively checks the logical two-state split, finite-product divisibility/evaluation transport,
and the strict-valuation/successor-exponent calculation, including the zero-factor obstruction.
These checks do not constitute Lean elaboration or proofs of the imported analytic and automorphic
theorems.

Actual stdout was `RUN162 PASS`: 5 authenticated files, 39 exact anchors, 8 exhaustive state
checks, 36 product-transport checks, 710 valuation/successor checks, and 1,900 inertia-power checks.
No native Lean executable was invoked, so this checkpoint deliberately reports no Lean `PASS`.

**Status:** the manager-assigned prime-triangle → integral diagonal-operator caller transport is
accepted as a conditional human derivation with all inputs preserved.  The imported native
suppliers, the later use of the returned operator at lines 133–166, the denominator theorem as a
whole, and the global RH reconstruction remain OPEN pending their own audits.

**RESUME HERE:** editor may insert the exhaustive eigensystem split and successor-exponent
paragraphs at the existing denominator seam.  The next distinct MATH action, if assigned, is to
audit the later `diagOp` integral-form receiver at `DenominatorBound.lean:133–166`; do not re-open
the normaliser construction at lines 82–97 and do not retire any imported theorem from RUN162.
