# RUN139 — C1 relative duality reduced to one scalar quotient–torsion equivalence

**Cycle:** 29 November 2026, 18:37 GMT.  **Lane:** MATH translator, current 18:12 manager assignment.  **Status:** manuscript-ready reduction and finite-model/source audit; not Lean-checked, not native-verified, and not an RH proof.  Credits: Levent Alpöge, Larry Sernau, Cornelius Lytollis (@con123-gif), Anthropic/Claude collaborators, and ChatGPT/Codex.

Pins read before work: sprint directive `6369213f644dce0fd862090490e048b4723ba17e`; compact source `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`; current mission blob `d659bda372380d2f4ce11ced0abb469a0bff9e64`; current spine, obligations, manager board, protocol, `AGENTS.md`, and all five linked URT checkpoints.  Accepted native baseline remains frozen.  This closes no ledger item and edits neither canonical spine nor ledger.

## 1. Scalar lemma that removes the residue-field obstruction

Let `O` be the compact source DVR, let `a b : O`, assume `a` and `b` are nonzero, and put `p = a*b`.  Write `Q(c)=O/(c)`.  The required coordinate identity is

\[
  \operatorname{length}_O\bigl(Q(p)[a]\bigr)
  = \operatorname{length}_O Q(a)
  = \operatorname{addVal}(a),
  \qquad Q(p)[a]=\{x:a x=0\}.
\]

Use the explicit map

\[
  \mu_{a,b}:Q(a)\longrightarrow Q(ab)[a],\qquad [x]\longmapsto[b x].
\]

It is an equivalence, without counting a finite residue field:

1. Mathlib `Ideal.Quotient.torsionBy_eq_span_singleton a b ha` identifies `Q(ab)[a]` with the cyclic span `O·[b]` when `a` is a non-zero-divisor.
2. Mathlib `Ideal.quotTorsionOfEquivSpanSingleton O (Q(ab)) [b]` identifies that cyclic span with `O / torsionOf([b])`.
3. Direct membership calculation gives `torsionOf([b])=(a)`: `r[b]=0` in `Q(ab)` iff `ab | rb`, iff `a | r`, cancelling the nonzero factor `b` in the domain `O`.
4. Transport length through the resulting linear equivalence (`LinearEquiv.length_eq`), then apply compact `length_quot_span_eq_addVal`.

This is the exact replacement for the rejected cardinality route.  It assumes no finite residue field and introduces no new arithmetic hypothesis.

## 2. Smith-coordinate complement identity

Fix the ambient free lattice `E`, coefficient quotient `Q(p)`, and a full-rank lattice `X` with `pE ≤ X ≤ E`.  Apply `Submodule.exists_smith_normal_form_of_rank_eq` to obtain bases with

\[
  x_i=a_i e_i.
\]

The containment `pE≤X` implies `a_i | p`; choose `b_i` with `p=a_i b_i`.  Under the dual basis, a form `f:E→Q(p)` kills `X` exactly when its `i`th coordinate lies in `Q(p)[a_i]`.  Therefore the scalar lemma, coordinatewise product length, and the Smith quotient decomposition give

\[
  \operatorname{length}(X.\mathrm{compatibleMaps}\;\bot)
   =\sum_i\operatorname{addVal}(a_i)
   =\operatorname{length}(E/X)
   =\operatorname{relLength}(\top,X). \tag{C}
\]

The implementation should use `Module.length_pi_of_fintype`, `LinearEquiv.length_eq`, and the same Smith bases on both sides.  This is the only genuinely new algebraic lemma needed by the relative-duality step.

## 3. Relative duality by exact-sequence cancellation

For `L≤M`, put `D_X = X.compatibleMaps ⊥`.  Then `D_M≤D_L`.  Length additivity in the two quotient towers yields

\[
\begin{aligned}
 \operatorname{relLength}(D_L,D_M)+\operatorname{length}(D_M)&=\operatorname{length}(D_L),\\
 \operatorname{relLength}(M,L)+\operatorname{relLength}(\top,M)&=\operatorname{relLength}(\top,L).
\end{aligned}
\]

The first line is `Module.length_eq_add_of_exact` for the standard injection/quotient sequence; the second is the same theorem transported through `Submodule.quotientQuotientEquivQuotient`.  Substitute (C) for `X=L,M` and cancel the finite terms:

\[
 \boxed{\operatorname{relLength}(M,L)=\operatorname{relLength}(D_L,D_M).} \tag{D}
\]

This avoids proving a double-annihilator equality and preserves every form in the source's `Psi` family.

## 4. Insert (D) into the actual caller

Let `H≤D_L` be the forms whose evaluation vector lies in the supplied submodule `V`, and let `M` be their common kernel.  Only `H≤D_M` is required.  Existing compact lemmas then give

\[
 \operatorname{relLength}(M,L)
 =\operatorname{relLength}(D_L,D_M)
 \le\operatorname{relLength}(D_L,H)
 =\operatorname{relLength}(\mathrm{formsMod},V).
\]

Here the inequality is `relLength_mono`, and the last equality is `relLength_comap`.  Smith-normalize `L≤M`; the determinant of the diagonal inclusion is the product of Smith coefficients.  Existing `addVal_prod`, `length_quot_span_eq_addVal`, and `fittingIdeal.triangle` then produce the same element and cost bound required by `exists_cost_le_relLength`.  No change is needed at either actual call in `New/Selmer/RibetFirstOrder.lean`.

## 5. Exact source/formalization anchors

- Compact `Lib/General/Algebra/FittingDuality.lean` blob `50c522f409cc0214163df1d26b77aede4aa8100a`: `relLength_comap` 62, `relLength_mono` 104, `length_quot_span_eq_addVal` 127, `addVal_prod` 130, `fittingIdeal.triangle` 237–242, `formsMod` 247–249, `exists_cost_le_relLength` 265–280.
- Actual caller `New/Selmer/RibetFirstOrder.lean` blob `a05cb18d1ee62520f104d41361099db4b23cbe1f`: two uses at lines 35 and 46.
- Mathlib `LinearAlgebra/FreeModule/PID.lean` blob `ccb4be6181420bbab0202a633d07c0322ed9be98`: `exists_smith_normal_form_of_rank_eq` 575 and nonzero Smith coefficients 636.
- Mathlib `Algebra/Module/Torsion/Basic.lean` blob `1e1eda9db94fbbfa0bcf2e47dad11753b4926ae8`: `quotTorsionOfEquivSpanSingleton` 148 and `Ideal.Quotient.torsionBy_eq_span_singleton` 924.
- Mathlib `RingTheory/Length.lean` blob `72a0bca13087b3b697144b3787b5f2d60cfb8ed2`: `Module.length_eq_add_of_exact` 168.
- Mathlib `LinearAlgebra/Isomorphisms.lean` blob `f62c871c7f59c8f0370154c872c1cf257990787d`: `Submodule.quotientQuotientEquivQuotient` 202.
- Mathlib `Algebra/Module/Submodule/Map.lean` blob `6a2ab4a1b387595927f4e32abd2c1ec05a2bc036`: exact `compatibleMaps` definition 619–629.

## 6. Executed audit and obstruction

Command executed locally:

```text
python3 verify_run139_scalar_torsion_duality.py --source-root /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact/src
```

The verifier checks pinned compact anchors, every scalar map `Z/p^u → (Z/p^m)[p^u]` for `p∈{2,3,5}`, `1≤m≤7`, all `0≤u≤m`, wrong-multiplier negative controls, and all diagonal lattice flags in ranks 1–4 with ambient exponent up to 5.  This is finite evidence for the formula, not a universal proof.  Native Lean is unavailable in this environment, so no Lean pass is claimed.

Actual exit `0`: `source_anchors=8`, `scalar_models=105`, `negative_controls=63`, `diagonal_flags=271228`, `status=PASS finite-model/source audit only; Lean not executed`.

Dynamic search record: the cardinality branch was retired because it adds an unjustified finite-residue hypothesis; the double-annihilator branch was backtracked because (D) needs only exact-sequence additivity; the surviving path merges every coordinate at the scalar `Q(a)≃Q(ab)[a]` state and reuses the existing determinant triangle.

**RESUME HERE:** implement and Lean-check only the scalar linear equivalence `Q(a) ≃ₗ[O] torsionBy O Q(a*b) a`, using `torsionBy_eq_span_singleton` plus `quotTorsionOfEquivSpanSingleton`; then replay (C) with the existing Smith bases.  Do not add a finite-residue assumption, dispatch a duplicate native job, or reopen the determinant expansion.
