# SC142 — finite conservative dynamical storage in closed wave loops: spectral count and pulse-delay sum rule
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal model; P1/G1 OPEN. Manager handoff: finite internal dynamical storage changes the fixed-delay impulse response qualitatively, but adds only finite spectral phase winding; it cannot turn the linear count into the Riemann-zero count. Test physical storage and pulse centroid separately.

## Continuity
Root AGENTS a45bff80, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, native CI c07ae65d (unrelated PASS 47878407201); current BOARD 400043ea through M143, main computation b5cf0ec0 and scattering 9a87e999, SC141 exact commit 18444c5f176d04b5e2675c68753034b2b0c5c5d9 and file d86830ee. Root and relevant scoped records read; native state/log and long board inspected by excerpts and targeted searches, not exhaustive. Earlier hyperbolic and recoiling mirror work (M16–29, M34) precludes simply repeating those. M143 manager investigates magnetic phase-space returns, not this storage model. Decision: test dispersive internal storage before continuously changing material geometry, because SC141 explicitly left dispersive storage open. This is not a self-consistent moving geometry experiment. No full historical transcript recovery, literature priority claim, independent audit, or CI validation of this certificate. User's current mission supersedes native work queue. No old files, workflow, gates or schedules edited.

## Model and exact discriminator
Physical traveling envelopes normalized so |u|² is energy flux, |b|² stored energy. A lossless single-channel side resonator with complex amplitude b has equations
  db/dt=(-gamma-i Omega)b+sqrt(2 gamma)u,
  y=u-sqrt(2 gamma)b,
with gamma>0 the port coupling (not intrinsic dissipation), Omega real. Directly d|b|²/dt=|u|²-|y|². Units gamma,Omega,omega inverse time; propagation times positive. Use exp(-i omega t) and normalize time by first loop delay. For harmonic incidence b/u=sqrt(2 gamma)/(gamma-i(omega-Omega)); y/u=(delta-i gamma)/(delta+i gamma), delta=omega-Omega. Unit modulus, continuous phase theta=pi+2 atan(delta/gamma) with derivative 2 gamma/(delta²+gamma²)=|b/u|². A cascade of K such lossless stages adds phases and stored energies per unit incident flux, since every stage sees the same harmonic intensity. Its additional group delay D is nonnegative and integral over the full real frequency axis is exactly 2pi K. This includes negative frequencies in the ideal complex-envelope model, not an assertion about full Maxwell positive-frequency modes. Finite-band area <=2pi K. The parameters are material properties chosen for tests, not fitted constants.

Close two chiral dispersionless propagation loops (delays 1,L), each with a cascade A,B, with fixed mixing rotation R(alpha), alpha=pi/4 in numerical tests. Fixed phases h1,h2 do no work. Total energy sum of guide integrals (in travel-time coordinates) plus resonator energies is exactly conserved by the telescoping local flux law and unitary mixing. Stationary transfer U=diag(exp(i q1),exp(i q2))R with q1=omega+h1+theta_A, q2=L omega+h2+theta_B. Its two continuous eigenphases e_±=(q1+q2)/2 ± acos(cos(alpha)cos((q1-q2)/2)). Derivative of acos(cos(alpha)cos d) has absolute value <=1, hence each e'_±>=min(q1',q2')>=min(1,L)>0. For real omega every internal resonator is uniquely eliminated (gamma>0), so no hidden pure resonator stationary eigenmodes at zero guide amplitude. Multiplicity counted by phase crossings. Number of eigenfrequencies on (a,b] equals
  (1+L)(b-a)/(2pi) + (1/(2pi)) integral_a^b (D_A+D_B) d omega + error, |error|<2.
Proof: count integer multiples of 2pi between each eigenphase's endpoints by floor differences and sum. In particular extra term lies between 0 and K for the total resonator number K. For equal propagation delays and differing finite storage configurations the difference in their counts is bounded by their finite storage counts plus <4, independent of bandwidth. A finite number of resonators cannot produce superlinear count Omega log Omega of zeta zeros (nor exponential count of prime logarithms) under constant linear frequency conversion. Arbitrarily sharp individual resonances do not alter their integrated area. This exact result is for the specified cascade and ideal mixing, not a proof for arbitrary dispersive Hamiltonians, nonlinear material or infinite reservoir; it is not an RH proof or a broad falsification of RH-as-physics. Unlike SC141, the impulse response contains a continuous ringdown after the arrival, not a finite discrete set of distinct path times. Do not equate these tails with primitive recurrence lengths.

## Independent physical readout of storage
For an open cascade and finite-energy pulse with zero initial/final stored energy, let S=sum |b|². Energy balance S'=|u|²-|y|² implies
  integral t(|y|²-|u|²)dt = integral S dt,
by integration by parts with tS->0. Dividing by incident pulse energy gives output minus input energy-centroid time. Parseval gives integral S dt=(1/(2pi)) integral |U(omega)|² D(omega)d omega. For u=exp(-t²/2)exp(-i wc t), this is integral exp(-(omega-wc)²)D(omega)d omega. Unlike count alone, this relates an independently measurable time-domain delay to actual stored energy and calibrated port widths. Prediction: narrow resonances concentrate delay rather than increase total area; sweep carrier and record both centroid and ringdown energy with independently calibrated coupling, matching pulse energies. A Gaussian pulse of finite bandwidth measures a weighted average, not a point group delay. Open pulse simulations test local components, not full closed-loop time evolution.

## Executed numerical certificate
Two runs (initial and replay embedded here) in local JS. Frequency test seven setups, 21 count windows, 7 Simpson integrals on 24000 panels and 1201 finite derivative and storage comparisons per setup. Empty, golden, sqrt(2), power, linear, seeded random and static random phase controls; last is a phase-shift control, not time-dependent dephasing. Widths matched by stage index; total storage K matched except empty. Geometry differs for some configurations; no claim of isolating geometry from frequency arrangement across those comparisons. Golden versus random and static-phase share L. Count roots are analytic phase bisections with determinant residual check, not independent eigensolver. Open-chain pulse test four configurations at dt=.01 and .005, RK4 for complex resonator amplitudes and trapezoid flux/energy ledger, independent frequency-domain Simpson comparison on [-8,8] relative to carrier, 16000 panels. Same input energy, finite time [-8,48], zero initial amplitudes. All assertions passed in both runs. Max determinant residual 6.41e-13, count discrepancy .812 modes, phase derivative error 4.68e-9, harmonic storage identity error 3.56e-15, area quadrature error 1.10e-12. Fine time flux ledger max absolute error 2.49e-6, reduces about fourfold under step halving; max terminal energy 1.32e-12; fine stored-time integral vs spectral prediction discrepancy <1.5e-10, centroid moment discrepancy <3e-10. Golden pulse stores less time-integrated energy than all tested controls at carrier 10; not a general optimization or matched resonance overlap. All these are conventional conservative storage effects. No prime-specific spectrum, experimental calibration, independently generated logarithmic hierarchy, physical novelty priority or broad decisive falsification. No routine notification.

## Reproduction (JavaScript)
~~~javascript
const run = ()=>{
 const pi=Math.PI,tau=2*pi,phi=(1+Math.sqrt(5))/2,alpha=pi/4,c=Math.cos(alpha);
 let seed=142;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const mk=(fn)=>Array.from({length:6},(_,j)=>[fn(j+1),.25+.05*j]);
 const random=mk(()=>2+50*rand());
 const controls=[
 ["empty",phi,[],[],0,0],
 ["golden",phi,mk(j=>2*phi**j),mk(j=>3*phi**j),0,0],
 ["non-golden",Math.sqrt(2),mk(j=>2*Math.sqrt(2)**j),mk(j=>3*Math.sqrt(2)**j),0,0],
 ["power",2,mk(j=>j*j),mk(j=>1.5*j*j),0,0],
 ["linear",2,mk(j=>5*j),mk(j=>7*j),0,0],
 ["random",phi,random,mk(()=>2+50*rand()),0,0],
 ["static-phase",phi,mk(j=>2*phi**j),mk(j=>3*phi**j),tau*rand(),tau*rand()]
 ];
 let maxDet=0,maxCount=0,maxDerivative=0,maxEnergy=0,maxArea=0;const rows=[];
 function phase(w,arr){return arr.reduce((p,[o,g])=>p+pi+2*Math.atan((w-o)/g),0)}
 function delay(w,arr){return arr.reduce((p,[o,g])=>p+2*g/(g*g+(w-o)**2),0)}
 function storage(w,arr){return arr.reduce((p,[o,g])=>p+(Math.sqrt(2*g)/Math.hypot(g,w-o))**2,0)}
 for(const [name,L,A,B,h1,h2] of controls){
  const q=w=>[w+h1+phase(w,A),L*w+h2+phase(w,B)];
  const e=(w,s)=>{const [x,y]=q(w);return (x+y)/2+s*Math.acos(c*Math.cos((x-y)/2))};
  const lo=.1234567, vals=[];
  for(const width of [20,100,500]){
   const hi=lo+width,roots=[];
   for(const s of [-1,1])for(let k=Math.floor(e(lo,s)/tau)+1;k<=Math.floor(e(hi,s)/tau);k++){
    let a=lo,b=hi;for(let i=0;i<55;i++){const m=(a+b)/2;if(e(m,s)<tau*k)a=m;else b=m}
    const w=(a+b)/2,[x,y]=q(w);roots.push(w);
    maxDet=Math.max(maxDet,Math.hypot(1-c*(Math.cos(x)+Math.cos(y))+Math.cos(x+y),-c*(Math.sin(x)+Math.sin(y))+Math.sin(x+y)));
   }
   const extra=(phase(hi,A)+phase(hi,B)-phase(lo,A)-phase(lo,B))/tau;
   const expected=width*(1+L)/tau+extra,err=Math.abs(roots.length-expected);
   maxCount=Math.max(maxCount,err);
   if(err>=2||extra<0||extra>A.length+B.length+1e-12)throw Error("count");
   vals.push([width,roots.length,expected,extra]);
  }
  const a=-20,b=100,n=24000,dx=(b-a)/n;
  let integ=0;
  for(let i=0;i<=n;i++){const w=a+i*dx,da=delay(w,A)+delay(w,B);
   integ+=(i===0||i===n?1:i%2?4:2)*da;
   if(i%20===0){const d=1e-5,fd=(phase(w+d,A)+phase(w+d,B)-phase(w-d,A)-phase(w-d,B))/(2*d);maxDerivative=Math.max(maxDerivative,Math.abs(fd-da));maxEnergy=Math.max(maxEnergy,Math.abs(storage(w,A)+storage(w,B)-da))}
  }
  integ*=dx/3;const exact=phase(b,A)+phase(b,B)-phase(a,A)-phase(a,B);maxArea=Math.max(maxArea,Math.abs(integ-exact));
  rows.push({name,L,K:A.length+B.length,vals,integratedDwell:integ/tau});
 }
 if(maxDet>1e-9||maxDerivative>1e-6||maxEnergy>1e-12||maxArea>1e-6)throw Error(JSON.stringify({maxDet,maxDerivative,maxEnergy,maxArea}));
 return {rows,maxDet,maxCount,maxDerivative,maxEnergy,maxArea};
};
function pulses(){
 const phi=(1+Math.sqrt(5))/2, wc=10, mk=f=>Array.from({length:6},(_,j)=>[f(j+1),.25+.05*j]);
 let seed=142;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const sets=[["golden",mk(j=>2*phi**j)],["non-golden",mk(j=>2*Math.sqrt(2)**j)],["power",mk(j=>j*j)],["random",mk(()=>2+50*rnd())]];
 function calc(A,h){
  const K=A.length,z=new Float64Array(2*K),r=new Float64Array(2*K);let I=0,O=0,J=0,Eerr=0,mu=0,prev=null;
  const f=(t,z,d)=>{let x=Math.exp(-t*t/2),y=0,ins=x*x,S=0;
   for(let j=0;j<K;j++){const [o,g]=A[j],a=z[2*j],b=z[2*j+1],d0=wc-o,c=Math.sqrt(2*g);
    if(d){d[2*j]=-g*a-d0*b+c*x;d[2*j+1]=d0*a-g*b+c*y;}
    S+=a*a+b*b;x-=c*a;y-=c*b;
   }return [ins,x*x+y*y,S,t*(x*x+y*y-ins)];
  };
  const k1=r,k2=r.slice(),k3=r.slice(),k4=r.slice(),v=r.slice(),N=Math.round(56/h);
  for(let i=0;i<=N;i++){let t=-8+i*h,cur=f(t,z,k1);
   if(prev){I+=h*(cur[0]+prev[0])/2;O+=h*(cur[1]+prev[1])/2;J+=h*(cur[2]+prev[2])/2;mu+=h*(cur[3]+prev[3])/2;Eerr=Math.max(Eerr,Math.abs(cur[2]+O-I));}
   prev=cur;if(i===N)break;
   for(let j=0;j<z.length;j++)v[j]=z[j]+h*k1[j]/2;f(t+h/2,v,k2);
   for(let j=0;j<z.length;j++)v[j]=z[j]+h*k2[j]/2;f(t+h/2,v,k3);
   for(let j=0;j<z.length;j++)v[j]=z[j]+h*k3[j];f(t+h,v,k4);
   for(let j=0;j<z.length;j++)z[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
  }return {I,O,J,mu,Eerr,terminal:prev[2]};
 }
 let rows=[];
 for(const [name,A] of sets){let pred=0;const n=16000,h=16/n;
  for(let i=0;i<=n;i++){let v=-8+i*h,d=A.reduce((s,[o,g])=>s+2*g/(g*g+(wc+v-o)**2),0);pred+=(i===0||i===n?1:i%2?4:2)*Math.exp(-v*v)*d;}pred*=h/3;
  const coarse=calc(A,.01),fine=calc(A,.005);
  if(Math.abs(fine.J-pred)>2e-5||fine.Eerr>1e-4||Math.abs(fine.mu-fine.J)>1e-6||fine.terminal>1e-10)throw Error(JSON.stringify({name,pred,coarse,fine}));
  rows.push({name,pred,coarse,fine});
 }return rows;
}
console.log(JSON.stringify({frequency:run(),pulse:pulses()},null,2));
~~~

## Actual replay output
~~~json
{
  "frequency": {
    "rows": [
      {
        "name": "empty",
        "L": 1.618033988749895,
        "K": 0,
        "vals": [
          [
            20,
            9,
            8.333461009842745,
            0
          ],
          [
            100,
            42,
            41.66730504921373,
            0
          ],
          [
            500,
            208,
            208.33652524606865,
            0
          ]
        ],
        "integratedDwell": 0
      },
      {
        "name": "golden",
        "L": 1.618033988749895,
        "K": 12,
        "vals": [
          [
            20,
            16,
            15.465148147556762,
            7.131687137714017
          ],
          [
            100,
            53,
            53.51881436561089,
            11.851509316397166
          ],
          [
            500,
            220,
            220.2041960398899,
            11.867670793821253
          ]
        ],
        "integratedDwell": 11.941647903488217
      },
      {
        "name": "non-golden",
        "L": 1.4142135623730951,
        "K": 12,
        "vals": [
          [
            20,
            19,
            18.372286011045304,
            10.687605568421867
          ],
          [
            100,
            50,
            50.21948514195484,
            11.796082928837658
          ],
          [
            500,
            204,
            203.9263596544323,
            11.809348588846385
          ]
        ],
        "integratedDwell": 11.936097389141441
      },
      {
        "name": "power",
        "L": 2,
        "K": 12,
        "vals": [
          [
            20,
            16,
            16.317916807977554,
            6.7686202224638325
          ],
          [
            100,
            59,
            59.48939932835043,
            11.742916400781832
          ],
          [
            500,
            250,
            250.4917682301952,
            11.759353592352184
          ]
        ],
        "integratedDwell": 11.941120650177062
      },
      {
        "name": "linear",
        "L": 2,
        "K": 12,
        "vals": [
          [
            20,
            15,
            15.198702873334469,
            5.6494062878207485
          ],
          [
            100,
            60,
            59.64023402796592,
            11.89375110039732
          ],
          [
            500,
            251,
            250.64220455938192,
            11.9097899215389
          ]
        ],
        "integratedDwell": 11.9455286651623
      },
      {
        "name": "random",
        "L": 1.618033988749895,
        "K": 12,
        "vals": [
          [
            20,
            14,
            13.188721395129019,
            4.855260385286274
          ],
          [
            100,
            53,
            53.52613677842375,
            11.858831729210019
          ],
          [
            500,
            220,
            220.21363455975836,
            11.877109313689727
          ]
        ],
        "integratedDwell": 11.944253343637333
      },
      {
        "name": "static-phase",
        "L": 1.618033988749895,
        "K": 12,
        "vals": [
          [
            20,
            15,
            15.465148147556762,
            7.131687137714017
          ],
          [
            100,
            53,
            53.51881436561089,
            11.851509316397166
          ],
          [
            500,
            220,
            220.2041960398899,
            11.867670793821253
          ]
        ],
        "integratedDwell": 11.941647903488217
      }
    ],
    "maxDet": 6.401033140830515e-13,
    "maxCount": 0.8112786048709815,
    "maxDerivative": 4.672280340400903e-9,
    "maxEnergy": 3.552713678800501e-15,
    "maxArea": 1.0942358130705543e-12
  },
  "pulse": [
    {
      "name": "golden",
      "pred": 1.2877794835004082,
      "coarse": {
        "I": 1.7724538509055154,
        "O": 1.7724538507406722,
        "J": 1.2877794852671696,
        "mu": 1.2877794877486761,
        "Eerr": 0.000006649314938211859,
        "terminal": 1.3294295957076495e-15
      },
      "fine": {
        "I": 1.7724538509055139,
        "O": 1.7724538509117678,
        "J": 1.287779483611119,
        "mu": 1.287779483758067,
        "Eerr": 0.0000016625779803991492,
        "terminal": 1.3294295128611682e-15
      }
    },
    {
      "name": "non-golden",
      "pred": 2.289534282849492,
      "coarse": {
        "I": 1.7724538509055154,
        "O": 1.772453852658889,
        "J": 2.2895342851162197,
        "mu": 2.2895342869697313,
        "Eerr": 0.000009939423271321246,
        "terminal": 2.890598287877173e-18
      },
      "fine": {
        "I": 1.7724538509055139,
        "O": 1.7724538510158583,
        "J": 2.289534282991305,
        "mu": 2.2895342831048477,
        "Eerr": 0.000002484732569474346,
        "terminal": 2.89059761228218e-18
      }
    },
    {
      "name": "power",
      "pred": 2.3952270693722273,
      "coarse": {
        "I": 1.7724538509055154,
        "O": 1.7724538508087881,
        "J": 2.395227070274389,
        "mu": 2.395227074812399,
        "Eerr": 0.000007829292303362934,
        "terminal": 4.851903312488464e-15
      },
      "fine": {
        "I": 1.7724538509055139,
        "O": 1.772453850913723,
        "J": 2.395227069428724,
        "mu": 2.395227069704057,
        "Eerr": 0.000001957818734465988,
        "terminal": 4.8519032648938675e-15
      }
    },
    {
      "name": "random",
      "pred": 4.697249869786816,
      "coarse": {
        "I": 1.7724538509055154,
        "O": 1.772453849317349,
        "J": 4.697249870447119,
        "mu": 4.697249871084376,
        "Eerr": 0.00000900632088707276,
        "terminal": 1.3171045906074994e-12
      },
      "fine": {
        "I": 1.7724538509055139,
        "O": 1.7724538508583096,
        "J": 4.6972498698262415,
        "mu": 4.697249869867621,
        "Eerr": 0.0000022519428490852533,
        "terminal": 1.3171045905999528e-12
      }
    }
  ]
}
~~~

RESUME HERE: P1/G1 OPEN. Retire finite stationary storage cascades as a direct arithmetic count generator. Next distinct experiment: autonomous reciprocal nonlinear or unbounded internal storage with an independently measured creation/activation rate of new recurrence scales; avoid manager M143 magnetic and previous recoil/geodesic repetitions; explicitly distinguish actual phase-space recurrence from spectral sidebands. No finite fit of prime lengths. No direct bot messaging available; this note is manager handoff.
