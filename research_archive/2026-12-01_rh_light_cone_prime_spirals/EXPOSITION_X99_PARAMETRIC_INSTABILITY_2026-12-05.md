# X99 — Parametric instability explains loss of equal-energy prepared wave coherence
2026-12-05 | Research synthesis/exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped linearization and finite direct experiment only. P1/G1 OPEN. Manager handoff, not a competing manager.

Continuity: AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL read at newtons-cathedral; summary PASS 19:53:25 UTC at 2ebdaf7, not for this experiment. BOARD.md blob a3d5884a95739215b1220b25ff5c91ec77672082 latest M97 explicitly requests equal-strain frequency ratio versus spontaneous mixing exposition, not a new theorem claim or duplicate FPUT sweep. X98 commit 42126cf178e52ecff70d83a8b324f59ee4375714 read; prior work establishes stationary association statistics do not determine spectral shape. M97 shows equal-energy prepared invariant patterns A/B and observed coherence loss under perturbation; it does not identify the growing perturbation. This experiment tests that mechanism via independent tangent equations and selected infinitesimal direct perturbations rather than repeating M97's random trajectory sweep. Historical/auxiliary archive retrieval incomplete, no novelty claim. M97 cites Chechin and Ryabov, PRE 85 056601 (2012), as known related normal-mode work; not independently retrieved here. No old gates, registry, board, workflows or schedules modified.

Physical hypothesis: nonlinear wave modes lose coherence because their own changing bond stiffness pumps transverse Fourier perturbations, not because a universal arithmetic spectrum is selected. Model M97 periodic equal-mass reciprocal chain, H=sum(v_j²/2+U(q_{j+1}-q_j)), U(r)=r²/2+b r⁴/4+c r⁶/6, units same as M97, mass one. At equal energy per site E=.8, A=(-1)^j r/2, B=(1,0,-1,0) r, r''=-C U'(r) with C=4,2. Every bond has |strain|=|r|. Linearize forces: since U'' even, every bond tangent stiffness is identical K(t)=U''(r(t)); spatial Fourier perturbations satisfy y''+4 sin²(pi k/N) K(t)y=0. This is an autonomous Hamiltonian linearization, not prescribed external modulation; full perturbation can exchange energy with the prepared carrier, and linearization neglects backreaction. K period P=T_carrier/2. Fundamental matrix M over P has determinant one by Wronskian conservation. Instability iff |tr M|>2, exponential growth g=acosh(|tr M|/2)/P; parabolic equality may allow algebraic growth. Rescale time by sqrt(C), then the equation depends on lambda_k/C, explaining related instability bands without any arithmetic inputs. The harmonic null K=1 is stable, no exponential growth. Predict early growth of a small physical perturbation selected from the unstable eigenvector; amplitude increases by exp(gP) each stiffness period before nonlinear saturation. Measure displacement and velocity Fourier projection at integer P. For same carrier energy, varying ordinary force law and N changes the most unstable spatial mode and growth. This explains a mechanism for destroying prepared coherence, not proof of spontaneous mixing, typical ergodicity, long-time stationarity, arithmetic modes or RH. No claims of new FPUT theory.

Execution: RK4 tangent integration with independently quadrature-derived period, 2048/4096 steps, 16 Fourier channels per N=32 case; separate full-chain velocity Verlet direct integrations of a selected unstable eigenvector, amplitudes 1e-7/1e-8, 1024/2048 steps per half-period, six half-periods. Same discretization reference trajectory subtracted to reduce carrier phase error. Two harmonic nulls, quartic/sextic controls, fixed mixed M97 and four seeded random material profiles, plus N=16,64,128 quartic finite-size tangent controls. Perturbation energy difference O(eps²) because noncarrier Fourier perturbations orthogonal to carrier; energy of each full trajectory conserved numerically, no exact equal-energy renormalization. No assertion of exact continuum stability from finite traces; tolerance for classifying band edges 1e-8. No independent laboratory or CI validation. Direct test eigenvectors are deliberately prepared and not random; the random controls vary elastic law, not perturbation direction. Maximal band selection is a prediction from tangent calculation, then tested using another integrator. Harmonic control norm can vary within a bounded cycle and is not expected to give exactly zero finite-window growth. The experiment is conventional nonlinear lattice physics, not a substantial new fundamental discovery or decisive falsification of broad RH physical-law hypothesis.

Replay (Node.js):
~~~javascript
function run(){
const E=.8,N=32,seed0=991205;let seed=seed0;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
const laws=[[0,0],[1,0],[0,1],[.5380343915642132,.6599954974238276],...Array.from({length:4},()=>[rnd(),rnd()])];
function calc(b,c,C,n,steps){
 const U=r=>r*r/2+b*r**4/4+c*r**6/6,F=r=>r+b*r**3+c*r**5,K=r=>1+3*b*r*r+5*c*r**4;
 let lo=0,hi=3;for(let i=0;i<60;i++){let r=(lo+hi)/2;if(U(r)>E)hi=r;else lo=r}const R=(lo+hi)/2;
 // Difference evaluated without subtracting nearly equal potential energies.
 const f=x=>{let z=Math.sin(x)**2;return 1/Math.sqrt(2*C*(.5+b*R*R*(1+z)/4+c*R**4*(1+z+z*z)/6))};
 let s=f(0)+f(Math.PI/2);for(let i=1;i<4096;i++)s+=(i%2?4:2)*f(i*Math.PI/8192);
 const half=2*s*Math.PI/8192/3,h=half/steps;
 const ks=Array.from({length:n/2},(_,i)=>4*Math.sin(Math.PI*(i+1)/n)**2), y=new Float64Array(2+4*ks.length);y[0]=R;
 for(let i=0;i<ks.length;i++){y[2+4*i]=1;y[5+4*i]=1}
 const a=new Float64Array(y.length),d=new Float64Array(y.length),e=new Float64Array(y.length),g=new Float64Array(y.length),tmp=new Float64Array(y.length);
 function rhs(v,o){o[0]=v[1];o[1]=-C*F(v[0]);let k=K(v[0]);for(let i=0;i<ks.length;i++){let j=2+4*i,l=ks[i]*k;o[j]=v[j+2];o[j+1]=v[j+3];o[j+2]=-l*v[j];o[j+3]=-l*v[j+1]}}
 for(let i=0;i<steps;i++){rhs(y,a);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*a[j]/2;rhs(tmp,d);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*d[j]/2;rhs(tmp,e);for(let j=0;j<y.length;j++)tmp[j]=y[j]+h*e[j];rhs(tmp,g);for(let j=0;j<y.length;j++)y[j]+=h*(a[j]+2*d[j]+2*e[j]+g[j])/6}
 let rows=ks.map((l,i)=>{let j=2+4*i,A=y[j],B=y[j+1],D=y[j+2],G=y[j+3],t=(A+G)/2,det=A*G-B*D;return {k:i+1,lambda:l,t,det,growth:Math.acosh(Math.max(1,Math.abs(t)))/half,A,B,D,G}});
 let peak=rows.reduce((a,b)=>a.growth>b.growth?a:b),detErr=Math.max(...rows.map(x=>Math.abs(x.det-1))),orbitErr=Math.max(Math.abs(y[0]+R),Math.abs(y[1]));
 return {b,c,C,n,steps,R,half,peak,detErr,orbitErr,unstable:rows.filter(x=>Math.abs(x.t)>1+1e-8).map(x=>x.k),rows};
}
function direct(a,eps,steps,cycles){
 const {b,c,C,n,R,half,peak}=a,h=half/steps;
 const F=r=>r+b*r**3+c*r**5,U=r=>r*r/2+b*r**4/4+c*r**6/6;
 let t=peak.t,rho=t+Math.sign(t)*Math.sqrt(Math.max(0,t*t-1));
 let u=peak.B,w=rho-peak.A;if(Math.hypot(u,w)<1e-9){u=rho-peak.G;w=peak.D}if(Math.hypot(u,w)<1e-9){u=1;w=0}const norm=Math.hypot(u,w);u/=norm;w/=norm;
 let shape=Array.from({length:n},(_,i)=>Math.cos(2*Math.PI*peak.k*i/n));
 let q=Float64Array.from({length:n},(_,i)=>R*(C===4?((-1)**i)/2:[1,0,-1,0][i%4])),v=new Float64Array(n),p=Float64Array.from(q,(x,i)=>x+eps*u*shape[i]),z=Float64Array.from(shape,x=>eps*w*x);
 function force(x){return Float64Array.from(x,(v,i)=>F(x[(i+1)%n]-v)-F(v-x[(i+n-1)%n]))}
 function energy(x,y){return x.reduce((s,v,i)=>s+y[i]**2/2+U(x[(i+1)%n]-v),0)/n}
 let H0=energy(p,z),maxE=0,maxMom=0,ap=force(p),aq=force(q);
 function advance(x,y,f){for(let i=0;i<n;i++){y[i]+=h*f[i]/2;x[i]+=h*y[i]}let g=force(x);for(let i=0;i<n;i++)y[i]+=h*g[i]/2;return g}
 function amplitude(){let x=0,y=0;for(let i=0;i<n;i++){x+=(p[i]-q[i])*shape[i];y+=(z[i]-v[i])*shape[i]}return Math.hypot(x,y)*2/n}
 let initial=amplitude(),amps=[initial];for(let j=1;j<=steps*cycles;j++){ap=advance(p,z,ap);aq=advance(q,v,aq);if(j%64===0){maxE=Math.max(maxE,Math.abs(energy(p,z)/H0-1));maxMom=Math.max(maxMom,Math.abs(z.reduce((a,b)=>a+b,0)/n))}if(j%steps===0)amps.push(amplitude())}
 return {eps,steps,cycles,growth:Math.log(amps.at(-1)/initial)/(cycles*half),pred:peak.growth,maxE,maxMom,amps};
}
let cases=[],directs=[],size=[];
for(let [b,c] of laws)for(let C of [4,2]){
 let a=calc(b,c,C,N,2048),f=calc(b,c,C,N,4096);
 const delta=Math.max(...a.rows.map((x,i)=>Math.abs(x.t-f.rows[i].t)));
 if(f.detErr>1e-8||f.orbitErr>1e-8||delta>1e-8)throw Error(JSON.stringify({b,c,C,delta,det:f.detErr,orbit:f.orbitErr}));
 cases.push({b,c,C,half:f.half,k:f.peak.k,growth:f.peak.growth,unstable:f.unstable,traceRef:delta,detErr:f.detErr,orbitErr:f.orbitErr});
 if(f.peak.growth>1e-5){
 let d=direct(f,1e-7,1024,6),dd=direct(f,1e-8,2048,6);
 if(Math.abs(d.growth/f.peak.growth-1)>.003||Math.abs(dd.growth/f.peak.growth-1)>.003||d.maxE>1e-4||dd.maxE>1e-4)throw Error(JSON.stringify({b,c,C,d,dd}));
 directs.push({b,c,C,d,dd});
 }else if(b===0&&c===0){let d=direct(f,1e-7,1024,6);if(Math.abs(d.growth)>.1||d.maxE>1e-4)throw Error(JSON.stringify(d));directs.push({b,c,C,d})}
}
for(let n of [16,64,128])for(let C of [4,2]){let a=calc(1,0,C,n,4096);size.push({n,C,k:a.peak.k,growth:a.peak.growth,unstableCount:a.unstable.length})}
return {E,N,seed0,cases,directs,size};
}
console.log(JSON.stringify(run(),null,2));
~~~
Executed receipt:
~~~json
{
  "E": 0.8,
  "N": 32,
  "seed0": 991205,
  "cases": [
    {
      "b": 0,
      "c": 0,
      "C": 4,
      "half": 1.5707963267948966,
      "k": 16,
      "growth": 0,
      "unstable": [],
      "traceRef": 2.8310687127941492e-14,
      "detErr": 1.2434497875801753e-14,
      "orbitErr": 1.8185973560402857e-14
    },
    {
      "b": 0,
      "c": 0,
      "C": 2,
      "half": 2.221441469079137,
      "k": 8,
      "growth": 4.44950373966719e-8,
      "unstable": [],
      "traceRef": 7.404077351225169e-13,
      "detErr": 9.992007221626409e-15,
      "orbitErr": 1.3292210214455036e-13
    },
    {
      "b": 1,
      "c": 0,
      "C": 4,
      "half": 1.179844486256509,
      "k": 11,
      "growth": 0.41695208739767897,
      "unstable": [
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 2.4202861936828413e-13,
      "detErr": 6.217248937900877e-15,
      "orbitErr": 4.950423751481914e-14
    },
    {
      "b": 1,
      "c": 0,
      "C": 2,
      "half": 1.6685520739550668,
      "k": 7,
      "growth": 0.28862455794117636,
      "unstable": [
        6,
        7
      ],
      "traceRef": 2.8458346790216638e-12,
      "detErr": 7.771561172376096e-15,
      "orbitErr": 5.345788915700478e-14
    },
    {
      "b": 0,
      "c": 1,
      "C": 4,
      "half": 1.1859867201064154,
      "k": 9,
      "growth": 0.6651989708756572,
      "unstable": [
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 9.243716903029053e-13,
      "detErr": 7.771561172376096e-15,
      "orbitErr": 1.3847950564027656e-13
    },
    {
      "b": 0,
      "c": 1,
      "C": 2,
      "half": 1.6772385043688744,
      "k": 6,
      "growth": 0.47383062262423103,
      "unstable": [
        5,
        6,
        7
      ],
      "traceRef": 6.407097075111778e-12,
      "detErr": 7.993605777301127e-15,
      "orbitErr": 9.030623471240062e-14
    },
    {
      "b": 0.5380343915642132,
      "c": 0.6599954974238276,
      "C": 4,
      "half": 1.1553417733931572,
      "k": 10,
      "growth": 0.598606199357838,
      "unstable": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 5.633271626948044e-13,
      "detErr": 5.10702591327572e-15,
      "orbitErr": 5.803951069749402e-14
    },
    {
      "b": 0.5380343915642132,
      "c": 0.6599954974238276,
      "C": 2,
      "half": 1.63390000510878,
      "k": 6,
      "growth": 0.41469113509695055,
      "unstable": [
        5,
        6,
        7
      ],
      "traceRef": 4.77207162674631e-12,
      "detErr": 5.773159728050814e-15,
      "orbitErr": 6.792765135099632e-14
    },
    {
      "b": 0.3799715043278411,
      "c": 0.30411549645941705,
      "C": 4,
      "half": 1.2489519860084346,
      "k": 10,
      "growth": 0.4555187984556075,
      "unstable": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 3.198552533945076e-13,
      "detErr": 6.994405055138486e-15,
      "orbitErr": 5.852523327076753e-14
    },
    {
      "b": 0.3799715043278411,
      "c": 0.30411549645941705,
      "C": 2,
      "half": 1.7662848373659426,
      "k": 7,
      "growth": 0.30634472758950404,
      "unstable": [
        6,
        7
      ],
      "traceRef": 3.3771874186072637e-12,
      "detErr": 6.772360450213455e-15,
      "orbitErr": 3.9303196114337524e-14
    },
    {
      "b": 0.08261830790434033,
      "c": 0.47483866882976145,
      "C": 4,
      "half": 1.276882018558644,
      "k": 10,
      "growth": 0.5072546361546798,
      "unstable": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 4.3942627314663696e-13,
      "detErr": 1.1324274851176597e-14,
      "orbitErr": 1.1519387874137088e-13
    },
    {
      "b": 0.08261830790434033,
      "c": 0.47483866882976145,
      "C": 2,
      "half": 1.8057838681959728,
      "k": 6,
      "growth": 0.3452805245864377,
      "unstable": [
        5,
        6,
        7
      ],
      "traceRef": 4.121702978920894e-12,
      "detErr": 7.549516567451064e-15,
      "orbitErr": 6.208488584347194e-14
    },
    {
      "b": 0.07110805541742593,
      "c": 0.3718178876442835,
      "C": 4,
      "half": 1.3105884937488508,
      "k": 10,
      "growth": 0.45545744082676437,
      "unstable": [
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 3.6992631180510216e-13,
      "detErr": 5.10702591327572e-15,
      "orbitErr": 7.447558195150528e-14
    },
    {
      "b": 0.07110805541742593,
      "c": 0.3718178876442835,
      "C": 2,
      "half": 1.8534520225497566,
      "k": 7,
      "growth": 0.3023671257866579,
      "unstable": [
        6,
        7
      ],
      "traceRef": 3.5987324231712137e-12,
      "detErr": 7.549516567451064e-15,
      "orbitErr": 2.6250052478915542e-14
    },
    {
      "b": 0.40530529769603163,
      "c": 0.036521683796308935,
      "C": 4,
      "half": 1.321833025813577,
      "k": 11,
      "growth": 0.2925951021156364,
      "unstable": [
        10,
        11,
        12,
        13,
        14,
        15
      ],
      "traceRef": 1.4954704141700859e-13,
      "detErr": 7.549516567451064e-15,
      "orbitErr": 5.424480309379476e-14
    },
    {
      "b": 0.40530529769603163,
      "c": 0.036521683796308935,
      "C": 2,
      "half": 1.8693541922982213,
      "k": 7,
      "growth": 0.2071950937732668,
      "unstable": [
        6,
        7
      ],
      "traceRef": 2.057687353840265e-12,
      "detErr": 6.439293542825908e-15,
      "orbitErr": 4.744360286579319e-14
    }
  ],
  "directs": [
    {
      "b": 0,
      "c": 0,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 1.3074367068069493e-9,
        "pred": 0,
        "maxE": 0.000002353097060314724,
        "maxMom": 0,
        "amps": [
          1.9999999989472883e-7,
          1.9999999656465691e-7,
          1.9999999523421078e-7,
          1.9999999723566776e-7,
          1.9999999946044556e-7,
          2.0000000213045866e-7,
          2.0000000235918898e-7
        ]
      }
    },
    {
      "b": 0,
      "c": 0,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 4.429360915598869e-9,
        "pred": 4.44950373966719e-8,
        "maxE": 0.000002353097061869036,
        "maxMom": 7.760002414463812e-23,
        "amps": [
          9.999999999999994e-8,
          1.0000000283134774e-7,
          1.000000054595188e-7,
          1.0000000587902996e-7,
          1.0000000764821088e-7,
          1.0000000985290168e-7,
          1.0000000590373973e-7
        ]
      }
    },
    {
      "b": 1,
      "c": 0,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.41695331732091645,
        "pred": 0.41695208739767897,
        "maxE": 0.0000023971972983316547,
        "maxMom": 8.396061623727746e-16,
        "amps": [
          9.999999999738523e-8,
          1.635485364642071e-7,
          2.674813412280958e-7,
          4.374620517173578e-7,
          7.15463200867735e-7,
          0.0000011701303012467724,
          0.0000019137321520578584
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.41695240704555386,
        "pred": 0.41695208739767897,
        "maxE": 5.992989374759006e-7,
        "maxMom": 3.5388358909926865e-15,
        "amps": [
          1.0000000008029069e-8,
          1.6354841774375674e-8,
          2.6748086271972347e-8,
          4.3746077926272113e-8,
          7.1546029161302e-8,
          1.1701241664492975e-7,
          1.913719821785163e-7
        ]
      }
    },
    {
      "b": 1,
      "c": 0,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.28862529937945514,
        "pred": 0.28862455794117636,
        "maxE": 0.0000023971972999969893,
        "maxMom": 1.9058397315349382e-15,
        "amps": [
          1.0000000000518729e-7,
          1.6186393872502525e-7,
          2.619994411293529e-7,
          4.2408282766968347e-7,
          6.864375500174742e-7,
          0.0000011110954958865296,
          0.0000017984639838824185
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.2886247228266381,
        "pred": 0.28862455794117636,
        "maxE": 5.99298944248261e-7,
        "maxMom": 2.0564812420255444e-15,
        "amps": [
          1.0000000000718018e-8,
          1.6186381911540047e-8,
          2.619990136518701e-8,
          4.240817088009502e-8,
          6.864350292724679e-8,
          1.1110902595420288e-7,
          1.7984536031234762e-7
        ]
      }
    },
    {
      "b": 0,
      "c": 1,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.6652006585512573,
        "pred": 0.6651989708756572,
        "maxE": 0.000002725586866314522,
        "maxMom": 4.385380947269368e-15,
        "amps": [
          9.999999999853582e-8,
          2.2010142232524103e-7,
          4.844467905809004e-7,
          0.0000010662754168247353,
          0.0000023468899582825233,
          0.000005165543938740734,
          0.000011369448371861265
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.665199380907725,
        "pred": 0.6651989708756572,
        "maxE": 6.88995824948968e-7,
        "maxMom": 2.6645352591003757e-15,
        "amps": [
          9.999999993350459e-9,
          2.2010123187948534e-8,
          4.84445624615209e-8,
          1.0662710748897973e-7,
          2.3468764764255907e-7,
          5.165505621242161e-7,
          0.0000011369344998351857
        ]
      }
    },
    {
      "b": 0,
      "c": 1,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.4738317181766449,
        "pred": 0.47383062262423103,
        "maxE": 0.0000027255868719766596,
        "maxMom": 1.9496653589145314e-15,
        "amps": [
          1.0000000000106394e-7,
          2.213838715522727e-7,
          4.901085899617808e-7,
          0.0000010850224465360633,
          0.000002402067164086244,
          0.000005317794780929121,
          0.000011772752143559954
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.4738308780006246,
        "pred": 0.47383062262423103,
        "maxE": 6.889958343858638e-7,
        "maxMom": 1.9452323157477816e-15,
        "amps": [
          1.0000000000565835e-8,
          2.2138366726803698e-8,
          4.901074520678406e-8,
          1.0850182751769833e-7,
          2.402054249924405e-7,
          5.317758011159017e-7,
          0.0000011772652605273256
        ]
      }
    },
    {
      "b": 0.5380343915642132,
      "c": 0.6599954974238276,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.5986077512949057,
        "pred": 0.598606199357838,
        "maxE": 0.000002599819449722318,
        "maxMom": 1.6341095143701523e-15,
        "amps": [
          9.999999999725766e-8,
          1.9968995463873497e-7,
          3.987610821879415e-7,
          7.962865831765229e-7,
          0.0000015901059082981934,
          0.0000031752849825124696,
          0.000006340731578141729
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.5986065797716489,
        "pred": 0.598606199357838,
        "maxE": 6.499541083115901e-7,
        "maxMom": 7.688294445529209e-15,
        "amps": [
          1.0000000007778712e-8,
          1.996897805859984e-8,
          3.987602247985292e-8,
          7.962837271513679e-8,
          1.5900978208184577e-7,
          3.175264008618444e-7,
          6.34068009000458e-7
        ]
      }
    },
    {
      "b": 0.5380343915642132,
      "c": 0.6599954974238276,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.41469222902630615,
        "pred": 0.41469113509695055,
        "maxE": 0.00000259981944594756,
        "maxMom": 3.0271666223214438e-15,
        "amps": [
          9.999999998570379e-8,
          1.9690773992473743e-7,
          3.8772677593498185e-7,
          7.634645170359933e-7,
          0.0000015033217299627055,
          0.0000029601588452316522,
          0.0000058287858380077
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.41469141223724704,
        "pred": 0.41469113509695055,
        "maxE": 6.499541093107908e-7,
        "maxMom": 2.5966030665972996e-15,
        "amps": [
          1.0000000001369939e-8,
          1.969075565116111e-8,
          3.877258929735514e-8,
          7.634617216899562e-8,
          1.5033140518006066e-7,
          2.960139445235139e-7,
          5.828739166931878e-7
        ]
      }
    },
    {
      "b": 0.3799715043278411,
      "c": 0.30411549645941705,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.4555202300830586,
        "pred": 0.4555187984556075,
        "maxE": 0.0000023191852529524937,
        "maxMom": 2.373101715136272e-15,
        "amps": [
          1.0000000000129091e-7,
          1.7663625927979394e-7,
          3.120038199169099e-7,
          5.511122021136344e-7,
          9.734645967291058e-7,
          0.000001719492566399252,
          0.0000030372493392210627
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.45551914406457067,
        "pred": 0.4555187984556075,
        "maxE": 5.79795972455166e-7,
        "maxMom": 5.072331443756184e-15,
        "amps": [
          9.999999995746866e-9,
          1.766360678773337e-8,
          3.1200307960564826e-8,
          5.511101217839869e-8,
          9.734595001275454e-8,
          1.7194810854285129e-7,
          3.037224619914955e-7
        ]
      }
    },
    {
      "b": 0.3799715043278411,
      "c": 0.30411549645941705,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.30634546719592015,
        "pred": 0.30634472758950404,
        "maxE": 0.0000023191852484005793,
        "maxMom": 2.5290608984384388e-15,
        "amps": [
          9.999999999904645e-8,
          1.7178830710789048e-7,
          2.9511238043451054e-7,
          5.069689169246063e-7,
          8.70913984535178e-7,
          0.0000014961295609128667,
          0.0000025701776710453806
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.30634491643182443,
        "pred": 0.30634472758950404,
        "maxE": 5.797959696796084e-7,
        "maxMom": 3.4142492157858387e-15,
        "amps": [
          1.0000000003409675e-8,
          1.71788210503175e-8,
          2.951119375475881e-8,
          5.069676311372755e-8,
          8.709108460081501e-8,
          1.4961225179349076e-7,
          2.570162670280272e-7
        ]
      }
    },
    {
      "b": 0.08261830790434033,
      "c": 0.47483866882976145,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.5072560584602454,
        "pred": 0.5072546361546798,
        "maxE": 0.000002377065726033578,
        "maxMom": 1.7763568394002505e-15,
        "amps": [
          1.0000000000081361e-7,
          1.911150574843886e-7,
          3.652498863132804e-7,
          6.980481052823306e-7,
          0.0000013340761975614086,
          0.0000025496227427555536,
          0.000004872717287801192
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.5072549826166218,
        "pred": 0.5072546361546798,
        "maxE": 5.94265896491919e-7,
        "maxMom": 2.831068712794149e-15,
        "amps": [
          9.999999999840976e-9,
          1.9111488258841614e-8,
          3.652490703316491e-8,
          6.980455123913295e-8,
          1.33406923793063e-7,
          2.5496055822687117e-7,
          4.872677125197196e-7
        ]
      }
    },
    {
      "b": 0.08261830790434033,
      "c": 0.47483866882976145,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.3452814786611883,
        "pred": 0.3452805245864377,
        "maxE": 0.000002377065730807537,
        "maxMom": 2.9712724550337106e-15,
        "amps": [
          9.999999999658655e-8,
          1.8654519174781123e-7,
          3.4799120984663063e-7,
          6.491611696116976e-7,
          0.0000012109795442393423,
          0.000002259025242220988,
          0.000004214105083759882
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.34528076582679174,
        "pred": 0.3452805245864377,
        "maxE": 5.942658997115657e-7,
        "maxMom": 3.98595781752438e-15,
        "amps": [
          9.999999997436733e-9,
          1.8654500270076637e-8,
          3.479904276890167e-8,
          6.491588367901475e-8,
          1.2109735208878506e-7,
          2.2590109035313956e-7,
          4.214072535944425e-7
        ]
      }
    },
    {
      "b": 0.07110805541742593,
      "c": 0.3718178876442835,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.45545882299042734,
        "pred": 0.45545744082676437,
        "maxE": 0.0000023574579466334455,
        "maxMom": 3.858025010572419e-15,
        "amps": [
          1.0000000000218414e-7,
          1.8165126248982072e-7,
          3.2997198475217085e-7,
          5.993986840435189e-7,
          0.0000010888160697388239,
          0.0000019778496024814612,
          0.0000035927914526035034
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.4554577785043312,
        "pred": 0.45545744082676437,
        "maxE": 5.893640415699508e-7,
        "maxMom": 2.095545958979983e-15,
        "amps": [
          1.0000000005394095e-8,
          1.816510943866297e-8,
          3.299712340934354e-8,
          5.993964455862025e-8,
          1.0888103712108236e-7,
          1.9778363027848432e-7,
          3.5927619457349746e-7
        ]
      }
    },
    {
      "b": 0.07110805541742593,
      "c": 0.3718178876442835,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.3023678454481779,
        "pred": 0.3023671257866579,
        "maxE": 0.0000023574579448570887,
        "maxMom": 2.292238135738851e-15,
        "amps": [
          9.999999999550879e-8,
          1.7514143071413357e-7,
          3.0674538871526243e-7,
          5.372386812478832e-7,
          9.409283065306707e-7,
          0.0000016479567189742893,
          0.000002886257485424327
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.3023672956168975,
        "pred": 0.3023671257866579,
        "maxE": 5.893640473431105e-7,
        "maxMom": 4.264441752529027e-15,
        "amps": [
          9.999999996328774e-9,
          1.7514134265466108e-8,
          3.067449328062679e-8,
          5.372372720225596e-8,
          9.409247621124517e-8,
          1.6479485724086663e-7,
          2.8862398364824844e-7
        ]
      }
    },
    {
      "b": 0.40530529769603163,
      "c": 0.036521683796308935,
      "C": 4,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.2925962064261361,
        "pred": 0.2925951021156364,
        "maxE": 0.000002201279011959656,
        "maxMom": 2.5673907444456745e-15,
        "amps": [
          9.999999999728303e-8,
          1.47220763171504e-7,
          2.167395749774014e-7,
          3.1908575177394017e-7,
          4.697606407164815e-7,
          6.915854522255535e-7,
          0.0000010181577636833843
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.29259536536079733,
        "pred": 0.2925951021156364,
        "maxE": 5.503195179556997e-7,
        "maxMom": 1.9220736113823023e-15,
        "amps": [
          1.0000000000713976e-8,
          1.4722062547019508e-8,
          2.1673913676702812e-8,
          3.190847407568598e-8,
          4.697585958578896e-8,
          6.915816427627048e-8,
          1.018150972197604e-7
        ]
      }
    },
    {
      "b": 0.40530529769603163,
      "c": 0.036521683796308935,
      "C": 2,
      "d": {
        "eps": 1e-7,
        "steps": 1024,
        "cycles": 6,
        "growth": 0.20719570838064771,
        "pred": 0.2071950937732668,
        "maxE": 0.000002201279011959656,
        "maxMom": 3.3350879258023835e-15,
        "amps": [
          1.0000000000976991e-7,
          1.473030620863269e-7,
          2.1698196115549116e-7,
          3.1962115965891796e-7,
          4.708119033870788e-7,
          6.935205806301585e-7,
          0.0000010215774003053046
        ]
      },
      "dd": {
        "eps": 1e-8,
        "steps": 2048,
        "cycles": 6,
        "growth": 0.20719523095901982,
        "pred": 0.2071950937732668,
        "maxE": 5.503195193989896e-7,
        "maxMom": 1.3274413882764595e-15,
        "amps": [
          1.0000000002678709e-8,
          1.4730295213789483e-8,
          2.169815986342355e-8,
          3.19620337770419e-8,
          4.708102653143645e-8,
          6.935175190154475e-8,
          1.0215719301299537e-7
        ]
      }
    }
  ],
  "size": [
    {
      "n": 16,
      "C": 4,
      "k": 5,
      "growth": 0.4070644531828826,
      "unstableCount": 3
    },
    {
      "n": 16,
      "C": 2,
      "k": 3,
      "growth": 0.24048155634223117,
      "unstableCount": 1
    },
    {
      "n": 64,
      "C": 4,
      "k": 21,
      "growth": 0.41963632699479375,
      "unstableCount": 15
    },
    {
      "n": 64,
      "C": 2,
      "k": 13,
      "growth": 0.29297626997837306,
      "unstableCount": 4
    },
    {
      "n": 128,
      "C": 4,
      "k": 43,
      "growth": 0.4199574185909751,
      "unstableCount": 30
    },
    {
      "n": 128,
      "C": 2,
      "k": 27,
      "growth": 0.29695623008337646,
      "unstableCount": 9
    }
  ]
}
~~~
Manager synthesis: use instability bands to distinguish exact symmetry-selected coherent periodic solutions from robust natural attractors; neither constant energy nor equal strain forces one typical spectrum. Next distinct test should use a generic independently prepared broadband ensemble and actual mixing/transport observables, not another FPUT invariant mode sweep. No user notification.