import URTActualPrimeGauge
import URTActualQMargin
import Lean

/-!
RUN130 integration, 2026-11-29. PREPARED; NOT KERNEL REPLAYED.
Source compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude for upstream proof.

Mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
obligations 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a.
The five URT checkpoints and SWARM/AGENTS were consulted.
RUN128 actual pass 46221067371, status blob bd2666f4c765dc61d3d5a0eae578a4546f97dd9d.
RUN129 gauge 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c and math q margin
8920a05cf32a068522dac6d3990fa1dc9f0fd8d0 are prepared peers, not new passes.

Dynamic decision: reject original scalar tail cap B at level N (audit a55e1e28);
use enlarged x*B, already derived in human work 59fae0d3, not a new novelty claim.
At small S primes A=fa/p, L=loss(p), A<=L, 1<=L, m<=x, x>=1.
ceil(2mA)<=2mA+1<=(2m+1)L<=3xL=x*allowedLoss.
At level N outside S, rho+2<=m and a<=3xb by the native log-upper instance,
so J_N <= 3xmfb <= x*allowedLoss(N). Else both vanish.
Order S first; no extra disjointness premise.
Multiply each bound by nonnegative log p, then invoke sum_allowedLoss_mul_log_le.
Use the exact SAME q valuation witness from ShortAndEnough and the peer margin,
not an independent rational normalization. The new contribution is the actual
source-level adapter eliminating the budget and margin inputs to RUN129.

Actual executed bounded JS integer check: 570214 cases, 285094 small,
142560 level, 142560 other, 142547 overlapping flags; no violations.
Not a native evaluation or Lean verification. Reproduction:
for x=8..24, rho>=0 with m=2rho+2<=x, b=1..4,f=1..3,
a in {xb,2xb,3xb}, p in {2,3,5,7,11}, l=1..3, short,S,N in {0,1}:
Lnum=f*l*l*a*(short?m:1); skip S && Lnum<p;
J=S?floor((2*m*f*a+p-1)/p):N?(rho+2)*f*a:0;
Knum=S?3*Lnum:N?4*m*f*b*p:0;
assert J*p<=x*Knum.
Native source blobs:
LiveSum 3efab3907b063bb2c59d182df981ad62862f8a1b;
SizeEstimates 0b666c5f3cead375b65b97c6af8a25675486b473;
LocalStatement 9d5bd0d698b0db2850cbd306d8d400d7e99a3547;
AdmissibleData 04208a5044bb7cf6464ef142a14d939148bed834;
Magnitudes 306fe7e22378322422d11b1f8415fcdac75ffd6e;
ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a.

Retain all original graphs and verified baseline run 46167991747.
The independent human proof is incomplete. No terminal dependency deletion
claimed. Linear traversal does not establish linear general proof discovery.
RESUME HERE: replay RUN129 + q margin + this module in the shared RUN128
environment; inspect actual diagnostics before joining the SAME selected
nested family with k*x<=d. Marked prefix remains; no silent premise change.
-/

set_option autoImplicit true
set_option debug.skipKernelTC false
open Finset Real

lemma Data.urt_prime_J_le_x_allowedLoss {P} (D : Data P) (p : ℕ) :
    (D.urt_prime_J p : ℝ) ≤ D.x * D.allowedLoss p := by
  classical
  have hx : (1 : ℝ) ≤ D.x := D.le_of_hasLogBound
  have hm : (D.m : ℝ) ≤ D.x := D.le_of_hasLogBound
  have hm1 : (1 : ℝ) ≤ D.m := D.le_of_hasLogBound
  by_cases hs : p ∈ D.nonsplitPrimes
  · have hsmall : (p : ℝ) < D.x₁ ∧ p.Prime ∧ chiK P.d p ≠ 1 := by
      simpa [Data.nonsplitPrimes, Nat.lt_ceil] using hs
    letI : Fact p.Prime := ⟨hsmall.2.1⟩
    have := D.hasLogUpper_of_le_of_nonneg hsmall.1.le
    have hL : (1 : ℝ) ≤ D.loss p :=
      (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p)
    let A : ℝ := (D.f : ℝ) * D.a / p
    have hA : 0 ≤ A := by dsimp [A]; positivity
    have hl : (1 : ℝ) ≤ D.logB := D.le_of_hasLogBound
    have hl2 : 1 ≤ D.logB ^ 2 := by nlinarith
    have hfct : 1 ≤ (if D.IsShortPrime p then (D.m : ℝ) else 1) := by
      split_ifs <;> linarith
    have hAL : A ≤ D.loss p := by
      calc
        A = A * 1 * 1 := by ring
        _ ≤ A * D.logB ^ 2 * (if D.IsShortPrime p then (D.m : ℝ) else 1) := by
          gcongr
        _ = D.loss p := by simp [A, Data.loss] <;> ring
    have hceil : (D.jetCeil p : ℝ) < 2 * (D.m : ℝ) * A + 1 := by
      unfold Data.jetCeil
      have hc := Nat.ceil_lt_add_one
        (show 0 ≤ (D.m * (2 * D.f * D.a / p) : ℝ) by positivity)
      convert hc using 1 <;> dsimp [A] <;> ring
    have hj : (D.jetCeil p : ℝ) ≤ D.x * (3 * D.loss p) := by
      calc
        _ ≤ 2 * (D.m : ℝ) * A + 1 := hceil.le
        _ ≤ 2 * (D.m : ℝ) * D.loss p + D.loss p := by gcongr
        _ = (2 * (D.m : ℝ) + 1) * D.loss p := by ring
        _ ≤ (3 * D.x) * D.loss p :=
          mul_le_mul_of_nonneg_right (by linarith) (by linarith)
        _ = D.x * (3 * D.loss p) := by ring
    simpa [Data.urt_prime_J, Data.allowedLoss, hs] using hj
  · by_cases hn : p = D.N
    · have hmr : (D.m : ℝ) = 2 * ((D.ϱ : ℝ) + 1) := by
        exact_mod_cast D.m_eq_two_mul_varrho_add_two
      have hr : (D.ϱ : ℝ) + 2 ≤ D.m := by
        linarith [show (0 : ℝ) ≤ D.ϱ by positivity]
      have ha0 : |(D.a : ℝ)| ≤ exp (D.logB + D.logX + 1) :=
        (inferInstance : D.HasLogUpper (D.a : ℝ) (D.logB + D.logX + 1)).out
      have he : exp (1 : ℝ) ≤ 3 := by
        have h := Real.exp_one_lt_d9
        norm_num at h ⊢
        linarith
      have ha : (D.a : ℝ) ≤ 3 * (D.x * D.b) := by
        calc
          _ ≤ |(D.a : ℝ)| := le_abs_self _
          _ ≤ exp (D.logB + D.logX + 1) := ha0
          _ = (D.x * D.b) * exp 1 := by simp [Real.exp_add, Data.x, Data.b] <;> ring
          _ ≤ 3 * (D.x * D.b) := by
            nlinarith [mul_le_mul_of_nonneg_left he (show 0 ≤ D.x * D.b by positivity)]
      have hj : ((D.ϱ : ℝ) + 2) * D.f * D.a ≤
          D.x * (4 * D.m * D.f * D.b) := by
        calc
          _ ≤ (D.m : ℝ) * D.f * (3 * (D.x * D.b)) := by gcongr
          _ = D.x * (3 * D.m * D.f * D.b) := by ring
          _ ≤ D.x * (4 * D.m * D.f * D.b) := by gcongr <;> norm_num
      simp only [Data.urt_prime_J, Data.allowedLoss, if_neg hs, if_pos hn]
      simpa using hj
    · simp [Data.urt_prime_J, Data.allowedLoss, hs, hn]

lemma Data.urt_prime_J_weighted_budget {P} (D : Data P) (U : Finset ℕ) :
    ∑ p ∈ U, (D.urt_prime_J p : ℝ) * log p ≤ D.x * D.budget := by
  calc
    _ ≤ ∑ p ∈ U, (D.x * D.allowedLoss p) * log p :=
      sum_le_sum fun p _ => mul_le_mul_of_nonneg_right
        (D.urt_prime_J_le_x_allowedLoss p) (Real.log_natCast_nonneg p)
    _ = D.x * ∑ p ∈ U, D.allowedLoss p * log p := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro p _
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (D.sum_allowedLoss_mul_log_le U) (by positivity)

lemma Data.urt_integral_selected_tail_budget {P} {D : Data P} {k : ℕ}
    (q : ℚ) (s : Fin k → D.G) (φ : Fin k → D.ramifiedColumns) {z : Fin k → D.rows}
    (hφ : ∀ i, φ i ∈ D.integralRamified)
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    (v : ∀ p [Fact p.Prime], ‖(q : ℂ_[p])‖ =
      ‖(p : ℂ_[p])‖ ^ (⌊D.allowedLoss p -
        (if p ∈ D.nonsplitPrimes then D.gain p else 0)⌋ : ℤ)) :
    D.IndexLe z (k * (D.x * D.budget)) := by
  let e : ℕ → ℤ := fun p => ⌊D.allowedLoss p -
    (if p ∈ D.nonsplitPrimes then D.gain p else 0)⌋
  have hmargin : ∀ p [Fact p.Prime], D.urt_prime_C p ≤ (e p : ℝ) := by
    intro p _
    simpa [e, Data.urt_prime_C] using D.audit_actual_prime_margin_from_source p
  exact D.urt_integral_selected_tail q e s φ hφ hz
    (D.urt_prime_J_weighted_budget) v hmargin

#print axioms Data.urt_prime_J_le_x_allowedLoss
#print axioms Data.urt_prime_J_weighted_budget
#print axioms Data.urt_integral_selected_tail_budget

open Lean in
run_cmd logInfo "RUN132_TAIL_SOURCE_LOADED"
