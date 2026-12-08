# PCT151 — autonomous compliant-contact event clock
2026-12-08. Threshold lane; manager handoff M153. Prior PCT150 (1db484b5), BOARD M153, AGENTS, leading state/log/protocol/continuity and unrelated CI run 47977104014 inspected. Prior barrier retained; no changes to schedules, gates, other lanes or protected files. Historical archive incomplete.

Hypothesis: after initialization, autonomous opening/reclosing might generate a persistent log-time event clock. Distinguish this from merely applying a logarithmic coordinate to ordinary events. Same guided unilateral contact Hamiltonian and units as PCT150, fixed compression, F0=dbar=m=1; E/N=.35 (chosen not fitted), zero momentum, periodic N=16 or 32; force exponent p=1 or 1.5; regular, shuffled power-law and seeded random overlaps. No arithmetic modes. Equal extra energy density for each comparison; absolute energy differs with size. Localized preparation control, three timestep refinements. Velocity Verlet; interpolate crossing time within drift, count every contact opening, including simultaneous events at distinct contacts, not independent draws. Interval quantiles refer to completed same-contact opening-to-opening gaps wholly after t=20; no treatment of right censoring. Check total compression, momentum, Hamiltonian and opening-minus-closing identity. Physical interpretation is guided compliant links; no particle ordering guarantee for point masses.

Log clock tau=log(t/t_ref), so dN/dtau=t*dN/dt. A constant event intensity in tau predicts equal counts in successive octave intervals [20,40),[40,80),[80,160),[160,320); constant physical-time intensity predicts ratios 1:2:4:8; intermediate power-law rate t^-0.5 predicts ratios 1:sqrt(2):2:2sqrt(2). Independent conditional event-time controls sample these bin probabilities with the same pooled number of events (not a calibrated stochastic model for correlated contacts). No exponent imposed on dynamics. Falsifiable bench test: detect signed contact compression in a closed low-loss guided chain, calibrate material and energy first, compare octave counts and repeat with shifted launch time and longer observation. A coordinate change alone cannot establish a physical clock.

Executed local JavaScript, 30 trajectories including controls and three refined runs. All programmed conservation and event-accounting assertions passed. Pooled random preparation counts 763, 1501, 3043, 6208; final/initial physical rate ratio 1.017038007863696. Controls and individual measurements below. No universal arithmetic spectrum identified. This finite experiment tests only the constant-log-intensity candidate, not all possible logarithmic spectral structure or RH-as-physics. Finite periodic network, two seeds, selected energy and force laws, correlated and censored events, no empirical calibration, CI or independent replay. Refinement is statistical not trajectory convergence over chaotic long times. No formal significance inference from pooled event counts. Manager handoff via this note; no direct dispatch.

## Reproduction
Save as pct151.js and execute node pct151.js.
~~~js
function experiment(){
 const sum=a=>a.reduce((s,v)=>s+v,0);
 function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)}
 const bins=[20,40,80,160,320],rows=[];
 function sim(N,p,kind,seed,prep,dt){
  const r=rng(seed);let d=Array.from({length:N},(_,i)=>kind==="uniform"?1:kind==="power"?((i+1)/N)**(-.65):Math.exp(2*(r()-.5)));
  if(kind==="power")for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[d[i],d[j]]=[d[j],d[i]]}
  let norm=N/sum(d);d=d.map(x=>x*norm);const k=d.map(x=>x**(-p)),x=d.slice(),E=.35*N,U0=N/(p+1);
  let v=Array.from({length:N},()=>r()-.5);if(prep==="local"){v.fill(0);v[0]=-1;v[1]=1}let m=sum(v)/N;v=v.map(z=>z-m);let scale=Math.sqrt(2*E/sum(v.map(z=>z*z)));v=v.map(z=>z*scale);
  let f=Array(N).fill(0),a=f.slice(),prev=x.slice(),last=Array(N).fill(-1),counts=[0,0,0,0],closes=[0,0,0,0],intervals=[],maxEnergy=0,maxP=0,maxC=0,open=0,close=0;
  function acc(){for(let i=0;i<N;i++)f[i]=k[i]*Math.max(x[i],0)**p;for(let i=0;i<N;i++)a[i]=f[(i+N-1)%N]-f[i]}
  acc();
  for(let n=1;n<=Math.round(320/dt);n++){
   for(let i=0;i<N;i++)v[i]+=dt*a[i]/2;
   for(let i=0;i<N;i++){prev[i]=x[i];x[i]+=dt*(v[i]-v[(i+1)%N]);if((prev[i]>0)!==(x[i]>0)){
    const t=(n-1+prev[i]/(prev[i]-x[i]))*dt;const b=bins.findIndex(z=>z>t)-1;
    if(x[i]<=0){open++;if(b>=0){counts[b]++;if(last[i]>=20)intervals.push(t-last[i])}last[i]=t}
    else{close++;if(b>=0)closes[b]++}
   }}
   acc();for(let i=0;i<N;i++)v[i]+=dt*a[i]/2;
   if(n%20===0){let H=sum(v.map(z=>z*z))/2+sum(x.map((z,i)=>k[i]*Math.max(z,0)**(p+1)/(p+1)))-U0;maxEnergy=Math.max(maxEnergy,Math.abs(H/E-1));maxP=Math.max(maxP,Math.abs(sum(v)));maxC=Math.max(maxC,Math.abs(sum(x)-N))}
  }
  if(open-close!==x.filter(z=>z<=0).length||maxEnergy>.003||maxP>1e-9||maxC>1e-8)throw Error(JSON.stringify({open,close,maxEnergy,maxP,maxC,N,p,kind,seed,prep,dt}));
  intervals.sort((a,b)=>a-b);return {N,p,kind,seed,prep,dt,counts,closes,open,close,maxEnergy,maxP,maxC,intervalN:intervals.length,intervalMedian:intervals[Math.floor(intervals.length/2)]??null,intervalP90:intervals[Math.floor(intervals.length*.9)]??null};
 }
 for(const N of [16,32])for(const p of [1,1.5])for(const kind of ["uniform","power","random"])for(const seed of [151,152])rows.push(sim(N,p,kind,seed,"random",.01));
 for(const kind of ["uniform","power","random"])rows.push(sim(32,1.5,kind,151,"local",.01));
 for(const kind of ["uniform","power","random"])rows.push(sim(32,1.5,kind,151,"random",.005));
 function summarize(rs){let c=[0,0,0,0];for(const r of rs)for(let j=0;j<4;j++)c[j]+=r.counts[j];let n=sum(c);return {runs:rs.length,counts:c,n,rates:c.map((x,i)=>x/(bins[i+1]-bins[i])),lastFirstRate:c[0]?c[3]/c[0]/8:null,proportions:c.map(x=>x/n)}}
 const base=rows.filter(r=>r.dt===.01&&r.prep==="random"),group={all:summarize(base)};
 for(const kind of ["uniform","power","random"])group[kind]=summarize(base.filter(r=>r.kind===kind));
 group.local=summarize(rows.filter(r=>r.prep==="local"));group.refined=summarize(rows.filter(r=>r.dt===.005));group.refinementBaseline=summarize(base.filter(r=>r.N===32&&r.p===1.5&&r.seed===151));
 const controls={};for(const beta of [0,.5,1]){const weights=bins.slice(1).map((b,i)=>beta===1?Math.log(b/bins[i]):(b**(1-beta)-bins[i]**(1-beta))/(1-beta));let total=sum(weights),r=rng(300+beta*2),c=[0,0,0,0];for(let j=0;j<group.all.n;j++){let u=r()*total,i=0;while(i<3&&u>=weights[i]){u-=weights[i];i++}c[i]++}controls[beta]={expected:weights.map(z=>z/total),sample:c,proportions:c.map(z=>z/group.all.n)}}
 return {bins,group,controls,maxEnergy:Math.max(...rows.map(r=>r.maxEnergy)),maxP:Math.max(...rows.map(r=>r.maxP)),maxC:Math.max(...rows.map(r=>r.maxC)),rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Executed outputs
~~~json
{
  "bins": [
    20,
    40,
    80,
    160,
    320
  ],
  "group": {
    "all": {
      "runs": 24,
      "counts": [
        763,
        1501,
        3043,
        6208
      ],
      "n": 11515,
      "rates": [
        38.15,
        37.525,
        38.0375,
        38.8
      ],
      "lastFirstRate": 1.017038007863696,
      "proportions": [
        0.0662613981762918,
        0.13035171515414676,
        0.2642640034737299,
        0.5391228831958316
      ]
    },
    "uniform": {
      "runs": 8,
      "counts": [
        181,
        330,
        695,
        1334
      ],
      "n": 2540,
      "rates": [
        9.05,
        8.25,
        8.6875,
        8.3375
      ],
      "lastFirstRate": 0.9212707182320442,
      "proportions": [
        0.07125984251968503,
        0.12992125984251968,
        0.2736220472440945,
        0.5251968503937008
      ]
    },
    "power": {
      "runs": 8,
      "counts": [
        286,
        587,
        1196,
        2352
      ],
      "n": 4421,
      "rates": [
        14.3,
        14.675,
        14.95,
        14.7
      ],
      "lastFirstRate": 1.027972027972028,
      "proportions": [
        0.064691246324361,
        0.13277539018321646,
        0.2705270300836915,
        0.532006333408731
      ]
    },
    "random": {
      "runs": 8,
      "counts": [
        296,
        584,
        1152,
        2522
      ],
      "n": 4554,
      "rates": [
        14.8,
        14.6,
        14.4,
        15.7625
      ],
      "lastFirstRate": 1.0650337837837838,
      "proportions": [
        0.06499780412823891,
        0.1282389108476065,
        0.25296442687747034,
        0.5537988581466843
      ]
    },
    "local": {
      "runs": 3,
      "counts": [
        79,
        169,
        426,
        884
      ],
      "n": 1558,
      "rates": [
        3.95,
        4.225,
        5.325,
        5.525
      ],
      "lastFirstRate": 1.3987341772151898,
      "proportions": [
        0.050706033376123234,
        0.10847240051347883,
        0.2734274711168164,
        0.5673940949935815
      ]
    },
    "refined": {
      "runs": 3,
      "counts": [
        100,
        229,
        454,
        895
      ],
      "n": 1678,
      "rates": [
        5,
        5.725,
        5.675,
        5.59375
      ],
      "lastFirstRate": 1.11875,
      "proportions": [
        0.05959475566150179,
        0.1364719904648391,
        0.27056019070321813,
        0.533373063170441
      ]
    },
    "refinementBaseline": {
      "runs": 3,
      "counts": [
        100,
        229,
        459,
        957
      ],
      "n": 1745,
      "rates": [
        5,
        5.725,
        5.7375,
        5.98125
      ],
      "lastFirstRate": 1.19625,
      "proportions": [
        0.05730659025787966,
        0.13123209169054442,
        0.2630372492836676,
        0.5484240687679083
      ]
    }
  },
  "controls": {
    "0": {
      "expected": [
        0.06666666666666667,
        0.13333333333333333,
        0.26666666666666666,
        0.5333333333333333
      ],
      "sample": [
        728,
        1572,
        2972,
        6243
      ],
      "proportions": [
        0.06322188449848025,
        0.13651758575770734,
        0.25809813287016936,
        0.5421623968736431
      ]
    },
    "1": {
      "expected": [
        0.25,
        0.25,
        0.25,
        0.25
      ],
      "sample": [
        2917,
        2920,
        2823,
        2855
      ],
      "proportions": [
        0.2533217542336083,
        0.2535822839774208,
        0.2451584889274859,
        0.24793747286148501
      ]
    },
    "0.5": {
      "expected": [
        0.13807118745769836,
        0.19526214587563498,
        0.2761423749153967,
        0.39052429175126996
      ],
      "sample": [
        1581,
        2312,
        3096,
        4526
      ],
      "proportions": [
        0.1372991749891446,
        0.20078158923143727,
        0.26886669561441595,
        0.3930525401650022
      ]
    }
  },
  "maxEnergy": 0.00013765568039225684,
  "maxP": 1.0605405442731808e-13,
  "maxC": 2.1671553440683056e-13,
  "rows": [
    {
      "N": 16,
      "p": 1,
      "kind": "uniform",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        17,
        35,
        71,
        103
      ],
      "closes": [
        17,
        36,
        70,
        103
      ],
      "open": 243,
      "close": 242,
      "maxEnergy": 0.00006653166712289327,
      "maxP": 5.284661597215745e-14,
      "maxC": 6.572520305780927e-14,
      "intervalN": 210,
      "intervalMedian": 15.914710731948247,
      "intervalP90": 42.025836653661486
    },
    {
      "N": 16,
      "p": 1,
      "kind": "uniform",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        18,
        32,
        70,
        140
      ],
      "closes": [
        18,
        32,
        70,
        141
      ],
      "open": 278,
      "close": 278,
      "maxEnergy": 0.00006247935378178582,
      "maxP": 4.0967229608668276e-14,
      "maxC": 2.4868995751603507e-14,
      "intervalN": 244,
      "intervalMedian": 12.83642713806671,
      "intervalP90": 34.712261987829095
    },
    {
      "N": 16,
      "p": 1,
      "kind": "power",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        31,
        59,
        135,
        230
      ],
      "closes": [
        31,
        59,
        135,
        231
      ],
      "open": 478,
      "close": 478,
      "maxEnergy": 0.00011970952608708618,
      "maxP": 2.9531932455029164e-14,
      "maxC": 5.3290705182007514e-14,
      "intervalN": 440,
      "intervalMedian": 5.489647040739072,
      "intervalP90": 17.022124607412735
    },
    {
      "N": 16,
      "p": 1,
      "kind": "power",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        21,
        47,
        83,
        218
      ],
      "closes": [
        21,
        46,
        82,
        220
      ],
      "open": 397,
      "close": 397,
      "maxEnergy": 0.00009651827058343443,
      "maxP": 1.9872992140790302e-14,
      "maxC": 2.6645352591003757e-14,
      "intervalN": 354,
      "intervalMedian": 5.683490264494992,
      "intervalP90": 19.170716570823714
    },
    {
      "N": 16,
      "p": 1,
      "kind": "random",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        28,
        55,
        110,
        248
      ],
      "closes": [
        26,
        57,
        111,
        247
      ],
      "open": 467,
      "close": 466,
      "maxEnergy": 0.00013765568039225684,
      "maxP": 3.6914915568786455e-14,
      "maxC": 7.638334409421077e-14,
      "intervalN": 428,
      "intervalMedian": 5.984689901768931,
      "intervalP90": 15.193233559137411
    },
    {
      "N": 16,
      "p": 1,
      "kind": "random",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        22,
        50,
        74,
        190
      ],
      "closes": [
        21,
        50,
        73,
        191
      ],
      "open": 358,
      "close": 356,
      "maxEnergy": 0.000050490386118040576,
      "maxP": 3.0531133177191805e-14,
      "maxC": 5.1514348342607263e-14,
      "intervalN": 322,
      "intervalMedian": 4.830682393292818,
      "intervalP90": 20.326149830300423
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        11,
        27,
        53,
        84
      ],
      "closes": [
        12,
        27,
        53,
        83
      ],
      "open": 189,
      "close": 188,
      "maxEnergy": 0.0000741084408151238,
      "maxP": 4.08006961549745e-14,
      "maxC": 7.283063041541027e-14,
      "intervalN": 159,
      "intervalMedian": 20.528109754933787,
      "intervalP90": 50.2969179710195
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "uniform",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        12,
        27,
        51,
        107
      ],
      "closes": [
        12,
        26,
        52,
        106
      ],
      "open": 209,
      "close": 208,
      "maxEnergy": 0.00008411566244781454,
      "maxP": 5.306866057708248e-14,
      "maxC": 2.4868995751603507e-14,
      "intervalN": 181,
      "intervalMedian": 13.949811451727754,
      "intervalP90": 40.777843779266306
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        24,
        48,
        91,
        167
      ],
      "closes": [
        25,
        48,
        92,
        166
      ],
      "open": 352,
      "close": 351,
      "maxEnergy": 0.00009497353418819188,
      "maxP": 5.834221994405198e-14,
      "maxC": 8.348877145181177e-14,
      "intervalN": 316,
      "intervalMedian": 6.526528053710862,
      "intervalP90": 26.520424200302756
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "power",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        23,
        50,
        92,
        172
      ],
      "closes": [
        22,
        51,
        92,
        172
      ],
      "open": 360,
      "close": 359,
      "maxEnergy": 0.00008950176988142822,
      "maxP": 6.217248937900877e-14,
      "maxC": 6.927791673660977e-14,
      "intervalN": 322,
      "intervalMedian": 5.106883445309194,
      "intervalP90": 27.50392652773371
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        20,
        48,
        110,
        198
      ],
      "closes": [
        21,
        49,
        110,
        198
      ],
      "open": 403,
      "close": 403,
      "maxEnergy": 0.00010791768124240875,
      "maxP": 2.4591439995447217e-14,
      "maxC": 6.750155989720952e-14,
      "intervalN": 363,
      "intervalMedian": 4.118666885165197,
      "intervalP90": 19.121977364848448
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "random",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        24,
        52,
        75,
        222
      ],
      "closes": [
        24,
        53,
        74,
        222
      ],
      "open": 393,
      "close": 392,
      "maxEnergy": 0.00007788112055950869,
      "maxP": 4.1661118999059e-14,
      "maxC": 1.438849039914203e-13,
      "intervalN": 359,
      "intervalMedian": 3.6318865246129732,
      "intervalP90": 16.361993159818184
    },
    {
      "N": 32,
      "p": 1,
      "kind": "uniform",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        31,
        59,
        129,
        287
      ],
      "closes": [
        31,
        60,
        127,
        290
      ],
      "open": 542,
      "close": 542,
      "maxEnergy": 0.00003716939685527443,
      "maxP": 4.093253513914874e-14,
      "maxC": 1.1368683772161603e-13,
      "intervalN": 474,
      "intervalMedian": 13.151768458765332,
      "intervalP90": 35.15265364051538
    },
    {
      "N": 32,
      "p": 1,
      "kind": "uniform",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        46,
        59,
        134,
        241
      ],
      "closes": [
        46,
        60,
        136,
        241
      ],
      "open": 516,
      "close": 516,
      "maxEnergy": 0.00004520061398438635,
      "maxP": 6.727951529228449e-14,
      "maxC": 5.684341886080802e-14,
      "intervalN": 448,
      "intervalMedian": 13.650344401489349,
      "intervalP90": 40.04062409344402
    },
    {
      "N": 32,
      "p": 1,
      "kind": "power",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        52,
        83,
        191,
        388
      ],
      "closes": [
        51,
        86,
        190,
        388
      ],
      "open": 757,
      "close": 755,
      "maxEnergy": 0.00006390333162697992,
      "maxP": 6.683542608243442e-14,
      "maxC": 1.2434497875801753e-13,
      "intervalN": 685,
      "intervalMedian": 7.544721130967787,
      "intervalP90": 24.316600324310258
    },
    {
      "N": 32,
      "p": 1,
      "kind": "power",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        59,
        123,
        221,
        415
      ],
      "closes": [
        59,
        125,
        218,
        417
      ],
      "open": 869,
      "close": 867,
      "maxEnergy": 0.00007712049222119433,
      "maxP": 5.821038095987774e-14,
      "maxC": 1.7408297026122455e-13,
      "intervalN": 788,
      "intervalMedian": 5.364284473708324,
      "intervalP90": 23.855369955432224
    },
    {
      "N": 32,
      "p": 1,
      "kind": "random",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        64,
        114,
        207,
        429
      ],
      "closes": [
        62,
        117,
        205,
        431
      ],
      "open": 865,
      "close": 864,
      "maxEnergy": 0.00011205717025863926,
      "maxP": 3.727573805178963e-14,
      "maxC": 3.907985046680551e-14,
      "intervalN": 782,
      "intervalMedian": 5.086008192838676,
      "intervalP90": 20.004769138465363
    },
    {
      "N": 32,
      "p": 1,
      "kind": "random",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        50,
        108,
        205,
        480
      ],
      "closes": [
        47,
        108,
        208,
        481
      ],
      "open": 890,
      "close": 889,
      "maxEnergy": 0.0001283723713891849,
      "maxP": 8.526512829121202e-14,
      "maxC": 9.237055564881302e-14,
      "intervalN": 811,
      "intervalMedian": 4.350448111851364,
      "intervalP90": 19.22340998384803
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        22,
        44,
        85,
        166
      ],
      "closes": [
        23,
        44,
        85,
        166
      ],
      "open": 339,
      "close": 339,
      "maxEnergy": 0.0000564858047167327,
      "maxP": 6.306066779870889e-14,
      "maxC": 9.592326932761353e-14,
      "intervalN": 285,
      "intervalMedian": 21.489006846661006,
      "intervalP90": 54.32954838272542
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        24,
        47,
        102,
        206
      ],
      "closes": [
        25,
        45,
        102,
        208
      ],
      "open": 405,
      "close": 405,
      "maxEnergy": 0.00006471345833181097,
      "maxP": 8.934519790670947e-14,
      "maxC": 5.3290705182007514e-14,
      "intervalN": 347,
      "intervalMedian": 15.980744425706405,
      "intervalP90": 49.162422428466144
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        30,
        101,
        195,
        401
      ],
      "closes": [
        29,
        102,
        194,
        401
      ],
      "open": 763,
      "close": 760,
      "maxEnergy": 0.00008126081357584525,
      "maxP": 6.189493362285248e-14,
      "maxC": 1.0658141036401503e-13,
      "intervalN": 698,
      "intervalMedian": 6.079772720245131,
      "intervalP90": 21.128703694842343
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        46,
        76,
        188,
        361
      ],
      "closes": [
        47,
        75,
        187,
        361
      ],
      "open": 715,
      "close": 712,
      "maxEnergy": 0.00008376808650667478,
      "maxP": 8.038014698286133e-14,
      "maxC": 1.0658141036401503e-13,
      "intervalN": 642,
      "intervalMedian": 5.991680277707076,
      "intervalP90": 24.824899540798512
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        48,
        84,
        179,
        390
      ],
      "closes": [
        50,
        82,
        181,
        390
      ],
      "open": 743,
      "close": 743,
      "maxEnergy": 0.00008629488292988263,
      "maxP": 5.484501741648273e-14,
      "maxC": 8.526512829121202e-14,
      "intervalN": 673,
      "intervalMedian": 5.144250750864273,
      "intervalP90": 20.870312272117317
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 152,
      "prep": "random",
      "dt": 0.01,
      "counts": [
        40,
        73,
        192,
        365
      ],
      "closes": [
        40,
        72,
        191,
        363
      ],
      "open": 716,
      "close": 711,
      "maxEnergy": 0.0000868984999145006,
      "maxP": 2.919886554764162e-14,
      "maxC": 8.881784197001252e-14,
      "intervalN": 641,
      "intervalMedian": 3.9005061756469104,
      "intervalP90": 21.802882049994935
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "prep": "local",
      "dt": 0.01,
      "counts": [
        11,
        29,
        59,
        108
      ],
      "closes": [
        11,
        29,
        59,
        108
      ],
      "open": 217,
      "close": 217,
      "maxEnergy": 0.00008524731162617982,
      "maxP": 1.9845236565174673e-15,
      "maxC": 9.947598300641403e-14,
      "intervalN": 175,
      "intervalMedian": 20.941779185732997,
      "intervalP90": 81.26118835664869
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "prep": "local",
      "dt": 0.01,
      "counts": [
        32,
        56,
        198,
        376
      ],
      "closes": [
        29,
        58,
        198,
        373
      ],
      "open": 683,
      "close": 679,
      "maxEnergy": 0.000136248850115539,
      "maxP": 3.375077994860476e-14,
      "maxC": 1.3855583347321954e-13,
      "intervalN": 631,
      "intervalMedian": 5.500871443642268,
      "intervalP90": 26.642469856908832
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "prep": "local",
      "dt": 0.01,
      "counts": [
        36,
        84,
        169,
        400
      ],
      "closes": [
        35,
        83,
        170,
        400
      ],
      "open": 724,
      "close": 723,
      "maxEnergy": 0.00013539308602061872,
      "maxP": 7.541189894766376e-14,
      "maxC": 1.1368683772161603e-13,
      "intervalN": 660,
      "intervalMedian": 5.228245433964844,
      "intervalP90": 21.86922918562479
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "prep": "random",
      "dt": 0.005,
      "counts": [
        22,
        44,
        85,
        164
      ],
      "closes": [
        23,
        44,
        85,
        164
      ],
      "open": 337,
      "close": 337,
      "maxEnergy": 0.000014565241093889014,
      "maxP": 5.762057497804562e-14,
      "maxC": 1.0658141036401503e-13,
      "intervalN": 283,
      "intervalMedian": 21.684845640704424,
      "intervalP90": 54.331100206977226
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "prep": "random",
      "dt": 0.005,
      "counts": [
        30,
        100,
        187,
        392
      ],
      "closes": [
        29,
        101,
        188,
        389
      ],
      "open": 745,
      "close": 741,
      "maxEnergy": 0.000018199646688366045,
      "maxP": 8.770761894538737e-14,
      "maxC": 9.237055564881302e-14,
      "intervalN": 679,
      "intervalMedian": 5.806585278039563,
      "intervalP90": 24.1471808563796
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "prep": "random",
      "dt": 0.005,
      "counts": [
        48,
        85,
        182,
        339
      ],
      "closes": [
        50,
        83,
        183,
        339
      ],
      "open": 695,
      "close": 694,
      "maxEnergy": 0.000022351828485200897,
      "maxP": 1.0605405442731808e-13,
      "maxC": 2.1671553440683056e-13,
      "intervalN": 625,
      "intervalMedian": 5.4052546351984745,
      "intervalP90": 21.984884023665302
    }
  ]
}
~~~

RESUME HERE: Test whether event correlation spectrum in physical time has robust features beyond ordinary contact oscillations and recurrence, using matched surrogate processes preserving single-contact gap distributions and independent material/size controls. No zeta fitting. P1/G1 OPEN; no substantial new fundamental discovery or decisive broad falsification.
