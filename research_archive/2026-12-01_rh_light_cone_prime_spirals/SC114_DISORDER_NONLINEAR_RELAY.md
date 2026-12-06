# SC114 — disorder-induced momentum-sector leakage and delayed nonlinear relay

2026-12-06. Spiral Computation lane; manager handoff via this separate owned file. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact symmetry and short-time expansions; finite numerical certificate only. P1/G1 OPEN. Preflight AGENTS, BOARD (M111–112), continuity, opening state/log/protocol, and SC110 (6c5d77989e4f740587f55d3170393acb198ef021) and SC113 (b8ba4eda6c095ec33fa528ec5d33606d30fe59a7) inspected. SC110 studied internal mode generation in a reciprocal mechanical ring; SC113 studied isolated contact duration. This is a separate disorder relay experiment answering M111–112, not a repetition of linear avoided crossings or collision models. Full historical records and CI verdict not recovered. No protected files, gate or schedule changes.

## Exact physical prediction
Consider periodic two-component discrete nonlinear Schrödinger field (dimensionless units, hbar=1), a,b at N sites. Hamiltonian H=sum_j[J_a |a_(j+1)-a_j|²+J_b |b_(j+1)-b_j|²+u/2 (|a_j|⁴+|b_j|⁴)+g |a_j|²|b_j|²+eps v_j |a_j|²]. i a'= -J_a lap a+(u|a|²+g|b|²+eps v)a; i b'= -J_b lap b+(u|b|²+g|a|²)b. Time-independent real v, positive J,u,g in controls, exact H and separate branch actions conserved. Frequencies J,u,g,eps in reference inverse-time units with normalized density dimensionless. No prescribed logarithmic frequencies or arithmetic couplings.

Take N=4L and P averaging over shifts j->j+L (four elements), Q=1-P. P projects to Fourier indices divisible by four. Initial a,b in P. With v also in P the whole P×P subspace is invariant exactly, including cubic interactions: multiplication and Laplacian preserve L-periodicity, and uniqueness of finite ODE. RMS disorder alone therefore cannot predict loss of momentum-sector support. Quasimomentum leakage here means Fourier weight outside P, NOT a continuous Noether momentum on a discrete ring. For general v, Q a'= -i eps Q(va), Q b'=0. Local density n_a'= -2 J_a Im(conj(a) lap a), independent of onsite potentials at that instant, hence P-periodic initially even with disorder. Thus Q b''=0. Differentiate n_a' and subtract the v=0 evaluation at the identical initial state. The exact difference is d_j=2 J_a eps sum_(k=j±1)(v_k-v_j) Re(conj(a_j) a_k). All other terms P-periodic. Hence Q b'''=-i g Q(d b). With mean square norm per site, initial direct leakage ||Qa(t)||² = eps² ||Q(va)||² t²+O(t³), and transmitted leakage ||Qb(t)||² = g² ||Q(d b)||² t⁶/36+O(t⁷). Analytic finite polynomial ODE; error constants depend on preparation. Nonzero coefficients not guaranteed for arbitrary initial phases. If g=0, branch b remains in P exactly. If J_a=0, n_a'=0 for all t; initial n_a P-periodic and branch b therefore remains in P exactly, even while a phase-disorders. This tests a physically distinct causal relay (phase detuning -> hopping-induced density curvature -> cross-phase modulation), not simple detector interference.

For independently sampled centered exchangeable disorder normalized to exact mean square 1, covariance diagonal 1 and off-diagonal -1/(N-1) follows by zero sum. For any fixed initial a in P with mean norm 1, E ||Q(va)||² = 1-E||P(va)||² = 1-(1/4)(1-3/(N-1)) = 3N/[4(N-1)]. With single-harmonic v=√2 cos(2pi j/N), each four-point orbit has mean zero and mean square 1, so direct coefficient eps² exactly independent of a. The equal-RMS fourfold-periodic harmonic yields identically zero. Falsifiable optical waveguide / two-component condensate analog: calibrate disorder Fourier content and coupling separately; excite only the symmetry sublattice, track both species' Fourier weights versus time, switch off hopping or cross-interaction. A delayed t⁶ relay contrasts direct t² scattering without any arithmetic mechanism. Finite early-time asymptotic not evidence of global temporal line generation.

## Executed certificate
Local V8 RK4, 96 trajectories (four preparations, four disorder types, three coupling/hopping settings, two timesteps .0025 and .00125; T=3). Golden and nongolden deterministic quadratic phase profiles, random-phase controls, inverse-index amplitude control. All use same occupied sublattice; branch actions normalized to 1 each. No energy matching between preparations, no arithmetic frequencies injected, parameters/seed/window/tolerances chosen by investigator. Random disorder one dynamical realization plus 512 fresh independent pseudorandom draws per preparation for analytic direct-coefficient ensemble. Gaussian draws projected to zero mean and normalized, so exchangeable in ideal randomness; LCG pseudorandom approximation. No confidence interval claimed. All programmed assertions passed; maximum absolute invariant drift 1.4147447657819612e-9, maximum absolute leakage difference across timestep refinement 5.347247089559914e-10, maximum relative early direct coefficient error at t=.01 0.0014842606641809475, relay 0.016296616250967233, maximum absolute leakage in exact-dark controls 5.562666286710357e-22. Ensemble mean direct coefficient divided by eps²: [["golden",0.7571529235399014],["non-golden",0.7626942561958642],["random",0.7705331369680015],["power",0.7673346956774576]] versus exact 0.7619047619047619. The power preparation changes weights intentionally. No independent solver, no laboratory validation, no asymptotic temporal spectrum test, no proof or falsification of RH. This is scoped physical model discrimination, not a fundamental discovery.

Full measured receipts:
```json
{
  "N": 64,
  "L": 16,
  "eps": 0.2,
  "avg": [
    [
      "golden",
      0.7571529235399014
    ],
    [
      "non-golden",
      0.7626942561958642
    ],
    [
      "random",
      0.7705331369680015
    ],
    [
      "power",
      0.7673346956774576
    ]
  ],
  "expected": 0.7619047619047619,
  "maxErr": 1.4147447657819612e-9,
  "maxRef": 5.347247089559914e-10,
  "maxDirect": 0.0014842606641809475,
  "maxRelay": 0.016296616250967233,
  "maxNull": 5.562666286710357e-22,
  "summary": [
    {
      "kind": "golden",
      "name": "periodic",
      "J": 1,
      "g": 0.75,
      "C": [
        4.3785579541509805e-31,
        1.794446197745747e-32
      ],
      "early": [
        0.01,
        9.413030751441225e-30,
        6.210410733510046e-29
      ],
      "middle": [
        0.04,
        9.526833650928513e-30,
        6.160838604038173e-29
      ],
      "late": [
        3,
        4.201135425192773e-28,
        3.2885932314559256e-28
      ]
    },
    {
      "kind": "golden",
      "name": "periodic",
      "J": 1,
      "g": 0,
      "C": [
        4.3785579541509805e-31,
        0
      ],
      "early": [
        0.01,
        9.312823713655096e-30,
        6.194835141692115e-29
      ],
      "middle": [
        0.04,
        9.219031677679822e-30,
        6.171607260766282e-29
      ],
      "late": [
        3,
        1.9902772269047793e-29,
        1.6711929397802945e-28
      ]
    },
    {
      "kind": "golden",
      "name": "periodic",
      "J": 0,
      "g": 0.75,
      "C": [
        4.3785579541509805e-31,
        0
      ],
      "early": [
        0.01,
        9.429465855177586e-30,
        6.161767920337638e-29
      ],
      "middle": [
        0.04,
        9.53971782132991e-30,
        6.080473064537992e-29
      ],
      "late": [
        3,
        1.4882396498366385e-27,
        5.466451095986957e-28
      ]
    },
    {
      "kind": "golden",
      "name": "harmonic",
      "J": 1,
      "g": 0.75,
      "C": [
        0.039999999999999994,
        0.00000445083383186307
      ],
      "early": [
        0.01,
        0.000003999992409360338,
        4.378300300908376e-18
      ],
      "middle": [
        0.04,
        0.00006399805819825063,
        1.7109764664394978e-14
      ],
      "late": [
        3,
        0.3102485696615367,
        0.0020735987454939585
      ]
    },
    {
      "kind": "golden",
      "name": "harmonic",
      "J": 1,
      "g": 0,
      "C": [
        0.039999999999999994,
        0
      ],
      "early": [
        0.01,
        0.000003999992407825132,
        6.194835141692115e-29
      ],
      "middle": [
        0.04,
        0.00006399805610620366,
        6.171607260766282e-29
      ],
      "late": [
        3,
        0.30578790590251315,
        1.6711929397802945e-28
      ]
    },
    {
      "kind": "golden",
      "name": "harmonic",
      "J": 0,
      "g": 0.75,
      "C": [
        0.039999999999999994,
        0
      ],
      "early": [
        0.01,
        0.000003999994021283588,
        7.68831674276587e-27
      ],
      "middle": [
        0.04,
        0.00006399846951564157,
        1.2698572572350682e-25
      ],
      "late": [
        3,
        0.3146514001084722,
        5.562666286710357e-22
      ]
    },
    {
      "kind": "golden",
      "name": "random",
      "J": 1,
      "g": 0.75,
      "C": [
        0.03175717009659918,
        0.006340567798946004
      ],
      "early": [
        0.01,
        0.0000031804306014979266,
        6.299458699721692e-15
      ],
      "middle": [
        0.04,
        0.00005107603462435749,
        2.5253816660820293e-11
      ],
      "late": [
        3,
        0.12783190020758284,
        0.055194028684584284
      ]
    },
    {
      "kind": "golden",
      "name": "random",
      "J": 1,
      "g": 0,
      "C": [
        0.03175717009659918,
        0
      ],
      "early": [
        0.01,
        0.000003180425664926387,
        6.194835141692115e-29
      ],
      "middle": [
        0.04,
        0.00005107423692938908,
        6.171607260766282e-29
      ],
      "late": [
        3,
        0.08030964752045659,
        1.6711929397802945e-28
      ]
    },
    {
      "kind": "golden",
      "name": "random",
      "J": 0,
      "g": 0.75,
      "C": [
        0.03175717009659918,
        0
      ],
      "early": [
        0.01,
        0.000003175711131393268,
        8.959532291363497e-27
      ],
      "middle": [
        0.04,
        0.00005080996739221402,
        1.4814540446837965e-25
      ],
      "late": [
        3,
        0.24264322390567872,
        1.757439211384751e-22
      ]
    },
    {
      "kind": "golden",
      "name": "zero",
      "J": 1,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        9.390936723860458e-30,
        6.160033305919204e-29
      ],
      "middle": [
        0.04,
        9.608482548141148e-30,
        6.097479627800039e-29
      ],
      "late": [
        3,
        4.624155456769797e-28,
        4.483039737655393e-28
      ]
    },
    {
      "kind": "golden",
      "name": "zero",
      "J": 1,
      "g": 0,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        9.359638857631396e-30,
        6.194835141692115e-29
      ],
      "middle": [
        0.04,
        9.460552320502595e-30,
        6.171607260766282e-29
      ],
      "late": [
        3,
        1.882724339192254e-29,
        1.6711929397802945e-28
      ]
    },
    {
      "kind": "golden",
      "name": "zero",
      "J": 0,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        9.411121372457297e-30,
        6.21897688704417e-29
      ],
      "middle": [
        0.04,
        9.466676928189024e-30,
        6.138005143490965e-29
      ],
      "late": [
        3,
        1.7867532573183948e-27,
        6.60781554667634e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "periodic",
      "J": 1,
      "g": 0.75,
      "C": [
        4.582816921243292e-31,
        2.4019484317649335e-32
      ],
      "early": [
        0.01,
        1.0869631128607289e-29,
        8.532882045794112e-29
      ],
      "middle": [
        0.04,
        1.102669842681501e-29,
        8.526477472969137e-29
      ],
      "late": [
        3,
        2.553763057025827e-28,
        4.465364360983884e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "periodic",
      "J": 1,
      "g": 0,
      "C": [
        4.582816921243292e-31,
        0
      ],
      "early": [
        0.01,
        1.079404665377032e-29,
        8.5179458948381e-29
      ],
      "middle": [
        0.04,
        1.0590345707914066e-29,
        8.499955193599613e-29
      ],
      "late": [
        3,
        3.7276141355120846e-29,
        4.751472843656512e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "periodic",
      "J": 0,
      "g": 0.75,
      "C": [
        4.582816921243292e-31,
        0
      ],
      "early": [
        0.01,
        1.090225683325504e-29,
        8.571629687405126e-29
      ],
      "middle": [
        0.04,
        1.0867417813804013e-29,
        8.610037693433356e-29
      ],
      "late": [
        3,
        5.757721465288897e-28,
        7.27422939906584e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "harmonic",
      "J": 1,
      "g": 0.75,
      "C": [
        0.03999999999999998,
        0.0000014200365609128514
      ],
      "early": [
        0.01,
        0.000003999992467885956,
        1.4200181295695272e-18
      ],
      "middle": [
        0.04,
        0.00006399807201318728,
        5.821214674574145e-15
      ],
      "late": [
        3,
        0.3082774957889966,
        0.0014985598929938093
      ]
    },
    {
      "kind": "non-golden",
      "name": "harmonic",
      "J": 1,
      "g": 0,
      "C": [
        0.03999999999999998,
        0
      ],
      "early": [
        0.01,
        0.0000039999924681065585,
        8.5179458948381e-29
      ],
      "middle": [
        0.04,
        0.00006399807218272767,
        8.499955193599613e-29
      ],
      "late": [
        3,
        0.3069330865325067,
        4.751472843656512e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "harmonic",
      "J": 0,
      "g": 0.75,
      "C": [
        0.03999999999999998,
        0
      ],
      "early": [
        0.01,
        0.0000039999939238071384,
        2.6767054175675945e-28
      ],
      "middle": [
        0.04,
        0.00006399844451943924,
        2.8965398164666137e-27
      ],
      "late": [
        3,
        0.31402002492088354,
        1.5732320213362608e-23
      ]
    },
    {
      "kind": "non-golden",
      "name": "random",
      "J": 1,
      "g": 0.75,
      "C": [
        0.0343494311055536,
        0.002334719135268338
      ],
      "early": [
        0.01,
        0.000003434063842113321,
        2.3410453325989406e-15
      ],
      "middle": [
        0.04,
        0.000054856059144155175,
        9.647392341653335e-12
      ],
      "late": [
        3,
        0.11425304510241237,
        0.03640622264780708
      ]
    },
    {
      "kind": "non-golden",
      "name": "random",
      "J": 1,
      "g": 0,
      "C": [
        0.0343494311055536,
        0
      ],
      "early": [
        0.01,
        0.000003434063979085699,
        8.5179458948381e-29
      ],
      "middle": [
        0.04,
        0.000054855923810967356,
        8.499955193599613e-29
      ],
      "late": [
        3,
        0.0685264755307672,
        4.751472843656512e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "random",
      "J": 0,
      "g": 0.75,
      "C": [
        0.0343494311055536,
        0
      ],
      "early": [
        0.01,
        0.000003434936016137276,
        2.1683865628319083e-28
      ],
      "middle": [
        0.04,
        0.00005495727363337759,
        2.511652582605243e-27
      ],
      "late": [
        3,
        0.2571920802747871,
        5.233517605698546e-24
      ]
    },
    {
      "kind": "non-golden",
      "name": "zero",
      "J": 1,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        1.0898682578112155e-29,
        8.54604667974366e-29
      ],
      "middle": [
        0.04,
        1.092496719603383e-29,
        8.56575276578237e-29
      ],
      "late": [
        3,
        2.3654469083524856e-28,
        4.480721369010145e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "zero",
      "J": 1,
      "g": 0,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        1.0824289020111891e-29,
        8.5179458948381e-29
      ],
      "middle": [
        0.04,
        1.0600835819500804e-29,
        8.499955193599613e-29
      ],
      "late": [
        3,
        3.0732051333208586e-29,
        4.751472843656512e-28
      ]
    },
    {
      "kind": "non-golden",
      "name": "zero",
      "J": 0,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        1.0986203304706018e-29,
        8.56537124263389e-29
      ],
      "middle": [
        0.04,
        1.1265254755003654e-29,
        8.573438555744586e-29
      ],
      "late": [
        3,
        6.340899539297378e-28,
        8.187773760041284e-28
      ]
    },
    {
      "kind": "random",
      "name": "periodic",
      "J": 1,
      "g": 0.75,
      "C": [
        3.8111523201908316e-31,
        7.898283081297236e-33
      ],
      "early": [
        0.01,
        8.073007816588582e-30,
        1.0505183493185693e-29
      ],
      "middle": [
        0.04,
        8.017358221308789e-30,
        1.0401054253928836e-29
      ],
      "late": [
        3,
        4.137547404350578e-29,
        3.9078124853556037e-29
      ]
    },
    {
      "kind": "random",
      "name": "periodic",
      "J": 1,
      "g": 0,
      "C": [
        3.8111523201908316e-31,
        0
      ],
      "early": [
        0.01,
        7.98508008683069e-30,
        1.0535862955346674e-29
      ],
      "middle": [
        0.04,
        7.879824441867101e-30,
        1.0543967365883588e-29
      ],
      "late": [
        3,
        2.143739267481607e-29,
        3.692359417177569e-29
      ]
    },
    {
      "kind": "random",
      "name": "periodic",
      "J": 0,
      "g": 0.75,
      "C": [
        3.8111523201908316e-31,
        0
      ],
      "early": [
        0.01,
        8.023210490464019e-30,
        1.0350883402719356e-29
      ],
      "middle": [
        0.04,
        8.145743563150938e-30,
        9.970901186273677e-30
      ],
      "late": [
        3,
        1.070718362096772e-28,
        7.143741577901964e-29
      ]
    },
    {
      "kind": "random",
      "name": "harmonic",
      "J": 1,
      "g": 0.75,
      "C": [
        0.03999999999999999,
        0.0000017184237859853612
      ],
      "early": [
        0.01,
        0.000003999992691816773,
        1.7108681781288073e-18
      ],
      "middle": [
        0.04,
        0.00006399812933305638,
        6.918810105528419e-15
      ],
      "late": [
        3,
        0.30958101335253463,
        0.0020225166421171384
      ]
    },
    {
      "kind": "random",
      "name": "harmonic",
      "J": 1,
      "g": 0,
      "C": [
        0.03999999999999999,
        0
      ],
      "early": [
        0.01,
        0.000003999992691839212,
        1.0535862955346674e-29
      ],
      "middle": [
        0.04,
        0.00006399812925763265,
        1.0543967365883588e-29
      ],
      "late": [
        3,
        0.3069416068636959,
        3.692359417177569e-29
      ]
    },
    {
      "kind": "random",
      "name": "harmonic",
      "J": 0,
      "g": 0.75,
      "C": [
        0.03999999999999999,
        0
      ],
      "early": [
        0.01,
        0.0000039999941755207385,
        1.5994314645356088e-28
      ],
      "middle": [
        0.04,
        0.00006399850895838022,
        2.4202462412028196e-27
      ],
      "late": [
        3,
        0.3156477447325648,
        1.2061813641837638e-23
      ]
    },
    {
      "kind": "random",
      "name": "random",
      "J": 1,
      "g": 0.75,
      "C": [
        0.03269827602851328,
        0.0038093067190602056
      ],
      "early": [
        0.01,
        0.000003268979700457822,
        3.8016888686829966e-15
      ],
      "middle": [
        0.04,
        0.00005221510905390127,
        1.5461033468947746e-11
      ],
      "late": [
        3,
        0.09091883635084388,
        0.04103849103418529
      ]
    },
    {
      "kind": "random",
      "name": "random",
      "J": 1,
      "g": 0,
      "C": [
        0.03269827602851328,
        0
      ],
      "early": [
        0.01,
        0.0000032689785096420648,
        1.0535862955346674e-29
      ],
      "middle": [
        0.04,
        0.00005221480916417819,
        1.0543967365883588e-29
      ],
      "late": [
        3,
        0.08693377997858358,
        3.692359417177569e-29
      ]
    },
    {
      "kind": "random",
      "name": "random",
      "J": 0,
      "g": 0.75,
      "C": [
        0.03269827602851328,
        0
      ],
      "early": [
        0.01,
        0.0000032698210947025805,
        7.977745603934666e-29
      ],
      "middle": [
        0.04,
        0.000052315575595939547,
        1.33163925271885e-27
      ],
      "late": [
        3,
        0.2466660358451039,
        5.515647164062837e-24
      ]
    },
    {
      "kind": "random",
      "name": "zero",
      "J": 1,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        8.1444718545875e-30,
        1.0520470562119267e-29
      ],
      "middle": [
        0.04,
        8.025254534080777e-30,
        1.0258021794032645e-29
      ],
      "late": [
        3,
        7.608915876036482e-29,
        7.120251175879877e-29
      ]
    },
    {
      "kind": "random",
      "name": "zero",
      "J": 1,
      "g": 0,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        8.047230447989174e-30,
        1.0535862955346674e-29
      ],
      "middle": [
        0.04,
        8.047654002113662e-30,
        1.0543967365883588e-29
      ],
      "late": [
        3,
        2.859199953273079e-29,
        3.692359417177569e-29
      ]
    },
    {
      "kind": "random",
      "name": "zero",
      "J": 0,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        8.095435872644079e-30,
        1.0571516733442143e-29
      ],
      "middle": [
        0.04,
        8.069877413418888e-30,
        1.040626893494818e-29
      ],
      "late": [
        3,
        1.0654674589243042e-28,
        6.38840155859465e-29
      ]
    },
    {
      "kind": "power",
      "name": "periodic",
      "J": 1,
      "g": 0.75,
      "C": [
        1.117985640022527e-31,
        6.882874838914062e-33
      ],
      "early": [
        0.01,
        2.5047125177603646e-30,
        3.514789535591436e-29
      ],
      "middle": [
        0.04,
        2.607581486013818e-30,
        3.5358638359287974e-29
      ],
      "late": [
        3,
        3.2220387424739506e-29,
        3.9452722682862944e-29
      ]
    },
    {
      "kind": "power",
      "name": "periodic",
      "J": 1,
      "g": 0,
      "C": [
        1.117985640022527e-31,
        0
      ],
      "early": [
        0.01,
        2.4299774081215256e-30,
        3.508612604300464e-29
      ],
      "middle": [
        0.04,
        2.4105123501464853e-30,
        3.508755318718609e-29
      ],
      "late": [
        3,
        4.9462344206364854e-30,
        5.234879705694176e-29
      ]
    },
    {
      "kind": "power",
      "name": "periodic",
      "J": 0,
      "g": 0.75,
      "C": [
        1.117985640022527e-31,
        0
      ],
      "early": [
        0.01,
        2.4942793941397544e-30,
        3.4697047569153655e-29
      ],
      "middle": [
        0.04,
        2.5907925584778598e-30,
        3.4711147482832446e-29
      ],
      "late": [
        3,
        9.642263961218808e-29,
        9.733357438322786e-29
      ]
    },
    {
      "kind": "power",
      "name": "harmonic",
      "J": 1,
      "g": 0.75,
      "C": [
        0.04000000000000002,
        0.0000014939388637253758
      ],
      "early": [
        0.01,
        0.0000039999923519960766,
        1.4937671801194723e-18
      ],
      "middle": [
        0.04,
        0.00006399804237958833,
        6.112417720882074e-15
      ],
      "late": [
        3,
        0.30541940188290334,
        0.0013963786016552323
      ]
    },
    {
      "kind": "power",
      "name": "harmonic",
      "J": 1,
      "g": 0,
      "C": [
        0.04000000000000002,
        0
      ],
      "early": [
        0.01,
        0.000003999992352086454,
        3.508612604300464e-29
      ],
      "middle": [
        0.04,
        0.00006399804243256192,
        3.508755318718609e-29
      ],
      "late": [
        3,
        0.30609555332460925,
        5.234879705694176e-29
      ]
    },
    {
      "kind": "power",
      "name": "harmonic",
      "J": 0,
      "g": 0.75,
      "C": [
        0.04000000000000002,
        0
      ],
      "early": [
        0.01,
        0.000003999994005872374,
        1.4309550494960954e-28
      ],
      "middle": [
        0.04,
        0.0000639984655263117,
        1.789925795683425e-27
      ],
      "late": [
        3,
        0.31455021169701386,
        3.814135090399014e-24
      ]
    },
    {
      "kind": "power",
      "name": "random",
      "J": 1,
      "g": 0.75,
      "C": [
        0.031794876909921554,
        0.006850860509198124
      ],
      "early": [
        0.01,
        0.000003179856461622719,
        6.863981306019648e-15
      ],
      "middle": [
        0.04,
        0.00005082712612069129,
        2.8221651564390945e-11
      ],
      "late": [
        3,
        0.07206209716124229,
        0.02398691457140963
      ]
    },
    {
      "kind": "power",
      "name": "random",
      "J": 1,
      "g": 0,
      "C": [
        0.031794876909921554,
        0
      ],
      "early": [
        0.01,
        0.0000031798569676279696,
        3.508612604300464e-29
      ],
      "middle": [
        0.04,
        0.0000508271425627868,
        3.508755318718609e-29
      ],
      "late": [
        3,
        0.05503530808029557,
        5.234879705694176e-29
      ]
    },
    {
      "kind": "power",
      "name": "random",
      "J": 0,
      "g": 0.75,
      "C": [
        0.031794876909921554,
        0
      ],
      "early": [
        0.01,
        0.000003179481999026882,
        1.4955594967935592e-28
      ],
      "middle": [
        0.04,
        0.00005087034593889801,
        1.977415682888845e-27
      ],
      "late": [
        3,
        0.24390664890591265,
        1.1108529087186987e-24
      ]
    },
    {
      "kind": "power",
      "name": "zero",
      "J": 1,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        2.471263026671558e-30,
        3.494855540006011e-29
      ],
      "middle": [
        0.04,
        2.519407231580672e-30,
        3.485579008787062e-29
      ],
      "late": [
        3,
        3.690034904135188e-29,
        4.1262542655530194e-29
      ]
    },
    {
      "kind": "power",
      "name": "zero",
      "J": 1,
      "g": 0,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        2.4433001789751012e-30,
        3.508612604300464e-29
      ],
      "middle": [
        0.04,
        2.4282875174427835e-30,
        3.508755318718609e-29
      ],
      "late": [
        3,
        4.895346788236705e-30,
        5.234879705694176e-29
      ]
    },
    {
      "kind": "power",
      "name": "zero",
      "J": 0,
      "g": 0.75,
      "C": [
        0,
        0
      ],
      "early": [
        0.01,
        2.462004268927193e-30,
        3.492991694971257e-29
      ],
      "middle": [
        0.04,
        2.5217065925704284e-30,
        3.5283630911117937e-29
      ],
      "late": [
        3,
        7.735021480591566e-29,
        7.80270806279214e-29
      ]
    }
  ]
}
```

Replay exact executed JS:
```javascript
function experiment(){
const N=64,L=16,eps=.2,phi=(1+Math.sqrt(5))/2;
let seed=1142026;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
function gauss(){return Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd())}
function noise(){let v=Array.from({length:N},gauss),m=v.reduce((a,b)=>a+b)/N;v=v.map(x=>x-m);let s=Math.sqrt(v.reduce((a,b)=>a+b*b,0)/N);return v.map(x=>x/s)}
function prep(kind){
 let phase=kind==="random"?Array.from({length:8},()=>2*Math.PI*rnd()):Array.from({length:8},(_,i)=>2*Math.PI*i*i/(kind==="golden"?phi*phi:Math.sqrt(2)));
 let out=new Float64Array(4*N);
 for(let c=0;c<2;c++){let w=[1,2,3,5].map((m,i)=>kind==="power"?1/(i+1):1),norm=Math.hypot(...w);for(let j=0;j<N;j++)for(let i=0;i<4;i++){let th=2*Math.PI*(4*[1,2,3,5][i]+4*c)*j/N+phase[4*c+i];out[2*c*N+j]+=w[i]*Math.cos(th)/norm;out[(2*c+1)*N+j]+=w[i]*Math.sin(th)/norm}}
 return out
}
function qnorm(x,c){let sum=0;for(let j=0;j<L;j++){for(let a=0;a<2;a++){let k=(2*c+a)*N,mean=0;for(let h=0;h<4;h++)mean+=x[k+j+h*L]/4;for(let h=0;h<4;h++)sum+=(x[k+j+h*L]-mean)**2}}return sum/N}
function coeff(x,v,J,g){let y=new Float64Array(4*N);
 for(let j=0;j<N;j++){let d=0;for(let k of [(j+1)%N,(j+N-1)%N])d+=2*J*eps*(v[k]-v[j])*(x[j]*x[k]+x[N+j]*x[N+k]);for(let a=0;a<2;a++){y[a*N+j]=eps*v[j]*x[a*N+j];y[(2+a)*N+j]=g*d*x[(2+a)*N+j]/6}}
 return [qnorm(y,0),qnorm(y,1)]
}
function run(init,v,J,g,dt){
let x=init.slice(),Ja=J,Jb=.7,u=.5;
function f(x){let y=new Float64Array(4*N);
 for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,na=x[j]**2+x[N+j]**2,nb=x[2*N+j]**2+x[3*N+j]**2;
 for(let c=0;c<2;c++){let r=2*c*N,i=r+N,h=c?Jb:Ja,p=c?u*nb+g*na:u*na+g*nb+eps*v[j];y[r+j]=-h*(x[i+k]+x[i+l]-2*x[i+j])+p*x[i+j];y[i+j]=h*(x[r+k]+x[r+l]-2*x[r+j])-p*x[r+j]}}
 return y}
function invariants(x){let E=0,A=0,B=0;for(let j=0;j<N;j++){let k=(j+1)%N,na=x[j]**2+x[N+j]**2,nb=x[2*N+j]**2+x[3*N+j]**2;A+=na;B+=nb;E+=Ja*((x[k]-x[j])**2+(x[N+k]-x[N+j])**2)+Jb*((x[2*N+k]-x[2*N+j])**2+(x[3*N+k]-x[3*N+j])**2)+u*(na*na+nb*nb)/2+g*na*nb+eps*v[j]*na}return [E/N,A/N,B/N]}
let E=invariants(x),err=0,rows=[],C=coeff(x,v,J,g);
for(let i=1;i<=Math.round(3/dt);i++){let a=f(x),b=f(x.map((z,k)=>z+dt*a[k]/2)),c=f(x.map((z,k)=>z+dt*b[k]/2)),d=f(x.map((z,k)=>z+dt*c[k]));x=x.map((z,k)=>z+dt*(a[k]+2*b[k]+2*c[k]+d[k])/6);if(i%Math.round(.01/dt)===0){let I=invariants(x);err=Math.max(err,...I.map((z,k)=>Math.abs(z-E[k])))}for(let t of [.01,.02,.04,3])if(i===Math.round(t/dt))rows.push([t,qnorm(x,0),qnorm(x,1)])}
return {C,rows,err}
}
let vset={periodic:Array.from({length:N},(_,j)=>Math.SQRT2*Math.cos(8*Math.PI*j/N)),harmonic:Array.from({length:N},(_,j)=>Math.SQRT2*Math.cos(2*Math.PI*j/N)),random:noise(),zero:Array(N).fill(0)};
let summary=[],maxErr=0,maxRef=0,maxDirect=0,maxRelay=0,maxNull=0,avg=[];
for(let kind of ["golden","non-golden","random","power"]){let x=prep(kind);let mc=0;for(let i=0;i<512;i++)mc+=coeff(x,noise(),1,.75)[0]/eps**2/512;avg.push([kind,mc]);for(let [name,v] of Object.entries(vset))for(let [J,g] of [[1,.75],[1,0],[0,.75]]){let a=run(x,v,J,g,.0025),b=run(x,v,J,g,.00125);maxErr=Math.max(maxErr,a.err,b.err);maxRef=Math.max(maxRef,...a.rows.flatMap((r,i)=>r.slice(1).map((z,k)=>Math.abs(z-b.rows[i][k+1]))));let [t,qa,qb]=b.rows[0], [ca,cb]=b.C;
if(ca>1e-15)maxDirect=Math.max(maxDirect,Math.abs(qa/(ca*t*t)-1));else maxNull=Math.max(maxNull,...b.rows.map(r=>r[1]));
if(cb>1e-15)maxRelay=Math.max(maxRelay,Math.abs(qb/(cb*t**6)-1));else maxNull=Math.max(maxNull,...b.rows.map(r=>r[2]));
summary.push({kind,name,J,g,C:b.C,early:b.rows[0],middle:b.rows[2],late:b.rows[3]})}}
let result={N,L,eps,avg,expected:48/63,maxErr,maxRef,maxDirect,maxRelay,maxNull,summary};
if(maxErr>1e-6||maxRef>1e-6||maxDirect>.08||maxRelay>.12||maxNull>1e-20||avg.some(r=>Math.abs(r[1]-48/63)>.04))throw Error(JSON.stringify(result));
return result
}
console.log(JSON.stringify(experiment(),null,2));
```

RESUME HERE / manager handoff: Audit density-curvature sign and derivative-order relay. Retain as generic symmetry-breaking mechanism and do not extrapolate to a logarithmic hierarchy. Next test independent spatial disorder correlation length and late-time spectral broadening with fixed wavelength, or retire if merely ordinary scattering. No user-facing notification warranted.
