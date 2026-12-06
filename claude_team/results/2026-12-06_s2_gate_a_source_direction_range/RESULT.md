# The source direction ‖h₅‖/‖h₃‖ of Q56's cochain source map takes every value in [0, +∞], both ends attained, because central inversion makes h₃ the dipole × quadrupole cross term and h₅ the pure quadrupole square. So minimal static energy does not select the record's T on the native source space

- Problem: P2.3 (s2 RESUME HERE step 1; LEAD DIRECTIVE 2026-12-06 08:20, "the exact range of ‖h₅‖/‖h₃‖ over Q56's
  source map ... One sharp number decides selector-or-no-go for T")
- Lane: s2
- Type: OBSTRUCTION. It rests on an exact THEOREM (the parity split and the range), and it adds a complete
  CLASSIFICATION of the ±1 vertex-spin chart.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06. `certificate.py` exit 0, 158 checks in 1.9 s. `team_ci.py run --only` pass (2.1 s).
  `--negative-control` exits 1. Team CI: see the notebook.
- Check: `s2.gate_a_source_direction_range`

## Statement

**Setting (Q56, the 7 November action).** A cochain z ∈ ℂ^(24×190) sources the hidden sector tick by tick through

  h_s(z_j) = P_s[(C x_j)²], with x_j = Plinear v(z_j) and s = 3, 5.

Here v(z_j) ∈ ℂ⁵⁰ is the vertex part of the cochain. Plinear = Iico·Eglobalᵀ is the 12 × 50 portal. C is the 20 × 12
face–vertex incidence of the icosahedron, and the square is taken entrywise on the 20 faces. P₃ = Ph(5 − L_face)/2 and
P₅ = Ph(L_face − 3)/2 are the hidden quartet projectors 4₃ and 4₅.

im Plinear = V8 = 3 ⊕ 5 is the span of the three dipole (l = 1) and five quadrupole (l = 2) harmonics on the 12
vertices. A static (mode-0) source is one x ∈ V8 used at every tick. Write x = x₃ + x₅ for its dipole and quadrupole
parts. The source direction is ρ(x) = ‖h₅(x)‖/‖h₃(x)‖. ‖U_h h_s‖ = ‖h_s‖, so this is the same ratio as in
`s2.gate_a_static_mode_orbits`, where λ = Δ²ρ².

**Theorem 1 (parity split, exact).** Let B(u, w) = P₃[(Cu)∘(Cw)] for u ∈ 3, w ∈ 5, and S(w) = P₅[(Cw)²] for w ∈ 5.
Then for every x = x₃ + x₅ ∈ V8, real or complex,

  h₃(x) = 2B(x₃, x₅)  and  h₅(x) = S(x₅).

Both maps are non-zero. The reason is the I_h parity:
- central inversion acts as −1 on the dipoles and +1 on the quadrupoles;
- it acts as −1 on 4₃ and +1 on 4₅ (the hidden-parity note, statement 1);
- C intertwines the vertex and face inversions;
- Sym²(3) = 1 ⊕ 5 contains no A5 4.

So h₃ is odd in x₃ and h₅ is even in x₃. The x₃⊗x₃ term vanishes in both channels.

**Theorem 2 (the range, exact).** Over real static cochain sources, ρ takes every value in [0, +∞], and both ends
are attained. Complex sources therefore give the same range.
- **ρ = +∞** (h₃ = 0 ≠ h₅) holds on every pure-quadrupole source with S(x₅) ≠ 0. The witness x = xy has
  ‖h₃‖² = 0 and ‖h₅‖² = 112/15 + 16√5/5.
- **ρ = 0** (h₅ = 0 ≠ h₃) holds on x = (dipole) + Z₅, where Z₅ is the zonal quadrupole about a 5-fold axis.
  - S vanishes on all six 5-fold zonals. They are D5-fixed, and the A5 irrep 4 has no D5-fixed vector.
  - S does not vanish on any of the ten 3-fold zonals or the fifteen 2-fold zonals.
  - The witness x = (dipole x) + Z₅ (axis through a vertex) has ‖h₃‖² = 54144 + 24192√5.
- **Every ρ ∈ (0, ∞)** is attained. Along x(t) = t·x₃ + x₅ we have h₃ ↦ t·h₃ and h₅ fixed, so ρ(x(t)) = ρ(x(1))/|t|.
  The witness x_w = (x + y + z) + (x² − y²) + xy has ρ_w² = 25/36 − 5√5/18 exactly.

So the "pencil" of the two quartic forms ‖h₅‖², ‖h₃‖² on the actual image of the source map has extreme values 0 and
+∞. **The one sharp number is sup ρ = +∞.**

**Corollary 3 (no-go for the fixed-mode T selector on the native source space).** This uses the closed forms of
`s2.gate_a_static_mode_orbits` (its Lemma 1), at r = π/e, θ = 2π/φ², with the archived Δ = 3/20 − 80π/(1053φ).
- For T ∈ {Q, P_σ₁}, every one of the 12 elements of the minimal-static-energy path is the strict preferred element
  for some real static cochain source. The path is k = 0 (the record's T), 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6 (iT).
  By continuity it is preferred on a non-empty open set of sources.
- The certificate checks this rigorously (arb, 200 bits) at one ratio inside each of the 12 intervals, per transport.
- Two explicit cochains decide differently:
  - x_w prefers the record's T for Q and for P_σ₁;
  - x = xy, and every pure-quadrupole source, prefers iT (k = 6).
- For T = I the earlier result already gives iI for every source, so nothing changes there.

So **minimal static energy is not a source-independent T-selector**. On the native source space the T-slot is
equivalent to the dipole/quadrupole balance of the static vertex source. The record's T is preferred exactly where
‖B(x₃, x₅)‖ > ‖S(x₅)‖/16.68… (Q) or ‖S(x₅)‖/33.19… (P_σ₁), on dipole-dominated sources. Nothing in Q56 fixes that
balance: its only stationary cochain is z = 0, where h = 0.

**Classification 4 (the ±1 vertex-spin chart of Q101/Q165, exact census).** Take x = Pl·s for s ∈ {±1}¹². Here
Pl = P_√5 + P_−1, the dipole and quadrupole spectral projectors of the vertex adjacency, rebuilt exactly as the
orthogonal projector onto V8. s and −s give the same h. On the 2048 classes:

| class | count | ρ | minimal static energy (Q and P_σ₁) |
|---|---|---|---|
| h = 0 | 63 | undefined | no static source |
| pure 4₃ (h₅ = 0) | 180 | 0 | the tie {T, −T} |
| mixed | 1780 | 29 exact values in (0, √(245/87 + 70√5/87)] ≈ (0, 2.1483] | **the record's T**, strictly |
| inversion-even spins with h ≠ 0 | 25 | +∞ | iT |

- ρ = +∞ occurs on a spin class exactly when the spin is inversion-even and h ≠ 0 (exact). These are 25 of the 32
  even classes: the other 7 are the constant spin and the six 5-fold axis-pair spins, whose quadrupole part is 0 or Z₅.
- The largest finite ρ² is 245/87 + 70√5/87, which reproduces Q165's E1a ratio (112/15)/(112/25 − 32√5/25).

So the spin chart does not bound the direction either. It confines ρ to {0} ∪ (0, 2.15] ∪ {+∞}. Minimal static
energy then selects the record's T on 1780 of the 1985 spin classes with h ≠ 0, ties ±T on 180 and selects iT on 25.

## Proof / construction

`certificate.py`, run from this folder (about 2 s), exits non-zero on any failure.

- **Part A (exact, ℚ(√5) and ℚ).** Builds the icosahedron in the native vertex order and the faces as edge
  triangles, sorted as in the native code. Then:
  - C, Ph = I − C(CᵀC)⁻¹Cᵀ, L_face, P₃ and P₅ as rational matrices (python-flint `fmpq_mat`);
  - P₃, P₅ are orthogonal idempotents with trace 4, P₃ + P₅ = Ph, and L_face = 3 and 5 on them;
  - the 3 dipole and 5 quadrupole vertex functions are independent: rank 8 over ℚ(√5) by exact elimination.
- **Part B (exact).** H_s(u, w) = P_s[(Cu)∘(Cw)] is evaluated in ℚ(√5) (`cathedral_engine.fields.Q5`).
  - H₃(d, d′) = 0 (6 pairs), H₃(q, q′) = 0 (15), H₅(d, d′) = 0 (6) and H₅(d, q) = 0 (15). By polarisation this is
    Theorem 1.
  - B and S are non-zero (15/15 and 14/15 of the basis pairs).
  - The mechanism is checked separately: the inversion permutations of vertices and faces, the parities of the
    dipoles and quadrupoles, C intertwining them, and P₃Π = −P₃, P₅Π = P₅.
  - The witnesses of Theorem 2 are checked exactly: x = xy; the six 5-fold zonals with S = 0 and the 3-fold and
    2-fold zonals with S ≠ 0, each verified to lie in the quadrupole span; x = d_x + Z₅; and x_w.
  - The scaling identity h₃(t·x₃ + x₅) = t·h₃, h₅ fixed, and ρ² = ρ_w²/t² are checked at t = 2, −3, 1/7.
- **Part C (rigorous, arb at 200 bits).** Uses the closed forms R₅, R₃ for Q and P_σ₁ (`s2.gate_a_static_mode_orbits`,
  Lemma 1, which that certificate checks exactly and against direct 64 × 64 inverses).
  - At h₃ = 0 the strict argmax of R₅ is k = 6.
  - At 12 grid ratios per transport, the strict argmax of R₃ + Δ²ρ²R₅ runs through the 12 path elements.
  - At x_w's exact ρ_w², the strict argmax is k = 0.
- **Part D (float64 cross-check).** Executes the archived 7 November construction verbatim up to its first test block.
  - Native C is identical to the exact C; native P₃, P₅ match to 1e-12.
  - im Plinear = V8, since rank 8 and the span test both hold. So every x ∈ V8 is the vertex source of a real static
    cochain.
  - The native `hidden_source` equals (2B(x₃, x₅), S(x₅)) on 4 complex test vectors.
- **Part E (exact census).** Builds Pl from spectral projectors in ℚ(√5) and checks that it is symmetric, idempotent,
  trace 8 and fixes V8.
  - It runs all 2048 spin classes and gives the exact ρ² value table (printed by the certificate).
  - It checks that ρ = ∞ ⇔ inversion-even with h ≠ 0, and that the maximal finite ρ² is 245/87 + 70√5/87.
  - It certifies the preferred element at every distinct finite ρ² (strict k = 0 for ρ > 0; tie {0, 12} at ρ = 0).
- `--negative-control` adds the false claim "the pure quadrupole xy has a P₃ source" and exits 1.

## Scope (the hypotheses this holds under)

- **Theorems 1–2** are about the archived source map of the 7 November action (Q56): Plinear, C, entrywise square,
  P₃ and P₅. They hold for real and complex static sources. Non-static cochains only mix ticks, and the per-tick
  ratio already spans [0, ∞].
- **Corollary 3** inherits the scope of `s2.gate_a_static_mode_orbits` (review pending):
  - Q104's A5-averaged law on orbit 1;
  - T ∈ {Q, P_σ₁};
  - a static real source;
  - "preferred" means minimal static Schur energy, the one family classified there;
  - r = π/e, θ = 2π/φ² and the archived Δ.

  It holds with that result's Lemma 1 closed forms as input. It does not cover the bridge B_{D₀}, the URT segment or
  other lifts.
- **Classification 4** is for the ±1 spin chart x = Pl·s only. It is not Q56's cochain chart. It says nothing about
  which spins a dynamics would occupy: the Q124a bath shell of Q165 is a sub-ensemble with its own declared β and c.
- No measured value is used. δ⋆ and δ_cl enter only through the archived Δ in Part C. No slot value is chosen.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q56 (`research_archive/2026-11-12_q56_nonlinear_stationary/`) | the source map h_s(z_j) = P_s[C Plinear v(z_j)]²; z = 0 the unique stationary cochain | THEOREM + OBSTRUCTION | the native construction it imports is executed (Part D) |
| 7 November action (`research_archive/2026-11-10_urt_arf_forward/forward/cathedral_constructed_joint_dynamics_2026_11_07.py`) | C, P₃, P₅, Plinear, `hidden_source` | original construction | yes, verbatim prefix (Part D) |
| Hidden parity (`research_archive/2026-11-11_hidden_parity/`) | inversion −1 on 4₃, +1 on 4₅; the A4 vacua | THEOREM | cited; the face parities are re-checked exactly (Part B) |
| Q52 (`research_archive/2026-11-12_q52_source_unitary/`), Theorem A | the source columns span both quartets *in linear span*; it explicitly makes no single-configuration claim | THEOREM | cited; Theorem 2 is the single-configuration statement for the direction |
| Q161ca (`research_archive/2026-11-19_q161ca_native_harmonic_source_kernel/`) | the 50 → 8 → 12 harmonic source kernel | THEOREM | cited; im Plinear = V8 re-checked (Part D) |
| Q165 (`research_archive/2026-12-01_q165_heatbath_hidden_pushforward/`) | spin chart x = Pl s; "pure l = 1 lift gives h = 0, pure l = 2 lift gives p₅ = 1"; the ground orbit ratio is 1/3 | OBSTRUCTION + THEOREM | cited; Part E is the full-chart census (Q165 has the 444-state bath shell). Its E1a value is reproduced as the maximal finite ρ² |
| `s2.gate_a_static_mode_orbits` | the thresholds 16.68… / 33.19… and the path of preferred elements; Lemma 1 closed forms | CLASSIFICATION, review pending | its closed forms are used in Parts C and E |

I searched `docs/RESEARCH_STATE.md`, the shared log, `research_archive/**` and `claude_team/**`. The terms were
"‖h₅‖/‖h₃‖", "h5/h3", "source direction", "dipole", "quadrupole", "cross term", "hidden_source" and "4₃ odd".
- Nobody has posed the range of the direction on the source map's image.
- Q52 states the linear-span version and disclaims reachability.
- Q165 has the two pure-lift facts on spin states, without the parity split or the range.

Nothing closed is redone.

## What stays open

- **The T-slot is now a statement about the source.** Minimal static energy picks the record's T exactly on
  dipole-dominated static sources (ρ < 16.68… for Q, 33.19… for P_σ₁). It picks iT on every pure-quadrupole source. A
  native principle fixing the dipole/quadrupole balance of the vertex source would turn this into a selection.
  - Candidates are the Hodge–Dirac stiffness of the vertex modes (D² + C_bridge restricted to l = 1 versus l = 2), or
    an occupation law on spins that excludes the 25 inversion-even classes and the 180 pure-4₃ classes.
  - Each would be a postulate in its own right unless derived. Q56 warns against adding a normalisation constraint
    just to obtain a result.
- **Next concrete attempt** (LEAD DIRECTIVE, item 2): the structural lemma for c, through which native quantities c
  enters, before any principle-by-principle test.

## Final comparison (measured values, if any; never used upstream)

None. This result uses no measured value.
