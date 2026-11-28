import Run103FixedPairResidue
import DepCountEscape82
import MathCanonicalPair
import Lean

/-!
# RUN104 — actual finite-character density to canonical fixed pair
28 November 2026. SOURCE-MATCHED human derivation / PREPARED Lean.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION, state/log/protocol and continuity inspected.
Use latest math peer 5a6a94bb54ee19e737acc32636b8decacb23fdce,
MathCanonicalPair = math/2026-11-28_CANONICAL_FRACTIONAL_PAIR_EQUATION.lean
blob 241bbb55fb6c788ff91639dc71db35f137b57264.
Run103FixedPairResidue = COMPACT_RUN103_FIXED_PAIR_RESIDUE.lean
blob 1e683854243087f2a97e353b7e5cb9e66ab4e51a.
DepCountEscape82 = dependency RUN86 repair blob
9fb9d11e5503ccf222b4ad87ff3a76f9ff1e02f3; do not use failed RUN82.
Native Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11, theorem zero_density_quadTwist.
Pinned Mathlib Analysis/Asymptotics/Defs.lean isBigO_iff and
Data/Finset/Card.lean card_le_card_of_injOn checked.

Do NOT redo the canonical packing theorem or RUN84 incidence proof.
New actual caller: fix epsilon, beta=1/2+8epsilon, rho with Re rho>beta,
M=18480, y=|Im rho|, eta=4epsilon/9. For each character xi, let B_xi(X)
be the exact badPrimes of RUN86. Native zero_density_quadTwist gives
|B_xi(X)|=O(X^(1-eta/2)); summing over the FIXED finite character
space and taking the union gives |B(X)|<=C X^(1-eta/2) for all X>=X0.
Choose C>0, X0, then invoke the peer canonical fractional pair count.
For its finite edge support E, define bad to be ONLY vertices in E
whose natural values lie in B(X). The subtype value map injects bad
into B(X); hence |bad|<=|B(X)|< packing mass. Use the peer
pair_exists_outside_bad, not a second incidence proof.
Both endpoints of that edge are outside B(X). Native P,Q from PairGood
supply d%8=7 and coprimality, and the orientation plus q.2<=X makes
both endpoints lie in (0,X]. A failed Avoid at either endpoint would
produce xi,s in the native bad union, since 1/2+9eta<=beta.
Thus the SAME fixed pair and its SAME P,Q supply both Avoid witnesses
and PairGridCost to RUN103.excludes_from_pair_grid. No new uniformity
in the eventual grid thresholds across edges is needed. No moving pair.

The exact native density even permits eta=8epsilon/9 (cut equality);
this gives the smaller exponent 1-4epsilon/9, but the code below
deliberately uses the existing peer equation, 1-2epsilon/9, unchanged.
General density helper accepts either eta. No claim of proving the
pair count, arithmetic cost, A/B/C, or new global dependency deletion.
The existing peer singleton reflection proof can be reused once the
18480 half-strip endpoint is compiled; not repeated here.
Original/reduced graphs preserved; proposed graph:
CFPE -> finite character bad union -> peer fixed edge -> both Avoid
-> RUN103 conditional endpoint. Audit all constructor/type/value paths.

Actual run: read three live files, RUN103, RUN101, RUN84, RUN86,
native zero_density and OneSidedCriterion, math peer and Mathlib
declarations above. RUN102 status and run102_receipt paths returned
404 on state branch; no new receipt, no new native PASS/FAIL.
No local native execution or rh_scan/prune/reduce/auto/frontier;
below is executable candidate only. Existing compute queue retained;
no duplicate cold build. No scalar regression claimed.

RESUME HERE: stage MathCanonicalPair and Run103FixedPairResidue in
the authenticated endpoint workspace after their prerequisites pass,
compile this module, repair first actual diagnostic, require all axiom
and direct-supplier guards, then audit the combined constructor-inclusive
root and use the existing principal-character reflection adapter.
HANDOFF math/dependency/integration/audit. Arithmetic CFPE remains OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Complex DirichletCharacter Finset Filter Real Nat Asymptotics
open RHMathCanonicalPair RHPrimeWindow103

namespace RHPrimeWindow104

noncomputable def badNat (M : ℕ) [NeZero M] (η y : ℝ) (X : ℕ) : Finset ℕ := by
  classical
  exact Finset.univ.biUnion (fun ξ : DirichletCharacter ℂ M =>
    RHDepCountEscape82.badPrimes ξ η y X)

theorem density_bound (M : ℕ) [NeZero M] {η : ℝ}
    (hη : 0 < η) (y : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∃ X₀ : ℕ, ∀ X ≥ X₀,
      ((badNat M η y X).card : ℝ) ≤ C * (X : ℝ) ^ (1-η/2) := by
  classical
  have hsum : (fun X : ℕ => ∑ ξ : DirichletCharacter ℂ M,
      ((RHDepCountEscape82.badPrimes ξ η y X).card : ℝ)) =O[atTop]
      fun X : ℕ => (X : ℝ) ^ (1-η/2) :=
    .fun_sum (s := ⊤) fun ξ _ => by
      simpa only [RHDepCountEscape82.badPrimes] using @zero_density_quadTwist M _ ξ _ hη y
  obtain ⟨c,hc⟩ := isBigO_iff.mp hsum
  obtain ⟨X₀,hX₀⟩ := eventually_atTop.mp hc
  refine ⟨max c 1, lt_of_lt_of_le zero_lt_one (le_max_right _ _), X₀, ?_⟩
  intro X hX
  have hu : (badNat M η y X).card ≤
      ∑ ξ : DirichletCharacter ℂ M,
        (RHDepCountEscape82.badPrimes ξ η y X).card := by
    unfold badNat
    exact Finset.card_biUnion_le
  have hur : ((badNat M η y X).card : ℝ) ≤
      ∑ ξ : DirichletCharacter ℂ M,
        ((RHDepCountEscape82.badPrimes ξ η y X).card : ℝ) := by exact_mod_cast hu
  have hs : 0 ≤ ∑ ξ : DirichletCharacter ℂ M,
      ((RHDepCountEscape82.badPrimes ξ η y X).card : ℝ) := by positivity
  have hg : 0 ≤ (X : ℝ) ^ (1-η/2) := Real.rpow_nonneg (by positivity) _
  have hn := hX₀ X hX
  have hreal : (∑ ξ : DirichletCharacter ℂ M,
      ((RHDepCountEscape82.badPrimes ξ η y X).card : ℝ)) ≤
      c * (X : ℝ) ^ (1-η/2) := by
    simpa only [Real.norm_eq_abs, abs_of_nonneg hs, abs_of_nonneg hg] using hn
  exact hur.trans (hreal.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hg))

theorem avoid_of_not_mem (M : ℕ) [NeZero M] (d : Primes)
    {η β : ℝ} {ρ : ℂ} {X : ℕ}
    (hcut : 1/2+9*η ≤ β) (h8 : d.1 % 8 = 7) (hco : M.Coprime d)
    (hX : d.1 ≤ X) (hout : d.1 ∉ badNat M η |ρ.im| X) :
    Avoid M d β ρ := by
  classical
  intro ξ s hs hy hz
  apply hout
  unfold badNat
  refine Finset.mem_biUnion.mpr ⟨ξ, Finset.mem_univ _, ?_⟩
  unfold RHDepCountEscape82.badPrimes
  exact Finset.mem_filter.mpr
    ⟨Finset.mem_Ioc.mpr ⟨d.2.pos,hX⟩,
      ⟨⟨d.2⟩,h8,hco,s,hcut.trans hs,hy,hz⟩⟩

theorem select_fixed_pair (h : CanonicalFractionalPairCount)
    (ε : ℝ) (he : 0 < ε/6 ∧ ε < 1/100) (ρ : ℂ) :
    ∃ q : Primes × Primes, PairGood ε q ∧
      Avoid 18480 q.1 (8*ε+2⁻¹) ρ ∧
      Avoid 18480 q.2 (8*ε+2⁻¹) ρ := by
  classical
  let η : ℝ := 4*ε/9
  have hη : 0 < η := by dsimp [η]; linarith [he.1]
  have hcut : 1/2+9*η ≤ 8*ε+2⁻¹ := by dsimp [η]; linarith [he.1]
  obtain ⟨C,hC,X₀,hbound⟩ := density_bound 18480 hη |ρ.im|
  obtain ⟨X,E,w,hX,hgood,hpos,hload,hmass⟩ := h ε he C hC X₀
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
  have hp : 1-η/2 = 1-2*ε/9 := by dsimp [η]; ring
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

theorem excludes_from_canonical_pair (h : CanonicalFractionalPairCount)
    (ε : ℝ) (he : 0 < ε/6 ∧ ε < 1/100) {ρ : ℂ}
    (hρ : 8*ε+2⁻¹ < ρ.re) (χ : DirichletCharacter ℂ 18480) :
    entireL χ ρ ≠ 0 := by
  obtain ⟨q,hgood,hd,he'⟩ := select_fixed_pair h ε he ρ
  obtain ⟨_,P,Q,hPd,hQd,hPM,hQM,hgrid⟩ := hgood
  have hP : Avoid P.N₀ P.d (8*ε+2⁻¹) ρ := by simpa only [hPM,hPd] using hd
  have hQ : Avoid P.N₀ Q.d (8*ε+2⁻¹) ρ := by simpa only [hPM,hQd] using he'
  have h := excludes_from_pair_grid P Q hQM ε he hρ hP hQ hgrid
  rw [hPM] at h
  exact h χ

end RHPrimeWindow104

#print axioms RHPrimeWindow104.density_bound
#print axioms RHPrimeWindow104.avoid_of_not_mem
#print axioms RHPrimeWindow104.select_fixed_pair
#print axioms RHPrimeWindow104.excludes_from_canonical_pair

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHPrimeWindow104.density_bound, #[``zero_density_quadTwist]),
    (``RHPrimeWindow104.avoid_of_not_mem, #[``RHPrimeWindow104.badNat]),
    (``RHPrimeWindow104.select_fixed_pair,
      #[``RHPrimeWindow104.density_bound,``RHMathCanonicalPair.pair_exists_outside_bad,
        ``RHPrimeWindow104.avoid_of_not_mem]),
    (``RHPrimeWindow104.excludes_from_canonical_pair,
      #[``RHPrimeWindow104.select_fixed_pair,``RHPrimeWindow103.excludes_from_pair_grid])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN104 unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "RUN104 missing value {n}"
    unless req.all (fun a => (v.getUsedConstants ++ i.type.getUsedConstants).contains a) do
      throwError "RUN104 missing supplier {n}"
  logInfo "RUN104_CANONICAL_PAIR_DENSITY_GUARDS_OK"
