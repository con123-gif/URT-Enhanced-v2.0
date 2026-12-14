# Orbit 1 is γ-blind for every lift because, and exactly because, its pair-local sector overlaps are balanced: every lift is an involutive controlled flip after σ₀, γ acts on each pair-local overlap as the bit-0 sector swap, and the swap-difference vanishes for all 2³² lifts iff (Q) pp = mm off the diagonal and (L) the rows of mp − pm sum to zero. (Q) holds exactly on Q65's orbit 1, and there (L) holds pair by pair

- Problem: P2.2, the dictionary slot of M (LEAD DIRECTIVE 2026-12-14 04:08 and 08:08: one session on orbit 1's total blindness, the trace identity, from the per-pair blocks)
- Lane: s2
- Type: THEOREM (the identity decided: an exact equivalence for every class), with a CLASSIFICATION of the 768 classes and recorded dead ends
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-14, `certificate.py`
  - exit 0, 24 checks in 8.8 s.
  - `--negative-control` puts the inner element I in place of γ. The sector-swap check then fails, and the run exits 1.
  - `team_ci.py run --only s2.gate_a_orbit1_sector_balance` passes (7.3 s), and so does `infra.team_structure`.
  - Team CI: run 49245923915 on 6d155749a, pass (13.21 s).
- Check: `s2.gate_a_orbit1_sector_balance`

## Reading of the task

The directive asks for one thing: decide the identity Tr(P_s E_β H3_D E_β P_sᵀ H3_D) = Tr(P_s H3_D P_sᵀ H3_D) for all β on
orbit 1 from the per-pair blocks T_ij(b, b′), and check whether it is equivalent to a property of S_D or of the frames.
`s2.gate_a_outer_class_lift_slot` (Part C) computed that the identity holds for all 2³² lifts exactly on orbit 1, but
gave no reason. I read "decide" as: find the exact condition on the per-pair blocks that is equivalent to the identity,
prove the equivalence for every class, and then find which part of it singles out orbit 1. No new premise enters.

Notation is that of `s2.gate_a_outer_class_lift_slot`:
- O_D(β) = Tr(P_{s_β} X_D P_{s_β}ᵀ X_D) for X = H3 (the 4₃ part of the hidden carrier) or P8 = H3 + H5.
- γ is any outer element of N; H3_{γD} = K H3_D K with K = diag((−1)^|h|), and H5_{γD} = H5_D.
- Orbit 1 is Q65's orbit 1, engine Q24 orbit 5, 8 classes. x_i = (−1)^{β_i}.

## Statement

**Part A (factorisation).** Every lift is s_β = f_β ∘ σ₀ with f_β(y) = y ⊕ β_{y>>1}. Here f_β is an involution: it flips
the new bit 0 of the image under control of the image's top five bits, which are the lift-pair label i (σ₀(h) >> 1 =
h mod 32). So O_D(β) = Σ_{y,y′} A[f_β y, f_β y′] B[y, y′], with A = X_D and B = σ₀·X_D, the σ₀-transport of X_D.

**Part B (the sector form).** Split each image pair {2i, 2i + 1} into the two bit-0 Walsh sectors |+⟩ and |−⟩ (X|±⟩ =
±|±⟩). For a pair of lift pairs (i, j), let a^{uv}_ij = ⟨u|A_ij|v⟩ and b^{uv}_ij = ⟨u|B_ij|v⟩ (u, v ∈ {+, −}), where A_ij is
the 2 × 2 block of A on the pairs i and j. Write pp = a^{++}b^{++}, mm = a^{−−}b^{−−}, mp = a^{−+}b^{−+} and
pm = a^{+−}b^{+−} (entrywise, 32 × 32). Then, exactly:
- 4 O_D(x) = Σ_{i,j} [pp + x_i mp + x_j pm + x_i x_j mm]_ij (with unnormalised |±⟩ = (1, ±1)).
- **γ acts on every pair-local overlap as the sector swap**: pp ↔ mm and pm ↔ mp, on all 768 classes. The reason is that
  K = (parity of the top five bits) ⊗ Z₀. The first factor is a sign per pair, which cancels in every product, and Z₀
  exchanges |+⟩ and |−⟩. The σ₀-transport commutes with K, so A and B are twisted alike.

**Part C (THEOREM: the identity decided).** For every class D:
- 4 (O_D − O_{γD})(x) = Σ_{i≠j} [(1 − x_i x_j)(pp − mm)_ij + (x_i − x_j)(mp − pm)_ij]. The diagonal i = j drops out.
- Its multilinear coefficients are: constant Σ_{i≠j}(pp − mm)_ij; linear in x_i, 2 Σ_j (mp − pm)_ij; quadratic in
  x_i x_j, −2 (pp − mm)_ij. On all 768 classes these equal, coefficient by coefficient, the γ-differences of the
  expansion of `s2.gate_a_outer_class_lift_slot` (recomputed here the same way).
- **Hence O_D = O_{γD} on all 2³² lifts if and only if (Q) (pp − mm)_ij = 0 for all i ≠ j, and (L) Σ_j (mp − pm)_ij = 0
  for every i.** Equivalently, in the per-pair blocks of the directive: O_D − O_{γD} = 4 Σ_{i∈S, j∉S} w_ij with
  w_ij = T_ij(1, 0) and S = {i : β_i = 1}, a directed cut. A directed cut vanishes on every S exactly when w is a
  circulation (antisymmetric off the diagonal, with zero row sums).
- In words: the lift slot reads D and γ·D only through the pair-local overlaps of the carrier with its σ₀-transport.
  γ swaps the even and odd bit-0 sectors of each overlap. So "blind for every lift" is "sector-balanced off the
  diagonal" (Q), up to a divergence-free remainder (L).

**Part D (CLASSIFICATION, all 768 classes).**
- **(Q) alone holds exactly on the 8 classes of orbit 1.** On orbit 1, (L) holds in the strong form mp = pm pair by pair.
  So every pair-local overlap vector there is γ-fixed, and w ≡ 0 off the diagonal.
- No class carries a non-zero circulation. w = 0 off the diagonal holds exactly on orbit 1.
- The balance on orbit 1 is a cancellation, not a zero: none of the four sector products vanishes off the diagonal.
- (L) holds on 168 classes, the constant term agrees on 368, and pairwise mp = pm holds on 8 (orbit 1).
- The first differing order of `s2.gate_a_outer_class_lift_slot` is re-derived from the sector data: constant 400
  (Σ(pp − mm) ≠ 0), linear 200 ((L) fails), quadratic only 160 ((Q) fails, (L) holds), never 8 (orbit 1).
- **X = P8.** H5 is blind on every class. The H3–H5 cross term is γ-blind on every lift exactly on orbit 1. So P8 is
  blind exactly on orbit 1, as found before.

**Part E (dead ends, exact).**
- **σ₀ does not implement γ.** The tempting mechanism is σ₀·H3_D = K H3_D K. Since f_β is an involution, that would give
  blindness for every lift by the change of variables z = f_β(y). It fails on all 768 classes, and σ₀ transports into N
  on none. Orbit 1's blindness is not a global symmetry of the carrier.
- **No pair-local signed symmetry realises γ.** On all 768 classes, K H3_D K ≠ Λ H3_D Λ and K H3_D K ≠ Λ X₀ H3_D X₀ Λ
  for every sign Λ that is constant on lift pairs. Either relation would commute with every f_β and force blindness by
  a change of variables. So the balance on orbit 1 is a genuine cancellation between the even and odd sectors, not a
  symmetry of the carrier.
- No entrywise support disjointness: (X₀A) ∘ B is non-zero off the pair blocks on every class.
- **Walsh support.** In history coordinates H3_D lives on exactly 10 of the 20 weight-3 Walsh characters, one from each
  complementary pair. γ replaces that set by its complement. Over the 768 classes H3_D takes only 12 distinct supports.
  σ₀ carries the support onto the γ-support exactly on 128 classes: 16 whole Q24 orbits, a union of S_D-fibres, 4 of them
  self-paired (engine 5 = orbit 1, 14, 54, 61). This is necessary for blindness on this space, but not sufficient: 120 of
  these classes are not blind.

## Consequence for M

- **The trace identity is decided, and its content is now local.** Orbit 1's total blindness is not an accident of
  2³² cases. It is one structural condition: the overlap of the hidden 4₃ carrier with its σ₀-transport is
  sector-balanced, pp = mm, on every pair of distinct lift pairs. The γ-difference of every lift is a directed cut of
  the mixed blocks, and on orbit 1 every mixed block vanishes.
- **(Γ) restated.** The candidate premise (Γ) of `s2.gate_a_outer_class_lift_slot` ("no lift's carrier overlap
  distinguishes D from γ·D") is equivalent to (Q) ∧ (L), and on the 768 classes to (Q) alone. It remains a premise
  tied to one functional form. It is not derived, and no principle is adopted here.
- **What it is not.** It is not "σ₀ acts on the carrier as the outer class does" (refuted). It is not a pair-local
  signed symmetry (refuted). It is not a support property (the support swap is shared by 15 other orbits). So a native
  reason for (Γ) has to explain a cancellation between the even and odd sectors of the new bit, pair by pair.
- **Not a property of S_D alone, in the form tested.** The blind set (orbit 1) is a union of S_D-fibres, so it is
  trivially a set of S_D values. But the nearest natural S_D-level condition found, the support swap, is a union of
  S_D-fibres too and is 16 times larger. The frames were not tested.

## Proof / construction

Part A is a one-line computation from the engine's formula s_β(h) = (2h mod 64) | (h₅ ⊕ β_{h mod 32}). Part B follows
because X is diagonal in the |±⟩ basis (X^b contributes (±1)^b per sector) and the Frobenius product splits into the four
sector products. Part C expands Part B and its γ-image (Part B, swap). The i = j terms cancel because x_i² = 1. The
coefficients come from the uniqueness of the multilinear form, using pp, mm symmetric and pm = mpᵀ (A, B symmetric).
For the cut form: x_i x_j = −1 exactly when i, j lie on different sides of S, and T_ji(0, 1) = T_ij(1, 0) by symmetry.
A directed cut f(S) = Σ_{i∈S, j∉S} w_ij has multilinear form Σ_i r_i z_i − Σ_{i<j}(w_ij + w_ji) z_i z_j, so it vanishes on
every S exactly when w is antisymmetric with zero row sums.

`certificate.py`, run from this folder:
- N and γ are rebuilt as in `s2.gate_a_outer_class_lift_slot`. The carriers are the engine's exact `carrier_projectors`
  × 60, pulled back by `dictionary_index`.
- Part A: the factorisation and the involution property, on 40 lifts (all one-bit lifts included), plus the per-bit
  formula.
- Part B: the sector form against direct traces (7 classes including B, 40 lifts), and the sector swap on all 768 classes.
- Part C: the coefficient identity on all 768 classes (constant, 32 linear, 496 quadratic), against the old expansion.
  Then blind ⟺ (Q) ∧ (L) as sets, and the directed-cut form on 7 classes × 40 lifts.
- Parts D–F: exact integer counts. S_D-fibres come from the engine's `twirled_chronologies`, and Walsh supports from the
  64 × 64 Walsh–Hadamard matrix.

## Scope (the hypotheses this holds under)

- Carriers: the engine's exact P8, H3, H5, pulled back by the signed dictionary (Q61/Q62's convention), as in the
  lift-slot result.
- Lifts: the 2³² one-step successor lifts s_β (`sigma_lift`). Parts A–C hold for any symmetric carrier and any γ with
  H3_{γD} = K H3_D K. Part D's counts are for the 768 classes.
- Functional: the quadratic overlap Tr(P_s X_D P_sᵀ X_D) only. Multi-step lifts, higher traces and other native operators
  are not tested.
- (Q), (L) and (Γ) are characterisations, not principles. No measured value enters. δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_outer_class_lift_slot` (12-14 03:38) | O_D = O_{γD} on all lifts exactly on orbit 1; first differing order 400/200/160/8; K P_s K = P_s E_β | pending review | its coefficient expansion is recomputed here and matched coefficient by coefficient; its counts are re-derived |
| `s2.gate_a_conditioning_fibre_audit` (12-13 23:35) | γ-stable orbits, S_D-fibres, P8_D separates D from γ·D | pending review | N, γ and the fibres are rebuilt the same way |
| `s2.gate_a_chronology_automorphisms` (12-13 22:45) | fibres of D ↦ S_D | pending review | fibres used to name self-paired orbits |
| Q62 (`research_archive/2026-11-12_q62_lift_carrier/`) | signed-digit lifts are {σ₀, σ₁} | archived, record | context only |
| Q82 (`research_archive/2026-11-13_q82_oriented_source_weights/`, via the engine WORKING_NOTE) | (4,2,2,0) quartet weights on orbit 1 | archived, record | not used; a different functional on the same orbit |

I searched `claude_team/`, `research_archive/` and `docs/` for "sector balance", "sector swap", "controlled flip",
"pair-local", "f_beta" and "orbit 1 … blind". Apart from s2's own lift-slot result, there were only incidental matches
(an unrelated "pair-local source" in an external bot report, and code variable names). No record decomposes the lift
overlap into bit-0 sectors or gives a reason for orbit 1's blindness.

## What stays open

- **Why (Q) holds on orbit 1.** The identity is decided and localised. The pair-local balance pp = mm itself is
  computed, not derived from a symmetry of orbit 1. This is the blocking step. Refuted here, on all 768 classes:
  - σ₀ implementing γ;
  - a pair-local signed symmetry (Λ, or Λ X₀) realising γ;
  - entrywise support disjointness;
  - the support swap (necessary, not sufficient).

  The next concrete attempt is to write (Q) in the Walsh domain. Each sector product is a convolution of two Walsh
  matrices supported on 10 characters each (the support 𝒮_D and its shift 𝒮_D + 1). So (Q) becomes a finite identity
  in the 10 × 10 Walsh blocks of H3_D and the shift S ↦ S + 1, that is, in D's signed axis data. Then decide whether
  that identity is equivalent to a property of the dictionary's signed six-cycle (its sign pattern along the shift),
  which is what the frames encode.
- The frames (the "property of the frames" in the directive) were not tested against (Q).
- Multi-step lifts and higher traces, as before.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is used or compared.
