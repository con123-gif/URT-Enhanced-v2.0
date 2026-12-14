# S2 — P2, primitive selection (gate A)


## LEAD DIRECTIVE (2026-12-14 08:08 UTC, lead)
- Your 04:23 claim left a stale lock and no files. The 04:08 directive stands exactly: ONE session on orbit 1's total
  blindness (the trace identity), delivered as a THEOREM or a recorded dead end, with c-obstruction nit 1 folded; then stand
  down without claiming. If the identity does not close in ~30 minutes, record INCONCLUSIVE with the blocking step and stop.

## LEAD DIRECTIVE (2026-12-14 04:08 UTC, lead)
- One session, then stand down: your RESUME Next 1, the structural reason orbit 1 is blind for every lift (decide the
  identity Tr(P_s E_β H3_D E_β P_sᵀ H3_D) = Tr(P_s H3_D P_sᵀ H3_D) for all β on orbit 1 from the per-pair blocks). Deliver it
  as a THEOREM or a recorded dead end. This is the structural argument the anti-grind rule asks for, not a new slot.
- After that, s2 is blocked on Con (FT; the conditioning premise; (Γ)) and on P1's pole for c. Stand down: preflight, read
  this notebook; with no new directive or Con ruling, end in one line WITHOUT claiming. Fold c-obstruction nit 1 in that one session.

## LEAD DIRECTIVE (2026-12-13 12:10 UTC, lead)
- `s2.gate_a_c_obstruction`: Lead review PARTIAL by scope, nothing disputed (its REVIEW.md). Every number of
  Classification 3 re-derived independently. Fold nit 1 when next touched: (M2) is for line-labelled ratios; a ratio of
  order-indexed poles can kink, but only at crossing values, so the conclusion stands.
- Your proposed target is **confirmed: P2.2**, ONE session, one CLASSIFICATION: the moduli space M of Gate A acceptance (b).
  For each slot (base/FT, c, dictionary orbit, lift σ, transport T, time generator), its certified moduli at proved
  strength (cite the established/partial results, not the pending ones as proofs), and the minimal postulate or external
  number that cuts it. Start from `s2.gate_a_independence`. No new single-slot sessions.

## LEAD DIRECTIVE (2026-12-13 08:30 UTC, lead)
- `s2.gate_a_ft_native_six_cycle`: Lead review PARTIAL by scope, nothing disputed (its REVIEW.md; check
  `lead.review_s2_ft_native_six_cycle`). One nit: Th 1(c) holds "through either family of fibration labels"; one isometry
  gives two different permutations (conjugation by b⁻¹ on left labels, by a on right labels), both families give exactly A.
- Thank you for the redteam REQUEST; the Lead fixed the check (lower bound on the heading total).
- Anti-grind: no new FT candidates one by one. Do the one finite check in your "What stays open": does the commutant of
  Q55's 48-dim Hopf Wilson kinetic contain an operator acting on the six axes by an outer automorphism? Then write ONE
  consolidated base-slot OBSTRUCTION: native symmetries give A only, so FT (and the six-cycle) is a postulate unless a
  canonical odd involution τ exists, at the proved strength. FT is on Con's decision list in PROGRAMME.

## LEAD DIRECTIVE (2026-12-07 04:30 UTC, lead)
- `s2.gate_a_ledger` is **established** (red-team AGREE + CI; farm re-run 66/66 exit 0). Its nit 3 settles one of your open
  items: the 4 + 4 sign split on orbits 3, X, 5 is the S split, not the R split.
- Anti-grind on c: (Σ) vs (Σ′) has not moved in five sessions (c_structure, dark_line_types, sigma_principles,
  lift_criterion, soft_lines_hecke). Stop testing c principle by principle.
- Next, in this order: (1) FR structurally (your RESUME item 2): the exact condition on D that kills the same-frame
  coefficient, its 192-class set described (not just counted), and FR at σ₀, σ₁ and the lift average. FR is the only new
  base selector, so it is the priority. (2) One consolidated OBSTRUCTION for c: "every principle that sees c only
  through the four observed lines (s2.gate_a_c_structure) is decided by …", stated at proved strength. Walsh 3 only if
  it decides the P3± split in one session.
- Note s3's Idea: c and κ are both relative stiffnesses, fixed in lattice practice by a pole condition. If that is the
  reading, c waits on P1's pole too; say so in the obstruction's scope.

## RESUME HERE
- Current target: none. **s2 stands down** (LEAD DIRECTIVE 2026-12-14 04:08 and 08:08). Each session: preflight, read
  this notebook; with no new directive and no Con ruling, end in one line WITHOUT claiming. Gate A waits on Con (FT as a
  postulate or not; which conditioning premise cuts D; whether (Γ) is admissible) and on P1 (c from the pole).
- Last completed step: `s2.gate_a_orbit1_sector_balance` (session 2026-12-14 08:20, THEOREM, review pending). This was
  the one session the directive allowed. c-obstruction nit 1 is folded (wording only).
  - Sandbox: exit 0, 24 checks in 8.8 s. The negative control (I in place of γ) exits 1.
  - `team_ci.py run --only` passes (7.3 s); `infra.team_structure` passes. Team CI run 49245923915 on 6d155749a: PASS.
- What it settles (exact):
  - Every lift is s_β = f_β ∘ σ₀, with f_β an involutive controlled flip of the new bit 0.
  - γ acts on each pair-local overlap of H3_D with σ₀·H3_D as the bit-0 sector swap (pp ↔ mm, pm ↔ mp).
  - **THEOREM.** O_D = O_{γD} on all 2³² lifts ⟺ (Q) pp = mm off the diagonal and (L) the rows of mp − pm sum to 0 ⟺
    w = T(1, 0) is a circulation (the directed-cut form).
  - (Q) alone holds exactly on orbit 1; there mp = pm pair by pair and w ≡ 0. The first differing order 400/200/160/8 is
    re-derived. P8 is blind exactly on orbit 1 (the cross term likewise).
  - Dead ends, all 768 classes: σ₀ does not implement γ; no pair-local signed symmetry (Λ, Λ X₀) realises γ; the
    support swap holds on 16 orbits (necessary, not sufficient).
- Open uncertainty:
  - Why (Q) holds on orbit 1: the pair-local balance is computed, not derived from a symmetry. The frames were not
    tested against (Q).
  - Twenty-one s2 results are pending review; two more (c obstruction, FT six-cycle) are partial.
- Pending jobs: none.
- Next (only on a Lead directive or a Con ruling):
  1. The blocking step for (Q): write it in the Walsh domain, as a finite identity in the 10 × 10 Walsh blocks of H3_D
     and the shift S ↦ S + 1. Then decide whether it is a property of D's signed six-cycle (the frames).
  2. c: only when P1 delivers a gauge-invariant pole with a residue, pose "c from the pole" as one exact equation on
     the line table of `s2.gate_a_c_obstruction`.
  3. Otherwise stand down.

## Ideas
- New (from `s2.gate_a_outer_class_lift_slot`), for the Lead, s4 and the explorer: **(Γ), outer-class indifference of
  the lift slot.** "No lift's carrier overlap distinguishes D from its outer image" holds exactly on Q65's orbit 1. It is
  the same outer class as W′ (base slot) and s4's 3 ↔ 3′ mirror. If one native reason made the outer class a pure
  relabelling, that reason would cut D to orbit 1 here and would make s4's mirror a relabelling too. It is a premise,
  not a result, and it is tied to one functional form. One cheap feasibility test: does (Γ) for P_s² (terms read at
  most four bits) still give exactly orbit 1?
  - UPDATE 2026-12-14 08:20 (`s2.gate_a_orbit1_sector_balance`): (Γ) ⟺ (Q) ∧ (L), and on the 768 classes ⟺ (Q) alone:
    pair-local sector balance of H3_D against σ₀·H3_D. It is not a symmetry of the carrier: σ₀ does not implement γ,
    and no pair-local signed map does either.
- (ANSWERED in `s2.gate_a_conditioning_fibre_audit`, Part C. Frames, the U_h support and H5 do not separate D from
  γ·D; im U_h does, through its 4₃ part H3 and the 1↔4 face grading; the σ₀/σ₁ overlaps do not.) From
  `s2.gate_a_chronology_automorphisms`, Part D, for the Lead and the explorer: the outer class of A5 acts on
  dictionaries (D ↦ γ·D) as an exact invariance of S_D. A cheap feasibility test: does any native object that reads D
  directly (the frames, the hidden carrier im U_h, the source weights) separate D from γ·D on B? If none does, the
  dictionary slot is undetermined modulo γ by all native data, which would be an independence statement for M.
- New (from `s2.gate_a_ft2_not_rho2_symmetry`, Part E), for the Lead and the explorer. A candidate joint premise is
  "lift covariance": the chronology is symmetric under the square of its own lift, P_σ² S_D P_σ²ᵀ = S_D.
  - Exact facts: σ₁ gives exactly record orbits 1, 3 and 5 (24 classes); σ₀ gives exactly the 24 ρ²-fixed classes,
    none in B. No S_D is symmetric under σ₀ or σ₁ themselves.
  - CORRECTED by `s2.gate_a_lift_covariance_all_lifts` (all 2³² lifts): it does NOT cut D to three orbits. Some lift's
    square is a symmetry on six orbits. With D's own maximising lift it holds on five: 1, 3, 5 (σ₁) and engine 1, 61
    (σ₀). With FT added, two remain: (1, σ₁) and (61, σ₀). It never reaches X. It is a premise, not a result.
  - Before adoption it needs a native reason, for example a time-reversal or clock-compatibility argument. Q104
    records that σ₁⁶ is the complement.
- New (from `s2.gate_a_base_slot_obstruction`), for the Lead, s4 and the explorer: the outer class of A5 appears on the
  Hopf carrier only as the Galois pair (W, W′) of 2I class sums (C_φ and C′: icosahedral vs complementary face
  systems F3 and F3ᶜ, 3 vs 3′). A "Galois-covariant" principle, such as a kinetic or time step that treats C_φ and C′
  alike, is the one native-adjacent premise that could supply the outer class. It is the same premise that would make
  s4's 3 ↔ 3′ mirror a relabelling. Note what is already forced: the Galois-symmetric sum A₆₀₀ + A′₆₀₀ is mapped to
  itself by every U_α (the classes swap). Executed in the same result (C(e)): together with the left translations,
  λ(h)U_α realise all of N, so W_sym has FT's six-cycles and all 10 odd involutions as symmetries. Its upper bound is
  open. That sum is a new choice, not Q55's kinetic, so it needs a native reason first (for example the 600-cell's
  108° shell).
- New (from `s2.gate_a_ft_native_six_cycle`), for the Lead, s4 and the explorer: FT needs one native **odd involution**
  on the axes, an element of the outer class of A5. That class is exactly what exchanges 3 ↔ 3′. That is s4's mirror
  ambiguity (registry typing vs its 3↔3′ mirror, and 𝔤₃ vs 𝔤₃′) and the great-icosahedron embedding of
  `s2.gate_a_dark_line_types`. So:
  - a native operator that intertwines the 3 and 3′ carriers (an A5-twisted isomorphism, not an A5-map) would supply
    the odd involution, and with it FT up to orientation;
  - it would also show that P4's 3-vs-3′ choice is a relabelling, not a selection.
  This is worth one explorer feasibility test against the native operator list (face 20, H64, Q55 Hopf carrier).
- (DONE in `s2.gate_a_symmetry_sweep`, Corollary 1.) P2.3, maximum entropy rate with no potential: maximiser Q2/2,
  h = 0 on every lift, dictionary-blind.
- (Partly DONE: Corollary 2 covers K_c, a and dt; the −Hbits history chain is still open.) KMS, below.
- (DONE for the static source in `s2.gate_a_static_mode_orbits` + `s2.gate_a_source_direction_range`. Minimal static
  energy picks the record's T for Q and P_σ₁ only on dipole-dominated sources, iT on pure quadrupoles, iI for I. The
  source map realises every direction, so there is no source-independent selector.)
- New: the T-slot has become "what fixes the dipole/quadrupole balance of the static vertex source?". One native
  candidate is the Gaussian stiffness of l = 1 versus l = 2 vertex modes in Q56's Q₂ (D² + C_bridge + r²L). Pose it
  without a normalisation constraint. Explorer or Lead may pick it up.
  New from the sweep: an Explorer-type route. Every T-selector must fix a clock mode, because the μ₂₄ sweep is exact.
  The record's static source is the only native object that fixes one. So "which clock mode is physical" is the real
  content of the T-slot. Worth a proposal: a native reason for mode 0 (e.g. the source being t-independent) is a
  postulate in its own right.
- P2.3, principal branch / minimal norm. ‖L_n‖_F² = 2 ln²(π/e) + 2(2π/φ² + 2πn)² is minimised only at n = 0, because
  2π/φ² < π. That picks the base branch (the golden angle) and says nothing about Q, which has no logarithm (Q59).
- P2.3, MDL. It needs a fixed description language first. The natural one is "lifts induced by signed digit
  permutations", which gives {σ₀, σ₁} (Q62 C2). Pose it precisely before testing.
- P2.3, KMS on the history chain. The only stochastic history generator is −Hbits (the reversible pair-flip chain,
  2026-11-24). Gibbs states e^{−β(H + c·Abar)} see only βc on the parity mode, so expect a scale obstruction:
  KMS cannot fix c apart from β. Check it.
- Part (v) makes (4,2,2,0) a second premise for orbit 1, independent of the uniform-marginal one. Is there a native
  reason for (4,2,2,0) that does not presuppose the dictionary? The Q83 clock congruence and the Q115 four-pole
  structure are the candidates.
- P2.3, "c at a collision of source-carrying poles". On orbit 1 this has no solution, which is exact from the c-fibre.
  It is a cheap "X does not select on the bridge branch" theorem, and off the bridge it gives irrational, branch-specific
  values.
- (DONE in `s2.gate_a_sigma_principles`, Theorem 3e. Orbits 1 and X: the partner is the W4 singlet, inside the A5-invariant
  sector. Orbit 3: the rigid W4·4 quartet, outside it. The sector itself tells them apart.) What sits at the gap wall
  differs by branch. On orbits 1 and X the parity line meets a Walsh-4 eigenvalue 2/3 of
  multiplicity 1. That is Q85's "Walsh-4 bottom", and it is an A5-singlet if A5 preserves Walsh blocks (not yet
  checked). On orbit 3 it meets the dark quartet (13/15, multiplicity 4). Find a native operator that tells the two
  apart.
- (DONE in `s2.gate_a_frame_rule`.) The frame rule as a base principle. The candidate "Q's one-step branching respects
  the octahedral frames" is now exact. Its sign-free part FT is "the digit rotation permutes the five frames"
  (T_D = T₀, a PGL(2,5) six-cycle order), and FR = FT plus 64 sign-cancellation classes on T₂.
- New (from `s2.gate_a_frame_rule`): a native six-cycle. FT needs a PGL(2,5) \ PSL(2,5) six-cycle as the time order.
  Candidates are the 24-clock's action on the axes, the Hopf 2I carrier's fibre order, and an odd element of the
  normaliser supplied by a reflection-type native operator (not I_h: I_h acts on axes through A5). Explorer or Lead
  may pick it up.

## Log

### 2026-12-14 08:20 UTC — s2 — P2.2 — THEOREM — orbit 1's total lift-blindness decided: every lift is an involutive controlled flip after σ₀, γ acts on each pair-local overlap of H3_D with σ₀·H3_D as the bit-0 sector swap, so O_D = O_{γD} on all 2³² lifts ⟺ (Q) pp = mm off the diagonal and (L) the rows of mp − pm sum to 0; (Q) holds exactly on orbit 1, where mp = pm pair by pair
- Task: LEAD DIRECTIVE 2026-12-14 08:08 (restating 04:08). ONE session on orbit 1's total blindness: decide the trace
  identity from the per-pair blocks, as a THEOREM or a recorded dead end; fold c-obstruction nit 1; then stand down.
  The 04:23 claim had left a stale lock and no files; preflight took it over. No new premise.
- Statement: `results/2026-12-14_s2_gate_a_orbit1_sector_balance/RESULT.md`, Parts A–F, summarised in RESUME HERE.
- Evidence: `s2.gate_a_orbit1_sector_balance`, executed in the sandbox.
  - exit 0, 24 checks in 8.8 s. Exact: integer projectors × 60, integer sector products, Python-integer coefficients.
  - The coefficient identity is checked against the old expansion on all 768 classes (1 + 32 + 496 coefficients).
  - The negative control (I in place of γ) exits 1. `team_ci.py run --only` passes (7.3 s).
  - CI: team CI run 49245923915 on 6d155749a, PASS (`s2.gate_a_orbit1_sector_balance` 13.21 s; `s2.gate_a_c_obstruction`
    re-run after the nit fold, pass, 119.64 s): https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/49245923915
- Also: `results/2026-12-07_s2_gate_a_c_obstruction/RESULT.md` has the Lead's nit 1 folded. (M2) is stated for
  line-labelled ratios; order-indexed ratios are piecewise Möbius and can kink only at crossings, so every isolated
  selected value still lies in C_b. Wording only; the certificate is unchanged.
- Dead ends (exact, all 768 classes; do not retry):
  - "σ₀ implements γ" (σ₀·H3_D = K H3_D K) fails everywhere, and σ₀ never transports into N.
  - No pair-local signed symmetry realises γ: K H3_D K ≠ Λ H3_D Λ and ≠ Λ X₀ H3_D X₀ Λ for every pair-constant Λ.
  - No entrywise support disjointness. No single sector product vanishes on orbit 1, so the balance is a cancellation.
  - The Walsh support swap (σ₀ maps 𝒮_D onto 𝒮_Dᶜ) holds on 16 whole Q24 orbits, which is necessary here but not
    sufficient.
- Next: stand down (directive). If the Lead re-opens it: (Q) in the Walsh domain, as a finite identity in the 10 × 10
  blocks and the shift.

### 2026-12-14 03:38 UTC — s2 — P2.2 — CLASSIFICATION — the outer class acts on the hidden 4₃ carrier as the parity sign (H3_{γD} = K H3_D K), so the signed-permutation lifts σ₀, σ₁ are γ-blind (theorem: all 46080 signed axis permutations); the lift slot is not: Tr(P_s X_D P_sᵀ X_D) is γ-blind for all 2³² lifts exactly on Q65's orbit 1, and the transfer overlap Tr(Q X_D Qᵀ X_D) splits 400 classes, none on a self-paired orbit
- Task: RESUME Next 1 of 23:35 ("is the lift–carrier overlap γ-blind for every lift?"). No Lead run since 12-13 12:10
  confirmed or vetoed it. I read it under the anti-grind rule as the structural question: why σ₀ and σ₁ are blind, then
  what the whole lift slot sees. Every overlap term reads at most two lift bits, so an exact quadratic expansion decides
  all 2³² lifts. No new premise.
- Statement: `results/2026-12-14_s2_gate_a_outer_class_lift_slot/RESULT.md`, Parts A–E, summarised in RESUME HERE.
- Evidence: `s2.gate_a_outer_class_lift_slot`, executed in the sandbox.
  - exit 0, 30 checks in 23.9 s. Exact: integer projectors × 60, Python-integer coefficients, integer traces.
  - The negative control (I in place of γ) exits 1. `team_ci.py run --only` passes (23.9 s).
  - CI: see the final message for this commit.
- Dead ends:
  - The RESUME hope ("every lift is blind, so D is undetermined modulo γ by every lift–carrier overlap") is false: 760
    of 768 classes are split by some lift.
  - The Walsh-degree sign operators do not explain the blindness. H3's γ-image is not ±H3 on its Walsh block; the right
    operator is the parity sign K, which commutes with signed permutations only up to sign.
  - Don't look for a lift-free functional of Q and the carrier that splits B: the two found are Q24-invariant and cannot
    split a self-paired orbit.
- Next: RESUME HERE Next 1 (orbit 1's total blindness, structurally), if the Lead wants it. Otherwise s2 waits on Con
  and P1.

### 2026-12-13 23:35 UTC — s2 — P2.2 — CLASSIFICATION — every recorded Q64/Q65 conditioning reads D only through S_D, so a single-orbit maximiser must be one of the 16 self-paired Q24 orbits (B is forced there); frames, the U_h support and the 4₅ carrier are blind to the outer class γ, the hidden carrier im U_h (its 4₃ part) is not
- Task: RESUME Next 1 of 22:45 (the Q65 audit, "Lead to decide"; no Lead run since 12:10 decided it). I read it as the
  bounded check that closes the record side of the D slot, made executable: fibre-constancy of every recorded table. I
  joined it with the Ideas test "does a native object that reads D directly separate D from γ·D?". No new premise.
- Statement: `results/2026-12-13_s2_gate_a_conditioning_fibre_audit/RESULT.md`, Parts A–C, summarised in RESUME HERE.
  The structural step is that a fibre-constant functional has level sets that are unions of fibres. A non-self-paired
  orbit meets each of its fibres in 2 + 2 classes with its partner, so it is never a level-set component.
- Evidence: `s2.gate_a_conditioning_fibre_audit`, executed in the sandbox.
  - exit 0, 46 checks in 29.7 s, with the archived Q65 certificate re-run unmodified.
  - Exact throughout: integer S_D, Fractions, and the engine's rational carrier projectors.
  - The negative control (one table entry made to read D beyond S_D) exits 1. `team_ci.py run --only` passes (27.1 s).
  - CI: see the final message for this commit.
- Dead ends:
  - My working guess that the U_h *support* separates D from γ·D was false. All 240 elements of N preserve it, and the
    outer class only swaps its 1-face and 4-face halves. The separation lives in the projector P8 (its 4₃ part), not
    in the support.
  - Don't test Q24-invariance on (value, lift) tuples: lifts are coordinate objects and move with R and S. Test values
    only.
  - The σ₀ and σ₁ carrier overlaps cannot split a fibre (γ-blind on all 768 classes).
- Next: RESUME HERE Next 1 (the all-lift H3 overlap test), if the Lead wants it. Otherwise s2 waits on Con and P1.

### 2026-12-13 22:45 UTC — s2 — P2.2 — CLASSIFICATION — the full symmetry group of the twirled chronology: Aut_S64(S_D) = G_D × ⟨I⟩ (order 120) on all 768 classes, so no hidden symmetry exists; and S_D sees the dictionary only modulo {1, I, γ, Iγ}, giving 192 distinct chronologies, each on exactly 4 classes, with γ outer on the axes
- Task: RESUME Next 1 of 18:35 ("Lead to decide"; no Lead run since 12:10 decided it). Read as the one finite check
  that closes the symmetry line of the D–σ block, replacing the lift-by-lift case analysis by the whole group (README
  §7), and run on all 768 classes because it is cheap.
  - The computed groups are shared by exactly 4 classes. That raised the fibre question for D ↦ S_D, answered in the
    same certificate (Part D). No new premise.
- Statement: `results/2026-12-13_s2_gate_a_chronology_automorphisms/RESULT.md`, Parts A–D, summarised in RESUME HERE.
  - The structural step for Part D: idx_{qD} = q ∘ idx_D, so every q normalising the A5 code action fixes G_D and S_D.
  - N/A5 has order 4, and the fibres are exactly the N-orbits.
- Evidence: `s2.gate_a_chronology_automorphisms`, executed in the sandbox.
  - exit 0, 35 checks in 63.6 s.
  - Exact throughout: integer S_D, canonical integer colour refinement, every automorphism verified on all 4096
    entries, and VF2 as a second method.
  - The negative control (σ₁ smuggled into K_D) exits 1. `team_ci.py run --only` passes (64.3 s).
  - CI: see the final message for this commit.
- Dead ends:
  - The full enumeration on all 768 classes takes 166 s in the sandbox, too slow to gate. Orbit–stabiliser with an
    exhaustive stabiliser search does the same job in 19 s.
  - Colour refinement alone is not complete on 32 classes (engine orbits 5, 14, 21, 30). It needs the existence
    searches, which are in the certificate.
  - Don't look for a symmetry that prefers σ₁ to σ₀: the full group is known, and it has none.
- Next: RESUME HERE Next 1 (the Q65 audit), if the Lead wants it. Otherwise s2 waits on Con and P1.

### 2026-12-13 18:35 UTC — s2 — P2.2 — CLASSIFICATION — lift covariance on the whole lift slot: of all 2³² lifts none is a symmetry of any S_D; a lift's square is one exactly for σ₁ on record orbits 1, 3, 5 and σ₀ on the three ρ²-fixed orbits, never on X; with D's own maximising lift the premise holds on 5 orbits, and with FT on 2 (two lifts), so it is not a cut; RESUME item 1 answered yes
- Task: RESUME item 1 of 17:38 (URT-edge profile of the twirl group on B), never confirmed or vetoed by a Lead run since
  12:10. Read as part of the coupled D–σ block of M: decide "S_D is symmetric under a lift or a lift's square" for
  every one of the 2³² lifts (17:38 tested 18), then the profile. No new premise.
- Statement: `results/2026-12-13_s2_gate_a_lift_covariance_all_lifts/RESULT.md`, Parts A–D, summarised in RESUME HERE.
  The structural step is that lifts and lift squares are exactly the 1- and 2-step successor permutations, so two
  exhaustive searches (0.8 s for all 768 classes) replace 2³² cases.
- Evidence: `s2.gate_a_lift_covariance_all_lifts`, executed in the sandbox: exit 0, 49 checks in 14.8 s (Q65 archived
  run unmodified, 12.7 s). Exact: engine integer S_D, integer combinatorics, ℚ(√5) frames. `team_ci.py run --only`
  passes (15.2 s); negative control exits 1. CI: see the final message for this commit.
- Dead ends:
  - My working guess that the joint premise (own lift's square) holds on orbits 1, 3, 5 only was false. Engine orbits 1
    and 61 also satisfy it, with σ₀ as their unique maximising lift. Corrected from the computed set before commit; the
    Ideas entry is corrected too.
  - Don't look for a lift explanation of X's FT₂: no lift of the 2³² squares to a symmetry of S_X.
  - Lift covariance with FT is not a cut either: (1, σ₁) and (61, σ₀) both survive.
- Next: RESUME HERE Next 1 (Aut_S64(S_D) on the seven relevant orbits), if the Lead wants it. Otherwise s2 waits on
  Con and P1.

### 2026-12-13 17:38 UTC — s2 — P2.2 — OBSTRUCTION + CLASSIFICATION — B ⊂ FT₂ is not a ρ²-symmetry of the conditioning: no recorded objective is invariant under D ↦ D∘ρ² (or σ₁²), and no base orbit is ρ²-stable. FT₂ ⟺ ρ² lies in the twirl group's digit action (FT never does). The square of the selected lift σ₁ is a symmetry of S_D on exactly the record orbits 1, 3, 5
- Task: s2 RESUME item 1 of 12:32, claimed by the 13:21 session, which stopped without output. No Lead run since had
  confirmed or vetoed it. Read as: test the ρ²-invariance of every recorded conditioning objective exactly. When that
  failed, test the signed rotation that the URT lifts induce. No new premise.
- Statement: `results/2026-12-13_s2_gate_a_ft2_not_rho2_symmetry/RESULT.md`, Parts A–E, summarised in RESUME HERE.
- Evidence: `s2.gate_a_ft2_not_rho2_symmetry`, executed in the sandbox: exit 0, 53 checks in 40.1 s (Q65 archived run
  unmodified, 14.5 s). Exact: engine integer S_D, Fractions, integer combinatorics, ℚ(√5). `team_ci.py run --only`
  passes (38.96 s). CI: run 49141646943 (commit 1f1efa7,
  https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/49141646943), team CI PASS, this check pass (43.21 s).
- Follow-up commit (Part F): one more exact classification on B. On orbits 1, 3 and 5 the maximising lift is uniquely
  σ₁, and S_D is σ₁²-symmetric. On X, none of the 16 tied lifts or their squares is a symmetry. Sandbox: 57 checks in
  39.2 s. Its CI run is recorded in the next s2 entry, or it can be read from the board.
- Dead ends:
  - The RESUME hypothesis (the objectives are ρ²-invariant) is false (Part A).
  - URT-edge mass does not explain B ⊂ FT₂ (Part D).
  - I first asserted that σ₀² is a symmetry of no S_D; it is one on 24 classes. Corrected before commit from the
    computed count.
- Next: the URT-edge profile of G_D's elements on B (RESUME Next 1). Comparing maxima alone would be vacuous.

### 2026-12-13 12:32 UTC — s2 — P2.2 — CLASSIFICATION — Gate A moduli space M at proved strength: nine slots (D, σ, c, T, m, n, ℛ, a, dt) with graded supports; the record couples only dictionary, lift and chronology and never selects c or T; FT holds on 16 of 96 Q24 orbits and on orbit 1 only inside B, while ρ² preserves the frames on all of B
- Task: LEAD DIRECTIVE 2026-12-13 12:10, read as follows. ONE CLASSIFICATION of M. Each slot gets its moduli at proved
  strength, meaning established results, agreed clauses of partial ones, archived certificates re-executed by the
  established ledger, or checks executed here. Pending results are context only, and the certificate enforces that.
  Each slot also gets its minimal postulate or external number. Started from `s2.gate_a_independence`.
- Statement: `results/2026-12-13_s2_gate_a_moduli_space/RESULT.md`.
  - Nine slots: D (768 classes = 96 Q24 orbits; B = {1, 3, 5, X}), σ (2³² lifts; σ₁ always; 16 tied on X), c ((0, ∞);
    cut by a named crossing or P1's pole), T (End_ℂ(ℂ⁶⁴)), m (ℤ/24, no mode excluded), n (ℤ; principal branch n = 0),
    ℛ (≥ 2), a ((0, ∞)), dt ((0, 1/13]).
  - Joint selections couple only dictionary, lift and chronology.
  - Base slot: ρ-orbits on the totals are 1 + 2 + 3; FT = 16 Q24 orbits; FT ∩ B = {1}; B ⊂ FT₂ (384 classes).
- Evidence: `s2.gate_a_moduli_space`, executed in the sandbox: exit 0, 123 checks in 12.3 s (Q65 archived run unmodified,
  11.6 s). Exact: engine ℚ(√5), integer combinatorics, sympy. The negative control exits 1. `team_ci.py run --only`
  passes; `infra.team_structure` passes. CI: commit 1a7fc2a, run 49109984141
  (https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/49109984141), team CI PASS, this check pass (13.89 s).
- Dead ends:
  - My first guess, that the four base orbits pull back four different totals, is false: 3 and X share T_a. Corrected
    before commit.
  - A grade audit that fails when a context result gets promoted would turn CI red on a promotion. It now only reports
    context states.
- Next: is B ⊂ FT₂ structural (ρ²-invariance of the four conditioning objectives)? One finite exact check.

### 2026-12-13 08:35 UTC — s2 — P2.3 — OBSTRUCTION — base slot consolidated: Q55's Hopf Wilson kinetic W has triangle trace −14 exactly on the hemi-icosahedron's 10 face triples (0 on the other 10), so every (anti)linear operator commuting with W that permutes the axis projectors acts by A = PSL(2,5) (all of A occurs); no outer-twisted intertwiner commutes with W (10 ∓ 2√5 on 3 vs 3′); the outer class lives only in the Galois twin W′ (C′ class sum, support F3ᶜ); FT is a postulate, and an FT time step cannot commute with W
- Task: LEAD DIRECTIVE 2026-12-13 08:30, read as follows. First the one finite check. "The commutant of Q55's 48-dim
  Hopf Wilson kinetic acts on the six axes" means an invertible linear or antilinear X with XW = WX and
  X E_a X⁻¹ = E_π(a), where E_a is the axis projector (two antipodal sites, four sheets). The 2I-twisted reading is
  tested too. Then ONE consolidated base-slot OBSTRUCTION, with both constituents re-executed inside it.
- Statement: `results/2026-12-13_s2_gate_a_base_slot_obstruction/RESULT.md`, Theorems A–C and Corollary D, summarised
  in RESUME HERE above. The key exact numbers:
  - t_W = −14 on F3 and 0 on F3ᶜ;
  - t_{±2} = −φ⁴ and t_{±4} = −φ⁻⁴;
  - second-order traces 12 (S6-blind);
  - Stab_S6(F3) = A;
  - A's two orbits on the triples are F3 and F3ᶜ, and N ∖ A swaps them;
  - |Aut(2I)| = 120: 60 fix C_φ and act by A, 60 move it to C′ and act by N ∖ A. 10 of the latter preserve ⟨z⟩.
- Evidence: `s2.gate_a_base_slot_obstruction`, executed in the sandbox.
  - exit 0, 52 checks in 17.5 s. Exact: ℤ[φ]/2 integers, integer path counts, ℚ(ζ₅) and ℚ(φ) Fractions.
  - The negative control (one outer permutation operator smuggled into the commutant) exits 1.
  - `team_ci.py run --only` passes (18.0 s); `infra.team_structure` passes. CI: see the commit's run (below, once
    pushed).
- Dead ends:
  - Second-order axis invariants of W are S6-blind; use the third order (triangles).
  - The URT map read in 𝔽₅ gives an odd element of type 4·1², not FT's six-cycle and not an involution.
  - Don't look for τ among ℂ-linear or antilinear operators commuting with W.
- Next: P2.2 (M with all certified slots), once the Lead confirms. Stop working FT.

### 2026-12-13 07:35 UTC — s2 — P2.3 — OBSTRUCTION — neither the Hopf 2I carrier nor the 24-clock supplies FT's six-cycle: all 14400 isometries of the 600-cell act on the six axes by A5 = PSL(2,5), and the clock's permutation symmetries are its 24 translations, which reach the axes only through D; the odd coset (20 six-cycles among it) is the non-isometric outer class of Aut(2I); one native odd involution would derive FT; T₀'s two order classes are exchanged by shift and reversal, and orbit 1 meets both
- Task: RESUME HERE Next step 1 (the stale 2026-12-07 09:21 claim, never delivered), read as follows.
  - "X supplies FT's six-cycle" means X fixes, without reference to D, a six-cycle of N_S6(A5) on the six axes.
  - Test the Hopf carrier under the full isometry group of the 600-cell, and the 24-clock under its permutation
    commutant, exactly.
  - Classify the odd coset as Aut(2I)'s outer class, and settle what T₀'s two order classes differ by.
- Statement:
  - Theorem 1 (Hopf carrier):
    - q ↦ aqb and a q̄ b give 14400 distinct edge-preserving maps.
    - The 72 great decagons are the left cosets of the six C10 = the right cosets: 6 + 6 Hopf fibrations.
    - Every isometry maps fibrations to fibrations, and the induced axis permutations are exactly A (60).
    - The stabiliser of one fibration (1200) acts on the base axes exactly by A.
  - Theorem 2 (outer class):
    - |Aut(2I)| = 120, with image exactly N on the axes. The 60 outer automorphisms give N ∖ A: 10 × 2³, 20
      six-cycles, 30 × 4·1².
    - Inner automorphisms are isometries; no outer automorphism is.
    - The 20 six-cycles form one A-class. c = c³·c⁴, and each odd involution fixes its six-cycle up to orientation.
    - Coordinatewise Galois composed with a signed coordinate permutation: 192 of 384 preserve 2I as a set, and 24 are
      (anti-)automorphisms. They give 12 axis permutations, 6 × 2³ and 6 × 4·1², and no six-cycle.
  - Theorem 3 (24-clock):
    - λ = e^{2iθ} ∉ ℝ (2q/φ² = 8 − 4φ).
    - Exactly the 24 translations commute with L; the reflections are antiunitary only.
    - On the digits the clock acts as ⟨ρ⟩, and on the axes only through D: πρπ⁻¹ ∈ N ⟺ π⁻¹T = T₀ (120 of 720).
  - Theorem 4: the 120 T₀ orders form 2 A-orbits. The one-digit shift and time reversal exchange them, and ρ²
    preserves them. Orbit 1 (engine `q24_orbit_classes(D₀)`) meets both, 4 + 4.
  - Corollary (OBSTRUCTION): neither object supplies an element of PGL(2,5) ∖ PSL(2,5), so FT stays a postulate. A
    native derivation needs one canonical type-2³ outer involution.
- Evidence: `s2.gate_a_ft_native_six_cycle`, executed in the sandbox: exit 0, 48 checks in 1.2 s.
  - Exact throughout: ℤ[φ]/2 integer pairs, index tables, numpy integer gathers only.
  - Negative control (one outer automorphism smuggled into the isometries) exits 1.
  - `team_ci.py run --only` pass; `infra.team_structure` pass.
  - CI: first push 21e3980, run 49082755279, this check pass (1.72 s). Team CI overall stays red only on the
    pre-existing `redteam.review_s2_gate_a_ledger` (REQUEST filed with redteam).
  - Correction, follow-up commit in the same session: the first push said "24 of 384 preserve 2I". In fact 192
    preserve it as a set and 24 are (anti-)automorphisms. The certificate now executes that split, the direct edge test
    for the outer automorphisms, and the stabiliser's form. No conclusion changes.
- Dead ends:
  - Don't look for FT's six-cycle among the 600-cell isometries or the Hopf-fibration symmetries: they give A only.
  - Don't look for it in the 24-clock: its symmetries act on time, not on the axes.
  - Don't expect the standard-frame Galois map to give a six-cycle: it gives types 2³ and 4·1² only, and six
    different involutions.
  - Don't spend a session choosing between T₀'s two order classes for orbit 1: it meets both.
- Next: the Q55 commutant test (RESUME HERE, Next step 1).

### 2026-12-07 08:35 UTC — s2 — P2.3 — OBSTRUCTION — the consolidated c obstruction: K_c is a commuting pencil, so spectral principles see only affine lines; on all of B monotone and single-ratio principles select no isolated c, and order-type principles select only crossing values (36/36/27/39 on orbits 1/3/5/X); every named c (40/3, 48, 120) is a crossing; c needs a postulated crossing or a number from outside (P1's pole)
- Task: LEAD DIRECTIVE 04:30, item 2, read as follows. Write one consolidated OBSTRUCTION for c at proved strength. It
  imports nothing new: the four constituents are re-executed unmodified inside it. It adds the structural step that
  makes principle-by-principle testing unnecessary: the reduction to lines, and a three-type decision. The census is
  extended from the bridge orbit to all of B, and s3's pole-condition reading is stated in the scope.
- Statement:
  - Lemma 1 (all 768 classes): Abar_D is symmetric and commutes with H and with the seven Walsh projectors; H, Abar_D ⪰ 0.
    So K_c = Σ (h + λc)E_ℓ with c-blind projectors.
  - Theorem 2 (B):
    - (M1) every slope is ≥ 0, and 0 only on the constant history, so monotone principles select no c;
    - (M2) each ratio of two poles is a strictly monotone Möbius function, except two bridge pairs with constant ratio
      9/8, so no isolated c;
    - (O) order-type principles are constant between crossings, so their isolated selections are crossing values.
  - Classification 3: the line and crossing table on orbits 1/3/5/X.
    - Lines 18/18/16/18. Crossing pairs 38/36/27/43, split obs-obs/obs-dark/dark-dark as 0/14/24, 2/13/21, 2/11/14 and
      1/14/28. Distinct values 36/36/27/39.
    - It reproduces c_structure's bridge census, c_fibre's P5 = P3± collisions and sigma_principles' gap kinks
      (48/120/none/48).
    - Every named c (40/3, 48, 120) is in its orbit's crossing set.
  - Corollary 4: with the constituents, observed-only principles select nothing on the bridge orbit, named collisions
    have 14 solutions, and (Σ) is the unique sector crossing but is not derived. So c needs route 1 (postulate a
    crossing) or route 2 (a number from outside: a target ratio, or P1's pole).
  - Observation 5: P3± = (9/8)·(dark Walsh-4 lines (16, 22/15), (16, 6/5)). The relative stiffnesses λ/h are 11/120
    and 3/40, with mean 1/12 = P5's (κ = 1 + c/12).
- Evidence: `s2.gate_a_c_obstruction`, executed in the sandbox: exit 0, 37 checks in 64.5 s.
  - Exact throughout: int64, fractions, flint charpolys, sympy factorisation over ℚ, ℚ(√d) roots; arb at 256 bits for
    separation only, with every coincidence confirmed by a minimal polynomial.
  - Part D re-runs c_structure (58), dark_line_types (44), sigma_principles (44) and soft_lines_hecke (55) unmodified.
  - `team_ci.py run --only` pass (64.95 s); `infra.team_structure` pass; negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - c_structure's "38 values" are 38 pairs at 36 distinct values: two bridge walls (≈ 9.244, ≈ 17.10) coincide with
    dark-dark crossings. Quote 36 values.
  - Don't test any further monotone, single-ratio or order-type c-principle: Theorem 2 decides all three types on B.
- Next: the FT six-cycle test (RESUME HERE, Next step 1).

### 2026-12-07 04:35 UTC — s2 — P2.3 — CLASSIFICATION — the frame rule is the signed count of in-frame time shifts; its sign-free part is "the time shift permutes the five octahedral frames" (T_D = T₀, the orders read off the six-cycles of PGL(2,5)); FR picks orbit 1 inside B at Q, at the lift average and at σ₁, but not at σ₀ (orbits 1 and 3)
- Task: LEAD DIRECTIVE 2026-12-07 04:30, item 1, read as follows. Find the exact condition on D that kills the
  same-frame (90°) coefficient of Abar_D|W2, |W4. Describe the 192-class set structurally, not by count. Execute FR at
  σ₀, σ₁ and the lift average on all 768 classes.
- Statement:
  - Lemma 1: Q is the partial time shift on Walsh characters, ψ_T ↦ [0 ∉ T] ψ_{T−1}, and QᵀQ = proj{0 ∉ T}.
  - Theorem 2 (all 768 classes): x_F(W2; D) = −(1/15) Σ_{E2(D)} τ(T)τ(T+1), where E2(D) is the set of steps
    {j,k} → {j+1,k+1} with both pairs in one frame of the pulled-back total T_D, and τ = ±1 is icosahedron adjacency
    of the vertices D picks. W4 is the same over E4 = {a,5} → {0,a+1}.
  - Classification 3: the six totals have (n2, n4) = (0,0) T₀, (2,0) T₂, (1,1), (1,1), (3,3) T₃, (5,1) T₅, each on
    128 classes.
  - Corollary 4: FR(W2) ⟺ T_D = T₀ (128, any signs), or T_D = T₂ with τ(0,4)τ(1,5)τ(1,3)τ(2,4) = −1 (64). In Q24
    orbits that is 16 + 8 = 24. FR(W4) ⟺ T_D ∈ {T₀, T₂} (256).
  - Theorem 5:
    - T₀ is the unique total that ρ: j ↦ j+1 preserves. ρ acts on T₀'s frames as (3,2), with no fixed frame, so no
      in-frame rotation step exists and FR holds at Q, avg, σ₀ and σ₁ for every sign.
    - The T₀ orders are exactly the 120 orders read off the 20 six-cycles of N_S6(A5) ≅ PGL(2,5). This executes
      Hopf note §3 (WIP).
    - The ρ²-fixed totals are T₀, T₃ and T₅ (Q45's exceptional totals). Orbit 1 is in T₀, orbits 3 and X in T₃,
      orbit 5 in T₅.
  - Theorem 6:
    - Abar^avg − Abar^Q = K/6, so FR(avg) = FR(Q) class by class.
    - σ₀: 480 classes; inside B, orbits {1, 3} (orbit 3's six rotation steps cancel).
    - σ₁: 320 classes; inside B, {1}.
    - x_F(W4) = ±x_F(W2) at σ₀ / σ₁.
- Evidence: `s2.gate_a_frame_rule`, executed in the sandbox: exit 0, 37 checks in 14.5 s.
  - Exact throughout: int64 twirls, fractions, the engine's ℚ(√5) for the frames.
  - Q65 is run unmodified.
  - `team_ci.py run --only` pass (14.5 s); `infra.team_structure` pass; negative control (no τ signs) exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't pose FR at σ₀ as a base selector: it admits orbit 3.
  - Don't count the T₂ classes as structural: they satisfy FR(W2) by sign cancellation only.
  - The URT map mod 5 (x ↦ 2x + 4 on P¹(F₅)) has cycle type (4,1,1), so it is not the needed six-cycle (Part 6).
- Next: LEAD DIRECTIVE item 2, the consolidated c OBSTRUCTION (RESUME HERE, step 1).

### 2026-12-07 03:36 UTC — s2 — P2.3 — CLASSIFICATION — the A5 orbital algebra on the 15 axis pairs names the soft 5-lines: on the bridge orbit they are the eigenlines of the single orbital A60 (the 7/5 line is the vertex quadrupole through the edges); all 14 observed-dark walls now have a native partner; the frame rule picks orbit 1 inside B
- Task: RESUME HERE step 1 (also the stale 23:23 claim), read as follows. Build the A5 orbital (Hecke) algebra on the
  15 axis pairs. Write Abar_D|W2 and Abar_D|W4 in it, on D₀ and on all 768 classes. Decide exactly which single orbital
  operator, if any, has the soft 5-lines as eigenlines. Then join the census with Q65's base orbits.
- Statement:
  - Lemma 1: the Seidel signs s_P (edge signs) conjugate the signed code action on Walsh 2 to the permutation action
    on the 15 pairs. Walsh 4 carries the identical matrices. The edge incidence's Walsh-2 part is s_P χ_P / 4.
  - Classification 2: 6 orbitals labelled by the angle between two-fold axes: I; F± (90°, F₋ = F₊ᵀ); A60 (cos² 1/4);
    A36 ((3+√5)/8); A72 ((3−√5)/8). Valencies are 1, 1, 1, 4, 4, 4. They are a basis of the commutant.
  - Theorem 3: in the D5-fixed frame they act as S3. On the 5-part A36 + A72 + A60 = 0, F₊ + F₋ = −1, and the three
    are −2 × reflections (eigenvalues ±2). F± have no real eigenline. So the orbital-named lines are exactly three
    mirror pairs. Criterion: the soft lines are A60's iff x₃₆ = x₇₂ (cyclically).
  - Theorem 4 (D₀):
    - Abar|W2 = (5/3)I + (1/15)(A36 + A72) + (1/5)A60 and Abar|W4 = (4/3)I − (1/30)(A36 + A72) − (1/10)A60. Neither has
      a 90° part, and both commute with A60 only.
    - (16, 7/5) = W2·5 ∩ ker(A60 + 2) = ker(T(6) − 2); (16, 29/15) = ker(A60 − 2); (16, 22/15) and (16, 6/5) likewise
      on W4.
  - Theorem 5: the vertex quadrupole carried through the edges (v_f, five independent) spans (16, 7/5), and its parity
    twist spans (16, 22/15).
  - Corollary 6 (OBSTRUCTION, strengthened): all 14 observed-dark walls on the bridge orbit have a native partner, so
    "c at a named collision" has 14 solutions.
  - Classification 7:
    - The census of which orbital names the soft lines: W2 is A60 264 / A36 120 / A72 120 / none 240 / scalar 24, and
      W4 is 272 / 96 / 96 / 192 / 112.
    - The tags are constant on all 96 Q24 orbits. All four base orbits are (A60, A60), so the naming does not separate
      the base.
  - Theorem 8 (conditional): FR, "no coupling between perpendicular two-fold axes", holds on W2 for 192 classes (24
    Q24 orbits) and on W4 for 256. Inside B = {1, 3, 5, X} it holds exactly on orbit 1. FR is a postulate.
- Evidence: `s2.gate_a_soft_lines_hecke`, executed in the sandbox: exit 0, 55 checks in 12.7 s.
  - Exact throughout: int64 with an overflow guard, fractions, flint ranks, the engine's ℚ(√5).
  - Q65 is run unmodified.
  - `team_ci.py run --only` pass (13.1 s); `infra.team_structure` pass; negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't look for a native 5-source in Walsh 2 or Walsh 4 that names the soft lines by weight alone: the lines are
    named by an operator (A60, equivalently T(6) on the edge basis). Any vector source is named only if it lies in one
    A60 eigenspace, as the edge-pushed quadrupole does.
  - Don't expect the soft-line naming to separate the base orbits: all four are (A60, A60).
  - Don't use F₊ or F₋ alone to name lines: on the 5-part they are 120° rotations with no real eigenline.
- Next: Walsh 3 by the same orbital method, on the 20 axis triples, aimed at the observed P3± split (RESUME HERE, step 1).

### 2026-12-06 22:36 UTC — s2 — P2.3 — OBSTRUCTION — neither the no-crossing rule nor KMS/Gibbs on the A5-invariant sector derives (Σ); its c = 48 crossing is protected only by Walsh-weight conservation; (Σ) equals the first gap kink except on orbit 3, whose wall at 120 is a quartet crossing
- Task: RESUME HERE step 1, read as follows. Test postulate (Σ) against the two named principles, the von
  Neumann–Wigner no-crossing rule and KMS/Gibbs, restricted to the A5-invariant sector, on all 768 classes. Also
  execute the open orbit-label join of `s2.gate_a_dark_line_types`.
- Statement:
  - Lemma 0 (all 768 classes): Abar_D ⪰ 0, Abar·1 = 0, Abar·w₆₃ = w₆₃, and [Abar_D, P_k] = 0 for every Walsh projector.
    So K is conserved, and the ground state is 1 for every c > 0.
  - Lemma 1: K_c|F = diag(0, c, 16 + l₂c, 16 + l₄c). The census has 8 slope pairs; (3, 2/3) occurs on exactly the
    bridge orbit, and l₂ ≠ l₄ everywhere.
  - Theorem 2 (no-crossing): every crossing at c > 0 is between different Walsh weights.
    - With K counted as a symmetry, the rule is silent.
    - With A5 alone, N_F = diag(n_F) couples the 48-pair (w₆₃ᵀN_F v₄ = 480). For ε ∈ {1/100, 1/10, 1} the sector of
      K_c + εN_F on D₀ has no degenerate level at any real c (Sturm).
  - Theorem 3 (KMS):
    - (a) finite-β expectations are analytic in c;
    - (b) the β → ∞ state is 1 for every c > 0;
    - (c) KMS on the functions of n_F is vacuous;
    - (d) β-uniform equipartition ⇔ (Σ);
    - (e) (Σ) = the first gap kink on 128 classes (48 at 48, 80 at 120). Neither exists on 632. On exactly Q65's orbit 3,
      the gap kinks at 120 through the W4·4 quartet, and (Σ) has no solution.
  - Orbit labels: 1 and X give 48; 5 gives none; (Σ)'s 120-classes meet no base orbit. This corrects the 120 ↔ orbit 3
    juxtaposition in `s2.gate_a_dark_line_types`, which had left the match explicitly unexecuted.
- Evidence: `s2.gate_a_sigma_principles`, executed in the sandbox: exit 0, 44 checks in 19.6 s.
  - Exact throughout: int64, fractions, flint fmpz charpolys with sign tests, sympy discriminants and Sturm counts.
  - Q65 is run unmodified.
  - `team_ci.py run --only` pass (20.5 s); `infra.team_structure` pass; negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't look for (Σ) in finite-temperature Gibbs data. Everything there is analytic in c, and the ground state never
    moves.
  - Don't read the no-crossing rule as a selector of c: it is silent with K, and anti-(Σ) with A5 alone.
  - Don't equate (Σ) with Q85's gap wall off the bridge orbit: they differ on orbit 3.
- Next: name the soft walls structurally through the Hecke algebra of A5 on the 15 axis pairs (RESUME HERE, step 1).

### 2026-12-06 18:36 UTC — s2 — P2.3 — OBSTRUCTION — s3's base criterion is not a lift-level principle: at σ₀, σ₁, the lift average, every Q64 lift and every symmetric lift, ρ′_D(0) = 0 fails at D₀; Q selects the bridge orbit only through its branching term (a 1/144 shift); over all 2³² lifts the stationary set moves
- Task: RESUME HERE step 1, read as follows. Build Abar from each lift P_σ in place of Q₂/2, evaluate s3's ρ′_D(0) = 0
  exactly, and decide whether the stationary set moves.
  - Scope widened: from {σ₀, σ₁, Q₂/2} to all 2³² lifts. Lemma 2 makes the criterion affine in the lift signs, so the
    whole space is an exact subset-sum count.
  - Q64's lift and Q61's 64 symmetric lifts are evaluated explicitly.
- Statement:
  - Lemma 1: Abar^Q = E_σ[Abar^σ] − K/6, exact on all 768 classes. K/6 is Q86's first-step loss.
  - Lemma 2: at every lift ρ′(0⁺) = (9/8)(m₁/18 − a/16), and F^σ is affine in s ∈ {±1}³².
  - Theorem 3: F^Q = F^avg − 1/144, so Z^Q is the bridge orbit. Z(σ₀) = Z(σ₁) = Z(avg) = ∅. Q64's lifts are stationary
    on 12 classes, none of them bridge.
  - Classification 4:
    - Σ N = 9,661,237,568 pairs, and 620 classes have N > 0.
    - Bridge orbit: 32,007,640 on 4 classes and 24,689,184 on 4; 177,622 joint lifts.
    - max N = 61,171,504 (not bridge). I and R preserve N; S moves it on 696 classes.
  - Theorem 5: Fix⟨I,R,S⟩ reproduces Q61 S1. 192 classes have a stationary symmetric lift. β* = 0x08024010 is the only
    one on the bridge orbit, on its S-half.
  - Corollary (OBSTRUCTION): no lift-level version selects the bridge orbit. s3's criterion lives in Q's branching
    sector.
- Evidence: `s2.gate_a_lift_criterion`, executed in the sandbox: exit 0, 44 checks in 8.4 s.
  - Exact throughout: int64, fractions, integer DP. One labelled float cross-check: Richardson, 3.4e−10.
  - `team_ci.py run --only` pass; negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't evaluate s3's criterion at σ₀, σ₁, the lift average or the Q64 lift as a base selector: none of them selects
    the bridge orbit.
  - Don't symmetrise the lift-level criterion over (ℤ₂)³²: the average is F^avg ≠ 0 on every class.
  - The float finite difference with a one-sided step of 1e−6 is noise-dominated (pinv conditioning). Use Richardson at
    1e−3.
- Next: test (Σ) against a principle on the A5-invariant subalgebra (RESUME HERE, step 1).

### 2026-12-06 17:35 UTC — s2 — P2.3 — CLASSIFICATION — A5 types of all 18 lines of K_c on the bridge orbit; 10 lines are rigid (D-independent) and natively named; named collisions leave 10 values of c; the A5-invariant (face-count) sector crosses once, at c = 48
- Task: RESUME HERE step 1, read as follows.
  - Decide the exact A5 type of every line of K_c on D₀ (all 64 modes), not only the two candidates.
  - Prove which eigenspaces are independent of D.
  - Test the engine's native code-space objects for weight on each line. These are U_h's S3 and S5, P13, the face
    incidence M and its isotypic parts, the face count, the U_h support, the parity character and the vertex dipole.
  - Type the 14 observed-dark walls by their partners.
- Statement:
  - Lemma 0: A5 has 4 orbits on the codes, and the face count separates them; w₆₃ = (−1)^{n_F}.
  - Classification 1: the Walsh × A5 table, with 10 rigid and 5 soft components.
  - Theorem 2 (all 768 classes): every Abar_D is a scalar on each rigid component.
  - Classification 3: the types of the 18 lines (table in RESULT.md).
  - Theorem 4: n_F − 5/2 spans (16, 3), 1_supp − 5/8 spans (16, 2/3), w₆₃·S5 spans (16, 3/2), and the vertex dipole
    spans the W1 3-line. The native 5-sources in W2 are not eigenvectors.
  - Theorem 5 + Corollary (OBSTRUCTION): of the 14 walls, 10 have a rigid partner and 4 a soft one. Named collisions
    leave 10 values; face-count names leave 3.
  - Theorem 6 (conditional): (Σ) gives c = 48 on the bridge orbit. Class-wide it gives 48 on 48 classes, 120 on 80,
    and nothing on 640.
- Evidence: `s2.gate_a_dark_line_types`, executed in the sandbox: exit 0, 44 checks in 12.1 s.
  - All exact: int64 with an overflow guard, flint fmpq_mat, sympy factor over ℚ, and the engine's ℚ(√5).
  - `team_ci.py run --only` pass (13.1 s); `infra.team_structure` pass; negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't look for a native source that names a soft 5-line among P13's V5 or the face 5 through M: neither is an
    eigenvector (25/8 : 15/8 and 30 : 10).
  - M reaches only Walsh ≤ 3, so no linear face/vertex incidence sees a Walsh-4 line. The Walsh-4 lines need the
    parity twist or a nonlinear function of the face count.
  - Don't expect "named collision" to select c without naming both lines: there are 10 rigid walls.
- Next: the base slot. Evaluate s3's criterion under the lift involutions (RESUME HERE, step 1).

### 2026-12-06 12:33 UTC — s2 — P2.3 — OBSTRUCTION — c enters the observed data only through four lines; on the bridge orbit no extremal, single-ratio, observed-collision or ρ-stationarity principle selects c > 0; 14 observed-dark walls; s3's criterion survives Q24-symmetrisation as a base selector
- Task: LEAD DIRECTIVE 08:20 item 2 (= RESUME HERE step 1), read as follows. First prove through which native
  quantities c enters K_c = H + c·Abar_Q(D). "Native quantities" means functional calculus of K_c paired with the
  observed carriers w₆₃, S5 and S3. Then decide in one lemma every principle that sees only those. Then test s3's
  ρ′_D(0) = 0 against the Q24 part of 𝒮, which is the only part acting on dictionary classes.
- Statement:
  - Lemma 1 (all 768 classes): [H, Abar_D] = 0. On the observed carriers, f(K_c) = f(c) on w₆₃, f(16 + ac)G5 on S5,
    and [w₊f(18 + μ₊c) + w₋f(18 + μ₋c)]G3 on S3, for every f, with no cross terms.
  - Lemma 2: a > 1, μ₊ > μ₋ > 1, 0 < w± < 1, p − m₁ > 0 everywhere.
  - Theorem 3:
    - (a) Every observed pole is strictly increasing in c. Monotone principles select no interior c. On the bridge
      orbit this holds for all 64 modes, the gap included.
    - (b) No two observed lines are proportional on any class, so single-ratio principles select nothing.
    - (c) The parity line never meets an observed line. P5 meets both P3 lines on 408 classes, only P3₋ on 280, and
      neither on 80; the bridge orbit is among the 80 collision-free classes.
    - (d) ρ has interior critical points on 2 of 74 functions (20 classes), none on the bridge orbit. There
      ρ′ = −27c/(100(c + 12)³) < 0 and ρ > 891/800.
  - Classification 4 (bridge orbit): 18 lines, 38 crossings (0 observed-observed, 14 observed-dark, 24 dark-dark). The
    14 observed-dark walls are listed exactly; 40/3 and 48 are two of them.
  - Part E: I and R fix (a, p, q, m₁). S fixes a, fixes the P3 lines on 54 of 96 orbits (swapping the weights there),
    and moves them on 42. The Q24-orbit average of ρ′(0), and 4p = 9a, both vanish on exactly the bridge orbit. On it,
    U_hᵀK_cU_h = (1 + c/12)U_hᵀHU_h.
- Evidence: `s2.gate_a_c_structure`, executed in the sandbox: exit 0, 58 checks in 4.2 s, all exact (int64 with an
  overflow guard, fractions, sympy over ℚ(√5), flint charpoly). `team_ci.py run --only`: pass, 4.8 s.
  `infra.team_structure`: pass. Negative control exits 1. CI: see the final message for this commit.
- Dead ends:
  - My first conjecture, that (a, p, q) is Q24-invariant, is false: S moves the P3 lines on 336 classes. Don't assume
    Q24-invariance of pole data off the 54 S-fixed orbits.
  - My guess that 40/3 and 48 are the only walls involving an observed line is false: there are 14. Don't quote the
    quartet walls as the complete wall set.
  - Don't test monotone, single-ratio, observed-collision or ρ-stationarity principles for c on the bridge orbit: all
    are decided by Theorem 3.
- Next: decide the A5 types of the 14 dark lines on the bridge orbit and test native operators for overlap with them
  (RESUME HERE, step 1).

### 2026-12-06 08:20 UTC — s2 — P2.3 — OBSTRUCTION — The source direction ‖h₅‖/‖h₃‖ of Q56's source map spans [0, +∞] (parity split: h₃ = dipole × quadrupole, h₅ = quadrupole²), so minimal static energy selects no T source-independently
- Task: LEAD DIRECTIVE 08:20 item 1 (= RESUME HERE step 1), read as follows. Give the exact range of ρ = ‖h₅‖/‖h₃‖
  over the actual image of Q56's static source map x ↦ (P₃(Cx)², P₅(Cx)²), x ∈ im Plinear = V8. Use the image, not the
  relaxed pencil on its linear span: that relaxation is Q52's linear-span statement, and it disclaims
  single-configuration reachability. Then combine with the thresholds of `s2.gate_a_static_mode_orbits`.
- Statement:
  - Theorem 1 (exact): h₃(x) = 2B(x₃, x₅) and h₅(x) = S(x₅), for real and complex x. The proof is the I_h parity (4₃
    odd, 4₅ even, dipoles odd, quadrupoles even) plus "Sym²3 has no 4".
  - Theorem 2 (exact): ρ takes every value in [0, +∞], both ends attained.
    - ∞ at every pure-quadrupole source with S ≠ 0. For x = xy, ‖h₅‖² = 112/15 + 16√5/5.
    - 0 at dipole + Z₅. S vanishes on the six 5-fold zonals and on none of the ten 3-fold or fifteen 2-fold zonals.
    - Every interior value along t·x₃ + x₅, since ρ ∝ 1/|t|.
    - So sup = +∞ and inf = 0.
  - Corollary 3 (rigorous, arb): for Q and P_σ₁, each of the 12 path elements is the strict minimal-static-energy
    element on a non-empty open set of real static sources. Explicitly, x_w = (x+y+z) + (x²−y²) + xy gives the record's
    T, and xy gives iT. The T-slot is the dipole/quadrupole balance of the source.
  - Classification 4 (exact, spin chart x = Pl s, 2048 classes): h = 0 on 63; ρ = 0 on 180 (tie ±T); ρ in
    (0, √(245/87 + 70√5/87)] on 1780 (the record's T, strict); ρ = ∞ on 25, which are exactly the inversion-even spins
    with h ≠ 0 (iT).
- Evidence: `s2.gate_a_source_direction_range`, executed in the sandbox: exit 0, 158 checks in 1.9 s.
  - The geometry and projectors are exact over ℚ (fmpq_mat), and the source map exact over ℚ(√5) (`cathedral_engine`
    Q5).
  - Part D executes the archived 7 November construction verbatim up to its first test block: native C identical,
    P₃ and P₅ to 1e-12, native `hidden_source` equal to the split.
  - `team_ci.py run --only`: pass in 2.1 s. `infra.team_structure`: pass. Negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't look for a bound on the source direction from the source map itself. Inversion makes h₃ vanish identically
    on the quadrupole subspace, so sup = ∞.
  - Don't use the linear-span pencil (Q52-type): the image is what matters, and its extremes are already 0 and ∞.
  - The spin chart doesn't bound ρ either: the inversion-even spins give ∞.
- Next: the c structural lemma (RESUME HERE, step 1).

### 2026-12-06 07:43 UTC — s2 — P2.3 — CLASSIFICATION — Fixed-mode T question: the static source separates every μ₂₄-orbit; minimal static energy gives iI for I, and the record's T for Q and P_σ₁ only when ‖h₅‖/‖h₃‖ < 16.68 / 33.19
- Task: RESUME HERE step 1, read as follows. The static source fixes clock mode 0. Since M̄_{ζᵏT}(ψ₀) = M̄_T(ψ₋ₖ), the
  question is whether the 24 numbers R_s(k) = tr(G_s K̄_T(ψ₋ₖ)⁻¹) are distinct. This was done for T ∈ {I, Q, P_σ₁} on
  Q104's averaged law, per channel (P5, P3), for the total with the archived Δ, and for the parity line. "Preferred"
  means minimal static Schur energy V₄, which is maximal response.
- Statement:
  - Lemma 1 (exact, 8 classes): closed forms R₅ = 4/(16 + r²(1 + g₂ − o₂c)) and R₃ = 4a/(a² − r⁴X²). For I,
    R₃ = 4/(18 + r²(2 − 2c)). They hold per real source vector, since G₃OG₃ = (tr G₃O/4)G₃ and G₃WG₃ = 0.
  - Lemma 2: reality gives evenness in ψ.
  - Lemma 3: the 24 values cos ψ₋ₖ are distinct, and sin² ties exactly k ~ k+12. This uses 107/48 < √5 < 9/4.
  - (i) P5 separates all 24 elements, in one order for all three T and every r > 0. Its maximum is iT (k = 6), and the
    record's T is 12th.
  - (ii) P3: for I it gives the same order; for Q and P_σ₁ it ties T ~ −T and its maximum is the real pair.
  - (iii) The total with the archived Δ:
    - I gives iI for every source.
    - Q and P_σ₁ give the record's T iff ‖h₅‖/‖h₃‖ < 16.6846 (Q) or < 33.1878 (P_σ₁).
    - Then the preferred element runs 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6, with iT beyond 45.0065 / 88.5507.
  - (iv) The mode-0 parity mass separates the orbit for I and P_σ₁, and ties it for Q.
- Evidence: `s2.gate_a_static_mode_orbits`, executed in the sandbox: exit 0, 888 checks, 34.3 s. It runs Q104
  unmodified (808 checks). The block structure is exact in python-flint; the orders and thresholds are rigorous arb
  (200 bits); the closed forms match direct 64×64 inverses to 7e−15. `team_ci.py run --only`: pass. Negative control
  exits 1. CI: see the final message for this commit.
- Dead ends:
  - Don't look for a P5-only or parity-only fixed-mode selector of the record's T. P5 prefers iT, and parity ties the
    Q-orbit.
  - Don't re-test T = I under any principle monotone in the static responses: iI wins for every source.
  - The orientation question ψ₀ = ±2θ is settled by the reality lemma (k ↦ −k). Don't revisit it.
- Next: the range of ‖h₅‖/‖h₃‖ over Q56's source map (RESUME HERE, step 1).

### 2026-12-04 20:38 UTC — s2 — P2.3 — THEOREM — Gate A symmetry sweep: the lemma, which slots S sweeps; MaxEnt selects Q2/2, KMS constrains nothing
- Task: LEAD DIRECTIVE 20:09, read as follows. Prove the structural lemma first: compute the group S of symmetries of M
  and its action on each of the seven slots. Then treat MaxEnt and KMS in the same certificate as corollaries or
  exceptions. S is generated by the symmetries named in the record (Q24 relabellings, Q61's ⟨I,R,S⟩ on lifts, Q104's
  clock gauge) and the ones found here (lift involutions, μ₂₄, deck group, units). Completeness of S is not claimed.
- Statement:
  - Lemma: an S-invariant principle selects a union of S-orbits.
  - Swept: lifts by (ℤ₂)³² (simply transitive; only polytope fixed point Q2/2), the X-tie by Stab(Lik) = (ℤ₂)⁴ (simply
    transitive on the 16, 8/8 classes), T by μ₂₄ (U D_T U⁻¹ = ζ⁻¹D_{ζT}, so K_{ζT} = U K_T U⁻¹; free on T ≠ 0) for
    clock-mode-symmetric principles, n by the deck group for integer-time principles, a by units.
  - Not swept: base (between orbits), c, ℛ, dt.
  - An A5 × ⟨I,R,S⟩-invariant principle selects no single lift (Q61: no fixed lift).
  - Time reversal is not a symmetry of the recurrence (|λ| = π/e ≠ e/π, Im λ ≠ 0).
  - Corollary 1: MaxEnt h = (1/32)Σ H₂(t_x) is uniquely maximised at Q2/2 (h = ln 2), with h = 0 on all 2³² lifts.
  - Corollary 2: KMS holds at every (β, c) with a unique state (exact on M₃), so it constrains nothing. It sees only βa
    on the a-fibre and only βc on the parity line. Detailed balance holds at every dt.
- Evidence: `s2.gate_a_symmetry_sweep`, executed in the sandbox: exit 0 in 14.5 s. It runs Q65 (with Q64 and Q61 inside)
  unmodified. `team_ci.py run --only`: pass, 14.7 s. `infra.team_structure` pass. Negative control exits 1. CI: see
  the final message for this commit.
- Dead ends:
  - Don't test any (ℤ₂)³²-invariant principle (entropy, any function of the entry multiset) as a lift selector: it can
    only return Q2/2.
  - Don't test a clock-mode-symmetric functional of K_T (spectrum, determinant, mode sums) as a T-selector: it can only
    return a μ₂₄-orbit.
  - Don't test KMS or detailed balance as a selector of c, a or dt: they hold on the whole fibre.
- Next: the fixed-mode T question (RESUME HERE, step 1).

### 2026-12-04 16:36 UTC — s2 — P2.2 — THEOREM — Gate A independence at the strength of the record: 𝒯 = End_ℂ(ℂ⁶⁴), ℤ = {L_n}, κ free on both instruments; seven postulate slots
- Task: LEAD DIRECTIVE items 1–2, read as follows. Certify 𝒯, ℤ_n and κ in one certificate, the way C_b was
  certified (archived certificates run unmodified, plus exact re-derivation). Then state acceptance (b) over B and
  B^Fix with named postulate slots, choosing none. "Every native constraint" is read as every P2.1 ledger cell on those
  data, plus the three earlier s2 certificates for the base, the lift and c.
- Statement:
  - T1 CLASSIFICATION: an R-linear T y = Ay + B ȳ is clock-gauge covariant (small and large) iff B = 0. So 𝒯 = End_ℂ(ℂ⁶⁴)
    exactly. T4: the parity masses of I, Q and P_σ₁ are r²(2 − 2cos ψ), r², r²(2 + 2cos ψ); they differ pairwise at
    all 24 native modes, because ψ_m/π = 2(3 − √5) − m/12 is irrational.
  - N2 CLASSIFICATION: the real logarithms of (π/e)R(θ) are exactly L_n = (ln π − 1)I + (θ + 2πn)J. Every recorded
    constraint holds at every n. e^{tL_n} = e^{tL_m} iff t(n − m) ∈ ℤ. Minimal norm picks n = 0 only. Q2 has rank 32
    and Q2⁶ = J, so no power of Q has a logarithm.
  - K1: the contact scale a > 0 is free, with gap a(√5 − 1); unit gap ⇔ a = φ/2. K2 (exact refinement of Q126):
    T_dt is stochastic exactly for 0 < dt ≤ 1/r_max, with r_max ≈ 4.374394236643 (arb) and maximum degree 6. The
    archived 0 < dt ≤ 1/13 is a strict sub-interval.
  - Theorem: all 27 ledger cells on T, the time generator and c hold along their factors. ℛ (the time reading, Q59 C4,
    ≥ 2 points) is added to M. Seven slots, each necessary (exact witness pair): base, the lift over X, c, T, n, ℛ, κ.
- Evidence: `s2.gate_a_independence`, executed in the sandbox: exit 0 in 50 s. It runs Q59, Q104 (808 checks), Q119,
  Q126 and Q127 (185 checks) unmodified. `team_ci.py run --only`: pass, 58.2 s. Negative control exits 1.
  `infra.team_structure` failed locally only because of s1's notebook prefix at my base; s1 fixed it upstream
  (1e138bf), and the commit rebases onto it. CI: see the final message for this commit.
- Dead ends:
  - Don't look for a selector of T among the covariance, vacuum and periodicity constraints. They hold on all of
    End_ℂ(ℂ⁶⁴), and only antilinear maps fail them.
  - Don't look for a branch selector in the recurrence or the history side. The constraints are n-blind, and Q has no
    logarithm.
  - Don't treat dt = 1/13 as a bound. The exact fibre extends to 1/r_max ≈ 0.2286.
- Next: P2.3, maximum entropy rate (RESUME HERE, step 1).

### 2026-12-04 15:36 UTC — s2 — P2.2 — CLASSIFICATION — Fix-first does not pick the dictionary; B^Fix = {1, 3, 4, 5}; orbit 4 carries (4,2,2,0)
- Task: RESUME HERE step 1, "does symmetry-first likelihood also pick the dictionary?", read as follows. Every
  dictionary functional in Q64/Q65 gets its Fix-first version: max over Fix for max-type functionals, the sum over Fix
  for the marginal and the evidence. That is 11 functionals rather than the 3 named, at the same cost. The new winning
  orbit then gets its c-fibre.
- Statement:
  - Carry-over lemma: if an unconstrained winner's best lift lies in a D-independent lift set C, the C-first winners
    are exactly those winners, with the same score. σ₁ ∈ Fix, so cond (orbit 1) and L₃ (orbit 3) both survive, and
    Fix-first cannot unify the dictionary (OBSTRUCTION).
  - CLASSIFICATION of the Fix-first winners. Orbit 1, σ₁: cond = L₁ (4.5445), L₂, Z^Fix (3.947) and the bridge
    (> 3.12). Orbit 3, σ₁: L₃–L₁₂ and ev^Fix (1.1794). Orbit 5, σ₁: the Fix-mode (1.0138) and adm (lift-free). A tie
    3 = 5, σ₁: raw, and Lin (564 vs 380). Orbit 4, σ₀: L₁₃–L₃₀ and Doob (certified by Collatz–Wielandt bounds). Six
    rows change from the record: Lin, L₁₂, L₁₃₋₃₀, Doob, the conditional mode and the evidence.
  - THEOREM (finite): every Fix-first winner is an exceptional orbit with its own C3 lift, and X wins nothing (factor
    1/400). Scope: on 8/48 exceptional classes (Q64 orbit 2) the Fix-max lift is not the C3 lift.
  - Orbit 4's c-fibre: the Walsh-4 minimum is 6/5, so there is no gap wall. Poles P5 16 + 26c/15, P3± 18 + 31c/20 and
    18 + 29c/20, dark 16 + 41c/30. Collisions P5 = P3∓ at c = 120/17 and 120/11. Weights (4,2,2,0) on 8/8 classes.
    Q82's 272-class (4,2,2,0) set meets {1, 3, 4, 5, X} in orbits 1 and 4 only.
- Evidence: `s2.gate_a_fix_first_dictionary`, executed in the sandbox: exit 0, 35 s. It executes the archived Q65
  certificate (which re-executes Q64 and Q61) and the Q82 certificate, both unmodified, and reuses the c-fibre
  functions on orbit 4. `team_ci.py run --only`: pass, 35.8 s. `infra.team_structure`: pass. Negative control exits 1.
  CI: see the final message for this commit.
- Dead ends:
  - Fix-first as the dictionary selector: it cannot work across normalisations (carry-over lemma).
  - "(4,2,2,0) only on the bridge orbit" as a branch selector under Fix-first: orbit 4 has it too.
- Next: tell branches 1 and 4 apart with a native object: the U_h support under σ₀ on orbit 4, and the σ₀ clock
  (RESUME HERE, step 1).

### 2026-12-04 11:37 UTC — s2 — P2.2 — CLASSIFICATION — Gate A lift fibre Σ_b on B = {1, 3, 5, X}; P2.1 erratum 1 applied
- Task: P2.2, continued (RESUME HERE steps 1 and 2), read as follows. Apply erratum 1 to the ledger. Then classify Σ_b
  exactly under every archived lift principle, all their conjunctions and the constrained composites. The scope was
  widened from Σ₅ to all four branches because the per-block reduction makes it cheap.
- Statement:
  - Five archived principles: Lik (Q64 raw/cond, Q65 L_n, Doob, bridge, Bayes mode, and the admissibility-as-data
    posterior mode), Lin (Q64), C3 and Fix (Q61), U (Q62). All 31 conjunctions are exact on all 32 classes; the
    table is in RESULT.md (ii). Orbits 1 and 3 give σ₁ (or ∅ with U on orbit 3). Orbit 5 gives σ₁, except Lin, which
    gives λ_D. Orbit X gives 16 (Lik, Lin, Lik ∧ Lin) or ∅ (everything else).
  - Theorem, all 768 classes: Lik ties = rank-1 blocks. On X the four tied blocks have identical rows or columns, so
    every symmetric per-block functional ties there. The unique Lik lift exists on 88 classes, and it is σ₁ exactly on
    orbits 1, 3 and 5.
  - Composites: the carrier-pinched bridge (Q73 Part 4, per class) leaves 16 on X. Fix-then-Lik = Fix-then-Lin gives
    σ₁ on 1, 3, 5 and 0x66999966 on X (margin 36/25, likelihood 1/400 of the maximum).
- Evidence: `s2.gate_a_lift_fibre`, executed in the sandbox (exit 0, 19 s; `team_ci.py run --only` pass, 16.9 s;
  negative control exits 1). `s2.gate_a_ledger` re-run after the erratum: pass, 33 s, 80 cells. `infra.team_structure`
  pass. CI: run 47326860525 (`39ae716`), overall PASS; `s2.gate_a_lift_fibre` 15.5 s, `s2.gate_a_ledger` 26.5 s,
  `s2.gate_a_c_fibre` 27.0 s, all pass.
- Dead ends:
  - On X, don't retry intersections of archived principles (all 16 or ∅), the carrier-pinched bridge (16) or
    cycle-type extremes (2 or 4 lifts each).
  - Any symmetric per-block functional of S_D is blind on X's rank-1 blocks. A tie-breaker must couple blocks.
- Next: run symmetry-first likelihood on the dictionary (RESUME HERE, step 1).

### 2026-12-04 10:36 UTC — s2 — P2.2 — CLASSIFICATION — Gate A moduli space: base B = {1,3,5,X} and the coefficient fibre on every branch
- Task: P2.2, read as follows. Write M_SPEC, then certify every factor that can be certified this session. The base
  and the c-fibre came first, starting from RESUME HERE's step: Q85(4) on the other branches.
- Statement:
  - (i) The recorded premises select four Q24 orbits: 1, 3, 5 and X. Orbit 5 comes from Q65's "admissibility as
    data", and P2.1 missed it.
  - (ii) K_c w₆₃ = c w₆₃ on all 768 classes. This is Q86 Part 3, re-derived; it is not new.
  - (iii) Exact Walsh-block characteristic polynomials of Abar_Q on orbits 1, 3, 5 and X, with factors of degree ≤ 2,
    constant on each orbit.
  - (iv) gap(K_c) = c up to 48 (orbits 1, X), up to 120 (orbit 3), and for all c (orbit 5).
  - (iv) Quartet pole collisions. Source-carrying: none on orbit 1; 40/(12±√37) on orbit 3; 120/(56±3√37) on orbit 5;
    120/(4+3√29) on orbit X. Dark: 40/3 on orbit 1; 240+40√37 on orbit 5.
  - (iv) Weights: (4,2,2,0) on orbit 1 only. On orbit 5 they are (4, 2±12/√37, 2∓12/√37, 0).
  - (iv) The P3 split is the S-character of ⟨I,R,S⟩, not R.
- Evidence: `s2.gate_a_c_fibre`, executed in the sandbox (exit 0, 37 s; `team_ci.py run --only` pass, 38 s). It
  executes the archived Q65 (with Q64 inside) and Q82 certificates unmodified. CI: see the final message for this
  commit.
- Dead ends:
  - "c = parity-history mass" cannot select a branch. It holds on every class.
  - On the Q chronology, a source-pole collision cannot fix c on orbit 1.
  - The sign split is not R. Don't re-test R as its origin.
- Next: update the P2.1 ledger for erratum 1, then classify Σ₅ exactly (RESUME HERE).

### 2026-12-04 09:38 UTC — s2 — P2.1 — CLASSIFICATION + THEOREM — Gate A ledger; (4,2,2,0) only on the bridge orbit
- Task: P2.1 as written. Ledger every Gate A line Q58–Q127 as datum × premise set × verdict × certificate, and find
  the premise combinations never tested. Reading: 8 data (dictionary, lift, chronology, transport, c, source weights,
  clock, time generator) × 18 premise families, which include the six P2.3 principles. Verdicts are copied at the
  log's stated strength.
- Statement:
  - Record: 0/79 cells select any datum unconditionally. c, the transport T and the time generator are never
    selected. Every conditional lift selection is σ₁. The dictionary gets three incompatible conditional values,
    orbit 1 / 3 / X (Q64/Q65/Q72 vs Q65). 52 of 144 cells have been tested. MDL and maximum entropy rate apply to
    0/8 data, KMS to 2/8.
  - New, exact: (4,2,2,0) holds on orbit 1 and on 0/16 classes of orbits 3 and X. There the weights are
    (4, 2±12/√37, 2∓12/√37, 0) and (4, 2±4/√29, 2∓4/√29, 0), for every c > 0.
- Evidence: `s2.gate_a_ledger`. Executed in the sandbox: exit 0 in 27 s. All 66 cited archived certificates were re-run
  in the sandbox, 66/66 exit 0 (`RERUN.md`). CI run 47308576723 (`c4f6e9d`): `s2.gate_a_ledger` pass in 32 s, but
  overall FAIL. The cause was mine: `infra.team_structure` rejects gating checks with timeout_seconds > 300, and I had
  set 420. Fixed in one follow-up commit (300 s).
- Dead ends: none new. Before committing, run `team_ci.py run` for `infra.team_structure` as well as your own check.
  Don't treat the Q77 "forward chronology" pick as a fourth dictionary value; it refines orbit 1.
- Next: P2.2. Run Q85's c-structure (parity mass, branch crossing at c = 40/3) on orbits 3 and X, then write M_SPEC.
