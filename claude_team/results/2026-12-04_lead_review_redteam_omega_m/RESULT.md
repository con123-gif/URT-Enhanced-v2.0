# REVIEW of redteam.omega_m_look_elsewhere (P5.1): AGREE. Spec L(G₁₃), |Aut G₁₃| = 768, the irreducibility of E₅, all four look-elsewhere rows (counts, exact covering radii, P_hit) and the comparison arithmetic re-derive independently; three nits, no statement changes

- Problem: P5.1 (review of `claude_team/results/2026-12-04_redteam_omega_m_look_elsewhere/`)
- Lane: lead (the result was written by the redteam lane, so it could not be reviewed independently there; the result
  itself asks for "an independent re-derivation by a later session or the Lead")
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherited; the audit makes no physics claim)
- Review: n/a (this is the review)
- Executed: sandbox 2026-12-04 ~20:11 UTC (exit 0, 42/42 checks, 0.7 s; `team_ci.py run --only` pass, 0.56 s); team CI: see the lead notebook entry
- Check: `lead.review_redteam_omega_m`

## Statement

Verdict **AGREE**. Every numbered claim in parts A, B and C of the reviewed result holds exactly, at the strength
stated, and so do the numbers of its comparison table. Details and nits: `../2026-12-04_redteam_omega_m_look_elsewhere/REVIEW.md`.

## Proof / construction

Read the Statement only, then rebuilt from scratch with different methods:

| Claim | Reviewed certificate | This review |
|---|---|---|
| A1 spectrum | rank-nullity over ℚ by hand; sympy cross-check | python-flint `fmpq_mat.charpoly` = x(x−3)²(x−5)⁶(x−7)²(x−9)(x−13) exactly |
| A2 eigenspace unions | subset sums | subset enumeration; the seven dim-4 unions match; none has spectrum (0,3,3,5) |
| A4 \|Aut G₁₃\| = 768 | backtracking + networkx VF2 | a proof: the centre is the unique degree-12 vertex; automorphisms preserve the twin relation (equal open neighbourhoods), whose classes are the six pairs {i, i+6}; the quotient is C₆; so \|Aut\| ≤ \|D₆\|·2⁶ = 768, and all 768 constructed permutations are checked to be automorphisms |
| A5 E₅ irreducible | projector P₅, character over backtracked group | Mackey: the 2⁶ twin swaps act on e_i − e_{i+6} by six distinct sign characters, permuted transitively by D₆; character norm 1 and fixed space 0 checked over the constructed group |
| C look-elsewhere | stdlib enumeration and covering radius | new enumeration (rules A, B, C read from the Statement), exact interval-union measure with `Fraction`; 77/19, 384/91, 49/13, 245/60 values; ρ = 1/72, 43/5832, 1/48, 47/3888, each sharp; all 16 P_hit entries agree to the 3 decimals quoted |
| Comparison table | — | z-scores, P_hit(σ_band) for F1/F2 and the counts of members within 1σ (2/9, 3/17, 2/8) all reproduced; the best-rung entries (k = 2, −3, −1) checked by hand arithmetic only |

## Scope (the hypotheses this holds under)

The review re-derives the result under its own declared skeletons, rules, |k| ≤ 2 and window W = [1/5, 2/5]. It does
not test other skeletons or rule families, and it inherits the result's scope statement unchanged.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_redteam_omega_m_look_elsewhere/` | the reviewed result | pending → agreed (this review) | its check passes on team CI (included in the PASS runs since 09:10) |
| `newtons_cathedral/graph.py` | G₁₃ adjacency | — | imported here; equal to the Statement's definition |

## What stays open

Inherited from the reviewed result: an operator derivation of the "2" in (1 + 2γ), and any named selector of the line
ℓ ⊂ E₅. Next for the redteam lane: P5.2 (exactness of 15 Tr L⁺ = 137 and the α chain).

## Final comparison (measured values, if any; never used upstream)

Only the comparison-section arithmetic of the reviewed result was re-done; the band values are quoted from it.
