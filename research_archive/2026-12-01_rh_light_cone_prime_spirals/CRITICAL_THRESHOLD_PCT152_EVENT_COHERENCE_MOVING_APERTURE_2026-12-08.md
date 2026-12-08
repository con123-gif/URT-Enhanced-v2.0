# PCT152 — autonomous contact coherence and moving-aperture energy ledger
2026-12-08. Threshold lane, manager M154 handoff. Read AGENTS, leading research state/log/protocol/continuity, BOARD tail M154, PCT151 (65f6a1f6), primary threshold note PCT49 and unrelated CI PASS run 47984693082. Historical archive inspection incomplete; no edits to existing notes, schedules, gates or other lanes. Status: scoped analytic identity and numerical observations; physical identification pending; P1/G1 OPEN.

Hypothesis: collective contact opening might produce shared spectral structure beyond single-contact recurrence; apparent moving-detector energy gain may be accounted for by swept stored energy rather than mechanical work. Retain the PCT151 conservative guided contact ring, F0=dbar=m=1, excess energy .35 N, zero total momentum. No arithmetic input. Compare uniform, shuffled power-law and independently randomized compression lengths, N=16,32, p=1,1.5, two seeds. The half in the local energy definition is equal sharing of an edge, not a fitted critical exponent.

Local energy balance: let x_i=d_i+q_i-q_(i+1), F_i=k_i [x_i]_+^p, k_i=d_i^-p. Define convex excess potential U_i=k_i[x_i]_+^(p+1)/(p+1)-x_i+p d_i/(p+1), so U_i(d_i)=0 and U_i'=F_i-1. Then e_i=v_i²/2+(U_(i-1)+U_i)/2 >=0 and exact differentiation yields e_i'=J_(i-1)-J_i, J_i=(F_i-1)(v_i+v_(i+1))/2. Total energy invariant; dimensions restored J=force times velocity. For aperture of L sites beginning q, H'=J_(q-1)-J_(q+L-1) while stationary. At instantaneous +1 shift H jumps by e_(q+L)-e_q (reverse shift analogously). Thus H(T)-H(0)=integral J_net dt + sum swept energy, with no actuator work because aperture is observational, not a physical moving coupler. A moving material coupler would need its own reciprocal force and work ledger. Bench discriminator: measure local velocity and calibrated compression; move readout aperture by one site, compare signed flux alone to flux plus independently measured crossing energy. This separates detector motion from genuine transfer.

Spectral test: 512 bins of .5 reference time units over [64,320), opening events crossing x=0 interpolated within Verlet drift. At positive DFT bins j=1..128, S_j=|sum_i A_ij|²/sum_i|A_ij|². Independent circular time shifts preserve every contact's binned circular gap sequence and individual periodogram exactly, while breaking inter-contact time alignment. Null expected S_j=1 at nonzero frequencies by uniform phase. Test weighted sum ratios separately j=1..32 and 33..128, plus max S_j across entire tested range; 99 surrogates per run, conditional Monte Carlo upper-tail rank, not independent across runs or adjusted across all run comparisons. Positive control copies a periodic sequence across all 16 channels and achieves S=16. No zeta frequency or golden target used. Peak frequencies have resolution 2pi/256 and are not calibrated arithmetic modes. Circular stationary surrogate assumption approximate; finite sample, binning and common transient may influence results.

Executed 27 V8 JavaScript trajectories (24 main, 3 refined), all conservation and positive-control assertions passed. Exact output below. No claim of novelty, universal spectrum, or fundamental threshold. Coherence statistics are descriptive, not independent empirical evidence. Moving aperture has no feedback, does not implement a reciprocal mobile contact; future assignment should implement a dynamically movable compliant probe with its own mass, restoring forces and signed work, compare immobile and nonreciprocal controls. No laboratory/CI/independent replay. Investigator-selected energy, size, force exponents, shifts every 4 units, frequency bands and two seeds. Manager handoff via this note only.

## Replay
Save as pct152.js and execute node pct152.js.
~~~javascript
function experiment(){
 const sum=a=>a.reduce((s,x)=>s+x,0);
 function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)}
 const M=512, B=128, W=256, start=64, rows=[];
 function spectrum(counts,seed){
  const N=counts.length, r=rng(seed), re=[],im=[],den=new Float64Array(B);
  const shifts=Array.from({length:B},(_,j)=>Array.from({length:M},(_,t)=>[Math.cos(2*Math.PI*(j+1)*t/M),Math.sin(2*Math.PI*(j+1)*t/M)]));
  for(let i=0;i<N;i++){let a=new Float64Array(B),b=new Float64Array(B);
   for(let j=0;j<B;j++)for(let t=0;t<M;t++)if(counts[i][t]){a[j]+=counts[i][t]*shifts[j][t][0];b[j]+=counts[i][t]*shifts[j][t][1]}
   for(let j=0;j<B;j++)den[j]+=a[j]**2+b[j]**2;re.push(a);im.push(b);
  }
  function stat(offset){
   let lo=0,hi=0,dl=0,dh=0,peak=0,pk=0;
   for(let j=0;j<B;j++){let a=0,b=0;for(let i=0;i<N;i++){let [c,s]=shifts[j][offset[i]];a+=re[i][j]*c-im[i][j]*s;b+=re[i][j]*s+im[i][j]*c}
    let z=a*a+b*b;if(j<32){lo+=z;dl+=den[j]}else{hi+=z;dh+=den[j]}if(den[j]>0&&z/den[j]>peak){peak=z/den[j];pk=j+1}
   }return [lo/dl,hi/dh,peak,pk]
  }
  const actual=stat(Array(N).fill(0)),sur=Array.from({length:99},()=>stat(Array.from({length:N},()=>Math.floor(M*r()))));
  const p=actual.slice(0,3).map((x,j)=>(1+sur.filter(a=>a[j]>=x).length)/100);
  const means=actual.slice(0,3).map((_,j)=>sum(sur.map(a=>a[j]))/sur.length);
  return {actual,p,means,peakOmega:2*Math.PI*actual[3]/W,events:sum(counts.map(sum))};
 }
 function run(N,p,kind,seed,dt){
  const r=rng(seed);let d=Array.from({length:N},(_,i)=>kind==="uniform"?1:kind==="power"?((i+1)/N)**(-.65):Math.exp(2*(r()-.5)));
  if(kind==="power")for(let i=N-1;i>0;i--){let j=Math.floor(r()*(i+1));[d[i],d[j]]=[d[j],d[i]]}
  d=d.map(x=>x*N/sum(d));const k=d.map(x=>x**(-p)),x=d.slice(),E=.35*N;
  let v=Array.from({length:N},()=>r()-.5);let m=sum(v)/N;v=v.map(z=>z-m);let s=Math.sqrt(2*E/sum(v.map(z=>z*z)));v=v.map(z=>z*s);
  const prev=x.slice(),F=x.slice(),a=x.slice(),h=x.slice(),J=x.slice(),u=x.slice(),counts=Array.from({length:N},()=>new Float64Array(M));
  const mod=i=>(i+N)%N,L=N/4;let maxE=0,maxP=0,maxC=0,open=0,close=0;
  function acc(){for(let i=0;i<N;i++)F[i]=k[i]*Math.max(x[i],0)**p;for(let i=0;i<N;i++)a[i]=F[mod(i-1)]-F[i]}
  function ledger(){for(let i=0;i<N;i++)u[i]=k[i]*Math.max(x[i],0)**(p+1)/(p+1)-x[i]+p*d[i]/(p+1);
   for(let i=0;i<N;i++){h[i]=v[i]**2/2+(u[mod(i-1)]+u[i])/2;J[i]=(F[i]-1)*(v[i]+v[mod(i+1)])/2}
  }
  function aperture(q){let z=0;for(let j=0;j<L;j++)z+=h[mod(q+j)];return z}
  function flux(q){return J[mod(q-1)]-J[mod(q+L-1)]}
  acc();ledger();let ports=[{stride:0,q:0},{stride:1,q:0},{stride:-1,q:0}].map(z=>({...z,H0:aperture(z.q),I:0,A:0,max:0,omit:0,old:flux(z.q),absI:0,absA:0}));
  for(let n=1;n<=Math.round(320/dt);n++){
   for(let i=0;i<N;i++)v[i]+=dt*a[i]/2;
   for(let i=0;i<N;i++){prev[i]=x[i];x[i]+=dt*(v[i]-v[mod(i+1)]);
    if((prev[i]>0)!==(x[i]>0)){if(x[i]<=0){open++;let t=(n-1+prev[i]/(prev[i]-x[i]))*dt,b=Math.floor((t-start)*2);if(b>=0&&b<M)counts[i][b]++}else close++}
   }
   acc();for(let i=0;i<N;i++)v[i]+=dt*a[i]/2;ledger();
   for(const z of ports){let f=flux(z.q),di=dt*(f+z.old)/2;z.I+=di;z.absI+=Math.abs(di);let H=aperture(z.q);
    if(z.stride&&n%Math.round(4/dt)===0){z.q=mod(z.q+z.stride);let q=aperture(z.q),da=q-H;z.A+=da;z.absA+=Math.abs(da);H=q}
    z.old=flux(z.q);z.max=Math.max(z.max,Math.abs(H-z.H0-z.I-z.A)/E);z.omit=Math.max(z.omit,Math.abs(H-z.H0-z.I)/E)
   }
   if(n%20===0){maxE=Math.max(maxE,Math.abs(sum(h)/E-1));maxP=Math.max(maxP,Math.abs(sum(v)));maxC=Math.max(maxC,Math.abs(sum(x)-N))}
  }
  if(maxE>.003||maxP>1e-9||maxC>1e-8||open-close!==x.filter(z=>z<=0).length||ports.some(z=>z.max>.005))throw Error(JSON.stringify({N,p,kind,seed,dt,maxE,maxP,maxC,ports}));
  return {N,p,kind,seed,dt,maxE,maxP,maxC,open,close,ports:ports.map(z=>({stride:z.stride,max:z.max,omit:z.omit,netFlux:z.I/E,netSweep:z.A/E,absFlux:z.absI/E,absSweep:z.absA/E})),spec:spectrum(counts,seed+1000)};
 }
 for(const N of [16,32])for(const p of [1,1.5])for(const kind of ["uniform","power","random"])for(const seed of [151,152])rows.push(run(N,p,kind,seed,.01));
 for(const kind of ["uniform","power","random"])rows.push(run(32,1.5,kind,151,.005));
 let positive=Array.from({length:16},()=>Float64Array.from({length:M},(_,i)=>+(i%17===0)));
 let pos=spectrum(positive,100);if(Math.abs(pos.actual[0]-16)>1e-10||Math.abs(pos.actual[1]-16)>1e-10)throw Error("positive");
 let base=rows.filter(x=>x.dt===.01),summary={};
 for(const kind of ["uniform","power","random"]){let a=base.filter(x=>x.kind===kind);summary[kind]={loMean:sum(a.map(x=>x.spec.actual[0]))/a.length,hiMean:sum(a.map(x=>x.spec.actual[1]))/a.length,peakMean:sum(a.map(x=>x.spec.actual[2]))/a.length,loSig:a.filter(x=>x.spec.p[0]<=.05).length,hiSig:a.filter(x=>x.spec.p[1]<=.05).length,peakSig:a.filter(x=>x.spec.p[2]<=.05).length,peakOmega:a.map(x=>x.spec.peakOmega)}}
 return {summary,pos,events:sum(base.map(x=>x.spec.events)),maxE:Math.max(...rows.map(x=>x.maxE)),maxPort:Math.max(...rows.flatMap(x=>x.ports.map(z=>z.max))),maxOmit:Math.max(...rows.flatMap(x=>x.ports.map(z=>z.omit))),rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed output
~~~json
{
  "summary": {
    "uniform": {
      "loMean": 0.4978867381303807,
      "hiMean": 0.7506367788463084,
      "peakMean": 4.929763044723035,
      "loSig": 0,
      "hiSig": 0,
      "peakSig": 2,
      "peakOmega": [
        1.4480778637640452,
        2.748893571891069,
        3.043417883165112,
        0.5890486225480862,
        2.356194490192345,
        2.1353012567368124,
        2.8716120349219203,
        2.8961557275280905
      ]
    },
    "power": {
      "loMean": 0.7585517030885344,
      "hiMean": 0.6660534893753893,
      "peakMean": 3.801999890528763,
      "loSig": 0,
      "hiSig": 0,
      "peakSig": 1,
      "peakOmega": [
        3.141592653589793,
        2.724349879284899,
        3.141592653589793,
        2.2580197197676637,
        2.9697868053466014,
        0.4172427743048944,
        0.07363107781851078,
        0.4908738521234052
      ]
    },
    "random": {
      "loMean": 0.760780486797017,
      "hiMean": 0.7077584199657306,
      "peakMean": 3.9862990205264857,
      "loSig": 0,
      "hiSig": 0,
      "peakSig": 0,
      "peakOmega": [
        2.7979809571034093,
        0.760854470791278,
        1.5462526341887264,
        2.945243112740431,
        0.9081166264282996,
        3.018874190558942,
        1.1290098598838318,
        1.0799224746714913
      ]
    }
  },
  "pos": {
    "actual": [
      15.999999999999993,
      16,
      16.000000000000014,
      2
    ],
    "p": [
      0.01,
      0.01,
      0.01
    ],
    "means": [
      1.0372948266161535,
      0.9206280522829077,
      5.059153615069522
    ],
    "peakOmega": 0.04908738521234052,
    "events": 496
  },
  "events": 9844,
  "maxE": 0.0001376556517136418,
  "maxPort": 0.00013133720025664583,
  "maxOmit": 1.0558160186786634,
  "rows": [
    {
      "N": 16,
      "p": 1,
      "kind": "uniform",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00006653166712844438,
      "maxP": 5.284661597215745e-14,
      "maxC": 6.572520305780927e-14,
      "open": 243,
      "close": 242,
      "ports": [
        {
          "stride": 0,
          "max": 0.000027865732744821103,
          "omit": 0.000027865732744821103,
          "netFlux": -0.0495256675068971,
          "netSweep": 0,
          "absFlux": 15.065506503676362,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00005180286337312458,
          "omit": 0.6481128349348477,
          "netFlux": 0.32549403557849543,
          "netSweep": -0.375062180894163,
          "absFlux": 13.708748353588408,
          "absSweep": 3.912564988958271
        },
        {
          "stride": -1,
          "max": 0.00003590556664212485,
          "omit": 1.0001778618624506,
          "netFlux": 0.9237038336317372,
          "netSweep": -0.9732657371325716,
          "absFlux": 14.917160735441717,
          "absSweep": 5.261458838741456
        }
      ],
      "spec": {
        "actual": [
          0.5251576593956079,
          0.7746795711271064,
          4.716305510227439,
          59
        ],
        "p": [
          1,
          0.98,
          0.46
        ],
        "means": [
          1.013147099094104,
          1.0122805095102303,
          4.806375568777489
        ],
        "peakOmega": 1.4480778637640452,
        "events": 191
      }
    },
    {
      "N": 16,
      "p": 1,
      "kind": "uniform",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.0000624793537802315,
      "maxP": 4.0967229608668276e-14,
      "maxC": 2.4868995751603507e-14,
      "open": 278,
      "close": 278,
      "ports": [
        {
          "stride": 0,
          "max": 0.000028303387712377936,
          "omit": 0.000028303387712377936,
          "netFlux": -0.16761403467577105,
          "netSweep": 0,
          "absFlux": 10.529542799231173,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000036958809581417415,
          "omit": 0.49610146379180975,
          "netFlux": -0.31373284927274186,
          "netSweep": 0.14611627031952823,
          "absFlux": 13.204034798508317,
          "absSweep": 4.945504652907686
        },
        {
          "stride": -1,
          "max": 0.000055163317939445544,
          "omit": 0.7816888478347964,
          "netFlux": 0.6140624913083598,
          "netSweep": -0.7817179388121568,
          "absFlux": 12.52137993867888,
          "absSweep": 4.590056468245137
        }
      ],
      "spec": {
        "actual": [
          0.4680699484599713,
          0.7261930649621022,
          7.261332755027765,
          112
        ],
        "p": [
          1,
          1,
          0.03
        ],
        "means": [
          0.9967274225247945,
          1.012117081356336,
          4.865998639384471
        ],
        "peakOmega": 2.748893571891069,
        "events": 222
      }
    },
    {
      "N": 16,
      "p": 1,
      "kind": "power",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00011970952739814855,
      "maxP": 8.754108549169359e-14,
      "maxC": 3.197442310920451e-14,
      "open": 478,
      "close": 478,
      "ports": [
        {
          "stride": 0,
          "max": 0.00003503311794988576,
          "omit": 0.00003503311794988576,
          "netFlux": 0.16585275149609607,
          "netSweep": 0,
          "absFlux": 12.534213541572692,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00006574428453165075,
          "omit": 0.4451033323670893,
          "netFlux": 0.029661311708644986,
          "netSweep": 0.13618154420884976,
          "absFlux": 13.19882057165608,
          "absSweep": 4.585465391221302
        },
        {
          "stride": -1,
          "max": 0.00006394026687625169,
          "omit": 0.829848727464737,
          "netFlux": -0.18500371528318763,
          "netSweep": 0.3508915105437337,
          "absFlux": 12.534056705173748,
          "absSweep": 4.701518258512782
        }
      ],
      "spec": {
        "actual": [
          0.7512350473110527,
          0.4918604050023165,
          2.9228070175437435,
          128
        ],
        "p": [
          0.91,
          1,
          1
        ],
        "means": [
          1.0121627812330354,
          1.0093962663226388,
          4.674699780540865
        ],
        "peakOmega": 3.141592653589793,
        "events": 389
      }
    },
    {
      "N": 16,
      "p": 1,
      "kind": "power",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00009651827059098395,
      "maxP": 4.6851411639181606e-14,
      "maxC": 7.283063041541027e-14,
      "open": 397,
      "close": 397,
      "ports": [
        {
          "stride": 0,
          "max": 0.000046597880322645544,
          "omit": 0.000046597880322645544,
          "netFlux": 0.023442902046555136,
          "netSweep": 0,
          "absFlux": 16.958347569491075,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00004968291661998161,
          "omit": 0.9491891781324083,
          "netFlux": -0.4847910726602629,
          "netSweep": 0.5083006090607375,
          "absFlux": 15.134667707724992,
          "absSweep": 4.406765845941967
        },
        {
          "stride": -1,
          "max": 0.00004014505496220876,
          "omit": 0.6706289634799056,
          "netFlux": 0.07338511000338473,
          "netSweep": -0.04994974020823494,
          "absFlux": 14.613440565651002,
          "absSweep": 4.0124957602232785
        }
      ],
      "spec": {
        "actual": [
          0.938034344139176,
          0.6612049175381383,
          6.190649513356912,
          111
        ],
        "p": [
          0.5,
          1,
          0.02
        ],
        "means": [
          0.9633107690798552,
          0.9986981944471952,
          4.38357400423069
        ],
        "peakOmega": 2.724349879284899,
        "events": 320
      }
    },
    {
      "N": 16,
      "p": 1,
      "kind": "random",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.0001376556517136418,
      "maxP": 3.294586825575152e-14,
      "maxC": 1.545430450278218e-13,
      "open": 467,
      "close": 466,
      "ports": [
        {
          "stride": 0,
          "max": 0.00004440715498527886,
          "omit": 0.00004440715498527886,
          "netFlux": 0.2168470572769358,
          "netSweep": 0,
          "absFlux": 12.30522937178281,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00007572953024297708,
          "omit": 0.5677526849154929,
          "netFlux": 0.0924822717957134,
          "netSweep": 0.12442804819782072,
          "absFlux": 14.498879102243276,
          "absSweep": 3.673974034302592
        },
        {
          "stride": -1,
          "max": 0.0000481756759279639,
          "omit": 0.9719555425438463,
          "netFlux": -0.29265583161478104,
          "netSweep": 0.5095038254974259,
          "absFlux": 14.988443743188293,
          "absSweep": 4.300734617991104
        }
      ],
      "spec": {
        "actual": [
          0.9313791906265648,
          0.667884880769022,
          5.16393985865664,
          114
        ],
        "p": [
          0.64,
          1,
          0.24
        ],
        "means": [
          0.9974785877466648,
          1.0046412898955204,
          4.5619549650123
        ],
        "peakOmega": 2.7979809571034093,
        "events": 379
      }
    },
    {
      "N": 16,
      "p": 1,
      "kind": "random",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00005049038612248147,
      "maxP": 4.418687638008123e-14,
      "maxC": 6.394884621840902e-14,
      "open": 358,
      "close": 356,
      "ports": [
        {
          "stride": 0,
          "max": 0.0000457790765639712,
          "omit": 0.0000457790765639712,
          "netFlux": 0.053082074600639774,
          "netSweep": 0,
          "absFlux": 16.715191733480292,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000026386180705800788,
          "omit": 0.42331442698446453,
          "netFlux": -0.1105949155064152,
          "netSweep": 0.1637098490862971,
          "absFlux": 16.327911604568,
          "absSweep": 3.874544725115974
        },
        {
          "stride": -1,
          "max": 0.00004293592514490305,
          "omit": 0.6239076097730839,
          "netFlux": -0.14456648688788226,
          "netSweep": 0.1976588999219612,
          "absFlux": 16.028684314060076,
          "absSweep": 4.749247446989275
        }
      ],
      "spec": {
        "actual": [
          0.9464481532852654,
          0.727797592099459,
          3.8549774258363123,
          31
        ],
        "p": [
          0.63,
          1,
          0.87
        ],
        "means": [
          1.0447210928174304,
          0.9964836403076502,
          4.491540969391598
        ],
        "peakOmega": 0.760854470791278,
        "events": 283
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00007410844082156309,
      "maxP": 4.08006961549745e-14,
      "maxC": 7.283063041541027e-14,
      "open": 189,
      "close": 188,
      "ports": [
        {
          "stride": 0,
          "max": 0.00003318362346062056,
          "omit": 0.00003318362346062056,
          "netFlux": -0.1345093181427133,
          "netSweep": 0,
          "absFlux": 16.758112178574187,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00006540063635199609,
          "omit": 0.9207356595994851,
          "netFlux": 0.24972520400553316,
          "netSweep": -0.38428320317245146,
          "absFlux": 14.847135405553994,
          "absSweep": 4.2834231472244095
        },
        {
          "stride": -1,
          "max": 0.000063124712161855,
          "omit": 0.9232722653608507,
          "netFlux": -0.41425908729393723,
          "netSweep": 0.2797690769920598,
          "absFlux": 16.561300908680515,
          "absSweep": 4.8838667450099855
        }
      ],
      "spec": {
        "actual": [
          0.4482199921183432,
          0.8375757485918932,
          5.188986614772982,
          124
        ],
        "p": [
          1,
          0.95,
          0.27
        ],
        "means": [
          0.9487318857769561,
          1.0042333340226317,
          4.7756768769770925
        ],
        "peakOmega": 3.043417883165112,
        "events": 147
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "uniform",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00008411566244914681,
      "maxP": 5.306866057708248e-14,
      "maxC": 2.4868995751603507e-14,
      "open": 209,
      "close": 208,
      "ports": [
        {
          "stride": 0,
          "max": 0.00004889543280468217,
          "omit": 0.00004889543280468217,
          "netFlux": -0.038499195436885354,
          "netSweep": 0,
          "absFlux": 12.164969391110109,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00009966459888710588,
          "omit": 0.9094060294215074,
          "netFlux": -0.637188289153493,
          "netSweep": 0.5987538277444441,
          "absFlux": 15.13083170962438,
          "absSweep": 4.691317706355977
        },
        {
          "stride": -1,
          "max": 0.00013133720025664583,
          "omit": 1.0558160186786634,
          "netFlux": 0.6482658389531651,
          "netSweep": -0.6868294094427891,
          "absFlux": 14.330748223332948,
          "absSweep": 4.645629195639184
        }
      ],
      "spec": {
        "actual": [
          0.5740416813168331,
          0.5793257351498727,
          3.3319093563625386,
          24
        ],
        "p": [
          1,
          1,
          0.98
        ],
        "means": [
          0.9788841115188223,
          0.9853344713299962,
          4.863027564874366
        ],
        "peakOmega": 0.5890486225480862,
        "events": 168
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.0000949735341932989,
      "maxP": 2.55351295663786e-14,
      "maxC": 3.907985046680551e-14,
      "open": 352,
      "close": 351,
      "ports": [
        {
          "stride": 0,
          "max": 0.000057671094933605835,
          "omit": 0.000057671094933605835,
          "netFlux": -0.05632129466938058,
          "netSweep": 0,
          "absFlux": 19.343413217539602,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00011290549753069567,
          "omit": 0.44674240674877436,
          "netFlux": -0.3211027390942886,
          "netSweep": 0.26487307249718617,
          "absFlux": 18.22423333132701,
          "absSweep": 5.333621951532054
        },
        {
          "stride": -1,
          "max": 0.00011103240444779569,
          "omit": 0.5652787324163895,
          "netFlux": -0.30440819747706466,
          "netSweep": 0.24817225482560443,
          "absFlux": 18.808609636586098,
          "absSweep": 3.4021339492999774
        }
      ],
      "spec": {
        "actual": [
          0.7003541203891387,
          0.6798707430510329,
          4.109756097560935,
          128
        ],
        "p": [
          0.97,
          1,
          0.71
        ],
        "means": [
          0.9974714235058016,
          1.0050164622079705,
          4.655231802634141
        ],
        "peakOmega": 3.141592653589793,
        "events": 276
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "power",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00008950176988298253,
      "maxP": 3.5138558729386205e-14,
      "maxC": 8.526512829121202e-14,
      "open": 360,
      "close": 359,
      "ports": [
        {
          "stride": 0,
          "max": 0.000049376722395958316,
          "omit": 0.000049376722395958316,
          "netFlux": -0.04951770839276799,
          "netSweep": 0,
          "absFlux": 19.99417851702457,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00007040846583670055,
          "omit": 0.8862671349561241,
          "netFlux": 0.5488193241439043,
          "netSweep": -0.5983380910568271,
          "absFlux": 18.369189732009605,
          "absSweep": 4.684753309138269
        },
        {
          "stride": -1,
          "max": 0.00008310937898278352,
          "omit": 0.8676622177598314,
          "netFlux": 0.7655144953401016,
          "netSweep": -0.8150430583007438,
          "absFlux": 16.905582332009253,
          "absSweep": 4.808468496434631
        }
      ],
      "spec": {
        "actual": [
          0.5071366239102308,
          0.7473330231430273,
          3.072375102935305,
          92
        ],
        "p": [
          1,
          1,
          0.99
        ],
        "means": [
          0.9974072819366687,
          1.0040585658858372,
          4.646026928801005
        ],
        "peakOmega": 2.2580197197676637,
        "events": 284
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00010791768123707968,
      "maxP": 4.5852210917018965e-14,
      "maxC": 2.842170943040401e-14,
      "open": 403,
      "close": 403,
      "ports": [
        {
          "stride": 0,
          "max": 0.00005493112853745462,
          "omit": 0.00005493112853745462,
          "netFlux": 0.1507571456282552,
          "netSweep": 0,
          "absFlux": 16.455827849864004,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00009122545944920521,
          "omit": 0.9382712048092854,
          "netFlux": -0.19336391559919822,
          "netSweep": 0.34412151206950775,
          "absFlux": 17.286034874846283,
          "absSweep": 4.872163538181507
        },
        {
          "stride": -1,
          "max": 0.0001241828228677149,
          "omit": 0.9119681297896219,
          "netFlux": 1.0409726174665268,
          "netSweep": -0.8901549003721971,
          "absFlux": 17.589075979192188,
          "absSweep": 4.318197702643522
        }
      ],
      "spec": {
        "actual": [
          0.6409441429858875,
          0.632770513457171,
          3.5366071874098037,
          63
        ],
        "p": [
          0.93,
          1,
          0.96
        ],
        "means": [
          1.0061436864759479,
          1.0055081123374585,
          4.567003507667929
        ],
        "peakOmega": 1.5462526341887264,
        "events": 328
      }
    },
    {
      "N": 16,
      "p": 1.5,
      "kind": "random",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00007788110143458482,
      "maxP": 4.363176486776865e-14,
      "maxC": 3.197442310920451e-14,
      "open": 393,
      "close": 392,
      "ports": [
        {
          "stride": 0,
          "max": 0.00006854885239463664,
          "omit": 0.00006854885239463664,
          "netFlux": 0.029302671493813347,
          "netSweep": 0,
          "absFlux": 20.317777028711408,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00006833597708255645,
          "omit": 0.8092115404853432,
          "netFlux": -0.661050634166764,
          "netSweep": 0.6903373566031333,
          "absFlux": 16.254619030712295,
          "absSweep": 4.35046148406338
        },
        {
          "stride": -1,
          "max": 0.0000826346495245394,
          "omit": 0.4313651300154846,
          "netFlux": 0.32337771547476446,
          "netSweep": -0.29408291391090857,
          "absFlux": 17.77087865275153,
          "absSweep": 4.01137007243017
        }
      ],
      "spec": {
        "actual": [
          0.6259310382067138,
          0.8684497254444802,
          3.8644253214560402,
          120
        ],
        "p": [
          0.99,
          0.92,
          0.82
        ],
        "means": [
          0.9842155931666041,
          1.0058258253133132,
          4.49764222472627
        ],
        "peakOmega": 2.945243112740431,
        "events": 317
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "uniform",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.000037169396854608294,
      "maxP": 4.093253513914874e-14,
      "maxC": 1.1368683772161603e-13,
      "open": 542,
      "close": 542,
      "ports": [
        {
          "stride": 0,
          "max": 0.000027751643777301774,
          "omit": 0.000027751643777301774,
          "netFlux": -0.1715035954926003,
          "netSweep": 0,
          "absFlux": 7.037792679714922,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000032430952180893614,
          "omit": 0.4172315597910439,
          "netFlux": 0.10392040453213836,
          "netSweep": -0.15439038785938486,
          "absFlux": 7.0626049253807155,
          "absSweep": 2.5842057821371656
        },
        {
          "stride": -1,
          "max": 0.000019568545545267262,
          "omit": 0.3347449592513521,
          "netFlux": -0.3852038914711169,
          "netSweep": 0.3347538935953677,
          "absFlux": 5.835353956716308,
          "absSweep": 2.0827289814330285
        }
      ],
      "spec": {
        "actual": [
          0.5425095149938948,
          0.6361202934996875,
          3.247330064673366,
          96
        ],
        "p": [
          1,
          1,
          1
        ],
        "means": [
          1.0134991783570628,
          0.999828274934647,
          5.134372981709019
        ],
        "peakOmega": 2.356194490192345,
        "events": 441
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "uniform",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00004520061398372022,
      "maxP": 6.727951529228449e-14,
      "maxC": 5.684341886080802e-14,
      "open": 516,
      "close": 516,
      "ports": [
        {
          "stride": 0,
          "max": 0.000021622705606135933,
          "omit": 0.000021622705606135933,
          "netFlux": -0.032799484674198624,
          "netSweep": 0,
          "absFlux": 6.156911685154601,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00002200030872542439,
          "omit": 0.4085723048512656,
          "netFlux": 0.11302539598496254,
          "netSweep": -0.18521680113850172,
          "absFlux": 6.769286362709335,
          "absSweep": 1.9762314586426504
        },
        {
          "stride": -1,
          "max": 0.000037085720324839654,
          "omit": 0.4168936110225244,
          "netFlux": -0.16973984102444425,
          "netSweep": 0.09753637365015992,
          "absFlux": 6.919454352520966,
          "absSweep": 2.352969789199398
        }
      ],
      "spec": {
        "actual": [
          0.5706087089040724,
          0.7798635012025681,
          3.4451464730718704,
          87
        ],
        "p": [
          0.99,
          0.98,
          0.97
        ],
        "means": [
          0.9833077292718917,
          1.018114265627705,
          5.128909044212428
        ],
        "peakOmega": 2.1353012567368124,
        "events": 395
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "power",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.0000639033316238713,
      "maxP": 7.866624018859625e-14,
      "maxC": 6.039613253960852e-14,
      "open": 757,
      "close": 755,
      "ports": [
        {
          "stride": 0,
          "max": 0.000019536059160623385,
          "omit": 0.000019536059160623385,
          "netFlux": 0.017162827453998396,
          "netSweep": 0,
          "absFlux": 8.80332275230422,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000021833864887545384,
          "omit": 0.28640646593599384,
          "netFlux": -0.03763188630925601,
          "netSweep": 0.033936223081233695,
          "absFlux": 7.545863135015197,
          "absSweep": 2.1124902795419453
        },
        {
          "stride": -1,
          "max": 0.000024747802767661436,
          "omit": 0.5122981101002122,
          "netFlux": 0.27614529730407766,
          "netSweep": -0.2798445151233594,
          "absFlux": 8.364757770287342,
          "absSweep": 2.2240464239882956
        }
      ],
      "spec": {
        "actual": [
          0.9283012717818707,
          0.6375895383137746,
          4.387862019531649,
          121
        ],
        "p": [
          0.68,
          1,
          0.73
        ],
        "means": [
          0.9931476436499054,
          0.9840397447046321,
          5.079079256561303
        ],
        "peakOmega": 2.9697868053466014,
        "events": 609
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "power",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00007712049283181699,
      "maxP": 1.0152989560197057e-13,
      "maxC": 6.394884621840902e-14,
      "open": 869,
      "close": 867,
      "ports": [
        {
          "stride": 0,
          "max": 0.00006167037754640067,
          "omit": 0.00006167037754640067,
          "netFlux": 0.13874099882370486,
          "netSweep": 0,
          "absFlux": 7.48111703015158,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00004748238247630805,
          "omit": 0.6525035068766104,
          "netFlux": -0.12205650914138932,
          "netSweep": 0.04381099989980696,
          "absFlux": 6.718487187733455,
          "absSweep": 2.20742480356553
        },
        {
          "stride": -1,
          "max": 0.000049793847865480565,
          "omit": 0.581497037184362,
          "netFlux": -0.32885391260620195,
          "netSweep": 0.2505877081909688,
          "absFlux": 6.781208546082248,
          "absSweep": 2.505208474602969
        }
      ],
      "spec": {
        "actual": [
          0.6331825476040898,
          0.6939257050361521,
          3.0287583279761567,
          17
        ],
        "p": [
          0.99,
          1,
          1
        ],
        "means": [
          0.9851050207086594,
          0.9973707638955327,
          4.899923751726126
        ],
        "peakOmega": 0.4172427743048944,
        "events": 683
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "random",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00011205717039031171,
      "maxP": 4.3076653355456074e-14,
      "maxC": 5.684341886080802e-14,
      "open": 865,
      "close": 864,
      "ports": [
        {
          "stride": 0,
          "max": 0.000026645987185171648,
          "omit": 0.000026645987185171648,
          "netFlux": 0.005997850775443348,
          "netSweep": 0,
          "absFlux": 5.6173168220104985,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00004705955749814298,
          "omit": 0.9142699435632835,
          "netFlux": -0.8022533124088492,
          "netSweep": 0.913763867132847,
          "absFlux": 7.5122697611094535,
          "absSweep": 2.2342172024615037
        },
        {
          "stride": -1,
          "max": 0.00005438717780656807,
          "omit": 0.26164427209957003,
          "netFlux": 0.035523740973035796,
          "netSweep": 0.07595874284787206,
          "absFlux": 7.745125004201398,
          "absSweep": 2.1046592174026335
        }
      ],
      "spec": {
        "actual": [
          0.7561736252501957,
          0.6931262256079631,
          4.141187719241481,
          37
        ],
        "p": [
          0.87,
          1,
          0.87
        ],
        "means": [
          0.9873925761014768,
          1.0060789688945995,
          5.046529842455071
        ],
        "peakOmega": 0.9081166264282996,
        "events": 681
      }
    },
    {
      "N": 32,
      "p": 1,
      "kind": "random",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00012837237138607627,
      "maxP": 8.526512829121202e-14,
      "maxC": 9.237055564881302e-14,
      "open": 890,
      "close": 889,
      "ports": [
        {
          "stride": 0,
          "max": 0.00004683160033438256,
          "omit": 0.00004683160033438256,
          "netFlux": -0.04814370167417154,
          "netSweep": 0,
          "absFlux": 5.601340433479951,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00007137817546449503,
          "omit": 0.5689367155532548,
          "netFlux": -0.637946474065343,
          "netSweep": 0.542136690148444,
          "absFlux": 6.792731328383524,
          "absSweep": 2.0557293532676706
        },
        {
          "stride": -1,
          "max": 0.00003131308264326235,
          "omit": 0.582427768519496,
          "netFlux": -0.6767964739026194,
          "netSweep": 0.5810394447772853,
          "absFlux": 6.695144104623794,
          "absSweep": 2.2518104881873158
        }
      ],
      "spec": {
        "actual": [
          0.7727309524831272,
          0.6779336970225627,
          3.3570613122348285,
          123
        ],
        "p": [
          0.9,
          1,
          0.97
        ],
        "means": [
          1.0032524464831003,
          0.9988652882076751,
          4.8821707423021925
        ],
        "peakOmega": 3.018874190558942,
        "events": 729
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.000056485804717398835,
      "maxP": 6.306066779870889e-14,
      "maxC": 9.592326932761353e-14,
      "open": 339,
      "close": 339,
      "ports": [
        {
          "stride": 0,
          "max": 0.000025369594508272263,
          "omit": 0.000025369594508272263,
          "netFlux": -0.08874599000106134,
          "netSweep": 0,
          "absFlux": 7.614914959097583,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00003891441664222966,
          "omit": 0.5879675969176785,
          "netFlux": 0.22301545614175103,
          "netSweep": -0.2572544953774272,
          "absFlux": 7.706825657105951,
          "absSweep": 2.1939339824752304
        },
        {
          "stride": -1,
          "max": 0.00005025401608115583,
          "omit": 0.3308547666566844,
          "netFlux": 0.21188261234711842,
          "netSweep": -0.24614485582121506,
          "absFlux": 8.199747723875536,
          "absSweep": 2.1812552598538013
        }
      ],
      "spec": {
        "actual": [
          0.42041089729077735,
          0.9481823004580181,
          8.907281019941635,
          117
        ],
        "p": [
          1,
          0.62,
          0.01
        ],
        "means": [
          0.9935088017099082,
          0.9781367202467625,
          4.966770402776708
        ],
        "peakOmega": 2.8716120349219203,
        "events": 267
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00006471345833181097,
      "maxP": 8.934519790670947e-14,
      "maxC": 5.3290705182007514e-14,
      "open": 405,
      "close": 405,
      "ports": [
        {
          "stride": 0,
          "max": 0.000028519088146744535,
          "omit": 0.000028519088146744535,
          "netFlux": -0.12909120092743667,
          "netSweep": 0,
          "absFlux": 7.4566262912870505,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00004705231147260744,
          "omit": 0.19162961520229493,
          "netFlux": 0.0016470817046832457,
          "netSweep": 0.016127922470821305,
          "absFlux": 8.156358621730774,
          "absSweep": 2.203969358374187
        },
        {
          "stride": -1,
          "max": 0.00005996073045173261,
          "omit": 0.4948987552853671,
          "netFlux": 0.3366204953819397,
          "netSweep": -0.31886334824002105,
          "absFlux": 7.829498524504388,
          "absSweep": 2.588118712144959
        }
      ],
      "spec": {
        "actual": [
          0.4340755025635457,
          0.7231540157792189,
          3.339812563706686,
          118
        ],
        "p": [
          1,
          1,
          0.99
        ],
        "means": [
          1.0296745832344931,
          0.9978761422334456,
          5.023814002289845
        ],
        "peakOmega": 2.8961557275280905,
        "events": 328
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00008126081126924589,
      "maxP": 1.1540768340978502e-13,
      "maxC": 7.105427357601002e-14,
      "open": 763,
      "close": 760,
      "ports": [
        {
          "stride": 0,
          "max": 0.000037364060705167133,
          "omit": 0.000037364060705167133,
          "netFlux": -0.02904708132223515,
          "netSweep": 0,
          "absFlux": 9.39351419864316,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00006434170780866734,
          "omit": 0.3908894784860663,
          "netFlux": -0.03147743960299929,
          "netSweep": 0.0037938492559238695,
          "absFlux": 8.537953023047873,
          "absSweep": 2.1704592996514167
        },
        {
          "stride": -1,
          "max": 0.00003782524119993231,
          "omit": 0.3336233045163368,
          "netFlux": 0.15864470258720073,
          "netSweep": -0.1862673405686598,
          "absFlux": 9.023390065247556,
          "absSweep": 2.0081017114116215
        }
      ],
      "spec": {
        "actual": [
          0.8065990114834537,
          0.7901760304912234,
          3.5996867132733623,
          3
        ],
        "p": [
          0.94,
          0.97,
          0.95
        ],
        "means": [
          1.0131667799172905,
          0.9851364296849463,
          4.807877337900161
        ],
        "peakOmega": 0.07363107781851078,
        "events": 637
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.00008376808650756296,
      "maxP": 5.873079800267078e-14,
      "maxC": 4.263256414560601e-14,
      "open": 715,
      "close": 712,
      "ports": [
        {
          "stride": 0,
          "max": 0.00002534480654948847,
          "omit": 0.00002534480654948847,
          "netFlux": -0.03849216600851214,
          "netSweep": 0,
          "absFlux": 9.222758282667604,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00005405540362130035,
          "omit": 0.2323993677558193,
          "netFlux": 0.09292204882376853,
          "netSweep": -0.045456444302962806,
          "absFlux": 8.757637462995763,
          "absSweep": 1.9722979778761254
        },
        {
          "stride": -1,
          "max": 0.00006966935966999457,
          "omit": 0.3294939442771317,
          "netFlux": -0.26364895951979916,
          "netSweep": 0.31108258806034295,
          "absFlux": 8.701414883593799,
          "absSweep": 2.1640633160145017
        }
      ],
      "spec": {
        "actual": [
          0.8035706580892633,
          0.6264675524274497,
          3.1041043320520396,
          20
        ],
        "p": [
          0.95,
          1,
          1
        ],
        "means": [
          1.0335182382512753,
          0.9880189474624879,
          5.092843049241308
        ],
        "peakOmega": 0.4908738521234052,
        "events": 581
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "dt": 0.01,
      "maxE": 0.00008629488291922449,
      "maxP": 1.0602629885170245e-13,
      "maxC": 8.526512829121202e-14,
      "open": 743,
      "close": 743,
      "ports": [
        {
          "stride": 0,
          "max": 0.000029373109217808606,
          "omit": 0.000029373109217808606,
          "netFlux": -0.02251556194883226,
          "netSweep": 0,
          "absFlux": 7.3807984175851304,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00004544505407207332,
          "omit": 0.3206199568781378,
          "netFlux": 0.12441527070750406,
          "netSweep": 0.06082498617544315,
          "absFlux": 9.082224345618386,
          "absSweep": 2.1444041530695213
        },
        {
          "stride": -1,
          "max": 0.00006447113736064913,
          "omit": 0.47875292161708954,
          "netFlux": -0.21569377335573586,
          "netSweep": 0.4009831529487832,
          "absFlux": 8.719263318474999,
          "absSweep": 1.9129057842072998
        }
      ],
      "spec": {
        "actual": [
          0.8366654794520071,
          0.6432698365960589,
          4.643659278880188,
          46
        ],
        "p": [
          0.84,
          1,
          0.53
        ],
        "means": [
          1.0059974104564087,
          1.013923683404618,
          4.816378198950087
        ],
        "peakOmega": 1.1290098598838318,
        "events": 601
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 152,
      "dt": 0.01,
      "maxE": 0.0000868984999149447,
      "maxP": 2.919886554764162e-14,
      "maxC": 8.881784197001252e-14,
      "open": 716,
      "close": 711,
      "ports": [
        {
          "stride": 0,
          "max": 0.00004330974795388068,
          "omit": 0.00004330974795388068,
          "netFlux": -0.10397654756821254,
          "netSweep": 0,
          "absFlux": 6.594956427878463,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000039048439546769875,
          "omit": 0.3228449992949935,
          "netFlux": 0.14552325205645827,
          "netSweep": -0.20840604523461387,
          "absFlux": 8.537352927004443,
          "absSweep": 1.8082878601802406
        },
        {
          "stride": -1,
          "max": 0.0000683127481793111,
          "omit": 0.5851344520682833,
          "netFlux": 0.19709791043632774,
          "netSweep": -0.2600065853958573,
          "absFlux": 8.540601331303233,
          "absSweep": 2.5456851826269764
        }
      ],
      "spec": {
        "actual": [
          0.5759713120863744,
          0.7508348887291277,
          3.328534060496589,
          44
        ],
        "p": [
          1,
          0.99,
          1
        ],
        "means": [
          1.005593816050292,
          0.9923483801680463,
          4.908118115272226
        ],
        "peakOmega": 1.0799224746714913,
        "events": 588
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "uniform",
      "seed": 151,
      "dt": 0.005,
      "maxE": 0.000014565241094555148,
      "maxP": 5.762057497804562e-14,
      "maxC": 1.0658141036401503e-13,
      "open": 337,
      "close": 337,
      "ports": [
        {
          "stride": 0,
          "max": 0.000006320936759417939,
          "omit": 0.000006320936759417939,
          "netFlux": -0.08390988451095019,
          "netSweep": 0,
          "absFlux": 7.618875302005809,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.00000959013258416963,
          "omit": 0.5872590932369395,
          "netFlux": 0.23202708682418033,
          "netSweep": -0.2730306892064576,
          "absFlux": 7.736411558434618,
          "absSweep": 2.196589329827734
        },
        {
          "stride": -1,
          "max": 0.000012835116936901363,
          "omit": 0.336951386177855,
          "netFlux": 0.20647897509476865,
          "netSweep": -0.24748889811166302,
          "absFlux": 8.209398243301937,
          "absSweep": 2.1899662263284605
        }
      ],
      "spec": {
        "actual": [
          0.4208102005383888,
          0.9511740003923275,
          8.926005565287012,
          117
        ],
        "p": [
          1,
          0.58,
          0.01
        ],
        "means": [
          0.9934950802412335,
          0.9769492595043204,
          4.961502236294483
        ],
        "peakOmega": 2.8716120349219203,
        "events": 265
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "power",
      "seed": 151,
      "dt": 0.005,
      "maxE": 0.000018199646688810134,
      "maxP": 8.559819519859957e-14,
      "maxC": 7.815970093361102e-14,
      "open": 745,
      "close": 741,
      "ports": [
        {
          "stride": 0,
          "max": 0.000009989237181516422,
          "omit": 0.000009989237181516422,
          "netFlux": 0.11251346379425317,
          "netSweep": 0,
          "absFlux": 8.864665402544414,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000014773176143512147,
          "omit": 0.39660589949967956,
          "netFlux": -0.23346208947662866,
          "netSweep": 0.2715337868525042,
          "absFlux": 8.673469593141535,
          "absSweep": 1.8324902802540255
        },
        {
          "stride": -1,
          "max": 0.000009425149504352756,
          "omit": 0.3523619783634169,
          "netFlux": 0.3052488337902483,
          "netSweep": -0.2671711122535859,
          "absFlux": 8.779074272064515,
          "absSweep": 1.9334099748860258
        }
      ],
      "spec": {
        "actual": [
          0.5887062540317907,
          0.6859988855093732,
          4.265011056861459,
          104
        ],
        "p": [
          1,
          1,
          0.72
        ],
        "means": [
          0.9720306009890214,
          1.0075246141905692,
          4.7739333901263015
        ],
        "peakOmega": 2.552544031041707,
        "events": 620
      }
    },
    {
      "N": 32,
      "p": 1.5,
      "kind": "random",
      "seed": 151,
      "dt": 0.005,
      "maxE": 0.00002235182847809547,
      "maxP": 9.842821002692403e-14,
      "maxC": 5.684341886080802e-14,
      "open": 695,
      "close": 694,
      "ports": [
        {
          "stride": 0,
          "max": 0.000006803828302555184,
          "omit": 0.000006803828302555184,
          "netFlux": 0.16731583796273006,
          "netSweep": 0,
          "absFlux": 6.980968591642174,
          "absSweep": 0
        },
        {
          "stride": 1,
          "max": 0.000011237924662391549,
          "omit": 0.318768188676223,
          "netFlux": 0.13871734767108762,
          "netSweep": -0.13432899802836795,
          "absFlux": 9.367948198617324,
          "absSweep": 2.0002823545308854
        },
        {
          "stride": -1,
          "max": 0.000010670647154338377,
          "omit": 0.22515791625577605,
          "netFlux": -0.07478136259352294,
          "netSweep": 0.0791765407783569,
          "absFlux": 8.43494187061859,
          "absSweep": 1.933617199735014
        }
      ],
      "spec": {
        "actual": [
          0.7562579126597694,
          0.6425824481391303,
          3.316481834413702,
          104
        ],
        "p": [
          0.92,
          1,
          1
        ],
        "means": [
          0.9975155613640897,
          1.0004019623592837,
          4.875351304603502
        ],
        "peakOmega": 2.552544031041707,
        "events": 554
      }
    }
  ]
}
~~~
