import New.Endgame.LongForms
import Lean

/-!
# RUN94 — direct relative chain height, not an absolute CostsSquares package
28 November 2026. Dependency lane. SOURCE-MATCHED human derivation and
PREPARED Lean declarations; no new native verification or RH closure.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current ONE_EQUATION_MISSION (c894234c49cf82dac100631755fe71fc01127a7b),
LIVE_PROOF_SPINE (506b7eff35b209c869626443c054e635c799a3d9),
LIVE_OBLIGATIONS (e517e448ae42f472c3aded1033299db1d18fba82),
all five linked URT checkpoints, SWARM, AGENTS, HANDOFF, continuity,
research state/log/protocol start sections and CI summary. Recent peer
commits 2cd2c0a2 coefficient-only Selmer, b4ff7264 kernel inference,
1800c70f direct nonzero, 670ec998 live SCC, c20959b9 integration.
RUN50 a8648047c3fae9f6eff952becb995879ca26a60c already combined the
absolute factor witness; do not repeat it. RUN93 mean route rejected.
No duplicate relative-only split found in inspected peer material.

Verified baseline read from immutable state commit
8cf590a71ded71a5ebd00fbdea29d6fa45c39427:
compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
audit-5.json (blob d37774def985d483a16867f2a034044b61da829c):
REFERENCE_CLOSURE_AND_AXIOM_AGREEMENT, 207825 nodes, 8747620 edges,
242200 extra structural edges, zero missing/bodyMissing/unresolved,
three Lean/collector axioms, sorryAx false. six_root_comparison.json
(blob 5bd15b64a5b166d36a60433f6058b9c767e68722) confirms original
A/B/C suppliers still present, human_assembly_verified=false.
Run 46167991747 job and step statuses independently read. Baseline
is a checked alternate native endpoint using original suppliers,
not an independent human proof. No new audit claimed.

## Dynamic local search (actual source, no static node-count claim)
At the C junction, inspect both original direct calls to
volume_iota_eq_prod_liftVolume. Branch A: use direct injectivity for
nonzero. Peer 1800c70f already prepared it; recompute remaining
resistance: the reciprocal height still requires factorization.
Branch B: share the absolute c as in RUN50. No new cut; backtrack.
Branch C: inspect the body of RowVolume for the construction of c.
Its nonconstant factors split into an actual triangle cost witness
κ, an independent common scalar q, and a conductor power N(ϑ)^l.
This changes the frontier: only the relative κ ratio has a
nontrivial height budget. The q factor cancels exactly, and the
conductor factor has norm one at the fit embedding. Therefore
select a relative-height consumer; it need not first prove a
general CostsSquares bound for the normalized absolute c.
Branch D: drop the conductor factor at arbitrary primes. Rejected:
N=2, l=d=1 multiplies the squared ratio by 1/4, whose 2-adic
norm is 4, not 1. Retain the actual IsFitFamily constraint.
Merge states only for the SAME D, θ, fit proof o and lift indices.
No graph mutation/retirement: none of the new declarations has
passed kernel or terminal reachability audit. No claim of O(N)
mathematical discovery. Shared live graph and baseline unchanged.

## Exact source dependencies
New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88:
volume_iota_eq_prod_liftVolume, normDet_sq_eq_pow_mul_det.
New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05:
heightLe_volume_ratio_sq, integral_forms_long.
New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1:
heightLe_liftVolume_ratio.
New/Exchange/ChainNorms.lean 81063837780f8c2663c14fba08a403b82adaa49e:
stdLevelIndex_lastResLevel_eq, inner_iotaAtLevel, iotaAtLevel_injective.
New/Exchange/TriangleNorms.lean 7fbffde1546ee8fb2cf919567908a89a7c80de07:
IsTriangle.inner_weightedChain_eq gives κ and M(m*m,κ).
New/Exchange/CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d:
CostsSquares, card_𝔪, CostsSquares.mul,
CostsSquares.of_norm_sq_eq_mul_card_zpow.
New/Exchange/TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4:
IsFitFamily.heightLe_of_eq_zpow_mul.
New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518:
HeightLe.mono, .prod, .pow, .mul.
GoodFormTransfer retains common Hecke/Rallis operator, trace-derived
determinant equality, equality of dimensions; no claim to replace these.

## Human deduction
Write d=D.rowDim, L=D.logB*D.budget, H=D.mainHeight,
Z(v)=D.𝔷 v, λ_j(v)=D.liftVolume v j, N(v)=v.levelNorm.
The native factorization proof explicitly constructs
 c(v)=κ(v) * ((prod_i C_i/A_i.succ)*WeylCard*γ*card(𝔪(v,0))^l).
The functions A_i,C_i, WeylCard and γ are independent of v, by
the actual choose! and level-index theorem in RowVolume.
Put their product q, use card_𝔪 at e=0 and N(1)=1.
The precise intermediate output of the same argument, before the
zero-cost normalization wrapper, is
  Z(v) != 0,
  Z(v)=|κ(v) q N(v)^l|^d prod_j λ_j(v),
  CostsSquares(m*m,κ).
This retains triangle descent, common Hecke determinants, level-index
formula, row injectivity, all dimensions and the same fit family.
For d>0, nonzero Z forces κ(v), q and all λ_j(v) nonzero.
For d=0, every scalar factor to exponent zero is 1 and the
λ_j(v) are still nonzero; no κ or q cancellation is needed.
Thus for all d, directly in the complex field (positive real norm
squares are embedded in it),
  Z(1)^2/Z(θ_i)^2 =
      N(θ_i)^(-2*l*d)
      * (prod_j λ_j(1)/λ_j(θ_i))^2
      * ((|κ(θ_i)/κ(1)|^2)^(-1))^d.
The native CostsSquares bound on κ at this fit family is <=2L
by the exact same HasLogBound inequality in LongForms.
The individual lift heights sum to <=d(L-H) by the native
budget/mainHeight normalization. Multiplying their squares and
κ's inverse norm-square to power d gives height
   2d(L-H)+2dL=2d(2L-H).
The factor N(θ_i)^(-2*l*d) is a unit at i by IsFitFamily.
Apply the native heightLe_of_eq_zpow_mul directly to this
relative identity. It only needs a zpow witness when the target
is nonzero, not a globally normalized absolute coefficient.
This proves the same reciprocal-height inequality conditional on
the retained native geometric suppliers.

Old direct source path:
heightLe_volume_ratio_sq -> volume_iota_eq_prod_liftVolume
 -> CostsSquares.mul + CostsSquares.of_norm_sq_eq_mul_card_zpow
 -> triangle + level index + trace transfer.
Proposed path: heightLe_volume_ratio_sq -> split factor witness
 -> triangle + level index + trace transfer; relative identity ->
heightLe_of_eq_zpow_mul. The two general cost-package edges are
not needed for this human derivation, but may survive transitively
via other calls. The split witness still gives an absolute equation
as a convenient audit bridge; the next step can replace its output
by a directly normalized Gram ratio. No graph savings asserted.
The level-index calculation and trace transfer remain genuine.
This is a weaker sufficient consumer interface, NOT an unconditional
replacement for A/B/C or a new mathematical proof of RH.

## Actual exact model regression (local Python, no Lean/lake on PATH)
Reproduce:
    from fractions import Fraction as F
    from itertools import product
    def v(n,p):
        assert n>0
        k=0
        while n%p==0: n//=p; k+=1
        return k
    def val(x,p): return v(x.numerator,p)-v(x.denominator,p)
    checks=unit=nonunit=0
    for d,l,N,a,b,q,u,w in product((1,2,3),range(-2,3),
        (1,2,3,5,6,10),(F(1,2),F(3),F(5,7)),
        (F(2,3),F(5),F(7,11)),(F(2),F(3,7)),
        (F(3,2),F(7)),(F(2),F(11,3))):
        z0=(a*q)**d*u**2
        z1=(b*q*F(N)**(2*l))**d*w**2
        raw=(a/b)**d*(u/w)**2
        actual=z0/z1
        assert actual==F(N)**(-2*l*d)*raw
        checks+=1
        for p in (2,3,5,7,11):
            if N%p:
                assert val(actual,p)==val(raw,p); unit+=1
            elif l:
                assert val(actual,p)!=val(raw,p); nonunit+=1
    print(checks,unit,nonunit)
Actual stdout: 6480 24840 6048. Tests cover signed exponents,
arbitrary positive rational squared norms and local units, not
the actual infinite-dimensional theta construction, Lean or RH.
No native rh_scan/prune/reduce/auto/frontier executed in this run.
Preserve original/reduced graphs and axiom evidence.

RESUME HERE: in the retained authenticated RUN109 workspace,
replay dep94_split_volume_factor and dep94_relative_height_consumer,
then formalize the displayed exact zpow identity from the split
witness (including d=0) and compare the resulting full reciprocal
height theorem's exact type to Data.heightLe_volume_ratio_sq.
Only after the constructor-inclusive terminal audit may the old
factorization branch be retired. HANDOFF integration/kernel/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fint LinearMap Module Real Submodule LevelPlaces.LevelForm

/-- Source body split BEFORE packaging the independent scalar's zero cost.
Prepared; the original proof's determinant calculations are retained. -/
lemma Data.dep94_split_volume_factor {P} (D : Data P) :
    ∃ κ : D.MFoldTwist → ℂ, D.CostsSquares (D.m * D.m) κ ∧
      ∃ (q : ℂ) (l : ℤ), ∀ ϑ, D.𝔷 ϑ ≠ 0 ∧
        D.𝔷 ϑ = ‖κ ϑ * (q * (Nat.card (D.𝔪 ϑ 0).ResRing : ℂ) ^ l)‖ ^ D.rowDim *
          ∏ j ∈ Icc 1 D.m, D.liftVolume ϑ j := by
  choose! A n H using (@auxLift_injective_and_hasSum_inner _ D ⟨·, ·⟩)
  choose! C _ g using D.hasSum_inner_triLift false
  choose! p e e' using fun (ϑ : D.MFoldTwist) i h ↦
    D.exists_common_hecke_rallis (ϑ.pow _) _ (a' := _ * (D.auxPair ϑ 1).gramFactor)
    (V := D.spaceY 0) (fun _ ↦ (g i h ϑ · _)) (H (i + 1) (by simpa) _).2
  choose _ k _ t K using (exists_isTriangle ..).choose_spec.inner_weightedChain_eq rfl
    (fun ϑ i ↦ C i • D.heckeOnGood _ _)
    (fun i h ϑ x ↦ (e ϑ i h x ·.1 |>.trans (inner_smul_right ..).symm)) _ _ (zero_add _)
  refine D.stdLevelIndex_lastResLevel_eq.elim fun γ ⟨l, H⟩ ↦
    ⟨_, k, (∏ i : Fin D.m, C i / A i.succ) *
      Nat.card (WeylIndex (D.Y D.m) D.columnsY) * γ, l,
      fun ϑ ↦ ⟨by simp [Data.𝔷, ker_eq_bot, normDet_eq_zero_iff_ker_ne_bot],
        prod_Ico_add' (D.liftVolume ϑ) 0 _ 1 ▸ ?_⟩⟩
  obtain ⟨L, Z⟩ := fun i ↦ congr((‖$(normDet_sq_eq_pow_mul_det (goodLift ..)
    (D.heckeOnGood _ _) fun _ _ ↦ e' ϑ _ (Fin.isLt i) ..)‖ : ℂ)),
    congr((‖$(normDet_sq_eq_pow_mul_det (D.Θ ϑ) _ fun x y ↦ by
      erw [inner_iotaAtLevel, K, ← mul_assoc]; rfl)‖ : ℂ))
  simp [Data.𝔷, liftVolume, prod_range, D.det_heckeOnGood_eq
    (hasRigidLabels_spaceW _ ⟨_, _⟩) D.hasRigidLabels_spaceY_zero,
    ← D.finrank_rows_eq_finrank_goodForms ⟨_, _⟩, *] at L Z ⊢
  simp [*, univ.prod_pow, div_pow, prod_eq_zero_iff, div_eq_iff, mul_div,
    div_mul_eq_mul_div, eq_div_iff]; ring

/-- The reciprocal-height consumer needs only relative equality modulo the
actual fit conductor, not CostsSquares for an absolutely normalized c.
The relative zpow premise is explicit until formalized from the split. -/
lemma Data.dep94_relative_height_consumer {P} {D : Data P}
    {θ} (o : D.IsFitFamily θ) {κ : D.MFoldTwist → ℂ}
    (K : D.CostsSquares (D.m * D.m) κ)
    (rel : ∀ ι : PrimePadicIso,
      D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2 ≠ 0 →
      ∃ k : ℤ, D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2 =
        (θ ι).levelNorm ^ k *
          (((∏ j ∈ Icc 1 D.m, fun ι ↦ D.liftVolume 1 j /
            D.liftVolume (θ ι) j) ^ 2) *
            ((fun ι ↦ (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹) ^ D.rowDim)) ι) :
    HeightLe (2 * D.rowDim * (2 * (D.logB * D.budget) - D.mainHeight))
      (fun ι ↦ D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2) := by
  have lifts : HeightLe (D.rowDim * (D.logB * D.budget - D.mainHeight))
      (∏ j ∈ Icc 1 D.m, fun ι ↦ D.liftVolume 1 j / D.liftVolume (θ ι) j) :=
    (HeightLe.prod fun j h ↦ by exact heightLe_liftVolume_ratio o ⟨j, mem_Icc.1 h⟩).mono
      (by simp [mainHeight]; field_simp [(HasLogBound.pos D).ne']; rfl) fun _ ↦ le_rfl
  have consts : HeightLe (2 * (D.logB * D.budget))
      (fun ι ↦ (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹) :=
    (K θ o).mono (by simpa using D.le_of_hasLogBound) (by
       intro ι
       simp only [Complex.ofReal_pow] <;> exact le_rfl)
  exact o.heightLe_of_eq_zpow_mul ((lifts.pow 2).mul (consts.pow D.rowDim))
    (by grind) rel

open Lean in
run_cmd do
  for n in #[``Data.dep94_split_volume_factor, ``Data.dep94_relative_height_consumer] do
    let c ← getConstInfo n
    let some v := c.value? (allowOpaque := true) | throwError "missing proof"
    let ds := v.getUsedConstants
    if ds.contains ``Data.volume_iota_eq_prod_liftVolume ||
      ds.contains ``Data.heightLe_volume_ratio_sq ||
      ds.contains ``Data.CostsSquares.mul ||
      ds.contains ``Data.CostsSquares.of_norm_sq_eq_mul_card_zpow then
      throwError "DEP94 unexpected old direct supplier {n}"
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "DEP94 unexpected axiom {n}"
  logInfo "DEP94_DIRECT_GUARDS_OK"

#print axioms Data.dep94_split_volume_factor
#print axioms Data.dep94_relative_height_consumer
