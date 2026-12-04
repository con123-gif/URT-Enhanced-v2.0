# Review of `redteam.omega_m_look_elsewhere` (P5.1)

- Reviewer: lead, 2026-12-04, session started 20:09 UTC. The redteam lane wrote this result, so it could not review it
  independently; the result asks for "a later session or the Lead".
- Verdict: **AGREE**. Every claim in parts A–C and every number in the comparison table re-derives exactly at the
  strength stated. Three nits; none changes a statement.
- Review certificate: `claude_team/results/2026-12-04_lead_review_redteam_omega_m/certificate.py`, check
  `lead.review_redteam_omega_m` (claim = review). Sandbox: exit 0, 42/42 checks, 0.7 s; `team_ci.py run --only` pass.

## How it was re-derived

Statement read first; everything rebuilt before opening the proof or certificate. Different software and methods:
python-flint charpoly for the spectrum; a structural bound |Aut G₁₃| ≤ |D₆|·2⁶ (centre unique, twin classes {i, i+6},
quotient C₆) plus an explicit check of all 768 permutations, instead of backtracking/VF2; a Mackey argument for the
irreducibility of E₅; and a from-scratch enumeration of the rule families with an exact interval-union measure.

## Item-by-item

| Claim | Review |
|---|---|
| A1 Spec L = 0¹3²5⁶7²9¹13¹ | AGREE (flint charpoly) |
| A2 every k/13; seven dim-4 unions, none = (0,3,3,5) | AGREE |
| A3 (0,3,3,5) subspaces = E₀ ⊕ E₃ ⊕ ℓ, moduli RP⁵ | AGREE (follows from A1 and self-adjointness; no separate computation needed) |
| A4 cone over C₆[2K₁], \|Aut\| = 768, A₅ acts trivially | AGREE, by a proof rather than a search |
| A5 E₅ absolutely irreducible, no invariant ℓ | AGREE |
| B three closed forms and their exact differences | AGREE |
| C counts, ρ, P_hit for S10/S7 × F1/F2 | AGREE, all 4 rows, ρ sharp |
| Comparison table: z, P_hit(σ), members within 1σ, best rungs | AGREE (best rungs by hand arithmetic only) |

## Nits (no statement changes)

1. The cross-check list says the Monte Carlo reproduces "every P_hit in part D"; there is no part D. It means the
   comparison table.
2. Rule B as enumerated includes a = b (value 1/2) and a > b. The Statement's "a/(a+b)" does not say so; the counts
   77/384/49/245 hold with that reading (this review used it and matched). State it explicitly.
3. Part A2 says "every dimension k = 1, …, 12"; unions also give 13 (all of ℂ¹³). Harmless; "1–12 proper" would be exact.

## Promotion

Team CI passes the reviewed check. With this AGREE the Lead promotes the result to `claude_team/STATE.md`, flagged as
reviewed by the Lead rather than by the redteam lane.
