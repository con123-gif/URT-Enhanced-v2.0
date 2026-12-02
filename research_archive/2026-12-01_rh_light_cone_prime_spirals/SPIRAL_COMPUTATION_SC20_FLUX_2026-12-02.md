# SC20 — Exact nonlinear spectral flux and finite-window mode occupation (2026-12-02)

Read root AGENTS.md, CONTINUITY_PROTOCOL.md, manager BOARD (P-M15 last section), SC19 source and receipt at 0158f284087838c7f406a049f39ade5399b0b536; current conversation directive physics first. Older full transcripts and unrelated Cathedral records not freshly retrieved. No changes to historical research or protected files. P1 OPEN.

## Independently calibrated physical model and prediction

SC19 studied weak, leading-order difference-frequency optical response; P-M15 requests actual autonomous spectral energy redistribution. Retain the autonomous periodic positive Hamiltonian H/N = mean[ (p²+r²+(Dx)²+d²(Dy)²+Omega²Y²)/2 ], Y=y+g(Dx)², D forward difference. Force p_dot=-D^T(Dx+2 Omega² g Dx Y), r_dot=-d² D^T Dy-Omega²Y; x_dot=p,y_dot=r. All quantities dimensionless using cell length ell, mass M, displacement u0 and time t0; energy unit M u0²/t0², frequencies in 1/t0, g dimensional coefficient g/u0 for displacement-squared term. Positive energy, total p conserved by telescoping. No external drive. Initial traveling acoustic band j=2..7, no optical motion; phases independent uniform, common energy per site e via positive solution of quartic amplitude equation. No zeta input, prime labels or fitted constants.

Use forward DFT normalization 1/N, so Parseval gives exact positive mode-assigned total energy density E_q=(|p_q|²+|r_q|²+|(Dx)_q|²+d²|(Dy)_q|²+Omega²|Y_q|²)/2. This is not free oscillator energy: Y contains a nonlinear product. Free energy separately omits that product. Define S=Dx Y, U=Dx Dp, F=-D^T S. Differentiate E_q, use the equations of motion and cancel all linear terms and the optical exchange between r and Y. Exact conservative nonlinear transfer:
    dE_q/dt = 2 Omega² g Re[ conj(p_q) F_q + conj(Y_q) U_q ].
Sum q gives zero by discrete integration by parts; for any spectral subset Q, integrated flux equals its actual change in E_Q. Independently define A=mean[(p²+(Dx)²)/2], B=H/N-A; then B_dot=2 Omega²g mean[Y Dx Dp], A_dot=-B_dot. Free optical energy is measured separately, not equated with B. This predicts the instantaneous signed flux from simultaneously calibrated displacement and velocity fields, a stronger measurement than the SC19 perturbative response. Initial E_q outside |q|<=14 vanishes exactly by support of the quadratic product (no alias at N=64). For g=0 this remains zero; nonzero high-q population is genuine nonlinear redistribution, not an initially present high band. Persistent finite-window occupation is NOT a normal mode or stationary temporal line. Track early/middle/late windows and two temporal port DFTs with independently known bare frequencies (Hann, bin spacing 2pi/40, signed peak, +/-50 bins). Finite windows cannot establish asymptotic equilibration or arithmetic spectrum.

## Executed receipt and controls
Local V8, standalone JS attached; 128 runs, N=64, T=160, sample .2, dt .025, 7 matched-phase speed ratios incl golden reciprocal, non-golden, random speeds; 8 phases each at e=.001 and .15, g=1.5 and Omega=.4. Seven fine dt .0125 runs at strong energy; seven coherent controls and two g=0 controls. Random seed 20261202. Phase standard errors are sampling errors, not certified numerical intervals; phase sets reused across speeds. Energy and Fourier identities checked at each sampling point, cumulative flux using trapezoid quadrature. Maximum sampled errors {"drift":0.00018226432169554663,"mom":1.0434361708000495e-15,"parseval":1.734723475976807e-15,"fluxSum":8.203796438473651e-17,"fluxErr":0.0016439293393337904,"branchErr":0.005438528254821338}. Full window results and individual run receipts in SC20_flux_receipt.json; no CI or physical experiment. Time resolution and finite duration limit line attribution. Strong nonlinear free-energy partition is a diagnostic, not a conserved sum (only E_q sum is H/N). No fundamental physical discovery, no prime/zeta comparison selected after the fact. 
Summary (mean, phase SEM for random ensembles, early and late windows):
```json
[
  {
    "d": 0.5,
    "e": 0.001,
    "first": {
      "high": [
        0.0000291662464078379,
        0.000006958895803724219
      ],
      "highFree": [
        0.000029126999923949713,
        0.000006950142074587198
      ],
      "opticalFree": [
        0.0013226689721881723,
        0.00010056243626469007
      ],
      "participation": [
        8.369004489885587,
        0.0021638745101091733
      ],
      "absFlux": [
        0.0000020129372106531474,
        4.991815177042029e-7
      ]
    },
    "last": {
      "high": [
        0.000029725841617907453,
        0.00000630632164851422
      ],
      "highFree": [
        0.00002894344458533881,
        0.0000062641050592841
      ],
      "opticalFree": [
        0.005995055137998903,
        0.0008546754738215088
      ],
      "participation": [
        8.480917607495554,
        0.01601982057708981
      ],
      "absFlux": [
        7.460718964697449e-7,
        1.485151507872175e-7
      ]
    }
  },
  {
    "d": 0.6180339887498948,
    "e": 0.001,
    "first": {
      "high": [
        0.00003756176331962936,
        0.00000891343600471474
      ],
      "highFree": [
        0.000037515684789868944,
        0.000008901940598158379
      ],
      "opticalFree": [
        0.0013968604230711816,
        0.00008928001026336832
      ],
      "participation": [
        8.367058679304192,
        0.0023382265834207623
      ],
      "absFlux": [
        0.0000027034527500744385,
        7.19098181030807e-7
      ]
    },
    "last": {
      "high": [
        0.00003751643189771566,
        0.000008046418108797613
      ],
      "highFree": [
        0.00003730050163049236,
        0.000007994262995095875
      ],
      "opticalFree": [
        0.0038284327615507427,
        0.0007384114074628732
      ],
      "participation": [
        8.410789849367983,
        0.012834741961283766
      ],
      "absFlux": [
        0.0000012277766341792013,
        1.9919137897464727e-7
      ]
    }
  },
  {
    "d": 0.7,
    "e": 0.001,
    "first": {
      "high": [
        0.00005124608393251929,
        0.000012462775167335515
      ],
      "highFree": [
        0.000051189445927816835,
        0.000012447233568197662
      ],
      "opticalFree": [
        0.001567200139714938,
        0.0000855813864152993
      ],
      "participation": [
        8.367230875180674,
        0.002696213873025498
      ],
      "absFlux": [
        0.0000030958480124498187,
        8.236353787658374e-7
      ]
    },
    "last": {
      "high": [
        0.00008297452206965057,
        0.000012204871663411947
      ],
      "highFree": [
        0.00008281597992026533,
        0.0000121973076645889
      ],
      "opticalFree": [
        0.0028519595354729184,
        0.00032839244599605746
      ],
      "participation": [
        8.35419446732533,
        0.008725446339674403
      ],
      "absFlux": [
        0.0000026728630545427176,
        3.8328253498577023e-7
      ]
    }
  },
  {
    "d": 1,
    "e": 0.001,
    "first": {
      "high": [
        0.000012565587512180879,
        0.000002747904273385339
      ],
      "highFree": [
        0.000012547457652055714,
        0.0000027430906668242493
      ],
      "opticalFree": [
        0.0059725301498782715,
        0.0005400202707277971
      ],
      "participation": [
        8.448451145967177,
        0.00991085695708491
      ],
      "absFlux": [
        0.0000010554336141242308,
        2.6664588098776165e-7
      ]
    },
    "last": {
      "high": [
        0.00008146376910188972,
        0.000007894764513722991
      ],
      "highFree": [
        0.00008050611950289043,
        0.000007795975896646555
      ],
      "opticalFree": [
        0.07294345211837647,
        0.003655942860061016
      ],
      "participation": [
        10.005111968294493,
        0.08177597969799028
      ],
      "absFlux": [
        9.427135459770225e-7,
        9.588521820074164e-8
      ]
    }
  },
  {
    "d": 1.618033988749895,
    "e": 0.001,
    "first": {
      "high": [
        0.000013607107697229785,
        0.0000032713245040563644
      ],
      "highFree": [
        0.000013592654224590863,
        0.000003267427757681269
      ],
      "opticalFree": [
        0.0006155773289751836,
        0.000050670574765594535
      ],
      "participation": [
        8.353147818488013,
        0.0015287118783112788
      ],
      "absFlux": [
        9.394886420872039e-7,
        2.3611119864484234e-7
      ]
    },
    "last": {
      "high": [
        0.000013882060206171092,
        0.000003099547746683307
      ],
      "highFree": [
        0.000013809056629844346,
        0.0000030800632240394166
      ],
      "opticalFree": [
        0.0005919545904569837,
        0.000052404394260874146
      ],
      "participation": [
        8.351612442605266,
        0.006183552622000015
      ],
      "absFlux": [
        3.3089740059816924e-7,
        6.20764837112023e-8
      ]
    }
  },
  {
    "d": 0.46407259970437736,
    "e": 0.001,
    "first": {
      "high": [
        0.0000280337014483332,
        0.0000067243656708048665
      ],
      "highFree": [
        0.000027995472156817508,
        0.000006716048542417412
      ],
      "opticalFree": [
        0.001317392247315409,
        0.0001036870428929388
      ],
      "participation": [
        8.369633948373108,
        0.0021862622789742716
      ],
      "absFlux": [
        0.0000018858691939817804,
        4.606995505498458e-7
      ]
    },
    "last": {
      "high": [
        0.000028878420817264604,
        0.000006247200361585883
      ],
      "highFree": [
        0.00002805743256969216,
        0.000006204475909058411
      ],
      "opticalFree": [
        0.004156999732096902,
        0.00043552667877424026
      ],
      "participation": [
        8.452205553455403,
        0.01586350234235042
      ],
      "absFlux": [
        6.798118072587669e-7,
        1.0921282679679858e-7
      ]
    }
  },
  {
    "d": 0.6036976988427342,
    "e": 0.001,
    "first": {
      "high": [
        0.00003586697021030159,
        0.000008498916134875482
      ],
      "highFree": [
        0.00003582219224798906,
        0.000008487908430748426
      ],
      "opticalFree": [
        0.0013813009665120323,
        0.00009040180774453442
      ],
      "participation": [
        8.367248875430139,
        0.002289977083033554
      ],
      "absFlux": [
        0.0000026097559106128566,
        6.920326074725591e-7
      ]
    },
    "last": {
      "high": [
        0.00003551075936017239,
        0.000007798202376923183
      ],
      "highFree": [
        0.00003524534173063013,
        0.000007744822672455036
      ],
      "opticalFree": [
        0.0047456310796678,
        0.000936623767043597
      ],
      "participation": [
        8.427297460508273,
        0.012219076217541609
      ],
      "absFlux": [
        0.0000010786954298858357,
        1.8519872784806006e-7
      ]
    }
  },
  {
    "d": 0.5,
    "e": 0.15,
    "first": {
      "high": [
        0.17603125817210266,
        0.01192815160424005
      ],
      "highFree": [
        0.1577667890407965,
        0.010942778329109039
      ],
      "opticalFree": [
        0.10347627622450077,
        0.005033640851307437
      ],
      "participation": [
        20.383068402366696,
        1.0883641183199608
      ],
      "absFlux": [
        0.012584110866151995,
        0.001361379174563815
      ]
    },
    "last": {
      "high": [
        0.22274481736235735,
        0.012126235775814082
      ],
      "highFree": [
        0.20322140444857348,
        0.012208400842322994
      ],
      "opticalFree": [
        0.15353235054074732,
        0.011419933880245385
      ],
      "participation": [
        25.649763848928053,
        1.8301760834709562
      ],
      "absFlux": [
        0.009220293724021167,
        0.0008370346447428719
      ]
    }
  },
  {
    "d": 0.6180339887498948,
    "e": 0.15,
    "first": {
      "high": [
        0.17497534650892715,
        0.012632792949902107
      ],
      "highFree": [
        0.15723699089534826,
        0.011617692379534998
      ],
      "opticalFree": [
        0.11192950842294203,
        0.0057207251420524526
      ],
      "participation": [
        20.17019699719773,
        1.1548269142615637
      ],
      "absFlux": [
        0.012664121041215129,
        0.0014045979850630093
      ]
    },
    "last": {
      "high": [
        0.19229530180462098,
        0.013207767600305294
      ],
      "highFree": [
        0.17642775964863625,
        0.012979602695742888
      ],
      "opticalFree": [
        0.20701337686687307,
        0.020186333142667937
      ],
      "participation": [
        25.35402069225109,
        0.9575894446987075
      ],
      "absFlux": [
        0.007578026877641676,
        0.0007384663827895576
      ]
    }
  },
  {
    "d": 0.7,
    "e": 0.15,
    "first": {
      "high": [
        0.1749645352215127,
        0.012588161233782993
      ],
      "highFree": [
        0.1577469702427102,
        0.011504748875234137
      ],
      "opticalFree": [
        0.12132241591907894,
        0.005649615322614762
      ],
      "participation": [
        20.191159764449424,
        1.1818539233481231
      ],
      "absFlux": [
        0.013066881867561147,
        0.0015606457936716827
      ]
    },
    "last": {
      "high": [
        0.19375303356776874,
        0.014390041186156945
      ],
      "highFree": [
        0.1789281897881089,
        0.013985472676165572
      ],
      "opticalFree": [
        0.24474013371511216,
        0.024504125899779912
      ],
      "participation": [
        25.903468985511545,
        1.3405002574548612
      ],
      "absFlux": [
        0.007919456587759,
        0.0008280926878557698
      ]
    }
  },
  {
    "d": 1,
    "e": 0.15,
    "first": {
      "high": [
        0.129011599647215,
        0.013708725952561162
      ],
      "highFree": [
        0.119812568708902,
        0.01280583967886813
      ],
      "opticalFree": [
        0.31314696153650007,
        0.013252665770434319
      ],
      "participation": [
        22.186906046721635,
        1.0569885393017637
      ],
      "absFlux": [
        0.0082504635871395,
        0.0011129386380362262
      ]
    },
    "last": {
      "high": [
        0.16829226560227953,
        0.01083351268095228
      ],
      "highFree": [
        0.15887752840314306,
        0.010420265733397532
      ],
      "opticalFree": [
        0.3934183746926953,
        0.015726371486732282
      ],
      "participation": [
        25.292152952108367,
        1.5630240174109706
      ],
      "absFlux": [
        0.004341572201014582,
        0.000618279078061068
      ]
    }
  },
  {
    "d": 1.618033988749895,
    "e": 0.15,
    "first": {
      "high": [
        0.17774355536733905,
        0.018137062299447518
      ],
      "highFree": [
        0.1628052718721086,
        0.017355020814063385
      ],
      "opticalFree": [
        0.10187231893112188,
        0.009662628040804705
      ],
      "participation": [
        20.249556836459043,
        1.4321655070313997
      ],
      "absFlux": [
        0.01066119720938259,
        0.0012159924995903298
      ]
    },
    "last": {
      "high": [
        0.2848103526779063,
        0.020895779071752444
      ],
      "highFree": [
        0.2726489745181291,
        0.021230195543386305
      ],
      "opticalFree": [
        0.219745247480933,
        0.021485138703558188
      ],
      "participation": [
        23.715022876396052,
        1.2785234853203267
      ],
      "absFlux": [
        0.005392638751204694,
        0.0004618660644361306
      ]
    }
  },
  {
    "d": 0.46407259970437736,
    "e": 0.15,
    "first": {
      "high": [
        0.17606342843623068,
        0.011611402664300842
      ],
      "highFree": [
        0.15770315473399885,
        0.010646405896446911
      ],
      "opticalFree": [
        0.10169273961038335,
        0.004941644405993974
      ],
      "participation": [
        20.44556129658923,
        1.0656380233368774
      ],
      "absFlux": [
        0.012663698357609592,
        0.001381684752105595
      ]
    },
    "last": {
      "high": [
        0.2162993192590921,
        0.011759160569957645
      ],
      "highFree": [
        0.1966345884891051,
        0.011477575062368713
      ],
      "opticalFree": [
        0.14761474707636368,
        0.008330528645541001
      ],
      "participation": [
        24.59669452613747,
        2.0993687340326947
      ],
      "absFlux": [
        0.009598579042424091,
        0.0006522649771954665
      ]
    }
  },
  {
    "d": 0.6036976988427342,
    "e": 0.15,
    "first": {
      "high": [
        0.1751647922428891,
        0.01260585531591153
      ],
      "highFree": [
        0.15734086902328415,
        0.011596060279445425
      ],
      "opticalFree": [
        0.11062443607001242,
        0.005664468023303559
      ],
      "participation": [
        20.188156607608292,
        1.1487331402160248
      ],
      "absFlux": [
        0.01260268339546779,
        0.0013782076136900291
      ]
    },
    "last": {
      "high": [
        0.1980200233769589,
        0.011778173788011197
      ],
      "highFree": [
        0.18184754163337305,
        0.01153535743183928
      ],
      "opticalFree": [
        0.19623420495464858,
        0.01842167341222064
      ],
      "participation": [
        25.420168546538893,
        0.9770499985459866
      ],
      "absFlux": [
        0.008424958917637702,
        0.0006241462337095256
      ]
    }
  }
]
```
Refinement (one phase per speed; finite resolution, not full ensemble error):
```json
[
  {
    "d": 0.5,
    "highDelta": -0.00006016503494341019,
    "freeDelta": 0.00013929482438668206,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 0.6180339887498948,
    "highDelta": -0.00022317476481470422,
    "freeDelta": -0.00013385779079566618,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 0.7,
    "highDelta": -0.00020320230083133162,
    "freeDelta": 0.00024020699325941197,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 1,
    "highDelta": -0.00011288692996092031,
    "freeDelta": 0.00004152187752459735,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 1.618033988749895,
    "highDelta": -0.00003826398387823948,
    "freeDelta": 0.00028157745066798023,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 0.46407259970437736,
    "highDelta": -0.00015397286156218493,
    "freeDelta": 0.00005249589787945097,
    "peakDelta": [
      0,
      0
    ]
  },
  {
    "d": 0.6036976988427342,
    "highDelta": -0.00018967518720705567,
    "freeDelta": -0.00012630900049018234,
    "peakDelta": [
      0,
      0
    ]
  }
]
```

RESUME HERE / manager handoff: audit sign cancellation and Parseval definitions, inspect high-free-mode occupation and temporal probe peak variability in receipt, distinguish combination tones from autonomous eigenmodes. SC20 fulfills P-M15 nonlinear flux assignment. Do not promote ordinary mode cascades to arithmetic selection. Next, if justified by manager, retire this classical conversion lattice and test a new independently defined dynamical mechanism (e.g. scale-invariant scattering where physically measured phase and modulus have a calibrated trace formula), coordinate with PS13 to avoid duplication. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite model flux identity, P1 OPEN. No user notification warranted.
