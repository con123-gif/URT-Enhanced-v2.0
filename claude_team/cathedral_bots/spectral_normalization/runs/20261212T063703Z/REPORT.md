# N1/N2 — conserved closed-winding susceptibility at two stable finite volumes

12 December 2026, Spectral Normalization → Research Manager / Independent Audit / Gauge Pole. Candidate model calculation, not physical gate closure. RH untouched. No experiment, desired coupling, Delta or fitted coefficient inserted into new calculation.

## Provenance and distinction of measures

Read original STATE dd68baf057d534da9f1b36a4f01bb2ca747f2c00, RESEARCH_STATE 3e308e61b16e9b270f3ad036d564d14143ebaafd, PROGRAMME and A–F registry relevant opening sections, allocation 684fe61c3156e679f01bcf4f026477f2d08875a2, manager 061414Z report 645aac83fe58d12d13bb19b18a1a31e577e23ad3, prior N1 053106Z aa924de8e5904efc92ae6e029ff1eae880ebe060, C1 062405Z, 052407Z and 181854Z, J1 060438Z 88b2be50c4ca31c0fd7648e9c7b47902529e7c2c, S1 055908Z ff5e09f3d10e4c5814e8f4b0875505db354c6ac7. All nine designated private inputs materialized; seven principal reports, native charge report/code, excitation PDF opening and replay README consulted, not exhaustive historical replay. Native Q101/Q124/Q125/v61 loaded through Q161 source, same 444 histories, 1032 links, 720 nonzero wedge links, 888 masses incl. 196 zero, 43 numerical groups spread <=5.2e-17. Source provenance: research_archive/2026-11-17_q161_thermodynamic_photon/Q161_THERMODYNAMIC_PHOTON_NATIVE_CERT.py and its original imports; prior N1 SHA256 provenance retained. New tests use inherited diagnostic kappa=1/256 (NOT selected), q,c=(1,6),(2/3,18),(1/3,18), r=355508034923519/10^15, M=790940592107124/10^15, normalized compact Haar period 6pi, AP temporal/P spatial. Factorized Q161 determinant S=-sum c/2 Tr log(K_q²+m²) includes original vertex/history spectrum, NOT interacting NOV7/J1 dynamical history path integration. No independent scale, no spectral sample reweighting, no 1/64 divisor. Manager 600-cell local bridge does not yet identify a physical charged map to this measure.

## 1. Exact flat winding reduction and controlled quadrature

Use spatial extent ns=2, nt=4,8,12,16,24,32 multiples of 2ns. For each of eight temporal steps D_b=(1,b), b in {0,-1}³, alternate D_b,D_comp with sum (2,-1,-1,-1). Closed after nt steps, physical coframe static displacement (nt,0,0,0). All integer rows C satisfy CG=0 exactly; charge-one W=exp(i C A), not a shift of the entire integration variable. On flat A_l=D_l dot a, phi=nt(a0-sum_i ai/2). W=exp(i phi). Compact toron period 6pi.

At fixed spatial toron a, spatial p=2pi j/ns+q a, s=3r+1-M-r sum cos(p_i), z=|prod cos(p_i/2)|. Native symbol K²=E² I4 and E²+m²=A-B cos(p0+phase) with A=s²+sum sin² p+z²+m², B=2sz. Set lambda=(A+sqrt(A²-B²))/2, u=B/(A+sqrt(A²-B²)); A-B cos t=lambda(1-u exp(it))(1-u exp(-it)). AP temporal product exactly lambda^nt(1+2u^nt cos(q phi)+u^(2nt)); momentum-dependent spatial phase cancels because nt/(2ns) integer and nt even. Thus restricted normalized density f(phi) proportional product (1+2R cos(q phi)+R²)^(2cw), R=u^nt, w mass multiplicities. It is positive Laurent polynomial in exp(i phi/3) with nonnegative coefficients, degree <=1022976 for ns2. Maximum exactly at phi=0 modulo 6pi when fractional-charge factors nonzero. It tends uniformly to constant at nt→∞ on fixed spatial toron. This is winding suppression with temporal extent, not RG running or a photon mass.

Exact ratio proof in exact_bound.py: u<U iff s² z²(1+U²)² < A² U² for U in (0,1), since A> B>=0. Check rational Q(sqrt2) signs by squaring rational coefficients, all eight patterns of cos p=±1, cos p=0 and all eight of ±sqrt2/2. Bound U=.21 for axes; .18 for quarter/eighth patterns; m²>=0 only increases A. At theta/pi? Here theta denotes **per-link** ai/pi: 0 and 1.5 charts use .21, .75 stable chart uses .18. Exact squared inequality min positive (display) .0003934042490536388, .5148933280143096, .005438773591365536. In all charts coefficientwise finite product allows alias-free exact moments by sufficiently large N; smaller N rigorously bounded: for Laurent coefficients a_n>=0, a0>=1, alias of harmonic ell<=6 bounded by 2 exp[-h(N-ell)] f(exp(h)); log f(exp h)<=2 sum c*888*8*U^nt*(exp(3qh)+exp(-3qh)). With h=.5 and N16384, log bound <=-4751 for U=.21 and <=-6333 for U=.18 at nt4, even smaller at nt>=8 (round bounds conservatively; exact sign check and inequality, numerical evaluations not outward-rounded). Ratio normalization adds numerator and denominator errors. This controls exact-arithmetic quadrature alias of W moments, NOT native mass arithmetic, roundoff, or full-Haar truncation. Stable code used loose U=.3; tightened independently by exact_bound.py. Uniform convergence follows |log f| <=4 sum c*w*(-log(1-R)).

Score J=S' and total determinant contact H=S''; for normalized circle exact integration by parts gives E J=0, E H=Var J, Cov(sin phi,J)=E cos phi. Separate external source log E exp(h sin phi) curvature is Var sin phi. Do not equate shift cancellation with vanishing Coulomb response. Direct native 4x4 momentum symbol agrees reduced action <=7.5e-9 absolute. Grids 16384/32768 compared, floating point only. Selected actual results at 32768:
|ai/pi|nt|E cos phi|Var sin phi|E H|Var J|connected W|
|---|---:|---:|---:|---:|---:|---:|
|0|4|.9953384738501138|.009257943245193804|107.01091312147335|107.01091312147398|.009301322473726392|
|0|8|.05221855361840433|.49922037374259876|.020149426078318586|.020149426078318607|.9972732226580018|
|1.5|4|.9931256956128797|.013607148485437249|72.48437861646941|72.48437861646985|.013701352713433868|
|1.5|8|.000819352342372228|.4998748215223858|.011651735826186994|.011651735826186988|.999999328661739|
|.75|4|.9928977866778752|.014053328781346922|70.15059607404685|70.15059607404717|.014153985210176634|
|.75|8|.012650515690148169|.499959991833956|.0006397901649360437|.0006397901649360419|.9998399644527733|

## 2. Independent stable saddle search; incorrect initial chart retained

First runs interpreted toron as per-link 1.5pi, rejected almost all HMC: nt4 1/180, nt8 0/120; retry step .0004 nt4 170/500 with large drifting action, nt8 10/240; neither mixed. Do not use their correlators. Alternative action-only 27 deterministic spatial starts Powell minimization restricted to flat phi=0 gives same flat minimum ai=3pi/4 for nt4 and 8. Full translation-invariant Fourier Hessian blocks (not just toron restriction) evaluated and gauge direction removed for k!=0. nt4 at 3pi/4 action -3203676.9602096006, transverse min 4.395188395311976 max 13484.630810041981, 0 negatives; nt8 action -6406959.3877101 min .004391994623532014 max 13493.721804504976, 0 negatives. At wrong 1.5pi chart min -15143.340106252628 and -15145.06663722601, 48 and 96 negatives. Exact source full gradient at stable flat points numerical norms 2.3417228133717576e-11 and 2.3806255872414095e-11. Fourier Ward absolute <=1.56e-11. This is local numerical stability, not global-minimum proof or C1 interval certificate.

Independent toron derivative using spectral divided difference f[E_i,E_j]=c sum_m (E_i E_j-m²)/[(E_i²+m²)(E_j²+m²)]. Direct contact term and internal determinant pair term separately: nt4 flat 3314.126705636916 and -3243.6328752788095, sum 70.4938303581066; nt8 1650.1764985301907 and -1650.1413625683872, sum .035135961803462123. At perturbed A (seeded .03 noise), H=70.79520793357506 and .035472833215635546. Central gradient difference h=1e-4 gives 70.79520785379323 and .035472828883165164. Distinguish determinant pair term from connected ensemble covariance of total score. This supplies stable matched volumes and a separately reproduced contact derivative.

## 3. Full compact HMC, physical winding rather than open-link shift

All 352 or 704 links, same normalized Q161 determinant. HMC h=.0025, 12..14 steps, Gaussian momenta and MH, symmetric uniform toron translation every fourth step and Gaussian .15 rad on alternate even steps, same MH (unit Jacobian); no physical parameter fitted. nt4 two seeds 301,303, 300 trajectories each, 292/300 and 297/300 accepted, toron 45/150 and 49/150. nt8 seed302 172/180, toron88/90; seed304 starts phi=pi, 94/100, toron49/50. Retain last 3/4 each, nt4 450, nt8 210. Nonflat full gauge variables vary; not a proof of global sector mixing. Score v=(D_l,0 temporal indicator)/nt, derivative of winding is exactly i W. Haar toron translation leaves full Z invariant, E J=0, E H=Var J and Cov(Im P,J)=E Re P, Cov(Re P,J)=-E Im P for P mean of loops. H computed from central difference of analytic gradient at 1e-4; check independent derivatives above. Same normalized measure yields separate connected charge-one Wilson observables. These are source-shift Ward identities, not identity of physical external matter current and score.

Each spatial x at t=0 average eight W paths to P_x. Define F_m=Vs^-1/2 sum_x exp(-2pi i m dot x/ns) P_x. Linearized geometric cochain norm² nt/8 all m exactly (each temporal link used once for each spatial position/starting direction, phases unit modulus). Fourier current conservation C G=0. Nonzero m=(1,0,0) fixed spatial momentum pi at both temporal extents. Report R=connected variance/||cochain||², not division by arbitrary action normalization. Define C_d=Vs^-1 sum_m exp(ik dot d) E|F_m|², equals translated P_x P_(x+d)*, and dimensionless diagnostic -log(C_d/C_0)/nt; not physical Coulomb energy unless continuum, transfer, self-energy and clock identification established.

|quantity|nt4 estimate ± block jackknife SE|nt8 estimate ± block jackknife SE|
|---|---|---|
|E Re P|.9841178869571728 ± .0014032747790143545|-.11821075672362845 ± .11908378644152796|
|E Im P|.009258466143354457 ± .015675862826850077|.044920965287395545 ± .08949645292987976|
|connected P|.011267689923174617 ± .0024477626886601675|.9408387726797632 ± .027667997620724475|
|E J|.8058699818668768 ± 1.098675690981094|-.00003731111864682536 ± .0035746233585457424|
|E H|69.87981941952806 ± .07851563361276628|-.001997816363183017 ± .00325764786999882|
|Var J|55.30842487964065 ± 12.050255508466934|.0006816524001030502 ± .00005450821685324221|
|Var J-E H|-14.571394539887415 ±12.119452030223055|.002679468763286067 ± .0032702659819711087|
|cross Im Ward residual|-.1983662563148566 ± .17187889562322464|.13177137123846752 ± .11911858793520212|
|cross Re Ward residual|-.023711836984716583 ± .01430591712358182|.04589715129983032 ± .08977812840252364|
|raw F100 power|.003252928602947878 ± .0006047328917308167|.003863285029306956 ± .000825324476726065|
|connected F100|.002979210097000726 ± .0005056961074030986|.0037949058341710286 ± .0008097875952278242|
|C0|.9820236324546083 ± .00044957292483701825|.9620390102960715 ± .0014801976158239124|
|C100|.9799467860856246 ± .0004807156204089826|.957846621165532 ± .0014946331987024458|
|negative log ratio|.002117103423254482 ± .00016619425578941755|.004367339101367554 ± .0004243649229221095|

R4=.005958420194001452, R8=.0037949058341710286 (raw .006505857205895756,.003863285029306956). Free-energy difference per tick .0005292758558136205,.0005459173876709442. 15-sample block jackknife descriptive, not certified sampling error. Chains disagree: nt4 VarJ 32.99308031298481 vs75.24269226053586; nt8 E ReP -.20217143554192332 vs .03291846514930241. The negative nt8 contact estimate is noisy, exact E H nonnegative, and cross-Ward residuals not precision-certified. Substantial toron delocalization with nt8 is consistent with analytic restricted calculation, but no global mixing or proof of dynamical screening scale. Temporal volume doubling, same high spatial k, is NOT two physical RG scales. Full interacting gauge integration here includes gauge fluctuations of factorized determinant, not joint native history/vertex dynamics. No claims of physical alpha, matter thresholds, weak/strong scheme or physical result.

## 4. Scope, manager register and replay

Graph identity 15 Tr L_face^+=137 remains geometric with factor not physically derived; frozen polynomial 137+(17572/1215)Delta-(9/65)Delta² requires population and functional derivation; posted Pure expression 137+delta_e²/pi²+3/(64phi)+1/(79phi²) is distinct. Neither used as target or comparison divisor. Previous Gaussian native Wilson alpha inverse ~8721.59 scope retained. No unreviewed promotion.

N1-WINDING owner Spectral Normalization, checker Independent Audit, dependencies C1 global orbit weights/stable saddle, B1 charge-one native conserved chronological map, J1 common measure and clock/coframe. Next executable: Rao-Blackwell integrate collective temporal holonomy conditional on nonflat background, e.g. seam low-rank determinant and exact positive weighted derivatives; use independent starts spanning spatial flux sectors with controlled weights, compare contact cancellation and separate charge-one Fourier/static source. Closure full normalized connected response with sector/truncation bounds plus conserved source and common physical low-momentum pole. N2: increase spatial ns with nt multiple 2ns, matched small physical momenta and beta/volume; renormalization prescription and thresholds must follow selected B2 gauge embedding. No empirical comparison before a physical prediction. Manager independent audit requested; no notification candidate. RH/schedules unchanged.

Replay archive: decode REPLAY.b64 (10068 bytes base64, Git blob bcdf2a9997a989630df827e31f3a60dbefe0e094, commit 4696cf4efccb3ce49ad1bdd818acba69a2fe90ab verified read-back), SHA256 77c0454a497af39836ed04eb3bb0ad84d68812ba96c292aa8287763d9097004e, tar xzf. Python NumPy/SciPy/SymPy, OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1. From extracted dir set SRC to absolute path of original Q161 source in repository, then:
    python -u flat.py "$SRC"
    python -u flat_stable.py "$SRC"
    python exact_bound.py
    python -u saddle.py "$SRC"
    python -u winding_initial.py "$SRC" 4 2 180 101
    python -u winding_initial.py "$SRC" 8 2 120 102
    python -u winding_retry.py "$SRC" 4 2 500 201
    python -u winding_retry.py "$SRC" 8 2 240 202
    python -u winding.py "$SRC" 4 2 300 301 .75
    python -u winding.py "$SRC" 4 2 300 303 .75
    python -u winding.py "$SRC" 8 2 180 302 .75
    python -u winding_second.py "$SRC" 8 2 100 304 .75
    python -u contact.py "$SRC" 4 2 0 401 .75
    python -u contact.py "$SRC" 8 2 0 402 .75
    python summary.py
All completed. Last digits and trajectories can depend on BLAS. Private checkpoint retains raw chains and logs. Wall from 06:37:03 to final calculation 06:55:24 includes source retrieval, proof, code, overlapping actual compute and publication; production HMC compute 44.076,44.584,153.470,82.713 seconds, earlier failed attempts retained. Ten-minute wall active research exceeded; precise active CPU allocation/80% not metered, no idle padding. No physical breakthrough validated by manager.
