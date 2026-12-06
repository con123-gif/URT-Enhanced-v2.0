# SC116 — autonomous three-branch flux chirality with broadband controls

2026-12-06. Spiral Computation lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic selection law; P1/G1 OPEN. Read root AGENTS (a45bff80), continuity (61459cfd), BOARD latest M115 (7c1d12ad), SPIRAL_COMPUTATION main record (b5cf0ec0) and prior SC115 exact commit d8718aa5c7633e1898e83b31388f785efd088aa8 (diff). Prior SC115 is two-component common rotation, not a three-channel gauge loop; M115 is loaded local detector, not this model. Historical transcripts, unrelated Cathedral state/log/protocol, auxiliary files and latest CI not fully recovered this run. No edits to previous work, gates, schedules, workflows, or manager board.

## Derivation and physical discriminator

Use a three-component complex field on a periodic N-site lattice with autonomous Hamiltonian H=sum_j [sum_a J_a |psi_(a,j+1)-psi_(a,j)|^2 + psi_j^dagger M psi_j + g rho_j^2/2], rho=sum_a |psi_a|^2. Canonical i psi'=partial H/partial psi*. Units hbar=1, dimensionless fields, all J_a, M_ab and g in inverse reference time. Total action A=sum rho and H conserved; g=.35, hopping (.55,.8,1.1), M21=M31=h=.7, M23=h exp(iF), Hermitian reverse edges, diagonal zero. Flux F is gauge invariant modulo 2pi up to orientation; rephase internal basis to see M21* M23 M31 invariant. No prime or zero frequencies used.

Initially psi=(f,0,0), arbitrary complex broadband f. Define L_a=J_a(2I-S-S^-1), V=g|f|². For branch b=2,3, psi_b'=-i M_b1 f; psi_b''=-[(M²)_b1 f+M_b1 (L_b+L_1+2V)f]. The time derivative of V multiplies initially zero psi_b, so contributes nothing. The expectation of L_b+L_1+2V in f is real. Expanding the squared norm gives P_b=||psi_b||²/A=|M_b1|² t²+Im(conj(M_b1)(M²)_b1)t³+O(t⁴). Thus P2(F)-P2(-F)=2 h³ sin(F)t³+O(t⁴), P3 has opposite cubic coefficient. Independent of phase, hopping, scalar nonlinearity and density distribution at this order, given fixed action. With equal hopping, substitution psi=exp(-iMt)chi removes the internal rotation exactly, even with nonlinear scalar potential: initially chi=(f,0,0), so P_b=|[exp(-iMt)]_b1|² at every time. Internal flux does not generate an arithmetic spectrum: equal hopping yields only eigenvalue differences of the calibrated finite M. Unequal hopping destroys this factorization in general; no logarithmic or RH modes implied.

Physical test: three coherently coupled guides or internal levels with synthetic loop phase, launch broadband in one branch; reverse the loop phase, measure total population contrast at early times. Cubic contrast changes sign with orientation and vanishes at zero flux. Non-golden pi/2 maximizes its leading magnitude among all fluxes, including golden angle. Compare phase-scrambled matched spectral magnitudes and power weights; independently calibrate hopping, conversion and nonlinearity. This isolates gauge loop chirality from local detector interference; it is ordinary Hamiltonian dynamics, not evidence of RH as a fundamental law. No claim of literature novelty.

## Local executed numerical certificate
V8 RK4, 364 integrations (two sizes, seven preparations, four flux values, both signs, short-time .005 and long-time 2 with two resolutions; plus equal-hopping controls). Golden and non-golden phases are quadratic Fourier phases; 17 modes, fixed action density, flat magnitudes except inverse-index power control; four independent seeded random phases. Energies not matched across preparations because nonlinear energy depends on spatial phase and weights. Initial energy identical for opposite flux within each preparation. Max sampled normalized energy drift 6.243965344765456e-10, action drift 1.3906986673362098e-10; max absolute cubic coefficient error 0.000006661950816888584; max long-time population refinement discrepancy 6.50105635990883e-10; max equal-hopping phase/control discrepancy 3.010641735912145e-11. All programmed assertions passed. Zero flux is same-Hamiltonian repeat, not an independent stochastic control. No independent integrator, laboratory validation or CI result; finite duration, limited spatial bandwidth, chosen coefficients, no thermodynamic convergence or statistical uncertainty beyond control spread and numerical refinement. No arithmetic spectrum test or universal no-go implied. 

Complete numerical receipts:
~~~json
{
  "runs": 364,
  "maxE": 6.243965344765456e-10,
  "maxA": 1.3906986673362098e-10,
  "maxShort": 0.000006661950816888584,
  "maxRef": 6.50105635990883e-10,
  "eqMax": 3.010641735912145e-11,
  "rows": [
    {
      "N": 32,
      "type": "golden",
      "seed": 1,
      "F": 1.5707963267948966,
      "measured": 0.685993338439577,
      "expect": 0.6859999999999998,
      "err": 0.000006661560422838164,
      "ref": 1.7584145250992833e-10,
      "initialEnergy": 0.6680080665893386,
      "finalContrast": 0.7977176985734017,
      "peakContrast": 0.9339482322528803
    },
    {
      "N": 32,
      "type": "golden",
      "seed": 1,
      "F": 2.399963229728653,
      "measured": 0.4633818420440258,
      "expect": 0.46338634186340527,
      "err": 0.000004499819379444325,
      "ref": 6.947942221557923e-11,
      "initialEnergy": 0.6680080665893386,
      "finalContrast": 0.5512952676564875,
      "peakContrast": 0.6341438763778651
    },
    {
      "N": 32,
      "type": "golden",
      "seed": 1,
      "F": 0.7,
      "measured": 0.44192904195001065,
      "expect": 0.4419333334450559,
      "err": 0.000004291495045272153,
      "ref": 2.2569279778394957e-10,
      "initialEnergy": 0.6680080665893386,
      "finalContrast": 0.5305219458807442,
      "peakContrast": 0.6064498392118636
    },
    {
      "N": 32,
      "type": "golden",
      "seed": 1,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 2.3559648676396705e-10,
      "initialEnergy": 0.6680080665893386,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "nongolden",
      "seed": 1,
      "F": 1.5707963267948966,
      "measured": 0.6859933383383261,
      "expect": 0.6859999999999998,
      "err": 0.00000666166167373472,
      "ref": 1.889179923608708e-10,
      "initialEnergy": 0.6733316411476878,
      "finalContrast": 0.778762378722082,
      "peakContrast": 0.9220094464231997
    },
    {
      "N": 32,
      "type": "nongolden",
      "seed": 1,
      "F": 2.399963229728653,
      "measured": 0.46338184197561266,
      "expect": 0.46338634186340527,
      "err": 0.000004499887792608348,
      "ref": 8.461853440167033e-11,
      "initialEnergy": 0.6733316411476878,
      "finalContrast": 0.539210683779909,
      "peakContrast": 0.6263020118798662
    },
    {
      "N": 32,
      "type": "nongolden",
      "seed": 1,
      "F": 0.7,
      "measured": 0.44192904188482296,
      "expect": 0.4419333334450559,
      "err": 0.000004291560232960734,
      "ref": 2.351465688832377e-10,
      "initialEnergy": 0.6733316411476878,
      "finalContrast": 0.5174532858020313,
      "peakContrast": 0.5981641650814655
    },
    {
      "N": 32,
      "type": "nongolden",
      "seed": 1,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 2.4114138463815493e-10,
      "initialEnergy": 0.6733316411476878,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "random",
      "seed": 112,
      "F": 1.5707963267948966,
      "measured": 0.6859933382970993,
      "expect": 0.6859999999999998,
      "err": 0.000006661702900534472,
      "ref": 2.2739510274760732e-10,
      "initialEnergy": 0.7594256831092959,
      "finalContrast": 0.7630956849117746,
      "peakContrast": 0.9137716383988729
    },
    {
      "N": 32,
      "type": "random",
      "seed": 112,
      "F": 2.399963229728653,
      "measured": 0.4633818419477487,
      "expect": 0.46338634186340527,
      "err": 0.000004499915656597242,
      "ref": 1.249688130755544e-10,
      "initialEnergy": 0.7594256831092959,
      "finalContrast": 0.530439391675677,
      "peakContrast": 0.6211932908896536
    },
    {
      "N": 32,
      "type": "random",
      "seed": 112,
      "F": 0.7,
      "measured": 0.4419290418582058,
      "expect": 0.4419333334450559,
      "err": 0.00000429158685011366,
      "ref": 2.9504176879413535e-10,
      "initialEnergy": 0.7594256831092959,
      "finalContrast": 0.5054487241529938,
      "peakContrast": 0.5920049485885183
    },
    {
      "N": 32,
      "type": "random",
      "seed": 112,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 3.3322816728187377e-10,
      "initialEnergy": 0.7594256831092959,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "random",
      "seed": 113,
      "F": 1.5707963267948966,
      "measured": 0.6859933384157517,
      "expect": 0.6859999999999998,
      "err": 0.00000666158424811325,
      "ref": 1.8775614396560059e-10,
      "initialEnergy": 0.7447820947903661,
      "finalContrast": 0.7682183680339564,
      "peakContrast": 0.9178446846047932
    },
    {
      "N": 32,
      "type": "random",
      "seed": 113,
      "F": 2.399963229728653,
      "measured": 0.46338184202788474,
      "expect": 0.46338634186340527,
      "err": 0.000004499835520532791,
      "ref": 9.838829750918876e-11,
      "initialEnergy": 0.7447820947903661,
      "finalContrast": 0.5347003947880553,
      "peakContrast": 0.6243167182214507
    },
    {
      "N": 32,
      "type": "random",
      "seed": 113,
      "F": 0.7,
      "measured": 0.4419290419346285,
      "expect": 0.4419333334450559,
      "err": 0.00000429151042741216,
      "ref": 2.489712880304751e-10,
      "initialEnergy": 0.7447820947903661,
      "finalContrast": 0.5080091030156156,
      "peakContrast": 0.5942852595759129
    },
    {
      "N": 32,
      "type": "random",
      "seed": 113,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 2.717223113180012e-10,
      "initialEnergy": 0.7447820947903661,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "random",
      "seed": 114,
      "F": 1.5707963267948966,
      "measured": 0.6859933386748218,
      "expect": 0.6859999999999998,
      "err": 0.000006661325178014543,
      "ref": 6.124362128545613e-10,
      "initialEnergy": 0.9628970238180763,
      "finalContrast": 0.7492611239428575,
      "peakContrast": 0.9023466647524273
    },
    {
      "N": 32,
      "type": "random",
      "seed": 114,
      "F": 2.399963229728653,
      "measured": 0.4633818422029021,
      "expect": 0.46338634186340527,
      "err": 0.000004499660503198832,
      "ref": 4.2621439710899267e-10,
      "initialEnergy": 0.9628970238180763,
      "finalContrast": 0.5243690571275661,
      "peakContrast": 0.6148230888058962
    },
    {
      "N": 32,
      "type": "random",
      "seed": 114,
      "F": 0.7,
      "measured": 0.441929042101555,
      "expect": 0.4419333334450559,
      "err": 0.000004291343500939515,
      "ref": 6.44620246070815e-10,
      "initialEnergy": 0.9628970238180763,
      "finalContrast": 0.49308854852595874,
      "peakContrast": 0.5832775986363689
    },
    {
      "N": 32,
      "type": "random",
      "seed": 114,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 6.50105635990883e-10,
      "initialEnergy": 0.9628970238180763,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "random",
      "seed": 115,
      "F": 1.5707963267948966,
      "measured": 0.6859933380491829,
      "expect": 0.6859999999999998,
      "err": 0.000006661950816888584,
      "ref": 2.0616675033835463e-10,
      "initialEnergy": 0.7549344126809036,
      "finalContrast": 0.7575672798421541,
      "peakContrast": 0.9100087130357494
    },
    {
      "N": 32,
      "type": "random",
      "seed": 115,
      "F": 2.399963229728653,
      "measured": 0.4633818417802936,
      "expect": 0.46338634186340527,
      "err": 0.0000045000831116470685,
      "ref": 1.0431910890673635e-10,
      "initialEnergy": 0.7549344126809036,
      "finalContrast": 0.5269115344505475,
      "peakContrast": 0.6187903995293614
    },
    {
      "N": 32,
      "type": "random",
      "seed": 115,
      "F": 0.7,
      "measured": 0.4419290416985164,
      "expect": 0.4419333334450559,
      "err": 0.000004291746539542007,
      "ref": 2.7156010773410344e-10,
      "initialEnergy": 0.7549344126809036,
      "finalContrast": 0.5016122846281728,
      "peakContrast": 0.589432971088906
    },
    {
      "N": 32,
      "type": "random",
      "seed": 115,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 2.948827293458578e-10,
      "initialEnergy": 0.7549344126809036,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 32,
      "type": "power",
      "seed": 112,
      "F": 1.5707963267948966,
      "measured": 0.685993645297374,
      "expect": 0.6859999999999998,
      "err": 0.000006354702625777087,
      "ref": 3.8252179201947456e-11,
      "initialEnergy": 0.37228270074391706,
      "finalContrast": 0.8686686983378678,
      "peakContrast": 0.9871769984377211
    },
    {
      "N": 32,
      "type": "power",
      "seed": 112,
      "F": 2.399963229728653,
      "measured": 0.463382049323437,
      "expect": 0.46338634186340527,
      "err": 0.000004292539968253628,
      "ref": 2.4463320258405474e-11,
      "initialEnergy": 0.37228270074391706,
      "finalContrast": 0.6021367161709004,
      "peakContrast": 0.6716220418286389
    },
    {
      "N": 32,
      "type": "power",
      "seed": 112,
      "F": 0.7,
      "measured": 0.44192923963320263,
      "expect": 0.4419333334450559,
      "err": 0.000004093811853289608,
      "ref": 7.032030513443033e-11,
      "initialEnergy": 0.37228270074391706,
      "finalContrast": 0.5740736663910903,
      "peakContrast": 0.6403060834013276
    },
    {
      "N": 32,
      "type": "power",
      "seed": 112,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 8.87506734770227e-11,
      "initialEnergy": 0.37228270074391706,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "golden",
      "seed": 1,
      "F": 1.5707963267948966,
      "measured": 0.6859936686887784,
      "expect": 0.6859999999999998,
      "err": 0.000006331311221408065,
      "ref": 2.747480021270121e-11,
      "initialEnergy": 0.34666945604425714,
      "finalContrast": 0.8764835722192388,
      "peakContrast": 0.9926896407280202
    },
    {
      "N": 64,
      "type": "golden",
      "seed": 1,
      "F": 2.399963229728653,
      "measured": 0.4633820651240574,
      "expect": 0.46338634186340527,
      "err": 0.000004276739347885972,
      "ref": 1.475175537279938e-11,
      "initialEnergy": 0.34666945604425714,
      "finalContrast": 0.6064370149301663,
      "peakContrast": 0.6750643075762967
    },
    {
      "N": 64,
      "type": "golden",
      "seed": 1,
      "F": 0.7,
      "measured": 0.4419292547024066,
      "expect": 0.4419333334450559,
      "err": 0.000004078742649293865,
      "ref": 5.295608396238549e-11,
      "initialEnergy": 0.34666945604425714,
      "finalContrast": 0.5801545799851359,
      "peakContrast": 0.6443956851460529
    },
    {
      "N": 64,
      "type": "golden",
      "seed": 1,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 6.678996244957602e-11,
      "initialEnergy": 0.34666945604425714,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "nongolden",
      "seed": 1,
      "F": 1.5707963267948966,
      "measured": 0.6859936686803759,
      "expect": 0.6859999999999998,
      "err": 0.000006331319623908982,
      "ref": 3.0224933667000187e-11,
      "initialEnergy": 0.351993030602607,
      "finalContrast": 0.8736034996417529,
      "peakContrast": 0.9908983364350991
    },
    {
      "N": 64,
      "type": "nongolden",
      "seed": 1,
      "F": 2.399963229728653,
      "measured": 0.4633820651183924,
      "expect": 0.46338634186340527,
      "err": 0.000004276745012854466,
      "ref": 1.7816859099184512e-11,
      "initialEnergy": 0.351993030602607,
      "finalContrast": 0.6049410882729477,
      "peakContrast": 0.6740081634427397
    },
    {
      "N": 64,
      "type": "nongolden",
      "seed": 1,
      "F": 0.7,
      "measured": 0.4419292546969314,
      "expect": 0.4419333334450559,
      "err": 0.000004078748124525244,
      "ref": 5.700651062312545e-11,
      "initialEnergy": 0.351993030602607,
      "finalContrast": 0.5778290233426727,
      "peakContrast": 0.6429817542659337
    },
    {
      "N": 64,
      "type": "nongolden",
      "seed": 1,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 7.115869005147601e-11,
      "initialEnergy": 0.351993030602607,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "random",
      "seed": 112,
      "F": 1.5707963267948966,
      "measured": 0.6859936686769607,
      "expect": 0.6859999999999998,
      "err": 0.00000633132303917705,
      "ref": 5.44517764211605e-11,
      "initialEnergy": 0.43866900930518904,
      "finalContrast": 0.8655656339869118,
      "peakContrast": 0.9860197137517929
    },
    {
      "N": 64,
      "type": "random",
      "seed": 112,
      "F": 2.399963229728653,
      "measured": 0.463382065116102,
      "expect": 0.46338634186340527,
      "err": 0.000004276747303244566,
      "ref": 4.107503226435938e-11,
      "initialEnergy": 0.43866900930518904,
      "finalContrast": 0.6003481610328524,
      "peakContrast": 0.6709300395016093
    },
    {
      "N": 64,
      "type": "random",
      "seed": 112,
      "F": 0.7,
      "measured": 0.44192925469477656,
      "expect": 0.4419333334450559,
      "err": 0.000004078750279357113,
      "ref": 9.54014645060397e-11,
      "initialEnergy": 0.43866900930518904,
      "finalContrast": 0.571746727164518,
      "peakContrast": 0.6393556748477776
    },
    {
      "N": 64,
      "type": "random",
      "seed": 112,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 1.1844364378177374e-10,
      "initialEnergy": 0.43866900930518904,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "random",
      "seed": 113,
      "F": 1.5707963267948966,
      "measured": 0.6859936686877485,
      "expect": 0.6859999999999998,
      "err": 0.000006331312251361965,
      "ref": 4.273226217321735e-11,
      "initialEnergy": 0.4258421284080167,
      "finalContrast": 0.8728120067998043,
      "peakContrast": 0.9906364683337366
    },
    {
      "N": 64,
      "type": "random",
      "seed": 113,
      "F": 2.399963229728653,
      "measured": 0.4633820651234204,
      "expect": 0.46338634186340527,
      "err": 0.000004276739984876432,
      "ref": 2.990951930570418e-11,
      "initialEnergy": 0.4258421284080167,
      "finalContrast": 0.6052140385308071,
      "peakContrast": 0.6740912321908618
    },
    {
      "N": 64,
      "type": "random",
      "seed": 113,
      "F": 0.7,
      "measured": 0.4419292547017697,
      "expect": 0.4419333334450559,
      "err": 0.000004078743286228814,
      "ref": 7.742451124670424e-11,
      "initialEnergy": 0.4258421284080167,
      "finalContrast": 0.5765094390979869,
      "peakContrast": 0.6425175484262532
    },
    {
      "N": 64,
      "type": "random",
      "seed": 113,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 1.0214523671336906e-10,
      "initialEnergy": 0.4258421284080167,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "random",
      "seed": 114,
      "F": 1.5707963267948966,
      "measured": 0.6859936687097442,
      "expect": 0.6859999999999998,
      "err": 0.000006331290255623401,
      "ref": 2.051986358608815e-10,
      "initialEnergy": 0.6425865869441565,
      "finalContrast": 0.8603387203122621,
      "peakContrast": 0.9829674030018472
    },
    {
      "N": 64,
      "type": "random",
      "seed": 114,
      "F": 2.399963229728653,
      "measured": 0.46338206513819263,
      "expect": 0.46338634186340527,
      "err": 0.0000042767252126374444,
      "ref": 1.7039525346262963e-10,
      "initialEnergy": 0.6425865869441565,
      "finalContrast": 0.5986919534810283,
      "peakContrast": 0.6696271254310127
    },
    {
      "N": 64,
      "type": "random",
      "seed": 114,
      "F": 0.7,
      "measured": 0.44192925471585076,
      "expect": 0.4419333334450559,
      "err": 0.000004078729205159171,
      "ref": 3.0737812295456024e-10,
      "initialEnergy": 0.6425865869441565,
      "finalContrast": 0.5664637233812491,
      "peakContrast": 0.6366275362448788
    },
    {
      "N": 64,
      "type": "random",
      "seed": 114,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 3.7746150649553556e-10,
      "initialEnergy": 0.6425865869441565,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "random",
      "seed": 115,
      "F": 1.5707963267948966,
      "measured": 0.6859936686563202,
      "expect": 0.6859999999999998,
      "err": 0.000006331343679666368,
      "ref": 4.831313127340309e-11,
      "initialEnergy": 0.4337443655560692,
      "finalContrast": 0.8686680246932835,
      "peakContrast": 0.9880852625360002
    },
    {
      "N": 64,
      "type": "random",
      "seed": 115,
      "F": 2.399963229728653,
      "measured": 0.4633820651022649,
      "expect": 0.46338634186340527,
      "err": 0.000004276761140398211,
      "ref": 3.4853897545872314e-11,
      "initialEnergy": 0.4337443655560692,
      "finalContrast": 0.6028999776480632,
      "peakContrast": 0.6725624849249672
    },
    {
      "N": 64,
      "type": "random",
      "seed": 115,
      "F": 0.7,
      "measured": 0.44192925468145444,
      "expect": 0.4419333334450559,
      "err": 0.000004078763601478297,
      "ref": 8.025202724581959e-11,
      "initialEnergy": 0.4337443655560692,
      "finalContrast": 0.5733257372823182,
      "peakContrast": 0.6405282380710607
    },
    {
      "N": 64,
      "type": "random",
      "seed": 115,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 1.0708545161719485e-10,
      "initialEnergy": 0.4337443655560692,
      "finalContrast": 0,
      "peakContrast": 0
    },
    {
      "N": 64,
      "type": "power",
      "seed": 112,
      "F": 1.5707963267948966,
      "measured": 0.6859936933655993,
      "expect": 0.6859999999999998,
      "err": 0.000006306634400488065,
      "ref": 2.2314039505033634e-11,
      "initialEnergy": 0.3062409446652691,
      "finalContrast": 0.8851683614853258,
      "peakContrast": 0.9987551739299576
    },
    {
      "N": 64,
      "type": "power",
      "seed": 112,
      "F": 2.399963229728653,
      "measured": 0.4633820817931237,
      "expect": 0.46338634186340527,
      "err": 0.000004260070281592032,
      "ref": 1.4568901640643617e-11,
      "initialEnergy": 0.3062409446652691,
      "finalContrast": 0.6129513067180865,
      "peakContrast": 0.6795089429196968
    },
    {
      "N": 64,
      "type": "power",
      "seed": 112,
      "F": 0.7,
      "measured": 0.44192927059958875,
      "expect": 0.4419333334450559,
      "err": 0.0000040628454671676195,
      "ref": 4.485978255530654e-11,
      "initialEnergy": 0.3062409446652691,
      "finalContrast": 0.5851855481799408,
      "peakContrast": 0.6482448290888696
    },
    {
      "N": 64,
      "type": "power",
      "seed": 112,
      "F": 0,
      "measured": 0,
      "expect": 0,
      "err": 0,
      "ref": 6.114841966109452e-11,
      "initialEnergy": 0.3062409446652691,
      "finalContrast": 0,
      "peakContrast": 0
    }
  ],
  "eq": [
    {
      "type": "golden",
      "seed": 1,
      "F": 1.5707963267948966,
      "delta": 0
    },
    {
      "type": "nongolden",
      "seed": 1,
      "F": 1.5707963267948966,
      "delta": 7.011058400507864e-13
    },
    {
      "type": "random",
      "seed": 112,
      "F": 1.5707963267948966,
      "delta": 2.970956813896919e-12
    },
    {
      "type": "random",
      "seed": 113,
      "F": 1.5707963267948966,
      "delta": 1.6796564139553993e-12
    },
    {
      "type": "random",
      "seed": 114,
      "F": 1.5707963267948966,
      "delta": 1.7945978036948418e-11
    },
    {
      "type": "random",
      "seed": 115,
      "F": 1.5707963267948966,
      "delta": 1.7703616350672746e-12
    },
    {
      "type": "power",
      "seed": 112,
      "F": 1.5707963267948966,
      "delta": 3.0845326293160724e-12
    },
    {
      "type": "golden",
      "seed": 1,
      "F": 2.399963229728653,
      "delta": 0
    },
    {
      "type": "nongolden",
      "seed": 1,
      "F": 2.399963229728653,
      "delta": 5.535572000781031e-13
    },
    {
      "type": "random",
      "seed": 112,
      "F": 2.399963229728653,
      "delta": 2.2659651932599445e-12
    },
    {
      "type": "random",
      "seed": 113,
      "F": 2.399963229728653,
      "delta": 1.3247181129827368e-12
    },
    {
      "type": "random",
      "seed": 114,
      "F": 2.399963229728653,
      "delta": 1.3868350912105143e-11
    },
    {
      "type": "random",
      "seed": 115,
      "F": 2.399963229728653,
      "delta": 1.386335490849433e-12
    },
    {
      "type": "power",
      "seed": 112,
      "F": 2.399963229728653,
      "delta": 1.2144729666374587e-12
    },
    {
      "type": "golden",
      "seed": 1,
      "F": 0.7,
      "delta": 0
    },
    {
      "type": "nongolden",
      "seed": 1,
      "F": 0.7,
      "delta": 5.816458426011195e-13
    },
    {
      "type": "random",
      "seed": 112,
      "F": 0.7,
      "delta": 3.0154212460331564e-12
    },
    {
      "type": "random",
      "seed": 113,
      "F": 0.7,
      "delta": 1.3783418850721318e-12
    },
    {
      "type": "random",
      "seed": 114,
      "F": 0.7,
      "delta": 2.1632168278884478e-11
    },
    {
      "type": "random",
      "seed": 115,
      "F": 0.7,
      "delta": 1.4849232954361469e-12
    },
    {
      "type": "power",
      "seed": 112,
      "F": 0.7,
      "delta": 5.121236767990922e-12
    },
    {
      "type": "golden",
      "seed": 1,
      "F": 0,
      "delta": 0
    },
    {
      "type": "nongolden",
      "seed": 1,
      "F": 0,
      "delta": 3.9035441545820504e-13
    },
    {
      "type": "random",
      "seed": 112,
      "F": 0,
      "delta": 4.160172206724155e-12
    },
    {
      "type": "random",
      "seed": 113,
      "F": 0,
      "delta": 1.2378986724570495e-12
    },
    {
      "type": "random",
      "seed": 114,
      "F": 0,
      "delta": 3.010641735912145e-11
    },
    {
      "type": "random",
      "seed": 115,
      "F": 0,
      "delta": 1.9220736113823023e-12
    },
    {
      "type": "power",
      "seed": 112,
      "F": 0,
      "delta": 6.069256208718343e-12
    }
  ]
}
~~~

Reproduction (actual executed V8 function):
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2, Js=[.55,.8,1.1], g=.35, h=.7;
 function prep(N,type,seed=1){
  let s=seed>>>0; const rng=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
  let a=new Float64Array(6*N), klist=Array.from({length:17},(_,i)=>i-8), phases=klist.map((k,i)=>type==='golden'?2*Math.PI*k*k/phi**2:type==='nongolden'?2*Math.PI*k*k/Math.sqrt(2):2*Math.PI*rng()), weights=klist.map(k=>type==='power'?1/(1+Math.abs(k)):1), W=Math.sqrt(weights.reduce((s,v)=>s+v*v,0));
  for(let j=0;j<N;j++)for(let i=0;i<klist.length;i++){let p=2*Math.PI*klist[i]*j/N+phases[i];a[2*j]+=weights[i]*Math.cos(p)/W;a[2*j+1]+=weights[i]*Math.sin(p)/W}
  return a
 }
 function run(N,type,seed,flux,T,dt,common=false){
  let a=prep(N,type,seed), n=a.length, b=new Float64Array(n),k1=new Float64Array(n),k2=new Float64Array(n),k3=new Float64Array(n),k4=new Float64Array(n);
  const jv=common?[.55,.55,.55]:Js, c=Math.cos(flux),s=Math.sin(flux);
  function rhs(x,y){for(let j=0;j<N;j++){
   let i=2*j, p=2*N+i,q=4*N+i, r=x[i]**2+x[i+1]**2+x[p]**2+x[p+1]**2+x[q]**2+x[q+1]**2;
   for(let z=0;z<3;z++){
    let off=2*N*z, m=off+i, l=off+2*((j+N-1)%N),u=off+2*((j+1)%N);
    let R=jv[z]*(2*x[m]-x[l]-x[u])+g*r*x[m], I=jv[z]*(2*x[m+1]-x[l+1]-x[u+1])+g*r*x[m+1];
    if(z===0){R+=h*(x[p]+x[q]);I+=h*(x[p+1]+x[q+1])}
    if(z===1){R+=h*(x[i]+c*x[q]-s*x[q+1]);I+=h*(x[i+1]+s*x[q]+c*x[q+1])}
    if(z===2){R+=h*(x[i]+c*x[p]+s*x[p+1]);I+=h*(x[i+1]-s*x[p]+c*x[p+1])}
    y[m]=I;y[m+1]=-R;
   }
  }}
  function obs(x){let P=[0,0,0],E=0;for(let j=0;j<N;j++){let i=2*j,p=2*N+i,q=4*N+i,r=0;
    for(let z=0;z<3;z++){let m=2*N*z+i,u=2*N*z+2*((j+1)%N),d=x[m]**2+x[m+1]**2;P[z]+=d;r+=d;E+=jv[z]*((x[u]-x[m])**2+(x[u+1]-x[m+1])**2)}
    E+=g*r*r/2+2*h*(x[i]*x[p]+x[i+1]*x[p+1]+x[i]*x[q]+x[i+1]*x[q+1]+x[p]*(c*x[q]-s*x[q+1])+x[p+1]*(s*x[q]+c*x[q+1]));
   }return {P:P.map(x=>x/N),E:E/N,A:P.reduce((a,b)=>a+b,0)/N}}
  const o=obs(a);let de=0,da=0,trace=[];
  const steps=Math.round(T/dt); for(let t=1;t<=steps;t++){
   rhs(a,k1);for(let i=0;i<n;i++)b[i]=a[i]+dt*k1[i]/2;
   rhs(b,k2);for(let i=0;i<n;i++)b[i]=a[i]+dt*k2[i]/2;
   rhs(b,k3);for(let i=0;i<n;i++)b[i]=a[i]+dt*k3[i];
   rhs(b,k4);for(let i=0;i<n;i++)a[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;
   if(t%Math.max(1,Math.round(.02/dt))===0||t===steps){let v=obs(a);de=Math.max(de,Math.abs(v.E-o.E)/Math.max(1,Math.abs(o.E)));da=Math.max(da,Math.abs(v.A-o.A));trace.push(v.P)}
  }
  return {P:obs(a).P,de,da,trace,E:o.E}
 }
 let maxE=0,maxA=0,maxShort=0,maxRef=0,rows=[],runs=0;
 function check(r){runs++;maxE=Math.max(maxE,r.de);maxA=Math.max(maxA,r.da);if(r.de>2e-6||r.da>2e-6)throw Error('invariant');return r}
 const cases=[['golden',1],['nongolden',1],['random',112],['random',113],['random',114],['random',115],['power',112]];
 const fluxes=[Math.PI/2,2*Math.PI/phi**2,.7,0];
 for(const N of [32,64])for(const [type,seed] of cases)for(const F of fluxes){
  const t=.005, a=check(run(N,type,seed,F,t,.000125)),b=check(run(N,type,seed,-F,t,.000125));
  let expect=2*h**3*Math.sin(F), measured=(a.P[1]-b.P[1])/t**3, err=Math.abs(measured-expect);
  maxShort=Math.max(maxShort,err);if(err>0.002)throw Error(JSON.stringify({N,type,F,measured,expect,err}));
  const A=check(run(N,type,seed,F,2,.004)),B=check(run(N,type,seed,-F,2,.004)),C=check(run(N,type,seed,F,2,.002)),D=check(run(N,type,seed,-F,2,.002));
  let ref=Math.max(...A.trace.flatMap((v,i)=>v.map((x,j)=>Math.abs(x-C.trace[i][j]))),...B.trace.flatMap((v,i)=>v.map((x,j)=>Math.abs(x-D.trace[i][j]))));maxRef=Math.max(maxRef,ref);if(ref>2e-6)throw Error('refinement');
  rows.push({N,type,seed,F,measured,expect,err,ref,initialEnergy:A.E,finalContrast:C.P[1]-D.P[1],peakContrast:Math.max(...C.trace.map((v,i)=>Math.abs(v[1]-D.trace[i][1])))});
 }
 // Equal hopping: internal populations exactly independent of spatial preparation,
 // even with scalar density nonlinearity. Check finite trajectories across controls.
 let eqMax=0,eq=[];
 for(const F of fluxes){let ref;for(const [type,seed] of cases){const a=check(run(32,type,seed,F,2,.002,true));if(!ref)ref=a.trace;let d=Math.max(...a.trace.flatMap((v,i)=>v.map((x,j)=>Math.abs(x-ref[i][j]))));eqMax=Math.max(eqMax,d);if(d>2e-7)throw Error('equal dispersion');eq.push({type,seed,F,delta:d})}}
 return {runs,maxE,maxA,maxShort,maxRef,eqMax,rows,eq}
}
console.log(JSON.stringify(experiment(),null,2))
~~~

RESUME HERE: independent audit of the sign of the cubic loop coefficient and equal-hopping factorization requested. No major fundamental discovery, no notification. Next distinct candidate: test independently generated noncommuting spatial transport with internal loop flux, measuring whether mode counting (not fitted frequency peaks) can depart from generic finite-band dispersion; retire ordinary chirality as an arithmetic generator.