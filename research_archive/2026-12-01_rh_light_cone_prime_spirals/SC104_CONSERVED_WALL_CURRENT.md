# SC104 — local wall reshaping versus conserved inter-wall transport
2026-12-06. Spiral Computation lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identities; P1/G1 remain open.

Preflight: AGENTS.md, excerpts of docs/RESEARCH_STATE.md, RESEARCH_LOG.md, RESEARCH_PROTOCOL.md, CONTINUITY_PROTOCOL.md; latest unrelated Cathedral CI summary 2026-12-06 01:03:55Z (18083de, run 47588908928); SC103 commit a161fc4eab29c86f00791052c1fe137b5529c348, including stationary algorithm and extensive translation inertia; current BOARD tail M102 blob 511cd52fc69fb3382e40ff7f63f4a592fe9c9ed5. The user redirects this lane to independent physical tests; no Cathedral gates, old archives, registry, workflows or shared board edits. Full historical transcripts and all peer records not recovered; SC103 dynamic receipt not independently replayed. No CI claim for SC104.

## Exact constrained current calculation (new relative to SC103)
Same periodic even-N reciprocal strain Hamiltonian, dimensionless J=A=c=1, g=.5, u=.5, v=0 in experiment, separate actions N A/2. Use positive real reference amplitudes a_j,b_j and relaxed strain e_j=-g S_j/c, S=a²-b². The exact wave action current for branch a is j_j=2 J a_j a_(j+1) sin(theta_(j+1)-theta_j), with density derivative r_j=j_(j-1)-j_j. This follows directly from i psi_dot=J(2psi-psi_next-psi_prev)+real onsite potential times psi. Density derivative sums to zero. The mechanical strain derivative is Dp, unit mechanical mass, so imposing the instantaneous relaxed-strain tangent Dp=-g(r_a-r_b)/c selects a unique zero-mean p. This is a preparation constraint, not an identity for arbitrary autonomous dynamics.

At infinitesimal phase, define w_j=2J a_j a_(j+1)>0; for prescribed rate r, take any f satisfying r_j=f_(j-1)-f_j. All compatible currents are q=f+C. In the zero-winding tangent space the phase increments are q/w with sum zero; C=-sum(f/w)/sum(1/w). This is also the unique minimizer of phase cost W_a=1/2 sum q²/w over constants. This cost is the quadratic expansion of exact excess hopping energy sum w_j(1-cos(delta theta_j)). Thus branch conservation imposes a separate transport penalty, not just mechanical inertia. For two branches the mechanical cost M=1/2 (g/c)^2 sum[(q_a-q_b)-mean(q_a-q_b)]², unaffected by additive currents. Here M is an energy for prescribed unit rate, not the inertia symbol M of SC103. Units: with dimensionless action and hbar=1, J is inverse time, q is action/time; physical phase energy restores hbar, and mechanical cost restores mass with p as velocity. No assertion of physical units for the candidate RH mapping.

Transport control: f_a=1 on first N/2 edges and zero elsewhere; f_b=1 on complementary edges. There is a unit source and sink at the two walls, opposite for each branch, and each branch action is conserved. For any constant C, sum |f+C| >= N/2. Also sum w<=2J sum a²=JNA by 2xy<=x²+y². Cauchy-Schwarz gives W_a >= N/(8JA), likewise W_b; combined W >= N/(4JA). Mechanical M=(g/c)^2 N/2 exactly. Therefore prescribed inter-wall transport at rate lambda has quadratic cost at least lambda² N[(g/c)^2/2+1/(4JA)]. A fixed energy budget forces lambda=O(N^-1/2) in this tangent class, independently of stationarity or a golden phase. This is a sharper model-specific obstruction than rigid mechanical translation alone; the wave part follows separate conserved action even without mechanical adiabaticity. No bound asserted for arbitrary nonlinear large phase windings or non-relaxed mechanical motion.

Local reshaping control: f_a=1 on edge N-1 only, f_b=-f_a. Then M=2(g/c)^2(1-1/N), bounded, and W <= (1/2)(1/w_a+1/w_b) at the shared edge by the minimizing property. Whenever wall edge amplitudes remain bounded away from zero, this is size-independent. This construction creates a density dipole at a single wall, with zero integral across that wall separately for each branch; it does NOT demonstrate net wall translation or a localized normal mode. More generally, for disjoint source regions separated by long intervals of L1 and L2 edges with no spin-rate sources, the current difference is constant on each interval and the constants differ by the integrated spin rate Q of one source region. Minimizing over the overall constant, the mechanical cost is at least (g/c)^2 Q² L1 L2/[2(L1+L2)]. A truly uncompensated local wall displacement carries a nonzero local integrated rate; if compensated far away it necessarily excites an extensive relaxed-strain tangent. Local compensated shape fluctuations can evade that cost. This is a discriminator for a laboratory two-component wave/elastic ring: measure branch-resolved current and strain velocity under a prepared phase impulse, compare inter-wall transfer vs a wall-local dipole at fixed incremental energy, vary circumference while keeping wall thickness fixed. Distinguish local density rate from center motion. In nonadiabatic motion measure strain lag separately.

## Executed certificate
Two JS sandbox executions of 32 preparations each (four N, eight controls), each with finite-phase and half-amplitude evaluations; final receipt below. Real-amplitude stationary candidates recomputed with SC103 projected descent. Positive but exponentially small tails are numerical candidates, not certified global minima; weighted centering uses smallest w as reference to avoid catastrophic cancellation. Golden and sqrt(2) quadratic-index phases, two seeded random controls and two power-law amplitude controls are local current profiles on five edges, not physically equivalent translations. No arithmetic spectrum or zeta input. Matched quadratic preparation energy 1e-4, finite phase exact sine currents and hopping excess energy checked; not exact equality of finite energies (relative mismatch measured). Exact autonomous instantaneous density derivative evaluated through continuity, no integration of time evolution in this cycle. Rates are initial L2 density-rate, not wall velocity, no temporal spectrum or inference of nonlinear long-time stability. No golden superiority: non-golden and at least one random and power control exceed golden rate at all N, but profiles differ so not a universal ranking. Controls have equal current-template L2 within the five-edge class, not equal density-rate norm. No statistical confidence claim from two seeds.

Transport W 9.78453488 -> 66.40971319, M 4 -> 32, rate .00538683 -> .00201609 (N 32 -> 256). Local W 1.74545095 -> 2.02270155, M .484375 -> .498046875, rate .01339321 -> .01259660. Max relative mismatch from nominal finite energy 0.0004339719892570981, max scaled density-rate deviation 0.0006181593089423787, max phase cycle residual 3.372174580544216e-14, max mechanical tangent residual 2.220446049250313e-16. All programmed guards satisfied both executions. No fitted parameters. This is a model-specific consequence of current conservation, not a fundamental physical discovery or decisive broad falsification. No routine user notification.

Full final execution receipt:
~~~json
[
  {
    "N": 32,
    "kind": "transport",
    "seed": 1,
    "res": 1.9042260823720625e-11,
    "W": 9.784534883901527,
    "M": 4,
    "rate": 0.005386825619145685,
    "energyRel": -7.076016982354716e-7,
    "rateError": 0.0000036817869636385225,
    "halfRateError": 9.204475035495818e-7,
    "cycle": 3.3306690738754696e-15,
    "constraintErr": 0,
    "eps": 0.002693419137690103
  },
  {
    "N": 32,
    "kind": "local",
    "seed": 1,
    "res": 1.9042260823720625e-11,
    "W": 1.7454509531088107,
    "M": 0.484375,
    "rate": 0.013393208302627291,
    "energyRel": -0.000018804817734086043,
    "rateError": 0.000022770667330473948,
    "halfRateError": 0.000005692695999703901,
    "cycle": 4.440892098500626e-16,
    "constraintErr": 0,
    "eps": 0.006696756640931309
  },
  {
    "N": 32,
    "kind": "golden",
    "seed": 217083232,
    "res": 1.9042260823720625e-11,
    "W": 9.035597095468663,
    "M": 0.4674788615591442,
    "rate": 0.0063151834970741035,
    "energyRel": -0.0004339719892570981,
    "rateError": 0.0006181593089423787,
    "halfRateError": 0.00015458124100420356,
    "cycle": 2.4424906541753444e-15,
    "constraintErr": 0,
    "eps": 0.003243903301583749
  },
  {
    "N": 32,
    "kind": "non-golden",
    "seed": 217083232,
    "res": 1.9042260823720625e-11,
    "W": 7.652928970504197,
    "M": 0.476142392541719,
    "rate": 0.007045776274611894,
    "energyRel": -0.00034970833470682194,
    "rateError": 0.0004668514774509025,
    "halfRateError": 0.00011674181269977213,
    "cycle": 7.66053886991358e-15,
    "constraintErr": 1.1102230246251565e-16,
    "eps": 0.0035073534359506835
  },
  {
    "N": 32,
    "kind": "random",
    "seed": 2991737547,
    "res": 1.9042260823720625e-11,
    "W": 6.141649085232511,
    "M": 0.4959816437381367,
    "rate": 0.009162841344306307,
    "energyRel": -0.00011126213549328412,
    "rateError": 0.0001777550634700642,
    "halfRateError": 0.00004444098237077476,
    "cycle": 1.1102230246251565e-15,
    "constraintErr": 2.220446049250313e-16,
    "eps": 0.003881445174924226
  },
  {
    "N": 32,
    "kind": "random",
    "seed": 1559221032,
    "res": 1.9042260823720625e-11,
    "W": 12.5590928875423,
    "M": 0.47112745563253433,
    "rate": 0.0040431998719325825,
    "energyRel": -0.0003629594523397728,
    "rateError": 0.0005775658349896906,
    "halfRateError": 0.00014442671860603884,
    "cycle": 4.718447854656915e-15,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.0027702828925853036
  },
  {
    "N": 32,
    "kind": "power",
    "seed": 2991737547,
    "res": 1.9042260823720625e-11,
    "W": 4.51335603321606,
    "M": 0.4946764472628893,
    "rate": 0.010547490260685622,
    "energyRel": -0.0000637784370614014,
    "rateError": 0.00012974671031407148,
    "halfRateError": 0.00003243791098861415,
    "cycle": 7.216449660063518e-16,
    "constraintErr": 2.7755575615628914e-17,
    "eps": 0.004468548042920593
  },
  {
    "N": 32,
    "kind": "power",
    "seed": 1559221032,
    "res": 1.9042260823720625e-11,
    "W": 7.722570017229281,
    "M": 0.47646774688248184,
    "rate": 0.006739057841597017,
    "energyRel": -0.00020944609810080728,
    "rateError": 0.00027910848011986067,
    "halfRateError": 0.00006978936393958746,
    "cycle": 6.661338147750939e-15,
    "constraintErr": 1.1102230246251565e-16,
    "eps": 0.003492356391606709
  },
  {
    "N": 64,
    "kind": "transport",
    "seed": 1,
    "res": 1.9197490819244933e-11,
    "W": 18.12278253173033,
    "M": 8,
    "rate": 0.00391308817726476,
    "energyRel": -3.089860027838398e-7,
    "rateError": 0.0000022995502935163614,
    "halfRateError": 5.748878707523275e-7,
    "cycle": 2.375877272697835e-14,
    "constraintErr": 0,
    "eps": 0.001956546988980636
  },
  {
    "N": 64,
    "kind": "local",
    "seed": 1,
    "res": 1.9197490819244933e-11,
    "W": 1.8984840447607185,
    "M": 0.4921875,
    "rate": 0.012934782394962874,
    "energyRel": -0.000020322997926092157,
    "rateError": 0.00002512693211764727,
    "halfRateError": 0.000006281768544003086,
    "cycle": 1.1102230246251565e-15,
    "constraintErr": 0,
    "eps": 0.006467553707264407
  },
  {
    "N": 64,
    "kind": "golden",
    "seed": 217083232,
    "res": 1.9197490819244933e-11,
    "W": 8.548409504196947,
    "M": 0.4837394307795721,
    "rate": 0.006477893801470084,
    "energyRel": -0.000368438137319238,
    "rateError": 0.0005451370801036193,
    "halfRateError": 0.00013631615678666442,
    "cycle": 1.554312234475219e-14,
    "constraintErr": 0,
    "eps": 0.003327395729432903
  },
  {
    "N": 64,
    "kind": "non-golden",
    "seed": 217083232,
    "res": 1.9197490819244933e-11,
    "W": 7.309537402463682,
    "M": 0.4880711962708594,
    "rate": 0.0071940157503080585,
    "energyRel": -0.00029263669251877733,
    "rateError": 0.0004065351414990759,
    "halfRateError": 0.00010165570138753743,
    "cycle": 2.4646951146678475e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.0035811233804206193
  },
  {
    "N": 64,
    "kind": "random",
    "seed": 2991737547,
    "res": 1.9197490819244933e-11,
    "W": 6.026704469649874,
    "M": 0.49799082186906984,
    "rate": 0.009241804839002145,
    "energyRel": -0.00010091967937775337,
    "rateError": 0.0001741300126354428,
    "halfRateError": 0.000043534588203275604,
    "cycle": 1.3211653993039363e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.003914892874541573
  },
  {
    "N": 64,
    "kind": "random",
    "seed": 1559221032,
    "res": 1.9197490819244933e-11,
    "W": 11.83231012614964,
    "M": 0.4855637278162678,
    "rate": 0.004158503320571182,
    "energyRel": -0.0003168535870166078,
    "rateError": 0.0005104396753820017,
    "halfRateError": 0.00012763741765542402,
    "cycle": 1.7208456881689926e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.002849260280193566
  },
  {
    "N": 64,
    "kind": "power",
    "seed": 2991737547,
    "res": 1.9197490819244933e-11,
    "W": 4.521595898383389,
    "M": 0.4973382236314439,
    "rate": 0.010536034435768182,
    "energyRel": -0.00005840546783841827,
    "rateError": 0.00012617108895085494,
    "halfRateError": 0.00003154389624171472,
    "cycle": 4.773959005888173e-15,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.004463692331551859
  },
  {
    "N": 64,
    "kind": "power",
    "seed": 1559221032,
    "res": 1.9197490819244933e-11,
    "W": 7.430443626929487,
    "M": 0.4882338734412393,
    "rate": 0.006857322855804922,
    "energyRel": -0.00017909061820930994,
    "rateError": 0.00024151966867058672,
    "halfRateError": 0.000060389070560440405,
    "cycle": 1.199040866595169e-14,
    "constraintErr": 1.1102230246251565e-16,
    "eps": 0.003553641982594276
  },
  {
    "N": 128,
    "kind": "transport",
    "seed": 1,
    "res": 1.9503780535057302e-11,
    "W": 34.310588563102264,
    "M": 16,
    "rate": 0.0028196806959565374,
    "energyRel": -1.2920305003660815e-7,
    "rateError": 0.000001299197288862075,
    "halfRateError": 3.247994171395874e-7,
    "cycle": 3.552713678800501e-15,
    "constraintErr": 0,
    "eps": 0.0014098415348058246
  },
  {
    "N": 128,
    "kind": "local",
    "seed": 1,
    "res": 1.9503780535057302e-11,
    "W": 1.9803546005669852,
    "M": 0.49609375,
    "rate": 0.012708780987665291,
    "energyRel": -0.000021127784879282352,
    "rateError": 0.0000263938023012944,
    "halfRateError": 0.000006598489761366899,
    "cycle": 6.661338147750939e-16,
    "constraintErr": 0,
    "eps": 0.006354558214785879
  },
  {
    "N": 128,
    "kind": "golden",
    "seed": 217083232,
    "res": 1.9503780535057302e-11,
    "W": 8.339348302927172,
    "M": 0.49186971538978264,
    "rate": 0.006551249935244002,
    "energyRel": -0.00033920246987939606,
    "rateError": 0.0005120923871420047,
    "halfRateError": 0.00012805109044722318,
    "cycle": 7.771561172376096e-15,
    "constraintErr": 0,
    "eps": 0.0033650358606134244
  },
  {
    "N": 128,
    "kind": "non-golden",
    "seed": 217083232,
    "res": 1.9503780535057302e-11,
    "W": 7.1635485254606355,
    "M": 0.49403559813542636,
    "rate": 0.007259512357062434,
    "energyRel": -0.00026745116302406835,
    "rateError": 0.00037919524579771435,
    "halfRateError": 0.00009481787831577826,
    "cycle": 4.440892098500626e-16,
    "constraintErr": 2.220446049250313e-16,
    "eps": 0.0036137167750618015
  },
  {
    "N": 128,
    "kind": "random",
    "seed": 2991737547,
    "res": 1.9503780535057302e-11,
    "W": 5.984711875962782,
    "M": 0.498995410934535,
    "rate": 0.009270972321278678,
    "energyRel": -0.00009644049741563965,
    "rateError": 0.00017255502812330015,
    "halfRateError": 0.0000431407834005082,
    "cycle": 6.661338147750939e-16,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.003927247754097381
  },
  {
    "N": 128,
    "kind": "random",
    "seed": 1559221032,
    "res": 1.9503780535057302e-11,
    "W": 11.509603286109877,
    "M": 0.49278186390813217,
    "rate": 0.004212819802162259,
    "energyRel": -0.0002962848246319538,
    "rateError": 0.00047985147473883494,
    "halfRateError": 0.00011998716991190594,
    "cycle": 5.218048215738236e-15,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.0028864644997487563
  },
  {
    "N": 128,
    "kind": "power",
    "seed": 2991737547,
    "res": 1.9503780535057302e-11,
    "W": 4.536374345546069,
    "M": 0.49866911181572193,
    "rate": 0.01051916813582546,
    "energyRel": -0.0000560853124513816,
    "rateError": 0.00012464556190772136,
    "halfRateError": 0.00003116246688295021,
    "cycle": 3.3306690738754696e-15,
    "constraintErr": 0,
    "eps": 0.004456545945910838
  },
  {
    "N": 128,
    "kind": "power",
    "seed": 1559221032,
    "res": 1.9503780535057302e-11,
    "W": 7.306954274269705,
    "M": 0.4941169367206179,
    "rate": 0.006908820820630365,
    "energyRel": -0.0001658435768536748,
    "rateError": 0.00022456590551883648,
    "halfRateError": 0.00005614938965126104,
    "cycle": 5.329070518200751e-15,
    "constraintErr": 1.1102230246251565e-16,
    "eps": 0.0035803285268896988
  },
  {
    "N": 256,
    "kind": "transport",
    "seed": 1,
    "res": 1.9100478143574406e-11,
    "W": 66.40971319056095,
    "M": 32,
    "rate": 0.0020160941856571324,
    "energyRel": -5.534510272298121e-8,
    "rateError": 6.929059793714387e-7,
    "halfRateError": 1.732265219045459e-7,
    "cycle": 3.372174580544216e-14,
    "constraintErr": 0,
    "eps": 0.00100804754657469
  },
  {
    "N": 256,
    "kind": "local",
    "seed": 1,
    "res": 1.9100478143574406e-11,
    "W": 2.022701552774361,
    "M": 0.498046875,
    "rate": 0.01259660453318811,
    "energyRel": -0.000021542249966866045,
    "rateError": 0.00002705075157027892,
    "halfRateError": 0.0000067627290536442786,
    "cycle": 4.440892098500626e-16,
    "constraintErr": 0,
    "eps": 0.006298472645012847
  },
  {
    "N": 256,
    "kind": "golden",
    "seed": 217083232,
    "res": 1.9100478143574406e-11,
    "W": 8.245110771321649,
    "M": 0.49593485769489476,
    "rate": 0.006584990554453311,
    "energyRel": -0.00032564972365212164,
    "rateError": 0.0004966755853964555,
    "halfRateError": 0.00012419516022044164,
    "cycle": 1.3766765505351941e-14,
    "constraintErr": 0,
    "eps": 0.0033823481362011435
  },
  {
    "N": 256,
    "kind": "non-golden",
    "seed": 217083232,
    "res": 1.9100478143574406e-11,
    "W": 7.098878970281813,
    "M": 0.4970177990677096,
    "rate": 0.007288940046272319,
    "energyRel": -0.00025585311709641623,
    "rateError": 0.00036646743034557394,
    "halfRateError": 0.00009163466573725021,
    "cycle": 1.0658141036401503e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.0036283608565713574
  },
  {
    "N": 256,
    "kind": "random",
    "seed": 2991737547,
    "res": 1.9100478143574406e-11,
    "W": 5.968470313962708,
    "M": 0.499497705467271,
    "rate": 0.00928224613476761,
    "energyRel": -0.00009440080454803379,
    "rateError": 0.00017185342523107217,
    "halfRateError": 0.00004296535568326654,
    "cycle": 1.7708057242771247e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.003932023167697553
  },
  {
    "N": 256,
    "kind": "random",
    "seed": 1559221032,
    "res": 1.9100478143574406e-11,
    "W": 11.361664672658895,
    "M": 0.49639093195406625,
    "rate": 0.004238388077777421,
    "energyRel": -0.0002867902543118861,
    "rateError": 0.00046560781333793155,
    "halfRateError": 0.00011642483302598539,
    "cycle": 1.7763568394002505e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.002903977577695799
  },
  {
    "N": 256,
    "kind": "power",
    "seed": 2991737547,
    "res": 1.9100478143574406e-11,
    "W": 4.546908731378556,
    "M": 0.4993345559078575,
    "rate": 0.010507489038002926,
    "energyRel": -0.000055026511664668654,
    "rateError": 0.0001239651371642836,
    "halfRateError": 0.00003099233893189002,
    "cycle": 1.0436096431476471e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.004451597682514809
  },
  {
    "N": 256,
    "kind": "power",
    "seed": 1559221032,
    "res": 1.9100478143574406e-11,
    "W": 7.252569452365965,
    "M": 0.4970584683603125,
    "rate": 0.006931714681170136,
    "energyRel": -0.00015978979193509435,
    "rateError": 0.00021670849419702654,
    "halfRateError": 0.000054184492680298124,
    "cycle": 1.1102230246251565e-14,
    "constraintErr": 5.551115123125783e-17,
    "eps": 0.003592192272557086
  }
]
~~~

Replay in JavaScript:
~~~javascript
function certificate(){
const J=1,A=1,c=1,g=.5,u=.5,v=0,d=g*g/c-v,phi=(1+Math.sqrt(5))/2;
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
function norm(a,target){let z=Math.sqrt(target/dot(a,a));for(let j=0;j<a.length;j++)a[j]*=z;}
function stationary(N){
let a=Float64Array.from({length:N},(_,j)=>Math.sqrt((1+Math.tanh(N*Math.sin(2*Math.PI*(j+.5)/N)/(2*Math.PI*1.5)))/2)),b=a.map((_,j)=>a[(j+N/2)%N]),fa=a.slice(),fb=b.slice(),mu=0,nu=0,res=0,it=0;
norm(a,N/2);norm(b,N/2);
for(it=0;it<100000;it++){
for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,n=a[j]**2+b[j]**2,s=a[j]**2-b[j]**2;fa[j]=J*(2*a[j]-a[k]-a[l])+(u*n-d*s)*a[j];fb[j]=J*(2*b[j]-b[k]-b[l])+(u*n+d*s)*b[j];}
mu=dot(a,fa)/(N/2);nu=dot(b,fb)/(N/2);res=0;
for(let j=0;j<N;j++){fa[j]-=mu*a[j];fb[j]-=nu*b[j];res=Math.max(res,Math.abs(fa[j]),Math.abs(fb[j]));}
if(res<2e-11)break;
for(let j=0;j<N;j++){a[j]-=.12*fa[j];b[j]-=.12*fb[j];}
norm(a,N/2);norm(b,N/2);}
if(res>1e-8)throw Error('stationary');return {a,b,res};}
function currents(a,f){
let N=a.length,w=a.map((x,j)=>2*J*x*a[(j+1)%N]);
if(w.some(x=>!(x>0)))throw Error('zero weight');
let i=w.indexOf(Math.min(...w)),h=f.map(x=>x-f[i]),m=w[i],weights=w.map(x=>m/x),shift=dot(h,weights)/weights.reduce((s,x)=>s+x,0);
let q=h.map(x=>x-shift),delta=q.map((x,j)=>x/w[j]);
return {q,delta,w,E:dot(q,delta)/2,cycle:Math.abs(delta.reduce((s,x)=>s+x,0))};}
function run(N,kind,seed){
let {a,b,res}=stationary(N),f=new Float64Array(N),h=f.slice();
if(kind==='transport'){for(let j=0;j<N/2;j++)f[j]=1;for(let j=N/2;j<N;j++)h[j]=1;}
else if(kind==='local'){f[N-1]=1;h[N-1]=-1;}
else{for(let k=-2;k<=2;k++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;
let i=(k+N)%N,z=k+3,phase=kind==='golden'?2*Math.PI*z*z/phi**2:kind==='non-golden'?2*Math.PI*z*z/Math.sqrt(2):2*Math.PI*seed/2**32;
f[i]=Math.cos(phase)*(kind==='power'?z**-1:1);h[i]=-f[i];}norm(f,1);h=f.map(x=>-x);}
let P=currents(a,f),Q=currents(b,h),diff=P.q.map((x,j)=>x-Q.q[j]),avg=mean(diff),p=diff.map((_,j)=>g/c*(diff[(j+N-1)%N]-avg)),M=dot(p,p)/2,W=P.E+Q.E;
let r=f.map((x,j)=>f[(j+N-1)%N]-x),rr=h.map((x,j)=>h[(j+N-1)%N]-x);
let err=Math.max(...p.map((x,j)=>Math.abs(p[(j+1)%N]-x+g/c*(r[j]-rr[j]))));
let kappa=0.0001,eps=Math.sqrt(kappa/(M+W));
function actual(eps){
let jp=P.delta.map((x,j)=>P.w[j]*Math.sin(eps*x)),jm=Q.delta.map((x,j)=>Q.w[j]*Math.sin(eps*x));
let s=jp.map((x,j)=>x-jm[j]),sm=mean(s),p=s.map((_,j)=>g/c*(s[(j+N-1)%N]-sm));
let wave=P.delta.reduce((z,x,j)=>z+2*P.w[j]*Math.sin(eps*x/2)**2+2*Q.w[j]*Math.sin(eps*Q.delta[j]/2)**2,0);
let dr=jp.map((x,j)=>jp[(j+N-1)%N]-x),ds=jm.map((x,j)=>jm[(j+N-1)%N]-x);
return {E:wave+dot(p,p)/2,rate:Math.sqrt(dot(dr,dr)+dot(ds,ds)),rateError:Math.max(...dr.map((x,j)=>Math.abs(x/eps-r[j])),...ds.map((x,j)=>Math.abs(x/eps-rr[j])))};}
let finite=actual(eps),half=actual(eps/2);
if(P.cycle>1e-7||Q.cycle>1e-7||err>1e-10||Math.abs(finite.E/kappa-1)>1e-3||finite.rateError>1e-3)throw Error(JSON.stringify({N,kind,err,cycle:[P.cycle,Q.cycle],finite,half,eps,W,M}));
return {N,kind,seed,res,W,M,rate:finite.rate,energyRel:finite.E/kappa-1,rateError:finite.rateError,halfRateError:half.rateError,cycle:Math.max(P.cycle,Q.cycle),constraintErr:err,eps};}
let rows=[];
for(let N of [32,64,128,256])for(let [kind,seed] of [['transport',1],['local',1],['golden',1],['non-golden',1],['random',104],['random',105],['power',104],['power',105]])rows.push(run(N,kind,seed));
let t=rows.filter(r=>r.kind==='transport'),l=rows.filter(r=>r.kind==='local');
if(!(t[3].M/t[0].M>7.5&&t[3].W/t[0].W>5&&l[3].M/l[0].M<1.2&&l[3].W/l[0].W<1.2))throw Error('scaling');
return rows;}
console.log(JSON.stringify(certificate(),null,2));
~~~

RESUME HERE: distinguish net motion from a local dipole by an integrated wall charge observable. Next autonomous experiment: excite compensated and inter-wall profiles at matched energy; monitor the time-dependent strain lag Dp+g Sdot/c, local integrated branch transfer, and wave flux across a cut between walls, with size and timestep controls. Test whether nonadiabatic wave propagation allows transient wall motion without the relaxed-strain extensive cost. Do not equate local rate with a traveling wall or claim a logarithmic spectrum. Manager audit requested through this owned note.