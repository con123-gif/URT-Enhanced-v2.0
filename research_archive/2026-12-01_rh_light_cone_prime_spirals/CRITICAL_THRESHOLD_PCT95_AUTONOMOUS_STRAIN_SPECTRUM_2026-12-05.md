# PCT95 — autonomous geometry and instantaneous wave spectrum
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped finite calculation and exact comparison bound). P1/G1 OPEN. Manager handoff: local autonomous strain does not automatically select logarithmic rank frequencies. Do not confuse frozen-coordinate spectrum with measured dynamical resonances. No notification requested for conventional or inconclusive results.

Preflight: PCT94 9af317628318b3dad757a9fdcd9c237a6789a9d7 inspected; PCT93 previous result via PCT94 provenance (not independently rerun). AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD e38a22a8 opening, CI summary 7b077ed4 (PASS for ae5c2ca, unrelated to PCT95). Search autonomous geometry strain stiffness returned PG71 local polarization instability, PG63 uniform depth backreaction, X93 nonlinear geometric spring and PS76 edge self-trapping; inspected openings of all four. These do not test the frozen acoustic rank spectrum of this chain. Search annealed geometry acoustic and PCT95 yielded no matches. Not exhaustive, board tail and auxiliary archive not all inspected. No alterations to prior records, gates, workflows or schedules. Independent RH lane only.

Physical hypothesis: reciprocal wave pressure on local geometric degrees of freedom might generate an ordered logarithmic frequency hierarchy without explicitly prescribing one. Model: N bonds, N-1 moving wave masses, fixed ends; each bond has autonomous dimensionless log compliance coordinate g_j, with sum g_j=0 and sum gdot_j=0; geometry inertia and stiffness independently set to 1, gradient stiffness J=.2. Dimensionless time sqrt(m/k0); displacements measured in a chosen reference length, energy in k0 times that length squared. H = sum p_i²/2 + sum [exp(-2g_j)(x_{j+1}-x_j)²/2 + M gdot_j²/2 + K g_j²/2] + J sum (g_{j+1}-g_j)²/2. Geometric acceleration = [exp(-2g_j)(difference x)² - K g_j - J discrete Neumann Laplacian with positive sign convention - spatial mean]/M. Wave acceleration is the difference of spring forces. The constraint reaction does no work because sum gdot=0. Thus H conserved, positive and coercive at fixed N. The projected constraint is global, not a model of strictly local causal mechanics; it can be interpreted as an ideal imposed mean log compliance, not derived from microphysics. No imposed prime logs or zeta frequencies. No assumption of mixing/equilibration. Broadband initial wave velocities from seeded uniform random draws normalized to fixed energy density, zero initial strain and all positions zero. Locked geometry controls, random permutation and smooth rank-power stiffness controls (latter two are static at matched strain RMS, not dynamical). N=32,64,128, two energy densities, 3 seeds; three timestep refinements.

Exact physical prediction: at fixed geometry the wave stiffness matrix is D^T diag(exp(-2g_j)) D. Quadratic form comparison and min-max give exp(-gmax) omega_j^0 <= omega_j <= exp(-gmin) omega_j^0 for all ordered frequencies; omega_j^0=2 sin(pi*j/(2N)). Consequently a strict omega_j=C log(j+1) hierarchy across the entire rank interval requires span(g)>=log(cot(pi/(2N))*log(2)/log(N)). This necessary bound grows as log(N/log N). Bounded contrast cannot realize this full-rank hierarchy at increasing N, regardless of how g evolves. Not a restriction on general wave systems, sparse spectral subsets or zeta-zero frequencies, and no claim that this particular log rank target is the physical RH spectrum. A genuinely evolving geometry could evade the bounded-contrast premise. Test frozen spectrum only, not nonlinear full normal modes; no physical frequency measurement. Rank shape error is scale-fitted relative Euclidean error; comparison also includes generic powers 0.25,0.5,1,2 and uniform acoustic dispersion. No universal threshold or arithmetic-specific prediction found. The numerical findings are ordinary inhomogeneous acoustic physics.

Numerical audit: initial implementation mishandled zero pivots in Sturm count (uniform reference shape error ~0.05). Fixed by replacing near-zero pivots before counting; final version checks exact uniform spectrum and first two spectral moments. Energy and constraint tolerance checks passed. Early refinement passes; late high-energy trajectories differ substantially, so no pointwise long-time convergence claim. No inferred equilibrium, measured real-time spectrum, dissipation, lab validation, or independent CI replay. Next: investigate whether a local, rather than globally projected, geometry can sustain an unbounded hierarchy with finite energy density and directly measure time-domain spectral response; check peer overlap first.

## Executed code (Node/V8)
```javascript
function experiment(){
 const rows=[],seed0=951205;
 function run(n,energy,seed,law,dt,T){
  let state=seed;const rng=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296};
  const x=new Float64Array(n+1),p=new Float64Array(n+1),g=new Float64Array(n),v=new Float64Array(n),f=new Float64Array(n+1),a=new Float64Array(n);
  const K=1,J=.2,M=1;
  for(let i=1;i<n;i++)p[i]=2*rng()-1;let norm=p.reduce((s,x)=>s+x*x,0);for(let i=1;i<n;i++)p[i]*=Math.sqrt(2*n*energy/norm);
  function forces(){let mean=0;f.fill(0);for(let j=0;j<n;j++){let d=x[j+1]-x[j],k=Math.exp(-2*g[j]),z=k*d;f[j]+=z;f[j+1]-=z;a[j]=(k*d*d-K*g[j]-J*((j?g[j]-g[j-1]:0)+(j+1<n?g[j]-g[j+1]:0)))/M;mean+=a[j]}mean/=n;for(let j=0;j<n;j++)a[j]=law==="mobile"?a[j]-mean:0}
  function energies(){let wave=0,geom=0;for(let i=1;i<n;i++)wave+=p[i]*p[i]/2;for(let j=0;j<n;j++){wave+=Math.exp(-2*g[j])*(x[j+1]-x[j])**2/2;geom+=(M*v[j]**2+K*g[j]**2)/2;if(j)geom+=J*(g[j]-g[j-1])**2/2}return {wave,geom,total:wave+geom}}
  function spectrum(strain){let k=Array.from(strain,z=>Math.exp(-2*z)),d=Array.from({length:n-1},(_,j)=>k[j]+k[j+1]);const count=l=>{let u=d[0]-l;if(Math.abs(u)<1e-15)u=-1e-15;let c=u<0?1:0;for(let j=1;j<n-1;j++){u=d[j]-l-k[j]**2/u;if(Math.abs(u)<1e-15)u=-1e-15;if(u<0)c++}return c};let upper=4*Math.max(...k);let vals=d.map((_,i)=>{let lo=0,hi=upper;for(let j=0;j<54;j++){let m=(lo+hi)/2;if(count(m)>i)hi=m;else lo=m}return (lo+hi)/2});let trace=d.reduce((s,z)=>s+z,0),trace2=d.reduce((s,z)=>s+z*z,0)+2*k.slice(1,-1).reduce((s,z)=>s+z*z,0);let err=Math.max(Math.abs(vals.reduce((s,z)=>s+z,0)/trace-1),Math.abs(vals.reduce((s,z)=>s+z*z,0)/trace2-1));if(err>1e-9)throw Error("spectral moment "+err);return {w:vals.map(Math.sqrt),err}}
  function metrics(strain){let {w,err}=spectrum(strain),m=w.length;const fit=b=>{let ab=0,bb=0,aa=0;for(let i=0;i<m;i++){ab+=w[i]*b[i];bb+=b[i]**2;aa+=w[i]**2}let scale=ab/bb;return Math.sqrt(w.reduce((s,z,i)=>s+(z-scale*b[i])**2,0)/aa)};let rank=Array.from({length:m},(_,i)=>i+1),unif=rank.map(i=>2*Math.sin(Math.PI*i/(2*n))),logs=rank.map(i=>Math.log(i+1));let powers=[.25,.5,1,2].map(q=>({q,err:fit(rank.map(i=>i**q))}));let span=Math.max(...strain)-Math.min(...strain),ratio=w[m-1]/w[0],ur=unif[m-1]/unif[0],lr=logs[m-1]/logs[0],bound=ur*Math.exp(-span),acousticError=fit(unif);
   if(ratio<bound*(1-1e-8))throw Error("spectral bound");if(span===0&&acousticError>1e-10)throw Error("uniform spectrum");
   return {span,ratio,logRatio:lr,ratioLowerBound:bound,necessarySpanForLog:Math.log(ur/lr),logError:fit(logs),acousticError,powers,momentError:err};
  }
  forces();let initial=energies().total,maxError=0,maxConstraint=0,maxGeom=0,snapshots=[];
  for(let s=1;s<=Math.round(T/dt);s++){for(let i=1;i<n;i++){p[i]+=.5*dt*f[i];x[i]+=dt*p[i]}for(let j=0;j<n;j++){v[j]+=.5*dt*a[j];g[j]+=dt*v[j]}forces();for(let i=1;i<n;i++)p[i]+=.5*dt*f[i];for(let j=0;j<n;j++)v[j]+=.5*dt*a[j];if(s%Math.round(2/dt)===0){let e=energies();maxError=Math.max(maxError,Math.abs(e.total/initial-1));maxGeom=Math.max(maxGeom,e.geom/initial);maxConstraint=Math.max(maxConstraint,Math.abs(g.reduce((s,z)=>s+z,0)),Math.abs(v.reduce((s,z)=>s+z,0)));if([2,10,40,80,120].includes(Math.round(s*dt)))snapshots.push({t:s*dt,geom:e.geom/initial,...metrics(g)})}}
  const shuffle=Array.from(g);for(let j=n-1;j>0;j--){let i=Math.floor(rng()*(j+1));[shuffle[i],shuffle[j]]=[shuffle[j],shuffle[i]]}
  const power=Array.from({length:n},(_,j)=>Math.log(j+1));let avg=power.reduce((s,z)=>s+z,0)/n,sd=Math.sqrt(power.reduce((s,z)=>s+(z-avg)**2,0)/n),gsd=Math.sqrt(g.reduce((s,z)=>s+z*z,0)/n);for(let i=0;i<n;i++)power[i]=(power[i]-avg)*gsd/sd;
  if(!(maxError<.002&&maxConstraint<1e-8))throw Error("integrator "+[n,energy,seed,dt,maxError,maxConstraint]);
  return {n,energy,seed,law,dt,T,maxError,maxConstraint,maxGeom,snapshots,shuffle:metrics(shuffle),power:metrics(power)};
 }
 for(let n of [32,64,128])for(let energy of [.1,1])for(let j=0;j<3;j++)rows.push(run(n,energy,seed0+j,"mobile",.01,120));
 for(let n of [32,64,128])rows.push(run(n,1,seed0,"locked",.01,120));
 for(let n of [32,64,128])rows.push(run(n,1,seed0,"mobile",.005,120));
 const coarse=rows.filter(r=>r.law==="mobile"&&r.dt===.01),last=r=>r.snapshots.at(-1),refinements=rows.filter(r=>r.dt===.005).map(r=>{let a=coarse.find(q=>q.n===r.n&&q.energy===r.energy&&q.seed===r.seed);return {n:r.n,diffEarlyLog:Math.abs(r.snapshots[0].logError-a.snapshots[0].logError),diffLateLog:Math.abs(last(r).logError-last(a).logError)}});
 if(refinements.some(r=>r.diffEarlyLog>1e-4))throw Error("early refinement");
 const summary={runs:rows.length,coarseMobile:coarse.length,maxEnergyError:Math.max(...rows.map(r=>r.maxError)),maxConstraint:Math.max(...rows.map(r=>r.maxConstraint)),maxMomentError:Math.max(...rows.flatMap(r=>[...r.snapshots,r.shuffle,r.power].map(s=>s.momentError))),lowEnergySpanFails:coarse.filter(r=>r.energy===.1&&last(r).span<last(r).necessarySpanForLog).length,acousticBeatsLog:coarse.filter(r=>last(r).acousticError<last(r).logError).length,powerFitBeatsLog:coarse.filter(r=>Math.min(...last(r).powers.map(p=>p.err))<last(r).logError).length,shuffleBeatsLog:coarse.filter(r=>r.shuffle.logError<last(r).logError).length,refinements,rows:coarse.map(r=>({n:r.n,e:r.energy,seed:r.seed,maxGeom:r.maxGeom,span:last(r).span,ratio:last(r).ratio,targetRatio:last(r).logRatio,logError:last(r).logError,acousticError:last(r).acousticError}))};
 return {summary,rows}
}
console.log(JSON.stringify(experiment(),null,2));
```
## Executed receipt
```json
{
  "summary": {
    "runs": 24,
    "coarseMobile": 18,
    "maxEnergyError": 0.00005204068485364921,
    "maxConstraint": 1.0595135879754025e-11,
    "maxMomentError": 1.3322676295501878e-15,
    "lowEnergySpanFails": 9,
    "acousticBeatsLog": 18,
    "powerFitBeatsLog": 18,
    "shuffleBeatsLog": 13,
    "refinements": [
      {
        "n": 32,
        "diffEarlyLog": 0.000009224753012238018,
        "diffLateLog": 0.06714341331866791
      },
      {
        "n": 64,
        "diffEarlyLog": 0.00000902993077761538,
        "diffLateLog": 0.07219019271726107
      },
      {
        "n": 128,
        "diffEarlyLog": 0.000009427429131292353,
        "diffLateLog": 0.020335105750708182
      }
    ],
    "rows": [
      {
        "n": 32,
        "e": 0.1,
        "seed": 951205,
        "maxGeom": 0.4202667119962629,
        "span": 0.72362625930615,
        "ratio": 27.10189026315961,
        "targetRatio": 5,
        "logError": 0.21424243004161003,
        "acousticError": 0.07482441540192353
      },
      {
        "n": 32,
        "e": 0.1,
        "seed": 951206,
        "maxGeom": 0.520899253017911,
        "span": 0.6355147752587339,
        "ratio": 23.7114294224456,
        "targetRatio": 5,
        "logError": 0.20924012245621681,
        "acousticError": 0.05661375774589827
      },
      {
        "n": 32,
        "e": 0.1,
        "seed": 951207,
        "maxGeom": 0.510180995986786,
        "span": 1.007495442650899,
        "ratio": 30.57399714107383,
        "targetRatio": 5,
        "logError": 0.2363151756612798,
        "acousticError": 0.11309890766174649
      },
      {
        "n": 32,
        "e": 1,
        "seed": 951205,
        "maxGeom": 0.6403295524051498,
        "span": 1.88653644300437,
        "ratio": 59.58142683015831,
        "targetRatio": 5,
        "logError": 0.3967236742623942,
        "acousticError": 0.29412694196832784
      },
      {
        "n": 32,
        "e": 1,
        "seed": 951206,
        "maxGeom": 0.5803304354305026,
        "span": 1.8782770263220394,
        "ratio": 40.43836273193726,
        "targetRatio": 5,
        "logError": 0.407308335682213,
        "acousticError": 0.2907151800162949
      },
      {
        "n": 32,
        "e": 1,
        "seed": 951207,
        "maxGeom": 0.5671806983993274,
        "span": 3.33068554280595,
        "ratio": 92.74435383446801,
        "targetRatio": 5,
        "logError": 0.43855940486977646,
        "acousticError": 0.3330460249714059
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 951205,
        "maxGeom": 0.4655822865241198,
        "span": 0.9108728897375613,
        "ratio": 54.87716934114961,
        "targetRatio": 6,
        "logError": 0.2546960316355731,
        "acousticError": 0.07851419915664333
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 951206,
        "maxGeom": 0.4656887756519102,
        "span": 0.7344372846148197,
        "ratio": 50.14652333930574,
        "targetRatio": 6,
        "logError": 0.2381432700578595,
        "acousticError": 0.051838224942502176
      },
      {
        "n": 64,
        "e": 0.1,
        "seed": 951207,
        "maxGeom": 0.4953193073085087,
        "span": 0.8265259210060547,
        "ratio": 54.624975122556016,
        "targetRatio": 6,
        "logError": 0.25509677986130874,
        "acousticError": 0.08209070363904374
      },
      {
        "n": 64,
        "e": 1,
        "seed": 951205,
        "maxGeom": 0.5616635150466236,
        "span": 2.789967536650485,
        "ratio": 234.3700102515647,
        "targetRatio": 6,
        "logError": 0.5198538306914229,
        "acousticError": 0.41716129446105055
      },
      {
        "n": 64,
        "e": 1,
        "seed": 951206,
        "maxGeom": 0.5158563532376723,
        "span": 3.022782255174275,
        "ratio": 216.30229202851362,
        "targetRatio": 6,
        "logError": 0.526810462679738,
        "acousticError": 0.41284382156535315
      },
      {
        "n": 64,
        "e": 1,
        "seed": 951207,
        "maxGeom": 0.5797041182992211,
        "span": 3.3037561585924324,
        "ratio": 254.7369180964714,
        "targetRatio": 6,
        "logError": 0.6104821746901957,
        "acousticError": 0.5379230941971408
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 951205,
        "maxGeom": 0.4500047032547714,
        "span": 1.0620604063971624,
        "ratio": 122.49503909405621,
        "targetRatio": 7,
        "logError": 0.27943927145433495,
        "acousticError": 0.08211381434276069
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 951206,
        "maxGeom": 0.48930818177095053,
        "span": 1.0006952841492645,
        "ratio": 117.10955581564926,
        "targetRatio": 7,
        "logError": 0.2834391600938798,
        "acousticError": 0.09335436454344585
      },
      {
        "n": 128,
        "e": 0.1,
        "seed": 951207,
        "maxGeom": 0.4518958782846806,
        "span": 0.7724925738743245,
        "ratio": 104.36099770242161,
        "targetRatio": 7,
        "logError": 0.2717952215127394,
        "acousticError": 0.06551702209370941
      },
      {
        "n": 128,
        "e": 1,
        "seed": 951205,
        "maxGeom": 0.5477762898684635,
        "span": 3.547482707202835,
        "ratio": 525.7015447192939,
        "targetRatio": 7,
        "logError": 0.5509726770528847,
        "acousticError": 0.435670326078606
      },
      {
        "n": 128,
        "e": 1,
        "seed": 951206,
        "maxGeom": 0.5347897918170513,
        "span": 3.5552877559813107,
        "ratio": 488.99862298505775,
        "targetRatio": 7,
        "logError": 0.5349987334130875,
        "acousticError": 0.41193448078682016
      },
      {
        "n": 128,
        "e": 1,
        "seed": 951207,
        "maxGeom": 0.5315468601236364,
        "span": 3.6523402607076703,
        "ratio": 619.179113025917,
        "targetRatio": 7,
        "logError": 0.580674949238494,
        "acousticError": 0.47884564930537504
      }
    ]
  },
  "rows": [
    {
      "n": 32,
      "energy": 0.1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000028167101633336245,
      "maxConstraint": 7.678857549819895e-13,
      "maxGeom": 0.4202667119962629,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.0780229120765865,
          "span": 0.42052798635906485,
          "ratio": 21.980260486807744,
          "logRatio": 5,
          "ratioLowerBound": 13.367435581658121,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.19059990112738723,
          "acousticError": 0.02236344669614472,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2620921112695127
            },
            {
              "q": 0.5,
              "err": 0.12597891834816688
            },
            {
              "q": 1,
              "err": 0.0985686664497104
            },
            {
              "q": 2,
              "err": 0.3434192142556933
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 10,
          "geom": 0.26379213703217136,
          "span": 0.643677466866455,
          "ratio": 24.629398733886376,
          "logRatio": 5,
          "ratioLowerBound": 10.69388505902816,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.20709493160626147,
          "acousticError": 0.05600474439247531,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2759495880346702
            },
            {
              "q": 0.5,
              "err": 0.13968099686681404
            },
            {
              "q": 1,
              "err": 0.07095882187035372
            },
            {
              "q": 2,
              "err": 0.31599576101922483
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.3102970666716875,
          "span": 0.6204349841255673,
          "ratio": 25.955994295053888,
          "logRatio": 5,
          "ratioLowerBound": 10.945348495014843,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.21575584433345604,
          "acousticError": 0.07961300403948543,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28263978731048894
            },
            {
              "q": 0.5,
              "err": 0.14948813466095784
            },
            {
              "q": 1,
              "err": 0.07344949831506144
            },
            {
              "q": 2,
              "err": 0.3084707555173499
            }
          ],
          "momentError": 0
        },
        {
          "t": 80,
          "geom": 0.3361237173829208,
          "span": 0.7171561874758858,
          "ratio": 24.706579580243115,
          "logRatio": 5,
          "ratioLowerBound": 9.936286583156326,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.20581546994848146,
          "acousticError": 0.05765975207194179,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2748870166255558
            },
            {
              "q": 0.5,
              "err": 0.13895247475209208
            },
            {
              "q": 1,
              "err": 0.0751756446607538
            },
            {
              "q": 2,
              "err": 0.3184929572473416
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.3846619753752301,
          "span": 0.72362625930615,
          "ratio": 27.10189026315961,
          "logRatio": 5,
          "ratioLowerBound": 9.872205622990192,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.21424243004161003,
          "acousticError": 0.07482441540192353,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2816879510898743
            },
            {
              "q": 0.5,
              "err": 0.14797671819631691
            },
            {
              "q": 1,
              "err": 0.07405192650564667
            },
            {
              "q": 2,
              "err": 0.3109168428408829
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 0.72362625930615,
        "ratio": 24.330847236481716,
        "logRatio": 5,
        "ratioLowerBound": 9.872205622990192,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.20488439180201046,
        "acousticError": 0.05997344519329098,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2736055422225966
          },
          {
            "q": 0.5,
            "err": 0.1382276625561362
          },
          {
            "q": 1,
            "err": 0.07796945997552718
          },
          {
            "q": 2,
            "err": 0.3197757109402402
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0.6349286953133859,
        "ratio": 25.70939986864542,
        "logRatio": 5,
        "ratioLowerBound": 10.787853872895681,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.21103619768097664,
        "acousticError": 0.08401642534539741,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2778162869730973
          },
          {
            "q": 0.5,
            "err": 0.14603599431480752
          },
          {
            "q": 1,
            "err": 0.08455243551917473
          },
          {
            "q": 2,
            "err": 0.3152848381451637
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 32,
      "energy": 0.1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000043602872648929036,
      "maxConstraint": 1.6583262540947885e-13,
      "maxGeom": 0.520899253017911,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.09843728889386838,
          "span": 0.484507759995915,
          "ratio": 22.063412893158972,
          "logRatio": 5,
          "ratioLowerBound": 12.538975021797732,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.19159419846379022,
          "acousticError": 0.02768599914807188,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2628266572701126
            },
            {
              "q": 0.5,
              "err": 0.12659986523179279
            },
            {
              "q": 1,
              "err": 0.0961677614537368
            },
            {
              "q": 2,
              "err": 0.34090104184840786
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 10,
          "geom": 0.28743343623124207,
          "span": 0.8120375505491337,
          "ratio": 24.501015433728327,
          "logRatio": 5,
          "ratioLowerBound": 9.036862129799607,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.20964200997628055,
          "acousticError": 0.05203705343887108,
          "powers": [
            {
              "q": 0.25,
              "err": 0.27854949361449916
            },
            {
              "q": 0.5,
              "err": 0.14264981660783904
            },
            {
              "q": 1,
              "err": 0.07268248430540318
            },
            {
              "q": 2,
              "err": 0.31751918624436426
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.411581998818778,
          "span": 0.9008756877901809,
          "ratio": 24.93627049915937,
          "logRatio": 5,
          "ratioLowerBound": 8.268671600135935,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.21753011240682676,
          "acousticError": 0.05858572336290035,
          "powers": [
            {
              "q": 0.25,
              "err": 0.285619888574459
            },
            {
              "q": 0.5,
              "err": 0.15006693008972305
            },
            {
              "q": 1,
              "err": 0.0637699668829124
            },
            {
              "q": 2,
              "err": 0.30910063461521575
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.42620736497073947,
          "span": 0.863488104668827,
          "ratio": 28.807478665746824,
          "logRatio": 5,
          "ratioLowerBound": 8.583669051668453,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.23034332343214936,
          "acousticError": 0.09205366517594846,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2955526476450535
            },
            {
              "q": 0.5,
              "err": 0.16295565106533602
            },
            {
              "q": 1,
              "err": 0.055145966141131535
            },
            {
              "q": 2,
              "err": 0.28940076931990366
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.43973817409779625,
          "span": 0.6355147752587339,
          "ratio": 23.7114294224456,
          "logRatio": 5,
          "ratioLowerBound": 10.781533180483889,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.20924012245621681,
          "acousticError": 0.05661375774589827,
          "powers": [
            {
              "q": 0.25,
              "err": 0.27760911197566446
            },
            {
              "q": 0.5,
              "err": 0.14175509544251202
            },
            {
              "q": 1,
              "err": 0.06980510445133653
            },
            {
              "q": 2,
              "err": 0.3145904679949364
            }
          ],
          "momentError": 4.440892098500626e-16
        }
      ],
      "shuffle": {
        "span": 0.6355147752587339,
        "ratio": 24.475900242401913,
        "logRatio": 5,
        "ratioLowerBound": 10.781533180483889,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.20464828790317008,
        "acousticError": 0.05846015893800337,
        "powers": [
          {
            "q": 0.25,
            "err": 0.27356283873323434
          },
          {
            "q": 0.5,
            "err": 0.1385398131176104
          },
          {
            "q": 1,
            "err": 0.08156963895894888
          },
          {
            "q": 2,
            "err": 0.3226104035659645
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0.6313588765145404,
        "ratio": 25.6639811859595,
        "logRatio": 5,
        "ratioLowerBound": 10.826433376398613,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.2106417515131996,
        "acousticError": 0.08334557903896458,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2774972324452174
          },
          {
            "q": 0.5,
            "err": 0.14562274539209513
          },
          {
            "q": 1,
            "err": 0.08463340943759434
          },
          {
            "q": 2,
            "err": 0.3156781355852727
          }
        ],
        "momentError": 0
      }
    },
    {
      "n": 32,
      "energy": 0.1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000028573022895939104,
      "maxConstraint": 2.5636437417375646e-13,
      "maxGeom": 0.510180995986786,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.09156737517336086,
          "span": 0.3975996370029643,
          "ratio": 22.488397681971453,
          "logRatio": 5,
          "ratioLowerBound": 13.677469515656302,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.19018046234017974,
          "acousticError": 0.02474103391773397,
          "powers": [
            {
              "q": 0.25,
              "err": 0.26164654251136504
            },
            {
              "q": 0.5,
              "err": 0.1255899062867785
            },
            {
              "q": 1,
              "err": 0.09894523839599541
            },
            {
              "q": 2,
              "err": 0.34354620470505715
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.34208054938380167,
          "span": 0.7205163790543785,
          "ratio": 24.09032368155225,
          "logRatio": 5,
          "ratioLowerBound": 9.902954788627872,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.20793351042882507,
          "acousticError": 0.05492915628438595,
          "powers": [
            {
              "q": 0.25,
              "err": 0.27676098397465904
            },
            {
              "q": 0.5,
              "err": 0.14067865463338064
            },
            {
              "q": 1,
              "err": 0.07165859196412463
            },
            {
              "q": 2,
              "err": 0.3164856155342261
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.3031487868776462,
          "span": 0.49307304827941334,
          "ratio": 22.797074997967396,
          "logRatio": 5,
          "ratioLowerBound": 12.432033731251977,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.19687576086011047,
          "acousticError": 0.04357122615340879,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2670292782858473
            },
            {
              "q": 0.5,
              "err": 0.13079310316006681
            },
            {
              "q": 1,
              "err": 0.08700993829028005
            },
            {
              "q": 2,
              "err": 0.3310168836814071
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.35747181432334424,
          "span": 0.623467757864753,
          "ratio": 25.3043912766706,
          "logRatio": 5,
          "ratioLowerBound": 10.912204014791993,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.206696848647408,
          "acousticError": 0.060040447898778444,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2753950231792695
            },
            {
              "q": 0.5,
              "err": 0.13951430558549027
            },
            {
              "q": 1,
              "err": 0.07263325278367029
            },
            {
              "q": 2,
              "err": 0.3160336952265752
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 120,
          "geom": 0.32999230832303816,
          "span": 1.007495442650899,
          "ratio": 30.57399714107383,
          "logRatio": 5,
          "ratioLowerBound": 7.432439325928058,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.2363151756612798,
          "acousticError": 0.11309890766174649,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2993280661000353
            },
            {
              "q": 0.5,
              "err": 0.17224790834460543
            },
            {
              "q": 1,
              "err": 0.08326687325019327
            },
            {
              "q": 2,
              "err": 0.294924860297363
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 1.007495442650899,
        "ratio": 28.86646003426189,
        "logRatio": 5,
        "ratioLowerBound": 7.432439325928058,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.22992643758425735,
        "acousticError": 0.09773158726809,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2947557739020193
          },
          {
            "q": 0.5,
            "err": 0.163475311059436
          },
          {
            "q": 1,
            "err": 0.06435107102986523
          },
          {
            "q": 2,
            "err": 0.291912305463624
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0.7967865416289557,
        "ratio": 27.934035922096303,
        "logRatio": 5,
        "ratioLowerBound": 9.175739714571453,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.23153511336426533,
        "acousticError": 0.11591301256863042,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2945684688027342
          },
          {
            "q": 0.5,
            "err": 0.16786757340616876
          },
          {
            "q": 1,
            "err": 0.08623636482454929
          },
          {
            "q": 2,
            "err": 0.296938455246898
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 32,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003126556313159945,
      "maxConstraint": 6.1778360205266836e-12,
      "maxGeom": 0.6403295524051498,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.3018233892872301,
          "span": 2.3141077031850488,
          "ratio": 60.57100662011995,
          "logRatio": 5,
          "ratioLowerBound": 2.012226563429671,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.36108436423524637,
          "acousticError": 0.21888230460489733,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4164481353405881
            },
            {
              "q": 0.5,
              "err": 0.29508780612374935
            },
            {
              "q": 1,
              "err": 0.11313796403968948
            },
            {
              "q": 2,
              "err": 0.16442185539232607
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 10,
          "geom": 0.39914056796322767,
          "span": 2.916812748487591,
          "ratio": 101.24121596703279,
          "logRatio": 5,
          "ratioLowerBound": 1.1013501174322184,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.45585006858964205,
          "acousticError": 0.3672264074404576,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4965527224742621
            },
            {
              "q": 0.5,
              "err": 0.40525723025114735
            },
            {
              "q": 1,
              "err": 0.2903697568599626
            },
            {
              "q": 2,
              "err": 0.25498130294487587
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 40,
          "geom": 0.4025821315335832,
          "span": 2.4117289099338617,
          "ratio": 81.1235415258576,
          "logRatio": 5,
          "ratioLowerBound": 1.8250742027106919,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4221675199502362,
          "acousticError": 0.3082815286623167,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4690920838882253
            },
            {
              "q": 0.5,
              "err": 0.361425701069255
            },
            {
              "q": 1,
              "err": 0.2027877181985265
            },
            {
              "q": 2,
              "err": 0.1273678095972049
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.4931159332562371,
          "span": 2.7471804867402327,
          "ratio": 84.165543613833,
          "logRatio": 5,
          "ratioLowerBound": 1.3049556668316449,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.38932712034479927,
          "acousticError": 0.26712509674788143,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4402714518930102
            },
            {
              "q": 0.5,
              "err": 0.3273513973083121
            },
            {
              "q": 1,
              "err": 0.16750930943184325
            },
            {
              "q": 2,
              "err": 0.1619528706886746
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4324182193975208,
          "span": 1.88653644300437,
          "ratio": 59.58142683015831,
          "logRatio": 5,
          "ratioLowerBound": 3.0858066935091064,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.3967236742623942,
          "acousticError": 0.29412694196832784,
          "powers": [
            {
              "q": 0.25,
              "err": 0.44284159658202626
            },
            {
              "q": 0.5,
              "err": 0.33797010591622034
            },
            {
              "q": 1,
              "err": 0.19647010811270965
            },
            {
              "q": 2,
              "err": 0.1714463735444803
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 1.88653644300437,
        "ratio": 56.40088119862845,
        "logRatio": 5,
        "ratioLowerBound": 3.0858066935091064,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.3776469607783395,
        "acousticError": 0.26554649187767243,
        "powers": [
          {
            "q": 0.25,
            "err": 0.42700267461866814
          },
          {
            "q": 0.5,
            "err": 0.31709691492856923
          },
          {
            "q": 1,
            "err": 0.1699361923287434
          },
          {
            "q": 2,
            "err": 0.18011224363555095
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 1.945077466337846,
        "ratio": 56.44899383735431,
        "logRatio": 5,
        "ratioLowerBound": 2.910346332840325,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.46335119247451156,
        "acousticError": 0.3893830446651534,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5001177754028105
          },
          {
            "q": 0.5,
            "err": 0.41498224718980414
          },
          {
            "q": 1,
            "err": 0.30807909744845396
          },
          {
            "q": 2,
            "err": 0.2559535940007042
          }
        ],
        "momentError": 6.661338147750939e-16
      }
    },
    {
      "n": 32,
      "energy": 1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00005204068485364921,
      "maxConstraint": 1.6152357229515246e-12,
      "maxGeom": 0.5803304354305026,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.36525069872140964,
          "span": 2.659709190409061,
          "ratio": 69.19599394127182,
          "logRatio": 5,
          "ratioLowerBound": 1.424242886421527,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.40376819927683677,
          "acousticError": 0.27816268514172393,
          "powers": [
            {
              "q": 0.25,
              "err": 0.45384689030378433
            },
            {
              "q": 0.5,
              "err": 0.3417169080042196
            },
            {
              "q": 1,
              "err": 0.1796301674968547
            },
            {
              "q": 2,
              "err": 0.15664918471322142
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 10,
          "geom": 0.4167240234095034,
          "span": 2.4789546344650555,
          "ratio": 61.203100651419355,
          "logRatio": 5,
          "ratioLowerBound": 1.706415413163886,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4177061743532343,
          "acousticError": 0.31396323380943897,
          "powers": [
            {
              "q": 0.25,
              "err": 0.46261599752543936
            },
            {
              "q": 0.5,
              "err": 0.3598222094360014
            },
            {
              "q": 1,
              "err": 0.21861122210405554
            },
            {
              "q": 2,
              "err": 0.17415998298140314
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.48724523794594565,
          "span": 2.180691313191637,
          "ratio": 65.97295932968962,
          "logRatio": 5,
          "ratioLowerBound": 2.2994230461559226,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4353557556171204,
          "acousticError": 0.3194864172013268,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4814680024055052
            },
            {
              "q": 0.5,
              "err": 0.37498053855184593
            },
            {
              "q": 1,
              "err": 0.2169019439949739
            },
            {
              "q": 2,
              "err": 0.13302032097198416
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.4589075125794156,
          "span": 3.2958371146723278,
          "ratio": 97.2985290652722,
          "logRatio": 5,
          "ratioLowerBound": 0.753906020860534,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4899905288866022,
          "acousticError": 0.4011465585090441,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5286936993090792
            },
            {
              "q": 0.5,
              "err": 0.43756325680944025
            },
            {
              "q": 1,
              "err": 0.30813281729592595
            },
            {
              "q": 2,
              "err": 0.20508234795898686
            }
          ],
          "momentError": 0
        },
        {
          "t": 120,
          "geom": 0.4178674092489729,
          "span": 1.8782770263220394,
          "ratio": 40.43836273193726,
          "logRatio": 5,
          "ratioLowerBound": 3.111399200894246,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.407308335682213,
          "acousticError": 0.2907151800162949,
          "powers": [
            {
              "q": 0.25,
              "err": 0.45465577643667976
            },
            {
              "q": 0.5,
              "err": 0.34569891843573874
            },
            {
              "q": 1,
              "err": 0.18630563270065137
            },
            {
              "q": 2,
              "err": 0.1354727292835238
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 1.8782770263220394,
        "ratio": 51.6724579984334,
        "logRatio": 5,
        "ratioLowerBound": 3.111399200894246,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.4086172908840307,
        "acousticError": 0.2963367642250973,
        "powers": [
          {
            "q": 0.25,
            "err": 0.4553989799457515
          },
          {
            "q": 0.5,
            "err": 0.34737216818363986
          },
          {
            "q": 1,
            "err": 0.1892481922079214
          },
          {
            "q": 2,
            "err": 0.1267703636617921
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 2.135334760555481,
        "ratio": 64.35212272326325,
        "logRatio": 5,
        "ratioLowerBound": 2.4061183228997223,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.5056998886542874,
        "acousticError": 0.43593649107586113,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5393289163449391
          },
          {
            "q": 0.5,
            "err": 0.459713914199198
          },
          {
            "q": 1,
            "err": 0.35517233471458315
          },
          {
            "q": 2,
            "err": 0.2798990556609491
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 32,
      "energy": 1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003364677174699793,
      "maxConstraint": 1.1153300505384323e-12,
      "maxGeom": 0.5671806983993274,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.32753623091710965,
          "span": 2.2372786790538957,
          "ratio": 67.61868434300868,
          "logRatio": 5,
          "ratioLowerBound": 2.1729178074668742,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.3716871921938315,
          "acousticError": 0.23767548562662535,
          "powers": [
            {
              "q": 0.25,
              "err": 0.42499413012199144
            },
            {
              "q": 0.5,
              "err": 0.3063751820514256
            },
            {
              "q": 1,
              "err": 0.1276042779224794
            },
            {
              "q": 2,
              "err": 0.14374919450749774
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.4288590394751706,
          "span": 1.9285719462303588,
          "ratio": 62.78749519005345,
          "logRatio": 5,
          "ratioLowerBound": 2.9587817389326894,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.3934550781180434,
          "acousticError": 0.2861821447465665,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4410158904580177
            },
            {
              "q": 0.5,
              "err": 0.3340210457493447
            },
            {
              "q": 1,
              "err": 0.18898850315018473
            },
            {
              "q": 2,
              "err": 0.17210306625339805
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 40,
          "geom": 0.5365423867568666,
          "span": 4.04534969275878,
          "ratio": 245.70577791072174,
          "logRatio": 5,
          "ratioLowerBound": 0.35629361116105895,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.6691356073374254,
          "acousticError": 0.6144767483278877,
          "powers": [
            {
              "q": 0.25,
              "err": 0.69276546383807
            },
            {
              "q": 0.5,
              "err": 0.6334954301667948
            },
            {
              "q": 1,
              "err": 0.5458801366041895
            },
            {
              "q": 2,
              "err": 0.4431330929694007
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.5348720302474465,
          "span": 2.775463144693587,
          "ratio": 101.47801589408456,
          "logRatio": 5,
          "ratioLowerBound": 1.2685650889256148,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.40850867251942724,
          "acousticError": 0.2915876973401419,
          "powers": [
            {
              "q": 0.25,
              "err": 0.457202128709074
            },
            {
              "q": 0.5,
              "err": 0.34726467000489486
            },
            {
              "q": 1,
              "err": 0.1877770322746869
            },
            {
              "q": 2,
              "err": 0.14019853220700595
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.5140331294131244,
          "span": 3.33068554280595,
          "ratio": 92.74435383446801,
          "logRatio": 5,
          "ratioLowerBound": 0.7280860860959615,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.43855940486977646,
          "acousticError": 0.3330460249714059,
          "powers": [
            {
              "q": 0.25,
              "err": 0.48324158400207773
            },
            {
              "q": 0.5,
              "err": 0.3807859453330616
            },
            {
              "q": 1,
              "err": 0.2350068475306476
            },
            {
              "q": 2,
              "err": 0.16139363279818145
            }
          ],
          "momentError": 0
        }
      ],
      "shuffle": {
        "span": 3.33068554280595,
        "ratio": 84.03996121332109,
        "logRatio": 5,
        "ratioLowerBound": 0.7280860860959615,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.43778710477307387,
        "acousticError": 0.33478004526218313,
        "powers": [
          {
            "q": 0.25,
            "err": 0.4821257204786046
          },
          {
            "q": 0.5,
            "err": 0.38096358352188947
          },
          {
            "q": 1,
            "err": 0.24016388877076286
          },
          {
            "q": 2,
            "err": 0.17718890034350496
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 2.764063629412679,
        "ratio": 101.3656581464018,
        "logRatio": 5,
        "ratioLowerBound": 1.2831088544852727,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.6339084590671065,
        "acousticError": 0.5767376279219686,
        "powers": [
          {
            "q": 0.25,
            "err": 0.6591390936641357
          },
          {
            "q": 0.5,
            "err": 0.5954719911371158
          },
          {
            "q": 1,
            "err": 0.5019878594941531
          },
          {
            "q": 2,
            "err": 0.39265926880312335
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 64,
      "energy": 0.1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000026684824678602226,
      "maxConstraint": 1.0710876630071198e-13,
      "maxGeom": 0.4655822865241198,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.08275637845293568,
          "span": 0.44734286396261297,
          "ratio": 43.05842007055819,
          "logRatio": 6,
          "ratioLowerBound": 26.043199755411802,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.22236023948951916,
          "acousticError": 0.021217259802867632,
          "powers": [
            {
              "q": 0.25,
              "err": 0.26148999509624005
            },
            {
              "q": 0.5,
              "err": 0.12384914652618687
            },
            {
              "q": 1,
              "err": 0.10141895276039994
            },
            {
              "q": 2,
              "err": 0.34639162101271515
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 10,
          "geom": 0.28681176231016214,
          "span": 0.995257135924754,
          "ratio": 47.59088888935753,
          "logRatio": 6,
          "ratioLowerBound": 15.056991221175537,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.23675910433652433,
          "acousticError": 0.04570525455839323,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2743675084009918
            },
            {
              "q": 0.5,
              "err": 0.13644570065884706
            },
            {
              "q": 1,
              "err": 0.07923709922053415
            },
            {
              "q": 2,
              "err": 0.3248566229941828
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.3448469062275869,
          "span": 0.7713035468319511,
          "ratio": 49.734065765014286,
          "logRatio": 6,
          "ratioLowerBound": 18.836491117671844,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.24813537059018456,
          "acousticError": 0.06400947141415105,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28444682580502784
            },
            {
              "q": 0.5,
              "err": 0.14757274134478932
            },
            {
              "q": 1,
              "err": 0.06477335378822388
            },
            {
              "q": 2,
              "err": 0.3093303159743794
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.45900101289510503,
          "span": 1.0171022968873085,
          "ratio": 56.77399820291141,
          "logRatio": 6,
          "ratioLowerBound": 14.731635487038268,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.25792737219738854,
          "acousticError": 0.08333052969720268,
          "powers": [
            {
              "q": 0.25,
              "err": 0.29313005102888307
            },
            {
              "q": 0.5,
              "err": 0.1580884382274772
            },
            {
              "q": 1,
              "err": 0.05761395372437151
            },
            {
              "q": 2,
              "err": 0.296556400928642
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 120,
          "geom": 0.4418876687116281,
          "span": 0.9108728897375613,
          "ratio": 54.87716934114961,
          "logRatio": 6,
          "ratioLowerBound": 16.382712491528107,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2546960316355731,
          "acousticError": 0.07851419915664333,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2901921749281094
            },
            {
              "q": 0.5,
              "err": 0.1542196054514222
            },
            {
              "q": 1,
              "err": 0.05540526362530846
            },
            {
              "q": 2,
              "err": 0.29806520584318025
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 0.9108728897375613,
        "ratio": 52.48583860602373,
        "logRatio": 6,
        "ratioLowerBound": 16.382712491528107,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2519641968563604,
        "acousticError": 0.07485200050840667,
        "powers": [
          {
            "q": 0.25,
            "err": 0.28774838556746163
          },
          {
            "q": 0.5,
            "err": 0.15163385340702346
          },
          {
            "q": 1,
            "err": 0.06053667623053016
          },
          {
            "q": 2,
            "err": 0.30273456513294544
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0.891314392724316,
        "ratio": 62.514900512599425,
        "logRatio": 6,
        "ratioLowerBound": 16.70628773272319,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2688173946731432,
        "acousticError": 0.13082416691575627,
        "powers": [
          {
            "q": 0.25,
            "err": 0.3017329964588773
          },
          {
            "q": 0.5,
            "err": 0.17704940527070842
          },
          {
            "q": 1,
            "err": 0.09809529300159053
          },
          {
            "q": 2,
            "err": 0.29714063399699275
          }
        ],
        "momentError": 0
      }
    },
    {
      "n": 64,
      "energy": 0.1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003350189708517526,
      "maxConstraint": 1.2777001678898614e-12,
      "maxGeom": 0.4656887756519102,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.09220848132467373,
          "span": 0.4997097268473322,
          "ratio": 45.02711328355006,
          "logRatio": 6,
          "ratioLowerBound": 24.714492819292914,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.22386491007099737,
          "acousticError": 0.022279086022980604,
          "powers": [
            {
              "q": 0.25,
              "err": 0.26285087730701945
            },
            {
              "q": 0.5,
              "err": 0.1252248898338157
            },
            {
              "q": 1,
              "err": 0.09974804375074182
            },
            {
              "q": 2,
              "err": 0.3447765226112148
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.27625321964522703,
          "span": 0.8050106785004179,
          "ratio": 48.67871374147429,
          "logRatio": 6,
          "ratioLowerBound": 18.212148542287636,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.23423857252072378,
          "acousticError": 0.042881830436128275,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2720498116617283
            },
            {
              "q": 0.5,
              "err": 0.13418668881878756
            },
            {
              "q": 1,
              "err": 0.08316586670066314
            },
            {
              "q": 2,
              "err": 0.32841219611868955
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 40,
          "geom": 0.3796562352773158,
          "span": 0.9799109609344454,
          "ratio": 55.37621382769426,
          "logRatio": 6,
          "ratioLowerBound": 15.289840546783024,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2508952986223933,
          "acousticError": 0.07263158396919055,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28688471488789036
            },
            {
              "q": 0.5,
              "err": 0.1508370996813432
            },
            {
              "q": 1,
              "err": 0.06449525420840205
            },
            {
              "q": 2,
              "err": 0.30595029359277126
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.40472790768880246,
          "span": 0.7683273495619783,
          "ratio": 53.84290830236157,
          "logRatio": 6,
          "ratioLowerBound": 18.89263573840268,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2433005251673315,
          "acousticError": 0.06451798544904241,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2799615995321571
            },
            {
              "q": 0.5,
              "err": 0.14359694495805017
            },
            {
              "q": 1,
              "err": 0.07465239539579324
            },
            {
              "q": 2,
              "err": 0.31607679045939807
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.44438606840298844,
          "span": 0.7344372846148197,
          "ratio": 50.14652333930574,
          "logRatio": 6,
          "ratioLowerBound": 19.543881439728896,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2381432700578595,
          "acousticError": 0.051838224942502176,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2753783194988147
            },
            {
              "q": 0.5,
              "err": 0.13743575110459952
            },
            {
              "q": 1,
              "err": 0.07437497501855216
            },
            {
              "q": 2,
              "err": 0.3201334413345712
            }
          ],
          "momentError": 4.440892098500626e-16
        }
      ],
      "shuffle": {
        "span": 0.7344372846148197,
        "ratio": 49.30464241646677,
        "logRatio": 6,
        "ratioLowerBound": 19.543881439728896,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.24152014827761994,
        "acousticError": 0.052753811826900525,
        "powers": [
          {
            "q": 0.25,
            "err": 0.278632569427666
          },
          {
            "q": 0.5,
            "err": 0.14099160144085873
          },
          {
            "q": 1,
            "err": 0.07292163940682873
          },
          {
            "q": 2,
            "err": 0.31847998101465463
          }
        ],
        "momentError": 4.440892098500626e-16
      },
      "power": {
        "span": 0.7385498252843576,
        "ratio": 57.19605824952475,
        "logRatio": 6,
        "ratioLowerBound": 19.463671478879593,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2501938231204426,
        "acousticError": 0.10071898055489606,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2852946970836414
          },
          {
            "q": 0.5,
            "err": 0.15520377638439528
          },
          {
            "q": 1,
            "err": 0.09087912264234332
          },
          {
            "q": 2,
            "err": 0.31217464716141174
          }
        ],
        "momentError": 4.440892098500626e-16
      }
    },
    {
      "n": 64,
      "energy": 0.1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000025808724901210667,
      "maxConstraint": 6.188244361382544e-13,
      "maxGeom": 0.4953193073085087,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.07865062632722082,
          "span": 0.42081185367383084,
          "ratio": 43.181104939112686,
          "logRatio": 6,
          "ratioLowerBound": 26.743399588814672,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2224786266740929,
          "acousticError": 0.021133448658491833,
          "powers": [
            {
              "q": 0.25,
              "err": 0.26160546837776916
            },
            {
              "q": 0.5,
              "err": 0.12406616198942652
            },
            {
              "q": 1,
              "err": 0.10178068902783255
            },
            {
              "q": 2,
              "err": 0.3466585908704908
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 10,
          "geom": 0.3370551862714688,
          "span": 0.8258148654638033,
          "ratio": 51.04586352089458,
          "logRatio": 6,
          "ratioLowerBound": 17.83717364735982,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.24505100190267165,
          "acousticError": 0.06354770902072718,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28165826213247314
            },
            {
              "q": 0.5,
              "err": 0.14456583300189865
            },
            {
              "q": 1,
              "err": 0.06783414292092835
            },
            {
              "q": 2,
              "err": 0.31191497557974845
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.32932324594716333,
          "span": 0.6541511595514651,
          "ratio": 53.541356606927934,
          "logRatio": 6,
          "ratioLowerBound": 21.177692617672648,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.24572630150408364,
          "acousticError": 0.07350162562973515,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2819968838975914
            },
            {
              "q": 0.5,
              "err": 0.1466198692274848
            },
            {
              "q": 1,
              "err": 0.07472573049416723
            },
            {
              "q": 2,
              "err": 0.31279947395406565
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.35342114973613586,
          "span": 0.8036877492179493,
          "ratio": 49.67463297159133,
          "logRatio": 6,
          "ratioLowerBound": 18.23625787084303,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.24600992861163024,
          "acousticError": 0.0652528516743496,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28246500970125016
            },
            {
              "q": 0.5,
              "err": 0.1457947975860381
            },
            {
              "q": 1,
              "err": 0.06884400990197002
            },
            {
              "q": 2,
              "err": 0.3117903077973021
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4936327397332627,
          "span": 0.8265259210060547,
          "ratio": 54.624975122556016,
          "logRatio": 6,
          "ratioLowerBound": 17.824494934348536,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.25509677986130874,
          "acousticError": 0.08209070363904374,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2904642000485678
            },
            {
              "q": 0.5,
              "err": 0.15501824160842248
            },
            {
              "q": 1,
              "err": 0.05772446550657557
            },
            {
              "q": 2,
              "err": 0.2978048805000398
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 0.8265259210060547,
        "ratio": 53.07110347085959,
        "logRatio": 6,
        "ratioLowerBound": 17.824494934348536,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2501104664418638,
        "acousticError": 0.07187013174463726,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2860197211910056
          },
          {
            "q": 0.5,
            "err": 0.14947060342032328
          },
          {
            "q": 1,
            "err": 0.06011168638591176
          },
          {
            "q": 2,
            "err": 0.3038887170138408
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0.883257379129866,
        "ratio": 62.216970147763014,
        "logRatio": 6,
        "ratioLowerBound": 16.841434227580983,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.26774287899052296,
        "acousticError": 0.1291820329263044,
        "powers": [
          {
            "q": 0.25,
            "err": 0.3007784595442054
          },
          {
            "q": 0.5,
            "err": 0.1757886125618099
          },
          {
            "q": 1,
            "err": 0.09748703128395847
          },
          {
            "q": 2,
            "err": 0.2979252136505323
          }
        ],
        "momentError": 4.440892098500626e-16
      }
    },
    {
      "n": 64,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000028347509727355558,
      "maxConstraint": 5.160760707667578e-12,
      "maxGeom": 0.5616635150466236,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.3064859207938356,
          "span": 2.3894622103201963,
          "ratio": 106.78666819604682,
          "logRatio": 6,
          "ratioLowerBound": 3.7345873923964827,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.3849855547900418,
          "acousticError": 0.21762626448558875,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4127577563342919
            },
            {
              "q": 0.5,
              "err": 0.2902447777952935
            },
            {
              "q": 1,
              "err": 0.10811857706222784
            },
            {
              "q": 2,
              "err": 0.1655686776857656
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 10,
          "geom": 0.3760276911218003,
          "span": 3.211841325243453,
          "ratio": 193.73994490023438,
          "logRatio": 6,
          "ratioLowerBound": 1.6409219146671967,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.47032825346746643,
          "acousticError": 0.35529201854726555,
          "powers": [
            {
              "q": 0.25,
              "err": 0.49112005150459953
            },
            {
              "q": 0.5,
              "err": 0.394630413314277
            },
            {
              "q": 1,
              "err": 0.2683548715913082
            },
            {
              "q": 2,
              "err": 0.22023585947371513
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 40,
          "geom": 0.46534216188119454,
          "span": 2.9900850662049328,
          "ratio": 202.16149547682684,
          "logRatio": 6,
          "ratioLowerBound": 2.0483088183533216,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4794718965955862,
          "acousticError": 0.35170101779769986,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5003647988062632
            },
            {
              "q": 0.5,
              "err": 0.39816277097947483
            },
            {
              "q": 1,
              "err": 0.2485630011075186
            },
            {
              "q": 2,
              "err": 0.144521903448236
            }
          ],
          "momentError": 5.551115123125783e-16
        },
        {
          "t": 80,
          "geom": 0.42611392063675274,
          "span": 2.3647308559552043,
          "ratio": 119.7196889454238,
          "logRatio": 6,
          "ratioLowerBound": 3.8281003817357995,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.44073661535938075,
          "acousticError": 0.2995721386935639,
          "powers": [
            {
              "q": 0.25,
              "err": 0.46379981884932586
            },
            {
              "q": 0.5,
              "err": 0.3534353585547039
            },
            {
              "q": 1,
              "err": 0.18912091343593712
            },
            {
              "q": 2,
              "err": 0.11491526503892696
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.49153684196696734,
          "span": 2.789967536650485,
          "ratio": 234.3700102515647,
          "logRatio": 6,
          "ratioLowerBound": 2.5021040941995687,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.5198538306914229,
          "acousticError": 0.41716129446105055,
          "powers": [
            {
              "q": 0.25,
              "err": 0.53764150324767
            },
            {
              "q": 0.5,
              "err": 0.45013223005174685
            },
            {
              "q": 1,
              "err": 0.3311177621240601
            },
            {
              "q": 2,
              "err": 0.2481508914709097
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 2.789967536650485,
        "ratio": 232.74325738691502,
        "logRatio": 6,
        "ratioLowerBound": 2.5021040941995687,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.510064019847572,
        "acousticError": 0.3986713798455157,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5288582924333374
          },
          {
            "q": 0.5,
            "err": 0.4372937936164759
          },
          {
            "q": 1,
            "err": 0.3116378539193157
          },
          {
            "q": 2,
            "err": 0.23224184909431825
          }
        ],
        "momentError": 6.661338147750939e-16
      },
      "power": {
        "span": 2.873869901183071,
        "ratio": 246.3771605136862,
        "logRatio": 6,
        "ratioLowerBound": 2.3007373328098044,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.6596166568720346,
        "acousticError": 0.5964718063500389,
        "powers": [
          {
            "q": 0.25,
            "err": 0.6703302507596338
          },
          {
            "q": 0.5,
            "err": 0.6112151603744467
          },
          {
            "q": 1,
            "err": 0.527781808962304
          },
          {
            "q": 2,
            "err": 0.4357332803024854
          }
        ],
        "momentError": 6.661338147750939e-16
      }
    },
    {
      "n": 64,
      "energy": 1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003405779396259412,
      "maxConstraint": 1.8918200339612667e-12,
      "maxGeom": 0.5158563532376723,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.31372160317119824,
          "span": 2.607473812554416,
          "ratio": 155.63053001748204,
          "logRatio": 6,
          "ratioLowerBound": 3.0030418941556363,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.3957476608538686,
          "acousticError": 0.2366284803603262,
          "powers": [
            {
              "q": 0.25,
              "err": 0.422417284231544
            },
            {
              "q": 0.5,
              "err": 0.3028800692340681
            },
            {
              "q": 1,
              "err": 0.12662561070303446
            },
            {
              "q": 2,
              "err": 0.15279132794204248
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 10,
          "geom": 0.41273085960470546,
          "span": 2.6215378221199366,
          "ratio": 156.86126759229984,
          "logRatio": 6,
          "ratioLowerBound": 2.9611026921822967,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.5247679810493625,
          "acousticError": 0.4206835860039233,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5423621373447468
            },
            {
              "q": 0.5,
              "err": 0.4541282252811161
            },
            {
              "q": 1,
              "err": 0.3308740522420301
            },
            {
              "q": 2,
              "err": 0.23384948484737306
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 40,
          "geom": 0.44213000572216793,
          "span": 3.303665097172526,
          "ratio": 237.1222416070534,
          "logRatio": 6,
          "ratioLowerBound": 1.4969571109896358,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4903358088715858,
          "acousticError": 0.36946901475878324,
          "powers": [
            {
              "q": 0.25,
              "err": 0.510506343808729
            },
            {
              "q": 0.5,
              "err": 0.41273474145547656
            },
            {
              "q": 1,
              "err": 0.27490797050876964
            },
            {
              "q": 2,
              "err": 0.1892772768243029
            }
          ],
          "momentError": 0
        },
        {
          "t": 80,
          "geom": 0.4332575662854379,
          "span": 2.843935304887895,
          "ratio": 185.5095995563023,
          "logRatio": 6,
          "ratioLowerBound": 2.37065016165606,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4531931455683032,
          "acousticError": 0.3174598226252334,
          "powers": [
            {
              "q": 0.25,
              "err": 0.475530433213111
            },
            {
              "q": 0.5,
              "err": 0.3682462640461761
            },
            {
              "q": 1,
              "err": 0.21068363846432597
            },
            {
              "q": 2,
              "err": 0.12756973294506355
            }
          ],
          "momentError": 0
        },
        {
          "t": 120,
          "geom": 0.5158563532376723,
          "span": 3.022782255174275,
          "ratio": 216.30229202851362,
          "logRatio": 6,
          "ratioLowerBound": 1.9824179708527747,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.526810462679738,
          "acousticError": 0.41284382156535315,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5449469347588362
            },
            {
              "q": 0.5,
              "err": 0.4514323641029
            },
            {
              "q": 1,
              "err": 0.31152861874165705
            },
            {
              "q": 2,
              "err": 0.17114357941880629
            }
          ],
          "momentError": 0
        }
      ],
      "shuffle": {
        "span": 3.022782255174275,
        "ratio": 173.8594261446663,
        "logRatio": 6,
        "ratioLowerBound": 1.9824179708527747,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.5044426895800956,
        "acousticError": 0.3816537867643604,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5241107881461449
          },
          {
            "q": 0.5,
            "err": 0.42570385280464595
          },
          {
            "q": 1,
            "err": 0.2798147007939292
          },
          {
            "q": 2,
            "err": 0.1554106596141616
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 3.0781013575317075,
        "ratio": 288.2894469057439,
        "logRatio": 6,
        "ratioLowerBound": 1.8757305209075816,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.6956874554308602,
        "acousticError": 0.6373769981312303,
        "powers": [
          {
            "q": 0.25,
            "err": 0.7052161658516736
          },
          {
            "q": 0.5,
            "err": 0.6507936525957208
          },
          {
            "q": 1,
            "err": 0.5716121110295233
          },
          {
            "q": 2,
            "err": 0.477062479584091
          }
        ],
        "momentError": 4.440892098500626e-16
      }
    },
    {
      "n": 64,
      "energy": 1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003183391964323157,
      "maxConstraint": 1.7034776367275128e-12,
      "maxGeom": 0.5797041182992211,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.2949851342328463,
          "span": 2.340694163839488,
          "ratio": 102.76258984306834,
          "logRatio": 6,
          "ratioLowerBound": 3.92123003251191,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.3792767341246873,
          "acousticError": 0.2142982400945256,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4070533841063626
            },
            {
              "q": 0.5,
              "err": 0.2843999295672141
            },
            {
              "q": 1,
              "err": 0.10163782230428088
            },
            {
              "q": 2,
              "err": 0.1645149535524948
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 10,
          "geom": 0.4505704591495363,
          "span": 3.132606865656233,
          "ratio": 190.96738876890717,
          "logRatio": 6,
          "ratioLowerBound": 1.7762291933792274,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4660809262167361,
          "acousticError": 0.3432542296026808,
          "powers": [
            {
              "q": 0.25,
              "err": 0.48728586385092393
            },
            {
              "q": 0.5,
              "err": 0.38642556939071415
            },
            {
              "q": 1,
              "err": 0.2462566379315631
            },
            {
              "q": 2,
              "err": 0.17619287983826318
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 40,
          "geom": 0.48422734127389855,
          "span": 3.0854289907986896,
          "ratio": 165.7159727654356,
          "logRatio": 6,
          "ratioLowerBound": 1.8620360906997793,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.43638518424247275,
          "acousticError": 0.3112925794735077,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4589732552052966
            },
            {
              "q": 0.5,
              "err": 0.35440852436779585
            },
            {
              "q": 1,
              "err": 0.21286114700595754
            },
            {
              "q": 2,
              "err": 0.17272865612749128
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 80,
          "geom": 0.46907895138867933,
          "span": 2.750829204664816,
          "ratio": 187.32110775635476,
          "logRatio": 6,
          "ratioLowerBound": 2.601973895490349,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.47966837709494525,
          "acousticError": 0.357413686560684,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5002146440777299
            },
            {
              "q": 0.5,
              "err": 0.401125219981907
            },
            {
              "q": 1,
              "err": 0.26226681803826885
            },
            {
              "q": 2,
              "err": 0.1841195643440871
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 120,
          "geom": 0.39284909007764174,
          "span": 3.3037561585924324,
          "ratio": 254.7369180964714,
          "logRatio": 6,
          "ratioLowerBound": 1.4968208021559022,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.6104821746901957,
          "acousticError": 0.5379230941971408,
          "powers": [
            {
              "q": 0.25,
              "err": 0.6234965533715291
            },
            {
              "q": 0.5,
              "err": 0.5580401246023706
            },
            {
              "q": 1,
              "err": 0.47264710005883515
            },
            {
              "q": 2,
              "err": 0.4036489509423061
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 3.3037561585924324,
        "ratio": 283.15224751132075,
        "logRatio": 6,
        "ratioLowerBound": 1.4968208021559022,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.6079866419435879,
        "acousticError": 0.535304196705873,
        "powers": [
          {
            "q": 0.25,
            "err": 0.6211594040291383
          },
          {
            "q": 0.5,
            "err": 0.5559191653370916
          },
          {
            "q": 1,
            "err": 0.4722934180703118
          },
          {
            "q": 2,
            "err": 0.4094429012022771
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 2.6085062785807764,
        "ratio": 201.57905836282936,
        "logRatio": 6,
        "ratioLowerBound": 2.999942955473922,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.6086151765867938,
        "acousticError": 0.5387879044871293,
        "powers": [
          {
            "q": 0.25,
            "err": 0.621103538153993
          },
          {
            "q": 0.5,
            "err": 0.55540763177074
          },
          {
            "q": 1,
            "err": 0.4667738272158691
          },
          {
            "q": 2,
            "err": 0.382360900154287
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 128,
      "energy": 0.1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00002903123626718518,
      "maxConstraint": 3.2795988147427124e-13,
      "maxGeom": 0.4500047032547714,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.10720850058361382,
          "span": 0.49476119998882956,
          "ratio": 89.22966466735339,
          "logRatio": 7,
          "ratioLowerBound": 49.68167523030034,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2525953074179631,
          "acousticError": 0.023116477751850367,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2638571880698063
            },
            {
              "q": 0.5,
              "err": 0.12569495875862846
            },
            {
              "q": 1,
              "err": 0.0996012372462607
            },
            {
              "q": 2,
              "err": 0.3446553468653182
            }
          ],
          "momentError": 6.661338147750939e-16
        },
        {
          "t": 10,
          "geom": 0.3187590374706432,
          "span": 1.1392381276824204,
          "ratio": 104.31154799202498,
          "logRatio": 7,
          "ratioLowerBound": 26.079752051351036,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2654431888707538,
          "acousticError": 0.05067850109379185,
          "powers": [
            {
              "q": 0.25,
              "err": 0.27566766189369846
            },
            {
              "q": 0.5,
              "err": 0.1374722111395914
            },
            {
              "q": 1,
              "err": 0.07848457879556299
            },
            {
              "q": 2,
              "err": 0.3233804669669611
            }
          ],
          "momentError": 0
        },
        {
          "t": 40,
          "geom": 0.4191867935339987,
          "span": 0.8062889367523796,
          "ratio": 109.258938802375,
          "logRatio": 7,
          "ratioLowerBound": 36.38324697330032,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.27579416115214556,
          "acousticError": 0.07602227206186586,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28522494258769276
            },
            {
              "q": 0.5,
              "err": 0.14910168104963054
            },
            {
              "q": 1,
              "err": 0.06903251596695606
            },
            {
              "q": 2,
              "err": 0.3081777389641618
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.4127739931016682,
          "span": 0.9708641896785093,
          "ratio": 107.52874567556253,
          "logRatio": 7,
          "ratioLowerBound": 30.86223190209588,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.27366622784545996,
          "acousticError": 0.06354855524306506,
          "powers": [
            {
              "q": 0.25,
              "err": 0.28335134434950654
            },
            {
              "q": 0.5,
              "err": 0.14603152141819878
            },
            {
              "q": 1,
              "err": 0.06934529048678231
            },
            {
              "q": 2,
              "err": 0.31286646139021096
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4465850208768544,
          "span": 1.0620604063971624,
          "ratio": 122.49503909405621,
          "logRatio": 7,
          "ratioLowerBound": 28.172235918439725,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.27943927145433495,
          "acousticError": 0.08211381434276069,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2886210065101999
            },
            {
              "q": 0.5,
              "err": 0.1532110676171662
            },
            {
              "q": 1,
              "err": 0.0665716333619045
            },
            {
              "q": 2,
              "err": 0.303602153323671
            }
          ],
          "momentError": 3.3306690738754696e-16
        }
      ],
      "shuffle": {
        "span": 1.0620604063971624,
        "ratio": 122.25000846841495,
        "logRatio": 7,
        "ratioLowerBound": 28.172235918439725,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.2770994452647234,
        "acousticError": 0.07693374791827054,
        "powers": [
          {
            "q": 0.25,
            "err": 0.28651785097985705
          },
          {
            "q": 0.5,
            "err": 0.15105458026851593
          },
          {
            "q": 1,
            "err": 0.07233260009997991
          },
          {
            "q": 2,
            "err": 0.3095338840165606
          }
        ],
        "momentError": 3.3306690738754696e-16
      },
      "power": {
        "span": 0.9693421837663657,
        "ratio": 138.02956755473286,
        "logRatio": 7,
        "ratioLowerBound": 30.909240165865942,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.2960559606185785,
        "acousticError": 0.1374800725090367,
        "powers": [
          {
            "q": 0.25,
            "err": 0.30422044551961736
          },
          {
            "q": 0.5,
            "err": 0.18100117973225405
          },
          {
            "q": 1,
            "err": 0.10638233991969127
          },
          {
            "q": 2,
            "err": 0.30022533081976965
          }
        ],
        "momentError": 4.440892098500626e-16
      }
    },
    {
      "n": 128,
      "energy": 0.1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003018460174653015,
      "maxConstraint": 5.964673199798654e-13,
      "maxGeom": 0.48930818177095053,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.11185461354509284,
          "span": 0.5343001748612707,
          "ratio": 89.4216582524552,
          "logRatio": 7,
          "ratioLowerBound": 47.75564035654356,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.25302511384916276,
          "acousticError": 0.0231478555442692,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2642437197842154
            },
            {
              "q": 0.5,
              "err": 0.1260819159172002
            },
            {
              "q": 1,
              "err": 0.09898200344199869
            },
            {
              "q": 2,
              "err": 0.3440913273203809
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.3075952399779883,
          "span": 1.0310899992637743,
          "ratio": 110.76975497767883,
          "logRatio": 7,
          "ratioLowerBound": 29.058393028069066,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.26782535379282413,
          "acousticError": 0.06032739850691113,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2778125620079541
            },
            {
              "q": 0.5,
              "err": 0.14048913504444074
            },
            {
              "q": 1,
              "err": 0.07714650603161606
            },
            {
              "q": 2,
              "err": 0.31962381316379007
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.4316324499163905,
          "span": 0.9685433695393227,
          "ratio": 107.46419774289058,
          "logRatio": 7,
          "ratioLowerBound": 30.933940770941437,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.27248447680821364,
          "acousticError": 0.06165073494332592,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2822272574178148
            },
            {
              "q": 0.5,
              "err": 0.1445525751774481
            },
            {
              "q": 1,
              "err": 0.06898511460339586
            },
            {
              "q": 2,
              "err": 0.31345834694714453
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.45716725577047984,
          "span": 0.95173449601262,
          "ratio": 112.38640861594581,
          "logRatio": 7,
          "ratioLowerBound": 31.458300067689372,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2711554788857265,
          "acousticError": 0.069965859150565,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2808608909847939
            },
            {
              "q": 0.5,
              "err": 0.1441297016412022
            },
            {
              "q": 1,
              "err": 0.07305820669962422
            },
            {
              "q": 2,
              "err": 0.3136304471820019
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4611907452056761,
          "span": 1.0006952841492645,
          "ratio": 117.10955581564926,
          "logRatio": 7,
          "ratioLowerBound": 29.95517427201857,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2834391600938798,
          "acousticError": 0.09335436454344585,
          "powers": [
            {
              "q": 0.25,
              "err": 0.292346136675966
            },
            {
              "q": 0.5,
              "err": 0.15852840663017162
            },
            {
              "q": 1,
              "err": 0.0683550333805386
            },
            {
              "q": 2,
              "err": 0.29902995188327464
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 1.0006952841492645,
        "ratio": 113.64462913272253,
        "logRatio": 7,
        "ratioLowerBound": 29.95517427201857,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.2812020471201798,
        "acousticError": 0.08513979754347298,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2903130171282108
          },
          {
            "q": 0.5,
            "err": 0.1555399660326044
          },
          {
            "q": 1,
            "err": 0.06844034380938374
          },
          {
            "q": 2,
            "err": 0.303135778492643
          }
        ],
        "momentError": 4.440892098500626e-16
      },
      "power": {
        "span": 0.9707624063474262,
        "ratio": 138.15544645398728,
        "logRatio": 7,
        "ratioLowerBound": 30.86537332273295,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.29622871752041974,
        "acousticError": 0.1377597811620294,
        "powers": [
          {
            "q": 0.25,
            "err": 0.3043839080764092
          },
          {
            "q": 0.5,
            "err": 0.18121918822109517
          },
          {
            "q": 1,
            "err": 0.10650687340096136
          },
          {
            "q": 2,
            "err": 0.3001101883541163
          }
        ],
        "momentError": 6.661338147750939e-16
      }
    },
    {
      "n": 128,
      "energy": 0.1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000029923308703772022,
      "maxConstraint": 2.5074109455403004e-12,
      "maxGeom": 0.4518958782846806,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.10220245127304631,
          "span": 0.46506099391010136,
          "ratio": 89.91036862906066,
          "logRatio": 7,
          "ratioLowerBound": 51.17936193372869,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.25263054722139544,
          "acousticError": 0.02344188111246188,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2638783313968767
            },
            {
              "q": 0.5,
              "err": 0.12567608154972934
            },
            {
              "q": 1,
              "err": 0.09927272279429367
            },
            {
              "q": 2,
              "err": 0.344365493279727
            }
          ],
          "momentError": 6.661338147750939e-16
        },
        {
          "t": 10,
          "geom": 0.3660689687430964,
          "span": 0.8160031052486887,
          "ratio": 103.60403288573283,
          "logRatio": 7,
          "ratioLowerBound": 36.031525090426534,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.26847782251624597,
          "acousticError": 0.06165783864703041,
          "powers": [
            {
              "q": 0.25,
              "err": 0.27839921954026003
            },
            {
              "q": 0.5,
              "err": 0.14054017775427907
            },
            {
              "q": 1,
              "err": 0.07253746014984368
            },
            {
              "q": 2,
              "err": 0.31637002567321526
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 40,
          "geom": 0.3992531319799359,
          "span": 1.0181076402211986,
          "ratio": 112.84695570475111,
          "logRatio": 7,
          "ratioLowerBound": 29.43809892570011,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.27609741945190264,
          "acousticError": 0.07378796726254225,
          "powers": [
            {
              "q": 0.25,
              "err": 0.285524934079998
            },
            {
              "q": 0.5,
              "err": 0.1490258055964015
            },
            {
              "q": 1,
              "err": 0.06699150695193327
            },
            {
              "q": 2,
              "err": 0.3077099258815414
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.40136582691940564,
          "span": 0.7798257838243712,
          "ratio": 109.09807997709346,
          "logRatio": 7,
          "ratioLowerBound": 37.358915091708724,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2745708717780197,
          "acousticError": 0.07653418139336013,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2840125355598156
            },
            {
              "q": 0.5,
              "err": 0.14763924903997902
            },
            {
              "q": 1,
              "err": 0.06790142014280999
            },
            {
              "q": 2,
              "err": 0.30758973189508104
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.39507642954127353,
          "span": 0.7724925738743245,
          "ratio": 104.36099770242161,
          "logRatio": 7,
          "ratioLowerBound": 37.63388282542236,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.2717952215127394,
          "acousticError": 0.06551702209370941,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2814881657103137
            },
            {
              "q": 0.5,
              "err": 0.1442952800005785
            },
            {
              "q": 1,
              "err": 0.07083534699782423
            },
            {
              "q": 2,
              "err": 0.3134841009121255
            }
          ],
          "momentError": 8.881784197001252e-16
        }
      ],
      "shuffle": {
        "span": 0.7724925738743245,
        "ratio": 104.13310186918501,
        "logRatio": 7,
        "ratioLowerBound": 37.63388282542236,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.2696817275287463,
        "acousticError": 0.05950584195256933,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2795289404283799
          },
          {
            "q": 0.5,
            "err": 0.14168579138208842
          },
          {
            "q": 1,
            "err": 0.07162410131118745
          },
          {
            "q": 2,
            "err": 0.3161211693372078
          }
        ],
        "momentError": 1.1102230246251565e-16
      },
      "power": {
        "span": 0.8851322555753124,
        "ratio": 130.82170379825456,
        "logRatio": 7,
        "ratioLowerBound": 33.624840751196544,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.2863009922694891,
        "acousticError": 0.12120142423128638,
        "powers": [
          {
            "q": 0.25,
            "err": 0.29501310419337684
          },
          {
            "q": 0.5,
            "err": 0.16865415107774254
          },
          {
            "q": 1,
            "err": 0.10018656188522326
          },
          {
            "q": 2,
            "err": 0.3071912479967433
          }
        ],
        "momentError": 6.661338147750939e-16
      }
    },
    {
      "n": 128,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003155266696031056,
      "maxConstraint": 5.970224314921779e-13,
      "maxGeom": 0.5477762898684635,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.36978266488959505,
          "span": 2.548037407272638,
          "ratio": 315.47944409205,
          "logRatio": 7,
          "ratioLowerBound": 6.374846103907471,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.42710080862702704,
          "acousticError": 0.2384353295399549,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4313578535390414
            },
            {
              "q": 0.5,
              "err": 0.3100790361199927
            },
            {
              "q": 1,
              "err": 0.12654195357785325
            },
            {
              "q": 2,
              "err": 0.1448214980288574
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 10,
          "geom": 0.43456667734326926,
          "span": 3.5902189602214953,
          "ratio": 660.6229526939926,
          "logRatio": 7,
          "ratioLowerBound": 2.2483090430312758,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5711151299690274,
          "acousticError": 0.46954196185596736,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5724075014780471
            },
            {
              "q": 0.5,
              "err": 0.49521374784046557
            },
            {
              "q": 1,
              "err": 0.39481162015652166
            },
            {
              "q": 2,
              "err": 0.3248445985615713
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.49768609115738655,
          "span": 4.036520480948365,
          "ratio": 516.8970270355455,
          "logRatio": 7,
          "ratioLowerBound": 1.4388970412312556,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.4887018961250693,
          "acousticError": 0.3520653718133726,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4913322895003862
            },
            {
              "q": 0.5,
              "err": 0.39348827403442177
            },
            {
              "q": 1,
              "err": 0.265080749619751
            },
            {
              "q": 2,
              "err": 0.2194972648509365
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.48414964455032206,
          "span": 3.692594203704781,
          "ratio": 441.3986634080446,
          "logRatio": 7,
          "ratioLowerBound": 2.0295277971571677,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.4966090632652812,
          "acousticError": 0.35737651505423096,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4988580890402728
            },
            {
              "q": 0.5,
              "err": 0.399546576431585
            },
            {
              "q": 1,
              "err": 0.2618317198420129
            },
            {
              "q": 2,
              "err": 0.18726448454676697
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4934354697675712,
          "span": 3.547482707202835,
          "ratio": 525.7015447192939,
          "logRatio": 7,
          "ratioLowerBound": 2.3464760517597174,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5509726770528847,
          "acousticError": 0.435670326078606,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5523999211178133
            },
            {
              "q": 0.5,
              "err": 0.4670794730930234
            },
            {
              "q": 1,
              "err": 0.35122136992998537
            },
            {
              "q": 2,
              "err": 0.26650294949650455
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 3.547482707202835,
        "ratio": 646.596765593448,
        "logRatio": 7,
        "ratioLowerBound": 2.3464760517597174,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.5831689945063011,
        "acousticError": 0.47729237635333077,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5841803214321043
          },
          {
            "q": 0.5,
            "err": 0.5052760555977476
          },
          {
            "q": 1,
            "err": 0.3971651292445598
          },
          {
            "q": 2,
            "err": 0.3074541504815315
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 3.3434809133852426,
        "ratio": 784.3465209545974,
        "logRatio": 7,
        "ratioLowerBound": 2.8774844110796898,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.7354509779304266,
        "acousticError": 0.6770869809601406,
        "powers": [
          {
            "q": 0.25,
            "err": 0.7351808352596118
          },
          {
            "q": 0.5,
            "err": 0.6874975714982008
          },
          {
            "q": 1,
            "err": 0.619127640741266
          },
          {
            "q": 2,
            "err": 0.5381672207978355
          }
        ],
        "momentError": 4.440892098500626e-16
      }
    },
    {
      "n": 128,
      "energy": 1,
      "seed": 951206,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003491118755816203,
      "maxConstraint": 3.802957948551011e-12,
      "maxGeom": 0.5347897918170513,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.3989106004230146,
          "span": 2.6154425939204744,
          "ratio": 284.219888399498,
          "logRatio": 7,
          "ratioLowerBound": 5.9593103633905535,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.42828151297384026,
          "acousticError": 0.23629747183420985,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4325208508254716
            },
            {
              "q": 0.5,
              "err": 0.3105968113822583
            },
            {
              "q": 1,
              "err": 0.12396363307212048
            },
            {
              "q": 2,
              "err": 0.14298185239830669
            }
          ],
          "momentError": 5.551115123125783e-16
        },
        {
          "t": 10,
          "geom": 0.4538821433794562,
          "span": 3.297207569183861,
          "ratio": 553.5070536689577,
          "logRatio": 7,
          "ratioLowerBound": 3.0137639770969846,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.569290069999266,
          "acousticError": 0.46520213932795607,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5705855479080515
            },
            {
              "q": 0.5,
              "err": 0.49222157521715865
            },
            {
              "q": 1,
              "err": 0.3895472193914184
            },
            {
              "q": 2,
              "err": 0.3179435031002687
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.516102640741606,
          "span": 2.937045923713576,
          "ratio": 274.9246918619055,
          "logRatio": 7,
          "ratioLowerBound": 4.320414875968339,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.4545695994878204,
          "acousticError": 0.2891872449427627,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4575362499652076
            },
            {
              "q": 0.5,
              "err": 0.34469294580580884
            },
            {
              "q": 1,
              "err": 0.1759960549292218
            },
            {
              "q": 2,
              "err": 0.11224644572680152
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.5168585063027623,
          "span": 3.4297203052426055,
          "ratio": 400.9800917808222,
          "logRatio": 7,
          "ratioLowerBound": 2.6397310902585014,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5169824161768227,
          "acousticError": 0.3783782064327782,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5185299601510378
            },
            {
              "q": 0.5,
              "err": 0.41968806477540826
            },
            {
              "q": 1,
              "err": 0.2732006779504892
            },
            {
              "q": 2,
              "err": 0.14385333601833467
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 120,
          "geom": 0.5066575571852738,
          "span": 3.5552877559813107,
          "ratio": 488.99862298505775,
          "logRatio": 7,
          "ratioLowerBound": 2.3282329783691127,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5349987334130875,
          "acousticError": 0.41193448078682016,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5364964781659415
            },
            {
              "q": 0.5,
              "err": 0.4461747961869894
            },
            {
              "q": 1,
              "err": 0.3203225899169029
            },
            {
              "q": 2,
              "err": 0.22482945092153886
            }
          ],
          "momentError": 5.551115123125783e-16
        }
      ],
      "shuffle": {
        "span": 3.5552877559813107,
        "ratio": 495.0363929287603,
        "logRatio": 7,
        "ratioLowerBound": 2.3282329783691127,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.5566512007453814,
        "acousticError": 0.44132173415202514,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5578600962005936
          },
          {
            "q": 0.5,
            "err": 0.47274485662369997
          },
          {
            "q": 1,
            "err": 0.3549263479834833
          },
          {
            "q": 2,
            "err": 0.2609970731180369
          }
        ],
        "momentError": 6.661338147750939e-16
      },
      "power": {
        "span": 3.258270873568271,
        "ratio": 733.0002708890032,
        "logRatio": 7,
        "ratioLowerBound": 3.133424462288229,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.7216369965767837,
        "acousticError": 0.6609997936693963,
        "powers": [
          {
            "q": 0.25,
            "err": 0.7214399714121336
          },
          {
            "q": 0.5,
            "err": 0.6718925037206266
          },
          {
            "q": 1,
            "err": 0.6017103623691901
          },
          {
            "q": 2,
            "err": 0.5209421612393021
          }
        ],
        "momentError": 1.1102230246251565e-16
      }
    },
    {
      "n": 128,
      "energy": 1,
      "seed": 951207,
      "law": "mobile",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000025525204714327288,
      "maxConstraint": 3.937850046042968e-12,
      "maxGeom": 0.5315468601236364,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.37522030798042133,
          "span": 2.4482923196387523,
          "ratio": 288.05034592719767,
          "logRatio": 7,
          "ratioLowerBound": 7.0434988174332815,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.42463658834778084,
          "acousticError": 0.23656714863436254,
          "powers": [
            {
              "q": 0.25,
              "err": 0.42887226627061903
            },
            {
              "q": 0.5,
              "err": 0.3073751547689381
            },
            {
              "q": 1,
              "err": 0.12230947510223467
            },
            {
              "q": 2,
              "err": 0.1412879948590185
            }
          ],
          "momentError": 9.992007221626409e-16
        },
        {
          "t": 10,
          "geom": 0.4545790291011399,
          "span": 3.081004524626411,
          "ratio": 464.20550979129695,
          "logRatio": 7,
          "ratioLowerBound": 3.7411491845890015,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5293202373196714,
          "acousticError": 0.410671278571811,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5308930553999557
            },
            {
              "q": 0.5,
              "err": 0.4422585741737618
            },
            {
              "q": 1,
              "err": 0.32237436836053884
            },
            {
              "q": 2,
              "err": 0.24019208011681306
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.4847352299004277,
          "span": 3.631387281256017,
          "ratio": 470.9531040231007,
          "logRatio": 7,
          "ratioLowerBound": 2.157629307662638,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5062359482230699,
          "acousticError": 0.36816067467469804,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5081412812603799
            },
            {
              "q": 0.5,
              "err": 0.40916412519313256
            },
            {
              "q": 1,
              "err": 0.2672039845800386
            },
            {
              "q": 2,
              "err": 0.16570226077965647
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 80,
          "geom": 0.4950167407562214,
          "span": 4.057778802568213,
          "ratio": 568.4027839664873,
          "logRatio": 7,
          "ratioLowerBound": 1.4086313439029303,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5208903843174549,
          "acousticError": 0.3857692934151328,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5225116413990487
            },
            {
              "q": 0.5,
              "err": 0.4258490209590653
            },
            {
              "q": 1,
              "err": 0.2859210808147888
            },
            {
              "q": 2,
              "err": 0.17418510467309972
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4709881263868178,
          "span": 3.6523402607076703,
          "ratio": 619.179113025917,
          "logRatio": 7,
          "ratioLowerBound": 2.112890883526376,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.580674949238494,
          "acousticError": 0.47884564930537504,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5818562645653851
            },
            {
              "q": 0.5,
              "err": 0.5053977995118452
            },
            {
              "q": 1,
              "err": 0.4047784626536103
            },
            {
              "q": 2,
              "err": 0.331885008205447
            }
          ],
          "momentError": 4.440892098500626e-16
        }
      ],
      "shuffle": {
        "span": 3.6523402607076703,
        "ratio": 647.2958861926763,
        "logRatio": 7,
        "ratioLowerBound": 2.112890883526376,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.5812455705123363,
        "acousticError": 0.47991324955024245,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5824823856382885
          },
          {
            "q": 0.5,
            "err": 0.5066287408548983
          },
          {
            "q": 1,
            "err": 0.40788240168524226
          },
          {
            "q": 2,
            "err": 0.3397008673893992
          }
        ],
        "momentError": 4.440892098500626e-16
      },
      "power": {
        "span": 3.15340139685846,
        "ratio": 674.677750957676,
        "logRatio": 7,
        "ratioLowerBound": 3.47987356282137,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.7039365744022761,
        "acousticError": 0.6404149447243113,
        "powers": [
          {
            "q": 0.25,
            "err": 0.7038429615920276
          },
          {
            "q": 0.5,
            "err": 0.6519241879555251
          },
          {
            "q": 1,
            "err": 0.5795297337419879
          },
          {
            "q": 2,
            "err": 0.4994307993154159
          }
        ],
        "momentError": 1.3322676295501878e-15
      }
    },
    {
      "n": 32,
      "energy": 1,
      "seed": 951205,
      "law": "locked",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003136693252714373,
      "maxConstraint": 0,
      "maxGeom": 0,
      "snapshots": [
        {
          "t": 2,
          "geom": 0,
          "span": 0,
          "ratio": 20.35546762498716,
          "logRatio": 5,
          "ratioLowerBound": 20.355467624987188,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.18122775019825763,
          "acousticError": 9.227390832387869e-17,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2538448294363461
            },
            {
              "q": 0.5,
              "err": 0.1194952619410694
            },
            {
              "q": 1,
              "err": 0.11596815203422844
            },
            {
              "q": 2,
              "err": 0.3597292557461517
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 10,
          "geom": 0,
          "span": 0,
          "ratio": 20.35546762498716,
          "logRatio": 5,
          "ratioLowerBound": 20.355467624987188,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.18122775019825763,
          "acousticError": 9.227390832387869e-17,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2538448294363461
            },
            {
              "q": 0.5,
              "err": 0.1194952619410694
            },
            {
              "q": 1,
              "err": 0.11596815203422844
            },
            {
              "q": 2,
              "err": 0.3597292557461517
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 40,
          "geom": 0,
          "span": 0,
          "ratio": 20.35546762498716,
          "logRatio": 5,
          "ratioLowerBound": 20.355467624987188,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.18122775019825763,
          "acousticError": 9.227390832387869e-17,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2538448294363461
            },
            {
              "q": 0.5,
              "err": 0.1194952619410694
            },
            {
              "q": 1,
              "err": 0.11596815203422844
            },
            {
              "q": 2,
              "err": 0.3597292557461517
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 80,
          "geom": 0,
          "span": 0,
          "ratio": 20.35546762498716,
          "logRatio": 5,
          "ratioLowerBound": 20.355467624987188,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.18122775019825763,
          "acousticError": 9.227390832387869e-17,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2538448294363461
            },
            {
              "q": 0.5,
              "err": 0.1194952619410694
            },
            {
              "q": 1,
              "err": 0.11596815203422844
            },
            {
              "q": 2,
              "err": 0.3597292557461517
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 120,
          "geom": 0,
          "span": 0,
          "ratio": 20.35546762498716,
          "logRatio": 5,
          "ratioLowerBound": 20.355467624987188,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.18122775019825763,
          "acousticError": 9.227390832387869e-17,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2538448294363461
            },
            {
              "q": 0.5,
              "err": 0.1194952619410694
            },
            {
              "q": 1,
              "err": 0.11596815203422844
            },
            {
              "q": 2,
              "err": 0.3597292557461517
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 0,
        "ratio": 20.35546762498716,
        "logRatio": 5,
        "ratioLowerBound": 20.355467624987188,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.18122775019825763,
        "acousticError": 9.227390832387869e-17,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2538448294363461
          },
          {
            "q": 0.5,
            "err": 0.1194952619410694
          },
          {
            "q": 1,
            "err": 0.11596815203422844
          },
          {
            "q": 2,
            "err": 0.3597292557461517
          }
        ],
        "momentError": 1.1102230246251565e-16
      },
      "power": {
        "span": 0,
        "ratio": 20.35546762498716,
        "logRatio": 5,
        "ratioLowerBound": 20.355467624987188,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.18122775019825763,
        "acousticError": 9.227390832387869e-17,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2538448294363461
          },
          {
            "q": 0.5,
            "err": 0.1194952619410694
          },
          {
            "q": 1,
            "err": 0.11596815203422844
          },
          {
            "q": 2,
            "err": 0.3597292557461517
          }
        ],
        "momentError": 1.1102230246251565e-16
      }
    },
    {
      "n": 64,
      "energy": 1,
      "seed": 951205,
      "law": "locked",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.000028539459827170433,
      "maxConstraint": 0,
      "maxGeom": 0,
      "snapshots": [
        {
          "t": 2,
          "geom": 0,
          "span": 0,
          "ratio": 40.73548387208257,
          "logRatio": 6,
          "ratioLowerBound": 40.7354838720833,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2145703760250768,
          "acousticError": 1.8571330367752415e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2545989758266756
            },
            {
              "q": 0.5,
              "err": 0.11896830559080895
            },
            {
              "q": 1,
              "err": 0.11815371408813087
            },
            {
              "q": 2,
              "err": 0.36189083083576257
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 10,
          "geom": 0,
          "span": 0,
          "ratio": 40.73548387208257,
          "logRatio": 6,
          "ratioLowerBound": 40.7354838720833,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2145703760250768,
          "acousticError": 1.8571330367752415e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2545989758266756
            },
            {
              "q": 0.5,
              "err": 0.11896830559080895
            },
            {
              "q": 1,
              "err": 0.11815371408813087
            },
            {
              "q": 2,
              "err": 0.36189083083576257
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 40,
          "geom": 0,
          "span": 0,
          "ratio": 40.73548387208257,
          "logRatio": 6,
          "ratioLowerBound": 40.7354838720833,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2145703760250768,
          "acousticError": 1.8571330367752415e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2545989758266756
            },
            {
              "q": 0.5,
              "err": 0.11896830559080895
            },
            {
              "q": 1,
              "err": 0.11815371408813087
            },
            {
              "q": 2,
              "err": 0.36189083083576257
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 80,
          "geom": 0,
          "span": 0,
          "ratio": 40.73548387208257,
          "logRatio": 6,
          "ratioLowerBound": 40.7354838720833,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2145703760250768,
          "acousticError": 1.8571330367752415e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2545989758266756
            },
            {
              "q": 0.5,
              "err": 0.11896830559080895
            },
            {
              "q": 1,
              "err": 0.11815371408813087
            },
            {
              "q": 2,
              "err": 0.36189083083576257
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 120,
          "geom": 0,
          "span": 0,
          "ratio": 40.73548387208257,
          "logRatio": 6,
          "ratioLowerBound": 40.7354838720833,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.2145703760250768,
          "acousticError": 1.8571330367752415e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2545989758266756
            },
            {
              "q": 0.5,
              "err": 0.11896830559080895
            },
            {
              "q": 1,
              "err": 0.11815371408813087
            },
            {
              "q": 2,
              "err": 0.36189083083576257
            }
          ],
          "momentError": 1.1102230246251565e-16
        }
      ],
      "shuffle": {
        "span": 0,
        "ratio": 40.73548387208257,
        "logRatio": 6,
        "ratioLowerBound": 40.7354838720833,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2145703760250768,
        "acousticError": 1.8571330367752415e-16,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2545989758266756
          },
          {
            "q": 0.5,
            "err": 0.11896830559080895
          },
          {
            "q": 1,
            "err": 0.11815371408813087
          },
          {
            "q": 2,
            "err": 0.36189083083576257
          }
        ],
        "momentError": 1.1102230246251565e-16
      },
      "power": {
        "span": 0,
        "ratio": 40.73548387208257,
        "logRatio": 6,
        "ratioLowerBound": 40.7354838720833,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.2145703760250768,
        "acousticError": 1.8571330367752415e-16,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2545989758266756
          },
          {
            "q": 0.5,
            "err": 0.11896830559080895
          },
          {
            "q": 1,
            "err": 0.11815371408813087
          },
          {
            "q": 2,
            "err": 0.36189083083576257
          }
        ],
        "momentError": 1.1102230246251565e-16
      }
    },
    {
      "n": 128,
      "energy": 1,
      "seed": 951205,
      "law": "locked",
      "dt": 0.01,
      "T": 120,
      "maxError": 0.00003217863834326096,
      "maxConstraint": 0,
      "maxGeom": 0,
      "snapshots": [
        {
          "t": 2,
          "geom": 0,
          "span": 0,
          "ratio": 81.48324020654269,
          "logRatio": 7,
          "ratioLowerBound": 81.48324020654617,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.24255027030808676,
          "acousticError": 1.310400138527832e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2547067950386219
            },
            {
              "q": 0.5,
              "err": 0.11861249157543212
            },
            {
              "q": 1,
              "err": 0.11922180353317724
            },
            {
              "q": 2,
              "err": 0.3629191985832836
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0,
          "span": 0,
          "ratio": 81.48324020654269,
          "logRatio": 7,
          "ratioLowerBound": 81.48324020654617,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.24255027030808676,
          "acousticError": 1.310400138527832e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2547067950386219
            },
            {
              "q": 0.5,
              "err": 0.11861249157543212
            },
            {
              "q": 1,
              "err": 0.11922180353317724
            },
            {
              "q": 2,
              "err": 0.3629191985832836
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0,
          "span": 0,
          "ratio": 81.48324020654269,
          "logRatio": 7,
          "ratioLowerBound": 81.48324020654617,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.24255027030808676,
          "acousticError": 1.310400138527832e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2547067950386219
            },
            {
              "q": 0.5,
              "err": 0.11861249157543212
            },
            {
              "q": 1,
              "err": 0.11922180353317724
            },
            {
              "q": 2,
              "err": 0.3629191985832836
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0,
          "span": 0,
          "ratio": 81.48324020654269,
          "logRatio": 7,
          "ratioLowerBound": 81.48324020654617,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.24255027030808676,
          "acousticError": 1.310400138527832e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2547067950386219
            },
            {
              "q": 0.5,
              "err": 0.11861249157543212
            },
            {
              "q": 1,
              "err": 0.11922180353317724
            },
            {
              "q": 2,
              "err": 0.3629191985832836
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0,
          "span": 0,
          "ratio": 81.48324020654269,
          "logRatio": 7,
          "ratioLowerBound": 81.48324020654617,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.24255027030808676,
          "acousticError": 1.310400138527832e-16,
          "powers": [
            {
              "q": 0.25,
              "err": 0.2547067950386219
            },
            {
              "q": 0.5,
              "err": 0.11861249157543212
            },
            {
              "q": 1,
              "err": 0.11922180353317724
            },
            {
              "q": 2,
              "err": 0.3629191985832836
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 0,
        "ratio": 81.48324020654269,
        "logRatio": 7,
        "ratioLowerBound": 81.48324020654617,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.24255027030808676,
        "acousticError": 1.310400138527832e-16,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2547067950386219
          },
          {
            "q": 0.5,
            "err": 0.11861249157543212
          },
          {
            "q": 1,
            "err": 0.11922180353317724
          },
          {
            "q": 2,
            "err": 0.3629191985832836
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 0,
        "ratio": 81.48324020654269,
        "logRatio": 7,
        "ratioLowerBound": 81.48324020654617,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.24255027030808676,
        "acousticError": 1.310400138527832e-16,
        "powers": [
          {
            "q": 0.25,
            "err": 0.2547067950386219
          },
          {
            "q": 0.5,
            "err": 0.11861249157543212
          },
          {
            "q": 1,
            "err": 0.11922180353317724
          },
          {
            "q": 2,
            "err": 0.3629191985832836
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 32,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.005,
      "T": 120,
      "maxError": 0.000008114400782188724,
      "maxConstraint": 2.1768142843825444e-12,
      "maxGeom": 0.6132343220763876,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.30180669552948214,
          "span": 2.3140498676014936,
          "ratio": 60.5672725941638,
          "logRatio": 5,
          "ratioLowerBound": 2.0123429450926804,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.36107513948223413,
          "acousticError": 0.21887155475683723,
          "powers": [
            {
              "q": 0.25,
              "err": 0.41643971185418677
            },
            {
              "q": 0.5,
              "err": 0.29507826478783533
            },
            {
              "q": 1,
              "err": 0.11312760707005985
            },
            {
              "q": 2,
              "err": 0.16443081555470013
            }
          ],
          "momentError": 0
        },
        {
          "t": 10,
          "geom": 0.3991436035723539,
          "span": 2.9168914020105,
          "ratio": 101.24395486089288,
          "logRatio": 5,
          "ratioLowerBound": 1.1012634957721201,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4558589380629073,
          "acousticError": 0.36723845335382077,
          "powers": [
            {
              "q": 0.25,
              "err": 0.49656042945029866
            },
            {
              "q": 0.5,
              "err": 0.4052677988985493
            },
            {
              "q": 1,
              "err": 0.2903862629791227
            },
            {
              "q": 2,
              "err": 0.25500149660131294
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.34982748961050497,
          "span": 2.3274563412618736,
          "ratio": 70.6047922764477,
          "logRatio": 5,
          "ratioLowerBound": 1.9855445597070618,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.40856516101353396,
          "acousticError": 0.29821861165836167,
          "powers": [
            {
              "q": 0.25,
              "err": 0.45596029546803224
            },
            {
              "q": 0.5,
              "err": 0.34895346692805795
            },
            {
              "q": 1,
              "err": 0.19934854216986483
            },
            {
              "q": 2,
              "err": 0.1613192519736137
            }
          ],
          "momentError": 1.1102230246251565e-16
        },
        {
          "t": 80,
          "geom": 0.32646890022900427,
          "span": 2.4911686118298295,
          "ratio": 52.6054659926014,
          "logRatio": 5,
          "ratioLowerBound": 1.6857000598884777,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.3212643257734368,
          "acousticError": 0.19489886818793276,
          "powers": [
            {
              "q": 0.25,
              "err": 0.3768364042730848
            },
            {
              "q": 0.5,
              "err": 0.25632989779992904
            },
            {
              "q": 1,
              "err": 0.09457747152726378
            },
            {
              "q": 2,
              "err": 0.19988609581515518
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 120,
          "geom": 0.4953771081809598,
          "span": 2.2431060383640613,
          "ratio": 61.209769887221405,
          "logRatio": 5,
          "ratioLowerBound": 2.160292257188593,
          "necessarySpanForLog": 1.403911642727218,
          "logError": 0.4638670875810621,
          "acousticError": 0.36606955556470683,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5052147184795357
            },
            {
              "q": 0.5,
              "err": 0.4080690509884934
            },
            {
              "q": 1,
              "err": 0.2680196751440415
            },
            {
              "q": 2,
              "err": 0.16727579672593423
            }
          ],
          "momentError": 2.220446049250313e-16
        }
      ],
      "shuffle": {
        "span": 2.2431060383640613,
        "ratio": 69.90917649067377,
        "logRatio": 5,
        "ratioLowerBound": 2.160292257188593,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.4535307181088765,
        "acousticError": 0.3490400122195167,
        "powers": [
          {
            "q": 0.25,
            "err": 0.4968833011557884
          },
          {
            "q": 0.5,
            "err": 0.39551847893632286
          },
          {
            "q": 1,
            "err": 0.24603178824794364
          },
          {
            "q": 2,
            "err": 0.13746295157280328
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 2.399398120442584,
        "ratio": 77.59188115677458,
        "logRatio": 5,
        "ratioLowerBound": 1.8477181303491323,
        "necessarySpanForLog": 1.403911642727218,
        "logError": 0.5622840386191522,
        "acousticError": 0.4980106741419918,
        "powers": [
          {
            "q": 0.25,
            "err": 0.592053457085052
          },
          {
            "q": 0.5,
            "err": 0.5195317751437888
          },
          {
            "q": 1,
            "err": 0.4191583417569709
          },
          {
            "q": 2,
            "err": 0.32332790480615314
          }
        ],
        "momentError": 6.661338147750939e-16
      }
    },
    {
      "n": 64,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.005,
      "T": 120,
      "maxError": 0.000006525033810378389,
      "maxConstraint": 1.0595135879754025e-11,
      "maxGeom": 0.5706368606481028,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.3064690395922954,
          "span": 2.389409265434517,
          "ratio": 106.78040959686808,
          "logRatio": 6,
          "ratioLowerBound": 3.734785124933449,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.3849765248592642,
          "acousticError": 0.21761541309215715,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4127492462119429
            },
            {
              "q": 0.5,
              "err": 0.2902350755778684
            },
            {
              "q": 1,
              "err": 0.10810775510178652
            },
            {
              "q": 2,
              "err": 0.16557747541275886
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.37604508131350434,
          "span": 3.2129696913050214,
          "ratio": 193.90867565587695,
          "logRatio": 6,
          "ratioLowerBound": 1.639071398295279,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.470453566439851,
          "acousticError": 0.3554692941392854,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4912373717100161
            },
            {
              "q": 0.5,
              "err": 0.39478308927686595
            },
            {
              "q": 1,
              "err": 0.26857102935907623
            },
            {
              "q": 2,
              "err": 0.22043286442977972
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.4670471800197515,
          "span": 2.5693040563100693,
          "ratio": 131.6661585820264,
          "logRatio": 6,
          "ratioLowerBound": 3.119882983769614,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4475809252833754,
          "acousticError": 0.30588280288592123,
          "powers": [
            {
              "q": 0.25,
              "err": 0.4704782634055274
            },
            {
              "q": 0.5,
              "err": 0.36030216430045325
            },
            {
              "q": 1,
              "err": 0.19429919004255744
            },
            {
              "q": 2,
              "err": 0.10423975575484547
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 80,
          "geom": 0.48941121895127654,
          "span": 3.1355887265001634,
          "ratio": 170.38420445315356,
          "logRatio": 6,
          "ratioLowerBound": 1.770940613920262,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.48954566368587976,
          "acousticError": 0.3815228851097227,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5087519339718638
            },
            {
              "q": 0.5,
              "err": 0.4163449716187065
            },
            {
              "q": 1,
              "err": 0.2925455482391565
            },
            {
              "q": 2,
              "err": 0.2223036204276281
            }
          ],
          "momentError": 3.3306690738754696e-16
        },
        {
          "t": 120,
          "geom": 0.4239674618926651,
          "span": 2.7967387140503033,
          "ratio": 127.00761459751847,
          "logRatio": 6,
          "ratioLowerBound": 2.4852191335498492,
          "necessarySpanForLog": 1.9153400829980207,
          "logError": 0.4476636379741618,
          "acousticError": 0.3110848175166904,
          "powers": [
            {
              "q": 0.25,
              "err": 0.47031432294264813
            },
            {
              "q": 0.5,
              "err": 0.3620870099121147
            },
            {
              "q": 1,
              "err": 0.20329658950446425
            },
            {
              "q": 2,
              "err": 0.12568951566368913
            }
          ],
          "momentError": 8.881784197001252e-16
        }
      ],
      "shuffle": {
        "span": 2.7967387140503033,
        "ratio": 129.98922455421777,
        "logRatio": 6,
        "ratioLowerBound": 2.4852191335498492,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.4454801870768272,
        "acousticError": 0.3043592269857489,
        "powers": [
          {
            "q": 0.25,
            "err": 0.468234157367841
          },
          {
            "q": 0.5,
            "err": 0.35823629824120906
          },
          {
            "q": 1,
            "err": 0.1925336384821773
          },
          {
            "q": 2,
            "err": 0.10357517235664622
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 2.8380014173152723,
        "ratio": 239.72773756884095,
        "logRatio": 6,
        "ratioLowerBound": 2.384759152372377,
        "necessarySpanForLog": 1.9153400829980207,
        "logError": 0.6529830612430645,
        "acousticError": 0.5889615610684548,
        "powers": [
          {
            "q": 0.25,
            "err": 0.6639202822366823
          },
          {
            "q": 0.5,
            "err": 0.6039479759583516
          },
          {
            "q": 1,
            "err": 0.519785906407993
          },
          {
            "q": 2,
            "err": 0.4284440123904871
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    },
    {
      "n": 128,
      "energy": 1,
      "seed": 951205,
      "law": "mobile",
      "dt": 0.005,
      "T": 120,
      "maxError": 0.0000091232594714441,
      "maxConstraint": 3.4417468874892165e-12,
      "maxGeom": 0.5330936323693701,
      "snapshots": [
        {
          "t": 2,
          "geom": 0.36976460900167685,
          "span": 2.5479820181625445,
          "ratio": 315.4595203714482,
          "logRatio": 7,
          "ratioLowerBound": 6.375199210739196,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.42709138119789575,
          "acousticError": 0.23842340363810957,
          "powers": [
            {
              "q": 0.25,
              "err": 0.43134869568213247
            },
            {
              "q": 0.5,
              "err": 0.31006854913135784
            },
            {
              "q": 1,
              "err": 0.12653020290333994
            },
            {
              "q": 2,
              "err": 0.1448317906223715
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 10,
          "geom": 0.4345537887644023,
          "span": 3.5900977830744676,
          "ratio": 660.324755919338,
          "logRatio": 7,
          "ratioLowerBound": 2.248581503214387,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5710567571948668,
          "acousticError": 0.4694656507562039,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5723496428786486
            },
            {
              "q": 0.5,
              "err": 0.4951430914946332
            },
            {
              "q": 1,
              "err": 0.39472340574718934
            },
            {
              "q": 2,
              "err": 0.3247540291642444
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 40,
          "geom": 0.40638830220641686,
          "span": 3.4972218431633473,
          "ratio": 363.74097403258287,
          "logRatio": 7,
          "ratioLowerBound": 2.4674260303280016,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.44232589631553587,
          "acousticError": 0.28817231397547544,
          "powers": [
            {
              "q": 0.25,
              "err": 0.44578724656672164
            },
            {
              "q": 0.5,
              "err": 0.3369738568707051
            },
            {
              "q": 1,
              "err": 0.19127841005357069
            },
            {
              "q": 2,
              "err": 0.17975821233752728
            }
          ],
          "momentError": 2.220446049250313e-16
        },
        {
          "t": 80,
          "geom": 0.5065645320005241,
          "span": 3.458923563933882,
          "ratio": 380.25000999397133,
          "logRatio": 7,
          "ratioLowerBound": 2.563757083968611,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.48595427311215983,
          "acousticError": 0.3472643885277694,
          "powers": [
            {
              "q": 0.25,
              "err": 0.48841899442879855
            },
            {
              "q": 0.5,
              "err": 0.3882577489056648
            },
            {
              "q": 1,
              "err": 0.25125219366391477
            },
            {
              "q": 2,
              "err": 0.18567844033992398
            }
          ],
          "momentError": 4.440892098500626e-16
        },
        {
          "t": 120,
          "geom": 0.49300845182933023,
          "span": 3.308246251359913,
          "ratio": 377.6547384572091,
          "logRatio": 7,
          "ratioLowerBound": 2.9806789379732352,
          "necessarySpanForLog": 2.454487208406893,
          "logError": 0.5306375713021765,
          "acousticError": 0.4076784573708795,
          "powers": [
            {
              "q": 0.25,
              "err": 0.5321411914084573
            },
            {
              "q": 0.5,
              "err": 0.44157513983981983
            },
            {
              "q": 1,
              "err": 0.31597046577975774
            },
            {
              "q": 2,
              "err": 0.2231172052599943
            }
          ],
          "momentError": 4.440892098500626e-16
        }
      ],
      "shuffle": {
        "span": 3.308246251359913,
        "ratio": 391.1401486069747,
        "logRatio": 7,
        "ratioLowerBound": 2.9806789379732352,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.5299590596346819,
        "acousticError": 0.40964483061271983,
        "powers": [
          {
            "q": 0.25,
            "err": 0.5314882074122721
          },
          {
            "q": 0.5,
            "err": 0.4418223016671933
          },
          {
            "q": 1,
            "err": 0.31863508213677555
          },
          {
            "q": 2,
            "err": 0.22849276459353896
          }
        ],
        "momentError": 2.220446049250313e-16
      },
      "power": {
        "span": 3.034543637692885,
        "ratio": 614.516772326014,
        "logRatio": 7,
        "ratioLowerBound": 3.9190674095423477,
        "necessarySpanForLog": 2.454487208406893,
        "logError": 0.6829811873744462,
        "acousticError": 0.6160752565867069,
        "powers": [
          {
            "q": 0.25,
            "err": 0.6830245238662872
          },
          {
            "q": 0.5,
            "err": 0.62831531467359
          },
          {
            "q": 1,
            "err": 0.5534532257465613
          },
          {
            "q": 2,
            "err": 0.47478642923995296
          }
        ],
        "momentError": 2.220446049250313e-16
      }
    }
  ]
}
```
