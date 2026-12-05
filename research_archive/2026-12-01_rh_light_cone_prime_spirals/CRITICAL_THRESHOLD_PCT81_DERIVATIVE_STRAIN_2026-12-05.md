# PCT81 — derivative nonlinear stiffness selects strain, not wavelength
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped variational result and executed finite model. P1/G1 OPEN. M81 manager handoff; no notification.

Preflight: prior PCT80 commit 57de7d5f1bd997c7b380376f43bc733eca9f6116 retrieved. AGENTS, research state/log/protocol, continuity, CRITICAL_THRESHOLD main record and BOARD M81 tail checked. Latest Cathedral orchestrator PASS run 47472805060 at 03:42:22Z does not certify this note. Board calls for evolving contact and work balance; this extends PCT80's amplitude-only nonattainment, not manager's static scattering. Full auxiliary peer archive not checked; user RH-physics directive takes precedence over Cathedral queue. No queue/workflow/gate changes.

Hypothesis: a locally generated strain-dependent elastic stiffness, rather than amplitude-only stiffness, may select a physical wavelength through conserved angular momentum. Test a homogeneous scalar ring in a movable contact frame with rotor and bead inertia Ir=.7, Ib=.3, I=1. c=.8; angular coordinate dimensionless, mass-normalized field u, momentum p, J fixed independently (baseline 1.25), lambda positive, r integer 2 or 3. All numerical parameters investigator-selected, normalized units, not empirical constants or targets. Potential density c^2 u_x^2/2 + lambda u_x^(2r)/(2r) + alpha u^4/4, positive pin and torsion terms as PCT80. lambda has units energy/(field^2r) in this angular coordinate. No prime/zeta data or half exponent as input.

Exact fixed-charge result: choose orientation so field angular momentum is <p*(-u_x)> (PCT80 Fourier convention q=(a,b), Rq=(-b,a), -u_x coefficients m Rq). Write S=<u_x^2>, J=Ir Omega_r+Ib Omega_b+<p*(-u_x)>. Completing squares or Cauchy-Schwarz yields kinetic >= J^2/[2(I+S)], equality at both rotor speeds omega=J/(I+S), p=-omega u_x. Jensen yields strain potential >= c^2 S/2 + lambda S^r/(2r). Thus E>= F(S)=J^2/[2(I+S)]+c^2 S/2+lambda S^r/(2r), alpha>=0. F strictly convex for J>0, r>=2. S*=0 if J<=Ic; otherwise unique positive root omega^2=c^2+lambda S*^(r-1). This is an independently measurable angular-charge onset, not universal numerical threshold. Linear null lambda=0 recovers PCT80 harmonic tie. For alpha=0, periodic piecewise-linear triangular fields with slopes +/-sqrt(S*) and equal positive/negative lengths attain Jensen equality, choose mean zero and contact node u(0)=0; pin/torsion vanish. Any such profile, including u(mx)/m for arbitrary integer m, has identical energy and charge. They are H^1 and W^{1,2r} fields; in this ideal nondispersive continuum traveling at omega, the stress equals omega^2 u_x almost everywhere so the wave equation holds weakly, including at corners, and the contact comoves with the node. No assertion of smooth stability or attainability under a generic initial condition. Derivative nonlinearity can fix total mean-square strain, NOT a unique finite wavelength. For alpha>0, the same scale family gives amplitude energy proportional to m^-4, so infimum F(S*) unchanged but cannot be attained above onset (alpha term zero implies u=0). This extends PCT80 nonattainment to simultaneous positive local strain and amplitude nonlinearities. With bending energy positive, the scale family costs ~m^2 for smooth shapes (triangle not H^2), and the prior PCT80 compactness bound applies. The claim is for this specific local continuum, not all derivative/nonlocal theories.

Dynamical controls: truncated Fourier equations as PCT80 with G replaced by gradient of local strain + amplitude potential; exact angular average quadrature M>2*max(r,2)*n. Reciprocal moving bead scalar port, E'=-eta A'^2 and J'=0, local rotational invariance implies sum m(b G_a-a G_b)=0. Random/power-law dispersion controls change modal elastic frequencies, not claimed to represent homogeneous local materials. Initial sine-mode charge and speed common across dynamics, prepared state, not an emergent pattern. Computed 25 equilibrium roots, 30 Fourier trial evaluations, 24 randomized shape controls, 11 time-domain configurations. Fourier square-wave approximation is integrated in base coordinate t then scaled analytically, avoiding high-frequency quadrature aliasing. Random controls normalized to common strain. Truncated triangular shapes are trial functions, not exact finite-cutoff minimizers. No claim of actual cascade, global convergence, arithmetic spectrum or laboratory validation. Independent audit requested: signs, Jensen equality, H^1 weak traveling solution, scale family and contact reciprocity. Next: test independently calibrated competing gradient energies or nonlocality, with wavelength prediction and controls; do not repeat local scale-invariant strain sweeps. Manager should audit novelty and whether this is worth retaining; ordinary continuum mechanics, no fundamental discovery.

Replay (standalone Node/V8):
~~~javascript
function pct81(){
 const I=1,Ir=.7,Ib=.3,c=.8,J=1.25;
 const avg=a=>a.reduce((x,y)=>x+y,0)/a.length;
 function opt(J,lambda,r){if(J<=I*c)return 0;let lo=0,hi=J/c-I;for(let i=0;i<80;i++){let s=(lo+hi)/2;if(J**2/(I+s)**2>c*c+lambda*s**(r-1))lo=s;else hi=s}return (lo+hi)/2}
 function lower(J,lambda,r){let S=opt(J,lambda,r);return {S,Omega:J/(I+S),E:J**2/(2*(I+S))+c*c*S/2+lambda*S**r/(2*r)}}
 let rows=[],seed=8105;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 for(let [lambda,r] of [[0,2],[.8,2],[.8,3],[.2,2],[2,2]])for(let j of [.65,.8,.81,1.25,2]){let z=lower(j,lambda,r);if(z.S>0&&Math.abs(z.Omega*z.Omega-c*c-lambda*z.S**(r-1))>1e-12)throw Error("root");rows.push({lambda,r,J:j,...z})}
 let trials=[];for(let r of [2,3])for(let K of [1,3,9,33,129])for(let m of [1,4,16]){
  let {S,E,Omega}=lower(J,.8,r),M=16384;let raw=[],u=[];for(let l=0;l<M;l++){let t=2*Math.PI*l/M;let d=0,a=0;for(let n=1;n<=K;n+=2){d+=Math.sin(n*t)/n;a-=Math.cos(n*t)/(n*n)}raw.push(d);u.push(a/m)}
  let fac=Math.sqrt(S/avg(raw.map(x=>x*x)));let strain=raw.map(x=>fac*x),field=u.map(x=>fac*x);
  let strainEnergy=.8*avg(strain.map(x=>x**(2*r)))/(2*r),amplitude=.8*avg(field.map(x=>x**4))/4;
  let total=J*J/(2*(I+S))+c*c*S/2+strainEnergy;let gap=total-E;
  if(gap< -1e-12)throw Error("Jensen");trials.push({r,K,m,S,Omega,gap,amplitude,withAmplitudeGap:gap+amplitude})
 }
 let controls=[];for(let r of [2,3])for(let power of [0,1,2])for(let i=0;i<4;i++){
  let {S,E}=lower(J,.8,r),M=2048,a=Array.from({length:12},(_,n)=>(2*rnd()-1)/(n+1)**power),b=a.map((_,n)=>(2*rnd()-1)/(n+1)**power);
  let raw=Array.from({length:M},(_,l)=>a.reduce((v,x,n)=>v+x*Math.cos((n+1)*2*Math.PI*l/M)+b[n]*Math.sin((n+1)*2*Math.PI*l/M),0));
  let f=Math.sqrt(S/avg(raw.map(x=>x*x))),gap=.8*(avg(raw.map(x=>(f*x)**(2*r)))-S**r)/(2*r);
  if(gap< -1e-12)throw Error("random lower");controls.push({r,power,i,gap})
 }
 function run(tag,{n=5,lambda=.8,r=2,alpha=0,bend=0,disp=1,random=false,contact=true,dt=.002,T=30}={}){
  let k=.22,eta=.18,kappa=.35,L=4*n,M=2*Math.max(r,2)*n+1,w=Array.from({length:n},(_,i)=>Math.hypot(c*(i+1)**disp*(random?(.8+.4*rnd()):1),bend*(i+1)**2));
  let B=Array.from({length:M},(_,j)=>Array.from({length:2*n},(_,i)=>Math.SQRT2*(i%2?Math.sin:Math.cos)((Math.floor(i/2)+1)*2*Math.PI*j/M)));
  let DB=B.map(row=>row.map((v,i)=>i%2?(Math.floor(i/2)+1)*row[i-1]:-(Math.floor(i/2)+1)*row[i+1]));
  let y=new Float64Array(L+4),G=new Float64Array(2*n);let s=lower(J,.8,2);y[1]=Math.sqrt(s.S);y[2]=-s.Omega*y[1];y[L]=y[L+1]=s.Omega;
  const Q=z=>Array.from({length:n},(_,i)=>(i+1)*(z[4*i]*z[4*i+3]-z[4*i+1]*z[4*i+2]));
  const charge=z=>Ir*z[L]+Ib*z[L+1]+Q(z).reduce((a,b)=>a+b,0);
  function nl(z){G.fill(0);let E=0;for(let j=0;j<M;j++){let u=0,d=0;for(let i=0;i<n;i++){u+=B[j][2*i]*z[4*i]+B[j][2*i+1]*z[4*i+1];d+=DB[j][2*i]*z[4*i]+DB[j][2*i+1]*z[4*i+1]}let f=lambda*d**(2*r-1)/M,g=alpha*u**3/M;E+=f*d/(2*r)+g*u/4;for(let i=0;i<2*n;i++)G[i]+=f*DB[j][i]+g*B[j][i]}return E}
  function E(z){let e=.5*(Ir*z[L]**2+Ib*z[L+1]**2)+nl(z),A=0;for(let i=0;i<n;i++){let j=4*i;e+=.5*(z[j+2]**2+z[j+3]**2+w[i]**2*(z[j]**2+z[j+1]**2));A+=Math.SQRT2*z[j]}return e+(contact?k*A*A/2+kappa*(1-Math.cos(z[L+2])):0)}
  let maxE=0,maxJ=0,maxTorque=0,maxOther=0;
  function f(z,o){nl(z);let v=z[L+1],A=0,V=0,tor=0,tnl=0;for(let i=0;i<n;i++){let j=4*i;A+=Math.SQRT2*z[j];V+=Math.SQRT2*(z[j+2]+(i+1)*v*z[j+1])}
   let F=contact?Math.SQRT2*(k*A+eta*V):0;
   for(let i=0;i<n;i++){let j=4*i,m=i+1,a=z[j],b=z[j+1],x=z[j+2],d=z[j+3];o[j]=x+m*v*b;o[j+1]=d-m*v*a;o[j+2]=-(w[i]**2)*a-G[2*i]-F+m*v*d;o[j+3]=-(w[i]**2)*b-G[2*i+1]-m*v*x;tor-=m*F*b;tnl+=m*(b*G[2*i]-a*G[2*i+1])}
   maxTorque=Math.max(maxTorque,Math.abs(tnl));let K=contact?kappa*Math.sin(z[L+2]):0;o[L]=-K/Ir;o[L+1]=(K+tor)/Ib;o[L+2]=z[L]-v;o[L+3]=contact?eta*V*V:0
  }
  let E0=E(y),J0=charge(y),a=new Float64Array(y.length),b=new Float64Array(y.length),d=new Float64Array(y.length),h=new Float64Array(y.length),tmp=new Float64Array(y.length);
  for(let t=0;t<Math.round(T/dt);t++){f(y,a);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*a[j]/2;f(tmp,b);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*b[j]/2;f(tmp,d);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*d[j];f(tmp,h);for(let j=0;j<y.length;j++)y[j]+=dt*(a[j]+2*b[j]+2*d[j]+h[j])/6;if(t%20===0||t===Math.round(T/dt)-1){maxE=Math.max(maxE,Math.abs(E(y)+y[L+3]-E0)/E0);maxJ=Math.max(maxJ,Math.abs(charge(y)-J0)/J0);maxOther=Math.max(maxOther,Q(y).slice(1).reduce((a,b)=>a+Math.abs(b),0))}}
  return {tag,n,lambda,r,alpha,bend,disp,random,contact,dt,T,w,J0,E0,Q:Q(y),rotor:y[L],bead:y[L+1],emitted:y[L+3],maxE,maxJ,maxTorque,maxOther}
 }
 let dyn=[run("baseline"),run("refined",{dt:.001}),run("isolated",{contact:false}),run("linear-isolated",{contact:false,lambda:0}),run("sextic",{r:3}),run("amplitude",{alpha:.8}),run("bending",{bend:.12}),run("soft-power",{disp:.8}),run("hard-power",{disp:1.2}),run("random",{random:true}),run("higher-cutoff",{n:8,dt:.001})];
 let maxE=Math.max(...dyn.map(x=>x.maxE)),maxJ=Math.max(...dyn.map(x=>x.maxJ)),maxTorque=Math.max(...dyn.map(x=>x.maxTorque)),ref=Math.max(Math.abs(dyn[0].rotor-dyn[1].rotor),Math.abs(dyn[0].bead-dyn[1].bead),...dyn[0].Q.map((q,i)=>Math.abs(q-dyn[1].Q[i])));
 if(maxE>2e-5||maxJ>2e-5||maxTorque>1e-9||ref>2e-4||dyn[2].maxOther<1e-5||dyn[3].maxOther>1e-12)throw Error(JSON.stringify({maxE,maxJ,maxTorque,ref,dyn}));
 for(let r of [2,3]){let a=trials.filter(x=>x.r===r&&x.m===1);if(a.at(-1).gap>=a[0].gap/5)throw Error("triangle convergence");for(let K of [1,3,9,33,129]){let t=trials.filter(x=>x.r===r&&x.K===K);if(Math.abs(t[0].gap-t[2].gap)>1e-12||Math.abs(t[0].amplitude/t[2].amplitude-16**4)>1e-6)throw Error("scale")}}
 return {rows,trials,controls,dyn,maxE,maxJ,maxTorque,ref};
}
console.log(JSON.stringify(pct81(),null,2));
~~~

Exact numerical receipt:
~~~json
{
  "rows": [
    {
      "lambda": 0,
      "r": 2,
      "J": 0.65,
      "S": 0,
      "Omega": 0.65,
      "E": 0.21125000000000002
    },
    {
      "lambda": 0,
      "r": 2,
      "J": 0.8,
      "S": 0,
      "Omega": 0.8,
      "E": 0.32000000000000006
    },
    {
      "lambda": 0,
      "r": 2,
      "J": 0.81,
      "S": 0.012499999999999845,
      "Omega": 0.8000000000000003,
      "E": 0.32800000000000007
    },
    {
      "lambda": 0,
      "r": 2,
      "J": 1.25,
      "S": 0.5624999999999998,
      "Omega": 0.8000000000000002,
      "E": 0.68
    },
    {
      "lambda": 0,
      "r": 2,
      "J": 2,
      "S": 1.4999999999999996,
      "Omega": 0.8000000000000002,
      "E": 1.28
    },
    {
      "lambda": 0.8,
      "r": 2,
      "J": 0.65,
      "S": 0,
      "Omega": 0.65,
      "E": 0.21125000000000002
    },
    {
      "lambda": 0.8,
      "r": 2,
      "J": 0.8,
      "S": 0,
      "Omega": 0.8,
      "E": 0.32000000000000006
    },
    {
      "lambda": 0.8,
      "r": 2,
      "J": 0.81,
      "S": 0.007676744936538582,
      "Omega": 0.8038292081961385,
      "E": 0.3280191741816926
    },
    {
      "lambda": 0.8,
      "r": 2,
      "J": 1.25,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "E": 0.7147359951728095
    },
    {
      "lambda": 0.8,
      "r": 2,
      "J": 2,
      "S": 0.7793091874868032,
      "Omega": 1.124031738871035,
      "E": 1.4948752408070805
    },
    {
      "lambda": 0.8,
      "r": 3,
      "J": 0.65,
      "S": 0,
      "Omega": 0.65,
      "E": 0.21125000000000002
    },
    {
      "lambda": 0.8,
      "r": 3,
      "J": 0.8,
      "S": 0,
      "Omega": 0.8,
      "E": 0.32000000000000006
    },
    {
      "lambda": 0.8,
      "r": 3,
      "J": 0.81,
      "S": 0.012402670865406251,
      "Omega": 0.8000769094253857,
      "E": 0.32800025737504884
    },
    {
      "lambda": 0.8,
      "r": 3,
      "J": 1.25,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "E": 0.6944489667206939
    },
    {
      "lambda": 0.8,
      "r": 3,
      "J": 2,
      "S": 0.831254081444655,
      "Omega": 1.0921477364966325,
      "E": 1.4347334063145836
    },
    {
      "lambda": 0.2,
      "r": 2,
      "J": 0.65,
      "S": 0,
      "Omega": 0.65,
      "E": 0.21125000000000002
    },
    {
      "lambda": 0.2,
      "r": 2,
      "J": 0.8,
      "S": 0,
      "Omega": 0.8,
      "E": 0.32000000000000006
    },
    {
      "lambda": 0.2,
      "r": 2,
      "J": 0.81,
      "S": 0.01079630121063746,
      "Omega": 0.8013484012850638,
      "E": 0.3280067469138464
    },
    {
      "lambda": 0.2,
      "r": 2,
      "J": 1.25,
      "S": 0.4608455779543904,
      "Omega": 0.8556688118605693,
      "E": 0.6928825246942667
    },
    {
      "lambda": 0.2,
      "r": 2,
      "J": 2,
      "S": 1.1453676769519583,
      "Omega": 0.9322411358604553,
      "E": 1.3643521482553984
    },
    {
      "lambda": 2,
      "r": 2,
      "J": 0.65,
      "S": 0,
      "Omega": 0.65,
      "E": 0.21125000000000002
    },
    {
      "lambda": 2,
      "r": 2,
      "J": 0.8,
      "S": 0,
      "Omega": 0.8,
      "E": 0.32000000000000006
    },
    {
      "lambda": 2,
      "r": 2,
      "J": 0.81,
      "S": 0.004874848373852658,
      "Omega": 0.806070528395441,
      "E": 0.3280303975531205
    },
    {
      "lambda": 2,
      "r": 2,
      "J": 1.25,
      "S": 0.21191726400538496,
      "Omega": 1.0314235444330182,
      "E": 0.7349077031441236
    },
    {
      "lambda": 2,
      "r": 2,
      "J": 2,
      "S": 0.5320676814002934,
      "Omega": 1.3054253570390713,
      "E": 1.617235023882507
    }
  ],
  "trials": [
    {
      "r": 2,
      "K": 1,
      "m": 1,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.010262300775779942,
      "amplitude": 0.0307869023273403,
      "withAmplitudeGap": 0.04104920310312024
    },
    {
      "r": 2,
      "K": 1,
      "m": 4,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.010262300775779942,
      "amplitude": 0.00012026133721617304,
      "withAmplitudeGap": 0.010382562112996116
    },
    {
      "r": 2,
      "K": 1,
      "m": 16,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.010262300775779942,
      "amplitude": 4.6977084850067594e-7,
      "withAmplitudeGap": 0.010262770546628443
    },
    {
      "r": 2,
      "K": 3,
      "m": 1,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.00472065835685842,
      "amplitude": 0.029867096109658976,
      "withAmplitudeGap": 0.03458775446651739
    },
    {
      "r": 2,
      "K": 3,
      "m": 4,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.00472065835685842,
      "amplitude": 0.00011666834417835537,
      "withAmplitudeGap": 0.004837326701036776
    },
    {
      "r": 2,
      "K": 3,
      "m": 16,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.00472065835685842,
      "amplitude": 4.557357194467007e-7,
      "withAmplitudeGap": 0.0047211140925778675
    },
    {
      "r": 2,
      "K": 9,
      "m": 1,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0017607742434840867,
      "amplitude": 0.027085208217244194,
      "withAmplitudeGap": 0.02884598246072828
    },
    {
      "r": 2,
      "K": 9,
      "m": 4,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0017607742434840867,
      "amplitude": 0.00010580159459861013,
      "withAmplitudeGap": 0.0018665758380826969
    },
    {
      "r": 2,
      "K": 9,
      "m": 16,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0017607742434840867,
      "amplitude": 4.1328747890082084e-7,
      "withAmplitudeGap": 0.0017611875309629875
    },
    {
      "r": 2,
      "K": 33,
      "m": 1,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0004979685874534345,
      "amplitude": 0.025596285951872695,
      "withAmplitudeGap": 0.02609425453932613
    },
    {
      "r": 2,
      "K": 33,
      "m": 4,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0004979685874534345,
      "amplitude": 0.00009998549199950272,
      "withAmplitudeGap": 0.0005979540794529372
    },
    {
      "r": 2,
      "K": 33,
      "m": 16,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0004979685874534345,
      "amplitude": 3.905683281230575e-7,
      "withAmplitudeGap": 0.0004983591557815576
    },
    {
      "r": 2,
      "K": 129,
      "m": 1,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0001285708228665472,
      "amplitude": 0.025147566638416986,
      "withAmplitudeGap": 0.025276137461283533
    },
    {
      "r": 2,
      "K": 129,
      "m": 4,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0001285708228665472,
      "amplitude": 0.00009823268218131635,
      "withAmplitudeGap": 0.00022680350504786353
    },
    {
      "r": 2,
      "K": 129,
      "m": 16,
      "S": 0.3203482601135852,
      "Omega": 0.9467199206158432,
      "gap": 0.0001285708228665472,
      "amplitude": 3.83721414770767e-7,
      "withAmplitudeGap": 0.00012895454428131796
    },
    {
      "r": 3,
      "K": 1,
      "m": 1,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.014447417307443144,
      "amplitude": 0.05203490138809335,
      "withAmplitudeGap": 0.0664823186955365
    },
    {
      "r": 3,
      "K": 1,
      "m": 4,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.014447417307443144,
      "amplitude": 0.00020326133354723965,
      "withAmplitudeGap": 0.014650678640990384
    },
    {
      "r": 3,
      "K": 1,
      "m": 16,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.014447417307443144,
      "amplitude": 7.939895841689049e-7,
      "withAmplitudeGap": 0.014448211297027313
    },
    {
      "r": 3,
      "K": 3,
      "m": 1,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.005995678182588615,
      "amplitude": 0.05048027840834958,
      "withAmplitudeGap": 0.056475956590938195
    },
    {
      "r": 3,
      "K": 3,
      "m": 4,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.005995678182588615,
      "amplitude": 0.00019718858753261555,
      "withAmplitudeGap": 0.006192866770121231
    },
    {
      "r": 3,
      "K": 3,
      "m": 16,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.005995678182588615,
      "amplitude": 7.702679200492795e-7,
      "withAmplitudeGap": 0.005996448450508665
    },
    {
      "r": 3,
      "K": 9,
      "m": 1,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0021073488830999354,
      "amplitude": 0.045778432778820426,
      "withAmplitudeGap": 0.04788578166192036
    },
    {
      "r": 3,
      "K": 9,
      "m": 4,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0021073488830999354,
      "amplitude": 0.0001788220030422673,
      "withAmplitudeGap": 0.0022861708861422027
    },
    {
      "r": 3,
      "K": 9,
      "m": 16,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0021073488830999354,
      "amplitude": 6.985234493838566e-7,
      "withAmplitudeGap": 0.0021080474065493194
    },
    {
      "r": 3,
      "K": 33,
      "m": 1,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0005803653441945889,
      "amplitude": 0.04326191057631483,
      "withAmplitudeGap": 0.04384227592050942
    },
    {
      "r": 3,
      "K": 33,
      "m": 4,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0005803653441945889,
      "amplitude": 0.0001689918381887298,
      "withAmplitudeGap": 0.0007493571823833187
    },
    {
      "r": 3,
      "K": 33,
      "m": 16,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.0005803653441945889,
      "amplitude": 6.601243679247258e-7,
      "withAmplitudeGap": 0.0005810254685625135
    },
    {
      "r": 3,
      "K": 129,
      "m": 1,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.00014866068327978876,
      "amplitude": 0.042503501530209695,
      "withAmplitudeGap": 0.04265216221348948
    },
    {
      "r": 3,
      "K": 129,
      "m": 4,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.00014866068327978876,
      "amplitude": 0.00016602930285238162,
      "withAmplitudeGap": 0.0003146899861321704
    },
    {
      "r": 3,
      "K": 129,
      "m": 16,
      "S": 0.4164728938282103,
      "Omega": 0.8824736466517938,
      "gap": 0.00014866068327978876,
      "amplitude": 6.485519642671157e-7,
      "withAmplitudeGap": 0.00014930923524405587
    }
  ],
  "controls": [
    {
      "r": 2,
      "power": 0,
      "i": 0,
      "gap": 0.03068536345109041
    },
    {
      "r": 2,
      "power": 0,
      "i": 1,
      "gap": 0.03083085233632701
    },
    {
      "r": 2,
      "power": 0,
      "i": 2,
      "gap": 0.024434731138891868
    },
    {
      "r": 2,
      "power": 0,
      "i": 3,
      "gap": 0.05677525875068038
    },
    {
      "r": 2,
      "power": 1,
      "i": 0,
      "gap": 0.05205528569900621
    },
    {
      "r": 2,
      "power": 1,
      "i": 1,
      "gap": 0.02375871394730083
    },
    {
      "r": 2,
      "power": 1,
      "i": 2,
      "gap": 0.017205432322074398
    },
    {
      "r": 2,
      "power": 1,
      "i": 3,
      "gap": 0.025177600565111837
    },
    {
      "r": 2,
      "power": 2,
      "i": 0,
      "gap": 0.00987548103271879
    },
    {
      "r": 2,
      "power": 2,
      "i": 1,
      "gap": 0.01641236685667546
    },
    {
      "r": 2,
      "power": 2,
      "i": 2,
      "gap": 0.01359444596678374
    },
    {
      "r": 2,
      "power": 2,
      "i": 3,
      "gap": 0.01128565813315239
    },
    {
      "r": 3,
      "power": 0,
      "i": 0,
      "gap": 0.23599512782472173
    },
    {
      "r": 3,
      "power": 0,
      "i": 1,
      "gap": 0.06772711284666078
    },
    {
      "r": 3,
      "power": 0,
      "i": 2,
      "gap": 0.04814251627885327
    },
    {
      "r": 3,
      "power": 0,
      "i": 3,
      "gap": 0.07556480371544567
    },
    {
      "r": 3,
      "power": 1,
      "i": 0,
      "gap": 0.06081051505592194
    },
    {
      "r": 3,
      "power": 1,
      "i": 1,
      "gap": 0.05143351147445644
    },
    {
      "r": 3,
      "power": 1,
      "i": 2,
      "gap": 0.07406161221026157
    },
    {
      "r": 3,
      "power": 1,
      "i": 3,
      "gap": 0.036191613424111105
    },
    {
      "r": 3,
      "power": 2,
      "i": 0,
      "gap": 0.023565992182054338
    },
    {
      "r": 3,
      "power": 2,
      "i": 1,
      "gap": 0.020119196071272875
    },
    {
      "r": 3,
      "power": 2,
      "i": 2,
      "gap": 0.01537770386564388
    },
    {
      "r": 3,
      "power": 2,
      "i": 3,
      "gap": 0.01953105915439916
    }
  ],
  "dyn": [
    {
      "tag": "baseline",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.2507697817391151,
        0.0012230417157758104,
        0.033992189106972194,
        0.001130672695318191,
        0.007130773289596826
      ],
      "rotor": 0.9511823412073086,
      "bead": 0.9664196753599842,
      "emitted": 0.0031352228242731844,
      "maxE": 1.992280758601607e-13,
      "maxJ": 8.988365607365268e-14,
      "maxTorque": 1.196959198423997e-16,
      "maxOther": 0.08541941191259053
    },
    {
      "tag": "refined",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.001,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.2507697817386974,
        0.001223041715794447,
        0.03399218910727024,
        0.0011306726952975761,
        0.007130773289489096
      ],
      "rotor": 0.9511823412076582,
      "bead": 0.9664196753602708,
      "emitted": 0.0031352228240517795,
      "maxE": 1.669166815431016e-14,
      "maxJ": 8.171241461241152e-15,
      "maxTorque": 1.231653667943533e-16,
      "maxOther": 0.08541999712968187
    },
    {
      "tag": "isolated",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": false,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.26254650948911346,
        2.628687251660158e-28,
        0.011938195479288444,
        5.660094324248409e-28,
        0.028795374415998838
      ],
      "rotor": 0.9467199206158432,
      "bead": 0.9467199206158432,
      "emitted": 0,
      "maxE": 3.866647898131482e-13,
      "maxJ": 1.9841905896100798e-13,
      "maxTorque": 1.700029006457271e-16,
      "maxOther": 0.11527201506628955
    },
    {
      "tag": "linear-isolated",
      "n": 5,
      "lambda": 0,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": false,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.6942113936212493,
      "Q": [
        0.30328007938415913,
        0,
        0,
        0,
        0
      ],
      "rotor": 0.9467199206158432,
      "bead": 0.9467199206158432,
      "emitted": 0,
      "maxE": 2.5588125687971676e-15,
      "maxJ": 2.1316282072803005e-15,
      "maxTorque": 0,
      "maxOther": 0
    },
    {
      "tag": "sextic",
      "n": 5,
      "lambda": 0.8,
      "r": 3,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.7051697609488607,
      "Q": [
        0.27442321767263367,
        0.003781688883294795,
        0.013890873496477107,
        0.0072599833660083575,
        0.009866880809896245
      ],
      "rotor": 0.9374340920835283,
      "bead": 0.9485783043771219,
      "emitted": 0.003653672593757672,
      "maxE": 1.6798904786856713e-13,
      "maxJ": 7.140954494389007e-14,
      "maxTorque": 1.3877787807814457e-16,
      "maxOther": 0.11211252050661537
    },
    {
      "tag": "amplitude",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0.8,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4
      ],
      "J0": 1.25,
      "E0": 0.7557851982759299,
      "Q": [
        0.025915952688947683,
        0.011281270539958801,
        0.02994461545195835,
        0.03046265129479564,
        0.15787965344437163
      ],
      "rotor": 1.0095721378093445,
      "bead": 0.9593845337114543,
      "emitted": 0.01960823430009914,
      "maxE": 2.907084408037101e-13,
      "maxJ": 5.684341886080802e-14,
      "maxTorque": 3.7816971776294395e-16,
      "maxOther": 0.28165305220594083
    },
    {
      "tag": "bending",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0.12,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8089499366462674,
        1.6704490414256883,
        2.631805463935357,
        3.731809212700992,
        5
      ],
      "J0": 1.25,
      "E0": 0.7273048034214074,
      "Q": [
        0.2788187352333195,
        0.0006427780475576489,
        0.004765648963168896,
        0.0009353428887444663,
        0.00006757868280566683
      ],
      "rotor": 0.9611637484479069,
      "bead": 0.9731843075691853,
      "emitted": 0.003578432441569044,
      "maxE": 1.982909644214828e-13,
      "maxJ": 9.094947017729283e-14,
      "maxTorque": 6.765421556309548e-17,
      "maxOther": 0.053737979960324964
    },
    {
      "tag": "soft-power",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 0.8,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.3928809012737986,
        1.926579748224554,
        2.4251465064166373,
        2.8991186547107826
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.011983042360218285,
        0.10332954295474278,
        0.1053099054667585,
        0.004788843132923585,
        0.05453803935616523
      ],
      "rotor": 0.9493791969943823,
      "bead": 1.0182839627767486,
      "emitted": 0.010375114755969764,
      "maxE": 3.629289314285787e-13,
      "maxJ": 8.846257060213247e-14,
      "maxTorque": 4.649058915617843e-16,
      "maxOther": 0.3317957691615381
    },
    {
      "tag": "hard-power",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1.2,
      "random": false,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.8,
        1.8379173679952558,
        2.9897542550772416,
        4.222425314473262,
        5.51891864584486
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.2493551487673849,
        0.0006566940241538888,
        0.011912655292249283,
        0.0003150408965651094,
        0.00020648049400521655
      ],
      "rotor": 0.9827553168484118,
      "bead": 0.998750862438811,
      "emitted": 0.0021221767786492405,
      "maxE": 2.0198449812417524e-13,
      "maxJ": 9.130474154517287e-14,
      "maxTorque": 4.9439619065339e-17,
      "maxOther": 0.03279766734256469
    },
    {
      "tag": "random",
      "n": 5,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": true,
      "contact": true,
      "dt": 0.002,
      "T": 30,
      "w": [
        0.748145984709263,
        1.7814798741042617,
        2.1877903474867346,
        3.3530341473221785,
        4.632798066735268
      ],
      "J0": 1.25,
      "E0": 0.7121399035179111,
      "Q": [
        0.23288789708901733,
        0.0016140490268834588,
        0.03304888536853489,
        0.0034007893535195873,
        0.0030075462430922376
      ],
      "rotor": 0.9776795385484839,
      "bead": 0.9722171864496548,
      "emitted": 0.003739275736568978,
      "maxE": 1.950303580722097e-13,
      "maxJ": 9.467981954003334e-14,
      "maxTorque": 1.0668549377257364e-16,
      "maxOther": 0.096947509327013
    },
    {
      "tag": "higher-cutoff",
      "n": 8,
      "lambda": 0.8,
      "r": 2,
      "alpha": 0,
      "bend": 0,
      "disp": 1,
      "random": false,
      "contact": true,
      "dt": 0.001,
      "T": 30,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2,
        4,
        4.800000000000001,
        5.6000000000000005,
        6.4
      ],
      "J0": 1.25,
      "E0": 0.7249982959485897,
      "Q": [
        0.15441169721173068,
        0.013237974888989146,
        0.034428119219572194,
        0.023005963243851027,
        0.01123489943239688,
        0.013209432133127575,
        0.015929115457154152,
        0.0012230176482944384
      ],
      "rotor": 0.9866691466024584,
      "bead": 0.9755045938105312,
      "emitted": 0.0020837649268111527,
      "maxE": 2.4960934946353723e-14,
      "maxJ": 5.684341886080802e-15,
      "maxTorque": 1.6479873021779667e-16,
      "maxOther": 0.11369858073186223
    }
  ],
  "maxE": 3.866647898131482e-13,
  "maxJ": 1.9841905896100798e-13,
  "maxTorque": 4.649058915617843e-16,
  "ref": 4.1772141301521515e-13
}
~~~
