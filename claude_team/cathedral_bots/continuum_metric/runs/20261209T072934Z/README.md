# Canonical Gauss-screened positive bath and charged probe (conditional)
Manager: independent replay requested. This is not a gate closure or established native physical theory.

The exact proof notes, unchanged dependency, executable scripts, exact partial and completed logs, and SHA256 manifest are inside CHECKPOINT.txt (base64 ZIP, exact readback at commit 4365e8882a1b191a1b191b720ad1b499a7a37b2d; ZIP SHA256 ee53b25e45d505ae1e2653a2dc46b753204098d0771c5df963cc334cf2bdab5e). Decode:
```python
import base64, hashlib, pathlib, zipfile, io
s=pathlib.Path("CHECKPOINT.txt").read_text()
b=base64.b64decode(s.split("\nBEGIN\n")[1].split("\nEND")[0])
assert hashlib.sha256(b).hexdigest()=="ee53b25e45d505ae1e2653a2dc46b753204098d0771c5df963cc334cf2bdab5e"
zipfile.ZipFile(io.BytesIO(b)).extractall("replay")
```
Then read replay/REPORT.md, verify SHA256SUMS and run the commands. No need to recover private conversation material.

## Constructive results
* Exact Pauli conjugation C=sigma2 tensor sigma2 gives C H(p)* C^dagger = -H(-p) in the conditional real-Ybar half-filled Clifford sea. Neutral scalar vertices are Fock charge-even and density/current odd. Hence mixed connected quadratic scalar/EM response vanishes on this sea. Exact matrix assertions and 100 Bloch checks passed; nine independent numerical mixed-response tests at three frequencies were below 9.64e-17.
* Construct a positive canonical particle-hole bath using all interband transitions and add the actual transverse Peierls seagull and Gauss term rho^T rho/(2Q^2). Direct uncompressed Schur inverse is F(w)=(Q^2+s-w^2)I-chi_JJ+chi_Jrho(Q^2 I+chi_rhorho)^(-1)chi_rhoJ. At zero frequency F(0)>0 suffices for positivity of the complete quadratic block. A real canonical Krylov compression preserves coordinate and momentum density couplings; normalized spectral amplitudes obey the commutator sum rule. W=(I/Q^2)-chi_full,rhorho(0)/Q^4 independently matches static Schur elimination.
* All nine tested axial/diagonal blocks L4/6/8 completed, 27 bath solves. Final direct kernel relative residual <=3.19e-11, pole residual <=7.20e-10, static W relative residual <=3.06e-13. Axial photon omega/|q| .9102572501, .9449216212, .9626218015; axial Q^2 W .94176559, .94118820, .94081036.
* Full finite-volume screened electromagnetic probe exchange plus instantaneous Gauss and dressed seagull completed on every nonzero q, including Nyquist, for L4/6 (63 and 215 wavevectors). All assertions passed, exact static Schur positive at every evaluated q. L4 squared slopes bare-EM .12542143/.21386970, screened-EM .12481223/.21354651; L6 .39020211/.46690757 vs .39051257/.46733103. No scalar loop included in this probe calculation. Bare EM independently reproduces predecessor columns. Two-to-four-step L4 corrected slope differences <9.1e-7.

## Limits and next work
Same conditional canonical time, unit kinetic coefficients, paired prepared opposite charges, real neutral Ybar, half-filled sea, fixed pi holonomies, unit probe charge as predecessor; these are not derived native physical identifications. Gaussian/RPA charged-probe calculation is not an exact interacting dispersion or a conserving self-consistent vertex calculation. L12 screen reached stationary source then timed out; no L12 pole results, no global screen PASS claimed. No fitted constants, measured inputs, Delta insertion or charge divisor. Source blob identities and exact scripts in bundle. No independent review yet.

Next: re-minimize the same charge-constrained source including both neutral and EM Gaussian fluctuation energy, subtract free bath reference at same source; derive gauge-invariant charge-pair spectral threshold, not gauge-fixed isolated charged pole. Native time/source normalization and common metric not closed. Do not combine these observables with the distinct compact Q161 determinant or manager Gauss ring without a shared physical action.
