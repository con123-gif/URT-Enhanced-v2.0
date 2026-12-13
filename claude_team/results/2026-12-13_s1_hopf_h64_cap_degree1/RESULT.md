# No link-free degree-1 coupling of H64 into the charged Hopf sheets: every A5-map from the cap/anti-cap codes into sheet n (dim 2) vanishes at the code's centre, where C5 acts faithfully on the fibre; under the centre grading the couplings exist only link-dressed (one link to N(c): a unique line per sheet; two links to N(−c): a plane), gauge covariant iff Q = n and c_n = 0

- Problem: P1.4k (Hopf route, compact torus, full H64 source; degree-1 assembly left open by P1.4j item 6)
- Lane: s1
- Type: CLASSIFICATION + OBSTRUCTION (scoped)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 08:18 UTC (exit 0, 59 checks, 2.8 s); `team_ci.py run --only` pass (2.57 s); team CI: see
  the s1 notebook entry of 2026-12-13 08:24 UTC
- Check: `s1.hopf_h64_cap_degree1`

## Reading taken (unattended run)

Neither Con nor the Lead has ruled on P1.4j's two-part datum (compact torus vs cover; the torus action on the source). This
session does the target RESUME HERE names, under the compact torus, and adds no premise: the centre grading is P1.4j's
classified datum, used here as a hypothesis, not adopted.

## Setting

- **Sheets (Q55).** 2I, its Hopf fibre ⟨z⟩ (Re z = φ/2), base points B = 2I/⟨z⟩ (12), charged sheets
  V_n = {f : f(qz^k) = ζ^(−nk) f(q)}, ζ = e^(2πi/10), n = ±2, ±4. In the coset frame q_j: g q_j = q_(g·j) z^(s(g,j)) and
  L_g δ_j = ζ^(n s(g,j)) δ_(g·j).
- **Gauge (C10).** Compact torus U(1)¹²: matter on sheet n at j has weight n e_j + c_n(1,…,1), c_n ∈ ℤ (P1.4i item 4); the
  link field a lives on the 30 edges of Q55's base graph, a_ij ↦ a_ij + α_i − α_j, and L_n(a)_ij = −A_n(i,j) e^(i n a_ij).
- **Source.** H64 with Q3's A5 (permutation of the 64 axis codes, no phases). The 24 cap/anti-cap codes have stabiliser C5
  and a centre c(x) (P1.4j item 1). A code-monomial grading is an A5-covariant w: codes → ℤ¹² (P1.4j item 3); the centre
  grading is w(x) = Q_O e_(c(x)) on a 12-orbit O.
- **Couplings.** Degree 1 in the source: F_n(ψ, a, y) = Σ ψ_n(v)† M_(x,v)(a) y_x, and the antilinear version with ȳ_x,
  M a polynomial in e^(±i a_e). **Link-free** means M constant. Invariance is under U(1)¹² and under A5 acting on ψ by L_g, on
  a by edge permutation (item 1), and on y by the code permutation.

## Statement

1. **Fibre characters and links (B4, B5).** For every base point j, Stab_A5(j) ≅ C5 acts on the fibre of V_n at j by a
   **faithful** character (n = ±2, ±4). The A5 action on Q55's link field that keeps L_n(a) covariant is the pure edge
   permutation, (g·a)_(g·i, g·j) = a_ij, on every sheet.
2. **Identification (C).** There are 120 isomorphisms from the engine's rotation group onto 2I/{±1}, and for each two A5-set
   isomorphisms β: vertices → B, so 240 identifications. Exactly 120 carry the icosahedron's edges onto Q55's base graph (the
   inner ones; the outer ones carry them onto the distance-2 graph). Under these a cap code is {c} ∪ N(c) and an anti-cap code
   is {c} ∪ N(−c), with N the Hopf neighbours. The centre map is an A5-equivariant bijection of each 12-orbit onto B.
3. **Mackey (D).** dim Hom_A5(ℂ[cap], V_n) = dim Hom_A5(ℂ[anti-cap], V_n) = **2** for n = ±2, ±4. This is shown three ways:
   the orbit holonomy on B × B, the character sum (= 120 exactly in ℤ[ζ]), and directly on the codes. The 144 entries T_(v,j)
   form four A5-orbits: 12 at the centre, 12 at its antipode, 60 on N(c), 60 on N(−c). The first two have non-trivial
   holonomy, which is the faithful fibre character. So **every A5-equivariant linear or antilinear map ℂ[cap] → V_n vanishes at
   c(x) and at −c(x)**. It is supported on the neighbour shell N(c(x)) and the antipodal shell N(−c(x)), with one free
   coefficient each.
4. **OBSTRUCTION (E), all code-monomial gradings.** Fix any A5-covariant code-monomial grading of H64 (all four orbits, C5 and
   C3), any integral sheet shift c_n, and n = ±2, ±4. Then **there is no non-zero link-free degree-1 coupling of H64 into sheet
   n**, linear or antilinear. The verdict holds for all 240 identifications (E4).
5. **CLASSIFICATION (F), centre grading, link order ≤ 2.** Take w(x) = Q e_(c(x)) on one 12-orbit.
   - (a) A coupling of any link order is U(1)¹²-invariant only if **Q = n and c_n = 0**. Link monomials have weight sum 0, so
     Q = n + 12c_n, and |Q − n| ≤ 8. The one-link case is executed over all Q, n ∈ {±2, ±4} and |c_n| ≤ 3.
   - (b) **One link** (paths c → v, v ∈ N(c)). A5 acts simply transitively on the 60 paths, so there is a **unique line** per
     (orbit, sheet): F₁ = g₁ Σ_x Σ_(v∈N(c(x))) ζ^(k(x,v)) ψ_n(v)† e^(i n a_(v,c(x))) y_x, with the exponents k fixed exactly.
   - (c) **Two links** (paths c → u → v). All of them end in N(−c), two per endpoint. A5 acts freely with two orbits, so the
     two-link couplings form a **plane**.
   - (d) **Vacuum.** At a = 0 the link field is A5-fixed. So the restriction of every covariant coupling, of any link order, lies
     in item 3's 2-dim space. (b) restricts onto its N(c) line, and each orbit of (c) restricts onto its N(−c) line. The
     restriction map at link order ≤ 2 is therefore **onto**, with a 1-dim kernel: the difference of the two two-link orbits,
     a flux-type term that vanishes at a = 0.
   - (e) Under each of P1.4j's 8 charge pairs, every sheet ±2, ±4 gets exactly one channel: one orbit, through y or through ȳ.
   - **Moduli.** Each sheet has 3 complex coefficients at link order ≤ 2 (g₁, g₂, g₂′), of which 2 are visible at the vacuum.
     Over the four sheets that is 12 and 8. Neither C10 nor A5 fixes any of them.

**Net effect on the Hopf route.** P1.4i and P1.4j emptied the hidden-8 and C3-code channels. P1.4k adds two things under the
compact torus. First, no **local** (link-free) Yukawa coupling of H64 into ±2, ±4 exists for any code-monomial grading. The
reason is that gauge invariance pins the matter to a point fixed by the code's stabiliser, and A5 forbids exactly those points.
Second, the centre-graded cap branch is **not empty** at degree 1, but every coupling in it is a gauge-dressed hop. The source
sits at the centre, the matter on the centre's neighbours, and one Q55 link joins them. So C10 is satisfiable at degree 1 in
this branch, and the per-sheet couplings are free: symmetry leaves C12 open.

## Proof

*Item 1.* B1 builds s(g, j) from the exact 2I table. B2 checks the cocycle identity s(gh, j) = s(g, h·j) + s(h, j) on all
172800 triples, so L is a representation (Ind_⟨z⟩ χ_n). B4: the stabiliser of j in 2I is q_j⟨z⟩q_j⁻¹, and s(·, j) runs over
ℤ/10. On V_n, g acts on the fibre at j by ζ^(n s), which is 1 only for s ∈ {0, 5}, i.e. g = ±1. B5: if q_i c = q_j z^t, then
q_(g·i)(z^(s(g,i)) c z^(−s(g,i))) = q_(g·j) z^(t + s(g,j) − s(g,i)), and conjugation by z permutes the 12 neighbours c. Hence
the multisets HOP(g·i, g·j) = {t + s(g,j) − s(g,i)}, checked on all 72 hopping pairs. This gives L_g A_n L_g⁻¹ = A_n, and so
L_g L_n(a) L_g⁻¹ = L_n(g·a) with the pure edge permutation.

*Item 2.* The isomorphisms come from BFS on the presentation ⟨a, b | a², b³, (ab)⁵⟩ of A5. A (2,3,5) pair in 2I/{±1}
generates it, and exactly 120 such pairs give consistent maps. β(p·0) = φ(p)·b₀, with b₀ one of the two points fixed by
φ(Stab 0). The inner/outer split is checked by conjugacy classes (C4).

*Item 3.* Equivariance L_g T = T P_g is the monomial system T_(g·v, g·j) = ζ^(n s(g,v)) T_(v,j). Its solution space has one
free coefficient per A5-orbit on pairs with trivial holonomy. This is Mackey's formula
Hom_A5(Ind_C5 1, V_n) = V_n^(C5): the C5 fixes the fibres at j and −j (faithful character, no invariants) and permutes N(j) and
N(−j) freely (one invariant each). The second method is ⟨χ_ℂ[B], χ_(V_n)⟩ = (1/60) Σ_g fix(g)·conj(χ_(V_n)(g)), reduced
exactly modulo ζ⁵ = −1 and Φ₁₀. The third is the same monomial system on the engine's codes, with the sheet action
transported through φ. Antilinear maps: ȳ spans the conjugate of a permutation module, which is the module itself.

*Item 4.* Torus invariance of ψ_n(q)† y_x needs w(x) = n e_q + c_n·1. For ψ_n(q)† ȳ_x it needs w(x) = −(n e_q + c_n·1). For
g ∈ Stab(x), covariance gives g·w(x) = w(x), so n e_(g·q) = n e_q, so g·q = q since n ≠ 0 (E2 executes this for |c_n| ≤ 3).
A C3 fixes no base point (E1). For a C5, the two fixed points are c(x) and −c(x) (E1). There, A5-invariance gives
t_(x,q) = ζ^(n s(g,q)) t_(x,q) with ζ^(n s(g,q)) ≠ 1 for g ≠ ±1 (E3, item 1), so t = 0. The same holds for every
identification (E4).

*Item 5.* Substituting the transformations into F gives the law t_(g·path) = ζ^(n s(g, end)) t_(path). This is the law of
item 3 on the endpoint, since the link factor moves by pure permutation. Items (b) and (c) are orbit counts with trivial
holonomy (F4). For (d), the phase offsets between each path orbit and the matching Hom line are constant (F5), and the N(c)
and N(−c) lines have disjoint supports, so the rank is 2. For (a), the weight of ψ_n(v)† e^(i n a_(v,c)) y_x is
(Q − n)e_c − c_n·1 (F2). For longer paths the same count holds because every link factor has weight sum 0 (text step).

## Scope (the hypotheses this holds under)

- **Source and grading.** H64 with Q3's A5 acting as the code permutation. Item 4 covers **every A5-covariant code-monomial
  grading**; item 5 covers the centre grading. Non-monomial gradings are not treated. In particular, an Ind_C5(λ)-type source
  carries a C5 character that can match the sheet's, so a link-free local coupling is not excluded there (see the ledger's
  external-bot row). P1.4j item 7 shows such sources bring χ₄ into the grading.
- **Gauge group.** Compact U(1)¹² with integral charges and integral shifts c_n. The executed range is |c_n| ≤ 3; the text
  argument covers all c_n. The 6-fold cover is not used.
- **Order.** Degree 1 in the source. The classification in 5(b)–(c) is at link order ≤ 2. Items 5(a) and 5(d) hold at every
  link order, each by a one-line text step.
- **Constraints imposed.** Only C10 (U(1)¹² invariance) and A5 invariance, with item 1's action on links. Ward identities,
  C11 (normalisation), C12 and C13 (pole and residue) are **not** imposed, and P1.4h's pole is not recomputed with these
  couplings.
- **Exactness.** Every phase is an integer mod 10, the character sum is reduced exactly in ℤ[ζ₁₀], and the group computations
  are on permutations. No floating point enters a verdict; the imported 2I build is exact in ℤ[√5]/4 (P1.4i).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-13_s1_hopf_h64_weight_classes/` (P1.4j) | codes 12+12+20+20, centre map, code-monomial gradings, 8 charge pairs, link transport iff ΣW = n; "assembly not built" | pending review | re-run here (imported, 51 checks); this result builds the assembly it left open |
| `results/2026-12-07_s1_hopf_central_element_c10/` (P1.4i) | exact 2I build, ε, sheet shifts c_n, Q55's hopping frame | pending review | re-run through P1.4j |
| `results/2026-12-07_s1_hopf_joined_c10_c12_c13/` (P1.4h) | Yukawa join H_T; C13 lift-independent; g free | pending review | not re-run; the couplings here are new candidates for its T |
| `proposals/2026-12-13_mckay_quiver.md` (explorer) | V_(±2) = 3+4+5, V_(±4) = 3′+4+5; fibre-Fourier hopping Y_m | proposal | not re-run; consistent with item 3 (ℂ[B] = 1+3+3′+5 meets V_n in 3+5 or 3′+5: dim 2) |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | L_n(a), base graph, link variables | THEOREM, closed internally | used through P1.4i's rebuild |
| `research_archive/2026-11-11_q43_character_criterion/` (Q43) | orbital-fibre character transform on the codes (Gate A, Q2 twirl) | THEOREM | matched by name only; a different object; not re-run |
| `claude_team/cathedral_bots/source_interactions/runs/20261213T031752Z/REPORT.md` (externally hosted bots, **not a team result**) | a pair-local source on 2-dim D5 fibres with C5 exponents ±m (Ind_C5(λ) type); a local coupling at flat connection, W(v ← −v) on compact connections | external candidate | not re-run; consistent with item 4: that source's C5 character matches the sheet's, which no code-monomial grading can do |
| archive grep: "Mackey", "fibre character", "link-free", "one-link", "cap centre", "anti-cap", "Ind_C5", "centre grading" | no other treatment of A5-maps from the H64 codes into Q55's sheets | — | — |

No shared-Queue item was taken.

## What stays open

- **Next concrete attempt (s1).** Put the one-link couplings into P1.4h's Yukawa join, with T = g₁T₁(a) on the cap span and
  then dressed. Then impose C11 and C13. By Schur, T_n†T_n lies in End_A5(ℂ[cap]) ≅ ℂ⁴ (1, 3, 3′, 5 once each), and T_n kills
  the trivial summand and the irrep V_n lacks (3′ for n = ±2, 3 for n = ±4, in the explorer's labelling). So C11 cannot be an isometry on the whole cap
  span: the A5-invariant vector Σ_x e_x feeds no charged sheet. The exact values of T₁†T₁ on the surviving irreps decide
  what C11 can mean here. Then C13: the pole and its residue. The alternative is to classify Ind_C5(λ)-type (non-monomial)
  gradings, which can carry a local coupling.
- **For Con.** The two-part datum of P1.4j stands. P1.4k adds that under the compact torus with the centre grading, degree 1
  is non-empty but only link-dressed, with free per-sheet couplings.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
