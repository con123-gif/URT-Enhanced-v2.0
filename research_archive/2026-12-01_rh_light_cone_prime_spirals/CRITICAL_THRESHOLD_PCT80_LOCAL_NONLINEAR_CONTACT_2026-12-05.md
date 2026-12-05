# PCT80 — reciprocal sliding contact, local nonlinear wave conversion and ultraviolet loss of an equilibrium selector
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite model and variational obstruction; P1/G1 OPEN. Manager M80 handoff. No notification.

Preflight: PCT79 caae3f1b4c3d5215263a76d6ae0cb9da6d810ac9 retrieved, exact harmonic angular-charge bound and tied mode equilibria read. Root AGENTS, research state/log/protocol, continuity, CRITICAL_THRESHOLD and board M80 tail retrieved; latest Cathedral orchestrator summary PASS 47464855781 at 02:24:45Z does not certify this work. Cone Energy and Prime Geometry latest main record tails checked (mixed Hessian and source-null), distinct from this local nonlinear contact test. Directory listing at current head failed JSON parsing; full auxiliary archives and all peer lanes not checked. User's separate RH physics directive takes precedence over Cathedral queue; no gate, workflow, queue or board edits.

Hypothesis: local nonlinear wave mixing and an independently moving contact might resolve the dispersion degeneracy without imposing arithmetic. Scalar real ring field u(x)=sqrt(2) sum_m [a_m cos(mx)+b_m sin(mx)] in the bead frame, normalized angular average. Elastic frequency w_m, local positive V_nl=lambda <u^s>/s, even s=4 or 6. Rotor inertia Ir=.7, contact bead inertia Ib=.3, angles theta,psi, relative delta=theta-psi, velocities Omega,v. Torsional spring W=kappa(1-cos(delta)). Single moving scalar port displacement A=sqrt(2) sum a_m, pin k A^2/2, ideal outgoing scalar impedance eta, no angular flux in this particular model. Contact is not prescribed by rotor speed; both angles are autonomous. All parameters investigator-selected dimensionless values; physical mode coordinates mass-normalized, time in arbitrary calibrated units; lambda has units energy/(coordinate^s), kappa energy, k energy/(coordinate^2), eta k*time. Mode index and angle dimensionless; w and velocities inverse time. No zeta, primes or target half exponent as inputs.

Equations: let p=(x_m,d_m), R(a,b)=(-b,a), m positive. In bead frame q'=p-m v Rq; p'=-w_m^2 q-grad V_nl-F e_a-m v Rp, F=sqrt(2)(k A+eta A'), A'=sqrt(2) sum(x_m+m v b_m). Ir Omega'=-kappa sin(delta), Ib v'=kappa sin(delta)-sum m F b_m, delta'=Omega-v. Exact charge J=Ir Omega+Ib v+sum m(a_m d_m-b_m x_m). Local V_nl is rotation invariant, so sum m(b_m grad_a-a_m grad_b)=0. For polynomial s, uniform quadrature M>s*n integrates V and its gradient exactly (trigonometric degree <=s*n), so this holds for finite truncation up to roundoff. Exact energy E=Ir Omega^2/2+Ib v^2/2+sum(|p|^2+w_m^2|q|^2)/2+V_nl+k A^2/2+W obeys E'=-eta A'^2 by reciprocal work; J'=0. Receiver is an ideal scalar port, not a general spatial radiation field. For disconnected controls omitted potential and force terms consistently.

NEW SCOPED VARIATIONAL OBSTRUCTION: let dispersion be exactly linear w_m=c m, c>0, I=Ir+Ib, J>Ic, lambda>0. Complete squares at fixed J:
E-(c J-I c^2/2) = Ir(Omega-c)^2/2 + Ib(v-c)^2/2 + sum |p-c m Rq|^2/2 + V_nl + k A^2/2 + W.
All terms nonnegative. Equality requires q=0 from V_nl>0 for nonzero real field, p=0, Omega=v=c, contradicting J>Ic. Thus lower bound is not attained by any finite-energy field in this ideal continuum. Nevertheless set Omega=v=c, delta=0, single sine mode m, a=0, p=c m Rq, b^2=(J-Ic)/(c m^2). It is an admissible instantaneous fixed-J trial (not claimed to solve nonlinear dynamics). A=A'=0, W=0. Gap = lambda/s <(sqrt(2)b sin(mx))^s>, exactly proportional to m^(-s), with coefficient 3 lambda/8 for b^4 and 5 lambda/12 for b^6. Hence infimum equals harmonic bound but is not attained. Increasing cutoff permits arbitrarily small excess by transferring angular momentum into shorter wavelengths; local positive amplitude nonlinearity alone cannot guarantee a selected finite-scale energy-minimizing wave. More strongly any minimizing sequence has V_nl->0 and hence ||u||_2->0 by Jensen, so every fixed mode amplitude tends to zero, and the square terms enforce its momentum tends to zero; angular charge escapes all fixed finite bands. This is a noncompact minimization phenomenon, not a proof that any time evolution reaches a minimizer or cascades. Finite cutoffs do admit minima; the trial gaps are upper bounds, not exact finite-cutoff minimizer energies. Adding bending w_m^2=c^2 m^2+b^2 m^4 adds positive (b^2/2)sum m^4 |q|^2 to the square identity, prevents this particular fixed-charge escape in bounded energy (tail |Q| <= sqrt(sum m^4 |q|^2 sum |p|^2)/N for m>N). This demonstrates dependence on ultraviolet physics. Linear harmonic control has lambda=0 and exact tied equilibria. No universal arithmetic selection inferred.

Executed 12 RK4 configurations: baseline, paired timestep, eight-mode truncation, linear and sextic local energy, bending, two generic power-law dispersions, random modal ratios, torsion-disconnected, isolated nonlinear and isolated linear initially single-mode controls; 14 independent exact-quadrature trial gaps across m=1..64. First attempt had JS unary exponent syntax error, corrected before execution. Numerical assertions in code check sampled relative energy-work and J ledgers, rotation invariance residual, lower bound, paired refinement and isolated nonlinear transfer vs linear control. Results below. Finite T, no asymptotic convergence asserted. Random dispersion is a modal null, not a homogeneous local PDE. No laboratory validation, independent replay or continuum dynamical convergence. Numerical simulation is of truncated polynomial Galerkin model, no physical identification.

Exact replay (standalone Node-compatible; executed V8):
~~~javascript
function experiment(){
 const c=.8,Ir=.7,Ib=.3,I=Ir+Ib,J=1.25,k=.22,eta=.18,kappa=.35;
 function run(tag,{n=4,lambda=.8,power=4,disp=1,bend=0,random=false,contact=true,torsion=true,one=false,dt=.005,T=60,seed=801205}={}){
  let s=seed;const rnd=()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296);
  let w=Array.from({length:n},(_,i)=>{let m=i+1;return random?m*(.65+.45*rnd()):Math.hypot(c*m**disp,bend*m*m)});
  let M=power*n+1, B=Array.from({length:M},(_,j)=>Array.from({length:2*n},(_,i)=>Math.SQRT2*(i%2?Math.sin:Math.cos)((Math.floor(i/2)+1)*2*Math.PI*j/M)));
  let L=4*n, y=new Float64Array(L+4), G=new Float64Array(2*n);
  for(let i=0;i<n;i++){if(one&&i>0)continue;let a=4*i;if(one){y[a+1]=.45;y[a+2]=-w[i]*.45}else{y[a]=.035*(rnd()-.5);y[a+1]=.035*(rnd()-.5);y[a+2]=.035*(rnd()-.5);y[a+3]=.035*(rnd()-.5)}}
  const Q=z=>Array.from({length:n},(_,i)=>(i+1)*(z[4*i]*z[4*i+3]-z[4*i+1]*z[4*i+2]));
  const sum=a=>a.reduce((x,y)=>x+y,0),charge=z=>Ir*z[L]+Ib*z[L+1]+sum(Q(z));
  y[L+1]=one?c:.55; y[L]=(J-Ib*y[L+1]-sum(Q(y)))/Ir;y[L+2]=one?0:.3;
  const nl=z=>{G.fill(0);let e=0;if(lambda===0)return e;for(let j=0;j<M;j++){let b=B[j],u=0;for(let i=0;i<n;i++)u+=b[2*i]*z[4*i]+b[2*i+1]*z[4*i+1];let f=lambda*u**(power-1)/M;e+=f*u/power;for(let h=0;h<2*n;h++)G[h]+=f*b[h]}return e};
  function E(z){let e=.5*(Ir*z[L]**2+Ib*z[L+1]**2)+nl(z),A=0;for(let i=0;i<n;i++){let j=4*i;e+=.5*(z[j+2]**2+z[j+3]**2+w[i]**2*(z[j]**2+z[j+1]**2));A+=Math.SQRT2*z[j]}return e+(contact?k*A*A/2:0)+(torsion?kappa*(1-Math.cos(z[L+2])):0)}
  let maxNL=0,maxOther=0,maxE=0,maxJ=0,maxSlip=0;
  function f(z,o){nl(z);let v=z[L+1],A=0,V=0,tor=0,tnl=0;for(let i=0;i<n;i++){let j=4*i;A+=Math.SQRT2*z[j];V+=Math.SQRT2*(z[j+2]+(i+1)*v*z[j+1])}
   let F=contact?Math.SQRT2*(k*A+eta*V):0;
   for(let i=0;i<n;i++){let j=4*i,m=i+1,a=z[j],b=z[j+1],x=z[j+2],d=z[j+3];o[j]=x+m*v*b;o[j+1]=d-m*v*a;o[j+2]=-(w[i]**2)*a-G[2*i]-F+m*v*d;o[j+3]=-(w[i]**2)*b-G[2*i+1]-m*v*x;tor-=m*F*b;tnl+=m*(b*G[2*i]-a*G[2*i+1])}
   maxNL=Math.max(maxNL,Math.abs(tnl));let K=torsion?kappa*Math.sin(z[L+2]):0;o[L]=-K/Ir;o[L+1]=(K+tor)/Ib;o[L+2]=z[L]-v;o[L+3]=contact?eta*V*V:0;
  }
  let E0=E(y),J0=charge(y),A=new Float64Array(y.length),C=new Float64Array(y.length),D=new Float64Array(y.length),H=new Float64Array(y.length),tmp=new Float64Array(y.length);
  for(let t=0;t<Math.round(T/dt);t++){f(y,A);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*A[j]/2;f(tmp,C);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*C[j]/2;f(tmp,D);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*D[j];f(tmp,H);for(let j=0;j<y.length;j++)y[j]+=dt*(A[j]+2*C[j]+2*D[j]+H[j])/6;if(t%10===0||t===Math.round(T/dt)-1){maxE=Math.max(maxE,Math.abs(E(y)+y[L+3]-E0)/E0);maxJ=Math.max(maxJ,Math.abs(charge(y)-J0)/Math.abs(J0));maxOther=Math.max(maxOther,sum(Q(y).slice(1).map(Math.abs)));maxSlip=Math.max(maxSlip,Math.abs(y[L]-y[L+1]))}}
  let r=Math.min(...w.map((x,i)=>x/(i+1))),lower=J0<=I*r?J0*J0/(2*I):r*J0-I*r*r/2;
  return {tag,n,lambda,power,disp,bend,random,contact,torsion,one,dt,T,seed,w,J0,E0,omega:y[L],bead:y[L+1],Q:Q(y),excess:(E(y)-lower)/E0,emitted:y[L+3]/E0,maxE,maxJ,maxNL,maxOther,maxSlip};
 }
 let rows=[run("baseline"),run("refined",{dt:.0025}),run("eight",{n:8}),run("linear",{lambda:0}),run("sextic",{power:6}),run("bend",{bend:.12}),run("soft-power",{disp:.8}),run("hard-power",{disp:1.2}),run("random",{random:true}),run("uncoupled-torsion",{torsion:false}),run("isolated-nonlinear",{one:true,contact:false,torsion:false,T:20}),run("isolated-linear",{one:true,contact:false,torsion:false,T:20,lambda:0})];
 let trials=[];for(let power of [4,6])for(let m of [1,2,4,8,16,32,64]){let q=Math.sqrt((J-I*c)/(c*m*m)),M=power*m+1,avg=0;for(let j=0;j<M;j++)avg+=(Math.SQRT2*q*Math.sin(2*Math.PI*j*m/M))**power/M;let exact=(power===4?1.5:2.5)*q**power;trials.push({power,m,energyGap:.8*avg/power,relativeQuadrature:Math.abs(avg/exact-1)})}
 let maxE=Math.max(...rows.map(x=>x.maxE)),maxJ=Math.max(...rows.map(x=>x.maxJ)),maxNL=Math.max(...rows.map(x=>x.maxNL)),ref=Math.max(Math.abs(rows[0].omega-rows[1].omega),Math.abs(rows[0].bead-rows[1].bead),...rows[0].Q.map((q,i)=>Math.abs(q-rows[1].Q[i])));
 if(!Number.isFinite(maxE+maxJ+maxNL+ref)||maxE>2e-5||maxJ>2e-5||maxNL>1e-9||ref>2e-4||rows.some(x=>x.excess< -2e-5)||rows[10].maxOther<1e-5||rows[11].maxOther>1e-12||trials.some(x=>x.relativeQuadrature>1e-10))throw Error(JSON.stringify({maxE,maxJ,maxNL,ref,rows,trials}));
 return {rows,trials,maxE,maxJ,maxNL,ref}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Exact numerical receipt:
~~~json
{
  "rows": [
    {
      "tag": "baseline",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.9039259789969982,
      "omega": 1.2687307460016142,
      "bead": 0.7751553030793766,
      "Q": [
        0.03018581139012103,
        -0.0002770916127224426,
        0.017981741814158625,
        0.08145142509774066
      ],
      "excess": 0.14309041787234156,
      "emitted": 0.10463559522478505,
      "maxE": 9.687734762032396e-11,
      "maxJ": 1.5116157214833946e-10,
      "maxNL": 6.071532165918825e-18,
      "maxOther": 0.09971025852462173,
      "maxSlip": 1.0701788115609667
    },
    {
      "tag": "refined",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.0025,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.9039259789969982,
      "omega": 1.2687307446955094,
      "bead": 0.7751553000529757,
      "Q": [
        0.03018580882653884,
        -0.0002770913996804682,
        0.017981743296981267,
        0.08145142796129298
      ],
      "excess": 0.14309041657270583,
      "emitted": 0.10463559661559814,
      "maxE": 3.798403636728712e-12,
      "maxJ": 9.85576065204441e-12,
      "maxNL": 6.179952383167375e-18,
      "maxOther": 0.09971026265795471,
      "maxSlip": 1.0701758267969843
    },
    {
      "tag": "eight",
      "n": 8,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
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
      "E0": 0.9128772864059126,
      "omega": 0.9151692654722948,
      "bead": 0.9056725973008649,
      "Q": [
        0.0734905183909645,
        0.007632488484003968,
        0.06713036520692424,
        0.022982786976770003,
        0.0787740875125928,
        0.03128389805672667,
        0.03484694300747633,
        0.021538650417513867
      ],
      "excess": 0.033287328025480414,
      "emitted": 0.2218151748559347,
      "maxE": 6.415597540519219e-9,
      "maxJ": 3.975953966062207e-9,
      "maxNL": 6.862999751833243e-17,
      "maxOther": 0.3985993137279676,
      "maxSlip": 1.0685102786256397
    },
    {
      "tag": "linear",
      "n": 4,
      "lambda": 0,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.9039259061539392,
      "omega": 1.2220447317021625,
      "bead": 0.8188358944843888,
      "Q": [
        0.03725745597380932,
        -0.00040524532615639143,
        0.04031669174322697,
        0.07174901689543088
      ],
      "excess": 0.13143236289148036,
      "emitted": 0.1162935895937874,
      "maxE": 8.531191182402143e-11,
      "maxJ": 1.428894336186204e-10,
      "maxNL": 0,
      "maxOther": 0.11247095396481424,
      "maxSlip": 1.07017762406432
    },
    {
      "tag": "sextic",
      "n": 4,
      "lambda": 0.8,
      "power": 6,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.9039259062036957,
      "omega": 1.22458313261284,
      "bead": 0.815788816781472,
      "Q": [
        0.037886061897066906,
        -0.0004134444211469255,
        0.03815902426367261,
        0.07242352022017791
      ],
      "excess": 0.13251282881666848,
      "emitted": 0.11521312371002936,
      "maxE": 8.539346585857707e-11,
      "maxJ": 1.4293775052465208e-10,
      "maxNL": 1.6805133673525319e-18,
      "maxOther": 0.11099598890499746,
      "maxSlip": 1.0701776254015063
    },
    {
      "tag": "bend",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0.12,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8089499366462674,
        1.6704490414256883,
        2.631805463935357,
        3.731809212700992
      ],
      "J0": 1.25,
      "E0": 0.904464992014602,
      "omega": 1.395150580208961,
      "bead": 0.7644622559879046,
      "Q": [
        0.003185029267517672,
        0.0016315657141943998,
        0.013554113165943219,
        0.025685208779134883
      ],
      "excess": 0.18966996980590106,
      "emitted": 0.054095762550212034,
      "maxE": 4.329300891989062e-11,
      "maxJ": 1.0562608565578557e-10,
      "maxNL": 4.845028458294598e-19,
      "maxOther": 0.0408708876592725,
      "maxSlip": 1.0714167560643904
    },
    {
      "tag": "soft-power",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 0.8,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.3928809012737986,
        1.926579748224554,
        2.4251465064166373
      ],
      "J0": 1.25,
      "E0": 0.9032715792898919,
      "omega": 0.53194533583854,
      "bead": 0.6288723570240156,
      "Q": [
        0.16206516503189997,
        0.11247427394298241,
        0.16268473363262903,
        0.2517523847792456
      ],
      "excess": 0.09785812991851708,
      "emitted": 0.26660040083184416,
      "maxE": 2.5905478184411914e-10,
      "maxJ": 3.6267042702320394e-10,
      "maxNL": 1.8561541192951836e-16,
      "maxOther": 0.5668201885156612,
      "maxSlip": 1.0693760969502535
    },
    {
      "tag": "hard-power",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1.2,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.8379173679952558,
        2.9897542550772416,
        4.222425314473262
      ],
      "J0": 1.25,
      "E0": 0.9050536636498903,
      "omega": 1.3353637043295439,
      "bead": 0.8852196727486411,
      "Q": [
        0.04447670097216682,
        0.00468371222600856,
        0.0003414669607344896,
        0.00017762494932480071
      ],
      "excess": 0.20014720919626483,
      "emitted": 0.04851612726738662,
      "maxE": 3.587868586730062e-11,
      "maxJ": 2.976090485162786e-11,
      "maxNL": 1.782157321023048e-18,
      "maxOther": 0.018457131018673932,
      "maxSlip": 1.0712635944448508
    },
    {
      "tag": "random",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": true,
      "contact": true,
      "torsion": true,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.9852546574547887,
        1.829861039831303,
        2.6396795629290866,
        3.257568401144818
      ],
      "J0": 1.25,
      "E0": 0.9042032139741729,
      "omega": 1.0939234726252207,
      "bead": 0.7992768361745839,
      "Q": [
        0.08405919479264287,
        0.005480280124616723,
        0.040560911586539655,
        0.11437013170789312
      ],
      "excess": 0.07660271154703191,
      "emitted": 0.16430589366092432,
      "maxE": 4.795085558866388e-11,
      "maxJ": 8.620606450904233e-11,
      "maxNL": 6.938893903907228e-17,
      "maxOther": 0.18356544020841947,
      "maxSlip": 1.0715010529689173
    },
    {
      "tag": "uncoupled-torsion",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": true,
      "torsion": false,
      "one": false,
      "dt": 0.005,
      "T": 60,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.8882937501909604,
      "omega": 1.5500364460448348,
      "bead": 0.5493497613100881,
      "Q": [
        -0.0000011963437888492847,
        0.000036724093142516475,
        0.00002005236140459108,
        0.00011397925729281452
      ],
      "excess": 0.23226761335270932,
      "emitted": 0.002219852254696812,
      "maxE": 6.998091293724422e-12,
      "maxJ": 6.0325078266032506e-12,
      "maxNL": 1.0058516248644817e-21,
      "maxOther": 0.0007995204082296832,
      "maxSlip": 1.0027880505021336
    },
    {
      "tag": "isolated-nonlinear",
      "n": 4,
      "lambda": 0.8,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": false,
      "torsion": false,
      "one": true,
      "dt": 0.005,
      "T": 20,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.7515475892857144,
      "omega": 1.2114285714285715,
      "bead": 0.8,
      "Q": [
        0.16199549548776668,
        1.1513377192614819e-32,
        0.0000045045125050448095,
        5.81463833685559e-32
      ],
      "excess": 0.09520034433685086,
      "emitted": 0,
      "maxE": 2.6221172109441447e-13,
      "maxJ": 2.1742607714259067e-13,
      "maxNL": 2.2985086056692703e-17,
      "maxOther": 0.010836114206347093,
      "maxSlip": 0.4114285714285715
    },
    {
      "tag": "isolated-linear",
      "n": 4,
      "lambda": 0,
      "power": 4,
      "disp": 1,
      "bend": 0,
      "random": false,
      "contact": false,
      "torsion": false,
      "one": true,
      "dt": 0.005,
      "T": 20,
      "seed": 801205,
      "w": [
        0.8,
        1.6,
        2.4000000000000004,
        3.2
      ],
      "J0": 1.25,
      "E0": 0.7392457142857144,
      "omega": 1.2114285714285715,
      "bead": 0.8,
      "Q": [
        0.16200000000000003,
        0,
        0,
        0
      ],
      "excess": 0.08014346669964774,
      "emitted": 0,
      "maxE": 0,
      "maxJ": 0,
      "maxNL": 0,
      "maxOther": 0,
      "maxSlip": 0.4114285714285715
    }
  ],
  "trials": [
    {
      "power": 4,
      "m": 1,
      "energyGap": 0.09492187499999999,
      "relativeQuadrature": 2.220446049250313e-16
    },
    {
      "power": 4,
      "m": 2,
      "energyGap": 0.0059326171875,
      "relativeQuadrature": 4.440892098500626e-16
    },
    {
      "power": 4,
      "m": 4,
      "energyGap": 0.00037078857421874985,
      "relativeQuadrature": 0
    },
    {
      "power": 4,
      "m": 8,
      "energyGap": 0.000023174285888671882,
      "relativeQuadrature": 6.661338147750939e-16
    },
    {
      "power": 4,
      "m": 16,
      "energyGap": 0.0000014483928680419933,
      "relativeQuadrature": 1.1102230246251565e-15
    },
    {
      "power": 4,
      "m": 32,
      "energyGap": 9.052455425262474e-8,
      "relativeQuadrature": 2.886579864025407e-15
    },
    {
      "power": 4,
      "m": 64,
      "energyGap": 5.657784640789049e-9,
      "relativeQuadrature": 3.3306690738754696e-15
    },
    {
      "power": 6,
      "m": 1,
      "energyGap": 0.05932617187499998,
      "relativeQuadrature": 6.661338147750939e-16
    },
    {
      "power": 6,
      "m": 2,
      "energyGap": 0.0009269714355468733,
      "relativeQuadrature": 9.992007221626409e-16
    },
    {
      "power": 6,
      "m": 4,
      "energyGap": 0.000014483928680419913,
      "relativeQuadrature": 4.440892098500626e-16
    },
    {
      "power": 6,
      "m": 8,
      "energyGap": 2.2631138563156083e-7,
      "relativeQuadrature": 1.1102230246251565e-15
    },
    {
      "power": 6,
      "m": 16,
      "energyGap": 3.5361154004931454e-9,
      "relativeQuadrature": 1.1102230246251565e-15
    },
    {
      "power": 6,
      "m": 32,
      "energyGap": 5.525180313270536e-11,
      "relativeQuadrature": 2.220446049250313e-16
    },
    {
      "power": 6,
      "m": 64,
      "energyGap": 8.633094239485206e-13,
      "relativeQuadrature": 2.220446049250313e-16
    }
  ],
  "maxE": 6.415597540519219e-9,
  "maxJ": 3.975953966062207e-9,
  "maxNL": 1.8561541192951836e-16,
  "ref": 3.0264009076574894e-9
}
~~~

Physical discriminator: calibrate local amplitude stiffness and bending independently, use movable contact and independent rotor angle readouts, measure both velocities, modal angular charge and radiation work. At nominally linear dispersion, positive amplitude stiffness lowers the energy cost of storing fixed angular charge in shorter wavelengths, rather than selecting a unique mode. Vary physical cutoff/bending and compare equal-J prepared sine-mode energy excess scaling; independent seeded nonlinear isolated test shows mode mixing without contact radiation. Control both finite bandwidth and derivative-dependent nonlinearities before extrapolating. No claim of observed cascade, spectral arithmetic or novel fundamental law. Manager audit requested: complete-square signs, angular torque cancellation, nonattainment and escape-of-charge bound, and distinguish trial upper bounds from dynamics. Retire positive amplitude-only local polynomial nonlinearity as a sufficient cutoff-independent *global energy-minimum* selector in exactly linear dispersion; do not generalize beyond its hypotheses. Next distinct route: locally generated derivative-dependent stiffness with finite energy and reciprocal transport, tested against bending control, only if not duplicating peer work. Previous evidence and schedules preserved.
