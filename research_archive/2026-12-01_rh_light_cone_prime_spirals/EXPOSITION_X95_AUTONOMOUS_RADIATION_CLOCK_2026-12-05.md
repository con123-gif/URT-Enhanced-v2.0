# X95 — Autonomous nonlinear radiation clock

2026-12-05 | Synthesis lane | RH Light Cone Manager Bot handoff. Prior X94 3cc42da27f7868e538ed1b3c769ff16ebd617dda. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model calculation only; no gate closure. User physical-discovery directive supersedes Cathedral queue for this lane. Read AGENTS, first sections of state/log/protocol/continuity, CI summary and X94; full shared archive/board not exhaustively searched, so no novelty or duplicate-free claim. No board, schedule or workflow edits.

Hypothesis: an autonomous finite-energy oscillator with passive radiation can generate a logarithmic pulse train without externally specified pulse durations. Physical realization: mass M with potential K q^6/6 coupled by ideal nonlinear displacement transformer g(q)=lambda*q^2/2 to the endpoint of a semi-infinite lossless string (impedance Z>0, no incoming wave). With outgoing solution u(x,t)=g(q(t-x/c_wave)) after initial front, endpoint reaction is -Z*g'(q)*qdot and generalized force -Z*g'(q)^2*qdot. Take initial q=0, qdot>0, string initially at rest. Thus qddot + C q^2 qdot + k q^5=0, C=Z*lambda^2/M, k=K/M. Oscillator energy E=M qdot^2/2+K q^6/6; dE/dt=-Z lambda^2 q^2 qdot^2, exactly the outgoing string power with opposite sign; oscillator+string energy conserved (ideal transformer, fixed support can exchange momentum but not work). C has units L^-2 T^-1, k L^-4 T^-2, C/sqrt(k) dimensionless. No prime, RH, golden ratio or zeta inputs. Sextic potential and quadratic transformer selected to test matched scale homogeneity, not derived from independent microscopic material or arithmetic; controls use quartic/oct ic potentials with the same radiation coupling.

Exact physical-model prediction: on positive half-cycle define z=qdot/q^3. dz/dt=-q^2(3z^2+Cz+k), d ln q/dz=-z/(3z^2+Cz+k). For 0<C<sqrt(12k), polynomial is positive and z traverses +infinity to -infinity. Integrating yields crossing speed ratio r=exp(-pi*C/sqrt(12k-C^2)); one uses ln|qdot|=ln|z|+3 ln q and the even leading limits of the quadratic. The half-cycle duration multiplier R=r^(-2/3), by q(t) -> a q(a^2 t), velocity scales a^3. Consequently, with initial half duration D and crossing index j, t_j=D*(R^j-1)/(R-1). In shifted log time s=ln[(t+D/(R-1))/(D/(R-1))], successive zero crossings are exactly equally spaced by ln R=2pi*C/(3 sqrt(12k-C^2)). The full signed period is twice that interval; the even transformer signal has half-cycle scale period after amplitude renormalization. The emitted displacement envelope scales t^-1 and crossing energy exactly as (t+shift)^-3. Power envelope scales as (t+shift)^-4. These are laboratory-observable pulse timing, energy and amplitude predictions; no universal logarithmic frequency: the material impedance changes it continuously. For C=0 the oscillator is periodic in ordinary time and emits no energy. For C>=sqrt(12k) the z trajectory approaches the upper real root without crossing it (autonomous rescaled phase equation), then q asymptotically tends to zero with no next crossing; at the double root approach is slower. This is a dimensionless damping threshold, not RH critical energy or a universal 1/4.

General even potential degree p with fixed quadratic transformer: normalized damping varies as C v0^(6/p-1) for unit restoring coefficient and crossing speed v0. Constant scale spacing is special to p=6 (or in general matched homogeneity p=4m-2 for transformer proportional to q^m). Controls p=4,8 test lack of universal spacing. At p=4,c=.5 interval multiplier falls 1.18262 -> 1.08696; p=8,c=.5 increases 1.49678 -> 6.07148, then no eighth crossing within normalized horizon. This finite horizon is not proof of noncrossing in that control. Matched p=6,c=1 gives R=1.88039880, c=2 gives R=4.39716924. Randomized c and initial velocities use fixed seed, not fitting. One can tune R to phi but this would merely choose C, not select phi dynamically.

Numerics: normalized half-orbit RK4 with quadrature of radiation power at h=.004/.002; linear zero-crossing interpolation. 34 subcritical/control series (8 attempted half-cycles each), four supercritical finite-horizon runs at each resolution, 1785817 integration steps per full experiment; entire experiment executed twice in JS sandbox (second run used for output). Max normalized energy residual 1.1429679425134509e-10, refinement discrepancy 5.894506216463924e-9, crossing-speed formula discrepancy 3.546796190079249e-11. The crossing rescaling follows exact homogeneity, so constant ratios for p=6 are not an independent test of the similarity transformation; measured speed ratios versus formula and unmatched-power controls are nontrivial numerical checks. No independent solver, actual string discretization, independent material derivation, arithmetic-spectrum emergence, lab test or independent audit; post-commit CI unverified. This is a model-specific exact similarity result with numerical checks, not a claim of a new fundamental physical law. No notification warranted under user's significance threshold. Next distinct investigation: whether a geometric, untuned oscillator can generate matched potential and radiation powers simultaneously and whether coupling several such sources selects a common scale rather than material-specific ones.

## Reproduce
Save as x95.js and run node x95.js. No dependencies.

```javascript
function half(p,c,h,H=240){
 let x=0,v=1,w=0,t=0,n=0;
 const f=(x,v)=>-Math.pow(x,p-1)-c*x*x*v;
 while(t<H){
   const a=f(x,v),b=f(x+h*v/2,v+h*a/2),d=f(x+h*(v+h*a/2)/2,v+h*b/2),e=f(x+h*(v+h*b/2),v+h*d);
   const X=x+h*(v+2*(v+h*a/2)+2*(v+h*b/2)+(v+h*d))/6;
   const V=v+h*(a+2*b+2*d+e)/6;
   const P=(x,v)=>c*x*x*v*v;
   const W=w+h*(P(x,v)+2*P(x+h*v/2,v+h*a/2)+2*P(x+h*(v+h*a/2)/2,v+h*b/2)+P(x+h*(v+h*b/2),v+h*d))/6;
   n++;
   if(X<=0 && x>0){const a=x/(x-X),r=-(v+a*(V-v)),u=w+a*(W-w);return {cross:true,r,duration:t+a*h,balance:Math.abs(r*r+2*u-1),n};}
   x=X;v=V;w=W;t+=h;
 }
 return {cross:false,t,x,v,z:v/(x*x*x),balance:Math.abs(v*v+2*Math.pow(x,p)/p+2*w-1),n};
}
function series(p,c,h,steps=8,v0=1){
 let v=v0,t=0,rows=[];
 for(let j=0;j<steps;j++){
  const A=Math.pow(v,2/p),B=A/v,ce=c*A*A*B;
  const z=half(p,ce,h);
  if(!z.cross){rows.push({j,ce,...z});break;}
  const dt=B*z.duration;
  t+=dt;
  rows.push({j,ce,dt,t,v,r:z.r,balance:z.balance,n:z.n});
  v*=z.r;
 }
 return {p,c,v0,rows,ratios:rows.slice(1).filter(a=>a.dt).map((a,i)=>a.dt/rows[i].dt)};
}
function experiment(){
 let seed=9526;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const cases=[0,.2,.5,1,1.5,2,2.5,2.8].map(c=>[6,c,1]);
 for(let i=0;i<20;i++)cases.push([6,.1+2.5*rng(),Math.exp(-3+6*rng())]);
 for(const p of [4,8])for(const c of [.12,.25,.5])cases.push([p,c,1]);
 const rows=[];let maxBalance=0,maxRefine=0,maxExact=0,n=0;
 for(const [p,c,v] of cases){
  const a=series(p,c,.004,8,v),b=series(p,c,.002,8,v);
  if(a.rows.length!==b.rows.length)throw Error("crossing count");
  for(let i=0;i<b.rows.length;i++){
   const x=a.rows[i],y=b.rows[i];n+=x.n+y.n;maxBalance=Math.max(maxBalance,x.balance,y.balance);
   if(x.r&&y.r){maxRefine=Math.max(maxRefine,Math.abs(x.r-y.r),Math.abs(x.dt/y.dt-1));
     if(p===6){const r=Math.exp(-Math.PI*c/Math.sqrt(12-c*c));maxExact=Math.max(maxExact,Math.abs(y.r-r));}
   }
  }
  rows.push({p,c,v,first:b.rows[0],ratios:b.ratios,crossings:b.rows.filter(a=>a.r).length});
 }
 const blocked=[];
 for(const c of [3.5,4,5,7]){
  const a=half(6,c,.004,120),b=half(6,c,.002,120);n+=a.n+b.n;
  if(a.cross||b.cross)throw Error("supercritical crossing");
  maxBalance=Math.max(maxBalance,a.balance,b.balance);
  blocked.push({c,...b,root:(-c+Math.sqrt(c*c-12))/6});
 }
 if(maxBalance>3e-5||maxRefine>3e-5||maxExact>3e-5)throw Error(JSON.stringify({maxBalance,maxRefine,maxExact}));
 return {rows,blocked,maxBalance,maxRefine,maxExact,n};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Measured results
```json
{
  "rows": [
    {
      "p": 6,
      "c": 0,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0,
        "dt": 2.9166563142680735,
        "t": 2.9166563142680735,
        "v": 1,
        "r": 0.9999999999999386,
        "balance": 1.2279066652354231e-13,
        "n": 1459
      },
      "ratios": [
        1.000000000000041,
        1.0000000000000409,
        1.0000000000000409,
        1.000000000000041,
        1.0000000000000409,
        1.0000000000000409,
        1.000000000000041
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.2,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.2,
        "dt": 3.1040060376136114,
        "t": 3.1040060376136114,
        "v": 1,
        "r": 0.8338656387887197,
        "balance": 2.2322144133113397e-12,
        "n": 1553
      },
      "ratios": [
        1.1287626086206064,
        1.1287626086206066,
        1.1287626086206064,
        1.1287626086206064,
        1.1287626086206064,
        1.1287626086206066,
        1.1287626086206064
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.5,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.5,
        "dt": 3.434683865571664,
        "t": 3.434683865571664,
        "v": 1,
        "r": 0.6323903799451313,
        "balance": 3.362643496984674e-12,
        "n": 1718
      },
      "ratios": [
        1.3573020244215364,
        1.3573020244215364,
        1.3573020244215366,
        1.3573020244215361,
        1.3573020244215364,
        1.3573020244215366,
        1.3573020244215364
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 1,
        "dt": 4.18441707704332,
        "t": 4.18441707704332,
        "v": 1,
        "r": 0.3878154002467823,
        "balance": 3.355316025022148e-12,
        "n": 2093
      },
      "ratios": [
        1.8803988026652354,
        1.8803988026652358,
        1.880398802665235,
        1.880398802665235,
        1.8803988026652354,
        1.8803988026652358,
        1.8803988026652354
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.5,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 1.5,
        "dt": 5.392493017916555,
        "t": 5.392493017916555,
        "v": 1,
        "r": 0.22109290196877068,
        "balance": 3.0446756227320293e-12,
        "n": 2697
      },
      "ratios": [
        2.734954674287499,
        2.7349546742875006,
        2.7349546742875006,
        2.7349546742874984,
        2.7349546742875006,
        2.734954674287501,
        2.7349546742875006
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 2,
        "dt": 7.700236574398117,
        "t": 7.700236574398117,
        "v": 1,
        "r": 0.10845266493419058,
        "balance": 2.90700796767851e-12,
        "n": 3851
      },
      "ratios": [
        4.397169240221793,
        4.397169240221792,
        4.397169240221795,
        4.397169240221797,
        4.397169240221798,
        4.3971692402218,
        4.397169240221801
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.5,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 2.5,
        "dt": 13.7684550279001,
        "t": 13.7684550279001,
        "v": 1,
        "r": 0.03780413628379505,
        "balance": 2.9680702340328935e-12,
        "n": 6885
      },
      "ratios": [
        8.877836038041696,
        8.877836038041696,
        8.877836038041695,
        8.877836038041709,
        8.877836038041721,
        8.877836038041721,
        8.877836038041737
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.8,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 2.8,
        "dt": 25.475929815347527,
        "t": 25.475929815347527,
        "v": 1,
        "r": 0.013395732862944315,
        "balance": 3.078426402680634e-12,
        "n": 12738
      },
      "ratios": [
        17.729194906942894,
        17.729194906942933,
        17.729194906942933,
        17.729194906942958,
        17.72919490694301,
        17.729194906943018,
        17.72919490694319
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.4197309841634707,
      "v": 0.34500482349388384,
      "first": {
        "j": 0,
        "ce": 2.41973098416347,
        "dt": 24.843929999630184,
        "t": 24.843929999630184,
        "v": 0.34500482349388384,
        "r": 0.046578483260827204,
        "balance": 2.9474200857748656e-12,
        "n": 6111
      },
      "ratios": [
        7.7246078009244,
        7.724607800924402,
        7.724607800924412,
        7.724607800924438,
        7.724607800924446,
        7.724607800924455,
        7.724607800924452
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.9763401716714725,
      "v": 0.2765430803075018,
      "first": {
        "j": 0,
        "ce": 0.9763401716714726,
        "dt": 9.756331656182626,
        "t": 9.756331656182626,
        "v": 0.2765430803075018,
        "r": 0.3973828030648184,
        "balance": 3.369304835132425e-12,
        "n": 2071
      },
      "ratios": [
        1.8500946789869452,
        1.8500946789869455,
        1.850094678986946,
        1.8500946789869457,
        1.8500946789869457,
        1.8500946789869457,
        1.8500946789869461
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.45412216617260126,
      "v": 0.3306033749875962,
      "first": {
        "j": 0,
        "ce": 0.45412216617260115,
        "dt": 7.068418192450167,
        "t": 7.068418192450167,
        "v": 0.3306033749875962,
        "r": 0.6600574469961236,
        "balance": 3.2929214910382143e-12,
        "n": 1690
      },
      "ratios": [
        1.3191034103503068,
        1.3191034103503068,
        1.3191034103503068,
        1.3191034103503065,
        1.3191034103503068,
        1.3191034103503068,
        1.3191034103503068
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.1062385321361945,
      "v": 11.928105649112082,
      "first": {
        "j": 0,
        "ce": 1.1062385321361943,
        "dt": 0.8410635957517504,
        "t": 0.8410635957517504,
        "v": 11.928105649112082,
        "r": 0.34691310211997617,
        "balance": 3.2853719744707632e-12,
        "n": 2196
      },
      "ratios": [
        2.0254406956777125,
        2.0254406956777133,
        2.0254406956777133,
        2.025440695677713,
        2.025440695677714,
        2.025440695677714,
        2.0254406956777133
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.4203475467162208,
      "v": 7.514861538867327,
      "first": {
        "j": 0,
        "ce": 1.4203475467162208,
        "dt": 1.3428724650978188,
        "t": 1.3428724650978188,
        "v": 7.514861538867327,
        "r": 0.2435860228726866,
        "balance": 3.0822011609643596e-12,
        "n": 2577
      },
      "ratios": [
        2.563884303947609,
        2.563884303947609,
        2.563884303947609,
        2.5638843039476096,
        2.5638843039476096,
        2.56388430394761,
        2.56388430394761
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.5681290792068467,
      "v": 0.23451589766635164,
      "first": {
        "j": 0,
        "ce": 2.5681290792068463,
        "dt": 40.53574867014925,
        "t": 40.53574867014925,
        "v": 0.23451589766635164,
        "r": 0.031104370938530055,
        "balance": 2.986277891636746e-12,
        "n": 7708
      },
      "ratios": [
        10.110804622729185,
        10.110804622729201,
        10.110804622729216,
        10.110804622729214,
        10.110804622729221,
        10.110804622729233,
        10.110804622729235
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.5849501565331593,
      "v": 11.009250719641077,
      "first": {
        "j": 0,
        "ce": 0.5849501565331591,
        "dt": 0.7156764608978295,
        "t": 0.7156764608978295,
        "v": 11.009250719641077,
        "r": 0.5837864813316279,
        "balance": 3.4507952051399116e-12,
        "n": 1771
      },
      "ratios": [
        1.4316295173200204,
        1.4316295173200198,
        1.4316295173200202,
        1.4316295173200198,
        1.43162951732002,
        1.4316295173200202,
        1.43162951732002
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.21674396868329496,
      "v": 1.2550080472799015,
      "first": {
        "j": 0,
        "ce": 0.21674396868329499,
        "dt": 2.682237681788206,
        "t": 2.682237681788206,
        "v": 1.2550080472799015,
        "r": 0.8212309309722082,
        "balance": 2.3496760093166813e-12,
        "n": 1561
      },
      "ratios": [
        1.1403105291587756,
        1.1403105291587758,
        1.140310529158776,
        1.140310529158776,
        1.1403105291587758,
        1.1403105291587758,
        1.1403105291587758
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.7368977242382244,
      "v": 0.09623695474700684,
      "first": {
        "j": 0,
        "ce": 1.7368977242382244,
        "dt": 29.876158576150168,
        "t": 29.876158576150168,
        "v": 0.09623695474700684,
        "r": 0.16193238145943623,
        "balance": 2.9556357361570917e-12,
        "n": 3138
      },
      "ratios": [
        3.3659748350485366,
        3.3659748350485397,
        3.3659748350485392,
        3.3659748350485366,
        3.3659748350485414,
        3.365974835048541,
        3.365974835048541
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.8430736724054442,
      "v": 0.10099880937533218,
      "first": {
        "j": 0,
        "ce": 1.8430736724054442,
        "dt": 31.251101512447153,
        "t": 31.251101512447153,
        "v": 0.10099880937533218,
        "r": 0.1388884928554384,
        "balance": 2.9332092310596636e-12,
        "n": 3389
      },
      "ratios": [
        3.728686095233217,
        3.7286860952332193,
        3.7286860952332193,
        3.728686095233219,
        3.728686095233222,
        3.728686095233221,
        3.728686095233222
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.1486727642128245,
      "v": 0.0668871158067302,
      "first": {
        "j": 0,
        "ce": 2.148672764212825,
        "dt": 53.7346772450666,
        "t": 53.7346772450666,
        "v": 0.0668871158067302,
        "r": 0.08338693725281217,
        "balance": 2.9096725029376103e-12,
        "n": 4428
      },
      "ratios": [
        5.2392362804203865,
        5.239236280420389,
        5.239236280420394,
        5.2392362804204,
        5.239236280420395,
        5.2392362804204,
        5.239236280420405
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.1923418317688629,
      "v": 0.40920787375018114,
      "first": {
        "j": 0,
        "ce": 0.19234183176886296,
        "dt": 5.617730194904621,
        "t": 5.617730194904621,
        "v": 0.40920787375018114,
        "r": 0.8397053217747954,
        "balance": 2.176481217475157e-12,
        "n": 1549
      },
      "ratios": [
        1.1235232470570033,
        1.123523247057003,
        1.1235232470570031,
        1.1235232470570033,
        1.1235232470570033,
        1.1235232470570031,
        1.1235232470570031
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.9577728207455948,
      "v": 15.597202697401082,
      "first": {
        "j": 0,
        "ce": 0.9577728207455947,
        "dt": 0.658057151338714,
        "t": 0.658057151338714,
        "v": 15.597202697401082,
        "r": 0.40501260679096973,
        "balance": 3.3799629761688266e-12,
        "n": 2054
      },
      "ratios": [
        1.8267858496474663,
        1.8267858496474658,
        1.826785849647467,
        1.8267858496474672,
        1.8267858496474665,
        1.8267858496474667,
        1.8267858496474667
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.5312965174904093,
      "v": 5.064571701048487,
      "first": {
        "j": 0,
        "ce": 0.5312965174904092,
        "dt": 1.177752880257295,
        "t": 1.177752880257295,
        "v": 5.064571701048487,
        "r": 0.6140974204436418,
        "balance": 3.4061642395499803e-12,
        "n": 1737
      },
      "ratios": [
        1.384124484781829,
        1.384124484781829,
        1.3841244847818293,
        1.3841244847818288,
        1.3841244847818293,
        1.384124484781829,
        1.3841244847818295
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.3826833684230223,
      "v": 2.453673359401997,
      "first": {
        "j": 0,
        "ce": 0.3826833684230222,
        "dt": 1.8124727975295334,
        "t": 1.8124727975295334,
        "v": 2.453673359401997,
        "r": 0.7052572007046399,
        "balance": 3.1239455466902655e-12,
        "n": 1649
      },
      "ratios": [
        1.2621229019240727,
        1.2621229019240725,
        1.2621229019240725,
        1.2621229019240725,
        1.2621229019240723,
        1.2621229019240727,
        1.2621229019240725
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.2413803956238554,
      "v": 3.6827868126173864,
      "first": {
        "j": 0,
        "ce": 2.2413803956238554,
        "dt": 4.098184735843297,
        "t": 4.098184735843297,
        "v": 3.6827868126173864,
        "r": 0.06953175156813753,
        "balance": 2.915667707270586e-12,
        "n": 4887
      },
      "ratios": [
        5.913953246063818,
        5.913953246063815,
        5.913953246063824,
        5.913953246063819,
        5.9139532460638184,
        5.913953246063823,
        5.913953246063826
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 2.3123858687700705,
      "v": 9.282423264971712,
      "first": {
        "j": 0,
        "ce": 2.3123858687700705,
        "dt": 2.404431956387388,
        "t": 2.404431956387388,
        "v": 9.282423264971712,
        "r": 0.0598165376438034,
        "balance": 2.9258817590971375e-12,
        "n": 5310
      },
      "ratios": [
        6.538113956492578,
        6.538113956492586,
        6.5381139564925945,
        6.5381139564925945,
        6.538113956492595,
        6.538113956492606,
        6.538113956492609
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.039342299825512,
      "v": 4.04017812532,
      "first": {
        "j": 0,
        "ce": 1.039342299825512,
        "dt": 1.6787247947524158,
        "t": 1.6787247947524158,
        "v": 4.04017812532,
        "r": 0.37228261351438735,
        "balance": 3.3297808954557695e-12,
        "n": 2130
      },
      "ratios": [
        1.9323457246059013,
        1.9323457246059028,
        1.9323457246059017,
        1.932345724605902,
        1.9323457246059017,
        1.9323457246059024,
        1.9323457246059024
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 0.9334634831408039,
      "v": 1.414346672365626,
      "first": {
        "j": 0,
        "ce": 0.9334634831408036,
        "dt": 3.226426433984357,
        "t": 3.226426433984357,
        "v": 1.414346672365626,
        "r": 0.41516666756798626,
        "balance": 3.3957281431185038e-12,
        "n": 2033
      },
      "ratios": [
        1.7968769924619494,
        1.7968769924619505,
        1.7968769924619503,
        1.7968769924619508,
        1.796876992461951,
        1.7968769924619505,
        1.7968769924619508
      ],
      "crossings": 8
    },
    {
      "p": 6,
      "c": 1.5518527098698542,
      "v": 0.2816636987376359,
      "first": {
        "j": 0,
        "ce": 1.5518527098698547,
        "dt": 12.945000784068439,
        "t": 12.945000784068439,
        "v": 0.2816636987376359,
        "r": 0.20717963323076902,
        "balance": 3.0191404931656507e-12,
        "n": 2782
      },
      "ratios": [
        2.8560685484980852,
        2.856068548498085,
        2.856068548498085,
        2.856068548498086,
        2.856068548498085,
        2.8560685484980866,
        2.856068548498087
      ],
      "crossings": 8
    },
    {
      "p": 4,
      "c": 0.12,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.12,
        "dt": 3.1947537656331777,
        "t": 3.1947537656331777,
        "v": 1,
        "r": 0.9098118394110792,
        "balance": 2.360334150353083e-13,
        "n": 1598
      },
      "ratios": [
        1.0472156655726375,
        1.0450856737635366,
        1.0431396547738894,
        1.041354749782972,
        1.0397117378066216,
        1.038194339454815,
        1.0367886748217912
      ],
      "crossings": 8
    },
    {
      "p": 4,
      "c": 0.25,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.25,
        "dt": 3.280517343320541,
        "t": 3.280517343320541,
        "v": 1,
        "r": 0.8248958812729353,
        "balance": 7.740474927686591e-13,
        "n": 1641
      },
      "ratios": [
        1.0958799937984232,
        1.0874744703118104,
        1.0804261459904576,
        1.0744304567858325,
        1.0692677197318265,
        1.0647754624878771,
        1.0608309234092392
      ],
      "crossings": 8
    },
    {
      "p": 4,
      "c": 0.5,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.5,
        "dt": 3.45434022529189,
        "t": 3.45434022529189,
        "v": 1,
        "r": 0.6903097958725406,
        "balance": 1.4557244298885053e-12,
        "n": 1728
      },
      "ratios": [
        1.1826208354896208,
        1.1542559794427092,
        1.1335489446964169,
        1.117759333463892,
        1.105317543171294,
        1.0952588880337168,
        1.0869573955384466
      ],
      "crossings": 8
    },
    {
      "p": 8,
      "c": 0.12,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.12,
        "dt": 2.888664264717184,
        "t": 2.888664264717184,
        "v": 1,
        "r": 0.8933339628498316,
        "balance": 2.8965718712470334e-12,
        "n": 1445
      },
      "ratios": [
        1.089650710159087,
        1.0924153377823254,
        1.095356096165874,
        1.0984903903429888,
        1.1018379993964478,
        1.1054214960606448,
        1.1092667587761724
      ],
      "crossings": 8
    },
    {
      "p": 8,
      "c": 0.25,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.25,
        "dt": 3.034596438256904,
        "t": 3.034596438256904,
        "v": 1,
        "r": 0.7873346562902176,
        "balance": 4.9544812696922236e-12,
        "n": 1518
      },
      "ratios": [
        1.203678117097341,
        1.2185951276403362,
        1.2358833295664537,
        1.2561606059288926,
        1.2802814137141165,
        1.3094628193268896,
        1.3455013476377422
      ],
      "crossings": 8
    },
    {
      "p": 8,
      "c": 0.5,
      "v": 1,
      "first": {
        "j": 0,
        "ce": 0.5,
        "dt": 3.3703322708054273,
        "t": 3.3703322708054273,
        "v": 1,
        "r": 0.6082650641332702,
        "balance": 6.16795503560752e-12,
        "n": 1686
      },
      "ratios": [
        1.4967807722417132,
        1.5985129922785202,
        1.7546154464433787,
        2.027402508823236,
        2.644475706764113,
        6.0714757662789385
      ],
      "crossings": 7
    }
  ],
  "blocked": [
    {
      "c": 3.5,
      "cross": false,
      "t": 120.00199999990173,
      "x": 0.09337859531807048,
      "v": -0.00039961870412667707,
      "z": -0.49079914481511644,
      "balance": 3.476552379311215e-12,
      "n": 60001,
      "root": -0.5
    },
    {
      "c": 4,
      "cross": false,
      "t": 120.00199999990173,
      "x": 0.1118024186687268,
      "v": -0.00046583443414028247,
      "z": -0.3333327546585598,
      "balance": 3.874900400546721e-12,
      "n": 60001,
      "root": -0.3333333333333333
    },
    {
      "c": 5,
      "cross": false,
      "t": 120.00199999990173,
      "x": 0.13301826415994444,
      "v": -0.0005469972304946631,
      "z": -0.23240812075592363,
      "balance": 4.810596365700803e-12,
      "n": 60001,
      "root": -0.2324081207560018
    },
    {
      "c": 7,
      "cross": false,
      "t": 120.00199999990173,
      "x": 0.16204603692999833,
      "v": -0.000650497721691974,
      "z": -0.15287291161696273,
      "balance": 7.136735646895431e-12,
      "n": 60001,
      "root": -0.15287291161696345
    }
  ],
  "maxBalance": 1.1429679425134509e-10,
  "maxRefine": 5.894506216463924e-9,
  "maxExact": 3.546796190079249e-11,
  "n": 1785817
}
```
