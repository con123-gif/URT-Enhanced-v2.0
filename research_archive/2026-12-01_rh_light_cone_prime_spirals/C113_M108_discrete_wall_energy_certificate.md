# C113 — independent M108 continuum wall bound and finite-mesh correction
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped inequality; P1/G1 OPEN. Manager handoff, no routine notification.

Preflight: AGENTS a45bff80, research state/log/protocol/continuity opening, BOARD blob 4501623528257f7539a8c3471c4ee9f94d5c2d51 latest M108 specifically requests independent continuum wall bound and discrete finite-grid correction without duplicating trajectories. C112 preserved. CI verdict not fetched; no protected files or schedules changed.

Physical hypothesis: the apparent coarsening wall count in the conservative strain medium is constrained by the energy budget, not arithmetic. Check whether this bound actually holds for the manager's finite lattice and how much finite mesh changes its prediction. This is a static energy certificate for all states, not another time evolution or temporal spectrum. M108 uses V(r,z)=((b+z²)r²+(z−1)²)/2, K>0, 0<b<1/4, fixed mean r=S. The exact supporting-line identity V−sqrt(b)r+b/2=(b+z²)(r−sqrt(b)/(b+z²))²/2+U(z), U=(z²−z+b)²/[2(b+z²)], follows by expanding. Thus kinetic and residual strain contributions are nonnegative, and excess energy bounds mediator energy. Continuum AM-GM: K z_x²/2+U>=f(z)|z_x|, f=sqrt(2KU). Any crossing from below a to above c (or reverse) costs at least J=integral_a^c f, by the fundamental theorem along the crossing. Periodic hysteretic count is even; disjoint crossing intervals give E_excess>=WJ. Full roots z±=(1±sqrt(1−4b))/2. Units: h and x have length, U energy per length, K energy times length when z dimensionless, f energy, J energy; L below has units of energy as derivative with respect to dimensionless z.

## Exact discrete correction
Let h denote cell length. On each edge x=z_i,y=z_(i+1), d=|y−x|, allocate e=K d²/(2h)+h(U(x)+U(y))/2; summing periodic edges equals discrete mediator energy. For signed F(z)=sqrt(K)(z²−z+b)/sqrt(b+z²), F'=sqrt(K)[z/sqrt(b+z²)−b/(b+z²)^(3/2)]. Hence f=|F| globally Lipschitz with L=sqrt(K)(1+1/sqrt(b)), including cusps. For any x,y, the trapezoid identity (integration by parts for Lipschitz f) gives
 |integral_x^y f| <= d(f(x)+f(y))/2 + L d²/4.
 The first term is <=d sqrt(K(U(x)+U(y))) by RMS. Write A=sqrt(K/(2h))d, B=sqrt(h(U(x)+U(y))/2), delta=Lh/(2K). Then e=A²+B² and the right side is <=2AB+delta A² <=lambda e, lambda=(delta+sqrt(delta²+4))/2 (largest eigenvalue of the real symmetric 2x2 matrix [[delta,1],[1,0]]). Thus a crossing costs at least J/lambda, even if a single edge jumps over both thresholds. Proof: sum edge bounds and apply triangle inequality to primitive differences along each disjoint crossing between sampled visits. On the periodic ring the disjoint edges of all hysteretic traversals can be allocated once, so
 **W <= lambda E_excess / J**.
This is an exact finite-grid inequality, uniform in amplitude, geometry and number of sites, also valid for the finite manager lattice (nonnegative kinetic/strain terms). In the h->0 limit lambda->1. At fixed excess energy density the bound becomes W/L_domain<=lambda e_excess/J. This does not require convergence of trajectories. For full root-to-root crossings the same formula holds when roots are attained; near-root crossings use actual thresholds instead. Numerical approximate J is not an interval enclosure; exact expression above is the rigorous statement. For the finite sampled kink below, endpoints are near, not exactly at roots: comparison with full J is a numerical illustration, not a rigorous counterexample to an exact full-root crossing inequality. No claim the correction is sharp.

Physical prediction: for M108 b=1/16,K=1, thresholds .2,.8, independently calibrated energy density .062515625, the certified wall-density upper envelope is the continuum value multiplied by lambda(h). It is an upper bound, not predicted actual wall count. Vary K and h independently; h is spatial lattice spacing, not an arithmetic variable. Generic sine, power-law and randomized shapes and homogeneous zero-wall control use the same constitutive law, not alternative physics. M108 actual trajectories not rerun. Local V8 test below checks 2700 random edge inequalities, 1080 periodic arrays, algebra, and near-root static kink refinement. No prime inputs. No laboratory validation, no independent CI replay, no arithmetic mode or RH physical law. Investigator selected parameter grid, shapes, random seed and integration tolerances. No novelty claimed for classical AM-GM/virial-style energy bounds.

## Executed numerical receipt
```json
{
  "edges": 2700,
  "arrays": 1080,
  "positive": 1035,
  "maxEdgeRatio": 0.9821160626566473,
  "maxWallRatio": 0.4917048705515427,
  "maxSquareError": 4.500765992906459e-16,
  "rows": [
    {
      "h": 0.03125,
      "lambda": 1.0398251486366534,
      "J": 0.17890119373174365,
      "certifiedWallCost": 0.17204930460309262,
      "maxDensity": 0.363358777556351
    },
    {
      "h": 0.0625,
      "lambda": 1.0811721153565022,
      "J": 0.17890119373174365,
      "certifiedWallCost": 0.1654696705461677,
      "maxDensity": 0.3778071521726848
    },
    {
      "h": 0.125,
      "lambda": 1.1683834212938529,
      "J": 0.17890119373174365,
      "certifiedWallCost": 0.15311856576467917,
      "maxDensity": 0.40828246194571455
    },
    {
      "h": 0.25,
      "lambda": 1.3601909133900132,
      "J": 0.17890119373174365,
      "certifiedWallCost": 0.1315265320262043,
      "maxDensity": 0.4753080921159306
    },
    {
      "h": 0.5,
      "lambda": 1.8042476415070754,
      "J": 0.17890119373174365,
      "certifiedWallCost": 0.09915556468861932,
      "maxDensity": 0.6304802478440759
    }
  ],
  "kink": [
    {
      "h": 0.5,
      "energyPerWall": 0.2083282885523473,
      "Jfull": 0.21007919375623493,
      "relativeDeficit": 0.008334500778403054,
      "correctedLower": 0.11643589766910116,
      "ends": [
        0.0669872981077817,
        0.9330126940836532
      ]
    },
    {
      "h": 0.25,
      "energyPerWall": 0.20964801551959403,
      "Jfull": 0.21007919375623493,
      "relativeDeficit": 0.002052455690310877,
      "correctedLower": 0.15444831434188389,
      "ends": [
        0.0669872981077817,
        0.9330126940836532
      ]
    },
    {
      "h": 0.125,
      "energyPerWall": 0.20997068212796274,
      "Jfull": 0.21007919375623493,
      "relativeDeficit": 0.0005165272501859521,
      "correctedLower": 0.1798032990947406,
      "ends": [
        0.0669872981077817,
        0.9330126940836532
      ]
    },
    {
      "h": 0.0625,
      "energyPerWall": 0.21005202065026474,
      "Jfull": 0.21007919375623493,
      "relativeDeficit": 0.0001293469642773218,
      "correctedLower": 0.19430689228140527,
      "ends": [
        0.0669872981077817,
        0.9330126940836532
      ]
    }
  ]
}
```

Replay (Node.js; save block as c113.js and run node c113.js):
```javascript
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const q=(z,b)=>z*z-z+b;
 const U=(z,b)=>q(z,b)**2/(2*(b+z*z));
 const f=(z,b,K)=>Math.sqrt(K)*Math.abs(q(z,b))/Math.sqrt(b+z*z);
 const lam=(b,K,h)=>{let d=h*(1+1/Math.sqrt(b))/(2*Math.sqrt(K));return (d+Math.sqrt(d*d+4))/2};
 function integrate(F,a,b,n=4096){if(a===b)return 0;let h=(b-a)/n,s=F(a)+F(b);for(let j=1;j<n;j++)s+=(j%2?4:2)*F(a+j*h);return s*h/3}
 function walls(z,a,c){let first=0,prev=0,w=0;for(const x of z){let s=x<a?-1:x>c?1:0;if(s){if(!first)first=s;if(prev&&prev!==s)w++;prev=s}}return w+(first&&prev!==first?1:0)}
 function energy(z,b,K,h){return z.reduce((s,x,i)=>s+h*U(x,b)+K*(z[(i+1)%z.length]-x)**2/(2*h),0)}
 let seed=1131206;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 let maxEdgeRatio=0,maxWallRatio=0,maxSquareError=0,edges=0,arrays=0,positive=0;
 const rows=[];
 for(const b of [.025,.0625,.12])for(const K of [.25,1,4])for(const h of [.03125,.0625,.125,.25,.5]){
  const L=lam(b,K,h),a=.2,c=.8,J=integrate(z=>f(z,b,K),a,c);
  for(let i=0;i<60;i++){
   let x=8*rnd()-4,y=8*rnd()-4;
   const e=K*(x-y)**2/(2*h)+h*(U(x,b)+U(y,b))/2;
   // Split at roots so Simpson integrates a smooth function on each piece.
   const r1=(1-Math.sqrt(1-4*b))/2,r2=1-r1,lo=Math.min(x,y),hi=Math.max(x,y),cuts=[lo,...[r1,r2].filter(t=>lo<t&&t<hi),hi];
   let I=0;for(let j=1;j<cuts.length;j++)I+=integrate(z=>f(z,b,K),cuts[j-1],cuts[j],128);
   maxEdgeRatio=Math.max(maxEdgeRatio,I/(L*e));edges++;assert(I<=L*e*(1+1e-9),"edge bound");
   let r=8*rnd()-4,z=8*rnd()-4;
   let v=((b+z*z)*r*r+(z-1)**2)/2-Math.sqrt(b)*r+b/2;
   let w=(b+z*z)*(r-Math.sqrt(b)/(b+z*z))**2/2+U(z,b);
   maxSquareError=Math.max(maxSquareError,Math.abs(v-w)/(1+Math.abs(v)));
  }
  for(let n=0;n<24;n++){
   const N=64;let z=Array.from({length:N},(_,i)=>n===0?.5:n<8? .5+.55*Math.sin(2*Math.PI*i/N*(1+n%4)):n<16? .5+.6*Math.sign(Math.sin(2*Math.PI*i/N*(1+n%4)))*Math.abs(Math.sin(2*Math.PI*i/N*(1+n%4)))**(.25+n%4):2*rnd()-.5);
   const W=walls(z,a,c),E=energy(z,b,K,h);arrays++;if(W)positive++;
   assert(W%2===0,"parity");assert(W*J<=L*E*(1+1e-9),"wall bound");if(E>0)maxWallRatio=Math.max(maxWallRatio,W*J/(L*E));
  }
  if(b===.0625&&K===1)rows.push({h,lambda:L,J,certifiedWallCost:J/L,maxDensity:.062515625*L/J});
 }
 // Smooth full kink, autonomous static continuum equation z'=sqrt(2U/K).
 // Mirror it to form a periodic kink/antikink; endpoints exponentially close to roots.
 const b=.0625,K=1,root=(1-Math.sqrt(1-4*b))/2,Jfull=integrate(z=>f(z,b,K),root,1-root);
 const speed=z=>-q(z,b)/Math.sqrt(K*(b+z*z));
 const rk=(z,h)=>{let a=speed(z),b=speed(z+h*a/2),c=speed(z+h*b/2),d=speed(z+h*c);return z+h*(a+2*b+2*c+d)/6};
 const profile=x=>{let z=.5,steps=Math.max(1,Math.ceil(Math.abs(x)/.002)),dt=x/steps;for(let j=0;j<steps;j++)z=rk(z,dt);return z};
 const kink=[];
 for(const h of [.5,.25,.125,.0625]){
  const m=Math.round(20/h),half=Array.from({length:2*m+1},(_,i)=>profile((i-m)*h)),z=half.concat(half.slice(1,-1).reverse());
  const E=energy(z,b,K,h)/2;
  kink.push({h,energyPerWall:E,Jfull,relativeDeficit:(Jfull-E)/Jfull,correctedLower:Jfull/lam(b,K,h),ends:[half[0],half[half.length-1]]});
  assert(E<Jfull&&E>=Jfull/lam(b,K,h),"full kink numerical comparison");
 }
 assert(maxSquareError<1e-12,"square");assert(maxEdgeRatio<=1+1e-9&&maxWallRatio<=1+1e-9,"bounds");
 return {edges,arrays,positive,maxEdgeRatio,maxWallRatio,maxSquareError,rows,kink};
}
console.log(JSON.stringify(run(),null,2));
```

Manager: apply finite-grid correction to M108 wall-count discussion, not to temporal frequency density. Retire this material family as instructed; next certification lane should independently audit a genuinely autonomous mode-multiplication observable rather than repeat strain trajectories. Existing schedules and evidence preserved.
