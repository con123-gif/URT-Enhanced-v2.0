import Run104CanonicalPairDensityCaller
import Lean

/-!
# RUN105 — close the conditional pair-count endpoint with exact density exponent
28 November 2026. SOURCE-MATCHED / PREPARED, NOT native compiled.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF/EXPANSION and continuity inspected.
RUN104 blob 8bdc90d658e45e8aafd251265f8ae192db21e278; RUN93 analytic 3398702ee71980b05b67dac8747d5a2c40c6e68f;
MathCanonicalPair 241bbb55fb6c788ff91639dc71db35f137b57264; native ZeroFreeTwist
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11, zero_density_quadTwist.
Latest peers 04a1d0ee (signed sparse Abel), 582741f9 (native star
join), c480abc9 (selected severity), 02ff68ae (FTC) inspected.
Do not duplicate these arithmetic/primitive routes or their jobs.

New actual conditional endpoint: require packing escape at exponent
1-4 epsilon/9, only for a cofinal family of positive epsilon<.01.
For every delta>0 choose one such epsilon<delta before selecting a pair.
For a hypothetical rho with Re rho>1/2, set delta=(Re rho-1/2)/8.
Take eta=8 epsilon/9 in the native zero-density theorem, whose cutoff
is EXACTLY 1/2+9 eta=1/2+8 epsilon. Its exponent 1-eta/2 is
1-4 epsilon/9. The finite-character bad union is bounded by C X^exponent.
The packing witness exceeds this for some X; reuse the existing
incidence lemma and RUN103 fixed pair, including both exact Avoid
guards. No strictness loss at density cutoff (native uses <=).
Pair stays fixed for every sufficiently large quartic. All arithmetic
PairGood and same-record cost assumptions remain unchanged.

Then all entireL at modulus 18480 are nonzero at rho. A modulus-one
principal zero away from 1 would induce a zero at modulus 18480
by the native LFunction_changeLevel formula (no division by an Euler
factor). EntireL agrees there since rho != 1. Reuse verbatim the
accepted RUN93 reflection proof body, changing only right-side supplier.
This gives a single named conditional RiemannZetaZerosOnLine theorem.
Cofinality is sufficient; no claim of strict extra weakening from
cofinality alone (monotonicity may make it equivalent). The sharper
density exponent is the explicit slack proposed in RUN104, not a new
density theorem. No proof of packing, A/B/C, or full RH.
Alternative signed Abel / selected severity paths remain separate.

Actual execution: retrieved current live files, native density statement,
RUN104/RUN93/math blobs and peers above. Source transformation checked
unique anchors before substitutions. RUN102 state status.json and
outputs/run102_receipt.json both 404; no new native verdict. No local
Lean, new kernel/axiom/engine execution or global dependency deletion
claimed. Original/reduced graphs and all unresolved obligations retained.
No duplicate cold job. This source has not been elaborated.
RESUME HERE: in authenticated shared workspace after RUN104 prerequisites
compile this as Run105CofinalSharpPair, then check all four named axiom
reports and direct guards and run constructor-inclusive audit at terminal
root (reject path to claimed RH theorem; retain exact density and cost).
Compare right-side/reflection proof with accepted RUN93. Repair first
actual diagnostic. HANDOFF math/integration/audit. Arithmetic OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Complex DirichletCharacter Finset Filter Real Nat Asymptotics
open RHMathCanonicalPair RHPrimeWindow103 RHPrimeWindow104

namespace RHPrimeWindow105

def SharpPackingAt (ε : ℝ) : Prop :=
    ∀ C : ℝ, 0 < C → ∀ X₀ : ℕ,
      ∃ (X : ℕ) (E : Finset (Primes × Primes))
        (w : Primes × Primes → ℝ),
        X₀ ≤ X ∧
        (∀ q ∈ E, PairGood ε q ∧ q.2.1 ≤ X) ∧
        (∀ q ∈ E, 0 < w q) ∧
        (∀ d : Primes,
          ∑ q ∈ E, (if d ∈ pairBlock q then w q else 0) ≤ 1) ∧
        C * (X : ℝ) ^ (1 - 4 * ε / 9) < ∑ q ∈ E, w q

theorem select_sharp_pair (ε : ℝ) (h : SharpPackingAt ε) (he : 0 < ε/6 ∧ ε < 1/100) (ρ : ℂ) :
    ∃ q : Primes × Primes, PairGood ε q ∧
      Avoid 18480 q.1 (8*ε+2⁻¹) ρ ∧
      Avoid 18480 q.2 (8*ε+2⁻¹) ρ := by
  classical
  let η : ℝ := 8*ε/9
  have hη : 0 < η := by dsimp [η]; linarith [he.1]
  have hcut : 1/2+9*η ≤ 8*ε+2⁻¹ := by dsimp [η]; linarith [he.1]
  obtain ⟨C,hC,X₀,hbound⟩ := density_bound 18480 hη |ρ.im|
  obtain ⟨X,E,w,hX,hgood,hpos,hload,hmass⟩ := h C hC X₀
  let bad : Finset Primes := (E.biUnion pairBlock).filter
    (fun d => d.1 ∈ badNat 18480 η |ρ.im| X)
  have hc : bad.card ≤ (badNat 18480 η |ρ.im| X).card := by
    apply Finset.card_le_card_of_injOn (fun d : Primes => d.1)
    · intro d hd
      exact (Finset.mem_filter.mp hd).2
    · intro a _ b _ hab
      exact Subtype.ext hab
  have hcr : (bad.card : ℝ) ≤ ((badNat 18480 η |ρ.im| X).card : ℝ) := by exact_mod_cast hc
  have hb := hbound X hX
  have hp : 1-η/2 = 1-4*ε/9 := by dsimp [η]; ring
  rw [hp] at hb
  obtain ⟨q,hq,hdis,hqgood⟩ := pair_exists_outside_bad hgood hpos hload bad
    (lt_of_le_of_lt (hcr.trans hb) hmass)
  have hleft : q.1 ∈ pairBlock q := by simp [pairBlock]
  have hright : q.2 ∈ pairBlock q := by simp [pairBlock]
  have hout (d : Primes) (hd : d ∈ pairBlock q) :
      d.1 ∉ badNat 18480 η |ρ.im| X := by
    intro hn
    exact (Finset.disjoint_left.mp hdis) hd
      (Finset.mem_filter.mpr ⟨Finset.mem_biUnion.mpr ⟨q,hq,hd⟩,hn⟩)
  obtain ⟨hlt,P,Q,hPd,hQd,hPM,hQM,hgrid⟩ := hqgood
  have pguards : q.1.1 % 8 = 7 ∧ (18480 : ℕ).Coprime q.1 := by
    simpa only [hPd,hPM] using
      (show P.d.1 % 8 = 7 ∧ P.N₀.Coprime P.d from
        ⟨P.instHeegD.2,(P.coprime_N₁_d 0).coprime_mul_right⟩)
  have qguards : q.2.1 % 8 = 7 ∧ (18480 : ℕ).Coprime q.2 := by
    simpa only [hQd,hQM,hPM] using
      (show Q.d.1 % 8 = 7 ∧ Q.N₀.Coprime Q.d from
        ⟨Q.instHeegD.2,(Q.coprime_N₁_d 0).coprime_mul_right⟩)
  have hrightX := (hgood q hq).2
  exact ⟨q,(hgood q hq).1,
    avoid_of_not_mem 18480 q.1 hcut pguards.1 pguards.2
      (hlt.le.trans hrightX) (hout q.1 hleft),
    avoid_of_not_mem 18480 q.2 hcut qguards.1 qguards.2
      hrightX (hout q.2 hright)⟩

theorem excludes_from_sharp_pair (ε : ℝ) (h : SharpPackingAt ε) (he : 0 < ε/6 ∧ ε < 1/100) {ρ : ℂ}
    (hρ : 8*ε+2⁻¹ < ρ.re) (χ : DirichletCharacter ℂ 18480) :
    entireL χ ρ ≠ 0 := by
  obtain ⟨q,hgood,hd,he'⟩ := select_sharp_pair ε h he ρ
  obtain ⟨_,P,Q,hPd,hQd,hPM,hQM,hgrid⟩ := hgood
  have hP : Avoid P.N₀ P.d (8*ε+2⁻¹) ρ := by simpa only [hPM,hPd] using hd
  have hQ : Avoid P.N₀ Q.d (8*ε+2⁻¹) ρ := by simpa only [hPM,hQd] using he'
  have h := excludes_from_pair_grid P Q hQM ε he hρ hP hQ hgrid
  rw [hPM] at h
  exact h χ

/-- It suffices that the sharper arithmetic packing estimate hold along
a family of tolerances accumulating at zero. -/
def CofinalSharpPacking : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ ε : ℝ,
    (0 < ε / 6 ∧ ε < 1 / 100) ∧ ε < δ ∧ SharpPackingAt ε

theorem principal_right_from_cofinal_sharp_packing (h : CofinalSharpPacking)
    (ρ : ℂ) (hρ : 1 / 2 < ρ.re) (hpole : ρ ≠ 1) :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ 1) ρ ≠ 0 := by
  intro hz
  obtain ⟨ε,he,hes,hpack⟩ := h ((ρ.re - 1/2)/8) (by linarith)
  have hgap : 8*ε+2⁻¹ < ρ.re := by linarith
  let χ : DirichletCharacter ℂ 1 := 1
  have hzχ : DirichletCharacter.LFunction χ ρ = 0 := hz
  have hdiv : (1 : ℕ) ∣ 18480 := one_dvd _
  have pole : χ ≠ 1 ∨ ρ ≠ 1 := Or.inr hpole
  have induced : entireL (χ.changeLevel hdiv) ρ = 0 := by
    have hc : DirichletCharacter.LFunction (χ.changeLevel hdiv) ρ = 0 := by
      rw [LFunction_changeLevel hdiv χ pole, hzχ, zero_mul]
    rw [entireL]
    split
    · rename_i hχ
      rw [hχ] at hc
      simp [Function.update_of_ne hpole, hc]
    · exact hc
  exact excludes_from_sharp_pair ε hpack he hgap _ induced

theorem zeta_line_from_cofinal_sharp_packing (hg : CofinalSharpPacking) :
    RiemannZetaZerosOnLine := by
  have h (ρ : ℂ) (hr : 1 / 2 < ρ.re) (hp : ρ ≠ 1) : riemannZeta ρ ≠ 0 := by
    simpa only [DirichletCharacter.LFunction_modOne_eq] using
      principal_right_from_cofinal_sharp_packing hg ρ hr hp
  intro s hz htriv hpole
  have hs0 : s ≠ 0 := by
    intro hs
    subst s
    norm_num [riemannZeta_zero] at hz
  have hγ : Complex.Gammaℝ s ≠ 0 := by
    intro hg0
    obtain ⟨n,hn⟩ := Complex.Gammaℝ_eq_zero_iff.mp hg0
    cases n with
    | zero => exact hs0 (by simpa using hn)
    | succ n =>
      apply htriv
      refine ⟨n, ?_⟩
      rw [hn]
      push_cast
      ring
  have hcomp : completedRiemannZeta s = 0 := by
    calc
      _ = (completedRiemannZeta s / Complex.Gammaℝ s) * Complex.Gammaℝ s :=
        (div_mul_cancel₀ _ hγ).symm
      _ = 0 := by rw [← riemannZeta_def_of_ne_zero hs0, hz, zero_mul]
  by_contra hline
  rcases lt_or_gt_of_ne hline with hleft | hright
  · have hr : 1 / 2 < (1-s).re := by
      simp only [Complex.sub_re, Complex.one_re]
      linarith
    have ht0 : 1-s ≠ 0 := sub_ne_zero.mpr (Ne.symm hpole)
    have ht1 : 1-s ≠ 1 := by
      intro ht
      apply hs0
      linear_combination -ht
    have hz' : riemannZeta (1-s) = 0 := by
      rw [riemannZeta_def_of_ne_zero ht0, completedRiemannZeta_one_sub, hcomp, zero_div]
    exact h (1-s) hr ht1 hz'
  · exact h s hright hpole hz

end RHPrimeWindow105

#print axioms RHPrimeWindow105.select_sharp_pair
#print axioms RHPrimeWindow105.excludes_from_sharp_pair
#print axioms RHPrimeWindow105.principal_right_from_cofinal_sharp_packing
#print axioms RHPrimeWindow105.zeta_line_from_cofinal_sharp_packing

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHPrimeWindow105.select_sharp_pair,
      #[``RHPrimeWindow104.density_bound,``RHMathCanonicalPair.pair_exists_outside_bad,
        ``RHPrimeWindow104.avoid_of_not_mem]),
    (``RHPrimeWindow105.excludes_from_sharp_pair,
      #[``RHPrimeWindow105.select_sharp_pair,``RHPrimeWindow103.excludes_from_pair_grid]),
    (``RHPrimeWindow105.principal_right_from_cofinal_sharp_packing,
      #[``RHPrimeWindow105.excludes_from_sharp_pair,``DirichletCharacter.LFunction_changeLevel]),
    (``RHPrimeWindow105.zeta_line_from_cofinal_sharp_packing,
      #[``RHPrimeWindow105.principal_right_from_cofinal_sharp_packing,
        ``completedRiemannZeta_one_sub])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN105 unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "RUN105 missing value {n}"
    unless req.all (fun a => (v.getUsedConstants ++ i.type.getUsedConstants).contains a) do
      throwError "RUN105 missing supplier {n}"
  logInfo "RUN105_COFINAL_SHARP_PAIR_GUARDS_OK"
