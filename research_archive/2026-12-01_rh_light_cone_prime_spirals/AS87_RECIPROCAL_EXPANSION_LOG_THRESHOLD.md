# AS87 — reciprocal inertial expansion and the logarithmic spectral threshold (2026-12-05)

Manager handoff, separate physics-first RH lane. Prior work: AS86 at 14de4b927eb9ae9cec564ccedfbcff099e4b8cef excludes measurement averaging as arithmetic protection; AS80 product elasticity, AS81 symmetry perturbation, AS69 equilibrium strain, PSI19 ballistic spatial-scale transport, PCE50 fixed-length nonlinear string. Read root AGENTS, state/log/protocol/continuity openings, BOARD through M82, AS main headings and keyword excerpts. No full auxiliary archive or CI review. M82 assigns microscopic transition strengths beyond integer inventory. This is a different reciprocal scale model, not a claim of literature priority or a derivation of the Cathedral. No protected file or schedule changes.

Physical hypothesis: a conservative expanding mechanical geometry and internal oscillators may generate logarithmic phase and a critical threshold autonomously; test whether they also select an arithmetic spectrum. Use dimensionless scale R=L/L0 and time t=t_phys/t0. Model H=M Rdot²/2 + sum_i (qdot_i²+a_i q_i²/R^(2p))/2 with positive M,a_i,p, mass-normalized internal coordinates. In physical variables kinetic masses and stiffnesses are calibrated independently (a_i is squared frequency in t0 units; R dimensionless). It is a reduced elastic resonator model, not an exact moving-boundary field equation: no mode mixing from changing shape basis, no material mechanism selecting p or a_i. No primes, zeta or phi entered dynamics. A tension-dominated membrane frequency proportional to 1/L motivates p=1, but actual moving supports may introduce additional kinetic terms; p=.8,1.2 controls and random independently chosen stiffnesses test sensitivity.

Hamilton equations qddot_i=-a_i q_i/R^(2p), M Rddot=p sum_i a_i q_i²/R^(2p+1). Energy conserved, reciprocal work from internal modes to the scale. Start R=1, Rdot>0. Then Rdot nondecreasing and bounded above by V=sqrt(2H/M); R grows without bound. At p=1 let x_i=q_i/R, z_i=qdot_i, v=Rdot and use d tau=dt/R. Exact autonomous system x_i'=z_i-v x_i, z_i'=-a_i x_i, v'=sum a_i x_i²/M. H=(M v²+sum(z_i²+a_i x_i²))/2. Compact forward trajectory in (x,z,v), internal energy derivative -v sum a_i x_i². LaSalle invariance (v bounded below by initial positive velocity) implies x=z=0 asymptotically: if x=0 remains invariant then z=0, and v must equal V. Thus all finite internal energy asymptotically transfers to the expanding scale; R/t -> V and tau/log(t/t_ref)->1/V. This is not imposed ballistic motion. Fixed total energy and independently measured a_i determine asymptotic eigenvalues for each internal pair in tau: -V/2 ± sqrt(V²/4-a_i). In s=log R the limiting eigenvalues are -1/2 ± sqrt(1/4-a_i/V²). A log-phase oscillator exists on the underdamped side a_i>V²/4; its rate in log laboratory time is kappa_i=sqrt(a_i/V²-1/4). More precisely the p=1 two-component mode equations in s approach constant coefficient and are uniformly stable in a neighborhood of the limiting state; exponential decay follows from a positive Lyapunov matrix for the stable limiting linear system, with v-V=O(sum x²+z²) by energy. Hence coefficient perturbations are integrable, and in the complex-eigenvalue case the phase after factoring out exp(-s/2) has derivative approaching kappa_i, for any nonzero mode. Directly, phase derivative of atan2((z/V-x/2)/kappa_i,x) is -kappa_i+O(|v-V|), since the quadratic form denominator is positive on the nonzero mode. Log t and s differ by a constant plus o(1); use a reference time so logs dimensionless. At equality linearization has a repeated real eigenvalue, not a nonzero log oscillation. On the real side the slow root is generic, but special fast-root preparations are possible; no universal asymptotic amplitude theorem asserted.

Independent physical threshold: H_c,i=2 M a_i in normalized units. Changing total launch energy at fixed calibrated stiffness changes which modes have logarithmic phase; changing stiffness at fixed energy changes the threshold. The 1/4 is the discriminant of the expanding geometry, not a Riemann critical-line theorem or a universal energy. Ratios of kappa_i vary continuously with material and energy, no prime log or zeta sequence selected. For general p the exact equations in s=log R are dx_i/ds=exp((1-p)s) z_i/v-p x_i, dz_i/ds=-a_i exp((1-p)s)x_i/v, dv/ds=p sum a_i x_i²/(M v), x_i=q_i/R^p. Only p=1 removes the explicit exponential from this coordinate system. Control phase rates measured with atan2(z/sqrt(a),x) and need not be uniform over short windows; no general asymptotic theorem for p≠1 asserted. Time recovered independently by dt/ds=R/v; numerical integration uses exact coordinate change, not a second physical time-domain solver.

Executed 54 RK4 trajectories across 27 distinct settings (three stiffness sets, three energies, three power laws), steps .01/.005, maximum s=40 for p=1 and 12 for controls. Three stiffness sets include two seeded random sets, phases seeded, initial mode energy small and fixed; total energy controlled by scale velocity. Not a random ensemble significance analysis. No prime values or zeta amplitudes encoded or tested as a fitted target. Numerical assertions cover energy, refinement, complex phase rates and generic real-mode slopes; equality cases included but no equality slope assertion. No laboratory, independent CI or continuum verification. No substantial fundamental discovery or decisive broad falsification: ordinary Euler-type expanding oscillator mechanism supplies a tunable physical threshold and logarithmic rates, not universal arithmetic. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for restricted p=1 model. P1/G1 OPEN.

Independent observable: calibrate stationary-mode frequency at R=1, measure expansion velocity and total energy, track internal oscillation phase against logarithm of physical time while comparing independently measured transfer of internal energy to radial kinetic energy. Test whether changing launch speed moves the cessation-of-oscillation threshold as predicted. A genuine arithmetic law must also predict stiffness ratios or an independent mode-selection mechanism without setting them by hand. Next investigate whether native local moving-boundary field dynamics yields this reduced clock law after including kinetic mode mixing; do not repeat reduced oscillator scans.

Reproduce with Node.js:
~~~javascript
function experiment(){
 const seed0=871205;let seed=seed0;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
 const add=(x,y,h)=>x.map((v,i)=>v+h*y[i]);const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 function run(a,p,V,phase,h,S){
  const n=a.length,M=1.3;let x=a.map((A,i)=>.11*Math.cos(phase[i])/Math.sqrt(A)),z=a.map((A,i)=>.11*Math.sin(phase[i]));
  const v0=Math.sqrt(V*V-(dot(x.map((v,i)=>v*a[i]),x)+dot(z,z))/M);
  let Y=[v0,0,...x,...z],E=M*V*V/2,maxE=0,steps=Math.round(S/h),windows=[],old=null,un=Array(n).fill(0),rawun=un.slice(),start={};
  function rhs(s,Y){let v=Y[0],x=Y.slice(2,2+n),z=Y.slice(2+n),b=Math.exp((1-p)*s);return [p*dot(x.map((u,i)=>u*a[i]),x)/(M*v),Math.exp(s)/v,...x.map((u,i)=>b*z[i]/v-p*u),...z.map((u,i)=>-b*a[i]*x[i]/v)]}
  function sample(s,Y){
   let v=Y[0],x=Y.slice(2,2+n),z=Y.slice(2+n);
   maxE=Math.max(maxE,Math.abs((M*v*v+dot(x.map((u,i)=>u*a[i]),x)+dot(z,z))/(2*E)-1));
   let angles=x.map((u,i)=>{let k2=a[i]/V**2-.25;return p===1&&k2>1e-8?Math.atan2((z[i]/V-u/2)/Math.sqrt(k2),u):Math.atan2(z[i]/Math.sqrt(a[i]),u)});
   let raw=x.map((u,i)=>Math.atan2(z[i]/Math.sqrt(a[i]),u));
   const diff=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));
   if(old){angles.forEach((v,i)=>un[i]+=diff(v,old[0][i]));raw.forEach((v,i)=>rawun[i]+=diff(v,old[1][i]));}old=[angles,raw];
   return {s,v,t:Y[1],un:un.slice(),raw:rawun.slice(),amp:x.map((u,i)=>Math.hypot(u,z[i]/Math.sqrt(a[i]))),x,z};
  }
  for(let j=0;j<=steps;j++){
   let s=j*h,b=sample(s,Y);for(let t of [4,6,10,12,20,30,40])if(Math.abs(s-t)<h/4)start[t]=b;
   if(j===steps)break;
   let k1=rhs(s,Y),k2=rhs(s+h/2,add(Y,k1,h/2)),k3=rhs(s+h/2,add(Y,k2,h/2)),k4=rhs(s+h,add(Y,k3,h));Y=Y.map((v,i)=>v+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
  }
  let end=start[S],lo=start[S===40?30:10],early=start[4],mid=start[6];let rate=end.un.map((u,i)=>-(u-lo.un[i])/(end.s-lo.s));let rawLate=end.raw.map((u,i)=>-(u-lo.raw[i])/(end.s-lo.s));let rawEarly=mid.raw.map((u,i)=>-(u-early.raw[i])/2);
  let ampSlope=end.amp.map((u,i)=>Math.log(u/lo.amp[i])/(end.s-lo.s));
  let labRate=end.un.map((u,i)=>-(u-lo.un[i])/Math.log(end.t/lo.t));
  return {p,V,a,maxE,finalV:end.v,rate,rawEarly,rawLate,ampSlope,labRate,expected:a.map(A=>Math.sqrt(Math.max(0,A/V**2-.25))),realSlope:a.map(A=>-.5+Math.sqrt(Math.max(0,.25-A/V**2)))};
 }
 let rows=[],maxE=0,maxRef=0,maxOsc=0,maxReal=0,maxLab=0;
 for(let group=0;group<3;group++){
  let a=group===0?[1,2.3,3.7]:Array.from({length:3},()=>.65+3*rnd());
  let phase=a.map(()=>2*Math.PI*rnd());
  for(let p of [.8,1,1.2])for(let V of [1,2*Math.sqrt(a[0]),4.5]){
   let S=p===1?40:12;
   let c=run(a,p,V,phase,.01,S),f=run(a,p,V,phase,.005,S);
   maxE=Math.max(maxE,c.maxE,f.maxE);maxRef=Math.max(maxRef,...f.rate.map((x,i)=>Math.abs(x-c.rate[i])),...f.ampSlope.map((x,i)=>Math.abs(x-c.ampSlope[i])));
   if(p===1)for(let i=0;i<a.length;i++){
    if(a[i]/V**2>.25001){maxOsc=Math.max(maxOsc,Math.abs(f.rate[i]-f.expected[i]));maxLab=Math.max(maxLab,Math.abs(f.labRate[i]-f.expected[i]));}
    if(a[i]/V**2<.24999)maxReal=Math.max(maxReal,Math.abs(f.ampSlope[i]-f.realSlope[i]));
   }
   rows.push({group,...f});
  }
 }
 if(!(maxE<1e-6&&maxRef<.002&&maxOsc<.0001&&maxLab<.0001&&maxReal<.02))throw Error(JSON.stringify({maxE,maxRef,maxOsc,maxLab,maxReal}));
 return {seed0,trajectories:rows.length*2,maxE,maxRef,maxOsc,maxReal,maxLab,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed result:
~~~json
{
  "seed0": 871205,
  "trajectories": 54,
  "maxE": 2.816988864395853e-10,
  "maxRef": 0.00014493685165817283,
  "maxOsc": 3.870836984276593e-11,
  "maxReal": 0.000005232990780174029,
  "maxLab": 3.8715919359333384e-11,
  "rows": [
    {
      "group": 0,
      "p": 0.8,
      "V": 1,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 1.5903278693940592e-11,
      "finalV": 0.9999988718638242,
      "rate": [
        9.062925177105743,
        13.772666805960146,
        17.47171346127702
      ],
      "rawEarly": [
        2.7197745021874598,
        4.129980820737727,
        5.215959904108019
      ],
      "rawLate": [
        9.062925177105743,
        13.772666805960146,
        17.47171346127702
      ],
      "ampSlope": [
        -0.39319802455295155,
        -0.41015535863103614,
        -0.3950891515746318
      ],
      "labRate": [
        9.062835404876472,
        13.772530381684536,
        17.47154039632989
      ],
      "expected": [
        0.8660254037844386,
        1.4317821063276353,
        1.857417562100671
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 0.8,
      "V": 2,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 3.26183524634871e-13,
      "finalV": 1.999999253205009,
      "rate": [
        4.525455157254155,
        6.886098589384831,
        8.706073623024459
      ],
      "rawEarly": [
        1.33964109932141,
        1.9700814103643016,
        2.5851905998529316
      ],
      "rawLate": [
        4.525455157254155,
        6.886098589384831,
        8.706073623024459
      ],
      "ampSlope": [
        -0.38161026975141393,
        -0.42653814740130014,
        -0.4053197745620802
      ],
      "labRate": [
        4.525381315395765,
        6.885986228904122,
        8.705931566008477
      ],
      "expected": [
        0,
        0.5700877125495689,
        0.8215838362577492
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 0.8,
      "V": 4.5,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 4.884981308350689e-15,
      "finalV": 4.499999079833502,
      "rate": [
        2.0553762848236046,
        3.0156374139441953,
        3.90795779114453
      ],
      "rawEarly": [
        0.23050418741943401,
        0.848764231766537,
        0.9720127383653872
      ],
      "rawLate": [
        2.0553762848236046,
        3.0156374139441953,
        3.90795779114453
      ],
      "ampSlope": [
        -0.3723969197140139,
        -0.4026525502036718,
        -0.42721623069214254
      ],
      "labRate": [
        2.0553401108002793,
        3.0155843396049815,
        3.9078890122268524
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.052096791761191696,
        -0.13064955247567417,
        -0.24060849933491663
      ]
    },
    {
      "group": 0,
      "p": 1,
      "V": 1,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 2.6840751843337785e-12,
      "finalV": 1.000000000001328,
      "rate": [
        0.8660254037873397,
        1.4317821063297202,
        1.8574175620619626
      ],
      "rawEarly": [
        0.6611806323816749,
        1.4179848090564526,
        1.9310343711883808
      ],
      "rawLate": [
        0.8491642925227072,
        1.4638587197293482,
        1.860123329381515
      ],
      "ampSlope": [
        -0.5376866571748121,
        -0.5012714266132173,
        -0.5063440238275598
      ],
      "labRate": [
        0.8660254037873362,
        1.4317821063297145,
        1.857417562061955
      ],
      "expected": [
        0.8660254037844386,
        1.4317821063276353,
        1.857417562100671
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 1,
      "V": 2,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 1.092459456231154e-13,
      "finalV": 2.0000000000000617,
      "rate": [
        0.000831079089876452,
        0.5700877125505599,
        0.8215838362616523
      ],
      "rawEarly": [
        0.03965049957937561,
        0.9138876185539028,
        1.0694107823574242
      ],
      "rawLate": [
        0.000831079089876452,
        0.5974986689683142,
        0.835635778826234
      ],
      "ampSlope": [
        -0.4712824871964589,
        -0.5188080588665874,
        -0.5504542170702779
      ],
      "labRate": [
        0.000831079089876525,
        0.5700877125506101,
        0.8215838362617246
      ],
      "expected": [
        0,
        0.5700877125495689,
        0.8215838362577492
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 1,
      "V": 4.5,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 1.1546319456101628e-14,
      "finalV": 4.499985393611314,
      "rate": [
        -1.7159015199830208e-7,
        -3.252669008135811e-7,
        -7.175291662608885e-7
      ],
      "rawEarly": [
        0.010403001667981249,
        0.013575219177578424,
        -0.06819527162134426
      ],
      "rawLate": [
        -1.7159015199830208e-7,
        -3.252669008135811e-7,
        -7.175291662608885e-7
      ],
      "ampSlope": [
        -0.052097510879604444,
        -0.1306516175607557,
        -0.2406137323256968
      ],
      "labRate": [
        -1.715902689855655e-7,
        -3.2526712257505267e-7,
        -7.175296554601381e-7
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.052096791761191696,
        -0.13064955247567417,
        -0.24060849933491663
      ]
    },
    {
      "group": 0,
      "p": 1.2,
      "V": 1,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 2.3634427748220332e-12,
      "finalV": 0.999878615200261,
      "rate": [
        -0.023770092855072145,
        -0.03838609626352807,
        -0.054421849122085586
      ],
      "rawEarly": [
        -0.09966804062072887,
        0.1720175041059342,
        0.3330763515035069
      ],
      "rawLate": [
        -0.023770092855072145,
        -0.03838609626352807,
        -0.054421849122085586
      ],
      "ampSlope": [
        -0.015691204607894384,
        -0.03767390614588299,
        -0.06500106209636995
      ],
      "labRate": [
        -0.023769876201157406,
        -0.03838574639118732,
        -0.05442135309092864
      ],
      "expected": [
        0.8660254037844386,
        1.4317821063276353,
        1.857417562100671
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 1.2,
      "V": 2,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 1.596500709410975e-13,
      "finalV": 1.9987385289368553,
      "rate": [
        -0.01130564700773351,
        -0.017479242166337672,
        -0.022541480053750673
      ],
      "rawEarly": [
        -0.033991553093770444,
        -0.06149252617083256,
        -0.017730811480032305
      ],
      "rawLate": [
        -0.01130564700773351,
        -0.017479242166337672,
        -0.022541480053750673
      ],
      "ampSlope": [
        -0.003816555235780512,
        -0.008876977579222406,
        -0.014435318814996073
      ],
      "labRate": [
        -0.011305561914624793,
        -0.017479110607033464,
        -0.022541310392995163
      ],
      "expected": [
        0,
        0.5700877125495689,
        0.8215838362577492
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 0,
      "p": 1.2,
      "V": 4.5,
      "a": [
        1,
        2.3,
        3.7
      ],
      "maxE": 2.708944180085382e-14,
      "finalV": 4.498750572556464,
      "rate": [
        -0.0049680770606984614,
        -0.0075615049961687,
        -0.009647311425112215
      ],
      "rawEarly": [
        -0.0123469012452474,
        -0.02163735679540124,
        -0.05102436611526495
      ],
      "rawLate": [
        -0.0049680770606984614,
        -0.0075615049961687,
        -0.009647311425112215
      ],
      "ampSlope": [
        -0.0007484796375834671,
        -0.0017251038149089918,
        -0.002783471176364946
      ],
      "labRate": [
        -0.004967985555800443,
        -0.007561365724024752,
        -0.00964713373538693
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.052096791761191696,
        -0.13064955247567417,
        -0.24060849933491663
      ]
    },
    {
      "group": 1,
      "p": 0.8,
      "V": 1,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 6.0107474553205975e-12,
      "finalV": 0.9999991486999938,
      "rate": [
        13.429732713514273,
        9.129218986155756,
        8.390090397684487
      ],
      "rawEarly": [
        4.072658407234915,
        2.6691946780274742,
        2.448034583604001
      ],
      "rawLate": [
        13.429732713514273,
        9.129218986155756,
        8.390090397684487
      ],
      "ampSlope": [
        -0.3920334734821222,
        -0.41209611706840005,
        -0.4203225686940036
      ],
      "labRate": [
        13.429567220869732,
        9.129106488116902,
        8.389987007819814
      ],
      "expected": [
        1.3902476127902783,
        0.8720824362407611,
        0.7767255305320835
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 1,
      "p": 0.8,
      "V": 2.954852568145536,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 1.4876988529977098e-14,
      "finalV": 2.9548520638203177,
      "rate": [
        4.53478066755163,
        3.0551232431125355,
        2.7834360640057882
      ],
      "rawEarly": [
        1.3678536510468429,
        1.0011126645722235,
        0.811712497666923
      ],
      "rawLate": [
        4.53478066755163,
        3.0551232431125355,
        2.7834360640057882
      ],
      "ampSlope": [
        -0.38495725398259517,
        -0.413831078874736,
        -0.36225270403028476
      ],
      "labRate": [
        4.5346987990380425,
        3.05506808754558,
        2.783385813334382
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.13358244146660808,
        -0.10978312456811162
      ]
    },
    {
      "group": 1,
      "p": 0.8,
      "V": 4.5,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 8.104628079763643e-15,
      "finalV": 4.499999139210661,
      "rate": [
        2.935927357848562,
        2.0492093336564934,
        1.8619972056065697
      ],
      "rawEarly": [
        0.6985550490637018,
        0.22456192315212076,
        0.17933122877609642
      ],
      "rawLate": [
        2.935927357848562,
        2.0492093336564934,
        1.8619972056065697
      ],
      "ampSlope": [
        -0.378823035604615,
        -0.34459644443512205,
        -0.4462488748191554
      ],
      "labRate": [
        2.9358756013152094,
        2.049173208794296,
        1.8619643810476731
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.1228952678382152,
        -0.05267752817732313,
        -0.0440815835261939
      ]
    },
    {
      "group": 1,
      "p": 1,
      "V": 1,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 7.94475596421762e-13,
      "finalV": 1.000000000000383,
      "rate": [
        1.3902476127952923,
        0.8720824362448933,
        0.7767255305351025
      ],
      "rawEarly": [
        1.4378310881906544,
        0.8229227795217917,
        0.5144657723902903
      ],
      "rawLate": [
        1.3670888160062333,
        0.9000125727944095,
        0.8349752868372491
      ],
      "ampSlope": [
        -0.47648274431430215,
        -0.4937271540691319,
        -0.5043728608469126
      ],
      "labRate": [
        1.390247612795284,
        0.8720824362448882,
        0.776725530535098
      ],
      "expected": [
        1.3902476127902783,
        0.8720824362407611,
        0.7767255305320835
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 1,
      "p": 1,
      "V": 2.954852568145536,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 1.6431300764452317e-14,
      "finalV": 2.954852346256252,
      "rate": [
        0.0008597690293204785,
        -4.4664335785427056e-8,
        -3.74821579329776e-8
      ],
      "rawEarly": [
        0.05153920145975066,
        -0.0013205548073738083,
        -0.0025697707757090793
      ],
      "rawLate": [
        0.0008597690293204785,
        -4.4664335785427056e-8,
        -3.74821579329776e-8
      ],
      "ampSlope": [
        -0.47079733432227766,
        -0.13358257399690873,
        -0.10978322680029615
      ],
      "labRate": [
        0.0008597691029547439,
        -4.4664339610670165e-8,
        -3.7482161143108545e-8
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.13358244146660808,
        -0.10978312456811162
      ]
    },
    {
      "group": 1,
      "p": 1,
      "V": 4.5,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 1.7763568394002505e-14,
      "finalV": 4.499966011049044,
      "rate": [
        -5.962116684576913e-7,
        -3.3425383696439324e-7,
        -3.0067261100885647e-7
      ],
      "rawEarly": [
        0.027064419990702193,
        -0.002639180234134897,
        -0.0032363996228069736
      ],
      "rawLate": [
        -5.962116684576913e-7,
        -3.3425383696439324e-7,
        -3.0067261100885647e-7
      ],
      "ampSlope": [
        -0.12289938351306726,
        -0.05267909877907351,
        -0.04408288183934093
      ],
      "labRate": [
        -5.962124564825437e-7,
        -3.3425427875435566e-7,
        -3.006730084138428e-7
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.1228952678382152,
        -0.05267752817732313,
        -0.0440815835261939
      ]
    },
    {
      "group": 1,
      "p": 1.2,
      "V": 1,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 7.016609515630989e-13,
      "finalV": 0.9999866516458946,
      "rate": [
        -0.03532967160769962,
        -0.025344984902295087,
        -0.021930921065520415
      ],
      "rawEarly": [
        0.7326525782404607,
        -0.20889247739639139,
        -0.15490029920069026
      ],
      "rawLate": [
        -0.03532967160769962,
        -0.025344984902295087,
        -0.021930921065520415
      ],
      "ampSlope": [
        -0.034890288888688926,
        -0.016222692276325636,
        -0.013354356510347562
      ],
      "labRate": [
        -0.03532904653317703,
        -0.025344536483059444,
        -0.021930533050025472
      ],
      "expected": [
        1.3902476127902783,
        0.8720824362407611,
        0.7767255305320835
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 1,
      "p": 1.2,
      "V": 2.954852568145536,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 3.552713678800501e-14,
      "finalV": 2.953255317686627,
      "rate": [
        -0.011298065971580007,
        -0.007640892536712851,
        -0.007014914203686606
      ],
      "rawEarly": [
        -0.028080215828769406,
        -0.027566190679801816,
        -0.025498731740310365
      ],
      "rawLate": [
        -0.011298065971580007,
        -0.007640892536712851,
        -0.007014914203686606
      ],
      "ampSlope": [
        -0.0038150430034717972,
        -0.001759340094865539,
        -0.0014847822873176272
      ],
      "labRate": [
        -0.011297885074470273,
        -0.007640770195829097,
        -0.007014801885551125
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.13358244146660808,
        -0.10978312456811162
      ]
    },
    {
      "group": 1,
      "p": 1.2,
      "V": 4.5,
      "a": [
        2.182788424869068,
        1.0105277755996211,
        0.8533025497803465
      ],
      "maxE": 1.9539925233402755e-14,
      "finalV": 4.498622758890666,
      "rate": [
        -0.007358508166181665,
        -0.004998917344181564,
        -0.004591994995587156
      ],
      "rawEarly": [
        -0.014178726078147963,
        -0.01809896141463252,
        -0.016913088499534323
      ],
      "rawLate": [
        -0.007358508166181665,
        -0.004998917344181564,
        -0.004591994995587156
      ],
      "ampSlope": [
        -0.0016365283390414693,
        -0.0007566548038434411,
        -0.0006387866692585179
      ],
      "labRate": [
        -0.007358369859818673,
        -0.004998823387354832,
        -0.004591908687043037
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.1228952678382152,
        -0.05267752817732313,
        -0.0440815835261939
      ]
    },
    {
      "group": 2,
      "p": 0.8,
      "V": 1,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 2.215405636718515e-11,
      "finalV": 0.9999990259950262,
      "rate": [
        17.327635479548135,
        16.248752458727495,
        13.523321404130972
      ],
      "rawEarly": [
        5.1854565935402075,
        4.896918097725349,
        4.079078490969474
      ],
      "rawLate": [
        17.327635479548135,
        16.248752458727495,
        13.523321404130972
      ],
      "ampSlope": [
        -0.39760314628879656,
        -0.41122377126709336,
        -0.393842270312033
      ],
      "labRate": [
        17.327439548086236,
        16.248568726687022,
        13.523168489780046
      ],
      "expected": [
        1.8411575917107523,
        1.7177243113134586,
        1.4041904038789228
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 2,
      "p": 0.8,
      "V": 3.81568409463579,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 1.2656542480726785e-14,
      "finalV": 3.8156836917863646,
      "rate": [
        4.5401459338069605,
        4.26351425140423,
        3.5582475286692032
      ],
      "rawEarly": [
        1.3778727822376067,
        1.1229683134776969,
        1.1355418068751342
      ],
      "rawLate": [
        4.5401459338069605,
        4.26351425140423,
        3.5582475286692032
      ],
      "ampSlope": [
        -0.39088791327815636,
        -0.3686825319192178,
        -0.4281775939470367
      ],
      "labRate": [
        4.540061272178348,
        4.263434748219662,
        3.558181176830479
      ],
      "expected": [
        7.450580596923828e-9,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.32629972253526884,
        -0.18790799884249765
      ]
    },
    {
      "group": 2,
      "p": 0.8,
      "V": 4.5,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 8.881784197001252e-15,
      "finalV": 4.499999589899344,
      "rate": [
        3.8569244474755253,
        3.605918173511901,
        2.9568043933063155
      ],
      "rawEarly": [
        1.183075241561002,
        1.1261371605283053,
        0.8057098011121497
      ],
      "rawLate": [
        3.8569244474755253,
        3.605918173511901,
        2.9568043933063155
      ],
      "ampSlope": [
        -0.3541197763373685,
        -0.35720982948090546,
        -0.3950095266019366
      ],
      "labRate": [
        3.8568520968082893,
        3.605850531381648,
        2.9567489276694703
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.2349457337197231,
        -0.19677265259632848,
        -0.1254550540640808
      ]
    },
    {
      "group": 2,
      "p": 1,
      "V": 1,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 3.503419776507144e-12,
      "finalV": 1.000000000001722,
      "rate": [
        1.8411575916743765,
        1.717724311294844,
        1.4041904038812738
      ],
      "rawEarly": [
        1.8488450903117677,
        1.693852605181117,
        1.404440503969735
      ],
      "rawLate": [
        1.8454527484563819,
        1.7441952777577299,
        1.3898272291869525
      ],
      "ampSlope": [
        -0.5099849247358335,
        -0.4891337623977761,
        -0.5312381303600148
      ],
      "labRate": [
        1.8411575916743663,
        1.7177243112948344,
        1.404190403881266
      ],
      "expected": [
        1.8411575917107523,
        1.7177243113134586,
        1.4041904038789228
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 2,
      "p": 1,
      "V": 3.81568409463579,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 1.865174681370263e-14,
      "finalV": 3.8156840937429077,
      "rate": [
        0.0008887461709935707,
        4.2907676911507764e-8,
        -1.12813496322417e-9
      ],
      "rawEarly": [
        0.06577411951292533,
        0.0013956845189849743,
        0.01778001840560539
      ],
      "rawLate": [
        0.0008887461709935707,
        4.2907676911507764e-8,
        -1.12813496322417e-9
      ],
      "ampSlope": [
        -0.4703107826978489,
        -0.32629961001686975,
        -0.1879080015293625
      ],
      "labRate": [
        0.0008887461723889056,
        4.290767697887298e-8,
        -1.1281349649953463e-9
      ],
      "expected": [
        7.450580596923828e-9,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.32629972253526884,
        -0.18790799884249765
      ]
    },
    {
      "group": 2,
      "p": 1,
      "V": 4.5,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 1.4876988529977098e-14,
      "finalV": 4.4999999252449205,
      "rate": [
        -1.6165828231606838e-8,
        -2.1383479364978087e-8,
        -1.2566328511098845e-8
      ],
      "rawEarly": [
        0.05324926816713993,
        -0.004569323138238324,
        0.013152174829854646
      ],
      "rawLate": [
        -1.6165828231606838e-8,
        -2.1383479364978087e-8,
        -1.2566328511098845e-8
      ],
      "ampSlope": [
        -0.23494581042808246,
        -0.19677271971656968,
        -0.12545508714254988
      ],
      "labRate": [
        -1.6165828639341364e-8,
        -2.138347990431221e-8,
        -1.2566328828046788e-8
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.2349457337197231,
        -0.19677265259632848,
        -0.1254550540640808
      ]
    },
    {
      "group": 2,
      "p": 1.2,
      "V": 1,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 2.716715741257758e-12,
      "finalV": 0.9999904496603773,
      "rate": [
        -0.0575858007524217,
        -0.041590140194716074,
        -0.03734767074783818
      ],
      "rawEarly": [
        0.1536283005565089,
        0.8790714417031693,
        0.2073109207793553
      ],
      "rawLate": [
        -0.0575858007524217,
        -0.041590140194716074,
        -0.03734767074783818
      ],
      "ampSlope": [
        -0.06585173847317469,
        -0.05135548205821779,
        -0.03619485540305282
      ],
      "labRate": [
        -0.05758483423496556,
        -0.04158944214769795,
        -0.03734704390623396
      ],
      "expected": [
        1.8411575917107523,
        1.7177243113134586,
        1.4041904038789228
      ],
      "realSlope": [
        -0.5,
        -0.5,
        -0.5
      ]
    },
    {
      "group": 2,
      "p": 1.2,
      "V": 3.81568409463579,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 2.8199664825478976e-14,
      "finalV": 3.814738097236777,
      "rate": [
        -0.011285213930555815,
        -0.010588934873716038,
        -0.008782779465111856
      ],
      "rawEarly": [
        -0.018560950681180022,
        -0.04145034732035269,
        -0.02582930910378245
      ],
      "rawLate": [
        -0.011285213930555815,
        -0.010588934873716038,
        -0.008782779465111856
      ],
      "ampSlope": [
        -0.003811643577703767,
        -0.0033510756631481486,
        -0.0023204860125711187
      ],
      "labRate": [
        -0.011285017830426314,
        -0.010588750872640579,
        -0.008782626849113517
      ],
      "expected": [
        7.450580596923828e-9,
        0,
        0
      ],
      "realSlope": [
        -0.5,
        -0.32629972253526884,
        -0.18790799884249765
      ]
    },
    {
      "group": 2,
      "p": 1.2,
      "V": 4.5,
      "a": [
        3.6398612775141372,
        3.2005768096772953,
        2.2217506903456523
      ],
      "maxE": 1.887379141862766e-14,
      "finalV": 4.499071800448691,
      "rate": [
        -0.00952928964552957,
        -0.008947600757081786,
        -0.00742972147565546
      ],
      "rawEarly": [
        -0.010574604529902443,
        -0.03417568154982453,
        -0.021221884353331055
      ],
      "rawLate": [
        -0.00952928964552957,
        -0.008947600757081786,
        -0.00742972147565546
      ],
      "ampSlope": [
        -0.0027337830489803047,
        -0.0024043166858894473,
        -0.0016659724052516423
      ],
      "labRate": [
        -0.009529115425091238,
        -0.00894743717144383,
        -0.007429585640836671
      ],
      "expected": [
        0,
        0,
        0
      ],
      "realSlope": [
        -0.2349457337197231,
        -0.19677265259632848,
        -0.1254550540640808
      ]
    }
  ]
}
~~~
