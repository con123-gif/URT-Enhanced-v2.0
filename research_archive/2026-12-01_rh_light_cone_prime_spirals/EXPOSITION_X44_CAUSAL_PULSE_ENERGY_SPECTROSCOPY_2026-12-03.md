# X44 — 2026-12-03 — causal pulse energy spectroscopy, not orbit counting

Manager handoff, M39 assignment to Exposition: distinguish primitive orbit count from Koopman modes and local energy weight from eigenvalue count. Preflight: root AGENTS, state, newest research log, protocol, continuity, CI summary (09:51 UTC PASS for earlier 28538ce), BOARD M39, X43, PRIME_GEOMETRY PG39. PG38/M39 already establish that primitive cycles and half threshold coexist with no nonconstant point modes; PG39 independently tests nonlinear map. No repetition of map scans or M39 static EKG eigensolves. PG38 abbreviated commit lookup returned 422; PG39 main record and manager's audit available. Full historical archive not recovered.

Hypothesis: finite-duration, local, matched source velocity spectroscopy can report apparent subthreshold energy even if physical spectrum has no subthreshold modes; infinite orbit/eigenvalue counts do not determine an energy spectrum. Distinct from M39's static Coulomb detuning density: here measure actual time-domain pulse. Natural length L0, time L0/c, positive gap b=1, dimensionless radial coordinate; shifted squared frequency E=omega^2-1. Independently chosen soft-core potentials, not EKG solutions, no arithmetic input.

For real positive self-adjoint D, wave q_tt=-Dq, q(0)=0, q_t(0)=f normalized in L2. Energy is 1/2. Matched velocity C(t)=<f,q_t(t)>=<f,cos(t sqrt D)f>. By spectral theorem C is Fourier transform of a symmetric probability measure on signed frequencies, each mode has mass |<f,u_j>|²/2 at each sign. Physical injected energy in a positive frequency band equals half the positive-frequency doubled mass. This is NOT total eigenvalue count or spatial return energy. A vanishing signed C does not imply zero kinetic energy in the receiver support: Cauchy-Schwarz only bounds |C|² by local squared velocity, not vice versa. A single matched receiver cannot see energy in directions orthogonal to its profile. Same apparatus with two unit pulses has same spectrum and injected energy but can give different measured weights. A primitive periodic point count is similarly not a unitary-mode measurement (PG38/39); neither a count nor a half threshold substitutes for positive energy spectral mass.

Numerical measurement: centered leapfrog q_{n+1}=2q_n-q_{n-1}-dt² D_h q_n, q_0=0,q_1=dt f. For eigenvalue lambda>0 with dt² lambda<4, theta=2 asin(dt sqrt(lambda)/2). Centered velocity (q_{n+1}-q_{n-1})/(2dt) exactly has modal coefficient cos(n theta), so C_n uses unit total initial velocity spectral weight. Discrete conserved energy 2 E_{n+1/2}=|| (q_{n+1}-q_n)/dt ||²+<q_n,D_h q_{n+1}>=1. Positive global invariant under CFL, not a local positive density claim. Exact numerical dispersion correction maps physical band endpoints E to theta(E)=2 asin(dt sqrt(1+E)/2). With N samples, Fejer-smoothed symmetric measure has density (1+2 sum_{n=1}^{N-1}(1-n/N)C_n cos(n theta))/(2pi). This is convolution with the nonnegative periodic kernel K_N=|sum_{j=0}^{N-1}exp(ij theta)|²/(2pi N); integral exactly 1. Integrating positive band [a,b] and doubling gives (b-a)/pi+(2/pi) sum (1-n/N) C_n [sin(nb)-sin(na)]/n. Measured band energy fraction, not exact band mass at finite N. For any circular interval union S and angular margin d, tail bound eps=min(1,2 cot(d/2)/(pi N)) follows from K_N<=1/(2pi N sin²(theta/2)); (1-eps)mu(S eroded by d)<=smoothed mu(S)<=mu(S expanded by d)+eps. For paired positive/negative intervals away from 0 and pi, this directly applies to doubled positive mass (code uses looser +2eps upper bound and uncapped epsilon). Finite resolution worsens near threshold; no nonzero subgap eigenweight claim from leakage alone. Cannot infer late spatial return energy from C(t). Independent observable: array-resolved local kinetic energy and, if required, spatial gradients and potential energy. No fitted arithmetic.

Executed JS direct finite-difference time propagation on two grids (h=.25,dt=.125 and h=.125,dt=.0625), duration 256, L=600. Maximum numerical stencil reach from compact source 516 < L, so no boundary reflection can return within record, even at grid stencil speed. Positive stiffness and CFL checked; no laboratory or full curved-source wave experiment. Generic power-law, screened, random compact perturbations, exact free controls, and two pulse profiles in identical Coulomb-soft apparatus. Exact free finite-grid sine eigenbasis independently checks normalized spectral mass and six measured correlation samples on each grid; free model has no below-gap modes exactly. First JS attempt failed parser due to unary exponentiation; corrected before execution. All final assertions passed. Grid refinement empirical; finite duration biases, numerical dispersion map, no interval certification. Parameter choices independent illustrative values. Results (weights ordered by shifted squared-frequency bands; missK is twice local kinetic energy divided by initial total energy times 1/2, equivalently local kinetic energy / initial energy; missC is signed matched receiver):
```json
{
  "rows": [
    {
      "coarse": {
        "name": "coulomb_soft",
        "h": 0.25,
        "dt": 0.125,
        "drift": 1.9984014443252818e-15,
        "missTime": 3.875,
        "missC": -0.029792431447896006,
        "missK": 0.29657483816030084,
        "weights": [
          0.11823219157151045,
          0.07334587703180477,
          0.03348339076588093,
          0.037290780159324265
        ],
        "half": [
          0.10054898233686842,
          0.07275291521554253,
          0.03906339130187407,
          0.035142454453511086
        ]
      },
      "fine": {
        "name": "coulomb_soft",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 6.661338147750939e-15,
        "missTime": 3.875,
        "missC": -0.029766107432662264,
        "missK": 0.2865922736318953,
        "weights": [
          0.11798841756434408,
          0.07314798700733999,
          0.03339330407363865,
          0.03720502538439483
        ],
        "half": [
          0.10032075733059989,
          0.07255771589820052,
          0.039014335173079534,
          0.03504950068433833
        ]
      }
    },
    {
      "coarse": {
        "name": "free",
        "h": 0.25,
        "dt": 0.125,
        "drift": 1.4432899320127035e-15,
        "missTime": 6.125,
        "missC": -0.014532633344144083,
        "missK": 0.24250558760679766,
        "weights": [
          0.0018877390196977528,
          0.03885093906288686,
          0.00247246659203242,
          0.011515267118244604
        ],
        "half": [
          0.003981142850809315,
          0.037216438874330855,
          0.004661176166070689,
          0.011576062033783233
        ],
        "freeExact": {
          "mass": [
            0,
            0.04038697510701844,
            0,
            0.012185873725277706
          ],
          "inner": [
            0,
            0.010545606374986862,
            0,
            0
          ],
          "outer": [
            0.0013885650879753644,
            0.06621506577415248,
            0.008096824552217982,
            0.026812357635846502
          ],
          "eps": 0.33157270096764146,
          "correlationError": 2.4424906541753444e-15,
          "weightSum": 1.0000000000000009
        }
      },
      "fine": {
        "name": "free",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 4.884981308350689e-15,
        "missTime": 3.5625,
        "missC": -0.004158645854392422,
        "missK": 0.2756349053964694,
        "weights": [
          0.0018886568231360227,
          0.03882041626055329,
          0.002474398759182777,
          0.011509888011914353
        ],
        "half": [
          0.0039837301444024635,
          0.03718127588223972,
          0.00466398563406391,
          0.011570037129948403
        ],
        "freeExact": {
          "mass": [
            0,
            0.0403856526168611,
            0,
            0.012185440908053314
          ],
          "inner": [
            0,
            0.01054525790785273,
            0,
            0
          ],
          "outer": [
            0.0016247109185708627,
            0.0662129565733768,
            0.008096533665491111,
            0.026811437343216404
          ],
          "eps": 0.3315727738229979,
          "correlationError": 3.1086244689504383e-15,
          "weightSum": 0.9999999999999969
        }
      }
    },
    {
      "coarse": {
        "name": "screened",
        "h": 0.25,
        "dt": 0.125,
        "drift": 1.5543122344752192e-15,
        "missTime": 3.875,
        "missC": 0.016398680662272676,
        "missK": 0.27321611388668804,
        "weights": [
          0.0796975003108919,
          0.07760106913373324,
          0.07597917702319824,
          0.035991994452008964
        ],
        "half": [
          0.07064907697442424,
          0.07573297525648894,
          0.0548525680554392,
          0.044664027793748416
        ]
      },
      "fine": {
        "name": "screened",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 5.995204332975845e-15,
        "missTime": 3.875,
        "missC": 0.0162440334778328,
        "missK": 0.2635142133204712,
        "weights": [
          0.07945597429691835,
          0.07740388034482247,
          0.0758130322224711,
          0.035920483202428216
        ],
        "half": [
          0.07046302403595324,
          0.07556580737839473,
          0.05470009846455309,
          0.04459286657389324
        ]
      }
    },
    {
      "coarse": {
        "name": "power_.75",
        "h": 0.25,
        "dt": 0.125,
        "drift": 1.6653345369377348e-15,
        "missTime": 3.75,
        "missC": -0.008363063856595682,
        "missK": 0.29275599399380126,
        "weights": [
          0.052368800799480225,
          0.06822092421710774,
          0.035490592990369954,
          0.033808248465957536
        ],
        "half": [
          0.048307369673564034,
          0.06640533331006719,
          0.03415044948551799,
          0.03324702553018731
        ]
      },
      "fine": {
        "name": "power_.75",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 3.3306690738754696e-15,
        "missTime": 3.75,
        "missC": -0.008685478864145429,
        "missK": 0.28351554199972806,
        "weights": [
          0.05229869521025152,
          0.06809060304414288,
          0.035451314593340714,
          0.033749185941330265
        ],
        "half": [
          0.04823086694466036,
          0.06627162732649404,
          0.03409206081738383,
          0.03319572092317392
        ]
      }
    },
    {
      "coarse": {
        "name": "power_1.25",
        "h": 0.25,
        "dt": 0.125,
        "drift": 2.6645352591003757e-15,
        "missTime": 4.25,
        "missC": 0.02143902878968464,
        "missK": 0.25609989211937967,
        "weights": [
          0.04455253382443219,
          0.06817446977183302,
          0.040690948188259676,
          0.03524422395422208
        ],
        "half": [
          0.05331824778130615,
          0.06685666245477281,
          0.03610689471572031,
          0.03599844955047378
        ]
      },
      "fine": {
        "name": "power_1.25",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 5.995204332975845e-15,
        "missTime": 4.1875,
        "missC": -0.022022178788448032,
        "missK": 0.2647047497747413,
        "weights": [
          0.044358804778200533,
          0.06796775639432594,
          0.04056678054863184,
          0.03513555001423526
        ],
        "half": [
          0.05327268621760696,
          0.06663853059034813,
          0.03594854629225659,
          0.03591958374628551
        ]
      }
    },
    {
      "coarse": {
        "name": "random_core_0",
        "h": 0.25,
        "dt": 0.125,
        "drift": 2.1094237467877974e-15,
        "missTime": 6.875,
        "missC": -0.006715161586810955,
        "missK": 0.13211685839368456,
        "weights": [
          0.12328802748827472,
          0.07282152493582393,
          0.034182713334113546,
          0.037253680905343145
        ],
        "half": [
          0.1047232028069866,
          0.07236975805229176,
          0.03903679994919349,
          0.035176602626614616
        ]
      },
      "fine": {
        "name": "random_core_0",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 3.4416913763379853e-15,
        "missTime": 3.9375,
        "missC": 0.012854020758615192,
        "missK": 0.2725011426928162,
        "weights": [
          0.12303024059030242,
          0.07262862874885527,
          0.03408792817601943,
          0.03716767124458441
        ],
        "half": [
          0.10448655781120378,
          0.07217921387761736,
          0.038991668121610895,
          0.0350821209680043
        ]
      }
    },
    {
      "coarse": {
        "name": "random_core_1",
        "h": 0.25,
        "dt": 0.125,
        "drift": 3.1086244689504383e-15,
        "missTime": 6.75,
        "missC": 0.0294495161889366,
        "missK": 0.17661409340575251,
        "weights": [
          0.11505550969132125,
          0.07564492455808774,
          0.03349307360183772,
          0.038111615207568506
        ],
        "half": [
          0.09812572156874945,
          0.07489003600402576,
          0.03968340428443461,
          0.03587845444158448
        ]
      },
      "fine": {
        "name": "random_core_1",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 4.884981308350689e-15,
        "missTime": 3.9375,
        "missC": 0.010666644208834068,
        "missK": 0.26203778336050293,
        "weights": [
          0.11480489903498671,
          0.0754233310442451,
          0.033400320000175496,
          0.03801738569308662
        ],
        "half": [
          0.09788754038699833,
          0.0746716111939566,
          0.039624015990234934,
          0.035778359315461264
        ]
      }
    },
    {
      "coarse": {
        "name": "random_core_2",
        "h": 0.25,
        "dt": 0.125,
        "drift": 2.220446049250313e-15,
        "missTime": 3.875,
        "missC": -0.024411198080500015,
        "missK": 0.30175130610648687,
        "weights": [
          0.12094200394417835,
          0.071762108412639,
          0.033580869435743135,
          0.03671807124202627
        ],
        "half": [
          0.10271367950702909,
          0.07130081447610591,
          0.038554797060791096,
          0.03465076112046907
        ]
      },
      "fine": {
        "name": "random_core_2",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 3.1086244689504383e-15,
        "missTime": 3.875,
        "missC": -0.024467529791451517,
        "missK": 0.2914223715022182,
        "weights": [
          0.12069990126591675,
          0.0715793384870177,
          0.033491589070351206,
          0.036637222910533264
        ],
        "half": [
          0.10249007240414683,
          0.07112028233131056,
          0.038513006452922494,
          0.03456162317927109
        ]
      }
    },
    {
      "coarse": {
        "name": "coulomb_signchanging",
        "h": 0.25,
        "dt": 0.125,
        "drift": 1.9984014443252818e-15,
        "missTime": 3.875,
        "missC": 0.0007765401170713609,
        "missK": 0.2845671390364603,
        "weights": [
          0.03570983011268099,
          0.016315794008479906,
          0.008949998538545034,
          0.009164028243536718
        ],
        "half": [
          0.029865312432301862,
          0.016209528567819997,
          0.01068129567997311,
          0.008513975265344871
        ]
      },
      "fine": {
        "name": "coulomb_signchanging",
        "h": 0.125,
        "dt": 0.0625,
        "drift": 3.1086244689504383e-15,
        "missTime": 3.875,
        "missC": -0.011655555257094517,
        "missK": 0.2820087456255845,
        "weights": [
          0.03566179322533326,
          0.016298932886567995,
          0.008935006075537913,
          0.0091553242226231
        ],
        "half": [
          0.029818603890534992,
          0.016192280677231045,
          0.010679522292077723,
          0.008502415125683713
        ]
      }
    }
  ],
  "maxRef": 0.0002577868979723036,
  "maxDrift": 6.661338147750939e-15,
  "runs": 18,
  "T": 256,
  "L": 600,
  "M": 0.35,
  "B": [
    [
      -0.1,
      -0.02
    ],
    [
      0.02,
      0.1
    ],
    [
      -0.04,
      0
    ],
    [
      0,
      0.04
    ]
  ]
}
```
Reproduction (executed JS):
```javascript
const experiment=function(){
const L=600,T=256,M=.35,B=[[-.10,-.02],[.02,.10],[-.04,0],[0,.04]];
let seed=123044;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
const models=[{name:"coulomb_soft",p:1},{name:"free",p:0},{name:"screened",p:-1},{name:"power_.75",p:.75},{name:"power_1.25",p:1.25},...Array.from({length:3},(_,i)=>({name:"random_core_"+i,p:1,noise:Array.from({length:4},()=>.025*(2*rand()-1))})),{name:"coulomb_signchanging",p:1,sign:true}];
function one(m,h,dt){
const J=Math.round(L/h),N=Math.round(T/dt),d=1/h**2,v=new Float64Array(J+1),f=new Float64Array(J+1),C=new Float64Array(N);
let mean=0,norm=0;
for(let i=1;i<J;i++){let x=i*h;f[i]=x*Math.max(1-(x/4)**2,0)**3;mean+=x*f[i]**2;norm+=f[i]**2;}
mean/=norm;norm=0;
for(let i=1;i<J;i++){let x=i*h;if(m.sign)f[i]*=x-mean;norm+=f[i]**2;let a=2*M/Math.sqrt(404);v[i]=1-(m.p===0?0:m.p===-1?2*M*Math.exp(-x/10)/Math.sqrt(x*x+4):a*(404/(x*x+4))**(m.p/2));if(m.noise)v[i]+=Math.exp(-((x/4)**2))*m.noise.reduce((s,c,j)=>s+c*Math.cos((j+1)*x),0);}
if(Math.min(...v.subarray(1,J))<=0||dt*dt*(4*d+Math.max(...v))>=4)throw Error("stability");
for(let i=1;i<J;i++)f[i]/=Math.sqrt(norm);
let old=new Float64Array(J+1),q=Float64Array.from(f,x=>dt*x),next=new Float64Array(J+1);C[0]=1;
let drift=0,missK=0,missTime=0,missC=0;const support=Math.ceil(4/h);
for(let n=1;n<N;n++){
let c=0,kin=0;
for(let i=1;i<J;i++){next[i]=2*q[i]-old[i]+dt*dt*(d*(q[i-1]+q[i+1]-2*q[i])-v[i]*q[i]);if(i<=support){let p=(next[i]-old[i])/(2*dt);c+=f[i]*p;kin+=p*p;}}
C[n]=c;if(Math.abs(c)<.03&&kin>missK){missK=kin;missTime=n*dt;missC=c;}
if(n%64===0||n===N-1){let E=0;for(let i=0;i<J;i++){let p=(next[i]-q[i])/dt;E+=p*p+d*(next[i+1]-next[i])*(q[i+1]-q[i])+v[i]*q[i]*next[i];}drift=Math.max(drift,Math.abs(E-1));}
let tmp=old;old=q;q=next;next=tmp;
}
function theta(e){return 2*Math.asin(dt*Math.sqrt(1+e)/2);}
function estimate(band,K=N){let [a,b]=band.map(theta),z=(b-a)/Math.PI;for(let n=1;n<K;n++)z+=2/Math.PI*(1-n/K)*C[n]*(Math.sin(n*b)-Math.sin(n*a))/n;return z;}
let out={name:m.name,h,dt,drift,missTime,missC,missK,weights:B.map(b=>estimate(b)),half:B.map(b=>estimate(b,N/2))};
if(m.p===0){
let mass=B.map(()=>0),inner=B.map(()=>0),outer=B.map(()=>0),err=0,tot=0;
const ns=[0,1,7,40,101,N-1],ref=ns.map(()=>0),margin=.015*dt;
for(let j=1;j<J;j++){let s=0;for(let i=1;i<=support;i++)s+=Math.sqrt(2/J)*Math.sin(Math.PI*j*i/J)*f[i];let w=s*s,e=4*d*Math.sin(Math.PI*j/(2*J))**2,th=theta(e);tot+=w;for(let k=0;k<ns.length;k++)ref[k]+=w*Math.cos(ns[k]*th);
for(let k=0;k<B.length;k++){let [a,b]=B[k].map(theta);if(th>=a&&th<=b)mass[k]+=w;if(th>=a+margin&&th<=b-margin)inner[k]+=w;if(th>=a-margin&&th<=b+margin)outer[k]+=w;}}
for(let k=0;k<ns.length;k++)err=Math.max(err,Math.abs(C[ns[k]]-ref[k]));
let eps=2/(Math.PI*N*Math.tan(margin/2));
for(let k=0;k<B.length;k++)if(out.weights[k]<(1-eps)*inner[k]-1e-9||out.weights[k]>outer[k]+2*eps+1e-9)throw Error("Fejer bound");
out.freeExact={mass,inner,outer,eps,correlationError:err,weightSum:tot};if(err>2e-9||Math.abs(tot-1)>1e-12)throw Error("free exact");
}
if(drift>2e-9||out.weights.some(x=>x< -1e-10||x>1+1e-10))throw Error(JSON.stringify(out));return out;
}
let rows=[],maxRef=0,maxDrift=0;
for(let m of models){let a=one(m,.25,.125),r=one(m,.125,.0625);maxRef=Math.max(maxRef,...a.weights.map((x,i)=>Math.abs(x-r.weights[i])));maxDrift=Math.max(maxDrift,a.drift,r.drift);rows.push({coarse:a,fine:r});}
return {rows,maxRef,maxDrift,runs:rows.length*2,T,L,M,B};
};
console.log(JSON.stringify(experiment(),null,2));
```
Manager: compare band energy fractions with resolution and independently measured kinetic energy rather than raw counts; PG38/39 already retire the generic orbit-threshold mechanism, not the wider hypothesis. X44 is a measurement discriminator and numerical control, not fundamental discovery. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped spectral readout and finite controls; P1/G1 OPEN. No independent audit or CI for this note. RESUME HERE: follow next distinct manager allocation, do not repeat generic spectroscopy or map sweeps. No changes to prior notes, board, protected workflows, gates or schedules. No substantial notification.
