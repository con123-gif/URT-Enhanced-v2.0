import New.Endgame.ShortAndEnough
import Lean

/-!
# Audit — the native canonical geometry cost is NONNEGATIVE
28 November 2026. Source-matched HUMAN PROOF; Lean candidate PREPARED,
not executed. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF and relevant state/log/protocol/continuity read.
Recent peers 04a1d0ee (sparse Abel), 02ff68ae (primitive ODE),
c480abc9 (selected energy severity), 582741f9 (star junction),
30be9799 (sharp pair selector), 906d9a85 (finite fit/star), 3dc1fd2e
(normalized C replay) inspected. Searches for canonical-cost nonnegativity,
rank-deficit positivity, positive proxy and rank-deficit cancellation
returned no matching commit. This is a correction of the signed-cost
interpretation of our own a94c86d6 and 61678a49, not another smoothing
transform or the peer's energy severity predicate.

## 1. Actual sign audit, not a scalar-model assumption

Native source:
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:
  Data.scale, x=exp logX, x1=exp logX1, b=exp logB, budget=f a logB^3.
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e:
  HasLogBound.pos, Data.le_of_hasLogBound and the m,f,a bounds.
- New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a:
  Data.abs_mainHeight_add_remainder_le, lines 74–81 (crude size
  argument, not the star or A/B/C); Data.IndexLe, lines 128–132.
- New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05:
  heightLe_volume_ratio_sq uses 2E <= 2L by native log-size calculus.
- New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65:
  the original star proof supplies the exact independent-card <=
  finrank comparison. No Main import in the new module.
- Previous exact C candidate c87d7363, RUN98 36b56f4a2ec3b61a913ed134f20772a26f9e3c04,
  canonical cost audit 78b423b0c5a71f817c3a3ac97f9b1e644bb4f897,
  normalized budget/tail RUN100 b5dc0f6289561c097357e69a05998efdd47d751c.

Retain ONE native D at each prime/scale, the SAME independent rows
y : Fin n -> D.rows, n>0, IndexLe y delta, same all-conjugate short
volume witness, and same thickness guard as a94c86d6. Use d=rowDim
(not the auxiliary prime), L=logB*budget, H=mainHeight,
E=m² t x^999, U=x1² b² + x^99 + 4E, A=m*a*#thick>0.
The canonical numerical upper cost from RUN98/C is
    K = 2L + [(d-n)(L+U-H)+dE+2delta]/n.
No assumption on the sign of H or the actual remainder is made.

However, on actual Data the purported signed cancellation of these
geometry costs is unavailable:
* n<=d by independent-card <= finrank, so r=(d-n)/n>=0.
* delta>=0 by taking the EMPTY finite set U in Data.IndexLe.
  No additional integrality assumption is needed for this sign.
* 0<=E<=L by the native size bounds (same comparison used by
  LongForms.heightLe_volume_ratio_sq), and L>=0.
* |H| <= b² x^99, dropping the nonnegative m*|remainder| from the
  native crude bound. The actual scale hierarchy gives
  2*x^99 <= x1² (use Data.le_of_hasLogBound; analytically
  logX1>=10^6 logX and logX>=100 log logB>=100*10^12*64).
  Thus 2|H| <= b² x1² <= U, with U>=0.
Consequently L+U-H>=L+U/2>=0. In particular ALL summands in K are
nonnegative, including the allegedly signed rank-deficit term.
This does not assert the remainder or primeError is nonnegative.
The reciprocal-height witness is still conditional on the retained
row and C hypotheses; the sign proof itself does not need C.

## 2. Replace signed geometry by one positive proxy, two-sided control

Write I=delta/n>=0 and r=(d-n)/n>=0. Exact algebra gives
    K = 2L + E + 2I + r*(L+U-H+E).
Define the nonnegative proxy
    P = L + I + r*(L+U).
Since 0<=E<=L and |H|<=U/2,
    (L+U)/2 <= L+U-H+E <= 3*(L+U).
Also 2L+2I <= 2L+E+2I <= 3L+2I.
Therefore
                     P/2 <= K <= 3P.                 (POS)
This is a source-matched bound on the EXISTING canonical cost; no
new independent row family, comparison of different records, or
new arithmetic estimate is asserted. It directly rejects a route:
one cannot hope that negative height/rank terms from different
primes or scales cancel positive geometry costs at this interface.
The signed representation is correct algebraically, but it does
not permit cancellation of the native canonical geometry terms.
It is still possible for a different, sharper underlying C estimate
to create a smaller genuine bound; no global no-go is claimed.

## 3. Consequence for the actual cumulative / sparse-Abel caller

Fix the SAME eligible finite real-safe block B, M=18480, positive
normalized log(p)/p weights, fixed P_i and fixed eta_i>0 before the
quartic scale grows. All former row, density and residue conditions
stay. At each x=k^4 choose the SAME native D_i and witnesses in the
two costs. Let P_k = sum_i w_i P_i/A_i and K_k = sum_i w_i K_i/A_i.
By (POS), P_k/2 <= K_k <= 3 P_k. No cancellation across primes.

The exact full/partial-cell weights in audit 61678a49 and sparse
Abel 04a1d0ee are nonnegative and sum to the cell length. Apply their
same quadrature to P_k, K_k and signed tails T_k. For ANY prefix
including a partial cell, this gives
    Q_P(X)/2 - C_tail <= Q(X) <= 3 Q_P(X) + C_tail
provided the total absolute tail contribution is bounded by C_tail.
This guard is important; a one-sided bound on T is NOT enough to
infer necessity of the positive cost. For example K=z, T=-z,
z arbitrarily large, satisfies K+T=0 and T<=0.

The guard has a concrete source-faithful implementation on the
deterministic endpoint log x1=(10^6 log x)^2 of audit 1ee12799:
fixed-modulus PNT gives |T_i|=O(x^-A0) for every fixed A0>0,
using towerDeg/#thick<=logB=x^eta_i, with constants depending on
the fixed prime/block. Take A0=2. Each quartic cell has length
<=15 k^3 and the maximum absolute endpoint tail is O(k^-8);
the total is bounded by a finite initial contribution plus a
constant times sum k^-5. This uses the earlier explicit VK tail
proof and not RH. It is a restriction on the selected-record
route: the deterministic endpoint must have its OWN row witnesses.
The older endpoint replacement for numerical S alone did NOT
transport row families, and we do not claim an equivalence with
arbitrary-endpoint witnesses. Equivalence here is at the SAME
deterministic records and same quadrature, up to multiplicative
and additive fixed constants, not with the identical numerical
constant. No new literature theorem imported.

There is also one already controlled piece of P. Since
f=phi(M)*towerDeg and #thick>=towerDeg/logB, m>=sqrt(x),
    L/A = f logB^4/(m #thick)
        <= phi(M) x^(-1/2+5 eta_i).
Use the actual Data.m_mem and Parameters.card_infinitePlace_E.
For eta_i<=4epsilon/5, and beta0=1/2+4epsilon<1, the contribution
of this term to the quartic quadrature is O(X^beta0): the ratio
between adjacent quartics is at most 16, so the chord is bounded
by a fixed multiple of x^(beta0-1); integrate. Fixed finite
weights preserve this. Thus, on that deterministic-endpoint
subroute, the one remaining nonnegative arithmetic estimate is
the prefix bound on
    sum_i w_i / A_i * [delta_i/n_i +
                        (d_i-n_i)/n_i * (L_i+U_i)].      (RANK-INDEX)
At the sparse checkpoints already permitted by 04a1d0ee, an
O(X^beta0) quadrature estimate of (RANK-INDEX) is equivalent to
the previous canonical Q=O_upper(X^beta0) premise at those same
records, using (POS) and bounded absolute tails. The nonnegative
proxy eliminates the misleading cancellation search, not the
actual existence of rows or rank/index estimate. No uniformity
in an increasing block or changing prime weights is assumed.
The original unconditional A/B/C reconstruction still remains open.
No claim that proving (RANK-INDEX) is easier than native A/B.

## 4. Executed tests and native boundary

Actual local command -v lean/lake gave no paths. Exact Python
Fraction regression executed in local container:
  21,000 canonical/proxy scalar checks (including the exact
  expansion), 6,561 positive-weight signed-tail aggregate checks,
  4 negative controls, zero assertion failures.
Reproduce:
from fractions import Fraction as Q
from itertools import product
ncheck=0
for d,n,L,E,U,H,de in product(range(1,7),range(1,7),range(4),range(4),range(7),range(-3,4),range(4)):
 if n>d or E>L or 2*abs(H)>U: continue
 r=Q(d-n,n); I=Q(de,n)
 K=2*L+Q((d-n)*(L+U-H)+d*E+2*de,n)
 P=L+I+r*(L+U)
 assert K==2*L+E+2*I+r*(L+U-H+E)
 assert 0<=P/2<=K<=3*P
 ncheck+=1
nweighted=0
for a,b,r,s,c,d,t,u in product(range(1,4),range(1,4),range(3),range(3),range(3),range(3),[-1,0,1],[-1,0,1]):
 p=a*r+b*s
 k=a*Q(r,2)*(1+c)+b*Q(s,2)*(1+d)
 q=k+a*t+b*u; err=a*abs(t)+b*abs(u)
 assert Q(p,2)-err<=q<=3*p+err
 nweighted+=1
for z in [1,10,1000]:
 assert z+(-z)==0 and -z<=0
assert 2*1+Q((2-1)*(1+1-10),1)<0
assert (ncheck,nweighted)==(21000,6561)

These are exact scalar/weight controls, NOT native execution or
evaluation of prime sums. The new Lean file imports ShortAndEnough
only, and duplicates the exact scalar canonicalCost definition
verbatim (namespace separate); compare its definition to the
weighted-cost module when both are available. No claimed theorem
import, no new native rh_scan/prune/reduce/auto/frontier, no new
graph closure, no queue/protected workflow/schedule modification.
Preserve all prior original/reduced graphs, axioms and unresolved
premises. Source-level delta: native crude H + scale + IndexLe
empty + independent-card + size E<=L -> (POS) -> existing
positive quadrature -> (RANK-INDEX) at fixed deterministic records.
The previous signed transport remains sound; its suggested
geometry cancellation mechanism is corrected.

RESUME HERE: at the existing retained ShortAndEnough workspace,
compile this candidate and exact prior canonicalCost comparison,
check all three native sign/axiom roots, then use (POS) to direct
the arithmetic attempt to a single nonnegative rank-index
quadrature estimate (or the existing near-rank/index suppliers)
on the SAME deterministic records. Do not duplicate the pending
C2 graph, ODE or A/B replay jobs. HANDOFF math/prime/integration/audit.
PARTIAL for RH, DISAGREE with the proposed signed-geometry
cancellation mechanism; RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Module Parameters Real Submodule LevelPlaces.LevelForm

namespace RHAuditCanonicalPositivity

theorem scalar_bounds (L E U H I r : ℝ)
    (hL : 0 ≤ L) (hE : 0 ≤ E) (hEL : E ≤ L)
    (hU : 0 ≤ U) (hH : 2*|H| ≤ U)
    (hI : 0 ≤ I) (hr : 0 ≤ r) :
    (L+I+r*(L+U))/2 ≤ 2*L+E+2*I+r*(L+U-H+E) ∧
    2*L+E+2*I+r*(L+U-H+E) ≤ 3*(L+I+r*(L+U)) := by
  have hh : H ≤ U/2 := by linarith [le_abs_self H]
  have hl : -U/2 ≤ H := by linarith [neg_abs_le H]
  have hlo : (L+U)/2 ≤ L+U-H+E := by linarith
  have hhi : L+U-H+E ≤ 3*(L+U) := by linarith
  have lo := mul_le_mul_of_nonneg_left hlo hr
  have hi := mul_le_mul_of_nonneg_left hhi hr
  constructor <;> nlinarith only [lo, hi, hL, hI, hE, hEL]

theorem index_nonneg {P : Parameters} (D : Data P) {n : ℕ}
    {y : Fin n → D.rows} {δ : ℝ} (hI : D.IndexLe y δ) : 0 ≤ δ := by
  obtain ⟨e,he,_⟩ := hI
  simpa using he (∅ : Finset ℕ)

noncomputable def canonicalCost {P : Parameters} (D : Data P) (n : ℕ) (δ : ℝ) : ℝ :=
  2*(D.logB*D.budget) +
  (((D.rowDim : ℝ)-(n : ℝ)) *
    (D.logB*D.budget +
      (D.x₁^2*D.b^2+D.x^99+4*((D.m : ℝ)^2*D.t*D.x^999)) -
      D.mainHeight) +
    D.rowDim*((D.m : ℝ)^2*D.t*D.x^999)+2*δ)/(n : ℝ)

noncomputable def positiveProxy {P : Parameters} (D : Data P)
    (n : ℕ) (δ : ℝ) : ℝ :=
  D.logB*D.budget + δ/(n : ℝ) +
    ((D.rowDim : ℝ)-(n : ℝ))/(n : ℝ) *
      (D.logB*D.budget + (D.x₁^2*D.b^2+D.x^99+4*((D.m : ℝ)^2*D.t*D.x^999)))

theorem native_cost_comparison {P : Parameters} (D : Data P)
    {n : ℕ} {y : Fin n → D.rows} {δ : ℝ} (hn : 0 < n)
    (hi : LinearIndependent ℂ y) (hI : D.IndexLe y δ) :
    positiveProxy D n δ / 2 ≤ canonicalCost D n δ ∧
    canonicalCost D n δ ≤ 3 * positiveProxy D n δ := by
  let L : ℝ := D.logB * D.budget
  let E : ℝ := (D.m : ℝ)^2 * D.t * D.x^999
  let U : ℝ := D.x₁^2*D.b^2+D.x^99+4*E
  let I : ℝ := δ/(n : ℝ)
  let r : ℝ := ((D.rowDim : ℝ)-(n : ℝ))/(n : ℝ)
  have hnR : 0 < (n : ℝ) := by exact_mod_cast hn
  have hnd : (n : ℝ) ≤ D.rowDim := by
    exact_mod_cast (by simpa using hi.fintype_card_le_finrank : n ≤ D.rowDim)
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr hnd) hnR.le
  have hIn : 0 ≤ I := div_nonneg (index_nonneg D hI) hnR.le
  have hL : 0 ≤ L := by
    dsimp only [L]
    exact (mul_pos (HasLogBound.pos D) (HasLogBound.pos D)).le
  have hE : 0 ≤ E := by dsimp only [E]; positivity
  have hEL : E ≤ L := by
    dsimp only [E,L]
    exact D.le_of_hasLogBound
  have hU : 0 ≤ U := by dsimp only [U]; positivity
  have hcr := D.abs_mainHeight_add_remainder_le
  have hterm : 0 ≤ (D.m : ℝ)*|D.remainder| := by positivity
  have habs : |D.mainHeight| ≤ D.b^2*D.x^99 := by linarith only [hcr,hterm]
  have hscale : 2*D.x^99 ≤ D.x₁^2 := D.le_of_hasLogBound
  have hH : 2*|D.mainHeight| ≤ U := by
    calc
      _ ≤ 2*(D.b^2*D.x^99) := by linarith
      _ = D.b^2*(2*D.x^99) := by ring
      _ ≤ D.b^2*D.x₁^2 := mul_le_mul_of_nonneg_left hscale (sq_nonneg _)
      _ ≤ U := by
        dsimp only [U]
        have hx : 0 ≤ D.x^99 := by positivity
        nlinarith only [hx,hE]
  have hEq : canonicalCost D n δ = 2*L+E+2*I+r*(L+U-D.mainHeight+E) := by
    change 2*L+(((D.rowDim : ℝ)-(n : ℝ))*(L+U-D.mainHeight)+D.rowDim*E+2*δ)/(n : ℝ) =
      2*L+E+2*I+r*(L+U-D.mainHeight+E)
    dsimp only [I,r]
    field_simp [ne_of_gt hnR] <;> ring
  change (L+I+r*(L+U))/2 ≤ canonicalCost D n δ ∧
    canonicalCost D n δ ≤ 3*(L+I+r*(L+U))
  rw [hEq]
  exact scalar_bounds L E U D.mainHeight I r hL hE hEL hU hH hIn hr

end RHAuditCanonicalPositivity

#print axioms RHAuditCanonicalPositivity.scalar_bounds
#print axioms RHAuditCanonicalPositivity.index_nonneg
#print axioms RHAuditCanonicalPositivity.native_cost_comparison

open Lean in
run_cmd do
  for n in #[``RHAuditCanonicalPositivity.scalar_bounds,
      ``RHAuditCanonicalPositivity.index_nonneg,
      ``RHAuditCanonicalPositivity.native_cost_comparison] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "AUDIT_COST_POSITIVITY unexpected axiom {n}: {axs}"
  let .thmInfo info ← getConstInfo ``RHAuditCanonicalPositivity.native_cost_comparison
    | throwError "missing comparison theorem"
  for n in #[``Data.abs_mainHeight_add_remainder_le,
      ``RHAuditCanonicalPositivity.scalar_bounds,
      ``RHAuditCanonicalPositivity.index_nonneg] do
    unless info.value.getUsedConstants.contains n do
      throwError "AUDIT_COST_POSITIVITY missing supplier {n}"
  logInfo "AUDIT_CANONICAL_COST_POSITIVITY_GUARDS_OK"
