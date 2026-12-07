# AS141 — hydrostatic equilibrium, acoustic surface and logarithmic counting
2026-12-07 | Arithmetic Spectrum lane | exact scoped model derivation + sandbox numerical certificate | physical identification pending | manager handoff.

Hypothesis: an exponential effective wave restoring term might arise from mechanical equilibrium rather than an externally prescribed exponential wall. Test a one-dimensional, inviscid barotropic fluid under uniform external gravity, including ordinary polytropic, isothermal and randomized controls. AS140 prescribed a wall; AS116/117 already tested prescribed cusp geometry and detector filtering, so do not repeat those. No arithmetic inputs. Prior board BOARD.md opening checked; AS140 d931cf12048c178be0edab95dde0b17dc65f0f89, AS116/117 openings checked. AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd and existing CI summary a91007b5 (31b2f9f, 14:23 UTC) opening checked; existing CI not validation of this experiment. Full board tail and historical duplicate audit incomplete.

## Independent physical equations
Let x be height in units L0, c(x) sound speed in units c0, density in units rho0, time in L0/c0. Select g L0/c0^2=1 for the principal examples (a dimensionless physical choice, not a universal value). Equilibrium p'=-rho, dp/drho=c^2>0, hence (log rho)'=-1/c^2. For vertical Lagrangian displacement xi, linear perturbations delta rho=-(rho xi)', delta p=-rho c^2 xi'-p'xi, so the external gravity terms cancel exactly in xi_tt: rho xi_tt=(rho c^2 xi')'. No perturbation of external gravity, no viscosity, no self-gravity. Positive conserved quadratic energy integral rho*(xi_t^2+c^2 xi_x^2)/2 dx with zero boundary flux. Local physical wave speed c0*c. Dirichlet displacement at lower wall; upper finite-energy Friedrichs extension considered, approximated by outer Dirichlet wall. No time-dependent forcing.

Let s=int dx/c be dimensionless acoustic travel time, w=rho*c, and v=sqrt(w)*xi. Then v_tt=-H v, H=-d_s^2+V, V=(sqrt(w))''/sqrt(w). Primes in this formula refer to s. Since (log rho)'_s=-1/c, V=0.5*(log c)''+0.25*((log c)')^2+1/(4*c^2). Exact cancellation of mixed derivatives is important: exponential hydrostatic density does not itself imply an exponential acoustic wall. For constant c=1, V=1/4, a continuous acoustic spectrum above the cutoff on the infinite half-line, not an intrinsic discrete logarithmic spectrum. Numerical isothermal control is a finite box with exact discrete spectrum, not a simulation of the infinite continuum.

For a finite physical surface x=1, prescribe c(x)=(1-x)^q, q>=1/2. This is equivalent to prescribing a stable barotropic EOS, not fitting arithmetic. For q=1/2, rho=1-x and p=rho^2/2 (ordinary gamma=2 polytrope). For q>1/2, rho=exp(-((1-x)^(1-2q)-1)/(2q-1)), so c^2=[1+(2q-1)log(1/rho)]^(-2q/(2q-1)). Integrating c^2 against rho gives p with p(0)=0. All c^2>0 below the surface. In acoustic coordinate t=1+(q-1)s, c=t^(-q/(q-1)), V=q(3q-2)/(4t^2)+1/(4c^2); for q=1, c=e^-s and V=(1+e^(2s))/4. Thus the critical case q=1 is dynamically consistent hydrostatic equilibrium, but its EOS is selected, not derived by equilibrium. Neither q nor its scale is fixed by conservation. q=1/2 has finite optical length 2 and V=3/[16(1-s/2)^2], which diverges at its endpoint; Friedrichs boundary is assumed. q=.75 also has finite optical length. q>1 has V~const*s^(2q/(q-1)), so semiclassical N(k)~const*k^(2-1/q); q=1 gives N(k)=(k/pi)log k+O(k), by the same phase integral/Dirichlet bracketing as AS140, with lower-order constant shift. q<1 has linear leading count N(k)~k/(pi*(1-q)). These are angular frequency counts k=omega_phys L0/c0, not squared energy counts. General gravity changes coefficients, not the q=1 distinction. Independent physical discriminator: at large k, upper turning height satisfies 1-x_turn~(2k)^(-1/q) in these units for q>=1 (for q<1 the endpoint derivative term can dominate); simultaneously measure local sound speed and density. No universal critical exponent or arithmetic fine structure follows.

Random controls: three bounded deterministic smooth oscillations of log c(s) about -s, preserving c(0)=1 and the exponential envelope; each defines a monotone hydrostatic rho(s) and thus a stable barotropic EOS. They test robustness to corrugation, not generic EOS selection. Their physical surface height need not equal 1. Power controls q=.5,.75,1.5,2 and isothermal finite box. Acoustic coordinate discretization uses symmetric tridiagonal Dirichlet finite differences and Sturm counts; independent phase integral quadrature, grid refinement and exact discrete isothermal control. Outer walls for q>=1 beyond largest turning point; no independent wall-length sweep. At singular finite endpoints, numerical Dirichlet approximates assumed Friedrichs realization. Test cutoffs fixed independently of RH. No prime or zeta frequencies, no golden ratio, no parameter fitting, no fine-spacing or nonlinear fluid simulation. Assertions executed in JS sandbox, not CI. Results below.

```json
{
  "ks": [
    16,
    32,
    64,
    128
  ],
  "rows": [
    {
      "name": "surface q=0.5",
      "L": 2,
      "counts": [
        9,
        20,
        40,
        81
      ],
      "coarse": [
        9,
        20,
        40,
        81
      ],
      "phase": [
        9.756634275602362,
        19.94068586242866,
        40.31158195847196,
        81.05478964276516
      ],
      "refine": 0,
      "phaseError": 0.7566342756023623,
      "lastExponent": 1.0179219079972623,
      "lastSlope": 0.011271055006945026
    },
    {
      "name": "surface q=0.75",
      "L": 4,
      "counts": [
        13,
        29,
        63,
        134
      ],
      "coarse": [
        13,
        29,
        63,
        134
      ],
      "phase": [
        13.180152280074243,
        29.330277505209995,
        63.37194626973632,
        134.21996929816007
      ],
      "refine": 0,
      "phaseError": 0.37194626973631983,
      "lastExponent": 1.088809266957856,
      "lastSlope": 0.09016844005556021
    },
    {
      "name": "surface q=1",
      "L": 7.238324625039508,
      "counts": [
        16,
        39,
        92,
        213
      ],
      "coarse": [
        16,
        39,
        92,
        213
      ],
      "phase": [
        16.078959560018486,
        39.231047369373435,
        92.59045851731047,
        213.42675555144538
      ],
      "refine": 0,
      "phaseError": 0.5904585173104664,
      "lastExponent": 1.2111476641688255,
      "lastSlope": 0.32686059520140576
    },
    {
      "name": "surface q=1.5",
      "L": 15.999999999999998,
      "counts": [
        19,
        54,
        146,
        390
      ],
      "coarse": [
        19,
        54,
        146,
        390
      ],
      "phase": [
        19.252411254747244,
        53.83503351706889,
        146.26034891208374,
        389.7408467582475
      ],
      "refine": 0,
      "phaseError": 0.26034891208374233,
      "lastExponent": 1.4175057548695935,
      "lastSlope": 1.1045633906806127
    },
    {
      "name": "surface q=2",
      "L": 23.627416997969522,
      "counts": [
        20,
        61,
        181,
        529
      ],
      "coarse": [
        20,
        61,
        181,
        529
      ],
      "phase": [
        20.070341798475464,
        61.02661667940163,
        181.06837079445927,
        529.0259264040524
      ],
      "refine": 0,
      "phaseError": 0.0703417984754644,
      "lastExponent": 1.5472780250308205,
      "lastSlope": 1.8822661861598196
    },
    {
      "name": "isothermal box L=8",
      "L": 8,
      "counts": [
        40,
        81,
        162,
        326
      ],
      "coarse": [
        40,
        81,
        162,
        326
      ],
      "phase": [
        40.72376620424371,
        81.47738307196103,
        162.9696880582382,
        325.9468366467294
      ],
      "refine": 0,
      "phaseError": 0.969688058238205,
      "lastExponent": 1.0088781513464529,
      "lastSlope": 0.022542110013890053
    },
    {
      "name": "random sound speed 17",
      "L": 8.238324625039507,
      "counts": [
        15,
        38,
        92,
        218
      ],
      "coarse": [
        15,
        38,
        92,
        218
      ],
      "phase": [
        15.54924885477699,
        38.04060994806962,
        92.54577050009061,
        217.89076677511048
      ],
      "refine": 0,
      "phaseError": 0.5492488547769891,
      "lastExponent": 1.2446223687199134,
      "lastSlope": 0.3832158702361309
    },
    {
      "name": "random sound speed 43",
      "L": 8.238324625039507,
      "counts": [
        16,
        38,
        92,
        214
      ],
      "coarse": [
        16,
        38,
        92,
        214
      ],
      "phase": [
        15.858763138996073,
        38.704209848125515,
        91.86029335608879,
        213.95128311448423
      ],
      "refine": 0,
      "phaseError": 0.7042098481255152,
      "lastExponent": 1.2179050303441343,
      "lastSlope": 0.3381316502083508
    },
    {
      "name": "random sound speed 89",
      "L": 8.238324625039507,
      "counts": [
        16,
        40,
        94,
        213
      ],
      "coarse": [
        16,
        40,
        94,
        214
      ],
      "phase": [
        16.201567586577347,
        40.1149427124813,
        94.0144696051892,
        213.62524529104996
      ],
      "refine": 1,
      "phaseError": 0.6252452910499642,
      "lastExponent": 1.1801207685482011,
      "lastSlope": 0.2817763751736257
    }
  ],
  "maxRefine": 1,
  "maxWKB": 0.969688058238205,
  "maxExact": 0,
  "solves": 72,
  "quadratures": 36
}
```

Interpretation: hydrostatic mechanics can convert a particular EOS into an exponential acoustic barrier, and q=1 reproduces a leading logarithmic count without imposing a wave potential directly. However, the log law requires a special dilute EOS (inverse squared logarithm of density); it does not follow from equilibrium alone. The ordinary polytrope, isothermal and q>1 controls are independent counterexamples to a universal count. The corrugated controls preserve the exponential envelope by design. This is a model-specific result, not a new fundamental discovery or falsification of the broader RH-as-physics hypothesis. The external uniform gravity, fluid equation of state, wall and scale are investigator-selected, the linearization ignores self-gravity and transverse modes, and no lab/CI validation is claimed. Shared manager board is readable; handoff via this file, direct receipt unconfirmed. No existing files or schedules modified. RESUME HERE: investigate whether a microscopic material or thermodynamic mechanism selects c^2~1/log^2(1/rho) without imposing it, or derive a robust ordinary-matter obstruction; avoid repeated prescribed cusp/receiver models. No routine notification.

Reproduce using Node:
```js
function experiment(){
 const ks=[16,32,64,128],pi=Math.PI,assert=(x,m)=>{if(!x)throw Error(m)};
 const models=[];
 for(const q of [.5,.75,1,1.5,2]){
   const L=q<1?1/(1-q):q===1?Math.log(512)+1:((512)**((q-1)/q)-1)/(q-1)+2;
   models.push({name:"surface q="+q,L,q,V:s=>{if(q===1)return .25*(1+Math.exp(2*s));const t=1+(q-1)*s,c=t**(-q/(q-1));return q*(3*q-2)/(4*t*t)+1/(4*c*c);}});
 }
 models.push({name:"isothermal box L=8",L:8,V:s=>.25,iso:true});
 for(const seed of [17,43,89]){
   let state=seed;const rnd=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/2**32};
   const phase=Array.from({length:3},()=>2*pi*rnd());
   models.push({name:"random sound speed "+seed,L:Math.log(512)+2,V:s=>{let g=0,d=-1,dd=0;for(let j=0;j<3;j++){let k=.6*(j+1),p=phase[j];g+=.06*(Math.cos(k*s+p)-Math.cos(p));d-=.06*k*Math.sin(k*s+p);dd-=.06*k*k*Math.cos(k*s+p);}return .5*dd+.25*d*d+.25*Math.exp(2*s-2*g);}});
 }
 function solver(m,h0){const M=Math.ceil(m.L/h0),h=m.L/M,N=M-1,d=Float64Array.from({length:N},(_,j)=>2+h*h*m.V((j+1)*h));assert(d.every(Number.isFinite),"finite potential");return {h,M,count:k=>{const e=h*h*k*k;let p=d[0]-e,n=+(p<0);for(let j=1;j<N;j++){if(Math.abs(p)<1e-20)p=-1e-20;p=d[j]-e-1/p;n+=+(p<0);}return n;}};}
 function integral(m,k){const M=100000,h=m.L/M;let z=0;for(let j=0;j<M;j++)z+=Math.sqrt(Math.max(0,k*k-m.V((j+.5)*h)));return z*h/pi;}
 const rows=[];let maxRefine=0,maxWKB=0,maxExact=0;
 for(const m of models){
  const a=solver(m,.001),b=solver(m,.0005),coarse=ks.map(a.count),counts=ks.map(b.count),phase=ks.map(k=>integral(m,k)),refine=Math.max(...counts.map((n,i)=>Math.abs(n-coarse[i]))),phaseError=Math.max(...counts.map((n,i)=>Math.abs(n-phase[i])));
  maxRefine=Math.max(maxRefine,refine);maxWKB=Math.max(maxWKB,phaseError);
  if(m.iso)for(let i=0;i<ks.length;i++){const exact=Math.floor(2*b.M/pi*Math.asin(b.h*Math.sqrt(ks[i]**2-.25)/2));maxExact=Math.max(maxExact,Math.abs(exact-counts[i]));}
  let exp=Math.log(counts[3]/counts[2])/Math.log(2),rat=counts.map((n,i)=>n/ks[i]),lastSlope=(rat[3]-rat[2])/Math.log(2);
  rows.push({name:m.name,L:m.L,counts,coarse,phase,refine,phaseError,lastExponent:exp,lastSlope});
 }
 const q1=rows[2],q2=rows[4];
 assert(maxRefine<=3,"grid refinement "+maxRefine);assert(maxWKB<3,"phase count "+maxWKB);assert(maxExact===0,"isothermal discrete control");
 assert(Math.abs(q1.lastSlope-1/pi)<.04,"log coefficient "+q1.lastSlope);
 assert(q2.lastExponent>1.35&&q2.lastExponent<1.65,"power control "+q2.lastExponent);
 assert(rows[0].lastExponent>.95&&rows[0].lastExponent<1.05,"polytrope control");
 return {ks,rows,maxRefine,maxWKB,maxExact,solves:models.length*ks.length*2,quadratures:models.length*ks.length};
}
console.log(JSON.stringify(experiment(),null,2));
```
