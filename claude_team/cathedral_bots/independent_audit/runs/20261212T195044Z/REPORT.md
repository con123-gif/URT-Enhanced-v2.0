# D2 — strict finite-volume Gaussian magnetic comparison, finite-portal loop positivity, and a weak-hop spectral bound
12 December 2026, 195044Z. Independent mathematical candidate only. No physical gate promotion, fitted input, RH work or schedule change.

## Provenance
Read original STATE, RESEARCH_STATE, PROGRAMME, registry, Dec9 allocation (combined retrieval truncated); manager 191251Z REPORT/CROSSWALK; D2 184432Z; G1 192719Z; E2 184902Z. All seven named Dec8 and both Dec9 private files materialized; principal report openings and excitation pp1–2/replay README read, not exhaustive revalidation. NOV7 public source `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py`, blob 7f21bb5e0dc44ab0ba6a7b84106e344f8c092348, SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd. Strip rails, eta, historical clock before geometry-prefix execution. Actual curl-only K+Cbridge, 47 geometry nulls; Hbits 2 nulls. Equal stripped portal scalar DEC extension, not native-selected clock, coupling or charged Q161 fermions. Public replay contains no private source bytes.

## 1. Independent pure gauge audit and strict finite-N Gaussian comparison
R1 sector-chart and lift lemma remain premises, not fully reproved. Independent integer B and H=4h give B^T H=0, H^T H=16 V diag(2,2,2,1,1,1), square analogue and ranks 10V-3 for four screws. Independent rational reference uses centered coordinates u=((x_i-t/2)/L_i,t/N), potential 2pi sum M_ab u_a du_b and endpoint lattice transition. All 432 and 48384 triangle phases and squares checked exactly modulo 1 in units 2pi, L=(3,3,1),N=2 and L=(6,7,8),N=6 with all six fluxes nonzero. Both supported at d=.18<pi/16. First geometry m_xy=1 pure-gauge ratio bound exp(-V f_xy^2/(2d^2))=1.5952023309389261e-59. R1 proof consistent: log tent+t²/(2d²) concave, h perpendicular B, Wilson log concave on supported squares; Prékopa and conjugation-times-centered-reflection give suppression at fixed electric flux. Not independent full chart surjectivity certification.

With positive mass regulator, expand each complex Gaussian determinant with constant degree+mass diagonal D and nonnegative-hop phased T. log factor = const+sum Tr((D^-1 T)^k)/k, absolutely convergent. Exponentiate to nonnegative link-current Fourier weights; gauge and flat integration retain zero-period conserved currents. In R1 chart G(x,F) jointly PD (tent Fourier transform, Wilson Bessel coefficients); each retained current's sector sequence is partial Fourier Ghat_x(k,F) times a reference character, PD on integer fluxes. Summing electric fluxes is evaluation of nonnegative dual Fourier polynomial at zero electric angle. Each current separately bounded in magnitude by its nonnegative value at m=0. Constant determinant terms alone supply C_D Z_pg(m), C_D=product (2pi/D_a) per site-mode for .5 complex action. All remaining terms retain nonnegative weights. Thus
```
Z_free(0)-Z_free(m) >= C_D [Z_pg(0)-Z_pg(m)] > 0
```
for each supported nonzero magnetic sector, common sector Haar factors and positive hops. Regulator removal: C_D has positive finite limit at positive hop degrees; each partition converges by inherited all-null finite-width integrability (V>=10), otherwise retain regulator. This is strict finite-N free ordering, not strict spectral radius ordering: relative C_D can shrink exponentially in N.

History elimination gives free measure times exp(-g² W) with 7s/32||h||²<=W<=s/4||h||², h=Ph(Rz)^2, s>0 mass coefficient. R kills geometry nulls. Circular covariance on positive subspace <=2 K^+/s, so E|Rz_f|^4<=8/s² (R K^+ R^T)_ff² and E_free W<=V C/s, C=2 sum diag(R K^+ R^T)^2=27.100564916315296 (numerical evaluation of exact matrix definition). e^-u>=1-u gives Z_g(0)>=Z_free(0)(1-g²VC/s), Z_g(m)<=Z_free(m). Strict finite-N ordering persists for g² < s C_D [Z_pg(0)-Z_pg(m)]/(V C Z_free(0)). Existence criterion, not tested at g=1, no uniform N bound.

## 2. Exact interacting homogeneous cycle coefficient and generic multi-loop probe
For identical finite local positive U(1)-invariant measure nu on all 254 complex modes (regulator if required), K(v,w)=exp[-b1||z-w_z||²/2-b2||y-w_y||²/2]. Expansion of exponentiated positive inner products is Gram, K PSD, commutes with simultaneous charge rotations (e^{iθ}z,e^{2iθ}y). Angular Fourier blocks K_q PSD trace class (diagonal K=1). Homogeneous n-edge cycle holonomy trace Tr[K^n U(θ)]=sum_q exp(i q θ) Tr[K_q^n]. All coefficients nonnegative at every finite portal gain, Z(θ)<=Z(0). No componentwise sign hypothesis on native source. For parallel homogeneous paths of lengths n_j sharing endpoints, fixed conserved flow coefficient is Schur product of PSD K_q^n_j kernels integrated against constant endpoint function, nonnegative. General DEC overlapping cycles and nonidentical local measures/hops need further argument.

Diagnostic: 254 complex site coordinates, actual source and conditional history Gaussian completion, regulator 1, 18 weighted U(1) orbits, 512 angular points, hop .015, gains 0,1,2. Minimum block eig >=-1.39e-17 roundoff; 3-cycle Z(pi/2)/Z(0)=.9309685003569655,.8206767855938325,.4602453984509566. Independent 32-grid direct double angular convolution vs Fourier trace errors <=4.34e-18. ESS 18,9.82,2.03; finite quadrature checks, not accurate measure integrals. Generic K4 random two+two-component orbit measure sign search 62000 conserved current coefficients, no robust negative (min 3.98886e-15); not general proof or native DEC coefficient. Next exact higher-degree native local moment networks on overlapping DEC cycles.

## 3. Alternative finite-portal spectral comparison: weak-hop positive-regulator region
Use product onsite measure nu_g retaining all 254 fields, positive regulator mu, actual native quadratic+contact+portal, s. Kinetic link weights b_e>=0. Phase invariance gives zero means. Distinct endpoints independent product draws: E[.5 b_e||v'-U(A)v||²]=b_e E||v||²; self loops bound by twice this. Kinetic weight<=1; Jensen lower bounds integrated weight by exp(-V B), B per-site sum b_e times norm bounds. With common pure gauge sector measure:
```
Z_g(m)/Z_g(0) <= exp[-V(sum f_ij²/(2d²)-B)].
lambda_m/lambda_0 <= exp[-2 V_s(sum f_ij²/(2d²)-B)]   (positive screw trace N=2n)
```
when margin positive. Uniform in even N, arbitrary finite g. The common onsite normalizer cancels.

Actual source only vertex block, one null and 49 positive complex modes gap2; 140 nonvertex coordinates Gaussian, 46 nulls. Dilation after history elimination on 49 positive vertex modes yields E z†(sK+mu)z+4g² E W=98. Hence
```
zbound=2/mu+2 Tr[(s K_nonvertex+mu)^-1]+98/(2s+mu)
ybound=2 Tr[(sH+mu)^-1]+(s/(16s+mu))²*(49/2)*32/(7s)
B<=11 b (zbound+ybound)  (11 distinct-endpoint links, common b).
```
Fixed diagnostic L=(3,3,2),d=.18,s=1,mu=1, min nonzero magnetic penalty/site 7.521417772511323. zbound165.62742373457502, ybound12.204036357013925. At b=1/512 margin>=3.7008199971060916, log spectral upper -133.2295198958193. b=1/64 and b=1 fail sufficient test; mu=.1,.01 at all tested b fail too. Exact inequality with matrix-defined bounds, numeric evaluations not interval-certified. No proof for inherited equal-hop finite-g action or mu removal; bound degenerates mu->0 and large spatial volumes. Explicit diagnostic parameters not selected physical constants. No attraction across conserved sectors.

## 4. D1 empirical rotation
Stöhr et al. PRB65 033404 (19 Dec 2001), https://doi.org/10.1103/PhysRevB.65.033404 : CuPc hops around C60 on hexagonal film, six possible positions but room-temperature ring time-averaged, individual hops unresolved. Substrate supplies hexagonal geometry. 2019 Sci Rep https://doi.org/10.1038/s41598-019-52544-4 : C60 switching among five orientation classes inferred from STM height trace at 10ms per point, bias/current present. Class labels not microscopic ordered six-belt exits or signed phases; follow-up availability lookup blocked. No qualifying raw dataset acquired or empirical comparison claimed. Need calibrated ordered exits from same center, orientation/handedness, dwell/censoring/detection, unforced preparation, replicates, pre-fixed native detector and null; M2 needs both calibrated phase-resolved channel readouts under dipole reversal and quadrupole variation. Not generic symmetry agreement.

## 5. Manager register and replay
R1-PD-PORTAL J1/S1 owners D2/V1 check: exact cycle and parallel path positivity, strict finite-N small-g, alternative regulated weak-hop strict spectral region. Next actual branched DEC coefficient or uniform domination at g=1 with all 49 nulls. R1-MAGNETIC-COMPARISON: strict finite-N free gap only, not strict spectral at free null limit. D1/G1/M2: calibrated trajectory and detector as above. Manager independent review required; no physical gate closure.

Decode replay.tar.xz.b64 (commit c4f4f7bfb938bb8042afc174c14f3f9a857632ca):
```sh
base64 -d replay.tar.xz.b64 > replay.tar.xz
sha256sum replay.tar.xz
# ab5f38f436e1a44264d1179d385e2b2b7b15d79dc5e16f181a9734dff677fc22
tar xJf replay.tar.xz
sha256sum -c SHA256SUMS
# obtain pinned public NOV7 as nov7.py and verify SHA above
OPENBLAS_NUM_THREADS=1 python replay.py nov7.py
python flux_reference.py
OPENBLAS_NUM_THREADS=1 python sign_probe.py
OPENBLAS_NUM_THREADS=1 python weak_hop.py nov7.py
```
Python3 NumPy SciPy; exact captured outputs included. Pickup 19:50:44, last executed calculation 19:58:25 (~461s wall proxy); active duration unmetered, ten active minutes not certified, synthesis/publication follow. No padding. No RH or schedule changes. No qualifying breakthrough.