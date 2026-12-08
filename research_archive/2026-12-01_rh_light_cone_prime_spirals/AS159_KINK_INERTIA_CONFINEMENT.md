# AS159 — autonomous kink background, degenerate inertia and robustness of logarithmic confinement
2026-12-08 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped model) | not notification-level.

Manager handoff: AS158 exact commit ddf7d6929d6ef8c9cf90eb079bb6939906f36879 read; AS153 linear canonical scalar no-go and AS155–158 imposed-horizon continuum motivate a physically distinct autonomous kink. AGENTS, openings of research state/log/protocol/continuity and BOARD read; latest unrelated Cathedral CI 48024780076 PASS. Dedicated latest RH physics directive supersedes older board arithmetic obligations. Directory listing capped at 1000 entries; historical duplication audit incomplete. Board owned by manager, not edited; direct receipt unconfirmed. No protected files or schedules changed.

## Physical hypothesis and independently generated profile
Can a localized autonomous material defect suppress a wave's inertia without suppressing its restoring force? Dimensionless space x measured in defect width L, time in L/c, energy in a chosen field scale. Choose a two-real-field Lorentz-invariant model
Lagrangian density = (1/2)(phi_t²-phi_x²) - (1/2)(1-phi²)² + (1/2) f(phi)(q_t²-q_x²) - (1/2) m² q²,
f(phi)=(1-phi²)²+eps, eps>=0.
The choice f proportional to the kink's local equilibrium energy density at eps=0 and the independent q restoring stiffness are modeling assumptions, not a unique derivation from nature. No prime or zeta quantities occur. The static finite-energy solution q=0, phi=tanh x follows from phi_x=1-phi², saturates the square-completed energy bound E=4/3. Energy of the full fields is nonnegative and conserved under vanishing flux. For any finite x on this background the principal q speed is 1, not divergent; physical speed c. At eps=0 the field metric is degenerate at the exact vacua, so this is NOT a globally regular two-field theory. The phi fluctuation sector remains separate at linear order and has continuum; all discrete statements concern q only.

With a=sqrt(f), canonical linear perturbation u=a q, the equation is u_tt+H u=0, H=-d_x²+a''/a+m²/a². The gradient energy factorization is integral |u'-(a'/a)u|², ensuring nonnegative H; restoring term yields a gap at least m²/max f in squared dimensionless frequency. For eps=0, a=sech² x and V=4-6 sech² x+m² cosh⁴ x. Thus V diverges exponentially at both ends and the q operator has compact resolvent. At m>0 fixed, N(W)~(W/pi)log W: the turning points lie at +/- (log(4W/m))/2+o(1). For the leading coefficient one may bracket at |x|=(1-delta)log(W)/2 (potential o(W²), Dirichlet lower count) and |x|=(1+delta)log(W)/2 (outside potential >W², Neumann upper count), then let delta->0. No fit; not the Riemann coefficient in these units. No prime periods or critical line derived. Smooth power-law control a=(1+x²)^(-1) instead gives N(W) of order W^(3/2).

## Falsifiable physical discriminator
A strictly positive inertia floor eps removes the discrete high-frequency spectrum. At infinity V->m²/eps, so the essential continuum starts at W=m/sqrt(eps). For an interval [-R,R] with clamped canonical displacement, N_R(W)/R -> 2 sqrt(max(W²-m²/eps,0))/pi, by bracketing a fixed interior and asymptotically constant tails. In physical units the threshold is (c/L)m/sqrt(eps). Below threshold the finite-well bound modes do not grow in number with R; above threshold apparent box resonances grow linearly with R. At eps=1/1024 and m=1 the predicted threshold is 32 and slope at W=64 is 35.2850493 per unit R. Alternatively if the q restoring stiffness vanishes in proportion to f (regular canonical mass control), V=4-6 sech² x+m² and the continuum begins at sqrt(4+m²). This discriminates a singular inertia/stiffness ratio from ordinary smooth finite defect geometry. The exact ideal confinement is singular and does not survive a positive inertia floor; not a robust fundamental mechanism. No physical material with this limiting stiffness and inertia has been identified.

## Execution
Executed JavaScript in the analysis tool environment, 18 finite-difference matrices (two mesh sizes h=.002,.001), 78 primary spectral counts, 398 independent count checks against exact constant-potential finite-difference eigenvalues, and 411 bisection eigenfrequency extractions (405 spacing frequencies and six grounds). m=1 selected, not calibrated. Random controls are three seeded bounded sinusoidal modulations of a; they are diagnostic profiles rather than new equilibria. Fixed cutoffs R=8 (kink/smooth), R=14 (power), regularized R=4,8,12. First exploratory run incorrectly initialized the Sturm pivot at 1 rather than infinity, introducing a spurious count in some cases; discarded those measurements and corrected initial condition before adding reference checks. No tolerances relaxed. Final assertions passed; largest count discrepancy between resolutions 1. At frequencies [8,16,32,64,128] ideal counts [8,19,46,106,242]; N/W increases by approximately log(2)/pi=.220636 per doubling at high end. Power law counts [11,34,99,282,802]. Random profiles give near-identical logarithmic counts, not special to kink. Mean adjacent gap ratio (modes 40–120) ideal .998065, random .998058–.998098, power .995429: almost clocklike, not random-matrix repulsion statistics. Regularized counts at W=[16,32,64] for R=4,8,12: [20,55,154], [20,56,295], [20,56,436]. Observed slope 35.25, 0.0993% below analytic prediction. Smooth control counts [39,80,162,325,652], consistent with finite-box linear growth. No zeta zeros fit or compared directly, no time-domain propagation experiment. The full numeric receipt follows.

Limitations: modeled field metric and independent mass coefficient selected by investigator; degeneration at vacuum means no uniform positive kinetic metric; fixed linearized background and finite numerical domains; no UV completion, no independent CI/lab validation, no historical novelty claim. The smooth control and regulator illustrate why logarithmic mode counting alone does not explain RH. Next: seek a physical constraint that removes the propagating vacuum q degree of freedom rather than assigning it vanishing inertia, and test whether defect-localized modes can remain discrete without singular canonical mass. Retain broader hypothesis as unverified.

## Reproducible certificate
Extract the following as as159.js and run node as159.js (no dependencies).
```javascript
function profile(x, kind, eps=0, b=0, k=1){
 let a, l, ll;
 if(kind==="power"){a=1/(1+x*x);l=-2*x/(1+x*x);ll=2*(x*x-1)/(1+x*x)**2}
 else {a=1/Math.cosh(x)**2*Math.exp(b*Math.sin(k*x));l=-2*Math.tanh(x)+b*k*Math.cos(k*x);ll=-2/Math.cosh(x)**2-b*k*k*Math.sin(k*x)}
 const f=a*a+eps, w=a*a/f;
 return {v:(kind==="smooth"?1:1/f)+w*(ll+2*l*l)-w*w*l*l, f}
}
function grid(kind,R,h,eps=0,b=0,k=1){
 const n=Math.round(2*R/h)-1; h=2*R/(n+1);
 const off=1/h**2,d=new Float64Array(n);
 for(let j=0;j<n;j++)d[j]=2*off+profile(-R+(j+1)*h,kind,eps,b,k).v;
 return {d,off};
}
function count(g,E){
 let p=Infinity,c=0;
 for(const d of g.d){p=d-E-g.off*g.off/p;if(Math.abs(p)<1e-20)p=-1e-20;if(p<0)c++}
 return c;
}
function eig(g,j,hi){let lo=0;if(count(g,lo)>=j||count(g,hi)<j)throw Error("bracket");for(let i=0;i<50;i++){const mid=(lo+hi)/2;if(count(g,mid)<j)lo=mid;else hi=mid}return Math.sqrt((lo+hi)/2)}
function run(){
 let seed=159;const random=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 const freq=[8,16,32,64,128], cases=[["kink",8,0,0,1],["power",14,0,0,1],...Array.from({length:3},()=>["kink",8,0,.5*(random()-.5),1+3*random()]),["smooth",8,0,0,1]];
 const check=(v,m)=>{if(!v)throw Error(m)};
 // Independent exact constant-potential Dirichlet matrix eigenvalues.
 const n=199,off=10000,g={d:new Float64Array(n).fill(2*off+3),off};
 for(let j=1;j<=n;j++){const e=3+4*off*Math.sin(Math.PI*j/(2*(n+1)))**2;check(count(g,e-1e-5)===j-1&&count(g,e+1e-5)===j,"Sturm reference")}
 let worst=0;const rows=[];
 for(const [kind,R,eps,b,k] of cases){
  const a=grid(kind,R,.002,eps,b,k),g=grid(kind,R,.001,eps,b,k);
  const c=freq.map(w=>count(g,w*w)),d=freq.map(w=>count(a,w*w));worst=Math.max(worst,...c.map((n,i)=>Math.abs(n-d[i])));
  const ratios=c.map((n,i)=>n/freq[i]);let spacingRatio=null;
  check(count(g,0)===0,"nonpositive mode");
  if(kind!=="smooth"){const e=Array.from({length:81},(_,i)=>eig(g,i+40,128**2));const s=e.slice(1).map((v,i)=>v-e[i]);spacingRatio=s.slice(1).reduce((t,v,i)=>t+Math.min(v,s[i])/Math.max(v,s[i]),0)/(s.length-1)}
  rows.push({kind,R,b,k,c,d,ratios,spacingRatio,ground:eig(g,1,128**2)});
 }
 const reg=[];
 for(const R of [4,8,12]){
  const g=grid("kink",R,.001,1/1024),a=grid("kink",R,.002,1/1024);
  const c=[16,32,64].map(w=>count(g,w*w)),d=[16,32,64].map(w=>count(a,w*w));
  worst=Math.max(worst,...c.map((n,i)=>Math.abs(n-d[i])));reg.push({R,c,d});
 }
 const expectedSlope=2/Math.PI*Math.sqrt(64**2-32**2);
 check(worst<=1,"resolution");
 check(Math.abs((reg[2].c[2]-reg[0].c[2])/8-expectedSlope)<.2,"continuum slope");
 check(reg[2].c[0]===reg[0].c[0],"subthreshold");
 return {rows,reg,worst,expectedSlope};
}
console.log(JSON.stringify(run(),null,2));
```

## Exact numerical receipt
```json
{
  "rows": [
    {
      "kind": "kink",
      "R": 8,
      "b": 0,
      "k": 1,
      "c": [
        8,
        19,
        46,
        106,
        242
      ],
      "d": [
        8,
        19,
        46,
        106,
        242
      ],
      "ratios": [
        1,
        1.1875,
        1.4375,
        1.65625,
        1.890625
      ],
      "spacingRatio": 0.9980652170164911,
      "ground": 1.3435459757049864
    },
    {
      "kind": "power",
      "R": 14,
      "b": 0,
      "k": 1,
      "c": [
        11,
        34,
        99,
        282,
        802
      ],
      "d": [
        11,
        34,
        99,
        282,
        803
      ],
      "ratios": [
        1.375,
        2.125,
        3.09375,
        4.40625,
        6.265625
      ],
      "spacingRatio": 0.9954285745088489,
      "ground": 1.3434383550641933
    },
    {
      "kind": "kink",
      "R": 8,
      "b": -0.10115559562109411,
      "k": 3.101396708516404,
      "c": [
        8,
        19,
        46,
        106,
        242
      ],
      "d": [
        8,
        19,
        46,
        106,
        242
      ],
      "ratios": [
        1,
        1.1875,
        1.4375,
        1.65625,
        1.890625
      ],
      "spacingRatio": 0.9980978961336274,
      "ground": 1.331828866846701
    },
    {
      "kind": "kink",
      "R": 8,
      "b": 0.09407453099265695,
      "k": 2.6604072323534638,
      "c": [
        8,
        19,
        46,
        107,
        241
      ],
      "d": [
        8,
        19,
        46,
        107,
        242
      ],
      "ratios": [
        1,
        1.1875,
        1.4375,
        1.671875,
        1.8828125
      ],
      "spacingRatio": 0.9980862505557778,
      "ground": 1.3338777982077155
    },
    {
      "kind": "kink",
      "R": 8,
      "b": -0.07389382203109562,
      "k": 2.5235060618724674,
      "c": [
        8,
        19,
        46,
        106,
        242
      ],
      "d": [
        8,
        19,
        46,
        107,
        242
      ],
      "ratios": [
        1,
        1.1875,
        1.4375,
        1.65625,
        1.890625
      ],
      "spacingRatio": 0.9980579232251898,
      "ground": 1.3377375271078151
    },
    {
      "kind": "smooth",
      "R": 8,
      "b": 0,
      "k": 1,
      "c": [
        39,
        80,
        162,
        325,
        652
      ],
      "d": [
        39,
        80,
        162,
        326,
        653
      ],
      "ratios": [
        4.875,
        5,
        5.0625,
        5.078125,
        5.09375
      ],
      "spacingRatio": null,
      "ground": 0.9999999047176925
    }
  ],
  "reg": [
    {
      "R": 4,
      "c": [
        20,
        55,
        154
      ],
      "d": [
        20,
        55,
        154
      ]
    },
    {
      "R": 8,
      "c": [
        20,
        56,
        295
      ],
      "d": [
        20,
        56,
        295
      ]
    },
    {
      "R": 12,
      "c": [
        20,
        56,
        436
      ],
      "d": [
        20,
        56,
        436
      ]
    }
  ],
  "worst": 1,
  "expectedSlope": 35.28504930699469
}
```
