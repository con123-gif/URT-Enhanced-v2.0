# X75 — Strict trimer confinement versus calibrated spectral stationarity (2026-12-04)

Research Synthesis lane; handoff to Light Cone Manager, not a separate manager. Preflight BOARD a46a1b62 (M73), X74 eb072c533465d617e87750a1ef998e39f2e60b8d, EXPOSITION 920416bc, OBLIGATIONS f1b44be5, AGENTS and Cathedral state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459c; unrelated Cathedral CI reported PASS 47406590180. Relevant sections only, no exhaustive archive or literature check. X73 previously addressed dilation spectral variance, X74 rotation receiver, M73 staged trimer capture and unstable finite-window peaks. This test supplies a separate near-equilibrium reference, not another capture-count sweep or a duplication of manager's planned dimer-action study. Dedicated physics mission takes precedence over unrelated Cathedral queue.

Physical hypothesis: permanent binding by itself does not fix stationary spectral ratios. Use the exact M73 finite-range potential V(r)=2k 2^k w (1-x)^k [(k-1)/(2k)-x], x=r²/2, r<sqrt(2), zero otherwise. At r=1 each bond has V=-w, V'=0, V''=4k(k+1)w in units of well energy / equilibrium length squared. Set equal masses and unit equilibrium length. Three particles at an equilateral equilibrium have Hessian B^T B, rows B_a=sqrt(V''_a) times the signed bond unit vectors at their two endpoints. Nonzero eigenvalues equal those of BB^T, a 3x3 matrix with diagonal 2 kappa_a and off-diagonal sqrt(kappa_a kappa_b)/2 (all positive for the three chosen row directions). For equal kappa, eigenvalues (3/2 kappa,3/2 kappa,3 kappa). Thus internal angular frequencies are (1,1,sqrt(2)) times sqrt(3 kappa/(2m)); three planar rigid-body zero modes. In dimensional variables kappa=4k(k+1)w/L². No logarithmic spacing or prime input is needed for the square-root ratio; it is ordinary triangle symmetry. Unequal well depths leave the exact same equilibrium positions and interaction support but split the degeneracy. At equilibrium total energy is -sum(w). For all tested initial energies E=-sum(w)+.0018, E<-max(w), so no particle can reach arbitrary separation because remaining isolated bond has energy >=-max(w). More specifically if a partition had no cross interaction, its energy would exceed E; hence the trimer remains connected and bounded. This is a strict analytic energy guard for exact dynamics, not a rigorous numerical error enclosure.

Executable prediction: use a calibrated small velocity kick along any of the three independently computed nonzero modes, with identical initial energy within each material family, and measure projected displacement zero crossings. Compare k=2,4,6 equal-depth power controls and eight seeded randomized well-depth controls with k=4. 66 nonlinear velocity-Verlet integrations, 24 time units, dt=.002/.001. No zeta input. All assertions passed twice in the tool sandbox. Maximum relative frequency error .00049335250649, refinement .00006295759435, absolute energy discrepancy 9.15225044e-7, angular momentum discrepancy 6.73072709e-16. Random controls vary upper/lower frequency ratio from 1.43575 to 1.77956 (uniform sqrt(2)); middle/lower from 1.02740 to 1.33901. Same preparation energy does not select the same occupied mode: at least 99.8847% of the time-summed harmonic displacement proxy in the selected mode for all tested kicks. This proxy is not conserved mechanical energy. Absolute energy is held equal only across modes of each material, not across random material families.

Manager handoff: M73's four strict captures establish finite conditional formation; its second injection/removal is an intervention, not autonomous growth. Particle-label retention and confinement do not establish a persistent dimer, and its unstable peaks cannot be used as calibrated trimer eigenfrequencies. X75 gives an independent equilibrium prediction for the same force law, a control for future comparisons rather than an inference about the captured state's stationarity. A physical apparatus can calibrate bond stiffness and use distinct perturbation/receiver channels before looking for any arithmetic structure. The restricted claim that confinement and particle geometry alone fix the full frequency ratio is falsified by stiffness controls. No independently emerging arithmetic spectrum or substantial fundamental discovery; no user notification. Limitations: deliberately prepared equilateral equilibrium, mode-aligned kicks based on predicted eigenvectors, chosen depths and exponent, planar finite dynamics, short observations, same integrator family as manager, no independent lab test or audit. The zero-crossing readout is a finite-time frequency estimate, not proof of global periodicity; no full chaotic captured state replay this cycle. No P1/G1 or Cathedral gate closed and no schedule changes.

## Reproduce (Node.js)
~~~js
function experiment(){
 let seed=751204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const q0=[-.5,-Math.sqrt(3)/6,.5,-Math.sqrt(3)/6,0,Math.sqrt(3)/3],pairs=[[0,1],[0,2],[1,2]],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function modes(k,w){
  let B=pairs.map(([i,j],a)=>{let b=Array(6).fill(0),c=Math.sqrt(4*k*(k+1)*w[a]);for(let d=0;d<2;d++){b[2*i+d]=c*(q0[2*i+d]-q0[2*j+d]);b[2*j+d]=-b[2*i+d]}return b});
  let A=B.map(b=>B.map(c=>dot(b,c))),U=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>+(i===j)));
  for(let n=0;n<50;n++){let p=0,q=1;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(Math.abs(A[i][j])>Math.abs(A[p][q])){p=i;q=j}if(Math.abs(A[p][q])<1e-12)break;
   let t=.5*Math.atan2(2*A[p][q],A[p][p]-A[q][q]),c=Math.cos(t),s=Math.sin(t),R=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>+(i===j)));R[p][p]=R[q][q]=c;R[p][q]=-s;R[q][p]=s;
   let C=A.map(row=>[0,1,2].map(j=>dot(row,R.map(r=>r[j]))));A=[0,1,2].map(i=>[0,1,2].map(j=>dot(R.map(r=>r[i]),C.map(r=>r[j]))));U=U.map(row=>[0,1,2].map(j=>dot(row,R.map(r=>r[j]))));
  }
  return [0,1,2].map(j=>{let lam=A[j][j],vec=q0.map((_,i)=>B.reduce((s,b,a)=>s+b[i]*U[a][j],0)/Math.sqrt(lam));return {lam,vec}}).sort((a,b)=>a.lam-b.lam)
 }
 function run(k,w,m,coeff,dt){
  const q=q0.slice(),v=q.map((_,i)=>.06*m.reduce((s,z,j)=>s+z.vec[i]*coeff[j],0)),g=Array(6).fill(0);let U=0;
  function force(){g.fill(0);U=0;for(let a=0;a<3;a++){let [i,j]=pairs[a],x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],z=(x*x+y*y)/2;if(z>=1)continue;let h=(k-1)/(2*k),C=2*k*2**k*w[a],f=C*(1-z)**(k-1)*((k+1)*z-k*h-1);U+=C*(1-z)**k*(h-z);g[2*i]+=f*x;g[2*i+1]+=f*y;g[2*j]-=f*x;g[2*j+1]-=f*y}}
  function J(){return q.reduce((s,x,i)=>i%2===0?s+x*v[i+1]-q[i+1]*v[i]:s,0)}
  force();let E0=U+dot(v,v)/2,J0=J(),err=0,je=0,old=[0,0,0],cross=[[],[],[]],power=[0,0,0],steps=Math.round(24/dt);
  for(let n=0;n<=steps;n++){
   let z=m.map(a=>dot(a.vec,q.map((x,i)=>x-q0[i])));for(let j=0;j<3;j++){power[j]+=m[j].lam*z[j]*z[j];if(n>0&&old[j]<0&&z[j]>=0)cross[j].push(dt*(n-1-old[j]/(z[j]-old[j])))}old=z;
   if(n%20===0){err=Math.max(err,Math.abs(U+dot(v,v)/2-E0));je=Math.max(je,Math.abs(J()-J0))}
   if(n===steps)break;for(let i=0;i<6;i++){v[i]-=dt*g[i]/2;q[i]+=dt*v[i]}force();for(let i=0;i<6;i++)v[i]-=dt*g[i]/2
  }
  return {E0,err,je,freq:cross.map(c=>c.length>2?2*Math.PI*(c.length-1)/(c.at(-1)-c[0]):null),power:power.map(x=>x/power.reduce((s,y)=>s+y,0))}
 }
 let cases=[2,4,6].map(k=>({k,w:[1,1,1],kind:"uniform-power-"+k}));for(let i=0;i<8;i++)cases.push({k:4,w:Array.from({length:3},()=>.6+.8*rnd()),kind:"random-"+i});
 let max={energy:0,angular:0,frequency:0,refinement:0,orthogonality:0,equalPreparationEnergy:0},rows=[],total=0;
 for(let {k,w,kind} of cases){let m=modes(k,w),target=m.map(a=>Math.sqrt(a.lam));for(let i=0;i<3;i++)for(let j=0;j<3;j++)max.orthogonality=Math.max(max.orthogonality,Math.abs(dot(m[i].vec,m[j].vec)-+(i===j)));
  if(kind.startsWith("uniform")){let ex=[Math.sqrt(6*k*(k+1)),Math.sqrt(6*k*(k+1)),Math.sqrt(12*k*(k+1))];if(target.some((x,i)=>Math.abs(x-ex[i])>1e-10))throw Error("uniform Hessian")}
  let data=[];for(let i=0;i<3;i++){let coeff=[0,0,0];coeff[i]=1;let a=run(k,w,m,coeff,.002),b=run(k,w,m,coeff,.001);total+=2;for(let z of [a,b]){max.energy=Math.max(max.energy,z.err);max.angular=Math.max(max.angular,z.je);max.equalPreparationEnergy=Math.max(max.equalPreparationEnergy,Math.abs(z.E0+w.reduce((s,x)=>s+x,0)-.06**2/2));if(z.E0>=-Math.max(...w))throw Error("not strictly bound")}
   if(!a.freq[i]||!b.freq[i])throw Error("frequency unresolved");max.frequency=Math.max(max.frequency,Math.abs(b.freq[i]/target[i]-1));max.refinement=Math.max(max.refinement,Math.abs(a.freq[i]/b.freq[i]-1));data.push({mode:i,measured:b.freq[i],coarse:a.freq[i],modalProxyFractions:b.power})
  }rows.push({kind,k,w,target,ratio:target.map(x=>x/target[0]),data})
 }
 if(max.energy>1e-6||max.angular>1e-10||max.frequency>.003||max.refinement>.001||max.orthogonality>1e-10||max.equalPreparationEnergy>1e-10)throw Error(JSON.stringify({max,rows}));
 return {seed:751204,total,max,rows}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "seed": 751204,
  "total": 66,
  "max": {
    "energy": 9.152250441957221e-7,
    "angular": 6.730727086790012e-16,
    "frequency": 0.0004933525064902966,
    "refinement": 0.00006295759435026582,
    "orthogonality": 2.914335439641036e-15,
    "equalPreparationEnergy": 1.5781646822699003e-15
  },
  "rows": [
    {
      "kind": "uniform-power-2",
      "k": 2,
      "w": [
        1,
        1,
        1
      ],
      "target": [
        5.999999999999999,
        6,
        8.48528137423857
      ],
      "ratio": [
        1,
        1.0000000000000002,
        1.4142135623730951
      ],
      "data": [
        {
          "mode": 0,
          "measured": 5.999083972572341,
          "coarse": 5.99911093725565,
          "modalProxyFractions": [
            0.999902687662029,
            0.00009731233004744297,
            7.923553780588254e-12
          ]
        },
        {
          "mode": 1,
          "measured": 5.999083505115297,
          "coarse": 5.999110469762297,
          "modalProxyFractions": [
            1.3885640076117818e-26,
            0.9999999812782853,
            1.8721714704788228e-8
          ]
        },
        {
          "mode": 2,
          "measured": 8.484705651596032,
          "coarse": 8.484781975490316,
          "modalProxyFractions": [
            1.7086173185837723e-25,
            5.471924353706768e-26,
            1
          ]
        }
      ]
    },
    {
      "kind": "uniform-power-4",
      "k": 4,
      "w": [
        1,
        1,
        1
      ],
      "target": [
        10.954451150103324,
        10.954451150103324,
        15.49193338482967
      ],
      "ratio": [
        1,
        1,
        1.414213562373095
      ],
      "data": [
        {
          "mode": 0,
          "measured": 10.952360615239204,
          "coarse": 10.952524869692164,
          "modalProxyFractions": [
            0.9993182494946599,
            0.0002632718856363335,
            0.0004184786197038579
          ]
        },
        {
          "mode": 1,
          "measured": 10.95235863437512,
          "coarse": 10.952522888830927,
          "modalProxyFractions": [
            2.146100990754006e-25,
            0.9995809884382639,
            0.0004190115617360734
          ]
        },
        {
          "mode": 2,
          "measured": 15.490170581221214,
          "coarse": 15.490634962297285,
          "modalProxyFractions": [
            1.0328561310774318e-24,
            3.4808023701766226e-25,
            1
          ]
        }
      ]
    },
    {
      "kind": "uniform-power-6",
      "k": 6,
      "w": [
        1,
        1,
        1
      ],
      "target": [
        15.874507866387544,
        15.874507866387546,
        22.44994432064365
      ],
      "ratio": [
        1,
        1.0000000000000002,
        1.414213562373095
      ],
      "data": [
        {
          "mode": 0,
          "measured": 15.871394952682396,
          "coarse": 15.871895168469653,
          "modalProxyFractions": [
            0.9988470165923892,
            0.0003495168753237935,
            0.0008034665322869253
          ]
        },
        {
          "mode": 1,
          "measured": 15.871391182964663,
          "coarse": 15.871891403489801,
          "modalProxyFractions": [
            5.2706817612018505e-25,
            0.9991958723964779,
            0.0008041276035220972
          ]
        },
        {
          "mode": 2,
          "measured": 22.44681981957765,
          "coarse": 22.44823301735431,
          "modalProxyFractions": [
            1.3784279783130118e-24,
            3.8291103108814844e-25,
            1
          ]
        }
      ]
    },
    {
      "kind": "random-0",
      "k": 4,
      "w": [
        0.8936011528596282,
        0.8478180509060621,
        0.9300387913361192
      ],
      "target": [
        10.189361217675268,
        10.468563092026294,
        14.62940135413235
      ],
      "ratio": [
        1,
        1.0274013128386008,
        1.4357525502928523
      ],
      "data": [
        {
          "mode": 0,
          "measured": 10.186893406552148,
          "coarse": 10.187025440816232,
          "modalProxyFractions": [
            0.9994375092264722,
            0.00011406643636696818,
            0.0004484243371607901
          ]
        },
        {
          "mode": 1,
          "measured": 10.46646094437187,
          "coarse": 10.466604161762936,
          "modalProxyFractions": [
            0.00017093375443388687,
            0.9993371354117324,
            0.0004919308338337207
          ]
        },
        {
          "mode": 2,
          "measured": 14.627488322088066,
          "coarse": 14.627879305423669,
          "modalProxyFractions": [
            1.2255443979872113e-7,
            1.1217253700565632e-7,
            0.9999997652730233
          ]
        }
      ]
    },
    {
      "kind": "random-1",
      "k": 4,
      "w": [
        1.008003132045269,
        1.0022220296785236,
        0.6128050226718187
      ],
      "target": [
        9.03055170976147,
        10.982340142882771,
        14.748632828389475
      ],
      "ratio": [
        1,
        1.2161316933727913,
        1.6331928881429372
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.026184407269264,
          "coarse": 9.026276161598293,
          "modalProxyFractions": [
            0.9995613652383969,
            5.392685525331191e-8,
            0.0004385808347479186
          ]
        },
        {
          "mode": 1,
          "measured": 10.980231426028894,
          "coarse": 10.980396945947398,
          "modalProxyFractions": [
            0.0001254426582332016,
            0.9993309966965404,
            0.0005435606452266124
          ]
        },
        {
          "mode": 2,
          "measured": 14.746560852298952,
          "coarse": 14.746961498399552,
          "modalProxyFractions": [
            0.0000011225670905938227,
            4.248754989596083e-9,
            0.9999988731841545
          ]
        }
      ]
    },
    {
      "kind": "random-2",
      "k": 4,
      "w": [
        0.6692171873524785,
        0.927632262557745,
        0.880688308738172
      ],
      "target": [
        9.299915079815486,
        10.412534135665641,
        14.194955222386634
      ],
      "ratio": [
        1,
        1.1196375500530087,
        1.5263532086648115
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.29625754318527,
          "coarse": 9.296357821539335,
          "modalProxyFractions": [
            0.999552854309066,
            0.000012863350918521326,
            0.00043428234001543137
          ]
        },
        {
          "mode": 1,
          "measured": 10.410337043171682,
          "coarse": 10.410478062779688,
          "modalProxyFractions": [
            0.00017811699283716887,
            0.9992587299390125,
            0.0005631530681501708
          ]
        },
        {
          "mode": 2,
          "measured": 14.19286445917565,
          "coarse": 14.193221638037437,
          "modalProxyFractions": [
            0.0000011441466064230748,
            3.004454112499449e-7,
            0.9999985554079823
          ]
        }
      ]
    },
    {
      "kind": "random-3",
      "k": 4,
      "w": [
        0.6959567841142416,
        0.8549321362748742,
        0.9029873132705688
      ],
      "target": [
        9.420924957585322,
        10.267828638251748,
        14.08680465487446
      ],
      "ratio": [
        1,
        1.0898960223629142,
        1.495267685317074
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.417575670268256,
          "coarse": 9.417679962018541,
          "modalProxyFractions": [
            0.9995307488307515,
            0.000024328942100842472,
            0.0004449222271475972
          ]
        },
        {
          "mode": 1,
          "measured": 10.265603088967886,
          "coarse": 10.26573819893909,
          "modalProxyFractions": [
            0.0001974233600939147,
            0.999234538599869,
            0.0005680380400370614
          ]
        },
        {
          "mode": 2,
          "measured": 14.084728104211894,
          "coarse": 14.085077156555505,
          "modalProxyFractions": [
            9.182774969945157e-7,
            3.042871680867295e-7,
            0.9999987774353349
          ]
        }
      ]
    },
    {
      "kind": "random-4",
      "k": 4,
      "w": [
        1.1464760718867182,
        0.6724116180092096,
        1.3373211579397322
      ],
      "target": [
        9.513660612427497,
        12.139889401496143,
        16.34340119818065
      ],
      "ratio": [
        1,
        1.2760481896566773,
        1.717887768335104
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.509345206873943,
          "coarse": 9.509452691088063,
          "modalProxyFractions": [
            0.9995470508860729,
            0.000021280564362016602,
            0.00043166854956494077
          ]
        },
        {
          "mode": 1,
          "measured": 12.13791925281595,
          "coarse": 12.13814280598714,
          "modalProxyFractions": [
            0.00008777137202774158,
            0.9994792828396614,
            0.0004329457883110326
          ]
        },
        {
          "mode": 2,
          "measured": 16.34146298797319,
          "coarse": 16.342008263781256,
          "modalProxyFractions": [
            7.454997064466543e-7,
            0.0000024484067750347256,
            0.9999968060935185
          ]
        }
      ]
    },
    {
      "kind": "random-5",
      "k": 4,
      "w": [
        0.6892740108072758,
        1.2116933589801193,
        1.2772107612341643
      ],
      "target": [
        9.627660752616313,
        12.212296804412455,
        16.33023135650313
      ],
      "ratio": [
        1,
        1.2684594023624864,
        1.6961785189684209
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.623406470682982,
          "coarse": 9.623517877741563,
          "modalProxyFractions": [
            0.9995845060561882,
            0.0000026857910531171174,
            0.0004128081527587722
          ]
        },
        {
          "mode": 1,
          "measured": 12.210416923686305,
          "coarse": 12.210644360998756,
          "modalProxyFractions": [
            0.00009142871117257683,
            0.9994586835205964,
            0.0004498877682309655
          ]
        },
        {
          "mode": 2,
          "measured": 16.328377349667605,
          "coarse": 16.32892129710532,
          "modalProxyFractions": [
            7.74855865715131e-7,
            3.1242410239494636e-7,
            0.9999989127200318
          ]
        }
      ]
    },
    {
      "kind": "random-6",
      "k": 4,
      "w": [
        0.6311976755037904,
        1.2996723249554636,
        1.2655508710071444
      ],
      "target": [
        9.263516571496071,
        12.403972513033219,
        16.48502550984249
      ],
      "ratio": [
        1,
        1.3390133668244693,
        1.779564529583406
      ],
      "data": [
        {
          "mode": 0,
          "measured": 9.25894639237661,
          "coarse": 9.259045538317766,
          "modalProxyFractions": [
            0.9993839632500219,
            4.969064412264269e-7,
            0.0006155398435368594
          ]
        },
        {
          "mode": 1,
          "measured": 12.4021281723754,
          "coarse": 12.40236648993065,
          "modalProxyFractions": [
            0.00007747880356838968,
            0.9994747377361795,
            0.00044778346025211733
          ]
        },
        {
          "mode": 2,
          "measured": 16.483170327506976,
          "coarse": 16.48372986161312,
          "modalProxyFractions": [
            5.231484180974599e-7,
            8.551987477142039e-8,
            0.9999993913317071
          ]
        }
      ]
    },
    {
      "kind": "random-7",
      "k": 4,
      "w": [
        1.2524175453931092,
        1.3035998435691,
        1.118471234291792
      ],
      "target": [
        11.806206223880096,
        12.386368787345333,
        17.17875264923889
      ],
      "ratio": [
        1,
        1.049140473447919,
        1.4550612045461218
      ],
      "data": [
        {
          "mode": 0,
          "measured": 11.803883147261471,
          "coarse": 11.804088586341402,
          "modalProxyFractions": [
            0.9996556221423872,
            0.00002765171600692038,
            0.0003167261416058525
          ]
        },
        {
          "mode": 1,
          "measured": 12.38459556388134,
          "coarse": 12.384832991959287,
          "modalProxyFractions": [
            0.00014894942970530105,
            0.9994847526549634,
            0.00036629791533124284
          ]
        },
        {
          "mode": 2,
          "measured": 17.177206965997733,
          "coarse": 17.177840294392666,
          "modalProxyFractions": [
            2.9051579254641917e-7,
            9.384082840108558e-8,
            0.999999615643379
          ]
        }
      ]
    }
  ]
}
~~~
