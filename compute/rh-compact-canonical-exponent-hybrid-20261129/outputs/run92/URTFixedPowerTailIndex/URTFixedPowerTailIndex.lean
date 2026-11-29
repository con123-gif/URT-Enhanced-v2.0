import URTHybridIndexJunction
import Lean

/-!
# RUN122 AUDIT — fixed prime-power tail, no optimization or rounding junction needed
28 November 2026. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Human derivation and source audit; Lean candidate PREPARED, NOT compiled.

Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e.
Five lightning checkpoints, SWARM, AGENTS, HANDOFF, expansion and latest peer
commits read. Baseline RUN109 terminal audit d37774def985d483a16867f2a034044b61da829c
re-read: 207825 nodes, 8747620 edges, zero missing, standard axioms only, no
sorryAx/unsafe. Keep RUN111 and original graphs. No new terminal replay.

## Independent audit of peer advancement
RUN120 repair 46198732737: actual status blob 37f63a900de5b7fe0d9d2028266d433bbc8b1fb3,
exit 0, wall 285.77s. Actual three-root comparison (file named six_root_comparison.json)
ecba459c0533954bf1cd20b8aee3ba8fe1e6cacb: all 15 guards true. Native
audit-2.json 11323d57ab1e9c736d1930e007cabdc5f5b89887: 122445 declarations,
3931423 edges, zero missing/unresolved, 3 standard axioms, no sorryAx or unsafe.
Log 4cef20412314c2ca8acbda7fcd7eba4233db75ce names all three standard-axiom
theorems. AGREE on this local repair; full human assembly remains false.
All files under cathedral-research-state compute/rh-compact-urt-normalized-tail-rounding-correction-repair-20261128/outputs/run92
(except status.json at job root).

Peer common-q candidate e6eedd9984df736920aebc8961e59d521a790ba9,
file integration/2026-11-28_COMMON_Q_NORMALIZATION_TRANSPORT.lean blob
f4935158505c338ad61507f4c6be9f05302d261d: independently reverse the three exact
changes (declaration rename, added universal q valuation conjunct, added v to
output tuple). Complete native Data.short_forms text, 2326 characters after
trim, is recovered exactly. Each anchor unique. Three altered-source controls
(gain to zero, spanning supplier replacement, twist fixed to one) rejected.
This is source equality, NOT native proof checking. It deliberately keeps the
original determinant prefix. The scalar-row transport is separately prepared.

## Dynamic search: eliminate a dependency from the REQUIRED route, not the archive
RUN121 ca769f18 and peer RUN120 optimize j_p. Integration already identified
the coarse all-prime J cap in 59fae0d3, budget certificate blob ae2028034be35240f90087e1a3fad74b3bf8c817.
Recompute at the actual IndexLe interface: neither the strict J_N>4M bound nor
the exact minimal j_N, j_p is needed for that coarse cap. Rather than integrate
all the new rounding machinery, retain J itself. This is the lower-resistance
sufficient route, NOT a new stronger numerical bound. The new contribution is
the explicit common-q gauge margin and prime-power-to-IndexLe adapter below,
connecting the existing coarse cap to the actual consumer without exact
rounding or a separately chosen scalar. Retain the optimal cap as optional.
The full-lattice scalar route remains rejected; no deletion of original prefix.

Source ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
(Data.short_forms and Data.IndexLe), LocalStatement.lean
9d5bd0d698b0db2850cbd306d8d400d7e99a3547
(Data.IsGoodDatum.gaugeLe_collisionSum, Data.exists_indexDvd_Bmu_divisible),
SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473
(allowedLoss, sum_allowedLoss_mul_log_le),
TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48
(Data.gaugeLe_Bmu_at_N), LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45,
SeesawTheorem.lean 0e6f5541f15ddb75c30751d22163bfdbd4194d91.
Same D, q, B_s=q projectedPoincare_s and same global short generators.
At each prime l define e_l=floor(allowedLoss(l)-1_nonsplit gain(l)).
The source witness gives |q|_l=l^(-e_l) at every embedding.

* At N in the native non-nonsplit branch: M=mfb>=1 by the actual LocalStatement
  level proof, J=(varrho+2)fa. Accepted RUN118 makes N^J phi Fourier-integral
  at the diagonal point, and ramified membership is preserved by scalar action.
  The actual gaugeLe_Bmu_at_N gives gauge(Bmu(N^J phi))<=N^(3M).
  Now floor(4M)>=3M follows from floor K>K-1 and M>=1. Multiplying by
  the SAME q immediately gives gauge<=1. No ceiling, no J>4M, no a=xb.
* Small nonsplit l: L=loss(l)>=1 (actual source derives via le_of_hasLogBound
  and le_loss), g=gain(l), T=m collisionSum(l,empty)<=J=jetCeil(l).
  The actual unscaled collision bound is l^(T+L-g). Since
  floor(3L-g)>3L-g-1>=L-g, we have J+e_l>=T+L-g.
  Consequently q*l^J gives gauge<=1. The original jet-scaled gauge theorem
  is an equivalent fallback; no need to calculate a minimal j or invoke it
  in addition to the collision supplier.
* Otherwise J=0, e_l=0, and native gaugeLe_one, retaining l!=N and l!=P.d.
  The last exclusion is NOT automatic for arbitrary primes: use the exact
  native LocalStatement proof by rintro rfl; simpa [chiK] using h D.lt_of_hasLogBound.
  Keep the nonsplit classification and all Fact l.Prime, PadicPlace, good datum,
  coprime twist and integralRamified hypotheses. No assertion for bad twists.

In each case q*l^J commutes with all linear maps. The common-q projected-row
transport in the peer candidate therefore supplies
  Theta_theta(l^J z_i) in integralForms(iota)
for each member z_i of the SAME common short family. Do not choose a different
q, or rescale the global family whose untwisted archimedean norm is bounded.
Local matrices alone may vary with l,iota,theta. The prime-power scalar
c=l^J lies in embValRing because its norm is l^-J<=1. For any k rows the
matrix c I_k has determinant c^k, norm exp(-k J log l), exactly; k=0
gives determinant 1. Thus the finite-set cost function for IndexLe is
  l |-> k * J_l * log l,
including nonprimes with J_l=0 (the existing finite-budget bound must hold
for ALL finite subsets of N, not just prime subsets). The previously derived
sum J_l log l <= x*budget suffices unchanged, hence tail IndexLe <= k*x*budget.
The adapter below exposes exactly this interface using the existing generic
scalar index helper. Prefix join, rank selection and actual normalized local
supplier replay remain required. No new human or terminal RH proof.

## Actually executed source and arithmetic tests
Connector JS source audit: three unique replacements reversed, exact 2326
character match, three mutations rejected. Reproduce by extracting from
"lemma Data.short_forms :" to the `Enough forms` docstring in the pinned source,
and from "lemma Data.urt_short_forms_common_q :" to
"lemma Data.urt_short_forms_original_bridge" in peer file; trim; reverse
the name, the single valuation conjunct and the output tuple, compare bytes.
Actual exact bounded arithmetic and determinant tests:
level=2056, small=550048, det=252, negative=3, zero failures.
The determinant check uses exact BigInt Bareiss on explicit diagonal matrices,
not native automorphic evaluations. Reproducible JS:

let level=0,small=0,det=0,negative=0;
for(let d=1;d<=16;d++)for(let m=d;m<=16*d;m++){
 let e=Math.floor(4*m/d);
 if(e*d<3*m)throw Error("N margin");level++;
 for(let g=-3*d;g<=3*d;g++)for(let T=0;T<=3*d;T+=d){
  let J=Math.ceil(T/d),e2=Math.floor((3*m-g)/d);
  if((J+e2)*d<T+m-g)throw Error("small margin");small++;
 }
}
function determinant(a){let n=a.length;if(!n)return 1n;a=a.map(r=>r.slice());let prev=1n;for(let k=0;k<n-1;k++){let pivot=a[k][k];if(pivot===0n)throw Error("pivot");for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let t=a[i][j]*pivot-a[i][k]*a[k][j];if(t%prev)throw Error("nonexact");a[i][j]=t/prev}for(let i=k+1;i<n;i++)a[i][k]=0n;prev=pivot}return a[n-1][n-1]}
for(let p of [2n,3n,5n,7n])for(let J=0;J<=8;J++)for(let k=0;k<=6;k++){let c=p**BigInt(J);let A=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>i===j?c:0n));if(determinant(A)!==p**BigInt(J*k))throw Error("det");det++}
if(Math.floor(4/10)*10>=3)throw Error("negative level");negative++;
if(Math.floor((3-2)/10)*10>=1-2+10)throw Error("irrelevant");
if(Math.floor(3/10)*10>=1)throw Error("negative small");negative++;
if(0+Math.floor(3)>=4+1)throw Error("negative collision");negative++;
console.log({level,small,det,negative});

No local Lean/lake (command -v returned no path). Native tools rh_scan,
rh_prune, rh_reduce, rh_auto, rh_auto_frontier not executed this run.
Dynamic path selection is not a benchmark of general O(N) proof discovery.
No protected workflow edits, no duplicate build.

RESUME HERE / HANDOFF integration: replay this fixed-power IndexLe adapter
in the same authenticated workspace as COMMON_Q_NORMALIZATION_TRANSPORT
and URTHybridIndexJunction, instantiate with the exact unoptimized J_l
gauges above and existing weighted cap, then feed the accepted prefix join.
Audit terminal reachability before retiring any old dependency. No need to
make the minimal-exponent RUN120 theorem a required premise of this route.
Verdict AGREE on RUN120 native receipt and common-q source transport;
PARTIAL on actual scalar-tail join and human reconstruction.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Module Submodule LevelPlaces.LevelForm

/-- A single unit of slack is sufficient; no ceiling identity is needed. -/
lemma urt_fixed_power_floor_margin {C K : ℝ} (h : C + 1 ≤ K) :
    C ≤ (⌊K⌋ : ℝ) := by
  have hf := Int.sub_one_lt_floor K
  linarith

lemma urt_fixed_level_margin {M : ℝ} (hM : 1 ≤ M) :
    3*M ≤ (⌊4*M⌋ : ℝ) :=
  urt_fixed_power_floor_margin (by linarith)

lemma urt_fixed_collision_margin {L g T : ℝ} {J : ℕ}
    (hL : 1 ≤ L) (hT : T ≤ J) :
    T+L-g ≤ (J : ℝ)+(⌊3*L-g⌋ : ℝ) := by
  have h : L-g ≤ (⌊3*L-g⌋ : ℝ) :=
    urt_fixed_power_floor_margin (by linarith)
  linarith

/-- Instantiate the actual scalar IndexLe interface with a fixed natural prime
power, not an additional existential scalar chosen independently of the rows. -/
lemma Data.urt_indexLe_fixed_power_tail {P} {D : Data P} {k : ℕ}
    {z : Fin k → D.rows} (J : ℕ → ℕ) {B : ℝ}
    (budget : ∀ U : Finset ℕ, ∑ l ∈ U, (J l : ℝ)*log l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ,
      l.Coprime ϑ.levelNorm → ∀ i,
      D.Θ ϑ ((l : ℂ)^J l • z i) ∈ integralForms ι) :
    D.IndexLe z (k*B) := by
  apply Data.urt_indexLe_scalar (e := fun l ↦ (J l : ℝ)*log l) budget
  intro l _ ι ϑ hc
  have hl : (0 : ℝ) < l := by exact_mod_cast (Fact.out : l.Prime).pos
  let c : embValRing := ⟨(l : ℂ)^J l, by
    change ‖ιₚ ((l : ℂ)^J l)‖ ≤ 1
    simp only [map_pow, map_natCast, norm_pow]
    exact pow_le_one₀ (norm_nonneg _) norm_p_lt_one.le⟩
  have hnorm : ‖ιₚ (c : ℂ)‖ = exp (-((J l : ℝ)*log l)) := by
    calc
      _ = ((l : ℝ)⁻¹)^J l := by
        simp [c, norm_pow, norm_p_eq_inv]
      _ = _ := by
        rw [show -((J l : ℝ) * Real.log l) =
              (J l : ℝ) * (-Real.log l) by ring,
          Real.exp_nat_mul, Real.exp_neg, Real.exp_log hl]
  refine ⟨c, hnorm.ge, ?_⟩
  intro i
  change D.Θ ϑ ((l : ℂ)^J l • z i) ∈ integralForms ι
  exact H l ι ϑ hc i

open Lean in
run_cmd do
  for n in #[``urt_fixed_power_floor_margin,``urt_fixed_level_margin,
      ``urt_fixed_collision_margin,``Data.urt_indexLe_fixed_power_tail] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "FIXED_POWER missing proof {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "FIXED_POWER unexpected original short_forms"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "FIXED_POWER nonstandard axiom {n}"
  logInfo "FIXED_POWER_TAIL_GUARDS_OK"

#print axioms urt_fixed_level_margin
#print axioms urt_fixed_collision_margin
#print axioms Data.urt_indexLe_fixed_power_tail
