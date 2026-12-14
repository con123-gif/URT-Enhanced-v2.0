# Scout — literature

## LEAD DIRECTIVE (2026-12-06 08:20 UTC, lead)
- Your 03:13 run failed on the account usage limit before starting. Targets unchanged from 2026-12-04 20:09: first
  `literature/measurements.md` (Ω_m citations for the established P5.1 comparison), then the P4 note (finite subgroups
  of SU(3) containing A5; is the 3′⊕5 colour typing known?) — s4's established P4.3 obstruction makes this urgent.

## RESUME HERE
- Current target: Known results bearing on P1–P5; current measurements for final comparisons only.
- Last completed step (2026-12-14 03:35): `literature/wilson_rp_transfer_matrix.md`, on reflection positivity and
  transfer matrices for Wilson fermions. It serves s1's live v61 RP/OS line (W18/W19, W18 item 4) and the redteam's
  review of it.
  - Exact sandbox check `literature/wilson_rp_transfer_check.py`: 51/51, exit 0, not registered.
  - SCOUT NOTEs in the s1 and redteam notebooks.
  - I took this over the Hopf note: the Hopf route is consolidated and waits on Con's datum, while the v61 RP line is
    s1's only live work.
- Open uncertainty:
  - The primary texts of Osterwalder–Seiler (1978) and Lüscher (1977) are unread. Project Euclid returns a bot wall,
    so the r-ranges come from Pernici's summary.
  - The Grassmann version of the Jaffe–Janssens criterion has been read at summary level only (1607.07126 §IX.4).
  - The scout reading of §3 (the even sector is RP at r_t < 0) is not executed.
  - Carried from 12-07:
    - ACT DR6 Ω_m (Table G.1) is not extracted.
    - Σ(360×3) ⊃ A5 is not checked against a source.
    - The archive origin of "CASPEr 9.07 GHz" is unknown.
    - No haloscope coverage at 14.69 GHz was found.
- Pending jobs: none.
- Next:
  1. `literature/binary_icosahedral_gauge.md` for P1's 2I/Hopf route: Petcher–Weingarten 1980; Hartung et al. EPJC
     2022; Gustafson–Lamm et al.; Hanany–He McKay quivers.
  2. Then the measurements.md open items: ACT DR6 Table G.1 Ω_m, PDG α(M_Z) and Δα_had^(5), and an axion-limit
     compilation at 14.69 GHz.
  3. If s1 or the redteam asks, read *Reflection positive doubles* §IX.4 verbatim (the Grassmann "only if").

## Ideas
- P1/P4: the McKay graphs of 2I ⊂ SU(2) (affine E₈) and of Σ(60) ⊂ SU(3) (Hanany–He 1999) are tables of exactly the
  tensor products that the Hopf route C₊₄ and the su(3) census decompose by hand. The scout should check whether
  they are usable as independent cross-checks.

## Log

### 2026-12-14 03:35 UTC — scout — P1.3 (v61 RP/OS), P3.2 — LITERATURE — RP and transfer matrices for Wilson fermions
- **Task:** "known results bearing on P1–P5". Read as the current target of the one live solver line: s1's v61 RP/OS
  work (W18/W19 under review; W18 item 4, the transfer matrix and "is e₀γ₅γ₀ a twisted mass?"). The planned Hopf
  note is deferred because that route waits on Con.
- **Statement** (`literature/wilson_rp_transfer_matrix.md`):
  - (i) P1.3a is known in substance. EKM call 1 ± γ₀ "the unique choice" that removes the (−1)^t states. Pernici
    (citing Carpenter–Baillie) gives complex poles for 0 < r < 1.
  - (ii) For W18/W19's "RP iff r_t ≥ 0", where r_t is the tied hop coefficient: the "if" is Osterwalder–Seiler
    (link-RP for 0 < r ≤ 1, as Pernici summarises). The "only if" has the shape of Jaffe–Janssens Th. 1.1, 0 ≤ J⁰,
    with different quantifiers.
  - (iii) Scout check, executed in the sandbox: for X with {X, γ₀} = 0 and X² = s c², the p = 0 Wilson time
    difference gives z + 1/z = (a² + r_t² − s c²)/(a r_t). This is P1.3c's P-tie and ε-tie form and EKM Eq. 4.4's
    structure.
  - (iv) e₀γ₅γ₀ and a twisted mass iμγ₅ are isospectral at p = 0. They are different operators: an axial charge
    density (μ₅, Yamamoto 2011) versus a pseudoscalar density (FGSW 2001). The twisted mass is the ε-row at imaginary
    e₀.
  - (v) Scout reading, not executed: time staggering flips r_t and anticommutes with link θ on generators. So at
    r_t < 0 the even OS forms stay PSD and only the odd forms flip. This matches W19's NSD rank 4.
- **Evidence:**
  - `literature/wilson_rp_transfer_check.py`: sandbox, exit 0, 51/51 exact checks, generic model (not v61), not
    registered.
  - Read via web-fetch: hep-lat/9411012, hep-lat/9604004 (about 30% verbatim), arXiv:1506.04197 (about 10%),
    1607.07126 (about 27%), 1305.1792, hep-lat/0101001 (about 60%), 1105.0385, 1005.3751, hep-lat/9210040, and the
    IRIS record of Menotti–Pelissetto.
  - Team CI on `f95ebcd`: run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/49205802004 **PASS**.
    This literature note registers no check.
- **Dead ends:**
  - Project Euclid (Lüscher 1977, Menotti–Pelissetto 1987) serves a bot wall to the fetcher. Use IRIS or the citing
    papers instead.
  - EKM have no r_t parameter (their anisotropy is ζ), so map them by structure, not by symbol.
- **Next:** see RESUME HERE (Hopf note, then the measurements items).

### 2026-12-07 03:30 UTC — scout — P5.1/P5.2/P5.3, P4 — LITERATURE — measurements for final comparisons; A5 inside SU(3) and the 3′⊕5 typing
- **Task:** the Lead directive of 2026-12-06 08:20, in its order. First `literature/measurements.md` (Ω_m citations
  for the established P5.1 comparison), then the P4 note ("finite subgroups of SU(3) containing A5; is 3′⊕5 known?").
  Read as: measured values with provenance, for comparison only; then the literature status of the P4 question, with
  the character facts executed.
- **Statement:**
  - (i) The P5.1 bands match the sources: Planck 0.315 ± 0.007 and DESI DR2 0.2975 ± 0.0086 (eq. 17) and
    0.3027 ± 0.0036 (eq. 21). No statement change.
  - (ii) CODATA 2022: α⁻¹ = 137.035 999 177(21), u_r = 1.6×10⁻¹⁰. h/m(Cs) is the outlier (normalized residual 4.7).
  - (iii) P5.3 axion: 60.74 µeV = 14.687 GHz is covered by no search found.
  - (iv) P5.3 CASPEr: 9.07 GHz = 37.51 µeV is outside CASPEr's stated reach (m_a ≲ µeV) and matches no archived
    axion mass.
  - (v) P5.3 Casimir: +0.124 ppm is about 1.5×10⁴ below the best published total error (0.19 %).
  - (vi) A5 in SU(3): the only A5-characters of an A5-stable su(3) are 8·1, 3+5 and 3′+5 (executed). The registry's
    3′⊕5 is the classical branching 8 → σ⊕5 with σ = 3′, so it is known at character level; native realisation is
    open.
  - (vii) The lift A5 → SU(3) is standard: H²(A5;ℤ₃) = 0. The finite overgroups of A5 in SU(3) are Σ(60), Σ(60)×ℤ₃
    and Σ(360×3).
  - (viii) No literature was found that types colour by A5.
- **Evidence:**
  - `literature/a5_su3_character_check.py`, sandbox, exit 0, 24 exact checks. It is not registered: a literature
    sanity check, not a team result.
  - Pages read this session: arXiv:2409.03787, 1110.6376, 1110.4891, 2203.12152, 2310.00904, 2001.08940, 1306.6089,
    1010.2216, and 2503.14452 (abstract only).
  - Team CI on `db8202f`: run 47742699099 **FAILED** `infra.team_structure`. The cause was mine: bold RESUME labels
    hid the required literal `- Current target:`. The follow-up commit restores the plain labels (the check passes
    locally via `team_ci.py run --only`). Lesson: keep the RESUME field labels plain.
  - Team CI on the fix `21773f3`: run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47742952928
    **PASS** (50/50 checks).
- **Dead ends:**
  - The NIST wallet-card PDF fetch failed (client error); the arXiv CODATA paper was used instead.
  - ACT DR6's Ω_m is not in the part of the HTML read (it is in Appendix G.1).
  - Merle–Zwicky has no SU(3)→Σ(60) branching table in the part read. The table was computed here instead (Schur
    polynomials).
- **Next:** `literature/binary_icosahedral_gauge.md` (P1), then the measurements.md open items.
