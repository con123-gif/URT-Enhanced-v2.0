# C1 — Native compact integer-flux vacuum and transverse response
2026-12-09T181854Z. Candidate for Research Manager / Exact Certification. No physical gate closure, no RH work. Full 888 native Q161 masses, compact period P=6pi and diagnostic kappa=1/256 inherited from prior lane; no bare term, fitting, target or charge divisor. Factorized determinant only; not the NOV7 interacting clock action.

## Derivation
On primitive periodic edges define f_j(x)=P n x_i/(L_i L_j), f_i(x)=-P n x_j/L_j on x_i=L_i-1 and zero otherwise, and other f=0. Lift to all native oblique edges by signed coordinate paths; compare opposite orders. Primitive ij plaquette equals P n/(L_i L_j) mod P; other primitive plaquettes vanish. For |n|=1 and L_i L_j>=4 the sum of principal plaquettes over each periodic ij plane divided by P is integer n. This follows also by telescoping the unwrapped cochain. Path extension is gauge-covariant by telescoping, but opposite orders need not be equivalent (triangle holonomy). Principal flux can change across branch cuts. Translation A -> wrap(A+/-f) preserves Haar, with paired inverse; symmetric proposal and min(1,exp(S(A)-S(A+f))) obey detailed balance. No assumption of sector mixing.

## Executed full-action search
Shape 6x2x2x2, all 528 links, quotient dimension 481. Two previous full chain endpoints after adaptive toron updates; both zero principal flux. 48 actual flux insertions (six planes, two path orders, two signs, two endpoints), all flux and inverse-shift checks passed. Action increases 196288.80962723494 to 287908.23732464947. Direct proposals have negligible acceptance. Lowest action insertion of each spatial/spatiotemporal type selected by action alone. Relax all quotient directions with fixed toron Hessian numerical preconditioner, without flux constraint. Spatiotemporal (0,3) retains integer +1 on every perpendicular slice: initial relative action 196531.8134005256, final 35494.314684378915, gradient norm .0007723565976357372. Spatial (1,3) decreases from 288120.64493296575 to 130754.90767828282, gradient 1087.6461643938962 after 100 iterations, mixed flux 0..1, NOT stationary. Positive 24-dimensional probes for both do not establish full stability.

Full 481x481 Hessian at relaxed spatiotemporal candidate, central difference of analytic spectral gradient, h=2e-5. Two actual runs gave minimum eigenvalues .015239222839987491 and .015239368394132605, max 14586.97286324516 and 14586.97286394916, zero negative modes. Ward residual G^T H Q <=1.970e-10 and asymmetry <=7.920e-9. Both runs timed out after Hessian calculation; second saved matrix, continuation with same two-thread basis finished. Initial 16-direction half-step refinement failed strict 1e-5 normalized residual; softest mode residual 2.628585735980986e-5. Retain initial failure; weaker diagnostic tolerance 1e-4 passed, NOT rigorous operator error bound. Newton correction norm 1.4017445509735785e-5 yields gradient norm 7.177166455416179e-10 and action 35494.31468437798 (unchanged within numerical action precision). Hessian measured before tiny Newton correction, not reevaluated afterward.

Charge-one Wilson loop Fourier observable O=sum_x phase_x exp(i C_x A)/sqrt(V) has linearized gradient J=i sum_x phase_x exp(i C_x A) C_x /sqrt(V), JG=0. Local Gaussian covariance JQ Hq^-1 Q^T J*. Temporal-axis (0,3) loop variance .00295940104082028 vs flat .00014564595500514557; spatial-axis mixed response .058052022025443566 vs flat .026332832611468415. Complete 12 diagonals and controls in replay log. Formal local Gaussian log weight ratio flux/toron -35455.12744418859. This is not a bound on omitted-region weight or the ensemble response; no massless photon pole or alpha established. Numerical stationarity and stability only, no interval spectral proof, global minimum, independent manager review or laboratory validation.

## Reproduction and provenance
Read lane report 172245Z blob fd565a995ac65792057ac677de8aecb54f27d530, and 161629Z replay commit 78490087fa8e20fb7c49cd783f596ff89e9731af. Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd opening, PROGRAMME, registry f777a4c9a7efccf274a2d9a72175c7632774f8fd opening, manager allocation 133500Z and private 161309Z handoff; latest 181751Z neutral certificate, S1 180912Z and B2 161812Z reports. Prior lane checkpoints and Dec8 hidden/native charge and Dec9 excitation replay README reviewed. Other named archives and excitation PDF not independently reread in full this run (prior lane report records previous retrieval). No private source material published. The S1 NOV7 and Q161 measures remain distinct.

Restore prior 161629Z replay and regenerate native.npz, HMC endpoints, then collective/adaptive endpoints from 172245Z report. Decode base64 between BEGIN_REPLAY and END_REPLAY into new_replay.tgz: expected 5982 bytes, SHA256 e91f8be065f5ecbabf83cbdf41dc193f88cf78bfb4747d2b145e83635b9059ad. Extract into that replay directory. Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u flux.py 6 2 2 2 all .00390625. Then OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 python -u stability.py 6 2 2 2 all .00390625 with sufficient time (full Hessian takes minutes). Partial Hessian saved before refinement. If stricter diagnostic fails as observed, run same-thread finish.py with same arguments; reports weaker tolerance. BLAS conventions may change last digits; resume requires identical basis and threads. Better next revision store Q explicitly. All exact raw stdout and source hashes are inside replay; private checkpoint includes actual endpoints and Hessian.

## Manager register C1-FLUX
Owner Gauge Pole, checker Exact Certification. Inputs native Q161 888 masses, same compact measure, stable toron and flux endpoint, B1 normalized current and J1 common clock/action. Next analytic spectral divided-difference Hessian with norm/interval error at relaxed flux saddle; then annealed bridge paths with relaxation-map Jacobian or exact reversible constrained sector kernels, bidirectional overlap and sector partition weights with uncertainty. Larger volumes and both Ward orders with contact/relaxation in common action remain required. Closure: controlled omitted-region mass and massless transverse pole/residue with finite-volume errors. No user notification or gate promotion; manager independent audit required.

BEGIN_REPLAY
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
END_REPLAY
