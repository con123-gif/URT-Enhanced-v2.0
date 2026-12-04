# PCT67 — Thermal fluctuations open a coherent dark radiation channel
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for weak-port thermal prediction and finite covariance experiments. P1/G1 OPEN. No notification. Manager handoff: this file.

Preflight: root AGENTS, state, log, actual protocol/continuity files, latest CI summary PASS run 47339596999, BOARD latest M67 tail (two independent internal modes and calibrated dark-channel leakage), PCT66 commit aef62f13451286df2bdcee6e16ba4c604c87f0d7 read; searched lane and ZERO_EXCLUSION for related quartic/Duffing/Floquet, found P-Z19–21 dark-mode parametric work so do not duplicate it. Full historical archive not searched. Two attempted root protocol paths returned 404 and actual paths recovered. This is a dedicated RH physics lane; Cathedral gates/queue and schedules unchanged. This differs from PCT66's deterministic rest-release transient by examining equilibrium fluctuations and separate thermal/pump contributions to an actual outgoing energy flux. The radiation model is an independent local contact idealization, not a replay of PCT66's spatially extended Fourier footprint.

Physical hypothesis: even if a coherent internal displacement lies in an exactly dark linear combination, finite-temperature fluctuations of two independent elastic geometry coordinates give a positive leading leakage into a shared outgoing wave receiver. No arithmetic, zeta amplitudes, critical exponent or target energy inserted. Test whether stiffening alone suppresses all leakage in a broadband receiver and whether the energy source is the pump or the thermal bath.

Model: x=(x1,x2), v=xdot, positive diagonal M,C, symmetric positive K; energy E=(v^T M v+x^T K x)/2. A prepared oscillator q=A cos(w t) is maintained by an external actuator (not autonomous). A local mechanical transformer imposes the displacement y=q h^T x on a matched semi-infinite lossless string with impedance Z (outgoing flux exactly Z ydot^2 for no incident waves). Normalize length X0, pump coordinate scale Q0, time t0 and mass M0; h dimensional inverse pump displacement if q has displacement units, so y is length. Mechanical bath is classical Markovian Langevin at thermal energy T=k_B temperature, friction C and force covariance 2TC delta(t-t'). Reciprocity of the string force gives M vdot=-Kx-Cv-Z q h (q h^T v+qdot h^T x)+xi. Pump must supply P_p=Z qdot (h^T x) ydot to maintain its prescribed motion, while mean bath net input P_th=T tr(C M^-1)-<v^T C v>. Ito energy balance d<E>/dt=P_th+P_p-P_wave, where P_wave=Z<ydot^2>. No claim that a closed autonomous oscillator has the same sustained flux. This is an ideal cold outgoing receiver plus independently thermostatted geometry, a nonequilibrium setup, not a global thermal equilibrium.

At Z=0, covariance of equilibrium x is T K^-1, v is T M^-1, cross zero, regardless of positive C. For each finite SPD M,K,C, stable linear drift and its covariance depend continuously on small Z; use the unique periodic covariance at weak Z, guaranteed by continuity of stable monodromy. Leading period-averaged radiation power:
lim_{Z->0+} P_wave/Z = A^2 T/2 [ w^2 h^T K^-1 h + h^T M^-1 h ].
Leading pump contribution only the first term; leading net bath contribution is the second by stationarity and energy balance. For nonzero h,A,T both contributions positive. Deterministic displacement along d with h^T d=0 is dark but does not remove full-rank thermal fluctuations. Even with K scaled large at fixed M,h the leading coefficient has positive velocity contribution, though the pump component shrinks. Order of limits matters (Z->0 first at each finite K); ideal broadband Ohmic string and white noise have no microscopic high-frequency cutoff, so do not extrapolate this to arbitrary real stiffness. No universal half energy: factor 1/2 is just sinusoidal average, both terms vary with calibration. The result is an elementary fluctuation-dissipation prediction, not a claim of literature priority.

Numerical test: integrate exact deterministic 4x4 ensemble covariance ODE Sdot=B(t)S+SB(t)^T+D from uncoupled Gibbs covariance. RK4, 40 periods, integrate power and energy ledger over last 4, dt <= .025 or .0125. Includes baseline, three power-law stiffness controls, two stiffness scales, six seeded random SPD/material configurations, zero bath temperature, zero receiver, zero projection and three time refinements. No samples of individual stochastic trajectories; covariance is exact for this linear Gaussian model aside from integration error. No high-frequency finite bandwidth control, laboratory or independent audit. No prepared coherent dark oscillation simulation here; analytical projection null is an instantaneous condition, zeroProjection control removes entire port. All assertion-bearing computations executed in V8 JS. Not an autonomous arithmetic-generating model. Main physical discriminator: measure output spectrum and average outgoing string power while independently calibrating K,M,T,h,A,w; increase stiffness with fixed mass and measure pump work separately from thermal input. Test weak-port slope vs stiffness and temperature. A finite-band receiver may remove the velocity floor; next derive actual finite-band overlap and test it rather than claiming universality. No substantive fundamental discovery or decisive broad RH falsification.

Results: 30 integrations; maximum weak-port relative total-power discrepancy 0.0007822967447502771, pump discrepancy 0.0006773053790585237, relative ledger residual 2.3308554000508564e-9, relative time refinement discrepancy 1.5965118116412214e-11, max covariance asymmetry 0. All final assertions passed. Full receipt and exact executed code below.

```javascript
function experiment(){
 const rng=(()=>{let s=670412;return()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)})();
 const configs=[{kind:"baseline",m:[1,1.4],k:[3,.6,4],c:[.8,.9],h:[.6,-.8],omega:1.3,amp:.7,T:1}];
 for(const p of [.5,1,2])configs.push({...configs[0],kind:"power"+p,k:[3,.3,3*2**p]});
 for(const scale of [4,16])configs.push({...configs[0],kind:"stiff"+scale,k:configs[0].k.map(x=>x*scale)});
 for(let i=0;i<6;i++){let a=2+4*rng(),b=2+4*rng(),j=(rng()-.5)*Math.sqrt(a*b),theta=2*Math.PI*rng();configs.push({kind:"random"+i,m:[.7+rng(),.7+rng()],k:[a,j,b],c:[.6+rng(),.6+rng()],h:[Math.cos(theta),Math.sin(theta)],omega:.8+rng(),amp:.5+rng(),T:.5+rng()});}
 function run(cfg,Z,dt0){
 let {m,k,c,h,omega:w,amp:A,T}=cfg,[a,b,d]=k,[m0,m1]=m,[h0,h1]=h,det=a*d-b*b;
 let S=new Float64Array(16);S[0]=T*d/det;S[1]=S[4]=-T*b/det;S[5]=T*a/det;S[10]=T/m0;S[15]=T/m1;
 const Q=[2*T*c[0]/m0**2,2*T*c[1]/m1**2];
 let Hx=(d*h0*h0-2*b*h0*h1+a*h1*h1)/det,Hv=h0*h0/m0+h1*h1/m1;
 const predPump=Z*A*A*T*w*w*Hx/2,predTherm=Z*A*A*T*Hv/2,pred=predPump+predTherm;
 const B=new Float64Array(16),z=new Float64Array(16),r1=new Float64Array(16),r2=new Float64Array(16),r3=new Float64Array(16),r4=new Float64Array(16);
 function rhs(t,S,out){
  const q=A*Math.cos(w*t),p=-A*w*Math.sin(w*t);
  B.fill(0);B[2]=B[7]=1;
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){
   B[(i+2)*4+j]=-(([a,b,b,d][i*2+j])+Z*q*p*h[i]*h[j])/m[i];
   B[(i+2)*4+j+2]=-((i===j?c[i]:0)+Z*q*q*h[i]*h[j])/m[i];
  }
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   let s=0;for(let l=0;l<4;l++)s+=B[i*4+l]*S[l*4+j]+S[i*4+l]*B[j*4+l];
   out[i*4+j]=s+(i===j&&i>=2?Q[i-2]:0);
  }
 }
 function read(t,S){
  const q=A*Math.cos(w*t),p=-A*w*Math.sin(w*t);
  let x=h0*h0*S[0]+2*h0*h1*S[1]+h1*h1*S[5],v=h0*h0*S[10]+2*h0*h1*S[11]+h1*h1*S[15],xv=0;
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)xv+=h[i]*h[j]*S[i*4+j+2];
  const rad=Z*(p*p*x+2*p*q*xv+q*q*v),pump=Z*(p*p*x+p*q*xv),thermal= T*(c[0]/m0+c[1]/m1)-c[0]*S[10]-c[1]*S[15],
  energy=.5*(a*S[0]+2*b*S[1]+d*S[5]+m0*S[10]+m1*S[15]);
  return [rad,pump,thermal,energy];
 }
 let period=2*Math.PI/w,per=Math.ceil(period/dt0),dt=period/per,steps=per*40,start=per*36,sums=[0,0,0],startE=0,endE=0,maxSym=0,minDiag=Infinity;
 for(let i=0;i<steps;i++){
  let t=i*dt;if(i===start)startE=read(t,S)[3];
  let prev=i>=start?read(t,S):null;
  rhs(t,S,r1);for(let j=0;j<16;j++)z[j]=S[j]+dt*r1[j]/2;rhs(t+dt/2,z,r2);
  for(let j=0;j<16;j++)z[j]=S[j]+dt*r2[j]/2;rhs(t+dt/2,z,r3);
  for(let j=0;j<16;j++)z[j]=S[j]+dt*r3[j];rhs(t+dt,z,r4);
  for(let j=0;j<16;j++)S[j]+=dt*(r1[j]+2*r2[j]+2*r3[j]+r4[j])/6;
  if(i>=start){let cur=read(t+dt,S);for(let j=0;j<3;j++)sums[j]+=dt*(prev[j]+cur[j])/2;endE=cur[3];}
  if(i%per===0){for(let j=0;j<4;j++){minDiag=Math.min(minDiag,S[j*4+j]);for(let l=0;l<4;l++)maxSym=Math.max(maxSym,Math.abs(S[j*4+l]-S[l*4+j]));}}
 }
 const duration=4*period,[rad,pump,thermal]=sums.map(x=>x/duration),energyRate=(endE-startE)/duration;
 let balance=Math.abs(thermal+pump-rad-energyRate)/(Math.abs(rad)+1e-12);
 return {kind:cfg.kind,Z,dt,pred,predPump,predTherm,rad,pump,thermal,energyRate,balance,maxSym,minDiag,relative:pred?Math.abs(rad/pred-1):0,relativePump:predPump?Math.abs(pump/predPump-1):0};
 }
 let rows=[];
 for(const cfg of configs){for(const Z of [.01,.001])rows.push(run(cfg,Z,.025));}
 for(const cfg of [configs[0],configs[5],configs[11]])rows.push(run(cfg,.001,.0125));
 rows.push(run({...configs[0],kind:"zeroTemp",T:0},.01,.025));
 rows.push(run({...configs[0],kind:"zeroReceiver"},0,.025));
 rows.push(run({...configs[0],kind:"zeroProjection",h:[0,0]},.01,.025));
 const nonzero=rows.filter(r=>r.pred>0),fine=rows.filter(r=>r.Z===.001&&r.pred>0),refine=rows.filter(r=>r.dt<.013&&r.pred>0).map(r=>Math.abs(r.rad/rows.find(x=>x.kind===r.kind&&x.Z===r.Z&&x.dt>.013).rad-1));
 let result={configs,rows,maxRelativeWeak:Math.max(...fine.map(r=>r.relative)),maxPumpWeak:Math.max(...fine.map(r=>r.relativePump)),maxBalance:Math.max(...nonzero.map(r=>r.balance)),maxRefine:Math.max(...refine),maxSym:Math.max(...rows.map(r=>r.maxSym))};
 if(result.maxRelativeWeak>.003||result.maxPumpWeak>.003||result.maxBalance>1e-5||result.maxRefine>1e-5||result.maxSym>1e-12||rows.some(r=>r.minDiag<0)||rows.filter(r=>!r.pred).some(r=>r.rad!==0))throw Error(JSON.stringify(result));
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
```

```json
{
  "configs": [
    {
      "kind": "baseline",
      "m": [
        1,
        1.4
      ],
      "k": [
        3,
        0.6,
        4
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "power0.5",
      "m": [
        1,
        1.4
      ],
      "k": [
        3,
        0.3,
        4.242640687119286
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "power1",
      "m": [
        1,
        1.4
      ],
      "k": [
        3,
        0.3,
        6
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "power2",
      "m": [
        1,
        1.4
      ],
      "k": [
        3,
        0.3,
        12
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "stiff4",
      "m": [
        1,
        1.4
      ],
      "k": [
        12,
        2.4,
        16
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "stiff16",
      "m": [
        1,
        1.4
      ],
      "k": [
        48,
        9.6,
        64
      ],
      "c": [
        0.8,
        0.9
      ],
      "h": [
        0.6,
        -0.8
      ],
      "omega": 1.3,
      "amp": 0.7,
      "T": 1
    },
    {
      "kind": "random0",
      "m": [
        1.0608799648936837,
        1.659632631856948
      ],
      "k": [
        2.223462994210422,
        -0.09330774436076404,
        2.684709994122386
      ],
      "c": [
        1.3426096594426782,
        1.1794517965987326
      ],
      "h": [
        0.7449750347309557,
        -0.6670923456520929
      ],
      "omega": 1.0378014780115337,
      "amp": 1.2412551208399236,
      "T": 1.41608404670842
    },
    {
      "kind": "random1",
      "m": [
        1.0462344473227858,
        0.8294979329686611
      ],
      "k": [
        2.1356612220406532,
        0.77873848776881,
        2.4398891096934676
      ],
      "c": [
        1.3829426336102189,
        1.4232780222315342
      ],
      "h": [
        0.9559150777745231,
        -0.29364325989766477
      ],
      "omega": 0.8860229171812535,
      "amp": 1.0322890987154096,
      "T": 1.2481072400696576
    },
    {
      "kind": "random2",
      "m": [
        1.6932231598068028,
        0.7161453913897275
      ],
      "k": [
        3.7593796784058213,
        1.0624563368761935,
        2.40347034111619
      ],
      "c": [
        1.24367095916532,
        1.239372626785189
      ],
      "h": [
        -0.18869093688393557,
        -0.9820365218961373
      ],
      "omega": 1.7576675894204528,
      "amp": 1.3803480518981814,
      "T": 1.077153793303296
    },
    {
      "kind": "random3",
      "m": [
        1.4822094899602234,
        1.1873440137598663
      ],
      "k": [
        2.6154645662754774,
        0.45296238773451547,
        3.101451580412686
      ],
      "c": [
        1.1305716143921019,
        1.552513986034319
      ],
      "h": [
        0.8380242509933356,
        0.5456329853913333
      ],
      "omega": 1.378671747352928,
      "amp": 1.3263306051958352,
      "T": 0.6866815704852343
    },
    {
      "kind": "random4",
      "m": [
        1.3178427289705723,
        1.6045077147893607
      ],
      "k": [
        3.5087196296080947,
        0.14718800643803637,
        4.485745305195451
      ],
      "c": [
        1.5400277335662396,
        1.499282317608595
      ],
      "h": [
        -0.8406092158466532,
        -0.5416420831450184
      ],
      "omega": 0.935785419261083,
      "amp": 0.9610635270364583,
      "T": 0.5034083335194737
    },
    {
      "kind": "random5",
      "m": [
        1.0288032617419958,
        1.185319068422541
      ],
      "k": [
        3.969677899032831,
        1.3268794950820246,
        5.049159514717758
      ],
      "c": [
        1.5584340029396118,
        1.194811029965058
      ],
      "h": [
        -0.9302427660917247,
        0.3669446772117245
      ],
      "omega": 0.8657205609604717,
      "amp": 1.2528007018845528,
      "T": 1.3243723581545055
    }
  ],
  "rows": [
    {
      "kind": "baseline",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.003402086597938144,
      "predPump": 0.0014000865979381441,
      "predTherm": 0.0020019999999999994,
      "rad": 0.003392167940492373,
      "pump": 0.0013961429970061048,
      "thermal": 0.0019960249432523034,
      "energyRate": 0,
      "balance": 6.897204422823297e-11,
      "maxSym": 0,
      "minDiag": 0.2571925635018626,
      "relative": 0.0029154629549353883,
      "relativePump": 0.0028166835807491575
    },
    {
      "kind": "baseline",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.00034020865979381447,
      "predPump": 0.00014000865979381445,
      "predTherm": 0.0002002,
      "rad": 0.00034010921345909795,
      "pump": 0.00013996911744809833,
      "thermal": 0.00020014009600925682,
      "energyRate": 0,
      "balance": 5.124238650615613e-12,
      "maxSym": 0,
      "minDiag": 0.2576778800167649,
      "relative": 0.0002923098276710334,
      "relativePump": 0.0002824278567794547
    },
    {
      "kind": "power0.5",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.003225794487758102,
      "predPump": 0.0012237944877581026,
      "predTherm": 0.0020019999999999994,
      "rad": 0.0032164043813869133,
      "pump": 0.0012203563013118107,
      "thermal": 0.001996048079844065,
      "energyRate": 0,
      "balance": 7.183109386696877e-11,
      "maxSym": 0,
      "minDiag": 0.2369133301069816,
      "relative": 0.002910943771162078,
      "relativePump": 0.0028094475671240904
    },
    {
      "kind": "power0.5",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.00032257944877581027,
      "predPump": 0.00012237944877581028,
      "predTherm": 0.0002002,
      "rad": 0.0003224853028984859,
      "pump": 0.00012234497464090496,
      "thermal": 0.00020014032825540912,
      "energyRate": 0,
      "balance": 6.7344630761510825e-12,
      "maxSym": 0,
      "minDiag": 0.23733392793420033,
      "relative": 0.0002918533021296632,
      "relativePump": 0.0002816987267892923
    },
    {
      "kind": "power1",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.003011810385259631,
      "predPump": 0.0010098103852596314,
      "predTherm": 0.0020019999999999994,
      "rad": 0.0030039263615532132,
      "pump": 0.00100731757634115,
      "thermal": 0.0019966087849883963,
      "energyRate": 0,
      "balance": 7.445821836519018e-11,
      "maxSym": 0,
      "minDiag": 0.16719611396889414,
      "relative": 0.002617702543627365,
      "relativePump": 0.002468591088851335
    },
    {
      "kind": "power1",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.00030118103852596316,
      "predPump": 0.00010098103852596316,
      "predTherm": 0.0002002,
      "rad": 0.00030110202200247225,
      "pump": 0.0001009560531056437,
      "thermal": 0.00020014596889442835,
      "energyRate": 0,
      "balance": 7.971406985295154e-12,
      "maxSym": 0,
      "minDiag": 0.16747330758058152,
      "relative": 0.0002623555715115522,
      "relativePump": 0.00024742685046785784
    },
    {
      "kind": "power2",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.002754692397660818,
      "predPump": 0.0007526923976608187,
      "predTherm": 0.0020019999999999994,
      "rad": 0.00274945505719486,
      "pump": 0.0007514746428510227,
      "thermal": 0.0019979804141698754,
      "energyRate": 0,
      "balance": 6.327143729091865e-11,
      "maxSym": 0,
      "minDiag": 0.08339144164711759,
      "relative": 0.0019012433004880203,
      "relativePump": 0.0016178651645486486
    },
    {
      "kind": "power2",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.00027546923976608185,
      "predPump": 0.00007526923976608188,
      "predTherm": 0.0002002,
      "rad": 0.0002754167860576864,
      "pump": 0.00007525704308035963,
      "thermal": 0.00020015974297557282,
      "energyRate": 0,
      "balance": 6.368216960073828e-12,
      "maxSym": 0,
      "minDiag": 0.08352708574281274,
      "relative": 0.00019041584621204422,
      "relativePump": 0.0001620407720358541
    },
    {
      "kind": "stiff4",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.0023520216494845353,
      "predPump": 0.00035002164948453603,
      "predTherm": 0.0020019999999999994,
      "rad": 0.0023451696633625166,
      "pump": 0.0003490365313918454,
      "thermal": 0.0019961331317705014,
      "energyRate": 0,
      "balance": 8.535405558700827e-11,
      "maxSym": 0,
      "minDiag": 0.06430038796326595,
      "relative": 0.0029132325901508604,
      "relativePump": 0.002814449032342403
    },
    {
      "kind": "stiff4",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.0002352021649484536,
      "predPump": 0.00003500216494845361,
      "predTherm": 0.0002002,
      "rad": 0.00023513346904460537,
      "pump": 0.00003499228770749712,
      "thermal": 0.00020014118133527149,
      "energyRate": 0,
      "balance": 7.811622926814992e-12,
      "maxSym": 0,
      "minDiag": 0.06441969612674467,
      "relative": 0.0002920717326869715,
      "relativePump": 0.00028218942945490433
    },
    {
      "kind": "stiff16",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0.0020895054123711335,
      "predPump": 0.00008750541237113401,
      "predTherm": 0.0020019999999999994,
      "rad": 0.0020834252870557276,
      "pump": 0.00008725938799510272,
      "thermal": 0.001996165898949012,
      "energyRate": 3.44560090491881e-17,
      "balance": 5.3588401972083864e-11,
      "maxSym": 0,
      "minDiag": 0.016075803311025823,
      "relative": 0.002909839466989639,
      "relativePump": 0.0028115332453704234
    },
    {
      "kind": "stiff16",
      "Z": 0.001,
      "dt": 0.02491350240753206,
      "pred": 0.00020895054123711338,
      "predPump": 0.000008750541237113403,
      "predTherm": 0.0002002,
      "rad": 0.00020888958474664696,
      "pump": 0.000008748074524330182,
      "thermal": 0.00020014151022135947,
      "energyRate": -1.1485336349729367e-17,
      "balance": 4.527803377395174e-12,
      "maxSym": 0,
      "minDiag": 0.016104995045108997,
      "relative": 0.000291726884771526,
      "relativePump": 0.0002818925957127627
    },
    {
      "kind": "random0",
      "Z": 0.01,
      "dt": 0.02491490926445558,
      "pred": 0.013336499530616469,
      "predPump": 0.004704522397581472,
      "predTherm": 0.008631977133034997,
      "rad": 0.01325147315571845,
      "pump": 0.004676871234605393,
      "thermal": 0.008574601917287093,
      "energyRate": 0,
      "balance": 2.8871988842611553e-10,
      "maxSym": 0,
      "minDiag": 0.5266098092579087,
      "relative": 0.006375464169051659,
      "relativePump": 0.005877570694592493
    },
    {
      "kind": "random0",
      "Z": 0.001,
      "dt": 0.02491490926445558,
      "pred": 0.0013336499530616469,
      "predPump": 0.0004704522397581472,
      "predTherm": 0.0008631977133034996,
      "rad": 0.0013327948180564136,
      "pump": 0.00047017403601607653,
      "thermal": 0.000862620782002279,
      "energyRate": 0,
      "balance": 2.8555106754090913e-11,
      "maxSym": 0,
      "minDiag": 0.52806973835609,
      "relative": 0.0006411989917369798,
      "relativePump": 0.0005913538475524893
    },
    {
      "kind": "random1",
      "Z": 0.01,
      "dt": 0.024969886780211583,
      "pred": 0.00973173079707581,
      "predPump": 0.003232356675639888,
      "predTherm": 0.0064993741214359226,
      "rad": 0.009688488288433134,
      "pump": 0.003220456143325011,
      "thermal": 0.0064680321423663725,
      "energyRate": 0,
      "balance": 2.8299043708706354e-10,
      "maxSym": 0,
      "minDiag": 0.5781879878179289,
      "relative": 0.004443455079508607,
      "relativePump": 0.003681689092222662
    },
    {
      "kind": "random1",
      "Z": 0.001,
      "dt": 0.024969886780211583,
      "pred": 0.000973173079707581,
      "predPump": 0.0003232356675639887,
      "predTherm": 0.0006499374121435922,
      "rad": 0.0009727389092917325,
      "pump": 0.0003231161492379564,
      "thermal": 0.0006496227600259965,
      "energyRate": 0,
      "balance": 2.855817178684334e-11,
      "maxSym": 0,
      "minDiag": 0.5788441961760645,
      "relative": 0.00044613894989664615,
      "relativePump": 0.00036975599547239835
    },
    {
      "kind": "random2",
      "Z": 0.01,
      "dt": 0.02499810490671517,
      "pred": 0.02733611104562267,
      "predPump": 0.013301254076816097,
      "predTherm": 0.014034856968806571,
      "rad": 0.027123809520378177,
      "pump": 0.013211852140883227,
      "thermal": 0.013911957316273274,
      "energyRate": 0,
      "balance": 2.3308554000508564e-9,
      "maxSym": 0,
      "minDiag": 0.32715626366787987,
      "relative": 0.007766339728799365,
      "relativePump": 0.006721316307211733
    },
    {
      "kind": "random2",
      "Z": 0.001,
      "dt": 0.02499810490671517,
      "pred": 0.002733611104562267,
      "predPump": 0.0013301254076816098,
      "predTherm": 0.0014034856968806572,
      "rad": 0.002731472609493755,
      "pump": 0.0013292245065881646,
      "thermal": 0.001402248102276907,
      "energyRate": 0,
      "balance": 2.301627704110332e-10,
      "maxSym": 0,
      "minDiag": 0.3274025996255414,
      "relative": 0.0007822967447502771,
      "relativePump": 0.0006773053790585237
    },
    {
      "kind": "random3",
      "Z": 0.01,
      "dt": 0.024903930907987745,
      "pred": 0.008067922165619324,
      "predPump": 0.003691720943166161,
      "predTherm": 0.004376201222453162,
      "rad": 0.008012428812374225,
      "pump": 0.0036673335750629795,
      "thermal": 0.004345095234586281,
      "energyRate": 0,
      "balance": 3.400921761498284e-10,
      "maxSym": 0,
      "minDiag": 0.2267616007636506,
      "relative": 0.006878270774794748,
      "relativePump": 0.00660596195612384
    },
    {
      "kind": "random3",
      "Z": 0.001,
      "dt": 0.024903930907987745,
      "pred": 0.0008067922165619322,
      "predPump": 0.000369172094316616,
      "predTherm": 0.00043762012224531614,
      "rad": 0.0008062338908174605,
      "pump": 0.0003689266586794311,
      "thermal": 0.00043730723211090434,
      "energyRate": 0,
      "balance": 3.364422201500553e-11,
      "maxSym": 0,
      "minDiag": 0.22711271318132442,
      "relative": 0.0006920316445923058,
      "relativePump": 0.000664827165875681
    },
    {
      "kind": "random4",
      "Z": 0.01,
      "dt": 0.024960386982880414,
      "pred": 0.002198203708352438,
      "predPump": 0.0005265393773034817,
      "predTherm": 0.0016716643310489565,
      "rad": 0.002190780666176674,
      "pump": 0.0005249709408283395,
      "thermal": 0.0016658097250141337,
      "energyRate": 8.267546377989272e-18,
      "balance": 1.5255258338437432e-10,
      "maxSym": 0,
      "minDiag": 0.11226204479990692,
      "relative": 0.0033768672792057197,
      "relativePump": 0.0029787638736050726
    },
    {
      "kind": "random4",
      "Z": 0.001,
      "dt": 0.024960386982880414,
      "pred": 0.0002198203708352438,
      "predPump": 0.00005265393773034815,
      "predTherm": 0.00016716643310489565,
      "rad": 0.00021974592054604692,
      "pump": 0.000052638203779340685,
      "thermal": 0.00016710771676339936,
      "energyRate": 0,
      "balance": 1.5048610745189512e-11,
      "maxSym": 0,
      "minDiag": 0.11236699524691912,
      "relative": 0.00033868694204264305,
      "relativePump": 0.0002988181261588396
    },
    {
      "kind": "random5",
      "Z": 0.01,
      "dt": 0.024940729214716725,
      "pred": 0.012397658493481345,
      "predPump": 0.00247516856120129,
      "predTherm": 0.009922489932280055,
      "rad": 0.012321672552229773,
      "pump": 0.0024624948932044826,
      "thermal": 0.00985917765309272,
      "energyRate": 0,
      "balance": 4.814743004084862e-10,
      "maxSym": 0,
      "minDiag": 0.2868903673183527,
      "relative": 0.006129055844821485,
      "relativePump": 0.005120325215611343
    },
    {
      "kind": "random5",
      "Z": 0.001,
      "dt": 0.024940729214716725,
      "pred": 0.0012397658493481347,
      "predPump": 0.00024751685612012903,
      "predTherm": 0.0009922489932280057,
      "rad": 0.0012390018494831453,
      "pump": 0.0002473893842088452,
      "thermal": 0.0009916124652154517,
      "energyRate": 0,
      "balance": 4.749655982775205e-11,
      "maxSym": 0,
      "minDiag": 0.28748741019037005,
      "relative": 0.0006162452896981696,
      "relativePump": 0.0005150029508371734
    },
    {
      "kind": "baseline",
      "Z": 0.001,
      "dt": 0.01248893919137266,
      "pred": 0.00034020865979381447,
      "predPump": 0.00014000865979381445,
      "predTherm": 0.0002002,
      "rad": 0.0003401092134579351,
      "pump": 0.00013996911744801772,
      "thermal": 0.00020014009600982064,
      "energyRate": 0,
      "balance": 2.8451167972192425e-13,
      "maxSym": 0,
      "minDiag": 0.2576782641455918,
      "relative": 0.00029230983108907704,
      "relativePump": 0.00028242785735521636
    },
    {
      "kind": "stiff16",
      "Z": 0.001,
      "dt": 0.01248893919137266,
      "pred": 0.00020895054123711338,
      "predPump": 0.000008750541237113403,
      "predTherm": 0.0002002,
      "rad": 0.00020888958474652304,
      "pump": 0.000008748074524310893,
      "thermal": 0.00020014151022218734,
      "energyRate": 2.2970672699458734e-17,
      "balance": 2.2869401183567527e-13,
      "maxSym": 0,
      "minDiag": 0.016105019073025667,
      "relative": 0.0002917268853646071,
      "relativePump": 0.0002818925979171105
    },
    {
      "kind": "random5",
      "Z": 0.001,
      "dt": 0.012491828229746243,
      "pred": 0.0012397658493481347,
      "predPump": 0.00024751685612012903,
      "predTherm": 0.0009922489932280057,
      "rad": 0.0012390018494633644,
      "pump": 0.0002473893842079664,
      "thermal": 0.0009916124652518095,
      "energyRate": 0,
      "balance": 2.8962768289252277e-12,
      "maxSym": 0,
      "minDiag": 0.28748789604687663,
      "relative": 0.0006162453056534067,
      "relativePump": 0.0005150029543876666
    },
    {
      "kind": "zeroTemp",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0,
      "predPump": 0,
      "predTherm": 0,
      "rad": 0,
      "pump": 0,
      "thermal": 0,
      "energyRate": 0,
      "balance": 0,
      "maxSym": 0,
      "minDiag": 0,
      "relative": 0,
      "relativePump": 0
    },
    {
      "kind": "zeroReceiver",
      "Z": 0,
      "dt": 0.02491350240753206,
      "pred": 0,
      "predPump": 0,
      "predTherm": 0,
      "rad": 0,
      "pump": 0,
      "thermal": 1.1102230246251622e-16,
      "energyRate": 0,
      "balance": 0.00011102230246251622,
      "maxSym": 0,
      "minDiag": 0.25773195876288657,
      "relative": 0,
      "relativePump": 0
    },
    {
      "kind": "zeroProjection",
      "Z": 0.01,
      "dt": 0.02491350240753206,
      "pred": 0,
      "predPump": 0,
      "predTherm": 0,
      "rad": 0,
      "pump": 0,
      "thermal": 1.1102230246251622e-16,
      "energyRate": 0,
      "balance": 0.00011102230246251622,
      "maxSym": 0,
      "minDiag": 0.25773195876288657,
      "relative": 0,
      "relativePump": 0
    }
  ],
  "maxRelativeWeak": 0.0007822967447502771,
  "maxPumpWeak": 0.0006773053790585237,
  "maxBalance": 2.3308554000508564e-9,
  "maxRefine": 1.5965118116412214e-11,
  "maxSym": 0
}
```
