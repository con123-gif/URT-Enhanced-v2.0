# Q165: the native heat bath gives the hidden sector a different equilibrium, not the Δ² KMS state

**Status: OBSTRUCTION (A, D, E) + THEOREM (B, C). CLOSED INTERNALLY / PHYSICAL
IDENTIFICATION PENDING.** No gate is closed. Claude, 2026-12-01 (interactive
`[derive]` session, Gate E). This is the "Next" of Q164
(`2026-12-01_hidden_transfer_channel_audit/`).

Programme: Newton's Cathedral / URT, Cornelius Lytollis. This builds on the archived Q101,
Q123–Q126 and Q164 constructions made in earlier Claude and GPT sessions.

Certificate: `Q165_HEATBATH_HIDDEN_PUSHFORWARD.py` (check
`research.q165_heatbath_hidden_pushforward`). It ran in the Claude sandbox: exit 0
in 3.6 s, numpy/stdlib only, with exact Q(√5) arithmetic from `cathedral_engine.fields.Q5`.

## Native objects (all original, nothing new declared)

- **Q101 face source.** Icosahedron in the Q101 vertex order; C, L_face,
  P = I − C(CᵀC)⁻¹Cᵀ, P3 = P(5−L)/2, P5 = P(L−3)/2 and the oriented face operator W,
  all built by the rules of `MOVING_ARF_DERIVATION.py`. The source chart is
  x = Pl s with Pl = Iico Iicoᵀ (all-five portal, minimum-norm lift). Then
  f = (Cx)², h = Pf, h3 = P3 f and h5 = P5 f.
  - Pl is rebuilt exactly as the √5 and −1 spectral projectors of the vertex adjacency.
  - It matches the original 2026-11-07 `harmonic_moments`/`whiten`, executed unmodified, to 9e-16.
- **Q124a bath.** H = Σ_edges s_i s_j + φ c Σ s_i on the 444 states with H ≤ −10 and
  their 1032 one-spin links. Heat-bath rates 1/(1+e^{βΔH}), with β = 3 and dt = 1/13 as declared.
- **Q125a tie.** The certificate reproduces the exact census of the 1032 link
  amplitudes f_xᵀ W f_y / 2 (240/240/240/120/120 + 72 centre zeros). So C, W, Pl
  and the state list agree with the archived construction.
- **Q164 target.** KMS = (P3 + Δ²P5)/(4(1+Δ²)) with Δ = 3/20 − 80π/(1053φ) ∈ (0, 1/100).
  Its 4_5 population is q = Δ²/(1+Δ²) < 10⁻⁴.

"Push the Kraus map through the face source" has two literal readings. Both are settled below:
- **Readout:** the hidden state seen by the source of the current configuration, Γ(π) = Σ π(x) σ_x.
  Here σ_x is ĥ_xĥ_xᵀ (direction) or h_xh_xᵀ (intensity).
- **Transport:** the exact Q124a analogue. The Q96 register carried by the shortest SU(2)
  rotation between charge axes becomes a hidden register carried by the shortest rotation
  between source directions.

## Prior-work ledger

| Source | Relevant content | Executed |
|---|---|---|
| Q164 (`2026-12-01_hidden_transfer_channel_audit`) | archived T/B/A0 channels unital; KMS-stationary completions with free rate t | CI (pending at Q164 commit) and rerun here, exit 0 |
| Q124a (`2026-11-14_q124_charged_barrier_extension`) | 444/1032 bath, Kraus map, charge-unpolarised stationary state | rerun here, PASS |
| Q125a (`2026-11-15_q125_native_hidden_charged_join`) | exact 1032-link source census | reproduced exactly (sympy-free) |
| Q101, Q120, Q123, Q126 | source chart; barrier 2(√5−1); 29/15 prefactor; dt not unique | cited |
| RESEARCH_STATE §3 "Thermal states" | global Gibbs on 190×64×24 gives p_(5\|+) ≈ 0.4515, not 6.196×10⁻⁶ | legacy track. Same direction as (B) below, on different operators |

## Statements

**A (exact source table).** On the 444 bath states the hidden face source falls into
five classes, (|h3|², |h5|²):

| level | states | \|h3\|² | \|h5\|² | p5 = \|h5\|²/\|h\|² |
|---|---|---|---|---|
| ground, H = −6−4φ | 60 | 32/5 | 32/15 | **1/4** |
| E1a, H = −8−2φ | 120 | 112/25 − 32√5/25 | 112/15 | p5a = 490/739 + 105√5/1478 ≈ 0.82191 |
| E1b, H = −8−2φ | 120 | 32/5 + 32√5/25 | 0 | 0 (pure 4_3) |
| barrier, H = −10 | 120 | 32/5 | 32/15 | 1/4 |
| barrier, H = −10 | 24 | 0 | 0 | h = 0 |

The 24 states with h = 0 are exactly the inversion-odd outer words s(−v) = −s(v),
with both centre values. Their lift is pure l = 1, and Sym²(3) contains no A5 4, so f ∈ range C.

**B (readout theorem).** For every class, Σ_x h_xh_xᵀ = αP3 + βP5 exactly: no 4_3/4_5
coherence, and isotropic on each quartet. The reason:
- the hidden 8 is two copies of the A5 irrep 4, so its symmetric A5-invariants are P3, P5 and J(P3−P5);
- J(P3−P5) is odd under central inversion, which preserves the bath, its energy and the source.

Consequently, for **every measure on the 444 states that depends on x only through H**,
the readout is Γ = aP3 + bP5 with

  1/4 ≤ p5 ≤ p5a/2 ≈ 0.41096   (intensity readout: 1/4 ≤ p5 ≤ 35/86).

This covers every Gibbs state at every β ∈ ℝ, the stationary state of the Q124a bath for
every dt, and microcanonical shells. The proof is that each level's average p5 is exact:
1/4, p5a/2 (intensity 35/86) and 1/4. **The Δ² KMS state (p5 < 10⁻⁴) is the readout of no
such state.** At the declared β = 3: p5 = 0.2643616383 (direction) or 0.2649569442
(intensity), and b/a = 0.359 against Δ² = 6.2×10⁻⁶.

**C (zero temperature, parameter-free).** Every one of the 60 ground states has
p5 = 1/4 exactly. The symmetric ground readout is exactly

  ρ_nat = (3P3 + P5)/16,  i.e. T_nat = P3 + (1/3)P5.

The native frustrated ground orbit fixes the hidden 4_5 : 4_3 ratio at **1/3**, not Δ².
Read as a Gibbs state of L_face, this is b = (ln 3)/2 per unit gap, against Δ²'s
b = ln(1/Δ) ≈ 5.996. No constant enters: 1/3 follows from the quadratic source
and A5 Clebsch–Gordan on the frustrated orbit. It is robust to the lift: x = Pl s,
x = s, x = (Pl + P3′)s and x = (P5 + P3′)s all give p5 = 1/4 on the ground orbit. The
pure l = 2 lift gives p5 = 1 and the pure l = 1 lift gives h = 0. The l = 0 part drops out
exactly because P(C·1) = 0.

**D (no closed induced channel).** Configurations with identical hidden source have
different one-step readouts. The maximum entry difference is 0.2593 at β = 3, far above
rounding. So Γ(Mπ) is not a function of Γ(π), and no map Φ on the hidden carrier, linear
or not, satisfies Φ∘Γ = Γ∘M. The hidden readout of the bath is a non-Markovian
marginal. "The induced hidden channel" does not exist as a closed one-step map.

**E (transport is unital).** The literal Q124a analogue fails on two counts:
- h = 0 on 24 states, so 132 of the 1032 links have no source direction and no transporter.
  The other 900 links have a shortest rotation (minimum cos 0.0177 > 0).
- Any transport-type register coupling has the reduced channel Σ w · R τ Rᵀ, with
  K_(y←x) = √(dt q)|y⟩⟨x| ⊗ R_yx, R orthogonal. This is mixed-unitary, hence unital.
  The same mechanism makes Q124a's charge register unpolarised.
- Fill the 132 undefined links with I or U_θ. The reduced channel at bath stationarity then
  has unique fixed point P/8: the second eigenvalue modulus is 0.99690 (I) or 0.99681 (U_θ).
  It drives KMS to P/8, so the register goes to infinite temperature.

A register driven by a classical noise process without back-action cannot thermalise.

**F (conditional: readout-reset register).** One premise is added: at each bath jump the
register is re-prepared in the new configuration's source direction, and it is left
unchanged on jumps into h = 0 states. The reduced one-step channel at bath stationarity is

  Φ(τ) = (1−κ)τ + κ ρ_in,  κ = dt Σ_{y: h_y≠0} π(y) r_y,

with ρ_in = Σ_{h_y≠0} π(y) r_y ĥ_yĥ_yᵀ / Σ_{h_y≠0} π(y) r_y, the inflow-weighted readout.
Global balance makes the inflow into y equal to π(y) r_y. This channel **is** non-unital and has the unique
attractor ρ_in = aP3 + bP5:
- p5 = 0.2630862633 at β = 3;
- as T → 0, p5 → 1/8 + p5a/6 = 0.2619854688 exactly, from the inflow weights
  ground 60×6, E1a 120×1, E1b 120×2.

Not KMS. The rate κ is dt-dependent (Q126), so it is not a derived physical rate either.

## Answer to Q165

- The Q124a heat bath pushed through the Q101 face source induces **no closed hidden
  channel** (D).
- The transport version is **unital** and heats the hidden sector to P/8 (E).
- The readout of every bath equilibrium is a hidden state aP3 + bP5 with **p5 ≥ 1/4** (B).
  The Δ² KMS state is never produced.
- So native dynamics does **not** fix Q164's rate t. The only KMS-stationary family (Q164 D)
  has a stationary state that the native bath does not reach.

What the native bath **does** fix is a different hidden equilibrium: Γ(π_β), with the
exact zero-temperature limit T_nat = P3 + (1/3)P5 (C). Under the ARF form-freedom rule
this is the native candidate. It replaces the declared Δ² transfer on the moving track
rather than failing to reproduce it. That is a physical identification still pending.
Δ² belongs to the legacy 2026-11-07 construction, so Q165 is a cross-track compatibility
test (`RESEARCH_TRACK_BOUNDARIES_2026-11-14.md`), and the answer is "incompatible".

**The precise reason.** The bath is classical: its Kraus map damps configuration
coherences, and populations follow a Markov chain. A hidden register can become
non-unital only in two ways:
1. by measurement or re-preparation, which is the readout (B, C, F). This fixes p5 from
   source geometry, giving 1/4 at the ground orbit;
2. by energy exchange with the bath, i.e. register-dependent bath rates. This needs a
   hidden energy in contact units, E_hid = κL, and the archive defines none.

With energy exchange, A5 × inversion symmetry reduces the hidden equilibrium to one number,
e^{−2κβ}, and Δ² requires κβ = ln(1/Δ). That is a hand-set number.

## Dead ends (do not retry)

- Reading the induced hidden dynamics as a closed channel (D).
- Shortest-rotation transport of the source direction (E). It is undefined at the 24
  inversion-odd saddles and unital everywhere.
- Choosing β, dt or a non-equilibrium mixture to hit Δ². The convex hull of source states
  contains KMS, e.g. (1−4q)·uniform(E1b) + 4q·uniform(ground). But reaching it needs a
  tuned weight 4q, a fit.
- Fitting κβ. Note e^{−2·3} = 0.0024788 lies within 0.42% of Δ = 0.0024892. That is a
  near-coincidence with Δ, not Δ², it depends on an undeclared unit κ = 1, and it is not evidence.

## Scope

- Finite exact results for the stated operators. The 190-cochain/H64/24 structure enters
  only through the Q101 portal chart.
- No claim about physical temperature, physical time, entropy production or horizon
  thermodynamics.
- No fitted constants, no measured values, no random matrices. U_θ and I are the only
  fills tested in E. Unitality holds for any orthogonal fill by algebra.

## Next attempt (Q166)

Map the h = 0 states to P/8. Then the direction readout Γ is a CPTP preparation map from
bath distributions to hidden states. By data processing, D(Γ(π_n) ‖ Γ(π_β)) ≤ D(π_n ‖ π_β),
and the right side decreases monotonically. So the native readout carries a **bounded**
hidden H-theorem even without a hidden channel. Q166 [derive] (E):
- **Certify** that Γ annihilates every bath mode that is odd under global spin flip. The
  source is even, f(−s) = f(s). So the slow Q123 branch-persistence mode is invisible to the
  hidden sector, and the hidden relaxation gap is the first flip-even gap.
  - Sandbox probe at β = 3, uncertified: persistence 0.99991957 and a triplet 0.99927219
    are odd and give |Γ(v)| ~ 1e-13.
  - The first visible mode is the even triplet 0.99921239.
- **Decide** whether D(Γ(π_n) ‖ Γ(π_β)) is monotone.
  - Sandbox probe at β = 3, starting from one E1b configuration: it **rises** by 1.39e-2 at
    n ≈ 7. That is hidden entropy backflow, the non-Markovian signature of D.
  - No rise beyond rounding at β = 1, from a single ground state, or from symmetric class starts.
- **Bound** the backflow by D(π_n ‖ π_β) and state its scope.

That gives Gate E its first entropy-production statement built only from native moving-track objects.
