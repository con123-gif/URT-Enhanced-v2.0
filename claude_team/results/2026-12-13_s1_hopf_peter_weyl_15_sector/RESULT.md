# Every right translation on the Q55 15 sector is P_{n′}R_gP_n = D_{k′k}(g)·J, D the Hopf-weight matrix of the A5 irrep 4; exactly four ⟨z⟩ double-coset norm tables; the Y₁ three-value table is the edge coset's, with amplitudes μ₁₀·{1, φ, 1/φ}/√5

- Problem: P1.4 (Hopf route; RESUME HERE fallback with no open LEAD DIRECTIVE: the Y₁ LEMMA's Peter–Weyl remark, executed and extended from one edge to all 120 icosians; no new premise)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 17:17 UTC (exit 0, 42 checks, 2.2 s; run under `python -W error`); also with python-flint blocked (pure-integer rank fallback: exit 0, 42 checks, 2.8 s); `team_ci.py run --only` pass (2.60 s); team CI run 49139788922 on d99388b: ✅ PASS (4.4 s)
- Check: `s1.hopf_peter_weyl_15_sector`
- Inputs: the archived `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py`, run unmodified (2I, its
  multiplication table, z), made exact as in P1.4a–e and the Y₁ LEMMA. No fitted or measured value, no random matrix;
  δ⋆ and δ_cl do not enter. **Nothing from the source (H64, H8, faces) is used.**

## Statement

Notation as in `s1.hopf_y1_sheet_isomorphism` (Q55). 2I = the 120 archived icosians; (R_g f)(q) = f(qg), (λ_h f)(q) =
f(h⁻¹q); z = the archived fibre generator (Re z = φ/2, order 10); V_n = {f : f(qz) = ζ⁻ⁿ f(q)}, ζ = e^{2πi/10};
C_φ = the 12 icosians with Re = φ/2 (the 600-cell edges at 1); A = Σ_{c∈C_φ} R_c, L₆₀₀ = 12 − A;
E15 = ker(L₆₀₀ − 15) = ker(A + 3); V_n¹⁵ = E15 ∩ V_n. ω = ζ² = e^{2πi/5}.

**Classification** (exact over ℤ[ω], on the archived 2I).

1. **The irrep 4, native and choice-free.** The 30 icosians with Re = 0 (all with x² = −1) fall into exactly five Q8
   subgroups (orthogonal frames of 2-fold axes). Conjugation permutes the five; the action 2I → S5 is a homomorphism
   with kernel {±1} and image the 60 even permutations (A5). ρ₄ = this permutation representation minus the constants
   is irreducible (Σ_g χ(g)² = 120). z permutes the five as one 5-cycle; with a_j = z^j a₀ z^{−j} and
   W_k = Σ_j ω^{−kj} e_{a_j} (k = 1..4), ρ(z)W_k = ω^k W_k: the **Hopf-weight basis**. The base frame a₀ changes W_k
   by a phase only.
2. **Peter–Weyl, executed.** The matrix coefficients F_{u,k}(q) = ⟨e_u|ρ(q)|W_k⟩ satisfy R_z F_{u,k} = ω^k F_{u,k},
   so F_{u,k} ∈ V_n with **n ≡ −2k (mod 10)** (k = 1, 2, 3, 4 ↔ n = −2, −4, +4, +2), and A F_{u,k} = −3 F_{u,k}, so
   F_{u,k} ∈ E15. dim E15 = 16 (rank(A + 3) = 104, exact). The Gram matrix is 150δ_{uv} − 30 for every k and 0 across
   k, so **E15 = span{F_{u,k}}** and V_n¹⁵ = span_u F_{u,k(n)} (dim 4) for n = ±2, ±4. Left translations act as
   λ_h F_{u,k} = F_{π_h(u),k}, so J_{k′k} : F_{u,k} ↦ F_{u,k′} is an A5-equivariant isometry V_n¹⁵ → V_{n′}¹⁵.
3. **Every right translation (all 120 g).** With π_g defined by g a_j g⁻¹ = a_{π_g(j)} and
   S_{k′k}(g) = Σ_{j∈ℤ5} ω^{k′π_g(j) − kj} (a 5-term exponential sum), the vector identity
   5·R_g F_{u,k} = Σ_{k′} S_{k′k}(g) F_{u,k′} holds on C(2I). Hence on V_n¹⁵
   **P_{n′}R_gP_n = D_{k′k}(g)·J_{k′k}**, D = S/5 the matrix of ρ₄(g) in the orthonormal Hopf-weight basis, and
   (P_{n′}R_gP_n)†(P_{n′}R_gP_n) = (λ_g(n → n′)/25)·1 with **λ_g(n → n′) = |S_{k′k}(g)|²** ∈ ℤ[φ]. For every g the rows
   and the columns of λ_g sum to 25 (unitarity), and λ_g(−n → −n′) = λ_g(n → n′) (ρ₄ is real).
4. **The four tables.** ⟨z⟩\2I/⟨z⟩ has exactly four double cosets, of sizes 10, 10, 50, 50, and λ_g is constant on
   each. So the right-translation blocks on the 15 sector have exactly four norm tables:

   | double coset | size | λ(n → n′) |
   |---|---|---|
   | ⟨z⟩ (the fibre) | 10 | 25 if n′ = n, else 0: charge preserved |
   | dihedral (normaliser of ⟨z⟩ minus ⟨z⟩; each element inverts z) | 10 | 25 if n′ = −n, else 0: charge conjugation |
   | G_e (contains all 10 non-fibre edges at 1) | 50 | 5 (n′ = ±n), 5/φ² = 10 − 5φ (same sign), 5φ² = 5 + 5φ (opposite sign) |
   | G_o = r·G_e (r dihedral) | 50 | the mirror n′ → −n′: 5 (n′ = ±n), 5φ² (same sign), 5/φ² (opposite sign) |

   Every one of the 10 non-fibre edges has **exactly** the Y₁ LEMMA's table; in particular Y₁†Y₁ = 25|D_{k(4)k(2)}(s)|² =
   5/φ². Every double coset is closed under inversion, so every table is symmetric.
   **Corollary (from the table).** The only right translations whose 15-sector block feeds a single target sheet from
   each sheet are the 20 elements of the normaliser of ⟨z⟩, and they preserve |n|. Every other right translation spreads a
   unit vector of V_n¹⁵ over all four charged sheets with weights 1/5, 1/5, 1/(5φ²), φ²/5 (G_e) or the mirror (G_o).
   No single right translation is a pure charge shifter on the 15 sector. A pure shifter needs a combination of
   translations, such as the fibre-Fourier modes Y_m.
5. **Closed form of the amplitudes.** For all 120 g and all (k, k′), S_{k′k}(g) = ω^c·r with a unique
   r ∈ {0, 5, +√5, −√5, √5φ, √5/φ}. So **every Hopf-weight matrix element of ρ₄ lies in μ₁₀·{0, 1, 1/√5, φ/√5, 1/(φ√5)}**.
   The normaliser cosets use only 0 and 1. Both generic cosets use exactly ±1/√5, φ/√5 and 1/(φ√5). At the base edge
   (archived index 73, π_s = (2, 4, 1, 0, 3)) every exponent multiset {k′π_s(j) − kj} is symmetric about a centre c.
   It has the shape {c, c±d, c±d} (sum ω^c(1 + 4cos(2πd/5)) = ±√5ω^c) exactly when n′ = ±n. Otherwise it has the
   shape {c, c, c, c±d}, with d = 2 for the same sign (sum ω^c(3 − φ) = ω^c√5/φ) and d = 1 for the opposite sign
   (sum ω^c(2 + φ) = ω^c√5φ). The three values of the Y₁ table are these three moduli squared.

## Proof / construction

- **What is a text step and what is executed.** The Peter–Weyl/Schur reading (E15 ≅ ρ₄ ⊗ ρ₄*, right translation on the
  second factor) is the motivation. Every claim in the Statement is executed as an exact identity, so no Schur argument
  is used. A F = −3F is checked on all 20 functions at all 120 points. dim E15 is an exact integer rank. The Gram
  matrices are exact sums of roots of unity. The block identity is checked as 288,000 exact identities in ℤ[ω]
  (120 g × 20 (u,k) × 120 q). The tables, row and column sums, double cosets and value set are checked for every g.
- **Why J is well defined and isometric.** The five F_{u,k} (u = 0..4) satisfy one relation (Σ_u F_{u,k} = 0, because
  ⟨1|W_k⟩ = 0), and the Gram matrix 150δ − 30 is the same for every k (executed). So u ↦ u extends to an isometry
  between the spans.
- **Charge bookkeeping.** π_{qz} = π_q∘π_z and π_z(j) = j + 1 give F_{u,k}(qz) = ω^k F_{u,k}(q). With
  V_n = {f(qz) = ζ⁻ⁿf(q)} and ω = ζ², n ≡ −2k. Executed on every (u, k, q).
- **Mirror tables.** For a dihedral r, D(r) maps the ω^k-line to the ω^{−k}-line (r z r⁻¹ = z⁻¹), so
  λ_{rg}(n → n′) = λ_g(n → −n′). Executed for all g, and the map g ↦ rg carries G_e onto G_o (executed).
- **Arithmetic.** Elements of ℤ[ω] are 5-tuples of Python integers, compared in canonical form (the ω⁴ coefficient
  is subtracted, since 1 + ω + … + ω⁴ = 0). Real elements are converted to a + bφ by ω + ω⁴ = φ − 1 and
  ω² + ω³ = −φ, with reality asserted first. The rank uses python-flint's `fmpz_mat` when installed. Otherwise it uses
  fraction-free elimination with `math.gcd` content removal. Both paths were executed. No fixed-width integer enters
  any product (see Notes).

## Scope (the hypotheses this holds under)

- The archived 2I and z, Q55's A₆₀₀ and sheets V_n, the ℓ² inner product on C(2I), A5 acting by left translations.
- **Global right translations only, on the 15 sector only.** The other isotypic parts of the sheets are not classified
  here. These are the 3, 3′ and 5 parts of the even sheets (the Y₁ LEMMA's item 5 is the 5-part of V₂ → V₄ for one
  edge) and the spinorial parts of the odd sheets. Peter–Weyl applies to them in the same way, but that is not
  executed. No link field, no local fibre phase: gauge covariance under Q55's U(1)¹² is not addressed.
- **Nothing about the charged map.** No source map, C3′ neither used nor decided, no Ward identity, C10–C13 not
  imposed (LEAD DIRECTIVE 2026-12-13 08:30). No branch verdict of `s1.hopf_route_consolidated_obstruction` changes.
- "Native": the irrep 4 is built from 2I's own five Q8 subgroups (no choice), the weight basis from z. Phases of D
  depend on a₀ and on the labelling. Only |D|², the double-coset tables and the value set (up to μ₁₀) are invariant
  claims.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `results/2026-12-13_s1_hopf_y1_sheet_isomorphism` (Y₁ LEMMA) | the 15-sector table for the 10 edges, by sheet projectors and Rayleigh quotients; Peter–Weyl remark as an unexecuted text step | team, review pending | not re-run; its table is reproduced here exactly for all 10 edges by another method (matrix coefficients of a native ρ₄ instead of sheet projectors). New here: all 120 g, the four double-coset tables, the mirror coset, the corollary, the amplitude value set, the native five-Q8 model |
| `results/2026-12-06_s1_hopf_eigen15_a5_type` (P1.4a) | V_n¹⁵ is the A5 irrep 4 | team, review pending | not re-run; consistent and sharpened: E15 is spanned by the matrix coefficients of an irreducible 4 (dim 16 = 4²) |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | A₆₀₀, sheets, spec L_{±2}, L_{±4} ∋ 15 [4] | THEOREM, CLOSED INTERNALLY | the sheets and dim E15 re-derived exactly; links not used |
| `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py` | 2I, mult, zi | archived original (float) | run unmodified; exact anchor |
| `proposals/2026-12-13_mckay_quiver.md` (explorer T8/T9) | McKay route closed; Y₁ | proposal; Y₁ adopted as a LEMMA | context only |
| `cathedral_bots/exact_certification/runs/20261212T060337Z/REPORT.md`, `cathedral_bots/research_manager/2026-12-10_unified_24_600_coset_geometry.md`, `cathedral_bots/geometric_transfer/runs/20261213T162358Z/REPORT.md` | the same five-point A5 action, through the five binary-tetrahedral conjugates (the normalisers of the five Q8's), used for 24-cell / coset geometry | externally hosted bots (read as context, per the 12-08 reset note) | not re-run; not used for the 15-sector blocks there |
| grep (2026-12-13 17:14): "Peter–Weyl", "Peter-Weyl", "Wigner", "matrix coefficient" over the repository (no .b64); "five Q8", "Q8 subgroup", "binary tetrahedral", "five inscribed" over `claude_team`, `research_archive`, `docs` | | hits: the Y₁ RESULT's remark, the s1 notebook, unrelated RH/Lean material, three research-manager notes stating Peter–Weyl on L²(S³) in general (continuum, not executed for 2I), and the bot reports above | executed (grep) |

## What stays open

- Whether any right-translation block enters the charged map: on the source it needs C3′ dropped or replaced (Con's
  call). Not touched, per the directive.
- The same classification on the 3, 3′ and 5 parts of the even sheets, and on the spinorial parts of the odd sheets:
  one short check per irrep, by the same matrix-coefficient method. Not a premise, and not needed by any open branch.
- The Ideas line "using Y₁ for C11 needs a principle naming the channel" is sharpened by the Corollary. Within single
  right translations, the channel weights are fixed by the double coset alone (G_e or its mirror). Naming one channel
  therefore needs a combination of translations, such as the Y_m, plus a rule that picks m.

## Notes (self-audit)

- The first run crashed in the rank routine. `np.gcd` was applied to Python integers that had outgrown int64, which
  is the fixed-width failure the Y₁ audit warned about, here failing loudly. Fixed before any result was recorded: the
  routine uses `math.gcd` (arbitrary precision), or python-flint when present. Both paths were run.
- RESULT.md is not hash-pinned (the red team edits review states here).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
