# Link reflection positivity after C13: the P-tied piece passes, while the ε-tied piece fails unless e₀ = 0 and the T-tied piece (holonomy included) fails unless e₀ = w = 0

- Problem: P1.3 (P1.3e: RP of the tied pieces that survive C13, at p = 0, from RESUME HERE)
- Lane: s1
- Type: CLASSIFICATION, with an OBSTRUCTION corollary for the ε- and T-ties
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, archived v61 lattice, flat links, p = 0 sector, one-particle forms of one stated reflection)
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 20 checks, 1.7 s; numpy + sympy + python-flint); `team_ci.py run --only s1.v61_tied_link_rp` pass (1.61 s); team CI run 47628061353 on b827b39: ✅ PASS (3.21 s)
- Check: `s1.v61_tied_link_rp`

## Setting

After C13, P1.3c Cor. 2 (`s1.v61_all_ties_reduced_norm`, cited) puts every tie into one form on the p = 0 sector at flat links:

  X = A ⊗ 1 − b P₋ ⊗ T₆ − b̄ P₊ ⊗ T₆⁻¹,  A = a + e₀ Ω_π,  P± = (1 ± γ₀)/2,

with Ω_P = γ₅γ₀, Ω_ε = γ₅, Ω_T = iγ₀. Here b = r_t in the untied, P and ε cases, and b = r_t + iw in the T-tie, where
w = e_s = Σ_β t_β ε_s,β is the tied temporal hop along the holonomy direction. Also e₀ = e_on + 3e_si and a = m − 3r_s. In the v61
basis, γ₀ = σ₁ ⊗ 1₂ and γ₅ = σ₃ ⊗ 1₂ (checked exactly), so every block is (2 × 2) ⊗ 1₂ and the 2 × 2 factor carries everything.

**The reflection, fixed before computing.** This is the *link* reflection t ↦ 1 − t on the antiperiodic cover of the 6-slice
ring. Its planes are 0|1 and 3|4, and its positive half is {1, 2, 3}. It uses the standard γ₀ twist and is antilinear:
θψ(t) = ψ̄(1 − t)γ₀ and θψ̄(t) = γ₀ψ(1 − t). With G(t, s) = ⟨ψ(t)ψ̄(s)⟩ = X⁻¹ on the cover, the two one-particle forms
(F linear in ψ, resp. in ψ̄, supported on the positive half) are

  F̄[t, s] = −γ₀ G(1 − t, s),  F_ψ[s, t] = G(s, 1 − t) γ₀,  t, s ∈ {1, 2, 3}.

The overall sign is the factor order ⟨F θF⟩ for odd F. It is **not** a free choice. At the archived v61 point (a₀ = 1 − M, r_t = 1;
Lüscher's r = 1 positive transfer matrix) both forms are PSD, and with the opposite sign both fail (Part A).

**What is tested.** If the measure is reflection positive for θ, then both forms are Hermitian PSD. That is a **necessary**
condition. So a failure is an obstruction, and a pass is the one-particle condition only.

## Statement

**Theorem (P1.3e).** On the archived 6 × 2³ v61 lattice, at flat links, on the p = 0 sector after C13:

**(i) θ-parity of the on-site insertions (symbolic).** θ(ψ̄Aψ) = ψ̄′γ₀A†γ₀ψ′, and γ₀A†γ₀ equals:
- A for P (e₀γ₅γ₀ is θ-even);
- A − 2e₀γ₅ for ε (θ-odd);
- A − 2ie₀γ₀ for T (θ-odd).

**(ii) Untied (χ = 1) after C13 (symbolic).** Each γ₀ sector's form is rank one with a real vector:
F̄ = (r_t/(a⁶ + r_t⁶)) [v₊v₊ᵀ ⊗ P₊ + v₋v₋ᵀ ⊗ P₋], where v₊ = (r_t², ar_t, a²) and v₋ = (a², ar_t, r_t²). F_ψ is the same with the
sectors swapped. So both forms are PSD **iff r_t ≥ 0**, for every a (including v61's a₀ = 1 − M < r_t), with rank 2. This is the
archived Wilson RP cone |κ_t| ≤ r_t at its C13 boundary (P1.3d).

**(iii) T-tie, as built (uniform tied phase on every temporal link).** The sectors decouple:
- γ₀ = +1: α − βT⁻¹, with α = a + ie₀ and β = r_t − iw;
- γ₀ = −1: ᾱ − β̄T.

F̄ is Hankel in k = t + s, with h_k = β^{7−k}α^{k−2}/(α⁶ + β⁶) on γ₀ = +1, and β̄^{k−1}ᾱ^{6−k}/(ᾱ⁶ + β̄⁶) on γ₀ = −1
(symbolic, complex α and β). Hermiticity needs every h_k real. Since h_{k+1}/h_k = α/β, α/β must be real, and then
h₂ = 1/(β(1 + (α/β)⁶)) is real only if β is real. So **both forms are Hermitian iff w = 0 and e₀ = 0** (for every a with X invertible;
β ≠ 0 since r_t > 0). Otherwise RP fails. The census includes the point e₀ = −aw/r_t, where α/β is real but β is not.

**(iv) P-tie.** Both forms are Hermitian identically in (a, r_t, e₀) (symbolic). They are PSD of rank 2 at every census point
(exact char-poly signs): a ∈ {1 − M, 2, −1/2}, r_t ∈ {1, 3/2}, e₀ ∈ {1/3, 3, −1/7, 1/2}. With (i), the P-tied action is the untied
one plus a θ-even on-site term, and the cross-plane hops are unchanged. So the action decomposes as S₊ + θS₊ + (the untied cross-plane
term). The standard RP lemma for such decompositions (Osterwalder–Seiler; Lüscher) would then give full RP for r_t > 0. **That
lemma is cited, not executed.** The executed statement is the Hermiticity identity plus the PSD census.

**(v) ε-tie (symbolic).** Each form's anti-Hermitian part is a·e₀·r_t times a matrix that is not identically zero. Entry (0, 1) of
F̄ − F̄† is −2ae₀r_t/(a⁴ − 2a²e₀² − a²r_t² + e₀⁴ − 2e₀²r_t² + r_t⁴). So **for a·r_t ≠ 0 the forms are Hermitian iff e₀ = 0**, and RP
fails for every e₀ ≠ 0, however small (the census includes e₀ = 1/100). The P1.3d notebook expectation "ε needs |e₀| ≤ M" is
**false**.

**Corollary 1 (C13 + one-particle link RP on an open source set).** e₀(y) and w(y) are linear in the R-odd invariants t_X, t_Y, which are
linearly independent (`s1.map_spec`). So:
- **P-tie:** no new condition. The P-tied on-site/spatial piece e₀γ₅γ₀ survives, and its pole energy rises to √(E² + e₀²) (P1.3c).
- **ε-tie:** ε_on,β + 3ε_si,β = 0 for each tied invariant. No ε-tied term acts on the p = 0 pole.
- **T-tie:** ε_on,β + 3ε_si,β = 0 **and ε_s,β = 0**. The tied temporal hop along the holonomy direction (P1.3b Cor. 1) is removed.
  As built, the imaginary-chemical-potential channel is not RP.

What remains in the ε- and T-ties is only the direction e_on = −3e_si, which shifts the static levels e_j = −2je_si, plus ε_sg
(invisible at flat links). Neither is tested here (see Scope). So after C13 and this RP test, **the only tied piece that acts on the
p = 0 pole is the P-tie's e₀γ₅γ₀**. It is even in the source and has no phase.

**Corollary 2 (the three expectations in RESUME HERE).** "P passes for every e₀": consistent (Hermitian identically, PSD at every
census point). "ε needs |e₀| ≤ M": false; ε needs e₀ = 0. "T needs zero holonomy": true, and sharper, since T needs w = 0 **and**
e₀ = 0.

## Proof / construction

All parts are executed by `certificate.py`.
- **Part A.** v61 gammas: γ₀ = σ₁ ⊗ 1₂ and γ₅ = σ₃ ⊗ 1₂ exactly. v61 `wilson_operator_from_links` at flat links minus M leaves the
  24-dimensional p = 0 span invariant and equals a₀ − P₋T₆ − P₊T₆⁻¹ there (float, < 10⁻¹²; the exact ring form of every piece is
  P1.3c's CI-certified Part B). The forms at the archived point are PSD of rank 2 (exact, flint). The opposite sign fails.
- **Part B.** γ₀A†γ₀ − A, symbolic in real a and e₀.
- **Part C.** The 6 × 6 scalar rings, inverted symbolically with generic complex α and β. The Hankel closed forms are checked
  entry by entry for both forms, along with the ratio identity and h₂ = 1/(β(1 + (α/β)⁶)). The untied rank-one factorisation is
  symbolic. The "iff" in (iii) is the two-line argument above, applied to these exact entries.
- **Part D.** The 12 × 12 rings for P and ε, inverted symbolically in real (a, r_t, e₀): P is Hermitian identically, and for ε the
  anti-Hermitian part divided by a·e₀·r_t is a well-defined, non-zero matrix.
- **Part E.** Exact census over ℚ(i) (python-flint, real 2 × 2-block form). It covers Hermiticity, PSD (the signs of the
  characteristic-polynomial coefficients of the symmetric real form) and rank: 4 P points, 3 ε points, 5 T points and 3 untied
  points (r_t = 3/2, a = −1/2 pass; r_t = −1 fails). ∎

## Scope (the hypotheses this holds under)

- **One reflection.** It is the link reflection t ↦ 1 − t with the γ₀ twist, applied to the joined operator **in the gauge in which it is
  built** (uniform tied phase on every temporal link). The site reflection and other twists (e.g. γ₀γ₅) are not tested. Neither is a
  reflection composed with a gauge transformation, which could matter when the total holonomy e^{6iθ} is real (θ = arctan(w/r_t) ∈ (π/6)ℤ).
- **One-particle forms only.** These are a necessary condition for RP. Full RP of the P-tie rests on the cited lemma (not executed).
- **p = 0 sector, flat links, after C13.** By P1.3a (ii) the static sectors p ≠ 0 have no temporal hop, so their cross-plane two-point
  function vanishes and they give no condition. This follows from the cited structure and is not executed here. Off flat links, nothing is
  claimed.
- Hypothesis L, the tie rows (P1.2a/b) and the reading of C13 (one pair of exponentials) are premises, as in P1.3a–d. "Holonomy" and
  "chemical potential" name exact operator actions. No photon, charge or A₀ identification is made, and no gate is closed. δ⋆, δ_cl
  and Δ are untouched. There are no fitted or measured inputs and no random matrices. v61's frozen M_EXACT enters only as one census
  point and as the archived anchor.

## Prior-work ledger

Searched `docs/`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` for: reflection positivity, link reflection, OS positivity,
twisted mass, θ-odd/θ-even.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/urt_reflection_positive_wilson_kernel.py` | untied free Wilson/overlap kernel; cross-time term through P±, the "standard free-fermion reflection cone condition" | archived (E) | read; untied only, no tie; recovered here as (ii) |
| `research_archive/urt_lorentz_cone_matching.py` | Wilson RP cone \|c_t\| ≤ r_t | archived | cited via P1.3d |
| `docs/CATHEDRAL_CONSTRUCTIVE_TRANSFER_THEOREM_2026-10-28.md` | RP of a different (bosonic H64 transfer) model | conditional model | unrelated object |
| P1.3d `s1.v61_os_single_pole_clock` | O ∩ S; c_t = r_t; listed "tied pieces' RP" as open | CLASSIFICATION, CI pass, review pending | this result closes that open item at p = 0 for one reflection |
| P1.3c `s1.v61_all_ties_reduced_norm` | after C13, B = bP₋, C = b̄P₊ in every tie; the spectra | CLASSIFICATION, CI pass, review pending | cited (setting) |
| P1.3b `s1.v61_t_tie_holonomy_pole` | T-tie holonomy direction; w = e_s | CLASSIFICATION, CI pass, review pending | cited (Corollary 1) |
| `s1.map_spec` | linear independence of t_X, t_Y | LEMMA, CI pass, review pending | cited (Corollary 1) |

No archived file treats the RP of a tied (P, ε or T) v61 join. No shared-Queue item was taken.

## What stays open

1. The site reflection, and reflections composed with θ-compatible gauge transformations (the real-holonomy points of the T-tie).
2. Full (not one-particle) RP of the P-tie by an executed transfer-matrix construction, rather than the cited lemma.
3. The residual ε/T direction e_on = −3e_si (static sectors only) and ε_sg: RP off p = 0 and off flat links.
4. C12 is still not fixed. The P-tie leaves e₀ free, and RP adds no scale (P1.3d's cone argument applies unchanged).
5. This removes the T-tie holonomy channel that P1.3b's Ideas proposed as the photon-projector bridge (gate C), for this reflection in
   the as-built gauge. A gate-C bridge through the T-tie would have to come from a θ-compatible gauge or a different reflection.

## Final comparison

None. No measured value is used or compared.
