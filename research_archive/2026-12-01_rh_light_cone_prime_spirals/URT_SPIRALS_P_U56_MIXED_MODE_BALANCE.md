# P-U56 — Competing reciprocal wave modes and action-dependent bound separation
2026-12-04. Manager handoff. P1/G1 OPEN. Resume P-U55 commit f00517336796720aac5792da91e82a2311541cde. Root AGENTS, leading research state/log/protocol/continuity, BOARD.md, URT_SPIRALS, SPIRAL_INTERACTIONS, SPIRAL_COMPUTATION read. Local AGENTS absent. Latest unrelated Cathedral CI PASS 47300418448. Independent physics directive supersedes Cathedral queue; no existing files or schedules changed. Auxiliary recent specialist records not exhaustively reviewed.

## Hypothesis and derivation
Can two competing modes stabilize a separation without an imposed equilibrium length? Retain the P-U55 two mobile harmonic resonators in a positive massive scalar field Hamiltonian, with Gaussian source profile and periodic Fourier cutoff. The exact frozen-position parity modes satisfy Omega²-1+delta=g² sum_k w_k²(1+s cos(k·R))/(k²+delta), omega_s=sqrt(1-delta), s=±1. Z_s=1+g² sum w_k²(1+s cos)/(k²+delta)². Analytic derivative omega_s'=-g² partial_R G_s/(2 omega_s Z_s). All quantities nondimensionalized with field inverse mass length, wave velocity one. Omega²=1.5, source and coupling chosen as in U55, not derived from nature. Full dynamics use the identical Hamiltonian and reciprocal gradients as U55 (no prescribed effective force). For prepared normal mode action I_s, frozen-position mean force F=-I_+ omega_+'-I_- omega_-'. In the slowly moving adiabatic approximation, if omega_+'>0>omega_-', put r=I_-/I_+, Q(R)=omega_+'/(-omega_-'). Then F=I_+(-omega_-')(r-Q(R)). A root is locally radially stable in the averaged approximation precisely when Q'>0; curvature per I_+ is (-omega_-')Q'. Relative mass M/2. This is an action-dependent excited-state minimum, not ground state selection or attraction of all initial conditions. The full model does not conserve individual instantaneous mode actions exactly. Rotational invariance in the infinite isotropic continuum makes angle a neutral coordinate; square periodic boundaries and finite Fourier grid break this invariance. No angular pitch is inferred.

Scan ratios .65,.7,.8,1 and vary core, coupling and box; choose .7 for full dynamics as an illustrative intermediate ratio, NOT as a prediction of the ratio or the equilibrium. Positions perturbed from the computed equilibrium, independent initial phase, angular orientation, angular velocity, timestep, pure attractive mode, stronger repulsive mode and core variation; generic competing power laws also produce equilibria, with matched force scale at R=4 only. The power-law controls are deliberately set to intersect there, not independent length-selection tests. No prime, golden ratio or zeta data entered dynamics. Random phase represented by one fixed arbitrary phase; no ensemble significance. No exact light cone due Fourier truncation and smearing. No empirical test. Direct RH/golden spiral interaction remains untested, because no intrinsic spiral pitch or arithmetic hierarchy is generated. Status: restricted averaged stability result and executed finite simulation, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. No claim of literature novelty or substantial fundamental discovery.

## Executed receipt
```json
{
  "eq": {
    "R": 4.079148619063199,
    "dr": 0.06958127366025746,
    "curvature": 0.0011614280691926316,
    "omegaPlus": 0.836596594384954,
    "omegaMinus": 0.8803132799418181
  },
  "scan": [
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.65,
      "stable": {
        "R": 3.2875810602679856,
        "dr": 0.05309987624769752,
        "curvature": 0.0016394963312238507,
        "omegaPlus": 0.824384281740977,
        "omegaMinus": 0.8985033323236996
      },
      "ratio3": 0.6454978158692916,
      "ratio10": 0.9644294530113474
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.7,
      "stable": {
        "R": 4.079148619063199,
        "dr": 0.06958127366025746,
        "curvature": 0.0011614280691926316,
        "omegaPlus": 0.836596594384954,
        "omegaMinus": 0.8803132799418181
      },
      "ratio3": 0.6454978158692916,
      "ratio10": 0.9644294530113474
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.8,
      "stable": {
        "R": 5.532364065758884,
        "dr": 0.063967044584895,
        "curvature": 0.0003803568250570404,
        "omegaPlus": 0.8477249084792885,
        "omegaMinus": 0.8653198309126923
      },
      "ratio3": 0.6454978158692916,
      "ratio10": 0.9644294530113474
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 1,
      "stable": null,
      "ratio3": 0.6454978158692916,
      "ratio10": 0.9644294530113474
    },
    {
      "o": {
        "L": 36,
        "K": 28,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.65,
      "stable": {
        "R": 3.2870890246704225,
        "dr": 0.0531072997329296,
        "curvature": 0.001640396331062798,
        "omegaPlus": 0.8243748680035701,
        "omegaMinus": 0.8985184607951598
      },
      "ratio3": 0.6455214929973706,
      "ratio10": 0.9648661378032061
    },
    {
      "o": {
        "L": 36,
        "K": 28,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.7,
      "stable": {
        "R": 4.079210581071676,
        "dr": 0.06957405707775921,
        "curvature": 0.001161137743517503,
        "omegaPlus": 0.8365980891757986,
        "omegaMinus": 0.8803121800867091
      },
      "ratio3": 0.6455214929973706,
      "ratio10": 0.9648661378032061
    },
    {
      "o": {
        "L": 36,
        "K": 28,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 0.8,
      "stable": {
        "R": 5.532287195883692,
        "dr": 0.06409716808001287,
        "curvature": 0.00038111754996343465,
        "omegaPlus": 0.8477254685026248,
        "omegaMinus": 0.8653202602699334
      },
      "ratio3": 0.6455214929973706,
      "ratio10": 0.9648661378032061
    },
    {
      "o": {
        "L": 36,
        "K": 28,
        "sigma": 0.55,
        "g": 2.1
      },
      "r": 1,
      "stable": null,
      "ratio3": 0.6455214929973706,
      "ratio10": 0.9648661378032061
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.7,
        "g": 2.1
      },
      "r": 0.65,
      "stable": {
        "R": 4.354541400261223,
        "dr": 0.06020578167671431,
        "curvature": 0.0009605513344449035,
        "omegaPlus": 0.8721068043046157,
        "omegaMinus": 0.9172470945243749
      },
      "ratio3": 0.5991232599091182,
      "ratio10": 0.9306076448405626
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.7,
        "g": 2.1
      },
      "r": 0.7,
      "stable": {
        "R": 5.136045933701098,
        "dr": 0.06594158205922018,
        "curvature": 0.0006265681065710102,
        "omegaPlus": 0.8786345428882256,
        "omegaMinus": 0.9075401087048948
      },
      "ratio3": 0.5991232599091182,
      "ratio10": 0.9306076448405626
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.7,
        "g": 2.1
      },
      "r": 0.8,
      "stable": {
        "R": 6.725865487940608,
        "dr": 0.05706153769780564,
        "curvature": 0.00020436023204184855,
        "omegaPlus": 0.8857489357605303,
        "omegaMinus": 0.8979668141299826
      },
      "ratio3": 0.5991232599091182,
      "ratio10": 0.9306076448405626
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.7,
        "g": 2.1
      },
      "r": 1,
      "stable": null,
      "ratio3": 0.5991232599091182,
      "ratio10": 0.9306076448405626
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.25
      },
      "r": 0.65,
      "stable": null,
      "ratio3": 0.6806654901107718,
      "ratio10": 0.976949686271945
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.25
      },
      "r": 0.7,
      "stable": {
        "R": 3.527605674974621,
        "dr": 0.06363893130820197,
        "curvature": 0.0017004136257236116,
        "omegaPlus": 0.7961989789105982,
        "omegaMinus": 0.8592980767238998
      },
      "ratio3": 0.6806654901107718,
      "ratio10": 0.976949686271945
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.25
      },
      "r": 0.8,
      "stable": {
        "R": 4.9690164407715205,
        "dr": 0.06706317591378963,
        "curvature": 0.0005800880645128189,
        "omegaPlus": 0.8131251967799379,
        "omegaMinus": 0.8364376032176184
      },
      "ratio3": 0.6806654901107718,
      "ratio10": 0.976949686271945
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.25
      },
      "r": 1,
      "stable": null,
      "ratio3": 0.6806654901107718,
      "ratio10": 0.976949686271945
    }
  ],
  "rows": [
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717358785249543,
      "maxE": 0.0011603080992885761,
      "maxP": 2.9998014152277324e-15,
      "minR": 3.9443037339519083,
      "maxR": 4.481069714893333,
      "last": 4.076035411292923,
      "tailMean": 4.290702960206046,
      "angleRange": [
        -4.282564205677105e-16,
        5.117954664226742e-17
      ],
      "samples": [
        [
          4,
          4.476922560540148,
          -2.3464355046736395e-21
        ],
        [
          24,
          4.380082774718133,
          1.0705805971849021e-19
        ],
        [
          44,
          4.245867093637788,
          -3.217846804565695e-19
        ],
        [
          64,
          4.1757007382668245,
          1.2707927652748193e-18
        ],
        [
          84,
          4.103762964176075,
          4.619606225676782e-18
        ],
        [
          104,
          3.972291211483175,
          3.3307619189564073e-18
        ],
        [
          124,
          3.960555480612534,
          -3.460484466589489e-18
        ],
        [
          144,
          4.085044967229409,
          1.2414928815088783e-17
        ],
        [
          164,
          4.169859147750062,
          2.807080797154574e-17
        ],
        [
          184,
          4.235904816341348,
          4.658294409897399e-17
        ],
        [
          204,
          4.354545732954624,
          4.292897153968754e-17
        ],
        [
          224,
          4.47070327159645,
          1.8251367368474455e-17
        ],
        [
          244,
          4.452620895528724,
          -3.1951709548648944e-17
        ],
        [
          264,
          4.3159981539415835,
          -6.102805392448278e-17
        ],
        [
          284,
          4.208344019035168,
          -1.7033857883527299e-16
        ],
        [
          304,
          4.150232984817184,
          -3.226294585936291e-16
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 3.679148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717564874627248,
      "maxE": 0.0010897632311976935,
      "maxP": 4.893636700437031e-15,
      "minR": 3.6657096109882175,
      "maxR": 4.686429855080371,
      "last": 4.5610009329400825,
      "tailMean": 4.0326201442786775,
      "angleRange": [
        -1.1950649938931995e-16,
        1.1064599815361192e-17
      ],
      "samples": [
        [
          4,
          3.6823170921688204,
          -3.3703374484144546e-20
        ],
        [
          24,
          3.7492232300309163,
          1.082791797374392e-18
        ],
        [
          44,
          4.058782548054665,
          3.4367902350416348e-18
        ],
        [
          64,
          4.389788755617854,
          3.2985723839404997e-18
        ],
        [
          84,
          4.580027531067943,
          2.1427028164548706e-18
        ],
        [
          104,
          4.658426043364084,
          -1.4344354848295169e-18
        ],
        [
          124,
          4.686429855080371,
          -5.087454891268194e-18
        ],
        [
          144,
          4.644788454842443,
          -7.229606617351584e-18
        ],
        [
          164,
          4.48133221008295,
          -1.7499747880503286e-18
        ],
        [
          184,
          4.163373268387257,
          7.665610182337035e-18
        ],
        [
          204,
          3.8195674147991303,
          8.730706497846568e-18
        ],
        [
          224,
          3.6974714138204376,
          7.734017478263444e-18
        ],
        [
          244,
          3.6666901368322717,
          3.846169997323191e-18
        ],
        [
          264,
          3.8130208285403464,
          1.0044878736264513e-18
        ],
        [
          284,
          4.169635640227475,
          -3.1845534920116394e-17
        ],
        [
          304,
          4.437153993409938,
          -7.185524917468826e-17
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 1.5707963267948966,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717358785250108,
      "maxE": 0.0006329243007309193,
      "maxP": 9.882374003301066e-15,
      "minR": 2.380369837309898,
      "maxR": 4.479148619063199,
      "last": 2.380369837309898,
      "tailMean": 3.743319753237081,
      "angleRange": [
        -1.3249421104792805e-15,
        1.1610462437156743e-16
      ],
      "samples": [
        [
          4,
          4.477268926375533,
          -2.357207802272754e-19
        ],
        [
          24,
          4.399664091304663,
          -2.9283656611437784e-18
        ],
        [
          44,
          4.153682465962916,
          -5.265098454022571e-18
        ],
        [
          64,
          3.6490284201561107,
          -3.1487027179830323e-18
        ],
        [
          84,
          3.0907758004605825,
          1.025273514112941e-17
        ],
        [
          104,
          2.666084701216721,
          9.79078678218882e-17
        ],
        [
          124,
          2.846093503646097,
          9.544887336793384e-17
        ],
        [
          144,
          3.264291750755829,
          1.1610462437156743e-16
        ],
        [
          164,
          3.757180115264937,
          6.814404342930389e-17
        ],
        [
          184,
          4.07633710242885,
          -1.2128853724980152e-17
        ],
        [
          204,
          4.357968997448543,
          -8.842196054384677e-17
        ],
        [
          224,
          4.472340933369672,
          -2.548556783477051e-16
        ],
        [
          244,
          4.29434685915164,
          -4.29717334954234e-16
        ],
        [
          264,
          3.7985652642514713,
          -6.396920405898717e-16
        ],
        [
          284,
          3.1792871635752364,
          -8.894240910811986e-16
        ],
        [
          304,
          2.5111999133718763,
          -1.1461283561627311e-15
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 1.731,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717358785250042,
      "maxE": 0.0006485859316470721,
      "maxP": 6.2175796603212995e-15,
      "minR": 2.4002391745970955,
      "maxR": 4.494444357315475,
      "last": 2.4002391745970955,
      "tailMean": 3.760203198866345,
      "angleRange": [
        -2.707454078838208e-15,
        2.7298508990340432e-17
      ],
      "samples": [
        [
          4,
          4.481181756721947,
          2.5071596102255503e-19
        ],
        [
          24,
          4.413635846210427,
          7.796736391499644e-19
        ],
        [
          44,
          4.146937412924197,
          2.382007662766328e-19
        ],
        [
          64,
          3.625247448480759,
          -1.1126420125798068e-18
        ],
        [
          84,
          3.0829162565754933,
          -5.083119882643284e-18
        ],
        [
          104,
          2.666230739763658,
          -2.1157195778791896e-18
        ],
        [
          124,
          2.8739410921626596,
          2.7298508990340432e-17
        ],
        [
          144,
          3.311351382898156,
          -4.872621789655107e-17
        ],
        [
          164,
          3.793522487128082,
          -1.3430152159860373e-16
        ],
        [
          184,
          4.1121992767735565,
          -2.1129903873222736e-16
        ],
        [
          204,
          4.390615601142817,
          -3.805444468692296e-16
        ],
        [
          224,
          4.494235193553688,
          -5.62037241859608e-16
        ],
        [
          244,
          4.304610164695049,
          -7.96545047504443e-16
        ],
        [
          264,
          3.8005120843577687,
          -1.0195817484842073e-15
        ],
        [
          284,
          3.1782401347818077,
          -1.4294582361736153e-15
        ],
        [
          304,
          2.5169582902295393,
          -2.2602700134409122e-15
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0.73,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717358261828537,
      "maxE": 0.0011603117569676247,
      "maxP": 3.646935549818075e-15,
      "minR": 3.944099730536741,
      "maxR": 4.480204942943904,
      "last": 4.076851103303648,
      "tailMean": 4.290370513660765,
      "angleRange": [
        0.7299997055486912,
        0.7301725101980522
      ],
      "samples": [
        [
          4,
          4.47692593629085,
          0.7300000113264783
        ],
        [
          24,
          4.380200125259188,
          0.7300003522727152
        ],
        [
          44,
          4.246249286609648,
          0.7300033980015037
        ],
        [
          64,
          4.176186893489855,
          0.7300005692244996
        ],
        [
          84,
          4.104116034680132,
          0.7300023287056556
        ],
        [
          104,
          3.9726407972306697,
          0.7300074167218691
        ],
        [
          124,
          3.960022343773874,
          0.7300144992610711
        ],
        [
          144,
          4.083888359559458,
          0.7300251296308693
        ],
        [
          164,
          4.168205260182625,
          0.7300292245407033
        ],
        [
          184,
          4.234038423027098,
          0.7300358174990647
        ],
        [
          204,
          4.353407183202693,
          0.7300530836833978
        ],
        [
          224,
          4.469762945893685,
          0.7300710705048983
        ],
        [
          244,
          4.452179144671497,
          0.7300885727270554
        ],
        [
          264,
          4.316081854697038,
          0.7301006166087075
        ],
        [
          284,
          4.209496813128953,
          0.7301239343189339
        ],
        [
          304,
          4.151349386285769,
          0.7301492461282936
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0.73,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0.025
      },
      "E0": 8.727358261828535,
      "maxE": 0.0011262777442678784,
      "maxP": 6.017165128310571e-15,
      "minR": 4.426421984503303,
      "maxR": 5.479484738363952,
      "last": 4.426421984503303,
      "tailMean": 4.980488310282018,
      "angleRange": [
        -3.1130520802527344,
        3.1318876876003805
      ],
      "samples": [
        [
          4,
          4.480761628066554,
          0.7713829199895028
        ],
        [
          24,
          4.499196511315827,
          0.9611225112388744
        ],
        [
          44,
          4.60970916929892,
          1.1472126593529657
        ],
        [
          64,
          4.834858875737566,
          1.3195033438245745
        ],
        [
          84,
          5.099626386227016,
          1.4772936869866486
        ],
        [
          104,
          5.317142627049955,
          1.6206026417845292
        ],
        [
          124,
          5.44310298118989,
          1.755738377878543
        ],
        [
          144,
          5.479484738363952,
          1.8866303879153716
        ],
        [
          164,
          5.442887868142205,
          2.0166714706125424
        ],
        [
          184,
          5.357163941484508,
          2.149284737810943
        ],
        [
          204,
          5.261094872504561,
          2.285302870859584
        ],
        [
          224,
          5.150543734104883,
          2.4274866258572336
        ],
        [
          244,
          5.034012860901091,
          2.5765893202260326
        ],
        [
          264,
          4.871039422571848,
          2.7363318080035506
        ],
        [
          284,
          4.666852150010808,
          2.9079127373874214
        ],
        [
          304,
          4.474876911678656,
          3.0937994097421
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.04,
        "T": 320,
        "tangent": 0
      },
      "E0": 8.717358785249543,
      "maxE": 0.0002890398934578542,
      "maxP": 3.643465828043995e-15,
      "minR": 3.944239547086469,
      "maxR": 4.480930588265869,
      "last": 4.076856766448932,
      "tailMean": 4.29059651320312,
      "angleRange": [
        -1.9316285200014664e-16,
        3.1185992664802006e-17
      ],
      "samples": [
        [
          4,
          4.476921709979779,
          2.8819726875467552e-21
        ],
        [
          24,
          4.380070888185681,
          9.588709078963635e-20
        ],
        [
          44,
          4.245728718766798,
          1.6832415750802611e-18
        ],
        [
          64,
          4.175721434452988,
          2.3039722335700056e-18
        ],
        [
          84,
          4.103959761897041,
          2.796886264855253e-18
        ],
        [
          104,
          3.9723842045220605,
          1.2937096610215296e-18
        ],
        [
          124,
          3.960496746915352,
          -3.3075877678174306e-18
        ],
        [
          144,
          4.084846709200629,
          -4.617611717274779e-18
        ],
        [
          164,
          4.169821019156329,
          -2.0084127744605363e-18
        ],
        [
          184,
          4.235703663640035,
          1.569018380303786e-18
        ],
        [
          204,
          4.3538310106292215,
          3.980936912668715e-18
        ],
        [
          224,
          4.470281719994124,
          2.6869435366567337e-18
        ],
        [
          244,
          4.452743386810318,
          -3.4307581159054234e-18
        ],
        [
          264,
          4.316410546913498,
          5.049140006995235e-18
        ],
        [
          284,
          4.207964179018873,
          2.2072890821510266e-17
        ],
        [
          304,
          4.150300596206671,
          -6.783562726003179e-17
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0,
        "M": 16,
        "dt": 0.08,
        "T": 90,
        "tangent": 0
      },
      "E0": 5.044308376210765,
      "maxE": 0.0008940187167748581,
      "maxP": 0,
      "minR": 0.4108042612020933,
      "maxR": 4.479148619063199,
      "last": 0.8637035091307887,
      "tailMean": 1.1729243209910236,
      "angleRange": [
        -3.141592653589793,
        3.141592653589793
      ],
      "samples": [
        [
          4,
          4.4260687927550855,
          4.86333693974214e-20
        ],
        [
          24,
          2.1225134545863162,
          2.0280544333053656e-18
        ],
        [
          44,
          2.79527573497124,
          -3.141592653589793
        ],
        [
          64,
          1.5566736393912168,
          -1.3129584020705103e-18
        ],
        [
          84,
          0.7145137628074505,
          -3.141592653589793
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 1.1,
        "M": 16,
        "dt": 0.08,
        "T": 180,
        "tangent": 0
      },
      "E0": 10.816244733271766,
      "maxE": 0.0010627966228842212,
      "maxP": 2.916872670718487e-15,
      "minR": 4.479148619063199,
      "maxR": 17.459114338920433,
      "last": 17.459114338920433,
      "tailMean": 13.901031119116086,
      "angleRange": [
        -4.2979127588837255e-20,
        4.069196444380167e-17
      ],
      "samples": [
        [
          4,
          4.504802627262952,
          -4.2979127588837255e-20
        ],
        [
          24,
          5.217981242871148,
          1.5788736198594358e-18
        ],
        [
          44,
          6.5533516984384015,
          5.905546158272599e-18
        ],
        [
          64,
          8.099451961300941,
          1.1225505384826638e-17
        ],
        [
          84,
          9.701288322926715,
          1.6740568335001307e-17
        ],
        [
          104,
          11.31178168487896,
          2.113759817112561e-17
        ],
        [
          124,
          12.930119032656036,
          3.04677266858042e-17
        ],
        [
          144,
          14.546930334486621,
          3.1471497828023715e-17
        ],
        [
          164,
          16.166410754480527,
          3.096372678910028e-17
        ]
      ]
    },
    {
      "o": {
        "L": 28,
        "K": 22,
        "sigma": 0.7,
        "g": 2.1,
        "R": 5.15,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 320,
        "tangent": 0
      },
      "E0": 9.083476077738458,
      "maxE": 0.0012650836931259457,
      "maxP": 4.156189404867953e-15,
      "minR": 5.051494682895665,
      "maxR": 5.412443260115852,
      "last": 5.117768308375066,
      "tailMean": 5.219290033185983,
      "angleRange": [
        -1.8135727657598139e-16,
        5.166495538225052e-18
      ],
      "samples": [
        [
          4,
          5.149872265122716,
          6.791654828645285e-22
        ],
        [
          24,
          5.118110104432612,
          4.3099045617730393e-19
        ],
        [
          44,
          5.097580725956141,
          2.5610402280645424e-18
        ],
        [
          64,
          5.158177162501435,
          5.02043687515125e-18
        ],
        [
          84,
          5.274866561683204,
          4.162544855521689e-18
        ],
        [
          104,
          5.380531154403428,
          8.312194120415701e-19
        ],
        [
          124,
          5.411907044777614,
          -3.391354570644406e-18
        ],
        [
          144,
          5.376659334899825,
          -6.1466084942497045e-18
        ],
        [
          164,
          5.324329509536109,
          -5.334233266397624e-18
        ],
        [
          184,
          5.304720236503331,
          -7.935438429026444e-18
        ],
        [
          204,
          5.326408950032894,
          -1.561909326135167e-17
        ],
        [
          224,
          5.331778210999103,
          -2.405205187350262e-17
        ],
        [
          244,
          5.270688421725241,
          -3.369031064969633e-17
        ],
        [
          264,
          5.156393194841707,
          -3.381247561118719e-17
        ],
        [
          284,
          5.0599938707637,
          -4.955652563525833e-17
        ],
        [
          304,
          5.064391769090825,
          -1.1203915656900884e-16
        ]
      ]
    },
    {
      "o": {
        "L": 36,
        "K": 28,
        "sigma": 0.55,
        "g": 2.1,
        "R": 4.479148619063199,
        "theta": 0,
        "phase": 0,
        "I": 6,
        "r": 0.7,
        "M": 16,
        "dt": 0.08,
        "T": 160,
        "tangent": 0
      },
      "E0": 8.717363266772336,
      "maxE": 0.00116053007122352,
      "maxP": 3.630715013745276e-15,
      "minR": 3.944370594674022,
      "maxR": 4.479148619063199,
      "last": 4.158985443753075,
      "tailMean": 4.033744429129693,
      "angleRange": [
        -6.640318471047026e-17,
        4.309605517470289e-17
      ],
      "samples": [
        [
          4,
          4.476920871814844,
          1.2616168556980754e-20
        ],
        [
          24,
          4.380027000576313,
          1.0385069426754185e-18
        ],
        [
          44,
          4.245837250857399,
          4.324427119854181e-18
        ],
        [
          64,
          4.175292216875582,
          9.789321954976329e-18
        ],
        [
          84,
          4.103301618394228,
          2.08911767197666e-17
        ],
        [
          104,
          3.972056900028651,
          3.028951039715677e-17
        ],
        [
          124,
          3.9604944904374912,
          -9.151397826792464e-19
        ],
        [
          144,
          4.085211977396735,
          -5.3609351274969325e-17
        ]
      ]
    }
  ],
  "control": [
    {
      "attractionExponent": 2,
      "repulsionExponent": 1,
      "curvature": -0.02,
      "min": 4.4,
      "max": 30.01160681219791,
      "final": 30.01160681219791
    },
    {
      "attractionExponent": 1,
      "repulsionExponent": 2,
      "curvature": 0.02,
      "min": 3.647050682755428,
      "max": 4.4,
      "final": 3.656989119003777
    },
    {
      "attractionExponent": 3,
      "repulsionExponent": 1,
      "curvature": -0.04,
      "min": 4.4,
      "max": 30.000420561072968,
      "final": 30.000420561072968
    },
    {
      "attractionExponent": 2,
      "repulsionExponent": 3,
      "curvature": 0.02,
      "min": 3.6666667410610243,
      "max": 4.4,
      "final": 3.6686285808462045
    }
  ],
  "smallRoot": null
}
```

## Reproduce
Extract code to Node.js and execute. Ran in JavaScript tool sandbox. All conservation assertions passed if this receipt was emitted.
```js
function experiment(){
 const PI=Math.PI;
 function grid(L,K,sigma){
  let x=[],y=[],k=[],w=[];for(let a=-K;a<=K;a++)for(let b=-K;b<=K;b++){let u=2*PI*a/L,v=2*PI*b/L,z=u*u+v*v;x.push(u);y.push(v);k.push(z);w.push(Math.exp(-sigma*sigma*z/2)/L)}
  return {x,y,k,w,n:k.length};
 }
 function modes(o,R,theta=0){
  let {g,L,K,sigma}=o,{x,y,k,w,n}=grid(L,K,sigma),c=new Float64Array(n),s=new Float64Array(n),a=new Float64Array(n);
  for(let j=0;j<n;j++){a[j]=x[j]*Math.cos(theta)+y[j]*Math.sin(theta);c[j]=Math.cos(a[j]*R);s[j]=Math.sin(a[j]*R)}
  function mode(p){
   function ev(d){let G=0,D=0,Q=0;for(let j=0;j<n;j++){let h=w[j]**2*(1+p*c[j]),z=k[j]+d;G+=h/z;D+=h/z**2;Q-=w[j]**2*p*a[j]*s[j]/z}return [0.5+d-g*g*G,D,Q]}
   if(ev(1e-9)[0]>0||ev(1)[0]<0)return null;
   let l=1e-9,h=1;for(let j=0;j<42;j++){let m=(l+h)/2;if(ev(m)[0]>0)h=m;else l=m}let d=(l+h)/2,[err,D,Q]=ev(d),omega=Math.sqrt(1-d),Z=1+g*g*D;
   return {d,omega,Z,derivative:-g*g*Q/(2*omega*Z),err};
  }
  return [mode(1),mode(-1)];
 }
 function ratio(o,R,theta=0){let [a,b]=modes(o,R,theta);return a&&b?-a.derivative/b.derivative:null}
 function root(o,r,lo,hi){let f=ratio(o,lo)-r; if(f*(ratio(o,hi)-r)>0)return null;for(let j=0;j<30;j++){let m=(lo+hi)/2;if((ratio(o,m)-r)*f>0)lo=m;else hi=m}let R=(lo+hi)/2,[a,b]=modes(o,R),dr=(ratio(o,R+.01)-ratio(o,R-.01))/.02;return {R,dr,curvature:-b.derivative*dr,omegaPlus:a.omega,omegaMinus:b.omega};}
 const base={L:28,K:22,sigma:.55,g:2.1},scan=[];
 for(let o of [base,{...base,L:36,K:28},{...base,sigma:.7},{...base,g:2.25}]){
  for(let r of [.65,.7,.8,1]){
   let stable=root(o,r,3.2,10);scan.push({o,r,stable,ratio3:ratio(o,3.2),ratio10:ratio(o,10)});
  }
 }
 const eq=scan.find(q=>q.o===base&&q.r===.7).stable;
 function run(extra){
  let o={...base,R:eq.R+.4,theta:0,phase:0,I:6,r:.7,M:16,dt:.08,T:320,tangent:0,...extra};
  let {R,theta,phase,I,r,M,dt,T,tangent,g,L,K,sigma}=o,{x:kx,y:ky,k,w,n}=grid(L,K,sigma),freq=k.map(z=>1+z);
  let x=[-R*Math.cos(theta)/2,-R*Math.sin(theta)/2,R*Math.cos(theta)/2,R*Math.sin(theta)/2],p=[M*tangent*Math.sin(theta),-M*tangent*Math.cos(theta),-M*tangent*Math.sin(theta),M*tangent*Math.cos(theta)],q=[0,0],b=[0,0],B=[0,0],F=[0,0,0,0];
  let ur=new Float64Array(n),ui=new Float64Array(n),vr=new Float64Array(n),vi=new Float64Array(n),fr=new Float64Array(n),fi=new Float64Array(n);
  let modes0=modes(o,R,theta);
  for(let h=0;h<2;h++){let sign=h?-1:1,m=modes0[h],action=I*(h?r:1),ph=h?phase:0;if(action===0)continue;if(!m)throw Error("missing mode");let amp=Math.sqrt(2*action/(m.omega*m.Z)),qc=amp*Math.cos(ph)/Math.sqrt(2),bc=-amp*m.omega*Math.sin(ph)/Math.sqrt(2);q[0]+=qc;q[1]+=sign*qc;b[0]+=bc;b[1]+=sign*bc;
   for(let j=0;j<n;j++){let t=kx[j]*x[0]+ky[j]*x[1],t2=-t,fac=-g*w[j]/(k[j]+m.d),re=fac*(Math.cos(t)+sign*Math.cos(t2)),im=-fac*(Math.sin(t)+sign*Math.sin(t2));ur[j]+=re*qc;ui[j]+=im*qc;vr[j]+=re*bc;vi[j]+=im*bc;}
  }
  function force(){
   B[0]=-1.5*q[0];B[1]=-1.5*q[1];F.fill(0);let cou=0;
   for(let j=0;j<n;j++){
    let a=kx[j]*x[0]+ky[j]*x[1],d=kx[j]*x[2]+ky[j]*x[3],c0=Math.cos(a),s0=Math.sin(a),c1=Math.cos(d),s1=Math.sin(d),z=g*w[j],h0=z*(ur[j]*c0-ui[j]*s0),h1=z*(ur[j]*c1-ui[j]*s1);
    B[0]-=h0;B[1]-=h1;cou+=q[0]*h0+q[1]*h1;
    let f0=z*q[0]*(ur[j]*s0+ui[j]*c0),f1=z*q[1]*(ur[j]*s1+ui[j]*c1);F[0]+=kx[j]*f0;F[1]+=ky[j]*f0;F[2]+=kx[j]*f1;F[3]+=ky[j]*f1;
    fr[j]=-freq[j]*ur[j]-z*(q[0]*c0+q[1]*c1);fi[j]=-freq[j]*ui[j]+z*(q[0]*s0+q[1]*s1);
   }return cou;
  }
  function ledger(cou){let e=cou,px=p[0]+p[2],py=p[1]+p[3];for(let j=0;j<4;j++)e+=p[j]**2/(2*M);for(let j=0;j<2;j++)e+=(b[j]**2+1.5*q[j]**2)/2;for(let j=0;j<n;j++){e+=(vr[j]**2+vi[j]**2+freq[j]*(ur[j]**2+ui[j]**2))/2;let z=vr[j]*ui[j]-vi[j]*ur[j];px+=kx[j]*z;py+=ky[j]*z;}return [e,px,py]}
  let cou=force(),[E0,P0x,P0y]=ledger(cou),maxE=0,maxP=0,minR=R,maxR=R,samples=[],last=R,amin=theta,amax=theta;
  let N=Math.round(T/dt),step=Math.max(1,Math.round(4/dt));
  for(let i=1;i<=N;i++){
   for(let j=0;j<n;j++){vr[j]+=.5*dt*fr[j];vi[j]+=.5*dt*fi[j];ur[j]+=dt*vr[j];ui[j]+=dt*vi[j]}
   for(let j=0;j<2;j++){b[j]+=.5*dt*B[j];q[j]+=dt*b[j]}
   for(let j=0;j<4;j++){p[j]+=.5*dt*F[j];x[j]+=dt*p[j]/M}
   cou=force();
   for(let j=0;j<n;j++){vr[j]+=.5*dt*fr[j];vi[j]+=.5*dt*fi[j]}
   for(let j=0;j<2;j++)b[j]+=.5*dt*B[j];
   for(let j=0;j<4;j++)p[j]+=.5*dt*F[j];
   if(i%step===0||i===N){let [e,px,py]=ledger(cou),dx=x[2]-x[0],dy=x[3]-x[1],rr=Math.hypot(dx,dy),a=Math.atan2(dy,dx);maxE=Math.max(maxE,Math.abs(e/E0-1));maxP=Math.max(maxP,Math.hypot(px-P0x,py-P0y));last=rr;minR=Math.min(minR,rr);maxR=Math.max(maxR,rr);amin=Math.min(amin,a);amax=Math.max(amax,a);samples.push([i*dt,rr,a]);}
  }
  if(maxE>.02||maxP>1e-8)throw Error(JSON.stringify({o,maxE,maxP}));
  let tail=samples.filter(a=>a[0]>T/2);return {o,E0,maxE,maxP,minR,maxR,last,tailMean:tail.reduce((a,b)=>a+b[1],0)/tail.length,angleRange:[amin,amax],samples:samples.filter((_,j)=>j%5===0)};
 }
 let rows=[];
 for(let extra of [{},{R:eq.R-.4},{phase:PI/2},{phase:1.731},{theta:.73},{theta:.73,tangent:.025},{dt:.04},{r:0,T:90},{r:1.1,T:180},{sigma:.7,R:5.15},{L:36,K:28,T:160}])rows.push(run(extra));
 // generic conservative power-law competition, normalized at R=4, equal forces there
 let control=[];for(let [a,b] of [[2,1],[1,2],[3,1],[2,3]]){let C=.08,R=4.4,v=0,dt=.04,T=320,M=16,min=R,max=R;let f=r=>C*((4/r)**b-(4/r)**a);for(let i=0;i<T/dt;i++){v+=dt*f(R)/M;R+=dt*v;v+=dt*f(R)/M;min=Math.min(min,R);max=Math.max(max,R);if(R<.5||R>30)break;}control.push({attractionExponent:a,repulsionExponent:b,curvature:C*(b-a)/4,min,max,final:R});}
 return {eq,scan,rows,control,smallRoot:root(base,.65,2,2.5)};
}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE
Audit actual radial confinement and dependence on prepared mode action ratio, distinct from universal selection. Do not infer an RH spectrum from competing forces. Next candidate: move beyond this two-mode mechanism to scale-free many-resonator dynamics, asking whether the distribution of independently generated actions and lengths selects a discrete scaling factor robust to generic controls; retire this wave-pair route as a standalone universal selector unless a new premise is independently justified. Preserve evidence and schedules.
