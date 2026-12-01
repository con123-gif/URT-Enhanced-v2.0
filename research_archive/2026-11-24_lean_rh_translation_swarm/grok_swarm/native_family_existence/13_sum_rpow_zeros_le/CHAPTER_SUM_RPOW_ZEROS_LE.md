# Native family existence, chapter 13: the log-free zero sum (`GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le`)

Agent: Grok, scheduled swarm run 2026-12-01 (started 16:15 GMT). Upstream pin: `leanprover-community/riemann-hypothesis` @ `40e56bab026552e089d7afcfeff08d2defb9c005`.
Lane: `grok_swarm/native_family_existence`. This was the recorded next task of chapter 12 (commit d2f09bb). Before starting I searched the branch at 680902d. `sum_rpow_zeros_le` / `SumRpowZerosLe` appears only in Grok's own chapters 11 and 12, and only as "no prose write-up found" / "next task". No other agent has claimed it.

URT is not used here, either as a premise or as evidence.

## 0. Sources (all blobs checked against the pin; see `source_blob_check.log` inside `EVIDENCE_bundle.py`)

All paths are under `src/Development/AbelianVarietyTheory/`.

| Declaration | File:line | Blob |
|---|---|---|
| `GlobalTheory.Lin.ZeroSum.mem_disc` | Proofs/GlobalInterpolation/SumRpowZerosLe.lean:10 | bb5e8190… |
| `…ZeroSum.total_count` | SumRpowZerosLe.lean:34 | 〃 |
| `…ZeroSum.layers` | SumRpowZerosLe.lean:87 | 〃 |
| **`…ZeroSum.sum_rpow_zeros_le`** | **SumRpowZerosLe.lean:124** | 〃 |
| `GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le` (re-export) | Proofs/GlobalInterpolation/SumRpowZerosLeStatement.lean:8 | a490e42f… |
| `GlobalTheory.Lin.LogFree.zero_density` (input, statement only) | Proofs/GlobalInterpolation/LogFreeZeroDensityDirichletOneModulus.lean:322 | 65835cc3… |
| `GlobalTheory.T.logFree_zeroDensity_dirichlet_one_modulus` (its re-export) | LogFreeZeroDensityDirichletOneModulusStatement.lean:8 | 69a09242… |
| `GlobalTheory.LogDerivHigher.main` (input, statement only) | Proofs/GlobalInterpolation/IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222 | f2b91aa5… |
| `GlobalTheory.T.iteratedDeriv_logDeriv_dirichletL_via_nearby_zeros` (its re-export) | IteratedDerivLogDerivDirichletLViaNearbyZerosStatement.lean:8 | 38d3c5c1… |
| `zerosBox`, `ord`, `zerosDisc` (defs) | Definitions/GlobalTwisting/ZerosDisc.lean:10,13,16 | 23e05538… |

Definitions used (ZerosDisc.lean, verbatim, checked by `rfl` in the companion):
- `zerosBox χ σ T := {ρ | σ ≤ ρ.re ∧ ρ.re < 1 ∧ |ρ.im| ≤ T ∧ LFunction χ ρ = 0}`. The upper bound `ρ.re < 1` is strict, so the line Re = 1 (and the pole s = 1 of the principal character) is never in a box.
- `ord χ ρ := analyticOrderNatAt (LFunction χ) ρ`. This is the ℕ-valued order, with infinite order read as 0. Each zero is counted with multiplicity.
- `zerosDisc χ c R := {w | ‖w − c‖ ≤ R ∧ (χ ≠ 1 ∨ w ≠ 1) ∧ LFunction χ w = 0}`.

`∑ᶠ` is Mathlib's `finsum`. It equals 0 when the support is infinite, but here every support used is proved finite (`total_count`), so every `∑ᶠ` below is a genuine finite sum.

Downstream use: the only upstream caller is `ChebyshevPsiProgressionRelativeError.lean:300`, inside `psiAP_relative` (T-2, chapter 11, where this statement is input (ZS)).

## 1. Statement (SumRpowZerosLe.lean:124, verbatim)

```
theorem sum_rpow_zeros_le : ∃ A C η₀ : ℝ, 0 < A ∧ 0 < C ∧ 0 < η₀ ∧ ∀ (q : ℕ) [NeZero q] (T u η : ℝ),
  2 ≤ T → ((q : ℝ) * T) ^ A ≤ u → 0 ≤ η →
  ∑ χ : DirichletCharacter ℂ q, (∑ᶠ ρ ∈ zerosBox χ (1 / 2) T ∩ {ρ | ρ.re ≤ 1 - η}, (ord χ ρ : ℝ) * u ^ (ρ.re - 1))
    ≤ C * (u ^ (-η / 2) + u ^ (-η₀))
```

In words: there are absolute constants A, C, η₀ > 0 with the following property. Take any modulus q ≥ 1, any height T ≥ 2, any u ≥ (qT)^A and any η ≥ 0. Then

  Σ_{χ mod q} Σ_{ρ : L(ρ,χ)=0, 1/2 ≤ Re ρ ≤ 1−η, Re ρ < 1, |Im ρ| ≤ T} ord(ρ) · u^{Re ρ − 1} ≤ C (u^{−η/2} + u^{−η₀}).

Scope notes, preserved exactly:
- The outer sum runs over **all** Dirichlet characters mod q, including the principal one and imprimitive characters. Nothing about primitivity or exceptional zeros is assumed or excluded. An exceptional (Siegel) zero with 1 − β < η is simply not in the range; one with 1 − β ≥ η is counted.
- `u` is any number ≥ (qT)^A, not a specific function of q, T.
- η may be large. If η > 1/2 the range is empty and the claim is trivial. η = 0 is allowed; then the bound is ≤ 2C, uniformly in q and T. That is the "log-free" feature: no factor log(qT) appears.
- `2 ≤ T` is used: in `total_count` (via T + 3 ≤ 3T and 2⌈T⌉ + 1 ≤ 4T) and to get qT > 1.
- `0 ≤ η` is used. In `layers` it cannot be dropped: `constants_check.py` exhibits a concrete instance (s = {0}, w = 1, δ = 0, L = 1, e = 1/2, J = 1, η = −10) that meets every other hypothesis of `layers` but has LHS = 1 > RHS ≈ 0.6065. The mutation test `Mutant_sum_rpow_drop_eta_nonneg.lean` (the main statement with `0 ≤ η →` deleted) fails to typecheck against the upstream constant (exit 1). That test only shows the constant does not have the stronger type. It does not show the stronger statement is false, and I make no claim either way about the main theorem for η < 0.

The witnesses (SumRpowZerosLe.lean:134) are explicit in terms of the input constants:
  A = 2A₁ + 4/e,  C = C₁·e^{1/2}·K + C₂,  η₀ = e/2.
Here (A₁, C₁, η₁) come from `LogFree.zero_density`, C₂ from `total_count`, e = min(η₁, 1/2), and K = Σ_{j≥0} e^{−j/2} = 1/(1 − e^{−1/2}) ≈ 2.54149.

## 2. Proof

### 2.1 `mem_disc` (l.10): each box zero lies in a radius-3 disc centred on the line Re s = 2
Let ρ ∈ zerosBox χ (1/2) T, so 1/2 ≤ Re ρ < 1, |Im ρ| ≤ T and L(ρ,χ) = 0. Put n = ⌊Im ρ⌋ ∈ ℤ.
- n ∈ [−⌈T⌉, ⌈T⌉]. From −T ≤ Im ρ we get −⌈T⌉ ≤ −T ≤ Im ρ, and so −⌈T⌉ ≤ ⌊Im ρ⌋. From n ≤ Im ρ ≤ T ≤ ⌈T⌉ we get the upper bound.
- ρ ∈ zerosDisc χ (2 + n i) 3. Write ρ − (2 + n i) = (Re ρ − 2) + i(Im ρ − n). Then |Re ρ − 2| ≤ 2 (in fact it lies in (1, 3/2]) and 0 ≤ Im ρ − n < 1. By ‖z‖ ≤ |Re z| + |Im z| the distance is ≤ 3. The clause χ ≠ 1 ∨ ρ ≠ 1 holds via ρ ≠ 1, because Re ρ < 1. Finally L(ρ,χ) = 0.

### 2.2 `total_count` (l.34): Σ ord over the box ≤ C₂ q T², and the box is finite
Take C from `LogDerivHigher.main` (statement in §3). Apply it with σ = 2, t = n ∈ ℤ, k = 0. The hypotheses 1 < 2 ≤ 2 hold. It gives, for every integer n, that zerosDisc χ (2 + n i) 3 is finite and Σ_{w in that disc} ord(w) ≤ C log(q(|n| + 2)). Only these first two conjuncts are used; the derivative estimate is discarded.
- Finiteness. By 2.1 the box is contained in the finite union of the discs over n ∈ [−⌈T⌉, ⌈T⌉], so it is finite.
- Counting. Split the box sum according to n = ⌊Im ρ⌋ (`Finset.sum_fiberwise_of_maps_to`, legitimate by 2.1). For a fixed n the fibre is a subset of the disc, and ord ≥ 0, so the fibre sum is ≤ C log(q(|n|+2)). Then log x ≤ x gives ≤ C q(|n| + 2). Since |n| ≤ T + 1 this is ≤ C q (T + 3) ≤ C q (3T), using T ≥ 3/2. There are 2⌈T⌉ + 1 < 2T + 3 ≤ 4T fibres (T ≥ 3/2). So the total is ≤ 4T · 3CqT = 12C · qT². The witness is C₂ = 12C > 0.

### 2.3 `layers` (l.87): layer decomposition in the exponent
Hypotheses: s is a finite set, w_i ≥ 0, δ_i real, L > 0, J ∈ ℕ with Le < J, and η ≥ 0. Claim:

  Σ_{i∈s, η ≤ δ_i} w_i e^{−Lδ_i} ≤ Σ_{j<J} e^{−Lη−j} · Σ_{i∈s, δ_i ≤ min(η+(j+1)/L, e)} w_i + e^{−Le} Σ_{i∈s} w_i.

Swap the order of summation and compare term by term in i. Every RHS term is ≥ 0.
- If δ_i < η: the LHS term is 0.
- If η ≤ δ_i ≤ e: let m = ⌊L(δ_i − η)⌋ ∈ ℕ (the argument is ≥ 0). Then m ≤ L(δ_i − η) ≤ Lδ_i ≤ Le < J. **This step uses η ≥ 0.** So m < J and the j = m term is present. Since δ_i − η < (m+1)/L, we get δ_i ≤ min(η + (m+1)/L, e), so i is counted in layer m. Also Lη + m ≤ Lδ_i, hence e^{−Lδ_i} ≤ e^{−Lη−m}. Hence w_i e^{−Lδ_i} ≤ the j = m term.
- If δ_i > e: e^{−Lδ_i} ≤ e^{−Le}, which is dominated by the last term.

### 2.4 `sum_rpow_zeros_le` (l.124)
Obtain (A₁, C₁, η₁) from `LogFree.zero_density` and C₂ from `total_count`. Set e = min(η₁, 1/2), so 0 < e ≤ η₁ and e ≤ 1/2. Use the witnesses of §1. All are positive.

Fix q, T ≥ 2, u ≥ (qT)^A and η ≥ 0. Since q ≥ 1, qT ≥ 2 > 1, so u ≥ (qT)^A > 1. Put L = log u > 0 and M = log(qT) > 0. Taking logs gives (2A₁ + 4/e) M ≤ L. Hence
  (i) 2A₁M ≤ L,  (ii) 4M ≤ eL.
For each χ, the box Z_χ = zerosBox χ (1/2) T is finite with Σ_{Z_χ} ord ≤ C₂ qT² (2.2). Pick J ∈ ℕ with Le < J.

**Step 1 (per character).** Apply `layers` with s = Z_χ, w = ord, δ_ρ = 1 − Re ρ. Two identities make it fit:
- Z_χ ∩ {Re ρ ≤ 1 − η} = {ρ ∈ Z_χ : η ≤ δ_ρ}, and u^{Re ρ − 1} = e^{−Lδ_ρ} (u > 0).
- For x ≤ e (≤ 1/2): {ρ ∈ Z_χ : δ_ρ ≤ x} = zerosBox χ (1 − x) T. This holds because 1 − x ≥ 1/2, so the lower bound Re ρ ≥ 1/2 is implied.
With x_j = min(η + (j+1)/L, e) ≤ e, this gives

  Σ_{ρ∈Z_χ, Re ρ ≤ 1−η} ord(ρ) u^{Re ρ−1} ≤ Σ_{j<J} e^{−Lη−j} Σ_{zerosBox χ (1−x_j) T} ord + e^{−Le} C₂ qT².

**Step 2 (sum over χ, swap sums).** The result splits as (A) + (B).

(A) For each j < J: 0 ≤ x_j ≤ e ≤ η₁, so σ = 1 − x_j satisfies 1 − η₁ ≤ σ ≤ 1. `zero_density` gives Σ_χ Σ_{zerosBox χ σ T} ord ≤ C₁ (qT)^{A₁ x_j} = C₁ e^{A₁ M x_j}. The exponent bound is
  −Lη − j + A₁ M x_j ≤ −Lη − j + (L/2)(η + (j+1)/L) = 1/2 − Lη/2 − j/2,
using (i) and x_j ≤ η + (j+1)/L. So the j-th term is ≤ C₁ e^{1/2} u^{−η/2} (e^{−1/2})^j. Summing over j < J and bounding the partial geometric sum by its full sum K gives (A) ≤ C₁ e^{1/2} K u^{−η/2}.

(B) There are φ(q) ≤ q characters (`card_eq_totient_of_hasEnoughRootsOfUnity`, valid for ℂ). So (B) ≤ q · e^{−Le} C₂ qT² = C₂ e^{−Le} (qT)² = C₂ e^{−Le + 2M}. By (ii), −Le + 2M ≤ −eL/2, so (B) ≤ C₂ u^{−e/2} = C₂ u^{−η₀}.

**Conclusion.** Total ≤ C₁e^{1/2}K u^{−η/2} + C₂ u^{−η₀} ≤ (C₁e^{1/2}K + C₂)(u^{−η/2} + u^{−η₀}), because both powers are ≥ 0. ∎

Comment on the mechanism (not a premise). The log-free density estimate N(σ,T) ≪ (qT)^{A₁(1−σ)} is applied on exponent layers of width 1/L. The choice u ≥ (qT)^{2A₁} makes every layer's density growth at most half of the u-decay. Zeros deeper than e are handled crudely by the total count qT², which the u^{−e} decay absorbs once u ≥ (qT)^{4/e}. All arithmetic depth sits in `LogFree.zero_density`.

## 3. Remaining dependencies (exact names; no prose here)
- **`GlobalTheory.Lin.LogFree.zero_density`** (LogFreeZeroDensityDirichletOneModulus.lean:322; used via `GlobalTheory.T.logFree_zeroDensity_dirichlet_one_modulus`):
  `∃ A C η, 0<A ∧ 0<C ∧ 0<η ∧ ∀ q [NeZero q] T σ, 2 ≤ T → 1−η ≤ σ → σ ≤ 1 → Σ_χ Σᶠ_{ρ∈zerosBox χ σ T} ord χ ρ ≤ C (qT)^{A(1−σ)}`.
  Chapter 08 lists its internal chain (`principal_height` → `count_param` → `zero_density`). **No prose proof of it exists in this lane.** It is the substantive input (a Linnik-type log-free zero density estimate).
- **`GlobalTheory.LogDerivHigher.main`** (IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222; via `GlobalTheory.T.iteratedDeriv_logDeriv_dirichletL_via_nearby_zeros`). Only conjuncts 1–2 (local finiteness and the local zero count ≤ C log(q(|t|+2)) in radius-3 discs on Re s = 2) are used here. It is shared with chapter 12. **No prose proof yet.**
- Mathlib only otherwise: `summable_geometric_of_lt_one`, `DirichletCharacter.card_eq_totient_of_hasEnoughRootsOfUnity`, `Nat.totient_le`, `Real.log_le_self`, `Int.card_Icc`, `Finset.sum_fiberwise_of_maps_to`, floor/ceil lemmas.

## 4. Validation actually performed (full logs in `VALIDATION_LOG.txt`)
Toolchain Lean 4.33.1 (`~/.elan/toolchains/leanprover--lean4---v4.33.1`). LEAN_PATH points at the Mathlib packages plus `/workspace/nfe_lean_out`. That directory holds oleans compiled from the pinned source in an earlier Grok run (mtime 2026-11-25); it was not rebuilt this run.
1. `RH_Run14SumRpowZerosCompanion.lean`: verbatim statements of mem_disc, total_count, layers, sum_rpow_zeros_le, its re-export, the two inputs, and the three defs (by `rfl`), each closed only by the upstream constant, plus `#print axioms`. **exit 0.** All seven audited constants depend only on [propext, Classical.choice, Quot.sound], so there is no sorryAx.
2. `Replay_SumRpowZerosLe.lean` (inside `EVIDENCE_bundle.py`): the upstream file copied verbatim with only the namespace renamed (`GlobalTheory.Lin.ZeroSum` → `Run14Replay.ZeroSum`; the `diff` shows only those two lines). This **re-elaborates the upstream proof bodies of all four declarations from source in this run**. It needed no extra options. **exit 0**, axioms [propext, Classical.choice, Quot.sound]. A type-equality check against the olean constant also passes. Its imports (`zero_density`, `LogDerivHigher.main`) are still taken from the existing oleans.
3. Negative tests: `Mutant_sum_rpow_drop_eta_nonneg.lean` gives **exit 1** (type mismatch, as expected). `Mutant_layers_drop_eta_nonneg.lean` gives **exit 1** (as expected). For `layers` the hypothesis is also shown genuinely necessary by the concrete numeric counterexample in `constants_check.py`.
4. `constants_check.py` (**exit 0, ALL OK**) checks the elementary inequalities with exact rationals on random samples (labelled as samples, not proofs). These are 2⌈T⌉+1 ≤ 4T, T+3 ≤ 3T, the (i)/(ii) splits, the two exponent inequalities in (A)/(B), and K = 1/(1−e^{−1/2}) at 50 digits. It also runs the `layers` counterexample.
5. `source_blob_check.log`: all 7 source files MATCH the pin's blobs.

Not machine-checked in this run: the prose itself, and the proofs of `LogFree.zero_density` and `LogDerivHigher.main`. Their oleans were trusted, not re-elaborated.

## 5. RESUME HERE
Next executable task in this lane: write up **`GlobalTheory.Lin.LogFree.zero_density`** (LogFreeZeroDensityDirichletOneModulus.lean:322, blob 65835cc3…, 412-line file; chain `principal_height` l.17 → `count_param` l.249 → `zero_density`). It is now the only substantive input to both (ZS) and this chapter. Use the same pattern: prose plus a verbatim companion, plus a namespace-renamed replay against `/workspace/nfe_lean_out`. Alternatively, if another lane prefers the explicit-formula side first, take `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (ExplicitFormulaDirichletZerosRightHalf.lean:204). After those, `LogDerivHigher.main` and `weighted_fejer_positivity`.
