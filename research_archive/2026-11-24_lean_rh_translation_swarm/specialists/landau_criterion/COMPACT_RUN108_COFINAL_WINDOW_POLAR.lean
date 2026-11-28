import New.Endgame.OneSidedCriterion

/-!
# RUN108 — cofinal multiplicative-window positive-mass criterion on the compact pin
28 November 2026. HUMAN DERIVATION / source-matched conditional native
consumer PREPARED, NOT compiled. Credit Alpöge, Sernau, Anthropic
collaborators and Claude. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF/EXPANSION read. RUN107 repaired job status and
outputs/multiplace/run103_multiplace_receipt.json both returned 404;
no inference of failure or PASS; no duplicate build. Existing B3
checkpoint and RUN105/106 staging remain intact. Peer 33c37917
(untwisted signed mean), 3c071d55 (restricted energy), f61768e6 (weighted
fixing-mask energy), 2671a132 (weighted common trace), prime RUN97 and
RUN105 checked. This is a different, compact twisted cofinal WINDOW
consumer, not their eventual signed primitive or pair packing.
Old-pin RUN28/RUN30 tail and window machinery reused; no claim of
novelty for the scalar Chernoff constants. The new part is the positive
real-pole alternative with the actual compact signed residues and the
positive-mass producer, without an eventual pointwise bound.

Exact compact sources:
New/Endgame/OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3
  entireL_ne_zero_of_primeError_le;
New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2
  isPolar_primeError, primeError_eq_sum;
Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9
  IsPolar, IsPolar.landau, laplace_pow;
Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean 1d873bd3fef2c4ba301ce38e0469cc1817e6aa11
  exists_entireL_quadTwist_ne_zero. No Main or claimed RH import.

## 1. Exact weaker sufficient producer

Fix 1/2<beta<1. For each admissible d, require that for every eta>0
and every Y0>=e there exists Y>=Y0 with

  integral_[Y,Y^(3/2)] max(primeError(d,M,x),0) x^(-beta) dx <= Y^eta. (W)

The d is FIXED before Y tends to infinity. Windows may depend on d,
beta, eta and Y0. There is no pointwise bound outside them or at every
point inside them. In log coordinates U=log Y, E(v)=primeError(d,M,exp v),
g(v)=exp(v)E(v), this is exactly integral_U^(3U/2) g_+(v)exp(-beta v)dv
<=exp(eta U). The native eventual pointwise bound implies (W), since
the normalized integrand in log coordinates is <=1 and U/2<=exp(eta U)
eventually. Do not infer a strict converse on native arithmetic data.
This is a candidate producer reduction, not an unconditional estimate.

## 2. Compact cofinal-window Landau lemma (human derivation)

Let IsPolar E r, 0<beta<1, Re r(x)>=0 for all real x>beta, and (W)
in log coordinates as above. Then r(rho)=0 for Re rho>beta.
Take sigma=336, k=ceil(420 U), D0=sigma-beta. On Re s>2 the native
Laplace witness Phi(s) is integral_0^infty g(v)exp(-sv)dv, where
|g(v)|<=C exp(2v) for v>=0. Differentiation under the integral follows
by local domination with polynomial times an exponentially decreasing
function (same integrability justification as eventually_moment_le).
Put A_k(z)=(-1)^k Phi^(k)(z)/k!. For every real t, exact signed
cancellation before norms gives
  |A_k(sigma+it)|+Re A_k(sigma)
    <= 2 integral_0^infty g_+(v) v^k exp(-sigma v)/k!.

On the chosen window the right-hand integral without factor 2 is
<= exp(eta U) D0^(-k), since exp(-D0 v)(D0 v)^k/k!<=1.
Off it use |g(v)|<=C exp(2v), exponential tilting by +14 on the
upper tail and -14 on the lower tail, then native laplace_pow:
  T_k <= exp(-21U)/320^(k+1)+exp(14U)/348^(k+1).
As log(21/20)<=1/20, log(29/28)>=1/29 and 420U<=k<420U+1,
  sigma^k T_k <= exp(1/20)/320 + 1/348 = C_tail.
Since D0<sigma, we have on arbitrarily distant selected windows
  |A_k(sigma+it)|+Re A_k(sigma)
      <= 2(exp(eta U)+C C_tail) D0^(-k).                  (A)
This is uniform in t on the SAME chosen window and k.

Suppose there is a nonzero residue in Re>beta. Native punctured
limits imply at most simple poles in this half-plane, and a zero
residue means a removable germ there. Work with these germs, not
arbitrary assigned values at removable points. All poles have
Re<=2 by the Laplace identity; disks of radius <=D0 at Re=sigma lie
in Re>=beta. Let D be the smaller of D0 and the distance from sigma
to a nearest nonremovable pole in the OPEN D0-disk, or D0 if none.
Compactness of slightly enlarged disks within Re>0 gives finiteness.

CASE R: a nearest pole at distance D<D0 is real and NO equally near
nonreal pole exists. It is unique (all poles lie left of sigma).
Its coordinate a=sigma-D>beta and its residue c=r(a) is nonzero.
It is real by conjugation of the real Laplace integral and meromorphic
continuation; hence c>0 by the native real residue premise. Subtract
c/(s-a); the remainder is analytic on a larger disk. Choose e>D but
smaller than D0 and any other pole distance. Cauchy estimates give
  Re A_k(sigma) >= (c/D)D^(-k)-M e^(-k).
The left side of (A) at t=0 is at least Re A_k(sigma). Choose
0<eta<420 log(D0/D). Multiply (A) by D^k and send selected U to infinity;
both (D/e)^k and exp(eta U)(D/D0)^k tend to zero. Contradiction.

CASE C: a nearest pole inside D0 is nonreal (including a tie with a
real pole), or D=D0 and there exists the supposed pole rho with
Re rho>beta. Shift the center vertically to its imaginary part; its
distance becomes strictly less than D (in the second case, less
than D0). Perturb the center slightly vertically to avoid all ties
between distinct poles within a slightly enlarged disk of radius
less than D. Finitely many pair tie heights are forbidden; if two
poles have equal imaginary part, equal distances would require
reflection across Re=sigma, impossible because both lie to its left.
The new center z=sigma+it has a unique nearest pole p at distance
d<D, nonzero residue c. Choose d<e<D smaller than other pole
distances. Subtract c/(s-p) and use Cauchy at z, and use Cauchy
without subtraction at sigma (analytic in its open D-disk):
  |A_k(z)|+Re A_k(sigma) >= (|c|/d)d^(-k)-M e^(-k).
Choose 0<eta<420 log(D0/d) after fixing these centers, BEFORE
selecting the arbitrarily distant windows promised for this eta.
Multiply (A) by d^k and let U tend to infinity. Contradiction.
The cases exhaust all possible poles in Re>beta. This proves
the human lemma. Negative real residues cannot be silently admitted:
E(v)=-exp((a-1)v), beta<a<1, gives zero positive mass on every
window but residue -1 at a. In particular the real-pole sign
condition is essential; lack of real poles is NOT needed.

## 3. Actual compact caller and remaining scope

Use native exists_entireL_quadTwist_ne_zero at beta and |Im rho|,
with d in the original unit class. This picks the SAME d for all
characters and avoids twisted real zeros in (beta,1), as well as
twisted zeros at rho. In isPolar_primeError the residue is
(sum base orders - sum twisted orders)/(phi(M)rho(1-rho)).
At real r in (beta,1) it is nonnegative; at r>=1 the native
nonvanishing gives zero orders (r=1 removable). At rho with
beta<Re rho<1 a base zero makes the sum strictly positive,
so the residue is nonzero. Apply the cofinal lemma just proved.
The original principal change-level and functional equation
transfer are unchanged. Thus (W) for each fixed admissible d,
for every beta arbitrarily close to 1/2, suffices for RH. It
also combines with the existing divergent subset selection, but
that selection is not duplicated here. No arithmetic bound (W),
A/B/C supplier, or full RH closure established.

Original selected source graph: entireL_ne_zero_of_primeError_le
 -> native IsPolar.landau + isPolar_primeError + twist selection.
Candidate: same caller -> cofinal-window Landau lemma + SAME
isPolar_primeError + SAME twist selection. All original graphs
and axioms retained. Proof of cofinal lemma above is human, not
an elaborated Lean declaration. Below scalar certificate and actual
native-caller adapter are conditional on that exact lemma.
Do not mistake hWindowLandau for a proved formal theorem.

Executed this run: exact original source blob and unique native
Landau-call anchor; 16000 exact integer ceiling/tail comparisons
(U=n/d, 1<=d<=40, d<=n<d+400), plus 2 damaged-k controls (too large
upper-tail, too small lower-tail). All accepted as expected.
No local Lean execution, no new rh_scan/prune/reduce/auto/frontier,
kernel, graph or axiom acceptance. No claimed speedup.
RESUME HERE: independently audit the two-case cofinal Landau proof,
then port it using native laplace_pow and the analytic derivative
suppliers in the authenticated analytic workspace; check the
actual caller below without hWindowLandau as a premise and run
constructor-inclusive graph/axiom audit. Existing RUN107 six-root
B3 repair remains in the shared queue; do not duplicate it.
HANDOFF integration / prime / audit. RH OPEN.
-/

open Complex Filter Nat Real Set MeasureTheory Topology

namespace RHCompactWindow108

def WindowMass (E : ℝ → ℝ) (β : ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∀ U₀ : ℝ, ∃ U : ℝ, max 1 U₀ ≤ U ∧
    (∫ v in Icc U (3 * U / 2), max (E v) 0 * Real.exp ((1-β)*v)) ≤
      Real.exp (η * U)

theorem tail_exponents {U k : ℝ} (hU : 1 ≤ U)
    (hk : 420 * U ≤ k) (hk' : k ≤ 420 * U + 1) :
    -21 * U + k / 20 ≤ 1 / 20 ∧ 14 * U - k / 29 ≤ 0 := by
  constructor <;> linarith

def WindowLandau : Prop :=
  ∀ {E : ℝ → ℝ} {r : ℂ → ℂ} {β : ℝ}, IsPolar E r →
    0 < β → β < 1 → (∀ x : ℝ, β < x → 0 ≤ (r x).re) →
    WindowMass E β → ∀ {ρ : ℂ}, β < ρ.re → r ρ = 0

-- Exact source-native caller after substituting the stated human lemma.
-- The new analytic premise is explicit; no proof of it is smuggled in.
lemma entireL_ne_zero_of_primeError_window {M} [NeZero M]
    {a : ZMod M} {β : ℝ} (hβ : 1 / 2 < β) (hβ1 : β < 1)
    (ha : IsUnit a) (hWindowLandau : WindowLandau)
    (h : ∀ d : Primes, d = a → (d.1 % 8 = 7 ∧ M.Coprime d) ∧
      WindowMass (primeError d M ·.exp) β)
    (ρ : ℂ) (hρ : β < ρ.re) (χ : DirichletCharacter ℂ M) :
    entireL χ ρ ≠ 0 := by
  let ⟨d, e, hZ⟩ := exists_entireL_quadTwist_ne_zero |ρ.im| hβ ha (by grind)
  use by_cases (entireL_ne_zero χ) (flip ?_ (hWindowLandau
    ((h d e).1.elim isPolar_primeError) (by bound) hβ1
    (le_total · 1 |>.rec ?_ ?_) (h d e).2 hρ)) <;>
    simp +contextual (maxDischargeDepth := 3) [le_of_lt, div_re,
    (tendsto_sub_mul_logDeriv_entireL _).1.2, *, normSq, entireL_ne_zero, (hβ.trans hρ).trans',
    ← cast_sum, tendsto_sub_mul_logDeriv_entireL, ne_of_apply_ne re, ne_of_gt]; bound

#print axioms tail_exponents
#print axioms entireL_ne_zero_of_primeError_window
end RHCompactWindow108
