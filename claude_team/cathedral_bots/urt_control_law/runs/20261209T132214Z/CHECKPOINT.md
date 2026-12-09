# Coherent radiative controller from native nonlinear source (conditional)
20261209T132214Z — URT control-law lane. Manager handoff, NOT a gate closure. No RH work.

Provenance: original NOV7 source research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py git blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, recovered from private original-action package and hash asserted. Read AGENTS a45bff80c17a9ffcfe344ffd61366806e726226d, Claude STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, opening RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, compute acceleration 4107762f38fb4e83a1fdc84644a709bf345456b4. All seven Dec8 packages materialized, principal reports inspected. Library title search missed ZIPs; listing recovered prior own 122050Z checkpoint (local ring exchange and coherent recoil) and sibling source_interactions 131637Z and energy_exchange 125053Z. Read latter GitHub CHECKPOINT blob 97d2c2f910ba6f1457777a19b95eb1d8358d5f71; hidden_selector 123511Z CHECKPOINT.md path returned 404. Full history/CI reconciliation incomplete. This extends coherent radiative one-parent decay/recapture beyond sibling Born collision-clock model and previous scalar ring contact; no stochastic reset or imposed gain from Delta.

## Model and independent dynamics
New hypothesis: canonical Lorentzian complex scalar kinetics, quantized one-parent/two-atom rotating-wave sector, external spatial lattice with dimensionless unit spacing and nearest-neighbor coefficient r^2=(pi/e)^2 copied from native clock, equal stripped unit cubic gains, fixed charge-two sector and zero total external momentum. The spatial extension and kinetic normalization are NOT derived from primitive geometry. Original clock phase theta=2pi/phi^2, N=24. In original source prefix, omit Delta and eta. Native vertex K=Cbridge+vertex Laplacians, R=C Plinear, active eigenspaces projected to face matrix F_i=R U_i. Native history masses squared 18,16. In real orthonormal hidden basis Q=[Q3,Q5], define tensors T_ij=Q^T(F_i elementwise F_j). Keep full G_ij=T_ij T_ij^T, not averaged over hidden polarization. Numerical Gram deviations from scalar within quartet up to .44276, cross-sector norm .02605; cannot scalarize native NOV7 by assumed global A5. No exact nonzero/rank certificate for tiny numerical entries; thresholds used in code disclosed.

Let h_a=sqrt(mu_a+2r^2(1-cos(2theta-K))), omega_i(m,p)=sqrt(lambda_i+2r^2(1-cos(theta-2pi m/N))+2r^2 sum_d(1-cos p_d)); E_ij=omega_i(m,p)+omega_j(K-m,-p). Canonical z=sqrt2 phi, y=sqrt2 chi in stripped NOV7 cubic term gives -sqrt2(chi†(R phi)^2+h.c.). Normalized oscillator modes and two identical contractions yield vertex T_ij/sqrt(h_a omega_i omega_j N L^d); use half weight for ordered atom-pair channels. This is the rotating-wave projection, omitting multiparticle and counterrotating terms. Construct real Hermitian H=[[diag(h),V],[V^T,diag(E)]] with channel Gram V V^T resolved by pair, momenta = D_h G_ij D_h/(2 N L^d omega_i omega_j), D_h=diag(h^-1/2). Factor each positive Gram into bright columns. The exact finite model conserves norm, energy, total charge and momentum. Eliminating the atom amplitudes gives hvec'=-i diag(h)hvec-i V exp(-iEt)b(0)-integral_0^t V exp(-iE(t-u)) V^T hvec(u)du. This is autonomous coherent memory and recapture, not imposed feedback or thermalization; initial pair launch can be chosen as normalized V^T e_a. The atom sector is retained as an energy reservoir. No physical temperature inserted.

For real z below all active pair thresholds, S(z)=zI-diag(h)-V(z-E)^-1 V^T. S'=I+V(z-E)^-2 V^T>0, hence each ordered eigenvalue has at most one root. At root z with orthonormal nullspace U, projected spectral weight is P=U[U^T S'(z) U]^-1 U^T by reconstructing and normalizing full eigenvectors. For initial uniform quartet b, its diagonal-ensemble bound contribution to quartet a is sum_z ||P_z[a,b]||_F^2/4, including degeneracy coherently. This is only below-threshold contribution, not total survival or stationary odds. Finite-grid edge poles are not automatically continuum states. Use cutoff 1e-6 below lowest threshold and record mesh differences; do not assert counts of arbitrarily shallow poles. In an infinite system the continuous spectrum can radiate away local amplitude, but convergence and all embedded/upper bound states remain to be studied.

## Executed observations
Eight active bands with 31 source polarizations, all 64 ordered band pairs kept. Eight winding momenta (0,3,...,21), four phases, two spatial meshes: 64 pole evaluations. Golden average below-edge contribution matrix at L128 [[1.46111663e-16,5.18080387e-14],[5.18080387e-14,4.16786730e-11]], but mesh discrepancy up to 5.27451e-10; unresolved tiny residues, not universal. Generic and zero holonomy similar; conjugate agrees. 24 preparations including four bright pair launches across L32/64; 180/210-step Krylov convergence checks (two per preparation), six times. At L64,k0,t40, initial P3 gives (P3,P5)=(.00709913478,1.42731751e-6); initial P5 gives (1.95445369e-6,.522507689). Initial bright P3 pair gives (.00039380020,1.13261987e-6); initial bright P5 pair gives (1.89404819e-7,.00658376587). Finite grid recurrence at t40 remains visible between L32 and L64. These are genuine coherent conversion predictions with slow P5 decay, not population selection or a return amplitude identified with the rail. Norm and projected first-energy-moment checks passed. Initial scalar Gram assumption failed; corrected full 8x8 Gram. Initial edge root grouping merged distinct near poles; corrected grouping, cutoff, relative residual. Initial full-vector Krylov 90/120 did not converge; increased to 180/210 and reran. No measured or frozen target values used.

If promote link phase to slow rotor, adiabatic generalized force on a bound eigenstate is -dE_bound/dtheta (Hellmann-Feynman); no arbitrary feedback inserted. At golden phase for k=0,6,12,18 the measured derivatives are [-1.09786843,-.35064340,1.16337515,.08259906], nonzero and state-dependent; finite step refinement 3.94e-6. No universal locking; inertia and reservoir coupling not derived, no rotor trajectory claimed. Alternative 2D spatial extension tested with three grid sizes: shallow edge poles move toward threshold as lattice volume grows, and vanish from cutoff at L32; no continuum pole absence asserted. Distinct dimensional control matters rather than a parameter fit.

Next: solve continuous-spectrum projected Green function at physical dimension 3, integrate spectral measure with controlled branch-point quadrature, track upper/gap/embedded poles and radiative return from local pairs; derive clock phase torque on scattering continuum and actual moving-contact coherent kinetic normalization. This supplies a constructive recapture kernel to manager; no verified universal basin or reverse amplitude, no physical Q161 charge normalization, no independent CI or manager reproduction. Do not promote or notify. No original files or archives modified.

Reproduce: git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py; OPENBLAS_NUM_THREADS=1 python -u probe.py nov7.py. Python NumPy SciPy mpmath. Exact executed results.txt; original hash check before execution. Initial failed prototypes not used in final outputs.

Embedded exact code/results archive: extract text between BEGIN_PAYLOAD and END_PAYLOAD, base64 -d > code.tgz; sha256sum code.tgz must equal 7f016c8d551bcd2cdc75ea4c7d483b571511ec83b9b6bd75625d55f7a7a42ccf; tar xzf code.tgz.
BEGIN_PAYLOAD
H4sIAAAAAAAAA+1aa2/bSJbtz/4VxCwWEh1KqTdZ9qiRTLo7GHRvkHl0NzBaIaBs2lYiS4okO7YX+9/3nCpSoh7JzOz2zC4WrTxE
kcXirfs499xbXCzn46q/ePzqH/gR+Dhjwjc+/Ja5lfVvqY1TX0mrhVNWW2G/ElIZDEvEP1Ko5nO3WpfLJPlqOZ+vvzRuXk7erW7K
ZXX5z5Dqn/aZ3C7my3WyelxlN+XqZjoZn1wt57fJolzzR1Jff4ufJ/Xx7O528ZiUq2S2iGNXF5PFY386mZXT6+aGanJ9k/G/d+vl
5HJSXs9xtT18vlhPbidPVXPDeFnN1h9PluWnAR/WhUT9cnl9P5SjtL+syst348d1teqm53j0qsIdtbx9WEV2x53xdD5OOs9W62V3
Ws26mChN+9XsYn5ZddNn486/i84znuzfVA+Xk+tqte6mg0Env1JyPLaVuLwwphyLcenKfFwYKVyljbkqLoRX2hSdk+vBf/znefVQ
XXQ7/z7r9N/PJ7PuQ3I1XyYPyWSWYO7+ZRUf118tppN1t3NZXSU3k8vLavZuNb9bXlSddChG8Sr0xeUkk6tkNl8nD3064nr1aYLF
dzvfVNN1OehknYpfaZpm1+nJm8H1sPOmMzpPljxa4mh9wwH4EQ5w4nv+eDWG0q+rzqh/MV88QmeTh8FwdEJZS8qKIdfV/BbX78vp
HcU4O0nm2U+DctiZX12tqnVnlOH4Jz5r8tCvHtbV7BI6nV1X3Xk2f/ZTCjt8P5yf4TAL/4+e8eax7Ixe1N/9P598yn4c0Am63w9n
i/7k4V138pBNHtJRev7HICdG4+stdVFyOd8N/vjix5NxObtcQeDzaXm7IzcmuZtNPt5VXRwt53eQ6VPmU0r/flCOV91PvTL9rax6
xXlyl62y+wHGRcfsr+4vu98Nz7L3o+zqbjp9d1vCMy+q1eC7crqqsJwPVbUYrL7G3f4kWGXRL2ePXZ5Oz5IgU79cLKiIO8zD86PT
1TB8pxS1uVqmJxSc9y+X5WMXPzD9H3jiYj69u4UzrMuLD91hUA3XrzujFI6OWXvmbJRtztud86P05DW1MnnP/6vlciD65xfL+WqF
g6CkSRZcsUKIVstyXXWD1FQPr77PHj9zNVlTuGoyW93ddjtXJTSUXd33vi7v7jvZH7KH7JExiEBbVN0i68n0vBysX6xh4STMvIoB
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
578A9Jj03wBQAAA=
END_PAYLOAD
