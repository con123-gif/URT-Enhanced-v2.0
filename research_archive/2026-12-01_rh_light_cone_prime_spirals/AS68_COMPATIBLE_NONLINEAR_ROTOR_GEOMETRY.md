# AS68 — compatible nonlinear rotor geometry versus logarithmic spectral anomaly (2026-12-04)

Manager handoff: AS67 7b365cf33a1bfb59123cb1dcb96177291529d9d4 showed logarithmic softness is order dependent; its next question was autonomous local nonlinear dynamics. Read that commit, root AGENTS, excerpts of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL and manager BOARD through M63; the full historical archive and independent CI were not inspected. Distinct from affine expansion and prime-cone tests. User's separate physics directive takes precedence over Cathedral queue. No changes to protected files, schedule or shared board.

Hypothesis: reciprocal lever ratios may arise from local orientation compatibility, rather than independently assigned random links; test whether that suffices for a nontrivial logarithmic resonance hierarchy. Choose N unit masses q and N unit-inertia rotors theta, a bounded log-geometric coordinate y_i=A sin(theta_i), A=.8 (dimensionless chosen, not derived). x_0=0; x_i=y_i-y_(i-1) for i>=1. e_i=exp(x_i/2)q_i-exp(-x_i/2)q_(i-1) (q_-1=0). H=sum(v²+p²+e²)/2+sum(1-cos theta_i)+J sum(1-cos(theta_i-theta_(i-1))). All terms dimensionless using displacement sqrt(E0/k), time sqrt(m/k), rotor inertia chosen such that I=E0*m/k; arbitrary scales. Hamiltonian reciprocal forces q''=-dH/dq, theta''=-dH/dtheta. Additional dissipative runs theta'' has -gamma p; heat ledger Qdot=gamma sum p²; no drive. This is a specified bounded geometry, not an emergent choice of constitutive law. No primes, zeta, desired frequencies or golden angle in model.

Exact restricted obstruction: let D be the clean lower bidiagonal matrix (diagonal 1, subdiagonal -1), Q the instantaneous elastic constraint. Set y_-1=y_0. Then Q=diag(exp(-(y_i+y_(i-1))/2)) D diag(exp(y_i)). Both diagonal factors have singular values between exp(-A) and exp(A). By min-max singular value inequalities, every ordered instantaneous q-only frequency satisfies exp(-2A)*omega_clean,j <= omega_j <= exp(2A)*omega_clean,j, for any rotor state, any J, any damping, even during nonlinear evolution. Clean min=2 sin(pi/(4N+2)). Hence fixed bounded compatible geometry cannot generate the anomalously small Dyson-type frequencies of AS67 (nor a gapped spectrum at large N) via this frozen q-only operator. In fact all low-mode counting functions are bracketed by rescaled clean counting functions, ruling out a logarithmic inverse-square integrated density as omega tends to zero in a thermodynamic limit with fixed A. Sum x=y_end-y_start bounded, not an autonomous selection of zero total, and ordering correlations are essential. Does not constrain full coupled nonlinear temporal spectrum, rotor tangent instability, time-dependent parametric response, other nonlocal or unbounded geometric models. No general RH obstruction.

Test: 212 static spectra, 24 matched compatible/shuffled pairs per N=33,129,513,2049 (shuffle identical x_1..x_end preserving total and histogram), four power-ratio controls per N, clean check. Use AS67 tridiagonal chiral inertia and log bisection, analytic homogeneous verification. 72 nonlinear trajectories (36 initial condition/coupling/damping combinations at two steps), 216 instantaneous elastic spectral snapshots, conservative energy or heat-ledger accounting. Initial q pulse v0=1, randomized rotor angles/velocities, J=0,.35,1; gamma=0,.4. The first longer T=20, h=.02/.01 run failed the end-snapshot refinement assertion; no results from that attempt used. Reduced horizon T=8 and refined h=.01/.005, final assertions executed. No inference about long-time relaxation or actual frequency response from snapshots. To physically test, build calibrated local variable-ratio links controlled by adjacent bounded orientations, freeze configurations and measure the lowest mechanical resonance across length, then shuffle the same link ratios. Compare driven full coupled dynamics separately, measure rotor energy/damping, check mechanical feasibility. No experimental apparatus claimed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact frozen-spectrum bound; no independently generated arithmetic frequency observed or claimed. This is a narrow model restriction, not a substantial fundamental discovery.

Next: allow independent conserved local strain/link variables with compatibility defects and a reciprocal transport law, without fixing their sum or mean, and test whether a genuine stationary or microcanonical critical regime emerges beyond the bounded-gauge obstruction. Preserve AS67, P1/G1 OPEN.

## Reproduce
Save JS below as as68.js; run node as68.js > as68.json. No dependencies. All trials reproducible from seed. Executed inside tool JS.
~~~js
function experiment(){
 const rng=(()=>{let x=681204;return()=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return x/4294967296}})();
 const A=.8, sizes=[33,129,513,2049], rows=[], pulses=[];
 function minfreq(x){
   const n=x.length,a=x.map(t=>Math.exp(t/2)),b=x.map(t=>Math.exp(-t/2));
   function count(w){let d=-w,neg=1;for(let j=1;j<2*n;j++){let t=j%2?a[(j-1)/2]:b[j/2];if(Math.abs(d)<1e-290)d=-1e-290;d=-w-t*t/d;if(d<0)neg++}return neg-n}
   let s=0,m=0,lp=0;for(let i=0;i<n;i++){s+=x[i];lp=Math.max(lp,s-x[i]/2);m=Math.max(m,lp-s)}
   let lo=-m-Math.log(n)-1,hi=-m+1;
   if(count(Math.exp(lo))!==0||count(Math.exp(hi))<1)throw Error("bracket");
   for(let j=0;j<50;j++){let mid=(lo+hi)/2;if(count(Math.exp(mid))>=1)hi=mid;else lo=mid}
   const w=Math.exp((hi+lo)/2),w0=2*Math.sin(Math.PI/(4*n+2));
   return {w,ratio:w/w0,logM:m,sum:s,counts:[.1,.03,.01,.003,.001].map(count)};
 }
 function dif(y){return y.map((v,i)=>i?v-y[i-1]:0)}
 function shuffle(x){x=x.slice();for(let i=x.length-1;i>1;i--){let j=1+Math.floor(rng()*i);[x[i],x[j]]=[x[j],x[i]]}return x}
 function bound(z){if(z.ratio<Math.exp(-2*A)-1e-9||z.ratio>Math.exp(2*A)+1e-9||Math.abs(z.sum)>2*A+1e-9)throw Error("compatible bound")}
 for(const n of sizes){
  for(let rep=0;rep<24;rep++){let y=Array.from({length:n},()=>A*Math.sin(2*Math.PI*rng())),x=dif(y),z=minfreq(x);bound(z);rows.push({n,kind:"compatible",rep,...z});rows.push({n,kind:"shuffled",rep,...minfreq(shuffle(x))})}
  for(const c of [-2,-1,1,2])rows.push({n,kind:"power"+c,...minfreq(Array.from({length:n},(_,i)=>i?c*Math.log((i+1)/i):0))});
  const z=minfreq(Array(n).fill(0));if(Math.abs(z.ratio-1)>1e-9)throw Error("clean");rows.push({n,kind:"clean",...z});
 }
 function dynamics(init,J,gamma,h){
  const n=init.theta.length,theta=Float64Array.from(init.theta),p=Float64Array.from(init.p),q=new Float64Array(n),v=new Float64Array(n),f=new Float64Array(n),g=new Float64Array(n),e=new Float64Array(n),a=new Float64Array(n),b=new Float64Array(n),r=new Float64Array(n),y=new Float64Array(n),T=8,steps=Math.round(T/h);v[0]=1;
  function forces(){for(let i=0;i<n;i++)y[i]=A*Math.sin(theta[i]);for(let i=0;i<n;i++){let x=i?y[i]-y[i-1]:0;a[i]=Math.exp(x/2);b[i]=Math.exp(-x/2);e[i]=a[i]*q[i]-(i?b[i]*q[i-1]:0);r[i]=i?e[i]*(a[i]*q[i]+b[i]*q[i-1])/2:0}
   for(let i=0;i<n;i++){f[i]=-a[i]*e[i]+(i+1<n?b[i+1]*e[i+1]:0);g[i]=-Math.sin(theta[i])-A*Math.cos(theta[i])*(r[i]-(i+1<n?r[i+1]:0));if(i)g[i]-=J*Math.sin(theta[i]-theta[i-1]);if(i+1<n)g[i]-=J*Math.sin(theta[i]-theta[i+1])}}
  function energy(){let E=0,Eq=0;for(let i=0;i<n;i++){Eq+=(v[i]*v[i]+e[i]*e[i])/2;E+=p[i]*p[i]/2+1-Math.cos(theta[i])+(i?J*(1-Math.cos(theta[i]-theta[i-1])):0)}return [E+Eq,Eq]}
  function damp(){let d=Math.exp(-gamma*h/2),Q=0;for(let i=0;i<n;i++){Q+=p[i]*p[i]*(1-d*d)/2;p[i]*=d}return Q}
  forces();const E0=energy()[0],snap=[];let heat=0,err=0;
  function snapshot(t){let z=minfreq(dif(Array.from(y)));bound(z);snap.push({t,...z,Eq:energy()[1],rotorEnergy:energy()[0]-energy()[1],heat})}
  snapshot(0);
  for(let k=1;k<=steps;k++){heat+=damp();for(let i=0;i<n;i++){p[i]+=h*g[i]/2;v[i]+=h*f[i]/2;theta[i]+=h*p[i];q[i]+=h*v[i]}forces();for(let i=0;i<n;i++){p[i]+=h*g[i]/2;v[i]+=h*f[i]/2}heat+=damp();err=Math.max(err,Math.abs(energy()[0]+heat-E0)/E0);if(k===steps/2||k===steps)snapshot(k*h)}
  return {J,gamma,h,E0,err,heat,snap}
 }
 for(const n of [33,129])for(let rep=0;rep<3;rep++){let init={theta:Array.from({length:n},()=>2*Math.PI*(rng()-.5)),p:Array.from({length:n},()=>rng()-.5)};for(const J of [0,.35,1])for(const gamma of [0,.4]){let coarse=dynamics(init,J,gamma,.01),fine=dynamics(init,J,gamma,.005);if(fine.err>2e-4||Math.abs(coarse.snap[2].ratio-fine.snap[2].ratio)>0.02)throw Error("dynamics refinement "+JSON.stringify({n,rep,J,gamma,err:fine.err,ratioDiff:Math.abs(coarse.snap[2].ratio-fine.snap[2].ratio)}));pulses.push({n,rep,J,gamma,coarse,fine})}}
 const summaries=[];for(const n of sizes)for(const kind of ["compatible","shuffled","power-2","power-1","power1","power2","clean"]){let rs=rows.filter(z=>z.n===n&&z.kind===kind),rr=rs.map(z=>z.ratio);summaries.push({n,kind,min:Math.min(...rr),max:Math.max(...rr),geo:Math.exp(rr.reduce((s,z)=>s+Math.log(z),0)/rr.length),maxLogM:Math.max(...rs.map(z=>z.logM)),meanCount:rs[0].counts.map((_,i)=>rs.reduce((s,z)=>s+z.counts[i],0)/rs.length)})}
 return {A,rows,pulses,summaries}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed summary
~~~json
{
  "spectra": 212,
  "trajectories": 72,
  "snapshotSpectra": 216,
  "summary": [
    {
      "n": 33,
      "kind": "compatible",
      "min": 0.5059742208809092,
      "max": 0.8435398326092116,
      "geo": 0.638006045777623,
      "maxLogM": 1.599951922163291,
      "meanCount": [
        1.6666666666666667,
        0.625,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "shuffled",
      "min": 0.0017476590240496604,
      "max": 0.5962385930394943,
      "geo": 0.1341383427797377,
      "maxLogM": 8.737347218112617,
      "meanCount": [
        1.9583333333333333,
        1.0833333333333333,
        0.625,
        0.16666666666666666,
        0.125
      ]
    },
    {
      "n": 33,
      "kind": "power-2",
      "min": 0.0064674285834366435,
      "max": 0.0064674285834366435,
      "geo": 0.0064674285834366435,
      "maxLogM": 6.99301512293296,
      "meanCount": [
        1,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 33,
      "kind": "power-1",
      "min": 0.1365758833950495,
      "max": 0.1365758833950495,
      "geo": 0.13657588339504947,
      "maxLogM": 3.49650756146648,
      "meanCount": [
        1,
        1,
        1,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power1",
      "min": 2.001421586125932,
      "max": 2.001421586125932,
      "geo": 2.001421586125932,
      "maxLogM": 0,
      "meanCount": [
        1,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power2",
      "min": 2.863247039867575,
      "max": 2.863247039867575,
      "geo": 2.8632470398675753,
      "maxLogM": 0,
      "meanCount": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "clean",
      "min": 1.0000000000000009,
      "max": 1.0000000000000009,
      "geo": 1.0000000000000009,
      "maxLogM": 0,
      "meanCount": [
        1,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "compatible",
      "min": 0.5821741454702722,
      "max": 0.7174189922070303,
      "geo": 0.6422384309278657,
      "maxLogM": 1.598667092730632,
      "meanCount": [
        6.333333333333333,
        2,
        1,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "shuffled",
      "min": 0.0000048998754821389855,
      "max": 0.11008551466575134,
      "geo": 0.002385828919915672,
      "maxLogM": 15.611484814449039,
      "meanCount": [
        6.583333333333333,
        3.4166666666666665,
        2.2916666666666665,
        1.7083333333333333,
        1.2916666666666667
      ]
    },
    {
      "n": 129,
      "kind": "power-2",
      "min": 0.000850552961044656,
      "max": 0.000850552961044656,
      "geo": 0.0008505529610446562,
      "maxLogM": 9.719624808723337,
      "meanCount": [
        4,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 129,
      "kind": "power-1",
      "min": 0.0687557698023044,
      "max": 0.0687557698023044,
      "geo": 0.0687557698023044,
      "maxLogM": 4.859812404361668,
      "meanCount": [
        4,
        1,
        1,
        1,
        1
      ]
    },
    {
      "n": 129,
      "kind": "power1",
      "min": 2.000121290125154,
      "max": 2.000121290125154,
      "geo": 2.000121290125154,
      "maxLogM": 0,
      "meanCount": [
        4,
        1,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "power2",
      "min": 2.8607714678194798,
      "max": 2.8607714678194798,
      "geo": 2.8607714678194798,
      "maxLogM": 0,
      "meanCount": [
        3,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "clean",
      "min": 1.0000000000000007,
      "max": 1.0000000000000007,
      "geo": 1.0000000000000007,
      "maxLogM": 0,
      "meanCount": [
        4,
        1,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "compatible",
      "min": 0.6032459950926653,
      "max": 0.7123218818329219,
      "geo": 0.6469333550973448,
      "maxLogM": 1.5999846445836483,
      "meanCount": [
        25.166666666666668,
        7.416666666666667,
        2.5833333333333335,
        1,
        0
      ]
    },
    {
      "n": 513,
      "kind": "shuffled",
      "min": 5.61139912854933e-11,
      "max": 0.00015031338915114052,
      "geo": 1.614491632945483e-7,
      "maxLogM": 28.434364633629027,
      "meanCount": [
        23.791666666666668,
        12.375,
        8,
        5.041666666666667,
        3.5416666666666665
      ]
    },
    {
      "n": 513,
      "kind": "power-2",
      "min": 0.0001077166041569319,
      "max": 0.0001077166041569319,
      "geo": 0.00010771660415693181,
      "maxLogM": 12.480551690341516,
      "meanCount": [
        16,
        4,
        1,
        1,
        1
      ]
    },
    {
      "n": 513,
      "kind": "power-1",
      "min": 0.034437903075545055,
      "max": 0.034437903075545055,
      "geo": 0.034437903075545055,
      "maxLogM": 6.240275845170758,
      "meanCount": [
        16,
        5,
        2,
        1,
        1
      ]
    },
    {
      "n": 513,
      "kind": "power1",
      "min": 2.0000081469196935,
      "max": 2.0000081469196935,
      "geo": 2.0000081469196935,
      "maxLogM": 0,
      "meanCount": [
        16,
        4,
        1,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "power2",
      "min": 2.860604639176307,
      "max": 2.860604639176307,
      "geo": 2.8606046391763065,
      "maxLogM": 0,
      "meanCount": [
        15,
        4,
        1,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "clean",
      "min": 0.999999999999999,
      "max": 0.999999999999999,
      "geo": 0.999999999999999,
      "maxLogM": 0,
      "meanCount": [
        16,
        5,
        2,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "compatible",
      "min": 0.627816808630461,
      "max": 0.6667953958151596,
      "geo": 0.649959773276949,
      "maxLogM": 1.59989682993315,
      "meanCount": [
        99.79166666666667,
        30.291666666666668,
        10,
        3,
        1
      ]
    },
    {
      "n": 2049,
      "kind": "shuffled",
      "min": 3.05842832138016e-28,
      "max": 4.287722737862525e-9,
      "geo": 2.9023510337956825e-15,
      "maxLogM": 69.2345440256316,
      "meanCount": [
        96.45833333333333,
        49,
        29.916666666666668,
        18.916666666666668,
        14.375
      ]
    },
    {
      "n": 2049,
      "kind": "power-2",
      "min": 0.000013508920258077051,
      "max": 0.000013508920258077051,
      "geo": 0.00001350892025807706,
      "maxLogM": 15.250214296477813,
      "meanCount": [
        65,
        19,
        6,
        2,
        1
      ]
    },
    {
      "n": 2049,
      "kind": "power-1",
      "min": 0.01722650537062829,
      "max": 0.01722650537062829,
      "geo": 0.017226505370628288,
      "maxLogM": 7.625107148238906,
      "meanCount": [
        65,
        20,
        7,
        2,
        1
      ]
    },
    {
      "n": 2049,
      "kind": "power1",
      "min": 2.0000005182826404,
      "max": 2.0000005182826404,
      "geo": 2.0000005182826404,
      "maxLogM": 0,
      "meanCount": [
        65,
        19,
        6,
        1,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "power2",
      "min": 2.860594017676777,
      "max": 2.860594017676777,
      "geo": 2.8605940176767763,
      "maxLogM": 0,
      "meanCount": [
        64,
        19,
        6,
        1,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "clean",
      "min": 0.999999999999995,
      "max": 0.999999999999995,
      "geo": 0.999999999999995,
      "maxLogM": 0,
      "meanCount": [
        65,
        20,
        7,
        2,
        1
      ]
    }
  ],
  "maxError": 0.000008660491505223276,
  "maxRefine": 0.0000355439961899906,
  "damped": [
    {
      "n": 33,
      "J": 0,
      "initial": 0.7919797915050552,
      "final": 0.984191605495368,
      "heat": 0.9235021266452118
    },
    {
      "n": 33,
      "J": 0.35,
      "initial": 0.7919797915050552,
      "final": 1.0107554694408523,
      "heat": 0.9117970991943439
    },
    {
      "n": 33,
      "J": 1,
      "initial": 0.7919797915050552,
      "final": 1.0250499706363967,
      "heat": 0.9262205772684109
    },
    {
      "n": 33,
      "J": 0,
      "initial": 0.7152520380294398,
      "final": 0.9361160196059025,
      "heat": 0.9142813166586184
    },
    {
      "n": 33,
      "J": 0.35,
      "initial": 0.7152520380294398,
      "final": 0.8928055744037704,
      "heat": 0.9107772558924937
    },
    {
      "n": 33,
      "J": 1,
      "initial": 0.7152520380294398,
      "final": 1.03763163340511,
      "heat": 0.9068949206453336
    },
    {
      "n": 33,
      "J": 0,
      "initial": 0.6760014423631668,
      "final": 0.926578788252648,
      "heat": 0.9187719003907872
    },
    {
      "n": 33,
      "J": 0.35,
      "initial": 0.6760014423631668,
      "final": 0.9217436343058208,
      "heat": 0.9132582173413706
    },
    {
      "n": 33,
      "J": 1,
      "initial": 0.6760014423631668,
      "final": 0.8721680216737765,
      "heat": 0.9071558550244586
    },
    {
      "n": 129,
      "J": 0,
      "initial": 0.6360791117542358,
      "final": 0.8977594357203487,
      "heat": 0.9129790914004575
    },
    {
      "n": 129,
      "J": 0.35,
      "initial": 0.6360791117542358,
      "final": 0.9483267092853224,
      "heat": 0.9064572614792785
    },
    {
      "n": 129,
      "J": 1,
      "initial": 0.6360791117542358,
      "final": 0.9020033525418663,
      "heat": 0.9155029403036208
    },
    {
      "n": 129,
      "J": 0,
      "initial": 0.6404369396916926,
      "final": 0.9283557418701094,
      "heat": 0.9297322243393131
    },
    {
      "n": 129,
      "J": 0.35,
      "initial": 0.6404369396916926,
      "final": 0.9409855360373621,
      "heat": 0.9256581455885435
    },
    {
      "n": 129,
      "J": 1,
      "initial": 0.6404369396916926,
      "final": 0.9174061179998169,
      "heat": 0.9258673850905633
    },
    {
      "n": 129,
      "J": 0,
      "initial": 0.5775782464016813,
      "final": 0.9226129635451642,
      "heat": 0.9161871534685643
    },
    {
      "n": 129,
      "J": 0.35,
      "initial": 0.5775782464016813,
      "final": 0.943088660421386,
      "heat": 0.9192768377801266
    },
    {
      "n": 129,
      "J": 1,
      "initial": 0.5775782464016813,
      "final": 0.9383280265708837,
      "heat": 0.9303291554067548
    }
  ]
}
~~~
