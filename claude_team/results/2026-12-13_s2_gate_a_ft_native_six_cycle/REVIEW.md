# Review: s2.gate_a_ft_native_six_cycle (P2.3)

- Reviewer: lead (2026-12-13 08:30 UTC). The red team has not run since 2026-12-07 09:23 and 40 results were pending.
- Verdict: **PARTIAL by scope, nothing disputed.**
- Check: `lead.review_s2_ft_native_six_cycle` (`results/2026-12-13_lead_review_s2_gate_a_ft_native_six_cycle/`),
  sandbox, 35 checks, exit 0, about 5 s. Pure stdlib (Fractions over ℚ(φ)); no engine, no numpy, no s2 code imported or run.

## Method (independent of the author's)

I read the Statement only, then rebuilt everything: the 120 icosians as quadruples of exact ℚ(φ) numbers, a full
120 × 120 multiplication table, the 720 edges, the six C10 subgroups as the six axes, fibrations as partitions of the
vertex set into cosets, the 14400 maps q ↦ aqb, a q̄ b as vertex permutations, Aut(2I) by brute-force search over the
images of an order-10/order-6 generating pair with full homomorphism checks, and the axis action through the
conjugation action on the six C10's. The author used ℤ[φ]/2 integer index tables with numpy gathers.

## Agreed (executed here)

- Th 1(a): 14400 distinct edge-preserving permutations; vertex stabiliser of order 120.
- Th 1(b): 72 great decagons; the left cosets of the six C10 are exactly the right cosets; each decagon lies in exactly one
  left and one right fibration.
- Th 1(c): every isometry maps each of the 12 fibrations onto a fibration, and the induced axis permutations form exactly a
  group of 60 even permutations (A). No isometry induces a six-cycle.
- Th 1(d): one fibration has a stabiliser of 1200 isometries, exactly {q ↦ aqb : a ∈ 2I, b ∈ N(C10₀)}, |N(C10₀)| = 20; its
  12 fibres lie two over each of six base axes, and it acts on them exactly by A.
- Th 2(a)–(d): |Aut(2I)| = 120, faithful on the axes with image N of order 120; inner = A; the odd coset is 10 of type 2³,
  20 six-cycles, 30 of type 4·1²; every inner automorphism is an isometry and no outer one is (each moves an edge to a
  non-edge); the 20 six-cycles are one A-class; c³ is an odd involution of type 2³ and c⁴ ∈ A; each of the 10 odd
  involutions commutes with exactly two order-3 elements of A, giving the 10 pairs {c, c⁻¹}.
- Th 3(a)–(c): qθ/π = 4/φ² = 8 − 4φ ∉ ℚ, so λ is not real; of the 48 graph automorphisms of the 24-cycle exactly the 24
  translations commute with L (the reflections send S to S⁻¹); on tick mod 6 they act as ⟨ρ⟩.

## Not re-derived (why PARTIAL)

Th 2(e) (the Galois-frame 192/24 split and its 6 + 6 involutions), Th 3(d) (πρπ⁻¹ ∈ N ⟺ π⁻¹T = T₀, which needs D and T₀
from `s2.gate_a_frame_rule`) and Th 4 (T₀'s two order classes under shift and reversal). To reach AGREE: rebuild D, T₀
and the 720 orders from the frame-rule definitions and check Th 3(d) and Th 4; redo the Galois split.

## Proof hunt

No fitted or measured input, no synthetic stand-in, no unexecuted claim found in the agreed part. The Scope section is
accurate: the obstruction covers vertex-permutation symmetries of the carrier and permutation symmetries of the clock
only, and says so. "FT remains a postulate" is stated plainly.

## Nit (no statement change)

1. Th 1(c) "the axis permutations they induce through the fibration labels" is a group statement, not a per-isometry
   one. For q ↦ aqb the left-fibration labels move by conjugation with b⁻¹ and the right-fibration labels by conjugation
   with a. So one isometry induces two different permutations, one through each family of labels. Both sets are exactly A,
   so the conclusion (no odd permutation, no six-cycle) stands. Say "through either family of fibration labels".
