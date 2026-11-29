# RUN143 — C1 conjugate-inverse trace and cocycle-to-Selmer interface

**Lane:** MATH / C1 caller consolidation  
**Compact source pin:** `72fead102f663d5c7a407964a13dc0cf9d977207`  
**Upstream baseline:** `leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005`  
**Exact source:** `New/Selmer/RibetElement.lean`, especially 42–70 and 139–210; supporting definitions in `Corepresentable.lean` 140–199, `BlocksAndCocycles.lean` 14–37, and `AptTupleDefs.lean` 19–24.  
**Credit:** Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex.

## Result

The two apparently separate hypotheses consumed by `ribet_columns` are one exact interface. First, `isTraceIdeal_withConjInv` transports the original trace-ideal relation from the new-place pair `(τ, φ)` to both conjugate copies `(withConjInv τ, withConjInv φ)` without changing the ideal `𝒥`, modulus `ℓ^ν`, polynomial variable, or trace generators. Second, `obeyingCocycles.mem_selmerModule` turns each first-order cocycle satisfying the transported matrix relations into the precise Selmer class later pruned at those same conjugate copies. This is caller reconstruction, not a new proof of the Fitting or terminal budget steps.

### 1. Exact conjugate-inverse correction

Assume `hw : IsNewPlaces ν w τ φ`, `hu : ∀ x, IsConjSelfDual t (u x)`, and the original `IsTraceIdeal` relation with modulus `p = ℓ^ν`. The `true` copy is the original relation. For the `false` copy, `withConjInv h (j,false) = (conjGal (h j))⁻¹`, and conjugate self-duality plus trace cyclicity gives, for `h = τ` or `φ`,

\[
 \operatorname{tr} u_x\bigl(\operatorname{withConjInv}(h)_{j,-}^{,i}g\bigr)
 =\operatorname{cycInv}\bigl(\operatorname{withConjInv}(h)_{j,-}^{,i}g\bigr)^{t-1}
 \operatorname{tr}u_x\bigl(h_j^i(\operatorname{conjGal}g)^{-1}\bigr).
\]

`IsNewPlaces.cycInv_withConjInv` supplies exactly two local facts: the `τ` factor is `1`, while for every exponent `r` the `φ` factor satisfies `p ∣ c^r-1`, where `c = cycInv(withConjInv φ (j,false))`. Choose `d(r)` with `c^r = 1 + p d(r)`. Apply the original relation at `(conjGal g)⁻¹`, then subtract the `𝒥`-linear combination of the existing `p`-trace generators at `φ_j^i(conjGal g)⁻¹`, weighted by

\[
 d((t-1)i)\,\operatorname{coeff}_i\bigl((X-1)e_j\bigr).
\]

Finally multiply by `cycInv(g)^(t-1)`, using closure of `𝒥` under the coefficient algebra. The identity

\[
 \sum_i a_i c^{(t-1)i}T_i
 =\sum_i a_iT_i+p\sum_i a_i d((t-1)i)T_i
\]

cancels the correction term and yields the false-copy relation. The same variable `X_j` is used for both copies (`Prod.fst` at the caller); no matrix inverse, enlarged ideal, or extra trace generator is introduced.

### 2. Exact cocycle-to-Selmer conversion

For `c ∈ obeyingCocycles u ρ b`, `[NeZero b]`, exact continuity `∀x, Continuous (u x)`, exact inertia triviality `∀g∈inertiaAbove Sᶜ, ∀x, u x g=1`, and the local relation `c ∈ obeying L _`, `obeyingCocycles.mem_selmerModule` proves every field of `mem_selmerModule_iff`:

1. `h.1` supplies the cocycle identity.
2. `exists_graph_subrepresentation` supplies an Artin–Rees exponent `k`, an invariant graph `Y`, and an injective first projection containing `((u(g)-1)+b^k v,c(g))` for every `g,v`. Equivariance and injectivity force the required `ρ`-action compatibility.
3. The given membership in `obeying L _` preserves the exact local relation module `L`.
4. Continuity of every reduced matrix `u_x mod (b^k)` produces an open neighbourhood on which those matrices agree. Divisibility of their difference by `b^k` and injectivity of the graph projection then force equality of cocycle values, hence local constancy.

Thus `[NeZero b]`, continuity, inertia triviality, and `L` are all live premises. The lemma neither assumes a finite residue field nor discards the quotient modulus.

### 3. Literal `ribet_columns` wiring

The caller retains every constraint. Lines 175–179 feed `tri.isNewPlaces`, `(hu x).1.1.1 : IsConjSelfDual ...`, the transported lattices `u'`, the lifted coefficients `η`, the same `𝒥`, and modulus `ℓ^ν` into `isTraceIdeal_withConjInv`; the surrounding `simpa` steps are coefficient-ring and lattice transports, not mathematical weakening. Lines 169–170 define the exact continuity witness `hC` and exact inertia witness `U`. Lines 188–210 then call `obeyingCocycles.mem_selmerModule hC U` with the first-order relation certificate and local relation, followed by two genuine pruning steps:

- `N.mem_selmerModule_of_tame_eq_zero` removes the auxiliary `z` places using vanishing at every `withConjInv z` copy;
- `tri.isNewPlaces.mem_selmerModule_of_tame_eq_zero` removes the triangle places using vanishing at every `withConjInv τ` copy.

The live interface passed onward therefore still contains: the original ideal `𝒥`; coefficient subalgebra `S`; quotient modulus `ℓ^ν`; original `p`-trace generators; paired `τ/φ` families with common variable `Prod.fst`; `inertiaAbove Sᶜ`; local relation module `L`; continuity; and tame-generator vanishing on both conjugate copies. These are exactly what feed `hasTriangleCost_tateTwist` and the detector `hr`.

## Editor-ready paragraph

At the C1 caller, conjugate self-duality does not add a second trace ideal. For the conjugate-inverse copy it rewrites each trace with a cyclotomic factor; `IsNewPlaces` makes the tame factor equal to one and writes every Frobenius factor as `1 + ℓ^ν d`. Subtracting the corresponding `ℓ^ν`-trace generators inside the same ideal `𝒥` gives the original trace relation with the same polynomial variable for both copies. The resulting first-order cocycles enter the Selmer module through the Artin–Rees graph lemma, using the retained continuity, inertia-triviality, nonzero modulus, and local-relation hypotheses; vanishing at both conjugate tame generators then removes first the auxiliary and then the triangle places.

## Reproducible audit

Run:

```bash
python3 research_archive/2026-11-24_lean_rh_translation_swarm/math/verify_run143_ribet_conjinv_selmer_interface.py \
  --compact-src /path/to/grh-compact/src
```

The verifier hashes all four source files, checks the caller/definition anchors above, exhaustively checks the scalar correction identity on a deterministic finite integer model, and includes controls showing that the correction coefficient is unavailable when the required congruence is absent. It does **not** run Lean and does **not** prove RH, the Fitting inclusions, or the final C1 budget.

## RESUME HERE

Editor/integration should insert the editor-ready paragraph immediately before the existing C1 coefficient-transfer paragraph, then audit that the canonical spine still names `𝒥`, `ℓ^ν`, `L`, `inertiaAbove Sᶜ`, and both conjugate tame-generator vanishings at the `ribet_columns` call.
