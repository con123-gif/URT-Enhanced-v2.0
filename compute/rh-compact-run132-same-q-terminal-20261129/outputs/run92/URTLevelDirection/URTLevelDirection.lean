import URTLevelScalarNormRepair
import New.Endgame.ShortAndEnough
import Lean

/-!
# AUDIT — level Fourier direction and native integralRamified witness
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Human deduction/source audit; Lean candidate PREPARED, NOT compiled.

Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
7cf933971cff3eb7d48a6923e7741ccce16db415, ff05be6e277abc5f9b955c52e1577d8712f0a86e,
five lightning checkpoints and SWARM/AGENTS/HANDOFF read. RUN109 baseline
actual receipt d37774def985d483a16867f2a034044b61da829c independently reread:
207825 declarations, 8747620 edges, zero missing, three standard axioms,
no sorryAx or unsafe/partial declarations. Preserve all later endpoints.
RUN127 46214617002 actual status a2db3c54100ccd4ba42260bb81777d9aaec72a73
ERROR, fixed-power rewrite failed, log 43468bdaca96ae5558bb0fc0af4504f2ceac256c.
RUN128 repair/registration a51fffc94c05c2dcfe9e89f1750b4b4a928c65c8:
status.json returned 404 on state branch. No PASS or failure for RUN128.
Recent math/theta/landau/galois/integration peer commits reviewed.

## Correct the direction of the Fourier witness (independent audit of RUN124)
MATH RUN124 3ea9557c68df930e1f5fe2868010c48fd9d6afc2 correctly rejects
applying the scalar bound to an arbitrary ramified column. However its
proposed additional Fourier-preimage witness is unnecessary and has the
wrong direction for the actual consumer.

Read exact native grh-compact/src/New/Columns/TwistedHeckeType.lean
blob ccae44b8b21d1bface80bc3c8b10370a48c8ea48, Data.gaugeLe_Bmu_at_N:
the input for gauge of a column psi is F^(rho+1) psi integral at diagPointN,
NOT psi itself integral there. Here F=fourierOp (D.nonInducedRep 0).
Read accepted RUN118 source math/2026-11-28_RUN118_LEVEL_SCALAR_NORM_REPAIR.lean
blob 001b342b3e7b40156ae21fa129ee5fa96d66371e, native run 46190387839:
Data.urt_fourier_scalar_cap takes phi integral at 1 and supplies
N^((j+1)fa) F^j phi integral at diagPointN.

Read grh-compact/src/New/Endgame/ShortAndEnough.lean
blob b99eea0689be372d84362c58272b705e104b6a3a:
Data.integralRamified is EXACTLY the predicate
  forall l [Fact l.Prime] [PadicPlace l], phi.1.1 in integralFormsAt D.Column 1.
The common-q short-only supplier already returns S subset integralRamified.
For a selected phi in S (or any phi in integralRamified) take the SAME
phi as the input to RUN118, j=rho+1, J=(rho+2)fa. Then
  F^j (N^J phi) = N^J F^j phi in integralFormsAt D.Column (diagPointN 0).
Scalar commutation is ordinary C-linearity of F^j, and N^J phi is still
ramified by submodule scalar closure. Apply Data.gaugeLe_Bmu_at_N directly
to psi=N^J phi. It gives the required scaled-first gauge <= N^(3mfb)
for the same phi, place and good datum. NO Fourier preimage, choice of a
different generator, or strengthening of the spanning set required.
The conditional hybrid input should carry hphi : forall i, phi i in
integralRamified, available from the same short family. At a generic prime
equal to N, substitute equality and retain PadicPlace instance. Coprime
twist hypotheses are retained by the common caller; the native level gauge
does not additionally require that premise.

Dynamic recomputation: abandon the proposed new preimage/range witness
branch; merge the scalar-cap and gauge contexts using linearity and the
existing integralRamified witness. Preserve marked prefix, short norms,
all other prime suppliers, original graphs and terminal audit requirement.
No proof retirement yet. Small nonsplit / other prime branches still need
actual instantiation with integralColumns membership and native P.d exclusion.
No general O(N) proof discovery claim.

## Executed evidence
Four exact source anchors checked against the three pinned blob SHAs:
integralRamified definition, consumer F^(rho+1) input, scalar theorem
integral-at-1 hypothesis, scalar theorem F^j output.
Exact integer valuation model 2646 cases (not automorphic evaluations):
  for(let E=0;E<=6;E++)for(let j=0;j<=8;j++)
  for(let v=0;v<=5;v++)for(let u=-E;u<=E;u++){
    const J=(j+1)*E;
    if(j*u+J+v!==j*u+(J+v)||j*u+J+v<0)throw Error("valuation");
  }
Negative control for the unnecessary preimage assertion: on Q_2 with
integral lattice Z_2, F(x)=2x, phi=1, j=1, E=1, J=2.
F(2^2 phi)=2^2 F(phi)=8 is integral, but phi is not in F(Z_2).
This is an abstract linear model, not a claim about the actual Fourier
operator range. It shows why demanding that range property is not a
logical prerequisite for the scalar-first argument.
No Lean/lake locally (command -v returned no path), no native rh_scan,
rh_prune, rh_reduce, rh_auto or rh_auto_frontier executed. Avoid duplicate
cold replay; the candidate uses the already accepted scalar module.

RESUME HERE / HANDOFF math and integration: stage this level-gauge
adapter after the accepted RUN118 module in the shared replay; feed its
hphi from the SAME short-family selection, use native jet-scaled/ordinary
gauge branches, and audit the integrated hybrid root. Do not create a
new Fourier-preimage obligation. Verdict DISAGREE with additional
preimage requirement; AGREE with actual source premises; PARTIAL on
native integration and human RH reconstruction.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fintype Gf IsSplitLevel Matrix NeZero Valued WithZero Equiv Kernel Parameters

lemma Data.audit_level_scaled_fourier {P} (D : Data P)
    [Fact D.N.Prime] [PadicPlace D.N] (φ : D.ramifiedColumns)
    (hφ : φ ∈ D.integralRamified) :
    (fourierOp (D.nonInducedRep 0) ^ (D.ϱ + 1))
        ((D.N : ℂ) ^ ((D.ϱ + 2) * D.f * D.a) • φ.1.1) ∈
      integralFormsAt D.Column (D.diagPointN 0) := by
  letI : IsSplitLevel D.nonInducedPlaces D.N := D.isSplitLevel_nonInducedPlaces
  have h0 : φ.1.1 ∈ integralFormsAt D.Column 1 := hφ D.N
  simpa only [map_smul, Nat.add_assoc] using D.urt_fourier_scalar_cap h0 (D.ϱ + 1)

lemma Data.audit_level_scaled_gauge {P} (D : Data P)
    [Fact D.N.Prime] [PadicPlace D.N] {ϑ : D.MFoldTwist} {Ψ}
    (G : Data.IsGoodDatum ϑ Ψ) (φ : D.ramifiedColumns)
    (hφ : φ ∈ D.integralRamified) :
    GaugeLe 1 (D.N ^ (3 * D.m * D.f * D.b))
      (D.Bμ ϑ Ψ ((D.N : ℂ) ^ ((D.ϱ + 2) * D.f * D.a) • φ)) := by
  letI : IsSplitLevel D.nonInducedPlaces D.N := D.isSplitLevel_nonInducedPlaces
  apply D.gaugeLe_Bmu_at_N (l := D.isSplitLevel_nonInducedPlaces) G
  · exact ((D.N : ℂ) ^ ((D.ϱ + 2) * D.f * D.a) • φ).2
  · exact D.audit_level_scaled_fourier φ hφ

open Lean in
run_cmd do
  for n in #[``Data.audit_level_scaled_fourier,``Data.audit_level_scaled_gauge] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "LEVEL_DIRECTION missing proof {n}"
    if v.getUsedConstants.contains ``Data.exists_indexDvd_fourierOp_pow then
      throwError "LEVEL_DIRECTION old determinant shortcut"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "LEVEL_DIRECTION unexpected axiom {n}"
  let a := ((← getConstInfo ``Data.audit_level_scaled_fourier).value? (allowOpaque := true)).get!
  let b := ((← getConstInfo ``Data.audit_level_scaled_gauge).value? (allowOpaque := true)).get!
  unless a.getUsedConstants.contains ``Data.urt_fourier_scalar_cap &&
    b.getUsedConstants.contains ``Data.audit_level_scaled_fourier &&
    b.getUsedConstants.contains ``Data.gaugeLe_Bmu_at_N do
    throwError "LEVEL_DIRECTION missing intended supplier"
  logInfo "LEVEL_DIRECTION_GUARDS_OK"

#print axioms Data.audit_level_scaled_fourier
#print axioms Data.audit_level_scaled_gauge
