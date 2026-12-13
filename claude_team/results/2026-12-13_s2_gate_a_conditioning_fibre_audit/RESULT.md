# Every recorded Q64/Q65 conditioning reads the dictionary only through S_D. So its selections are unions of the 192 fibres, and a single-orbit maximiser must be one of the 16 self-paired Q24 orbits (B is forced there). Of the native objects that read D directly, the frames, the U_h support and the 4₅ carrier are blind to the outer class γ. The hidden carrier im U_h is not: its 4₃ part separates D from γ·D on every class

- Problem: P2.2, the dictionary slot of M (s2 RESUME Next 1 of 22:45: the Q65 audit, plus the Ideas test "does a native object that reads D directly separate D from γ·D?")
- Lane: s2
- Type: CLASSIFICATION (all 768 classes, exhaustive, exact)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`
  - exit 0, 46 checks in 29.7 s. About 13 s of that re-runs the archived Q65 certificate unmodified.
  - `--negative-control` injects one table entry that reads D beyond S_D, and the run exits 1 at that check.
  - `team_ci.py run --only s2.gate_a_conditioning_fibre_audit` passes (27.1 s).
  - Team CI: see the notebook entry.
- Check: `s2.gate_a_conditioning_fibre_audit`

## Reading of the task

RESUME Next 1 of 22:45 asked for one finite audit: which of Q65's four conditionings read D only through S_D? It was
marked "Lead to decide". No Lead run since 12:10 decided it, so I read it as the bounded check that finishes the symmetry
line of `s2.gate_a_chronology_automorphisms`.

- It is made executable, not a code reading. A function on the 768 classes is a function of S_D exactly when it is
  constant on the fibres of D ↦ S_D, because those fibres are its level sets. So each recorded table is tested for
  constancy on all 192 fibres.
- The Ideas entry of the same session posed the matching question for the native objects that read D directly: the
  frames, the hidden carrier im U_h and its support. It is answered in Part C, because it decides whether the fibre
  degeneracy is a property of the record or of all native data.
- No new premise enters. No principle is proposed.

Notation is that of `s2.gate_a_chronology_automorphisms`:
- S_D is the engine's integer twirled chronology in history coordinates (Q64's S_hist).
- fibre(D) = {D, I·D, γ·D, I·γ·D}, the orbit of N/A5. N is the set of 240 signed axis permutations that normalise the
  A5 code action.
- N has an inner half, A5 × ⟨I⟩ (120 elements, axis part in PSL(2,5)). Its outer half (120 elements) has axis part in
  PGL(2,5) ∖ PSL(2,5). γ is any outer element.
- B = {1, 3, 5, X} uses Q65's names. Engine indices are 5, 57, 82, 10.

## Statement

**Part A (AUDIT, all 768 classes).** I executed the archived Q65 certificate unmodified and read its own per-class
tables. Every one of them is constant on all 192 fibres:
- Q64's conditioned likelihood L, with its maximising lift and tie count;
- the raw optimum and its lift;
- the horizon-n scores L_n for n = 1..30. These are recomputed with Q65's own recursion from Q65's own M_D and raw
  optimum. They reproduce Q65's recorded winner for every n and Q65's own u₃₀ on every class.
- the Doob input M_D. Its Perron root λ_D is a function of M_D, so L_∞ = raw/λ_D⁶⁴ is fibre-constant.
- the one-step Bayes tables Z_D, P_D, adm_D and ev_D;
- the uniform-marginal bridge bounds;
- Q64's two unconditioned tables, lin and raw.

**So every recorded conditioning reads D only through S_D.** That covers all four of Q65's conditioning types and
Q64's: one-step Bayes, admissibility, long horizon or Doob, and the bridge. Every selection they make is a union of
fibres.

**Part B (STRUCTURE).**
1. Exactly 16 Q24 orbits are unions of fibres, two fibres each: the self-paired orbits. Each of the other 80 meets each
   of its fibres in exactly 2 classes. The fibre's other 2 classes lie in one partner orbit, so there are 40 pairs. None
   of the 80 is a union of fibres.
2. **Corollary.** Suppose a fibre-constant functional has a maximiser that is exactly one Q24 orbit. Then that orbit is
   self-paired.
   - This holds for Q65's four single-orbit maximisers 1, 3, 5 and X, and for Q64's L (orbit 1) and lin (orbit 5).
   - Q64's raw likelihood ties two self-paired orbits, 3 and 5.
   - **So "B lies among the 16 self-paired orbits" is forced by Part A, not a coincidence.** That settles the open item
     of 22:45.
3. Q24-invariance of the value tables (values only, since a lift is a coordinate object). The two lists are exact.
   - Invariant: raw, P_D, ev_D, the bridge and lin.
   - Not invariant: Q64's L, Z_D, adm_D and every horizon L_n tested (n = 1, 2, 3, 11, 12, 30). Their maximisers are
     whole Q24 orbits all the same, as Q64 and Q65 check. Their full tables are not Q24-invariant.
   - The quotient of the 768 classes by fibres and by Q24 has 56 blocks: 16 orbits and 40 pairs. Only a functional that
     is invariant under both descends to it.

**Part C (the native objects that read D directly, all 768 classes).**
1. **Frames are blind to γ.**
   - Of the 6 synthematic totals of the 6 axes, A5 fixes exactly one, the frame total.
   - All 120 axis parts of N fix it, so PGL(2,5) does, its outer half included.
   - Hence the pulled-back total T_D is constant on all 192 fibres, and FT (128 classes) and FT₂ (384) are unions of
     fibres. The counts are those of `s2.gate_a_moduli_space`.
2. **The U_h support is blind to γ, but its face grading is odd.**
   - The 40-word support (exactly 1 or 4 faces) is preserved by all 240 elements of N. So supp_D, and Q64's corroboration
     "σ₁ maps supp_D to itself", are fibre-constant.
   - On all 768 classes, σ₁ keeps supp_D exactly on orbit 1 and σ₀ never does.
   - The inner half preserves the face count. **Every outer element maps it by 0 ↔ 5 and 1 ↔ 4**: the 20 one-face
     words go onto the 20 four-face words.
3. **The hidden carrier is not blind.** I used the engine's exact rational projectors (`carrier_projectors`, code
   coordinates):
   - P8 = proj im U_h and its 4₃ part H3 are preserved by the inner half and by **no** outer element.
   - The 4₅ part H5 is preserved by all 240.
   - In history coordinates, H5_D is fibre-constant, while P8_D and H3_D are equal on D and I·D and **differ between D
     and γ·D on every one of the 768 classes.**
   - (S_D, P8_D), and P8_D alone, take exactly 384 values, each on {D, I·D}. **The hidden carrier halves every fibre.**
4. **But the natural lift–carrier functional is still blind.**
   - The overlap Tr(P_s P8_D P_sᵀ P8_D) is equal on D and γ·D for s = σ₀ and s = σ₁, on all 768 classes.
   - Data, not a principle: for σ₁ the overlap is maximal (= 4, half of Tr P8 = 8) exactly on the 8 classes of orbit 1.
   - For σ₀ the maximum is 244/75, on 120 classes (15 Q24 orbits, X among them).
   - On B the σ₁ overlap is 4, 12/5, 12/5 and 572/225 on orbits 1, 3, 5 and X.

## Consequence for M

- **The D slot, as the record sees it, has at most 192 points, and the record cannot leave the 16 self-paired orbits.**
  Every recorded conditioning is a function of S_D. Hence any future principle of the Q64/Q65 type (one built from S_D)
  inherits both facts without a new computation. That includes any conditioning of K_D, any functional of the twirled
  chronology, and FT/FR read through frames.
- **The one native object found that sees the outer class is the hidden carrier's 4₃ part.**
  - It sees γ only through the 1 ↔ 4 face grading, which the outer class swaps.
  - This is the third appearance of the outer class on native data, after W′ (`s2.gate_a_base_slot_obstruction`) and
    the 3 ↔ 3′ mirror (s4). Here it acts on dictionaries as H3_{γD} ≠ H3_D, with H5 fixed.
  - A principle that reads the 4₃ carrier could therefore choose between the two halves {D, I·D} and {γ·D, I·γ·D} of a
    fibre. The overlap test of C4 shows that the two named lifts do not.
- No point of M is selected here. This result bounds what each kind of principle can select.

## Proof / construction

`certificate.py`, run from this folder:
- **Fibres and N.** The fibres are the byte-equal classes of the engine's integer S_D. N is rebuilt as in the
  chronology-automorphisms result: the 720 axis permutations are reduced to the 120 that normalise A5's axis image, and
  then the sign masks that normalise the code action are kept, 240 in all. The N-orbits are checked to equal the fibres.
  One outer γ is fixed, and fibre(D) = {D, I·D, γ·D, I·γ·D} is checked on all 768 classes.
- **Part A.** The Q65 namespace is read: `G` (Q64's namespace: `res`, `rl`, `rr`, `Wl`, `Wr`, `exc`), `Mi`, `rawopt`,
  `Z`, `P`, `adm`, `ev`, `Blo`, `Bhi`, `winners` and `u`.
  - Q65's `SH` is checked equal to the engine's S_D on all 768 classes, with the same representatives.
  - Each table is tested for constancy on every fibre.
  - The horizon loop is Q65's own code, re-run over all 768 classes.
- **Part B.** Set computations on the 96 engine Q24 orbits and the 192 fibres.
- **Part C.**
  - The frame total is the unique A5-fixed synthematic total; it gives the same T0, FT and FT₂ counts as the coordinate
    construction of `s2.gate_a_moduli_space`.
  - The support and face counts come from the engine's `M_matrix`.
  - Projector invariance is tested exactly: A[q a][q b] = A[a][b] on all 4096 entries, over the rational projectors.
  - History-coordinate projectors are integer arrays: the projector times the common denominator, permuted by idx_D.
  - Overlaps are exact rationals.

## Scope (the hypotheses this holds under)

- "Recorded conditioning" means the per-class tables that the archived Q64 and Q65 certificates compute. These are
  Q65's four types and Q64's three objectives. It does not cover later records, such as Q72/Q73 or Q77's bridge:
  - Q77's S_{RS D₀} = S_{D₀} is consistent with Part D of the chronology result;
  - Q72/Q73 were not executed here.
- For horizons, n ≤ 30 is tested directly. The Doob limit is covered through M_D: λ_D and raw are functions of M_D,
  which is fibre-constant.
- Part C tests the named native objects only: the frame total, supp im U_h, the face grading, and P8, H3, H5 in the
  engine's code frame.
  - Other native operators (the K_c pencil, the bridge kernels B_D, the Q55 Hopf carrier) are not tested here.
  - Only the two lifts σ₀ and σ₁ enter the overlap test of C4.
- The σ₁-overlap maximum on orbit 1 is a computed fact about one declared functional. It is not proposed as a principle.
- No measured value enters. δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q64 (`research_archive/2026-11-12_q64_conditioned_selection/`) | conditioned likelihood L → orbit 1, σ₁; corroboration: σ₁ keeps the U_h support on orbit 1 among exceptional classes | archived, record | yes, inside Q65 (unmodified); the corroboration is re-derived on all 768 classes (C2) |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | horizon n = 1..30, Doob, one-step Bayes, bridge → B = {1, 3, 5, X} | archived, record | yes, unmodified; every table audited (Part A) |
| `s2.gate_a_chronology_automorphisms` (12-13 22:45) | the 192 fibres = N/A5-orbits; 16 self-paired orbits; "which Q65 conditionings read D only through S_D" left open | pending review | N and the fibres are rebuilt here, not imported |
| `s2.gate_a_moduli_space` (12-13 12:32) | frame total, T0, FT (16 orbits) and FT₂ (384) | pending review | the counts are reproduced by an independent combinatorial construction (C1) |
| `s2.gate_a_base_slot_obstruction` (12-13 08:35) | the outer class lives on the Hopf carrier only in the Galois twin W′ | pending review | context only; C3 is a different carrier (im U_h ⊂ ℂ⁶⁴) |
| `s1.map_spec` (established) | H8 = im P3 ⊕ im P5, U_h = M Ph/√2 isometric | established | the engine's `carrier_projectors` (P8, H3, H5) are used as given |
| Q62 (`research_archive/2026-11-12_q62_lift_carrier/`) | the selected lifts miss the hidden carrier | archived, record | not re-run; C4's overlap is a different, quantitative statement |

I searched `claude_team/`, `research_archive/` and `docs/` for "self-paired", "reads D only", "only through S_D",
"carrier_projectors", "outer class", "face count", "Galois twin" and "4₃ part". Only the s2 results above are on point.
No record tests the outer half of N on the carrier projectors, the face grading or the recorded tables.

## What stays open

- **Does any native principle read the 4₃ carrier H3_D in a way that is not γ-blind?** The two lifts' overlaps are
  γ-blind (C4).
  - The next finite test is the full lift slot: is Tr(P_s H3_D P_sᵀ H3_D) γ-blind for all 2³² lifts s? It factorises
    per bit only if H3_D is block-compatible with the URT pairs. Check that first.
  - If every lift is γ-blind, the dictionary slot is undetermined modulo γ by every lift–carrier functional of this
    form.
- Why is the overlap γ-blind although P8_D is not? A structural reason would make C4 a theorem for all lifts at once.
- Q72/Q73 and Q77 were not audited. They are later conditioned records of the same chronology; one pass of the same
  test would cover them.
- c, T and the base slot are unchanged: they wait on P1's pole and on Con's FT call.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is used or compared.
