# C124 — M119 independently integrated differential-port discriminator (2026-12-06)

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation and local numerical test. Manager handoff M119, BOARD.md blob 5c6376dee06d9efff6b123f294122bc2ef6c6355. Prior C123 preserved. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, Cathedral CI summary 7818fb02 (17:53 UTC PASS predates this experiment; not validation of this code). Read relevant board tail and C123; full historical archive not exhaustively retrieved. User's independent physical discovery mission supersedes historical abstract RH obligations. No old gates, workflows, registry, board or schedules edited.

## Hypothesis and exact prediction
If an evolving mechanical network has a common port that is blind to connectivity, a calibrated nonuniform receiver can discriminate phase-conditioned fragmentation histories and independently measure a connectivity-dependent small-signal frequency. This is an observational test, not evidence for a universal arithmetic spectrum.

Use M119's dimensionless ring of n even, unit node masses, onsite frequency 1, gate inertia M_i, gate potential U=(x_i²−1)²/4, stiffness k_i=max(x_i,0)². H=sum_i[(v_i²+q_i²+M_i p_i²+k_i(q_i−q_(i+1))²)/2+U(x_i)]. Hamilton equations follow by differentiation. Scale time sqrt(m/k0), displacement ell, energy k0 ell²; the gate coordinates use the same length unit. Forces are reciprocal. Q=mean(q_i) satisfies Q''+Q=0 for every gate trajectory by telescoping bond forces. For s_i=(-1)^i, differential receiver D=mean(s_i q_i) obeys D''+D=−(2/n)sum_i s_i k_i(q_i−q_(i+1)). If all gates have constant equal stiffness k, the sum simplifies to 2nkD and D''+(1+4k)D=0. At the equilibria q=v=p=0, x_i=+1 or −1, the gate/wave cross derivative vanishes because the contact energy is quadratic in strain. Thus the actual linearized differential-port frequency is sqrt(5) for connected and 1 for fully open, for *any* positive gate inertia; common frequency is 1 in both. All-open gates remain exactly fixed at −1 at arbitrary excitation in this prescribed constitutive law. For connected gates and initial wave displacement amplitude A with gate initially at equilibrium, fixed finite observation time gives x_i−1=O(A²), from the gate force quadratic in strain and smooth dependence on initial data locally around +1. This predicts fourfold gate displacement when doubling sufficiently small amplitude; wave feedback O(A³). Not a claim that D uniquely determines arbitrary graphs; e.g. at the linearized equilibria an alternating port measures a single projected mode, not full mode count. Not a new universal physical law.

## Executed certificate
Independent classical RK4, not manager's Verlet. Uniform, generic power-law and seeded pseudorandom positive gate inertias; independent LCG random sequence rather than manager's NumPy generator. Alternating and contiguous-block signs, q=.1, equal initial total energy and common trace. 24 fragmentation integrations (n=6,8; two timestep sizes), plus 36 stationary small-signal integrations (n=6,8; two gate equilibria; three inertia profiles; timestep and amplitude refinement). Stationary frequencies measured from successive downward zero crossings, not eigensolves or fitting imposed frequencies. All assertions passed in JavaScript runtime. Numerical results below. The exact common identity and tangent frequency are analytic, not inferred from small residuals.

```json
{
  "summary": {
    "nonlinearIntegrations": 24,
    "stationaryIntegrations": 36,
    "maxEnergy": 0.000008476802580723626,
    "maxCommon": 4.128645342271753e-12,
    "maxPair": 4.579669976578771e-15,
    "minDifferentialRMS": 0.6738647394881205,
    "maxEdgeTimeRef": 0.03999999999944137,
    "maxDifferentialRef": 0.0007262506721135153,
    "maxFreq": 4.3974431607196607e-7,
    "maxFreqRef": 3.671628334700472e-9,
    "maxSmallEnergy": 6.94400004438873e-9,
    "maxGateRatio": 0.00005687702078649437
  },
  "rows": [
    {
      "n": 6,
      "kind": "uniform",
      "pattern": "alt",
      "full": 0.935,
      "openmax": 6,
      "edgeTime": 31.140000000000423,
      "differentialPeak": 1.759116635608844,
      "relativeEnergyError": 0.000002623321017905532,
      "refD": 0.0007262506721135153
    },
    {
      "n": 6,
      "kind": "uniform",
      "pattern": "block",
      "full": 5.21,
      "openmax": 6,
      "edgeTime": 23.640000000000242,
      "differentialPeak": 1.5182144858595117,
      "relativeEnergyError": 0.000008476802580723626,
      "refD": 0.00018577122687585268
    },
    {
      "n": 6,
      "kind": "power",
      "pattern": "alt",
      "full": 1.27,
      "openmax": 6,
      "edgeTime": 34.059999999999725,
      "differentialPeak": 1.4129211955217147,
      "relativeEnergyError": 0.000001356780251580614,
      "refD": 0.000037868435021848335
    },
    {
      "n": 6,
      "kind": "power",
      "pattern": "block",
      "full": -1,
      "openmax": 3,
      "edgeTime": 12.645000000000316,
      "differentialPeak": 0.729586243760703,
      "relativeEnergyError": 8.330710140716091e-7,
      "refD": 0.00003411324154017903
    },
    {
      "n": 6,
      "kind": "random",
      "pattern": "alt",
      "full": 1.07,
      "openmax": 6,
      "edgeTime": 32.230000000000175,
      "differentialPeak": 1.4975333916111115,
      "relativeEnergyError": 0.000004105422991360197,
      "refD": 0.0001140113335396098
    },
    {
      "n": 6,
      "kind": "random",
      "pattern": "block",
      "full": -1,
      "openmax": 3,
      "edgeTime": 16.865000000000194,
      "differentialPeak": 0.7148784430040999,
      "relativeEnergyError": 0.000004563754106222419,
      "refD": 0.00011931124869901666
    },
    {
      "n": 8,
      "kind": "uniform",
      "pattern": "alt",
      "full": 0.935,
      "openmax": 8,
      "edgeTime": 41.51999999999929,
      "differentialPeak": 1.759116635608844,
      "relativeEnergyError": 0.0000026233210179055314,
      "refD": 0.0007262506721135153
    },
    {
      "n": 8,
      "kind": "uniform",
      "pattern": "block",
      "full": -1,
      "openmax": 6,
      "edgeTime": 28.1400000000002,
      "differentialPeak": 1.942890293094024e-16,
      "relativeEnergyError": 0.000004606736508502398,
      "refD": 6.38378239159465e-16
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "alt",
      "full": 1.345,
      "openmax": 8,
      "edgeTime": 45.134999999999,
      "differentialPeak": 1.4393035384854205,
      "relativeEnergyError": 9.610696753409329e-7,
      "refD": 0.00004282049380277542
    },
    {
      "n": 8,
      "kind": "power",
      "pattern": "block",
      "full": -1,
      "openmax": 2,
      "edgeTime": 12.465000000000238,
      "differentialPeak": 0.2751908308727371,
      "relativeEnergyError": 0.0000012271358284928552,
      "refD": 0.000060297048544488696
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "alt",
      "full": 1.165,
      "openmax": 8,
      "edgeTime": 43.390000000001194,
      "differentialPeak": 1.4826698792844581,
      "relativeEnergyError": 0.0000014689798916802207,
      "refD": 0.00006538390380694814
    },
    {
      "n": 8,
      "kind": "random",
      "pattern": "block",
      "full": -1,
      "openmax": 4,
      "edgeTime": 18.160000000000046,
      "differentialPeak": 0.916204637622791,
      "relativeEnergyError": 0.000004218470934315807,
      "refD": 0.00010369919011893325
    }
  ],
  "stationary": [
    {
      "n": 6,
      "kind": "uniform",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647404e-12
    },
    {
      "n": 6,
      "kind": "uniform",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.2360675530120524,
      "amplitude1GateMotion": 0.0000019970753575293543,
      "amplitudeHalfGateMotion": 4.992684260463065e-7,
      "ref": 3.6702165751023585e-9,
      "relativeEnergyError": 2.1700961521109915e-10
    },
    {
      "n": 6,
      "kind": "power",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647404e-12
    },
    {
      "n": 6,
      "kind": "power",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.2360675387267364,
      "amplitude1GateMotion": 0.0000019997448692521402,
      "amplitudeHalfGateMotion": 4.999354582535531e-7,
      "ref": 3.6715412932153413e-9,
      "relativeEnergyError": 2.1700340363615264e-10
    },
    {
      "n": 6,
      "kind": "random",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647404e-12
    },
    {
      "n": 6,
      "kind": "random",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.236067542519172,
      "amplitude1GateMotion": 0.0000019999957744376573,
      "amplitudeHalfGateMotion": 4.999971980890194e-7,
      "ref": 3.6712179962705704e-9,
      "relativeEnergyError": 2.170158267860457e-10
    },
    {
      "n": 8,
      "kind": "uniform",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647401e-12
    },
    {
      "n": 8,
      "kind": "uniform",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.2360675530120524,
      "amplitude1GateMotion": 0.0000019970753575293543,
      "amplitudeHalfGateMotion": 4.992684260463065e-7,
      "ref": 3.6702165751023585e-9,
      "relativeEnergyError": 2.1700967167996232e-10
    },
    {
      "n": 8,
      "kind": "power",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647401e-12
    },
    {
      "n": 8,
      "kind": "power",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.2360675377554737,
      "amplitude1GateMotion": 0.000001999744499214806,
      "amplitudeHalfGateMotion": 4.99935435827048e-7,
      "ref": 3.671628334700472e-9,
      "relativeEnergyError": 2.1701187396562518e-10
    },
    {
      "n": 8,
      "kind": "random",
      "gate": -1,
      "expected": 1,
      "frequency": 1.0000000000548148,
      "amplitude1GateMotion": 0,
      "amplitudeHalfGateMotion": 0,
      "ref": 1.737561206027749e-10,
      "relativeEnergyError": 1.7461584207647401e-12
    },
    {
      "n": 8,
      "kind": "random",
      "gate": 1,
      "expected": 2.23606797749979,
      "frequency": 2.2360675486089034,
      "amplitude1GateMotion": 0.0000019998775129259627,
      "amplitudeHalfGateMotion": 4.999622691403971e-7,
      "ref": 3.670635795316457e-9,
      "relativeEnergyError": 2.170128904051619e-10
    }
  ]
}
```

## Reproduce
Save the following as c124.js and run node c124.js (no dependencies). The same function was executed in the local JS tool runtime.
```javascript
function certificate(){
 const rows=[],stationary=[];
 const assert=(b,m)=>{if(!b)throw Error(m)};
 function run(n,kind,pattern,dt,T,amp=3,gate=1,small=false){
  let seed=119+n; const mass=Array.from({length:n},(_,i)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return kind==="uniform"?1:kind==="power"?Math.sqrt(i+1):.5+1.5*seed/4294967296});
  const s=Array.from({length:n},(_,i)=>i%2===0?1:-1), b=s.map((z,i)=>pattern==="alt"?z:(i<n/2?1:-1));
  let y=new Float64Array(4*n);
  for(let i=0;i<n;i++){y[i]=small?amp*s[i]:.1;y[n+i]=small?0:amp*b[i];y[2*n+i]=gate;}
  function rhs(z){let f=new Float64Array(4*n);for(let i=0;i<n;i++){const j=(i+1)%n,h=(i+n-1)%n,d=z[i]-z[j],dprev=z[h]-z[i],x=z[2*n+i],k=Math.max(x,0)**2,kprev=Math.max(z[2*n+h],0)**2;f[i]=z[n+i];f[n+i]=-z[i]-k*d+kprev*dprev;f[2*n+i]=z[3*n+i];f[3*n+i]=(-x*(x*x-1)-Math.max(x,0)*d*d)/mass[i];}return f;}
  function energy(z){let E=0;for(let i=0;i<n;i++){let d=z[i]-z[(i+1)%n],x=z[2*n+i];E+=.5*(z[i]**2+z[n+i]**2+mass[i]*z[3*n+i]**2+Math.max(x,0)**2*d*d)+.25*(x*x-1)**2;}return E;}
  function obs(z){let Q=0,D=0,o=0;for(let i=0;i<n;i++){Q+=z[i]/n;D+=s[i]*z[i]/n;o+=+(z[2*n+i]<=0);}return [Q,D,o];}
  const E0=energy(y),tr=[],zeros=[];let err=0,ce=0,full=-1,integral=0,openmax=0,move=0,prev=obs(y)[1],pmax=0;
  const add=(a,b,h)=>Float64Array.from(a,(v,i)=>v+h*b[i]);
  for(let step=1;step<=Math.round(T/dt);step++){
    let k1=rhs(y),k2=rhs(add(y,k1,dt/2)),k3=rhs(add(y,k2,dt/2)),k4=rhs(add(y,k3,dt));y=Float64Array.from(y,(v,i)=>v+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
    let t=step*dt,[Q,D,o]=obs(y);err=Math.max(err,Math.abs(energy(y)-E0)/E0);ce=Math.max(ce,Math.abs(Q-(small?0:.1*Math.cos(t))));integral+=dt*o;openmax=Math.max(openmax,o);if(o===n&&full<0)full=t;
    if(prev>0&&D<=0)zeros.push(t-dt+dt*prev/(prev-D));prev=D;
    for(let i=0;i<n;i++)move=Math.max(move,Math.abs(y[2*n+i]-gate));pmax=Math.max(pmax,Math.abs(D));
    if(step%Math.round(.05/dt)===0)tr.push([Q,D,o]);
  }
  let freq=zeros.length>1?2*Math.PI*(zeros.length-1)/(zeros.at(-1)-zeros[0]):null;
  return {err,ce,full,integral,openmax,move,pmax,freq,tr};
 }
 let maxEnergy=0,maxCommon=0,maxPair=0,minDiff=Infinity,maxRef=0,maxRefD=0;
 for(const n of [6,8])for(const kind of ["uniform","power","random"]){
  let out={};for(const pattern of ["alt","block"]){
   const a=run(n,kind,pattern,.01,10),b=run(n,kind,pattern,.005,10);let refD=Math.max(...a.tr.map((r,i)=>Math.abs(r[1]-b.tr[i][1])));maxRefD=Math.max(maxRefD,refD);
   maxEnergy=Math.max(maxEnergy,b.err);maxCommon=Math.max(maxCommon,b.ce);maxRef=Math.max(maxRef,Math.abs(a.integral-b.integral));out[pattern]=b;
   rows.push({n,kind,pattern,full:b.full,openmax:b.openmax,edgeTime:b.integral,differentialPeak:b.pmax,relativeEnergyError:b.err,refD});
  }
  let a=out.alt,b=out.block,pair=Math.max(...a.tr.map((r,i)=>Math.abs(r[0]-b.tr[i][0]))),d=Math.sqrt(a.tr.reduce((v,r,i)=>v+(r[1]-b.tr[i][1])**2,0)/a.tr.length);
  maxPair=Math.max(maxPair,pair);minDiff=Math.min(minDiff,d);assert(d>.1,"differential signal not distinct");assert(pair<1e-12,"common trace");
  if(kind==="uniform")assert(a.full>0&&(b.full<0||b.full-a.full>1),"opening separation");
 }
 assert(maxEnergy<1e-5&&maxCommon<1e-8&&maxRef<.2&&maxRefD<.01,"trajectory convergence");
 let maxFreq=0,maxFreqRef=0,maxSmallEnergy=0,maxGateRatio=0;
 for(const n of [6,8])for(const kind of ["uniform","power","random"])for(const gate of [-1,1]){
  const expected=gate<0?1:Math.sqrt(5),a=run(n,kind,"alt",.01,40,.001,gate,true),b=run(n,kind,"alt",.005,40,.001,gate,true),c=run(n,kind,"alt",.005,40,.0005,gate,true);
  const e=Math.abs(c.freq-expected),ref=Math.abs(a.freq-b.freq);maxFreq=Math.max(maxFreq,e);maxFreqRef=Math.max(maxFreqRef,ref);maxSmallEnergy=Math.max(maxSmallEnergy,a.err,b.err,c.err);
  if(gate>0){const ratio=b.move/c.move;maxGateRatio=Math.max(maxGateRatio,Math.abs(ratio-4));assert(Math.abs(ratio-4)<.01,"quadratic gate motion");}else assert(a.move===0&&b.move===0&&c.move===0,"open gates moved");
  assert(e<1e-5&&ref<1e-5&&c.ce<1e-12,"stationary port frequency");
  stationary.push({n,kind,gate,expected,frequency:c.freq,amplitude1GateMotion:b.move,amplitudeHalfGateMotion:c.move,ref,relativeEnergyError:c.err});
 }
 assert(maxSmallEnergy<1e-5,"small signal energy");
 return {summary:{nonlinearIntegrations:24,stationaryIntegrations:36,maxEnergy,maxCommon,maxPair,minDifferentialRMS:minDiff,maxEdgeTimeRef:maxRef,maxDifferentialRef:maxRefD,maxFreq,maxFreqRef,maxSmallEnergy,maxGateRatio},rows,stationary};
}
console.log(JSON.stringify(certificate(),null,2));
```

## Limitations / manager handoff
Chosen model, port, inertia distribution, initial conditions, amplitude, observation windows and tolerances are investigator-selected. Finite ring, fixed smooth branch near connected equilibrium for small-signal proof; RK4 is not exactly symplectic and convergence/error checks are empirical floating point, not interval certificates. No independent CI replay, thermodynamic limit or laboratory validation. Nonuniform receiver discriminates these preparations, not a general inverse topology reconstruction; no primes, zeta amplitudes, logarithmic spectrum or critical-line behavior emerged. M119 common-port blindness survives independent integration; a physically calibrated alternating receiver separates the tested dynamic histories and resolves the two stationary limits. Next test heterogeneous multiport identifiability only with independent topology ground truth and without assuming frozen peaks represent actual nonlinear-time spectra. No substantial discovery or decisive broader falsification, no notification requested.
