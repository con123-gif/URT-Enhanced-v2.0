# AS86 — equilibrium collective receiver, finite energy and geometry (2026-12-05)

Manager handoff in response to P-M81's microscopic-transition assignment. Continue AS85 commit 99af0f60f10ae74ca22e1add795cf296fe1a4cab (finite-width single port), AS80 product elasticity, AS81 stiffness perturbation. Read root AGENTS, state/log/protocol/continuity excerpts, CI summary PASS 47471066245 (not this experiment), BOARD through M81, main AS, PG and LOG_TIME headings and relevant keyword matches. Main records showed no equivalent thermal collective measurement test; auxiliary archive and literature review incomplete. User's independent RH directive supersedes Cathedral queue; no named Cathedral operator or workflow/gate edits.

Physical hypothesis: a spatially distributed, passively equilibrated receiver, unlike AS85's chosen impulse, may recover the full resonance inventory as a measurable physical law independent of preparation. The new tests are collective spatial integration, thermal fluctuation statistics, fixed energy scaling, and an exactly isospectral scrambled geometry control. The answer is conditional, not a universal observable.

Model: finite sine-mode truncation of AS80's positive mixed-gradient elastic Hamiltonian with unit mass-normalized modes, dimensional omega0=beta*pi^2/L^2, beta length^2/time; time in 1/omega0. Each mode has H_j=(v_j^2+omega_j^2 q_j^2)/2. Thermal canonical preparation at temperature Theta gives independent energy E_j/(k_B Theta) exponential of mean 1 and uniform phase; autonomous free evolution subsequently conserves each energy. This is an ensemble preparation, not simulation of relaxation or bath-induced thermalization. A heat-smoothed velocity readout multiplies sine-mode amplitude by exp[-h(m^2+n^2)], where h is dimensionless spatial detector transfer, not dynamic loss. It requires local calibration, ideal linear measurement, no backaction. For product dispersion omega_j=mn, Fourier-resolve the velocity field at integer k over a full period (or integer multiple), then integrate its squared magnitude over the complete square with orthonormal basis. Spatial orthogonality removes all cross terms within a degenerate line, even at a single realization, giving integrated time-average velocity power P_k=sum_(mn=k) w_j E_j, w_j=exp[-2h(m^2+n^2)]. The same expression is the sum of individually resolved spectral powers for generic finite spectral windows, not necessarily a finite-time local FFT for noninteger frequencies. No primes or zeta frequencies set the thermal ensemble or material; selected prime/composite indices are diagnostics.

Exact mean k_B Theta W, variance (k_B Theta)^2 W2, W=sum w_j, W2=sum w_j^2. At h=0 the full-aperture observable is Gamma(shape=g, scale=k_B Theta) with g multiplicity. Thus spatial integration recovers divisor-count mean, but the relative shot-to-shot standard deviation remains 1/sqrt(g), including 1/sqrt(2) at prime lines. R independent preparations reduce it by 1/sqrt(R); extra samples of the same conserved modal energies do not. Fixed energy E_total preparation can be obtained by normalizing all sampled energies by their sum, since independent equal-scale exponentials have uniform Dirichlet(1,...,1) proportions. At zero smoothing, the fraction in g modes is Beta(g,M-g) for M=N^2; its mean is g/M and variance g(M-g)/(M^2(M+1)). At arbitrary h the expected fraction is W/M. Classical fixed-temperature total energy grows as M k_B Theta; fixed-energy prime line fraction falls as 2/N^2. This is a cutoff comparison at fixed total energy and fixed square size, not a thermodynamic limit with growing volume; no quantum ultraviolet claim. Real quantum statistics or physical lattice cutoff alter it.

Key discriminator: a randomized permutation of the same frequency multiset among spatial mode shapes leaves all ideal full-aperture zero-width line distributions identical by equipartition, yet changing h breaks that equivalence. It is an intentionally nonlocal null control, not a candidate local material. A prime line's suppression in the product lattice survives thermal preparation AND complete spatial integration: W_p=2 exp[-2h(1+p^2)] when p<=N. For 81, the five factor pairs include (9,9); W_81>=exp[-324h]. Therefore P79/P81 mean ratio at h=.0025 is 1.1278924962883048e-13; mean ratio at h=0 is .4. Averaging cannot restore the lost transfer weight. Do not confuse ratio of means with mean of random ratios. The exact discrete sine quadrature uses N interior points per axis, a dense receiver array; it is not free or a proof of practical resolution.

Executed local JavaScript experiment twice (identical seed, not independent CI): 512 sampled canonical energy/phase states at each N=128,256; 384 diagnostic configurations (6 spectra x 4 widths x 8 windows x 2 cutoffs), common energies across controls, plus 16 explicit full-aperture quadratures and one full multimode physical velocity trajectory with 1201 time samples at N=24 checked against independent DFT. Conservation checked for the actual product dynamics; control windows use exact modal power not time integrations. Controls: ordinary membrane, product powers .8/1.2, random permutation, one deterministic pseudorandom jitter realization per cutoff. Frequency windows ±.1. Different permuted mappings at different cutoffs are different null realizations, not a convergence test of one material. The 6-standard-error tolerance is a loose numerical sanity test, not a significance analysis; max nominal discrepancy 5.25 SE across many correlated configurations, with some extremely small weights/variance underflow, so do not infer calibrated Gaussian tails. No measured noise floor, bath simulation, loss, quantum thermal occupation, hardware or CI replay. The independent DFT check at smaller N does not resolve primes above N; full-grid quadratures at larger N use analytic line coefficients. Investigator chose model, cutoffs, windows, smoothing and seed without fitting arithmetic outcomes. No emergent logarithmic frequencies or critical line. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite classical receiver statistics; broad RH-as-physics hypothesis remains open.

Executed receipt:
```json
{
  "out": [
    {
      "N": 128,
      "R": 512,
      "M": 16384,
      "configurations": 192,
      "compare": [
        {
          "kind": "product",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 1.9902747488168142,
          "cv": 0.6578369710729669,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.00012149349588326525,
          "fixedExpected": 0.0001220703125
        },
        {
          "kind": "product",
          "h": 0,
          "k": 81,
          "g": 5,
          "expected": 5,
          "mean": 5.016355182002775,
          "cv": 0.4329491500408849,
          "expectedCV": 0.447213595499958,
          "fixedMean": 0.0003061713699287583,
          "fixedExpected": 0.00030517578125
        },
        {
          "kind": "product",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 5.580835422477527e-14,
          "mean": 5.553697909329711e-14,
          "cv": 0.6578369710729711,
          "expectedCV": 0.7071067811865475,
          "fixedMean": 3.3901760271297697e-18,
          "fixedExpected": 3.4062716201645064e-18
        },
        {
          "kind": "product",
          "h": 0.0025,
          "k": 81,
          "g": 5,
          "expected": 0.49480207030750467,
          "mean": 0.5033454581728124,
          "cv": 0.917731480152323,
          "expectedCV": 0.9018912586198033,
          "fixedMean": 0.00003070879067638441,
          "fixedExpected": 0.000030200321674042033
        },
        {
          "kind": "power08",
          "h": 0,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power08",
          "h": 0,
          "k": 81,
          "g": 4,
          "expected": 4,
          "mean": 3.983833661973033,
          "cv": 0.501622342676086,
          "expectedCV": 0.5,
          "fixedMean": 0.00024318546879090755,
          "fixedExpected": 0.000244140625
        },
        {
          "kind": "power08",
          "h": 0.0025,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power08",
          "h": 0.0025,
          "k": 81,
          "g": 4,
          "expected": 0.034844749278997854,
          "mean": 0.034388694008611644,
          "cv": 0.6856840419843033,
          "expectedCV": 0.7071067811863279,
          "fixedMean": 0.000002098720941656197,
          "fixedExpected": 0.000002126754716735709
        },
        {
          "kind": "power12",
          "h": 0,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0.0025,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0.0025,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "membrane",
          "h": 0,
          "k": 79,
          "g": 51,
          "expected": 51,
          "mean": 51.03323875467206,
          "cv": 0.13560916304223045,
          "expectedCV": 0.140028008402801,
          "fixedMean": 0.0031152048435683826,
          "fixedExpected": 0.00311279296875
        },
        {
          "kind": "membrane",
          "h": 0,
          "k": 81,
          "g": 53,
          "expected": 53,
          "mean": 52.35295711669185,
          "cv": 0.13375196846701246,
          "expectedCV": 0.137360563948689,
          "fixedMean": 0.0031956359329656093,
          "fixedExpected": 0.00323486328125
        },
        {
          "kind": "membrane",
          "h": 0.0025,
          "k": 79,
          "g": 51,
          "expected": 3.9689218956546164e-26,
          "mean": 3.9711913404163825e-26,
          "cv": 0.13525647907587307,
          "expectedCV": 0.1406460695753231,
          "fixedMean": 2.42410776276664e-30,
          "fixedExpected": 2.422437680453257e-30
        },
        {
          "kind": "membrane",
          "h": 0.0025,
          "k": 81,
          "g": 53,
          "expected": 1.700432433102109e-27,
          "mean": 1.6777083501591415e-27,
          "cv": 0.13413176490517265,
          "expectedCV": 0.13775525408613726,
          "fixedMean": 1.024072656743689e-31,
          "fixedExpected": 1.0378615924695489e-31
        },
        {
          "kind": "randomPermutation",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 1.9783142321210154,
          "cv": 0.6827496437993974,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.00012070766804413961,
          "fixedExpected": 0.0001220703125
        },
        {
          "kind": "randomPermutation",
          "h": 0,
          "k": 81,
          "g": 5,
          "expected": 5,
          "mean": 4.960587100862016,
          "cv": 0.4506969538860063,
          "expectedCV": 0.447213595499958,
          "fixedMean": 0.0003027856469829141,
          "fixedExpected": 0.00030517578125
        },
        {
          "kind": "randomPermutation",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 1.1030682896016174e-7,
          "mean": 1.0734379484179641e-7,
          "cv": 0.9528879871950977,
          "expectedCV": 1,
          "fixedMean": 6.548960497586536e-12,
          "fixedExpected": 6.7325945410254966e-12
        },
        {
          "kind": "randomPermutation",
          "h": 0.0025,
          "k": 81,
          "g": 5,
          "expected": 0.0007281525390894604,
          "mean": 0.0007266855608446338,
          "cv": 1.0081949278150666,
          "expectedCV": 1,
          "fixedMean": 4.436345684846541e-8,
          "fixedExpected": 4.444290399715945e-8
        },
        {
          "kind": "randomJitter",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 1.9892901831289527,
          "cv": 0.7004845171985008,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.00012140053337376322,
          "fixedExpected": 0.0001220703125
        },
        {
          "kind": "randomJitter",
          "h": 0,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "randomJitter",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 2.3068514546982214e-11,
          "mean": 2.295603252936457e-11,
          "cv": 0.9738763406574767,
          "expectedCV": 0.9877070541619931,
          "fixedMean": 1.4006982305529246e-15,
          "fixedExpected": 1.4079903898304574e-15
        },
        {
          "kind": "randomJitter",
          "h": 0.0025,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        }
      ],
      "productWidths": [
        {
          "h": 0,
          "ratio": 0.4
        },
        {
          "h": 0.00125,
          "ratio": 3.398590920696928e-7
        },
        {
          "h": 0.0025,
          "ratio": 1.1278924962883048e-13
        },
        {
          "h": 0.005,
          "ratio": 7.819825534687117e-27
        }
      ],
      "primeFixedFraction": 0.0001220703125,
      "randomTraceEqual": true
    },
    {
      "N": 256,
      "R": 512,
      "M": 65536,
      "configurations": 192,
      "compare": [
        {
          "kind": "product",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 2.0159472606559645,
          "cv": 0.7176289336941134,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.000030757525983729916,
          "fixedExpected": 0.000030517578125
        },
        {
          "kind": "product",
          "h": 0,
          "k": 81,
          "g": 5,
          "expected": 5,
          "mean": 5.140957084689738,
          "cv": 0.4680710602095337,
          "expectedCV": 0.447213595499958,
          "fixedMean": 0.00007842677888788602,
          "fixedExpected": 0.0000762939453125
        },
        {
          "kind": "product",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 5.580835422477527e-14,
          "mean": 5.625334941057668e-14,
          "cv": 0.7176289336941154,
          "expectedCV": 0.7071067811865475,
          "fixedMean": 8.582634525888643e-19,
          "fixedExpected": 8.515679050411266e-19
        },
        {
          "kind": "product",
          "h": 0.0025,
          "k": 81,
          "g": 5,
          "expected": 0.49480207030750467,
          "mean": 0.4901283808006613,
          "cv": 0.8742246287673429,
          "expectedCV": 0.9018912586198033,
          "fixedMean": 0.0000074763494242368605,
          "fixedExpected": 0.000007550080418510508
        },
        {
          "kind": "power08",
          "h": 0,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power08",
          "h": 0,
          "k": 81,
          "g": 6,
          "expected": 6,
          "mean": 6.047933419427259,
          "cv": 0.4066964823956902,
          "expectedCV": 0.40824829046386296,
          "fixedMean": 0.00009225739738876631,
          "fixedExpected": 0.000091552734375
        },
        {
          "kind": "power08",
          "h": 0.0025,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power08",
          "h": 0.0025,
          "k": 81,
          "g": 6,
          "expected": 0.034844749278997854,
          "mean": 0.035033778228038916,
          "cv": 0.6864265905448773,
          "expectedCV": 0.7071067811863279,
          "fixedMean": 5.344039291796406e-7,
          "fixedExpected": 5.316886791839272e-7
        },
        {
          "kind": "power12",
          "h": 0,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0.0025,
          "k": 79,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "power12",
          "h": 0.0025,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "membrane",
          "h": 0,
          "k": 79,
          "g": 51,
          "expected": 51,
          "mean": 51.58994102935534,
          "cv": 0.14222143223421846,
          "expectedCV": 0.140028008402801,
          "fixedMean": 0.0007869469901082374,
          "fixedExpected": 0.0007781982421875
        },
        {
          "kind": "membrane",
          "h": 0,
          "k": 81,
          "g": 53,
          "expected": 53,
          "mean": 53.14782810460206,
          "cv": 0.12613079695374696,
          "expectedCV": 0.137360563948689,
          "fixedMean": 0.0008107271744249791,
          "fixedExpected": 0.0008087158203125
        },
        {
          "kind": "membrane",
          "h": 0.0025,
          "k": 79,
          "g": 51,
          "expected": 3.9689218956546164e-26,
          "mean": 4.015962468374186e-26,
          "cv": 0.14198951148125577,
          "expectedCV": 0.1406460695753231,
          "fixedMean": 6.125911361620793e-31,
          "fixedExpected": 6.056094201133143e-31
        },
        {
          "kind": "membrane",
          "h": 0.0025,
          "k": 81,
          "g": 53,
          "expected": 1.700432433102109e-27,
          "mean": 1.7049560775790244e-27,
          "cv": 0.12616849455127632,
          "expectedCV": 0.13775525408613726,
          "fixedMean": 2.6007697617161006e-32,
          "fixedExpected": 2.594653981173872e-32
        },
        {
          "kind": "randomPermutation",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 1.9955179045620592,
          "cv": 0.671183641302335,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.000030445801445506386,
          "fixedExpected": 0.000030517578125
        },
        {
          "kind": "randomPermutation",
          "h": 0,
          "k": 81,
          "g": 5,
          "expected": 5,
          "mean": 4.995971802897306,
          "cv": 0.43526796025852854,
          "expectedCV": 0.447213595499958,
          "fixedMean": 0.00007620955563528227,
          "fixedExpected": 0.0000762939453125
        },
        {
          "kind": "randomPermutation",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 2.823834324528391e-7,
          "mean": 2.813511025815528e-7,
          "cv": 0.9907376180939319,
          "expectedCV": 1,
          "fixedMean": 4.292209421553562e-12,
          "fixedExpected": 4.308829230542589e-12
        },
        {
          "kind": "randomPermutation",
          "h": 0.0025,
          "k": 81,
          "g": 5,
          "expected": 1.7651462246374365e-38,
          "mean": 1.760388309883453e-38,
          "cv": 0.9881146341541484,
          "expectedCV": 1,
          "fixedMean": 2.68526718478408e-43,
          "fixedExpected": 2.6933993906210884e-43
        },
        {
          "kind": "randomJitter",
          "h": 0,
          "k": 79,
          "g": 2,
          "expected": 2,
          "mean": 2.0057010601900593,
          "cv": 0.6940017357343831,
          "expectedCV": 0.7071067811865476,
          "fixedMean": 0.00003059539570175956,
          "fixedExpected": 0.000030517578125
        },
        {
          "kind": "randomJitter",
          "h": 0,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        },
        {
          "kind": "randomJitter",
          "h": 0.0025,
          "k": 79,
          "g": 2,
          "expected": 2.3068514546982214e-11,
          "mean": 2.2972175392325245e-11,
          "cv": 0.9716202559402249,
          "expectedCV": 0.9877070541619931,
          "fixedMean": 3.504600106898968e-16,
          "fixedExpected": 3.5199759745761434e-16
        },
        {
          "kind": "randomJitter",
          "h": 0.0025,
          "k": 81,
          "g": 0,
          "expected": 0,
          "mean": 0,
          "cv": null,
          "expectedCV": null,
          "fixedMean": 0,
          "fixedExpected": 0
        }
      ],
      "productWidths": [
        {
          "h": 0,
          "ratio": 0.4
        },
        {
          "h": 0.00125,
          "ratio": 3.398590920696928e-7
        },
        {
          "h": 0.0025,
          "ratio": 1.1278924962883048e-13
        },
        {
          "h": 0.005,
          "ratio": 7.819825534687117e-27
        }
      ],
      "primeFixedFraction": 0.000030517578125,
      "randomTraceEqual": true
    }
  ],
  "maxDrift": 4.440892098500626e-16,
  "maxGridError": 2.2093438190040615e-14,
  "maxMeanZ": 5.252811488936059,
  "DFTError": 4.305919770047906e-14
}
```

Replay: Node or any JS runtime with Math.imul. No dependencies.
```javascript
function experiment(){
 const pi=Math.PI, ks=[23,25,47,49,79,81,113,121], widths=[0,.00125,.0025,.005], kinds=['product','power08','power12','membrane','randomPermutation','randomJitter'];
 let s=861205;function rand(){s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296}
 const out=[];let maxDrift=0, maxGridError=0, maxMeanZ=0;
 for(const N of [128,256]){
  const modes=[];for(let m=1;m<=N;m++)for(let n=1;n<=N;n++)modes.push({m,n,f:m*n});
  const perm=modes.map(x=>x.f);for(let j=perm.length-1;j>0;j--){let k=Math.floor(rand()*(j+1));[perm[j],perm[k]]=[perm[k],perm[j]]}
  const M=modes.length,R=512, rows=[];
  const groups=[];
  for(const kind of kinds){
   const g=ks.map(()=>[]);
   for(let i=0;i<M;i++){let {m,n,f}=modes[i];if(kind==='power08')f=f**.8;if(kind==='power12')f=f**1.2;if(kind==='membrane')f=Math.sqrt((m*m+n*n)/2);if(kind==='randomPermutation')f=perm[i];if(kind==='randomJitter')f*=1+.15*Math.sin(12.9898*m+78.233*n+86);let k=ks.findIndex(v=>Math.abs(v-f)<.1);if(k>=0)g[k].push(i)}
   groups.push({kind,g});
   for(const h of widths)for(let j=0;j<ks.length;j++){
    const list=g[j].map(i=>({i,w:Math.exp(-2*h*(modes[i].m**2+modes[i].n**2))}));
    const W=list.reduce((a,x)=>a+x.w,0),W2=list.reduce((a,x)=>a+x.w*x.w,0);
    rows.push({kind,h,k:ks[j],g:list.length,list,W,W2,sum:0,sum2:0,fixed:0});
   }
  }
  let E=new Float64Array(M);
  for(let r=0;r<R;r++){
   let total=0,after=0;
   for(let i=0;i<M;i++){let e=-Math.log(rand()),a=2*pi*rand(),f=modes[i].f;E[i]=e;total+=e;let v=Math.sqrt(2*e)*Math.cos(a+f*.371),q=Math.sqrt(2*e)*Math.sin(a+f*.371)/f;after+=(v*v+(f*q)**2)/2}
   maxDrift=Math.max(maxDrift,Math.abs(after/total-1));
   for(const row of rows){let z=0;for(const {i,w} of row.list)z+=w*E[i];row.sum+=z;row.sum2+=z*z;row.fixed+=z/total}
  }
  const pick=(kind,h,k)=>rows.find(r=>r.kind===kind&&r.h===h&&r.k===k);
  const summary=rows.map(r=>{const mean=r.sum/R,sd=Math.sqrt(Math.max(0,(r.sum2-r.sum*r.sum/R)/(R-1))),z=r.W2>0?(mean-r.W)/Math.sqrt(r.W2/R):0;maxMeanZ=Math.max(maxMeanZ,Math.abs(z));if(Math.abs(z)>6)throw Error('mean beyond 6 SE');return {kind:r.kind,h:r.h,k:r.k,g:r.g,expected:r.W,mean,cv:r.W>0?sd/mean:null,expectedCV:r.W>0?Math.sqrt(r.W2)/r.W:null,fixedMean:r.fixed/R,fixedExpected:r.W/M}});
  for(const k of [79,81,113,121])for(const h of [0,.0025]){
   const list=pick('product',h,k).list;
   const a=list.map(({i,w})=>Math.sqrt(2*E[i]*w)*Math.cos(2*pi*rand())), b=list.map(({i,w})=>Math.sqrt(Math.max(0,2*E[i]*w-a[list.findIndex(x=>x.i===i)]**2))*(rand()<.5?-1:1));
   let exact=0;for(let j=0;j<a.length;j++)exact+=(a[j]**2+b[j]**2)/2;
   let sum=0;for(let x=1;x<=N;x++)for(let y=1;y<=N;y++){let ac=0,bc=0;for(let j=0;j<list.length;j++){const {m,n}=modes[list[j].i],v=2*Math.sin(pi*m*x/(N+1))*Math.sin(pi*n*y/(N+1));ac+=v*a[j];bc+=v*b[j]}sum+=(ac*ac+bc*bc)/2/(N+1)**2}
   maxGridError=Math.max(maxGridError,Math.abs(sum/exact-1));
  }
  const compare=summary.filter(r=>[79,81].includes(r.k)&&[0,.0025].includes(r.h));
  out.push({N,R,M,configurations:rows.length,compare,productWidths:widths.map(h=>({h,ratio:pick('product',h,79).W/pick('product',h,81).W})),primeFixedFraction:2/M,randomTraceEqual:ks.every(k=>pick('product',0,k).g===pick('randomPermutation',0,k).g)});
 }
 const N=24,L=1201,x=.317,y=.432,h=.0025, modes=[];
 for(let m=1;m<=N;m++)for(let n=1;n<=N;n++){let e=-Math.log(rand()),p=2*pi*rand(),amp=2*Math.sin(pi*m*x)*Math.sin(pi*n*y)*Math.exp(-h*(m*m+n*n))*Math.sqrt(2*e);modes.push({f:m*n,a:amp*Math.cos(p),b:-amp*Math.sin(p)})}
 let err=0;const time=Array.from({length:L},(_,j)=>{let t=2*pi*j/L;return modes.reduce((z,u)=>z+u.a*Math.cos(u.f*t)+u.b*Math.sin(u.f*t),0)});
 for(const k of ks){let a=0,b=0,aa=0,bb=0;for(let j=0;j<L;j++){let t=2*pi*j/L;a+=2*time[j]*Math.cos(k*t)/L;b+=2*time[j]*Math.sin(k*t)/L}for(const u of modes)if(u.f===k){aa+=u.a;bb+=u.b}err=Math.max(err,Math.abs(a-aa),Math.abs(b-bb))}
 if(maxDrift>1e-10||maxGridError>1e-10||err>1e-8||!out.every(x=>x.randomTraceEqual))throw Error('certificate failure');
 return {out,maxDrift,maxGridError,maxMeanZ,DFTError:err};
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical prediction: use separately calibrated elastic material, spatial transfer and thermal energy; measure velocity-field Fourier power over a complete aperture and independent equilibration cycles. At fixed measured temperature, unsmoothed line fluctuations scale as 1/sqrt(g), not 1/sqrt(number of spatial detectors); at fixed total energy, changing a physical high-mode cutoff changes fraction as g/M if equal-energy classical ensemble remains valid. Alter receiver spatial width at fixed material and compare 79 to 81; independently measure spatial mode images to distinguish an isospectral but differently localized geometry. Finite linewidth, sensor noise, quantum regime, high-frequency band limits and inability to measure exponentially tiny lines constrain practical use.

RESUME HERE / manager: thermal ensemble and collective readout recover arithmetic counts only with ideal full spatial bandwidth; matched isospectral control has identical zero-width thermal statistics and finite width remains decisive. Retire repeated product-lattice readout tests unless new microscopic transduction law. Next explore a distinct reciprocal dynamical geometry with independently derived transition strengths and native logarithmic temporal scaling, not postprocessed log frequencies. P1/G1 OPEN. No substantial new fundamental discovery or decisive broad falsification, no user notification. Preserve schedules and prior evidence.