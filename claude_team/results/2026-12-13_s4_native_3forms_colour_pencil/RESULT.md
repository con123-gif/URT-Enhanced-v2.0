# Native 3-forms on the face space and the colour Cartan ray: no single oriented-incidence orbit form restricts to c_C (every nonzero one fixes only so(3)_rot); the native forms span the whole pencil; exactly 13 rational two-orbit combinations, e.g. 5τ + T₁₇, restrict to c_C, whose so(3′⊕5)-stabiliser is 𝔤₃′

- Problem: P4.3 / P4 acceptance (c), from containment to generation (LEAD DIRECTIVE 2026-12-13 08:30; s4 RESUME HERE)
- Lane: s4
- Type: CLASSIFICATION + OBSTRUCTION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 (exit 0, 36 s, 345 named checks (109 distinct), chained on `s4.centraliser_w_colour_3form`,
  which is re-executed in full); team CI run 49113382281 (commit dd20b26): PASS, this check 20.73 s
- Check: `s4.native_3forms_colour_pencil`

## Question (directive)

Does any **native** trilinear form on the face space ℝ²⁰ restrict to K = 3′ ⊕ 5 as a multiple of the Cartan ray c_C?
Classify the restrictions of the native trilinear forms to the 2-dim pencil (Λ³K*)^{A5}. Empty, the ray or the whole
pencil are all results.

## Setting

- Face space ℝ²⁰ of the icosahedron, A5 = the 60 face rotations, P = the antipodal map (orientation-reversing).
- K = E₉:5 ⊕ O₇:3′. These are the 5- and 3′-isotypic components of the face representation, each of multiplicity one,
  so K is fixed by A5 alone once 3′ is named.
- From the chained Th 4:
  - (Λ³K*)^{A5} = ⟨c_vol, c_ω⟩;
  - the Cartan ray is c_C = c_vol + κ c_ω, with κ = −(7+3√5)/40 = −φ⁴/20 (check K0).
- **Position on the pencil.** For r = α c_vol + β c_ω with α ≠ 0, set u := β/(κα). u does not depend on the
  normalisations of c_vol, c_ω or on the sign of r.
  - u = 1 is the Cartan ray: stabiliser in so(K) = 𝔤₃′ (8).
  - u = 0 is c_vol: so(3′) ⊕ so(5) (13).
  - Every other real u, and u = ∞ (c_ω), give exactly so(3)_rot (3). This is the chained complete jump set.
- **Native class.** A 3-form built from the oriented icosahedron alone is invariant under the orientation-preserving
  automorphisms, that is under the 60 rotations (standard: combinatorial = geometric symmetries of the icosahedron).
- **Orbit forms.** For an A5-orbit O of face triples, T_O is the oriented orbit sum. Its coefficients are ±1, and it is
  +1 on the lexicographically first triple (a < b < c) of O.

## Statement

**Theorem 1 (the native 3-forms, exact).** A5 has 21 orbits on the 1140 face triples: 18 free (size 60) and 3 with
stabiliser ℤ₃ (size 20). A ℤ₃ acts on its triple as a 3-cycle, and no involution fixes a face. So all 21 oriented
orbit sums are nonzero. dim (Λ³ℝ²⁰)^{A5} = 21 by the exact character. The orbit forms are therefore a **basis of all
A5-invariant 3-forms on the face space**, and every native 3-form is a unique combination of them. (A1–A3)

**Theorem 2 (classification of the restrictions, exact over ℚ(√5)).** Every T_O|_K lies in the pencil (all 56
components). Its position is given in the table. Labels: d = the dodecahedral distances of the three faces; v = the
number of icosahedron vertices common to all three; P = the image orbit and sign, P·T_O = ±T_{O′}.

| O | rep | d | v | size | u_O | P |
|---|---|---|---|---|---|---|
| 0 | (0,1,2) | 1,2,2 | 1 | 60 | (2−√5)/9 = −φ⁻³/9 | 0, − |
| 1 | (0,1,3) | 1,1,2 | 1 | 60 | (1−2√5)/9 | 1, − |
| 2 | (0,1,5) | 1,4,5 | 0 | 60 | **0-form** (P-even) | 2, + |
| 3 | (0,1,7) | 1,3,3 | 0 | 60 | −(2+√5)/9 = −φ³/9 | 3, − |
| 4 | (0,1,8) | 1,3,4 | 0 | 60 | −1/9 | 5, − |
| 5 | (0,1,9) | 1,3,4 | 0 | 60 | −1/9 | 4, − |
| 6 | (0,1,16) | 1,2,3 | 0 | 60 | −√5/9 | 7, + |
| 7 | (0,1,17) | 1,2,3 | 0 | 60 | −√5/9 | 6, + |
| 8 | (0,2,5) | 2,3,4 | 0 | 60 | √5/9 | 14, − |
| 9 | (0,2,6) | 2,3,5 | 0 | 60 | **0-form** | 13, − |
| 10 | (0,2,8) | 2,2,3 | 0 | 60 | 1/9 | 12, + |
| 11 | (0,2,9) | 2,2,4 | 0 | 60 | (2+√5)/9 = φ³/9 | 11, − |
| 12 | (0,2,12) | 2,2,3 | 0 | 60 | 1/9 | 10, + |
| 13 | (0,2,13) | 2,3,5 | 0 | 60 | **0-form** | 9, − |
| 14 | (0,2,14) | 2,3,4 | 0 | 60 | √5/9 | 8, − |
| 15 | (0,2,15) | 2,4,4 | 0 | 60 | (1+2√5)/9 | 15, − |
| 16 | (0,2,16) | 2,2,2 | 0 | 20 | 1/3 (τ, below) | 16, − |
| 17 | (0,2,19) | 2,3,3 | 0 | 60 | −1/9 | 17, − |
| 18 | (0,5,18) | 3,3,4 | 0 | 60 | (√5−2)/9 = φ⁻³/9 | 18, − |
| 19 | (0,7,14) | 3,3,3 | 0 | 20 | −1/3 | 20, − |
| 20 | (0,8,13) | 3,3,3 | 0 | 20 | −1/3 | 19, − |

Face indices follow `cathedral_engine.geometry.icosahedron()["faces"]`.

- Exactly three orbit forms restrict to 0: orbit 2, which is P-even, and orbits 9 and 13.
- The other 18 occupy **12 distinct rays**, u ∈ {±1/9, ±√5/9, ±φ³/9, ±φ⁻³/9, (1−2√5)/9, (1+2√5)/9, ±1/3}.
- None of these is 0, 1 or ∞, and all have |u| < 1. The largest is (1+2√5)/9 ≈ 0.608, for orbit 15.
- The stabiliser in so(K) of each of the 12 rays is exactly so(3)_rot (dim 3, exact rank, C5).
- The restriction map r : (Λ³ℝ²⁰)^{A5} → pencil has rank 2. (B1, C1–C7)

**Corollary (obstruction).** No single native orbit form restricts to the Cartan ray, and none restricts to the c_vol
or c_ω ray. Every nonzero single orbit form cuts so(K) only to the rotation so(3). This holds in particular for the
most local oriented forms:
- the edge-neighbour triangle τ (orbit 16, u = 1/3);
- the two vertex-star types (orbits 0 and 1).

**Theorem 3 (parity and operator-built forms, exact).**
- (a) P = −1 on O₇:3′ and +1 on E₉:5 (D1), so P* = −1 on c_vol and on c_ω (D2). Hence every P-even 3-form on ℝ²⁰
  restricts to 0 on K. Such a form is I_h-invariant: it is built from the unoriented incidence alone. The P-action on
  the 21 orbits is consistent with r (D3, D4).
- (b) Pointwise product of face functions dressed by A5-equivariant operators: Alt m(Xu, Yv, Zw)|_K = 0.
  - Proof: X|_K = x₃P₃′ + x₅P₅ (multiplicity-one isotypics), so the form is a sum of m(P_i·, P_j·, P_k·) with
    i, j, k ∈ {3′, 5}. Two labels repeat, m is symmetric in those two slots, and Alt kills every term.
  - Executed for X ∈ {1, face adjacency, P} in one slot (E1).
- (c) θ_i := Alt Σ_k ⟨u, O_k v⟩ (Bw)_k, with O_k the pentagon (i = 1) or pentagram (i = 2) at vertex k and B the
  vertex–face incidence. These are the RESUME's ω_k-type forms.
  - θ₁ = (T₀ + 2T₁)/3, u = −11√5/45.
  - θ₂ = (2T₀ − T₁)/3, u = (5 − 6√5)/45.
  - Both are combinations of the two vertex-star types only, and neither is the Cartan ray (E2).
- (d) τ = T₁₆ is the oriented triangle of the three edge-neighbours of each face (the dodecahedral vertex star),
  u = 1/3 (E3).

**Theorem 4 (where the Cartan ray is reached, exact).**
- (a) Since r has rank 2, native forms reach every ray of the pencil. The native T with r(T) ∈ ℝ c_C form a
  20-dimensional subspace containing the 19-dim kernel of r.
- (b) **Rational two-orbit combinations.** Of the 153 pairs of nonzero orbit forms, exactly 13 reach c_C with a
  rational relative weight ρ, in the form T_i + ρT_j:
  - (4,10, −5/8), (4,12, 5/8), (4,19, −5/4), (4,20, −5/4);
  - (5,10, −5/8), (5,12, 5/8), (5,19, −5/4), (5,20, −5/4);
  - (10,19, −2), (10,20, −2), (12,19, 2), (12,20, 2);
  - (16,17, 1/5).

  Pairs on one ray never reach c_C. The rule (F4): u is rational exactly for orbits 4, 5, 10, 12, 16, 17, 19, 20.
  α_O ∈ ℚφ⁻⁶ for {4, 5, 10, 12, 19, 20} and α_O ∈ ℚ√5φ⁻⁶ for {16, 17}. A rational weight works exactly when both u
  are rational, distinct, and both α lie in one class (F3).
- (c) **Directly:** the integer 3-forms **5τ + T₁₇** and **T₁₀ − 2T₁₉** on ℝ²⁰ restrict to the Cartan ray, and the
  so(K)-stabiliser of each restriction is exactly 𝔤₃′ (dim 8, exact, F5).

So 𝔤₃′ = stab_{so(3′⊕5)}((5τ + T₁₇)|_K). The colour su(3) is the stabiliser of the restriction of an explicit
integer 3-form built from the oriented icosahedron. That form is one of 13 rational two-orbit representatives, and
of a 20-dim real family, so this is a characterisation with one declared choice, not a selection.

**Remark (mirror; Galois argument, not separately executed).** T₁₀ − 2T₁₉ and 5τ + T₁₇ are rational. All the objects
of the chained Part F are defined over ℚ(√5). Their Galois conjugates are the same objects for the mirror:
- the carrier K̄ = E₉:5 ⊕ ι₃;
- the conjugate pencil;
- conj κ, and 𝔤₃ = conj 𝔤₃′.

Both forms have u = 1, which is rational. So by conjugation of the executed identities they also restrict to the
Cartan ray of the mirror 𝔤₃ on K̄. Rational native 3-forms therefore do not decide 3 vs 3′. The mirror is excluded by
the generated algebra (S ∌ 𝔤₃, `s4.pencil_generation_with_w`), not by the 3-form.

## Proofs and where each step is executed

- Th 1:
  - A1, A2: orbit enumeration over the 60 face permutations.
  - A3: the exact Λ³ character, (1/60)Σ_g (χ³ − 3χ(g²)χ + 2χ(g³))/6 = 21.
- Th 2:
  - B1: exact restriction T(b_i, b_j, b_k) through flint matrix products in the chained K-basis, then the pencil
    decomposition, checked on all 56 components.
  - C1: each u_O against its closed form.
  - C2–C4: zeros, exclusions and the count of 12.
  - C5: stab_dim on each of the 12 rays (chained exact rank).
  - C6: rank of r; C7: |u| < 1.
- Th 3: D1–D4, E1a–b, E2a–d, E3.
- Th 4: F1 (an irrational axial pair), F3 (all 153 pairs), F4a–c, F5. F5 restricts the integer forms directly, then
  checks u = 1 and the stabiliser dimension 8.

## Scope

- **The native class is (Λ³ℝ²⁰)^{A5}**: all 3-forms on the face space invariant under the rotations. The
  classification is complete for it. Not covered:
  - other carriers (vertex 12, edges 30, H64, the Q55 2I carrier);
  - forms that are not A5-invariant;
  - symmetric cubic forms (for example the su(3) d-tensor). Only the alternating part enters Λ³K*.
- If Con prefers a narrower meaning of "native" (a bounded list of operator insertions), Theorem 3 decides the
  standard ones:
  - pointwise product with equivariant dressing: 0;
  - P-even forms: 0;
  - θ₁, θ₂, τ: not c_C.
- Stabilisers are taken in so(K) with the face metric, as in the chained Th 4.
- The 13 rational pairs depend on the orbit-orientation convention only through the sign of ρ.
- No principle that selects one combination is tested here. "Minimal weight" or "minimal support" are candidates, not
  results.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s4.centraliser_w_colour_3form` (2026-12-13) | pencil ⟨c_vol, c_ω⟩ on K, Cartan ray κ, complete jump set; "no native form yet" | review pending | re-executed here (chained, PASS) |
| `s4.a5_stable_su3_census` | only A5-stable su(3) on the face space: 𝔤₃, 𝔤₃′ | established | CI pass |
| `s4.pencil_generation_with_w` | S ∋ 𝔤₃′, S ∌ 𝔤₃ (the mirror is excluded by generation) | review pending | CI pass (inside the chain) |
| `s4.vc_full_family_stabiliser` | the g₂ 3-form on O₇ | review pending | different carrier |
| `cathedral_bots/independent_audit/runs/20261212T124621Z` | G₂ 3-forms on 1+3+3′ (Clifford vector) | audit note | different carrier |
| `research_archive/**`, `docs/RESEARCH_STATE.md` (grep: trilinear, triple product, 3-form, cubic invariant, Cartan 3, d_abc, oriented triple, face triple) | hits are other objects: Q32's Tr(S²Sᵀ) cubic invariant, a Haar A4 cubic source vertex, frame-lift notes | — | — |

## What stays open

1. **A selection principle for the combination.** Candidates:
   - minimal integer weight or support among the native forms with u = 1;
   - invariance under a larger native symmetry;
   - an operator, not an orbit sum, that produces exactly one representative, for example the Cartan 3-form of a
     native Lie algebra pulled back to ℝ²⁰.

   None is tested here.
2. **The su(2).** Four candidates inside 𝔷_S(W). The analogous 3-form test on ι₃ ⊕ H is open.
3. Consolidate P4.3 generation in one OBSTRUCTION or THEOREM. This is the next session, per the Lead directive.

## Final comparison

None. No measured value is used or compared.
