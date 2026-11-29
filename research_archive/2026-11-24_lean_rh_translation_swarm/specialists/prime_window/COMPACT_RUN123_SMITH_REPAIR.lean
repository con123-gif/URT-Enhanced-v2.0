import Run120BadBlock

/- RUN123 diagnostic repair of RUN122; 3 exact compiler diagnostics from run 46234776842.
   Same statements, original guards retained. PREPARED, not native checked.
   See COMPACT_RUN123_SPRINT_A1_CALLER_DELTA.md. -/

/-!
RUN122 — output Smith coordinate transport and one conjugated index witness.
29 Nov 2026. SOURCE-MATCHED human proof; these two helpers PREPARED, not compiled.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.

Actual RUN121 native PASS: run 46228467596, status blob
e9b769f7f7acad280a5ca6281d4df378fc8d96ff, receipt
e09a177fd9900f5b8f79ca94ba2ea663b612bb60, compiler log
55f4359614ebf727aa88e5e698192895829ce97e. Both new roots compile,
standard three axioms, bounded scan/prune exit 0. Ten total helpers
and rank declarations accepted; no original of_pairing replacement.
Baseline 46167991747 jobs all success; preserve its graph.
Mission, five URT checkpoints, live spine/obligations and protocols
inspected. Peers editor RUN130, integration RUN131, audit same-q rank
and acceleration RUN120 concern different suppliers. D1/E1 unchanged.

Native source ElementaryDivisors.lean (blob
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307) lines 22–55,
TwistingData.of_pairing; ModuleIndex.lean blob
214cc116f97852925f444db42bfa36cf563af508, IndexDvd.of_det_dvd.

Dynamic choices after RUN121 acceptance:
1. transport IndexDvd along U inverse using its map/comap lemmas;
2. use a diagonal determinant dividing the target, then transport;
3. conjugate a diagonal witness back into the original target.
Choose 3: determinant is EXACTLY preserved, no unit-divisibility
argument, and the image factorization is over the original coordinates.
Recompute remaining obligations: reuse accepted run120 rank helper;
coordinate transport is independent of the diagonal witness. Merge
only at the same output Smith U*(beta*Q)*V=diag(q). Keep original
ambient Smith proof as fallback. No general O(N) discovery claim.

Let A=beta Q, U,V invertible, Ui=U^-1, Vi=V^-1 and
U A V=diag(q). Good i means q_i|a; bad otherwise. Let l be number
of bad indices, choose t_i with q_i t_i=a on good, t_i=0 on bad.
Let b_i=0 on good, 1 on bad; d_i=a on good, z on bad.
Then diag(d)=diag(q)diag(t)+z diag(b). Consequently
    W=Ui diag(d) U
     =A (V diag(t) U)+z (Ui diag(b) U),
    det W=det diag(d)=a^(card E-l) z^l.
This holds also for zero diagonal entries and empty index set.
Apply IndexDvd.of_det_dvd DIRECTLY, no map/comap transport and
no determinant valuation inequality. The stronger budget divides
the original a^card E*z^l since l<=card E. The helper below permits
any d_i=q_i t_i+z b_i and target divisible by det diag(d).

For the rank side, Q'=QV, R'=ViR, beta'=U beta, M'=M Ui.
R'Q'=1, beta'M'-aI=U(beta M-aI)Ui; hence the original congruence.
Collision witnesses for Q',M' transport to (Vu,Ui v,F), preserving
the exact native translatesIn conclusion. Thus RUN120 rank applies
when bad-index restrictions I,J, coefficients c, ambient embedding
are provided. Still need the native Smith unit instantiation,
bad-index JI=1 and J diag(q)=a diag(c) J, nonunit c proof, embedding,
det diagonal counting and base rank/a=0 branches in original theorem.
The rank and index lemmas below are conditional bridges, not terminal
closure; no premises have been dropped from the intended native theorem.

RESUME HERE: replay the two helpers and then instantiate actual
Smith_normal_form of beta*Q in ElementaryDivisors.lean, with bad
subtype inclusion/restriction and diagonal product count. If ERROR,
fix first actual diagnostic. HANDOFF theta/kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Matrix Submodule Pointwise

theorem run122_index_from_diagonal
    {O E : Type*} [CommRing O] [IsDomain O] [ValuationRing O]
    [Fintype E] [DecidableEq E]
    (A U Ui V : Matrix E E O) (q t b d : E → O) (z budget : O)
    (hUU : Ui * U = 1) (hSmith : U * A * V = diagonal q)
    (hd : ∀ i, d i = q i * t i + z * b i)
    (hdet : (diagonal d).det ∣ budget) :
    IndexDvd (⊤ : Submodule O (E → O))
      (Submodule.map A.mulVecLin ⊤ ⊔ z • ⊤) budget := by
  classical
  let W := Ui * diagonal d * U
  let P := V * diagonal t * U
  let B := Ui * diagonal b * U
  have hdmat : diagonal d = diagonal q * diagonal t + z • diagonal b := by
    ext i j
    by_cases hij : i = j
    · subst j
      simp [Matrix.diagonal_mul, smul_eq_mul, hd]
    · simp [Matrix.diagonal_mul, Matrix.diagonal_apply, hij, smul_eq_mul]
  have hfactor : W = A * P + z • B := by
    dsimp [W, P, B]
    rw [hdmat, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul,
      Matrix.smul_mul, ← hSmith]
    simp only [← Matrix.mul_assoc, hUU, Matrix.one_mul]
  have hunit : Ui.det * U.det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hUU
  have hdetW : W.det = (diagonal d).det := by
    dsimp [W]
    rw [Matrix.det_mul, Matrix.det_mul]
    calc
      _ = (Ui.det * U.det) * (diagonal d).det := by ac_rfl
      _ = _ := by rw [hunit, one_mul]
  have hdet' : W.det ∣ budget := by simpa only [hdetW] using hdet
  apply IndexDvd.of_det_dvd (A := W) hdet'
  rintro _ ⟨v, _, rfl⟩
  have hm : A *ᵥ (P *ᵥ v) ∈ Submodule.map A.mulVecLin
      (⊤ : Submodule O (E → O)) := ⟨P *ᵥ v, by simp, rfl⟩
  have hz : z • (B *ᵥ v) ∈ z • (⊤ : Submodule O (E → O)) :=
    Submodule.smul_mem_pointwise_smul _ _ _ (by simp)
  simpa only [Matrix.mulVecLin_apply, hfactor, Matrix.add_mulVec,
    Matrix.mulVec_mulVec, Matrix.smul_mulVec] using Submodule.add_mem_sup hm hz

namespace TwistingData
open MvPolynomial Matrix IsLocalRing Function Module PiTensorProduct Finset Fintype Kronecker Equiv
  ClassMean Ideal Pointwise MatMul
variable {N k n W O X E L} [NeZero N] [CommRing W] [IsLocalRing W]
  [CommRing O] [IsDomain O] [ValuationRing O] (T : TwistingData N W O)
  [Fintype X] [Fintype E] [Fintype L]
  (Q M : Matrix (X × (ZMod N → Monomials (Fin k) n)) E O)
  (R β : type_of% Qᵀ)

lemma run122_rank_of_smith {a w : O} {G B}
    (U Ui V Vi : Matrix E E O) (q : E → O)
    (i : L ↪ (X × (ZMod N → Monomials (Fin k) n)))
    (I : Matrix E L O) (J : Matrix L E O) (c : L → O)
    (ha : a ≠ 0) (hR : R * Q = 1) (hw : ¬ IsUnit w)
    (hc : ∀ l, ¬ IsUnit (c l))
    (hUi : U * Ui = 1) (hVi : Vi * V = 1)
    (hSmith : U * (β * Q) * V = diagonal q)
    (hJI : J * I = 1) (hJQ : J * diagonal q = a • (diagonal c * J))
    (h : ∀ i j, a * w ∣ (β * M - a • 1 :) i j)
    (hn : ∀ u v F, Q *ᵥ u - M *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B) :
    card E + card L ≤
      finrank (ResidueField O) (X → (map (residue O) T).translatesIn n G ⊥ B) := by
  classical
  have hR' : (Vi * R) * (Q * V) = 1 := by
    calc
      _ = Vi * (R * Q) * V := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hR, Matrix.mul_one, hVi]
  have hJQ' : J * ((U * β) * (Q * V)) = a • (diagonal c * J) := by
    calc
      _ = J * (U * (β * Q) * V) := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hSmith, hJQ]
  choose v hv using h
  let W0 : Matrix E E O := fun i j => v i j
  have hM : β * M = a • 1 + (a * w) • W0 := by
    ext i j
    have hv' : (β * M) i j - a * (1 : Matrix E E O) i j = (a * w) * W0 i j := by
      simpa only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, W0] using hv i j
    simpa only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul] using
      (sub_eq_iff_eq_add.mp hv').trans (add_comm _ _)
  have h0 : β * M - a • 1 = (a * w) • W0 := by
    rw [hM]
    abel
  have hconj : (U * β) * (M * Ui) - a • 1 =
      U * (β * M - a • 1) * Ui := by
    rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul,
      Matrix.mul_one, hUi]
    simp only [Matrix.mul_assoc]
  have h' (i j : E) : a * w ∣ ((U * β) * (M * Ui) - a • 1 : Matrix E E O) i j := by
    rw [hconj, h0, Matrix.mul_smul, Matrix.smul_mul]
    exact ⟨(U * W0 * Ui) i j, by simp [Matrix.smul_apply, smul_eq_mul]⟩
  have hn' : ∀ u v F, (Q * V) *ᵥ u - (M * Ui) *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B := by
    intro u v F e
    apply hn (V *ᵥ u) (Ui *ᵥ v) F
    simpa only [Matrix.mulVec_mulVec] using e
  exact T.run120_rank_of_bad_block (Q * V) (M * Ui) (Vi * R) (U * β)
    i I J c ha hR' hw hc hJI hJQ' h' hn'

end TwistingData

open Lean in
run_cmd do
  for n in #[``run122_index_from_diagonal, ``TwistingData.run122_rank_of_smith] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "RUN122 unexpected axiom {n}"
  let a ← getConstInfo ``run122_index_from_diagonal
  let b ← getConstInfo ``TwistingData.run122_rank_of_smith
  let some av := a.value? (allowOpaque := true) | throwError "missing index body"
  let some bv := b.value? (allowOpaque := true) | throwError "missing rank body"
  unless av.getUsedConstants.contains ``IndexDvd.of_det_dvd &&
    bv.getUsedConstants.contains ``TwistingData.run120_rank_of_bad_block &&
    !av.getUsedConstants.contains ``TwistingData.of_pairing &&
    !bv.getUsedConstants.contains ``TwistingData.of_pairing do
    throwError "RUN122 direct supplier guard failed"
  logInfo "RUN122_SMITH_GUARDS_OK"

#print axioms run122_index_from_diagonal
#print axioms TwistingData.run122_rank_of_smith
