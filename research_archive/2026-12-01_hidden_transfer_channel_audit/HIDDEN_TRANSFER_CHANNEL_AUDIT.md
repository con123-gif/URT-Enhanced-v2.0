# Hidden transfer is not a thermalising channel

**Status: OBSTRUCTION (A, B, C, E) + NON-UNIQUENESS (D). CLOSED INTERNALLY /
PHYSICAL IDENTIFICATION PENDING.** No gate is closed. Claude, 2026-12-01
(scheduled `[derive]` session). This is the "Next" of the 2026-11-24 H64/clock
Markov obstruction.

Certificate: `HIDDEN_TRANSFER_CHANNEL_CERT.py` (check
`research.hidden_transfer_channel_audit`). It rebuilds the original 2026-11-07
icosahedral face complex with the same cellular code, checks the projector
algebra exactly in `fractions.Fraction`, encloses Δ, θ and π/e with rational
bounds, and then checks every statement below numerically on the native 20×20
operators. It ran in the Claude sandbox (exit 0, under 1 s). CI runs it again.

## Native objects (2026-11-07, unchanged)

- `P = I − C(CᵀC)⁻¹Cᵀ` is the rank-8 hidden face projector. `P3 = P(5I−L)/2` and
  `P5 = P(L−3I)/2` are orthogonal rank-4 projectors with `P3 + P5 = P`.
- `K` is the integer chiral-turn matrix, with `K² = −15P` and `K P3 = P5 K`. `J = K/√15`.
- `Δ = 3/20 − 80π/(1053φ)`, enclosed in `(0, 1/100)`. `θ = 2π/φ²`, `s = Δ^{1/12}`, gain `π/e`.
- The hidden transfer is `T = P3 + Δ²P5`, and its positive square root is `B = P3 + ΔP5`.
- The KMS state is `ρ = T/Tr T = (P3 + Δ²P5)/(4(1+Δ²))`.
- The rotating 24-clock transfer is `A0 = (π/e)U_θ(P3 + sP5)` with `U_θ = cosθ P + sinθ J`.

## Prior-work ledger (continuity preflight)

| Source | What it declares | Executed? |
|---|---|---|
| `2026-11-07_spinning_whole_machine/cathedral_all_in_one.py` | T, ρ, A0 as amplitude / contraction operators; no channel | archived run |
| `2026-10-27_cathedral_literature_math.py` | two-outcome instrument: success `F = B`, completion `K1 = √(1−Δ²)P5 + Pv + Prest`; comment says it fixes ρ_geo | completeness was only a code comment until now; checked here (hidden block) |
| `2026-10-13_entropy_gravity/cathedral_gravity_bounce_calculations.py` | instrument `{(P3+rP5)/N, (rP3+P5)/N}`, `r = Δ` at `s*`. KMS arises as the **post-selected** branch from the uniform parent | archived script (model 8×8 P3 = diag) |
| `2026-11-24_h64_clock_markov_obstruction/` | Hbits is Markov; the golden clock is not | CI |

So the archive **does** declare trace-preserving completions of B. The question
is what they do.

## Statements

**C (classical reading).** `C·1 = 3·1` gives `1ᵀP = 0` exactly, and `CᵀK = 0`
gives `1ᵀK = 0`. So T, B and A0 have every face-basis column sum exactly 0. Each
of them is nonzero, so each has a negative entry. None of them is a stochastic
or substochastic matrix, and none maps probability vectors to probability
vectors.

**A (declared normalisation of B).** Let Φ be any CPTP map on the hidden carrier
(Σ K_k†K_k = P) that has B as one Kraus operator; the other Kraus operators are
arbitrary. If Φ(ρ) = ρ for the KMS state, then `Tr(P3 Φ(X)) = Tr(P3 X)` for every
state X. Hence for every state with 4_5 population p ≠ q = Δ²/(1+Δ²),

  D(Φⁿ X ‖ ρ) ≥ p log(p/q) + (1−p) log((1−p)/(1−q)) > 0   for all n.

*Proof.* Trace preservation gives `Σ_{k≥1} K_k†K_k = P − B² = (1−Δ²)P5`, so
`K_k = K_k P5`. Write Ψ(Y) = Σ K_k Y K_k†. Then
`BρB = (P3 + Δ⁴P5)/(4(1+Δ²))`, and stationarity forces
`Ψ(P5) = (1−Δ²)P5`. So P3 Ψ(Y) P3 = 0 for 0 ≤ Y ≤ P5, and by linearity for every Y
supported on 4_5. The populations then update as
p5′ = Δ²p5 + (1−Δ²)p5 = p5. The bound follows from data processing under
the pinching {P3, P5}, which commutes with ρ. ∎

The archived 2026-10-27 completion is the dephasing member of this class:
- KMS is fixed;
- p5 is frozen (0.32 → 0.32 on the test state);
- D(ρ_n‖KMS) stays above the binary floor 3.21.

The native amplitude-damping completion `√(1−Δ²) J P5` has no stationary KMS
state: it drains 4_5.

**B (rotating transfer).** `A0ᵀA0 = (π/e)²(P3 + s²P5)`, so ‖A0‖ = π/e > 1. At
the declared gain, A0 is not a Kraus operator of any trace-non-increasing CP map.
Normalise it to M = U_θ(P3 + sP5). Then for every CPTP completion,
Tr P5 Φ(ρ) ≥ Tr P5 MρMᵀ ≥ sin²θ/(1+Δ²). Since sin²θ > 1/4 > Δ², this exceeds q,
so **no** completion of the rotating transfer keeps KMS stationary.

**D (rescaled instrument: non-uniqueness).** For the 2026-10-13 normalisation
c = (1+Δ²)^{-1/2}, the Kraus sets

  {cB, √t·c(J P5 + Δ J P3), √(1−t)·c(Δ P3 + P5)},   t ∈ [0,1],

are CPTP and keep KMS stationary, and they relax p5 as
p5′ = (1−t)p5 + t q. Every rate t ∈ [0,1] occurs. B does not fix t. The archived
instrument is t = 0, which conserves populations.

**E (unitality).** All three declared channels are unital (they fix P/8 ≠ KMS):
- the 2026-10-27 dephasing completion;
- the 2026-10-13 instrument;
- Ad(U_θ).

So no product or convex combination of declared channels has KMS as its unique
attractor. For example, instrument ∘ rotation drives the KMS state itself to P/8.

## Conclusion and scope

The archive supplies a positive amplitude operator (T, B, A0) and unital
completions of it. It supplies **no** channel that relaxes to the Δ² KMS state.
The KMS state appears only as a post-selected branch or as a non-attracting
fixed point.

A thermalising hidden channel would need two things the archive does not have:
1. a non-unital 4_3 ↔ 4_5 transfer;
2. a dynamically fixed rate t.

Supplying both by hand would be exactly the invented reset or Doob normalisation
the 2026-11-24 entry ruled out. This adds to that entry's thermodynamic
obstruction. It is not a no-go for a channel induced from a larger native system:
for example, a channel obtained by tracing a native environment out of the Q124a
heat bath or the H64 Markov chain is not covered.

## Next attempt (Q165)

Push the archived Q124a 444×Q96 heat-bath Kraus map (dt = 1/13, as declared)
through the Q101 face source onto the hidden 4_3 ⊕ 4_5 carrier. Decide whether
the induced hidden channel is non-unital, and whether its stationary state is the
Δ² KMS state. In the language of D, this decides whether native dynamics fixes t.
