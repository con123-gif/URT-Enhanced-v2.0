# AS90 — 2026-12-05 — nonlinear scale tracking in reciprocal expansion

Status: model-specific exact scale criterion for coasting background; exact positive-mass obstruction under unbounded expansion in the homogeneous positive-potential model; numerical reciprocal evidence only for massless logarithmic recurrence. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for restricted analytical statements. No substantial fundamental discovery, no RH proof, no notification. Manager audit requested.

Continuity: root AGENTS, first portions of state/log/protocol/continuity, BOARD and ARITHMETIC_SPECTRUM fetched. Direct predecessor AS89 commit 7ec41a20aecf338f21c73260eea47b981e46b6e9 verified, AS88 and AS87 scopes recovered therein. AS89 treats massive coherent moving-boundary cavity and exact inertial wedge; this run changes to a homogeneous self-interacting field in a reciprocal volume coordinate, NOT the same local wave PDE. Standard conformal quartic field dynamics are known; compare Phys Rev D 110,123511 (2024), https://doi.org/10.1103/PhysRevD.110.123511 and background radiation-era rescaling (not coasting): https://journals.aps.org/prd/abstract/10.1103/PhysRevD.92.083511. No claim of literature novelty. Auxiliary archives, full current peer board and independent CI not reviewed. Dedicated RH mission supersedes Cathedral queue selection; no protected files, gates, peer files or schedules changed.

## Physical hypothesis
Can autonomous nonlinear self-interaction dynamically create a frequency proportional to inverse size without setting a time-dependent mass by hand? Contrast scale-free and massive interactions. Define dimensionless variables with fixed reference length, time, field and energy units. R is a positive linear scale (volume proportional to R^d), v=dR/dt, M>0 a constant effective inertia, phi homogeneous field, g>0, r>2 and mu>=0. The physical-time Lagrangian is
L=M v^2/2+R^d[(dot phi)^2/2-U(phi)], U=g|phi|^r/r+mu^2 phi^2/2.
All terms are energy in the chosen units; in dimensional variables mu is an inverse time and g has units time^-2 field^(2-r) for normalized field inertia. The scale kinetic term is a phenomenological choice, not GR or moving-wall electrodynamics. No prime numbers, zeta, log frequencies or golden ratio enter the dynamics.

Euler-Lagrange: ddot phi+d v/R dot phi+U'(phi)=0, M ddot R=d R^(d-1)[dot phi^2/2-U]. H=M v^2/2+R^d[dot phi^2/2+U] is exactly conserved by cancellation of the reciprocal power terms. No drive. Define ds=dt/R (using reference units), l=log R, a=(d-1)/2, x=R^a phi, y=R^(a+1) dot phi. Then l'=v, x'=a v x+y, y'=-a v y-g exp(b l)|x|^(r-2)x-mu^2 R^2 x, v'=d/(M R)(y^2/2-U_s), t'=R, where b=d+1-ar and U_s=g exp(b l)|x|^r/r+mu^2 R^2 x^2/2. H=M v²/2+(y²/2+U_s)/R. This is an exact coordinate transformation, not adding a log clock as a force.

For a prescribed coasting R=R0+Vt with V>0, the rescaled equation is x''=a² V² x-g exp(b l)|x|^(r-2)x-mu² R²x. Hence for mu=0 and r=2(d+1)/(d-1), all coefficients are constant. The resulting nonlinear oscillator has first integral E_s=x'^2/2+g|x|^r/r-a² V² x²/2. The potential has two minima and a barrier at zero: E_s>0 yields periodic sign-changing orbits, E_s<0 yields trapped sign-preserving orbits, E_s=0 includes the separatrix and origin. Because l=Vs+const, crossing intervals are exactly constant in log R, with periods depending continuously on energy, stiffness and V. This threshold is not RH and does not select zeta modes. The critical exponent is necessary for removal of both explicit scale dependence and first derivative in this particular monomial rescaling; it is NOT claimed necessary for every possible nonlinear recurrence. In d=3 it is the familiar quartic, d=2 sextic, d=4 power 10/3. The reciprocal model has additional a v' x term, so the coasting first integral is NOT assumed exact there. An initial low-energy trajectory remains trapped in the tested interval only.

## Exact mass obstruction in the full reciprocal homogeneous model
For mu>0, assume nontrivial phi and a solution expanding without bound R(t)->infinity at late t, with finite total energy. H positivity gives |v|<=sqrt(2H/M), |phi|²<=2H/(mu² R^d), and |ddot R|<=d H/(M R). Put z=R^(d/2) phi and h=v/R. Then z satisfies
ddot z+[mu²+g|phi|^(r-2)-(d/2) dot h-(d²/4)h²]z=0.
Here dot h=ddot R/R-v²/R²=O(R^-2); h²=O(R^-2); phi->0. Thus the coefficient tends to mu²>0 regardless of the detailed reciprocal motion. Sturm comparison with constant positive coefficients mu²±epsilon shows that successive late zeros have lab-time spacings tending to pi/mu, and nontrivial solutions have infinitely many zeros. Since v is bounded and R->infinity, the corresponding log R gaps tend to zero. No positive monomial self-interaction cancels a fixed positive mass in this model; no coasting assumption is needed for this obstruction. This does not exclude other interactions, quantum mass renormalization, or emergent criticality. Unbounded expansion is a hypothesis, not proved for all initial states.

## Numerical certificate
31 autonomous configurations at two temporal resolutions (62 final runs); 3 prescribed coasting controls, and an initial exploratory batch at looser steps. Start R=1,v=.4,M=30, use three preparations (one seeded random), compare generic power laws across dimensions, three randomized positive stiffness values, two fixed positive masses, and low-energy trapping control. Integrate to log R=8. First/last mean of two consecutive half-cycles reduces sparse window problem; separately report fixed early/late windows and physical-time gaps. Adaptive heuristic RK4 step halved for refinement; zero locations linearly interpolated. Autonomous energy conservation tolerance 1e-6; prescribed coasting H discrepancy is expected because the scale force is externally constrained, not a failure of the autonomous test. Massless critical trajectories with crossing show modest finite-range drift, fast controls shrink log gaps, slow controls show only one crossing. Positive mass approaches pi/mu. No prime statistics or zeta spectra tested here because there is no native arithmetic observable.

Limitations: homogeneous truncation, arbitrary mechanical inertia and initial energy, selected monomial interactions, non-identical initial energies, finite expansion range and only three preparations, no spatial mode mixing or independent laboratory/CI validation. A finite lack of crossings does not prove permanent trapping in reciprocal model. Numerical evidence is not a continuum theorem. Known conformal rescaling is not a fundamental discovery. No schedule changes.

## Reproduce with Node.js
```javascript
function experiment(){
const M=30, v0=.4, configs=[];
let seed=901205; const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)+.5)/4294967296;
const preps=[[1.4,.2],[1.1,-.3],[1.2+.3*rnd(),.5*(2*rnd()-1)]];
for(const [d,r] of [[2,4],[2,6],[3,3],[3,4],[3,6],[4,4],[4,10/3]])for(const [q,w] of preps)configs.push({d,r,g:1,mu:0,q,w});
for(const mu of [.03,.1])for(const [q,w] of preps)configs.push({d:3,r:4,g:1,mu,q,w});
for(const g of [.5+1.5*rnd(),.5+1.5*rnd(),.5+1.5*rnd()])configs.push({d:3,r:4,g,mu:0,q:1.4,w:.2});
configs.push({d:3,r:4,g:1,mu:0,q:.2,w:-.08});
function run(c,h0,coast=false){
 const {d,r,g,mu,q,w}=c,a=(d-1)/2,b=d+1-a*r;
 function vars(z){const [l,v,x,y]=z,R=Math.exp(l),U=g*Math.abs(x)**r*Math.exp(b*l)/r+mu*mu*R*R*x*x/2;return {R,U,K:y*y/2,H:M*v*v/2+(y*y/2+U)/R};}
 function F(z){const [l,v,x,y]=z,{R,U,K}=vars(z);return [v,coast?0:d*(K-U)/(M*R),a*v*x+y,-a*v*y-g*Math.exp(b*l)*Math.sign(x)*Math.abs(x)**(r-1)-mu*mu*R*R*x,R];}
 function rk(z,h){const a=F(z),b=F(z.map((x,i)=>x+h*a[i]/2)),c=F(z.map((x,i)=>x+h*b[i]/2)),d=F(z.map((x,i)=>x+h*c[i]));return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
 let z=[0,v0,q,w,0],H0=vars(z).H,err=0,minV=v0,zeros=[],minX=q,maxX=q,steps=0;
 while(z[0]<8){
 const [l,v,x,y]=z,R=Math.exp(l),freq=Math.sqrt(g*(r-1)*Math.exp(b*l)*Math.max(Math.abs(x),.01)**(r-2)+mu*mu*R*R);
 const h=Math.min(h0/Math.max(1,freq), (8-l)/v);
 if(!(h>1e-13))break;
 let nz=rk(z,h);
 if(x*nz[2]<0){let f=Math.abs(x)/(Math.abs(x)+Math.abs(nz[2]));zeros.push([l+f*(nz[0]-l),z[4]+f*(nz[4]-z[4])]);}
 z=nz;steps++;err=Math.max(err,Math.abs(vars(z).H-H0)/H0);minV=Math.min(minV,z[1]);minX=Math.min(minX,z[2]);maxX=Math.max(maxX,z[2]);if(steps>2e6||!Number.isFinite(z[0])||z[1]<=0)throw Error("bad");
 }
 function gaps(lo,hi){let ds=[],dt=[];for(let i=1;i<zeros.length;i++)if(zeros[i-1][0]>=lo&&zeros[i][0]<=hi){ds.push(zeros[i][0]-zeros[i-1][0]);dt.push(zeros[i][1]-zeros[i-1][1]);}const avg=x=>x.length?x.reduce((a,b)=>a+b,0)/x.length:null;return {n:ds.length,log:avg(ds),time:avg(dt)};}
 const first= zeros.length>=3? (zeros[2][0]-zeros[0][0])/2:null, last=zeros.length>=3?(zeros.at(-1)[0]-zeros.at(-3)[0])/2:null;
 return {H0,err,minV,finalV:z[1],minX,maxX,zeros:zeros.length,early:gaps(1,3.5),late:gaps(5.5,8.0001),first,last,ratio:first===null?null:last/first,steps};
}
let rows=configs.map(c=>({c,coarse:run(c,.01),fine:run(c,.005)}));
let controls=[{d:3,r:4,g:1,mu:0,q:1.4,w:.2},{d:3,r:4,g:1,mu:0,q:.2,w:-.08},{d:3,r:4,g:1,mu:.1,q:1.4,w:.2}].map(c=>({c,coast:run(c,.005,true)}));
const stats={energy:Math.max(...rows.flatMap(x=>[x.coarse.err,x.fine.err])),fineEnergy:Math.max(...rows.map(x=>x.fine.err)),refine:Math.max(...rows.filter(x=>x.fine.last!==null&&x.coarse.last!==null).map(x=>Math.abs(x.fine.last-x.coarse.last))),massGapRel:Math.max(...rows.filter(x=>x.c.mu>0).map(x=>Math.abs(x.fine.late.time*x.c.mu/Math.PI-1))),criticalRatios:rows.filter(x=>x.c.mu===0&&Math.abs(x.c.d+1-(x.c.d-1)*x.c.r/2)<1e-10&&x.c.q>.5).map(x=>x.fine.ratio),fastRatios:rows.filter(x=>x.c.mu===0&&x.c.d+1-(x.c.d-1)*x.c.r/2>0).map(x=>x.fine.ratio),slowZeros:rows.filter(x=>x.c.mu===0&&x.c.d+1-(x.c.d-1)*x.c.r/2<0).map(x=>x.fine.zeros)};
const ok=stats.energy<1e-6&&stats.refine<1e-4&&stats.massGapRel<.001&&stats.criticalRatios.every(x=>x!==null&&Math.abs(x-1)<.2)&&stats.fastRatios.every(x=>x!==null&&x<.5)&&stats.slowZeros.every(x=>x<=1)&&rows.at(-1).fine.zeros===0&&Math.abs(controls[0].coast.ratio-1)<1e-5&&controls[1].coast.zeros===0&&rows.every(x=>x.fine.zeros===x.coarse.zeros);
if(!ok)throw Error(JSON.stringify(stats));
return {rows,controls,stats,assertions:"passed"};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Actual executed final output
```json
{
  "rows": [
    {
      "c": {
        "d": 2,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3804000000000003,
        "err": 1.8247923058478953e-10,
        "minV": 0.3752062431049795,
        "finalV": 0.4743436774858647,
        "minX": -1.2363861224380366,
        "maxX": 1.4394798547236367,
        "zeros": 33,
        "early": {
          "n": 4,
          "log": 0.5219801368161658,
          "time": 14.6509052084175
        },
        "late": {
          "n": 19,
          "log": 0.12528239838038804,
          "time": 280.08858165656426
        },
        "first": 0.7362442689713037,
        "last": 0.08915609396826518,
        "ratio": 0.12109580709244229,
        "steps": 13008
      },
      "fine": {
        "H0": 3.3804000000000003,
        "err": 6.95088158003988e-12,
        "minV": 0.37520586437751147,
        "finalV": 0.4743436772913991,
        "minX": -1.236385530985282,
        "maxX": 1.439480329079417,
        "zeros": 33,
        "early": {
          "n": 4,
          "log": 0.5219801957590959,
          "time": 14.650881112433014
        },
        "late": {
          "n": 19,
          "log": 0.12528240294475607,
          "time": 280.0883026907565
        },
        "first": 0.7362445111133291,
        "last": 0.08915610354164727,
        "ratio": 0.12109578026847061,
        "steps": 26023
      }
    },
    {
      "c": {
        "d": 2,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8110250000000003,
        "err": 3.056352426791745e-11,
        "minV": 0.39556482573317503,
        "finalV": 0.432765951574983,
        "minX": -0.9027298948087871,
        "maxX": 1.1,
        "zeros": 27,
        "early": {
          "n": 3,
          "log": 0.6176246915614322,
          "time": 20.9327270072335
        },
        "late": {
          "n": 15,
          "log": 0.14987499640438717,
          "time": 375.9571933040171
        },
        "first": 0.8687338312788304,
        "last": 0.10938708801449071,
        "ratio": 0.12591553831104527,
        "steps": 10707
      },
      "fine": {
        "H0": 2.8110250000000003,
        "err": 1.6722314053638485e-12,
        "minV": 0.3955648293079208,
        "finalV": 0.43276595154459113,
        "minX": -0.9027308707350465,
        "maxX": 1.1,
        "zeros": 27,
        "early": {
          "n": 3,
          "log": 0.6176247035441239,
          "time": 20.93269106875641
        },
        "late": {
          "n": 15,
          "log": 0.1498749991342608,
          "time": 375.9566315772987
        },
        "first": 0.8687338853571265,
        "last": 0.10938709222941068,
        "ratio": 0.12591553532465571,
        "steps": 21417
      }
    },
    {
      "c": {
        "d": 2,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.3387925245466783,
        "err": 1.9154841635704084e-10,
        "minV": 0.37004634678765963,
        "finalV": 0.47141132425615534,
        "minX": -1.2476040977294562,
        "maxX": 1.4458830673538328,
        "zeros": 34,
        "early": {
          "n": 4,
          "log": 0.5150234877626256,
          "time": 14.291752812041103
        },
        "late": {
          "n": 20,
          "log": 0.12301556041353434,
          "time": 280.6792577816725
        },
        "first": 0.7204649658906654,
        "last": 0.08646755072247725,
        "ratio": 0.12001631559639109,
        "steps": 13167
      },
      "fine": {
        "H0": 3.3387925245466783,
        "err": 7.64960938696379e-12,
        "minV": 0.3700460779339536,
        "finalV": 0.47141132413618597,
        "minX": -1.2476047108561203,
        "maxX": 1.4458828206479637,
        "zeros": 34,
        "early": {
          "n": 4,
          "log": 0.5150234810735932,
          "time": 14.29174698569867
        },
        "late": {
          "n": 20,
          "log": 0.12301556560275348,
          "time": 280.67900852238193
        },
        "first": 0.7204652090077308,
        "last": 0.08646754815912816,
        "ratio": 0.12001627153963008,
        "steps": 26339
      }
    },
    {
      "c": {
        "d": 2,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.6749226666666663,
        "err": 9.983758468601122e-11,
        "minV": 0.3824951577103688,
        "finalV": 0.49494732491702503,
        "minX": -1.4201504538696226,
        "maxX": 1.42062597809876,
        "zeros": 8,
        "early": {
          "n": 2,
          "log": 1.029029678001933,
          "time": 29.14740501747629
        },
        "late": {
          "n": 2,
          "log": 1.0485196956788756,
          "time": 1908.910207588902
        },
        "first": 0.9936866459856687,
        "last": 1.0485196956788756,
        "ratio": 1.055181429593246,
        "steps": 3607
      },
      "fine": {
        "H0": 3.6749226666666663,
        "err": 6.3213048747846965e-12,
        "minV": 0.38249518156686346,
        "finalV": 0.4949473248965554,
        "minX": -1.4201530592181761,
        "maxX": 1.4206259924913427,
        "zeros": 8,
        "early": {
          "n": 2,
          "log": 1.0290297857522468,
          "time": 29.147368430783338
        },
        "late": {
          "n": 2,
          "log": 1.048519697112802,
          "time": 1908.9091620051472
        },
        "first": 0.9936867638917507,
        "last": 1.048519697112802,
        "ratio": 1.0551813058335398,
        "steps": 7214
      }
    },
    {
      "c": {
        "d": 2,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.7402601666666673,
        "err": 2.2156002913144847e-11,
        "minV": 0.3977701161127675,
        "finalV": 0.42740571113152687,
        "minX": -1.101714539852114,
        "maxX": 1.101643812488877,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.517531241343569,
        "last": 1.5294541225162508,
        "ratio": 1.007856761592681,
        "steps": 2857
      },
      "fine": {
        "H0": 2.7402601666666673,
        "err": 1.397451710286057e-12,
        "minV": 0.39777011642945354,
        "finalV": 0.42740571113402426,
        "minX": -1.1017149196592622,
        "maxX": 1.1016438136148374,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.5175312477269012,
        "last": 1.5294541244716988,
        "ratio": 1.0078567586418117,
        "steps": 5712
      }
    },
    {
      "c": {
        "d": 2,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.5174771513991345,
        "err": 9.938560134376584e-11,
        "minV": 0.37981503596750926,
        "finalV": 0.4842288988217542,
        "minX": -1.404139333945625,
        "maxX": 1.4045877978837862,
        "zeros": 8,
        "early": {
          "n": 1,
          "log": 1.022093390142915,
          "time": 16.22959868044801
        },
        "late": {
          "n": 2,
          "log": 1.0493626054822722,
          "time": 2033.9851122867633
        },
        "first": 0.9975877729120798,
        "last": 1.0493626054822722,
        "ratio": 1.0519000272217205,
        "steps": 3628
      },
      "fine": {
        "H0": 3.5174771513991345,
        "err": 6.2831929690906545e-12,
        "minV": 0.37981489268181307,
        "finalV": 0.48422889880623143,
        "minX": -1.4041392377453925,
        "maxX": 1.404589321807002,
        "zeros": 8,
        "early": {
          "n": 1,
          "log": 1.0220933085353707,
          "time": 16.229553303324536
        },
        "late": {
          "n": 2,
          "log": 1.0493626063837924,
          "time": 2033.9845302191866
        },
        "first": 0.9975878417584481,
        "last": 1.0493626063837924,
        "ratio": 1.0518999555308142,
        "steps": 7256
      }
    },
    {
      "c": {
        "d": 3,
        "r": 3,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3346666666666667,
        "err": 3.8459274909095106e-7,
        "minV": 0.34123089470027573,
        "finalV": 0.4707933093538972,
        "minX": -1.262316736374103,
        "maxX": 1.532262593905219,
        "zeros": 45,
        "early": {
          "n": 4,
          "log": 0.4810456064556992,
          "time": 12.995736437664418
        },
        "late": {
          "n": 28,
          "log": 0.08341394230081667,
          "time": 196.1076536364475
        },
        "first": 0.7136690481381541,
        "last": 0.0554867345248331,
        "ratio": 0.07774855119412692,
        "steps": 16590
      },
      "fine": {
        "H0": 3.3346666666666667,
        "err": 2.9529393591156816e-8,
        "minV": 0.34123091119111965,
        "finalV": 0.4707932252220203,
        "minX": -1.2623170364774967,
        "maxX": 1.532265983369874,
        "zeros": 45,
        "early": {
          "n": 4,
          "log": 0.4810457234948413,
          "time": 12.995715075600037
        },
        "late": {
          "n": 28,
          "log": 0.08341399484797618,
          "time": 196.10842583233713
        },
        "first": 0.7136691411290743,
        "last": 0.05548675953771953,
        "ratio": 0.07774857611180387,
        "steps": 33184
      }
    },
    {
      "c": {
        "d": 3,
        "r": 3,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8886666666666674,
        "err": 4.4093751497964715e-8,
        "minV": 0.3861561845197135,
        "finalV": 0.4385783876109023,
        "minX": -0.8677012679594828,
        "maxX": 1.108841852174784,
        "zeros": 41,
        "early": {
          "n": 3,
          "log": 0.5432705797225468,
          "time": 15.443625750644102
        },
        "late": {
          "n": 26,
          "log": 0.09201217463149386,
          "time": 236.93546907266676
        },
        "first": 0.789175070885908,
        "last": 0.06069518926114181,
        "ratio": 0.07690966364789872,
        "steps": 14835
      },
      "fine": {
        "H0": 2.8886666666666674,
        "err": 6.703818821702914e-9,
        "minV": 0.3861561948110249,
        "finalV": 0.43857839491604744,
        "minX": -0.8677037656481462,
        "maxX": 1.1088419304097674,
        "zeros": 41,
        "early": {
          "n": 3,
          "log": 0.5432705866153207,
          "time": 15.443611309768002
        },
        "late": {
          "n": 26,
          "log": 0.09201215517342896,
          "time": 236.93525868295688
        },
        "first": 0.7891751022832244,
        "last": 0.06069517191169904,
        "ratio": 0.07690963860377384,
        "steps": 29673
      }
    },
    {
      "c": {
        "d": 3,
        "r": 3,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.3284925273384536,
        "err": 3.0562399802233076e-7,
        "minV": 0.32850476733126366,
        "finalV": 0.4702698728031959,
        "minX": -1.3135582448947476,
        "maxX": 1.5783084379995014,
        "zeros": 46,
        "early": {
          "n": 4,
          "log": 0.47503130254178416,
          "time": 12.433162257232617
        },
        "late": {
          "n": 29,
          "log": 0.08240591301157263,
          "time": 191.10338001995603
        },
        "first": 0.6942316890842721,
        "last": 0.054303308866379574,
        "ratio": 0.07822072907390396,
        "steps": 16954
      },
      "fine": {
        "H0": 3.3284925273384536,
        "err": 3.107395146756029e-8,
        "minV": 0.3285035313698016,
        "finalV": 0.47026981633828246,
        "minX": -1.313556926549642,
        "maxX": 1.5783121784999454,
        "zeros": 46,
        "early": {
          "n": 4,
          "log": 0.47503137611587887,
          "time": 12.433149465186991
        },
        "late": {
          "n": 29,
          "log": 0.08240593293910961,
          "time": 191.10371760040786
        },
        "first": 0.6942320182891262,
        "last": 0.05430331635463048,
        "ratio": 0.07822070276801153,
        "steps": 33911
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3804000000000003,
        "err": 8.377592391746383e-11,
        "minV": 0.3583100461253867,
        "finalV": 0.47469144861427737,
        "minX": -1.5007609552102381,
        "maxX": 1.5007688340476633,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.2458733003727538,
          "time": 31.724781134084026
        },
        "late": {
          "n": 1,
          "log": 1.2693774920136622,
          "time": 1410.2941409091538
        },
        "first": 1.216873397851129,
        "last": 1.268684686763455,
        "ratio": 1.0425773864428454,
        "steps": 2969
      },
      "fine": {
        "H0": 3.3804000000000003,
        "err": 5.2555285883480515e-12,
        "minV": 0.3583100532123531,
        "finalV": 0.47469144862361967,
        "minX": -1.5007630478885363,
        "maxX": 1.5007686539076885,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.2458734158147586,
          "time": 31.724715913012503
        },
        "late": {
          "n": 1,
          "log": 1.2693774940578217,
          "time": 1410.2904154089242
        },
        "first": 1.2168734740031613,
        "last": 1.268684693314568,
        "ratio": 1.0425773265818365,
        "steps": 5937
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8110250000000003,
        "err": 1.5794806204711592e-11,
        "minV": 0.39198515067718276,
        "finalV": 0.43289181968009055,
        "minX": -1.1099201618823602,
        "maxX": 1.1099318049430191,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 1,
          "log": 1.6420470490003307,
          "time": 2875.6968910748783
        },
        "first": 1.6263207458540974,
        "last": 1.6416376753789867,
        "ratio": 1.0094181480276483,
        "steps": 2486
      },
      "fine": {
        "H0": 2.8110250000000003,
        "err": 9.85802925788419e-13,
        "minV": 0.39198515669505835,
        "finalV": 0.43289181968277807,
        "minX": -1.1099233403090674,
        "maxX": 1.1099344166829237,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 1,
          "log": 1.642047049477397,
          "time": 2875.690970195361
        },
        "first": 1.6263207889572322,
        "last": 1.6416376743364278,
        "ratio": 1.0094181206335169,
        "steps": 4971
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.3387925245466783,
        "err": 9.657552045685821e-11,
        "minV": 0.349759636169925,
        "finalV": 0.4717692777666042,
        "minX": -1.5277679203897627,
        "maxX": 1.5277738513992503,
        "zeros": 7,
        "early": {
          "n": 1,
          "log": 1.2081194505155373,
          "time": 29.35787917359398
        },
        "late": {
          "n": 1,
          "log": 1.2345568866992913,
          "time": 4026.5118595539006
        },
        "first": 1.1776759348156616,
        "last": 1.2343200096123432,
        "ratio": 1.0480981848419515,
        "steps": 3014
      },
      "fine": {
        "H0": 3.3387925245466783,
        "err": 6.058423597976312e-12,
        "minV": 0.34975899750731426,
        "finalV": 0.4717692777771407,
        "minX": -1.5277682174926952,
        "maxX": 1.5277741166621628,
        "zeros": 7,
        "early": {
          "n": 1,
          "log": 1.2081195895125976,
          "time": 29.35782452921201
        },
        "late": {
          "n": 1,
          "log": 1.2345568860603748,
          "time": 4026.4993854540708
        },
        "first": 1.177676192391826,
        "last": 1.2343200124257154,
        "ratio": 1.0480979579954381,
        "steps": 6026
      }
    },
    {
      "c": {
        "d": 3,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.6749226666666663,
        "err": 8.474222163796151e-11,
        "minV": 0.37193734181106575,
        "finalV": 0.49386421515345236,
        "minX": -35.85488123009524,
        "maxX": 1.4511108969090498,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 1991
      },
      "fine": {
        "H0": 3.6749226666666663,
        "err": 5.348517563715746e-12,
        "minV": 0.3719371593656444,
        "finalV": 0.4938642151517478,
        "minX": -35.85488121737334,
        "maxX": 1.4511141944625967,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 3980
      }
    },
    {
      "c": {
        "d": 3,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.7402601666666673,
        "err": 1.3357388944125872e-11,
        "minV": 0.39617368354182925,
        "finalV": 0.42596806408136084,
        "minX": -33.59861823707644,
        "maxX": 1.1067903415939293,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 1980
      },
      "fine": {
        "H0": 2.7402601666666673,
        "err": 8.383413773987908e-13,
        "minV": 0.39617367762952965,
        "finalV": 0.4259680640833775,
        "minX": -33.59861823284779,
        "maxX": 1.1067903693146162,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 3959
      }
    },
    {
      "c": {
        "d": 3,
        "r": 6,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.5174771513991345,
        "err": 8.689092665212226e-11,
        "minV": 0.36757621052479394,
        "finalV": 0.4825761877474655,
        "minX": -37.58995003541498,
        "maxX": 1.4499526977472972,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 2039
      },
      "fine": {
        "H0": 3.5174771513991345,
        "err": 5.472275123119041e-12,
        "minV": 0.36757601580888716,
        "finalV": 0.4825761877494711,
        "minX": -37.58995002713444,
        "maxX": 1.449952782935142,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 4076
      }
    },
    {
      "c": {
        "d": 4,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3804000000000003,
        "err": 6.682239400054555e-11,
        "minV": 0.33730297842387746,
        "finalV": 0.4676852072347135,
        "minX": -36.95102735479911,
        "maxX": 1.5800542163402076,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 2140
      },
      "fine": {
        "H0": 3.3804000000000003,
        "err": 4.177885768445063e-12,
        "minV": 0.33730251143925877,
        "finalV": 0.46768520724616364,
        "minX": -36.951027356306874,
        "maxX": 1.580056657542628,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 4278
      }
    },
    {
      "c": {
        "d": 4,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8110250000000003,
        "err": 9.185503127262186e-12,
        "minV": 0.3866076687503743,
        "finalV": 0.4270196666971414,
        "minX": -34.12772990382902,
        "maxX": 1.161833460129164,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 2035
      },
      "fine": {
        "H0": 2.8110250000000003,
        "err": 5.742618005193755e-13,
        "minV": 0.3866075367458619,
        "finalV": 0.4270196666983139,
        "minX": -34.12772990297421,
        "maxX": 1.1618355340679374,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 4068
      }
    },
    {
      "c": {
        "d": 4,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.3387925245466783,
        "err": 8.081502672546106e-11,
        "minV": 0.3247898484406189,
        "finalV": 0.4649593669154641,
        "minX": -36.73186325122994,
        "maxX": 1.624513463230942,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 2164
      },
      "fine": {
        "H0": 3.3387925245466783,
        "err": 5.049018853963442e-12,
        "minV": 0.32478982958600333,
        "finalV": 0.46495936692967565,
        "minX": -36.73186325286902,
        "maxX": 1.6245157554617802,
        "zeros": 1,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 4326
      }
    },
    {
      "c": {
        "d": 4,
        "r": 3.3333333333333335,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.340904737121406,
        "err": 5.319180000569636e-10,
        "minV": 0.3204758153418969,
        "finalV": 0.4719265577434783,
        "minX": -1.6492873341387662,
        "maxX": 1.6491863443085337,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.4320269336683658,
          "time": 51.28687487884437
        },
        "late": {
          "n": 1,
          "log": 1.4635517305567145,
          "time": 4087.117121082665
        },
        "first": 1.3856198416001808,
        "last": 1.4628737400397411,
        "ratio": 1.055754035934087,
        "steps": 2712
      },
      "fine": {
        "H0": 3.340904737121406,
        "err": 3.5922404871845e-11,
        "minV": 0.3204758143741267,
        "finalV": 0.47192655765081326,
        "minX": -1.6492897109845843,
        "maxX": 1.649189890239489,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.4320269667276126,
          "time": 51.28684274586377
        },
        "late": {
          "n": 1,
          "log": 1.463551727775326,
          "time": 4087.108424832324
        },
        "first": 1.3856200706712904,
        "last": 1.4628737405849157,
        "ratio": 1.0557538617899769,
        "steps": 5423
      }
    },
    {
      "c": {
        "d": 4,
        "r": 3.3333333333333335,
        "g": 1,
        "mu": 0,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.857189450101728,
        "err": 7.094340442462299e-11,
        "minV": 0.3804953340146559,
        "finalV": 0.43642249086292983,
        "minX": -1.177655736819325,
        "maxX": 1.1777098420957937,
        "zeros": 4,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.8441078592466287,
        "last": 1.8647279128805512,
        "ratio": 1.0111815876335706,
        "steps": 2428
      },
      "fine": {
        "H0": 2.857189450101728,
        "err": 5.076145547148373e-12,
        "minV": 0.3804951440894551,
        "finalV": 0.4364224908767999,
        "minX": -1.177659169223225,
        "maxX": 1.1777110912751658,
        "zeros": 4,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.844107901090017,
        "last": 1.8647279182480134,
        "ratio": 1.0111815676001432,
        "steps": 4856
      }
    },
    {
      "c": {
        "d": 4,
        "r": 3.3333333333333335,
        "g": 1,
        "mu": 0,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.3241509964520874,
        "err": 1.0770629987214616e-9,
        "minV": 0.30431924766120433,
        "finalV": 0.47073034600480246,
        "minX": -1.7073754419702896,
        "maxX": 1.7072424337300882,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.3708417038238878,
          "time": 43.66574789307079
        },
        "late": {
          "n": 1,
          "log": 1.4083848438707394,
          "time": 2939.12173965122
        },
        "first": 1.3201169113429843,
        "last": 1.4074914950219872,
        "ratio": 1.0661870042935173,
        "steps": 2786
      },
      "fine": {
        "H0": 3.3241509964520874,
        "err": 1.0503982828750944e-10,
        "minV": 0.3043177305773448,
        "finalV": 0.4707303462769346,
        "minX": -1.7073758655889217,
        "maxX": 1.7072426290780465,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.370841832922462,
          "time": 43.66564070375954
        },
        "late": {
          "n": 1,
          "log": 1.4083848436869904,
          "time": 2939.1172463243893
        },
        "first": 1.3201170747598685,
        "last": 1.40749149937187,
        "ratio": 1.0661868756056314,
        "steps": 5571
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.03,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.381282,
        "err": 8.381054628712727e-11,
        "minV": 0.35827559623859156,
        "finalV": 0.47222827011007135,
        "minX": -1.4979918854495402,
        "maxX": 1.497077659430759,
        "zeros": 63,
        "early": {
          "n": 1,
          "log": 1.207928427987709,
          "time": 29.979328132754617
        },
        "late": {
          "n": 55,
          "log": 0.045043849226294015,
          "time": 104.72231632219284
        },
        "first": 1.1960249266695362,
        "last": 0.016938739665838032,
        "ratio": 0.014162530636385503,
        "steps": 20218
      },
      "fine": {
        "H0": 3.381282,
        "err": 5.258097820988388e-12,
        "minV": 0.35827560321913693,
        "finalV": 0.4722282701190404,
        "minX": -1.4979950584637063,
        "maxX": 1.4970828422427023,
        "zeros": 63,
        "early": {
          "n": 1,
          "log": 1.2079286017779947,
          "time": 29.97937228865191
        },
        "late": {
          "n": 55,
          "log": 0.04504384922272966,
          "time": 104.72231668521718
        },
        "first": 1.1960248924203156,
        "last": 0.016938739596695562,
        "ratio": 0.01416253098413175,
        "steps": 40437
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.03,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8115695000000005,
        "err": 1.581465016142324e-11,
        "minV": 0.3919665442412281,
        "finalV": 0.43185652937869845,
        "minX": -1.1044658466810577,
        "maxX": 1.108131477587235,
        "zeros": 68,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 60,
          "log": 0.040245569272807855,
          "time": 104.72641423110053
        },
        "first": 1.4643262778166328,
        "last": 0.015411061522851544,
        "ratio": 0.010524335837112772,
        "steps": 21668
      },
      "fine": {
        "H0": 2.8115695000000005,
        "err": 9.871915176071198e-13,
        "minV": 0.3919665485573543,
        "finalV": 0.4318565293815101,
        "minX": -1.1044658368216005,
        "maxX": 1.1081314674338083,
        "zeros": 68,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 60,
          "log": 0.040245569285877206,
          "time": 104.72641445080619
        },
        "first": 1.4643263337163723,
        "last": 0.015411061456750641,
        "ratio": 0.010524335390212025,
        "steps": 43338
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.03,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.339612741790667,
        "err": 9.660672046251705e-11,
        "minV": 0.3497210902751396,
        "finalV": 0.4690846020420045,
        "minX": -1.524988041136858,
        "maxX": 1.5240227592793243,
        "zeros": 63,
        "early": {
          "n": 1,
          "log": 1.1760566152705176,
          "time": 27.966091971264454
        },
        "late": {
          "n": 54,
          "log": 0.04274234068003114,
          "time": 104.7225509583912
        },
        "first": 1.1599531554540272,
        "last": 0.016960998650626724,
        "ratio": 0.0146221410501598,
        "steps": 20391
      },
      "fine": {
        "H0": 3.339612741790667,
        "err": 6.0597281354293785e-12,
        "minV": 0.3497204416112649,
        "finalV": 0.4690846020519765,
        "minX": -1.524987859650913,
        "maxX": 1.5240268015224985,
        "zeros": 63,
        "early": {
          "n": 1,
          "log": 1.176056751876895,
          "time": 27.966040336807197
        },
        "late": {
          "n": 54,
          "log": 0.04274234069296124,
          "time": 104.72255126735116
        },
        "first": 1.1599533960977078,
        "last": 0.016960998610468625,
        "ratio": 0.014622137982033141,
        "steps": 40783
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.1,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3902,
        "err": 8.411706166658518e-11,
        "minV": 0.3579280961660085,
        "finalV": 0.46678083656694846,
        "minX": -1.482333513248485,
        "maxX": 1.4966249127934803,
        "zeros": 205,
        "early": {
          "n": 2,
          "log": 0.8183514560018931,
          "time": 25.545723476888003
        },
        "late": {
          "n": 186,
          "log": 0.01333550470213812,
          "time": 31.416168741508976
        },
        "first": 1.0779848998694774,
        "last": 0.0049506893806645635,
        "ratio": 0.004592540564588608,
        "steps": 64714
      },
      "fine": {
        "H0": 3.3902,
        "err": 5.277145274030919e-12,
        "minV": 0.3579281020576884,
        "finalV": 0.46678083657442404,
        "minX": -1.4823333178126643,
        "maxX": 1.4966259571438585,
        "zeros": 205,
        "early": {
          "n": 2,
          "log": 0.8183515139008755,
          "time": 25.54572751050118
        },
        "late": {
          "n": 186,
          "log": 0.013335504701406776,
          "time": 31.41616874437985
        },
        "first": 1.0779849517551627,
        "last": 0.0049506893794348805,
        "ratio": 0.004592540342399237,
        "steps": 129428
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.1,
        "q": 1.1,
        "w": -0.3
      },
      "coarse": {
        "H0": 2.8170750000000004,
        "err": 2.5889695880615752e-11,
        "minV": 0.3917788585479771,
        "finalV": 0.42978502506767446,
        "minX": -1.0593594136208524,
        "maxX": 1.1080592560787548,
        "zeros": 222,
        "early": {
          "n": 1,
          "log": 0.8600228222756487,
          "time": 29.53697211606223
        },
        "late": {
          "n": 202,
          "log": 0.01223770621215123,
          "time": 31.416178218835725
        },
        "first": 1.1481394620505923,
        "last": 0.004553238378164348,
        "ratio": 0.0039657537508833674,
        "steps": 69941
      },
      "fine": {
        "H0": 2.8170750000000004,
        "err": 1.1250906314882977e-12,
        "minV": 0.3917786760254278,
        "finalV": 0.4297850250703849,
        "minX": -1.0593594273193552,
        "maxX": 1.108059256666763,
        "zeros": 222,
        "early": {
          "n": 1,
          "log": 0.8600228693793883,
          "time": 29.537009981126904
        },
        "late": {
          "n": 202,
          "log": 0.012237706211284173,
          "time": 31.41617822100665
        },
        "first": 1.1481394963405258,
        "last": 0.004553238363583123,
        "ratio": 0.003965753619743677,
        "steps": 139883
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.1,
        "q": 1.350075918843504,
        "w": 0.4652508086292073
      },
      "coarse": {
        "H0": 3.347906049479884,
        "err": 9.691139466091989e-11,
        "minV": 0.3493324789485369,
        "finalV": 0.4632065283904085,
        "minX": -1.5097393131140069,
        "maxX": 1.5232432503557942,
        "zeros": 206,
        "early": {
          "n": 2,
          "log": 0.8177301366864775,
          "time": 24.979904612365928
        },
        "late": {
          "n": 187,
          "log": 0.013304753843826627,
          "time": 31.416159697069432
        },
        "first": 1.0535651349181987,
        "last": 0.004927501803664303,
        "ratio": 0.004676978803068389,
        "steps": 65238
      },
      "fine": {
        "H0": 3.347906049479884,
        "err": 6.0811950887149445e-12,
        "minV": 0.3493317216410028,
        "finalV": 0.4632065284005188,
        "minX": -1.5097391493145427,
        "maxX": 1.5232430861765145,
        "zeros": 206,
        "early": {
          "n": 2,
          "log": 0.8177301066824878,
          "time": 24.97989507621471
        },
        "late": {
          "n": 187,
          "log": 0.013304753843641298,
          "time": 31.41615970263993
        },
        "first": 1.0535654203741154,
        "last": 0.00492750180109347,
        "ratio": 0.004676977533434745,
        "steps": 130479
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1.0071615920751356,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.3872779930289605,
        "err": 8.433384008657888e-11,
        "minV": 0.35823538833377944,
        "finalV": 0.47517525877559547,
        "minX": -1.5000824076599828,
        "maxX": 1.500086321618319,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.2425559903288166,
          "time": 31.364654744757452
        },
        "late": {
          "n": 1,
          "log": 1.2662423944916963,
          "time": 1381.0309270587436
        },
        "first": 1.2134603649425113,
        "last": 1.265540465651613,
        "ratio": 1.0429186664960162,
        "steps": 2971
      },
      "fine": {
        "H0": 3.3872779930289605,
        "err": 5.291006016867464e-12,
        "minV": 0.3582350548114518,
        "finalV": 0.47517525878491557,
        "minX": -1.5000862857155406,
        "maxX": 1.50009187359041,
        "zeros": 6,
        "early": {
          "n": 1,
          "log": 1.242556122950459,
          "time": 31.364598291679854
        },
        "late": {
          "n": 1,
          "log": 1.2662423962647829,
          "time": 1381.0312846318811
        },
        "first": 1.2134606334475606,
        "last": 1.265540467006081,
        "ratio": 1.0429184368433582,
        "steps": 5941
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 0.502860160137061,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 2.9029468977956334,
        "err": 4.531200204835063e-11,
        "minV": 0.36390089082047833,
        "finalV": 0.4399070990533366,
        "minX": -1.592247785254701,
        "maxX": 1.5922793309528915,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 1,
          "log": 1.639609604511218,
          "time": 2944.6725500079338
        },
        "first": 1.6092237517409729,
        "last": 1.6388039488883046,
        "ratio": 1.018381655823393,
        "steps": 2515
      },
      "fine": {
        "H0": 2.9029468977956334,
        "err": 2.8282712708050238e-12,
        "minV": 0.36390026646402246,
        "finalV": 0.4399070990616931,
        "minX": -1.5922479237628164,
        "maxX": 1.5922794208125552,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 1,
          "log": 1.6396096056641154,
          "time": 2944.670060928271
        },
        "first": 1.6092238717773015,
        "last": 1.6388039515344932,
        "ratio": 1.0183815815039594,
        "steps": 5029
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 0.6618634366313927,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coarse": {
        "H0": 3.05565364454079,
        "err": 5.7513745991206826e-11,
        "minV": 0.36203754318353865,
        "finalV": 0.45132323169786914,
        "minX": -1.5486942466612041,
        "maxX": 1.5486878758296947,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.4364832321115149,
        "last": 1.4728294326931441,
        "ratio": 1.0253022101261866,
        "steps": 2695
      },
      "fine": {
        "H0": 3.05565364454079,
        "err": 3.5977337973101383e-12,
        "minV": 0.36203721662508476,
        "finalV": 0.4513232317073748,
        "minX": -1.5486988590591415,
        "maxX": 1.5486875907132334,
        "zeros": 5,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": 1.4364833447072074,
        "last": 1.472829438593883,
        "ratio": 1.0253021338678199,
        "steps": 5389
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 0.2,
        "w": -0.08
      },
      "coarse": {
        "H0": 2.4036000000000004,
        "err": 1.1270361874211107e-14,
        "minV": 0.4,
        "finalV": 0.40029854308547513,
        "minX": 0.2,
        "maxX": 0.5293286907678222,
        "zeros": 0,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 1999
      },
      "fine": {
        "H0": 2.4036000000000004,
        "err": 3.3256805530459004e-15,
        "minV": 0.4,
        "finalV": 0.4002985430854761,
        "minX": 0.2,
        "maxX": 0.5293286907670267,
        "zeros": 0,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 3998
      }
    }
  ],
  "controls": [
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 1.4,
        "w": 0.2
      },
      "coast": {
        "H0": 3.3804000000000003,
        "err": 0.28993121925975673,
        "minV": 0.4,
        "finalV": 0.4,
        "minX": -1.5021559624239837,
        "maxX": 1.502156003070742,
        "zeros": 8,
        "early": {
          "n": 1,
          "log": 1.0430566423406253,
          "time": 24.366991198692418
        },
        "late": {
          "n": 2,
          "log": 1.0430566423352983,
          "time": 3032.7603831406145
        },
        "first": 1.043056642341383,
        "last": 1.0430566423352983,
        "ratio": 0.9999999999941664,
        "steps": 6807
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0,
        "q": 0.2,
        "w": -0.08
      },
      "coast": {
        "H0": 2.4036000000000004,
        "err": 0.0014954094171066546,
        "minV": 0.4,
        "finalV": 0.4,
        "minX": 0.2,
        "maxX": 0.5291502608564381,
        "zeros": 0,
        "early": {
          "n": 0,
          "log": null,
          "time": null
        },
        "late": {
          "n": 0,
          "log": null,
          "time": null
        },
        "first": null,
        "last": null,
        "ratio": null,
        "steps": 4001
      }
    },
    {
      "c": {
        "d": 3,
        "r": 4,
        "g": 1,
        "mu": 0.1,
        "q": 1.4,
        "w": 0.2
      },
      "coast": {
        "H0": 3.3902,
        "err": 0.2627483630660476,
        "minV": 0.4,
        "finalV": 0.4,
        "minX": -1.4867543464597606,
        "maxX": 1.501652242765943,
        "zeros": 239,
        "early": {
          "n": 2,
          "log": 0.7671440370283754,
          "time": 23.41048141542042
        },
        "late": {
          "n": 217,
          "log": 0.011423555811968985,
          "time": 31.4160936680197
        },
        "first": 0.9591047066712755,
        "last": 0.0042398672336649845,
        "ratio": 0.004420651055274365,
        "steps": 150884
      }
    }
  ],
  "stats": {
    "energy": 3.8459274909095106e-7,
    "fineEnergy": 3.107395146756029e-8,
    "refine": 2.5012886428754655e-8,
    "massGapRel": 0.00006359192817817494,
    "criticalRatios": [
      1.0551813058335398,
      1.0078567586418117,
      1.0518999555308142,
      1.0425773265818365,
      1.0094181206335169,
      1.0480979579954381,
      1.0557538617899769,
      1.0111815676001432,
      1.0661868756056314,
      1.0429184368433582,
      1.0183815815039594,
      1.0253021338678199
    ],
    "fastRatios": [
      0.12109578026847061,
      0.12591553532465571,
      0.12001627153963008,
      0.07774857611180387,
      0.07690963860377384,
      0.07822070276801153
    ],
    "slowZeros": [
      1,
      1,
      1,
      1,
      1,
      1
    ]
  },
  "assertions": "passed"
}
```

## Manager handoff
Retain a conditional mechanism for nonlinear generation of a logarithmic clock from a self-interaction and reciprocal expansion, with dimension-dependent scale selection and energy-dependent periods. Exclude fixed positive mass cancellation by positive monomial self-interaction under unbounded expansion in this homogeneous model. Do not promote as RH evidence. Next: use coupled fields with no imposed time-dependent mass to test whether a massless probe inherits bath-generated frequency proportional to inverse size, and compare independent perturbation spectra and phase stability. Only pursue if a new observable is available.
