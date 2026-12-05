# SC101 — balanced reciprocal strain waves: extensivity is not mixed-state stability
2026-12-05. Spiral Computation lane, manager handoff. P1/G1 OPEN. SC100 exact source commit 2aa90d12bdda37265b19ad8a2b6b46e3bddcd607 read; its plus-only soft mode and global lower bound do not establish stability of both populated branches. SC99 source via SC100, root AGENTS, portions of state/log/protocol/continuity and latest CI summary (71d17fc) read; BOARD M99 tail read, manager asks independent broadband mixing. Recovered conversation excerpts: earlier local log-wave factor resonances assumed log dispersion; two-spiral relative phase alone not universal cancellation; expanding cavities and generic controls previously gave log phases. Not full raw historical records. No old files, gates, workflows, registry or schedules changed; independent separate project.

## Exact model-specific obstruction and controlled repair (audit pending)
On periodic ring, in rotated variables psi+ and psi-, n=n++n-, S=n+-n-, e=Dq, use SC100 H=mean[J(|Dpsi+|²+|Dpsi-|²)+p²/2+c e²/2+g e S+u n²/2], augmented by v S²/2 for a separately calibrated differential repulsion. J,c>0, u>=g²/c for SC100 uniform lower bound at v=0, v>=0, g nonzero. Both branch actions, energy and mechanical momentum conserved; mean strain zero. The extra coefficient v has the same units as u and g²/c. These are investigator-selected material parameters, not arithmetic or URT inputs.
At any positive uniform branch densities A+,A-, zero strain, independently rotating phases, Fourier perturbation with nonzero lambda=4sin²(pi k/N), epsilon=J lambda. Quadratic density stiffness after eliminating strain is
Q(lambda)=diag(epsilon/(2A+),epsilon/(2A-))+u 11^T+(v-g²/c)ss^T,
with 1=(1,1), s=(1,-1). Derivation: the quadratic wave gradient in a real density perturbation is J |D delta n_i|²/(4A_i), the local second derivative is u 11^T+v ss^T, and strain minimization on each nonzero Fourier mode subtracts g²/c ss^T. The independent phase stiffness and mechanical momentum block are positive for every nonzero k and positive A_i. Equivalently, the linear displacement/density oscillator matrix is similar to a real symmetric matrix by positive diagonal mass rescaling; its inertia equals the stiffness inertia. Thus Q negative on s implies exponential growth, rather than merely a negative energy direction. For v<g²/c, s^T Q s=epsilon(1/A++1/A-)/2+4(v-g²/c)<0 for sufficiently long wavelength, independently of u. If v>=g²/c and u>=0, Q positive for nonzero k. This is a sharp long-wave stability threshold for mixed uniform backgrounds, not a claim of nonlinear asymptotic mixing.
In particular, the globally extensive SC100 model v=0 has an unstable mixed state for every g!=0, even when u>=g²/c. It can be globally bounded yet locally phase-separate. The plus-only invariant sector avoided the relative-density instability. A uniform state with two populated branches cannot be used as a stable autonomous arithmetic carrier merely by satisfying SC100's bound.
For balanced A+=A-=A/2, total density channel decouples with omega_n²=epsilon(epsilon+2uA). Spin density r=delta S and strain e obey r''=-epsilon(epsilon+2Av)r-2A epsilon g e, e''=-c lambda e-g lambda r. Product of squared frequencies epsilon lambda[c(epsilon+2Av)-2Ag²]. At v=g²/c the lower frequency scales as lambda sqrt(c J²/(c+2A v J)), the other as sqrt(lambda); below threshold the long-wave growth scales sqrt(lambda). Above threshold both acoustic. Instability at finite size exactly when epsilon<2A(g²/c-v). The physical experiment is to independently calibrate differential and total-density repulsion, prepare equal branch populations, and measure the relative-density/strain dispersion versus ring length while holding u fixed. Changing total-density repulsion cannot remove the long-wave relative instability. A differential repulsion crossing g²/c can. At threshold, doubling ring length approaches quarter-frequency rather than half. This is a concrete model-specific falsification of the prior stability inference, not novel universal physics or RH evidence. No actual lab measurements.

## Executed local certificate
Full two populated branches, autonomous canonical RK4 in a common rotating frame exp(-iuAt), no forced frequencies, J=c=A=1,g=.5,u=.5, v=0,.25,.5. Small single mode prepared with linear lower eigenvector (not an independent spectral discovery), measured via zero crossing or arcosh growth, N32,64. Broadband N32,64, five initial spatial harmonics with power exponents 0 and 2, golden/non-golden and two seeded random phase controls per exponent. Matched initial branch actions, spin RMS=.04, zero mean q and p, and energy across all eight controls within each N,v by adding alternating mechanical momenta, which are explicitly different amplitudes and a possible confound. Initial strain relaxed, no primes or zeta inputs. Both branches evolved without clamping. Temporal spectra of fundamental relative density, Hann window, T64, sample spacing .2; strain/spin uncentered cross-correlation; peak RMS over sampled times. No claim of stationarity, ergodicity, or resolution of logarithmic frequencies. Two timestep choices .04,.02, fixed beforehand. The following are the actually executed JS results, not CI or independent lab evidence. Assertions flag numerical tolerances only.
```json
{
  "modes": [
    {
      "N": 32,
      "v": 0,
      "unstable": true,
      "rate": 0.11360875788504705,
      "measured": 0.11360875786462127,
      "error": 1.7979062683082248e-10,
      "ref": 9.740026828474213e-11,
      "rateOverLambda": 2.9562949725310426
    },
    {
      "N": 32,
      "v": 0.25,
      "unstable": false,
      "rate": 0.031242099567089704,
      "measured": 0.03124209956927195,
      "error": 6.984968159429172e-11,
      "ref": 1.2036528320410133e-10,
      "rateOverLambda": 0.8129730806048879
    },
    {
      "N": 32,
      "v": 0.5,
      "unstable": false,
      "rate": 0.10947192429077021,
      "measured": 0.10947192427759532,
      "error": 1.2034950813699652e-10,
      "ref": 4.837632940186572e-10,
      "rateOverLambda": 2.848647458513395
    },
    {
      "N": 64,
      "v": 0,
      "unstable": true,
      "rate": 0.05875341149838939,
      "measured": 0.05875341149283445,
      "error": 9.454670379938079e-11,
      "ref": 1.3556299707186433e-10,
      "rateOverLambda": 6.100734838783765
    },
    {
      "N": 64,
      "v": 0.25,
      "unstable": false,
      "rate": 0.007854871704686569,
      "measured": 0.007854871705642726,
      "error": 1.2172796104437111e-10,
      "ref": 2.8286061333190824e-12,
      "rateOverLambda": 0.8156205442516614
    },
    {
      "N": 64,
      "v": 0.5,
      "unstable": false,
      "rate": 0.05354379167308438,
      "measured": 0.05354379169262219,
      "error": 3.648941149236862e-10,
      "ref": 2.0393590130590496e-10,
      "rateOverLambda": 5.559787371147301
    }
  ],
  "controls": [
    {
      "N": 32,
      "v": 0,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.24997061836151022,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.9090332688216047,
      "finalSpinRMS": 0.8651491957733539,
      "corr": -0.7594375849313694,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.358576603261261e-9,
      "peakRef": 1.572216801193349e-9
    },
    {
      "N": 32,
      "v": 0,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.24997061836151038,
      "addedMomentumRMS": 0.004481824425827638,
      "peakSpinRMS": 0.941310848494582,
      "finalSpinRMS": 0.8950345918414356,
      "corr": -0.7840830544608077,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2408669790568345e-9,
      "peakRef": 2.8199392820837943e-9
    },
    {
      "N": 32,
      "v": 0,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.24997061836151022,
      "addedMomentumRMS": 0.00448611873764157,
      "peakSpinRMS": 0.9453548355039234,
      "finalSpinRMS": 0.9453548355039234,
      "corr": -0.832713964058787,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.569709712705377e-10,
      "peakRef": 7.529423751151398e-10
    },
    {
      "N": 32,
      "v": 0,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.24997061836151033,
      "addedMomentumRMS": 0.0044966178432204506,
      "peakSpinRMS": 0.9446531244754052,
      "finalSpinRMS": 0.8928880662703246,
      "corr": -0.7803504955880514,
      "frequencyBin": 0.09817477042468103,
      "tv": 8.764925509637283e-10,
      "peakRef": 5.432572058872154e-9
    },
    {
      "N": 32,
      "v": 0,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.24997061836151027,
      "addedMomentumRMS": 0.015468035847517625,
      "peakSpinRMS": 0.9256141076656104,
      "finalSpinRMS": 0.9067336854967484,
      "corr": -0.5704497267843982,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.6959626922439299e-9,
      "peakRef": 1.565616636334255e-9
    },
    {
      "N": 32,
      "v": 0,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.24997061836151033,
      "addedMomentumRMS": 0.015470814416668885,
      "peakSpinRMS": 0.971207921906624,
      "finalSpinRMS": 0.8592232047990959,
      "corr": -0.6359244640431849,
      "frequencyBin": 0.09817477042468103,
      "tv": 3.2375860540901238e-9,
      "peakRef": 7.29210314354134e-9
    },
    {
      "N": 32,
      "v": 0,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.2499706183615103,
      "addedMomentumRMS": 0.015468081017400218,
      "peakSpinRMS": 0.951954455411093,
      "finalSpinRMS": 0.915591344472105,
      "corr": -0.77956101764126,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.073774606439713e-9,
      "peakRef": 7.643757848896371e-10
    },
    {
      "N": 32,
      "v": 0,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.24997061836151027,
      "addedMomentumRMS": 0.015469290075845766,
      "peakSpinRMS": 0.9766579423574292,
      "finalSpinRMS": 0.8579451100398584,
      "corr": -0.6347825418882066,
      "frequencyBin": 0.09817477042468103,
      "tv": 4.266807385005628e-9,
      "peakRef": 4.703643696757354e-9
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.2501706183615103,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.04000000000000002,
      "finalSpinRMS": 0.0245487881971655,
      "corr": -0.9996055389211751,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2820209996913482e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.2501706183615104,
      "addedMomentumRMS": 0.004481824425827638,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.024545612425438987,
      "corr": -0.9996152525704075,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.273098964432389e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.2501706183615103,
      "addedMomentumRMS": 0.00448611873764157,
      "peakSpinRMS": 0.039999999999999994,
      "finalSpinRMS": 0.024545902224574364,
      "corr": -0.9995958622586405,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.1758738637517718e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.2501706183615102,
      "addedMomentumRMS": 0.004496617843201932,
      "peakSpinRMS": 0.03999999999999998,
      "finalSpinRMS": 0.024545066646030345,
      "corr": -0.99959156563673,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2400699268768913e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.2501706183615102,
      "addedMomentumRMS": 0.015468035847515832,
      "peakSpinRMS": 0.039999999999999994,
      "finalSpinRMS": 0.017444087002811585,
      "corr": -0.9995984698840013,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2620877849379198e-9,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.2501706183615102,
      "addedMomentumRMS": 0.015470814416658119,
      "peakSpinRMS": 0.03999999999999998,
      "finalSpinRMS": 0.017439262377198943,
      "corr": -0.9996008807746333,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.264568005950371e-9,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.2501706183615102,
      "addedMomentumRMS": 0.015468081017391246,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.017445565023336294,
      "corr": -0.9995967494038814,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2593189501801796e-9,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.25,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.25017061836151017,
      "addedMomentumRMS": 0.015469290075840383,
      "peakSpinRMS": 0.040000000000000015,
      "finalSpinRMS": 0.017443409461464072,
      "corr": -0.9995940037797822,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.2663402660696879e-9,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.2503706183615102,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.04000000000000002,
      "finalSpinRMS": 0.02834709795605028,
      "corr": -0.935976857625569,
      "frequencyBin": 0.09817477042468103,
      "tv": 4.518522766908783e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.25037061836151026,
      "addedMomentumRMS": 0.004481824425815252,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.02834094739264004,
      "corr": -0.9354721779308419,
      "frequencyBin": 0.09817477042468103,
      "tv": 4.931543984145643e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.2503706183615102,
      "addedMomentumRMS": 0.0044861187376291954,
      "peakSpinRMS": 0.039999999999999994,
      "finalSpinRMS": 0.028352265203281993,
      "corr": -0.9363560659484585,
      "frequencyBin": 0.09817477042468103,
      "tv": 3.7918280168468576e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.2503706183615102,
      "addedMomentumRMS": 0.004496617843189588,
      "peakSpinRMS": 0.03999999999999998,
      "finalSpinRMS": 0.028313763789170217,
      "corr": -0.936153650429009,
      "frequencyBin": 0.09817477042468103,
      "tv": 3.4551366562219173e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.25037061836151026,
      "addedMomentumRMS": 0.015468035847515832,
      "peakSpinRMS": 0.039999999999999994,
      "finalSpinRMS": 0.02375981781323203,
      "corr": -0.9361469641487922,
      "frequencyBin": 0.09817477042468103,
      "tv": 6.934418562197357e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.2503706183615103,
      "addedMomentumRMS": 0.015470814416661708,
      "peakSpinRMS": 0.03999999999999998,
      "finalSpinRMS": 0.023746132179884628,
      "corr": -0.9358818487080734,
      "frequencyBin": 0.09817477042468103,
      "tv": 6.790960691930599e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.25037061836151026,
      "addedMomentumRMS": 0.015468081017398423,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.02377182431917496,
      "corr": -0.9363649455672581,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.065304100025329e-10,
      "peakRef": 0
    },
    {
      "N": 32,
      "v": 0.5,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.25037061836151026,
      "addedMomentumRMS": 0.01546929007584397,
      "peakSpinRMS": 0.040000000000000015,
      "finalSpinRMS": 0.02375198423027884,
      "corr": -0.9360942088524311,
      "frequencyBin": 0.09817477042468103,
      "tv": 6.479703055378446e-10,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.2498519194844772,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.8952947116168827,
      "finalSpinRMS": 0.8364085397935388,
      "corr": -0.8216794061522034,
      "frequencyBin": 0.09817477042468103,
      "tv": 6.379434628056228e-10,
      "peakRef": 2.3455792863558145e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.2498519194844771,
      "addedMomentumRMS": 0.004474656499129699,
      "peakSpinRMS": 0.8955155608866756,
      "finalSpinRMS": 0.8666894488275797,
      "corr": -0.8273010209985069,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.948082866140936e-9,
      "peakRef": 2.9831637160526725e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.2498519194844771,
      "addedMomentumRMS": 0.004475835610947781,
      "peakSpinRMS": 0.8890464811892368,
      "finalSpinRMS": 0.8494006000131832,
      "corr": -0.838485263959526,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.1971121288505238e-9,
      "peakRef": 2.0552992641142964e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.24985191948447702,
      "addedMomentumRMS": 0.004478590209700366,
      "peakSpinRMS": 0.9221557161298283,
      "finalSpinRMS": 0.8838930487007312,
      "corr": -0.8807402965457662,
      "frequencyBin": 0.09817477042468103,
      "tv": 5.499368483188761e-10,
      "peakRef": 5.790077306500052e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.2498519194844771,
      "addedMomentumRMS": 0.008812712387337857,
      "peakSpinRMS": 0.91050494094986,
      "finalSpinRMS": 0.903947956189866,
      "corr": -0.9381060897607391,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.745071876163852e-11,
      "peakRef": 8.315291788463242e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.24985191948447705,
      "addedMomentumRMS": 0.008813973197170352,
      "peakSpinRMS": 0.9228526522783849,
      "finalSpinRMS": 0.9168527071629861,
      "corr": -0.9566621177116037,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.7960855090632163e-10,
      "peakRef": 7.142583191566132e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.2498519194844771,
      "addedMomentumRMS": 0.008812746144596968,
      "peakSpinRMS": 0.8899084938114485,
      "finalSpinRMS": 0.8421883637521936,
      "corr": -0.9324893272777204,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.3832609387841847e-10,
      "peakRef": 1.8471768559180646e-10
    },
    {
      "N": 64,
      "v": 0,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.24985191948447713,
      "addedMomentumRMS": 0.008813281884630722,
      "peakSpinRMS": 0.9173095956362397,
      "finalSpinRMS": 0.876567251793488,
      "corr": -0.9303951114048581,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.338685610197074e-10,
      "peakRef": 1.074103805898119e-9
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.25005191948447714,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.022955177825511163,
      "corr": -0.9999885668610254,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.384963507394656e-13,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.25005191948447714,
      "addedMomentumRMS": 0.0044746564991359015,
      "peakSpinRMS": 0.040000000000000015,
      "finalSpinRMS": 0.022950296877252318,
      "corr": -0.9999883449855236,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.202122764738698e-13,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.2500519194844772,
      "addedMomentumRMS": 0.0044758356109601835,
      "peakSpinRMS": 0.04,
      "finalSpinRMS": 0.022959117966609873,
      "corr": -0.9999888972430545,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.456391254241883e-13,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.250051919484477,
      "addedMomentumRMS": 0.0044785902097189585,
      "peakSpinRMS": 0.03999999999999999,
      "finalSpinRMS": 0.022959577218877335,
      "corr": -0.999988589299119,
      "frequencyBin": 0.09817477042468103,
      "tv": 7.801641105431381e-13,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.25005191948447725,
      "addedMomentumRMS": 0.008812712387350454,
      "peakSpinRMS": 0.04007834709568736,
      "finalSpinRMS": 0.03034252694187215,
      "corr": -0.9999887874197246,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.8563938810553316e-12,
      "peakRef": 1.413791313187307e-9
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.2500519194844772,
      "addedMomentumRMS": 0.00881397319717665,
      "peakSpinRMS": 0.040078396062157975,
      "finalSpinRMS": 0.030338193920550448,
      "corr": -0.9999886519805999,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.871549479500522e-12,
      "peakRef": 1.414193810667097e-9
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.25005191948447714,
      "addedMomentumRMS": 0.008812746144596968,
      "peakSpinRMS": 0.040078337198873354,
      "finalSpinRMS": 0.030345428766618308,
      "corr": -0.9999889229317583,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.831249047360156e-12,
      "peakRef": 1.4138025403176435e-9
    },
    {
      "N": 64,
      "v": 0.25,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.25005191948447714,
      "addedMomentumRMS": 0.008813281884630722,
      "peakSpinRMS": 0.04007834585300696,
      "finalSpinRMS": 0.030343097501649277,
      "corr": -0.9999887586250262,
      "frequencyBin": 0.09817477042468103,
      "tv": 2.9268611219088428e-12,
      "peakRef": 1.4139734175189211e-9
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 0,
      "kind": 0,
      "initialEnergy": 0.25025191948447717,
      "addedMomentumRMS": 0.004472135955001816,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.023685368572866537,
      "corr": -0.9507903154182383,
      "frequencyBin": 0.09817477042468103,
      "tv": 5.173283426755815e-11,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 0,
      "kind": 1,
      "initialEnergy": 0.2502519194844771,
      "addedMomentumRMS": 0.004474656499123496,
      "peakSpinRMS": 0.040000000000000015,
      "finalSpinRMS": 0.023673722540023624,
      "corr": -0.9505587006214454,
      "frequencyBin": 0.09817477042468103,
      "tv": 4.703433866315373e-11,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 0,
      "kind": 2,
      "initialEnergy": 0.25025191948447717,
      "addedMomentumRMS": 0.004475835610972586,
      "peakSpinRMS": 0.04,
      "finalSpinRMS": 0.0236750850094856,
      "corr": -0.9508788516471264,
      "frequencyBin": 0.09817477042468103,
      "tv": 5.317943920248208e-11,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 0,
      "kind": 3,
      "initialEnergy": 0.250251919484477,
      "addedMomentumRMS": 0.004478590209706563,
      "peakSpinRMS": 0.03999999999999999,
      "finalSpinRMS": 0.02368621898970931,
      "corr": -0.9508767748541015,
      "frequencyBin": 0.09817477042468103,
      "tv": 5.299482922069586e-11,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 2,
      "kind": 0,
      "initialEnergy": 0.2502519194844772,
      "addedMomentumRMS": 0.008812712387344155,
      "peakSpinRMS": 0.03999999999999998,
      "finalSpinRMS": 0.030744142394267735,
      "corr": -0.9508011160477576,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.7550777226643938e-10,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 2,
      "kind": 1,
      "initialEnergy": 0.25025191948447717,
      "addedMomentumRMS": 0.00881397319717665,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.030733945940379048,
      "corr": -0.9507147108298266,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.6850599909194197e-10,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 2,
      "kind": 2,
      "initialEnergy": 0.2502519194844771,
      "addedMomentumRMS": 0.008812746144590669,
      "peakSpinRMS": 0.04,
      "finalSpinRMS": 0.030746496746298427,
      "corr": -0.9508553436914793,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.7909489823452113e-10,
      "peakRef": 0
    },
    {
      "N": 64,
      "v": 0.5,
      "power": 2,
      "kind": 3,
      "initialEnergy": 0.2502519194844771,
      "addedMomentumRMS": 0.008813281884630722,
      "peakSpinRMS": 0.04000000000000001,
      "finalSpinRMS": 0.03074295181546874,
      "corr": -0.9508109988755106,
      "frequencyBin": 0.09817477042468103,
      "tv": 1.764275277363294e-10,
      "peakRef": 0
    }
  ],
  "maxErr": [
    5.436784744627943e-9,
    7.689289760470785e-10,
    8.217022062773083e-10,
    1.5525775109992423e-16,
    7.640087139460936e-15
  ],
  "maxRateError": 3.648941149236862e-10,
  "maxRateRef": 4.837632940186572e-10,
  "maxTV": 4.266807385005628e-9,
  "maxPeakRef": 7.29210314354134e-9,
  "maxMatch": 2.220446049250313e-16,
  "trajectories": 108,
  "assertions": true
}
```
Replay in Node ES2020:
```javascript
function certificate(){
 const J=1,c=1,g=.5,u=.5,A=1,uc=g*g/c,phi=(1+Math.sqrt(5))/2;
 function mode(N,v){let l=4*Math.sin(Math.PI/N)**2,ep=J*l,a=ep*(ep+2*A*v),b=c*l,off=2*A*ep*g*g*l,hi=(a+b+Math.sqrt((a-b)**2+4*off))/2;return {l,lo:(a*b-off)/hi};}
 function prepare(N,S,ratio){
  let y=new Float64Array(6*N),q=0;
  for(let j=0;j<N;j++){y[j]=Math.sqrt((A+S[j])/2);y[2*N+j]=Math.sqrt((A-S[j])/2);y[4*N+j]=q;q+=ratio*S[j];}
  let mean=y.slice(4*N,5*N).reduce((a,b)=>a+b,0)/N;for(let j=0;j<N;j++)y[4*N+j]-=mean;return y;
 }
 function obs(y,N,v){let H=0,ap=0,am=0,mp=0,mq=0,S2=0,r=0,i=0,er=0,ei=0;for(let j=0;j<N;j++){let k=(j+1)%N,x=y[j],z=y[N+j],w=y[2*N+j],t=y[3*N+j],a=x*x+z*z,b=w*w+t*t,n=a+b,s=a-b,e=y[4*N+k]-y[4*N+j],p=y[5*N+j],ang=2*Math.PI*j/N;
 H+=J*((y[k]-x)**2+(y[N+k]-z)**2+(y[2*N+k]-w)**2+(y[3*N+k]-t)**2)+p*p/2+c*e*e/2+g*e*s+u*n*n/2+v*s*s/2;ap+=a;am+=b;mp+=p;mq+=y[4*N+j];S2+=s*s;r+=s*Math.cos(ang);i+=s*Math.sin(ang);er+=e*Math.cos(ang);ei+=e*Math.sin(ang);}
 return [H/N,ap/N,am/N,mp/N,mq/N,Math.sqrt(S2/N),2*r/N,2*i/N,2*er/N,2*ei/N];}
 function integrate(y0,N,v,T,dt,full){let y=y0.slice(),tmp=new Float64Array(y.length),ks=Array.from({length:4},()=>new Float64Array(y.length));let steps=Math.ceil(T/dt),h=T/steps,stride=full?Math.round(.2/h):Math.max(1,Math.floor(steps/1000)),start=obs(y,N,v),err=[0,0,0,0,0],prev=start[6],cross=null,samples=[],peak=start[5];
 function rhs(z,out){for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,x=z[j],a=z[N+j],w=z[2*N+j],b=z[3*N+j],np=x*x+a*a,nm=w*w+b*b,s=np-nm,sp=z[l]**2+z[N+l]**2-z[2*N+l]**2-z[3*N+l]**2,e=z[4*N+k]-z[4*N+j],p0=u*(np+nm-A),p1=v*s+g*e;
 out[j]=J*(2*a-z[N+k]-z[N+l])+(p0+p1)*a;out[N+j]=-J*(2*x-z[k]-z[l])-(p0+p1)*x;
 out[2*N+j]=J*(2*b-z[3*N+k]-z[3*N+l])+(p0-p1)*b;out[3*N+j]=-J*(2*w-z[2*N+k]-z[2*N+l])-(p0-p1)*w;
 out[4*N+j]=z[5*N+j];out[5*N+j]=c*(z[4*N+k]+z[4*N+l]-2*z[4*N+j])+g*(s-sp);
 }}
 for(let t=1;t<=steps;t++){rhs(y,ks[0]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[0][j]/2;rhs(tmp,ks[1]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[1][j]/2;rhs(tmp,ks[2]);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*ks[2][j];rhs(tmp,ks[3]);for(let j=0;j<y.length;j++)y[j]+=h*(ks[0][j]+2*ks[1][j]+2*ks[2][j]+ks[3][j])/6;
 if(t%stride===0||t===steps||!full){let o=obs(y,N,v);for(let j=0;j<5;j++)err[j]=Math.max(err[j],Math.abs(o[j]-start[j]));peak=Math.max(peak,o[5]);if(!full&&cross===null&&prev>0&&o[6]<=0)cross=(t-1+prev/(prev-o[6]))*h;prev=o[6];if(full&&t%stride===0)samples.push(o.slice(6));}
 }
 const end=obs(y,N,v);let spectrum=[],corr=null;
 if(full){let M=samples.length;for(let k=1;k<=Math.floor(M/2);k++){let pow=0;for(let ch=0;ch<2;ch++){let re=0,im=0;for(let j=0;j<M;j++){let win=.5-.5*Math.cos(2*Math.PI*j/(M-1)),ang=2*Math.PI*k*j/M;re+=win*samples[j][ch]*Math.cos(ang);im+=win*samples[j][ch]*Math.sin(ang);}pow+=re*re+im*im;}spectrum.push(pow);}
 let norm=spectrum.reduce((a,b)=>a+b,0);spectrum=spectrum.map(x=>x/norm);
 let xy=0,xx=0,yy=0;for(let s of samples){xy+=s[0]*s[2]+s[1]*s[3];xx+=s[0]**2+s[1]**2;yy+=s[2]**2+s[3]**2;}corr=xy/Math.sqrt(xx*yy);
 }
 return {err,peak,cross,start,end,spectrum,corr};
 }
 function phases(kind){let seed=20261205+kind*109;return Array.from({length:5},(_,j)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return 2*Math.PI*(kind===0?j/phi**2:kind===1?j/Math.sqrt(2):seed/2**32);});}
 let modes=[],controls=[],maxErr=[0,0,0,0,0],maxRateError=0,maxRateRef=0,maxTV=0,maxPeakRef=0,maxMatch=0;
 function collect(r){for(let j=0;j<5;j++)maxErr[j]=Math.max(maxErr[j],r.err[j]);}
 for(let N of [32,64])for(let v of [0,.25,.5]){
  let {l,lo}=mode(N,v),rate=Math.sqrt(Math.abs(lo)),ratio=-g*l/(c*l-lo),amp=1e-6,S=Array.from({length:N},(_,j)=>amp*Math.cos(2*Math.PI*j/N)),y=prepare(N,S,ratio),T=(lo<0?Math.acosh(3):2)/rate;
  let vals=[.04,.02].map(dt=>integrate(y,N,v,T,dt,false));vals.forEach(collect);
  let estimates=vals.map(r=>lo<0?Math.acosh(r.end[6]/r.start[6])/T:Math.PI/(2*r.cross));
  let error=Math.abs(estimates[1]/rate-1),ref=Math.abs(estimates[1]-estimates[0])/rate;maxRateError=Math.max(maxRateError,error);maxRateRef=Math.max(maxRateRef,ref);
  modes.push({N,v,unstable:lo<0,rate,measured:estimates[1],error,ref,rateOverLambda:rate/l});
 }
 for(let N of [32,64])for(let v of [0,.25,.5]){
  let cases=[];for(let power of [0,2])for(let kind=0;kind<4;kind++){
   let ps=phases(kind),w=ps.map((_,j)=>(j+1)**(-power/2)),norm=Math.sqrt(w.reduce((s,x)=>s+x*x,0)/2);
   let S=Array.from({length:N},(_,j)=>.04*w.reduce((s,x,k)=>s+x*Math.cos(2*Math.PI*(k+1)*j/N+ps[k]),0)/norm);
   let y=prepare(N,S,-g/c);cases.push({power,kind,y,E:obs(y,N,v)[0]});
  }
  let target=Math.max(...cases.map(x=>x.E))+.00001;
  for(let {power,kind,y,E} of cases){let p=Math.sqrt(2*(target-E));for(let j=0;j<N;j++)y[5*N+j]=p*(j%2?-1:1);
   let initial=obs(y,N,v);maxMatch=Math.max(maxMatch,Math.abs(initial[0]-target),Math.abs(initial[1]-A/2),Math.abs(initial[2]-A/2),Math.abs(initial[3]),Math.abs(initial[5]-.04));
   let vals=[.04,.02].map(dt=>integrate(y,N,v,64,dt,true));vals.forEach(collect);
   let a=vals[0],b=vals[1],tv=.5*a.spectrum.reduce((s,x,j)=>s+Math.abs(x-b.spectrum[j]),0),peakRef=Math.abs(a.peak-b.peak);maxTV=Math.max(maxTV,tv);maxPeakRef=Math.max(maxPeakRef,peakRef);
   controls.push({N,v,power,kind,initialEnergy:initial[0],addedMomentumRMS:p,peakSpinRMS:b.peak,finalSpinRMS:b.end[5],corr:b.corr,frequencyBin:2*Math.PI*(1+b.spectrum.indexOf(Math.max(...b.spectrum)))/64,tv,peakRef});
  }
 }
 let assertions=maxErr[0]<2e-6&&maxErr[1]<2e-6&&maxErr[2]<2e-6&&maxErr[3]<1e-10&&maxErr[4]<1e-9&&maxMatch<1e-12&&maxRateError<.002&&maxRateRef<.002&&maxTV<.02&&maxPeakRef<.005;
 return {modes,controls,maxErr,maxRateError,maxRateRef,maxTV,maxPeakRef,maxMatch,trajectories:2*(modes.length+controls.length),assertions};
}
const result=certificate();console.log(JSON.stringify(result,null,2));if(!result.assertions)throw Error("certificate tolerance");
```
RESUME HERE: All programmed tolerances passed. Mixed-state long-wave obstruction is analytic, independent of finite numerical acceptance. Next test the segregated ground states and domain-wall collective modes under stable total density, including matched branch actions and geometry variations; do not assume homogeneous spectra or arithmetic specificity. Prior numerical controls are finite and selected; no fundamental discovery or decisive falsification of broader RH-as-physics conjecture; no user-facing notification warranted. Manager independent audit pending.
