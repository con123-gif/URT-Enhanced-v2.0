# B1/B2 — Collective charged-mode kernel test, frozen Hall bound and colour Gauss singlets
Run 2026-12-12T18:16:24Z. Research candidate, not a validated physical breakthrough. RH untouched.

## Provenance and scope
Read STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, PROGRAMME fdc9292ae1d6697ffff10ac0149c028e0335814f, relevant RESEARCH_STATE and registry, initial allocation 684fe61c3156e679f01bcf4f026477f2d08875a2 and latest located manager crosswalk 73e1e0a942b9e5d71c7c2d85d91e079d204ff632. Prior lane 101201Z blob 4cf2efcbc8c2612738a2c621bb093b1fd548b6c0 and Hall analysis d5381789643f0cc1ae5ba1c87fb6c72afc5ca0e6; sibling D2 e5c159f9a74195120027c251fa24890108167fdd and N1 57f5729fdf4e402f5ae73b447b741db1d41bbd22. P1.4g 26cb92edaaa0b98211dca26aab596cacf38086e7; P1.4h 150d88c47ec9cb2666ae97854da031316db8b06c: integral charge obstruction remains, C12/C13 not selected. Full H64 candidate previously failed original Q2 chronology. Do not rerun these as new discoveries.
Recovered seven specified Dec8 archives and Dec9 report/replay; inspected relevant reports, Q101/Q124/Q125/Q161/v61 and native action; not an exhaustive replay of every archive. Original Q125 source SHA256 3809bcf86f0cecaacbec3e75807801910f259d221be187105eabc426e10fd943 (path research_archive/2026-11-15_q125_native_hidden_charged_join/Q125_NATIVE_WEDGE_CHARGED_COUPLING.py within charged_native). Original NOV7 source SHA256 5577557613a77796a38f8be7f2615feb4714a8494259f5b253cbcaae60f72fcd (native_action/cathedral_constructed_joint_dynamics_2026_11_07.py). Original all-1032-link intertwiner and v61 Ward replay completed. New calculations exclude frozen Delta, measured targets and fitted couplings; historical source replay prints old diagnostic values not used as inputs to the new calculation.

## B1: exact common kernel of fluctuating wedge operators
Use original Q125 J_ij=f_i^T W f_j/2, f_i=(C P_l s_i)^2 componentwise. Extend to common real portal displacement b=C P_linear v, same for every history, with P_linear P_linear^T=P_l. This is an explicit candidate extension, not an assertion that the original dynamical action already generates this displacement ensemble. Keep Q124 Hopf axes and unit transports fixed as background. For X_i=C P_l s_i, F0=X^2,F1=2Xb,F2=b^2, the polynomial coefficients of J(tb) are j0=F0_i W F0_j/2, j1=(F1_i W F0_j+F0_i W F1_j)/2, j2=(F2_i W F0_j+F1_i W F1_j+F0_i W F2_j)/2. Fourth degree vanishes by antisymmetry; cubic may survive. Construct Hermitian H_R=iJ and H_L with forward iJ z_ij and reverse conjugate. If a vector belongs to every kernel, it annihilates all polynomial coefficient operators. Twelve directions C P_l e_a span the permitted b range. Base, first and pure second coefficient stack already has rank 444 in each chirality.

R: exact integer pairs over Q(sqrt5), denominator 2 D^4, D=60. Reduce at p=1009 with sqrt5=244. Full rank modulo p proves characteristic-zero rank. L: independent positive-eigenline charts from exact Q124 Wcoef, axes normalized in 45-digit intervals. Use t=(1+n_z,n_x+i n_y) or (n_x-i n_y,1-n_z), z_ij=sqrt(2/(1+n_i dot n_j)) t_i^*t_j/(||t_i||||t_j||). Select 444 rows via numerical QR; certify all 2060 selected edge entries by interval enclosures. Dyadic candidate and inverse denominator 2^20, exact complex l1 row residual numerator 625053595; inverse norm numerator 3268427; degree 6. Perturbation plus residual numerator 664274719 / 1099511627776 = 0.0006041543374522007 < 1. Neumann lemma certifies invertibility. Floating QR is only a witness selector.
Executed output:
base modular R rank 332; R/L numerical nullities 112/84.
base+first modular R rank 420; numerical nullities 24/24.
base+first+pure second modular R rank 444, numerical Gram minima 52.05848042902506, 55.06011859399209.
Including mixed quadratic terms numerical minima 1079.508758191059, 1075.5361640240474.
Both chiral families have exact zero common kernel. These are coefficient-stack Gram numbers, not physical energies.

## Frozen obstruction and conditional kinetic repair
For fixed displacement, 960 possible outer edges (centre flips have identical f and hence J=0); two components of size 222, maximum matching 204. Bipartite off-diagonal rank bound gives at least 36 nulls per chirality for every frozen displacement. Three seeded generic draws each had 960 nonzero edges and numerical nullities 36/36. Thus zero common kernel does not imply an instantaneous physical mass gap. Average of inverse(E+H^2) has trace at least 36/E per chirality; inverse of average H^2 need not diverge. Operator convexity also orders these inverses.

Constructive conditional joint theorem: let actual source kinetic K>=0 have a unique full-support ground psi0 and positive gap g. Let kappa>0 not selected here and V=kappa H(u)^2 (I+kappa H(u)^2)^(-1). Then 0<=V<=I and V<=kappa H^2. Ground projection P onto psi0 tensor history gives PVP>=m P, m>0, by full support, continuity, finite history dimension and the exact common-kernel result. For psi=p+q with p=P psi, ||V^(1/2)p||^2<=2<V>+2||q||^2, hence m||p||^2<=2<V>+2||q||^2. Consequently K+kappa H^2 >= min(m/2, g m/(m+2)) I: set a=<V>, b=||q||^2 and use ||psi||^2<=2a/m+(1+2/m)b. No states removed. This proves a route to collective gapping if its kinetic and interaction are obtained from the actual joint action; neither K nor kappa is selected by this theorem. Need moving-axis spectator treatment and clock dynamics. Q96 electromagnetic covariance of scalar coefficients with fixed intertwiners is not native source clock-U(1) covariance. No physical mass, charge normalization, current residue or C10/C12/C13 closure.

## Two explicitly conditional static Gaussian ensembles
Use vertex block K_v of native all-five 190 D^2+Cbridge and portal covariance I_ico^T P_linear K_v^+ P_linear^T I_ico. Constants annihilated by portal. Positive-mode real Gaussian exp(-v^T K_v v/2) for one slice versus constant 24-slice configuration (covariance /24). Not full interacting action or physical time. Original vertex block agrees with corresponding original geometry term; full joint Hessian not established.
Eight covariance eigenvalues .30851064 (2), .31154916 (3), .41599908 (3).
For J(z)=J0+L_a z_a+Q_ab z_a z_b+T_abc z_a z_b z_c, symmetric coefficients, standard normal z, set c0=J0+Tr Q, c1=L+3 contract T. Orthogonal Hermite chaos yields E H^2=H(c0)^2+sum H(c1)^2+2 sum_ab H(Q_ab)^2+6 sum_abc H(T_abc)^2 exactly. Numerical evaluation only (not interval magnitudes):
n=1 R min/max 195.67170791200815/1854.8342372020843, trace 392059.7675978926, inverse traces at E=.1,1,10: .7590840271218807,.7572421494711269,.7394655009546136.
n=1 L 197.8815802795477/1846.9040280685979, trace 392059.76759789255; .7556686735128061,.7538458215165851,.7362519791143762.
n=24 R .20036796403610152/436.3930334221186, trace 61306.166380999515; 99.20040174790425,36.833710856601975,10.908402518030773.
n=24 L .20048869470830474/427.89586595895696, trace 61306.16638099947; 96.45901024764498,34.62866226203742,10.310407127019072.
Inverse traces are inverse mean square only. No Maxwell current Hessian or comparison to alpha. Do not identify the two ensembles or either one with a dynamical measure.

## B2: Gauss singlets retain charged constituents
Conditional on declared colour triplet/antitriplet, U(1) charges e=-1,u=2/3,d=-1/3 and CAR, at one site/internal sector let n be multiplicity per generation-inclusive species, excluding neutral, spin and spatial labels. e+/e- each n, u and anti-u each 3n, d and anti-d each 3n. Electromagnetic neutral pair count 19 n^2; imposing SU(3) also yields 3n^2 (electron pair, two mesons). Cubics: udd and conjugate give n^2(n+1) (two d flavors symmetric by CAR and antisymmetric colour epsilon), lepton with mixed meson gives 2n^3. Exact small-n weight-zero and raising-operator modular kernel tests matched analytic singlet counts:
n,k,domain,rank,singlets
1,2,7,4,3
1,3,12,8,4
2,2,28,16,12
2,3,96,68,28
3,2,63,36,27
3,3,324,234,90
For n=3*112=336: 338688 neutral pairs, 113912064 neutral cubics.
n=3*84=252: 190512, 48072528.
n=3*196=588: 1037232, 610238160.
These are conditional internal Fock-space counts, not actual massless composite counts. A local zero-flux singlet survives the corresponding local compact projection, if those are the native canonical constraints. Colour not selected by wedge, which is colour-scalar. Actual local generators, chirality, gravity-quartet coupling and Higgs dynamics remain unproved. No states or factors deleted by fiat.

## Reproduction and manager handoff
Run OPENBLAS_NUM_THREADS=1 python fluct.py /path/to/charged_native; same for left.py; python average.py /path/to/charged_native /path/to/NOV7.py; python singlet.py. Scripts are append-only companions to this report, read back and matched to local blobs:
fluct.py 39abed16ca0a31e2cc7c108a44160333c1f98f35 blob 4f131372f6df304f6371abefdc28677d408c848a
left.py 1835383a5b04be0f435a9ad319d8482e102f146d blob 14bd721e645e0f283a7f3fe93dfadf20d72b6a56
average.py 15be36c21c88768c3f0adb12968c7cb088a7ab1b blob 25dc8924d4432d354a09a3f7961d7007fc926ebb
singlet.py b8bbe2df3c414951758ea300df1ae695255ef8af blob 549cb6e7a9f4c6810e9a7a3363d4ff7b42f0aa0d.
B1-COLLECTIVE-WEDGE: Source Interactions owner, J1/S1 cooperate, Exact Certification checker. Inputs actual joint canonical kinetic, source amplitude/clock, moving axes and conserved current. Next executable test: derive or reject K+kappa H^2 and its spectral gap from original shared action, include moving axes and source relaxation; recompute Ward contact and finite-volume response with C1/N1. Closure requires a positive physical gap and normalized current with controlled truncation, not inverse mean square. B1-FROZEN-HALL: retain exact structural bound for fixed source; independent matching replay. B2-CAR-SINGLET: certify invariant counts, then derive actual canonical Gauss generators and interacting singlet spectrum. B2-4POLY: compare common 190/H64 parity and generating algebra, not replacement geometry. Hopf C10/C12/C13 still requires physically derived odd spectator. Oldest ready item next, avoid repeating static numerical variants. No observed data relevant until observable identified; no independent manager validation.
Actual last calculation approx 18:25:50 UTC; elapsed from run start to last calculation about 566 s, active duration not metered, ten-minute substantive threshold not claimed, remaining time used for proof/checkpoint/publication. No idle padding, schedules unchanged. Full raw logs in private checkpoint.