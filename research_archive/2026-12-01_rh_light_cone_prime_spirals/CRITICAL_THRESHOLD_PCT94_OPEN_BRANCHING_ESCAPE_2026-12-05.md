# PCT94 — closed radial gap versus escape into open leads
2026-12-05. Independent RH-as-physics lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite model only). P1/G1 OPEN. Manager handoff: compare actual escape and boundary weight with closed eigenfrequency; do not conflate low spectral energy with rapid escape or a universal decay exponent.

Preflight: PCT93 source and executed certificate at 9db7ec734b7146d00231d83197aaa2ad77a0088a; AGENTS a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL leading excerpt, CONTINUITY_PROTOCOL 61459cfd, BOARD leading excerpt 4f694501, current CI summary PASS b9c9e06 (not PCT94 CI). PCT93 establishes average growth does not fix gap. Distinct new observable: release of a low closed mode into explicit long propagating leads. No protected file/board edits. Auxiliary archive/board tail not exhaustively searched.

Hypothesis: low closed-system frequency might imply easy energy escape, even for matched geometric growth. Mechanical model from PCT93 with radial mass normalization x_j=sqrt(N_j) u_j. Dimensionless time t in units sqrt(m/k); b_j=N_(j+1)/N_j. Energy E= sum p_j²/2 + sum (sqrt(b_j)x_j-x_(j+1))²/2, plus left fixed end bond; force minus gradient. Leads have b=1, no damping or prescribed arithmetic. Finite fixed ends more than 640 sites away, evolution only 500 time units; maximum homogeneous lead group velocity 1; negligible numerical/evanescent precursors not asserted exactly zero. A low closed-insert eigenvector is used as initial velocity (unit norm), zero displacement, leads initially at rest. This is deliberate mode preparation, not unbiased nucleation. Insert has 96 sites; 48 b=1 and 48 b=4 with varied left/right barrier split, same geometric mean 2. Uniform b=2, line, power-law area and five balanced shuffle controls. For noninteger b use effective masses/springs, not literal branches. Compare normalized lead energy outside insert, excluding the immediate left interface cell; not irreversible heat. At 50 time-unit checkpoints measure total energy and left/right energy. Verlet, dt 0.1 and three dt 0.05 repeats.

Physical prediction: evanescent penetration into b=4 material for omega²<1 follows cosh(kappa)=(5-omega²)/4; contact accessibility depends on boundary weight and barrier arrangement, not just average growth. Long barriers can hide a low-frequency mode from propagating leads. No new fundamental law; standard wave tunneling and finite-preparation physics. No prime/zeta inputs or emergent spectrum. Exact eigenvector residuals, energy checks, and timestep agreement checked in executed V8 code. No experimental validation, no independent CI replay, no rigorous absorbing boundary, no frequency-resolved flux, no convergence in system length. No claims about full nonradial tree, global escape or the broader RH hypothesis. Next: retire simple radial-gap/escape as universal selector; seek a physical architecture with autonomous geometry evolution and independent scale distribution, after duplicate check.

## Executed code
```javascript
function experiment(){
 const n=96, lead=640,N=n+2*lead,dt=.1,T=500;let seed=941205;
 const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function eigen(b){const d=b.map(x=>1+x),a=b.slice(0,-1).map(Math.sqrt);const count=l=>{let p=d[0]-l,c=p<0?1:0;for(let j=1;j<n;j++){if(Math.abs(p)<1e-14)p=-1e-14;p=d[j]-l-a[j-1]**2/p;if(p<0)c++}return c};let lo=0,hi=Math.max(...d)+4;for(let k=0;k<60;k++){let m=(lo+hi)/2;if(count(m))hi=m;else lo=m}let gap=(lo+hi)/2,shift=gap-1e-7,v=Array(n).fill(1/Math.sqrt(n));for(let k=0;k<10;k++){let p=Array(n),y=v.slice();p[0]=d[0]-shift;for(let j=1;j<n;j++){let m=-a[j-1]/p[j-1];p[j]=d[j]-shift+m*a[j-1];y[j]-=m*y[j-1]}y[n-1]/=p[n-1];for(let j=n-2;j>=0;j--)y[j]=(y[j]+a[j]*y[j+1])/p[j];let norm=Math.hypot(...y);v=y.map(x=>x/norm)}let resid=Math.hypot(...v.map((x,j)=>d[j]*x-(j?a[j-1]*v[j-1]:0)-(j<n-1?a[j]*v[j+1]:0)-gap*x));if(resid>1e-7)throw Error("eigen residual");return {gap,v,resid}}
 function run(name,b,h=dt){
  const {gap,v,resid}=eigen(b),a=new Float64Array(N).fill(1),q=new Float64Array(N),p=new Float64Array(N),f=new Float64Array(N);
  for(let j=0;j<n;j++){a[lead+j]=Math.sqrt(b[j]);p[lead+j]=v[j]}
  function force(){for(let j=0;j<N;j++)f[j]=-(1+a[j]*a[j])*q[j]+(j?a[j-1]*q[j-1]:0)+(j<N-1?a[j]*q[j+1]:0)}
  function energy(){let e=0,l=0,r=0;for(let j=0;j<N;j++){let kin=.5*p[j]**2, bond=.5*(a[j]*q[j]-(j<N-1?q[j+1]:0))**2;e+=kin+bond;if(j<lead-1)l+=kin+bond;if(j>=lead+n)r+=kin+bond}e+=.5*q[0]**2;return {e,l,r}}
  force();const initial=energy().e;let maxerr=0,records=[];
  for(let s=1;s<=Math.round(T/h);s++){for(let j=0;j<N;j++){p[j]+=.5*h*f[j];q[j]+=h*p[j]}force();for(let j=0;j<N;j++)p[j]+=.5*h*f[j];if(s%Math.round(50/h)===0){let z=energy();maxerr=Math.max(maxerr,Math.abs(z.e/initial-1));records.push({t:s*h,left:z.l/initial,right:z.r/initial,escaped:(z.l+z.r)/initial})}}
  if(maxerr>.002)throw Error("energy "+name+" "+maxerr);
  return {name,h,growth:Math.exp(b.reduce((s,x)=>s+Math.log(x),0)/n),gap,omega:Math.sqrt(gap),edgeWeight:v[0]**2+v[n-1]**2,resid,maxerr,records}
 }
 const block=l=>Array.from({length:n},(_,i)=>i<l||i>=l+48?4:1);
 const configs=[["uniform",Array(n).fill(2)],...([0,4,12,24,36,44,48].map(l=>["barrierLeft"+l,block(l)])),["line",Array(n).fill(1)],...([1,2,3].map(d=>["power"+d,Array.from({length:n},(_,i)=>((i+2)/(i+1))**d)]))];
 for(let k=0;k<5;k++){let b=block(24);for(let i=n-1;i>0;i--){let j=Math.floor(rand()*(i+1));[b[i],b[j]]=[b[j],b[i]]}configs.push(["random"+k,b])}
 const rows=configs.map(([name,b])=>run(name,b));for(const l of [0,24,48])rows.push(run("refine"+l,block(l),dt/2));
 const get=name=>rows.find(r=>r.name===name),last=r=>r.records.at(-1).escaped;
 for(const l of [0,24,48])if(Math.abs(last(get("refine"+l))-last(get("barrierLeft"+l)))>0.003)throw Error("refinement "+l);
 if(rows.slice(0,8).some(r=>Math.abs(r.growth-2)>1e-12))throw Error("growth");
 return {n,lead,N,T,seed:941205,rows};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Numerical receipt
```json
{
  "n": 96,
  "lead": 640,
  "N": 1376,
  "T": 500,
  "seed": 941205,
  "rows": [
    {
      "name": "uniform",
      "h": 0.1,
      "growth": 2.000000000000001,
      "gap": 0.17305618999053185,
      "omega": 0.41600022835394196,
      "edgeWeight": 0.00004324069612965655,
      "resid": 3.635423008777641e-16,
      "maxerr": 0.00042308676750502094,
      "records": [
        {
          "t": 50,
          "left": 0.0035605524594857093,
          "right": 0.005590465724068629,
          "escaped": 0.009151018183554339
        },
        {
          "t": 100,
          "left": 0.007647494924630092,
          "right": 0.010776130401803159,
          "escaped": 0.01842362532643325
        },
        {
          "t": 150,
          "left": 0.01249830150695485,
          "right": 0.016048343830921137,
          "escaped": 0.028546645337875987
        },
        {
          "t": 200,
          "left": 0.016705811031390662,
          "right": 0.02035729381900015,
          "escaped": 0.03706310485039081
        },
        {
          "t": 250,
          "left": 0.02082605102066591,
          "right": 0.026035145883682352,
          "escaped": 0.046861196904348264
        },
        {
          "t": 300,
          "left": 0.026348557707328347,
          "right": 0.03143057393925374,
          "escaped": 0.05777913164658209
        },
        {
          "t": 350,
          "left": 0.03160048512192636,
          "right": 0.036445608907402,
          "escaped": 0.06804609402932836
        },
        {
          "t": 400,
          "left": 0.03735843743942142,
          "right": 0.04133015680434872,
          "escaped": 0.07868859424377014
        },
        {
          "t": 450,
          "left": 0.04300382116042551,
          "right": 0.04609745249149037,
          "escaped": 0.08910127365191589
        },
        {
          "t": 500,
          "left": 0.047734236219196556,
          "right": 0.050586741855328105,
          "escaped": 0.09832097807452467
        }
      ]
    },
    {
      "name": "barrierLeft0",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.004053874377856533,
      "omega": 0.06367004301754894,
      "edgeWeight": 0.00016417869402848766,
      "resid": 1.5386658413412147e-16,
      "maxerr": 0.000005082327473537873,
      "records": [
        {
          "t": 50,
          "left": 0.49983102252797174,
          "right": 2.8576535931341947e-29,
          "escaped": 0.49983102252797174
        },
        {
          "t": 100,
          "left": 0.9999146929762629,
          "right": 1.3870295927254562e-11,
          "escaped": 0.9999146929901332
        },
        {
          "t": 150,
          "left": 0.9999972961584173,
          "right": 0.0000030071882803596926,
          "escaped": 1.0000003033466978
        },
        {
          "t": 200,
          "left": 0.9999977262965628,
          "right": 0.0000034744403658819243,
          "escaped": 1.0000012007369288
        },
        {
          "t": 250,
          "left": 0.9999985146172033,
          "right": 0.000003831564361303557,
          "escaped": 1.0000023461815648
        },
        {
          "t": 300,
          "left": 0.9999991590430766,
          "right": 0.000004028543435248209,
          "escaped": 1.0000031875865119
        },
        {
          "t": 350,
          "left": 0.9999994619468455,
          "right": 0.0000041343692077318385,
          "escaped": 1.0000035963160534
        },
        {
          "t": 400,
          "left": 0.9999996128267173,
          "right": 0.000004186270025251762,
          "escaped": 1.0000037990967428
        },
        {
          "t": 450,
          "left": 0.9999997481524714,
          "right": 0.000004231838782639418,
          "escaped": 1.0000039799912541
        },
        {
          "t": 500,
          "left": 0.999999848805748,
          "right": 0.000004263835655105307,
          "escaped": 1.0000041126414032
        }
      ]
    },
    {
      "name": "barrierLeft4",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.0011370322523148696,
      "omega": 0.03371990884203084,
      "edgeWeight": 0.00008504289172328544,
      "resid": 1.7492091899408066e-16,
      "maxerr": 0.0000026877104331024526,
      "records": [
        {
          "t": 50,
          "left": 0.007647573946167044,
          "right": 6.735863841038791e-27,
          "escaped": 0.007647573946167044
        },
        {
          "t": 100,
          "left": 0.015437288800675061,
          "right": 4.7462665912708395e-12,
          "escaped": 0.015437288805421327
        },
        {
          "t": 150,
          "left": 0.02305223169744782,
          "right": 7.485087945527731e-7,
          "escaped": 0.023052980206242375
        },
        {
          "t": 200,
          "left": 0.031214104646598972,
          "right": 7.8311752827151e-7,
          "escaped": 0.031214887764127244
        },
        {
          "t": 250,
          "left": 0.03821900785704739,
          "right": 9.081443256306252e-7,
          "escaped": 0.03821991600137302
        },
        {
          "t": 300,
          "left": 0.04673234871646437,
          "right": 9.719436802025472e-7,
          "escaped": 0.04673332066014457
        },
        {
          "t": 350,
          "left": 0.053155280261498836,
          "right": 9.950028022182264e-7,
          "escaped": 0.053156275264301056
        },
        {
          "t": 400,
          "left": 0.06199607545718326,
          "right": 0.000001022495974946382,
          "escaped": 0.061997097953158206
        },
        {
          "t": 450,
          "left": 0.06786798539645077,
          "right": 0.0000010322059714173496,
          "escaped": 0.06786901760242219
        },
        {
          "t": 500,
          "left": 0.07701322364118707,
          "right": 0.0000010557876662767033,
          "escaped": 0.07701427942885335
        }
      ]
    },
    {
      "name": "barrierLeft12",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.0010206131761402184,
      "omega": 0.03194703704790506,
      "edgeWeight": 1.3734160846704728e-9,
      "resid": 1.7555910589397075e-16,
      "maxerr": 0.0000025497381965777777,
      "records": [
        {
          "t": 50,
          "left": 1.1813665676337053e-7,
          "right": 4.377517296132847e-22,
          "escaped": 1.1813665676337096e-7
        },
        {
          "t": 100,
          "left": 2.3852034790103626e-7,
          "right": 7.735454363951765e-17,
          "escaped": 2.385203479783908e-7
        },
        {
          "t": 150,
          "left": 3.581585462439823e-7,
          "right": 1.0732791899673074e-11,
          "escaped": 3.5816927903588197e-7
        },
        {
          "t": 200,
          "left": 4.866894813314956e-7,
          "right": 1.3258127988434655e-11,
          "escaped": 4.86702739459484e-7
        },
        {
          "t": 250,
          "left": 5.982147158144445e-7,
          "right": 1.5438951783750075e-11,
          "escaped": 5.982301547662282e-7
        },
        {
          "t": 300,
          "left": 7.347526260689418e-7,
          "right": 1.6894063566835107e-11,
          "escaped": 7.347695201325087e-7
        },
        {
          "t": 350,
          "left": 8.383314301993767e-7,
          "right": 1.8136679194383073e-11,
          "escaped": 8.383495668785711e-7
        },
        {
          "t": 400,
          "left": 9.827325230252785e-7,
          "right": 1.870966270560144e-11,
          "escaped": 9.827512326879841e-7
        },
        {
          "t": 450,
          "left": 0.0000010785627059617372,
          "right": 1.9068152824599213e-11,
          "escaped": 0.0000010785817741145617
        },
        {
          "t": 500,
          "left": 0.0000012305781141422604,
          "right": 1.9549610552796542e-11,
          "escaped": 0.0000012305976637528133
        }
      ]
    },
    {
      "name": "barrierLeft24",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.0010206113438792114,
      "omega": 0.031947008371351636,
      "edgeWeight": 8.257080849747084e-17,
      "resid": 1.2569345975892546e-16,
      "maxerr": 0.000002549736062951169,
      "records": [
        {
          "t": 50,
          "left": 7.098615685981052e-15,
          "right": 7.284634239651458e-15,
          "escaped": 1.438324992563251e-14
        },
        {
          "t": 100,
          "left": 1.4331487062340614e-14,
          "right": 1.4423718732111665e-14,
          "escaped": 2.875520579445228e-14
        },
        {
          "t": 150,
          "left": 2.152300476314344e-14,
          "right": 2.219492360698004e-14,
          "escaped": 4.3717928370123486e-14
        },
        {
          "t": 200,
          "left": 2.9245255755928175e-14,
          "right": 2.885011647892982e-14,
          "escaped": 5.8095372234858e-14
        },
        {
          "t": 250,
          "left": 3.594850855689518e-14,
          "right": 3.7105450792835405e-14,
          "escaped": 7.305395934973059e-14
        },
        {
          "t": 300,
          "left": 4.415573689788377e-14,
          "right": 4.328043266272459e-14,
          "escaped": 8.743616956060836e-14
        },
        {
          "t": 350,
          "left": 5.037783156270497e-14,
          "right": 5.20054154558757e-14,
          "escaped": 1.0238324701858067e-13
        },
        {
          "t": 400,
          "left": 5.905637057934639e-14,
          "right": 5.771749864283427e-14,
          "escaped": 1.1677386922218066e-13
        },
        {
          "t": 450,
          "left": 6.481437000484395e-14,
          "right": 6.689893720487442e-14,
          "escaped": 1.3171330720971837e-13
        },
        {
          "t": 500,
          "left": 7.394961422374926e-14,
          "right": 7.216462625627202e-14,
          "escaped": 1.461142404800213e-13
        }
      ]
    },
    {
      "name": "barrierLeft36",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.00102061134471032,
      "omega": 0.031947008384359245,
      "edgeWeight": 6.231303220919102e-13,
      "resid": 1.991360992451423e-16,
      "maxerr": 0.000002549735908408124,
      "records": [
        {
          "t": 50,
          "left": 4.265743526782155e-22,
          "right": 1.2122317313365676e-7,
          "escaped": 1.2122317313365719e-7
        },
        {
          "t": 100,
          "left": 9.314553355372732e-20,
          "right": 2.4002156824622525e-7,
          "escaped": 2.4002156824631837e-7
        },
        {
          "t": 150,
          "left": 1.9224193776493496e-14,
          "right": 3.69341473794376e-7,
          "escaped": 3.693414930185698e-7
        },
        {
          "t": 200,
          "left": 2.387463707880651e-14,
          "right": 4.800725698432038e-7,
          "escaped": 4.800725937178409e-7
        },
        {
          "t": 250,
          "left": 2.7944805999965165e-14,
          "right": 6.174142581540264e-7,
          "escaped": 6.174142860988324e-7
        },
        {
          "t": 300,
          "left": 3.06555060699923e-14,
          "right": 7.201986102826689e-7,
          "escaped": 7.20198640938175e-7
        },
        {
          "t": 350,
          "left": 3.290646069868218e-14,
          "right": 8.653888587107534e-7,
          "escaped": 8.653888916172141e-7
        },
        {
          "t": 400,
          "left": 3.395482847256348e-14,
          "right": 9.604444833767798e-7,
          "escaped": 9.604445173316083e-7
        },
        {
          "t": 450,
          "left": 3.460460890598916e-14,
          "right": 0.0000011132190108730268,
          "escaped": 0.0000011132190454776357
        },
        {
          "t": 500,
          "left": 3.5463998591447575e-14,
          "right": 0.0000012008517609100502,
          "escaped": 0.0000012008517963740488
        }
      ]
    },
    {
      "name": "barrierLeft44",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.001020665531151209,
      "omega": 0.031947856440631646,
      "edgeWeight": 4.0619091068146025e-8,
      "resid": 1.8345550458628397e-16,
      "maxerr": 0.0000025397510872160467,
      "records": [
        {
          "t": 50,
          "left": 6.544510108355109e-27,
          "right": 0.007842593393017462,
          "escaped": 0.007842593393017462
        },
        {
          "t": 100,
          "left": 5.877759960601252e-15,
          "right": 0.015523149615924598,
          "escaped": 0.015523149615930475
        },
        {
          "t": 150,
          "left": 1.4249577125434352e-9,
          "right": 0.023762619718926896,
          "escaped": 0.023762621143884607
        },
        {
          "t": 200,
          "left": 1.4958881437991989e-9,
          "right": 0.03080724888309728,
          "escaped": 0.030807250378985424
        },
        {
          "t": 250,
          "left": 1.7291978481686984e-9,
          "right": 0.03942442413527031,
          "escaped": 0.039424425864468156
        },
        {
          "t": 300,
          "left": 1.855376725003874e-9,
          "right": 0.04585872219779326,
          "escaped": 0.045858724053169986
        },
        {
          "t": 350,
          "left": 1.9001137959723086e-9,
          "right": 0.05482858639552945,
          "escaped": 0.054828588295643244
        },
        {
          "t": 400,
          "left": 1.952748710749501e-9,
          "right": 0.060684028171511986,
          "escaped": 0.0606840301242607
        },
        {
          "t": 450,
          "left": 1.971814892405634e-9,
          "right": 0.069977690654687,
          "escaped": 0.06997769262650189
        },
        {
          "t": 500,
          "left": 2.0166491771023108e-9,
          "right": 0.07528881607605344,
          "escaped": 0.07528881809270262
        }
      ]
    },
    {
      "name": "barrierLeft48",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.0010345919923149256,
      "omega": 0.032165074107095196,
      "edgeWeight": 0.000042361342186263296,
      "resid": 1.5752235989084498e-16,
      "maxerr": 0.0000012940899571933784,
      "records": [
        {
          "t": 50,
          "left": 2.5642251298001625e-29,
          "right": 0.5289099369104322,
          "escaped": 0.5289099369104322
        },
        {
          "t": 100,
          "left": 2.5529614057022876e-12,
          "right": 0.9999816229139905,
          "escaped": 0.9999816229165435
        },
        {
          "t": 150,
          "left": 7.632740330485141e-7,
          "right": 0.999999313557797,
          "escaped": 1.00000007683183
        },
        {
          "t": 200,
          "left": 8.92830401472764e-7,
          "right": 0.9999994165705688,
          "escaped": 1.0000003094009702
        },
        {
          "t": 250,
          "left": 9.843358908880908e-7,
          "right": 0.999999625380055,
          "escaped": 1.000000609715946
        },
        {
          "t": 300,
          "left": 0.0000010355281391691796,
          "right": 0.9999997715030342,
          "escaped": 1.0000008070311734
        },
        {
          "t": 350,
          "left": 0.000001063158615217481,
          "right": 0.9999998572484179,
          "escaped": 1.000000920407033
        },
        {
          "t": 400,
          "left": 0.000001075972457572918,
          "right": 0.9999998990187935,
          "escaped": 1.000000974991251
        },
        {
          "t": 450,
          "left": 0.000001088000165741467,
          "right": 0.9999999292623419,
          "escaped": 1.0000010172625078
        },
        {
          "t": 500,
          "left": 0.0000010963628716764652,
          "right": 0.9999999504340847,
          "escaped": 1.0000010467969564
        }
      ]
    },
    {
      "name": "line",
      "h": 0.1,
      "growth": 1,
      "gap": 0.0010488619089702453,
      "omega": 0.03238613760500386,
      "edgeWeight": 0.00004324069612965648,
      "resid": 1.7151442428214976e-16,
      "maxerr": 0.0000013117746924251605,
      "records": [
        {
          "t": 50,
          "left": 0.2628443950788458,
          "right": 0.2679816174203834,
          "escaped": 0.5308260124992292
        },
        {
          "t": 100,
          "left": 0.4999912724804608,
          "right": 0.4999928862625936,
          "escaped": 0.9999841587430545
        },
        {
          "t": 150,
          "left": 0.5000002065142342,
          "right": 0.5000002204150237,
          "escaped": 1.0000004269292577
        },
        {
          "t": 200,
          "left": 0.5000003890317352,
          "right": 0.5000003897911574,
          "escaped": 1.0000007788228924
        },
        {
          "t": 250,
          "left": 0.500000465284018,
          "right": 0.500000465284108,
          "escaped": 1.0000009305681261
        },
        {
          "t": 300,
          "left": 0.5000005032888936,
          "right": 0.5000005033119422,
          "escaped": 1.0000010066008358
        },
        {
          "t": 350,
          "left": 0.5000005319651672,
          "right": 0.500000533232756,
          "escaped": 1.0000010651979232
        },
        {
          "t": 400,
          "left": 0.5000005400187643,
          "right": 0.5000005422775282,
          "escaped": 1.0000010822962926
        },
        {
          "t": 450,
          "left": 0.500000563253131,
          "right": 0.5000005632735771,
          "escaped": 1.0000011265267081
        },
        {
          "t": 500,
          "left": 0.5000005691364426,
          "right": 0.5000005691387955,
          "escaped": 1.000001138275238
        }
      ]
    },
    {
      "name": "power1",
      "h": 0.1,
      "growth": 1.0488069073063349,
      "gap": 0.0008081404054645067,
      "omega": 0.028427810423325022,
      "edgeWeight": 0.00006182815563004354,
      "resid": 2.61597821903315e-16,
      "maxerr": 0.0000012684281565089606,
      "records": [
        {
          "t": 50,
          "left": 0.03954071146784895,
          "right": 0.2688542966882156,
          "escaped": 0.3083950081560645
        },
        {
          "t": 100,
          "left": 0.05166429818912912,
          "right": 0.7582221289764233,
          "escaped": 0.8098864271655524
        },
        {
          "t": 150,
          "left": 0.05639917581968801,
          "right": 0.8666641780870955,
          "escaped": 0.9230633539067836
        },
        {
          "t": 200,
          "left": 0.05651782557141053,
          "right": 0.9361385159877256,
          "escaped": 0.9926563415591361
        },
        {
          "t": 250,
          "left": 0.05675823815502378,
          "right": 0.9403986374957144,
          "escaped": 0.9971568756507382
        },
        {
          "t": 300,
          "left": 0.0567829386976626,
          "right": 0.9424237005895523,
          "escaped": 0.9992066392872149
        },
        {
          "t": 350,
          "left": 0.056799512658706135,
          "right": 0.9429708517562438,
          "escaped": 0.9997703644149499
        },
        {
          "t": 400,
          "left": 0.05680005498212758,
          "right": 0.9431613082098302,
          "escaped": 0.9999613631919578
        },
        {
          "t": 450,
          "left": 0.056801086519345505,
          "right": 0.9431886950761622,
          "escaped": 0.9999897815955077
        },
        {
          "t": 500,
          "left": 0.05680116355208344,
          "right": 0.9431962054081042,
          "escaped": 0.9999973689601876
        }
      ]
    },
    {
      "name": "power2",
      "h": 0.1,
      "growth": 1.099995928813479,
      "gap": 0.001077495222321144,
      "omega": 0.032825222349911726,
      "edgeWeight": 0.000030254842406799474,
      "resid": 2.5297639162479253e-16,
      "maxerr": 0.0000019694393855740344,
      "records": [
        {
          "t": 50,
          "left": 0.0009841359558806569,
          "right": 0.3435809987825479,
          "escaped": 0.34456513473842854
        },
        {
          "t": 100,
          "left": 0.0019246943250259547,
          "right": 0.7915995741218802,
          "escaped": 0.7935242684469062
        },
        {
          "t": 150,
          "left": 0.0019613997704830033,
          "right": 0.8900752182494215,
          "escaped": 0.8920366180199045
        },
        {
          "t": 200,
          "left": 0.0020040606164070246,
          "right": 0.969013125630796,
          "escaped": 0.971017186247203
        },
        {
          "t": 250,
          "left": 0.002014660638393894,
          "right": 0.992319529449268,
          "escaped": 0.994334190087662
        },
        {
          "t": 300,
          "left": 0.002021710706633437,
          "right": 0.9942956335515771,
          "escaped": 0.9963173442582106
        },
        {
          "t": 350,
          "left": 0.0020238988577796478,
          "right": 0.9969481972524602,
          "escaped": 0.9989720961102398
        },
        {
          "t": 400,
          "left": 0.0020241066364812856,
          "right": 0.9977549366989493,
          "escaped": 0.9997790433354307
        },
        {
          "t": 450,
          "left": 0.0020243587193817876,
          "right": 0.9978519026421541,
          "escaped": 0.9998762613615358
        },
        {
          "t": 500,
          "left": 0.002024442001970047,
          "right": 0.9979478907423833,
          "escaped": 0.9999723327443534
        }
      ]
    },
    {
      "name": "power3",
      "h": 0.1,
      "growth": 1.1536833281484242,
      "gap": 0.0015944476400535702,
      "omega": 0.03993053518366076,
      "edgeWeight": 0.00003304769422657213,
      "resid": 2.8368061544790215e-16,
      "maxerr": 0.000002366465398084827,
      "records": [
        {
          "t": 50,
          "left": 0.0000193519668588446,
          "right": 0.4371000932403957,
          "escaped": 0.4371194452072546
        },
        {
          "t": 100,
          "left": 0.000054608063184868324,
          "right": 0.7120964215495429,
          "escaped": 0.7121510296127278
        },
        {
          "t": 150,
          "left": 0.00006181972591455085,
          "right": 0.9025865404000011,
          "escaped": 0.9026483601259156
        },
        {
          "t": 200,
          "left": 0.00006238700233763132,
          "right": 0.9781624884293211,
          "escaped": 0.9782248754316587
        },
        {
          "t": 250,
          "left": 0.00006302334686723655,
          "right": 0.986885843898339,
          "escaped": 0.9869488672452063
        },
        {
          "t": 300,
          "left": 0.00006349084055336011,
          "right": 0.9944927577121555,
          "escaped": 0.9945562485527089
        },
        {
          "t": 350,
          "left": 0.00006355476831225885,
          "right": 0.9984343984844154,
          "escaped": 0.9984979532527276
        },
        {
          "t": 400,
          "left": 0.00006357254970578021,
          "right": 0.9994283074649073,
          "escaped": 0.9994918800146131
        },
        {
          "t": 450,
          "left": 0.00006358944462142363,
          "right": 0.9996593045087273,
          "escaped": 0.9997228939533487
        },
        {
          "t": 500,
          "left": 0.00006359772054606382,
          "right": 0.9998398221306534,
          "escaped": 0.9999034198511995
        }
      ]
    },
    {
      "name": "random0",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.0457260526336376,
      "omega": 0.21383650912236105,
      "edgeWeight": 2.575202197440402e-9,
      "resid": 1.6396721953379143e-16,
      "maxerr": 0.00010730404402781168,
      "records": [
        {
          "t": 50,
          "left": 3.252255891299046e-7,
          "right": 6.345452791507744e-13,
          "escaped": 3.2522622367518374e-7
        },
        {
          "t": 100,
          "left": 6.253181704081007e-7,
          "right": 1.1756258543907283e-12,
          "escaped": 6.253193460339551e-7
        },
        {
          "t": 150,
          "left": 9.744610543283486e-7,
          "right": 1.5198859247618717e-12,
          "escaped": 9.744625742142734e-7
        },
        {
          "t": 200,
          "left": 0.0000012982135112802784,
          "right": 1.8228553200119243e-12,
          "escaped": 0.0000012982153341355984
        },
        {
          "t": 250,
          "left": 0.0000016168531461841774,
          "right": 2.055385798985772e-12,
          "escaped": 0.0000016168552015699762
        },
        {
          "t": 300,
          "left": 0.000001969258912233148,
          "right": 2.233705403372755e-12,
          "escaped": 0.0000019692611459385514
        },
        {
          "t": 350,
          "left": 0.0000022689079468208205,
          "right": 2.422493652374032e-12,
          "escaped": 0.0000022689103693144726
        },
        {
          "t": 400,
          "left": 0.00000262018678245561,
          "right": 2.5849967180414175e-12,
          "escaped": 0.0000026201893674523283
        },
        {
          "t": 450,
          "left": 0.0000029408923067280256,
          "right": 2.755356371012265e-12,
          "escaped": 0.0000029408950620843964
        },
        {
          "t": 500,
          "left": 0.0000032617307401374016,
          "right": 2.957968856110558e-12,
          "escaped": 0.000003261733698106258
        }
      ]
    },
    {
      "name": "random1",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.05350111514937439,
      "omega": 0.23130308071743097,
      "edgeWeight": 2.701481442820601e-11,
      "resid": 3.1662332305008114e-16,
      "maxerr": 0.0001306357911528,
      "records": [
        {
          "t": 50,
          "left": 6.248527368490734e-11,
          "right": 2.0379889090022042e-8,
          "escaped": 2.044237436370695e-8
        },
        {
          "t": 100,
          "left": 1.3696081415934422e-10,
          "right": 3.972237705838801e-8,
          "escaped": 3.985933787254735e-8
        },
        {
          "t": 150,
          "left": 1.9980647741002579e-10,
          "right": 6.160559066970562e-8,
          "escaped": 6.180539714711565e-8
        },
        {
          "t": 200,
          "left": 2.696920218386079e-10,
          "right": 8.236613456641022e-8,
          "escaped": 8.263582658824883e-8
        },
        {
          "t": 250,
          "left": 3.427309534537208e-10,
          "right": 1.0152503361495541e-7,
          "escaped": 1.0186776456840914e-7
        },
        {
          "t": 300,
          "left": 4.0831087201919617e-10,
          "right": 1.2314392068254805e-7,
          "escaped": 1.2355223155456725e-7
        },
        {
          "t": 350,
          "left": 4.755490329960617e-10,
          "right": 1.4430849810118772e-7,
          "escaped": 1.4478404713418378e-7
        },
        {
          "t": 400,
          "left": 5.496926309385736e-10,
          "right": 1.6339137811318312e-7,
          "escaped": 1.639410707441217e-7
        },
        {
          "t": 450,
          "left": 6.168054731259548e-10,
          "right": 1.846703040327034e-7,
          "escaped": 1.8528710950582937e-7
        },
        {
          "t": 500,
          "left": 6.82818181424317e-10,
          "right": 2.0619550466873341e-7,
          "escaped": 2.0687832285015774e-7
        }
      ]
    },
    {
      "name": "random2",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.04638384589579525,
      "omega": 0.2153690922481572,
      "edgeWeight": 0.00007913700279230854,
      "resid": 2.5766714025969466e-16,
      "maxerr": 0.00010982080619048595,
      "records": [
        {
          "t": 50,
          "left": 1.8376822975850078e-18,
          "right": 0.02171682849196695,
          "escaped": 0.021716828491966954
        },
        {
          "t": 100,
          "left": 7.144004963512084e-16,
          "right": 0.043030064831100556,
          "escaped": 0.04303006483110127
        },
        {
          "t": 150,
          "left": 1.674854091363909e-14,
          "right": 0.06227379378411894,
          "escaped": 0.06227379378413569
        },
        {
          "t": 200,
          "left": 2.542032411326229e-14,
          "right": 0.08087030576558472,
          "escaped": 0.08087030576561015
        },
        {
          "t": 250,
          "left": 4.7021971603203264e-14,
          "right": 0.10124697684450869,
          "escaped": 0.1012469768445557
        },
        {
          "t": 300,
          "left": 8.353476626601224e-14,
          "right": 0.11808390975025305,
          "escaped": 0.11808390975033659
        },
        {
          "t": 350,
          "left": 1.4200232325804778e-13,
          "right": 0.13781999542282555,
          "escaped": 0.13781999542296755
        },
        {
          "t": 400,
          "left": 2.2278159260092107e-13,
          "right": 0.15432895656470344,
          "escaped": 0.15432895656492623
        },
        {
          "t": 450,
          "left": 3.2033412184053873e-13,
          "right": 0.17262301277204717,
          "escaped": 0.1726230127723675
        },
        {
          "t": 500,
          "left": 4.5280192468423385e-13,
          "right": 0.18910049448829563,
          "escaped": 0.18910049448874844
        }
      ]
    },
    {
      "name": "random3",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.03139873396838844,
      "omega": 0.17719687911582538,
      "edgeWeight": 7.506439090393376e-10,
      "resid": 2.043167648395888e-16,
      "maxerr": 0.00007730825426333077,
      "records": [
        {
          "t": 50,
          "left": 5.039613782933125e-19,
          "right": 0.000004323784308001784,
          "escaped": 0.000004323784308002288
        },
        {
          "t": 100,
          "left": 1.3380353590062852e-18,
          "right": 0.000008425865828141655,
          "escaped": 0.000008425865828142994
        },
        {
          "t": 150,
          "left": 8.763041273528635e-18,
          "right": 0.000012444991804996991,
          "escaped": 0.000012444991805005755
        },
        {
          "t": 200,
          "left": 3.388336952691205e-17,
          "right": 0.000016700456758579723,
          "escaped": 0.000016700456758613607
        },
        {
          "t": 250,
          "left": 9.413381551936917e-17,
          "right": 0.00002119156525216734,
          "escaped": 0.000021191565252261472
        },
        {
          "t": 300,
          "left": 1.545118480928348e-16,
          "right": 0.000025695084580019272,
          "escaped": 0.000025695084580173784
        },
        {
          "t": 350,
          "left": 2.2788170601297343e-16,
          "right": 0.000029962189969600145,
          "escaped": 0.000029962189969828028
        },
        {
          "t": 400,
          "left": 2.797490959519901e-16,
          "right": 0.00003400059415710234,
          "escaped": 0.000034000594157382094
        },
        {
          "t": 450,
          "left": 3.0309231025030585e-16,
          "right": 0.00003809102692674946,
          "escaped": 0.00003809102692705255
        },
        {
          "t": 500,
          "left": 3.191891705068954e-16,
          "right": 0.00004245662842088848,
          "escaped": 0.00004245662842120767
        }
      ]
    },
    {
      "name": "random4",
      "h": 0.1,
      "growth": 1.9999999999999984,
      "gap": 0.05533780958664114,
      "omega": 0.23523989794811836,
      "edgeWeight": 0.000003962250738751087,
      "resid": 2.1586370239289916e-16,
      "maxerr": 0.00013788880575993367,
      "records": [
        {
          "t": 50,
          "left": 5.744769663601064e-16,
          "right": 0.002181921736809184,
          "escaped": 0.0021819217368097585
        },
        {
          "t": 100,
          "left": 1.3052962826397907e-15,
          "right": 0.00427468228681331,
          "escaped": 0.004274682286814616
        },
        {
          "t": 150,
          "left": 6.805869157687284e-15,
          "right": 0.006551787708491232,
          "escaped": 0.006551787708498038
        },
        {
          "t": 200,
          "left": 1.454417460052844e-14,
          "right": 0.008870576699101304,
          "escaped": 0.008870576699115848
        },
        {
          "t": 250,
          "left": 2.409453368797189e-14,
          "right": 0.010993649077440154,
          "escaped": 0.01099364907746425
        },
        {
          "t": 300,
          "left": 3.4589772231360885e-14,
          "right": 0.013078597353611244,
          "escaped": 0.013078597353645834
        },
        {
          "t": 350,
          "left": 4.3727057775949625e-14,
          "right": 0.015351179496805475,
          "escaped": 0.015351179496849202
        },
        {
          "t": 400,
          "left": 6.219318729105205e-14,
          "right": 0.017638204704837797,
          "escaped": 0.01763820470489999
        },
        {
          "t": 450,
          "left": 8.41453283309704e-14,
          "right": 0.019727127344747367,
          "escaped": 0.01972712734483151
        },
        {
          "t": 500,
          "left": 1.052154432459135e-13,
          "right": 0.021806316436525426,
          "escaped": 0.02180631643663064
        }
      ]
    },
    {
      "name": "refine0",
      "h": 0.05,
      "growth": 1.9999999999999984,
      "gap": 0.004053874377856533,
      "omega": 0.06367004301754894,
      "edgeWeight": 0.00016417869402848766,
      "resid": 1.5386658413412147e-16,
      "maxerr": 0.0000012706175267496178,
      "records": [
        {
          "t": 50,
          "left": 0.4998278280181908,
          "right": 2.8576511131571336e-29,
          "escaped": 0.4998278280181908
        },
        {
          "t": 100,
          "left": 0.9999103597259856,
          "right": 1.273384025944407e-11,
          "escaped": 0.9999103597387194
        },
        {
          "t": 150,
          "left": 0.99999348706864,
          "right": 0.0000029849623893844594,
          "escaped": 0.9999964720310294
        },
        {
          "t": 200,
          "left": 0.9999939331542211,
          "right": 0.000003468082042113056,
          "escaped": 0.9999974012362632
        },
        {
          "t": 250,
          "left": 0.9999947063530097,
          "right": 0.000003822014539931,
          "escaped": 0.9999985283675497
        },
        {
          "t": 300,
          "left": 0.9999953702850218,
          "right": 0.000004018253422997611,
          "escaped": 0.9999993885384448
        },
        {
          "t": 350,
          "left": 0.9999956714339278,
          "right": 0.000004126420204469116,
          "escaped": 0.9999997978541322
        },
        {
          "t": 400,
          "left": 0.9999958278172026,
          "right": 0.0000041771365185610805,
          "escaped": 1.0000000049537212
        },
        {
          "t": 450,
          "left": 0.9999959578861205,
          "right": 0.000004223904077092781,
          "escaped": 1.0000001817901978
        },
        {
          "t": 500,
          "left": 0.9999960584436467,
          "right": 0.000004256016277850854,
          "escaped": 1.0000003144599248
        }
      ]
    },
    {
      "name": "refine24",
      "h": 0.05,
      "growth": 1.9999999999999984,
      "gap": 0.0010206113438792114,
      "omega": 0.031947008371351636,
      "edgeWeight": 8.257080849747084e-17,
      "resid": 1.2569345975892546e-16,
      "maxerr": 6.374328123115447e-7,
      "records": [
        {
          "t": 50,
          "left": 7.098510170215042e-15,
          "right": 7.28464277498987e-15,
          "escaped": 1.4383152945204912e-14
        },
        {
          "t": 100,
          "left": 1.4331640473734783e-14,
          "right": 1.4423695420974386e-14,
          "escaped": 2.875533589470917e-14
        },
        {
          "t": 150,
          "left": 2.1522868187728714e-14,
          "right": 2.2194385482201986e-14,
          "escaped": 4.37172536699307e-14
        },
        {
          "t": 200,
          "left": 2.9244858869642546e-14,
          "right": 2.8850092591273514e-14,
          "escaped": 5.809495146091606e-14
        },
        {
          "t": 250,
          "left": 3.5948385213198995e-14,
          "right": 3.710479108658393e-14,
          "escaped": 7.305317629978293e-14
        },
        {
          "t": 300,
          "left": 4.4155311830791926e-14,
          "right": 4.3280380840238344e-14,
          "escaped": 8.743569267103028e-14
        },
        {
          "t": 350,
          "left": 5.037784382797582e-14,
          "right": 5.200546955555254e-14,
          "escaped": 1.0238331338352836e-13
        },
        {
          "t": 400,
          "left": 5.905639370848628e-14,
          "right": 5.771736353213081e-14,
          "escaped": 1.167737572406171e-13
        },
        {
          "t": 450,
          "left": 6.481442134254828e-14,
          "right": 6.689870864151117e-14,
          "escaped": 1.3171312998405944e-13
        },
        {
          "t": 500,
          "left": 7.394839687446978e-14,
          "right": 7.216451020442264e-14,
          "escaped": 1.461129070788924e-13
        }
      ]
    },
    {
      "name": "refine48",
      "h": 0.05,
      "growth": 1.9999999999999984,
      "gap": 0.0010345919923149256,
      "omega": 0.032165074107095196,
      "edgeWeight": 0.000042361342186263296,
      "resid": 1.5752235989084498e-16,
      "maxerr": 3.235237000520641e-7,
      "records": [
        {
          "t": 50,
          "left": 2.564199713065046e-29,
          "right": 0.5289108379493695,
          "escaped": 0.5289108379493695
        },
        {
          "t": 100,
          "left": 2.2772215174867673e-12,
          "right": 0.9999804645773085,
          "escaped": 0.9999804645795857
        },
        {
          "t": 150,
          "left": 7.596977710607643e-7,
          "right": 0.9999983471696984,
          "escaped": 0.9999991068674694
        },
        {
          "t": 200,
          "left": 8.907174213992441e-7,
          "right": 0.9999984513349224,
          "escaped": 0.9999993420523438
        },
        {
          "t": 250,
          "left": 9.825924665387408e-7,
          "right": 0.9999986578549938,
          "escaped": 0.9999996404474603
        },
        {
          "t": 300,
          "left": 0.0000010333166712849306,
          "right": 0.9999988040701725,
          "escaped": 0.9999998373868438
        },
        {
          "t": 350,
          "left": 0.0000010611030786072841,
          "right": 0.9999988902819799,
          "escaped": 0.9999999513850585
        },
        {
          "t": 400,
          "left": 0.0000010736379570727808,
          "right": 0.9999989268968918,
          "escaped": 1.0000000005348488
        },
        {
          "t": 450,
          "left": 0.000001085391972355256,
          "right": 0.9999989621659084,
          "escaped": 1.0000000475578807
        },
        {
          "t": 500,
          "left": 0.0000010939416642922822,
          "right": 0.9999989826151325,
          "escaped": 1.000000076556797
        }
      ]
    }
  ]
}
```
