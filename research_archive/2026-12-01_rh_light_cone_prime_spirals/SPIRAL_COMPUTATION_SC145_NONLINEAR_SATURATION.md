# SC145 — nonlinear saturation and winding-energy ledger in the neutral compact gauge loop
2026-12-07. Scoped exact identity CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; numerical observations finite and not independently audited; P1/G1 OPEN. No new fundamental physical law or arithmetic spectrum established.

## Continuity
AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, main computation b5cf0ec0, board through M146, SC144 commit 09fbb3f6284fc97cdf32e3a17cb7ca199aab438c fetched. Prior conversation retrieval recovered 1 Dec golden tunnel and prime phase controls, 30 Nov prime power energy and 5 Dec material-dependent rotor log clock summaries; full raw historical receipts and native CI not retrieved. Distinct from manager M146 breathing. User-directed independent physics lane; no native queue, old archive, workflow, gate or schedule edits.

## Derivation
SC144 neutral equations d'=-Me, e'=sin d, M=3I-adjacency on N=12 periodic sites, J=1 in dimensionless units. H/N=E=mean[e_i²+(e_i-e_{i+1})²]/2+mean(1-cos d_i); conservation follows by differentiation and symmetry M. Define u=mean(e), Q=mean[(e_i-u)²+(e_i-e_{i+1})²]/2, V=mean(1-cos d_i). Since M1=1, unwrapped mean rotation angle theta=-mean(d) satisfies theta'=u. Therefore the exact finite-window identity, over any interval of length T, is E=Omega²/2+Var_T(u)/2+average_T(Q+V), where Omega=(theta(end)-theta(start))/T. All terms other than signed Omega are nonnegative. The loss of squared collective winding rate is exactly measured by transverse kinetic storage, potential and temporal drift variance. This is independent of phase preparation, but their values are not. In physical units with dimensionful capacitance/inertia and coupling the unit of time must be calibrated; 1 is a nondimensional choice, not a fundamental constant. Prediction: measure mean unwrapped rotation, local momenta, neighbor momentum differences, and potential in a conservative ring; the measured squared mean rotation is bounded by 2E and the residual must close the ledger. Energy redistribution does not enforce any universal log frequency. This identity is conventional Hamiltonian energy accounting, not RH.

An exact invariant staggered orbit also excludes universal recurrence for *all* initial conditions: d_i=(-1)^i x, e_i=(-1)^i q, N even. M on this mode is 5; x'=-5q, q'=sin x, x''=-5sin x; E=5q²/2+1-cos x. For 0<E<2 the libration period is 4 K(E/2)/sqrt(5), K parameter convention, obtained by separating energy with sin(x/2)=sqrt(E/2) sin a. It increases strictly with E and diverges at E=2. For E>2 rotation period is 2 K(2/E)/sqrt(5E/2), strictly decreasing in E, by separating the same first integral. Thus nonlinear autonomous recurrence scales can vary continuously even with fixed material coefficients. This is an invariant subspace, not a theorem about generic saturation.

## Executed numerical experiment
36 velocity-Verlet runs at E=3,5,8; six initial spatial profiles (golden, sqrt2, three seeded phase-scrambled, inverse-square modal magnitude) and two step sizes .01,.005, equal initial energy at each E and RMS displacement .02. Two consecutive 102.4 time-unit windows sampled at .1. Local cos(d[0]) Hann-window periodogram (DC removed, positive frequencies excluding Nyquist); omega is the largest finite-window bin, not an eigenfrequency; bin width 2pi/102.4. Temporal average coherence = mean over sample times of abs(mean_i exp(i d_i)); Q is transverse kinetic storage. Initial e uniform adjusted for exact E. Assertions enforce relative energy and trapezoidal winding ledger tolerance .001, not pointwise agreement of chaotic trajectories. Max fine sampled relative energy error 0.000011152290331883918; max ledger residual (both resolutions) 0.00016357845601966403. Full receipts below. The high energy near-uniform control and unstable cases are compared on matched energies across phases, not across E. Finite observation, fixed lattice, chosen coupling, no independent integrator, no thermodynamic limit, no laboratory test or exact prime comparison. No claim that late trajectories converge under timestep refinement; see differences. No new fundamental discovery. Next: investigate a different mechanism, e.g. conservative chaotic recurrence geometry with independently specified boundary topology, rather than more sweeps of this compact ring.

## Reproduction
Executed JavaScript tool sandbox:
~~~javascript
function experiment(){
 const N=12,tw=2*Math.PI,phi=(1+Math.sqrt(5))/2,dt=.1,L=1024;
 const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
 let seed=145;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const phases=Array.from({length:3},()=>Array.from({length:5},()=>tw*rand()));
 const profiles=[["golden",Array.from({length:5},(_,k)=>tw*k/phi),0],["sqrt2",Array.from({length:5},(_,k)=>tw*k/Math.sqrt(2)),0],...phases.map((a,i)=>["random"+i,a,0]),["power",Array(5).fill(0),2]];
 function fftPower(x){
  const n=x.length,a=x.map((v,i)=>(v-mean(x))*(.5-.5*Math.cos(tw*i/(n-1)))),b=Array(n).fill(0);
  for(let i=1,j=0;i<n;i++){let bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j)[a[i],a[j]]=[a[j],a[i]]}
  for(let len=2;len<=n;len*=2)for(let i=0;i<n;i+=len)for(let j=0;j<len/2;j++){let c=Math.cos(-tw*j/len),s=Math.sin(-tw*j/len),k=i+j,l=k+len/2,r=a[l]*c-b[l]*s,t=a[l]*s+b[l]*c;a[l]=a[k]-r;b[l]=b[k]-t;a[k]+=r;b[k]+=t}
  const p=a.slice(1,n/2).map((v,i)=>v*v+b[i+1]*b[i+1]),sum=p.reduce((s,v)=>s+v,0),m=p.indexOf(Math.max(...p));
  return {omega:tw*(m+1)/(n*dt),fraction:p[m]/sum,entropy:-p.reduce((s,v)=>v>0?s+(v/sum)*Math.log(v/sum):s,0)/Math.log(p.length)};
 }
 function run(E,profile,h,eps=.02){
  const [name,ph,pow]=profile;let v=Array.from({length:N},(_,i)=>ph.reduce((s,x,k)=>s+Math.cos(tw*(k+1)*i/N+x)/(k+1)**pow,0));const vm=mean(v);v=v.map(x=>x-vm);const vn=Math.sqrt(mean(v.map(x=>x*x)));
  let d=v.map(x=>eps*x/vn),e=d.map(()=>Math.sqrt(2*(E-mean(d.map(x=>1-Math.cos(x))))));
  const M=a=>a.map((v,i)=>3*v-a[(i+N-1)%N]-a[(i+1)%N]);
  function obs(){let u=mean(e),V=mean(d.map(x=>1-Math.cos(x))),Q=mean(e.map((v,i)=>(v-u)**2+(v-e[(i+1)%N])**2))/2;return {u,V,Q,H:u*u/2+V+Q,coh:Math.hypot(mean(d.map(Math.cos)),mean(d.map(Math.sin))),signal:Math.cos(d[0]),angle:-mean(d)}}
  let o=obs(),maxerr=0,first=o,windows=[],ratio=Math.round(dt/h);if(Math.abs(ratio*h-dt)>1e-12)throw Error("grid");
  for(let w=0;w<2;w++){let start=o,us=[],vs=[],qs=[],cs=[],sig=[],last=o, U=0,V=0,Q=0,U2=0;
   for(let j=0;j<L;j++){sig.push(o.signal);cs.push(o.coh);last=o;
    for(let k=0;k<ratio;k++){for(let i=0;i<N;i++)e[i]+=.5*h*Math.sin(d[i]);let me=M(e);for(let i=0;i<N;i++)d[i]-=h*me[i];for(let i=0;i<N;i++)e[i]+=.5*h*Math.sin(d[i]);}
    o=obs();maxerr=Math.max(maxerr,Math.abs(o.H/E-1));U+=(last.u+o.u)/2;U2+=(last.u**2+o.u**2)/2;V+=(last.V+o.V)/2;Q+=(last.Q+o.Q)/2;
   }
   U/=L;U2/=L;V/=L;Q/=L;let drift=(o.angle-start.angle)/(L*dt),ledger=Math.abs(E-(drift*drift/2+(U2-U*U)/2+V+Q));
   windows.push({drift,meanU:U,V,Q,variance:U2-U*U,ledger,coherence:mean(cs),...fftPower(sig)});
  }
  if(maxerr>0.001||windows.some(x=>x.ledger>.001||Math.abs(x.drift-x.meanU)>.001))throw Error(JSON.stringify({E,name,h,maxerr,windows}));
  return {E,name,h,maxerr,windows};
 }
 const rows=[];for(const E of [3,5,8])for(const p of profiles)for(const h of [.01,.005])rows.push(run(E,p,h));
 let maxerr=Math.max(...rows.filter(r=>r.h===.005).map(r=>r.maxerr)), maxledger=Math.max(...rows.flatMap(r=>r.windows.map(w=>w.ledger)));
 const summary=[3,5,8].map(E=>({E, fine:rows.filter(r=>r.E===E&&r.h===.005).map(r=>({name:r.name,windows:r.windows.map(w=>[w.drift,w.Q,w.coherence,w.omega,w.fraction,w.entropy])})), refinement:rows.filter(r=>r.E===E&&r.h===.01).map(r=>{let b=rows.find(s=>s.E===E&&s.name===r.name&&s.h===.005);return {name:r.name,lateDriftDiff:Math.abs(r.windows[1].drift-b.windows[1].drift),lateQDiff:Math.abs(r.windows[1].Q-b.windows[1].Q)}})}));
 return {N,dt,L,eps:.02,phases,maxerr,maxledger,rows,summary};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Actual output
~~~json
{
  "N": 12,
  "dt": 0.1,
  "L": 1024,
  "eps": 0.02,
  "phases": [
    [
      1.8363430572763864,
      2.7056203775716883,
      0.6423504494574112,
      0.22141916567129158,
      0.1362492849296091
    ],
    [
      0.2505936289047888,
      5.303609138048787,
      3.0298466276735616,
      1.7057116937614683,
      5.72919127247579
    ],
    [
      3.687881078912601,
      0.22198627464222798,
      1.625513055886291,
      5.6465184305115095,
      0.7170230254699308
    ]
  ],
  "maxerr": 0.000011152290331883918,
  "maxledger": 0.00016357845601966403,
  "rows": [
    {
      "E": 3,
      "name": "golden",
      "h": 0.01,
      "maxerr": 0.000033187628578179584,
      "windows": [
        {
          "drift": 1.5253099347367123,
          "meanU": 1.5253112057490827,
          "V": 0.9765098866597679,
          "Q": 0.8370072961177882,
          "variance": 0.04647841153134813,
          "ledger": 0.00004158704648693501,
          "coherence": 0.28052923924636725,
          "omega": 4.724660826687774,
          "fraction": 0.07027840059004525,
          "entropy": 0.6261335252462797
        },
        {
          "drift": 1.37091192882458,
          "meanU": 1.3709131098753602,
          "V": 0.8671725763736927,
          "Q": 1.1789231869189136,
          "variance": 0.028493535500371703,
          "ledger": 0.000042289339557299854,
          "coherence": 0.25891918295210264,
          "omega": 4.847379289718626,
          "fraction": 0.1924487255950107,
          "entropy": 0.5258565848886303
        }
      ]
    },
    {
      "E": 3,
      "name": "golden",
      "h": 0.005,
      "maxerr": 0.000008136959041005198,
      "windows": [
        {
          "drift": 1.5474629745499873,
          "meanU": 1.5474638763411732,
          "V": 1.008233728441654,
          "Q": 0.7779852079815377,
          "variance": 0.032939456513268794,
          "ledger": 0.000009493481373468171,
          "coherence": 0.28307794112381857,
          "omega": 2.331650797586174,
          "fraction": 0.18540044614869275,
          "entropy": 0.5816085459428217
        },
        {
          "drift": 1.3773790820399012,
          "meanU": 1.3773799869289072,
          "V": 0.9009780142648149,
          "Q": 1.1397211515263521,
          "variance": 0.0214481648182705,
          "ledger": 0.000009816020842823292,
          "coherence": 0.24881996414561322,
          "omega": 2.5770877236478773,
          "fraction": 0.15667448410924115,
          "entropy": 0.5772060142244486
        }
      ]
    },
    {
      "E": 3,
      "name": "sqrt2",
      "h": 0.01,
      "maxerr": 0.000036390106469719186,
      "windows": [
        {
          "drift": 1.1800995001397014,
          "meanU": 1.1800997967381153,
          "V": 1.0697168425797972,
          "Q": 1.167287720881491,
          "variance": 0.13344317948383577,
          "ledger": 0.00004356831819229967,
          "coherence": 0.3289079801463915,
          "omega": 0.18407769454627693,
          "fraction": 0.07479459755154144,
          "entropy": 0.6376696117941747
        },
        {
          "drift": 0.9927084536409706,
          "meanU": 0.9927099187938531,
          "V": 0.9550002461785647,
          "Q": 1.541993405753213,
          "variance": 0.020626442643102205,
          "ledger": 0.000041910218452123615,
          "coherence": 0.26408556269616246,
          "omega": 3.620194659410113,
          "fraction": 0.09360753801492994,
          "entropy": 0.5943213642707632
        }
      ]
    },
    {
      "E": 3,
      "name": "sqrt2",
      "h": 0.005,
      "maxerr": 0.000008801935262203742,
      "windows": [
        {
          "drift": 1.5443569658012586,
          "meanU": 1.544355162810909,
          "V": 1.0352775707650594,
          "Q": 0.7547946522381346,
          "variance": 0.03484471135046219,
          "ledger": 0.000013797587860242544,
          "coherence": 0.3072574293102428,
          "omega": 2.331650797586174,
          "fraction": 0.10015042826282401,
          "entropy": 0.5862701923452238
        },
        {
          "drift": 1.3876949009883839,
          "meanU": 1.3876999765381877,
          "V": 0.9383779491882446,
          "Q": 1.0841790904920132,
          "variance": 0.029196527823169394,
          "ledger": 0.000003872706422658467,
          "coherence": 0.28906992996580216,
          "omega": 4.049709280018092,
          "fraction": 0.07469028814104972,
          "entropy": 0.639492556826888
        }
      ]
    },
    {
      "E": 3,
      "name": "random0",
      "h": 0.01,
      "maxerr": 0.00003475581794432081,
      "windows": [
        {
          "drift": 1.1494374795929623,
          "meanU": 1.1494376064312823,
          "V": 1.1031945560330636,
          "Q": 1.1976403961537947,
          "variance": 0.0772109960493168,
          "ledger": 0.00004370995802727151,
          "coherence": 0.2960868518777746,
          "omega": 3.865631585471816,
          "fraction": 0.05943060648896829,
          "entropy": 0.6693538412624591
        },
        {
          "drift": 1.1931117850434787,
          "meanU": 1.1931076956494846,
          "V": 0.9873791823244334,
          "Q": 1.2867171667784247,
          "variance": 0.02838815766875946,
          "ledger": 0.000048293742056060296,
          "coherence": 0.24991366987118474,
          "omega": 4.233786974564369,
          "fraction": 0.4242323720278204,
          "entropy": 0.33612845695214955
        }
      ]
    },
    {
      "E": 3,
      "name": "random0",
      "h": 0.005,
      "maxerr": 0.000009721691256237008,
      "windows": [
        {
          "drift": 1.293915355234651,
          "meanU": 1.2939167304444947,
          "V": 1.0686700099210014,
          "Q": 1.0672723199111886,
          "variance": 0.05391682315008284,
          "ledger": 0.000009214663237777643,
          "coherence": 0.31853318274772846,
          "omega": 2.3930100291016,
          "fraction": 0.07045330684822648,
          "entropy": 0.6507826838873751
        },
        {
          "drift": 1.0814196497353892,
          "meanU": 1.081415138672401,
          "V": 0.9948205116020591,
          "Q": 1.412871199391347,
          "variance": 0.015179616059920908,
          "ledger": 0.000015748440272300712,
          "coherence": 0.24950232643433665,
          "omega": 2.8225246497095795,
          "fraction": 0.09052793538573493,
          "entropy": 0.61803456865488
        }
      ]
    },
    {
      "E": 3,
      "name": "random1",
      "h": 0.01,
      "maxerr": 0.000035031294387755096,
      "windows": [
        {
          "drift": 1.3258110017089582,
          "meanU": 1.325814581696702,
          "V": 1.0383580235854606,
          "Q": 1.0587946463879327,
          "variance": 0.04799833996365166,
          "ledger": 0.000039246081474431094,
          "coherence": 0.30748628508871084,
          "omega": 4.479223900626072,
          "fraction": 0.0945251133905334,
          "entropy": 0.6121880510129026
        },
        {
          "drift": 1.1967626836779228,
          "meanU": 1.1967584071404525,
          "V": 0.9629799850639531,
          "Q": 1.307097335493573,
          "variance": 0.027701764832761766,
          "ledger": 0.000048663495899159415,
          "coherence": 0.23901480299535624,
          "omega": 2.2089323345553233,
          "fraction": 0.08859963536010261,
          "entropy": 0.60252386226989
        }
      ]
    },
    {
      "E": 3,
      "name": "random1",
      "h": 0.005,
      "maxerr": 0.000009281952756845513,
      "windows": [
        {
          "drift": 1.3393727325022609,
          "meanU": 1.3393735598715093,
          "V": 1.0241807590089007,
          "Q": 1.057932310397597,
          "variance": 0.041874337184571786,
          "ledger": 0.000009896284069998984,
          "coherence": 0.303197795627731,
          "omega": 2.4543692606170255,
          "fraction": 0.09604933712513275,
          "entropy": 0.570046060241605
        },
        {
          "drift": 1.5000055262189198,
          "meanU": 1.5000045864270048,
          "V": 0.9372305418112753,
          "Q": 0.922910091248424,
          "variance": 0.029727013143347136,
          "ledger": 0.000012428975022515942,
          "coherence": 0.2712537305858212,
          "omega": 4.7860200582032,
          "fraction": 0.14474151187951956,
          "entropy": 0.5783067104063561
        }
      ]
    },
    {
      "E": 3,
      "name": "random2",
      "h": 0.01,
      "maxerr": 0.000038562671069719556,
      "windows": [
        {
          "drift": 1.2797112088271407,
          "meanU": 1.2797093185072859,
          "V": 0.9980358088890304,
          "Q": 1.1458091195221132,
          "variance": 0.07474148404260128,
          "ledger": 0.000046059431355160996,
          "coherence": 0.2952067897257814,
          "omega": 3.8042723539563896,
          "fraction": 0.066804683282576,
          "entropy": 0.6475574704567784
        },
        {
          "drift": 0.8970243212318887,
          "meanU": 0.8970256282331772,
          "V": 1.0206079526883394,
          "Q": 1.5643544924359836,
          "variance": 0.025507851610229504,
          "ledger": 0.000042687370203076114,
          "coherence": 0.25437683827737356,
          "omega": 4.601942363656923,
          "fraction": 0.16358614087873471,
          "entropy": 0.5009556086840531
        }
      ]
    },
    {
      "E": 3,
      "name": "random2",
      "h": 0.005,
      "maxerr": 0.000009273868022185994,
      "windows": [
        {
          "drift": 1.4394793730588136,
          "meanU": 1.4394802561654945,
          "V": 0.9618375923306747,
          "Q": 0.9828474930276434,
          "variance": 0.03854815506022158,
          "ledger": 0.00000959561932667441,
          "coherence": 0.30123865348567014,
          "omega": 3.190680038802134,
          "fraction": 0.08834127499690932,
          "entropy": 0.619172478152968
        },
        {
          "drift": 1.268532089372741,
          "meanU": 1.268533597415128,
          "V": 0.9999977033395118,
          "Q": 1.1798975122467639,
          "variance": 0.031053935878336825,
          "ledger": 0.000009014409629859443,
          "coherence": 0.25238971994383785,
          "omega": 3.6815538909255383,
          "fraction": 0.22452000308139797,
          "entropy": 0.42255561921512597
        }
      ]
    },
    {
      "E": 3,
      "name": "power",
      "h": 0.01,
      "maxerr": 0.00004247565412773824,
      "windows": [
        {
          "drift": 1.0809530679272281,
          "meanU": 1.0809522017196456,
          "V": 1.0530045430627564,
          "Q": 1.2875412671043438,
          "variance": 0.15053815042405772,
          "ledger": 0.00004465290977240244,
          "coherence": 0.4369732697806681,
          "omega": 2.3930100291016,
          "fraction": 0.07186362811225712,
          "entropy": 0.6202716043118996
        },
        {
          "drift": 0.9556281700443118,
          "meanU": 0.9556304548589616,
          "V": 1.0695389207859594,
          "Q": 1.4606888514346659,
          "variance": 0.02640214416605602,
          "ledger": 0.000041443994773349146,
          "coherence": 0.2871513405299321,
          "omega": 2.086213871524472,
          "fraction": 0.14057054476520178,
          "entropy": 0.5912359129103119
        }
      ]
    },
    {
      "E": 3,
      "name": "power",
      "h": 0.005,
      "maxerr": 0.000011152290331883918,
      "windows": [
        {
          "drift": 1.0385775127716945,
          "meanU": 1.0385775430983488,
          "V": 0.9934452260732304,
          "Q": 1.389176587140528,
          "variance": 0.15613498844752383,
          "ledger": 0.000010932455039913691,
          "coherence": 0.4144995645785755,
          "omega": 2.945243112740431,
          "fraction": 0.08536499701704513,
          "entropy": 0.618295356549505
        },
        {
          "drift": 1.1498194317655748,
          "meanU": 1.1498194751499182,
          "V": 0.9719567461192303,
          "Q": 1.331249454118502,
          "variance": 0.07152456997391354,
          "ledger": 0.000010848057543810796,
          "coherence": 0.24442075159376042,
          "omega": 0.3067961575771282,
          "fraction": 0.19516514587562328,
          "entropy": 0.5263636501535549
        }
      ]
    },
    {
      "E": 5,
      "name": "golden",
      "h": 0.01,
      "maxerr": 0.000029114592690060448,
      "windows": [
        {
          "drift": 2.596893365864336,
          "meanU": 2.5968938962440467,
          "V": 1.0584862579875471,
          "Q": 0.5591237006336518,
          "variance": 0.021076790603833828,
          "ledger": 0.00007593075821610284,
          "coherence": 0.32776669870404834,
          "omega": 2.945243112740431,
          "fraction": 0.2559746868835291,
          "entropy": 0.40756639091924535
        },
        {
          "drift": 2.471054935486289,
          "meanU": 2.4710495604101936,
          "V": 1.0540721038631653,
          "Q": 0.8843097664264601,
          "variance": 0.01730365324173544,
          "ledger": 0.00008994400606709974,
          "coherence": 0.27262490096819686,
          "omega": 2.515728492132451,
          "fraction": 0.10268363310313665,
          "entropy": 0.5763308216933131
        }
      ]
    },
    {
      "E": 5,
      "name": "golden",
      "h": 0.005,
      "maxerr": 0.000007965294380740673,
      "windows": [
        {
          "drift": 2.5904417231901764,
          "meanU": 2.5904409902599927,
          "V": 1.0770273739739271,
          "Q": 0.5584100851394842,
          "variance": 0.018779201722538552,
          "ledger": 0.00002122059692588607,
          "coherence": 0.3368508305228856,
          "omega": 0.06135923151542565,
          "fraction": 0.2532317906204947,
          "entropy": 0.5141074161679401
        },
        {
          "drift": 2.4733114868572024,
          "meanU": 2.473309190797302,
          "V": 1.1365484056093311,
          "Q": 0.794797862832533,
          "variance": 0.020087612698254098,
          "ledger": 0.00002493030088324133,
          "coherence": 0.28871031708356565,
          "omega": 4.233786974564369,
          "fraction": 0.06905878577598927,
          "entropy": 0.6301238611295381
        }
      ]
    },
    {
      "E": 5,
      "name": "sqrt2",
      "h": 0.01,
      "maxerr": 0.000035831139329811634,
      "windows": [
        {
          "drift": 2.541926753071825,
          "meanU": 2.5419294029311663,
          "V": 1.0744557584309373,
          "Q": 0.6816125473104722,
          "variance": 0.026612856316782896,
          "ledger": 0.00007054289093577637,
          "coherence": 0.3520444442293635,
          "omega": 3.5588354278946874,
          "fraction": 0.09076220566380505,
          "entropy": 0.5958951015570694
        },
        {
          "drift": 2.185801112350743,
          "meanU": 2.1858000856177537,
          "V": 1.053878242955662,
          "Q": 1.5447755864328596,
          "variance": 0.025123726528862633,
          "ledger": 0.00007894402982522308,
          "coherence": 0.2473976428234018,
          "omega": 4.601942363656923,
          "fraction": 0.13020545820047577,
          "entropy": 0.5778648453833644
        }
      ]
    },
    {
      "E": 5,
      "name": "sqrt2",
      "h": 0.005,
      "maxerr": 0.000007894524093554622,
      "windows": [
        {
          "drift": 2.5469828980960845,
          "meanU": 2.5469791976952196,
          "V": 1.045603672483764,
          "Q": 0.6986851583513723,
          "variance": 0.024357806658521497,
          "ledger": 0.00002867576136189598,
          "coherence": 0.341075461331103,
          "omega": 4.049709280018092,
          "fraction": 0.19787693410623336,
          "entropy": 0.5503593022008205
        },
        {
          "drift": 2.518550184361155,
          "meanU": 2.518555742269002,
          "V": 0.9913974174954755,
          "Q": 0.8271595513000729,
          "variance": 0.019801510451352478,
          "ledger": 0.0000052395940288718634,
          "coherence": 0.25905043197098215,
          "omega": 4.847379289718626,
          "fraction": 0.10388681491671949,
          "entropy": 0.5931170612393741
        }
      ]
    },
    {
      "E": 5,
      "name": "random0",
      "h": 0.01,
      "maxerr": 0.00003289942623929676,
      "windows": [
        {
          "drift": 2.558741524183526,
          "meanU": 2.5587411041798513,
          "V": 1.1261858745251936,
          "Q": 0.5889352422536326,
          "variance": 0.022756539112441132,
          "ledger": 0.00007848012556355144,
          "coherence": 0.3506494647272649,
          "omega": 2.4543692606170255,
          "fraction": 0.12824938570142047,
          "entropy": 0.5677232541014192
        },
        {
          "drift": 2.523960972341151,
          "meanU": 2.523962264108937,
          "V": 1.0772902509573863,
          "Q": 0.7276909671271072,
          "variance": 0.019806636491007445,
          "ledger": 0.00007403128064087383,
          "coherence": 0.2857119353606405,
          "omega": 2.1475731030398975,
          "fraction": 0.10679885754346183,
          "entropy": 0.5657259596606695
        }
      ]
    },
    {
      "E": 5,
      "name": "random0",
      "h": 0.005,
      "maxerr": 0.00000852445481713815,
      "windows": [
        {
          "drift": 2.571730310784867,
          "meanU": 2.5717316059099113,
          "V": 1.0806765223861825,
          "Q": 0.6016218088454496,
          "variance": 0.02163862191523691,
          "ledger": 0.000016037894064346858,
          "coherence": 0.35319270889446386,
          "omega": 2.024854640009046,
          "fraction": 0.05870716935870748,
          "entropy": 0.6266264685500846
        },
        {
          "drift": 2.5376389134951496,
          "meanU": 2.537637678274689,
          "V": 0.9860032168679902,
          "Q": 0.7876858370675748,
          "variance": 0.01305520498368029,
          "ledger": 0.000022284069826739028,
          "coherence": 0.2619874017147774,
          "omega": 2.945243112740431,
          "fraction": 0.20404236435524456,
          "entropy": 0.4158998881342052
        }
      ]
    },
    {
      "E": 5,
      "name": "random1",
      "h": 0.01,
      "maxerr": 0.00003553189987415273,
      "windows": [
        {
          "drift": 2.5414996565128445,
          "meanU": 2.541500544370588,
          "V": 1.0957802903979235,
          "Q": 0.6612363417376427,
          "variance": 0.026896366001712302,
          "ledger": 0.00007506716387517542,
          "coherence": 0.3471502550667339,
          "omega": 5.2768939103266055,
          "fraction": 0.18941383925941208,
          "entropy": 0.5006821341039287
        },
        {
          "drift": 2.4207313920769273,
          "meanU": 2.42072772015164,
          "V": 1.0009736004520238,
          "Q": 1.0556918245264222,
          "variance": 0.026899805250921283,
          "ledger": 0.00008556389725633551,
          "coherence": 0.26295816854558046,
          "omega": 4.172427743048944,
          "fraction": 0.1616529191395686,
          "entropy": 0.5676642137384433
        }
      ]
    },
    {
      "E": 5,
      "name": "random1",
      "h": 0.005,
      "maxerr": 0.000009793664077273334,
      "windows": [
        {
          "drift": 2.4581589527436956,
          "meanU": 2.4581583987723667,
          "V": 1.0738690522334997,
          "Q": 0.8816441766040818,
          "variance": 0.04646934881040021,
          "ledger": 0.000020621719772684344,
          "coherence": 0.3450648618245146,
          "omega": 5.2768939103266055,
          "fraction": 0.07182023041735437,
          "entropy": 0.6146832376077491
        },
        {
          "drift": 2.380773416128784,
          "meanU": 2.380773979620569,
          "V": 0.988858305256154,
          "Q": 1.1619153034987715,
          "variance": 0.030406253298357555,
          "ledger": 0.000017764876863779477,
          "coherence": 0.24817123263311286,
          "omega": 4.663301595172348,
          "fraction": 0.26948998265423013,
          "entropy": 0.4349247834002824
        }
      ]
    },
    {
      "E": 5,
      "name": "random2",
      "h": 0.01,
      "maxerr": 0.000039554951140940986,
      "windows": [
        {
          "drift": 2.4786329826493656,
          "meanU": 2.4786293460225868,
          "V": 1.113082049692085,
          "Q": 0.7996676302326877,
          "variance": 0.031052174385978404,
          "ledger": 0.00008649845640729126,
          "coherence": 0.3500687867750784,
          "omega": 5.460971604872882,
          "fraction": 0.2580232870609995,
          "entropy": 0.5000078905503341
        },
        {
          "drift": 2.250354493072049,
          "meanU": 2.2503533104098086,
          "V": 1.0773156012941296,
          "Q": 1.3832905846503918,
          "variance": 0.014851113550816919,
          "ledger": 0.00007941496470920129,
          "coherence": 0.261287501006298,
          "omega": 6.258641614573415,
          "fraction": 0.11845833763152618,
          "entropy": 0.5693198693207874
        }
      ]
    },
    {
      "E": 5,
      "name": "random2",
      "h": 0.005,
      "maxerr": 0.000008058794119580881,
      "windows": [
        {
          "drift": 2.568082111262984,
          "meanU": 2.5680799454934817,
          "V": 1.1342581985847746,
          "Q": 0.5553915688416791,
          "variance": 0.025704662525434685,
          "ledger": 0.00002496378364380547,
          "coherence": 0.3663098641696083,
          "omega": 5.645049299419159,
          "fraction": 0.0953525345086445,
          "entropy": 0.602766331981371
        },
        {
          "drift": 2.507309162331729,
          "meanU": 2.50730923120376,
          "V": 1.0807148001121116,
          "Q": 0.7664888899460411,
          "variance": 0.0190315397535894,
          "ledger": 0.000019077691266744523,
          "coherence": 0.2699971672099677,
          "omega": 0.06135923151542565,
          "fraction": 0.1614668902368704,
          "entropy": 0.5601409620078609
        }
      ]
    },
    {
      "E": 5,
      "name": "power",
      "h": 0.01,
      "maxerr": 0.000035668628026508387,
      "windows": [
        {
          "drift": 2.574664441152156,
          "meanU": 2.574663930773509,
          "V": 1.0799213354629087,
          "Q": 0.5873181263571153,
          "variance": 0.036781363072318385,
          "ledger": 0.00007863562285503889,
          "coherence": 0.4519484332409305,
          "omega": 2.515728492132451,
          "fraction": 0.06947383119540046,
          "entropy": 0.6670118690586507
        },
        {
          "drift": 2.5306248808096323,
          "meanU": 2.5306244592961056,
          "V": 1.0698152541004398,
          "Q": 0.7200114654049221,
          "variance": 0.016440034398597092,
          "ledger": 0.00007788039104372757,
          "coherence": 0.27827849760608947,
          "omega": 1.6566992509164924,
          "fraction": 0.08291789966276836,
          "entropy": 0.6313589098994297
        }
      ]
    },
    {
      "E": 5,
      "name": "power",
      "h": 0.005,
      "maxerr": 0.000009392354533011016,
      "windows": [
        {
          "drift": 2.5015410196720502,
          "meanU": 2.501538086531829,
          "V": 1.106207066126201,
          "Q": 0.7404322480178223,
          "variance": 0.04906709275055299,
          "ledger": 0.000026597070240441667,
          "coherence": 0.4509481210948236,
          "omega": 2.024854640009046,
          "fraction": 0.0617090681863126,
          "entropy": 0.6765328873243023
        },
        {
          "drift": 2.460795772330163,
          "meanU": 2.460797605795991,
          "V": 1.0875805634175175,
          "Q": 0.8702498689234266,
          "variance": 0.028852816384981494,
          "ledger": 0.000014757092436923358,
          "coherence": 0.30952672229784706,
          "omega": 2.3930100291016,
          "fraction": 0.17687398846479252,
          "entropy": 0.5547542433602243
        }
      ]
    },
    {
      "E": 8,
      "name": "golden",
      "h": 0.01,
      "maxerr": 0.00002916350572568227,
      "windows": [
        {
          "drift": 3.7265628694259125,
          "meanU": 3.7265711427393247,
          "V": 1.0385167373459194,
          "Q": 0.000011997592168573465,
          "variance": 0.03587309470959177,
          "ledger": 0.00010069218482833264,
          "coherence": 0.9999321939015176,
          "omega": 3.742913122440964,
          "fraction": 0.610722001474983,
          "entropy": 0.1409151827628177
        },
        {
          "drift": 3.7280085030305568,
          "meanU": 3.7279997401962004,
          "V": 1.0331944642572863,
          "Q": 0.000012108100432778954,
          "variance": 0.03586661352846754,
          "ledger": 0.00016357845601966403,
          "coherence": 0.9999300178854065,
          "omega": 3.742913122440964,
          "fraction": 0.6103304148287522,
          "entropy": 0.14094456581690712
        }
      ]
    },
    {
      "E": 8,
      "name": "golden",
      "h": 0.005,
      "maxerr": 0.000007290633716516837,
      "windows": [
        {
          "drift": 3.72653640308591,
          "meanU": 3.7265445533448758,
          "V": 1.0385136787598819,
          "Q": 0.000011998891846332082,
          "variance": 0.03588009563698158,
          "ledger": 0.0000025072324554287206,
          "coherence": 0.9999321923577976,
          "omega": 3.742913122440964,
          "fraction": 0.6105449554825757,
          "entropy": 0.1409138376776858
        },
        {
          "drift": 3.7279854878789744,
          "meanU": 3.727976813817681,
          "V": 1.0331787183908698,
          "Q": 0.000012109402676784297,
          "variance": 0.03587267213132783,
          "ledger": 0.00006506277732931665,
          "coherence": 0.9999300162975137,
          "omega": 3.742913122440964,
          "fraction": 0.6101530752770251,
          "entropy": 0.14094326611341754
        }
      ]
    },
    {
      "E": 8,
      "name": "sqrt2",
      "h": 0.01,
      "maxerr": 0.000029163508633134327,
      "windows": [
        {
          "drift": 3.7265628946582887,
          "meanU": 3.7265711679712665,
          "V": 1.0385166881084995,
          "Q": 0.00001194403891225897,
          "variance": 0.03587311222942624,
          "ledger": 0.00010069218410713177,
          "coherence": 0.9999324539276897,
          "omega": 3.742913122440964,
          "fraction": 0.6107726537777558,
          "entropy": 0.14089505179645195
        },
        {
          "drift": 3.728008522969553,
          "meanU": 3.7279997601856425,
          "V": 1.0331944348303816,
          "Q": 0.000012058847210893281,
          "variance": 0.035866621845471514,
          "ledger": 0.000163578267143194,
          "coherence": 0.999930133807784,
          "omega": 3.742913122440964,
          "fraction": 0.6103354873524918,
          "entropy": 0.14092408685435054
        }
      ]
    },
    {
      "E": 8,
      "name": "sqrt2",
      "h": 0.005,
      "maxerr": 0.0000072906344494860775,
      "windows": [
        {
          "drift": 3.726536428327709,
          "meanU": 3.7265445785862576,
          "V": 1.038513629507647,
          "Q": 0.00001194531333041549,
          "variance": 0.03588011317137152,
          "ledger": 0.000002507233382686991,
          "coherence": 0.9999324525543035,
          "omega": 3.742913122440964,
          "fraction": 0.610595696011514,
          "entropy": 0.1408937217584721
        },
        {
          "drift": 3.727985507825929,
          "meanU": 3.727976833814321,
          "V": 1.0331786889492978,
          "Q": 0.000012060141380852976,
          "variance": 0.035872680441910276,
          "ledger": 0.00006506259171068507,
          "coherence": 0.9999301321183156,
          "omega": 3.742913122440964,
          "fraction": 0.6101580934662509,
          "entropy": 0.14092279050413759
        }
      ]
    },
    {
      "E": 8,
      "name": "random0",
      "h": 0.01,
      "maxerr": 0.000029163511683361065,
      "windows": [
        {
          "drift": 3.7265628936595365,
          "meanU": 3.7265711669807953,
          "V": 1.0385166914524293,
          "Q": 0.000011941057903166902,
          "variance": 0.03587311888242084,
          "ledger": 0.0001006921516122361,
          "coherence": 0.999932546793602,
          "omega": 3.742913122440964,
          "fraction": 0.6116083162847482,
          "entropy": 0.14093287198450177
        },
        {
          "drift": 3.7280085232270435,
          "meanU": 3.727999760436352,
          "V": 1.0331944334767584,
          "Q": 0.000012056351590430733,
          "variance": 0.03586662767063231,
          "ledger": 0.00016357829040458682,
          "coherence": 0.9999302147224249,
          "omega": 3.742913122440964,
          "fraction": 0.6116749936263208,
          "entropy": 0.14095258488372497
        }
      ]
    },
    {
      "E": 8,
      "name": "random0",
      "h": 0.005,
      "maxerr": 0.000007290635220869035,
      "windows": [
        {
          "drift": 3.7265364273322037,
          "meanU": 3.7265445775988857,
          "V": 1.0385136328412878,
          "Q": 0.000011942330849569489,
          "variance": 0.03588011982722783,
          "ledger": 0.0000025072026836880923,
          "coherence": 0.9999325454402077,
          "omega": 3.742913122440964,
          "fraction": 0.6114330877084588,
          "entropy": 0.1409316275026104
        },
        {
          "drift": 3.7279855080816184,
          "meanU": 3.7279768340633614,
          "V": 1.033178687604436,
          "Q": 0.000012057643198487118,
          "variance": 0.03587268627025608,
          "ledger": 0.00006506261604322106,
          "coherence": 0.9999302130692878,
          "omega": 3.742913122440964,
          "fraction": 0.6114997674910004,
          "entropy": 0.1409514568944255
        }
      ]
    },
    {
      "E": 8,
      "name": "random1",
      "h": 0.01,
      "maxerr": 0.000029163511066521153,
      "windows": [
        {
          "drift": 3.726562876875762,
          "meanU": 3.726571150189044,
          "V": 1.0385167221406342,
          "Q": 0.000011978901569808558,
          "variance": 0.03587310697367485,
          "ledger": 0.00010069218332020569,
          "coherence": 0.9999323692273407,
          "omega": 3.742913122440964,
          "fraction": 0.6107887007245479,
          "entropy": 0.14093571357552792
        },
        {
          "drift": 3.728008508045602,
          "meanU": 3.7279997452290465,
          "V": 1.0331944577283358,
          "Q": 0.000012093592462413067,
          "variance": 0.035866618073246315,
          "ledger": 0.00016357838761749122,
          "coherence": 0.9999300802311512,
          "omega": 3.742913122440964,
          "fraction": 0.6103558065068779,
          "entropy": 0.1409577205366206
        }
      ]
    },
    {
      "E": 8,
      "name": "random1",
      "h": 0.005,
      "maxerr": 0.000007290635046786065,
      "windows": [
        {
          "drift": 3.7265364105408088,
          "meanU": 3.726544560799626,
          "V": 1.0385136635434737,
          "Q": 0.000011980190843844036,
          "variance": 0.035880107910024606,
          "ledger": 0.00000250723251760121,
          "coherence": 0.9999323677827787,
          "omega": 3.742913122440964,
          "fraction": 0.6106118251413459,
          "entropy": 0.14093438347639506
        },
        {
          "drift": 3.727985492897329,
          "meanU": 3.7279768188535773,
          "V": 1.033178711855602,
          "Q": 0.000012094895244210823,
          "variance": 0.035872676667935366,
          "ledger": 0.00006506271128436936,
          "coherence": 0.9999300785314835,
          "omega": 3.742913122440964,
          "fraction": 0.6101784441829757,
          "entropy": 0.14095643301094513
        }
      ]
    },
    {
      "E": 8,
      "name": "random2",
      "h": 0.01,
      "maxerr": 0.00002916351388426719,
      "windows": [
        {
          "drift": 3.7265629027457794,
          "meanU": 3.726571176058312,
          "V": 1.0385166711757317,
          "Q": 0.000011922192026775261,
          "variance": 0.03587312950942412,
          "ledger": 0.00010069218299513238,
          "coherence": 0.9999327003105575,
          "omega": 3.742913122440964,
          "fraction": 0.6119260690704682,
          "entropy": 0.14084747088438393
        },
        {
          "drift": 3.7280085272582544,
          "meanU": 3.7279997644976226,
          "V": 1.033194429757171,
          "Q": 0.00001204158805595973,
          "variance": 0.03586663435822324,
          "ledger": 0.0001635781794675495,
          "coherence": 0.9999303055581914,
          "omega": 3.742913122440964,
          "fraction": 0.6123482868926776,
          "entropy": 0.14079352387398084
        }
      ]
    },
    {
      "E": 8,
      "name": "random2",
      "h": 0.005,
      "maxerr": 0.000007290635784640287,
      "windows": [
        {
          "drift": 3.7265364364243814,
          "meanU": 3.72654458668246,
          "V": 1.038513612550934,
          "Q": 0.00001192345156131671,
          "variance": 0.03588013046547012,
          "ledger": 0.0000025072344946863723,
          "coherence": 0.9999326991001745,
          "omega": 3.742913122440964,
          "fraction": 0.6117515452644166,
          "entropy": 0.1408462204221823
        },
        {
          "drift": 3.727985512113042,
          "meanU": 3.727976838124397,
          "V": 1.033178683886269,
          "Q": 0.000012042882276621432,
          "variance": 0.03587269295002038,
          "ledger": 0.00006506250592686058,
          "coherence": 0.9999303037749157,
          "omega": 3.742913122440964,
          "fraction": 0.6121741623774554,
          "entropy": 0.1407924641746029
        }
      ]
    },
    {
      "E": 8,
      "name": "power",
      "h": 0.01,
      "maxerr": 0.000029163868167314533,
      "windows": [
        {
          "drift": 3.726566918367792,
          "meanU": 3.726575192447417,
          "V": 1.038509275552707,
          "Q": 0.000004916371060075459,
          "variance": 0.03587200405403834,
          "ledger": 0.00010069248739696945,
          "coherence": 0.9999192412612785,
          "omega": 3.742913122440964,
          "fraction": 0.6100108007282916,
          "entropy": 0.14100011548936056
        },
        {
          "drift": 3.728012062630949,
          "meanU": 3.728003305538258,
          "V": 1.0331887556153645,
          "Q": 0.000005229280304231802,
          "variance": 0.035865211944946296,
          "ledger": 0.00016356042907439416,
          "coherence": 0.9999108257499333,
          "omega": 3.742913122440964,
          "fraction": 0.608973136967017,
          "entropy": 0.14102449001817724
        }
      ]
    },
    {
      "E": 8,
      "name": "power",
      "h": 0.005,
      "maxerr": 0.0000072907247190556745,
      "windows": [
        {
          "drift": 3.726540450749354,
          "meanU": 3.726548601771558,
          "V": 1.0385062201226873,
          "Q": 0.000004917122406911923,
          "variance": 0.03587900474445682,
          "ledger": 0.0000025051529206621126,
          "coherence": 0.9999192384020096,
          "omega": 3.742913122440964,
          "fraction": 0.6098325279279891,
          "entropy": 0.14099863836868257
        },
        {
          "drift": 3.727989047870056,
          "meanU": 3.7279803794565627,
          "V": 1.0331730067904057,
          "Q": 0.000005230121634154627,
          "variance": 0.035871270315409376,
          "ledger": 0.00006504258928785589,
          "coherence": 0.9999108259823714,
          "omega": 3.742913122440964,
          "fraction": 0.6087936758722094,
          "entropy": 0.14102298331088645
        }
      ]
    }
  ],
  "summary": [
    {
      "E": 3,
      "fine": [
        {
          "name": "golden",
          "windows": [
            [
              1.5474629745499873,
              0.7779852079815377,
              0.28307794112381857,
              2.331650797586174,
              0.18540044614869275,
              0.5816085459428217
            ],
            [
              1.3773790820399012,
              1.1397211515263521,
              0.24881996414561322,
              2.5770877236478773,
              0.15667448410924115,
              0.5772060142244486
            ]
          ]
        },
        {
          "name": "sqrt2",
          "windows": [
            [
              1.5443569658012586,
              0.7547946522381346,
              0.3072574293102428,
              2.331650797586174,
              0.10015042826282401,
              0.5862701923452238
            ],
            [
              1.3876949009883839,
              1.0841790904920132,
              0.28906992996580216,
              4.049709280018092,
              0.07469028814104972,
              0.639492556826888
            ]
          ]
        },
        {
          "name": "random0",
          "windows": [
            [
              1.293915355234651,
              1.0672723199111886,
              0.31853318274772846,
              2.3930100291016,
              0.07045330684822648,
              0.6507826838873751
            ],
            [
              1.0814196497353892,
              1.412871199391347,
              0.24950232643433665,
              2.8225246497095795,
              0.09052793538573493,
              0.61803456865488
            ]
          ]
        },
        {
          "name": "random1",
          "windows": [
            [
              1.3393727325022609,
              1.057932310397597,
              0.303197795627731,
              2.4543692606170255,
              0.09604933712513275,
              0.570046060241605
            ],
            [
              1.5000055262189198,
              0.922910091248424,
              0.2712537305858212,
              4.7860200582032,
              0.14474151187951956,
              0.5783067104063561
            ]
          ]
        },
        {
          "name": "random2",
          "windows": [
            [
              1.4394793730588136,
              0.9828474930276434,
              0.30123865348567014,
              3.190680038802134,
              0.08834127499690932,
              0.619172478152968
            ],
            [
              1.268532089372741,
              1.1798975122467639,
              0.25238971994383785,
              3.6815538909255383,
              0.22452000308139797,
              0.42255561921512597
            ]
          ]
        },
        {
          "name": "power",
          "windows": [
            [
              1.0385775127716945,
              1.389176587140528,
              0.4144995645785755,
              2.945243112740431,
              0.08536499701704513,
              0.618295356549505
            ],
            [
              1.1498194317655748,
              1.331249454118502,
              0.24442075159376042,
              0.3067961575771282,
              0.19516514587562328,
              0.5263636501535549
            ]
          ]
        }
      ],
      "refinement": [
        {
          "name": "golden",
          "lateDriftDiff": 0.00646715321532132,
          "lateQDiff": 0.03920203539256151
        },
        {
          "name": "sqrt2",
          "lateDriftDiff": 0.3949864473474133,
          "lateQDiff": 0.45781431526119976
        },
        {
          "name": "random0",
          "lateDriftDiff": 0.11169213530808952,
          "lateQDiff": 0.12615403261292224
        },
        {
          "name": "random1",
          "lateDriftDiff": 0.303242842540997,
          "lateQDiff": 0.38418724424514905
        },
        {
          "name": "random2",
          "lateDriftDiff": 0.3715077681408523,
          "lateQDiff": 0.3844569801892197
        },
        {
          "name": "power",
          "lateDriftDiff": 0.194191261721263,
          "lateQDiff": 0.12943939731616383
        }
      ]
    },
    {
      "E": 5,
      "fine": [
        {
          "name": "golden",
          "windows": [
            [
              2.5904417231901764,
              0.5584100851394842,
              0.3368508305228856,
              0.06135923151542565,
              0.2532317906204947,
              0.5141074161679401
            ],
            [
              2.4733114868572024,
              0.794797862832533,
              0.28871031708356565,
              4.233786974564369,
              0.06905878577598927,
              0.6301238611295381
            ]
          ]
        },
        {
          "name": "sqrt2",
          "windows": [
            [
              2.5469828980960845,
              0.6986851583513723,
              0.341075461331103,
              4.049709280018092,
              0.19787693410623336,
              0.5503593022008205
            ],
            [
              2.518550184361155,
              0.8271595513000729,
              0.25905043197098215,
              4.847379289718626,
              0.10388681491671949,
              0.5931170612393741
            ]
          ]
        },
        {
          "name": "random0",
          "windows": [
            [
              2.571730310784867,
              0.6016218088454496,
              0.35319270889446386,
              2.024854640009046,
              0.05870716935870748,
              0.6266264685500846
            ],
            [
              2.5376389134951496,
              0.7876858370675748,
              0.2619874017147774,
              2.945243112740431,
              0.20404236435524456,
              0.4158998881342052
            ]
          ]
        },
        {
          "name": "random1",
          "windows": [
            [
              2.4581589527436956,
              0.8816441766040818,
              0.3450648618245146,
              5.2768939103266055,
              0.07182023041735437,
              0.6146832376077491
            ],
            [
              2.380773416128784,
              1.1619153034987715,
              0.24817123263311286,
              4.663301595172348,
              0.26948998265423013,
              0.4349247834002824
            ]
          ]
        },
        {
          "name": "random2",
          "windows": [
            [
              2.568082111262984,
              0.5553915688416791,
              0.3663098641696083,
              5.645049299419159,
              0.0953525345086445,
              0.602766331981371
            ],
            [
              2.507309162331729,
              0.7664888899460411,
              0.2699971672099677,
              0.06135923151542565,
              0.1614668902368704,
              0.5601409620078609
            ]
          ]
        },
        {
          "name": "power",
          "windows": [
            [
              2.5015410196720502,
              0.7404322480178223,
              0.4509481210948236,
              2.024854640009046,
              0.0617090681863126,
              0.6765328873243023
            ],
            [
              2.460795772330163,
              0.8702498689234266,
              0.30952672229784706,
              2.3930100291016,
              0.17687398846479252,
              0.5547542433602243
            ]
          ]
        }
      ],
      "refinement": [
        {
          "name": "golden",
          "lateDriftDiff": 0.0022565513709134066,
          "lateQDiff": 0.08951190359392713
        },
        {
          "name": "sqrt2",
          "lateDriftDiff": 0.33274907201041204,
          "lateQDiff": 0.7176160351327867
        },
        {
          "name": "random0",
          "lateDriftDiff": 0.013677941153998674,
          "lateQDiff": 0.05999486994046754
        },
        {
          "name": "random1",
          "lateDriftDiff": 0.03995797594814343,
          "lateQDiff": 0.1062234789723493
        },
        {
          "name": "random2",
          "lateDriftDiff": 0.25695466925968,
          "lateQDiff": 0.6168016947043506
        },
        {
          "name": "power",
          "lateDriftDiff": 0.06982910847946933,
          "lateQDiff": 0.15023840351850448
        }
      ]
    },
    {
      "E": 8,
      "fine": [
        {
          "name": "golden",
          "windows": [
            [
              3.72653640308591,
              0.000011998891846332082,
              0.9999321923577976,
              3.742913122440964,
              0.6105449554825757,
              0.1409138376776858
            ],
            [
              3.7279854878789744,
              0.000012109402676784297,
              0.9999300162975137,
              3.742913122440964,
              0.6101530752770251,
              0.14094326611341754
            ]
          ]
        },
        {
          "name": "sqrt2",
          "windows": [
            [
              3.726536428327709,
              0.00001194531333041549,
              0.9999324525543035,
              3.742913122440964,
              0.610595696011514,
              0.1408937217584721
            ],
            [
              3.727985507825929,
              0.000012060141380852976,
              0.9999301321183156,
              3.742913122440964,
              0.6101580934662509,
              0.14092279050413759
            ]
          ]
        },
        {
          "name": "random0",
          "windows": [
            [
              3.7265364273322037,
              0.000011942330849569489,
              0.9999325454402077,
              3.742913122440964,
              0.6114330877084588,
              0.1409316275026104
            ],
            [
              3.7279855080816184,
              0.000012057643198487118,
              0.9999302130692878,
              3.742913122440964,
              0.6114997674910004,
              0.1409514568944255
            ]
          ]
        },
        {
          "name": "random1",
          "windows": [
            [
              3.7265364105408088,
              0.000011980190843844036,
              0.9999323677827787,
              3.742913122440964,
              0.6106118251413459,
              0.14093438347639506
            ],
            [
              3.727985492897329,
              0.000012094895244210823,
              0.9999300785314835,
              3.742913122440964,
              0.6101784441829757,
              0.14095643301094513
            ]
          ]
        },
        {
          "name": "random2",
          "windows": [
            [
              3.7265364364243814,
              0.00001192345156131671,
              0.9999326991001745,
              3.742913122440964,
              0.6117515452644166,
              0.1408462204221823
            ],
            [
              3.727985512113042,
              0.000012042882276621432,
              0.9999303037749157,
              3.742913122440964,
              0.6121741623774554,
              0.1407924641746029
            ]
          ]
        },
        {
          "name": "power",
          "windows": [
            [
              3.726540450749354,
              0.000004917122406911923,
              0.9999192384020096,
              3.742913122440964,
              0.6098325279279891,
              0.14099863836868257
            ],
            [
              3.727989047870056,
              0.000005230121634154627,
              0.9999108259823714,
              3.742913122440964,
              0.6087936758722094,
              0.14102298331088645
            ]
          ]
        }
      ],
      "refinement": [
        {
          "name": "golden",
          "lateDriftDiff": 0.000023015151582317372,
          "lateQDiff": 1.3022440053434865e-9
        },
        {
          "name": "sqrt2",
          "lateDriftDiff": 0.000023015143623794643,
          "lateQDiff": 1.2941699596949094e-9
        },
        {
          "name": "random0",
          "lateDriftDiff": 0.000023015145425020478,
          "lateQDiff": 1.29160805638565e-9
        },
        {
          "name": "random1",
          "lateDriftDiff": 0.00002301514827296458,
          "lateQDiff": 1.3027817977560857e-9
        },
        {
          "name": "random2",
          "lateDriftDiff": 0.000023015145212301746,
          "lateQDiff": 1.2942206617013862e-9
        },
        {
          "name": "power",
          "lateDriftDiff": 0.00002301476089305865,
          "lateQDiff": 8.413299228249819e-10
        }
      ]
    }
  ]
}
~~~
