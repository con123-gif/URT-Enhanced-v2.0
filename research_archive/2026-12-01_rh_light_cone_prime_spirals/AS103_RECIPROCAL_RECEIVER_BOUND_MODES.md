# AS103 — reciprocal receiver creates its own persistent spectral lines — 2026-12-05

Manager handoff / arithmetic spectrum. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linear lattice threshold; numerical certificate executed in local JavaScript, not independent CI. P1/G1 remain open. No RH proof or fundamental novelty claim. Preflight: AS102 (2ebdaf790baa6b7e696bd598e48725b18ed2ec4b), root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and latest unrelated Cathedral CI summary 2aa90d1 checked. Shared board filename not resolved; this note serves as manager handoff. Historical auxiliary archives not exhaustively reviewed. Standard surface Green-function context: https://cpoli.github.io/tbkit/api/gallery/tight_binding/plot_surface_greens_function.html and https://doi.org/10.1103/PhysRevB.101.115405 .

## Hypothesis and independently testable physical discriminator

Could an autonomous conservative receiver turn a wave continuum into apparently intrinsic discrete resonances? Equal masses m, physical time unit t0, displacement unit ell. Hamiltonian H/(m ell^2/t0^2) = (v^T v + x^T K x)/2. K is a symmetric tridiagonal stiffness matrix; receiver site 0 has diagonal d and coupling -g to source site 1. Source has diagonal a and adjacent offdiagonal -b. a,b,d,g dimensionless squared angular frequencies, physical stiffness m/t0^2 times each entry. The tested values a=3,b=1,g=.7,d>=1.1 allow realization with positive connecting and grounding springs; randomness/power profiles only modify grounding springs. No external clock/drive after initial source displacement, receiver initially at rest; normalized H=1 for every preparation. The receiver backreacts by exactly the same coupling g that excites it. Calibrate d with the coupling disconnected and measure the source band separately. No primes, zeta amplitudes, golden ratio, RH exponents or logarithmic clock put into dynamics.

For the uniform semi-infinite source, the normal-mode squared-frequency band is [a-2b,a+2b]. The surface resolvent G(E) obeys G=1/(E-a-b^2 G) by eliminating the tail. Outside the band its real root is G(E)=2/(E-a+sgn(E-a)sqrt((E-a)^2-4b^2)). Receiver pole solves F(E)=E-d-g^2 G(E)=0. F'(E)>0 outside the band since G' is negative. At the lower/upper edge G= -1/b,+1/b. Hence a localized mode below the band exists iff d<a-2b+g^2/b and above iff d>a+2b-g^2/b (positive E also required for stable mechanical modes). Equality is the nonnormalizable edge limit. Here thresholds 1.49 and 4.51; all simulated matrices positive by strict diagonal dominance. Localized mode ratio r=-bG, |r|<1, source amplitude relative to receiver u=(d-E)/g. Normalized receiver weight 1/(1+u^2/(1-r^2)), so source-only initial displacement A produces bound receiver component A*u/(1+u^2/(1-r^2))*cos(sqrt(E)*t). This predicts both frequency and signed amplitude before numerical readout. Finite-chain modes are all discrete; only the separated localized pole survives the infinite-chain limit as a persistent isolated line, not merely a finite-time spectral peak. In the uniform model the remaining absolutely continuous spectral contribution tends to zero by Fourier cancellation; no decay rate claim near edges. Physical prediction: vary only detector grounding stiffness through either threshold, at fixed source material and coupling; an isolated long-lived frequency appears or disappears and shifts with detector calibration, despite unchanged source spectrum. This distinguishes receiver-induced modes from an intrinsic arithmetic source spectrum. It is a standard class of boundary-mode physics, not a new universal physical law.

## Executed experiment

Velocity Verlet at dt=.05 and .025, N=256, t=300, 27 configurations and three additional N=384 fine checks (57 integrations). Controls: two deterministic grounding profiles a_j=3+.4/j^p (p=.5,2) and two independent seeded random grounding profiles a_j=3+.4*(2U-1). Same normalized total energy (source displacement differs to match energy), receiver starts unexcited. Sample every .25; early RMS t=20..80, late t=180..300, normalized by initial source displacement. Late spectral peak uses Hann window and angular frequency scan .005 steps; finite window resolution about .052, grid spacing not precision. Predicted time-domain residual compares against signed analytic coefficient at the integrator's known numerical dispersion frequency (not fitted). Monitor far boundary amplitude and compare N=384. Numerical energy error is sampled, not exact energy conservation by integrator. All predefined assertion thresholds in replay passed. Results:
```json
{
  "configurations": 30,
  "integrations": 57,
  "maxEnergy": 0.0005838382471532455,
  "maxFar": 2.5808945102060667e-19,
  "maxRefine": 0.00020285732919222976,
  "maxSizeError": 0,
  "uniform": [
    {
      "d": 1.1,
      "late": 0.23609695254849664,
      "early": 0.23603951818330082,
      "peak": 0.89,
      "expected": 0.8883605964000303,
      "error": 0.0001459080180645648
    },
    {
      "d": 1.8,
      "late": 0.000955997156752071,
      "early": 0.02229612887783092,
      "peak": 1,
      "expected": null,
      "error": null
    },
    {
      "d": 3,
      "late": 0.0003443740875138803,
      "early": 0.007949959768942912,
      "peak": 2.235,
      "expected": null,
      "error": null
    },
    {
      "d": 4.2,
      "late": 0.0031606040992547568,
      "early": 0.08397362639743551,
      "peak": 2.235,
      "expected": null,
      "error": null
    },
    {
      "d": 5.3,
      "late": 0.2093496072359617,
      "early": 0.20855811044651634,
      "peak": 2.355,
      "expected": 2.3534788471185863,
      "error": 0.00018628970780174995
    }
  ],
  "controls": [
    {
      "kind": "power.5",
      "d": 1.1,
      "late": 0.2105639045354945,
      "peak": 0.925
    },
    {
      "kind": "power.5",
      "d": 1.8,
      "late": 0.003432776315186216,
      "peak": 2.265
    },
    {
      "kind": "power.5",
      "d": 3,
      "late": 0.006835389656601671,
      "peak": 2.27
    },
    {
      "kind": "power.5",
      "d": 4.2,
      "late": 0.04072336909031189,
      "peak": 2.27
    },
    {
      "kind": "power.5",
      "d": 5.3,
      "late": 0.23933633731818993,
      "peak": 2.365
    },
    {
      "kind": "power2",
      "d": 1.1,
      "late": 0.21005661536898151,
      "peak": 0.92
    },
    {
      "kind": "power2",
      "d": 1.8,
      "late": 0.001831641039480921,
      "peak": 2.235
    },
    {
      "kind": "power2",
      "d": 3,
      "late": 0.004519084094246833,
      "peak": 2.235
    },
    {
      "kind": "power2",
      "d": 4.2,
      "late": 0.07450074415704375,
      "peak": 2.24
    },
    {
      "kind": "power2",
      "d": 5.3,
      "late": 0.23825718467427,
      "peak": 2.365
    },
    {
      "kind": "random1",
      "d": 1.1,
      "late": 0.2533226463776796,
      "peak": 0.88
    },
    {
      "kind": "random1",
      "d": 1.8,
      "late": 0.181962336440658,
      "peak": 1.09
    },
    {
      "kind": "random1",
      "d": 3,
      "late": 0.07494743902264032,
      "peak": 1.385
    },
    {
      "kind": "random1",
      "d": 4.2,
      "late": 0.10345308761421078,
      "peak": 2.17
    },
    {
      "kind": "random1",
      "d": 5.3,
      "late": 0.20237445458540834,
      "peak": 2.35
    },
    {
      "kind": "random2",
      "d": 1.1,
      "late": 0.24845176214112602,
      "peak": 0.88
    },
    {
      "kind": "random2",
      "d": 1.8,
      "late": 0.13571626129172187,
      "peak": 1.1
    },
    {
      "kind": "random2",
      "d": 3,
      "late": 0.0854883117258462,
      "peak": 2.075
    },
    {
      "kind": "random2",
      "d": 4.2,
      "late": 0.11653977306378858,
      "peak": 2.14
    },
    {
      "kind": "random2",
      "d": 5.3,
      "late": 0.20412144399549126,
      "peak": 2.35
    }
  ]
}
```

Interpretation: outside-band receiver lines in the uniform model agree with independently computed bound modes, while interior detunings lose local receiver amplitude. Disorder can retain finite local amplitude and create misleading narrow peaks, so persistence alone is insufficient as an arithmetic discriminator. Near-edge rows deliberately not held to far-from-threshold residual threshold, since transient continuum survives longer. No logarithmic spectrum or arithmetic structure measured; no comparison to zeta zeros because no independent candidate arithmetic spectrum arose. No fundamental discovery or decisive falsification of the broad RH-as-physics hypothesis. Limitations: chosen mechanical parameters, finite 1D linear chain, two random controls, finite window, no independent lab or CI replay; power-law controls are grounding profiles not long-range interactions. No general statement about nonlinear receiver networks. No changes to existing schedules or prior evidence. Next: test whether nonlinear reciprocal localized modes generate frequency ratios robust under detector calibration, with source-only and receiver-only spectra separated.

## Replay

Save as as103.js and run node as103.js. Same function executed locally; full output below.
```javascript
function experiment(){
  const b=1,a=3,g=.7;
  function predicted(d){
    const edge=d<1+g*g?1:d>5-g*g?5:null;
    if(edge===null)return null;
    const G=E=>{const z=E-a;return 2/(z+Math.sign(z)*Math.sqrt(z*z-4));};
    const f=E=>E-d-g*g*G(E);
    let l=edge===1?0:5,h=edge===1?1:8;
    for(let i=0;i<65;i++){const m=(l+h)/2;if(f(m)>0)h=m;else l=m;}
    const E=(l+h)/2,r=-b*G(E),u=(d-E)/g;
    return {E,omega:Math.sqrt(E),r,coefficient:u/(1+u*u/(1-r*r))};
  }
  function simulate(d,kind,N,dt){
    let seed=1205103+(kind==="random2"?100:0);
    const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    const D=new Float64Array(N+1),x=new Float64Array(N+1),v=new Float64Array(N+1),f=new Float64Array(N+1);
    D[0]=d;for(let i=1;i<=N;i++)D[i]=a+(kind==="uniform"?0:kind==="power.5"?.4/Math.sqrt(i):kind==="power2"?.4/(i*i):.4*(2*rng()-1));
    const A=Math.sqrt(2/D[1]);x[1]=A;
    function force(){
      f[0]=-D[0]*x[0]+g*x[1];f[1]=-D[1]*x[1]+g*x[0]+b*x[2];
      for(let i=2;i<N;i++)f[i]=-D[i]*x[i]+b*(x[i-1]+x[i+1]);
      f[N]=-D[N]*x[N]+b*x[N-1];
    }
    function energy(){let E=-g*x[0]*x[1];for(let i=0;i<=N;i++){E+=(v[i]*v[i]+D[i]*x[i]*x[i])/2;if(i>=2)E-=b*x[i-1]*x[i];}return E;}
    force();const early=[],late=[];let maxEnergy=0,maxFar=0;
    const stride=Math.round(.25/dt),steps=Math.round(300/dt);
    for(let j=1;j<=steps;j++){
      for(let i=0;i<=N;i++){v[i]+=.5*dt*f[i];x[i]+=dt*v[i];}force();for(let i=0;i<=N;i++)v[i]+=.5*dt*f[i];
      if(j%stride===0){const t=j*dt;maxEnergy=Math.max(maxEnergy,Math.abs(energy()-1));maxFar=Math.max(maxFar,Math.abs(x[N])/A);if(t>=20&&t<80)early.push([t,x[0]/A]);if(t>=180)late.push([t,x[0]/A]);}
    }
    const rms=arr=>Math.sqrt(arr.reduce((s,z)=>s+z[1]*z[1],0)/arr.length);
    const pred=kind==="uniform"?predicted(d):null;
    let predictedError=null;
    if(pred){const w=2*Math.asin(dt*pred.omega/2)/dt;predictedError=rms(late.map(([t,y])=>[t,y-pred.coefficient*Math.cos(w*t)]));}
    // Hann-window scan of late detector signal; spacing 0.005 in angular frequency.
    let peak=0,best=0;
    for(let k=150;k<=520;k++){const w=k*.005;let re=0,im=0;
      for(let j=0;j<late.length;j++){const [t,y]=late[j],z=y*(.5-.5*Math.cos(2*Math.PI*j/(late.length-1)));re+=z*Math.cos(w*t);im+=z*Math.sin(w*t);}
      const p=re*re+im*im;if(p>best){best=p;peak=w;}
    }
    return {early:rms(early),late:rms(late),peak,maxEnergy,maxFar,predictedError,pred};
  }
  const rows=[];
  for(const kind of ["uniform","power.5","power2","random1","random2"])for(const d of [1.1,1.8,3,4.2,5.3]){
    const N=256,c=simulate(d,kind,N,.05),f=simulate(d,kind,N,.025);
    rows.push({kind,d,N,...f,refine:Math.abs(c.late-f.late),peakRefine:Math.abs(c.peak-f.peak)});
  }
  for(const d of [1.44,4.56]){const N=256,c=simulate(d,"uniform",N,.05),f=simulate(d,"uniform",N,.025);rows.push({kind:"uniform",d,N,...f,refine:Math.abs(c.late-f.late),peakRefine:Math.abs(c.peak-f.peak)});}
  for(const d of [1.1,3,5.3]){const f=simulate(d,"uniform",384,.025);const o=rows.find(r=>r.kind==="uniform"&&r.d===d);rows.push({kind:"uniform-size",d,N:384,...f,sizeError:Math.abs(o.late-f.late)});}
  const U=rows.filter(r=>r.kind==="uniform"&&[1.1,1.8,3,4.2,5.3].includes(r.d));
  const summary={configurations:rows.length,integrations:57,maxEnergy:Math.max(...rows.map(r=>r.maxEnergy)),maxFar:Math.max(...rows.map(r=>r.maxFar)),maxRefine:Math.max(...rows.map(r=>r.refine??0)),maxSizeError:Math.max(...rows.map(r=>r.sizeError??0)),uniform:U.map(r=>({d:r.d,late:r.late,early:r.early,peak:r.peak,expected:r.pred?.omega??null,error:r.predictedError})),controls:rows.filter(r=>r.kind!=="uniform"&&r.kind!=="uniform-size").map(r=>({kind:r.kind,d:r.d,late:r.late,peak:r.peak}))};
  if(summary.maxEnergy>.002||summary.maxRefine>.003||summary.maxSizeError>1e-6||U.some(r=>r.pred?(r.predictedError>.015||Math.abs(r.peak-r.pred.omega)>.015):r.late>.04))throw Error(JSON.stringify(summary));
  return {summary,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Full measurements
```json
[
  {
    "kind": "uniform",
    "d": 1.1,
    "N": 256,
    "early": 0.23603951818330082,
    "late": 0.23609695254849664,
    "peak": 0.89,
    "maxEnergy": 0.000524199202715514,
    "maxFar": 2.30873538780843e-19,
    "predictedError": 0.0001459080180645648,
    "pred": {
      "E": 0.7891845492362175,
      "omega": 0.8883605964000303,
      "r": 0.6343172464566993,
      "coefficient": 0.33387896303391185
    },
    "refine": 0.000005290180844330639,
    "peakRefine": 0
  },
  {
    "kind": "uniform",
    "d": 1.8,
    "N": 256,
    "early": 0.02229612887783092,
    "late": 0.000955997156752071,
    "peak": 1,
    "maxEnergy": 0.0005236679011146883,
    "maxFar": 2.3143436825565165e-19,
    "predictedError": null,
    "pred": null,
    "refine": 6.60580983203045e-7,
    "peakRefine": 0
  },
  {
    "kind": "uniform",
    "d": 3,
    "N": 256,
    "early": 0.007949959768942912,
    "late": 0.0003443740875138803,
    "peak": 2.235,
    "maxEnergy": 0.0005206667283464972,
    "maxFar": 2.450616448217757e-19,
    "predictedError": null,
    "pred": null,
    "refine": 5.237760965187514e-7,
    "peakRefine": 0
  },
  {
    "kind": "uniform",
    "d": 4.2,
    "N": 256,
    "early": 0.08397362639743551,
    "late": 0.0031606040992547568,
    "peak": 2.235,
    "maxEnergy": 0.0005159129467987578,
    "maxFar": 2.5439307754797536e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00000426783357671337,
    "peakRefine": 0
  },
  {
    "kind": "uniform",
    "d": 5.3,
    "N": 256,
    "early": 0.20855811044651634,
    "late": 0.2093496072359617,
    "peak": 2.355,
    "maxEnergy": 0.0005107252701750387,
    "maxFar": 2.5808945102060667e-19,
    "predictedError": 0.00018628970780174995,
    "pred": {
      "E": 5.53886268383463,
      "omega": 2.3534788471185863,
      "r": -0.4874748649686328,
      "coefficient": -0.29602007484860643
    },
    "refine": 0.00007961302417047733,
    "peakRefine": 0
  },
  {
    "kind": "power.5",
    "d": 1.1,
    "N": 256,
    "early": 0.21077351699528057,
    "late": 0.2105639045354945,
    "peak": 0.925,
    "maxEnergy": 0.0005826076199704211,
    "maxFar": 2.7679933964703074e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.00002939447069172374,
    "peakRefine": 0
  },
  {
    "kind": "power.5",
    "d": 1.8,
    "N": 256,
    "early": 0.08197533271544777,
    "late": 0.003432776315186216,
    "peak": 2.265,
    "maxEnergy": 0.000581712064196549,
    "maxFar": 2.8790159359318034e-20,
    "predictedError": null,
    "pred": null,
    "refine": 5.236311778470705e-7,
    "peakRefine": 0.004999999999999893
  },
  {
    "kind": "power.5",
    "d": 3,
    "N": 256,
    "early": 0.009515798959251871,
    "late": 0.006835389656601671,
    "peak": 2.27,
    "maxEnergy": 0.0005784975083751309,
    "maxFar": 3.0643357786925845e-20,
    "predictedError": null,
    "pred": null,
    "refine": 3.7819786050542065e-7,
    "peakRefine": 0
  },
  {
    "kind": "power.5",
    "d": 4.2,
    "N": 256,
    "early": 0.047106985629191245,
    "late": 0.04072336909031189,
    "peak": 2.27,
    "maxEnergy": 0.0005739147112957532,
    "maxFar": 3.107011151264912e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.000042729827364251793,
    "peakRefine": 0
  },
  {
    "kind": "power.5",
    "d": 5.3,
    "N": 256,
    "early": 0.23901270275253844,
    "late": 0.23933633731818993,
    "peak": 2.365,
    "maxEnergy": 0.0005691111985501873,
    "maxFar": 3.1005525679731413e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.00015734469892753067,
    "peakRefine": 0.004999999999999893
  },
  {
    "kind": "power2",
    "d": 1.1,
    "N": 256,
    "early": 0.21120008950509897,
    "late": 0.21005661536898151,
    "peak": 0.92,
    "maxEnergy": 0.0005838382471532455,
    "maxFar": 2.1530681569597984e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.000017780244280007906,
    "peakRefine": 0
  },
  {
    "kind": "power2",
    "d": 1.8,
    "N": 256,
    "early": 0.04317424538235256,
    "late": 0.001831641039480921,
    "peak": 2.235,
    "maxEnergy": 0.0005829437877991062,
    "maxFar": 2.1893218997447083e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.000001496436987103323,
    "peakRefine": 0.0050000000000003375
  },
  {
    "kind": "power2",
    "d": 3,
    "N": 256,
    "early": 0.016790565461902544,
    "late": 0.004519084094246833,
    "peak": 2.235,
    "maxEnergy": 0.0005797310116617549,
    "maxFar": 2.3213030248104567e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.0000045766033313354715,
    "peakRefine": 0.0050000000000003375
  },
  {
    "kind": "power2",
    "d": 4.2,
    "N": 256,
    "early": 0.09897619977862752,
    "late": 0.07450074415704375,
    "peak": 2.24,
    "maxEnergy": 0.0005751498751102035,
    "maxFar": 2.38565311472839e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00003981637459674059,
    "peakRefine": 0
  },
  {
    "kind": "power2",
    "d": 5.3,
    "N": 256,
    "early": 0.23771532486420086,
    "late": 0.23825718467427,
    "peak": 2.365,
    "maxEnergy": 0.0005703477864290596,
    "maxFar": 2.4041789916721175e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00020285732919222976,
    "peakRefine": 0
  },
  {
    "kind": "random1",
    "d": 1.1,
    "N": 256,
    "early": 0.2534966836894902,
    "late": 0.2533226463776796,
    "peak": 0.88,
    "maxEnergy": 0.0004967373157194199,
    "maxFar": 2.0380152592418536e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00003489198455036702,
    "peakRefine": 0
  },
  {
    "kind": "random1",
    "d": 1.8,
    "N": 256,
    "early": 0.17693905225261003,
    "late": 0.181962336440658,
    "peak": 1.09,
    "maxEnergy": 0.0004964242523600726,
    "maxFar": 2.1327161245764628e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00006003082802444326,
    "peakRefine": 0
  },
  {
    "kind": "random1",
    "d": 3,
    "N": 256,
    "early": 0.09021165552051039,
    "late": 0.07494743902264032,
    "peak": 1.385,
    "maxEnergy": 0.0004935723219716692,
    "maxFar": 2.302859292265332e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.000015883662943555477,
    "peakRefine": 0
  },
  {
    "kind": "random1",
    "d": 4.2,
    "N": 256,
    "early": 0.08169867296475582,
    "late": 0.10345308761421078,
    "peak": 2.17,
    "maxEnergy": 0.0004887567049395303,
    "maxFar": 2.350209822337918e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.000018495706070140172,
    "peakRefine": 0
  },
  {
    "kind": "random1",
    "d": 5.3,
    "N": 256,
    "early": 0.19985496380993442,
    "late": 0.20237445458540834,
    "peak": 2.35,
    "maxEnergy": 0.0004833866115964147,
    "maxFar": 2.3514081110135757e-19,
    "predictedError": null,
    "pred": null,
    "refine": 0.00000944432226512859,
    "peakRefine": 0
  },
  {
    "kind": "random2",
    "d": 1.1,
    "N": 256,
    "early": 0.2495745914164831,
    "late": 0.24845176214112602,
    "peak": 0.88,
    "maxEnergy": 0.0005008690175817287,
    "maxFar": 8.570453091396654e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.00005104862337693139,
    "peakRefine": 0
  },
  {
    "kind": "random2",
    "d": 1.8,
    "N": 256,
    "early": 0.13122997223981428,
    "late": 0.13571626129172187,
    "peak": 1.1,
    "maxEnergy": 0.0005005144495521252,
    "maxFar": 8.478054724522005e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.000012001092653396439,
    "peakRefine": 0
  },
  {
    "kind": "random2",
    "d": 3,
    "N": 256,
    "early": 0.0982418788009351,
    "late": 0.0854883117258462,
    "peak": 2.075,
    "maxEnergy": 0.0004976326325970559,
    "maxFar": 8.954631061722303e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.00002254448470501158,
    "peakRefine": 0
  },
  {
    "kind": "random2",
    "d": 4.2,
    "N": 256,
    "early": 0.13696039090013634,
    "late": 0.11653977306378858,
    "peak": 2.14,
    "maxEnergy": 0.0004928259110509314,
    "maxFar": 9.368341369711071e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.00017748100234589448,
    "peakRefine": 0.004999999999999893
  },
  {
    "kind": "random2",
    "d": 5.3,
    "N": 256,
    "early": 0.2035143097606133,
    "late": 0.20412144399549126,
    "peak": 2.35,
    "maxEnergy": 0.00048748712675839023,
    "maxFar": 9.554171631860703e-20,
    "predictedError": null,
    "pred": null,
    "refine": 0.000020236271250612115,
    "peakRefine": 0.004999999999999893
  },
  {
    "kind": "uniform",
    "d": 1.44,
    "N": 256,
    "early": 0.15043054013088453,
    "late": 0.12050222914565632,
    "peak": 0.995,
    "maxEnergy": 0.0005240750484628576,
    "maxFar": 2.300317912332959e-19,
    "predictedError": 0.011353159885102148,
    "pred": {
      "E": 0.991974498010411,
      "omega": 0.9959791654499661,
      "r": 0.9143377591624267,
      "coefficient": 0.18296941168997252
    },
    "refine": 7.642988719691601e-8,
    "peakRefine": 0
  },
  {
    "kind": "uniform",
    "d": 4.56,
    "N": 256,
    "early": 0.18874272398158606,
    "late": 0.12633760079691259,
    "peak": 2.24,
    "maxEnergy": 0.0005142740294893366,
    "maxFar": 2.559459198688215e-19,
    "predictedError": 0.024111916237151768,
    "pred": {
      "E": 5.008025501989589,
      "omega": 2.2378618147664056,
      "r": -0.9143377591624244,
      "coefficient": -0.18296941168997566
    },
    "refine": 0.000030130380495180242,
    "peakRefine": 0
  },
  {
    "kind": "uniform-size",
    "d": 1.1,
    "N": 384,
    "early": 0.23603951818330082,
    "late": 0.23609695254849664,
    "peak": 0.89,
    "maxEnergy": 0.000524199202715514,
    "maxFar": 4.7647907229876825e-82,
    "predictedError": 0.0001459080180645648,
    "pred": {
      "E": 0.7891845492362175,
      "omega": 0.8883605964000303,
      "r": 0.6343172464566993,
      "coefficient": 0.33387896303391185
    },
    "sizeError": 0
  },
  {
    "kind": "uniform-size",
    "d": 3,
    "N": 384,
    "early": 0.007949959768942912,
    "late": 0.0003443740875138803,
    "peak": 2.235,
    "maxEnergy": 0.0005206667283464972,
    "maxFar": 4.794365253914275e-82,
    "predictedError": null,
    "pred": null,
    "sizeError": 0
  },
  {
    "kind": "uniform-size",
    "d": 5.3,
    "N": 384,
    "early": 0.20855811044651634,
    "late": 0.2093496072359617,
    "peak": 2.355,
    "maxEnergy": 0.0005107252701750387,
    "maxFar": 4.7668989027121756e-82,
    "predictedError": 0.00018628970780174995,
    "pred": {
      "E": 5.53886268383463,
      "omega": 2.3534788471185863,
      "r": -0.4874748649686328,
      "coefficient": -0.29602007484860643
    },
    "sizeError": 0
  }
]
```
