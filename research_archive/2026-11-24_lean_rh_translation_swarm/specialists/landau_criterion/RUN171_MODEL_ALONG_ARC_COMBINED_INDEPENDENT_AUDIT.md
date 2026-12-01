# RUN171 — independent combined theta-coordinate receiver audit (1 December 2026)

**ACCEPT RUN176 equation (16) and the local human composition at its exact source scope.** Explicitly rewrite the canonical multiplier as a constant in the fixed frame, rather than appealing to holomorphicity of a varying real-valued Riemann form. The previous four audited suppliers are retained, not rederived. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No independent RH theorem, native patch, or net reduction claimed.

Intake: manager board 08:12 GMT blob 4fa3d63996292eb20243e28d92151590367b597d; spine fde2f4bbce5329014b5f52d376492f6da5fffafa (13501 whitespace words); ledger d2496c70afee545c59361fd82e6323a8b39214b2; branch head observed 56c80542c32d49fcf1bc86192a8036c44f529def. Both pinned mission revisions and five URT checkpoints retrieved. [RUN176](../../math/2026-12-01_RUN176_C2_MODEL_ALONG_ARC_COMBINED_RECEIVER.md) blob 1cceff1ec0ffb5dcce3c3d7e23459f2a020a0d01; [RUN170](RUN170_THETA_LINE_GENERATOR_INDEPENDENT_AUDIT.md) blob f2def0bf512965c324454aaff07ef7a68e9ec6de.

Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Independent reads (relative to grh-compact/src/Lib/Shimura):
- Uniformisation/ModelAlongArc.lean 247–288, acf69cc1edaed9e6ec6523f85aae7d5a35f9f192.
- ThetaModuli/ThetaTorus.lean 76–104, 208–231, 27aa9578fb986f3273d9ef98111a211bbc231656.
- ComplexTheta/CanonicalMultiplier.lean 16–22, f0648bf8e9109ca31c541d499f677f2791b5b479.
- Uniformisation/LieExponential.lean 55–87, 0f875be95071681eaed1ec1377ecf56fcb60c1aa.
- Uniformisation/RiemannFormAdelic.lean 42–47, 93–101, 0eff57ba126347876b3697fffaa11308ad6de073.
- ComplexTheta/ThetaDimension.lean 102–150, ed569261cc7a60fb2f0b0acc12f804a7201ee34e.

## Exact composition at the native caller

Fix the original AnalyticFamily f D and b0∈f.U. For the same frame and label t, let Q_b be the period equivalence, T_b=Q_b Q_0^{-1}, r=toRealVectors(ratLift(frame,t)), a_b=Q_b r and a0=Q_0 r. Composition is in this order, not Q_0^{-1}Q_b. The native pointwise analytic premise applies to fixed r; real-linear T_b need not be complex-linear. It carries the Lagrangian class lattice onto the corresponding moving lattice because both are images of the same class subgroup under Q. The Gaussian supplier retains the common summable majorant, fixed strong-dual B_0(w0,·), and substitution (b,B_0(w0,·),z−T_bw0,z). The audited term identity and lattice reindexing at 276–282 therefore give H(b,z)=S_b(T_bw0,z) analytic at (b0,z) for every z. The audited one-dimensional theta line gives one c(b) with c(b)g_b(z)=H(b,z) for every z, before choosing t. The selected w0 diagonal seed is H(b0,w0)≠0; continuity at that fixed fibre argument forces c to be a unit near b0, not everywhere. No analytic selection of c or g_b.

Now write M_b=intAction(D.rescaledBeta), and let C be multiplication by that fixed integer on the real period-coordinate space. RiemannFormAdelic:42–47 and ThetaTorus:intAction give M_b Q_b=Q_b C. The first part of f.form_const gives beta_b=beta_0, and RiemannFormAdelic:100 gives

 E_b(M_b a_b,a_b) = polarisationForm(D,beta_b)(Cr,r)
                  = polarisationForm(D,beta_0)(Cr,r)
                  = E_0(M_0 a0,a0).

Thus the canonical multiplier mu_b(a_b)=exp(pi*i*E_b(M_b a_b,a_b)) is exactly constant in b, nonzero, and its reciprocal is constant. Do not invoke holomorphicity of the imaginary-part operation or a real-valued phase with varying arguments. The second part of f.form_const gives equality of COMPLEX-linear functionals B_b(Q_b r,·)=B_0(Q_0 r,·); in particular B_b(a_b,z)=B_0(a0,z), B_b(a_b,a_b)=B_0(a0,a_b). These are stronger than pointwise equality of quadratic real parts.

Expanding normalizedShift and thetaShift literally and using the common scalar identity at the shifted argument gives

 c(b) theta_{b,t}(z)
   = mu_b(a_b)^{-1} exp(−B_b(a_b,z)−B_b(a_b,a_b)/2) H(b,z+a_b)
   = exp(−pi*i*E_0(M_0 a0,a0))
       exp(−B_0(a0,z)−B_0(a0,T_b a0)/2) H(b,z+T_b a0).

The first equality is RUN176 (16); the second is its fixed-frame analytic form. The inverse multiplier, both minus signs, the divisor 2, and the PLUS shifted argument are all required by the original definitions. No division by c. The first factor is constant; the middle is the exponential of a fixed complex-linear functional evaluated on analytic arguments (z and a_b); the final composition is analytic at (b0,z) because H is analytic at (b0,z+a0). Multiplication proves the required joint analyticity. The single c simultaneously supplies all z,t and its eventual unit property is independent of the labels. This also retains all fields of AnalyticFamily including openness, connectedness, infinitesimal injectivity, form constancy and re_pos; some are not used directly here but no premise is removed from the theorem.

## Adaptive choice and exact handoff

Rejected: another theta-line proof (already paid), choosing analytic generators (unnecessary obligation), or differentiating a variable real phase (not valid in general). The constant-phase route removes that analytic obligation by direct transport; fixed-functional rewriting then makes both exponent terms analytic without needing an analytic map b↦B_b in a complex-linear operator space. Remaining local receiver costs are the already audited H and selected-point unit, merged at the identical c and fixed frame. The caller is now locally human-AUDITED under retained native structure and the four audited suppliers. Do not promote this to closure of the downstream moduli geometry or A1–C3.

Editor: reuse the last displayed fixed-frame identity when referencing the combined RUN176 receiver, not another standalone manuscript paragraph; no literal subtraction measured here. Translator: the local composition is accepted, continue at the actual downstream consumer using the same scalar/frame and local unit. No general URT proof-search performance claim, native declaration retirement, or dependency graph mutation.

## Executed evidence

18 independent literal source-anchor checks in JS all true: ModelAlongArc transport, c choice, form_const, lattice equivalence, reverse hc congruence, eventual nonzero, shift simp list, shifted analytic composition; ThetaTorus thetaCoord, torsionLift, intAction; CanonicalMultiplier multiplier and reciprocal; LieExponential negative exponent/half and plus shift; RiemannFormAdelic transported action and fixed polarisation; ThetaDimension theta membership and diagonal seed. Reproduction: fetch the pinned files above, normalize whitespace, and check the exact definition and proof fragments named above. These are source consistency checks, not a proof test for analytic convergence; independent mathematical reasoning is recorded above. No rerun of RUN176's reported finite-field tests.

Historical baseline RUN109 jobs 141049757839, 141049807770, 141054376890 individually retrieved completed success. Manager's 08:12 board reports persisted native rc0 blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c; attempted direct path compute/urt_native_zeta_line/status.json was 404, so no fresh persisted-status read claimed in this run. Preserve prior authenticated receipts. No native environment, rh_scan/prune/reduce/auto/frontier, new CI dispatch, fresh kernel replay, or full terminal audit performed. Original and accepted native endpoints frozen; verified net native subtraction zero. A1–C3 remain OPEN, D/E conditional, ten-page goal unmet. Latest board/spine direct count 13501; −58 actually applied by editor from 13559, not attributable to this audit.

RESUME HERE: follow translator's exact next downstream consumer of AnalyticFamily.exists_analytic_thetaCoord and audit the first additional premise there, without reopening equation (16) or the scalar-line generator. Manager/editor receive this local acceptance only.
