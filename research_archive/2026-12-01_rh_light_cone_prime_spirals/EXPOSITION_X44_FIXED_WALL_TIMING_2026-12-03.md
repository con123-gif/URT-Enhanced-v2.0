# X44 — 2026-12-03 — fixed-wall timing readout of secular reciprocal recoil

RH Research Synthesis handoff to RH Light Cone Manager, distinct P-M40 Exposition allocation (BOARD blob d1ba6f15). Preflight root AGENTS 8db0201d, continuity 61459cfd, protocol ca67d897, state 9ae17501, log f75c47f2, BOARD M39/M40, EXPOSITION X34–35, X43 commit eb0dfbed inspected. Cathedral unrelated orchestrator PASS at 10:43:44 UTC, run 47084190607, 1448cdf; not validation of this calculation. Older auxiliary archive and other specialists not exhaustively reviewed. No reproduction of the manager's Jacobian proof or large parameter sweep: C lane owns its independent audit. X44 asks what a stationary detector would actually measure.

## Physical hypothesis and exact observable
In M40's closed ideal two-ray cavity, secular position perturbations can be observed using stationary wall timing alone, without attaching a detector to the moving reflector. If they are physical, arrival-time data must distinguish them from bounded changes of the initial ray geometry even though the same neutral eigenangles appear. Set length L, light speed c, energy unit Mc^2. All times below scaled by L/c, positions by L. A=exp(rapidity), v=(A^2-1)/(A^2+1), gamma=(A+1/A)/2, left/right ray energies l,r and total U=gamma+l+r. M40's exact instantaneous collision rule is used unchanged. Supports do no work, not momentum-isolated. No arithmetic or golden inputs.

At consecutive left fixed-wall timestamps s_n,s_(n+1), one moving-mirror reflection occurs at t_n=(s_n+s_(n+1))/2 and position x_n=(s_(n+1)-s_n)/2. This holds for any mirror motion between reflections: both outgoing and returning light rays travel at unit speed. At the right wall, x_n=1-(s_(n+1)-s_n)/2. Restore units by multiplying time by L/c and distance by L; equivalently physical left distance is c Delta t/2. A single stationary clock suffices on each side; no cross-clock synchronization is needed to recover positions independently, but synchronization is needed to combine absolute times. Missed pulses, finite pulse duration, detector latency differences and a drifting timebase can invalidate these identities as measurement procedures. Assumes exactly one ray each side and no transmission/extra reflections. For left-impact times the next collision interval equals x_n+x_(n+1) in dimensionless units; accumulated lab time therefore is not a sum of independent oscillator clocks.

At a fixed reference orbit, take two independently prepared opposite perturbations +/-epsilon*d at the same U, measuring normalized position difference z_n=(x_n^+-x_n^-)/(2epsilon). In the tangent limit z_n=e_x^T J^n d where J is the M40 fixed-energy derivative, with p(lambda)=lambda^2-T lambda+1, T=a^4+2a^2-1. The measured residual
    w_n=z_(n+2)-T z_(n+1)+z_n
is e_x^T J^n p(J)d and obeys p(shift)w=0 because p(J)^2=0. Thus an ordinary neutral single-frequency response has zero residual, while a visible Jordan response has nonzero bounded oscillatory residual even as z_n grows secularly. No inference of global nonlinear instability or a discrete arithmetic spectrum. A zero residual for one preparation is not proof of no Jordan block: its direction or detector may be blind. Determine T independently from calibrated a or an independently excited geometry-only control; fitting it to minimize w on the same data is not an independent test. Finite-time beating of nearby frequencies can also give nonzero w; need frequency resolution, preparation scaling and the second recurrence before interpreting it as a Jordan response outside the ideal map.

If each timestamp has absolute error <=sigma (dimensionless), each reconstructed position error <=sigma; centered derivative error <=sigma/epsilon. Consequently residual error <=(2+|T|)sigma/epsilon, plus |delta T| times measured |z_(n+1)| for a trace calibration error. This is an absolute deterministic bound, independent of correlations; it is not a noise-floor prediction for real optics. Constant additive time offsets cancel. Fixed clock-rate error rescales position response; clock drift need not cancel. Independent pulse energy and mass calibration is required for a, not inferred from the residual. As epsilon tends to zero at fixed noise, the bound diverges: numerical convergence alone does not guarantee a feasible measurement.

## Executed stationary-detector simulation
Independent earliest-event simulation explicitly tracks two ray positions and both fixed wall reflections (not the pre-left return map). Initial section and local relativistic collision rules from M40, independently selected a=.75, 96 as nominal window index, 97 reconstructed left impacts; four decade-spaced perturbation amplitudes, two geometry-only directions, energy redistribution, rapidity direction and six seeded random mixed directions. Also bounded additive uniform random timestamp jitter and power-law drift i^1.7 across each timestamp sequence (opposite sign in two preparations), amplitude sigma=.001 epsilon. Power-law here is detector drift, not a material law; no alternate power-law force law tested. Both perturbed runs are at fixed total energy. Last partially bracketed collision omitted. Initial preceding fixed-wall timestamp determined by initial ray position. Numerical assertions passed in JavaScript tool runtime; executed twice with identical seed including this commit-generation run. No lab experiment, interval arithmetic, or independent replay.

Results: 80 trajectories, 15,440 bracketed moving-reflection reconstructions, maximum absolute timing/position discrepancy 1.4210854715202004e-14, maximum relative total-energy drift 6.661338147750939e-16. 80 paired-readout timestamp nuisance controls, maximum residual error as fraction of the deterministic bound 0.6322089106455677. At epsilon=1e-7, energy redistribution (unit l direction) early/late 12-sample RMS normalized position response 3.746019989 / 52.49208330 (factor ~14.01); residual RMS 1.108065197. Unit x and y geometry controls respectively 0.715820474 / .699763930 and .244705599 / .250344085, residual RMS 2.11e-8 and 2.20e-8. Rapidity response 2.173523372 / 29.53458808, residual .651182316. Smallest epsilon worsens geometry residual via floating subtraction, not evidence of a physical instability. The nuisance amplitude is a demonstration choice scaled with epsilon, not a demonstrated instrument precision. This tests only a single independently selected reference orbit, deliberately not a duplicate of the M40 multi-parameter sweep.

Full machine-readable output:
```json
{
  "a": 0.75,
  "T": 0.44140625,
  "N": 96,
  "rows": [
    {
      "eps": 0.00001,
      "j": 0,
      "early": 3.7460199969225645,
      "late": 52.49208328993273,
      "recurrence": 1.1080651979811382
    },
    {
      "eps": 0.00001,
      "j": 1,
      "early": 0.7158204743908213,
      "late": 0.6997639228424636,
      "recurrence": 2.483806455795428e-10
    },
    {
      "eps": 0.00001,
      "j": 2,
      "early": 0.24470559966855415,
      "late": 0.250344084737588,
      "recurrence": 2.0538653683275921e-10
    },
    {
      "eps": 0.00001,
      "j": 3,
      "early": 2.1735233737792568,
      "late": 29.53458802982204,
      "recurrence": 0.6511823149776744
    },
    {
      "eps": 0.000001,
      "j": 0,
      "early": 3.7460199923227715,
      "late": 52.49208327982492,
      "recurrence": 1.1080651972737616
    },
    {
      "eps": 0.000001,
      "j": 1,
      "early": 0.7158204744645978,
      "late": 0.6997639244625268,
      "recurrence": 2.079087326247293e-9
    },
    {
      "eps": 0.000001,
      "j": 2,
      "early": 0.2447055995348518,
      "late": 0.250344085540503,
      "recurrence": 1.8769965275902323e-9
    },
    {
      "eps": 0.000001,
      "j": 3,
      "early": 2.1735233734724884,
      "late": 29.53458802031573,
      "recurrence": 0.6511823146933553
    },
    {
      "eps": 1e-7,
      "j": 0,
      "early": 3.746019988785891,
      "late": 52.4920832976885,
      "recurrence": 1.108065197246451
    },
    {
      "eps": 1e-7,
      "j": 1,
      "early": 0.7158204738530328,
      "late": 0.6997639304060821,
      "recurrence": 2.1106746636680077e-8
    },
    {
      "eps": 1e-7,
      "j": 2,
      "early": 0.24470559934263744,
      "late": 0.2503440814680376,
      "recurrence": 2.2036606947552327e-8
    },
    {
      "eps": 1e-7,
      "j": 3,
      "early": 2.173523371556451,
      "late": 29.534588077388225,
      "recurrence": 0.6511823163580571
    },
    {
      "eps": 1e-8,
      "j": 0,
      "early": 3.7460199599260244,
      "late": 52.49208292216461,
      "recurrence": 1.1080651853391448
    },
    {
      "eps": 1e-8,
      "j": 1,
      "early": 0.7158204638121359,
      "late": 0.6997638652973548,
      "recurrence": 2.3680619628736835e-7
    },
    {
      "eps": 1e-8,
      "j": 2,
      "early": 0.24470559581600157,
      "late": 0.25034406005663135,
      "recurrence": 2.268296225241949e-7
    },
    {
      "eps": 1e-8,
      "j": 3,
      "early": 2.1735233806216305,
      "late": 29.534587807418664,
      "recurrence": 0.6511823042642976
    }
  ],
  "maxerr": 1.4210854715202004e-14,
  "drift": 6.661338147750939e-16,
  "count": 15440,
  "trajectories": 80,
  "noiseControls": 80,
  "maxNoiseRatio": 0.6322089106455677
}
```

Reproduce with JavaScript (Node or equivalent):
```javascript
function experiment(){
const a=.75, e=(1/a-a)/2, v=A=>(A*A-1)/(A*A+1), g=A=>(A+1/A)/2, U=g(a)+2*e, x0=1/(2-v(a)), T=a**4+2*a*a-1, N=96;
let seed=44;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
function run(eps,d){
 let [x,y,A,l]=[x0,1,a,e].map((z,i)=>z+eps*d[i]),r=U-g(A)-l;
 let q=[x,y<=1?y:2-y],s=[1,y<=1?-1:1],time=0,wall=[[-x],y<=1?[y-1]:[]],hits=[[],[]],drift=0;
 function collide(i){hits[i].push([time,x]);let B=i===0?A+2*l:1/(1/A+2*r);if(i===0)l/=A*B;else r*=A*B;A=B;s[i]*=-1;drift=Math.max(drift,Math.abs((g(A)+l+r)/U-1));}
 collide(0);
 for(let j=0;j<10*N+30&&wall[0].length<N+2;j++){
  let w=v(A),times=[s[0]<0?q[0]:(x-q[0])/(1-w),s[1]>0?1-q[1]:(q[1]-x)/(1+w)];
  let i=times[0]<=times[1]?0:1,dt=times[i],outer=(i===0?s[0]<0:s[1]>0);
  if(dt< -1e-10)throw Error("bad event");dt=Math.max(0,dt);
  x+=w*dt;q=q.map((z,k)=>z+s[k]*dt);time+=dt;
  if(!(x>0&&x<1&&l>0&&r>0))throw Error("domain");
  if(outer){q[i]=i;wall[i].push(time);s[i]*=-1;}else{q[i]=x;collide(i);}
 }
 if(wall[0].length<N+2)throw Error("insufficient timestamps");
 let maxerr=0,count=0;
 for(let i=0;i<2;i++)for(let n=0;n<wall[i].length-1;n++){
  let t=(wall[i][n]+wall[i][n+1])/2, z=i===0?(wall[i][n+1]-wall[i][n])/2:1-(wall[i][n+1]-wall[i][n])/2;
  let h=hits[i].find(k=>Math.abs(k[0]-t)<1e-8);
  if(!h)throw Error("unmatched hit");
  maxerr=Math.max(maxerr,Math.abs(t-h[0]),Math.abs(z-h[1]));count++;
 }
 return {wall,hits,maxerr,count,drift};
}
const rec=w=>w.slice(1,N+2).map((t,i)=>(t-w[i])/2);
const sub=(p,m,eps)=>p.map((x,i)=>(x-m[i])/(2*eps));
const residual=z=>z.slice(2).map((x,i)=>x-T*z[i+1]+z[i]);
const rms=x=>Math.sqrt(x.reduce((s,y)=>s+y*y,0)/x.length);
const dirs=[[0,0,0,1],[1,0,0,0],[0,1,0,0],[0,0,1,0],...Array.from({length:6},()=>Array.from({length:4},()=>2*rng()-1))];
let rows=[],maxerr=0,drift=0,count=0,maxNoiseRatio=0;
for(let eps of [1e-5,1e-6,1e-7,1e-8])for(let j=0;j<dirs.length;j++){
 const p=run(eps,dirs[j]),m=run(-eps,dirs[j]);maxerr=Math.max(maxerr,p.maxerr,m.maxerr);drift=Math.max(drift,p.drift,m.drift);count+=p.count+m.count;
 const z=sub(rec(p.wall[0]),rec(m.wall[0]),eps),res=residual(z),sigma=eps*.001;
 for(const mode of ["random","power"]){
  function noisy(w,sgn){return w.map((t,i)=>t+sigma*(mode==="random"?2*rng()-1:sgn*(i/(w.length-1))**1.7));}
  const n=sub(rec(noisy(p.wall[0],1)),rec(noisy(m.wall[0],-1)),eps),r=residual(n);
  const ratio=Math.max(...r.map((v,i)=>Math.abs(v-res[i])))/((2+Math.abs(T))*sigma/eps);
  maxNoiseRatio=Math.max(maxNoiseRatio,ratio);if(ratio>1.000001)throw Error("noise bound");
 }
 if(j<4)rows.push({eps,j,early:rms(z.slice(0,12)),late:rms(z.slice(-12)),recurrence:rms(res)});
}
if(maxerr>1e-9||drift>1e-12)throw Error("physical check");
const r=rows.filter(x=>x.eps===1e-7);
if(!(r[0].recurrence>.01&&r[1].recurrence<1e-5&&r[2].recurrence<1e-5&&r[0].late>3*r[0].early))throw Error("observable check "+JSON.stringify(r));
return {a,T,N,rows,maxerr,drift,count,trajectories:80,noiseControls:80,maxNoiseRatio};
}
console.log(JSON.stringify(experiment(),null,2));
```

Manager handoff: stationary wall timestamps recover both collision time and impact location under the ideal model, and the second-order residual distinguishes visible secular tangent response from the geometry-only null at a common eigenangle. This is an observable calibration of M40, not discovery of a new fundamental law. M40 itself remains provisional pending independent audit; X44 relies on its stated tangent polynomial for interpretation, not a new independent symbolic proof. Finite-width pulses, transmission, synchronization across walls, calibrated detector latency, nonlinear finite-amplitude behavior, alternative beating models and CI remain untested. Scoped exact timing identity and numerical check CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. No broad falsification, no claim RH solved, no changes to board, schedules, old records, protected workflows or Cathedral gates. RESUME HERE: follow next distinct manager observable assignment; do not repeat piston sweeps. No routine notification.
