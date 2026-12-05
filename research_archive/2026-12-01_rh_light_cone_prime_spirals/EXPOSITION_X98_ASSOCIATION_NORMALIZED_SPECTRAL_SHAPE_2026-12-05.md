# X98 — Equal association statistics do not fix normalized wave spectral shape
2026-12-05 | Synthesis/exposition lane | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact ensemble identities and finite model test only. P1/G1 OPEN. Manager handoff, not a competing manager.

## Continuity
Read AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL and CONTINUITY_PROTOCOL; latest summary 18:36:39 UTC PASS at 708c89b (not this experiment). X97 b137d0dbe58d186d399d5191843b3d878dad5893 read. Latest BOARD M96 blob 1cd99bc54980c1139190bc85c0b7d31ac6c023ac read, directs exposition to explain identical crossing intensity and changed vibration RMS, distinguishing equilibrium preparation and autonomous formation. Archive listing (900 entries), SC53 radial Milne virial, PA92 and PCE83 inspected: do not repeat free field/radial virial or manager mass sweep as a new result. Extend M96 with an independent dimensionless shape observable, not another RMS-only calculation. Full historical/auxiliary archive continuity incomplete; no prior spectral fourth-moment calculation identified in inspected M96 record. No old gates, registry, workflows, board or schedules changed. 

## Physical hypothesis and prediction
Hypothesis: an autonomous energy-conserving association mechanism might determine the *shape* of an internal stationary wave spectrum even when it does not determine its absolute frequency. Test the existing M96 reciprocal Hamiltonian H=p²/(2mu)+s²/(2m)+V(x)+k(x)q²/2, V=(x²-1)²/4, k>0. Same nondimensionalization as M96 (length ell, reference energy E0 and mass M, time ell sqrt(M/E0)); theta and E are scaled energies. x is geometry, q wave coordinate. No prime or zeta inputs. Geometry is freely evolved, no prescribed switching. The assumed stationary canonical or microcanonical ensemble is a preparation, not autonomous equilibration. M96 derives occupancy/crossing flux independent of m and RMS frequency proportional to m^-1/2. Here test if a simple rescaling of frequency could recover the *same spectral shape*.

For velocity v=s/m, vdot=-kq/m and vddot=-(k' p q/mu+k v)/m. Let normalized stationary velocity spectral measure have moments Mj. Since the Hamiltonian flow preserves the ensemble, spectral theorem gives M2=<vdot²>/<v²>, M4=<vddot²>/<v²> (finite derivative moments for the smooth profiles used here). Define dimensionless K4=M4/M2²; it is invariant under a uniform frequency rescaling. For a canonical ensemble, conditional p,q,s are independent centered Gaussians of variances mu theta, theta/k, m theta. The two jerk terms have zero covariance. With averages over x density proportional to exp(-V/theta)/sqrt(k),
M2=<k>/m,
M4=<k²>/m² + theta/(mu m) <k'^2/k>,
K4=<k²>/<k>² + theta m <k'^2/k>/(mu <k>²).
Thus normalized spectral shape changes strictly with m whenever k is nonconstant on a set of positive ensemble measure. For constant k, K4=1 (single harmonic magnitude). This is not a bandwidth estimate or a claim that every line moves.

Microcanonical check (fixed total E>V(0)): put D=E-V(x), x density proportional to sqrt(D_+/k). At fixed accessible x, y=(sqrt(k)q,p/sqrt(mu),s/sqrt(m)) is uniform on sphere |y|²=2D. Conditional E[y_i²]=2D/3, E[y_i² y_j²]=4D²/15 for i!=j, odd terms vanish. Therefore
M2=<kD>/(m<D>),
M4=<k²D>/(m²<D>)+2<k'^2 D²/k>/(5 mu m<D>),
K4=<k²D><D>/<kD>² + 2m<D><k'^2 D²/k>/(5mu<kD>²).
Both shape slopes are positive under nonconstant k on the accessible region. Exact consequence: at unchanged geometric occupancy and directional crossing flux, even a rescaling of all wave frequencies cannot restore the same normalized spectrum in this model family. Falsifiable test: adjust only internal inertia (calibrate k, geometry inertia, preparation energy and V independently), measure stationary v, acceleration and jerk or sufficiently resolved spectral moments. Quadrupling m quadruples the excess K4 above its static intercept. Flat stiffness null is independent of mass. This excludes universal normalized spectral shape from stationary association statistics alone, not a universal arithmetic mechanism or RH. No laboratory claim or priority claim.

## Executed numerical test
Seeded ensemble of 3072 trajectories per configuration, common draws across masses, four stiffness profiles (flat, generic power, selected smooth trigonometric, asymmetric), three mass ratios, canonical theta=.5 and microcanonical E=1. 24 base integrations plus six half-step refinements, physical time 12, velocity Verlet; 66,355,200 individual trajectory integration steps. Independent x quadrature and inverse CDF sampling; independent second finite difference of velocity checks jerk moment, not a separate integrator. Crossing counts are diagnostics, not the acceptance test for M96. Finite sample moment fluctuations expected. Initial run incorrectly demanded flat empirical K4 equal one to 1e-8, although finite sample kinetic and potential averages differ. That assertion failed. Corrected flat control to same finite-sample 12% relative tolerance already applied to every shape prediction; no exact formula was changed. All final assertions passed. The label 'random' for fixed trigonometric profile was corrected to 'smooth'; initial conditions are randomized, profile coefficients chosen. 
Maxima and full rows follow. No independent CI, laboratory validation or rigorous sampling/discretization error bounds. No inference that dynamics generate the stationary ensemble; model choice, inertia control, profiles, energy, finite observation horizon and sampling selected by investigator. The derivative moment is not an FFT measurement. Not a substantial fundamental discovery or decisive falsification of the broad hypothesis.

## Reproduction (JavaScript, executed in sandbox)
Save as x98.js and run node x98.js.
~~~javascript
function experiment(){
 let seed=981205;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296}function norm(){return Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand())}
 const N=3072,mu=1,theta=.5,E=1,T=12,dx=.00025,ng=32001;
 const U=Array.from({length:N},rand),G=Array.from({length:3},()=>Array.from({length:N},norm));
 const kf=(x,kind)=>{if(kind==='flat')return [1,0];if(kind==='power'){let k=(1+x*x)**.6;return [k,1.2*x*k/(1+x*x)]}if(kind==='smooth'){let k=Math.exp(.23*Math.sin(x)-.31*Math.cos(2*x));return [k,k*(.23*Math.cos(x)+.62*Math.sin(2*x))]}let k=Math.exp(.7*Math.tanh(x));return [k,.7*k/(Math.cosh(x)**2)]};
 const V=x=>(x*x-1)**2/4;
 function prep(kind,micro){let cdf=new Float64Array(ng),tot=0,S=Array(5).fill(0),last=0;for(let j=0;j<ng;j++){let x=-4+j*dx,[k,kp]=kf(x,kind),D=Math.max(0,E-V(x)),w=micro?Math.sqrt(D/k):Math.exp(-V(x)/theta)/Math.sqrt(k),a=(j===0||j===ng-1)?.5:1; if(j)cdf[j]=cdf[j-1]+dx*(last+w)/2;last=w;tot+=a*w;let v=micro?[D,k*D,k*k*D,kp*kp*D*D/k,1]:[1,k,k*k,kp*kp/k,1];for(let l=0;l<5;l++)S[l]+=a*w*v[l];}S=S.map(x=>x/tot);let A=S[2]*S[0]/S[1]**2,B=(micro?2/5:theta)*S[3]*S[0]/(mu*S[1]**2),M2=S[1]/S[0];let X=U.map(u=>{let tar=u*cdf[ng-1],lo=0,hi=ng-1;while(hi-lo>1){let mid=(hi+lo)>>1;if(cdf[mid]<tar)lo=mid;else hi=mid;}return -4+dx*(lo+(tar-cdf[lo])/(cdf[hi]-cdf[lo]));});return {A,B,M2,X};}
 function run(kind,micro,m,dt,pr){
  let sums=new Float64Array(5),maxE=0,cross=0,ns=0;
  const steps=Math.round(T/dt),stride=Math.round(.08/dt);
  for(let i=0;i<N;i++){let x=pr.X[i],[k,kp]=kf(x,kind),q,p,s;
   if(micro){let scale=Math.sqrt(2*(E-V(x)))/Math.hypot(G[0][i],G[1][i],G[2][i]);q=scale*G[0][i]/Math.sqrt(k);p=scale*G[1][i]*Math.sqrt(mu);s=scale*G[2][i]*Math.sqrt(m);}
   else {q=G[0][i]*Math.sqrt(theta/k);p=G[1][i]*Math.sqrt(mu*theta);s=G[2][i]*Math.sqrt(m*theta);}
   const H=()=>p*p/(2*mu)+s*s/(2*m)+V(x)+k*q*q/2;let e0=H(),a=-x*(x*x-1)-kp*q*q/2,b=-k*q,prevV=s/m,olderV=prevV;
   for(let j=1;j<=steps;j++){p+=dt*a/2;s+=dt*b/2;let xn=x+dt*p/mu;if(x<0&&xn>=0)cross++;x=xn;q+=dt*s/m;[k,kp]=kf(x,kind);a=-x*(x*x-1)-kp*q*q/2;b=-k*q;p+=dt*a/2;s+=dt*b/2;let v=s/m;
    if(j>=2 && (j-1)%stride===0){let fd=(v-2*prevV+olderV)/(dt*dt);sums[3]+=fd*fd;sums[4]+=prevV*prevV;}
    if(j%stride===0){let acc=b/m,jerk=-(kp*(p/mu)*q+k*v)/m;sums[0]+=v*v;sums[1]+=acc*acc;sums[2]+=jerk*jerk;maxE=Math.max(maxE,Math.abs(H()-e0)/(1+e0));ns++;}
    olderV=prevV;prevV=v;
   }
  }
  let m2=sums[1]/sums[0],m4=sums[2]/sums[0],shape=m4/(m2*m2),fd4=sums[3]/sums[4],pred=pr.A+pr.B*m;
  return {kind,micro,m,dt,steps:N*steps,shape,pred,m2,m2pred:pr.M2/m,fd4rel:Math.abs(fd4/m4-1),shapeRel:Math.abs(shape/pred-1),m2rel:Math.abs(m2/(pr.M2/m)-1),maxE,crossRate:cross/(N*T),A:pr.A,B:pr.B};
 }
 let rows=[],ref=[];
 for(let micro of [false,true])for(let kind of ['flat','power','smooth','asym']){let pr=prep(kind,micro);for(let m of [.5,2,8]){let a=run(kind,micro,m,.02,pr);rows.push(a);if(m===2&&kind!=='flat'){let b=run(kind,micro,m,.01,pr);ref.push({kind,micro,shapeDiff:Math.abs(a.shape-b.shape),m2Diff:Math.abs(a.m2-b.m2),fine:b});}}}
 const all=rows.concat(ref.map(x=>x.fine));let maxima={energy:Math.max(...all.map(x=>x.maxE)),shapeRel:Math.max(...all.map(x=>x.shapeRel)),m2rel:Math.max(...all.map(x=>x.m2rel)),fd4rel:Math.max(...all.map(x=>x.fd4rel)),refShape:Math.max(...ref.map(x=>x.shapeDiff)),refM2:Math.max(...ref.map(x=>x.m2Diff)),steps:all.reduce((s,x)=>s+x.steps,0)};
 if(!(maxima.energy<.003&&maxima.shapeRel<.12&&maxima.m2rel<.09&&maxima.fd4rel<.02&&maxima.refShape<.025&&maxima.refM2<.025))throw Error(JSON.stringify({maxima,rows,ref}));
 for(let micro of [false,true])for(let kind of ['flat','power','smooth','asym']){let rr=rows.filter(x=>x.kind===kind&&x.micro===micro);if(kind==='flat'){if(Math.max(...rr.map(x=>Math.abs(x.shape-1)))>.12)throw Error('flat finite sample');}else if(!(rr[2].shape>rr[0].shape))throw Error('shape slope');}
 return {N,T,rows,ref,maxima};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
## Executed receipt
~~~json
{
  "N": 3072,
  "T": 12,
  "rows": [
    {
      "kind": "flat",
      "micro": false,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 0.9968404075925497,
      "pred": 1,
      "m2": 2.0031670994441733,
      "m2pred": 2,
      "fd4rel": 1.3322676295501878e-15,
      "shapeRel": 0.00315959240745034,
      "m2rel": 0.0015835497220866301,
      "maxE": 0.00048515274635409705,
      "crossRate": 0.06879340277777778,
      "A": 1,
      "B": 0
    },
    {
      "kind": "flat",
      "micro": false,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.0057556923490973,
      "pred": 1,
      "m2": 0.4985672587680522,
      "m2pred": 0.5,
      "fd4rel": 9.103828801926284e-15,
      "shapeRel": 0.005755692349097341,
      "m2rel": 0.002865482463895619,
      "maxE": 0.0004846179135488989,
      "crossRate": 0.06879340277777778,
      "A": 1,
      "B": 0
    },
    {
      "kind": "flat",
      "micro": false,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 0.9839138280885376,
      "pred": 1,
      "m2": 0.1260176802717914,
      "m2pred": 0.125,
      "fd4rel": 4.773959005888173e-15,
      "shapeRel": 0.016086171911462444,
      "m2rel": 0.008141442174331104,
      "maxE": 0.00048509123039195594,
      "crossRate": 0.06879340277777778,
      "A": 1,
      "B": 0
    },
    {
      "kind": "power",
      "micro": false,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.111819461286368,
      "pred": 1.1066751901500709,
      "m2": 2.816786117891525,
      "m2pred": 2.8006287703747423,
      "fd4rel": 0.00016588118700622267,
      "shapeRel": 0.004648401972036309,
      "m2rel": 0.005769185722754866,
      "maxE": 0.0004668276744562819,
      "crossRate": 0.08040364583333333,
      "A": 1.057248923034383,
      "B": 0.09885253423137617
    },
    {
      "kind": "power",
      "micro": false,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.253369638169275,
      "pred": 1.2549539914971353,
      "m2": 0.7048038178315609,
      "m2pred": 0.7001571925936856,
      "fd4rel": 0.00019505754054860436,
      "shapeRel": 0.001262479213258061,
      "m2rel": 0.00663654574576622,
      "maxE": 0.0004688675692366867,
      "crossRate": 0.07902018229166667,
      "A": 1.057248923034383,
      "B": 0.09885253423137617
    },
    {
      "kind": "power",
      "micro": false,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.8724457647706119,
      "pred": 1.8480691968853922,
      "m2": 0.17574985446919947,
      "m2pred": 0.1750392981484214,
      "fd4rel": 0.00018002604004618838,
      "shapeRel": 0.013190289587804438,
      "m2rel": 0.004059410248409279,
      "maxE": 0.0004706991943982605,
      "crossRate": 0.0798611111111111,
      "A": 1.057248923034383,
      "B": 0.09885253423137617
    },
    {
      "kind": "smooth",
      "micro": false,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.1418542491880266,
      "pred": 1.1368020660507094,
      "m2": 2.0499715176855187,
      "m2pred": 2.041885999206291,
      "fd4rel": 0.0000184317220250918,
      "shapeRel": 0.004444206505419768,
      "m2rel": 0.003959828551824307,
      "maxE": 0.0004759538544237369,
      "crossRate": 0.07915581597222222,
      "A": 1.078098015705007,
      "B": 0.11740810069140459
    },
    {
      "kind": "smooth",
      "micro": false,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.3243737639073674,
      "pred": 1.3129142170878163,
      "m2": 0.5125941338810959,
      "m2pred": 0.5104714998015728,
      "fd4rel": 0.00015839014451513034,
      "shapeRel": 0.008728328683171416,
      "m2rel": 0.004158183327273246,
      "maxE": 0.0004824432933420708,
      "crossRate": 0.0796169704861111,
      "A": 1.078098015705007,
      "B": 0.11740810069140459
    },
    {
      "kind": "smooth",
      "micro": false,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 2.0221396672409355,
      "pred": 2.0173628212362438,
      "m2": 0.1298025152784732,
      "m2pred": 0.1276178749503932,
      "fd4rel": 0.00008459363384338836,
      "shapeRel": 0.0023678665802735477,
      "m2rel": 0.017118607631800842,
      "maxE": 0.00047893247058997454,
      "crossRate": 0.07969835069444445,
      "A": 1.078098015705007,
      "B": 0.11740810069140459
    },
    {
      "kind": "asym",
      "micro": false,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.275221780569527,
      "pred": 1.2721013777887293,
      "m2": 2.0018123864632615,
      "m2pred": 2.000000000000021,
      "fd4rel": 0.00012842224697007243,
      "shapeRel": 0.0024529513412065995,
      "m2rel": 0.0009061932316203336,
      "maxE": 0.0005052675217188877,
      "crossRate": 0.06749131944444445,
      "A": 1.2261085280424426,
      "B": 0.0919856994925733
    },
    {
      "kind": "asym",
      "micro": false,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.4177187651779217,
      "pred": 1.4100799270275892,
      "m2": 0.5013591403236204,
      "m2pred": 0.5000000000000052,
      "fd4rel": 0.00005069911513377878,
      "shapeRel": 0.00541730862479195,
      "m2rel": 0.0027182806472303422,
      "maxE": 0.000500097195905438,
      "crossRate": 0.06795247395833333,
      "A": 1.2261085280424426,
      "B": 0.0919856994925733
    },
    {
      "kind": "asym",
      "micro": false,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.9627187273697893,
      "pred": 1.961994123983029,
      "m2": 0.1270245816623943,
      "m2pred": 0.1250000000000013,
      "fd4rel": 0.0003967618841719256,
      "shapeRel": 0.0003693198557033206,
      "m2rel": 0.01619665329914377,
      "maxE": 0.0005015925471903934,
      "crossRate": 0.06781684027777778,
      "A": 1.2261085280424426,
      "B": 0.0919856994925733
    },
    {
      "kind": "flat",
      "micro": true,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 0.9957292257074017,
      "pred": 1,
      "m2": 2.0042845027955556,
      "m2pred": 2,
      "fd4rel": 2.1094237467877974e-15,
      "shapeRel": 0.004270774292598256,
      "m2rel": 0.0021422513977777946,
      "maxE": 0.00021123561631969379,
      "crossRate": 0.08683268229166667,
      "A": 1,
      "B": 0
    },
    {
      "kind": "flat",
      "micro": true,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 0.9992632306971825,
      "pred": 1,
      "m2": 0.5001842941686738,
      "m2pred": 0.5,
      "fd4rel": 1.3100631690576847e-14,
      "shapeRel": 0.0007367693028175193,
      "m2rel": 0.00036858833734765284,
      "maxE": 0.0002107721042403643,
      "crossRate": 0.08683268229166667,
      "A": 1,
      "B": 0
    },
    {
      "kind": "flat",
      "micro": true,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 0.9835696153318744,
      "pred": 1,
      "m2": 0.12603972909173658,
      "m2pred": 0.125,
      "fd4rel": 1.2101430968414206e-14,
      "shapeRel": 0.01643038466812563,
      "m2rel": 0.008317832733892638,
      "maxE": 0.00021064473568438435,
      "crossRate": 0.08683268229166667,
      "A": 1,
      "B": 0
    },
    {
      "kind": "power",
      "micro": true,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.0857456538371384,
      "pred": 1.0874593839974287,
      "m2": 2.763085561836534,
      "m2pred": 2.7574382679514757,
      "fd4rel": 0.00010536137721117722,
      "shapeRel": 0.001575902682443897,
      "m2rel": 0.0020480218725815735,
      "maxE": 0.0002125701638771016,
      "crossRate": 0.10205078125,
      "A": 1.0517678626033646,
      "B": 0.07138304278812797
    },
    {
      "kind": "power",
      "micro": true,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.192173570870026,
      "pred": 1.1945339481796207,
      "m2": 0.6916961264648919,
      "m2pred": 0.6893595669878689,
      "fd4rel": 0.00014402884075259692,
      "shapeRel": 0.0019759817736378915,
      "m2rel": 0.0033894640604357207,
      "maxE": 0.0002124159004321946,
      "crossRate": 0.10199652777777778,
      "A": 1.0517678626033646,
      "B": 0.07138304278812797
    },
    {
      "kind": "power",
      "micro": true,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.6123949680786143,
      "pred": 1.6228322049083883,
      "m2": 0.17316057613748542,
      "m2pred": 0.17233989174696723,
      "fd4rel": 0.00017625124660147762,
      "shapeRel": 0.006431494764650214,
      "m2rel": 0.004762010595452448,
      "maxE": 0.00021245409192838238,
      "crossRate": 0.1015353732638889,
      "A": 1.0517678626033646,
      "B": 0.07138304278812797
    },
    {
      "kind": "smooth",
      "micro": true,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.1232394695473986,
      "pred": 1.1220557731125105,
      "m2": 2.027334322667534,
      "m2pred": 2.022374747666236,
      "fd4rel": 0.000022937766566144546,
      "shapeRel": 0.001054935470457652,
      "m2rel": 0.002452352120704271,
      "maxE": 0.00021327115884139936,
      "crossRate": 0.10064019097222222,
      "A": 1.077402614710788,
      "B": 0.08930631680344503
    },
    {
      "kind": "smooth",
      "micro": true,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.2596192641024349,
      "pred": 1.256015248317678,
      "m2": 0.5056515405483741,
      "m2pred": 0.505593686916559,
      "fd4rel": 0.00007649578733659457,
      "shapeRel": 0.002869404483412108,
      "m2rel": 0.00011442712461051663,
      "maxE": 0.00021324845361092581,
      "crossRate": 0.10139973958333333,
      "A": 1.077402614710788,
      "B": 0.08930631680344503
    },
    {
      "kind": "smooth",
      "micro": true,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.7581928068569677,
      "pred": 1.7918531491383483,
      "m2": 0.12768776969138151,
      "m2pred": 0.12639842172913976,
      "fd4rel": 0.0000545825008120282,
      "shapeRel": 0.018785212559169207,
      "m2rel": 0.01020066504473216,
      "maxE": 0.00021304419779599737,
      "crossRate": 0.1000705295138889,
      "A": 1.077402614710788,
      "B": 0.08930631680344503
    },
    {
      "kind": "asym",
      "micro": true,
      "m": 0.5,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.2522110422878714,
      "pred": 1.250770852426019,
      "m2": 2.001046935184199,
      "m2pred": 1.9999999999999984,
      "fd4rel": 0.00007251098730964856,
      "shapeRel": 0.0011514418161080453,
      "m2rel": 0.0005234675921004239,
      "maxE": 0.00021340124983371123,
      "crossRate": 0.08379448784722222,
      "A": 1.2184073276848313,
      "B": 0.06472704948237547
    },
    {
      "kind": "asym",
      "micro": true,
      "m": 2,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.3467585179911987,
      "pred": 1.3478614266495823,
      "m2": 0.4987946194684822,
      "m2pred": 0.4999999999999996,
      "fd4rel": 0.00019363612320844048,
      "shapeRel": 0.0008182656143852496,
      "m2rel": 0.0024107610630348386,
      "maxE": 0.00021342060174722732,
      "crossRate": 0.08403862847222222,
      "A": 1.2184073276848313,
      "B": 0.06472704948237547
    },
    {
      "kind": "asym",
      "micro": true,
      "m": 8,
      "dt": 0.02,
      "steps": 1843200,
      "shape": 1.7059098951861054,
      "pred": 1.736223723543835,
      "m2": 0.12675381166129693,
      "m2pred": 0.1249999999999999,
      "fd4rel": 0.00002631192931956683,
      "shapeRel": 0.017459632619150844,
      "m2rel": 0.014030493290376311,
      "maxE": 0.00021289735239649055,
      "crossRate": 0.08387586805555555,
      "A": 1.2184073276848313,
      "B": 0.06472704948237547
    }
  ],
  "ref": [
    {
      "kind": "power",
      "micro": false,
      "shapeDiff": 0.00016435758534560918,
      "m2Diff": 0.00003846472274215973,
      "fine": {
        "kind": "power",
        "micro": false,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.2535339957546205,
        "pred": 1.2549539914971353,
        "m2": 0.7047653531088187,
        "m2pred": 0.7001571925936856,
        "fd4rel": 0.00008638469110577862,
        "shapeRel": 0.001131512192587003,
        "m2rel": 0.006581608478608114,
        "maxE": 0.00011713587108855839,
        "crossRate": 0.07902018229166667,
        "A": 1.057248923034383,
        "B": 0.09885253423137617
      }
    },
    {
      "kind": "smooth",
      "micro": false,
      "shapeDiff": 0.00012586939054526347,
      "m2Diff": 0.000019565852792835514,
      "fine": {
        "kind": "smooth",
        "micro": false,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.3244996332979126,
        "pred": 1.3129142170878163,
        "m2": 0.512574568028303,
        "m2pred": 0.5104714998015728,
        "fd4rel": 0.0000013174666650961342,
        "shapeRel": 0.008824198915138526,
        "m2rel": 0.004119854345536966,
        "maxE": 0.00012054520625480461,
        "crossRate": 0.07958984375,
        "A": 1.078098015705007,
        "B": 0.11740810069140459
      }
    },
    {
      "kind": "asym",
      "micro": false,
      "shapeDiff": 0.00011293832008552052,
      "m2Diff": 0.000015127823938754226,
      "fine": {
        "kind": "asym",
        "micro": false,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.4178317034980072,
        "pred": 1.4100799270275892,
        "m2": 0.5013440124996816,
        "m2pred": 0.5000000000000052,
        "fd4rel": 0.000014616933505795515,
        "shapeRel": 0.005497402183973099,
        "m2rel": 0.002688024999352834,
        "maxE": 0.00012493156399215569,
        "crossRate": 0.06795247395833333,
        "A": 1.2261085280424426,
        "B": 0.0919856994925733
      }
    },
    {
      "kind": "power",
      "micro": true,
      "shapeDiff": 0.00015090572978126993,
      "m2Diff": 0.00003616227851233056,
      "fine": {
        "kind": "power",
        "micro": true,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.1923244765998073,
        "pred": 1.1945339481796207,
        "m2": 0.6916599641863795,
        "m2pred": 0.6893595669878689,
        "fd4rel": 0.00007779867078683278,
        "shapeRel": 0.001849651559238108,
        "m2rel": 0.003337006271722842,
        "maxE": 0.00005307839518786661,
        "crossRate": 0.10199652777777778,
        "A": 1.0517678626033646,
        "B": 0.07138304278812797
      }
    },
    {
      "kind": "smooth",
      "micro": true,
      "shapeDiff": 0.00012497453477489096,
      "m2Diff": 0.00002055259914646168,
      "fine": {
        "kind": "smooth",
        "micro": true,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.2597442386372097,
        "pred": 1.256015248317678,
        "m2": 0.5056309879492277,
        "m2pred": 0.505593686916559,
        "fd4rel": 1.0274426986978114e-7,
        "shapeRel": 0.0029689052935673033,
        "m2rel": 0.00007377669783847907,
        "maxE": 0.00005328131002546588,
        "crossRate": 0.10139973958333333,
        "A": 1.077402614710788,
        "B": 0.08930631680344503
      }
    },
    {
      "kind": "asym",
      "micro": true,
      "shapeDiff": 0.0001189026556267514,
      "m2Diff": 0.000022141871459935292,
      "fine": {
        "kind": "asym",
        "micro": true,
        "m": 2,
        "dt": 0.01,
        "steps": 3686400,
        "shape": 1.3468774206468255,
        "pred": 1.3478614266495823,
        "m2": 0.49877247759702226,
        "m2pred": 0.4999999999999996,
        "fd4rel": 0.00015426616806490934,
        "shapeRel": 0.0007300498280471412,
        "m2rel": 0.002455044805954709,
        "maxE": 0.00005333020179210113,
        "crossRate": 0.08403862847222222,
        "A": 1.2184073276848313,
        "B": 0.06472704948237547
      }
    }
  ],
  "maxima": {
    "energy": 0.0005052675217188877,
    "shapeRel": 0.018785212559169207,
    "m2rel": 0.017118607631800842,
    "fd4rel": 0.0003967618841719256,
    "refShape": 0.00016435758534560918,
    "refM2": 0.00003846472274215973,
    "steps": 66355200
  }
}
~~~
RESUME HERE: manager audit of shape identities requested via this note. Avoid further mass/profile sweeps. Distinguish the next problem (autonomous generation of stationary statistics) from stationary ensemble preparation; seek independent physical observables and nonergodic controls. No changes to specialist ownership or schedules.
