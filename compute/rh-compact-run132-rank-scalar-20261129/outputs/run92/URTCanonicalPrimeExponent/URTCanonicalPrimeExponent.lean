import URTCommonQFixedTailHybrid
import URTFixedPowerTailIndex
import Lean

/-!
# AUDIT — canonical prime exponent interface, 29 November 2026
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Human implication derived; Lean certificate PREPARED, NOT compiled.

Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
7cf933971cff3eb7d48a6923e7741ccce16db415, ff05be6e277abc5f9b955c52e1577d8712f0a86e.
All five lightning checkpoints fetched. SWARM/HANDOFF and AGENTS consulted.
Preserve RUN109 46167991747 and later accepted endpoints and graphs.

## Actual verification and dynamic pivot

RUN127 46214617002 status a2db3c54100ccd4ba42260bb81777d9aaec72a73
ERROR; receipt aab1e71d68857c22fd11ca73a054eeb9730d8dd0 confirms
C2SquaredStarMinimal, URTHybridIndexJunction and URTCommonQNormalizationTransport
exit 0, guards observed, standard axioms only. URTFixedPowerTailIndex exit 1.
Actual compiler log 43468bdaca96ae5558bb0fc0af4504f2ceac256c: rewrite neg_mul
does not match the negated product in the exponential norm equality; guard
correctly rejects sorryAx. Downstream hybrid/split and graph not reached.
Math peer f8e1272987854e75a7eeb54b558e3ff1834fbe52 already provides the
explicit ring rewrite. Do not repeat it or launch another cold replay.

Recompute resistance: fixed-power formal repair is owned by math/integration;
prefix separation still waits for replay; a new full index without the
marked prefix remains obstructed. Instead remove the existential numerical
margin from each row of the actual scaled-first premise H. The bound is a
single canonical function of p, independent of rows, good data, twist or
embedding. This simplifies the outstanding caller proof without claiming
that its automorphic hypotheses are proved here.

## Mathematical deduction and exact source partition

Let S(p) mean p in D.nonsplitPrimes, M=mfb, L=loss(p), g=gain(p).
Use the native priority order (S first, then p=N), exactly as
SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473 allowedLoss:
  E(p) = floor(allowedLoss(p) - if S(p) then gain(p) else 0)
  C(p) = if S(p) then L-g else if p=N then 3M else 0.
Select J(p)=jetCeil(p) in S, (varrho+2)fa in the remaining level case, 0 else.
This uses the original finite-set cap pointwise: in S use the prior
jetCeil <= x * 3L inequality, in the remaining level case the prior
(varrho+2)fa <= x * 4M inequality; elsewhere J=allowedLoss=0.
No disjointness of N and S is required merely to assemble these branches;
if reusing an N-first budget witness, first establish agreement of its
function or apply the existing pointwise bounds to this S-first function.
Do not silently change J in an already selected IndexLe proof.

Under L>=1 on S and M>=1 on the remaining level case, C<=E in every
branch: floor(3L-g) >= L-g because 2L>=1; floor(4M)>=3M because M>=1;
else both zero. There is no condition E>=0 or C>=0. For prime p the same q
witness satisfies norm(q)=(p^(-1))^E. Therefore, for ANY good datum,
embedding and coprime twist, the numerical margin follows uniformly:
  |q|_p * p^C = p^(C-E) <= 1.
This is exact cancellation before norms. In particular a negative E
does not authorize q to be replaced by an integral scalar globally.

The actual outstanding H now only needs
  GaugeLe 1 (p^C(p)) (Bmu_theta,Psi (p^J(p) phi_i)).
Supply it in S by LocalStatement.lean
9d5bd0d698b0db2850cbd306d8d400d7e99a3547 gaugeLe_pow_jetCeil_smul,
retaining integralColumns membership and good/coprime hypotheses.
In the remaining level case use Fourier-integrality of the scaled phi
(RUN118) and TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48
gaugeLe_Bmu_at_N, retaining ramified membership after scaling.
Else use gaugeLe_one, explicitly p!=N AND p!=P.d; the latter follows
only under the native admissible-data classification via the actual
LocalStatement line
  (by rintro rfl; simpa [chiK] using h D.lt_of_hasLogBound).
For S use the native conversion of membership to IsSmallNonsplit.
Retain integralRamified for the chosen phi, SAME q/rows, all primes,
all PadicPlaces, all coprime MFoldTwists and good Psi. Neither the
Fourier/collision automorphic estimates nor their Lean instantiation
are replaced by the generic numerical margin.

The candidate below consumes the exact normalization type of
audit_common_q_short_only (with its exponent named e) and the actual
scaled-first IndexLe adapter. It discharges the per-row existential
margin by the common C. The explicit conditional finite-set budget
and all scaled gauge estimates survive. Prefix and terminal audit remain
open. No new deep theorem retired.

## Executed audit and reproducibility
Connector JS checked 12 exact source anchors:
allowedLoss branch order; gaugeLe_one with BOTH exclusions;
gaugeLe_pow_jetCeil_smul with IsSmallNonsplit;
the native P.d exclusion proof; gaugeLe_Bmu_at_N;
audit_scaled_first_q_tail and its norm(q)*C<=1 premise;
five Mathlib rpow signatures below, verified against Real.lean
blob 97c12aed7085a7fc77727567d87e508064b49a18 at the pinned mathlib.
Reproduce by fetching the four source blobs named above, scaled-first
integration blob ff1f856466175e312f2b419962789cc945f21895 and checking
the literal declarations/signatures. Receipt independently checked:
3 completed stage return codes/guards/axiom lists, fixed-power exit 1,
all_requested_checks_ok=false, full_RH_replay=false,
human_assembly_verified=false. No actual graph from this failed job.

Executed all four abstract priority combinations and a discriminating
negative control, not native Data counterexamples:
  const margin=(small,level,M,L,g)=>[
    small?L-g:level?3*M:0,
    Math.floor((small?3*L:level?4*M:0)-(small?g:0))];
  for(const small of [false,true])for(const level of [false,true]){
    let [c,e]=margin(small,level,1,1,10);
    if(c>e)throw Error("margin");
  }
  let [c,e]=margin(true,true,1,1,10);
  if(!(3>e&&c<=e))throw Error("wrong priority control");
The overlap control is abstract only, not a claim of admissible N in S.
Wrong N-first gauge C=3 exceeds E=-7, while S-first C=-9 is valid.
No repeated scalar sweep. No local Lean/lake (command -v returned empty),
no rh_scan/prune/reduce/auto/frontier executed; no general O(N) claim.

RESUME HERE / HANDOFF integration: after the existing RUN127 exponent
repair, stage this adapter after URTCommonQFixedTailHybrid and prove the
three actual gauge branches at the SAME J, then supply common-q short-only
and prefix at the selected rows; native replay and terminal audit required.
Do not duplicate the shared build or replace the marked prefix by fiat.
Verdict AGREE on RUN127 local receipts and diagnostic; PARTIAL on new adapter.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Module Submodule LevelPlaces.LevelForm

lemma audit_native_exponent_cases (small : Prop) [Decidable small]
    (p N : ℕ) (M L g : ℝ) (hL : small → 1 ≤ L)
    (hM : ¬small → p = N → 1 ≤ M) :
    (if small then L-g else if p=N then 3*M else 0) ≤
      (⌊(if small then 3*L else if p=N then 4*M else 0) -
          (if small then g else 0)⌋ : ℝ) := by
  by_cases hs : small
  · simp only [if_pos hs]
    apply urt_fixed_power_floor_margin
    linarith [hL hs]
  · by_cases hn : p = N
    · simp only [if_neg hs, if_pos hn, sub_zero]
      exact urt_fixed_level_margin (hM hs hn)
    · simp [hs, hn]

lemma audit_q_exponent_margin (p qnorm c : ℝ) (e : ℤ) (hp : 1 ≤ p)
    (hq : qnorm = (p⁻¹)^e) (h : c ≤ (e : ℝ)) :
    qnorm * p^c ≤ 1 := by
  have hp0 : 0 < p := lt_of_lt_of_le zero_lt_one hp
  calc
    qnorm * p^c = p^(-(e : ℝ)+c) := by
      rw [hq, ← Real.rpow_intCast, Real.inv_rpow hp0.le,
        ← Real.rpow_neg hp0.le, Real.rpow_add hp0]
    _ ≤ p^(0 : ℝ) := Real.rpow_le_rpow_of_exponent_le hp (by linarith)
    _ = 1 := Real.rpow_zero _

lemma Data.audit_scaled_first_tail_of_exponents {P} {D : Data P} {k : ℕ}
    (q : ℚ) (J : ℕ → ℕ) (e : ℕ → ℤ) (c : ℕ → ℝ)
    (s : Fin k → D.G) (φ : Fin k → D.ramifiedColumns) {z : Fin k → D.rows}
    (hz : ∀ i, z i = (q : ℂ) • D.projectedPoincare (s i) (φ i))
    {B : ℝ} (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ)*log l ≤ B)
    (v : ∀ l [Fact l.Prime], ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^ e l)
    (margin : ∀ l [Fact l.Prime], c l ≤ (e l : ℝ))
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) (ϑ : D.MFoldTwist),
      l.Coprime ϑ.levelNorm → ∀ i Ψ, Data.IsGoodDatum ϑ Ψ →
        GaugeLe 1 ((l : ℝ)^c l) (D.Bμ ϑ Ψ ((l : ℂ)^J l • φ i))) :
    D.IndexLe z (k*B) := by
  apply Data.audit_scaled_first_q_tail q J s φ hz budget
  intro l _ ι ϑ hc i
  refine ⟨(l : ℝ)^c l, H l ι ϑ hc i, ?_⟩
  have hp : (1 : ℝ) ≤ l := by exact_mod_cast (Fact.out : l.Prime).one_le
  have hq : ‖ιₚ (q : ℂ)‖ = ((l : ℝ)⁻¹)^e l := by
    simpa [norm_p_eq_inv] using v l
  exact audit_q_exponent_margin (l : ℝ) _ (c l) (e l) hp hq (margin l)

open Lean in
run_cmd do
  for n in #[``audit_native_exponent_cases,``audit_q_exponent_margin,
      ``Data.audit_scaled_first_tail_of_exponents] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "CANONICAL_EXPONENT missing proof {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "CANONICAL_EXPONENT unexpected original short_forms"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "CANONICAL_EXPONENT unexpected axiom {n}"
  let v := ((← getConstInfo ``Data.audit_scaled_first_tail_of_exponents).value?
    (allowOpaque := true)).get!
  unless v.getUsedConstants.contains ``Data.audit_scaled_first_q_tail &&
    v.getUsedConstants.contains ``audit_q_exponent_margin do
    throwError "CANONICAL_EXPONENT missing direct supplier"
  logInfo "CANONICAL_EXPONENT_GUARDS_OK"

#print axioms audit_native_exponent_cases
#print axioms audit_q_exponent_margin
#print axioms Data.audit_scaled_first_tail_of_exponents
