# Q167: the level-resolved hidden readout and the second law

**Status: THEOREM (A, C) + OBSTRUCTION (B, D, E). CLOSED INTERNALLY / PHYSICAL IDENTIFICATION
PENDING.** No gate is closed. Claude, 2026-12-01 (scheduled `[derive]` session, Gate E). This
is the "Next" of Q166 (`2026-12-01_q166_hidden_second_law/`).

Certificate: `Q167_LEVEL_RESOLVED_SECOND_LAW.py` (check `research.q167_level_resolved_second_law`).
It first runs the Q166 certificate unmodified, and Q166 runs Q165, so all of their assertions
are re-checked. It then reuses their objects. It ran in the Claude sandbox, exit 0 in about
9 s, using numpy and the standard library only.

## Objects (all original; nothing new declared)

- The Q124a bath: 444 states, 1032 one-spin links, heat-bath rates 1/(1+e^{βΔH}), dt = 1/13.
- The Q101 face source h = P(C Pl s)² and σ_x = ĥĥᵀ. These give the five exact orbits and the
  link-count matrix N (Q166 B).
- The level-resolved readout from the Q166 "Next":
  Γ̃(π) = ⊕_{ℓ=0,1,2} Σ_{H(x)=ℓ} π(x)σ_x.
  - The 24 states with h = 0 read as (1−p0)P3/4 + p0P5/4.
  - The declared P/8 is p0 = 1/2.
- The hidden relative entropy D̃_n = D(Γ̃π_n ‖ Γ̃π_β).

## Prior-work ledger

| Source | Content | Executed |
|---|---|---|
| Q166 | Exact orbit lumping and N. Γ (not level-resolved) has no second law, even on invariant starts. A float probe suggested Γ̃ is monotone. | CI PASS; re-run here |
| Q165 | Five-class source table; class moments are isotropic. | CI PASS; re-run here |
| 2026-11-24 H64 Markov/Lyapunov | Relative-entropy contraction on a different carrier (H64 pair flips). | cited |

## Statements

**A (exact reduction).** Take an orbit-invariant start with orbit weights
w = (ground, E1b, E1a, h0, barrier). Then D̃ = KL(Lw ‖ Lπ_β), where L is the 5×5
column-stochastic matrix

  rows (0), (1,3), (1,5), (2,3), (2,5):
  L = [[1,0,0,0,0], [0,1,1−p,0,0], [0,0,p,0,0], [0,0,0,1−p0,3/4], [0,0,0,p0,1/4]].

- Here p = p5(E1a) = 490/739 + 105√5/1478.
- The level-0 block has a fixed shape, (3P3+P5)/16, and the 4-fold degeneracy cancels in
  the relative entropy.
- det L = p(1−4p0)/4, so L is invertible exactly when p0 ≠ 1/4.
- Float cross-check: this matches the full 20×20 level-block relative entropy on the 444
  chain to within 10⁻¹¹.

**B (exact; the data-processing route needs p0 = 1).** There are no same-level inter-orbit
links, so the lumped chain is

  T = I + dt(d·K_dn + u·K_up),

where K_dn and K_up are integer generators, d = 1/(1+e^{−β(√5−1)}), u = 1 − d, and both d and
u are positive for every real β.

- Since L is invertible, the only linear map on the readout that acts as the bath is
  T′ = LTL⁻¹.
- The level-2 columns of LK_dnL⁻¹ are given below; the certificate checks these formulas
  exactly on 9 rational p0. Each entry times (1−4p0) is a polynomial of degree ≤ 2 in p0, so
  those points prove the formulas identically.
- The up-generator columns are exactly zero at these positions. Write den = 1 − 4p0.

  | entry (row \| column) | value |
  |---|---|
  | (1,3) \| (2,3) | (5 − 4p0(4−2p))/den |
  | (1,5) \| (2,3) | −8p·p0/den |
  | (2,5) \| (2,3) | −p0/den |
  | (1,3) \| (2,5) | (4(1−p0)(4−2p) − 15)/den |
  | (1,5) \| (2,5) | 8p(1−p0)/den |
  | (2,3) \| (2,5) | 3(1−p0)/den |

- For p0 < 1/4, the (1,3)|(2,5) entry is negative, because 16 − 8p < 15.
- For 1/4 < p0 < 1, the (1,5)|(2,5) entry is negative.
- So for every p0 ∈ [0,1) \ {1/4}, every β ∈ ℝ and every dt > 0, T′ has a negative
  off-diagonal entry and is not stochastic.
- At the declared p0 = 1/2: T′[(1,3),(2,3)] = dt·d·(3 − 4p) = dt·d·(257 − 210√5)/739 < 0.

**C (THEOREM, exact: a second law at p0 = 1).** Take p0 = 1, i.e. h = 0 reads as P5/4.

- Both LK_dnL⁻¹ and LK_upL⁻¹ are generators: their off-diagonal entries are ≥ 0 and their
  column sums are zero. Their largest diagonal magnitude is 6.
- Since d + u = 1, T′ = I + dt(d·A_dn + u·A_up) is stochastic for every β ∈ ℝ and every
  dt ≤ 1/6, which includes the declared 1/13.
- T′L = LT and T′Lπ_β = Lπ_β. By data processing, D̃_{n+1} ≤ D̃_n for every orbit-invariant
  start and every β, including β < 0.
- Float sanity check: 8000 Dirichlet starts showed no rise.

**D (OBSTRUCTION, rigorous: the declared P/8 has no invariant second law at β = −1).**

- At p0 = 1/2, β = −1 and w0 = (1, 9, 3, 27, 0)/40, the certificate gives
  D̃_0 ∈ [0.093800458, 0.093800458] and D̃_1 ∈ [0.093930519, 0.093930519], so D̃_1 > D̃_0.
- This uses outward-rounded Fraction intervals. √5 is enclosed to 10⁻⁶⁰, e^{√5−1} by Taylor
  series with a remainder bound, and every log by an atanh series with a remainder bound.
  ln 2 and ln 3 are self-tested to 20 and 17 digits.

  **Scope (float, not a proof).** At p0 = 1/2, 20000 invariant Dirichlet starts per β:

  | β | max one-step rise | local χ² contraction ratio |
  |---|---|---|
  | −3 | −3.7e-5 (the optimiser finds +2.7e-4) | 0.9977 |
  | −1 | −6.8e-4 (sampling misses the rigorous rise of D) | 0.9732 |
  | −0.5 | −5.0e-4 | 0.9538 |
  | 0 | −1.7e-4 | 0.9274 |
  | 1 | −1.3e-3 | 0.8751 |
  | 3 | −2.3e-4 | 0.8527 |
  | 8 | −1.2e-5 | 0.8533 |

  - A sandbox Nelder–Mead search (not committed) finds rises only for β ≤ −1, and none above
    2e-16 for β ≥ −0.5.
  - So for β ≥ 0, monotonicity under P/8 is supported by sampling but **not proved**.
    Because of B, any proof must use the geometry of (Lπ_β, L·simplex). No
    stochastic-map argument can work.

**E (OBSTRUCTION, exact: no second law for general starts, for every β, dt and p0).**

- States 16 and 174 are both E1b, and 174 is not the flip of 16. They have h₁₆ = ±h₁₇₄
  exactly in Q(√5), so σ₁₆ = σ₁₇₄.
- Their exact neighbour sums S_i(ℓ′) = Σ_{k∼i, H(k)=ℓ′} σ_k differ at levels 0 and 2.
- Both have the same number of h = 0 neighbours, so p0 drops out.
- Take y = π_β + ε(e_i − e_j) with 0 < ε ≤ π_β(j). Then Γ̃y = Γ̃π_β, so D̃_0 = 0.
- Block ℓ′ of Γ̃(My) − Γ̃π_β equals ε·dt·r_β(1→ℓ′)·(S_i(ℓ′) − S_j(ℓ′)) ≠ 0, so D̃_1 > 0.
- This holds for every β ∈ ℝ, every dt for which M is stochastic, and every p0 ∈ [0,1].
- Count of such σ-degenerate non-flip pairs: 120 in E1b and 600 in the barrier orbit.
- So the kernel of Γ̃ is not bath-invariant: the readout forgets information that the bath
  later turns into visible hidden-sector change.
- Float illustration at β = 3: D̃_0 = 1e-15, D̃_1 = 1.49e-8.

## What this settles and what it does not

- On invariant starts, a stochastic dilation of the bath through the level-resolved readout
  exists exactly when h = 0 reads P5/4 (p0 = 1). Then the hidden second law holds for every
  β (C).
  - This is a new conditional selection: the second-law requirement singles out p0 = 1 among
    the isotropic h = 0 conventions.
  - The declared P/8 (p0 = 1/2) is not that convention. Its second law fails rigorously at
    β = −1 and is open for β ≥ 0.
  - p0 = 1 is not derived from the Cathedral. It is selected by a thermodynamic requirement,
    so it is conditional.
- For general starts, no isotropic h = 0 convention rescues Γ̃ (E). A hidden second law for
  arbitrary bath states needs a readout finer than the level-resolved one. At minimum, it
  must separate the σ-degenerate E1b and barrier pairs.
- Physical identification remains open: the hidden sector, the Δ² KMS state, and any horizon
  or thermodynamic law. No fitted constant enters. β = 3 and dt = 1/13 are archived values;
  other β serve only to set scope.

## Next

Q168 [derive] (E). Use the declared P/8 readout on invariant starts. Prove D̃_{n+1} ≤ D̃_n at
the declared β = 3: a 4-variable inequality on L·simplex. Suggested route: a rigorous interval
branch-and-bound away from π_3, plus a local quadratic bound (contraction ratio 0.8527) near
π_3. Then locate the threshold β_c ∈ (−1, −0.5) below which the rise appears.
