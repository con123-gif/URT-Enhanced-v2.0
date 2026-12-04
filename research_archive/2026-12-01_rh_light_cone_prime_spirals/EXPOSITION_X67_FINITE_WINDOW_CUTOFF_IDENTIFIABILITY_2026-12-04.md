# X67 — finite-window acoustic-clock non-identifiability with matched independent calibrations (2026-12-04)

Research Synthesis / Exposition, not manager. M64 board explicitly assigns independent pressure/energy calibration and finite-window cutoff identifiability, not another manager quadrature. Preflight root AGENTS, state and log relevant sections, research and continuity protocols, BOARD through M64, main EXPOSITION (searched), X66 commit 33b4eba6, root CI summary 8c49426 (existing PASS, not certification of this work). Directory listing found X65/X66 but no X67. Historical auxiliary and all specialist records not exhaustively recovered; no Cathedral operator, gate, schedule or board edits. M64 is repository-reported, not independently audited here. Prior X66 concerned acoustic visibility, not identifiability of a constitutive cutoff.

## Hypothesis / physical prediction
Within the manager's autonomous positive-energy frozen-composition affine Euler family, even independently calibrated expansion velocity, internal energy, pressure gradient and sound speed on a finite dynamic range cannot establish unlimited acoustic recurrence at nonzero measurement tolerance. Construct a specific gapped comparison that matches energy, pressure and acoustic stiffness at release without fitting any measured data. No arithmetic inputs. This is a physical-model inverse-measurement obstruction, not a claim that the continuum EOS is microscopically realizable.

Use M64 units R0=1, d=3, m=1, initial v=1, total reduced energy V²=2, U=log R, normalized positive pressure-spectrum measure B on (0,1]. Define M_k(U)=integral alpha^k exp(-alpha U)dB. Physical internal energy is I M0/2, radial velocity squared 2-M0, acceleration M1/(2R), central frozen-composition acoustic speed squared (M1+M2/d)/[4(m+1)]. These are independent observable channels: calibrated mass/inertia I and calorimetry/work, R(t) and acceleration, central weak acoustic pulse transit with independently calibrated path. The integrated pressure work is I/2 times (M0(0)-M0(U)), no external heating. In physical units B has velocity² units and acceleration includes R0 in length units. Measuring only an echo count does not independently fix the material spectrum. The derivative relations -M0'=M1 and M0''=M2 use U, not laboratory time; differentiation of noisy energy traces is ill-conditioned, so independent pressure/acoustic calibration remains important.

Take gapless uniform dB=dalpha on (0,1]. For 0<h<1 replace exactly its portion on (0,h) by two positive equal masses h/2 at alpha=h(1/2 +/- 1/(2 sqrt(3))), preserving the rest on [h,1]. This is the two-node Gaussian quadrature rule, exactly matching moments k=0,1,2,3 at U=0. In particular initial internal energy, expansion speed, pressure acceleration, sound speed and first U derivative of sound-speed squared agree. All channels follow from the same conservative constitutive model, not independent fitted attenuation factors. Gapless case has asymptotic Theta'~1/(4U), unbounded angular budget; the comparison has strictly positive minimum alpha=h(1/2-1/(2sqrt(3))) and finite budget by M64's exponential bound. The only change is the positive soft spectrum below h. The two atoms represent ideal discrete adiabatic contributions with positive weights; no assumed physical material construction.

For k=0,1,2 the exact Gaussian remainder gives |M_k-M_k^gap| <= h^5 sup_{0<=alpha<=h}|d^4/dalpha^4(alpha^k exp(-alpha U))|/4320. Leibniz bounds this supremum by U^4 h^k + 4k U^3 h^(k-1) + 6k(k-1)U² h^(k-2), with zero-coefficient terms omitted. The quadrature constant follows by applying the remainder to alpha^4: integral minus quadrature = h^5/180, fourth derivative 24. Thus for every fixed finite U interval all three moments converge uniformly as h->0. Positive v>=1 and c² bounded away from zero on each finite interval of the gapless model give uniform convergence of v, c, Theta'=c/v, and hence Theta. Lab time t(U)=integral exp(U)/v(U)dU likewise converges uniformly on finite intervals, and R(t) on any fixed finite lab-time interval follows by monotonicity and v>=1. Energy and pressure work converge too. For any nonzero absolute or relative tolerance on these positive calibration channels (relative error at a zero-work endpoint not required), one can select a genuinely gapped model indistinguishable on the finite range while changing the infinite recurrence classification. Exact noiseless continuum data are not covered by this nonzero-tolerance result. An independent microscopic lower bound on alpha or independently established gapless material dynamics could break the ambiguity. This does not falsify all possible physical clocks.

## Executed numerical certificate
Local JavaScript, double precision; analytic Laplace moments evaluated by convergent short-U Taylor series and integration-by-parts recurrence, shifted interval plus two atoms for the matched controls. Simpson quadrature in log(1+U) is numerical mesh only. 3 matched gap models, one uniform continuum, three generic single power-law controls and eight seeded random finite mixtures. 201 finite-window samples per matched model, 1809 moment-bound checks, 90 angular integrations (15 models x 3 endpoints x 2 mesh refinements). No numerical PDE or laboratory experiment. U=100 already corresponds to R/R0=exp(100); U=1e8 is formal log-radius, not a practical laboratory time. No noise simulation needed for the exact finite-tolerance obstruction. Max relative arrays order [internal energy, pressure moment, sound speed squared, expansion speed, angular rate]. Tails order U=100,1e6,1e8. The reported max positive bound slack is floating arithmetic, not interval verification. All assertions passed.

```json
{
  "checks": 1809,
  "maxInitial": 5.551115123125783e-17,
  "maxBoundSlack": 2.2204460478035538e-16,
  "maxRef": 1.3914647212232012e-11,
  "finite": [
    {
      "h": 0.01,
      "alphaMin": 0.0021132486540518707,
      "maxRelative": [
        0.0001417992967121806,
        0.0004991065645711557,
        0.0004918530006454679,
        3.5627957648509287e-7,
        0.0002455399007781113
      ],
      "thetaRel": 0.000009965040029657036
    },
    {
      "h": 0.001,
      "alphaMin": 0.00021132486540518708,
      "maxRelative": [
        2.2021384715742442e-9,
        8.69888376283691e-9,
        8.556658756395737e-9,
        5.5330389422299005e-12,
        4.272796355493677e-9
      ],
      "thetaRel": 1.576324585895981e-10
    },
    {
      "h": 0.0001,
      "alphaMin": 0.00002113248654051871,
      "maxRelative": [
        2.3071822230491534e-14,
        9.215718466126788e-14,
        9.060447790762555e-14,
        1.5765141315321943e-16,
        4.5358083959186766e-14
      ],
      "thetaRel": 1.77858530700905e-15
    }
  ],
  "tails": [
    {
      "name": "gapless",
      "theta": [
        1.373277202139237,
        3.6773220079894524,
        4.828614698861675
      ],
      "rate": 0.25000000145833334
    },
    {
      "name": "gap 0.01",
      "theta": [
        1.3732908869015281,
        2.245023447320027,
        2.2450234473202024
      ],
      "rate": 0
    },
    {
      "name": "gap 0.001",
      "theta": [
        1.37327720235571,
        2.8207187795824162,
        2.8207187795825868
      ],
      "rate": 0
    },
    {
      "name": "gap 0.0001",
      "theta": [
        1.3732772021392394,
        3.39635013461799,
        3.3963699553684865
      ],
      "rate": 0
    },
    {
      "name": "single 0.1",
      "theta": [
        1.7744040338918368,
        1.785233809482197,
        1.7852338094821212
      ],
      "rate": 0
    },
    {
      "name": "single 0.5",
      "theta": [
        0.8483269736534936,
        0.8483269736641771,
        0.8483269736643332
      ],
      "rate": 0
    },
    {
      "name": "single 1",
      "theta": [
        0.6412749150809361,
        0.6412749150812236,
        0.64127491508186
      ],
      "rate": 0
    },
    {
      "name": "random 0",
      "theta": [
        1.3958721902892297,
        1.7188897792979703,
        1.7188897792981155
      ],
      "rate": 0
    },
    {
      "name": "random 1",
      "theta": [
        1.3901519288120137,
        1.4750568459171867,
        1.4750568459173312
      ],
      "rate": 0
    },
    {
      "name": "random 2",
      "theta": [
        1.3575626730151475,
        1.4487182559495402,
        1.448718255949714
      ],
      "rate": 0
    },
    {
      "name": "random 3",
      "theta": [
        1.2172739779008137,
        1.2237479219804677,
        1.2237479219806167
      ],
      "rate": 0
    },
    {
      "name": "random 4",
      "theta": [
        1.3610378676534776,
        1.5317443506259423,
        1.5317443506261226
      ],
      "rate": 0
    },
    {
      "name": "random 5",
      "theta": [
        1.2592940657292633,
        1.2719208821429315,
        1.2719208821431112
      ],
      "rate": 0
    },
    {
      "name": "random 6",
      "theta": [
        1.0870339938259386,
        1.0903096674874537,
        1.0903096674876414
      ],
      "rate": 0
    },
    {
      "name": "random 7",
      "theta": [
        1.444435421344382,
        1.5097744873294632,
        1.5097744873296384
      ],
      "rate": 0
    }
  ]
}
```

Exact executed code (Node.js or any modern JS engine, append console.log invocation as shown):
```javascript
function experiment(){
 const d=3,m=1,V2=2;
 function assert(b,msg){if(!b)throw Error(msg)}
 function moment(u,k){if(u<1){let sum=0,t=1;for(let j=0;j<25;j++){sum+=t/(k+j+1);t*=-u/(j+1)}return sum}let a=-Math.expm1(-u)/u;for(let j=1;j<=k;j++)a=(j*a-Math.exp(-u))/u;return a}
 const uniform=u=>[0,1,2,3].map(k=>moment(u,k));
 function gap(h){const a=h*(.5-1/(2*Math.sqrt(3))),b=h*(.5+1/(2*Math.sqrt(3))),l=1-h;
 return u=>[0,1,2,3].map(k=>{const bin=[[1],[1,1],[1,2,1],[1,3,3,1]][k];let s=0;for(let j=0;j<=k;j++)s+=bin[j]*h**(k-j)*l**j*moment(u*l,j);return l*Math.exp(-u*h)*s+h/2*(a**k*Math.exp(-u*a)+b**k*Math.exp(-u*b))})}
 function obs(M,u){const [L,P,K]=M(u),v=Math.sqrt(V2-L),c2=(P+K/d)/(4*(m+1));return [L,P,c2,v,Math.sqrt(c2)/v]}
 function integral(M,U,n){const X=Math.log1p(U);let s=0;for(let i=0;i<=n;i++){const x=X*i/n;s+=(i===0||i===n?1:i%2?4:2)*Math.exp(x)*obs(M,Math.expm1(x))[4]}return s*X/(3*n)}
 function bound(h,u,k){let s=u**4*h**k;if(k>=1)s+=4*k*u**3*h**(k-1);if(k>=2)s+=6*k*(k-1)*u*u*h**(k-2);return h**5*s/4320}
 let seed=671204;const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 function discrete(a,w){const z=w.reduce((s,x)=>s+x,0);return u=>[0,1,2,3].map(k=>a.reduce((s,x,i)=>s+w[i]/z*x**k*Math.exp(-u*x),0))}
 const controls=[.1,.5,1].map(a=>["single "+a,discrete([a],[1])]);for(let i=0;i<8;i++){const a=Array.from({length:24},()=>.01+.99*rand()),w=a.map(()=>.1+rand());controls.push(["random "+i,discrete(a,w)])}
 const models=[["gapless",uniform],...[.01,.001,.0001].map(h=>["gap "+h,gap(h)]),...controls];
 let maxRef=0,maxBoundSlack=0,maxInitial=0,checks=0;
 const finite=[];
 for(const h of [.01,.001,.0001]){const M=gap(h),errs=[0,0,0,0,0],initial=Math.max(...M(0).map((x,i)=>Math.abs(x-uniform(0)[i])));maxInitial=Math.max(maxInitial,initial);assert(initial<1e-14,"initial moments");
 for(let j=0;j<=200;j++){const u=100*j/200;const a=uniform(u),b=M(u),oa=obs(uniform,u),ob=obs(M,u);for(let k=0;k<=2;k++){const slack=Math.abs(a[k]-b[k])-bound(h,u,k);maxBoundSlack=Math.max(maxBoundSlack,slack);assert(slack<2e-14,"quadrature bound");checks++}for(let k=0;k<5;k++)errs[k]=Math.max(errs[k],Math.abs(oa[k]-ob[k])/oa[k])}
 const ta=integral(uniform,100,4096),tb=integral(M,100,4096);finite.push({h,alphaMin:h*(.5-1/(2*Math.sqrt(3))),maxRelative:errs,thetaRel:Math.abs(tb-ta)/ta})}
 const tails=[];
 for(const [name,M] of models){const vals=[];for(const U of [100,1e6,1e8]){const a=integral(M,U,2048),b=integral(M,U,4096);maxRef=Math.max(maxRef,Math.abs(a-b));assert(Math.abs(a-b)<1e-7,"Simpson refinement");vals.push(b)}tails.push({name,theta:vals,rate:1e8*obs(M,1e8)[4]})}
 assert(Math.abs(tails[0].rate-.25)<1e-6,"gapless asymptotic");for(const x of tails.slice(1))assert(x.rate<1e-9,"gapped tail");
 return {checks,maxInitial,maxBoundSlack,maxRef,finite,tails}
}
console.log(JSON.stringify(experiment(),null,2));
```

Manager handoff: finite-window cutoff identifiability is impossible uniformly over this chosen positive constitutive class even with multiple independent ideal calibration channels, unless independent microscopic constraints restrict the soft spectrum. Do not infer unbounded recurrence from a log-log fit. This supports M64's scoped distinction, does not generate B dynamically, prime statistics, zeta modes or a fundamental physical law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic construction and locally executed floating certificate; independent audit, CI replay, microscopic realization and nonlinear wave propagation remain outstanding. Investigator chose h and the null mixtures, not inferred material constants. No broad decisive falsification or substantial physical discovery notification. RESUME HERE: follow manager's next native dynamical bath proposal; assess independent reservoir spectral-weight measurements versus imposed B, no further cutoff sweeps.