# PCT51 — finite contact footprints: independent local dissipation versus coherent spatial averaging

2026-12-03. Manager handoff M51/PCT50 follow-up. Exact finite-dimensional obstruction CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; simulation finite-time only. P1/G1 OPEN. No notification.

Preflight: AGENTS, docs/RESEARCH_STATE.md (88bfe9fe), cathedral research log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD e51ab789 M51 (critical-threshold lane remains moving contact work), prior PCT50 note at 406e81d1, PCT49 and PCT48 in CRITICAL_THRESHOLD.md, PG50 forced-source-null distinction. Latest unrelated Cathedral CI PASS run 47201036885. No changes to Cathedral gates or schedules. Other auxiliary lanes and dated transcripts not exhaustively searched. Prior PCT50 established point-contact nodal invariant set, not positive survival from arbitrary starts. Here distinguish two measurable contact architectures at identical finite width and total damping; not a generic static gcd or threshold sweep. Related fixed-domain linear wave stabilization is established (Kafnemer et al., https://arxiv.org/abs/2104.05679); no literature novelty claimed.

Hypothesis: node tracking may survive physical finite contact size, but whether different parts of a contact transfer energy independently or into one coherent mechanical readout should discriminate. Same dimensionless units as PCT50 (time R/c, energy m0 ell²(c/R)², positive modal frequencies). Ring field u=sum q_jc cos(j theta)+q_js sin(j theta), mean zero. Mobile contact a center theta_a, positive inertia M, momentum l_a. Footprint offsets x and positive normalized measure W(x), supported on [-w,w]. Local model potential k/2 integral u(theta+x)^2 dW; Rayleigh gamma/2 integral D(x)^2 dW + zeta/2 theta_dot², D=partial_t u+theta_dot partial_theta u. Coherent model instead uses U=integral u dW, V=k U²/2 and Rayleigh gamma (dU/dt)²/2 + zeta theta_dot²/2. These are independently realizable idealized sensor/damper architectures, not equivalent discretizations of one contact. No external power or arithmetic inputs.

Local reciprocal force on each mode is minus integral (k u+gamma D) basis dW, and ldot=-integral (k u+gamma D) u_theta dW-zeta theta_dot. Coherent version replaces u and each basis by its spatial average before multiplying. Chain rule gives exact Hdot=-gamma sum integral D² dW-zeta sum theta_dot² (or square of integral D in coherent case); same rotation angular momentum ledger Jdot=-zeta sum theta_dot as PCT50, J=sum j(q_jc p_js-q_js p_jc)+sum l. Fixed contacts require external reaction torque; no J assertion there. Jensen's inequality at identical instantaneous field and velocity gives local dissipated power >= coherent, not a trajectory-wise energy ordering.

Exact obstruction: for finite K, gamma,zeta>0 and k>=0, energy sublevels compact modulo angles. On the largest invariant zero-loss set each theta_dot=0 and partial_t u vanishes on every positive-weight open footprint interval. Finite trigonometric polynomial vanishing there is identically zero; for a discrete footprint with at least 2K+1 distinct positive-weight nodes modulo 2pi the same follows by multiplying by exp(iK theta) and polynomial root counting. Therefore all modal velocities vanish throughout an invariant trajectory. Static force balance dotted with q gives sum omega_j² q_j² + k sum integral u² dW=0, hence q=0. Consequently all wave and sliding energy tends to zero by LaSalle (not necessarily convergence of angles, no uniform decay rate). Any positive width with positive density on an interval breaks point-contact exact dark survival in this independent-local-loss finite truncation. This is not a general continuum or moving radiation theorem. For symmetric coherent footprint the averaged mode equals its center value times real form factor integral cos(jx)dW; exact center nodal standing waves survive, as do modes with zero form factor (if both contacts have that zero). Uniform footprint factor sinc(jw), material width tunes zeros, not arithmetic. Thus broad physical contact itself does not decide protection: its dissipation channel structure does.

Independent falsifiable instantaneous prediction: prepare u=0, p_j sine mode unit amplitude, both centers at exact nodes (0, pi/j), initially stationary. E=1/2. For uniform local footprint loss/E = 2 gamma [1-sinc(2jw)] ~ 4 gamma j² w²/3; coherent loss/E exactly zero. Measure initial heating with independently calibrated total gamma per contact and footprint width; no tuning to zeta or half threshold. At small width rate is quadratic; in real units multiply dimensionless rates by c/R. This is instantaneous, not an assertion of a universal long-time exponential damping coefficient. Compare positive randomized weights, triangular profile, altered dispersion/power and zero-coupling null; no prime/composite preference expected. Uniform width w=0 is point limit, repeated nodes do not meet polynomial root-count premise.

Executed V8 RK4 with independently integrated heat and angular impulse ledger, 25 full dynamical runs and 18 initial-rate quadratures in final run. First run failed the coherent j=4 nodal retention tolerance: RK4 at dt=.02 gave .9999708966140366 vs 1 with tolerance 2e-5. Halved timestep on all six exact-node controls without relaxing tolerance; all final assertions passed. Discrete midpoint integration, default N=9=2K+1, N17 and half step refinement; initial rate quadrature N256 separately. Initial states and parameters investigator-selected. Width .12 exact node fixed controls for j=2,3,4 compare independent local versus coherent contacts. Local model long-term extinction theorem holds for finite truncation even with moving centers, while coherent protected states depend on channel architecture. Random profile coherent control can be asymmetric and is not guaranteed to preserve center node. One broadband start only, not statistical evidence. Random profiles generated separately for each run (not paired weights); do not infer relative trajectory effect from those two random controls. No continuum convergence, lab test, outgoing wave field, autonomous formation of contact widths, logarithmic spectrum or RH proof. Next: retire passive contact nodal selection as arithmetic generator; test a reciprocal finite-mass coherent receiver with internal degrees of freedom and independently calibrated bandwidth, distinguishing a true outgoing field from a phenomenological damping channel, only if manager confirms no overlap with PG/zero-exclusion lanes.

Exact executed standalone Node code:

~~~javascript
function experiment(){
 let seed=511203;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const sinc=x=>x===0?1:Math.sin(x)/x;
 function run({K=4,j=3,w=.1,N=9,kind="local",profile="uniform",disp=0,power=2,gam=.12,kap=.4,zeta=.15,M=.18,angles=[.1,Math.PI/3-.08],fixed=false,T=160,dt=.02,broad=false}={}){
  const n=2*K,b=2*n,L=b+4,d=L+3,omega=Array.from({length:n},(_,i)=>{let k=1+(i>>1);return k**power+disp*k**4});
  let y=new Float64Array(d);y[b]=angles[0];y[b+1]=angles[1];if(broad){for(let i=0;i<n;i++)y[n+i]=(rng()-.5)/Math.sqrt(n)}else y[n+2*j-1]=1;
  let off=Array.from({length:N},(_,i)=>w*(2*(i+.5)/N-1)),weights=off.map(x=>profile==="random"?.3+rng():profile==="triangular"?1-Math.abs(x)/(w||1):1),sum=weights.reduce((a,b)=>a+b);weights=weights.map(x=>x/sum);
  let cs=off.map(x=>Array.from({length:K},(_,i)=>Math.cos((i+1)*x))),ss=off.map(x=>Array.from({length:K},(_,i)=>Math.sin((i+1)*x)));
  const basis=new Float64Array(n),avg=new Float64Array(n),c=new Float64Array(K),s=new Float64Array(K);
  function evaluate(y,dy){
   let E=0,J=0,V=0,slide=0,loss=0;
   for(let i=0;i<n;i++){E+=.5*(y[n+i]**2+omega[i]*y[i]**2);if(dy){dy[i]=y[n+i];dy[n+i]=-omega[i]*y[i]}if(!(i%2))J+=(1+(i>>1))*(y[i]*y[n+i+1]-y[i+1]*y[n+i])}
   let H=E;
   for(let a=0;a<2;a++){
    let th=y[b+a],l=y[b+2+a],v=fixed?0:l/M;H+=.5*M*v*v;J+=fixed?0:l;slide+=zeta*v*v;let torque=0;
    for(let h=0;h<K;h++){c[h]=Math.cos((h+1)*th);s[h]=Math.sin((h+1)*th)}
    function contact(B,W){let U=0,Ut=0,Ux=0;for(let h=0;h<K;h++){let i=2*h;U+=B[i]*y[i]+B[i+1]*y[i+1];Ut+=B[i]*y[n+i]+B[i+1]*y[n+i+1];Ux+=(h+1)*(-B[i+1]*y[i]+B[i]*y[i+1])}let D=Ut+v*Ux,F=W*(kap*U+gam*D);V+=W*kap*U*U/2;loss+=W*gam*D*D;torque-=F*Ux;if(dy)for(let i=0;i<n;i++)dy[n+i]-=F*B[i]}
    avg.fill(0);
    for(let p=0;p<N;p++){for(let h=0;h<K;h++){basis[2*h]=c[h]*cs[p][h]-s[h]*ss[p][h];basis[2*h+1]=s[h]*cs[p][h]+c[h]*ss[p][h]}if(kind==="local")contact(basis,weights[p]);else for(let i=0;i<n;i++)avg[i]+=weights[p]*basis[i]}
    if(kind==="coherent")contact(avg,1);
    if(dy){dy[b+a]=v;dy[b+2+a]=fixed?0:torque-zeta*v}
   }
   if(dy){dy[L]=loss;dy[L+1]=slide;dy[L+2]=fixed?0:-zeta*(y[b+2]+y[b+3])/M}
   return {E,H:H+V,J,loss,slide};
  }
  let initial=evaluate(y),k1=new Float64Array(d),k2=new Float64Array(d),k3=new Float64Array(d),k4=new Float64Array(d),z=new Float64Array(d),err=0,jerr=0,steps=Math.round(T/dt);dt=T/steps;
  for(let t=0;t<steps;t++){evaluate(y,k1);for(let i=0;i<d;i++)z[i]=y[i]+dt*k1[i]/2;evaluate(z,k2);for(let i=0;i<d;i++)z[i]=y[i]+dt*k2[i]/2;evaluate(z,k3);for(let i=0;i<d;i++)z[i]=y[i]+dt*k3[i];evaluate(z,k4);for(let i=0;i<d;i++)y[i]+=dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6;if(t%50===0||t===steps-1){let f=evaluate(y);err=Math.max(err,Math.abs(f.H+y[L]+y[L+1]-initial.H)/initial.H);if(!fixed)jerr=Math.max(jerr,Math.abs(f.J-initial.J-y[L+2])/Math.max(1,Math.abs(initial.J)))}}
  let f=evaluate(y);if(!Number.isFinite(err)||Math.max(err,jerr)>3e-5)throw Error("ledger "+JSON.stringify({err,jerr,disp,K,dt}));
  return {K,j,w,N,kind,profile,disp,power,gam,kap,zeta,M,angles,fixed,T,dt,broad,initialRate:initial.loss/initial.H,retained:f.E/initial.H,total:f.H/initial.H,heat:y[L]/initial.H,sliderHeat:y[L+1]/initial.H,finalAngles:[y[b],y[b+1]],err,jerr};
 }
 let rows=[];
 for(let j of [2,3,4])for(let kind of ["local","coherent"])rows.push(run({j,kind,w:.12,angles:[0,Math.PI/j],fixed:true,dt:.01}));
 for(let w of [0,.025,.1,.2])for(let kind of ["local","coherent"])rows.push(run({w,kind}));
 for(let profile of ["triangular","random"])for(let kind of ["local","coherent"])rows.push(run({profile,kind,w:.1}));
 rows.push(run({w:.1,disp:.03,dt:.01}),run({w:.1,power:1.7}),run({w:.1,broad:true}),run({w:.1,gam:0,kap:0,zeta:0}),run({w:.1,dt:.01,N:17}),run({w:.1,T:640}),run({w:.1,T:640,kind:"coherent"}));
 let rates=[];
 for(let j of [2,3,4])for(let w of [.001,.003,.01,.03,.1,.3]){let N=256,v=0;for(let i=0;i<N;i++)v+=Math.sin(j*w*(2*(i+.5)/N-1))**2/N;let calc=4*.12*v,exact=2*.12*(1-sinc(2*j*w));if(Math.abs(calc/exact-1)>3e-5)throw Error("rate");rates.push({j,w,calc,exact,ratio:exact/(4*.12*j*j*w*w/3)})}
 for(let i=0;i<6;i+=2){if(rows[i].retained>.95||Math.abs(rows[i+1].retained-1)>2e-5)throw Error("nodal control "+JSON.stringify(rows.slice(i,i+2)))}
 return {rows,rates};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Raw results:

~~~json
{
  "rows": [
    {
      "K": 4,
      "j": 2,
      "w": 0.12,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        1.5707963267948966
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 0.00900091712673043,
      "retained": 0.48782933415691343,
      "total": 0.4878731594707349,
      "heat": 0.5121268319850639,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        1.5707963267948966
      ],
      "err": 8.544201124394135e-9,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 2,
      "w": 0.12,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        1.5707963267948966
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 3.538896272811546e-33,
      "retained": 0.9999999857784966,
      "total": 0.9999999857784966,
      "heat": 1.4352564229146819e-31,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        1.5707963267948966
      ],
      "err": 1.4221503419342696e-8,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.12,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        1.0471975511965976
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 0.019970486286845616,
      "retained": 0.20427317866465075,
      "total": 0.20430906549623948,
      "heat": 0.7956908659394648,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        1.0471975511965976
      ],
      "err": 6.856429568546929e-8,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.12,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        1.0471975511965976
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 2.6462277435880618e-33,
      "retained": 0.99999983801823,
      "total": 0.99999983801823,
      "heat": 1.6110516473951305e-31,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        1.0471975511965976
      ],
      "err": 1.6198176999715486e-7,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 4,
      "w": 0.12,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        0.7853981633974483
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 0.03481323431274157,
      "retained": 0.06000931755779117,
      "total": 0.06002563421249381,
      "heat": 0.9399741087437323,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        0.7853981633974483
      ],
      "err": 2.570437738214082e-7,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 4,
      "w": 0.12,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0,
        0.7853981633974483
      ],
      "fixed": true,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 1.4444474582904267e-33,
      "retained": 0.9999990899602387,
      "total": 0.9999990899602387,
      "heat": 9.466750417201918e-32,
      "sliderHeat": 0,
      "finalAngles": [
        0,
        0.7853981633974483
      ],
      "err": 9.100397613259759e-7,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 3,
      "w": 0,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.034520335477324526,
      "retained": 0.9284569314771242,
      "total": 0.9284640302561971,
      "heat": 0.06255328929154132,
      "sliderHeat": 0.008977800806784852,
      "finalAngles": [
        0.004086327765414665,
        1.061693685135037
      ],
      "err": 0.00000487964547668529,
      "jerr": 3.4628742627291348e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03452033547732454,
      "retained": 0.9284569314771272,
      "total": 0.9284640302562001,
      "heat": 0.06255328929154222,
      "sliderHeat": 0.008977800806785029,
      "finalAngles": [
        0.004086327765413454,
        1.0616936851350365
      ],
      "err": 0.0000048796454726884875,
      "jerr": 3.4628742271673035e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.025,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03528054019506382,
      "retained": 0.8708031417323008,
      "total": 0.870854425942498,
      "heat": 0.12120292705599647,
      "sliderHeat": 0.007937937064560288,
      "finalAngles": [
        0.006153731988704251,
        1.059459827438913
      ],
      "err": 0.000004709936945346271,
      "jerr": 3.321500754288869e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.025,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03445645596878906,
      "retained": 0.9292643390061914,
      "total": 0.9292709666471026,
      "heat": 0.06186237951432202,
      "sliderHeat": 0.008861771903495925,
      "finalAngles": [
        0.004188320750803461,
        1.0616163923778572
      ],
      "err": 0.000004881935079414923,
      "jerr": 3.4627385546068777e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.04648577796854159,
      "retained": 0.3150122794800425,
      "total": 0.3150136172385845,
      "heat": 0.6808130560507623,
      "sliderHeat": 0.004170480828575305,
      "finalAngles": [
        0.010008655619969694,
        1.0571238182459184
      ],
      "err": 0.0000028458820778842764,
      "jerr": 2.812321304784807e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03350948224338787,
      "retained": 0.9394955315421454,
      "total": 0.9394978603452081,
      "heat": 0.05309985325536992,
      "sliderHeat": 0.007397374285077545,
      "finalAngles": [
        0.005586269207170446,
        1.0605114928251989
      ],
      "err": 0.000004912114344390872,
      "jerr": 3.4758210318741774e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.2,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.07993024171707706,
      "retained": 0.014659492038438018,
      "total": 0.01479932743227411,
      "heat": 0.9828549207983122,
      "sliderHeat": 0.0023448032484293365,
      "finalAngles": [
        0.011110278070961972,
        1.056087683890336
      ],
      "err": 9.485209844228848e-7,
      "jerr": 2.2928349573878004e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.2,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.030617032014745298,
      "retained": 0.9575681989578892,
      "total": 0.9575685650798809,
      "heat": 0.037581367717839466,
      "sliderHeat": 0.004845093747167535,
      "finalAngles": [
        0.00835229274651869,
        1.0580949812660676
      ],
      "err": 0.000004973455112078362,
      "jerr": 3.667342119762808e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "triangular",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.040680282225678724,
      "retained": 0.5365954301502157,
      "total": 0.536671013767736,
      "heat": 0.4581727451199847,
      "sliderHeat": 0.00515257504269509,
      "finalAngles": [
        0.009729651127628443,
        1.057165300465529
      ],
      "err": 0.000003666069584351561,
      "jerr": 2.9694723083649086e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "coherent",
      "profile": "triangular",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03400004659593368,
      "retained": 0.9345778010654194,
      "total": 0.9345818201892135,
      "heat": 0.0573134185880747,
      "sliderHeat": 0.008099863905463073,
      "finalAngles": [
        0.004890224994259734,
        1.0610717773163396
      ],
      "err": 0.000004897317248730992,
      "jerr": 3.4655642867139486e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "random",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.04462945650621735,
      "retained": 0.38148236637575705,
      "total": 0.381498568523451,
      "heat": 0.6140243656923099,
      "sliderHeat": 0.0044739569937162806,
      "finalAngles": [
        0.009890143354423215,
        1.0570766749367226
      ],
      "err": 0.0000031087905227877854,
      "jerr": 3.7696433684118605e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "coherent",
      "profile": "random",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.033788437619652986,
      "retained": 0.9389960937433073,
      "total": 0.93899964026356,
      "heat": 0.05355210580053728,
      "sliderHeat": 0.0074433437122966625,
      "finalAngles": [
        0.00546126075370905,
        1.060234258502831
      ],
      "err": 0.000004910223606047204,
      "jerr": 4.76195643925011e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0.03,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 0.04648577796854159,
      "retained": 0.3173254193111589,
      "total": 0.31785699905045667,
      "heat": 0.6799153924399688,
      "sliderHeat": 0.002227431736004521,
      "finalAngles": [
        0.01021330300269397,
        1.0569453765957293
      ],
      "err": 1.7677357000422944e-7,
      "jerr": 1.4415694649397916e-10
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 1.7,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.04648577796854159,
      "retained": 0.18317254346868336,
      "total": 0.18329205448875946,
      "heat": 0.7703254490073266,
      "sliderHeat": 0.04638167834124822,
      "finalAngles": [
        0.01214658283728261,
        1.0559289955091185
      ],
      "err": 8.181626657277619e-7,
      "jerr": 1.409559460471832e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": true,
      "initialRate": 0.6438873639118969,
      "retained": 0.004513818682522362,
      "total": 0.004534304309911873,
      "heat": 0.9948392914350251,
      "sliderHeat": 0.0006258851536860429,
      "finalAngles": [
        0.0831576177876946,
        0.9840402462932405
      ],
      "err": 5.191013769657877e-7,
      "jerr": 4.6080131708949105e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0,
      "kap": 0,
      "zeta": 0,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0,
      "retained": 0.9999948183462309,
      "total": 0.9999948183462309,
      "heat": 0,
      "sliderHeat": 0,
      "finalAngles": [
        0.1,
        0.9671975511965977
      ],
      "err": 0.000005181653769059658,
      "jerr": 0
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 17,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 160,
      "dt": 0.01,
      "broad": false,
      "initialRate": 0.046588937941035524,
      "retained": 0.31203774662260275,
      "total": 0.31203882311165604,
      "heat": 0.6838028881288338,
      "sliderHeat": 0.004158206035898954,
      "finalAngles": [
        0.010010972682917047,
        1.0571229941818454
      ],
      "err": 8.272361118333293e-8,
      "jerr": 6.527280061938145e-11
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "local",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 640,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.04648577796854159,
      "retained": 0.011173343625743805,
      "total": 0.011174137302422569,
      "heat": 0.9846508091533394,
      "sliderHeat": 0.004170864775485479,
      "finalAngles": [
        0.010028210387459104,
        1.057169322331497
      ],
      "err": 0.000004188768752633187,
      "jerr": 2.81479564897032e-9
    },
    {
      "K": 4,
      "j": 3,
      "w": 0.1,
      "N": 9,
      "kind": "coherent",
      "profile": "uniform",
      "disp": 0,
      "power": 2,
      "gam": 0.12,
      "kap": 0.4,
      "zeta": 0.15,
      "M": 0.18,
      "angles": [
        0.1,
        0.9671975511965977
      ],
      "fixed": false,
      "T": 640,
      "dt": 0.02,
      "broad": false,
      "initialRate": 0.03350948224338787,
      "retained": 0.9365982413251152,
      "total": 0.9365985707996123,
      "heat": 0.0555948405579775,
      "sliderHeat": 0.007787107484035783,
      "finalAngles": [
        0.00928824024460313,
        1.056536834182871
      ],
      "err": 0.000019481158374468066,
      "jerr": 3.5182951687120524e-9
    }
  ],
  "rates": [
    {
      "j": 2,
      "w": 0.001,
      "calc": 6.399897224012362e-7,
      "exact": 6.399994879924264e-7,
      "ratio": 0.9999991999881661
    },
    {
      "j": 2,
      "w": 0.003,
      "calc": 0.0000057598706396265295,
      "exact": 0.000005759958528113173,
      "ratio": 0.9999928000196483
    },
    {
      "j": 2,
      "w": 0.01,
      "calc": 0.0000639939038929363,
      "exact": 0.00006399488019503963,
      "ratio": 0.9999200030474942
    },
    {
      "j": 2,
      "w": 0.03,
      "calc": 0.0005755766541771228,
      "exact": 0.0005755854221612644,
      "ratio": 0.9992802468077506
    },
    {
      "j": 2,
      "w": 0.1,
      "calc": 0.006348899541945151,
      "exact": 0.006348994614809706,
      "ratio": 0.9920304085640165
    },
    {
      "j": 2,
      "w": 0.3,
      "calc": 0.053591500158989884,
      "exact": 0.053592182806554735,
      "ratio": 0.9304198403915754
    },
    {
      "j": 3,
      "w": 0.001,
      "calc": 0.0000014399754354778063,
      "exact": 0.0000014399974080081534,
      "ratio": 0.9999982000056621
    },
    {
      "j": 3,
      "w": 0.003,
      "calc": 0.000012959592306391799,
      "exact": 0.000012959790049622555,
      "ratio": 0.9999838001251968
    },
    {
      "j": 3,
      "w": 0.01,
      "calc": 0.00014397188627408627,
      "exact": 0.00014397408222160734,
      "ratio": 0.9998200154278287
    },
    {
      "j": 3,
      "w": 0.03,
      "calc": 0.0012938824301235827,
      "exact": 0.0012939020989010963,
      "ratio": 0.9983812491520806
    },
    {
      "j": 3,
      "w": 0.1,
      "calc": 0.014142803863603807,
      "exact": 0.014143010641985834,
      "ratio": 0.9821535168045715
    },
    {
      "j": 3,
      "w": 0.3,
      "calc": 0.11015257930910796,
      "exact": 0.11015364921624063,
      "ratio": 0.8499509970388938
    },
    {
      "j": 4,
      "w": 0.001,
      "calc": 0.000002559952745929143,
      "exact": 0.0000025599918080043694,
      "ratio": 0.9999968000017067
    },
    {
      "j": 4,
      "w": 0.003,
      "calc": 0.000023038984928348748,
      "exact": 0.000023039336457122418,
      "ratio": 0.9999712003959385
    },
    {
      "j": 4,
      "w": 0.01,
      "calc": 0.00025591419039722695,
      "exact": 0.00025591809248192376,
      "ratio": 0.9996800487575147
    },
    {
      "j": 4,
      "w": 0.03,
      "calc": 0.002297338753141173,
      "exact": 0.002297373572865409,
      "ratio": 0.997123946556167
    },
    {
      "j": 4,
      "w": 0.1,
      "calc": 0.024792822458215347,
      "exact": 0.024793172730143167,
      "ratio": 0.9684833097712174
    },
    {
      "j": 4,
      "w": 0.3,
      "calc": 0.17245269248672074,
      "exact": 0.17245368194488492,
      "ratio": 0.7484968834413409
    }
  ]
}
~~~
