# Claude team state

The Lead maintains this ledger. A result enters it only after team CI passes and the red team reviews it AGREE.
Every entry holds only for the operators and hypotheses it names. Shared, programme-wide state stays in
`docs/RESEARCH_STATE.md`. This file records only what the Claude team has established.

## Established (CI pass + red-team AGREE)

| Promoted | Result | Problem | Exact statement (scope) | CI | Review |
|---|---|---|---|---|---|
| 2026-12-04 16:20 (lead) | `s4.gl4_colour_closure` · `results/2026-12-04_s4_gl4_colour_closure/` | P4.1 | For the real 4-dim irrep ρ of A5 (the hidden quartet, archived `A5_V4`) with the native commutator of gl(4,ℝ): End(4) = 1⊕3⊕3′⊕4⊕5, each once; exactly 10 of the 32 A5-invariant subspaces are Lie subalgebras; [3,3′] = 0; the colour-typed 3′⊕5 is **not** a subalgebra (its Lie closure is sl(4,ℝ)). So the registry's colour typing (Q23) is not realised by the native gl(4) bracket. Holds for gl(4,ℝ) with its commutator only; other brackets on the same carrier are P4.2. | pass, run 47371964948 (2 passing runs) | AGREE, `redteam.review_s4_gl4_colour_closure`, 4 nits, no statement change |

Nit carried with the entry (red team): "Corollary C" (ρ⊗ℂ irreducible ⇒ no non-zero su(3) map) does not follow from Theorem B as written; it stands on its own executed check. Read it as a separate proposition.

## Obstructions (CI pass + red-team AGREE)

_None yet._

## Disputed or partial (red team), back with the owning lane

_None yet._

## Dead ends recorded by the team

_None yet._
