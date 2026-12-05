# PCT101 — microcanonical soft-state bias and held-out waiting-time survival
2026-12-05. Scoped analytic derivation + executed numerical experiment. PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN; manager handoff. No notification recommended. Prior PCT100 e0567c5cf876387be0626cebdea5910ac1d2c430 retrieved, including exact Hamiltonian and code. Root AGENTS, openings of RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD and owned CRITICAL_THRESHOLD checked; auxiliary archives not exhaustive; no edits to earlier results, no schedule/gate changes. This is a direct continuation of PCT100 and not a new RH equivalence.

Hypothesis: autonomous energy exchange could produce stationary waiting times not explained by material-dependent activation, perhaps providing a physically detectable logarithmic scale hierarchy. Test prior ring Hamiltonian H=sum [p_i²/2+v_i²/2+B_i(x_i²−1)²+k_i(q_{i+1}−q_i)²/2], k_i=1+a tanh x_i. Same dimensionless units as PCT100; wave-only initial energy except explicitly decoupled contact-only controls. Unit masses, no external damping or drive. B positive, a=.8 or 0; controls uniform, randomized bounded B and shuffled quadratic quantile B. Selected material parameters, not first-principles constants.

Exact equilibrium prediction, independent of dynamics: fix zero total wave momentum and eliminate translation coordinate. For N≥2, strains d_i sum to zero. Gaussian integral over this N−1-dimensional subspace gives determinant D=(prod k_i)(sum 1/k_i)/N, using an orthonormal basis or constrained Gaussian integral. In the microcanonical measure delta(E−H), integration over p,v,strains (3N−2 quadratic coordinates) gives configuration weight proportional to (E−sum B_i(x_i²−1)²)_+^((3N−4)/2) D^(−1/2) (constant Jacobians cancel). For fixed |x_i| and all other x, let k±=1±a tanh|x_i|, S=sum_{j≠i}1/k_j. The positive/negative sign probability ratio is sqrt((1+k− S)/(1+k+ S)). Thus in true equilibrium positive occupation is strictly less than 1/2 for a>0 and accessible nonzero x, regardless of total energy or barrier distribution, but not a universal numerical fraction. The value 1/2 here is the equal-sign null, not an inserted RH threshold. For a=0 the ratio is 1; nonergodic initial ensembles need not obey it. This is conventional entropic weighting of soft stiffness, not a claim of a novel physical law. Test via the observed average of the conditional probability evaluated at each simulated configuration versus observed instantaneous positive sign. Does not require fitting a temperature. Long-time agreement is not sufficient to establish ergodicity, and disagreement is only evidence against equilibrium sampling on the tested interval.

Time-domain protocol: 24 primary runs N=32, e=.6 or 1.2, four seeds per material type, T=1200 natural units, dt=.025; four decoupled controls and four shorter timestep checks. Compare windows [300,750) and [750,1200]. Hysteretic switch events alternate at +.5/−.5. Post-entry survival at h=2,5,10,20,40,80 measured only for test-window entries at least h before end; no assumption that unobserved intervals completed. Fit a pooled exponential and barrier-tertile/entered-state exponential hazards using training-window exits/exposure (including censored exposure), predict held-out survival on identical eligible entries. Null rates are fitted only on earlier windows; power-law here describes material distribution, not a fitted survival law. Event-level observations are correlated; no independent-event p-values. Short refinements have T=300 so their windows are different from primary runs; comparing them only to each other is not a long-time convergence test. No prime or zeta inputs; no logarithmic spectral measurement.

Execution in V8, all programmed assertions passed. Results below; survival fractions are event-conditioned and nonstationarity/short-time recrossing and hidden energy heterogeneity may explain deviations from memoryless controls. Neither a power-law tail nor a unique arithmetic spectrum is established. No independent CI replay/lab validation. Manager should independently audit and avoid promoting the equilibrium identity as a new law. Next: if dynamics remain nonstationary, distinguish equilibrium preparation from energy-transfer aging using constrained equilibrium ensemble; otherwise retire this architecture as an arithmetic selector rather than fitting waiting-time tails.

## Summary
```json
{
  "n": 32,
  "maxErr": 0.001140367972489361,
  "maxP": 1.910416269623738e-13,
  "groups": [
    {
      "kind": "uniform",
      "e": 0.6,
      "windows": [
        {
          "positive": 0.04694444444444444,
          "pred": 0.3392085048640113,
          "geo": 0.3676135892402576,
          "kin": 0.1744798973641001,
          "events": 140
        },
        {
          "positive": 0.08179739467849224,
          "pred": 0.3408147236966985,
          "geo": 0.4184429284779136,
          "kin": 0.19620779136910166,
          "events": 85.5
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 341,
          "obs": 1,
          "pooled": 0.9732357158917426,
          "matched": 0.8965598233927887
        },
        {
          "h": 5,
          "n": 339,
          "obs": 0.18289085545722714,
          "pooled": 0.9345266679325157,
          "matched": 0.7806494396204451
        },
        {
          "h": 10,
          "n": 337,
          "obs": 0.13649851632047477,
          "pooled": 0.8740693256388639,
          "matched": 0.6511874327257963
        },
        {
          "h": 20,
          "n": 331,
          "obs": 0.10574018126888217,
          "pooled": 0.7661512281919741,
          "matched": 0.5133559406825278
        },
        {
          "h": 40,
          "n": 317,
          "obs": 0.07886435331230283,
          "pooled": 0.5938730760699135,
          "matched": 0.3875319741165931
        },
        {
          "h": 80,
          "n": 276,
          "obs": 0.07971014492753623,
          "pooled": 0.35710536493210837,
          "matched": 0.2751536212126856
        }
      ]
    },
    {
      "kind": "uniform",
      "e": 1.2,
      "windows": [
        {
          "positive": 0.2335243055555556,
          "pred": 0.353249935242952,
          "geo": 0.4821942916140346,
          "kin": 0.23874665095847658,
          "events": 875.25
        },
        {
          "positive": 0.2615022172949002,
          "pred": 0.3540392154764713,
          "geo": 0.4996853725424143,
          "kin": 0.24923640787304616,
          "events": 923.5
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 3676,
          "obs": 0.8054951033732318,
          "pooled": 0.8852371639232356,
          "matched": 0.8433739526852744
        },
        {
          "h": 5,
          "n": 3649,
          "obs": 0.15483694162784326,
          "pooled": 0.7375720918901209,
          "matched": 0.6653796175902243
        },
        {
          "h": 10,
          "n": 3598,
          "obs": 0.10116731517509728,
          "pooled": 0.5447371713190384,
          "matched": 0.4687480657193776
        },
        {
          "h": 20,
          "n": 3491,
          "obs": 0.07189916929246634,
          "pooled": 0.2983282296300341,
          "matched": 0.2629985952471416
        },
        {
          "h": 40,
          "n": 3307,
          "obs": 0.04898699727850015,
          "pooled": 0.09071592760276855,
          "matched": 0.10638004203979035
        },
        {
          "h": 80,
          "n": 2997,
          "obs": 0.030363697030363696,
          "pooled": 0.008857263947721029,
          "matched": 0.02283338172715282
        }
      ]
    },
    {
      "kind": "random",
      "e": 0.6,
      "windows": [
        {
          "positive": 0.11600694444444443,
          "pred": 0.3430065965198171,
          "geo": 0.3831728244262601,
          "kin": 0.18874780297437774,
          "events": 314.5
        },
        {
          "positive": 0.12063470066518847,
          "pred": 0.3435393411559275,
          "geo": 0.4035950680147359,
          "kin": 0.19531948553351633,
          "events": 290.25
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1153,
          "obs": 0.9991326973113617,
          "pooled": 0.9570791387748039,
          "matched": 0.8763260459834943
        },
        {
          "h": 5,
          "n": 1142,
          "obs": 0.22679509632224168,
          "pooled": 0.8961672175858475,
          "matched": 0.7328799599441119
        },
        {
          "h": 10,
          "n": 1131,
          "obs": 0.14058355437665782,
          "pooled": 0.8032912361673735,
          "matched": 0.5629321323276374
        },
        {
          "h": 20,
          "n": 1102,
          "obs": 0.10344827586206896,
          "pooled": 0.6453783016200647,
          "matched": 0.36481620663717895
        },
        {
          "h": 40,
          "n": 1056,
          "obs": 0.06912878787878787,
          "pooled": 0.41738048644177506,
          "matched": 0.1955479079840977
        },
        {
          "h": 80,
          "n": 945,
          "obs": 0.056084656084656084,
          "pooled": 0.1755193462183344,
          "matched": 0.09143925553260113
        }
      ]
    },
    {
      "kind": "random",
      "e": 1.2,
      "windows": [
        {
          "positive": 0.2481076388888889,
          "pred": 0.35220452025864324,
          "geo": 0.4268847885518079,
          "kin": 0.21946940140495433,
          "events": 907.25
        },
        {
          "positive": 0.294934866962306,
          "pred": 0.3537139421860042,
          "geo": 0.473907293141379,
          "kin": 0.2440631478154432,
          "events": 1000.25
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 3982,
          "obs": 0.8822199899547966,
          "pooled": 0.8816771439942778,
          "matched": 0.8134132739539978
        },
        {
          "h": 5,
          "n": 3960,
          "obs": 0.16818181818181818,
          "pooled": 0.7300035614868146,
          "matched": 0.6146095032666727
        },
        {
          "h": 10,
          "n": 3922,
          "obs": 0.10402855685874554,
          "pooled": 0.5331111646552249,
          "matched": 0.40755594021578256
        },
        {
          "h": 20,
          "n": 3845,
          "obs": 0.06892067620286085,
          "pooled": 0.28460051910557227,
          "matched": 0.2085632768058021
        },
        {
          "h": 40,
          "n": 3675,
          "obs": 0.04163265306122449,
          "pooled": 0.08156402230923593,
          "matched": 0.08570601799262113
        },
        {
          "h": 80,
          "n": 3329,
          "obs": 0.024632021628116552,
          "pooled": 0.006794059122471643,
          "matched": 0.03835981687433881
        }
      ]
    },
    {
      "kind": "power",
      "e": 0.6,
      "windows": [
        {
          "positive": 0.1375347222222222,
          "pred": 0.345045418862802,
          "geo": 0.4104356792570149,
          "kin": 0.20333537812743532,
          "events": 376.75
        },
        {
          "positive": 0.1545177383592018,
          "pred": 0.3451747173473043,
          "geo": 0.41071355321322023,
          "kin": 0.2000891509627836,
          "events": 344
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 1367,
          "obs": 1,
          "pooled": 0.9461845059963901,
          "matched": 0.8656861607640807
        },
        {
          "h": 5,
          "n": 1356,
          "obs": 0.21755162241887904,
          "pooled": 0.8716374518503758,
          "matched": 0.7151463314551624
        },
        {
          "h": 10,
          "n": 1329,
          "obs": 0.1399548532731377,
          "pooled": 0.7619816383150045,
          "matched": 0.5490319824010345
        },
        {
          "h": 20,
          "n": 1302,
          "obs": 0.10061443932411675,
          "pooled": 0.5872822749921306,
          "matched": 0.3669043943663473
        },
        {
          "h": 40,
          "n": 1252,
          "obs": 0.08067092651757188,
          "pooled": 0.3592213235116244,
          "matched": 0.2082508361099869
        },
        {
          "h": 80,
          "n": 1123,
          "obs": 0.05609973285841496,
          "pooled": 0.14907249597901484,
          "matched": 0.09947496470285269
        }
      ]
    },
    {
      "kind": "power",
      "e": 1.2,
      "windows": [
        {
          "positive": 0.23913194444444444,
          "pred": 0.34991997557142646,
          "geo": 0.38047887311815265,
          "kin": 0.2043455834531195,
          "events": 927
        },
        {
          "positive": 0.26711474501108645,
          "pred": 0.3519973192260982,
          "geo": 0.43186526333609104,
          "kin": 0.22716530053842293,
          "events": 995.75
        }
      ],
      "survival": [
        {
          "h": 2,
          "n": 3975,
          "obs": 0.9056603773584906,
          "pooled": 0.8786341153684203,
          "matched": 0.810639019457909
        },
        {
          "h": 5,
          "n": 3949,
          "obs": 0.17599392251202836,
          "pooled": 0.7238418669688349,
          "matched": 0.6077370087014209
        },
        {
          "h": 10,
          "n": 3913,
          "obs": 0.11040122668029645,
          "pooled": 0.5244177514783785,
          "matched": 0.3989086148771915
        },
        {
          "h": 20,
          "n": 3826,
          "obs": 0.07213800313643493,
          "pooled": 0.2760471644083698,
          "matched": 0.2040598248199359
        },
        {
          "h": 40,
          "n": 3627,
          "obs": 0.045767852219465124,
          "pooled": 0.07737563443239387,
          "matched": 0.08871784366912851
        },
        {
          "h": 80,
          "n": 3248,
          "obs": 0.02401477832512315,
          "pooled": 0.006292039648417014,
          "matched": 0.0466872063254195
        }
      ]
    }
  ]
}
```
## Reproduction (executed)
```javascript
const experiment = function(){
  const rows=[];
  function run({N=32,e=.6,seed=1,kind="uniform",a=.8,dt=.025,T=1200,partition=0}){
    let z=seed>>>0; const rnd=()=>{z=(Math.imul(1664525,z)+1013904223)>>>0;return(z+.5)/4294967296};
    const arr=()=>new Float64Array(N),q=arr(),p=arr(),x=arr(),v=arr(),B=arr(),f=arr(),g=arr(),k=arr();
    const events=Array.from({length:N},()=>[]),st=new Int8Array(N);st.fill(-1);x.fill(-1);
    for(let i=0;i<N;i++)B[i]=kind==="uniform"?1:kind==="power"?.35+1.3*((i+.5)/N)**2:.35+1.3*rnd();
    const avg=B.reduce((s,b)=>s+b,0)/N; for(let i=0;i<N;i++)B[i]/=avg;
    if(kind==="power")for(let i=N-1;i>0;i--){let j=Math.floor(rnd()*(i+1));[B[i],B[j]]=[B[j],B[i]]}
    for(let i=0;i<N;i++){p[i]=2*rnd()-1;v[i]=2*rnd()-1}
    let mean=p.reduce((s,b)=>s+b,0)/N;for(let i=0;i<N;i++)p[i]-=mean;
    function setE(u,E){let c=Math.sqrt(2*E/u.reduce((s,b)=>s+b*b,0));for(let i=0;i<N;i++)u[i]*=c}
    const E=N*e;setE(p,E*(1-partition));setE(v,E*partition);
    function calc(force){let w=0,h=0;if(force){f.fill(0);g.fill(0)}
      for(let i=0;i<N;i++){let j=(i+1)%N,d=q[j]-q[i],t=Math.tanh(x[i]),kk=1+a*t,xx=x[i]*x[i]-1;k[i]=kk;
       w+=(p[i]*p[i]+kk*d*d)/2;h+=v[i]*v[i]/2+B[i]*xx*xx;
       if(force){f[i]+=kk*d;f[j]-=kk*d;g[i]=-4*B[i]*x[i]*xx-a*(1-t*t)*d*d/2}}
      return [w,h]}
    const W=Array.from({length:2},()=>({samples:0,positive:0,pred:0,geo:0,kin:0,events:0}));
    let maxErr=0,maxP=0;calc(true);
    for(let n=1;n<=Math.round(T/dt);n++){
      for(let i=0;i<N;i++){p[i]+=dt*f[i]/2;q[i]+=dt*p[i];v[i]+=dt*g[i]/2;x[i]+=dt*v[i]}
      calc(true);
      const t=n*dt, wi=t>=T/4?(t<T*5/8?0:1):-1;
      for(let i=0;i<N;i++){p[i]+=dt*f[i]/2;v[i]+=dt*g[i]/2;
        if(st[i]===-1&&x[i]>.5||st[i]===1&&x[i]<-.5){st[i]*=-1;events[i].push([t,st[i]]);if(wi>=0)W[wi].events++}}
      if(n%Math.round(1/dt)===0){const [w,h]=calc(false);
        maxErr=Math.max(maxErr,Math.abs(w+h-E)/E);maxP=Math.max(maxP,Math.abs(p.reduce((s,b)=>s+b,0)));
        if(wi>=0){const u=W[wi];u.samples++;u.geo+=h/E;u.kin+=v.reduce((s,b)=>s+b*b/2,0)/E;
          const S=k.reduce((s,b)=>s+1/b,0);
          for(let i=0;i<N;i++){let kp=1+a*Math.abs(Math.tanh(x[i])),km=2-kp,s=S-1/k[i];
            let ratio=Math.sqrt((1+km*s)/(1+kp*s));u.positive+=(x[i]>0?1:0)/N;u.pred+=ratio/(1+ratio)/N;
            if(ratio>1+1e-12||ratio<=0)throw Error("sign ratio");}}}
    }
    for(const u of W)for(const key of ["positive","pred","geo","kin"])u[key]/=u.samples;
    if(maxErr>.006||maxP>1e-9)throw Error("conservation "+JSON.stringify({e,kind,dt,maxErr,maxP}));
    if(a===0&&partition===0&&events.some(v=>v.length))throw Error("decoupled activation");
    // Fully observed post-switch survival: use events only at least h before the window end.
    // Train rates by three barrier bins and entered state, from observed exposure, including right-censored spells.
    const cut=T*5/8,start=T/4,end=T;
    const bins=kind==="uniform"?1:3, order=Array.from({length:N},(_,i)=>i).sort((i,j)=>B[i]-B[j]),groups=new Int32Array(N);
    order.forEach((i,j)=>groups[i]=Math.floor(j*bins/N));
    const rates=Array.from({length:2*bins},()=>({exposure:0,exits:0}));
    for(let i=0;i<N;i++){let es=events[i],prev=0,s=-1;
      for(let j=0;j<=es.length;j++){let next=j<es.length?es[j][0]:end;
        let R=rates[2*groups[i]+(s===1?1:0)],dur=Math.max(0,Math.min(cut,next)-Math.max(start,prev));
        R.exposure+=dur;if(j<es.length&&next>start&&next<=cut)R.exits++;
        if(j===es.length||next>cut)break;prev=next;s=es[j][1];}}
    let global=rates.reduce((o,r)=>({exits:o.exits+r.exits,exposure:o.exposure+r.exposure}),{exits:0,exposure:0});
    let lambda=global.exits/global.exposure;
    const H=[2,5,10,20,40,80],survival=[];
    for(const h of H){let count=0,alive=0,pool=0,mix=0;
      for(let i=0;i<N;i++){const es=events[i];
        for(let j=0;j<es.length;j++){let [t,s]=es[j];if(t<cut||t>end-h)continue;
          const y=j===es.length-1||es[j+1][0]-t>h?1:0,r=rates[2*groups[i]+(s===1?1:0)];
          let l=r.exposure>0?r.exits/r.exposure:lambda;
          count++;alive+=y;pool+=Math.exp(-lambda*h);mix+=Math.exp(-l*h);}}
      survival.push({h,count,alive,pool,mix});}
    return {N,e,seed,kind,a,dt,T,partition,maxErr,maxP,W,rates,survival};
  }
  for(const kind of ["uniform","random","power"])for(const e of [.6,1.2])for(const seed of [101,202,303,404])rows.push(run({kind,e,seed}));
  for(const seed of [101,202]){rows.push(run({seed,e:1.2,a:0}));rows.push(run({seed,e:1.2,a:0,partition:1}));}
  for(const dt of [.0125,.00625])for(const seed of [101,202])rows.push(run({seed,e:1.2,dt,T:300}));
  const groups=[];
  for(const kind of ["uniform","random","power"])for(const e of [.6,1.2]){
    const rr=rows.filter(r=>r.kind===kind&&r.e===e&&r.a===.8&&r.T===1200);
    const windows=[0,1].map(w=>{let out={};for(const k of ["positive","pred","geo","kin","events"])out[k]=rr.reduce((s,r)=>s+r.W[w][k],0)/rr.length;return out});
    const survival=rr[0].survival.map((a,i)=>{let s={h:a.h,count:0,alive:0,pool:0,mix:0};for(const r of rr)for(const k of ["count","alive","pool","mix"])s[k]+=r.survival[i][k];return s});
    groups.push({kind,e,windows,survival:survival.map(s=>({h:s.h,n:s.count,obs:s.count?s.alive/s.count:null,pooled:s.count?s.pool/s.count:null,matched:s.count?s.mix/s.count:null}))});
  }
  return {rows,groups,maxErr:Math.max(...rows.map(r=>r.maxErr)),maxP:Math.max(...rows.map(r=>r.maxP))};
};
console.log(JSON.stringify(experiment(),null,2));
```
## Full numerical receipt
```json
[
  {
    "N": 32,
    "e": 0.6,
    "seed": 101,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00021574676527543377,
    "maxP": 1.0418055307326313e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.04513888888888889,
        "pred": 0.33808015925710216,
        "geo": 0.33826795534768045,
        "kin": 0.16188629785476985,
        "events": 84
      },
      {
        "samples": 451,
        "positive": 0.14807372505543237,
        "pred": 0.3398113183628142,
        "geo": 0.3750410892585658,
        "kin": 0.17644877424526204,
        "events": 100
      }
    ],
    "rates": [
      {
        "exposure": 13751.950000000003,
        "exits": 43
      },
      {
        "exposure": 648.05,
        "exits": 41
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 100,
        "alive": 100,
        "pool": 98.84011249985222,
        "mix": 93.63290545818948
      },
      {
        "h": 5,
        "count": 99,
        "alive": 11,
        "pool": 96.15420294615372,
        "mix": 84.42502625414366
      },
      {
        "h": 10,
        "count": 99,
        "alive": 9,
        "pool": 93.39020953747561,
        "mix": 73.61217475018076
      },
      {
        "h": 20,
        "count": 98,
        "alive": 7,
        "pool": 87.20841355682647,
        "mix": 59.19742296714217
      },
      {
        "h": 40,
        "count": 95,
        "alive": 4,
        "pool": 75.22950880199431,
        "mix": 44.49256908185405
      },
      {
        "h": 80,
        "count": 74,
        "alive": 3,
        "pool": 46.40459231020615,
        "mix": 28.27353437791601
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 202,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00024018344156958213,
    "maxP": 3.290423489232808e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.101875,
        "pred": 0.34465828403200044,
        "geo": 0.5242922973309988,
        "kin": 0.2470089226714131,
        "events": 254
      },
      {
        "samples": 451,
        "positive": 0.12777161862527717,
        "pred": 0.346178409575116,
        "geo": 0.5740042539371832,
        "kin": 0.26441760958375043,
        "events": 151
      }
    ],
    "rates": [
      {
        "exposure": 12941.900000000003,
        "exits": 128
      },
      {
        "exposure": 1458.099999999999,
        "exits": 126
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 151,
        "alive": 151,
        "pool": 145.76592169688192,
        "mix": 137.46850042992023
      },
      {
        "h": 5,
        "count": 151,
        "alive": 27,
        "pool": 138.2530072422875,
        "mix": 120.71783056395388
      },
      {
        "h": 10,
        "count": 150,
        "alive": 20,
        "pool": 125.74378762906932,
        "mix": 99.54334544719627
      },
      {
        "h": 20,
        "count": 150,
        "alive": 14,
        "pool": 105.41000084869619,
        "mix": 74.85887385037442
      },
      {
        "h": 40,
        "count": 148,
        "alive": 12,
        "pool": 73.08745356802098,
        "mix": 52.155543907123246
      },
      {
        "h": 80,
        "count": 141,
        "alive": 10,
        "pool": 34.38597505191404,
        "mix": 31.8007526608696
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 303,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00009316346510949518,
    "maxP": 8.66806626476091e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0,
        "pred": 0.3336605158188805,
        "geo": 0.20526932137306947,
        "kin": 0.09848614936129199,
        "events": 0
      },
      {
        "samples": 451,
        "positive": 0,
        "pred": 0.3351036955353524,
        "geo": 0.26696349710398987,
        "kin": 0.13104412571285254,
        "events": 0
      }
    ],
    "rates": [
      {
        "exposure": 14400,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 5,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 10,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 20,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 40,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 80,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 404,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00025095610558338127,
    "maxP": 7.072120666862247e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.04076388888888889,
        "pred": 0.340435060348062,
        "geo": 0.40262478290928166,
        "kin": 0.19053821956892547,
        "events": 222
      },
      {
        "samples": 451,
        "positive": 0.051344235033259425,
        "pred": 0.34216547131351166,
        "geo": 0.45776287361191553,
        "kin": 0.21292065593454162,
        "events": 91
      }
    ],
    "rates": [
      {
        "exposure": 13817.225,
        "exits": 110
      },
      {
        "exposure": 582.7750000000004,
        "exits": 112
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 90,
        "alive": 90,
        "pool": 87.26734492235008,
        "mix": 74.62549388883124
      },
      {
        "h": 5,
        "count": 89,
        "alive": 24,
        "pool": 82.39733024068158,
        "mix": 59.49730321323336
      },
      {
        "h": 10,
        "count": 88,
        "alive": 17,
        "pool": 75.42736557375217,
        "mix": 46.294644631216315
      },
      {
        "h": 20,
        "count": 83,
        "alive": 14,
        "pool": 60.977642126020775,
        "mix": 35.8645195484001
      },
      {
        "h": 40,
        "count": 74,
        "alive": 9,
        "pool": 39.940802744147284,
        "mix": 26.19952280598274
      },
      {
        "h": 80,
        "count": 61,
        "alive": 9,
        "pool": 17.770513359141727,
        "mix": 15.868112415915613
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.000256923473111829,
    "maxP": 1.6497914145929826e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.16055555555555556,
        "pred": 0.350399047664851,
        "geo": 0.4594798734929671,
        "kin": 0.2311644317280764,
        "events": 879
      },
      {
        "samples": 451,
        "positive": 0.2003880266075388,
        "pred": 0.3510378647254735,
        "geo": 0.4562348022918065,
        "kin": 0.22707107993452247,
        "events": 744
      }
    ],
    "rates": [
      {
        "exposure": 12141.849999999991,
        "exits": 440
      },
      {
        "exposure": 2258.149999999997,
        "exits": 439
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 741,
        "alive": 612,
        "pool": 655.8402854260473,
        "mix": 595.870829563888
      },
      {
        "h": 5,
        "count": 737,
        "alive": 125,
        "pool": 543.1467595638579,
        "mix": 446.61073666203674
      },
      {
        "h": 10,
        "count": 726,
        "alive": 80,
        "pool": 394.30840154786046,
        "mix": 304.0535138538261
      },
      {
        "h": 20,
        "count": 705,
        "alive": 59,
        "pool": 207.96389220817449,
        "mix": 176.82489198211894
      },
      {
        "h": 40,
        "count": 670,
        "alive": 38,
        "pool": 58.30052192503525,
        "mix": 78.52412765527576
      },
      {
        "h": 80,
        "count": 602,
        "alive": 20,
        "pool": 4.5581831493704,
        "mix": 16.577551816020883
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.0003492643311977147,
    "maxP": 1.2448375663609568e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.3321527777777778,
        "pred": 0.35598088977880904,
        "geo": 0.5267766766686258,
        "kin": 0.263401694997626,
        "events": 998
      },
      {
        "samples": 451,
        "positive": 0.27432095343680707,
        "pred": 0.35627800578648655,
        "geo": 0.5393483609813917,
        "kin": 0.2703788163434965,
        "events": 1040
      }
    ],
    "rates": [
      {
        "exposure": 9675.799999999994,
        "exits": 501
      },
      {
        "exposure": 4724.199999999998,
        "exits": 497
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1033,
        "alive": 831,
        "pool": 899.2952113194269,
        "mix": 884.2314733150577
      },
      {
        "h": 5,
        "count": 1023,
        "alive": 152,
        "pool": 723.4033773135343,
        "mix": 697.0127282554882
      },
      {
        "h": 10,
        "count": 1002,
        "alive": 108,
        "pool": 501.04590623024035,
        "mix": 473.23145465163924
      },
      {
        "h": 20,
        "count": 960,
        "alive": 68,
        "pool": 240.04398403201583,
        "mix": 228.71880750454415
      },
      {
        "h": 40,
        "count": 898,
        "alive": 46,
        "pool": 56.14557358336522,
        "mix": 63.38222229072446
      },
      {
        "h": 80,
        "count": 814,
        "alive": 23,
        "pool": 3.1820190654635727,
        "mix": 6.571468497714396
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 303,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.000269614197681937,
    "maxP": 5.678790770957676e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.2025,
        "pred": 0.3513965730514775,
        "geo": 0.45202411863616004,
        "kin": 0.2231973869259011,
        "events": 731
      },
      {
        "samples": 451,
        "positive": 0.26489745011086474,
        "pred": 0.35321293843972773,
        "geo": 0.4779720138613712,
        "kin": 0.23846632200680323,
        "events": 943
      }
    ],
    "rates": [
      {
        "exposure": 11519.42500000001,
        "exits": 368
      },
      {
        "exposure": 2880.575,
        "exits": 363
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 938,
        "alive": 783,
        "pool": 847.4418058459045,
        "mix": 804.8093469412992
      },
      {
        "h": 5,
        "count": 930,
        "alive": 141,
        "pool": 721.5236392445051,
        "mix": 644.3083595591396
      },
      {
        "h": 10,
        "count": 918,
        "alive": 83,
        "pool": 552.5580533074145,
        "mix": 464.5438856265137
      },
      {
        "h": 20,
        "count": 893,
        "alive": 58,
        "pool": 323.5354863887415,
        "mix": 272.72221973520885
      },
      {
        "h": 40,
        "count": 841,
        "alive": 35,
        "pool": 110.39182745392276,
        "mix": 120.02380946547824
      },
      {
        "h": 80,
        "count": 756,
        "alive": 25,
        "pool": 13.025777321706828,
        "mix": 29.518624496034025
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 404,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00031562395171380597,
    "maxP": 1.910416269623738e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.2388888888888889,
        "pred": 0.35522323047667037,
        "geo": 0.4904964976583853,
        "kin": 0.2372230901823028,
        "events": 893
      },
      {
        "samples": 451,
        "positive": 0.30640243902439024,
        "pred": 0.3556280529541976,
        "geo": 0.5251863130350878,
        "kin": 0.2610294132073624,
        "events": 967
      }
    ],
    "rates": [
      {
        "exposure": 11021.149999999994,
        "exits": 450
      },
      {
        "exposure": 3378.850000000002,
        "exits": 443
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 964,
        "alive": 735,
        "pool": 851.5545119904356,
        "mix": 815.3310002508236
      },
      {
        "h": 5,
        "count": 959,
        "alive": 147,
        "pool": 703.3267871851536,
        "mix": 640.0384001100643
      },
      {
        "h": 10,
        "count": 952,
        "alive": 93,
        "pool": 512.0519813203849,
        "mix": 444.72668632634173
      },
      {
        "h": 20,
        "count": 933,
        "alive": 66,
        "pool": 269.9204870095171,
        "mix": 239.86217678589952
      },
      {
        "h": 40,
        "count": 898,
        "alive": 43,
        "pool": 75.15964962003237,
        "mix": 89.86863961410826
      },
      {
        "h": 80,
        "count": 825,
        "alive": 23,
        "pool": 5.77924051477912,
        "mix": 15.764000226507703
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 101,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00020679569787536897,
    "maxP": 7.87148124459236e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.126875,
        "pred": 0.34439661674878663,
        "geo": 0.4120169515680975,
        "kin": 0.20040415927215058,
        "events": 314
      },
      {
        "samples": 451,
        "positive": 0.14343126385809313,
        "pred": 0.3452904499719258,
        "geo": 0.4551290295654165,
        "kin": 0.22038093858790955,
        "events": 362
      }
    ],
    "rates": [
      {
        "exposure": 3622.5249999999987,
        "exits": 122
      },
      {
        "exposure": 1327.475,
        "exits": 118
      },
      {
        "exposure": 4473.35,
        "exits": 38
      },
      {
        "exposure": 476.65000000000026,
        "exits": 36
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 361,
        "alive": 361,
        "pool": 345.5947504767395,
        "mix": 325.4321912578119
      },
      {
        "h": 5,
        "count": 359,
        "alive": 75,
        "pool": 321.9172776110683,
        "mix": 279.13249346616533
      },
      {
        "h": 10,
        "count": 356,
        "alive": 44,
        "pool": 286.25275386076817,
        "mix": 220.5332543660591
      },
      {
        "h": 20,
        "count": 345,
        "alive": 32,
        "pool": 223.05832981190568,
        "mix": 145.33573324993517
      },
      {
        "h": 40,
        "count": 330,
        "alive": 20,
        "pool": 137.9471212308101,
        "mix": 81.08147158456835
      },
      {
        "h": 80,
        "count": 295,
        "alive": 14,
        "pool": 51.54890207053275,
        "mix": 38.839161113049045
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 202,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00013926003117022598,
    "maxP": 8.448797217397441e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.06256944444444444,
        "pred": 0.33999157509696304,
        "geo": 0.31826542155372156,
        "kin": 0.1598118655999508,
        "events": 252
      },
      {
        "samples": 451,
        "positive": 0.03838691796008869,
        "pred": 0.3407581512273694,
        "geo": 0.3294743481710216,
        "kin": 0.16283892901693242,
        "events": 252
      }
    ],
    "rates": [
      {
        "exposure": 4108.199999999997,
        "exits": 114
      },
      {
        "exposure": 841.8000000000002,
        "exits": 114
      },
      {
        "exposure": 4913.075000000001,
        "exits": 12
      },
      {
        "exposure": 36.92499999999984,
        "exits": 12
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 248,
        "alive": 248,
        "pool": 239.470143231877,
        "mix": 205.91366782758908
      },
      {
        "h": 5,
        "count": 245,
        "alive": 62,
        "pool": 224.47362355446452,
        "mix": 163.2636723114106
      },
      {
        "h": 10,
        "count": 243,
        "alive": 37,
        "pool": 203.9880560469167,
        "mix": 122.42225158047391
      },
      {
        "h": 20,
        "count": 233,
        "alive": 27,
        "pool": 164.19232490445984,
        "mix": 81.95816271278882
      },
      {
        "h": 40,
        "count": 221,
        "alive": 14,
        "pool": 109.74535213790092,
        "mix": 50.734210692606865
      },
      {
        "h": 80,
        "count": 192,
        "alive": 11,
        "pool": 47.346617076788355,
        "mix": 23.278614634246843
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 303,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00014777650544250953,
    "maxP": 5.737077479750496e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.1125,
        "pred": 0.34174686844776975,
        "geo": 0.3475502860621824,
        "kin": 0.17516556243810905,
        "events": 336
      },
      {
        "samples": 451,
        "positive": 0.13712583148558757,
        "pred": 0.34338056042843185,
        "geo": 0.387692297136478,
        "kin": 0.18908228117522569,
        "events": 262
      }
    ],
    "rates": [
      {
        "exposure": 3513.8499999999976,
        "exits": 138
      },
      {
        "exposure": 1436.1499999999994,
        "exits": 138
      },
      {
        "exposure": 4788.85,
        "exits": 30
      },
      {
        "exposure": 161.1499999999998,
        "exits": 30
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 261,
        "alive": 260,
        "pool": 249.09983021048262,
        "mix": 226.915947957026
      },
      {
        "h": 5,
        "count": 258,
        "alive": 55,
        "pool": 229.58949691490903,
        "mix": 184.04826070244496
      },
      {
        "h": 10,
        "count": 257,
        "alive": 37,
        "pool": 203.5156185485523,
        "mix": 136.51429372798356
      },
      {
        "h": 20,
        "count": 254,
        "alive": 25,
        "pool": 159.28062765935692,
        "mix": 82.56877721873259
      },
      {
        "h": 40,
        "count": 245,
        "alive": 21,
        "pool": 96.34397661280694,
        "mix": 39.17187947195683
      },
      {
        "h": 80,
        "count": 221,
        "alive": 16,
        "pool": 34.17505646538536,
        "mix": 16.04648392985997
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 404,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00024078399924890953,
    "maxP": 8.83182416089312e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.16208333333333333,
        "pred": 0.34589132578574877,
        "geo": 0.45485863852103886,
        "kin": 0.2196096245873006,
        "events": 356
      },
      {
        "samples": 451,
        "positive": 0.1635947893569845,
        "pred": 0.3447282029959829,
        "geo": 0.4420845971860275,
        "kin": 0.2089757933539976,
        "events": 285
      }
    ],
    "rates": [
      {
        "exposure": 3096.7250000000004,
        "exits": 140
      },
      {
        "exposure": 1853.275,
        "exits": 141
      },
      {
        "exposure": 4487.950000000001,
        "exits": 38
      },
      {
        "exposure": 462.0499999999998,
        "exits": 37
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 283,
        "alive": 283,
        "pool": 269.3475230882499,
        "mix": 252.142123976542
      },
      {
        "h": 5,
        "count": 280,
        "alive": 67,
        "pool": 247.44256440259605,
        "mix": 210.504487776155
      },
      {
        "h": 10,
        "count": 275,
        "alive": 41,
        "pool": 214.76595964906224,
        "mix": 157.20644198804132
      },
      {
        "h": 20,
        "count": 270,
        "alive": 30,
        "pool": 164.67560600958893,
        "mix": 92.1647865327146
      },
      {
        "h": 40,
        "count": 260,
        "alive": 18,
        "pool": 96.7173437009965,
        "mix": 35.511029082075154
      },
      {
        "h": 80,
        "count": 237,
        "alive": 12,
        "pool": 32.79520656361956,
        "mix": 8.245836801152208
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.0002574004904681848,
    "maxP": 1.590741427470732e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.20472222222222222,
        "pred": 0.35136692201123093,
        "geo": 0.42546115408942653,
        "kin": 0.22074727850437612,
        "events": 923
      },
      {
        "samples": 451,
        "positive": 0.2588691796008869,
        "pred": 0.35224993959368767,
        "geo": 0.43676705086630285,
        "kin": 0.22197119554648592,
        "events": 800
      }
    ],
    "rates": [
      {
        "exposure": 3133.799999999999,
        "exits": 247
      },
      {
        "exposure": 1816.199999999999,
        "exits": 243
      },
      {
        "exposure": 3881.975,
        "exits": 213
      },
      {
        "exposure": 1068.0250000000003,
        "exits": 214
      },
      {
        "exposure": 4491.125,
        "exits": 3
      },
      {
        "exposure": 8.875000000000114,
        "exits": 3
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 797,
        "alive": 733,
        "pool": 701.1068036005533,
        "mix": 632.1733095777994
      },
      {
        "h": 5,
        "count": 791,
        "alive": 169,
        "pool": 574.104741788743,
        "mix": 458.9096350146139
      },
      {
        "h": 10,
        "count": 785,
        "alive": 96,
        "pool": 413.522321785853,
        "mix": 290.9506170228263
      },
      {
        "h": 20,
        "count": 772,
        "alive": 66,
        "pool": 214.22783657739527,
        "mix": 141.1715938776021
      },
      {
        "h": 40,
        "count": 727,
        "alive": 41,
        "pool": 55.982413045124964,
        "mix": 56.606582223378524
      },
      {
        "h": 80,
        "count": 666,
        "alive": 22,
        "pool": 3.949195521639109,
        "mix": 30.19715192024615
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00032856669690032686,
    "maxP": 1.5837331446277858e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.34097222222222223,
        "pred": 0.35369874578607025,
        "geo": 0.4335622241904053,
        "kin": 0.22319755780707637,
        "events": 975
      },
      {
        "samples": 451,
        "positive": 0.3990437915742794,
        "pred": 0.35623268112224205,
        "geo": 0.4991227410188488,
        "kin": 0.25323673665502155,
        "events": 1089
      }
    ],
    "rates": [
      {
        "exposure": 2622.8749999999986,
        "exits": 224
      },
      {
        "exposure": 2327.1250000000005,
        "exits": 224
      },
      {
        "exposure": 2551.4499999999994,
        "exits": 223
      },
      {
        "exposure": 2398.5500000000006,
        "exits": 218
      },
      {
        "exposure": 4390.575,
        "exits": 44
      },
      {
        "exposure": 109.42500000000018,
        "exits": 42
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1081,
        "alive": 915,
        "pool": 944.0934463015145,
        "mix": 872.5976070419775
      },
      {
        "h": 5,
        "count": 1073,
        "alive": 187,
        "pool": 764.8441411144494,
        "mix": 660.6969087164993
      },
      {
        "h": 10,
        "count": 1058,
        "alive": 119,
        "pool": 537.5663956076363,
        "mix": 444.4713413622604
      },
      {
        "h": 20,
        "count": 1032,
        "alive": 74,
        "pool": 266.42353500431204,
        "mix": 232.7070343681762
      },
      {
        "h": 40,
        "count": 967,
        "alive": 39,
        "pool": 64.44841665920484,
        "mix": 99.18880341069166
      },
      {
        "h": 80,
        "count": 849,
        "alive": 22,
        "pool": 3.7711972336181985,
        "mix": 46.70668939156021
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 303,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00018027133398138923,
    "maxP": 4.884981308350689e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.2348611111111111,
        "pred": 0.34960697574236166,
        "geo": 0.38894383029458895,
        "kin": 0.2048987381422473,
        "events": 842
      },
      {
        "samples": 451,
        "positive": 0.25207871396895787,
        "pred": 0.35216966356099105,
        "geo": 0.4581128033628045,
        "kin": 0.2433003680932888,
        "events": 1048
      }
    ],
    "rates": [
      {
        "exposure": 3301.0250000000024,
        "exits": 256
      },
      {
        "exposure": 1648.9749999999995,
        "exits": 255
      },
      {
        "exposure": 3280.7000000000025,
        "exits": 166
      },
      {
        "exposure": 1669.3000000000006,
        "exits": 165
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1041,
        "alive": 940,
        "pool": 926.1096351892251,
        "mix": 859.8723435001314
      },
      {
        "h": 5,
        "count": 1037,
        "alive": 148,
        "pool": 774.1193782164424,
        "mix": 649.8121406527008
      },
      {
        "h": 10,
        "count": 1030,
        "alive": 90,
        "pool": 573.9784539838003,
        "mix": 418.73576218500506
      },
      {
        "h": 20,
        "count": 1013,
        "alive": 64,
        "pool": 314.5764276472047,
        "mix": 188.6546308037649
      },
      {
        "h": 40,
        "count": 988,
        "alive": 36,
        "pool": 95.27751168209463,
        "mix": 48.582905043886875
      },
      {
        "h": 80,
        "count": 891,
        "alive": 21,
        "pool": 8.285994249831353,
        "mix": 5.101142998404144
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 404,
    "kind": "random",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00023651936189287664,
    "maxP": 9.248157795127554e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.211875,
        "pred": 0.35414543749491006,
        "geo": 0.459571945632811,
        "kin": 0.22903403116611754,
        "events": 889
      },
      {
        "samples": 451,
        "positive": 0.2697477827050998,
        "pred": 0.3542034844670961,
        "geo": 0.5016265773175599,
        "kin": 0.2577442909669765,
        "events": 1064
      }
    ],
    "rates": [
      {
        "exposure": 3211.324999999999,
        "exits": 230
      },
      {
        "exposure": 1738.675,
        "exits": 227
      },
      {
        "exposure": 3965.175000000002,
        "exits": 173
      },
      {
        "exposure": 984.8249999999998,
        "exits": 171
      },
      {
        "exposure": 4228.175000000001,
        "exits": 44
      },
      {
        "exposure": 271.82499999999976,
        "exits": 44
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1063,
        "alive": 925,
        "pool": 939.528502293921,
        "mix": 874.3683967649104
      },
      {
        "h": 5,
        "count": 1059,
        "alive": 162,
        "pool": 777.7458423681509,
        "mix": 664.4349485522104
      },
      {
        "h": 10,
        "count": 1049,
        "alive": 103,
        "pool": 565.7948164005027,
        "mix": 444.2766769562074
      },
      {
        "h": 20,
        "count": 1028,
        "alive": 61,
        "pool": 299.0611967320134,
        "mix": 239.392540268766
      },
      {
        "h": 40,
        "count": 993,
        "alive": 37,
        "pool": 84.03944060001761,
        "mix": 110.59132544492559
      },
      {
        "h": 80,
        "count": 923,
        "alive": 17,
        "pool": 6.611035813619436,
        "mix": 45.69484606446339
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 101,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00011802994593431335,
    "maxP": 5.520583989948591e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.08972222222222222,
        "pred": 0.34062893367397895,
        "geo": 0.2973427058813604,
        "kin": 0.14743022665581118,
        "events": 199
      },
      {
        "samples": 451,
        "positive": 0.15500277161862527,
        "pred": 0.3446994919578023,
        "geo": 0.3818207133192028,
        "kin": 0.18231318924470455,
        "events": 247
      }
    ],
    "rates": [
      {
        "exposure": 3675.525000000001,
        "exits": 99
      },
      {
        "exposure": 1274.475,
        "exits": 100
      },
      {
        "exposure": 4950,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 244,
        "alive": 244,
        "pool": 237.34845519047633,
        "mix": 227.36646244647002
      },
      {
        "h": 5,
        "count": 242,
        "alive": 71,
        "pool": 225.84309854362309,
        "mix": 204.03526565517646
      },
      {
        "h": 10,
        "count": 238,
        "alive": 47,
        "pool": 207.2811800428384,
        "mix": 173.2178429690625
      },
      {
        "h": 20,
        "count": 236,
        "alive": 28,
        "pool": 179.0102230348952,
        "mix": 135.21022610505491
      },
      {
        "h": 40,
        "count": 229,
        "alive": 20,
        "pool": 131.7550116485861,
        "mix": 95.92942741859743
      },
      {
        "h": 80,
        "count": 203,
        "alive": 14,
        "pool": 67.19846624182243,
        "mix": 55.67728317258854
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 202,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00023615032765230323,
    "maxP": 5.81756864903582e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.13368055555555555,
        "pred": 0.34730903702007176,
        "geo": 0.4728901931262762,
        "kin": 0.2380740603460543,
        "events": 531
      },
      {
        "samples": 451,
        "positive": 0.08786031042128603,
        "pred": 0.3454469337393255,
        "geo": 0.43476659555012276,
        "kin": 0.21466796371201471,
        "events": 462
      }
    ],
    "rates": [
      {
        "exposure": 3998.875,
        "exits": 173
      },
      {
        "exposure": 951.1249999999991,
        "exits": 174
      },
      {
        "exposure": 4033.249999999999,
        "exits": 91
      },
      {
        "exposure": 916.7500000000003,
        "exits": 93
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 461,
        "alive": 461,
        "pool": 428.2246936533382,
        "mix": 379.3154356430128
      },
      {
        "h": 5,
        "count": 457,
        "alive": 81,
        "pool": 380.0521160795007,
        "mix": 289.7760971708628
      },
      {
        "h": 10,
        "count": 446,
        "alive": 54,
        "pool": 308.45283663164633,
        "mix": 197.05337899757322
      },
      {
        "h": 20,
        "count": 437,
        "alive": 43,
        "pool": 209.02068013739566,
        "mix": 112.95144737561566
      },
      {
        "h": 40,
        "count": 421,
        "alive": 34,
        "pool": 96.31584408603925,
        "mix": 47.69069504159654
      },
      {
        "h": 80,
        "count": 386,
        "alive": 21,
        "pool": 20.20312649609495,
        "mix": 10.16392960537878
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 303,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00017774243790032637,
    "maxP": 1.1304845948245656e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.20451388888888888,
        "pred": 0.3450461162605274,
        "geo": 0.3900464183133835,
        "kin": 0.18561952751774966,
        "events": 255
      },
      {
        "samples": 451,
        "positive": 0.21951219512195122,
        "pred": 0.34527059381170444,
        "geo": 0.41157360654634695,
        "kin": 0.1988874226559737,
        "events": 349
      }
    ],
    "rates": [
      {
        "exposure": 3346.8749999999995,
        "exits": 96
      },
      {
        "exposure": 1603.1249999999998,
        "exits": 96
      },
      {
        "exposure": 3629.1250000000005,
        "exits": 33
      },
      {
        "exposure": 1320.875,
        "exits": 30
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 346,
        "alive": 346,
        "pool": 333.9602949086021,
        "mix": 320.40083547215903
      },
      {
        "h": 5,
        "count": 345,
        "alive": 70,
        "pool": 315.7664159958129,
        "mix": 285.47097510750893
      },
      {
        "h": 10,
        "count": 339,
        "alive": 37,
        "pool": 283.98368066049204,
        "mix": 234.0358547691923
      },
      {
        "h": 20,
        "count": 331,
        "alive": 29,
        "pool": 232.28189731876512,
        "mix": 163.3268592613798
      },
      {
        "h": 40,
        "count": 312,
        "alive": 25,
        "pool": 153.6488577547268,
        "mix": 86.58751326409555
      },
      {
        "h": 80,
        "count": 270,
        "alive": 16,
        "pool": 65.4806901516248,
        "mix": 30.44295287756207
      }
    ]
  },
  {
    "N": 32,
    "e": 0.6,
    "seed": 404,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00023577225932288245,
    "maxP": 4.013456234019941e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.12222222222222222,
        "pred": 0.34719758849662985,
        "geo": 0.4814633997070394,
        "kin": 0.24221769799012613,
        "events": 522
      },
      {
        "samples": 451,
        "positive": 0.15569567627494457,
        "pred": 0.3452818498803851,
        "geo": 0.41469329743720845,
        "kin": 0.2044880282384415,
        "events": 318
      }
    ],
    "rates": [
      {
        "exposure": 3406.3500000000035,
        "exits": 218
      },
      {
        "exposure": 1543.6499999999996,
        "exits": 216
      },
      {
        "exposure": 4772.700000000001,
        "exits": 44
      },
      {
        "exposure": 177.3,
        "exits": 44
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 316,
        "alive": 316,
        "pool": 293.9007759446486,
        "mix": 256.3102482028565
      },
      {
        "h": 5,
        "count": 312,
        "alive": 73,
        "pool": 260.278754090173,
        "mix": 190.45608751965196
      },
      {
        "h": 10,
        "count": 306,
        "alive": 48,
        "pool": 212.9558999856641,
        "mix": 125.35642787514676
      },
      {
        "h": 20,
        "count": 298,
        "alive": 31,
        "pool": 144.32872154869798,
        "mix": 66.22098872293378
      },
      {
        "h": 40,
        "count": 290,
        "alive": 22,
        "pool": 68.02538354720153,
        "mix": 30.522411085414063
      },
      {
        "h": 80,
        "count": 264,
        "alive": 12,
        "pool": 14.526130094891492,
        "mix": 15.426219705774178
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00019003441027898305,
    "maxP": 1.0402789740737717e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.2254861111111111,
        "pred": 0.34797432854968224,
        "geo": 0.3342010052735219,
        "kin": 0.1752592769212536,
        "events": 808
      },
      {
        "samples": 451,
        "positive": 0.24341740576496673,
        "pred": 0.3488727477874132,
        "geo": 0.3825273719600866,
        "kin": 0.20277791839194373,
        "events": 850
      }
    ],
    "rates": [
      {
        "exposure": 3323.9999999999973,
        "exits": 247
      },
      {
        "exposure": 1625.9999999999998,
        "exits": 249
      },
      {
        "exposure": 3494.425000000001,
        "exits": 123
      },
      {
        "exposure": 1455.5750000000003,
        "exits": 121
      },
      {
        "exposure": 4397.575,
        "exits": 34
      },
      {
        "exposure": 102.42500000000007,
        "exits": 34
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 848,
        "alive": 760,
        "pool": 757.9810714052544,
        "mix": 687.8437960228092
      },
      {
        "h": 5,
        "count": 845,
        "alive": 166,
        "pool": 638.2825615883493,
        "mix": 516.2952538733167
      },
      {
        "h": 10,
        "count": 839,
        "alive": 96,
        "pool": 478.7122065066398,
        "mix": 340.5369036629317
      },
      {
        "h": 20,
        "count": 823,
        "alive": 63,
        "pool": 267.9322040256098,
        "mix": 174.5397906359053
      },
      {
        "h": 40,
        "count": 790,
        "alive": 41,
        "pool": 83.72926023199629,
        "mix": 70.04713026767324
      },
      {
        "h": 80,
        "count": 706,
        "alive": 20,
        "pool": 7.930581393065356,
        "mix": 26.766801751359317
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.0002555077206608155,
    "maxP": 1.1035616864774056e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0.27965277777777775,
        "pred": 0.35149046200739426,
        "geo": 0.410646287987604,
        "kin": 0.22106430587445322,
        "events": 1027
      },
      {
        "samples": 451,
        "positive": 0.26711474501108645,
        "pred": 0.35239799016126333,
        "geo": 0.4274055087359115,
        "kin": 0.22462442682170078,
        "events": 1027
      }
    ],
    "rates": [
      {
        "exposure": 2995.8749999999973,
        "exits": 319
      },
      {
        "exposure": 1954.124999999999,
        "exits": 316
      },
      {
        "exposure": 3247.0500000000006,
        "exits": 169
      },
      {
        "exposure": 1702.949999999999,
        "exits": 170
      },
      {
        "exposure": 4211.575000000001,
        "exits": 27
      },
      {
        "exposure": 288.425,
        "exits": 26
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1023,
        "alive": 912,
        "pool": 887.0096636987041,
        "mix": 828.8664442322399
      },
      {
        "h": 5,
        "count": 1013,
        "alive": 193,
        "pool": 709.155114610959,
        "mix": 608.4425787649909
      },
      {
        "h": 10,
        "count": 999,
        "alive": 117,
        "pool": 489.58609702913736,
        "mix": 380.7314781040135
      },
      {
        "h": 20,
        "count": 961,
        "alive": 67,
        "pool": 230.80784397455872,
        "mix": 177.42774038001133
      },
      {
        "h": 40,
        "count": 884,
        "alive": 38,
        "pool": 50.992536805036,
        "mix": 74.31783510239012
      },
      {
        "h": 80,
        "count": 776,
        "alive": 16,
        "pool": 2.5820843610067863,
        "mix": 35.28651242079083
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 303,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00023833041168430658,
    "maxP": 5.906386491005833e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.2182638888888889,
        "pred": 0.35009190766386517,
        "geo": 0.3724570504516907,
        "kin": 0.19972449003007445,
        "events": 907
      },
      {
        "samples": 451,
        "positive": 0.25103935698447893,
        "pred": 0.3539115743289924,
        "geo": 0.4651789466219017,
        "kin": 0.2468643090947318,
        "events": 1077
      }
    ],
    "rates": [
      {
        "exposure": 3780.1750000000015,
        "exits": 295
      },
      {
        "exposure": 1169.824999999999,
        "exits": 297
      },
      {
        "exposure": 3058.2499999999977,
        "exits": 158
      },
      {
        "exposure": 1891.749999999999,
        "exits": 157
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1077,
        "alive": 984,
        "pool": 949.5255653295732,
        "mix": 864.3926465246786
      },
      {
        "h": 5,
        "count": 1072,
        "alive": 176,
        "pool": 782.3880038301837,
        "mix": 645.9896849414497
      },
      {
        "h": 10,
        "count": 1068,
        "alive": 118,
        "pool": 568.887050078951,
        "mix": 433.73325469273504
      },
      {
        "h": 20,
        "count": 1058,
        "alive": 86,
        "pool": 300.1893343826664,
        "mix": 229.15882430023657
      },
      {
        "h": 40,
        "count": 1024,
        "alive": 54,
        "pool": 82.43642260476322,
        "mix": 92.1701506774587
      },
      {
        "h": 80,
        "count": 926,
        "alive": 24,
        "pool": 6.001355412247524,
        "mix": 43.68038911985087
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 404,
    "kind": "power",
    "a": 0.8,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00022564940849456594,
    "maxP": 8.171241461241152e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0.233125,
        "pred": 0.35012320406476416,
        "geo": 0.40461114875979415,
        "kin": 0.22133426098669687,
        "events": 966
      },
      {
        "samples": 451,
        "positive": 0.30688747228381374,
        "pred": 0.3528069646267239,
        "geo": 0.4523492260264643,
        "kin": 0.2343945478453154,
        "events": 1029
      }
    ],
    "rates": [
      {
        "exposure": 3124.3500000000035,
        "exits": 296
      },
      {
        "exposure": 1825.6499999999983,
        "exits": 296
      },
      {
        "exposure": 3485.0249999999987,
        "exits": 188
      },
      {
        "exposure": 1464.9749999999992,
        "exits": 186
      },
      {
        "exposure": 4500,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 1027,
        "alive": 944,
        "pool": 898.0543081559388,
        "mix": 841.1872155654606
      },
      {
        "h": 5,
        "count": 1019,
        "alive": 160,
        "pool": 728.6258526304368,
        "mix": 629.2259297821535
      },
      {
        "h": 10,
        "count": 1007,
        "alive": 101,
        "pool": 514.8613079201666,
        "mix": 405.92777355477
      },
      {
        "h": 20,
        "count": 984,
        "alive": 60,
        "pool": 257.227068643588,
        "mix": 199.6065344449215
      },
      {
        "h": 40,
        "count": 929,
        "alive": 33,
        "pool": 63.48320644449702,
        "mix": 85.24450294040705
      },
      {
        "h": 80,
        "count": 840,
        "alive": 18,
        "pool": 3.9225236117387983,
        "mix": 45.906342852961494
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "uniform",
    "a": 0,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.00022495285617059788,
    "maxP": 1.1435297153639112e-13,
    "W": [
      {
        "samples": 450,
        "positive": 0,
        "pred": 0.5,
        "geo": 0,
        "kin": 0,
        "events": 0
      },
      {
        "samples": 451,
        "positive": 0,
        "pred": 0.5,
        "geo": 0,
        "kin": 0,
        "events": 0
      }
    ],
    "rates": [
      {
        "exposure": 14400,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 5,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 10,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 20,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 40,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 80,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "uniform",
    "a": 0,
    "dt": 0.025,
    "T": 1200,
    "partition": 1,
    "maxErr": 0.001140367972489361,
    "maxP": 0,
    "W": [
      {
        "samples": 450,
        "positive": 0.2501388888888889,
        "pred": 0.5,
        "geo": 1.0006403434174278,
        "kin": 0.6318162020529315,
        "events": 3590
      },
      {
        "samples": 451,
        "positive": 0.24993070953436808,
        "pred": 0.5,
        "geo": 1.0006475689447938,
        "kin": 0.630730261357381,
        "events": 3596
      }
    ],
    "rates": [
      {
        "exposure": 10802.425000000072,
        "exits": 1796
      },
      {
        "exposure": 3597.5749999999975,
        "exits": 1794
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 3579,
        "alive": 1547,
        "pool": 2173.7902886262164,
        "mix": 1943.8758504429522
      },
      {
        "h": 5,
        "count": 3553,
        "alive": 0,
        "pool": 1021.4922407006568,
        "mix": 920.9659762339728
      },
      {
        "h": 10,
        "count": 3513,
        "alive": 0,
        "pool": 290.3741014707306,
        "mix": 345.38333134414415
      },
      {
        "h": 20,
        "count": 3435,
        "alive": 0,
        "pool": 23.468546869014368,
        "mix": 61.86976156028412
      },
      {
        "h": 40,
        "count": 3276,
        "alive": 0,
        "pool": 0.1529194789878757,
        "mix": 2.118851814193351
      },
      {
        "h": 80,
        "count": 2954,
        "alive": 0,
        "pool": 0.000006436478518176816,
        "mix": 0.002473126600761622
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "uniform",
    "a": 0,
    "dt": 0.025,
    "T": 1200,
    "partition": 0,
    "maxErr": 0.0003119531867538476,
    "maxP": 7.960299086562372e-14,
    "W": [
      {
        "samples": 450,
        "positive": 0,
        "pred": 0.5,
        "geo": 0,
        "kin": 0,
        "events": 0
      },
      {
        "samples": 451,
        "positive": 0,
        "pred": 0.5,
        "geo": 0,
        "kin": 0,
        "events": 0
      }
    ],
    "rates": [
      {
        "exposure": 14400,
        "exits": 0
      },
      {
        "exposure": 0,
        "exits": 0
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 5,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 10,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 20,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 40,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      },
      {
        "h": 80,
        "count": 0,
        "alive": 0,
        "pool": 0,
        "mix": 0
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "uniform",
    "a": 0,
    "dt": 0.025,
    "T": 1200,
    "partition": 1,
    "maxErr": 0.0010809244710452415,
    "maxP": 0,
    "W": [
      {
        "samples": 450,
        "positive": 0.26611111111111113,
        "pred": 0.5,
        "geo": 1.0006555025122894,
        "kin": 0.593334070773503,
        "events": 3511
      },
      {
        "samples": 451,
        "positive": 0.26496674057649666,
        "pred": 0.5,
        "geo": 1.0006561529352633,
        "kin": 0.5929540911539376,
        "events": 3507
      }
    ],
    "rates": [
      {
        "exposure": 10575.725000000086,
        "exits": 1757
      },
      {
        "exposure": 3824.274999999993,
        "exits": 1755
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 3494,
        "alive": 2321,
        "pool": 2145.278614026651,
        "mix": 1950.5250544525977
      },
      {
        "h": 5,
        "count": 3470,
        "alive": 0,
        "pool": 1025.0179755047309,
        "mix": 931.6034797105043
      },
      {
        "h": 10,
        "count": 3429,
        "alive": 0,
        "pool": 299.2068270660294,
        "mix": 343.06541405828585
      },
      {
        "h": 20,
        "count": 3352,
        "alive": 0,
        "pool": 25.52184325743705,
        "mix": 60.601620110316524
      },
      {
        "h": 40,
        "count": 3195,
        "alive": 0,
        "pool": 0.1852195892743825,
        "mix": 2.077383221872992
      },
      {
        "h": 80,
        "count": 2885,
        "alive": 0,
        "pool": 0.000009695672246498412,
        "mix": 0.002440280570924123
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.0125,
    "T": 300,
    "partition": 0,
    "maxErr": 0.000039322393931377306,
    "maxP": 8.737455203799982e-14,
    "W": [
      {
        "samples": 113,
        "positive": 0.040099557522123894,
        "pred": 0.3387399925169972,
        "geo": 0.25770433742366694,
        "kin": 0.12522769074148668,
        "events": 66
      },
      {
        "samples": 113,
        "positive": 0.11919247787610619,
        "pred": 0.3454417284680754,
        "geo": 0.3481449701726295,
        "kin": 0.17098098982649407,
        "events": 106
      }
    ],
    "rates": [
      {
        "exposure": 3454.4874999999997,
        "exits": 34
      },
      {
        "exposure": 145.5125,
        "exits": 32
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 106,
        "alive": 102,
        "pool": 102.18372591272775,
        "mix": 85.77047446674553
      },
      {
        "h": 5,
        "count": 103,
        "alive": 28,
        "pool": 93.97815123312702,
        "mix": 64.62993060757816
      },
      {
        "h": 10,
        "count": 99,
        "alive": 16,
        "pool": 82.41657064854871,
        "mix": 49.15667025265506
      },
      {
        "h": 20,
        "count": 90,
        "alive": 11,
        "pool": 62.37365580777979,
        "mix": 36.70372228958829
      },
      {
        "h": 40,
        "count": 66,
        "alive": 4,
        "pool": 31.70014987192678,
        "mix": 21.591145750019262
      },
      {
        "h": 80,
        "count": 24,
        "alive": 1,
        "pool": 5.536636374119106,
        "mix": 5.4604165041293
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.0125,
    "T": 300,
    "partition": 0,
    "maxErr": 0.00005765226501031062,
    "maxP": 7.527312106958561e-14,
    "W": [
      {
        "samples": 113,
        "positive": 0.15293141592920353,
        "pred": 0.35013245643675744,
        "geo": 0.4403538345315511,
        "kin": 0.22271505038700593,
        "events": 220
      },
      {
        "samples": 113,
        "positive": 0.22483407079646017,
        "pred": 0.3563954026519345,
        "geo": 0.5455916479941316,
        "kin": 0.2710299600383068,
        "events": 289
      }
    ],
    "rates": [
      {
        "exposure": 3060.1875000000005,
        "exits": 110
      },
      {
        "exposure": 539.8125,
        "exits": 110
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 285,
        "alive": 228,
        "pool": 252.21123185493713,
        "mix": 227.01931841384442
      },
      {
        "h": 5,
        "count": 280,
        "alive": 42,
        "pool": 206.27991303875203,
        "mix": 167.03545179208467
      },
      {
        "h": 10,
        "count": 272,
        "alive": 24,
        "pool": 147.62731487666855,
        "mix": 111.52406246158975
      },
      {
        "h": 20,
        "count": 250,
        "alive": 13,
        "pool": 73.64370707752637,
        "mix": 62.563065082436594
      },
      {
        "h": 40,
        "count": 193,
        "alive": 4,
        "pool": 16.74744558846833,
        "mix": 22.58551782176319
      },
      {
        "h": 80,
        "count": 89,
        "alive": 2,
        "pool": 0.6701507987528521,
        "mix": 2.3679639184840746
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 101,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.00625,
    "T": 300,
    "partition": 0,
    "maxErr": 0.000011411466042295556,
    "maxP": 7.505107646466058e-14,
    "W": [
      {
        "samples": 113,
        "positive": 0.04286504424778761,
        "pred": 0.3365724252560592,
        "geo": 0.22268838351050071,
        "kin": 0.1107666986925565,
        "events": 58
      },
      {
        "samples": 113,
        "positive": 0.05254424778761062,
        "pred": 0.3400724128311708,
        "geo": 0.28919538318410043,
        "kin": 0.1451972416510821,
        "events": 70
      }
    ],
    "rates": [
      {
        "exposure": 3451.2437499999996,
        "exits": 29
      },
      {
        "exposure": 148.75624999999997,
        "exits": 29
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 67,
        "alive": 57,
        "pool": 64.87552261451957,
        "mix": 55.472296773902805
      },
      {
        "h": 5,
        "count": 65,
        "alive": 11,
        "pool": 59.96923701611863,
        "mix": 43.133881181542094
      },
      {
        "h": 10,
        "count": 62,
        "alive": 5,
        "pool": 52.77424427794465,
        "mix": 32.914291245111514
      },
      {
        "h": 20,
        "count": 60,
        "alive": 2,
        "pool": 43.47222985080382,
        "mix": 25.96707862836577
      },
      {
        "h": 40,
        "count": 48,
        "alive": 2,
        "pool": 25.19779690934832,
        "mix": 16.444775774375824
      },
      {
        "h": 80,
        "count": 17,
        "alive": 0,
        "pool": 4.684805761476114,
        "mix": 4.08458644471113
      }
    ]
  },
  {
    "N": 32,
    "e": 1.2,
    "seed": 202,
    "kind": "uniform",
    "a": 0.8,
    "dt": 0.00625,
    "T": 300,
    "partition": 0,
    "maxErr": 0.000012419865427400664,
    "maxP": 9.43689570931383e-14,
    "W": [
      {
        "samples": 113,
        "positive": 0.08517699115044247,
        "pred": 0.3487145541513374,
        "geo": 0.42473442693272145,
        "kin": 0.22008171911843355,
        "events": 169
      },
      {
        "samples": 113,
        "positive": 0.14712389380530974,
        "pred": 0.3587503914958331,
        "geo": 0.5676125939166944,
        "kin": 0.28113242541231187,
        "events": 305
      }
    ],
    "rates": [
      {
        "exposure": 3295.899999999999,
        "exits": 85
      },
      {
        "exposure": 304.1,
        "exits": 84
      }
    ],
    "survival": [
      {
        "h": 2,
        "count": 300,
        "alive": 270,
        "pool": 273.1151731167412,
        "mix": 228.04159352207432
      },
      {
        "h": 5,
        "count": 290,
        "alive": 45,
        "pool": 229.32924011227274,
        "mix": 162.64028191173043
      },
      {
        "h": 10,
        "count": 278,
        "alive": 30,
        "pool": 173.84718552902814,
        "mix": 114.76062607078833
      },
      {
        "h": 20,
        "count": 254,
        "alive": 17,
        "pool": 99.32977530609833,
        "mix": 76.32893315748052
      },
      {
        "h": 40,
        "count": 183,
        "alive": 8,
        "pool": 27.986111662407048,
        "mix": 32.43765423994997
      },
      {
        "h": 80,
        "count": 80,
        "alive": 2,
        "pool": 1.8709963175507662,
        "mix": 4.8279250044389075
      }
    ]
  }
]
```
