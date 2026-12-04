# P-I71 — spatial momentum impulse versus frozen geometry (4 December 2026)

Integration obligation ledger supplement; pending audit. Source I70 f4bb33deba047b0aa0534632b2ecbdf3f5d5d269; manager M71 BOARD ac611aa6d82c282a63884bdf164bf22920ed2019 accepts exact I70 moments only; I69 remains pending. AGENTS a45bff80 read; previous MANUSCRIPT e8819c0b and OBLIGATIONS f1b44be5 fetched. Historical and auxiliary records not exhaustively recovered. This is a new physical spatial receiver, not another static moment sweep.

For open free compact rotors with H=sum p_i²/2+sum V(u_j,u_(j+1)), u_j=theta_(j+1)-theta_j, V as I70, use physical time sqrt(I/J2), dimensionless temperature t=k_B T/J2. Define response R_i(s)=E[partial p_i(s)/partial p_c(0)] to an instantaneous local momentum kick at central site c. Exact canonical Gaussian integration by parts gives R_i(s)=E[p_i(s)p_c(0)]/t. Total momentum conservation gives sum_i R_i(s)=1 for all s, even nonlinear; this is signed response, not energy or probability transport. Tangent equation Qdot=P, Pdot=-H_V(theta(s))Q, Q(0)=0, P(0)=e_c. Thus frozen Hessian control at zero bond angle is an independent harmonic benchmark, not the full thermal dynamics. Exact local initial R''(0)=-E[H_V e_c]. No arithmetic inserted. Physical discriminator: impulse a single rotor by a calibrated angular momentum, record signed angular-velocity response across sites, compare with equilibrium velocity covariance and conservation sum, and compare thermal profile with separately calibrated cold linear wave response. A profile difference at fixed s is not itself a speed or a prime spectrum.

Executed the following JS certificate. Initial finite free open bond Gibbs distribution sampled by backward conditional messages on a truncated 181-point midpoint grid; momenta Gaussian. The discretized angle distribution is approximate to continuous equilibrium; no cutoff or grid refinement. Actual continuous nonlinear trajectories and tangent system integrated with velocity Verlet at dt=.05 and .025; a central finite difference on one sample per setting checks tangent. Three models (native critical, golden detuned, sextic), two temperatures, two sizes, 24 preparations each. Cold-Hessian tangent benchmark propagated along the same background trajectory, with constant Hessian at zero; not an actual thermal response. Width is squared coherent mean response weighted RMS site distance, not an energy flux or causal velocity. Covariance estimator has only 24 samples; not asserted to match impulse numerically. Max energy error sampled at 0,4,16,32 only; no long-time convergence, uncertainty intervals, laboratory or CI replay. The dynamics are finite open chain with boundary effects possible; report edge weights. Parameters and time windows investigator-selected. No fundamental discovery or broad falsification. Manager audit requested; next step if warranted is independently calibrated response on larger systems with statistical uncertainty and physical duration convergence, not further static moments. P1/G1 OPEN.

Executed receipt:
```json
{
  "rows": [
    {
      "kind": "critical",
      "t": 0.01,
      "N": 64,
      "n": 24,
      "cv0": 0.8846796195967453,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.8846796195967453,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.03443627212791514,
            "rms": 5.234001852116647,
            "edge": 1.2161985382547933e-27
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 2.031737400599068e-27
          },
          "covCenter": -0.15518283550543077,
          "ref": 0.002077412206224316
        },
        {
          "time": 16,
          "native": {
            "center": 0.09285760811212694,
            "rms": 21.41051743943697,
            "edge": 0.31776290997083484
          },
          "frozen": {
            "center": 0.11442893479804203,
            "rms": 21.986898696511762,
            "edge": 0.3697050207862303
          },
          "covCenter": 0.005818230671512964,
          "ref": 0.0052610781679417185
        },
        {
          "time": 32,
          "native": {
            "center": 0.00747974021702077,
            "rms": 14.997821573578923,
            "edge": 0.06830123867875988
          },
          "frozen": {
            "center": 0.02636415068087852,
            "rms": 13.305621132461503,
            "edge": 0.027661307918157154
          },
          "covCenter": 0.26803257000397734,
          "ref": 0.012691844944002245
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.01,
      "N": 128,
      "n": 24,
      "cv0": 0.7757149215668143,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.7757149215668143,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.03454713796193411,
            "rms": 5.267390034076429,
            "edge": 3.443714848546826e-95
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 1.1916964152464499e-94
          },
          "covCenter": 0.08660153900357444,
          "ref": 0.002084772583559602
        },
        {
          "time": 16,
          "native": {
            "center": 0.09427583148388716,
            "rms": 22.073359303323553,
            "edge": 3.9871606001449e-24
          },
          "frozen": {
            "center": 0.11442893479797375,
            "rms": 22.2599245459123,
            "edge": 2.1602732710078072e-23
          },
          "covCenter": 0.19445459480497257,
          "ref": 0.005260339167843561
        },
        {
          "time": 32,
          "native": {
            "center": 0.03917148852729267,
            "rms": 45.03286720872862,
            "edge": 0.1783043108725769
          },
          "frozen": {
            "center": 0.03362107110754584,
            "rms": 44.506428971041544,
            "edge": 0.2199269039166522
          },
          "covCenter": 0.019582659595016223,
          "ref": 0.008169699640211988
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.001,
      "N": 64,
      "n": 24,
      "cv0": 1.050726670348983,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.050726670348983,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.027802383749578222,
            "rms": 5.262526392230944,
            "edge": 1.8723871315318978e-27
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 2.031737400599068e-27
          },
          "covCenter": -0.3381523428348146,
          "ref": 0.002125289563616961
        },
        {
          "time": 16,
          "native": {
            "center": 0.10903274849162081,
            "rms": 21.944291289973123,
            "edge": 0.36520432540548087
          },
          "frozen": {
            "center": 0.11442893479804203,
            "rms": 21.986898696511762,
            "edge": 0.3697050207862303
          },
          "covCenter": 0.05877927466512111,
          "ref": 0.0054456612881520206
        },
        {
          "time": 32,
          "native": {
            "center": 0.019700980047097607,
            "rms": 12.739824537732467,
            "edge": 0.016719341147045992
          },
          "frozen": {
            "center": 0.02636415068087852,
            "rms": 13.305621132461503,
            "edge": 0.027661307918157154
          },
          "covCenter": 0.19465430843894718,
          "ref": 0.014077123164523399
        }
      ]
    },
    {
      "kind": "critical",
      "t": 0.001,
      "N": 128,
      "n": 24,
      "cv0": 0.9792265466938592,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.9792265466938592,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.028029765408410807,
            "rms": 5.268503454180395,
            "edge": 8.43689666663763e-95
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 1.1916964152464499e-94
          },
          "covCenter": -0.7799968670038836,
          "ref": 0.0021227188352027915
        },
        {
          "time": 16,
          "native": {
            "center": 0.10934476013484414,
            "rms": 22.2246396680645,
            "edge": 1.3871734528384642e-23
          },
          "frozen": {
            "center": 0.11442893479797375,
            "rms": 22.2599245459123,
            "edge": 2.1602732710078072e-23
          },
          "covCenter": 0.21336481316077807,
          "ref": 0.005453873297725342
        },
        {
          "time": 32,
          "native": {
            "center": 0.030840496341651157,
            "rms": 44.75777621183698,
            "edge": 0.2086076526109658
          },
          "frozen": {
            "center": 0.03362107110754584,
            "rms": 44.506428971041544,
            "edge": 0.2199269039166522
          },
          "covCenter": 0.25736948660039893,
          "ref": 0.007975747815605571
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.01,
      "N": 64,
      "n": 24,
      "cv0": 1.3001481576110203,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.3001481576110203,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": 0.11158754893846518,
            "rms": 6.164790028113454,
            "edge": 3.2956199996131995e-27
          },
          "frozen": {
            "center": 0.11250985005645216,
            "rms": 6.1695762897855,
            "edge": 3.558669134269568e-27
          },
          "covCenter": 0.3385686664454072,
          "ref": 0.003586765506855244
        },
        {
          "time": 16,
          "native": {
            "center": 0.06566612640268621,
            "rms": 24.24323819984519,
            "edge": 0.3712754982065084
          },
          "frozen": {
            "center": 0.06692769631382334,
            "rms": 24.2665270407747,
            "edge": 0.37043700096522525
          },
          "covCenter": -0.13612656280029878,
          "ref": 0.008969779647208086
        },
        {
          "time": 32,
          "native": {
            "center": 0.03344768590772991,
            "rms": 14.768566923999053,
            "edge": 0.08433169482447275
          },
          "frozen": {
            "center": 0.034680071889579396,
            "rms": 14.710172091975515,
            "edge": 0.08312628572363659
          },
          "covCenter": 0.31428331638261675,
          "ref": 0.021509931298039853
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.01,
      "N": 128,
      "n": 24,
      "cv0": 1.2604526280572625,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.2604526280572625,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": 0.11124912834987254,
            "rms": 6.169464568441653,
            "edge": 1.6493058035491838e-94
          },
          "frozen": {
            "center": 0.11250985005645216,
            "rms": 6.1695762897855,
            "edge": 1.9616030850949598e-94
          },
          "covCenter": 0.19290467078152876,
          "ref": 0.0035890405027558248
        },
        {
          "time": 16,
          "native": {
            "center": 0.06585671124822412,
            "rms": 25.00490710761424,
            "edge": 1.5996324965447382e-22
          },
          "frozen": {
            "center": 0.06692769631336322,
            "rms": 25.03640392001155,
            "edge": 1.9421959898127918e-22
          },
          "covCenter": 0.15969899800299198,
          "ref": 0.008962347697452803
        },
        {
          "time": 32,
          "native": {
            "center": 0.049039835292179736,
            "rms": 50.35097311108998,
            "edge": 0.31098910908860095
          },
          "frozen": {
            "center": 0.04847582974155284,
            "rms": 50.552386590838616,
            "edge": 0.3116240636584976
          },
          "covCenter": -0.11352808478247427,
          "ref": 0.015464313749514305
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.001,
      "N": 64,
      "n": 24,
      "cv0": 0.4521495880137929,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.4521495880137929,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": 0.11237690170056575,
            "rms": 6.169624420757733,
            "edge": 3.5309166452816556e-27
          },
          "frozen": {
            "center": 0.11250985005645216,
            "rms": 6.1695762897855,
            "edge": 3.558669134269568e-27
          },
          "covCenter": 0.12804024444390355,
          "ref": 0.0035880661375953804
        },
        {
          "time": 16,
          "native": {
            "center": 0.0668248164704377,
            "rms": 24.263068415087588,
            "edge": 0.370390023568647
          },
          "frozen": {
            "center": 0.06692769631382334,
            "rms": 24.2665270407747,
            "edge": 0.37043700096522525
          },
          "covCenter": 0.1427857574777326,
          "ref": 0.008898685898913202
        },
        {
          "time": 32,
          "native": {
            "center": 0.03465059689792122,
            "rms": 14.716718045406457,
            "edge": 0.08331329439378922
          },
          "frozen": {
            "center": 0.034680071889579396,
            "rms": 14.710172091975515,
            "edge": 0.08312628572363659
          },
          "covCenter": 0.05871030518761391,
          "ref": 0.022312566059579292
        }
      ]
    },
    {
      "kind": "golden",
      "t": 0.001,
      "N": 128,
      "n": 24,
      "cv0": 0.8807599445666262,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.8807599445666262,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": 0.11235394413963715,
            "rms": 6.1695026218797615,
            "edge": 1.9285161665288341e-94
          },
          "frozen": {
            "center": 0.11250985005645216,
            "rms": 6.1695762897855,
            "edge": 1.9616030850949598e-94
          },
          "covCenter": 0.2547658180263819,
          "ref": 0.0035886619242872786
        },
        {
          "time": 16,
          "native": {
            "center": 0.06679141386224444,
            "rms": 25.033892758473794,
            "edge": 1.9035598827270244e-22
          },
          "frozen": {
            "center": 0.06692769631336322,
            "rms": 25.03640392001155,
            "edge": 1.9421959898127918e-22
          },
          "covCenter": -0.00003115689260262426,
          "ref": 0.008903461345558888
        },
        {
          "time": 32,
          "native": {
            "center": 0.04857381743007048,
            "rms": 50.53156144657619,
            "edge": 0.3115542154168291
          },
          "frozen": {
            "center": 0.04847582974155284,
            "rms": 50.552386590838616,
            "edge": 0.3116240636584976
          },
          "covCenter": 0.05696988845813429,
          "ref": 0.015640893380145862
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.01,
      "N": 64,
      "n": 24,
      "cv0": 0.9722907731633428,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 0.9722907731633428,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.03344580338705746,
            "rms": 5.273189192471719,
            "edge": 3.3822575211795195e-27
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 2.031737400599068e-27
          },
          "covCenter": 0.11125679259933544,
          "ref": 0.002226207725151308
        },
        {
          "time": 16,
          "native": {
            "center": 0.09058576193765035,
            "rms": 22.257765400923102,
            "edge": 0.3614348325528449
          },
          "frozen": {
            "center": 0.11442893479804203,
            "rms": 21.986898696511762,
            "edge": 0.3697050207862303
          },
          "covCenter": -0.007379004623858196,
          "ref": 0.005510421570408042
        },
        {
          "time": 32,
          "native": {
            "center": -0.02737099527444239,
            "rms": 14.143163974353381,
            "edge": 0.06223699284838342
          },
          "frozen": {
            "center": 0.02636415068087852,
            "rms": 13.305621132461503,
            "edge": 0.027661307918157154
          },
          "covCenter": 0.07619016642756724,
          "ref": 0.01153424362655181
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.01,
      "N": 128,
      "n": 24,
      "cv0": 1.1973988805098044,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.1973988805098044,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.03516620158884014,
            "rms": 5.293312753625909,
            "edge": 2.9009997292718483e-94
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 1.1916964152464499e-94
          },
          "covCenter": -0.17794416435039412,
          "ref": 0.0021943432034422228
        },
        {
          "time": 16,
          "native": {
            "center": 0.09514521413599747,
            "rms": 23.016082664890444,
            "edge": 1.5254638116214462e-23
          },
          "frozen": {
            "center": 0.11442893479797375,
            "rms": 22.2599245459123,
            "edge": 2.1602732710078072e-23
          },
          "covCenter": 0.010432644424103367,
          "ref": 0.00504661557297037
        },
        {
          "time": 32,
          "native": {
            "center": 0.014200987671453905,
            "rms": 45.40596201561229,
            "edge": 0.2359971645499497
          },
          "frozen": {
            "center": 0.03362107110754584,
            "rms": 44.506428971041544,
            "edge": 0.2199269039166522
          },
          "covCenter": -0.5093947927237833,
          "ref": 0.007322056813594503
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.001,
      "N": 64,
      "n": 24,
      "cv0": 1.3113206149176528,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.3113206149176528,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.026536618391473404,
            "rms": 5.265351327040328,
            "edge": 2.1208425244284546e-27
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 2.031737400599068e-27
          },
          "covCenter": 0.13998149643185748,
          "ref": 0.0021420190871987987
        },
        {
          "time": 16,
          "native": {
            "center": 0.11165558639097506,
            "rms": 22.028872907955225,
            "edge": 0.3694978904171868
          },
          "frozen": {
            "center": 0.11442893479804203,
            "rms": 21.986898696511762,
            "edge": 0.3697050207862303
          },
          "covCenter": -0.012232017492433828,
          "ref": 0.005529833313171542
        },
        {
          "time": 32,
          "native": {
            "center": 0.01985580566719008,
            "rms": 13.311744742172072,
            "edge": 0.02683624034541851
          },
          "frozen": {
            "center": 0.02636415068087852,
            "rms": 13.305621132461503,
            "edge": 0.027661307918157154
          },
          "covCenter": -0.004244802833093128,
          "ref": 0.013955925399974674
        }
      ]
    },
    {
      "kind": "sextic",
      "t": 0.001,
      "N": 128,
      "n": 24,
      "cv0": 1.1960564631046142,
      "out": [
        {
          "time": 0,
          "native": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "frozen": {
            "center": 0.9999999999999996,
            "rms": 0,
            "edge": 0
          },
          "covCenter": 1.1960564631046142,
          "ref": 0
        },
        {
          "time": 4,
          "native": {
            "center": -0.026755965640796596,
            "rms": 5.266333511405381,
            "edge": 1.2583919226563403e-94
          },
          "frozen": {
            "center": -0.02535066920321196,
            "rms": 5.264770087065922,
            "edge": 1.1916964152464499e-94
          },
          "covCenter": -0.1894025836648903,
          "ref": 0.002145415519376359
        },
        {
          "time": 16,
          "native": {
            "center": 0.11125656264577957,
            "rms": 22.328733276989293,
            "edge": 2.088607643249526e-23
          },
          "frozen": {
            "center": 0.11442893479797375,
            "rms": 22.2599245459123,
            "edge": 2.1602732710078072e-23
          },
          "covCenter": -0.3044439065530155,
          "ref": 0.005527584314798384
        },
        {
          "time": 32,
          "native": {
            "center": 0.025883697721501363,
            "rms": 44.44188183671485,
            "edge": 0.21664640863865936
          },
          "frozen": {
            "center": 0.03362107110754584,
            "rms": 44.506428971041544,
            "edge": 0.2199269039166522
          },
          "covCenter": 0.0799011740386934,
          "ref": 0.007977688920744342
        }
      ]
    }
  ],
  "maxEnergy": 0.0018533720036678287,
  "maxSum": 9.103828801926284e-15,
  "maxFD": 2.4722096855778197e-8,
  "maxRef": 0.022312566059579292,
  "runs": 888,
  "seed": 711205
}
```

Reproduction:
```javascript
function certificate(){
 let seed=711205;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),gauss=()=>Math.sqrt(-2*Math.log(Math.max(rand(),1e-15)))*Math.cos(2*Math.PI*rand());
 const phi=(1+Math.sqrt(5))/2, times=[0,4,16,32], rows=[];let maxEnergy=0,maxSum=0,maxRef=0,maxFD=0,runs=0;
 function model(kind){const s=kind==="sextic",delta=kind==="golden"?phi:0;
 return (u,v)=>s?[(u-v)**2/2+(u**6+v**6)/4,u-v+1.5*u**5,v-u+1.5*v**5,1+7.5*u**4,1+7.5*v**4,-1]:
 [3-2*Math.cos(u)-2*Math.cos(v)+Math.cos(u+v)+delta*(2-Math.cos(u)-Math.cos(v))/2,(2+delta/2)*Math.sin(u)-Math.sin(u+v),(2+delta/2)*Math.sin(v)-Math.sin(u+v),(2+delta/2)*Math.cos(u)-Math.cos(u+v),(2+delta/2)*Math.cos(v)-Math.cos(u+v),-Math.cos(u+v)]}
 function sampler(V,t,N,kind){let n=181,a=Math.min(kind==="sextic"?Infinity:Math.PI,7*t**(kind==="sextic"?.25:kind==="golden"?.5:1/3)),x=Array.from({length:n},(_,i)=>(2*i+1-n)*a/n),K=x.map(u=>Float64Array.from(x,v=>Math.exp(-V(u,v)[0]/t))),msg=[Float64Array.from(x,()=>1)];
 for(let j=1;j<N-1;j++){let m=Float64Array.from(K,row=>row.reduce((z,v,i)=>z+v*msg[j-1][i],0)),scale=Math.max(...m);msg.push(m.map(v=>v/scale))}
 function pick(weights){let z=rand()*weights.reduce((a,b)=>a+b,0);for(let i=0;i<weights.length;i++){z-=weights[i];if(z<=0)return i}return weights.length-1}
 return ()=>{let k=pick(msg[N-2]),q=[0];q.push(x[k]);for(let j=N-3;j>=0;j--){k=pick(K[k].map((v,i)=>v*msg[j][i]));q.push(q.at(-1)+x[k])}return q}
 }
 function evolve(V,q0,p0,dt,h=0,freeze=false){let N=q0.length,c=N>>1,q=Float64Array.from(q0),p=Float64Array.from(p0),Q=new Float64Array(N),P=new Float64Array(N),F=new Float64Array(N),G=new Float64Array(N);P[c]=1;p[c]+=h;let E0=0,err=0,cons=0,profiles=[],real=[],E;
 function force(){F.fill(0);G.fill(0);let U=0;for(let j=0;j<N-2;j++){let u=q[j+1]-q[j],v=q[j+2]-q[j+1],a=Q[j+1]-Q[j],b=Q[j+2]-Q[j+1],[w,du,dv,aa,bb,ab]=V(u,v);if(freeze){let z=V(0,0);aa=z[3];bb=z[4];ab=z[5]}let A=aa*a+ab*b,B=ab*a+bb*b;F[j]+=du;F[j+1]+=dv-du;F[j+2]-=dv;G[j]+=A;G[j+1]+=B-A;G[j+2]-=B;U+=w}return U+p.reduce((a,b)=>a+b*b/2,0)}
 E0=force();let step=0;for(let time of times){let last=Math.round(time/dt);for(;step<last;step++){for(let i=0;i<N;i++){p[i]+=dt*F[i]/2;P[i]+=dt*G[i]/2;q[i]+=dt*p[i];Q[i]+=dt*P[i]}E=force();for(let i=0;i<N;i++){p[i]+=dt*F[i]/2;P[i]+=dt*G[i]/2} // recompute energy at full step only at sample
 }E=force();err=Math.max(err,Math.abs(E-E0)/Math.max(E0,1e-12));cons=Math.max(cons,Math.abs(P.reduce((a,b)=>a+b,0)-1));profiles.push(Array.from(P));real.push(Array.from(p));}
 runs++;maxEnergy=Math.max(maxEnergy,err);maxSum=Math.max(maxSum,cons);return {profiles,real}
 }
 for(const kind of ["critical","golden","sextic"])for(const t of [.01,.001])for(const N of [64,128]){
 const V=model(kind),sample=sampler(V,t,N,kind),n=24,avg=times.map(()=>new Float64Array(N)),coarse=times.map(()=>new Float64Array(N)),cov=times.map(()=>new Float64Array(N)),frozen=times.map(()=>new Float64Array(N));let cv0=0;
 for(let trial=0;trial<n;trial++){let q=sample(),p=q.map(()=>Math.sqrt(t)*gauss()),a=evolve(V,q,p,.05),b=evolve(V,q,p,.025),f=evolve(V,q,p,.025,0,true);cv0+=p[N>>1]**2/(n*t);
 for(let j=0;j<times.length;j++)for(let i=0;i<N;i++){avg[j][i]+=b.profiles[j][i]/n;coarse[j][i]+=a.profiles[j][i]/n;frozen[j][i]+=f.profiles[j][i]/n;cov[j][i]+=b.real[j][i]*p[N>>1]/(n*t)}
 if(trial===0){let plus=evolve(V,q,p,.025,1e-6),minus=evolve(V,q,p,.025,-1e-6);for(let j=0;j<times.length;j++)for(let i=0;i<N;i++)maxFD=Math.max(maxFD,Math.abs((plus.real[j][i]-minus.real[j][i])/2e-6-b.profiles[j][i]))}
 }
 function stats(a){let c=N>>1,w=a.reduce((s,z)=>s+z*z,0);return {center:a[c],rms:Math.sqrt(a.reduce((s,z,i)=>s+z*z*(i-c)**2,0)/w),edge:a.reduce((s,z,i)=>s+(Math.abs(i-c)>=N/2-4?z*z:0),0)/w}}
 let out=times.map((time,j)=>{let ref=Math.max(...avg[j].map((z,i)=>Math.abs(z-coarse[j][i])));maxRef=Math.max(maxRef,ref);return {time,native:stats(avg[j]),frozen:stats(frozen[j]),covCenter:cov[j][N>>1],ref}});
 rows.push({kind,t,N,n,cv0,out})
 }
 if(maxEnergy>.02||maxSum>1e-7||maxFD>1e-3||maxRef>.04)throw Error(JSON.stringify({maxEnergy,maxSum,maxFD,maxRef,runs}));
 return {rows,maxEnergy,maxSum,maxFD,maxRef,runs,seed:711205};
}
console.log(JSON.stringify(certificate(),null,2));
```
