# PCT96 — local strain, finite energy density and acoustic hierarchy obstruction
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped exact bound and finite model evidence). P1/G1 OPEN. Manager handoff: retire this one-dimensional positive local spring architecture as a universal full-rank logarithmic spectrum generator at fixed finite energy density, even when maximum strain contrast grows. This is not a restriction on sparse spectra, product geometry, full nonlinear dynamical resonances or RH. No fundamental discovery or general falsification; no routine notification.

Preflight: PCT95 exact source at 45a91a5374c1597db582d4a2dd0ab8a1ba488e1e read; previous PCT94/PCT93 via PCT95 provenance. Root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 1cd99bc5 opening and latest Cathedral CI ec4544d0 (PASS for 708c89b, unrelated to this result) inspected. Search finite energy density acoustic spectral contrast and local strain logarithmic frequency hierarchy; PG71, PG78, PG79 and AS83 opening inspected (polarization instability, nonlinear carrier, mixed traction, product-dispersion transport, distinct from present bond-compliance spectral bound). PCT96 search empty. Search covers default branch; board tail and auxiliary archive not exhaustively inspected. This is separate RH lane, not named Cathedral operator. Prior gates, schedules, workflows, registry and files untouched.

Hypothesis: local reciprocal wave pressure could spontaneously produce enough scale contrast for a log-rank spectrum without imposed arithmetic. Remove the global mean constraint of PCT95. N bonds and N-1 unit masses with fixed endpoints, independent local bond strain coordinates g, unit inertia and restoring modulus, nearest-neighbor gradient penalty J=.2. Dimensionless time in sqrt(m/k0), displacements in reference length, energy in k0 times length squared. Hamiltonian H=sum(v_i²/2)+sum[exp(-2g_j)(x_{j+1}-x_j)²/2+(g_j²+u_j²)/2]+J sum(g_{j+1}-g_j)²/2. All terms nonnegative. Force on x is bond-force difference; force on g is exp(-2g_j)(difference x)²-g_j-J times discrete positive graph Laplacian of g. Local finite-range coupling, not strict continuum relativistic causality. Exact autonomous energy conservation. Fixed supports can absorb momentum. Initial x,g,u zero; unbiased seeded broadband velocities normalized to energy density e. Locked geometry control and static matched RMS shuffled and smooth rank-power stiffness controls; no prime or zeta input. Coefficients chosen for model, not parameter-free fundamental constants.

Exact prediction, stronger than PCT95: let H/N<=e, g quadratic restoring modulus K>0 (unit in simulation), G=sqrt(8e/K), r count of |g|>G. By sum g²<=2Ne/K, r<=N/4; m=N-r good bonds. Frozen wave stiffness L=D^T diag(exp(-2g))D. For upper bound on lowest angular frequency, define trial displacement at each vertex x_i=sin(pi*c_i/m), where c_i counts good bonds up to vertex i, endpoints zero. Bad bonds have zero displacement difference; good bonds have stiffness <=exp(2G). Numerator <= exp(2G)*4sin²(pi/(2m))*m/2, denominator >=m/2 because each level 1..m-1 occurs at an interior vertex. Hence w1<=2exp(G)sin(pi/(2m)). For j=floor(N/2), L>=exp(-2G)(L0-R), with R the sum of rank-one unit bad-bond forms, rank<=r. Rank interlacing gives w_j>=2exp(-G)sin(pi*(j-r)/(2N)). Thus w_j/w1>=exp(-2G)sin(pi*(j-r)/(2N))/sin(pi/(2m)), growing at least linearly in N at fixed e and K; a full log-rank hierarchy w_j=C_N log(j+1) has ratio log(j+1)/log 2, only logarithmic. This obstruction is uniform in time for frozen wave stiffness, independent of maximum strain, correlations, dynamical equilibration, and even applicability of the particular evolution law provided the energy bound holds. No inference about true coupled-mode spectra from frozen bound. Physical origin: abundant moderately compliant bonds retain extended low-frequency deformations while abundant moderately stiff bonds preserve a finite median frequency. Larger isolated strain excursions cannot remove both facts. No RH claim.

Executed local V8 calculations: 12 mobile runs, 3 locked controls, 2 timestep refinements; four snapshots each, static random/permuted and smooth rank-power controls at final strain RMS. Median and fundamental eigenvalues by tridiagonal Sturm bisection; all bounds checked with conservative 0.1% energy margin, locked dynamical peaks checked against uniform dispersion. Dynamical periodograms use Hann-windowed velocity projections onto uniform spatial ranks 1 and floor(N/2), zero-padded FFT, peak ratio not an ordered full nonlinear spectrum. Spectral resolution is 2pi/T, not padding spacing. Broad peaks and mode mixing can compromise rank identification; no statistical long-time convergence assumed. Time refinement tested rather than assumed. No damping, finite time and finite N, no equilibrium or lab identification. No independent CI replay. The analytic obstruction is ordinary elastic spectral physics, not a newly identified fundamental law. Next: seek different geometry with nonlocal effective coupling derived from local higher-dimensional propagation, or sparse observable selection; preflight peer overlap. Do not keep tuning this full-rank architecture.

## Executed code (JavaScript)
```javascript
function experiment(){
 const out=[],seed0=961205;
 function spec(g,e){
  const n=g.length,j=Math.floor(n/2),G=Math.sqrt(8*e)+1e-12,r=g.filter(x=>Math.abs(x)>G).length,m=n-r;
  const k=g.map(x=>Math.exp(-2*x)),d=Array.from({length:n-1},(_,i)=>k[i]+k[i+1]);
  const count=l=>{let z=d[0]-l,c=0;if(Math.abs(z)<1e-14)z=-1e-14;c+=+(z<0);for(let i=1;i<d.length;i++){z=d[i]-l-k[i]**2/z;if(Math.abs(z)<1e-14)z=-1e-14;c+=+(z<0)}return c};
  const eigen=i=>{let l=0,h=4*Math.max(...k);for(let s=0;s<65;s++){let z=(l+h)/2;if(count(z)>=i)h=z;else l=z}return Math.sqrt((l+h)/2)};
  const w1=eigen(1),wm=eigen(j),upper=2*Math.exp(G)*Math.sin(Math.PI/(2*m)),lower=2*Math.exp(-G)*Math.sin(Math.PI*(j-r)/(2*n));
  if(r>n/4||w1>upper*(1+1e-6)||wm<lower*(1-1e-6))throw Error("bound "+JSON.stringify({n,e,r,w1,upper,wm,lower}));
  return {span:Math.max(...g)-Math.min(...g),r,w1,wm,ratio:wm/w1,lowerRatio:lower/upper,logRatio:Math.log(j+1)/Math.log(2)};
 }
 function peak(y,h){let L=1;while(L<y.length*4)L*=2;let a=new Float64Array(L),b=new Float64Array(L),avg=y.reduce((s,z)=>s+z,0)/y.length;for(let i=0;i<y.length;i++)a[i]=(y[i]-avg)*(.5-.5*Math.cos(2*Math.PI*i/(y.length-1)));for(let i=1,j=0;i<L;i++){let bit=L>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){let z=a[i];a[i]=a[j];a[j]=z}}for(let len=2;len<=L;len*=2){for(let s=0;s<len/2;s++){let c=Math.cos(-2*Math.PI*s/len),d=Math.sin(-2*Math.PI*s/len);for(let i=s;i<L;i+=len){let j=i+len/2,u=a[j]*c-b[j]*d,v=a[j]*d+b[j]*c;a[j]=a[i]-u;b[j]=b[i]-v;a[i]+=u;b[i]+=v}}}let idx=1,max=0,tot=0;for(let i=1;i<L/2;i++){let z=a[i]**2+b[i]**2;tot+=z;if(z>max){max=z;idx=i}}return {omega:2*Math.PI*idx/(L*h),peakFraction:max/tot,resolution:2*Math.PI/(y.length*h)}}
 function run(n,e,seed,mode,dt){
  let st=seed;const rng=()=>{st=(Math.imul(st,1664525)+1013904223)>>>0;return st/4294967296};
  const x=new Float64Array(n+1),v=new Float64Array(n+1),g=new Float64Array(n),u=new Float64Array(n),f=new Float64Array(n+1),a=new Float64Array(n),q=[1,Math.floor(n/2)],sines=q.map(j=>Array.from({length:n+1},(_,i)=>Math.sin(Math.PI*j*i/n))),y=[[],[]],J=.2;
  for(let i=1;i<n;i++)v[i]=2*rng()-1;let norm=v.reduce((s,z)=>s+z*z,0);for(let i=1;i<n;i++)v[i]*=Math.sqrt(2*n*e/norm);
  function forces(){f.fill(0);for(let j=0;j<n;j++){let d=x[j+1]-x[j],k=Math.exp(-2*g[j]),z=k*d;f[j]+=z;f[j+1]-=z;a[j]=mode==="mobile"?k*d*d-g[j]-J*((j?g[j]-g[j-1]:0)+(j+1<n?g[j]-g[j+1]:0)):0}}
  function energy(){let H=v.reduce((s,z)=>s+z*z/2,0);for(let j=0;j<n;j++){H+=(Math.exp(-2*g[j])*(x[j+1]-x[j])**2+g[j]**2+u[j]**2)/2;if(j)H+=J*(g[j]-g[j-1])**2/2}return H}
  let H=energy(),err=0,T=4*n,stride=Math.round(.2/dt),snap=[];
  forces();for(let s=1;s<=Math.round(T/dt);s++){for(let i=1;i<n;i++){v[i]+=dt*f[i]/2;x[i]+=dt*v[i]}for(let j=0;j<n;j++){u[j]+=dt*a[j]/2;g[j]+=dt*u[j]}forces();for(let i=1;i<n;i++)v[i]+=dt*f[i]/2;for(let j=0;j<n;j++)u[j]+=dt*a[j]/2;
   if(s%stride===0){for(let k=0;k<2;k++){let z=0;for(let i=1;i<n;i++)z+=v[i]*sines[k][i];y[k].push(z)}err=Math.max(err,Math.abs(energy()/H-1))}
   if(s%Math.round(T/(4*dt))===0)snap.push(spec(Array.from(g),e*1.001));
  }
  if(err>0.001)throw Error("energy "+err);
  let random=Array.from(g);for(let j=n-1;j>0;j--){let i=Math.floor(rng()*(j+1));[random[i],random[j]]=[random[j],random[i]]}
  let rms=Math.sqrt(g.reduce((s,z)=>s+z*z,0)/n),power=Array.from({length:n},(_,i)=>Math.log(i+1)),prms=Math.sqrt(power.reduce((s,z)=>s+z*z,0)/n);power=power.map(z=>z*rms/prms);
  let peaks=y.map(z=>peak(z,.2)),ratio=peaks[1].omega/peaks[0].omega;
  if(mode==="locked"&&peaks.some((p,i)=>Math.abs(p.omega-2*Math.sin(Math.PI*q[i]/(2*n)))>p.resolution))throw Error("locked peak");
  return {n,e,seed,mode,dt,err,snap,random:spec(random,e*1.001),power:spec(power,e*1.001),peaks,ratio};
 }
 for(let n of [32,64,128]){for(let e of [.1,.5])for(let j=0;j<2;j++)out.push(run(n,e,seed0+j,"mobile",.01));out.push(run(n,.1,seed0,"locked",.01))}
 for(let e of [.1,.5])out.push(run(64,e,seed0,"mobile",.005));
 const mobile=out.filter(x=>x.mode==="mobile"&&x.dt===.01);
 const rows=out.map(x=>({n:x.n,e:x.e,seed:x.seed,mode:x.mode,dt:x.dt,err:x.err,ratio:x.snap.at(-1).ratio,target:x.snap.at(-1).logRatio,dynamicRatio:x.ratio,peak1:x.peaks[0].omega,peakMid:x.peaks[1].omega,randomRatio:x.random.ratio,powerRatio:x.power.ratio,span:x.snap.at(-1).span}));
 const summary={runs:out.length,maxEnergyError:Math.max(...out.map(x=>x.err)),mobileFrozenAboveLog:mobile.filter(x=>x.snap.at(-1).ratio>x.snap.at(-1).logRatio).length,mobileDynamicAboveLog:mobile.filter(x=>x.ratio>x.snap.at(-1).logRatio).length,rows,refinement:out.filter(x=>x.dt===.005).map(x=>{let a=out.find(z=>z.n===x.n&&z.e===x.e&&z.seed===x.seed&&z.dt===.01&&z.mode==="mobile");return {e:x.e,peak1Diff:Math.abs(x.peaks[0].omega-a.peaks[0].omega),peakMidDiff:Math.abs(x.peaks[1].omega-a.peaks[1].omega),resolution:x.peaks[0].resolution,frozenRatioDiff:Math.abs(x.snap.at(-1).ratio-a.snap.at(-1).ratio)}})};
 return {summary,out};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Executed receipt
```json
{
  "summary": {
    "runs": 17,
    "maxEnergyError": 0.00006212189560361736,
    "mobileFrozenAboveLog": 12,
    "mobileDynamicAboveLog": 12,
    "rows": [
      {
        "n": 32,
        "e": 0.1,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.000045473702019682705,
        "ratio": 14.523002415119624,
        "target": 4.08746284125034,
        "dynamicRatio": 13.666666666666664,
        "peak1": 0.09203884727313846,
        "peakMid": 1.2578642460662255,
        "randomRatio": 14.724560228829336,
        "powerRatio": 14.195862546343989,
        "span": 0.8181944667175374
      },
      {
        "n": 32,
        "e": 0.1,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00006182167741042299,
        "ratio": 14.551309173606183,
        "target": 4.08746284125034,
        "dynamicRatio": 15.818181818181818,
        "peak1": 0.08436894333371026,
        "peakMid": 1.3345632854605076,
        "randomRatio": 13.702034027419282,
        "powerRatio": 14.181687359143496,
        "span": 0.9949710369326925
      },
      {
        "n": 32,
        "e": 0.5,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00004378998156817637,
        "ratio": 14.115683844875255,
        "target": 4.08746284125034,
        "dynamicRatio": 13.777777777777775,
        "peak1": 0.06902913545485385,
        "peakMid": 0.9510680884890974,
        "randomRatio": 15.260472229013336,
        "powerRatio": 13.947925480461688,
        "span": 1.1890698672859394
      },
      {
        "n": 32,
        "e": 0.5,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00006212189560361736,
        "ratio": 14.953123149186219,
        "target": 4.08746284125034,
        "dynamicRatio": 20.714285714285715,
        "peak1": 0.05368932757599744,
        "peakMid": 1.1121360712170898,
        "randomRatio": 17.249000133493492,
        "powerRatio": 13.85942738379239,
        "span": 1.8287273217762454
      },
      {
        "n": 32,
        "e": 0.1,
        "seed": 961205,
        "mode": "locked",
        "dt": 0.01,
        "err": 0.00004453997960829348,
        "ratio": 14.41084768901362,
        "target": 4.08746284125034,
        "dynamicRatio": 14.153846153846152,
        "peak1": 0.09970875121256668,
        "peakMid": 1.4112623248547898,
        "randomRatio": 14.41084768901362,
        "powerRatio": 14.41084768901362,
        "span": 0
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00004119146886871761,
        "ratio": 28.628722886830985,
        "target": 5.044394119358453,
        "dynamicRatio": 29.416666666666664,
        "peak1": 0.04601942363656923,
        "peakMid": 1.3537380453090782,
        "randomRatio": 28.982905799904717,
        "powerRatio": 28.413221460194986,
        "span": 0.8117721997655696
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.000057673381309131244,
        "ratio": 29.597231032346087,
        "target": 5.044394119358453,
        "dynamicRatio": 27.250000000000004,
        "peak1": 0.04601942363656923,
        "peakMid": 1.2540292940965116,
        "randomRatio": 28.08270643440599,
        "powerRatio": 28.418895244866718,
        "span": 0.9877584065964098
      },
      {
        "n": 64,
        "e": 0.5,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.0000401473751014958,
        "ratio": 31.422314739698752,
        "target": 5.044394119358453,
        "dynamicRatio": 32.5,
        "peak1": 0.030679615757712823,
        "peakMid": 0.9970875121256667,
        "randomRatio": 33.65175906456547,
        "powerRatio": 27.890343074625342,
        "span": 2.243174727660977
      },
      {
        "n": 64,
        "e": 0.5,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00005660224760450916,
        "ratio": 29.114004165678054,
        "target": 5.044394119358453,
        "dynamicRatio": 39.42857142857142,
        "peak1": 0.02684466378799872,
        "peakMid": 1.0584467436410923,
        "randomRatio": 35.92600411361955,
        "powerRatio": 27.951436870821286,
        "span": 2.305054678569105
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 961205,
        "mode": "locked",
        "dt": 0.01,
        "err": 0.000040074403097944966,
        "ratio": 28.8130148222352,
        "target": 5.044394119358453,
        "dynamicRatio": 28.384615384615383,
        "peak1": 0.04985437560628334,
        "peakMid": 1.415097276824504,
        "randomRatio": 28.8130148222352,
        "powerRatio": 28.8130148222352,
        "span": 0
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.00003440306357216372,
        "ratio": 57.812492039578636,
        "target": 6.022367813028454,
        "dynamicRatio": 60.50000000000001,
        "peak1": 0.023009711818284616,
        "peakMid": 1.3920875650062194,
        "randomRatio": 59.04032828031004,
        "powerRatio": 57.03277035443978,
        "span": 0.9170454839080129
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.000050311599008923125,
        "ratio": 58.714394569792475,
        "target": 6.022367813028454,
        "dynamicRatio": 58.666666666666664,
        "peak1": 0.023009711818284616,
        "peakMid": 1.349903093339364,
        "randomRatio": 57.59943711690803,
        "powerRatio": 57.04579129169312,
        "span": 1.0259243786125127
      },
      {
        "n": 128,
        "e": 0.5,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.0000353603485416798,
        "ratio": 63.944870403923574,
        "target": 6.022367813028454,
        "dynamicRatio": 54.7,
        "peak1": 0.019174759848570512,
        "peakMid": 1.048859363716807,
        "randomRatio": 62.93216896675417,
        "powerRatio": 56.04250895568866,
        "span": 1.9886186847055725
      },
      {
        "n": 128,
        "e": 0.5,
        "seed": 961206,
        "mode": "mobile",
        "dt": 0.01,
        "err": 0.0000492966395857497,
        "ratio": 58.80549935898421,
        "target": 6.022367813028454,
        "dynamicRatio": 62.66666666666666,
        "peak1": 0.017257283863713464,
        "peakMid": 1.0814564554593769,
        "randomRatio": 64.0371847590255,
        "powerRatio": 56.22875752265351,
        "span": 2.1402017374946767
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 961205,
        "mode": "locked",
        "dt": 0.01,
        "err": 0.000032819113814808176,
        "ratio": 57.62169051041934,
        "target": 6.022367813028454,
        "dynamicRatio": 56.76923076923077,
        "peak1": 0.02492718780314167,
        "peakMid": 1.415097276824504,
        "randomRatio": 57.62169051041934,
        "powerRatio": 57.62169051041934,
        "span": 0
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.005,
        "err": 0.00001029721764433944,
        "ratio": 28.63967178947982,
        "target": 5.044394119358453,
        "dynamicRatio": 29.416666666666664,
        "peak1": 0.04601942363656923,
        "peakMid": 1.3537380453090782,
        "randomRatio": 28.99488065897659,
        "powerRatio": 28.413973712846403,
        "span": 0.8038247951451378
      },
      {
        "n": 64,
        "e": 0.5,
        "seed": 961205,
        "mode": "mobile",
        "dt": 0.005,
        "err": 0.000010035922799689345,
        "ratio": 30.457587241325417,
        "target": 5.044394119358453,
        "dynamicRatio": 44.87499999999999,
        "peak1": 0.030679615757712823,
        "peakMid": 1.3767477571273627,
        "randomRatio": 30.67248991667092,
        "powerRatio": 27.945041257875047,
        "span": 2.011711683144127
      }
    ],
    "refinement": [
      {
        "e": 0.1,
        "peak1Diff": 0,
        "peakMidDiff": 0,
        "resolution": 0.02454369260617026,
        "frozenRatioDiff": 0.010948902648834746
      },
      {
        "e": 0.5,
        "peak1Diff": 0,
        "peakMidDiff": 0.37966024500169604,
        "resolution": 0.02454369260617026,
        "frozenRatioDiff": 0.9647274983733354
      }
    ]
  },
  "out": [
    {
      "n": 32,
      "e": 0.1,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.000045473702019682705,
      "snap": [
        {
          "span": 0.5969657017994836,
          "r": 0,
          "w1": 0.09455001203261389,
          "wm": 1.344432356194542,
          "ratio": 14.219272185082284,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.680407094087787,
          "r": 0,
          "w1": 0.09935751710080595,
          "wm": 1.4342666979952563,
          "ratio": 14.435412033697267,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.8765643018975771,
          "r": 0,
          "w1": 0.08107038312729159,
          "wm": 1.1891787757124836,
          "ratio": 14.66847361317277,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.8181944667175374,
          "r": 0,
          "w1": 0.08588155141009367,
          "wm": 1.2472579785430105,
          "ratio": 14.523002415119624,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        }
      ],
      "random": {
        "span": 0.8181944667175374,
        "r": 0,
        "w1": 0.08518963194848396,
        "wm": 1.2543798664972559,
        "ratio": 14.724560228829336,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "power": {
        "span": 0.26423723319917275,
        "r": 0,
        "w1": 0.08173662490535161,
        "wm": 1.1603218921584482,
        "ratio": 14.195862546343989,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "peaks": [
        {
          "omega": 0.09203884727313846,
          "peakFraction": 0.10123078947642851,
          "resolution": 0.04908738521234052
        },
        {
          "omega": 1.2578642460662255,
          "peakFraction": 0.04344806561847055,
          "resolution": 0.04908738521234052
        }
      ],
      "ratio": 13.666666666666664
    },
    {
      "n": 32,
      "e": 0.1,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00006182167741042299,
      "snap": [
        {
          "span": 0.8107055335213894,
          "r": 0,
          "w1": 0.09115917488850539,
          "wm": 1.3503227050720255,
          "ratio": 14.812800869726749,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.6325352641954838,
          "r": 0,
          "w1": 0.08615134357981323,
          "wm": 1.2556877300955407,
          "ratio": 14.575370248662846,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.9112609725874538,
          "r": 0,
          "w1": 0.08570258717187179,
          "wm": 1.2275068742041035,
          "ratio": 14.322868360349572,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0.9949710369326925,
          "r": 0,
          "w1": 0.0922854952853606,
          "wm": 1.342874774136658,
          "ratio": 14.551309173606183,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        }
      ],
      "random": {
        "span": 0.9949710369326925,
        "r": 0,
        "w1": 0.09124207029235554,
        "wm": 1.2502019518780376,
        "ratio": 13.702034027419282,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "power": {
        "span": 0.2805964907291827,
        "r": 0,
        "w1": 0.0808044715758804,
        "wm": 1.145943753109933,
        "ratio": 14.181687359143496,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "peaks": [
        {
          "omega": 0.08436894333371026,
          "peakFraction": 0.09781434839267994,
          "resolution": 0.04908738521234052
        },
        {
          "omega": 1.3345632854605076,
          "peakFraction": 0.035817696941607996,
          "resolution": 0.04908738521234052
        }
      ],
      "ratio": 15.818181818181818
    },
    {
      "n": 32,
      "e": 0.5,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00004378998156817637,
      "snap": [
        {
          "span": 1.8936643343041097,
          "r": 0,
          "w1": 0.06731967947023938,
          "wm": 1.039373521098861,
          "ratio": 15.439371210291432,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 1.4668451000279852,
          "r": 0,
          "w1": 0.06822912774675562,
          "wm": 1.1689178644388987,
          "ratio": 17.13224106832411,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 1.4973256729626505,
          "r": 0,
          "w1": 0.06670428711428127,
          "wm": 0.9026506674047402,
          "ratio": 13.532123742785407,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 1.1890698672859394,
          "r": 0,
          "w1": 0.07157307292446367,
          "wm": 1.0103028692079303,
          "ratio": 14.115683844875255,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        }
      ],
      "random": {
        "span": 1.1890698672859394,
        "r": 0,
        "w1": 0.06469200420498891,
        "wm": 0.9872305336094472,
        "ratio": 15.260472229013336,
        "lowerRatio": 0.2634166537657884,
        "logRatio": 4.08746284125034
      },
      "power": {
        "span": 0.5415799975862507,
        "r": 0,
        "w1": 0.06713199617765336,
        "wm": 0.936352080040548,
        "ratio": 13.947925480461688,
        "lowerRatio": 0.2634166537657884,
        "logRatio": 4.08746284125034
      },
      "peaks": [
        {
          "omega": 0.06902913545485385,
          "peakFraction": 0.09032583541343274,
          "resolution": 0.04908738521234052
        },
        {
          "omega": 0.9510680884890974,
          "peakFraction": 0.02742340588237246,
          "resolution": 0.04908738521234052
        }
      ],
      "ratio": 13.777777777777775
    },
    {
      "n": 32,
      "e": 0.5,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00006212189560361736,
      "snap": [
        {
          "span": 1.7544325209586542,
          "r": 0,
          "w1": 0.060353101960358375,
          "wm": 1.0136098386118768,
          "ratio": 16.794660186275834,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 2.318751285661008,
          "r": 0,
          "w1": 0.0756596456004761,
          "wm": 0.9255781463193352,
          "ratio": 12.23344543809905,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 1.4468286639689905,
          "r": 0,
          "w1": 0.089120152255968,
          "wm": 1.3275149513289306,
          "ratio": 14.89578863730041,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        },
        {
          "span": 1.8287273217762454,
          "r": 0,
          "w1": 0.06732081920729914,
          "wm": 1.006656500110845,
          "ratio": 14.953123149186219,
          "lowerRatio": 0.2634166537657884,
          "logRatio": 4.08746284125034
        }
      ],
      "random": {
        "span": 1.8287273217762454,
        "r": 0,
        "w1": 0.06189463430977966,
        "wm": 1.0676205554719203,
        "ratio": 17.249000133493492,
        "lowerRatio": 0.2634166537657884,
        "logRatio": 4.08746284125034
      },
      "power": {
        "span": 0.6376990465593314,
        "r": 0,
        "w1": 0.06263113165024271,
        "wm": 0.8680316210712802,
        "ratio": 13.85942738379239,
        "lowerRatio": 0.2634166537657884,
        "logRatio": 4.08746284125034
      },
      "peaks": [
        {
          "omega": 0.05368932757599744,
          "peakFraction": 0.10218855495269955,
          "resolution": 0.04908738521234052
        },
        {
          "omega": 1.1121360712170898,
          "peakFraction": 0.041903468521066745,
          "resolution": 0.04908738521234052
        }
      ],
      "ratio": 20.714285714285715
    },
    {
      "n": 32,
      "e": 0.1,
      "seed": 961205,
      "mode": "locked",
      "dt": 0.01,
      "err": 0.00004453997960829348,
      "snap": [
        {
          "span": 0,
          "r": 0,
          "w1": 0.09813534865483615,
          "wm": 1.4142135623730914,
          "ratio": 14.41084768901362,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.09813534865483615,
          "wm": 1.4142135623730914,
          "ratio": 14.41084768901362,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.09813534865483615,
          "wm": 1.4142135623730914,
          "ratio": 14.41084768901362,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.09813534865483615,
          "wm": 1.4142135623730914,
          "ratio": 14.41084768901362,
          "lowerRatio": 2.406642563509889,
          "logRatio": 4.08746284125034
        }
      ],
      "random": {
        "span": 0,
        "r": 0,
        "w1": 0.09813534865483615,
        "wm": 1.4142135623730914,
        "ratio": 14.41084768901362,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "power": {
        "span": 0,
        "r": 0,
        "w1": 0.09813534865483615,
        "wm": 1.4142135623730914,
        "ratio": 14.41084768901362,
        "lowerRatio": 2.406642563509889,
        "logRatio": 4.08746284125034
      },
      "peaks": [
        {
          "omega": 0.09970875121256668,
          "peakFraction": 0.10376040846248225,
          "resolution": 0.04908738521234052
        },
        {
          "omega": 1.4112623248547898,
          "peakFraction": 0.10351210904797266,
          "resolution": 0.04908738521234052
        }
      ],
      "ratio": 14.153846153846152
    },
    {
      "n": 64,
      "e": 0.1,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00004119146886871761,
      "snap": [
        {
          "span": 0.7511353887916106,
          "r": 0,
          "w1": 0.0455959846596263,
          "wm": 1.3036876579607473,
          "ratio": 28.592159324834554,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.8966310694835378,
          "r": 0,
          "w1": 0.044802713513834774,
          "wm": 1.3064687438799294,
          "ratio": 29.160482511321568,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.7863030637902617,
          "r": 0,
          "w1": 0.04518599479615386,
          "wm": 1.394883631493133,
          "ratio": 30.869822337337645,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.8117721997655696,
          "r": 0,
          "w1": 0.044048076351389166,
          "wm": 1.2610401715618937,
          "ratio": 28.628722886830985,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 0.8117721997655696,
        "r": 0,
        "w1": 0.04421745135087526,
        "wm": 1.2815502272142871,
        "ratio": 28.982905799904717,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.27364045483263527,
        "r": 0,
        "w1": 0.04018396670223281,
        "wm": 1.141755945059642,
        "ratio": 28.413221460194986,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.04601942363656923,
          "peakFraction": 0.09687337908937378,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.3537380453090782,
          "peakFraction": 0.0643557471654354,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 29.416666666666664
    },
    {
      "n": 64,
      "e": 0.1,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.000057673381309131244,
      "snap": [
        {
          "span": 0.7585853371772047,
          "r": 0,
          "w1": 0.04402380547852195,
          "wm": 1.269643350907633,
          "ratio": 28.839927332657748,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.8018661700211842,
          "r": 0,
          "w1": 0.0466421875543986,
          "wm": 1.3637959453331128,
          "ratio": 29.23953649777946,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.6900579330030074,
          "r": 0,
          "w1": 0.04311318039504761,
          "wm": 1.2328970358638378,
          "ratio": 28.596754509102748,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.9877584065964098,
          "r": 0,
          "w1": 0.04445959217367459,
          "wm": 1.3158808211681328,
          "ratio": 29.597231032346087,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 0.9877584065964098,
        "r": 0,
        "w1": 0.046563938336991115,
        "wm": 1.307641410747504,
        "ratio": 28.08270643440599,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.26992673623974556,
        "r": 0,
        "w1": 0.040294339958068574,
        "wm": 1.145120626229398,
        "ratio": 28.418895244866718,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.04601942363656923,
          "peakFraction": 0.0969864732990231,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.2540292940965116,
          "peakFraction": 0.03469958570365191,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 27.250000000000004
    },
    {
      "n": 64,
      "e": 0.5,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.0000401473751014958,
      "snap": [
        {
          "span": 1.678091120948948,
          "r": 0,
          "w1": 0.032770110888799074,
          "wm": 1.0283834936813019,
          "ratio": 31.381752023085358,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 1.805435198934227,
          "r": 0,
          "w1": 0.03163054458982407,
          "wm": 0.9852162891616552,
          "ratio": 31.14762334754778,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.0950627600173077,
          "r": 0,
          "w1": 0.03513704614357112,
          "wm": 1.120345367366479,
          "ratio": 31.88501852969402,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.243174727660977,
          "r": 0,
          "w1": 0.030992040155078074,
          "wm": 0.9738416401782454,
          "ratio": 31.422314739698752,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 2.243174727660977,
        "r": 0,
        "w1": 0.029958880692521773,
        "wm": 1.008169034908805,
        "ratio": 33.65175906456547,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.6071335962926296,
        "r": 0,
        "w1": 0.03131369677399568,
        "wm": 0.8733497459615284,
        "ratio": 27.890343074625342,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.030679615757712823,
          "peakFraction": 0.0971248577946014,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 0.9970875121256667,
          "peakFraction": 0.011326213166262493,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 32.5
    },
    {
      "n": 64,
      "e": 0.5,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00005660224760450916,
      "snap": [
        {
          "span": 1.849050798441975,
          "r": 0,
          "w1": 0.034427862961431015,
          "wm": 1.099156338695848,
          "ratio": 31.92635976061643,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.2440897730914724,
          "r": 0,
          "w1": 0.03326056045319693,
          "wm": 0.9303737752756036,
          "ratio": 27.972281963943217,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.089414955788053,
          "r": 0,
          "w1": 0.033904456103124085,
          "wm": 0.9704244044672001,
          "ratio": 28.622326266363007,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.305054678569105,
          "r": 0,
          "w1": 0.03529428318921648,
          "wm": 1.0275579077954695,
          "ratio": 29.114004165678054,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 2.305054678569105,
        "r": 0,
        "w1": 0.029628983988977065,
        "wm": 1.0644510006703578,
        "ratio": 35.92600411361955,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.5687436290588282,
        "r": 0,
        "w1": 0.03223566618712879,
        "wm": 0.9010331884183986,
        "ratio": 27.951436870821286,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.02684466378799872,
          "peakFraction": 0.10672957397887063,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.0584467436410923,
          "peakFraction": 0.035885551384101384,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 39.42857142857142
    },
    {
      "n": 64,
      "e": 0.1,
      "seed": 961205,
      "mode": "locked",
      "dt": 0.01,
      "err": 0.000040074403097944966,
      "snap": [
        {
          "span": 0,
          "r": 0,
          "w1": 0.04908245704582546,
          "wm": 1.4142135623730914,
          "ratio": 28.8130148222352,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.04908245704582546,
          "wm": 1.4142135623730914,
          "ratio": 28.8130148222352,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.04908245704582546,
          "wm": 1.4142135623730914,
          "ratio": 28.8130148222352,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.04908245704582546,
          "wm": 1.4142135623730914,
          "ratio": 28.8130148222352,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 0,
        "r": 0,
        "w1": 0.04908245704582546,
        "wm": 1.4142135623730914,
        "ratio": 28.8130148222352,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0,
        "r": 0,
        "w1": 0.04908245704582546,
        "wm": 1.4142135623730914,
        "ratio": 28.8130148222352,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.04985437560628334,
          "peakFraction": 0.10385313652488744,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.415097276824504,
          "peakFraction": 0.10391500163665222,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 28.384615384615383
    },
    {
      "n": 128,
      "e": 0.1,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.00003440306357216372,
      "snap": [
        {
          "span": 0.954062309070527,
          "r": 0,
          "w1": 0.023676338628113993,
          "wm": 1.3569450236891965,
          "ratio": 57.3122831618027,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 1.0568612211621908,
          "r": 0,
          "w1": 0.022617415568514602,
          "wm": 1.3073785546104246,
          "ratio": 57.804064776985776,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0.9704536229717543,
          "r": 0,
          "w1": 0.022711502611255534,
          "wm": 1.3238511726206101,
          "ratio": 58.28989808734743,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0.9170454839080129,
          "r": 0,
          "w1": 0.02303126134554809,
          "wm": 1.3314946132009542,
          "ratio": 57.812492039578636,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        }
      ],
      "random": {
        "span": 0.9170454839080129,
        "r": 0,
        "w1": 0.022684753160853895,
        "wm": 1.3393152735746148,
        "ratio": 59.04032828031004,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "power": {
        "span": 0.22702072417649824,
        "r": 0,
        "w1": 0.020645765245878304,
        "wm": 1.1774851880598514,
        "ratio": 57.03277035443978,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "peaks": [
        {
          "omega": 0.023009711818284616,
          "peakFraction": 0.09800945854524548,
          "resolution": 0.01227184630308513
        },
        {
          "omega": 1.3920875650062194,
          "peakFraction": 0.026685159092079178,
          "resolution": 0.01227184630308513
        }
      ],
      "ratio": 60.50000000000001
    },
    {
      "n": 128,
      "e": 0.1,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.000050311599008923125,
      "snap": [
        {
          "span": 1.0522287501293828,
          "r": 0,
          "w1": 0.022950616029286695,
          "wm": 1.2985588190925716,
          "ratio": 56.580564871788795,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0.9027908255512098,
          "r": 0,
          "w1": 0.022505723268166477,
          "wm": 1.3226672219525755,
          "ratio": 58.77026062181436,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0.8341929834623691,
          "r": 0,
          "w1": 0.022890261248360633,
          "wm": 1.329502358328,
          "ratio": 58.08157206695127,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 1.0259243786125127,
          "r": 0,
          "w1": 0.02270505931131683,
          "wm": 1.333113811135197,
          "ratio": 58.714394569792475,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        }
      ],
      "random": {
        "span": 1.0259243786125127,
        "r": 0,
        "w1": 0.022480714898851208,
        "wm": 1.2948765241595175,
        "ratio": 57.59943711690803,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "power": {
        "span": 0.2221580733265996,
        "r": 0,
        "w1": 0.020722910773595508,
        "wm": 1.1821548429469082,
        "ratio": 57.04579129169312,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "peaks": [
        {
          "omega": 0.023009711818284616,
          "peakFraction": 0.09212101274738013,
          "resolution": 0.01227184630308513
        },
        {
          "omega": 1.349903093339364,
          "peakFraction": 0.022713728834659132,
          "resolution": 0.01227184630308513
        }
      ],
      "ratio": 58.666666666666664
    },
    {
      "n": 128,
      "e": 0.5,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.0000353603485416798,
      "snap": [
        {
          "span": 1.9670008586255714,
          "r": 0,
          "w1": 0.016953556229332083,
          "wm": 0.9883977590792422,
          "ratio": 58.30032034041167,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 1.7892947682020577,
          "r": 0,
          "w1": 0.016985334034964737,
          "wm": 1.0440126513039352,
          "ratio": 61.4655354528094,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 2.4549520192864276,
          "r": 0,
          "w1": 0.016451974452609902,
          "wm": 1.0498483118612008,
          "ratio": 63.81290676601162,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 1.9886186847055725,
          "r": 0,
          "w1": 0.016027318542077153,
          "wm": 1.0248648070955249,
          "ratio": 63.944870403923574,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        }
      ],
      "random": {
        "span": 1.9886186847055725,
        "r": 0,
        "w1": 0.015720968849976997,
        "wm": 0.9893546679878313,
        "ratio": 62.93216896675417,
        "lowerRatio": 1.053269955115465,
        "logRatio": 6.022367813028454
      },
      "power": {
        "span": 0.5879494948908378,
        "r": 0,
        "w1": 0.015605650284341096,
        "wm": 0.8745797958195312,
        "ratio": 56.04250895568866,
        "lowerRatio": 1.053269955115465,
        "logRatio": 6.022367813028454
      },
      "peaks": [
        {
          "omega": 0.019174759848570512,
          "peakFraction": 0.09352038065892193,
          "resolution": 0.01227184630308513
        },
        {
          "omega": 1.048859363716807,
          "peakFraction": 0.008429545328104247,
          "resolution": 0.01227184630308513
        }
      ],
      "ratio": 54.7
    },
    {
      "n": 128,
      "e": 0.5,
      "seed": 961206,
      "mode": "mobile",
      "dt": 0.01,
      "err": 0.0000492966395857497,
      "snap": [
        {
          "span": 1.9965757648229947,
          "r": 0,
          "w1": 0.017014849883401205,
          "wm": 1.057954474592903,
          "ratio": 62.17830200341573,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 2.1529923889444307,
          "r": 0,
          "w1": 0.016342679789698736,
          "wm": 1.0391141613298767,
          "ratio": 63.58285022416339,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 1.9235083578691423,
          "r": 0,
          "w1": 0.018098346894478624,
          "wm": 1.2013024500484923,
          "ratio": 66.37636338018149,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        },
        {
          "span": 2.1402017374946767,
          "r": 0,
          "w1": 0.01858483802688837,
          "wm": 1.0928906806770093,
          "ratio": 58.80549935898421,
          "lowerRatio": 1.053269955115465,
          "logRatio": 6.022367813028454
        }
      ],
      "random": {
        "span": 2.1402017374946767,
        "r": 0,
        "w1": 0.01758275519449104,
        "wm": 1.125950142962338,
        "ratio": 64.0371847590255,
        "lowerRatio": 1.053269955115465,
        "logRatio": 6.022367813028454
      },
      "power": {
        "span": 0.5209005451014036,
        "r": 0,
        "w1": 0.016445791015170748,
        "wm": 0.9247263952602697,
        "ratio": 56.22875752265351,
        "lowerRatio": 1.053269955115465,
        "logRatio": 6.022367813028454
      },
      "peaks": [
        {
          "omega": 0.017257283863713464,
          "peakFraction": 0.10233156571166835,
          "resolution": 0.01227184630308513
        },
        {
          "omega": 1.0814564554593769,
          "peakFraction": 0.014685118036223395,
          "resolution": 0.01227184630308513
        }
      ],
      "ratio": 62.66666666666666
    },
    {
      "n": 128,
      "e": 0.1,
      "seed": 961205,
      "mode": "locked",
      "dt": 0.01,
      "err": 0.000032819113814808176,
      "snap": [
        {
          "span": 0,
          "r": 0,
          "w1": 0.0245430765714409,
          "wm": 1.4142135623730914,
          "ratio": 57.62169051041934,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.0245430765714409,
          "wm": 1.4142135623730914,
          "ratio": 57.62169051041934,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.0245430765714409,
          "wm": 1.4142135623730914,
          "ratio": 57.62169051041934,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        },
        {
          "span": 0,
          "r": 0,
          "w1": 0.0245430765714409,
          "wm": 1.4142135623730914,
          "ratio": 57.62169051041934,
          "lowerRatio": 9.622946266339085,
          "logRatio": 6.022367813028454
        }
      ],
      "random": {
        "span": 0,
        "r": 0,
        "w1": 0.0245430765714409,
        "wm": 1.4142135623730914,
        "ratio": 57.62169051041934,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "power": {
        "span": 0,
        "r": 0,
        "w1": 0.0245430765714409,
        "wm": 1.4142135623730914,
        "ratio": 57.62169051041934,
        "lowerRatio": 9.622946266339085,
        "logRatio": 6.022367813028454
      },
      "peaks": [
        {
          "omega": 0.02492718780314167,
          "peakFraction": 0.10389350071308188,
          "resolution": 0.01227184630308513
        },
        {
          "omega": 1.415097276824504,
          "peakFraction": 0.1034502027164544,
          "resolution": 0.01227184630308513
        }
      ],
      "ratio": 56.76923076923077
    },
    {
      "n": 64,
      "e": 0.1,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.005,
      "err": 0.00001029721764433944,
      "snap": [
        {
          "span": 0.7512027540892383,
          "r": 0,
          "w1": 0.045596280153265285,
          "wm": 1.3036946636206297,
          "ratio": 28.59212767441662,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.8960356330296168,
          "r": 0,
          "w1": 0.0448026581206994,
          "wm": 1.3065308414474233,
          "ratio": 29.16190458895539,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.7880469157202443,
          "r": 0,
          "w1": 0.045192879744360745,
          "wm": 1.3951373494180137,
          "ratio": 30.87073356045875,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        },
        {
          "span": 0.8038247951451378,
          "r": 0,
          "w1": 0.04405670278053214,
          "wm": 1.2617695077611035,
          "ratio": 28.63967178947982,
          "lowerRatio": 4.811835455529682,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 0.8038247951451378,
        "r": 0,
        "w1": 0.044233689725159224,
        "wm": 1.2825505546871907,
        "ratio": 28.99488065897659,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.2731482566890702,
        "r": 0,
        "w1": 0.04019857941889062,
        "wm": 1.1422013789021266,
        "ratio": 28.413973712846403,
        "lowerRatio": 4.811835455529682,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.04601942363656923,
          "peakFraction": 0.09688075072663845,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.3537380453090782,
          "peakFraction": 0.06427192163198724,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 29.416666666666664
    },
    {
      "n": 64,
      "e": 0.5,
      "seed": 961205,
      "mode": "mobile",
      "dt": 0.005,
      "err": 0.000010035922799689345,
      "snap": [
        {
          "span": 1.6733003840232628,
          "r": 0,
          "w1": 0.03278156330024633,
          "wm": 1.0204069889588416,
          "ratio": 31.12746575301899,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 1.6876632653776655,
          "r": 0,
          "w1": 0.03231960895308994,
          "wm": 0.9313372422224934,
          "ratio": 28.816476201004658,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 1.5698637183620787,
          "r": 0,
          "w1": 0.03289862575469996,
          "wm": 1.0060972737057523,
          "ratio": 30.5817416571578,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        },
        {
          "span": 2.011711683144127,
          "r": 0,
          "w1": 0.03497726766499754,
          "wm": 1.0653231813698532,
          "ratio": 30.457587241325417,
          "lowerRatio": 0.5266746351891314,
          "logRatio": 5.044394119358453
        }
      ],
      "random": {
        "span": 2.011711683144127,
        "r": 0,
        "w1": 0.03440295877514999,
        "wm": 1.0552244061344334,
        "ratio": 30.67248991667092,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "power": {
        "span": 0.5727668205901257,
        "r": 0,
        "w1": 0.03213790395702391,
        "wm": 0.8980950520206589,
        "ratio": 27.945041257875047,
        "lowerRatio": 0.5266746351891314,
        "logRatio": 5.044394119358453
      },
      "peaks": [
        {
          "omega": 0.030679615757712823,
          "peakFraction": 0.10011443826614061,
          "resolution": 0.02454369260617026
        },
        {
          "omega": 1.3767477571273627,
          "peakFraction": 0.025609799029826637,
          "resolution": 0.02454369260617026
        }
      ],
      "ratio": 44.87499999999999
    }
  ]
}
```
