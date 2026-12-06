# X104 — Identical local power spectra, continuously variable signed energy current
2026-12-06 | synthesis/exposition | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, scoped conservative chain. P1/G1 OPEN.

## Continuity and task
M104 BOARD handoff: explain signed cospectrum vs positive modal energy and separate observation window from physical clock. Prior X103 commit dfbc9abad8552a54ac1ffa689dcaa3dce3df7f94 concerned averaged mechanical barriers, not directional power identifiability. M104 already derives local work/current ledger and notes time reversal; this note strengthens the distinction with an exact continuously variable current at fixed local autospectra and total energy, including zero-current standing control, rather than duplicating mobile resource sweeps. Read AGENTS a45bff80, leading state/log/protocol/continuity, BOARD head/tail and relevant spectral hits; other archive notes and historical conversations not exhaustively retrieved. Existing M49 standing-wave mixing is distinct. CI summary 03:00:21Z PASS f40a4e5 is unrelated to this new note. Do not edit manager board, peer lanes, gates or schedules.

## Physical hypothesis and analytic result
Can frequency-resolved intensity or a set of logarithmically spaced spectral peaks by itself identify causal energy transport? Null: phase coherence distinguishes transport even when both local intensity spectra are identical.

Consider N unit masses and identical springs K=1 on a ring (scaled length, mass and time units; physical time unit sqrt(m/K)). Hamiltonian H=sum(v_j²+d_j²)/2, d_j=u_(j+1)-u_j. Discrete wave equation follows from H. Choose any nonzero, non-Nyquist mode k=2πm/N, omega=2 sin(k/2), m between 1 and N/2. Exact real solution
u_j(t)=Re[(a exp(ik(j-1/2))+b exp(-ik(j-1/2))) exp(-i omega t)],
a=cos(theta), b=i sin(theta), theta in [0,π/2].
The unit displacement amplitude is a choice of units/preparation, not an arithmetic input. Counterpropagating modes are spatially orthogonal, so total H=N omega²/2 independent of theta. At the cut between sites 0 and 1, complex stress amplitude S=2i sin(k/2)(a-b), negative average velocity amplitude Z=i omega cos(k/2)(a+b). Both |a-b|=|a+b|=1, hence both local autospectra are identical at every theta when measured over whole periods. Each local time-averaged strain and kinetic intensity is unchanged. The mean signed current J=(1/2)Re(S conjugate(Z))=omega sin(k/2)cos(k/2) cos(2theta). At theta=0 right-going; at π/2 left-going; at π/4 equal counterpropagating standing wave with zero mean current. Thus even matching both local power spectra and total energy cannot identify sign OR magnitude of transport; relative phase is indispensable. This is conventional linear wave interference, not a new fundamental law. No prime or zeta input. General finite-window inequality |Re(S conjugate(Z))| <= |S||Z|; autospectra only bound the cospectrum, do not determine it. This holds for an arbitrary physical recording window, without interpreting window duration as logarithmic time.

Independent prediction: on an elastic ring, excite both degenerate counterpropagating modes with relative quadrature phase, vary their amplitude ratio at constant summed energy, and measure stress and adjacent velocity at the marked cut over whole periods. Intensity spectra remain unchanged while current follows cos(2theta). A nonuniform finite free chain loses the exact degeneracy but time reversal provides a separate sign-ambiguity control: reverse all velocities at a measured endpoint and evolve the same equations for the same interval. Then s_R(t)=s(T-t), z_R(t)=-z(T-t). Real discrete records sampled at identical reversed times have identical per-bin autospectra and negated per-bin real cross products. This applies to mobile conservative geometries as well provided all momenta are reversed and both geometries realize the reversed trajectory. A time-odd force or dissipation would invalidate this test. No positivity of signed current follows from positivity of energy. In a mobile system additionally subtract local geometric work as in M104 before attributing exterior energy changes to transport.

## Executed receipt
JavaScript V8, 20 exact wave preparations (4 modes, 5 mixing angles), 256 samples over four periods; three free-chain controls (uniform, generic inverse-square-root power law, seeded random normalized stiffness), two velocity-Verlet step sizes, independently integrated forward/reversed trajectories (12 integrations, 9,216 steps). The random control is one seeded realization, not statistical inference. All fail-on-error assertions passed twice on same runtime. At m=7, mean current +0.6222035951, approximately zero (-7.22e-16), -0.6222035951 at angles 0, π/4, π/2 respectively. Maximum absolute ring autospectrum difference 5.88e-15; mean current prediction discrepancy 1.11e-15; relative energy deviation 9.99e-16. At dt=.01, normalized-unit (not divided by H=.5) forward integrated currents uniform .1788853, power .1554162, random .1081214; reversed signs to floating point. Maximum absolute spectral-bin reversal discrepancy 3.33e-16, auto discrepancy 4.34e-17, endpoint return residual 1.60e-15, relative energy drift 2.13e-4, absolute local ledger residual 1.12e-5, absolute current refinement difference 6.36e-6. DFT rectangular sum uses 129 samples at .08 including both endpoints; its effective duration is 10.32, not trajectory duration 10.24. Do not identify its sum with trapezoidal physical current (reported separately); endpoint weighting is a measurement convention, not a physical clock. Ring record uses 256 samples without repeated endpoint.

Limitations: deliberately prepared phase and degeneracy, fixed ideal elastic models, no autonomous mode selection, finite record, one numerical integrator, no laboratory/independent CI validation. Reversal precision of a symmetric scheme is not a separate accuracy proof. No arithmetic spectrum or broad falsification. Manager handoff: use joint force/velocity phase and local work ledger for propagating mediator experiment; do not infer direction or stability from peaks or intensity. Keep total energy, signed transport and time-window resolution distinct. No notification; previous evidence preserved.

## Replay (Node.js or V8)
~~~javascript
function experiment(){
const N=32, pi=Math.PI;
function dft(x){const n=x.length;return Array.from({length:n},(_,k)=>{let r=0,i=0;for(let j=0;j<n;j++){let a=2*pi*j*k/n;r+=x[j]*Math.cos(a);i-=x[j]*Math.sin(a)}return [r,i]})}
function spec(s,z,h){let S=dft(s),Z=dft(z),L=s.length;return {s:S.map(([r,i])=>(r*r+i*i)/L**2),z:Z.map(([r,i])=>(r*r+i*i)/L**2),c:S.map(([r,i],k)=>h/L*(r*Z[k][0]+i*Z[k][1]))}}
const sum=x=>x.reduce((a,b)=>a+b,0),max=x=>Math.max(...x),diff=(x,y)=>max(x.map((v,i)=>Math.abs(v-y[i])));
function assert(b,msg){if(!b)throw Error(msg)}
let rows=[],err=0,auto=0,conserve=0;
for(let m of [1,3,7,13]){
 let k=2*pi*m/N,w=2*Math.sin(k/2),period=2*pi/w,L=256,h=4*period/L;
 let base=null;
 for(let theta of [0,pi/12,pi/4,pi/3,pi/2]){
 let a=Math.cos(theta),b=Math.sin(theta),s=[],z=[],ener=[];
 for(let j=0;j<L;j++){
 let t=j*h,u=[],v=[];
 for(let n=0;n<N;n++){let p=k*(n-.5)-w*t,q=-k*(n-.5)-w*t;u.push(a*Math.cos(p)-b*Math.sin(q));v.push(w*(a*Math.sin(p)+b*Math.cos(q)))}
 let d=u.map((v,i)=>u[(i+1)%N]-v);s.push(d[0]);z.push(-(v[0]+v[1])/2);ener.push(.5*(sum(v.map(x=>x*x))+sum(d.map(x=>x*x))));
 }
 let sp=spec(s,z,h),pred=w*Math.sin(k/2)*Math.cos(k/2)*Math.cos(2*theta),meas=sum(sp.c)/(L*h);
 if(!base)base=sp;auto=Math.max(auto,diff(sp.s,base.s),diff(sp.z,base.z));err=Math.max(err,Math.abs(meas-pred));conserve=Math.max(conserve,max(ener.map(e=>Math.abs(e/(N*w*w/2)-1))));
 rows.push({m,theta:theta/pi,mean:meas,pred});
 }
}
assert(auto<1e-12&&err<1e-12&&conserve<1e-12,"analytic mode identities");
let seed=10406;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const profiles={uniform:Array(N-1).fill(1),power:Array.from({length:N-1},(_,i)=>(i+1)**(-.5)),random:Array.from({length:N-1},()=>.5+rand())};
for(let b of Object.values(profiles)){let a=sum(b)/b.length;for(let i=0;i<b.length;i++)b[i]/=a}
function run(b,u0,v0,dt){
 let u=u0.slice(),v=v0.slice(),cut=11,s=[],z=[],energyerr=0,Q=0,step=0,prev=0,right0=0;
 function fields(){let d=b.map((_,i)=>u[i+1]-u[i]),ss=b.map((k,i)=>k*d[i]),f=u.map((_,i)=>(ss[i]||0)-(ss[i-1]||0)),E=v.map(x=>.5*x*x);for(let i=0;i<d.length;i++){let e=.25*ss[i]*d[i];E[i]+=e;E[i+1]+=e}return {f,E,s:ss[cut],z:-(v[cut]+v[cut+1])/2}}
 let first=fields(),E0=sum(first.E);right0=sum(first.E.slice(cut+1));prev=first.s*first.z;
 const stride=Math.round(.08/dt),steps=Math.round(10.24/dt);
 for(step=0;step<=steps;step++){
 let o=fields();energyerr=Math.max(energyerr,Math.abs(sum(o.E)/E0-1));if(step){Q+=dt*(prev+o.s*o.z)/2;prev=o.s*o.z}
 if(step%stride===0){s.push(o.s);z.push(o.z)}
 if(step===steps)return {u,v,s,z,Q,energyerr,ledger:Math.abs(sum(o.E.slice(cut+1))-right0-Q),E0};
 for(let i=0;i<N;i++){v[i]+=.5*dt*o.f[i];u[i]+=dt*v[i]}
 let f=fields().f;for(let i=0;i<N;i++)v[i]+=.5*dt*f[i];
 }
}
let ctrl=[],revErr=0,bandErr=0,autoErr=0,eErr=0,ledgerErr=0,refErr=0;
for(let [name,b] of Object.entries(profiles)){
 let last=null;
 for(let dt of [.02,.01]){
 let u0=Array(N).fill(0),v0=Array(N).fill(0);v0[7]=1;
 let f=run(b,u0,v0,dt),r=run(b,f.u,f.v.map(x=>-x),dt),F=spec(f.s,f.z,.08),R=spec(r.s,r.z,.08);
 revErr=Math.max(revErr,diff(r.u,u0),diff(r.v,v0.map(x=>-x)));
 autoErr=Math.max(autoErr,diff(F.s,R.s),diff(F.z,R.z));bandErr=Math.max(bandErr,max(F.c.map((x,i)=>Math.abs(x+R.c[i]))));eErr=Math.max(eErr,f.energyerr,r.energyerr);ledgerErr=Math.max(ledgerErr,f.ledger,r.ledger);
 if(last!==null)refErr=Math.max(refErr,Math.abs(f.Q-last));last=f.Q;
 ctrl.push({name,dt,forward:f.Q,reverse:r.Q,netDFT:sum(F.c),reverseDFT:sum(R.c)});
 }
}
assert(revErr<1e-10&&autoErr<1e-10&&bandErr<1e-10&&eErr<.002&&ledgerErr<.001&&refErr<.001,"control guards");
return {ring:{cases:rows.length,rows,auto,err,conserve},controls:{rows:ctrl,revErr,bandErr,autoErr,eErr,ledgerErr,refErr,integrations:12}};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full executed output
~~~json
{
  "ring": {
    "cases": 20,
    "rows": [
      {
        "m": 1,
        "theta": 0,
        "mean": 0.019122195469993927,
        "pred": 0.019122195469994014
      },
      {
        "m": 1,
        "theta": 0.08333333333333333,
        "mean": 0.016560307053146445,
        "pred": 0.016560307053146532
      },
      {
        "m": 1,
        "theta": 0.25,
        "mean": -2.4286128663675956e-17,
        "pred": 1.1708967737499093e-18
      },
      {
        "m": 1,
        "theta": 0.3333333333333333,
        "mean": -0.009561097734997016,
        "pred": -0.009561097734997004
      },
      {
        "m": 1,
        "theta": 0.5,
        "mean": -0.019122195469993997,
        "pred": -0.019122195469994014
      },
      {
        "m": 3,
        "theta": 0,
        "mean": 0.1612735257842812,
        "pred": 0.1612735257842816
      },
      {
        "m": 3,
        "theta": 0.08333333333333333,
        "mean": 0.13966697028707226,
        "pred": 0.13966697028707256
      },
      {
        "m": 3,
        "theta": 0.25,
        "mean": -1.8735013540549975e-16,
        "pred": 9.875155356946431e-18
      },
      {
        "m": 3,
        "theta": 0.3333333333333333,
        "mean": -0.08063676289214107,
        "pred": -0.08063676289214076
      },
      {
        "m": 3,
        "theta": 0.5,
        "mean": -0.1612735257842818,
        "pred": -0.1612735257842816
      },
      {
        "m": 7,
        "theta": 0,
        "mean": 0.6222035950943662,
        "pred": 0.6222035950943673
      },
      {
        "m": 7,
        "theta": 0.08333333333333333,
        "mean": 0.5388441196777279,
        "pred": 0.5388441196777288
      },
      {
        "m": 7,
        "theta": 0.25,
        "mean": -7.216449660063832e-16,
        "pred": 3.8098982057514634e-17
      },
      {
        "m": 7,
        "theta": 0.3333333333333333,
        "mean": -0.3111017975471845,
        "pred": -0.31110179754718353
      },
      {
        "m": 7,
        "theta": 0.5,
        "mean": -0.6222035950943678,
        "pred": -0.6222035950943673
      },
      {
        "m": 13,
        "theta": 0,
        "mean": 0.5316475653085988,
        "pred": 0.5316475653085997
      },
      {
        "m": 13,
        "theta": 0.08333333333333333,
        "mean": 0.46042029741739293,
        "pred": 0.4604202974173938
      },
      {
        "m": 13,
        "theta": 0.25,
        "mean": -8.326672684688846e-16,
        "pred": 3.2554024456483e-17
      },
      {
        "m": 13,
        "theta": 0.3333333333333333,
        "mean": -0.2658237826543006,
        "pred": -0.26582378265429973
      },
      {
        "m": 13,
        "theta": 0.5,
        "mean": -0.5316475653086008,
        "pred": -0.5316475653085997
      }
    ],
    "auto": 5.88418203051333e-15,
    "err": 1.1102230246251565e-15,
    "conserve": 9.992007221626409e-16
  },
  "controls": {
    "rows": [
      {
        "name": "uniform",
        "dt": 0.02,
        "forward": 0.17889167030216166,
        "reverse": -0.17889167030216205,
        "netDFT": 0.17893485552497693,
        "reverseDFT": -0.17893485552497645
      },
      {
        "name": "uniform",
        "dt": 0.01,
        "forward": 0.17888531778377478,
        "reverse": -0.1788853177837751,
        "netDFT": 0.17892835060317258,
        "reverseDFT": -0.17892835060317225
      },
      {
        "name": "power",
        "dt": 0.02,
        "forward": 0.15542059160838165,
        "reverse": -0.15542059160838168,
        "netDFT": 0.15542071212295022,
        "reverseDFT": -0.1554207121229499
      },
      {
        "name": "power",
        "dt": 0.01,
        "forward": 0.15541624361425238,
        "reverse": -0.15541624361425288,
        "netDFT": 0.15541632938469863,
        "reverseDFT": -0.1554163293846983
      },
      {
        "name": "random",
        "dt": 0.02,
        "forward": 0.10812145831829331,
        "reverse": -0.10812145831829349,
        "netDFT": 0.10814849807339937,
        "reverseDFT": -0.10814849807339957
      },
      {
        "name": "random",
        "dt": 0.01,
        "forward": 0.10812141326386633,
        "reverse": -0.10812141326386634,
        "netDFT": 0.10814839837313857,
        "reverseDFT": -0.10814839837313873
      }
    ],
    "revErr": 1.6020164301784435e-15,
    "bandErr": 3.3306690738754696e-16,
    "autoErr": 4.336808689942018e-17,
    "eErr": 0.0002133389340193137,
    "ledgerErr": 0.000011198847379240151,
    "refErr": 0.000006352518386876227,
    "integrations": 12
  }
}
~~~
