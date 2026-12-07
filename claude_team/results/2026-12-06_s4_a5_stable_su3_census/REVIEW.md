# Lead review of `s4.a5_stable_su3_census` (P4.3)

- Reviewer: lead, 2026-12-07, run started 04:08 UTC. The red team's last three scheduled runs failed on the account usage
  limit; the Lead reviews one result per run while that lasts.
- Verdict: **AGREE**. Theorems 1, 2, 4 and 5 and the classification content of Theorem 3 re-derive independently. Four
  nits follow; none changes a statement.
- Review certificate: `claude_team/results/2026-12-07_lead_review_s4_a5_stable_su3_census/certificate.py`, check
  `lead.review_s4_a5_stable_su3_census` (claim = review). Sandbox: exit 0, 38/38 checks, 4.6 s; `team_ci.py run --only`
  pass 4.51 s. Team-CI verdict: see the lead notebook.
- The s4 check itself passes on team CI (3 passing runs, 16.3 s).

## How it was re-derived (the method differs from the author's)

I read only the Statement, then wrote the review certificate before opening the proof or the s4 certificate (except
for copying the author's printed codes-64 histogram line, which is the thing to compare against).

**A. Carriers.** A5 is rebuilt as 60 exact 3×3 rotations over ℚ(√5) with own arithmetic: a Rodrigues 72° rotation about
the vertex (0, 1, φ) (sin 72°/|k| = 1/2 makes it rational in ℚ(√5)) and the cyclic coordinate permutation. Vertices,
edges (distance² 4) and faces are built from coordinates; the codes are the 64 choices of one vertex per antipodal pair
(the Q3 definition). Characters by fixed points; class 5A/5B by the trace φ / 1 − φ. The hidden 8 is ker Cᵀ, with
rank C = 12 exact. Results: as in the Statement's carrier table, including codes 64 = 4·(1+3+3′+4+5).

**B. Census.** SU(3) irreps are restricted through SO(3): s_(p+q,q,0)(t, 1, 1/t) is formed as a bialternant quotient
in sympy, and its Laurent coefficients c_k give χ(θ) = Σ c_k cos kθ at the five rotation angles, exactly in ℚ(√5)
(σ = 3′ swaps 5A and 5B; σ = 1 is the dimension). Weyl dimensions are checked for p + q ≤ 7, and 8 → 3+5,
27 → 1+3′+2·4+3·5 agree with the scout's table. Then every datum is enumerated as a bounded knapsack over the pairs
(R, ψ), with b_R ⊗ ψ precomputed, and the trivial R takes the remainder. The orbit dimension is
d = dim so(V)^A5 − dim z(𝔤)^A5, where the stabiliser algebra is the A5-fixed part of the normaliser, which is
z(𝔤)^A5 because derivations of 𝔤 are inner and 𝔤^A5 = (σ⊕5)^A5 = 0; z(𝔤) is ⊕ so(c_R) (real type) or u(c_R) (complex
type). Every row of Theorem 2 re-derives, and the codes-64 histogram equals the author's entry by entry.

**C. Theorem 3, structurally.** Existence: as A5-modules su(3) ≅ 3⊕5 ≅ U (the σ⊕5 summand); the invariant form
−tr u² restricted to each irreducible summand is a multiple of U's inner product, so an A5-isomorphism scaled per
summand is an isometry and transports ad into so(U). Uniqueness: d = 0 gives a finite C-orbit; C acts on U through ±1
on the 3 and on the 5 (both multiplicity one) and trivially on 𝔤 off U; −1 on the 5 is the Cartan involution of su(3)
for k = so(3), an automorphism, so the orbit is one point. The scale: Φ = [ι₃, λι₅] intertwines ad with an antisymmetric
action iff Φ is a conformal isometry from 2|a|² + |S|²_F; with exact second-moment (isotropic) and fourth-moment sums,
t = (5 − √5)/8 on the vertices and 35/24 − 5√5/8 on the face centroids, as stated.

**D. Theorem 4.** so(20)^A5 is computed as an exact nullspace (python-flint, two generators): dimension 1. Its generator
kills im C and squares to λ·Ph with λ < 0, so it is a complex structure on the hidden 8 up to scale; by the established
P4.3 result it is ℝW. The perfectness argument for the centre is right.

**E. Theorem 5.** The centraliser of 𝔤₃′ in so(20) is so(1⊕3⊕hidden 8) (𝔤₃′ acts on 3′⊕5 by an irreducible real-type
module with commutant ℝ, which has no antisymmetric part); commuting with W cuts it to so(1⊕3) ⊕ u(4), dim 6 + 16 = 22,
character 2·3 + (1+3+3′+4+5). The type-3 part lies in three commuting su(2) ideals: su(2)_L and su(2)_R of so(4), and the
3-ideal of Λ²4 = 3 ⊕ 3′ inside u(4) (Sym²4 = 1+4+5 has no 3). An A5-equivariant Lie map (ℝ³, ×) → 𝔷 is a triple of maps
into these ideals, each zero or the unique equivariant isomorphism (an equivariant automorphism of so(3) is conjugation
by a rotation commuting with A5, hence the identity). So there are 2³ − 1 = 7 nonzero ones, with distinct images. This
agrees with the author's κ > 0, μ ≠ 0 count, without needing the constants.

## Hunt (after reading the proof)

- Fitted or measured inputs: none. Synthetic stand-ins: none (the carriers are the native permutation actions, and W is
  the Q101 operator; the review used no matrix beyond those).
- Tolerances: none. Both certificates are exact.
- Unexecuted claims: End(4)'s uniqueness is by proof only, and the mirror count by Galois symmetry. Both are stated as
  such in the Scope, and both re-derive here (B covers End(4) and both σ).
- Scope: careful. The result does not claim that a native operator set generates 𝔤_σ, nor that any of the 7 is selected.

## Nits (no statement change)

1. **Stale ledger row.** The prior-work ledger lists `s4.face_hodge_complex_structure` as "review pending". It has been
   established since 2026-12-06 08:20 (STATE.md).
2. **"d = 0 makes the orbit one point" needs the component argument.** d = 0 alone gives a finite orbit, since C is
   disconnected (±1 on each isotypic summand). The author's D𝔤D = 𝔤 check is exactly what closes it; say so in
   Theorem 1(d)/3 rather than only in the check list.
3. **Cite the standard facts.** H²(A5; ℤ₃) = 0, Out(su(3)) = ℤ₂ and the 3′⊕5 adjoint branching along A5 ⊂ SO(3) ⊂ SU(3)
   are classical (scout note `literature/a5_in_su3.md`). The novelty here is the census on native carriers, which the
   Statement should say.
4. **Theorem 5 has a constant-free proof** (E above). Recording it would make the count 7 independent of κ and μ.

## Not covered

The explicit closure checks of 𝔤₃ (dim 8, [𝔤, 𝔤] = 𝔤) and the bracket constants κ = 1400 + 600√5, μ = 2 − (2/3)√5 were
not recomputed. Items C and E make the stated conclusions independent of them.

## Review state

Set to `agreed` in `RESULT.md`.
