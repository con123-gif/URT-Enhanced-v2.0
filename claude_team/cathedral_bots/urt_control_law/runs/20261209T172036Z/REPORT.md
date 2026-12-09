# A1 — Reciprocal folding exchange selects the bridge orbit conditionally
2026-12-09. Candidate for manager and Exact Certification; no physical gate closure.

## Scope
Rotate to the oldest ready A1 chronology/frame item, following 162109Z. Native six-axis D6→H3 Seidel matrix S satisfies S²=5I. Let B=(I+S)/2, P=(I+S/√5)/2 and Q=I-P. B has reciprocal-magnitude eigenvalues φ and -1/φ. Test an explicit extension, one normalized step F=BT, with T the pushed signed six-cycle of a constant reversible history lift. Demand two-step Euclidean energy conservation for every input, a natural compensation test for reciprocal gain and contraction. Neither the ordering BT nor removal of the common primitive scalar q is yet derived from the native action.

## Exact certificate
B²=(3I+S)/2 and B^(-2)=(3I-S)/2. Orthogonality of F² is equivalent to B T B² Tᵀ B=I, hence T S Tᵀ=-S: T exchanges P and Q. If n counts mismatches of the fifteen upper-triangular signs of S and Tᵀ S T, then ||QTP||_F²=n/5≤3. Saturation is equivalent to two-step isometry. For winners, F²=-T², T⁶=-I, F⁶=I.

Exhaustive exact integer census of 120 six-cycles × 64 signs: 40 winners, all odd-wrap (complemented) and preserving the five-frame total. Recovering all possible dictionary seams and initial signs yields 480 dictionaries, exactly eight proper-A5 classes, identical to the independently generated Q24 orbit of the native bridge representative (0,2,4,6,10,9). This is a conditional alternative criterion for the already archived orbit, not a claim that the orbit itself is new. The odd signed cycles are outside W(D6); if physical lifts must be confined to W(D6), this mechanism is excluded.

All 2^32 reversible lifts are covered for the compressed maximal-exchange criterion: the Walsh-one compression replaces a single wrap entry by m times its original sign, m=mean((-1)^β). Writing f(m)=||Q T(m) P||_F², the squared coefficient of the changing rank-one entry is 1/4. Thus f(m)=(1-m)f(-1)/2+(1+m)f(1)/2-(1-m²)/4<3 for |m|<1. Only constant β can saturate. This does not prove two-step isometry equivalence for general nonlinear lifts in the full 64-space.

## Competing tests and limits
Minimal leakage selects 600 even and 1200 odd signed cycles, none preserving the frame total. Minimal SO(3) projected-axis fitting selects 300 even and 600 odd cycles, also none preserving the frame total (numerical SVD). Many nonwinners pass a weak spectral-radius diagnostic. The odd bridge has zero physical-triplet compression; no meaningful rigid-rotation angle can be assigned to it. All final local assertions passed, including 7,440 interior nonconstant-lift controls.

The actual primitive q has modulus π/e>1. In the tested qBT extension the norm multiplies by 1.335705707 per two steps and 32.24997475 per 24 steps; determinant modulus r⁶ precludes a fixed positive quadratic conserved cost. The 24-step scalar phase modulo 2π is 1.05044975 radians. The normalized winning map is periodic rather than attracting; it does not produce a native phase clock, energy reservoir, reverse amplitude, c, 80/81, 3/20, or electromagnetic coupling. The triplet folding sectors are not the hidden quartets. No fitted or experimental inputs. No independent manager replay or physical identification yet.

## Register / handoff
A1-reciprocal — owner URT Control Law; checker Exact Certification. Dependency J1/B1: derive the stroboscopic operator and physical energy budget (including the primitive scalar) from the common action. Independently replay the 40-winner census and all-beta bound. Closure requires deriving the two-step conservation law before invoking the bridge dictionary, and determining whether the physical phase has six- or 24-step period. Rotate next to A2 native continuum Gram or contact reset law. Preserve older scoped results. RH paused.

## Replay
[REPLAY.b64](REPLAY.b64) contains the complete proof notes, provenance, executed Python script and verbatim stdout.
```sh
base64 -d REPLAY.b64 > replay.zip
sha256sum replay.zip
unzip replay.zip
OPENBLAS_NUM_THREADS=1 python check.py
```
ZIP SHA256: d5011bdc38264d8937a4c09f2417f30cd0ffb421e09aa6911ee5148a3d4c5aa8. NumPy. The exact integer and quadratic-field checks do not depend on the last digits of the floating-point diagnostics. Full source provenance is recorded inside the archive. No original source edits or changes to schedules.
