# P-U57 — Many mobile nonlinear resonators: endogenous excitation and spatial/spectral controls
2026-12-04. Manager handoff, P1/G1 OPEN. Resume P-U56 commit 81414bc496c4712c553d1b636757870f4fd9d47b; root AGENTS, leading state/log/protocol/continuity, BOARD, URT_SPIRALS, SPIRAL_INTERACTIONS and SPIRAL_COMPUTATION preflight; local AGENTS absent; latest unrelated Cathedral CI PASS 47310274095. User independent physics objective supersedes Cathedral queue. No existing file or schedule edited. Earlier specialist records not exhaustively audited.

Physical hypothesis: reciprocal nonlinear wave interactions in a mobile population, initially without field excitation, might generate an autonomous geometric spacing hierarchy and multiplicatively organized frequencies. We deliberately do not input golden ratios, primes, zeta zeros, frequency combs, phase tuning or initial spiral geometry. Contrast massive field, no coupling, and generic power-law repulsion. This is a discrete scalar-wave model, not real electromagnetism or a claim of a natural universal law.

Hamiltonian in units of lattice spacing a=1, wave speed c=1, reference oscillator mass=1, energy scale arbitrary. H = sum_grid (v² + |forward differences u|² + m²u²)/2 + sum_particles [M|V|²/2 + w²/2 + omega0²(q-g S(x))²/2 + beta q⁴/4] + sum_pairs A (soft² + periodic chord distance²)^(-p/2). S interpolates field via periodic tensor cubic B-splines; particle force +omega0² g(q-gS) grad S, oscillator force -omega0²(q-gS)-beta q³, field force discrete Laplacian minus m²u plus reciprocal interpolation weights times omega0²g(q-gS). Direct pair controls use g=0 and the derivative of the stated periodic chord potential. Velocity Verlet updates all coupled coordinates. Positive H; total H conserved in continuous time by reciprocal canonical forces. Continuous translational momentum is not exactly conserved on this grid, and numerical light cone is only an approximation. Parameters (M=8, omega0²=1.4, beta=.15, g=1.1, m=0 or .6) and particle/field count chosen for finite tests, not derived. Despite massless field, oscillator scale, lattice, density, interpolation and box mean entire system is not scale-free. Initial uniform random positions and zero field/q; random particle and oscillator velocities normalized separately; zero initial particle mean velocity. The pair controls share initial kinetic energy but not total energy (additional pair potential); A is arbitrary force-scale matching prescription, not fitted to result.

Measurements: late nearest-neighbor distance, second/first neighbor distance ratio and angle between the nearest two displacement vectors; golden ratio and angle used only in diagnostics with preselected illustrative ±.1 windows. Analytic planar Poisson reference P(R2/R1>r)=r^-2 (r>=1), angle uniform on [0,pi]; finite periodic box and correlated snapshots make this approximate for these simulations. Oscillator-velocity power summed over all particles after Hann window; no phase averaging of amplitudes; peak threshold 2% of maximum, top 12, positive angular frequency .08 to 4, parabolic log-power interpolation. Fit equally spaced peak ranks in linear vs log frequency and normalize RMS by span; requires >=4 selected peaks. This is a limited comb diagnostic, NOT a fit of prime-log spectral counting, and not a test of the RH critical line. Generic controls include four paired initial seeds per family, one timestep refinement, one larger box at similar density (different number of draws). Correlated observations, no p-values or confidence claims. Energy error sampled every 32 integrator steps plus endpoint. All numerical assertions executed in JS sandbox; no new CI check registered, independent audit pending.

Summary and measured results:
```json
{
  "wave": {
    "maxE": 0.00029922621332013064,
    "maxField": 0.6919789573086711,
    "meanNear": 3.4123631375158774,
    "medianRatio": 1.442611552765878,
    "goldenRatioWindow": 0.09309895833333333,
    "goldenAngleWindow": 0.06510416666666666,
    "peakCount": 10.75,
    "fitCount": 4,
    "linearResidual": 0.02999869403342581,
    "logResidual": 0.053817218447258564,
    "strongest": 1.2118448224296565
  },
  "massive": {
    "maxE": 0.00030675129539803336,
    "maxField": 0.7247760940051804,
    "meanNear": 3.552691678566026,
    "medianRatio": 1.3884893843786377,
    "goldenRatioWindow": 0.08463541666666666,
    "goldenAngleWindow": 0.07096354166666667,
    "peakCount": 11.25,
    "fitCount": 4,
    "linearResidual": 0.04108002872214964,
    "logResidual": 0.05032299443617072,
    "strongest": 1.1351457830353744
  },
  "free": {
    "maxE": 0.0005033444050024427,
    "maxField": 0,
    "meanNear": 3.6054303041830864,
    "medianRatio": 1.3886857787341071,
    "goldenRatioWindow": 0.10221354166666666,
    "goldenAngleWindow": 0.060546875,
    "peakCount": 1.25,
    "fitCount": 0,
    "linearResidual": null,
    "logResidual": null,
    "strongest": 1.2501943421267976
  },
  "power1": {
    "maxE": 0.00028212550944155143,
    "maxField": 0,
    "meanNear": 3.751611651133059,
    "medianRatio": 1.390747609490472,
    "goldenRatioWindow": 0.10091145833333334,
    "goldenAngleWindow": 0.07096354166666667,
    "peakCount": 1.25,
    "fitCount": 0,
    "linearResidual": null,
    "logResidual": null,
    "strongest": 1.2501943421267976
  },
  "power2": {
    "maxE": 0.00032030792030136163,
    "maxField": 0,
    "meanNear": 4.00816717379514,
    "medianRatio": 1.325163759124975,
    "goldenRatioWindow": 0.107421875,
    "goldenAngleWindow": 0.06575520833333334,
    "peakCount": 1.25,
    "fitCount": 0,
    "linearResidual": null,
    "logResidual": null,
    "strongest": 1.2501943421267976
  }
}
```
Refinement ratio 2.981619347549475; Poisson reference {"medianRatio":1.4142135623730951,"goldenRatioWindow":0.09515270472231224,"goldenAngleWindow":0.06366197723675814}. Direct golden/RH spiral interaction and golden tunnel winding remain untested; do not infer them from local angle statistics. No empirical evidence. No substantial new fundamental discovery or general falsification; ordinary Hamiltonian excitation/transport can generate correlations, not a demonstrated arithmetic law. Manager should independently examine finite-sample variability and whether the diagnostic warrants escalation; do not notify user on these exploratory results. Next concrete test: compare wave spectral counting across system sizes with matched field/oscillator scales, including energy-resolved localization and mode participation, and distinguish exponential vs power-law counting before any arithmetic identification.

## Full executed receipt
```json
{
  "summary": {
    "wave": {
      "maxE": 0.00029922621332013064,
      "maxField": 0.6919789573086711,
      "meanNear": 3.4123631375158774,
      "medianRatio": 1.442611552765878,
      "goldenRatioWindow": 0.09309895833333333,
      "goldenAngleWindow": 0.06510416666666666,
      "peakCount": 10.75,
      "fitCount": 4,
      "linearResidual": 0.02999869403342581,
      "logResidual": 0.053817218447258564,
      "strongest": 1.2118448224296565
    },
    "massive": {
      "maxE": 0.00030675129539803336,
      "maxField": 0.7247760940051804,
      "meanNear": 3.552691678566026,
      "medianRatio": 1.3884893843786377,
      "goldenRatioWindow": 0.08463541666666666,
      "goldenAngleWindow": 0.07096354166666667,
      "peakCount": 11.25,
      "fitCount": 4,
      "linearResidual": 0.04108002872214964,
      "logResidual": 0.05032299443617072,
      "strongest": 1.1351457830353744
    },
    "free": {
      "maxE": 0.0005033444050024427,
      "maxField": 0,
      "meanNear": 3.6054303041830864,
      "medianRatio": 1.3886857787341071,
      "goldenRatioWindow": 0.10221354166666666,
      "goldenAngleWindow": 0.060546875,
      "peakCount": 1.25,
      "fitCount": 0,
      "linearResidual": null,
      "logResidual": null,
      "strongest": 1.2501943421267976
    },
    "power1": {
      "maxE": 0.00028212550944155143,
      "maxField": 0,
      "meanNear": 3.751611651133059,
      "medianRatio": 1.390747609490472,
      "goldenRatioWindow": 0.10091145833333334,
      "goldenAngleWindow": 0.07096354166666667,
      "peakCount": 1.25,
      "fitCount": 0,
      "linearResidual": null,
      "logResidual": null,
      "strongest": 1.2501943421267976
    },
    "power2": {
      "maxE": 0.00032030792030136163,
      "maxField": 0,
      "meanNear": 4.00816717379514,
      "medianRatio": 1.325163759124975,
      "goldenRatioWindow": 0.107421875,
      "goldenAngleWindow": 0.06575520833333334,
      "peakCount": 1.25,
      "fitCount": 0,
      "linearResidual": null,
      "logResidual": null,
      "strongest": 1.2501943421267976
    }
  },
  "rows": [
    {
      "o": {
        "seed": 41,
        "label": "wave",
        "g": 1.1,
        "m": 0
      },
      "E0": 12.96,
      "maxE": 0.00026529786527563343,
      "maxField": 0.6774225813217957,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.0812615207862724,
        "medianRatio": 1.5384083421247223,
        "goldenRatioWindow": 0.1015625,
        "goldenAngleWindow": 0.046875
      },
      "spec": {
        "peaks": [
          0.576155778965452,
          0.6817989514941925,
          0.7668758682828002,
          0.9262133953385007,
          1.0480628547765238,
          1.1238180237565139,
          1.2095990117019184,
          1.2891647821712542,
          1.3768809408710672,
          1.5263697392052689,
          1.669126990692502,
          1.8098778389191257
        ],
        "linearResidual": 0.02525274037202546,
        "logResidual": 0.04939817829314689,
        "strongest": 1.1351457830353744
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "massive",
        "g": 1.1,
        "m": 0.6
      },
      "E0": 12.96,
      "maxE": 0.0002740359405685986,
      "maxField": 0.7155919871543428,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.449374270672113,
        "medianRatio": 1.359308278253983,
        "goldenRatioWindow": 0.08333333333333333,
        "goldenAngleWindow": 0.08333333333333333
      },
      "spec": {
        "peaks": [
          0.5906641202869963,
          0.8410063090942634,
          0.9657791290121345,
          0.9971980447442765,
          1.0823556679350756,
          1.1333119475658848,
          1.2449620484257604,
          1.361582305133096,
          1.437243232538662,
          1.6820658438566456,
          1.810974988308593,
          1.9632942922675258
        ],
        "linearResidual": 0.04965866197948161,
        "logResidual": 0.05971304907112713,
        "strongest": 1.1351457830353744
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "free",
        "g": 0,
        "m": 0
      },
      "E0": 12.96,
      "maxE": 0.00048505449347461627,
      "maxField": 0,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.39030343165773,
        "medianRatio": 1.47807280869656,
        "goldenRatioWindow": 0.13541666666666666,
        "goldenAngleWindow": 0.044270833333333336
      },
      "spec": {
        "peaks": [
          1.2545196994367624
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2578642460662257
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "power1",
        "g": 0,
        "power": 1
      },
      "E0": 22.916710381910786,
      "maxE": 0.00027356334969512593,
      "maxField": 0,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.802110663219986,
        "medianRatio": 1.3558160677804376,
        "goldenRatioWindow": 0.08854166666666667,
        "goldenAngleWindow": 0.07291666666666667
      },
      "spec": {
        "peaks": [
          1.2545196994367624
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2578642460662257
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "power2",
        "g": 0,
        "power": 2
      },
      "E0": 20.075579875343873,
      "maxE": 0.00030718971486125117,
      "maxField": 0,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 4.0442097798332535,
        "medianRatio": 1.38170436119653,
        "goldenRatioWindow": 0.1171875,
        "goldenAngleWindow": 0.07291666666666667
      },
      "spec": {
        "peaks": [
          1.2545196994367624
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2578642460662257
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 42,
        "label": "wave",
        "g": 1.1,
        "m": 0
      },
      "E0": 12.959999999999994,
      "maxE": 0.0002725042471150459,
      "maxField": 0.6984842581317978,
      "initial": {
        "meanNear": 4.169018293890688,
        "medianRatio": 1.167668442239885,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.41017834829001,
        "medianRatio": 1.4559095800749269,
        "goldenRatioWindow": 0.09895833333333333,
        "goldenAngleWindow": 0.08333333333333333
      },
      "spec": {
        "peaks": [
          0.49462020749287716,
          0.6051039818505674,
          0.6780943816046752,
          0.7820260453782867,
          0.9199232758219749,
          0.9838873934826479,
          1.0679014568840692,
          1.2392812238245505,
          1.342646623209954,
          1.4682690878905165,
          1.5320655683953062,
          1.6579978663439807
        ],
        "linearResidual": 0.019347620952526262,
        "logResidual": 0.04483407326062288,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 42,
        "label": "massive",
        "g": 1.1,
        "m": 0.6
      },
      "E0": 12.959999999999994,
      "maxE": 0.00026385762147719945,
      "maxField": 0.7369931228172465,
      "initial": {
        "meanNear": 4.169018293890688,
        "medianRatio": 1.167668442239885,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.54758829579238,
        "medianRatio": 1.4278025699433508,
        "goldenRatioWindow": 0.0859375,
        "goldenAngleWindow": 0.07552083333333333
      },
      "spec": {
        "peaks": [
          0.7129418868970665,
          0.8314053476935823,
          0.9171928131883302,
          1.04735204156941,
          1.2076301939352199,
          1.347838431957425,
          1.5645295475597703,
          1.836167194546717,
          1.9913083253521902
        ],
        "linearResidual": 0.051223098647280724,
        "logResidual": 0.015408394989428606,
        "strongest": 1.043106935762236
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 42,
        "label": "free",
        "g": 0,
        "m": 0
      },
      "E0": 12.959999999999994,
      "maxE": 0.00046488534560631256,
      "maxField": 0,
      "initial": {
        "meanNear": 4.169018293890688,
        "medianRatio": 1.167668442239885,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.612212598318403,
        "medianRatio": 1.3422610142446612,
        "goldenRatioWindow": 0.109375,
        "goldenAngleWindow": 0.057291666666666664
      },
      "spec": {
        "peaks": [
          1.2086766553339583,
          1.2741578055185625
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2885438618239387
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 42,
        "label": "power1",
        "g": 0,
        "power": 1
      },
      "E0": 22.866857557662875,
      "maxE": 0.0002624784881861697,
      "maxField": 0,
      "initial": {
        "meanNear": 4.169018293890688,
        "medianRatio": 1.167668442239885,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.807002537780681,
        "medianRatio": 1.3772473307097552,
        "goldenRatioWindow": 0.1171875,
        "goldenAngleWindow": 0.059895833333333336
      },
      "spec": {
        "peaks": [
          1.2086766553339583,
          1.2741578055185625
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2885438618239387
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 42,
        "label": "power2",
        "g": 0,
        "power": 2
      },
      "E0": 20.020451077066692,
      "maxE": 0.00029328022237075715,
      "maxField": 0,
      "initial": {
        "meanNear": 4.169018293890688,
        "medianRatio": 1.167668442239885,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 4.000186357687944,
        "medianRatio": 1.3348961905533059,
        "goldenRatioWindow": 0.09895833333333333,
        "goldenAngleWindow": 0.0625
      },
      "spec": {
        "peaks": [
          1.2086766553339583,
          1.2741578055185625
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.2885438618239387
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 43,
        "label": "wave",
        "g": 1.1,
        "m": 0
      },
      "E0": 12.959999999999999,
      "maxE": 0.00029922621332013064,
      "maxField": 0.7053788816772265,
      "initial": {
        "meanNear": 3.331113283196192,
        "medianRatio": 1.612516124934512,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.53925900832138,
        "medianRatio": 1.4028909135954062,
        "goldenRatioWindow": 0.09635416666666667,
        "goldenAngleWindow": 0.0546875
      },
      "spec": {
        "peaks": [
          0.5886243427532741,
          0.6782601794577819,
          1.0556069524363043,
          1.1801739487622287,
          1.3134405877291557,
          1.5723400760230286,
          1.7396292033708054,
          1.9545783217939166
        ],
        "linearResidual": 0.03609377491991087,
        "logResidual": 0.07498993518566271,
        "strongest": 1.3192234775816514
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 43,
        "label": "massive",
        "g": 1.1,
        "m": 0.6
      },
      "E0": 12.959999999999999,
      "maxE": 0.00030675129539803336,
      "maxField": 0.7276138037996718,
      "initial": {
        "meanNear": 3.331113283196192,
        "medianRatio": 1.612516124934512,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.6484423345297046,
        "medianRatio": 1.381802743990686,
        "goldenRatioWindow": 0.059895833333333336,
        "goldenAngleWindow": 0.059895833333333336
      },
      "spec": {
        "peaks": [
          0.5933450238567745,
          0.7386460358007422,
          0.8852179361813475,
          1.0093612299394734,
          1.1555548565136269,
          1.2558038496310433,
          1.349248292731447,
          1.5499382248640774,
          1.672734509102679,
          1.7339482528053682,
          1.8392205426452508,
          1.9026320756296797
        ],
        "linearResidual": 0.028711402968194858,
        "logResidual": 0.06909886607103968,
        "strongest": 1.2578642460662257
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 43,
        "label": "free",
        "g": 0,
        "m": 0
      },
      "E0": 12.959999999999999,
      "maxE": 0.0005033444050024427,
      "maxField": 0,
      "initial": {
        "meanNear": 3.331113283196192,
        "medianRatio": 1.612516124934512,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.7847501690142136,
        "medianRatio": 1.3425672536295228,
        "goldenRatioWindow": 0.09375,
        "goldenAngleWindow": 0.06510416666666667
      },
      "spec": {
        "peaks": [
          1.230070483548154
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 43,
        "label": "power1",
        "g": 0,
        "power": 1
      },
      "E0": 23.10860902969017,
      "maxE": 0.000281305603847894,
      "maxField": 0,
      "initial": {
        "meanNear": 3.331113283196192,
        "medianRatio": 1.612516124934512,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 3.7294706862721694,
        "medianRatio": 1.4391510135445418,
        "goldenRatioWindow": 0.11979166666666667,
        "goldenAngleWindow": 0.0859375
      },
      "spec": {
        "peaks": [
          1.230070483548154
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 43,
        "label": "power2",
        "g": 0,
        "power": 2
      },
      "E0": 20.86923226168783,
      "maxE": 0.0003074386552426709,
      "maxField": 0,
      "initial": {
        "meanNear": 3.331113283196192,
        "medianRatio": 1.612516124934512,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0
      },
      "late": {
        "meanNear": 4.032886466603455,
        "medianRatio": 1.2817377435872421,
        "goldenRatioWindow": 0.1015625,
        "goldenAngleWindow": 0.0703125
      },
      "spec": {
        "peaks": [
          1.230070483548154
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 44,
        "label": "wave",
        "g": 1.1,
        "m": 0
      },
      "E0": 12.96,
      "maxE": 0.00029398383242352897,
      "maxField": 0.6866301081038646,
      "initial": {
        "meanNear": 3.0231641018484754,
        "medianRatio": 1.8244568671410408,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.618753672665846,
        "medianRatio": 1.3732373752684568,
        "goldenRatioWindow": 0.07552083333333333,
        "goldenAngleWindow": 0.07552083333333333
      },
      "spec": {
        "peaks": [
          0.5345939608877501,
          0.6527420031081885,
          0.7854237769747324,
          0.9066906597678692,
          1.0526428682759263,
          1.100855708331829,
          1.1735014107733988,
          1.312444196066281,
          1.4912445567773716,
          1.5928168760852799,
          1.864629585323784
        ],
        "linearResidual": 0.039300639889240645,
        "logResidual": 0.046046687049601784,
        "strongest": 1.1658253987930873
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 44,
        "label": "massive",
        "g": 1.1,
        "m": 0.6
      },
      "E0": 12.96,
      "maxE": 0.0003017006771158614,
      "maxField": 0.7189054622494602,
      "initial": {
        "meanNear": 3.0231641018484754,
        "medianRatio": 1.8244568671410408,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.5653618132699054,
        "medianRatio": 1.3850439453265315,
        "goldenRatioWindow": 0.109375,
        "goldenAngleWindow": 0.06510416666666667
      },
      "spec": {
        "peaks": [
          0.6511573625869634,
          0.7111714870649454,
          0.9141975144927155,
          0.9920111234882573,
          1.1038195775704138,
          1.210967838755527,
          1.3372442999190906,
          1.4966005734644925,
          1.7316443056322504,
          1.77026279247085,
          1.8714659720116957,
          1.9303259914479238
        ],
        "linearResidual": 0.03472695129364139,
        "logResidual": 0.057071667613087455,
        "strongest": 1.1044661672776617
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 44,
        "label": "free",
        "g": 0,
        "m": 0
      },
      "E0": 12.96,
      "maxE": 0.0004938340881927907,
      "maxField": 0,
      "initial": {
        "meanNear": 3.0231641018484754,
        "medianRatio": 1.8244568671410408,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.6344550177419994,
        "medianRatio": 1.3918420383656849,
        "goldenRatioWindow": 0.0703125,
        "goldenAngleWindow": 0.07552083333333333
      },
      "spec": {
        "peaks": [
          1.2424456509951216
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 44,
        "label": "power1",
        "g": 0,
        "power": 1
      },
      "E0": 22.700096107218364,
      "maxE": 0.00028212550944155143,
      "maxField": 0,
      "initial": {
        "meanNear": 3.0231641018484754,
        "medianRatio": 1.8244568671410408,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.6678627172594,
        "medianRatio": 1.390776025927154,
        "goldenRatioWindow": 0.078125,
        "goldenAngleWindow": 0.06510416666666667
      },
      "spec": {
        "peaks": [
          1.2424456509951216
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 44,
        "label": "power2",
        "g": 0,
        "power": 2
      },
      "E0": 20.045348656145258,
      "maxE": 0.00032030792030136163,
      "maxField": 0,
      "initial": {
        "meanNear": 3.0231641018484754,
        "medianRatio": 1.8244568671410408,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.9553860910559098,
        "medianRatio": 1.302316741162822,
        "goldenRatioWindow": 0.11197916666666667,
        "goldenAngleWindow": 0.057291666666666664
      },
      "spec": {
        "peaks": [
          1.2424456509951216
        ],
        "linearResidual": null,
        "logResidual": null,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "wave refined",
        "g": 1.1,
        "m": 0,
        "dt": 0.025
      },
      "E0": 12.96,
      "maxE": 0.000088977778298117,
      "maxField": 0.6821076322733558,
      "initial": {
        "meanNear": 2.982094577088589,
        "medianRatio": 1.8418012277085265,
        "goldenRatioWindow": 0,
        "goldenAngleWindow": 0.08333333333333333
      },
      "late": {
        "meanNear": 3.0871200811798842,
        "medianRatio": 1.5311475097606366,
        "goldenRatioWindow": 0.10677083333333333,
        "goldenAngleWindow": 0.049479166666666664
      },
      "spec": {
        "peaks": [
          0.5767986848270877,
          0.6817741177019477,
          0.7664832859137017,
          0.84274389067584,
          0.9256031182752441,
          1.0477201859512384,
          1.124100157516038,
          1.2114647480333,
          1.2891537895678418,
          1.3768131696654018,
          1.5253543906759828,
          1.6673450989000522
        ],
        "linearResidual": 0.023952566698654355,
        "logResidual": 0.03430166898491744,
        "strongest": 1.1351457830353744
      },
      "geometrySamples": 384
    },
    {
      "o": {
        "seed": 41,
        "label": "wave larger",
        "g": 1.1,
        "m": 0,
        "N": 32,
        "M": 21
      },
      "E0": 22.68,
      "maxE": 0.0002672499215987632,
      "maxField": 0.6933256361096695,
      "initial": {
        "meanNear": 3.346550020454807,
        "medianRatio": 1.7331895107923243,
        "goldenRatioWindow": 0.047619047619047616,
        "goldenAngleWindow": 0.047619047619047616
      },
      "late": {
        "meanNear": 3.4703967929500683,
        "medianRatio": 1.45011701282873,
        "goldenRatioWindow": 0.11904761904761904,
        "goldenAngleWindow": 0.06101190476190476
      },
      "spec": {
        "peaks": [
          0.3491589420728767,
          0.4613614488165157,
          0.6487883197797382,
          0.860882218585825,
          0.9521328132015495,
          1.042699717070374,
          1.1499432264378435,
          1.2350377807937643,
          1.3414557659515052,
          1.427639618449488,
          1.688977799112328,
          1.8615482239720642
        ],
        "linearResidual": 0.03793898290666068,
        "logResidual": 0.08310600601118927,
        "strongest": 1.227184630308513
      },
      "geometrySamples": 672
    }
  ],
  "poissonPlane": {
    "medianRatio": 1.4142135623730951,
    "goldenRatioWindow": 0.09515270472231224,
    "goldenAngleWindow": 0.06366197723675814
  },
  "refinement": 2.981619347549475
}
```
## Executable source
Save as u57.js, run node u57.js (no dependencies).
```js
function experiment(){
 const pi=Math.PI, phi=(1+Math.sqrt(5))/2;
 function rng(seed){let a=seed>>>0;return ()=>{a=(Math.imul(a,1664525)+1013904223)>>>0;return (a+.5)/4294967296}}
 function fftPower(x){let n=x.length,r=Float64Array.from(x,(v,i)=>v*(.5-.5*Math.cos(2*pi*i/(n-1)))),im=new Float64Array(n);for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=r[i];r[i]=r[j];r[j]=t}}for(let len=2;len<=n;len*=2){for(let j=0;j<len/2;j++){let c=Math.cos(-2*pi*j/len),s=Math.sin(-2*pi*j/len);for(let i=j;i<n;i+=len){let k=i+len/2,a=c*r[k]-s*im[k],b=s*r[k]+c*im[k];r[k]=r[i]-a;im[k]=im[i]-b;r[i]+=a;im[i]+=b}}}return Array.from(r.slice(0,n/2),(v,i)=>v*v+im[i]*im[i])}
 function summarizeSpec(series,dt){let p=fftPower(series[0]);for(let j=1;j<series.length;j++){let v=fftPower(series[j]);for(let i=0;i<p.length;i++)p[i]+=v[i]}let dw=2*pi/(series[0].length*dt),ids=[];for(let i=2;i<p.length-1&&i*dw<4;i++)if(i*dw>.08&&p[i]>p[i-1]&&p[i]>p[i+1])ids.push(i);ids.sort((a,b)=>p[b]-p[a]);let max=p[ids[0]]||0;let chosen=ids.filter(i=>p[i]>=.02*max).slice(0,12).sort((a,b)=>a-b);let w=chosen.map(i=>{let a=Math.log(Math.max(p[i-1],1e-100)),b=Math.log(p[i]),c=Math.log(Math.max(p[i+1],1e-100));return (i+.5*(a-c)/(a-2*b+c))*dw});function fit(v){if(v.length<4)return null;let n=v.length,mean=v.reduce((a,b)=>a+b,0)/n,mid=(n-1)/2,s=0,d=0;for(let i=0;i<n;i++){s+=(i-mid)*(v[i]-mean);d+=(i-mid)**2}let b=s/d;return Math.sqrt(v.reduce((a,z,i)=>a+(z-mean-b*(i-mid))**2,0)/n)/(v[n-1]-v[0])}return {peaks:w,linearResidual:fit(w),logResidual:fit(w.map(Math.log)),strongest:ids.length?ids[0]*dw:null}}
 function simulate(o){
 let {seed,N=24,M=12,dt=.05,g=1.1,m=0,beta=.15,power=0}=o,L=N,V=N*N,steps=Math.round(204.8/dt),stride=Math.round(.1/dt),rng0=rng(seed),wrap=x=>((x%L)+L)%L,min=x=>x-L*Math.round(x/L);
 let u=new Float64Array(V),v=new Float64Array(V),fu=new Float64Array(V),q=new Float64Array(M),w=new Float64Array(M),fq=new Float64Array(M),x=new Float64Array(M),y=new Float64Array(M),vx=new Float64Array(M),vy=new Float64Array(M),fx=new Float64Array(M),fy=new Float64Array(M);
 let plus=new Int32Array(V),minus=new Int32Array(V),up=new Int32Array(V),down=new Int32Array(V);for(let j=0;j<N;j++)for(let i=0;i<N;i++){let k=j*N+i;plus[k]=j*N+(i+1)%N;minus[k]=j*N+(i+N-1)%N;up[k]=((j+1)%N)*N+i;down[k]=((j+N-1)%N)*N+i}
 for(let i=0;i<M;i++){x[i]=L*rng0();y[i]=L*rng0();vx[i]=rng0()-.5;vy[i]=rng0()-.5;w[i]=2*rng0()-1}
 let mx=vx.reduce((a,b)=>a+b,0)/M,my=vy.reduce((a,b)=>a+b,0)/M;for(let i=0;i<M;i++){vx[i]-=mx;vy[i]-=my}
 let sk=Math.sqrt(.12*M/vx.reduce((a,z,i)=>a+z*z+vy[i]*vy[i],0)),sq=Math.sqrt(1.2*M/w.reduce((a,z)=>a+z*z,0));for(let i=0;i<M;i++){vx[i]*=sk;vy[i]*=sk;w[i]*=sq}
 const mass=8,om2=1.4,soft=1.2,A=power?.02*(L/Math.sqrt(M))**(power+1)/power:0;
 function basis(t){return [(1-t)**3/6,(3*t**3-6*t*t+4)/6,(-3*t**3+3*t*t+3*t+1)/6,t**3/6]}
 function deriv(t){return [-.5*(1-t)**2,1.5*t*t-2*t,-1.5*t*t+t+.5,.5*t*t]}
 function forces(){let P=0,field=0,os=0,pair=0;for(let k=0;k<V;k++){fu[k]=u[plus[k]]+u[minus[k]]+u[up[k]]+u[down[k]]-(4+m*m)*u[k];field+=.5*((u[plus[k]]-u[k])**2+(u[up[k]]-u[k])**2+m*m*u[k]**2)}
 fx.fill(0);fy.fill(0);for(let a=0;a<M;a++){let X=Math.floor(x[a]),Y=Math.floor(y[a]),tx=x[a]-X,ty=y[a]-Y,bx=basis(tx),by=basis(ty),dx=deriv(tx),dy=deriv(ty),S=0,Sx=0,Sy=0;
 if(g)for(let j=0;j<4;j++)for(let i=0;i<4;i++){let k=((Y+j-1+N)%N)*N+(X+i-1+N)%N,z=u[k];S+=bx[i]*by[j]*z;Sx+=dx[i]*by[j]*z;Sy+=bx[i]*dy[j]*z}
 let e=q[a]-g*S,f=om2*g*e;fq[a]=-om2*e-beta*q[a]**3;fx[a]=f*Sx;fy[a]=f*Sy;os+=.5*om2*e*e+.25*beta*q[a]**4;
 if(g)for(let j=0;j<4;j++)for(let i=0;i<4;i++){let k=((Y+j-1+N)%N)*N+(X+i-1+N)%N;fu[k]+=f*bx[i]*by[j]}}
 if(power)for(let a=0;a<M;a++)for(let b=0;b<a;b++){let X=pi*(x[a]-x[b])/L,Y=pi*(y[a]-y[b])/L,r2=soft*soft+(L/pi)**2*(Math.sin(X)**2+Math.sin(Y)**2),coef=.5*power*A*r2**(-power/2-1)*(L/pi);let Xf=coef*Math.sin(2*X),Yf=coef*Math.sin(2*Y);fx[a]+=Xf;fx[b]-=Xf;fy[a]+=Yf;fy[b]-=Yf;pair+=A*r2**(-power/2)}
 return {P:field+os+pair,field,os,pair}}
 function energy(p){let kin=0;for(let k=0;k<V;k++)kin+=.5*v[k]**2;for(let i=0;i<M;i++)kin+=.5*(w[i]**2+mass*(vx[i]**2+vy[i]**2));return kin+p.P}
 function geometry(){let near=[],rat=[],angles=[];for(let a=0;a<M;a++){let d=[];for(let b=0;b<M;b++)if(a!==b){let X=min(x[b]-x[a]),Y=min(y[b]-y[a]);d.push([Math.hypot(X,Y),X,Y])}d.sort((a,b)=>a[0]-b[0]);let A=d[0],B=d[1];near.push(A[0]);rat.push(B[0]/Math.max(A[0],1e-12));angles.push(Math.acos(Math.max(-1,Math.min(1,(A[1]*B[1]+A[2]*B[2])/(A[0]*B[0]+1e-30)))))}return {near,rat,angles}}
 let P=forces(),E0=energy(P),maxE=0,maxField=0,series=Array.from({length:M},()=>[]),near=[],rat=[],angles=[],initial=geometry();
 for(let t=0;t<steps;t++){for(let k=0;k<V;k++){v[k]+=.5*dt*fu[k];u[k]+=dt*v[k]}for(let i=0;i<M;i++){w[i]+=.5*dt*fq[i];vx[i]+=.5*dt*fx[i]/mass;vy[i]+=.5*dt*fy[i]/mass;q[i]+=dt*w[i];x[i]=wrap(x[i]+dt*vx[i]);y[i]=wrap(y[i]+dt*vy[i])}P=forces();for(let k=0;k<V;k++)v[k]+=.5*dt*fu[k];for(let i=0;i<M;i++){w[i]+=.5*dt*fq[i];vx[i]+=.5*dt*fx[i]/mass;vy[i]+=.5*dt*fy[i]/mass}
 if((t+1)%stride===0)for(let i=0;i<M;i++)series[i].push(w[i]);
 if(t%32===0||t===steps-1){maxE=Math.max(maxE,Math.abs(energy(P)-E0)/E0);let fe=P.field+v.reduce((a,z)=>a+.5*z*z,0);maxField=Math.max(maxField,fe/E0)}
 if(t>=steps/2&&(t+1)%(32*stride)===0){let a=geometry();near.push(...a.near);rat.push(...a.rat);angles.push(...a.angles)}}
 function avg(a){return a.reduce((s,z)=>s+z,0)/a.length}function median(a){let b=[...a].sort((a,b)=>a-b),n=b.length;return (b[(n-1)>>1]+b[n>>1])/2}function geom(a){return {meanNear:avg(a.near),medianRatio:median(a.rat),goldenRatioWindow:avg(a.rat.map(z=>Math.abs(z-phi)<.1?1:0)),goldenAngleWindow:avg(a.angles.map(z=>Math.abs(z-2*pi/phi**2)<.1?1:0))}}
 if(!Number.isFinite(maxE)||maxE>.025||series[0].length!==2048)throw Error("bad integration "+JSON.stringify([o,maxE,series[0].length]));
 return {o,E0,maxE,maxField,initial:geom(initial),late:geom({near,rat,angles}),spec:summarizeSpec(series,.1),geometrySamples:near.length}
 }
 let rows=[];for(let seed of [41,42,43,44])for(let p of [{label:"wave",g:1.1,m:0},{label:"massive",g:1.1,m:.6},{label:"free",g:0,m:0},{label:"power1",g:0,power:1},{label:"power2",g:0,power:2}])rows.push(simulate({seed,...p}));rows.push(simulate({seed:41,label:"wave refined",g:1.1,m:0,dt:.025}));rows.push(simulate({seed:41,label:"wave larger",g:1.1,m:0,N:32,M:21}));
 const mean=a=>a.reduce((s,z)=>s+z,0)/a.length,summary={};for(let label of ["wave","massive","free","power1","power2"]){let r=rows.filter(z=>z.o.label===label),s=r.filter(z=>z.spec.logResidual!==null);summary[label]={maxE:Math.max(...r.map(z=>z.maxE)),maxField:mean(r.map(z=>z.maxField)),meanNear:mean(r.map(z=>z.late.meanNear)),medianRatio:mean(r.map(z=>z.late.medianRatio)),goldenRatioWindow:mean(r.map(z=>z.late.goldenRatioWindow)),goldenAngleWindow:mean(r.map(z=>z.late.goldenAngleWindow)),peakCount:mean(r.map(z=>z.spec.peaks.length)),fitCount:s.length,linearResidual:s.length?mean(s.map(z=>z.spec.linearResidual)):null,logResidual:s.length?mean(s.map(z=>z.spec.logResidual)):null,strongest:mean(r.map(z=>z.spec.strongest))}}
 let base=rows[0],fine=rows[20];if(fine.maxE>base.maxE*.4)throw Error("refinement not second order "+base.maxE+" "+fine.maxE);
 return {summary,rows,poissonPlane:{medianRatio:Math.sqrt(2),goldenRatioWindow:1/(phi-.1)**2-1/(phi+.1)**2,goldenAngleWindow:.2/pi},refinement:base.maxE/fine.maxE}
}
console.log(JSON.stringify(experiment(),null,2));
```
