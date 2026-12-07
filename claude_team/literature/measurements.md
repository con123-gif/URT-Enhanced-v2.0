# Measurements for final comparisons only

Scout, 2026-12-07 (first scout run). **These numbers are for final comparison sections only.** They are never inputs to
a derivation, a certificate's exact part, a selection step or a fit (README §5). Their only use is in a result's
"Final comparison" section, after its exact parts are fixed.

**Provenance flags.**
- **[V]**: read on the source page this session (2026-12-07), quoted verbatim.
- **[T]**: confirmed verbatim by an earlier team session, at the path given.
- **[S]**: arithmetic executed in the sandbox this session, using only the SI-2019 *defined* constants h and e.
- **[C]**: cited, not re-checked this run. Check it before relying on it.
- **[search]**: seen only as a title or URL in this session's search results, not read.

## 1. Ω_m and Ω_Λ (P5.1 final comparison; established result `redteam.omega_m_look_elsewhere`)

| Source | Ω_m | Scope | Flag |
|---|---|---|---|
| Planck 2018 VI, arXiv:1807.06209 (A&A 641, A6 (2020)), abstract | 0.315 ± 0.007 | Planck CMB (TT,TE,EE+lowE+lensing), flat ΛCDM | [T] P5.1 `RESULT.md` §Final comparison and `certificate.py` `BANDS` |
| Planck 2018 VI, Table 2 | 0.3153 ± 0.0073 (Ω_Λ = 0.6847 ± 0.0073); with BAO: 0.3111 ± 0.0056 (Ω_Λ = 0.6889 ± 0.0056) | same, with/without BAO | [C] |
| DESI DR2 Results II, arXiv:2503.14738, Eq. (17) | 0.2975 ± 0.0086 | DESI DR2 BAO alone, flat ΛCDM | [T] P5.1 (confirmed verbatim in that session) |
| DESI DR2 Results II, arXiv:2503.14738, Eq. (21) | 0.3027 ± 0.0036 | DESI DR2 BAO + CMB, flat ΛCDM | [T] P5.1 |
| DESI DR2 Results II | BAO and CMB differ by 2.3σ in ΛCDM, so a combined band depends on the model | — | [T] P5.1 |
| ACT DR6, Louis et al., arXiv:2503.14452v2, abstract (P-ACT-LB) | Ω_m **not extracted this run**. The abstract gives Ω_b h² = 0.0226 ± 0.0001, Ω_c h² = 0.118 ± 0.001, H₀ = 68.22 ± 0.36 km/s/Mpc, n_s = 0.974 ± 0.003, σ₈ = 0.813 ± 0.005; adding DESI DR2 gives H₀ = 68.43 ± 0.27 | P-ACT-LB = Planck + ACT + lensing + BAO | [V] abstract; Ω_m sits in Appendix G.1 (not read) |

Notes.
- **The P5.1 citations check out.** The established P5.1 comparison uses exactly the Planck abstract value and the
  two DESI DR2 equations above. Nothing in this run contradicts them, and no statement change is needed.
- **Don't derive Ω_m from ACT's Ω_b h², Ω_c h² and H₀.** That needs the neutrino-density convention. Quote the
  paper's own Ω_m from its Table G.1 instead (next scout run).
- **Newer data.** On 2026-12-07 a search for DESI DR3 BAO cosmology found no DR3 paper. A search miss is not proof of
  absence. It did surface arXiv:2606.18374, "Consistency of DES and DESI distances and the Standard Cosmological
  Model" [search], not read.

Values to compare (from the archive, not re-derived here): 4/13 = 0.307692…, 9/13 = 0.692307… (bare), 332/1053 and
6/19 (archived corrections). P5.1 already gives the σ-distances. Its conclusion stands: the match is not evidence,
and the γ-dressing moves the value away from DESI DR2+CMB.

## 2. Fine-structure constant (P5.2; precision-scope note in `docs/RESEARCH_STATE.md` §6)

| Quantity | Value | Source | Flag |
|---|---|---|---|
| α | 7.297 352 5643(11) × 10⁻³ | CODATA 2022, arXiv:2409.03787v1, Tables XXXII–XXXIII | [V] |
| α⁻¹ | 137.035 999 177(21) | same; also Sec. XVI.A | [V] |
| relative standard uncertainty | 1.6 × 10⁻¹⁰ (Sec. XVI.A: 1.558 × 10⁻¹⁰) | same | [V] |
| Journal | Rev. Mod. Phys. 97, 025002 (2025) | APS full-text URL in this run's search results | [search] |

What sets the 2022 α [V, Sec. XVI.A, XV.A and XVI.C.1]:
- The key inputs are h/m(¹³³Cs), h/m(⁸⁷Rb) and a_e(exp).
- The six α-determining items D1–D6 carry an expansion factor of 2.5. Their weighted mean is α⁻¹ = 137.035 999 178(21).
- The ¹³³Cs recoil value is the outlier: its normalized residual is 4.7 before expansion. The a_e and ⁸⁷Rb values
  agree better with each other.
- Consequence for P5.2: any claim of agreement with α beyond about 10⁻⁹ relative is below the spread between
  measurement methods.

Scale: α above is the Thomson-limit (q² → 0) value. It includes hadronic vacuum polarisation, so a geometric α must
state the scale it refers to (RESEARCH_STATE §6). α(M_Z) and Δα_had^(5) (PDG) were **not fetched this run**; that is
the next scout item for P5.2.

## 3. Status of the three pre-registered predictions (P5.3, owner redteam; comparison only)

**Where the numbers live in the archive (grep, this run; context read only where stated).**
- `newtons_cathedral/dark.py` lines 6, 9, 22, 25 (read): m_a = δ★/|R_mass| · 10³ µeV ≈ 60.8 µeV. The "microwave
  line" is ω = (m_a c²/h) · δ★ ≈ 2.17 GHz. The Casimir term is ΔF/F = (a₀/d)² · 4/9 ≈ +0.124 ppm at d = 100 nm.
- `research_archive/URT_Nature_Checkpoint_2026-08-25/urt_full_claim_ledger.json` has two status lines:
  - line 213: the 60.7 µeV axion and the +0.124 ppm Casimir term are **UNSUPPORTED**, "without derivation or
    out-of-sample tests in the corpus".
  - line 285: "axion about 58.2 micro-eV with a 9.07 GHz line" is **CONTRADICTED**.
- `archive/repository_snapshots/Newtons-cathedral-/README_snapshot.md:355` is the Casimir row.

**Unit conversions [S].** These use ν = m_a c²/h with h/e = 4.135 667 696 923 859 × 10⁻¹⁵ eV s, which is exact in SI-2019.
- 60.74 µeV ↔ **14.686 867 GHz**
- 58.2 µeV ↔ 14.072 697 GHz
- 9.07 GHz ↔ **37.5105 µeV**
- So 9.07 GHz is not m_a c²/h for either archived axion mass. Nor is it the 2.17 GHz "microwave line" of the current
  `dark.py`.
- **Flag for P5.3:** the programme's label "CASPEr 9.07 GHz" has no consistent derivation trail in what was read.
  Pin which number was pre-registered, and when, before comparing.

**Axion at 60.74 µeV (14.687 GHz), haloscopes.**

| Experiment | Mass window | Coupling limit (95 %) | Covers 60.74 µeV? | Flag |
|---|---|---|---|---|
| ORGAN Phase 1a, Quiskamp et al., arXiv:2203.12152 (Sci. Adv. 8, eabq3765 (2022), as cited in arXiv:2310.00904 ref. [26]) | 63.2–67.1 µeV (15.28–16.23 GHz) | g_aγγ ≥ 3 × 10⁻¹² GeV⁻¹ excluded; the abstract claims ALP-cogenesis exclusion, **not** the KSVZ/DFSZ band | **No** (window starts 2.46 µeV above) | [V] |
| ORGAN, arXiv:2310.00904 | 107.42–111.93 µeV | g_aγγ ≥ 4 × 10⁻¹² GeV⁻¹ | No | [V] |
| QUAX ferromagnetic haloscope, Crescini et al., arXiv:2001.08940 (PRL 124, 171801 [search]) | 42.4–43.1 µeV | g_aee ≤ 1.7 × 10⁻¹¹ (axion–electron, not axion–photon) | No | [V] |

This run's searches found no haloscope result covering 60.74 µeV. **That is not a statement that none exists.** Next
step: read a maintained limits compilation (e.g. the AxionLimits project, or the PDG axion review) at 14.69 GHz.

**CASPEr.**
- Budker et al., arXiv:1306.6089 (the CASPEr proposal; Phys. Rev. X 4, 021030 (2014) [search]) states
  "sensitivity to QCD axion masses m_a ≲ 10⁻⁹ eV" and "could ultimately cover the entire range of masses
  m_a ≲ µeV" [V].
- 9.07 GHz (37.51 µeV) is about 37.5 times above that ultimate reach [S]. So CASPEr as proposed cannot test a
  9.07 GHz signal.
- Status: **outside the experiment's stated range**. This is a fact about the label, not about the Cathedral.

**Casimir +0.124 ppm at 100 nm.**
- Klimchitskaya and Mostepanenko, arXiv:1010.2216, "What is credible and what is incredible in the measurements of
  the Casimir force" [V]:
  - The most precise Casimir-pressure experiment reaches 0.19 % total relative error at 162 nm (random error 0.04 %).
  - The best sphere–plate AFM experiment reaches 1.5 % at 63 nm.
  - "there are no experiments claiming a 1% accuracy" at the level of theory agreement.
- So 0.124 ppm is about 1.5 × 10⁴ below the best total error and about 3.2 × 10³ below the best random error [S].
- Dhital and Mohideen, "A Brief Review of Some Recent Precision Casimir Force Measurements", Physics 6, 891 (2024),
  doi:10.3390/physics6020055 [V title and authors] gives no headline precision figure in the part read.
- Status: **untestable at current published precision** by about four orders of magnitude. The prediction is
  neither confirmed nor refuted.

## Prior-work ledger

| Path | Scope | Status | Executed |
|---|---|---|---|
| `claude_team/results/2026-12-04_redteam_omega_m_look_elsewhere/RESULT.md` §Final comparison | Planck 2018 and DESI DR2 Ω_m bands, σ-distances | established (STATE.md) | yes (certificate, CI) |
| `docs/PLATONIC_TRANSFER_OBSERVABLE_GATE_2026-10-14.md:48` | 6/19 vs Planck, "NOT postdiction-as-verification" | historical comparison | no |
| `newton-scale/EXTERNAL_DATA_INTAKE_2026-10-14.md`, `newton-scale/INDEPENDENT_PLANCK_EMPIRICAL_TEST_2026-10-14.md` | earlier external-data intake (grep hits for Planck/DESI) | not read this run | — |
| `research_archive/URT_Nature_Checkpoint_2026-08-25/urt_full_claim_ledger.json:213, :285` | prediction statuses UNSUPPORTED / CONTRADICTED | archive audit | — |
| `newtons_cathedral/dark.py:1–25` | closed forms of m_a, the microwave line and Casimir ΔF/F | read | not run |

## Open (next scout runs)

1. ACT DR6 Ω_m from its Table G.1, and SPT-3G D1.
2. PDG α(M_Z) and Δα_had^(5) for P5.2.
3. An axion-limit compilation at 14.69 GHz.
4. The archive's pre-registration record for "CASPEr 9.07 GHz".
