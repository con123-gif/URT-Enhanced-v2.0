# Spatial charge-two poles and native zero-mode scattering
20261209T021153Z — source_interactions — conditional construction, manager replay requested; no gate promotion.

## Provenance
Read AGENTS.md, Claude STATE.md (dd68baf057d534da9f1b36a4f01bb2ca747f2c00), opening docs/RESEARCH_STATE.md (3e308e61b16e9b270f3ad036d564d14143ebaafd) on newtons-cathedral. Library search returned no indexed results; listing and materialization recovered preceding source_interactions 011532Z and manager 011350Z, all seven named Dec8 packages (report openings and final-two Wilson section inspected). Manager report references all sibling lanes and assigns common physical probe; full newest sibling GitHub sources/queue/CI not checked. Previous 011532Z native ring and pair result derived contact stabilization but no physical spatial propagation. This run adds a spatially propagating pair and an independent low-energy scattering calculation, not a second static susceptibility. Original source SHA256s printed in logs; same native Q101/Q124/Q125 loader; v61 DIRECTIONS has exactly three pure spatial nearest-neighbour directions, followed by eight time-offset directions. No measured inputs, target or Delta, no state deletion, no divisor of 64. No RH work.

## A. Spatial pair construction and conserved current
Explicit NEW hypothesis, extending prior conditional charge-two model: on the three native spatial axes take canonical tight-binding energies e(p)=2 sum_i(1-cos p_i) in lattice units, for both distinguishable charge-one constituents and for a charge-two mediator (unit hopping in each sector, NOT derived from v61 Wilson time evolution). Internal pair energy D=H_X^2 tensor I + I tensor H_Y^2, A=diag(18 I4,16 I4), F=f Q from actual Q101 squared face source and orthonormal P3/P5 basis. V p=sum_x F[x,:] p(x,x) at zero relative displacement. Use the prior contact/conversion coefficients 1/2 and -1 as explicit NOV7-inspired matrix convention, not derived Fock quantization. At each total momentum K on the infinite cubic spatial lattice the exact block Hamiltonian is H(K)=[[D+e(K/2+q)+e(K/2-q)+V*V/2,-V*],[-V,A+e(K)]], V now acts by integration over relative momentum q with normalized torus measure. All 444^2 internal pair modes included, plus 8 mediator channels. The operator is bounded, self-adjoint and nonnegative by the prior complete-square identity plus positive spatial Laplacians. No negative-energy bound state below the free zero threshold. This is an isolated two-body sector, not the filled relativistic sea.

Physical U(1) on site r acts a_r,b_r -> exp(i theta_r) a_r,b_r and h_r -> exp(2i theta_r) h_r. Contact and conversion commute with Q_r=N_a+N_b+2N_h. Covariant nearest-neighbour hops use U_{rs} or U_{rs}^2 respectively. The oriented link current is -partial H/partial A_{rs}, including the factor 2 in mediator hopping. The onsite conversion transfers two constituent units into one mediator but cancels exactly in dQ_r/dt. With integer flux conjugate to compact link phase one can impose Gauss generator div E-Q (orientation convention), which commutes with this covariant Hamiltonian; charged global sectors need boundary flux or compensating external charge. The experiments below use an external probe, NOT a dynamical Gauss-projected vacuum. Constant external spatial vector A_ext changes K to K-2 A_ext in both blocks, exactly, because the two constituent momenta each shift by A_ext and the mediator by 2 A_ext. Thus an isolated pair pole obeys J=2 grad_K E and probe Hessian=4 Hessian_K E. No arbitrary current multiplier.

Crucial repair to previous LL model: local Berry spinor basis phase D_theta changes H_L -> D_theta H_L D_theta*, so an unadorned real F onsite for two identical L lines has a phase mismatch. Test instead conjugate internal line H_L^* (complex conjugation, same physical electric charge by hypothesis) with opposite frame phase. Products of constituent eigenfunctions at a shared history are now invariant under independent history rephasings. This can describe opposite internal polarization partners, but their actual occurrence as equal-electric-charge partners in Q96 remains to be established. LL and RL with fixed history frame are explicitly controls, not gauge-independent predictions. RR uses original real squared transport. All four combinations run, including L/conjugate L with an arbitrary deterministic local frame rephase.

## B. Exact relative-momentum integration and isolated collective pole
Write d_j for internal pair squared energy and W_j=V_j V_j* positive 8x8 source Gram. In K=(k,pi,pi), pair free energy d_j+12-4 cos(k/2) cos q_x. At real E outside all free bands the exact projected resolvent is G(E,k)=sum_j W_j sign(a_j)/sqrt(a_j^2-c^2), a_j=E-d_j-12,c=4 cos(k/2). Integral is standard contour/residue or tangent half-angle, exact; two transverse relative integrals are trivial. Eliminate mediator and set C(E,k)=I/2+(E-A-e(K))^-1. Pole criterion is det[G-C^-1]=0 wherever E exceeds mediator spectrum. On each free gap the Hermitian pencil decreases strictly: G'=-V(E-H_free)^-2V*<0 (full row rank); C'<0, (C^-1)'>0. Roots hence admit ordered-eigenvalue sign bracketing. Given a root null vector v, p(q)=(E-H_free(q))^-1 V* v, h=-(E-A-e(K))^-1 C^-1 v is an actual square-integrable eigenvector in relative coordinate (away from continuum); no arbitrary deletion of states. The isolated eigenvalues are stable locally under small K changes by bounded self-adjoint perturbation theory. Numerical isolation is not a rigorous interval certificate of exact native numbers. At the corner all relative kinetic energy equals 12. The normalized quadratic coefficient matrix for E(pi+delta)=E0+c2 delta^2+o(delta^2) in a degenerate isolated cluster is
  N=sum_j v*W_j v/a_j^2+h*h,
  D2=2 sum_j v*W_j v/a_j^3-h*h,
  c2=spec(D2,N).
Derivation: first-order free perturbation is 2 delta cos q_x, orthogonal to onsite relative state, with squared average 2 delta^2; offsite resolvent is free at corner, so second-order virtual excursions give the first term. Mediator dispersion has second-order -delta^2 giving the second. Equivalently implicit differentiation of G-C^-1 yields same expression. Probe stiffness is 8 c2.

Selected highest numerical root with free-band margin >0.1, not selected to match any observable. RR gap pole 775.94089350 (quadruplet), margin 1.91914784, c2=.05978705296 and probe curvature .47829642. L/conjugate L above-band pole 802.16001712 (quadruplet), margin 2.56124633, c2=.73592036 and probe curvature 5.88736285. Frame-fixed LL and RL singlet controls 802.04585321 and 810.24600271. Numerical grouping of equal pair energies has max spread 1.05e-11; all W sums reproduce F*F. 12 deformations, all cluster comparisons, independent 512-point direct Peierls momentum integrations and finite-probe differences passed; maximum phase-integral residual 5.49e-16, local curvature discrepancy <2.05e-5, probe stiffness discrepancy <6e-5. Opposite history rephase Gram residual 7.11e-15. Removing contact gives no pole at those specific energies (not a statement about all other poles). This is a constructive mobile charge-two excitation with independently derived conditional current, not a photon stiffness or proof of a physical vacuum. Above-band L/conjugate L repulsively bound branch stable within the two-body sector; multiparticle and gauge radiation decay not tested.

## C. Independent low-energy scattering route
At K=0, E=0, eliminating mediator gives C0=I/2-A^-1>0. Exact separable zero-energy scattering T on the 8 source channels is T0=[C0^-1+sum_j W_j integral_BZ dq/(d_j+4 sum_i(1-cos q_i))]^-1. The integral is finite in 3D even for d_j=0 (integrand behaves as |q|^-2); all 444^2 internal modes included. Derive by Lippmann-Schwinger T=C+C G_free T with G_free(0)=-positive integral. Positive T0 gives a finite repulsive scattering interaction on source-bright zero pairs. On incoming zero-energy internal pair subspace the nonzero eigenvalues are eig(W_0^1/2 T0 W_0^1/2), rank 8 if W0 positive. This is a physical low-energy scattering prediction in this model, not a one-body mass gap; remaining dark pair directions and all individual charged fields are still present. At midpoint quadrature n=48, RR two quartets .81969059 and 4.16586987; L/conjugate L .43559868 and 3.08366850. n=12,24,48 sequences show convergence but no rigorous integral error enclosure; all positive assertions passed. Frame-fixed controls in logs. No finite-temperature population, absolute dimensional scattering length, or continuum Q161 coupling inferred.

## Execution and limitations
axis.py completed all assertions locally, Python numpy scipy sympy networkx. collective.py exploratory direct compressed matrix diagonalizations independently matched RR and LL corner poles and LL local curvature; it timed out during RL (partial stdout retained). Its off-corner 3D top pole near a band edge is a finite quadrature diagnostic, NOT established infinite-volume bound state. axis.py replaces this with exact one-axis integral and completes all four combinations. Numerical eigenvalue grouping, native model kinetic units, coefficients and physical conjugate-line pairing remain conditional. No independently validated mechanism for actual 196 massless modes or physical alpha. No CI or manager replay yet. No original files or RH archives changed.

## Manager handoff / repair
Reproduce axis.py (all assertions) and audit physical opposite-frame partner assignment in original Q96. Then introduce a neutral pair-antipair sector with dynamical compact Gauss projection and derive the connected conserved-current correlator from that same interacting vacuum, rather than equating a prepared charge-two band stiffness to the photon coefficient. Low-energy repulsive T can be used in a dilute-density expansion only after physical statistics, density and common time/energy normalization are derived. This is conditional progress; no notification candidate.

Replay from unchanged branch checkout ROOT or original Dec8 final_selection/charged_native:
  OPENBLAS_NUM_THREADS=1 python -u axis.py ROOT
  OPENBLAS_NUM_THREADS=1 python -u collective.py ROOT  # optional costly exploration; partial run recorded

## Exact captured stdout (axis.py)
```text
Q125_NATIVE_WEDGE_CHARGED_COUPLING.py 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943
MOVING_ARF_DERIVATION.py cd8b0fc2e70f9305142839c0fe098f80de1452b75383fac21c7c8aa6d6323831
Q124_NATIVE_CHARGED_BARRIER.py 8877d2bfe9ee7a3a72967b921fdbf47b75ceea59ce4ff74702b430610afd2298
components Counter({1: 24, 210: 2}) nullities [np.int64(112), np.int64(84)]
source squared norms P3 P5 (array([0.        , 1.61783299, 6.4       , 9.26216701]), array([ 24, 120, 180, 120])) (array([0.        , 2.13333333, 7.46666667]), array([144, 180, 120]))
source Gram [320.  320.  320.  320.  614.4 614.4 614.4 614.4]

 RR groups 253 spread 9.890754881780595e-12 zero Gram [ 3.65196723  3.65196723  3.65196723  3.65196723 63.02373623 63.02373623
 63.02373623 63.02373623]
gap roots with multiplicities 968 highest root 775.9408934999267
selected isolated root 775.9408934999267 free gap bounds 762.43521693476 777.8600413439672 margin 1.9191478440404808
cluster rank 4 curvature coefficients [0.05978705 0.05978705 0.05978705 0.05978705]
delta 0.01 pole min/max 775.9408994785811 775.9408994785814 curvature residual 5.092454607169561e-07
delta 0.005 pole min/max 775.9408949945991 775.9408949945995 curvature residual 1.5454252702551408e-07
delta 0.0025 pole min/max 775.9408938735949 775.9408938735952 curvature residual 1.454475800077848e-07
charge-two gauge integral residual 4.965068306494546e-16 probe stiffness [0.47829483 0.47829485 0.47829488 0.4782949 ] prediction [0.47829642 0.47829642 0.47829642 0.47829642]
contact-free same-pole residual min 743.9462415161057
threshold n 12 zero-pair scattering [0.82264417 0.82264417 0.82264417 0.82264417 4.24329767 4.24329767
 4.24329767 4.24329767]
threshold n 24 zero-pair scattering [0.82066759 0.82066759 0.82066759 0.82066759 4.1912285  4.1912285
 4.1912285  4.1912285 ]
threshold n 48 zero-pair scattering [0.81969059 0.81969059 0.81969059 0.81969059 4.16586987 4.16586987
 4.16586987 4.16586987]

 L_conjugate_L groups 253 spread 1.0459189070388675e-11 zero Gram [ 1.91158987  1.91158987  1.91158987  1.91158987 39.47737114 39.47737114
 39.47737114 39.47737114]
independent history frame rephase Gram residual 7.105427357601002e-15
gap roots with multiplicities 1556 highest root 802.1600171246356
selected isolated root 802.1600171246356 free gap bounds 799.5987707978904 1799.5987707978904 margin 2.561246326745163
cluster rank 4 curvature coefficients [0.73592036 0.73592036 0.73592036 0.73592036]
delta 0.01 pole min/max 802.1600907150797 802.1600907150798 curvature residual 1.591559431268763e-05
delta 0.005 pole min/max 802.160035522545 802.1600355225451 curvature residual 3.983023825648857e-06
delta 0.0025 pole min/max 802.1600217241315 802.1600217241315 curvature residual 1.0089761510734263e-06
charge-two gauge integral residual 3.8459253727671276e-16 probe stiffness [5.887317 5.887317 5.887317 5.887317] prediction [5.88736285 5.88736285 5.88736285 5.88736285]
contact-free same-pole residual min 770.1651840150863
threshold n 12 zero-pair scattering [0.43643138 0.43643138 0.43643138 0.43643138 3.12588955 3.12588955
 3.12588955 3.12588955]
threshold n 24 zero-pair scattering [0.43587444 0.43587444 0.43587444 0.43587444 3.09754129 3.09754129
 3.09754129 3.09754129]
threshold n 48 zero-pair scattering [0.43559868 0.43559868 0.43559868 0.43559868 3.0836685  3.0836685
 3.0836685  3.0836685 ]

 LL_frame_fixed_control groups 253 spread 1.0459189070388675e-11 zero Gram [ 2.28636971  3.68347641  3.82305388  4.36629307 38.47470881 43.73089898
 48.49636519 48.70966376]
gap roots with multiplicities 1935 highest root 802.0458532077331
selected isolated root 802.0458532077331 free gap bounds 799.5987707978904 1799.5987707978904 margin 2.4470824098426647
cluster rank 1 curvature coefficients [0.78681644]
delta 0.01 pole min/max 802.0459318875143 802.0459318875143 curvature residual 1.862668663776823e-05
delta 0.005 pole min/max 802.0458728780277 802.0458728780277 curvature residual 4.6545742817816205e-06
delta 0.0025 pole min/max 802.0458581253287 802.0458581253287 curvature residual 1.1484722064469821e-06
charge-two gauge integral residual 5.48921784249007e-16 probe stiffness [6.29447787] prediction [6.29453151]
contact-free same-pole residual min 770.051020860248
threshold n 12 zero-pair scattering [0.53259827 0.77970093 0.82296798 0.91545967 3.09894007 3.39446137
 3.53786154 3.57465265]
threshold n 24 zero-pair scattering [0.53176907 0.7779251  0.82098984 0.91301257 3.07107632 3.36105858
 3.50159199 3.53762877]
threshold n 48 zero-pair scattering [0.53135869 0.77704716 0.82001207 0.91180348 3.05743906 3.34473121
 3.48387431 3.51954547]

 RL_frame_fixed_control groups 484 spread 1.0231815394945443e-11 zero Gram [ 2.37867188  3.13911937  3.47199132  4.41562806 47.74132889 52.91677823
 55.10128676 58.58111236]
gap roots with multiplicities 3800 highest root 810.2460027069932
selected isolated root 810.2460027069932 free gap bounds 807.9294060709288 1807.929406070929 margin 2.3165966360643324
cluster rank 1 curvature coefficients [0.82091527]
delta 0.01 pole min/max 810.2460847964718 810.2460847964718 curvature residual 2.048033556489859e-05
delta 0.005 pole min/max 810.2460232297468 810.2460232297468 curvature residual 5.121243788708263e-06
delta 0.0025 pole min/max 810.2460078377056 810.2460078377056 curvature residual 1.2740812002087765e-06
charge-two gauge integral residual 3.149593688535149e-16 probe stiffness [6.56726315] prediction [6.56732213]
contact-free same-pole residual min 778.2511161879007
threshold n 12 zero-pair scattering [0.56021208 0.69675315 0.76604476 0.94042984 3.53381699 3.76460968
 3.88832291 4.05069109]
threshold n 24 zero-pair scattering [0.55929474 0.69533472 0.76433052 0.93784762 3.4976299  3.72356894
 3.84455616 4.00321512]
threshold n 48 zero-pair scattering [0.55884079 0.69463322 0.76348299 0.93657191 3.47995219 3.70354013
 3.82320837 3.98007429]
All axis and threshold assertions passed
```

## Executable archive
The full zip (code, logs, report, SHA256SUMS) is encoded below. Save only lines between the markers into archive.b64; run `base64 -d archive.b64 > checkpoint.zip` and `unzip checkpoint.zip`. Verify archive SHA256: 29d6b01938dc9b592edc19e6dec3b90e0e38bf42c7cb1e07ce97b1ae69eb4ecb
BEGIN_BASE64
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
END_BASE64
