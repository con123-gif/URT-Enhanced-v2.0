# AS97 — reciprocal two-port transformer, small-signal obstruction — 2026-12-05

Manager handoff; arithmetic spectrum lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model only). Prior AS96 0ea0fd56d8a2fe69d53c75658504183a297559b5 constrained both ports to common velocity. This test removes that constraint. Hypothesis: independently moving passive ports with autonomous geometry select impedance matching without tuning or arithmetic input.

Two ideal semi-infinite lossless strings with Z_L=1 and Z_R=Z drive independently moving point masses M1,M2. Units: reference mass, length and time; normalized impedances in mass/time, k in mass/time²; q dimensionless with implicit unit inertia in energy normalization. Internal potential U=k(y-A(q)x)^2/2+K|q|^r/r, A=a exp(lambda tanh q). Initially all coordinates and velocities zero. Internal coordinate kinetic energy p²/2; no prescribed A(t). With u=x',v=y',p=q', d=y-Ax, equations M1 u'=2f-u+k A d; M2 v'=-Zv-k d; p'=k d A' x-K sign(q)|q|^(r-1). Internal energy H=(M1 u²+M2 v²+p²+k d²)/2+K|q|^r/r; exact H'=2fu-u²-Zv²=f²-(u-f)²-Zv². Incident, reflected and transmitted energies from these fluxes. For finite stiffness, linear fixed-ratio scattering depends on frequency and masses. For ideal quasistatic transformer v=A u, force balance implies u=2f/(1+ZA²), T=4ZA²/(1+ZA²)², hence T=1 only at A=Z^(-1/2); this is a benchmark, not exact finite-mass pulse transmission. The fixed matched-geometry control sets that ratio by hand, not as an emergent prediction.

Exact local small-signal result: on every fixed finite observation interval, scale incident f=epsilon f0. Smooth ODE for r=2,4 and positive masses: x,y,u,v=O(epsilon), q,p=O(epsilon²), since the q forcing is quadratic, initially q=p=0. At epsilon=0 the resting equilibrium has linearization block diagonal between the ports and q. Under epsilon->-epsilon the port coordinates reverse sign while q is unchanged; Taylor expansion yields port velocities epsilon times the fixed-a linear response plus O(epsilon³). Hence normalized transmitted waveform correction is O(epsilon²), as is maximum geometry change. No generic infinitesimal self-matching: if the initial fixed ratio is mismatched and fixed linear scattering reflects nonzero energy, that reflection persists in the weak-signal limit (fixed observation interval). This theorem does not exclude long-time accumulation, initially energized geometry, degenerate mechanisms with singular response, or other autonomous designs. It is a known perturbative type of obstruction, not a novelty claim.

Experiment: same pulse shape and incident energy per matched set; 2 impedances, 2 carrier frequencies, 4 energies spanning 1000x; quartic geometry potential control, 12 seeded randomized cases, fixed-ratio and manually matched-ratio controls. RK4 .01/.005; exact flux balance and paired adaptive refinement checked. Wave difference is sqrt(Z integral (v_adaptive-v_fixed)^2 / E), computed by endpoint quadrature. Compare small-signal E-ratios (epsilon² proportional to E), with 12% a priori numerical assertion. No prime or zeta amplitudes used; no arithmetic spectrum is tested here because matching itself is the physical hypothesis. No general proof of RH or physical law.

Preflight: AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary and leading shared BOARD reviewed; AS96 exact source commit fetched. Dedicated user physics directive supersedes Cathedral queue. Append-only manager note, no edits to BOARD or protected files, no Cathedral gate or registry change. Auxiliary archive and later board sections not fully reviewed. No independent CI or laboratory validation. Limitations: investigator-chosen positive potential and ratio function, ideal nondispersive leads, zero initial internal energy, finite pulse and observation window, chosen nondimensional parameters, only adaptive case time refinement. Normalized waveform scaling is finite-time, not a uniform asymptotic scattering statement. Strong-signal results do not establish universal matching or physical arithmetic. Next: compare equilibrium-free or slowly adapting geometric transformers under repeated pulses with energy and memory accounted for, or move to genuinely discrete geometric propagation if no independently motivated adaptive mechanism remains.

## Executed summary (JS sandbox)
```json
{
  "cases": 32,
  "runs": 128,
  "maxErr": 3.9458847964954165e-8,
  "maxRef": 8.27550611370853e-9,
  "ratios": [
    {
      "Z": 0.25,
      "w": 0.4,
      "qRatio": 9.798152349777698,
      "waveRatio": 9.170085378162433
    },
    {
      "Z": 0.25,
      "w": 1.5,
      "qRatio": 10.000328450005478,
      "waveRatio": 9.927267115529448
    },
    {
      "Z": 4,
      "w": 0.4,
      "qRatio": 9.96071016383212,
      "waveRatio": 9.794036970733393
    },
    {
      "Z": 4,
      "w": 1.5,
      "qRatio": 10.007430561829302,
      "waveRatio": 10.005799575145756
    }
  ],
  "randomImproved": 4,
  "randomCount": 12,
  "maxAdaptive": 0.7180911048099924,
  "maxMatched": 0.9646205277047677,
  "lowFrequency": [
    {
      "c": {
        "Z": 0.25,
        "w": 0.4,
        "E": 6,
        "a": 1,
        "k": 12,
        "K": 1,
        "r": 2,
        "lam": 1,
        "kind": "scaling"
      },
      "adaptive": 0.4196595320193202,
      "fixed": 0.46257667644955336,
      "matched": 0.5301224251090131,
      "maxQ": 2.0087905078493584,
      "maxChange": 1.6238518298055347,
      "outputDifference": 0.5677204205845954,
      "ref": 8.27550611370853e-9,
      "closure": 8.745612487999138e-10,
      "stored": 3.53653841164323e-7
    },
    {
      "c": {
        "Z": 4,
        "w": 0.4,
        "E": 6,
        "a": 1,
        "k": 12,
        "K": 1,
        "r": 2,
        "lam": 1,
        "kind": "scaling"
      },
      "adaptive": 0.5160833052400218,
      "fixed": 0.6343687422827441,
      "matched": 0.9646205277047677,
      "maxQ": 1.8475299001986947,
      "maxChange": 1.5896242199420705,
      "outputDifference": 0.4597528638288794,
      "ref": 7.621925313117117e-11,
      "closure": 1.6190101111609087e-10,
      "stored": 1.4307713754207722e-24
    }
  ]
}
```
## Reproduce (Node.js)
```js
function experiment(){
 const rng=(()=>{let s=97511;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296}})();
 function run(c,dt){
  const {Z,w,E,a,lam,r,k,K,M1=1,M2=1,phase=0}=c, dur=24,T=100;
  const raw=t=>t>0&&t<dur?Math.sin(Math.PI*t/dur)**2*Math.cos(w*t+phase):0;
  let norm=0;for(let j=0;j<24000;j++)norm+=raw((j+.5)*dur/24000)**2*dur/24000;
  const amp=Math.sqrt(E/norm), f=t=>amp*raw(t);
  const geom=q=>a*Math.exp(lam*Math.tanh(q));
  function H(s){let [x,u,y,v,q,p]=s;return .5*(M1*u*u+M2*v*v+p*p+k*(y-geom(q)*x)**2)+K*Math.abs(q)**r/r}
  function F(t,s){let [x,u,y,v,q,p]=s,A=geom(q),d=y-A*x,Ap=A*lam*(1-Math.tanh(q)**2),g=f(t);return [u,(2*g-u+k*A*d)/M1,v,(-Z*v-k*d)/M2,p,k*d*Ap*x-K*Math.sign(q)*Math.abs(q)**(r-1),g*g,(u-g)**2,Z*v*v]}
  let s=Array(9).fill(0),err=0,maxQ=0,maxChange=0,trace=[];
  const add=(x,y,h)=>x.map((v,i)=>v+h*y[i]);
  for(let i=0;i<Math.round(T/dt);i++){let t=i*dt,A=F(t,s),B=F(t+dt/2,add(s,A,dt/2)),C=F(t+dt/2,add(s,B,dt/2)),D=F(t+dt,add(s,C,dt));s=s.map((v,j)=>v+dt*(A[j]+2*B[j]+2*C[j]+D[j])/6);err=Math.max(err,Math.abs(s[6]-s[7]-s[8]-H(s))/E);maxQ=Math.max(maxQ,Math.abs(s[4]));maxChange=Math.max(maxChange,Math.abs(geom(s[4])/a-1));trace.push(s[3])}
  const Tr=s[8]/s[6],R=s[7]/s[6],stored=H(s)/s[6];
  if(!(err<1e-5&&Math.abs(s[6]/E-1)<1e-6&&Tr>=0&&Tr<=1+1e-6))throw Error(JSON.stringify({c,dt,err,Tr}));
  return {Tr,R,stored,err,maxQ,maxChange,trace};
 }
 const cases=[];
 for(const Z of [.25,4])for(const w of [.4,1.5])for(const E of [.006,.06,.6,6])cases.push({Z,w,E,a:1,k:12,K:1,r:2,lam:1,kind:"scaling"});
 for(const Z of [.25,4])for(const w of [.4,1.5])cases.push({Z,w,E:6,a:1,k:12,K:1,r:4,lam:1,kind:"quartic"});
 for(let i=0;i<12;i++)cases.push({Z:Math.exp(3*(rng()-.5)),w:.4+1.5*rng(),E:6,a:.6+.8*rng(),k:6+10*rng(),K:.5+1.5*rng(),r:i%2?2:4,lam:.4+.8*rng(),phase:6.283185307*rng(),M1:.6+.8*rng(),M2:.6+.8*rng(),kind:"random"});
 let maxErr=0,maxRef=0,rows=[];
 for(const c of cases){
  let fine=run(c,.005),coarse=run(c,.01),fixed=run({...c,lam:0},.005),matched=run({...c,lam:0,a:1/Math.sqrt(c.Z)},.005);
  let diff=0;for(let j=0;j<fine.trace.length;j++)diff+=(fine.trace[j]-fixed.trace[j])**2*.005*c.Z/c.E;
  let ref=Math.abs(fine.Tr-coarse.Tr);maxRef=Math.max(maxRef,ref);maxErr=Math.max(maxErr,fine.err,coarse.err,fixed.err,matched.err);if(ref>2e-6)throw Error("ref "+ref);
  rows.push({c,adaptive:fine.Tr,fixed:fixed.Tr,matched:matched.Tr,maxQ:fine.maxQ,maxChange:fine.maxChange,outputDifference:Math.sqrt(diff),ref,closure:fine.err,stored:fine.stored});
 }
 const ratios=[];for(let j=0;j<16;j+=4){let [a,b]=rows.slice(j,j+2);ratios.push({Z:a.c.Z,w:a.c.w,qRatio:b.maxQ/a.maxQ,waveRatio:b.outputDifference/a.outputDifference});}
 if(ratios.some(x=>Math.abs(x.qRatio/10-1)>.12||Math.abs(x.waveRatio/10-1)>.12))throw Error("small signal scaling "+JSON.stringify(ratios));
 return {rows,summary:{cases:rows.length,runs:4*rows.length,maxErr,maxRef,ratios,randomImproved:rows.filter(x=>x.c.kind==="random"&&x.adaptive>x.fixed).length,randomCount:12,maxAdaptive:Math.max(...rows.map(x=>x.adaptive)),maxMatched:Math.max(...rows.map(x=>x.matched)),lowFrequency:rows.filter(x=>x.c.kind==="scaling"&&x.c.w===.4&&x.c.E===6)}};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Full results
```json
[
  {
    "c": {
      "Z": 0.25,
      "w": 0.4,
      "E": 0.006,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.4640850049546828,
    "fixed": 0.4625766764495543,
    "matched": 0.5301224251090138,
    "maxQ": 0.007052367690535235,
    "maxChange": 0.007077176454355794,
    "outputDifference": 0.004871848635970567,
    "ref": 3.955002991773426e-12,
    "closure": 1.1183912456798454e-12,
    "stored": 0.001994469019656269
  },
  {
    "c": {
      "Z": 0.25,
      "w": 0.4,
      "E": 0.06,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.47567875203875154,
    "fixed": 0.4625766764495564,
    "matched": 0.5301224251090102,
    "maxQ": 0.06910017305851414,
    "maxChange": 0.07142592565190187,
    "outputDifference": 0.044675267941334286,
    "ref": 1.802946680840023e-12,
    "closure": 1.2232005050053878e-12,
    "stored": 0.022498926462308493
  },
  {
    "c": {
      "Z": 0.25,
      "w": 0.4,
      "E": 0.6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5503940177051426,
    "fixed": 0.46257667644955514,
    "matched": 0.5301224251090138,
    "maxQ": 0.5576041795492251,
    "maxChange": 0.6589712310498612,
    "outputDifference": 0.3595406560482164,
    "ref": 6.365463711688335e-12,
    "closure": 8.359886856842044e-12,
    "stored": 0.00014811717591820583
  },
  {
    "c": {
      "Z": 0.25,
      "w": 0.4,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.4196595320193202,
    "fixed": 0.46257667644955336,
    "matched": 0.5301224251090131,
    "maxQ": 2.0087905078493584,
    "maxChange": 1.6238518298055347,
    "outputDifference": 0.5677204205845954,
    "ref": 8.27550611370853e-9,
    "closure": 8.745612487999138e-10,
    "stored": 3.53653841164323e-7
  },
  {
    "c": {
      "Z": 0.25,
      "w": 1.5,
      "E": 0.006,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.11838696525686546,
    "fixed": 0.1183873838958449,
    "matched": 0.07362775050773898,
    "maxQ": 0.0003072662643572474,
    "maxChange": 0.0003073134657982646,
    "outputDifference": 0.000028580018486212484,
    "ref": 1.1680093003896275e-10,
    "closure": 2.8030191580350635e-11,
    "stored": 1.3217220684168594e-9
  },
  {
    "c": {
      "Z": 0.25,
      "w": 1.5,
      "E": 0.06,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.11838274637738905,
    "fixed": 0.11838738389584452,
    "matched": 0.07362775050773859,
    "maxQ": 0.0030727635651786856,
    "maxChange": 0.003077479641691916,
    "outputDifference": 0.0002837214776794009,
    "ref": 1.1676876132682423e-10,
    "closure": 2.79640912408466e-11,
    "stored": 1.3528556531151823e-8
  },
  {
    "c": {
      "Z": 0.25,
      "w": 1.5,
      "E": 0.6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.11829546124269148,
    "fixed": 0.11838738389584359,
    "matched": 0.07362775050773894,
    "maxQ": 0.03070481861360415,
    "maxChange": 0.03117112706381886,
    "outputDifference": 0.002635623704190782,
    "ref": 1.174513680757272e-10,
    "closure": 2.7391605826354667e-11,
    "stored": 1.983110227008828e-7
  },
  {
    "c": {
      "Z": 0.25,
      "w": 1.5,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.11392528775678844,
    "fixed": 0.11838738389584445,
    "matched": 0.07362775050773893,
    "maxQ": 0.27487675929064215,
    "maxChange": 0.30755215739528463,
    "outputDifference": 0.017693433950760073,
    "ref": 9.268492917602345e-11,
    "closure": 2.4713761708391086e-11,
    "stored": 0.00030129409741375617
  },
  {
    "c": {
      "Z": 4,
      "w": 0.4,
      "E": 0.006,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.6336737831902874,
    "fixed": 0.6343687422827425,
    "matched": 0.9646205277047616,
    "maxQ": 0.004213492263814499,
    "maxChange": 0.004222356462996624,
    "outputDifference": 0.0014970127492999795,
    "ref": 8.776424031964325e-12,
    "closure": 5.008316646423124e-13,
    "stored": 0.0009042301529785361
  },
  {
    "c": {
      "Z": 4,
      "w": 0.4,
      "E": 0.06,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.6272529637503698,
    "fixed": 0.6343687422827414,
    "matched": 0.964620527704766,
    "maxQ": 0.04196937521740509,
    "maxChange": 0.0428368609959171,
    "outputDifference": 0.01466179821230324,
    "ref": 7.204903340607416e-12,
    "closure": 5.279432128737124e-13,
    "stored": 0.008800384245818823
  },
  {
    "c": {
      "Z": 4,
      "w": 0.4,
      "E": 0.6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5766075081510093,
    "fixed": 0.6343687422827406,
    "matched": 0.9646205277047664,
    "maxQ": 0.3868391275361916,
    "maxChange": 0.44575557337253624,
    "outputDifference": 0.1678524980903677,
    "ref": 9.992784377743646e-12,
    "closure": 1.7628259962876314e-12,
    "stored": 0.0293482806874885
  },
  {
    "c": {
      "Z": 4,
      "w": 0.4,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5160833052400218,
    "fixed": 0.6343687422827441,
    "matched": 0.9646205277047677,
    "maxQ": 1.8475299001986947,
    "maxChange": 1.5896242199420705,
    "outputDifference": 0.4597528638288794,
    "ref": 7.621925313117117e-11,
    "closure": 1.6190101111609087e-10,
    "stored": 1.4307713754207722e-24
  },
  {
    "c": {
      "Z": 4,
      "w": 1.5,
      "E": 0.006,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5961986399873873,
    "fixed": 0.5961724395666869,
    "matched": 0.7265430347115971,
    "maxQ": 0.00009590123117860141,
    "maxChange": 0.00009589663250852976,
    "outputDifference": 0.00003833093986688469,
    "ref": 9.169227599414853e-10,
    "closure": 5.086353925302022e-11,
    "stored": 1.6046450145628106e-10
  },
  {
    "c": {
      "Z": 4,
      "w": 1.5,
      "E": 0.06,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5964344365000288,
    "fixed": 0.596172439566683,
    "matched": 0.7265430347116011,
    "maxQ": 0.000959724911813793,
    "maxChange": 0.0009592642287787889,
    "outputDifference": 0.00038353170183501236,
    "ref": 9.179267346226538e-10,
    "closure": 5.089239583485151e-11,
    "stored": 1.58524879516958e-9
  },
  {
    "c": {
      "Z": 4,
      "w": 1.5,
      "E": 0.6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.5987916472881653,
    "fixed": 0.5961724395666855,
    "matched": 0.7265430347115983,
    "maxQ": 0.009668454056992347,
    "maxChange": 0.00962156646861334,
    "outputDifference": 0.0038575162146529712,
    "ref": 9.287420832393423e-10,
    "closure": 5.1275897460041764e-11,
    "stored": 1.3888547366319746e-8
  },
  {
    "c": {
      "Z": 4,
      "w": 1.5,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 2,
      "lam": 1,
      "kind": "scaling"
    },
    "adaptive": 0.6222901581059056,
    "fixed": 0.5961724395666862,
    "matched": 0.7265430347115964,
    "maxQ": 0.10355973769229632,
    "maxChange": 0.09804541198257777,
    "outputDifference": 0.040759620927221206,
    "ref": 1.1793928056391678e-9,
    "closure": 6.586487093715731e-11,
    "stored": 1.0724774437013424e-7
  },
  {
    "c": {
      "Z": 0.25,
      "w": 0.4,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 4,
      "lam": 1,
      "kind": "quartic"
    },
    "adaptive": 0.32959693495752745,
    "fixed": 0.46257667644955336,
    "matched": 0.5301224251090131,
    "maxQ": 1.6277870685303097,
    "maxChange": 1.5237497493181347,
    "outputDifference": 0.5481345481853729,
    "ref": 6.974674005011394e-9,
    "closure": 4.3331693788672965e-10,
    "stored": 0.0000013129469482393258
  },
  {
    "c": {
      "Z": 0.25,
      "w": 1.5,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 4,
      "lam": 1,
      "kind": "quartic"
    },
    "adaptive": 0.10478431689247257,
    "fixed": 0.11838738389584445,
    "matched": 0.07362775050773893,
    "maxQ": 0.8750599592008186,
    "maxChange": 1.021694160230791,
    "outputDifference": 0.12040011696600642,
    "ref": 6.027062182667464e-11,
    "closure": 2.7091060876098066e-11,
    "stored": 0.00010977103897422707
  },
  {
    "c": {
      "Z": 4,
      "w": 0.4,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 4,
      "lam": 1,
      "kind": "quartic"
    },
    "adaptive": 0.5516399526866417,
    "fixed": 0.6343687422827441,
    "matched": 0.9646205277047677,
    "maxQ": 1.6077496214888995,
    "maxChange": 1.5163936526428188,
    "outputDifference": 0.42562009034926673,
    "ref": 3.519983748923039e-9,
    "closure": 2.5054477011584214e-10,
    "stored": 0.000001519682907372566
  },
  {
    "c": {
      "Z": 4,
      "w": 1.5,
      "E": 6,
      "a": 1,
      "k": 12,
      "K": 1,
      "r": 4,
      "lam": 1,
      "kind": "quartic"
    },
    "adaptive": 0.7097133181346129,
    "fixed": 0.5961724395666862,
    "matched": 0.7265430347115964,
    "maxQ": 0.5767902302002108,
    "maxChange": 0.47824332763224153,
    "outputDifference": 0.19885487342444358,
    "ref": 1.6097164712292056e-9,
    "closure": 8.427583602042359e-11,
    "stored": 0.0012037808250964545
  },
  {
    "c": {
      "Z": 0.2417328916083596,
      "w": 1.7401176059269345,
      "E": 6,
      "a": 0.9263023071922362,
      "k": 7.70723142917268,
      "K": 0.7630078433430754,
      "r": 4,
      "lam": 0.924934361409396,
      "phase": 1.2301246282103542,
      "M1": 1.1051937787793578,
      "M2": 1.2633220677264037,
      "kind": "random"
    },
    "adaptive": 0.07387819031561771,
    "fixed": 0.09534477077401601,
    "matched": 0.03904794082450486,
    "maxQ": 0.731962827917249,
    "maxChange": 0.7814076904961296,
    "outputDifference": 0.054107023691033665,
    "ref": 1.545860522922382e-10,
    "closure": 1.5511404660717432e-11,
    "stored": 0.0033965629892278035
  },
  {
    "c": {
      "Z": 0.8399240434325269,
      "w": 0.45763195612234997,
      "E": 6,
      "a": 0.9656404531560838,
      "k": 9.29986234777607,
      "K": 1.359976089617703,
      "r": 2,
      "lam": 0.6956705079413951,
      "phase": 5.819254601591491,
      "M1": 1.342501445580274,
      "M2": 1.0074038627557456,
      "kind": "random"
    },
    "adaptive": 0.7052359945240468,
    "fixed": 0.7534663882049704,
    "matched": 0.7651864041248104,
    "maxQ": 1.4859957839000888,
    "maxChange": 0.8736754049318181,
    "outputDifference": 0.4677986886975232,
    "ref": 3.9058123402213596e-10,
    "closure": 1.1278154485439759e-10,
    "stored": 1.2298401198942131e-11
  },
  {
    "c": {
      "Z": 1.4734008666563339,
      "w": 1.1803531385143287,
      "E": 6,
      "a": 0.6862383243627846,
      "k": 11.44449151842855,
      "K": 1.1905181372421794,
      "r": 4,
      "lam": 0.9633089779876173,
      "phase": 3.654333529920942,
      "M1": 1.1650595682673157,
      "M2": 1.3665695109404625,
      "kind": "random"
    },
    "adaptive": 0.45838702877076853,
    "fixed": 0.46997519197141846,
    "matched": 0.48343826364587833,
    "maxQ": 0.7840411801762398,
    "maxChange": 0.8794642553285135,
    "outputDifference": 0.12053626103657389,
    "ref": 2.811508803546303e-10,
    "closure": 3.509118921366886e-11,
    "stored": 0.0009823946869372238
  },
  {
    "c": {
      "Z": 3.12556710194463,
      "w": 0.44807914647972213,
      "E": 6,
      "a": 1.290722909104079,
      "k": 7.7371978063602,
      "K": 0.7306060519185849,
      "r": 2,
      "lam": 1.1426032413728535,
      "phase": 1.9559988332266949,
      "M1": 0.8602383607067168,
      "M2": 1.2460547051392497,
      "kind": "random"
    },
    "adaptive": 0.4005876005039691,
    "fixed": 0.5265978670503313,
    "matched": 0.9643806179946018,
    "maxQ": 2.0161799007132695,
    "maxChange": 2.0125503237201494,
    "outputDifference": 0.48887990128850217,
    "ref": 1.9792889549563597e-9,
    "closure": 1.4858614338919551e-10,
    "stored": 2.7372067302640355e-25
  },
  {
    "c": {
      "Z": 4.427753081978089,
      "w": 0.9278714821324684,
      "E": 6,
      "a": 0.9373908490873873,
      "k": 12.147206759778783,
      "K": 0.7535844118683599,
      "r": 4,
      "lam": 0.9050541209988296,
      "phase": 1.5665153903062219,
      "M1": 0.9131203747354448,
      "M2": 0.6804558736272156,
      "kind": "random"
    },
    "adaptive": 0.7180911048099924,
    "fixed": 0.658515755369136,
    "matched": 0.9013444800491509,
    "maxQ": 0.8894492204422058,
    "maxChange": 0.6566396695897596,
    "outputDifference": 0.21737574480652025,
    "ref": 1.3232577256161449e-9,
    "closure": 6.050231785477885e-11,
    "stored": 0.004552567931217119
  },
  {
    "c": {
      "Z": 0.4754743314493293,
      "w": 1.7894569214317015,
      "E": 6,
      "a": 0.9391772790811956,
      "k": 11.614524806151167,
      "K": 1.8892551106982864,
      "r": 2,
      "lam": 0.7823713921941817,
      "phase": 4.164898740676739,
      "M1": 0.8440986809320747,
      "M2": 1.1455778191797434,
      "kind": "random"
    },
    "adaptive": 0.17570383954568297,
    "fixed": 0.17889499833527417,
    "matched": 0.12743965259631526,
    "maxQ": 0.09456564021509306,
    "maxChange": 0.07655453424603098,
    "outputDifference": 0.0076496809105571295,
    "ref": 3.7940917074763547e-10,
    "closure": 4.8518239203826016e-11,
    "stored": 0.00003358209286852662
  },
  {
    "c": {
      "Z": 0.33475234138020216,
      "w": 1.6355650922399945,
      "E": 6,
      "a": 0.7807851050980389,
      "k": 14.947033382719383,
      "K": 0.9650169421802275,
      "r": 4,
      "lam": 1.0290633804164826,
      "phase": 5.591933632332887,
      "M1": 1.1217239583842455,
      "M2": 0.9605288938619196,
      "kind": "random"
    },
    "adaptive": 0.11700872937062394,
    "fixed": 0.11415818585671028,
    "matched": 0.09672864397659502,
    "maxQ": 0.7647172546001462,
    "maxChange": 0.9397507705469839,
    "outputDifference": 0.0461453584611611,
    "ref": 1.8866389006610973e-10,
    "closure": 3.742597551315008e-11,
    "stored": 0.008362830729176636
  },
  {
    "c": {
      "Z": 3.6567718845225543,
      "w": 1.548130686895456,
      "E": 6,
      "a": 1.1788885089568795,
      "k": 8.300885088043287,
      "K": 0.9664875830640085,
      "r": 2,
      "lam": 0.9856058207340539,
      "phase": 4.06409548389936,
      "M1": 1.2162202627398075,
      "M2": 1.2215363352559507,
      "kind": "random"
    },
    "adaptive": 0.5509161287819956,
    "fixed": 0.506164880438632,
    "matched": 0.6693543575688353,
    "maxQ": 0.13527409768999787,
    "maxChange": 0.12411422775302905,
    "outputDifference": 0.045037376944232606,
    "ref": 1.277569716684468e-9,
    "closure": 5.5811156786764627e-11,
    "stored": 0.0000014352802097467556
  },
  {
    "c": {
      "Z": 1.8026895744217855,
      "w": 1.4481509320088661,
      "E": 6,
      "a": 1.2847537883557378,
      "k": 10.853277400834486,
      "K": 1.0886548985145055,
      "r": 4,
      "lam": 1.0126726145856084,
      "phase": 2.1401508308398722,
      "M1": 0.912266121711582,
      "M2": 1.1549413283355534,
      "kind": "random"
    },
    "adaptive": 0.33290553209150325,
    "fixed": 0.42685402805827505,
    "matched": 0.5794315146307142,
    "maxQ": 0.6282211558899486,
    "maxChange": 0.7574828213997762,
    "outputDifference": 0.1284349430351091,
    "ref": 3.3755781503330695e-10,
    "closure": 2.4536853162708077e-11,
    "stored": 0.001006668006173735
  },
  {
    "c": {
      "Z": 0.6957092877816115,
      "w": 0.6973031929577701,
      "E": 6,
      "a": 1.107236974593252,
      "k": 6.172927376115695,
      "K": 1.1449206416145898,
      "r": 2,
      "lam": 1.1385572374798358,
      "phase": 6.082244964645357,
      "M1": 1.1172065769322217,
      "M2": 0.8661674636416137,
      "kind": "random"
    },
    "adaptive": 0.5526635769773927,
    "fixed": 0.6427360498968973,
    "matched": 0.641281267564954,
    "maxQ": 0.9652592921266161,
    "maxChange": 1.3397927019889186,
    "outputDifference": 0.3434239617406942,
    "ref": 1.2238131619213277e-9,
    "closure": 2.179659008322063e-10,
    "stored": 2.2802086026010346e-16
  },
  {
    "c": {
      "Z": 0.44840443562945814,
      "w": 1.2963131954078562,
      "E": 6,
      "a": 0.640212030429393,
      "k": 12.48312303586863,
      "K": 0.909503179776948,
      "r": 4,
      "lam": 0.4715357436798513,
      "phase": 3.3178993191581214,
      "M1": 0.948887303750962,
      "M2": 1.227975427452475,
      "kind": "random"
    },
    "adaptive": 0.2066195310620052,
    "fixed": 0.19110492477161464,
    "matched": 0.16727164367003244,
    "maxQ": 0.699129672000205,
    "maxChange": 0.32939025330884375,
    "outputDifference": 0.031135186425312267,
    "ref": 1.3948234234284485e-10,
    "closure": 2.966823025677782e-11,
    "stored": 0.0022904155958154717
  },
  {
    "c": {
      "Z": 0.45002543763249914,
      "w": 1.5371528929448686,
      "E": 6,
      "a": 1.278901521395892,
      "k": 15.295010679634288,
      "K": 0.501539034594316,
      "r": 2,
      "lam": 0.4615303461439908,
      "phase": 4.619041923607358,
      "M1": 1.1824343868531286,
      "M2": 1.386476061400026,
      "kind": "random"
    },
    "adaptive": 0.10770319487235851,
    "fixed": 0.11263349561189327,
    "matched": 0.09855519675980101,
    "maxQ": 0.211858575823944,
    "maxChange": 0.1011356421995433,
    "outputDifference": 0.0093273246830694,
    "ref": 9.975846537724209e-11,
    "closure": 1.3438776246516305e-11,
    "stored": 0.0000028736326475823337
  }
]
```
