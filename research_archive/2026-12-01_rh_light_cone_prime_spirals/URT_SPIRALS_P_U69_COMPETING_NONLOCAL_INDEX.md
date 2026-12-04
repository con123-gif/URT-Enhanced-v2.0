# P-U69 — competing nonlocal index responses select a finite wavelength without arithmetic
2026-12-04. P1/G1 OPEN; independent physics lane, manager handoff. Resume U68 f13cd5b3850747c07f4f4ec044a34d52f2d09335; BOARD M76 blob fcf948935be84ffd5b77091100b3e2d8237d2104 assigns screened nonlocal index reciprocity, no imposed pitch/lens repeat. Read root AGENTS, leading state/log/protocol/continuity, directory, U59, U41, U48, latest unrelated Cathedral CI run 47432581773 (not this experiment). U59 single dynamical mediator plus local repulsion has long-wave onset; here use competing static nonlocal length scales and test finite-band instability, not repeat U59. Historical search incomplete; U8 exact filename request returned 404; no claim of exhaustive novelty. No native Cathedral construction, gate changes or schedule changes.

Hypothesis: reciprocal conservative optical envelope with competing finite-range responses may autonomously choose a transverse spatial scale even when zero-wave-number susceptibility is repulsive. Does this create more than an ordinary length-scale-dependent instability? Test two kernels, local Kerr controls, randomized seeds, phase perturbation, spatial and temporal refinement. No arithmetic, golden ratio, preset spiral, or log clock enters evolution.

Dimensionless equation i psi_t=-Delta psi/2 + [(G*rho)-Ghat(0)] psi, rho=|psi|², symmetric real radial Fourier kernel. Hamiltonian H=integral [|grad psi|²/2 + rho(G*rho)/2] dx (constant chemical potential times conserved norm subtracted in evolution). Norm and H conserved in continuum; translations conserve momentum on periodic domain. Static index approximation is reciprocal but not a finite-speed mediator; no relativistic causal claim. Physical normalization: length ell, time m ell²/hbar for matter or diffraction length for paraxial optics, kernel coefficients in scaled energy per scaled density units. Gaussian kernel Ghat(k)=1.6 exp(-2k²)-1.2 exp(-k²/8), competing broad repulsion and narrow attraction; rational control Ghat=1.6/(1+2k²)-1.2/(1+k²/8), same zero-k and leading k² coefficient. Local repulsive .4 matches zero-k; local attractive -1.2 matches short-range attraction strength, not total initial energy. All parameters chosen, not fitted. Uniform density=1. Linearization in density and phase gives delta rho_tt=-epsilon(epsilon+2 Ghat) delta rho, epsilon=k²/2. For real initial amplitude and no phase, each Fourier density mode follows cosh(lambda t) when unstable. Long waves stable for net repulsion; finite band possible where epsilon+2 Ghat<0. Large k stable. Thus a ring is a material-scale selection rather than logarithmic hierarchy. Under isotropic k continuum there is directional degeneracy; periodic square breaks exact continuous rotation. Density Fourier power cannot determine chirality or spiral pitch; anisotropy is only normalized quadrupolar moment, not a winding diagnostic. No direct golden tunnel test.

Executed JavaScript split-step FFT on periodic square L=32. Seeded broadband real density perturbation RMS .006, additional independent phase RMS .003 in two runs. Initial perturbation support 0<|integer k|<=15 with equal Fourier magnitudes and randomized phases, no preferred angle up to square sampling. Initial sample, t=3 and t=4, conservation checked every .5; energy normalized by max(.1,abs(H0)) per area; this is not relative perturbation-energy error. Spectral band .9<=k<=1.7 chosen around predicted unstable ring, not an arithmetic fit. Linear comparison uses unstable modes lambda>.25; for phase-seeded cases the zero-phase prediction is omitted. Initial attempt T=6 aborted at local attractive seed17: relative normalized energy deviation .0217049 (threshold .002), high-k density fraction .4141, max rho 30.27, evidence of unresolved nonlinear focusing. Shortened horizon to T=4 for ALL controls without relaxing acceptance; no claim of long-term behavior. Unmatched energies across kernels, short evolution, 3 seeds, finite periodic grid, no experimental calibration. No universal critical threshold, winding or arithmetic emergence claimed; no notification. Manager independently audit.

## Complete numerical receipts
~~~json
[
  {
    "N": 64,
    "dt": 0.025,
    "kind": "gauss",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 3.42444842867272e-7,
    "maxM": 2.7755575615628914e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256391,
        "band": 0.24293785310734367,
        "anisotropy": 3.4826319177885164e-15,
        "highK": 5.449987662747371e-28,
        "maxrho": 1.019980442125144,
        "variance": 0.000035999999999999974,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.337088823029795,
        "band": 0.9190595604080479,
        "anisotropy": 0.0014757830604508792,
        "highK": 3.097549811474056e-8,
        "maxrho": 1.0744682295131416,
        "variance": 0.0003710912225676905,
        "linearPowerRatio": 1.0002247175105292,
        "linearL1": 0.011922236369460234
      },
      {
        "t": 4,
        "meanK": 1.3187428271386947,
        "band": 0.9663665961685048,
        "anisotropy": 0.002818087488430482,
        "highK": 7.420357903434976e-9,
        "maxrho": 1.177254171459347,
        "variance": 0.0019593656875042252,
        "linearPowerRatio": 1.0012992913640875,
        "linearL1": 0.022836616325467934
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "gauss",
    "seed": 23,
    "phase": false,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 3.46197218771039e-7,
    "maxM": 3.4416913763379853e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256389,
        "band": 0.2429378531073448,
        "anisotropy": 1.0326883531851375e-15,
        "highK": 5.551630532462888e-28,
        "maxrho": 1.02423332892209,
        "variance": 0.000036,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3372679436591617,
        "band": 0.919317915338875,
        "anisotropy": 0.0008914481606195737,
        "highK": 2.956639230315745e-8,
        "maxrho": 1.0627757015562609,
        "variance": 0.0003715489497030601,
        "linearPowerRatio": 1.0018108745885217,
        "linearL1": 0.01033966701611011
      },
      {
        "t": 4,
        "meanK": 1.3198213626927326,
        "band": 0.9662575222249792,
        "anisotropy": 0.0006801161180433244,
        "highK": 7.539753853025486e-9,
        "maxrho": 1.1466627768027322,
        "variance": 0.001967954607727963,
        "linearPowerRatio": 1.0056622645409012,
        "linearL1": 0.020636824127396453
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "gauss",
    "seed": 31,
    "phase": false,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 3.3980322562922437e-7,
    "maxM": 4.773959005888173e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.9694377832563954,
        "band": 0.2429378531073456,
        "anisotropy": 1.452113877618771e-15,
        "highK": 5.3848450625405005e-28,
        "maxrho": 1.0215640706192515,
        "variance": 0.000036,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3375503224847294,
        "band": 0.9190582898566314,
        "anisotropy": 0.00042274805277953733,
        "highK": 3.284869776114221e-8,
        "maxrho": 1.0604858982013936,
        "variance": 0.0003708710145032024,
        "linearPowerRatio": 0.9997673361341677,
        "linearL1": 0.008407082283869296
      },
      {
        "t": 4,
        "meanK": 1.320121129074247,
        "band": 0.965935586169898,
        "anisotropy": 0.0014155344465172765,
        "highK": 8.736099919917409e-9,
        "maxrho": 1.148772075124053,
        "variance": 0.001956766990482022,
        "linearPowerRatio": 0.9996836646451227,
        "linearL1": 0.016993918430944516
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "rational",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 1.2254,
      "g": 0.5943822707367015
    },
    "maxE": 3.853059122901649e-8,
    "maxM": 5.440092820663267e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256391,
        "band": 0.24293785310734367,
        "anisotropy": 3.4826319177885164e-15,
        "highK": 5.449987662747371e-28,
        "maxrho": 1.019980442125144,
        "variance": 0.000035999999999999974,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3842375554735138,
        "band": 0.7132062036562307,
        "anisotropy": 0.0009852254155044045,
        "highK": 1.8073517098170927e-7,
        "maxrho": 1.0329606712852741,
        "variance": 0.00006682985411837482,
        "linearPowerRatio": 1.0012968306422814,
        "linearL1": 0.007066421283081496
      },
      {
        "t": 4,
        "meanK": 1.2816922185942785,
        "band": 0.8387275254262399,
        "anisotropy": 0.00170952199943796,
        "highK": 8.539173189859689e-8,
        "maxrho": 1.0537603942644191,
        "variance": 0.0001610790286652535,
        "linearPowerRatio": 1.0029514969371147,
        "linearL1": 0.010870545525405912
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "rational",
    "seed": 23,
    "phase": false,
    "fastest": {
      "k": 1.2254,
      "g": 0.5943822707367015
    },
    "maxE": 3.852300451619538e-8,
    "maxM": 3.6637359812630166e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256389,
        "band": 0.2429378531073448,
        "anisotropy": 1.0326883531851375e-15,
        "highK": 5.551630532462888e-28,
        "maxrho": 1.02423332892209,
        "variance": 0.000036,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3843937865089373,
        "band": 0.7134149636504297,
        "anisotropy": 0.0009745576189415393,
        "highK": 1.6699352287022993e-7,
        "maxrho": 1.0265742554406472,
        "variance": 0.00006684884592167206,
        "linearPowerRatio": 1.0019325841928746,
        "linearL1": 0.006076531246909166
      },
      {
        "t": 4,
        "meanK": 1.2826551141950455,
        "band": 0.8384113519950109,
        "anisotropy": 0.0012317162144748729,
        "highK": 7.661573405798289e-8,
        "maxrho": 1.0434499745176404,
        "variance": 0.00016124453515879253,
        "linearPowerRatio": 1.0035653484716676,
        "linearL1": 0.009432261985845283
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "repulsive",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 0,
      "g": 0
    },
    "maxE": 4.501140438984746e-8,
    "maxM": 4.107825191113079e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256391,
        "band": 0.24293785310734367,
        "anisotropy": 3.4826319177885164e-15,
        "highK": 5.449987662747371e-28,
        "maxrho": 1.019980442125144,
        "variance": 0.000035999999999999974,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 3,
        "meanK": 1.992216286686526,
        "band": 0.2415934634641341,
        "anisotropy": 0.00023230583746346777,
        "highK": 4.3058402549366475e-7,
        "maxrho": 1.0137839030843219,
        "variance": 0.00001762991821998436,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 4,
        "meanK": 1.9929783226748685,
        "band": 0.2859024572674443,
        "anisotropy": 0.0000501741646972989,
        "highK": 4.237560396864735e-7,
        "maxrho": 1.0144466423862373,
        "variance": 0.000017800344010100756,
        "linearPowerRatio": null,
        "linearL1": null
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "repulsive",
    "seed": 23,
    "phase": false,
    "fastest": {
      "k": 0,
      "g": 0
    },
    "maxE": 4.501036552529124e-8,
    "maxM": 4.107825191113079e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256389,
        "band": 0.2429378531073448,
        "anisotropy": 1.0326883531851375e-15,
        "highK": 5.551630532462888e-28,
        "maxrho": 1.02423332892209,
        "variance": 0.000036,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 3,
        "meanK": 1.9924430510706619,
        "band": 0.2414822616717905,
        "anisotropy": 0.00018901657933187717,
        "highK": 4.5021239655874e-7,
        "maxrho": 1.0145850238520011,
        "variance": 0.00001761325438992296,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 4,
        "meanK": 1.993197960863413,
        "band": 0.285905880659657,
        "anisotropy": 0.0002998484966675271,
        "highK": 4.121814630141542e-7,
        "maxrho": 1.015095104926264,
        "variance": 0.000017793800565546862,
        "linearPowerRatio": null,
        "linearL1": null
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "attractive",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 1.5492,
      "g": 1.199999999955624
    },
    "maxE": 0.000003831467856404936,
    "maxM": 4.551914400963142e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256391,
        "band": 0.24293785310734367,
        "anisotropy": 3.4826319177885164e-15,
        "highK": 5.449987662747371e-28,
        "maxrho": 1.019980442125144,
        "variance": 0.000035999999999999974,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.5304824898896767,
        "band": 0.7204238693646007,
        "anisotropy": 0.0024475303917138457,
        "highK": 3.9194613978684494e-7,
        "maxrho": 1.1783302931308448,
        "variance": 0.0029599781205044548,
        "linearPowerRatio": 0.9975299716784636,
        "linearL1": 0.030797374804525872
      },
      {
        "t": 4,
        "meanK": 1.5673858625851214,
        "band": 0.7397401399328752,
        "anisotropy": 0.00541939116965327,
        "highK": 0.00005072464874494789,
        "maxrho": 1.7454321718484749,
        "variance": 0.02932152041054055,
        "linearPowerRatio": 0.9992158068202908,
        "linearL1": 0.07925542664272284
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "attractive",
    "seed": 23,
    "phase": false,
    "fastest": {
      "k": 1.5492,
      "g": 1.199999999955624
    },
    "maxE": 0.000004242439786535761,
    "maxM": 3.885780586188048e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256389,
        "band": 0.2429378531073448,
        "anisotropy": 1.0326883531851375e-15,
        "highK": 5.551630532462888e-28,
        "maxrho": 1.02423332892209,
        "variance": 0.000036,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.531974798622618,
        "band": 0.7182313584688805,
        "anisotropy": 0.0007832542444881075,
        "highK": 4.7063062053758846e-7,
        "maxrho": 1.239877332958947,
        "variance": 0.002979736242046378,
        "linearPowerRatio": 1.0038650296646323,
        "linearL1": 0.0321842280292406
      },
      {
        "t": 4,
        "meanK": 1.5774633376395706,
        "band": 0.7307102221584716,
        "anisotropy": 0.0032883702281473444,
        "highK": 0.00007628086957788741,
        "maxrho": 2.01192517956924,
        "variance": 0.030184792708520404,
        "linearPowerRatio": 1.0219490917065066,
        "linearL1": 0.08744247148812599
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.0125,
    "kind": "gauss",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 8.564576199509041e-8,
    "maxM": 3.3306690738754696e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256391,
        "band": 0.24293785310734367,
        "anisotropy": 3.4826319177885164e-15,
        "highK": 5.449987662747371e-28,
        "maxrho": 1.019980442125144,
        "variance": 0.000035999999999999974,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3371237222916799,
        "band": 0.9190747438043735,
        "anisotropy": 0.0014759519131894564,
        "highK": 3.0998792802033003e-8,
        "maxrho": 1.074476815987772,
        "variance": 0.00037122539635121084,
        "linearPowerRatio": 1.0005931593765793,
        "linearL1": 0.011891134152979689
      },
      {
        "t": 4,
        "meanK": 1.3187878992784436,
        "band": 0.9663745058242353,
        "anisotropy": 0.002818464506959099,
        "highK": 7.42657343893699e-9,
        "maxrho": 1.1772911176185674,
        "variance": 0.0019603136024368465,
        "linearPowerRatio": 1.0017839049011064,
        "linearL1": 0.02279324904873402
      }
    ]
  },
  {
    "N": 128,
    "dt": 0.025,
    "kind": "gauss",
    "seed": 17,
    "phase": false,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 3.424448546629748e-7,
    "maxM": 4.440892098500626e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.969437783256392,
        "band": 0.24293785310734414,
        "anisotropy": 1.3680133733636385e-15,
        "highK": 6.455227554941508e-28,
        "maxrho": 1.020465224743184,
        "variance": 0.00003600000000000001,
        "linearPowerRatio": 1,
        "linearL1": 0
      },
      {
        "t": 3,
        "meanK": 1.3370888229766602,
        "band": 0.9190595604317843,
        "anisotropy": 0.0014757830522266386,
        "highK": 1.1155777692503415e-18,
        "maxrho": 1.0747206076318203,
        "variance": 0.00037109122255954104,
        "linearPowerRatio": 1.000224717513813,
        "linearL1": 0.01192223637429644
      },
      {
        "t": 4,
        "meanK": 1.3187428271275083,
        "band": 0.9663665961750525,
        "anisotropy": 0.002818087482545166,
        "highK": 2.9811938047249407e-19,
        "maxrho": 1.1777587770325837,
        "variance": 0.00195936568749931,
        "linearPowerRatio": 1.0012992913679994,
        "linearL1": 0.022836616330563025
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "gauss",
    "seed": 17,
    "phase": true,
    "fastest": {
      "k": 1.3224,
      "g": 0.914997373324989
    },
    "maxE": 5.495481227381449e-7,
    "maxM": 6.439293542825908e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.9694377832563899,
        "band": 0.24293785310734325,
        "anisotropy": 2.255903504174899e-15,
        "highK": 8.01362378883147e-28,
        "maxrho": 1.0199804421251444,
        "variance": 0.000036000000000000035,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 3,
        "meanK": 1.436420917273233,
        "band": 0.871190748037769,
        "anisotropy": 0.015872042365311853,
        "highK": 6.179281392287281e-8,
        "maxrho": 1.0897413805933416,
        "variance": 0.0008791656998780447,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 4,
        "meanK": 1.3877905926863259,
        "band": 0.9493594325254338,
        "anisotropy": 0.01871258367163763,
        "highK": 2.11592423976734e-8,
        "maxrho": 1.2163640046723132,
        "variance": 0.00436241668839958,
        "linearPowerRatio": null,
        "linearL1": null
      }
    ]
  },
  {
    "N": 64,
    "dt": 0.025,
    "kind": "repulsive",
    "seed": 17,
    "phase": true,
    "fastest": {
      "k": 0,
      "g": 0
    },
    "maxE": 8.629748985131618e-9,
    "maxM": 3.9968028886505635e-15,
    "rows": [
      {
        "t": 0,
        "meanK": 1.9694377832563899,
        "band": 0.24293785310734325,
        "anisotropy": 2.255903504174899e-15,
        "highK": 8.01362378883147e-28,
        "maxrho": 1.0199804421251444,
        "variance": 0.000036000000000000035,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 3,
        "meanK": 2.077416580437782,
        "band": 0.22129554563473752,
        "anisotropy": 0.01450125014867662,
        "highK": 0.0000012992217548816375,
        "maxrho": 1.01951327906543,
        "variance": 0.00002899061322408176,
        "linearPowerRatio": null,
        "linearL1": null
      },
      {
        "t": 4,
        "meanK": 2.0941701120150054,
        "band": 0.23166571582956053,
        "anisotropy": 0.005164278528673418,
        "highK": 0.0000011562794054464999,
        "maxrho": 1.0199389912421155,
        "variance": 0.000030731141843700015,
        "linearPowerRatio": null,
        "linearL1": null
      }
    ]
  }
]
~~~

## Exact replay (Node or JS)
~~~javascript
function experiment(){
const L=32,T=4,tau=2*Math.PI;
function run(N,dt,kind,seed,phase=false){
const n=N*N,a=new Float64Array(n),b=new Float64Array(n),u=new Float64Array(n),v=new Float64Array(n),G=new Float64Array(n),K=new Float64Array(n),co=new Float64Array(n),si=new Float64Array(n);
let state=seed>>>0;const rnd=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);
const modes=[];for(let j=-15;j<=15;j++)for(let i=0;i<=15;i++)if((i>0||j>0)&&Math.hypot(i,j)<=15)modes.push([i,j,tau*rnd(),tau*rnd()]);
const f=k=>kind==="gauss"?1.6*Math.exp(-2*k*k)-1.2*Math.exp(-.125*k*k):kind==="rational"?1.6/(1+2*k*k)-1.2/(1+.125*k*k):kind==="repulsive"?.4:-1.2;
const growth=k=>{let e=k*k/2;return Math.sqrt(Math.max(0,-e*(e+2*f(k))))};
let fastest={k:0,g:0};for(let i=0;i<=20000;i++){let k=i/5000,g=growth(k);if(g>fastest.g)fastest={k,g}}
for(let y=0;y<N;y++)for(let x=0;x<N;x++){let p=y*N+x,k=tau/L*Math.hypot(x<N/2?x:x-N,y<N/2?y:y-N);K[p]=k;G[p]=f(k);co[p]=Math.cos(-dt*k*k/2);si[p]=Math.sin(-dt*k*k/2);let d=0,h=0;for(let [i,j,alpha,beta] of modes){let q=tau*(i*x+j*y)/N;d+=Math.cos(q+alpha);if(phase)h+=Math.cos(q+beta)}let z=Math.sqrt(1+.006*d/Math.sqrt(modes.length/2)),ang=phase?.003*h/Math.sqrt(modes.length/2):0;a[p]=z*Math.cos(ang);b[p]=z*Math.sin(ang)}
const rev=new Int32Array(N);for(let i=1;i<N;i++)rev[i]=(rev[i>>1]>>1)|((i&1)?N/2:0);
function fft(r,m,inv){for(let axis=0;axis<2;axis++)for(let line=0;line<N;line++){let start=axis===0?line*N:line,s=axis===0?1:N;for(let i=0;i<N;i++){let j=rev[i];if(j>i){let p=start+i*s,q=start+j*s,t=r[p];r[p]=r[q];r[q]=t;t=m[p];m[p]=m[q];m[q]=t}}for(let len=2;len<=N;len*=2){let ang=(inv?1:-1)*tau/len,wr=Math.cos(ang),wi=Math.sin(ang);for(let i=0;i<N;i+=len){let c=1,d=0;for(let j=0;j<len/2;j++){let p=start+(i+j)*s,q=p+len/2*s,rr=r[q]*c-m[q]*d,ii=r[q]*d+m[q]*c;r[q]=r[p]-rr;m[q]=m[p]-ii;r[p]+=rr;m[p]+=ii;let tmp=c*wr-d*wi;d=c*wi+d*wr;c=tmp}}}}if(inv)for(let i=0;i<n;i++){r[i]/=n;m[i]/=n}}
function density(){for(let i=0;i<n;i++){u[i]=a[i]*a[i]+b[i]*b[i];v[i]=0}}
function kick(h){density();if(kind==="repulsive"||kind==="attractive"){for(let i=0;i<n;i++)u[i]*=G[0]}else{fft(u,v,false);for(let i=0;i<n;i++){u[i]*=G[i];v[i]*=G[i]}fft(u,v,true)}for(let i=0;i<n;i++){let ang=-h*(u[i]-G[0]),c=Math.cos(ang),d=Math.sin(ang),t=a[i]*c-b[i]*d;b[i]=a[i]*d+b[i]*c;a[i]=t}}
let initial,E0,M0,maxE=0,maxM=0,rows=[];
function inspect(t,record){density();let mass=u.reduce((s,x)=>s+x,0)/n,maxrho=u.reduce((s,x)=>Math.max(s,x),0);fft(u,v,false);let energy=0,sum=0,ks=0,band=0,qr=0,qi=0,hi=0,pp=new Float64Array(n);for(let i=0;i<n;i++){let p=(u[i]*u[i]+v[i]*v[i])/(n*n);pp[i]=p;energy+=.5*G[i]*p;if(i){let k=K[i],x=i%N,y=Math.floor(i/N);x=x<N/2?x:x-N;y=y<N/2?y:y-N;sum+=p;ks+=k*p;if(k>=.9&&k<=1.7)band+=p;if(k>Math.PI*N/L*.75)hi+=p;qr+=p*(x*x-y*y)/(x*x+y*y);qi+=p*2*x*y/(x*x+y*y)}}
let r=a.slice(),m=b.slice();fft(r,m,false);for(let i=0;i<n;i++)energy+=.5*K[i]*K[i]*(r[i]*r[i]+m[i]*m[i])/(n*n);
if(t===0){initial=pp;E0=energy;M0=mass}maxE=Math.max(maxE,Math.abs(energy-E0)/Math.max(.1,Math.abs(E0)));maxM=Math.max(maxM,Math.abs(mass-M0));
if(record){let pred=0,observed=0,err=0;for(let i=1;i<n;i++){let k=K[i],e=k*k/2,z=e*(e+2*G[i]);if(z<0&&growth(k)>.25){let q=initial[i]*Math.cosh(Math.sqrt(-z)*t)**2;pred+=q;observed+=pp[i];err+=Math.abs(q-pp[i])}}rows.push({t,meanK:ks/sum,band:band/sum,anisotropy:Math.hypot(qr,qi)/sum,highK:hi/sum,maxrho,variance:sum,linearPowerRatio:pred&&!phase?observed/pred:null,linearL1:pred&&!phase?err/pred:null})}}
for(let j=0;j<=Math.round(T/dt);j++){if(j%Math.round(.5/dt)===0||j===Math.round(T/dt))inspect(j*dt,[0,3,4].some(t=>Math.abs(t-j*dt)<1e-8));if(j===Math.round(T/dt))break;kick(dt/2);fft(a,b,false);for(let i=0;i<n;i++){let t=a[i]*co[i]-b[i]*si[i];b[i]=a[i]*si[i]+b[i]*co[i];a[i]=t}fft(a,b,true);kick(dt/2)}
if(maxE>2e-3||maxM>1e-8)throw Error(JSON.stringify({N,dt,kind,seed,maxE,maxM,rows}));
return {N,dt,kind,seed,phase,fastest,maxE,maxM,rows}
}
const rows=[];for(let [kind,seed] of [["gauss",17],["gauss",23],["gauss",31],["rational",17],["rational",23],["repulsive",17],["repulsive",23],["attractive",17],["attractive",23]])rows.push(run(64,.025,kind,seed));rows.push(run(64,.0125,"gauss",17),run(128,.025,"gauss",17),run(64,.025,"gauss",17,true),run(64,.025,"repulsive",17,true));return rows;
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE: determine whether finite-band symmetry breaking makes persistent phase circulation, rather than density rings; use independently calibrated winding/defect count with matched kernel energies, compare rational and local controls, avoid redoing U62/U64 vortex persistence. If no distinct observable, retire finite-band ring as arithmetic selector. P1/G1 OPEN.