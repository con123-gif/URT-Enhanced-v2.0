import Dep94DirectRelativeChainHeight
import Lean

/-!
RUN95 dependency lane, 28 November 2026 — direct local-unit transport.
Source-matched human derivation; Lean candidate PREPARED, NOT replayed.
Credit Alpöge, Sernau, Claude and collaborators. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679.
Stage RUN94_DIRECT_RELATIVE_CHAIN_HEIGHT.lean as Dep94DirectRelativeChainHeight.lean.

Read current mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b,
506b7eff35b209c869626443c054e635c799a3d9,
e517e448ae42f472c3aded1033299db1d18fba82; five integration URT checkpoints,
SWARM, AGENTS, HANDOFF and continuity start sections, latest research/CI
summary. RUN109 baseline independently read: run 46167991747 success,
audit-5.json at state commit 8cf590a71ded71a5ebd00fbdea29d6fa45c39427
has 207825 nodes, 8747620 edges, zero missing, three axioms, no sorryAx.
This is native alternate endpoint using original deep suppliers, not
independent human assembly. Latest peer 31f6f7f504d568b2789384db2bb9cebb78249163
reports joint C1/C2 replay and finite-star transport; its direct nonzero
branch already queued and its local graph grows, not compression. No
duplication of those branches. RUN94 896dd5bc7190b70ac21e0bb78525973369e79be1
still has unverified split factor witness.

Actual source dependencies:
New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88
New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05
New/Exchange/CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d
New/Exchange/TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4
New/Heights/Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518.

Dynamic search: RUN94 left relative zpow witness as a separate quantified
premise. Branch A expanded integer exponent -2*l*d; algebra valid but
introduces casts and exponent bookkeeping. Branch B cancel q by q != 0
and assume d>0; backtrack, since only q^d != 0 is necessary and d=0
is a valid algebraic case. Branch C cancel powered factors, then reassess:
the remaining conductor factor has local norm one, so the HeightLe.mono
consumer needs no exact integer exponent witness at all. Select C and merge
with the existing same-family lift/triangle heights. Branch D remove unit
premise universally: reject by N=2,p=2,l=d=1 and nonzero ratio.
No graph mutation; no retirement until exact caller and terminal audits.
No claim of general linear proof discovery. No native Lean/lake on PATH,
no rh_scan/prune/reduce/auto/frontier run in this session.

Human proof: in a field with totalized inverse, suppose
 Z=(a q)^d U, W=(b q n)^d V, W != 0.
Then b^d,q^d,n^d,V are all nonzero, including d=0. Cancel q^d
before taking norms:
 Z/W=(n^d)^(-1) (U/V)(a/b)^d.
Squaring yields Z^2/W^2=(n^d)^(-2) (U/V)^2 ((a/b)^2)^d.
No assumption a!=0 or d>0. Use a=|κ(1)|, b=|κ(θ_i)|, q=|q_common|,
n=N(θ_i)^l, U and V the finite lift-volume products, d=rowDim.
The norm expressions are complex casts of real quantities.
The native card_𝔪 identity at e=0 and N(1)=1 supply these two
factorizations. At the SAME fit embedding i, |i(N)|=1 and hence
|i((n^d)^(-2))|=1, even for signed l. Also
((a/b)^2)=(|κ(θ_i)/κ(1)|^2)^(-1) in the totalized field.
Consequently the local norms of the actual ratio and the product of
the existing two height families agree exactly, pointwise in i.
Apply HeightLe.mono directly, budget 2d(L-H)+2dL. This discharges
RUN94's relative premise at the human level without zpow witness
construction or extra rank premises. Retains split witness, triangle
cost, lift height, same fit family, conductor cardinality. No proof
of those deeper suppliers or unconditional human RH claim.

Executed exact Fraction model regression, local Python:
    from fractions import Fraction as F
    from itertools import product
    def inv(a): return 1/a if a else F(0)
    def div(a,b): return a*inv(b)
    def val(a,p):
        if a==0:return None
        def v(n):
            n=abs(n); k=0
            while n%p==0:n//=p;k+=1
            return k
        return v(a.numerator)-v(a.denominator)
    A=tuple(map(F,(0,1,2,-3)))+(F(2,3),)
    checks=zero_d=zero_num=reject=0
    for a,b,q,n,u,v,d in product(A,repeat=7):
        if d not in (0,1,2):continue
        d=int(d)
        z=(a*q)**d*u; w=(b*q*n)**d*v
        if w==0:reject+=1;continue
        rhs=inv(n**d)**2*(div(u,v)**2)*(div(a,b)**2)**d
        assert div(z**2,w**2)==rhs
        checks+=1;zero_d+=d==0;zero_num+=z==0
    local=bad=zero_local=0
    for d,l,N,a,b,u,v,p in product(range(4),range(-3,4),(1,2,3,5,6,10),
        (F(0),F(1,2),F(3)),(F(1),F(2,3)),(F(0),F(3,2)),
        (F(2),F(11,3)),(2,3,5,7,11)):
        n=F(N)**l
        r=(div(u,v)**2)*(div(a,b)**2)**d
        target=inv(n**d)**2*r
        if N%p!=0 or d*l==0:
            assert val(target,p)==val(r,p);local+=1;zero_local+=r==0
        elif r!=0:
            assert val(target,p)-val(r,p)==-2*d*l*val(F(N),p);bad+=1
    print(dict(ratio=checks,zero_dim=zero_d,zero_numerator=zero_num,
        excluded_denominator=reject,local_unit_or_trivial=local,
        zero_local=zero_local,nonunit_controls=bad))
Actual stdout: ratio=25300, zero_dim=12500, zero_numerator=7108,
excluded_denominator=21575, local_unit_or_trivial=17136,
zero_local=10584, nonunit_controls=1008. No assertion failed.
Original script SHA256 d626d0dd7ebbaa1cceb765d4e04331744a0994dbe2ceebc35b4763b8ea71f269.
These are algebra/unit model controls, NOT kernel or arithmetic budget tests.

RESUME HERE: in retained authenticated workspace, first compile RUN94
split factor (stage module named above), then compile this module and
check the exact type and direct guards. If successful, substitute the
new reciprocal-height supplier into the checked C/star endpoint and
run constructor-inclusive root comparison before any retirement.
HANDOFF integration/kernel/audit. Preserve all original graphs.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fintype LinearMap Module Real Submodule LevelPlaces.LevelForm

lemma dep95_ratio_cancel {a b q n u v z w : ℂ} {d : ℕ}
    (hz : z = (a*q)^d*u) (hw : w = (b*q*n)^d*v) (hw0 : w ≠ 0) :
    z^2/w^2 = ((n^d)⁻¹)^2 * ((u/v)^2 * ((a/b)^2)^d) := by
  have h : (b*q*n)^d*v ≠ 0 := by simpa only [← hw] using hw0
  have hb : b^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hq : q^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hn : n^d ≠ 0 := by intro e; apply h; simp [mul_pow,e]
  have hv : v ≠ 0 := by intro e; apply h; simp [e]
  have hr : z/w = (n^d)⁻¹ * (u/v) * (a/b)^d := by
    rw [hz,hw,div_pow]
    simp only [mul_pow]
    field_simp [hb,hq,hn,hv] <;> ring
  rw [← div_pow,hr]
  simp only [mul_pow]
  rw [pow_right_comm (a/b) d 2]
  ring

lemma Data.dep95_heightLe_volume_ratio_sq {P} {D : Data P}
    {θ} (o : D.IsFitFamily θ) : HeightLe (2 * D.rowDim *
  (2 * (D.logB * D.budget) - D.mainHeight)) fun ι ↦ D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2 := by
  obtain ⟨κ,K,q,l,Z⟩ := D.dep94_split_volume_factor
  have lifts : HeightLe (D.rowDim * (D.logB * D.budget - D.mainHeight))
      (∏ j ∈ Icc 1 D.m, fun ι ↦ D.liftVolume 1 j / D.liftVolume (θ ι) j) :=
    (HeightLe.prod fun j h ↦ by exact heightLe_liftVolume_ratio o ⟨j, mem_Icc.1 h⟩).mono
      (by simp [mainHeight]; field_simp [(HasLogBound.pos D).ne']; rfl) fun _ ↦ le_rfl
  have consts : HeightLe (2 * (D.logB * D.budget))
      (fun ι ↦ (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹) :=
    (K θ o).mono (by simpa using D.le_of_hasLogBound) (by
       intro ι
       simp only [Complex.ofReal_pow] <;> exact le_rfl)
  refine ((lifts.pow 2).mul (consts.pow D.rowDim)).mono (by grind) ?_
  intro ι
  have h0 : D.𝔷 1 =
      ((‖κ 1‖ : ℂ) * (‖q‖ : ℂ))^D.rowDim * ∏ j ∈ Icc 1 D.m, D.liftVolume 1 j := by
    simpa [norm_mul,norm_zpow,Data.card_𝔪,Nat.card_eq_fintype_card,
      twist_one_spec,Data.Twist.levelNorm,-Nat.cast_prod] using (Z 1).2
  have h1 : D.𝔷 (θ ι) =
      ((‖κ (θ ι)‖ : ℂ) * (‖q‖ : ℂ) * ((θ ι).levelNorm : ℂ)^l)^D.rowDim *
        ∏ j ∈ Icc 1 D.m, D.liftVolume (θ ι) j := by
    simpa [norm_mul,norm_zpow,Data.card_𝔪,Nat.card_eq_fintype_card,
      -Nat.cast_prod,mul_assoc] using (Z (θ ι)).2
  have hr := dep95_ratio_cancel h0 h1 (Z (θ ι)).1
  have hk : ((‖κ 1‖ : ℂ) / (‖κ (θ ι)‖ : ℂ))^2 =
      (‖κ (θ ι) / κ 1‖ ^ 2 : ℂ)⁻¹ := by
    simp [norm_div, div_pow, inv_div]
  have hunit : ‖ι.2 ((θ ι).levelNorm : ℂ)‖ = 1 := by
    simp [(o.1 ι).norm_natCast_eq_one,-Nat.cast_prod]
  -- Normalize the conductor unit BEFORE the general product simplifier.
  have hu : ‖ι.2 (((((θ ι).levelNorm : ℂ) ^ l) ^ D.rowDim)⁻¹ ^ 2)‖ = 1 := by
    first
    | (simp only [map_pow,map_zpow,map_inv₀,norm_pow,norm_zpow,norm_inv,
          hunit,one_zpow,one_pow,inv_one]; done)
    | simp [hunit,-Nat.cast_prod]
  rw [hr,hk,map_mul,norm_mul,hu,one_mul]
  simp [map_mul,map_pow,map_zpow,map_inv₀,norm_mul,norm_pow,norm_zpow,norm_inv,
    Finset.prod_div_distrib,-Nat.cast_prod]

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.heightLe_volume_ratio_sq
  let b ← getConstInfo ``Data.dep95_heightLe_volume_ratio_sq
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "DEP95 original type changed"
  let some v := b.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.dep94_split_volume_factor &&
      ds.contains ``dep95_ratio_cancel && ds.contains ``Data.heightLe_liftVolume_ratio &&
      !ds.contains ``Data.heightLe_volume_ratio_sq &&
      !ds.contains ``Data.volume_iota_eq_prod_liftVolume &&
      !ds.contains ``Data.dep94_relative_height_consumer &&
      !ds.contains ``Data.IsFitFamily.heightLe_of_eq_zpow_mul do
    throwError "DEP95 direct supplier guard failed"
  for n in #[``dep95_ratio_cancel,``Data.dep95_heightLe_volume_ratio_sq] do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "DEP95 unexpected axiom {n}"
  logInfo "DEP95_DIRECT_GUARDS_OK"

#print axioms dep95_ratio_cancel
#print axioms Data.dep95_heightLe_volume_ratio_sq
