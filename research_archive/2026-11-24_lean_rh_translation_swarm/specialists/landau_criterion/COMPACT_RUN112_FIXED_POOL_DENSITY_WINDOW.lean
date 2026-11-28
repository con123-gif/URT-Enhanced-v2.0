import New.Endgame.OneSidedCriterion
import Lean

/-!
# RUN112 Landau — finite-pool density escape for the cofinal prime window
28 November 2026. HUMAN conditional mathematical reduction, generic Lean
certificate PREPARED (not elaborated); exact finite combinatorial check
executed. No new native theorem or global dependency deletion.
Credit Alpöge, Sernau, Claude and collaborators.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e;
all five lightning checkpoint blobs 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c
read; AGENTS/SWARM/HANDOFF/EXPANSION and continuity excerpts inspected.
Native baseline run 46167991747 receipt blob
a8b088f03046dd180861e4427697af3b38b1697a read: terminal and graph return
0; all standard axioms; full_RH_replay and human_assembly_verified false.
Live peer terminal RUN111 (46180107827) retained; no duplicate replay.
RUN112/113 integration diagnostics and RUN115 local cap remain independent.

Prior-work reconciliation, dynamic branch movement:
* RUN111 de62e51fcb19b64de11c1f73a2ba699ce52ba22d gives the anchor-free
  finite-scale deficit and RUN109 1b32e55ac8d5f88b03edb8089dd6b9dd48186d90
  gives the narrow cofinal positive-mass criterion (human; not Lean).
* Prime peer RUN97 257af7d75932f84db0e0635b2349b320a7f7824d already gives
  divergent fixed twist subset; RUN105 30be9799f8ddaea303d7a3ce0c1d2c01e7979220
  gives exact density exponent for fixed pair packing. Do not rederive
  these or their terminal reflections. Merge common twist density and
  native sign context only, not the different arithmetic producers.
* Dependency RUN92 d90fb8b9a95b55437daa0bc79ba7a5c42be59e1d already proves
  CRT finite sign distribution and moving-block obstruction. Extend
  the obstruction to simultaneous zero-free selection below; no
  duplicate CRT moment computation.
* Initial direct finite-scale all-nonsplit path removes the arithmetic
  deficit at each finite window but loses fixed d; even imposing native
  zero-free half-strip does not repair this (section 3). Backtrack.
* Recompute resistance: all-d estimate can be weakened using native
  zero density; peer divergent-subset is already known. Merge the
  surviving context with RUN109/RUN111 cofinal analytic transport and
  use a finite, fixed pool with nested qualification. This permits
  changing d at finite stages without exchanging the limits, requires
  only power-count escape, and removes preselection of a divergent
  infinite good set. Remaining obstruction is its arithmetic producer,
  not another analytic restatement of all-d eventual bounds.

1. New sufficient arithmetic target (precise finite-pool formulation).

Fix M=18480 and a=9239 (a unit, a=7 mod 8). For eligible prime d define
A_d(t)=sum over p prime, p<=t, p=1 mod M, of log(p)*(1-(p/d)).
Fix beta in (1/2,1) and delta in (0,1]. Define
  J_d(Y)=integral_Y^(Y^(1+delta))
    [log(2)/phi(M)-integral_x^(2*x) A_d(t)/t^2 dt]_+ x^(-beta) dx.
This is the RUN111 exact forward-difference, prime-only criterion,
with c=2, no remote anchor and no unknown normalization constant.
For integer n>=1 let
  G_D(n)={eligible primes d<=D : exists Y>=max(2,n), J_d(Y)<=Y^(1/n)}.
Each d may use a DIFFERENT Y. G_D(n+1) subset G_D(n), since Y>=2.
Set q(beta)=1-(beta-1/2)/18.

Sufficient condition for RH: for a family of beta approaching 1/2 from
above, there exists fixed delta in (0,1] such that for every K>0 and
D0 there exists D>=D0 with
                   inf_(n>=1) |G_D(n)| > K D^q(beta).             (F)
D must be fixed BEFORE n ranges to infinity. Delta may depend on beta
but is fixed throughout. Equivalent for this purpose: |G_D(n)|>K D^q
for every n (finite integer values). Common Y for every member of
G_D(n) is allowed as a stronger producer, but is NOT required.

Proof: suppose zeta has a zero rho with 1/2<Re rho<1. Choose such
beta<Re rho, delta as in (F). Native zero_density_quadTwist at parameter
eta=(beta-1/2)/9>0 has cutoff EXACTLY beta (closed cutoff) and exponent
q=1-eta/2. Finite union over characters mod M gives
  #bad(d<=D) <= C D^q
for all sufficiently large D, where bad means any twisted entireL zero
at Re s>=beta and |Im s|<=|Im rho|. This uses the actual pinned theorem,
not a uniform zero-density theorem in M or height. Choose K>C, D0 above
its threshold, and obtain a SINGLE D by (F).
For every n, G_D(n) contains a prime outside the fixed finite bad set.
By finite recurrence (or decreasing finite set stabilization), one fixed
eligible d outside bad belongs to G_D(n) for arbitrarily large n.
Since the G_D(n) decrease it belongs to every one. For every eta'>0,
Y0, take n>=Y0, n>=1/eta', giving a window Y>=max(2,Y0) with
J_d(Y)<=Y^eta'. This is exactly the RUN109/RUN111 sufficient cofinal
condition on the SAME d. The prime-power correction, analytic
forward-difference multiplier and signed residues are those already
derived in RUN111. At rho the twisted zero orders vanish; every real
pole above beta has nonnegative residue (twists are zero-free at
height zero; native entireL nonvanishing at Re>=1). The multiplier
1-2^(s-1) is nonzero in Re s<1, positive on the real interval.
The conditional RUN109 Landau lemma implies no residue at rho,
contradicting the nonzero induced principal-character zero order.
The native modulus bridge and reflection finish the implication.
Neither RH nor an upstream Main theorem was used. No new analytic
transport or independent sign audit claimed; RUN109/111 still require
independent audit/native replay.

Condition (F) follows from the earlier all-d individual cofinal
criterion (for large D, the full fixed progression has ~D/(phi(M)log D)
primes, dominating any K D^q). It does not require all d, or a
log-weighted divergent preselected subset. It is equivalent to
unbounded normalized count of the permanently qualifying d in finite
cutoffs, because nested finite sets stabilize. No strict separation for
actual primes claimed. An arbitrary sparse unbounded family is not enough.
In contrast to peer pair-packing, this criterion is for the single
fixed-d cofinal forward difference, not a pair grid. No reuse of a
pair-cost theorem as if it supplied the new arithmetic inequality.

2. Exact source anchors and remaining obligations.

grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean
blob 1d873bd3fef2c4ba301ce38e0469cc1817e6aa11,
zero_density_quadTwist (closed cutoff 1/2+9*eta and exponent 1-eta/2).
grh-compact/src/New/Endgame/PrimeError.lean
63eb3d79d95ad815878e623b96f237240058c8e2, lambdaClass, isPolar_primeError.
grh-compact/src/New/Endgame/OneSidedCriterion.lean
93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3,
entireL_ne_zero_of_primeError_le.
grh-compact/src/Lib/Analytic/Landau/PolarLandau.lean
6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9, IsPolar, landau.
The exact native all-d eventual endpoint is retained, not removed.
No new local rh_scan/prune/reduce/auto/frontier execution; lean/lake
not present. The generic finite-choice certificates below are prepared,
not kernel checked. Human mathematical proof of (F) => RH is
conditional on the RUN109/RUN111 transports, and (F) itself is OPEN.
No A/B/C or graph obligations retired; no general O(N) search claim.

3. Sharp guard: even ZERO-FREE moving twists do not prove (F).

Fix arbitrary beta>1/2, finite height H>=0, any sufficiently large Y,
and fixed delta>0. For the finitely many primes p<=2Y^(1+delta) with
p=1 mod M, choose a nonsquare residue r_p mod p. All are odd and
p=1 mod4, gcd(p,M)=1. CRT gives a reduced class b mod
Q=M*product p with b=a mod M and b=r_p mod p. For primes d in this
class larger than 2Y^(1+delta), quadratic reciprocity gives
(p/d)=(d/p)=-1 simultaneously for all these p.
Ordinary PNT in the FIXED reduced class b mod Q gives ~D/(phi(Q)log D)
such d as D grows, even though Q can be extremely large. Native
zero density for fixed M,beta,H gives O(D^q) bad primes, so arbitrarily
many d in this CRT class avoid ALL those twist zeros. No uniform PNT
in the growing Q is used: Y is fixed first in this argument.

For each such d, on the entire finite interval [Y,2Y^(1+delta)],
A_d(t)=2*theta(t;M,1). Ordinary fixed-modulus PNT gives
2*theta(t;M,1)>=t/phi(M) for all sufficiently large t. Thus for every
x in [Y,Y^(1+delta)], log(2)/phi(M)-integral_x^(2*x) A_d(t)/t^2 dt<=0,
so J_d(Y)=0 EXACTLY. Moreover for that fixed Y the number of such
good d<=D dominates K D^q for any fixed K as D grows.
This proves the moving-cutoff variant with D chosen AFTER n and Y
unconditionally, even with zero-free guards at prescribed height.
It does NOT establish (F) with D fixed before n. Hence neither
pointwise optimized d, moving cutoff, CRT, nor finite zero density
alone can close the cofinal arithmetic problem. This extends peer
RUN92's finite sign example by including the actual native zero-free
guard and the full finite-scale positive mass. Preserve it as a
quantifier obstruction, not as a disproof of any fixed-d criterion.

4. Actual execution.

Connector JavaScript exact bit-mask regression, output:
{"periodic_masks":4096,"strict_trigger":2362,"nested_cases":512,"negative_controls":2}
Code:
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
let checked=0,triggered=0,monotone=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)for(let bad=0;bad<8;bad++){
  const recurrent=a|b|c;
  const good=[a,b,c].some(g=>pop(g)>pop(bad));
  if(good){if(!(recurrent & (~bad) & 7))throw Error("recurrence");triggered++}
  if((b&~a)===0&&(c&~b)===0){if(Math.min(pop(a),pop(b),pop(c))!==pop(c))throw Error("nested");monotone++}
  checked++;
}
if(pop(3)<pop(3)|| (3&~3))throw Error("strict threshold control");
const moving=Array.from({length:16},(_,i)=>new Set([i+1]));
if(new Set(moving.flatMap(s=>[...s])).size!==16)throw Error("moving control");
These finite examples check the selection logic, not prime asymptotics
or the analytic theorem. The general argument is in sections 1 and 3.
No new CI output or axiom audit is claimed.

RESUME HERE: prime/Landau, derive a quantitative lower bound on
inf_n |G_D(n)| for a single fixed D using the actual arithmetic
suppliers (native star or genuinely shorter replacement); do not
reopen the moving-cutoff branch. Independent audit can inspect the
finite-cofinal choice lemma and RUN109/111 analytic transport in the
shared authenticated compact workspace. HANDOFF prime/audit/integration.
No protected edits, no schedule change, human RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

namespace RHLandau112

/-- Finite cofinal choice; no monotonicity of P is required. -/
theorem finite_cofinal_choice {ι : Type*} (S : Finset ι) (P : ι → ℕ → Prop)
    (h : ∀ n : ℕ, ∃ i ∈ S, ∃ m : ℕ, n ≤ m ∧ P i m) :
    ∃ i ∈ S, ∀ n : ℕ, ∃ m : ℕ, n ≤ m ∧ P i m := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    obtain ⟨i, hi, m, hm, hp⟩ := h 0
    simp at hi
  | @insert a s ha ih =>
    by_cases A : ∀ n : ℕ, ∃ m : ℕ, n ≤ m ∧ P a m
    · exact ⟨a, Finset.mem_insert_self _ _, A⟩
    · push_neg at A
      obtain ⟨N, hN⟩ := A
      have hh : ∀ n : ℕ, ∃ i ∈ s, ∃ m : ℕ, n ≤ m ∧ P i m := by
        intro n
        obtain ⟨i, hi, m, hm, hp⟩ := h (max n N)
        have hin : i ≠ a := by
          intro eq
          subst i
          exact hN m ((le_max_right n N).trans hm) hp
        exact ⟨i, (Finset.mem_insert.mp hi).resolve_left hin, m,
          (le_max_left n N).trans hm, hp⟩
      obtain ⟨i, hi, hP⟩ := ih hh
      exact ⟨i, Finset.mem_insert_of_mem hi, hP⟩

/-- A fixed finite pool with stagewise witnesses beating a fixed bad
    cardinality supplies a single recurrent witness outside bad. -/
theorem finite_cofinal_avoid {ι : Type*} (S bad : Finset ι) (P : ι → ℕ → Prop)
    (h : ∀ n : ℕ, ∃ m : ℕ, n ≤ m ∧ ∃ G : Finset ι,
      G ⊆ S ∧ bad.card < G.card ∧ ∀ i ∈ G, P i m) :
    ∃ i ∈ S, i ∉ bad ∧ ∀ n : ℕ, ∃ m : ℕ, n ≤ m ∧ P i m := by
  classical
  have hpool : ∀ n : ℕ, ∃ i ∈ S.filter (fun i => i ∉ bad),
      ∃ m : ℕ, n ≤ m ∧ P i m := by
    intro n
    obtain ⟨m, hm, G, hs, hc, hp⟩ := h n
    have hnot : ¬ G ⊆ bad := fun H => (not_lt_of_ge (Finset.card_le_card H)) hc
    have hx : ∃ i ∈ G, i ∉ bad := by
      by_contra! H
      exact hnot H
    obtain ⟨i, hi, hn⟩ := hx
    exact ⟨i, Finset.mem_filter.mpr ⟨hs hi, hn⟩, m, hm, hp i hi⟩
  obtain ⟨i, hi, hP⟩ := finite_cofinal_choice
    (S.filter (fun i => i ∉ bad)) P hpool
  exact ⟨i, (Finset.mem_filter.mp hi).1, (Finset.mem_filter.mp hi).2, hP⟩

end RHLandau112

#print axioms RHLandau112.finite_cofinal_choice
#print axioms RHLandau112.finite_cofinal_avoid

open Lean in
run_cmd do
  let i ← getConstInfo ``RHLandau112.finite_cofinal_avoid
  let some v := i.value? (allowOpaque := true) | throwError "RUN112 missing proof"
  unless v.getUsedConstants.contains ``RHLandau112.finite_cofinal_choice do
    throwError "RUN112 missing finite choice supplier"
  for n in #[``RHLandau112.finite_cofinal_choice,``RHLandau112.finite_cofinal_avoid] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN112 unexpected axiom {n}: {axs}"
  logInfo "RUN112_FINITE_POOL_GUARDS_OK"
