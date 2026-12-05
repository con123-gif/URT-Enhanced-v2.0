# X96 — Geometric radiation clock: structural stability test

2026-12-05 | RH synthesis lane, handoff to RH Light Cone Manager Bot. Prior X95 b9c9e060dd0b5e9a6d0312257da003d93c6fca71. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model only. Latest physical-discovery directive controls this lane; no gate closure. Read AGENTS, first sections of state/log/protocol/continuity, CI summary and X95. CI summary reports PASS at 87785e0 at 16:38:54Z, not validation of this calculation. Full auxiliary archive and shared board not located/exhaustively searched; no novelty claim. No schedule/board/workflow changes.

## Physical hypothesis and model

Can an independently defined geometric mechanism replace X95's chosen sextic potential and quadratic transformer, and is its logarithmic clock robust to ordinary elastic perturbations? A sliding mass with transverse coordinate q and rest axial length L=1 drives an ideal lossless geometric transformer g(q)=sqrt(1+q^2)-1, the extension of an initially perpendicular link. Attach an elastic element to this output and a semi-infinite string with outgoing-wave impedance c (no incoming wave). Fixed ideal guide reactions do no work but can exchange momentum. All coordinates, energy and time nondimensionalized with L, mass M and elastic energy scale; numerical M=L=1. Restoring energy V=2^(r-1)*g^r/r + epsilon*g^2, r>1. Radiation force is -c*g'(q)^2*qdot and elastic force -V'(q). Exact energy accounting: E= qdot^2/2+V, E_dot=-c*g'^2*qdot^2, radiated energy W_dot=c*g'^2*qdot^2, E+W=E(0). This is an autonomous open oscillator embedded in a conservative oscillator+string system, not a closed finite oscillator. No arithmetic, golden ratio, zeta frequencies or prescribed pulses input. The generalized power-law elastic element is investigator-selected; r=2 ordinary Hooke spring, r=2.5 Hertz-like potential as control, r=3 quadratic extension-force element; coefficients normalized only to compare their small-amplitude restoring terms, not fitted.

## Prediction before numerical comparison

Geometry fixes g=q^2/2+O(q^4) and g'=q+O(q^3), hence V=q^(2r)/(2r)+epsilon*q^4/4+higher orders (fractional powers use |q|). Damping is c*q^2*qdot to leading order. Only r=3, epsilon=0 matches X95's scaling q(t)->a*q(a^2*t): its limiting half-interval ratio is R=exp(2*pi*c/(3*sqrt(12-c^2))) for 0<c<sqrt(12). This follows by rescaling small amplitude or crossing velocity, then continuous dependence on the X95 limiting crossing orbit with transverse zero crossing; all finite-amplitude corrections vanish as q->0. For r=3 a lower-order ordinary spring with any epsilon>0 dominates when q^2 is small compared to epsilon (energy crossover q^2~3epsilon/2). For r<3 (or the epsilon>0 r=3 mixture), normalized damping over a half cycle is proportional to A^(3-r) with A the amplitude (effective r=2 in the mixture); it tends to zero, fractional energy loss per cycle tends to zero, and consecutive interval ratios approach one, not a nontrivial logarithmic clock. This is a small-amplitude scaling argument conditional on continued oscillations; for r<3 the weak-damping limit has a transverse conservative crossing, giving repeated small-amplitude crossings. For r>3 damping becomes relatively stronger; finite-horizon stopping alone is not evidence of permanent cessation. An ordinary linear spring in extension is symmetry-allowed, so the matched exponent is not protected by the link geometry. This is a mechanism-specific discriminator, not a universal impossibility theorem. Experimental prediction: add an arbitrarily weak ordinary extension spring in parallel and wait below the amplitude crossover; logarithmic interval spacing drifts toward zero, even with passive energy conservation.

## Executed experiment

Direct integration in physical time (no resetting or rescaling at crossings, unlike X95), RK4 plus outgoing-energy quadrature; step chosen from instantaneous energy estimate and time cap, not crossing timing. 29 configurations at two resolutions, 16 seeded random power-law/material controls, no-radiation control, three weak ordinary-spring perturbations and three initial speeds at c=1. 5,832,076 integration steps per complete experiment; complete experiment executed twice with identical JSON, then rerun to prepare this checkpoint. Maximum normalized global energy residual 1.9538896472754315e-10, maximum relative refinement difference across measured durations and crossing speeds 7.53803774955486e-9. All assertions passed. At r=3,c=1,eps=0,v0=.3, half interval ratio evolves 1.7454467 -> 1.8803986394 versus predicted 1.8803988026; independent unreset physical-time check. c=.5 and 1.5 last ratios 1.35720314 and 2.73495444 vs predictions 1.35730202 and 2.73495467. Ordinary r=2 and Hertz-like r=2.5 at c=.5 drift 1.08733841->1.03158987 and 1.17891939->1.08372982. At c=1,r=3, ordinary extension spring eps=.001 changes last ratio from 1.88039864 to 1.07647479, eps=.01 to 1.05993897, eps=.1 to 1.04879791. Some randomized near-matched exponents show apparently persistent ratios over finite windows, a false-positive risk. Several r>3 runs reach step or time caps; these are censored, not proofs of no subsequent crossing.

Limitations: ideal geometric transformer with fixed guide and prescribed elastic material law, no freely moving support, no microscopic reason for r=3 or epsilon=0, no independent integrator or discretized string, no lab validation or peer audit. Global energy residual does not bound tiny remaining oscillator energy, hence separate crossing speed and duration refinement checks. No arithmetic spectrum emerged; material coupling remains continuously variable. Not a substantial new fundamental law or decisive falsification of broad RH physical hypothesis; no user notification warranted. Next distinct investigation: test whether a symmetry-protected elastic soft mode can eliminate the allowed lower-order term, or move to autonomous multi-mode scattering whose scale law does not depend on a selected nonlinear material exponent. Keep prior evidence and assignments.

## Reproduce

Save code as x96.js, run node x96.js; full individual crossing data are regenerated.

```javascript
function experiment(){
  function run(r,c,eps,v0,h){
    const g=q=>q*q/(Math.hypot(1,q)+1), gp=q=>q/Math.hypot(1,q);
    const V=q=>Math.pow(2,r-1)/r*Math.pow(g(q),r)+eps*g(q)**2;
    const f=(q,v)=>-(Math.pow(2,r-1)*Math.pow(g(q),r-1)+2*eps*g(q))*gp(q)-c*gp(q)**2*v;
    const P=(q,v)=>c*gp(q)**2*v*v;
    const E0=v0*v0/2;
    let q=0,v=v0,t=0,w=0,n=0,bal=0,rows=[];
    while(t<1e8&&rows.length<24&&n<500000){
      const E=v*v/2+V(q);
      const A=Math.pow(2*r*E,1/(2*r));
      const dt=Math.min(h/Math.max(1e-30,A**(r-1)+Math.sqrt(eps)*A+c*A*A),.02*(1+t),1e8-t);
      const a=f(q,v),q2=q+dt*v/2,v2=v+dt*a/2,b=f(q2,v2),q3=q+dt*v2/2,v3=v+dt*b/2,d=f(q3,v3),q4=q+dt*v3,v4=v+dt*d,e=f(q4,v4);
      const Q=q+dt*(v+2*v2+2*v3+v4)/6, VV=v+dt*(a+2*b+2*d+e)/6, W=w+dt*(P(q,v)+2*P(q2,v2)+2*P(q3,v3)+P(q4,v4))/6;
      if(q*Q<0){
        const a0=q/(q-Q),tc=t+a0*dt,vc=v+a0*(VV-v);
        const dur=tc-(rows.length?rows.at(-1).t:0);
        rows.push({t:tc,dur,v:Math.abs(vc),ratio:rows.length?dur/rows.at(-1).dur:null});
      }
      t+=dt;q=Q;v=VV;w=W;n++;
      bal=Math.max(bal,Math.abs(v*v/2+V(q)+w-E0)/E0);
      if(!Number.isFinite(bal))throw Error("nonfinite");
    }
    return {r,c,eps,v0,n,bal,t,rows,stop:rows.length===24?"24 crossings":t>=1e8?"time horizon":"step limit"};
  }
  let cases=[[2,.5,0,.3],[2.5,.5,0,.3],[3,.5,0,.3],[3,1,0,.3],[3,1.5,0,.3],[3,1,.001,.3],[3,1,.01,.3],[3,1,.1,.3],[3.5,.5,0,.3],[4,.5,0,.3],[3,0,0,.3],[3,1,0,.05],[3,1,0,1]];
  let seed=9626;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  for(let i=0;i<16;i++)cases.push([1.8+2.1*rng(),.2+rng(),0,.05+.95*rng()]);
  let n=0,maxBalance=0,maxRefine=0;const results=[];
  for(const args of cases){
    const a=run(...args,.008),b=run(...args,.004);
    n+=a.n+b.n;maxBalance=Math.max(maxBalance,a.bal,b.bal);
    if(a.rows.length!==b.rows.length)throw Error("crossing count "+JSON.stringify({args,a:a.rows.length,b:b.rows.length}));
    for(let j=0;j<b.rows.length;j++)maxRefine=Math.max(maxRefine,Math.abs(a.rows[j].dur/b.rows[j].dur-1),Math.abs(a.rows[j].v/b.rows[j].v-1));
    const rr=b.rows.filter(z=>z.ratio!==null);
    results.push({...b,firstRatio:rr[0]?.ratio??null,lastRatio:rr.at(-1)?.ratio??null,exact:args[0]===3&&args[2]===0?Math.exp(2*Math.PI*args[1]/(3*Math.sqrt(12-args[1]**2))):null});
  }
  if(maxBalance>1e-6||maxRefine>1e-3)throw Error(JSON.stringify({maxBalance,maxRefine}));
  return {n,maxBalance,maxRefine,results};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Measured summary (fine-resolution final ratios, all cases)

```json
{
  "n": 5832076,
  "maxBalance": 1.9538896472754315e-10,
  "maxRefine": 7.53803774955486e-9,
  "results": [
    {
      "r": 2,
      "c": 0.5,
      "eps": 0,
      "v0": 0.3,
      "n": 26409,
      "bal": 7.30064157276426e-12,
      "t": 317.2737096952539,
      "crossings": 24,
      "firstRatio": 1.0873384095268115,
      "lastRatio": 1.03158987061329,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 2.5,
      "c": 0.5,
      "eps": 0,
      "v0": 0.3,
      "n": 30539,
      "bal": 4.180452280640642e-12,
      "t": 1057.0937253558736,
      "crossings": 24,
      "firstRatio": 1.1789193885626386,
      "lastRatio": 1.083729817960189,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 0.5,
      "eps": 0,
      "v0": 0.3,
      "n": 38661,
      "bal": 2.689977870081369e-12,
      "t": 28850.26139281374,
      "crossings": 24,
      "firstRatio": 1.2967922975668622,
      "lastRatio": 1.357203135661038,
      "exact": 1.3573020243900733,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0,
      "v0": 0.3,
      "n": 52185,
      "bal": 9.108454731195556e-13,
      "t": 35263469.214638926,
      "crossings": 24,
      "firstRatio": 1.7454467003835132,
      "lastRatio": 1.8803986393985668,
      "exact": 1.8803988026214895,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 1.5,
      "eps": 0,
      "v0": 0.3,
      "n": 46697,
      "bal": 4.315992008230296e-13,
      "t": 100000000,
      "crossings": 16,
      "firstRatio": 2.4970906315490375,
      "lastRatio": 2.7349544437356403,
      "exact": 2.7349546742598068,
      "stop": "time horizon"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0.001,
      "v0": 0.3,
      "n": 63650,
      "bal": 8.462366609920638e-13,
      "t": 138571.87532969035,
      "crossings": 24,
      "firstRatio": 1.7422263599194834,
      "lastRatio": 1.0764747858900785,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0.01,
      "v0": 0.3,
      "n": 66278,
      "bal": 6.948145762445772e-13,
      "t": 21344.135706780286,
      "crossings": 24,
      "firstRatio": 1.714682370381203,
      "lastRatio": 1.0599389749335495,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0.1,
      "v0": 0.3,
      "n": 68765,
      "bal": 4.1139930968054413e-13,
      "t": 3096.006891613959,
      "crossings": 24,
      "firstRatio": 1.5300660552400047,
      "lastRatio": 1.0487979063987727,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.5,
      "c": 0.5,
      "eps": 0,
      "v0": 0.3,
      "n": 79801,
      "bal": 1.9381101661824435e-12,
      "t": 100000000,
      "crossings": 10,
      "firstRatio": 1.4440891352583773,
      "lastRatio": 7.15107640321338,
      "exact": null,
      "stop": "time horizon"
    },
    {
      "r": 4,
      "c": 0.5,
      "eps": 0,
      "v0": 0.3,
      "n": 500000,
      "bal": 1.7193037117459022e-12,
      "t": 28818641.45538689,
      "crossings": 5,
      "firstRatio": 1.6301300695526832,
      "lastRatio": 4.761454956476758,
      "exact": null,
      "stop": "step limit"
    },
    {
      "r": 3,
      "c": 0,
      "eps": 0,
      "v0": 0.3,
      "n": 27761,
      "bal": 7.77094438180686e-12,
      "t": 171.80686347993725,
      "crossings": 24,
      "firstRatio": 1.000000000000076,
      "lastRatio": 1.0000000000000278,
      "exact": 1,
      "stop": "24 crossings"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0,
      "v0": 0.05,
      "n": 51131,
      "bal": 1.4255957525577399e-12,
      "t": 100000000,
      "crossings": 23,
      "firstRatio": 1.8357186827959102,
      "lastRatio": 1.8803987181449804,
      "exact": 1.8803988026214895,
      "stop": "time horizon"
    },
    {
      "r": 3,
      "c": 1,
      "eps": 0,
      "v0": 1,
      "n": 52658,
      "bal": 4.987121826616203e-13,
      "t": 13481535.003354853,
      "crossings": 24,
      "firstRatio": 1.620956816985328,
      "lastRatio": 1.8803983756656555,
      "exact": 1.8803988026214895,
      "stop": "24 crossings"
    },
    {
      "r": 3.829960036394186,
      "c": 0.5930103695020079,
      "eps": 0,
      "v0": 0.8302951375138946,
      "n": 500000,
      "bal": 1.197525091304295e-12,
      "t": 82377559.24574885,
      "crossings": 7,
      "firstRatio": 1.4557332922544284,
      "lastRatio": 15.353627148981005,
      "exact": null,
      "stop": "step limit"
    },
    {
      "r": 3.8735508085694166,
      "c": 0.9882746432442218,
      "eps": 0,
      "v0": 0.13228335808962582,
      "n": 500000,
      "bal": 1.442588678428917e-12,
      "t": 10320421.30588911,
      "crossings": 1,
      "firstRatio": null,
      "lastRatio": null,
      "exact": null,
      "stop": "step limit"
    },
    {
      "r": 2.863017145427875,
      "c": 0.728445750940591,
      "eps": 0,
      "v0": 0.4296697422279976,
      "n": 39181,
      "bal": 1.5035716316049657e-12,
      "t": 31866.473951509208,
      "crossings": 24,
      "firstRatio": 1.401990210881985,
      "lastRatio": 1.2763552461992598,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.0200925548560917,
      "c": 0.5598164662253111,
      "eps": 0,
      "v0": 0.7525360759580508,
      "n": 41348,
      "bal": 1.4901373946624427e-12,
      "t": 42544.318854219106,
      "crossings": 24,
      "firstRatio": 1.3014581395208455,
      "lastRatio": 1.4545465577251693,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.6482180655235426,
      "c": 0.2815515797585249,
      "eps": 0,
      "v0": 0.8853972549200989,
      "n": 98907,
      "bal": 2.4835014865726753e-12,
      "t": 100000000,
      "crossings": 20,
      "firstRatio": 1.1605098506905966,
      "lastRatio": 7.066824356417997,
      "exact": null,
      "stop": "time horizon"
    },
    {
      "r": 2.1094967883545905,
      "c": 1.1701803179923445,
      "eps": 0,
      "v0": 0.6483804710675031,
      "n": 30459,
      "bal": 1.0988744972571795e-12,
      "t": 721.1215821081026,
      "crossings": 24,
      "firstRatio": 1.2884749105257094,
      "lastRatio": 1.0495675284698769,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 2.966866569011472,
      "c": 0.995965030323714,
      "eps": 0,
      "v0": 0.9317591752740555,
      "n": 49513,
      "bal": 5.245640572464304e-13,
      "t": 2808383.818247492,
      "crossings": 24,
      "firstRatio": 1.6103594585051346,
      "lastRatio": 1.643760322291753,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 2.49739368930459,
      "c": 0.26020593619905413,
      "eps": 0,
      "v0": 0.5459187182364985,
      "n": 29396,
      "bal": 5.135615879289217e-12,
      "t": 359.42631939283785,
      "crossings": 24,
      "firstRatio": 1.0920901084784107,
      "lastRatio": 1.0641726380549097,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 1.9740506126778201,
      "c": 0.33895728159695865,
      "eps": 0,
      "v0": 0.14995724289910867,
      "n": 24746,
      "bal": 1.3009052138600331e-11,
      "t": 305.97763047285997,
      "crossings": 24,
      "firstRatio": 1.04398704718057,
      "lastRatio": 1.0225291872324913,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 2.803581628901884,
      "c": 0.298376500653103,
      "eps": 0,
      "v0": 0.41177670015022155,
      "n": 31764,
      "bal": 4.570272700399403e-12,
      "t": 950.5811589418566,
      "crossings": 24,
      "firstRatio": 1.1368287692272223,
      "lastRatio": 1.1222246192386305,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.0955499534262345,
      "c": 0.4295093075372279,
      "eps": 0,
      "v0": 0.25538655821001155,
      "n": 39664,
      "bal": 3.1878212773707545e-12,
      "t": 48828.90932940442,
      "crossings": 24,
      "firstRatio": 1.2743335998157568,
      "lastRatio": 1.4839622933005276,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 2.8722579966299238,
      "c": 0.31313484120182694,
      "eps": 0,
      "v0": 0.05723847162444145,
      "n": 31418,
      "bal": 7.764774754802826e-12,
      "t": 4170.17914145398,
      "crossings": 24,
      "firstRatio": 1.1632555177751336,
      "lastRatio": 1.1379700343294576,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.880647389427759,
      "c": 0.9579190395772457,
      "eps": 0,
      "v0": 0.45414927337551486,
      "n": 500000,
      "bal": 7.823985169731364e-13,
      "t": 11521575.24733871,
      "crossings": 3,
      "firstRatio": 2.8385772985830746,
      "lastRatio": 77.2483733907214,
      "exact": null,
      "stop": "step limit"
    },
    {
      "r": 3.775171475345269,
      "c": 0.4836865840945393,
      "eps": 0,
      "v0": 0.665085039054975,
      "n": 306140,
      "bal": 1.5834939194879176e-12,
      "t": 100000000,
      "crossings": 8,
      "firstRatio": 1.3679764357764006,
      "lastRatio": 3.50420790327803,
      "exact": null,
      "stop": "time horizon"
    },
    {
      "r": 2.129141966602765,
      "c": 0.5465248621068894,
      "eps": 0,
      "v0": 0.5555581209133379,
      "n": 28528,
      "bal": 3.497450003738766e-12,
      "t": 379.04773608255294,
      "crossings": 24,
      "firstRatio": 1.1348693354256614,
      "lastRatio": 1.0447175747587345,
      "exact": null,
      "stop": "24 crossings"
    },
    {
      "r": 3.027898400835693,
      "c": 0.7149494165088981,
      "eps": 0,
      "v0": 0.4429033241933211,
      "n": 46195,
      "bal": 1.344458449246903e-12,
      "t": 949885.1182965339,
      "crossings": 24,
      "firstRatio": 1.4544492113017,
      "lastRatio": 1.6909005793327607,
      "exact": null,
      "stop": "24 crossings"
    }
  ]
}
```
