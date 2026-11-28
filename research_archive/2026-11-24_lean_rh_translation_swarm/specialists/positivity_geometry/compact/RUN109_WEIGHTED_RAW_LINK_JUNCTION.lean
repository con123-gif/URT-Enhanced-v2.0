import New.Filling.Moments

/-!
# RUN109 — direct weighted raw link-energy junction (B3)
28 November 2026. Source-matched human argument and raw native candidate PREPARED,
NOT compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
506b7eff35b209c869626443c054e635c799a3d9, ledger
e517e448ae42f472c3aded1033299db1d18fba82, AGENTS, SWARM, HANDOFF, EXPANSION,
all five mandatory URT checkpoints and peers 5b537ab5, fadbb9cb, 098161cf.
RUN108 f177eeb3 is the exact starting local good weight. Native endpoint
46167991747 receipt a8b088f03046dd180861e4427697af3b38b1697a read again:
terminal and graph exits zero, standard three axioms, human_assembly_verified=false,
full_RH_replay=false. Preserve original graph and all other suppliers.

## Dynamic branches
1. Try deriving weighted good energy from empty-mask energy alone. Rejected:
   RUN108 weights can exceed 1 at identity, and local goodness does not yield
   positive type when used as a multiplier. Peer tensor criterion 5b537ab5
   has the same weight issue. Do not conflate its different weight with W_loc.
2. Follow raw source before the crude energy conversion. Moments lines 121–182
   prove a link-energy bound, not a positivity assertion; restriction to
   a local good cell preserves the nonnegative block sum and the chart witness.
   This opens a direct route: extract the raw supplier rather than invoke
   energy_fixingSet_le. Resistance becomes the exact block/sieve proof plus
   one finite aggregate, not the family of final sharp energy lemmas.
3. After crude conversion, recompute the budget: geometric series absorbs
   every prefix cost, including terminal. Thus no order averaging is required
   for the actual empty-mask caller (although averaging entire inequalities
   remains valid). Merge only identical prefix masks AND vector labels AND
   local-good set, with the same S and admissibility hypotheses. No pointwise
   order selection. No proof-body edge retired pending native terminal audit.

## Actual source interfaces and raw proof
Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444, energy_fixingSet_le lines 105–182;
SchurTest.lean bcb1fd28783bdeb4d0e3c7d83559d0ef99cecdea (energy, linkEnergy);
CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18 (fixingSet);
FiniteSystem.lean 1c169e04852f767f1d1a0140448d902c16dd04e7;
CrudeEnergy.lean da67bf862a4c5e72ab6a81a7dfb462545cd8833f.
Put x=b^-4, u=b^-9, h=b^(-6k), E=mainEnergy, nu=unipCovolume.
For each proper prefix mask B and fixed tuple of nonzero fixer labels D,
the native raw goal is
  linkEnergy_cut({termDisc != 0}, fixingSet B D, all links)/nu^2
       <= (1+x) E h^|B|.
The original proof after line 120 establishes precisely this by finite
nonnegative sums, coset amplitude limits, local chart, sum_blocks_le_topKernel,
exists_finite_sieveSystem B D, sieve and packet/Gram normalization.
The candidate below isolates that proof body, unmodified after the raw
goal starts. Its type and local instance need native elaboration. This is
a source-matched extraction, not an independent derivation of primitive
sieve bounds. For full mask the link set is empty. Retain all arithmetic
and analytic hypotheses.

## Direct aggregate arithmetic estimate at local good cells
Use RUN108 notation d=1-c, t=K/d, a=|initial mask A|, f=remaining places.
Choose ANY single order of remaining places. For j<f let B_j include A
and the first j places. Let lambda range over independent uniform allowed
labels at these j places (both directions, nonzero vectors, original
initial D fixed); pi_j(lambda) is its probability. Let Omega(j,lambda)
be simultaneous fixation at B_j AND good at the next place w_j.
It is a subset of native fixingSet B_j D_lambda because B_j is proper
and w_j witnesses all leading minors nonzero. Use the SAME data.
Define L(j,lambda) as its normalized cut, nonzero-discriminant link energy
(all links retained); E(j,lambda) its full energy. Then exact finite
expansion of P_j gives
  sum_s e(s) I(s) P_j(s) H_wj(s) = sum_lambda pi_j(lambda) E(j,lambda).
No cross terms are lost: e(s)=energy(amplitudeSum univ){s}, by finite
sum additivity in SchurTest, and link energy is nonnegative termwise.

Take weights alpha(j,lambda)=t^j*pi_j(lambda)/d, C(j,lambda)=E*h^(a+j).
Set Btot=sum alpha*C=(E*h^a/d)*sum_{j<f}(th)^j.
Apply the native raw proof with local good restriction: every block in
Omega also lies in fixingSet, hence the same chart witness and intermediate
subgroup apply. Restriction can alternatively be justified by monotonicity
of the nonnegative raw link sum in Omega. The finite block bound, limits
and S.sieve normalization above therefore give L(j,lambda)<=(1+x)C.
Sum these with alpha>=0 to establish the single aggregate raw bound
  sum alpha*L <= (1+x) Btot.
Equivalently one may sum the finite block inequalities with alpha BEFORE
taking limits: finitely many labels, finite test sets, choose common
sufficiently large cutoffs and intersect the eventual constraints.
No independence of different group components or common sieve kernel.
This step uses the original raw block proof, NOT energy_fixingSet_le.
It does not yet simplify that primitive raw proof or prove the stronger
claim that a single unweighted sieve invocation suffices.

For each Omega, apply CrudeEnergy.energy_le_of_linkEnergy_le using
w=L(j,lambda), C=C(j,lambda), T=univ, X=q^|B_j|, R=univ.
L finite by the raw bound, so conversion to a nonnegative real is valid
(nu>0). All fixing and C hypotheses survive restriction from the actual
Moments wrapper; the omitted-link hypothesis is vacuous for R=univ.
Thus E(j,lambda)<=(1+x)^2 L(j,lambda)+x^3 C(j,lambda).
Summing FIRST, not using individual final sharp energy estimates, yields
  sum_s e(s)I(s) [sum_{j<f} t^j P_j(s) H_wj(s)/d]
      <= ((1+x)^3+x^3) Btot.
Same bound holds for W_loc by averaging entire orders. This establishes
RUN108's weighted arithmetic criterion from the retained raw supplier.
For f=0 only the terminal crude estimate is used. No new sharp
intermediate energy hypothesis. The aggregate raw premise is strictly
weaker than a family of individual raw estimates (two equal weights and
L/C=3/2,1/2 with target 1 demonstrate this).

## One final arithmetic junction
RUN108 c<=2u, Kh<=u, d>0. Hence th=Kh/d<1,
  Btot <= E*h^a/(d-Kh) <= E*h^a/(1-3u).
The terminal full-mask proof 5b537ab5 gives t^f M_f<=x^3 E*h^a.
For b>=1000, 0<x<=1/16, 0<=u<=x/16.
Then (1+x)^3+x^3<=1+4x (since 3x+2x^2<=1),
and (1+5x)(1-3u)>=1+4x (since 3u(1+5x)<=x).
So weighted proper energy <=(1+5x)E*h^a, in particular
<= (1+9x-x^3)E*h^a, the exact RUN108 target.
With terminal, total <=(1+6x)E*h^a<= (1+9x)E*h^a.
All signs and the f=0 case retained. This is a conditional human
reassembly of B3 using native raw and crude suppliers, not a proof of
the primitive raw arithmetic estimates or a new independent RH proof.

## Actual tests
CPython Fraction: 2304 exact geometric/terminal budget checks, b=1000,
1001,2000,10000; f=1..8; a=0..3; c in {0,u,2u}, Kh in {0,u/2,u}.
One strict aggregate-premise control. Local Lean/lake absent; no native
rh_scan/prune/reduce/auto/frontier or replacement axiom/graph execution.
Source body anchor checks and identical source slice enforced by connector.
No proof discovery complexity claim. No changes to live ledger or
protected workflows.

RESUME HERE: compile raw_linkEnergy_fixingSet_run109 in the authenticated
warm Moments environment, inspecting its precise elaborated type and
Side.cut instance; then transport through the weighted junction at the
actual empty-mask Fits caller. If extraction fails, preserve original
proof and inspect the native generated raw goal, do not duplicate cold
builds. Keep original terminal and graph until constructor-inclusive
comparison passes. HANDOFF Landau / integration / audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Module Classical Complex EuclideanSpace Finset Fint Fintype InnerProductSpace Matrix
  MeasureTheory IntegralPlace Real Matrix.Module

namespace Filling

section Raw
attribute [local instance high] Side.cut

variable {E} [Field E] [CMType E]

/-- Source extraction candidate: raw cut link-energy only. -/
lemma raw_linkEnergy_fixingSet_run109 [WeilData E] {𝔰} {S : Filling E 𝔰}
    [S.IsAdmissible] Sg D :
  linkEnergy (S := S) (Set.univ ∩ {γ | S.termDisc γ ≠ 0}) (fixingSet Sg D)
    {_Λ | Sg ≠ univ} ≤
    ENNReal.ofReal (((1 + (S.b ^ 4)⁻¹) * (S.b ^ (6 * 𝔰.k))⁻¹ ^ #Sg *
      S.mainEnergy) * S.unipCovolume ^ 2) := S.of_size_bounds (by
  intros
  set y : ℝ := (S.b ^ (6 * 𝔰.k))⁻¹ ^ #Sg
  obtain ⟨⟨x, u, e⟩, a, c⟩ := exists_nonneg_add_of_le S.thousand_le_b, S.ϱ_le_k,
    S.card_chosenPlaces 0 ▸ Sg.card_le_univ
  have hy : S.tailScale ^ 20 * S.besselEnergy ≤ y * S.mainEnergy := by
    grw [← IsAdmissible.besselEnergy_le]; simp [y, field]; grw [c, pow_mul _ 4 6,
      tailScale_pow_four]; ring_nf; rfl; bound
  simp_rw [linkEnergy, Set.univ_inter, ← ENNReal.tsum_prod]
  refine (tsum_subtype_support _).ge.trans (ENNReal.summable.tsum_le_of_sum_le fun F ↦ ?_)
  choose t σ n ht L H H' using fun j : F ↦ S.exists_hasSum_cosetAmplitude (j.1.2 ∘ sq_eq_zero_iff.2
    ∘ enorm_eq_zero.2) fun _ ⟨k, r, f⟩ l e ↦ j.1.1.2.2.1.2.2.elim j.1.1.2.2.2.2 fun ⟨w, z⟩ ↦ z l (by
    erw [← r, leadingMinor, submatrix_submatrix, ← map_splitGram_latMiddle (reduceAt _),
      ← Matrix.map_mul, submatrix_map,
      ← RingHom.map_det, Subtype.ext (((Ô E).subtype.map_det _).trans _), map_zero]
    erw [RingHom.mapMatrix_apply, ← submatrix_map, Matrix.map_mul, map_splitGram_latMiddle,
      ← submatrix_submatrix, ← frameGram, congr(frameGram _ ($f).1.1), frameGram_termPosition,
      submatrix_map, ← RingHom.map_det]; simpa)
  simp (disch := bound) only [← ofReal_norm, ← ENNReal.ofReal_pow, ← F.sum_coe_sort,
    ← ENNReal.ofReal_sum_of_nonneg]; gcongr; cases' hk : 𝔰.k with k; omega
  let r := (∏ v, √𝔰.openCellConst * ∏ a : Fin 𝔰.n,
    S.frameScaleSq v a ^ (k + 2 * a.rev)) / Fintype.card S.BesselCoord
  have c0 := 𝔰.openCellConst_pos; choose τ hτ using (Real.range_exp.ge <| S.frameScaleSq_pos · ·)
  refine le_of_tendsto_of_frequently (tendsto_finsetSum _ fun j _ ↦ (H j).norm.pow 2)
    (Filter.frequently_atTop.2 fun A ↦ let T₀ := A.biUnion univ.image ∪ univ.image t
    ⟨univ.map (.arrowCongrRight (.subtype (· ∈ T₀))), fun p h ↦ mem_map.2 ⟨(⟨p ·, by grind⟩),
    by simp, rfl⟩, le_of_mul_le_mul_left (a := r ^ 2) ?_ (by simp [r, ← hτ]; positivity)⟩)
  apply le_of_tendsto_of_frequently ((tendsto_finsetSum _ fun j _ ↦ (tendsto_finsetSum _ fun p _ ↦
    H' j p).norm.pow 2).const_mul _) ((S.exists_places_integralOff T₀).mp (.mono _ _)); rotate_right
  rintro T (o : ∀ i j, _ ∧ _) ⟨_, h₀, g, hT⟩; obtain ⟨P, G, hG⟩ := S.exists_isFillingLevel T
  obtain ⟨Y, hm, K⟩ := hG.exists_finite_sieveSystem Sg D
  apply ((Filter.Eventually.all fun i ↦ hG.sum_blocks_le_topKernel hT (j := {j // t j = t i}) _ (ht
    · |>.1) (fun j ↦ (ht j).2.1.trans congr($(j.2))) (ht i).2.2.1 (fun j ↦ hm (n j) (by simp [ht]))
    (o i · |>.1) ⟨i, rfl⟩ («π» := .cut) _ _ (o i · |>.2)
    ).exists_mem_basis_of_smallSets Metric.nhds_basis_closedBall).elim
  rintro ε ⟨p, M⟩; let V := IsUltrametricDist.closedBall_openAddSubgroup (LocProd T) p
  apply ((mul_le_mul_of_nonneg_left (S.sieve T h₀ g.1 (K V (isCompact_closedBall ..))
    le_sup_right) _).trans _).trans'
  · rw [mul_sum, ← sum_fiberwise_of_maps_to fun i ↦ mem_image_of_mem t, re_sum, mul_sum]
    use sum_le_sum (forall_mem_image.2 fun i _ ↦ by
      simpa only [← sum_subtype_eq_sum_filter, ht, subtype_univ, Subtype.prop (p := (t · = _)),
        sum_map, Nat.not_succ_le_self] using! M i ⟨V.2, isCompact_closedBall .., zero_mem V⟩)
  · unfold packetConst siegelConst; positivity
  · obtain D := ‹0 ≤ S.mainEnergy›, S.besselDegree_pos, volÔ_ne_zero (E := E)
    simp [prod_range]
    grw [← besselDegree, prod_comm, IsAdmissible.packetConst_mul_mass_le, ← sq_sqrt c0.le,
      (?_ : (1 + _) ^ _ ≤ 1 + S.b⁻¹ ^ 9), ← c]
    simp only [y, frameScaleProd, hk, pow_add, prod_mul_distrib, prod_pow, fieldLe, ← e, inv_pow,
      ← hτ, card_univ, prod_const, Fin.val_rev, Nat.succ_sub_succ, pow_mul]
    clear * - u D; rw [← sub_nonneg]; ring_nf; positivity
    grw [add_comm, add_one_le_exp, ← Real.exp_nat_mul, S.f_le_b, Real.exp_bound' _ _ one_pos] <;>
      simp [field] <;> bound
  intro i j l e; ext <;> simp only [ht, by simpa [ht] using e]; swap
  · -- the correlation integrals of the product vector are the products of the local ones
    intro i j; ext
    rw [Finset.prod_congr rfl fun v _ ↦
      (S.besselSys v).band_limits.2 _ ((ht j).1.ratToInf_mem_unitriangularOn v) _ _ ?_ ?_]
    simp_rw [normCorrelation, gram_apply, inner_smul_left_eq_smul, inner_smul_right_eq_smul,
      real_smul]
    simp only [inner, besselFn, besselCorrelation, Pi.mul_apply, Pi.inv_apply, star_def,
      prod_univ_sum, ratToInf_weylElem_mul, prod_mul_distrib, ← map_prod, sum_prod_type,
      ← integral_fintype_prod_volume_eq_prod, ← ofReal_prod]; rfl'
    repeat simp [ht, frameScaleSq, padTuple, unitOrOne, j.2]
  · intro i p
    simp [frameScaleSq.eq_1 S _ 𝔰.ϱ, div_pow, div_mul_eq_mul_div, div_sub_one, -one_div, hk,
      mul_add, unitOrOne, ↓Fin.prod_univ_castSucc, mul_pow, abs_of_pos, pow_add, Fin.rev_castSucc,
      padTuple, prod_pow, prod_range, (S.frameScaleSq_pos ..).ne', Level.headDensity,
      P.md_evalPlaces_rpow_half (h₀ _ (p _).2), @prod_comm (Fin 𝔰.ϱ), prod_eq_zero_iff, field]
    simp [sqrt_eq_rpow, rpow_pow_comm, finsetProd_rpow, ((ht i).2.2.1 _).le, prod_nonneg]
  simp [↓Filter.eventually_all, eventually_isIntegralOff, -Filter.eventually_atTop])

end Raw
end Filling

#print axioms Filling.raw_linkEnergy_fixingSet_run109

namespace RHPositivityRun109
open Finset

/-- Aggregate conversion: individual sharp link bounds not assumed. -/
theorem aggregate_crude {ι : Type*} [Fintype ι] (a L C E : ι → ℝ) (x : ℝ)
    (ha : ∀ i, 0 ≤ a i)
    (hc : ∀ i, E i ≤ (1+x)^2 * L i + x^3 * C i)
    (hL : ∑ i, a i * L i ≤ (1+x) * (∑ i, a i * C i)) :
    ∑ i, a i * E i ≤ ((1+x)^3+x^3) * (∑ i, a i * C i) := by
  classical
  calc
    ∑ i, a i * E i ≤ ∑ i, a i * ((1+x)^2 * L i + x^3 * C i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hc i) (ha i)
    _ = (1+x)^2 * (∑ i, a i * L i) + x^3 * (∑ i, a i * C i) := by
      simp only [mul_add, sum_add_distrib, mul_sum]
      congr 1 <;> apply sum_congr rfl <;> intro i hi <;> ring
    _ ≤ (1+x)^2 * ((1+x) * (∑ i, a i * C i)) + x^3 * (∑ i, a i * C i) :=
      add_le_add_right (mul_le_mul_of_nonneg_left hL (sq_nonneg _)) _
    _ = _ := by ring

end RHPositivityRun109
#print axioms RHPositivityRun109.aggregate_crude

/-
PYTHON_BEGIN
from fractions import Fraction as F
from itertools import product
checks=0
for b,f,a in product([1000,1001,2000,10000],range(1,9),range(4)):
 x=F(1,b**4); u=F(1,b**9); h=F(1,b**12); E=F(7,3)
 for c,kh in product([F(0),u,2*u],[F(0),u/2,u]):
  d=1-c; t=kh/(d*h); base=E*h**a
  B=sum((t*h)**j for j in range(f))*base/d
  assert B<=base/(d-kh)<=base/(1-3*u)
  assert ((1+x)**3+x**3)*B+x**3*base<=(1+9*x)*base
  checks+=2
assert (F(3,2)+F(1,2))/2==1 and F(3,2)>1
print(f'{checks} exact budget checks; 1 strict premise-weakening control')
PYTHON_END
-/
