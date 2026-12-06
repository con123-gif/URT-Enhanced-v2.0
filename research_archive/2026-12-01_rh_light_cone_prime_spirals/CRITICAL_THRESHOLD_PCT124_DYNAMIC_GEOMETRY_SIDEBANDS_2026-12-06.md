# PCT124 — autonomous geometry modulation is not autonomous mode generation
2026-12-06. Critical Threshold lane; handoff to manager. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result; simulated observations only; P1/G1 OPEN.

Preflight: AGENTS.md, state/log/protocol/continuity excerpts, current BOARD M124 tail, PCT123 commit 154df15b9af90d53a23bf6d809a0d94764606b28 retrieved. PCT123 fixed geometry nonlinear self-trapping; M124 rigid body inverse-inertia shift; distinct from those and from moving-contact Doppler work. Current board manager assignments remain unchanged; no board overwrite, no schedule/gate/workflow changes. Historical archive and latest CI not exhaustively inspected.

Hypothesis: self-consistent geometric oscillation may autonomously redistribute wave occupations and select parameter-invariant spectral ratios without arithmetic data. Model: normalized action sum |psi|²=1, real mechanical coordinate q, conjugate momentum p, H=p²/(2M)+Kq²/2 -2 sum_j (1+epsilon w_j q) Re(conj(psi_j)psi_{j+1}) +g/2 sum |psi_j|^4, i dot psi = partial H/partial conj(psi), qdot=p/M, pdot=-partial H/partial q. Units: with action unit chosen, H and hopping have angular frequency units, q dimensionless, p action in those units, K energy and M energy*time². Linear coupling unbounded in q but total H bounded below for finite action by completing quadratic square. All measured hoppings positive; not a claim this holds for arbitrary initial energy. No arithmetic inputs. Initial single site, q=.8, p=0. K=1.3, epsilon=.3, 16-site periodic ring. Three independently chosen masses .55,1,2; uniform modulation, generic power-law and two seeded random spatial modulation profiles, frozen hopping and nonlinear uniform (g=3) controls. Same initial H across all linear preparations with equal q,p; nonlinear control adds g/2 and is not energy matched.

Exact result: if g=0 and w_j=1, L(q)=(1+epsilon q)L0 with fixed uniform ring L0, hence [L(q),L(q')]=0. Each Fourier occupation is conserved irrespective of mechanical feedback. Mechanical force is -Kq-epsilon <L0>, and <L0> is constant; for initial single site <L0>=0. Thus q=A cos(Omega t), Omega=sqrt(K/M), and mode a_k(t)=a_k(0) exp[-i lambda_k(t+epsilon A sin(Omega t)/Omega)]. Jacobi-Anger gives spectral lines lambda_k+n Omega, weights J_n(lambda_k epsilon A/Omega)^2. These lines are real temporal phase-modulation sidebands, not independent eigenmode populations, and spacing can be varied continuously by changing mass alone. Mechanical energy is separately constant in this preparation despite reciprocal Hamiltonian coupling. More generally shift mechanical equilibrium by -epsilon<L0>/K. Thus uniform scalar feedback cannot generate a new mode distribution, even if sidebands multiply; this is a family-specific exact obstruction, not a general no-go. In nonuniform controls, [L0,L1] need not vanish and exchange is allowed; nonlinear g also breaks mode invariants. Standard frequency modulation physics, no priority claim. Physical discriminator: independently calibrate mass and spring; spatially resolve complex field and Fourier occupations while changing mass, hold initial wave action and displacement fixed. Sideband spacing follows sqrt(K/M) and occupations do not change in global linear case. Spatially nonuniform modulation can redistribute occupations. No proof of emergent logarithmic frequencies.

Executed local JS split integrator: 24 trajectories, 12 nominal mechanical periods each, 512 samples per period with independent doubling at M=1; exact bond mixing plus reciprocal p impulse (bond Re coherence invariant), exact onsite phase, mechanical drift and spring kicks in symmetric order. Modal Fourier coefficients computed directly; sideband weights measured by demodulation at predicted offsets, compared with independently evaluated analytic phase integral at same sample times (not blind peak inference). Mechanical peak independently selected on discrete window grid, spacing Omega/12; not a high precision fit. maxTV = largest sampled total variation from initial uniform Fourier populations. maxQ = largest deviation from bare harmonic solution. err = largest complex sideband coefficient error vs uniform linear analytic reference, not expected small in nonuniform/nonlinear controls. maxH/N conservation sampled every 16 steps. All final programmed assertions passed.

Summary max absolute energy drift 0.00048428843579051417, action drift 2.3746560273707473e-12, uniform max modal TV 0.00002799705379676748, uniform max sideband coefficient error 0.001282622059091795. Nonuniform max modal TV 0.2981929675009625. Mechanical frequencies and all raw rows below. Investigator-selected parameters, finite ring and observation time, only two disorder seeds, no thermodynamic or laboratory limit; refinement at one mass only; no independent CI replay. No physical law specific to RH established. Next: investigate noncommuting independently generated multiple geometry coordinates with a physical observable distinguishing genuine autonomous redistribution from phase modulation; avoid repeating uniform sideband sweeps. Manager handoff: scoped commuting-geometry no-redistribution theorem and measured controls, no broad discovery notification.

## Complete replay (JS)
```js
function experiment(){
 const N=16, K=1.3,A=.8,eps=.3, masses=[.55,1,2], periods=12;
 const profiles=['global','power','random1','random2','frozen','nonlinear'];
 const rows=[];
 function weights(kind){let seed=kind==='random2'?9021:124;return Array.from({length:N},(_,j)=>{if(kind==='power')return (1+Math.min(j,N-j)/3)**(-.7);if(kind.startsWith('random')){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return .3+.7*seed/4294967296}return 1})}
 function run(kind,M,S){
 const O=Math.sqrt(K/M),T=periods*2*Math.PI/O,dt=T/(periods*S),steps=periods*S;
 const w=weights(kind),e=kind==='frozen'?0:eps,g=kind==='nonlinear'?3:0;
 let q=A,p=0, re=new Float64Array(N),im=new Float64Array(N);re[0]=1;
 const cs=Array.from({length:N},(_,k)=>Array.from({length:N},(_,j)=>Math.cos(2*Math.PI*k*j/N)/Math.sqrt(N)));
 const sn=Array.from({length:N},(_,k)=>Array.from({length:N},(_,j)=>Math.sin(2*Math.PI*k*j/N)/Math.sqrt(N)));
 function mode(k){let x=0,y=0;for(let j=0;j<N;j++){x+=cs[k][j]*re[j]+sn[k][j]*im[j];y+=cs[k][j]*im[j]-sn[k][j]*re[j]}return [x,y]}
 function en(){let h=p*p/(2*M)+K*q*q/2,n=0;for(let j=0;j<N;j++){const k=(j+1)%N,d=re[j]**2+im[j]**2;n+=d;h+=g*d*d/2-2*(1+e*w[j]*q)*(re[j]*re[k]+im[j]*im[k])}return [h,n]}
 function phase(t){if(!g)return;for(let j=0;j<N;j++){const a=-g*(re[j]**2+im[j]**2)*t,c=Math.cos(a),s=Math.sin(a),x=re[j],y=im[j];re[j]=c*x-s*y;im[j]=s*x+c*y}}
 function bonds(par,t){for(let j=par;j<N;j+=2){const k=(j+1)%N,x=re[j],y=im[j],u=re[k],v=im[k],a=(1+e*w[j]*q)*t,c=Math.cos(a),s=Math.sin(a);p+=2*e*w[j]*(x*u+y*v)*t;re[j]=c*x-s*v;im[j]=c*y+s*u;re[k]=c*u-s*y;im[k]=c*v+s*x}}
 const E0=en()[0],lambda=-2*Math.cos(2*Math.PI*2/N),beta=lambda*e*A/O;
 let maxH=0,maxN=0,maxTV=0,maxQ=0,maxPhase=0,minJ=Infinity,qr=0;
 const harmonics=Array.from({length:9},(_,j)=>j-4),F=harmonics.map(()=>[0,0]),ref=harmonics.map(()=>[0,0]);
 const qSignal=[];
 for(let i=0;i<=steps;i++){
 const t=i*dt;
 if(i<steps){const [x,y]=mode(2),a=lambda*t;const u=Math.sqrt(N)*(x*Math.cos(a)-y*Math.sin(a)),v=Math.sqrt(N)*(x*Math.sin(a)+y*Math.cos(a));const exact=-beta*Math.sin(O*t);maxPhase=Math.max(maxPhase,Math.hypot(u-Math.cos(exact),v-Math.sin(exact)));
 for(let j=0;j<harmonics.length;j++){const b=harmonics[j]*O*t,c=Math.cos(b),s=Math.sin(b);F[j][0]+=(u*c-v*s)/steps;F[j][1]+=(u*s+v*c)/steps;ref[j][0]+=Math.cos(exact+b)/steps;ref[j][1]+=Math.sin(exact+b)/steps}
 qSignal.push(q)}
 if(i%16===0||i===steps){const [h,n]=en();maxH=Math.max(maxH,Math.abs(h-E0));maxN=Math.max(maxN,Math.abs(n-1));let tv=0;for(let k=0;k<N;k++){const [x,y]=mode(k);tv+=Math.abs(x*x+y*y-1/N)/2}maxTV=Math.max(maxTV,tv);maxQ=Math.max(maxQ,Math.abs(q-A*Math.cos(O*t)));for(const z of w)minJ=Math.min(minJ,1+e*z*q)}
 if(i===steps)break;
 q+=dt*p/(2*M);p-=dt*K*q/2;phase(dt/2);bonds(0,dt/2);bonds(1,dt);bonds(0,dt/2);phase(dt/2);p-=dt*K*q/2;q+=dt*p/(2*M);
 }
 // independent finite-window measurement of strongest mechanical frequency near bare oscillator (grid 1/(12 periods))
 let peak=0,peakPower=-1;const mean=qSignal.reduce((a,b)=>a+b,0)/steps;
 for(let bin=1;bin<=4*periods;bin++){let x=0,y=0;for(let i=0;i<steps;i++){const v=(qSignal[i]-mean)*(.5-.5*Math.cos(2*Math.PI*i/steps)),a=2*Math.PI*bin*i/steps;x+=v*Math.cos(a);y+=v*Math.sin(a)}const z=x*x+y*y;if(z>peakPower){peakPower=z;peak=bin*2*Math.PI/T}}
 const err=Math.max(...F.map((z,j)=>Math.hypot(z[0]-ref[j][0],z[1]-ref[j][1])));
 const side=F.map(z=>z[0]**2+z[1]**2);
 if(maxH>0.003||maxN>1e-9||minJ<=0)throw Error(JSON.stringify({kind,M,S,maxH,maxN,minJ}));
 if(['global','frozen'].includes(kind)&&(maxTV>0.003||maxQ>0.003||err>0.004||peak!==O && Math.abs(peak-O)>1e-10))throw Error(JSON.stringify({kind,M,S,maxTV,maxQ,err,peak,O}));
 return {kind,M,S,O,peak,E0,maxH,maxN,maxTV,maxQ,maxPhase,minJ,err,side,refPower:ref.map(z=>z[0]**2+z[1]**2)};
 }
 for(const kind of profiles)for(const M of masses)rows.push(run(kind,M,512));
 for(const kind of profiles)rows.push(run(kind,1,1024));
 return rows;
}
console.log(JSON.stringify(experiment(),null,2));
```

## Full output
```json
[
  {
    "kind": "global",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803710236872,
    "maxN": 3.1308289294429414e-14,
    "maxTV": 0.000027774536480888734,
    "maxQ": 0.0003706155503176262,
    "maxPhase": 0.0004707798495288881,
    "minJ": 0.7600000000466351,
    "err": 0.00018251159377414867,
    "side": [
      5.1544325175023384e-11,
      5.054327542202829e-8,
      0.000036840567742416115,
      0.012037994642619789,
      0.9758501723268131,
      0.012038070976874751,
      0.00003680252071429624,
      5.0464618583952646e-8,
      2.7869296245483315e-11
    ],
    "refPower": [
      3.808094365976863e-11,
      4.994434385459963e-8,
      0.00003681578440633155,
      0.01203690213813586,
      0.9758524641900427,
      0.012036902138135845,
      0.00003681578440633138,
      4.994434385465945e-8,
      3.8080943658403075e-11
    ]
  },
  {
    "kind": "global",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.00001566280370962625,
    "maxN": 1.687538997430238e-14,
    "maxTV": 0.000014706738523894564,
    "maxQ": 0.0003706155503163295,
    "maxPhase": 0.0010470382771873787,
    "minJ": 0.7600000000466353,
    "err": 0.00045725102129703737,
    "side": [
      5.428872136376933e-10,
      3.0305798682093233e-7,
      0.00012102830987912027,
      0.02167045608869681,
      0.956415890232489,
      0.021670985701521147,
      0.00012080578650109618,
      3.021227733119958e-7,
      3.247009808696264e-10
    ],
    "refPower": [
      4.1449960301840236e-10,
      2.9869750251857934e-7,
      0.00012089773142840053,
      0.021667560309411447,
      0.9564224856935984,
      0.021667560309411478,
      0.00012089773142839977,
      2.986975025184887e-7,
      4.1449960301715627e-10
    ]
  },
  {
    "kind": "global",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803709515227,
    "maxN": 1.8762769116165146e-14,
    "maxTV": 0.00002799705379676748,
    "maxQ": 0.00037061555030546144,
    "maxPhase": 0.002796152627287384,
    "minJ": 0.7600000000466351,
    "err": 0.001282622059091795,
    "side": [
      8.20964404300088e-9,
      0.000002403397543023955,
      0.00047729870042118364,
      0.04238976864446991,
      0.9142589763371525,
      0.04239250142650457,
      0.0004759514579998804,
      0.00000239448731247515,
      5.406574974670897e-9
    ],
    "refPower": [
      6.573418957338098e-9,
      0.0000023632132648656375,
      0.0004764815656918367,
      0.042380391658202246,
      0.9142815139554349,
      0.04238039165820237,
      0.0004764815656918461,
      0.0000023632132648658302,
      6.573418957346493e-9
    ]
  },
  {
    "kind": "power",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803710236872,
    "maxN": 7.327471962526033e-15,
    "maxTV": 0.06740863410172437,
    "maxQ": 0.0003706155503176262,
    "maxPhase": 0.15525710331898177,
    "minJ": 0.7600000000466351,
    "err": 0.042783379734903676,
    "side": [
      1.007101862684531e-9,
      1.0183599786220202e-8,
      0.000006252634772701643,
      0.004483158239709298,
      0.9504784925936197,
      0.004480881577901815,
      0.000005736547651896938,
      5.6777245260543955e-8,
      2.2907707150632824e-8
    ],
    "refPower": [
      3.808094365976863e-11,
      4.994434385459963e-8,
      0.00003681578440633155,
      0.01203690213813586,
      0.9758524641900427,
      0.012036902138135845,
      0.00003681578440633138,
      4.994434385465945e-8,
      3.8080943658403075e-11
    ]
  },
  {
    "kind": "power",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.00001566280370962625,
    "maxN": 6.994405055138486e-15,
    "maxTV": 0.14367408617657804,
    "maxQ": 0.0003706155503163295,
    "maxPhase": 0.19928344774824697,
    "minJ": 0.7600000000466353,
    "err": 0.05488978108027155,
    "side": [
      1.2256739867278515e-8,
      5.3894821679461956e-9,
      0.000019343750393102972,
      0.008521623961936559,
      1.0349689996983966,
      0.008594354190508106,
      0.00001984605684898214,
      1.1737343897615619e-7,
      2.7065981787261877e-9
    ],
    "refPower": [
      4.1449960301840236e-10,
      2.9869750251857934e-7,
      0.00012089773142840053,
      0.021667560309411447,
      0.9564224856935984,
      0.021667560309411478,
      0.00012089773142839977,
      2.986975025184887e-7,
      4.1449960301715627e-10
    ]
  },
  {
    "kind": "power",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803709515227,
    "maxN": 1.9095836023552692e-14,
    "maxTV": 0.2190318886450883,
    "maxQ": 0.00037061555030546144,
    "maxPhase": 0.3438722645535592,
    "minJ": 0.7600000000466351,
    "err": 0.0797011928023793,
    "side": [
      8.503657713316195e-8,
      4.7440819414964323e-7,
      0.0000833594779724289,
      0.015938265805650387,
      0.9570805500922162,
      0.01597178372521957,
      0.00008389619582982557,
      1.1259787972617265e-7,
      3.326980760726843e-8
    ],
    "refPower": [
      6.573418957338098e-9,
      0.0000023632132648656375,
      0.0004764815656918367,
      0.042380391658202246,
      0.9142815139554349,
      0.04238039165820237,
      0.0004764815656918461,
      0.0000023632132648658302,
      6.573418957346493e-9
    ]
  },
  {
    "kind": "random1",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803710236872,
    "maxN": 5.551115123125783e-15,
    "maxTV": 0.0969773916291293,
    "maxQ": 0.0003706155503176262,
    "maxPhase": 0.22929521689007967,
    "minJ": 0.7750357910496527,
    "err": 0.07212547627535303,
    "side": [
      5.862600767703099e-10,
      4.236885406318007e-9,
      0.000005314495971591148,
      0.0041611368888099555,
      1.0624968474350103,
      0.004157607852737636,
      0.000005543547621143393,
      3.493266144454867e-8,
      2.29156457274037e-8
    ],
    "refPower": [
      3.808094365976863e-11,
      4.994434385459963e-8,
      0.00003681578440633155,
      0.01203690213813586,
      0.9758524641900427,
      0.012036902138135845,
      0.00003681578440633138,
      4.994434385465945e-8,
      3.8080943658403075e-11
    ]
  },
  {
    "kind": "random1",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.00001566280370962625,
    "maxN": 2.120525977034049e-14,
    "maxTV": 0.2332914179731005,
    "maxQ": 0.0003706155503163295,
    "maxPhase": 0.21234047750255308,
    "minJ": 0.7750357910496528,
    "err": 0.0668896891279334,
    "side": [
      3.716797440118555e-8,
      4.8334265654606904e-8,
      0.000014617747848026128,
      0.006713863105221945,
      0.911851715456458,
      0.0066101904080601145,
      0.000011231189513164986,
      2.912403956561582e-7,
      8.83926328597504e-7
    ],
    "refPower": [
      4.1449960301840236e-10,
      2.9869750251857934e-7,
      0.00012089773142840053,
      0.021667560309411447,
      0.9564224856935984,
      0.021667560309411478,
      0.00012089773142839977,
      2.986975025184887e-7,
      4.1449960301715627e-10
    ]
  },
  {
    "kind": "random1",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803709515227,
    "maxN": 6.772360450213455e-15,
    "maxTV": 0.2981929675009625,
    "maxQ": 0.00037061555030546144,
    "maxPhase": 0.36193769731371117,
    "minJ": 0.7750357910496528,
    "err": 0.10440486063659242,
    "side": [
      2.5476189458219965e-7,
      7.840955919026604e-7,
      0.0000627447826661891,
      0.011211922168579204,
      0.7484062906352843,
      0.011284348569686551,
      0.0000672941620743506,
      0.0000036704552421408555,
      2.6899340696753736e-7
    ],
    "refPower": [
      6.573418957338098e-9,
      0.0000023632132648656375,
      0.0004764815656918367,
      0.042380391658202246,
      0.9142815139554349,
      0.04238039165820237,
      0.0004764815656918461,
      0.0000023632132648658302,
      6.573418957346493e-9
    ]
  },
  {
    "kind": "random2",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803710236872,
    "maxN": 1.3100631690576847e-14,
    "maxTV": 0.20145532944981873,
    "maxQ": 0.0003706155503176262,
    "maxPhase": 0.1842322693551431,
    "minJ": 0.7803187628740769,
    "err": 0.056569212999454076,
    "side": [
      1.733828996183642e-8,
      5.2149035645815414e-8,
      0.000009499452147705383,
      0.005981177340584758,
      1.0579655362855962,
      0.005957315740284124,
      0.000008007172787398868,
      1.2352570389118996e-7,
      2.2394065225630366e-8
    ],
    "refPower": [
      3.808094365976863e-11,
      4.994434385459963e-8,
      0.00003681578440633155,
      0.01203690213813586,
      0.9758524641900427,
      0.012036902138135845,
      0.00003681578440633138,
      4.994434385465945e-8,
      3.8080943658403075e-11
    ]
  },
  {
    "kind": "random2",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.00001566280370962625,
    "maxN": 7.327471962526033e-15,
    "maxTV": 0.16570052703799457,
    "maxQ": 0.0003706155503163295,
    "maxPhase": 0.17911986185322468,
    "minJ": 0.780318762874077,
    "err": 0.05618090329284916,
    "side": [
      7.054101948887711e-8,
      5.36242601364425e-8,
      0.00001863899990311003,
      0.00854753609309969,
      0.8591355157095386,
      0.00838755638303854,
      0.000011047225467383758,
      1.6065590250881187e-7,
      2.754950212740501e-7
    ],
    "refPower": [
      4.1449960301840236e-10,
      2.9869750251857934e-7,
      0.00012089773142840053,
      0.021667560309411447,
      0.9564224856935984,
      0.021667560309411478,
      0.00012089773142839977,
      2.986975025184887e-7,
      4.1449960301715627e-10
    ]
  },
  {
    "kind": "random2",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803709515227,
    "maxN": 1.7319479184152442e-14,
    "maxTV": 0.19912675371041305,
    "maxQ": 0.00037061555030546144,
    "maxPhase": 0.19743419336851115,
    "minJ": 0.7803187628740769,
    "err": 0.0759179111959142,
    "side": [
      4.879104681423604e-8,
      2.500526067760574e-7,
      0.00008648383974795565,
      0.017281987662115833,
      0.8395671643472611,
      0.017204835514960406,
      0.00007169690118407902,
      0.0000016929213237175363,
      2.63135413191904e-7
    ],
    "refPower": [
      6.573418957338098e-9,
      0.0000023632132648656375,
      0.0004764815656918367,
      0.042380391658202246,
      0.9142815139554349,
      0.04238039165820237,
      0.0004764815656918461,
      0.0000023632132648658302,
      6.573418957346493e-9
    ]
  },
  {
    "kind": "frozen",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803710236872,
    "maxN": 2.617905892066119e-13,
    "maxTV": 0.000004735323900724453,
    "maxQ": 0.0003706155503176262,
    "maxPhase": 0.0003674319763649444,
    "minJ": 1,
    "err": 0.00017615976048808947,
    "side": [
      1.4864909578042786e-12,
      2.6432035132509644e-12,
      5.9495287297966835e-12,
      2.3815646556208285e-11,
      0.9999999761578919,
      2.399240228886582e-11,
      5.713266018860274e-12,
      2.6205135948457525e-12,
      1.478793569545742e-12
    ],
    "refPower": [
      7.247842936237387e-33,
      6.055825437479026e-33,
      4.973808279344333e-33,
      5.0775732645678974e-33,
      0.9999999999998179,
      5.0775732645678974e-33,
      4.973808279344333e-33,
      6.055825437479026e-33,
      7.247842936237387e-33
    ]
  },
  {
    "kind": "frozen",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.00001566280370962625,
    "maxN": 1.5221157667610896e-13,
    "maxTV": 0.00000872934338779982,
    "maxQ": 0.0003706155503163295,
    "maxPhase": 0.0008895307481578903,
    "minJ": 1,
    "err": 0.00043678737417649687,
    "side": [
      8.804683710663039e-12,
      1.5682963838447632e-11,
      3.5387408104818236e-11,
      1.4219453803570708e-10,
      0.9999997922828104,
      1.4621720383894282e-10,
      4.0443360119059355e-11,
      1.351425443518467e-11,
      8.309248543572085e-12
    ],
    "refPower": [
      1.758747903194924e-32,
      6.5529261403169934e-34,
      4.7696909472159017e-32,
      8.024357174028014e-33,
      0.9999999999998179,
      8.024357174028014e-33,
      4.7696909472159017e-32,
      6.5529261403169934e-34,
      1.758747903194924e-32
    ]
  },
  {
    "kind": "frozen",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 0.41600000000000004,
    "maxH": 0.000015662803709515227,
    "maxN": 1.9761969838327786e-13,
    "maxTV": 0.00001737963281871549,
    "maxQ": 0.00037061555030546144,
    "maxPhase": 0.0025493393831026935,
    "minJ": 1,
    "err": 0.0012477211366328366,
    "side": [
      7.155914049680905e-11,
      1.2723959877440394e-10,
      2.8637619066379743e-10,
      1.1460498785350318e-9,
      0.9999994181122468,
      1.1489849200033566e-9,
      2.883054554075997e-10,
      1.3061631972261308e-10,
      6.966297259288043e-11
    ],
    "refPower": [
      5.005839065474613e-33,
      7.22133130056169e-33,
      1.8685008051993497e-32,
      1.0307885565866479e-32,
      0.9999999999998179,
      1.0307885565866479e-32,
      1.8685008051993497e-32,
      7.22133130056169e-33,
      5.005839065474613e-33
    ]
  },
  {
    "kind": "nonlinear",
    "M": 0.55,
    "S": 512,
    "O": 1.5374122295716146,
    "peak": 1.5374122295716146,
    "E0": 1.916,
    "maxH": 0.0001271753274174614,
    "maxN": 1.4988010832439613e-14,
    "maxTV": 0.6364961640065926,
    "maxQ": 0.4786820019080509,
    "maxPhase": 1.7521456264990805,
    "minJ": 0.6279443135488452,
    "err": 0.9864142104620081,
    "side": [
      0.00001716658019742084,
      0.000027165968220268153,
      0.00004393901686050359,
      0.00007065782293237934,
      0.00025285123769915296,
      0.0024918563195378916,
      0.0025648926497772104,
      0.0004089051079856128,
      0.000026099040677219783
    ],
    "refPower": [
      3.808094365976863e-11,
      4.994434385459963e-8,
      0.00003681578440633155,
      0.01203690213813586,
      0.9758524641900427,
      0.012036902138135845,
      0.00003681578440633138,
      4.994434385465945e-8,
      3.8080943658403075e-11
    ]
  },
  {
    "kind": "nonlinear",
    "M": 1,
    "S": 512,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 1.916,
    "maxH": 0.00023516996972761106,
    "maxN": 1.509903313490213e-14,
    "maxTV": 0.5580132253247923,
    "maxQ": 0.622544427372738,
    "maxPhase": 1.8235314933911029,
    "minJ": 0.5785331782383436,
    "err": 1.0098457290471805,
    "side": [
      0.0000281612241389263,
      0.000058493185816654656,
      0.00016404919381292755,
      0.00040005339053115677,
      0.003524555511432191,
      0.0002272270872535905,
      0.0006409812283517881,
      0.0002503334193736233,
      0.000022434163730755444
    ],
    "refPower": [
      4.1449960301840236e-10,
      2.9869750251857934e-7,
      0.00012089773142840053,
      0.021667560309411447,
      0.9564224856935984,
      0.021667560309411478,
      0.00012089773142839977,
      2.986975025184887e-7,
      4.1449960301715627e-10
    ]
  },
  {
    "kind": "nonlinear",
    "M": 2,
    "S": 512,
    "O": 0.806225774829855,
    "peak": 0.806225774829855,
    "E0": 1.916,
    "maxH": 0.00048428843579051417,
    "maxN": 2.1094237467877974e-14,
    "maxTV": 0.6103040365153362,
    "maxQ": 0.6623791738257113,
    "maxPhase": 1.9501628933895843,
    "minJ": 0.5734679918727283,
    "err": 0.9524899150409685,
    "side": [
      0.0000057918211691808375,
      0.0000075330157075243964,
      0.00004860456525819495,
      0.00027942212082158124,
      0.00030496191902903194,
      0.009650601642427079,
      0.0003079307525996065,
      0.0000025831396135457725,
      0.0007189084248619547
    ],
    "refPower": [
      6.573418957338098e-9,
      0.0000023632132648656375,
      0.0004764815656918367,
      0.042380391658202246,
      0.9142815139554349,
      0.04238039165820237,
      0.0004764815656918461,
      0.0000023632132648658302,
      6.573418957346493e-9
    ]
  },
  {
    "kind": "global",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.000003915590358116727,
    "maxN": 1.6542323066914832e-14,
    "maxTV": 0.000003676774625208795,
    "maxQ": 0.00009265271334954318,
    "maxPhase": 0.0002617566463762176,
    "minJ": 0.7600000000029152,
    "err": 0.00011431904528169277,
    "side": [
      4.449853988515641e-10,
      2.997849624275388e-7,
      0.00012093037519351803,
      0.02166828440168431,
      0.9564208517263603,
      0.021668417234671493,
      0.00012087475605840468,
      2.995519512296858e-7,
      3.9101933241923976e-10
    ],
    "refPower": [
      4.1449960301793273e-10,
      2.9869750251841025e-7,
      0.00012089773142839836,
      0.021667560309411717,
      0.9564224856935863,
      0.021667560309411603,
      0.00012089773142839839,
      2.986975025182811e-7,
      4.1449960301797575e-10
    ]
  },
  {
    "kind": "power",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.000003915590358116727,
    "maxN": 1.8318679906315083e-14,
    "maxTV": 0.14367789389298735,
    "maxQ": 0.00009265271334954318,
    "maxPhase": 0.1990622761575084,
    "minJ": 0.7600000000029152,
    "err": 0.054896256288329524,
    "side": [
      1.2452522530251476e-8,
      5.344752741375201e-9,
      0.000019315503039937505,
      0.008520391160531722,
      1.0349738017604488,
      0.00859242556404301,
      0.00001989278665851855,
      1.1531928023157505e-7,
      2.472072463101041e-9
    ],
    "refPower": [
      4.1449960301793273e-10,
      2.9869750251841025e-7,
      0.00012089773142839836,
      0.021667560309411717,
      0.9564224856935863,
      0.021667560309411603,
      0.00012089773142839839,
      2.986975025182811e-7,
      4.1449960301797575e-10
    ]
  },
  {
    "kind": "random1",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.000003915590358116727,
    "maxN": 1.0658141036401503e-14,
    "maxTV": 0.23328619276647572,
    "maxQ": 0.00009265271334954318,
    "maxPhase": 0.21181874555023333,
    "minJ": 0.7750357910086719,
    "err": 0.06688624343013669,
    "side": [
      3.772252859742104e-8,
      4.7869049720419656e-8,
      0.000014563666108265333,
      0.006712190181385087,
      0.9118561285820985,
      0.0066091886413777385,
      0.000011246928582378979,
      2.921393999772279e-7,
      8.86223124185713e-7
    ],
    "refPower": [
      4.1449960301793273e-10,
      2.9869750251841025e-7,
      0.00012089773142839836,
      0.021667560309411717,
      0.9564224856935863,
      0.021667560309411603,
      0.00012089773142839839,
      2.986975025182811e-7,
      4.1449960301797575e-10
    ]
  },
  {
    "kind": "random2",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.000003915590358116727,
    "maxN": 1.5432100042289676e-14,
    "maxTV": 0.16570037412098856,
    "maxQ": 0.00009265271334954318,
    "maxPhase": 0.17967960997822802,
    "minJ": 0.7803187628340584,
    "err": 0.05617829372352019,
    "side": [
      7.153254709456112e-8,
      5.407527320206945e-8,
      0.00001859089925493469,
      0.008545968246964143,
      0.8591274324121017,
      0.00838652806574086,
      0.000011058172358184957,
      1.6240293525868485e-7,
      2.760210503401334e-7
    ],
    "refPower": [
      4.1449960301793273e-10,
      2.9869750251841025e-7,
      0.00012089773142839836,
      0.021667560309411717,
      0.9564224856935863,
      0.021667560309411603,
      0.00012089773142839839,
      2.986975025182811e-7,
      4.1449960301797575e-10
    ]
  },
  {
    "kind": "frozen",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 0.41600000000000004,
    "maxH": 0.000003915590358116727,
    "maxN": 2.3746560273707473e-12,
    "maxTV": 0.0000021822917337238623,
    "maxQ": 0.00009265271334954318,
    "maxPhase": 0.00022245613435476692,
    "minJ": 1,
    "err": 0.00010920423259525861,
    "side": [
      5.502909193432652e-13,
      9.802282252064352e-13,
      2.2118569254465657e-12,
      8.887670298352543e-12,
      0.9999999611752847,
      9.13639823023551e-12,
      2.52496545252418e-12,
      8.460848307679062e-13,
      5.196290147813841e-13
    ],
    "refPower": [
      2.9621150666818283e-32,
      3.754310521673352e-33,
      6.354838191207066e-33,
      1.0394865887330257e-32,
      1.0000000000003637,
      1.0394865887330257e-32,
      6.354838191207066e-33,
      3.754310521673352e-33,
      2.9621150666818283e-32
    ]
  },
  {
    "kind": "nonlinear",
    "M": 1,
    "S": 1024,
    "O": 1.140175425099138,
    "peak": 1.140175425099138,
    "E0": 1.916,
    "maxH": 0.00006049466839685991,
    "maxN": 1.7985612998927536e-14,
    "maxTV": 0.558150413804866,
    "maxQ": 0.6237355711456178,
    "maxPhase": 1.8275207552316384,
    "minJ": 0.5772698578260956,
    "err": 1.0098414321728664,
    "side": [
      0.000028136777433261407,
      0.000058253660505735534,
      0.000163177824358079,
      0.00040093105181048433,
      0.0035440485396238414,
      0.00022768042587259694,
      0.0006420595981864204,
      0.0002504878419898025,
      0.000023088648652661877
    ],
    "refPower": [
      4.1449960301793273e-10,
      2.9869750251841025e-7,
      0.00012089773142839836,
      0.021667560309411717,
      0.9564224856935863,
      0.021667560309411603,
      0.00012089773142839839,
      2.986975025182811e-7,
      4.1449960301797575e-10
    ]
  }
]
```
