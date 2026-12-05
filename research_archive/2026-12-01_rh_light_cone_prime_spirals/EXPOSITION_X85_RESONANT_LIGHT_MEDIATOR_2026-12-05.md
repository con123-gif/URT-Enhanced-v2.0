# X85 — resonant quantum mediator generates inverse-square scaling but destabilizes regular heavy-particle shapes

2026-12-05. Research Synthesis lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the restricted leading Born–Oppenheimer result. Independent audit pending; P1/G1 remain open. Prior X84 (876597cab4da2744630677b7d17f79e9da404498) used a prescribed area potential to stabilize the shape. Here replace it with a microscopic contact-interaction model. Read AGENTS, docs/RESEARCH_STATE, runner RESEARCH_LOG and RESEARCH_PROTOCOL, docs/CONTINUITY_PROTOCOL, BOARD, EXPOSITION and OBLIGATIONS, X84 and latest available summary (cb158fb, general CI PASS, not a check of this new result). Recursive tree search for Efimov/Born–Oppenheimer/Bethe–Peierls/mediator/zero-range showed mediator-related peer paths but no named Efimov result; peer contents not exhaustively audited. No gates, shared board or schedules modified.

Hypothesis: a light quantum particle shared by heavy particles at a zero-range s-wave resonance could supply a genuine shape-dependent inverse-square interaction, instead of prescribing one. Known two-center physics: https://journals.aps.org/pra/abstract/10.1103/kxd7-t5rc (2026-06-22), https://arxiv.org/abs/2601.20762 (2026-01-28). We derive the multicenter leading BO version independently below; no literature novelty claim.

Let N=3 or 4 identical fixed heavy centers in 3D and one light particle of mass m, neglect direct heavy-heavy forces and BO derivative corrections. Outside centers a negative-energy bound state has psi=sum_i C_i exp(-kappa r_i)/r_i, E=-hbar^2 kappa^2/(2m). At each center the Bethe–Peierls condition fixes the ratio of constant to singular term to -1/a_s. Thus (kappa-1/a_s) C_i=sum_{j!=i} exp(-kappa d_ij)/d_ij C_j. The positive ground-state branch satisfies kappa=1/a_s+lambda_max(A), with positive off-diagonal A and zero diagonal. At unitarity 1/a_s=0. Define R as RMS pair distance, d_ij=R D_ij, mean D_ij^2=1, k=kappa R, b=R/a_s. Then k=b+lambda_max(exp(-k D_ij)/D_ij). This derives E=-hbar^2 k(shape)^2/(2m R^2) at b=0 without prescribing the angular function. N=2 recovers k=W(1). The regular N=3,4 shapes give k0=W(N-1) at b=0. No prime, zeta or golden inputs.

Exact obstruction: for k>=0 and p>0, f(x)=exp(-k sqrt(x)) x^(-p/2) is strictly convex on x>0 (both factors positive decreasing convex, so their product has positive second derivative). The all-ones unit-vector Rayleigh quotient gives lambda_max >= (N-1) mean_{i<j} f(D_ij^2) >= (N-1) exp(-k), strictly greater for any nonregular shape. The positive Perron eigenvalue is nonincreasing in k (entrywise monotonicity), and k-b increases strictly. Hence for any b with regular positive root, k(shape)>k0 and the light ground energy is strictly LOWER for any distorted geometry at fixed R. At unitarity the regular shape is a strict maximum, not minimum, of the hyperangular BO potential. More strongly, for a smooth nontrivial shape perturbation whose squared pair distances change to first order, the Jensen difference is quadratic and positive, so the Hessian has strictly negative curvature along it. For a nonrotating zero-energy expansion of the classical equal-mass heavy subsystem, leading BO homogeneity gives conserved shape energy in d tau=dt/R^2 and a logarithmic clock coordinate on exact self-similar escape, but a negative shape Hessian yields an exponentially growing perturbation in tau. The regular N=3 and N=4 configurations have realizable distance-changing directions; rotation, nonregular equilibria and quantum heavy dynamics are NOT excluded. This does not prove instability of all mediated configurations.

Specific curvature control: perturb two squared edges by +/-epsilon, all others unchanged (realizable near a nondegenerate simplex). At fixed k0, f''(1)=exp(-k0)(k0^2+3k0+3)/4 for p=1. The Rayleigh-root shift to second order is 2 f''(1) epsilon^2/[N(1+k0)] at b=0. For dimensionless energy -k^2, the second derivative of its Rayleigh-root bound is -8 k0 f''(1)/[N(1+k0)]. The exact eigenvalue root may have still more negative curvature. All energy factors have correct units hbar^2/(2mR^2). Direct falsifiable BO prediction: distorting an equilateral triangle or regular tetrahedron at fixed RMS separation increases light-particle binding energy magnitude, rather than restoring the regular geometry.

Controls: p=.5,2,3 in dimensionless kernel exp(-kD)/D^p are mathematical generic power controls, NOT alternative derived physical Green functions; b=-.8,.6 controls compare shapes at fixed R with finite scattering length and therefore do not preserve expansion homogeneity. Random center positions in 3D normalized to RMS distance; rejection avoids D<.2. No fit. Independent lower bound from Rayleigh root, exact two-center reference and regular root residual checks. Jacobi symmetric eigensolver and bisection. Finite precision only. No time integration asserted; stability conclusion is from Hessian and exact homogeneity. The BO approximation omits heavy kinetic geometric corrections and recoil, and uses an ideal zero-range resonance, no causal relativistic propagation or laboratory validation. No arithmetic modes emerged. Next: investigate whether an excited or degenerate mediator branch (or competing independently motivated repulsive interaction) supplies angular restoration, keeping mass and scattering parameters explicit; do not tune to zeta.

Executed JS sandbox summary:
```json
{
  "randomCases": 600,
  "physicalUnitaryCases": 50,
  "maxResidual": 5.329070518200751e-15,
  "minGap": 0.0022423935411711726,
  "minRayGap": 0.0018400555904434235,
  "two": 0.5671432904097837,
  "curv": [
    {
      "n": 3,
      "eps": 0.01,
      "k0": 0.8526055020137255,
      "c": -0.9717595836145065,
      "cr": -0.8220909134459831,
      "bound": -0.8220159551641693
    },
    {
      "n": 3,
      "eps": 0.005,
      "k0": 0.8526055020137255,
      "c": -0.971679018126892,
      "cr": -0.8220346933818234,
      "bound": -0.8220159551641693
    },
    {
      "n": 3,
      "eps": 0.0025,
      "k0": 0.8526055020137255,
      "c": -0.9716588787966884,
      "cr": -0.8220206395748164,
      "bound": -0.8220159551641693
    },
    {
      "n": 3,
      "eps": 0.00125,
      "k0": 0.8526055020137255,
      "c": -0.9716538438908628,
      "cr": -0.8220171258699338,
      "bound": -0.8220159551641693
    },
    {
      "n": 4,
      "eps": 0.01,
      "k0": 1.04990889496404,
      "c": -0.7441803404262259,
      "cr": -0.6500023114242026,
      "bound": -0.6499460874058215
    },
    {
      "n": 4,
      "eps": 0.005,
      "k0": 1.04990889496404,
      "c": -0.7441181609024738,
      "cr": -0.6499601423648471,
      "bound": -0.6499460874058215
    },
    {
      "n": 4,
      "eps": 0.0025,
      "k0": 1.04990889496404,
      "c": -0.7441026174603849,
      "cr": -0.6499496011258543,
      "bound": -0.6499460874058215
    },
    {
      "n": 4,
      "eps": 0.00125,
      "k0": 1.04990889496404,
      "c": -0.744098731502163,
      "cr": -0.6499469657228474,
      "bound": -0.6499460874058215
    }
  ],
  "regular": [
    {
      "n": 3,
      "k": 0.8526055020137255
    },
    {
      "n": 4,
      "k": 1.04990889496404
    }
  ]
}
```

Reproduction (Node-compatible):
```javascript
const experiment=()=>{
const assert=(x,m)=>{if(!x)throw Error(m)};
let seed=852026;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function lambda(A){A=A.map(r=>r.slice());let n=A.length;for(let it=0;it<100;it++){let p=0,q=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>Math.abs(A[p][q])){p=i;q=j}if(Math.abs(A[p][q])<1e-13)break;let t=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(t),s=Math.sin(t),a=A[p][p],b=A[q][q],d=A[p][q];for(let i=0;i<n;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[i][p]=A[p][i]=c*x-s*y;A[i][q]=A[q][i]=s*x+c*y}A[p][p]=c*c*a-2*s*c*d+s*s*b;A[q][q]=s*s*a+2*s*c*d+c*c*b;A[p][q]=A[q][p]=0}return Math.max(...A.map((r,i)=>r[i]))}
const mat=(D,k,p)=>D.map((r,i)=>r.map((d,j)=>i===j?0:Math.exp(-k*d)/d**p));
function root(D,p,b,ray=false){let f=k=>{let A=mat(D,k,p);return (ray?A.flat().reduce((a,v)=>a+v,0)/D.length:lambda(A))+b-k};if(f(0)<=0)return null;let lo=0,hi=1;while(f(hi)>0)hi*=2;for(let i=0;i<60;i++){let m=(lo+hi)/2;if(f(m)>0)lo=m;else hi=m}return (lo+hi)/2}
const regular=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i!==j)));
function randomD(n){for(;;){let X=Array.from({length:n},()=>Array.from({length:3},()=>2*rng()-1)),D=X.map(x=>X.map(y=>Math.hypot(...x.map((z,i)=>z-y[i])))),scale=Math.sqrt(D.flat().reduce((a,v)=>a+v*v,0)/(n*(n-1)));D=D.map(r=>r.map(d=>d/scale));if(D.flat().filter(x=>x>0).every(x=>x>.2))return D}}
let rows=[],maxResidual=0,minGap=Infinity,minRayGap=Infinity;
for(let n of [3,4])for(let p of [.5,1,2,3])for(let b of [0,-.8,.6]){let k0=root(regular(n),p,b);assert(Math.abs(k0-b-(n-1)*Math.exp(-k0))<1e-12,"regular");for(let i=0;i<25;i++){let D=randomD(n),k=root(D,p,b),r=root(D,p,b,true);let residual=Math.abs(lambda(mat(D,k,p))+b-k);assert(k>=r-1e-11&&r>k0&&residual<1e-10,"Jensen");maxResidual=Math.max(maxResidual,residual);minGap=Math.min(minGap,k-k0);minRayGap=Math.min(minRayGap,r-k0);rows.push({n,p,b,D,k,r,k0,residual})}}
let curv=[];for(let n of [3,4]){let k0=root(regular(n),1,0),fpp=Math.exp(-k0)*(k0*k0+3*k0+3)/4;
for(let eps of [.01,.005,.0025,.00125]){let D=regular(n);D[0][1]=D[1][0]=Math.sqrt(1+eps);D[0][2]=D[2][0]=Math.sqrt(1-eps);let k=root(D,1,0),r=root(D,1,0,true);let c=-2*(k*k-k0*k0)/eps**2,cr=-2*(r*r-k0*k0)/eps**2,bound=-8*k0*fpp/(n*(1+k0));assert(c<0&&cr<0&&c<=cr+1e-8&&Math.abs(cr-bound)<.001,"curvature");curv.push({n,eps,k0,c,cr,bound})}}
let two=root(regular(2),1,0);assert(Math.abs(two-.5671432904097838)<1e-12,"two center");return {summary:{randomCases:rows.length,physicalUnitaryCases:rows.filter(r=>r.p===1&&r.b===0).length,maxResidual,minGap,minRayGap,two,curv,regular:[3,4].map(n=>({n,k:root(regular(n),1,0)}))},rows}
};
console.log(JSON.stringify(experiment(),null,2));
```

Full numeric rows are deterministically reproduced by the code with the given seed.
