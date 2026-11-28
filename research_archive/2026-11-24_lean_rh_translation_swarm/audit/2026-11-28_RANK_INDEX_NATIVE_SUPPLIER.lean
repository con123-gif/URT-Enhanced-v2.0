import New.Endgame.LongForms
import Lean

/-!
# Audit: native A/B already bounds the positive rank-index shell
28 November 2026. HUMAN DERIVATION / SOURCE-MATCHED; Lean candidate
PREPARED, not executed. Credit Alpöge, Sernau, Anthropic collaborators
and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, relevant state/log/protocol/continuity excerpts,
and recent peers 01220fcf (terminal guards), 0210ea89 (finite-star graph),
adcaa389 (A transports), 3f632942 (graded Gram), 9c6085d8 (B2/B3 join),
a876bb16 (prime terminal repair), 9e181ed2 (positive dyadic shell).
Prior audit c71fef20 and integration 9e181ed2 reduce the deterministic
endpoint route to a positive rank-index shell. This note CONNECTS the
actual existing A/B supplier to that shell, rather than devising a new
independent arithmetic assumption.

Native sources (grh-compact/src):
* New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05:
  Data.exists_family_covolumeSq_le, its exact independent family, index,
  near-rank and all-conjugate size conclusion; uses A and B, NOT C.
* New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a:
  Data.short_forms, Data.enough_forms; same normalized maps and rows.
* New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:
  Data.scale and budget; x1^(10^6)<=b.
* New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e:
  Data.c_ge, Data.le_of_hasLogBound, size instances for f,a,m,t.
* New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65:
  read only, NOT imported; its existing star uses A/B and C.
* New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76
  and New/Filling/Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444:
  considered sharpening the spread exponent using the 19/(2b^4) moment
  supplier. Rejected as unnecessary: the existing b^-2 already suffices.
  No new B-strengthening or optimization.

## Mathematical derivation (the actual positive proxy, not star)
For ONE native Data D put d=rowDim, B=budget, L=logB*B,
E=m^2*t*x^999 and U=x1^2*b^2+x^99+4E, exactly as audit c71fef20.
Take the EXISTING family from Data.exists_family_covolumeSq_le:
  n >= (1-4/b^2)d; 0<=delta<=5d log(1+b^2)B;
  independent y, IndexLe y delta, original all-conjugate short bound.
d>0 by the native row nonzero theorem; n<=d by independence.
Native scale gives b^2>=8, E<=L, x^99<=L and x1^2<=L.
The last inequality is decisive and was not used in the previous proxy
audit: 2 logX1 <= logB, hence x1^2<=b<=a<=L
(since x>=1, a>=xb, f>=1 and logB>=1).
Also 1+b^2<=b^3, so log(1+b^2)<=3logB.
All are native size comparisons; no changing endpoint or row witnesses.
Therefore n>=d/2>0, d<=2n and
  delta/n <= 15d L/n <=30L.
For r=(d-n)/n>=0, r<=8/b^2<=1, so r*b^2<=8.
Since U<=b^2 L+5L,
  r(L+U) <= (r*b^2)L+6rL <=14L.
Combining gives the simple actual rank-index estimate
        delta/n + ((d-n)/n)(L+U) <=44L.                 (RI)
Thus P<=45L and K<=135L by the previous POS comparison.
No C premise is needed for RI; C remains essential for passing from K
to the actual remainder, and its near-rank requirement is retained.
Importing LongForms exposes original A/B and C declarations but RI
does not use integral_forms_long, heightLe_volume_rows, or Main.
The human derivation of A/B and C remains OPEN.

## Connect exact peer SHELL
At each deterministic endpoint/quartic k and same selected prime i, retain
the fixed tolerance eta_i<=4epsilon/5 and thickness >=towerDeg/logB.
Let A_i=m_i*a_i*#thick_i>0. Then L_i/A_i<=phi(M) x^(-1/2+5eta_i)
<=phi(M) x^(beta0-1) by the previous audit (beta0=1/2+4epsilon).
At x=k^4, sum positive normalized fixed weights; RI gives
R_k<=44phi(M) k^(4beta0-4).
For 2^j<=k<2^(j+1), 4beta0-1>0, hence
  sum k^3 R_k <= 44phi(M) *2^(4beta0-1) *2^(4beta0*j).
This is precisely SHELL of 9e181ed2 on the SAME D records. The fixed
prime residue, actual row existence, C, tail and analytic consumer
requirements are not discharged by this numerical calculation.
The newly formulated rank-index arithmetic estimate is NOT an independent
bottleneck if the original A/B supplier is retained. Do not spend more
runs on separate numerical shell bounds or sharpening the spread.
An independent shortcut would have to replace a genuine A/B or C
supplier, not merely assume those original suppliers as premises.

## Executed local controls
command -v lean/lake returned no executable. Python Fraction tests:
from fractions import Fraction as F
c=0
for b in range(3,15):
 for d in range(1,51):
  for n in range(1,d+1):
   if F(n,d)<1-F(4,b*b): continue
   for L in (F(1,3),F(1),F(7)):
    for delta in (0,15*d*L):
     for U in (0,(b*b+5)*L):
      r=F(d-n,n)
      assert 0<=r<=F(8,b*b)<=1
      assert F(delta,n)+r*(L+U)<=44*L
      c+=1
assert F(4,5)*(1+1000)>44  # d=9,n=5,b=3, U ceiling dropped
assert 9*(1+105)>44        # d=10,n=1,b=10, near-rank dropped
assert c==23916
Actual output 23916 exact rational cases, 2 negative controls, zero
failures. These are scalar controls, not Lean or prime-sum evaluation.
RUN109 actual run92_squared_star_results.json and six_root_comparison.json
returned 404 on state branch; no new acceptance or failure inferred.
No duplicate replay job, no protected workflow or schedule changes.
No new native rh_scan/prune/reduce/auto/frontier execution; original
and reduced graphs, all axioms and unresolved A/B/C suppliers preserved.

RESUME HERE: in the existing authenticated LongForms workspace, compile
this file and verify exact A/B family guard and standard axiom reports;
then use the established RI connection to stop the redundant shell
search and audit an actual missing A2/B4 supplier. Do not open a second
queue job while the shared endpoint and B3 receipts are pending.
HANDOFF integration / audit / prime / mathematics.
PARTIAL for RH; AGREE with positive shell but its numerical bound follows
from original A/B. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Module Parameters Real Submodule LevelPlaces.LevelForm

namespace RHAuditNativeRankIndex

theorem scalar_bound (b d n L U δ : ℝ)
    (hb : 8 ≤ b^2) (hd : 0 < d) (hn : 0 < n) (hnd : n ≤ d)
    (hL : 0 ≤ L) (hU : U ≤ b^2*L+5*L)
    (hrank : (1-4/b^2)*d ≤ n) (hδ : δ ≤ 15*d*L) :
    δ/n + ((d-n)/n)*(L+U) ≤ 44*L := by
  have hb0 : 0 < b^2 := by linarith
  have hq : 4/b^2 ≤ (1:ℝ)/2 := (div_le_iff₀ hb0).2 (by linarith)
  have hd2 : d ≤ 2*n := by
    have hh := mul_le_mul_of_nonneg_right
      (show (1:ℝ)/2 ≤ 1-4/b^2 by linarith) hd.le
    linarith
  let r : ℝ := (d-n)/n
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hnd) hn.le
  have hrr : r ≤ 8/b^2 := (div_le_iff₀ hn).2 (by
    calc
      d-n ≤ (4/b^2)*d := by linarith
      _ ≤ (4/b^2)*(2*n) := mul_le_mul_of_nonneg_left hd2 (by positivity)
      _ = (8/b^2)*n := by ring)
  have hrb : r*b^2 ≤ 8 := (le_div_iff₀ hb0).1 hrr
  have hr1 : r ≤ 1 := hrr.trans ((div_le_iff₀ hb0).2 (by linarith))
  have hi : δ/n ≤ 30*L := (div_le_iff₀ hn).2 (by
    calc
      δ ≤ 15*d*L := hδ
      _ ≤ 15*(2*n)*L := mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left hd2 (by norm_num)) hL
      _ = 30*L*n := by ring)
  have hcost : r*(L+U) ≤ 14*L := calc
    _ ≤ r*(b^2*L+6*L) := mul_le_mul_of_nonneg_left (by linarith) hr
    _ = (r*b^2)*L+r*(6*L) := by ring
    _ ≤ 8*L+1*(6*L) := add_le_add
      (mul_le_mul_of_nonneg_right hrb hL)
      (mul_le_mul_of_nonneg_right hr1 (by positivity))
    _ = 14*L := by ring
  change δ/n+r*(L+U) ≤ 44*L
  linarith

theorem same_family_budget {P : Parameters} (D : Data P)
    {n : ℕ} {y : Fin n → D.rows} {δ : ℝ}
    (hi : LinearIndependent ℂ y)
    (hbig : (1-4/D.b^2)*D.rowDim ≤ n)
    (hindex : δ ≤ 5*D.rowDim*Real.log (1+D.b^2)*D.budget) :
    let L := D.logB*D.budget
    let U := D.x₁^2*D.b^2+D.x^99+4*((D.m : ℝ)^2*D.t*D.x^999)
    δ/(n : ℝ) + (((D.rowDim : ℝ)-(n : ℝ))/(n : ℝ))*(L+U) ≤ 44*L := by
  let L : ℝ := D.logB*D.budget
  let E : ℝ := (D.m : ℝ)^2*D.t*D.x^999
  let U : ℝ := D.x₁^2*D.b^2+D.x^99+4*E
  have hd : (0:ℝ) < D.rowDim := by exact_mod_cast D.finrank_rows_ne_zero.pos
  have hnd : (n:ℝ) ≤ D.rowDim := by
    exact_mod_cast (by simpa using hi.fintype_card_le_finrank : n ≤ D.rowDim)
  have hb : (8:ℝ) ≤ D.b^2 := D.le_of_hasLogBound
  have hb0 : 0 < D.b^2 := by linarith
  have hq : 4/D.b^2 ≤ (1:ℝ)/2 := (div_le_iff₀ hb0).2 (by linarith)
  have hn : (0:ℝ) < n := by
    have hh := mul_le_mul_of_nonneg_right
      (show (1:ℝ)/2 ≤ 1-4/D.b^2 by linarith) hd.le
    linarith
  have hL : 0 ≤ L := by dsimp only [L]; exact (HasLogBound.pos D).le
  have hE : E ≤ L := by dsimp only [E,L]; exact D.le_of_hasLogBound
  have hx : D.x^99 ≤ L := by dsimp only [L]; exact D.le_of_hasLogBound
  have hx1 : D.x₁^2 ≤ L := by dsimp only [L]; exact D.le_of_hasLogBound
  have hU : U ≤ D.b^2*L+5*L := by
    have hh := mul_le_mul_of_nonneg_right hx1 (sq_nonneg D.b)
    dsimp only [U]
    linarith
  have hlog : Real.log (1+D.b^2) ≤ 3*D.logB := calc
    _ ≤ Real.log (D.b^3) := Real.log_le_log (by positivity) D.le_of_hasLogBound
    _ = _ := by simp [Real.log_pow]
  have hB : 0 ≤ D.budget := (HasLogBound.pos D).le
  have hδ : δ ≤ 15*(D.rowDim:ℝ)*L := calc
    _ ≤ 5*D.rowDim*Real.log (1+D.b^2)*D.budget := hindex
    _ ≤ 5*D.rowDim*(3*D.logB)*D.budget :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hlog (by positivity)) hB
    _ = _ := by dsimp only [L]; ring
  exact scalar_bound D.b D.rowDim n L U δ hb hd hn hnd hL hU hbig hδ

theorem exists_native_budget_family {P : Parameters} (D : Data P) :
    ∃ n, ∃ y : Fin n → D.rows, LinearIndependent ℂ y ∧
    (1-4/D.b^2)*D.rowDim ≤ n ∧
    ∃ δ ≤ 5*D.rowDim*Real.log (1+D.b^2)*D.budget,
    D.IndexLe y δ ∧
    (∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
      exp (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget))) ∧
    δ/(n : ℝ) + (((D.rowDim:ℝ)-(n:ℝ))/(n:ℝ)) *
      (D.logB*D.budget + D.x₁^2*D.b^2+D.x^99+
       4*((D.m:ℝ)^2*D.t*D.x^999)) ≤ 44*(D.logB*D.budget) := by
  obtain ⟨n,y,hi,hbig,⟨δ,hδ,hI⟩,hshort⟩ := D.exists_family_covolumeSq_le
  refine ⟨n,y,hi,hbig,δ,hδ,hI,hshort,?_⟩
  have h := same_family_budget D hi hbig hδ
  dsimp at h
  convert h using 1 <;> ring

end RHAuditNativeRankIndex

#print axioms RHAuditNativeRankIndex.scalar_bound
#print axioms RHAuditNativeRankIndex.same_family_budget
#print axioms RHAuditNativeRankIndex.exists_native_budget_family

open Lean in
run_cmd do
  for n in #[``RHAuditNativeRankIndex.scalar_bound,
      ``RHAuditNativeRankIndex.same_family_budget,
      ``RHAuditNativeRankIndex.exists_native_budget_family] do
    let ax ← collectAxioms n
    unless ax.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "AUDIT_RANK_INDEX unexpected axiom {n}"
  let .thmInfo t ← getConstInfo ``RHAuditNativeRankIndex.exists_native_budget_family
    | throwError "missing actual family theorem"
  unless t.value.getUsedConstants.contains ``Data.exists_family_covolumeSq_le do
    throwError "AUDIT_RANK_INDEX missing native A/B supplier"
  unless t.value.getUsedConstants.contains ``RHAuditNativeRankIndex.same_family_budget do
    throwError "AUDIT_RANK_INDEX missing numerical bridge"
  logInfo "AUDIT_RANK_INDEX_NATIVE_SUPPLIER_GUARDS_OK"
