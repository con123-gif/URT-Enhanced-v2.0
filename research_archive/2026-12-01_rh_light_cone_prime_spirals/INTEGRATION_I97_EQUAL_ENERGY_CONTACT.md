# P-I97 — equal-energy reciprocal moving contacts
2026-12-05. WORK IN PROGRESS / NOT VERIFIED. P1/G1 OPEN.

Source: manager BOARD M97 audit accepts finite-model Routh and flux identities of I96 (commit 18c6f4aacddc9fa8ae3685b077522976243ccbff; blob 0e414d917e1d7a617f7f7b49c2a3810c9430263e). Prior manuscript blob b24c0d4c6a05803c70a142f7548a08f48af39fd9. Root AGENTS and continuity, state and protocol excerpts inspected; full historical retrieval incomplete. This separate research lane does not edit Cathedral queues/gates/workflows.

Task: remove I96 initial-energy confound by preparing identical total energy, canonical source momentum, initial source velocity and zero rail fields. Compare fully reciprocal moving contacts with an identical-energy spectator geometry oscillator (contact fixed at x=0, no reciprocal force), and opposite phase moving preparations. The latter differ only by sign of initial geometry momentum. Same contact profiles, rail velocities, and dimensionless units as I96 in spirit; explicitly chosen profile controls, no arithmetic input. Track total energy, balanced-channel exterior energy and finite-frequency spectrum, and signed transfer from geometry. Observation T=4/g², finite periodic rails long enough to suppress usual round trip, not an infinite-time theorem. Use velocity Verlet and refinement. 

RESUME HERE: derive finite-time leading perturbation and execute equal-energy controls, then checkpoint results and integrate only manager-audited I96 identities.

## Derived discriminator (pending manager audit)
Use I96 reduced H with a_2=(1+x)b, and spectator control a_2=b independent of x. All preparations have P=sqrt(1-Omega² A²), x=0, p_x=±Omega A (spectator +), zero rails, H0=1/2 and source energy P²/2; geometry energy Omega² A²/2. The spectator's geometry evolves freely but cannot transfer energy. This is a different Hamiltonian, not a mere initial-condition control. Opposite phases use identical moving Hamiltonian and conserved quantities. For fixed finite T,N, smooth ODE dependence and zero rails imply y=O(g), u=P+O(g²), x=±A sin(Omega t)+O(g²). For each rail mode, leading forcing gP b_hat(k)[1±A sin(Omega t)] versus gP b_hat(k) in spectator. Let I0=integral_0^T exp(-i omega t)dt, I1=integral_0^T exp(-i omega t)sin(Omega t)dt. By conjugate pairing, averaging both phases gives excess total rail-2 energy g² P² A²/2 sum_k |b_hat(k)|² |I1|² + O(g^4), positive whenever this coefficient nonzero. The sign need not hold at individual phase or exterior cut; fixed T,N expansion is not uniform at release time 4/g². The experiment separates available energy from preparation/interaction and tests actual exterior flux and DFT spectral band. Phase averaging is chosen ensemble, not spontaneous phase selection.

## Executed local JS certificate
24 primary runs (4 profiles, 2 g, 3 preparations), 9 fixed-time checks and 6 refinement runs. All 39 energy, flux and Parseval assertions passed. Dimensionless inputs, T=4/g² for primary, T=8 fixed checks; no prime or zeta input. Exterior cut includes both cut bonds. Finite rail, numerical refinement only for golden profile at weaker g; no interval bound, infinite-rail or asymptotic release theorem, no lab or independent replay. Spectator differs in interaction, and fixed initial source momentum is imposed, not dynamically selected. Results show phase-averaged moving-channel enhancement in this model, not a fundamental law; ordinary controls are essential. Manager audit requested for fixed-time expansion, energy comparison, distinction between finite rail and asymptotic claims. No arithmetic-spectrum result.

Summary:
~~~json
{
  "maxEnergy": 0.0000193472315869192,
  "maxFlux": 0.0000016683318706115294,
  "maxParseval": 9.194034422677078e-17,
  "pairs": [
    {
      "i": 0,
      "g": 0.25,
      "frozen": 0.002468705715322547,
      "moving": [
        0.0036293443570208656,
        0.002923247584010337
      ],
      "ratio": 1.3271310347687753,
      "geometryLoss": [
        0.0007777584391875786,
        0.00039486222737168675
      ],
      "band": [
        0.0000996102795040384,
        0.0008607215161916453,
        0.0004854378600116558
      ]
    },
    {
      "i": 0,
      "g": 0.125,
      "frozen": 0.0009433857151345749,
      "moving": [
        0.0016120612420687883,
        0.0015033954842250323
      ],
      "ratio": 1.6512104626522768,
      "geometryLoss": [
        0.0006193810827877233,
        0.0004866377257286003
      ],
      "band": [
        0.000023435538523630415,
        0.0006203886320278939,
        0.0005287267730934153
      ]
    },
    {
      "i": 1,
      "g": 0.25,
      "frozen": 0.0037350403105594464,
      "moving": [
        0.007601971542467791,
        0.005524910178104761
      ],
      "ratio": 1.7572610506319228,
      "geometryLoss": [
        0.003272048369831651,
        0.00169883786590172
      ],
      "band": [
        0.0003128131286307643,
        0.0035946582314530136,
        0.0019842832411531585
      ]
    },
    {
      "i": 1,
      "g": 0.125,
      "frozen": 0.0012956129896702071,
      "moving": [
        0.004334513737751317,
        0.0038777734283981457
      ],
      "ratio": 3.1692670695744822,
      "geometryLoss": [
        0.0029515649360892515,
        0.002471624341008352
      ],
      "band": [
        0.00007570540983265129,
        0.0029989505943938777,
        0.0025628056257080423
      ]
    },
    {
      "i": 2,
      "g": 0.25,
      "frozen": 0.0034942049314365888,
      "moving": [
        0.007483401916134662,
        0.005319853918374783
      ],
      "ratio": 1.8320699680950856,
      "geometryLoss": [
        0.0034560412481613595,
        0.0017985808369139628
      ],
      "band": [
        0.0003246095773981015,
        0.003768178744995189,
        0.00207828400221592
      ]
    },
    {
      "i": 2,
      "g": 0.125,
      "frozen": 0.0012435280005696427,
      "moving": [
        0.004425388818507012,
        0.003947216554015965
      ],
      "ratio": 3.3664723949471194,
      "geometryLoss": [
        0.003110215799931454,
        0.0026092684002333028
      ],
      "band": [
        0.00007829961825535638,
        0.0031573053138716843,
        0.0026977372891340014
      ]
    },
    {
      "i": 3,
      "g": 0.25,
      "frozen": 0.003099200661948924,
      "moving": [
        0.004972426117553215,
        0.003922489419696059
      ],
      "ratio": 1.4350338212137141,
      "geometryLoss": [
        0.0013945437571055985,
        0.0007289519498121649
      ],
      "band": [
        0.00015263127696195199,
        0.0015570937865949167,
        0.00086263149132448
      ]
    },
    {
      "i": 3,
      "g": 0.125,
      "frozen": 0.001121908878142344,
      "moving": [
        0.0024084011785473775,
        0.002208061330837025
      ],
      "ratio": 2.0574141979464224,
      "geometryLoss": [
        0.0012209014745081237,
        0.000996056851072194
      ],
      "band": [
        0.000036249450486305314,
        0.0012348530117694322,
        0.0010523364099804448
      ]
    }
  ],
  "short": [
    {
      "g": 0.125,
      "scaledExtra": 0.013159300538438293
    },
    {
      "g": 0.0625,
      "scaledExtra": 0.013447332210674262
    },
    {
      "g": 0.03125,
      "scaledExtra": 0.013516107845439468
    }
  ],
  "ref": [
    {
      "phase": 0,
      "dtChange": 4.201269593561135e-7,
      "lengthChange": 0
    },
    {
      "phase": 1,
      "dtChange": 5.97911279604478e-7,
      "lengthChange": 0
    },
    {
      "phase": -1,
      "dtChange": 0.0000012999267237018622,
      "lengthChange": 0
    }
  ]
}
~~~

Full receipt:
~~~json
{
  "O": 0.8,
  "A": 0.5,
  "P": 0.916515138991168,
  "profiles": [
    [
      0.25,
      0.25,
      0.25,
      0.25
    ],
    [
      0.4800000000000001,
      0.24000000000000005,
      0.16,
      0.12000000000000002
    ],
    [
      0.4472135954999579,
      0.276393202250021,
      0.1708203932499369,
      0.1055728090000841
    ],
    [
      0.29750028080164737,
      0.16935934853497986,
      0.3898158207204254,
      0.1433245499429473
    ]
  ],
  "rows": [
    {
      "i": 0,
      "g": 0.25,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.006970227217808563,
      "geom": 0.08001329503647497,
      "rail": [
        0.4082181440392423,
        0.004808648308042265
      ],
      "out": [
        0.3927197632508255,
        0.002468705715322547
      ],
      "band": 0.0000996102795040384,
      "err": 0.000015601666839448747,
      "fluxError": 4.394082538912783e-7,
      "parseval": 2.6020852139652106e-18
    },
    {
      "i": 0,
      "g": 0.25,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.006804584374242437,
      "geom": 0.07922224156081242,
      "rail": [
        0.40773835987392787,
        0.006243755655884715
      ],
      "out": [
        0.3921984960564136,
        0.0036293443570208656
      ],
      "band": 0.0008607215161916453,
      "err": 0.00001609873248287208,
      "fluxError": 5.880747126828061e-7,
      "parseval": 1.8214596497756474e-17
    },
    {
      "i": 0,
      "g": 0.25,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007155022474174707,
      "geom": 0.07960513777262831,
      "rail": [
        0.4080378031944104,
        0.005212043700942195
      ],
      "out": [
        0.3925420708785122,
        0.002923247584010337
      ],
      "band": 0.0004854378600116558,
      "err": 0.000015716658342879164,
      "fluxError": 4.81164606843873e-7,
      "parseval": 8.673617379884035e-18
    },
    {
      "i": 0,
      "g": 0.125,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007580713772657098,
      "geom": 0.08000663093064023,
      "rail": [
        0.4112626673716987,
        0.0011555026835290254
      ],
      "out": [
        0.4088311993849092,
        0.0009433857151345749
      ],
      "band": 0.000023435538523630415,
      "err": 0.0000193472315869192,
      "fluxError": 4.886466566756753e-7,
      "parseval": 3.7730235602495554e-17
    },
    {
      "i": 0,
      "g": 0.125,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007596456086154187,
      "geom": 0.07938061891721228,
      "rail": [
        0.4111782688235566,
        0.0018492938214327089
      ],
      "out": [
        0.4087465144666525,
        0.0016120612420687883
      ],
      "band": 0.0006203886320278939,
      "err": 0.000019246991497245958,
      "fluxError": 5.783639368665307e-7,
      "parseval": 4.83554168928535e-17
    },
    {
      "i": 0,
      "g": 0.125,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.0075804086725296555,
      "geom": 0.0795133622742714,
      "rail": [
        0.41119771541598304,
        0.0017133378182936987
      ],
      "out": [
        0.40876497974921294,
        0.0015033954842250323
      ],
      "band": 0.0005287267730934153,
      "err": 0.00001930098550773085,
      "fluxError": 5.675893746533937e-7,
      "parseval": 3.946495907847236e-17
    },
    {
      "i": 1,
      "g": 0.25,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007078455240965052,
      "geom": 0.08001329503647497,
      "rail": [
        0.4066596903281945,
        0.0062576760223163035
      ],
      "out": [
        0.39077367798567514,
        0.0037350403105594464
      ],
      "band": 0.0003128131286307643,
      "err": 0.000014768516314322966,
      "fluxError": 0.0000011363890026574487,
      "parseval": 6.158268339717665e-17
    },
    {
      "i": 1,
      "g": 0.25,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.006893925041518669,
      "geom": 0.07672795163016835,
      "rail": [
        0.40585700429824334,
        0.010527998532381512
      ],
      "out": [
        0.3899013793284181,
        0.007601971542467791
      ],
      "band": 0.0035946582314530136,
      "err": 0.000015129909410660503,
      "fluxError": 0.0000016683318706115294,
      "parseval": 5.551115123125783e-17
    },
    {
      "i": 1,
      "g": 0.25,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.0073056022930545,
      "geom": 0.07830116213409828,
      "rail": [
        0.40634251859195,
        0.00805908829636242
      ],
      "out": [
        0.3904604849683838,
        0.005524910178104761
      ],
      "band": 0.0019842832411531585,
      "err": 0.000014531880616286408,
      "fluxError": 0.0000013868935142980626,
      "parseval": 7.979727989493313e-17
    },
    {
      "i": 1,
      "g": 0.125,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.00760929738611739,
      "geom": 0.08000663093064023,
      "rail": [
        0.4108725484168358,
        0.0015167315289123216
      ],
      "out": [
        0.4084233314601721,
        0.0012956129896702071
      ],
      "band": 0.00007570540983265129,
      "err": 0.000019036933221916463,
      "fluxError": 6.900525852575681e-7,
      "parseval": 5.637851296924623e-17
    },
    {
      "i": 1,
      "g": 0.125,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.0076314827263683,
      "geom": 0.07704843506391075,
      "rail": [
        0.41072818168815606,
        0.004595750239507009
      ],
      "out": [
        0.4082783267229081,
        0.004334513737751317
      ],
      "band": 0.0029989505943938777,
      "err": 0.00001874079357255809,
      "fluxError": 0.0000010962770746461223,
      "parseval": 1.5612511283791264e-17
    },
    {
      "i": 1,
      "g": 0.125,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007609160432626212,
      "geom": 0.07752837565899165,
      "rail": [
        0.4107595751837792,
        0.004106991553171373
      ],
      "out": [
        0.4083083406357171,
        0.0038777734283981457
      ],
      "band": 0.0025628056257080423,
      "err": 0.00001874729014894605,
      "fluxError": 0.000001040313331381569,
      "parseval": 9.194034422677078e-17
    },
    {
      "i": 2,
      "g": 0.25,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007084281833362291,
      "geom": 0.08001329503647497,
      "rail": [
        0.4068624101696184,
        0.006049318290504977
      ],
      "out": [
        0.3910078616945623,
        0.0034942049314365888
      ],
      "band": 0.0003246095773981015,
      "err": 0.000014747140535287251,
      "fluxError": 9.765444869834668e-7,
      "parseval": 7.37257477290143e-17
    },
    {
      "i": 2,
      "g": 0.25,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.0069053051224549035,
      "geom": 0.07654395875183864,
      "rail": [
        0.4061322150053498,
        0.010425831145911243
      ],
      "out": [
        0.39021449441806383,
        0.007483401916134662
      ],
      "band": 0.003768178744995189,
      "err": 0.000015198339784583403,
      "fluxError": 0.0000015085170823308375,
      "parseval": 6.938893903907228e-17
    },
    {
      "i": 2,
      "g": 0.25,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007300256450473222,
      "geom": 0.07820141916308604,
      "rail": [
        0.4066002328738851,
        0.007906780806879624
      ],
      "out": [
        0.39075110051558737,
        0.005319853918374783
      ],
      "band": 0.00207828400221592,
      "err": 0.000014659227965063693,
      "fluxError": 0.0000012154747423441178,
      "parseval": 7.112366251504909e-17
    },
    {
      "i": 2,
      "g": 0.125,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007611271697211215,
      "geom": 0.08000663093064023,
      "rail": [
        0.4109229042709962,
        0.0014644448673576996
      ],
      "out": [
        0.4084722986533245,
        0.0012435280005696427
      ],
      "band": 0.00007829961825535638,
      "err": 0.000019081435235102084,
      "fluxError": 6.597455427411174e-7,
      "parseval": 5.876375774871434e-17
    },
    {
      "i": 2,
      "g": 0.125,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007631147834903198,
      "geom": 0.07688978420006855,
      "rail": [
        0.41079573699818006,
        0.004687420207101393
      ],
      "out": [
        0.4083446446533112,
        0.004425388818507012
      ],
      "band": 0.0031573053138716843,
      "err": 0.000018791929005224084,
      "fluxError": 0.0000010790974641341697,
      "parseval": 1.0408340855860843e-17
    },
    {
      "i": 2,
      "g": 0.125,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.00761192400225059,
      "geom": 0.0773907315997667,
      "rail": [
        0.410825874085496,
        0.004175785127754268
      ],
      "out": [
        0.40837344991932,
        0.003947216554015965
      ],
      "band": 0.0026977372891340014,
      "err": 0.00001876766033814814,
      "fluxError": 0.000001022382855210037,
      "parseval": 8.673617379884035e-17
    },
    {
      "i": 3,
      "g": 0.25,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007032799256451448,
      "geom": 0.08001329503647497,
      "rail": [
        0.40742144521537305,
        0.0055421522830094196
      ],
      "out": [
        0.39153881306407445,
        0.003099200661948924
      ],
      "band": 0.00015263127696195199,
      "err": 0.00001525814931047087,
      "fluxError": 7.780741629812016e-7,
      "parseval": 8.673617379884035e-18
    },
    {
      "i": 3,
      "g": 0.25,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.0068537887328730665,
      "geom": 0.0786054562428944,
      "rail": [
        0.4068057783818275,
        0.007742959918783945
      ],
      "out": [
        0.3908680662781452,
        0.004972426117553215
      ],
      "band": 0.0015570937865949167,
      "err": 0.000015620674867156126,
      "fluxError": 0.0000010331186944016399,
      "parseval": 5.0306980803327406e-17
    },
    {
      "i": 3,
      "g": 0.25,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 64,
      "source": 0.007237704428958291,
      "geom": 0.07927104805018784,
      "rail": [
        0.4071870481130083,
        0.006313409517783147
      ],
      "out": [
        0.3913056981501975,
        0.003922489419696059
      ],
      "band": 0.00086263149132448,
      "err": 0.00001514495342624933,
      "fluxError": 8.854002268342612e-7,
      "parseval": 3.469446951953614e-18
    },
    {
      "i": 3,
      "g": 0.125,
      "phase": 0,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007596335136717506,
      "geom": 0.08000663093064023,
      "rail": [
        0.4110632792843405,
        0.0013391159185243801
      ],
      "out": [
        0.4086188527232482,
        0.001121908878142344
      ],
      "band": 0.000036249450486305314,
      "err": 0.000019187260395847616,
      "fluxError": 5.917716613878729e-7,
      "parseval": 5.854691731421724e-18
    },
    {
      "i": 3,
      "g": 0.125,
      "phase": 1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007615393674272875,
      "geom": 0.07877909852549188,
      "rail": [
        0.41095505450567227,
        0.002654727786898103
      ],
      "out": [
        0.40851022154733235,
        0.0024084011785473775
      ],
      "band": 0.0012348530117694322,
      "err": 0.000019010660456841855,
      "fluxError": 7.662898140630738e-7,
      "parseval": 3.946495907847236e-17
    },
    {
      "i": 3,
      "g": 0.125,
      "phase": -1,
      "dt": 0.04,
      "N": 1024,
      "T": 256,
      "source": 0.007595075630700125,
      "geom": 0.07900394314892781,
      "rail": [
        0.41097966205371567,
        0.0024258111307794016
      ],
      "out": [
        0.40853359387859967,
        0.002208061330837025
      ],
      "band": 0.0010523364099804448,
      "err": 0.000019082560596239695,
      "fluxError": 7.42339103927854e-7,
      "parseval": 4.336808689942018e-19
    }
  ],
  "short": [
    {
      "i": 0,
      "g": 0.125,
      "phase": 0,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.3765109427767779,
      "geom": 0.08000006963403243,
      "rail": [
        0.042191080466825355,
        0.0012978571176018715
      ],
      "out": [
        3.733014571649329e-21,
        7.772155331639566e-13
      ],
      "band": 0.000013350243812433829,
      "err": 0.000004720715153672117,
      "fluxError": 1.1959351173042386e-15,
      "parseval": 3.0357660829594124e-18
    },
    {
      "i": 0,
      "g": 0.125,
      "phase": 1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.37646695978119465,
      "geom": 0.07983054675075528,
      "rail": [
        0.042172235223654916,
        0.0015302244257198799
      ],
      "out": [
        3.73206070613613e-21,
        9.751400899880459e-13
      ],
      "band": 0.000056560342018478935,
      "err": 0.000004707829661443341,
      "fluxError": 1.5213056037998052e-15,
      "parseval": 7.589415207398531e-18
    },
    {
      "i": 0,
      "g": 0.125,
      "phase": -1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.3765595174198596,
      "geom": 0.07978735131525594,
      "rail": [
        0.04217634026248563,
        0.00147671795131006
      ],
      "out": [
        3.733821098632002e-21,
        6.016038048452078e-13
      ],
      "band": 0.000053003204253033954,
      "err": 0.000004729853445906151,
      "fluxError": 9.093506399316116e-16,
      "parseval": 2.168404344971009e-19
    },
    {
      "i": 0,
      "g": 0.0625,
      "phase": 0,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.408723297211335,
      "geom": 0.08000006963403243,
      "rail": [
        0.010940569653536724,
        0.00033610362509317484
      ],
      "out": [
        9.340991410620298e-22,
        1.9456049928986932e-13
      ],
      "band": 0.0000034243945619262643,
      "err": 0.000005012827407835374,
      "fluxError": 2.9942461717628383e-16,
      "parseval": 1.0842021724855044e-18
    },
    {
      "i": 0,
      "g": 0.0625,
      "phase": 1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.4087079142218325,
      "geom": 0.07996165279984117,
      "rail": [
        0.010939422308398467,
        0.00039105467502377044
      ],
      "out": [
        9.340394331116648e-22,
        2.442286903454004e-13
      ],
      "band": 0.000013935492170273643,
      "err": 0.000005009893974117219,
      "fluxError": 3.8110273381755915e-16,
      "parseval": 1.8431436932253575e-18
    },
    {
      "i": 0,
      "g": 0.0625,
      "phase": -1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.4087390912578498,
      "geom": 0.07993515362731268,
      "rail": [
        0.01093958014627455,
        0.00038620985805847187
      ],
      "out": [
        9.341496268035189e-22,
        1.5052668221207905e-13
      ],
      "band": 0.000014418106631320982,
      "err": 0.000005014978845974127,
      "fluxError": 2.2754563050645296e-16,
      "parseval": 1.0842021724855044e-19
    },
    {
      "i": 0,
      "g": 0.03125,
      "phase": 0,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.4171548416787246,
      "geom": 0.08000006963403243,
      "rail": [
        0.002760357008409059,
        0.00008479396124935775
      ],
      "out": [
        2.335776707769427e-22,
        4.8656181441843666e-14
      ],
      "band": 8.624550022926233e-7,
      "err": 0.000005085620791600576,
      "fluxError": 7.488374117431201e-17,
      "parseval": 2.168404344971009e-19
    },
    {
      "i": 0,
      "g": 0.03125,
      "phase": 1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.41715071149000665,
      "geom": 0.07999073905996265,
      "rail": [
        0.002760285831578675,
        0.00009832686067355648
      ],
      "out": [
        2.3357393760247865e-22,
        6.108493803171421e-14
      ],
      "band": 0.000003470923052894503,
      "err": 0.000005084905554508801,
      "fluxError": 9.532427390562368e-17,
      "parseval": 4.336808689942018e-19
    },
    {
      "i": 0,
      "g": 0.03125,
      "phase": -1,
      "dt": 0.02,
      "N": 256,
      "T": 8,
      "source": 0.41715905608393805,
      "geom": 0.07998305109811736,
      "rail": [
        0.002760294115303235,
        0.000097659709960783
      ],
      "out": [
        2.335808273530966e-22,
        3.763953109225152e-14
      ],
      "band": 0.000003680358154648055,
      "err": 0.000005086150246635945,
      "fluxError": 5.689940953798301e-17,
      "parseval": 1.0842021724855044e-19
    }
  ],
  "ref": [
    {
      "a": {
        "i": 2,
        "g": 0.125,
        "phase": 0,
        "dt": 0.02,
        "N": 1024,
        "T": 256,
        "source": 0.007603390531327683,
        "geom": 0.08000162608709574,
        "rail": [
          0.41092316240044346,
          0.0014730981783208483
        ],
        "out": [
          0.4084724759296605,
          0.0012431078736102866
        ],
        "band": 0.00007830930817376546,
        "err": 0.000004771296091221622,
        "fluxError": 1.6363980618184885e-7,
        "parseval": 3.968179951296946e-17
      },
      "b": {
        "i": 2,
        "g": 0.125,
        "phase": 0,
        "dt": 0.04,
        "N": 1536,
        "T": 256,
        "source": 0.007611271697211215,
        "geom": 0.08000663093064023,
        "rail": [
          0.4109229042709962,
          0.0014644448673576996
        ],
        "out": [
          0.4084722986533245,
          0.0012435280005696427
        ],
        "band": 0.00007942563210413238,
        "err": 0.000019081435235102084,
        "fluxError": 6.597455427411174e-7,
        "parseval": 8.565197162635485e-17
      }
    },
    {
      "a": {
        "i": 2,
        "g": 0.125,
        "phase": 1,
        "dt": 0.02,
        "N": 1024,
        "T": 256,
        "source": 0.00762490204651334,
        "geom": 0.07688700236837416,
        "rail": [
          0.4107960194999724,
          0.004693069809326973
        ],
        "out": [
          0.40834485681278976,
          0.004424790907227407
        ],
        "band": 0.0031567462692514065,
        "err": 0.000004700243948274618,
        "fluxError": 2.675046496345562e-7,
        "parseval": 8.673617379884035e-18
      },
      "b": {
        "i": 2,
        "g": 0.125,
        "phase": 1,
        "dt": 0.04,
        "N": 1536,
        "T": 256,
        "source": 0.007631147834903198,
        "geom": 0.07688978420006855,
        "rail": [
          0.41079573699818006,
          0.004687420207101393
        ],
        "out": [
          0.4083446446533112,
          0.004425388818507012
        ],
        "band": 0.0031597670085260687,
        "err": 0.000018791929005224084,
        "fluxError": 0.0000010790974641341697,
        "parseval": 8.760353553682876e-17
      }
    },
    {
      "a": {
        "i": 2,
        "g": 0.125,
        "phase": -1,
        "dt": 0.02,
        "N": 1024,
        "T": 256,
        "source": 0.007601851827845596,
        "geom": 0.07738669785596203,
        "rail": [
          0.4108261416504828,
          0.004186348777870187
        ],
        "out": [
          0.4083736318988817,
          0.003945916627292263
        ],
        "band": 0.002697231912000879,
        "err": 0.0000046843868138912725,
        "fluxError": 2.5562079821860734e-7,
        "parseval": 7.719519468096792e-17
      },
      "b": {
        "i": 2,
        "g": 0.125,
        "phase": -1,
        "dt": 0.04,
        "N": 1536,
        "T": 256,
        "source": 0.00761192400225059,
        "geom": 0.0773907315997667,
        "rail": [
          0.410825874085496,
          0.004175785127754268
        ],
        "out": [
          0.40837344991932,
          0.003947216554015965
        ],
        "band": 0.0026988401952192202,
        "err": 0.00001876766033814814,
        "fluxError": 0.000001022382855210037,
        "parseval": 1.4224732503009818e-16
      }
    }
  ]
}
~~~

Replay (JavaScript, standalone):
~~~js
function experiment(){
const O=.8,A=.5,P=Math.sqrt(1-O*O*A*A),c=[1,1.2],phi=(1+Math.sqrt(5))/2;
let seed=971205;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
const profiles=[Array(4).fill(1),Array.from({length:4},(_,i)=>1/(i+1)),Array.from({length:4},(_,i)=>phi**(-i)),Array.from({length:4},()=>.3+rand())].map(w=>w.map(a=>a/w.reduce((s,v)=>s+v,0)));
function run(i,g,phase,dt=.04,N=1024,T=4/(g*g)){
 const a=profiles[i], b=a.flatMap(w=>[w,-w]), m=N/2, lo=m-18,hi=m+18, y=[new Float64Array(N),new Float64Array(N)],v=y.map(()=>new Float64Array(N)),f=y.map(()=>new Float64Array(N));
 let x=0,p=(phase===-1?-1:1)*O*A,u=P,fx=0,err=0,flux=0,lastF=0;const moving=phase!==0;
 function force(){
  let S=0,B=0;
  for(let k=0;k<4;k++)S+=a[k]*y[0][m+k-2];
  for(let k=0;k<8;k++)B+=b[k]*y[1][m+k-4];
  const h=moving?1+x:1;u=P-g*(S+h*B);fx=-O*O*x+(moving?g*u*B:0);
  for(let j=0;j<2;j++)for(let k=0;k<N;k++)f[j][k]=c[j]**2*(y[j][(k+1)%N]+y[j][(k+N-1)%N]-2*y[j][k]);
  for(let k=0;k<4;k++)f[0][m+k-2]+=g*u*a[k];
  for(let k=0;k<8;k++)f[1][m+k-4]+=g*u*h*b[k];
 }
 function energies(){let rail=[0,0],out=[0,0];for(let j=0;j<2;j++)for(let k=0;k<N;k++){const kin=v[j][k]**2/2,pot=c[j]**2*(y[j][(k+1)%N]-y[j][k])**2/2;rail[j]+=kin+pot;if(k<lo||k>hi)out[j]+=kin;if(k<lo||k>=hi)out[j]+=pot;}return {source:u*u/2,geom:(p*p+O*O*x*x)/2,rail,out};}
 function power(){return c[1]**2*(v[1][lo]*(y[1][lo]-y[1][lo-1])-v[1][hi]*(y[1][hi+1]-y[1][hi]));}
 force(); const steps=Math.round(T/dt);dt=T/steps;
 for(let n=0;n<steps;n++){
  p+=dt/2*fx;x+=dt*p;
  for(let j=0;j<2;j++)for(let k=0;k<N;k++){v[j][k]+=dt/2*f[j][k];y[j][k]+=dt*v[j][k];}
  force();p+=dt/2*fx;
  for(let j=0;j<2;j++)for(let k=0;k<N;k++)v[j][k]+=dt/2*f[j][k];
  let F=power();flux+=dt*(lastF+F)/2;lastF=F;
  if(n%20===0||n===steps-1){let e=energies();err=Math.max(err,Math.abs(e.source+e.geom+e.rail[0]+e.rail[1]-.5));}
 }
 let e=energies(),band=0,spec=0;for(let k=0;k<N;k++){let om=2*c[1]*Math.abs(Math.sin(Math.PI*k/N)),vr=0,vi=0,yr=0,yi=0;for(let n=0;n<N;n++){let t=2*Math.PI*k*n/N,cs=Math.cos(t),sn=Math.sin(t);vr+=v[1][n]*cs;vi+=v[1][n]*sn;yr+=y[1][n]*cs;yi+=y[1][n]*sn;}let E=(vr*vr+vi*vi+om*om*(yr*yr+yi*yi))/(2*N);spec+=E;if(Math.abs(om-O)<.18)band+=E;}
 let row={i,g,phase,dt,N,T,...e,band,err,fluxError:Math.abs(flux-e.out[1]),parseval:Math.abs(spec-e.rail[1])};
 if(!(err<.0005&&row.fluxError<.0001&&row.parseval<1e-10))throw Error(JSON.stringify(row));return row;
}
const rows=[],short=[],ref=[];
for(let i=0;i<4;i++)for(let g of [.25,.125])for(let phase of [0,1,-1])rows.push(run(i,g,phase));
for(let g of [.125,.0625,.03125])for(let phase of [0,1,-1])short.push(run(0,g,phase,.02,256,8));
for(let phase of [0,1,-1]){let a=run(2,.125,phase,.02,1024),b=run(2,.125,phase,.04,1536);ref.push({a,b});}
return {O,A,P,profiles,rows,short,ref};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE: I97 pending audit; derive whether balanced-channel energy retains a nonzero fraction at release-time scaling or vanishes in a joint limit; do not infer from two couplings. P1/G1 OPEN.
