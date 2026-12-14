# The outer class acts on the hidden 4₃ carrier as the parity sign. So the two signed-permutation lifts σ₀, σ₁ cannot see it, but the lift slot as a whole can: Tr(P_s X_D P_sᵀ X_D) is γ-blind for all 2³² lifts exactly on Q65's orbit 1, and the lift-free transfer overlap Tr(Q X_D Qᵀ X_D) separates D from γ·D on 400 classes, none of them on a self-paired orbit

- Problem: P2.2, the dictionary slot of M (s2 RESUME Next 1 of 2026-12-13 23:35: is the lift–carrier overlap γ-blind for every lift, and why?)
- Lane: s2
- Type: CLASSIFICATION (all 768 classes × all 2³² lifts, exhaustive through an exact quadratic expansion) with a THEOREM (Part B) inside
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-14, `certificate.py`
  - exit 0, 30 checks in 23.9 s.
  - `--negative-control` puts the inner element I in place of γ. Then every overlap is blind, and the run exits 1 at
    the Part C count.
  - `team_ci.py run --only s2.gate_a_outer_class_lift_slot` passes (23.9 s).
  - Team CI: see the notebook entry.
- Check: `s2.gate_a_outer_class_lift_slot`

## Reading of the task

RESUME Next 1 of 23:35 asked: is Tr(P_s H3_D P_sᵀ H3_D) γ-blind for every lift s of the 2³²? Check first whether the
functional factorises over the 32 URT bit pairs. The open uncertainty was that only σ₀ and σ₁ had been tested, with no
structural reason for their blindness. The anti-grind rule asks for the structural argument rather than more cases, so I
read the task as two questions: why are σ₀ and σ₁ blind, and what does the whole lift slot see?

- The factorisation exists. The lift s_β moves only the pair {i, i + 32} by the bit β_i: s(i + 32e) = 2i + (e ⊕ β_i).
  So every term of the overlap reads at most two bits, and the overlap is a quadratic pseudo-Boolean function of β. Its
  1 + 32 + 496 multilinear coefficients decide all 2³² lifts at once, exactly, because the multilinear form is unique.
- No new premise enters. No principle is adopted.

Notation is that of `s2.gate_a_conditioning_fibre_audit`:
- N is the set of 240 signed axis permutations that normalise the A5 code action. Its inner half is A5 × ⟨I⟩, and γ is
  any outer element.
- P8 = proj im U_h = H3 + H5 (the 4₃ and 4₅ parts), the engine's exact `carrier_projectors`, in code coordinates.
- X_D = X[idx_D, idx_D] is the carrier in history coordinates, for X = P8, H3, H5.
- B = {1, 3, 5, X} in Q65's names; engine Q24 orbits 5, 57, 82, 10.
- "Self-paired" means a Q24 orbit that is a union of fibres of D ↦ S_D. There are 16.

## Statement

**Part A (the mechanism, exact).**
- For every one of the 120 outer elements q of N, q⁻¹ H3 q = K H3 K. Here K = diag((−1)^|c|) is the code-parity sign.
  All 120 inner elements fix H3, and all 240 fix H5.
- In history coordinates, on all 768 classes: **H3_{γD} = K H3_D K** with K = diag((−1)^|h|), the same K for every D.
  Also H5_{γD} = H5_D, so P8_{γD} = K H3_D K + H5_D.
- For every lift, |s_β(h)| ≡ |h| + β_{h mod 32} (mod 2). Hence **K P_s K = P_s E_β**, with E_β = diag((−1)^{β_{h mod 32}}).

**Part B (THEOREM: why σ₀ and σ₁ are blind).**
- H3 lies in Walsh degree 3 and H5 in Walsh degree 2.
- Every signed axis permutation Π preserves Walsh degree and satisfies KΠK = ±Π. So Tr(Π P8 Πᵀ P8) has no H3–H5 cross
  term, and its H3 and H5 terms are both γ-blind.
- **Tr(Π P8 Πᵀ P8) is γ-blind for every one of the 46080 signed axis permutations.** This is also checked directly.
- σ₀ (β = 0) and σ₁ (β = 2³² − 1) are signed coordinate permutations of the history bits. So under every dictionary
  they transport to signed axis permutations. This is the structural reason for C4 of the fibre audit.
- Among the lifts, E_β = ±1 exactly for these two. The parity argument covers no other lift.

**Part C (CLASSIFICATION of the whole lift slot, all 768 classes, X = P8 and X = H3).**
- O_D(β) = Tr(P_{s_β} X_D P_{s_β}ᵀ X_D) is computed as an exact quadratic pseudo-Boolean function of the 32 lift bits.
  The expansion is checked against direct evaluation on 7 classes (B included) and 39 lifts.
- **O_D = O_{γD} as functions on all 2³² lifts holds exactly on the 8 classes of Q65's orbit 1, and on no other class.**
  On each of the other 760 classes, some lift separates D from γ·D.
- The first order at which O_D and O_{γD} differ:
  - the constant term, which is the uniform average over all lifts: 400 classes;
  - the linear part: 200 classes;
  - the quadratic part only: 160 classes;
  - none: 8 classes (orbit 1).
- 600 classes are already separated by a one-bit lift β = 2ⁱ.
- Every coefficient is equal on D and I·D, so the blind set is a union of fibres.
- For X = H5 the overlap is blind on every class, because H5_D is fibre-constant (Part A).

**Part D (the lift-free native functional).**
- Q = P_{σ₀} + P_{σ₁}: the original two-successor transfer is the sum of the two affine lifts.
- With Part A, on all 768 classes:
  Tr(Q H3_{γD} Qᵀ H3_{γD}) − Tr(Q H3_D Qᵀ H3_D) = −4 Tr(P_{σ₀} H3_D P_{σ₁}ᵀ H3_D).
  So the transfer sees the outer class exactly where this mixed overlap of the two affine lifts is non-zero.
- **The transfer overlap Tr(Q X_D Qᵀ X_D) separates D from γ·D on exactly 400 classes, 50 whole Q24 orbits** (X = P8
  and X = H3). This is the same set as the uniform lift average.

**Part E (where the separation sits on the D slot).**
- The 16 self-paired orbits are exactly the γ-stable Q24 orbits. B lies among them.
- The transfer overlap and the lift average are constant on all 96 Q24 orbits. So on a self-paired orbit, where γ·D is in
  the same Q24 orbit, **neither can separate D from γ·D**.
- The first differing order is constant on every Q24 orbit:

  | Orbits | lift average (= transfer) | linear | quadratic only | never |
  |---|---|---|---|---|
  | 16 self-paired | 0 | 9 | 6 | 1 (orbit 1) |
  | 80 others | 50 (25 partner pairs under γ) | 16 | 14 | 0 |

- On B: **orbit 1 is never separated**. On orbits 3, 5 and X the lift averages agree and the linear coefficients differ.
  So some lift separates D from γ·D there, but the average, the transfer, σ₀ and σ₁ do not.

## Consequence for M

- **Negative, stated plainly.** The independence statement hoped for in RESUME Next 1 is false. It read: "if every lift
  is blind, the D slot is undetermined modulo γ by every lift–carrier overlap". In fact the lift slot sees the outer
  class on 760 of 768 classes. The blindness of σ₀ and σ₁ is a property of those two lifts (Part B), not of the lift slot.
- **The D–γ split on the record base is coupled to the σ slot.**
  - Every lift-free functional found here (the transfer overlap, the lift average) is Q24-invariant. So it cannot split
    a self-paired orbit, and B is out of its reach.
  - On orbits 3, 5 and X, only a lift other than σ₀ and σ₁ (β not constant) can tell D from γ·D.
  - Every conditional lift selection in the record is σ₁ (`s2.gate_a_ledger`, established), and σ₁ is blind. So the
    record's own lift cannot split B's fibres.
- **An exact characterisation of orbit 1, not a selection principle.**
  - Call (Γ) the condition "no lift's carrier overlap distinguishes D from its outer image": O_D = O_{γD} for all 2³²
    lifts.
  - (Γ) holds exactly on the 8 classes of orbit 1, the record's bridge orbit (Q64's L).
  - Adopted as a postulate, (Γ) would cut the D slot to one Q24 orbit. It is not derived. It is an outer-class
    indifference premise, the same outer class as the Galois twin W′ (`s2.gate_a_base_slot_obstruction`) and s4's
    3 ↔ 3′ mirror. It is also tied to one functional form. It goes to the Lead and Con as a named candidate only.
- **The fibre degeneracy is now broken by native data off B.** On 25 partner pairs of non-self-paired orbits, Q and the
  hidden carrier distinguish an orbit from its γ-partner. The fibre audit's corollary ("a single-orbit maximiser of a
  fibre-constant functional is self-paired") does not apply to these functionals, because they are not fibre-constant.

## Proof / construction

`certificate.py`, run from this folder:
- **N and γ.** These are rebuilt as in the fibre audit: the 120 normalising axis permutations, then the sign masks that
  normalise the code action, 240 in all. One outer γ gives the class map D ↦ γ·D.
  - Part A checks q⁻¹H3q = KH3K for all 120 outer q, so the history-coordinate identity holds for every outer element.
  - The coefficients are equal on D and I·D. Every outer element is γ times an inner one. So nothing depends on which γ
    is used.
- **Part A.** Exact integer equality of 64 × 64 matrices (projectors × 60). The lift parity law is checked for all 64
  histories and both values of the bit, which covers every lift.
- **Part B.** Walsh–Hadamard transform of H3 and H5, with block supports (3,3) and (2,2). Then direct evaluation of
  Tr(Π P8 Πᵀ P8) against its γ-conjugate on all 46080 signed axis permutations. The affine test on σ₀ and σ₁ is
  s(a ⊕ b) = s(a) ⊕ s(b) ⊕ s(0) for all a, b, with a permutation linear part.
- **Part C.** For each class, T_{ij}(b, b′) = Σ_{e,e′} X_D[2i + (e⊕b), 2j + (e′⊕b′)] · X_D[i + 32e, j + 32e′].
  - The diagonal i = j uses only b = b′, because there is a single bit.
  - The multilinear coefficients in x_i = (−1)^{β_i} are formed exactly, as Python integers × 4.
  - They are validated against direct traces, and compared between D and γ·D coefficient by coefficient.
- **Parts D–E.** Exact integer traces. The fibres come from the engine's integer S_D, as in the fibre audit. Q24 orbits
  come from the engine. Partner pairs are read from γ's action on orbits.

## Scope (the hypotheses this holds under)

- Carriers: the engine's exact P8, H3, H5 (im U_h and its 4₃ and 4₅ parts, `carrier_projectors`), pulled back by the
  signed dictionary y = index_D(h). This is Q61/Q62's convention.
- Lifts: the 2³² one-step successor lifts s_β of the engine (`sigma_lift`). Multi-step lifts (P_s², …) are not tested.
- Functionals: the quadratic overlap Tr(P_s X_D P_sᵀ X_D), its uniform lift average, and the transfer overlap
  Tr(Q X_D Qᵀ X_D). Higher-order traces and other native operators (the K_c pencil, the bridge kernels, Q55's Hopf
  carrier) are not tested. A statement about "every native functional" would overreach and is not made.
- (Γ) is a computed characterisation for this one functional. It is not proposed as a principle.
- No measured value enters. δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_conditioning_fibre_audit` (12-13 23:35) | P8_D, H3_D separate D from γ·D; overlaps at σ₀, σ₁ γ-blind (C4), no reason given | pending review | N and γ rebuilt here; C4 is reproduced (Part C, last check) and explained (Part B) |
| `s2.gate_a_chronology_automorphisms` (12-13 22:45) | fibres of D ↦ S_D = N/A5-orbits | pending review | S_D fibres used only to name the 16 self-paired orbits; cross-checked here as the γ-stable orbits |
| `s2.gate_a_lift_covariance_all_lifts` (12-13 18:35) | lifts = one-step successor permutations (2³²) | pending review | same engine parametrisation; no result imported |
| `s2.gate_a_ledger` (established) | every conditional lift selection is σ₁ | established | cited for the consequence only |
| Q62 (`research_archive/2026-11-12_q62_lift_carrier/`) | selected lifts miss the hidden carrier; signed-digit lifts are {σ₀, σ₁} | archived, record | not re-run; Part B's affine test re-derives the {σ₀, σ₁} fact |
| Q61 (`research_archive/2026-11-12_q61_inverse_limit_lifts/`) | no lift commutes with A5 | archived, record | context |
| `s1.map_spec` (established) | H8 = im P3 ⊕ im P5, U_h = M Ph/√2 | established | engine projectors used as given |

I searched `claude_team/`, `research_archive/` and `docs/` for "outer class", "parity sign", "K H3 K", "Walsh degree",
"transfer overlap" and "Tr(Q". Only s2's own results, and the Lead's review of one of them, mention the outer class. Walsh-degree material in the archive (the
2026-11-10 ARF-forward gate, Q118) concerns other operators. No record tests lifts other than σ₀ and σ₁ against the
carrier, the parity action of the outer class, or the transfer overlap.

## What stays open

- **Why is orbit 1 blind for every lift?** Part A reduces it to one identity: Tr(P_s E_β H3_D E_β P_sᵀ H3_D) =
  Tr(P_s H3_D P_sᵀ H3_D) for all β, together with the matching P8 cross terms. It holds on orbit 1 only, and here it is
  computed, not explained.
- Whether (Γ) has a native reason. Outer-class covariance is the candidate: the same outer class as W′ and the 3 ↔ 3′
  mirror. That is for the Lead and Con.
- Multi-step lifts and higher traces were not tested. One pass of the same expansion would cover P_s², whose terms read
  at most four bits.
- c, T and the base slot are unchanged. They wait on P1's pole and on Con's FT call.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is used or compared.
