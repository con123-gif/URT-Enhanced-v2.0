# Charged classes on the v61 route are empty under Hypothesis L: with local gauge covariance and a global source, a term of source bidegree (p, q), p ≠ q, needs a matter operator whose net fermion number is a non-zero multiple of 48. So every charged class of MAP_SPEC's 𝒪 (bilinears and pairings, any link dressing and range) is empty, at every bidegree, for every C3′ unit, compact torus or cover. MAP_SPEC part (iv) executed and sharpened

- Problem: P1.2 (MAP_SPEC part (iv), §4.2, "argument, not executed" since 2026-12-04; the "charged classes" cell of the OPEN row W20 of `s1.v61_route_consolidated_obstruction`)
- Lane: s1
- Type: OBSTRUCTION (with a CLASSIFICATION of the translation-invariant charge lattice)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact; archived v61 lattice; hypotheses H1–H5 below)
- Review: agreed (Lead review 2026-12-14 08:08 run, `REVIEW.md`, check `lead.review_s1_v61_charged_class_obstruction`; 3 nits, no statement change)
- Executed: sandbox 2026-12-14 04:18 UTC: exit 0, 45 checks, 2.5 s, under `python -W error` (numpy, sympy, python-flint). With python-flint blocked (Fraction-elimination fallback for one rank): exit 0, 45 checks. `team_ci.py run --only`: pass (0.96 s). Team CI run 49211674775 on 6ca9203: ✅ PASS (this check 1.83 s; all s1 checks pass).
- Check: `s1.v61_charged_class_obstruction`

## Setting

**Matter and gauge group (H1).** The archived v61 lattice (`Newton_Cathedral_Full_v61.py`, imported, R_EXACT and M_EXACT
unmodified): 48 sites (6 × 2³), 11 directions, 528 links, with site–link incidence B (48 × 528, column l = e_start − e_end).
Fermions ψ_{x,a}, ψ̄_{x,a} (a = 1..4) and link variables U_l = e^{iθ_l}. A gauge parameter λ ∈ ℝ⁴⁸ acts by
ψ_x → e^{iλ_x}ψ_x, ψ̄_x → e^{−iλ_x}ψ̄_x, θ → θ + Bᵀλ. The argument uses only λ ∈ ℝ⁴⁸, so it covers the compact torus
U(1)⁴⁸ and every cover alike. The archived kernel satisfies C4 for this action (Part A).

An operator O (a polynomial in ψ, ψ̄, U^{±1}) has **site-charge vector** c ∈ ℤ⁴⁸ if O ↦ e^{ic·λ}O. A monomial with fermion
content f (+e_x per ψ at x, −e_x per ψ̄ at x) and link powers m ∈ ℤ⁵²⁸ has c = f + Bm. Every column of B sums to 0, so
Σ_x c_x = n_F, the net fermion number #ψ − #ψ̄.

**Source (H2).** y ∈ H8 ⊗ ℂ is a global amplitude, not a site field (MAP_SPEC §0, §4.2). The gauge group acts on y by any
finite-dimensional unitary representation ρ whose constant part ρ(α·1) = e^{iq_yα} is the clock rotation (C3/C9). Here
q_y ≠ 0 is C3′'s open unit; MAP_SPEC writes q_y = 2. ρ is a sum of characters: there are eigen-coordinates y_j with
ρ(λ)y_j = e^{ik⁽ʲ⁾·λ}y_j and Σ_x k⁽ʲ⁾_x = q_y for every j. A5-commutation is **not** assumed. If it holds, Schur's lemma
allows at most two distinct k⁽ʲ⁾ (red-team nit 2 on MAP_SPEC), but nothing below needs that.

**Join (H3).** J = Σ_α s_α(y, ȳ) O_α(ψ̄, ψ; θ), with each s_α a polynomial of bidegree (p, q) and each O_α a finite sum of
monomials of any range and any link dressing.

**Joint gauge covariance (H4).** J is invariant when λ acts on y, ψ, ψ̄ and θ together. This is MAP_SPEC's C4 read on the
joint system (row C3″; §4.1's Scope paragraph).

**Hypothesis L for the translations (H5).** This is P1.2a's Hypothesis L, applied only to the four unit translations, in
action form: J(y; τ·ψ, τ·ψ̄, θ′) = J(y; ψ, ψ̄, θ). The translations have spinor factor 1, ε = +1, det R = +1 and
s₀ = +1, so they are **untied under all four ties** (π_P(τ) = π_T(τ) = 0) and do not act on y. Spinor factor 1 also
means they act on ψ and ψ̄ alike, which is the canonical extension of L to pairing (Nambu) operators.

## Statement

**Theorem.** Assume H1–H5. Write J = Σ_μ μ(y, ȳ)Õ_μ, where μ runs over the monomials in the eigen-coordinates
(multidegree a in y, b in ȳ, |a| = p, |b| = q) and w(μ) = Σ_j (a_j − b_j)k⁽ʲ⁾ is μ's weight.

**(i) Weight matching.** Every field monomial in a non-zero Õ_μ has site-charge vector −w(μ). In particular w(μ) ∈ ℤ⁴⁸
whenever Õ_μ ≠ 0, even under a cover.

**(ii) Translations force uniform charge.** For every non-zero Õ_μ, w(μ) = w₀(μ)·(1, …, 1) with w₀ ∈ ℤ, and
48 w₀ = (p − q) q_y.

**(iii) The obstruction.** Let p ≠ q. A non-zero term needs (p − q)q_y ∈ 48ℤ∖{0}. Its matter operator then has net
fermion number n_F = −(p − q)q_y with |n_F| ≥ 48, so it contains at least 48 fermion fields. It also carries the same
non-zero charge −w₀ at every one of the 48 sites.

**(iv) Corollary: MAP_SPEC's charged classes are empty.** The matter operator space 𝒪 of MAP_SPEC §2 holds bilinears
(n_F = 0) and pairing operators ψᵀΓψ, ψ̄ᵀΓψ̄ (n_F = ±2), with any link dressing and any range. On 𝒪, **every charged
class (p ≠ q) is EMPTY**. This holds
- at every bidegree;
- for every unitary ρ on y with the clock as its constant part (A5-commuting or not);
- for the compact torus and for every cover;
- for every C3′ unit q_y ≠ 0;
- for every tie.

Executed exhaustively on the range-≤1 pairing monomials: there are 1008 distinct site-charge vectors, all with sum ±2,
and none is translation-invariant.

The minimal A5-invariant charged classes are MAP_SPEC's (2,1)/(1,2) (dim 6, |charge| 2) and (2,0)/(0,2) (dim 3,
|charge| 4). At q_y = 2 they would need n_F = ∓2 and ∓4, which is a pairing and two pairings. Both are excluded.

**(v) Neutral classes (side result).** Let p = q. Then w₀ = 0, so every surviving Õ_μ is gauge-invariant at every site.
A source monomial of non-zero weight drops out. For example, y_iȳ_j with k⁽ⁱ⁾ ≠ k⁽ʲ⁾ is a non-zero sum-zero weight and is
not translation-invariant, so Õ_μ = 0. If all k⁽ʲ⁾ are equal there is no restriction. This is the setting of P1.2a–P1.3c.

**(vi) What each hypothesis does (teeth, executed).**
- **Drop H5, the declared localisation.** A declared k = 2e_{x₀} on both quartets admits an explicit gauge-covariant
  charged term: a (2,1) monomial of weight 2e_{x₀} times ψ̄_{x₀,1}ψ̄_{x₀,2}, of charge −2e_{x₀}. Its charge vector has a
  translation orbit of 48, so the term breaks Hypothesis L.
- **Drop local covariance in H4, keeping only the global U(1).** Σ_x ψ̄_{x,1}ψ̄_{x,2} is translation-invariant with total
  charge −2. Its 48 monomials carry 48 distinct site-charge vectors, so it has no site-charge vector at all.
- **Drop the global-source reading in H2** by promoting y to a site field. That is a new premise and is not tested here.
- **Leave 𝒪** for operators with ≥ 48 fermion fields. The least |p − q| with 48 | (p − q)q_y is 24, 48, 12 and 72 for
  q_y = 2, 1, 4 and 2/3 (brute force). The existence of a lattice-covariant operator of that kind is **not** claimed.

**(vii) The one-body framing.** Read the join as a one-body kernel h + J on ℂ¹⁹², as in P1.2a–P1.3c. Then every O_α is a
bilinear (n_F = 0), and global charge matching C3 alone gives (p − q)q_y = 0, so p = q. The local argument above is what
excludes the pairing (Nambu) channels: MAP_SPEC's 𝒪 lists them, and Q53 left "the charged pairing channel" open.

**Corollary (bearing on the v61 table).** The "charged classes" part of the OPEN row W20 is EMPTY under the v61 chain's own
Hypothesis L (its translations), with no new premise. It is also **independent** of the torus-versus-cover datum that
decides the Hopf route (P1.4i, (dd)(i)), and of C3′. On the v61 route a charged coupling needs one of three things:
- a declared localisation, which breaks L;
- a site-field source, which is a new premise;
- a global-only U(1) for the source, which drops local C4.

The consolidated table is not edited here.

## Proof

Everything listed as executed is in `certificate.py`. Steps 1 and 2 are written.

**Part A (native anchor, executed).**
- The lattice data are 48, 11, 528, 6 and 2. No link is a self-loop, and B is built exactly.
- On all 1056 link terms, e_row − e_col = +B[:, l] (forward hop) or −B[:, l] (backward hop). This is exact on the term
  structure.
- The archived kernel's off-diagonal block support is exactly the term list (912 blocks).
- C4 holds on the full archived 192 × 192 kernel, G_λ h(θ) G_λ† = h(θ + Bᵀλ), at a deterministic non-flat θ and λ. This
  is a float check (2.8 × 10⁻¹⁶).

**Part B (executed): BZ⁵²⁸ = Λ₀ := {v ∈ ℤ⁴⁸ : Σv = 0}.**
- Every column lies in Λ₀.
- A BFS spanning tree gives an explicit integer c_x with Bc_x = e_x − e₀ for each of the 47 sites x ≠ 0, each checked by
  multiplication.
- rank B = 47 over ℚ (flint; Fraction elimination on the fallback path).

So link dressing can move charge between sites but cannot create it, and the reachable charges of monomials with fermion
content f are exactly f + Λ₀.

**Part C (executed).**
- Each of the four unit translations is a bijection of sites and of links, l = (x, d) ↦ (τx, d), and commutes with the
  start and end of every link. So B[τx, τl] = B[x, l], and a monomial of charge c is mapped to one of charge τ_*c (up to
  the constant sign that θ′'s π-shifts give).
- Each translation is a symmetry of the archived kernel, P h(θ) Pᵀ = +h(θ′), with spinor factor 1 (float check, ≤ 4 × 10⁻¹⁷).
- The group is transitive on the 48 sites, which re-executes P1.2a Cor. 3.
- The translation-invariant vectors of ℚ⁴⁸ are exactly ℚ·g (exact nullspace, dimension 1). The computed g is integral
  and primitive, so the invariant integer vectors are ℤ·g.
- Σg = 48. So the invariant integer vectors with sum n exist exactly for n ∈ 48ℤ (listed for |n| ≤ 96), and with sum 0
  only the zero vector exists.

**Part D (executed).**
- Exhaustive enumeration of the range-≤1 classes. There are 48 on-site and 456 neighbour pairs. Pairings appear in both
  orientations, undressed or dressed by one link between the two sites with power ±1, which gives 3120 cases. Spinor
  labels do not change site charges.
- All 1008 distinct pairing charge vectors have sum ±2, and none is translation-invariant.
- The bilinears have 1825 distinct vectors, all with sum 0, and the only invariant one is 0.
- Weight bookkeeping, symbolic (sympy): Σ_x w(μ)_x = (p − q)q_y for 1116 multidegrees, with 1, 2 or 8 eigen-coordinates.

**Step 1 (written, (i)).**
- By H4, Σ_μ e^{iw(μ)·λ}μ(y, ȳ)Õ_μ(G_λ·fields) = Σ_μ μ(y, ȳ)Õ_μ(fields) for all λ.
- The μ are linearly independent polynomials (distinct multidegrees in the eigen-coordinates), so
  e^{iw(μ)·λ}Õ_μ(G_λ·) = Õ_μ(·) for each μ.
- Expand Õ_μ in field monomials. These are linearly independent eigen-operators with characters e^{ic·λ}. Hence
  c = −w(μ) for every monomial with a non-zero coefficient (distinct characters of ℝ⁴⁸ are linearly independent).
- c is integral, so w(μ) is integral.

**Step 2 (written, (ii)–(iv)).**
- By H5, τ fixes y. Linear independence of the μ gives Õ_μ ∘ τ = Õ_μ.
- By Part C, τ maps the charge class −w(μ) to −τ_*w(μ). If Õ_μ ≠ 0, invariance therefore forces τ_*w(μ) = w(μ) for all
  four generators.
- By Part C, w(μ) = w₀·g = w₀·(1, …, 1) with w₀ ∈ ℤ. By Part D, 48w₀ = Σ_x w(μ)_x = (p − q)q_y.
- If p ≠ q and q_y ≠ 0, then w₀ ≠ 0. Then n_F = Σ_x c_x = −48w₀ ∈ 48ℤ∖{0}, and the number of fermion fields is at least
  |n_F| ≥ 48. This is (iii).
- (iv): bilinears have n_F = 0, which forces (p − q)q_y = 0. Pairings have n_F = ±2 ∉ 48ℤ. Part D executes this on the
  range-≤1 classes, and Parts B–C give it at every range.
- (v) is (ii) with p = q.
- (vii): a bilinear has n_F = 0, so C3's global matching −n_F = (p − q)q_y already forces p = q. ∎

If q_y = 0 (the gauge group does not act on y), then every w(μ) = 0 and every Õ_μ is gauge-invariant. C3, imposed
separately, then again forces p = q. So charged classes stay empty.

## Scope (the hypotheses this holds under)

- **H1–H5 as stated.**
  - H4 is C4 read on the joint (y, ψ, θ) system, MAP_SPEC's C3″. Red-team nit 1 on MAP_SPEC notes that the charged case
    needs exactly this extension. Here it is a stated hypothesis, not derived.
  - H5 is P1.2a's Hypothesis L restricted to the translations. It is the v61 chain's existing premise and is not new.
    Its extension to pairing operators is the canonical one (spinor factor 1).
  - H2 takes y global and ρ unitary with the clock as constant part.
- **The archived 6 × 2³ lattice only.** The same written argument gives "V | n_F" on any connected lattice whose
  translation group is site-transitive with V sites. That general form is a remark; it is executed only for V = 48.
- **Operator level.** The theorem is about the charge content of the join's terms. No Nambu (384-dim) kernel is built,
  and none is needed: the obstruction is the same however a pairing term is written as a kernel.
- **Not claimed:**
  - the existence of any charged join with a ≥ 48-fermion matter operator;
  - C10–C13 on charged classes (they are empty under H1–H5);
  - anything under the site-field premise or a declared localisation.
- No gate is closed and no physical identification is made. δ⋆, δ_cl and Δ are untouched. There are no fitted or measured
  inputs and no random matrices. The deterministic θ and λ are test points for the float anchor only.

## Prior-work ledger

Searched `docs/`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` (2026-12-14 04:12–04:19 UTC) for:
site-transitiv(e/ity), declared localisation, declared k, site field, charged class, pairing channel, charged pairing,
Majorana, fermion number, Nambu, BdG, charged join, pairing operator, charge vector.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s1.map_spec` MAP_SPEC §4.2 / part (iv) | Charged classes need a declared k⁽ⁱ⁾ (up to two), a site-field y, or a global-only U(1) | established (red-team AGREE on the conclusion; nit 2: two characters); "argument, not executed" | executed here and strengthened: any ρ (any number of characters), cover as well as torus, any q_y; "needs a declared k" becomes "empty under L" |
| `s1.v61_site_matter_factor` (P1.2a) Cor. 3 | Translations are site-transitive; a translation-invariant integer k is constant, so Σk = 2 needs 1/24 | established | transitivity re-executed (Part C); H5 is its Hypothesis L |
| `s1.v61_route_consolidated_obstruction` W20 | "charged classes" OPEN | OBSTRUCTION, review pending | this result closes that cell under L; the table is not edited |
| Q53 `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` | Joins are A5-invariant source functions × A5-neutral gauge-invariant matter; "not settled: the charged pairing channel" | archived theorem | read; the pairing channel is settled here under H1–H5 (empty) |
| `s1.hopf_central_element_c10` (P1.4i) | On the Hopf route, compact U(1)¹² vs the 6-fold cover decides emptiness | CLASSIFICATION + OBSTRUCTION, review pending | cited for contrast: on v61 the verdict does not depend on it |
| Q161cn `research_archive/2026-11-19_q161cn_q96_majorana/` | Global charge selection of Q96 right-singlet Majorana coefficients (q_i + q_j = 0) | archived, conditional | read; a different object (registry, global charge, no lattice locality) |
| `URT_FACE_EDGE_QUARTET_PAIRING_STATUS_2026_11_10.md`, `URT_C3_SCHUR_DRESSED_CLOCK_THEOREM_2026_11_10.md` | Source-side Sym²H13 pairing channels; a declared edge-pair insertion | archived | read (hit lines); source-side, not v61 matter |
| `claude_team/cathedral_bots/source_interactions/runs/20261213T122004Z/REPORT.md` | Localises all H64 y at a declared centre with charge 2 on Q101's centred graph; "charged states need boundary flux" | bot report, conditional | read; it is escape (vi)-1 (declared localisation), on another graph; nothing taken |

No archived file executes the charged-class argument on the v61 lattice, or states the 48 | n_F condition. No
shared-Queue item was taken.

## What stays open

1. The three escapes are premise calls for the Lead or Con, not s1:
   - a declared localisation (breaks L);
   - a site-field source;
   - a global-only U(1) for the source.
2. Whether any lattice-covariant, gauge-covariant matter operator with |n_F| = 48 (charge ∓1 at every site) exists and
   could carry a charged join at |p − q| = 24 (q_y = 2). It is outside MAP_SPEC's 𝒪. Not attempted, and not proposed as
   a session.
3. W20's other parts, (2,2) neutral classes and range > 1, under C13 and RP: unchanged (W14 still applies to
   source-function joins).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
