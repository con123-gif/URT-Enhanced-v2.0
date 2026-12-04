# PA59 — Matched static response and arbitrarily delayed autonomous phase correlation

2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite harmonic mediators and rested rotor preparations; P1/G1 OPEN. No new fundamental law claim.

Preflight: root AGENTS 8db0201d; RESEARCH_STATE cb6b54a1 opening; RESEARCH_LOG 8b070977 latest opening; protocol ca67d897; continuity 61459cfd; BOARD M59 4a949ad8; prior AUDIT_PA58 d788e753; OBLIGATIONS I58 19ce0dfa; CERTIFICATION C65 273870c0 (tail, label not independently confirmed). Keyword check of board, LOG_TIME 0e476ebd, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, CONE_ENERGY 66f5f61a: earlier tree static compliance and spectral moment readouts are distinct; M59 already gives fourth/sixth-order phase correlation. No arbitrary-order matched-static phase correlation theorem found in sampled records. Full historical recovery and auxiliary I54/C60/X59 not complete. Latest separate native orchestrator PASS 05:36:01 UTC, run 47272661227, f9c3c3b; not this calculation. No external literature novelty claim.

## Independent review

M59 ACCEPT scoped: direct Taylor substitution verifies x=-gx cos(f0)t²/(2mx)+gx kx cos(f0)t⁴/(24mx²)+O(t⁶), f shift starts t⁴. The reported sixth-order coefficient sign is correct. Average cos(2f) gives factor 1/48 at fourth order and -1/1440 at sixth order with the stated A,B. Zero H per shot is a choice of additive reference, NOT zero positive physical energy above the ground state; common static minima match in the equal-compliance harmonic case. Lower bound and global existence follow from completing squares, compact phase, and energy controlling all displacements and velocities. Odd moments vanish by sign-flip symmetry. For radial isotropic dynamics x,y remain parallel to the initial rotor coupling vector by uniqueness; no torque. Not spontaneous symmetry breaking of an isotropic Hamiltonian, equilibrium selection, or phase locking. M58 original comparison matches mean energy, not shot energy; PA58 strengthens that separately. C65 cycle parity remains a prepared classical higher-order observable; no implication for quantum mixtures evolved by a common linear channel.

I58 ACCEPT: for balanced b, Dc=b solvable on ring; choosing mass-centered c gives exact combined translation charge C=P+epsilon c^T p. S=Mq+epsilon c^T m x obeys Sdot=C. Decompose x into center, epsilon c q, mass-centered u. Since Du=r, |u_j|<=sum|r_j|<=sqrt(2HR); the stated displacement residual and finite N drift follow. Nonzero sum b fixes q via summed strain; Cauchy-Schwarz gives confinement. Matched b initial energies equal only with the specified initial q=0 and same other variables; charges need not match. No convergence of instantaneous velocity nor uniform thermodynamic limit proved. I58 simulations not independently replayed.

## New exact scoped result: response measure determines onset order

Replace each M59 axis by any finite collection of independent stable harmonic mediators. In physical units, for relative phase f and inertia mu>0, Hamiltonian
H=p²/(2mu)+sum_i [px_i²/(2mx_i)+kx_i x_i²/2+gx_i x_i cos f]+sum_i [py_i²/(2my_i)+ky_i y_i²/2+gy_i y_i sin f].
All masses and stiffnesses positive; real couplings; no externally driven phase, damping, primes, fitted data or zeta. Rest all mediators and rotor at t=0; initial f0 uniform. H=0 shotwise in this reference. Completing squares bounds the energy below, and gives global finite-system flow.

Define finite positive measures nu_x=sum_i (gx_i²/mx_i) delta_(kx_i/mx_i), and nu_y similarly. Let lambda denote squared angular frequency. Define M_aj=int lambda^j dnu_a for j>=-1 and response R_a(t)=int (1-cos(sqrt(lambda)t))/lambda dnu_a. Static relaxed phase potential = -(M_x,-1 cos² f+M_y,-1 sin² f)/2. M_j has units energy/time^(2j+2), M_-1 energy. With f frozen, torque is exactly -(R_x-R_y)cos(f0)sin(f0); without freezing, eliminate mediators by their retarded sine Green functions. If j>=0 is first unequal moment, Taylor expansion of R_x-R_y begins (-1)^j Delta M_j t^(2j+2)/(2j+2)!.

Backreaction is controlled, not omitted. Write delta=f-f0. For t in a sufficiently small compact interval, |sin(f)-sin(f0)| and |cos(f)-cos(f0)| <= |delta|. Duhamel mediator response deviations from the frozen trajectory are O(t² sup_[0,t]|delta|), since |sin(wu)/w|<=u. Their effect on torque plus the current-angle factor is also O(t² sup|delta|). Twice integrating and using zero rotor velocity gives sup|delta| <= C t^(2j+4)+C' t^4 sup|delta| with phase-uniform constants; absorb for small t. Hence delta=O(t^(2j+4)), and the backreaction error in delta is O(t^(2j+8)). Including next linear response Taylor term yields the uniform expansion
delta = -(-1)^j Delta M_j cos(f0)sin(f0) t^(2j+4)/(mu (2j+4)!) + O(t^(2j+6)).
Average with uniform f0, using E cos²(f0)sin²(f0)=1/8:
C2(t)=E cos(2f(t)) = (-1)^j Delta M_j t^(2j+4)/(2 mu (2j+4)!) + O(t^(2j+6)).
This includes M59 j=0 and j=1. It is exact leading order, not numerical extrapolation. If nu_x=nu_y, frozen f is an exact solution of the coupled equations and remains frozen by uniqueness. Conversely if nu_x != nu_y, the finite signed measure has some unequal nonnegative moment (Vandermonde invertible on the union of distinct supports), hence C2 is nonzero for sufficiently small positive times. Thus exact local-in-time C2 null is equivalent to equality of the entire coupling-weighted spectral measures in this model, NOT equality of static susceptibility or a finite prescribed list of moments. All odd moments vanish by common sign flip, regardless of moments matched. Does not generalize automatically to infinite measures, unbounded frequency, prepared bath velocities, cross-coupled anharmonic mediators or nonuniform rotor preparation.

## Constructive arbitrary delay with positive passive materials

Take n+1 distinct positive squared frequencies lambda_0,...,lambda_n for any n>=1. In dimensionless units define b_i=1/prod_(l != i)(lambda_i-lambda_l). Lagrange interpolation of polynomials of degree <=n, comparing coefficient of degree n, gives sum_i b_i lambda_i^k=0 for k=0,...,n-1 and =1 for k=n. Set signed measure weights w_i=lambda_i b_i/B, B=sum_(b_i>0)b_i>0. Assign positive w_i to x axis and absolute negative w_i to y; all oscillator weights nonnegative, realized by unit masses, k=lambda_i, g=sqrt(weight). Allow zero-coupled modes for equal dimension. Both static inverse moments equal one; ordinary moments j=0,...,n-2 match exactly; Delta M_(n-1)=1/B. Consequently C2 begins at order 2n+2, nonzero coefficient (-1)^(n-1)/(2 mu B (2n+2)!). This is a constructive counterexample for ANY finite-order response-moment diagnostic of exact autonomous correlation suppression, even with matched static potential and energy on each shot. The frequencies and couplings are independently specified material controls, deliberately moment-matched; not dynamically chosen by the system. No claim of emergent arithmetic or arbitrary-delay at a fixed sensitivity or fixed physical bandwidth. The actual transient rotor correlations are generated by reciprocal autonomous dynamics rather than encoded as initial phases. No asymptotic synchronization conclusion.

Lab discriminator: independently calibrate passive oscillator resonances, static compliance and coupling weights, then match inverse and first few positive moments using this construction. Reset two rotors to independent uniform angles and the receivers to rest. Measure second circular moment vs time after common release, including axis swap (sign reversal), identical spectral measure null and independent nonuniform frequency controls. The first nonzero Taylor order distinguishes full response anisotropy from static or low-order matching. Use stable difference-of-cosines readout referenced to initial angle; actual noise, temperature, friction, finite resolution, transducer losses and imperfect moment matching can swamp high-order effects. A mismatch at lower order eventually dominates as t->0. Measurement of tiny effects in simulation is not a lab demonstration.

## Executed local JS certificate

32 equally spaced shifted angles (deterministic quadrature, not random samples), n=2,3,4, uniform-spacing/power-law/seeded randomized squared-frequency controls; matched, axis-swapped and identical response controls; RK4 dt=.002,.001 to t=1.4. Unit scales t0,E0,ell, masses E0 t0²/ell², inertia E0 t0², couplings E0/ell. mu=1. No arithmetic values in model. Two executions, all assertions passed locally. Observables subtract the exactly zero initial quadrature average by the stable trigonometric difference formula. Numerical discrepancies are sampled, not rigorous validated enclosures; the early coefficient error includes higher physical Taylor terms. No independent CI replay.

~~~json
{
  "trajectories": 1728,
  "maxMoment": 1.4210854715202004e-14,
  "maxE": 3.3313629632658603e-14,
  "maxOdd": 1.5612511283791264e-16,
  "maxNull": 1.2801502877524615e-17,
  "maxSwap": 7.48099499014998e-18,
  "maxRefine": 1.3843787227685311e-13,
  "maxEarly": 0.0148464645692995,
  "rows": [
    {
      "n": 2,
      "kind": "uniform",
      "control": "matched",
      "dt": 0.001,
      "pred": -0.0006944444444444445,
      "obs": [
        -5.013454677343533e-7,
        -0.000010556493155330148,
        -0.004084316222241299
      ]
    },
    {
      "n": 2,
      "kind": "power",
      "control": "matched",
      "dt": 0.001,
      "pred": -0.0017353293098324606,
      "obs": [
        -0.000001249487197612818,
        -0.000026183403637500797,
        -0.009576188681649838
      ]
    },
    {
      "n": 2,
      "kind": "random",
      "control": "matched",
      "dt": 0.001,
      "pred": -0.0004261156106895305,
      "obs": [
        -3.0729322132842605e-7,
        -0.000006457837957292062,
        -0.002442928969624263
      ]
    },
    {
      "n": 3,
      "kind": "uniform",
      "control": "matched",
      "dt": 0.001,
      "pred": 0.000018601190476190478,
      "obs": [
        1.208184341965225e-9,
        7.062775881687467e-8,
        0.00021436314680319346
      ]
    },
    {
      "n": 3,
      "kind": "power",
      "control": "matched",
      "dt": 0.001,
      "pred": 0.00008848728266189104,
      "obs": [
        5.726083833896694e-9,
        3.324917936951559e-7,
        0.0009354682491766864
      ]
    },
    {
      "n": 3,
      "kind": "random",
      "control": "matched",
      "dt": 0.001,
      "pred": 0.000013517465225079903,
      "obs": [
        8.771001259194139e-10,
        5.117912486833095e-8,
        0.00015195540847205333
      ]
    },
    {
      "n": 4,
      "kind": "uniform",
      "control": "matched",
      "dt": 0.001,
      "pred": -4.133597883597864e-7,
      "obs": [
        -2.415843616372523e-12,
        -3.9215971053881467e-10,
        -0.000009343180434402413
      ]
    },
    {
      "n": 4,
      "kind": "power",
      "control": "matched",
      "dt": 0.001,
      "pred": -0.000004062707544725397,
      "obs": [
        -2.3633727246583716e-11,
        -3.804362213231548e-9,
        -0.0000826152209502963
      ]
    },
    {
      "n": 4,
      "kind": "random",
      "control": "matched",
      "dt": 0.001,
      "pred": -3.976004394514626e-7,
      "obs": [
        -2.3213309806965925e-12,
        -3.7610982713877774e-10,
        -0.000008769613123472383
      ]
    }
  ]
}
~~~

Exact executed certificate (save as pa59.js then node pa59.js):
~~~javascript
const experiment = function(){
 const sum=a=>a.reduce((s,x)=>s+x,0), fac=n=>{let v=1;for(let i=2;i<=n;i++)v*=i;return v}, assert=(b,m)=>{if(!b)throw Error(m)};
 let seed=590204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 let rows=[],maxE=0,maxMoment=0,maxNull=0,maxOdd=0,maxSwap=0,maxRefine=0,maxEarly=0,trajectories=0;
 for(const n of [2,3,4])for(const kind of ["uniform","power","random"]){
  let L=Array.from({length:n+1},(_,i)=>kind==="uniform"?1+i:kind==="power"?(1+i)**1.3:1+i+.5*rnd()), b=L.map((x,i)=>1/L.reduce((p,y,j)=>i===j?p:p*(x-y),1)), scale=sum(b.map(v=>Math.max(v,0))), w=b.map((v,i)=>v*L[i]/scale);
  let X=w.map(v=>Math.max(v,0)),Y=w.map(v=>Math.max(-v,0));
  for(let j=-1;j<n-1;j++)maxMoment=Math.max(maxMoment,Math.abs(sum(w.map((v,i)=>v*L[i]**j))));
  let M=sum(w.map((v,i)=>v*L[i]**(n-1))),pred=(-1)**(n-1)*M/(2*fac(2*n+2));
  assert(Math.abs(M*scale-1)<1e-10,"barycentric");
  for(const control of ["matched","swapped","null"])for(const dt of [.002,.001]){
   let U=control==="swapped"?Y:X,V=control==="swapped"?X:control==="null"?X:Y;
   let g=U.map(Math.sqrt),h=V.map(Math.sqrt),N=L.length,obs=[0,0,0],odd=[0,0,0],ts=[.3,.5,1.4],ns=32;
   for(let j=0;j<ns;j++){
    let f0=2*Math.PI*(j+.37)/ns,co0=Math.cos(f0),si0=Math.sin(f0),z=new Array(2+4*N).fill(0);
    function calc(z,deriv){
     let f=f0+z[0],c=Math.cos(f),s=Math.sin(f),F=0,E=z[1]**2/2,d=[z[1],0];
     for(let i=0;i<N;i++){let x=z[2+i],y=z[2+N+i],u=z[2+2*N+i],v=z[2+3*N+i];F+=g[i]*x*s-h[i]*y*c;E+=(u*u+v*v+L[i]*(x*x+y*y))/2+g[i]*x*c+h[i]*y*s;}
     if(!deriv)return E;
     d[1]=F;for(let i=0;i<2*N;i++)d.push(z[2+2*N+i]);for(let i=0;i<N;i++)d.push(-L[i]*z[2+i]-g[i]*c);for(let i=0;i<N;i++)d.push(-L[i]*z[2+N+i]-h[i]*s);return d;
    }
    const plus=(a,b,k)=>a.map((v,i)=>v+k*b[i]);trajectories++;
    for(let it=0;it<=Math.round(1.4/dt);it++){
     if(it%10===0)maxE=Math.max(maxE,Math.abs(calc(z,false)));
     for(let k=0;k<ts.length;k++)if(it===Math.round(ts[k]/dt)){
      obs[k]+=-2*Math.sin(2*f0+z[0])*Math.sin(z[0])/ns;
      odd[k]+=Math.cos(f0+z[0])/ns;
     }
     if(it===Math.round(1.4/dt))break;
     let a=calc(z,true),b=calc(plus(z,a,dt/2),true),c=calc(plus(z,b,dt/2),true),d=calc(plus(z,c,dt),true);z=z.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);
    }
   }
   maxOdd=Math.max(maxOdd,...odd.map(Math.abs));
   if(control==="null")maxNull=Math.max(maxNull,...obs.map(Math.abs));
   else maxEarly=Math.max(maxEarly,Math.abs(obs[0]/((control==="swapped"?-pred:pred)*ts[0]**(2*n+2))-1));
   rows.push({n,kind,control,dt,pred,obs});
  }
 }
 for(let i=0;i<rows.length;i+=6){
  for(let j=0;j<6;j+=2)maxRefine=Math.max(maxRefine,...rows[i+j].obs.map((v,k)=>Math.abs(v-rows[i+j+1].obs[k])));
  maxSwap=Math.max(maxSwap,...rows[i+1].obs.map((v,k)=>Math.abs(v+rows[i+3].obs[k])));
 }
 assert(maxMoment<1e-10&&maxE<1e-8&&maxOdd<1e-12&&maxNull<1e-12&&maxSwap<1e-12&&maxRefine<1e-8&&maxEarly<.15,"final "+JSON.stringify({maxMoment,maxE,maxOdd,maxNull,maxSwap,maxRefine,maxEarly}));
 return {trajectories,maxMoment,maxE,maxOdd,maxNull,maxSwap,maxRefine,maxEarly,rows:rows.filter(r=>r.control==="matched"&&r.dt===.001)};
};
console.log(JSON.stringify(experiment(),null,2));
~~~

Manager handoff: accept M59/I58 at stated scope. PA59 closes the finite harmonic response-measure criterion and arbitrary finite-order delay counterexample; does not generate prime statistics or establish fundamental RH physics. This is a model-specific extension of ordinary passive response, not a substantial fundamental discovery or decisive broad falsification. No user notification. RESUME HERE: move beyond moment-prepared material controls to a genuinely autonomous mediator whose local interaction creates the response weights and independently measurable temporal recurrence spectrum; audit manager's next candidate against PA59's full spectral-measure criterion rather than more static or low-order matching sweeps. Prior archive, board, physical gates, workflows and schedules unchanged.
