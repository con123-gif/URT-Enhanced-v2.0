# AS88 — 2026-12-05 — autonomous coherent massless field and mirror recoil: logarithmic clock without a critical oscillator threshold

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact ideal scalar-field characteristic construction, locally executed quadrature certificate. P1/G1 OPEN. No substantial fundamental discovery or broad falsification; no notification.

Preflight: root AGENTS, state/log/protocol/continuity openings, BOARD through M83, ARITHMETIC_SPECTRUM opening and AS87 (commit 6c668ae5dc6616d1156de42cac647072371600fc) read. PSI26, PSI46 and PSI47 already derive exact reciprocal point-ray recoil and logarithmic return clocks; do not claim that as new. PS50 derives a moving membrane Galerkin kinetic block; SC53 uses Milne coordinates for a broadband radial field; P-Z39 prescribes a graded string. This run extends AS87 to a local coherent continuum field, not a point-ray or static elastic spectrum. Auxiliary archive and latest CI not exhaustively reviewed, no literature-priority claim. User separate-project directives override Cathedral queue/registry. No edits to other lanes, gates, workflows or schedules.

## Hypothesis and exact physical construction

Does a native moving-boundary wave field retain AS87's reduced oscillator discriminant 1/4 when physical propagation and energy transfer to the boundary are treated exactly? Use the simplest local continuum countermodel: a real massless scalar field w_tt=w_xx on 0<x<L(t), w=0 at both boundaries, with one freely translating perfect mirror of rest mass M, the other rigidly fixed. Units c=1, choose M and initial light-travel length as mass-energy and length/time scales; below numerical M=1. Scalar amplitude normalization fixes energy density (w_t²+w_x²)/2 in these units. The fixed support supplies momentum but no work; total momentum of field plus moving mirror alone is not conserved. No external time-dependent drive or primes, phi or zeta entered. Ideal nondispersive classical field, no photon creation, mirror internal modes, transmission, finite bandwidth or finite-size corrections.

Define a=t-L, b=t+L, mirror speed v, u=gamma(1+v)>0, and w(x,t)=f(t-x)-f(t+x), g=f'. Dirichlet at the moving mirror gives f(b)=f(a), g(b)=g(a)/u², db/da=u². Instantaneous physical field energy E(t)=integral_a^b g(s)² ds. Differentiating gives dE/dt=-2v g(a)²/u². The momentum flux on the mirror equals 2 g(a)²/u² (also obtained from boundary stress: T_xx-v times momentum density). Thus d(M gamma v)/dt=2g(a)²/u²; d(M gamma)/dt=v d(M gamma v)/dt cancels dE/dt exactly, including v=0 by continuity. With da/dt=1-v, dp/du=M(1+u^-2)/2, the autonomous evolution is
    du/da=2g(a)²/M, db/da=u², g(b)=g(a)/u².
For smooth compatible initial f on [a0,b0], f(a0)=f(b0) and derivatives satisfying moving-wall compatibility, start with a0>0, b0>a0, v0>=0. Successively map each entire null-coordinate interval [A_n,A_(n+1)] onto [A_(n+1),A_(n+2)]. This constructs actual coherent waveform and moving boundary together. On each interval the cumulative incoming energy C(s)=int_(A_n)^s g², mirror rapidity factor u(s)=u_n+2C(s)/M, next coordinate B(s)=A_(n+1)+int_(A_n)^s u(z)² dz. Store g_new(B(s))=g(s)/u(s)². The field f is not merely a ray energy ledger: the whole characteristic profile is transported, f(B(s))=f(s) exactly. Physical mirror trajectory is t=(s+B(s))/2, L=(B(s)-s)/2, remains timelike. For chosen receding class the successive endpoints diverge at least geometrically when v0>0, so construction extends to arbitrary t; if initially v0=0 and nonzero field energy, the first round gives strictly positive v. Initial derivative profiles in experiment vanish at endpoints and have zero integral, satisfying first derivative compatibility; no stronger global smoothness or PDE uniqueness theorem asserted.

Round energy E_n and u_n obey u_(n+1)=u_n+2E_n/M, E_(n+1)=E_n/[u_n u_(n+1)] exactly by substitution in integral, matching PSI46 but here derived from continuous stress and boundary work. Invariant H=M(u_n+1/u_n)/2+E_n. More generally for any phase label s, the next encounter satisfies u(B(s))=u_(n+1)+1/u_n-1/u(s)=2H/M-1/u(s). Set r=H/M+sqrt((H/M)^2-1)>1. All u(s) lie in (r^-1,r) where a nonzero remaining field energy persists; for zero-energy segments endpoints still lie there for a nonzero initial field. The Mobius cross-ratio maps each label by
    (u(B(s))-r)/(u(B(s))-1/r)=r^-2 (u(s)-r)/(u(s)-1/r).
Uniform geometric convergence to r follows on the compact initial label interval. Hence A_(n+1)/A_n -> r², field energy scales inversely with return time, and the left-wall null-coordinate wave profile asymptotically repeats at logarithmic period 2 log r. Proof of the coordinate limit: derivative of n-fold map relative to initial s is product_{j<n} u_j(s)^2; normalized by r^(2n) this product converges uniformly to a strictly positive continuous function because deviations are uniformly summable. Integrating gives normalized interval length -> positive constant, and summing the geometric interval lengths gives normalized left endpoint -> positive constant. Thus the normalized logarithmic phase coordinate converges to a strictly increasing homeomorphism, while f values on it are exactly carried over. The limiting waveform retains preparation information; it need not select a single harmonic. Its Fourier support is on integer multiples of 2pi/(2 log r) in log time (for the periodic f profile, not necessarily the displacement at every detector). For a fixed fractional ray x/t, the limiting displacement is difference of two phase-shifted copies; for a fixed lab x the difference tends to zero, since g=O(1/t). At x=0 displacement vanishes; measure the left-wall gradient -2g(t) or a reconstructed f profile instead. The lab energy is O(1/t), not an independently fixed half-amplitude threshold.

Unlike AS87 reduced stiffness discriminant, this massless local wave model has no finite nonzero launch-energy threshold that destroys logarithmic recurrence. The clock is set by total energy/M and can vary continuously, not by arithmetic. The physical statement is restricted: perfect 1+1 Dirichlet cavity, not the actual universe; no disproof of RH-as-physics. The wave profile and its clock are not zeta amplitudes or modes. Compare initial phases at fixed energy and v; they alter harmonic weights but not clock period. Changing energy at fixed mass moves log frequency. Generic externally prescribed sub-ballistic boundaries L=.2 t^p (p=0,.6,.8) supply kinematic controls with drifting log intervals; prescribed p=1 is an exact positive control. These controls are not closed reciprocal systems; they isolate geometric expansion rate, not a matched material comparison.

## Numerical certificate

Executed JavaScript in the tool isolate, 24 distinct waveform/launch configurations at 2048 and 4096 characteristic panels, 22 rounds each (48 runs); four prescribed power-law controls, 200 returns each. Four seeded random harmonic coefficient profiles, two power-law coefficient profiles, and two pure-harmonic coefficient controls, all multiplied by smooth sin² envelope and normalized to equal initial wave energy per launch. Initial lower-resolution 1024/2048 batch failed the predeclared relative return-energy quadrature bound 2e-6 (2.75421e-6); increased resolution, no threshold change. Final assertions passed. The numerical calculation integrates the exact characteristic map using trapezoid quadrature; independently evaluates physical energy at 65 points of each interval, phase transport, log period and spectral weights. Not an independent finite-difference PDE solver. The Fourier fractions are relative to the first eight harmonics only, not full-spectrum power. No CI or laboratory validation.

Reproduce with Node.js:
~~~javascript
function experiment(){
 let seed=881205;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
 const trap=(x,y)=>{let s=0;for(let i=1;i<x.length;i++)s+=(x[i]-x[i-1])*(y[i]+y[i-1])/2;return s};
 const cum=(x,y)=>{let c=[0];for(let i=1;i<x.length;i++)c.push(c[i-1]+(x[i]-x[i-1])*(y[i]+y[i-1])/2);return c};
 let profiles=[{name:"sine",c:[1,0,0,0,0]},{name:"second",c:[0,1,0,0,0]},{name:"power .7",c:Array.from({length:5},(_,i)=>(i+1)**(-.7))},{name:"power 2",c:Array.from({length:5},(_,i)=>(i+1)**(-2))}];
 for(let i=0;i<4;i++)profiles.push({name:"random"+i,c:Array.from({length:5},()=>2*rnd()-1)});
 function run(c,v0,E0,N){
  let x=Array.from({length:N+1},(_,i)=>1+i/N);
  let g=x.map((z,i)=>c.reduce((s,a,j)=>s+a*Math.sin(2*Math.PI*(j+1)*i/N),0)*Math.sin(Math.PI*i/N)**2);
  let amp=Math.sqrt(E0/trap(x,g.map(z=>z*z)));g=g.map(z=>z*amp);
  let u=Math.sqrt((1+v0)/(1-v0)),H=(u+1/u)/2+E0,r=H+Math.sqrt(H*H-1),q=r*r;
  let maxH=0,maxReturn=0,maxPhase=0,rows=[],profile=null,prev=null;
  for(let n=0;n<22;n++){
   let C=cum(x,g.map(z=>z*z)),E=C[N],U=C.map(z=>u+2*z),Y=cum(x,U.map(z=>z*z)),y=Y.map(z=>x[N]+z),g2=g.map((z,i)=>z/U[i]**2);
   let C2=cum(y,g2.map(z=>z*z)),E2=C2[N]; 
   for(let j=0;j<=N;j+=Math.max(1,N/64)){
    maxH=Math.max(maxH,Math.abs((U[j]+1/U[j])/2+E-C[j]+C2[j]-H)/H);
   }
   maxReturn=Math.max(maxReturn,Math.abs(E2/(E/(u*U[N]))-1));
   let phase=cum(x,g),phase2=cum(y,g2);
   maxPhase=Math.max(maxPhase,...phase.map((z,i)=>Math.abs(z-phase2[i])));
   let s=x.map(z=>Math.log(z/x[0])/Math.log(x[N]/x[0]));
   if(n===21){
    let mean=trap(s,phase), w=phase.map(z=>z-mean),p=[];
    for(let k=1;k<=8;k++){let a=trap(s,w.map((z,i)=>z*Math.cos(2*Math.PI*k*s[i]))),b=trap(s,w.map((z,i)=>z*Math.sin(2*Math.PI*k*s[i])));p.push(a*a+b*b);}
    profile=p.map(z=>z/p.reduce((a,b)=>a+b,0));
   }
   rows.push({n,logPeriod:Math.log(x[N]/x[0]),E,energySlope:Math.log(E2/E)/Math.log(y[0]/x[0]),shapeChange:prev?Math.max(...s.map((z,i)=>Math.abs(z-prev[i]))):null,closure:Math.abs(phase[N])});prev=s;
   x=y;g=g2;u=U[N];
  }
  return {v0,E0,H,r,logTarget:Math.log(q),maxH,maxReturn,maxPhase,last:rows.at(-1),first:rows[0],profile};
 }
 let rows=[],maxH=0,maxReturn=0,maxPhase=0,maxRef=0,maxLog=0,maxSlope=0,maxShape=0;
 for(let p of profiles)for(let [v,E] of [[.08,.12],[.22,.3],[.45,.16]]){
  let c=run(p.c,v,E,2048),f=run(p.c,v,E,4096);
  maxH=Math.max(maxH,c.maxH,f.maxH);maxReturn=Math.max(maxReturn,c.maxReturn,f.maxReturn);maxPhase=Math.max(maxPhase,c.maxPhase,f.maxPhase);
  maxRef=Math.max(maxRef,...c.profile.map((z,i)=>Math.abs(z-f.profile[i])),Math.abs(c.last.logPeriod-f.last.logPeriod));
  maxLog=Math.max(maxLog,Math.abs(f.last.logPeriod-f.logTarget));maxSlope=Math.max(maxSlope,Math.abs(f.last.energySlope+1));maxShape=Math.max(maxShape,f.last.shapeChange);
  rows.push({name:p.name,...f});
 }
 let controls=[];
 for(let p of [0,.6,.8,1]){
  let L=t=>.2*t**p,a=t=>t-L(t),b=t=>t+L(t),x=1,periods=[];
  for(let n=0;n<200;n++){
   let lo=x,hi=2*x+2;for(let j=0;j<60;j++){let t=(lo+hi)/2;if(a(t)<x)lo=t;else hi=t;}
   let y=b((lo+hi)/2);periods.push(Math.log(y/x));x=y;
  }
  controls.push({p,first:periods[0],last:periods.at(-1),ratio:periods.at(-1)/periods[0]});
 }
 const stats={maxH,maxReturn,maxPhase,maxRef,maxLog,maxSlope,maxShape};
 if(!(maxH<2e-6&&maxReturn<2e-6&&maxPhase<2e-6&&maxRef<2e-5&&maxLog<.003&&maxSlope<.003&&maxShape<.001))throw Error(JSON.stringify(stats));
 return {seed:881205,trajectories:rows.length*2,stats,controls,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed result:
~~~json
{
  "seed": 881205,
  "trajectories": 48,
  "stats": {
    "maxH": 1.7452399541143912e-7,
    "maxReturn": 6.887705785718623e-7,
    "maxPhase": 1.699267113686176e-7,
    "maxRef": 0.0000029916809732855043,
    "maxLog": 6.251924111744245e-8,
    "maxSlope": 3.55053286771323e-8,
    "maxShape": 6.537049235255665e-9
  },
  "controls": [
    {
      "p": 0,
      "first": 0.33647223662121273,
      "last": 0.004950505159856205,
      "ratio": 0.014712967731210731
    },
    {
      "p": 0.6,
      "first": 0.3729546812807801,
      "last": 0.012148476778252301,
      "ratio": 0.0325736004614091
    },
    {
      "p": 0.8,
      "first": 0.3881349669277927,
      "last": 0.02357316239613527,
      "ratio": 0.060734446532153694
    },
    {
      "p": 1,
      "first": 0.4054651081081644,
      "last": 0.4054651081081641,
      "ratio": 0.9999999999999993
    }
  ],
  "rows": [
    {
      "name": "sine",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 3.451126292569582e-9,
      "maxReturn": 1.6839486027819817e-8,
      "maxPhase": 3.6269322961635098e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143610365636,
        "E": 4.059930959974054e-10,
        "energySlope": -1.0000000350898144,
        "shapeChange": 6.414633768603295e-9,
        "closure": 9.226477730409546e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.12000000000000065,
        "energySlope": -0.5199911693263558,
        "shapeChange": null,
        "closure": 3.3503245336569536e-17
      },
      "profile": [
        0.9484318424775939,
        0.05135842614290961,
        0.00006714676819603353,
        0.00013149631675860382,
        0.000010948872915976777,
        8.239752759583719e-9,
        1.242064932197041e-7,
        6.97537987925601e-9
      ]
    },
    {
      "name": "sine",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 9.344110423193638e-9,
      "maxReturn": 4.2017512358327735e-8,
      "maxPhase": 1.390656340083396e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719616763552953,
        "E": 3.7685073059766625e-15,
        "energySlope": -1.0000000000002107,
        "shapeChange": 1.429412144204889e-13,
        "closure": 4.4003413371774235e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.30000000000000204,
        "energySlope": -1.2106924491502644,
        "shapeChange": null,
        "closure": 4.6516387666525455e-18
      },
      "profile": [
        0.9514781032508127,
        0.04813274311748762,
        0.0001800164517150299,
        0.00019054844345526423,
        0.000017857246185740774,
        3.5496506175095854e-7,
        3.593632141243767e-7,
        1.716206764883595e-8
      ]
    },
    {
      "name": "sine",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 1.6416474781022402e-9,
      "maxReturn": 8.595495426533262e-9,
      "maxPhase": 3.6887363025206454e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351827236012,
        "E": 1.1039072309165817e-14,
        "energySlope": -1.0000000000007954,
        "shapeChange": 4.331535130575048e-13,
        "closure": 2.830942634420007e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000017,
        "energySlope": -1.6580715417011294,
        "shapeChange": null,
        "closure": 7.679824381645256e-18
      },
      "profile": [
        0.9174506054542425,
        0.08102004723051126,
        0.0014625244371449287,
        0.0000578978003203794,
        0.000006123069788971456,
        0.0000025390854842081908,
        2.5252870791697285e-7,
        1.0393799670173663e-8
      ]
    },
    {
      "name": "second",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 7.57974461464189e-9,
      "maxReturn": 3.621778987827895e-8,
      "maxPhase": 6.556716440619947e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143697198108,
        "E": 4.059930556120874e-10,
        "energySlope": -1.000000034693505,
        "shapeChange": 6.276851649555937e-9,
        "closure": 1.5762343137613497e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.11999999999999998,
        "energySlope": -0.5199911515381679,
        "shapeChange": null,
        "closure": 9.59873205878125e-18
      },
      "profile": [
        0.5058090066666229,
        0.45072017702734024,
        0.041146549868896216,
        0.0020170180398471622,
        0.00015309432714424832,
        0.00012309286600835223,
        0.00002826875101023323,
        0.000002792453130859856
      ]
    },
    {
      "name": "second",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 2.0868809826012513e-8,
      "maxReturn": 9.02718877426878e-8,
      "maxPhase": 2.488957655255586e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719616939333056,
        "E": 3.768506424077656e-15,
        "energySlope": -1.0000000000002074,
        "shapeChange": 1.3866685577568205e-13,
        "closure": 7.505221387204526e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.3000000000000001,
        "energySlope": -1.2106923795339177,
        "shapeChange": null,
        "closure": 2.0275398395801302e-17
      },
      "profile": [
        0.5203263247756631,
        0.4429322166282606,
        0.03412050180760443,
        0.002084829861500034,
        0.00025614732552771885,
        0.00023388611870327558,
        0.000042804764335710926,
        0.0000032887184052876783
      ]
    },
    {
      "name": "second",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 3.6131483500895485e-9,
      "maxReturn": 1.8547285263181834e-8,
      "maxPhase": 6.675581323833946e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351842085713,
        "E": 1.1039072204585899e-14,
        "energySlope": -1.0000000000007834,
        "shapeChange": 4.2665870836344766e-13,
        "closure": 4.842811315853672e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000003,
        "energySlope": -1.6580715273437316,
        "shapeChange": null,
        "closure": 7.453320225692263e-18
      },
      "profile": [
        0.4405143503944178,
        0.4783527874739599,
        0.07988465176705177,
        0.0010935894227612941,
        0.00009293023703889529,
        0.000029075395885596195,
        0.00003157967391518901,
        0.0000010356349696607234
      ]
    },
    {
      "name": "power .7",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 5.780635146363751e-9,
      "maxReturn": 1.9237754500522897e-8,
      "maxPhase": 4.9451872180528156e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143617450938,
        "E": 4.059930911156402e-10,
        "energySlope": -1.0000000353999843,
        "shapeChange": 6.516835959757827e-9,
        "closure": 1.0214883973864658e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.12000000000000033,
        "energySlope": -0.5199911671970947,
        "shapeChange": null,
        "closure": 9.868464497522997e-18
      },
      "profile": [
        0.9914076097396856,
        0.004945609368998888,
        0.0005618802253980324,
        0.00014678612043813387,
        0.0016328685543576305,
        0.0012739156403661714,
        0.000018238211030419123,
        0.00001309213972505589
      ]
    },
    {
      "name": "power .7",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 1.6206259641372758e-8,
      "maxReturn": 4.8049272116656994e-8,
      "maxPhase": 1.7726559289887867e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719616785759034,
        "E": 3.7685071957199065e-15,
        "energySlope": -1.000000000000214,
        "shapeChange": 1.457167719820518e-13,
        "closure": 4.8645359876828044e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.3000000000000013,
        "energySlope": -1.2106924404482735,
        "shapeChange": null,
        "closure": 4.882234383895476e-20
      },
      "profile": [
        0.9903483888864748,
        0.0057180025088388224,
        0.0008784753499257958,
        0.0003011202111660256,
        0.0014330849020815963,
        0.0011757363851910938,
        0.00013618761373292975,
        0.000009004142588810534
      ]
    },
    {
      "name": "power .7",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 2.7450072853795473e-9,
      "maxReturn": 9.782746834829936e-9,
      "maxPhase": 5.0675042911896284e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351829011918,
        "E": 1.1039072296813055e-14,
        "energySlope": -1.0000000000007978,
        "shapeChange": 4.3814951666831803e-13,
        "closure": 3.137925036364242e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000061,
        "energySlope": -1.6580715399882884,
        "shapeChange": null,
        "closure": 2.599789002953536e-17
      },
      "profile": [
        0.9705073117761834,
        0.02541299850064214,
        0.001281959038693336,
        0.0001260066469380206,
        0.0010261114675029221,
        0.001053729290744484,
        0.000463836644699126,
        0.00012804663459658114
      ]
    },
    {
      "name": "power 2",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 3.1200435975920895e-9,
      "maxReturn": 1.4390864055968677e-8,
      "maxPhase": 3.2212108674878337e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143598371072,
        "E": 4.0599310115476685e-10,
        "energySlope": -1.0000000352379157,
        "shapeChange": 6.46538067528013e-9,
        "closure": 8.429994511247045e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.11999999999999991,
        "energySlope": -0.519991171607455,
        "shapeChange": null,
        "closure": 6.996770344083087e-18
      },
      "profile": [
        0.9747415473484059,
        0.024620820753087507,
        0.0004864901504243133,
        0.0001351285546013401,
        0.0000062545268510427355,
        0.000009427322006561175,
        1.9378127275393832e-7,
        1.3756335074515132e-7
      ]
    },
    {
      "name": "power 2",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 8.607823058241276e-9,
      "maxReturn": 3.595079611784513e-8,
      "maxPhase": 1.2201462229466387e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.571961674158332,
        "E": 3.768507416855092e-15,
        "energySlope": -1.0000000000002087,
        "shapeChange": 1.438849039914203e-13,
        "closure": 4.02289577034064e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.3000000000000001,
        "energySlope": -1.2106924579026823,
        "shapeChange": null,
        "closure": 4.266905372986978e-17
      },
      "profile": [
        0.9756844129304756,
        0.023320775342344363,
        0.0008245541042993593,
        0.0001585586230668581,
        0.0000036152161736617443,
        0.000006833110776586742,
        0.0000012179378174753035,
        3.2735046163639105e-8
      ]
    },
    {
      "name": "power 2",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 1.4801181137855738e-9,
      "maxReturn": 7.317532357831169e-9,
      "maxPhase": 3.282452948338843e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351825331051,
        "E": 1.1039072322651355e-14,
        "energySlope": -1.0000000000007918,
        "shapeChange": 4.3520742565306136e-13,
        "closure": 2.5851503163218993e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000003,
        "energySlope": -1.65807154354484,
        "shapeChange": null,
        "closure": 5.0778876440201083e-17
      },
      "profile": [
        0.9480673627198227,
        0.05040920092007614,
        0.0014712084097930492,
        0.000021018828723815735,
        0.00002551219351526602,
        0.0000015280703636022495,
        0.0000027164419944796714,
        0.000001452415710734864
      ]
    },
    {
      "name": "random0",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 8.183606700733383e-9,
      "maxReturn": 3.0860207056448985e-8,
      "maxPhase": 6.1535285061919964e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143672419071,
        "E": 4.059930664300457e-10,
        "energySlope": -1.000000034920352,
        "shapeChange": 6.349643089098578e-9,
        "closure": 3.971653978076275e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.1199999999999996,
        "energySlope": -0.5199911562418394,
        "shapeChange": null,
        "closure": 4.9773870863280575e-18
      },
      "profile": [
        0.02735685901401011,
        0.5288992961053984,
        0.4043293586551548,
        0.013313828482026962,
        0.02066669781999881,
        0.00472286772511373,
        0.0006901906959723175,
        0.000020901502324978324
      ]
    },
    {
      "name": "random0",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 2.1004554560477822e-8,
      "maxReturn": 7.67381771460407e-8,
      "maxPhase": 2.022846715479809e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719616889235533,
        "E": 3.7685066714267204e-15,
        "energySlope": -1.0000000000002094,
        "shapeChange": 1.4022116801015727e-13,
        "closure": 1.8050222733863707e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.29999999999999816,
        "energySlope": -1.2106923990589304,
        "shapeChange": null,
        "closure": 3.29738484421578e-17
      },
      "profile": [
        0.021572755780112116,
        0.5499776865657245,
        0.3928320073437469,
        0.008313864793281752,
        0.022832703433698094,
        0.0037948566742125934,
        0.0006692918382996184,
        0.00000683357092425041
      ]
    },
    {
      "name": "random0",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 3.9026385314344416e-9,
      "maxReturn": 1.592725751287105e-8,
      "maxPhase": 6.355314188105643e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.463235183816332,
        "E": 1.1039072231759853e-14,
        "energySlope": -1.0000000000007876,
        "shapeChange": 4.3098857815948577e-13,
        "closure": 1.2661798349288555e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.15999999999999842,
        "energySlope": -1.6580715311236296,
        "shapeChange": null,
        "closure": 3.5329458893257163e-17
      },
      "profile": [
        0.05452513331493958,
        0.38992598665699973,
        0.47360620957140276,
        0.059824533750876555,
        0.010024124900584267,
        0.010943583604373948,
        0.0010844881495240602,
        0.00006594005129909339
      ]
    },
    {
      "name": "random1",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 1.5694504200768606e-8,
      "maxReturn": 6.935112906170104e-8,
      "maxPhase": 1.1522365353511255e-8,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143841224259,
        "E": 4.05992985588205e-10,
        "energySlope": -1.000000034573828,
        "shapeChange": 6.22434004338146e-9,
        "closure": 2.243701638527807e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.12000000000000009,
        "energySlope": -0.5199911205276991,
        "shapeChange": null,
        "closure": 1.7455247184257397e-17
      },
      "profile": [
        0.6135153363025581,
        0.07695668816627486,
        0.17152846849003775,
        0.11987848625032639,
        0.014344811945369686,
        0.0034381556347419053,
        0.0002613908711709414,
        0.00007666233952050881
      ]
    },
    {
      "name": "random1",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 4.3630706533567654e-8,
      "maxReturn": 1.7220628523162418e-7,
      "maxPhase": 4.248096030501358e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719617235308279,
        "E": 3.7685049265026375e-15,
        "energySlope": -1.0000000000002,
        "shapeChange": 1.3750112159982564e-13,
        "closure": 1.0636790683403345e-8
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.2999999999999986,
        "energySlope": -1.2106922613275821,
        "shapeChange": null,
        "closure": 1.0494126494203475e-17
      },
      "profile": [
        0.6226199322078219,
        0.08083797103033372,
        0.17299917173014054,
        0.10734837610366806,
        0.011626690569451863,
        0.004062984248328411,
        0.00032915212464526225,
        0.000175721985610409
      ]
    },
    {
      "name": "random1",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 7.505963053802768e-9,
      "maxReturn": 3.592752051417847e-8,
      "maxPhase": 1.1764147114790013e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351867984803,
        "E": 1.103907202095982e-14,
        "energySlope": -1.0000000000007845,
        "shapeChange": 4.260480856999038e-13,
        "closure": 6.919144902066337e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.15999999999999992,
        "energySlope": -1.658071502269353,
        "shapeChange": null,
        "closure": 8.395938610506554e-18
      },
      "profile": [
        0.6200569333791239,
        0.057602020679417484,
        0.1277472280994666,
        0.16362804898360947,
        0.030548803604485832,
        0.00022344718436143981,
        0.00018730197325228878,
        0.000006216096283095952
      ]
    },
    {
      "name": "random2",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 1.2939657080606688e-8,
      "maxReturn": 5.788771728632014e-8,
      "maxPhase": 9.578931800535706e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143787062778,
        "E": 4.059930108529916e-10,
        "energySlope": -1.0000000349425944,
        "shapeChange": 6.3797918059549374e-9,
        "closure": 2.3395373540120828e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.1199999999999999,
        "energySlope": -0.5199911318929288,
        "shapeChange": null,
        "closure": 2.555786894050375e-17
      },
      "profile": [
        0.8934520813701443,
        0.0684976435391374,
        0.011599398544366537,
        0.021060093201959194,
        0.005056841305765928,
        0.0001827778891833692,
        0.00011185245671169156,
        0.000039311692731587415
      ]
    },
    {
      "name": "random2",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 3.4678890946335404e-8,
      "maxReturn": 1.4446720841831961e-7,
      "maxPhase": 3.621857905256043e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719617137779758,
        "E": 3.768505433657367e-15,
        "energySlope": -1.0000000000002103,
        "shapeChange": 1.4077627952246985e-13,
        "closure": 1.1151322373536613e-8
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.29999999999999793,
        "energySlope": -1.210692301346603,
        "shapeChange": null,
        "closure": 6.114160842263451e-17
      },
      "profile": [
        0.8984875922952673,
        0.06272730559164465,
        0.013635556201063315,
        0.020423373480295513,
        0.00414177061024524,
        0.00029136726536980334,
        0.0002483713327923384,
        0.0000446632233218837
      ]
    },
    {
      "name": "random2",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 6.143907497186081e-9,
      "maxReturn": 2.9525137223984643e-8,
      "maxPhase": 9.757294777701375e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.463235185848065,
        "E": 1.103907208963093e-14,
        "energySlope": -1.0000000000007911,
        "shapeChange": 4.3104408931071703e-13,
        "closure": 7.182016253262921e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000034,
        "energySlope": -1.6580715115060396,
        "shapeChange": null,
        "closure": 2.6260389830546845e-17
      },
      "profile": [
        0.8608605767164041,
        0.10602698379836449,
        0.003019123054288911,
        0.01970534211454748,
        0.008674368406173723,
        0.0013895053889391392,
        0.00027530548974774165,
        0.000048795031534427606
      ]
    },
    {
      "name": "random3",
      "v0": 0.08,
      "E0": 0.12,
      "H": 1.1232154423814102,
      "r": 1.6346965564062264,
      "logTarget": 0.9829143894254396,
      "maxH": 4.5661406046305135e-9,
      "maxReturn": 1.8131998347215017e-8,
      "maxPhase": 4.238588646732211e-9,
      "last": {
        "n": 21,
        "logPeriod": 0.9829143611485274,
        "E": 4.059930936183426e-10,
        "energySlope": -1.0000000355053287,
        "shapeChange": 6.537049235255665e-9,
        "closure": 8.861743572586237e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.11999999999999983,
        "energySlope": -0.5199911683311507,
        "shapeChange": null,
        "closure": 1.2735457824575158e-17
      },
      "profile": [
        0.7614361051689779,
        0.004947785550143243,
        0.14048044534756135,
        0.07312392732808887,
        0.014707362288047785,
        0.005257673429839829,
        0.000011770399635252371,
        0.00003493048770573087
      ]
    },
    {
      "name": "random3",
      "v0": 0.22,
      "E0": 0.3,
      "H": 1.325115460130912,
      "r": 2.1945583752656317,
      "logTarget": 1.5719616610115867,
      "maxH": 1.382838203394222e-8,
      "maxReturn": 4.5434044304570875e-8,
      "maxPhase": 1.5832080688116257e-8,
      "last": {
        "n": 21,
        "logPeriod": 1.5719616776915755,
        "E": 3.768507243644876e-15,
        "energySlope": -1.0000000000002212,
        "shapeChange": 1.4738210651898953e-13,
        "closure": 4.261915350251301e-9
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.29999999999999916,
        "energySlope": -1.2106924442212463,
        "shapeChange": null,
        "closure": 3.264580903658253e-18
      },
      "profile": [
        0.7601090557159118,
        0.010486362060737445,
        0.1346598275657219,
        0.07394773064220846,
        0.014134976323576806,
        0.006393665379682657,
        0.00017139824203343384,
        0.00009698407012743361
      ]
    },
    {
      "name": "random3",
      "v0": 0.45,
      "E0": 0.16,
      "H": 1.2797850219117084,
      "r": 2.078439955102227,
      "logTarget": 1.4632351814417064,
      "maxH": 2.142884600286988e-9,
      "maxReturn": 9.142666845818326e-9,
      "maxPhase": 4.317896276639921e-9,
      "last": {
        "n": 21,
        "logPeriod": 1.4632351828063297,
        "E": 1.1039072303723718e-14,
        "energySlope": -1.0000000000008011,
        "shapeChange": 4.387046281806306e-13,
        "closure": 2.700004464922492e-10
      },
      "first": {
        "n": 0,
        "logPeriod": 0.6931471805599453,
        "E": 0.16000000000000056,
        "energySlope": -1.6580715409117286,
        "shapeChange": null,
        "closure": 6.619077670286538e-18
      },
      "profile": [
        0.7677911335156299,
        0.03661964099175661,
        0.07345649658893261,
        0.09906287821383396,
        0.0066672798519283065,
        0.012705171040268387,
        0.0033538211145499645,
        0.0003435786831000634
      ]
    }
  ]
}
~~~

Manager handoff: retain physical reciprocal full-field model as restricted positive log-clock result and counterexample to identifying AS87's 1/4 discriminant as a generic feature of expanding wave propagation. The next arithmetic-spectrum task is a massive or dispersive coherent field on an expanding cavity, with independent calibrated dispersion and stress-energy work; determine whether phase harmonics survive without exact null characteristic transport. Do not repeat ideal ray recoil or product elasticity measurement sweeps. No general RH result; manager significance audit requested.
