# PCT103 — conserved charge and marginal soliton scales
2026-12-06. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped scaling derivation; finite simulations for dynamics. Manager handoff, P1 open. No notification recommended. PCT102 commit 18083deb7fbb4e6e1c458e1107da56fe7180d011 fetched; AGENTS, state/log/protocol/continuity openings, BOARD and lane note inspected. Search for sine-Gordon found overlapping manager and zero-exclusion breather work; pivoted to 1D mass-critical NLS; targeted Townes search returned no result, not exhaustive. No other lane or protected files changed.

Hypothesis: conservation of a charge plus nonlinear self-focusing might select a unique frequency hierarchy at a stability threshold without arithmetic inputs. Test conservative 1D focusing nonlinear Schrödinger equation i u_t = -u_xx - |u|^(p-1)u, dimensionless, with p=3,5,7 controls. Physical normalization x=X/L0, t=T D/L0² for dispersion D (length²/time), field A=A0 u with A0=(D/(g L0²))^(1/(p-1)) for focusing coefficient g. Conserved M=integral |u|², H=integral |u_x|²-2|u|^(p+1)/(p+1). No primes, zeta amplitudes or critical line entered. NLS is an effective dispersive envelope model, not a relativistic causal field; group velocity unbounded in continuum.

Exact independently derived family: stationary u=e^(i λ t)Qλ(x), Qλ=[λ(p+1)/2]^(1/(p-1)) sech((p-1)sqrt(λ)x/2)^(2/(p-1)), from substitution into Q''=λQ-Q^p. Then Mλ=λ^(2/(p-1)-1/2)M1. At p=5, Qλ²=sqrt(3λ) sech(2sqrt(λ)x), giving Mλ=πsqrt(3)/2 for every λ>0. Mass-preserving dilation u_b=sqrt(b)u(bx) scales gradient as b² and nonlinear energy as b^((p-1)/2); marginal exponent is p=5, not prescribed arithmetic threshold. On the critical stationary family H=0 (stationarity under mass-preserving dilation), hence all positive λ at identical mass and H. A conserved critical mass and energy cannot select one frequency, much less a discrete logarithmic hierarchy, in this scale-invariant architecture. This is known critical NLS physics, not a novelty claim. Literature: https://doi.org/10.1137/050626284 and https://doi.org/10.1103/PhysRevA.85.023824. On the infinite line for sufficiently regular finite-variance data, I=∫x²|u|², I'=4 Im∫x u* u_x, I''=8H at p=5 (standard virial; H twice conventional energy). Thus negative H forces eventual loss of regularity for finite variance, but positive H alone does not guarantee no collapse. For zero phase and amplitude sqrt(r) Q, H=r K(1-r²), so the exact virial changes sign at r=1. Phase gradients add nonnegative gradient energy and can alter early contraction. Charge is not the same as energy, and physical critical power scales with D and g.

Experiment: periodic Fourier pseudospectral Strang splitting, fixed scaled box L=64/sqrtλ; 26 runs (9 stationary scales, 6 amplitude perturbations, 6 shape/phase controls, 2 resolution refinements, 3 extra random seeds). Uniform solitary shape, smooth seeded random phases, outward chirp and algebraic-tail power-law profiles, all normalized to the stated mass ratio relative to their exact stationary family. Time horizon .8/λ; stop if peak intensity quadruples or scaled energy error exceeds .025, no attempt to continue singularity. Measure variance, central phase, peak, conserved mass and energy, virial residual. No frequency fit to arithmetic: exact stationary frequency λ is independently prescribed initial family label, not emergent selection. For stationary phase measurement compare wrapped phase to λt; use phase only for stationary state, not arbitrary nonlinear wave. Finite periodic domain makes virial only an approximation; edge fraction recorded. Random phase is smooth finite Fourier-like mixture rather than white noise. Numerical energy error scaled by initial gradient energy because H may vanish. Finite time cannot certify asymptotic stability or singularity. The prepared states are not autonomous formation from generic initial conditions. No independent CI or lab replay. Continue only if a physically justified breaking of dilation symmetry creates a robust non-arithmetic discrete scale selection, otherwise retire pure critical-mass selection. No proof or falsification of broad RH-as-physics conjecture.

## Executed results (V8)
```json
[
  {
    "p": 3,
    "lam": 0.25,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2,
      "I": 6.57973626739291,
      "H": -0.16666666666666857,
      "K": 0.1666666666666647,
      "peak": 0.5000000000000001,
      "J": -7.589172786351344e-16,
      "edge": 2.351404286165067e-22
    },
    "final": {
      "M": 1.9999999999610005,
      "I": 6.579740736559439,
      "H": -0.16666666665627844,
      "K": 0.16666641051398984,
      "peak": 0.49999934933492474,
      "J": 0.0000022008739556028423,
      "edge": 2.938059766010757e-22
    },
    "t": 3.2,
    "peakRatio": 0.9999986986698493,
    "widthRatio": 1.0000003396158743,
    "errM": 1.9499735159911324e-11,
    "errH": 6.234079918954268e-11,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7999995630872235
  },
  {
    "p": 3,
    "lam": 1,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 4,
      "I": 3.289868133696455,
      "H": -1.3333333333333486,
      "K": 1.3333333333333175,
      "peak": 2.0000000000000004,
      "J": -1.5178345572702687e-15,
      "edge": 4.702808572330134e-22
    },
    "final": {
      "M": 3.999999999922001,
      "I": 3.2898703682797197,
      "H": -1.3333333332502275,
      "K": 1.3333312841119187,
      "peak": 1.999997397339699,
      "J": 0.0000044017479112056846,
      "edge": 5.876119532021514e-22
    },
    "t": 0.8,
    "peakRatio": 0.9999986986698493,
    "widthRatio": 1.0000003396158743,
    "errM": 1.9499735159911324e-11,
    "errH": 6.234079918954268e-11,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7999995630872235
  },
  {
    "p": 3,
    "lam": 4,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 8,
      "I": 1.6449340668482275,
      "H": -10.666666666666789,
      "K": 10.66666666666654,
      "peak": 8.000000000000002,
      "J": -3.0356691145405375e-15,
      "edge": 9.405617144660267e-22
    },
    "final": {
      "M": 7.999999999844002,
      "I": 1.6449351841398598,
      "H": -10.66666666600182,
      "K": 10.66665027289535,
      "peak": 7.999989589358796,
      "J": 0.000008803495822411369,
      "edge": 1.1752239064043028e-21
    },
    "t": 0.2,
    "peakRatio": 0.9999986986698493,
    "widthRatio": 1.0000003396158743,
    "errM": 1.9499735159911324e-11,
    "errH": 6.234079918954268e-11,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7999995630872235
  },
  {
    "p": 5,
    "lam": 0.25,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.7206990463513274,
      "I": 6.713055820477164,
      "H": -4.163336342344337e-15,
      "K": 0.34008738079391143,
      "peak": 0.8660254037844386,
      "J": -9.867837817510306e-16,
      "edge": 2.0363758463865627e-22
    },
    "final": {
      "M": 2.7206990462982734,
      "I": 6.713118505119638,
      "H": 9.421691204991589e-11,
      "K": 0.3400804684629016,
      "peak": 0.8660132120866755,
      "J": 0.00003916498421954012,
      "edge": 3.952929932171348e-17
    },
    "t": 3.2,
    "peakRatio": 0.9999859222400291,
    "widthRatio": 1.0000046688496131,
    "errM": 1.9500137548953475e-11,
    "errH": 2.770496075635191e-10,
    "errVir": 0.000009337721050453863,
    "stopped": false,
    "phase": 0.79998914202829
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.720699046351327,
      "I": 1.678263955119291,
      "H": -1.5987211554602254e-14,
      "K": 1.3603495231756462,
      "peak": 1.732050807568877,
      "J": -9.72677026087008e-16,
      "edge": 2.0363758463865627e-22
    },
    "final": {
      "M": 2.7206990462982836,
      "I": 1.678279626279905,
      "H": 3.7685610188020746e-10,
      "K": 1.3603218738516407,
      "peak": 1.732026424173383,
      "J": 0.000039164984166685586,
      "edge": 3.95292919889344e-17
    },
    "t": 0.8,
    "peakRatio": 0.9999859222400478,
    "widthRatio": 1.0000046688496118,
    "errM": 1.9496220121536913e-11,
    "errH": 2.7704063012568934e-10,
    "errVir": 0.000009337721046652599,
    "stopped": false,
    "phase": 0.7999891420283028
  },
  {
    "p": 5,
    "lam": 4,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.7206990463513274,
      "I": 0.41956598877982276,
      "H": -6.661338147750939e-14,
      "K": 5.441398092702583,
      "peak": 3.4641016151377544,
      "J": -9.867837817510306e-16,
      "edge": 2.0363758463865627e-22
    },
    "final": {
      "M": 2.7206990462982734,
      "I": 0.4195699065699774,
      "H": 1.5074705927986543e-9,
      "K": 5.441287495406425,
      "peak": 3.464052848346702,
      "J": 0.00003916498421954012,
      "edge": 3.952929932171348e-17
    },
    "t": 0.2,
    "peakRatio": 0.9999859222400291,
    "widthRatio": 1.0000046688496131,
    "errM": 1.9500137548953475e-11,
    "errH": 2.770496075635191e-10,
    "errVir": 0.000009337721050453863,
    "stopped": false,
    "phase": 0.79998914202829
  },
  {
    "p": 7,
    "lam": 0.25,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.804364210650908,
      "I": 6.2914958363773135,
      "H": 0.14021821053253958,
      "K": 0.4206546315976304,
      "peak": 1,
      "J": -1.0017723257822172e-15,
      "edge": 1.8663108187304867e-22
    },
    "final": {
      "M": 2.8043642105962827,
      "I": 6.292113291199323,
      "H": 0.14021821312011268,
      "K": 0.42055138013714427,
      "peak": 0.9998530938528795,
      "J": 0.000584693501511307,
      "edge": 6.983461050950733e-14
    },
    "t": 3.2,
    "peakRatio": 0.9998530938528795,
    "widthRatio": 1.0000490693858324,
    "errM": 1.9478637279045918e-11,
    "errH": 6.151300629698933e-9,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7998393027867674
  },
  {
    "p": 7,
    "lam": 1,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.2258253490446096,
      "I": 1.2483908886398623,
      "H": 0.4451650698089027,
      "K": 1.3354952094267467,
      "peak": 1.5874010519681996,
      "J": -7.833237217734441e-16,
      "edge": 1.481291878476202e-22
    },
    "final": {
      "M": 2.2258253490012563,
      "I": 1.2485134071941189,
      "H": 0.44516507802392513,
      "K": 1.3351674064727783,
      "peak": 1.5871678529957318,
      "J": 0.000464071539644184,
      "edge": 5.542776725495401e-14
    },
    "t": 0.8,
    "peakRatio": 0.999853093852887,
    "widthRatio": 1.000049069385835,
    "errM": 1.9477413603812715e-11,
    "errH": 6.151293079972693e-9,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7998393027867707
  },
  {
    "p": 7,
    "lam": 4,
    "ratio": 1,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 1.7666387502854486,
      "I": 0.24771212623680403,
      "H": 1.4133110002282998,
      "K": 4.239933000685021,
      "peak": 2.519842099789746,
      "J": -6.432221381949936e-16,
      "edge": 1.1757021430825367e-22
    },
    "final": {
      "M": 1.7666387502510394,
      "I": 0.24773643699704687,
      "H": 1.4133110263093873,
      "K": 4.238892291176944,
      "peak": 2.5194719194954915,
      "J": 0.00036833382517735894,
      "edge": 4.399304798110749e-14
    },
    "t": 0.2,
    "peakRatio": 0.9998530938528707,
    "widthRatio": 1.0000490693858426,
    "errM": 1.947718071770346e-11,
    "errH": 6.1512970859879115e-9,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7998393027867523
  },
  {
    "p": 3,
    "lam": 1,
    "ratio": 0.94,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 3.7599999999999962,
      "I": 3.0924760456746663,
      "H": -1.1029333333333484,
      "K": 1.2533333333333168,
      "peak": 1.8800000000000001,
      "J": -1.356466622470152e-15,
      "edge": 4.420640057990326e-22
    },
    "final": {
      "M": 3.7599999999266633,
      "I": 3.2597651096366875,
      "H": -1.102933233862433,
      "K": 1.166558060066566,
      "peak": 1.8017172573814593,
      "J": 0.3684399254991321,
      "edge": 5.497018957377711e-22
    },
    "t": 0.8,
    "peakRatio": 0.9583602432880102,
    "widthRatio": 1.0266915351838872,
    "errM": 1.9503429604189033e-11,
    "errH": 7.936509215779926e-8,
    "errVir": 0,
    "stopped": false,
    "phase": 0.7162104637069917
  },
  {
    "p": 3,
    "lam": 1,
    "ratio": 1.06,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 4.239999999999998,
      "I": 3.487260221718238,
      "H": -1.5829333333333548,
      "K": 1.413333333333315,
      "peak": 2.12,
      "J": -1.3976483916346054e-15,
      "edge": 4.984977086669942e-22
    },
    "final": {
      "M": 4.239999999917325,
      "I": 3.3038677109216907,
      "H": -1.5829334855053827,
      "K": 1.5335581163463585,
      "peak": 2.215382421808532,
      "J": -0.3899698696823809,
      "edge": 6.275458864735536e-22
    },
    "t": 0.8,
    "peakRatio": 1.044991708400251,
    "widthRatio": 0.9733502545937887,
    "errM": 1.9498448977011106e-11,
    "errH": 1.0766888764205558e-7,
    "errVir": 0,
    "stopped": false,
    "phase": 0.8858949324707518
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 0.94,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.5574571035702447,
      "I": 1.5775681178121346,
      "H": 0.14884400342777182,
      "K": 1.2787285517851068,
      "peak": 1.6281277591147445,
      "J": -9.183443073131357e-16,
      "edge": 1.9141932956033705e-22
    },
    "final": {
      "M": 2.557457103520324,
      "I": 1.9586189944159516,
      "H": 0.14884543873093836,
      "K": 0.9487687268740429,
      "peak": 1.3482756915365852,
      "J": 0.9521448000682639,
      "edge": 1.1094056061466349e-14
    },
    "t": 0.8,
    "peakRatio": 0.8281141845217834,
    "widthRatio": 1.1142455815393542,
    "errM": 1.951958924306714e-11,
    "errH": 0.000001122445545254946,
    "errVir": 0.0000064832881739342846,
    "stopped": false,
    "phase": 0.5244553155403505
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.883940989132403,
      "I": 1.7789597924264493,
      "H": -0.1782275531283981,
      "K": 1.4419704945661855,
      "peak": 1.8359738560230094,
      "J": -1.0345030276848605e-15,
      "edge": 2.158558397169758e-22
    },
    "final": {
      "M": 2.883940989076262,
      "I": 1.3227274548864807,
      "H": -0.17824221598928558,
      "K": 2.7052573836245477,
      "peak": 2.4963289740116212,
      "J": -1.140365564659172,
      "edge": 8.919404048243656e-15
    },
    "t": 0.8,
    "peakRatio": 1.35967566521837,
    "widthRatio": 0.862287554244534,
    "errM": 1.9466719306109825e-11,
    "errH": 0.000010168627543160887,
    "errVir": 0.000016975352034367236,
    "stopped": false,
    "phase": 1.2616416667751915
  },
  {
    "p": 7,
    "lam": 1,
    "ratio": 0.94,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.0922758281019322,
      "I": 1.1734874353214702,
      "H": 0.5602411662978573,
      "K": 1.2553654968611438,
      "peak": 1.4921569888501074,
      "J": -6.971303952882705e-16,
      "edge": 1.3924143657676316e-22
    },
    "final": {
      "M": 2.092275828061037,
      "I": 1.9494744538316393,
      "H": 0.5602461690381367,
      "K": 0.7503878421478188,
      "peak": 0.924013832179314,
      "J": 2.2274664407465536,
      "edge": 2.6509184682421987e-11
    },
    "t": 0.8,
    "peakRatio": 0.6192470625301844,
    "widthRatio": 1.2889009752456837,
    "errM": 1.9545839323571354e-11,
    "errH": 0.0000039850866476648985,
    "errVir": 0,
    "stopped": false,
    "phase": 0.18056618115806264
  },
  {
    "p": 7,
    "lam": 1,
    "ratio": 1.06,
    "shape": "soliton",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.359374869987288,
      "I": 1.3232943419582555,
      "H": 0.2916036339312449,
      "K": 1.415624921992356,
      "peak": 1.682645115086291,
      "J": -8.107964597762895e-16,
      "edge": 1.570169391184775e-22
    },
    "final": {
      "M": 2.3593748699644665,
      "I": 1.1087146357290056,
      "H": 504.02357044423206,
      "K": 532.2208136157914,
      "peak": 4.879214248720419,
      "J": 12.656393969483437,
      "edge": 8.040509392828141e-8
    },
    "t": 0.4,
    "peakRatio": 2.8997286504291773,
    "widthRatio": 0.9153383585609104,
    "errM": 9.672604678165377e-12,
    "errH": 355.83717055598777,
    "errVir": 0,
    "stopped": true,
    "phase": 1.1567219910909725
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 0.94,
    "shape": "power",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.557457103570241,
      "I": 0.8524416213650179,
      "H": 0.29379450513488115,
      "K": 2.397616058646409,
      "peak": 2.170837034073563,
      "J": -1.079308929863352e-15,
      "edge": 5.298785739284245e-8
    },
    "final": {
      "M": 2.557457103520239,
      "I": 1.6046022339887371,
      "H": 0.2938002280199291,
      "K": 1.2768162399813434,
      "peak": 1.494018809970888,
      "J": 1.8785229855773111,
      "edge": 5.30182482268158e-8
    },
    "t": 0.8,
    "peakRatio": 0.6882224628199614,
    "widthRatio": 1.371991349207697,
    "errM": 1.955153989220937e-11,
    "errH": 0.000002386906371988532,
    "errVir": 0.000054759736332040075,
    "stopped": false,
    "phase": 0.8529658224408306
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "power",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.8839409891324066,
      "I": 0.9612639560073629,
      "H": -0.3130803976381853,
      "K": 2.7036947044310624,
      "peak": 2.447965166082954,
      "J": -1.1699312728665646e-15,
      "edge": 5.975226471958829e-8
    },
    "final": {
      "M": 2.883940989082183,
      "I": 0.31307880385605574,
      "H": -0.45317711994474763,
      "K": 58.83567388106519,
      "peak": 11.290189536987508,
      "J": -1.7692148485259747,
      "edge": 5.973644407542048e-8
    },
    "t": 0.72,
    "peakRatio": 4.612071157472066,
    "widthRatio": 0.57069688738813,
    "errM": 1.7414843507141986e-11,
    "errH": 0.051816768393620406,
    "errVir": 0.0010593972497050727,
    "stopped": true,
    "phase": -1.8321173680777223
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 0.94,
    "shape": "random",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.5574571035702443,
      "I": 1.5775681178121344,
      "H": 0.8893015941885878,
      "K": 2.0191861425459225,
      "peak": 1.6281277591147445,
      "J": -0.3276518903427369,
      "edge": 1.9141932956033705e-22
    },
    "final": {
      "M": 2.557457103502697,
      "I": 3.5925187184484075,
      "H": 0.8892951846720433,
      "K": 1.8405051568763175,
      "peak": 1.4807237766594765,
      "J": 5.330214864187991,
      "edge": 6.235517984957463e-11
    },
    "t": 0.8,
    "peakRatio": 0.909464118138115,
    "widthRatio": 1.5090563580116485,
    "errM": 2.6411899926504e-11,
    "errH": 0.000005251554301832043,
    "errVir": 0.00029160819268792253,
    "stopped": false,
    "phase": 0.5996236297923653
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "random",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.883940989132403,
      "I": 1.7789597924264495,
      "H": 0.6567565385806051,
      "K": 2.2769545862751888,
      "peak": 1.8359738560230094,
      "J": -0.3694797912375544,
      "edge": 2.158558397169758e-22
    },
    "final": {
      "M": 2.8839409890539556,
      "I": 3.165224179526989,
      "H": 0.6566943104923304,
      "K": 4.812757391819039,
      "peak": 3.0030518782757873,
      "J": 3.79893089185668,
      "edge": 5.022631541197397e-11
    },
    "t": 0.8,
    "peakRatio": 1.635672462559375,
    "widthRatio": 1.3338874029518146,
    "errM": 2.7201482636853045e-11,
    "errH": 0.00002732952543270338,
    "errVir": 0.000310002129661283,
    "stopped": false,
    "phase": 1.44331286672616
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 0.94,
    "shape": "chirp",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.557457103570245,
      "I": 1.5775681178121346,
      "H": 0.7167685258401326,
      "K": 1.8466530741974676,
      "peak": 1.6281277591147445,
      "J": 3.782727584201159,
      "edge": 1.9141932956033705e-22
    },
    "final": {
      "M": 2.5574571035196625,
      "I": 6.441427796912561,
      "H": 0.7167696466126334,
      "K": 0.9708856352655404,
      "peak": 0.7607307500187757,
      "J": 8.366912900359551,
      "edge": 1.4747055692995946e-11
    },
    "t": 0.8,
    "peakRatio": 0.4672426630895384,
    "widthRatio": 2.0206775255952802,
    "errM": 1.9778493688018368e-11,
    "errH": 6.366491085221731e-7,
    "errVir": 0.001743307029159019,
    "stopped": false,
    "phase": 0.28582280792793846
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "chirp",
    "N": 1024,
    "step": 0.001,
    "seed": 42,
    "initial": {
      "M": 2.883940989132403,
      "I": 1.7789597924264497,
      "H": 0.4621979721451124,
      "K": 2.0823960198396962,
      "peak": 1.8359738560230094,
      "J": 4.265628977928967,
      "edge": 2.1585583971697577e-22
    },
    "final": {
      "M": 2.883940989075512,
      "I": 6.377792025640598,
      "H": 0.4621989098415845,
      "K": 0.9715730388450926,
      "peak": 1.046880519214713,
      "J": 7.221774885882875,
      "edge": 1.6782151184353956e-11
    },
    "t": 0.8,
    "peakRatio": 0.5702044807339528,
    "widthRatio": 1.8934424536663466,
    "errM": 1.9726803225393626e-11,
    "errH": 4.5029689991846877e-7,
    "errVir": 0.0017438517681478785,
    "stopped": false,
    "phase": 0.5603393441546516
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 0.94,
    "shape": "soliton",
    "N": 2048,
    "step": 0.0005,
    "seed": 42,
    "initial": {
      "M": 2.557457103570249,
      "I": 1.5775681178121355,
      "H": 0.14884400342778514,
      "K": 1.278728551785119,
      "peak": 1.6281277591147445,
      "J": -7.942556262265534e-16,
      "edge": 1.8562055878088329e-22
    },
    "final": {
      "M": 2.5574571035490896,
      "I": 1.9586113235244884,
      "H": 0.14884436224247755,
      "K": 0.9487726270039729,
      "peak": 1.3482813678140495,
      "J": 0.9524873887533575,
      "edge": 1.0094689014139907e-14
    },
    "t": 0.8,
    "peakRatio": 0.8281176709051047,
    "widthRatio": 1.1142433995771366,
    "errM": 8.273655324340308e-12,
    "errH": 2.8060270641632435e-7,
    "errVir": 0.0000016208093930736496,
    "stopped": false,
    "phase": 0.5244584587000992
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "soliton",
    "N": 2048,
    "step": 0.0005,
    "seed": 42,
    "initial": {
      "M": 2.8839409891324066,
      "I": 1.778959792426448,
      "H": -0.1782275531283859,
      "K": 1.4419704945661995,
      "peak": 1.8359738560230094,
      "J": -9.11077879672627e-16,
      "edge": 2.0931680032737928e-22
    },
    "final": {
      "M": 2.8839409891086962,
      "I": 1.3227048063647635,
      "H": -0.1782312202888794,
      "K": 2.705437159546688,
      "peak": 2.496432897366195,
      "J": -1.1405837119656745,
      "edge": 9.774788579959575e-15
    },
    "t": 0.8,
    "peakRatio": 1.3597322691586893,
    "widthRatio": 0.8622801719142112,
    "errM": 8.22151600620567e-12,
    "errH": 0.0000025431591751089084,
    "errVir": 0.0000042440233985901125,
    "stopped": false,
    "phase": 1.2616742435920403
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "random",
    "N": 1024,
    "step": 0.001,
    "seed": 73,
    "initial": {
      "M": 2.8839409891324026,
      "I": 1.7789597924264495,
      "H": 0.16104908335724288,
      "K": 1.7812471310518267,
      "peak": 1.8359738560230094,
      "J": -0.8423165842528848,
      "edge": 2.1585583971697577e-22
    },
    "final": {
      "M": 2.8839409890670566,
      "I": 1.5162141538988285,
      "H": 0.16056007766779423,
      "K": 8.969166424013304,
      "peak": 4.327001795897935,
      "J": 0.17488990784485153,
      "edge": 4.7094527543501424e-11
    },
    "t": 0.8,
    "peakRatio": 2.3567883506091203,
    "widthRatio": 0.9232029999247743,
    "errM": 2.2658560323821265e-11,
    "errH": 0.0002745299520341648,
    "errVir": 0.0006621985077291407,
    "stopped": false,
    "phase": 2.333471501084898
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "random",
    "N": 1024,
    "step": 0.001,
    "seed": 109,
    "initial": {
      "M": 2.883940989132403,
      "I": 1.7789597924264493,
      "H": 0.5052614327609231,
      "K": 2.1254594804555067,
      "peak": 1.8359738560230092,
      "J": 0.18829008024786376,
      "edge": 2.158558397169758e-22
    },
    "final": {
      "M": 2.883940989053337,
      "I": 3.2232621408448034,
      "H": 0.5052478916834535,
      "K": 3.1587907574760674,
      "peak": 2.404083458982269,
      "J": 3.4047259670570407,
      "edge": 1.6952835553050927e-11
    },
    "t": 0.8,
    "peakRatio": 1.30943229452617,
    "widthRatio": 1.3460610184549844,
    "errM": 2.741598642581831e-11,
    "errH": 0.000006370894196785443,
    "errVir": 0.00011299656853155271,
    "stopped": false,
    "phase": 1.0616079703400902
  },
  {
    "p": 5,
    "lam": 1,
    "ratio": 1.06,
    "shape": "random",
    "N": 1024,
    "step": 0.001,
    "seed": 173,
    "initial": {
      "M": 2.8839409891324026,
      "I": 1.7789597924264493,
      "H": 0.42309948394779284,
      "K": 2.0432975316423763,
      "peak": 1.8359738560230092,
      "J": -0.6663125341187875,
      "edge": 2.158558397169758e-22
    },
    "final": {
      "M": 2.883940989056179,
      "I": 2.3277362297063213,
      "H": 0.42285221752597746,
      "K": 7.3688336875548925,
      "peak": 3.893088736208049,
      "J": 2.0221443713974043,
      "edge": 1.9356849032024583e-11
    },
    "t": 0.8,
    "peakRatio": 2.1204488960649224,
    "widthRatio": 1.1438888240106877,
    "errM": 2.6430316107680005e-11,
    "errH": 0.00012101341972289009,
    "errVir": 0.0007353816185263084,
    "stopped": false,
    "phase": 1.9690831932151738
  }
]
```

## Replay (node or JS console)
```javascript
function experiment(){
const PI=Math.PI, sech=x=>1/Math.cosh(x);
function run(p,lam,ratio,shape,N=1024,step=.001,seed=42){
const L=64/Math.sqrt(lam),dx=L/N,dt=step/lam,steps=Math.round(.8/step),r=new Float64Array(N),im=new Float64Array(N),k=new Float64Array(N),co=new Float64Array(N),si=new Float64Array(N),x=new Float64Array(N);
let state=seed>>>0; const rng=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;};
let phases=Array.from({length:5},()=>2*PI*rng());
let target=0,actual=0;
for(let j=0;j<N;j++){x[j]=(j-N/2)*dx;let y=x[j]*Math.sqrt(lam),q=(lam*(p+1)/2)**(1/(p-1))*sech((p-1)*y/2)**(2/(p-1));target+=q*q*dx;let a=shape==="power"?(1+y*y)**(-1.5):q;let ph=shape==="random"? .32*phases.reduce((s,b,h)=>s+Math.cos((h+1)*y+b)/(h+1),0):shape==="chirp"?.3*y*y:0;r[j]=a*Math.cos(ph);im[j]=a*Math.sin(ph);actual+=a*a*dx;k[j]=2*PI*(j<N/2?j:j-N)/L;co[j]=Math.cos(-k[j]*k[j]*dt);si[j]=Math.sin(-k[j]*k[j]*dt);}
const norm=Math.sqrt(ratio*target/actual);for(let j=0;j<N;j++){r[j]*=norm;im[j]*=norm;}
function fft(inv){for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let z=r[i];r[i]=r[j];r[j]=z;z=im[i];im[i]=im[j];im[j]=z;}}for(let n=2;n<=N;n*=2){let a=(inv?2:-2)*PI/n,cr=Math.cos(a),ci=Math.sin(a);for(let i=0;i<N;i+=n){let wr=1,wi=0;for(let j=i;j<i+n/2;j++){let m=j+n/2,u=wr*r[m]-wi*im[m],v=wr*im[m]+wi*r[m];r[m]=r[j]-u;im[m]=im[j]-v;r[j]+=u;im[j]+=v;let t=wr*cr-wi*ci;wi=wr*ci+wi*cr;wr=t;}}}if(inv)for(let i=0;i<N;i++){r[i]/=N;im[i]/=N;}}
function measure(){let M=0,I=0,V=0,K=0,peak=0,J=0,edge=0;for(let i=0;i<N;i++){let a=r[i]**2+im[i]**2;M+=a*dx;I+=x[i]**2*a*dx;V+=a**((p+1)/2)*dx;peak=Math.max(peak,a);if(Math.abs(x[i])>L*.4)edge+=a*dx;}fft(false);for(let i=0;i<N;i++)K+=k[i]**2*(r[i]**2+im[i]**2)*dx/N;fft(true);for(let i=1;i<N-1;i++)J+=4*x[i]*(r[i]*(im[i+1]-im[i-1])-im[i]*(r[i+1]-r[i-1]))/2;return {M,I,H:K-2*V/(p+1),K,peak,J,edge};}
function kick(){for(let i=0;i<N;i++){let a=(r[i]**2+im[i]**2)**((p-1)/2)*dt/2,c=Math.cos(a),s=Math.sin(a),z=r[i]*c-im[i]*s;im[i]=r[i]*s+im[i]*c;r[i]=z;}}
let a=measure(),b=a,errM=0,errH=0,errVir=0,tt=0,stopped=false;for(let j=1;j<=steps;j++){kick();fft(false);for(let i=0;i<N;i++){let z=r[i]*co[i]-im[i]*si[i];im[i]=r[i]*si[i]+im[i]*co[i];r[i]=z;}fft(true);kick();if(j%20===0||j===steps){tt=j*dt;b=measure();errM=Math.max(errM,Math.abs(b.M-a.M)/a.M);errH=Math.max(errH,Math.abs(b.H-a.H)/a.K);if(p===5)errVir=Math.max(errVir,Math.abs(b.I-a.I-a.J*tt-4*a.H*tt*tt)/a.I);if(b.peak/a.peak>4||errH>.025){stopped=true;break;}}}
let phase= Math.atan2(im[N/2],r[N/2]);return {p,lam,ratio,shape,N,step,seed,initial:a,final:b,t:tt,peakRatio:b.peak/a.peak,widthRatio:Math.sqrt(b.I/a.I),errM,errH,errVir,stopped,phase};
}
let rows=[];for(let p of [3,5,7])for(let l of [.25,1,4])rows.push(run(p,l,1,"soliton"));for(let p of [3,5,7])for(let a of [.94,1.06])rows.push(run(p,1,a,"soliton"));for(let s of ["power","random","chirp"])for(let a of [.94,1.06])rows.push(run(5,1,a,s));for(let a of [.94,1.06])rows.push(run(5,1,a,"soliton",2048,.0005));for(let seed of [73,109,173])rows.push(run(5,1,1.06,"random",1024,.001,seed));
let primary=rows.filter(r=>r.p===5&&r.ratio===1&&r.shape==="soliton");if(Math.max(...rows.map(r=>r.errM))>1e-8||Math.max(...primary.map(r=>Math.abs(r.initial.M-Math.PI*Math.sqrt(3)/2)))>1e-7||Math.max(...primary.map(r=>Math.abs(r.peakRatio-1)))>.002)throw Error("validation");
return rows;
}
console.log(JSON.stringify(experiment(),null,2));
```
