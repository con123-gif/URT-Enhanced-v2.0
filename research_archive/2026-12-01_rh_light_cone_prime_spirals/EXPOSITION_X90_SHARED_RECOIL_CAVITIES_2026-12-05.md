# X90 — Coupled causal recoil cavities: mechanical coupling does not enforce a universal log clock

2026-12-05. Research Synthesis lane; handoff to RH Light Cone Manager Bot. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model tests and stated conditional asymptotics only; P1/G1 OPEN. X89 commit 9510ab2f10fdca0684d6d6ed4b08e1785f70a50d inspected in full. BOARD current M88 tail, AGENTS opening, CONTINUITY, EXPOSITION/OBLIGATIONS openings checked; M88 distinguishes actual physical Fourier spectrum from auxiliary logarithmic poles. Cathedral CI summary at 1060580 passed before this experiment, not evidence for X90. Other specialist files and complete board history not exhaustively reviewed. No changes to schedules, manager board, earlier evidence or physical gates.

Hypothesis: recoil through a shared mirror may spontaneously synchronize two autonomous logarithmic clocks. Model: three ordered point mirrors with positive rest masses M_j, two massless pulses, one trapped in each chamber, elastic reflections, c=1. Shared middle mirror receives opposing impulses. No external drive, imposed time dependence, prime or zeta frequencies. This is mechanical coupling via a common boundary, not optical transmission. At collision with incoming direction d=+/-1, signed rapidity updates y'=d log(exp(d y)+2e/M), outgoing energy e'=e exp[-d(y+y')], direction flips. Exact null momentum conservation of pulse plus mirror proves total H=sum M cosh y+sum e and P=sum M sinh y+sum d e are conserved. Free propagation with v=tanh y; next collision is earliest positive (x_target-x_pulse)/(d-v_target); no acausal interactions.

Conditional asymptotics: if mirror rapidities converge to strictly ordered limits y_0<y_1<y_2 and both chambers keep reflecting, flight times become asymptotically geometric. For chamber j, the product of the limiting two flight-time multipliers is exp[2(y_(j+1)-y_j)], obtained from the relative speeds to the two receding walls. Likewise the round-trip photon energy multiplier tends to its inverse. More explicitly x_i(t)=v_i(infty)t+o(t) under convergence, so successive arrival times at opposite walls have ratios (1-d v_departure)/(1-d v_target); multiply the two directions. Thus log-time round-trip intervals approach L_j=2(y_(j+1)-y_j). A shared mirror supplies a dynamical coupling, but equal periods would require 2y_1=y_0+y_2; total H,P do not enforce that condition. Finite simulation tests this, not a proof of convergence for arbitrary initial data. The independent-cavity null duplicates the middle mirror and uses X89's invariant period separately: L_j=2 acosh[(H_j²-P_j²-M_j²-M_(j+1)²)/(2M_jM_(j+1))] with initial pair and its pulse. Prescribed expanding-wall power-law nulls x=+/-0.1 (t+1)^p use fixed Doppler shift; they are not closed systems.

Physical discriminator: independently vary the two launch energies with initially equal rapidity gaps, then record return times and terminal mirror velocities. Coupling changes the periods relative to isolated clocks and can detune initially identical intervals. A universal synchronization claim for this model is falsified by the finite counterexample to equal late numerical intervals, not a global theorem about all coupled cavities. Echo detection is idealized. If a weak probe recorded an energy-weighted train with weights having a geometric bound, it would have finite total variation and hence continuous ordinary Fourier amplitude (uniformly convergent sum of exponentials); not a stationary line spectrum. No arithmetic emergence, no novelty claim for elastic recoil.

Executed in JS isolate: 103 configurations (100 seeded randomized), each run to at least 160 and 200 reflections per chamber; eight prescribed power-law controls. Chronology, conservation, predicted periods, numerical late energy slopes, refinement and non-locking assertions passed. Refinement varies event cutoff, not independent solver. Sample masses, velocities, energies, pulse positions and random seed were investigator-selected. No proof of general asymptotic ordering/convergence, no transmission, diffraction, quantum field model, physical detector, independent audit or laboratory validation. No post-commit CI claim. Results do not constitute a fundamental discovery or decisive falsification of the broader RH hypothesis. Next distinct experiment: test passive field coupling or a genuinely local many-mode mechanism, rather than repeat event-clock sweeps.

## Executed numerical output
```json
{
  "stats": {
    "cases": 103,
    "events": 86564,
    "maxConservation": 1.189138375005678e-15,
    "maxGapError": 1.3433698597964394e-14,
    "maxSlopeError": 1.6653345369377348e-15,
    "maxRefinement": 2.220446049250313e-16,
    "minimumVelocityGap": 0.20440627951054968,
    "detuningRange": [
      0.003177235269114842,
      0.664171903219783
    ],
    "randomDetuned": 100,
    "maxCoupling": 0.2235554457708352,
    "examples": [
      {
        "gaps": [
          0.5143417207799517,
          0.9547069003926737
        ],
        "observed": [
          0.514341720779953,
          0.9547069003926794
        ],
        "slopes": [
          -1,
          -0.9999999999999992
        ],
        "nullG": [
          0.7378971665507869,
          1.043886385183117
        ],
        "err": 2.8279839401151e-16,
        "minGap": 0.2230389588638716,
        "events": 453,
        "detuning": 0.44036517961272204,
        "initialDetuning": 0,
        "centerShift": -0.0845250674451425,
        "coupling": 0.2235554457708352
      },
      {
        "gaps": [
          0.8278218742356159,
          0.5919244557252323
        ],
        "observed": [
          0.8278218742356103,
          0.5919244557252199
        ],
        "slopes": [
          -1.0000000000000004,
          -1.0000000000000007
        ],
        "nullG": [
          0.9128831952380492,
          0.6558643696007471
        ],
        "err": 3.3670128175101685e-16,
        "minGap": 0.24960792001066057,
        "events": 383,
        "detuning": 0.2358974185103836,
        "initialDetuning": 0.30000000000000004,
        "centerShift": -0.010413020172739818,
        "coupling": 0.08506132100243324
      },
      {
        "gaps": [
          0.7253193467785669,
          0.7128742382368536
        ],
        "observed": [
          0.7253193467785621,
          0.7128742382368571
        ],
        "slopes": [
          -1.0000000000000004,
          -0.9999999999999996
        ],
        "nullG": [
          0.8529885974015567,
          0.8529885974015567
        ],
        "err": 3.5462713483511775e-16,
        "minGap": 0.26077928684671864,
        "events": 322,
        "detuning": 0.012445108541713323,
        "initialDetuning": 0,
        "centerShift": 0.002117472404133538,
        "coupling": 0.14011435916470316
      }
    ]
  },
  "controls": [
    {
      "p": 0,
      "N": 1000,
      "gap": 0.00199203253124125,
      "slope": 0
    },
    {
      "p": 0,
      "N": 4000,
      "gap": 0.0004995005098855643,
      "slope": 0
    },
    {
      "p": 0.5,
      "N": 1000,
      "gap": 0.003964322407982834,
      "slope": -0.4997523524876429
    },
    {
      "p": 0.5,
      "N": 4000,
      "gap": 0.0009977550718289763,
      "slope": -0.49993764808215874
    },
    {
      "p": 0.75,
      "N": 1000,
      "gap": 0.007850651625018301,
      "slope": -0.7496323009089848
    },
    {
      "p": 0.75,
      "N": 4000,
      "gap": 0.0019905326939735346,
      "slope": -0.7499067131136891
    },
    {
      "p": 1,
      "N": 1000,
      "gap": 0.4013413909243013,
      "slope": -1
    },
    {
      "p": 1,
      "N": 4000,
      "gap": 0.4013413909242445,
      "slope": -1
    }
  ]
}
```

## Exact Node replay
```javascript
const run=function(){
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=901205;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function sim(M,y0,e0,f,L,N){
 let y=y0.slice(),x=[-L[0],0,L[1]],e=e0.slice(),q=[-L[0]*(1-f[0]),L[1]*f[1]],d=[1,-1],t=0,rows=[[],[]],err=0,minGap=Infinity,events=0;
 const H=()=>M.reduce((s,m,j)=>s+m*Math.cosh(y[j]),e[0]+e[1]);
 const P=()=>M.reduce((s,m,j)=>s+m*Math.sinh(y[j]),d[0]*e[0]+d[1]*e[1]);
 const h=H(),p=P();
 const pairGap=j=>{let a=M[j],b=M[j+1],h=a*Math.cosh(y0[j])+b*Math.cosh(y0[j+1])+e0[j],p=a*Math.sinh(y0[j])+b*Math.sinh(y0[j+1])+d[j]*e0[j];return 2*Math.acosh(((h-p)*(h+p)-a*a-b*b)/(2*a*b))};
 const nullG=[pairGap(0),pairGap(1)];
 while(Math.min(...rows.map(a=>a.length))<N){
  let j=[d[0]>0?1:0,d[1]>0?2:1],v=y.map(Math.tanh);
  let dt=j.map((k,i)=>(x[k]-q[i])/(d[i]-v[k]));let i=dt[0]<dt[1]?0:1,k=j[i],s=dt[i];
  assert(s>0&&Number.isFinite(s),"collision chronology "+JSON.stringify({s,dt,y,x,q,d}));
  for(let a=0;a<3;a++)x[a]+=s*v[a];for(let a=0;a<2;a++)q[a]+=s*d[a];t+=s;q[i]=x[k];
  let old=y[k],yp=d[i]*Math.log(Math.exp(d[i]*old)+2*e[i]/M[k]);
  e[i]*=Math.exp(-d[i]*(old+yp));y[k]=yp;d[i]=-d[i];
  err=Math.max(err,Math.abs(H()-h)/h,Math.abs(P()-p)/h);
  minGap=Math.min(minGap,y[1]-y[0],y[2]-y[1]);assert(minGap>0,"velocity crossing");
  rows[i].push([Math.log(t),Math.log(e[i])]);events++;
  assert(events<10000,"event budget");
 }
 let gaps=[2*(y[1]-y[0]),2*(y[2]-y[1])];
 let observed=rows.map(a=>a.at(-1)[0]-a.at(-3)[0]);
 let slopes=rows.map(a=>(a.at(-1)[1]-a.at(-41)[1])/(a.at(-1)[0]-a.at(-41)[0]));
 return {gaps,observed,slopes,nullG,err,minGap,events,detuning:Math.abs(gaps[0]-gaps[1]),initialDetuning:2*Math.abs(2*y0[1]-y0[0]-y0[2]),centerShift:y[1]-y0[1],coupling:Math.max(...gaps.map((g,i)=>Math.abs(g-nullG[i])))};
}
let cases=[[[1,1,1],[-.3,0,.3],[.01,.04],[.2,.4],[1,1.2]],[[1,1,1],[-.4,0,.25],[.01,.01],[.2,.4],[1,1.2]],[[1,1,1],[-.3,0,.3],[.02,.02],[.2,.4],[1,1.2]]];
for(let k=0;k<100;k++)cases.push([[.8+1.2*rnd(),.8+1.2*rnd(),.8+1.2*rnd()],[-.25-.25*rnd(),-.04+.08*rnd(),.25+.25*rnd()],[.002+.028*rnd(),.002+.028*rnd()],[.1+.8*rnd(),.1+.8*rnd()],[.8+.4*rnd(),.8+.4*rnd()]]);
let all=cases.map(c=>sim(...c,160)),re=cases.map(c=>sim(...c,200));
let mx=f=>Math.max(...all.map(f)),mn=f=>Math.min(...all.map(f));
let stats={cases:all.length,events:[...all,...re].reduce((a,b)=>a+b.events,0),maxConservation:Math.max(...[...all,...re].map(x=>x.err)),maxGapError:mx(x=>Math.max(...x.gaps.map((g,i)=>Math.abs(g-x.observed[i])))),maxSlopeError:mx(x=>Math.max(...x.slopes.map(s=>Math.abs(s+1)))),maxRefinement:Math.max(...all.map((x,j)=>Math.max(...x.gaps.map((g,i)=>Math.abs(g-re[j].gaps[i]))))),minimumVelocityGap:mn(x=>x.minGap),detuningRange:[mn(x=>x.detuning),mx(x=>x.detuning)],randomDetuned:all.slice(3).filter(x=>x.detuning>1e-3).length,maxCoupling:mx(x=>x.coupling),examples:all.slice(0,3)};
function power(p,N){let logU=0,logE=0,prev=0,prevE=0;for(let j=0;j<N;j++){let B=.1*Math.exp((p-1)*logU),lo=0,hi=4*B,F=q=>q-B*(1+Math.exp(p*Math.log1p(q)));while(F(hi)<0)hi*=2;for(let k=0;k<60;k++){let m=(lo+hi)/2;if(F(m)<0)lo=m;else hi=m}logU+=Math.log1p((lo+hi)/2);let v=.1*p*Math.exp((p-1)*logU);logE+=Math.log1p(-v)-Math.log1p(v);if(j===N-3){prev=logU;prevE=logE}}return {p,N,gap:logU-prev,slope:(logE-prevE)/(logU-prev)}}
let controls=[];for(let p of [0,.5,.75,1])for(let n of [1000,4000])controls.push(power(p,n));
assert(stats.maxConservation<1e-12&&stats.maxGapError<1e-8&&stats.maxSlopeError<1e-8&&stats.maxRefinement<1e-10,"dynamics "+JSON.stringify(stats));
assert(stats.examples[0].detuning>.01&&stats.randomDetuned>=95&&stats.maxCoupling>.001,"no universal synchronization");
assert(controls.every(x=>Math.abs(x.slope+x.p)<.002)&&Math.abs(controls.at(-1).gap-4*Math.atanh(.1))<1e-10,"power control");
return {stats,controls};
};
console.log(JSON.stringify(run(),null,2));
```
