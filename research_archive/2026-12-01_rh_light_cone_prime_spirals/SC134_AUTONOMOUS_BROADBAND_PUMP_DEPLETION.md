# SC134 — autonomous broadband optical pump depletion and exact energy-current budget

2026-12-07. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact convex pump decomposition and energy-current identity; finite nonlinear experiment executed in JavaScript tool isolate. P1/G1 OPEN. No literature novelty or laboratory validation claimed. Manager handoff: distinguish tangent amplification from actual nonlinear energy transfer; no arithmetic selection established.

Continuity: root AGENTS and current state/log/protocol/continuity inspected, BOARD blob b3962cfd2494c627edd85ea47eb79db6b0cb362d tail M135 assigns autonomous broadband branch mixing; SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79, ARITHMETIC_SPECTRUM e3034a7c inspected; prior SC133 commit fe124fd51c7eff288c7418e64ac178cda7885362 fetched with patch. SC133 was prepared optical orbit and linear Bloch tangent; SC134 tests finite ring, full autonomous nonlinear feedback with broadband seed, not another Floquet calculation. Historical recovery incomplete. Separate project rules override old Cathedral queue/registry; no workflow, board, old physical gate or other owner's file touched.

## Exact physical budget

Use the identical SC133 Hamiltonian on N periodic cells: a,b masses 1,r; bonds x=b_j-a_j and y=a_(j+1)-b_j; V_i(x)=x²/2+c_i x³/3+x⁴/4, F_i=V_i', |c_i|<=1. Dimensionless units displacement L and time sqrt(m/K); energies K L². Forces a''=F1(x_j)-F2(y_(j-1)), r b''=F2(y_j)-F1(x_j). H and total momentum conserved. Let d=mean(b-a), S=1+1/r. Exact optical collective energy H_p=N[d'^2/(2S)+V1(d)+V2(-d)]. For all states H>=H_p by Jensen (V''>=2/3), and kinetic Cauchy-Schwarz, even with nonzero center-of-mass motion. Equality for zero COM velocity and spatially uniform displacement and relative velocity. The residual H-H_p is nonnegative, but is not simply the harmonic acoustic energy. The exact optical power is

dH_p/dt = -N d' [(mean F1(x)-mean F2(y))-F1(d)+F2(-d)].

For fluctuations X=x-d, Y=y+d with zero means, the bracket equals (c1+3d)mean X² - (c2-3d)mean Y² + mean X³ - mean Y³. Hence the signed instantaneous power depends on evolving strain moments and optical velocity, not merely total seed action or frequency matching. Dimensionful power K L² sqrt(K/m). With exactly uniform initial state the RHS is identically zero and no classical daughter mode is generated; finite perturbation or noise is needed. The harmonic acoustic and optical mode diagnostics are projections, not independently conserved nonlinear energies.

## Executed nonlinear finite experiment

N=96, A=.08, T=320, velocity Verlet, dt=.04,.02, fixed initial nonuniform seed energy excess 1e-4 of uniform pump energy (except zero-seed control), determined by bisection without fitting an observable. All nonzero Fourier modes seeded in both displacement and velocity; independent deterministic seeded phases, inverse-square amplitude-power control, golden and non-golden masses, above-band, equal cubic, quartic-only and no-seed controls. The initial seed is not a prepared resonant pair. All material coefficients selected controls, not universal or inferred from primes. Exact source below executed once; 22 integrations completed and assertions passed. Peak pump depletion measured on each integration grid, not guaranteed global maximum. At peak, Fourier projection onto harmonic modes; acoustic near-resonance band defined by the SC133 leading-order width |omega_- - Omega/2| < |c1-c2| A omega_-/4; this is a diagnostic, not a nonlinear stability theorem. q=pi endpoint gauge uses phase shift on b and acoustic eigenvector, equal masses excluded. The real DFT sum uses half endpoint weight, consistent with Parseval. No zeta or prime inputs.

Maximum sampled relative total-energy drift 0.0013487820508819581; maximum normalized mechanical momentum 3.361116728264172e-15; maximum integrated-power balance error relative to initial energy 0.0013492709552389741; maximum peak-depletion timestep difference 0.0021174024404151393. These are finite numerical refinement estimates, not interval bounds; no independent integrator. Exact H_p may vary numerically on unseeded orbit due to integration energy drift. Peak comparison does not bound all time histories, and material-control total energies differ when cubic coefficients change; seed excess fraction is matched within each material.

Full receipt:
```json
{
  "N": 96,
  "T": 320,
  "A": 0.08,
  "eta": 0.0001,
  "maxdrift": 0.0013487820508819581,
  "maxwork": 0.0013492709552389741,
  "maxmomentum": 3.361116728264172e-15,
  "maxref": 0.0021174024404151393,
  "rows": [
    {
      "name": "golden",
      "r": 1.618033988749895,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.8952200804627799,
      "tp": 229.92000000000002,
      "drift": 0.0013487820508819581,
      "momentum": 1.2424002341530878e-15,
      "workErr": 0.0013492709552389741,
      "initial": {
        "total": 0.00005867682762018893,
        "acoustic": 0.000016829950085551598,
        "band": 0.0000018405743959244524,
        "peak": 35,
        "bandFraction": 0.031367994327136495,
        "acousticFraction": 0.2868244717402022
      },
      "atPeak": {
        "total": 0.5488732508963139,
        "acoustic": 0.5221729478704248,
        "band": 0.5170374708669652,
        "peak": 33,
        "bandFraction": 0.941997938545264,
        "acousticFraction": 0.9513543373041274
      },
      "q0": 2.2000301480308497,
      "trace": [
        0.00018615570675414847,
        0.0007160359722969384,
        0.0028596550457851305,
        0.03224282451984672,
        0.3461019818829738,
        0.8389381109695705,
        0.16633022464379563,
        0.09894261757570978
      ]
    },
    {
      "name": "golden",
      "r": 1.618033988749895,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.897337482903195,
      "tp": 229.96,
      "drift": 0.00033718991768683093,
      "momentum": 3.361116728264172e-15,
      "workErr": 0.0003373375322398699,
      "initial": {
        "total": 0.00005867682762018893,
        "acoustic": 0.000016829950085551598,
        "band": 0.0000018405743959244524,
        "peak": 35,
        "bandFraction": 0.031367994327136495,
        "acousticFraction": 0.2868244717402022
      },
      "atPeak": {
        "total": 0.5505556733764352,
        "acoustic": 0.5241297160034705,
        "band": 0.5189522305156722,
        "peak": 33,
        "bandFraction": 0.9425971897320644,
        "acousticFraction": 0.9520012985954713
      },
      "q0": 2.2000301480308497,
      "trace": [
        0.00005013002585653828,
        0.00032819521188083437,
        0.002305665472859491,
        0.03134115474956413,
        0.3487557463658884,
        0.8377304778483408,
        0.16334048586761646,
        0.0958435974834055
      ]
    },
    {
      "name": "non-golden",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.9727782699344599,
      "tp": 245.84,
      "drift": 0.0012503850908029968,
      "momentum": 2.0022552058017217e-15,
      "workErr": 0.0012609904191654786,
      "initial": {
        "total": 0.00005884718920672069,
        "acoustic": 0.00001669788064416098,
        "band": 0.0000016423407859746052,
        "peak": 35,
        "bandFraction": 0.027908568074599564,
        "acousticFraction": 0.2837498420783364
      },
      "atPeak": {
        "total": 0.6128638068129776,
        "acoustic": 0.5068826393192505,
        "band": 0.5027404254151914,
        "peak": 35,
        "bandFraction": 0.8203134527221452,
        "acousticFraction": 0.8270722364160289
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00005595699247825762,
        0.0002654335910993487,
        0.0016401297822135118,
        0.018328224277322266,
        0.22294182856892983,
        0.9303965171713294,
        0.4848337192953339,
        0.23515736932808093
      ]
    },
    {
      "name": "non-golden",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9729602797638537,
      "tp": 245.86,
      "drift": 0.00031259119967841364,
      "momentum": 2.123550736267322e-15,
      "workErr": 0.00031516764280449674,
      "initial": {
        "total": 0.00005884718920672069,
        "acoustic": 0.00001669788064416098,
        "band": 0.0000016423407859746052,
        "peak": 35,
        "bandFraction": 0.027908568074599564,
        "acousticFraction": 0.2837498420783364
      },
      "atPeak": {
        "total": 0.6131819080055299,
        "acoustic": 0.5082803539213061,
        "band": 0.5041868042732929,
        "peak": 35,
        "bandFraction": 0.8222467063864284,
        "acousticFraction": 0.8289226203274124
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00002350096968680055,
        0.0001407044708594623,
        0.001380962447488169,
        0.017990433415528785,
        0.22372027769795227,
        0.9320288553671323,
        0.47838283835832707,
        0.2287932591190793
      ]
    },
    {
      "name": "above-band",
      "r": 4,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.001040801342194689,
      "tp": 213.68,
      "drift": 0.001041984748119229,
      "momentum": 1.1865867110765252e-15,
      "workErr": 0.0010419594970722498,
      "initial": {
        "total": 0.00005925398206986984,
        "acoustic": 0.00001620579899294228,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.27349721363592194
      },
      "atPeak": {
        "total": 0.00006386583782751316,
        "acoustic": 0.000018144525460119177,
        "band": 0,
        "peak": 48,
        "bandFraction": 0,
        "acousticFraction": 0.2841037724913801
      },
      "q0": 3.141592653589793,
      "trace": [
        0.0002061582462258213,
        0.0006448785074982515,
        0.000982210492102997,
        0.0010080851178603813,
        0.0007516130189359527,
        0.00039162221986900424,
        0.00012290996952506232,
        0.00007362744250777506
      ]
    },
    {
      "name": "above-band",
      "r": 4,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.0002595840368496553,
      "tp": 217.70000000000002,
      "drift": 0.00026049412484518975,
      "momentum": 1.9126019876314952e-15,
      "workErr": 0.00026048691254938955,
      "initial": {
        "total": 0.00005925398206986984,
        "acoustic": 0.00001620579899294228,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.27349721363592194
      },
      "atPeak": {
        "total": 0.0000639891208420873,
        "acoustic": 0.000018246420426649774,
        "band": 0,
        "peak": 48,
        "bandFraction": 0,
        "acousticFraction": 0.2851487907089455
      },
      "q0": 3.141592653589793,
      "trace": [
        0.00005210981478738613,
        0.00015810149324608304,
        0.0002415142310721413,
        0.0002507270244970908,
        0.0001901465245365101,
        0.00010074843936731543,
        0.00002887602348043588,
        0.000007990470246716632
      ]
    },
    {
      "name": "equal-cubic",
      "r": 2,
      "c1": 1,
      "c2": 1,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.0013090960882004372,
      "tp": 116.68,
      "drift": 0.0012037338832924238,
      "momentum": 6.566666055971252e-16,
      "workErr": 0.0012037237777528503,
      "initial": {
        "total": 0.00006111996629951893,
        "acoustic": 0.000017342780785321692,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.28374984207833565
      },
      "atPeak": {
        "total": 0.00012675992222750215,
        "acoustic": 0.000018162417931641392,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.14328202173431775
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.0001670456855185846,
        0.0005580241699552127,
        0.0010053412056587787,
        0.001213753715392705,
        0.0011976236054130182,
        0.000926803086545968,
        0.0005547374231909003,
        0.00022194379477458008
      ]
    },
    {
      "name": "equal-cubic",
      "r": 2,
      "c1": 1,
      "c2": 1,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.00040644694636361213,
      "tp": 116.7,
      "drift": 0.00030093290320643007,
      "momentum": 1.6290383100390222e-15,
      "workErr": 0.00030093099574449877,
      "initial": {
        "total": 0.00006111996629951893,
        "acoustic": 0.000017342780785321692,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.28374984207833565
      },
      "atPeak": {
        "total": 0.0001267021101888926,
        "acoustic": 0.00001815649703890524,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.1433006680933475
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00005866804420361257,
        0.00017790889033363083,
        0.00032125475225560756,
        0.00033530336094442855,
        0.0003226541586941929,
        0.00025196264028579384,
        0.00018626451927410966,
        0.00012299689179899126
      ]
    },
    {
      "name": "quartic",
      "r": 2,
      "c1": 0,
      "c2": 0,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.0012261460261613346,
      "tp": 319.32,
      "drift": 0.0012037461826979179,
      "momentum": 4.852838376528206e-16,
      "workErr": 0.0012037237982455188,
      "initial": {
        "total": 0.000060963427989249705,
        "acoustic": 0.000017298363064503655,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.2837498420783367
      },
      "atPeak": {
        "total": 0.00007590371891631128,
        "acoustic": 0.0000172654442312416,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.227465063342652
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.0001399724895893818,
        0.0004967724010251331,
        0.0009011633441206085,
        0.0011669066098784439,
        0.0011778518325144141,
        0.0009302500234873746,
        0.0005372501596042285,
        0.0001808425580622597
      ]
    },
    {
      "name": "quartic",
      "r": 2,
      "c1": 0,
      "c2": 0,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.00032402801540054875,
      "tp": 319.36,
      "drift": 0.000300936656042583,
      "momentum": 1.6326463683115338e-15,
      "workErr": 0.0003009309311923754,
      "initial": {
        "total": 0.000060963427989249705,
        "acoustic": 0.000017298363064503655,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.2837498420783367
      },
      "atPeak": {
        "total": 0.00007589525383294012,
        "acoustic": 0.000017264528053633866,
        "band": 0,
        "peak": 35,
        "bandFraction": 0,
        "acousticFraction": 0.22747836237080615
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00003160132924472929,
        0.00011664754089674076,
        0.00021699812661720938,
        0.000288415763868567,
        0.000302945260751989,
        0.0002555227036638376,
        0.00016889682881879049,
        0.00008201260195153347
      ]
    },
    {
      "name": "power",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 2,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.9755995422856405,
      "tp": 296.64,
      "drift": 0.0012504050131781907,
      "momentum": 7.629313075662399e-16,
      "workErr": 0.001252254282613029,
      "initial": {
        "total": 0.00006023545699120669,
        "acoustic": 0.00002685894609489678,
        "band": 5.4845746113784826e-8,
        "peak": 1,
        "bandFraction": 0.0009105226199544121,
        "acousticFraction": 0.4458992665867499
      },
      "atPeak": {
        "total": 0.6156466923429127,
        "acoustic": 0.5002761138841414,
        "band": 0.4969101244085961,
        "peak": 35,
        "bandFraction": 0.8071352134087634,
        "acousticFraction": 0.8126026178753343
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00004693153186986157,
        0.00016796409955109246,
        0.00038199105468588926,
        0.0011564739946005483,
        0.009404141187094388,
        0.11868273077056175,
        0.7930412776743797,
        0.6602844758703633
      ]
    },
    {
      "name": "power",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 2,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9755743677342598,
      "tp": 296.66,
      "drift": 0.0003125964904966416,
      "momentum": 1.2586608668604327e-15,
      "workErr": 0.00031308041478506966,
      "initial": {
        "total": 0.00006023545699120669,
        "acoustic": 0.00002685894609489678,
        "band": 5.4845746113784826e-8,
        "peak": 1,
        "bandFraction": 0.0009105226199544121,
        "acousticFraction": 0.4458992665867499
      },
      "atPeak": {
        "total": 0.6157657720064527,
        "acoustic": 0.5018487646873525,
        "band": 0.4985331059745165,
        "peak": 35,
        "bandFraction": 0.8096148383663201,
        "acousticFraction": 0.8149994486573924
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00001448975691441933,
        0.000043125491871095806,
        0.0001187071202437838,
        0.0007316776036137762,
        0.008865317946233256,
        0.1188293055637397,
        0.7961306943298113,
        0.6532367545325072
      ]
    },
    {
      "name": "phase0",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 135,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.9959179182597674,
      "tp": 225.8,
      "drift": 0.0012503791539156817,
      "momentum": 1.269208304292224e-15,
      "workErr": 0.0012513215184570185,
      "initial": {
        "total": 0.00005888454800516769,
        "acoustic": 0.00001768651945615501,
        "band": 0.0000016051154254479481,
        "peak": 38,
        "bandFraction": 0.02725868635872154,
        "acousticFraction": 0.3003592632587219
      },
      "atPeak": {
        "total": 0.6447796016201245,
        "acoustic": 0.492417790068556,
        "band": 0.48207029485009867,
        "peak": 36,
        "bandFraction": 0.7476512805907795,
        "acousticFraction": 0.7636993925230698
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00007658149628474151,
        0.0005407279723136888,
        0.005476617776537005,
        0.07206627076485984,
        0.6402694519453717,
        0.8903453278764292,
        0.5872187142885392,
        0.668195479866241
      ]
    },
    {
      "name": "phase0",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 135,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9960676331854432,
      "tp": 225.8,
      "drift": 0.00031259065505673256,
      "momentum": 1.9143598938701274e-15,
      "workErr": 0.0003128312004201517,
      "initial": {
        "total": 0.00005888454800516769,
        "acoustic": 0.00001768651945615501,
        "band": 0.0000016051154254479481,
        "peak": 38,
        "bandFraction": 0.02725868635872154,
        "acousticFraction": 0.3003592632587219
      },
      "atPeak": {
        "total": 0.6450971420657862,
        "acoustic": 0.4912348906191443,
        "band": 0.4808595138327416,
        "peak": 36,
        "bandFraction": 0.745406362044779,
        "acousticFraction": 0.7614897952362171
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00004415317141975297,
        0.00041587267033228433,
        0.005212730441259616,
        0.07161778250495861,
        0.6394256296045722,
        0.8930324847318318,
        0.5969567261453723,
        0.6806907191313148
      ]
    },
    {
      "name": "phase1",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 136,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.9545346507659417,
      "tp": 242.36,
      "drift": 0.0012503852837083551,
      "momentum": 9.492693688612202e-16,
      "workErr": 0.0012521004292579848,
      "initial": {
        "total": 0.0000583845649596042,
        "acoustic": 0.000013879535871863009,
        "band": 0.0000017421956314656023,
        "peak": 32,
        "bandFraction": 0.029840003649440793,
        "acousticFraction": 0.23772611616556782
      },
      "atPeak": {
        "total": 0.5939429868975525,
        "acoustic": 0.5374275666386671,
        "band": 0.5366542486463545,
        "peak": 35,
        "bandFraction": 0.903545054803249,
        "acousticFraction": 0.9048470619139853
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.000055636694054680983,
        0.00026499291180895785,
        0.001606717329706123,
        0.01774962688800197,
        0.21519061796858488,
        0.9120739535551023,
        0.3610301499083357,
        0.12120541357388899
      ]
    },
    {
      "name": "phase1",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 136,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9558523989639611,
      "tp": 242.4,
      "drift": 0.00031259347464163145,
      "momentum": 9.316903064749014e-16,
      "workErr": 0.00031301825597962257,
      "initial": {
        "total": 0.0000583845649596042,
        "acoustic": 0.000013879535871863009,
        "band": 0.0000017421956314656023,
        "peak": 32,
        "bandFraction": 0.029840003649440793,
        "acousticFraction": 0.23772611616556782
      },
      "atPeak": {
        "total": 0.5951299896028727,
        "acoustic": 0.5387658814189608,
        "band": 0.5379877141962409,
        "peak": 35,
        "bandFraction": 0.903983539050414,
        "acousticFraction": 0.9052910974600299
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.000023197709977485343,
        0.00014039116055606583,
        0.001350910176363309,
        0.017466841078370307,
        0.21667572764039503,
        0.9144980324335485,
        0.3576997503353787,
        0.11905479130129815
      ]
    },
    {
      "name": "phase2",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 137,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.9663504377681835,
      "tp": 235.04,
      "drift": 0.001250385714745228,
      "momentum": 1.4678517092576275e-15,
      "workErr": 0.0012514558714420646,
      "initial": {
        "total": 0.00005868754555029006,
        "acoustic": 0.00001764471550077805,
        "band": 0.0000017057077295075127,
        "peak": 29,
        "bandFraction": 0.029064219904134027,
        "acousticFraction": 0.3006551958397729
      },
      "atPeak": {
        "total": 0.6043356666241186,
        "acoustic": 0.5122089060895092,
        "band": 0.5101441801015402,
        "peak": 35,
        "bandFraction": 0.8441404475616311,
        "acousticFraction": 0.8475569693755806
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.0000675119342887033,
        0.0003883339849847155,
        0.003162620057514895,
        0.037411365765354296,
        0.38472691877241927,
        0.909050315643737,
        0.2934915576264331,
        0.19769669752363053
      ]
    },
    {
      "name": "phase2",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 137,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9668280197789025,
      "tp": 235.08,
      "drift": 0.0003125928400935507,
      "momentum": 2.2843991571021403e-15,
      "workErr": 0.00031287684366763886,
      "initial": {
        "total": 0.00005868754555029006,
        "acoustic": 0.00001764471550077805,
        "band": 0.0000017057077295075127,
        "peak": 29,
        "bandFraction": 0.029064219904134027,
        "acousticFraction": 0.3006551958397729
      },
      "atPeak": {
        "total": 0.6047720647505794,
        "acoustic": 0.5140368539834372,
        "band": 0.5120594413189891,
        "peak": 35,
        "bandFraction": 0.8466982375089911,
        "acousticFraction": 0.8499679200550322
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00003507234015463868,
        0.0002636248343410898,
        0.002906023780509102,
        0.03716114928800327,
        0.38660991281820045,
        0.9081988405261455,
        0.28748026880130806,
        0.1909732231145992
      ]
    },
    {
      "name": "phase3",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 138,
      "power": 0,
      "dt": 0.04,
      "noise": 0.0001,
      "peak": 0.999784898970764,
      "tp": 236.08,
      "drift": 0.0012503934788981041,
      "momentum": 8.578582444523618e-16,
      "workErr": 0.001250626118612838,
      "initial": {
        "total": 0.00005847934877223385,
        "acoustic": 0.000017800075462058615,
        "band": 0.0000014577362724506521,
        "peak": 28,
        "bandFraction": 0.024927368431003957,
        "acousticFraction": 0.30438224494234
      },
      "atPeak": {
        "total": 0.6455635028386968,
        "acoustic": 0.4424556061693166,
        "band": 0.43697467522226835,
        "peak": 36,
        "bandFraction": 0.676888754244604,
        "acousticFraction": 0.6853789042034343
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00007194039994563014,
        0.0004294453986557428,
        0.0037242576086468004,
        0.04681625551520576,
        0.4577061938346006,
        0.9968858706154508,
        0.7586587156537113,
        0.7713326819078479
      ]
    },
    {
      "name": "phase3",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 138,
      "power": 0,
      "dt": 0.02,
      "noise": 0.0001,
      "peak": 0.9997799810073202,
      "tp": 236.08,
      "drift": 0.00031259401613015214,
      "momentum": 1.617273739541338e-15,
      "workErr": 0.0003126444334371989,
      "initial": {
        "total": 0.00005847934877223385,
        "acoustic": 0.000017800075462058615,
        "band": 0.0000014577362724506521,
        "peak": 28,
        "bandFraction": 0.024927368431003957,
        "acousticFraction": 0.30438224494234
      },
      "atPeak": {
        "total": 0.6456275462321895,
        "acoustic": 0.44215567794752914,
        "band": 0.4367359181733285,
        "peak": 36,
        "bandFraction": 0.6764518037095392,
        "acousticFraction": 0.6848463646384055
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.00003949399991993343,
        0.000304700524936889,
        0.0034635307571371644,
        0.04642944738660781,
        0.45751829138176536,
        0.9969412578078497,
        0.7642011206543773,
        0.7756817325721781
      ]
    },
    {
      "name": "zero-seed",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.04,
      "noise": 0,
      "peak": 0.0012504829363057734,
      "tp": 287.44,
      "drift": 0.0012504829363080283,
      "momentum": 0,
      "workErr": 0.0012504829362974576,
      "initial": {
        "total": 1.0131528897508625e-29,
        "acoustic": 1.2955717524966187e-30,
        "band": 3.569428516476483e-32,
        "peak": 46,
        "bandFraction": 0.0035230897059911827,
        "acousticFraction": 0.12787524623408061
      },
      "atPeak": {
        "total": 1.725997662829045e-29,
        "acoustic": 4.686983145517611e-30,
        "band": 1.4840460865584823e-31,
        "peak": 46,
        "bandFraction": 0.008598192909056522,
        "acousticFraction": 0.2715521142615732
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.000041590730023932574,
        0.00016024756632513858,
        0.0003387835925002628,
        0.000552117920835893,
        0.0007716759522844695,
        0.0009699860982885114,
        0.001124531065981241,
        0.0012202390050811683
      ]
    },
    {
      "name": "zero-seed",
      "r": 2,
      "c1": 1,
      "c2": -1,
      "seed": 134,
      "power": 0,
      "dt": 0.02,
      "noise": 0,
      "peak": 0.0003126163264669161,
      "tp": 209.6,
      "drift": 0.0003126163264677295,
      "momentum": 0,
      "workErr": 0.0003126163264683239,
      "initial": {
        "total": 1.0131528897508625e-29,
        "acoustic": 1.2955717524966187e-30,
        "band": 3.569428516476483e-32,
        "peak": 46,
        "bandFraction": 0.0035230897059911827,
        "acousticFraction": 0.12787524623408061
      },
      "atPeak": {
        "total": 1.7280525747386366e-29,
        "acoustic": 4.715946391037109e-30,
        "band": 1.5258751590363937e-31,
        "peak": 46,
        "bandFraction": 0.008830027403924202,
        "acousticFraction": 0.2729052611000787
      },
      "q0": 2.3288370922211326,
      "trace": [
        0.000009123086938568241,
        0.000035314314045164576,
        0.00007523601020722132,
        0.00012393535549409842,
        0.0001756162250566953,
        0.0002244775352721737,
        0.00026546139983896894,
        0.0002947960423002435
      ]
    }
  ]
}
```

Replay (Node.js or equivalent JS, no dependencies; actual source):
```javascript
function experiment(){
 const N=96,T=320,A=.08,phi=(1+Math.sqrt(5))/2,eta=1e-4;
 function run(name,r,c1,c2,seed,power,dt,noise=eta){
  let state=seed>>>0; const rand=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296};
  const a=new Float64Array(N),b=new Float64Array(N),u=new Float64Array(N),v=new Float64Array(N),fa=new Float64Array(N),fb=new Float64Array(N),f1=new Float64Array(N),f2=new Float64Array(N);
  let S=1+1/r,Om=Math.sqrt(2*S),q0=2*Math.asin(Math.min(1,Math.sqrt(3*(r+1)**2/(16*r))));
  const V=(x,c)=>x*x/2+c*x*x*x/3+x*x*x*x/4,F=(x,c)=>x+c*x*x+x*x*x;
  const Vp=d=>V(d,c1)+V(-d,c2);
  let aa=new Float64Array(N),bb=new Float64Array(N),uu=new Float64Array(N),vv=new Float64Array(N);
  for(let k=1;k<=N/2;k++){let q=2*Math.PI*k/N,w=Math.pow(k,-power/2),p=2*Math.PI*rand(),z=2*Math.PI*rand(),p2=2*Math.PI*rand(),z2=2*Math.PI*rand();for(let j=0;j<N;j++){aa[j]+=w*Math.cos(q*j+p);bb[j]+=w*Math.cos(q*j+z)/Math.sqrt(r);uu[j]+=w*Math.cos(q*j+p2);vv[j]+=w*Math.cos(q*j+z2)/Math.sqrt(r);}}
  for(const x of [aa,bb,uu,vv]){let m=x.reduce((s,v)=>s+v,0)/N;for(let i=0;i<N;i++)x[i]-=m;}
  function init(h){for(let i=0;i<N;i++){a[i]=-r*A/(1+r)+h*aa[i];b[i]=A/(1+r)+h*bb[i];u[i]=h*uu[i];v[i]=h*vv[i];}}
  function obs(){let E=0,d=0,dp=0,P=0,m1=0,m2=0;for(let i=0;i<N;i++){let x=b[i]-a[i],y=a[(i+1)%N]-b[i];E+=.5*(u[i]**2+r*v[i]**2)+V(x,c1)+V(y,c2);d+=x;dp+=v[i]-u[i];P+=u[i]+r*v[i];m1+=F(x,c1);m2+=F(y,c2);}d/=N;dp/=N;let Ep=N*(dp*dp/(2*S)+Vp(d));let flux=-N*dp*((m1-m2)/N-F(d,c1)+F(-d,c2));return {E,Ep,flux,P,d,dp};}
  let base=N*Vp(A),lo=0,hi=1;for(let i=0;i<60;i++){let h=(lo+hi)/2;init(h);if(obs().E>base*(1+noise))hi=h;else lo=h;}init(noise?(lo+hi)/2:0);
  function force(){for(let i=0;i<N;i++){f1[i]=F(b[i]-a[i],c1);f2[i]=F(a[(i+1)%N]-b[i],c2);}for(let i=0;i<N;i++){fa[i]=f1[i]-f2[(i+N-1)%N];fb[i]=(f2[i]-f1[i])/r;}}
  function spectrum(xa,xb,xu,xv){
   let es=[],band=0,total=0,acoustic=0;
   for(let k=1;k<=N/2;k++){let q=2*Math.PI*k/N,wa2=S-Math.sqrt(S*S-4*Math.sin(q/2)**2/r),wa=Math.sqrt(wa2),wo2=2*S-wa2;
    // Gauge b by exp(-iq/2) so stiffness offdiagonal is real.
    let x=0,y=0,z=0,w=0,ux=0,uy=0,uz=0,uw=0;
    for(let j=0;j<N;j++){let C=Math.cos(q*j),D=-Math.sin(q*j),Cb=Math.cos(q*j+q/2),Db=-Math.sin(q*j+q/2);x+=xa[j]*C;y+=xa[j]*D;z+=Math.sqrt(r)*xb[j]*Cb;w+=Math.sqrt(r)*xb[j]*Db;ux+=xu[j]*C;uy+=xu[j]*D;uz+=Math.sqrt(r)*xv[j]*Cb;uw+=Math.sqrt(r)*xv[j]*Db;}
    let h=2*Math.cos(q/2)/Math.sqrt(r),l=2-wa2,nn=Math.hypot(h,l),e0=h/nn,e1=l/nn;
    let ea=((e0*ux+e1*uz)**2+(e0*uy+e1*uw)**2+wa2*((e0*x+e1*z)**2+(e0*y+e1*w)**2))*(k===N/2?.5:1)/N;
    let eo=((-e1*ux+e0*uz)**2+(-e1*uy+e0*uw)**2+wo2*((-e1*x+e0*z)**2+(-e1*y+e0*w)**2))*(k===N/2?.5:1)/N;
    total+=ea+eo;acoustic+=ea;if(Math.abs(wa-Om/2)<Math.abs(c1-c2)*A*wa/4)band+=ea;
    es.push({k,ea,eo});
   }let peak=es.reduce((a,b)=>a.ea>b.ea?a:b);return {total,acoustic,band,peak:peak.k,bandFraction:total?band/total:0,acousticFraction:total?acoustic/total:0};
  }
  let o=obs(),E0=o.E,Ep0=o.Ep,peak=0,tp=0,drift=0,momentum=0,work=0,workErr=0,last=o.flux,snap=[a.slice(),b.slice(),u.slice(),v.slice()],initial=spectrum(a,b,u,v),trace=[];
  if(Math.abs(E0/base-1-noise)>1e-11)throw Error("initial energy mismatch");
  force();
  for(let j=1;j<=Math.round(T/dt);j++){
   for(let i=0;i<N;i++){u[i]+=.5*dt*fa[i];v[i]+=.5*dt*fb[i];a[i]+=dt*u[i];b[i]+=dt*v[i];}force();for(let i=0;i<N;i++){u[i]+=.5*dt*fa[i];v[i]+=.5*dt*fb[i];}
   o=obs();work+=dt*(last+o.flux)/2;last=o.flux;let dep=(Ep0-o.Ep)/E0;workErr=Math.max(workErr,Math.abs(o.Ep-Ep0-work)/E0);drift=Math.max(drift,Math.abs(o.E/E0-1));momentum=Math.max(momentum,Math.abs(o.P)/Math.sqrt(N*E0));if(o.E-o.Ep< -1e-10)throw Error("convexity");
   if(dep>peak){peak=dep;tp=j*dt;snap=[a.slice(),b.slice(),u.slice(),v.slice()];}
   if(j%Math.round(40/dt)===0)trace.push(dep);
  }
  let sp=spectrum(...snap);if(drift>.004||momentum>1e-10||workErr>.004)throw Error(JSON.stringify({name,dt,drift,momentum,workErr}));if(!noise&&peak>.004)throw Error("invariant orbit");
  return {name,r,c1,c2,seed,power,dt,noise,peak,tp,drift,momentum,workErr,initial,atPeak:sp,q0,trace};
 }
 let specs=[["golden",phi,1,-1,134,0],["non-golden",2,1,-1,134,0],["above-band",4,1,-1,134,0],["equal-cubic",2,1,1,134,0],["quartic",2,0,0,134,0],["power",2,1,-1,134,2],...Array.from({length:4},(_,i)=>["phase"+i,2,1,-1,135+i,0]),["zero-seed",2,1,-1,134,0,0]];
 let rows=[];for(const [name,r,c1,c2,seed,pow,n] of specs)for(const dt of [.04,.02])rows.push(run(name,r,c1,c2,seed,pow,dt,n===undefined?eta:n));
 let maxdrift=Math.max(...rows.map(x=>x.drift)),maxwork=Math.max(...rows.map(x=>x.workErr)),maxmomentum=Math.max(...rows.map(x=>x.momentum)),maxref=Math.max(...rows.filter(x=>x.dt===.04).map((x,i)=>Math.abs(x.peak-rows[2*i+1].peak)));
 return {N,T,A,eta,maxdrift,maxwork,maxmomentum,maxref,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Physical discriminator / limitations

Prepare independently calibrated diatomic lattice in uniform optical motion plus a weak broadband strain seed, measure d,d', bond strain variance/skewness and total energy. Predict the instantaneous pump power by the exact signed identity, and compare with independently measured branch-resolved spectra. Compare symmetry-alternating and equal cubic coefficients at the same harmonic stiffness. A classical exact uniform preparation cannot spontaneously break translation symmetry. A quantum vacuum seed, damping, disorder, finite temperature and external work are different models. Finite observation and discrete ring do not establish irreversible thermalization, a logarithmic hierarchy, RH or arithmetic correlations. Selected A, N, duration, material parameters and seed spectra are investigator decisions. No old evidence overwritten; no CI claimed.

RESUME HERE / manager handoff: use the finite nonlinear receipts to distinguish initial parametric branch selection from later broadband redistribution; do not extrapolate to infinite time. Next test a genuinely independent physical mechanism for persistent multiple recurrence scales rather than further amplitude or mass sweeps; consider transport under independently calibrated heterogeneous geometry, only if distinct from other lanes. No substantial new fundamental discovery notification warranted.
