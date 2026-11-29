import Run115Pairing

/-!
RUN119 — exact RUN118 compiler repair, candidate NOT YET compiled.
Actual run 46215755297, status blob 38106b112adc6ad89d43eadfc20accbe0046f00c,
receipt 6708adcb9ed7c71b19da18ab4dac9aeed4e95be6, log a9f4ba8d765d95de13ecd570a5526a78e3396b1f.
Six helpers still verified. Rank compile exit 1: two fromCols column transports;
axiom guards correctly rejected sorryAx in the failed attempt. Keep all theorem types.
Explicit function equalities by ext/rfl replace the two failed simp calls.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207, ElementaryDivisors.lean
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, lines 22–55.
Credit Alpöge, Sernau, Claude and collaborators.
RUN117 native receipt c4bebef881218b5a2f92e8adb2b8117a9e622373,
compiler log 72c2a6780f099e9b950464022db8af7af2ea183b,
run 46210514385: six helper axiom guards, compile exit 0.
Native scan/prune on actual of_pairing: 2000 visited, 423 pending,
no binder reduction; on Hermite helper: 12→11 binders, original bridge.
These are bounded scans, not terminal graph audits.
Current mission, live spine, obligations, five URT checkpoints and protocols read.
Original baseline 46167991747 job conclusions all success.
Peer integration RUN127 concerns same-q/prefix split, not this rank caller.

Dynamic frontier: after helper replay accepted, discard repeated Hermite
repair attempts; choose actual residue rank consumer over optimizing
the scalar determinant again. First combine RQ=1, RF=0, SF=1,
t*h=1 into [R;t S(1-QR)] [Q,hF]=1. This avoids a block-matrix inverse,
any fraction-field independence or a new residue independence theorem.
Then feed the *same* collision witnesses to native card_le_finrank_translatesIn.
The two candidate lemmas below preserve all context, including the exact
native translatesIn n G (maximalIdeal O) B. The second uses accepted
scaled collision/transport rather than duplicating their proofs.
They are a conditional caller bridge: still need output Smith normalization,
construction of H congruent to I, embedding of bad indices into the ambient
space, and diagonal IndexDvd witness/transport in full of_pairing.
No deletion or new terminal proof claim; no new numeric tests.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

namespace TwistingData
open MvPolynomial Matrix IsLocalRing Function Module PiTensorProduct Finset Fintype Kronecker Equiv
  ClassMean Ideal Pointwise MatMul
variable {N k n W O X E L} [NeZero N] [CommRing W] [IsLocalRing W]
  [CommRing O] [IsDomain O] [ValuationRing O] (T : TwistingData N W O)
  [Fintype X] [Fintype E] [Fintype L]
  (Q M : Matrix (X × (ZMod N → Monomials (Fin k) n)) E O)
  (R : type_of% Qᵀ)

lemma run118_rank_of_collision {a w h t : O} {G B}
    (F : Matrix (X × (ZMod N → Monomials (Fin k) n)) L O)
    (S : type_of% Fᵀ) (U V : Matrix E L O)
    (hR : R * Q = 1) (hRF : R * F = 0) (hSF : S * F = 1)
    (ht : t * h = 1)
    (hc : Q * U - M * V = (a * w) • (h • F))
    (hn : ∀ u v F, Q *ᵥ u - M *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B) :
    card E + card L ≤
      finrank (ResidueField O) (X → (map (residue O) T).translatesIn n G ⊥ B) := by
  classical
  let S0 := t • (S * (1 - Q * R))
  have hpQ : (1 - Q * R) * Q = 0 := by
    rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hR, Matrix.mul_one, sub_self]
  have hpF : (1 - Q * R) * F = F := by
    rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hRF, Matrix.mul_zero, sub_zero]
  have hrG : R * (h • F) = 0 := by
    rw [Matrix.mul_smul, hRF, smul_zero]
  have hsQ : S0 * Q = 0 := by
    dsimp [S0]
    rw [Matrix.smul_mul, Matrix.mul_assoc, hpQ, Matrix.mul_zero, smul_zero]
  have hsG : S0 * (h • F) = 1 := by
    dsimp [S0]
    rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.mul_assoc, hpF, hSF, smul_smul, ht, one_smul]
  have hQcol (j : E) : ∀ x, Q.col j ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B := by
    apply hn (Pi.single j (a * w)) 0 (Q.col j)
    ext y
    simp [Matrix.mulVec, dotProduct, Pi.single_apply, Matrix.col, mul_ite, mul_comm]
  have hGcol (j : L) : ∀ x, (h • F).col j ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B := by
    apply hn (U.col j) (V.col j) ((h • F).col j)
    ext y
    simpa [Matrix.mulVec, dotProduct, Matrix.mul_apply, Matrix.col] using congrFun₂ hc y j
  have hleft : (R.fromRows S0) * (Q.fromCols (h • F)) = 1 := by
    ext i j
    cases i with
    | inl i =>
      cases j with
      | inl j => simpa [Matrix.mul_apply, Matrix.one_apply] using congrFun₂ hR i j
      | inr j => simpa [Matrix.mul_apply, Matrix.one_apply] using congrFun₂ hrG i j
    | inr i =>
      cases j with
      | inl j => simpa [Matrix.mul_apply, Matrix.one_apply] using congrFun₂ hsQ i j
      | inr j => simpa [Matrix.mul_apply, Matrix.one_apply] using congrFun₂ hsG i j
  have hrank := T.card_le_finrank_translatesIn (Q.fromCols (h • F)) (R.fromRows S0)
    (s := (Finset.univ : Finset (E ⊕ L))) (G := G) (B := B)
    (by intro j _ i; rw [hleft, Matrix.one_apply])
    (by intro j _; cases j with
        | inl j =>
          have hc : (Q.fromCols (h • F)).col (Sum.inl j) = Q.col j := by
            ext y
            rfl
          rw [hc]
          exact hQcol j
        | inr j =>
          have hc : (Q.fromCols (h • F)).col (Sum.inr j) = (h • F).col j := by
            ext y
            rfl
          rw [hc]
          exact hGcol j)
  simpa using hrank

lemma run118_rank_of_split {a w t : O} {G B}
    (F C : Matrix (X × (ZMod N → Monomials (Fin k) n)) L O)
    (A H : Matrix L L O) (S K : type_of% Fᵀ) (I : Matrix E L O)
    (ha : a ≠ 0) (ht : t * H.det = 1)
    (hR : R * Q = 1) (hSF : S * F = 1)
    (hC : C = F * A) (hKC : K * C = a • H) (hRC : R * C = 0)
    (hP : C = (1 - Q * R) * M * I)
    (hn : ∀ u v F, Q *ᵥ u - M *ᵥ v = (a * w) • F →
      ∀ x, F ∘ (x, ·) ∈ T.translatesIn n G (maximalIdeal O) B) :
    card E + card L ≤
      finrank (ResidueField O) (X → (map (residue O) T).translatesIn n G ⊥ B) := by
  classical
  have hh : H.det ≠ 0 := by
    intro hz
    rw [hz, mul_zero] at ht
    exact zero_ne_one ht
  obtain ⟨hcd, hrf⟩ := run115_scaled_collision C F A K H R a ha hh hC hKC hRC
  let D := H.adjugate * K
  let V := (-w) • (I * D * F)
  have hc := run115_collision_transport Q M R I D C F a w H.det hP hcd
  exact T.run118_rank_of_collision Q M R F S (R * M * V) V hR hrf hSF ht hc hn
end TwistingData

open Lean in
run_cmd do
  for n in #[``TwistingData.run118_rank_of_collision, ``TwistingData.run118_rank_of_split] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN118 unexpected axiom {n}"
  let a ← getConstInfo ``TwistingData.run118_rank_of_collision
  let b ← getConstInfo ``TwistingData.run118_rank_of_split
  let some av := a.value? (allowOpaque := true) | throwError "missing rank body"
  let some bv := b.value? (allowOpaque := true) | throwError "missing split body"
  unless av.getUsedConstants.contains ``TwistingData.card_le_finrank_translatesIn &&
    bv.getUsedConstants.contains ``TwistingData.run118_rank_of_collision &&
    bv.getUsedConstants.contains ``run115_scaled_collision &&
    bv.getUsedConstants.contains ``run115_collision_transport &&
    !av.getUsedConstants.contains ``TwistingData.of_pairing &&
    !bv.getUsedConstants.contains ``TwistingData.of_pairing do
    throwError "RUN118 exact caller edge guards failed"
  logInfo "RUN118_NATIVE_RANK_GUARDS_OK"

#print axioms TwistingData.run118_rank_of_collision
#print axioms TwistingData.run118_rank_of_split

/- RESUME HERE: inspect compute/rh-compact-prime-rank-repair-20261129/outputs/run119.json
and rank_compile.log. If accepted, prove the output-Smith bad-index H congruence
in exact original of_pairing context; otherwise repair first diagnostic.
HANDOFF TO theta, kernel, integration. -/
