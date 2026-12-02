# SC21 — Calibrated local vs global wave-trace visibility (2026-12-02)

Manager handoff P-M16: retire SC20 ordinary mixing, test resolution/window dependence and local/global readout on a closed graph. Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), CONTINUITY_PROTOCOL.md (61459cfddab270c187cf628ed60b84749d290a0c), BOARD.md (2445f8e96324b9986f550cc2f02538c27bae54c6), SC20 (e262fd30c66cf1953278d8dc77cca21b92fa62be), SPIRAL_COMPUTATION.md and peer SPIRAL_PHYSICS_QUANTUM_GRAPH_2026-12-01.md (equal-delay binary network; distinct from variable-delay local ports here). User physics-first directive governs. Older full transcripts and unrelated Cathedral state not freshly retrieved. No old files, gates or workflows changed. P1 OPEN.

## Model and exact prediction
Two triangles linked by one bridge, 7 undirected edges, 14 directed bonds. Independent equal-impedance waveguides of lengths ell*L_e and propagation speed c, wave-number variable k=omega ell/c. Junction continuity and zero summed flux give Kirchhoff vertex scattering C_v=2 J/d_v-I in incoming/reversed outgoing coordinates: C_v^2=I and real symmetric. U(k)=S D(k), D_bb=exp(i(k L_e+theta_e)); static reciprocal edge phase control theta_e is the same for both directions (ideal phase shifter over tested band, not assumed dispersionless at all physical frequencies). For real k U is unitary: flux norm conserved. No arithmetic input or fitting. m-step return is the diagonal of U^m; local directional launch and matched coherent reception define its diagonal entry. Global trace is the coherent sum of all 14 separately normalized port returns, not an intensity or single physical port. Step count m is a path-tagged diagnostic (can be measured in a switched delay network or by reconstructing calibrated scattering matrix, not automatically a time gate in an ordinary unswitched graph). Each diagonal is a signed sum of actual scattering paths with length sum and phase. This is related to standard graph periodic-orbit theory (Kottos & Smilansky https://arxiv.org/abs/chao-dyn/9812005); no novelty asserted for that theory.

The actual derivative trace weight is important: cyclicity and U'=i U L imply (1/(i m))d tr(U^m)/dk=tr(L U^m). The logarithmic determinant expansion for |r|<1 is -sum_(m>=1) r^m tr(U^m)/m, absolutely convergent by |tr|<=14. Differentiation at fixed r gives -i sum r^m tr(L U^m). This is NOT an unweighted local port return; even a global trace proxy must account for the length derivative for spectral density. No real-axis limiting assertion needed here.

For m=3 the only nonzero closed paths are triangles, each has six directed starts with amplitude 2/3 (one degree-3 transmission, two degree-2 transmissions). Therefore tr U^3 =4 exp(i(k A+Theta_A))+4 exp(i(k B+Theta_B)), where A,B are the perimeters, Theta sums of reciprocal edge phases. A directed port on left triangle returns (2/3) exp(i(k A+Theta_A)) and has exactly zero right-triangle contribution; bridge port returns zero. Hence global trace cannot infer local observability, even on a connected conservative graph, even at infinite bandwidth. Conversely if A=B and Theta_B-Theta_A=pi, global trace vanishes identically despite nonzero returns on both loops. This is cancellation of amplitudes, not energy loss. Same-perimeter geometries with different individual edge lengths have identical m=3 global and corresponding local trace, not necessarily full spectra. Equal-perimeter cancellation also occurs in the length-weighted m=3 trace. Phase control requires a calibrated relative loop phase, and equal geometric delays to within resolution.

For a symmetric band [-K,K] about a calibrated zero reference (or a band shifted to k0 with explicit phase redefinition), normalized inverse transform of each path is its amplitude times W(K(L-t)). Rectangular W(x)=sin(x)/x. Hann weight 1+cos(pi k/K) gives W(x)=sinc(x)+[sinc(x+pi)+sinc(x-pi)]/2. Physical time t_phys=t ell/c. Thus local spectral leakage at B from left A is exactly (2/3)|W(K(A-B))| and is not a true right-loop path. Increasing K and changing window separates resolution leakage from actual path support. Experimental discrimination: use network analyzer phase-calibrated repeated scattering readout, same total port flux, vary bandwidth and loop phase independently; near equality the global cancellation is reversible while local returns stay constant. Nonideal loss, finite phase-shifter bandwidth, port coupling and m-tagging must be measured independently; no claim of hardware test or arithmetic spectrum.

## Executed numerical certificate
Actual local V8 execution, standalone source below; 12 geometries (equal perimeter, golden lengths, non-golden perimeter-matched, phase-flipped equal perimeter and eight seeded random length + static phase controls). Each at 3 bandwidths and 2 window functions, 6 k values for dense-matrix comparison, m=2,3,4,6,8. Exact integer path coefficient grouping via common denominator 3^m; independent complex matrix powers, unitarity checks, central finite difference for length-weighted trace, 8192 midpoint samples for independent window integral. Tolerance checks succeeded. Max unitarity error 4.440892098500626e-16; max matrix/path discrepancy 1.013137973595541e-13; max window quadrature discrepancy 0.0000017803134879937963; max derivative discrepancy 1.7094010830988705e-8. Floating-point diagnostics, not rigorous error intervals. Random controls are finite, fixed seed, not uncertainty estimate for physical hardware. No CI or apparatus execution claimed.

Full receipt:
```json
{
  "N": 14,
  "ms": [
    2,
    3,
    4,
    6,
    8
  ],
  "seed": 20261202,
  "maxUnit": 4.440892098500626e-16,
  "maxMatrix": 1.013137973595541e-13,
  "maxWindow": 0.0000017803134879937963,
  "maxDerivative": 1.7094010830988705e-8,
  "numberOfConfigurations": 12,
  "out": [
    {
      "name": "equal-perimeter",
      "L": [
        1,
        1.1,
        1.25,
        0.9,
        1.2,
        1.25,
        0.9
      ],
      "phase": [
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "A": 3.35,
      "B": 3.35,
      "d": 0,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 8,
          "globalAtB": 8,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        }
      ]
    },
    {
      "name": "golden-lengths",
      "L": [
        1,
        1.1,
        1.25,
        1.618033988749895,
        0.6180339887498948,
        1.2,
        0.9
      ],
      "phase": [
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "A": 3.35,
      "B": 3.43606797749979,
      "d": 0.0860679774997899,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 6.850354723461806,
          "globalAtB": 6.850354723461806,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.4750591205769675,
          "rightAtA": 0.4750591205769675,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.7125886808654512
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 7.528288948676596,
          "globalAtB": 7.528288948676598,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.588048158112766,
          "rightAtA": 0.588048158112766,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.8820722371691491
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.491972779805416,
          "globalAtB": 3.4919727798054154,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.08467120336576402,
          "rightAtA": 0.08467120336576402,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.12700680504864603
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.244917396915842,
          "globalAtB": 4.2449173969158425,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.04081956615264054,
          "rightAtA": 0.04081956615264054,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.06122934922896081
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 3.99233144434189,
          "globalAtB": 3.9923314443418887,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.0012780926096851188,
          "rightAtA": 0.0012780926096851188,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0019171389145276783
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 4.000159136707609,
          "globalAtB": 4.00015913670761,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00002652278460161548,
          "rightAtA": 0.00002652278460161548,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00003978417690242322
        }
      ]
    },
    {
      "name": "same-perimeter-nongolden",
      "L": [
        1,
        1.1,
        1.25,
        0.9,
        1.2,
        1.33606797749979,
        0.9
      ],
      "phase": [
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "A": 3.35,
      "B": 3.43606797749979,
      "d": 0.0860679774997899,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 6.850354723461806,
          "globalAtB": 6.850354723461806,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.4750591205769675,
          "rightAtA": 0.4750591205769675,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.7125886808654512
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 7.528288948676596,
          "globalAtB": 7.528288948676598,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.588048158112766,
          "rightAtA": 0.588048158112766,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.8820722371691491
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.491972779805416,
          "globalAtB": 3.4919727798054154,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.08467120336576402,
          "rightAtA": 0.08467120336576402,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.12700680504864603
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.244917396915842,
          "globalAtB": 4.2449173969158425,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.04081956615264054,
          "rightAtA": 0.04081956615264054,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.06122934922896081
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 3.99233144434189,
          "globalAtB": 3.9923314443418887,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.0012780926096851188,
          "rightAtA": 0.0012780926096851188,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0019171389145276783
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 4.000159136707609,
          "globalAtB": 4.00015913670761,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00002652278460161548,
          "rightAtA": 0.00002652278460161548,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00003978417690242322
        }
      ]
    },
    {
      "name": "equal-perimeter-pi",
      "L": [
        1,
        1.1,
        1.25,
        0.9,
        1.2,
        1.25,
        0.9
      ],
      "phase": [
        0,
        0,
        0,
        3.141592653589793,
        0,
        0,
        0
      ],
      "A": 3.35,
      "B": 3.35,
      "d": 0,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 5.378339630426945e-16,
          "globalAtB": 5.378339630426945e-16,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6666666666666666,
          "rightAtA": 0.6666666666666666,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1
        }
      ]
    },
    {
      "name": "random0",
      "L": [
        1.2112636821344496,
        1.2693592227995396,
        1.1491847818717362,
        1.3878994297236205,
        1.4871150875464083,
        1.2299525633454325,
        1.3793569339439273
      ],
      "phase": [
        5.413964691051955,
        3.684253830588863,
        0.7175504045116705,
        5.09210153202231,
        2.7710572928132944,
        3.006393025548321,
        0.028947684598685384
      ],
      "A": 3.6298076868057256,
      "B": 4.104967080615461,
      "d": 0.4751593938097356,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.274900917085719,
          "globalAtB": 4.274900917085718,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.08493266719912827,
          "rightAtA": 0.08493266719912829,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.12739900079869243
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 3.9491851148635617,
          "globalAtB": 3.949185114863562,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.017489388697816702,
          "rightAtA": 0.017489388697816705,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.02623408304672506
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.9462725776454963,
          "globalAtB": 3.946272577645496,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.018514633317471062,
          "rightAtA": 0.018514633317471066,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0277719499762066
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.0005924684358956,
          "globalAtB": 4.000592468435895,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.0001997267054724,
          "rightAtA": 0.0001997267054724,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0002995900582086
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 4.012601716517988,
          "globalAtB": 4.01260171651799,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.004228690876257724,
          "rightAtA": 0.004228690876257725,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.006343036314386587
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 3.999991629235238,
          "globalAtB": 3.99999162923524,
          "leftAtA": 0.6666666666666665,
          "leftAtB": 0.000002822519139676974,
          "rightAtA": 0.000002822519139676974,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.000004233778709515461
        }
      ]
    },
    {
      "name": "random1",
      "L": [
        1.584701350145042,
        0.8037045542150736,
        0.9119592236354948,
        1.5155762501060963,
        1.146562228165567,
        0.8816916685551406,
        1.213456123508513
      ],
      "phase": [
        1.907240368376826,
        2.2659403898096495,
        1.4521158131722747,
        6.001360483884477,
        5.9174828630506076,
        1.8981898954797307,
        4.605907968840297
      ],
      "A": 3.30036512799561,
      "B": 3.543830146826804,
      "d": 0.24346501883119398,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.2845192575251545,
          "globalAtB": 4.2845192575251545,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.11713677796253673,
          "rightAtA": 0.11713677796253674,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.1757051669438051
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 3.7740462267617905,
          "globalAtB": 3.774046226761789,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.21793142088125328,
          "rightAtA": 0.21793142088125328,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.3268971313218799
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.989409444683814,
          "globalAtB": 3.989409444683813,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.005385241767590747,
          "rightAtA": 0.005385241767590747,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00807786265138612
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.000453898579837,
          "globalAtB": 4.000453898579837,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00022818917646431092,
          "rightAtA": 0.00022818917646431092,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0003422837646964664
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 4.010392256842906,
          "globalAtB": 4.010392256842905,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.005173138124335774,
          "rightAtA": 0.005173138124335775,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.007759707186503663
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 3.9999738025995377,
          "globalAtB": 3.999973802599538,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.000013176666293230239,
          "rightAtA": 0.000013176666293230237,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00001976499943984536
        }
      ]
    },
    {
      "name": "random2",
      "L": [
        1.0522353479638697,
        1.0314239382743837,
        1.5197105465456844,
        1.1863433334976436,
        1.526044543273747,
        1.0822471119463444,
        1.162866867147386
      ],
      "phase": [
        2.8344460598384487,
        1.6629621041551828,
        5.042155678685612,
        5.757516625871882,
        2.924197634694653,
        0.10605081853941302,
        5.91396823162353
      ],
      "A": 3.6033698327839376,
      "B": 3.794634988717735,
      "d": 0.19126515593379745,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.078230725847523,
          "globalAtB": 4.078230725847523,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.01770240131849778,
          "rightAtA": 0.01770240131849778,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.02655360197774667
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 5.6973078128308705,
          "globalAtB": 5.697307812830871,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.34630064880856226,
          "rightAtA": 0.34630064880856226,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.5194509732128434
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.9243408664818396,
          "globalAtB": 3.9243408664818396,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.01741084366220401,
          "rightAtA": 0.01741084366220401,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.026116265493306017
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.005383723408409,
          "globalAtB": 4.00538372340841,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.0012276630783930689,
          "rightAtA": 0.0012276630783930689,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0018414946175896035
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 3.942842436113393,
          "globalAtB": 3.9428424361133945,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.013125125796095012,
          "rightAtA": 0.013125125796095012,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.01968768869414252
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 4.0002377951697445,
          "globalAtB": 4.000237795169744,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00005425541842729354,
          "rightAtA": 0.00005425541842729355,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00008138312764094033
        }
      ]
    },
    {
      "name": "random3",
      "L": [
        0.9721209427341819,
        1.401058992370963,
        1.1081306556239725,
        0.9684068709611893,
        0.8357410518452526,
        0.8631770972162486,
        0.8465982543304563
      ],
      "phase": [
        1.1635185349772355,
        3.266347994516213,
        3.734304736072833,
        2.947013215820901,
        1.6392283927165505,
        2.07214952779096,
        4.16799944613546
      ],
      "A": 3.4813105907291173,
      "B": 2.6673250200226906,
      "d": 0.8139855707064267,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.011096348800453,
          "globalAtB": 4.011096348800453,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.022605618875078122,
          "rightAtA": 0.022605618875078122,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.033908428312617186
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 3.999464307989265,
          "globalAtB": 3.9994643079892636,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.001396619535763264,
          "rightAtA": 0.0013966195357632638,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0020949293036448963
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 4.0055073638665935,
          "globalAtB": 4.005507363866593,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.012370949701063005,
          "rightAtA": 0.012370949701063005,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.018556424551594508
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 3.999982407278424,
          "globalAtB": 3.9999824072784236,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00004515352910134292,
          "rightAtA": 0.00004515352910134291,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00006773029365201438
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 4.001106408564623,
          "globalAtB": 4.001106408564624,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.0027512511424205616,
          "rightAtA": 0.0027512511424205616,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.004126876713630843
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 3.9999997561745446,
          "globalAtB": 3.9999997561745437,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 6.254827852192566e-7,
          "rightAtA": 6.254827852192566e-7,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 9.38224177828885e-7
        }
      ]
    },
    {
      "name": "random4",
      "L": [
        1.388845586962998,
        1.18949396237731,
        1.0265804698690773,
        1.0454632040113212,
        1.4285113224759698,
        0.9978986918926239,
        1.1089769480749965
      ],
      "phase": [
        0.34046155695042757,
        2.6407459733494956,
        4.6805369996332695,
        5.295009521874541,
        1.849863945961386,
        2.1930884592343203,
        3.0688034792742283
      ],
      "A": 3.604920019209385,
      "B": 3.471873218379915,
      "d": 0.13304680082947007,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.147185488414646,
          "globalAtB": 4.147185488414644,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.26567748463640006,
          "rightAtA": 0.26567748463640006,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.3985162269546001
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 4.7122737674638655,
          "globalAtB": 4.7122737674638655,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.49121684432054236,
          "rightAtA": 0.4912168443205423,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.7368252664808135
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 3.978108730539198,
          "globalAtB": 3.9781087305391956,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.061802372195924986,
          "rightAtA": 0.06180237219592498,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.09270355829388748
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 4.006569703773429,
          "globalAtB": 4.006569703773427,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.009738320560015992,
          "rightAtA": 0.00973832056001599,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.014607480840023987
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 3.994491014197871,
          "globalAtB": 3.9944910141978713,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.009341630480423243,
          "rightAtA": 0.009341630480423243,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.014012445720634864
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 4.000050636481134,
          "globalAtB": 4.0000506364811335,
          "leftAtA": 0.6666666666666667,
          "leftAtB": 0.00008015751967418648,
          "rightAtA": 0.00008015751967418647,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0001202362795112797
        }
      ]
    },
    {
      "name": "random5",
      "L": [
        1.294876660220325,
        1.161707614734769,
        1.1562707694247365,
        0.9913310877978803,
        1.1677711447700858,
        1.2536028053611519,
        1.3984481493011116
      ],
      "phase": [
        0.7427495604890926,
        3.172094119572567,
        0.6570491305621926,
        6.103184251835981,
        5.201171169793375,
        5.553602528739816,
        0.4819627236362781
      ],
      "A": 3.61285504437983,
      "B": 3.412705037929118,
      "d": 0.20015000645071224,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 3.9271131161453954,
          "globalAtB": 3.9271131161453954,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.01265092462611906,
          "rightAtA": 0.01265092462611906,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.01897638693917859
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 5.890776314799152,
          "globalAtB": 5.890776314799152,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.3236700735366975,
          "rightAtA": 0.3236700735366975,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.4855051103050463
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 4.072323602883116,
          "globalAtB": 4.072323602883114,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.012534276340847049,
          "rightAtA": 0.012534276340847049,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.018801414511270573
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 3.995375023450707,
          "globalAtB": 3.995375023450706,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.0008021744936180287,
          "rightAtA": 0.0008021744936180287,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0012032617404270432
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 4.062045345555007,
          "globalAtB": 4.062045345555006,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.010754074920578421,
          "rightAtA": 0.010754074920578421,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.016131112380867632
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 3.9997660204781798,
          "globalAtB": 3.9997660204781784,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.000040580498853965787,
          "rightAtA": 0.000040580498853965787,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00006087074828094868
        }
      ]
    },
    {
      "name": "random6",
      "L": [
        1.2310932928696277,
        0.952168194949627,
        1.5535529060289264,
        1.4397621769458055,
        1.1264350952580573,
        1.165788795799017,
        1.5841817369684579
      ],
      "phase": [
        5.455232703058872,
        1.2569762504033564,
        0.5850971988925732,
        4.109262028606254,
        1.0882493370844484,
        2.519750663969196,
        6.18502709113589
      ],
      "A": 3.736814393848181,
      "B": 3.73198606800288,
      "d": 0.00482832584530124,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 7.820393996335381,
          "globalAtB": 7.820393996335379,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6660037468481624,
          "rightAtA": 0.6660037468481627,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.9990056202722438
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 7.822758673040081,
          "globalAtB": 7.82275867304008,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6664067168601845,
          "rightAtA": 0.6664067168601846,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.9996100752902768
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 7.762330875412312,
          "globalAtB": 7.762330875412309,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6561073253078569,
          "rightAtA": 0.656107325307857,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.9841609879617854
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 7.799935963133161,
          "globalAtB": 7.79993596313316,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6625172143580145,
          "rightAtA": 0.6625172143580146,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.9937758215370218
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 6.90429755253711,
          "globalAtB": 6.904297552537109,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.5094147012399741,
          "rightAtA": 0.5094147012399741,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.7641220518599613
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 7.449434872345993,
          "globalAtB": 7.449434872345993,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.6027155829508848,
          "rightAtA": 0.6027155829508849,
          "rightAtB": 0.6666666666666667,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.9040733744263272
        }
      ]
    },
    {
      "name": "random7",
      "L": [
        1.1347889905795456,
        0.8333987962454558,
        1.3201748454943298,
        1.0235508278012277,
        1.3305002165958286,
        1.4618835497647524,
        1.1045265527442099
      ],
      "phase": [
        1.9561200016668936,
        2.670999871168633,
        3.319567355270492,
        2.061118326720014,
        1.9255044090560018,
        5.167735760160072,
        1.6506483437862085
      ],
      "A": 3.2883626323193313,
      "B": 3.815934594161809,
      "d": 0.5275719618424777,
      "rows": [
        {
          "K": 16,
          "window": "rect",
          "globalAtA": 4.156517610399758,
          "globalAtB": 4.156517610399758,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.06575027096616345,
          "rightAtA": 0.06575027096616345,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.09862540644924518
        },
        {
          "K": 16,
          "window": "hann",
          "globalAtA": 3.9779116407180597,
          "globalAtB": 3.9779116407180584,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.010571731468085998,
          "rightAtA": 0.010571731468085996,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.015857597202128995
        },
        {
          "K": 64,
          "window": "rect",
          "globalAtA": 4.0307494417162095,
          "globalAtB": 4.0307494417162095,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.014066031346440121,
          "rightAtA": 0.014066031346440121,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.021099047019660182
        },
        {
          "K": 64,
          "window": "hann",
          "globalAtA": 3.9997382742305447,
          "globalAtB": 3.9997382742305456,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00012283555687913939,
          "rightAtA": 0.00012283555687913939,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.0001842533353187091
        },
        {
          "K": 256,
          "window": "rect",
          "globalAtA": 4.0003162841168525,
          "globalAtB": 4.000316284116852,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 0.00014836712633729788,
          "rightAtA": 0.00014836712633729788,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 0.00022255068950594685
        },
        {
          "K": 256,
          "window": "hann",
          "globalAtA": 3.9999998288212297,
          "globalAtB": 3.999999828821228,
          "leftAtA": 0.6666666666666666,
          "leftAtB": 8.032100530640572e-8,
          "rightAtA": 8.032100530640572e-8,
          "rightAtB": 0.6666666666666666,
          "bridgeAtA": 0,
          "bridgeAtB": 0,
          "kernelLeak": 1.204815079596086e-7
        }
      ]
    }
  ]
}
```
Reproduce with Node:
```js
function experiment(){
 const edges=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,3]],b=edges.flatMap(([a,c],e)=>[[a,c,e],[c,a,e]]),N=b.length,deg=Array(6).fill(0);
 for(const [a,c] of edges){deg[a]++;deg[c]++}
 const next=b.map(([a,c])=>b.map(([u,v],j)=>[j,u!==c?0:deg[c]===2?(v===a?0:3):(v===a?-1:2)]).filter(x=>x[1]));
 let seed=20261202;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function measures(m){const maps=Array.from({length:N},()=>new Map());
  for(let s=0;s<N;s++){let cnt=Array(edges.length).fill(0);function walk(i,n,w){if(n===m){if(i===s){let key=cnt.join(',');maps[s].set(key,(maps[s].get(key)||0)+w)}return}
   cnt[b[i][2]]++;for(const [j,a] of next[i])walk(j,n+1,w*a);cnt[b[i][2]]--;}walk(s,0,1)}
  return maps.map(x=>Array.from(x,([key,w])=>({c:key.split(',').map(Number),w:w/3**m})).filter(x=>x.w!==0));
 }
 const ms=[2,3,4,6,8],M=Object.fromEntries(ms.map(m=>[m,measures(m)]));
 const phi=(1+Math.sqrt(5))/2;
 const cases=[{name:'equal-perimeter',L:[1,1.1,1.25,.9,1.2,1.25,.9]},
 {name:'golden-lengths',L:[1,1.1,1.25,phi,1/phi,1.2,.9]},
 {name:'same-perimeter-nongolden',L:[1,1.1,1.25,.9,1.2,phi+1/phi-.9,.9]},
 {name:'equal-perimeter-pi',L:[1,1.1,1.25,.9,1.2,1.25,.9],phase:[0,0,0,Math.PI,0,0,0]}];
 for(let i=0;i<8;i++)cases.push({name:'random'+i,L:Array.from({length:7},()=>.8+.8*rng()),phase:Array.from({length:7},()=>2*Math.PI*rng())});
 const phase=c=>c.phase||Array(7).fill(0);
 const dot=(a,c)=>a.reduce((s,x,i)=>s+x*c[i],0);
 function diag(c,m,k){return M[m].map(rows=>{let r=0,i=0;for(const {c:n,w} of rows){let t=k*dot(n,c.L)+dot(n,phase(c));r+=w*Math.cos(t);i+=w*Math.sin(t)}return [r,i]})}
 function mat(c,k){const R=Array.from({length:N},()=>Array(N).fill(0)),I=R.map(r=>r.slice());
 for(let s=0;s<N;s++){let e=b[s][2],a=k*c.L[e]+phase(c)[e];for(const [j,w] of next[s]){R[j][s]=w/3*Math.cos(a);I[j][s]=w/3*Math.sin(a)}}return [R,I]}
 function check(c,k){const [R,I]=mat(c,k);let un=0,err=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++){let a=0,d=0;for(let l=0;l<N;l++){a+=R[l][i]*R[l][j]+I[l][i]*I[l][j];d+=R[l][i]*I[l][j]-I[l][i]*R[l][j]}un=Math.max(un,Math.hypot(a-(i===j),d))}
 let X=R.map((r,i)=>r.map((_,j)=>+(i===j))),Y=I.map(r=>r.map(()=>0));
 for(let m=1;m<=8;m++){let A=R.map(r=>r.map(()=>0)),B=I.map(r=>r.map(()=>0));for(let i=0;i<N;i++)for(let l=0;l<N;l++)if(R[i][l]||I[i][l])for(let j=0;j<N;j++){A[i][j]+=R[i][l]*X[l][j]-I[i][l]*Y[l][j];B[i][j]+=R[i][l]*Y[l][j]+I[i][l]*X[l][j]}X=A;Y=B;if(ms.includes(m)){let z=diag(c,m,k);for(let i=0;i<N;i++)err=Math.max(err,Math.hypot(X[i][i]-z[i][0],Y[i][i]-z[i][1]))}}return [un,err]}
 const sinc=x=>Math.abs(x)<1e-12?1:Math.sin(x)/x;
 const kernel=(x,h)=>h?sinc(x)+.5*(sinc(x+Math.PI)+sinc(x-Math.PI)):sinc(x);
 function transform(c,m,ports,t,K,h){let R=0,I=0;for(const s of ports)for(const {c:n,w} of M[m][s]){let a=dot(n,phase(c)),v=w*kernel(K*(dot(n,c.L)-t),h);R+=v*Math.cos(a);I+=v*Math.sin(a)}return [R,I]}
 const all=Array.from({length:N},(_,i)=>i),left=[0],right=[6],bridge=[12];
 const out=[];let maxUnit=0,maxMatrix=0,maxWindow=0,maxDerivative=0;
 for(const c of cases){const A=c.L.slice(0,3).reduce((a,b)=>a+b),B=c.L.slice(3,6).reduce((a,b)=>a+b),d=Math.abs(B-A);
  for(const k of [0,.3,1.7,10,37,91]){const [u,e]=check(c,k);maxUnit=Math.max(maxUnit,u);maxMatrix=Math.max(maxMatrix,e)}
  // Verify derivative of trace: (1/m i)d tr U^m/dk = tr(L U^m)
  for(const m of ms){const k=2.1,h=1e-5,plus=diag(c,m,k+h),minus=diag(c,m,k-h),z=diag(c,m,k);let r=0,i=0,p=0,q=0;
   for(let j=0;j<N;j++){r+=(plus[j][1]-minus[j][1])/(2*h*m);i-=(plus[j][0]-minus[j][0])/(2*h*m);p+=c.L[b[j][2]]*z[j][0];q+=c.L[b[j][2]]*z[j][1]}
   maxDerivative=Math.max(maxDerivative,Math.hypot(r-p,i-q))}
  const rows=[];for(const K of [16,64,256])for(const h of [false,true]){
   const mag=(p,t)=>Math.hypot(...transform(c,3,p,t,K,h));
   rows.push({K,window:h?'hann':'rect',globalAtA:mag(all,A),globalAtB:mag(all,B),leftAtA:mag(left,A),leftAtB:mag(left,B),rightAtA:mag(right,A),rightAtB:mag(right,B),bridgeAtA:mag(bridge,A),bridgeAtB:mag(bridge,B),kernelLeak:Math.abs(kernel(K*d,h))});
   // Independent midpoint integration of actual frequency trace at B
   let R=0,I=0,W=0;const nn=8192;for(let j=0;j<nn;j++){let k=K*(2*(j+.5)/nn-1),wt=h?1+Math.cos(Math.PI*k/K):1;W+=wt;let z=diag(c,3,k),a=0,b=0;for(const v of z){a+=v[0];b+=v[1]}R+=wt*(a*Math.cos(k*B)+b*Math.sin(k*B));I+=wt*(b*Math.cos(k*B)-a*Math.sin(k*B))}
   let z=transform(c,3,all,B,K,h);maxWindow=Math.max(maxWindow,Math.hypot(R/W-z[0],I/W-z[1]));
  }
  out.push({name:c.name,L:c.L,phase:phase(c),A,B,d,rows})
 }
 if(maxUnit>1e-12||maxMatrix>1e-11||maxWindow>1e-4||maxDerivative>1e-6)throw Error(JSON.stringify({maxUnit,maxMatrix,maxWindow,maxDerivative}));
 const a=out[0].rows[0],p=out[3].rows[0];if(Math.abs(a.globalAtA-8)>1e-10||p.globalAtA>1e-10||Math.abs(p.leftAtA-2/3)>1e-10||Math.abs(p.rightAtA-2/3)>1e-10)throw Error('equal-perimeter control');
 return {N,ms,seed:20261202,maxUnit,maxMatrix,maxWindow,maxDerivative,numberOfConfigurations:cases.length,out};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Manager handoff / resume
CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped port/trace and finite-window identities; P1 OPEN. Global trace peak does not guarantee a locally detectable mode; local leakage is resolution-dependent and exactly predictable; no special golden behavior in the perimeter-matched m=3 control. Not a new fundamental physical law; no user notification. Next: derive actual untagged local response with independently calibrated weak reciprocal port coupling, compare residues to length-weighted global trace without fitting; coordinate with PS cusp scattering to avoid duplicating it. Independent audit requested of phase control, physical port normalization and derivative identity.