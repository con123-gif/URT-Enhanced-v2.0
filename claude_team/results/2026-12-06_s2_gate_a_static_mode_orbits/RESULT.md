# Fixed-mode T question: a static source separates every μ₂₄-orbit of T ∈ {I, Q, P_σ₁}. Minimal static energy prefers iI for T = I for every source. For Q and P_σ₁ it prefers the record's real T exactly when the source's P5/P3 amplitude ratio is below 16.68 (Q) or 33.19 (P_σ₁), with the archived Δ, and so never source-independently

- Problem: P2.3 (s2 RESUME HERE, step 1: "does a fixed-mode principle select T inside its μ₂₄-orbit?")
- Lane: s2
- Type: CLASSIFICATION. It gives the complete partition and order of the 24 orbit elements, per source channel and per
  transport, and the complete argmax path of the total static response in the free weight λ.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. It depends on Q104's averaged law, which it runs, and
  on the large-gauge identity of `s2.gate_a_symmetry_sweep`, which it re-checks.
- Review: pending
- Executed: sandbox 2026-12-06, `certificate.py` exit 0, 888 checks in 34.3 s. `team_ci.py run --only`: pass. Part A
  runs the archived Q104 certificate unmodified (808 checks; it re-runs Q82). `--negative-control` exits 1. Team CI: see
  the notebook.
- Check: `s2.gate_a_static_mode_orbits`

## Statement

**Setting.** The setting is Q104's averaged clock law on orbit 1 (8 classes, A5-averaged through the dictionary):

- K̄_T(ψ) = H + r²M̄_T(ψ), with M̄_T(ψ) = I + G_T − cos ψ·O_T − i sin ψ·W_T;
- r = π/e and θ = 2π/φ²;
- Q104's orientation ψ_m = 2θ − 2πm/24.

A static (t-independent) source lives in clock mode 0. The large gauge gives M̄_{ζᵏT}(ψ₀) = M̄_T(ψ₋ₖ), with
ψ₋ₖ = 2θ + πk/12 and ζ = e^{2πi/24}. So the static response of the orbit element ζᵏT, in source channel s, is

  R_s(k) = tr(G_s K̄_T(ψ₋ₖ)⁻¹), s = 5 (P5 carrier, Walsh-2) or s = 3 (P3 carrier, Walsh-3),

which is the m = −k term of Q104's mode sum S_s. At a fixed source, the static Schur energy V₄ = ¼‖b‖² − ½⟨b, K⁻¹b⟩ is
lowest where the response is highest. "Preferred" below means maximal response, which is the same as minimal V₄.

**Lemma 1 (exact closed forms, all 8 classes).** Write c = cos ψ and s = sin ψ. H is 16 on E₂ and 18 on E₃.

| T | on E₂: G, O, W | on E₃: I + G, O², W², {O,W} | tr(G₃O), tr(G₃W) | parity (G, O, W) on w₆₃ |
|---|---|---|---|---|
| I | 1, 2, 0 | 2, 4, 0, 0 | 8, 0 | 1, 2, 0 |
| Q | 2/3, 1/3, 0 | 3/2, 9/400, −1/16, 0 | 0, 0 | 0, 0, 0 |
| P_σ₁ | 1, 1/2, 0 | 2, 0, −1/4, 0 | 0, 0 | 1, −2, 0 |

On E₃ write X = −cO − isW. Then X² is a scalar, (I + G)|E₃ = m₀, and (a + r²X)⁻¹ = (a − r²X)/(a² − r⁴X²) with
a = 18 + r²m₀. This gives:

| T | R₅ | R₃ |
|---|---|---|
| I | 4/(16 + r²(2 − 2c)) | 4/(18 + r²(2 − 2c)) |
| Q | 4/(16 + r²(5 − c)/3) | 4a/(a² − r⁴(9 + 16s²)/400), a = 18 + 3r²/2 |
| P_σ₁ | 4/(16 + r²(2 − c/2)) | 4a′/(a′² − r⁴s²/4), a′ = 18 + 2r² |

These are Q104's poles with weights (4, 2, 2, 0).

The result holds for every real source, not only the carrier average:
- G₅ and G₃ are orthogonal rank-4 projectors on orthogonal carriers;
- G₃OG₃ = (tr(G₃O)/4)·G₃ and G₃WG₃ = 0.

So every real b = b₃ + Δb₅ has ⟨b, K̄⁻¹b⟩ = ‖b₃‖²R₃/4 + Δ²‖b₅‖²R₅/4, exactly.

**Lemma 2 (reality).** Take a real T and a real source. G and O are real symmetric and W is real antisymmetric, so the
complex conjugate of K̄_T(ψ) is K̄_T(−ψ), and R_s(ψ) = R_s(−ψ).

The other orientation (Q92's literal one-tick reading, ψ₀ = −2θ) therefore only reflects k ↦ −k. That reflection fixes
the real pair {0, 12} and swaps 6 ↔ 18.

**Lemma 3 (phases, exact).** Write x_k = ψ₋ₖ/2π = 3 − √5 + k/24.
- The 24 numbers cos ψ₋ₖ are pairwise distinct. Equality would need x_k ± x_k′ ∈ ℤ, which forces k = k′ or √5 ∈ ℚ.
- sin²ψ₋ₖ = sin²ψ₋ₖ′ exactly when k ≡ k′ (mod 12).
- 107/48 < √5 < 9/4 gives 0 < 9/4 − √5 < 1/48. So:
  - cos ψ₋ₖ is maximal only at k = 6 and minimal only at k = 18;
  - |cos ψ₋ₖ| is minimal (sin² maximal) exactly at k ∈ {0, 12}.
- The real pair {T, −T} = {k = 0, 12} is the median pair of the cos order, ranks 12 and 13 of 24.

**Theorem (classification of the static response on the three μ₂₄-orbits).**

**(i) P5 channel: separates every orbit and never prefers the record's T.** For T ∈ {I, Q, P_σ₁} and every r > 0, R₅ is
strictly increasing in cos ψ. So it separates all 24 elements, in one order common to the three transports:

  k = 6, 5, 7, 4, 8, 3, 9, 2, 10, 1, 11, **0**, 12, 23, 13, 22, 14, 21, 15, 20, 16, 19, 17, 18 (descending).

- The preferred element is iT (k = 6), and the least preferred is −iT (k = 18). These swap under the reversed
  orientation.
- The record's real T is 12th of 24.

**(ii) P3 channel.**
- T = I: R₃ is strictly increasing in cos ψ, with the same order as (i). The preferred element is iI.
- T ∈ {Q, P_σ₁}: R₃ depends on ψ only through sin²ψ and is strictly increasing in it. Its denominators stay positive for
  every r > 0. So R₃ ties exactly T with −T (k with k + 12) and orders the 12 pairs. The preferred set is the real pair
  {T, −T}, and the least preferred set is {iT, −iT}. Both are orientation-independent.

**(iii) Total response, R₃ + λR₅, with λ = Δ²‖h₅‖²/‖h₃‖².** Here Δ is the archived Δ = δ_cl − δ⋆ =
3/20 − 80π/(1053φ) = 0.0024891898… (Q56). It is built from the frozen inputs and is not chosen here; Δ² ≈ 6.196 × 10⁻⁶.

The source direction ‖h₅‖/‖h₃‖ is the only free quantity:
- h₃ and h₅ are the carrier amplitudes of the cochain source h_s(z), so V₄ is quartic in the cochain through them (Q56,
  Q104 Part 1b);
- Q56's unique stationary point has h = 0.

The preferred element of each orbit, as a function of λ, at r = π/e (arb, 200 bits):

| T | preferred element as λ grows |
|---|---|
| I | iI for every λ ≥ 0 |
| Q | k = 0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6, entered at λ = 0⁺, 0.0017248, 0.0033889, 0.0049945, 0.0064694, 0.0078562, 0.0090552, 0.0101441, 0.0110022, 0.0117354, 0.0122098, 0.0125507 |
| P_σ₁ | the same sequence, entered at λ = 0⁺, 0.0068245, 0.0133682, 0.0196426, 0.0253698, 0.0307227, 0.0353232, 0.0394792, 0.0427389, 0.0455129, 0.0473018, 0.0485847 |

For Q and P_σ₁ the path visits each of the 12 orbit elements with cos ψ₋ₖ > 0 on exactly one λ-interval. In the reversed
orientation it visits their mirror images −k, with the same thresholds. At λ = 0 the preferred set is the tie {±T}.

With the archived Δ, the switches sit at these source amplitude ratios ‖h₅‖/‖h₃‖ (arb):
- Q: 16.6846, 23.3869, 28.3914, 32.3127, 35.6081, 38.2288, 40.4620, 42.1388, 43.5203, 44.3911, 45.0065;
- P_σ₁: 33.1878, 46.4493, 56.3042, 63.9884, 70.4160, 75.5043, 79.8226, 83.0527, 85.7057, 87.3737, 88.5507.

So the record's real T is the preferred element exactly when ‖h₅‖/‖h₃‖ < 16.68… (Q) or < 33.19… (P_σ₁). The certificate
brackets these as (16.6, 16.7) and (33.1, 33.2). iT is preferred once the ratio exceeds 45.0… (Q) or 88.55… (P_σ₁).

The mechanism is that Δ² suppresses the P5 channel by about 6 × 10⁻⁶. The total is then dominated by P3, which prefers
the real pair, and the residual P5 term breaks the pair towards T, because cos 2θ > 0.

**(iv) Parity line (the carrier of c; it has no source weight).** The mode-0 parity mass of ζᵏT is:
- r²(2 − 2cos ψ₋ₖ) for I;
- r² for Q;
- r²(2 + 2cos ψ₋ₖ) for P_σ₁.

So it separates all 24 elements for I and P_σ₁, and ties the whole orbit for Q, because Q w₆₃ = Qᵀw₆₃ = 0.

**Answer to the RESUME question.** Yes, a fixed mode breaks the μ₂₄ sweep. The static source separates every orbit,
through the P5 channel, for all three transports and every r > 0. The natural fixed-mode principle is minimal static
energy. It gives a definite but split verdict:

- **T = I (the original action):** it selects iI for every source, never the record's I. In the I-orbit, iI is the link
  angle θ + π/4.
- **T ∈ {Q, P_σ₁}:** it selects the record's real T on a large but bounded region of source directions,
  ‖h₅‖/‖h₃‖ < 16.68 (Q) or < 33.19 (P_σ₁). This comes from the P3 channel's preference for reality together with the
  archived Δ. Outside that region it selects 11 other elements in turn, ending at iT. No element is preferred for every
  source.

So under this principle the T-slot shrinks to a condition on the source direction. It is not removed. "Which clock mode
is physical" stays an independent postulate unless a native statement confines the source to the P3-dominated region.
This is proved at the strength above, for the static source and these three transports.

## Proof / construction

`certificate.py`, run from this folder (about 35 s):

- **Part A** runs `research_archive/2026-11-15_q104_clock_transport/Q104_CLOCK_TRANSPORT.py` unmodified. It runs 808 checks
  and re-runs Q82, and it supplies the archived exact objects: E_k, G₃, G₅, H_bits, Q, P_σ₁, w₆₃ and the dictionary twirl.
- **Part B** is exact (python-flint `fmpz_mat`; 8 classes × 3 transports):
  - G and O are symmetric and W is antisymmetric;
  - all three commute with E₂ and E₃;
  - the scalars in Lemma 1's table;
  - (I + G − m₀)E₃ = 0;
  - O², W² scalar on E₃, and {O, W} = 0 on E₃;
  - tr(G₃O) and tr(G₃W);
  - G₃OG₃ = κG₃ and G₃WG₃ = 0;
  - the projector and orthogonality facts for G₃ and G₅;
  - the parity eigenvalues.

  Two float64 checks follow, on D₀:
  - the closed forms against direct 64 × 64 inverses at all 24 orbit elements (maximum relative error 6.7e−15);
  - the large-gauge identity M_{ζᵏT}(ψ₀) = M_T(ψ₋ₖ) on the unaveraged, pulled T.
- **Part C** is exact (sympy):
  - R₅ and R₃ are even in s;
  - dR₅/dc = 4ρ·o₂/pole² > 0;
  - R₃(I) = 4/(18 + ρ(2 − 2c));
  - for Q and P_σ₁, R₃ is a function of u = sin²ψ alone, with dR₃/du > 0 for ρ = r² > 0;
  - a² − ρ²·max X² has positive coefficients in ρ;
  - 107/48 < √5 < 9/4 (integer comparisons), and √5 is irrational.
- **Part D** is rigorous (arb, 200 bits). It computes the 24 cos and sin² values and all 6 × 24 channel responses, and
  checks every comparison of the stated orders strictly (the balls are disjoint). Ties are certified by overlap to
  10⁻⁵⁰. The R-orders are asserted to equal the cos order (P5; P3 for I) or the sin² pair order (P3 for Q and P_σ₁).
  That is why (i) and (ii) hold for every r > 0: the monotonicity is exact in Part C.
- **Part E** is rigorous (arb). It walks the upper hull of {(R₅(k), R₃(k))}. Each threshold λ_{ij} = (R₃(i) − R₃(j))/(R₅(j) − R₅(i))
  is an arb ball, and the next threshold is decided strictly. It then converts the thresholds with the archived
  Δ = 3/20 − 80π/(1053φ) into ‖h₅‖/‖h₃‖ = √(λ/Δ²), and brackets the first and last of them.
- **Part F**: the parity masses.

`--negative-control` adds the false claim "the static P5 response is maximal at the real T (k = 0)" and exits 1.

## Scope (the hypotheses this holds under)

- **Covered:**
  - Q104's A5-averaged law on the 8 orbit-1 classes;
  - the three native transports I, Q and P_σ₁;
  - the static (mode-0) source with real amplitudes in the P3 and P5 carriers.
- **Not covered:**
  - the Q72 bridge B_{D₀} (float only in Q104);
  - the URT segment (1 − l)Q + lP_σ₁;
  - the Q127 coins and the other lifts;
  - the unaveraged single-dictionary form;
  - non-static sources;
  - dynamics.
- **r-dependence.** The orders and extremal sets in (i), (ii) and (iv) hold for every r > 0. The λ-thresholds in (iii)
  are computed at r = π/e, and the amplitude-ratio thresholds with the archived Δ. The sequence of preferred elements is
  certified at r = π/e only.
- **θ** = 2π/φ² is fixed. The orientation is Q104's. Lemma 2 transfers every statement to the reversed orientation by
  k ↦ −k.
- **"Preferred"** means minimal static Schur energy at a fixed source. The least-preferred sets are also classified, so a
  "maximal energy" principle is covered too.
- This classifies one natural family of fixed-mode principles: functions of the static channel responses that are
  monotone in each channel. It does not exclude a fixed-mode principle of another kind.
- No measured value is used. δ⋆ and δ_cl do not enter. No slot value is chosen.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q104 (`research_archive/2026-11-15_q104_clock_transport/`) | averaged laws for I, Q, P_σ₁; mode sums S_s, which are μ₂₄-invariant (they depend on θ only through cos 48θ) | THEOREM + OBSTRUCTION | yes, unmodified (Part A) |
| Q92 (`research_archive/2026-11-14_q92_clock_overlap_reading/`) | the reading y_{t+1} − e^{2iθ}Qy_t; K(ψ); the literal one-tick reading gives ψ = −2θ; float pole samples at m = 0, 1 | conditional theorem | cited; the orientation is handled by Lemma 2 |
| `s2.gate_a_symmetry_sweep` | μ₂₄ sweeps T for clock-mode-symmetric principles; "a T-selector must fix a clock mode" | pending review | cited; its identity is re-checked in Part B |
| `s2.gate_a_independence` (T4) | parity masses of I, Q, P_σ₁ differ pairwise at all 24 modes | pending review | cited; Part F refines it to the orbit (Q ties) |
| Hidden parity (`research_archive/2026-11-11_hidden_parity/`); Q56; `docs/RESEARCH_STATE.md` (Δ = δ_cl − δ⋆) | Δ enters only through Δ²; the archived value of Δ | THEOREM; frozen-input definition | cited; Δ is computed from the frozen inputs in Part E |
| Q56, Q104 Part 1b | V₄ = ¼‖b‖² − ½⟨b, K⁻¹b⟩, quartic in the cochain | THEOREM | cited |
| Q127 | the unitary connection premise; lifts versus coins | OBSTRUCTION | cited, not used |

I searched `docs/RESEARCH_STATE.md`, the log, the archive and `claude_team/`. The search terms were "static source",
"mode 0", "fixed mode", "ζT", "μ₂₄", "clock mode symmetric", "Q104" and "Q127".
- The only Gate A hits for the orbit question are the s2 sweep and notebook, which pose it.
- Q104 sums over modes, which is orbit-invariant, and never compares single-mode terms across an orbit.
- Q92 samples poles at m = 0 and m = 1 in float.
- GPT's Q161bv–bx use the Q104 σ₁ history for charged-kernel ranks, which is a different question.

Nothing closed is redone.

## What stays open

- **The source direction.** Minimal static energy selects the record's T for Q and P_σ₁ exactly on
  ‖h₅‖/‖h₃‖ < 16.68 / 33.19. A native statement that confines the cochain source to that region would turn this into a
  selection. Examples are a bound on the P5 content of h_s(z) over the admissible cochains, or the A4-vacuum directions
  of the hidden-parity note. Nothing in the record does this now. For T = I no source direction selects the record's I.
- **Other fixed-mode principles.** Principles that are not monotone in the channel responses are not classified. Neither
  is a selection of the clock mode itself, which is the real content of the slot: why mode 0, and not "the source is
  static".
- **Next concrete attempt.** Compute the range of ‖h₅‖/‖h₃‖ over the cochain source map h_s(z) = P_s[C ⋯] of Q56,
  exactly, as the extreme generalised eigenvalues of the two quadratic forms. Is it inside [0, 16.68) or [0, 33.19), or
  does it cross the thresholds? Then go to the c-slot tests on the wall sets.

## Final comparison (measured values, if any; never used upstream)

None. This result uses no measured value.
