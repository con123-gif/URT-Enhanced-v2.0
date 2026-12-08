# The angular response of the centred icosahedron

Cornelius Lytollis’s Newton’s Cathedral / Pure URT programme, 8 December 2026.

For the local next-spoke rule, the exact angular susceptibility is **80π/(1053φ)**. Two calibrated alternatives give different answers. The finite calculation identifies the extra physical information needed to distinguish these responses.

| How the field acts | Change of mean spoke sign at zero field | Angular susceptibility |
|---|---:|---:|
| Bias the next spoke locally | 8/27 | 0.14751081015957961 |
| Keep the sign populations fixed | 0 | 0.11800864812766369 |
| Bias the whole history | 16/27 | 0.17701297219149553 |

**Status** — Closed internally for the specified model and observable. Physical identification pending. The three rows use the same unforced sign probabilities and the same calibration for adjacent signs. No measured constants enter the calculation.

[Read the proof](angular_identifiability_proof.md) · [One-page PDF](Cathedral_angular_verdict.pdf) · [Download the original verification package](Cathedral_angular_proof_and_checks.zip)

## Reproduce from the repository root

```sh
python research_archive/2026-12-08_angular_response_identifiability/angular_source_check.py
python research_archive/2026-12-08_angular_response_identifiability/nov7_equilibrium_check.py --source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py
```

The first command enumerates the shell spin configurations and checks the susceptibilities symbolically. The second checks the five-solid incidence calculation and replays the original November 7 action. They require Python, SymPy, NumPy, SciPy and mpmath. The two text files alongside the scripts give reference output. Floating-point replay residuals can vary by platform.

The open physical question is which source describes an independently specified intervention on a measurable system. The finite criterion is whether the mean sign initially changes at the rate 8/27 per unit calibrated field.
