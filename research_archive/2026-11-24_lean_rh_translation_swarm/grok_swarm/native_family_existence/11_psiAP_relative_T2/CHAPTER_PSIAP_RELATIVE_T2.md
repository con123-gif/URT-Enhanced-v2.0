# Chapter 11: T-2, the relative-error PNT for ψ in progressions, `GlobalTheory.Lin.PsiRel.psiAP_relative`

**Lane:** grok_swarm/native_family_existence. **Agent:** Grok (scheduled swarm run, started 2026-12-01 12:14 GMT).
**Upstream:** `leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005`, Lean 4.33.1, Mathlib `0df444a`.
**Status:** DONE (prose + executed companion). Every local lemma and the main theorem of
`ChebyshevPsiProgressionRelativeError.lean` is written out below. `RH_Run12PsiAPRelativeCompanion.lean` restates all 8
declarations and the 4 imported trust statements verbatim. It was **typechecked** (exit 0, 54 s) against the compiled pinned
closure in `/workspace/nfe_lean_out`, and its `#print axioms` was **executed**: every declaration uses only
`[propext, Classical.choice, Quot.sound]`. A mutation test (`mainLower` with /4 strengthened to /2) **fails** as expected.
Raw output is in `VALIDATION_LOG.txt`. The prose itself is a human reading of the Lean proof; it is not machine-checked.

This closes the open item recorded in chapter 10: "T-2 (`PsiRel.psiAP_relative`) is compiled and axiom-audited here, but its proof is not written up in prose yet".
Where it sits: `psiAP_relative` → (re-export `GlobalTheory.T.chebyshevPsiProgression_relative_error`) → `Lin.pi_rel_of_psi_rel` (T-3, ch. 10) → `Lin.primesRel_holds` (ch. 10).

## Source files (blob-identical to the pin; `git rev-parse 40e56ba:<path>` = `git hash-object <path>`, see VALIDATION_LOG)
Paths are under `src/Development/AbelianVarietyTheory/`.
| file | blob |
|---|---|
| `Proofs/GlobalInterpolation/ChebyshevPsiProgressionRelativeError.lean` | `cfb9d5774f4f23dc67ad4e36f0327287dd7d2946` |
| `Proofs/GlobalInterpolation/ChebyshevPsiProgressionRelativeErrorStatement.lean` | `cbd44f42ba5e84d95a3dce6569a6592ba177efdc` |
| `Proofs/GlobalInterpolation/ExceptionalDirichletZeroUniqueZeroFreeRegionStatement.lean` | `9aec34984e509bd230e5e4e116d4cd1e9de76b6b` |
| `Proofs/GlobalInterpolation/RepulsionStatement.lean` | `d7ea06d97332431160210392b2296fe7b2034e48` |
| `Proofs/GlobalInterpolation/ExplicitFormulaDirichletZerosRightHalfStatement.lean` | `89c40a65e0d4d4a12354a330e941398e33eb7a7f` |
| `Proofs/GlobalInterpolation/SumRpowZerosLeStatement.lean` | `a490e42f25da15b066d2861e79bbd9bec4783a61` |
| `Definitions/GlobalTwisting/ZerosDisc.lean` | `23e05538f0493067c9c836f32453115a1a094d24` |

The olean of the main file was built on 2026-11-25 by the run-10 incremental build. Its source is in the 486-module closure that ch. 10 blob-checked (`closure_blob_check.tsv`: 486 modules, 0 mismatches).

## 0. Notation (ZerosDisc.lean)
- `zerosBox χ σ T = {ρ : σ ≤ Re ρ, Re ρ < 1, |Im ρ| ≤ T, L(χ,ρ) = 0}` (l.10). `ord χ ρ` = `analyticOrderNatAt (LFunction χ) ρ` (l.13).
- `psiAP M b u = Σ_{1 ≤ n ≤ ⌊u⌋, n ≡ b (M)} Λ(n)` (l.24). `IsExc`, `ExcData`: see ch. 10 §0 (l.26, l.31).
- Here φ = `M.totient`, S_χ(u) = Σ_{1≤n≤⌊u⌋} Λ(n)χ(n), and Z_χ(u,T) = Σ_{ρ ∈ zerosBox χ (1/2) T} ord(ρ)·u^ρ/ρ (a `finsum`).
- The target main term is main(θ,β,u) = u − θ·u^β/β.
- The target error factor is P = exp(−c₃ log u / log M) + exp(−√(c₃ log u)).

## 1. Statement (ChebyshevPsiProgressionRelativeError.lean:294)
```lean
theorem psiAP_relative : ∃ c₀ : ℝ, 0 < c₀ ∧ ∀ c₁ : ℝ, 0 < c₁ → c₁ ≤ c₀ → ∃ c₂ c₃ C : ℝ, 0 < c₂ ∧ 0 < c₃ ∧ 0 < C ∧
  ∀ (M : ℕ) [NeZero M] (b : ℕ) (θ : ℤ) (β u : ℝ), 3 ≤ M → Nat.Coprime b M → ExcData c₁ M b θ β → (M : ℝ) ^ c₂ ≤ u →
  |(M.totient : ℝ) * psiAP M b u - (u - θ * (u ^ β / β))| ≤
    C * (Real.exp (-c₃ * Real.log u / Real.log M) + Real.exp (-Real.sqrt (c₃ * Real.log u))) * (u - θ * (u ^ β / β))
```
**In words.** There is a threshold c₀ > 0 such that, for every c₁ ∈ (0, c₀], there are constants c₂, c₃, C > 0 with the following property. Take any modulus M ≥ 3, any residue b coprime to M, and any (θ, β) satisfying `ExcData c₁ M b θ β`:
- either θ = 0 and M has no c₁-exceptional pair at all, in which case β is arbitrary;
- or θ = χ₁(b) for the c₁-exceptional real character χ₁ with exceptional zero β.

Then for all u ≥ M^{c₂},

  |φ(M)·ψ(u; M, b) − (u − θu^β/β)| ≤ C·P·(u − θu^β/β).

The constants depend only on c₁. They are uniform in M, b, θ, β and u. The error is *relative* to the main term, which may be much smaller than u when β is very close to 1 and θ = 1.

**Upstream inputs (exact names; all four are Statement re-exports):**
- **(E)** `GlobalTheory.T.exceptionalDirichletZero_unique_zeroFreeRegion`, which is `GlobalTheory.ExceptionalPair.main` (T-1; ch. 04/06/09). It gives c₀, and for each c₁ ≤ c₀ a constant c > 0 such that for all M ≥ 3:
  - (E1) exceptional pairs are unique;
  - (E2) every exceptional pair (χ, β) has χ ≠ 1, 7/8 ≤ β, L(χ, β) = 0, ord χ β = 1 and c/(M² log M) ≤ 1 − β;
  - (E3) every zero ρ with Re ρ < 1 is either real and exceptional (Im ρ = 0 and `IsExc c₁ χ (Re ρ)`) or has Re ρ ≤ 1 − c/log(M(|Im ρ| + 2)).
- **(R)** `GlobalTheory.T.one_sub_re_ge_of_exceptional_zero_repulsion`, which is `GlobalTheory.Lin.Repulsion.repulsion` (Repulsion.lean:246). This is Deuring–Heilbronn repulsion. There is d > 0 such that, for a real non-principal χ₁ with L(χ₁, β) = 0 and 1/2 ≤ β < 1, and any zero ρ of any L(χ, ·) with 1/2 ≤ Re ρ < 1 and (χ, ρ) ≠ (χ₁, β) (or ord χ₁ β ≥ 2), and any L ≥ log(q(|Im ρ| + 2)):
  d·log(d/((1−β)L))/L ≤ 1 − Re ρ.
- **(EF)** `GlobalTheory.T.explicit_formula_dirichlet_zeros_right_half`, which is `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (ExplicitFormulaDirichletZerosRightHalf.lean:204). There is Ce > 0 such that, for all q, χ and 2 ≤ T ≤ u, `zerosBox χ (1/2) T` is finite and
  ‖S_χ(u) − [χ = 1]·u + Z_χ(u,T)‖ ≤ Ce·(u/T + √u·q³)·log(quT)².
- **(ZS)** `GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le`, which is `GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le` (SumRpowZerosLe.lean:124). This is a log-free zero-density sum. There are A, Ca, η₀ > 0 such that, for all q, 2 ≤ T, (qT)^A ≤ u and η ≥ 0:
  Σ_χ Σ_{ρ ∈ zerosBox χ (1/2) T, Re ρ ≤ 1−η} ord(ρ)·u^{Re ρ − 1} ≤ Ca·(u^{−η/2} + u^{−η₀}).

## 2. Local lemmas (each restated verbatim in the companion)

### 2.1 `orth` (l.12): orthogonality
For M with b coprime to M, and any real u:
  φ(M)·psiAP M b u = Σ_χ χ(b⁻¹)·S_χ(u), as an identity in ℂ.

*Proof.*
1. b is a unit in ℤ/M. Swap the two finite sums.
2. For each n, Mathlib `DirichletCharacter.sum_char_inv_mul_char_eq` gives Σ_χ χ(b⁻¹)χ(n) = φ(M) if (b : ℤ/M) = n, and 0 otherwise.
3. (b : ℤ/M) = n holds exactly when n ≡ b (mod M) (`ZMod.natCast_eq_natCast_iff`). This turns the filtered sum defining psiAP into the weighted unfiltered sum.

Non-coprime n need no separate case: both sides give 0 for them.

### 2.2 `zsum` (l.32): trivial bound on a zero sum
Take sets s ⊆ t ⊆ ℂ with t finite, weights o : ℂ → ℕ, u > 0, and Re ρ ≥ 1/2 on s. Then
  ‖Σ_{ρ∈s} o(ρ)u^ρ/ρ‖ ≤ 2u·Σ_{ρ∈t} o(ρ)u^{Re ρ − 1}.

*Proof.*
1. Apply the triangle inequality.
2. For each term, |u^ρ| = u^{Re ρ} because u > 0, and |ρ| ≥ Re ρ ≥ 1/2. So |u^ρ/ρ| ≤ 2u^{Re ρ} = 2u·u^{Re ρ − 1}.
3. Enlarge s to t. The added terms are ≥ 0, and s is finite as a subset of t.

### 2.3 `combine` (l.51): the general orthogonality-plus-approximation step
Suppose:
- for every χ, ‖S_χ(u) − [χ=1]u + Z(χ)‖ ≤ E, with E ≥ 0;
- for every χ, ‖Z(χ) − e(χ)‖ ≤ B(χ);
- Σ_χ χ(b⁻¹)e(χ) = x, with x real.

Then |φ(M)·psiAP M b u − (u − x)| ≤ M·E + Σ_χ B(χ). Here Z, e : characters → ℂ and B : characters → ℝ are arbitrary.

*Proof.*
1. Σ_χ χ(b⁻¹)[χ=1]u = u, since only χ = 1 contributes and 1(b⁻¹) = 1 because b⁻¹ is a unit.
2. With `orth` and the third hypothesis:
   φψ − (u − x) = Σ_χ χ(b⁻¹)·[(S_χ − [χ=1]u + Z(χ)) − (Z(χ) − e(χ))].
3. Use the triangle inequality, ‖χ(·)‖ ≤ 1, and the first two hypotheses. This bounds the sum by Σ_χ (E + B(χ)) = φ(M)·E + Σ B, since the number of Dirichlet characters mod M is φ(M) (`card_eq_totient_of_hasEnoughRootsOfUnity`).
4. Finally φ(M) ≤ M and E ≥ 0. Without E ≥ 0 this last step would fail.

### 2.4 `struct` (l.83): from a zero configuration to an error bound
Hypotheses, for some real T, η, E ≥ 0 and u > 0:
- (h1) for every χ, `zerosBox χ (1/2) T` is finite and ‖S_χ(u) − [χ=1]u + Z_χ(u,T)‖ ≤ E;
- (h2) the zero configuration is one of two kinds:
  - (i) θ = 0 and every zero in every box has Re ρ ≤ 1 − η; or
  - (ii) there is χ₁ with χ₁² = 1, χ₁(b) = θ, β ∈ zerosBox χ₁ (1/2) T and ord χ₁ β = 1, and every zero ρ of every box has either (χ, ρ) = (χ₁, β) or Re ρ ≤ 1 − η.

Conclusion:
  |φ(M)ψ − (u − θu^β/β)| ≤ M·E + 2u·Σ_χ Σ_{ρ ∈ zerosBox χ (1/2) T, Re ρ ≤ 1−η} ord(ρ)u^{Re ρ − 1}.

*Proof.* Apply `combine` with Z(χ) = Z_χ(u,T) and B(χ) = 2u·(the χ-th inner sum).
- Case (i): take e = 0, so x = 0 = θ·(…). `zsum` with s = the box and t = box ∩ {Re ≤ 1−η} applies, since s ⊆ t by (i). The set t is finite, and Re ≥ 1/2 on the box.
- Case (ii): take e(χ) = [χ = χ₁]·u^β/β.
  - For χ = χ₁, split the box as {β} ⊔ (box ∖ {β}) (`finsum_mem_insert`). The β term is ord·u^β/β = u^β/β because ord = 1. So Z − e is the sum over box ∖ {β}, and every element of that set has Re ≤ 1 − η by (ii). Apply `zsum`.
  - For χ ≠ χ₁, e = 0 and every zero has Re ≤ 1 − η by (ii). Apply `zsum`.
  - Finally x = χ₁(b⁻¹)·u^β/β. Since χ₁² = 1 and b is a unit, χ₁(b)² = 1, so χ₁(b⁻¹) = χ₁(b) = θ. Also (u:ℂ)^(β:ℂ) is the real power because u ≥ 0 (`Complex.ofReal_cpow`).

Scope: no sign condition on η is needed here. β enters only through β ∈ zerosBox, so Re β = β ≥ 1/2.

### 2.5 `mainLower` (l.135): the main term is not too small
If θ ≤ 1, 7/8 ≤ β < 1 and V ≥ 8, then
  e^V·min(1, (1−β)V)/4 ≤ e^V − θ·e^{βV}/β.

*Proof.* Set x = (1−β)V > 0. Then e^{βV} = e^V e^{−x}, e^{−x} ≤ 1/(1+x), and x ≥ 8(1−β) because V ≥ 8. The key claim is e^{−x}/β ≤ 1 − min(1,x)/4:
- *x ≥ 1:* 1/(1+x) ≤ 1/2 ≤ (3/4)(7/8) ≤ (3/4)β.
- *x ≤ 1:* β ≥ 1 − x/8. One checks (1 − x/8)(1 − x/4)(1 + x) − 1 = 5x/8 − 11x²/32 + x³/32, which is ≥ 9x/32 ≥ 0 on [0,1]. So 1/(1+x) ≤ β(1 − x/4). The coefficient identity is checked exactly in `constants_check.py`.

Then θ·(e^V e^{−x}/β) ≤ 1·(e^V e^{−x}/β) ≤ e^V(1 − min/4). The first step uses θ ≤ 1 and that the factor is ≥ 0, so it covers negative θ as well.

### 2.6 `realEnd` (l.163): choice of c₂, c₃, C (pure real analysis)
**Inputs:** Ce, Ca, η₀, c′, K, cw > 0 and any R₀.
**Explicit outputs:**
- R = max(R₀, 2, 1/η₀);
- c₃ = min(1/4, c′/20, c′²/4);
- c₂ = 20R + 4R²;
- C = 4((3072Ce + 2Ca)/cw + 2CaK).

**Claim.** Let m ≥ 1, V ≥ c₂m, s = √V and L = 10m + s. Then:
- (a) V > 0 and R₀L ≤ V;
- (b) whenever w ≥ cw·e^{−3m},
  e^m·Ce·(e^{−(8m+s)} + e^{−V/2}e^{3m})·(9m+V+s)² + 2Ca·(K·w·e^{−c′V/L} + e^{−η₀V}) ≤ C·P·w/4,
  where P = e^{−c₃V/m} + e^{−√(c₃V)}.

*Proof.*
1. **Size relations.** V ≥ 20Rm and V ≥ 4R², so s ≥ 2R. Hence R·10m ≤ V/2 and R·s ≤ s²/2 = V/2, which gives RL ≤ V. From R ≥ R₀, R ≥ 2 and R ≥ 1/η₀ this yields (a), 2L ≤ V and L ≤ η₀V.
2. **(p1)** e^{−s/2} ≤ P, because √(c₃V) ≤ s/2 (c₃ ≤ 1/4).
3. **(p2)** e^{−c′V/L} ≤ P, in two cases:
   - if s ≤ 10m, then L ≤ 20m, so c′V/L ≥ (c′/20)V/m ≥ c₃V/m;
   - if s ≥ 10m, then L ≤ 2s, so c′V/L ≥ c′s/2 ≥ √(c₃V), since c₃ ≤ c′²/4.
4. **(q1)** (9m+V+s)² ≤ (2V)² ≤ 1536·e^{s/2}. This uses e^y ≥ y⁴/4! at y = s/2, so (s/2)⁴/24 = V²/384.
5. **(q2)** e^m(e^{−(8m+s)} + e^{−V/2}e^{3m})·e^{s/2} ≤ 2e^{−3m}e^{−s/2}:
   - the first exponent is −7m − s/2 ≤ −3m − s/2;
   - the second, 4m − V/2 + s/2 ≤ −3m − s/2, is equivalent to 14m + 2s ≤ V, which follows from 2L ≤ V.
6. **(q3)** e^{−η₀V} ≤ e^{−3m}e^{−s/2}, because η₀V ≥ L ≥ 3m + s/2.
7. **(q4)** e^{−3m}e^{−s/2} ≤ (w/cw)·P, by the hypothesis on w and (p1).
8. **Total.** The left side is ≤ 3072Ce(w/cw)P + 2Ca(KwP + (w/cw)P), which equals C·P·w/4 exactly. The identity is checked exactly in `constants_check.py`.

All dependence on M and u goes through m = log M and V = log u.

### 2.7 `etaChoice` (l.256): which zero-free width to use
**Inputs:** c, d > 0.
**Explicit outputs:** d₀ = min(1, d/e), c′ = min(c/2, d/4), K = 1/d₀, R₁ = 4/d. These satisfy c′ > 0, c′ ≤ c/2 and K ≥ 1.

**Claim.** For all δ > 0 and R ≥ max(0, R₁) there is a ≥ 0 with a = c **or** a = d·log(d/δ), and
  e^{−aR/2} ≤ K·min(1,δ)·e^{−c′R}.

*Proof.*
- *δ ≥ d₀:* take a = c. Then K·min(1,δ) ≥ d₀/d₀ = 1, and cR/2 ≥ c′R.
- *δ ≤ d₀:* take a = d·ℓ with ℓ = log(d/δ). Since d/δ ≥ d/d₀ ≥ e, ℓ ≥ 1. Also min(1,δ) = δ and e^{−ℓ} = δ/d ≤ δ/d₀. It remains to show ℓ + c′R ≤ ℓdR/2. Since dR ≥ 4 (from R ≥ 4/d), ℓ ≤ ℓdR/4. Since c′ ≤ d/4 and ℓ ≥ 1, c′R ≤ ℓdR/4.

*Meaning.* δ = (1−β)L measures how close the exceptional zero is to 1. If it is not close (δ ≥ d₀), use the plain zero-free region of width c/L. If it is close, use the Deuring–Heilbronn width d·log(d/δ)/L, whose extra saving pays exactly for the factor min(1,δ). That factor is the possible smallness of the main term (§2.5).

## 3. Proof of `psiAP_relative` (l.294–424)

**Constants.**
- Take c₀ from (E). Given c₁ ∈ (0, c₀], take c from (E), d from (R), Ce from (EF), and (A, Ca, η₀) from (ZS).
- Apply `etaChoice c d` to get (c′, K, R₁).
- Apply `realEnd Ce Ca η₀ c′ K (min 1 c) (max(R₁, A, 8))` to get (c₂, c₃, C). These are the output constants, so they depend on c₁ only.

**Setup.** Fix M ≥ 3, b coprime to M, (θ, β) with `ExcData`, and u ≥ M^{c₂}.
1. **Logarithmic variables.** u > 0, so write u = e^V and m = log M. Then m ≥ 1, because M ≥ 3 > e. Also c₂m ≤ V.
2. **Consequences of `realEnd`(a)** with L = 10m + √V: V > 0 and max(R₁, A, 8)·L ≤ V. Hence:
   - L ≥ 10;
   - 8L ≤ V;
   - AL ≤ V;
   - R₁ ≤ V/L.
3. **The box height.** T = e^{8m+√V}. Then:
   - T ≥ 2;
   - T ≤ u, since 8m + √V ≤ L ≤ V;
   - (MT)^A = e^{A(9m+√V)} ≤ e^{AL} ≤ u.

   So (EF) and (ZS) apply with this T.
4. **(hlog)** If |Im ρ| ≤ T, then 0 < log(M(|Im ρ|+2)) ≤ L. Indeed M(|Im ρ|+2) ≥ 6, and M(T+2) ≤ M²T = e^L since M ≥ 3 and T ≥ 2.
5. **(hzf)** Every ρ ∈ zerosBox χ (1/2) T is either real and c₁-exceptional for χ, or has Re ρ ≤ 1 − c/L. This is (E3) combined with (hlog).

**Shared mechanism `core`.** This one inner claim serves both cases. Suppose a ≥ 0 and w satisfy:
- (i) min(1,c)·e^{−3m} ≤ w;
- (ii) e^{−a(V/L)/2} ≤ K·w·e^{−c′V/L};
- (iii) e^V·w/4 ≤ main;
- (iv) the zero configuration of `struct`(h2) holds with η = a/L.

Then |φψ − main| ≤ C·P·main.

*Proof of core.*
1. `struct` with E = Ce(u/T + √u·M³)·log(MuT)², taking h1 from (EF), bounds |φψ − main| by M·E + 2u·(zero sum).
2. (ZS) with η = a/L ≥ 0 bounds the zero sum by Ca(u^{−a/(2L)} + u^{−η₀}).
3. Rewrite with u = e^V and M = e^m:
   - log(MuT) = m + V + 8m + √V;
   - u/T = e^V·e^{−(8m+√V)};
   - √u·M³ = e^V·e^{−V/2}e^{3m};
   - u^{−a/(2L)} = e^{−a(V/L)/2}, which is ≤ K·w·e^{−c′V/L} by (ii).
4. The total is then e^V times exactly the left side of `realEnd`(b), which applies by (i). So it is ≤ e^V·C·P·w/4 ≤ C·P·main by (iii).

**Case A: `ExcData` first branch** (θ = 0, no exceptional pair mod M).
- Take a = c and w = 1. Then (i) holds since min(1,c)e^{−3m} ≤ 1, and (ii) holds since c/2 ≥ c′ and K ≥ 1.
- main = e^V, so (iii) is trivial.
- (iv)(i) holds: by (hzf), every boxed zero has Re ≤ 1 − c/L, because the exceptional alternative is excluded by hypothesis.

**Case B: `ExcData` second branch** (χ₁ with `IsExc c₁ χ₁ β` and χ₁(b) = θ).
1. **Facts about χ₁.** (E2) gives χ₁ ≠ 1, 7/8 ≤ β, L(χ₁, β) = 0 for χ₁ itself (`IsExc` only speaks of the primitive character), ord = 1 and c/(M² log M) ≤ 1 − β. Also θ ≤ 1, since |θ| = |χ₁(b)| ≤ 1.
2. **Choice of a and w.** Apply `etaChoice` with δ = (1−β)L > 0 and R = V/L ≥ R₁. This gives a, and we take w = min(1, (1−β)L).
3. **(i).** min(1,c)·e^{−3m} ≤ 1. Also min(1,c)/M³ ≤ c/M³ ≤ c/(M²m) ≤ 1 − β ≤ (1−β)L, using m ≤ M and L ≥ 1.
4. **(ii)** is the `etaChoice` output.
5. **(iii).** w ≤ min(1, (1−β)V) because L ≤ V. Then apply `mainLower` (θ ≤ 1, 7/8 ≤ β < 1, V ≥ 8L ≥ 8).
6. **(iv)(ii).** First, β ∈ zerosBox χ₁ (1/2) T: we have β ≥ 7/8 ≥ 1/2, β < 1, |Im β| = 0 ≤ T and L(χ₁, β) = 0. Then for each boxed zero ρ of χ:
   - *If a = c:* by (hzf), either Re ρ ≤ 1 − c/L, or (χ, Re ρ) is exceptional with Im ρ = 0. In the second case, (E1) uniqueness gives χ = χ₁ and Re ρ = β, so ρ = β.
   - *If a = d·log(d/((1−β)L)):* if (χ, ρ) = (χ₁, β) we are done. Otherwise apply (R) with q = M, L = L and the disjunct "χ ≠ χ₁ ∨ ρ ≠ β". Its hypotheses are: χ₁ ≠ 1, χ₁² = 1, β < 1, 1/2 ≤ β, L(χ₁,β) = 0, L(χ,ρ) = 0, 1/2 ≤ Re ρ < 1, and log(M(|Im ρ|+2)) ≤ L by (hlog). (R) gives a/L ≤ 1 − Re ρ.
7. `core` gives the bound. ∎

**Hypotheses actually used.**
- M ≥ 3 is used for (E), for m ≥ 1 and for hlog.
- b coprime to M is used for orthogonality and χ₁(b⁻¹) = χ₁(b).
- `ExcData` is used for the case split; θ ∈ ℤ is used only through θ ≤ 1 and θ = χ₁(b).
- u ≥ M^{c₂} is used through V ≥ c₂m.
- c₁ ≤ c₀ is used to invoke (E).

`[NeZero M]` is an instance argument and is implied by M ≥ 3. Nothing beyond the four trust statements and Mathlib is invoked: the executed `#print axioms` shows only the three standard axioms.

## 4. Remaining dependencies (exact names; not unpacked in this chapter)
- `GlobalTheory.Lin.Repulsion.repulsion` (Repulsion.lean:246, blob `e82fde60…`). **No prose write-up found** under `grok_swarm/` (grep of the branch at a3c8760).
- `GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le` (SumRpowZerosLe.lean:124, blob `bb5e8190…`). **No prose write-up found.**
- `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` (ExplicitFormulaDirichletZerosRightHalf.lean:204, blob `be33f006…`). Ch. 08 lists its call chain only; **no proof write-up found.**
- `GlobalTheory.ExceptionalPair.main` (T-1): covered in ch. 04/06/09.
- Mathlib: `DirichletCharacter.sum_char_inv_mul_char_eq`, `DirichletCharacter.card_eq_totient_of_hasEnoughRootsOfUnity`, `Complex.norm_cpow_eq_rpow_re_of_pos`, `Complex.ofReal_cpow`, `finsum_mem_insert`, `Real.pow_div_factorial_le_exp`, `Real.add_one_le_exp`.

## 5. Validation actually run (raw output in VALIDATION_LOG.txt)
1. **Companion typecheck.** `lean RH_Run12PsiAPRelativeCompanion.lean`, run with LEAN_PATH = the 8 pinned packages + `/workspace/nfe_lean_out`, under `nice -n 19` and OMP_NUM_THREADS=1. Exit 0, 54 s, 2026-12-01 12:16–12:17 GMT. It checks all 8 local declarations, the 4 trust statements (verbatim) and `chebyshevPsiProgression_relative_error = psiAP_relative` by `rfl`.
2. **`#print axioms`** for all 9 constants: each `[propext, Classical.choice, Quot.sound]`.
3. **Mutation test** `Mutant_mainLower_div2.lean`: exit 1 with a type mismatch, as expected. This shows the companion's statements are not vacuous re-typings.
4. **Source matching.** `git rev-parse 40e56ba:<path>` equals `git hash-object` for all source files in the table. The olean set is the one blob-checked in ch. 10 (486 modules, 0 mismatches).
5. **`constants_check.py`**: exact rational checks of the `mainLower` polynomial and the `realEnd` constants 384/1536/3072 and final identity. All OK.

Not done: no rebuild of the oleans (the existing build was reused), and no kernel re-check of the transitive closure beyond what `lean` does on import.

## RESUME HERE
Next executable task in this lane: write up `GlobalTheory.Lin.Repulsion.repulsion` (Repulsion.lean:246), the Deuring–Heilbronn input. Begin with its local lemmas, typecheck a verbatim companion against `/workspace/nfe_lean_out`, then do the same for `ZeroSum.sum_rpow_zeros_le` (SumRpowZerosLe.lean:124) and `ExplicitFormulaRight.explicit_formula_right` (l.204).
