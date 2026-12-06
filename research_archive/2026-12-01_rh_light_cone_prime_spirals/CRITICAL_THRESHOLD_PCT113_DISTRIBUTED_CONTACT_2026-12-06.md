# PCT113 — distributed local moving spring: ultraviolet escape versus bending selection
2026-12-06 | Critical Threshold lane | manager handoff | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model); P1/G1 OPEN.

Preflight: AGENTS, state/log/protocol/continuity heads, BOARD P-M113 tail, CRITICAL_THRESHOLD head, PCT112 file and full relevant commit 99c23f7b6ccd4024337e49cbc41e243260d1d26e inspected. Latest native CI summary 47643451560 PASS, not this experiment. Archive-wide search incomplete. PCT112 averaged spring leaves exact nodal degeneracy; manager P-M113 bath edge is distinct. No changes to protected files, gates or schedules.

Hypothesis: local distributed interaction instead of squared spatial average selects a finite mode at conserved total angular momentum; compare dispersion regularization. Ring radius, mass, bare wave speed and contact stiffness normalized to 1. In physical units bending term epsilon has units length squared times c^2 before nondimensionalizing. Use zero-mean real field with orthonormal cosine/sine modes k=1..N. This zero mean is an investigator-selected restriction. Rotor coordinate q, inertia M=1. Co-rotating displacement x=(A,B), momentum y=(C,D); J=P+L, L=sum k(A D-B C). Let Dk denote diagonal k on both blocks; R(A,B)=(-B,A), L=y dot R Dk x. Hamiltonian H=P^2/2+(|y|^2+x^T S x)/2, S=Dk^2+epsilon Dk^4+W, W multiplication by a positive even weight w(theta-q) projected into the modes. W cosine and sine blocks f_|i-j| +/- f_(i+j), where f is real Fourier coefficient of w and f0=1. The interaction is local u^2 integrated over a physical contact, not square of an averaged u. The constant positive floor in the Gaussian control describes a distributed background restoring force.

Exact finite-cutoff result: v_N^2=min_{x nonzero} x^T S x/|Dk x|^2=1+lambda_min(epsilon Dk^2+Dk^-1 W Dk^-1). Cauchy implies field energy >= v_N |L|, attained at a minimizing eigenvector with y=v_N R Dk x for L>=0. Thus H_min(J)=J^2/2 for 0<=J<=v_N, and v_N J-v_N^2/2 for J>=v_N. Above threshold P=v_N, L=J-v_N; choose x amplitude to satisfy v_N |Dk x|^2=L. These states are exact constrained equilibria because H-v_N J stationary in lab variables (rotating-frame Hamiltonian H at fixed J). They minimize energy at fixed J, but this does not establish asymptotic approach or strict stability of every degenerate direction. No half threshold inserted.

Continuum obstruction: for epsilon=0 and any bounded w>=m>0, m/N^2 <= v_N^2-1 <= ||w||infty/N^2 by a highest-mode trial. Therefore v_N -> bare wave speed, but equality cannot be attained by any nonzero finite-energy field: integral w u^2 positive for u nonzero. More explicitly, if normalized z=Dk x / |Dk x| is an optimizing sequence, then sum_{k<=K}|z_k|^2 <= K^2(v_N^2-1)/m ->0 for each fixed K. Thus apparent mode selection escapes to ultraviolet with increasing resolution. For J>1 the limiting lower energy J-1/2 is an infimum, not attained (pure rotor is strictly above it); high-k trial waves realize the infimum. In contrast epsilon>0 gives a coercive high-k penalty and a finite minimizing spectral scale, dependent on calibrated bending rigidity and spring stiffness. Uniform w gives exact minimizing integer k for epsilon k^2+1/k^2, continuous optimum epsilon^(-1/4). This is an independently measurable prediction: vary bending rigidity at fixed contact restoring force and measure wave spectrum in a prepared minimum-energy state; distinguish finite wavelength selection from resolution-bound drift. In physical units uniform contact stiffness per mass K gives k_phys approximately (K/bending coefficient)^(1/4). Neither contact nor bending selects prime logs. This is a scoped variational model obstruction, not a new fundamental law or falsification of RH.

Executed JS cyclic Jacobi eigenanalysis: 64 parameter combinations, 128 parity-block diagonalizations, uniform exact control, wrapped Gaussian (positive floor .2), generic power-law coefficients .15/k^2, seeded random cosine coefficients (positive since 2 sum abs coeff <1), eps=0,1e-4,1e-3,1e-2, cutoff 8/16/32/64. Verified eigenvector residual, norm, analytic uniform control, trial upper bound, and reconstructed minimum-energy equality; energy equality check is algebraic, not independent time propagation. Initial JS syntax error in exp unary minus corrected before execution. Final assertions passed. No external arithmetic input. Full measurements:
```json
{
  "coeff": [
    -0.0308194044046104,
    0.003932932079769671,
    -0.043180405190214516,
    0.04910027438309044,
    0.027267029806971554
  ],
  "rows": [
    {
      "kind": "uniform",
      "eps": 0,
      "N": 8,
      "lambda": 0.015625,
      "v": 1.0077822185373186,
      "mean": 8,
      "peak": 8,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0,
      "N": 16,
      "lambda": 0.00390625,
      "v": 1.0019512213675874,
      "mean": 16,
      "peak": 16,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0,
      "N": 32,
      "lambda": 0.0009765625,
      "v": 1.0004881620988826,
      "mean": 32,
      "peak": 32,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0,
      "N": 64,
      "lambda": 0.000244140625,
      "v": 1.0001220628628287,
      "mean": 64,
      "peak": 64,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.0001,
      "N": 8,
      "lambda": 0.022025,
      "v": 1.0109525211403352,
      "mean": 8,
      "peak": 8,
      "res": 0,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "uniform",
      "eps": 0.0001,
      "N": 16,
      "lambda": 0.02,
      "v": 1.0099504938362078,
      "mean": 10,
      "peak": 10,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.0001,
      "N": 32,
      "lambda": 0.02,
      "v": 1.0099504938362078,
      "mean": 10,
      "peak": 10,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.0001,
      "N": 64,
      "lambda": 0.02,
      "v": 1.0099504938362078,
      "mean": 10,
      "peak": 10,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.001,
      "N": 8,
      "lambda": 0.06377777777777778,
      "v": 1.0313960334312797,
      "mean": 6,
      "peak": 6,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.001,
      "N": 16,
      "lambda": 0.06377777777777778,
      "v": 1.0313960334312797,
      "mean": 6,
      "peak": 6,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.001,
      "N": 32,
      "lambda": 0.06377777777777778,
      "v": 1.0313960334312797,
      "mean": 6,
      "peak": 6,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.001,
      "N": 64,
      "lambda": 0.06377777777777778,
      "v": 1.0313960334312797,
      "mean": 6,
      "peak": 6,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.01,
      "N": 8,
      "lambda": 0.2011111111111111,
      "v": 1.0959521481849064,
      "mean": 3,
      "peak": 3,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.01,
      "N": 16,
      "lambda": 0.2011111111111111,
      "v": 1.0959521481849064,
      "mean": 3,
      "peak": 3,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.01,
      "N": 32,
      "lambda": 0.2011111111111111,
      "v": 1.0959521481849064,
      "mean": 3,
      "peak": 3,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "uniform",
      "eps": 0.01,
      "N": 64,
      "lambda": 0.2011111111111111,
      "v": 1.0959521481849064,
      "mean": 3,
      "peak": 3,
      "res": 0,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0,
      "N": 8,
      "lambda": 0.004490109823661635,
      "v": 1.0022425404180675,
      "mean": 7.144970115926076,
      "peak": 7,
      "res": 5.221752606690645e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "gaussian",
      "eps": 0,
      "N": 16,
      "lambda": 0.0009709893165082491,
      "v": 1.0004853768629045,
      "mean": 14.825786603174102,
      "peak": 15,
      "res": 1.9315725008972957e-16,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0,
      "N": 32,
      "lambda": 0.0002219911260935712,
      "v": 1.000110989403723,
      "mean": 30.515104298384074,
      "peak": 31,
      "res": 8.013385636211983e-15,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0,
      "N": 64,
      "lambda": 0.0000526150559895237,
      "v": 1.0000263071819608,
      "mean": 62.19712619961798,
      "peak": 62,
      "res": 1.2146689580960227e-14,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "gaussian",
      "eps": 0.0001,
      "N": 8,
      "lambda": 0.009352198428826227,
      "v": 1.0046652170891686,
      "mean": 6.6533936751639535,
      "peak": 7,
      "res": 7.843037643369768e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "gaussian",
      "eps": 0.0001,
      "N": 16,
      "lambda": 0.009298815463913285,
      "v": 1.004638649198762,
      "mean": 6.868035298844443,
      "peak": 7,
      "res": 3.74733189230517e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "gaussian",
      "eps": 0.0001,
      "N": 32,
      "lambda": 0.009298815459245057,
      "v": 1.0046386491964387,
      "mean": 6.868035338494092,
      "peak": 7,
      "res": 1.037927953866899e-14,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.0001,
      "N": 64,
      "lambda": 0.009298815459245057,
      "v": 1.0046386491964387,
      "mean": 6.868035338494092,
      "peak": 7,
      "res": 1.4969296492607085e-14,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.001,
      "N": 8,
      "lambda": 0.03092624731479153,
      "v": 1.0153453832636417,
      "mean": 3.996903877990513,
      "peak": 4,
      "res": 8.967013560076011e-15,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "gaussian",
      "eps": 0.001,
      "N": 16,
      "lambda": 0.0309261511810595,
      "v": 1.0153453359232314,
      "mean": 3.9970215148241315,
      "peak": 4,
      "res": 1.842572981860582e-15,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.001,
      "N": 32,
      "lambda": 0.030926151181059503,
      "v": 1.0153453359232314,
      "mean": 3.9970215148241492,
      "peak": 4,
      "res": 1.3635201318543867e-14,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.001,
      "N": 64,
      "lambda": 0.030926151181059503,
      "v": 1.0153453359232314,
      "mean": 3.9970215148241492,
      "peak": 4,
      "res": 1.3635201318544788e-14,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.01,
      "N": 8,
      "lambda": 0.10890447741500991,
      "v": 1.0530453349286581,
      "mean": 2.3678826511958775,
      "peak": 2,
      "res": 3.58592861492299e-17,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "gaussian",
      "eps": 0.01,
      "N": 16,
      "lambda": 0.10890447553283066,
      "v": 1.0530453340349744,
      "mean": 2.367882789104166,
      "peak": 2,
      "res": 1.3517611895817547e-15,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.01,
      "N": 32,
      "lambda": 0.10890447553283066,
      "v": 1.0530453340349744,
      "mean": 2.367882789104166,
      "peak": 2,
      "res": 9.20020343720472e-15,
      "energyError": 0
    },
    {
      "kind": "gaussian",
      "eps": 0.01,
      "N": 64,
      "lambda": 0.10890447553283066,
      "v": 1.0530453340349744,
      "mean": 2.367882789104166,
      "peak": 2,
      "res": 9.20020343720472e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0,
      "N": 8,
      "lambda": 0.014373928835002202,
      "v": 1.0071613221500328,
      "mean": 7.800496902781825,
      "peak": 8,
      "res": 5.4135761626721525e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "power",
      "eps": 0,
      "N": 16,
      "lambda": 0.0034416236143500964,
      "v": 1.0017193337528982,
      "mean": 15.525342632736864,
      "peak": 16,
      "res": 3.420327563378171e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0,
      "N": 32,
      "lambda": 0.0008246760465357811,
      "v": 1.0004122530469806,
      "mean": 31.14163989252629,
      "peak": 31,
      "res": 9.267295118564708e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "power",
      "eps": 0,
      "N": 64,
      "lambda": 0.0001991406821803583,
      "v": 1.0000995653844573,
      "mean": 62.655675958333894,
      "peak": 63,
      "res": 1.9852288764083788e-14,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.0001,
      "N": 8,
      "lambda": 0.02039322832897581,
      "v": 1.0101451521088323,
      "mean": 7.676712881703583,
      "peak": 8,
      "res": 3.898191676322937e-18,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "power",
      "eps": 0.0001,
      "N": 16,
      "lambda": 0.017941131626050374,
      "v": 1.008930687225862,
      "mean": 9.509892950417033,
      "peak": 10,
      "res": 5.403400377231765e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.0001,
      "N": 32,
      "lambda": 0.017941131625615194,
      "v": 1.0089306872256465,
      "mean": 9.509892950452402,
      "peak": 10,
      "res": 4.834936219020453e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "power",
      "eps": 0.0001,
      "N": 64,
      "lambda": 0.017941131625614958,
      "v": 1.0089306872256463,
      "mean": 9.509892950453553,
      "peak": 10,
      "res": 1.5909965846795167e-14,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.001,
      "N": 8,
      "lambda": 0.058157356651630625,
      "v": 1.0286677581472214,
      "mean": 5.430960625873739,
      "peak": 5,
      "res": 1.024988040629421e-16,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.001,
      "N": 16,
      "lambda": 0.05815735104632215,
      "v": 1.028667755422674,
      "mean": 5.43096474029683,
      "peak": 5,
      "res": 2.0649499771539309e-16,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "power",
      "eps": 0.001,
      "N": 32,
      "lambda": 0.05815735104578862,
      "v": 1.0286677554224146,
      "mean": 5.430964741621893,
      "peak": 5,
      "res": 6.710829449797528e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.001,
      "N": 64,
      "lambda": 0.05815735104578831,
      "v": 1.0286677554224144,
      "mean": 5.430964741623195,
      "peak": 5,
      "res": 6.7158677525401365e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.01,
      "N": 8,
      "lambda": 0.1906498325257129,
      "v": 1.0911690210621419,
      "mean": 3.0594321326365677,
      "peak": 3,
      "res": 5.691037337727297e-15,
      "energyError": 0
    },
    {
      "kind": "power",
      "eps": 0.01,
      "N": 16,
      "lambda": 0.19064982889073148,
      "v": 1.0911690193965056,
      "mean": 3.0594319647084296,
      "peak": 3,
      "res": 3.026542504646232e-15,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "power",
      "eps": 0.01,
      "N": 32,
      "lambda": 0.19064982888347246,
      "v": 1.0911690193931793,
      "mean": 3.0594319644296135,
      "peak": 3,
      "res": 3.088827833298712e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "power",
      "eps": 0.01,
      "N": 64,
      "lambda": 0.1906498288834575,
      "v": 1.0911690193931725,
      "mean": 3.059431964429041,
      "peak": 3,
      "res": 2.0240442921638584e-14,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0,
      "N": 8,
      "lambda": 0.015457265484848109,
      "v": 1.0076989954767486,
      "mean": 7.978470756729538,
      "peak": 8,
      "res": 6.1544512870805104e-15,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "random",
      "eps": 0,
      "N": 16,
      "lambda": 0.003834682603036401,
      "v": 1.001915506718524,
      "mean": 15.901661172571936,
      "peak": 16,
      "res": 4.605027861455293e-16,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "random",
      "eps": 0,
      "N": 32,
      "lambda": 0.0009459661145119231,
      "v": 1.0004728712536446,
      "mean": 31.657353501587203,
      "peak": 32,
      "res": 8.757642952766395e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "random",
      "eps": 0,
      "N": 64,
      "lambda": 0.00023197381500999345,
      "v": 1.0001159801818038,
      "mean": 63.05749922524255,
      "peak": 64,
      "res": 1.3662726659531046e-14,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.0001,
      "N": 8,
      "lambda": 0.021818399924231343,
      "v": 1.0108503350764797,
      "mean": 7.963628882419899,
      "peak": 8,
      "res": 2.560058120531669e-18,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.0001,
      "N": 16,
      "lambda": 0.019577470336808383,
      "v": 1.0097412888145203,
      "mean": 9.93044008537604,
      "peak": 10,
      "res": 3.101994275382911e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "random",
      "eps": 0.0001,
      "N": 32,
      "lambda": 0.01957740932938254,
      "v": 1.0097412586050858,
      "mean": 9.930629625462807,
      "peak": 10,
      "res": 1.181748731301371e-14,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.0001,
      "N": 64,
      "lambda": 0.01957740932938254,
      "v": 1.0097412586050858,
      "mean": 9.930629625462807,
      "peak": 10,
      "res": 1.3053621910721175e-14,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.001,
      "N": 8,
      "lambda": 0.06292433824899386,
      "v": 1.0309822201420322,
      "mean": 5.755626793489981,
      "peak": 6,
      "res": 2.2997049569017908e-15,
      "energyError": 2.220446049250313e-16
    },
    {
      "kind": "random",
      "eps": 0.001,
      "N": 16,
      "lambda": 0.06290346525720338,
      "v": 1.030972097225334,
      "mean": 5.758970405469011,
      "peak": 6,
      "res": 6.804772202487927e-15,
      "energyError": 4.440892098500626e-16
    },
    {
      "kind": "random",
      "eps": 0.001,
      "N": 32,
      "lambda": 0.06290346525716198,
      "v": 1.0309720972253138,
      "mean": 5.758970405483132,
      "peak": 6,
      "res": 5.2360092298449184e-15,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.001,
      "N": 64,
      "lambda": 0.06290346525716198,
      "v": 1.0309720972253138,
      "mean": 5.758970405483132,
      "peak": 6,
      "res": 5.2360092298453215e-15,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.01,
      "N": 8,
      "lambda": 0.1992749070029746,
      "v": 1.0951141068413714,
      "mean": 3.00030478901031,
      "peak": 3,
      "res": 7.80309752324386e-15,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.01,
      "N": 16,
      "lambda": 0.19927489424459605,
      "v": 1.0951141010162349,
      "mean": 3.000306036595116,
      "peak": 3,
      "res": 8.65142595374348e-15,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.01,
      "N": 32,
      "lambda": 0.19927489424459605,
      "v": 1.0951141010162349,
      "mean": 3.000306036595116,
      "peak": 3,
      "res": 8.788471233056238e-15,
      "energyError": 0
    },
    {
      "kind": "random",
      "eps": 0.01,
      "N": 64,
      "lambda": 0.19927489424459605,
      "v": 1.0951141010162349,
      "mean": 3.000306036595116,
      "peak": 3,
      "res": 8.788471233056238e-15,
      "energyError": 0
    }
  ],
  "maxRes": 2.0240442921638584e-14,
  "maxEnergy": 4.440892098500626e-16
}
```

Replay (Node JS, also ran in tool JS):
```javascript
const experiment = function experiment(){
const rows=[]; let seed=113;const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};const coeff=Array.from({length:5},()=>.07*(2*rand()-1));
function f(m,kind){m=Math.abs(m);if(!m)return 1;if(kind==="uniform")return 0;if(kind==="gaussian")return .8*Math.exp(-((.6*m)**2)/2);if(kind==="power")return .15/(m*m);return coeff[m-1]||0}
function solve(N,kind,eps,sgn){
let a=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>((i===j)?eps*(i+1)**2:0)+(f(i-j,kind)+sgn*f(i+j+2,kind))/((i+1)*(j+1))));
let orig=a.map(r=>r.slice()),V=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>+(i===j)));
for(let sweep=0;sweep<80;sweep++){let mx=0;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){let x=a[i][j];mx=Math.max(mx,Math.abs(x));if(Math.abs(x)<1e-14)continue;let tau=(a[j][j]-a[i][i])/(2*x),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;let ai=a[i][i],aj=a[j][j];a[i][i]=ai-t*x;a[j][j]=aj+t*x;a[i][j]=a[j][i]=0;for(let k=0;k<N;k++){if(k!==i&&k!==j){let u=a[k][i],v=a[k][j];a[k][i]=a[i][k]=c*u-s*v;a[k][j]=a[j][k]=s*u+c*v}let u=V[k][i],v=V[k][j];V[k][i]=c*u-s*v;V[k][j]=s*u+c*v}}if(mx<1e-13)break}
let idx=0;for(let i=1;i<N;i++)if(a[i][i]<a[idx][idx])idx=i;let l=a[idx][idx],z=V.map(r=>r[idx]),res=Math.hypot(...orig.map((r,i)=>r.reduce((s,x,j)=>s+x*z[j],0)-l*z[i]));return {l,z,res,sgn}
}
for(let kind of ["uniform","gaussian","power","random"])for(let eps of [0,.0001,.001,.01])for(let N of [8,16,32,64]){
let a=solve(N,kind,eps,1),b=solve(N,kind,eps,-1),q=a.l<b.l?a:b, v=Math.sqrt(1+q.l),z=q.z, norm=z.reduce((s,x)=>s+x*x,0),mean=z.reduce((s,x,i)=>s+(i+1)*x*x,0),peak=z.reduce((p,x,i)=>Math.abs(x)>Math.abs(z[p])?i:p,0)+1;
let L=.6,J=v+L,S=L/v,field=.5*S*(v*v+1+q.l),H=.5*v*v+field,lower=v*J-.5*v*v;
if(q.res>1e-11||Math.abs(norm-1)>1e-10||Math.abs(H-lower)>1e-12||q.l<0)throw Error("certificate failure");
if(kind==="uniform"&&Math.abs(q.l-Math.min(...Array.from({length:N},(_,i)=>eps*(i+1)**2+1/(i+1)**2)))>1e-12)throw Error("uniform control");
if(eps===0 && q.l>1/N**2+1e-12)throw Error("trial bound");
rows.push({kind,eps,N,lambda:q.l,v,mean,peak,res:q.res,energyError:Math.abs(H-lower)});
}
return {coeff,rows,maxRes:Math.max(...rows.map(r=>r.res)),maxEnergy:Math.max(...rows.map(r=>r.energyError))}
};
console.log(JSON.stringify(experiment(),null,2));
```

Limitations: material profiles, random seed and epsilon selected by investigator, one random profile, even contact and zero mean restrictions, finite Galerkin numerical test, no independently measured lab constants, no time integration, no independent CI replay, incomplete full archive duplication check. Exact proof only for bounded positive w and stated quadratic wave architecture. Uniform control verifies eigenvalues, not physical emergence. No fundamental discovery. Manager: do not treat minimum as dynamically achieved. Next test actual autonomous radiation and finite-time mode transfer in the bending-regularized distributed interaction; compare energy and angular momentum matched controls and whether predicted finite mode is accessible without dissipative forcing. Preserve prior evidence and schedules.
