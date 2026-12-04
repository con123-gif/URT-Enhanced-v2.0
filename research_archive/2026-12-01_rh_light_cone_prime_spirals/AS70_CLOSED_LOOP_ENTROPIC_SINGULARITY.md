# AS70 — closed-loop entropic criticality is a singular soft-mode limit (2026-12-04)

Manager handoff. Follow AS69 bf857bacc9eec02fb20c9e7321a8c7fc1b7b96e4 and AS67 random-link ordering. Read root AGENTS, excerpts of RESEARCH_STATE, latest Cathedral log/protocol and continuity protocol, CI summary (PASS on other checks), and manager BOARD tail M65 (separate expansion model). Full archive/queue and entire >1 MB board not audited. Separate physics-first user directive controls this lane. No protected files changed.

Hypothesis: closing the reciprocal lever chain into a ring could autonomously pin the summed logarithmic strain S to zero, in contrast to AS69's open-end entropic bias. Test whether the equilibrium is physically normalizable and whether a separately measurable displacement remains finite. No prime, zeta or critical-line inputs. Dimensionless energy E0, time sqrt(m/k), displacement sqrt(E0/k), dimensionless strain x with corresponding inertia E0*m/k, T=k_B T_physical/E0. The independently chosen ring Hamiltonian is H=(sum p_i²+sum x_i²+sum v_i²+||B(x)q||²+mu²||q||²)/2, periodic indices, (Bq)_i=exp(x_i/2)q_i-exp(-x_i/2)q_(i-1). mu is a dimensionless physical pin frequency. Dynamics conserve H; no trajectory or thermalization simulation this run. Experiment is a canonical equilibrium quadrature and exact normalizability analysis with independently measured q fluctuation. Alternative control: actual physical holonomic constraint sum q_i=0, with tangent momenta. It is NOT a gauge quotient since null vector depends on strain.

Exact scoped result: det B=product exp(x_i/2)-product exp(-x_i/2)=2 sinh(S/2), S=sum x_i. Only two permutations contribute for N>=2. For S=0 the kernel is one-dimensional and positive, by the recursion q_i=exp(-x_i)q_(i-1). For mu>0 integrate q and momenta in the canonical ensemble: density of x proportional to exp(-sum x_i²/(2T))/sqrt(det(B^T B+mu² I)). At mu=0 the denominator is |2 sinh(S/2)|. Orthogonal decomposition into S/sqrt(N) and N-1 zero-sum strains gives a factor independent of the latter. Integral over any neighborhood of S=0 diverges logarithmically. Hence the unpinned closed ring has NO normalized classical canonical ensemble at any positive T. This is not an arithmetic spectrum. This is an obstruction to interpreting entropic concentration as a stable critical state in this model.

More strongly Z_mu increases to infinity as mu decreases to zero by monotone convergence (each finite mu integral is finite, since each singular value of the augmented matrix is >=mu). For any fixed delta>0 the integral over |S|>=delta is bounded uniformly by its mu=0 value because the determinant is monotone in mu²; the Gaussian makes the integral finite there. Thus S tends to zero in probability in the fully annealed ensemble. But for every fixed R the unnormalized integral over ||q||<=R is bounded uniformly by the volume of that ball times the finite bare Gaussian strain integral, because the elastic Boltzmann factor <=1; momenta contribute the same finite constant. Therefore P(||q||<=R) tends to zero, and E||q||² diverges. This joint result does not require a fitted scaling law or a fixed zero-sum shape. Apparent autonomous balance is accompanied by unbounded mechanical fluctuation as the pin is removed. Not a claim of dynamic convergence; the equilibrium measure itself becomes singular.

Physical hard mean constraint control: restriction of B to the mean-zero displacement subspace is injective for all x, since any zero vector of B is proportional to a strictly positive vector. Even for unbounded x its Gaussian partition function is finite: for any nonzero mean-zero q choose a cyclic adjacent sign crossing with q_i q_(i-1)<=0. Then |q_i|<=exp(M/2)|e_i| for M=max|x_i|, e=Bq; recursion bounds every |q_j| by N exp((N+1)M)||e||. This gives a lower bound on the restricted smallest singular value by N^(-3/2)exp(-(N+1)M). The determinant factor is bounded by an exponential linear in M, integrable against the Gaussian in x. Same bound times polynomial constants suffices for finite q variance. This is a different physical system, not a choice of regularization to fit a target. It removes the singular mechanism; no universal conclusion about all other regularizations.

Numerics: N=8, T=0.5, conditional on 11 fixed residual shapes r_i with sum zero (uniform, 6 seeded Gaussian and 4 power-law local profiles). Write x=r+S/N. Integrate S in [-8 sqrt(NT),8 sqrt(NT)] at 5 pin strengths, plus hard mean constraint, midpoint refinement on four subintervals split at S=0,+/-0.5; variable S=mu*sinh(t) resolves near-zero peak. These are conditional ensembles, not Monte Carlo over full strain shape; arithmetic average across shapes is not a fully annealed expectation. Use twice-reorthogonalized QR of augmented [B;mu I], avoiding subtracting nearly equal squared eigenvalues; use orthonormal Helmert basis for hard constraint. RMS q is sqrt(T trace((B^TB+mu²I)^(-1))/N) after averaging conditional covariance over S. Uniform ring check against exact eigenvalues 4 sinh²(S/(2N))+4 sin²(pi*j/N)+mu². For fixed shapes truncation is finite and no formal quadrature error bound claimed, refinement checked. No time dynamics or energy drift measured. Full unpinned theorem above independent of quadrature.

Executed locally in tool JS; 76091 QR evaluations, 66 refined conditional ensemble cases. Max log determinant error 2.4424906541753444e-15; uniform closed-form trace/determinant discrepancy 3.219646771412954e-15; max relative coarse/fine observable discrepancy 0.00008464171851785274. All final assertions passed. No independent CI/lab validation. Results summary (average over conditional profiles):
[
  {
    "mu": 0.1,
    "clamp": false,
    "meanProb": 0.34129975814001384,
    "minProb": 0.32330442997971237,
    "maxProb": 0.36059118647332045,
    "meanRmsS": 1.3324428691816688,
    "meanRmsQ": 1.980136346410089
  },
  {
    "mu": 0.01,
    "clamp": false,
    "meanProb": 0.6407832759463193,
    "minProb": 0.6258242791830148,
    "maxProb": 0.6553852003888394,
    "meanRmsS": 0.9111206151943047,
    "meanRmsQ": 13.027095229394256
  },
  {
    "mu": 0.001,
    "clamp": false,
    "meanProb": 0.7779185546163515,
    "minProb": 0.7719947452517123,
    "maxProb": 0.78376247719245,
    "meanRmsS": 0.7160425225752882,
    "meanRmsQ": 102.28837545548299
  },
  {
    "mu": 0.0001,
    "clamp": false,
    "meanProb": 0.8397119422505686,
    "minProb": 0.8366363670335025,
    "maxProb": 0.8427712499034469,
    "meanRmsS": 0.6083373267819273,
    "meanRmsQ": 869.0144760866019
  },
  {
    "mu": 0.000001,
    "clamp": false,
    "meanProb": 0.8970215544287392,
    "minProb": 0.8957569231922634,
    "maxProb": 0.8982893501899212,
    "meanRmsS": 0.48760514998428234,
    "meanRmsQ": 69655.37659527536
  },
  {
    "mu": 0,
    "clamp": true,
    "meanProb": 0.22387193204020903,
    "minProb": 0.22260479781907067,
    "maxProb": 0.22492677380035067,
    "meanRmsS": 1.7692161156800872,
    "meanRmsQ": 0.5686735429419776
  }
]

Prediction: build a reciprocal lever ring with independently adjustable physical pinning frequency, observe total log strain and mean squared displacement at fixed measured thermal temperature. As pin decreases, summed log strain may concentrate at zero but displacement fluctuations must grow without bound in ideal harmonic equilibrium. Add physical zero-mean constraint and the singularity disappears. Real finite lever travel, anharmonicity, dissipation and thermalization time can cut off the effect, so validate the model and independent observables before interpretation. No arithmetic selection, critical-line law, or decisive broad falsification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, model-specific theorem and local numerical certificate. P1/G1 remain open.

Next: add physically stable onsite anharmonic restoring energy rather than externally pinning frequency, derive effective near-zero strain marginal and test whether finite-amplitude stabilization produces a genuine untuned spectral hierarchy (rather than softened ordinary mode). This follows M65 assignment to local multiplicative constraint and independent receiver. No notification warranted by this scoped result.

## Reproduce
Save code as as70.js; node as70.js. No dependencies.
~~~js
function experiment(){
const n=8,T=.5,L=8*Math.sqrt(n*T),delta=.5,pins=[.1,.01,.001,.0001,.000001];
let seed=701204, count=0;
const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
const normal=()=>Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand());
const sum=a=>a.reduce((a,b)=>a+b,0),mean=a=>sum(a)/a.length;
const center=a=>{let m=mean(a);return a.map(x=>x-m)};
const profiles=[{name:"uniform",r:Array(n).fill(0)}];
for(let j=0;j<6;j++)profiles.push({name:"random"+j,r:center(Array.from({length:n},()=>.5*normal()))});
for(const c of [-2,-1,1,2])profiles.push({name:"power"+c,r:center(Array.from({length:n},(_,i)=>c*Math.log((i+2)/(i+1))))});
const basis=Array.from({length:n-1},(_,j)=>Array.from({length:n},(_,i)=>i<=j?1/Math.sqrt((j+1)*(j+2)):i===j+1?-(j+1)/Math.sqrt((j+1)*(j+2)):0));
function matrixStats(r,S,mu,clamp=false){
 count++;
 const x=r.map(t=>t+S/n),a=x.map(t=>Math.exp(t/2)),b=x.map(t=>Math.exp(-t/2));
 const m=clamp?n-1:n, cols=clamp?basis:Array.from({length:n},(_,j)=>Array.from({length:n},(_,i)=>i===j?1:0));
 const Q=[],R=Array.from({length:m},()=>Array(m).fill(0));
 for(let j=0;j<m;j++){
   let u=cols[j],v=Array.from({length:n+m},(_,i)=>i<n?a[i]*u[i]-b[i]*u[(i+n-1)%n]:mu*(i-n===j?1:0));
   for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){
     let t=0;for(let i=0;i<v.length;i++)t+=Q[k][i]*v[i];
     R[k][j]+=t;for(let i=0;i<v.length;i++)v[i]-=t*Q[k][i];
   }
   R[j][j]=Math.hypot(...v);
   if(!(R[j][j]>0))throw Error("rank");
   Q.push(v.map(t=>t/R[j][j]));
 }
 let tr=0;
 for(let j=0;j<m;j++){let u=Array(m).fill(0);for(let i=j;i>=0;i--){let z=i===j?1:0;for(let k=i+1;k<=j;k++)z-=R[i][k]*u[k];u[i]=z/R[i][i];tr+=u[i]*u[i]}}
 return {logdet:sum(R.map((a,i)=>Math.log(a[i]))),tr};
}
function integrate(r,mu,clamp,k){
 const f=mu>0?s=>Math.asinh(s/mu):s=>s;
 let cuts=[-L,-delta,0,delta,L].map(f), z=0,inside=0,s2=0,q2=0,ss=0;
 for(let j=0;j<4;j++){let a=cuts[j],h=(cuts[j+1]-a)/k;for(let l=0;l<k;l++){
   let t=a+(l+.5)*h,S=mu>0?mu*Math.sinh(t):t,jac=mu>0?mu*Math.cosh(t):1;
   let {logdet,tr}=matrixStats(r,S,mu,clamp);
   let w=h*jac*Math.exp(-S*S/(2*n*T)-logdet);z+=w;if(j===1||j===2)inside+=w;s2+=w*S*S;ss+=w*S;q2+=w*T*tr;
 }}
 return {Z:z,prob:inside/z,meanS:ss/z,rmsS:Math.sqrt(s2/z),rmsQ:Math.sqrt(q2/z/n)};
}
let detErr=0,uniformErr=0,refineErr=0,rows=[];
for(const {name,r} of profiles){
 for(const S of [-2,-.3,.3,2]){
 let a=matrixStats(r,S,0),b=Math.log(Math.abs(2*Math.sinh(S/2)));
 detErr=Math.max(detErr,Math.abs(a.logdet-b));
 }
 for(const mu of pins){
 if(name==="uniform")for(const S of [0,.3,-2]){
   let a=matrixStats(r,S,mu),l=Array.from({length:n},(_,j)=>4*Math.sinh(S/(2*n))**2+4*Math.sin(Math.PI*j/n)**2+mu*mu);
   uniformErr=Math.max(uniformErr,Math.abs(a.logdet-.5*sum(l.map(Math.log))),Math.abs(a.tr/sum(l.map(x=>1/x))-1));
 }
 let a=integrate(r,mu,false,96),b=integrate(r,mu,false,192);
 for(const k of ["Z","prob","rmsS","rmsQ"])refineErr=Math.max(refineErr,Math.abs(a[k]/b[k]-1));
 rows.push({name,mu,clamp:false,...b});
 }
 let a=integrate(r,0,true,96),b=integrate(r,0,true,192);
 for(const k of ["Z","prob","rmsS","rmsQ"])refineErr=Math.max(refineErr,Math.abs(a[k]/b[k]-1));
 rows.push({name,mu:0,clamp:true,...b});
}
if(detErr>1e-10||uniformErr>1e-8||refineErr>.004)throw Error(JSON.stringify({detErr,uniformErr,refineErr}));
for(const {name} of profiles){
let a=rows.find(x=>x.name===name&&x.mu===.1), b=rows.find(x=>x.name===name&&x.mu===.000001), c=rows.find(x=>x.name===name&&x.clamp);
if(!(b.prob>a.prob&&b.rmsQ>100*a.rmsQ&&c.rmsQ<b.rmsQ/100))throw Error("contrast "+name);
}
let summary=[...pins,0].map(mu=>{let a=rows.filter(x=>x.mu===mu);return {mu,clamp:mu===0,meanProb:mean(a.map(x=>x.prob)),minProb:Math.min(...a.map(x=>x.prob)),maxProb:Math.max(...a.map(x=>x.prob)),meanRmsS:mean(a.map(x=>x.rmsS)),meanRmsQ:mean(a.map(x=>x.rmsQ))}});
return {n,T,delta,L,profiles,detErr,uniformErr,refineErr,count,summary,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full executed result
~~~json
{
  "n": 8,
  "T": 0.5,
  "delta": 0.5,
  "L": 16,
  "profiles": [
    {
      "name": "uniform",
      "r": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "name": "random0",
      "r": [
        0.17550379349199455,
        0.11444090382417793,
        -0.7752611458170224,
        0.18390012193973976,
        -0.049284813274652284,
        0.286115375678366,
        0.2458891610060408,
        -0.18130339684864438
      ]
    },
    {
      "name": "random1",
      "r": [
        0.4490218979534735,
        0.022298482153444182,
        -0.5622801734393765,
        0.23105986697629743,
        0.21965962133120726,
        0.032272717283110736,
        0.27109356874132834,
        -0.6631259809994852
      ]
    },
    {
      "name": "random2",
      "r": [
        -0.2942008381026411,
        0.4485076774587588,
        -0.14288977047686824,
        0.14047490634160803,
        0.6146597724989098,
        0.1325988660283171,
        -0.17509573536511333,
        -0.7240548783829709
      ]
    },
    {
      "name": "random3",
      "r": [
        0.6408365885034181,
        -0.04711130738521899,
        -0.44154521341512476,
        -0.9248006554287563,
        0.8391354250013424,
        0.2821181638591003,
        0.07785316101044674,
        -0.4264861621452076
      ]
    },
    {
      "name": "random4",
      "r": [
        -0.2080689922386796,
        1.0452700256816685,
        -0.047573878742246944,
        -0.3867129574713975,
        0.195147879662095,
        -0.2035763112138685,
        -0.697809877114861,
        0.30332411143729016
      ]
    },
    {
      "name": "random5",
      "r": [
        0.20861834131572415,
        -0.5366907454773673,
        -0.17969155884872298,
        0.32656168217752,
        -0.48636355715515145,
        0.28267382237077965,
        0.11472732639289998,
        0.27016468922431786
      ]
    },
    {
      "name": "power-2",
      "r": [
        -0.8369882167858358,
        -0.261624071882274,
        -0.02605800056950691,
        0.10301904170563525,
        0.1846630307461456,
        0.24100478467953806,
        0.28224335908500964,
        0.31374007302128787
      ]
    },
    {
      "name": "power-1",
      "r": [
        -0.4184941083929179,
        -0.130812035941137,
        -0.013029000284753456,
        0.051509520852817625,
        0.0923315153730728,
        0.12050239233976903,
        0.14112167954250482,
        0.15687003651064393
      ]
    },
    {
      "name": "power1",
      "r": [
        0.4184941083929179,
        0.130812035941137,
        0.013029000284753456,
        -0.051509520852817625,
        -0.0923315153730728,
        -0.12050239233976903,
        -0.14112167954250482,
        -0.15687003651064393
      ]
    },
    {
      "name": "power2",
      "r": [
        0.8369882167858358,
        0.261624071882274,
        0.02605800056950691,
        -0.10301904170563525,
        -0.1846630307461456,
        -0.24100478467953806,
        -0.28224335908500964,
        -0.31374007302128787
      ]
    }
  ],
  "detErr": 2.4424906541753444e-15,
  "uniformErr": 3.219646771412954e-15,
  "refineErr": 0.00008464171851785274,
  "count": 76091,
  "summary": [
    {
      "mu": 0.1,
      "clamp": false,
      "meanProb": 0.34129975814001384,
      "minProb": 0.32330442997971237,
      "maxProb": 0.36059118647332045,
      "meanRmsS": 1.3324428691816688,
      "meanRmsQ": 1.980136346410089
    },
    {
      "mu": 0.01,
      "clamp": false,
      "meanProb": 0.6407832759463193,
      "minProb": 0.6258242791830148,
      "maxProb": 0.6553852003888394,
      "meanRmsS": 0.9111206151943047,
      "meanRmsQ": 13.027095229394256
    },
    {
      "mu": 0.001,
      "clamp": false,
      "meanProb": 0.7779185546163515,
      "minProb": 0.7719947452517123,
      "maxProb": 0.78376247719245,
      "meanRmsS": 0.7160425225752882,
      "meanRmsQ": 102.28837545548299
    },
    {
      "mu": 0.0001,
      "clamp": false,
      "meanProb": 0.8397119422505686,
      "minProb": 0.8366363670335025,
      "maxProb": 0.8427712499034469,
      "meanRmsS": 0.6083373267819273,
      "meanRmsQ": 869.0144760866019
    },
    {
      "mu": 0.000001,
      "clamp": false,
      "meanProb": 0.8970215544287392,
      "minProb": 0.8957569231922634,
      "maxProb": 0.8982893501899212,
      "meanRmsS": 0.48760514998428234,
      "meanRmsQ": 69655.37659527536
    },
    {
      "mu": 0,
      "clamp": true,
      "meanProb": 0.22387193204020903,
      "minProb": 0.22260479781907067,
      "maxProb": 0.22492677380035067,
      "meanRmsS": 1.7692161156800872,
      "meanRmsQ": 0.5686735429419776
    }
  ],
  "rows": [
    {
      "name": "uniform",
      "mu": 0.1,
      "clamp": false,
      "Z": 3.147356866929904,
      "prob": 0.36059118647332045,
      "meanS": 1.203522237376307e-16,
      "rmsS": 1.293619223099113,
      "rmsQ": 1.926940764296063
    },
    {
      "name": "uniform",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.665367210890424,
      "prob": 0.6553852003888394,
      "meanS": -2.7877113038225835e-17,
      "rmsS": 0.8922775799068905,
      "rmsQ": 12.758168693485626
    },
    {
      "name": "uniform",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.268460627836372,
      "prob": 0.78376247719245,
      "meanS": -1.0372065242524631e-16,
      "rmsS": 0.7065869138721932,
      "rmsQ": 100.93765916621568
    },
    {
      "name": "uniform",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.873604182252947,
      "prob": 0.8427712499034469,
      "meanS": -5.990050668682475e-18,
      "rmsS": 0.6025157933766562,
      "rmsQ": 860.6983749567879
    },
    {
      "name": "uniform",
      "mu": 0.000001,
      "clamp": false,
      "Z": 26.08396321613846,
      "prob": 0.8982893501899212,
      "meanS": 2.8462827235904395e-17,
      "rmsS": 0.4845982664899203,
      "rmsQ": 69225.83723855465
    },
    {
      "name": "uniform",
      "mu": 0,
      "clamp": true,
      "Z": 0.5481451849103095,
      "prob": 0.22492677380035067,
      "meanS": -2.4477807768467875e-16,
      "rmsS": 1.761758582671563,
      "rmsQ": 0.5580762950543058
    },
    {
      "name": "random0",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.9564532764238165,
      "prob": 0.3466753233665658,
      "meanS": -0.0018314387963337866,
      "rmsS": 1.3205829782009486,
      "rmsQ": 1.9646075506652825
    },
    {
      "name": "random0",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.442387290128003,
      "prob": 0.6454204828760588,
      "meanS": -0.0000328617065686896,
      "rmsS": 0.9052120883715814,
      "rmsQ": 12.942921737523902
    },
    {
      "name": "random0",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.04460430884226,
      "prob": 0.7797458488346969,
      "meanS": -3.779798164518391e-7,
      "rmsS": 0.7131180954519422,
      "rmsQ": 101.8706477536279
    },
    {
      "name": "random0",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.649733307053943,
      "prob": 0.840657182199747,
      "meanS": -4.003157967446378e-9,
      "rmsS": 0.6065528966774799,
      "rmsQ": 866.4654078259672
    },
    {
      "name": "random0",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.860092134826722,
      "prob": 0.8974088400584126,
      "meanS": -4.210331762098057e-13,
      "rmsS": 0.486691332388004,
      "rmsQ": 69524.83591349225
    },
    {
      "name": "random0",
      "mu": 0,
      "clamp": true,
      "Z": 0.5091601065648547,
      "prob": 0.22422271147364803,
      "meanS": -0.004362475207295029,
      "rmsS": 1.7667140337580367,
      "rmsQ": 0.5667568517125599
    },
    {
      "name": "random1",
      "mu": 0.1,
      "clamp": false,
      "Z": 3.002448798227318,
      "prob": 0.35038478192811034,
      "meanS": -0.0006118892578424481,
      "rmsS": 1.3132998340728668,
      "rmsQ": 1.9604915500114417
    },
    {
      "name": "random1",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.50359234847633,
      "prob": 0.6482135939053087,
      "meanS": -0.000009828769043172534,
      "rmsS": 0.9016020951666291,
      "rmsQ": 12.892370657302935
    },
    {
      "name": "random1",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.106224505322777,
      "prob": 0.7808663029155246,
      "meanS": -1.1069032368701073e-7,
      "rmsS": 0.7113022488533012,
      "rmsQ": 101.61138179194359
    },
    {
      "name": "random1",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.711360370694983,
      "prob": 0.8412447916690489,
      "meanS": -1.1632128897846806e-9,
      "rmsS": 0.6054334774427556,
      "rmsQ": 864.8663243071245
    },
    {
      "name": "random1",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.921719295530327,
      "prob": 0.8976527437061899,
      "meanS": -1.2132584741379637e-13,
      "rmsS": 0.48611245001238657,
      "rmsQ": 69442.1414014271
    },
    {
      "name": "random1",
      "mu": 0,
      "clamp": true,
      "Z": 0.5211781724806851,
      "prob": 0.22471004806428108,
      "meanS": -0.0010307988445425894,
      "rmsS": 1.7632940231850913,
      "rmsQ": 0.584734071580823
    },
    {
      "name": "random2",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.6926851079338703,
      "prob": 0.327777304871614,
      "meanS": -0.003939984254506264,
      "rmsS": 1.3606353804692257,
      "rmsQ": 2.0138734334291075
    },
    {
      "name": "random2",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.118438264326746,
      "prob": 0.6299894252673012,
      "meanS": -0.00008072127795045156,
      "rmsS": 0.92497200243979,
      "rmsQ": 13.223816333631468
    },
    {
      "name": "random2",
      "mu": 0.001,
      "clamp": false,
      "Z": 11.718851199953965,
      "prob": 0.773627783395164,
      "meanS": -9.50640450503417e-7,
      "rmsS": 0.7229526529995236,
      "rmsQ": 103.27534297928834
    },
    {
      "name": "random2",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.323949427618977,
      "prob": 0.8374771427337184,
      "meanS": -1.0142676827910922e-8,
      "rmsS": 0.6125754995246261,
      "rmsQ": 875.068719457459
    },
    {
      "name": "random2",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.53430781460371,
      "prob": 0.8960999112441536,
      "meanS": -1.0727881685686827e-12,
      "rmsS": 0.4897862637855289,
      "rmsQ": 69966.95308953428
    },
    {
      "name": "random2",
      "mu": 0,
      "clamp": true,
      "Z": 0.4503740234006722,
      "prob": 0.22260479781907067,
      "meanS": -0.009374478791800547,
      "rmsS": 1.7780704620100147,
      "rmsQ": 0.556552844129448
    },
    {
      "name": "random3",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.61039712861051,
      "prob": 0.32330442997971237,
      "meanS": -0.005287232300351806,
      "rmsS": 1.3712526777539922,
      "rmsQ": 2.0436709915685567
    },
    {
      "name": "random3",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.034461645667042,
      "prob": 0.6258242791830148,
      "meanS": -0.00011113405300923135,
      "rmsS": 0.930259911297029,
      "rmsQ": 13.302292823180686
    },
    {
      "name": "random3",
      "mu": 0.001,
      "clamp": false,
      "Z": 11.634836999144225,
      "prob": 0.7719947452517123,
      "meanS": -0.0000013118807114187901,
      "rmsS": 0.7255551448323875,
      "rmsQ": 103.64751458359217
    },
    {
      "name": "random3",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.239934623906986,
      "prob": 0.8366363670335025,
      "meanS": -1.4002894608402765e-8,
      "rmsS": 0.6141579513910795,
      "rmsQ": 877.3293127611489
    },
    {
      "name": "random3",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.450293002490874,
      "prob": 0.8957569231922634,
      "meanS": -1.4811147211958742e-12,
      "rmsS": 0.4905940225957684,
      "rmsQ": 70082.34306110068
    },
    {
      "name": "random3",
      "mu": 0,
      "clamp": true,
      "Z": 0.45539419599106423,
      "prob": 0.22383783208255967,
      "meanS": -0.011377319992488925,
      "rmsS": 1.7698058794377027,
      "rmsQ": 0.6242580191046591
    },
    {
      "name": "random4",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.7021731387548433,
      "prob": 0.3288103234466102,
      "meanS": 0.004522128615506884,
      "rmsS": 1.358391867202262,
      "rmsQ": 2.015836088219922
    },
    {
      "name": "random4",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.135570597435666,
      "prob": 0.6308421906873343,
      "meanS": 0.00008894058751794223,
      "rmsS": 0.9238884325261046,
      "rmsQ": 13.209317916234754
    },
    {
      "name": "random4",
      "mu": 0.001,
      "clamp": false,
      "Z": 11.736227391841618,
      "prob": 0.7739627156645761,
      "meanS": 0.0000010391897778402948,
      "rmsS": 0.7224177389734093,
      "rmsQ": 103.19906316390565
    },
    {
      "name": "random4",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.341329851322293,
      "prob": 0.8376499982893965,
      "meanS": 1.10566238287319e-8,
      "rmsS": 0.612249655428751,
      "rmsQ": 874.6032648436611
    },
    {
      "name": "random4",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.551688299369903,
      "prob": 0.8961705850049636,
      "meanS": 1.1668328065941534e-12,
      "rmsS": 0.48961965697166093,
      "rmsQ": 69943.15297114187
    },
    {
      "name": "random4",
      "mu": 0,
      "clamp": true,
      "Z": 0.4587712198604677,
      "prob": 0.22324407578670177,
      "meanS": 0.011607418800929406,
      "rmsS": 1.773721029540264,
      "rmsQ": 0.5756058411779398
    },
    {
      "name": "random5",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.9663088424583806,
      "prob": 0.3473941064596189,
      "meanS": -0.0003851792917260142,
      "rmsS": 1.319143987491773,
      "rmsQ": 1.963191503173913
    },
    {
      "name": "random5",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.454696677886534,
      "prob": 0.6459842159203311,
      "meanS": -0.000006096920661026886,
      "rmsS": 0.9044842066461788,
      "rmsQ": 12.932588491081267
    },
    {
      "name": "random5",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.056976194411213,
      "prob": 0.7799717175887184,
      "meanS": -6.840324410239844e-8,
      "rmsS": 0.7127524165578396,
      "rmsQ": 101.8184165209129
    },
    {
      "name": "random5",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.662106203116927,
      "prob": 0.8407755055044341,
      "meanS": -7.17663968925598e-10,
      "rmsS": 0.6063276523143013,
      "rmsQ": 866.1436452163969
    },
    {
      "name": "random5",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.872465045023798,
      "prob": 0.8974579019164569,
      "meanS": -7.476454567537944e-14,
      "rmsS": 0.4865749440146447,
      "rmsQ": 69508.20960008104
    },
    {
      "name": "random5",
      "mu": 0,
      "clamp": true,
      "Z": 0.5100379470039923,
      "prob": 0.22418813401834617,
      "meanS": -0.0008360288278748792,
      "rmsS": 1.7668724343030302,
      "rmsQ": 0.5676984363406881
    },
    {
      "name": "power-2",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.775220654402987,
      "prob": 0.33343634537323147,
      "meanS": -0.003859795017419967,
      "rmsS": 1.34810883756431,
      "rmsQ": 1.9963321265832785
    },
    {
      "name": "power-2",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.218489678018962,
      "prob": 0.6348764447659493,
      "meanS": -0.00007459397378066,
      "rmsS": 0.918746335212044,
      "rmsQ": 13.134959733340738
    },
    {
      "name": "power-2",
      "mu": 0.001,
      "clamp": false,
      "Z": 11.819451526814824,
      "prob": 0.7755530073255391,
      "meanS": -8.6951729392276e-7,
      "rmsS": 0.7198724452395066,
      "rmsQ": 102.83534340239521
    },
    {
      "name": "power-2",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.4245592397676,
      "prob": 0.8384726771379218,
      "meanS": -9.246680887134674e-9,
      "rmsS": 0.6106964680009626,
      "rmsQ": 872.3845102414127
    },
    {
      "name": "power-2",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.634917763367245,
      "prob": 0.896507690301014,
      "meanS": -9.753059379244942e-13,
      "rmsS": 0.4888241812030144,
      "rmsQ": 69829.51765693509
    },
    {
      "name": "power-2",
      "mu": 0,
      "clamp": true,
      "Z": 0.4644155287117612,
      "prob": 0.2229020580665754,
      "meanS": -0.010502801924783768,
      "rmsS": 1.7759445972380412,
      "rmsQ": 0.5505991897595559
    },
    {
      "name": "power-1",
      "mu": 0.1,
      "clamp": false,
      "Z": 3.047119670294402,
      "prob": 0.353102369350648,
      "meanS": -0.0004940121269755857,
      "rmsS": 1.3078605003409576,
      "rmsQ": 1.9452313037301354
    },
    {
      "name": "power-1",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.547019886563123,
      "prob": 0.6501580512542957,
      "meanS": -0.000008887091666116197,
      "rmsS": 0.8990805892315874,
      "rmsQ": 12.855064016795286
    },
    {
      "name": "power-1",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.14962502292772,
      "prob": 0.7816485789762277,
      "meanS": -1.0233418519736728e-7,
      "rmsS": 0.7100316921713973,
      "rmsQ": 101.42971436372981
    },
    {
      "name": "power-1",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.754760503027402,
      "prob": 0.8416560142278285,
      "meanS": -1.0846793030136845e-9,
      "rmsS": 0.6046488492071092,
      "rmsQ": 863.7454571610843
    },
    {
      "name": "power-1",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.965119422813082,
      "prob": 0.8978238148987279,
      "meanS": -1.1411394654386574e-13,
      "rmsS": 0.4857060169609858,
      "rmsQ": 69384.08162260677
    },
    {
      "name": "power-1",
      "mu": 0,
      "clamp": true,
      "Z": 0.5255655920858594,
      "prob": 0.2243967485371236,
      "meanS": -0.001464450740127176,
      "rmsS": 1.765439311033741,
      "rmsQ": 0.5566147193579118
    },
    {
      "name": "power1",
      "mu": 0.1,
      "clamp": false,
      "Z": 3.040418549591645,
      "prob": 0.3526015187163243,
      "meanS": 0.0005798276041265869,
      "rmsS": 1.30883252850935,
      "rmsQ": 1.9464282773880073
    },
    {
      "name": "power1",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.539006652199198,
      "prob": 0.6497988794256656,
      "meanS": 0.000010462144384511509,
      "rmsS": 0.8995465425837892,
      "rmsQ": 12.861690887760153
    },
    {
      "name": "power1",
      "mu": 0.001,
      "clamp": false,
      "Z": 12.141575623966931,
      "prob": 0.7815039009419147,
      "meanS": 1.2054469615456163e-7,
      "rmsS": 0.7102668451786516,
      "rmsQ": 101.46330250613914
    },
    {
      "name": "power1",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.746710502159132,
      "prob": 0.8415799002091146,
      "meanS": 1.2779588314737136e-9,
      "rmsS": 0.6047941544102471,
      "rmsQ": 863.953026297579
    },
    {
      "name": "power1",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.95706941340908,
      "prob": 0.8977921272210151,
      "meanS": 1.344435985410366e-13,
      "rmsS": 0.4857813265968574,
      "rmsQ": 69394.83975538131
    },
    {
      "name": "power1",
      "mu": 0,
      "clamp": true,
      "Z": 0.5258705788963642,
      "prob": 0.22443077204055673,
      "meanS": 0.0015114136593892128,
      "rmsS": 1.765229959535964,
      "rmsQ": 0.5575291679934257
    },
    {
      "name": "power2",
      "mu": 0.1,
      "clamp": false,
      "Z": 2.729594372531257,
      "prob": 0.33021964957439615,
      "meanS": 0.005274399634243986,
      "rmsS": 1.3551437462935578,
      "rmsQ": 2.004896221445272
    },
    {
      "name": "power2",
      "mu": 0.01,
      "clamp": false,
      "Z": 7.161870184552188,
      "prob": 0.6321232717354142,
      "meanS": 0.00010352520997329631,
      "rmsS": 0.9222569837557274,
      "rmsQ": 13.184856232999994
    },
    {
      "name": "power2",
      "mu": 0.001,
      "clamp": false,
      "Z": 11.762494809526101,
      "prob": 0.774467022693343,
      "meanS": 0.000001210159080379635,
      "rmsS": 0.721611554198018,
      "rmsQ": 103.08374377856255
    },
    {
      "name": "power2",
      "mu": 0.0001,
      "clamp": false,
      "Z": 16.367596736062236,
      "prob": 0.8379105358480948,
      "meanS": 1.2879423177272908e-8,
      "rmsS": 0.6117581968272318,
      "rmsQ": 873.901193883999
    },
    {
      "name": "power2",
      "mu": 0.000001,
      "clamp": false,
      "Z": 25.57795517656275,
      "prob": 0.8962772109830134,
      "meanS": 1.3594944408818745e-12,
      "rmsS": 0.489368188808334,
      "rmsQ": 69907.230237774
    },
    {
      "name": "power2",
      "mu": 0,
      "clamp": true,
      "Z": 0.46609326807244195,
      "prob": 0.22312730075308537,
      "meanS": 0.011287744270426926,
      "rmsS": 1.7745269597675084,
      "rmsQ": 0.5569835361504376
    }
  ]
}
~~~
