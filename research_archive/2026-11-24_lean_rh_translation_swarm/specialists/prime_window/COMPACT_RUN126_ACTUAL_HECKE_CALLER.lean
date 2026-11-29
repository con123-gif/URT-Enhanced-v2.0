import Run120BadBlock

/- RUN126 sprint A1 actual caller stage — 29 Nov 2026.
PREPARED, NOT compiled. Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Source ElementaryDivisors.lean blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307; ColumnLattices.lean
4a9b69675ffb6de2569fdf497b3e585a76ba4c91; ModuleIndex.lean
214cc116f97852925f444db42bfa36cf563af508.

Read latest mission 1bcc460bf4a9049ab7897dba26b610ab463236ec, spine
9c4e8f6d9a02b1c4a73cde02429a00f5456a6850, ledger
b76b7a4508a3af7e67b54d734aa0f1bc97860158, five URT checkpoints,
RUN125 and actual receipts. RUN109 still PASS (46167991747).
RUN123 receipt e2b5dde3a42708f040ba88ad247992e767316ebd: 10 helpers
accepted, Smith timeout 124, no original pairing replacement. Accepted
Run120BadBlock source b6c67578c55d0c74d36f3c794fd8c70d94d942cc
read from state branch. RUN132 actual status 0d0e63982cc5d25d85f5a9dc1f5aa4412b019b7b
ERROR, bounded retry status e90e8727653c4211f256acc4e8c6b0c32d15f47b
ERROR, run 46250348943; integration owns these, do not duplicate.

Adaptive choice: keep original ambient Smith as fallback; reject repeating
the timed-out transformed congruence; use RUN125's unchanged congruence
and actual column-basis transport. After matching exact HasType consumer,
observe it only needs a^d z^l, not stronger a^(d-l) z^l. Thus use
d_i=a*(if bad then z else 1), t_i=a/q_i on good, zero on bad,
b_i=a on bad, zero on good. Then diag(d)=diag(q)diag(t)+z diag(b),
det(K diag(d) K^-1)=a^d z^l EXACTLY, avoiding complement subtraction
and the final divisibility proof. This is a caller-specific simplification
of RUN125, not a new index theorem variant. The same bad subtype supplies
rank. Work over the residue field for the dimension bound from RQ=1:
the mapped Q is injective with mapped R left inverse, hence |E|<=|D|.
All original mathematical premises retained. Only nonzero a is needed
at actual caller since a=T.w^e and T.w_ne_zero. No change to general
original of_pairing or any baseline proof.

The candidate below stages all these facts and copies the actual complete
HasType body with exactly one call substitution and one nonzero proof.
Connector source preflight: both original call anchors unique; reversal
of the two substitutions plus theorem renaming reproduces the original
caller byte-for-byte (after trimming terminal whitespace). No Lean run
or new graph audit executed here. Bounded elaboration markers intended
to identify precise remaining problems. No general O(N) proof discovery.
-/

/-!
RUN127 manager-coordinated A1 repair, 29 Nov 2026 11:18 GMT.
Current mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; manager board
cfc5bc886eebd65012297d4ae3a37c27c9881fee; spine b8b2afb75df1a135ebc0b308a5a0a83948ff35a8;
ledger 988c99e73d30c8da4e87b468418cc86ec383961f. Read five URT checkpoints.
Prior candidate b1c2daaf171c10479bd9df41a3dfccaf32a7913b archived at
RUN126 commit; actual run 46251980030, compiler log 738e85f958aa2618efad94980c8202168a18c9e1,
receipt 0f79db95895908e6d28c9d7e527a0dda74454ec8: helper/rank/bad-block true,
actual caller false (exit 1), original pairing replacement and terminal audit false.
RUN109 jobs re-read: three successes. No new native execution here.

Adaptive route: first failure whnf at original line 61:54. Instead of
increasing heartbeats or replacing Smith/rank, fix the module and target
explicitly (IndexDvd O,V, typed target, separate determinant and containment
proofs). Native ModuleIndex blob 214cc116f97852925f444db42bfa36cf563af508:
IndexDvd.of_det_dvd takes det divisibility and map containment; no new premise.
Use exact identity W = AP + zC before norms/indices; on v its image is
A(Pv)+zCv, hence containment and exact consumed determinant a^d z^l.
The receipt already identifies two independent later obstructions. Repair
ValuationRing.cond by destructing the actual existential witness followed
by the disjunction (pinned Mathlib ValuationRing.lean blob
06809c58f30db819564c1619970e1752c6adb822, lines 57–67); equality orientations
are reversed for the Dvd constructor. On the bad subtype, the second case
is contradictory. Then prove J0 I0=1 by the singleton summand i.val;
all other terms vanish and subtype equality is equivalent to value equality.
This avoids blanket simp over the matrix product. Same contexts and theorem
statements, unchanged rank supplier and downstream HasType body/guards.
No new assumptions; no O(N) general search claim. Typed repair is prepared,
NOT Lean verified. Other recorded errors (inverse association, residue
mulVec direction, embedding theorem, product count, ambiguous span) remain
in the queue; do not infer they disappeared. Recompute resistance after
first authenticated receipt. No job registered by this lane per manager.
RESUME HERE: integration/manager stage the revised source under existing
RUN126 caller protocol and check first diagnostic at typed IndexDvd;
if it succeeds check valuation witness and J0I0, then address the first
remaining diagnostic without revisiting accepted Run120BadBlock. Preserve
all previous receipts, exact HasType type and terminal guard. Human A1 open.
-/

/- RUN128 manager-coordinated continuation, 29 November 2026.
No new replay receipt for RUN127 observed in current manager/ledger; RUN126
46251980030 still exit 1 (helpers/rank/bad-block accepted, caller false).
Frozen RUN109 run API completed/success re-read. Preserve RUN127 typed
IndexDvd, valuation witness and J0I0 fixes; no new build registration.
Five unique reversible edits address independent recorded RUN126 errors:
(1) explicit middle multiplication Si*S; remove hSSi, whose identifier
occurs once in prior candidate and is not consumed. No global proof pruning.
(2) use forward mulVec_mulVec for nested residue vector (pinned Mathlib
Data/Matrix/Mul.lean: M *ᵥ N *ᵥ v = (M*N)*ᵥ v).
(3) pinned Mathlib Data/Fintype/EquivFin.lean namespace Function.Embedding
supplies nonempty_of_card_le, not Fintype.card_le_iff.mp.
(4) factor determinant BEFORE simp: prod d_i = prod a * prod bad-factor;
Finset.prod_filter and Fintype.card_subtype (pinned Mathlib
Algebra/BigOperators/Group/Finset/Basic.lean and Data/Fintype/Card.lean)
count exactly the SAME bad subtype, no complement subtraction. This holds
for empty E or L and z=0, including empty product. No change to budget.
(5) pin Ideal.mem_span_singleton at actual HasType congruence callback;
New/TwistedHecke/TwistingData.lean defines excessCond via translatesIn
with an Ideal, so Submodule.mem_span_singleton is not the intended lemma.
Actual source preflight: five unique anchors, exact reverse reconstruction;
prior source blob 144850d4fa4233d8f32a9ee59b0425d92bfdd6d1. Pinned Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679;
upstream 72fead102f663d5c7a407964a13dc0cf9d977207. No new native Lean
or dependency-engine execution; all edits are PREPARED, not PASS.
Adaptive route: no new Smith route, no heartbeat increase, use previously
accepted rank, unchanged congruence, and factor exact product in same
context. hSSi is unused in the prepared source only, not a graph deletion.
RESUME HERE: manager/integration stage this exact updated existing caller
in RUN126 authenticated replay; check first typed IndexDvd diagnostic, then
pairing and exact HasType guards. If failure persists, repair first actual
obstruction; do not launch duplicate job. A1 human and terminal audits OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 400000

open Matrix Submodule Pointwise

-- Same diagonal index witness as RUN125, now at exact consumed budget.
theorem run126_index_witness
    {O E : Type*} [CommRing O] [IsDomain O] [ValuationRing O]
    [Fintype E] [DecidableEq E]
    (A K Ki Pi : Matrix E E O) (q t b d : E → O) (z budget : O)
    (hKi : K * Ki = 1) (hIK : Ki * K = 1)
    (hSmith : A * Pi = K * diagonal q)
    (hd : ∀ i, d i = q i * t i + z * b i)
    (hdet : (diagonal d).det = budget) :
    IndexDvd (O := O) (V := E → O) (⊤ : Submodule O (E → O))
      ((Submodule.map A.mulVecLin (⊤ : Submodule O (E → O))) ⊔
        (z • (⊤ : Submodule O (E → O)))) budget := by
  classical
  let W := K * diagonal d * Ki
  let P := Pi * diagonal t * Ki
  let C := K * diagonal b * Ki
  have hdmat : diagonal d = diagonal q * diagonal t + z • diagonal b := by
    ext i j
    by_cases hij : i = j
    · subst j
      simp [Matrix.diagonal_mul, smul_eq_mul, hd]
    · simp [Matrix.diagonal_mul, Matrix.diagonal_apply, hij, smul_eq_mul]
  have hfactor : W = A * P + z • C := by
    dsimp [W, P, C]
    rw [hdmat, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul,
      Matrix.smul_mul]
    simp only [← Matrix.mul_assoc, hSmith]
  have hunit : K.det * Ki.det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hKi
  have hdetW : W.det = budget := by
    dsimp [W]
    rw [Matrix.det_mul, Matrix.det_mul]
    calc
      _ = (K.det * Ki.det) * (diagonal d).det := by ac_rfl
      _ = _ := by rw [hunit, one_mul, hdet]
  have hdetDvd : W.det ∣ budget := by rw [hdetW]
  let target : Submodule O (E → O) :=
    Submodule.map A.mulVecLin (⊤ : Submodule O (E → O)) ⊔
      z • (⊤ : Submodule O (E → O))
  have hcontain : Submodule.map W.mulVecLin (⊤ : Submodule O (E → O)) ≤ target := by
    rintro _ ⟨v, _, rfl⟩
    have hm : A *ᵥ (P *ᵥ v) ∈ Submodule.map A.mulVecLin
        (⊤ : Submodule O (E → O)) := ⟨P *ᵥ v, by simp, rfl⟩
    have hz : z • (C *ᵥ v) ∈ z • (⊤ : Submodule O (E → O)) :=
      Submodule.smul_mem_pointwise_smul _ _ _ (by simp)
    change W *ᵥ v ∈ (Submodule.map A.mulVecLin (⊤ : Submodule O (E → O)) ⊔
      z • (⊤ : Submodule O (E → O)))
    rw [hfactor, Matrix.add_mulVec, Matrix.smul_mulVec, ← Matrix.mulVec_mulVec]
    exact Submodule.add_mem_sup hm hz
  exact IndexDvd.of_det_dvd (A := W) (N := target) hdetDvd hcontain

run_cmd Lean.logInfo "RUN126_INDEX_WITNESS_DONE"

namespace TwistingData
open MvPolynomial Matrix IsLocalRing Function Module PiTensorProduct Finset Fintype Kronecker Equiv
  ClassMean Ideal Pointwise MatMul
variable {N k n W O X E} [NeZero N] [CommRing W] [IsLocalRing W] [CommRing O] [IsDomain O]
  [ValuationRing O] (T : TwistingData N W O) [Fintype X] [Fintype E]
  (Q M : Matrix (X × (ZMod N → Monomials (Fin k) n)) E O) (R β : type_of% Qᵀ)

lemma run126_of_pairing_nonzero (a z : O) {w G B}
    (ha : a ≠ 0) (hR : R * Q = 1) (hw : ¬IsUnit w)
    (h : ∀ i j, a * w ∣ (β * M - a • 1 :) i j)
    (hn : ∀ u v F, Q *ᵥ u - M *ᵥ v = (a * w) • F → ∀ x, F ∘ (x, ·) ∈
      T.translatesIn n G (maximalIdeal O) B) : ∃ l, card E + l ≤
    finrank (ResidueField O) (X → (map (residue O) T).translatesIn n G ⊥ B) ∧
    IndexDvd ⊤ (.map (β * Q).mulVecLin ⊤ ⊔ z • ⊤) (a ^ card E * z ^ l) := by
  classical
  let D := X × (ZMod N → Monomials (Fin k) n)
  obtain ⟨K, _, P, _, q, e⟩ := isValuationPair_top.smith_normal_form (β * Q)
  let L := {i : E // ¬ q i ∣ a}
  let I0 : Matrix E L O := fun i j => if i = j.val then 1 else 0
  let J0 : Matrix L E O := fun i j => if i.val = j then 1 else 0
  have hcdiv (i : L) : a ∣ q i.val := by
    obtain ⟨u, hu | hu⟩ := ValuationRing.cond a (q i.val)
    · exact ⟨u, hu.symm⟩
    · exact (i.property ⟨u, hu.symm⟩).elim
  choose c hc using hcdiv
  have hcu (i : L) : ¬IsUnit (c i) := by
    intro hu
    apply i.property
    obtain ⟨u, hu⟩ := hu
    rw [hc i, ← hu]
    exact ⟨↑u⁻¹, by simp [mul_assoc]⟩
  have hJ0I0 : J0 * I0 = 1 := by
    ext i j
    change (∑ k : E, J0 i k * I0 k j) = (1 : Matrix L L O) i j
    rw [Finset.sum_eq_single i.val]
    · by_cases hij : i = j
      · subst j
        simp [I0, J0, Matrix.one_apply]
      · have hv : i.val ≠ j.val := fun h => hij (Subtype.ext h)
        simp [I0, J0, Matrix.one_apply, hij, hv]
    · intro k _ hk
      simp [J0, Ne.symm hk]
    · simp
  have hJ0q : J0 * diagonal q = a • (diagonal c * J0) := by
    ext i j
    simp only [Matrix.mul_diagonal, Matrix.diagonal_mul, Matrix.smul_apply, smul_eq_mul]
    by_cases hij : i.val = j
    · subst j
      simp [J0, hc]
    · simp [J0, hij]
  have hKK : K.1 * K.2 = (1 : Matrix E E O) := K.3
  have hKK' : K.2 * K.1 = (1 : Matrix E E O) := K.4
  have hPP : P.1 * P.2 = (1 : Matrix E E O) := P.3
  have hPP' : P.2 * P.1 = (1 : Matrix E E O) := P.4
  have hAP : (β * Q) * P.2 = K.1 * diagonal q := by
    rw [e, Matrix.mul_assoc, hPP, Matrix.mul_one]
  let S := P.2 * K.2
  let Si := K.1 * P.1
  have hSiS : Si * S = 1 := by
    change (K.1 * P.1) * (P.2 * K.2) = 1
    calc
      _ = K.1 * (P.1 * P.2) * K.2 := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hPP, Matrix.mul_one, hKK]
  have hR1 : (Si * R) * (Q * S) = 1 := by
    calc
      _ = Si * (R * Q) * S := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hR, Matrix.mul_one, hSiS]
  have hJI : (J0 * K.2) * (K.1 * I0) = 1 := by
    calc
      _ = J0 * (K.2 * K.1) * I0 := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hKK', Matrix.mul_one, hJ0I0]
  have hJQ : (J0 * K.2) * (β * (Q * S)) =
      a • (diagonal c * (J0 * K.2)) := by
    calc
      _ = J0 * K.2 * ((β * Q) * P.2) * K.2 := by
        dsimp [S]; simp only [Matrix.mul_assoc]
      _ = J0 * diagonal q * K.2 := by
        rw [hAP, Matrix.mul_assoc J0 K.2, ← Matrix.mul_assoc K.2 K.1,
          hKK', Matrix.one_mul]
      _ = _ := by rw [hJ0q, Matrix.smul_mul, Matrix.mul_assoc]
  have hn1 : ∀ u v F, (Q * S) *ᵥ u - M *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B := by
    intro u v F h1
    exact hn (S *ᵥ u) v F (by simpa only [Matrix.mulVec_mulVec] using h1)
  -- Finite-dimensional injection over the residue field, no assumption on residue cardinality.
  have hres : (R.map (residue O)) * (Q.map (residue O)) = 1 := by
    rw [← Matrix.map_mul, hR]
    simp
  have hinj : Function.Injective (Q.map (residue O)).mulVecLin := by
    apply Function.LeftInverse.injective (g := (R.map (residue O)).mulVecLin)
    intro v
    change (R.map (residue O)) *ᵥ ((Q.map (residue O)) *ᵥ v) = v
    rw [Matrix.mulVec_mulVec, hres, Matrix.one_mulVec]
  have hcard : card E ≤ card D := by
    simpa [D] using LinearMap.finrank_le_finrank_of_injective
      (f := (Q.map (residue O)).mulVecLin) hinj
  have hle : card L ≤ card D :=
    (Fintype.card_le_of_injective (fun i : L => i.val) Subtype.val_injective).trans hcard
  let i : L ↪ D := Classical.choice (Function.Embedding.nonempty_of_card_le hle)
  have hrank := T.run120_rank_of_bad_block (Q * S) M (Si * R) β i
    (K.1 * I0) (J0 * K.2) c ha hR1 hw hcu hJI hJQ h hn1
  -- Reuse the same L; exact consumed budget avoids good-count subtraction.
  have hgood (j : E) : ∃ t : O, q j ∣ a → q j * t = a := by
    by_cases hj : q j ∣ a
    · obtain ⟨t, ht⟩ := hj
      exact ⟨t, fun _ => ht.symm⟩
    · exact ⟨0, fun h => (hj h).elim⟩
  choose t ht using hgood
  let tt (j : E) := if q j ∣ a then t j else 0
  let b (j : E) := if q j ∣ a then 0 else a
  let d (j : E) := a * (if q j ∣ a then 1 else z)
  have hd (j : E) : d j = q j * tt j + z * b j := by
    by_cases hj : q j ∣ a
    · simp [d, tt, b, hj, ht j hj]
    · simp [d, tt, b, hj, mul_comm]
  have hdet : (diagonal d).det = a ^ card E * z ^ card L := by
    have hcount : card L = (univ.filter (fun j : E => ¬ q j ∣ a)).card :=
      Fintype.card_subtype (fun j : E => ¬ q j ∣ a)
    have hbadprod : (∏ j : E, if q j ∣ a then (1 : O) else z) = z ^ card L := by
      calc
        _ = ∏ j ∈ univ.filter (fun j : E => ¬ q j ∣ a), z := by
          rw [Finset.prod_filter]
          apply Finset.prod_congr rfl
          intro j _
          by_cases hj : q j ∣ a <;> simp [hj]
        _ = _ := by rw [Finset.prod_const, ← hcount]
    rw [Matrix.det_diagonal]
    change (∏ j : E, a * (if q j ∣ a then (1 : O) else z)) =
      a ^ card E * z ^ card L
    rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, hbadprod]
  exact ⟨card L, hrank, run126_index_witness (β * Q) K.1 K.2 P.2
    q tt b d z _ hKK hKK' hAP hd hdet⟩

end TwistingData

run_cmd Lean.logInfo "RUN126_PAIRING_DONE"

namespace TwistingData

open MvPolynomial Matrix IsLocalRing Function Module PiTensorProduct Finset Fintype Kronecker Equiv
  ClassMean Ideal Pointwise MatMul
attribute [local simp] dotProduct prod_prod_type prod_eq_zero_iff mul_sum sum_mul vecMul
  sum_prod_type mulVec polyOfCoeffs Matrix.map IsConcreteLE.le_iff Submodule.mem_sup_left
attribute [local simp ←] map_mul kroneckerPi_mul Matrix.mul_apply
attribute [-simp] Matrix.one_apply _root_.map_inv
attribute [local grind] dvd_trans deepIndicator twoBlock pow_mul pow_dvd_pow dvd_mul_of_dvd_right
  dvd_def
variable {N k n W O X E H} [NeZero N] [CommRing W] [IsLocalRing W] [CommRing O] [IsDomain O]
  [ValuationRing O] (T : TwistingData N W O) (c : ℕ) {a r : Fin k} [Fintype X]
  [Fintype E] (Q M : Matrix (X × (ZMod N → Monomials (Fin k) n)) E O) (R β : type_of% Qᵀ)


variable [CharZero O]

set_option maxHeartbeats 2000000 in
lemma run126_hasType_twisted_hecke (hp : ¬IsUnit (T.p : O)) {r ℓ κ y z} (big : HeckeSizes T.P T.o₀ N k n r
  ℓ κ y z) {I M : Type} [Fintype H] [Fintype (_ ⧸ parahoric W (twoBlock k r))] [Fintype I]
  [AddCommGroup M] [Module O M] (f : (X → I → O) →ₗ[O] M) {Y : End O M} (src :
  X × _ ⧸ parahoric W (twoBlock k r) → X) (g : _ → GL (Fin k) W) (u : _ → GL H O) (J : I ≃ _ × H)
  (hs : Injective fun e ↦ ((src e, ↑(transposeGL (g e))⁻¹) : X × _ ⧸ parahoric W (twoBlock k r)))
  (hY : ∀ F, Y (f F) = f fun c i ↦ ∑ b, ∑ j, u (c, b) (J i).2 (J j).2 * (T.letterRep n (g (c, b)) *
  diagonal ((T.p : O) ^ T.depth k n r ·) * T.letterRep n b.out⁻¹ :) (J j).1 (J i).1 * F (src (c, b))
  j) m : HasType ↑T.p f.range m Y ((z + κ * m + y) * (Nat.card X * Nat.card I)) := by
  have ⟨_, _, _, _, e, h1, _⟩ := big
  set c := 2 * _ + 2
  let S := T.map (residue O)
  have ha : @Fin.val k ⟨r - 1, by lia⟩ + 1 = @Fin.val k ⟨r, by lia⟩ := by lia
  obtain ⟨hu, _, x, hm⟩ := (T.w_sq ▸ hp) ∘ .pow 2, CharP.of_eq_zero S.prime
    ((residue_eq_zero_iff _).2 hp), Finite.exists_le (T.depth k n r)
  obtain ⟨U, U', ⟨b, Z, hZ, hZ', hρ⟩, ⟨Q, d, R, hj, h₀, hR, hQ⟩, Q', d', R', j', h₁, hR', hQ'⟩ :=
    S.index_mul_finrank_excessCond_le ha big, S.sum_finrank_deepForms_le big x, T.exists_projector c
    hp ha y e h1, T.exists_depth_factorization c ha.le hm _ _ ((prodAssoc H ..).symm.surjective.comp
    (surjective_id.prodMap hs.bijective_of_finite.2)), T.exists_depth_factorization c ha.le hm (.map
    id (·.1)) (·.2.2.out⁻¹) (⟨prodAssoc H X _ ·, by simp⟩)
  obtain ⟨l, L, key⟩ := T.run126_of_pairing_nonzero Q (blockDiagonal (u · |>.2) ⊗ₖ Z * R'ᵀ) R
    (Q'ᵀ * blockDiagonal (u · |>.1) ⊗ₖ diagonal b) (T.w ^ _) (T.p ^ m) (pow_ne_zero _ T.w_ne_zero) hR hu (fun i j ↦ by
    grw [← pow_succ, one_le_two]
    convert univ.dvd_sum fun y _ ↦ hZ' _ (hQ' (Pi.single i 1) y (by bound)) (R' j ⟨y, ·⟩)
    simp [← transpose_eq_one.2 hR', ← (_ ⊗ₖ _).mul_assoc, ← mul_kronecker_mul, w_sq,
      ← blockDiagonal_mul, mul_apply, diagonal, blockDiagonal_apply, one_apply, mul_assoc, pow_mul])
      fun v _ _ h x γ hγ β hβ e ↦ by simpa [← pow_succ, pow_dvd_pow_iff T.w_ne_zero hu, c, e,
      Ideal.mem_span_singleton, Pi.smul_comp, -mulVec] using (Set.mem_of_eq_of_mem (congr($h
      ∘ (x, ·)).symm.trans (by
      rw [← mulVec_mulVec, ← (vec_bijective.2 (R'ᵀ *ᵥ _)).choose_spec, kronecker_mulVec_vec]; ext
      simp; rfl)) (sub_mem (hQ v x (by bound)) (hZ _)) γ hγ β hβ)
  let ε := .funCongrLeft O O ((((prodComm ..).trans (J.prodCongr (.refl X))).trans
    (prodAssoc ..)).trans (prodComm ..)) ≪≫ₗ .curry ..
  have := (IndexDvd.of_det_dvd (d'.det_transpose ▸ h₁) le_sup_left).comp le_top
    (key.comp le_top (.of_det_dvd h₀ le_sup_left))
  simp_rw [mul_left_comm, ← mul_pow, ← sq, pow_mul, w_sq, ← pow_mul, ← pow_add] at this
  refine ⟨by simp [hY], _, ?_, this.map (f ∘ₗ ε) (by simp) ?_⟩
  grw [← (by bound : c / 2 ≤ y)]
  simp [Subgroup.index, card_congr J, c, ← mul_sum] at L U U' ⊢; rify at L
  linear_combination (norm := linarith!) ↑m * L + card X * card H * (↑m * U + U')
  simp [← LinearMap.range_comp, -IsConcreteLE.le_iff]
  refine le_sup_of_le_left fun | _, ⟨F, rfl⟩ => ⟨ε ((b ·.2) * F), ?_⟩
  simp [hY]; erw [hj, j']; congr!
  simp [ε, ← J.symm.sum_comp, @sum_prod_type_right _ _ H, ← mulVec_mulVec, sq,
    mul_apply, blockDiagonal, diagonal, ← w_sq, mul_pow, ite_and]
  congr!; rw [sum_comm_cycle]; clear * - hρ; grind

end TwistingData

open Lean in
run_cmd do
  let a ← getConstInfo ``TwistingData.hasType_twisted_hecke
  let b ← getConstInfo ``TwistingData.run126_hasType_twisted_hecke
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN126 changed original HasType statement"
  let some v := b.value? (allowOpaque := true) | throwError "missing HasType body"
  let ds := v.getUsedConstants
  unless ds.contains ``TwistingData.run126_of_pairing_nonzero &&
    !ds.contains ``TwistingData.of_pairing &&
    ds.contains ``TwistingData.exists_projector &&
    ds.contains ``TwistingData.exists_depth_factorization do
    throwError "RUN126 actual caller guard failed"
  let p ← getConstInfo ``TwistingData.run126_of_pairing_nonzero
  let some pv := p.value? (allowOpaque := true) | throwError "missing pairing body"
  unless pv.getUsedConstants.contains ``TwistingData.run120_rank_of_bad_block &&
    pv.getUsedConstants.contains ``run126_index_witness &&
    !pv.getUsedConstants.contains ``TwistingData.of_pairing do
    throwError "RUN126 pairing guard failed"
  for n in #[``run126_index_witness, ``TwistingData.run126_of_pairing_nonzero,
      ``TwistingData.run126_hasType_twisted_hecke] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN126 unexpected axiom {n}"
  logInfo "RUN126_ACTUAL_CALLER_GUARDS_OK"

#print axioms TwistingData.run126_hasType_twisted_hecke

/- RESUME HERE: stage this file as Run126Caller.lean in the authenticated
RUN121/RUN123 workspace (Run120BadBlock accepted source above), run lean
with bounded per-declaration markers, inspect actual first diagnostic.
Only after all original-type and direct guards pass, transport to
Columns.hasType_markOperator and request constructor-inclusive audit.
Do not use the old general pairing theorem as a shortcut. No new
native pass, no global retirement; baseline preserved.
HANDOFF editor/integration: RUN125 is in canonical spine; only simplify
its index witness to the consumed budget after audit. D1/E1 unchanged.
-/
