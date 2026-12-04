# P-U65 — vortex similarity, logarithmic winding and core cutoff
2026-12-04. P1 OPEN; independent physics lane. Exact scoped identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical model only. Read AGENTS, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol and continuity 61459cf, manager BOARD ad7652bf (M72), U64 commit 01ef3e30. Latest Cathedral CI summary at read was PASS 47393101569 for 39f9cf5, not a replay of this note. U62–64 screened vortex persistence did not exceed local/free controls; retire that specific mechanism. Board describes previous dipole logarithmic energy, vortex phase and shape studies; full older archive code not replayed. Follow U64's next collision/fragmentation scale question rather than repeat persistence. This is a change of model to idealized planar point vortices, not another screened-wave run or a new Cathedral operator. No prior files, gates, queue, or schedules modified. No RH proof or universal physical claim. Manager handoff here.

## Physical hypothesis and prediction
Can autonomous vortex contraction create logarithmic winding with an independently selected golden pitch, and can a physical core produce a finite scale hierarchy rather than singular collapse? Test the standard conservative point-vortex model with softened log interaction. No prime, zeta or golden data enter the dynamics. Choose circulation units Gamma0, length l0, time l0^2/Gamma0, energy per unit density Gamma0^2. Dimensionless circulations (1,1,-1/2), core epsilon in units l0, planar velocities
v_i = sum_(j != i) Gamma_j J(r_i-r_j)/(2 pi (|r_i-r_j|^2+epsilon^2)),
where J rotates +90 degrees. Hamiltonian H = -sum_(i<j) Gamma_i Gamma_j log(d_ij^2+epsilon^2)/(4 pi), with velocity -J grad_i H/Gamma_i; translation and rotation symmetry conserve weighted centroid and weighted second moment. In particular I=d12^2-(d13^2+d23^2)/2 is constant, since I=(sum Gamma) sum Gamma_i|r_i|^2-|sum Gamma_i r_i|^2. This is an incompressible instantaneous-interaction idealization, not a finite-speed wave field.

Initially r1=(-1/2,0), r2=(1/2,0), r3=(x,y), y=sqrt(3/4-x^2), 0<x<sqrt(3/4). These intentionally prepared shapes satisfy I=0, which is necessary for all three distances to collapse, not a generic attractor. In rotating coordinates normalized by r=d12, the third point is (X,Y) with X^2+Y^2=3/4 from I=0. Then d13^2=r^2(1+X) and d23^2=r^2(1-X). Energy conservation implies |X|r^2/(r^2+epsilon^2)=C=|x|/(1+epsilon^2). Indeed H=log(1-C^2)/(8 pi). For zero core, X^2 fixed and nondegenerate orientation cannot change before collapse, so shape is similar for all r>0. Direct relative-velocity calculation yields dr/dt=a/r, dtheta/dt=b/r^2 with a=-xy/(2 pi(1-x^2)), b=(3-2x^2)/(4 pi(1-x^2)). Thus r^2=1+2at, collapse time -1/(2a), theta=(b/a) log r. This produces a true physical logarithmic spiral of the relative separation without imposing spiral coordinates in the equations. The pitch b/a is continuous in initial shape, NOT selected by dynamics; the standard golden spiral has absolute dtheta/dlog r=pi/(2 log phi), compared only after simulation. The corresponding temporal rotation has logarithmic chirp theta=(b/2a)log(1-t/tc), not a stationary spectrum or discrete scaling. Golden pitch proximity at one prepared shape is not evidence for selection.

For epsilon>0, |X|<=sqrt(3/4) from the shape constraint. The same conservation law now yields exact positive lower bound
r_min >= epsilon sqrt(C/(sqrt(3/4)-C)).
Equality requires collinearity, and the simulations below approach the bound then reexpand. This is a core-dependent geometric cutoff, not a proof that every allowed trajectory reaches equality. For nonzero I, simultaneous three-distance collapse is impossible: |I| <= 2 max(d_ij)^2. Physical test: independently measure circulations, initial triangle and calibrated softened kernel, then measure winding vs log separation and closest approach as core size changes. No fit needed. Generic shape perturbations are a control for the specially prepared I=0 sector. This model has fixed vortex count and cannot describe annihilation/fragmentation or compressible radiation; it is a diagnostic for whether similarity alone selects a unique logarithmic pitch, not an actual fluid-core collision model. Real finite cores can deform; this specific smoothing is investigator-selected.

## Executed numerical receipt
40 integrations twice in JS sandbox, adaptive RK4 with step h*(min squared distance + epsilon^2) limited to observation end. Four different similarity shapes, zero plus three nonzero cores, two step factors, and eight seeded off-I controls with +/-10% initial y perturbation. No physical measurements imported. Zero-core runs stop at r<=.02 before singularity; nonzero-core runs to twice ideal collapse time (also used as a comparison window for off-I controls). ExpectedPitch on off-I rows is only the unperturbed reference, not a predicted actual pitch. Numerical invariant errors are sampled absolute errors in dimensionless units, not rigorous enclosures. No CI registration/replay.

Measured pitches -8.66350610, -4.36132852, -2.89666499, -3.24124695, matching independently derived predictions. Golden magnitude 3.26425130. Max relative pitch discrepancy 1.6601109376068734e-10; max ideal time discrepancy 1.3564687151301769e-9; max relative regularized minimum discrepancy 2.648892032386385e-7; max sampled invariant discrepancy 3.045980134785964e-12. For epsilon=.02 the four minimum separations were .01095687, .01852225, .03466461, .06943575. Off-I controls at same core had minima .34387 to .73626. All assertion checks executed twice, no failures. Neither a golden preference, prime-log frequency hierarchy, nor RH evidence follows. No generic power-law dynamical control beyond the algebraic r~sqrt(tc-t) prediction and off-I shape controls; no matched-energy randomized ensemble, no 3D wave simulation or direct RH/golden tunnel coupling. No literature novelty claim: ideal vortex similarity is established physics; softened bound is a model-specific deduction.

## Full receipts
```json
{
  "gold": 3.2642513026364965,
  "integrations": 40,
  "mx": {
    "pitch": 1.6601109376068734e-10,
    "time": 1.3564687151301769e-9,
    "core": 2.648892032386385e-7,
    "inv": 3.045980134785964e-12
  },
  "rows": [
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0,
      "h": 0.04,
      "steps": 4372,
      "t": 17.889090557385195,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.019995430320028415,
      "finalR": 0.019995430320028415,
      "atmin": 17.889090557385195,
      "phiAtMin": 33.89381488276712,
      "maxErr": [
        3.774758283725532e-15,
        7.319665706884138e-15,
        2.1371793224034263e-15,
        4.052314039881821e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -8.663506103376891,
      "expectedPitch": -8.663506104815129,
      "timeError": 1.3564687151301769e-9,
      "stop": true
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0,
      "h": 0.02,
      "steps": 8748,
      "t": 17.889091109009176,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.0199946613136371,
      "finalR": 0.0199946613136371,
      "atmin": 17.889091109009176,
      "phiAtMin": 33.89414808482584,
      "maxErr": [
        2.886579864025407e-15,
        4.37627364902049e-15,
        1.2628786905111156e-15,
        2.7755575615628914e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -8.663506104640721,
      "expectedPitch": -8.663506104815129,
      "timeError": 8.922285132939578e-11,
      "stop": true
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.02,
      "h": 0.04,
      "steps": 11104,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.010956876068362084,
      "finalR": 0.9954083853709697,
      "atmin": 17.978290302587663,
      "phiAtMin": 43.689391195188755,
      "maxErr": [
        5.581158365325356e-14,
        1.1771072398053528e-12,
        2.0816681711721685e-15,
        3.83026943495679e-15
      ],
      "pred": 0.010956874416247054,
      "ratio": 1.000000150783423,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.02,
      "h": 0.02,
      "steps": 22207,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.010956874534847994,
      "finalR": 0.9954083853089571,
      "atmin": 17.97830043373209,
      "phiAtMin": 43.69453589369934,
      "maxErr": [
        3.774758283725532e-15,
        7.248520360325639e-14,
        2.0261570199409107e-15,
        4.385380947269368e-15
      ],
      "pred": 0.010956874416247054,
      "ratio": 1.0000000108243405,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.05,
      "h": 0.04,
      "steps": 9049,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.027354883765698813,
      "finalR": 0.9759754219085047,
      "atmin": 18.323292207641046,
      "phiAtMin": 35.83664828563151,
      "maxErr": [
        2.4307986179472607e-13,
        1.1629926622430675e-12,
        1.915134717478395e-15,
        3.0531133177191805e-15
      ],
      "pred": 0.027354883177967866,
      "ratio": 1.0000000214854123,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.05,
      "h": 0.02,
      "steps": 18097,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.027354884242034142,
      "finalR": 0.9759754218371044,
      "atmin": 18.323299105956302,
      "phiAtMin": 35.83720898567746,
      "maxErr": [
        1.638619795407692e-14,
        6.71958148845686e-14,
        1.6930901125533637e-15,
        2.4980018054066022e-15
      ],
      "pred": 0.027354883177967866,
      "ratio": 1.000000038898586,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.1,
      "h": 0.04,
      "steps": 7477,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.05444578441786975,
      "finalR": 0.9169545755048054,
      "atmin": 19.351905035270228,
      "phiAtMin": 30.066945148629653,
      "maxErr": [
        6.323136458874501e-13,
        1.1194046991430673e-12,
        8.604228440844963e-16,
        3.608224830031759e-15
      ],
      "pred": 0.05444578435771574,
      "ratio": 1.0000000011048422,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.2,
      "y": 0.8426149773176358,
      "eps": 0.1,
      "h": 0.02,
      "steps": 14954,
      "t": 35.79249157245045,
      "initialI": 2.220446049250313e-16,
      "minimum": 0.0544457848703223,
      "finalR": 0.9169545754289193,
      "atmin": 19.35186786573881,
      "phiAtMin": 30.066188534353905,
      "maxErr": [
        4.259093078218257e-14,
        6.744886767162672e-14,
        2.1371793224034263e-15,
        2.4424906541753444e-15
      ],
      "pred": 0.05444578435771574,
      "ratio": 1.0000000094149908,
      "pitch": null,
      "expectedPitch": -8.663506104815129,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0,
      "h": 0.04,
      "steps": 2797,
      "t": 8.585583895237212,
      "initialI": 0,
      "minimum": 0.019975397372248682,
      "finalR": 0.019975397372248682,
      "atmin": 8.585583895237212,
      "phiAtMin": 17.066985804331946,
      "maxErr": [
        9.992007221626409e-16,
        4.735795089416683e-15,
        9.992007221626409e-16,
        2.4980018054066022e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -4.361328517500201,
      "expectedPitch": -4.361328517857598,
      "timeError": 2.730082826474245e-10,
      "stop": true
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0,
      "h": 0.02,
      "steps": 5597,
      "t": 8.585579503663475,
      "initialI": 0,
      "minimum": 0.01998819230212499,
      "finalR": 0.01998819230212499,
      "atmin": 8.585579503663475,
      "phiAtMin": 17.0641931189152,
      "maxErr": [
        2.942091015256665e-15,
        1.0368442215913376e-14,
        1.4988010832439613e-15,
        1.3877787807814457e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -4.361328517850842,
      "expectedPitch": -4.361328517857598,
      "timeError": 1.63229429972489e-11,
      "stop": true
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.02,
      "h": 0.04,
      "steps": 6476,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.018522255210844274,
      "finalR": 0.9950541811917554,
      "atmin": 8.631429475622953,
      "phiAtMin": 20.289715867926873,
      "maxErr": [
        9.64558294347384e-14,
        1.8859939651671986e-12,
        1.2212453270876722e-15,
        1.4988010832439613e-15
      ],
      "pred": 0.018522254352612823,
      "ratio": 1.000000046335151,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.02,
      "h": 0.02,
      "steps": 12951,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.018522254692653936,
      "finalR": 0.9950541811611796,
      "atmin": 8.631424078228765,
      "phiAtMin": 20.287615225582066,
      "maxErr": [
        5.204929369451161e-15,
        1.1889274287302243e-13,
        1.7486012637846216e-15,
        3.9968028886505635e-15
      ],
      "pred": 0.018522254352612823,
      "ratio": 1.0000000183585165,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.05,
      "h": 0.04,
      "steps": 5156,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.0462156140854081,
      "finalR": 0.9747560472594209,
      "atmin": 8.804372817881516,
      "phiAtMin": 16.327474235093618,
      "maxErr": [
        4.114052848391836e-13,
        1.8673803822699675e-12,
        1.1657341758564144e-15,
        1.9984014443252818e-15
      ],
      "pred": 0.046215612861418655,
      "ratio": 1.0000000264843278,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.05,
      "h": 0.02,
      "steps": 10311,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.04621561287542922,
      "finalR": 0.9747560472258019,
      "atmin": 8.804390082173487,
      "phiAtMin": 16.328550745253782,
      "maxErr": [
        2.3706731022699046e-14,
        1.1687786155567537e-13,
        2.525757381022231e-15,
        1.942890293094024e-15
      ],
      "pred": 0.046215612861418655,
      "ratio": 1.0000000003031566,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.1,
      "h": 0.04,
      "steps": 4138,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.0917966971711106,
      "finalR": 0.9153436606142601,
      "atmin": 9.30302660245126,
      "phiAtMin": 13.41441242693861,
      "maxErr": [
        1.0609638168013191e-12,
        1.8002647983461628e-12,
        2.1371793224034263e-15,
        1.1102230246251565e-15
      ],
      "pred": 0.09179667285516306,
      "ratio": 1.0000002648892032,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.4,
      "y": 0.7681145747868608,
      "eps": 0.1,
      "h": 0.02,
      "steps": 8275,
      "t": 17.178022105280892,
      "initialI": 0,
      "minimum": 0.09179667322655566,
      "finalR": 0.9153436605800607,
      "atmin": 9.30280325830016,
      "phiAtMin": 13.410913526823357,
      "maxErr": [
        6.393843787755316e-14,
        1.1055999865616783e-13,
        4.218847493575595e-15,
        2.831068712794149e-15
      ],
      "pred": 0.09179667285516306,
      "ratio": 1.0000000040458177,
      "pitch": null,
      "expectedPitch": -4.361328517857598,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0,
      "h": 0.04,
      "steps": 2722,
      "t": 4.875387967592984,
      "initialI": 0,
      "minimum": 0.01999532384126531,
      "finalR": 0.01999532384126531,
      "atmin": 4.875387967592984,
      "phiAtMin": 11.332497413707634,
      "maxErr": [
        8.881784197001252e-16,
        6.484396353201305e-15,
        9.992007221626409e-16,
        1.887379141862766e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -2.8966649877909205,
      "expectedPitch": -2.8966649878531325,
      "timeError": 3.8054892570471566e-11,
      "stop": true
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0,
      "h": 0.02,
      "steps": 5448,
      "t": 4.875388205480382,
      "initialI": 0,
      "minimum": 0.01999410435125713,
      "finalR": 0.01999410435125713,
      "atmin": 4.875388205480382,
      "phiAtMin": 11.33267408332815,
      "maxErr": [
        1.9984014443252818e-15,
        8.396061623727746e-15,
        1.9984014443252818e-15,
        1.9984014443252818e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -2.89666498784897,
      "expectedPitch": -2.8966649878531325,
      "timeError": 2.374989094278135e-12,
      "stop": true
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.02,
      "h": 0.04,
      "steps": 5552,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.03466461166805983,
      "finalR": 0.9927272897326002,
      "atmin": 4.91273253954781,
      "phiAtMin": 11.916407794504918,
      "maxErr": [
        6.77650210251235e-14,
        1.0850348397539733e-12,
        1.1657341758564144e-15,
        8.326672684688674e-16
      ],
      "pred": 0.034664611000345784,
      "ratio": 1.0000000192621243,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.02,
      "h": 0.02,
      "steps": 11103,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.03466461101258302,
      "finalR": 0.9927272897251754,
      "atmin": 4.912730060006905,
      "phiAtMin": 11.915888270082881,
      "maxErr": [
        5.791808005417565e-15,
        6.524641937843967e-14,
        2.942091015256665e-15,
        4.274358644806853e-15
      ],
      "pred": 0.034664611000345784,
      "ratio": 1.0000000003530183,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.05,
      "h": 0.04,
      "steps": 4252,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.08629960534490239,
      "finalR": 0.9648804381382701,
      "atmin": 5.047091613955225,
      "phiAtMin": 9.276611233000185,
      "maxErr": [
        2.836186147048281e-13,
        1.0730791255575411e-12,
        1.0547118733938987e-15,
        1.1657341758564144e-15
      ],
      "pred": 0.08629960272108887,
      "ratio": 1.000000030403541,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.05,
      "h": 0.02,
      "steps": 8504,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.08629960623552535,
      "finalR": 0.9648804381301913,
      "atmin": 5.047140006552542,
      "phiAtMin": 9.278241896932348,
      "maxErr": [
        1.6845899675210774e-14,
        6.779993233507753e-14,
        2.942091015256665e-15,
        2.275957200481571e-15
      ],
      "pred": 0.08629960272108887,
      "ratio": 1.0000000407236693,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.1,
      "h": 0.04,
      "steps": 3228,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.170086208099252,
      "finalR": 0.890766304196655,
      "atmin": 5.400203081830484,
      "phiAtMin": 7.320297595478199,
      "maxErr": [
        7.017025849265224e-13,
        1.0388218063539512e-12,
        2.220446049250313e-15,
        8.326672684688674e-16
      ],
      "pred": 0.1700861703286438,
      "ratio": 1.000000222067486,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.65,
      "y": 0.5722761571129799,
      "eps": 0.1,
      "h": 0.02,
      "steps": 6455,
      "t": 9.754675981291363,
      "initialI": 0,
      "minimum": 0.17008617307038834,
      "finalR": 0.8907663041885538,
      "atmin": 5.400028447113749,
      "phiAtMin": 7.3187997894456105,
      "maxErr": [
        4.388850394221322e-14,
        6.478498293382984e-14,
        1.3877787807814457e-15,
        2.6645352591003757e-15
      ],
      "pred": 0.1700861703286438,
      "ratio": 1.0000000161197382,
      "pitch": null,
      "expectedPitch": -2.8966649878531325,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0,
      "h": 0.04,
      "steps": 4165,
      "t": 4.260811680036618,
      "initialI": 0,
      "minimum": 0.01999722220412477,
      "finalR": 0.01999722220412477,
      "atmin": 4.260811680036618,
      "phiAtMin": 12.68028285849618,
      "maxErr": [
        2.3869795029440866e-15,
        4.378442053365461e-15,
        1.609823385706477e-15,
        1.1102230246251565e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": -3.2412469542014173,
      "expectedPitch": -3.24124695421096,
      "timeError": 8.984812893686467e-12,
      "stop": true
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0,
      "h": 0.02,
      "steps": 8334,
      "t": 4.2608118176665295,
      "initialI": 0,
      "minimum": 0.01999641491398895,
      "finalR": 0.01999641491398895,
      "atmin": 4.2608118176665295,
      "phiAtMin": 12.680413710651186,
      "maxErr": [
        2.55351295663786e-15,
        8.403000517631654e-15,
        1.3322676295501878e-15,
        7.771561172376096e-16
      ],
      "pred": null,
      "ratio": null,
      "pitch": -3.2412469542027904,
      "expectedPitch": -3.24124695421096,
      "timeError": 6.687983500341943e-13,
      "stop": true
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.02,
      "h": 0.04,
      "steps": 7087,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.0694357526080348,
      "finalR": 0.9846091288821712,
      "atmin": 4.327766324082452,
      "phiAtMin": 11.007602484010562,
      "maxErr": [
        3.100211060091951e-14,
        2.82877887780586e-13,
        1.5543122344752192e-15,
        1.5265566588595902e-15
      ],
      "pred": 0.0694357523627648,
      "ratio": 1.0000000035323302,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.02,
      "h": 0.02,
      "steps": 14174,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.06943575400940885,
      "finalR": 0.9846091288800892,
      "atmin": 4.327753165669172,
      "phiAtMin": 11.006586085158556,
      "maxErr": [
        1.9029916531465574e-15,
        1.5536183450848284e-14,
        2.4424906541753444e-15,
        9.43689570931383e-16
      ],
      "pred": 0.0694357523627648,
      "ratio": 1.0000000237146427,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.05,
      "h": 0.04,
      "steps": 5043,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.1712589083356139,
      "finalR": 0.9356913552124672,
      "atmin": 4.531772620714751,
      "phiAtMin": 8.010566226337374,
      "maxErr": [
        1.2049389264134902e-13,
        2.7966517990307693e-13,
        1.3877787807814457e-15,
        1.2212453270876722e-15
      ],
      "pred": 0.1712589056518844,
      "ratio": 1.0000000156705984,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.05,
      "h": 0.02,
      "steps": 10086,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.1712589058179572,
      "finalR": 0.9356913552100449,
      "atmin": 4.531807874948776,
      "phiAtMin": 8.011011533523783,
      "maxErr": [
        5.88418203051333e-15,
        1.5681900222830336e-14,
        4.440892098500626e-15,
        3.3584246494910985e-15
      ],
      "pred": 0.1712589056518844,
      "ratio": 1.0000000009697176,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.1,
      "h": 0.04,
      "steps": 3396,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.3272852218836616,
      "finalR": 0.8467167913681926,
      "atmin": 4.907395265951743,
      "phiAtMin": 5.739350624038641,
      "maxErr": [
        2.646771690706373e-13,
        2.635253126825887e-13,
        4.274358644806853e-15,
        1.1379786002407855e-15
      ],
      "pred": 0.3272852161845788,
      "ratio": 1.0000000174131998,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.8,
      "y": 0.3316624790355398,
      "eps": 0.1,
      "h": 0.02,
      "steps": 6791,
      "t": 8.525032425895347,
      "initialI": 0,
      "minimum": 0.32728521973995334,
      "finalR": 0.8467167913657097,
      "atmin": 4.907357330078272,
      "phiAtMin": 5.739221788762126,
      "maxErr": [
        1.8443579996585413e-14,
        1.739580701709542e-14,
        2.3314683517128287e-15,
        1.3600232051658168e-15
      ],
      "pred": 0.3272852161845788,
      "ratio": 1.0000000108632299,
      "pitch": null,
      "expectedPitch": -3.24124695421096,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.5476431733812206,
      "y": 0.6037966820591569,
      "eps": 0.02,
      "h": 0.02,
      "steps": 2239,
      "t": 11.972530783720519,
      "initialI": 0.08551652138329968,
      "minimum": 0.5651373208152697,
      "finalR": 1.2103906519463017,
      "atmin": 4.830284330385384,
      "phiAtMin": 2.2034744390356047,
      "maxErr": [
        2.295386103412511e-13,
        1.0591180710228798e-13,
        6.106226635438361e-16,
        1.1657341758564144e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -3.26638087235642,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.7566165584838018,
      "y": 0.46347920551847255,
      "eps": 0.02,
      "h": 0.02,
      "steps": 4063,
      "t": 8.426252291201186,
      "initialI": -0.03728159051990665,
      "minimum": 0.4237190009834067,
      "finalR": 0.9783966038290488,
      "atmin": 4.309707691476736,
      "phiAtMin": 3.9497196861640678,
      "maxErr": [
        6.486478021372477e-14,
        5.580258477522193e-14,
        2.609024107869118e-15,
        3.83026943495679e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -2.9094788388560326,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.5304544325103052,
      "y": 0.6161011743004859,
      "eps": 0.02,
      "h": 0.02,
      "steps": 2164,
      "t": 12.434273254506605,
      "initialI": 0.08903743805573239,
      "minimum": 0.5857365348259859,
      "finalR": 1.2278992540555587,
      "atmin": 4.9191732674533535,
      "phiAtMin": 2.1551002039576326,
      "maxErr": [
        2.441380431150719e-13,
        1.0773673619901558e-13,
        1.4432899320127035e-15,
        3.164135620181696e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -3.35590773949732,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.7177183981053532,
      "y": 0.533108960940926,
      "eps": 0.02,
      "h": 0.02,
      "steps": 3531,
      "t": 8.758647183611942,
      "initialI": -0.04932486321442786,
      "minimum": 0.43238724398409667,
      "finalR": 0.991054282391613,
      "atmin": 4.422222593796151,
      "phiAtMin": 3.768420615985161,
      "maxErr": [
        1.1612932837579137e-13,
        9.287709490379825e-14,
        1.887379141862766e-15,
        1.3322676295501878e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -2.8314315987806733,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.7200504952459597,
      "y": 0.43305553948633313,
      "eps": 0.02,
      "h": 0.02,
      "steps": 3771,
      "t": 8.73246243763493,
      "initialI": 0.04399018401624932,
      "minimum": 0.34386841623927594,
      "finalR": 1.1142260118969316,
      "atmin": 3.8832874662357297,
      "phiAtMin": 2.9313694772593637,
      "maxErr": [
        7.4495964952348e-14,
        6.895872761703004e-14,
        1.1657341758564144e-15,
        1.7763568394002505e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -2.8329462473083358,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.7540434632683173,
      "y": 0.46852569957026846,
      "eps": 0.02,
      "h": 0.02,
      "steps": 4019,
      "t": 8.439981136595808,
      "initialI": -0.0380978756554875,
      "minimum": 0.4243246613638352,
      "finalR": 0.9790231269129658,
      "atmin": 4.314122288155116,
      "phiAtMin": 3.932893549419145,
      "maxErr": [
        6.580846978465615e-14,
        5.730485530541785e-14,
        1.887379141862766e-15,
        2.55351295663786e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -2.9000649660200573,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.399140878173057,
      "y": 0.6917052212400201,
      "eps": 0.02,
      "h": 0.02,
      "steps": 1798,
      "t": 17.219051283802127,
      "initialI": 0.1122304462805358,
      "minimum": 0.7362558454107476,
      "finalR": 1.4297970887792262,
      "atmin": 5.32947179911627,
      "phiAtMin": 1.7822686282211229,
      "maxErr": [
        3.282929483816588e-13,
        1.0545037065767815e-13,
        2.275957200481571e-15,
        1.887379141862766e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -4.3704132336077715,
      "timeError": null,
      "stop": false
    },
    {
      "x": 0.22368519003503023,
      "y": 0.9203029785176081,
      "eps": 0.02,
      "h": 0.02,
      "steps": 3010,
      "t": 31.894226225905673,
      "initialI": -0.14699263650938876,
      "minimum": 0.4852006483264809,
      "finalR": 0.962873511009193,
      "atmin": 8.172878695565124,
      "phiAtMin": 4.387845251689813,
      "maxErr": [
        3.045980134785964e-12,
        1.4538856230039698e-12,
        1.304512053934559e-15,
        2.6645352591003757e-15
      ],
      "pred": null,
      "ratio": null,
      "pitch": null,
      "expectedPitch": -7.747866457419717,
      "timeError": null,
      "stop": false
    }
  ]
}
```

## Reproduce
Save code as u65.js; run node u65.js.
```js
function certificate(){
const G=[1,1,-.5],pi=Math.PI,xmax=Math.sqrt(.75),gold=pi/(2*Math.log((1+Math.sqrt(5))/2));
const add=(q,v,h)=>q.map((z,i)=>z+h*v[i]);
function ds(q){return [[0,1],[0,2],[1,2]].map(([i,j])=>(q[2*i]-q[2*j])**2+(q[2*i+1]-q[2*j+1])**2)}
function velocity(q,eps){let v=Array(6).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){let x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],k=G[j]/(2*pi*(x*x+y*y+eps*eps));v[2*i]-=k*y;v[2*i+1]+=k*x}return v}
function invariants(q,e){let [u,v,w]=ds(q),s=e*e;return [u-(v+w)/2,-Math.log((u+s)**2/((v+s)*(w+s)))/(8*pi),q[0]+q[2]-.5*q[4],q[1]+q[3]-.5*q[5]]}
function run(x,y,eps,h){
let q=[-.5,0,.5,0,x,y],iv=invariants(q,eps),d=ds(q),t=0,theta=0,prev=0,mn=1,maxErr=[0,0,0,0],steps=0,stop=false;
let a=-x*Math.sqrt(.75-x*x)/(2*pi*(1-x*x)),b=(3-2*x*x)/(4*pi*(1-x*x)),tc=-1/(2*a),T=2*tc,atmin=0,phiAtMin=0;
while(t<T&&steps<250000){
let dt=Math.min(T-t,h*(Math.min(...d)+eps*eps)),k1=velocity(q,eps),k2=velocity(add(q,k1,dt/2),eps),k3=velocity(add(q,k2,dt/2),eps),k4=velocity(add(q,k3,dt),eps);
q=q.map((z,i)=>z+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);t+=dt;steps++;d=ds(q);
let ang=Math.atan2(q[3]-q[1],q[2]-q[0]),diff=ang-prev;theta+=Math.atan2(Math.sin(diff),Math.cos(diff));prev=ang;
let r=Math.sqrt(d[0]);if(r<mn){mn=r;atmin=t;phiAtMin=theta}
let i2=invariants(q,eps);for(let i=0;i<4;i++)maxErr[i]=Math.max(maxErr[i],Math.abs(i2[i]-iv[i]));
if(eps===0&&r<=.02){stop=true;break}
}
let exact=Math.abs(iv[0])<1e-12,c=Math.abs(x)/(1+eps*eps),pred=eps&&exact?eps*Math.sqrt(c/(xmax-c)):null;
return {x,y,eps,h,steps,t,initialI:iv[0],minimum:mn,finalR:Math.sqrt(d[0]),atmin,phiAtMin,maxErr,pred,ratio:pred?mn/pred:null,pitch:eps===0&&stop?theta/Math.log(Math.sqrt(d[0])):null,expectedPitch:b/a,timeError:eps===0&&stop?Math.abs(t-tc*(1-d[0])):null,stop}
}
let rows=[];for(let x of [.2,.4,.65,.8]){let y=Math.sqrt(.75-x*x);for(let e of [0,.02,.05,.1])for(let h of [.04,.02])rows.push(run(x,y,e,h));}
let seed=651204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<8;i++){let x=.15+.65*rnd(),y=Math.sqrt(.75-x*x)*(i%2?1.1:.9);rows.push(run(x,y,.02,.02))}
let r=rows.filter(z=>Math.abs(z.initialI)<1e-12),u=r.filter(z=>z.eps===0),s=r.filter(z=>z.eps>0),controls=rows.filter(z=>Math.abs(z.initialI)>=1e-12);
let mx={pitch:Math.max(...u.map(z=>Math.abs(z.pitch/z.expectedPitch-1))),time:Math.max(...u.map(z=>z.timeError)),core:Math.max(...s.map(z=>Math.abs(z.ratio-1))),inv:Math.max(...rows.flatMap(z=>z.maxErr))};
if(u.some(z=>!z.stop)||s.some(z=>z.finalR<z.minimum*1.1)||mx.pitch>1e-3||mx.core>.003||mx.inv>1e-4||rows.some(z=>z.steps>=250000))throw Error(JSON.stringify({mx,rows}));
return {gold,integrations:rows.length,mx,rows};
}
console.log(JSON.stringify(certificate(),null,2));
```

RESUME HERE: exact obstruction to a universal pitch from ideal three-vortex similarity, and core scale cuts off similarity instead of selecting an arithmetic ladder. Do not repeat the persistence sweep. Next: test finite-core compressible wave collision/fragmentation with actual daughter-count and energy budget, compare a non-vortical matched-energy perturbation and ordinary power-law spectral cascade. No prime or golden input except separately labeled geometry controls. Independent audit pending. No substantial new fundamental discovery; no notification requested.
