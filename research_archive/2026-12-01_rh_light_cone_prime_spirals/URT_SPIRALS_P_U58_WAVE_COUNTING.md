# P-U58 — Size-scaled reciprocal wave counting and imposed spiral controls
2026-12-04. Manager handoff; independent audit pending. Resume P-U57 8c49426d44436599da47255d876370f6336daf0f. Preflight root AGENTS, leading state/log/protocol/continuity, BOARD db127a7e6086265b4473adb0c286b92da9180331, URT_SPIRALS, SPIRAL_INTERACTIONS, SPIRAL_COMPUTATION retrieved (some leading output truncated); local AGENTS absent; unrelated Cathedral CI PASS 47318348396, not verification of this note. Independent physical objective supersedes Cathedral queue. Prior evidence and schedules preserved.

Hypothesis: a reciprocal scalar-wave field with locally coupled passive resonators might generate an extensive exponential spectral hierarchy, rather than conventional power-law wave counting. To isolate the spectral mechanism from the nonlinear mobile P-U57 time series, use its equilibrium linearization with resonators pinned at lattice sites and point (not cubic) interpolation. This is a simpler new declared model, not a reproduction of P-U57. No arithmetic enters baseline periodic/random geometry. Dimensionless a=c=oscillator mass=1, oscillator squared frequency w2=1.4, g=2, density 1/64. Fixed density sizes L=16,32,64. Positive canonical energy H=(||v||²+u^T D u+||w||²+w2||q-g S u||²)/2; D is periodic nearest-neighbor positive Laplacian, S samples at distinct sites. Hamiltonian conservation exact in continuous time. Bare power controls D^a for a=.5,1.5, g=0, are nonlocal and not claimed causal physical models. Massless zero mode retained in counts. Finite lattice group velocity bounded for bare nearest-neighbor waves; no strict continuum causal claim.

Exact counting restriction: stiffness K=[[D+w2 g² S^T S,-w2 g S^T],[-w2 g S,w2 I]]. For lambda=omega²>0 away from bare eigenvalues and w2, Schur complement after eliminating oscillator block is D-lambda I-h S^T S with h=w2*g²*lambda/(w2-lambda). Introduce symmetric block [D-lambda I,S^T; S,(1/h)I]. Congruence/inertia from eliminating either diagonal block gives N_K(lambda)=N_D(lambda)+nneg((1/h)I-S(D-lambda I)^(-1)S^T), since nneg(w2-lambda I)=nneg((1/h)I) for positive lambda. Thus 0<=N_K-N_D<=M at every non-pole threshold, extends to strict counts at poles by left continuity. This is a finite exact obstruction to a new bulk exponential hierarchy from a subextensive number M=o(L²) of passive local resonators, and an absolute density bound for fixed M/L². Does NOT rule out other nonlinear, active, unbounded-degree, nonlocal, or unbounded-frequency continuum systems, and does not prove that finite density cannot mimic an exponential on a finite band. Bare acoustic dispersion near k=0 gives N_D(omega²)/L²~omega²/(4pi) in the thermodynamic then low-frequency limit; D^a gives omega^(2/a)/(4pi). This follows directly by counting area of the small disk |k|<omega^(1/a). No exponential prime-count law input. A periodic long-wave mode with uniform leading field and q=g u has mass per cell 1+rho*g² and leading effective wave speed c/sqrt(1+rho*g²); this is a candidate continuum homogenization prediction, not a measured or established rate here.

Experiment: 13 thresholds omega=.29+.0517i, i=0..12, log(count density) regressed separately against log omega and omega with same observations, no fitted physical parameters. Fit residual is descriptive only, not a universal-law model selection or prime-count test. Free and power controls have uncoupled resonators, none below this frequency band. Random positions use one seeded realization per size. Exact inertia computed from Fourier Green function, symmetric diagonal-pivot elimination with small-pivot fail check; not interval-certified. Independent dense cyclic Jacobi eigenvectors for L=12,M=8 at 37 thresholds per family; checks residual/norm/positivity and exact matching of counts. Participation 1/((L²+M) sum v_i^4) on Euclidean unit eigenvector, oscillator weight sum of resonator components squared. Degenerate eigenvectors can rotate: participation is basis-sensitive; use only as descriptive diagnostic.

Separate imposed-geometry controls, NOT independent arithmetic emergence: two interpenetrating planar arms with matched radii r=.40L sqrt(2/p_j); arm A angle 4 log p_j (finite prime-log phase spiral at a chosen log-time); arm B angle 2pi*j/phi²+pi/3 (golden angular rotation, not a continuous golden logarithmic spiral). Compare non-golden sqrt(2)-1 angular increment and eight independently randomized angles on matched radii; eight uniform random controls. Snap to nearest site then resolve collisions by nearest unused periodic site with deterministic tie-break. This alters exact radii; no pitch/time optimization, no golden tunnel winding. Both arms couple through the field; not independent prescribed phase oscillators. Compare RMS counts against the imposed golden/prime case over 37 fixed thresholds .19+.07131i. The spiral input is deliberately separated from independent random/periodic experiment. No direct empirical measurement, no significance claim, no RH proof. The code reports all configurations and raw counts.

Manager: use rank restriction only at its stated scope; don't notify on this exploratory model comparison. Next test: independently evolving resonator population with variable scale distribution, where the rank-per-area restriction may no longer suppress new spectral structure; require actual creation/energy conservation law, avoid encoding primes and separate excitation-spectrum measurement from total mode counting. No peer file edits, no new CI check. No direct golden tunnel test yet.

## Executed JavaScript receipt
```json
{
  "freqs": [
    0.29,
    0.3417,
    0.39339999999999997,
    0.4451,
    0.4968,
    0.5485,
    0.6002000000000001,
    0.6518999999999999,
    0.7036,
    0.7553000000000001,
    0.8069999999999999,
    0.8587,
    0.9104000000000001
  ],
  "scaling": [
    {
      "L": 16,
      "kind": "periodic",
      "power": {
        "slope": 2.553858609160027,
        "rmse": 0.2900603690233417
      },
      "exponential": {
        "slope": 4.447896607960562,
        "rmse": 0.3758001085111675
      },
      "densityAtLast": 0.08984375
    },
    {
      "L": 16,
      "kind": "random",
      "power": {
        "slope": 2.552879596508019,
        "rmse": 0.29691376424961957
      },
      "exponential": {
        "slope": 4.416888429311938,
        "rmse": 0.39360310470172594
      },
      "densityAtLast": 0.0859375
    },
    {
      "L": 16,
      "kind": "free",
      "power": {
        "slope": 2.340651071312918,
        "rmse": 0.3122896043328506
      },
      "exponential": {
        "slope": 4.085345206194941,
        "rmse": 0.37788854960754004
      },
      "densityAtLast": 0.08203125
    },
    {
      "L": 16,
      "kind": "powerHalf",
      "power": {
        "slope": 2.5877380546628452,
        "rmse": 0.541987462720507
      },
      "exponential": {
        "slope": 4.950868791857732,
        "rmse": 0.4418595684193301
      },
      "densityAtLast": 0.05078125
    },
    {
      "L": 16,
      "kind": "powerOneHalf",
      "power": {
        "slope": 1.3492487907556963,
        "rmse": 0.1734052822173792
      },
      "exponential": {
        "slope": 2.483143641461351,
        "rmse": 0.1480109907680796
      },
      "densityAtLast": 0.08203125
    },
    {
      "L": 32,
      "kind": "periodic",
      "power": {
        "slope": 2.099659625443236,
        "rmse": 0.08566550072274559
      },
      "exponential": {
        "slope": 3.7592553645511924,
        "rmse": 0.13231863646471623
      },
      "densityAtLast": 0.0810546875
    },
    {
      "L": 32,
      "kind": "random",
      "power": {
        "slope": 2.106504854100071,
        "rmse": 0.08355451686621458
      },
      "exponential": {
        "slope": 3.7754823190361875,
        "rmse": 0.12686965969707137
      },
      "densityAtLast": 0.0810546875
    },
    {
      "L": 32,
      "kind": "free",
      "power": {
        "slope": 1.8961792184736557,
        "rmse": 0.10677194151065124
      },
      "exponential": {
        "slope": 3.4092547212786184,
        "rmse": 0.12668842713496364
      },
      "densityAtLast": 0.0673828125
    },
    {
      "L": 32,
      "kind": "powerHalf",
      "power": {
        "slope": 3.9064942829923197,
        "rmse": 0.282817293852012
      },
      "exponential": {
        "slope": 7.036414102118586,
        "rmse": 0.3050288361444736
      },
      "densityAtLast": 0.0595703125
    },
    {
      "L": 32,
      "kind": "powerOneHalf",
      "power": {
        "slope": 1.247208597950165,
        "rmse": 0.09096955646055908
      },
      "exponential": {
        "slope": 2.2461056383164495,
        "rmse": 0.0983358482236405
      },
      "densityAtLast": 0.0673828125
    },
    {
      "L": 64,
      "kind": "periodic",
      "power": {
        "slope": 2.124551009748228,
        "rmse": 0.04073352213145965
      },
      "exponential": {
        "slope": 3.7860683990593973,
        "rmse": 0.1308186229081918
      },
      "densityAtLast": 0.081787109375
    },
    {
      "L": 64,
      "kind": "random",
      "power": {
        "slope": 2.1381283702890177,
        "rmse": 0.023423127485827686
      },
      "exponential": {
        "slope": 3.810010678220736,
        "rmse": 0.1275669751597141
      },
      "densityAtLast": 0.080810546875
    },
    {
      "L": 64,
      "kind": "free",
      "power": {
        "slope": 2.091264210949965,
        "rmse": 0.0432581765766599
      },
      "exponential": {
        "slope": 3.717628037820475,
        "rmse": 0.139233849391469
      },
      "densityAtLast": 0.071533203125
    },
    {
      "L": 64,
      "kind": "powerHalf",
      "power": {
        "slope": 4.320986307562368,
        "rmse": 0.2109664305922603
      },
      "exponential": {
        "slope": 7.620197248213533,
        "rmse": 0.39283688178743076
      },
      "densityAtLast": 0.056884765625
    },
    {
      "L": 64,
      "kind": "powerOneHalf",
      "power": {
        "slope": 1.3149917785710536,
        "rmse": 0.0291935025331363
      },
      "exponential": {
        "slope": 2.354498016660751,
        "rmse": 0.06942483791208166
      },
      "densityAtLast": 0.071533203125
    }
  ],
  "curves": [
    {
      "L": 16,
      "kind": "periodic",
      "c": [
        1,
        1,
        5,
        5,
        6,
        6,
        10,
        10,
        12,
        12,
        16,
        16,
        23
      ]
    },
    {
      "L": 16,
      "kind": "random",
      "c": [
        1,
        1,
        5,
        5,
        6,
        9,
        9,
        11,
        12,
        13,
        15,
        17,
        22
      ]
    },
    {
      "L": 16,
      "kind": "free",
      "c": [
        1,
        1,
        5,
        5,
        5,
        5,
        9,
        9,
        9,
        9,
        13,
        13,
        21
      ]
    },
    {
      "L": 16,
      "kind": "powerHalf",
      "c": [
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        5,
        5,
        9,
        9,
        9,
        13
      ]
    },
    {
      "L": 16,
      "kind": "powerOneHalf",
      "c": [
        5,
        5,
        5,
        9,
        9,
        9,
        9,
        9,
        13,
        13,
        21,
        21,
        21
      ]
    },
    {
      "L": 32,
      "kind": "periodic",
      "c": [
        9,
        9,
        13,
        21,
        22,
        30,
        34,
        42,
        52,
        56,
        64,
        76,
        83
      ]
    },
    {
      "L": 32,
      "kind": "random",
      "c": [
        9,
        9,
        13,
        21,
        22,
        28,
        35,
        42,
        50,
        58,
        66,
        75,
        83
      ]
    },
    {
      "L": 32,
      "kind": "free",
      "c": [
        9,
        9,
        13,
        21,
        21,
        21,
        29,
        37,
        45,
        45,
        57,
        61,
        69
      ]
    },
    {
      "L": 32,
      "kind": "powerHalf",
      "c": [
        1,
        1,
        1,
        5,
        5,
        9,
        9,
        13,
        21,
        25,
        37,
        45,
        61
      ]
    },
    {
      "L": 32,
      "kind": "powerOneHalf",
      "c": [
        21,
        21,
        21,
        29,
        37,
        37,
        45,
        45,
        57,
        61,
        69,
        69,
        69
      ]
    },
    {
      "L": 64,
      "kind": "periodic",
      "c": [
        29,
        45,
        53,
        73,
        98,
        118,
        138,
        178,
        200,
        216,
        256,
        304,
        335
      ]
    },
    {
      "L": 64,
      "kind": "random",
      "c": [
        29,
        43,
        57,
        70,
        94,
        116,
        143,
        172,
        201,
        231,
        263,
        295,
        331
      ]
    },
    {
      "L": 64,
      "kind": "free",
      "c": [
        25,
        37,
        49,
        69,
        89,
        97,
        121,
        145,
        177,
        185,
        221,
        245,
        293
      ]
    },
    {
      "L": 64,
      "kind": "powerHalf",
      "c": [
        1,
        5,
        9,
        13,
        21,
        29,
        45,
        61,
        81,
        109,
        145,
        185,
        233
      ]
    },
    {
      "L": 64,
      "kind": "powerOneHalf",
      "c": [
        69,
        81,
        97,
        113,
        137,
        145,
        177,
        185,
        221,
        233,
        261,
        277,
        293
      ]
    }
  ],
  "spFreq": [
    0.19,
    0.26131,
    0.33262,
    0.40393,
    0.47524,
    0.54655,
    0.6178600000000001,
    0.6891700000000001,
    0.76048,
    0.83179,
    0.9031,
    0.97441,
    1.04572,
    1.11703,
    1.18834,
    1.25965,
    1.33096,
    1.40227,
    1.47358,
    1.5448899999999999,
    1.6161999999999999,
    1.6875099999999998,
    1.7588199999999998,
    1.8301299999999998,
    1.90144,
    1.97275,
    2.04406,
    2.11537,
    2.18668,
    2.25799,
    2.3293,
    2.40061,
    2.47192,
    2.54323,
    2.61454,
    2.68585,
    2.75716
  ],
  "spiral": [
    {
      "kind": "spiral",
      "seed": 11,
      "p": [
        676,
        205,
        568,
        752,
        491,
        397,
        401,
        435,
        886,
        422,
        439,
        717,
        366,
        596,
        556,
        402
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        39,
        47,
        59,
        71,
        82,
        95,
        109,
        122,
        139,
        155,
        174,
        196,
        222,
        243,
        278,
        305,
        337,
        383,
        423,
        485,
        569,
        632,
        685,
        726,
        770,
        812,
        853,
        892,
        927,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0
    },
    {
      "kind": "spiralAlt",
      "seed": 11,
      "p": [
        676,
        205,
        568,
        752,
        491,
        397,
        401,
        435,
        886,
        359,
        536,
        650,
        370,
        688,
        365,
        596
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        27,
        38,
        48,
        59,
        70,
        81,
        95,
        109,
        122,
        139,
        155,
        176,
        196,
        221,
        244,
        277,
        304,
        337,
        383,
        423,
        485,
        568,
        632,
        684,
        727,
        769,
        812,
        853,
        891,
        928,
        961,
        994
      ],
      "rmsAgainstGoldenPrime": 0.7352146220938077
    },
    {
      "kind": "spiralRandom",
      "seed": 11,
      "p": [
        945,
        846,
        747,
        630,
        367,
        403,
        596,
        399,
        794,
        850,
        274,
        751,
        653,
        621,
        492,
        429
      ],
      "c": [
        3,
        5,
        9,
        13,
        21,
        29,
        39,
        47,
        57,
        70,
        82,
        97,
        109,
        121,
        140,
        155,
        175,
        195,
        223,
        243,
        278,
        304,
        337,
        383,
        423,
        484,
        569,
        631,
        684,
        727,
        769,
        812,
        853,
        891,
        927,
        961,
        994
      ],
      "rmsAgainstGoldenPrime": 0.8053872662568292
    },
    {
      "kind": "spiralRandom",
      "seed": 12,
      "p": [
        945,
        777,
        600,
        661,
        652,
        428,
        524,
        429,
        262,
        847,
        784,
        471,
        685,
        686,
        400,
        627
      ],
      "c": [
        4,
        5,
        9,
        14,
        21,
        28,
        38,
        47,
        58,
        70,
        82,
        96,
        109,
        122,
        138,
        155,
        174,
        195,
        222,
        243,
        277,
        305,
        337,
        383,
        423,
        484,
        569,
        631,
        684,
        727,
        770,
        811,
        852,
        891,
        929,
        960,
        993
      ],
      "rmsAgainstGoldenPrime": 0.8053872662568292
    },
    {
      "kind": "spiralRandom",
      "seed": 13,
      "p": [
        945,
        614,
        271,
        724,
        597,
        653,
        500,
        492,
        825,
        811,
        269,
        364,
        686,
        688,
        468,
        460
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        47,
        58,
        70,
        82,
        95,
        109,
        122,
        139,
        155,
        175,
        195,
        223,
        243,
        277,
        304,
        337,
        383,
        422,
        486,
        569,
        631,
        684,
        727,
        770,
        813,
        852,
        891,
        928,
        961,
        994
      ],
      "rmsAgainstGoldenPrime": 0.6974858324629157
    },
    {
      "kind": "spiralRandom",
      "seed": 14,
      "p": [
        945,
        422,
        681,
        723,
        367,
        628,
        621,
        556,
        231,
        744,
        757,
        717,
        687,
        689,
        657,
        564
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        39,
        49,
        57,
        70,
        81,
        95,
        108,
        121,
        139,
        154,
        174,
        195,
        223,
        243,
        278,
        304,
        337,
        383,
        423,
        485,
        569,
        631,
        685,
        727,
        769,
        812,
        852,
        891,
        929,
        962,
        994
      ],
      "rmsAgainstGoldenPrime": 0.8542421961772491
    },
    {
      "kind": "spiralRandom",
      "seed": 15,
      "p": [
        945,
        265,
        663,
        753,
        652,
        403,
        402,
        621,
        856,
        646,
        362,
        535,
        687,
        659,
        588,
        524
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        49,
        58,
        70,
        81,
        94,
        109,
        121,
        140,
        154,
        174,
        195,
        222,
        243,
        277,
        304,
        337,
        383,
        423,
        485,
        570,
        631,
        685,
        728,
        770,
        812,
        852,
        890,
        928,
        961,
        994
      ],
      "rmsAgainstGoldenPrime": 0.86991767240168
    },
    {
      "kind": "spiralRandom",
      "seed": 16,
      "p": [
        945,
        207,
        273,
        752,
        597,
        428,
        656,
        655,
        200,
        518,
        632,
        334,
        688,
        628,
        398,
        500
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        48,
        58,
        70,
        82,
        95,
        109,
        122,
        139,
        156,
        175,
        195,
        222,
        244,
        278,
        304,
        337,
        384,
        423,
        486,
        569,
        632,
        685,
        727,
        771,
        812,
        853,
        892,
        928,
        961,
        993
      ],
      "rmsAgainstGoldenPrime": 0.6974858324629157
    },
    {
      "kind": "spiralRandom",
      "seed": 17,
      "p": [
        945,
        244,
        584,
        750,
        367,
        654,
        398,
        657,
        887,
        390,
        488,
        683,
        689,
        597,
        435,
        588
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        39,
        48,
        57,
        70,
        81,
        95,
        109,
        122,
        140,
        155,
        174,
        196,
        223,
        244,
        278,
        304,
        337,
        384,
        423,
        485,
        570,
        631,
        685,
        729,
        770,
        811,
        853,
        891,
        928,
        961,
        994
      ],
      "rmsAgainstGoldenPrime": 0.8542421961772491
    },
    {
      "kind": "spiralRandom",
      "seed": 18,
      "p": [
        945,
        345,
        725,
        717,
        652,
        596,
        628,
        627,
        169,
        296,
        472,
        630,
        690,
        565,
        595,
        467
      ],
      "c": [
        2,
        6,
        9,
        13,
        21,
        27,
        39,
        48,
        58,
        71,
        82,
        96,
        109,
        123,
        139,
        155,
        175,
        195,
        222,
        244,
        279,
        304,
        337,
        383,
        424,
        485,
        569,
        632,
        684,
        727,
        770,
        811,
        852,
        891,
        928,
        960,
        994
      ],
      "rmsAgainstGoldenPrime": 0.7710996009560598
    },
    {
      "kind": "random",
      "seed": 11,
      "p": [
        246,
        282,
        359,
        76,
        732,
        866,
        87,
        734,
        106,
        218,
        806,
        276,
        367,
        363,
        530,
        657
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        27,
        39,
        48,
        58,
        70,
        82,
        94,
        108,
        122,
        139,
        155,
        174,
        196,
        222,
        245,
        279,
        305,
        337,
        384,
        423,
        485,
        569,
        632,
        685,
        728,
        770,
        812,
        853,
        891,
        928,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.6974858324629157
    },
    {
      "kind": "random",
      "seed": 12,
      "p": [
        246,
        375,
        36,
        114,
        390,
        608,
        528,
        649,
        627,
        277,
        247,
        978,
        344,
        314,
        764,
        110
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        47,
        58,
        71,
        81,
        95,
        110,
        122,
        139,
        155,
        174,
        195,
        221,
        243,
        279,
        305,
        337,
        384,
        423,
        484,
        569,
        632,
        684,
        728,
        770,
        812,
        852,
        891,
        928,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.677834389404565
    },
    {
      "kind": "random",
      "seed": 13,
      "p": [
        246,
        468,
        738,
        152,
        49,
        350,
        969,
        563,
        123,
        336,
        711,
        655,
        320,
        264,
        998,
        587
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        39,
        47,
        58,
        71,
        82,
        95,
        109,
        122,
        140,
        154,
        175,
        196,
        222,
        243,
        277,
        304,
        337,
        384,
        422,
        485,
        570,
        631,
        685,
        728,
        770,
        812,
        853,
        891,
        928,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.6575959492214292
    },
    {
      "kind": "random",
      "seed": 14,
      "p": [
        247,
        561,
        415,
        190,
        731,
        91,
        387,
        477,
        644,
        395,
        152,
        332,
        296,
        215,
        208,
        41
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        39,
        48,
        58,
        70,
        82,
        95,
        109,
        121,
        140,
        154,
        175,
        195,
        222,
        244,
        278,
        305,
        337,
        384,
        422,
        484,
        570,
        632,
        685,
        728,
        770,
        812,
        853,
        891,
        927,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.6974858324629157
    },
    {
      "kind": "random",
      "seed": 15,
      "p": [
        247,
        654,
        92,
        228,
        390,
        857,
        828,
        391,
        141,
        454,
        617,
        9,
        273,
        166,
        442,
        518
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        49,
        58,
        70,
        81,
        95,
        108,
        122,
        139,
        156,
        174,
        196,
        222,
        244,
        278,
        304,
        337,
        383,
        422,
        486,
        569,
        631,
        684,
        727,
        770,
        811,
        852,
        891,
        928,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.753370803500884
    },
    {
      "kind": "random",
      "seed": 16,
      "p": [
        248,
        747,
        793,
        266,
        48,
        599,
        246,
        305,
        662,
        512,
        57,
        711,
        249,
        116,
        675,
        995
      ],
      "c": [
        3,
        6,
        9,
        14,
        21,
        29,
        38,
        48,
        59,
        70,
        82,
        96,
        109,
        121,
        139,
        154,
        175,
        196,
        222,
        243,
        277,
        304,
        337,
        384,
        423,
        485,
        568,
        632,
        685,
        727,
        770,
        812,
        852,
        891,
        928,
        960,
        994
      ],
      "rmsAgainstGoldenPrime": 0.7165985720844785
    },
    {
      "kind": "random",
      "seed": 17,
      "p": [
        248,
        840,
        470,
        304,
        731,
        340,
        687,
        219,
        159,
        571,
        522,
        388,
        225,
        67,
        909,
        448
      ],
      "c": [
        3,
        5,
        9,
        14,
        21,
        28,
        38,
        48,
        58,
        71,
        81,
        95,
        109,
        122,
        139,
        155,
        175,
        195,
        223,
        244,
        278,
        304,
        337,
        384,
        424,
        484,
        569,
        632,
        684,
        728,
        770,
        812,
        853,
        892,
        928,
        961,
        995
      ],
      "rmsAgainstGoldenPrime": 0.6974858324629157
    },
    {
      "kind": "random",
      "seed": 18,
      "p": [
        248,
        933,
        147,
        342,
        389,
        82,
        104,
        133,
        680,
        630,
        986,
        65,
        202,
        18,
        119,
        926
      ],
      "c": [
        3,
        6,
        9,
        14,
        21,
        29,
        38,
        49,
        58,
        70,
        81,
        94,
        108,
        122,
        139,
        154,
        175,
        195,
        222,
        244,
        278,
        305,
        337,
        383,
        422,
        485,
        568,
        632,
        684,
        726,
        770,
        812,
        853,
        892,
        928,
        960,
        994
      ],
      "rmsAgainstGoldenPrime": 0.7710996009560598
    }
  ],
  "exact": [
    {
      "kind": "random",
      "res": 3.6172294340641385e-12,
      "normErr": 4.4853010194856324e-14,
      "sweep": 8,
      "bands": [
        {
          "lo": 0.01,
          "hi": 0.8,
          "n": 12,
          "osc": 0.46269246000455677,
          "participation": 0.13043932325482885
        },
        {
          "lo": 0.8,
          "hi": 1.6,
          "n": 31,
          "osc": 0.04657685168066967,
          "participation": 0.3714736488191021
        },
        {
          "lo": 1.6,
          "hi": 3,
          "n": 100,
          "osc": 0.002457058418570406,
          "participation": 0.35102365371289757
        },
        {
          "lo": 3,
          "hi": 8,
          "n": 8,
          "osc": 0.07203550677120026,
          "participation": 0.017855592198528367
        }
      ]
    },
    {
      "kind": "spiral",
      "res": 3.2840736547588434e-12,
      "normErr": 3.7969627442180354e-14,
      "sweep": 8,
      "bands": [
        {
          "lo": 0.01,
          "hi": 0.8,
          "n": 13,
          "osc": 0.4425749909383275,
          "participation": 0.14108990752560108
        },
        {
          "lo": 0.8,
          "hi": 1.6,
          "n": 29,
          "osc": 0.04189805859621711,
          "participation": 0.35364122892717
        },
        {
          "lo": 1.6,
          "hi": 3,
          "n": 101,
          "osc": 0.0027168916743779427,
          "participation": 0.3407685304496915
        },
        {
          "lo": 3,
          "hi": 8,
          "n": 8,
          "osc": 0.07190714719766372,
          "participation": 0.017325025645794637
        }
      ]
    },
    {
      "kind": "spiralAlt",
      "res": 3.33843955227479e-12,
      "normErr": 4.196643033083092e-14,
      "sweep": 9,
      "bands": [
        {
          "lo": 0.01,
          "hi": 0.8,
          "n": 13,
          "osc": 0.43849940758417955,
          "participation": 0.14574216128911754
        },
        {
          "lo": 0.8,
          "hi": 1.6,
          "n": 29,
          "osc": 0.0440060857084258,
          "participation": 0.3603928017524611
        },
        {
          "lo": 1.6,
          "hi": 3,
          "n": 101,
          "osc": 0.002659904958207989,
          "participation": 0.34245813434266925
        },
        {
          "lo": 3,
          "hi": 8,
          "n": 8,
          "osc": 0.07160782915805225,
          "participation": 0.02815143699383775
        }
      ]
    },
    {
      "kind": "spiralRandom",
      "res": 3.6274616852917563e-12,
      "normErr": 3.9745984281580604e-14,
      "sweep": 9,
      "bands": [
        {
          "lo": 0.01,
          "hi": 0.8,
          "n": 12,
          "osc": 0.45778519330588674,
          "participation": 0.14398003415499433
        },
        {
          "lo": 0.8,
          "hi": 1.6,
          "n": 31,
          "osc": 0.04827290625407025,
          "participation": 0.35827291645844
        },
        {
          "lo": 1.6,
          "hi": 3,
          "n": 100,
          "osc": 0.002595905202761725,
          "participation": 0.34112392969151417
        },
        {
          "lo": 3,
          "hi": 8,
          "n": 8,
          "osc": 0.07108861054488544,
          "participation": 0.020670227633224385
        }
      ]
    },
    {
      "kind": "free",
      "res": 4.0950071470537134e-12,
      "normErr": 4.75175454539567e-14,
      "sweep": 11,
      "bands": [
        {
          "lo": 0.01,
          "hi": 0.8,
          "n": 8,
          "osc": 0,
          "participation": 0.454523275084494
        },
        {
          "lo": 0.8,
          "hi": 1.6,
          "n": 36,
          "osc": 0.2222222222222222,
          "participation": 0.32231253595797155
        },
        {
          "lo": 1.6,
          "hi": 3,
          "n": 107,
          "osc": 0,
          "participation": 0.4065435168569889
        },
        {
          "lo": 3,
          "hi": 8,
          "n": 0,
          "osc": null,
          "participation": null
        }
      ]
    }
  ],
  "checks": 185
}
```

## Exact executable source
Run with Node.js after extracting this code block. Executed in JavaScript tool sandbox; independent audit pending.
```javascript
function run(){
const PI=Math.PI, w2=1.4, g=2;
function assert(x,m){if(!x)throw Error(m)}
function rng(s){return ()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)}
function positions(L,M,kind,seed){
 const rand=rng(seed), p=[], used=new Set(), phi=(1+Math.sqrt(5))/2;
 function add(x,y){let a=((Math.round(x)%L)+L)%L,b=((Math.round(y)%L)+L)%L;
 let best=-1,dd=Infinity;for(let j=0;j<L*L;j++)if(!used.has(j)){let dx=Math.abs(j%L-a),dy=Math.abs(Math.floor(j/L)-b);let d=Math.min(dx,L-dx)**2+Math.min(dy,L-dy)**2;if(d<dd){dd=d;best=j}}
 used.add(best);p.push(best)}
 if(kind==="periodic"){for(let y=4;y<L;y+=8)for(let x=4;x<L;x+=8)add(x,y)}
 else if(kind==="random"){while(p.length<M){const j=Math.floor(rand()*L*L);if(!used.has(j)){used.add(j);p.push(j)}}}
 else {const primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131];assert(M%2===0&&M/2<=primes.length,"spiral size");
  for(let k=0;k<M;k++){let j=k%(M/2),r=.40*L*Math.sqrt(2/primes[j]),theta=k<M/2?4*Math.log(primes[j]):2*PI*j/(phi*phi)+PI/3;
   if(kind==="spiralRandom")theta=2*PI*rand();
   if(kind==="spiralAlt"&&k>=M/2)theta=2*PI*j*(Math.sqrt(2)-1)+PI/3;
   add(L/2+r*Math.cos(theta),L/2+r*Math.sin(theta))}
 }
 assert(p.length===M,"position count");return p;
}
function bare(L,a,m){const d=[];for(let j=0;j<L;j++)for(let i=0;i<L;i++)d.push((4*Math.sin(PI*i/L)**2+4*Math.sin(PI*j/L)**2)**a+m*m);return d}
function neg(A,n){A=Float64Array.from(A);let count=0;for(let k=0;k<n;k++){// symmetric diagonal pivot
 let p=k;for(let i=k+1;i<n;i++)if(Math.abs(A[i*n+i])>Math.abs(A[p*n+p]))p=i;
 if(p!==k){for(let i=0;i<n;i++){let t=A[k*n+i];A[k*n+i]=A[p*n+i];A[p*n+i]=t}for(let i=0;i<n;i++){let t=A[i*n+k];A[i*n+k]=A[i*n+p];A[i*n+p]=t}}
 let v=A[k*n+k];assert(Math.abs(v)>1e-11,"near singular pivot");if(v<0)count++;
 for(let i=k+1;i<n;i++)for(let j=i;j<n;j++){let z=A[i*n+j]-A[i*n+k]*A[j*n+k]/v;A[i*n+j]=z;A[j*n+i]=z}
 }return count}
function count(L,p,a,m,om,coupling=g){
 const d=bare(L,a,m), lam=om*om, N=L*L, M=p.length, nf=d.filter(x=>x<lam).length;
 if(coupling===0)return {total:nf+(lam>w2?M:0),nf};
 assert(Math.abs(lam-w2)>1e-10&&Math.min(...d.map(x=>Math.abs(x-lam)))>1e-10,"pole");
 const C=Array.from({length:L},(_,i)=>Array.from({length:L},(_,j)=>Math.cos(2*PI*i*j/L)));
 // even reciprocal in each wavevector, hence sine terms vanish
 const tmp=new Float64Array(N),G=new Float64Array(N);
 for(let y=0;y<L;y++)for(let x=0;x<L;x++)for(let k=0;k<L;k++)tmp[y*L+x]+=C[x][k]/(d[y*L+k]-lam);
 for(let y=0;y<L;y++)for(let x=0;x<L;x++)for(let k=0;k<L;k++)G[y*L+x]+=C[y][k]*tmp[k*L+x]/N;
 const A=new Float64Array(M*M),h=w2*coupling*coupling*lam/(w2-lam);
 for(let i=0;i<M;i++)for(let j=0;j<M;j++){let dx=(p[i]%L-p[j]%L+L)%L,dy=(Math.floor(p[i]/L)-Math.floor(p[j]/L)+L)%L;A[i*M+j]=(i===j?1/h:0)-G[dy*L+dx]}
 const total=nf+neg(A,M);assert(total>=nf&&total<=nf+M,"rank bound");return {total,nf};
}
function dense(L,p,m,coupling=g){
 const n=L*L+p.length,N=L*L,K=new Float64Array(n*n),V=new Float64Array(n*n);
 for(let j=0;j<n;j++)V[j*n+j]=1;
 for(let j=0;j<N;j++){let x=j%L,y=Math.floor(j/L);K[j*n+j]=4+m*m;for(let k of [y*L+(x+1)%L,y*L+(x+L-1)%L,((y+1)%L)*L+x,((y+L-1)%L)*L+x])K[j*n+k]-=1}
 for(let i=0;i<p.length;i++){let j=p[i],k=N+i;K[j*n+j]+=w2*coupling**2;K[k*n+k]=w2;K[k*n+j]=K[j*n+k]=-w2*coupling}
 const original=K.slice();let sweep=0;
 for(;sweep<40;sweep++){let max=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let z=K[p*n+q];max=Math.max(max,Math.abs(z));if(Math.abs(z)<1e-12)continue;
 let tau=(K[q*n+q]-K[p*n+p])/(2*z),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
 K[p*n+p]-=t*z;K[q*n+q]+=t*z;K[p*n+q]=K[q*n+p]=0;
 for(let k=0;k<n;k++){if(k!==p&&k!==q){let a=K[k*n+p],b=K[k*n+q];K[k*n+p]=K[p*n+k]=c*a-s*b;K[k*n+q]=K[q*n+k]=s*a+c*b}let a=V[k*n+p],b=V[k*n+q];V[k*n+p]=c*a-s*b;V[k*n+q]=s*a+c*b}
 }if(max<1e-10)break}
 assert(sweep<40,"jacobi convergence");
 let rows=[],res=0,normErr=0;
 for(let j=0;j<n;j++){let e=K[j*n+j],osc=0,ipr=0,norm=0,r2=0;for(let k=0;k<n;k++){let v=V[k*n+j],r=-e*v;for(let l=0;l<n;l++)r+=original[k*n+l]*V[l*n+j];r2+=r*r;norm+=v*v;ipr+=v**4;if(k>=N)osc+=v*v}
 res=Math.max(res,Math.sqrt(r2));normErr=Math.max(normErr,Math.abs(norm-1));assert(e>=-1e-9,"negative energy");rows.push({omega:Math.sqrt(Math.max(0,e)),osc,participation:1/(n*ipr)})}
 assert(res<1e-8&&normErr<1e-9,"eigen residual");return {rows,res,normErr,sweep}
}
function fit(x,y,logx){let u=x.map(v=>logx?Math.log(v):v),v=y.map(Math.log),a=u.reduce((s,z)=>s+z,0)/u.length,b=v.reduce((s,z)=>s+z,0)/v.length;
 let slope=u.reduce((s,z,i)=>s+(z-a)*(v[i]-b),0)/u.reduce((s,z)=>s+(z-a)**2,0),rmse=Math.sqrt(u.reduce((s,z,i)=>s+(v[i]-b-slope*(z-a))**2,0)/u.length);
 return {slope,rmse}}
const freqs=Array.from({length:13},(_,i)=>.29+i*.0517), scaling=[], curves=[];
for(let L of [16,32,64])for(let kind of ["periodic","random","free","powerHalf","powerOneHalf"]){
 let M=L*L/64,p=positions(L,M,kind==="periodic"?"periodic":"random",123+L),a=kind==="powerHalf"?.5:kind==="powerOneHalf"?1.5:1,coupling=kind==="free"||kind.startsWith("power")?0:g;
 let c=freqs.map(o=>count(L,p,a,0,o,coupling).total),y=c.map(n=>n/(L*L));scaling.push({L,kind,power:fit(freqs,y,true),exponential:fit(freqs,y,false),densityAtLast:y.at(-1)});curves.push({L,kind,c})
}
let spiral=[],spFreq=Array.from({length:37},(_,i)=>.19+i*.07131);
for(let kind of ["spiral","spiralAlt","spiralRandom","random"]){for(let seed of (kind.endsWith("Random")||kind==="random"?[11,12,13,14,15,16,17,18]:[11])){
 let p=positions(32,16,kind,seed),c=spFreq.map(o=>count(32,p,1,0,o).total);spiral.push({kind,seed,p,c})}}
let exact=[],checks=0;
for(let kind of ["random","spiral","spiralAlt","spiralRandom","free"]){
 let L=12,p=positions(L,8,kind==="free"?"random":kind,11),coupling=kind==="free"?0:g, a=dense(L,p,0,coupling);
 for(let o of spFreq){let n=a.rows.filter(x=>x.omega<o).length;assert(n===count(L,p,1,0,o,coupling).total,"Schur count mismatch");checks++}
 let bands=[];for(let [lo,hi] of [[.01,.8],[.8,1.6],[1.6,3],[3,8]]){let z=a.rows.filter(x=>x.omega>=lo&&x.omega<hi);bands.push({lo,hi,n:z.length,osc:z.length?z.reduce((s,v)=>s+v.osc,0)/z.length:null,participation:z.length?z.reduce((s,v)=>s+v.participation,0)/z.length:null})}exact.push({kind,res:a.res,normErr:a.normErr,sweep:a.sweep,bands})
}
const base=spiral[0].c,dist=c=>Math.sqrt(c.reduce((s,z,i)=>s+(z-base[i])**2,0)/c.length);for(let z of spiral)z.rmsAgainstGoldenPrime=dist(z.c);
return {freqs,scaling,curves,spFreq,spiral,exact,checks}
}
console.log(JSON.stringify(run(),null,2));
```
