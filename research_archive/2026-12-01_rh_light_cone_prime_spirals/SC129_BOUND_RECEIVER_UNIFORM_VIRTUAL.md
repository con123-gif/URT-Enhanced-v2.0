# SC129 — bound molecular branch, cutoff-uniform virtual conversion (2026-12-07)

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the local slow-time theorem; P1/G1 OPEN. Manager handoff: SC128's detuning collapse is avoided by an independently motivated *bound* two-particle receiver, rather than a positive gap above the pair continuum. This is ordinary coherent atom-molecule / three-wave model physics, not an arithmetic discovery. No user notification.

## Provenance and scope
Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (opening portions), CI b4b2d711 (PASS unrelated), BOARD 05e57ffc (M129 tail), SPIRAL_COMPUTATION b5cf0ec0 and exact SC128 commit 79208253dfface3fb1d49a91e1f9775f5eb5c23b. Prior SC128 uses a finite positive detuning gap 6-|i-j|²/2 that cannot remain positive at arbitrary cutoff. Its physical analogue is a receiver above the two-particle threshold. Here choose a receiver below it; include identical pairs with symmetry factor. Earlier full transcripts unavailable; recovered user mission and project ledger used. No claim of literature novelty. No old files, native gates, registry or schedules edited.

## Model and theorem
On a periodic two-dimensional box, dimensionless momenta k in Z², atomic free frequencies w_k=1+|k|² and molecular frequencies O_q=1+|q|²/2. This is a nonrelativistic quadratic kinetic dispersion with molecular inertial mass twice atomic mass and binding energy 1 in selected units; additive rest-energy offsets are a convention under the conserved weighted number. In general choose binding gap d>0, atomic offset m>d/2, O_q=2m-d+|q|²/2. No arithmetic calibration, no zeta inputs. Physical coupling, binding energy, box length and mass are material parameters, not derived universal constants. The test uses the selected ratio of binding energy to box kinetic unit 1. Canonical Hamiltonian H=sum w|a|²+sum O|b|²+g Re sum_ordered conj(b_{i+j}) a_i a_j. Conserves H, Q=sum|a|²+2sum|b|² and momentum, by autonomy, weighted phase symmetry and translations. Cutoff |k|_infty<=N; retain all receiver sums q. Identical pairs have half the weight of distinct unordered pairs in H/2g. Detuning D_ij=O_(i+j)-w_i-w_j=-1-|i-j|²/2 <=-1 for EVERY cutoff, unlike SC128. No actual on-shell molecular conversion for free atomic pairs; virtual conversion still permits source pair exchange.

Let A=a exp(iwt), B=b exp(iOt), F_ij=A_i A_j, B(0)=0. Then i A_i'=g sum_j B_(i+j) conj(A_j) exp(-iD_ij t); i B_q'=(g/2) sum_(i+j=q) F_ij exp(iD_ij t). Define S_q(t)=(1/2)sum F_ij exp(iD_ij t)/D_ij and R=B+gS. Exact integration by parts: R(0)=g S(0), R'=(g/2)sum F'_ij exp(iD_ij t)/D_ij. Use unweighted Fourier l1 norm, submultiplicative under convolution, and |D|>=1. With a=||A||_1,b=||B||_1, ||A'||_1<=g a b, ||R'||_1<=g a ||A'||_1, ||S||_1<=a²/2. All estimates independent of cutoff; apply g>0 (sign removable by receiver phase). Fix initial a<=M>0. Bootstrap a<=2M. Then b<=g(5M²/2)+4g²M² int_0^t b, hence b<= (5/2)g M² exp(4M² g²t). In slow time tau=g²t this implies a<=M+5M³ L exp(4M²L) for tau<=L. Choose L>0 with 5M² L exp(4M²L)<1; closes bootstrap uniformly. Consequently A'=O_M(g²), R=O_M(g), R'=O_M(g³) uniformly for this interval. Finite truncations exist on this interval by these bounds. Same estimates can be used in weighted Fourier l1 with appropriate algebra constants, but not proved here.

The effective Hamiltonian H_eff=-sum_(q,e) |(1/2)sum_ordered_(i+j=q,w_i+w_j=e) A_i A_j|²/(O_q-e). The corresponding slow vector field is cubic and locally Lipschitz in l1 with cutoff-independent constant: bound each absolute sum by the unconstrained triple convolution, then telescope products for differences. Insert B=-gS+R in A'. Resonant terms D_ij=D_uv yield g² effective vector field; remaining pair terms have |D_ij-D_uv|>=1 since q fixed and pair energies integer. Integrate the nonresonant terms by parts, using the l1 triple-product bound for endpoints and ||A'||_1=O(g²) for derivatives; contribution O(g²) for 0<=t<=L/g². Similarly integrate g R_q conj(A_j) exp(-iD_ij t) by parts using |D|>=1, ||R'||_1=O(g³) and ||A'||_1=O(g²), obtaining O(g²) uniformly. On a possibly smaller common L, effective solution remains within a fixed l1 ball by the cubic Lipschitz bound. Gronwall in tau then gives ||A(t)-A_eff(g²t)||_1<=C_M,L g² and ||B(t)||_1<=C_M,L g, with constants independent of N. This is a local-in-slow-time cutoff-uniform estimate, not a proof of infinite-time scattering, continuum limit, or convergence for arbitrary finite-energy data (l1 assumption stronger). The bound does not establish global existence of the infinite-dimensional model, nor transfer uniformity on arbitrary growing observation windows. The chosen L from the elementary bootstrap is conservative and does not certify the whole numerical tau=.2 window.

Example: initial equally occupied k=(0,0),(1,0),(0,1), empty (1,1). The unique matching initially occupied pair is (1,0),(0,1) at q=(1,1), D=-2. Thus A_target'(0)=-i/(2*3^(3/2)) and action=tau²/108+O(tau³). In contrast, remove coherent cross-pair terms in H_eff (diagonal control) and no initially empty mode can activate. In a calibrated bound-state conversion medium, at fixed small tau measure nonzero new atomic mode power as g decreases, while bound molecular population scales at most g²; the gap bound predicts that increasing the measured bandwidth does not invalidate the local regime for a fixed smooth preparation. Frequencies, binding energy, and coupling must be independently calibrated. This is a falsifiable model prediction, not a laboratory observation; finite-range interaction, extra elastic scattering, losses and quantum fluctuations can change it. No prime statistics predicted.

## Executed certificate
JavaScript tool sandbox, fixed N=1,2,3, five preparations, full g=.25,.125, effective and diagonal controls, triangle refinement at each N. Explicit interaction-picture RK4. Each row includes terminal outside-support action and sampled full invariants, 20 samples. Effective invariant check uses free energy, momentum, action; full H included. Random seed 129 (single realization), golden/non-golden quadratic phase chirps, inverse-power preparation normalized to same Q but not same free energy. Equal-magnitude five-seed phase controls have matching initial H, Q, P. This is a finite cutoff check, not a prime-spectrum comparison, not independent integrator, no statistical significance or laboratory inference. Exact gap, target coefficient, diagonal null, finite invariant bounds and timestep refinement assertions executed. No assertion that every finite-g error decreases monotonically (oscillatory endpoint micromotion). The triangle refinement computes two integrations in addition to baseline per cutoff, so count 60+6=66. Sampled diagnostic summary:
```json
{
  "integrations": 66,
  "maxDrift": 3.5924843100332282e-9,
  "maxRefinement": 5.442898090785367e-11,
  "maxBOverG2": 0.6828872339094808,
  "maxL1": 2.269906101725197
}
```
Full receipt:
```json
[
  {
    "N": 1,
    "name": "triangle",
    "gap": -1,
    "maxD": 5,
    "eff": 0.0003702179289285811,
    "target": 0.0003702179289285811,
    "full": [
      {
        "g": 0.25,
        "err": 0.015293873678627279,
        "out": 0.0002524543321524414,
        "B": 0.038107053772471804,
        "drift": 1.7955845699191286e-9,
        "l1": 1.7315149907302998
      },
      {
        "g": 0.125,
        "err": 0.0010632073383498586,
        "out": 0.00032379206977024627,
        "B": 0.010670113029835638,
        "drift": 3.468825227059824e-10,
        "l1": 1.7496443228541745
      }
    ],
    "refinement": 5.442898090785367e-11
  },
  {
    "N": 1,
    "name": "golden",
    "gap": -1,
    "maxD": 5,
    "eff": 0.00031997958844828985,
    "target": 0.00007999489711207237,
    "full": [
      {
        "g": 0.25,
        "err": 0.006746527350941223,
        "out": 0.00008158122138149623,
        "B": 0.03077321028239241,
        "drift": 3.2135889505013893e-9,
        "l1": 2.2348192672302134
      },
      {
        "g": 0.125,
        "err": 0.0005999302592789024,
        "out": 0.0002734452416869589,
        "B": 0.008535914309202898,
        "drift": 2.146394617597025e-9,
        "l1": 2.2688363345062696
      }
    ]
  },
  {
    "N": 1,
    "name": "nongolden",
    "gap": -1,
    "maxD": 5,
    "eff": 0.0003198498622864444,
    "target": 0.00007996246557161115,
    "full": [
      {
        "g": 0.25,
        "err": 0.005839488171681034,
        "out": 0.00015217265785971436,
        "B": 0.030016215720495214,
        "drift": 1.6285972570528884e-9,
        "l1": 2.2347801555944695
      },
      {
        "g": 0.125,
        "err": 0.0006065639317209548,
        "out": 0.00028662548756724893,
        "B": 0.008381801474190398,
        "drift": 8.471632284567931e-10,
        "l1": 2.268866817157218
      }
    ]
  },
  {
    "N": 1,
    "name": "random",
    "gap": -1,
    "maxD": 5,
    "eff": 0.000319852246468675,
    "target": 0.00007996306161716876,
    "full": [
      {
        "g": 0.25,
        "err": 0.007244171645135383,
        "out": 0.0001929137154307201,
        "B": 0.030425877438636204,
        "drift": 1.7624797177262508e-9,
        "l1": 2.2350491785354243
      },
      {
        "g": 0.125,
        "err": 0.0006276770339474491,
        "out": 0.00027954204764699,
        "B": 0.008446077727967748,
        "drift": 6.122455875612332e-10,
        "l1": 2.268652541962777
      }
    ]
  },
  {
    "N": 1,
    "name": "power",
    "gap": -1,
    "maxD": 5,
    "eff": 0.00037023243254515856,
    "target": 0.00009255810813628964,
    "full": [
      {
        "g": 0.25,
        "err": 0.022659609762073263,
        "out": 0.00041819121331591305,
        "B": 0.03403986469074729,
        "drift": 3.5924843100332282e-9,
        "l1": 2.209113543504709
      },
      {
        "g": 0.125,
        "err": 0.0013286497871302094,
        "out": 0.00032536611748118667,
        "B": 0.010304574257121684,
        "drift": 1.4583243501675724e-9,
        "l1": 2.2441621702013705
      }
    ]
  },
  {
    "N": 2,
    "name": "triangle",
    "gap": -1,
    "maxD": 17,
    "eff": 0.0003702179289285811,
    "target": 0.0003702179289285811,
    "full": [
      {
        "g": 0.25,
        "err": 0.015300665006226732,
        "out": 0.0002759020607009579,
        "B": 0.03799455575824352,
        "drift": 7.882805519443536e-12,
        "l1": 1.7334979831347472
      },
      {
        "g": 0.125,
        "err": 0.0010638233376316086,
        "out": 0.0003218681739788802,
        "B": 0.010661375444489456,
        "drift": 7.465139617579553e-13,
        "l1": 1.7502602176954971
      }
    ],
    "refinement": 5.198619312807296e-13
  },
  {
    "N": 2,
    "name": "golden",
    "gap": -1,
    "maxD": 17,
    "eff": 0.000319979584906359,
    "target": 0.00007999489559394892,
    "full": [
      {
        "g": 0.25,
        "err": 0.006623376765265115,
        "out": 0.00009168982752194667,
        "B": 0.030590949979371257,
        "drift": 1.8480772467910356e-11,
        "l1": 2.244139692290057
      },
      {
        "g": 0.125,
        "err": 0.000617623253261701,
        "out": 0.00027028140507956915,
        "B": 0.00851583765547987,
        "drift": 1.858957432432362e-12,
        "l1": 2.269790239637696
      }
    ]
  },
  {
    "N": 2,
    "name": "nongolden",
    "gap": -1,
    "maxD": 17,
    "eff": 0.00031984985874670003,
    "target": 0.00007996246405434074,
    "full": [
      {
        "g": 0.25,
        "err": 0.0058506431532374115,
        "out": 0.00016189180816807228,
        "B": 0.029904563008046486,
        "drift": 8.682832230988424e-12,
        "l1": 2.244937764927285
      },
      {
        "g": 0.125,
        "err": 0.0006391262990271818,
        "out": 0.00028483628425654794,
        "B": 0.008371879657518233,
        "drift": 8.379963389870682e-13,
        "l1": 2.2695084829133645
      }
    ]
  },
  {
    "N": 2,
    "name": "random",
    "gap": -1,
    "maxD": 17,
    "eff": 0.00031985224292900084,
    "target": 0.00007996306009991648,
    "full": [
      {
        "g": 0.25,
        "err": 0.007276561602497206,
        "out": 0.00021056610239099271,
        "B": 0.030333789901098304,
        "drift": 8.747669255626533e-12,
        "l1": 2.245335918046852
      },
      {
        "g": 0.125,
        "err": 0.0006389855305727887,
        "out": 0.0002779439795736499,
        "B": 0.008437848680126852,
        "drift": 9.061640326990528e-13,
        "l1": 2.2694483326610477
      }
    ]
  },
  {
    "N": 2,
    "name": "power",
    "gap": -1,
    "maxD": 17,
    "eff": 0.00037023242464290495,
    "target": 0.00009255810474924426,
    "full": [
      {
        "g": 0.25,
        "err": 0.02268871208958345,
        "out": 0.00043200236928670334,
        "B": 0.03379430866637286,
        "drift": 1.733657661873167e-11,
        "l1": 2.2102057755231237
      },
      {
        "g": 0.125,
        "err": 0.001340674029548572,
        "out": 0.0003226872955236842,
        "B": 0.010295151310830683,
        "drift": 2.0110579868060086e-12,
        "l1": 2.2456037780221716
      }
    ]
  },
  {
    "N": 3,
    "name": "triangle",
    "gap": -1,
    "maxD": 37,
    "eff": 0.0003702179289285811,
    "target": 0.0003702179289285811,
    "full": [
      {
        "g": 0.25,
        "err": 0.015300676884777875,
        "out": 0.00027589280716052426,
        "B": 0.03799455019245422,
        "drift": 3.1530333899354446e-13,
        "l1": 1.7336014192958105
      },
      {
        "g": 0.125,
        "err": 0.0010638229314877679,
        "out": 0.0003218682141148194,
        "B": 0.010661375417450627,
        "drift": 2.2648549702353193e-14,
        "l1": 1.7502631200462966
      }
    ],
    "refinement": 1.9484414082171497e-14
  },
  {
    "N": 3,
    "name": "golden",
    "gap": -1,
    "maxD": 37,
    "eff": 0.000319979584906359,
    "target": 0.00007999489559394892,
    "full": [
      {
        "g": 0.25,
        "err": 0.006610989961810504,
        "out": 0.00009274050377595815,
        "B": 0.030587005415628307,
        "drift": 7.247535904753022e-13,
        "l1": 2.2465133137009015
      },
      {
        "g": 0.125,
        "err": 0.0006187780069565885,
        "out": 0.00027029596676439715,
        "B": 0.008515339030879322,
        "drift": 7.993605777301127e-14,
        "l1": 2.269906101725197
      }
    ]
  },
  {
    "N": 3,
    "name": "nongolden",
    "gap": -1,
    "maxD": 37,
    "eff": 0.00031984985874670003,
    "target": 0.00007996246405434074,
    "full": [
      {
        "g": 0.25,
        "err": 0.00583727501535139,
        "out": 0.00016306950679910662,
        "B": 0.029899121691897575,
        "drift": 3.3795188869589765e-13,
        "l1": 2.2473956366424326
      },
      {
        "g": 0.125,
        "err": 0.0006402195276560829,
        "out": 0.000284849641393439,
        "B": 0.008371376116163724,
        "drift": 4.1522341120980855e-14,
        "l1": 2.269629796304462
      }
    ]
  },
  {
    "N": 3,
    "name": "random",
    "gap": -1,
    "maxD": 37,
    "eff": 0.00031985224292900084,
    "target": 0.00007996306009991648,
    "full": [
      {
        "g": 0.25,
        "err": 0.0072632111425013635,
        "out": 0.00021174756721045697,
        "B": 0.03032826622439657,
        "drift": 3.3306690738754696e-13,
        "l1": 2.247730664239576
      },
      {
        "g": 0.125,
        "err": 0.0006400769594170908,
        "out": 0.0002779557048792068,
        "B": 0.008437343085072883,
        "drift": 4.529709940470639e-14,
        "l1": 2.2695711314431306
      }
    ]
  },
  {
    "N": 3,
    "name": "power",
    "gap": -1,
    "maxD": 37,
    "eff": 0.00037023242464290495,
    "target": 0.00009255810474924426,
    "full": [
      {
        "g": 0.25,
        "err": 0.02268871331371025,
        "out": 0.0004326415930307687,
        "B": 0.03378696753218036,
        "drift": 6.927791673660977e-13,
        "l1": 2.211317641842649
      },
      {
        "g": 0.125,
        "err": 0.0013406186750514193,
        "out": 0.00032269565144926634,
        "B": 0.010293364961847214,
        "drift": 9.281464485866309e-14,
        "l1": 2.245695054535094
      }
    ]
  }
]
```

Replay with node (no dependencies):
```js
function experiment(){
 const rows=[]; let seed=129;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 const phi=(1+Math.sqrt(5))/2, five=[[-1,0],[0,-1],[0,0],[1,0],[0,1]];
 const cases=[["triangle",[[0,0],[1,0],[0,1]],[0,0,0],[1,1,1]],["golden",five,five.map((_,i)=>2*Math.PI*i*i/phi**2),five.map(()=>1)],["nongolden",five,five.map((_,i)=>2*Math.PI*i*i/Math.sqrt(2)),five.map(()=>1)],["random",five,five.map(()=>2*Math.PI*rand()),five.map(()=>1)],["power",five,five.map(()=>0),five.map(([x,y])=>1/(1+x*x+y*y))]];
 function model(N){
  const k=[],q=[];for(let x=-N;x<=N;x++)for(let y=-N;y<=N;y++)k.push([x,y]);for(let x=-2*N;x<=2*N;x++)for(let y=-2*N;y<=2*N;y++)q.push([x,y]);
  const n=k.length,m=q.length,w=k.map(([x,y])=>1+x*x+y*y),O=q.map(([x,y])=>1+(x*x+y*y)/2);
  const pairs=[],groups=new Map(),den=[],ds=[],dmap=new Map();
  for(let i=0;i<n;i++)for(let j=i;j<n;j++){let r=(k[i][0]+k[j][0]+2*N)*(4*N+1)+k[i][1]+k[j][1]+2*N,D=O[r]-w[i]-w[j],key=r+":"+D;if(D>-1)throw Error("gap");
   if(!groups.has(key)){groups.set(key,groups.size);den.push(D)}if(!dmap.has(D)){dmap.set(D,ds.length);ds.push(D)}
   pairs.push([2*i,2*j,2*(n+r),2*groups.get(key),dmap.get(D),i===j?.5:1]);
  }
  const size=2*(n+m),scratch=new Float64Array(2*groups.size),cs=new Float64Array(ds.length),ss=new Float64Array(ds.length);
  function rhs(t,z,out,g,mode){
   out.fill(0);
   if(mode===0){for(let l=0;l<ds.length;l++){cs[l]=Math.cos(ds[l]*t);ss[l]=Math.sin(ds[l]*t)}}
   else {scratch.fill(0);for(const [i,j,r,h,l,v] of pairs){scratch[h]+=v*(z[i]*z[j]-z[i+1]*z[j+1]);scratch[h+1]+=v*(z[i]*z[j+1]+z[i+1]*z[j])}}
   for(const [i,j,r,h,l,v] of pairs){
    let br,bi;
    if(mode===0){let c=cs[l],s=ss[l];br=g*(z[r]*c+z[r+1]*s);bi=g*(z[r+1]*c-z[r]*s);
     let ar=z[i]*z[j]-z[i+1]*z[j+1],ai=z[i]*z[j+1]+z[i+1]*z[j];
     out[r]+=g*v*(ar*s+ai*c);out[r+1]-=g*v*(ar*c-ai*s);
    }else{
     let sr=mode===1?scratch[h]:v*(z[i]*z[j]-z[i+1]*z[j+1]),si=mode===1?scratch[h+1]:v*(z[i]*z[j+1]+z[i+1]*z[j]);
     br=-sr/ds[l];bi=-si/ds[l];
    }
    out[i]+=v*(bi*z[j]-br*z[j+1]);out[i+1]-=v*(br*z[j]+bi*z[j+1]);
    out[j]+=v*(bi*z[i]-br*z[i+1]);out[j+1]-=v*(br*z[i]+bi*z[i+1]);
   }
  }
  function stats(t,z,g){
   let A=0,B=0,H=0,Px=0,Py=0,l1=0;
   for(let i=0;i<n+m;i++){let p=z[2*i]**2+z[2*i+1]**2;if(i<n){A+=p;H+=w[i]*p;Px+=k[i][0]*p;Py+=k[i][1]*p;l1+=Math.sqrt(p)}else{B+=p;H+=O[i-n]*p;Px+=q[i-n][0]*p;Py+=q[i-n][1]*p}}
   for(const [i,j,r,h,l,v] of pairs){let c=Math.cos(ds[l]*t),s=Math.sin(ds[l]*t),ar=z[i]*z[j]-z[i+1]*z[j+1],ai=z[i]*z[j+1]+z[i+1]*z[j];H+=2*g*v*(z[r]*(ar*c-ai*s)+z[r+1]*(ar*s+ai*c))}
   return [A+2*B,H,Px,Py,B,l1];
  }
  function run(z,g,mode,dt,tau){
   let T=mode===0?tau/g**2:tau,steps=Math.ceil(T/dt/20)*20,h=T/steps,a=z.slice(),b=new Float64Array(size),ks=Array.from({length:4},()=>new Float64Array(size)),initial=stats(0,a,g),drift=0,maxB=0,maxL=0;
   for(let s=0;s<steps;s++){let t=s*h;rhs(t,a,ks[0],g,mode);for(let j=0;j<size;j++)b[j]=a[j]+h*ks[0][j]/2;rhs(t+h/2,b,ks[1],g,mode);for(let j=0;j<size;j++)b[j]=a[j]+h*ks[1][j]/2;rhs(t+h/2,b,ks[2],g,mode);for(let j=0;j<size;j++)b[j]=a[j]+h*ks[2][j];rhs(t+h,b,ks[3],g,mode);for(let j=0;j<size;j++)a[j]+=h*(ks[0][j]+2*ks[1][j]+2*ks[2][j]+ks[3][j])/6;
    if((s+1)%(steps/20)===0){let st=stats((s+1)*h,a,g);for(let j=0;j<4;j++)drift=Math.max(drift,Math.abs(st[j]-initial[j]));maxB=Math.max(maxB,st[4]);maxL=Math.max(maxL,st[5]);}
   }
   return {a,drift,maxB,maxL};
  }
  const idx=([x,y])=>(x+N)*(2*N+1)+y+N;
  const pop=a=>k.map((_,i)=>a[2*i]**2+a[2*i+1]**2);
  return {n,m,k,size,idx,pop,run,rhs,gap:Math.max(...ds),maxD:-Math.min(...ds)};
 }
 const diff=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));
 for(const N of [1,2,3]){
  const M=model(N);
  for(const [name,sites,ph,p] of cases){
   let z=new Float64Array(M.size),ids=sites.map(M.idx),total=p.reduce((a,b)=>a+b,0);ids.forEach((i,j)=>{z[2*i]=Math.sqrt(p[j]/total)*Math.cos(ph[j]);z[2*i+1]=Math.sqrt(p[j]/total)*Math.sin(ph[j])});
   let outside=a=>M.pop(a).reduce((s,v,i)=>s+(ids.includes(i)?0:v),0),target=M.idx([1,1]);
   if(name==="triangle"){let f=new Float64Array(M.size);M.rhs(0,z,f,1,1);if(Math.abs(f[2*target+1]+1/(2*3**1.5))>1e-12)throw Error("triangle coefficient "+f[2*target+1]);}
   const eff=M.run(z,0,1,.002,.2),nullv=M.run(z,0,2,.002,.2);if(outside(nullv.a)!==0||eff.drift>1e-8)throw Error("effective invariant");
   const row={N,name,gap:M.gap,maxD:M.maxD,eff:outside(eff.a),target:M.pop(eff.a)[target],full:[]};
   for(const g of [.25,.125]){const v=M.run(z,g,0,.04/(N*N),.2);let err=diff(M.pop(v.a),M.pop(eff.a));if(v.drift>2e-5||v.maxB>5*g*g||!Number.isFinite(err))throw Error("full invariant "+JSON.stringify({N,name,g,drift:v.drift,err}));row.full.push({g,err,out:outside(v.a),B:v.maxB,drift:v.drift,l1:v.maxL});}
   if(name==="triangle"){const a=M.run(z,.125,0,.02/(N*N),.2);row.refinement=diff(M.pop(a.a),M.pop(M.run(z,.125,0,.04/(N*N),.2).a));if(row.refinement>2e-5)throw Error("refinement");}
   rows.push(row);
  }
 }
 return rows;
}
console.log(JSON.stringify(experiment(),null,2));
```

## Resume here
Derive an independently constrained material interaction beyond the simple contact conversion, or test whether conserved kinetic energy plus the virtual interaction permits logarithmic spectral density in a scale-separated regime with independent controls. The local theorem does not imply long-time transfer or arithmetic statistics. Avoid repeating finite golden phase sweeps or claiming a universal law from a gap selected by a material model. Independent audit outstanding; no fundamental RH-related physical discovery established.
