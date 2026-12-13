# Y₁ = 5·P₄R_sP₂, the charge-2 → 4 block of one 600-cell edge step, is an A5-isomorphism V₂¹⁵ → V₄¹⁵ with Y₁†Y₁ = 5/φ²; on the whole 15 sector the edge-step blocks have norms 5, 5/φ², 5φ² only

- Problem: P1.4 (Hopf route; LEAD DIRECTIVE 2026-12-13 08:30: lift the explorer's T9 into `results/` as ONE LEMMA)
- Lane: s1
- Type: LEMMA (items 1–5 executed; item 4's "edge-step probability" reading and the Peter–Weyl remark are text steps)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 13:19 UTC (exit 0, 41 checks, 2.5 s; run under `python -W error`); `team_ci.py run --only` pass (3.3 s); team CI run 49114774387 on 81b9e31: ✅ PASS (2.22 s)
- Check: `s1.hopf_y1_sheet_isomorphism`
- Inputs: the archived `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py`, run unmodified (2I, its
  multiplication table, z, the Hopf projection `vof`), made exact as in P1.4a–e. No fitted or measured value, no random
  matrix; δ⋆ and δ_cl do not enter. **Nothing from the source (H64, H8, faces) is used.**

## Statement

Notation (Q55). 2I = the 120 archived icosians; (R_s f)(q) = f(qs) is right translation and (λ_g f)(q) = f(g⁻¹q) the A5
action; z is the archived fibre generator (Re z = φ/2, order 10); V_n = {f : f(qz) = ζ⁻ⁿ f(q)} = im P_n with
P_n = (1/10)Σ_k ζ^{nk} R_{z^k} (ζ = e^{2πi/10}, the archived `Pn`); C_φ = the 12 icosians with Re = φ/2;
A = Σ_{c∈C_φ} R_c (Q55's A₆₀₀), L₆₀₀ = 12 − A; V_n¹⁵ = ker(L₆₀₀ − 15) ∩ V_n. For a z-conjugation orbit O ⊂ C_φ with base
point s₀ and s_j = z^j s₀ z^{−j}, put Y_m(O) = Σ_{j=0}^{4} ζ^{2mj} R_{s_j} (m mod 5).

**Lemma** (exact over ℚ(ζ₁₀), on the archived 2I).

1. **Edges at 1.** Conjugation by z splits C_φ into {z}, {z⁻¹} and two 5-orbits O_a, O_b. The fibre edges stay over the
   base vertex of 1; each 5-orbit maps bijectively onto the same 5 base neighbours (O_a, O_b are the two lifts of the
   base pentagon). A = R_z + R_{z⁻¹} + Y₀(O_a) + Y₀(O_b).
2. **The Y_m are the charge blocks of a single edge step.** For every non-fibre edge s = s_j ∈ O and all n, n′ mod 10:
   P_{n′} R_s P_n = (1/5) ζ^{−2mj} Y_m(O) P_n if n′ − n = 2m, and P_{n′} R_s P_n = 0 if n′ − n is odd. So
   Y_m(O)|V_n is 5 × the V_n → V_{n+2m} block of the right translation along one 600-cell edge; no Fourier weight is
   chosen, and the choice of edge enters only as a 5th root of unity.
3. **The lemma (Lead directive).** Y₁ := Y₁(O_a) maps V₂ → V₄ and commutes with all 120 left translations (−1 acts
   trivially on V₂ and V₄, so this is A5-equivariance for all 60 rotations) and with A. dim V₂¹⁵ = dim V₄¹⁵ = 4, and
   - Y₁†Y₁ = (10 − 5φ)·1 on V₂¹⁵ and Y₁Y₁† = (10 − 5φ)·1 on V₄¹⁵, with **10 − 5φ = 5/φ²** (ℓ² on C(2I));
   - hence Y₁ : V₂¹⁵ → V₄¹⁵ is an A5-equivariant isomorphism and (φ/√5)·Y₁ is unitary;
   - Y₁(O_b) = ζ⁸·Y₁(O_a) on V₂¹⁵ (base points: lowest archived index in each orbit), and moving the base point
     s₀ → z s₀ z⁻¹ multiplies Y₁ by ζ⁻²: the operator on V₂¹⁵ is canonical up to μ₅, its norm exactly;
   - Y₋₁ = Y₄ kills V₂¹⁵ (V₀ has no L₆₀₀ = 15 part).
4. **The whole 15 sector (classification of the edge-step blocks).** For every m mod 5, both orbits and n ∈ {±2, ±4},
   Y_m(O) maps V_n¹⁵ into V_{n+2m}¹⁵ (to zero when n + 2m ≡ 0) and Y_m(O)†Y_m(O) = λ(n → n+2m)·1 on V_n¹⁵, with the
   **same** λ for O_a and O_b. The matrix λ(n → n′) is symmetric and takes exactly three values:

   | from \ to | +2 | +4 | −4 | −2 |
   |---|---|---|---|---|
   | **+2** | 5 | 5/φ² | 5φ² | 5 |
   | **+4** | 5/φ² | 5 | 5 | 5φ² |
   | **−4** | 5φ² | 5 | 5 | 5/φ² |
   | **−2** | 5 | 5φ² | 5/φ² | 5 |

   λ = 5 if n′ = ±n; 5/φ² (= 10 − 5φ) for the same sign and the other modulus (+2 ↔ +4, −2 ↔ −4); 5φ² (= 5 + 5φ) for
   the opposite sign and the other modulus (+2 ↔ −4, −2 ↔ +4). Every row sums to 25 (Parseval: Σ_m Y_m†Y_m = 25 on
   C(2I)). Y₀(O_a) + Y₀(O_b) = −3 − (ζⁿ + ζ⁻ⁿ) on V_n¹⁵. With item 2 (text step): one edge step R_s sends a unit vector
   of V_n¹⁵ into V_{n′}¹⁵ with squared norm λ(n → n′)/25, i.e. 1/5 (stay, or n′ = −n), 1/(5φ²) (same sign) or φ²/5
   (opposite sign). Y₁ : V₂¹⁵ → V₄¹⁵ is the **smaller** of the two modulus-changing channels out of V₂¹⁵.
5. **The rest of the sheet.** On V₂ = 3 + 4 + 5 (A = 4φ, −3, 0; dims 3, 4, 5, exact), Y₁ kills the 3-part (V₄'s
   3-dim part has A = 4 − 4φ, so V₄ has no A = 4φ vector; executed), maps the 5-part isomorphically onto the 5-part of V₄ with Y₁†Y₁ = 4 + 4φ = 4φ², and rank Y₁|V₂ = 9.
   So Y₁ is not a multiple of an isometry on the whole sheet; the norm 5/φ² belongs to the 15 sector.

## Proof / construction

- **Charge shift** (text, checked): z s_j = s_{j+1} z, so (R_{s_j} f)(qz) = ζ⁻ⁿ (R_{s_{j+1}} f)(q) for f ∈ V_n; with
  s₅ = s₀ (z⁵ = −1 is central) this gives Y_m f ∈ V_{n+2m}. Executed: charge checks on every basis vector used.
- **Edge-step blocks** (text, and executed for all ten edges and all n, n′ mod 10): P_{n′} R_s P_n =
  (1/10)Σ_k ζ^{n′k} R_{z^k s} P_n, z^k s = s_k z^k, R_{z^k} = ζ^{−nk} on V_n and s_{k+5} = s_k give
  (1/10)(1 + (−1)^{n′−n}) Σ_{k<5} ζ^{(n′−n)k} R_{s_k} P_n. The check evaluates both sides on b_{r₀} ∈ V_n. Both sides
  commute with left translations, and λ_{r r₀⁻¹} b_{r₀} = b_r for every basis vector (executed, all n), so the check is
  the operator identity on V_n. Item 2's first check also runs on the full basis of V₂ for n′ = 4.
- **Equivariance.** Right translations commute with left ones; A commutes with every R_s because C_φ is a conjugacy
  class (executed). Executed directly as well: λ_g Y₁ = Y₁ λ_g on V₂¹⁵ for all 120 g, A Y₁ = Y₁ A on all of V₂.
- **15 sectors.** On every even sheet A satisfies (x − 12)x(x + 3)(x² − 4x − 16) = 0 (executed on all basis vectors of
  V₀, V_{±2}, V_{±4}); the roots 12, 0, −3, 2 ± 2√5 are distinct, so E15 = (A − 12)A(A² − 4A − 16)/225 is the spectral
  projector onto L₆₀₀ = 15. Its trace on V_n, computed exactly through f = Σ_r f(r) b_r (b_r = 10P_nδ_r), is 4 for
  n = ±2, ±4 and 0 for n = 0. A basis of each V_n¹⁵ is selected by exact rank over ℚ(ζ).
- **Norms.** Y₁†Y₁v = (10 − 5φ)v is checked as a vector identity on a basis of V₂¹⁵, so no Schur argument is needed; the
  adjoint is verified as ⟨Y₁v, w⟩ = ⟨v, Y₁†w⟩. λ ≠ 0 gives injectivity, dim V₄¹⁵ = 4 gives the isomorphism; rank 4 is
  also executed. In item 4 each λ is read from one Rayleigh quotient and then verified as Y†Yv = λv on all 4 basis
  vectors of each of the 40 channels. Parseval: Σ_m Y_m†Y_m = Σ_{j,k}(Σ_m ω^{m(k−j)}) R_{s_j}†R_{s_k} = 25·1.
- **Arithmetic.** ℤ[ζ] coefficient vectors in Python integers and Fractions only; a check certifies that no
  fixed-width integer enters single-element products or inverses (see Notes).

Remark (text, not executed): by Peter–Weyl the 4-isotypic part of C(2I) is 4 ⊗ 4*, right translation acts on the
second factor, and V_n¹⁵ is 4 ⊗ (the z-weight-n line). Item 2 then says λ(n → n′)/25 = |⟨n′|ρ₄(s)|n⟩|², the squared
matrix elements of one icosian edge in a Hopf-weight basis of the A5 irrep 4. That explains the symmetric, doubly
stochastic three-value table; it is not needed for any executed check.

## Scope (the hypotheses this holds under)

- The archived 2I and z, Q55's A₆₀₀ and sheets V_n, the ℓ² inner product on C(2I), A5 acting by left translations.
- Global (flat) right translations only. No link field and no local fibre phase: gauge covariance of Y_m under Q55's
  local U(1) (link variables a_e) is **not** addressed. R_s hops between fibres, so a covariant version needs a link
  dressing (explorer's argument, not executed).
- **Nothing about the charged map.** Y₁ is not composed with any source map; C3′ is neither used nor decided; no Ward
  identity is tested; C10–C13 are not imposed (LEAD DIRECTIVE 2026-12-13 08:30). Used on the source, a charge-2 map
  followed by Y₁ lands on Hopf charge 4 and violates C3 under C3′ (explorer T9); that call is Con's.
- "Native": Y₁ is built from one 600-cell edge at 1, the fibre generator and the sheet projectors, all Q55 objects. Its
  phase is fixed only up to μ₅ (the edge chosen); its norm on the 15 sector is fixed, 5/φ². The orbit ratio ζ⁸ refers
  to the archive's indexing; only "a 5th root of unity" is invariant.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `proposals/2026-12-13_mckay_quiver.md` §4, T9 (explorer) | Y₁ iso V₂¹⁵ → V₄¹⁵; Y₁†Y₁ = 5/φ²; orbit phase ζ⁸; Y₋₁ kills V₂¹⁵; umklapp V₄¹⁵ → V₋₄¹⁵ | proposal; Y₁ adopted as this LEMMA (Lead, 12-13 08:30) | rebuilt independently on the archived 2I (the explorer built its own icosian list and ranked mod 11); every T9 claim reproduced. New here: items 2, 4 (all 40 channels, three-value pattern, orbit independence), 5 |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | A₆₀₀, L_n, spec L_{±2}, L_{±4} ∋ 15 [4]; hidden images in the 15 sector; Ward identities with link a_e | THEOREM, CLOSED INTERNALLY | the sheets and dim V_n¹⁵ = 4 re-derived exactly; the link/Ward part not used |
| `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py` | 2I, mult, zi, vof, the Pn convention | archived original (float) | run unmodified; exact anchor as in P1.4a–e |
| `results/2026-12-06_s1_hopf_eigen15_a5_type` (P1.4a) | V_n¹⁵ is the A5 irrep 4 | team, review pending | not re-run; consistent (dim 4, A = −3) |
| `results/2026-12-13_s1_hopf_route_consolidated_obstruction` | Hopf-route branch table; names this LEMMA as next | team, review pending | not re-run; this LEMMA changes no branch verdict |
| `results/2026-12-04_s1_map_spec/MAP_SPEC.md` | C3, C3′, C11 | established (P1.1) | not used (no source) |
| archive and team grep: "right translation", "right-translation", "fibre Fourier", "fibre-Fourier", "Y_1", "Y₁", "Hopf hopping", "10 − 5φ", "5/φ²", "R_s" | | hits only in unrelated RH / MathOverflow material, Q43's orbital Walsh transform (another object), the explorer's notebook and proposal, and team notebooks | executed (grep, 2026-12-13 13:09) |

## What stays open

- Whether Y₁, or any edge-step block, enters the charged map: on the source it needs C3′ dropped or replaced (Con's call).
  Not touched, per the directive.
- Link dressing of Y_m with Q55's a_e and its Ward identities (explorer step 2): waits on C3′.
- Whether 5/φ², or the table, has a role in the C11 bookkeeping Σ_n M_n†M_n = P8: untested. The table shows a native
  edge step spreads a 15-sector vector over all four charged sheets with weights 1/5, 1/5, 1/(5φ²), φ²/5, so any use
  of a single channel as a normalisation needs a principle naming that channel.
- The Peter–Weyl remark could be executed (build ρ₄ in a Hopf-weight basis and compare): one short check, not needed here.

## Notes (self-audit)

- A first draft crashed in item 4: its single-element ℚ(ζ) product built results with `np.stack` of Python integers,
  which numpy stores as int64 (and could wrap silently on large values). Fixed before any result was recorded: products
  now always build object arrays, `zinv` asserts exact types, a check certifies exact types past 64 bits, and the
  whole certificate was re-run from scratch.
- RESULT.md is not hash-pinned (the red team edits review states here).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
