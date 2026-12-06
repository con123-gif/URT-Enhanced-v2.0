# Free reflection positivity plus a single vacuum pole fix the clock at c_t = r_t (v61's declared c_t = 1) but not the coupling normalisation C12

- Problem: P1.3 (P1.3d: the "RP + single vacuum pole" idea for C12; LEAD DIRECTIVE 2026-12-04 16:20, item 3)
- Lane: s1
- Type: CLASSIFICATION, with an OBSTRUCTION corollary for C12
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 80 checks, 7.5 s); `team_ci.py run --only s1.v61_os_single_pole_clock`: pass (7.50 s); team CI run 47622581293 on 2e045c0: ✅ PASS (15.38 s)
- Check: `s1.v61_os_single_pole_clock`

## Notation

X(c) = m·MASS + κ_s K_s + r_s W_s + κ_t K_t + r_t W_t is the P1.3a five-coefficient family on the archived v61 lattice
(48 sites, 8 half-cube future links), a = m − 3r_s. The archived reflected family is
X_s(ω) = (r_t − M) − r_t cos ω + i s c_t sin ω at zero spatial momentum on γ₀ = s, with radicand
Q_p(x) = S² + (A − r_t C x)² + c_t² C²(1 − x²), A = r_s B + r_t − M (`research_archive/urt_anisotropic_overlap_os_region.py`).
Its free OS region (v61 `regulator_frontier()["free_OS_region"]`, label E) is

O = {0 < c_t ≤ r_t, 0 < M ≤ r_t − √(r_t² − c_t²), R_p ≥ 0 for every spatial momentum}.

S is the single-pole locus of the Wilson kernel's p = 0 propagator: N(B) = (r_t² − κ_t²)/4 = 0 (P1.3a (iv), P1.3c (iii)).

## Statement

**(i) Identification (executed).** v61's c_t is the temporal kinetic coefficient κ_t, its r_t is the temporal Wilson
coefficient, and its height is M = r_t − a. Exactly: on p = 0, γ₀ = s the operator X(c) is the ring
a − α_s T₆ − β_s T₆⁻¹ with α_s = (r_t − sκ_t)/2 and β_s = (r_t + sκ_t)/2. Its symbol on the six antiperiodic momenta is the
archived X_s(ω) with c_t = κ_t (symbolic). At three anisotropic points (κ_t ≠ r_t) and at c₀, the full 192-state spectrum of
X(c)†X(c) equals the archived Q_p(cos ω) (float, max difference 9.2·10⁻¹⁴). The archived v61 operator is the point
c_t = r_t = 1. The archived code names c_t `temporal_kinetic` and r_t `temporal_wilson`. This settles the second half of
open uncertainty (g): the P1.3a ledger's inference is now executed.

**(ii) The radicand is the product of the two Wilson symbols (symbolic).** Q₀((z + 1/z)/2)·z² = (az − αz² − β)(az − α − βz²).
So the overlap's branch points are the Wilson kernel's poles. The x² coefficient of Q₀ is r_t² − c_t² = 4N(B), and its
discriminant is 4c_t²(a² + c_t² − r_t²), which is the archived reality condition. The temporal hop blocks (r_t ∓ c_tγ₀)/2
have eigenvalues (r_t − c_t)/2 and (r_t + c_t)/2 (each twice), with determinant N(B)². So S ∩ {r_t > 0} = {|c_t| = r_t > 0}
is exactly the boundary of the archived Wilson RP cone |c_t| ≤ r_t (`urt_lorentz_cone_matching.py`), where the hop becomes
rank 2. On S the radicand is
linear, Q₀ = a² + r_t² − 2ar_t x. It has one branch point, cosh E* = (a² + r_t²)/(2ar_t), so E* = ln(r_t/a), the Wilson
single-pole energy, and the overlap cut is semi-infinite. Off S (c_t < r_t) the cut is finite, and its second end is the
second Wilson pole.

**(iii) Classification of the pair (exact).** O ∩ S = {c_t = r_t > 0, 0 < M ≤ r_t}. On S, R_p = c_t²A² ≥ 0 holds
identically, so the spatial condition is automatic. The other branch c_t = −r_t of S lies outside O. Requiring a finite
pole with a non-zero residue removes the endpoint M = r_t (a = 0, where g(t) is a contact term):

**O ∩ S_finite = {c_t = r_t > 0, 0 < M < r_t}.**

An exact census of 126 rational points agrees (the Hankel test run on the 6 × 6 ring, both γ₀ sectors). Neither condition
selects alone: O admits two-pole points (c_t < r_t), and S admits non-OS points (c_t = −r_t, or M > r_t).

**(iv) What the pair selects in v61 (exact).** At v61's (r_t, M) = (1, M_EXACT), the c_t-section of O is
[√(2M − M²), 1] = [0.977902942000 ± 4·10⁻¹³, 1], which is v61's own "surviving clock interval". S meets it only at
**c_t = 1**. v61 records c_t = 1 as a declared input (`finite_transfer_regulator_certificate()`: "clock_normalization":
"c_t=1", "new_input": True). Under the archived common-cone relation d = c_t²/2, a = 1 − c_t²/2 (the gauge face weights),
the same point gives the face-democracy weights a = d = 1/2, which v61 also declares. So, within this scope (free level,
flat links, the archived reflected family), MAP_SPEC C13 plus the archived free OS region derive what v61 declared. The archived "inherited metric"
c_t = 2/√5 is OS-repairable (M ≤ 1 − 1/√5), but N(B) = 1/20 ≠ 0. At M = 1/2 it has two branch points, 3/2 and 7/2, so it
fails C13.

**(v) Obstruction: the pair does not fix C12 (exact, within scope).** Take the R-even (1,1) join
c(y) = c₀ + s₃(y)d₃ + s₅(y)d₅ (P1.2a; s_α = |P_α y|² ≥ 0, independent over the quadrant). "O and a finite single pole at
every source value" is the polyhedral cone

K = {δκ_t = δr_t, δa ≥ 0, δr_t ≥ δa} for each α.

K is closed under d → λd for every λ > 0, and s_α(√λ y) = λ s_α(y), so the coupling scale is the source scale. On a bounded
source domain, c₀ is relatively interior: its margins are 1 − M = 0.209 and M = 0.791. The admissible set then contains a
relatively open neighbourhood of 0 in the C13 subspace (certified on [0, 1]² by its corners). In both cases no coupling
normalisation is isolated. The pair fixes the clock (C13 is one linear equation per source direction) and otherwise
imposes only inequalities. **C12 needs a principle that fixes the source scale**: C11's isometric normalisation, or a
native normalised source domain. P1.3a's chamber cone is K ∩ {δa + 2δr_s ≥ 0, δa + 6δr_s ≥ 0}. The extra conditions are
the static-sector masses μ_j > 0, which are gap and species conditions, not RP conditions.

## Proof / construction

- (i) `certificate.py` Part A. The pieces are rebuilt exactly with the P1.3a rules (Gaussian integers ×16, from the
  imported v61 lattice). The 6 × 6 sector is extracted exactly with an invariance check. T₆ ↔ ζ on ζ⁶ = −1 is checked
  exactly, modulo ζ⁶ + 1. The symbol identity is symbolic. The X†X spectrum is checked in float against the archived
  formula, evaluated with S², B and C from their archived definitions (on N_s = 2: S² = 0, B = 2j, C = [p = 0]).
- (ii) Expand (a − αz − β/z)(a − α/z − βz) = a² + α² + β² − a(α + β)(z + 1/z) + αβ(z² + z⁻²), then use z + 1/z = 2x,
  α + β = r_t and (α − β)² = c_t². The hop eigenvalues come from the characteristic polynomial (sympy).
- (iii) If c_t² = r_t² and c_t > 0, then c_t = r_t, the height bound r_t − √(r_t² − c_t²) becomes r_t, and R_p = c_t²A².
  Conversely, O forces c_t > 0. The pole is at finite energy iff a ≠ 0 (P1.3a: E = |ln|a/r_t||). The census is exact
  rational arithmetic.
- (iv) For 0 < c ≤ 1 and 0 < M < 1: M ≤ 1 − √(1 − c²) ⟺ √(1 − c²) ≤ 1 − M ⟺ c² ≥ 2M − M². S at r_t = 1 with c > 0 gives
  c = 1, and 1 ≥ 2M − M² because (1 − M)² ≥ 0.
- (v) An affine function f₀ + Σ s_α f_α is positive on the closed quadrant iff f₀ > 0 and every f_α ≥ 0. Apply this to
  κ_t(s) − r_t(s) ≡ 0, a(s) > 0 and M(s) = r_t(s) − a(s) > 0, with a₀ = 1 − M > 0 and M₀ = M > 0. r_t(s) > 0 follows. Grid
  checks up to s = 10⁶ confirm it, with four out-of-cone directions leaving.

## Scope (the hypotheses this holds under)

- O is used **as archived** (v61 label E; v46 marks the transfer of the free spectral cone proof to the finite-volume site
  reflection as C). It is not re-proved here. O concerns the free overlap built on the kernel. S concerns the Wilson
  kernel's own p = 0 propagator (MAP_SPEC C13 for the joined v61 Wilson operator). The pair is the notebook Idea
  "RP + single vacuum pole", read in exactly that way.
- R_p ≥ 0 is evaluated at the 8 spatial momenta of the archived N_s = 2 lattice. There it adds nothing beyond the height
  bound, so the c_t-section in (iv) is exactly [√(2M − M²), 1]. On larger spatial lattices R_p ≥ 0 could cut the lower end
  of the section (not computed). The selected point is unaffected, because R_p = c_t²A² ≥ 0 holds identically on S, and
  the section stays non-degenerate near c_t = 1 as long as A ≥ a > 0.
- Flat links (and their gauge orbit through P1.3a); the R-even χ = 1, range ≤ 1, (1,1) class for (v); C13 read as in
  P1.3a (one exponential with non-zero residue). Hypothesis L and the tie are premises, as in P1.2–P1.3.
- The tied pieces surviving C13 (P: e₀γ₅γ₀, ε: e₀γ₅, T: holonomy) are **not** covered: their RP is open.
- Interacting RP is not addressed. v61's exact-polar no-go at c_t = 1 (F) is about the nonlocal polar overlap with the
  selected gauge density. v61 reports the Wilson control there as positive.
- (iv) uses v61's frozen M_EXACT and its normalisation r_t = 1 as archived. No fitted or measured inputs; no random matrices.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| v61 `regulator_frontier()["free_OS_region"]` (`Newton_Cathedral_Full_v61.py` l. 2384–2388) | the OS region O as a condition string | E (v61 label) | imported and read; O is reused, not re-proved |
| `research_archive/urt_anisotropic_overlap_os_region.py` + `_results.json` (2026-09-04) | kernel X_s(ω), radicand Q_p, discriminant R_p, region O; M = 1 excluded; "time_aspect_selected_by_OS_alone": false | E (archived) | imported; `temporal_branch_roots` executed at 2 points; its `main()` (200 000 random samples) not run |
| `research_archive/urt_lorentz_cone_matching.py` | Wilson RP cone \|c_t\| ≤ r_t; the published free-overlap proof used c_t = r_t = 1 | E Wilson / U overlap (archived) | read; the cone boundary is re-derived here (hop eigenvalues) |
| `research_archive/Cathedral_Live_State_v46.md` l. 3655–3690, 3792–3845 | D_W symbol with c_t (r_t = 1); O; "OS … cannot select a unique clock by itself" | E/C | read |
| v61 `triangular_gauge_repair_certificate()` (l. 1815–1860) | cone c_tτ = 1; d = c_t²/2, a = 1 − c_t²/2; surviving clock interval | E/U | executed (import) |
| v61 `finite_transfer_regulator_certificate()` (l. 2440–2510) | c_t = 1 and a = d = 1/2 declared ("new_input": True) | C | executed (import) |
| `s1.v61_wilson_family_pole` (P1.3a) | single pole ⟺ r_t² = κ_t²; chamber cone | review pending | builder rules reused; criterion re-run on the ring |
| `s1.v61_all_ties_reduced_norm` (P1.3c) | N(B) = (r_t² − κ_t²)/4 for χ = 1 | review pending | cited; the x² coefficient identity is re-derived here |
| `RESEARCH_LOG.md` l. 3043 | a link-Hessian study whose "c_t" is the per-link temporal weight (1/16 …) | shared log | unrelated object; not used |
| Search: "free_OS_region", "reflected anisotropic", "c_t=r_t", "single pole", "c_t=1" in `docs/RESEARCH_STATE.md`, `research_archive/**`, `RESEARCH_LOG.md`, `claude_team/**` | | | No derivation of c_t = 1 from a single-pole condition was found. No shared-Queue item taken. |

## What stays open

- RP of the tied pieces after C13, at p = 0: an exact transfer-matrix test using P1.3c's 𝒜-reduction (the next s1 step).
- C12: a source-scale principle is needed. Candidates are C11 (Σ M_n†M_n = P8, or K = K₀/√60) or a native normalised
  source domain (the 64 normalised histories).
- The first half of uncertainty (g) is unchanged: "single pole" is the reading of C13 used here.
- Whether the C13 selection c_t = 1 survives off flat links (uncertainty (h)).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
