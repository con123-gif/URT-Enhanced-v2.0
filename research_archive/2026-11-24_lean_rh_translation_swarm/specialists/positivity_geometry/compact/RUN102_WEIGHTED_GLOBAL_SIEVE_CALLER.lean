import New.Filling.GlobalSieve
import ConvexSieve

/-!
# RUN102 — actual weighted GlobalSieve caller, common normalized system
28 November 2026. SOURCE-MATCHED human proof; PREPARED Lean candidate,
not compiled. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7 /
1c4608f2190154fd4bc4b38fc77db10ec5e60e64 /
579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS/continuity/swarm/expansion, prior RUN100/101, peer Landau
RUN102 exact-coefficient transport (separate path), and integration
exact-prefix/averaged-cutoff notes. No rederivation of packet constants.

Source: New/Filling/GlobalSieve.lean, blob
0ad01a3eec4c5dcd2a51bb1d9773f7834970e372, sieve 172–179;
EichlerFlag.lean 3da2606a049a092719b779802cb8ead3af7141ce, fields 81–91.
Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, 133–181:
head scales, subgroup-specific normalization, top cutoff and Gram.
ConvexSieve is the module name of the unchanged generated RUN100 file,
blob of archived original 2e7d8b0c0cc25ae3308674176544d8bebb418d8f;
the candidate below depends on its convexSystem, not a custom axiom.
Mathlib Analysis/Complex/Basic.lean at pinned ref supplies reCLM.

## Mathematical caller proof (one exact sieve invocation)

For fixed T, A, U, F and all the original admissibility conditions,
let Q(J) be EXACTLY the real-part triple sum in Filling.sieve.
For nonnegative weights c_j, P=sum c_j>0, normalize w_j=c_j/P.
All real local Bessel factors, padded head coordinates, top labels,
finite place character, Lambda and beta are common. Only J_j and e_j
vary. Multiplication by each fixed complex Bessel factor commutes
with REAL scalar multiplication. Finite Fubini and real-part linearity
give Q(sum w_j J_j)=sum w_j Q(J_j).
Apply Filling.sieve to convexSystem once, and multiply the result by P.
Writing V0=the exact product over i of volO/prod_v frameScaleSq^2,
B0=prod_v ((1+b^-10)/deg_v), E0=besselDegree^-1/b^(6kf+10), obtain

  sum_j c_j Q(J_j) <= V0 * (B0 * sum_j c_j e_j + E0 * P).

No division by the sieve energy, no positivity of individual Q(J_j)
needed for this step (needed for the earlier top-label padding).
The c_j=0 total case follows by nonnegativity of c_j, so every c_j=0.
The actual prefix family always has P>=1 from the empty prefix.
With e_j=(1+b^-6)h^depth(j) and h=b^-6k, the term sum c_j e_j
is (1+b^-6)A_discounted, and E0 P is the frequency error already
controlled by h^f P<=A_discounted in RUN101. This is precisely the
missing normalized weighted GlobalSieve interface, not a new estimate.
Averaging raw amplitudes or mass denominators is invalid.

For the ten-page exposition alone the displayed bound also follows
by multiplying and adding the original per-system sieve inequalities.
Thus convex closure is not a necessary mathematical premise of the
weighted bound: it is a sufficient alternative for a single invocation.
It does NOT remove any local analytic supplier or prove a complexity
speedup; keep the simpler direct-sum fallback in the human proof.
The actual common head and top-kernel construction and ENNReal passage
from Moments still have to be replayed at their caller. RUN101 supplies
the subsequent scalar calibration; do not duplicate it.

Actual verification: inspected pinned source statements and actual
Moments caller and reCLM API. Registry contains RUN100 job; its state
status.json, outputs/convex_receipt.json and convex_compile.log all
returned 404 this run. This is no verdict. Local command -v lean/lake
returned no paths. No native rh_scan/prune/reduce/auto/frontier,
compiler, axiom or new graph pass. Preserve the original source graph
and RUN95/other accepted receipts; this candidate adds one convex
supplier and the original sieve, without any claimed global deletion.
No duplicate cold job, protected workflow edit or schedule change.

RESUME HERE: read actual RUN100 receipt; repair first diagnostic if
rejected. If accepted, in the same authenticated compact workspace
compile generated ConvexSieve.lean to ConvexSieve.olean (with -o) and
this RUN102 module, using the actual GlobalSieve.olean; require exit
zero, no compiler errors, all requested axioms and a negative control
for an omitted P frequency factor. Audit the caller's direct and
constructor-inclusive transitive graph before transporting it to
Moments. Do not claim this certificate is checked until receipt.
HANDOFF integration / Landau / audit. RH OPEN.
-/

noncomputable section
open NumberField ENNReal Finset Fintype MeasureTheory Measure Real
  AddSubgroup Matrix ComplexOrder SemilocalField Complex
open scoped BigOperators
set_option debug.skipKernelTC false
set_option Elab.async false

namespace PositivityWeightedSieve

theorem mix_sum_comm {I X : Type} [Fintype I]
    (A : Finset X) (w : I → ℝ) (F : I → X → ℂ) :
    (∑ x ∈ A, ∑ j, w j • F j x) =
      ∑ j, w j • (∑ x ∈ A, F j x) := by
  classical
  rw [Finset.sum_comm]
  simp only [Finset.smul_sum]

theorem weighted_eval {I X Y : Type} [Fintype I] [Fintype Y]
    (A : Finset X) (w : I → ℝ) (G : X → Y → Y → ℂ)
    (F : I → X → Y → Y → ℂ) :
    (∑ t ∈ A, ∑ p, ∑ q, G t p q * (∑ j, w j • F j t p q)).re =
      ∑ j, w j * (∑ t ∈ A, ∑ p, ∑ q, G t p q * F j t p q).re := by
  classical
  have h :
      (∑ t ∈ A, ∑ p, ∑ q, G t p q * (∑ j, w j • F j t p q)) =
        ∑ j, w j • (∑ t ∈ A, ∑ p, ∑ q, G t p q * F j t p q) := by
    simp_rw [Finset.mul_sum, mul_smul_comm, mix_sum_comm]
  rw [h]
  change Complex.reCLM (∑ j, w j • _) = ∑ j, w j * Complex.reCLM _
  simp only [map_sum, map_smul, smul_eq_mul]

open Filling

variable {E} [Field E] [CMType E] {𝔰}
  (S : Filling E 𝔰) (T : Finset (FinPlace E))
  [S.IsAdmissible] [WeilData E] [T.StarStable]
  {A : Finset Eˣ}
  (hA : ∀ t ∈ A, ↑t ∈ ratIntegralOff T ∧ ↑t⁻¹ ∈ ratIntegralOff T)
  (hg : (↑S.g)⁻¹ ∈ ratIntegralOff T)

theorem weighted_global {I : Type} [Fintype I]
    (J : I → ℕ → (ℕ → (LocProd T)ˣ) → (ℕ → (LocProd T)ˣ) → ℂ)
    (e c : I → ℝ) (hc : ∀ j, 0 ≤ c j)
    (hP : 0 < ∑ j, c j)
    (K : ∀ j, SieveSystem unitOrOne (ratToPlaces T S.g⁻¹ * ·⁻¹.1)
      𝔰.ϱ (J j) (S.charOnPlaces T) (e j)
      (finHeadWeight (𝔰.n ^ 6)) (S.frequencyGain T))
    {U : Finset Eˣ} (hU : U ⊆ A) :
    let x v (p : Fin 𝔰.ϱ → A) t i :=
      unitOrOne (S.frameScaleSq v i * Φ v (padTuple (p · |>.1) t i).1)
    let y p t := Units.map (ratToPlaces T) ∘ padTuple (p · |>.1) t
    (∑ j, c j * (∑ t ∈ U, ∑ p, ∑ q,
      (∏ v, (S.besselSys v).bandLimit 𝔰.n (x v p t) (x v q t)) *
      J j 𝔰.n (y p t) (y q t)).re) ≤
      (∏ i ∈ range 𝔰.n, volÔ E / ∏ v, S.frameScaleSq v i ^ 2) *
      ((∏ v, (1 + S.b⁻¹ ^ 10) / (S.besselSys v).deg) *
        (∑ j, c j * e j) +
        (S.besselDegree⁻¹ / S.b ^ (6 * 𝔰.k * numInfPlaces E + 10)) *
        (∑ j, c j)) := by
  classical
  dsimp only
  let P := ∑ j, c j
  have hP' : 0 < P := hP
  let w : I → ℝ := fun j ↦ c j / P
  have hw : ∀ j, 0 ≤ w j := fun j ↦ div_nonneg (hc j) hP'.le
  have hs : ∑ j, w j = 1 := by
    change (∑ j, c j / P) = 1
    rw [← Finset.sum_div]
    exact div_self hP'.ne'
  have hK := PositivityConvexSieve.convexSystem J e K w hw hs
  have h := S.sieve T hA hg hK hU
  dsimp only at h
  rw [weighted_eval] at h
  have scale (z : I → ℝ) : (∑ j, w j * z j) = (∑ j, c j * z j) / P := by
    rw [Finset.sum_div]
    apply Finset.sum_congr rfl
    intro j _
    dsimp [w]
    ring
  rw [scale, scale] at h
  have h' := mul_le_mul_of_nonneg_right h hP'.le
  rw [div_mul_cancel₀ _ hP'.ne'] at h'
  refine h'.trans_eq ?_
  change _ = _
  field_simp [hP'.ne'] <;> ring

#print axioms mix_sum_comm
#print axioms weighted_eval
#print axioms weighted_global

end PositivityWeightedSieve
