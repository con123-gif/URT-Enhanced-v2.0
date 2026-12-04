# AS73 — broadband autonomous ring: energy dependence and arithmetic discriminator (2026-12-04)

Manager handoff: continuation of AS72_DYNAMIC_ANHARMONIC_RING_RECEIVER.md (cd890f2d84797723ef0e2eb6748a1b6077e28834). Read root AGENTS, first portions of state/log/protocol/continuity, board and CI summary (unrelated checks PASS at 53d327c). Not a complete archive audit. Separate RH physics-first lane, no Cathedral gate, protected workflow or shared board edits. P1/G1 remain open.

Hypothesis: unprepared broadband excitation of the AS71/72 reciprocal nonlinear ring might reveal a robust arithmetic mode hierarchy without setting arithmetic frequencies. Controls: ordinary quartic elastic ring, uniform strain, three randomly drawn strain patterns each with and without forced zero sum, four centered power-law profiles. Four independently drawn isotropic normalized Gaussian momentum directions shared across controls. Start all q=0 and x=r; this is random momentum excitation, not a thermal ensemble or generic random phase-space preparation. Total energy H=n e for e=.125,.5,2. No receiver this run, isolating intrinsic response. All material constants chosen, not fitted. In units t0=sqrt(m/k), q0=sqrt(E0/k), with dimensionless x and energy E0, H=sum_i [(px_i²+pq_i²+(x_i-r_i)²+(exp(x_i/2)q_i-exp(-x_i/2)q_(i-1))²)/2+g q_i^4/4], g=.25. Ordinary control replaces exponential link factors by 1; its strain oscillators decouple. Hamiltonian gradients give reciprocal autonomous dynamics and exact dH/dt=0. For uniform r=0, linearizing at q=0,x=0 gives the ordinary ring frequencies 2|sin(pi k/n)| plus independent unit strain oscillators. This is an exact low-energy competing explanation; does not assume any arithmetic spectrum. A zero linear mode is lifted at finite excitation by the quartic term. No zeta or prime data used until postprocessing.

Measurement: sum of individual q-velocity Hann periodograms, normalized per trajectory, then averaged across four initial directions and across profiles as indicated. Angular frequency resolution 2pi/204.8=.03068; not a resolved infinite spectrum. Compare medians and 10/90 percentiles. Exact discrete energy accounting checked against initial energy at sampled times; three Verlet steps .05,.025,.0125. A preliminary two-step run (288 trajectories) was extended to the three-step final experiment (432 trajectories, includes repeats of first two steps). Numerical phase sensitivity yields substantial periodogram differences even with small energy error; do not claim convergence of individual peaks. See actual aggregate refinement and individual spectral TV (half L1) below. Arithmetic diagnostic only: first 12 prime logs and first 12 tabulated zeta ordinates (rounded constants in code, not independently recomputed), affine-map each list to [.3,2.3], score interpolated power relative to a local 11-bin mean, compare to 511 seeded templates jittered inside neighboring midpoint cells with identical endpoints. This arbitrarily chosen band, affine mapping, local normalization and conditional jitter null test one template only; tail ranks labeled p in code are descriptive random-template ranks, not calibrated universal significance. No parameter search, no claim of excluding all rescalings or prime statistics. Multiple profile comparisons and common control templates are dependent. No spectral statistics inferred from narrow peaks alone.

Findings: aggregate median and lower spectral quantile rise with energy; all individual median shifts low-to-high positive in the .025 run; compare .0125 confirmation below. Raw unbalanced rest strains do not relax to zero mean over the measured interval, although higher energy reduces the offset in these cases. Near-zero means of balanced controls are not evidence of independent balance selection. No robust arithmetic template enrichment across energies and refinement, despite occasional small individual descriptive ranks. At finest step the aggregate prime and zeta scores/ranks are tabulated below. No substantial new fundamental discovery or decisive falsification of the wider hypothesis. Treat this particular finite-ring mechanism as unsupported as a generic generator of a material-independent arithmetic spectrum; avoid continuing small variations of the same family unless a new independent discriminating observable exists. Next candidate: instead of fixed ring site count, allow autonomous conservative splitting/merging of waves with a physical conserved charge and test whether a discrete multiplicative hierarchy appears without prescribed prime channels. Coordinate with manager before overlapping other lanes. No independent CI/laboratory validation; finite small ring, limited time, fixed g, prepared rest geometry, four directions only, no continuum, no proof of thermalization or RH. Local execution in JS, assertions cover finite output and energy bounds, not spectral convergence. No user notification warranted.

## Reproduce
Save as as73.js and run node as73.js.
~~~js
function experiment(){
const n=8,T=204.8,dt=.1,g=.25,L=2048;let seed=731204;
const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296,normal=()=>Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand()),sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,center=a=>a.map(x=>x-mean(a)),rms=a=>Math.sqrt(mean(a.map(x=>x*x)));
const profiles=[{name:"uniform",kind:"uniform",r:Array(n).fill(0)},{name:"ordinary",kind:"ordinary",r:Array(n).fill(0),ordinary:true}];
for(let j=0;j<3;j++){let r=Array.from({length:n},()=>.35*normal());profiles.push({name:"balanced"+j,kind:"balanced",r:center(r)},{name:"raw"+j,kind:"raw",r})}
for(let c of [-2,-1,1,2])profiles.push({name:"power"+c,kind:"power",r:center(Array.from({length:n},(_,i)=>c*Math.log((i+2)/(i+1))))});
let initials=Array.from({length:4},()=>{let a=Array.from({length:2*n},normal),s=rms(a);return a.map(x=>x/s)});
function fftPower(a){
let re=new Float64Array(L),im=new Float64Array(L),av=mean(a);
for(let i=0;i<L;i++)re[i]=(a[i]-av)*(.5-.5*Math.cos(2*Math.PI*i/(L-1)));
for(let i=1,j=0;i<L;i++){let b=L>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t}}
for(let l=2;l<=L;l*=2)for(let j=0;j<l/2;j++){let c=Math.cos(-2*Math.PI*j/l),s=Math.sin(-2*Math.PI*j/l);for(let i=j;i<L;i+=l){let k=i+l/2,x=c*re[k]-s*im[k],y=s*re[k]+c*im[k];re[k]=re[i]-x;im[k]=im[i]-y;re[i]+=x;im[i]+=y}}
return Array.from({length:L/2},(_,i)=>i?re[i]**2+im[i]**2:0)
}
const dw=2*Math.PI/(L*dt),energyLevels=[.125,.5,2];
function run(p,e,ini,h){
let r=p.r,x=Float64Array.from(r),q=new Float64Array(n),vx=Float64Array.from(ini.slice(0,n),z=>z*Math.sqrt(e)),vq=Float64Array.from(ini.slice(n),z=>z*Math.sqrt(e)),fx=new Float64Array(n),fq=new Float64Array(n),obs=Array.from({length:n},()=>[]),ss=0,ss2=0,k=0,err=0,E0=n*e;
function forces(){fx.fill(0);fq.fill(0);for(let i=0;i<n;i++){let j=(i+n-1)%n,a=p.ordinary?1:Math.exp(x[i]/2),b=1/a,d=a*q[i]-b*q[j];fx[i]-=x[i]-r[i];if(!p.ordinary)fx[i]-=.5*d*(a*q[i]+b*q[j]);fq[i]-=a*d+g*q[i]**3;fq[j]+=b*d}}
function energy(){let E=0;for(let i=0;i<n;i++){let j=(i+n-1)%n,a=p.ordinary?1:Math.exp(x[i]/2),d=a*q[i]-q[j]/a;E+=.5*(vx[i]**2+vq[i]**2+(x[i]-r[i])**2+d*d)+g*q[i]**4/4}return E}
forces();
for(let s=0;s<Math.round(T/h);s++){if(s%Math.round(dt/h)===0){for(let i=0;i<n;i++)obs[i].push(vq[i]);let v=sum(x);ss+=v;ss2+=v*v;k++;err=Math.max(err,Math.abs(energy()/E0-1))}
for(let i=0;i<n;i++){vx[i]+=.5*h*fx[i];vq[i]+=.5*h*fq[i];x[i]+=h*vx[i];q[i]+=h*vq[i]}forces();for(let i=0;i<n;i++){vx[i]+=.5*h*fx[i];vq[i]+=.5*h*fq[i]}}
let spec=Array(L/2).fill(0);for(let a of obs){if(a.length!==L)throw Error("sample count");let b=fftPower(a);for(let j=0;j<b.length;j++)spec[j]+=b[j]}let norm=sum(spec);spec=spec.map(z=>z/norm);
return {spec,err,meanS:ss/k,rmsS:Math.sqrt(ss2/k)}
}
function quantile(a,p){let c=0;for(let i=0;i<a.length;i++){let old=c;c+=a[i];if(c>=p)return dw*(i-.5+(p-old)/a[i])}return dw*a.length}
const avgSpec=a=>a[0].map((_,i)=>mean(a.map(x=>x[i])));
const l1=(a,b)=>.5*sum(a.map((x,i)=>Math.abs(x-b[i])));
const ps=[2,3,5,7,11,13,17,19,23,29,31,37].map(Math.log),zs=[14.134725,21.02204,25.010858,30.424876,32.935062,37.586178,40.918719,43.327073,48.005151,49.773832,52.970321,56.446248];
const templates=[ps,zs].map(a=>a.map(x=>.3+2*(x-a[0])/(a[a.length-1]-a[0])));
function score(a,t){let v=0;for(let x of t){let u=x/dw,i=Math.floor(u),f=u-i;let at=(a[i]*(1-f)+a[i+1]*f);let lo=Math.max(1,i-5),hi=i+5,base=mean(a.slice(lo,hi+1));v+=at/Math.max(base,1e-20)}return v/t.length}
const nulls=templates.map(t=>Array.from({length:511},()=>t.map((x,i)=>i===0||i===t.length-1?x:(t[i-1]+x)/2+rand()*(t[i+1]-t[i-1])/2)));
function test(a,t,j){let v=score(a,t),b=nulls[j].map(q=>score(a,q));return {score:v,p:(1+b.filter(x=>x>=v).length)/(1+b.length)}}
let rows=[],maxE=0,maxMedianRef=0,maxSpecRef=0,maxE2=0;
for(let p of profiles)for(let e of energyLevels){let coarse=[],fine=[],finer=[];for(let ini of initials){let a=run(p,e,ini,.05),b=run(p,e,ini,.025),c=run(p,e,ini,.0125);coarse.push(a);fine.push(b);finer.push(c);maxE=Math.max(maxE,b.err);maxE2=Math.max(maxE2,c.err)}
let a=avgSpec(coarse.map(x=>x.spec)),b=avgSpec(fine.map(x=>x.spec)),c=avgSpec(finer.map(x=>x.spec)),med=quantile(b,.5),ref=Math.abs(quantile(a,.5)-med);maxMedianRef=Math.max(maxMedianRef,ref);maxSpecRef=Math.max(maxSpecRef,l1(a,b));rows.push({name:p.name,kind:p.kind,e,restS:sum(p.r),meanS:mean(fine.map(x=>x.meanS)),rmsS:mean(fine.map(x=>x.rmsS)),q10:quantile(b,.1),median:med,q90:quantile(b,.9),medianRef:ref,specRef:l1(a,b),medianFiner:quantile(c,.5),finerSpecRef:l1(b,c),meanSFiner:mean(finer.map(x=>x.meanS)),prime:test(b,templates[0],0),zeta:test(b,templates[1],1),primeFiner:test(c,templates[0],0),zetaFiner:test(c,templates[1],1),spec:b,specFiner:c,specCoarse:a})}
const summaries=energyLevels.map(e=>{let a=rows.filter(x=>x.e===e),sel=a.filter(x=>x.kind!=="ordinary"),m=avgSpec(sel.map(x=>x.spec)),f=avgSpec(sel.map(x=>x.specFiner)),c=avgSpec(sel.map(x=>x.specCoarse));return {e,median:quantile(m,.5),q10:quantile(m,.1),q90:quantile(m,.9),medianFiner:quantile(f,.5),q10Finer:quantile(f,.1),q90Finer:quantile(f,.9),medianCoarse:quantile(c,.5),q10Coarse:quantile(c,.1),aggregateRef:l1(m,f),prime:test(m,templates[0],0),zeta:test(m,templates[1],1),primeFiner:test(f,templates[0],0),zetaFiner:test(f,templates[1],1),controlMedian:a.find(x=>x.kind==="ordinary").median,range:[Math.min(...a.map(x=>x.median)),Math.max(...a.map(x=>x.median))]}});
let paired=profiles.map(p=>{let a=rows.filter(x=>x.name===p.name);return {name:p.name,energyShift:a[2].median-a[0].median,energyDistance:l1(a[2].spec,a[0].spec),energyShiftFiner:a[2].medianFiner-a[0].medianFiner,energyDistanceFiner:l1(a[2].specFiner,a[0].specFiner)}});
let output={n,T,dt,g,seedStart:731204,profiles,initials,trajectories:rows.length*initials.length*3,dw,maxE,maxE2,maxMedianRef,maxSpecRef,maxFinerSpecRef:Math.max(...rows.map(r=>r.finerSpecRef)),summaries,paired,rows:rows.map(({spec,specFiner,specCoarse,...r})=>r)};
if(maxE>.01||maxE2>.003||!Number.isFinite(maxSpecRef)||maxMedianRef>.25||!summaries.every(s=>Number.isFinite(s.medianFiner)))throw Error(JSON.stringify(output));
return output
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Final executed output
~~~json
{
  "n": 8,
  "T": 204.8,
  "dt": 0.1,
  "g": 0.25,
  "seedStart": 731204,
  "profiles": [
    {
      "name": "uniform",
      "kind": "uniform",
      "r": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "name": "ordinary",
      "kind": "ordinary",
      "r": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "ordinary": true
    },
    {
      "name": "balanced0",
      "kind": "balanced",
      "r": [
        -0.0817602025512478,
        0.1248796560489212,
        0.08054136674988979,
        -0.4158957294464388,
        0.39098950001153643,
        0.03644863643403859,
        -0.1480932073177077,
        0.012889980071008389
      ]
    },
    {
      "name": "raw0",
      "kind": "raw",
      "r": [
        0.03356984738180575,
        0.24020970598197475,
        0.19587141668294333,
        -0.30056567951338525,
        0.5063195499445899,
        0.15177868636709213,
        -0.032763157384654164,
        0.12822003000406193
      ]
    },
    {
      "name": "balanced1",
      "kind": "balanced",
      "r": [
        0.13353076013500698,
        -0.0632623443814958,
        0.02231483952201039,
        -0.6162433842209548,
        -0.12254324763636446,
        0.49929277704078046,
        -0.1535697865044158,
        0.3004803860454331
      ]
    },
    {
      "name": "raw1",
      "kind": "raw",
      "r": [
        0.1650501206353643,
        -0.031742983881138484,
        0.05383420002236772,
        -0.5847240237205975,
        -0.09102388713600712,
        0.5308121375411378,
        -0.12205042600405848,
        0.3319997465457904
      ]
    },
    {
      "name": "balanced2",
      "kind": "balanced",
      "r": [
        0.3909884584294285,
        -0.5589744171082363,
        -0.06658174594750493,
        -0.30866730952777427,
        0.259397151722046,
        0.4097595527140489,
        -0.4829063901641665,
        0.3569846998821588
      ]
    },
    {
      "name": "raw2",
      "kind": "raw",
      "r": [
        0.5551220487091238,
        -0.3948408268285409,
        0.09755184433219044,
        -0.1445337192480789,
        0.4235307420017414,
        0.5738931429937443,
        -0.3187727998844711,
        0.5211182901618542
      ]
    },
    {
      "name": "power-2",
      "kind": "power",
      "r": [
        -0.8369882167858358,
        -0.261624071882274,
        -0.02605800056950691,
        0.10301904170563525,
        0.1846630307461456,
        0.24100478467953806,
        0.28224335908500964,
        0.31374007302128787
      ]
    },
    {
      "name": "power-1",
      "kind": "power",
      "r": [
        -0.4184941083929179,
        -0.130812035941137,
        -0.013029000284753456,
        0.051509520852817625,
        0.0923315153730728,
        0.12050239233976903,
        0.14112167954250482,
        0.15687003651064393
      ]
    },
    {
      "name": "power1",
      "kind": "power",
      "r": [
        0.4184941083929179,
        0.130812035941137,
        0.013029000284753456,
        -0.051509520852817625,
        -0.0923315153730728,
        -0.12050239233976903,
        -0.14112167954250482,
        -0.15687003651064393
      ]
    },
    {
      "name": "power2",
      "kind": "power",
      "r": [
        0.8369882167858358,
        0.261624071882274,
        0.02605800056950691,
        -0.10301904170563525,
        -0.1846630307461456,
        -0.24100478467953806,
        -0.28224335908500964,
        -0.31374007302128787
      ]
    }
  ],
  "initials": [
    [
      -0.9454675379744869,
      -1.100704305771975,
      0.03423944727225861,
      0.7590440054338442,
      1.1754696027759552,
      -0.3216547637158289,
      0.17539624861880146,
      -0.19076160382562196,
      0.19571830583660765,
      -0.04703168558254239,
      0.21477997830329132,
      -3.1070231125455554,
      0.1446622889406029,
      0.5141176454944014,
      1.1092613816124575,
      -0.713393984215155
    ],
    [
      1.0183398989000203,
      0.40995712490685143,
      -0.059952688114569386,
      0.38569054738048947,
      -0.020687268549917533,
      -0.5945086322195697,
      -2.0546552169862133,
      -1.9303659206161243,
      0.32736504869710803,
      -0.38166342115153223,
      0.6736337419500362,
      0.07610622210003541,
      2.161350500669864,
      -0.8555379374570666,
      -0.22079265409838578,
      0.41980756913098344
    ],
    [
      0.6734803890832731,
      0.3767055133366214,
      1.0004588558229524,
      0.765085194322416,
      -2.5700221801687397,
      -0.04227483020243657,
      -0.5007025374712194,
      0.0995105624562618,
      0.2274997314133242,
      0.32109292638564263,
      1.0913398624965382,
      1.3813116481226657,
      1.0240733447990582,
      1.3515378205039903,
      0.8862894867344321,
      -0.18985832644304804
    ],
    [
      -0.5315250117541724,
      2.5402222592585217,
      0.4219310003831289,
      0.29630413710218473,
      1.2095099757481067,
      0.27762907870420783,
      -0.8872612503052719,
      0.5152169836582249,
      0.47335802290526463,
      -0.09316146165012874,
      0.78087890843755,
      -0.9231085386654908,
      0.15261976025227514,
      1.1116073072679564,
      0.30736885686572113,
      -1.832530884005055
    ]
  ],
  "trajectories": 432,
  "dw": 0.030679615757712823,
  "maxE": 0.0006953030981866615,
  "maxE2": 0.00017358087347663087,
  "maxMedianRef": 0.14011376477953386,
  "maxSpecRef": 0.17923273180997568,
  "maxFinerSpecRef": 0.19469122426726157,
  "summaries": [
    {
      "e": 0.125,
      "median": 1.4215865023360057,
      "q10": 0.38165228247197774,
      "q90": 2.082870400718839,
      "medianFiner": 1.4209288437269811,
      "q10Finer": 0.3817010067156381,
      "q90Finer": 2.0826032102068486,
      "medianCoarse": 1.4218165722670806,
      "q10Coarse": 0.3815786507338638,
      "aggregateRef": 0.0022700434299319622,
      "prime": {
        "score": 0.8770829432170224,
        "p": 0.419921875
      },
      "zeta": {
        "score": 0.7445646898028376,
        "p": 0.90625
      },
      "primeFiner": {
        "score": 0.8789799802499951,
        "p": 0.416015625
      },
      "zetaFiner": {
        "score": 0.7452698451598371,
        "p": 0.90234375
      },
      "controlMedian": 1.4311354570032166,
      "range": [
        1.3098310801338064,
        1.4931777514383908
      ]
    },
    {
      "e": 0.5,
      "median": 1.4642157837819585,
      "q10": 0.572749400603144,
      "q90": 2.2165688576417946,
      "medianFiner": 1.4636118523956072,
      "q10Finer": 0.5771698582801748,
      "q90Finer": 2.2047618632845576,
      "medianCoarse": 1.4493063469834226,
      "q10Coarse": 0.5759970044446777,
      "aggregateRef": 0.03314042860005318,
      "prime": {
        "score": 1.0126397415387887,
        "p": 0.25390625
      },
      "zeta": {
        "score": 0.9186111292949968,
        "p": 0.619140625
      },
      "primeFiner": {
        "score": 1.046876346835833,
        "p": 0.228515625
      },
      "zetaFiner": {
        "score": 0.9523040574848851,
        "p": 0.587890625
      },
      "controlMedian": 1.4712793521612273,
      "range": [
        1.4224174260360616,
        1.541502204813707
      ]
    },
    {
      "e": 2,
      "median": 1.6755582642215163,
      "q10": 0.9134755701870214,
      "q90": 2.6830521288686784,
      "medianFiner": 1.6557352177838953,
      "q10Finer": 0.9153081743758033,
      "q90Finer": 2.6739130099982362,
      "medianCoarse": 1.6503270205411829,
      "q10Coarse": 0.9254734158019384,
      "aggregateRef": 0.04344439424565438,
      "prime": {
        "score": 1.012572173580514,
        "p": 0.103515625
      },
      "zeta": {
        "score": 1.0004046012742773,
        "p": 0.30078125
      },
      "primeFiner": {
        "score": 1.0132815341663959,
        "p": 0.103515625
      },
      "zetaFiner": {
        "score": 0.9847674268615089,
        "p": 0.541015625
      },
      "controlMedian": 1.5514725965536307,
      "range": [
        1.5514725965536307,
        1.7553754567371322
      ]
    }
  ],
  "paired": [
    {
      "name": "uniform",
      "energyShift": 0.1615705635398743,
      "energyDistance": 0.5196385189552902,
      "energyShiftFiner": 0.18290232116956484,
      "energyDistanceFiner": 0.5172384406876125
    },
    {
      "name": "ordinary",
      "energyShift": 0.12033713955041403,
      "energyDistance": 0.8626527494773198,
      "energyShiftFiner": 0.12029705047617179,
      "energyDistanceFiner": 0.8627404083596385
    },
    {
      "name": "balanced0",
      "energyShift": 0.36924439505352535,
      "energyDistance": 0.5241417403228147,
      "energyShiftFiner": 0.32959138639651164,
      "energyDistanceFiner": 0.5661913214824396
    },
    {
      "name": "raw0",
      "energyShift": 0.44371878599814907,
      "energyDistance": 0.5166407329470113,
      "energyShiftFiner": 0.34964482918531137,
      "energyDistanceFiner": 0.542451592564437
    },
    {
      "name": "balanced1",
      "energyShift": 0.23306244747750404,
      "energyDistance": 0.5503783420895975,
      "energyShiftFiner": 0.2656716257557963,
      "energyDistanceFiner": 0.5401596663190521
    },
    {
      "name": "raw1",
      "energyShift": 0.2780266414463526,
      "energyDistance": 0.5073192432712748,
      "energyShiftFiner": 0.3574834814342527,
      "energyDistanceFiner": 0.47783297400409164
    },
    {
      "name": "balanced2",
      "energyShift": 0.2279822128335811,
      "energyDistance": 0.4953379177039296,
      "energyShiftFiner": 0.19497274316749413,
      "energyDistanceFiner": 0.4956977943644589
    },
    {
      "name": "raw2",
      "energyShift": 0.3423278444296374,
      "energyDistance": 0.476602733648503,
      "energyShiftFiner": 0.22047525593316242,
      "energyDistanceFiner": 0.4989355401002384
    },
    {
      "name": "power-2",
      "energyShift": 0.21490475437376788,
      "energyDistance": 0.5235335945905405,
      "energyShiftFiner": 0.2782284017298977,
      "energyDistanceFiner": 0.4788802593360003
    },
    {
      "name": "power-1",
      "energyShift": 0.20912918343214848,
      "energyDistance": 0.5748899517287696,
      "energyShiftFiner": 0.16403999167975813,
      "energyDistanceFiner": 0.5822271219348842
    },
    {
      "name": "power1",
      "energyShift": 0.2788358061314282,
      "energyDistance": 0.48573913106633054,
      "energyShiftFiner": 0.16602779046598082,
      "energyDistanceFiner": 0.4891129043154228
    },
    {
      "name": "power2",
      "energyShift": 0.2221460048482562,
      "energyDistance": 0.4609712221601279,
      "energyShiftFiner": 0.2644355893556529,
      "energyDistanceFiner": 0.4497187907708537
    }
  ],
  "rows": [
    {
      "name": "uniform",
      "kind": "uniform",
      "e": 0.125,
      "restS": 0,
      "meanS": -0.000889347387236113,
      "rmsS": 0.5112357604522633,
      "q10": 0.38688209051922634,
      "median": 1.4437429731408875,
      "q90": 2.0600022457025924,
      "medianRef": 0.0023563009095344256,
      "specRef": 0.013608090922124455,
      "medianFiner": 1.4449475856137617,
      "finerSpecRef": 0.00413083879535806,
      "meanSFiner": -0.0006917094214723978,
      "prime": {
        "score": 0.7216575632420787,
        "p": 0.732421875
      },
      "zeta": {
        "score": 0.7466819969502295,
        "p": 0.79296875
      },
      "primeFiner": {
        "score": 0.7203331185637222,
        "p": 0.736328125
      },
      "zetaFiner": {
        "score": 0.7455352680465177,
        "p": 0.79296875
      }
    },
    {
      "name": "uniform",
      "kind": "uniform",
      "e": 0.5,
      "restS": 0,
      "meanS": -0.001958669872364362,
      "rmsS": 1.260179610174379,
      "q10": 0.5639882546082624,
      "median": 1.4224174260360616,
      "q90": 2.153651371807364,
      "medianRef": 0.010840493279136165,
      "specRef": 0.12683673932507958,
      "medianFiner": 1.3944091277379973,
      "finerSpecRef": 0.09149169409659878,
      "meanSFiner": -0.0011927546913475572,
      "prime": {
        "score": 1.0895009128798838,
        "p": 0.2109375
      },
      "zeta": {
        "score": 0.9662085616382367,
        "p": 0.63671875
      },
      "primeFiner": {
        "score": 1.1564182813850812,
        "p": 0.150390625
      },
      "zetaFiner": {
        "score": 0.9190942151618139,
        "p": 0.8046875
      }
    },
    {
      "name": "uniform",
      "kind": "uniform",
      "e": 2,
      "restS": 0,
      "meanS": 0.00673903472786093,
      "rmsS": 2.437848622189207,
      "q10": 0.9267640523637639,
      "median": 1.6053135366807618,
      "q90": 2.5603279794476936,
      "medianRef": 0.06069180726413248,
      "specRef": 0.1564976236559636,
      "medianFiner": 1.6278499067833265,
      "finerSpecRef": 0.13453293144541578,
      "meanSFiner": -0.03555853625443445,
      "prime": {
        "score": 0.9572961741426043,
        "p": 0.591796875
      },
      "zeta": {
        "score": 0.9409418060110726,
        "p": 0.833984375
      },
      "primeFiner": {
        "score": 0.9560134427590904,
        "p": 0.5078125
      },
      "zetaFiner": {
        "score": 1.0668164847621202,
        "p": 0.107421875
      }
    },
    {
      "name": "ordinary",
      "kind": "ordinary",
      "e": 0.125,
      "restS": 0,
      "meanS": 0.000306513152728284,
      "rmsS": 0.45575691744447894,
      "q10": 0.36774333226521844,
      "median": 1.4311354570032166,
      "q90": 2.0163289226854038,
      "medianRef": 0.00022672192790529344,
      "specRef": 0.0052363586368588825,
      "medianFiner": 1.431078419020018,
      "finerSpecRef": 0.001316677149621396,
      "meanSFiner": 0.0003068473463258485,
      "prime": {
        "score": 0.7174136849571698,
        "p": 0.310546875
      },
      "zeta": {
        "score": 0.7954005121328822,
        "p": 0.32421875
      },
      "primeFiner": {
        "score": 0.718164619611029,
        "p": 0.30859375
      },
      "zetaFiner": {
        "score": 0.7964553022418018,
        "p": 0.32421875
      }
    },
    {
      "name": "ordinary",
      "kind": "ordinary",
      "e": 0.5,
      "restS": 0,
      "meanS": 0.000613026305456568,
      "rmsS": 0.9115138348889579,
      "q10": 0.5013083039733873,
      "median": 1.4712793521612273,
      "q90": 2.033231403440234,
      "medianRef": 0.0003410958960619048,
      "specRef": 0.009390426005270881,
      "medianFiner": 1.4711903122275525,
      "finerSpecRef": 0.002388152876203991,
      "meanSFiner": 0.000613694692651697,
      "prime": {
        "score": 0.5322827735745329,
        "p": 0.587890625
      },
      "zeta": {
        "score": 0.5067563683295384,
        "p": 0.734375
      },
      "primeFiner": {
        "score": 0.5329238963494138,
        "p": 0.587890625
      },
      "zetaFiner": {
        "score": 0.50771437530173,
        "p": 0.734375
      }
    },
    {
      "name": "ordinary",
      "kind": "ordinary",
      "e": 2,
      "restS": 0,
      "meanS": 0.001226052610913136,
      "rmsS": 1.8230276697779157,
      "q10": 0.7613107976379425,
      "median": 1.5514725965536307,
      "q90": 2.103840662414864,
      "medianRef": 0.0003696732918752055,
      "specRef": 0.006117847025498701,
      "medianFiner": 1.5513754694961899,
      "finerSpecRef": 0.0015078142198101136,
      "meanSFiner": 0.001227389385303394,
      "prime": {
        "score": 1.0453666001918376,
        "p": 0.4140625
      },
      "zeta": {
        "score": 1.0277283239902577,
        "p": 0.52734375
      },
      "primeFiner": {
        "score": 1.0460055266611952,
        "p": 0.412109375
      },
      "zetaFiner": {
        "score": 1.02828713203707,
        "p": 0.5234375
      }
    },
    {
      "name": "balanced0",
      "kind": "balanced",
      "e": 0.125,
      "restS": 8.326672684688674e-17,
      "meanS": 0.0004287653350939399,
      "rmsS": 0.49429150418507506,
      "q10": 0.39353401048059267,
      "median": 1.3271646385805633,
      "q90": 2.0682145202058435,
      "medianRef": 0.008367742303675207,
      "specRef": 0.033069216872922046,
      "medianFiner": 1.322984953025436,
      "finerSpecRef": 0.011381576909497891,
      "meanSFiner": 0.0003457297075209676,
      "prime": {
        "score": 0.7591056707571932,
        "p": 0.619140625
      },
      "zeta": {
        "score": 0.5648241204624167,
        "p": 0.95703125
      },
      "primeFiner": {
        "score": 0.763434535535287,
        "p": 0.599609375
      },
      "zetaFiner": {
        "score": 0.5666991285845808,
        "p": 0.951171875
      }
    },
    {
      "name": "balanced0",
      "kind": "balanced",
      "e": 0.5,
      "restS": 8.326672684688674e-17,
      "meanS": 0.00108985904805888,
      "rmsS": 1.3566288520208187,
      "q10": 0.5660944606542962,
      "median": 1.4587253526381805,
      "q90": 2.1747035397426457,
      "medianRef": 0.012100214853096425,
      "specRef": 0.12456364034866325,
      "medianFiner": 1.465182044996477,
      "finerSpecRef": 0.08677906956520727,
      "meanSFiner": 0.013533210593298466,
      "prime": {
        "score": 1.0716344917716665,
        "p": 0.189453125
      },
      "zeta": {
        "score": 0.9562073559935408,
        "p": 0.412109375
      },
      "primeFiner": {
        "score": 1.0141233308297546,
        "p": 0.298828125
      },
      "zetaFiner": {
        "score": 0.9492338978531815,
        "p": 0.4375
      }
    },
    {
      "name": "balanced0",
      "kind": "balanced",
      "e": 2,
      "restS": 8.326672684688674e-17,
      "meanS": -0.00044378797230116597,
      "rmsS": 2.199569796388625,
      "q10": 0.9334613523359472,
      "median": 1.6964090336340887,
      "q90": 2.6885720932512114,
      "medianRef": 0.041082071878605575,
      "specRef": 0.15504640407339726,
      "medianFiner": 1.6525763394219477,
      "finerSpecRef": 0.16077529104248045,
      "meanSFiner": -0.008324620895628139,
      "prime": {
        "score": 0.9813642616430459,
        "p": 0.537109375
      },
      "zeta": {
        "score": 0.9992314551039357,
        "p": 0.443359375
      },
      "primeFiner": {
        "score": 1.0019182705336855,
        "p": 0.30859375
      },
      "zetaFiner": {
        "score": 0.9110928601882043,
        "p": 0.787109375
      }
    },
    {
      "name": "raw0",
      "kind": "raw",
      "e": 0.125,
      "restS": 0.9226403994644283,
      "meanS": 0.8239955903901173,
      "rmsS": 1.007374232901775,
      "q10": 0.3912087254595382,
      "median": 1.3116566707389832,
      "q90": 2.0780233732290787,
      "medianRef": 0.0024010347550955657,
      "specRef": 0.008210346341211056,
      "medianFiner": 1.31191430397647,
      "finerSpecRef": 0.0018637723035004358,
      "meanSFiner": 0.8238759345229709,
      "prime": {
        "score": 0.7601090565948964,
        "p": 0.6796875
      },
      "zeta": {
        "score": 0.6583068679885816,
        "p": 0.9375
      },
      "primeFiner": {
        "score": 0.7603527350095165,
        "p": 0.6796875
      },
      "zetaFiner": {
        "score": 0.6589829153349216,
        "p": 0.9375
      }
    },
    {
      "name": "raw0",
      "kind": "raw",
      "e": 0.5,
      "restS": 0.9226403994644283,
      "meanS": 0.7676811681797315,
      "rmsS": 1.4904642298190316,
      "q10": 0.535321567706484,
      "median": 1.459081624350716,
      "q90": 2.222067915921982,
      "medianRef": 0.032406058123577,
      "specRef": 0.14859904960768636,
      "medianFiner": 1.475410565685889,
      "finerSpecRef": 0.14069987498166328,
      "meanSFiner": 0.777012531887773,
      "prime": {
        "score": 0.8886928881587961,
        "p": 0.615234375
      },
      "zeta": {
        "score": 0.8748674171455466,
        "p": 0.498046875
      },
      "primeFiner": {
        "score": 0.94131124349573,
        "p": 0.51171875
      },
      "zetaFiner": {
        "score": 1.0861918713525853,
        "p": 0.025390625
      }
    },
    {
      "name": "raw0",
      "kind": "raw",
      "e": 2,
      "restS": 0.9226403994644283,
      "meanS": 0.6488963986259748,
      "rmsS": 3.2893948278292053,
      "q10": 0.9533347691614017,
      "median": 1.7553754567371322,
      "q90": 2.7485389594216496,
      "medianRef": 0.14011376477953386,
      "specRef": 0.1778048206119097,
      "medianFiner": 1.6615591331617814,
      "finerSpecRef": 0.19469122426726157,
      "meanSFiner": 0.6081242032941586,
      "prime": {
        "score": 1.0507501989182852,
        "p": 0.234375
      },
      "zeta": {
        "score": 0.9840954227915123,
        "p": 0.84375
      },
      "primeFiner": {
        "score": 1.1863750409145715,
        "p": 0.0078125
      },
      "zetaFiner": {
        "score": 0.9956177315566568,
        "p": 0.447265625
      }
    },
    {
      "name": "balanced1",
      "kind": "balanced",
      "e": 0.125,
      "restS": 5.551115123125783e-17,
      "meanS": -0.003036723665010833,
      "rmsS": 0.6565136124973056,
      "q10": 0.38643882201425156,
      "median": 1.44984308298983,
      "q90": 2.08868157093328,
      "medianRef": 0.019627885562425007,
      "specRef": 0.041763593482468254,
      "medianFiner": 1.447235010984057,
      "finerSpecRef": 0.006903799005208798,
      "meanSFiner": -0.003160575106640878,
      "prime": {
        "score": 0.9176649262840616,
        "p": 0.3515625
      },
      "zeta": {
        "score": 0.6168402016164817,
        "p": 0.93359375
      },
      "primeFiner": {
        "score": 0.923966861752334,
        "p": 0.341796875
      },
      "zetaFiner": {
        "score": 0.6256984516334391,
        "p": 0.92578125
      }
    },
    {
      "name": "balanced1",
      "kind": "balanced",
      "e": 0.5,
      "restS": 5.551115123125783e-17,
      "meanS": 0.005030700699727524,
      "rmsS": 1.2729428719217184,
      "q10": 0.5817170578004656,
      "median": 1.4615368316010329,
      "q90": 2.210904946535446,
      "medianRef": 0.011666052162217166,
      "specRef": 0.11617136819165058,
      "medianFiner": 1.4515099474997792,
      "finerSpecRef": 0.08272415736963157,
      "meanSFiner": -0.006504826285807536,
      "prime": {
        "score": 1.0782486198223231,
        "p": 0.111328125
      },
      "zeta": {
        "score": 1.0098875689931615,
        "p": 0.240234375
      },
      "primeFiner": {
        "score": 1.0662489505766506,
        "p": 0.17578125
      },
      "zetaFiner": {
        "score": 1.019237078134047,
        "p": 0.31640625
      }
    },
    {
      "name": "balanced1",
      "kind": "balanced",
      "e": 2,
      "restS": 5.551115123125783e-17,
      "meanS": 0.004421996588430486,
      "rmsS": 2.6137187233828785,
      "q10": 0.989163792562832,
      "median": 1.682905530467334,
      "q90": 2.7272343661413285,
      "medianRef": 0.04827924797269123,
      "specRef": 0.1434635775198115,
      "medianFiner": 1.7129066367398533,
      "finerSpecRef": 0.15271285034670729,
      "meanSFiner": -0.0017111159937702172,
      "prime": {
        "score": 1.0412116023138245,
        "p": 0.125
      },
      "zeta": {
        "score": 0.9883678170343767,
        "p": 0.494140625
      },
      "primeFiner": {
        "score": 0.9949666609194298,
        "p": 0.548828125
      },
      "zetaFiner": {
        "score": 1.0278770597442788,
        "p": 0.43359375
      }
    },
    {
      "name": "raw1",
      "kind": "raw",
      "e": 0.125,
      "restS": 0.2521548840028586,
      "meanS": 0.22333882163493865,
      "rmsS": 0.7191957221217418,
      "q10": 0.37404350058284075,
      "median": 1.3098310801338064,
      "q90": 2.102481483666609,
      "medianRef": 0.001368517988806106,
      "specRef": 0.011799520563164573,
      "medianFiner": 1.3090949710083177,
      "finerSpecRef": 0.003178135566681412,
      "meanSFiner": 0.22343350458018113,
      "prime": {
        "score": 0.9866558142474449,
        "p": 0.341796875
      },
      "zeta": {
        "score": 0.6754128508102585,
        "p": 0.900390625
      },
      "primeFiner": {
        "score": 0.9866282189365546,
        "p": 0.3359375
      },
      "zetaFiner": {
        "score": 0.6747645523850786,
        "p": 0.900390625
      }
    },
    {
      "name": "raw1",
      "kind": "raw",
      "e": 0.5,
      "restS": 0.2521548840028586,
      "meanS": 0.21353736175417848,
      "rmsS": 1.2248824446379334,
      "q10": 0.5982346438532835,
      "median": 1.4616045520637322,
      "q90": 2.2100005460015075,
      "medianRef": 0.007537818822176634,
      "specRef": 0.16618664641595177,
      "medianFiner": 1.447403788043789,
      "finerSpecRef": 0.10432719021369322,
      "meanSFiner": 0.21285543755101533,
      "prime": {
        "score": 1.0387673797859391,
        "p": 0.25
      },
      "zeta": {
        "score": 0.8255351286421616,
        "p": 0.837890625
      },
      "primeFiner": {
        "score": 1.0355076870944044,
        "p": 0.333984375
      },
      "zetaFiner": {
        "score": 0.9363560974578199,
        "p": 0.626953125
      }
    },
    {
      "name": "raw1",
      "kind": "raw",
      "e": 2,
      "restS": 0.2521548840028586,
      "meanS": 0.15484339533383454,
      "rmsS": 2.36502350571398,
      "q10": 0.8538822447834464,
      "median": 1.587857721580159,
      "q90": 2.5768926327406345,
      "medianRef": 0.07580926740340721,
      "specRef": 0.1689406198054215,
      "medianFiner": 1.6665784524425704,
      "finerSpecRef": 0.1555518316291969,
      "meanSFiner": 0.15956272394335005,
      "prime": {
        "score": 0.988243444060695,
        "p": 0.3984375
      },
      "zeta": {
        "score": 1.0258444714636208,
        "p": 0.298828125
      },
      "primeFiner": {
        "score": 0.9555521523601952,
        "p": 0.57421875
      },
      "zetaFiner": {
        "score": 0.9423395537140196,
        "p": 0.787109375
      }
    },
    {
      "name": "balanced2",
      "kind": "balanced",
      "e": 0.125,
      "restS": 3.3306690738754696e-16,
      "meanS": 0.0003695526158928234,
      "rmsS": 0.5541472553133322,
      "q10": 0.37405509053434793,
      "median": 1.4601964762642208,
      "q90": 2.0968588426615433,
      "medianRef": 0.000595100378581126,
      "specRef": 0.01807763681286088,
      "medianFiner": 1.4602593527829306,
      "finerSpecRef": 0.004440875307318579,
      "meanSFiner": 0.0008885091745896724,
      "prime": {
        "score": 1.0047658692629169,
        "p": 0.302734375
      },
      "zeta": {
        "score": 0.955144834886291,
        "p": 0.47265625
      },
      "primeFiner": {
        "score": 1.0071613850658259,
        "p": 0.296875
      },
      "zetaFiner": {
        "score": 0.9550172885817685,
        "p": 0.470703125
      }
    },
    {
      "name": "balanced2",
      "kind": "balanced",
      "e": 0.5,
      "restS": 3.3306690738754696e-16,
      "meanS": -0.00014449572866510624,
      "rmsS": 1.4196422347993303,
      "q10": 0.5612787588783954,
      "median": 1.490510018907508,
      "q90": 2.2318278914417613,
      "medianRef": 0.0175301027896837,
      "specRef": 0.12215259585138194,
      "medianFiner": 1.4939080550902553,
      "finerSpecRef": 0.08214286482422993,
      "meanSFiner": -0.004424901717888486,
      "prime": {
        "score": 0.9804101775367248,
        "p": 0.453125
      },
      "zeta": {
        "score": 0.8677238370658965,
        "p": 0.751953125
      },
      "primeFiner": {
        "score": 1.0532537528052441,
        "p": 0.240234375
      },
      "zetaFiner": {
        "score": 0.9447560557602346,
        "p": 0.462890625
      }
    },
    {
      "name": "balanced2",
      "kind": "balanced",
      "e": 2,
      "restS": 3.3306690738754696e-16,
      "meanS": 0.04266106813955689,
      "rmsS": 2.408096922885974,
      "q10": 0.861436430320615,
      "median": 1.6881786890978019,
      "q90": 2.666559560944819,
      "medianRef": 0.021622358182469492,
      "specRef": 0.17923273180997568,
      "medianFiner": 1.6552320959504248,
      "finerSpecRef": 0.15226414401655872,
      "meanSFiner": 0.011871321212519215,
      "prime": {
        "score": 0.9884476384884083,
        "p": 0.29296875
      },
      "zeta": {
        "score": 0.9923633974675208,
        "p": 0.3125
      },
      "primeFiner": {
        "score": 0.9601127544085988,
        "p": 0.4765625
      },
      "zetaFiner": {
        "score": 0.9850958454117906,
        "p": 0.408203125
      }
    },
    {
      "name": "raw2",
      "kind": "raw",
      "e": 0.125,
      "restS": 1.313068722237563,
      "meanS": 1.1983551547603009,
      "rmsS": 1.3396349081055026,
      "q10": 0.3607230866078858,
      "median": 1.4045907585378832,
      "q90": 2.128822863888832,
      "medianRef": 0.018963800609297365,
      "specRef": 0.009592814660558903,
      "medianFiner": 1.4087186453947524,
      "finerSpecRef": 0.002342822156479073,
      "meanSFiner": 1.1980759136897696,
      "prime": {
        "score": 0.9648676538831101,
        "p": 0.537109375
      },
      "zeta": {
        "score": 1.0589794844204758,
        "p": 0.3671875
      },
      "primeFiner": {
        "score": 0.9633709973613452,
        "p": 0.537109375
      },
      "zetaFiner": {
        "score": 1.0574204032199386,
        "p": 0.37109375
      }
    },
    {
      "name": "raw2",
      "kind": "raw",
      "e": 0.5,
      "restS": 1.313068722237563,
      "meanS": 1.0721720254932101,
      "rmsS": 1.7310781335998178,
      "q10": 0.5921848197174201,
      "median": 1.541502204813707,
      "q90": 2.2821270385652865,
      "medianRef": 0.07732867084544481,
      "specRef": 0.15454713739713402,
      "medianFiner": 1.552303020254596,
      "finerSpecRef": 0.11692791806331782,
      "meanSFiner": 1.0984236951746627,
      "prime": {
        "score": 1.0209556218591411,
        "p": 0.283203125
      },
      "zeta": {
        "score": 1.0560600438952743,
        "p": 0.08203125
      },
      "primeFiner": {
        "score": 1.0813008881766815,
        "p": 0.107421875
      },
      "zetaFiner": {
        "score": 0.9945246288945473,
        "p": 0.234375
      }
    },
    {
      "name": "raw2",
      "kind": "raw",
      "e": 2,
      "restS": 1.313068722237563,
      "meanS": 0.9208168030927806,
      "rmsS": 2.541815680988904,
      "q10": 0.8669607845458861,
      "median": 1.7469186029675206,
      "q90": 2.7862991963176422,
      "medianRef": 0.08040657579661104,
      "specRef": 0.1614804476774167,
      "medianFiner": 1.6291939013279149,
      "finerSpecRef": 0.1891009591043215,
      "meanSFiner": 0.873696900064941,
      "prime": {
        "score": 1.0373345218852306,
        "p": 0.10546875
      },
      "zeta": {
        "score": 1.0580452840339871,
        "p": 0.048828125
      },
      "primeFiner": {
        "score": 1.0348765086560159,
        "p": 0.236328125
      },
      "zetaFiner": {
        "score": 0.9911818274191514,
        "p": 0.46484375
      }
    },
    {
      "name": "power-2",
      "kind": "power",
      "e": 0.125,
      "restS": -2.7755575615628914e-16,
      "meanS": -0.002926258340504006,
      "rmsS": 0.5894566689654234,
      "q10": 0.3986724347066862,
      "median": 1.3704044786552585,
      "q90": 2.162198448068624,
      "medianRef": 0.029888054169979306,
      "specRef": 0.049654465359274536,
      "medianFiner": 1.3739175516770228,
      "finerSpecRef": 0.009763376004757247,
      "meanSFiner": -0.0034161376517170524,
      "prime": {
        "score": 1.1740814412325171,
        "p": 0.0703125
      },
      "zeta": {
        "score": 0.8583257167072987,
        "p": 0.701171875
      },
      "primeFiner": {
        "score": 1.1737024673768872,
        "p": 0.0703125
      },
      "zetaFiner": {
        "score": 0.8521994937547177,
        "p": 0.716796875
      }
    },
    {
      "name": "power-2",
      "kind": "power",
      "e": 0.5,
      "restS": -2.7755575615628914e-16,
      "meanS": -0.018135598202051316,
      "rmsS": 1.309738598587856,
      "q10": 0.5422581935668169,
      "median": 1.4244842221812886,
      "q90": 2.2498821161494247,
      "medianRef": 0.004481270979562746,
      "specRef": 0.14342521859910012,
      "medianFiner": 1.4441495994154903,
      "finerSpecRef": 0.08413352135963519,
      "meanSFiner": -0.016278856947495472,
      "prime": {
        "score": 0.9780789339589487,
        "p": 0.47265625
      },
      "zeta": {
        "score": 0.8396555916549732,
        "p": 0.94921875
      },
      "primeFiner": {
        "score": 1.0622532649829928,
        "p": 0.408203125
      },
      "zetaFiner": {
        "score": 0.917867106305874,
        "p": 0.95703125
      }
    },
    {
      "name": "power-2",
      "kind": "power",
      "e": 2,
      "restS": -2.7755575615628914e-16,
      "meanS": 0.017977948422222393,
      "rmsS": 2.2357985875461823,
      "q10": 0.9117509135486658,
      "median": 1.5853092330290264,
      "q90": 2.683853572325742,
      "medianRef": 0.06676719736540981,
      "specRef": 0.14858436531843563,
      "medianFiner": 1.6521459534069205,
      "finerSpecRef": 0.17503057609002648,
      "meanSFiner": 0.012553268478423541,
      "prime": {
        "score": 0.9765802096255903,
        "p": 0.353515625
      },
      "zeta": {
        "score": 1.0586464908945201,
        "p": 0.04296875
      },
      "primeFiner": {
        "score": 1.0947844290954791,
        "p": 0.03125
      },
      "zetaFiner": {
        "score": 0.9221889179936578,
        "p": 0.884765625
      }
    },
    {
      "name": "power-1",
      "kind": "power",
      "e": 0.125,
      "restS": -1.3877787807814457e-16,
      "meanS": 0.0002664013534084298,
      "rmsS": 0.5967345995036721,
      "q10": 0.36165773718801164,
      "median": 1.4931777514383908,
      "q90": 2.075254087611557,
      "medianRef": 0.0012125491289243229,
      "specRef": 0.010665826940856457,
      "medianFiner": 1.4927922485876177,
      "finerSpecRef": 0.002999900841859927,
      "meanSFiner": 0.00034859791992768196,
      "prime": {
        "score": 0.6628552269141799,
        "p": 0.740234375
      },
      "zeta": {
        "score": 0.6159158717104877,
        "p": 0.9296875
      },
      "primeFiner": {
        "score": 0.6615110122873181,
        "p": 0.7421875
      },
      "zetaFiner": {
        "score": 0.6155131011013503,
        "p": 0.9296875
      }
    },
    {
      "name": "power-1",
      "kind": "power",
      "e": 0.5,
      "restS": -1.3877787807814457e-16,
      "meanS": -0.01240687713787094,
      "rmsS": 1.3988641839904277,
      "q10": 0.5791602639793659,
      "median": 1.4600663777383664,
      "q90": 2.179579626594051,
      "medianRef": 0.020595337265319147,
      "specRef": 0.12710612662961068,
      "medianFiner": 1.483665028665959,
      "finerSpecRef": 0.10266679461593071,
      "meanSFiner": -0.012308799977315793,
      "prime": {
        "score": 1.068847151867135,
        "p": 0.0703125
      },
      "zeta": {
        "score": 0.882546230213499,
        "p": 0.54296875
      },
      "primeFiner": {
        "score": 1.089114920544636,
        "p": 0.28125
      },
      "zetaFiner": {
        "score": 1.0251585043790643,
        "p": 0.546875
      }
    },
    {
      "name": "power-1",
      "kind": "power",
      "e": 2,
      "restS": -1.3877787807814457e-16,
      "meanS": -0.04355488287674853,
      "rmsS": 2.4370517800326907,
      "q10": 0.9584296265132966,
      "median": 1.7023069348705393,
      "q90": 2.762868278754084,
      "medianRef": 0.0929080930138173,
      "specRef": 0.14496918899198727,
      "medianFiner": 1.6568322402673759,
      "finerSpecRef": 0.1573687219393341,
      "meanSFiner": 0.0033168566585316597,
      "prime": {
        "score": 0.9956507489139216,
        "p": 0.23828125
      },
      "zeta": {
        "score": 1.0005321152611895,
        "p": 0.28515625
      },
      "primeFiner": {
        "score": 0.9603263092379879,
        "p": 0.662109375
      },
      "zetaFiner": {
        "score": 1.11143906240056,
        "p": 0.0546875
      }
    },
    {
      "name": "power1",
      "kind": "power",
      "e": 0.125,
      "restS": 1.3877787807814457e-16,
      "meanS": 0.003297235832296217,
      "rmsS": 0.5429351313325641,
      "q10": 0.3646761300962959,
      "median": 1.4515396295483491,
      "q90": 2.035575164654511,
      "medianRef": 0.002236864427975549,
      "specRef": 0.011787699894360475,
      "medianFiner": 1.4510136564464353,
      "finerSpecRef": 0.0029272881954517816,
      "meanSFiner": 0.003331861488041194,
      "prime": {
        "score": 0.8754125673694867,
        "p": 0.28125
      },
      "zeta": {
        "score": 0.7246076277342665,
        "p": 0.8125
      },
      "primeFiner": {
        "score": 0.8762369821531572,
        "p": 0.2734375
      },
      "zetaFiner": {
        "score": 0.7258502314623834,
        "p": 0.810546875
      }
    },
    {
      "name": "power1",
      "kind": "power",
      "e": 0.5,
      "restS": 1.3877787807814457e-16,
      "meanS": 0.008956228821138047,
      "rmsS": 1.0316803872140459,
      "q10": 0.7078638282626519,
      "median": 1.4448771616326896,
      "q90": 2.2199636530606206,
      "medianRef": 0.0215432700440521,
      "specRef": 0.11817451292134527,
      "medianFiner": 1.4440081660370854,
      "finerSpecRef": 0.09763586326851521,
      "meanSFiner": 0.006483833502865697,
      "prime": {
        "score": 0.9526053614568083,
        "p": 0.732421875
      },
      "zeta": {
        "score": 0.9582298041251126,
        "p": 0.65234375
      },
      "primeFiner": {
        "score": 0.9948063125211165,
        "p": 0.341796875
      },
      "zetaFiner": {
        "score": 0.916105210249102,
        "p": 0.58203125
      }
    },
    {
      "name": "power1",
      "kind": "power",
      "e": 2,
      "restS": 1.3877787807814457e-16,
      "meanS": -0.022238246434132854,
      "rmsS": 2.1838670779355573,
      "q10": 0.9549243235517281,
      "median": 1.7303754356797774,
      "q90": 2.69726801901881,
      "medianRef": 0.0006211609818345121,
      "specRef": 0.14138461206459932,
      "medianFiner": 1.6170414469124161,
      "finerSpecRef": 0.15398914171365244,
      "meanSFiner": -0.011922541580873792,
      "prime": {
        "score": 1.0455483249899713,
        "p": 0.142578125
      },
      "zeta": {
        "score": 0.9213224041199463,
        "p": 0.78125
      },
      "primeFiner": {
        "score": 0.9984341050577944,
        "p": 0.396484375
      },
      "zetaFiner": {
        "score": 0.9608541285575635,
        "p": 0.66796875
      }
    },
    {
      "name": "power2",
      "kind": "power",
      "e": 0.125,
      "restS": 2.7755575615628914e-16,
      "meanS": 0.01260008951120018,
      "rmsS": 0.6604201535273879,
      "q10": 0.40044485084497117,
      "median": 1.4153973778164097,
      "q90": 2.079617763602704,
      "medianRef": 0.01292752864836566,
      "specRef": 0.05909478174193803,
      "medianFiner": 1.4128227022960202,
      "finerSpecRef": 0.009394637307609196,
      "meanSFiner": 0.012616321522709275,
      "prime": {
        "score": 0.8818017107031088,
        "p": 0.224609375
      },
      "zeta": {
        "score": 0.7588311150952695,
        "p": 0.74609375
      },
      "primeFiner": {
        "score": 0.8922292713745574,
        "p": 0.1953125
      },
      "zetaFiner": {
        "score": 0.7603371850239119,
        "p": 0.740234375
      }
    },
    {
      "name": "power2",
      "kind": "power",
      "e": 0.5,
      "restS": 2.7755575615628914e-16,
      "meanS": 0.01092403982554559,
      "rmsS": 1.309564747811813,
      "q10": 0.6422821811279327,
      "median": 1.4620895294155845,
      "q90": 2.214903125668022,
      "medianRef": 0.036192258088565854,
      "specRef": 0.1454901332491381,
      "medianFiner": 1.463798107705801,
      "finerSpecRef": 0.0826309186242364,
      "meanSFiner": 0.014244026730679505,
      "prime": {
        "score": 1.026128186985434,
        "p": 0.34375
      },
      "zeta": {
        "score": 0.9636362610678592,
        "p": 0.513671875
      },
      "primeFiner": {
        "score": 1.0536844426895517,
        "p": 0.154296875
      },
      "zetaFiner": {
        "score": 0.8608547972502069,
        "p": 0.85546875
      }
    },
    {
      "name": "power2",
      "kind": "power",
      "e": 2,
      "restS": 2.7755575615628914e-16,
      "meanS": 0.010492499381173385,
      "rmsS": 2.4868606409049474,
      "q10": 0.9043363327908908,
      "median": 1.637543382664666,
      "q90": 2.6436811960202373,
      "medianRef": 0.01928331514074122,
      "specRef": 0.12643833232956736,
      "medianFiner": 1.6772582916516732,
      "finerSpecRef": 0.13521203500920456,
      "meanSFiner": 0.005784525255780271,
      "prime": {
        "score": 1.0577855841895865,
        "p": 0.068359375
      },
      "zeta": {
        "score": 0.972986250875616,
        "p": 0.517578125
      },
      "primeFiner": {
        "score": 0.967864425977088,
        "p": 0.48828125
      },
      "zetaFiner": {
        "score": 0.9203647243894623,
        "p": 0.8515625
      }
    }
  ]
}
~~~
