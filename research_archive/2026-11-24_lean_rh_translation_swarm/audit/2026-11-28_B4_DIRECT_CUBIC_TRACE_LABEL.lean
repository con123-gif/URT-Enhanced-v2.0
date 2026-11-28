import New.Trace.BadShare
import Lean

/-!
# B4 audit — direct cubic label separation in the actual trace supplier
28 November 2026. HUMAN DERIVATION / SOURCE-MATCHED; native candidate
PREPARED, not executed. Credit Alpöge, Sernau, Anthropic collaborators
and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF read. Recent peer 8a7dc40 (row mass),
98e0bd0e (Bessel and row positivity), 5c4a2977 (filling proof field),
277ee043 (labelwise alternative). Prior audit 6cf2088 established that
the numerical rank-index shell is already supplied by native A/B.
Do not repeat that bound. This addresses a separate actual B4 supplier.

Native sources relative to grh-compact/src:
* New/Trace/BadShare.lean c11125394c77115db75179ba513fbcfce13e5d39:
  exists_labelIdem_eq_off_irreducible (complete statement and value read).
* Lib/LocalGL/Green/LabelIdempotents.lean 15901cb83be961651cb7d38dee539d839dd9d91a:
  frobenius_conj_pow_injOn proves a much more general prime-power assertion.
  Here its actual use has l=3, a=1 and second index 0.
* New/Trace/GoodFormTransfer.lean 464999652ab3053d94e62b0da003053ed5820d41:
  trace_heckeOnGood_eq chooses Q using this local avoidance lemma, then
  finrank_rows_eq_finrank_goodForms specializes the trace to p=1.
* New/Trace/LabelRigidity.lean 029e19bd0d69fc081a6edb9feb2702260134e0d1:
  the two rigid label sets are subsingletons; retained.
* New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316:
  finrank_rows_le_mass; New/Filling/FillingTheorem.lean
  801448ae9b895babd0d69dc4f7967d86eb006e76: ramifiedColumns_fill_rows.
  The row-mass argument and Bessel/spread suppliers remain unchanged.
  New/Selmer/LabelledColumns.lean separately calls the general Frobenius
  theorem, so do NOT infer global deletion.

## Independent human derivation
Let q=|k|, r=3^(a+1), N=q^r-1. The native 9 | q-1 gives q>=10.
For primitive c with primitive root xi of order N and cubic roots of unity
u,v in k, suppose scaleRoots(u)c = scaleRoots(v)c. Irreducibility and
the finite-field root orbit give (u xi)^(q^j)=v xi for some 0<=j<r.
Cubing and using u^3=v^3=1 gives (xi^3)^(q^j)=xi^3.
If 0<j<r, the following single elementary inequality replaces the
general minimal-period/prime-power argument:

        0 < 3(q^j-1) < q^r-1.                            (CUBIC)

Indeed q^r >= q^(j+1) >= 4 q^j and q^j>=4, whereas
3(q^j-1) < 4 q^j-1. But the equality implies xi^(3(q^j-1))=1,
so N divides that strictly positive smaller number. Contradiction.
Thus j=0, so u xi=v xi and u=v. The three distinct scaled labels
cannot all be in S union T, whose cardinality is at most two.
No generic period theorem, minimal period induction, or prime-power
valuation proof is needed for THIS distinctness step.

Independent check of retained local ingredients: since 9 divides N,
every prime divisor of N also divides N/3. The exponents
1+tN/3 (t=0,1,2) are coprime to N, so the scaled roots stay primitive.
For reducible characteristic polynomial and nonzero cuspidal value,
the retained Green theorem says charpoly=f^k with f irreducible.
Then k>1 divides r=3^(a+1), hence 3 divides k. The determinant
(-1)^r f(0)^k is a cube (the sign -1 is itself a cube), so the
cubic determinant character equals one. The twisted character has
the same degree (evaluate at identity), hence the same idempotent
coefficient at such elements; if the original character value is
zero, its twist is also zero. The nonprimitive case keeps c unchanged.
This explains why neither the primitive-scale guard nor the Green
character theorem nor rigidity can be removed. Only the cubic
distinctness branch is simplified in the proposed native replacement.

At the actual trace caller, choose the same Q for both spaces as in
GoodFormTransfer, using these identical hypotheses. The correction
has zero trace on each relevant Hecke eigenspace, and the difference
is supported where a chosen component has irreducible charpoly.
Keep the original Space.exists_trace_eq and its actual local/global
hypotheses: nothing here proves trace transfer from scratch.
B4 remains OPEN, but one finite-field subproof is shorter and exact.

## Actual source and regression checks
Connector fetched exact compact sources above. The complete native
BadShare declaration was copied, with only the theorem name and one
unique 3-line generic-period call replaced; inverse replacement
reconstructed the entire original declaration byte-for-byte.
Executed JS BigInt controls in connector:
  113790 exact integer checks, 4 negative controls, no failed assertion.
Reproduction pseudocode (all operations on integers):
  for q in 4..127, r in 1..30:
    N=q^r-1
    for j in 1..r-1: assert 0<3*(q^j-1)<N and (3*(q^j-1))%N!=0
    if (q-1)%9==0:
      for a in 0..2:
        v=1+a*(N//3); assert gcd(v,N)==1
        for b in 0..2, j in 0..r-1:
          assert ((v*q^j)%N==(1+b*(N//3))%N)==(j==0 and a==b)
Controls: N=3 loses primitivity after t=2; q=2,r=2,j=1
breaks strict gap; j=r gives a multiple of N; r=6,k=2 shows
that divisibility of r by 3 is not enough for the proper-power
Green argument. Controls are integer/exponent checks, not a trace
formula computation, not a prime-sum evaluation or Lean replay.

Local command -v lean and lake returned no executable. Actual RUN109
state paths run92_squared_star_results.json and six_root_comparison.json
both returned 404; no success/failure inferred. No duplicate queue
job, no workflow or schedule changes. No native rh_scan/prune/reduce/
auto/frontier execution in this run. The original/reduced graphs,
standard axiom evidence and all outstanding A/B/C suppliers remain.

RESUME HERE: in the authenticated compact trace workspace compile this
candidate and require the exact original statement, both root axiom
reports, the direct old generic-period edge absent in the new proof,
and the new direct-cubic supplier present. Then replay the actual
trace_heckeOnGood_eq caller with the one supplier replacement and
compare constructor-inclusive old/new graphs. Do not claim global
absence of the generic theorem or close B4 merely from this leaf.
HANDOFF audit / integration / kernel.
PARTIAL for RH; AGREE with the retained local label correction and
its elementary cubic separation. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Polynomial Finset Nat Fint Fintype Real minpoly ComplexOrder AlgebraicClosure

namespace RHAuditCubicTrace

theorem cubic_gap {q r j : ℕ} (hq : 4 ≤ q) (hj : 0 < j) (hjr : j < r) :
    0 < 3*(q^j-1) ∧ 3*(q^j-1) < q^r-1 := by
  have hlo : q ≤ q^j := calc
    q = q^1 := by simp
    _ ≤ q^j := by gcongr <;> omega
  have hpow : q^(j+1) ≤ q^r := by gcongr <;> omega
  rw [pow_succ] at hpow
  have hm : 4*q^j ≤ q^j*q := calc
    4*q^j = q^j*4 := Nat.mul_comm _ _
    _ ≤ q^j*q := Nat.mul_le_mul_left _ hq
  omega

theorem cubic_period_zero {G : Type*} [GroupWithZero G] {ξ : G}
    {q r j : ℕ} (hq : 4 ≤ q) (hjr : j < r)
    (hξ : IsPrimitiveRoot ξ (q^r-1))
    (heq : (ξ^3)^(q^j) = ξ^3) : j = 0 := by
  by_contra hj
  have hj0 : 0 < j := by omega
  have hg := cubic_gap hq hj0 hjr
  have hN : q^r-1 ≠ 0 := by omega
  have hξ0 : ξ ≠ 0 := by
    intro hz
    have h := hξ.1
    rw [hz, zero_pow hN] at h
    exact zero_ne_one h
  have hqj : 0 < q^j := by positivity
  have he : ξ^(3*(q^j-1))*ξ^3 = ξ^3 := calc
    _ = ξ^(3*(q^j-1)+3) := (pow_add _ _ _).symm
    _ = ξ^(3*q^j) := by congr 1 <;> omega
    _ = (ξ^3)^(q^j) := pow_mul _ _ _
    _ = ξ^3 := heq
  have hp : ξ^(3*(q^j-1)) = 1 := by
    apply mul_right_cancel₀ (pow_ne_zero 3 hξ0)
    simpa only [one_mul] using he
  exact (not_le_of_gt hg.2) (Nat.le_of_dvd hg.1 (hξ.2 _ hp))

end RHAuditCubicTrace

lemma exists_labelIdem_eq_off_irreducible_direct_cubic_audit {k n a} [Field k] [Finite k] [Fintype n] (hr :
  Fintype.card n = 3 ^ (a + 1)) (hq : 9 ∣ .card k - 1) c {S T : Set k[X]} (hS : S.Subsingleton)
  (hT : T.Subsingleton) : ∃ P, (IsPrimitiveLabel (Fintype.card n) c →
  IsPrimitiveLabel (Fintype.card n) P ∧ P ∉ S ∪ T) ∧ ∀ g, ¬Irreducible g.1.charpoly →
  (labelIdem n c).coeff g = (labelIdem n P).coeff g := by_cases (fun ⟨hc, hi, ξ, hξ,
  h⟩ ↦ have ⟨χ, m, hx⟩ := (reindex_equiv (charName (faithfulChar k))).2.1.1 (by_contra fun _ ↦
    (@Nat.card_le_card_of_injective (rootsOfUnity 3 k) _ _ (c.scaleRoots ·.1 ∈ S) fun x y _ ↦ by
    choose l hl e using exists_pow_card_pow_eq_of_root (hi.map (scaleRootsEquiv _))
      (scaleRoots_aeval_eq_zero hξ) ((by grind
      [Set.Subsingleton] : c.scaleRoots x.1 = c.scaleRoots y.1) ▸ scaleRoots_aeval_eq_zero hξ)
    have hq4 : 4 ≤ Nat.card k := by
      have hq1 := @one_lt_card k _ _
      obtain ⟨m, hm⟩ := hq
      omega
    have hz : l = 0 := RHAuditCubicTrace.cubic_period_zero hq4
      (by simpa [scaleRootsEquiv, hc.2, hr] using hl) (hr ▸ h)
      (by simpa [mul_pow, ← map_pow, (mem_rootsOfUnity' ..).1] using (e ▸ pow_right_comm _ 3 _ :))
    cases hz
    aesop (add simp [IsLabel, aeval_def])).not_gt (by
    erw [IsCyclic.card_powMonoidHom_ker, Nat.card_units, gcd_eq_right (by lia)]; simp) :
    ∃ x ∈ rootsOfUnity 3 k, c.scaleRoots x ∉ _)
  ⟨_, (⟨·.scaleRoots _ congr($m) hq, hx⟩), fun g _ ↦ .symm (by_contra fun z ↦ by
  simp_all [MulEquiv.map_eq_one_iff, ← map_pow, ← labelChar_mul_det hc, mul_right_eq_self₀,
    labelIdem, IsLabel.scaleRoots, hc.1]
  choose P j i p using isCuspidal_greenTau.exists_charpoly_eq_pow z.1.2
  obtain ⟨⟨_ | _⟩⟩ := (dvd_prime_pow prime_three).1 ⟨_, by simpa [hr] using congr(natDegree $p)⟩,
    g.det_ne_zero <;> simp_all [Matrix.det_eq_sign_charpoly_coeff, pow_add, pow_mul',
    coeff_zero_eq_eval_zero, ← χ.pow_apply', MulChar.one_apply])⟩) (⟨c, ·.elim, by simp⟩)

#print axioms RHAuditCubicTrace.cubic_gap
#print axioms RHAuditCubicTrace.cubic_period_zero
#print axioms exists_labelIdem_eq_off_irreducible
#print axioms exists_labelIdem_eq_off_irreducible_direct_cubic_audit

open Lean in
run_cmd do
  let a := ``exists_labelIdem_eq_off_irreducible
  let b := ``exists_labelIdem_eq_off_irreducible_direct_cubic_audit
  let .thmInfo x ← getConstInfo a | throwError "missing original theorem"
  let .thmInfo y ← getConstInfo b | throwError "missing replacement theorem"
  unless x.levelParams == y.levelParams && x.type == y.type do
    throwError "AUDIT_CUBIC_TRACE exact type guard failed"
  unless x.value.getUsedConstants.contains ``frobenius_conj_pow_injOn &&
      !y.value.getUsedConstants.contains ``frobenius_conj_pow_injOn &&
      y.value.getUsedConstants.contains ``RHAuditCubicTrace.cubic_period_zero do
    throwError "AUDIT_CUBIC_TRACE direct value guard failed"
  for n in #[a,b,``RHAuditCubicTrace.cubic_gap,``RHAuditCubicTrace.cubic_period_zero] do
    let ax ← collectAxioms n
    unless ax.all (fun z => #[``propext,``Classical.choice,``Quot.sound].contains z) do
      throwError "AUDIT_CUBIC_TRACE unexpected axiom {n}"
  logInfo "AUDIT_CUBIC_TRACE_LOCAL_GUARDS_OK"
