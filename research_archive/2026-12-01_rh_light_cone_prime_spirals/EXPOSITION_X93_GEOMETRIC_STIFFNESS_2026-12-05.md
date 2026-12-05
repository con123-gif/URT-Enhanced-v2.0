# X93 — Autonomous geometric spring stiffness under redshift: no universal quarter-energy threshold

2026-12-05, synthesis lane, RH Light Cone Manager Bot handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped equations and local certificate; P1/G1 OPEN. Prior X92 cf5fadbc40cf344257bce7612271f673e5a7d023 (linear unanchored multiport), X91 passive stationary junction, X89 recoil clocks. Read AGENTS, research state/log/protocol, continuity and CI summary (PASS b368819, NOT this test), latest BOARD M91 tail (static ion pitchfork, distinct). Archive directory listed; full auxiliary archive and older board entries not exhaustively searched; no novelty claim. No Cathedral gate, shared board or schedules changed; this file is the specialist handoff. One final commit.

Physical hypothesis: a spring with zero linear transverse stiffness may nevertheless become transparent to progressively longer, fixed-energy pulses because strain itself creates the coupling, without any imposed time-dependent stiffness. Use two identical ideal semi-infinite transverse strings of impedance Z (kg/s), each attached to a mass M with transverse displacements q1,q2. They are connected by a Hooke spring of rest length L and spring constant k (kg/s²), fixed axial separation L by ideal guides that exert no work in transverse motion. The guides mean this is not a fully unanchored 3D geometry. Relative transverse displacement d=q1-q2, potential U=k/2 (sqrt(L²+d²)-L)², exact force F=k d(1-L/sqrt(L²+d²)). Cubic at small d, F~k d³/(2L²). Instantaneous tangent stiffness k[1-(1+d²/L²)^(-3/2)], entirely state dependent. No imposed K(t), no arithmetic inputs. Positive energy and translation symmetry in transverse coordinate. String equations give M q1''+Z q1'+F=2Z a1', M q2''+Z q2'-F=0, incident a1=A f(t/T). Outgoing b1=q1-a1, b2=q2. Total junction energy derivative equals Z(a1'^2-b1'^2-b2'^2); complete strings plus junction conserve energy, with transverse momentum conserved for localized integrable waves. This is ideal linear string wave theory plus exact nonlinear geometric spring, not a complete nonlinear string theory.

Let u=t/T, x=d/A, y=(q1+q2)/A, v=f'(u), epsilon=M/(ZT), a=A/L, g=k A² T/(Z L²). Equations epsilon x''+x'+g x³ 2/[sqrt(1+a²x²)(sqrt(1+a²x²)+1)]=2v; epsilon y''+y'=2v. Primes here denote derivatives in u. Normalized outgoing velocities (y'+x')/2-v and (y'-x')/2. Energy unit ZA²/T; stored energy epsilon(x'^2+y'^2)/4 + g x⁴/[2(sqrt(1+a²x²)+1)²]. Massless and cubic controls use g x^p, odd p=1,3,5, and stored g |x|^(p+1)/(2(p+1)); physical coefficient κ of d^p gives g=2κ A^(p-1) T/Z. These controls are hypothetical constitutive laws, not new physical interactions. Exact potential and force are autonomous within each trial. T and A are varied only between trials, no energy injection during scattering except the incident pulse.

For massless ports and pure power p, y'=2v, reflection energy is ∫x'^2/4 divided by ∫v². For g=0 x'=2v, perfect reflection. For g>0, comparison bounds |x|≤(2||v||∞/g)^(1/p) from x'=2v-g x^p, x(0)=0. Multiply by x' and integrate on [0,H] past the end of the compact pulse: ∫x'^2+g |x(H)|^(p+1)/(p+1)=2∫v x'=-2∫v' x ≤2||v'||1 (2||v||∞/g)^(1/p). Thus reflection tends to zero as g→∞ uniformly in H≥1; stored energy also tends to zero, so transmission tends to one. This is an upper bound, not a measured asymptotic exponent. For finite H, continuous dependence gives g→0 perfect reflection. For A∝T^alpha and p>1, g∝T^[1+(p-1)alpha]; boundary alpha=-1/(p-1) gives material- and pulse-dependent crossover, not universal energy fraction. At fixed incident energy A∝sqrt(T) so g grows for all tested p. The exact spring with nonzero masses is only numerically tested here, not covered by massless pure-power asymptotic theorem. Fixed energy does not mean an autonomous redshift source: long pulses are independently prepared. No logarithmic oscillator, zeta modes, arithmetic spectrum or RH threshold established.

Lab discriminator: fabricate two transverse guides with identical calibrated strings and a spring of measured k,L; launch a bipolar velocity pulse at fixed integrated input energy, vary duration by factors of four and measure outgoing wave energy, maximum transverse relative displacement and junction storage. Contrast disconnected and linear/quintic constitutive controls, and fixed-amplitude versus fixed-energy protocol. In dimensionless units k=L=Z=M=1, A=sqrt(T), f'=sin(2πu) on [0,1], transmission rises from 0.000007993162932833129 at T=1 to 0.9867355640185791 at T=256, reflected fraction 0.013264377929596607, storage 5.805520196450072e-8. Physical peak displacement is not monotone in this finite range (see table). Exact vs cubic differs appreciably at T=16; do not use cubic approximation at all durations. Massless cubic critical amplitude scaling gives identical R=0.9947802515317408 across T=4,16,64 by exact nondimensional invariance, not independent evidence of universality.

Executed twice in JS isolate (each execution includes two RK4 resolutions for 57 profiles), 114 integrations per execution, 577695 steps per execution, 20 randomized finite-mass cases, pure-power and zero-coupling controls. Maximum normalized energy ledger residual 1.6582138548513913e-8, max refinement difference 0.000005567959147523283 across R, transmission, stored fraction and dimensionless peak displacement. All assertions passed both executions. relativeDiss output is integral of squared relative velocity, NOT energy dissipation in the entire conservative system. Numerical controls and material parameters investigator-selected; one integration method, finite window H=5, no independent solver, lab validation, moving longitudinal guides or fully nonlinear string dynamics. No CI claim for this note. Ordinary geometric elasticity, not a new fundamental discovery or decisive falsification of RH-as-physics. Manager audit requested only for scope; no user notification warranted.

RESUME HERE: test a genuinely free longitudinal degree of freedom rather than holding L fixed, and determine whether the transverse stiffness mechanism survives longitudinal recoil and loss of reference geometry. Do not interpret fixed-energy pulse preparation as emergent redshift. If duplicative of another lane, switch to independent physical observable rather than repeat.

## Exact replay (Node)
```javascript
const run=function(){
 let seed=931205; const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function calc({g,p=3,eps=0,a=0,shape=0,H=5,ref=1}){
  const v=u=>u>=0&&u<=1?(shape===0?Math.sin(2*Math.PI*u):.6*Math.sin(2*Math.PI*u)+.3*Math.sin(4*Math.PI*u)):0;
  function pot(x){if(!a)return g*Math.abs(x)**(p+1)/(2*(p+1));const w=Math.hypot(1,a*x);return g*x**4/(2*(w+1)**2)}
  function force(x){if(!a)return g*x**p;let w=Math.hypot(1,a*x);return 2*g*x**3/(w*(w+1))}
  const stiff=p*Math.max(1,g**(1/p))*3;
  let h=Math.min(.002,.12/(stiff+1),eps>0?.12*eps:Infinity,eps>0?.12*Math.sqrt(eps/(stiff+1)):Infinity)/ref;
  let N=Math.ceil(H/h);h=H/N;let s=[0,0,0,0,0,0,0],peak=0,maxLedger=0;
  function d(u,s){let [x,dx,dy]=s;let f=v(u),r=force(x),xd=eps?dx:2*f-r,yd=eps?dy:2*f;
   let b1=(yd+xd)/2-f,b2=(yd-xd)/2;
   return [xd,eps?(2*f-dx-r)/eps:0,eps?(2*f-dy)/eps:0,f*f,b1*b1,b2*b2,xd*xd];}
  for(let i=0;i<N;i++){let t=i*h,k1=d(t,s),k2=d(t+h/2,s.map((x,j)=>x+h*k1[j]/2)),k3=d(t+h/2,s.map((x,j)=>x+h*k2[j]/2)),k4=d(t+h,s.map((x,j)=>x+h*k3[j]));s=s.map((x,j)=>x+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);peak=Math.max(peak,Math.abs(s[0]));let stored=pot(s[0])+eps*(s[1]**2+s[2]**2)/4;maxLedger=Math.max(maxLedger,Math.abs(s[3]-s[4]-s[5]-stored));}
  let stored=pot(s[0])+eps*(s[1]**2+s[2]**2)/4;
  return {R:s[4]/s[3],T:s[5]/s[3],stored:stored/s[3],peak,maxLedger:maxLedger/s[3],steps:N,relativeDiss:s[6]};
 }
 let rows=[],maxLedger=0,maxRef=0,cases=0,steps=0;function pair(c){let x=calc(c),y=calc({...c,ref:2});cases+=2;steps+=x.steps+y.steps;maxLedger=Math.max(maxLedger,x.maxLedger,y.maxLedger);maxRef=Math.max(maxRef,...["R","T","stored","peak"].map(k=>Math.abs(x[k]-y[k])));return y}
 for(let T of [1,4,16,64,256]){let z=pair({g:T*T,eps:1/T,a:Math.sqrt(T)}),c=pair({g:T*T,eps:1/T});rows.push({T,exact:z,cubic:c,physicalPeak:Math.sqrt(T)*z.peak});}
 let controls=[];for(let p of [1,3,5])for(let g of [0,.1,1,10,100]){let r=pair({p,g});controls.push({p,g,R:r.R,T:r.T,stored:r.stored,peak:r.peak});}
 let dilation=[];for(let alpha of [-1,-.5,0,.5])for(let T of [4,16,64]){let r=pair({g:T**(1+2*alpha)});dilation.push({alpha,T,R:r.R,Tout:r.T});}
 let random=[];for(let i=0;i<20;i++){let g=10**(-1+3*rnd()),p=[1,3,5][i%3],r=pair({g,p,shape:i%2,eps:.02+.08*rnd()});random.push({p,g,R:r.R,T:r.T,stored:r.stored});}
 const assert=(x,m)=>{if(!x)throw Error(m)};
 assert(maxLedger<2e-5&&maxRef<2e-5,JSON.stringify({maxLedger,maxRef}));
 assert(rows[4].exact.R<rows[0].exact.R&&rows[4].exact.T>.9,"geometric trend");
 assert(controls.filter(r=>r.g===0).every(r=>Math.abs(r.R-1)<1e-12&&Math.abs(r.T)<1e-12),"free control");
 let q=dilation.filter(r=>r.alpha===-.5);assert(q.every(r=>Math.abs(r.R-q[0].R)<1e-12),"crossover scaling");
 return {cases,steps,maxLedger,maxRef,rows,controls,dilation,randomRange:[Math.min(...random.map(r=>r.T)),Math.max(...random.map(r=>r.T))]};
};
console.log(JSON.stringify(run(),null,2));
```

## Executed output
```json
{
  "cases": 114,
  "steps": 577695,
  "maxLedger": 1.6582138548513913e-8,
  "maxRef": 0.000005567959147523283,
  "rows": [
    {
      "T": 1,
      "exact": {
        "R": 0.9999786326504289,
        "T": 0.000007993162932833129,
        "stored": 0.000013374189862560545,
        "peak": 0.22308642730065686,
        "maxLedger": 3.2270245503562825e-12,
        "steps": 5000,
        "relativeDiss": 0.11140004544740419
      },
      "cubic": {
        "R": 0.9999781825900288,
        "T": 0.000008432950538508146,
        "stored": 0.000013384462657712144,
        "peak": 0.2230794173934772,
        "maxLedger": 3.2258553873910556e-12,
        "steps": 5000,
        "relativeDiss": 0.11143135447875974
      },
      "physicalPeak": 0.22308642730065686
    },
    {
      "T": 4,
      "exact": {
        "R": 0.9513393782266271,
        "T": 0.04844878697503879,
        "stored": 0.00021183484338599236,
        "peak": 0.42031179777972366,
        "maxLedger": 4.505191575701616e-11,
        "steps": 5000,
        "relativeDiss": 1.0403023121354276
      },
      "cubic": {
        "R": 0.9210460764863817,
        "T": 0.0787763644627677,
        "stored": 0.0001775590980344009,
        "peak": 0.4086438658948624,
        "maxLedger": 4.718560541209711e-11,
        "steps": 5000,
        "relativeDiss": 1.1105592160956201
      },
      "physicalPeak": 0.8406235955594473
    },
    {
      "T": 16,
      "exact": {
        "R": 0.21295196745535663,
        "T": 0.7870364878442141,
        "stored": 0.000011545126841467917,
        "peak": 0.2541070300449791,
        "maxLedger": 4.2641330493442445e-10,
        "steps": 5000,
        "relativeDiss": 0.9839309110454821
      },
      "cubic": {
        "R": 0.1595615451048122,
        "T": 0.8404270081145937,
        "stored": 0.000011447506423496445,
        "peak": 0.22624552961918112,
        "maxLedger": 7.258305650833611e-10,
        "steps": 5000,
        "relativeDiss": 0.798569766900892
      },
      "physicalPeak": 1.0164281201799164
    },
    {
      "T": 64,
      "exact": {
        "R": 0.05483509409590687,
        "T": 0.9451640119236031,
        "stored": 8.940324414079857e-7,
        "peak": 0.08721925371386222,
        "maxLedger": 5.19524996984994e-11,
        "steps": 12084,
        "relativeDiss": 0.18856226919902438
      },
      "cubic": {
        "R": 0.04897498728266448,
        "T": 0.9510241310581432,
        "stored": 8.817327229121134e-7,
        "peak": 0.07894858393495496,
        "maxLedger": 7.353156184963419e-11,
        "steps": 12084,
        "relativeDiss": 0.1685042945884326
      },
      "physicalPeak": 0.6977540297108977
    },
    {
      "T": 256,
      "exact": {
        "R": 0.013264377929596607,
        "T": 0.9867355640185791,
        "stored": 5.805520196450072e-8,
        "peak": 0.03328677396984586,
        "maxLedger": 3.3781615146826302e-12,
        "steps": 30322,
        "relativeDiss": 0.035474509810689094
      },
      "cubic": {
        "R": 0.012469909257243433,
        "T": 0.9875300329233572,
        "stored": 5.7823133595821405e-8,
        "peak": 0.03125280322174577,
        "maxLedger": 3.736641658314049e-12,
        "steps": 30322,
        "relativeDiss": 0.03331028268647911
      },
      "physicalPeak": 0.5325883835175338
    }
  ],
  "controls": [
    {
      "p": 1,
      "g": 0,
      "R": 1,
      "T": 0,
      "stored": 0,
      "peak": 0.6366197723679254
    },
    {
      "p": 1,
      "g": 0.1,
      "R": 0.9992546041613732,
      "T": 0.0007247920484496098,
      "stored": 0.000020603790193716577,
      "peak": 0.6210917844148245
    },
    {
      "p": 1,
      "g": 1,
      "R": 0.9448313568698018,
      "T": 0.05516218381397467,
      "stored": 0.000006459317833843799,
      "peak": 0.5089655899317657
    },
    {
      "p": 1,
      "g": 10,
      "R": 0.2424590929453746,
      "T": 0.7575409071184056,
      "stored": 7.324495642726948e-37,
      "peak": 0.17244622528230824
    },
    {
      "p": 1,
      "g": 100,
      "R": 0.003853980087055759,
      "T": 0.9961460199135773,
      "stored": 0,
      "peak": 0.019960636701006392
    },
    {
      "p": 3,
      "g": 0,
      "R": 1,
      "T": 0,
      "stored": 0,
      "peak": 0.6366197723679254
    },
    {
      "p": 3,
      "g": 0.1,
      "R": 0.9999279193377223,
      "T": 0.00007208056570479555,
      "stored": 9.657556195501742e-11,
      "peak": 0.6326540466977072
    },
    {
      "p": 3,
      "g": 1,
      "R": 0.9947802515317408,
      "T": 0.005215294525987994,
      "stored": 0.000004453942812049256,
      "peak": 0.6018442253501572
    },
    {
      "p": 3,
      "g": 10,
      "R": 0.8927607399513205,
      "T": 0.10696216911895912,
      "stored": 0.0002770909435259222,
      "peak": 0.462836659928261
    },
    {
      "p": 3,
      "g": 100,
      "R": 0.49535094678361175,
      "T": 0.5046124928107267,
      "stored": 0.00003656054533034678,
      "peak": 0.2607386186209322
    },
    {
      "p": 5,
      "g": 0,
      "R": 1,
      "T": 0,
      "stored": 0,
      "peak": 0.6366197723679254
    },
    {
      "p": 5,
      "g": 0.1,
      "R": 0.9999905680218816,
      "T": 0.000009431978121547964,
      "stored": 4.527259667797106e-18,
      "peak": 0.635343858063348
    },
    {
      "p": 5,
      "g": 1,
      "R": 0.9992093953634508,
      "T": 0.0007906046108186488,
      "stored": 2.5932438625919634e-11,
      "peak": 0.6247461429432751
    },
    {
      "p": 5,
      "g": 10,
      "R": 0.973695755890057,
      "T": 0.026296398958410346,
      "stored": 0.000007845159289213584,
      "peak": 0.561637583267957
    },
    {
      "p": 5,
      "g": 100,
      "R": 0.8429160188979125,
      "T": 0.15685525286930438,
      "stored": 0.00022872828997343275,
      "peak": 0.4226604532872873
    }
  ],
  "dilation": [
    {
      "alpha": -1,
      "T": 4,
      "R": 0.999575376344077,
      "Tout": 0.0004246153832798337
    },
    {
      "alpha": -1,
      "T": 16,
      "R": 0.9999714126959931,
      "Tout": 0.00002858729448715304
    },
    {
      "alpha": -1,
      "T": 64,
      "R": 0.9999981786370673,
      "Tout": 0.0000018213629236646224
    },
    {
      "alpha": -0.5,
      "T": 4,
      "R": 0.9947802515317408,
      "Tout": 0.005215294525987994
    },
    {
      "alpha": -0.5,
      "T": 16,
      "R": 0.9947802515317408,
      "Tout": 0.005215294525987994
    },
    {
      "alpha": -0.5,
      "T": 64,
      "R": 0.9947802515317408,
      "Tout": 0.005215294525987994
    },
    {
      "alpha": 0,
      "T": 4,
      "R": 0.9600124834902647,
      "Tout": 0.03974702603835106
    },
    {
      "alpha": 0,
      "T": 16,
      "R": 0.8373535064049152,
      "Tout": 0.16244442677017787
    },
    {
      "alpha": 0,
      "T": 64,
      "R": 0.5866656463048738,
      "Tout": 0.41327775697867164
    },
    {
      "alpha": 0.5,
      "T": 4,
      "R": 0.8373535064049152,
      "Tout": 0.16244442677017787
    },
    {
      "alpha": 0.5,
      "T": 16,
      "R": 0.326677778040733,
      "Tout": 0.6733077578474982
    },
    {
      "alpha": 0.5,
      "T": 64,
      "R": 0.07658004277291439,
      "Tout": 0.9234190321185499
    }
  ],
  "randomRange": [
    0.000017813551042070034,
    0.9142079865663807
  ]
}
```
