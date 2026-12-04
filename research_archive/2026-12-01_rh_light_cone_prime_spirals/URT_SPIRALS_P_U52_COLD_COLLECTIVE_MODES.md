# P-U52 — Conservative continuous-coordinate neutral charge oscillations
2026-12-04. Manager handoff. P1/G1 OPEN. Resume U51 (8b6a910ec2414679e75c456debe4608a9191ad17), equilibrium screening, U50 isolated pair, U48–49 logarithmic confinement. Read root AGENTS, leading state and log, research/continuity protocols, latest BOARD through M58 (43b1464a7e7bfebd086864f04786c4e07c3abc12), URT_SPIRALS bf50a2e6, SPIRAL_INTERACTIONS 63cdcb79, SPIRAL_COMPUTATION b5cf0ec0 leading sections; not exhaustive auxiliary/conversation recovery. Local project AGENTS path 404. Separate Cathedral CI PASS 456a1c7 run 47262731978 at 04:16:47 UTC, not validation of this experiment. User mission supersedes Cathedral queue. Preserve U51, no board/gate/workflow/registry changes. This is a single final checkpoint, not a native Cathedral calculation.

## Physical question
Can the neutral system produce a collective frequency threshold by its own conservative dynamics, without inserting zeta or primes? A prepared cold neutral configuration permits a discriminating test against ordinary plasma dispersion. U51 was canonical Monte Carlo, not dynamical; this model is not a continuation of its sampled equilibrium. Use continuous positions on a square periodic torus; all charge coordinates mobile, equal mass, instantaneous reciprocal smooth electrostatic Fourier force (NOT relativistic field propagation).

Dimensionless length unit a0, energy unit E0, mass m0, time unit a0 sqrt(m0/E0). Set mass=1. Area A=L². Charges q_i=±1, N/2 of each. Fourier wavevector h=2pi(a,b)/L; retain symmetric square integer cutoff, omit zero. Define rho_h=sum q_i exp(-i h·r_i), K(h)=2pi g exp(-s |h|²)/|h|^(2 alpha), where s is smoothing length squared in dimensionless units, g is dimensionless strength, alpha=1 baseline, alternatives .75 and 1.25 are fractional-kernel controls rather than standard electrostatics. Hamiltonian H=sum |v_i|²/2 + (1/(2A)) sum K |rho_h|². Direct force is negative gradient; half-plane implementation accounts for conjugate modes. Energy and total momentum conserved exactly by continuous dynamics, charge continuity d rho_h/dt=-i h·sum q_i v_i exp(-i h·r_i). No prime, zeta, golden angle, imposed dielectric, external drive or fit. Physical frequencies multiply by sqrt(E0/m0)/a0. Translation symmetry implies sum_i force_i=0 even at finite Fourier cutoff. Neutral self-energy constant included, overlap configurations have zero potential.

## Exact cold-state prediction and its scope
At coincident plus/minus pairs at arbitrary centers R_j, rho_h=0. They are exact static configurations with zero potential, not a demonstration of self-assembly. For small displacements u_j^±, delta rho_h=-i sum_j h·(u_j^+-u_j^-) exp(-i h·R_j). The quadratic potential is (1/(2A)) sum K |delta rho_h|², hence a positive semidefinite Hessian, even in disordered paired configurations. All pair-common displacements are null to linear order. This is stability in the quadratic sense only: no strict coercivity, no nonlinear dynamical stability claim. For a square M x M array, set u_j^±=±d exp(i k·R_j) with k=2pi(m,0)/L. Linearized acceleration for the relative polarization is -D(k)d, where D(k)=(N/A) sum over retained h=k+G of K(h) h h^T and G are reciprocal lattice vectors 2pi M(a,b)/L. Derive by substituting delta rho and summing exp(i(k-h)·R_j), which vanishes unless h congruent to k. Reflection across y makes D diagonal for this axial wave. Real cosine is allowed by the equivalent -k block. This includes both Nyquist aliases where present. Thus omega_x²=D_xx. With negligible aliases, omega²=2pi g n exp(-s k²) k^(2-2alpha), n=N/A. Ordinary alpha=1 has a low-k plasma gap in the alias-free approximation; exact finite-spacing aliases add positive corrections. Alpha=.75 tends to zero and alpha=1.25 diverges in that approximation, not a universal threshold. Limits at fixed lattice spacing and cutoff must be specified; for alpha=.75 nonnegligible aliases can leave a residual gap. No claim of universal 1/2, and changing density, mass, g or smoothing changes the physical gap. No logarithmic tower follows from this result. This is a cold electrostatic lattice calculation, standard plasma physics and not a novelty claim.

## Executed experiment
Velocity Verlet, T=40, initial stationary velocities and opposite small sinusoidal displacements, exact force from all retained Fourier modes. Project unwrapped displacement onto the prepared mode; frequency from consecutive downward zero crossings, not a fitted spectrum. Compare exact finite lattice linear frequency, alias-free estimate, initial force curvature, alternative kernels, lower density, larger same-density torus, random paired centers and zero-coupling null. Relative energy drift normalized by initial energy; momentum and net force absolute units; continuity residual measured by centered time differences of rho vs independent Fourier current at previous step and normalized by N*k*eps*max(omegaLinear,1e-10). Leakage is norm of the residual displacement relative to initial modal displacement; includes zero-frequency/common center drift and nonlinear harmonics and is not an energy fraction. Random-control omegaLinear and continuum are reference numbers only, not a prediction for random positions. Combined dt/cutoff/amplitude refinement is not an isolated convergence test. Two complete deterministic executions in JS sandbox; no external CI execution claimed. All coded assertions passed. Numerical receipt:

~~~json
[
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": 0.7918343748027913,
    "omegaLinear": 0.7918213342494026,
    "omegaContinuum": 0.7595760681472703,
    "curv": 0.6269387136343159,
    "maxE": 0.00025078368909945987,
    "maxP": 7.26906230774246e-17,
    "maxNetF": 1.8810712134555322e-17,
    "maxContinuity": 5.1543656552753155e-9,
    "maxLeak": 6.722350155175273e-13,
    "ampMin": -0.0199999587469726,
    "ampMax": 0.02,
    "crossings": 5
  },
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 7,
    "dt": 0.02,
    "T": 40,
    "eps": 0.01,
    "g": 1,
    "random": false,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": 0.7918247356698438,
    "omegaLinear": 0.7918214712419654,
    "omegaContinuum": 0.7595760681472703,
    "curv": 0.6269706638209895,
    "maxE": 0.00006269754219394899,
    "maxP": 8.269820001641713e-18,
    "maxNetF": 8.376118580847788e-18,
    "maxContinuity": 3.230550984682518e-10,
    "maxLeak": 1.04795655179104e-12,
    "ampMin": -0.009999983081496288,
    "ampMax": 0.01,
    "crossings": 5
  },
  {
    "L": 16,
    "M": 4,
    "m": 2,
    "alpha": 1,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 32,
    "k": 0.7853981633974483,
    "omega": 0.6772913745599778,
    "omegaLinear": 0.6773124367245238,
    "omegaContinuum": 0.47824481482173514,
    "curv": 0.45867667896367076,
    "maxE": 0.0001834857140405769,
    "maxP": 2.636779944636036e-16,
    "maxNetF": 3.295982284065937e-17,
    "maxContinuity": 3.017249395774273e-8,
    "maxLeak": 7.986794184285887e-13,
    "ampMin": -0.019999989198998567,
    "ampMax": 0.02,
    "crossings": 5
  },
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 0.75,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": 0.6450826325616312,
    "omegaLinear": 0.6450852074532805,
    "omegaContinuum": 0.6012931335399985,
    "curv": 0.41609973465843997,
    "maxE": 0.0001664453883192309,
    "maxP": 1.5805315841010596e-17,
    "maxNetF": 1.3898152153997365e-17,
    "maxContinuity": 3.4214677695342803e-9,
    "maxLeak": 4.652169423677148e-13,
    "ampMin": -0.01999960938624537,
    "ampMax": 0.02,
    "crossings": 4
  },
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 1.25,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": 0.9831927992851366,
    "omegaLinear": 0.9831503836051367,
    "omegaContinuum": 0.9595250155366809,
    "curv": 0.9665297903690011,
    "maxE": 0.0003866228933782455,
    "maxP": 5.930342378431027e-17,
    "maxNetF": 3.291516345976084e-17,
    "maxContinuity": 7.944813837158384e-9,
    "maxLeak": 3.03096627673577e-13,
    "ampMin": -0.01999994750103198,
    "ampMax": 0.02,
    "crossings": 7
  },
  {
    "L": 24,
    "M": 6,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 7,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 72,
    "k": 0.2617993877991494,
    "omega": 0.8432984406570033,
    "omegaLinear": 0.8436113409773619,
    "omegaContinuum": 0.8275206998765313,
    "curv": 0.7116612664425623,
    "maxE": 0.00028461373378582466,
    "maxP": 1.4484941025286296e-16,
    "maxNetF": 1.05818133488738e-16,
    "maxContinuity": 2.4236809642109015e-8,
    "maxLeak": 0.5900194968012871,
    "ampMin": -0.02000831783412639,
    "ampMax": 0.020009427876227327,
    "crossings": 6
  },
  {
    "L": 16,
    "M": 3,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": false,
    "N": 18,
    "k": 0.39269908169872414,
    "omega": 0.6824945283424917,
    "omegaLinear": 0.6825057682107649,
    "omegaContinuum": 0.5696820511104528,
    "curv": 0.46578565054316956,
    "maxE": 0.00018630912031045163,
    "maxP": 1.0495080516409698e-16,
    "maxNetF": 2.5153513659284085e-17,
    "maxContinuity": 7.654355680698254e-9,
    "maxLeak": 0.11643525140829095,
    "ampMin": -0.019999967908148824,
    "ampMax": 0.02,
    "crossings": 5
  },
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 1,
    "random": true,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": 0.8466472631457856,
    "omegaLinear": 0.7918213342494026,
    "omegaContinuum": 0.7595760681472703,
    "curv": 0.6346204093238271,
    "maxE": 0.0002631414683587266,
    "maxP": 1.3618684161006886e-16,
    "maxNetF": 4.076830843332415e-17,
    "maxContinuity": 3.194963342058844e-8,
    "maxLeak": 1.0806598310504016,
    "ampMin": -0.018532015202226693,
    "ampMax": 0.020000000000000066,
    "crossings": 6
  },
  {
    "L": 16,
    "M": 4,
    "m": 1,
    "alpha": 1,
    "s": 2,
    "cut": 5,
    "dt": 0.04,
    "T": 40,
    "eps": 0.02,
    "g": 0,
    "random": false,
    "N": 32,
    "k": 0.39269908169872414,
    "omega": null,
    "omegaLinear": 0,
    "omegaContinuum": 0,
    "curv": 0,
    "maxE": 0,
    "maxP": 0,
    "maxNetF": 0,
    "maxContinuity": 0,
    "maxLeak": 1.0669780502714523e-14,
    "ampMin": 0.01999999999999979,
    "ampMax": 0.02,
    "crossings": 0
  }
]
~~~

Baseline measured omega=.7918343748 versus exact linear .7918213342 and alias-free .7595760681. Refined measured .7918247357, relative energy drift drops from .000250784 to .000062698. At m=2 alias-free .478245 misses measured .677291: lattice geometry correction is substantial, predicted .677312. At same n with larger torus omega=.843298; at lower n omega=.682495. Fractional controls .645083 and .983193; random paired centers produce .846647 projected zero-crossing estimate with leakage >1 (not a pure mode), while coupling-off control does not move. Maximum relative energy drift 0.0003866228933782455; max total momentum 2.636779944636036e-16; max net force 1.05818133488738e-16; max normalized continuity residual 3.194963342058844e-8. Larger torus also has substantial nonmodal displacement leakage ~.59, so frequency agreement alone is not evidence of stable single-mode confinement. Cold overlap and initial modulation are imposed; random control has one seed; no thermal ensemble, physical electromagnetic retardation, spontaneous structure, continuum/thermodynamic extrapolation or laboratory data. No emergent arithmetic spectrum or direct RH/golden spiral interaction. Do not infer RH, or count ordinary gap as a fundamental discovery. Scoped result: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite quadratic prediction; dynamic numerics provisional pending independent audit.

## Reproduce
Save as u52.js and run node u52.js. No dependencies beyond standard JavaScript. The exact executed function is below.
~~~javascript
function experiment(){
 const pi=Math.PI,tw=2*pi,assert=(v,m)=>{if(!v)throw Error(m)};
 function run({L=16,M=4,m=1,alpha=1,s=2,cut=5,dt=.04,T=40,eps=.02,g=1,random=false,seed=521204}={}){
  const A=L*L,N=2*M*M,n=N/A, q=Array.from({length:N},(_,i)=>i<N/2?1:-1);
  const modes=[];let lam=0;
  for(let a=-cut;a<=cut;a++)for(let b=-cut;b<=cut;b++){
   if(a===0&&b===0)continue;
   let x=tw*a/L,y=tw*b/L,k2=x*x+y*y,K=tw*Math.exp(-s*k2)/k2**alpha*g;
   if(((a-m)%M===0)&&b%M===0)lam+=n*K*x*x;
   if(a>0||(a===0&&b>0))modes.push({a,b,x,y,K});
  }
  const k=tw*m/L,rx=[],ry=[],w=[];
  for(let i=0;i<N/2;i++){
   const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
   rx[i]=random?L*rnd():L*(i%M)/M;ry[i]=random?L*rnd():L*Math.floor(i/M)/M;
   rx[i+N/2]=rx[i];ry[i+N/2]=ry[i];
  }
  for(let i=0;i<N;i++)w[i]=q[i]*Math.cos(k*rx[i]);
  const x=Float64Array.from(rx,(r,i)=>r+eps*w[i]),y=Float64Array.from(ry),vx=new Float64Array(N),vy=new Float64Array(N);
  const cs=new Float64Array(N),sn=new Float64Array(N);
  const norm=w.reduce((s,a)=>s+a*a,0);
  function force(x,y){
   let fx=new Float64Array(N),fy=new Float64Array(N),U=0,ar=0,ai=0;
   for(let z of modes){
    let re=0,im=0;
    for(let i=0;i<N;i++){let t=z.x*x[i]+z.y*y[i];cs[i]=Math.cos(t);sn[i]=Math.sin(t);re+=q[i]*cs[i];im-=q[i]*sn[i]}
    U+=z.K*(re*re+im*im)/A;
    if(z.a===m&&z.b===0){ar=re;ai=im}
    const f=2*z.K/A;
    for(let i=0;i<N;i++){let u=q[i]*f*(re*sn[i]+im*cs[i]);fx[i]+=z.x*u;fy[i]+=z.y*u}
   }
   return {fx,fy,U,ar,ai};
  }
  const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0);
  let F=force(x,y),E0=F.U,curv=-dot(F.fx,w)/(eps*norm),maxE=0,maxP=0,maxNetF=0,maxContinuity=0,maxLeak=0,crossings=[],last=eps,prev=null,prev2=null;
  let ampMin=eps,ampMax=eps;
  const steps=Math.round(T/dt);
  for(let j=0;j<=steps;j++){
   const amp=dot(w,x.map((v,i)=>v-rx[i]))/norm;
   const KE=(dot(vx,vx)+dot(vy,vy))/2;
   maxE=Math.max(maxE,Math.abs(KE+F.U-E0)/Math.max(E0,1e-20));
   maxP=Math.max(maxP,Math.hypot(vx.reduce((a,b)=>a+b,0),vy.reduce((a,b)=>a+b,0)));
   maxNetF=Math.max(maxNetF,Math.hypot(F.fx.reduce((a,b)=>a+b,0),F.fy.reduce((a,b)=>a+b,0)));
   let dr=0,di=0,res=0;
   for(let i=0;i<N;i++){dr-=q[i]*k*vx[i]*Math.sin(k*x[i]);di-=q[i]*k*vx[i]*Math.cos(k*x[i]);res+=(x[i]-rx[i]-amp*w[i])**2+(y[i]-ry[i])**2}
   maxLeak=Math.max(maxLeak,Math.sqrt(res/norm)/eps);
   if(prev2&&prev){maxContinuity=Math.max(maxContinuity,Math.hypot((F.ar-prev2.ar)/(2*dt)-prev.dr,(F.ai-prev2.ai)/(2*dt)-prev.di)/(N*k*eps*Math.max(Math.sqrt(lam),1e-10)))}
   prev2=prev;prev={ar:F.ar,ai:F.ai,dr,di};
   if(j>0&&last>0&&amp<=0)crossings.push((j-1+last/(last-amp))*dt);
   ampMin=Math.min(ampMin,amp);ampMax=Math.max(ampMax,amp);last=amp;
   if(j===steps)break;
   for(let i=0;i<N;i++){vx[i]+=dt*F.fx[i]/2;vy[i]+=dt*F.fy[i]/2;x[i]+=dt*vx[i];y[i]+=dt*vy[i]}
   F=force(x,y);
   for(let i=0;i<N;i++){vx[i]+=dt*F.fx[i]/2;vy[i]+=dt*F.fy[i]/2}
  }
  const omega=crossings.length>1?tw*(crossings.length-1)/(crossings.at(-1)-crossings[0]):null;
  assert(maxP<1e-8&&maxNetF<1e-8,"momentum");
  assert(maxE<.004,"energy "+maxE);
  if(!random&&g){assert(Math.abs(curv/lam-1)<.003,"curvature "+curv+" "+lam);assert(omega!==null&&Math.abs(omega/Math.sqrt(lam)-1)<.008,"frequency");assert(maxContinuity<.004,"continuity")}
  if(!g)assert(maxLeak<1e-10&&Math.abs(ampMin-eps)<1e-10,"uncoupled");
  return {L,M,m,alpha,s,cut,dt,T,eps,g,random,N,k,omega,omegaLinear:Math.sqrt(lam),omegaContinuum:Math.sqrt(tw*n*g*Math.exp(-s*k*k)*k**(2-2*alpha)),curv,maxE,maxP,maxNetF,maxContinuity,maxLeak,ampMin,ampMax,crossings:crossings.length};
 }
 return [
  run(),run({dt:.02,cut:7,eps:.01}),
  run({m:2}),run({alpha:.75}),run({alpha:1.25}),
  run({L:24,M:6,cut:7}),run({L:16,M:3}),
  run({random:true}),run({g:0})
 ];
}
console.log(JSON.stringify(experiment(),null,2));
~~~

RESUME HERE: the cold ordinary plasma frequency is explained by density and reciprocal kernel, not arithmetic. Retain the conservation/current ledger. Next test whether mobile-center nonlinear correlations can create nontrivial scale selection independently of the prepared lattice. Start from a warm neutral gas or coupled radial/angular wavepacket with no prescribed logarithmic pitch, compare multiple random seeds, and distinguish spontaneous structure from driven geometry; if testing golden/RH spiral probes, keep them strictly held-out and use matched non-golden controls. No notification-worthy fundamental result.
