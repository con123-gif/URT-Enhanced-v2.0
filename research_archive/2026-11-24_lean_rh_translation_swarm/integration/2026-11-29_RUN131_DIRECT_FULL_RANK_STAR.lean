import URTSameQRankFamilyJunction
import Run122B4Enough
import Lean

/-!
# RUN131 integration — one prefix selection + direct full rank
29 November 2026. Human derivation source-matched; Lean candidate PREPARED,
NOT compiled. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a; five lightning checkpoints,
SWARM, HANDOFF, AGENTS consulted. Baseline status b79fa2f7645c9a43ba4568bea712d13dbb1a847c,
actual RUN109 46167991747, exit 0. Peer RUN128 visibility receipt
13bf37588556d3cc917cbf22df05e67325bb7864, actual run 46226576105,
exit 0; pick/run/record jobs confirmed success. Not a replay of RUN131.
Retain original and revised graphs.

Inputs:
- RUN130 actual tail budget blob 8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a;
- audit same-q rank family blob f548f859c87069975ad2a2aeb07da7ecdfe00782,
  commit 578ded568cbbfa948dc35bc95800585e68803b7b (stage as
  URTSameQRankFamilyJunction); both prepared, no new receipt found.
- math same-q nested caller 9e4196b295e5ebc0fc2321f090910035002fe053;
  use audit adapter instead, since it transports raw rank without reselecting q.
- native OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6:
  IsSpread, exists_few_translates; ShortAndEnough.lean
  b99eea0689be372d84362c58272b705e104b6a3a: enough_forms, projectedPoincare;
  FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76:
  actual spread and row positivity. SeesawTheorem.lean
  0e6f5541f15ddb75c30751d22163bfdbd4194d91: seesaw chooses c: complex units.
- Run122B4Enough accepted local rank/spread adapter from positivity, not an
  independent proof of the deep spread estimate.

Dynamic least-resistance path:
1. RUN130 supplies enlarged x*budget; do not try original B cap at level
   prime again (audit a55e1e28). Peer audit has composed same-q membership.
2. Its two live raw rank obligations share the SAME spread supplier.
   A tempting second greedy covering at eta=b^-2 for the full rank is
   unnecessary: put F=span of ALL raw images. For every s, range(A_s)
   is contained in F, hence comap(A_s,F)=top. IsSpread at eta=b^-2 gives
     v <= ((1+dim F/d)/2 + eta)*v.
   Since v>0 and d>0, dim F >= (1-2eta)d, stronger than required
   (1-4eta)d. No finite selection of the total orbit is needed and no
   assumption that full rank equals d is used.
3. Recompute resistance after closing total rank: the only quantitative
   prefix requirement is (1-1/x)d. Spread is monotone in eta. Since
   4x<=b², use eta'=1/(4x)>=b^-2 in the SAME native few-translates
   theorem. It supplies #t*v<=5d log(1+4x) and rank>=(1-1/x)d.
   As in original enough_forms, A_s factors through projectedPoincare
   via ramifyingOp, with exactly c=D.seesaw.choose. No changed data,
   q, Haar, shortness, local twist or rank witness. The audit adapter
   transfers both ranks to the same normalized short set S.
4. The resulting index bound is d*B*(5 log(1+4x)+1).
   The nested-family star from the peer becomes
     mR <= 4L+4x^99+2(5 log(1+4x)+1)B.
   Native scales x>=1, b>=5x, log b>=1 give
     1+4x<=b, log(1+4x)<=log b, 2log b<=log(1+b²).
   Thus 5log(1+4x)+1<=5log(1+b²), and the original final
   HasLogBound comparison in New/Main.lean (198ed5bf26aa294898931e0649bc2b88f1389f65)
   applies without changing the endpoint. This is an actual human
   discharge of both rank premises and the final scalar comparison,
   using the retained spread theorem and native scale inequalities.
   The common-q/tail/nested Lean proof pipeline still awaits replay.
   Deep spread, C, and analytic suppliers remain. No terminal deletion.

Executed exact finite GF(2) check (not automorphic/native evaluation):
21760 map-pair/eta cases, 18407 satisfying spread, 15630 strict improvements
over (1-2eta)d, 14055 successful monotonicity checks. No failures.
Reproduction JS (all log2 arguments are powers of two, integer dimensions):
function rk(xs,d){const b=Array(d).fill(0);let r=0;for(let a of xs){for(let j=d-1;j>=0;j--){if(!(a>>j&1))continue;if(b[j])a^=b[j];else{b[j]=a;r++;break}}}return r}
function span(xs){let s=new Set([0]);for(const a of xs)for(const b of [...s])s.add(a^b);return s}
let checks=0,spreadCases=0,strict=0,weak=0;
for(const d of [2,3]){
 const N=1<<d,subs=new Map();for(let mask=0;mask<(1<<N);mask++){let S=span(Array.from({length:N},(_,i)=>i).filter(i=>mask>>i&1));subs.set([...S].sort((a,b)=>a-b).join(","),S)}
 const maps=Array.from({length:N*N},(_,i)=>[i%N,Math.floor(i/N)]);
 for(const A of maps)for(const B of maps){
 const full=rk([...A,...B],d);
 for(let en=0;en<=4;en++){const ed=8; const spread=[...subs.values()].every(F=>[A,B].some(([a,b])=>{
  const comap=Math.log2([0,a,b,a^b].filter(x=>F.has(x)).length);const f=Math.log2(F.size);
  return comap*d*ed<=(d+f)*ed+2*en*d
 }));
 checks++;
 if(!spread)continue;spreadCases++;
 if(full*ed<(ed-2*en)*d)throw Error("full rank");
 if(full*ed>(ed-2*en)*d)strict++;
 if(en<4){if(![...subs.values()].every(F=>[A,B].some(([a,b])=>Math.log2([0,a,b,a^b].filter(x=>F.has(x)).length)*d*ed<=(d+Math.log2(F.size))*ed+2*(en+1)*d)))throw Error("monotonic");weak++}
 }}}
if(checks!==21760||spreadCases!==18407||strict!==15630||weak!==14055)throw Error("counts");
Analytic negative control: V=0, W nonzero, eta=0, all zero maps:
spread vacuous but full rank 0<dim W. Keep v>0. This is not a
novel theorem about arbitrary proof search, nor O(N) proof discovery.
No local lean/lake executable (command -v returned no paths);
no native rh_scan/prune/reduce/auto/frontier or new kernel audit executed.
Earlier attempted wrong source paths returned 404; corrected via source
search and fetched actual exact blobs listed above.

RESUME HERE: in existing authenticated shared RUN128 environment replay
RUN129, RUN130, nested-family and audit same-q bridge, then this module
as URTRun131RankStar with Run122B4Enough. Check the complete original
star type, direct guards, three standard axioms and constructor-inclusive
terminal transport; only after actual success consider retirement.
No duplicate cold build; no protected workflow changes.
HANDOFF integration / audit / math / positivity / editor.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Module Submodule LinearMap LevelPlaces.LevelForm

lemma urt_spread_weaken {ι V W : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W] {A : ι → V →ₗ[ℂ] W}
    {η η' : ℝ} (h : IsSpread A η) (hh : η ≤ η') : IsSpread A η' := by
  intro F
  obtain ⟨s, hs⟩ := h F
  refine ⟨s, hs.trans ?_⟩
  gcongr

/-- Full orbit rank follows from one use of spread, not a second
greedy covering. The encompassing subspace need not be exactly the span. -/
lemma urt_spread_enclosing_rank {ι V W : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W] [Module.Finite ℂ V] [Module.Finite ℂ W]
    {A : ι → V →ₗ[ℂ] W} {η : ℝ} (h : IsSpread A η)
    (hv : (0 : ℝ) < finrank ℂ V) (hd : (0 : ℝ) < finrank ℂ W)
    (F : Submodule ℂ W) (hF : ∀ s, (A s).range ≤ F) :
    (1-2*η)*(finrank ℂ W : ℝ) ≤ finrank ℂ F := by
  obtain ⟨s, hs⟩ := h F
  have hc : comap (A s) F = ⊤ := by
    apply top_unique
    intro w hw
    exact hF s ⟨w,rfl⟩
  rw [hc, finrank_top] at hs
  have hratio : 1 ≤ (1+(finrank ℂ F : ℝ)/finrank ℂ W)/2+η := by
    by_contra! hh
    have bad := mul_lt_mul_of_pos_right hh hv
    linarith
  exact (le_div_iff₀ hd).mp (show 1-2*η ≤
    (finrank ℂ F : ℝ)/finrank ℂ W by linarith)

lemma Data.urt_actual_nested_raw_ranks {P} (D : Data P) :
    ∃ t : Finset D.G,
      (#t : ℝ)*finrank ℂ D.Column ≤ (5*log (1+4*D.x))*D.rowDim ∧
      (1-1/D.x)*D.rowDim ≤ finrank ℂ
        (span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
          (t : Set D.G) Set.univ)) ∧
      (1-4/D.b^2)*D.rowDim ≤ finrank ℂ
        (span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
          Set.univ Set.univ)) := by
  classical
  have := D.columnCoords.nontrivial
  let A : D.G → D.Column →ₗ[ℂ] D.rows :=
    D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ
      (D.seesaw.choose.1 • D.ramifyingOp .univ)
  have sp : IsSpread A (D.b^2)⁻¹ := D.ramifiedColumns_fill_rows_run122 D.seesaw.choose
  have hx : 0 < D.x := HasLogBound.pos D
  have hb : 0 < D.b := HasLogBound.pos D
  have hscale : 4*D.x ≤ D.b^2 := D.le_of_hasLogBound
  have hη : (D.b^2)⁻¹ ≤ 1/(4*D.x) := by
    rw [← one_div]
    exact one_div_le_one_div_of_le (by positivity) hscale
  have sp' := urt_spread_weaken sp hη
  obtain ⟨t, ht, hr⟩ := exists_few_translates (by positivity : 0 < 1/(4*D.x)) sp'
  let Y := span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
    (t : Set D.G) Set.univ)
  let Z := span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
    Set.univ Set.univ)
  have rangeY : (⨆ s ∈ t, (A s).range) ≤ Y := by
    refine iSup₂_le fun s hs ↦ ?_
    rintro w ⟨φ,e⟩
    exact subset_span ⟨s,hs,⟨_,φ,rfl⟩,Set.mem_univ _,e⟩
  have rangeZ (s : D.G) : (A s).range ≤ Z := by
    rintro w ⟨φ,e⟩
    exact subset_span ⟨s,Set.mem_univ _,⟨_,φ,rfl⟩,Set.mem_univ _,e⟩
  have hfull := urt_spread_enclosing_rank sp
    (by exact_mod_cast (finrank_pos : 0 < finrank ℂ D.Column))
    (by exact_mod_cast D.finrank_rows_ne_zero_run122.pos) Z rangeZ
  have hrewrite : 4*(1/(4*D.x)) = 1/D.x := by ring
  refine ⟨t, ?_, ?_, ?_⟩
  · calc
      _ ≤ 5*D.rowDim*log (1+(1/(4*D.x))⁻¹) := ht
      _ = _ := by simp [one_div]; ring
  · rw [hrewrite] at hr
    exact hr.trans (by exact_mod_cast finrank_mono rangeY)
  · calc
      _ ≤ (1-2*(D.b^2)⁻¹)*D.rowDim := by
        gcongr
        rw [← one_div]
        ring_nf
        positivity
      _ ≤ _ := hfull

/-- Same original star statement, consuming the raw rank bridge and
peer conditional hybrid arithmetic theorem. No original star invocation. -/
lemma urt_run131_hybrid_star {P} {D : Data P} :
    D.m*D.remainder ≤ D.logB^2*D.budget := by
  obtain ⟨t, ht, hp, hf⟩ := D.urt_actual_nested_raw_ranks
  have H := D.audit_same_q_hybrid_star t ht hp hf
  have hx : (1 : ℝ) ≤ D.x := D.le_of_hasLogBound
  have hb : 5*D.x ≤ D.b := D.le_of_hasLogBound
  have hl : (1 : ℝ) ≤ D.logB := D.le_of_hasLogBound
  have hlog : log D.b = D.logB := by simp [Data.b]
  have h1 : log (1+4*D.x) ≤ D.logB := by
    rw [← hlog]
    exact Real.log_le_log (by positivity) (by linarith)
  have h2 : 2*D.logB ≤ log (1+D.b^2) := by
    calc
      _ = log (D.b^2) := by rw [Real.log_pow, hlog]; norm_num
      _ ≤ _ := Real.log_le_log (by positivity) (by linarith)
  have h3 : 5*log (1+4*D.x)+1 ≤ 5*log (1+D.b^2) := by linarith
  calc
    _ ≤ 4*(D.logB*D.budget)+4*D.x^99+2*(5*log (1+4*D.x)+1)*D.budget := H
    _ ≤ 4*(D.logB*D.budget)+4*D.x^99+10*log (1+D.b^2)*D.budget := by
      have hh := mul_le_mul_of_nonneg_right h3 (HasLogBound.pos D : 0 < D.budget).le
      linarith
    _ ≤ _ := D.le_of_hasLogBound

open Lean in
run_cmd do
  for n in #[``urt_spread_weaken,``urt_spread_enclosing_rank,
    ``Data.urt_actual_nested_raw_ranks,``urt_run131_hybrid_star] do
    let some b := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "RUN131 no body {n}"
    if b.getUsedConstants.contains ``Data.enough_forms ||
       b.getUsedConstants.contains ``Data.short_forms then
      throwError "RUN131 old bundled supplier {n}"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN131 unexpected axiom {n}"
  let r := ((← getConstInfo ``Data.urt_actual_nested_raw_ranks).value?
    (allowOpaque := true)).get!.getUsedConstants
  let s := ((← getConstInfo ``urt_run131_hybrid_star).value?
    (allowOpaque := true)).get!.getUsedConstants
  unless r.contains ``urt_spread_enclosing_rank &&
    r.contains ``exists_few_translates &&
    r.contains ``Data.ramifiedColumns_fill_rows_run122 &&
    s.contains ``Data.audit_same_q_hybrid_star &&
    s.contains ``Data.urt_actual_nested_raw_ranks do
    throwError "RUN131 supplier guard"
  logInfo "RUN131_RANK_STAR_GUARDS_OK"

#print axioms urt_spread_weaken
#print axioms urt_spread_enclosing_rank
#print axioms Data.urt_actual_nested_raw_ranks
#print axioms urt_run131_hybrid_star
