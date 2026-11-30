# RUN163 — comparison forms nine-field receiver audit

**Date:** 30 November 2026 (post-deadline continuation)
**Lane:** MATH translator; manager-assigned exact receiver audit
**Source pin:** `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`
**Lean / Mathlib pins:** Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`

## Result

The nine values unpacked from `exists_comparison_forms` at
`New/Rows/LiftVolumeHeight.lean:108` are all live at the exact
`heightLe_liftVolume_ratio` caller.  No field can be deleted by the local linear algebra.  The
common-pairing derivation of `H`, `ad`, `sur`, and `tst` was already paid by structure RUN140; this
checkpoint does not re-prove it.  The new contribution is the exact receiver proof: it shows how
those four fields, the nonzero scalar, the integral and all-conjugate bounds, and the two external
height inputs assemble into the lift-volume ratio bound without changing `j`, the fit family `O`,
or the chosen comparison maps.

This is a SOURCE-MATCHED human audit of one root-reachable caller.  It is not a shorter native body,
a Lean replay, a determinant-ratio replacement, a dependency retirement, or an RH proof.

## Authenticated evidence

- `New/Rows/ComparisonForms.lean`: blob
  `14ef893c54f5db837ea7e4f143b2b1a444b89b5a`, SHA-256
  `9eaff7d9d71c050a20509b2d4b2ea811e12020f153e6f5371a819b6c8aef7b02`.
- `New/Rows/LiftVolumeHeight.lean`: blob
  `87938141d4103b485fd5a7125721798f65f973f1`, SHA-256
  `650f05b34e098963f507f91ccb034bc0ed513e563695216d8c1f15bd35061a17`.
- `New/Rows/HeckeValueHeight.lean`: blob
  `f61d2e3c521863d4f814e3338e37c4e2c2fd1f84`, SHA-256
  `9ea7d2391dd74c93eecacbc9919eda761117504604238be09bb3f0125bc83f4b`.
- `New/Selmer/FitTwists.lean`: blob
  `c62935a73ccbef6c7fc42f45c83f111e811a5825`, SHA-256
  `2bc85633c57272bf895de64abfb67495e05119d4e3d29a4e5388605307a42b89`.
- Existing common-pairing audit `structure/2026-11-29_RUN140_SPRINT_COMPARISON_PAIRING_CALLER.md`:
  blob `d7f5fe95b7189ce1ffd48725405053cd14e6dcf9`, SHA-256
  `5d38ed861612f72805ffe01fec345fc6fc9d5537b605fcc8f0ba2addb9e2e3a8`.

There is one direct compact-source consumer of `exists_comparison_forms`:
`heightLe_liftVolume_ratio` at `LiftVolumeHeight.lean:103–127`.

## The exact nine unpacked values

The source binds

```lean
obtain ⟨γ, A, gl, H, ad, sur, tst, int, S⟩ := exists_comparison_forms j
```

These are nine Lean values, although `H` itself contains two mathematical clauses.

| Value | Exact content | First receiver use |
|---|---|---|
| `γ` | one complex scalar for every twist | inside `H`, `ad`, and the determinant identity `V` |
| `A` | a common map from tables onto untwisted good forms | `ad`, `sur`, converted testedness, and nonvanishing of `T` |
| `gl` | the original comparison form for each twist | compressed Gram determinant, integral and archimedean estimates |
| `H` | `γ ϑ ≠ 0` **and** `‖γ ϑ/γ 1‖² = Γ(ϑ)/Γ(1)` | nonzero determinant at 114–115; ratio substitution at 124 |
| `ad` | `u_ϑ* ∘ gl_ϑ = γ_ϑ A` | converted testedness at 110–111 and determinant identity at 113 |
| `sur` | `A` is surjective | makes `A*` injective, hence the common determinant factor nonzero at 115 |
| `tst` | every `gl_ϑ(A* y)` is tested against the native Hecke/orthogonal subspaces | converted at 110–111, then used in both determinant bounds |
| `int` | `gl_ϑ ζ` is integral at every prime away from the twist level when conjugate table coordinates have gauge at most one | p-adic determinant bound at 126–127 |
| `S` | the all-conjugate norm bound for `gl_1` | archimedean determinant bound at 119–120 |

`j` is the same `D.LiftIndex` throughout.  The fit datum `O : D.IsFitFamily θ` is chosen before the
comparison forms and is not reconstructed from them.  The maps `A` and `gl` are likewise fixed once;
no field is allowed to use a separately chosen comparison system.

## What RUN140 already pays

The shared pairing identity at `ComparisonForms.lean:81–111` is

\[
 \overline{\kappa_\vartheta}
 \langle F,u_\vartheta^*\,gl_\vartheta z\rangle
   =\sum_i a_i I_i(F,z_i),
\]

where the nonzero coefficients `a_i` and the right side are independent of the twist.  RUN140
already reconstructs the following consequences at the exact source contexts:

1. `κ_ϑ≠0`, using the full detector
   `eq_zero_of_integral_fNatural_tableTheta` and the positive row dimension;
2. with `γ_ϑ=conj(κ_1/κ_ϑ)`, the common-map identity `ad`;
3. surjectivity of `A`, by applying the detector to `range(A)ᗮ`; and
4. `tst`, by combining `tableTheta_adjoint_eq_zero` with the same pairing at twist `1`.

Those four deductions are therefore a duplicate already paid and are only imported here.  In
particular, this audit does not infer the deep detector or pointwise Hecke vanishing from generic
finite-dimensional linear algebra.  The two remaining source clauses are supplied independently by
`comparisonForm_mem_integralForms` (113–126) and `normSqAt_comparisonForm_le` (128–163).

The second part of `H` also uses the exact native normalization from
`cosetKernelSum_eq_fNatural`: `‖κ_ϑ‖²=C/Γ(ϑ)`.  Because all `κ_ϑ` are nonzero, `C` is nonzero and

\[
 \left\lVert\frac{\gamma_\vartheta}{\gamma_1}\right\rVert^2
 =\frac{\lVert\kappa_1\rVert^2}{\lVert\kappa_\vartheta\rVert^2}
 =\frac{\Gamma(\vartheta)}{\Gamma(1)}.
\]

This is the exact ratio in `H`; no independently normalized scalar is substituted.

## Receiver derivation

Write `u_ϑ=D.goodLift ϑ j`, `L_ϑ=range(u_ϑ)`, `d=dim goodForms`, and

\[
 C_\vartheta=\operatorname{compressedGramOp}
   (\mathrm{smallHookNumber}\ j)\,L_\vartheta\,gl_\vartheta,
 \qquad q_\vartheta=\det C_\vartheta.
\]

The native lift is injective, so `dim L_ϑ=d` (`d` at line 109).  Taking adjoints in `ad` gives

\[
 gl_\vartheta^*u_\vartheta
   =\overline{\gamma_\vartheta}\,A^*.
\]

This same equality converts the stored testedness of `gl_ϑ(A* y)` into testedness of
`gl_ϑ(gl_ϑ* z)` for every `z∈L_ϑ` (lines 110–111).  The conversion uses scalar compatibility of
`A*`; it does not assert that `gl_ϑ* z` or `gl_ϑ z` vanishes.

Apply `det_compressedGramOp` to the same `u_ϑ,gl_ϑ`:

\[
 \operatorname{normDet}(u_\vartheta)^2 q_\vartheta
 =h_j^d\operatorname{normDet}
      (\overline{\gamma_\vartheta}A^*)^2. \tag{1}
\]

Here `h_j=smallHookNumber j` is nonzero.  Surjectivity of `A` makes `A*` injective, while
`H.1` makes every `γ_ϑ` nonzero.  Therefore the right side of (1) is nonzero, so `q_ϑ≠0`; this is
exactly `T ϑ` at lines 114–115.  Neither surjectivity nor scalar nonvanishing is redundant.

Since `q_ϑ≠0`, `C_ϑ` is invertible.  If `gl_ϑ* z=0` for `z∈L_ϑ`, the definition of `C_ϑ` gives
`C_ϑz=0`, hence `z=0`.  This is the separation hypothesis `sep ϑ` needed by both determinant
estimates; it is not a new global separation theorem.

Now divide equation (1) for `ϑ=(θ ι)^j` by its instance for `ϑ=1` **before** taking height bounds.
Using `H.2` gives the exact factorization

\[
 \frac{\lambda_j(1)}{\lambda_j(\vartheta)}
 =\frac{q_\vartheta}{q_1}
   \left(\frac{\Gamma(\vartheta)}{\Gamma(1)}\right)^{-d}, \tag{2}
\]

where `λ_j(ϑ)=liftVolume ϑ j`.  Nonzero `q_1,q_ϑ` from `T` justify every division.  Line 124 is the
native equality witness for (2); it retains `H.2`, `V 1`, and `V ϑ`.

The two factors in (2) are bounded by distinct, still-live inputs:

- For `q_ϑ/q_1`, `O.denominator_le j` supplies the p-adic denominator data.  The numerator's
  archimedean bound uses `sep 1`, converted `tst 1`, and `S`; its p-adic bound uses `sep ϑ`,
  converted `tst ϑ`, `int`, and the fit-family denominator witness `g' ι`.
- For `(Γ(ϑ)/Γ(1))^{-d}`, the separate theorem
  `heightLe_inv_heckeValueProd_div O j` at `HeckeValueHeight.lean:223–237` is raised to the power
  `d`.  It is not proved by `H`; `H` supplies only the equality that identifies the factor.

`O.heightLe_of_eq_zpow_mul` combines these two height witnesses with (2).  The final scalar
inequality at line 122 uses the original `Data.le_of_hasLogBound` and preserves the exact budget

\[
 d\,k\,(\log B\,B_0-\operatorname{dirCost}).
\]

Thus all nine unpacked values and both external height inputs are used at one common caller.

## Adaptive branch decision and failed routes

Three local branches were checked.  Re-proving the common pairing would duplicate RUN140.
Replacing testedness by surjectivity fails: a surjective common map does not control the native
Hecke-orthogonal test spaces.  Dropping `γ_ϑ≠0` or surjectivity makes the right side of (1) capable
of vanishing, so `q_ϑ≠0` and all subsequent divisions are unavailable.  The least-resistance live
branch is therefore the exact receiver audit above.  After establishing `T`, the shared state
`sep ϑ` is propagated to both archimedean and p-adic estimates instead of reconstructing kernel
injectivity twice.

Run:

```bash
python3 -m py_compile research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run163_comparison_forms_receiver.py
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run163_comparison_forms_receiver.py
```

The verifier authenticates the four pinned source files and RUN140, checks the unique caller and
all nine receiver anchors, and executes exact rational determinant/ratio controls.  These controls
validate the displayed finite-dimensional identities and the necessity of nonzero factors, not the
deep theta detector, automorphic estimates, Lean elaboration, or RH.

Actual stdout was `RUN163 PASS`: 5 authenticated files, 34 anchors, one unique source caller, 1,728
determinant-identity checks, 1,728 dual-injectivity checks, 648 exact ratio checks, and one explicit
testedness counterexample.  No native Lean executable was invoked, so this checkpoint reports no
Lean `PASS`.

**Status:** the `exists_comparison_forms` nine-field receiver at `heightLe_liftVolume_ratio` is
accepted as a source-matched conditional human derivation.  RUN140's pairing/detection inputs,
`O.denominator_le`, `heightLe_inv_heckeValueProd_div`, and the automorphic integral/norm suppliers
remain required; no native source is retired.

**RESUME HERE:** editor may replace the existing receiver paragraph by equations (1)–(2) and the
nine-field table, linking RUN140 rather than repeating its pairing proof.  The next distinct MATH
action, only if assigned, is the exact `LiftVolumeHeight.lean:118–127` height-budget arithmetic and
same-context `HeightLe` composition; do not reopen `ComparisonForms.lean:81–115` or the URT
determinant-body search.
