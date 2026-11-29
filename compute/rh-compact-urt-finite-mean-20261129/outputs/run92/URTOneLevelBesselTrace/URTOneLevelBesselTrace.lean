import New.Filling.Moments
import Lean

/-!
# RUN117 — isolate the one-level pointwise Bessel trace from Haar integration
28 November 2026. PREPARED, NOT compiled. Credit Alpöge, Sernau, Claude
and collaborators. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e (B2/B3), manuscript opening
B assembly, AGENTS, SWARM, HANDOFF, EXPANSION and all five linked
lightning checkpoints retrieved. Native baseline 46167991747 pick,
run and record jobs report success; retain accepted RUN109 and joined
RUN111 terminal proofs. Latest peer RUN117 character-box, audit and
RUN118 math work concern other interfaces. No cold build started.
Previous lane checkpoint 520ee07dc13a617f40787b6da87ae6a27e267d28.

Actual source: New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444
lines 38–100, especially 75–100; consumer Fits.exists_translate_finrank_comap_le.
GlobalToLocal.lean 6b717f446ef9a78dc4ae91400a2394bba8d91610 lines 42–49,
76–104, 219–243 supplies exact lifting, level and phase transport.
Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727 lines 20–74, 89–124
supplies Fin 2, GRes, reduction and stabilizer.

Dynamic search: initial route was substitute y=1 in weighted identity
at Moments 63–64 and retain x, chosen lifts, conjugating k. But
the proof after line 81 has no mathematical need for x or a conjugator:
only l in K and reduction(l)(i+1)=1 survive. Recompute resistance:
extract pointwise unweighted lemma below, with arbitrary l satisfying
that guard. Merge every choice of lift at the same reduction through
the equality, rather than duplicate an analytic proof for each choice.
Keep the native nonempty and empty support branches. Failed shortcut:
dropping the OTHER level identity loses the finite detection of the
Levi in the empty-terms proof. Failed route: merely reusing
re_trace_besselS_le to bound the new finite estimate is circular.
No global proof-body cut or new dependency graph; no O(N) discovery claim.

Human argument, under the exact hypotheses of the candidate:
Let L = reduction(l). If phase is supported choose u at the local
places in the unipotent with u^-1 l in the congruence group; lift u
integral off T, and membership in K follows from l and congruence.
Its reduction is L. The existing amplitudeSum_besselU_mul transports
all diagonal entries to the identity; amplitudeSum_besselS_one gives
nu times the identity. The scalar is the native phase by
psi_simpleRootSum_eq_unipotentChar. Sum diagonals and divide by
nonzero nu to obtain columnDim times phase.
If phase is not supported, any term in besselS over (c,L^-1,c)
splits as a unipotent and a Bessel H component. The other-level
identity, reduction_inclHFin_eq_one_iff, besselH_apply_eq_or and
eq_one_of_reduceAt_eq_one force the H component to be the identity.
The remaining unipotent gives phase support, contradiction. Hence
the terms are empty for each c; both sides vanish. This is exactly
the source support calculation, not a new estimate.

Next branch: let G_i = product of the residue GL groups at i,
choose sigma(s) with reduction(sigma(s))=Pi.mulSingle i s, using
the native surjection. Define a(s)=phase(F.g,toPlaces(sigma(s))).
The new identity implies the weighted trace is D_c * sum_s x_s a(s)
and D_c>0 would also imply independence of lifts from the left side.
Alternatively phase_eq/phase_mul_of_mem_unitaryLevel gives independence
even without dividing by D_c. Use the latter where positivity not known.
For each k, centrality x_(ksk^-1)=x_s and permutation of G_i gives
sum_s x_s a(ksk^-1)=sum_s x_s a(s). Average in k, with a# the normalized
conjugation average. Thus weighted trace = D_c * sum_s x_s a#(s).
For self-adjoint idempotent x, sum_s |x_s|^2=Re x_1 via convolution at 1
(native Moments 68–70). Cauchy–Schwarz gives Re trace <=
D_c sqrt[(Re x_1) sum_s |a#(s)|^2]. RUN115–116 propose the finite
supplier sum_s |a#(s)|^2<2 on this same group. Under that supplier and
the original b guard we get the exact requested inequality. D_c=0
is harmless for non-strict inequality. No analytic floor estimate
in this assembly. The finite supplier and its quotient/character
identifications still require native definitions and replay.

Actual verification this run: fetched exact pinned source range,
extracted its complete split_ifs block programmatically, made one
explicit textual substitution (l -> hl in simp list) and checked that
the old block is recovered by inverse substitution. This is a
source transport check, NOT a proof elaboration or kernel check.
Local command -v lean and lake returned empty. No new numerical
test was necessary for this extraction. No claimed compilation,
no graph absence or reduction in declaration count. The guard below
is prepared for the native runner, not executed.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Module Classical Complex EuclideanSpace Finset Fint Fintype InnerProductSpace Matrix
  MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling

variable {E} [Field E] [CMType E] {𝔰} (S : Filling E 𝔰) [S.IsAdmissible]

/-- Extract the pointwise support/character identity, without centrality,
Haar integration, or the quantitative floor supplier. -/
lemma urt_one_level_bessel_trace [WeilData E]
    {T : Finset (FinPlace E)} [T.StarStable] [P : IntegralPlace (LocProd T)]
    {F} [hF : S.IsFillingLevel T F]
    [Fact (↑S.gIdele⁻¹ ∈ integralOff T)]
    (i : Fin 2) (l : S.latStabilizer) (hl : S.reduction l (i + 1) = 1) :
    (∑ y : _ × _, S.amplitudeSum (S.ratMiddle E).besselS y.1
      (S.reduction l)⁻¹ y.1 (y.2, y.2) / S.unipCovolume) =
      (S.columnDim : ℂ) * phase F.g (S.toPlaces T l) := by
  have G := hF.reduction_eq_iff
  erw [phase]
  split_ifs with hs
  · obtain ⟨⟨k, r, o⟩, b, e⟩ := exists_toPlaces_eq hs.choose, hs.choose_spec; rw [← r] at *
    lift k to S.latStabilizer using mem_latStabilizer_iff.2 ⟨o.1, by
      simpa using div_mem (mem_latStabilizer_iff.1 l.2).2 (unitaryLevel_le_unitaryLevel_one e)⟩
    simp [↓hF.psi_simpleRootSum_eq_unipotentChar, o, by simpa [(G ..).2 e] using
      (amplitudeSum_besselU_mul isStable_besselS (u := 1) (one_mem _)
      (o.2.1 b) · 1), amplitudeSum_besselS_one, S.unipCovolume_pos.ne', columnDim]
  have {c} : IsEmpty ↥(_ ∩ S.termsOver c (S.reduction l)⁻¹ c) :=
    ⟨fun ⟨_, a, k, e, f⟩ ↦ have ⟨_, hu, δ, _⟩ := exists_besselU_mul_toBesselH a; hs ?_⟩
  simp [amplitudeSum, tsum_empty]
  let y := c.out⁻¹ * stdEmbFin δ * c.out
  have f : k * (S.inclHFin y)⁻¹ ∈ besselU := by simpa [*, y, termPosition, ratToFin_toBesselH,
    mul_assoc] using hu.termPosition_mem_besselU _
  cases eq_one_of_reduceAt_eq_one le_rfl _ _ ((forall_congr'
    (S.reduction_inclHFin_eq_one_iff (mem_unitaryLevel_of_besselU_mul f (inclHFin_mem_besselH y)
    (unitaryLevel_one.ge (by simpa [latStabilizer] using k.2))).1 (i + 1))).1
    fun _ ↦ by ext a b; cases (besselH_apply_eq_or f (inclHFin_mem_besselH y) a b) <;> simp [*, hl,
    reduction_apply_congr k, reduction_apply_congr 1, -Matrix.one_apply])
  exact ⟨_, (by simpa [y] using f : k⁻¹.1 ∈ besselU).map_mem_unitriangularOn _,
    (G k⁻¹ _).1 (by simp [*])⟩

end Filling

open Lean in
run_cmd do
  let n := ``Filling.urt_one_level_bessel_trace
  let a ← getConstInfo n
  let some v := a.value? (allowOpaque := true) | throwError "missing proof body"
  let ds := v.getUsedConstants
  unless !ds.contains ``Filling.re_trace_besselS_le &&
      ds.contains ``Filling.amplitudeSum_besselS_one do
    throwError "URT one-level trace direct supplier guard failed"
  let axs ← collectAxioms n
  unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
    throwError "URT one-level trace unexpected axioms"
  logInfo "URT_ONE_LEVEL_TRACE_GUARDS_OK"

#print axioms Filling.urt_one_level_bessel_trace

/- HANDOFF integration/audit: one small native support lemma candidate,
not a complete replacement for re_trace_besselS_le. Check exact
qualified guard names during replay, and inspect constructor-inclusive
dependencies for floorZeroForm_le_main_term, not just direct constants.
Do not delete original proof; other floor callers remain.
RESUME HERE: compile this single module in the authenticated compact
workspace through existing shared replay, correct any elaboration issues
against Moments 81–100, and record actual pointwise lemma receipt before
attempting the original-statement finite-average replacement. -/
