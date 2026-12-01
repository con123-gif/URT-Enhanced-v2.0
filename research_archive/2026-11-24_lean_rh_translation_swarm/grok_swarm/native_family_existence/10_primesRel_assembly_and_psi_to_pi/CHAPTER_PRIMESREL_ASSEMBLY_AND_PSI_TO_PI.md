# Chapter 10: assembling `Lin.primesRel_holds`, and the ψ→π transfer `Lin.pi_rel_of_psi_rel` (trust item T-3)

**Lane:** grok_swarm/native_family_existence. **Agent:** Grok (scheduled swarm run, started 2026-12-01 10:17 GMT).
**Upstream:** `leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005`, Lean 4.33.1 (819816b), Mathlib `0df444a`.
**Status:** DONE for T-3 and the `primesRel_holds` assembly: SOURCE-MATCHED and ELABORATED. The companion was actually typechecked against compiled pinned source, and its axiom audit was actually executed (see §5). T-2 (`PsiRel.psiAP_relative`) is compiled and axiom-audited here, but its proof is **not** written up in prose yet; that is the next task.

This chapter closes the item left open in chapters 04, 07 and 08: "Not unpacked: the proofs of … `PsiRel.psiAP_relative` and `pi_rel_of_psi_rel` (T-2, T-3)". It also gives the first executed `#print axioms` for `primesRel_holds`. `grok_swarm/lean_validation/TIER_C.md` records that no such output had been obtained before.

Where it sits on the main path: `primesRel_holds` → `GlobalTheory.EX.smallPrimeOne_of_primesRel` (D-3) → `UpperTheory.Top.recS` → … → `everyCharacter` (chapters 01 and 07 §"main path").

## Source files (all blob-identical to the pin; checked, see §5.1)
| file (under `src/`) | git blob at 40e56ba |
|---|---|
| `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/PrimesInProgressionsRelativeError.lean` | `4cf93c8549175abf9f00c308b4b8b76cc76d58ff` |
| `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/PrimeCountRelativeErrorOfPsiRelativeError.lean` | `d220cace80f748bd9186d76a7dac584220fa3f20` |
| `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/PrimeCountRelativeErrorOfPsiRelativeErrorStatement.lean` | `d2411c920a713f7606f2c49245872a6730609d01` |
| `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ChebyshevPsiProgressionRelativeError.lean` | `cfb9d5774f4f23dc67ad4e36f0327287dd7d2946` |
| `Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExceptionalDirichletZeroUniqueZeroFreeRegionStatement.lean` | `9aec34984e509bd230e5e4e116d4cd1e9de76b6b` |
| `Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ZerosDisc.lean` | `23e05538f0493067c9c836f32453115a1a094d24` |
| `Formalism/GL3MeanSquares/SmoothedRemainderRealIntegralFormula.lean` | `9d9ece3ed20ea4480c0981c5a799d1de983701bb` |

**Files in this folder:** this chapter; `RH_Run11PsiToPiCompanion.lean`; `VALIDATION_LOG.txt` (all raw run output); `EVIDENCE_bundle.py` (self-extracting, sha256-checked: CLAIM.md, `RH_Run10Companion.lean`, `Mutant_step_drop_4_over_s.lean`, `blob_check.py`, `closure_blob_check.tsv`, `10_build_run.log`, `build_closure_incremental.py`, `clos.py`, `lean_path.txt`, raw logs).

## 0. Notation (the exact upstream definitions)
- `Li X = ∫_2^X dt / log t` and `Emain θ β X = Li X − θ·Li(X^β)` (SmoothedRemainderRealIntegralFormula.lean:105, 107; namespace `Formalism.HermitianLattices.GL2PrimeSums`).
- `psiAP M b u = Σ_{n ∈ [1,⌊u⌋], n ≡ b (mod M)} Λ(n)` (ZerosDisc.lean:24).
- `IsExc c₁ χ β`: χ² = 1, 1 − c₁/log M < β < 1, and L(χ_prim, β) = 0, where χ_prim is the primitive character inducing χ (ZerosDisc.lean:26).
- `ExcData c₁ M b θ β`: **either** θ = 0 and there is no exceptional pair at all, **or** there is a χ with `IsExc c₁ χ β` and χ(b) = θ (ZerosDisc.lean:31). If θ = 0, β is unconstrained.
- In `PrimeCountRelativeErrorOfPsiRelativeError.lean` (namespace `GlobalTheory.Lin.PsiToPi`):
  - `mainPsi θ β u = u − θ·u^β/β` (l.10);
  - `wt P n = log n` if n is prime and P n holds, and 0 otherwise (l.12);
  - `cnt P u = #{p ∈ [1,⌊u⌋] : p prime, P p}` (l.14).
- Write ψ_P(u) = Σ_{n ≤ u, P n} Λ(n), ϑ_P(u) = Σ_{k ≤ ⌊u⌋} wt P k and π_P = cnt P.
- Write E_{a}(u) = exp(−a·log u / log B) + exp(−√(a·log u)).

## 1. The target predicate `GlobalTheory.Lin.PrimesRel` (ZerosDisc.lean:35)
There exist constants c₁, c₂, c₃, C_A, c_S with 0 < c₁ ≤ 1/8 and c₂, c₃, C_A, c_S > 0 such that, for every modulus M ≥ 3:
1. (uniqueness) any two exceptional pairs `IsExc c₁ χ β` and `IsExc c₁ χ' β'` are equal: χ = χ′ and β = β′;
2. (Siegel-type gap) every exceptional pair satisfies c_S/(M² log M) ≤ 1 − β;
3. (relative PNT in progressions) for every b coprime to M, every θ ∈ ℤ and β ∈ ℝ with `ExcData c₁ M b θ β`, and every X ≥ M^{c₂}:
   |φ(M)·#{p ≤ X prime, p ≡ b (mod M)} − Emain θ β X| ≤ C_A·E_{c₃}(X)·Emain θ β X.

All five constants are uniform: they do not depend on M, b, θ, β or X. This is checked by `Iff.rfl` in the companion §1.

## 2. Assembly: `GlobalTheory.Lin.primesRel_holds : PrimesRel` (PrimesInProgressionsRelativeError.lean:22)
**Inputs (exact names):**
- **(E)** `GlobalTheory.T.exceptionalDirichletZero_unique_zeroFreeRegion`, which is `ExceptionalPair.main` (T-1, chapters 04/09). It says: ∃ a > 0 ∀ c₁ ∈ (0, a] ∃ c > 0 ∀ M ≥ 3 [NeZero M]:
  - exceptional pairs are unique;
  - every exceptional (χ, β) has χ ≠ 1, 7/8 ≤ β, L(χ, β) = 0, `ord χ β = 1` and c/(M² log M) ≤ 1 − β;
  - every zero ρ with Re ρ < 1 is either real and exceptional, or satisfies Re ρ ≤ 1 − c/log(M(|Im ρ| + 2)).
- **(Ψ)** `GlobalTheory.T.chebyshevPsiProgression_relative_error`, which is `Lin.PsiRel.psiAP_relative` (T-2). It says: ∃ a′ > 0 ∀ c₁ ∈ (0, a′] ∃ c₂, c₃, C > 0 ∀ M [NeZero M] ∀ b θ β u with 3 ≤ M, b coprime to M, `ExcData c₁ M b θ β` and M^{c₂} ≤ u:
  |φ(M)·psiAP M b u − mainPsi θ β u| ≤ C·E_{c₃}(u)·mainPsi θ β u.
  (Signature printed by Lean in the run-10 companion log, §5.2.)
- **(T3)** `GlobalTheory.T.primeCount_relative_error_of_psi_relative_error`, which is `Lin.pi_rel_of_psi_rel` (§3).
- `GlobalTheory.Lin.sign_of_sq_eq_one` (l.11): if χ² = 1, b is coprime to M and χ(b) = θ ∈ ℤ, then θ = ±1. *Proof:* b is a unit mod M, so χ(b)² = χ²(b) = 1. Hence θ² = 1, so (θ − 1)(θ + 1) = 0.

**Proof.**
1. Put c₁ := min(1/8, min(a, a′)). Then 0 < c₁ ≤ 1/8, c₁ ≤ a and c₁ ≤ a′. Both (E) and (Ψ) are instantiated at this **same** c₁. This matters because `IsExc`/`ExcData` depend on c₁.
2. From (E) obtain c. From (Ψ) obtain (c₂, c₃, C). Feed (c₂, c₃, C, c_S := c) to (T3) to obtain (c₂′, c₃′, C′). Witness `PrimesRel` with (c₁, c₂′, c₃′, C′, c).
3. Fix M ≥ 3. Clauses 1 and 2 of `PrimesRel` are the first clause of (E) and the last component of its second clause. The zero-free dichotomy of (E) is discarded here (`-` pattern); it is used inside T-2, not here.
4. For clause 3, fix b coprime to M, θ, β with `ExcData`, and X ≥ M^{c₂′}. Apply (T3) with B := M, φ := φ(M) and P := (· ≡ b mod M). Its side conditions are discharged as follows:
   - 3 ≤ B;
   - 1 ≤ φ(M), by `Nat.totient_pos` since M > 0;
   - φ(M) ≤ M, by `Nat.totient_le`;
   - the θ-dichotomy:
     - In the first `ExcData` branch, θ = 0.
     - In the second branch there is χ with `IsExc c₁ χ β` and χ(b) = θ. Then θ = ±1 by the sign lemma, since `IsExc` gives χ² = 1. Also 7/8 ≤ β by (E), and c/M³ ≤ c/(M² log M) ≤ 1 − β, because 0 < log M ≤ M − 1 ≤ M (`Real.log_le_sub_one_of_pos`).
   - The ψ-hypothesis of (T3) is (Ψ) at (M, b, θ, β), after unfolding `psiAP` (`convert`).
   The conclusion of (T3) is then literally clause 3. ∎

**What is lost, and why it is harmless:** (E) gives the gap c/(M² log M). Only the weaker c/M³ is passed on, because T-3 needs only *some* polynomial lower bound on 1 − β (it enters the threshold exponent 64/c in §3). The exported clause 2 still carries the stronger c/(M² log M) form.

## 3. T-3: `GlobalTheory.Lin.pi_rel_of_psi_rel` (PrimeCountRelativeErrorOfPsiRelativeError.lean:309)
**Statement (every binder kept).** For all c₂, c₃, C, c_S > 0, there exist c₂′, c₃′, C′ > 0 such that the following holds. For all real B, φ, β, every θ ∈ ℤ and every predicate P on ℕ, assume:
- 3 ≤ B;
- 1 ≤ φ ≤ B;
- **either** θ = 0, **or** (θ = ±1, 7/8 ≤ β and c_S/B³ ≤ 1 − β);
- (Hψ) for all u ≥ B^{c₂}, |φ·ψ_P(u) − (u − θ u^β/β)| ≤ C·E_{c₃}(u)·(u − θ u^β/β).

Then, for every X ≥ B^{c₂′}, |φ·π_P(X) − Emain θ β X| ≤ C′·E_{c₃′}(X)·Emain θ β X.

**Explicit constants (from the proof term, l.311–317):**
- c := min(c_S, 1) and d := min(c₃/2, 1/16);
- c₂′ = 16(c₂ + 4 + 64/c), c₃′ = d and C′ = 3C + 4.

P is an *arbitrary* predicate (no periodicity or residue structure is used). φ is any real in [1, B]. Nothing about characters enters T-3. It is pure real analysis on prime sums.

### 3.1 Shared mechanism (derived once): relative error passes through Abel summation with a positive kernel
Let w(t) = 1/(t log² t) > 0 on (1, ∞), and take 1 < Y ≤ X.
- **(A) `abel` (l.95).** π_P(X) − π_P(Y) = ϑ_P(X)/log X − ϑ_P(Y)/log Y + ∫_Y^X ϑ_P(t) w(t) dt. This is Mathlib's `sum_mul_eq_sub_sub_integral_mul` with f = 1/log, f′ = −w, using π_P = Σ wt·(1/log) (`cnt_eq`, l.84).
- **(A′) `integral_main` (l.73), using `hasDerivAt_diff` (l.44).** For β > 0, ∫_Y^X mainPsi(t) w(t) dt = [Emain − mainPsi/log]_Y^X. *Check:*
  - Emain′(u) = 1/log u − θ·βu^{β−1}/log(u^β) = (1 − θu^{β−1})/log u. This uses log(u^β) = β log u for u > 0, and needs u^β > 1, which holds because β > 0 and u > 1.
  - (mainPsi/log)′ = (1 − θu^{β−1})/log u − mainPsi/(u log² u).
  - So the difference is exactly mainPsi·w.
  So the main term obeys the *same* partial-summation identity as π_P. This is why the main term is Li − θ Li(·^β).
- **(C) `core` (l.116).** Assume |φϑ_P(u) − mainPsi(u)| ≤ ρ·mainPsi(u) for all u ∈ [Y, X]. Subtract (A′) from φ·(A). The boundary terms contribute at most ρ·mainPsi(X)/log X and ρ·mainPsi(Y)/log Y. Since w ≥ 0, the integral contributes at most ρ∫ mainPsi·w = ρ([Emain − mainPsi/log]_Y^X). Adding these up, the mainPsi(X)/log X terms cancel exactly, leaving
  |φ(π_P(X) − π_P(Y)) − (Emain X − Emain Y)| ≤ ρ·(Emain X − Emain Y + 2 mainPsi(Y)/log Y).
  No sign of mainPsi is assumed beyond what the hypothesis forces.

### 3.2 Elementary inputs
- **`psi_sub_wt` (l.147).** |ψ_P(u) − ϑ_P(u)| ≤ 2√u log u for u ≥ 1. The termwise difference is nonnegative and supported on prime powers p^k with k ≥ 2, so it is at most ψ(u) − ϑ(u). Then apply Mathlib `Chebyshev.psi_sub_theta_le`.
- **`main_bounds` (l.158).** Assume θ ∈ {0, ±1}, 7/8 ≤ β, 0 < δ ≤ 1 − β, u ≥ 1 and **log u ≥ 4**. Then δu ≤ mainPsi(u) ≤ 3u.
  - First, u^β ≤ u and u^β/β ≤ 2u.
  - θ = 0: mainPsi = u.
  - θ = −1: mainPsi = u + u^β/β ∈ [u, 3u].
  - θ = 1, the Siegel-zero subtraction:
    - u = u^β e^{(1−β) log u} ≥ u^β(1 + 4(1 − β)), using e^x ≥ 1 + x and log u ≥ 4.
    - (5 − 4β)β² ≥ 1 on [7/8, 1]: it equals 1 at β = 1 and is decreasing there, since its derivative is 2β(5 − 6β) < 0 for β > 5/6.
    - Together these give u^β ≤ β²u, so mainPsi ≥ (1 − β)u ≥ δu.
  - The hypothesis log u ≥ 4 is necessary. The companion §5 shows mainPsi 1 (7/8) 1 = 1 − 8/7 < 0, and a `fail_if_success` test shows that the lemma cannot be applied without it.
- **`li_bounds` (l.32), `abs_emain_le` (l.193), `cnt_bounds` (l.208).**
  - 0 ≤ Li x ≤ (3/2)x for x ≥ 2, since log 2 > 2/3 (`Real.log_two_gt_d9`).
  - Hence |Emain θ β u| ≤ 3u for u ≥ 4, 7/8 ≤ β ≤ 1 and θ ∈ {0, ±1}; this uses u^β ≥ √u ≥ 2.
  - 0 ≤ π_P(u) ≤ u.

### 3.3 One step on [s⁸, s¹⁶]: `step` (l.215)
**Hypotheses:** θ ∈ {0, ±1}, 7/8 ≤ β, 0 < δ ≤ 1 − β, B ≥ 3, 0 ≤ φ ≤ B, ρ ≥ 0, 64B ≤ δs, and the ψ-relative bound with ratio ρ on [s⁸, s¹⁶].

**Conclusion:** Emain(s¹⁶) ≥ 0, and |φπ_P(s¹⁶) − Emain(s¹⁶)| ≤ (3ρ + 4/s)·Emain(s¹⁶).
1. s > 0, s ≥ 64B ≥ 192 and log s ≥ 1, so log(s⁸) ≥ 4. Then `main_bounds` gives δu ≤ mainPsi(u) ≤ 3u on [s⁸, s¹⁶].
2. *ψ → ϑ.* Write u = r⁴ with r ≥ s².
   - 2√u log u ≤ 8r³, since log u = 4 log r ≤ 4r.
   - φ·8r³ ≤ 8Br³ ≤ (1/s)·δu ≤ (1/s)·mainPsi(u), because δr ≥ δs² ≥ 64Bs ≥ 8Bs.
   - So the ϑ-bound holds with ratio ρ + 1/s.
3. Apply `core` with Y = s⁸, X = s¹⁶ and ratio ρ + 1/s.
4. *Size bookkeeping.*
   - |Emain(s⁸)| ≤ 3s⁸.
   - mainPsi(s⁸)/log(s⁸) ≤ s⁸.
   - mainPsi(s¹⁶)/log(s¹⁶) ≥ δs¹⁶/(16 log s) ≥ 8s¹⁴, using log s ≤ s and δs ≥ 128.
   - Since ∫_{s⁸}^{s¹⁶} mainPsi·w ≥ 0, (A′) gives Emain(s¹⁶) ≥ 8s¹⁴ − 4s⁸ ≥ 4s¹⁰ ≥ 0.
   - Hence Emain X − Emain Y + 2 mainPsi(Y)/log Y ≤ 3 Emain X.
   - Also φπ_P(s⁸) + |Emain(s⁸)| ≤ (B + 3)s⁸ ≤ (1/s)·Emain(s¹⁶), since s ≥ B + 3 and s¹⁰ ≤ Emain/4.
5. Triangle inequality: |φπ_P(X) − Emain X| ≤ 3(ρ + 1/s)Emain X + (1/s)Emain X = (3ρ + 4/s)Emain X. ∎

### 3.4 Proof of T-3 from `step`
Fix the data and X ≥ B^{c₂′}.
1. Write X = s¹⁶ with s = X^{1/16} > 0. Then s ≥ B^{c₂+4+64/c}, so s ≥ 1 and s ≥ B^{c₂}. Every u ∈ [s⁸, s¹⁶] satisfies u ≥ B^{c₂}, so (Hψ) applies there.
2. *Threshold.* Put δ := c/B³. Then B^{64/c} = e^{(64/c) log B} ≥ 1 + (64/c) log B ≥ 64/c, using log B ≥ 1 because B ≥ 3 > e. So s ≥ B⁴·64/c, i.e. 64B ≤ δs.
3. *Uniform error.* Put e := E_d(s¹⁶). For u ∈ [s⁸, s¹⁶] we have d·log(s¹⁶) = 16d log s ≤ 8c₃ log s ≤ c₃ log u, because d ≤ c₃/2 and log u ≥ 8 log s. So E_{c₃}(u) ≤ e. Also 1/s ≤ e: since d ≤ 1/16 and log B ≥ 1, the first exponential is ≥ e^{−log s}.
4. *Nonnegativity of the main term comes from (Hψ) itself.* |·| ≤ C E mainPsi with C E > 0 forces mainPsi(u) ≥ 0. So C E_{c₃}(u) mainPsi(u) ≤ C e mainPsi(u).
5. *Case θ = ±1.* δ = c/B³ ≤ c_S/B³ ≤ 1 − β. Apply `step` with ρ = Ce. This gives the bound (3Ce + 4/s)Emain ≤ (3C + 4)·e·Emain = C′·E_{c₃′}(X)·Emain.
6. *Case θ = 0.* Here β is arbitrary, possibly ≤ 0. The proof runs `step` with the dummy β′ = 7/8. This is legitimate because mainPsi 0 β′ u = u = mainPsi 0 β u and Emain 0 β′ X = Li X = Emain 0 β X. The condition δ ≤ 1/8 holds since c ≤ 1 and B³ ≥ 27. The result is converted back by `simp`. ∎

## 4. Remaining dependencies (exact names)
- **Not written up in prose yet (T-2):** `GlobalTheory.Lin.PsiRel.psiAP_relative` (ChebyshevPsiProgressionRelativeError.lean:294).
  - Statement inputs: `GlobalTheory.T.exceptionalDirichletZero_unique_zeroFreeRegion`, `GlobalTheory.T.one_sub_re_ge_of_exceptional_zero_repulsion`, `GlobalTheory.T.explicit_formula_dirichlet_zeros_right_half` and `GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le`.
  - Local lemmas: `orth` (l.12), `zsum` (l.32), `combine` (l.51), `struct` (l.83), `mainLower` (l.135), `realEnd` (l.163) and `etaChoice` (l.256), all in `GlobalTheory.Lin.PsiRel`.
  - It is compiled, and its axioms are standard (§5).
- **Already written up:** `GlobalTheory.ExceptionalPair.main` (T-1; chapters 04/09).
- **Mathlib (compiled into the oleans used):** `Chebyshev.psi_sub_theta_le`, `sum_mul_eq_sub_sub_integral_mul`, `integrableOn_mul_sum_Icc`, `intervalIntegral.integral_eq_sub_of_hasDerivAt`, `intervalIntegral.integral_hasDerivAt_right`, `Real.add_one_le_exp`, `Real.log_le_sub_one_of_pos`, `Real.log_two_gt_d9`, `Real.exp_one_lt_d9`, `Nat.totient_pos`, `Nat.totient_le`, `ZMod.isUnit_iff_coprime` and `MulChar.pow_apply'`.
- **Downstream consumer (unchanged):** `GlobalTheory.EX.smallPrimeOne_of_primesRel` (D-3).

## 5. Validation actually performed (2026-12-01, GMT; full logs in VALIDATION_LOG.txt)
1. **Source pin.**
   - The local source tree `/workspace/rh_orig/src` is from `homeowmorphism/riemann-hypothesis-original` at 4e8bb36. Its overall `src` tree differs from upstream's.
   - So `git hash-object` was compared, for **every one of the 486 modules** in the joint import closure of the roots used, against `git ls-tree -r 40e56ba src` of upstream `leanprover-community/riemann-hypothesis`.
   - Result: 486/486 MATCH, 0 mismatches (`closure_blob_check.tsv`).
2. **Compiled closure.**
   - The 486 modules were compiled from that source with core `lean` v4.33.1, using upstream leanOptions. The dependency oleans were the read-only `/workspace/rh_green_lean/.lake/packages`.
   - This was done by an earlier, uncommitted Grok run-10 job: `build_closure_incremental.py`, finishing 2026-11-25 09:41 GMT with `closure=486 built=486 reused=0 failed=0`. The log is copied as `10_build_run.log`, and the outputs are in `/workspace/nfe_lean_out` on the box.
   - Today nothing was rebuilt. The oleans were reused read-only.
3. **Run-10 companion** (`RH_Run10Companion.lean`, run today):
   - exit 0;
   - `#check` printed the full signatures of `primesRel_holds`, `PsiRel.psiAP_relative` and `ZeroFreeComplex.neg_re_logDeriv_le`;
   - `#print axioms` gave `[propext, Classical.choice, Quot.sound]` for `primesRel_holds`, `T.primesInProgressions_relativeError`, `PsiRel.psiAP_relative`, `T.chebyshevPsiProgression_relative_error`, `ZeroFreeComplex.LFunction_conj_eq_zero` and `ZeroFreeComplex.neg_re_logDeriv_le`.
4. **This chapter's companion** (`RH_Run11PsiToPiCompanion.lean`):
   - exit 0, no errors and no warnings;
   - every displayed statement is the verbatim upstream statement, closed by the upstream constant;
   - the negative control `fail_if_success` succeeded, and the `mainPsi 1 (7/8) 1 < 0` counterexample was proved by `norm_num`;
   - `#print axioms` gave `[propext, Classical.choice, Quot.sound]` for `primesRel_holds`, `sign_of_sq_eq_one`, `pi_rel_of_psi_rel`, `T.primeCount_relative_error_of_psi_relative_error`, `T.exceptionalDirichletZero_unique_zeroFreeRegion`, `PsiToPi.step`, `PsiToPi.core`, `PsiToPi.abel`, `PsiToPi.main_bounds` and `PsiToPi.psi_sub_wt`.
5. **Mutation test.** In `step`, the conclusion (3ρ + 4/s) was replaced by (3ρ). The companion then fails with a type mismatch (exit 1). This shows the companion's statements are checked against the upstream types, not accepted vacuously.

**Limits:**
- This is a core-`lean` check against separately compiled oleans, not `lake build` of the upstream project. Upstream options were passed by `-D` flags.
- Constant-level `#print axioms` covers the transitive closure of each named constant only. It is not a whole-project audit of `riemannHypothesis`, whose closure (~13,000+ modules) was not built.
- The human proofs in §2–§3 are SOURCE-MATCHED readings of the Lean terms, and they are ELABORATED via the companion. They are not separately machine-checked paraphrases.

## RESUME HERE
Write up `GlobalTheory.Lin.PsiRel.psiAP_relative` (ChebyshevPsiProgressionRelativeError.lean:294) and its seven local lemmas. Start with `etaChoice` (l.256) and `realEnd` (l.163), which fix the constants, then `struct`/`combine` (the explicit-formula decomposition with orthogonality `orth`). Use a companion against `/workspace/nfe_lean_out`: it is already compiled, so no build is needed. Point `LEAN_PATH` as in `lean_path.txt`.

## HANDOFF TO
- **lean_validation / audit:** the first executed `#print axioms` for `primesRel_holds` is in §5 (standard axioms only). TIER_C.md's "no output obtained" no longer applies to this constant.
- **integration/editor:** T-3 and the D-3 supplier are now explained. Only T-2 remains on the `primesRel` branch.
