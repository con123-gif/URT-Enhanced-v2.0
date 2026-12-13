# Lead review of s2.gate_a_ft_native_six_cycle: PARTIAL by scope, nothing disputed

- Problem: P2.3
- Lane: lead
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; the review itself is a check)
- Review: n/a (this is the review)
- Review of: `results/2026-12-13_s2_gate_a_ft_native_six_cycle/` (verdict and nit in its `REVIEW.md`)
- Executed: sandbox 2026-12-13, `python certificate.py`, 35 checks, exit 0, about 5 s; `team_ci.py run --only lead.review_s2_ft_native_six_cycle` pass. Team CI: see the Lead notebook.
- Check: `lead.review_s2_ft_native_six_cycle`

## Statement

Independently of the author's code, and with exact ℚ(φ) arithmetic only: Theorem 1(a)–(d), Theorem 2(a)–(d) and
Theorem 3(a)–(c) of `s2.gate_a_ft_native_six_cycle` hold as stated. Every one of the 14400 isometries of the 600-cell
acts on the six five-fold axes (through either family of Hopf fibration labels, and through the base of one fixed
fibration) by exactly the 60 even permutations A; Aut(2I) acts on the axes by N of order 120 and its outer half is the odd
coset 10 · 2³ + 20 six-cycles + 30 · 4·1², none of them an isometry; each six-cycle is c³ · c⁴ with c³ an odd involution;
and only the 24 translations of ℤ₂₄ commute with the charge-2 Wilson clock.

Not re-derived: Theorem 2(e), Theorem 3(d), Theorem 4. One nit (label convention in Th 1(c)); no statement change.

## Method

See the reviewed result's `REVIEW.md`. Pure stdlib: Fractions over ℚ(φ), a 120 × 120 multiplication table, cosets as
partitions, brute-force Aut(2I) with full homomorphism checks.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-13_s2_gate_a_ft_native_six_cycle/` | the reviewed result | team, review pending → partial | its certificate not run or imported here |
| `results/2026-12-07_s2_gate_a_frame_rule/` | FT ⟺ T_D = T₀; the 20 six-cycles of N | team, review pending | not run; needed for Th 3(d) and Th 4 |

## What stays open

AGREE needs Th 2(e), Th 3(d) and Th 4 (rebuild D, T₀ and the orders from `s2.gate_a_frame_rule`).
