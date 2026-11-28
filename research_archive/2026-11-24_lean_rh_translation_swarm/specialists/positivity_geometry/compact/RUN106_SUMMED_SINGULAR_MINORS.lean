import New.Heights.OneDeterminant

/-!
# RUN106 — direct summed singular-minor estimate, compact positivity lane
28 November 2026. SOURCE-MATCHED human derivation and PREPARED native
certificate, not compiled. Credit Alpöge, Sernau, Anthropic collaborators and
Claude. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS/SWARM/HANDOFF/EXPANSION, RUN105, recent Math singleton energy,
Landau RUN106, acceleration RUN105 and integration conditioned-energy slack.
Do not duplicate their B4/real/shell callers.

## Actual new verification of earlier result
State compute/rh-compact-b3-convex-diagnostic-repair-20261128/status.json
blob ed870eb6e3c7b8dcdcc441bdbf786b5a1d3bf0c9, run 46156636026.
Read outputs/convex_receipt.json blob 643ccacc82627dd9e9ea803b58d930a542f8aacd,
actual convex_compile.log blob 652ecbd83d498c63fd24547c31fbc309afd24f09,
original_callers.log 26a595d50641c2109b504e6a6a28b4fdae5d7499, negative log
73fa2920b7af96cbbb658ee5732656fd8676d7c7.
Compiler exit 0 in 4.88 s; norm_mix_le, convexSystem and
commonTopLabels_weighted each have precisely propext, Classical.choice,
Quot.sound. Two original probes SieveSystem.pi and SieveSystem.step_sum
same axioms, compiler exit 0; negative control exit 1 with unsolved False.
Candidate blob 7a94f8513bafd132918a737c9f8135230d7ba458, generated
7b9f42f179b9ec2cb73221d83e61fc64c66caa7d. Both earlier errors repaired.
This is an actual local supplier PASS, not a caller replacement, full
graph audit, B3 closure, human assembly or RH. The direct-sum fallback
remains the preferred minimal human exposition.
Peer FixedLines run 46144613635 status blob 6fc928a0b3f00d702fe1d4b52eb858ffbcedc4a3
exists; do not duplicate its accepted restricted-depth route.

## New exact source bridge
Compact OneDeterminant.lean blob 329f004f845b9e2becc896419c8594e82dfef0a6
card_mul_sum_det_le, and Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444
lines 226-258. Expanded SAME commit grh/src/New/Spanning/SecondMoment/
PositiveType.lean blob 2832d7465ef520ca8c216616ff2ca4e25c746e1c exposes
the compact proof's four hidden Fourier/tensor primitives. Port them,
rather than inventing a second Cauchy-Schwarz proof. The expanded uniform
lemma uses both stabilizer masses <= Y; here retain their exact values.
Compact LevelBridge.lean e2d344c09aa5a8da8707dc49b49f407005ddc487
idOrInvAdjoint, EichlerFlag.lean 3da2606a049a092719b779802cb8ead3af7141ce
frameImage_mulVec, CrudeBoundDefs.lean 0ba0d2532b14c414b9032466b79e10d4d60c3d18
vectorFixer and fixingSet. No Main/RH import.

Let pi be the actual finite GL representation, q the field order, r
the ambient dimension, Theta >= 0 with Gram u(a), M=sum Theta.
Write F_1(x), F_0(z) for actual contragredient/ordinary fixer masses.
The source tensor norms square to |G| F_b, the cross inner product
equals |G|/q^(r/2) times the character sum. Hence exactly
  Re sum_s psi(x dot pi(s)z) Theta(s)
      <= q^(r/2) (F_1(x)+F_0(z))/2.                  (PAIR)
No uniform Y or max over vectors needed. For leading minor order l,
put x=A_1^l y and z=A_0^l v. Average over v and sum over y.
The two axes cost at most 2M; on the remaining pairs use PAIR. Each
nonzero direction appears q^l-1 times, divided by q^l; discarding this
factor <=1 yields, DIRECTLY with the native determinant predicate,
  q mass{det B_l=0}
      <= 2M + q^(r/2)/2 sum_(b,v!=0) F_b^l(v).     (DET-AVG)
This counts the left kernel by orthogonality, and singular matrices
have >=q kernel vectors. Unlike RUN105, it does not introduce the
auxiliary projective-nullity count a_w or divide by q-1.

Exact nesting: A_0^l=P I_l and A_1^l=J P I_l, P the full frame
coordinate embedding, J the invertible split Gram. For true side
g^(-T) J P I_l v = J P I_l v iff
J^(-1) g^(-T) J P I_l v = P I_l v; exactly vectorFixer, not setwise
line preservation. Padding I_l is injective and maps nonzero to
nonzero. Thus each sum is bounded by the full-frame nonzero sum.
At a place with n=rho+1 minor orders, q^-1 times the sum of DET-AVG
gives the following direct union bound for the bad minors:
  mass{some leading minor zero at w}
      <= (2n/q) M + K sum_s Theta(s) p_w(s),
  K = n q^(r/2) (q^n-1)/q,
  p_w = [sum_(b,v!=0) 1_nativeFix(w,b,v)]/[2(q^n-1)].
This uses the same or smaller K as RUN105 and c=2n/q<=2b^-9.
No assumption of independence or equality of distributions. The
same bound holds for arbitrary nonnegative positive-type mass already
conditioned on any original mask A.

## Direct native arithmetic closure of the conditional recursion
Use exactly the original energy_fixingSet_le in Moments lines 105ff
(or its later accepted restricted-depth replacement at its actual
caller), not an asserted new sharp arithmetic estimate. Denote
delta=b^-4, h=b^(-6k), E=mainEnergy>=0, a=|A|, f=#places outside A.
At each remaining prefix j, T_j=Theta times product of its p_w
is positive type by the genuine subgroup orbit tensors. Let M_j=sum
T_j. Expanding the prefix as a convex sum of actual fixers, use
hB on each such support intersect good; each summand is bounded by
C h^(a+j), C=(1-delta)(1+9delta)E, by energy_fixingSet_le. At FULL
mask the same original energy bound applies to all the support,
since fixingSet(univ,D) imposes no good condition. No separate
b^-12 full-mask lemma needed in this presentation.
For j<f choose next place w; outside the global good set, a minor
at w vanishes, so with c=2n/q:
  (1-c)M_j <= C h^(a+j) + K M_(j+1).
At full mask M_f<=C h^(a+f). Normalize all M_j by h^(a+j)>0.
Take their finite maximum N. If reached before f, then
  (1-c-Kh)N <= C;
if reached at f, N<=C and the same inequality follows by N>=0.
Native q in [b^10,b^11], n<=b, k>=2000n, r=k+2rho+1 imply
n+r/2<=.501k and K h<=n q^(n+r/2-1) b^(-6k)
<= b^(-.489k) <= b^-9; so c+K h<=3b^-9<=delta.
Therefore N <= (1+9delta)E, proving the exact original
sum_le_of_positive_type conclusion for EVERY A, including E=0 and f=0.
Only finite maximum over prefixes, not over vector directions.
This joins RUN105 to the exact original caller without a new
UF-AVG hypothesis, common cutoff, convex system, sharp full-mask
tail or numerical optimization. It retains the native arithmetic
supplier and all its local/global/real/finite estimates. It is NOT
a derivation of that arithmetic supplier from weaker axioms, not a
global dependency deletion or independent RH proof.

## Executed exact checks
Local CPython Fraction finite regressions, q=2,3,5, GL(2), four
nonnegative positive-type weights, four ordered frames including
J=[[1,1],[1,0]], ambient dim 2. Exact real character check q=2,3
(1,-1 or 1,-1/2). Counts: pair 388, conjugation bridge 12456,
singular 96, union 48, setwise-fixation negative controls 2:
12990 assertions total. Identity and J are finite test models only,
not actual arithmetic data. Reproduction script is at end.
No local lean/lake, no new native rh_scan/prune/reduce/auto/frontier,
no new axiom or graph verdict for this file. Existing accepted graphs
and unresolved suppliers preserved. The following code is a
source-matched port candidate with exact two-mass proof and a
finite-sum caller; review elaboration against the compact imports.

RESUME HERE: in the existing authenticated compact Moments cache,
compile this file with lake env lean, capture both new axiom reports
and compare compact vs expanded helper names; then use the actual
native prefix embedding and inverse-adjoint bridge to replace the
determinant call in sum_le_of_positive_type, retaining the original
arithmetic energy supplier and complete original/reduced graph.
Do not start another cold build. HANDOFF Landau / integration / audit.
RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open scoped BigOperators
open InnerProductSpace Finset EuclideanSpace Complex Matrix WithLp Fintype AddChar

namespace RHPositivityRun106

variable {G H k n m : Type*} [Group G] [Fintype G] [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  [Field k] [Fintype n] [DecidableEq n] [Fintype m] {u : G → H}

/-- If the inner product of two families of vectors indexed by a finite group `G` has the form
`⟪u a, v b⟫ = f (a⁻¹ * b)`, then `⟪∑ a, u a, ∑ a, v a⟫ = |G| · ∑ s, f s`. -/
lemma inner_sum_sum_eq_card_mul {v : G → H} (f : G → ℂ)
    (h : ∀ a b : G, ⟪u a, v b⟫_ℂ = f (a⁻¹ * b)) :
    ⟪∑ a : G, u a, ∑ a : G, v a⟫_ℂ = Fintype.card G * ∑ s : G, f s := by
  -- For each `a` the map `b ↦ a⁻¹ * b` is a bijection of `G`.
  have h_row (a : G) : ⟪u a, ∑ b : G, v b⟫_ℂ = ∑ s : G, f s := by
    simpa [inner_sum, h] using (Group.mulLeft_bijective a⁻¹).sum_comp f
  rw [sum_inner]
  simp [h_row]

/-- Let `Θ` be of positive type, `Θ (a⁻¹ * b) = ⟪u a, u b⟫`, let `ρ` be a matrix representation of
`G`, and let `c` be an orthonormal family indexed by the vectors of `kⁿ`. Then the squared norm of
`∑ a, c (ρ a x) ⊗ u a` is `|G|` times the sum of `Θ` over the `s` with `ρ s` fixing `x`. -/
lemma norm_sq_sum_tmul_eq_card_mul_sum [DecidableEq k] {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E] (ρ : G →* GL n k) {Θ : G → ℝ}
    (hu : ∀ a b : G, ⟪u a, u b⟫_ℂ = Θ (a⁻¹ * b)) {c : (n → k) → E} (hc : Orthonormal ℂ c)
    (x : n → k) :
    ‖∑ a : G, c (ρ a • x) ⊗ₜ[ℂ] u a‖ ^ 2 = Fintype.card G * ∑ s : G with x = ρ s • x, Θ s := by
  let f (s : G) : ℝ := if x = ρ s • x then Θ s else 0
  have h_inner (a b : G) :
      ⟪c (ρ a • x) ⊗ₜ[ℂ] u a, c (ρ b • x) ⊗ₜ[ℂ] u b⟫_ℂ = f (a⁻¹ * b) := by
    simp [f, hu, orthonormal_iff_ite.1 hc, apply_ite ofReal, mul_smul, eq_inv_smul_iff]
  rw [norm_sq_eq_re_inner (𝕜 := ℂ), inner_sum_sum_eq_card_mul (fun s ↦ f s) h_inner, sum_filter]
  simp [f]

/-- Orthogonality of characters as a mean: for a primitive additive character `ψ` of a finite field,
the mean of `ψ (z ⬝ᵥ x)` over `x` is `1` if `z = 0` and `0` otherwise. -/
lemma expect_addChar_dotProduct [DecidableEq m] [Fintype k] [DecidableEq k] {ψ : AddChar k ℂ}
    (hψ : ψ.IsPrimitive) (z : m → k) :
    𝔼 x : m → k, ψ (z ⬝ᵥ x) = if z = 0 then 1 else 0 := by
  simp [Fintype.expect_eq_sum_div_card, sum_addChar_dotProduct hψ, ite_div]

/-- For a primitive additive character `ψ` of a finite field with `q` elements, the functions
`ζ ↦ ψ (-x ⬝ᵥ ζ) / √(q ^ |n|)`, one for each `x : kⁿ`, are orthonormal. -/
lemma orthonormal_addChar_div_sqrt [Fintype k] [DecidableEq k] {ψ : AddChar k ℂ}
    (hψ : ψ.IsPrimitive) :
    Orthonormal ℂ fun x : n → k ↦ (toLp 2 fun ζ : n → k ↦
      ψ (-x ⬝ᵥ ζ) / √((Fintype.card k : ℝ) ^ Fintype.card n) : EuclideanSpace ℂ (n → k)) := by
  rw [orthonormal_iff_ite]
  intro x y
  have h_mul (ζ : n → k) :
      ψ (-(y ⬝ᵥ ζ)) * starRingEnd ℂ (ψ (-(x ⬝ᵥ ζ))) = ψ ((x - y) ⬝ᵥ ζ) := by
    rw [← map_neg_eq_conj, ← map_add_eq_mul, sub_dotProduct, neg_neg, neg_add_eq_sub]
  -- The character sum is `q ^ |n|` for `x = y` and `0` otherwise.
  have h_sum : ∑ ζ : n → k, ψ (-(y ⬝ᵥ ζ)) * starRingEnd ℂ (ψ (-(x ⬝ᵥ ζ))) =
      if x = y then (Fintype.card k : ℂ) ^ Fintype.card n else 0 := by
    simp [h_mul, sum_addChar_dotProduct hψ, sub_eq_zero, -sub_dotProduct]
  simp [PiLp.inner_apply, div_mul_div_comm, ← ofReal_mul, ← sum_div, h_sum, ite_div]

/-- For an additive character `ψ`, the inner product of the function
`ζ ↦ ψ (-((gᵀ)⁻¹ x) ⬝ᵥ ζ) / r` with the indicator of `g' z` is `ψ (x ⬝ᵥ g⁻¹ g' z) / r`. -/
lemma inner_addChar_invTranspose_smul_single [Fintype k] [DecidableEq k] (ψ : AddChar k ℂ)
    (r : ℝ) (g g' : GL n k) (x z : n → k) :
    ⟪(toLp 2 fun ζ : n → k ↦ ψ (-((invTransposeGL g • x) ⬝ᵥ ζ)) / r : EuclideanSpace ℂ (n → k)),
      EuclideanSpace.single (g' • z) (1 : ℂ)⟫_ℂ = ψ (x ⬝ᵥ (g⁻¹ * g') • z) / r := by
  have h_dot : (invTransposeGL g • x) ⬝ᵥ (g' • z) = x ⬝ᵥ (g⁻¹ * g') • z := by
    simp [invTransposeGL, transposeGL, Units.smul_def, mulVec_transpose, dotProduct_mulVec,
      vecMul_vecMul]
  simp [EuclideanSpace.inner_single_right, ← map_neg_eq_conj, h_dot]

lemma re_sum_addChar_dotProduct_pair_le [Fintype k] [DecidableEq k] {ψ : AddChar k ℂ}
    (hψ : ψ.IsPrimitive) (π : G →* GL n k) {Θ : G → ℝ}
    (hu : ∀ a b : G, ⟪u a, u b⟫_ℂ = Θ (a⁻¹ * b)) (x z : n → k) :
    (∑ s : G, ψ (x ⬝ᵥ (π s • z)) * Θ s).re ≤
      √((Fintype.card k : ℝ) ^ Fintype.card n) *
        ((∑ s : G with x = invTransposeGL (π s) • x, Θ s) +
         (∑ s : G with z = π s • z, Θ s)) / 2 := by
  -- Up to the factor `r / |G|` the sum is an inner product `⟪X₁, X₀⟫`, and
  -- `2 ‖X₁‖ ‖X₀‖ ≤ ‖X₁‖² + ‖X₀‖²`, where the squares are `|G|` times the masses of the stabilisers.
  set r : ℝ := √((card k : ℝ) ^ card n)
  let π' : G →* GL n k := invTransposeGL.toMonoidHom.comp π
  let c (v : n → k) : EuclideanSpace ℂ (n → k) := toLp 2 fun ζ ↦ ψ (-v ⬝ᵥ ζ) / r
  let e (v : n → k) : EuclideanSpace ℂ (n → k) := EuclideanSpace.single v 1
  have hc : Orthonormal ℂ c := orthonormal_addChar_div_sqrt hψ
  have he : Orthonormal ℂ e := orthonormal_single
  let X₁ : TensorProduct ℂ (EuclideanSpace ℂ (n → k)) H := ∑ a, c (π' a • x) ⊗ₜ[ℂ] u a
  let X₀ : TensorProduct ℂ (EuclideanSpace ℂ (n → k)) H := ∑ a, e (π a • z) ⊗ₜ[ℂ] u a
  let w (s : G) : ℂ := ψ (x ⬝ᵥ (π s • z)) * Θ s / r
  have h_inner (a b : G) :
      ⟪c (π' a • x) ⊗ₜ[ℂ] u a, e (π b • z) ⊗ₜ[ℂ] u b⟫_ℂ = w (a⁻¹ * b) := by
    simp [c, e, π', w, hu, inner_addChar_invTranspose_smul_single, div_mul_eq_mul_div]
  have h_X : ⟪X₁, X₀⟫_ℂ = card G * ∑ s, w s := inner_sum_sum_eq_card_mul w h_inner
  have hX₁ : ‖X₁‖ ^ 2 = card G * ∑ s : G with x = invTransposeGL (π s) • x, Θ s := by
    simpa [X₁, π'] using norm_sq_sum_tmul_eq_card_mul_sum π' hu hc x
  have hX₀ : ‖X₀‖ ^ 2 = card G * ∑ s : G with z = π s • z, Θ s := by
    simpa [X₀] using norm_sq_sum_tmul_eq_card_mul_sum π hu he z
  have h_cs : 2 * (⟪X₁, X₀⟫_ℂ).re ≤ ‖X₁‖ ^ 2 + ‖X₀‖ ^ 2 := by
    have h_re : (⟪X₁, X₀⟫_ℂ).re ≤ ‖X₁‖ * ‖X₀‖ := re_inner_le_norm (𝕜 := ℂ) X₁ X₀
    linarith [two_mul_le_add_sq ‖X₁‖ ‖X₀‖]
  have hr_pos : 0 < r := by positivity
  calc (∑ s, ψ (x ⬝ᵥ (π s • z)) * Θ s).re
      = r * (2 * (⟪X₁, X₀⟫_ℂ).re / card G) / 2 := by simp [h_X, w, ← sum_div, field]
    _ ≤ r * ((‖X₁‖ ^ 2 + ‖X₀‖ ^ 2) / card G) / 2 := by gcongr
    _ = r * ((∑ s : G with x = invTransposeGL (π s) • x, Θ s) +
        (∑ s : G with z = π s • z, Θ s)) / 2 := by rw [hX₁, hX₀]; field

lemma card_le_card_filter_vecMul_eq_zero [DecidableEq m] [Fintype k] [DecidableEq k]
    {Z : Matrix m m k} (hZ : Z.det = 0) : Fintype.card k ≤ #{y : m → k | y ᵥ* Z = 0} := by
  -- The kernel holds the `q` multiples of some `y ≠ 0`.
  obtain ⟨y, hy, hyZ⟩ : ∃ y : m → k, y ≠ 0 ∧ y ᵥ* Z = 0 := exists_vecMul_eq_zero_iff.2 hZ
  exact card_le_card_of_injOn (fun t : k ↦ t • y) (by simp [smul_vecMul, hyZ])
    (smul_left_injective k hy).injOn

/-- The singular-minor estimate with separately summable nonnegative direction bounds.
Zero-vector bounds may be set to zero: the axes are covered by the first term. -/
lemma card_mul_sum_det_averaged_le [DecidableEq m] [Fintype k] [DecidableEq k]
    (π : G →* GL n k) (A₀ A₁ : Matrix n m k) {Θ : G → ℝ}
    (hΘ : ∀ s : G, 0 ≤ Θ s)
    (hu : ∀ a b : G, ⟪u a, u b⟫_ℂ = Θ (a⁻¹ * b))
    (Y₀ Y₁ : (m → k) → ℝ) (hY₀ : ∀ v, 0 ≤ Y₀ v) (hY₁ : ∀ v, 0 ≤ Y₁ v)
    (h_fix₀ : ∀ v : m → k, v ≠ 0 → ∑ s : G with A₀ *ᵥ v = π s • A₀ *ᵥ v, Θ s ≤ Y₀ v)
    (h_fix₁ : ∀ v : m → k, v ≠ 0 →
      ∑ s : G with A₁ *ᵥ v = invTransposeGL (π s) • A₁ *ᵥ v, Θ s ≤ Y₁ v) :
    Fintype.card k * ∑ s : G with (A₁ᵀ * (π s).val * A₀).det = 0, Θ s ≤
      2 * ∑ s : G, Θ s +
        √((Fintype.card k : ℝ) ^ Fintype.card n) *
          ((∑ y : m → k, Y₁ y) + (∑ v : m → k, Y₀ v)) / 2 := by
  obtain ⟨ψ, hψ⟩ : ∃ ψ : AddChar k ℂ, ψ.IsPrimitive :=
    ⟨_, FiniteField.primitiveChar_to_Complex_isPrimitive k⟩
  set r : ℝ := √((card k : ℝ) ^ card n)
  let Z (s : G) : Matrix m m k := A₁ᵀ * (π s).val * A₀
  let W (y v : m → k) (s : G) : ℂ := ψ (y ᵥ* Z s ⬝ᵥ v) * Θ s
  have off_axes (y v : m → k) (hy : y ≠ 0) (hv : v ≠ 0) :
      (∑ s, W y v s).re ≤ r * (Y₁ y + Y₀ v) / 2 := by
    have h_dot (s : G) : y ᵥ* Z s ⬝ᵥ v = (A₁ *ᵥ y) ⬝ᵥ (π s • A₀ *ᵥ v) := by
      simp [Z, Units.smul_def, dotProduct_mulVec, ← vecMul_vecMul, vecMul_transpose]
    simp only [W, h_dot]
    apply (re_sum_addChar_dotProduct_pair_le hψ π hu (A₁ *ᵥ y) (A₀ *ᵥ v)).trans
    exact div_le_div_of_nonneg_right
      (mul_le_mul_of_nonneg_left (add_le_add (h_fix₁ y hy) (h_fix₀ v hv)) (by positivity))
      (by norm_num)
  have on_axes (y v : m → k) (h : y = 0 ∨ v = 0) : (∑ s, W y v s).re = ∑ s, Θ s := by
    rcases h with rfl | rfl <;> simp [W]
  have h_total : 0 ≤ ∑ s, Θ s := sum_nonneg fun s _ ↦ hΘ s
  have term_le (y v : m → k) : (∑ s, W y v s).re ≤
      (if y = 0 then ∑ s, Θ s else 0) + (if v = 0 then ∑ s, Θ s else 0) +
        r * (Y₁ y + Y₀ v) / 2 := by
    have h_budget : 0 ≤ r * (Y₁ y + Y₀ v) / 2 :=
      div_nonneg (mul_nonneg (by positivity) (add_nonneg (hY₁ y) (hY₀ v))) (by norm_num)
    by_cases hy : y = 0 <;> by_cases hv : v = 0
    · rw [on_axes y v (.inl hy), if_pos hy, if_pos hv]; linarith
    · rw [on_axes y v (.inl hy), if_pos hy, if_neg hv]; linarith
    · rw [on_axes y v (.inr hv), if_neg hy, if_pos hv]; linarith
    · simpa [hy, hv] using off_axes y v hy hv
  have mean_eq (y : m → k) : 𝔼 v : m → k, (∑ s, W y v s).re = ∑ s with y ᵥ* Z s = 0, Θ s := by
    rw [← re_expect, expect_sum_comm]
    simp [W, ← expect_mul, expect_addChar_dotProduct hψ, sum_filter, apply_ite Complex.re]
  calc card k * ∑ s with (Z s).det = 0, Θ s
      ≤ ∑ s, #{y | y ᵥ* Z s = 0} * Θ s := by
        rw [mul_sum, sum_filter]
        gcongr with s
        split_ifs with hs
        · exact mul_le_mul_of_nonneg_right (mod_cast card_le_card_filter_vecMul_eq_zero hs) (hΘ s)
        · exact mul_nonneg (Nat.cast_nonneg _) (hΘ s)
    _ = ∑ y : m → k, ∑ s with y ᵥ* Z s = 0, Θ s := by
      simp only [sum_filter, natCast_card_filter, sum_mul, boole_mul]
      exact sum_comm
    _ = ∑ y : m → k, 𝔼 v : m → k, (∑ s, W y v s).re := by simp only [mean_eq]
    _ ≤ ∑ y : m → k, 𝔼 v : m → k,
        ((if y = 0 then ∑ s, Θ s else 0) + (if v = 0 then ∑ s, Θ s else 0) +
          r * (Y₁ y + Y₀ v) / 2) :=
      sum_le_sum fun y _ ↦ expect_le_expect fun v _ ↦ term_le y v
    _ = 2 * ∑ s, Θ s + r * ((∑ y : m → k, Y₁ y) + (∑ v : m → k, Y₀ v)) / 2 := by
      simp [expect, NNRat.smul_def, mul_add, add_div, sum_add_distrib, ← mul_sum, ← sum_div, field]
      <;> ring

end RHPositivityRun106

#print axioms RHPositivityRun106.re_sum_addChar_dotProduct_pair_le
#print axioms RHPositivityRun106.card_mul_sum_det_averaged_le

/-
REPRODUCE (extract Python between markers and run python3):
PYTHON_BEGIN
from itertools import product
from fractions import Fraction as Q
checks = dict(pair=0, bridge=0, singular=0, union=0, negative=0)
for q in (2,3,5):
    zero=(0,0); e=(1,0)
    def det(a): return (a[0]*a[3]-a[1]*a[2])%q
    def mv(a,v): return ((a[0]*v[0]+a[1]*v[1])%q,(a[2]*v[0]+a[3]*v[1])%q)
    def mm(a,b): return tuple((a[2*i]*b[j]+a[2*i+1]*b[2+j])%q for i in range(2) for j in range(2))
    def tr(a): return (a[0],a[2],a[1],a[3])
    def inv(a): return tuple(x*pow(det(a),-1,q)%q for x in (a[3],-a[1],-a[2],a[0]))
    def dot(x,y): return sum(a*b for a,b in zip(x,y))%q
    I=(1,0,0,1); J=(1,1,1,0)
    G=[a for a in product(range(q),repeat=4) if det(a)]
    V=list(product(range(q),repeat=2)); Vnz=[v for v in V if v!=zero]
    IT={g:tr(inv(g)) for g in G}
    weights=[[1 for g in G], [int(g==I) for g in G], [int(mv(g,e)==e) for g in G], [sum(mv(g,v)==v for v in V)**2 for g in G]]
    for g in G:
        jadj=mm(mm(inv(J),IT[g]),J)
        for v in V:
            assert (mv(jadj,v)==v)==(mv(IT[g],mv(J,v))==mv(J,v)); checks['bridge']+=1
    if q in (2,3):
        def cosine(t): return Q(1) if t==0 else Q(-1) if q==2 else Q(-1,2)
        for T in weights:
            f0={v:sum(t for g,t in zip(G,T) if mv(g,v)==v) for v in V}
            f1={v:sum(t for g,t in zip(G,T) if mv(IT[g],v)==v) for v in V}
            for x,z in product(V,repeat=2):
                a=sum(t*cosine(dot(x,mv(g,z))) for g,t in zip(G,T))
                assert a<=Q(q,2)*(f1[x]+f0[z]); checks['pair']+=1
    for T in weights:
        M=sum(T)
        for A0,A1 in [(I,I),(I,J),(J,I),(J,J)]:
            def fixer_mass(b,v):
                a = A1 if b else A0
                x=mv(a,v)
                return sum(t for g,t in zip(G,T) if mv(IT[g] if b else g,x)==x)
            Bs=[mm(mm(tr(A1),g),A0) for g in G]
            masses=[]
            for l in (1,2):
                W=[v for v in Vnz if l==2 or v[1]==0]
                F=sum(fixer_mass(b,v) for b in (0,1) for v in W)
                bad=sum(t for B,t in zip(Bs,T) if (B[0]==0 if l==1 else det(B)==0))
                assert q*bad<=2*M+Q(q,2)*F; checks['singular']+=1
                masses.append(F)
            assert masses[0]<=masses[1]
            bad=sum(t for B,t in zip(Bs,T) if B[0]==0 or det(B)==0)
            p_mass=Q(masses[1],2*(q*q-1))
            assert bad<=Q(4,q)*M+2*(q*q-1)*p_mass; checks['union']+=1
    if q>2:
        g=(2,0,0,1)
        assert mv(g,e)!=e and mv(g,e)==(2,0);checks['negative']+=1
print(checks, 'total',sum(checks.values()))
PYTHON_END
-/
