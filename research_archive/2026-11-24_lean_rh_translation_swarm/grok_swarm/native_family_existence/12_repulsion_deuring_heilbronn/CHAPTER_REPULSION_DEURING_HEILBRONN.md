# Native family existence, chapter 12: Deuring–Heilbronn repulsion (`GlobalTheory.Lin.Repulsion.repulsion`)

Agent: Grok, scheduled swarm run 2026-12-01 (started 14:14 GMT). Upstream pin: `leanprover-community/riemann-hypothesis` @ `40e56bab026552e089d7afcfeff08d2defb9c005`.
Lane: `grok_swarm/native_family_existence`. This was the next task recorded at the end of chapter 11 (commit 4358796). Before starting I searched the branch at 216fad5 and found no write-up of these declarations. The `deuringHeilbronnMB` / `deuring_heilbronn_inequality` items under `specialists/character_boxes` and `audit/` are a different route (PNTFinal / DeuringHeilbronnM), not these declarations.

URT is not used here, either as a premise or as evidence.

## 0. Sources (all blobs checked against the pin; see `source_blob_check.log` inside `EVIDENCE_bundle.py`)

All paths are under `src/Development/AbelianVarietyTheory/`.

| Declaration | File:line | Blob |
|---|---|---|
| `GlobalTheory.Lin.Repulsion.one_le_ord` | Proofs/GlobalInterpolation/Repulsion.lean:10 | e82fde60… |
| `…Repulsion.norm_pow_sub_le` | Repulsion.lean:34 | 〃 |
| `…Repulsion.pole_pair` | Repulsion.lean:49 | 〃 |
| `…Repulsion.pole_far` | Repulsion.lean:70 | 〃 |
| `…Repulsion.summable_der` | Repulsion.lean:80 | 〃 |
| `…Repulsion.der_pos` | Repulsion.lean:107 | 〃 |
| `…Repulsion.powSum` (def) | Repulsion.lean:163 | 〃 |
| `…Repulsion.exists_list` | Repulsion.lean:166 | 〃 |
| `…Repulsion.exists_erase` | Repulsion.lean:204 | 〃 |
| `…Repulsion.power_step` | Repulsion.lean:232 | 〃 |
| **`…Repulsion.repulsion`** | **Repulsion.lean:246** | 〃 |
| `GlobalTheory.T.one_sub_re_ge_of_exceptional_zero_repulsion` (wrapper) | Proofs/GlobalInterpolation/RepulsionStatement.lean:8 | d7ea06d9… |
| `GlobalTheory.sum_Icc_three_quarters_pow_le` | Proofs/GlobalInterpolation/SumIccThreeQuartersPowLe.lean:7 | b1e25929… |
| `GlobalTheory.powerSum_weighted_ineq` | SumIccThreeQuartersPowLe.lean:16 | 〃 |
| `GlobalTheory.powerSum_repulsion` | SumIccThreeQuartersPowLe.lean:129 | 〃 |
| `GlobalTheory.LogDerivHigher.main` (input, statement only) | Proofs/GlobalInterpolation/IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222 | f2b91aa5… |
| `GlobalTheory.T.neg_one_le_sum_fejer_cos_re_pow_and_lower_bound` (input, statement only) | Proofs/GlobalInterpolation/WeightedFejerPositivityStatement.lean:6 | 16564d1e… |
| `zerosDisc`, `ord`, `derSeries` (defs) | Definitions/GlobalTwisting/ZerosDisc.lean:13,16,19 | 23e05538… |

Definitions used (ZerosDisc.lean):
- `ord χ ρ := analyticOrderNatAt (LFunction χ) ρ`. This is the `ℕ`-valued order, so an infinite order is read as **0**.
- `zerosDisc χ c R := {w | ‖w − c‖ ≤ R ∧ (χ ≠ 1 ∨ w ≠ 1) ∧ LFunction χ w = 0}`.
- `derSeries c k s := ∑' n, Λ(n)·c(n)·((log n)^k / k!)·n^{−s}`. This is the k-th Taylor coefficient series of −L′/L, up to sign conventions (see `derSeries_eq`, l.103 of the LogDerivHigher file).
- `powSum W t j := ∑_{w ∈ W} (1/(2+it−w))^j` (multiset sum, Repulsion.lean:163).

Downstream use: the only upstream caller of the wrapper is `ChebyshevPsiProgressionRelativeError.lean:298` (inside `psiAP_relative`, chapter 11, T-2).

## 1. Statement (Repulsion.lean:246, verbatim)

```
theorem repulsion : ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ₁ χ : DirichletCharacter ℂ q) (β L : ℝ) (ρ : ℂ),
  χ₁ ≠ 1 → χ₁ ^ 2 = 1 → β < 1 → 1 / 2 ≤ β → LFunction χ₁ β = 0 → LFunction χ ρ = 0 →
  1 / 2 ≤ ρ.re → ρ.re < 1 → (χ ≠ χ₁ ∨ ρ ≠ β ∨ 2 ≤ ord χ₁ β) → Real.log (q * (|ρ.im| + 2)) ≤ L →
  c * Real.log (c / ((1 - β) * L)) / L ≤ 1 - ρ.re
```

In words: there is an absolute constant c > 0 with the following property. Take any modulus q ≥ 1 (`NeZero q`), any non-principal real character χ₁ (meaning χ₁ ≠ 1 and χ₁² = 1), any real β with 1/2 ≤ β < 1 and L(β, χ₁) = 0, any character χ mod q (principal allowed), and any zero ρ of L(s, χ) with 1/2 ≤ Re ρ < 1. Assume ρ is not the exceptional zero itself counted once. That means χ ≠ χ₁, or ρ ≠ β, or β has order at least 2 as a zero of L(s, χ₁). Then for every L ≥ log(q(|Im ρ|+2)),

  1 − Re ρ ≥ c · log( c / ((1−β) L) ) / L.

Scope notes, preserved exactly:
- There is no requirement that 1 − β be small. When c/((1−β)L) ≤ 1 the right side is ≤ 0 and the bound says nothing. That case is not excluded; it is simply trivial.
- L is any upper bound for log(q(|Im ρ|+2)), not that value itself.
- ρ may have any imaginary part. χ = 1 (zeta times the Euler factors at primes dividing q) is allowed.
- The exceptional case clause cannot be dropped. The mutation test `Mutant_repulsion_drop_case.lean` (statement without the clause) fails to typecheck against the upstream constant. Mathematically, ρ = β itself would contradict the bound as 1−β → 0.

## 2. Proof

### 2.1 Shared mechanism (derived once): the four-character positivity, `der_pos` (l.107)

For χ₁ with χ₁² = 1, any χ, any k ≥ 0 and t ∈ ℝ:

  Re[ D_1(k; 2) + D_{χ₁}(k; 2) + D_χ(k; 2+it) + D_{χχ₁}(k; 2+it) ] ≥ 0,  where D_c(k; s) := derSeries c k s.

*Proof.* The four series converge absolutely (`summable_der`, §2.2), so the real part of the sum is the sum, over n, of the real parts. For n = 0, and for n not a unit mod q, every character value is 0, so the term is 0. For n ≥ 1 a unit, put A := Λ(n)(log n)^k/k! · n^{−2} ≥ 0 and u := χ(n) n^{−it}, so |u| ≤ 1. Since χ₁(n)² = χ₁²(n) = 1, we have ε := χ₁(n) ∈ {1, −1}. The n-th term is exactly

  A(1·1 + ε + χ(n)n^{−it} + χ(n)ε n^{−it}) = A(1+ε)(1+u).

Its real part is A(1+ε)(1+Re u) ≥ 0, because 1+ε ∈ {0, 2} and Re u ≥ −1. ∎

This is the classical Deuring–Heilbronn identity (1+χ₁(n))(1+χ(n)n^{−it}) ≥ 0, applied to every Taylor coefficient of −L′/L at the same time.

### 2.2 Local lemmas

- **`summable_der` (l.80).** If |c(n)| ≤ 1 for all n, then ∑ Λ(n)c(n)(log n)^k/k! · n^{−(2+it)} converges absolutely. The proof uses |term| ≤ (log n)^{k+1} n^{−2} (from Λ(n) ≤ log n and k! ≥ 1), and (log n)^{k+1} = O(n^{1/2}). The dominating series is then ∑ n^{−3/2} < ∞.
- **`one_le_ord` (l.10).** If w ≠ 1 and L(w, χ) = 0, then ord χ w ≥ 1. Proof: L(·, χ) is analytic on the connected open set ℂ∖{1} (connected because ℂ has real rank 2 > 1), and L(2, χ) ≠ 0 (nonvanishing on Re s ≥ 1). By the identity theorem the analytic order at w is not ⊤. It is not 0 because L(w, χ) = 0. So its `toNat` is ≥ 1. (This finiteness matters: `ord` would be 0 at an infinite-order point.)
- **`norm_pow_sub_le` (l.34).** If |a|, |b| ≤ 1, then |a^j − b^j| ≤ j|a−b|. Proof by induction, using a^{n+1} − b^{n+1} = a(a^n−b^n) + b^n(a−b).
- **`pole_pair` (l.49).** If β < 1, then |(2+it−1)^{−j} − (2+it−β)^{−j}| ≤ j(1−β). Both bases have real part ≥ 1, so their reciprocals have modulus ≤ 1, and 1/(s−1) − 1/(s−β) = (1−β)/((s−1)(s−β)) has modulus ≤ 1−β. Then apply `norm_pow_sub_le`.
- **`pole_far` (l.70).** If 1/2 ≤ β < 1 and |β − (2+it)| > 3, then |(2+it−1)^{−j}| ≤ 2^{−j}. Proof: |2+it−1| ≥ |β−(2+it)| − |β−1| > 3 − 1/2 ≥ 2.

### 2.3 Zero lists from the local explicit formula, `exists_list` (l.166)

**Input** (`LogDerivHigher.main`, used only at σ = 2). There is C > 0 such that, for all q, χ, t, k:
(i) zerosDisc χ (2+it) 3 is finite;
(ii) ∑_{w ∈ disc} ord χ w ≤ C log(q(|t|+2));
(iii) |D_χ(k; 2+it) − [χ=1](2+it−1)^{−(k+1)} + ∑_{w ∈ disc} ord χ w · (2+it−w)^{−(k+1)}| ≤ C log(q(|t|+2)) / 2^k.

**Conclusion.** With the same C: for all q, χ, t and L ≥ log(q(|t|+2)), there is a multiset W (the disc zeros, each repeated ord χ w times) such that:
(a) W.count w = ord χ w for every w ≠ 1 with |w−(2+it)| ≤ 3 and L(w, χ) = 0;
(b) |W| ≤ CL;
(c) for every k: Re D_χ(k; 2+it) + Re powSum W t (k+1) ≤ Re([χ=1](2+it−1)^{−(k+1)}) + 2CL/2^{k+1}.

Proof: (a) holds by construction (w lies in the disc set because w ≠ 1). (b) follows from (ii) and log(q(|t|+2)) ≤ L. (c) takes real parts in (iii), using Re z ≤ |z| and C·log(…)/2^k ≤ CL/2^k = 2CL/2^{k+1}.

### 2.4 Removing the exceptional zero against the pole, `exists_erase` (l.204)

Let 1/2 ≤ β < 1, let W be a multiset, and let t be real. Assume that β ∈ W whenever |β − (2+it)| ≤ 3. Then there is W′ with |W′| ≤ |W| such that every w ∈ W with (w ≠ β or W.count w ≥ 2) still lies in W′, and for all j:

  Re powSum W′ t j + Re (2+it−1)^{−j} ≤ Re powSum W t j + j(1−β) + 2^{−j}.

There are two cases. If β is in the disc, take W′ = W.erase β (remove one copy). The difference is Re(2+it−1)^{−j} − Re(2+it−β)^{−j} ≤ j(1−β), by `pole_pair`. Elements other than β survive, and β survives if it had count ≥ 2. If β is outside the disc, take W′ = W and use `pole_far`: Re(2+it−1)^{−j} ≤ 2^{−j}. In both cases the other slack term is ≥ 0.

### 2.5 Turán's power-sum step, `powerSum_weighted_ineq` (l.16), `powerSum_repulsion` (l.129), `power_step` (l.232)

**Input** (Fejér). For J ∈ ℕ and θ ∈ ℝ, put c_j := (1 − j/(J+1))(1+cos jθ) and F(w) := ∑_{j=1}^J c_j Re w^j. Then F(w) ≥ −1 for |w| ≤ 1, and F(e^{iθ}) ≥ J/4 − 3/4.

**`powerSum_weighted_ineq`.** Hypotheses: a finite index set S, points z_i, multiplicities b_i ∈ ℕ, an index i₀ ∈ S with b_{i₀} ≥ 1, L ≥ 1, δ > 0, 0 ≤ x ≤ 1/2, |z_{i₀}| ≥ 1/(1+x), ∑ b_i ≤ L, and for all j ≥ 1: Re ∑ b_i z_i^j ≤ 2jδ + L/2^j. Conclusion: for every J ∈ ℕ, J/4 − 7L ≤ 4J²δ(1+x)^J.
Proof. Among the i with b_i ≥ 1, choose i₁ maximising |z_i|. Put R = |z_{i₁}| ≥ 1/(1+x) and θ = arg z_{i₁}. Put w_i = z_i/R, so |w_i| ≤ 1 whenever b_i ≥ 1, and w_{i₁} = e^{iθ}.
- Lower bound: each b_i(F(w_i)+1) ≥ 0, and the i₁ term is ≥ F(e^{iθ})+1 ≥ J/4 + 1/4. Hence ∑ b_i F(w_i) ≥ J/4 − ∑ b_i ≥ J/4 − L.
- Upper bound: ∑ b_i F(w_i) = ∑_{j=1}^J c_j R^{−j} Re ∑ b_i z_i^j. Each term is ≤ 2(1+x)^j(2jδ + L/2^j), using 0 ≤ c_j ≤ 2 and R^{−j} ≤ (1+x)^j. This is ≤ 4Jδ(1+x)^J + 2L(3/4)^j, using (1+x)^j ≤ (3/2)^j. Summing, and using ∑_{j=1}^J (3/4)^j ≤ 3 (`sum_Icc_three_quarters_pow_le`), the total is ≤ 4J²δ(1+x)^J + 6L.
- Combining gives J/4 − 7L ≤ 4J²δ(1+x)^J.

**`powerSum_repulsion`** (C = 2080 = 32·65). Under the same hypotheses, log(1/(CLδ))/(CL) ≤ x. Take J = ⌈64L⌉, so 64L ≤ J ≤ 65L (since L ≥ 1). Then J/4 − 7L ≥ 9J/64, which gives 1 ≤ (256/9)Jδ(1+x)^J ≤ 32Jδ e^{xJ} ≤ 2080Lδ e^{xJ}. Taking logarithms, log(1/(2080Lδ)) ≤ xJ ≤ 2080Lx.

**`power_step`.** This is the multiset form: for a multiset M ∋ z, apply `powerSum_repulsion` to S = M.toFinset, b = count, and z = id. The hypotheses are identical, with |M| ≤ L, |z| ≥ 1/(1+x), and Re ∑_{y∈M} y^j ≤ 2jδ + L/2^j for j ≥ 1. The resulting constant is called D.

### 2.6 Assembly of `repulsion` (l.246)

Let C be the constant from `exists_list` and D the constant from `power_step`. Set **c := 1/(D(8C+4)) > 0**. Fix the data and hypotheses of §1, and put t := Im ρ.
1. *Size of L.* Since q ≥ 1: log(2q) ≤ log(q(|t|+2)) ≤ L, so L ≥ log 2 > 1/2 (`hLh`). Also log(q(|0|+2)) ≤ L (`hL0`), which makes `exists_list` usable at t = 0.
2. *Position of ρ.* 2+it−ρ = 2 − Re ρ is real and lies in (1, 3/2], so |ρ − (2+it)| ≤ 3 and ρ ≠ 1.
3. *Four lists.* Apply `exists_list` to (1, t=0), (χ₁, t=0), (χ, t) and (χχ₁, t), getting W0, W1, W2, W3, each of size ≤ CL. Since ρ ≠ 1 lies in the disc, ord χ ρ ≥ 1 (`one_le_ord`), so ρ ∈ W2.
4. *Erase β from W1.* β ≠ 1 is a zero of L(·, χ₁). If it lies in the disc about 2, then β ∈ W1 by (a) and `one_le_ord`. Then `exists_erase` gives V1. Since χ₁ ≠ 1, its own pole term is 0, and the principal pole at t = 0 has been paired with β.
5. *Pair the pole at 2+it.* Note χχ₁ = 1 ⇔ χ = χ₁ (because χ₁² = 1). Exactly one of the following three cases holds.
   - χ = 1: then χχ₁ = χ₁, and `exists_erase` on W3 gives V3 (β ∈ W3 if in the disc, by (a) and `one_le_ord`). Set V2 = W2, so ρ ∈ V2.
   - χ = χ₁ (≠ 1): the pole sits in the χχ₁ = 1 term. `exists_erase` on W2 gives V2, and V3 = W3. ρ survives in V2. If ρ ≠ β this is immediate. If ρ = β, the case clause forces 2 ≤ ord χ₁ β = W2.count β, so one copy remains.
   - otherwise: there is no pole term at 2+it. Set V2 = W2, V3 = W3, and use j(1−β) ≥ 0 and 2^{−j} ≥ 0.
   In every case |V2| ≤ |W2|, |V3| ≤ |W3|, ρ ∈ V2, and for all j:
   Re powSum V2 + Re powSum V3 + Re[χ=1-pole] + Re[χχ₁=1-pole] ≤ Re powSum W2 + Re powSum W3 + j(1−β) + 2^{−j}.
6. *Apply `power_step`* to the multiset M := {1/(2−w) : w ∈ W0+V1} + {1/(2+it−w) : w ∈ V2+V3}, with z := 1/(2+it−ρ), parameters (8C+4)L, δ := 1−β and x := 1−Re ρ. Check the hypotheses:
   - z ∈ M, because ρ ∈ V2.
   - 1 ≤ (8C+4)L, because L ≥ 1/2.
   - δ > 0.
   - 0 ≤ x ≤ 1/2, because 1/2 ≤ Re ρ < 1.
   - |z| = 1/(2−Re ρ) = 1/(1+x) (equality).
   - |M| ≤ |W0|+|W1|+|W2|+|W3| ≤ 4CL ≤ (8C+4)L.
   - Power sums, for j = k+1 ≥ 1: add the four instances of (c) from `exists_list`, the two erasure inequalities (steps 4 and 5), and `der_pos` (§2.1) at (k, t), which kills the four D-terms. The principal pole at t=0 has real part 1 and cancels against step 4. The pole terms at 2+it cancel against step 5. The result is
     Re ∑_{y∈M} y^j ≤ 2j(1−β) + 8CL/2^j + 2/2^j ≤ 2jδ + (8C+4)L/2^j  (using 2 ≤ 4L).
   `power_step` then gives log(1/(D(8C+4)L(1−β)))/(D(8C+4)L) ≤ 1 − Re ρ. With c = 1/(D(8C+4)) this is exactly c·log(c/((1−β)L))/L ≤ 1−Re ρ. ∎

## 3. What was run (and what was not)

- `RH_Run13RepulsionCompanion.lean` contains 17 `example`s. Each copies an upstream statement verbatim (binders, hypotheses, conclusion) and is closed only by the upstream constant (`powSum` is checked by `rfl` against its body). It ends with `#print axioms` for 11 constants. **Typechecked**: exit 0, wall 57 s, 2026-12-01 14:17–14:18 GMT. It was run with Lean v4.33.1 against the compiled pinned oleans in `/workspace/nfe_lean_out` (built in an earlier Grok run on 2026-11-25; not rebuilt this run). Every listed constant, including the two remaining inputs, depends only on `[propext, Classical.choice, Quot.sound]`. There is no `sorryAx` and no custom axiom.
- `Mutant_repulsion_drop_case.lean`: the target statement with the case clause removed. It **fails** as expected (Type mismatch, exit 1).
- `constants_check.py` checks the elementary constant bookkeeping (2080 = 32·65, 256/9 ≤ 32, the geometric sum, 8CL+2 ≤ (8C+4)L for L ≥ 1/2, and the identity for c) with exact rationals. Result: ALL OK. It does not check the analytic inputs.
- Source blobs of the 6 upstream files were compared with `git rev-parse <pin>:path` in a local checkout at the pin. Result: all MATCH.
- **Not done:** no fresh rebuild of upstream from source in this run, and no kernel replay of the dependency closure beyond what `#print axioms` reports. The prose in §2 is a human translation, checked by hand against the source lines. It is not machine-checked as prose.

## 4. Remaining dependencies (exact names)

1. `GlobalTheory.LogDerivHigher.main` (IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222): the local explicit formula for the Taylor coefficients of −L′/L near 2+it, with zero count ≤ C log(q(|t|+2)) in the radius-3 disc. Its own inputs in that file include `extend`, `derSeries_eq` (l.103), `LogDerivLFunctionStrip` and `NormSubOneMulRiemannZetaLe`. It has not yet been written up in the swarm.
2. `GlobalTheory.T.neg_one_le_sum_fejer_cos_re_pow_and_lower_bound` = `GlobalTheory.weighted_fejer_positivity` (WeightedFejerPositivity.lean): the Fejér-kernel positivity. Not yet written up.
3. Mathlib only (e.g. `LFunction_ne_zero_of_one_le_re`, `differentiableAt_LFunction`, `AnalyticOnNhd.analyticOrderAt_ne_top_of_isPreconnected`, `Real.log_two_gt_d9`, `isLittleO_log_rpow_rpow_atTop`).

## RESULT / RESUME HERE

RESULT: T-2's repulsion input (`GlobalTheory.Lin.Repulsion.repulsion`, Repulsion.lean:246), with all 10 local lemmas and the Turán step (`powerSum_weighted_ineq`, `powerSum_repulsion`), is written up. A verbatim companion typechecked (exit 0) and the axiom audit was executed. The two analytic inputs listed in §4 remain.

RESUME HERE: `GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le` (SumRpowZerosLe.lean:124, blob bb5e8190…), then `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (ExplicitFormulaDirichletZerosRightHalf.lean:204). Use the same pattern: prose plus a verbatim companion against `/workspace/nfe_lean_out`. After that, `GlobalTheory.LogDerivHigher.main` (shared by repulsion and likely the zero-sum file) and `weighted_fejer_positivity`.
