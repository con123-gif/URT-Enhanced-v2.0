# X99 — Short-window wave readout without mistaking endpoint work for spectral selection
2026-12-05 | Synthesis/exposition lane | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (discrete identity and finite test only). P1/G1 OPEN.

## Continuity and correction
Manager BOARD latest M99 read, as requested: explain stationary versus finite-window spectral moment and disconnected geometry; no duplicate manuscript. X98 commit 42126cf178e52ecff70d83a8b324f59ee4375714 read. Its actual receipt reports max normalized energy residual 0.0005052675217188877, NOT 5.83e-9 as stated in the previous user-facing summary. The archived receipt is authoritative; no edit to pinned prior note. Root AGENTS, leading docs/RESEARCH_STATE, cathedral RESEARCH_LOG and RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and latest CI summary read (21:49:08 UTC PASS at 71d17fc, not this run). Board search found M92 internal resonance; do not repeat Floquet scans. Archive and auxiliary files not exhaustively retrieved. No old gates, board, specialist files, registry or schedules changed.

## Physical hypothesis and discriminating measurement
An observer who measures only a short vibration record may confuse finite-window exchange of kinetic and potential energy with a change in wave spectrum. M99 establishes that below the geometric barrier E=1/4 the left/right accessible stiffness intervals are disjoint for strictly increasing k. Does a finite-window diagnostic preserve that distinction even for nearly dark waves, without assuming equilibration or fitting a frequency? Same reciprocal dimensionless Hamiltonian H=(p²+v²+k(x)q²)/2+(x²-1)²/4; units as in M99 (ell, E0, m, time ell sqrt(m/E0)). No arithmetic input. For q''=-k(x)q, let A=integral (kq)², B=integral kq², D=integral v², W=qv. Then D-B=Delta W exactly. Corrected R=A/B is a weighted mean of k over the observed path (if B>0), not a measured stationary spectral moment in a nonstationary preparation. Raw A/D has relative error versus R exactly -Delta W/D. If q is identically zero, both ratios are undefined, not zero. Small signal requires experimental noise floor calibration. Under stationarity or growing D with bounded endpoint W, raw ratio approaches the same limit if one exists; no ergodicity implied.

New independent numerical certificate: velocity Verlet for reciprocal geometry has an exact DISCRETE virial identity, independent of timestep: q_next-q=h v_half, v=v_half+h k q/2, v_next=v_half-h k_next q_next/2; hence W_next-W=h v_half²-h(k q²+k_next q_next²)/2. Sum to obtain D_mid-B_trap=Delta W. A_trap/B_trap is a convex average of sampled k regardless of how x evolves; no numerical cancellation or stationarity assumption is needed. This is a measurement/integrator identity, not a bound on a continuous trajectory's discretization error. Exact relative raw error magnitude is |Delta W|/D_mid. To resolve a guaranteed gap g=k(L)-k(-L) with uncorrected measurements, ensure each absolute error is less than g/2 (e.g. via k_max |Delta W|/D_mid), or use corrected ratio directly. As E approaches 1/4 below, L=sqrt(1-2sqrt(E))~sqrt(2(1/4-E)); the guaranteed gap shrinks, not necessarily actual measured spectral gap. At or above barrier no disjoint bound follows. Constant stiffness gives no distinction even if disconnected. Lab test: measure q, v, x and independently calibrated k(x) at both ends and through window; compare short raw and corrected readout, varying observation length and initial phase. No actual laboratory evidence.

## Executed controls
Seeded randomly selected phase, sign, wave energy fraction from 1e-12 to about 0.5, warm-up times and both initial wells; flat, quadratic generic power and seeded positive polynomial control; energies 0.1, 0.24, 0.2499 and 0.4; windows 0.04, 0.4, 4, 20; same initial preparations at h=.002 and .001. Geometry and internal wave evolve reciprocally, no prescribed x(t). Assertions check the exact discrete virial, ratio bounds and below-barrier disconnection at both resolutions; energy and refinement checks are finite numerical diagnostics, not rigorous error bounds. 2304 integrations, 12300825 steps. All assertions passed in JavaScript sandbox. Note the raw ratio can be enormous near a turning point with tiny integrated kinetic energy, not evidence of high-frequency modes. No spectral lines inferred. Parameter choices, time windows and seed investigator-selected; ideal noiseless readout, no independent integrator or laboratory test. Above-barrier memory not established. No substantial new law or decisive broad falsification.

## Replay (save as x99.js; node x99.js)
~~~javascript
function experiment(){
 let seed=991205;function u(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}
 let a=.2+.6*u(),b=.2+.6*u();
 const laws={flat:[4,0,0],power:[1,1,0],random:[1,a,b]};
 function one(law,E,x0,f,phase,dir,warm,T,h){
  const [c,a,b]=law,k=x=>c+a*(x+2)**2+b*(x+2)**4,kp=x=>2*a*(x+2)+4*b*(x+2)**3;
  let x=x0,q=Math.sqrt(2*E*f/k(x))*Math.sin(phase),v=Math.sqrt(2*E*f)*Math.cos(phase),p=dir*Math.sqrt(2*E*(1-f)),fx=x*(1-x*x)-kp(x)*q*q/2,fq=-k(x)*q;
  const H=()=>.5*(p*p+v*v+k(x)*q*q)+(x*x-1)**2/4;
  let maxE=0,cross=0,A=0,B=0,D=0,W=0,n0=Math.round(warm/h),n=Math.round(T/h),minK=Infinity,maxK=0;
  for(let j=0;j<n0+n;j++){
   if(j===n0){W=q*v;minK=k(x);maxK=k(x)}
   let oldK=k(x),oldB=oldK*q*q,oldA=oldK*oldB,xprev=x;
   p+=h*fx/2;v+=h*fq/2;let mid=v;x+=h*p;q+=h*v;
   let K=k(x);fx=x*(1-x*x)-kp(x)*q*q/2;fq=-K*q;p+=h*fx/2;v+=h*fq/2;
   if(x*xprev<0)cross++;
   maxE=Math.max(maxE,Math.abs(H()-E)/E);
   if(j>=n0){D+=h*mid*mid;B+=h*(oldB+K*q*q)/2;A+=h*(oldA+K*K*q*q)/2;minK=Math.min(minK,K);maxK=Math.max(maxK,K)}
  }
  let dW=q*v-W,raw=A/D,corr=A/B,vir=Math.abs(D-B-dW)/(D+B+Math.abs(dW)),relativeError=Math.abs(raw/corr-1),boundErr=Math.abs(relativeError-Math.abs(dW)/D);
  return {raw,corr,vir,boundErr,maxE,cross,minK,maxK,D,B,relativeError,steps:n+n0};
 }
 let cases=[];for(let law of Object.keys(laws))for(let E of [.1,.24,.2499,.4])for(let x0 of [-1,1])for(let T of [.04,.4,4,20])for(let j=0;j<12;j++){
   let f=10**(-12+11.7*u()),phase=2*Math.PI*u(),dir=u()<.5?-1:1,warm=Math.round(2*u()*100)/100;
   cases.push({law,E,x0,T,f,phase,dir,warm})
 }
 let result=[],max={vir:0,boundErr:0,energy:0,refCorrRel:0,steps:0},groups={};
 for(let c of cases){
  const run=h=>one(laws[c.law],c.E,c.x0,c.f,c.phase,c.dir,c.warm,c.T,h);
  let r=run(.002),s=run(.001);
  let key=[c.law,c.E,c.T].join('/'),g=groups[key]??={n:0,rawOutside:0,corrOutside:0,anyCross:0,rawErrorMax:0,minB:Infinity,leftMax:-Infinity,rightMin:Infinity};
  const kk=x=>laws[c.law][0]+laws[c.law][1]*(x+2)**2+laws[c.law][2]*(x+2)**4;
  for(let z of [r,s]){
   if(!(z.corr>=z.minK-1e-9&&z.corr<=z.maxK+1e-9&&z.vir<1e-10&&z.boundErr<1e-6&&z.maxE<.001))throw Error(JSON.stringify({c,z}));
   if(c.E<.25){let L=Math.sqrt(1-2*Math.sqrt(c.E)),U=Math.sqrt(1+2*Math.sqrt(c.E)),lo=kk(c.x0<0?-U:L),hi=kk(c.x0<0?-L:U);
    if(z.cross||z.corr<lo-1e-7||z.corr>hi+1e-7)throw Error(JSON.stringify({c,z,lo,hi}));
   }
   max.vir=Math.max(max.vir,z.vir);max.boundErr=Math.max(max.boundErr,z.boundErr);max.energy=Math.max(max.energy,z.maxE);max.steps+=z.steps;
  }
  max.refCorrRel=Math.max(max.refCorrRel,Math.abs(r.corr/s.corr-1));
  g.n++;g.rawErrorMax=Math.max(g.rawErrorMax,s.relativeError);g.minB=Math.min(g.minB,s.B);g.anyCross+=+(s.cross>0);
  if(c.E<.25){let L=Math.sqrt(1-2*Math.sqrt(c.E)),U=Math.sqrt(1+2*Math.sqrt(c.E)),lo=kk(c.x0<0?-U:L),hi=kk(c.x0<0?-L:U);g.rawOutside+=+(s.raw<lo-1e-7||s.raw>hi+1e-7);g.corrOutside+=+(s.corr<lo-1e-7||s.corr>hi+1e-7)}
  if(c.x0<0)g.leftMax=Math.max(g.leftMax,s.corr);else g.rightMin=Math.min(g.rightMin,s.corr);
  result.push({c,r,s})
 }
 if(max.refCorrRel>.02)throw Error(JSON.stringify(max));
 return {seed:991205,laws,count:cases.length,integrations:cases.length*2,max,groups};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "seed": 991205,
  "laws": {
    "flat": [
      4,
      0,
      0
    ],
    "power": [
      1,
      1,
      0
    ],
    "random": [
      1,
      0.4279829025967047,
      0.3824692978756502
    ]
  },
  "count": 1152,
  "integrations": 2304,
  "max": {
    "vir": 1.2479778875946436e-14,
    "boundErr": 9.094947017729282e-13,
    "energy": 0.000020707527463350216,
    "refCorrRel": 0.00021097317343921063,
    "steps": 12300825
  },
  "groups": {
    "flat/0.1/0.04": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 99.9126291868963,
      "minB": 1.4440308836601904e-14,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.1/0.4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 16.79397990844367,
      "minB": 1.749547798305608e-14,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.1/4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.28215512875683957,
      "minB": 1.5282891430491957e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.1/20": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.03751385593944612,
      "minB": 5.192928496072636e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.24/0.04": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 179.6449573617868,
      "minB": 4.857967106860821e-13,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.24/0.4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 13.850382529688734,
      "minB": 3.212844556645709e-13,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.24/4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.28188295209496284,
      "minB": 2.5170026918022102e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.24/20": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.03794118046609185,
      "minB": 2.0145237929044557e-11,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.2499/0.04": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 873.8127979243127,
      "minB": 4.231710361792565e-14,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.2499/0.4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 15.97956721080217,
      "minB": 4.114536046970628e-13,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.2499/4": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.2821491086036214,
      "minB": 1.5602891458248799e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.2499/20": {
      "n": 24,
      "rawOutside": 24,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.0378179517267736,
      "minB": 1.4201327155194601e-11,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.4/0.04": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 3,
      "rawErrorMax": 28.93982321685216,
      "minB": 4.7503358889252575e-14,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.4/0.4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 7,
      "rawErrorMax": 17.345136166057863,
      "minB": 2.2169286814310675e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.4/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 24,
      "rawErrorMax": 0.2773046011610587,
      "minB": 3.2057206903744823e-12,
      "leftMax": 4,
      "rightMin": 4
    },
    "flat/0.4/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 24,
      "rawErrorMax": 0.03791517478509587,
      "minB": 5.6187355638624566e-11,
      "leftMax": 4,
      "rightMin": 4
    },
    "power/0.1/0.04": {
      "n": 24,
      "rawOutside": 20,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 2651.1118592752223,
      "minB": 1.1172021180800067e-15,
      "leftMax": 2.942312842976745,
      "rightMin": 7.871482796497436
    },
    "power/0.1/0.4": {
      "n": 24,
      "rawOutside": 22,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 29.90803302416572,
      "minB": 9.303991343357147e-15,
      "leftMax": 2.9153719620269363,
      "rightMin": 8.519398829684864
    },
    "power/0.1/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.1727478852702624,
      "minB": 4.788528366144634e-13,
      "leftMax": 2.475382713170589,
      "rightMin": 9.087665774611418
    },
    "power/0.1/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.07006194247273134,
      "minB": 3.8169108231408144e-12,
      "leftMax": 2.314824907302283,
      "rightMin": 9.562526944787395
    },
    "power/0.24/0.04": {
      "n": 24,
      "rawOutside": 17,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 39.494912138483734,
      "minB": 1.5494299313412994e-13,
      "leftMax": 4.076367006044268,
      "rightMin": 5.8136532369942815
    },
    "power/0.24/0.4": {
      "n": 24,
      "rawOutside": 20,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 20.609071332723605,
      "minB": 8.680188228627966e-14,
      "leftMax": 4.134574208015889,
      "rightMin": 6.283064173202056
    },
    "power/0.24/4": {
      "n": 24,
      "rawOutside": 2,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.26025486715205615,
      "minB": 1.821344137845601e-12,
      "leftMax": 4.128849759832114,
      "rightMin": 6.0816747203056645
    },
    "power/0.24/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.039298194663614394,
      "minB": 7.359710005304698e-12,
      "leftMax": 3.5031714246983414,
      "rightMin": 7.856612378690542
    },
    "power/0.2499/0.04": {
      "n": 24,
      "rawOutside": 19,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 836.535692447453,
      "minB": 4.783263489778036e-16,
      "leftMax": 4.374684395116074,
      "rightMin": 5.879690507955184
    },
    "power/0.2499/0.4": {
      "n": 24,
      "rawOutside": 20,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 13.646146727953258,
      "minB": 2.3247492675354584e-13,
      "leftMax": 4.497574182450948,
      "rightMin": 6.112554195325662
    },
    "power/0.2499/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.23571691424211783,
      "minB": 2.950533177166924e-12,
      "leftMax": 4.74055422608805,
      "rightMin": 5.280378401489255
    },
    "power/0.2499/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.04457298458234771,
      "minB": 7.364104590320271e-12,
      "leftMax": 4.320857334653065,
      "rightMin": 6.556393060203349
    },
    "power/0.4/0.04": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 4,
      "rawErrorMax": 1297.5874125864675,
      "minB": 3.612141134297722e-13,
      "leftMax": 5.813665538273991,
      "rightMin": 4.274582181806941
    },
    "power/0.4/0.4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 6,
      "rawErrorMax": 50.69886760788426,
      "minB": 1.4272654662908882e-13,
      "leftMax": 6.23440370652177,
      "rightMin": 3.3326555304549603
    },
    "power/0.4/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 22,
      "rawErrorMax": 0.19602328778456346,
      "minB": 3.916211357581545e-12,
      "leftMax": 9.569294611399394,
      "rightMin": 2.4655731973984953
    },
    "power/0.4/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 24,
      "rawErrorMax": 0.042453969308336115,
      "minB": 6.877094100703832e-11,
      "leftMax": 7.28413790340342,
      "rightMin": 6.760935490574932
    },
    "random/0.1/0.04": {
      "n": 24,
      "rawOutside": 22,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 481.10953890349174,
      "minB": 1.1259991047124906e-14,
      "leftMax": 3.2737174074869513,
      "rightMin": 21.744805325774426
    },
    "random/0.1/0.4": {
      "n": 24,
      "rawOutside": 18,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 15.829856835777175,
      "minB": 8.655154017860109e-15,
      "leftMax": 3.248908657583062,
      "rightMin": 21.60209776204538
    },
    "random/0.1/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.20462785430036634,
      "minB": 9.994324174377637e-13,
      "leftMax": 2.5013198892532453,
      "rightMin": 30.864587883164596
    },
    "random/0.1/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.06060390049211106,
      "minB": 2.3472259822308223e-12,
      "leftMax": 2.3155403220089146,
      "rightMin": 34.35039159971322
    },
    "random/0.24/0.04": {
      "n": 24,
      "rawOutside": 20,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 2089.106464325893,
      "minB": 4.256892121585259e-14,
      "leftMax": 6.5175319094197235,
      "rightMin": 16.417992276586347
    },
    "random/0.24/0.4": {
      "n": 24,
      "rawOutside": 15,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 30.537740652811898,
      "minB": 2.4431836616887714e-13,
      "leftMax": 6.099804182339547,
      "rightMin": 12.549235505151305
    },
    "random/0.24/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.26884205999563093,
      "minB": 7.595248628576472e-13,
      "leftMax": 6.126411732786236,
      "rightMin": 13.396831754676713
    },
    "random/0.24/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.042488867007608455,
      "minB": 6.007312527448622e-12,
      "leftMax": 4.966097296210612,
      "rightMin": 26.27687917206079
    },
    "random/0.2499/0.04": {
      "n": 24,
      "rawOutside": 18,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 115.45916620519893,
      "minB": 1.0190054955866456e-13,
      "leftMax": 6.134705277653271,
      "rightMin": 17.46913544941295
    },
    "random/0.2499/0.4": {
      "n": 24,
      "rawOutside": 11,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 13.034118763270431,
      "minB": 1.0610292046709795e-13,
      "leftMax": 5.984133318582776,
      "rightMin": 12.48286462311311
    },
    "random/0.2499/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.19593844377785385,
      "minB": 1.536707971829695e-12,
      "leftMax": 8.2637275077087,
      "rightMin": 9.898706580413291
    },
    "random/0.2499/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 0,
      "rawErrorMax": 0.04199247853489507,
      "minB": 2.778323633356987e-11,
      "leftMax": 7.163873005279363,
      "rightMin": 18.938182528459137
    },
    "random/0.4/0.04": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 4,
      "rawErrorMax": 567.2493465461843,
      "minB": 2.435755896143556e-16,
      "leftMax": 14.439246132444968,
      "rightMin": 5.106565013675971
    },
    "random/0.4/0.4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 8,
      "rawErrorMax": 6.325015130653298,
      "minB": 4.98630629056558e-14,
      "leftMax": 9.77588934294137,
      "rightMin": 4.714883477901417
    },
    "random/0.4/4": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 24,
      "rawErrorMax": 0.2660838359672748,
      "minB": 1.929979178602009e-12,
      "leftMax": 39.59106987141494,
      "rightMin": 3.1667659410300457
    },
    "random/0.4/20": {
      "n": 24,
      "rawOutside": 0,
      "corrOutside": 0,
      "anyCross": 24,
      "rawErrorMax": 0.03553459661104552,
      "minB": 1.940384278939244e-11,
      "leftMax": 29.785088639317948,
      "rightMin": 26.139259247485843
    }
  }
}
~~~

RESUME HERE: Manager audit requested via this note. Use this short-window identity to avoid interpreting transient kinetic/potential imbalance as a spectral shift; retain M99 barrier scope and X98 receipt correction. Distinct next step: a finite measurement-noise bound or an independently derived transport observable above barrier, not another spectrum sweep. No gate closed.