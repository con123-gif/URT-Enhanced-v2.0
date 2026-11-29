import Run118Rank

/-!
Prime lane RUN120, 29 November 2026. PREPARED, not yet native verified.
Actual RUN119 accepted: run 46222024883, status blob
0cbe88ca455922e0cf2e30f4af1769124fcfd060, receipt 7f8501e95b00bdcba5a35daa156d79e5ad6748d7,
rank log 293493cbdcb5c35265cb65dc307c18cdefee6c83, scan/prune log
bddc62a4cf8948c44c749f06b4d914f868e07660. Both rank callers and six helpers
compile, standard three axioms, actual caller guards. Bounded scans (2000
each) pending 204/214 for rank callers; not terminal audits. Original
of_pairing no binder reduction, 423 pending. Hermite 12->11 verified bridge.
Baseline 46167991747 jobs all success; retain original graph.

Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src/New/TwistedHecke/ElementaryDivisors.lean
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 lines 33–55.
Credit Alpöge, Sernau, Claude and collaborators.
Mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
7cf933971cff3eb7d48a6923e7741ccce16db415, obligations
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a and five URT checkpoints inspected.
Peers editor paired C, theta spread, integration common-q distinct.

Dynamic path: RUN119 rank proof accepted, so do not reopen collision or
rank. Three alternatives: direct ambient Smith (original, retained),
output Smith with entrywise congruence, or use abstract restriction J
and inclusion I with JI=1 and J(beta Q)=a diag(c) J. Select the last
because its algebra does not require embedding-specific simp rules,
then re-evaluate: only residue determinant and Hermite adapter remain
in rank branch. Prove these in this module, retaining exact native hn.
No new premise in intended original theorem: in normalized output Smith
coordinates, I inserts bad indices and J restricts; q_i=a*c_i with
nonunit c_i follows from total divisibility and q_i not dividing a.
Still need native proofs of these coordinate facts, normalization of
Q,M,R,beta under the two Smith units, ambient embedding for Hermite,
diagonal IndexDvd witness and a=0 branch. No claim of full replacement.
No new numerical tests or general O(N) proof discovery claim.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Matrix IsLocalRing

theorem run120_bad_block
    {O D E L : Type*} [CommRing O] [IsLocalRing O]
    [Fintype D] [Fintype E] [Fintype L]
    [DecidableEq D] [DecidableEq E] [DecidableEq L]
    (Q M : Matrix D E O) (R β : Matrix E D O)
    (I : Matrix E L O) (J : Matrix L E O) (c : L → O)
    (W : Matrix E E O) (a w : O)
    (hJI : J * I = 1) (hJQ : J * (β * Q) = a • (diagonal c * J))
    (hM : β * M = a • 1 + (a * w) • W)
    (hw : ¬ IsUnit w) (hc : ∀ l, ¬ IsUnit (c l)) :
    ∃ (H : Matrix L L O) (t : O),
      (J * β) * ((1 - Q * R) * M * I) = a • H ∧ t * H.det = 1 := by
  let H : Matrix L L O := 1 + w • (J * W * I) - diagonal c * (J * R * M * I)
  have hfirst : (J * β) * M * I = a • 1 + (a * w) • (J * W * I) := by
    rw [Matrix.mul_assoc J β M, hM, Matrix.mul_add, Matrix.mul_smul,
      Matrix.mul_one, Matrix.mul_smul, Matrix.add_mul, Matrix.smul_mul,
      Matrix.smul_mul, hJI]
  have hsecond : (J * β) * (Q * R) * M * I =
      a • (diagonal c * (J * R * M * I)) := by
    calc
      _ = (J * (β * Q)) * R * M * I := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hJQ]; simp only [Matrix.smul_mul, Matrix.mul_assoc]
  have hKC : (J * β) * ((1 - Q * R) * M * I) = a • H := by
    calc
      _ = (J * β) * M * I - (J * β) * (Q * R) * M * I := by
        simp only [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_assoc]
      _ = _ := by rw [hfirst, hsecond]; simp only [H, smul_sub, smul_add, smul_smul]
  have hw0 : residue O w = 0 := by
    by_contra h
    exact hw ((residue_ne_zero_iff_isUnit w).mp h)
  have hc0 (l : L) : residue O (c l) = 0 := by
    by_contra h
    exact hc l ((residue_ne_zero_iff_isUnit (c l)).mp h)
  have hres : H.map (residue O) = 1 := by
    ext i j
    simp [H, Matrix.one_apply, Matrix.diagonal_mul, smul_eq_mul, hw0, hc0]
  have hu : IsUnit H.det := by
    apply (residue_ne_zero_iff_isUnit H.det).mp
    rw [(residue O).map_det]
    change (H.map (residue O)).det ≠ 0
    rw [hres, Matrix.det_one]
    exact one_ne_zero
  obtain ⟨u, hu⟩ := hu
  refine ⟨H, ↑u⁻¹, hKC, ?_⟩
  rw [← hu]
  simp

namespace TwistingData
open MvPolynomial Matrix IsLocalRing Function Module PiTensorProduct Finset Fintype Kronecker Equiv
  ClassMean Ideal Pointwise MatMul
variable {N k n W O X E L} [NeZero N] [CommRing W] [IsLocalRing W]
  [CommRing O] [IsDomain O] [ValuationRing O] (T : TwistingData N W O)
  [Fintype X] [Fintype E] [Fintype L]
  (Q M : Matrix (X × (ZMod N → Monomials (Fin k) n)) E O)
  (R β : type_of% Qᵀ)

lemma run120_rank_of_bad_block {a w : O} {G B}
    (i : L ↪ (X × (ZMod N → Monomials (Fin k) n)))
    (I : Matrix E L O) (J : Matrix L E O) (c : L → O)
    (ha : a ≠ 0) (hR : R * Q = 1) (hw : ¬ IsUnit w)
    (hc : ∀ l, ¬ IsUnit (c l))
    (hJI : J * I = 1) (hJQ : J * (β * Q) = a • (diagonal c * J))
    (h : ∀ i j, a * w ∣ (β * M - a • 1 :) i j)
    (hn : ∀ u v F, Q *ᵥ u - M *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B) :
    card E + card L ≤
      finrank (ResidueField O) (X → (map (residue O) T).translatesIn n G ⊥ B) := by
  classical
  choose v hv using h
  let W0 : Matrix E E O := fun i j => v i j
  have hM : β * M = a • 1 + (a * w) • W0 := by
    ext i j
    have hv' : (β * M) i j - a * (1 : Matrix E E O) i j = (a * w) * W0 i j := by
      simpa only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, W0] using hv i j
    simpa only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul] using
      (sub_eq_iff_eq_add.mp hv').trans (add_comm _ _)
  let C := (1 - Q * R) * M * I
  obtain ⟨H, t, hKC, ht⟩ := run120_bad_block Q M R β I J c W0 a w hJI hJQ hM hw hc
  have hRC : R * C = 0 := by
    have hP : R * (1 - Q * R) = 0 := by
      rw [Matrix.mul_sub, Matrix.mul_one, ← Matrix.mul_assoc, hR, Matrix.one_mul, sub_self]
    simp only [C, ← Matrix.mul_assoc, hP, Matrix.zero_mul]
  obtain ⟨F, A, S, hC, hSF⟩ := run115_hermite_split i C
  exact T.run118_rank_of_split Q M R F C A H S (J * β) I ha ht hR hSF hC hKC hRC rfl hn

end TwistingData

open Lean in
run_cmd do
  for n in #[``run120_bad_block, ``TwistingData.run120_rank_of_bad_block] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN120 unexpected axiom {n}"
  let b ← getConstInfo ``TwistingData.run120_rank_of_bad_block
  let some v := b.value? (allowOpaque := true) | throwError "missing bad-block rank body"
  let ds := v.getUsedConstants
  unless ds.contains ``run120_bad_block &&
    ds.contains ``run115_hermite_split &&
    ds.contains ``TwistingData.run118_rank_of_split &&
    !ds.contains ``TwistingData.of_pairing do
    throwError "RUN120 bad-block caller guards failed"
  logInfo "RUN120_BAD_BLOCK_GUARDS_OK"

#print axioms run120_bad_block
#print axioms TwistingData.run120_rank_of_bad_block

/- RESUME HERE: inspect the authenticated RUN120 receipt and actual log.
If PASS, derive JI=1 and J(beta Q)=a diag(c) J from the actual output
Smith units, and the bad-index inclusion into the ambient space from RQ=1.
Then connect diagonal IndexDvd and a=0 to the exact of_pairing statement.
If ERROR, repair first diagnostic. Handoff to theta/kernel/integration:
RUN119 accepted; RUN120 is a conditional caller, not terminal deletion. -/
