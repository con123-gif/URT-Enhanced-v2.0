# Native NOV7 spectator-recoil collisions and energy-shell remixing
20261209T105946Z, energy_exchange. Conditional local construction; manager reproduction requested. No gate closure.

## Provenance and continuity
Read AGENTS.md a45bff80c17a9ffcfe344ffd61366806e726226d, claude_team/STATE.md dd68baf057d534da9f1b36a4f01bb2ca747f2c00, leading docs/RESEARCH_STATE.md 3e308e61b16e9b270f3ad036d564d14143ebaafd; materialized all seven requested Dec8 private packages and inspected principal report openings, including original-action and final-two exchange/native-charge. Library title search for prior checkpoints and hidden exchange returned no matches; recovered own previous reports from GitHub: 095318Z CHECKPOINT.md ff862f82219111cda948632c2432c6603323b139, 085104Z certificate.py 2692d658c01c918c58a80c050bea7cb10d66e5f5, 135100Z certificate.py ec0f447856af23cbac8b2ca415e5653d34821e19. Manager 101439Z CHECKPOINT.py header 2852d52cbae17c65b4925249a90d7fd16f62d1eb read, sibling hidden_selector 103813Z bundle header a84d1178d22eec213cf5eb8f6711443b86fde4fc retrieved but compressed report not decoded; no exhaustive archive or CI reconciliation. Prior 095318Z already established a 217-macrostate conditional model with spectator decay and inverse creation, slow neutral-annihilation winding transport; here calculate the missing cross-cluster atom collision, not another identical macrostate closure.
Source native NOV7 research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, recovered from original-action package and git hash checked. Geometry prefix only, with Delta and eta assignments omitted; all eight active bands, actual P3/P5 quartet tensors, native 24-clock. No frozen target, measured value, fit, or RH work.

## Construction: cross-cluster collision from existing quartic and cubic vertices
Conditional assumptions inherited from 095318Z: external 3+1 canonical Lorentzian kinetics, internal 24-clock, equal stripped unit gain, no rail-weighted entropy, tree/Born approximation, natural units. These are not a derivation of original kinetic time or relative gain. From z=sqrt(2)phi, y=sqrt(2)chi, potential has +||P_h(R phi)^2||^2 - sqrt(2)(chi†P_h(R phi)^2+h.c.), R=C Plinear, with canonical mass squares A_i(k)=lambda_i+2r²(1-cos(theta-2pi k/24)), M_s(k)^2=mu_s+2r²(1-cos(2theta-2pi k/24)), mu=(18,16). T_aij=sum_f Q_fa(RU)_fi(RU)_fj. For opposite-charge atoms (i,j,k,-k) to (l,h,m,-m), charge permits crossed hidden exchange with winding k+m and u=(p_plus,in-p_minus,out)^2. Bare contact amplitude -4/N sum_a T_aih T_alj, propagator amplitude -8/N sum_a T_aih T_alj/(u-M_a²), up to common sign. Thus full stripped tree amplitude is -4/N sum_s [1-2/(M_s(k+m)^2-u)] B_s, B_sijlh=sum_{a in s}T_aih T_alj. Keep interference in |sum_s f_s B_s|², no incoherent sector sum. For equal-mass incoming/outgoing pairs u=-|p_plus,in-p_minus,out|² <=0. For unequal final masses compute actual constituent energies and u; no pole encountered in tested channels. This is the missing elastic process coupling separate charged clusters; unlike decay and inverse production of isolated clusters it can change each cluster invariant mass at fixed total energy and winding.

At common pair COM energy e, momentum p_out from Kallen, integrate mean squared amplitude over cos(scattering angle) using Gauss-Legendre nodes. Forward coefficient sigma*v_rel = p_out/(16pi e E1 E2) times angular and initial polarization average. Actual box rate divides by volume; unit-volume test convention is not selected physically. Reverse integral follows by Hermiticity and interchange initial/final, with density D=g p E1 E2/e. Thus L_yx=F_yx, L_xy=F_yx D_x/D_y, negative column-sum diagonals. pi=D/sum D; symmetric similarity and Dirichlet form prove attraction if graph connected, no prescribed bath temperature/flux. This assumes rapid intramacrochannel angular/polarization mixing, not yet derived. It is a neutral two-atom subnetwork with spectators frozen during each collision, not complete four-body kinetics. Energy exactly conserved shell by shell. First test restricts both incoming/outgoing to lowest active band, E inherited from prior native spectral extrema; all 24 winding states connect and gap 9.42874635559e-7. Three different windings converge at 20 gap-times (TV <2e-9), quadrature relative discrepancy <5e-16. Lowest-band subnetwork alone is not invariant under full collision dynamics.

## Four-body recoil and coherent recapture candidate
Take prior total neutral energy E=9.903332390751846, chosen from native extrema (not uniquely selected), two mirrored parent clusters of same sector s and winding +/-2k. Parent COM momenta +/-P, P²=E²/4-M_s². Each decays to two equal lowest-band atoms winding +/-k, in transverse rest-frame orientation; active plus momentum a=(q0,0,P/2), spectator b=(-q0,0,P/2), mirrored opposite cluster. q0²=M_s²/4-A_0(k). All four energies E/4; active pair scatters at e=E/2, outgoing momenta +/-a' and winding +/-m, |a'|²=E²/16-A_0(m). Spectators fixed. New cluster winding k+m and invariant square U²=E²/4-|a'+b|². To hit any final parent s' on shell, angle cosine c=(E²/4-|a'|²-|b|²-M_s'(k+m)²)/(2|a'||b|). Open if |c|<1. Integrate azimuth around b at that cosine: cos(angle(a,a'))=c cos(angle(a,b))+sqrt(1-c²)sin(angle(a,b))cos(azimuth). Jacobian d cos/2 -> dU²/(4|a'||b|); multiply two-body invariant phase-space factor |a'|/(4pi e).

Preserve polarization correlation from each decay: initial normalized tensor product T_s[a,i,x]T_s[b,j,y]/||T_s||², where i,j active and x,y spectator. Contract elastic B_s and final recapture T_s'[c,l,x]T_s'[d,h,y] before squaring; Gram over initial and final parent polarizations. This models coherent polarization transfer at a given sequential collision geometry; it is an overlap-weighted differential density per U², NOT a normalized recapture probability or actual sequential S-matrix/collision rate. External leg factors, propagation phases, space-time overlap, two simultaneous capture delta constraints (degenerate under mirror kinematics) are not derived. Azimuth 128-node deterministic test, not a full angular convergence proof. No claim about generic nonmirrored wavepackets. Three initial windings 9,13,16 selected by min/median/max mass among common open states (14 available). 11–17 final winding channels open in all 12 tested sector/start combinations; both sector transitions allowed and explicit energy/invariant checks pass. Computed overlap densities favor P5 within this selected lowest-band subfamily; do not identify with hidden odds. The preparation is a controlled initial state, not an autonomous source.

## Distinct constructive repair: inclusive scattering, not artificially trapped low band
At actual active-pair e=E/2, include every kinematically open outgoing band and winding. All 350 channels, 17 low-band hubs. For three initial low winds, integrated rate 7.3653e-5 to 7.4213e-5, only 2.143–2.148% remains low-low. Therefore extend scattering to full open graph using actual low->all Born rates and inverse detailed balance; omit only nonlow->nonlow edges. Computed graph connected, unique stationary shell measure and gap 6.96291914912e-9, stationary low share .1032498244; three inequivalent equal-energy starts including a nonlow state converge (TV <2e-11 at 20 gap-times), energy conservation within 3e-14. Reverse low-low independently compared with forward recalculation; nonlow->low inverse derived by same amplitude, not independent quadrature. For this shell, mixing is neither instantaneous nor automatically much faster than 095318Z full slow gap (~7.5e-9 at V=1); comparing different shell generators is diagnostic only. No derived coupled full four-body attractor or physical rate hierarchy. The result supplies a native elastic remixing operator, plus concrete channel-recoil and polarization-correlated recapture kernels, for the next kinetic model rather than prescribing mixing or fitting a bath. Some initial kinematic controls were closed; chose three common open starts, retained closed-state reasoning, no tolerance relaxation. All final code assertions passed locally, numeric gaps not interval-certified.

NEXT: incorporate inclusive cross-cluster kernel into 095318Z invariant-mass-resolved 4-body process, with independent spectator momenta (not forced mirrors), reversible on-shell 4->3->2 captures and both parents and bath energy and correlation ledger. Derive the physical time and actual source normalization; compare full-band coherent capture to incoherent collision approximation, quantify phase-space and coupling scaling. No autonomous universal hidden population, no Q161 charge closure, no independent review, no laboratory validation, no fresh CI. Do not promote or notify until manager independently reproduces a central physical closure.

## Reproduction
Python NumPy SciPy mpmath git. `git cat-file blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348 > nov7.py`; `OPENBLAS_NUM_THREADS=1 python probe.py nov7.py`. Exact final stdout in results.txt. Original source not modified. All old files, RH archives and schedules untouched.

## Archive payload
Reproduce exact files: extract lines between BEGIN_PAYLOAD and END_PAYLOAD, base64 -d > code.tgz, sha256sum code.tgz (527c4f3014a3c9a4f22136a189cf7dc833f3e868dde2aec1c43164753fe619bf), tar xzf code.tgz.
BEGIN_PAYLOAD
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
8XD8ncf/AfRtOmMAeAAA

END_PAYLOAD
