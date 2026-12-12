# Follow-up — full route expectation Gram, not sample bound

The earlier stack test is now superseded numerically by the entire independent shortest-path expectation on the exact dodecahedral 5-space embedded in 50 vertices. For 210 vertex monomials q_i q_j, put exponent row E_a. M_ab=product_i u_i(E_bi-E_ai), and expand each face/pair amplitude into monomial coefficients C_afi. Then G_ij=sum_{a,b,f} conj(C_afi) M_ab C_bfj. This is exact finite moment algebra, evaluated in double precision, with unit positive weights. No sampled paths in the Gram; the gauge field itself is the same diagnostic as replay. Its amplitudes and weights are not physical constants. No target or fit. Run OPENBLAS_NUM_THREADS=1 python gram.py in extracted replay directory. Executed output:

```
full expectation eps 0 min -4.857655336238682e-17 max 0.16983590413954275 rank threshold 1e-10 8 trace 0.6571188010070028
full expectation eps 0.001 min 1.127121467837823e-08 max 0.1698358372596411 rank threshold 1e-10 15 trace 0.6571189979697726
full expectation eps 0.01 min 1.1265134061491382e-06 max 0.1698292167573074 rank threshold 1e-10 15 trace 0.6571384949714871
full expectation eps 0.1 min 0.00011085168577817894 max 0.1691734882925966 rank threshold 1e-10 15 trace 0.6590651660120594
full expectation eps 1 min 0.007490765907356928 max 0.1414969898315767 rank threshold 1e-10 15 trace 0.6961729393451306
FULL CONTACT EXPECTATION PASS
```

This suggests quadratic lifting of smallest eigenvalue along this one curvature direction; no universal small-flux exponent asserted. The interpolation theorem in REPORT establishes generic positivity subject to the prior exact support certificate, not a physical mechanism selection. T1/V1 next derive the leading perturbative operator on flat seven-dimensional kernel (including Schur mixing) and compute certified lower bound for a specified curvature distribution, then include dynamical gauge. Current calculation cutoff 09:21:17 UTC, ~9m35s wall from start including retrieval and proof work; active duration unmetered, below ten-minute computational target, no idle padding.

Publication readback: REPLAY.b64 commit 06c3d2fc5051921456c7b1a01e66dc17150fad95 blob fe3944fab7e29628be2074b4eac90ce18e12dc64 and REPORT.md commit afd3858d65b395beb7a6723a2dc3dedbbcee7264 blob 92c7ba20de3a05a41f5ad850d0fc8664c4af080e, content exactly matched. Private checkpoint saved separately. No RH edits or schedule changes. No physical notification candidate.
