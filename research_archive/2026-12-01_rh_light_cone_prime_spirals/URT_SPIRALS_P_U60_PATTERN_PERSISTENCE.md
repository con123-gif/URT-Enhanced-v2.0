# P-U60 — lifetime and local spectra of spontaneously generated screened-wave structures
2026-12-04. Independent RH physics research, manager handoff, P1 open. Resume P-U59 commit 294b75d1df7e877d251660fa7047c8cc9fdc95cd (verified commit and live note read). Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board f7429cea (M67), URT_SPIRALS bf50a2e6, interactions 63cdcb79, SC65 104acf3e (relevant head/tail, not exhaustive historical audit). Local AGENTS 404. Board assigns screened nonlocal optical relative rotation; this bounded continuation finishes prior 1D pattern-birth question before a transverse extension. Separate lane, no Cathedral gates, workflows, schedules or peers edited. No CI replay claimed.

Hypothesis: density peaks born through reciprocal screened wave instability behave as persistent resonators, not merely transient fluctuations. Test with the P-U59 Hamiltonian, dimensionless periodic nearest-neighbor lattice, g=c=rho=1; independently evolving complex matter amplitude and real massive wave field. Baseline mu=1 K=1.25. No prime, zeta, golden inputs. Exact conserved H=sum [|psi_(i+1)-psi_i|²/2+g rho_i²/2+p_i²/2+c²(u_(i+1)-u_i)²/2+mu²u_i²/2-Ku_i rho_i]. Norm conserved by global U(1); no real-time damping. K=0 uncoupled and K=.8 below instability controls. Generic local contact control g_eff=g-K²/mu² matches zero-frequency zero-wavenumber susceptibility but not finite-wavevector response, removes mediator. Its initial energy is not matched in full phase space. Four independently randomized small amplitude and phase seeds, size and timestep checks; selected parameters not fitted. FFT Strang splitting A/2 B A/2 where A is matter hopping and mediator kinetic drift, B is site potential phase and mediator kick. Exact subflow norm preservation; energy error normalized by sum of absolute initial energy components.

A peak is a strict local density maximum above threshold 1.5, with quadratic subgrid interpolation. Sample every .25 time units, discard first 40 of total 200. Greedy nearest distance matching on circle within 1 lattice site per sample, no bridging missed detections. A track duration is an observed lower bound with left/right censoring; peak identity can switch in crowded interactions, so this is not a particle trajectory or physical lifetime. Coverage20/50 are fraction of all peak samples belonging to tracks spanning >=20/50 time units; not independent observations. Repeat thresholds 1.2 and 2. Random null: independently cyclically translate each snapshot by uniform random integer (5 seeds), preserving all within-frame peaks and separations but destroying coherent trajectories. Local resonance diagnostic: for tracks with >=256 samples, take consecutive nonoverlapping 128 sample windows, remove mean and linear trend, Hann taper, FFT; search positive bins 1..32, require repeat within one bin, both k>=2, both dominant bin fraction >=.3 of the inspected band. Bin resolution angular frequency 2pi/32; deliberately excludes lowest bin from success. This is exploratory, no multiple-testing correction, no independent mode excitation or eigenvector estimate; frequencies are NOT claimed normal modes. A stationary solution psi=e^(-i omega t)f, u=K(mu²+c²D)^(-1)|f|², p=0 has time-independent density even with nonzero carrier omega. A density spectrum is therefore neither necessary nor sufficient evidence of internal resonances. Independent physical test would excite a settled localized profile weakly and measure linear response with two separate receivers, against shifted snapshots and local controls.

Numerical receipt below, executed in JS sandbox. Assertions require relative norm error <1e-9, normalized energy error <.01, finite variance. This tests observation-window persistence and candidate spectral stability only. No laboratory evidence, no RH inference, no universal threshold, direct RH/golden tunnel geometry not tested in this cycle (P-U58 retained). Finite size/time, 1D nonrelativistic matter envelope, numerical tracking and frequency selection, finite seeds and no independent audit; not a claim of literature novelty. Manager: do not treat density peaks as independent arithmetic oscillators on the basis of these diagnostics. No substantial fundamental discovery. Next follow current M67 assignment: extend reciprocal screened field to 2D and derive/test relative angular motion with conserved norm/energy, contrast with matched local and repulsive responses; use golden and prime winding only as imposed null comparisons, not model inputs. No routine notification.

## Executed numerical receipt
```json
[
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.00011896139295171158,
    "nerr": 1.4876988529977098e-13,
    "track": {
      "meanPeaks": 6.644305772230889,
      "tracks": 213,
      "medianObservedTime": 0.75,
      "maxObservedTime": 41.5,
      "coverage20": 0.30265320497769427,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "threshold1_2": {
      "meanPeaks": 6.72386895475819,
      "tracks": 224,
      "medianObservedTime": 0.75,
      "maxObservedTime": 41.5,
      "coverage20": 0.29907192575406033,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "threshold2": {
      "meanPeaks": 6.416536661466458,
      "tracks": 187,
      "medianObservedTime": 1,
      "maxObservedTime": 41.5,
      "coverage20": 0.3112083637247751,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1,
    "lateVariance": 3.8580653706856816
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 2,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.00006455259495650225,
    "nerr": 1.6209256159527285e-13,
    "track": {
      "meanPeaks": 7.227769110764431,
      "tracks": 232,
      "medianObservedTime": 0.5,
      "maxObservedTime": 81.25,
      "coverage20": 0.4493848478307792,
      "coverage50": 0.178717893373624,
      "longTracks": 2,
      "repeatSpectralPeak": 1,
      "repeatBins": [
        [
          3,
          3
        ]
      ],
      "rightCensored": 6,
      "leftCensored": 7
    },
    "threshold1_2": {
      "meanPeaks": 7.34009360374415,
      "tracks": 250,
      "medianObservedTime": 0.5,
      "maxObservedTime": 81.25,
      "coverage20": 0.44250797024442085,
      "coverage50": 0.17598299681190224,
      "longTracks": 2,
      "repeatSpectralPeak": 1,
      "repeatBins": [
        [
          3,
          3
        ]
      ],
      "rightCensored": 6,
      "leftCensored": 8
    },
    "threshold2": {
      "meanPeaks": 7.093603744149766,
      "tracks": 214,
      "medianObservedTime": 0.5,
      "maxObservedTime": 81.25,
      "coverage20": 0.4578843193314273,
      "coverage50": 0.1820980866505388,
      "longTracks": 2,
      "repeatSpectralPeak": 1,
      "repeatBins": [
        [
          3,
          3
        ]
      ],
      "rightCensored": 6,
      "leftCensored": 7
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1.25,
    "lateVariance": 2.4707467145458457
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 3,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.00009360266735790787,
    "nerr": 1.5942802633617248e-13,
    "track": {
      "meanPeaks": 7.173166926677067,
      "tracks": 232,
      "medianObservedTime": 0.5,
      "maxObservedTime": 53,
      "coverage20": 0.4025663331883428,
      "coverage50": 0.13679860809047412,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 7,
      "leftCensored": 9
    },
    "threshold1_2": {
      "meanPeaks": 7.332293291731669,
      "tracks": 247,
      "medianObservedTime": 0.5,
      "maxObservedTime": 53,
      "coverage20": 0.39680851063829786,
      "coverage50": 0.13382978723404254,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 7,
      "leftCensored": 10
    },
    "threshold2": {
      "meanPeaks": 6.937597503900156,
      "tracks": 202,
      "medianObservedTime": 0.75,
      "maxObservedTime": 53,
      "coverage20": 0.39284911176073756,
      "coverage50": 0.14144366988981336,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 7,
      "leftCensored": 8
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1.25,
    "lateVariance": 3.2300642386950096
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 4,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.00018545669786303932,
    "nerr": 1.91402449445377e-13,
    "track": {
      "meanPeaks": 6.957878315132605,
      "tracks": 226,
      "medianObservedTime": 0.75,
      "maxObservedTime": 46.5,
      "coverage20": 0.38408071748878925,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 8
    },
    "threshold1_2": {
      "meanPeaks": 7.180967238689548,
      "tracks": 249,
      "medianObservedTime": 0.75,
      "maxObservedTime": 46.5,
      "coverage20": 0.3721485987399522,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 9
    },
    "threshold2": {
      "meanPeaks": 6.58034321372855,
      "tracks": 191,
      "medianObservedTime": 0.75,
      "maxObservedTime": 46.5,
      "coverage20": 0.38572783309625414,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 8
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1.25,
    "lateVariance": 3.9101548819359
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 1.25,
    "mu": 1,
    "contact": true,
    "T": 200,
    "err": 0.0007296696411639191,
    "nerr": 2.220446049250313e-13,
    "track": {
      "meanPeaks": 21.574102964118566,
      "tracks": 136,
      "medianObservedTime": 1.75,
      "maxObservedTime": 160,
      "coverage20": 0.9156121194591077,
      "coverage50": 0.8475667076433582,
      "longTracks": 21,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          6,
          5
        ],
        [
          7,
          6
        ]
      ],
      "rightCensored": 20,
      "leftCensored": 24
    },
    "threshold1_2": {
      "meanPeaks": 22.550702028081123,
      "tracks": 190,
      "medianObservedTime": 1.25,
      "maxObservedTime": 160,
      "coverage20": 0.8882047734347976,
      "coverage50": 0.8439986163957108,
      "longTracks": 21,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          6,
          5
        ],
        [
          7,
          6
        ]
      ],
      "rightCensored": 22,
      "leftCensored": 24
    },
    "threshold2": {
      "meanPeaks": 20.453978159126365,
      "tracks": 128,
      "medianObservedTime": 4,
      "maxObservedTime": 160,
      "coverage20": 0.8770498055068263,
      "coverage50": 0.7920067119212875,
      "longTracks": 19,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          7,
          6
        ],
        [
          6,
          6
        ]
      ],
      "rightCensored": 17,
      "leftCensored": 22
    },
    "randomCoverage20": 0,
    "randomMaxTime": 2.75,
    "lateVariance": 2.1659800097342723
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 2,
    "K": 1.25,
    "mu": 1,
    "contact": true,
    "T": 200,
    "err": 0.0007794477335942489,
    "nerr": 2.404743071338089e-13,
    "track": {
      "meanPeaks": 20.61310452418097,
      "tracks": 238,
      "medianObservedTime": 1.5,
      "maxObservedTime": 160,
      "coverage20": 0.8148792855521078,
      "coverage50": 0.6906077348066298,
      "longTracks": 16,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          8,
          8
        ],
        [
          6,
          7
        ]
      ],
      "rightCensored": 16,
      "leftCensored": 23
    },
    "threshold1_2": {
      "meanPeaks": 22.433697347893915,
      "tracks": 319,
      "medianObservedTime": 1.5,
      "maxObservedTime": 160,
      "coverage20": 0.7981223922114047,
      "coverage50": 0.6705146036161335,
      "longTracks": 16,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          8,
          8
        ],
        [
          6,
          7
        ]
      ],
      "rightCensored": 17,
      "leftCensored": 25
    },
    "threshold2": {
      "meanPeaks": 18.775351014040563,
      "tracks": 189,
      "medianObservedTime": 2.25,
      "maxObservedTime": 160,
      "coverage20": 0.8229331117573744,
      "coverage50": 0.7307852098047362,
      "longTracks": 14,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          8,
          8
        ],
        [
          6,
          7
        ]
      ],
      "rightCensored": 16,
      "leftCensored": 22
    },
    "randomCoverage20": 0,
    "randomMaxTime": 2.5,
    "lateVariance": 2.268919411399179
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 3,
    "K": 1.25,
    "mu": 1,
    "contact": true,
    "T": 200,
    "err": 0.0007100328600298416,
    "nerr": 2.204902926905561e-13,
    "track": {
      "meanPeaks": 20.702028081123245,
      "tracks": 187,
      "medianObservedTime": 1.5,
      "maxObservedTime": 160,
      "coverage20": 0.8916352675207234,
      "coverage50": 0.8164280331574981,
      "longTracks": 19,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          6,
          7
        ],
        [
          10,
          10
        ]
      ],
      "rightCensored": 20,
      "leftCensored": 22
    },
    "threshold1_2": {
      "meanPeaks": 22.057722308892355,
      "tracks": 274,
      "medianObservedTime": 1.25,
      "maxObservedTime": 160,
      "coverage20": 0.8430582077940448,
      "coverage50": 0.7702807836480656,
      "longTracks": 20,
      "repeatSpectralPeak": 2,
      "repeatBins": [
        [
          6,
          7
        ],
        [
          10,
          10
        ]
      ],
      "rightCensored": 21,
      "leftCensored": 22
    },
    "threshold2": {
      "meanPeaks": 19.3213728549142,
      "tracks": 139,
      "medianObservedTime": 3.75,
      "maxObservedTime": 160,
      "coverage20": 0.8839725474364151,
      "coverage50": 0.6634638675817521,
      "longTracks": 15,
      "repeatSpectralPeak": 1,
      "repeatBins": [
        [
          10,
          10
        ]
      ],
      "rightCensored": 18,
      "leftCensored": 21
    },
    "randomCoverage20": 0,
    "randomMaxTime": 2.5,
    "lateVariance": 2.1532349490390597
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 4,
    "K": 1.25,
    "mu": 1,
    "contact": true,
    "T": 200,
    "err": 0.0006603053214535164,
    "nerr": 2.1804780203638074e-13,
    "track": {
      "meanPeaks": 20.82059282371295,
      "tracks": 147,
      "medianObservedTime": 1.75,
      "maxObservedTime": 160,
      "coverage20": 0.9183275887906489,
      "coverage50": 0.8392027573804886,
      "longTracks": 20,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 17,
      "leftCensored": 22
    },
    "threshold1_2": {
      "meanPeaks": 21.95631825273011,
      "tracks": 226,
      "medianObservedTime": 1.25,
      "maxObservedTime": 160,
      "coverage20": 0.8946994457865568,
      "coverage50": 0.8047463407702146,
      "longTracks": 20,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 21,
      "leftCensored": 23
    },
    "threshold2": {
      "meanPeaks": 19.599063962558503,
      "tracks": 117,
      "medianObservedTime": 4.75,
      "maxObservedTime": 160,
      "coverage20": 0.8872880681365916,
      "coverage50": 0.7243492796306614,
      "longTracks": 15,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 17,
      "leftCensored": 22
    },
    "randomCoverage20": 0,
    "randomMaxTime": 2.25,
    "lateVariance": 2.2294220452987186
  },
  {
    "N": 128,
    "dt": 0.025,
    "seed": 1,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.000035972054367030945,
    "nerr": 1.6409096303959814e-13,
    "track": {
      "meanPeaks": 6.655226209048362,
      "tracks": 212,
      "medianObservedTime": 0.75,
      "maxObservedTime": 87.25,
      "coverage20": 0.29324894514767935,
      "coverage50": 0.08204406938584154,
      "longTracks": 1,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "threshold1_2": {
      "meanPeaks": 6.733229329173167,
      "tracks": 226,
      "medianObservedTime": 0.75,
      "maxObservedTime": 87.25,
      "coverage20": 0.28985171455050973,
      "coverage50": 0.08109360518999073,
      "longTracks": 1,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "threshold2": {
      "meanPeaks": 6.4477379095163805,
      "tracks": 191,
      "medianObservedTime": 0.75,
      "maxObservedTime": 87.25,
      "coverage20": 0.30050810549237844,
      "coverage50": 0.08468424872973628,
      "longTracks": 1,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 4,
      "leftCensored": 11
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1,
    "lateVariance": 3.830311638120141
  },
  {
    "N": 256,
    "dt": 0.05,
    "seed": 1,
    "K": 1.25,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 0.00009457644063630968,
    "nerr": 2.0872192862952943e-13,
    "track": {
      "meanPeaks": 14.683307332293293,
      "tracks": 451,
      "medianObservedTime": 1,
      "maxObservedTime": 60.25,
      "coverage20": 0.388652783680408,
      "coverage50": 0.025711857203569912,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 9,
      "leftCensored": 19
    },
    "threshold1_2": {
      "meanPeaks": 15.042121684867395,
      "tracks": 501,
      "medianObservedTime": 0.75,
      "maxObservedTime": 60.25,
      "coverage20": 0.37938187098112425,
      "coverage50": 0.025098527276498653,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 9,
      "leftCensored": 19
    },
    "threshold2": {
      "meanPeaks": 14.174726989079563,
      "tracks": 415,
      "medianObservedTime": 1.25,
      "maxObservedTime": 60.25,
      "coverage20": 0.3913713405238829,
      "coverage50": 0.026634382566585957,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 9,
      "leftCensored": 19
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1.5,
    "lateVariance": 3.5816296719436194
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 0.8,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 2.3200021342052626e-8,
    "nerr": 5.10702591327572e-15,
    "track": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "threshold1_2": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "threshold2": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "randomCoverage20": 0,
    "randomMaxTime": 0,
    "lateVariance": 0.000022882549345471855
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 0,
    "mu": 1,
    "contact": false,
    "T": 200,
    "err": 4.4608265788735514e-8,
    "nerr": 1.0103029524088925e-14,
    "track": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "threshold1_2": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "threshold2": {
      "meanPeaks": 0,
      "tracks": 0,
      "medianObservedTime": null,
      "maxObservedTime": 0,
      "coverage20": 0,
      "coverage50": 0,
      "longTracks": 0,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 0,
      "leftCensored": 0
    },
    "randomCoverage20": 0,
    "randomMaxTime": 0,
    "lateVariance": 0.0000341879558208368
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 1.25,
    "mu": 0.7,
    "contact": false,
    "T": 200,
    "err": 0.000321909038402167,
    "nerr": 2.2359891715950653e-13,
    "track": {
      "meanPeaks": 7.503900156006241,
      "tracks": 283,
      "medianObservedTime": 0.5,
      "maxObservedTime": 80,
      "coverage20": 0.4871101871101871,
      "coverage50": 0.2257796257796258,
      "longTracks": 3,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 6,
      "leftCensored": 11
    },
    "threshold1_2": {
      "meanPeaks": 8.215288611544462,
      "tracks": 366,
      "medianObservedTime": 0.75,
      "maxObservedTime": 80,
      "coverage20": 0.4449297379415116,
      "coverage50": 0.2062286365362704,
      "longTracks": 3,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 7,
      "leftCensored": 12
    },
    "threshold2": {
      "meanPeaks": 7.095163806552262,
      "tracks": 222,
      "medianObservedTime": 0.5,
      "maxObservedTime": 80,
      "coverage20": 0.5131926121372031,
      "coverage50": 0.23878627968337732,
      "longTracks": 3,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 11
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1.25,
    "lateVariance": 4.544663050183436
  },
  {
    "N": 128,
    "dt": 0.05,
    "seed": 1,
    "K": 1.65,
    "mu": 1.4,
    "contact": false,
    "T": 200,
    "err": 0.0001387984763785492,
    "nerr": 1.4144241333724494e-13,
    "track": {
      "meanPeaks": 7.931357254290171,
      "tracks": 166,
      "medianObservedTime": 1,
      "maxObservedTime": 88,
      "coverage20": 0.6433910306845004,
      "coverage50": 0.2053501180173092,
      "longTracks": 2,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 10
    },
    "threshold1_2": {
      "meanPeaks": 8.229329173166926,
      "tracks": 200,
      "medianObservedTime": 0.75,
      "maxObservedTime": 88,
      "coverage20": 0.6206635071090048,
      "coverage50": 0.19791469194312797,
      "longTracks": 2,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 6,
      "leftCensored": 10
    },
    "threshold2": {
      "meanPeaks": 7.344773790951638,
      "tracks": 145,
      "medianObservedTime": 1.5,
      "maxObservedTime": 88,
      "coverage20": 0.5331350892098555,
      "coverage50": 0.16036533559898045,
      "longTracks": 1,
      "repeatSpectralPeak": 0,
      "repeatBins": [],
      "rightCensored": 5,
      "leftCensored": 9
    },
    "randomCoverage20": 0,
    "randomMaxTime": 1,
    "lateVariance": 3.1371983607288465
  }
]
```

## Reproduction (Node.js, no dependencies)
```js
function experiment(){
const avg=a=>a.reduce((s,x)=>s+x,0)/Math.max(1,a.length);
const median=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[(a.length-1)>>1]:null};
const rng=seed=>()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
function fft(re,im,inv=false){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}for(let m=2;m<=n;m*=2){const a=(inv?2:-2)*Math.PI/m;for(let k=0;k<m/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k);for(let i=k;i<n;i+=m){let j=i+m/2,r=c*re[j]-s*im[j],t=s*re[j]+c*im[j];re[j]=re[i]-r;im[j]=im[i]-t;re[i]+=r;im[i]+=t}}}if(inv)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n}}
function peakList(r,threshold){let a=[];for(let i=0;i<r.length;i++){let l=r[(i+r.length-1)%r.length],v=r[i],h=r[(i+1)%r.length];if(v>threshold&&v>l&&v>h){let x=.5*(l-h)/(l-2*v+h);a.push({x:(i+x+r.length)%r.length,v:v-.25*(l-h)*x})}}return a}
function spec(a){let n=128;let y=a.slice(0,n),m=avg(y),b=y.reduce((s,v,i)=>s+(i-(n-1)/2)*(v-m),0)/(n*(n*n-1)/12),r=y.map((v,i)=>(v-m-b*(i-(n-1)/2))*.5*(1-Math.cos(2*Math.PI*i/(n-1)))),z=Array(n).fill(0);fft(r,z);let p=r.slice(1,33).map((v,i)=>v*v+z[i+1]*z[i+1]),k=p.indexOf(Math.max(...p))+1;return {k,frac:p[k-1]/Math.max(1e-30,p.reduce((a,b)=>a+b,0))}}
function track(frames,threshold,shuffle=0){let N=frames[0].length,rand=rng(901+shuffle),active=[],all=[],total=0;for(let j=0;j<frames.length;j++){let f=frames[j],shift=shuffle?Math.floor(rand()*N):0,p=peakList(f,threshold).map(v=>({...v,x:(v.x+shift)%N}));total+=p.length;let edges=[];for(let i=0;i<active.length;i++)for(let k=0;k<p.length;k++){let d=Math.abs(active[i].x-p[k].x);d=Math.min(d,N-d);if(d<=1)edges.push([d,i,k])}edges.sort((a,b)=>a[0]-b[0]);let used=new Set(),seen=new Set(),next=[];for(const [,i,k] of edges){if(used.has(i)||seen.has(k))continue;used.add(i);seen.add(k);let t=active[i];t.x=p[k].x;t.a.push(p[k].v);next.push(t)}for(let i=0;i<active.length;i++)if(!used.has(i))all.push(active[i]);for(let k=0;k<p.length;k++)if(!seen.has(k))next.push({x:p[k].x,a:[p[k].v],start:j});active=next}all.push(...active);let lengths=all.map(t=>t.a.length),long=all.filter(t=>t.a.length>=256),pairs=long.map(t=>[spec(t.a.slice(0,128)),spec(t.a.slice(128,256))]);let matched=pairs.filter(([a,b])=>Math.abs(a.k-b.k)<=1&&a.k>=2&&b.k>=2&&a.frac>=.3&&b.frac>=.3);return {meanPeaks:total/frames.length,tracks:all.length,medianObservedTime:median(lengths.map(n=>(n-1)*.25)),maxObservedTime:Math.max(0,...lengths.map(n=>(n-1)*.25)),coverage20:all.filter(t=>t.a.length>=81).reduce((s,t)=>s+t.a.length,0)/Math.max(1,total),coverage50:all.filter(t=>t.a.length>=201).reduce((s,t)=>s+t.a.length,0)/Math.max(1,total),longTracks:long.length,repeatSpectralPeak:matched.length,repeatBins:matched.map(([a,b])=>[a.k,b.k]),rightCensored:active.length,leftCensored:all.filter(t=>t.start===0).length}}
function run({N=128,dt=.05,seed=1,K=1.25,mu=1,contact=false,T=200}){let rand=rng(seed),g=1,c=1,ge=g-K*K/(mu*mu),r=new Float64Array(N),z=new Float64Array(N),u=new Float64Array(N).fill(contact?0:K/(mu*mu)),p=new Float64Array(N),rho=new Float64Array(N),a=Array.from({length:N},()=>1+.01*(2*rand()-1)),am=avg(a),D=Array.from({length:N},(_,i)=>4*Math.sin(Math.PI*i/N)**2),co=D.map(d=>Math.cos(dt*d/4)),si=D.map(d=>-Math.sin(dt*d/4));for(let i=0;i<N;i++){let v=.01*(2*rand()-1);r[i]=Math.sqrt(a[i]/am)*Math.cos(v);z[i]=Math.sqrt(a[i]/am)*Math.sin(v)}
function den(){for(let i=0;i<N;i++)rho[i]=r[i]**2+z[i]**2}
function H(){den();let h=[0,0,0,0,0];for(let i=0;i<N;i++){let j=(i+1)%N;h[0]+=.5*((r[j]-r[i])**2+(z[j]-z[i])**2);h[1]+=.5*(contact?ge:g)*rho[i]**2;if(!contact){h[2]+=.5*p[i]**2;h[3]+=.5*(c*c*(u[j]-u[i])**2+mu*mu*u[i]**2);h[4]-=K*u[i]*rho[i]}}return [h.reduce((s,v)=>s+v,0),h.reduce((s,v)=>s+Math.abs(v),0),rho.reduce((s,v)=>s+v,0)]}
function A(){fft(r,z);for(let i=0;i<N;i++){let x=r[i],y=z[i];r[i]=co[i]*x-si[i]*y;z[i]=si[i]*x+co[i]*y;if(!contact)u[i]+=dt/2*p[i]}fft(r,z,true)}
function B(){den();for(let i=0;i<N;i++){let ang=-dt*((contact?ge:g)*rho[i]-(contact?0:K*u[i])),cc=Math.cos(ang),ss=Math.sin(ang),x=r[i],y=z[i];r[i]=cc*x-ss*y;z[i]=ss*x+cc*y;if(!contact)p[i]+=dt*(c*c*(u[(i+1)%N]+u[(i+N-1)%N]-2*u[i])-mu*mu*u[i]+K*rho[i])}}
let [h0,scale,n0]=H(),err=0,nerr=0,frames=[],ns=Math.round(T/dt),stride=Math.round(.25/dt);for(let j=0;j<=ns;j++){if(j%stride===0){let [h,sc,n]=H();err=Math.max(err,Math.abs(h-h0)/scale);nerr=Math.max(nerr,Math.abs(n/n0-1));if(j*dt>=40-1e-8)frames.push(Array.from(rho))}if(j<ns){A();B();A()}}
let tr=track(frames,1.5),random=Array.from({length:5},(_,i)=>track(frames,1.5,i+1)),lo=track(frames,1.2),hi=track(frames,2);return {N,dt,seed,K,mu,contact,T,err,nerr,track:tr,threshold1_2:lo,threshold2:hi,randomCoverage20:avg(random.map(x=>x.coverage20)),randomMaxTime:Math.max(...random.map(x=>x.maxObservedTime)),lateVariance:avg(frames.slice(-80).map(f=>avg(f.map(v=>(v-1)**2))))}}
let configs=[...[1,2,3,4].map(seed=>({seed})),...[1,2,3,4].map(seed=>({seed,contact:true})),{seed:1,dt:.025},{seed:1,N:256},{seed:1,K:.8},{seed:1,K:0},{seed:1,mu:.7},{seed:1,mu:1.4,K:1.65}];let results=configs.map(run);for(let r of results){if(r.nerr>1e-9||r.err>.01||!Number.isFinite(r.lateVariance))throw Error("conservation "+JSON.stringify(r));}return results;
}
console.log(JSON.stringify(experiment(),null,2));
```
