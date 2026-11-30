# RUN152 — inertia-fixed order is integral via the finite stabilizer field

Date: 2026-11-30  
Lane: MATH translator  
Status: **source-matched human derivation; source/finite audit passed; Lean
replay and independent audit pending; no RH closure**

## Exact statement, revision, and caller

Source: `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
Lean 4.35.0, Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
The assigned theorem is

```text
grh-compact/src/Lib/ClassField/Places/DecompositionLocal.lean
SHA256 338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801
lines 169--171, IsPlaceOver.ordRat_int_of_inertia_fixed
```

Retain all original structure.  Let `K` be an embedded number field in the
fixed algebraic closure `Omega`; let the topological group `Gamma` act on
`Omega` with `IsProGalois Gamma K Omega`; let `A` be a closure place over the
finite place `v` of `K`.  For `x : DiscreteUnits Omega`, assume

\[
 g x=x\qquad(g\in I_A),                                    \tag{1}
\]

where `I_A = inertiaGroup Gamma A` and the action is `unitsRep`.  Then

\[
 \exists n\in\mathbf Z,\qquad \operatorname{ord}_{K,A}(x)=n.\tag{2}
\]

The root-reachable caller is `GaussSums.lean:74--77`: it applies (2) to

\[
 d(a,b)=g(a+b)g(a)^{-1}g(b)^{-1}
\]

after proving that inertia fixes `d(a,b)`.  The integral order defect makes
`t -> [ord_B g(t)]` additive in `Q/Z`, which is the RUN151 Stickelberger
order map used by `exists_jacobi_family`.

## 1. Move to the decomposition local field without changing order

Put

\[
 D=D_A=\operatorname{decompGroup}(\Gamma,A),\qquad
 F=\Omega^D.
\]

`IsPlaceOver.decompGroup_spec` says that `(D,F,A)` is `IsLocalGalois`:
`F` is henselian for the valuation induced by `A`, its valuation ring is a
DVR, and its residue field is finite.  It also says that every uniformizer
of `K` at `v` remains a uniformizer after mapping to `F`.  Therefore the two
normalized orders agree:

\[
 \operatorname{ord}_{F,A}=\operatorname{ord}_{K,A}.         \tag{3}
\]

This is `ordRat_fixedFieldOf_decompGroup` at lines 138--141.  Thus it is
enough to prove integrality with base field `F` and group `D`.  The top-level
Lean proof performs exactly this rewrite and calls the local lemma
`IsLocalGalois.exists_ordRat_eq_intCast`.

## 2. Use the stabilizer of the one element, not the whole inertia field

Now work in the abstract local setup `(Gamma,k,Omega,A)` with
`G : IsLocalGalois Gamma k A`.  Let

\[
 V=\operatorname{Stab}_{\Gamma}(x).
\]

The pro-Galois action on an algebraic element is locally constant, so `V` is
open.  Consequently

\[
 k'=\Omega^V
\]

is a **finite** extension of `k`, and by construction `x in (k')^times`.
This finite-stabilizer step is essential: the full inertia-fixed field
`Omega^{I_A}` need not be a finite extension, so the source does not apply a
DVR factorization directly there.

Apply `IsLocalGalois.of_finite V`.  It supplies a local-field structure on
`k'` and integers `e,f` satisfying, in particular,

\[
 \operatorname{ord}_{k',A}=e\operatorname{ord}_{k,A},       \tag{4}
\]

where `e` is the ramification index, together with

\[
 I_A\subseteq V\quad\Longrightarrow\quad e=1.              \tag{5}

Assumption (1) is exactly `I_A subseteq Stab(x)`, hence (5) gives `e=1`.
Substituting in (4),

\[
 \operatorname{ord}_{k',A}=\operatorname{ord}_{k,A}.        \tag{6}
\]

No division by a ramification index occurs.  Without the inertia hypothesis,
(4) would give only `e*ord_k(x) in Z`, and `ord_k(x)` could have denominator
`e`.

## 3. The DVR exponent is the required integer

Choose a uniformizer `pi'` of `k'`.  Because `x` is nonzero and lies in
`k'`, the discrete valuation ring factorization
`IsUniformiser.exists_val_eq_zpow` gives an integer `n` with

\[
 A(x)=A(\pi')^n.                                            \tag{7}

The definition of the normalized rational order is encoded by
`IsUniformiser.val_pow_eq_iff_mul_ordRat`:

\[
 A(y)^m=A(\pi')^a
 \quad\Longleftrightarrow\quad
 m\operatorname{ord}_{k',A}(y)=a.                          \tag{8}

Apply (8) to (7) with `m=1` and `a=n`.  It gives

\[
 \operatorname{ord}_{k',A}(x)=n\in\mathbf Z.               \tag{9}

Equation (6) transfers (9) to `k`; equation (3) transfers it from the
decomposition fixed field back to the original number field `K`.  This proves
(2), preserving the exact normalization used by RUN151.

## 4. Exact Lean dependency split

The two-line theorem at `DecompositionLocal.lean:169--171` is a bridge, not
an axiom.  Its proof uses:

1. `decompGroup_spec` and `ordRat_fixedFieldOf_decompGroup` to obtain (3);
2. `IsLocalGalois.exists_ordRat_eq_intCast`,
   `LocalExtension.lean:51--56`, for the finite-stabilizer argument;
3. inside that lemma, `IsLocalGalois.of_finite` for (4)--(5);
4. `exists_isUniformiser`, `exists_val_eq_zpow`, and
   `val_pow_eq_iff_mul_ordRat` for (7)--(9).

The first unpaid theorem for a fully independent human reconstruction is
therefore precisely

```text
Lib/ClassField/Places/LocalExtension.lean:19--49
IsLocalGalois.of_finite
```

and, within it, the two clauses actually needed here are

```text
ordRat k' A = e • ordRat k A
inertiaGroup Gamma A <= V -> e = 1.
```

The rest of `of_finite` (residue-cardinality and quotient-cardinality
formulas) is not consumed by this caller.  It remains in the original shared
theorem and cannot be declared removed without a premise-weakened Lean replay
and dependency audit.

## 5. Correction to RUN151 and route selection

RUN151's phrase “descends an inertia-fixed unit to the decomposition fixed
field” was imprecise.  The source performs two distinct changes of base:

1. it rewrites the normalization from `K` to the decomposition fixed field
   `F=Omega^D`;
2. it then places `x` in the finite stabilizer field `k'=Omega^Stab(x)`.

The second field, not `Omega^{I_A}` in general, is where the DVR exponent is
taken.  Inertia containment is used to prove that `k'/k` is unramified at
the chosen place (`e=1`), not to claim that the full inertia field is finite.

Adaptive search considered three local states:

- direct use of the inertia-fixed field: backtracked because it need not be
  finite;
- extraction from a finite Galois orbit: merged with the open-stabilizer
  state, which is the exact source construction;
- finite stabilizer plus ramification scaling: selected, because it gives
  the exact integer without dividing in `Q` and feeds RUN151 unchanged.

## Verification and limitations

Executed `verify_run152_c1_inertia_integrality.py` against the pinned compact
checkout.  It verifies six source SHA256 hashes, 28 exact anchors, the direct
Gauss-sum caller, the complete bridge dependency chain, finite cyclic
stabilizer/inertia containment models, normalized valuation scaling, and
three negative controls: missing inertia containment, ramification index
greater than one, and loss of discreteness.

Observed output:

```text
RUN152 source/finite audit PASS
source_hashes=6 anchors=28 bridge_dependencies=7
stabilizer_models=4038 valuation_scaling=1500 uniformizer_models=41
negative_controls=3 downstream_anchors=3
scope=human inertia-integrality derivation; not Lean, of_finite, Jacobi, detector, or RH proof
```

No local `lake` or `lean` executable is available.  This is a source/finite
certificate, not a Lean replay or an independent proof of `of_finite`.  It
does not discharge the detector's Davenport--Hasse/principal-unit inputs,
the finite-prime Frobenius-to-inertia supplier, or RH.

## RESUME HERE — single next action

Derive the two caller-relevant clauses of `IsLocalGalois.of_finite` at
`LocalExtension.lean:19--49`: show that a uniformizer of `k` has `k'`-order
`e`, hence `ord_{k'}=e*ord_k`, and prove `e=1` when the inertia group lies in
the open subgroup `V`.  Retain the finite-extension, henselian, DVR, and
finite-residue-field hypotheses; do not repeat RUN151 or merge the separate
Jacobi detector.

