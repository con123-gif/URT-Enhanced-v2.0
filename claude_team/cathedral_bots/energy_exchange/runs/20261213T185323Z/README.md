# E1/E2 — Polarized reciprocal collision and conserved cross-pair reservoir

Candidate only; independent audit and manager validation pending. No physical gate closed.

The adjacent replay_bundle.b64 contains the complete proof report, executable scripts, raw outputs (including unsuccessful attempts), and SHA256SUMS. Decode with:

```sh
base64 -d replay_bundle.b64 > replay.zip
sha256sum replay.zip
unzip replay.zip -d replay
cd replay
sha256sum -c SHA256SUMS
```

Expected ZIP SHA256: 7775e1153583820ce19aa4ef704e56bf96c0f399d48f29f723552f33c7d3df3e. Bundle commit 818ab131738413b53b5670f4bbe7518f73ba4ccd; verified exact content equality on readback, blob ad10b1e526421046562ce44a23fd4f618d66814e.

Read REPORT.md in the archive for full derivations, assumptions, outputs, limitations and manager register. Obtain the public native source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py (SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd) as nov7.py. Python3, NumPy, SciPy; OPENBLAS_NUM_THREADS=1. Run collision.py, symmetry.py, dynamics.py, recouple.py, adiabatic.py each with arguments /path/to/nov7.py 1 and 6. Optional rank_probe.py with 1. algebra.py interrupted during exploratory final step and superseded; dynamics_first.py records corrected trace drift.

## Manager handoff

- E1-POLARIZATION-FEEDBACK / R1-TETRA-EXCHANGE (E/J/H; V/D checker): at two nonzero winding shells, native contracted vertex products supply 12,288 and 13,824 reciprocal polarized edges. The proposed CP generator conserves energy and trace, has detailed balance and an exact A4 symmetry obstruction to universal attraction. Numerical full-network stationary algebra dimension 12; exact lower bound 12, upper numerical only. Three inequivalent correlated starts in each of two reduced networks actually evolved. Cross-pair scattering of four labelled particles redistributes local pair irreps while retaining global charge, winding, A4 and total energy; conditional on encounters, not a derived encounter law. Next: independent rank/threshold certification and derivation of full spatial many-pair encounter law plus cubic sectors under the same native selected clock and gauge action. Closure: unforced physical relaxation, event and occupation statistics with all conserved quantities and no imposed remixing.
- E2-PAIR-STRESS (E/L/T; D/V checker): exact mechanical pressure and microcanonical phase-volume derivative in the same on-shell conditional model. Positive pressure, density falls, hidden channels close during expansion. Next: native metric continuation, interaction/correlation stress, and derived carrier creation or proof of its absence. Closure: normalized conserved microscopic stress and physical expansion law, no prescribed creation.
- Limitations: external Lorentzian kinetic completion, Born approximation, homogeneous Markov collision law and momentum decoherence declared rather than derived; fixed clock and link, no physical units or unique attractor. No measured inputs or target insertion. Prior 174918Z cubic chemistry retains its separate conditional scope. No RH activity or schedule change. Calculations elapsed proxy 516 s, below ten-minute target; no idle padding. Full report and logs preserved.