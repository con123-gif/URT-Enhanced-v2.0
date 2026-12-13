# Proposal: the McKay quiver of the Hopf sheets, and the right-translation route it points to (P1, Hopf route)

| | |
|---|---|
| Date / lane | 2026-12-13 07:41–08:26 UTC · explorer |
| Problem | P1 (gates B → C → D), Hopf route of `results/2026-12-04_s1_map_spec/MAP_SPEC.md` (C2, C3, C11; Q60's C₊₄) |
| Type | **PROPOSAL**, not a result. Feasibility test executed. |
| Directive | LEAD DIRECTIVE 2026-12-07 04:30 (explorer notebook): the McKay-quiver Hom test, Hom_{2I}(2 ⊗ V_n, V_{n±1}), n = 1…4 |
| Test | `2026-12-13_mckay_quiver_test.py`: exact (integers, ℤ[√5]/4, ℤ[ζ₁₀]; ranks bounded below mod a prime of ℤ[ζ] over 11 and above by exact isotypic containment), **60 checks, exit 0, 1.6 s. Executed in the sandbox only.** Not registered with team CI (a proposal is not a result). |
| Inputs | The 120 icosians and nothing else. No fitted or measured value, no random matrix. δ⋆ and δ_cl do not enter. |
| Suits | s1 (P1). The Lead decides adoption. |

Notation as in `2026-12-06_hopf_section_product.md`: V_n = {f on 2I : f(qz^k) = ζ^(−nk) f(q)} = Ind_{⟨z⟩}^{2I} χ_n (12-dim,
Re z = φ/2); A5 acts by left multiplication; A = 600-cell adjacency (right multiplication by the 12 icosians with
Re = φ/2), L₆₀₀ = 12 − A; V_n¹⁵ = the L₆₀₀ = 15 part of V_n. "2" is the icosians' own SU(2) representation, χ₂(q) = 2 Re q.

## 1. The directive question, answered (sandbox, exact)

- **T1–T2.** The full character table of 2I is built from χ₂ alone (Clebsch–Gordan for Sym^k 2, the Galois conjugates
  2′, 3′, and 4 = 2 ⊗ 2′). Its 9 × 9 Gram matrix is the identity. Tensoring with 2 gives the affine E8 graph
  1–2–3–4s–5–6–4–2′ with 3′ on 6. The A5 irrep 4, which is the type of every eigenvalue-15 target, has exactly two
  neighbours: **6 and 2′**.
- **T3.** The sheets are V₀ = 1+3+3′+5, V_{±1} = 2+4s+6, V_{±2} = 3+4+5, V_{±3} = 2′+4s+6, V_{±4} = 3′+4+5 and
  V₅ = 2·6. The odd sheets are purely spinorial. So **Hom_{2I}(H8, V_n) = 0 for every odd n**: the A5-type source
  H8 = 4₃ ⊕ 4₅ cannot enter an odd sheet linearly. It enters V_{±2} and V_{±4} with multiplicity 2 each.
- **T4.** The ladder identity χ₂·χ_{V_n} = χ_{V_{n+1}} + χ_{V_{n−1}} holds on all 120 elements, for every n mod 10.
- **T5 (the directive's numbers).** dim Hom_{2I}(2 ⊗ V_n, V_{n+1}) and dim Hom_{2I}(2 ⊗ V_n, V_{n−1}) are:

  | n | → V_{n+1} | → V_{n−1} |
  |---|---|---|
  | 1 | 5 | 6 |
  | 2 | 5 | 5 |
  | 3 | 5 | 5 |
  | 4 | 6 | 5 |

  Each count is dim End(V_{n+1}) + dim Hom(V_{n−1}, V_{n+1}). **Symmetry alone does not fix the quiver.** Every arrow
  space has dimension 5 or 6.

## 2. The native arrows and the eigenvalue-15 targets (sandbox, exact)

- **T6.** The native arrows are multiplication by the icosians' own spinor coordinates. These are S_± = the 2-isotypic
  parts of V_{±1}, each of dimension 2. m_± : S_± ⊗ V_n → V_{n±1} is onto for every n. With u ∈ 2I inverting z, the map
  Φ_n = (m₊, m₋ ∘ R_u) : S₊ ⊗ V_n → V_{n+1} ⊕ V_{n−1} has rank 24. So **the McKay ladder is realised natively, as an
  isomorphism, on every sheet.**
- **T7.** On the eigenvalue-15 targets:
  - One step from V₂¹⁵ ≅ 4 into V₃ is injective, onto 6 ⊕ 2′, with L = 14 on 6 and L = 6 + 6φ (irrational) on 2′.
    One step into V₁ has rank 6: only the 6 survives, because V₁ has no 2′.
  - The products S₊S₊ span exactly the 3-isotypic part of V₂. This is a tautological charge-2 triplet with L = 12 − 4φ,
    outside the 15 sector.
  - The two-step path E₄(S₊² · V₂¹⁵) = V₄¹⁵ is onto. It is the unique line of Hom_{2I}(3 ⊗ 4, 4), which has dimension 1,
    and it carries a free A5 vector index.

## 3. Negative finding: the McKay-quiver route as posed is closed (T8)

**Statement.** No path of native McKay arrows, of any length, yields a non-zero 2I-equivariant linear map V_m → V_n
with m ≠ n.

**Proof.** A path of pointwise multiplications is multiplication by a polynomial p in the icosian coordinates. It
commutes with the left 2I action iff p is left-invariant. The left action is transitive (executed), so p is constant,
and a non-zero constant has charge 0. ∎ The proof is executed only in its finite input (transitivity). In particular,
the singlet channel of every two-step path is zero: Λ² dies by commutativity, and Hom_{2I}(Sym²2, 1) = 0.

**Consequence.** Odd sheets cannot serve as intermediaries for a contracted, equivariant charge map. Every
multiplication path carries an uncontracted 2 or 3 index. Such maps nevertheless exist: Hom_{2I}(V₂¹⁵, V₄¹⁵) = 1.
So they must be **right-acting**.

## 4. The route this points to: Hopf hopping, the fibre-Fourier modes of the 600-cell edges (T9, executed)

Right translations R_s commute with the left (A5) action and, since A is central, with L₆₀₀. Conjugation by z splits
the 12 edges at 1 into the 2 fibre edges {z, z⁻¹} and two 5-orbits O_a, O_b (executed). For each orbit, with
ω = ζ² and s_j = z^j s₀ z^(−j), define

  Y_m(O) = Σ_{j=0}^{4} ω^(mj) R_{s_j},  which maps V_n → V_{n+2m}.

A = R_z + R_{z⁻¹} + Y₀(O_a) + Y₀(O_b) keeps only the charge-preserving modes. The Y_{m≠0} are the single-edge data
that A averages out. They are built from 600-cell edges and the Hopf fibre only, with no declared constant.

- **Y₁ : V₂¹⁵ → V₄¹⁵ is an isomorphism** (rank 4) for both orbits. It is a linear, A5-equivariant,
  L₆₀₀-preserving charge-(+2) map. The two orbits give the same operator up to a fifth root of unity (exactly ζ⁸ for
  the base points used; a base-point phase).
- **Its normalisation is fixed:** Y₁†Y₁ = 10 − 5φ = 5/φ² on V₂¹⁵ (exact, ℓ² on 2I, the same for every vector and both
  orbits). Schur's lemma makes it a scalar.
- Y₋₁ kills V₂¹⁵ (V₀ has no 4). Y₁ : V₄¹⁵ → V₋₄¹⁵ is an isomorphism (umklapp 4 + 2 ≡ −4 mod 10). On the 15 sector the
  Hopf weights form the chain 2 → 4 → −4 → −2, with 0 missing.

**Could crack:** the open choices of the Hopf route that are linear between sheets. Y₁ fixes the
V₂¹⁵ → V₄¹⁵ identification up to a ℤ₅ phase, with a native norm 5/φ². That is a candidate for the C11 isometry
bookkeeping (Σ_n M_n†M_n = P8) without a declared constant. Untested.

**Does not:**
- Used on the source, ψ₄ = Y₁T₂y is linear (clock charge 2) but lands on the Hopf-charge-4 sheet. So it violates
  the charge matching C3 under the unit identification C3′. **It does not contradict Q60.** What it shows is what
  dropping or replacing C3′ would buy. That is a premise choice for Con, not something derived here.
- R_s hops between Hopf fibres. Under local fibre phases it is covariant only with a link field (Q55's L_n(a)).
  This is an argument, not executed.
- It does not touch C10, C12 or C13 (pole and residue).

## 5. Second directive candidate (read only, no test)

s1's idea (s1 NOTEBOOK, Ideas, "From P1.4e") is "the lift is induced by a map of A5-spaces 2I → faces", which would
make PC a consequence. It is **not** already stated by MAP_SPEC R2/C6. As written, R2/C6 say only that the join leaves
the native source action unchanged (MAP_SPEC §3, C6 row and "Two readings"). s1's suggested reading of R2/C6 as a
C(faces)-module map is itself an added reading. Adopting either adds a premise, and it should be named as one.

## 6. Cost and lane

For s1, about one session for the lemma and one for the Ward test.

1. Lift T9 into `results/` as a LEMMA with a `check.toml`. It is deterministic and runs in under 2 s.
2. Link-dress Y₁ with Q55's link field. Certify gauge covariance and the first and second Ward identities exactly, at a
   non-flat link.
3. Decide C3′ with Con. With C3′ in force, Y₁ can enter only on matter, not on the source.

The McKay multiplication route needs no further work (T8 closes it).

## 7. Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `proposals/2026-12-06_hopf_section_product.md` (explorer) | V_n¹⁵ ≅ 4; Sym²H8 → V₄¹⁵ is 3-dim; section product vs face product | proposal, adopted for s1 | the sheet and isotypic constructions were rebuilt here |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | L_n, spectra, 15 [4], hidden images | THEOREM, CLOSED INTERNALLY | no |
| `research_archive/2026-11-12_q60_hopf_h64_frame/`, `2026-11-13_q60_charge_tensor_ward/` | charge mismatch; C₊₄ asked for | THEOREM (fixed frame), CONDITIONAL THEOREM | no |
| `results/2026-12-04_s1_map_spec/MAP_SPEC.md` | C3, C3′ (open datum), C11, R1/R2 | established (P1.1) | no |
| `literature/a5_in_su3.md`, scout NOTEBOOK Ideas | Hanany–He McKay quivers (SU(3)); 2I affine-E8 McKay graph flagged as usable | literature | McKay graph re-derived exactly (T2) |

Search terms used: McKay, quiver, affine E8, odd sheet, spinorial, 2 ⊗ V_n, ladder, right translation, fibre Fourier,
hopping between sheets. No archived or team use of the McKay quiver of the Hopf sheets, or of the fibre-Fourier modes
Y_m, was found. The McKay correspondence for 2I and the tensor identity are classical. The new content is their native
realisation on the Cathedral's sheets, T7–T9.

## 8. Negative findings, stated plainly

1. Symmetry leaves 5–6 dimensions per McKay arrow.
2. The A5-type source cannot enter an odd sheet linearly.
3. No contracted native McKay path is an equivariant charge-changing map, of any length (T8).
4. The only charge-changing native linear map found, Y₁, is not charge-matched under C3′.
