# The frame rule FR is the signed count of in-frame time shifts. On Walsh 2 and Walsh 4 the 90° coefficient of Abar_D is −1/15 times the net adjacency sign of the one-step time shifts that keep a pair of digits inside one octahedral frame. FR holds for every sign choice exactly when the digit rotation preserves the pulled-back frame total (128 classes, the bridge orbit among them). These are exactly the orders read off the six-cycles of N_S6(A5) ≅ PGL(2,5). FR also holds on 64 classes of one further total, by a sign condition. At σ₁ FR picks orbit 1 inside B; at σ₀ it does not (orbits 1 and 3); at the lift average it equals FR for Q.

- Problem: P2.3, the base slot. This is LEAD DIRECTIVE 2026-12-07 04:30, item 1: the exact condition on D that kills the
  same-frame coefficient, the 192-class set described, and FR at σ₀, σ₁ and the lift average.
- Lane: s2
- Type: CLASSIFICATION (the FR set by pulled-back total, complete on all 768 classes), with a closed-formula THEOREM, a
  structural THEOREM (ρ-invariance), and a lift census. It also carries an OBSTRUCTION: FR at σ₀ does not separate
  orbit 1 from orbit 3.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07, `certificate.py`: exit 0, 37 checks in 14.5 s. This includes the archived Q65
  certificate, run unmodified (≈ 12 s). Arithmetic is exact throughout: int64 twirls, `fractions`, and the engine's
  ℚ(√5) for the frame geometry. `--negative-control` (the formula without the adjacency signs) exits 1. Locally,
  `team_ci.py run --only s2.gate_a_frame_rule` passes in 14.5 s and `infra.team_structure` passes. Team CI: see the
  commit's run.
- Check: `s2.gate_a_frame_rule`

## Setting and notation

The setting is that of `s2.gate_a_soft_lines_hecke`. Abar_D = (1/60) Σ_g g M_D g⁻¹, with M_D = (I − Q_D)ᵀ(I − Q_D) and
Q_D = Q₂/2 written in code coordinates through the signed dictionary D. On Walsh 2 and Walsh 4, in the Seidel basis
e_P = s_P χ_P, Abar_D is a combination of the six A5 orbitals on the 15 axis pairs. **x_F(W2; D)** and **x_F(W4; D)** are
its coefficients on the 90° (same-frame) orbital. **FR** on a block means x_F = 0 there.

- Digits j = 0..5 are the time positions of a history. π(j) = D[j] // 2 is the axis at time j. v_j = the vertex that
  D's digit value 0 picks on that axis.
- **τ_D(j, k) = +1** if v_j and v_k are adjacent on the icosahedron, and **−1** otherwise.
- **Frames.** The 15 two-fold axes (one per axis pair) fall into 5 frames of 3 mutually perpendicular axes. Each frame
  is a syntheme (a perfect matching of the 6 five-fold axes). The 5 frames form the A5-invariant synthematic total T
  of Q45. **T_D** is T pulled back to the digits through π.
- **ρ** is the digit rotation j ↦ j + 1 mod 6. On histories it is the lift σ₀.

## Statement

**Lemma 1 (Walsh shift; exact on the 64 history characters ψ_T, T ⊆ {0..5}).**
- Q ψ_T = ψ_{T−1} if 0 ∉ T, and 0 otherwise.
- Qᵀ ψ_T = ψ_{T+1} if 5 ∉ T, and 0 otherwise.
- QᵀQ is the projector onto span{ψ_T : 0 ∉ T}.
- Through D, χ_m ∘ idx = (−1)^{ε(T)} ψ_T, with T = π⁻¹(m).

So in the Walsh basis M_D has off-diagonal entries only between ψ_T and ψ_{T+1}.

**Theorem 2 (closed formula; equal to the direct twirl on all 768 classes).**

  x_F(W2; D) = −(1/15) Σ_{e ∈ E2(D)} τ_D(e),  where E2(D) = { {j,k} → {j+1,k+1} : 0 ≤ j < k ≤ 4, both pairs in one frame of T_D };
  x_F(W4; D) = −(1/15) Σ_{e ∈ E4(D)} τ_D(e),  where E4(D) = { {a,5} → {0,a+1} : 1 ≤ a ≤ 3, both pairs in one frame of T_D }.

Here τ_D(T → T′) = τ_D(T) τ_D(T′). So **FR(W2) holds iff the one-step time shifts that keep a digit pair inside one
octahedral frame carry zero net adjacency sign.** Only the order (through T_D) and the adjacency signs enter. A step
can stay in one frame only if its two pairs are disjoint (k ≥ j + 2). There are 6 such W2 steps and 3 such W4 steps.

**Classification 3 (by pulled-back total; each total occurs on exactly 128 classes, two order classes).**
n2 = |E2| and n4 = |E4| are constant on each total.

| T_D (frames as digit synthemes) | ρ-orbit on totals | n2 | n4 | FR(W2) | FR(W4) | 15·x_F(W2) = −Σ τ (classes) | base orbits |
|---|---|---|---|---|---|---|---|
| T₀ = 01\|23\|45 02\|14\|35 03\|15\|24 04\|13\|25 05\|12\|34 | fixed | 0 | 0 | 128 | 128 | 0: 128 | 1 |
| T₂ = 01\|25\|34 02\|14\|35 03\|12\|45 04\|15\|23 05\|13\|24 | 3-cycle | 2 | 0 | 64 | 128 | −2: 32, 0: 64, 2: 32 | — |
| T₁ = 01\|24\|35 02\|15\|34 03\|12\|45 04\|13\|25 05\|14\|23 | 3-cycle | 1 | 1 | 0 | 0 | ±1: 64 each | — |
| T₁′ = 01\|25\|34 02\|13\|45 03\|15\|24 04\|12\|35 05\|14\|23 | 3-cycle | 1 | 1 | 0 | 0 | ±1: 64 each | — |
| T₃ = 01\|23\|45 02\|15\|34 03\|14\|25 04\|12\|35 05\|13\|24 | 2-cycle | 3 | 3 | 0 | 0 | ±1: 48 each, ±3: 16 each | 3, X |
| T₅ = 01\|24\|35 02\|13\|45 03\|14\|25 04\|15\|23 05\|12\|34 | 2-cycle | 5 | 1 | 0 | 0 | −3: 24, −1: 48, 1: 32, 3: 16, 5: 8 | 5 |

**Corollary 4 (the 192 and the 256, described).**
- FR(W2) ⟺ T_D = T₀ (128 classes, any signs), **or** T_D = T₂ and τ(0,4) τ(1,5) τ(1,3) τ(2,4) = −1 (64 classes).
  On T₂ the two in-frame steps are {0,4} → {1,5} and {1,3} → {2,4}.
- In Q24 orbits this is 16 + 8 = 24.
- FR(W4) ⟺ T_D ∈ {T₀, T₂} (256 classes, any signs).
- A total with odd n2 never satisfies FR(W2).

**Theorem 5 (structure: what FR's unconditional part is).**
- T₀ is the **unique** total on the digits that the digit rotation ρ preserves.
- ρ permutes T₀'s five frames as a 2-cycle and a 3-cycle, so it fixes no frame. ρ permutes the six totals with cycle
  type (3, 2, 1): T₀ is fixed, {T₃, T₅} is the 2-cycle, and {T₁, T₁′, T₂} is the 3-cycle.
- Hence no rotation step d → ρ(d) stays inside a frame of T₀. The shift steps of E2 and E4 are rotation steps, so
  E2 = E4 = ∅ on T₀. Every other total has an in-frame rotation step.
- On the 128 T₀-classes FR therefore holds on W2 and W4 for **every** sign choice, at Q, at the lift average, at σ₀
  and at σ₁.
- **The orders with T_D = T₀ are exactly the 120 orders read off the 20 six-cycles of the normaliser N_S6(A5) ≅
  PGL(2,5).** None of these six-cycles lies in A5. This executes §3 of the archived Hopf note
  (`research_archive/2026-11-12_hopf_time_and_axis_order/`, WIP, never on CI), which found these 2 of 12 order classes.
- ρ² preserves exactly T₀, T₃ and T₅. Each of these holds two of P₁ = 01|23|45, P₃ = 03|14|25 and P₅ = 05|12|34, so
  they are the exceptional totals of Q45/Q46. The whole recorded base B lies in them.
- So FR, in its sign-free and lift-free part, reads: **"the time shift, carried through D's order, permutes the five
  octahedral frames"** (call it FT). FT holds on 2 of the 12 order classes (16 of 96 Q24 orbits). Inside B it holds
  exactly on orbit 1.

**Theorem 6 (FR at the lifts; all 768 classes).**
- **Lift average.** Abar^avg := twirl(2I − Q − Qᵀ) = E_σ[Abar^σ] satisfies Abar^avg − Abar^Q = K/6 exactly (K = Walsh
  weight). This re-derives `s2.gate_a_lift_criterion` Lemma 1. So x_F(avg) = x_F(Q) on every class, and **FR at the
  lift average is FR for Q**: 192 classes, orbit 1 inside B.
- **σ₀ and σ₁.** σ₀ is the digit rotation; σ₁ is the rotation with the wrapped digit complemented.
  - x_F^σ = −(1/15) Σ over the in-frame cyclic steps T → rot T of τ(T) τ(rot T). The wrap sign is (−1)^{b[0∈T]} on W2
    and (−1)^{b[0∉T]} on W4, with b = 0 for σ₀ and b = 1 for σ₁.
  - So x_F(W4) = x_F(W2) at σ₀ and x_F(W4) = −x_F(W2) at σ₁; at both lifts FR(W2) ⟺ FR(W4).
  - In-frame rotation steps per class: 0 on 128 (T₀), 2 on 384 (the 3-cycle), 6 on 256 (T₃, T₅).
- **Census.** FR holds on 480 classes at σ₀ and on 320 at σ₁, each a union of whole Q24 orbits.
- **Base values (W2, W4).**

| lift | orbit 1 | orbit 3 | orbit 5 | orbit X | FR inside B |
|---|---|---|---|---|---|
| Q and lift average | (0, 0) | (1/5, −1/5) | (1/3, −1/15) | (−1/15, −1/5) | {1} |
| σ₀ | (0, 0) | (0, 0) | (4/15, 4/15) | (−4/15, −4/15) | **{1, 3}** |
| σ₁ | (0, 0) | (2/5, −2/5) | (2/5, −2/5) | (2/15, −2/15) | {1} |

So FR picks orbit 1 inside B at Q, at the lift average and at σ₁ (the lift every conditional selection picks). At σ₀
it does not: orbit 3 passes too. Orbit 3's total T₃ has six in-frame rotation steps whose signs cancel at b = 0.

## Proof

**Lemma 1.** Q f(h) is the mean of f over the two successors 2h, 2h + 1 (mod 64). The new digit 0 is free, and digit j
moves to j + 1, so ψ_T averages to 0 when 0 ∈ T and becomes ψ_{T−1} otherwise. Qᵀ is the same computation over
predecessors, where digit 5 is free. QᵀQ ψ_T = [0 ∉ T] Qᵀ ψ_{T−1} = [0 ∉ T] ψ_T. The dictionary statement is
`index(h, D)` read bitwise. Part 1 executes all of this.

**Theorem 2.** The twirl projects onto the commutant, so the 90° coefficient is the average of s_P s_Q ⟨χ_P, M_D χ_Q⟩/64
over the 15 ordered same-frame pairs in F₊. M_D is symmetric, so the F₊ and F₋ sums agree. Expand
M = I − Q − Qᵀ + QᵀQ. For P ≠ Q, Lemma 1 leaves only the entries −64 between ψ_T and ψ_{T+1}, with sign
(−1)^{ε(T)+ε(T+1)}.

For two distinct axes, exactly one of the two vertex pairings is an icosahedron edge. Hence s_{π{j,k}} (−1)^{ε_j+ε_k}
= τ_D(j, k). The Walsh-4 column of P is χ_{P^c}. The 4-set steps T′ → T′ + 1 with 5 ∉ T′ are the complements of
{a, 5} → {0, a + 1}, and the global sign ε(all) cancels in the product. Frame pairs are disjoint, so only disjoint steps
count. Part 2 checks the formula against the direct 64 × 64 twirl on all 768 classes.

**Theorem 5.** Suppose d and ρd lie in one frame s of a ρ-invariant total. Then ρs contains ρd, and ρs belongs to the
same total. Each pair lies in exactly one syntheme of a total, so ρs = s, contradicting the fact that ρ fixes no frame
of T₀. The cycle types, the uniqueness of T₀, the normaliser computation (|N_S6(A5)| = 120, 20 six-cycles, read-off
orders = the T₀ orders) and the ρ² statement are executed in Part 6.

**Theorem 6.** E_σ[P_σ] = Q, so E_σ[(I − P_σ)ᵀ(I − P_σ)] = 2I − Q − Qᵀ. The difference from M_D is I − QᵀQ, the
projector onto {ψ_T : 0 ∈ T}, whose twirl is K/6. For constant β = b, P_σ ψ_T = (−1)^{b[0∈T]} ψ_{rot T}. The rest is as
in Theorem 2. Part 5 checks it against the direct twirls of σ₀ and σ₁ on all 768 classes.

## Scope (the hypotheses this holds under)

- FR is the 90° orbital coefficient of the Walsh-2 and Walsh-4 blocks of the A5-twirled one-step Dirichlet form
  M = (I − X)ᵀ(I − X). Here X is Q₂/2 (Q), P_σ₀, P_σ₁, or the lift average (2I − Q − Qᵀ form). Nothing is claimed for
  lifts with non-constant β. Their P_σ mixes Walsh weights, so the blocks are not invariant.
- The classification is complete on all 768 proper-A5 classes of signed dictionaries. The base orbit labels come from
  the archived Q65 certificate, executed unmodified.
- **FR and FT remain postulates.** Nothing here derives why the time shift should permute the octahedral frames. The
  result says exactly what FR asks of D: an order condition on 128 classes, plus a sign condition on 64 more.
- Theorem 5's normaliser statement identifies FT with the Hopf note's selection. The Hopf note itself remains WIP. Its
  mod-5 remark (the URT map reduces to x ↦ 2x + 4 on P¹(F₅)) is not used. That map has cycle type (4, 1, 1), not a
  six-cycle, so it does not supply ρ by itself.

## Prior-work ledger

Searched `docs/RESEARCH_STATE.md`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` for: frame rule,
perpendicular two-fold, octahedral frame, syntheme, synthematic total, Walsh shift, partial shift, six-cycle, normaliser.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-07_s2_gate_a_soft_lines_hecke/` (Theorem 8) | FR defined; counts 192 (W2), 256 (W4); base values; orbit 1 inside B | team, review pending | yes, reproduced here (Part 2) |
| `claude_team/results/2026-12-06_s2_gate_a_lift_criterion/` (Lemma 1) | Abar^Q = E_σ[Abar^σ] − K/6 | team, review pending | re-derived and executed here (Part 5) |
| `research_archive/2026-11-12_q45_zero_coset_orders/` | the pulled-back A5 total T_o; exceptional orders ⟺ T_o ∋ P₁, P₃ or P₅ (6 of 12) | archive THEOREM (criterion census-checked) | not re-run; the ρ²/P₁P₃P₅ link is checked independently (Part 6) |
| `research_archive/2026-11-12_q46_rotation_mechanism/` | exceptional ⟺ some g ∈ A5 acts through o as i ↦ i + 2 | archive THEOREM | not re-run; consistent with ρ²-invariance (Part 6) |
| `research_archive/2026-11-12_hopf_time_and_axis_order/` §3 | the 20 six-cycles of N_S6(A5) select 2 of 12 order classes | WIP, never on CI | **executed here** (Part 6): they are exactly the T₀ orders |
| `research_archive/2026-11-12_q62_lift_carrier/` | σ₀ and σ₁ are the only signed-bit-permutation lifts; signed A5 × ⟨I⟩ has no axis six-cycle | archive | not re-run; consistent: ρ acts on T₀ orders through PGL(2,5) \ PSL(2,5) |
| `research_archive/2026-11-13_q65_horizon_conditioned_selection/` | base orbits 1, 3, 5, X | archive | executed unmodified (Part 4) |

No archived or team record states the closed formula, the classification by total, or FR at σ₀/σ₁.

## What stays open

- **A native reason for FT.** "The time shift permutes the five frames" is now a sharp, sign-free, lift-free order
  condition: T_D = T₀, equivalently the order is read off a six-cycle of PGL(2,5). Still undecided:
  - whether a native object (the 24-clock, the Hopf carrier, the URT map mod 5) supplies a PGL(2,5) six-cycle as the
    time order;
  - the choice between T₀'s two order classes;
  - the signs. FT fixes no sign: all 64 hold on T₀, and orbit 1 is 8 of its 128 classes.
- **FR at σ₀ fails to select.** At the reversible lift σ₀, FR admits orbit 3. A reading of FR that is to pick orbit 1 must
  be posed at Q, at the lift average or at σ₁.
- **T₂'s sign-dependent 64 classes.** They hold FR(W2) by cancellation, not by structure. A principle that wants only
  the structural part should be stated as FT, not as FR.
- The c-slot consolidated OBSTRUCTION (LEAD DIRECTIVE item 2) is the next s2 session.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
