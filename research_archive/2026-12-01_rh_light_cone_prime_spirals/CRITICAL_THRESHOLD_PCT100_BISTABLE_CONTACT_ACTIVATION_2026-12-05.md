# PCT100 — autonomous bistable contacts: local barrier crossing versus energy density
2026-12-05. Scoped analytic restriction and executed simulation, PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. Manager handoff; no notification recommended. Prior PCT99 commit 7f2bb9424ee7b610cd0179b0e70f75b143e82cdd retrieved in full relevant opening; rank-one fixed-cluster infrared restriction, not topology-changing. Read root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD (864e0123), CRITICAL_THRESHOLD, directory listing, PCE32/33 (adaptive hopping/minimum and small-signal spectrum), AS68 (bounded compatible rotor ratios), PG100 (static compact topological release). These are distinct from local bistable barrier activation, but directory listing and full auxiliary archives are not exhaustive. CI summary run 47574588755 predates work and is unrelated. No prior work altered, no schedule or gate changes. No literature novelty asserted.

Hypothesis: reciprocal waves may autonomously switch local contacts and generate a broad hierarchy of activation/return times at finite energy density without encoding any target spectrum. Test a ring of unit masses and independent unit-inertia internal contact coordinates. Dimensionless Hamiltonian H=sum_i [p_i^2/2+v_i^2/2+B_i(x_i^2-1)^2+(1+a tanh x_i)(q_{i+1}-q_i)^2/2]. Use energy unit E0, displacement sqrt(E0/k0), time sqrt(m/k0), internal coordinate scale such that inertia E0*m/k0. B_i positive, a=.8 or 0; all material values and initial distributions investigator-selected. Positive spring stiffness, no external drive. Internal x is continuous; the two states are weak/strong stiffness, not literal deletion or rewiring, no topology invariant asserted. Exact Hamiltonian conserves total energy and total wave momentum; contact force includes reciprocal derivative of elastic energy. Initial x=-1, q=0, randomized zero-mean wave momenta rescaled to total E=Ne, or energy in contacts only for decoupled controls.

Exact prediction: any first switch between wells must cross x_i=0, so requires total energy at least B_i. At any instant the number of contacts with |x|<epsilon obeys sum of their B_i <= H/(1-epsilon^2)^2 since all terms nonnegative. This restricts simultaneous activation independently of time-step or wave statistics, but no positive energy-density threshold follows in the thermodynamic limit because H is extensive. For a=0, the wave and contact sectors decouple and each contact energy is independently conserved, so a wave-only preparation never switches even at arbitrarily high energy density; with contact-only energy each site whose v_i^2/2>B_i can cross the barrier without wave mediation. Wave coupling force always favors soft x; starting in soft well requires energy exchange, not static strain pushing directly toward strong well. Fixed barrier and nonlinear energy redistribution are conventional physical ingredients, not arithmetic. Compare uniform B, normalized randomized B, generic power-law quantile B shuffled in space, locked and decoupled controls, sizes and steps. A switch counted by alternating crossing +.5/- .5, avoiding zero recrossings. Measure first-active sites, total switches, late-time contact energy fraction, positive-state occupation, empirical completed waiting intervals and max simultaneous near-saddle count. No claim of stationary waiting distribution from censored finite intervals. No primes, zeta modes or 1/2 critical target used. No physical damping imposed; contact energy exchange is not dissipation.

Executed in V8, 46 trajectories including controls/refinements; all programmed assertions passed. Energy ledger sampled every .2 natural units, not interval certified; conservation of momentum checked at same points. The exact saddle bound is checked against observed maximum near-saddle count and sampled energy error. Short step refinements only; chaotic long-time event trajectories not convergence-certified. The wave-only decoupled and locked controls should have zero switching; contact-only controls are a different initial energy allocation (same total). No independent CI replay or laboratory experiment. No direct logarithmic spectrum measurement; activation statistics only, and no claim of prime emergence. No fundamental discovery: model dependence and finite censored observation prevent attributing activation to universal arithmetic selection. Next: if wave-driven switches are appreciable, test longer ensemble stationarity and compare waiting-time survival against matched barrier/energy nulls; otherwise change to a distinct reciprocal contact architecture instead of parameter fitting. Manager should audit significance independently.

## Summary
```json
{
  "n": 46,
  "maxErr": 0.0009430402892318669,
  "maxP": 1.0402789740737717e-13,
  "groups": [
    {
      "kind": "uniform",
      "e": 0.01,
      "switches": [
        0,
        0,
        0
      ],
      "first": [
        0,
        0,
        0
      ],
      "geo": [
        0.0014353469994804562,
        0.0009368406829080313,
        0.0015789607686809116
      ],
      "q50": [
        null,
        null,
        null
      ]
    },
    {
      "kind": "uniform",
      "e": 0.05,
      "switches": [
        0,
        0,
        0
      ],
      "first": [
        0,
        0,
        0
      ],
      "geo": [
        0.006850368120828597,
        0.004552694415589765,
        0.0075944769536402616
      ],
      "q50": [
        null,
        null,
        null
      ]
    },
    {
      "kind": "uniform",
      "e": 0.3,
      "switches": [
        0,
        0,
        4
      ],
      "first": [
        0,
        0,
        1
      ],
      "geo": [
        0.05698852523481689,
        0.04501559375426702,
        0.11703481128510276
      ],
      "q50": [
        null,
        null,
        2.8400000000000034
      ]
    },
    {
      "kind": "uniform",
      "e": 1.2,
      "switches": [
        122,
        73,
        118
      ],
      "first": [
        8,
        6,
        11
      ],
      "geo": [
        0.3041034227479178,
        0.20954035784539346,
        0.297322106253164
      ],
      "q50": [
        2.280000000000001,
        2.539999999999992,
        2.0600000000000023
      ]
    },
    {
      "kind": "power",
      "e": 0.05,
      "switches": [
        0,
        0
      ],
      "first": [
        0,
        0
      ],
      "geo": [
        0.22878051950449715,
        0.1604479599143543
      ],
      "q50": [
        null,
        null
      ]
    },
    {
      "kind": "power",
      "e": 0.3,
      "switches": [
        13,
        42
      ],
      "first": [
        3,
        6
      ],
      "geo": [
        0.2780698784510431,
        0.36121874208356836
      ],
      "q50": [
        4.400000000000006,
        3.5799999999999983
      ]
    },
    {
      "kind": "power",
      "e": 1.2,
      "switches": [
        258,
        235
      ],
      "first": [
        23,
        20
      ],
      "geo": [
        0.3688248090236799,
        0.3004642577703882
      ],
      "q50": [
        2.799999999999997,
        2.5799999999999983
      ]
    },
    {
      "kind": "random",
      "e": 0.05,
      "switches": [
        0,
        0
      ],
      "first": [
        0,
        0
      ],
      "geo": [
        0.18444916317175186,
        0.08892568911179392
      ],
      "q50": [
        null,
        null
      ]
    },
    {
      "kind": "random",
      "e": 0.3,
      "switches": [
        43,
        3
      ],
      "first": [
        4,
        2
      ],
      "geo": [
        0.2580839449877615,
        0.16666288005192076
      ],
      "q50": [
        3.3799999999999955,
        4.079999999999998
      ]
    },
    {
      "kind": "random",
      "e": 1.2,
      "switches": [
        247,
        121
      ],
      "first": [
        18,
        13
      ],
      "geo": [
        0.33131321783680123,
        0.23076918921806888
      ],
      "q50": [
        2.4000000000000057,
        2.9399999999999977
      ]
    }
  ],
  "controls": [
    {
      "e": 0.3,
      "seed": 100,
      "locked": true,
      "coupling": 0.8,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 0.3,
      "seed": 100,
      "locked": false,
      "coupling": 0,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 0.3,
      "seed": 100,
      "locked": false,
      "coupling": 0,
      "partition": 1,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 0.3,
      "seed": 201,
      "locked": true,
      "coupling": 0.8,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 0.3,
      "seed": 201,
      "locked": false,
      "coupling": 0,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 0.3,
      "seed": 201,
      "locked": false,
      "coupling": 0,
      "partition": 1,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 1.2,
      "seed": 100,
      "locked": true,
      "coupling": 0.8,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 1.2,
      "seed": 100,
      "locked": false,
      "coupling": 0,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 1.2,
      "seed": 100,
      "locked": false,
      "coupling": 0,
      "partition": 1,
      "total": 1291,
      "firstCount": 22
    },
    {
      "e": 1.2,
      "seed": 201,
      "locked": true,
      "coupling": 0.8,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 1.2,
      "seed": 201,
      "locked": false,
      "coupling": 0,
      "partition": 0,
      "total": 0,
      "firstCount": 0
    },
    {
      "e": 1.2,
      "seed": 201,
      "locked": false,
      "coupling": 0,
      "partition": 1,
      "total": 1414,
      "firstCount": 25
    }
  ],
  "refinement": [
    {
      "e": 0.3,
      "dt": 0.02,
      "maxErr": 0.00008135005084046003,
      "maxGeo": 0.0446167391282397,
      "total": 0
    },
    {
      "e": 0.3,
      "dt": 0.01,
      "maxErr": 0.000020335492501515835,
      "maxGeo": 0.04462707480227086,
      "total": 0
    },
    {
      "e": 0.3,
      "dt": 0.005,
      "maxErr": 0.000005083746900730941,
      "maxGeo": 0.04462965265487028,
      "total": 0
    },
    {
      "e": 1.2,
      "dt": 0.02,
      "maxErr": 0.0000818869171458224,
      "maxGeo": 0.0790907308204149,
      "total": 0
    },
    {
      "e": 1.2,
      "dt": 0.01,
      "maxErr": 0.000020467953181594705,
      "maxGeo": 0.0790676339742019,
      "total": 0
    },
    {
      "e": 1.2,
      "dt": 0.005,
      "maxErr": 0.000005116752376860884,
      "maxGeo": 0.07906185475821033,
      "total": 0
    }
  ]
}
```
## Reproduction (executed)
```javascript
function experiment(){
  const rows=[];
  function run({N=48,e=.3,seed=1,kind="uniform",coupling=.8,partition=0,dt=.02,T=120,locked=false}){
    let z=seed>>>0;
    function rnd(){z=(Math.imul(1664525,z)+1013904223)>>>0;return (z+.5)/4294967296}
    const arr=()=>new Float64Array(N),q=arr(),p=arr(),x=arr(),v=arr(),B=arr(),f=arr(),g=arr();
    let state=new Int8Array(N),first=arr(),last=arr(),switches=new Int32Array(N),intervals=[];
    first.fill(-1);last.fill(-1);x.fill(-1);state.fill(-1);
    for(let i=0;i<N;i++)B[i]=kind==="uniform"?1:kind==="power"?.35+1.3*((i+.5)/N)**2:.35+1.3*rnd();
    if(kind!=="uniform"){let avg=B.reduce((a,b)=>a+b,0)/N;for(let i=0;i<N;i++)B[i]/=avg}
    if(kind==="power"){for(let i=N-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[B[i],B[j]]=[B[j],B[i]]}}
    for(let i=0;i<N;i++){p[i]=rnd()*2-1;v[i]=rnd()*2-1}
    const mean=p.reduce((a,b)=>a+b,0)/N;for(let i=0;i<N;i++)p[i]-=mean;
    function setE(a,E){let ss=a.reduce((s,b)=>s+b*b,0);let c=Math.sqrt(2*E/ss);for(let i=0;i<N;i++)a[i]*=c}
    setE(p,N*e*(1-partition));setE(v,N*e*partition);
    function calc(force){
      let wave=0,geo=0;
      if(force){f.fill(0);g.fill(0)}
      for(let i=0;i<N;i++){
        let j=(i+1)%N,d=q[j]-q[i],t=Math.tanh(x[i]),k=1+coupling*t,xx=x[i]*x[i]-1;
        wave+=.5*(p[i]*p[i]+k*d*d);
        geo+=.5*v[i]*v[i]+B[i]*xx*xx;
        if(force){f[i]+=k*d;f[j]-=k*d;g[i]=-4*B[i]*x[i]*xx-.5*coupling*(1-t*t)*d*d;}
      }
      return [wave,geo]
    }
    const E0=N*e, P0=p.reduce((a,b)=>a+b,0);
    calc(true);let maxErr=0,maxP=0,maxGeo=0,geoMean=0,positiveMean=0,ns=0,maxSaddle=0,firstCount=0;
    let nb=Math.round(T/dt), samples=[];
    for(let n=1;n<=nb;n++){
      for(let i=0;i<N;i++){p[i]+=.5*dt*f[i];q[i]+=dt*p[i];if(!locked){v[i]+=.5*dt*g[i];x[i]+=dt*v[i]}}
      calc(true);
      for(let i=0;i<N;i++){p[i]+=.5*dt*f[i];if(!locked)v[i]+=.5*dt*g[i]}
      let saddle=0,pos=0;
      for(let i=0;i<N;i++){
        if(Math.abs(x[i])<.1)saddle++;
        if(state[i]===-1&&x[i]>.5 || state[i]===1&&x[i]<-.5){
          state[i]*=-1;switches[i]++;
          if(first[i]<0){first[i]=n*dt;firstCount++}else intervals.push(n*dt-last[i]);
          last[i]=n*dt
        }
        if(state[i]===1)pos++;
      }
      maxSaddle=Math.max(maxSaddle,saddle);
      if(n%Math.round(.2/dt)===0||n===nb){
        const [w,h]=calc(false);maxErr=Math.max(maxErr,Math.abs(w+h-E0)/E0);maxP=Math.max(maxP,Math.abs(p.reduce((a,b)=>a+b,0)-P0));maxGeo=Math.max(maxGeo,h/E0);
        if(n>nb/2){geoMean+=h/E0;positiveMean+=pos/N;ns++}
        if(n%Math.round(10/dt)===0)samples.push([n*dt,h/E0,pos/N,firstCount])
      }
    }
    const bmin=Math.min(...B),total=switches.reduce((a,b)=>a+b,0);
    if(E0<bmin&&total!==0)throw Error("sub-barrier switch");
    if(maxSaddle*bmin*(1-.01)**2>E0*(1+maxErr)+1e-7)throw Error("saddle energy");
    if(maxErr>.012||maxP>1e-9||locked&&total!==0)throw Error("conservation/locked control");
    intervals.sort((a,b)=>a-b);let quantile=f=>intervals.length?intervals[Math.floor(f*(intervals.length-1))]:null;
    return {N,e,seed,kind,coupling,partition,dt,T,locked,E0,bmin,maxErr,maxP,maxGeo,geoMean:geoMean/ns,positiveMean:positiveMean/ns,firstCount,total,maxSaddle,intervalCount:intervals.length,q10:quantile(.1),q50:quantile(.5),q90:quantile(.9),samples};
  }
  for(let e of [.01,.05,.3,1.2])for(let seed of [100,201,302])rows.push(run({e,seed}));
  for(let kind of ["power","random"])for(let e of [.05,.3,1.2])for(let seed of [100,201])rows.push(run({kind,e,seed}));
  for(let e of [.3,1.2])for(let seed of [100,201]){
    rows.push(run({e,seed,locked:true}));rows.push(run({e,seed,coupling:0}));rows.push(run({e,seed,partition:1,coupling:0}));
  }
  for(let N of [24,96])for(let e of [.3,1.2])rows.push(run({N,e,seed:100}));
  for(let e of [.3,1.2])for(let dt of [.02,.01,.005])rows.push(run({e,seed:100,dt,T:10}));
  return rows
}
console.log(JSON.stringify(experiment(),null,2));
```
## Full numerical receipt
```json
[
  {
    "N": 48,
    "e": 0.01,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 0.48,
    "bmin": 1,
    "maxErr": 0.00008504708122215414,
    "maxP": 5.925815393936773e-15,
    "maxGeo": 0.003346631756611371,
    "geoMean": 0.0014353469994804562,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0011220780618477224,
        0,
        0
      ],
      [
        20,
        0.001769362910680477,
        0,
        0
      ],
      [
        30,
        0.0010245646509409534,
        0,
        0
      ],
      [
        40,
        0.001734755315745508,
        0,
        0
      ],
      [
        50,
        0.0012152891419255668,
        0,
        0
      ],
      [
        60,
        0.0030983585544825717,
        0,
        0
      ],
      [
        70,
        0.0009805695217987216,
        0,
        0
      ],
      [
        80,
        0.0022104807649225558,
        0,
        0
      ],
      [
        90,
        0.0010966319169767344,
        0,
        0
      ],
      [
        100,
        0.0011149471816185971,
        0,
        0
      ],
      [
        110,
        0.0010057004638134557,
        0,
        0
      ],
      [
        120,
        0.0016024172302645174,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.01,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 0.48,
    "bmin": 1,
    "maxErr": 0.000058388520024025656,
    "maxP": 5.88418203051333e-15,
    "maxGeo": 0.002145453175396288,
    "geoMean": 0.0009368406829080313,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0006250666880542077,
        0,
        0
      ],
      [
        20,
        0.0013251925572744857,
        0,
        0
      ],
      [
        30,
        0.0005995308643916202,
        0,
        0
      ],
      [
        40,
        0.0011319761656526394,
        0,
        0
      ],
      [
        50,
        0.0005353248118492668,
        0,
        0
      ],
      [
        60,
        0.0013492067813283377,
        0,
        0
      ],
      [
        70,
        0.0007057723394375226,
        0,
        0
      ],
      [
        80,
        0.0011779540599099133,
        0,
        0
      ],
      [
        90,
        0.0006455961724497605,
        0,
        0
      ],
      [
        100,
        0.0009672142777924373,
        0,
        0
      ],
      [
        110,
        0.0007994806021288571,
        0,
        0
      ],
      [
        120,
        0.0014458853736145768,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.01,
    "seed": 302,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 0.48,
    "bmin": 1,
    "maxErr": 0.00007526887882009411,
    "maxP": 6.768891003261501e-15,
    "maxGeo": 0.004252259892466516,
    "geoMean": 0.0015789607686809116,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0015873853199816622,
        0,
        0
      ],
      [
        20,
        0.0015573046944846668,
        0,
        0
      ],
      [
        30,
        0.001000951088363088,
        0,
        0
      ],
      [
        40,
        0.0014506978823602672,
        0,
        0
      ],
      [
        50,
        0.0009790365225043382,
        0,
        0
      ],
      [
        60,
        0.0025049529546006663,
        0,
        0
      ],
      [
        70,
        0.0011110927173542012,
        0,
        0
      ],
      [
        80,
        0.00214771604549349,
        0,
        0
      ],
      [
        90,
        0.0005170243474742078,
        0,
        0
      ],
      [
        100,
        0.002635213890135683,
        0,
        0
      ],
      [
        110,
        0.0011037499040898694,
        0,
        0
      ],
      [
        120,
        0.002590319336272628,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 1,
    "maxErr": 0.0000843499763319988,
    "maxP": 9.658940314238862e-15,
    "maxGeo": 0.013614737695944078,
    "geoMean": 0.006850368120828597,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.003595924186268406,
        0,
        0
      ],
      [
        20,
        0.008449485471352314,
        0,
        0
      ],
      [
        30,
        0.004081409055557497,
        0,
        0
      ],
      [
        40,
        0.007090216487391399,
        0,
        0
      ],
      [
        50,
        0.006844927037609528,
        0,
        0
      ],
      [
        60,
        0.009798812055773687,
        0,
        0
      ],
      [
        70,
        0.006982148305866203,
        0,
        0
      ],
      [
        80,
        0.005268941197543343,
        0,
        0
      ],
      [
        90,
        0.008263823418389655,
        0,
        0
      ],
      [
        100,
        0.006468674402062343,
        0,
        0
      ],
      [
        110,
        0.007437274371907699,
        0,
        0
      ],
      [
        120,
        0.00731118859742757,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 1,
    "maxErr": 0.00005803788167576169,
    "maxP": 1.1889794704345036e-14,
    "maxGeo": 0.010055323424242868,
    "geoMean": 0.004552694415589765,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0025633584744591932,
        0,
        0
      ],
      [
        20,
        0.006442033018663952,
        0,
        0
      ],
      [
        30,
        0.002967453679736505,
        0,
        0
      ],
      [
        40,
        0.003568122932673379,
        0,
        0
      ],
      [
        50,
        0.003341437445482541,
        0,
        0
      ],
      [
        60,
        0.006249846006707925,
        0,
        0
      ],
      [
        70,
        0.0040868594656461536,
        0,
        0
      ],
      [
        80,
        0.004763143040350651,
        0,
        0
      ],
      [
        90,
        0.005421661301821977,
        0,
        0
      ],
      [
        100,
        0.0029027917704508143,
        0,
        0
      ],
      [
        110,
        0.006167479008399072,
        0,
        0
      ],
      [
        120,
        0.0033051154720193055,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 302,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 1,
    "maxErr": 0.00007466533143910917,
    "maxP": 1.1435297153639112e-14,
    "maxGeo": 0.01834126279434566,
    "geoMean": 0.0075944769536402616,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0050318219872306745,
        0,
        0
      ],
      [
        20,
        0.009723631744212773,
        0,
        0
      ],
      [
        30,
        0.005583633511155975,
        0,
        0
      ],
      [
        40,
        0.007404396904559628,
        0,
        0
      ],
      [
        50,
        0.006827474236284111,
        0,
        0
      ],
      [
        60,
        0.01315970393279677,
        0,
        0
      ],
      [
        70,
        0.010452708476310935,
        0,
        0
      ],
      [
        80,
        0.006901854617784553,
        0,
        0
      ],
      [
        90,
        0.010053822189453002,
        0,
        0
      ],
      [
        100,
        0.0060536748149596685,
        0,
        0
      ],
      [
        110,
        0.012511855304934516,
        0,
        0
      ],
      [
        120,
        0.005881533861409138,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.00008135005084046003,
    "maxP": 5.945244296867713e-14,
    "maxGeo": 0.08402874451097264,
    "geoMean": 0.05698852523481689,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.017452687912071725,
        0,
        0
      ],
      [
        20,
        0.03768364331454184,
        0,
        0
      ],
      [
        30,
        0.039758799139361777,
        0,
        0
      ],
      [
        40,
        0.04255754892336156,
        0,
        0
      ],
      [
        50,
        0.03264919690285468,
        0,
        0
      ],
      [
        60,
        0.04498689291203592,
        0,
        0
      ],
      [
        70,
        0.039286880349148796,
        0,
        0
      ],
      [
        80,
        0.04535845779471222,
        0,
        0
      ],
      [
        90,
        0.05549492666263862,
        0,
        0
      ],
      [
        100,
        0.06944139047164483,
        0,
        0
      ],
      [
        110,
        0.07546778785206629,
        0,
        0
      ],
      [
        120,
        0.06720663114520387,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.000056294474465559384,
    "maxP": 2.298161660974074e-14,
    "maxGeo": 0.06389871857295347,
    "geoMean": 0.04501559375426702,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.016563724028952904,
        0,
        0
      ],
      [
        20,
        0.025472311252169366,
        0,
        0
      ],
      [
        30,
        0.031627108480878685,
        0,
        0
      ],
      [
        40,
        0.02296188003444631,
        0,
        0
      ],
      [
        50,
        0.038097200691595855,
        0,
        0
      ],
      [
        60,
        0.04544172478006705,
        0,
        0
      ],
      [
        70,
        0.03428018844879711,
        0,
        0
      ],
      [
        80,
        0.042988145002149,
        0,
        0
      ],
      [
        90,
        0.043412805105322326,
        0,
        0
      ],
      [
        100,
        0.056202615121352634,
        0,
        0
      ],
      [
        110,
        0.057856419336998616,
        0,
        0
      ],
      [
        120,
        0.04478306185669667,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 302,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.00009902776134847654,
    "maxP": 2.90878432451791e-14,
    "maxGeo": 0.16865699021583339,
    "geoMean": 0.11703481128510276,
    "positiveMean": 0.0019444444444444442,
    "firstCount": 1,
    "total": 4,
    "maxSaddle": 1,
    "intervalCount": 3,
    "q10": 2.6200000000000045,
    "q50": 2.8400000000000034,
    "q90": 2.8400000000000034,
    "samples": [
      [
        10,
        0.018416139572665836,
        0,
        0
      ],
      [
        20,
        0.03802368292126224,
        0,
        0
      ],
      [
        30,
        0.07360476132257625,
        0,
        0
      ],
      [
        40,
        0.06927372653443258,
        0,
        0
      ],
      [
        50,
        0.0884858887473422,
        0,
        0
      ],
      [
        60,
        0.0910471328722168,
        0,
        0
      ],
      [
        70,
        0.09337998802388386,
        0,
        0
      ],
      [
        80,
        0.1442954090083503,
        0.020833333333333332,
        1
      ],
      [
        90,
        0.14647228081396085,
        0,
        1
      ],
      [
        100,
        0.09920815373735836,
        0,
        1
      ],
      [
        110,
        0.11321244532293101,
        0,
        1
      ],
      [
        120,
        0.10273767279665998,
        0,
        1
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.00013028569260973042,
    "maxP": 5.684341886080802e-14,
    "maxGeo": 0.3698522575324383,
    "geoMean": 0.3041034227479178,
    "positiveMean": 0.05256944444444444,
    "firstCount": 8,
    "total": 122,
    "maxSaddle": 3,
    "intervalCount": 114,
    "q10": 1.6400000000000006,
    "q50": 2.280000000000001,
    "q90": 4.240000000000009,
    "samples": [
      [
        10,
        0.06653189135467255,
        0,
        0
      ],
      [
        20,
        0.11892514579710642,
        0,
        0
      ],
      [
        30,
        0.13501614528290135,
        0,
        0
      ],
      [
        40,
        0.1798001165873679,
        0,
        1
      ],
      [
        50,
        0.28204253315895955,
        0.041666666666666664,
        4
      ],
      [
        60,
        0.2890092984542279,
        0.08333333333333333,
        4
      ],
      [
        70,
        0.25826227596647544,
        0.020833333333333332,
        4
      ],
      [
        80,
        0.28901203412500476,
        0.020833333333333332,
        5
      ],
      [
        90,
        0.3240194374225088,
        0.0625,
        6
      ],
      [
        100,
        0.3524383459224398,
        0.0625,
        7
      ],
      [
        110,
        0.3092797328889383,
        0.08333333333333333,
        7
      ],
      [
        120,
        0.3255690957591521,
        0.08333333333333333,
        8
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.00007710019926573017,
    "maxP": 1.0402789740737717e-13,
    "maxGeo": 0.26858518577958684,
    "geoMean": 0.20954035784539346,
    "positiveMean": 0.03131944444444444,
    "firstCount": 6,
    "total": 73,
    "maxSaddle": 3,
    "intervalCount": 67,
    "q10": 2.039999999999992,
    "q50": 2.539999999999992,
    "q90": 5.019999999999996,
    "samples": [
      [
        10,
        0.03826422227900296,
        0,
        0
      ],
      [
        20,
        0.07557858350765696,
        0,
        0
      ],
      [
        30,
        0.08272641766063618,
        0,
        0
      ],
      [
        40,
        0.10123929885796908,
        0,
        0
      ],
      [
        50,
        0.11531395479621502,
        0.020833333333333332,
        2
      ],
      [
        60,
        0.13918472948936167,
        0.020833333333333332,
        2
      ],
      [
        70,
        0.16991110454591254,
        0.041666666666666664,
        2
      ],
      [
        80,
        0.19713162495294026,
        0,
        3
      ],
      [
        90,
        0.21980734052959625,
        0.020833333333333332,
        4
      ],
      [
        100,
        0.2255445852351972,
        0.041666666666666664,
        5
      ],
      [
        110,
        0.2317801161381476,
        0.0625,
        6
      ],
      [
        120,
        0.2264797640639699,
        0.020833333333333332,
        6
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 302,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0001281554056015772,
    "maxP": 8.626432901337466e-14,
    "maxGeo": 0.3870134717629836,
    "geoMean": 0.297322106253164,
    "positiveMean": 0.05659722222222225,
    "firstCount": 11,
    "total": 118,
    "maxSaddle": 4,
    "intervalCount": 107,
    "q10": 1.6000000000000085,
    "q50": 2.0600000000000023,
    "q90": 5.259999999999998,
    "samples": [
      [
        10,
        0.05957135465893286,
        0,
        0
      ],
      [
        20,
        0.12059520285644021,
        0,
        1
      ],
      [
        30,
        0.16692596930016576,
        0,
        1
      ],
      [
        40,
        0.18041966996230221,
        0.020833333333333332,
        1
      ],
      [
        50,
        0.23344843148234654,
        0.041666666666666664,
        3
      ],
      [
        60,
        0.24335421766861234,
        0.020833333333333332,
        4
      ],
      [
        70,
        0.24580203748805465,
        0.041666666666666664,
        5
      ],
      [
        80,
        0.2639003505164213,
        0.0625,
        5
      ],
      [
        90,
        0.30480286351082425,
        0.020833333333333332,
        6
      ],
      [
        100,
        0.33641720204017905,
        0.10416666666666667,
        10
      ],
      [
        110,
        0.34043413852498916,
        0.08333333333333333,
        11
      ],
      [
        120,
        0.3785450302172495,
        0.08333333333333333,
        11
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 100,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 0.4470154181462207,
    "maxErr": 0.0000804424615300873,
    "maxP": 1.8707257964933888e-14,
    "maxGeo": 0.26555715505677746,
    "geoMean": 0.22878051950449715,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.04585076963050151,
        0,
        0
      ],
      [
        20,
        0.06551323558886359,
        0,
        0
      ],
      [
        30,
        0.10988980553000217,
        0,
        0
      ],
      [
        40,
        0.10454763067693008,
        0,
        0
      ],
      [
        50,
        0.14124240421572323,
        0,
        0
      ],
      [
        60,
        0.1747398117351952,
        0,
        0
      ],
      [
        70,
        0.19442173719426828,
        0,
        0
      ],
      [
        80,
        0.2137224404166462,
        0,
        0
      ],
      [
        90,
        0.24928953900479875,
        0,
        0
      ],
      [
        100,
        0.2501619918220729,
        0,
        0
      ],
      [
        110,
        0.26076075169022933,
        0,
        0
      ],
      [
        120,
        0.2570062154017833,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 201,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 0.4470154181462207,
    "maxErr": 0.00007294946341329654,
    "maxP": 2.210731597784843e-14,
    "maxGeo": 0.2195911459863266,
    "geoMean": 0.1604479599143543,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.02759311687183797,
        0,
        0
      ],
      [
        20,
        0.054367453443017945,
        0,
        0
      ],
      [
        30,
        0.06373779283218856,
        0,
        0
      ],
      [
        40,
        0.09995696748326703,
        0,
        0
      ],
      [
        50,
        0.1288015427872129,
        0,
        0
      ],
      [
        60,
        0.12941430881484797,
        0,
        0
      ],
      [
        70,
        0.1264825023498396,
        0,
        0
      ],
      [
        80,
        0.12308396430670387,
        0,
        0
      ],
      [
        90,
        0.16106541607255878,
        0,
        0
      ],
      [
        100,
        0.18169768068477612,
        0,
        0
      ],
      [
        110,
        0.20823144541313635,
        0,
        0
      ],
      [
        120,
        0.1779167912975394,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 0.4470154181462207,
    "maxErr": 0.00007604616090864072,
    "maxP": 4.285460875053104e-14,
    "maxGeo": 0.32999923296776323,
    "geoMean": 0.2780698784510431,
    "positiveMean": 0.006944444444444442,
    "firstCount": 3,
    "total": 13,
    "maxSaddle": 1,
    "intervalCount": 10,
    "q10": 3.9199999999999946,
    "q50": 4.400000000000006,
    "q90": 4.739999999999995,
    "samples": [
      [
        10,
        0.10524740741695815,
        0,
        0
      ],
      [
        20,
        0.13368693023883071,
        0,
        0
      ],
      [
        30,
        0.17420274277808137,
        0,
        0
      ],
      [
        40,
        0.17806572655366693,
        0,
        0
      ],
      [
        50,
        0.24556342931528746,
        0.020833333333333332,
        1
      ],
      [
        60,
        0.27024347094146023,
        0.020833333333333332,
        1
      ],
      [
        70,
        0.26014395863513573,
        0,
        1
      ],
      [
        80,
        0.2554992850170443,
        0,
        1
      ],
      [
        90,
        0.2706151115735366,
        0,
        1
      ],
      [
        100,
        0.3006563992157894,
        0,
        2
      ],
      [
        110,
        0.29039542731842527,
        0,
        2
      ],
      [
        120,
        0.3097301974541781,
        0.020833333333333332,
        3
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 0.4470154181462207,
    "maxErr": 0.00007025106814470859,
    "maxP": 4.5324854980322016e-14,
    "maxGeo": 0.44027324486143365,
    "geoMean": 0.36121874208356836,
    "positiveMean": 0.04777777777777782,
    "firstCount": 6,
    "total": 42,
    "maxSaddle": 2,
    "intervalCount": 36,
    "q10": 2.8800000000000097,
    "q50": 3.5799999999999983,
    "q90": 8.299999999999997,
    "samples": [
      [
        10,
        0.06527681645538214,
        0,
        0
      ],
      [
        20,
        0.12177559866154919,
        0,
        0
      ],
      [
        30,
        0.17110130598844522,
        0,
        0
      ],
      [
        40,
        0.17279757257442005,
        0,
        0
      ],
      [
        50,
        0.2602376494722337,
        0,
        1
      ],
      [
        60,
        0.34873197440234804,
        0,
        1
      ],
      [
        70,
        0.2935527254227856,
        0.041666666666666664,
        5
      ],
      [
        80,
        0.34166913403218185,
        0.10416666666666667,
        6
      ],
      [
        90,
        0.3853981662554795,
        0.041666666666666664,
        6
      ],
      [
        100,
        0.3536446533474658,
        0.0625,
        6
      ],
      [
        110,
        0.3966748272541418,
        0.020833333333333332,
        6
      ],
      [
        120,
        0.4249451312052443,
        0.041666666666666664,
        6
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 0.4470154181462207,
    "maxErr": 0.00008618566380384311,
    "maxP": 5.325601071248798e-14,
    "maxGeo": 0.47143663355535675,
    "geoMean": 0.3688248090236799,
    "positiveMean": 0.14590277777777774,
    "firstCount": 23,
    "total": 258,
    "maxSaddle": 6,
    "intervalCount": 235,
    "q10": 1.9399999999999977,
    "q50": 2.799999999999997,
    "q90": 7.219999999999999,
    "samples": [
      [
        10,
        0.07621885972062435,
        0,
        0
      ],
      [
        20,
        0.14075995032626606,
        0.020833333333333332,
        2
      ],
      [
        30,
        0.15123726748078922,
        0.020833333333333332,
        2
      ],
      [
        40,
        0.22726423926709274,
        0.08333333333333333,
        7
      ],
      [
        50,
        0.27538604944651884,
        0.10416666666666667,
        8
      ],
      [
        60,
        0.2567278922285129,
        0.14583333333333334,
        12
      ],
      [
        70,
        0.33476622485748375,
        0.10416666666666667,
        14
      ],
      [
        80,
        0.3510703945308591,
        0.20833333333333334,
        19
      ],
      [
        90,
        0.37119357763772654,
        0.25,
        20
      ],
      [
        100,
        0.45685141645860633,
        0.125,
        21
      ],
      [
        110,
        0.38766912558391153,
        0.125,
        22
      ],
      [
        120,
        0.35559993517683697,
        0.041666666666666664,
        23
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "power",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 0.4470154181462207,
    "maxErr": 0.0000954017791997429,
    "maxP": 3.302913498259841e-14,
    "maxGeo": 0.4108434302672293,
    "geoMean": 0.3004642577703882,
    "positiveMean": 0.10479166666666676,
    "firstCount": 20,
    "total": 235,
    "maxSaddle": 4,
    "intervalCount": 215,
    "q10": 1.8999999999999986,
    "q50": 2.5799999999999983,
    "q90": 5.5,
    "samples": [
      [
        10,
        0.12219302417195638,
        0,
        0
      ],
      [
        20,
        0.14836596491737036,
        0.041666666666666664,
        4
      ],
      [
        30,
        0.2659694019845439,
        0.10416666666666667,
        6
      ],
      [
        40,
        0.33836502141684033,
        0.10416666666666667,
        9
      ],
      [
        50,
        0.2664404880526626,
        0.10416666666666667,
        13
      ],
      [
        60,
        0.2747326088875518,
        0.08333333333333333,
        13
      ],
      [
        70,
        0.30403244723056455,
        0.020833333333333332,
        14
      ],
      [
        80,
        0.2755880987640972,
        0.08333333333333333,
        17
      ],
      [
        90,
        0.2967904793960337,
        0.10416666666666667,
        17
      ],
      [
        100,
        0.3246523855242408,
        0.125,
        19
      ],
      [
        110,
        0.3334559936165781,
        0.16666666666666666,
        20
      ],
      [
        120,
        0.317475692167538,
        0.0625,
        20
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 100,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 0.4100587532598917,
    "maxErr": 0.00008563910524524615,
    "maxP": 1.964053919500941e-14,
    "maxGeo": 0.24560864626741283,
    "geoMean": 0.18444916317175186,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.034025511241322276,
        0,
        0
      ],
      [
        20,
        0.09884817240000608,
        0,
        0
      ],
      [
        30,
        0.11035431674140173,
        0,
        0
      ],
      [
        40,
        0.1384407034375383,
        0,
        0
      ],
      [
        50,
        0.15657592402179274,
        0,
        0
      ],
      [
        60,
        0.16270390484139843,
        0,
        0
      ],
      [
        70,
        0.17793694731817172,
        0,
        0
      ],
      [
        80,
        0.14957105243032326,
        0,
        0
      ],
      [
        90,
        0.16946939827436666,
        0,
        0
      ],
      [
        100,
        0.19677106457507407,
        0,
        0
      ],
      [
        110,
        0.2285811127209723,
        0,
        0
      ],
      [
        120,
        0.21712504862307133,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.05,
    "seed": 201,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 2.4000000000000004,
    "bmin": 0.359726145766369,
    "maxErr": 0.00005919110704096415,
    "maxP": 6.2727600891321345e-15,
    "maxGeo": 0.12397313374712847,
    "geoMean": 0.08892568911179392,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.019087394801584927,
        0,
        0
      ],
      [
        20,
        0.027587218149996696,
        0,
        0
      ],
      [
        30,
        0.05539117968977106,
        0,
        0
      ],
      [
        40,
        0.0564819810276756,
        0,
        0
      ],
      [
        50,
        0.051349016782597165,
        0,
        0
      ],
      [
        60,
        0.06713598165879993,
        0,
        0
      ],
      [
        70,
        0.0733598322751313,
        0,
        0
      ],
      [
        80,
        0.0758193268986513,
        0,
        0
      ],
      [
        90,
        0.1015130462378473,
        0,
        0
      ],
      [
        100,
        0.10897964179507318,
        0,
        0
      ],
      [
        110,
        0.10997748667353087,
        0,
        0
      ],
      [
        120,
        0.0924867243962786,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 0.4100587532598917,
    "maxErr": 0.00008413279398859312,
    "maxP": 5.6565863104651726e-14,
    "maxGeo": 0.3120191023065004,
    "geoMean": 0.2580839449877615,
    "positiveMean": 0.021111111111111077,
    "firstCount": 4,
    "total": 43,
    "maxSaddle": 3,
    "intervalCount": 39,
    "q10": 2.960000000000001,
    "q50": 3.3799999999999955,
    "q90": 4.939999999999998,
    "samples": [
      [
        10,
        0.08959775801031207,
        0,
        0
      ],
      [
        20,
        0.15898155511615972,
        0,
        1
      ],
      [
        30,
        0.17462224331526222,
        0.020833333333333332,
        1
      ],
      [
        40,
        0.145414310614619,
        0,
        2
      ],
      [
        50,
        0.1819767774280357,
        0.020833333333333332,
        2
      ],
      [
        60,
        0.22546002034467863,
        0,
        2
      ],
      [
        70,
        0.23421954494552052,
        0,
        2
      ],
      [
        80,
        0.25695256070732825,
        0,
        2
      ],
      [
        90,
        0.2971909275768601,
        0.020833333333333332,
        3
      ],
      [
        100,
        0.267019953316282,
        0,
        4
      ],
      [
        110,
        0.27940923010358404,
        0.020833333333333332,
        4
      ],
      [
        120,
        0.266529282381397,
        0.020833333333333332,
        4
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 0.359726145766369,
    "maxErr": 0.00005697200452773703,
    "maxP": 3.169686735304822e-14,
    "maxGeo": 0.21061662602770942,
    "geoMean": 0.16666288005192076,
    "positiveMean": 0.00944444444444446,
    "firstCount": 2,
    "total": 3,
    "maxSaddle": 1,
    "intervalCount": 1,
    "q10": 4.079999999999998,
    "q50": 4.079999999999998,
    "q90": 4.079999999999998,
    "samples": [
      [
        10,
        0.04260284113702541,
        0,
        0
      ],
      [
        20,
        0.09343189595264452,
        0,
        0
      ],
      [
        30,
        0.10287443414122724,
        0,
        0
      ],
      [
        40,
        0.11774123229575617,
        0,
        0
      ],
      [
        50,
        0.10758732798978903,
        0,
        0
      ],
      [
        60,
        0.12240314040310551,
        0,
        0
      ],
      [
        70,
        0.15181781163470284,
        0,
        0
      ],
      [
        80,
        0.15699570319003223,
        0,
        0
      ],
      [
        90,
        0.15335065559551514,
        0,
        0
      ],
      [
        100,
        0.20079001608605326,
        0.020833333333333332,
        1
      ],
      [
        110,
        0.1477370792618229,
        0.020833333333333332,
        2
      ],
      [
        120,
        0.17230152182942754,
        0.020833333333333332,
        2
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 0.4100587532598917,
    "maxErr": 0.00010685901895963253,
    "maxP": 8.870681966755001e-14,
    "maxGeo": 0.4420607524168494,
    "geoMean": 0.33131321783680123,
    "positiveMean": 0.15111111111111122,
    "firstCount": 18,
    "total": 247,
    "maxSaddle": 5,
    "intervalCount": 229,
    "q10": 1.7999999999999972,
    "q50": 2.4000000000000057,
    "q90": 6.160000000000004,
    "samples": [
      [
        10,
        0.10161600642772296,
        0,
        0
      ],
      [
        20,
        0.23304874794518188,
        0.020833333333333332,
        3
      ],
      [
        30,
        0.2152600273481197,
        0.020833333333333332,
        5
      ],
      [
        40,
        0.3127474530969485,
        0.020833333333333332,
        5
      ],
      [
        50,
        0.3025476918399491,
        0.0625,
        6
      ],
      [
        60,
        0.326706009591181,
        0.10416666666666667,
        9
      ],
      [
        70,
        0.24948906056545989,
        0.08333333333333333,
        10
      ],
      [
        80,
        0.31418448062921067,
        0.125,
        13
      ],
      [
        90,
        0.3365564123580244,
        0.10416666666666667,
        14
      ],
      [
        100,
        0.3329419536247616,
        0.25,
        18
      ],
      [
        110,
        0.3869911204261267,
        0.1875,
        18
      ],
      [
        120,
        0.35875816291007323,
        0.14583333333333334,
        18
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "random",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 0.359726145766369,
    "maxErr": 0.00005779830461411568,
    "maxP": 3.175237850427948e-14,
    "maxGeo": 0.29344403330031554,
    "geoMean": 0.23076918921806888,
    "positiveMean": 0.08298611111111122,
    "firstCount": 13,
    "total": 121,
    "maxSaddle": 4,
    "intervalCount": 108,
    "q10": 2.4200000000000017,
    "q50": 2.9399999999999977,
    "q90": 9.68,
    "samples": [
      [
        10,
        0.06865938987928918,
        0,
        0
      ],
      [
        20,
        0.11189672720720577,
        0.020833333333333332,
        1
      ],
      [
        30,
        0.14554354574672088,
        0.020833333333333332,
        3
      ],
      [
        40,
        0.16583021415947183,
        0.041666666666666664,
        4
      ],
      [
        50,
        0.17249982066580893,
        0.041666666666666664,
        6
      ],
      [
        60,
        0.17361108942667328,
        0.08333333333333333,
        7
      ],
      [
        70,
        0.21549309940214462,
        0.0625,
        7
      ],
      [
        80,
        0.25209260376903503,
        0.08333333333333333,
        11
      ],
      [
        90,
        0.2422721147789243,
        0.08333333333333333,
        11
      ],
      [
        100,
        0.24425787083583678,
        0.10416666666666667,
        11
      ],
      [
        110,
        0.2517146730254221,
        0.0625,
        11
      ],
      [
        120,
        0.2808125418385356,
        0.0625,
        13
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": true,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.00008523032332008464,
    "maxP": 2.8199664825478976e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.0002143741695946765,
    "maxP": 2.0650148258027912e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0,
    "partition": 1,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.000765073693919464,
    "maxP": 0,
    "maxGeo": 1.0007650736939195,
    "geoMean": 1.000426926979125,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        1.0003804290631302,
        0,
        0
      ],
      [
        20,
        1.000421018304725,
        0,
        0
      ],
      [
        30,
        1.0004488936086546,
        0,
        0
      ],
      [
        40,
        1.0003680007533056,
        0,
        0
      ],
      [
        50,
        1.0003528817667116,
        0,
        0
      ],
      [
        60,
        1.0002856963594042,
        0,
        0
      ],
      [
        70,
        1.000426790735793,
        0,
        0
      ],
      [
        80,
        1.000514321699391,
        0,
        0
      ],
      [
        90,
        1.000350339205602,
        0,
        0
      ],
      [
        100,
        1.0004593874897332,
        0,
        0
      ],
      [
        110,
        1.0004323400371733,
        0,
        0
      ],
      [
        120,
        1.0005243974263536,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": true,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.0000584789829865478,
    "maxP": 3.622102617839573e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.0001474440159294272,
    "maxP": 1.6209256159527285e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0,
    "partition": 1,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.0007271375526284196,
    "maxP": 0,
    "maxGeo": 1.0007271375526283,
    "geoMean": 1.0004246313096414,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        1.0004576891154582,
        0,
        0
      ],
      [
        20,
        1.0005042842614862,
        0,
        0
      ],
      [
        30,
        1.0003861616064529,
        0,
        0
      ],
      [
        40,
        1.0004387246420239,
        0,
        0
      ],
      [
        50,
        1.0003939472199428,
        0,
        0
      ],
      [
        60,
        1.000511859401309,
        0,
        0
      ],
      [
        70,
        1.0004210999213174,
        0,
        0
      ],
      [
        80,
        1.0004962816908323,
        0,
        0
      ],
      [
        90,
        1.0003900566241621,
        0,
        0
      ],
      [
        100,
        1.0003616081442672,
        0,
        0
      ],
      [
        110,
        1.0004412626867418,
        0,
        0
      ],
      [
        120,
        1.0004573897646247,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": true,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.00008523032332008464,
    "maxP": 5.639932965095795e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0002143741695946765,
    "maxP": 4.1300296516055823e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0,
    "partition": 1,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0009430402892318669,
    "maxP": 0,
    "maxGeo": 1.0009430402892319,
    "geoMean": 1.0004140636464307,
    "positiveMean": 0.22965277777777782,
    "firstCount": 22,
    "total": 1291,
    "maxSaddle": 9,
    "intervalCount": 1269,
    "q10": 1.6000000000000014,
    "q50": 1.8800000000000026,
    "q90": 2.520000000000003,
    "samples": [
      [
        10,
        1.0004745066076532,
        0.20833333333333334,
        22
      ],
      [
        20,
        1.000421437613455,
        0.25,
        22
      ],
      [
        30,
        1.0004095492967333,
        0.22916666666666666,
        22
      ],
      [
        40,
        1.0004525275374585,
        0.20833333333333334,
        22
      ],
      [
        50,
        1.0003661592506332,
        0.22916666666666666,
        22
      ],
      [
        60,
        1.0003633783420738,
        0.16666666666666666,
        22
      ],
      [
        70,
        1.00042094663099,
        0.3125,
        22
      ],
      [
        80,
        1.000301034529037,
        0.22916666666666666,
        22
      ],
      [
        90,
        1.0005232975215734,
        0.20833333333333334,
        22
      ],
      [
        100,
        1.0004517295571267,
        0.2916666666666667,
        22
      ],
      [
        110,
        1.0002654545694705,
        0.20833333333333334,
        22
      ],
      [
        120,
        1.0003709021993612,
        0.22916666666666666,
        22
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": true,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0000584789829865478,
    "maxP": 7.244205235679146e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0001474440159294272,
    "maxP": 3.241851231905457e-14,
    "maxGeo": 0,
    "geoMean": 0,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0,
        0,
        0
      ],
      [
        20,
        0,
        0,
        0
      ],
      [
        30,
        0,
        0,
        0
      ],
      [
        40,
        0,
        0,
        0
      ],
      [
        50,
        0,
        0,
        0
      ],
      [
        60,
        0,
        0,
        0
      ],
      [
        70,
        0,
        0,
        0
      ],
      [
        80,
        0,
        0,
        0
      ],
      [
        90,
        0,
        0,
        0
      ],
      [
        100,
        0,
        0,
        0
      ],
      [
        110,
        0,
        0,
        0
      ],
      [
        120,
        0,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 201,
    "kind": "uniform",
    "coupling": 0,
    "partition": 1,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.000889594575690748,
    "maxP": 0,
    "maxGeo": 1.0008895945756908,
    "geoMean": 1.0004161586909424,
    "positiveMean": 0.2609027777777779,
    "firstCount": 25,
    "total": 1414,
    "maxSaddle": 8,
    "intervalCount": 1389,
    "q10": 1.6599999999999997,
    "q50": 1.9600000000000004,
    "q90": 2.8200000000000003,
    "samples": [
      [
        10,
        1.0004181591413637,
        0.2916666666666667,
        25
      ],
      [
        20,
        1.000387308140168,
        0.25,
        25
      ],
      [
        30,
        1.00045325870124,
        0.25,
        25
      ],
      [
        40,
        1.0004549137133585,
        0.20833333333333334,
        25
      ],
      [
        50,
        1.000487414870435,
        0.22916666666666666,
        25
      ],
      [
        60,
        1.00034246756545,
        0.3125,
        25
      ],
      [
        70,
        1.00046295567098,
        0.22916666666666666,
        25
      ],
      [
        80,
        1.000463120266607,
        0.16666666666666666,
        25
      ],
      [
        90,
        1.0002443898474112,
        0.25,
        25
      ],
      [
        100,
        1.0003531752315475,
        0.25,
        25
      ],
      [
        110,
        1.0004337333040803,
        0.2916666666666667,
        25
      ],
      [
        120,
        1.0004367729291048,
        0.20833333333333334,
        25
      ]
    ]
  },
  {
    "N": 24,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 7.199999999999999,
    "bmin": 1,
    "maxErr": 0.00007336182188177888,
    "maxP": 2.9032332093947844e-14,
    "maxGeo": 0.1274067470141204,
    "geoMean": 0.07435106452178553,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.02460373078228348,
        0,
        0
      ],
      [
        20,
        0.02490861602061923,
        0,
        0
      ],
      [
        30,
        0.047623244413583635,
        0,
        0
      ],
      [
        40,
        0.048997954350294054,
        0,
        0
      ],
      [
        50,
        0.06211557493780564,
        0,
        0
      ],
      [
        60,
        0.06415273105208799,
        0,
        0
      ],
      [
        70,
        0.06920559520290583,
        0,
        0
      ],
      [
        80,
        0.04539755019511364,
        0,
        0
      ],
      [
        90,
        0.09371831001546278,
        0,
        0
      ],
      [
        100,
        0.07583008359144361,
        0,
        0
      ],
      [
        110,
        0.09486406872301352,
        0,
        0
      ],
      [
        120,
        0.1274067470141204,
        0,
        0
      ]
    ]
  },
  {
    "N": 24,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 28.799999999999997,
    "bmin": 1,
    "maxErr": 0.00016267741693547994,
    "maxP": 5.10702591327572e-14,
    "maxGeo": 0.48267827623350223,
    "geoMean": 0.3563401920467626,
    "positiveMean": 0.07652777777777779,
    "firstCount": 7,
    "total": 79,
    "maxSaddle": 2,
    "intervalCount": 72,
    "q10": 2.1200000000000045,
    "q50": 2.500000000000007,
    "q90": 4.420000000000002,
    "samples": [
      [
        10,
        0.064303243659717,
        0,
        0
      ],
      [
        20,
        0.12196467500648046,
        0,
        0
      ],
      [
        30,
        0.12799358912084668,
        0,
        0
      ],
      [
        40,
        0.1570471865714652,
        0,
        0
      ],
      [
        50,
        0.24223773049707464,
        0.041666666666666664,
        2
      ],
      [
        60,
        0.2802425386912349,
        0.041666666666666664,
        2
      ],
      [
        70,
        0.3345580976851291,
        0.08333333333333333,
        4
      ],
      [
        80,
        0.30837606470353096,
        0.041666666666666664,
        4
      ],
      [
        90,
        0.3219464728706389,
        0.041666666666666664,
        4
      ],
      [
        100,
        0.3782973985152495,
        0.125,
        6
      ],
      [
        110,
        0.4209272870129524,
        0.08333333333333333,
        6
      ],
      [
        120,
        0.381963366913472,
        0.041666666666666664,
        7
      ]
    ]
  },
  {
    "N": 96,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 28.799999999999997,
    "bmin": 1,
    "maxErr": 0.00007617127761921299,
    "maxP": 4.529709940470639e-14,
    "maxGeo": 0.07996766765245585,
    "geoMean": 0.05685158760506718,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.016779655437838787,
        0,
        0
      ],
      [
        20,
        0.03810566686952418,
        0,
        0
      ],
      [
        30,
        0.034389245007440276,
        0,
        0
      ],
      [
        40,
        0.034348601730922995,
        0,
        0
      ],
      [
        50,
        0.038467307129798636,
        0,
        0
      ],
      [
        60,
        0.04957127159368528,
        0,
        0
      ],
      [
        70,
        0.03959345660973019,
        0,
        0
      ],
      [
        80,
        0.044228412484098076,
        0,
        0
      ],
      [
        90,
        0.0684111740796636,
        0,
        0
      ],
      [
        100,
        0.06711205845320414,
        0,
        0
      ],
      [
        110,
        0.0603258256880558,
        0,
        0
      ],
      [
        120,
        0.06628204862553388,
        0,
        0
      ]
    ]
  },
  {
    "N": 96,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 120,
    "locked": false,
    "E0": 115.19999999999999,
    "bmin": 1,
    "maxErr": 0.00007617235600844277,
    "maxP": 7.260858581048524e-14,
    "maxGeo": 0.3990337141530069,
    "geoMean": 0.3176253235917647,
    "positiveMean": 0.048923611111111105,
    "firstCount": 17,
    "total": 233,
    "maxSaddle": 6,
    "intervalCount": 216,
    "q10": 1.8800000000000026,
    "q50": 2.460000000000008,
    "q90": 5.079999999999998,
    "samples": [
      [
        10,
        0.05802382450276383,
        0,
        0
      ],
      [
        20,
        0.12833751485514547,
        0,
        0
      ],
      [
        30,
        0.14382611214553762,
        0,
        1
      ],
      [
        40,
        0.185182764316702,
        0.020833333333333332,
        4
      ],
      [
        50,
        0.20296595077645058,
        0.03125,
        5
      ],
      [
        60,
        0.2425892748126976,
        0.041666666666666664,
        6
      ],
      [
        70,
        0.2542114806758513,
        0.052083333333333336,
        7
      ],
      [
        80,
        0.3118180969728544,
        0.020833333333333332,
        11
      ],
      [
        90,
        0.33135613533147634,
        0.0625,
        12
      ],
      [
        100,
        0.3558791553416296,
        0.0625,
        14
      ],
      [
        110,
        0.3564716769536606,
        0.09375,
        16
      ],
      [
        120,
        0.3967710353164868,
        0.052083333333333336,
        17
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 10,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.00008135005084046003,
    "maxP": 6.938893903907228e-15,
    "maxGeo": 0.0446167391282397,
    "geoMean": 0.01985088902496443,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.017452687912071725,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.01,
    "T": 10,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.000020335492501515835,
    "maxP": 7.993605777301127e-15,
    "maxGeo": 0.04462707480227086,
    "geoMean": 0.01985329388958124,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.017428850245692757,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 0.3,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.005,
    "T": 10,
    "locked": false,
    "E0": 14.399999999999999,
    "bmin": 1,
    "maxErr": 0.000005083746900730941,
    "maxP": 1.9734214262712158e-14,
    "maxGeo": 0.04462965265487028,
    "geoMean": 0.01985389890278847,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.01742289466631453,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.02,
    "T": 10,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.0000818869171458224,
    "maxP": 1.3100631690576847e-14,
    "maxGeo": 0.0790907308204149,
    "geoMean": 0.05682701780143746,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.06653189135467255,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.01,
    "T": 10,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.000020467953181594705,
    "maxP": 1.5487611193520934e-14,
    "maxGeo": 0.0790676339742019,
    "geoMean": 0.0568330967589383,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.06657685401933194,
        0,
        0
      ]
    ]
  },
  {
    "N": 48,
    "e": 1.2,
    "seed": 100,
    "kind": "uniform",
    "coupling": 0.8,
    "partition": 0,
    "dt": 0.005,
    "T": 10,
    "locked": false,
    "E0": 57.599999999999994,
    "bmin": 1,
    "maxErr": 0.000005116752376860884,
    "maxP": 1.6465995233971853e-14,
    "maxGeo": 0.07906185475821033,
    "geoMean": 0.056834616878960784,
    "positiveMean": 0,
    "firstCount": 0,
    "total": 0,
    "maxSaddle": 0,
    "intervalCount": 0,
    "q10": null,
    "q50": null,
    "q90": null,
    "samples": [
      [
        10,
        0.0665880766942225,
        0,
        0
      ]
    ]
  }
]
```
