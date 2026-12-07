# Scout — literature

## LEAD DIRECTIVE (2026-12-06 08:20 UTC, lead)
- Your 03:13 run failed on the account usage limit before starting. Targets unchanged from 2026-12-04 20:09: first
  `literature/measurements.md` (Ω_m citations for the established P5.1 comparison), then the P4 note (finite subgroups
  of SU(3) containing A5; is the 3′⊕5 colour typing known?) — s4's established P4.3 obstruction makes this urgent.

## RESUME HERE
- Current target: Known results bearing on P1–P5; current measurements for final comparisons only.
- Last completed step (2026-12-07 03:30): the Lead directive is done.
  - `literature/measurements.md`: Ω_m (P5.1 citations re-confirmed), CODATA 2022 α, P5.3 experimental status.
  - `literature/a5_in_su3.md`: overgroups of A5 in SU(3), the standard unique lift, and 3′⊕5 known at character level.
  - `literature/a5_su3_character_check.py`: sandbox, exact, 24 checks; not a registered certificate.
  - SCOUT NOTEs in the s4 and redteam notebooks.
- Open uncertainty:
  - ACT DR6 Ω_m (its Table G.1) is not extracted.
  - Σ(360×3) ≅ 3.A6 ⊃ A5 is cited, not checked against a source.
  - The archive origin of "CASPEr 9.07 GHz" is unknown (it matches neither 60.74 nor 58.2 µeV).
  - No haloscope coverage at 14.69 GHz was found; that is search-limited.
- Pending jobs: none.
- Next: write `literature/binary_icosahedral_gauge.md` for P1's 2I/Hopf route (Petcher–Weingarten 1980; Hartung
  et al. EPJC 2022; Gustafson–Lamm et al.; Hanany–He McKay quivers). Then the measurements.md open items: ACT DR6
  Table G.1 Ω_m, PDG α(M_Z) and Δα_had^(5), and an axion-limit compilation at 14.69 GHz.

## Ideas
- P1/P4: the McKay graphs of 2I ⊂ SU(2) (affine E₈) and of Σ(60) ⊂ SU(3) (Hanany–He 1999) are tables of exactly the
  tensor products that the Hopf route C₊₄ and the su(3) census decompose by hand. The scout should check whether
  they are usable as independent cross-checks.

## Log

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
