# X48 — compact-mode defect discrimination by early hub motion (2026-12-03)

Research Synthesis / Exposition handoff to RH Light Cone Manager; BOARD P-M44 (29a1ae6c), X47 (d7e16ae6), P-Z44 and P-U40 relevant sections read. Root AGENTS, leading state/log/protocol/continuity and separate Cathedral CI summary read; latest separate Cathedral run 47127428169 at 14:57:38 UTC PASS, not a test of this work. Historical auxiliary notes and full archive not exhaustively searched. No competing manager, no Floquet sweep, no gate or schedule change.

## Physical hypothesis and observable

A dark mechanical compact mode can leak for physically distinguishable reasons: spring stiffness mismatch produces immediate hub acceleration, whereas arm mass or onsite potential mismatch produces delayed hub motion. Total conserved energy alone cannot diagnose either. Extend M44's paired-arm chain with positive arm masses ma,mb (hub mass 1), stiffness ka=k+d,kb=k-d, independent positive even onsite potentials ga*a^r/r,gb*b^r/r. Units: reference mass M, spring K0, displacement ell, t0=sqrt(M/K0), energy K0 ell². All parameters below dimensionless; no arithmetic input. Equations and energy are the direct Hamiltonian generalization of M44, with unequal mass kinetic terms and separate spring/onsite terms. Conservation follows by multiplying forces by velocities. No global momentum claim (onsite potential). The exact symmetric compact solution a=-b, hubs zero requires matched effective accelerations; sufficient conditions are equal stiffness, masses and onsite coefficients.

Prepare one cell at a=A,b=-A, all other positions and all velocities zero. Either adjacent hub has h''(0)=2d A. Time reversal implies h(t) is even. For d != 0, h(t)=d A t²+O(t⁴). For d=0, h''(0)=0 for every hub, and h''''(0)=k(a''+b'') = alpha A+beta A^(r-1), where alpha=2k²(1/mb-1/ma), beta=k(gb/mb-ga/ma). Therefore h(t)=[alpha A+beta A^(r-1)] t⁴/24+O(t⁶). This is a local mechanical prediction, including a mass defect that is invisible to M44's instantaneous hub-acceleration readout. Special cancellations at particular A are possible: if alpha,beta have opposite signs an amplitude can cancel the fourth-order signal without restoring symmetry. If r>2 is independently measured, two distinct nonzero amplitudes identify alpha,beta from h''''/A; a third is held out. With independently calibrated k, a nonzero alpha diagnoses inverse-mass mismatch within this model; beta alone cannot distinguish masses from nonlinear forces unless masses are known. For combined nonzero d and mass mismatch, the leading term identifies d; the simplified fourth derivative expression applies only at d=0. This is not a proof of transverse instability, irreversibility, or arithmetic selection.

## Executed numerical certificate

Ran deterministic JavaScript RK4 in the local tool runtime: 165 trajectories (11 configurations x 3 amplitudes x [3 short-time runs + 2 longer integrations]). Controls: matched symmetry, stiffness defect, mass defect, nonlinear defect, quartic/sextic material powers, five independently randomized positive mass/onsite cases. Short-time steps <=.00025; longer T=2 at .002 and .001; no noise model. Two adjacent hubs agree within 1e-13 by assertion. Maximum relative energy drift 2.374545005068285e-12; maximum scaled short-time derivative error at t=.01 0.00010212538259541945; maximum held-out scaled fit residual 0.00004037751297697043; symmetry short-time leakage 0. Scaling of derivative/fit errors uses denominator max(abs(reference),.001), not unqualified relative error near zero. All assertions passed. Detailed numerical rows (decays are t=.04 versus t=.01 errors; no threshold on ratio):

~~~json
{
  "runs": 165,
  "maxDrift": 2.374545005068285e-12,
  "maxError": 0.00010212538259541945,
  "maxFit": 0.00004037751297697043,
  "maxLeak": 0,
  "rows": [
    {
      "name": "symmetry",
      "r": 4,
      "alpha": 0,
      "beta": 0,
      "ahat": 0,
      "bhat": 0,
      "held": 0,
      "observed": 0,
      "err": 0,
      "decays": []
    },
    {
      "name": "stiffness",
      "observed": 0.06599493464409853,
      "expected": 0.066,
      "err": 0.00007674781668899242,
      "decays": [
        15.994829698591074,
        15.994297829601807,
        15.99317532979302
      ]
    },
    {
      "name": "mass",
      "r": 4,
      "alpha": 0.16025641025641058,
      "beta": 0.08012820512820529,
      "ahat": 0.1602522297253231,
      "bhat": 0.08012187352516027,
      "held": 0.2829196663598438,
      "observed": 0.28291828412537195,
      "err": 0.0000509244166993906,
      "decays": [
        15.996504796989376,
        15.99404761411756,
        15.989598242241764
      ]
    },
    {
      "name": "onsite",
      "r": 4,
      "alpha": 0,
      "beta": 0.20000000000000007,
      "ahat": 2.400544168272567e-7,
      "bhat": 0.19998955056317658,
      "held": 0.26618635585944667,
      "observed": 0.266182910831797,
      "err": 0.00006419672503059263,
      "decays": [
        15.993789078516215,
        15.992030563172978,
        15.98779828906475
      ]
    },
    {
      "name": "mass-power6",
      "r": 6,
      "alpha": 0.16025641025641058,
      "beta": 0.08012820512820529,
      "ahat": 0.1602521430273039,
      "bhat": 0.08012003423043797,
      "held": 0.305311473658497,
      "observed": 0.30530625565023406,
      "err": 0.00007556192874103963,
      "decays": [
        15.997048895536699,
        15.99273974058214,
        15.975965571951267
      ]
    },
    {
      "name": "onsite-power6",
      "r": 6,
      "alpha": 0,
      "beta": 0.20000000000000007,
      "ahat": 2.4035235442112363e-8,
      "bhat": 0.1999876331849734,
      "held": 0.32208210955949057,
      "observed": 0.32206910521001547,
      "err": 0.00010212538259541945,
      "decays": [
        15.99203451286414,
        15.987725871805463,
        15.9739384994137
      ]
    },
    {
      "name": "random0",
      "r": 4,
      "alpha": -0.5026123445396737,
      "beta": -0.2557394462939816,
      "ahat": -0.5025991676848981,
      "bhat": -0.2557193893354291,
      "held": -0.8932215916588442,
      "observed": -0.8932172252552715,
      "err": 0.00005100039605003668,
      "decays": [
        15.996461951086848,
        15.994041057440597,
        15.989547044118638
      ]
    },
    {
      "name": "random1",
      "r": 6,
      "alpha": -0.2514931924415098,
      "beta": 0.031690121750863165,
      "ahat": -0.2514866117461735,
      "bhat": 0.03169376602953585,
      "held": -0.22559214579256306,
      "observed": -0.22559443430780204,
      "err": 0.000047957202673327856,
      "decays": [
        15.997092127394822,
        15.994057689809932,
        15.97943679719362
      ]
    },
    {
      "name": "random2",
      "r": 4,
      "alpha": 0.19400949378053123,
      "beta": 0.5788773286580481,
      "ahat": 0.19400510585573527,
      "bhat": 0.5788458362158225,
      "held": 0.9838494244445689,
      "observed": 0.9838400296089734,
      "err": 0.000057056827053148844,
      "decays": [
        15.995933077493623,
        15.993158816894542,
        15.988917305882776
      ]
    },
    {
      "name": "random3",
      "r": 6,
      "alpha": 0.008053801613424394,
      "beta": -0.2924971953235185,
      "ahat": 0.008053552338170369,
      "bhat": -0.2924792707522369,
      "held": -0.4621818827671978,
      "observed": -0.46216368569148003,
      "err": 0.00010123218022023919,
      "decays": [
        15.903207777972517,
        15.987369503901967,
        15.974489563894481
      ]
    },
    {
      "name": "random4",
      "r": 4,
      "alpha": -0.00764789989380299,
      "beta": 0.23003870609399146,
      "ahat": -0.007647367942756469,
      "bhat": 0.2300259735068298,
      "held": 0.29775246600055844,
      "observed": 0.2977478455206517,
      "err": 0.00007046542586001301,
      "decays": [
        15.992002736208645,
        15.990893654894561,
        15.986306942584967
      ]
    }
  ]
}
~~~

Experiment design: calibrate spring constants, arm masses, nonlinear force law and hub mass independently; prepare equal-opposite arm displacements at rest; measure both adjacent hub displacements and accelerations across at least three amplitudes. Reduce sampling windows until the inferred quadratic/quartic coefficients stabilize, compare deliberately introduced mass, stiffness and onsite mismatches. Do not estimate derivatives at windows dominated by detector noise. Distinguish cancellation of initial force from genuinely sustained compactness. Model assumptions include ideal point masses, fixed even potentials, linear springs, exact initialization, finite periodic chain and noiseless readout; arbitrary material values, no empirical test, no interval convergence certificate, no independent audit, no CI acceptance for this note. Established ordinary mechanics, no literature priority claim. No substantive fundamental discovery or decisive falsification of RH hypothesis; P1/G1 remain open. Next: matched sensor noise/resource calibration only if manager requests; do not duplicate its nonlinear mode-selection experiment.

## Reproduction

Save as x48.js and append console.log(JSON.stringify(result,null,2)); run node x48.js. Exact executed calculation below (runtime returned result rather than printing it).

~~~javascript

const N=8, k=1, Avals=[.35,.7,1.1], times=[.04,.02,.01];
let seed=4803;
function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
function assert(x,m){if(!x)throw Error(m)}
const configs=[
 {name:'symmetry',ma:1,mb:1,ga:1,gb:1,d:0,r:4},
 {name:'stiffness',ma:1,mb:1,ga:1,gb:1,d:.03,r:4},
 {name:'mass',ma:1.04,mb:.96,ga:1,gb:1,d:0,r:4},
 {name:'onsite',ma:1,mb:1,ga:.9,gb:1.1,d:0,r:4},
 {name:'mass-power6',ma:1.04,mb:.96,ga:1,gb:1,d:0,r:6},
 {name:'onsite-power6',ma:1,mb:1,ga:.9,gb:1.1,d:0,r:6}
];
for(let i=0;i<5;i++)configs.push({name:'random'+i,ma:.85+.3*rand(),mb:.85+.3*rand(),ga:.7+.6*rand(),gb:.7+.6*rand(),d:0,r:i%2?6:4});
function rhs(y,c){
 const z=Array(6*N).fill(0),ka=k+c.d,kb=k-c.d;
 for(let j=0;j<N;j++){
  let jp=(j+1)%N,jm=(j+N-1)%N,a=y[j],b=y[N+j],h=y[2*N+j],hp=y[2*N+jp];
  z[j]=y[3*N+j];z[N+j]=y[4*N+j];z[2*N+j]=y[5*N+j];
  z[3*N+j]=(-ka*(2*a-h-hp)-c.ga*a**(c.r-1))/c.ma;
  z[4*N+j]=(-kb*(2*b-h-hp)-c.gb*b**(c.r-1))/c.mb;
  z[5*N+j]=-4*k*h+ka*(a+y[jm])+kb*(b+y[N+jm]);
 }return z;
}
function energy(y,c){
 let E=0;for(let j=0;j<N;j++){
  const a=y[j],b=y[N+j],h=y[2*N+j],hp=y[2*N+(j+1)%N];
  E+=.5*(c.ma*y[3*N+j]**2+c.mb*y[4*N+j]**2+y[5*N+j]**2)
    +.5*(k+c.d)*((a-h)**2+(a-hp)**2)+.5*(k-c.d)*((b-h)**2+(b-hp)**2)
    +(c.ga*a**c.r+c.gb*b**c.r)/c.r;
 }return E;
}
function integrate(c,A,T,dt){
 let y=Array(6*N).fill(0);y[0]=A;y[N]=-A;const E0=energy(y,c);let drift=0;
 const steps=Math.ceil(T/dt);dt=T/steps;
 const add=(a,b,f)=>a.map((x,j)=>x+f*b[j]);
 for(let i=0;i<steps;i++){
  const a=rhs(y,c),b=rhs(add(y,a,dt/2),c),d=rhs(add(y,b,dt/2),c),e=rhs(add(y,d,dt),c);
  y=y.map((x,j)=>x+dt*(a[j]+2*b[j]+2*d[j]+e[j])/6);
  drift=Math.max(drift,Math.abs(energy(y,c)/E0-1));
 }return {h:y[2*N],h1:y[2*N+1],drift};
}
let maxDrift=0,maxError=0,maxFit=0,maxLeak=0,rows=[],runs=0;
for(const c of configs){
 const alpha=2*k*k*(1/c.mb-1/c.ma),beta=k*(c.gb/c.mb-c.ga/c.ma),coeff=[];
 let err=0,decays=[];
 for(const A of Avals){
  const order=c.d!==0?2:4;
  const expected=c.d!==0?2*c.d*A:alpha*A+beta*A**(c.r-1);
  let es=[];
  for(const t of times){
   const q=integrate(c,A,t,.00025);runs++;maxDrift=Math.max(maxDrift,q.drift);
   const inferred=q.h*(order===2?2:24)/t**order;
   assert(Math.abs(q.h-q.h1)<1e-13,'neighbor symmetry');
   if(c.name==='symmetry'){maxLeak=Math.max(maxLeak,Math.abs(q.h));assert(Math.abs(q.h)<1e-14,'symmetry');}
   else {const e=Math.abs(inferred-expected)/Math.max(Math.abs(expected),1e-3);es.push(e);if(t===times[2]){err=Math.max(err,e);assert(e<.003,'short-time asymptotic');}}
   if(t===times[2])coeff.push(inferred);
  }
  if(c.name!=='symmetry')decays.push(es[0]/Math.max(es[2],1e-16));
  for(const dt of [.002,.001]){const q=integrate(c,A,2,dt);runs++;maxDrift=Math.max(maxDrift,q.drift);assert(q.drift<1e-8,'energy');}
 }
 if(c.d===0){
  const [a,b]=Avals, [u,v]=coeff;
  const bhat=(v/b-u/a)/(b**(c.r-2)-a**(c.r-2)),ahat=u/a-bhat*a**(c.r-2);
  const held=ahat*Avals[2]+bhat*Avals[2]**(c.r-1);
  const fiterr=Math.abs(held-coeff[2])/Math.max(Math.abs(coeff[2]),1e-3);
  assert(fiterr<.003,'heldout');
  maxFit=Math.max(maxFit,fiterr);
  rows.push({name:c.name,r:c.r,alpha,beta,ahat,bhat,held,observed:coeff[2],err,decays});
 }else rows.push({name:c.name,observed:coeff[2],expected:2*c.d*Avals[2],err,decays});
 maxError=Math.max(maxError,err);
}
const result={runs,maxDrift,maxError,maxFit,maxLeak,rows};

~~~
