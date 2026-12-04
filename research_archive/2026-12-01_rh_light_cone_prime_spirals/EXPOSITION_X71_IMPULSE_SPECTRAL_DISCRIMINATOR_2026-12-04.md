# X71 — Impulse response separates a half spectral-count exponent from an observed half power (2026-12-04)

Research Synthesis / Exposition lane, manager handoff only. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board M68 fac2ab393, I67 OBLIGATIONS 29e4f33a, EXPOSITION 920416bc, X70 57fd2b12411baf2f764d2d467a43f8b1fde5dd96. Latest unrelated Cathedral CI PASS 14:44:42Z run 47353448986. Read M68 assignments and retirement of expanding ring, not rerunning that model. I67 already derived and tested the local rotor pitch, Hessian and spectral count; M68 manager audited those. Prior archive not exhaustively recovered; no literature novelty claim.

## Physical hypothesis
Does the literal one-half exponent in I67's critical spectral count imply a universal one-half exponent in time-domain measurements? Test an independently prepared impulse of fixed kinetic energy, then measure total squared angular displacement in physical time. Compare a local monopole with zero-total-momentum compensation, local opposite neighboring kicks (dipole), a generic spectral power-law preparation, and random spectral weights. No primes or zeta inputs. No claim of autonomous relaxation or new geometry formation; this is the manager-requested exposition-side discriminator for an existing independently derived Hamiltonian.

Linearized I67 uniform-ground Hamiltonian, J1/J2=4+delta, delta>=0. Let tau=t sqrt(J2/I) be dimensionless laboratory time, x angular displacement, initial x=0 and dimensionless velocity vector b with squared norm one. Let L be periodic nearest-neighbor graph Laplacian; x''=-(delta L+L^2)x. Dimensionless energy H/J2=(||x'||^2+delta<x,Lx>+||Lx||^2)/2 exactly 1/2. These are local interactions, not global radial inertia. Diagonalize L: lambda(k)=2(1-cos k), omega_bar=sqrt(delta lambda+lambda^2), k=2pi m/N. A(tau)=sum_j x_j^2 = sum_m |bhat_m|^2 sin^2(omega_bar tau)/omega_bar^2, with zero-mode limit tau^2. A is squared angular displacement, not energy or probability. For physical velocity kick norm B in radians/sec, multiply the dimensionless A by B^2 I/J2. Every preparation in the calculation has exactly zero total conjugate angular momentum.

For the infinite chain take N->infinity first, then tau->infinity. A true local monopole has |bhat|^2=1/N; finite simulated preparation is (e0-1/N)/sqrt(1-1/N), so the exact full monopole response is A_full=(1-1/N)A_projected+tau^2/N. This correction is an identity, not a fit, and represents a different preparation carrying nonzero total angular momentum. A dipole b=(e0-e1)/sqrt(2) has weight lambda/(2N). Power-law velocity weights proportional to sqrt(lambda) (nonlocal real preparation via conjugate-symmetric Fourier amplitudes) have limiting mean normalization 4/pi. Random positive bounded spectral weights with symmetric pairs are independent preparation controls, not random material or geometry.

At delta=0, omega_bar=lambda~k^2. With low-k modal weight W(k)~C |k|^beta, 0<=beta<3, the continuum integral rescaling k=x/sqrt(tau) gives
A ~ (C/pi) tau^((3-beta)/2) int_0^infty x^(beta-4) sin^2(x^2) dx.
Proof: outside a fixed small neighborhood of zero omega_bar is bounded away from zero and the contribution is O(1); inside, after rescaling the integrable dominator is constant times x^beta min(1,x^-4). Hence dominated convergence. For the monopole beta=0, C=1: A~2 tau^(3/2)/(3 sqrt(pi)). For the dipole beta=2, C=1/2: A~sqrt(tau)/(4 sqrt(pi)). For the power preparation beta=1, C=pi/4: A~pi tau/16. The three integrals are respectively 2sqrt(pi)/3, sqrt(pi)/2, pi/4 for beta=0,2,1, using substitution y=x^2 and the ordinary sine-squared integrals. In the acoustic case delta>0, the same monopole has A~tau/(2sqrt(delta)) by k=x/tau and int sin^2(x)/x^2=pi/2. For the acoustic dipole the integrand simplifies to sin^2(omega_bar tau)/(2(delta+lambda)); using monotonic omega_bar(k) on (0,pi) and the Riemann-Lebesgue lemma after changing variable to omega_bar (integrable Jacobian), A tends to 1/(4sqrt(delta(delta+4))). The acoustic generic-power preparation is borderline, with slow growth; no quantitative asymptotic assertion for it here.

This is a concrete counterexample to identifying an observed half power with a material spectral law: SAME critical Hamiltonian and matched energy, different initial momentum-neutral spatial coupling -> exponents 3/2, 1/2, 1. The full count D(w)~sqrt(w)/pi is unchanged. The arithmetic threshold sigma=1/2 concerns convergence of squared Dirichlet weights, a different observable with different independent variable. Neither the count nor the impulse exponent implies RH or a prime logarithmic ladder. An experiment would measure J1,J2,I separately, apply calibrated equal-energy kicks and independently image all rotor angles, then compare dispersion, total norm and energy. Lowest nonzero frequency scales N^-2 at criticality and N^-1 off it; physical-time limits and global scale-clock limits cannot be interchanged, as X70/M66 also illustrate for a different system. The mode solution and energy conservation do not establish nonlinear stability or thermalization. For real compact rotors the linear approximation requires small enough kick and duration; rescale kick amplitude before testing long-time asymptotics. No damping, detector noise, laboratory validation, independent audit or full nonlinear dynamics; all constitutive ratios and preparations investigator-selected.

## Executed certificate
Three local JavaScript computations: initial single-size sweep, refined two-size sweep, and identical two-size replay below. Final 32 configurations, 160 exact Fourier-propagated time samples, not full nonlinear trajectories. N=2^18 and 2^20, tau=16,64,256,1024,4096. All assertions passed. Energy check is normalized modal sin^2+cos^2 conservation (not an independent numerical time integrator). Max normalized energy error 8.938405571257135e-13. Largest-size critical projected monopole/dipole/power/random late slopes 1.4998919312449799, 0.4999729796612321, 0.9997994358657718, 1.4986681940403623. All final analytic ratios within 0.1398261316536864 percent. First sweep used projected acoustic monopole directly, and its ratio at delta=2.3 was 0.952568; final sweep explicitly reports projection and exact center-of-mass restoration separately, also tests the dipole saturation and power coefficient. No failed assertions. Random controls at different sizes are not nested samples and not a statistical ensemble.

Reproduce with Node.js, save as x71.js:
~~~javascript
function experiment(){
 const ts=[16,64,256,1024,4096],rows=[];let maxE=0;
 for(const N of [262144,1048576]){
 let seed=711204;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const lam=Float64Array.from({length:N/2+1},(_,j)=>4*Math.sin(Math.PI*j/N)**2);
 for(const delta of [0,.25,1,2.3]){
 for(const prep of ["monopole","dipole","power","random"]){
 const weight=Float64Array.from(lam,(x,j)=>j===0?0:prep==="monopole"?1:prep==="dipole"?x/2:prep==="power"?Math.sqrt(x):.5+rnd());
 let norm=0;for(let j=1;j<=N/2;j++)norm+=(j===N/2?1:2)*weight[j]/N;
 let vals=[];
 for(const t of ts){let A=0,E=0;
 for(let j=1;j<=N/2;j++){const w=Math.sqrt(delta*lam[j]+lam[j]*lam[j]),p=(j===N/2?1:2)*weight[j]/(N*norm),s=Math.sin(w*t),c=Math.cos(w*t);A+=p*(s/w)**2;E+=p*(s*s+c*c)}
 maxE=Math.max(maxE,Math.abs(E-1));vals.push(A);}
 let slope=Math.log(vals[4]/vals[3])/Math.log(4);
 let corrected=prep==="monopole"?norm*vals[4]+ts[4]**2/N:null;
 let ratio=delta===0&&prep==="monopole"?corrected/(2/(3*Math.sqrt(Math.PI))*ts[4]**1.5):delta===0&&prep==="dipole"?vals[4]/(1/(4*Math.sqrt(Math.PI))*Math.sqrt(ts[4])):delta===0&&prep==="power"?vals[4]/(Math.PI/16*ts[4]):delta>0&&prep==="monopole"?corrected/(ts[4]/(2*Math.sqrt(delta))):delta>0&&prep==="dipole"?vals[4]*4*Math.sqrt(delta*(delta+4)):null;
 rows.push({N,delta,prep,norm,vals,slope,corrected,ratio})
 }}
 }
 if(maxE>1e-9)throw Error("energy");
 for(const r of rows){if(r.ratio!==null&&Math.abs(r.ratio-1)>.03)throw Error(JSON.stringify(r));}
 return {ts,maxE,rows};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

Executed output:
~~~json
{
  "ts": [
    16,
    64,
    256,
    1024,
    4096
  ],
  "maxE": 8.938405571257135e-13,
  "rows": [
    {
      "N": 262144,
      "delta": 0,
      "prep": "monopole",
      "norm": 0.9999961853027344,
      "vals": [
        24.211794015407673,
        192.84421413012,
        1540.9334787861176,
        12322.084939735447,
        98537.9086615725
      ],
      "slope": 1.4997162334692276,
      "corrected": 98601.53276928177,
      "ratio": 1.0000228870130532
    },
    {
      "N": 262144,
      "delta": 0,
      "prep": "dipole",
      "norm": 0.9999999999999979,
      "vals": [
        0.5630106420165416,
        1.1288376817913839,
        2.256132368573866,
        4.5135617122438605,
        9.026785291538097
      ],
      "slope": 0.4999729796612294,
      "corrected": null,
      "ratio": 0.9999725219552482
    },
    {
      "N": 262144,
      "delta": 0,
      "prep": "power",
      "norm": 1.2732395447199247,
      "vals": [
        3.1869590410390987,
        12.623426986823409,
        50.33230119161292,
        201.13998602763786,
        804.3361334139414
      ],
      "slope": 0.9997993092352636,
      "corrected": null,
      "ratio": 1.000109933908211
    },
    {
      "N": 262144,
      "delta": 0,
      "prep": "random",
      "norm": 1.0012686001805058,
      "vals": [
        24.18118481751708,
        192.54582770664985,
        1535.9383663694457,
        12269.575076936064,
        97478.33443876744
      ],
      "slope": 1.4949981573076863,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 0.25,
      "prep": "monopole",
      "norm": 0.9999961853027344,
      "vals": [
        14.0746665463221,
        62.04382538564448,
        253.81045711148337,
        1018.063543645916,
        4030.075171697164
      ],
      "slope": 0.9924895686909254,
      "corrected": 4094.0597981804262,
      "ratio": 0.9995263179151431
    },
    {
      "N": 262144,
      "delta": 0.25,
      "prep": "dipole",
      "norm": 0.9999999999999979,
      "vals": [
        0.23933611425990628,
        0.24153186918956437,
        0.24208328750716715,
        0.24242568768461303,
        0.2427019853044345
      ],
      "slope": 0.0008216666894498428,
      "corrected": null,
      "ratio": 1.0006859209572887
    },
    {
      "N": 262144,
      "delta": 0.25,
      "prep": "power",
      "norm": 1.2732395447199247,
      "vals": [
        1.331504732917746,
        2.0433442039731404,
        2.737842759582196,
        3.4313034405291125,
        4.124482873646452
      ],
      "slope": 0.1327282663164515,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 0.25,
      "prep": "random",
      "norm": 0.9996967003184771,
      "vals": [
        14.105530333539177,
        62.334649992106016,
        260.39085865448726,
        1040.2872468186317,
        4201.207322434185
      ],
      "slope": 1.0069110190238357,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 1,
      "prep": "monopole",
      "norm": 0.9999961853027344,
      "vals": [
        7.776176823304501,
        31.760272726208044,
        127.52697072915417,
        507.77847292876936,
        1983.7840125622863
      ],
      "slope": 0.9829919099031916,
      "corrected": 2047.776445026838,
      "ratio": 0.9998908422982608
    },
    {
      "N": 262144,
      "delta": 1,
      "prep": "dipole",
      "norm": 0.9999999999999979,
      "vals": [
        0.11325672177820145,
        0.11056998055721405,
        0.11198564331447489,
        0.11208880212305615,
        0.11190704626604181
      ],
      "slope": -0.0011706392462271945,
      "corrected": null,
      "ratio": 1.000927050448334
    },
    {
      "N": 262144,
      "delta": 1,
      "prep": "power",
      "norm": 1.2732395447199247,
      "vals": [
        0.5181636150077258,
        0.6895561492863599,
        0.8639673778563505,
        1.037324325801319,
        1.2102801083162331
      ],
      "slope": 0.11123697633216927,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 1,
      "prep": "random",
      "norm": 0.9995514972337922,
      "vals": [
        7.780401662621112,
        32.102498970301575,
        127.04045592407284,
        498.7186023310421,
        1744.2415648538943
      ],
      "slope": 0.9031509673893175,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 2.3,
      "prep": "monopole",
      "norm": 0.9999961853027344,
      "vals": [
        5.217886245028503,
        21.02721068594315,
        84.09368597379255,
        333.5468803862615,
        1286.35896121944
      ],
      "slope": 0.9736659164064032,
      "corrected": 1350.354054149428,
      "ratio": 0.9999576755844878
    },
    {
      "N": 262144,
      "delta": 2.3,
      "prep": "dipole",
      "norm": 0.9999999999999979,
      "vals": [
        0.06749583688645643,
        0.0650561321924792,
        0.06522389679382828,
        0.06550603154057796,
        0.06558403516207548
      ],
      "slope": 0.0008584590275854878,
      "corrected": null,
      "ratio": 0.9986017386834749
    },
    {
      "N": 262144,
      "delta": 2.3,
      "prep": "power",
      "norm": 1.2732395447199247,
      "vals": [
        0.2719163025588148,
        0.3453591942429798,
        0.4208336113420967,
        0.49638555970798587,
        0.5716005211845039
      ],
      "slope": 0.10177304253448423,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 262144,
      "delta": 2.3,
      "prep": "random",
      "norm": 0.9992231886803573,
      "vals": [
        5.225458711997639,
        21.296570796292976,
        85.23201000503882,
        328.9909514669923,
        1269.755498821651
      ],
      "slope": 0.9742154559201729,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 0,
      "prep": "monopole",
      "norm": 0.9999990463256836,
      "vals": [
        24.21245716741597,
        192.8553811590369,
        1541.1165703145655,
        12325.049688795092,
        98585.62678785219
      ],
      "slope": 1.4998919312449799,
      "corrected": 98601.53276927196,
      "ratio": 1.0000228870129537
    },
    {
      "N": 1048576,
      "delta": 0,
      "prep": "dipole",
      "norm": 1.00000000000002,
      "vals": [
        0.5630106420165266,
        1.1288376817913763,
        2.256132368573884,
        4.513561712243959,
        9.026785291538328
      ],
      "slope": 0.4999729796612321,
      "corrected": null,
      "ratio": 0.9999725219552738
    },
    {
      "N": 1048576,
      "delta": 0,
      "prep": "power",
      "norm": 1.2732395447342104,
      "vals": [
        3.186959043875835,
        12.62342703264071,
        50.332301926391814,
        201.13999779086183,
        804.3363216526925
      ],
      "slope": 0.9997994358657718,
      "corrected": null,
      "ratio": 1.0001101679638962
    },
    {
      "N": 1048576,
      "delta": 0,
      "prep": "random",
      "norm": 0.9999367944714015,
      "vals": [
        24.236799795674575,
        192.97588544401904,
        1541.2058955270397,
        12322.376569785563,
        98397.17649415949
      ],
      "slope": 1.4986681940403623,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 0.25,
      "prep": "monopole",
      "norm": 0.9999990463256836,
      "vals": [
        14.075358700913505,
        62.055366637842155,
        253.9972311320635,
        1021.0606338010307,
        4078.0636873251105
      ],
      "slope": 0.9989078828148348,
      "corrected": 4094.0597981805113,
      "ratio": 0.9995263179151639
    },
    {
      "N": 1048576,
      "delta": 0.25,
      "prep": "dipole",
      "norm": 1.00000000000002,
      "vals": [
        0.2393361142599004,
        0.24153186918957187,
        0.24208328750715952,
        0.24242568768461228,
        0.24270198530443352
      ],
      "slope": 0.0008216666894490429,
      "corrected": null,
      "ratio": 1.0006859209572847
    },
    {
      "N": 1048576,
      "delta": 0.25,
      "prep": "power",
      "norm": 1.2732395447342104,
      "vals": [
        1.331504735775211,
        2.0433442499090866,
        2.7378434948946175,
        3.431315206038796,
        4.124671137432694
      ],
      "slope": 0.13275871837530126,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 0.25,
      "prep": "random",
      "norm": 1.0003924062060525,
      "vals": [
        14.048363091762319,
        61.86711959704586,
        254.83081605971344,
        1022.8692375571416,
        4042.988927338277
      ],
      "slope": 0.9914002640433245,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 1,
      "prep": "monopole",
      "norm": 0.9999990463256836,
      "vals": [
        7.776886998036182,
        31.77190062042637,
        127.7141060500262,
        510.7770230225438,
        2031.7783826817345
      ],
      "slope": 0.995988757527673,
      "corrected": 2047.7764450268742,
      "ratio": 0.9998908422982784
    },
    {
      "N": 1048576,
      "delta": 1,
      "prep": "dipole",
      "norm": 1.00000000000002,
      "vals": [
        0.11325672177819798,
        0.11056998055720983,
        0.11198564331447251,
        0.11208880212305072,
        0.11190704626603275
      ],
      "slope": -0.0011706392462506978,
      "corrected": null,
      "ratio": 1.000927050448253
    },
    {
      "N": 1048576,
      "delta": 1,
      "prep": "power",
      "norm": 1.2732395447342104,
      "vals": [
        0.5181636178743511,
        0.6895561952376018,
        0.8639681131904372,
        1.0373360915258891,
        1.2104684203662035
      ],
      "slope": 0.11134102303481672,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 1,
      "prep": "random",
      "norm": 0.999978266964141,
      "vals": [
        7.76376004542497,
        31.621386635113588,
        126.27763934419082,
        507.621782520336,
        2089.825761563468
      ],
      "slope": 1.0207783900825447,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 2.3,
      "prep": "monopole",
      "norm": 0.9999990463256836,
      "vals": [
        5.218603739095468,
        21.038869287728527,
        84.2809455584094,
        336.54592896108437,
        1334.3553266898095
      ],
      "slope": 0.9936337919850491,
      "corrected": 1350.3540541494056,
      "ratio": 0.9999576755844711
    },
    {
      "N": 1048576,
      "delta": 2.3,
      "prep": "dipole",
      "norm": 1.00000000000002,
      "vals": [
        0.06749583688645645,
        0.06505613219247623,
        0.06522389679382559,
        0.06550603154057413,
        0.0655840351620747
      ],
      "slope": 0.0008584590276190838,
      "corrected": null,
      "ratio": 0.9986017386834631
    },
    {
      "N": 1048576,
      "delta": 2.3,
      "prep": "power",
      "norm": 1.2732395447342104,
      "vals": [
        0.2719163054282035,
        0.34535924019803393,
        0.4208343466824602,
        0.4963973257650942,
        0.5717889169486999
      ],
      "slope": 0.1019936565184304,
      "corrected": null,
      "ratio": null
    },
    {
      "N": 1048576,
      "delta": 2.3,
      "prep": "random",
      "norm": 0.9997043178467413,
      "vals": [
        5.217018697315975,
        21.131741459146966,
        84.85213792154971,
        334.976885361897,
        1347.7137526094666
      ],
      "slope": 1.0041903276424047,
      "corrected": null,
      "ratio": null
    }
  ]
}
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped linear response derivations and numerical comparisons. Not a fundamental physical discovery or decisive falsification of RH-as-physics; no independently generated arithmetic spectrum. Manager handoff: accept I67 count as a material property but reject any inference of a measured half exponent without independently specifying the coupling/initial preparation. No board edit, no other specialist task, no schedule or gate changes. Next exposition step should depend on a distinct emerging-geometry result from manager, not further generic rotor sweeps. P1/G1 OPEN. No notification.
