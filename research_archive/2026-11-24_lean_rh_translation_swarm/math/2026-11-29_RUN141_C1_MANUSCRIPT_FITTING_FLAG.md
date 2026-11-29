# RUN141 — manuscript-ready C1 Fitting flag at both Ribet callers

**Cycle:** 29 November 2026, 20:35 GMT. **Lane:** MATH translator, 20:15 manager assignment. **Status:** complete human proof of the original abstract Fitting step, with source and finite-model audit; the original native theorem is retained. No new Lean theorem, native replay, source deletion, or RH closure. Credit Levent Alpöge, Larry Sernau, Cornelius Lytollis (@con123-gif), Anthropic/Claude collaborators, and ChatGPT/Codex.

Pins read before work: sprint directive `6369213f644dce0fd862090490e048b4723ba17e`; mission blob `d659bda372380d2f4ce11ced0abb469a0bff9e64`; 20:15 manager board; spine blob `735a7b1dcbbdb86653fb6aa1f884aa6af60e8d12`; ledger blob `104c4414488b6ca3df7ecf8303aae5866bc3dbf7`; compact source `lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`; Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`; all five mandatory URT checkpoints. RUN132 remains frozen. Canonical manuscript, ledger, workflows and schedules are untouched.

## The statement actually needed

Let `O` be a DVR, `R` a commutative `O`-algebra, `E=O^n`, and `Φ:E→R^ι`. Let `N≤R^ι`, `p≠0`, and assume `Φ(pE)≤N`. Put `A=Unit→O/(p)`. For `z:G→E` and `V≤(G→A)`, define

\[
 L=\Phi^{-1}N,\qquad
 D(J)=\{\Psi:E\to A:\Psi(J)=0\},\qquad
 \operatorname{ev}(\Psi)=\Psi\circ z,
\]

and

\[
 H=D(L)\cap\operatorname{ev}^{-1}(V),\qquad
 M=\{v\in E:\Psi(v)=0\text{ for every }\Psi\in H\}.
\]

Then there are `c∈O` and `K≥N` such that

\[
 v(c)\le\operatorname{relLength}(\operatorname{formsMod},V),\tag{1}
\]

every `v` killed by all tests `Ψ` with `Ψ∘z∈V` has `Φ(v)∈K`, and

\[
 c\,\operatorname{Fitt}(K)\subseteq\operatorname{Fitt}(N).\tag{2}
\]

This is exactly `fittingIdeal.exists_cost_le_relLength`; no Noetherianity, finite residue field, or stronger family of tests is used in the human proof.

## 1. Finite lattice and the strict reversed flag

Because `pE≤L≤M≤E` and `p≠0`, both `E/L` and `M/L` have finite `O`-length: `E/L` is a quotient of `E/pE`, whose length is `n·addVal(p)`, and `M/L` embeds in `E/L`. Let

\[
 s=\operatorname{length}_O(M/L).
\]

Mathlib's finite-length composition-series theorem (`RingTheory/Length.lean`, `isFiniteLength_iff_exists_compositionSeries`, used at lines 101–102 and 173–184) gives a flag

\[
 L=L_0<L_1<\cdots<L_s=M
\]

with every `L_j/L_{j-1}` simple.

For every strict pair `L_{j-1}<L_j`, the annihilators reverse **strictly**:

\[
 D(L_j)<D(L_{j-1}).\tag{3}
\]

Indeed, choose `x∈L_j\L_{j-1}`. The exact separation kernel is

\[
 \ker\bigl(E\xrightarrow{x\mapsto px}L_{j-1}\to L_{j-1}/pL_{j-1}\bigr)=L_{j-1}.
\]

The forward inclusion is clear. Conversely, `px=py` for some `y∈L_{j-1}` implies `x=y` after cancelling the nonzero `p` in the torsion-free module `E`. Coordinates in a basis of the finite free lattice `L_{j-1}` then give a map `Ψ:E→O/(p)` that kills `L_{j-1}` but not `x`. This is the determinant-free content of the existing `mem_of_forall_form_eq_zero`; its native source may remain unchanged.

Since every `Ψ∈H` kills `M`, we have `H≤D(M)`. Quotienting the chain (3) by `H` gives `s` strict inclusions inside `D(L)/H`; hence

\[
 s\le\operatorname{length}_O(D(L)/H).
\]

Now `formsMod=ev(D(L))`, and the first isomorphism theorem identifies

\[
 D(L)/H\simeq ev(D(L))/(ev(D(L))\cap V).
\]

Therefore

\[
 \boxed{s\le\operatorname{relLength}(\operatorname{formsMod},V).}\tag{4}
\]

No double-annihilator equality is needed: only the inclusion `H≤D(M)` and strict separation (3).

## 2. Why every step costs one uniformizer

Fix a uniformizer `π` of `O`. For a simple factor `Q=L_j/L_{j-1}`, choose `0≠\bar m_j∈Q`. Its cyclic span is a nonzero submodule, hence all of `Q`. Thus `O→Q`, `a↦a\bar m_j`, is surjective. Its kernel is maximal; a DVR has the unique maximal ideal `(π)`. Consequently

\[
 Q\simeq O/(\pi).
\]

Choose a lift `m_j∈L_j`. Then

\[
 L_j=L_{j-1}+O m_j,\qquad \pi m_j\in L_{j-1}.\tag{5}
\]

This also covers `s=0` by the empty flag. If `p` is a unit then `L=E`, so automatically `M=L`, `s=0`, `c=1`, and the same empty argument applies.

## 3. Pay the flag once with the original triangular Fitting lemma

Set

\[
 v_j=\Phi(m_j),\qquad r_j=\operatorname{algebraMap}_{O\to R}(\pi).
\]

Apply the existing `fittingIdeal.triangle` to the ordered set `j=1,…,s`. Suppose `K≥N` already contains `v_i` for `i<j`. From (5),

\[
 \pi m_j\in L_{j-1}=L+\sum_{i<j}O m_i.
\]

After applying `Φ`, its `L`-part lies in `N` by the definition of `L`, and every earlier part lies in `K`. Hence `r_jv_j∈K`, exactly the premise of `triangle`. It returns one `K≥N` containing all `v_j` and, for every `d∈Fitt(K)`,

\[
 d\prod_{j=1}^{s}r_j\in\operatorname{Fitt}(N).
\]

Take `c=π^s`. Commutativity and `Algebra.smul_def` convert the last display to (2), while

\[
 \operatorname{addVal}(c)=s\operatorname{addVal}(\pi)=s\le
 \operatorname{relLength}(\operatorname{formsMod},V)
\]

by (4), proving (1).

Finally, suppose `v∈E` is killed by **every** original test `Ψ` satisfying `Ψ∘z∈V`. In particular it is killed by every `Ψ∈H`, so `v∈M=L_s`. The flag representation gives

\[
 v\in L+\sum_j O m_j,
\]

and therefore `Φ(v)∈N+Σ_j Rv_j≤K`. This preserves the literal universal quantifier in the native theorem; no test is discarded or strengthened.

## 4. Both actual Ribet contexts

Pinned `New/Selmer/RibetFirstOrder.lean` blob `a05cb18d1ee62520f104d41361099db4b23cbe1f` has exactly two calls:

1. At line 35, the initial `N` and `V=.pi L_detector ⊥` produce `e,K` with cost `v₁`. The flag above is built from `Φ⁻¹N` for this call.
2. At line 46, after the original triangular enlargement and addition of `ker(constantCoeff)·⊤`, use the **new enlarged module** and `V=torsionBy O _ C`. Recompute `L,H,M` and its flag; do not reuse the first call's lattice.

The original `HasTriangleCost.h₃` then bounds the sum of these two separate relative lengths. All intermediate `Z`, `W`, `triangle`, variable-ideal, constant-coefficient, colon-ideal and final coefficient calculations remain unchanged. In particular the result still pays both costs and retains every `Ψ`, `hN`, `hp`, `h₂/h₃`, `hτ`, `hI`, and `hs` premise.

## 5. Executed audit and boundary

Executed locally:

```text
python3 verify_run141_fitting_flag_triangle.py \
  --compact-src /workspace/scratch/fd93126e52da/grh_compact_src/grh-compact/src
```

The verifier checks the four compact source anchors and both exact caller forms, then exhausts nested submodules of `(Z/2^m)^2`, `m=1,2,3`. For every `L≤M` it constructs an index-two composition flag, checks strict reversal and one-unit loss at each dual step, tests every `H≤D(M)` quotient bound, and includes a missing-uniformizer negative control. This finite cardinality model is regression evidence only; the proof above uses module length and is valid without a finite residue field.

Actual exit `0`: `source_anchors=6`, `nested_lattice_pairs=367`, `strict_flag_steps=672`, `quotient_flag_tests=1495`, `missing_uniformizer_negative_controls=310`, `status=PASS finite flag/source audit only; Lean not executed`.

The original 16-line native theorem remains the selected implementation. RUN139 scalar duality, RUN140 finite-budget induction and the determinant-free kernel note remain archived evidence/fallbacks, not concurrent replacements. No dependency is retired and C1's Selmer, crystalline, odd-Sha and quantitative suppliers remain OPEN.

**RESUME HERE:** editor may insert §§1–4 at the existing C1 Fitting paragraph, preserving the original native theorem and both-cost warning. Next translator action follows the manager's next root-reachable assignment; do not reopen Fitting unless audit finds a concrete premise mismatch.
