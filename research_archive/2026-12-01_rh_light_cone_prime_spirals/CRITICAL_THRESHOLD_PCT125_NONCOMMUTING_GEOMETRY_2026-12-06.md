# PCT125 — reciprocal noncommuting geometry and phase-controlled energy exchange
2026-12-06; Critical Threshold lane. Manager handoff. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; local numerical experiment, P1/G1 OPEN.

Preflight: root AGENTS, state/log/protocol/continuity excerpts, CI summary 47713660526 PASS (unrelated to new calculation), current BOARD M125, PCT124 e3d3377bfc349dfbd76ea5ccf8081d098059f195 and symmetry addendum dd66c90b568b25d5d9ad88dcd17b017c7229ab37 read. Distinct from M125 magnetic center mode. Prior single-site linear symmetry suppressed all backreaction; this test removes that restriction without changing initial energy or action. Full historical archive not exhaustively searched. No schedule, board, gate, workflow or Cathedral registry edits.

Hypothesis: two independently evolving, noncommuting wave geometry coordinates could select material-independent spectral ratios through genuine reciprocal exchange. H=sum_a[p_a^2/(2M_a)+K_a q_a^2/2]-2 sum_j[J+e sum_a w_aj q_a] Re(conj(psi_j)psi_j+1), i psi_dot=dH/dpsi*, qdot=p/M, pdot=-Kq+2e sum w Re. Units: action unit 1, q dimensionless, J,e,K energy, M energy*time^2. Ring N=16; J=1,K=(1.3,.9). Geometry initially at rest. psi=(1/2,exp(i theta)/sqrt(2),-1/2,0,...), unit action and H=0 for every theta/profile/mass. Exact initial force e(w_a0-w_a1)cos(theta)/sqrt(2). Theta=pi/2 is prior invariant bipartite subspace, zero force at all times. Global modulation commutes with bare Hamiltonian and gives identically zero force for these initial data in continuous dynamics. Structured staggered and sinusoidal weights have nonzero two-step commutator matrix elements w_aj*w_b,j+1 - w_bj*w_a,j+1, and do not commute with bare wave Hamiltonian. All profiles RMS-normalized, power-law and two random spatial controls; no arithmetic frequencies.

Exact finite-time prediction: q=e Q+O_T(e^3), psi=psi_free+O_T(e^2) by smooth finite-time dependence and symmetry (e,q,p)->(-e,-q,-p). Q solves M Qddot+K Q=2 sum w Re(conj(psi_free_j)psi_free_j+1), with free wave independently propagated under H0 and zero initial mechanical data. Energy and action conservation give bounds on q,p by H>= mechanical energy -2J-2|e| sum max|w_a| |q_a|. The leading force consists of differences of free ring eigenfrequencies, while the receiver also supplies sqrt(K/M). This is a finite-time response, not a stationary-spectrum theorem. Since initial total energy is zero, positive mechanical energy is balanced by negative wave energy, not an energy fraction or a creation process. Testable in reciprocal coupled resonator/mechanical networks by calibrated phase preparations at equal initial energy/action and independent mass/stiffness variation, observing wave occupation redistribution and mechanical work. No universal threshold selected.

Executed 27 local JS trajectories (full replay and raw data below). Exact harmonic and bond subflows in symmetric split; reference diagonalizes bare ring and applies midpoint piecewise-constant force. First implementation failed overly strict global null assertion: even/odd split does not preserve bare wave energy exactly for global modulation, so tiny spurious global response can appear. Revised test explicitly checks timestep convergence of global artifact separately from exact quadrature/zero-coupling nulls; no failed runs silently discarded. Number of final assertion failures 0; see rows and failures. Hann periodogram peak grid spacing 2pi/60, not a precision eigenfrequency estimator. Investigator-selected finite geometry, phase preparation, parameters, two random seeds, numerical tolerances and spectral grid. Generic power-law control is spatial modulation, not spectral power-law null; no independent CI or laboratory replay, infinite-time or size convergence. No claim of new fundamental law, no RH proof. Manager should use this as a scoped test, not a discovery; next distinguish new mechanisms rather than repeating geometry feedback sweeps if frequencies remain material dependent.

## Replay
```js
function experiment(){
 const N=16,T=60,K=[1.3,.9],J=1;
 const c=Array.from({length:N},(_,k)=>Array.from({length:N},(_,j)=>Math.cos(2*Math.PI*k*j/N)/Math.sqrt(N))),s=Array.from({length:N},(_,k)=>Array.from({length:N},(_,j)=>Math.sin(2*Math.PI*k*j/N)/Math.sqrt(N))),lam=c.map((_,k)=>-2*J*Math.cos(2*Math.PI*k/N));
 function four(r,i){return c.map((row,k)=>{let x=0,y=0;for(let j=0;j<N;j++){x+=row[j]*r[j]+s[k][j]*i[j];y+=row[j]*i[j]-s[k][j]*r[j]}return [x,y]})}
 function weights(kind){let seed=kind==='random2'?9125:125;return [0,1].map(a=>{let w=Array.from({length:N},(_,j)=>{if(kind==='global')return 1;if(kind==='structured')return a?Math.cos(2*Math.PI*j/N+.4):(-1)**j;if(kind==='power')return a?(N-j)**(-1.1):(1+j)**(-.7);seed=(Math.imul(seed,1664525)+1013904223)>>>0;return 2*seed/4294967296-1});let rms=Math.sqrt(w.reduce((v,x)=>v+x*x,0)/N);return w.map(x=>x/rms)})}
 function run(kind,theta,e,M,dt){
 const w=weights(kind),om=K.map((v,a)=>Math.sqrt(v/M[a])),steps=Math.round(T/dt),stride=Math.round(.1/dt);
 let r=new Float64Array(N),i=new Float64Array(N),q=[0,0],p=[0,0],Q=[0,0],P=[0,0];r[0]=.5;r[2]=-.5;r[1]=Math.cos(theta)/Math.sqrt(2);i[1]=Math.sin(theta)/Math.sqrt(2);
 const init=four(r,i),pop=init.map(z=>z[0]**2+z[1]**2),series=[[],[]];
 let maxH=0,maxA=0,maxE=0,maxTV=0,maxQ=0,maxRef=0,maxRefAbs=0,minHop=Infinity;
 function energy(){let me=0,n=0,h=0;for(let a=0;a<2;a++)me+=p[a]**2/(2*M[a])+K[a]*q[a]**2/2;h=me;for(let j=0;j<N;j++){let k=(j+1)%N,hop=J+e*(w[0][j]*q[0]+w[1][j]*q[1]);minHop=Math.min(minHop,hop);h-=2*hop*(r[j]*r[k]+i[j]*i[k]);n+=r[j]**2+i[j]**2}return [h,n,me]}
 function harmonic(t){for(let a=0;a<2;a++){let x=q[a],y=p[a],cc=Math.cos(om[a]*t),ss=Math.sin(om[a]*t);q[a]=cc*x+ss*y/(M[a]*om[a]);p[a]=cc*y-M[a]*om[a]*ss*x}}
 function bonds(par,t){for(let j=par;j<N;j+=2){let k=(j+1)%N,x=r[j],y=i[j],u=r[k],v=i[k],ang=(J+e*(w[0][j]*q[0]+w[1][j]*q[1]))*t,cc=Math.cos(ang),ss=Math.sin(ang);for(let a=0;a<2;a++)p[a]+=2*e*w[a][j]*(x*u+y*v)*t;r[j]=cc*x-ss*v;i[j]=cc*y+ss*u;r[k]=cc*u-ss*y;i[k]=cc*v+ss*x}}
 const fr=new Float64Array(N),fi=new Float64Array(N),ar=new Float64Array(N),ai=new Float64Array(N);
 function reference(t){for(let k=0;k<N;k++){let cc=Math.cos(lam[k]*t),ss=Math.sin(lam[k]*t),[x,y]=init[k];ar[k]=cc*x+ss*y;ai[k]=cc*y-ss*x}for(let j=0;j<N;j++){let x=0,y=0;for(let k=0;k<N;k++){x+=c[k][j]*ar[k]-s[k][j]*ai[k];y+=s[k][j]*ar[k]+c[k][j]*ai[k]}fr[j]=x;fi[j]=y}for(let a=0;a<2;a++){let f=0;for(let j=0;j<N;j++){let k=(j+1)%N;f+=2*w[a][j]*(fr[j]*fr[k]+fi[j]*fi[k])}let shift=f/K[a],x=Q[a]-shift,y=P[a],cc=Math.cos(om[a]*dt),ss=Math.sin(om[a]*dt);Q[a]=shift+cc*x+ss*y/(M[a]*om[a]);P[a]=cc*y-M[a]*om[a]*ss*x}}
 const E0=energy()[0];
 for(let step=0;step<=steps;step++){if(step%stride===0){const [h,n,me]=energy();maxH=Math.max(maxH,Math.abs(h-E0));maxA=Math.max(maxA,Math.abs(n-1));maxE=Math.max(maxE,me);let f=four(r,i);maxTV=Math.max(maxTV,.5*f.reduce((v,z,k)=>v+Math.abs(z[0]**2+z[1]**2-pop[k]),0));for(let a=0;a<2;a++){series[a].push(q[a]);maxQ=Math.max(maxQ,Math.abs(q[a]));maxRefAbs=Math.max(maxRefAbs,Math.abs(Q[a]));maxRef=Math.max(maxRef,Math.abs(q[a]-e*Q[a]))}}if(step===steps)break;harmonic(dt/2);bonds(0,dt/2);bonds(1,dt);bonds(0,dt/2);harmonic(dt/2);reference((step+.5)*dt)}
 const peak=series.map(y=>{let n=y.length-1,best=-1,bk=0,avg=y.slice(0,n).reduce((a,b)=>a+b,0)/n;for(let k=1;k<=Math.floor(4*T/(2*Math.PI));k++){let a=0,b=0;for(let j=0;j<n;j++){let angle=2*Math.PI*k*j/n,v=(y[j]-avg)*(.5-.5*Math.cos(2*Math.PI*j/n));a+=v*Math.cos(angle);b+=v*Math.sin(angle)}if(a*a+b*b>best){best=a*a+b*b;bk=k}}return best<1e-18?null:2*Math.PI*bk/T});
 return {kind,theta,e,M,dt,E0,initialForce:w.map(u=>e*(u[0]-u[1])*Math.cos(theta)/Math.sqrt(2)),maxH,maxA,maxE,maxTV,maxQ,maxRef,maxRefAbs,relativeRef:e&&maxRefAbs>1e-10?maxRef/(e*maxRefAbs):null,peak,om,minHop}
 }
 const rows=[];for(const k of ['global','structured','power','random1','random2'])for(const e of [.08,.04,.02])rows.push(run(k,0,e,[.7,1.4],.01));for(const k of ['structured','power','random1'])rows.push(run(k,Math.PI/2,.08,[.7,1.4],.01));for(const M of [[.7,1.4],[1.4,.7],[2.8,2.8]])rows.push(run('structured',0,.3,M,.01));rows.push(run('structured',0,0,[.7,1.4],.01));for(const e of [.08,.04,.02,.3])rows.push(run('structured',0,e,[.7,1.4],.005));rows.push(run('global',0,.08,[.7,1.4],.005));
 const failures=[];for(const r of rows){if(Math.abs(r.E0)>1e-12||r.maxH>.001||r.maxA>1e-10)failures.push(['conservation',r]);if((r.theta!==0||!r.e)&&r.maxE>1e-20)failures.push(['phase/zero',r]);}
 const coarse=rows[0],fine=rows[rows.length-1];if(!(fine.maxE<coarse.maxE*.12&&fine.maxE<1e-8))failures.push(['global refinement',coarse,fine]);
 return {rows,failures}
}
const res=experiment();console.log(JSON.stringify(res,null,2));if(res.failures.length)throw Error("certificate failure");
```
## Complete measured results
```json
{
  "rows": [
    {
      "kind": "global",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0,
        0
      ],
      "maxH": 0.00003521404207680601,
      "maxA": 4.884981308350689e-15,
      "maxE": 1.7845001350568493e-11,
      "maxTV": 0.000014371023259728347,
      "maxQ": 0.000004660719102877397,
      "maxRef": 0.000004660719102945888,
      "maxRefAbs": 6.244113824991651e-15,
      "relativeRef": null,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9999994127259392
    },
    {
      "kind": "global",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0,
        0
      ],
      "maxH": 0.000035214074572680054,
      "maxA": 8.770761894538737e-15,
      "maxE": 4.461243083768454e-12,
      "maxTV": 0.000014371035584130262,
      "maxQ": 0.0000023303582401550416,
      "maxRef": 0.000002330358240189287,
      "maxRefAbs": 6.244113824991651e-15,
      "relativeRef": null,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9999998531815769
    },
    {
      "kind": "global",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0,
        0
      ],
      "maxH": 0.00003521408269575518,
      "maxA": 2.3092638912203256e-14,
      "maxE": 1.115310317570015e-12,
      "maxTV": 0.000014371038665361713,
      "maxQ": 0.000001165178956107061,
      "maxRef": 0.0000011651789561241837,
      "maxRefAbs": 6.244113824991651e-15,
      "relativeRef": null,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9999999632954
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.11313708498984759,
        0.017530843304777315
      ],
      "maxH": 0.000034371461811739945,
      "maxA": 3.774758283725532e-15,
      "maxE": 0.0699457160990246,
      "maxTV": 0.08931453244095755,
      "maxQ": 0.305514283631547,
      "maxRef": 0.11702189155209422,
      "maxRefAbs": 3.665748657951573,
      "relativeRef": 0.3990381722511707,
      "peak": [
        1.5707963267948963,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9641948281716357
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.056568542494923796,
        0.008765421652388658
      ],
      "maxH": 0.00003501463726621884,
      "maxA": 5.10702591327572e-15,
      "maxE": 0.01499731393210883,
      "maxTV": 0.021379441197939813,
      "maxQ": 0.14615950857539475,
      "maxRef": 0.015708845151289844,
      "maxRefAbs": 3.665748657951573,
      "relativeRef": 0.10713258475328731,
      "peak": [
        1.5707963267948963,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9927902121814538
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.028284271247461898,
        0.004382710826194329
      ],
      "maxH": 0.000035162943004412445,
      "maxA": 7.66053886991358e-15,
      "maxE": 0.0037618780313178547,
      "maxTV": 0.00523739957443543,
      "maxQ": 0.07328845878415152,
      "maxRef": 0.0019720768204212363,
      "maxRefAbs": 3.665748657951573,
      "relativeRef": 0.026898691160174036,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9982480864255117
    },
    {
      "kind": "power",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.05746930700545185,
        -0.0006522120264674287
      ],
      "maxH": 0.00003585234167581032,
      "maxA": 8.215650382226158e-15,
      "maxE": 0.04735077606078921,
      "maxTV": 0.06589127186402484,
      "maxQ": 0.26450254574676674,
      "maxRef": 0.014295332113051562,
      "maxRefAbs": 3.3656836297532733,
      "relativeRef": 0.05309223060464652,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9311010488099413
    },
    {
      "kind": "power",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.028734653502725926,
        -0.00032610601323371436
      ],
      "maxH": 0.00003537771797356391,
      "maxA": 6.439293542825908e-15,
      "maxE": 0.0120879066999865,
      "maxTV": 0.016018698704501934,
      "maxQ": 0.13393017120451084,
      "maxRef": 0.0018229222072604911,
      "maxRefAbs": 3.3656836297532733,
      "relativeRef": 0.013540504751735408,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9822233176403509
    },
    {
      "kind": "power",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.014367326751362963,
        -0.00016305300661685718
      ],
      "maxH": 0.000035255231003072235,
      "maxA": 5.329070518200751e-15,
      "maxE": 0.0030404855155943596,
      "maxTV": 0.003968193976886756,
      "maxQ": 0.06722026051396539,
      "maxRef": 0.00023026541986399807,
      "maxRefAbs": 3.3656836297532733,
      "relativeRef": 0.0034207823015272236,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9955181143381545
    },
    {
      "kind": "random1",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.0740821198042289,
        0.1366034239572168
      ],
      "maxH": 0.000035373375808759114,
      "maxA": 3.9968028886505635e-15,
      "maxE": 0.29227393003904695,
      "maxTV": 0.18777997081296915,
      "maxQ": 0.6411572632237919,
      "maxRef": 0.05467463699619901,
      "maxRefAbs": 8.21999160483865,
      "relativeRef": 0.08314278107658757,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9063128742276746
    },
    {
      "kind": "random1",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.03704105990211445,
        0.0683017119786084
      ],
      "maxH": 0.000035255784855256836,
      "maxA": 1.4210854715202004e-14,
      "maxE": 0.08023798675918578,
      "maxTV": 0.04628931012967075,
      "maxQ": 0.332239245261489,
      "maxRef": 0.00585086453888467,
      "maxRefAbs": 8.21999160483865,
      "relativeRef": 0.01779461835289647,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9748114478237305
    },
    {
      "kind": "random1",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.018520529951057223,
        0.0341508559893042
      ],
      "maxH": 0.00003522463389324208,
      "maxA": 9.103828801926284e-15,
      "maxE": 0.019969079610067997,
      "maxTV": 0.011567055057430775,
      "maxQ": 0.16500990476542027,
      "maxRef": 0.0008675660314739209,
      "maxRefAbs": 8.21999160483865,
      "relativeRef": 0.00527717103119201,
      "peak": [
        1.3613568165555772,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9936628900431809
    },
    {
      "kind": "random2",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.041657941151413656,
        0.0456190577502941
      ],
      "maxH": 0.00003493610419676857,
      "maxA": 6.661338147750939e-15,
      "maxE": 0.2760632257270704,
      "maxTV": 0.15036171753098942,
      "maxQ": 0.5145872546720495,
      "maxRef": 0.07552544240907766,
      "maxRefAbs": 7.295213631803481,
      "relativeRef": 0.12940923703698087,
      "peak": [
        1.3613568165555772,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.8855499589127908
    },
    {
      "kind": "random2",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.020828970575706828,
        0.02280952887514705
      ],
      "maxH": 0.00003514737363281492,
      "maxA": 1.0880185641326534e-14,
      "maxE": 0.08248957944998661,
      "maxTV": 0.04213273330431888,
      "maxQ": 0.28635840041691146,
      "maxRef": 0.005450144855227768,
      "maxRefAbs": 7.295213631803481,
      "relativeRef": 0.018677125613799243,
      "peak": [
        1.3613568165555772,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9702689995185375
    },
    {
      "kind": "random2",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -0.010414485287853414,
        0.011404764437573526
      ],
      "maxH": 0.00003519757996932847,
      "maxA": 5.995204332975845e-15,
      "maxE": 0.02106748845380941,
      "maxTV": 0.010475845278424194,
      "maxQ": 0.14542252893588975,
      "maxRef": 0.00048174370017986523,
      "maxRefAbs": 7.295213631803481,
      "relativeRef": 0.0033017792520818293,
      "peak": [
        1.3613568165555772,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9925423681631476
    },
    {
      "kind": "structured",
      "theta": 1.5707963267948966,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        6.927648449883946e-18,
        1.0734545569774674e-18
      ],
      "maxH": 2.156240848791967e-21,
      "maxA": 2.530198273120732e-13,
      "maxE": 2.2572886573483088e-34,
      "maxTV": 0.0000015599377068466084,
      "maxQ": 1.795938464633544e-17,
      "maxRef": 1.1739561082203424e-15,
      "maxRefAbs": 1.4485243368734796e-14,
      "relativeRef": null,
      "peak": [
        null,
        null
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 1
    },
    {
      "kind": "power",
      "theta": 1.5707963267948966,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        3.518980143672158e-18,
        -3.9936468528937265e-20
      ],
      "maxH": 2.156240848790426e-21,
      "maxA": 2.530198273120732e-13,
      "maxE": 1.8278853500406648e-34,
      "maxTV": 0.0000015599377068466084,
      "maxQ": 1.6486022349337855e-17,
      "maxRef": 1.1680158762447964e-15,
      "maxRefAbs": 1.446738258714036e-14,
      "relativeRef": null,
      "peak": [
        null,
        null
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 1
    },
    {
      "kind": "random1",
      "theta": 1.5707963267948966,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        -4.536221544614983e-18,
        8.36454729508872e-18
      ],
      "maxH": 2.156240848791967e-21,
      "maxA": 2.530198273120732e-13,
      "maxE": 1.191441251751896e-33,
      "maxTV": 0.0000015599377068466084,
      "maxQ": 4.027379810485628e-17,
      "maxRef": 2.4468099907994782e-15,
      "maxRefAbs": 3.021708294584849e-14,
      "relativeRef": null,
      "peak": [
        null,
        null
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 1
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.3,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.42426406871192845,
        0.06574066239291493
      ],
      "maxH": 0.000035094945535052435,
      "maxA": 1.7763568394002505e-14,
      "maxE": 0.5752427386148302,
      "maxTV": 0.4204695821881065,
      "maxQ": 0.9049164315067079,
      "maxRef": 1.5143565119323554,
      "maxRefAbs": 3.665748657951573,
      "relativeRef": 1.3770325002574695,
      "peak": [
        1.2566370614359172,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.4599787317716605
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.3,
      "M": [
        1.4,
        0.7
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.42426406871192845,
        0.06574066239291493
      ],
      "maxH": 0.00003512605048833911,
      "maxA": 7.327471962526033e-15,
      "maxE": 0.07188802488581408,
      "maxTV": 0.23453745207135898,
      "maxQ": 0.36073350023259304,
      "maxRef": 0.228641707932164,
      "maxRefAbs": 0.6786478039557092,
      "relativeRef": 1.1230258493406786,
      "peak": [
        1.5707963267948963,
        0.6283185307179586
      ],
      "om": [
        0.9636241116594316,
        1.1338934190276817
      ],
      "minHop": 0.8090732446025829
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.3,
      "M": [
        2.8,
        2.8
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0.42426406871192845,
        0.06574066239291493
      ],
      "maxH": 0.00003954605461646554,
      "maxA": 9.547918011776346e-15,
      "maxE": 0.08350347008500109,
      "maxTV": 0.35744794484103576,
      "maxQ": 0.40050566780317476,
      "maxRef": 0.39506095350418713,
      "maxRefAbs": 0.5358816220716309,
      "relativeRef": 2.4573894509073724,
      "peak": [
        0.7330382858376184,
        0.5235987755982988
      ],
      "om": [
        0.681385143869247,
        0.5669467095138409
      ],
      "minHop": 0.8015885644226729
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.01,
      "E0": 0,
      "initialForce": [
        0,
        0
      ],
      "maxH": 0.00003521408540514692,
      "maxA": 2.382538610845586e-13,
      "maxE": 0,
      "maxTV": 0.000014371039698504035,
      "maxQ": 0,
      "maxRef": 0,
      "maxRefAbs": 3.665748657951573,
      "relativeRef": null,
      "peak": [
        null,
        null
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 1
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.005,
      "E0": 0,
      "initialForce": [
        0.11313708498984759,
        0.017530843304777315
      ],
      "maxH": 0.00000859285203456267,
      "maxA": 9.992007221626409e-15,
      "maxE": 0.06993004229780582,
      "maxTV": 0.08930633727927983,
      "maxQ": 0.30546856571154013,
      "maxRef": 0.11701227457102105,
      "maxRefAbs": 3.6657777437220247,
      "relativeRef": 0.39900221300723676,
      "peak": [
        1.5707963267948963,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9641975405265298
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.04,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.005,
      "E0": 0,
      "initialForce": [
        0.056568542494923796,
        0.008765421652388658
      ],
      "maxH": 0.000008753439840011867,
      "maxA": 9.325873406851315e-15,
      "maxE": 0.014994482382447464,
      "maxTV": 0.021379889841010156,
      "maxQ": 0.1461459759590968,
      "maxRef": 0.01570734622957168,
      "maxRefAbs": 3.6657777437220247,
      "relativeRef": 0.10712151232076146,
      "peak": [
        1.5707963267948963,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9927909487430285
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.02,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.005,
      "E0": 0,
      "initialForce": [
        0.028284271247461898,
        0.004382710826194329
      ],
      "maxH": 0.000008790697867725253,
      "maxA": 9.2148511043888e-15,
      "maxE": 0.0037611704128746952,
      "maxTV": 0.005237800971109558,
      "maxQ": 0.07328169960081232,
      "maxRef": 0.0019718854652233117,
      "maxRefAbs": 3.6657777437220247,
      "relativeRef": 0.026895867713206883,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9982482381865938
    },
    {
      "kind": "structured",
      "theta": 0,
      "e": 0.3,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.005,
      "E0": 0,
      "initialForce": [
        0.42426406871192845,
        0.06574066239291493
      ],
      "maxH": 0.000008773678546486474,
      "maxA": 9.103828801926284e-15,
      "maxE": 0.5752316101854291,
      "maxTV": 0.4204428238829656,
      "maxQ": 0.9049248065726156,
      "maxRef": 1.5144326874264977,
      "maxRefAbs": 3.6657777437220247,
      "relativeRef": 1.377090841563886,
      "peak": [
        1.2566370614359172,
        0.7330382858376184
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.45997524609629614
    },
    {
      "kind": "global",
      "theta": 0,
      "e": 0.08,
      "M": [
        0.7,
        1.4
      ],
      "dt": 0.005,
      "E0": 0,
      "initialForce": [
        0,
        0
      ],
      "maxH": 0.000008803478686533056,
      "maxA": 1.5210055437364645e-14,
      "maxE": 1.115153206558961e-12,
      "maxTV": 0.000003592744261704528,
      "maxQ": 0.0000011651262904154546,
      "maxRef": 0.0000011651262904840572,
      "maxRefAbs": 6.237380489979582e-15,
      "relativeRef": null,
      "peak": [
        1.5707963267948963,
        0.8377580409572781
      ],
      "om": [
        1.362770287738494,
        0.8017837257372732
      ],
      "minHop": 0.9999998531887
    }
  ],
  "failures": []
}
```
