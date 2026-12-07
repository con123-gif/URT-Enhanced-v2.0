# SC135 — spontaneous uniform optical response from broadband motion: phase-null at leading order

2026-12-07. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-time perturbation result; P1/G1 OPEN. No fundamental arithmetic discovery. Manager handoff via this separate computation-owned file. Source preflight: AGENTS.md; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD 93da496a8ebe1b691c48881698874977aa6066e8 (M136 assigns autonomous broadband branch mixing), SPIRAL_COMPUTATION b5cf0ec0, SPIRAL_INTERACTIONS 63cdcb79, SCATTERING 9a87e999, ARITHMETIC_SPECTRUM e3034a7c inspected. SC134 c9f0fe05bdcd11838c8cb60f36e772bb09dbdc26 inspected via actual commit patch; it starts with a prepared uniform optical pump. Here reverse the direction: no prepared uniform pump, only broadband initial velocity on one sublattice. Avoid retired finite-delay, Toda and fixed-step orbit-length routes identified on board. Full historical transcripts and auxiliary archive not exhaustively retrieved. No old Cathedral gate, log, registry, board, workflow or schedule changed.

## Derivation and independent physical prediction

Keep SC134's native dimensionless diatomic chain: N divisible by four, periodic cells a_j,b_j of mass 1,r>0, x_j=b_j-a_j, y_j=a_(j+1)-b_j, V_i(s)=s²/2+c_i s³/3+s⁴/4, |c_i|<=1. H=sum_j[(a'_j²+r b'_j²)/2+V1(x_j)+V2(y_j)], P=sum_j(a'_j+r b'_j). Direct pair-force cancellation conserves H,P. Convex potentials since V_i''>=2/3. Displacement unit L, physical mass m, spring K; time unit sqrt(m/K), velocity unit L sqrt(K/m), energy K L². All coefficients and finite size are investigator-selected test materials, not fits to prime data.

Let d=mean(b-a), S=1+1/r, Omega²=2S. Exact d''=S(mean F2(y)-mean F1(x)), F_i=V_i'. Since mean x=d, mean y=-d, exact
d''+Omega² d = -S[c1 mean x²-c2 mean y²+mean x³-mean y³].
Initial all displacements zero; a'_j=A v_j, b'_j=0, mean v=0, mean v²=1, v_(j+N/2)=-v_j. Thus H0=NA²/2, P=0, d(0)=d'(0)=0. Odd spatial harmonics impose the half-ring sign reversal; no uniform optical seed. Nonuniform optical components in this sublattice preparation are not excluded. This is an impulsively prepared autonomous system, not generation from zero energy or equilibrium.

For fixed N,r,c_i and time horizon T, polynomial ODE solutions depend analytically on A locally near zero, uniformly on [0,T] (finite ODE, energy bounds and smooth analytic local flow patched over compact time). Translation by N/2 maps A to -A and leaves d invariant, so d and d' are even analytic functions of A. Linearization at A=0 gives unit-amplitude displacement fields a^(1),b^(1). Their means vanish. Put X=b^(1)-a^(1), Y=shift(a^(1))-b^(1). Then uniformly on fixed finite time interval:
d(t)=A² D2(t)+O(A⁴), d'(t)=A² D2'(t)+O(A⁴),
D2''+Omega² D2=-S[c1 mean X²-c2 mean Y²], D2(0)=D2'(0)=0.
The implied coefficient is the retarded sine convolution with sin(Omega(t-s))/Omega. This is a real reciprocal chain expansion, not a prescribed optical drive in the nonlinear simulation.

For the chosen one-sublattice velocity input, each linear Fourier mode at k (cell angle theta=2pi k/N) can be written a_hat=alpha(t) v_hat, b_hat=exp(i theta/2) beta(t) v_hat, with alpha,beta real: the gauged linear equations are alpha''=-2alpha+2cos(theta/2)beta, r beta''=2cos(theta/2)alpha-2beta, alpha(0)=beta(0)=beta'(0)=0, alpha'(0)=1. Then the squared moduli of X_hat and Y_hat coincide, both equal |v_hat|²[alpha²+beta²-2alpha beta cos(theta/2)]. Parseval gives equal strain variances Q(t) and proves independence of all initial Fourier phases at this quadratic order, even for deterministic golden phases. D2 is therefore fixed by the material frequencies and input power spectrum through forcing -S(c1-c2)Q. If c1=c2 the entire quadratic response vanishes, not just its first Taylor coefficient. Translation symmetry allows nonzero fourth-order phase effects. No claim of exact phase independence at finite amplitude.

At t=0, X=-v t+O(t³), Y=shift(v)t+O(t³); Q=t²+O(t⁴). For exact nonlinear dynamics, time reversal also maps A to -A, so d is even in time. The t⁴ coefficient is exact for each A, from d'' term of order t²:
d(t)= -S(c1-c2) A² t⁴/12 + O(t⁶) (fixed A,N).
Uniform optical energy H_p=N[d'²/(2S)+V1(d)+V2(-d)] is nonnegative and bounded above by H via Jensen and kinetic Cauchy-Schwarz. Thus H_p/H0=O(A²) on each fixed time interval, and for equal-cubic control H_p/H0=O(A⁶). Bounds are not uniform as T tends to infinity. Resonant variance forcing at twice a linear mode frequency may change long-time behavior; not excluded. No implication for RH or arithmetic frequency distributions.

Bench discriminator: calibrate r,K,c_i and broadband one-sublattice initial velocity spectrum independently, measure average relative sublattice displacement and velocity (optical zone-center port) with equal initial mechanical energy. Reverse c1-c2 or halve velocity amplitude; leading rectified signal changes sign or quarters, while matched Fourier phase scrambling does not alter leading signal. Equal cubic and linear controls separate the response from carrier preparation. Physical displacement L d and energy K L² H_p. No golden selection or arithmetic frequencies in the equations. Golden quadratic phases and mass ratio are controls only. This is ordinary nonlinear rectification; no claim of literature novelty.

## Executed result (two identical deterministic batches)

Local JavaScript tool isolate, 20 full reciprocal velocity-Verlet integrations per batch, each accompanied by a linear-chain and driven quadratic-order approximation. N=64, T=24, dt=.01,.005, samples .05, 16 odd positive spatial modes, seed 135. Equal kinetic energy at fixed A across flat-power golden, non-golden, two phase-random preparations, inverse-square velocity spectral power (amplitude 1/k), mass-ratio and material controls. Half-amplitude runs intentionally have quarter energy. No independent solver, size scaling, physical lab or prime comparison needed for the scoped mechanism. All assertions succeeded in both batches. Same deterministic replay is not independent replication.

For the fine runs, four identical-magnitude phase preparations give max difference in quadratic predictions 1.6534083130403943e-18, whereas full golden-vs-random signal differs by 1.3620050308752168e-7 at A=.02 and 8.521996049484261e-9 at A=.01 (ratio 15.982230, expected 16). Max matched timestep discrepancy in d 2.4043393375750878e-8. Max sampled relative energy discrepancy 0.00004976241620147093; max normalized momentum residual 1.1392254327391438e-14. Fine golden signal peak ~1.17267e-4, quadratic prediction ~1.17329e-4; approximation max error 3.25416e-7 versus 2.03479e-8 at half amplitude. Maximum Hp/H0 ~6.8793e-5 (golden), non-golden mass ~7.1133e-5; equal cubic ~1.2894e-10; linear at roundoff. The latter null control's reported dominant Fourier bin is meaningless. All nonzero onset predictions at t=.1 agree within 4% (actual fine discrepancies below 1%). Peak and maximum discrepancy are sampled, not rigorous sup norms. Hann-window late-half peak bin 1.5708 has spacing 2pi/12=.5236 and cannot distinguish the tested natural frequencies; no exact temporal frequency or stable recurrence law extracted. The code uses same step for nonlinear and leading approximations, so convergence of discrepancy is not independent integrator verification. Small signal requires measurement precision; no noise/loss model. Two random phases not a statistical uncertainty interval. No evidence of spontaneous arithmetic spectrum.

Full receipt:
~~~json
{
  "N": 64,
  "T": 24,
  "phasePred": 1.6534083130403943e-18,
  "phaseActual": 1.3620050308752168e-7,
  "phaseHalf": 8.521996049484261e-9,
  "phaseFull": 1.3620050308752168e-7,
  "refinement": 2.4043393375750878e-8,
  "rows": [
    {
      "name": "golden",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "golden",
      "om": 1.7989074399478673,
      "energyErr": 0.00004791396266945469,
      "momentumErr": 6.915176981384108e-15,
      "err": 3.254411299470183e-7,
      "peak": 0.0001172740809420774,
      "predPeak": 0.00011733617271396672,
      "pump": 0.00006880126384313296,
      "early": -5.3161352834624935e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005375551949824194,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "golden-half",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.01,
      "dt": 0.01,
      "kind": "golden",
      "om": 1.7989074399478673,
      "energyErr": 0.000047910347991342306,
      "momentumErr": 6.682751140657528e-15,
      "err": 2.0349484922145263e-8,
      "peak": 0.00002933016113163873,
      "predPeak": 0.00002933404317849168,
      "pump": 0.00001721464731025726,
      "early": -1.3290338317516908e-9,
      "earlyTheory": -1.3483616572915793e-9,
      "lateMean": -0.000013445822621275097,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "nongolden-phase",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "nongolden",
      "om": 1.7989074399478673,
      "energyErr": 0.00004792261342845272,
      "momentumErr": 1.1392254327391438e-14,
      "err": 2.3066619969256894e-7,
      "peak": 0.00011718268108705278,
      "predPeak": 0.00011733617271396627,
      "pump": 0.00006869290116155003,
      "early": -5.316135206440941e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005376014667800952,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000047916525071967087,
      "momentumErr": 4.30970363562988e-16,
      "err": 1.9817852026303938e-7,
      "peak": 0.00011724260624919866,
      "predPeak": 0.00011733617271396687,
      "pump": 0.00006876406859477441,
      "early": -5.316135245318906e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005375874487413912,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random-half",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.01,
      "dt": 0.01,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000047910990306210266,
      "momentumErr": 4.2825985813177425e-16,
      "err": 1.2387760847447723e-8,
      "peak": 0.000029328191313863475,
      "predPeak": 0.000029334043178491717,
      "pump": 0.00001721231800320634,
      "early": -1.3290338348382789e-9,
      "earlyTheory": -1.3483616572915793e-9,
      "lateMean": -0.000013446023882919634,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random2",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "random2",
      "om": 1.7989074399478673,
      "energyErr": 0.00004791632401168755,
      "momentumErr": 4.912791094074942e-16,
      "err": 2.6037365005019856e-7,
      "peak": 0.00011724519054063083,
      "predPeak": 0.00011733617271396696,
      "pump": 0.00006876700880335171,
      "early": -5.3161352590137346e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005375839226594868,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "power",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "power",
      "om": 1.7989074399478673,
      "energyErr": 0.00004976241620147093,
      "momentumErr": 6.152847328855238e-16,
      "err": 3.0447994845753915e-7,
      "peak": 0.0001052380588297461,
      "predPeak": 0.00010529162865533606,
      "pump": 0.00005540782358077537,
      "early": -5.312134367381851e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.000051619091488415634,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "nongolden-mass",
      "r": 2,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.01,
      "kind": "random",
      "om": 1.7320508075688772,
      "energyErr": 0.00004845354244364941,
      "momentumErr": 5.922454367202068e-16,
      "err": 1.9990908851562318e-7,
      "peak": 0.00011928215961493054,
      "predPeak": 0.00011938227044612715,
      "pump": 0.00007114117034426425,
      "early": -4.929445686730827e-9,
      "earlyTheory": -5.000000000000001e-9,
      "lateMean": -0.000053697236125398495,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "equal-cubic",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": 0.7,
      "A": 0.02,
      "dt": 0.01,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.00004791895191580409,
      "momentumErr": 8.158621347953421e-16,
      "err": 1.4730760351164522e-7,
      "peak": 1.473076035117646e-7,
      "predPeak": 2.2506031129501134e-19,
      "pump": 1.2896240426893196e-10,
      "early": -6.979551485375435e-19,
      "earlyTheory": 0,
      "lateMean": -4.0633888505310686e-9,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "linear",
      "r": 1.618033988749895,
      "c1": 0,
      "c2": 0,
      "A": 0.02,
      "dt": 0.01,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.0000479091422136424,
      "momentumErr": 3.1577388273640317e-16,
      "err": 1.1655173354219173e-17,
      "peak": 1.1655173354219173e-17,
      "predPeak": 0,
      "pump": 6.841600393254063e-31,
      "early": 1.0164395367051604e-20,
      "earlyTheory": 0,
      "lateMean": -2.89148813761043e-19,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "golden",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "golden",
      "om": 1.7989074399478673,
      "energyErr": 0.000011977894616155282,
      "momentumErr": 6.837249950236712e-15,
      "err": 3.254160420382239e-7,
      "peak": 0.0001172670045026903,
      "predPeak": 0.00011732908930151001,
      "pump": 0.00006879306445453327,
      "early": -5.35567542949168e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005375435721527609,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "golden-half",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.01,
      "dt": 0.005,
      "kind": "golden",
      "om": 1.7989074399478673,
      "energyErr": 0.000011976991032280893,
      "momentumErr": 6.366977257921125e-15,
      "err": 2.0347899002139442e-8,
      "peak": 0.000029328390714530846,
      "predPeak": 0.000029332272325377502,
      "pump": 0.00001721259523706789,
      "early": -1.3389188689865887e-9,
      "earlyTheory": -1.3483616572915793e-9,
      "lateMean": -0.000013445530442374873,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "nongolden-phase",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "nongolden",
      "om": 1.7989074399478673,
      "energyErr": 0.000011980057069704841,
      "momentumErr": 1.1327202197042308e-14,
      "err": 2.306408126309686e-7,
      "peak": 0.00011717561509941982,
      "predPeak": 0.00011732908930150968,
      "pump": 0.0000686847188811969,
      "early": -5.355675346468898e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.000053758983567583915,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000011978535163770232,
      "momentumErr": 8.61940727125976e-16,
      "err": 1.9815355401475948e-7,
      "peak": 0.00011723553364953932,
      "predPeak": 0.00011732908930151018,
      "pump": 0.00006875587554995734,
      "early": -5.355675388319102e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005375758013014126,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random-half",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.01,
      "dt": 0.005,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000011977151598063784,
      "momentumErr": 8.375461782450522e-16,
      "err": 1.238619008177443e-8,
      "peak": 0.00002932642113716866,
      "predPeak": 0.000029332272325377546,
      "pump": 0.00001721026632742119,
      "early": -1.3389188718377016e-9,
      "earlyTheory": -1.3483616572915793e-9,
      "lateMean": -0.000013445731550038055,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "random2",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "random2",
      "om": 1.7989074399478673,
      "energyErr": 0.000011978484892871677,
      "momentumErr": 6.816921159502609e-16,
      "err": 2.6035053726544796e-7,
      "peak": 0.0001172381173839068,
      "predPeak": 0.00011732908930151018,
      "pump": 0.00006875881481180412,
      "early": -5.35567540295922e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.000053757228832103806,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "power",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "power",
      "om": 1.7989074399478673,
      "energyErr": 0.000012439872059566426,
      "momentumErr": 1.8539857149502126e-15,
      "err": 3.044231137045708e-7,
      "peak": 0.00010523064799282259,
      "predPeak": 0.00010528404671896877,
      "pump": 0.00005540089381564315,
      "early": -5.351519028428103e-9,
      "earlyTheory": -5.393446629166317e-9,
      "lateMean": -0.00005161814993888968,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "nongolden-mass",
      "r": 2,
      "c1": 0.7,
      "c2": -0.3,
      "A": 0.02,
      "dt": 0.005,
      "kind": "random",
      "om": 1.7320508075688772,
      "energyErr": 0.000012112823879695256,
      "momentumErr": 1.0137290312739466e-15,
      "err": 1.9987878401708857e-7,
      "peak": 0.00011927511482843134,
      "predPeak": 0.00011937521444175353,
      "pump": 0.00007113279426219885,
      "early": -4.966144811474464e-9,
      "earlyTheory": -5.000000000000001e-9,
      "lateMean": -0.00005369426302777399,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "equal-cubic",
      "r": 1.618033988749895,
      "c1": 0.7,
      "c2": 0.7,
      "A": 0.02,
      "dt": 0.005,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000011979141767648471,
      "momentumErr": 7.914675859144182e-16,
      "err": 1.4729516690751636e-7,
      "peak": 1.472951669069316e-7,
      "predPeak": 1.0110796459284959e-18,
      "pump": 1.2894398218487335e-10,
      "early": -9.283481101907132e-19,
      "earlyTheory": 0,
      "lateMean": -4.061605816192725e-9,
      "latePeakOmega": 1.5707963267948966
    },
    {
      "name": "linear",
      "r": 1.618033988749895,
      "c1": 0,
      "c2": 0,
      "A": 0.02,
      "dt": 0.005,
      "kind": "random",
      "om": 1.7989074399478673,
      "energyErr": 0.000011976689617387848,
      "momentumErr": 3.3881317890172014e-16,
      "err": 7.724940478959219e-18,
      "peak": 7.724940478959219e-18,
      "predPeak": 0,
      "pump": 3.004238901875399e-31,
      "early": 1.6940658945086007e-20,
      "earlyTheory": 0,
      "lateMean": -3.310487102185557e-19,
      "latePeakOmega": 1.5707963267948966
    }
  ]
}
~~~

Executed replay (standalone JS):
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2, N=64,T=24;
 let seed=135; function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const modes=Array.from({length:N/4},(_,j)=>2*j+1), random=modes.map(()=>2*Math.PI*rnd()),random2=modes.map(()=>2*Math.PI*rnd());
 function run(name,r,c1,c2,A,dt,kind,quart=1){
  const S=1+1/r,om=Math.sqrt(2*S);
  const p0=Float64Array.from({length:N},(_,i)=>modes.reduce((z,k,j)=>z+(kind==="power"?1/k:1)*Math.cos(2*Math.PI*k*i/N+(kind==="golden"?2*Math.PI*k*k/phi**2:kind==="nongolden"?2*Math.PI*k*k/Math.sqrt(2):kind==="random"?random[j]:kind==="random2"?random2[j]:0)),0));
  let norm=Math.sqrt(p0.reduce((z,v)=>z+v*v,0)/N);for(let i=0;i<N;i++)p0[i]*=A/norm;
  const make=()=>({a:new Float64Array(N),b:new Float64Array(N),p:p0.slice(),q:new Float64Array(N),f:new Float64Array(N),h:new Float64Array(N),x:new Float64Array(N),y:new Float64Array(N)});
  let u=make(),l=make(),D=0,V=0,F=0;
  function forces(o,C1,C2,Q){let vx=0,vy=0;for(let i=0;i<N;i++){let x=o.b[i]-o.a[i],y=o.a[(i+1)%N]-o.b[i];vx+=x*x;vy+=y*y;o.x[i]=x+C1*x*x+Q*x*x*x;o.y[i]=y+C2*y*y+Q*y*y*y}for(let i=0;i<N;i++){o.f[i]=o.x[i]-o.y[(i+N-1)%N];o.h[i]=(o.y[i]-o.x[i])/r}return -S*(c1*vx-c2*vy)/N}
  function drift(o){for(let i=0;i<N;i++){o.p[i]+=.5*dt*o.f[i];o.q[i]+=.5*dt*o.h[i];o.a[i]+=dt*o.p[i];o.b[i]+=dt*o.q[i]}}
  function kick(o){for(let i=0;i<N;i++){o.p[i]+=.5*dt*o.f[i];o.q[i]+=.5*dt*o.h[i]}}
  function diag(o){let E=0,d=0,v=0,P=0;for(let i=0;i<N;i++){let x=o.b[i]-o.a[i],y=o.a[(i+1)%N]-o.b[i];E+=.5*(o.p[i]**2+r*o.q[i]**2+x*x+y*y)+(c1*x**3+c2*y**3)/3+quart*(x**4+y**4)/4;d+=x;v+=o.q[i]-o.p[i];P+=o.p[i]+r*o.q[i]}d/=N;v/=N;return {E,d,P,Hp:N*(v*v/(2*S)+d*d+(c1-c2)*d**3/3+quart*d**4/2)}}
  const E0=diag(u).E; let energyErr=0,momentumErr=0,err=0,peak=0,predPeak=0,pump=0,early=0,series=[],predSeries=[],mean=0;
  forces(u,c1,c2,quart);F=forces(l,0,0,0);
  let steps=Math.round(T/dt),sample=Math.round(.05/dt);
  for(let j=1;j<=steps;j++){
   drift(u);drift(l); V+=.5*dt*(F-om*om*D);D+=dt*V;
   forces(u,c1,c2,quart);F=forces(l,0,0,0);V+=.5*dt*(F-om*om*D);kick(u);kick(l);
   if(j===Math.round(.1/dt))early=diag(u).d;
   if(j%sample===0){const z=diag(u);energyErr=Math.max(energyErr,Math.abs(z.E/E0-1));momentumErr=Math.max(momentumErr,Math.abs(z.P)/(N*A));err=Math.max(err,Math.abs(z.d-D));peak=Math.max(peak,Math.abs(z.d));predPeak=Math.max(predPeak,Math.abs(D));pump=Math.max(pump,z.Hp/E0);series.push(z.d);predSeries.push(D)}
  }
  const tail=series.slice(series.length/2),avg=tail.reduce((a,b)=>a+b,0)/tail.length;let best=0,bestj=0;
  for(let j=1;j<tail.length/2;j++){let re=0,im=0;for(let i=0;i<tail.length;i++){const x=(tail[i]-avg)*Math.sin(Math.PI*i/(tail.length-1))**2,ang=2*Math.PI*j*i/tail.length;re+=x*Math.cos(ang);im+=x*Math.sin(ang)}let m=Math.hypot(re,im);if(m>best){best=m;bestj=j}}
  const earlyTheory=-S*(c1-c2)*A*A*.1**4/12;
  if(energyErr>2e-4||momentumErr>1e-11||!Number.isFinite(err))throw Error(JSON.stringify({name,energyErr,momentumErr,err}));
  return {name,r,c1,c2,A,dt,kind,om,energyErr,momentumErr,err,peak,predPeak,pump,early,earlyTheory,lateMean:avg,latePeakOmega:bestj*2*Math.PI/(tail.length*.05),series,predSeries};
 }
 let rows=[];
 for(let dt of [.01,.005])for(let [name,r,c1,c2,kind,quart] of [["golden",phi,.7,-.3,"golden",1],["nongolden-phase",phi,.7,-.3,"nongolden",1],["random",phi,.7,-.3,"random",1],["random2",phi,.7,-.3,"random2",1],["power",phi,.7,-.3,"power",1],["nongolden-mass",2,.7,-.3,"random",1],["equal-cubic",phi,.7,.7,"random",1],["linear",phi,0,0,"random",0]]){
   rows.push(run(name,r,c1,c2,.02,dt,kind,quart));
   if(["golden","random"].includes(name))rows.push(run(name+"-half",r,c1,c2,.01,dt,kind,quart));
 }
 const diff=(a,b,key)=>Math.max(...a[key].map((x,i)=>Math.abs(x-b[key][i])));
 const fine=rows.filter(x=>x.dt===.005),coarse=rows.filter(x=>x.dt===.01);
 const phase=fine.filter(x=>["golden","nongolden-phase","random","random2"].includes(x.name));
 const base=phase[0],phasePred=Math.max(...phase.map(x=>diff(base,x,"predSeries"))),phaseActual=Math.max(...phase.map(x=>diff(base,x,"series")));
 const half=fine.find(x=>x.name==="golden-half"),halfRandom=fine.find(x=>x.name==="random-half"),fullRandom=fine.find(x=>x.name==="random");
 const refinement=Math.max(...fine.map(x=>diff(x,coarse.find(y=>y.name===x.name),"series")));
 const phaseHalf=diff(half,halfRandom,"series"),phaseFull=diff(base,fullRandom,"series");
 const lin=fine.find(x=>x.name==="linear");
 if(phasePred>1e-13||lin.peak>1e-13||phaseHalf>phaseFull/8||base.err/half.err<8)throw Error(JSON.stringify({phasePred,linear:lin.peak,phaseHalf,phaseFull,fullErr:base.err,halfErr:half.err}));
 for(let x of fine.filter(x=>x.earlyTheory!==0))if(Math.abs(x.early/x.earlyTheory-1)>.04)throw Error(JSON.stringify({early:x.name,value:x.early/x.earlyTheory}));
 return {N,T,phasePred,phaseActual,phaseHalf,phaseFull,refinement,rows:rows.map(({series,predSeries,...rest})=>rest)};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE / manager handoff: check Fourier gauge and translation-even expansion, and distinction between finite-time rectification and persistent oscillations. SC134 depletion and SC135 inverse broadband rectification are explained by ordinary material coefficients. Retire direct diatomic pump/rectification sweeps as evidence for arithmetic selection; next distinct mechanism must produce independent persistent temporal scales, not simply weak prepared phase mixing or imposed logarithmic profiles. No user-facing discovery warranted. Independent audit pending.
