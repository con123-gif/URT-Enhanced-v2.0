# SC26 — Repulsive radial wave saturation removes energetically stable nodal scale ladders

2026-12-02. Dedicated independent RH-as-physics lane. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 753a93f9cc893eb4eaebf903f7f386ee2b269f04, SC25 432453c66fdd67d063eab78affb94d821cd141df, main computation b5cf0ec045a5b69b1d94193f72665477940b01a7, critical threshold b73dbb8894074ae588fa64dd19f514e86352c693 and PSI20 f50268de6224a44f3937aa3ecf3ad503b01a10dc checked. Earlier P-M5 derives linear inverse-square log-radius nodes and negative levels; SC25 shows contrast shifts the mean threshold; PCT20 investigates material spinodal and coarsening, not the radial condensate branch; PSI20 addresses linear angular scattering. This cycle tests self-generated nonlinear radial density and energetics rather than another prescribed log-periodic threshold sweep. The physical suppression of singular inverse-square collapse by contact repulsion is already known (Sakaguchi and Malomed, Phys Rev A 83 013607, https://doi.org/10.1103/PhysRevA.83.013607 ; review https://arxiv.org/abs/1804.06607). No literature novelty claimed. Full historical transcripts and unrelated Cathedral archives not recovered or changed.

## Physical model and exact scoped result

Consider a dilute 3D repulsive condensate restricted to the s-wave radial subspace on a spherical shell a<r<a exp(L) with hard walls, independently calibrated central potential -hbar² g/(2m r²), g>0, and repulsive contact coefficient G>0 (energy times volume). For R=r/a and physical field Psi=u(R)/(sqrt(4 pi a³) R), number Npart=int |u|² dR, dimensionless energy unit E0=hbar²/(2ma²), b=G/(4 pi a³ E0), time tau=E0 t/hbar. Mean-field equation i u_tau=-u_RR-g u/R²+b |u|²u/R². Number and real Hamiltonian E=int (|u'|²-g |u|²/R²+b |u|⁴/(2R²)) dR conserved for regular solutions; E is bounded below on finite shell (not necessarily positive). This is nonrelativistic unitary mean-field evolution, not relativistic causality. No zeta amplitudes, primes, or log-periodic material coefficients are in the uniform model.

Real stationary u solves -u''+(-g+b u²)u/R²=mu u. A strictly positive stationary solution at mu=0 exists if g>1/4+(pi/L)^2: the linear quadratic form has a negative direction by the exact SC25 transform, and the positive quartic controls large amplitudes on the bounded interval. Direct minimization gives a nonzero minimizer; taking modulus cannot increase kinetic energy, and the ODE uniqueness/maximum principle gives strict interior positivity. Conversely below or at the threshold, E>=0 with equality only at zero, and a nonzero mu=0 solution is excluded by multiplying the equation by u and integrating. This threshold is a vacuum energy minimization condition, not a fixed-number dynamical transition; number cannot be created by autonomous evolution.

For mu=0 uniform g, the maximum of any strictly positive solution is <=sqrt(g/b) by u''<=0 there; equality is impossible because u'=0 and the constant solution at equality would violate Dirichlet boundaries by ODE uniqueness. Hence everywhere u''=(b u²-g)u/R²<0: u is strictly concave and has exactly one radial probability maximum, regardless of the count of linear negative levels. For mu<=0 the same unimodality holds for power-law potential -g/R^p with p>=2: the sign of u'' is the sign of b u²-[g R^(2-p)+mu R²], whose bracketed threshold is nonincreasing in R. At an interior point with u'=0 and u''>=0, u² is at least the local threshold; thereafter u cannot decrease and reach the outer zero boundary. This follows by comparison with the constant initial value while the threshold is nonincreasing; the constant-threshold equality case is excluded by ODE uniqueness. Thus any interior stationary point must be a strict maximum. This concerns shell probability density |u|² dR, NOT pointwise 3D density |Psi|² or probability per unit log radius.

For a positive stationary u, the ground-state transform yields the exact grand-energy identity for admissible complex v:
E[v]-E[u]-mu(Npart[v]-Npart[u]) = int u² |(v/u)'|² dR + (b/2) int R^(-2)(|v|²-u²)^2 dR.
Proof: substitute the stationary equation into the quadratic ground-state transform and expand the quartic square; first establish for smooth compactly supported tests and extend by density (equivalently nonnegative closed quadratic form). At fixed number this proves global energetic minimality and uniqueness up to constant phase for a positive stationary solution. At mu=0 changing b just rescales u by b^(-1/2) and Npart by b^(-1), so golden b cannot select a new dimensionless pattern.

For a real sign-changing stationary u with m interior nodes (simple by ODE uniqueness), the imaginary-sector Hessian L_-=-d²/dR²-g/R²+b u²/R²-mu has eigenfunction u with eigenvalue zero. Sturm oscillation gives exactly m negative eigenvalues. Each imaginary direction is tangent to the fixed-number manifold, and exact normalization v_eps=(u+i eps w)/sqrt(1+eps² ||w||²/||u||²) changes constrained energy by eps² <w,L_- w>+O(eps^4). Thus every radial nodal branch has at least m negative constrained energy directions: it is not an energetic local minimum. This does NOT prove exponential Bogoliubov instability, exclude metastability in conservative dynamics, or prove relaxation to the ground state; dissipation or coupling to other channels would need independent modeling. The result does not exclude excited frequency spectra, angular vortices, or all nonlinear architectures. For general bounded radial potential the same nodal Hessian theorem holds; positive minima can be multi-peaked when external material contrast imposes a structure.

## Executed numerical experiment

Use x=log R, u=exp(x/2) f; mu=0 stationary equation -f_xx+(1/4-g_eff)f+b exp(x) f³=0, g_eff=g R^(2-p) or specified contrast. Standard symmetric second difference, Dirichlet x endpoints, Newton line search and continuation from discrete linear bifurcations, symmetric tridiagonal inertia at +/-1e-6 in log-form (not physical temporal eigenvalues). Positive diagonal norm weights imply preservation of inertia under conversion to the physical generalized form. This is a finite mesh check, not a validated continuum eigenvalue enclosure. First exploratory run checked stationary states; second run reached phase-energy checks but summary aggregation collided with a numeric random-phase field; authoritative rerun below corrects that key and includes exact-number normalized imaginary perturbations and direct nonlinear energies. Local JavaScript, no CI/lab execution claimed.

40 stationary solves, including 8 uniform branches at two resolutions, 12 positive uniform controls (4 shell lengths and 3 repulsions including golden), 8 power-law controls and 12 seeded random-phase material profiles. No target fitting. Max residual 1.083005685131866e-9; max relative peak difference between two meshes for uniform branches 0.00024883447120771507. At L=4,g=12,b=1 all four branches have respectively 0,1,2,3 nodes and the same number of negative imaginary directions; peak counts 1,2,3,4. At N=479 their peak amplitudes are 3.4632664053146343, 3.4546703107002497, 3.3691149784048218, 2.434449983393153. Different branches at mu=0 have different particle numbers; no direct between-branch energy comparison is made. The within-branch perturbation is at fixed number. Twelve direct perturbation evaluations across three excited branches and two meshes give negative energy changes at both eps=.002 and .001; max relative error vs quadratic curvature 0.000031335851608194076. Random-phase controls have peak counts 1, 2, 2, 2, 2, 2, 1, 1, 3, 2, 2, 1, all nodeless; variation is finite seeded sample dispersion, not statistical error of an experimental measurement. Uniform, golden b and non-golden b cases all have one peak. Golden b is only an amplitude control, not an independently selected ratio. This distinguishes self-generated radial saturation from externally imprinted peaks.

Experimentally calibrate m,a,G,g and actual potential exponent independently, prepare s-wave radial stationary states at measured number/chemical potential and count shell-probability peaks with spherical density reconstruction. Perturb the imaginary field quadrature with a small shaped coherent pulse, hold particle number fixed, and measure energetic curvature or dissipative response with independently calibrated losses. Compare ground, nodal and externally modulated radial cases. The model predicts negative constrained energy curvature for every excited radial node count and a single peak for the uniform inverse-square positive state at mu<=0. It does not predict a decay time. Finite shell size, possible anisotropic inverse-square dipole implementation, finite contact range, diluteness, preparation and temperature are limitations. mu=0 finite shell is a particular preparation, not a dynamical law for arbitrary number; the infinite-radius fixed-number limit is not established. No prime or zeta spectrum emerges; no RH proof.

## Reproduction (authoritative executed code)

~~~js
function experiment(){
 const phi=(1+Math.sqrt(5))/2;let seed=20261202;
 const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function solve(L,N,b,gfun,branch,gTarget){
  const h=L/(N+1),off=-1/h**2,x=Array.from({length:N},(_,i)=>(i+1)*h),w=x.map(t=>b*Math.exp(t)),base=2/h**2+.25;
  function F(f,g){return f.map((v,i)=>(base-gfun(x[i],g))*v+off*((f[i-1]||0)+(f[i+1]||0))+w[i]*v**3);}
  const norm=f=>Math.max(...f.map(Math.abs));
  function tri(di,rhs){let d=di.slice(),r=rhs.slice();for(let i=1;i<N;i++){if(Math.abs(d[i-1])<1e-14)throw Error("pivot");let m=off/d[i-1];d[i]-=m*off;r[i]-=m*r[i-1];}r[N-1]/=d[N-1];for(let i=N-2;i>=0;i--)r[i]=(r[i]-off*r[i+1])/d[i];return r;}
  function newton(f,g){for(let j=0;j<90;j++){let z=F(f,g),e=norm(z);if(e<2e-9)return f;let d=f.map((v,i)=>base-gfun(x[i],g)+3*w[i]*v*v),step=tri(d,z),t=1;for(;t>1e-7;t*=.5){let v=f.map((v,i)=>v-t*step[i]);if(norm(F(v,g))<e){f=v;break;}}if(t<=1e-7)throw Error("line search "+e);}throw Error("iterations");}
  let f,g;
  if(branch===0){let cap=Math.sqrt(Math.max(...x.map(s=>gfun(s,gTarget)))/b);f=x.map(t=>Math.exp(-t/2)*cap);g=gTarget;f=newton(f,g);}
  else {
   let gc=.25+4/h**2*Math.sin(branch*Math.PI/(2*(N+1)))**2;g=gc+.025;if(g>gTarget)throw Error("branch threshold");
   let s=x.map(t=>Math.sin(branch*Math.PI*t/L)),A=Math.sqrt(.025*s.reduce((a,v)=>a+v*v,0)/s.reduce((a,v,i)=>a+w[i]*v**4,0));f=newton(s.map(v=>A*v),g);
   while(g<gTarget-1e-12){g=Math.min(g+.075,gTarget);f=newton(f,g);}
  }
  let u=f.map((v,i)=>v*Math.exp(x[i]/2)),nodes=0,peaks=0;
  let signs=u.filter(v=>Math.abs(v)>1e-8).map(Math.sign);for(let i=1;i<signs.length;i++)if(signs[i]!==signs[i-1])nodes++;
  let au=[0,...u.map(Math.abs),0];for(let i=1;i<au.length-1;i++)if(au[i]>au[i-1]&&au[i]>=au[i+1])peaks++;
  let diag=f.map((v,i)=>base-gfun(x[i],g)+w[i]*v*v);
  function inertia(shift){let p=diag[0]-shift,k=+(p<0);for(let i=1;i<N;i++){if(Math.abs(p)<1e-14)throw Error("inertia pivot");p=diag[i]-shift-off**2/p;k+=+(p<0);}return k;}
  let negative=inertia(-1e-6),belowPositive=inertia(1e-6),res=norm(F(f,g));
  const massOf=v=>h*v.reduce((a,y,i)=>a+Math.exp(2*x[i])*y*y,0);
  let mass=massOf(f);
  if(norm(u)<.01||negative!==nodes||belowPositive!==nodes+1||res>2e-9)throw Error(JSON.stringify({L,N,branch,g,nodes,negative,belowPositive,res,amp:norm(u)}));
  const row={L,N,b,branch,g,nodes,peaks,negative,belowPositive,res,mass,amp:norm(u)};
  if(branch>1){
   let v=x.map(t=>Math.sin(Math.PI*t/L)),d=diag.map(y=>y+gTarget+1);
   for(let j=0;j<250;j++){v=tri(d,v);let z=norm(v);v=v.map(y=>y/z);}
   let z=Math.sqrt(mass/massOf(v));v=v.map(y=>y*z);
   const q=h*v.reduce((a,y,i)=>a+y*(diag[i]*y+off*((v[i-1]||0)+(v[i+1]||0))),0);
   const energy=(re,im)=>{let e=0;for(let i=0;i<=N;i++){e+=(((re[i]||0)-(re[i-1]||0))**2+((im[i]||0)-(im[i-1]||0))**2)/h**2;if(i<N){let rho=re[i]**2+im[i]**2;e+=(.25-gfun(x[i],g))*rho+.5*w[i]*rho*rho;}}return h*e;};
   let E=energy(f,f.map(()=>0)),tests=[];
   for(let eps of [.002,.001]){let normFactor=1/Math.sqrt(1+eps*eps),re=f.map(y=>y*normFactor),im=v.map(y=>eps*y*normFactor),delta=energy(re,im)-E,relMass=(massOf(re)+massOf(im))/mass-1;let ratio=delta/(eps*eps*q);if(!(q<0&&delta<0&&Math.abs(ratio-1)<.01&&Math.abs(relMass)<1e-12))throw Error(JSON.stringify({q,delta,ratio,relMass}));tests.push({eps,delta,ratio,relMass});}
   row.phaseTest={q,tests};
  }
  return row;
 }
 let rows=[];for(let N of [239,479])for(let branch of [1,2,3,4])rows.push({kind:"uniform",...solve(4,N,1,(x,g)=>g,branch,12)});
 for(let L of [3,4,5,6])for(let b of [1,phi,2])rows.push({kind:"uniform-ground",...solve(L,239,b,(x,g)=>g,0,12)});
 for(let p of [1.8,2,2.2,2.5])for(let N of [239,479])rows.push({kind:"power",p,...solve(4,N,1,(x,g)=>g*Math.exp((2-p)*x),0,12)});
 for(let i=0;i<12;i++){let phase=2*Math.PI*rnd(),phase2=2*Math.PI*rnd(),q=1+2*rnd();rows.push({kind:"random-phase",phase,phase2,q,...solve(4,239,1,(x,g)=>g+2*Math.cos(q*x+phase)+Math.cos(2*q*x+phase2),0,12)});}
 if(rows.filter(r=>r.kind==="uniform"&&r.branch>1).some(r=>r.peaks!==r.branch))throw Error("expected nodal peaks");
 if(rows.filter(r=>r.kind==="uniform-ground"||(r.kind==="uniform"&&r.branch===1)||r.kind==="power"&&r.p>=2).some(r=>r.peaks!==1||r.nodes!==0))throw Error("unimodality");
 let maxRes=Math.max(...rows.map(r=>r.res));let maxAmpDiff=0;
 for(let branch of [1,2,3,4]){let rr=rows.filter(r=>r.kind==="uniform"&&r.branch===branch);maxAmpDiff=Math.max(maxAmpDiff,Math.abs(rr[0].amp/rr[1].amp-1));}
 let maxPhaseError=Math.max(...rows.flatMap(r=>r.phaseTest?r.phaseTest.tests.map(t=>Math.abs(t.ratio-1)):[]));
 return {rows,maxRes,maxAmpDiff,maxPhaseError};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full receipt
~~~json
{
  "rows": [
    {
      "kind": "uniform",
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 1,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.2960299500264227e-11,
      "mass": 452.42000763538744,
      "amp": 3.4632655252104407
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 2,
      "g": 12,
      "nodes": 1,
      "peaks": 2,
      "negative": 1,
      "belowPositive": 2,
      "res": 3.1725733151688473e-12,
      "mass": 419.73507939805506,
      "amp": 3.4546611421400963,
      "phaseTest": {
        "q": -366.20203422795765,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.0014647622359014179,
            "ratio": 0.9999686641483918,
            "relMass": 6.661338147750939e-16
          },
          {
            "eps": 0.001,
            "delta": -0.00036619916540381325,
            "ratio": 0.9999921660070774,
            "relMass": 4.440892098500626e-16
          }
        ]
      }
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 3,
      "g": 12,
      "nodes": 2,
      "peaks": 3,
      "negative": 2,
      "belowPositive": 3,
      "res": 2.0685675394815917e-12,
      "mass": 337.11725000452446,
      "amp": 3.369126021218752,
      "phaseTest": {
        "q": -143.66641455401813,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.0005746597556584021,
            "ratio": 0.9999897287099272,
            "relMass": 1.3322676295501878e-15
          },
          {
            "eps": 0.001,
            "delta": -0.00014366604564219898,
            "ratio": 0.9999974321638061,
            "relMass": 2.220446049250313e-16
          }
        ]
      }
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 4,
      "g": 12,
      "nodes": 3,
      "peaks": 4,
      "negative": 3,
      "belowPositive": 4,
      "res": 1.1948220191015935e-12,
      "mass": 127.64950242434483,
      "amp": 2.435055758467452,
      "phaseTest": {
        "q": -20.43428603569493,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.00008173675604822295,
            "ratio": 0.9999952519192976,
            "relMass": 2.220446049250313e-16
          },
          {
            "eps": 0.001,
            "delta": -0.000020434261779944674,
            "ratio": 0.9999988129876319,
            "relMass": 0
          }
        ]
      }
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 1,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 2.951594524347456e-11,
      "mass": 452.40675872382974,
      "amp": 3.4632664053146343
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 2,
      "g": 12,
      "nodes": 1,
      "peaks": 2,
      "negative": 1,
      "belowPositive": 2,
      "res": 1.674393956818676e-11,
      "mass": 419.717320273189,
      "amp": 3.4546703107002497,
      "phaseTest": {
        "q": -366.1627486297909,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.0014646051086835143,
            "ratio": 0.9999686711470371,
            "relMass": 2.220446049250313e-16
          },
          {
            "eps": 0.001,
            "delta": -0.0003661598807713773,
            "ratio": 0.9999921678040044,
            "relMass": 2.220446049250313e-16
          }
        ]
      }
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 3,
      "g": 12,
      "nodes": 2,
      "peaks": 3,
      "negative": 2,
      "belowPositive": 3,
      "res": 7.970513138388924e-12,
      "mass": 337.08046148391253,
      "amp": 3.3691149784048218,
      "phaseTest": {
        "q": -143.62380937196892,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.000574489337916706,
            "ratio": 0.9999897308614855,
            "relMass": -2.220446049250313e-16
          },
          {
            "eps": 0.001,
            "delta": -0.00014362344064533517,
            "ratio": 0.9999974326914502,
            "relMass": 0
          }
        ]
      }
    },
    {
      "kind": "uniform",
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 4,
      "g": 12,
      "nodes": 3,
      "peaks": 4,
      "negative": 3,
      "belowPositive": 4,
      "res": 3.882061339055554e-12,
      "mass": 127.53656755923859,
      "amp": 2.434449983393153,
      "phaseTest": {
        "q": -20.405172981676003,
        "tests": [
          {
            "eps": 0.002,
            "delta": -0.00008162030447517177,
            "ratio": 0.9999952530231845,
            "relMass": -5.551115123125783e-16
          },
          {
            "eps": 0.001,
            "delta": -0.000020405148766444725,
            "ratio": 0.9999988132797846,
            "relMass": -9.992007221626409e-16
          }
        ]
      }
    },
    {
      "kind": "uniform-ground",
      "L": 3,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.5143974962938955e-10,
      "mass": 153.53960715615884,
      "amp": 3.4545368633129194
    },
    {
      "kind": "uniform-ground",
      "L": 3,
      "N": 239,
      "b": 1.618033988749895,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.1593215276661795e-10,
      "mass": 94.89269584181247,
      "amp": 2.7157889146072485
    },
    {
      "kind": "uniform-ground",
      "L": 3,
      "N": 239,
      "b": 2,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.0408918171833648e-10,
      "mass": 76.76980357807774,
      "amp": 2.44272644190747
    },
    {
      "kind": "uniform-ground",
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.453930309480711e-10,
      "mass": 452.420007635383,
      "amp": 3.4632655252102813
    },
    {
      "kind": "uniform-ground",
      "L": 4,
      "N": 239,
      "b": 1.618033988749895,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.1535661315065227e-10,
      "mass": 279.61094190915645,
      "amp": 2.7226509641838437
    },
    {
      "kind": "uniform-ground",
      "L": 4,
      "N": 239,
      "b": 2,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.0252421134282486e-10,
      "mass": 226.21000381769304,
      "amp": 2.4488985379257833
    },
    {
      "kind": "uniform-ground",
      "L": 5,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.461391008206192e-10,
      "mass": 1264.8768508494782,
      "amp": 3.4640286512095884
    },
    {
      "kind": "uniform-ground",
      "L": 5,
      "N": 239,
      "b": 1.618033988749895,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.127595794514491e-10,
      "mass": 781.7368854079077,
      "amp": 2.723250896739607
    },
    {
      "kind": "uniform-ground",
      "L": 5,
      "N": 239,
      "b": 2,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.0243894621453364e-10,
      "mass": 632.438425424735,
      "amp": 2.4494381494947732
    },
    {
      "kind": "uniform-ground",
      "L": 6,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.4457590680194699e-10,
      "mass": 3473.423893589463,
      "amp": 3.4640956522848976
    },
    {
      "kind": "uniform-ground",
      "L": 6,
      "N": 239,
      "b": 1.618033988749895,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.1271161781678529e-10,
      "mass": 2146.694023574296,
      "amp": 2.7233035697272863
    },
    {
      "kind": "uniform-ground",
      "L": 6,
      "N": 239,
      "b": 2,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.0311751452718454e-10,
      "mass": 1736.711946794736,
      "amp": 2.4494855264094952
    },
    {
      "kind": "power",
      "p": 1.8,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.0611955758577096e-11,
      "mass": 885.7550091794944,
      "amp": 4.761477785729001
    },
    {
      "kind": "power",
      "p": 1.8,
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 2.5728752461873228e-11,
      "mass": 885.7083053881873,
      "amp": 4.761581273366767
    },
    {
      "kind": "power",
      "p": 2,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.453930309480711e-10,
      "mass": 452.420007635383,
      "amp": 3.4632655252102813
    },
    {
      "kind": "power",
      "p": 2,
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.60202517918151e-10,
      "mass": 452.4067587238216,
      "amp": 3.463266405314456
    },
    {
      "kind": "power",
      "p": 2.2,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 4.11226608321158e-12,
      "mass": 244.2237951308692,
      "amp": 3.030424234809178
    },
    {
      "kind": "power",
      "p": 2.2,
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.4228618283596006e-11,
      "mass": 244.21979389301552,
      "amp": 3.030437269872206
    },
    {
      "kind": "power",
      "p": 2.5,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 8.585188115972642e-12,
      "mass": 111.47924120421574,
      "amp": 2.5451971227961985
    },
    {
      "kind": "power",
      "p": 2.5,
      "L": 4,
      "N": 479,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.751843115016527e-11,
      "mass": 111.47823902128277,
      "amp": 2.545196701236604
    },
    {
      "kind": "random-phase",
      "phase": 3.230057406204686,
      "phase2": 3.686338715604121,
      "q": 1.8729619546793401,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 5.357492227631155e-12,
      "mass": 408.9089716520848,
      "amp": 3.673462539080068
    },
    {
      "kind": "random-phase",
      "phase": 4.617351323673387,
      "phase2": 5.3965892780162585,
      "q": 2.0748814083635807,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 2.2927792997506913e-10,
      "mass": 469.2095390894138,
      "amp": 3.5583242629647622
    },
    {
      "kind": "random-phase",
      "phase": 4.5502587187113726,
      "phase2": 5.413964691051955,
      "q": 2.172734417486936,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 2.3281998551283323e-10,
      "mass": 472.4299081612223,
      "amp": 3.5711322847653793
    },
    {
      "kind": "random-phase",
      "phase": 0.7175504045116705,
      "phase2": 5.09210153202231,
      "q": 1.8820549314841628,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 5.8477667153056245e-12,
      "mass": 493.99310769011,
      "amp": 3.6183234656583494
    },
    {
      "kind": "random-phase",
      "phase": 3.006393025548321,
      "phase2": 0.028947684598685384,
      "q": 2.961753375362605,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 7.251088618431822e-12,
      "mass": 477.3365543693982,
      "amp": 3.6818113854693237
    },
    {
      "kind": "random-phase",
      "phase": 0.029095500767250697,
      "phase2": 0.8793256861872173,
      "q": 2.7889406252652407,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 4.5847770024920464e-12,
      "mass": 426.9252216949681,
      "amp": 3.730954251779204
    },
    {
      "kind": "random-phase",
      "phase": 2.721893375041637,
      "phase2": 0.6416048644808042,
      "q": 2.0336403087712824,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 4.778399897986674e-12,
      "mass": 415.4525491586083,
      "amp": 3.7420624660868396
    },
    {
      "kind": "random-phase",
      "phase": 1.907240368376826,
      "phase2": 2.2659403898096495,
      "q": 1.4622228192165494,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 3.169908779909747e-12,
      "mass": 511.6327299690473,
      "amp": 3.7140439588675025
    },
    {
      "kind": "random-phase",
      "phase": 6.001360483884477,
      "phase2": 5.9174828630506076,
      "q": 1.6042126095853746,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 3,
      "negative": 0,
      "belowPositive": 1,
      "res": 1.083005685131866e-9,
      "mass": 443.0850828547352,
      "amp": 3.3736871271482816
    },
    {
      "kind": "random-phase",
      "phase": 4.605907968840297,
      "phase2": 1.9810517903473945,
      "q": 1.5785598456859589,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 5.801581437481218e-12,
      "mass": 419.35029340811064,
      "amp": 3.7831648046157924
    },
    {
      "kind": "random-phase",
      "phase": 5.652593414347542,
      "phase2": 3.0343334456989703,
      "q": 2.8151113581843674,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 2,
      "negative": 0,
      "belowPositive": 1,
      "res": 7.306653060368262e-10,
      "mass": 431.73726503864697,
      "amp": 3.6863651362802314
    },
    {
      "kind": "random-phase",
      "phase": 2.2167636334689287,
      "phase2": 2.849949710153429,
      "q": 1.9022322027012706,
      "L": 4,
      "N": 239,
      "b": 1,
      "branch": 0,
      "g": 12,
      "nodes": 0,
      "peaks": 1,
      "negative": 0,
      "belowPositive": 1,
      "res": 5.6417093219351955e-12,
      "mass": 431.7584311511692,
      "amp": 3.7546862962946626
    }
  ],
  "maxRes": 1.083005685131866e-9,
  "maxAmpDiff": 0.00024883447120771507,
  "maxPhaseError": 0.000031335851608194076
}
~~~

RESUME HERE / manager handoff: stable radial mean-field energy minimization does not generate a multi-node logarithmic scale ladder from uniform inverse-square attraction; the known repulsive saturation mechanism selects a single radial probability maximum under stated assumptions. Scoped energetic exclusion only, not a broad no-go or a fundamental discovery. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for these analytic results and executed finite certificate; independent audit pending, P1 OPEN. Recommend retiring this specific radial saturation mechanism as an arithmetic selector. Next distinct investigation could address a genuinely local dynamical mechanism with multiple independently conserved charges and topology-protected scale coexistence, only after checking other specialist lanes for overlap; no further fixed radial potential sweeps. No routine user notification. Existing schedules and previous research unchanged.
