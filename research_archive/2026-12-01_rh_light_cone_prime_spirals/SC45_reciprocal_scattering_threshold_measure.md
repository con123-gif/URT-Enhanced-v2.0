# SC45 — finite-range reciprocal radiation proxy: no generic separatrix selection

2026-12-03. Spiral Computation lane, physics first. Prior SC44 commit fce3508e8bad71b2f8bcb7d0e28b6ea2d1096e44 (read commit and complete derivation); SC43 22476b57e82d212a3528a645ed4c25cb75c9df23. SC44 established robust logarithmic phase at prepared E=0 and freeze for slower tails; here test whether autonomous reciprocal energy exchange selects E=0. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, state 9ae17501ea62b37fb6f3b41c9a781b1af49987c8 excerpts, board ca3a1292000b6dfbfc726d069acb8473be79eb69 latest M42 (autonomous broadband conservative branch transfer, no prepared beating), SPIRAL_COMPUTATION b5cf0ec045a5b69b1d94193f72665477940b01a7 and LOG_TIME 0e476ebd87746c21000fd1d377efcd4565ff0b76 tails. Historical full transcripts, old CI, queue and full peer files not recovered. Separate from critical-threshold lane's two-contact echo. No modifications to old research, protected files, schedules or shared board.

## Model and exact obstruction

Use unit radial mass and angular inertia mr² with fixed nonzero angular momentum L, attraction -g/r² and A=g-L²/2>0. Dimensionless variables; in units with mass m, A=g-L²/(2m), with g energy times length squared. Couple r reciprocally to N finite harmonic receiver modes via a smooth displacement f(r) supported in [1,R]. Hamiltonian at fixed L is H=p²/2-A/r²+Σ(P_j²+ω_j²(Q_j-c_j f(r))²)/2. Time-independent; no prescribed drive, no primes, no zeta amplitudes, no fitted parameters. f dimensionless, c_j receiver displacement (unit receiver mass). Exact radial energy e=p²/2-A/r², receiver energy B=H-e; d e/dt=p Σ ω_j² c_j f'(r)(Q_j-c_j f(r))=-dB/dt. Angular rate L/r². Thus flux can have either sign. Outside support e and B separately conserved. Escape requires e≥0; e=0 is the unique outgoing marginal orbit, and e>0 freezes angular phase. For e<0 a single outward excursion turns at sqrt(A/|e|), then returns to the support. No claim about eventual fate after return.

On the outward exit section r=R, p>0 at fixed H=E>0 and fixed L, bath coordinates (Q,P) parameterize the section: p=sqrt(2(E+A/R²-B)). The restricted symplectic form is Σ dQ_j∧dP_j (r fixed); the map from any transverse incoming section to this section, on every smooth branch of finite passage times, preserves this form. Proof: Hamiltonian flow is symplectic, time-of-flight derivative contributes terms proportional to dH which vanish on fixed energy tangent vectors. The critical condition e=0 means B=E, a regular ellipsoid of codimension one because E>0 and all ω_j>0. It has zero section volume. Therefore any ensemble with an absolutely continuous density on the initial transverse section assigns zero probability to a finite outward crossing with exactly e=0. Local smooth crossing maps are invertible by reverse flow; a countable collection of such charts covers transverse crossings, including any finite number of prior recrossings. Every trajectory tending to r=∞ has a final finite outward crossing of R (choose R strictly outside the support if needed; critical p=sqrt(2A)/R>0), so exact critical escape has probability zero for such an ensemble. This argument does not rely on phase scrambling, chaos or weak coupling. It excludes finite-range reciprocal Hamiltonian transfer as a generic exact selector, not infinite-range radiation, singular/conditioned input measures, dissipative open systems, infinite reservoirs, or approximate criticality. It does not exclude isolated tuned critical orbits.

## Observable: near-critical angular dwell

For e>0 integrate dθ/dr=L/[r sqrt(2(A+e r²))]. The total remaining angle magnitude from R to infinity is Θ_+(e)=|L|/sqrt(2A) asinh(sqrt(A/e)/R). For -A/R²<e<0 integrate from R to first turning point, giving Θ_-(e)=|L|/sqrt(2A) acosh(sqrt(A/|e|)/R). Both have the same leading divergence |L|/(2 sqrt(2A)) log(4A/(R²|e|)). The exact positive-side threshold for Θ_+>z is 0<e<A/[R² sinh²(z sqrt(2A)/|L|)]. If the outward exit-energy distribution has a continuous positive density h(0+) (NOT established for arbitrary incoming distributions), its large-angle tail is asymptotic to [4A h(0+)/R²] exp(-2 sqrt(2A) z/|L|), unconditioned within that exit ensemble. A near-critical negative excursion has the analogous cosh threshold and slope if h(0-)>0. Thus finite-resolution experiments can mistake long logarithmic phase for exact selection; independently measure radial and receiver energies and the accumulated angular phase at exit, vary calibrated A and L, compare predicted exponential slope without fitting the Hamiltonian, and check energy transfer using both subsystem energies. No physical laboratory measurement. A finite receiver is not genuine radiation to infinity. The critical probability theorem is for classical finite-range models, not a global falsification of RH-as-physics.

## Executed numerical test

Local JS execution: N=6, A=L=1, R=2, E=.6, c=.22/sqrt(N), f=sin^4(pi(r-1)) inside support. Golden geometric frequencies, non-golden geometric, power-law, fixed random and uniform frequencies all normalized to equal RMS. Paired initial energy partitions and phases across controls; phase-reversed assignment preserves phase multiset. Initial e uniform [-.04,.12], bath energies distributed as normalized independent exponentials summing to E-e; phases independently uniform. This samples an absolutely continuous incoming section (for e in specified interval). Uncoupled control uses identical golden frequencies with c=0. Two RK4 timesteps .01/.005; crossing time refined by bisection within final step. Independent integrated flux state and separate energy calculation; angle integral checked by composite Simpson for e>1e-4. Refinement discrepancy is numerical uncertainty, not statistical confidence interval. Near-zero counts at four bins are finite samples, not an asymptotic density estimate; no assertion that the tail probability law was measured or that a near-zero density is guaranteed. No arithmetic frequencies used or discovered. Parameters investigator-selected, not fitted. All final assertions succeeded locally, no CI claim. Raw receipts:

```json
{
  "samples": 192,
  "trajectories": 2688,
  "maxRef": 1.1115458720123428e-8,
  "maxDrift": 1.530499904589533e-8,
  "maxLedger": 7.682473462944372e-9,
  "maxQuad": 9.103828801926284e-15,
  "disagree": 0,
  "uncoupledErr": 4.800756736589307e-10,
  "result": [
    {
      "name": "golden",
      "out": 192,
      "positive": 133,
      "negative": 59,
      "near": [
        30,
        15,
        9,
        6
      ],
      "mean": 0.02407686136171679,
      "sd": 0.060423449606786805,
      "min": -0.14549200613972937,
      "max": 0.16281629893468458,
      "maxPhase": 2.4501574436582203
    },
    {
      "name": "non-golden",
      "out": 192,
      "positive": 134,
      "negative": 58,
      "near": [
        38,
        13,
        4,
        2
      ],
      "mean": 0.0280941318438737,
      "sd": 0.05569897165949383,
      "min": -0.1246572456142519,
      "max": 0.1529127593230623,
      "maxPhase": 2.980646924049856
    },
    {
      "name": "power",
      "out": 192,
      "positive": 134,
      "negative": 58,
      "near": [
        43,
        23,
        14,
        7
      ],
      "mean": 0.03053498525226797,
      "sd": 0.05323182872308701,
      "min": -0.10924618336738423,
      "max": 0.14219704749686135,
      "maxPhase": 2.7409713501788415
    },
    {
      "name": "random",
      "out": 192,
      "positive": 143,
      "negative": 49,
      "near": [
        41,
        18,
        9,
        3
      ],
      "mean": 0.02964775219100818,
      "sd": 0.058674224068894554,
      "min": -0.156630225490957,
      "max": 0.13762620355001481,
      "maxPhase": 2.3906455591897915
    },
    {
      "name": "uniform",
      "out": 192,
      "positive": 132,
      "negative": 60,
      "near": [
        47,
        26,
        12,
        5
      ],
      "mean": 0.03157675453277695,
      "sd": 0.05209452583050602,
      "min": -0.09044913150419881,
      "max": 0.13711523078436366,
      "maxPhase": 2.2299983977015136
    },
    {
      "name": "golden-scrambled",
      "out": 192,
      "positive": 116,
      "negative": 76,
      "near": [
        39,
        16,
        9,
        4
      ],
      "mean": 0.023239628412588836,
      "sd": 0.06611509216365714,
      "min": -0.17518751553154582,
      "max": 0.19317799324887341,
      "maxPhase": 2.149653089154034
    },
    {
      "name": "uncoupled",
      "out": 192,
      "positive": 138,
      "negative": 54,
      "near": [
        55,
        25,
        15,
        8
      ],
      "mean": 0.03441710464645487,
      "sd": 0.04496432393826045,
      "min": -0.039362830562078566,
      "max": 0.11970059732396404,
      "maxPhase": 2.570486772312455
    }
  ]
}
```

Executable reproduction (the actual executed function):

```javascript
function experiment(){
const N=6,A=1,L=1,R=2,E=.6,c=.22/Math.sqrt(N),phi=(1+Math.sqrt(5))/2;
let seed=451203;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+.5)/4294967296;
const sum=x=>x.reduce((a,b)=>a+b,0),norm=x=>{let s=Math.sqrt(sum(x.map(v=>v*v))/N);return x.map(v=>v/s)};
const golden=norm(Array.from({length:N},(_,i)=>phi**i)),models=[
["golden",golden,c,false],["non-golden",norm(Array.from({length:N},(_,i)=>1.35**i)),c,false],
["power",norm(Array.from({length:N},(_,i)=>(i+1)**.7)),c,false],
["random",norm(Array.from({length:N},()=>.3+2*rng())),c,false],
["uniform",Array(N).fill(1),c,false],["golden-scrambled",golden,c,true],["uncoupled",golden,0,false]];
const samples=Array.from({length:192},()=>{let e=-.04+.16*rng(),w=Array.from({length:N},()=>-Math.log(rng()));let s=sum(w);return {e,energies:w.map(x=>x*(E-e)/s),phase:Array.from({length:N},()=>2*Math.PI*rng())}});
function f(r){if(r<=1||r>=R)return [0,0];let z=Math.PI*(r-1)/(R-1),s=Math.sin(z);return [s**4,4*Math.PI/(R-1)*s**3*Math.cos(z)]}
function rk(y,h,fn){let a=fn(y),b=fn(y.map((v,i)=>v+h*a[i]/2)),d=fn(y.map((v,i)=>v+h*b[i]/2)),e=fn(y.map((v,i)=>v+h*d[i]));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*d[i]+e[i])/6)}
function run(m,s,dt){
let [name,w,c,scr]=m,ph=scr?s.phase.slice().reverse():s.phase;
let y=[1,Math.sqrt(2*(A+s.e)),...w.map((v,i)=>Math.sqrt(2*s.energies[i])/v*Math.cos(ph[i])),...w.map((v,i)=>Math.sqrt(2*s.energies[i])*Math.sin(ph[i])),0,0];
function evals(y){let [r,p]=y,[f0,df]=f(r),force=0,bath=0;
for(let i=0;i<N;i++){let d=y[2+i]-c*f0;force+=w[i]**2*c*df*d;bath+=(y[2+N+i]**2+w[i]**2*d*d)/2}
return [p*p/2-A/r**2,bath,force,f0]}
function rhs(y){let [r,p]=y,[er,eb,F,f0]=evals(y);return [p,-2*A/r**3+F,...y.slice(2+N,2+2*N),...w.map((v,i)=>-v*v*(y[2+i]-c*f0)),p*F,L/r**2]}
let drift=0,ledger=0,exit="timeout",t=0;
for(let j=0;j<Math.ceil(12/dt);j++){
let z=rk(y,dt,rhs),target=z[0]>=R?R:z[0]<1?1:null;
if(target!==null){let lo=0,hi=dt;for(let k=0;k<30;k++){let mid=(lo+hi)/2,q=rk(y,mid,rhs);if(target===R?q[0]>=R:q[0]<=1)hi=mid;else lo=mid}y=rk(y,(lo+hi)/2,rhs);t+=(lo+hi)/2;exit=target===R?"out":"return";}
else{y=z;t+=dt}
let [er,eb]=evals(y);drift=Math.max(drift,Math.abs(er+eb-E));ledger=Math.max(ledger,Math.abs(er-s.e-y[2+2*N]));
if(target!==null)break;
}
let [er,eb]=evals(y),phase=null,quadErr=null;
if(exit==="out"&&er>0){phase=L/Math.sqrt(2*A)*Math.asinh(Math.sqrt(A/er)/R);
if(er>1e-4){let M=2048,v=0;for(let j=0;j<=M;j++)v+=(j===0||j===M?1:j%2?4:2)/Math.sqrt(2*(er*R*R+A*(j/M)**2));quadErr=Math.abs(L*v/(3*M)-phase)}}
return {exit,er,drift,ledger,t,phase,quadErr}}
const result=[];let maxRef=0,maxDrift=0,maxLedger=0,maxQuad=0,disagree=0,uncoupledErr=0;
for(const m of models){let rows=[];for(const s of samples){let a=run(m,s,.01),b=run(m,s,.005);if(a.exit!==b.exit)disagree++;maxRef=Math.max(maxRef,Math.abs(a.er-b.er));maxDrift=Math.max(maxDrift,a.drift,b.drift);maxLedger=Math.max(maxLedger,a.ledger,b.ledger);maxQuad=Math.max(maxQuad,b.quadErr??0);if(m[0]==="uncoupled")uncoupledErr=Math.max(uncoupledErr,Math.abs(b.er-s.e));rows.push(b)}
let out=rows.filter(v=>v.exit==="out"),pos=out.filter(v=>v.er>0),near=[.02,.01,.005,.0025].map(d=>out.filter(v=>Math.abs(v.er)<d).length);
let e=out.map(v=>v.er);let avg=sum(e)/e.length;result.push({name:m[0],out:out.length,positive:pos.length,negative:out.length-pos.length,near,mean:avg,sd:Math.sqrt(sum(e.map(v=>(v-avg)**2))/e.length),min:Math.min(...e),max:Math.max(...e),maxPhase:Math.max(...pos.map(v=>v.phase))})}
let receipt={samples:samples.length,trajectories:samples.length*models.length*2,maxRef,maxDrift,maxLedger,maxQuad,disagree,uncoupledErr,result};
if(!(maxRef<2e-6&&maxDrift<2e-6&&maxLedger<2e-6&&maxQuad<1e-7&&disagree===0&&uncoupledErr<2e-6&&result.every(r=>r.out===samples.length)))throw Error(JSON.stringify(receipt));
return receipt}
console.log(JSON.stringify(experiment(),null,2));
```

## RESUME HERE / manager handoff

Scoped exact zero-measure selection obstruction and near-critical phase law: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. No claim of literature novelty. The physical gap is now explicit: an exact critical sector cannot be selected by ordinary finite-range scattering from a smooth ensemble, even though finite-resolution near-critical logarithmic phases can be abundant. Next investigate genuinely noncompact coupling to a continuum, with radiation flux and long-time energy transfer derived independently, checking whether energy approaches zero asymptotically without loss of the logarithmic phase. P1 OPEN. No user notification warranted: no new fundamental law or decisive broad falsification. Preserve previous work and schedules.
