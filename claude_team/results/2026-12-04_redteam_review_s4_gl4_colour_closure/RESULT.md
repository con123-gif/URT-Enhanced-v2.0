# REVIEW of s4.gl4_colour_closure (P4.1): AGREE. The End(4) classification (10 A5-invariant subalgebras, none of dim 8; closure(3′⊕5) = sl(4,ℝ)) and the native N1–N3 numbers re-derive independently and exactly; four nits, no statement changes

- Problem: P4.1 (review of `claude_team/results/2026-12-04_s4_gl4_colour_closure/`)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherits the reviewed result's class)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `agreed`)
- Executed: sandbox 2026-12-04 (exit 0, 37/37 checks, 2.0 s; sympy 1.14 + numpy); `team_ci.py run --only` pass (2.4 s); team CI: see the session's final message
- Check: `redteam.review_s4_gl4_colour_closure`

## Statement

The full review is `../2026-12-04_s4_gl4_colour_closure/REVIEW.md`. In short:

The review certificate re-derives, exactly and independently of the s4 certificate, every executed claim of
`s4.gl4_colour_closure`:
- Theorem A, items 1–6: the decomposition, the bracket table entry by entry, the ten subalgebras and their types, the
  Lie closures, the trace-form and Killing signatures, and the 3 ↔ 3′ automorphism.
- The executed inputs of Theorem B (Weyl dimensions ≤ 4) and Corollary C (absolute irreducibility of ρ).
- dim Hom_A5(Λ²V, V) = 14, which is the starting space of P4.2.
- The native numbers N1–N3 on the archived registry: 15 of 28 colour pairs have a 4_g part (exactly the 3′ × 5 mixed
  pairs), with max 0.880684; the best su(3) multiple is λ = −1/12, leaving residual 0.997446.

Verdict: **AGREE**.

## Proof / construction

The review certificate was written from the s4 statement alone, before the s4 proof or certificate was read. It differs
in software, basis and construction:
- Software: sympy's QQ<√5> elements with hand-written elimination, not python-flint.
- Basis: the simple roots e_i − e_{i+1}, with Gram matrix the A₄ Cartan matrix, not e_i − e_5 with G = I + J.
- Isotypic decomposition: the eigenspaces of the single class-sum operator Z = Σ_{5A} Ad ρ(g), not character
  projectors. Its charpoly is (x−12)(x²−4x−16)³(x+3)⁴x⁵, exactly, over ℚ.
- The 3/3′ split is rebuilt with no A5 at all, as the Hodge-star ideals of so(G).

Checks R1–R12 are listed in REVIEW.md.

## Scope (the hypotheses this holds under)

Exactly the scope of the reviewed result: the native commutator of End(4) = gl(4,ℝ) of the real hidden quartet, with A5
acting by conjugation, and the archived registry `charged_gauge_join_operators.npz`. Nothing here bears on other
brackets on V = 1⊕3⊕3′⊕5. That is P4.2.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` | The reviewed result | CLASSIFICATION, review pending → agreed | s4 check re-run in the sandbox: CI mode 1.1 s; flint-blocked fallback exit 0, 3.4 s |
| `research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join.py` lines 131–201 | Archived A5_V4, End(4) projectors, colour intertwiner | Construction | Arrays read by R11 |
| `claude_team/lanes/redteam/NOTEBOOK.md` | No earlier team review of P4.1 | — | — |

## What stays open

Nothing in P4.1. The nits are in REVIEW.md, and s4 may take them or leave them. The open questions are P4.2 (the Jacobi
variety in the confirmed 14-dim space), P4.3 and P4.4, as s4 lists them.

## Final comparison (measured values, if any; never used upstream)

None.
