import New.TwistedHecke.ElementaryDivisors
import Lean

/-!
RUN116 (29 November 2026): diagnostic-driven repair of RUN115, NOT native-verified.
The original source is preserved at b4902d4842208f6c9d2b323193a569d8db893c90.
Actual native run 46201414773 failed, compiler_returncode=1. Receipt blob
35171050b2ab15207ef060f7e0974b8fe459e53e; pairing_compile.log blob
c5cffcb5bd0d23aeaf9797c2a8e8630b8ce920c3. Hermite elaboration line 97
used Classical.decEq J instead of the supplied DecidableEq J; remove
classical locally. The diagnostic explicitly prints
e : C = (↑U).submatrix id ⇑i * D, so use e, NOT e.symm, in this wrapper.
(The original depth factorization has the opposite conclusion.)
The line-169 rectangular subtraction failed with unqualified sub_mul:
use Matrix.sub_mul, Matrix.one_mul, neg_sub and Matrix.mul_assoc.
The scaled-collision axiom print was standard, but whole-file guard failed
with sorryAx in the two failed helpers. Do not promote partial evidence.
All six theorem signatures and four other proof bodies unchanged.
No new mathematical premise, graph cut or full RH claim.

Dynamic path: actual compiler errors replace speculative resistance.
Do not rebuild the four unaffected proof bodies or pursue inverse/more
minor routes. Resolve the two diagnostics, then rejoin the original
collision/frame rank caller with both context-bound prerequisites.
Preserve earlier exact finite-model evidence but no new numeric tests
are claimed; they cannot resolve elaboration/typeclass mismatch.
Pinned source and Mathlib unchanged. Mission, spine, obligations and
five URT checkpoints read; latest joined terminal accepted upstream
46180107827, not a proof of this candidate.

RESUME HERE: inspect the RUN116 native receipt and compiler log; if all
six helpers compile and axiom guards pass, construct the exact original
of_pairing caller using the split frame and native card_le_finrank_translatesIn.
If not, repair the first actual diagnostic. No deletion before terminal audit.
HANDOFF TO: theta, kernel, integration.
-/

/-!
# RUN115 — direct unit-scaled collision witness and source-matched Hermite repair
28 November 2026; human local proof, exact finite tests executed, Lean candidates PREPARED.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five URT checkpoints, AGENTS,
handoff, protocol and lane expansion read. Peer head c4bfac9a61986e1401367bc7b8b598a96fb8b5c1
has dependency unit repair, separate A2 zero-power repair, B3 and weighted-tail
native results; no duplicate. Baseline 46167991747 and joined 46180107827
actual job conclusions success, completed. Original audit blob
d37774def985d483a16867f2a034044b61da829c: 207825 nodes, 8747620 edges,
0 missing, no nonstandard axioms, no sorryAx/unsafe. This does not verify RUN115.

## Dynamic path and exact source repair
Actual New/TwistedHecke/ElementaryDivisors.lean blob
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, of_pairing lines 33-55;
exists_depth_factorization later uses isValuationPair_top.hermite and
e.symm for the factorization. RUN114 blob a3f9aad7c79936735084614782bd86a2cf45c565
had e instead of e.symm in the analogous proposed wrapper. Correct that
source-matched orientation BEFORE spending native compute. This is a static
source diagnosis, not a claimed observed compiler failure.
Explore (i) field inverse of H then ring integrality; (ii) integral matrix
inverse via unit determinant; (iii) adjugate H and absorb determinant into
the frame. Route iii removes need to construct H inverse as a matrix or
prove translate-space closure under division. Recompute: remaining native
work is scalar unit and split-frame transport, not a matrix inverse.
Keep i/ii as alternatives if elaboration of iii costs more.

## Exact mathematical deduction
Same RUN113/114 output-Smith context: finite E, J, bad set L, inclusion I;
O valuation domain; a != 0, w nonunit, RQ=1,
beta Q=diag(q), beta M-aI in aw O entrywise, and original hn collision
premise. Bad q_i not dividing a imply q_i/a in maximal ideal.
Put P=1-QR, C=P M I, K=I^T beta. Then KC=aH, H congruent I mod m,
so h=det H is a unit, including empty L (h=1). RC=0.
The Hermite frame C=FA, SF=1 exists by RUN114; no new premise.
Set D=adj(H) K. Then DC=a h I by exact algebra. Applying the
RUN114 integral collision junction with scalar a h !=0 gives
C D F=a h F and RF=0. Define
    G=h F, V=-w I D F, U=R M V.
Then directly Q U-M V = -P M V = aw G.
Thus each G column satisfies the SAME native hn, without using division
or an inverse of H. The original Q columns satisfy hn with u=aw e_j,
v=0. The combined matrix [Q,G] has left inverse [R; h^-1 S P];
the inverse here is only the scalar unit inverse. Indeed RQ=1, RG=0,
SPQ=0, SPG=h I. Thus apply the ACTUAL card_le_finrank_translatesIn
to all d+l columns and obtain d+l<=D0. The diagonal index witness and
a=0 case are unchanged from RUN113. No extra mathematical hypotheses
at original of_pairing; no claim of an accepted complete Lean replacement.
If h is not a unit, the rescaled frame can lose all new residue rank:
keep the congruence and local-unit guard.

## Actual finite-model execution
Python3/SymPy 1.14.0 exact arithmetic, seed 115, script adjacent:
RUN115_UNIT_COLLISION_CHECK.py, SHA256
5ab2cc08054286d3f1e22370b183b891a6f5b3a349f0ab634f8fc593c191c986.
Actual stdout:
{'contexts': 576, 'columns': 748, 'nontrivial_unit': 327,
'offdiagonal_H': 172, 'zero_w': 108, 'empty_bad': 139,
'rank_negative_controls': 3}
All assertions completed. Constructed matrices over Z_(p), not native Hecke
operators. Counts include exact collision identity, valuation integrality
and block left inverse, not just determinant. Three nonunit controls
lose residue rank. No Lean/lake in local sandbox; no new native PASS.
No new graph cut, no general O(N) claim. The authenticated A1 cache
runner is reused, not a cold source build. Original and joined terminal
graphs and all A/B/C obligations retained.

RESUME HERE: inspect run115.json and pairing_compile.log from the queued
authenticated helper replay; repair first actual diagnostic if needed.
If accepted, apply the original native card_le_finrank_translatesIn
to [Q,h F] and transport the original of_pairing statement. Theta,
kernel and integration audit requested. Terminal dependency comparison
mandatory before retiring any old body.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Matrix

theorem run115_hermite_split
    {O J L : Type*} [CommRing O] [IsDomain O] [ValuationRing O]
    [Fintype J] [Fintype L] [DecidableEq J] [DecidableEq L]
    (i : L ↪ J) (C : Matrix J L O) :
    ∃ (F : Matrix J L O) (A : Matrix L L O) (S : Matrix L J O),
      C = F * A ∧ S * F = 1 := by
  letI : DecidableEq J := Classical.decEq J
  obtain ⟨U, _, D, _, e, _⟩ := isValuationPair_top.hermite i C
  refine ⟨_, D, U.2.submatrix i id, e, ?_⟩
  simpa [← submatrix_mul] using submatrix_one_embedding i

theorem run115_reverse_scaled_domain
    {O L : Type*} [CommRing O] [IsDomain O] [Fintype L] [DecidableEq L]
    (A B : Matrix L L O) (a : O) (ha : a ≠ 0)
    (hBA : B * A = a • 1) : A * B = a • 1 := by
  have hdet : A.det ≠ 0 := by
    intro h0
    have h := congrArg Matrix.det hBA
    rw [Matrix.det_mul, h0, mul_zero, Matrix.det_smul, Matrix.det_one, mul_one] at h
    exact (pow_ne_zero _ ha) h.symm
  have hh : (A * B) * A = (a • (1 : Matrix L L O)) * A := by
    rw [Matrix.mul_assoc, hBA, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_one, Matrix.one_mul]
  have hs := congrArg (fun X : Matrix L L O => X * A.adjugate) hh
  rw [Matrix.mul_assoc (A * B) A _, Matrix.mul_assoc (a • (1 : Matrix L L O)) A _,
    Matrix.mul_adjugate, Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Matrix.mul_one] at hs
  ext i j
  exact mul_left_cancel₀ hdet (by simpa only [Matrix.smul_apply, smul_eq_mul] using congrFun₂ hs i j)

theorem run115_integral_collision
    {O J L E : Type*} [CommRing O] [IsDomain O]
    [Fintype J] [Fintype L] [DecidableEq L]
    (C F : Matrix J L O) (A : Matrix L L O) (K : Matrix L J O)
    (R : Matrix E J O) (a : O) (ha : a ≠ 0)
    (hC : C = F * A) (hKC : K * C = a • 1) (hRC : R * C = 0) :
    C * K * F = a • F ∧ R * F = 0 := by
  have hBA : (K * F) * A = a • 1 := by
    rw [Matrix.mul_assoc, ← hC, hKC]
  have hAB := run115_reverse_scaled_domain A (K * F) a ha hBA
  constructor
  · rw [Matrix.mul_assoc, hC, Matrix.mul_assoc, hAB, Matrix.mul_smul, Matrix.mul_one]
  · have h : (R * F) * A = 0 := by rw [Matrix.mul_assoc, ← hC, hRC]
    have hs := congrArg (fun X : Matrix E L O => X * (K * F)) h
    rw [Matrix.mul_assoc, hAB, Matrix.mul_smul, Matrix.mul_one, Matrix.zero_mul] at hs
    ext i j
    exact (mul_eq_zero.mp (by simpa only [Matrix.smul_apply, smul_eq_mul, Matrix.zero_apply] using congrFun₂ hs i j)).resolve_left ha


theorem run115_adjugate_congruence
    {O J L : Type*} [CommRing O] [Fintype J] [Fintype L]
    [DecidableEq L] (C : Matrix J L O) (K : Matrix L J O)
    (H : Matrix L L O) (a : O) (hKC : K * C = a • H) :
    (H.adjugate * K) * C = (a * H.det) • 1 := by
  rw [Matrix.mul_assoc, hKC, Matrix.mul_smul, Matrix.adjugate_mul, smul_smul]

theorem run115_scaled_collision
    {O J L E : Type*} [CommRing O] [IsDomain O]
    [Fintype J] [Fintype L] [DecidableEq L]
    (C F : Matrix J L O) (A : Matrix L L O) (K : Matrix L J O)
    (H : Matrix L L O) (R : Matrix E J O) (a : O)
    (ha : a ≠ 0) (hh : H.det ≠ 0)
    (hC : C = F * A) (hKC : K * C = a • H) (hRC : R * C = 0) :
    C * (H.adjugate * K) * F = (a * H.det) • F ∧ R * F = 0 := by
  exact run115_integral_collision C F A (H.adjugate * K) R (a * H.det)
    (mul_ne_zero ha hh) hC (run115_adjugate_congruence C K H a hKC) hRC

theorem run115_collision_transport
    {O J E L : Type*} [CommRing O] [Fintype J] [Fintype E] [Fintype L]
    [DecidableEq J] (Q M : Matrix J E O) (R : Matrix E J O)
    (I : Matrix E L O) (D : Matrix L J O) (C F : Matrix J L O)
    (a w h : O) (hC : C = (1 - Q * R) * M * I)
    (hCD : C * D * F = (a * h) • F) :
    Q * (R * M * ((-w) • (I * D * F))) - M * ((-w) • (I * D * F)) =
      (a * w) • (h • F) := by
  let V := (-w) • (I * D * F)
  change Q * (R * M * V) - M * V = _
  have hc : ((1 - Q * R) * M) * (I * D * F) = C * D * F := by
    rw [hC]
    simp only [Matrix.mul_assoc]
  calc
    _ = - ((1 - Q * R) * M * V) := by
      simp only [Matrix.sub_mul, Matrix.one_mul, neg_sub, Matrix.mul_assoc]
    _ = - ((-w) • (C * D * F)) := by
      dsimp only [V]
      rw [Matrix.mul_smul, hc]
    _ = _ := by rw [hCD]; simp [smul_smul, mul_assoc, mul_comm, mul_left_comm]

open Lean in
run_cmd do
  for n in #[``run115_hermite_split, ``run115_reverse_scaled_domain,
      ``run115_integral_collision, ``run115_adjugate_congruence,
      ``run115_scaled_collision, ``run115_collision_transport] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN115 unexpected axiom {n}"
  logInfo "RUN115_SIX_HELPER_AXIOM_GUARDS_OK"

#print axioms run115_hermite_split
#print axioms run115_scaled_collision
#print axioms run115_collision_transport
