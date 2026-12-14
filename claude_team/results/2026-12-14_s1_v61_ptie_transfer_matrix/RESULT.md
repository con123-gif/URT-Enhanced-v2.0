# The P-tie's transfer matrix at p = 0, exact: det X_N = Tr 𝒯^N on a 4-dimensional Fock space per copy; its spectrum is P1.3c's pole (τ± = a r_t z₀^{±1}, one-particle eigenvalue a r_t); 𝒯 > 0 iff a r_t > 0; and e₀γ₅γ₀ is exactly the Wilson twisted mass at p = 0, entering 𝒯 only through a Bogoliubov pair operator. W18 open item 4 is answered

- Problem: P1.3 (W18 open item 4: read off the transfer matrix of the P-tie, check its spectrum against P1.3c's pole, and decide whether e₀γ₅γ₀ is a twisted mass)
- Lane: s1
- Type: THEOREM
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact; archived v61 lattice, flat links, p = 0 sector after C13, P-tie)
- Review: agreed (Lead review 2026-12-14 04:08, `REVIEW.md`, check `lead.review_s1_v61_ptie_transfer_matrix`; 3 nits, no statement change; the link-RP comparison in (iii) rests on W18, pending). Nits 1–3 folded 2026-12-14
  (s1 housekeeping, LEAD DIRECTIVE 04:08; wording only): nit 1 "(W18, review pending)" at each use of link RP; nit 2 (vi)
  stated as the identity it is, with its proof; nit 3 the two-line positivity proof in (iii), with Descartes' inertia
  demoted to a check (Proof, step 6)
- Executed: sandbox 2026-12-14 03:20 UTC: exit 0, 58 checks, 2.7 s, under `python -W error` (sympy, numpy, mpmath, python-flint). With python-flint blocked (Bareiss fallback): exit 0, 57 checks, 4.3 s; the one fewer check is the flint-vs-Bareiss cross-check. `team_ci.py run --only s1.v61_ptie_transfer_matrix`: pass (2.97 s). Team CI run 49204850682 on 04f1c6cd: ✅ PASS (this check 4.19 s; all s1 checks pass). Re-run after the nit fold (2026-12-14 08:11 UTC; RESULT.md only, the certificate is unchanged): sandbox exit 0, 58 checks, 2.9 s under `python -W error`; `team_ci.py run --only` pass (3.19 s); `lead.review_s1_v61_ptie_transfer_matrix` pass (3.75 s). Team CI run 49242438901 on f420fa46b: ✅ PASS (this check 4.07 s, freshly run).
- Check: `s1.v61_ptie_transfer_matrix`

## Setting

P1.3c Cor. 2, P1.3e and W18 (cited, CI-certified there; the v61 anchor is re-executed in Part A) put the P-tie, after
C13 at flat links, on the p = 0 sector of the archived 6 × 2³ lattice in the form

  X = A ⊗ 1 − r_t P₋ ⊗ T − r_t P₊ ⊗ T⁻¹,  A = a + e₀ γ₅γ₀,  P± = (1 ± γ₀)/2,

on the antiperiodic ring (archived length N = 6), with a = m − 3r_s and e₀ real. In the v61 basis γ₀ = σ₁ ⊗ 1₂ and
γ₅γ₀ = σ₃σ₁ ⊗ 1₂, so the sector is two identical copies of a 2 × 2 ring ("one copy" below). X_N(AP) and X_N(P) denote one
copy on the ring of length N with antiperiodic and periodic wrap, and X(z) is the 2 × 2 symbol with T → z.

**Fock space.** In the γ₀ eigenbasis, u (γ₀ = +1) hops forward and d (γ₀ = −1) hops backward (W18). Lüscher's
particle–hole change on d (χ = d̄, χ̄ = −d, unit Jacobian) makes both modes hop forward. ℱ = Λℂ² has modes ĉ_u, ĉ_χ
(Jordan–Wigner, basis |n_u n_χ⟩ = |00⟩, |01⟩, |10⟩, |11⟩), occupation N̂ and parity (−1)^F.

## Statement

**Theorem (W18 item 4).** On one copy, for all real a, e₀, r_t:

**(i) The transfer matrix.** Let 𝒯 be the real symmetric matrix on ℱ with

  odd block (|01⟩, |10⟩): a r_t · 1₂,  even block (|00⟩, |11⟩): [[a², −a e₀], [−a e₀, r_t² + e₀²]].

For a ≠ 0 it factorises as 𝒯 = B̂†D̂B̂, where D̂ = a²(r_t/a)^{N̂} is the temporal hop and
B̂ = 1 − (e₀/a) ĉ_χĉ_u = exp(−(e₀/a) ĉ_χĉ_u) is a pair operator. Then

  det X_N(AP) = Tr_ℱ 𝒯^N,  det X_N(P) = Tr_ℱ (−1)^F 𝒯^N.

These hold for N = 1, …, 8 as executed polynomial identities in ℤ[a, e₀, r_t]; the archived ring is N = 6. They hold for
every N ≥ 1 by the written Fourier step (Proof, step 3).

𝒯 conserves the fermion parity and the U(1) charge n_u − n_χ (= n_u + n_d − 1). Its spectrum does not depend on this
construction. Let T′ be any finite-dimensional operator with Tr T′^N = det X_N(AP) for all N ≥ 1. Then
Σ_N Tr T′^N x^N/N = −ln det(1 − xT′), so T′ has the same non-zero spectrum, with multiplicities, as 𝒯.

**(ii) The spectrum is P1.3c's pole.** Spec 𝒯 = {τ₊, a r_t, a r_t, τ₋}, with τ₊ + τ₋ = a² + r_t² + e₀² and
τ₊τ₋ = (a r_t)². Identically,

  χ_even(a r_t z) = −a r_t z · det X(z),  det X(z) = a² + r_t² + e₀² − a r_t (z + 1/z),

where χ_even is the characteristic polynomial of the even block. So τ± = a r_t z₀^{±1}, where z₀^{±1} are exactly
P1.3c's P-tie poles, z + 1/z = (a² + r_t² + e₀²)/(a r_t). Also det X(e^{ip₀}) = E(p₀)² + e₀², with P1.3c's archived
branch E(p₀)² = a² + r_t² − 2a r_t cos p₀. So P1.3c's flat-link spectrum ±√(E(p₀)² + e₀²) is ± the square root of the
p = 0 block determinant.

**(iii) Positivity.** For every real e₀, 𝒯 > 0 iff a r_t > 0.

*Proof (two lines).* A real symmetric 2 × 2 matrix is positive definite iff its determinant and its trace are positive.
The even block has determinant (a r_t)² and trace a² + r_t² + e₀², so it is positive definite iff a r_t ≠ 0. The odd
block a r_t·1₂ is positive definite iff a r_t > 0.
- For a r_t < 0 the inertia is (2, 2, 0), by the same two lines: the negative pair is the one-particle block, and the
  pole sits at z₀ < 0 (a sign-oscillating propagator).
- This condition and link RP (W18, review pending: r_t ≥ 0, for every a) are **incomparable**. For a < 0 < r_t, link RP holds but 𝒯 is
  not positive. For a, r_t < 0, 𝒯 > 0 but link RP fails for this reflection. The ring partition functions are invariant
  under (a, e₀, r_t) → −(a, e₀, r_t), and the reflection-signed OS form is not. Both conditions hold exactly on a, r_t > 0.
- At a = 0 the inertia is (1, 0, 3) when (r_t, e₀) ≠ (0, 0); at a = r_t = e₀ = 0, 𝒯 = 0.
- At the archived point (a₀ = 1 − M ∈ (0, 1), r_t = 1), 𝒯 > 0 for every e₀.

**(iv) The reconstructed Hamiltonian.** Take a r_t > 0. Then H := −ln(𝒯/τ₊) has spectrum {0, E₁, E₁, 2E₁}, with
e^{E₁} = τ₊/(a r_t) = z₀ (the root with |z₀| ≥ 1). So H is two free Bogoliubov quasi-particles of charge ±1 and energy
E₁, where

  cosh E₁ = (a² + r_t² + e₀²)/(2a r_t),  equivalently  2a r_t (cosh E₁ − 1) = (a − r_t)² + e₀².

At e₀ = 0, E₁ = |ln(r_t/a)|. At the archived point this is ln(r_t/a₀), the E* of the v61 consolidation. The transfer gap
**is** P1.3c's pole energy, and it rises with |e₀|.

Executed at the archived point, to 50 digits, for e₀ ∈ {0, 1/3, 1, 5}: E₁ = 1.5651368191…, 1.6745663271…, 2.2692692723…,
4.8248484965…

**(v) e₀γ₅γ₀ is the twisted mass.** U = (1 + iγ₀)/√2 = e^{iπγ₀/4} is unitary, commutes with P± and satisfies
U⁻¹(γ₅γ₀)U = iγ₅. So on the whole 24-dimensional p = 0 sector of the archived ring, identically in (a, e₀, r_t),

  U⁻¹ X_P U = (a + i e₀ γ₅) − r_t P₋T₆ − r_t P₊T₆⁻¹.

This is the Wilson twisted-mass operator at p = 0 with μ = e₀, with both copies twisted alike. The change ψ → Uψ,
ψ̄ → ψ̄U⁻¹ has unit Jacobian, so each correlator of one Grassmann Gaussian is a correlator of the other.

Inside ℱ the same reading holds:
- e₀ enters 𝒯 only through the charge-conserving pair operator B̂, which creates and annihilates a particle–antiparticle
  pair;
- the one-particle block a r_t does not depend on e₀;
- e₀ adds in quadrature to the p = 0 Wilson mass a − r_t in (iv).

So, after C13, the P-tie's e₀γ₅γ₀ acts in the reconstructed Hamiltonian **exactly as a twisted mass**, at p = 0.

*Teeth.* The ε-tie's on-site e₀γ₅, put through the same construction, gives 𝒯_ε with even block
[[a², −a e₀], [a e₀, r_t² − e₀²]]. The same ring identities hold (executed for N = 1, …, 6, both boundary conditions).
But 𝒯_ε is **not** symmetric for a e₀ ≠ 0: its pair term is anti-Hermitian (compare P1.3e: the ε-tie fails link RP).
Its τ₊ + τ₋ = a² + r_t² − e₀², so e₀ lowers the gap, which closes at |e₀| = |a − r_t| (P1.3c's ε pole equation,
re-derived). The ε-tie is not a twisted mass.

**(vi) The p = 0 sector.** Identically in (a, e₀, r_t): det X_sector (24 × 24, N = 6) = (det X₆(AP))² = (Tr 𝒯⁶)²
= Tr(𝒯 ⊗ 𝒯)⁶. The sector is one copy ⊗ 1₂ (Setting), so its determinant is the square of one copy's, and (i) at N = 6
gives the rest (Proof, step 8). The exact 24 × 24 determinants at three census points, one with a r_t < 0, are a
cross-check. dim ℱ = 4 and dim ℱ ⊗ ℱ = 16, so End(ℱ) and End(ℱ ⊗ ℱ) have dimensions 16 and 256: W18's
executed OS ranks (iii) and (v).

**Corollary (what W18 item 4 settles).** At p = 0, the OS-reconstructed dynamics of the C13 P-tie is a free Wilson
twisted-mass fermion with one-particle energy E₁(a, r_t, e₀) as in (iv). It adds no scale: E₁ is a function of the free
inputs a, r_t and e₀, so C12 stays free (as in W7, W18 and W19). Positivity of 𝒯 itself is the new exact condition
a r_t > 0. It is incomparable with link RP (r_t ≥ 0; W18, review pending); both hold on a, r_t > 0, and the archived
point is there.

## Proof

Everything is executed by `certificate.py` except steps 2 and 3, the two-line positivity proof in (iii), and the first
bullet of step 8, which are written out here from executed parts.

1. **Part A (native anchor, W18's block re-executed).** v61 gammas are exact. v61's D_W − M at flat links leaves p = 0
   invariant and equals a₀ − P₋T₆ − P₊T₆⁻¹ there (float < 10⁻¹²). γ₅γ₀ = σ₃σ₁ ⊗ 1₂ exactly. 0 < a₀ < 1.
2. **Where 𝒯 comes from (written; it is a candidate, and the certificate does not rely on it).**
   - With χ = d̄ and χ̄ = −d, one copy's action is
     S = Σ_t [a(ūu + χ̄χ) − r_t(ū_{t+1}u_t + χ̄_{t+1}χ_t) + e₀(ū_tχ̄_t + χ_tu_t)], up to W18's basis factor.
   - Rescale by √a (for a > 0; the resulting identities are polynomial, so they extend to all a).
   - The coherent-state resolution 1 = ∫e^{−Ψ̄Ψ}|Ψ⟩⟨Ψ̄| turns the hop into (r_t/a)^{N̂}, the ket-side pair χu into
     e^{−(e₀/a)ĉ_χĉ_u}, and the bra-side pair ūχ̄ into its adjoint.
   - The trace with an antiperiodic wrap then gives 𝒯 = B̂†D̂B̂, up to cyclic order.
3. **All N (written Fourier step).**
   - X_N(AP) is block-circulant with twist −1, so det X_N(AP) = Π_{z^N = −1} det X(z).
   - det X(z) = −(a r_t/z)(z − z₀)(z − z₀⁻¹), Π_{z^N=−1}(w − z) = w^N + 1 and Π_{z^N=−1} z = (−1)^N. Hence
     det X_N(AP) = (a r_t)^N (z₀^N + 1)(z₀^{−N} + 1) = τ₊^N + τ₋^N + 2(a r_t)^N = Tr 𝒯^N.
   - The periodic case uses z^N = 1, Π(w − z) = w^N − 1 and Π z = (−1)^{N+1}, which gives τ₊^N + τ₋^N − 2(a r_t)^N
     = Tr (−1)^F 𝒯^N.
4. **Part B (Fock, symbolic).**
   - The CAR are executed.
   - B̂ᵀD̂B̂ equals the polynomial 𝒯 (rational simplification).
   - 𝒯 = 𝒯ᵀ, and 𝒯 commutes with (−1)^F and with n_u − n_χ.
   - 𝒯(e₀) = B̂(e₀)ᵀ𝒯(0)B̂(e₀), and the odd block is e₀-free.
5. **Part C (ring identities, exact).**
   - For N = 1, …, 8 and both boundary conditions, det(2X_N) = 4^N Tr(F𝒯^N) at every point of {−N, …, N}³. That is
     13,040 integer points per boundary condition.
   - det X_N and Tr F𝒯^N have per-variable degree ≤ 2N (entries of X are linear, entries of 𝒯 quadratic). A polynomial
     of per-variable degree ≤ 2N that vanishes on a (2N + 1)³ grid is zero, so these are polynomial identities.
   - Determinants are computed by flint, cross-checked once against Bareiss; the Bareiss-only path was also run.
6. **Part D (spectrum = pole).**
   - The symbolic identities in (ii) are executed: det X(z); det X(e^{ip}) = E(p)² + e₀²; χ_even; χ_even(a r_t z) =
     −a r_t z det X(z); the determinant and trace of the even block.
   - Positivity (iii) is proved by its two lines, from the even block's determinant and trace executed above.
   - As a check, not the proof: the inertia of the actual 4 × 4 matrix at eight census points is computed exactly from
     the characteristic polynomial (Descartes' rule, exact for real-rooted polynomials). They include a < 0 < r_t
     (2, 2, 0), a, r_t < 0 (4, 0, 0) and a = 0 (1, 0, 3).
   - 𝒯 is invariant under (a, e₀, r_t) → −(a, e₀, r_t) (executed). With W18's r_t ≥ 0 (W18, review pending) this gives
     the incomparability in (iii).
   - At the archived point, mpmath (60 digits) checks the H spectrum {0, E₁, E₁, 2E₁}, cosh E₁, the sinh² form,
     z₀ = e^{E₁} on P1.3c's pole equation, and E₁ = ln(r_t/a₀) at e₀ = 0.
   - The H spectrum for all a r_t > 0 follows from τ₊τ₋ = (a r_t)², because τ₋/τ₊ = (a r_t/τ₊)².
7. **Part E (twisted mass).**
   - U is unitary, [U, P±] = 0 and U⁻¹γ₅γ₀U = iγ₅, all exact.
   - U⁻¹X_PU = X_tm on the full 24 × 24 sector, symbolically in (a, e₀, r_t).
   - Teeth: P1.3c's ε pole equation; the ε ring identities for N = 1, …, 6 on exact grids; 𝒯_ε ≠ 𝒯_εᵀ, with
     (𝒯_ε − 𝒯_εᵀ)₀₃ = −2a e₀; the ε trace a² + r_t² − e₀².
8. **(vi) and Part F (sector).**
   - The identity (written). Part A executes γ₀ = σ₁ ⊗ 1₂, γ₅ = σ₃ ⊗ 1₂ and γ₅γ₀ = (σ₃σ₁) ⊗ 1₂ exactly, so every spinor
     matrix in X is (2 × 2) ⊗ 1₂. Up to a reordering of tensor factors, X_sector = X₆(AP) ⊗ 1₂, hence
     det X_sector = (det X₆(AP))². Part C at N = 6 is a polynomial identity, det X₆(AP) = Tr 𝒯⁶, and
     Tr(𝒯 ⊗ 𝒯)⁶ = Tr(𝒯⁶ ⊗ 𝒯⁶) = (Tr 𝒯⁶)².
   - The Lead review check `lead.review_s1_v61_ptie_transfer_matrix` executes the identity symbolically.
   - Part F (a cross-check): the 24 × 24 exact determinant equals Tr(𝒯 ⊗ 𝒯)⁶ and (Tr 𝒯⁶)² at (a₀, 1/3, 1),
     (2, −1/7, 3/2) and (−1/2, 3, 1). ∎

## Scope (the hypotheses this holds under)

- **p = 0 sector, flat links, after C13, P-tie.** Hypothesis L, the tie rows (P1.2a/b) and the C13 reading are premises,
  as in P1.3a–e and W18. The seven static p ≠ 0 sectors have no temporal hop (W19), and nothing is claimed off flat links.
- **The twisted-mass identity is a p = 0 statement.** U = e^{iπγ₀/4} commutes with the temporal hops. It does not
  commute with spatial γ_k terms, so on lattices with spatial hops at p ≠ 0 it is not a symmetry of the kinetic term.
  No claim is made there.
- **One copy is complete.** The sector is one copy ⊗ 1₂, so (vi) is an identity in (a, e₀, r_t) at N = 6. The exact
  24 × 24 determinants at three points are a cross-check.
- **The Fock representation is one choice** (Lüscher's particle–hole convention). The spectrum does not depend on it
  ((i), generating function). The factorisation 𝒯 = B̂†D̂B̂ needs a ≠ 0; the polynomial 𝒯 and the ring identities hold
  for all a.
- **Not executed:** the identification of W18's boundary map W[Y, K] with Fock matrix elements of the slab operator,
  i.e. OS space = End(ℱ). Only the dimensions agree (16 and 256). The diag((r_t/2)^{|K|}) kernel of W18 reads as the
  plane hop μ^{N̂} ⊗ μ^{N̂} under that correspondence, which is stated, not checked.
- No photon, charge or physical-mass identification is made, and no gate is closed. "Twisted mass" names the lattice
  operator form only. δ⋆, δ_cl and Δ are untouched. There are no fitted or measured inputs and no random matrices.
  v61's frozen M_EXACT enters only as the archived census point and the anchor.

## Prior-work ledger

Searched `docs/`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` for: transfer matrix, Lüscher, twisted
mass, Bogoliubov, Fock, Hamiltonian.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| W18 `s1.v61_ptie_full_link_rp` | full link RP of the P-tie at p = 0; OS ranks 16 and 256; its open item 4 is this result | THEOREM, CI pass, review pending | cited (setting, ranks); Part A anchor re-executed here |
| W19 `s1.v61_ptie_whole_lattice_rp` | RP of the whole 192-state measure; static sectors have no temporal hop | THEOREM, CI pass, review pending | cited (scope) |
| P1.3c `s1.v61_all_ties_reduced_norm` | P- and ε-tie pole equations; spectrum ±√(E(p₀)² + e₀²); the P-tie adds in quadrature | established (STATE.md) | cited; both pole equations re-derived here (Parts D, E) |
| P1.3e `s1.v61_tied_link_rp` | one-particle link forms; ε fails link RP; full RP was cited (Lüscher) | CLASSIFICATION, review pending | cited (teeth) |
| `s1.v61_route_consolidated_obstruction` | table W1–W20; E* = ln(r_t/a) | OBSTRUCTION, review pending | cited (E*); the table is not edited |
| `claude_team/cathedral_bots/gauge_pole/runs/20261213T001534Z/REPORT.md` (C1) | float transfer identity det(D + iμγ₅) = Tr Π_t W_t for the Q161 determinant pairs with signed twisted masses, by the same particle–hole and coherent-state construction; v61 links at 1–2 spatial sites (relative error about 10⁻¹⁴); site RP of a two-step transfer on compact links | bot report, conditional, numeric | read; different object (Q161 √m labels, no C13, no P-tie); not exact; nothing taken |
| `claude_team/cathedral_bots/source_interactions/runs/20261213T161834Z/REPORT.md` | Q161 determinant pairs written as local twisted-mass Wilson fields after γ₅ multiplication | bot report | read; that twisted mass is Q161's label, not the P-tie's e₀ |
| v61 l. 396 and l. 2724 | domain-wall Hamiltonian transfer T = B*B under a declared completion; cites Lüscher 1977 | archived | context only |
| `research_archive/urt_diagonal_coherence_gauge_repair.py`, `urt_a4_time_reflection_closure.py`, Q59 time generator, `2026-11-21_urt_local_pump`, RH light-cone folder | "transfer matrix" / "Bogoliubov" strings | archived | read (hit lines); unrelated objects |

No archived file gives the transfer matrix of any tied v61 join, and none identifies e₀γ₅γ₀ with a twisted mass. No
shared-Queue item was taken.

## What stays open

1. The executed OS–Fock identification (W18's W[Y, K] as Fock matrix elements of the slab operator; one copy, sign
   bookkeeping). It is a construction check and changes no verdict.
2. Off p = 0 and off flat links. On lattices with spatial hops, U no longer removes the γ₀-twist, so the P-tie would be
   a genuinely different "γ₀-twisted" mass there. This is the open part of W19.
3. C12. E₁ depends only on the free (a, r_t, e₀); the scale principle is still a premise call for Con or the Lead.
4. For the Lead or Con (an Idea, not adopted): the twisted-mass reading suggests the standard "maximal twist" condition,
   untwisted p = 0 mass a − r_t = 0, as a candidate principle. At r_t = 1 it would mean a₀ = 1, i.e. M = 0 against v61's
   frozen M_EXACT. So it would be a new premise in tension with an archived input. It is recorded, not adopted.

## Final comparison

None. No measured value is used or compared.
