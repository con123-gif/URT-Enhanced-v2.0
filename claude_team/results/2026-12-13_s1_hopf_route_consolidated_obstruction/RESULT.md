# The Hopf route, consolidated (P1.4a–k): no closed branch of Con's datum gives a unique charged map. Under the compact torus, the hidden 8, the indicator grading and every C3-code channel are empty at every degree, and no code-monomial grading has a link-free degree-1 coupling. Under the 6-fold cover, C3 ∧ PC is empty, and every other closed branch is EMPTY (V8, text) or keeps the coupling g (C12) free

- Problem: P1.4 (P1 acceptance 3–4 on the Hopf route; consolidation of P1.4a–k ordered by the LEAD DIRECTIVE of 2026-12-13 08:30)
- Lane: s1
- Type: OBSTRUCTION (scoped, branch by branch) + one small LEMMA (item 4, executed here)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (red team 2026-12-13 23:10, `REVIEW.md`, check `redteam.review_s1_hopf_route_consolidated_obstruction`:
  items 2–4 and rows K1–K3 re-derived and agreed; the other rows restate 9 pending constituents; 4 nits, no statement change).
  Nits 1–3 folded 2026-12-14 (s1 housekeeping, LEAD DIRECTIVE 04:08; wording only): nit 1 the title; nit 2 the certificate's
  printed summary (2), which now carries V4's sandbox-only caveat; nit 3 the reading note after item 3. Nit 4 is a remark
  and stays in `REVIEW.md`.
- Executed: sandbox 2026-12-13 12:17 UTC (exit 0, 45 checks, 17.7 s; Part B re-executes P1.4g–k); `team_ci.py run --only`
  pass (18.04 s); sandbox `--full` 12:22 UTC (49 checks, 283.0 s under CPU contention; all nine cited certificates P1.4c–k
  re-executed, exit 0, pinned counts). Team CI run 49108955326 on 3ce7205: ✅ PASS (this check 20.5 s).
  Re-run after the nit fold (2026-12-14 08:13 UTC; the certificate changed only in its printed summary (2)): sandbox
  exit 0, 45 checks, 15.0 s under `python -W error`; `team_ci.py run --only` pass (14.98 s). The checks that read this
  folder also pass: `s1.v61_route_consolidated_obstruction` (it pins the 45, 20.25 s) and
  `redteam.review_s1_hopf_route_consolidated_obstruction` (0.97 s). Team CI run 49242438901 on f420fa46b: ✅ PASS
  (this check 18.29 s, freshly run).
- Check: `s1.hopf_route_consolidated_obstruction`

## Reading taken (unattended run)

The LEAD DIRECTIVE of 2026-12-13 08:30 orders one consolidated OBSTRUCTION for the Hopf route, branched on Con's datum:
(dd)(i) compact torus U(1)¹² vs its 6-fold cover, (dd)(ii) the torus action on the source, and C3 vs PC (C3′). Each branch
gets its exact verdict (EMPTY / FINITE / FAMILY / OPEN) and the check that proves it. No new premise is added. Neither Con nor
the Lead has ruled on any of the three data, so the table is keyed to all of them. The Y₁ LEMMA (explorer T9) is the next
session's target, not this one.

## Setting

The constraint labels are MAP_SPEC's (`results/2026-12-04_s1_map_spec/MAP_SPEC.md`). The carrier is Q55's: 2I, its Hopf fibre
⟨z⟩, 12 base points, charged sheets V_n (n = ±2, ±4) with eigenvalue-15 parts V_n¹⁵ of A5-type χ₄. The source is MAP_SPEC's
H64 with Q3's geometric A5 on the 64 axis codes; the hidden 8 is H8 = im U_h ⊂ H64 (2χ₄).

The three axes:

- **(dd)(i), the gauge group.** **K** = Q55's compact torus U(1)¹² with integral charges and A5-covariant sheet-wise shifts c_n
  (P1.4i item 4). **Cov** = the 6-fold cover ℝ¹²/Λ₆, Λ₆ = {2πk : k ∈ ℤ¹², Σk ≡ 0 mod 6}.
- **(dd)(ii), the torus action on the source.** The hidden 8 alone (H8); or a grading of H64: the indicator grading
  w(x) = 1_x, code-monomial gradings in general, the centre grading w(x) = Q e_{c(x)} on a cap/anti-cap orbit, or a
  non-monomial grading (P1.4j's classification).
- **C3′, on the linear lifts T : H8 → ⊕_n V_n¹⁵.** C3 is P1.4f's reading: σ : ℤ10 → Aut_A5(H8 ⊗ ℂ) and a charge unit
  k ≢ 0, 5 (mod 10) with T σ(t) = R_{z^{kt}} T. This includes the literal C3 and the J-reading. PC is product
  compatibility, either on ±4 (PC₄) or on all charged channels (PC_all = PC₄ + PC₂). Charge conjugation C and C11-Q60 are
  imposed on every linear-lift row.

## Statement

**1. The branch table.** Each row's verdict holds for the full constraint set listed in its row and nothing more. A row
marked OPEN, or carrying a NEXT step, is not closed.

| Row | Group | Source action | C3/PC | Verdict | Proved by | Exact content and strength |
|---|---|---|---|---|---|---|
| K1 | K | H8 | (moot) | **EMPTY** | `s1.hopf_central_element_c10` (P1.4i) | Every degree, any F: polynomial or not, link-dressed or not. ε = (2π/12)(1,…,1) acts by 1 on the source and by e^{2πin/12} ≠ 1 on sheet n |
| K2 | K | H64, indicator grading | (n/f) | **EMPTY** | `s1.hopf_h64_weight_classes` (P1.4j 5(c)) | Every degree. Monomials are executed (charges in 6ℤ, ε-phases {0, ½}). A non-polynomial F is covered by a text step (ε²) |
| K3 | K | H64, any code-monomial grading, the 40 C3-codes | (n/f) | **EMPTY** | P1.4j 5(a) | Every degree on the C3-code subspace, hidden 8 included (charges 3ℤ, ε-phases {0, ¼, ½, ¾}). Every monomial of a feeding F_n contains a cap/anti-cap variable |
| K4 | K | H64, any code-monomial grading, link-free degree 1 | (n/f) | **EMPTY** | `s1.hopf_h64_cap_degree1` (P1.4k item 4) | Every grading, every integral c_n, linear or antilinear, all 240 identifications |
| K5 | K | H64, centre grading, degree 1, link order ≤ 2 | (n/f) | **FAMILY under C10 + A5 only** | P1.4k item 5 | Covariant iff Q = n and c_n = 0. Per sheet there are 3 complex couplings: g₁ (one link, a unique line) and g₂, g₂′ (two links, a plane), 2 of them vacuum-visible. C10 and A5 fix none. **C11, C12, C13 are not imposed** (NEXT) |
| K6 | K | H64, centre grading, degree ≥ 2 or link order ≥ 3 | (n/f) | **OPEN** | — | Not built |
| K7 | K | H64, other code-monomial gradings, link-dressed | (n/f) | **OPEN** | P1.4j item 6 | Only the single-monomial criterion (exact charge matching ΣW = n). The A5 assembly is not built |
| K8 | K | H64, non-monomial gradings | (n/f) | **OPEN** | P1.4j item 7 | Characters only: each Ind_{C5}(λ≠1), Ind_{C3}(λ≠1) contains χ₄ once and fits in H64. Dihedral types are not enumerated |
| V0 | Cov | H8 | — | C10 satisfiable | P1.4i items 3, 5; P1.4h; item 3 here | Escape A: c_n = −n/12 with an inert source. Escape B: w = ±1/6 per site with integral matter. Both are characters of ℝ¹²/Λ₆ and of no smaller cover |
| V1 | Cov | H8, linear lifts | C3 + PC₄ | **EMPTY** (T = 0) | `s1.hopf_fibre_star_c3` (P1.4f item 2) | C3 confines T to ≤ 2 sheets, and PC₄ has only T = 0 there |
| V2 | Cov | H8, linear lifts | C3 + PC_all | **EMPTY** | a fortiori from V1 | — |
| V3 | Cov | H8, linear lifts | PC_all (no C3) | **FAMILY**, lifts FINITE | `s1.hopf_general_lift_pc` (P1.4e), `s1.hopf_joined_c10_c12_c13` (P1.4h) | The lifts are T = 0 or the 20 pullbacks R_gF′P_h, g ∈ 2I/⟨w⟩. This list is complete: the Gröbner basis is zero-dimensional with 21 standard monomials. All 20 have c = d/6 and form 4 free ℤ5-orbits. C13 cuts nothing (the pole is lift-independent), and **g (C12) is free** |
| V4 | Cov | H8, linear lifts | PC₄ (no C3) | **FAMILY**, lifts ≥ 70 | `s1.hopf_pc4_c_real_points` (P1.4g), P1.4h | 14 C-real ℤ5-orbits are Krawczyk-certified, with c/d ∈ {1/6, 0.26506…, 0.10625…, 0.019835…} at least, so the **2I metric is not fixed**. Finiteness rests only on a sandbox Gröbner run (P1.4f item 4, not gated; the farm job timed out). **g is free** |
| V5 | Cov | H8, linear lifts | C3 (no PC) | **OPEN** | P1.4f item 2; item 4 here | C3 + C confine T to exactly one charged pair, {±2} or {±4}. C11-Q60 and C13 on that pair are not executed |
| V6 | Cov | H8, linear lifts | neither | **FAMILY** | `s1.hopf_c_product_compatibility` (P1.4d), `s1.hopf_c11_frame_section_scale` (P1.4c), P1.4h | (c, λ) = (d/(6s²), s), s > 0, so **c is free**. C picks t = 0 on the per-sheet frame segment. **g is free** |
| V7 | Cov | H8, the (1,1,2,2) class, w = ±1/6 | — | **OPEN** | P1.4i item 3 | C10-covariant, with 2 + 3 coefficients. C11, C13 and PC are not imposed, and Q55's transport T₂(a) is not built |
| V8 | Cov | H64, any code-monomial grading, link-free degree 1 | (n/f) | **EMPTY (text)** | text step on P1.4k item 4; item 2 here | P1.4k's proof uses c_n only through the A5-fixed vector c_n(1,…,1), so it holds for real c_n. Executed support: the fixed points (item 2 here, P1.4k E1), the faithful fibre character (P1.4k B4/E3), and integral \|c_n\| ≤ 3 (P1.4k E2) |
| V9 | Cov | H64, all other gradings and degrees | (n/f) | **OPEN** | — | The fractional shifts remove ε as an obstruction. Nothing is classified |

(n/f) = C3 and PC are formulated only for the linear H8 lifts. "Moot" = the row is empty whatever C3′ says.

**2. Compact-torus axis, re-derived here from the engine's native A5 (C1, C2).** ε acts on the sheets 2, −2, 4, −4 by
1/6, 5/6, 1/3, 2/3 of a turn. The 64 codes form orbits 12 + 12 + 20 + 20. Every stabiliser in a 12-orbit is C5, with vertex
orbits (1, 1, 5, 5) and charge lattice ℤ. Every stabiliser in a 20-orbit is C3, with vertex orbits (3, 3, 3, 3) and charge
lattice 3ℤ. im U_h is supported exactly on the 40 C3-codes. A C3 fixes no vertex. A cap/anti-cap code's C5 fixes exactly one
antipodal pair {c, −c}, and the code holds exactly one of the two, its centre. Every code has charge 6 under the indicator
grading.

The ε-phase sets are {0} for the hidden 8 (P1.4i item 1), {0, ¼, ½, ¾} for the C3-codes and {0, ½} for the indicator grading.
All three are disjoint from the sheet phases. The cap/anti-cap codes reach every phase.

**3. Cover axis (C3).** Λ₆ ⊂ Λ_d ⊂ ℤ¹² for each d | 6, so ℝ¹²/Λ_d, d ∈ {1, 2, 3, 6}, are the covers between U(1)¹² and
ℝ¹²/Λ₆. Escape A (all four sheets) and escape B are characters of ℝ¹²/Λ_d **only for d = 6**. The characters of ℝ¹²/Λ₆ are
exactly ℤ¹² + (1/6)ℤ(1,…,1). This independently re-executes P1.4i item 5.

*Reading note on (dd)(i) (red-team nit 3; executed in `redteam.review_s1_hopf_route_consolidated_obstruction`, not in this
certificate).* "Only for d = 6" is a statement about escape A on all four sheets and escape B. On the ±4 pair alone, the
3-fold cover ℝ¹²/Λ₃ already satisfies C10:
- escape A restricted to n = ±4 (c_{±4} = ∓1/3) is a character of ℝ¹²/Λ_d, d | 6, iff d ∈ {3, 6};
- a source of weight ±(1/3)(1,…,1) has ε-phase ±1/3, which is exactly the ±4 sheet phase and misses ±2. It is a
  character iff d ∈ {3, 6}.

By item 4, a C3 ∧ C lift lives on one pair. So V5's {±4} branch does not need the 6-fold cover, if C10 asks only for
ε-neutrality of the fed sheets. No verdict changes, because V5 is OPEN.

**4. LEMMA (C4, sharpens P1.4f item 2).** Under P1.4f's reading of C3 together with C, a non-zero linear lift lives on
**exactly one charged pair, {±2} or {±4}**. So a C3 ∧ C lift never feeds both |n| = 2 and |n| = 4. The literal C3 (a
charge-2 source mapped into sheet 2 only) is a C3 lift that C kills.

**5. OBSTRUCTION (the consolidated statement).** On the Hopf route, with every check executed so far:

- **Compact torus.** Under every code-monomial grading, the source reaches the charged sheets only through the 24 cap/anti-cap
  codes, at every degree (K2, K3). At degree 1 it does so only link-dressed (K4). Feeding needs a cap grading other than the
  canonical indicator one, for example the centre grading: a declared choice, classified but not adopted. The alternative is a
  non-monomial grading (K8, open). The one channel built so far (K5) is a FAMILY under C10 + A5, with C11–C13 still to be
  imposed.
- **6-fold cover.** C3 and PC cannot both hold (V1, V2). Keeping PC_all leaves 20 lifts, all with c = d/6. Keeping PC₄ alone
  leaves at least 70 lifts, on which the 2I metric ratio c/d takes several values (at least four), so it is not fixed; that
  these lifts are finitely many rests only on a sandbox run. In both cases g stays
  free. Dropping both C3 and PC leaves c free. Keeping C3 alone confines the map to one charged pair, and that branch is not
  closed.
- **No closed branch yields a unique map with fixed normalisation.** Every row closed under C10, C11-Q60 and C13 is EMPTY, or a
  FAMILY in which the coupling g (C12) is free (V3, V4, V6, by P1.4h's lift-independent pole). So on every branch closed so
  far, Con's datum alone does not finish the Hopf route. Each non-empty closed branch still needs a principle that fixes C12,
  and under PC₄ alone also the 2I metric c.

## Proof

*Item 1.* Each verdict is the cited result's statement, within that result's scope. Part A of the certificate checks that each
cited folder holds its certificate, RESULT.md and check.toml, with the expected id and problem and gating = true. Part B
re-executes the five fast branch-deciding certificates, P1.4g–k (default), or all nine, P1.4c–k (`--full`). It requires exit
0, no FAIL line, and the pinned check count (12, 20, 29, 51, 59; with `--full` also 50, 38, 34, 18). Each of the nine is also a
gating team-CI check of its own on every push.

Part D checks the table's consistency:
- every compact-torus source action of P1.4j has a row;
- the C3/PC axis has exactly one row per constraint set;
- EMPTY is monotone along that axis (C3 + PC₄ ⊂ C3 + PC_all, PC₄ ⊂ PC_all, and so on);
- every decided row cites a registered check, and every OPEN row carries a next step;
- the closed FAMILY rows are exactly V3, V4, V6, each with g free.

*V8 (text).* Torus invariance of ψ_n(q)†y_x needs w(x) = n e_q + c_n(1,…,1). For g ∈ Stab(x), covariance gives
n e_{g·q} + c_n 1 = n e_q + c_n 1, so g·q = q, whatever the real number c_n is. So q is a fixed point of Stab(x): none for a
C3-code, and c(x) or −c(x) for a cap/anti-cap code (item 2). There the fibre character is faithful (P1.4k B4), so
t_{x,q} = ζ^{n s(g,q)} t_{x,q} forces t = 0. For an antilinear coupling, replace w by −w.

*Item 2.* Everything is exact. The engine supplies the vertex permutations of the 60 rotations (`geometry.a5_rotations`), the
code action (`histories.a5_on_codes`), `chosen` and `uh_support`. Stabilisers, their vertex orbits and their fixed points are
enumerated. The charge lattice of an orbit is the gcd of its stabiliser's orbit sizes on the 12 points: an A5-covariant weight
is constant on those orbits (P1.4j item 3). The vertices stand in for Q55's base points B through the A5-set isomorphism
(P1.4j item 2 and P1.4k item 2: a text step with executed support there). The ε-phases of monomials in variables with charges
in mℤ are the multiples of gcd(m, 12)/12, and the sheet phases are compared as Fractions.

*Item 3.* Λ_d has the ℤ-basis e_i − e_{i+1} (i < 11) together with d·e₀. A rational weight w is a character of ℝ¹²/2πΛ_d iff
w·k ∈ ℤ for every basis vector k. Escape A is tested as w = n e₀ − (n/12)(1,…,1) for all four n. Escape B is tested as
w = ±(1/6)(1,…,1). Since ℤ¹²/Λ₆ ≅ ℤ/6 through Σk mod 6, the lattices between Λ₆ and ℤ¹² are exactly the Λ_d, d | 6.

*Item 4.* On V_n, R_{z^k} acts by ζ^{−nk}. The four exponents −nk mod 10 are distinct iff k ≢ 0, 5. By P1.4f's lemma
(End_A5(H8 ⊗ ℂ) = M₂(ℂ)), σ(1) = 1₄ ⊗ s has at most 2 eigenvalues, so the certificate enumerates every eigenvalue set
E ⊂ ℤ/10 with |E| ≤ 2 and every unit k. The sheets reached form a set S with |S| ≤ 2. C makes S closed under n ↦ −n
(T_n ≠ 0 iff T_{−n} ≠ 0, since λ_{−n} = conj λ_n and μ_{−n} = conj μ_n). The closed sets that occur are exactly ∅, {±2}
and {±4}.

## Scope (the hypotheses this holds under)

- Every row holds only under the hypotheses of the result it cites: Q55's carrier and gauge action, MAP_SPEC's constraint
  readings (C10 as covariance of the joined operator; C11-Q60; C13 read at the vacuum through the source propagator), and
  integral A5-covariant charges on K.
- **Not claimed:** anything for the OPEN rows. A unique map in any branch. The completeness of the PC₄ point set (V4). Any C11
  or C13 statement on the centre-graded channel (K5). Any reading of C3 outside P1.4f's (antilinear or nonlinear readings are
  not covered).
- V8 is a text step on executed finite data, labelled as such.
- Part B re-runs P1.4c–f only with `--full`. In the gated run their verdicts rest on their own gating checks.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a), `…_c4_native_lines_j_weights/` (P1.4b) | sheet types χ₄; native lines | review pending | cited (sheet types); not re-run |
| `results/2026-12-06_s1_hopf_c11_frame_section_scale/` (P1.4c), `…_c_product_compatibility/` (P1.4d) | frame segment, c free; PC per sheet | review pending | re-run with `--full` |
| `results/2026-12-06_s1_hopf_general_lift_pc/` (P1.4e), `2026-12-07_s1_hopf_fibre_star_c3/` (P1.4f) | PC_all complete (20 + 0); C3 ∧ PC₄ ⟹ T = 0 | review pending | re-run with `--full` |
| `results/2026-12-07_s1_hopf_pc4_c_real_points/` (P1.4g), `…_joined_c10_c12_c13/` (P1.4h) | PC₄ ≥ 70 lifts; C13 cuts nothing, g free | review pending | re-run (Part B) |
| `results/2026-12-07_s1_hopf_central_element_c10/` (P1.4i) | ε, compact; escapes and Λ₆ | review pending | re-run (Part B); item 5 re-derived (item 3) |
| `results/2026-12-13_s1_hopf_h64_weight_classes/` (P1.4j), `…_h64_cap_degree1/` (P1.4k) | H64 gradings; cap degree 1 | review pending | re-run (Part B); orbit and stabiliser data re-derived (item 2) |
| `results/2026-12-04_s1_map_spec/` (P1.1) | constraints C1–C18 | **established** | cited |
| `proposals/2026-12-13_mckay_quiver.md` (explorer) | McKay multiplication route closed; Y₁ | Lead: Y₁ adopted as a LEMMA only | not used here; next session |
| `research_archive/2026-11-12_q55_hopf_wilson/`, `…_q60_hopf_h64_frame/` (Q55, Q60) | the carrier; one charge-2 source cannot feed ±2, ±4 | archive | used through the cited certificates; item 4 is the C3 analogue of Q60 |
| grep of `docs/`, `research_archive/`, `claude_team/` (2026-12-13 12:18 UTC): "6-fold cover", "Lambda_6", "Λ₆", "cap centre", "consolidated Hopf", "C3′", "Hopf route" | The first five occur only in the team's own P1.4h–k results, the notebooks, PROGRAMME, DIGEST and the s1 lock. "C3′" also occurs in MAP_SPEC and P1.4b/h. "Hopf route" has one archive hit, Q55's theorem file, which uses it in another sense ("do not replace the Hopf charged carrier with the old v61/no-Hopf route"). No branch table of the Hopf route exists anywhere | — | executed (grep) |

No shared-Queue item was taken. Items 2–4 re-derive or sharpen the cited results. The branch table and its consistency
checks are the new content.

## What stays open

- **For Con (unchanged, now in one table):** (dd)(i) K vs Cov; (dd)(ii) the source's torus action; C3 vs PC. The table above is
  what each choice implies. Under K the route survives only through a cap grading other than the indicator one (a declared choice; the centre grading is
  the one built) or a non-monomial grading.
  Under Cov, C3 and PC cannot both stand. On V5's {±4} branch, if C10 asks only for ε-neutrality of the fed sheets, a
  cover with d ∈ {3, 6} already meets it (reading note after item 3; V5 stays OPEN).
- **Even after Con rules,** every closed non-empty branch keeps C12 (g) free. The Hopf route needs a principle that fixes the
  coupling normalisation. P1.3d's observation applies: for source-function joins C11 and C12 are one constraint, so the
  candidate is a C11 reading that fixes g, not only the lift's Gram.
- **OPEN rows and their next attempts:**
  - K5/K6: C11 on the centre-graded span, then C13.
  - K7: assemble the rank-4 cap gradings.
  - K8: the dihedral weight-orbit types.
  - V5: C11-Q60 on the one-pair C3 lifts.
  - V7: Q55's transport T₂(a) with w = 1/6.
  - V9: the cover's weight classes on H64.
  
  None is to be run as a new premise session without a Lead or Con decision.
- **Next s1 session:** the Y₁ LEMMA adopted by the Lead (`proposals/2026-12-13_mckay_quiver.md` T9: Y₁ : V₂¹⁵ → V₄¹⁵ an
  A5-equivariant isomorphism with Y₁†Y₁ = 5/φ², deterministic, CI-registered; not on the source; no Ward test).

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
