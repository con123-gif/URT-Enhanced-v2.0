import New.Endgame.OneSidedCriterion
import Lean

/-!
# RUN113 Landau — pool signed prime deficits BEFORE the positive part
28 November 2026. Conditional human analytic reduction, two finite Lean
certificates PREPARED (not elaborated), exact finite regression executed.
No new native theorem or deep dependency retirement. Credit Alpöge,
Sernau, Claude and collaborators.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: current mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e; five URT checkpoint
blobs 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c inspected,
AGENTS, SWARM/HANDOFF/EXPANSION excerpts and continuity read.
Actual baseline receipt blob a8b088f03046dd180861e4427697af3b38b1697a
run 46167991747 re-read: terminal compiler and graph exit 0,
standard axioms, human assembly and original full replay false.
Peer RUN111 integration d2236eb1aa6c03674744f88c316572e528a1fad5
and its actual terminal 46180107827 retained. Both original signed
heights and quantitative factorisation remain live. Do not duplicate
the peer RUN112/113 integration repairs or RUN115 scalar replay.

Source anchors re-read:
grh-compact/src/New/Endgame/PrimeError.lean
63eb3d79d95ad815878e623b96f237240058c8e2, lambdaClass, isPolar_primeError.
grh-compact/src/New/Endgame/OneSidedCriterion.lean
93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3, entireL_ne_zero_of_primeError_le.
grh-compact/src/Lib/Analytic/Landau/PolarLandau.lean
6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9, IsPolar, landau,
quadTwist_ne_one, entireL_ne_zero, tendsto_sub_mul_logDeriv_entireL.
grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11, zero_density_quadTwist.
RUN109 narrow-window source at commit 4fd75b54bef09eb0635b38731f9a761c1dcc0a42,
RUN111 de62e51fcb19b64de11c1f73a2ba699ce52ba22d, RUN112
afb7c6046928e41c832b1e8d41c6701ca782f9dd re-read. Commit search
"pooled Landau" returned RUN112 only; "multiplicity twist",
"aggregate prime deficit", "signed pool" returned no matches.
Search not exhaustive. No claim of historical novelty.

## 1. Dynamic path and remaining resistance

RUN112's fixed pool supplies a single recurrent d via cardinality.
First try summing the positive masses for that pool: no cancellation,
and its asynchronous per-d windows do not imply common windows.
Backtrack from requiring simultaneous individual control. Try a single
SIGNED sum before the positive part. This merges the count kernels
and permits cancellation, but a few bad d may have multiple zeros;
a count of bad d alone cannot certify the aggregate residue. Also
negative real residues can invalidate Landau even if complex residue
is nonzero. Retain these two separate guards.

Resolve multiplicity by the elementary disk bound below, then recompute:
discard only real-axis bad twists (independent of the target height);
keep complex-zero twists and use the density times multiplicity bound
at any fixed target. This uses the same d,M, beta, fixed finite pool
and the already derived RUN109/111 polar transport. The pool must be
fixed before taking windows to infinity. Moving cutoff/CRT stays
rejected by RUN112. Do not merge asynchronous RUN112 with common
pooled-window context; these are alternative sufficient targets, with
no claimed strict logical ordering for actual primes.
The only new arithmetic producer is the pooled signed deficit. Real
zero selection and target multiplicity estimate are unconditional
analytic reductions using native density, not assumptions of RH.

## 2. Unconditional multiplicity bound for any nonprincipal twist

Fix target rho with beta < Re rho < 1, beta > 1/2. Let t=Im rho.
For any nonprincipal Dirichlet character chi modulo Q=Md, including
imprimitive characters, let S(u)=sum_(n<=u) chi(n). Period sum zero
and |chi(n)|<=1 give |S(u)|<=Q. For Re z>0, partial summation gives
L(z,chi)=z*integral_1^infinity S(u) u^(-z-1) du.
Equality first on Re>1 and then analytic continuation; absolute
convergence and local exponential domination on Re>0. Native
quadTwist_ne_one makes entireL equal to the ordinary L-function
for every eligible twist. At z0=2+it, Euler product inverse,
or absolutely convergent reciprocal Mobius series, gives
|L(z0,chi)| >= 1/zeta(2) > 1/2. On the disk |z-z0|<=7/4,
Re z>=1/4, |z|<=|t|+4, hence |L(z,chi)|<=4Q(|t|+4).
The target is strictly inside radius 3/2. Jensen's disk formula
(or divide out its multiplicity many disk Blaschke factors, whose
boundary modulus is one, then apply maximum modulus at z0) gives
   ord_rho L(z,chi) * log(7/6)
       <= log(8Q(|t|+4)).
For Blaschke proof: translate center to 0, a=rho-z0 !=0,
R=7/4, B_a(w)=R(w-a)/(R^2-conj(a)w), so |B_a|=1 on |w|=R,
|B_a(0)|=|a|/R < 6/7. Divide by B_a^m, removing the zero at a;
the quotient is analytic on a neighborhood of the closed disk.
Apply maximum modulus at 0 and use the two explicit bounds above.
No assertion about zero-free region beyond Re>=1 used.
Sum over the fixed phi(M) characters: the total twisted order at
rho for each d<=D is bounded by
   B(D,t)=phi(M)*log(8MD(|t|+4))/log(7/6).
This is O_(M,t)(log D), uniform in d<=D. All logs natural.

## 3. A single pooled arithmetic target

Fix M=18480, a=9239, a unit forcing d=7 mod 8.
For beta in (1/2,1), define S_D to be ALL eligible primes d<=D,
d=a mod M, except those for which ANY twist xi mod M has a REAL
zero at x>=beta. (No imaginary-height restriction on the good pool
other than excluding real zeros.) It is fixed given beta,D.
Native zero_density_quadTwist with eta=(beta-1/2)/9 and height 0,
union over the finitely many xi, bounds removals by O(D^q),
q=1-(beta-1/2)/18 < 1. Fixed modulus PNT gives
   |S_D| ~ D/(phi(M)*log D).
At the particular target rho the number of d<=D with ANY twist
zero at rho is <= C_rho D^q by the same density theorem at
height |Im rho|. Thus
   sum_(d in S_D) sum_xi ord_rho entireL(quadTwist xi d)
       <= C_rho D^q B(D,t)
       = o(|S_D|).
Indeed D^(q-1) log(D)^2 ->0. For every sufficiently large D,
this sum is strictly less than |S_D|; the pool is nonempty.
The bound is for a FIXED target rho, not uniform in height.

For fixed S=S_D let
   A_S(u)=sum_(p<=u, p prime, p=1 mod M)
           log p * ( |S| - sum_(d in S) (p/d) ).
Thus A_S is exactly the sum of RUN111 prime-only counts A_d.
Here Legendre symbols include zero when p=d (no replacement
with signs +/-1); all weights nonnegative. Define
   J_S(Y)=integral_Y^(Y^(1+delta))
     [ log(2)/phi(M) - (1/|S|)*integral_x^(2x) A_S(u)/u^2 du ]_+
     x^(-beta) dx.
The new sufficient arithmetic statement (P) is:
For beta in a family approaching 1/2 from above, there exist
arbitrarily large D with S_D nonempty and a fixed delta in (0,1]
(which may depend on beta,D) such that for every epsilon>0 and
Y0 there exists Y>=max(2,Y0) with J_(S_D)(Y)<=Y^epsilon.
D and delta must be fixed BEFORE epsilon,Y0. No uniformity in D
is required. This is ONE pooled inequality, not one per prime d
or the sum of their individual positive parts.

Proof of (P) => RH, conditional on the RUN109 human Landau transport:
Assume a zeta zero rho in right half-strip, choose beta<Re rho
from the family. Choose a qualifying D large enough for the
multiplicity estimate above. For each d let E_d(v)=primeError d M
(exp v), F_d(v)=E_d(v)-E_d(v+log 2), using ALL prime powers.
Define F_S=|S|^(-1) sum_d F_d. Finite sums with real constants
preserve measurability, O(exp v), meromorphic transform and simple
pole residue identities in IsPolar. RUN111 finite difference gives
   r_S(s) = (1-2^(s-1))/(phi(M)*s*(1-s))
      * [sum_xi ord_s entireL(xi)
        - (1/|S|)*sum_(d in S) sum_xi ord_s entireL(quadTwist xi d)].
At real s in (beta,1), second term zero by definition of S;
first nonnegative, prefactor positive. At real s>=1 all native
orders zero and residues vanish, including s=1 by RUN111
multiplier and analyticity. At rho the principal mod M entireL
has a zero (native modulus bridge, finite Euler factors nonzero
for Re rho>0); base order sum >=1. The averaged twist order <1
by the proved multiplicity estimate, so the bracket is strictly
positive. Prefactor nonzero since 0<Re rho<1. Thus r_S(rho)!=0.

RUN111 exact finite difference and omission of nonnegative higher
prime powers imply
   F_S(log x) <= log(2)/phi(M)
                      - (1/|S|)*integral_x^(2x) A_S(u)/u^2 du.
Therefore (P) implies RUN109's cofinal positive mass premise
for F_S, with the SAME fixed pool and delta. RUN109 then forces
r_S(rho)=0, contradiction. Native reflection finishes RH-only.
No upstream Main/RH theorem imported. (P) is still OPEN; the
RUN109/111 and new pooled IsPolar transports need independent
review and native replay. All A/B/C and original/reduced graphs
remain live. No claim of closure or of general O(N) proof search.

## 4. Exact benefit and controls

For real deficits f_d, [sum_d f_d]_+ <= sum_d [f_d]_+,
with possible strict cancellation, e.g. f=(2,-3). Consequently
a common-window sum of individual positive masses would imply
the pooled bound (constant absorbed in epsilon slack), but the
reverse is not generally valid. RUN112 individual asynchronous
qualification does not imply this common-window version.
The real-zero filter is essential to the stated sign proof:
one bad twist can create a negative real residue even if there
are many complex-good twists. The multiplicity guard is essential:
one bad twist of order 3 in a pool of size 3 cancels a unit base
order, despite a majority of zero-free twists. These are algebraic
controls, not assertions that these exact multiplicities occur
in native L-functions.

Executed connector JavaScript exact small-integer test below:
vectors=32768, admissible=3125, positive=21,
pooled_cases=3125, strictCancellation=2640, negative_controls=3.
Finite regression checks the two aggregation statements, not
prime asymptotics, Jensen, or the analytic Landau implication.
No local lean/lake (command -v both returned nothing);
no new CI execution, no new rh_scan/prune/reduce/auto/frontier
or dependency audit. Native finite certificates below PREPARED.

let vectors=0,admissible=0,positive=0,strictCancellation=0;
const n=5,B=3;
for(let z=0;z<4**n;z++){
 let x=z,m=[];for(let i=0;i<n;i++){m.push(x%4);x=Math.floor(x/4)}
 for(let mask=0;mask<2**n;mask++){
  vectors++;if(m.some((v,i)=>v&&!(mask&(1<<i))))continue;
  admissible++;
  let b=0;for(let i=0;i<n;i++)b+=!!(mask&(1<<i));
  const total=m.reduce((a,b)=>a+b,0);
  if(total>b*B)throw Error("multiplicity bound");
  if(b*B<n){if(n-total<=0)throw Error("residue sign");positive++}
 }
}
for(let z=0;z<5**n;z++){
 let x=z,v=[];for(let i=0;i<n;i++){v.push(x%5-2);x=Math.floor(x/5)}
 let p=Math.max(0,v.reduce((a,b)=>a+b,0)),q=v.reduce((a,b)=>a+Math.max(0,b),0);
 if(p>q)throw Error("positive part");if(p<q)strictCancellation++;
}
if(3-[3,0,0].reduce((a,b)=>a+b,0)!==0)throw Error("strict budget control");
if(3-[4,0,0].reduce((a,b)=>a+b,0)>=0)throw Error("count-only control");
if(Math.max(0,2-3)!==0||Math.max(0,2)+Math.max(0,-3)!==2)throw Error("signed pooling control");

RESUME HERE: derive (P) for a fixed S_D using a joint estimate of
the Legendre sum in A_S(u) as u goes to infinity; do not exchange
the D and window limits. Share this exact pooled criterion with
prime and audit lanes; retain RUN112 as alternative. For native
replay use the existing authenticated compact workspace and
verify the two finite certificates, then the polar transport;
do not cold-build or claim PASS before actual receipt.
HANDOFF prime/audit/integration. Human proof OPEN, no protected
edits or schedule changes.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

namespace RHLandau113
open Finset

/-- Finite residue margin with multiplicity, rather than a count of bad twists. -/
theorem pooled_residue_margin {ι : Type*} [DecidableEq ι]
    (S bad : Finset ι) (m : ι → ℝ) (B : ℝ)
    (hB : 0 ≤ B) (hcap : ∀ i ∈ S, m i ≤ B)
    (hzero : ∀ i ∈ S, i ∉ bad → m i = 0)
    (hsize : (bad.card : ℝ) * B < (S.card : ℝ)) :
    0 < ∑ i ∈ S, (1 - m i) := by
  classical
  have hcard : ((S.filter (fun i => i ∈ bad)).card : ℝ) ≤ (bad.card : ℝ) := by
    exact_mod_cast Finset.card_le_card (show S.filter (fun i => i ∈ bad) ⊆ bad from
      fun i hi => (Finset.mem_filter.mp hi).2)
  have hsum : (∑ i ∈ S, m i) ≤ (bad.card : ℝ) * B := by
    calc
      (∑ i ∈ S, m i) ≤ ∑ i ∈ S, (if i ∈ bad then B else 0) := by
        apply Finset.sum_le_sum
        intro i hi
        by_cases h : i ∈ bad
        · simpa [h] using hcap i hi
        · simp [h, hzero i hi h]
      _ = ∑ i ∈ S.filter (fun i => i ∈ bad), B := by
        rw [Finset.sum_filter]
      _ = ((S.filter (fun i => i ∈ bad)).card : ℝ) * B := by
        simp [nsmul_eq_mul]
      _ ≤ (bad.card : ℝ) * B := mul_le_mul_of_nonneg_right hcard hB
  rw [Finset.sum_sub_distrib]
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
  linarith

/-- Cancellation must precede taking positive parts. -/
theorem positive_part_pool {ι : Type*} (S : Finset ι) (f : ι → ℝ) :
    max (∑ i ∈ S, f i) 0 ≤ ∑ i ∈ S, max (f i) 0 := by
  apply max_le
  · exact Finset.sum_le_sum fun i _ => le_max_left (f i) 0
  · exact Finset.sum_nonneg fun i _ => le_max_right (f i) 0

end RHLandau113

#print axioms RHLandau113.pooled_residue_margin
#print axioms RHLandau113.positive_part_pool

open Lean in
run_cmd do
  for n in #[``RHLandau113.pooled_residue_margin,``RHLandau113.positive_part_pool] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN113 unexpected axiom {n}: {axs}"
  logInfo "RUN113_POOL_GUARDS_OK"
