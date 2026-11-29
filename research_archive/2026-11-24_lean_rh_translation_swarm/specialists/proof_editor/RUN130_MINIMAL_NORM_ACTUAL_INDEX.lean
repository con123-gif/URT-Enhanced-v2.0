import C2SquaredStarMinimal
import Mathlib.Tactic
import Lean

/-!
RUN130, 29 Nov 2026. HUMAN source-matched conditional deduction; Lean candidate PREPARED, NOT compiled.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Claude and collaborators.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a; all five URT checkpoints read.
Peers 578ded56 (same-q rank), d43b510a (nested family), c5dae4d24 (Levi projector)
and 77d1a648 (B4 comparison) pursue distinct suppliers.

Ledger correction for integration: actual RUN128 46222971575 status
bcb5229fd7627717fe856471c2351ee8105659a9 PASS; log b3d69d7a188c6a63ab840166ec7ab9ce6bac3c4a
contains five transport edges and six standard axiom reports. Audit
780c3578d7ba93b902046a65e173ee8f105799e9: 207868 nodes, 8751301 edges,
zero missing/bodyMissing/collectorUnresolved, no nonstandard axioms/sorryAx/unsafe.
Comparison ccadff66dc13c89963defbeda9d6b1391e63bc77: 52 guards, 13 old-only,
44 added, net +31. Ledger C2 still calls RUN128 pending; update to ACCEPTED
native transport, NOT actual index improvement. IndexLe conversion, crude_rows,
CostsSquares suppliers and heightLe_liftVolume_ratio remain live. Retain RUN109
and original graphs. Human A1-C3 OPEN.

1. Dynamic route from RUN129 c75f25ee63629850c31f66acb6e608fd385f7368:
Fix SAME actual D,y,completed basis,theta and nonzero witnesses A,B,W
(untwisted Gram, gamma height and reciprocal height). Write k=d-n,
U=A B^k and T=U^2 W. The uniform archimedean norm bound for T is
a=2alpha0+2k beta0+beta. Hence c2_isAlgebraic_of_arch applies to T alone.
The exact cancellation (U r_i)^2(W/r_i^2)=T means the norm field can be
the simple field L=Q(T), not a compositum containing A,B,W or r_i.
For each embedding tau:L->Qbar_p choose one extension i(p,tau) as in
native Heights.lean. Use the SAME theta and witnesses there. Local bound:
  log |tau(T)|_p <= 4 e_(p,tau)+2k f_p+h_p.
Given the older bigger field K containing L, each embedding of L has
exactly [K:L] extensions to K by separability. Choose the extension with
smallest e from this finite fiber, keeping its original i and theta.
Mean of fiber minima <= K mean by equal fiber sizes; strict if some fiber
has unequal costs. This reduces the required tests without changing theta
after T is formed. No assumption that pre-cancellation factors lie in L.

2. Recompute resistance: actual A supplier can give the mean directly.
ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, Data.short_forms,
and LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547,
Data.exists_indexDvd_Bmu_divisible. Fix SAME rational q>0, B_s=q projectedPoincare s,
translate set t and selected y in image2 (B ·) t integralRamified.
Let v=dim columns, m_t=|t|. For every prime p and place j choose the least
natural l=l(p,j) for which the native local theorem supplies S with
IndexDvd integralColumns S (p^l) and its divisibility conclusion at beta
of the fixed q. This set is nonempty, and l(p,j)<=v allowedLoss(p).
S works for every good datum and coprime twist at that place.
The actual short_forms proof uses IndexDvd.sup after comap under the SAME
projected maps. With this witness on the SAME y it gives integral u_j
with |j(det u_j)|>=p^(-m_t*l(p,j)); this is precisely its determinant
divisibility before the last linarith replaces l by v allowedLoss(p).
At each selected extension i, j=complexToCp i and j'=j comp conjugation.
Apply it twice at the SAME fit theta_i (coprime by the fit condition):
  |j(det u_j)| |j'(det u_j')| >= exp(-2e_(p,tau)),
  e_(p,tau)=(m_t/2)*(l(p,j)+l(p,j'))*log p.
For N=[L:Q], this establishes the actual averaged sufficient premise:
  E_p=(m_t log p)/(2N)*sum_tau (l(p,j)+l(p,j'))
      <= m_t v allowedLoss(p) log p.
Native sum_allowedLoss_mul_log_le over finite sets gives
sum_(p<M) E_p <= m_t v budget = delta for all M, hence eventually.
No new row, twist, q or span choice. This is a human proof using the
original actual local A supplier, NOT a proof of a strict improvement,
nor a bypass of exists_indexDvd_Bmu_divisible. Possible savings are
the exact difference between v allowedLoss(p) and paired mean l.

3. Backtrack: native A uses integral recombinations u_j, hence determinant
norms <=1. These witnesses alone cannot certify negative paired costs.
To exploit genuinely signed savings need complex recombinations or
joint cancellation with gamma/reciprocal factors before separate caps.
RUN129 model examples do not establish actual signed savings. Keep
verified uniform paired path. No claimed new graph deletion or O(N) discovery.

4. For q0=Norm_(L/Q) T nonzero, product over N embeddings gives
log |q0| <= N*a and log |q0|_p <= N*(4E_p+2k f_p+h_p).
Use native Padic.eq_padicNorm and PadicAlgCl.norm_extends to convert.
The exact rational product formula at one large cutoff then yields
0 <= 2(V+d*b+2delta)+2d(2L_budget-H), hence d(H-3L_budget)<=V+2delta.
No separate algebraic witness fields, no independent twists, no
summability of signed costs required. Three candidate Lean lemmas below
factor only the norm and rational product formula, not the actual A extraction.

Actual checks: 11 anchor checks in three pinned source files (10 unique;
sum_allowedLoss_mul_log_le twice as expected); native RUN128 status, log,
comparison and audit read. Heights.lean a18a99e1f76a6e963113cae8f906ddc99814f518
contains the exact norm-product and product formula anchors. Local lean/lake
absent. No new native rh_scan/prune/reduce/auto or graph execution; no
artificial model tests repeated.

RESUME HERE: compile the three lemmas in retained C2SquaredStarMinimal
environment; adapt short_forms IndexDvd.sup extraction to export l(p,j)
before worst-case linarith and pass its paired mean on SAME y/theta into
the norm-only C caller. Audit actual field-norm bridge before terminal
transport. Preserve original proofs and graphs. HANDOFF integration /
local index / character boxes / independent audit. No cold build.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Filter Finset IntermediateField Module Real AdjoinSimple

lemma editor130_log_norm_prod_le {I F : Type*} [Fintype I] [NormedField F]
    (z : I → F) (e : I → ℝ) (hz : ∀ i, z i ≠ 0)
    (h : ∀ i, ‖z i‖ ≤ exp (e i)) :
    log ‖∏ i, z i‖ ≤ ∑ i, e i := by
  have hp : 0 < ‖∏ i, z i‖ := norm_pos_iff.mpr
    (Finset.prod_ne_zero_iff.mpr fun i _ ↦ hz i)
  apply (Real.log_le_iff_le_exp hp).mpr
  rw [norm_prod, Real.exp_sum]
  exact Finset.prod_le_prod₀ (fun i _ ↦ norm_nonneg _) (fun i _ ↦ h i)

lemma editor130_embedding_norm_log_le {H : ℂ} {F : Type*}
    [NormedField F] [CharZero F] [IsAlgClosed F]
    [FiniteDimensional ℚ ℚ⟮H⟯] (hH : H ≠ 0)
    (e : (ℚ⟮H⟯ →ₐ[ℚ] F) → ℝ)
    (h : ∀ σ : ℚ⟮H⟯ →ₐ[ℚ] F, ‖σ (gen ℚ H)‖ ≤ exp (e σ)) :
    log ‖algebraMap ℚ F (Algebra.norm ℚ (gen ℚ H))‖ ≤ ∑ σ, e σ := by
  rw [Algebra.norm_eq_prod_embeddings]
  apply editor130_log_norm_prod_le _ e _ h
  intro σ
  have hn : gen ℚ H ≠ 0 := by
    intro he
    apply hH
    simpa using congrArg Subtype.val he
  exact map_ne_zero σ hn

lemma editor130_rational_norm_budget_nonneg {q : ℚ} {N : ℕ}
    (hN : 0 < N) (hq : q ≠ 0) {a c : ℝ} {e : ℕ → ℝ}
    (ha : log q ≤ (N : ℝ) * a)
    (hp : ∀ p, p.Prime → log (padicNorm p q) ≤ (N : ℝ) * e p)
    (hb : ∀ᶠ M in atTop, a + ∑ p ∈ range M with p.Prime, e p ≤ c) :
    0 ≤ c := by
  obtain ⟨m, hm⟩ := eventually_atTop.1 hb
  let M := max m (q.num.natAbs ⊔ q.den) + 1
  have hM : q.num.natAbs ⊔ q.den < M := by dsimp [M]; omega
  have hmM : m ≤ M := by dsimp [M]; omega
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have hs : 0 ≤ (N : ℝ) * c := calc
    0 = log q + ∑ p ∈ range M with p.Prime, log (padicNorm p q) :=
      (log_product_formula hM).symm
    _ ≤ (N : ℝ) * a + ∑ p ∈ range M with p.Prime, (N : ℝ) * e p :=
      add_le_add ha (sum_le_sum fun p h ↦ hp p (mem_filter.mp h).2)
    _ = (N : ℝ) * (a + ∑ p ∈ range M with p.Prime, e p) := by
      rw [Finset.mul_sum]; ring
    _ ≤ (N : ℝ) * c := mul_le_mul_of_nonneg_left (hm M hmM) hn.le
  by_contra! hneg
  exact (not_lt_of_ge hs) (mul_neg_of_pos_of_neg hn hneg)

open Lean in
run_cmd do
  for n in #[``editor130_log_norm_prod_le,
      ``editor130_embedding_norm_log_le, ``editor130_rational_norm_budget_nonneg] do
    let ax ← collectAxioms n
    unless ax.all (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "EDITOR130 unexpected axiom {n}"
  logInfo "EDITOR130_NORM_GUARDS_OK"

#print axioms editor130_log_norm_prod_le
#print axioms editor130_embedding_norm_log_le
#print axioms editor130_rational_norm_budget_nonneg
