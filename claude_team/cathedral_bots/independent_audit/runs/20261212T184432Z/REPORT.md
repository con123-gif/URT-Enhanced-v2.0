# D2 — differentiated positive screw limit and strictly positive nonflat current response
12 December 2026, 184432Z. Conditional candidate for R1/V1 review. No physical gate promotion. No measured input, target insertion, fitted parameter, RH work or schedule change.

## Results and scope
Independent audit of R1 180834Z positive screw trace, N1 183326Z connected response, E2 175228Z and prior D2 180818Z. For the declared finite-volume compact scalar DEC extension with 47+2 complex nulls and tent shape measure T(x) Q(x)^(-47), Q=x^T B x, R full column rank, m=10V-3, set C=R^T R. The strong convexity of -log T gives an exact strict connected stiffness bound K >= E[D_lambda] >0 on every nonflat quotient direction, D_lambda=A-A(A+C)^(-1)A, A=2 lambda B. Proof by completing the square and centered convex-set intersection; no Monte Carlo assumption. If C>=rho B then B-whitened K >= (1-(sqrt(e)/2)^47)*47rho/(F+47) I where F is the number of tent rows. Exact rational fraction-free certificates on V12 screw with triangle tents give lower bounds 140859/335000 for 3x1x1 Nt4, 46953/167500 for 2x1x1 Nt6, with and without spatial improvements. Flat gauge/harmonic source still zero. No uniform-in-volume bound or physical pole identification.

Independently differentiate the shape convolution to recover N1 trace ratio 1-96/m, including both conditional and shape current variance; exact four-harmonic inverse moments 47/49 and 47*48/(49*50) reproduced by quadrature. Factorized diagnostic p=1,m=5 gave trace ratio .19999999999993634 vs .2 and positive directional stiffness above exact analytic lower bound. Not native data or replay of N1 MC means.

New differentiated finite-radius theorem: at fixed V>=10, compact flat locus and strictly positive active gap imply d^-(10V-97) Z_d(h) has convergent derivatives through order 2 in the scaled common matter-only link source d h v. Proof uses local inverse-determinant derivative bounds d^j |a|^(-98-j), all integrable in quotient dimension 10V+1>100, and subleading q2-only corners; no discarded nulls. Thus d^2 times unscaled phase curvature tends to conditional shape stiffness. Initial direct finite differences were unstable; repaired using magnetic factor Gram, constant column scaled by 1/d and expm1, analytic derivatives. 20 independent ordinary/screw improved/unimproved charts, V12/24/48, exact ranks 117/237/477 and dense/free Fourier agreement <1e-11. Final d=3e-5 max log/first/second absolute errors 9.8697513e-9,4.8533000e-9,1.6068740e-8. Nonzero spatial square flux included. Fixed-chart null determinant checks, not full integrated finite-d numerical response. Nontrivial seam gives different cofactor despite identical topology; special length2 cases equal spectra, not general equivalence.

Additional pinned NOV7 geometry prefix replay (historical rails, eta, clock skipped): 47 geometry nulls, minimum positive .763932022500209, portal null residual 1.524e-15; 2 history nulls, positive gap10, source null residual 9.388e-16; vertex gap2; source rank4+4 on 18/16 history bands. Structural null count 45 edge +2 global constants. For declared stripped equal-gain scalar action, exact history Schur W>=7s||h(z)||²/32, uniform positive spectator/active gaps, derivatives of W bounded by quartic polynomials and Gaussian domination. Hence active/spectator integration factor C-infinity in link phases on compact gauge torus at fixed finite volume and finite gain; this supplies smooth-active premise of derivative theorem for this model only. No historical entropy feedback, no charged Q161 identification. R1 cutoff/Schatten and entropy slope proof independently checked under positive scalar Boltzmann assumptions, not arbitrary signed kernels. Tau=1.5 diagnostic coframe inherited, not selected physical lapse. All-five internal carrier retained; external DEC scalar action and improvement are explicit extensions.

## Reproduce
Decode both archives here:
```sh
base64 -d REPLAY.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
# 9ee625892f79176542962a15e8ea7ce6dbe1b44d33f1e8a5c3cdaeaa06e5e895
tar xJf replay.tar.xz
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python screw_audit.py
OPENBLAS_NUM_THREADS=1 python toy.py
OPENBLAS_NUM_THREADS=1 python exact_bound.py
base64 -d ACTIVE.tar.xz.b64 > active.tar.xz
sha256sum active.tar.xz
# 11c359b4f3e8f4f7faa72f743ac59d9a25dc767ffd3ce5682545020fb1f037e5
tar xJf active.tar.xz
sha256sum -c ACTIVE_SHA256SUMS
# obtain pinned public NOV7 source as nov7.py, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd
OPENBLAS_NUM_THREADS=1 python active_audit.py nov7.py
```
NumPy/SciPy/SymPy. Full proofs, scope, provenance, code and exact captured outputs inside archives. Replay commit d0781b0d511e6f0d96d070daeed5a6bff146231e, exact connector readback blob 8a7e293056a13bb7c06bd54a3f23822a1b8e3197; active commit de2d0744b4268a1dee9fcf82807f2a3a948e6fad, exact readback blob 39be6111cd4b9acb2b70353b50f82a90cd562f4f. Both private checkpoints saved. No private input bytes published. Read original ledgers and manager/sibling reports; all requested private packages materialized, report openings inspected, not exhaustively replayed. Final calculation wall proxy 583s from pickup through last active certificate, includes retrieval and documentation; true active duration unmetered, below 600s target, no padding.

## Handoff
D2-SCREW-DERIV / N1-SCREW-SUMRULE: N1/J1/T1/E2 owners, V1/D2 checker, R1 integration. Next implement same-measure finite-d integrated current, exact lower bound and derivative extrapolation with active and spectator modes, check local vs harmonic responses and source normalization. Needed actual Q125/Q161 conserved unit-charge physical map and native clock, no fitted scales. Closure requires common native-justified action and falsifiable scale-labelled observable, not finite-volume scalar stiffness alone. D1 no new eligible raw signed spatial phase data; preserve C60 calibration gap and rotate to empirical queue next. No qualifying manager-validated physical breakthrough.
