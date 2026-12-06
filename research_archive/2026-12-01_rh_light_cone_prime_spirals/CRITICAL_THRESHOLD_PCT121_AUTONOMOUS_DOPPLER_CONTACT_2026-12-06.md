# PCT121 — autonomous moving contact with an internal oscillator
2026-12-06. Critical threshold lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model conservation identities and executed numerical certificate. P1/G1 OPEN. Manager handoff.

Preflight: AGENTS.md, state, research log, continuity and protocol inspected (large records excerpted), board P-M121 tail and search for anomalous Doppler / internal oscillator / moving oscillator; CI run 47689973946 PASS predates this work. PCT120 commit 79aeeae1a2360b2a7ca7eddfb523d9f37884cb6f read; PCT80 local nonlinear ring and I97 moving coupling with free geometry oscillator checked for overlap. P-M121 assigns this lane moving-contact work. Distinct here: contact carries its own harmonic degree of freedom and autonomously translates along a periodic guide, with signed wave momentum transfer. Full historical archive inspection incomplete. No Cathedral native operator or gate substitution, no workflow or schedule changes.

Hypothesis: a moving contact may spontaneously amplify internal and field motion through a Doppler resonance, without imposed drive or arithmetic amplitudes. Does this select a universal speed or independently generated logarithmic frequencies? Model in dimensionless length (ring radius), mass (contact mass), time (chosen reference frequency inverse), with modal coordinate normalization to unit mass. Real contact coordinate q, momentum p, internal coordinate x and velocity u, complex mode Z_k=y_k+i z_k with independent positive lab frequency w_k. Hamiltonian H=p²/(2M)+(u²+Omega² x²)/2+sum_k[(|Zdot|²+w_k²|Z|²)/2 + a_k x Re(Z_k exp(-ikq))]. Symmetry q->q+b, Z_k->exp(ikb) Z_k conserves J=p+sum_k k Im(conj(Z_k) Zdot_k). Both are directly measured, not eliminated. Finite periodic guide with selected dispersion laws, modal representation; not a validated local elastic PDE for randomized control. For the chosen couplings the potential is bounded below: Schur complement Omega²-sum a_k²/w_k²>0. No arithmetic input.

Linearize about p=Mv, q=vt, x=Z=0. With W=Z exp(-ikvt), Wddot+2ikv Wdot+(w²-k²v²)W=-a x; xddot+Omega² x=-a Re W. For one mode exact characteristic polynomial (s²+Omega²)[(s²+w²-k²v²)²+4k²v²s²]-a²(s²+w²-k²v²)=0. At kv=w+Omega, positive lab wave and opposite signed comoving oscillator roots meet at s=-iOmega. Expanding the resonant factors gives 4Omega*w*epsilon²=a²/2+O(a³) for epsilon=O(a), hence positive real growth rate a/sqrt(8Omega*w)+O(a²). This is a weak-coupling anomalous Doppler instability, not a universal lower critical speed: each k has its own resonance, and other resonances can occur. Autonomous recoil alters v; cannot extrapolate frozen-v growth forever. Physical test: independently measure internal and lab frequencies, then predict resonant contact speed and growth rate before release. Vary material at unchanged contact oscillator; predicted resonance shifts, so no fixed arithmetic threshold follows. Measure actual rotor recoil and wave energy, not only eigenvalues.

Executed pilot 15 trajectories to t=650; nonzero growth at each tuned speed but transfer remained small, early log-envelope slope biased by initial transient. Extended 15 trajectories to t=1400, fit t=350..500, three material controls, detuning ±.15, zero coupling, halved timestep, halved coupling and four-mode comparison. All extended assertions passed in local JS sandbox; no independent CI/lab replay. Speed is deliberately prepared from the resonance relation; frequency selection is conditional, not spontaneous approach to resonance. Seed, dispersion, contact width, oscillator, speed and initial seed perturbation chosen by investigator; zero perturbation is exact invariant orbit. One random realization, four-mode cutoff, finite duration, no infinite guide limit or thermalization; no arithmetic-spectrum measurement or RH claim. Not a fundamental new discovery: scoped conventional Doppler instability with reciprocal recoil. Next: independently derive a sweep/recoil capture bound or compare genuine broadband preparations without resonant speed tuning, avoiding further repetitive band edge or single resonance sweeps; stop this family if no independent frequency-selection mechanism.

## Executed replay (Node.js)
```js
function experiment(){
const Omega=.9,g=.06,M=1,N=4,seed=121,dt=.025;
let sd=seed;function rnd(){sd=(Math.imul(sd,1664525)+1013904223)>>>0;return sd/4294967296}
const profiles={uniform:Array.from({length:N},(_,i)=>Math.hypot(1,Math.sqrt(.5)*(i+1))),power:Array.from({length:N},(_,i)=>Math.hypot(1,.7*(i+1)**1.3)),random:Array.from({length:N},(_,i)=>Math.hypot(1,.7*(i+1))*(.85+.3*rnd()))};
function run(kind,indices,v,step=dt,coupling=g){
 const w=indices.map(k=>profiles[kind][k-1]),a=indices.map(k=>coupling*Math.exp(-.06*k*k)),n=w.length;
 let q=0,p=M*v,x=1e-6,u=0,y=new Float64Array(n),z=y.slice(),dy=y.slice(),dz=y.slice(),fy=y.slice(),fz=y.slice(),fp=0,fx=0;
 function force(){fp=0;fx=-Omega*Omega*x;for(let j=0;j<n;j++){let k=indices[j],c=Math.cos(k*q),s=Math.sin(k*q);fx-=a[j]*(y[j]*c+z[j]*s);fp-=a[j]*x*k*(z[j]*c-y[j]*s);fy[j]=-w[j]*w[j]*y[j]-a[j]*x*c;fz[j]=-w[j]*w[j]*z[j]-a[j]*x*s}}
 function ledger(){let H=p*p/(2*M)+(u*u+Omega*Omega*x*x)/2,J=p,E=[];for(let j=0;j<n;j++){let e=(dy[j]**2+dz[j]**2+w[j]**2*(y[j]**2+z[j]**2))/2;E.push(e);H+=e+a[j]*x*(y[j]*Math.cos(indices[j]*q)+z[j]*Math.sin(indices[j]*q));J+=indices[j]*(y[j]*dz[j]-z[j]*dy[j])}return [H,J,E]}
 let [H0,J0]=ledger(),errH=0,errJ=0,pts=[],peakE=0,minV=v,peakAt=0,peakMode=null;force();
 let steps=Math.round(1400/step),sample=Math.round(2/step);for(let it=1;it<=steps;it++){p+=step*fp/2;u+=step*fx/2;for(let j=0;j<n;j++){dy[j]+=step*fy[j]/2;dz[j]+=step*fz[j]/2;y[j]+=step*dy[j];z[j]+=step*dz[j]}q+=step*p/M;x+=step*u;force();p+=step*fp/2;u+=step*fx/2;for(let j=0;j<n;j++){dy[j]+=step*fy[j]/2;dz[j]+=step*fz[j]/2}
 if(it%sample===0){let t=it*step,[H,J,E]=ledger();errH=Math.max(errH,Math.abs(H-H0));errJ=Math.max(errJ,Math.abs(J-J0));let et=E.reduce((s,e)=>s+e,0);if(et>peakE){peakE=et;peakAt=t;peakMode=E;}minV=Math.min(minV,p/M);pts.push([t,Math.log(Math.hypot(x,u/Omega)),p/M,E]);}}
 const f=pts.filter(r=>r[0]>=350&&r[0]<=500),mt=f.reduce((s,r)=>s+r[0],0)/f.length,ml=f.reduce((s,r)=>s+r[1],0)/f.length;
 const slope=f.reduce((s,r)=>s+(r[0]-mt)*(r[1]-ml),0)/f.reduce((s,r)=>s+(r[0]-mt)**2,0);
 if(errH>2e-5||errJ>1e-9)throw Error("conservation "+errH+" "+errJ);
 return {kind,indices,v,step,coupling,slope,peakE,peakAt,peakMode,minV,errH,errJ,final:pts.at(-1),growthPrediction:indices.length===1?a[0]/Math.sqrt(8*Omega*w[0]):null}
}
let rows=[];for(let kind of Object.keys(profiles)){let v=(profiles[kind][1]+Omega)/2;for(let d of [-.15,0,.15])rows.push(run(kind,[2],v+d));rows.push(run(kind,[1,2,3,4],v));}
let v=(profiles.uniform[1]+Omega)/2;rows.push(run("uniform",[2],v,dt/2));rows.push(run("uniform",[2],v,dt,0));rows.push(run("uniform",[2],v,dt,g/2));
for(let i=0;i<12;i+=4){let [lo,on,hi,multi]=rows.slice(i,i+4);if(Math.abs(lo.slope)>1e-3||Math.abs(hi.slope)>1e-3||Math.abs(on.slope/on.growthPrediction-1)>.03||!(on.peakE>1e-3)||!(multi.peakMode[1]/multi.peakE>.9))throw Error("resonance discriminator "+i)}
if(Math.abs(rows[12].slope/rows[1].slope-1)>.01||Math.abs(rows[12].peakE/rows[1].peakE-1)>.02||rows[13].peakE!==0||Math.abs(rows[14].slope/rows[14].growthPrediction-1)>.05)throw Error("refinement/null");
return {profiles,rows}
}
console.log(JSON.stringify(experiment(),null,2));
```

## Complete extended measurements
```json
{
  "profiles": {
    "uniform": [
      1.224744871391589,
      1.7320508075688772,
      2.345207879911715,
      3
    ],
    "power": [
      1.2206555615733703,
      1.9926877503413272,
      3.0863137912644385,
      4.360228228700135
    ],
    "random": [
      1.141176901854322,
      1.5933515002951786,
      2.444029640492925,
      2.658214097080993
    ]
  },
  "rows": [
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.1660254037844386,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.0000021502641460407606,
      "peakE": 6.270481987688022e-15,
      "peakAt": 620,
      "peakMode": [
        6.270481987688022e-15
      ],
      "minV": 1.1660254037844386,
      "errH": 8.326672684688674e-15,
      "errJ": 7.105427357601002e-15,
      "final": [
        1400,
        -13.812508885598561,
        1.1660254037844386,
        [
          4.487997850402865e-15
        ]
      ],
      "growthPrediction": 0.013365155401815295
    },
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.3160254037844386,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.01336575030589919,
      "peakE": 0.02344836273416326,
      "peakAt": 980,
      "peakMode": [
        0.02344836273416326
      ],
      "minV": 1.2889496808436685,
      "errH": 0.0000027569351311873547,
      "errJ": 8.681944052568724e-14,
      "final": [
        1400,
        -7.0306220965418635,
        1.3160246911375992,
        [
          6.171742640005112e-7
        ]
      ],
      "growthPrediction": 0.013365155401815295
    },
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.4660254037844385,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.0000027990124121649943,
      "peakE": 8.190309287347195e-15,
      "peakAt": 1378,
      "peakMode": [
        8.190309287347195e-15
      ],
      "minV": 1.4660254037844385,
      "errH": 1.354472090042691e-14,
      "errJ": 9.325873406851315e-15,
      "final": [
        1400,
        -13.810739271577292,
        1.4660254037844385,
        [
          6.279488058966007e-15
        ]
      ],
      "growthPrediction": 0.013365155401815295
    },
    {
      "kind": "uniform",
      "indices": [
        1,
        2,
        3,
        4
      ],
      "v": 1.3160254037844386,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.013368908594580673,
      "peakE": 0.02368168860696874,
      "peakAt": 980,
      "peakMode": [
        0.00003113272714759929,
        0.023647024918926552,
        0.0000032910817860915324,
        2.398791084976361e-7
      ],
      "minV": 1.2886916306955878,
      "errH": 0.000002742431982727389,
      "errJ": 9.747758156208874e-14,
      "final": [
        1400,
        -7.033237637428403,
        1.3160247029318264,
        [
          7.987412395335574e-10,
          6.063418657154199e-7,
          6.251219865901251e-11,
          4.469136347761186e-12
        ]
      ],
      "growthPrediction": null
    },
    {
      "kind": "power",
      "indices": [
        2
      ],
      "v": 1.2963438751706637,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.0000016988848680285174,
      "peakE": 6.240696483740576e-15,
      "peakAt": 620,
      "peakMode": [
        6.240696483740576e-15
      ],
      "minV": 1.2963438751706637,
      "errH": 7.993605777301127e-15,
      "errJ": 6.217248937900877e-15,
      "final": [
        1400,
        -13.813211684847467,
        1.2963438751706637,
        [
          3.860359785763729e-15
        ]
      ],
      "growthPrediction": 0.012460477949428686
    },
    {
      "kind": "power",
      "indices": [
        2
      ],
      "v": 1.4463438751706637,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.01246089145400164,
      "peakE": 0.024997950610943148,
      "peakAt": 1050,
      "peakMode": [
        0.024997950610943148
      ],
      "minV": 1.421254273362112,
      "errH": 0.0000034310410814697434,
      "errJ": 1.290079154614432e-13,
      "final": [
        1400,
        -5.833722212777755,
        1.4463360919243566,
        [
          0.000007754812891499692
        ]
      ],
      "growthPrediction": 0.012460477949428686
    },
    {
      "kind": "power",
      "indices": [
        2
      ],
      "v": 1.5963438751706636,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.000002474792580763892,
      "peakE": 8.133658150698076e-15,
      "peakAt": 178,
      "peakMode": [
        8.133658150698076e-15
      ],
      "minV": 1.5963438751706636,
      "errH": 1.2878587085651816e-14,
      "errJ": 7.993605777301127e-15,
      "final": [
        1400,
        -13.811482042159582,
        1.5963438751706636,
        [
          6.211951150723569e-15
        ]
      ],
      "growthPrediction": 0.012460477949428686
    },
    {
      "kind": "power",
      "indices": [
        1,
        2,
        3,
        4
      ],
      "v": 1.4463438751706637,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.012468755428787004,
      "peakE": 0.025284662340328133,
      "peakAt": 1050,
      "peakMode": [
        0.000032016930172537,
        0.02523012493634265,
        0.000019315510849872868,
        0.000003204962963075676
      ],
      "minV": 1.4209741097872224,
      "errH": 0.000003474455503083007,
      "errJ": 7.882583474838611e-14,
      "final": [
        1400,
        -5.8443198439279245,
        1.4463363459192191,
        [
          1.0446244809223393e-8,
          0.000007490965952603714,
          3.626086196981797e-9,
          6.1066445842095e-10
        ]
      ],
      "growthPrediction": null
    },
    {
      "kind": "random",
      "indices": [
        2
      ],
      "v": 1.0966757501475894,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.0000021792147997330675,
      "peakE": 6.278722616380579e-15,
      "peakAt": 1378,
      "peakMode": [
        6.278722616380579e-15
      ],
      "minV": 1.0966757501475894,
      "errH": 8.548717289613705e-15,
      "errJ": 7.771561172376096e-15,
      "final": [
        1400,
        -13.812153168987463,
        1.0966757501475894,
        [
          4.883726761672704e-15
        ]
      ],
      "growthPrediction": 0.013934729084809954
    },
    {
      "kind": "random",
      "indices": [
        2
      ],
      "v": 1.2466757501475894,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.013935278315014364,
      "peakE": 0.02245755203303893,
      "peakAt": 942,
      "peakMode": [
        0.02245755203303893
      ],
      "minV": 1.2184871861224986,
      "errH": 0.000002440571050810192,
      "errJ": 8.881784197001252e-14,
      "final": [
        1400,
        -7.786417705917787,
        1.2466755927243172,
        [
          1.254165342769232e-7
        ]
      ],
      "growthPrediction": 0.013934729084809954
    },
    {
      "kind": "random",
      "indices": [
        2
      ],
      "v": 1.3966757501475893,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.0000030514696522068822,
      "peakE": 8.221476528387814e-15,
      "peakAt": 558,
      "peakMode": [
        8.221476528387814e-15
      ],
      "minV": 1.3966757501475893,
      "errH": 1.4210854715202004e-14,
      "errJ": 1.021405182655144e-14,
      "final": [
        1400,
        -13.8101867025355,
        1.3966757501475893,
        [
          6.305822291076211e-15
        ]
      ],
      "growthPrediction": 0.013934729084809954
    },
    {
      "kind": "random",
      "indices": [
        1,
        2,
        3,
        4
      ],
      "v": 1.2466757501475894,
      "step": 0.025,
      "coupling": 0.06,
      "slope": 0.013940487138758142,
      "peakE": 0.02273284471420433,
      "peakAt": 942,
      "peakMode": [
        0.00003251804048464435,
        0.02268297838990453,
        0.00001711048551844747,
        2.3779829670719457e-7
      ],
      "minV": 1.2181561028624746,
      "errH": 0.0000024101756904704175,
      "errJ": 1.021405182655144e-13,
      "final": [
        1400,
        -7.7932210187164985,
        1.2466755966039567,
        [
          1.7716780947179716e-10,
          1.2215192682995805e-7,
          5.633768567494589e-11,
          8.76420943769744e-13
        ]
      ],
      "growthPrediction": null
    },
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.3160254037844386,
      "step": 0.0125,
      "coupling": 0.06,
      "slope": 0.013364300733518185,
      "peakE": 0.023547282192928138,
      "peakAt": 980,
      "peakMode": [
        0.023547282192928138
      ],
      "minV": 1.2888354470045345,
      "errH": 6.919250876702421e-7,
      "errJ": 2.602362769721367e-13,
      "final": [
        1400,
        -7.029373112308476,
        1.3160246874922428,
        [
          6.203327408098073e-7
        ]
      ],
      "growthPrediction": 0.013365155401815295
    },
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.3160254037844386,
      "step": 0.025,
      "coupling": 0,
      "slope": -2.362565897200862e-9,
      "peakE": 0,
      "peakAt": 0,
      "peakMode": null,
      "minV": 1.3160254037844386,
      "errH": 1.1102230246251565e-16,
      "errJ": 0,
      "final": [
        1400,
        -13.815514368646182,
        1.3160254037844386,
        [
          0
        ]
      ],
      "growthPrediction": 0
    },
    {
      "kind": "uniform",
      "indices": [
        2
      ],
      "v": 1.3160254037844386,
      "step": 0.025,
      "coupling": 0.03,
      "slope": 0.006632865231782738,
      "peakE": 0.000026156589906895574,
      "peakAt": 1400,
      "peakMode": [
        0.000026156589906895574
      ],
      "minV": 1.3159952013504317,
      "errH": 3.0897486791303663e-9,
      "errJ": 2.2648549702353193e-13,
      "final": [
        1400,
        -5.153438203490554,
        1.3159952013504317,
        [
          0.000026156589906895574
        ]
      ],
      "growthPrediction": 0.006682577700907647
    }
  ]
}
```
