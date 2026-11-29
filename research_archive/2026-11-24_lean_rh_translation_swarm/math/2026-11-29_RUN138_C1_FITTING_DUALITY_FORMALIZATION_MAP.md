# RUN138 — direct Fitting duality: minimal formalization map

29 November 2026, MATH/Translator lane.  Compact source
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`;
Lean 4.35.0 / Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the
upstream argument and formalization.  This checkpoint refines the direct
finite-DVR proof in
`math/2026-11-29_DIRECT_FITTING_DUALITY_NO_NOETHERIAN_INDUCTION.md`.

Status: **source-matched formalization reduction plus executed exact finite
regression; no Lean replay and no RH closure**.  The existing accepted native
baseline is unchanged.

## 1. Actual caller and immutable conclusion

Pinned compact blobs were recomputed locally:

* `Lib/General/Algebra/FittingDuality.lean`:
  `50c522f409cc0214163df1d26b77aede4aa8100a`;
* `New/Selmer/RibetFirstOrder.lean`:
  `a05cb18d1ee62520f104d41361099db4b23cbe1f`.

The only two calls to `fittingIdeal.exists_cost_le_relLength` in
`exists_mem_fittingIdeal_block` are the detector call at compact line 35 and
the `C`-torsion call at line 46.  The replacement must retain, verbatim:

1. `p ≠ 0` and `∀ v, Φ (p • v) ∈ N`;
2. the quantifier over **every** `Ψ : O^n → O/p` with `Ψ ∘ z ∈ V`;
3. `N ≤ K` and the same `Φ v ∈ K` conclusion;
4. `addVal O c ≤ relLength (formsMod Φ z N p) V`;
5. `∀ d ∈ fittingIdeal K, c • d ∈ fittingIdeal N`.

The second invocation uses its newly enlarged `N`; none of the lattices below
may be shared between the two calls.  The original `h₃` continues to pay their
two separate relative lengths.

## 2. Dynamic branch reduction

Three locally valid proof branches were compared and resistance recomputed.

### Branch A — expand every determinant (retired locally)

The direct proof proposed a row-by-row determinant expansion.  This is already
proved more generally by compact
`fittingIdeal.triangle` (`FittingDuality.lean`, lines 237–242), whose statement
has no `IsNoetherianRing R` premise.  Take `I = univ`,

\[
  v_j=\Phi(m_j),\qquad \rho_j=\operatorname{algebraMap}_{O,R}(r_j).
\]

If `r_j • m_j ∈ L = Φ⁻¹N`, then `ρ_j • v_j ∈ N`, hence in every intermediate
`K ≥ N`.  The `triangle` conclusion is

\[
 d\prod_j\rho_j\in\operatorname{Fitt}(N)
 \quad(d\in\operatorname{Fitt}(K)),
\]

which is exactly `(∏ r_j) • d ∈ fittingIdeal N` after `map_prod`,
`Algebra.smul_def`, and commutativity.  Therefore no new multilinear
determinant lemma is needed.

### Branch B — a new coordinate Smith algorithm (rejected)

Mathlib at the exact pin already contains
`Submodule.exists_smith_normal_form_of_rank_eq` in
`Mathlib/LinearAlgebra/FreeModule/PID.lean`, blob
`ccb4be6181420bbab0202a633d07c0322ed9be98`, line 575.  It returns bases of
the ambient finite free module and the full-rank submodule with

\[
  b_L(j)=r_j b_M(j).
\]

The definitional version `Submodule.smithNormalFormOfRankEq` is at line 554;
its coefficient relation and nonzero coefficients are exposed at lines 629
and 636.  A second Smith implementation would duplicate trusted library work.

### Branch C — prove double annihilator equality first (weakened)

Double annihilator is stronger than the caller requires.  Put

* `E = n → O`, `L = (N.restrictScalars O).comap Φ`;
* `D = L.compatibleMaps ⊥`, the forms killing `L`;
* `ev Ψ = Ψ ∘ z`;
* `H = D ∩ ev⁻¹(V)`;
* `M = {v ∈ E | ∀ Ψ ∈ H, Ψ v = 0}`;
* `D_M = M.compatibleMaps ⊥`.

Then `L ≤ M` and only the easy inclusion `H ≤ D_M` is needed.  Relative
perfect duality gives

\[
 \operatorname{length}(M/L)=\operatorname{length}(D/D_M)
 \le \operatorname{length}(D/H).
\]

The inequality is exactly compact `relLength_mono` (line 104).  There is no
need to formalize `D_M = H`.  Finally compact `relLength_comap` (line 62)
and the definition of `formsMod` (lines 247–249) give

\[
 \operatorname{length}(D/H)
 =\operatorname{relLength}(D.map\;ev,V)
 =\operatorname{relLength}(\operatorname{formsMod}(\Phi,z,N,p),V).
\]

This premise weakening removes the most delicate double-annihilator endpoint.

## 3. Minimal new Lean surface

After the reductions above, the replacement needs only two small finite-DVR
lemmas.  Suggested interfaces (names provisional) are:

1. `relLength_eq_relLength_compatibleMaps`: for `pE ≤ L ≤ M ≤ E`,
   `p ≠ 0`,

   ```lean
   relLength M L =
     relLength (L.compatibleMaps (⊥ : Submodule O (Unit → QuotSpan p)))
       (M.compatibleMaps ⊥)
   ```

   after identifying a form with its coordinate vector.  Prove it in Smith
   bases, not by cardinality: no finite residue-field hypothesis is available.

2. `relLength_eq_addVal_prod_smith`: for the full-rank inclusion `L ≤ M`
   and Smith coefficients `r : n → O`,

   ```lean
   relLength M L = addVal O (∏ j, r j)
   ```

   The quotient in Smith coordinates is `∀ j, QuotSpan (r j)`.  The exact
   existing ingredients are compact `length_quot_span_eq_addVal` (line 127),
   `addVal_prod` (line 130), and Mathlib
   `Module.length_pi_of_fintype` (`RingTheory/Length.lean`, line 215).

The ambient bases exist with index `n`: since `pE ≤ L ≤ M` and `p ≠ 0`,
scalar multiplication by `p` injects `E` into both submodules.  The compact
proof of `exists_matrix_addVal_det_le_length` already uses exactly this rank
argument via `lsmul_injective`, `finrank_le_finrank_of_injective`, and
`ofFinrankEq` (lines 163–168).  Reuse it.

With those lemmas, take the Smith basis `m_j` of `M`, set `c=∏r_j`, and invoke
the already-proved `fittingIdeal.triangle`.  A vector killed by all tests lies
in `M`; expanding it in the `m_j` basis shows its image lies in the returned
`K`.  This yields the complete original theorem without
`[IsNoetherianRing R]`.  No determinant expansion and no new ideal lemma
remain.

## 4. Executed exact checks

`verify_run138_fitting_duality_bridge.py` was run from the workspace with
Python 3 and exit code 0.  It:

* recomputed both pinned Git blob hashes;
* checked the exact seven compact source anchors above;
* checked that `RibetFirstOrder.lean` contains exactly the two expected calls;
* checked that the source interval containing `fittingIdeal.triangle` has no
  `IsNoetherian` premise;
* exhaustively tested every `2×2` linear map and every pair `(L,V)` of
  submodules of `(ℤ/q)^2` for `q=2,3,4`, plus 128 deterministic maps for
  `q=8`.

For each of 236,148 contexts it formed `D=ann(L)`, `Z=T(D)`,
`H=D∩T⁻¹(V)`, and `M=ann(H)`, then checked

\[
 |D/H|=|Z/(Z\cap V)|=|M/L|,
 \qquad ann(M)=H.
\]

Actual output:

```text
RUN138_SOURCE_ANCHORS_OK
RUN138_DUALITY_OK maps=481 cases=236148
RUN138_STATUS=finite-model-pass; lean-not-run
```

The finite checks validate the image/intersection orientation and boundary
cases only; the DVR argument above is the general mathematics.  `lean` and
`lake` were not on PATH, so no native compilation, axiom audit, caller
replacement, dependency retirement, or terminal PASS is claimed.

## 5. Surviving blocker and handoff

The missing formal step is now precise: implement the two Smith-coordinate
length lemmas in §3, then define `H` and `M` and connect them with
`relLength_comap`/`relLength_mono`.  The determinant/Fitting half should call
`fittingIdeal.triangle` directly.  Replace the theorem once, then replay both
actual line-35/line-46 callers with the complete original statement and the
standard three-axiom audit.  Only integration may dispatch the native job and
perform the constructor-inclusive root comparison.

**RESUME HERE:** formalize `relLength_eq_relLength_compatibleMaps` first in
Smith coordinates, using the exact Mathlib PID lemma and compact rank pattern;
then derive the product-valuation formula and close the original theorem via
`fittingIdeal.triangle`.  Do not write or audit a new determinant expansion,
do not share `M` between the two callers, and do not claim the hypothetical
Ribet dependency cut before native replay.
