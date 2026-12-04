# Gate A independence theorem (P2.2, acceptance (b)) at the strength of the record: the transport, branch and scale factors certified; every recorded constraint on them holds along the whole factor; seven named postulate slots, each necessary

- Problem: P2.2 (acceptance (b))
- Lane: s2
- Type: THEOREM (independence, at the strength of the record), with two CLASSIFICATIONS inside it (T1: the covariant
  transports; N2: the real logarithms of the recurrence) and one exact refinement (K2: the exact step-size fibre of Q126)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Conditional on the archived constructions it reads
  (the 7 Nov clock term with a transport T, Q104; the primitive recurrence, Q59; the Q119 contact Hamiltonian; the Q126
  heat-bath instrument) and on the three earlier s2 certificates for the base, the lift and c.
- Review: pending
- Executed: sandbox 2026-12-04, `certificate.py` exit 0 in 50 s. Part A executes the archived Q59, Q104 (808 checks),
  Q119, Q126 and Q127 (185 checks) certificates unmodified. `--negative-control` exits 1. Team CI: see the notebook.
- Check: `s2.gate_a_independence`

## Statement

**The moduli space.** M_SPEC (in `2026-12-04_s2_gate_a_c_fibre`) gets one more factor, ℛ, which it omitted:

  M = ⊔_b {b} × Σ_b × C_b × 𝒯 × ℤ × ℛ × K,   over the record base B = {1, 3, 5, X} and the Fix-first base B^Fix = {1, 3, 4, 5}.

| Factor | What it is, exactly | Certified by |
|---|---|---|
| B, B^Fix | dictionary orbits selected by a recorded premise; under "Fix first" | `s2.gate_a_c_fibre` (Part A), `s2.gate_a_fix_first_dictionary` |
| Σ_b | the lift over b: σ₁ on 1, 3, 5 (σ₀ on 4 under Fix first); 16 tied lifts on X; λ_D on 5 under Lin alone | `s2.gate_a_lift_fibre`, `s2.gate_a_fix_first_dictionary` |
| C_b | c ∈ (0, ∞) for K_c = H + c·Abar_Q(D), with exact branch wall sets | `s2.gate_a_c_fibre`, orbit 4 in `s2.gate_a_fix_first_dictionary` |
| 𝒯 | **End_ℂ(ℂ⁶⁴)**, the transports T in y_{t+1} − e^{2iθ_t} T y_t (T1); its connection locus is U(2)³² (T5) | **this certificate, Part T** |
| ℤ | **{L_n = (ln π − 1) I + (θ + 2πn) J : n ∈ ℤ}**, all real logarithms of the recurrence, θ = 2π/φ² (N2) | **this certificate, Part N** |
| ℛ | the time reading of the clock direction: ⊇ {A: 24 = Euclidean time, B: ż = −i∇S}, at least two points (Q59 C4) | cited; Q59 executed unmodified in Part A |
| K | the kinetic scale: a ∈ (0, ∞) on the Q119 contact Hamiltonian (K1); dt ∈ (0, 1/r_max] on the Q126 instrument (K2) | **this certificate, Part K** |

**Theorem.** At the strength of the recorded constraints:

1. **Every point of M satisfies every recorded constraint on its factors.**
   - Each of the 27 P2.1 ledger cells on the transport, the time generator and c holds identically along its factor (Part L
     lists the cell-to-proof map; the 16 c cells are `s2.gate_a_c_fibre`'s, the other 11 are proved here).
   - Each base and lift point is a URT lift over a proper-A5 dictionary class, and is the maximiser of the recorded premise
     that names it (the three earlier certificates).
   - No recorded constraint couples two factors: every constraint on T, n or κ holds for every value of the other factors.
2. **Every non-singleton factor is a genuine modulus.** For each one, two points that differ only in that factor satisfy
   the same recorded constraints and are told apart by an exact invariant:

| Slot | Witness pair | Exact invariant that separates them |
|---|---|---|
| base | orbit 1 vs orbit 3 (also X vs 4 across the two bases) | source weights (4,2,2,0) vs (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) (`s2.gate_a_c_fibre`) |
| lift over X | any two of the 16 tied lifts | distinct permutations, tied by every archived symmetric per-block functional (`s2.gate_a_lift_fibre`) |
| c | c ≠ c′ below the branch wall | the parity mass, which equals c (`s2.gate_a_c_fibre`) |
| T | I, Q, P_σ₁ | parity masses r²(2 − 2cos ψ), r², r²(2 + 2cos ψ), pairwise different at all 24 native modes ψ_m (T4) |
| n | L₀ vs L₁ | half-step maps e^{L₁/2} = −e^{L₀/2} (N4) |
| ℛ | readings A vs B | 2 vs 48 distinct hidden single-particle frequencies, not related by units (Q59 C4) |
| κ | a vs 2a; dt vs 2dt | the gap a(√5 − 1) (K1); one-step jump probabilities dt·r_x (K2) |

3. **Minimal postulate set.** A postulate set cuts M to a point only if it constrains all seven slots: base (the
   conditioning premise, with or without "Fix first"), the lift over X, c, T, n, ℛ and κ. That follows from 1, 2 and the
   product structure: a set that is blind to a non-singleton factor leaves whole fibres of it. The base and the lift are
   one slot except over X, because the archived likelihoods maximise over (D, σ) jointly. The named candidates are listed
   below, without choosing among them.

| Slot | Named candidate postulates (from the record or computed here) and what each gives |
|---|---|
| base | one-step conditioning or the uniform-marginal bridge → 1; n-step conditioning, n = 3..11 → 3; admissibility as data → 5; n ≥ 12 or Doob → X. With "Fix first": 1, 3, **4** (n ≥ 13, Doob), 5 |
| lift over X | the Fix-then-Lik composite → 0x66999966 (likelihood 1/400 of the maximum). No archived single principle breaks the 16-way tie |
| c | the branch wall sets W₁ = {40/3, 48}, W₃ = {40/(12 ± √37), 120}, W₅ = {120/(56 ± 3√37), 240 + 40√37}, W_X = {120/(4 + 3√29), 48}, W₄ = {120/17, 120/11}. Each wall type is a candidate, and on some branches it gives ∅ or two values |
| T | T = I (the original action, no transport); T = Q (Q92's "one clock step carries one URT step"); T = P_σ (connection + nonnegativity + the selected lift); T = T_H (connection + Born compatibility); any T_λ on the URT segment |
| n | minimal Frobenius norm (the principal branch) → **n = 0**, uniquely (N6) |
| ℛ | reflection positivity / Wick rotation → A; the complex structure ω = Im⟨·,·⟩ → B (Q59 C4) |
| κ | unit contact gap → **a = φ/2** (K1); the largest stochastic step → **dt = 1/r_max ≈ 0.228603081** (K2); the archived dt = 1/13 is a declaration |

## The new parts, exactly

**T1 (CLASSIFICATION of the covariant transports).** Write a real-linear map on ℂ⁶⁴ as T y = A y + B ȳ. Then
T(e^{iα}y) − e^{iα}T y = (e^{−iα} − e^{iα}) B ȳ. At α = π/2 and y = e_j this is −2i times column j of B. So clock-gauge
covariance (y_t → e^{2iα_t} y_t, θ_t → θ_t + α_{t+1} − α_t, for every real α_t, which includes the large gauges) holds iff
B = 0. The covariant transports are exactly End_ℂ(ℂ⁶⁴). Q104's "every linear T" is therefore the whole solution space, not
a sample. The certificate checks the defect formula symbolically and checks the clock difference on a 3-step chain for
B = 0 (covariant) and generic B (not covariant).

**T2–T3.** [S ⊗ I, I ⊗ T] = 0 for every T, and mode m sees f − e^{iψ_m} T f with ψ_m = 2θ − 2πm/24 (symbolic and exponent
checks). K_T = 1⊗H + r² D_T^* D_T ⪰ 1⊗H gives the Q56 bounds for every T. That is Q104 Part 1b's general proof; its float64
checks on the full 1536-dimensional kernel ran in Part A.

**T4 (the laws differ, exact).** Q w₆₃ = Qᵀ w₆₃ = 0. w₆₃ᵀ P_β w₆₃ = 64 − 4|β| for σ₀, σ₁, β = parity and β = low bit.
The averaged parity mass is r²(1 + G − O cos ψ). That gives 2 − 2cos ψ for I and σ₀, 1 for Q, 2 + 2cos ψ for P_σ₁, and
1 + 2λ cos ψ + λ² on the URT segment (λ = 0, 1/3, 1/2, 2/3, 1). Two of the three laws I, Q, P_σ₁ agree only where
cos ψ ∈ {0, ±1/2}. Every native mode has ψ_m/π = 2(3 − √5) − m/12, which is irrational, so they never agree there.

**T5.** The URT predecessors of 2x and 2x + 1 are exactly x and x + 32 (32 disjoint 2 × 2 blocks, so unitary URT
transports form U(2)³²). σ₀ has order 6, σ₁ has order 12 and σ₁⁶ is the complement.

**N1–N2 (CLASSIFICATION of the real logarithms).** θ/π = 3 − √5 is irrational and lies in (0, 1), so sin θ ≠ 0. If
e^L = M then L commutes with M, hence with J, so L = aI + bJ, and e^{aI+bJ} = e^a R(b). Matching determinants gives
a = ln π − 1. Then cos b = cos θ forces b ≡ ±θ, and sin b = sin θ ≠ 0 excludes −θ. So b ∈ θ + 2πℤ. The real logarithms
are exactly the L_n, a ℤ-torsor.

**N3–N6.** For every n: e^{L_n} = M, [L_n, J] = 0 and det e^{tL_n} = (π/e)^{2t}. tr L_n = 2(ln π − 1), and ln π − 1 ≈ 0.1447298858 > 0
(arb), so the symplectic premise fails at every n and separates none. e^{tL_n} e^{−tL_m} = R(2πt(n − m)), so two branches
give the same flow at time t iff t(n − m) ∈ ℤ. rank Q2 = 32 and Q2⁶ = J (fmpz), so every Q^k is singular and has no
logarithm: the history side constrains no branch. ‖L_n‖_F² = 2(ln π − 1)² + 2(θ + 2πn)², and 0 < θ < π makes n = 0 the
unique minimiser.

**K1.** In exact ℤ[φ] arithmetic (sign of x + yφ decided by integer squares): 30 edges; 60 of 4096 configurations minimise
F = E − φ|M| at −6 − 4φ; the gap is 2φ − 2 = √5 − 1. For every a > 0, aF has the same minimisers and gap a(√5 − 1). Unit gap
⇔ a = φ/2.

**K2 (exact refinement of Q126).** In ℤ[φ]: |{H ≤ −10}| = 444, 1032 single-spin edges inside it, maximum degree 6, every
state has a neighbour, and inversion preserves the set and H. Symbolically, π_x q_xy = 1/(Z(e^{βH_x} + e^{βH_y})), which is
symmetric, so detailed balance holds for every dt. T_dt = I + dt·q has row sums 1 for every dt, off-diagonal entries > 0,
and diagonal 1 − dt·r_x. So **T_dt is stochastic exactly for 0 < dt ≤ 1/r_max**, with r_max ∈ [4.374394236643, 4.374394236643]
(arb, β = 1 as archived) and 1/r_max ≈ 0.228603081. The archived range 0 < dt ≤ 1/13 is a strict sub-interval. Jump
probabilities dt·r_x are strictly increasing in dt, so every two step sizes give different one-step statistics.

## Proof / construction

`certificate.py`, run from this folder (about 50 s):

- **Part A** runs the five archived certificates through `runpy` from the repository root, unmodified. Each must exit 0
  with its own checks passing.
- **Parts T, N and K** are the exact checks above: sympy for the symbolic identities, `fractions` and `python-flint`
  `fmpz_mat` for the integer ones, exact ℤ[φ] sign tests, and `arb` for ln π − 1 and r_max.
- **Part L** reads `ledger.toml` and requires all 27 cells on the transport, the time generator or c to be mapped to a part
  of this certificate or to `s2.gate_a_c_fibre`. A cell added to the ledger later fails the check until it is mapped.
- **Part P** asserts the witnesses and lists the seven slots.

Every number above is asserted, and the certificate exits non-zero if any changes. `python certificate.py
--negative-control` asserts a deliberately false statement and exits 1.

## Scope (the hypotheses this holds under)

- "Every recorded constraint" means the record: the P2.1 ledger (Q58–Q127 plus the adjacent rows) and the three earlier s2
  certificates. A native principle outside the record could cut M further. This is an independence theorem for the
  record, not a proof that Gate A cannot be closed.
- C_b and 𝒯 are coordinates of two different archived constructions: K_c (2026-11-10) and the clock term with a transport
  (2026-11-07, Q104). The record relates them only through Q92: the K_c family is the T = Q law only at the forbidden phase
  ψ ≡ 0. A postulate that identifies the two constructions would merge these two slots. It would count as a named postulate
  in its own right.
- ℛ is cited at Q59's strength, "at least two". It is a lower bound, not a classification. Q57's "Hamiltonian vs gradient
  flow" cell is read as part of ℛ.
- K is certified separately on the two archived instruments. The record has no map between the contact scale a and the
  heat-bath step dt. A5 invariance of the Q126 rates is Q126's statement. It follows because H depends on the spins only
  through the icosahedron's edge set and Σs_i; it is not re-checked here.
- T3 is a general proof (Q104 Part 1b) with float64 confirmation. T1, T2, T4, T5, N and K are exact.
- No slot value is chosen, no measured value is used, and δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q104 (`research_archive/2026-11-15_q104_clock_transport/`) | gauge, vacuum, periodicity hold for every linear T; four laws | THEOREM + OBSTRUCTION | yes, unmodified (Part A, 808 checks) |
| Q127 (`research_archive/2026-11-15_q127_unitary_connection/`) | unitary URT transports U(2)³²; lifts vs coins; holonomy | THEOREM + OBSTRUCTION | yes, unmodified (Part A, 185 checks) |
| Q59 (`research_archive/2026-11-12_q59_time_generator/`) | L_n family; no symplectic form; Q has no logarithm; readings A, B | OBSTRUCTION + THEOREM | yes, unmodified (Part A) |
| Q119 (`research_archive/2026-11-14_q119_native_scale/`) | contact scale a free; gap a(√5 − 1) | OBSTRUCTION | yes, unmodified (Part A); re-derived in ℤ[φ] (K1) |
| Q126 (`research_archive/2026-11-14_q126_no_unique_kinetic_clock/`) | every 0 < dt ≤ 1/13 valid (float64) | OBSTRUCTION | yes, unmodified (Part A); exact fibre (0, 1/r_max] here (K2) |
| P2.1 ledger, c-fibre, lift fibre, Fix-first (`claude_team/results/2026-12-04_s2_*`) | base, lift, c | pending review | registered team checks, not re-run here |

I searched the log, the state document, the archive and `claude_team/` for "independence", "moduli", "End_C",
"antilinear", "real logarithm", "r_max" and "1/13" together with transport, branch and kinetic terms. Q104, Q127, Q59,
Q119 and Q126 are the only treatments. None classifies the covariant transports among real-linear maps, none proves the
L_n are all the real logarithms (Q59 states it), and none computes the exact step-size fibre of the Q126 instrument.

## What stays open

- **P2.3 on M.** Each named candidate is now a cheap test, and "X does not select" is a result. Start with maximum
  entropy rate (the anti-selector of lifts) and KMS (sees only βc), as the notebook's Ideas record.
- **ℛ as a classification.** Q59 C4 gives only "at least two" readings. Classifying the conservative real-time generators
  of the quadratic clock transfer up to units would turn ℛ into an exact factor.
- **K across instruments.** No recorded map relates a and dt. A native map between them would merge the two K-fibres.
- **Branch 1 vs branch 4** (the U_h support under σ₀, the σ₀ clock), if still wanted, as one farm job (Lead directive).
