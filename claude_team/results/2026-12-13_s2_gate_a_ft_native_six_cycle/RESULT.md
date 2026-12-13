# Neither the Hopf 2I carrier nor the 24-clock supplies FT's six-cycle. Every isometry of the 600-cell (all 14400, through any of its 12 Hopf fibrations) acts on the six five-fold axes inside A5 = PSL(2,5). The charge-2 Wilson clock's only permutation symmetries are its 24 translations, and they reach the axes only through D. The odd coset PGL(2,5) \ PSL(2,5), which holds the 20 six-cycles, is exactly the outer (Galois) class of Aut(2I), and no outer automorphism is an isometry. T₀'s two order classes are exchanged by the one-digit shift and by time reversal, and orbit 1 meets both.

- Problem: P2.3, the base slot. This is RESUME HERE step 1: the FT six-cycle test (the stale 2026-12-07 09:21 claim, never
  delivered).
- Lane: s2
- Type: OBSTRUCTION. It has CLASSIFICATION parts: the induced axis actions of the Hopf carrier, of Aut(2I) and of
  the clock, the odd coset by cycle type, and T₀'s order classes under shift and reversal.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (Lead review 2026-12-13 08:30, `REVIEW.md`, check `lead.review_s2_ft_native_six_cycle`: Th 1(a)–(d), 2(a)–(d), 3(a)–(c) agreed; 2(e), 3(d), 4 not re-derived; 1 nit, no statement change)
- Executed: sandbox 2026-12-13, `certificate.py`, exit 0, 48 checks in 1.2 s. This is the corrected version (see
  Correction below); the first push ran 45 checks.
  - Exact throughout: icosians as integer pairs over ℤ[φ]/2, index tables, and numpy for integer index gathers only.
    No floating-point number enters any check.
  - `--negative-control` smuggles one outer automorphism into the isometry list and exits 1.
  - Locally, `team_ci.py run --only s2.gate_a_ft_native_six_cycle` passes and `infra.team_structure` passes.
  - Team CI: the first push passed in run 49082755279 (1.72 s); for this version, see the follow-up commit's run.
- Check: `s2.gate_a_ft_native_six_cycle`

## Setting and notation

- **Axes.** The six five-fold axes are the six C10 subgroups of the binary icosahedral group 2I. 2I has 120 icosians:
  ±1, ±i, ±j, ±k; (±1 ± i ± j ± k)/2; and the even permutations of (0, ±1, ±φ⁻¹, ±φ)/2.
- **A** = Inn(2I) acting on the axes by conjugation. This is the icosahedral rotation group on the six axes. It is
  S6-conjugate to the engine's `a5_axis_actions` (executed; 120 conjugating bijections = |N|).
- **T** is the frame total: the five Klein four-subgroups of A (the five octahedral frames), each read as the syntheme
  of its fixed pairs.
- **N** = Stab_S6(T) = N_S6(A) ≅ PGL(2,5), of order 120.
- ρ: j ↦ j + 1 is the digit rotation. π: digits → axes is the order of a dictionary D (π(j) = D[j] // 2).
- **FT** (`s2.gate_a_frame_rule` Theorem 5): πρπ⁻¹ ∈ N, equivalently π⁻¹T = T₀, the unique ρ-invariant total on the
  digits.
- **"X supplies FT's six-cycle"** means: a native object X fixes, without reference to D, a permutation g_X of the six
  axes that is a six-cycle in N. FT could then be read as "D intertwines ρ with g_X".

## Statement

**Theorem 1 (the Hopf 2I carrier; exact over ℤ[φ]/2).**
- (a) The maps q ↦ aqb and q ↦ a q̄ b (a, b ∈ 2I) are 14400 distinct permutations of the 120 vertices. All of them
  preserve the 720 edges (Re p q̄ = φ/2). The stabiliser of the vertex 1 has order 120. This is the symmetry group
  W(H4) of the 600-cell.
- (b) The 72 great decagons are the left cosets of the six C10. They are also exactly the right cosets. They form 6 left
  and 6 right Hopf fibrations, each labelled by its axis. Each decagon lies in exactly one left and one right fibration.
- (c) Every one of the 14400 isometries maps each fibration onto a fibration. The axis permutations they induce
  through the fibration labels are **exactly A** (60 elements). No isometry induces an odd permutation of the axes, so
  none induces a six-cycle.
- (d) Fix one fibration, the left fibration of C10₀ (the Q55-type carrier: 12 fibres over the base icosahedron, two
  antipodal fibres over each axis). Its stabiliser has 1200 isometries. They are exactly the maps q ↦ aqb with
  a ∈ 2I and b ∈ N(C10₀) (|N(C10₀)| = 20), so no orientation-reversing map is among them. It acts on the six base
  axes **exactly by A**.

**Theorem 2 (the outer class).**
- (a) |Aut(2I)| = 120. Aut(2I) acts faithfully on the six axes with image **exactly N**. The 60 inner automorphisms
  give A. The 60 outer automorphisms give the odd coset N ∖ A:
  - 10 of type 2³ (fixed-point-free involutions);
  - **20 six-cycles**;
  - 30 of type 4·1².
- (b) Every inner automorphism is one of the 14400 isometries. **No outer automorphism is.** The direct edge test,
  executed, shows that each of the 60 sends some edge to a non-edge.
- (c) The 20 six-cycles form a single A-conjugacy class.
- (d) Every six-cycle factors as c = c³ · c⁴, an odd involution of type 2³ times a commuting order-3 element of A.
  Each of the 10 odd involutions τ commutes with exactly two order-3 elements g of A, and τg is then a six-cycle and
  its inverse. The 10 involutions give the 10 pairs {c, c⁻¹}. **So an odd involution fixes FT's six-cycle up to
  orientation.**
- (e) The Galois conjugation φ ↦ 1 − φ, applied coordinatewise:
  - It does not preserve 2I. It fixes the 24 Hurwitz units and moves the other 96 off 2I.
  - Composed with a signed coordinate permutation, it preserves 2I as a set for 192 of the 384 choices. Exactly 24
    of those 192 are multiplicative: 12 automorphisms and 12 anti-automorphisms. Each of the 24 is an outer
    automorphism, after composing an anti-automorphism with inversion.
  - On the axes the 24 give 12 distinct permutations: 6 of type 2³ and 6 of type 4·1². **None is a six-cycle**, and
    the frame does not single out one involution (6 of the 10).

**Theorem 3 (the 24-clock).**
- (a) For the native charge-2 Wilson clock, L = 2 − λS − λ̄S⁻¹ on ℤ₂₄ with λ = e^{iqθ}, q = 2 and θ = 2π/φ²: since
  qθ/π = 2q/φ² = 8 − 4φ is irrational, λ is not real.
- (b) The graph automorphisms of L's support (the 24-cycle) are the 48 elements of D24. **Exactly the 24 translations
  commute with L.** The 24 reflections send λ to λ̄, so they are antiunitary symmetries only.
- (c) On the six digit positions (tick mod 6), the translations act as ⟨ρ⟩, cyclic of order 6.
- (d) The clock acts on the clock factor only. Its six-cycle reaches the axes only as πρπ⁻¹ through D, and
  **πρπ⁻¹ ∈ N exactly on the 120 orders with π⁻¹T = T₀**. Each of the 20 six-cycles arises from 6 orders, one per
  starting axis. So the clock restates FT; it does not supply it.

**Theorem 4 (T₀'s two order classes).**
- (a) The 120 T₀ orders form 2 A-orbits of 60.
- (b) **The one-digit shift π ↦ π∘ρ exchanges them**, and π ↦ π∘ρ² preserves each.
- (c) **Time reversal π ↦ π∘(j ↦ 5 − j) exchanges them.**
- (d) Q65's D₀ = (0,2,4,6,10,9) has a T₀ order. **Orbit 1, the 8 classes of D₀'s Q24 orbit (engine
  `q24_orbit_classes`), meets both T₀ order classes, 4 + 4.** R (reversal) is the Q24 element that moves it across.

**Corollary (OBSTRUCTION).**
- Under their native symmetries, neither object supplies an element of PGL(2,5) ∖ PSL(2,5) on the six axes, so neither
  supplies FT's six-cycle:
  - the Hopf 2I carrier, under the full isometry group of the 600-cell, through any of its 12 Hopf fibrations, and on
    the base of one fixed fibration;
  - the 24-clock, under its permutation symmetries.
- The odd coset is reached only by the outer (Galois) automorphisms of 2I, and none of them is an isometry. In the
  standard icosian frame they are involutions (type 2³) or of type 4·1², never six-cycles.
- So FT remains a postulate. Theorem 2(d) states the smallest extra datum that would derive it: **one native odd
  involution τ of type 2³** (a canonical outer automorphism). With it, FT reads "ρ³ is carried to τ", and the six-cycle
  is then fixed up to orientation.
- Theorem 4 adds that choosing between T₀'s two order classes is not needed for orbit 1, which meets both. That
  choice is the parity of the digit origin, and time reversal flips it.

## Proof

**Part 1** builds 2I from the explicit list, checks closure under the exact Hamilton product over ℤ[φ]/2 and the element
orders (1, 1, 20, 30, 24, 20, 24 for orders 1, 2, 3, 4, 5, 6, 10), and finds the six C10 subgroups. It then computes A by
conjugation, the five V4 and their synthemes, and N both ways: as Stab_S6(T) and as N_S6(A). The two agree, with order
120 and 20 six-cycles, none in A. It recomputes T₀ on the digits as the unique ρ-invariant pulled-back total; this matches
the `s2.gate_a_frame_rule` table. Finally it conjugates A onto the engine's A5.

**Theorem 1** is Part 2.
- (a) The 28800 parameter triples give 14400 distinct index permutations. The edge test runs on all of them at once.
- (b) Cosets are computed directly.
- (c) Each decagon's image is identified by the decagon through the images of two consecutive points. Two distinct
  non-antipodal points lie on one great circle, so the decagon is determined. A family's image is then read off from
  its 12 image decagons: all in one left family or all in one right family. Every one of the 14400 isometries is
  checked this way.
- (d) The stabiliser is filtered from the 14400 by fibre-label constancy. The base-axis map is fibre gC10₀ ↦
  gC10₀g⁻¹, which is 2 : 1.
- Why: left multiplication by a conjugates right cosets and fixes the left family; right multiplication by b conjugates
  left cosets by b⁻¹; conjugation q ↦ q̄ swaps left and right. Every induced axis map is a conjugation, so it lies in A.

**Theorem 2** is Part 3.
- Aut(2I) is found by brute force. 2I = ⟨s, t⟩ with s of order 4 and t of order 6. Every image pair of the same orders
  is extended along a BFS word tree. Each extension is checked as a bijective homomorphism on all 240 Cayley edges.
- Isometry membership is tested against the 14400 permutations of Part 2, and the edge test runs directly on all 60
  outer automorphisms.
- (d) is a direct check on all 20 six-cycles and all 10 odd involutions. Group-theoretically, PGL(2,5) ≅ S5 acting on
  6 points sends a transposition to a type-2³ involution and a (3,2)-element to a six-cycle. A (3,2)-element is a
  transposition times a commuting 3-cycle, and C_A5((45)) contains exactly one C3.
- (e) runs all 384 signed coordinate permutations after the coordinatewise Galois map. It counts the set-preserving
  ones, then tests each of those for multiplicativity and anti-multiplicativity on all 14400 products.

**Theorem 3** is Part 4.
- λ ∉ ℝ, and L's off-diagonal arcs carry the labels λ and λ̄. So a permutation commutes with L iff it preserves the
  directed 24-cycle. A cycle-graph automorphism is fixed by the images of 0 and 1, so the 48 candidates are all of them.
- The digit map is tick mod 6. The count of orders with πρπ⁻¹ ∈ N runs over all 720 orders and is compared, as a
  set, with {π : π⁻¹T = T₀}.

**Theorem 4** is Part 5: A-orbits on the 120 T₀ orders, then the shift and reversal maps. Orbit 1 is taken from the
engine's `q24_orbit_classes(D₀)`, and its classes are carried into the 2I labels by the conjugating bijection of Part 1.

## Scope (the hypotheses this holds under)

- **"Native symmetry of the Hopf carrier"** means an isometry of the 600-cell: the group {q ↦ aqb, a q̄ b}, executed as
  14400 edge-preserving permutations. The certificate does not prove that the graph has no further automorphisms; the
  isometry group of the 600-cell is classically W(H4), of order 14400. The axis action is taken through the 12 Hopf
  fibrations, and for one fixed fibration through its base.
  - Operators on the carrier that are not vertex permutations are not covered. Examples are Q55's charge-resolved
    T = (T₂, T₋₂, T₄, T₋₄), complex phases on fibres, and Galois-twisted operators. For example, an operator commuting
    with the carrier's Hopf Wilson kinetic but acting on the six axes by an outer automorphism would escape this
    statement. Part 3 shows that such an operator cannot be an isometry.
- **"Native symmetry of the 24-clock"** means a permutation of ℤ₂₄ that commutes with the charge-2 Wilson Laplacian
  (the engine's `native_clock_spectrum` operator, q = 2, θ = 2π/φ²). Antiunitary symmetries add the reflections. On
  the digits these give the dihedral group ⟨ρ, j ↦ −j⟩, and still no action on the axes.
  - The σ₁ history clock (the engine's `clock.py`) acts on digit positions by ρ, as a lift. It is covered by the same
    remark, since it acts on histories, not on axes. It is not separately executed here.
  - The joint history ⊗ 24-clock pieces of Q73 are not treated as a symmetry source. They act on histories and break
    Q24 symmetries; they do not act on the axes.
- Theorem 2(e) uses the standard icosian coordinates. "Standard" is a frame choice, so the six type-2³ involutions it
  yields are frame-dependent, and none of them is singled out.
- Theorem 4(d) uses the engine's Q24 (I = flip every sign, R = reverse D, S = flip the odd-position signs) and Q65's
  representative D₀. Only R changes the order.
- **FT remains a postulate.** Nothing here derives a native odd involution or a native six-cycle.

## Prior-work ledger

Searched `docs/RESEARCH_STATE.md`, `research_archive/**`, `RESEARCH_LOG.md` (via the archive) and `claude_team/**` for:
six-cycle, PGL(2,5), outer automorphism, Aut(2I), Galois conjugate, 24-clock, Hopf fibration, 600-cell isometry, W(H4).

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-07_s2_gate_a_frame_rule/` (Theorem 5) | FT ⟺ T_D = T₀ ⟺ the order is read off one of the 20 six-cycles of N_S6(A5); T₀'s two order classes left open | team, review pending | its group facts re-derived here from 2I (Part 1); its certificate not re-run |
| `research_archive/2026-11-12_hopf_time_and_axis_order/` §3 | the 20 six-cycles select 2 of 12 order classes; mod-5 URT map x ↦ 2x + 4 (type 4·1², in the odd coset) | WIP, never on CI | §3 already executed in frame_rule; not re-run |
| `research_archive/2026-11-12_q62_lift_carrier/` | σ₀, σ₁ are the only signed-bit-permutation lifts; signed A5 × ⟨I⟩ has no axis six-cycle | archive | not re-run; consistent with Theorem 1 (isometries give A only) |
| `research_archive/2026-11-12_q55_hopf_wilson/` | the 2I Hopf carrier: four-channel isometric T: im P_h → ℂ⁴⁸ | archive THEOREM | not re-run; its vertex geometry is rebuilt here from the icosian list |
| `research_archive/2026-11-13_q73_joint_clock_bridge/` | the joint history ⊗ 24-clock pieces; golden offset breaks R and S on orbit 1 | archive THEOREM | not re-run; scope note above |
| `research_archive/2026-11-24_h64_clock_markov_obstruction/`, `cathedral_engine/clock.py` | the charge-two 24-clock: Wilson Laplacian on ℤ₂₄, link phase 2π/φ² | archive / engine | the operator's permutation commutant computed here (Part 4) |
| `claude_team/results/2026-12-06_s2_gate_a_dark_line_types/` | the Galois-conjugate (great-icosahedron) embedding names the 3′ line; nativeness not claimed | team, review pending | not re-run; Theorem 2 is its group-level counterpart |

No archived or team record computes the action of the 600-cell isometries or of Aut(2I) on the six axes, or the shift
and reversal action on T₀'s two order classes.

## Correction (2026-12-13, same session, follow-up commit)

The first push said the Galois map composed with a signed coordinate permutation "preserves 2I for exactly 24 of the
384 choices". That was wrong. 192 choices preserve 2I as a set; 24 of them are multiplicative (12 automorphisms,
12 anti-automorphisms), and those 24 are the ones the theorem uses. The certificate now executes the 192/24 split.
It also now executes two statements the first push asserted without a direct check: the edge test for the 60 outer
automorphisms, and the q ↦ aqb, b ∈ N(C10₀) form of the 1200-element stabiliser. No conclusion changes.

## What stays open

- **A native odd involution.** By Theorem 2(d), FT is derived by any canonical outer automorphism τ of type 2³ on
  the axes, read as ρ³. The candidates are a Galois-twisted operator that some native construction actually uses, and
  the great-icosahedron embedding of `s2.gate_a_dark_line_types`. Both need a frame-free reason. Part 3 shows the
  standard frame yields six such involutions, not one.
- **Non-permutation symmetries of the carrier.** Q55's charge-resolved T and its phases are not covered. The next
  finite check is whether the commutant of Q55's 48-dim Hopf Wilson kinetic contains an operator acting on the six axes
  by an outer automorphism.
- **The orientation.** Even with τ, the six-cycle is fixed only up to c ↔ c⁻¹. By Theorem 4(c), time reversal swaps
  T₀'s two classes, and orbit 1 already meets both. So no choice between them is needed for the bridge orbit.
- The signs (FT fixes none) remain as in `s2.gate_a_frame_rule`.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
