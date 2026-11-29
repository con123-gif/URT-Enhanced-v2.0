import URTOneLevelBesselTrace
import Lean

/- RUN121, 29 November 2026. Repair of actual RUN120 native failure
run 46215981698; log e7529dfbc5703dd7b0d2f70c4da1ca7dc05f5b83,
status 67eeee5a9c5b5dde0335e41bdda0ec65cb9a4604.
The original stage pointwise compiled and central-mean theorem
reported only standard axioms. The conditional caller reported
sorryAx because decide got stuck on Classical.choice at line 141,
and norm_natCast was ambiguous at line 169. Do not accept that caller.
Replace decide by value-level contradiction: i<2 and (i+1)%2=i
has no natural-number solution; discharging it with omega does not
require a computational classical Decidable instance. Qualify
Complex.norm_natCast, since the factor is the natural column count
cast into C. Both fixes are proof-local, unchanged statements.
No new Lean replay yet. Original RUN119 file retained.
-/

/-!
RUN119 — finite central mean to the actual compact weighted trace.
29 November 2026. Native RUN118 receipt ACCEPTED for the pointwise
lemma. This new conditional caller is PREPARED, not compiled.
Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e, B section of
HUMAN_PROOF_COMPACT, SWARM, HANDOFF, EXPANSION, AGENTS and relevant
continuity rules, all five lightning checkpoints consulted.
Baseline 46167991747 pick/run/record successful; preserve both
accepted terminal baselines. Peer RUN119 math entries are scalar
budget work, not this interface.

Actual RUN118 evidence fetched on cathedral-research-state:
compute/rh-compact-urt-bessel-trace-20261129/status.json
blob d311d5bf41abb5dfd3a27632532685d2fb9ed2b4, returncode 0,
330.59 seconds, run 46207947833, 2026-11-29T00:51:58Z.
outputs/run92/URTOneLevelBesselTrace.log
blob 3bd6e5577a7e8c72a1ec5e02c4949f9ddffbad8f:
URT_ONE_LEVEL_TRACE_GUARDS_OK; propext, Classical.choice, Quot.sound.
Only warning unused simp argument hl.
six_root_comparison.json blob 564714f2a1042a27d8ac9f8dee8929290f527514:
all 11 checks true; masks amplitude=3, floor=1, old=1, new=2,
New.grh=0, riemannHypothesis=0.
union_summary.json blob fd7337dfcff49c9a0be3f4280ef1ee643e4bb86d:
98880 union declarations, 2953677 edges, zero missing;
88346 shared, 10531 old only, 3 new only; original 98877,
new 88349. Both audit JSONs reference closure/axiom agreement,
no missing, no sorryAx, no unsafe/partial, three standard axioms.
The statements DIFFER: 10531 is NOT a terminal deletion count.
Native pointwise theorem is accepted; no original trace replacement yet.

Dynamic resistance update: support replay no longer open. Candidate
route A: lift-independence and Haar mean — unnecessary for a fixed
section; avoid rebuilding measure. Candidate route B: direct finite
mean and squared norm, using the already checked support identity.
After finding native finMean_sum and centrality, merge every
conjugate into one weighted sum. The only remaining new quantitative
premise is the norm bound for this SAME finite phase. No need for
a class-function proof for a itself or a positive column dimension.
Candidate route C: discovered existing exposition in parallel NONCOMPACT
grh/src/New/Spanning/Unfolding/Moments.lean at SAME commit, blob
05ebe97ed1068478917a25ae4afd41be63b839a4 lines 1033–1074.
It already uses finite mean and Cauchy; its norm bound at 991–1022
still uses geometric massIntegral (890–961). Thus finite mean alone
is NOT new mathematics and importing that noncompact proof is NOT
a solution. Use it only as an independent structural cross-check.
Actual compact proof target remains New/Filling/Moments.lean
ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 38–100.
Compact Average.lean 9f97e3ea04853896efdd174de67f162094dab1c7:
finMean_const, finMean_sum, finMean_const_mul and IsClassFunction.
CentralProjections.lean 9cda6b0e580d6bf4581bb72fdea7d10c5d67693c:
IsCentralProj = idempotence plus class-function.
Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727:
GRes (91), reduction (115), columnDim, surjectivity (303).
GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610:
existence of local filling level (102–104).

Human proof: take the SAME section sigma with reduction(sigma(s)) =
mulSingle i s. Let a(s)=phase(F.g,toPlaces(sigma(s))) and A(s)=
finMean_k a(k*s*k^-1). The checked pointwise lemma gives T(s)=D_c a(s).
Changing the summation variable by conjugation and using x central
gives sum x_s a(s)=sum x_s A(s); interchange finite sums, with the
normalized mean of the constant equal to itself. The native
idempotence/character calculation yields sum |x_s|²=Re x(1).
Cauchy Schwarz yields |sum x_s A(s)|² <=
(sum |x_s|²)(sum |A(s)|²) <= b^-8/2 * 2 = (b^-4)^2.
Multiply by D_c>=0 and take real part; D_c=0 allowed.
No division by D_c, no Haar measure and no prior trace bound.
This proves precisely the original conclusion conditional on hNorm
and the actual level/section premises. Native existence of these
premises already in Moments 44–49. RUN115–116 proposed proof of hNorm
requires separate native split-character and quantitative counting
adapters. They are not discharged by this file.

Actual verification: inspected the above published native receipts,
matched all source paths and statement types, and checked the
noncompact proof's remaining geometric dependency. Local command -v
lean and lake returned empty; no new Lean execution or new finite
matrix test claimed. Do not rerun old regression just to count tests.
No graph cut or general O(N) proof-discovery claim.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Module Classical Complex EuclideanSpace Finset Fint Fintype
  InnerProductSpace Matrix MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling

/-- Normalized finite central mean: only the coefficient is central. -/
lemma urt_sum_mul_conj_mean {G : Type*} [Group G] [Fintype G]
    (c a : G → ℂ) (hc : IsClassFunction c) :
    (∑ s, c s * a s) = ∑ s, c s * finMean (fun k : G ↦ a (k * s * k⁻¹)) := by
  have h_conj (k : G) :
      (∑ s, c s * a (k * s * k⁻¹)) = ∑ s, c s * a s := by
    refine Fintype.sum_equiv (MulAut.conj k) _ _ fun s ↦ ?_
    rw [EquivLike.coe_coe, MulAut.conj_apply, hc]
  calc
    (∑ s, c s * a s) = finMean (fun _ : G ↦ ∑ s, c s * a s) :=
      (finMean_const _).symm
    _ = finMean (fun k : G ↦ ∑ s, c s * a (k * s * k⁻¹)) := by
      congr 1
      funext k
      exact (h_conj k).symm
    _ = ∑ s, finMean (fun k : G ↦ c s * a (k * s * k⁻¹)) := by
      rw [finMean_sum]
    _ = ∑ s, c s * finMean (fun k : G ↦ a (k * s * k⁻¹)) := by
      simp only [finMean_const_mul]

variable {E} [Field E] [CMType E] {𝔰} (S : Filling E 𝔰) [ok : S.IsAdmissible]

/-- Exact original weighted trace conclusion, with the one finite norm
supplier explicitly exposed. No claim that this extra supplier is
already proved in Lean. -/
lemma urt_re_trace_besselS_le_of_finite_norm [WeilData E]
    {T : Finset (FinPlace E)} [T.StarStable] [P : IntegralPlace (LocProd T)]
    {F} [hF : S.IsFillingLevel T F]
    [Fact (↑S.gIdele⁻¹ ∈ integralOff T)]
    {i : Fin 2}
    {x : MonoidAlgebra ℂ (∀ w : S.chosenPlaces i, GL 𝔰.BesselIndex (ResField w.1))}
    (hx : IsCentralProj x) (b : (x.coeff 1).re ≤ (S.b ^ 8)⁻¹ / 2)
    (σ : (∀ w : S.chosenPlaces i, GL 𝔰.BesselIndex (ResField w.1)) → S.latStabilizer)
    (hσ : ∀ s, S.reduction (σ s) = Pi.mulSingle i s)
    (hNorm : ∑ s, ‖finMean (fun k ↦ phase F.g
        (S.toPlaces T (σ (k * s * k⁻¹))))‖ ^ 2 ≤ (2 : ℝ)) :
    (∑ s, x.coeff s * ∑ y : _ × _, S.amplitudeSum (S.ratMiddle E).besselS y.1
    (Pi.mulSingle i s)⁻¹ y.1 (y.2, y.2) / S.unipCovolume).re ≤
    (S.b ^ 4)⁻¹ * S.columnDim := by
  let a := fun s ↦ phase F.g (S.toPlaces T (σ s))
  let A := fun s ↦ finMean (fun k ↦ a (k * s * k⁻¹))
  have hi : i + 1 ≠ i := by
    intro h
    have hlt := i.isLt
    have hv := congrArg Fin.val h
    change (i.val + 1) % 2 = i.val at hv
    omega
  have h_trace (s : ∀ w : S.chosenPlaces i, GL 𝔰.BesselIndex (ResField w.1)) :
      (∑ y : _ × _, S.amplitudeSum (S.ratMiddle E).besselS y.1
      (Pi.mulSingle i s)⁻¹ y.1 (y.2, y.2) / S.unipCovolume) =
      (S.columnDim : ℂ) * a s := by
    have hother : S.reduction (σ s) (i + 1) = 1 := by
      simp [hσ, Pi.mulSingle, hi]
    simpa only [hσ, a] using S.urt_one_level_bessel_trace i (σ s) hother
  have h_mean : (∑ s, x.coeff s * a s) = ∑ s, x.coeff s * A s :=
    urt_sum_mul_conj_mean x.coeff a hx.2
  have h_sq : ∑ s, ‖A s‖ ^ 2 ≤ (2 : ℝ) := hNorm
  have hx_sq : ∑ s, ‖x.coeff s‖ ^ 2 ≤ (S.b ^ 8)⁻¹ / 2 := by
    simpa [by simpa [-Fintype.card_pi] using hx.isChar.apply_inv,
      x.coeff_mul_apply_left, Finsupp.sum_fintype, mul_conj',
      ← ofReal_pow] using (hx.1.eq ▸ b :)
  have h_bound : ‖∑ s, x.coeff s * A s‖ ≤ (S.b ^ 4)⁻¹ := by
    refine (abs_le_of_sq_le_sq' ?_ (by positivity)).2
    calc
      ‖∑ s, x.coeff s * A s‖ ^ 2
          ≤ (∑ s, ‖x.coeff s‖ * ‖A s‖) ^ 2 := by
            grw [norm_sum_le, norm_mul_le]
      _ ≤ (S.b ^ 8)⁻¹ / 2 * 2 := by
            grw [sum_mul_sq_le_sq_mul_sq, hx_sq, h_sq]
      _ = (S.b ^ 4)⁻¹ ^ 2 := by ring
  calc
    _ = ((S.columnDim : ℂ) * ∑ s, x.coeff s * A s).re := by
      simp only [← h_mean, h_trace, mul_left_comm (x.coeff _), mul_sum]
    _ ≤ S.columnDim * ‖∑ s, x.coeff s * A s‖ := by
      grw [re_le_norm, norm_mul, Complex.norm_natCast]
    _ ≤ (S.b ^ 4)⁻¹ * S.columnDim := by
      grw [h_bound, mul_comm]

end Filling

open Lean in
run_cmd do
  let n := ``Filling.urt_re_trace_besselS_le_of_finite_norm
  let a ← getConstInfo n
  let some v := a.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Filling.urt_one_level_bessel_trace &&
      ds.contains ``Filling.urt_sum_mul_conj_mean &&
      !ds.contains ``Filling.re_trace_besselS_le do
    throwError "URT finite mean trace direct supplier guard failed"
  for m in #[n, ``Filling.urt_sum_mul_conj_mean] do
    let axs ← collectAxioms m
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "URT finite mean trace unexpected axiom {m}"
  logInfo "URT_FINITE_MEAN_TRACE_GUARDS_OK"

#print axioms Filling.urt_sum_mul_conj_mean
#print axioms Filling.urt_re_trace_besselS_le_of_finite_norm

/- HANDOFF integration/audit: accept RUN118 pointwise native receipt
at local scope; this conditional candidate is separate. Do not retire
any original theorem. RESUME HERE: compile RUN119 against authenticated
RUN118 module and audit its conditional trace root versus the original,
then repair first concrete error if any. Keep the finite norm
(hNorm) as an explicit unresolved supplier and do not treat a successful
conditional replay as proof of that supplier. -/
