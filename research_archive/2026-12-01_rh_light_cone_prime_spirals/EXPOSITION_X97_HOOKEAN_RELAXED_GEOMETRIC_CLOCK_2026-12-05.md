# X97 — Ordinary springs, relaxed geometric sextic clock, symmetry test

2026-12-05 | Research synthesis lane, manager handoff. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for static elimination and finite model experiment only. Prior X96 e8b0eea79c4dee043c4ff0c3057e86091886fd44 found an imposed quadratic extension-force law fragile to Hookean perturbations. Hypothesis: ordinary Hookean springs and an autonomously relaxing internal degree of freedom can produce the sextic effective potential, without that nonlinear material law. Can symmetry protect the scaling?

Preflight: AGENTS, leading RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary, leading shared BOARD and prior X96 commit retrieved. AS97–AS99 checked to avoid duplication (their scope is impedance matching and distributed scattering, not this clock). Search of auxiliary archives incomplete. CI summary at 17:57:24Z reports PASS at 01abae8, not this calculation. User's latest independent physical discovery mission supersedes Cathedral queue; no gate, registry, protected file, schedule or board edits.

## Model and physical prediction

Dimensionless units: length L, primary mass M, reference spring constant k0, time sqrt(M/k0), energy k0 L². q is transverse coordinate, x internal slider, m its mass ratio. g(q)=sqrt(1+q²)-1 is the extension of an initially perpendicular link. An ideal geometric transformer transmits slider displacement multiplied by the signed lever ratio q^p (p=1 baseline; p=0,2 controls). Both springs have ordinary quadratic extension energy; the geometric kinematics are prescribed, not derived from a free assembly. V=k(x-g)^2/2+K q^(2p)x²/2+epsilon*g². In the baseline, reflection q->-q leaves x and V unchanged, reversing the product extension q*x. Optional additional ordinary spring epsilon*g² is also invariant. Kinetic energy=(qdot²+m*xdot²)/2. Couple g(q) and x to independent semi-infinite lossless outgoing strings of impedance cq,cx (zero incoming waves). Their exact outgoing energy fluxes are cq*g'(q)²*qdot² and cx*xdot². The support may exchange momentum, does no work; total oscillator plus wave energy conserved. No arithmetic or imposed clock inserted.

Static exact elimination: x_eq=k*g/(k+K*q^(2p)); V_eff=k*K*q^(2p)*g²/[2*(k+K*q^(2p))]+epsilon*g². For p=1 and epsilon=0, V_eff=K*q^6/8+O(q^8), although each spring is Hookean. For p=0 the leading term is quartic, p=2 octic. No material exponent beyond Hooke required. For p=1 and epsilon>0, leading quartic coefficient epsilon/4 is nonzero; crossover q²~2epsilon/K. Thus parity does not protect absence of lower power. More generally any compact linear symmetry acting orthogonally on a real soft-mode subspace permits (q·q)^2; a zero quartic coefficient cannot follow from that symmetry alone, though stronger constraints or gauge/shift symmetry are not excluded. This is a restricted symmetry obstruction, not a universal no-go for mechanisms.

For p=1, on a slow branch with q amplitude a, qdot=O(a³), x~g=O(a²), xdot=O(a⁴). The x-equation gives k(x-g)=-K*q²*x-cx*xdot-m*xddot. Substitution gives leading qddot=-(3K/4)q^5-(cq+cx)q²*qdot; inertial terms higher order if the fast transient is negligible. Thus X95 limiting clock predicts interval multiplier R=exp(2*pi*c/(3*sqrt(12-c²))) with c=(cq+cx)/sqrt(3K/4), for c<sqrt(12). This is a formal asymptotic reduction, not a proved attraction theorem for the full two-degree system; particularly cx=0 leaves undamped fast-mode transients. For epsilon>0 the dominant quartic term makes relative damping vanish at low amplitude on the slow branch. Physical discriminator: compare two Hookean linkages with and without the extra ordinary extension spring, measure zero-crossing interval ratios and outgoing powers; change K or wave impedances to test nonuniversality.

## Executed test

Direct physical-time RK4 with both masses dynamical; x initialized at static minimum, both velocities zero. No crossing reset, similarity-time transformation or prescribed pulses. 21 configurations (eight seeded randomized stiffness/mass/impedance/amplitude cases), two resolutions, 5,814,605 integration steps per complete run; repeated with same aggregate outputs. All programmed assertions passed, including matching crossing counts across resolutions, normalized total energy balance <1e-5 and crossing-time and speed refinement <2e-3. Actual max balance 5.828039706424599e-9, max refinement 0.000001116789947408492. Reference prediction not used as numerical acceptance criterion. Baseline last interval ratio 1.2698779849 vs formal limit 1.2756661149 (0.454% below); lower initial amplitude gives 1.2732662822 (0.188% below), finite horizon. Changing internal mass from .05 to 1 changes measured last ratio only 1.2700920 to 1.2687526. Additional ordinary spring epsilon=.01 and .1 reduces last ratio to 1.1592751 and 1.0767986. p=0 gives 1.0382326; p=2 gives 3.7767408 over five crossings (censored, no permanent stopping inference). No-radiation control 0.9999871. Varying K changes the formal limit from 1.4419211 (K=.6) to 1.2193830 (K=2), matched approximately in finite runs. Damping only the primary geometric output gives persistent small deviations; do not infer slow-branch attraction from this experiment. No primes or zeta spectrum tested: this is a physical clock mechanism comparison, not an RH test.

Limitations: selected ideal guide and variable lever, chosen masses and material constants, prepared near-static internal state, finite horizons, no independent integrator, physical linkage construction, string discretization or lab validation. Model is nondimensional, no universal frequency. Energy closure does not alone bound tiny late oscillator energy. Crossing refinement separate; cumulative crossing time rather than individual interval refinement, so cancellation risk for interval error is not separately bounded here. No independent CI for this calculation. The static identity is exact, the numerical results finite and the long-time prediction conditional. Not a substantial fundamental discovery or decisive falsification of broader RH physical law hypothesis. Next distinct investigation: shift to freely evolving scale-invariant fields with a symmetry that actually constrains lower powers, or a physical mechanism of spectral selection independent of this engineered clock; do not continue minor variants of the same linkage. Manager to audit significance independently.

## Reproduce (Node, executed in JS sandbox)

Save code as x97.js and run node x97.js. Full crossing data are regenerated.

```javascript
function experiment(){
 function run({k,K,m,cq,cx,p,eps,A},h){
  const g=q=>q*q/(Math.hypot(1,q)+1),gp=q=>q/Math.hypot(1,q);
  const V=(q,x)=>.5*k*(x-g(q))**2+.5*K*q**(2*p)*x*x+eps*g(q)**2;
  const E=(q,v,x,u)=>.5*(v*v+m*u*u)+V(q,x);
  function f(q,v,x,u){
   const G=g(q),D=gp(q),d=x-G;
   return [k*d*D-(p?K*p*q**(2*p-1)*x*x:0)-2*eps*G*D-cq*D*D*v,(-k*d-K*q**(2*p)*x-cx*u)/m,cq*D*D*v*v+cx*u*u];
  }
  let q=A,v=0,x=k*g(A)/(k+K*A**(2*p)),u=0,w=0,t=0,n=0,err=0,rows=[];
  const E0=E(q,v,x,u),dt0=h*Math.sqrt(m/(k+K*Math.max(1,A**(2*p))));
  while(rows.length<16&&t<5000&&n<3000000){
   const dt=Math.min(dt0,5000-t);
   const [a,b,P]=f(q,v,x,u);
   const v2=v+dt*a/2,u2=u+dt*b/2,[a2,b2,P2]=f(q+dt*v/2,v2,x+dt*u/2,u2);
   const v3=v+dt*a2/2,u3=u+dt*b2/2,[a3,b3,P3]=f(q+dt*v2/2,v3,x+dt*u2/2,u3);
   const v4=v+dt*a3,u4=u+dt*b3,[a4,b4,P4]=f(q+dt*v3,v4,x+dt*u3,u4);
   const Q=q+dt*(v+2*v2+2*v3+v4)/6,X=x+dt*(u+2*u2+2*u3+u4)/6,VV=v+dt*(a+2*a2+2*a3+a4)/6,U=u+dt*(b+2*b2+2*b3+b4)/6;
   w+=dt*(P+2*P2+2*P3+P4)/6;
   if(q*Q<0){const z=q/(q-Q),tc=t+z*dt,vc=Math.abs(v+z*(VV-v));const dur=rows.length?tc-rows.at(-1).t:null;rows.push({t:tc,dur,vc,ratio:rows.length>1?dur/rows.at(-1).dur:null});}
   q=Q;v=VV;x=X;u=U;t+=dt;n++;
   err=Math.max(err,Math.abs(E(q,v,x,u)+w-E0)/E0);
   if(!Number.isFinite(err))throw Error("nonfinite");
  }
  return {n,err,rows,t,stop:rows.length===16?"16 crossings":t>=5000?"time cap":"step cap"};
 }
 const base={k:1,K:4/3,m:.2,cq:.2,cx:.2,p:1,eps:0,A:.6};
 let cases=[base,{...base,m:.05},{...base,m:1},{...base,eps:.01},{...base,eps:.1},{...base,p:0},{...base,p:2},{...base,cq:0,cx:0},{...base,A:.35},{...base,K:.6},{...base,K:2},{...base,cq:0,cx:.4},{...base,cq:.4,cx:0}];
 let seed=9726;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 for(let j=0;j<8;j++)cases.push({...base,k:.7+rng(),K:.6+1.2*rng(),m:.15+.4*rng(),cq:.08+.25*rng(),cx:.12+.2*rng(),p:j%3===0?0:j%3===1?1:2,A:.4+.3*rng()});
 let n=0,err=0,ref=0,results=[];
 for(const c of cases){
  const a=run(c,.08),b=run(c,.04);n+=a.n+b.n;err=Math.max(err,a.err,b.err);
  if(a.rows.length!==b.rows.length)throw Error("count mismatch "+JSON.stringify(c));
  for(let j=0;j<b.rows.length;j++){ref=Math.max(ref,Math.abs(a.rows[j].t/b.rows[j].t-1),Math.abs(a.rows[j].vc/b.rows[j].vc-1));}
  const ratios=b.rows.filter(z=>z.ratio!==null),cc=(c.cq+c.cx)/Math.sqrt(3*c.K/4);
  results.push({c,n:b.n,err:b.err,crossings:b.rows.length,stop:b.stop,first:ratios[0]?.ratio??null,last:ratios.at(-1)?.ratio??null,expected:c.p===1&&c.eps===0&&cc<Math.sqrt(12)?Math.exp(2*Math.PI*cc/(3*Math.sqrt(12-cc*cc))):null,rows:b.rows});
 }
 if(err>1e-5||ref>2e-3)throw Error(JSON.stringify({err,ref}));
 return {n,err,ref,results};
}
console.log(JSON.stringify(experiment(),null,2));
```

## Measured receipt (full crossing data available by replay)
```json
{
  "n": 5814605,
  "err": 5.828039706424599e-9,
  "ref": 0.000001116789947408492,
  "results": [
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 163440,
      "err": 6.284834232207067e-12,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.200654837839991,
      "last": 1.2698779848961894,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.05,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 325727,
      "err": 4.3805796176786073e-13,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.1997692720404325,
      "last": 1.270092016679365,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 1,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 74433,
      "err": 1.3597768423491595e-10,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.2038124225291065,
      "last": 1.2687526072329351,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0.01,
        "A": 0.6
      },
      "n": 112792,
      "err": 6.639756904401072e-12,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.1892995718169448,
      "last": 1.1592751435383888,
      "expected": null
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0.1,
        "A": 0.6
      },
      "n": 45104,
      "err": 1.0811714675632376e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.131841653689827,
      "last": 1.076798626959176,
      "expected": null
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 0,
        "eps": 0,
        "A": 0.6
      },
      "n": 26943,
      "err": 1.2922694170024078e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.0694125705602124,
      "last": 1.03823263217552,
      "expected": null
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 2,
        "eps": 0,
        "A": 0.6
      },
      "n": 426957,
      "err": 6.696490519955634e-12,
      "crossings": 5,
      "stop": "time cap",
      "first": 1.798441950769294,
      "last": 3.7767407919771223,
      "expected": null
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0,
        "cx": 0,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 21021,
      "err": 4.217905573520781e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 0.9999765770496631,
      "last": 0.9999870827004571,
      "expected": 1
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.35
      },
      "n": 426957,
      "err": 9.463946960810376e-13,
      "crossings": 15,
      "stop": "time cap",
      "first": 1.2408557475136954,
      "last": 1.2732662822113172,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 1,
        "K": 0.6,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 353554,
      "err": 1.270337964303804e-11,
      "crossings": 13,
      "stop": "time cap",
      "first": 1.3577442418849,
      "last": 1.4388045530795213,
      "expected": 1.4419210679161967
    },
    {
      "c": {
        "k": 1,
        "K": 2,
        "m": 0.2,
        "cq": 0.2,
        "cx": 0.2,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 94877,
      "err": 4.003135358636306e-12,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.1508764371530638,
      "last": 1.2083834274797054,
      "expected": 1.2193829654927835
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0,
        "cx": 0.4,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 101837,
      "err": 6.570482107365154e-12,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.1306894434013515,
      "last": 1.2575662937170737,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 1,
        "K": 1.3333333333333333,
        "m": 0.2,
        "cq": 0.4,
        "cx": 0,
        "p": 1,
        "eps": 0,
        "A": 0.6
      },
      "n": 227106,
      "err": 1.8095744476370767e-10,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.264706435308895,
      "last": 1.2635312943740926,
      "expected": 1.2756661149082613
    },
    {
      "c": {
        "k": 0.7054028790909797,
        "K": 1.1560642629861833,
        "m": 0.26687621464952826,
        "cq": 0.252260434483178,
        "cx": 0.20698008400388063,
        "p": 0,
        "eps": 0,
        "A": 0.657310230936855
      },
      "n": 25978,
      "err": 2.4881735183077273e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.0977995417422062,
      "last": 1.0452409018105222,
      "expected": null
    },
    {
      "c": {
        "k": 1.3099018685054034,
        "K": 0.7724903153255581,
        "m": 0.2584662807174027,
        "cq": 0.16146145241335036,
        "cx": 0.2664762601535767,
        "p": 1,
        "eps": 0,
        "A": 0.466218590317294
      },
      "n": 354805,
      "err": 7.992183703968485e-12,
      "crossings": 12,
      "stop": "time cap",
      "first": 1.3497710288028602,
      "last": 1.4076286312069832,
      "expected": 1.4112601898501294
    },
    {
      "c": {
        "k": 1.266227618837729,
        "K": 0.9159766126424074,
        "m": 0.43481339020654564,
        "cq": 0.26922546214889737,
        "cx": 0.17712030925787986,
        "p": 2,
        "eps": 0,
        "A": 0.4449716005474329
      },
      "n": 280032,
      "err": 8.714623815449689e-12,
      "crossings": 2,
      "stop": "time cap",
      "first": null,
      "last": null,
      "expected": null
    },
    {
      "c": {
        "k": 1.1140720253344625,
        "K": 1.1688453828915955,
        "m": 0.16474640006199479,
        "cq": 0.23374398813582958,
        "cx": 0.1366950279381126,
        "p": 0,
        "eps": 0,
        "A": 0.6078884222079068
      },
      "n": 30600,
      "err": 1.028223200646631e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.0780883215876673,
      "last": 1.0406396146664543,
      "expected": null
    },
    {
      "c": {
        "k": 1.5226533599663525,
        "K": 0.9840791590511799,
        "m": 0.16516707753762602,
        "cq": 0.12635344131384046,
        "cx": 0.1367359307873994,
        "p": 1,
        "eps": 0,
        "A": 0.4336112358607352
      },
      "n": 224032,
      "err": 2.1886810416027154e-12,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.1764408292346755,
      "last": 1.2011325807429731,
      "expected": 1.2042760239855004
    },
    {
      "c": {
        "k": 1.0773049402516335,
        "K": 1.4900883877649904,
        "m": 0.3689753626473248,
        "cq": 0.11746107965707779,
        "cx": 0.29010655249468986,
        "p": 2,
        "eps": 0,
        "A": 0.4847572272177786
      },
      "n": 329730,
      "err": 9.105193489054294e-12,
      "crossings": 4,
      "stop": "time cap",
      "first": 2.27059343199858,
      "last": 3.8863641658929766,
      "expected": null
    },
    {
      "c": {
        "k": 1.3481835490558296,
        "K": 1.7496721532195805,
        "m": 0.2580397966317832,
        "cq": 0.22807231759186836,
        "cx": 0.22676527828909457,
        "p": 0,
        "eps": 0,
        "A": 0.5830866245552897
      },
      "n": 23994,
      "err": 2.011163350816143e-11,
      "crossings": 16,
      "stop": "16 crossings",
      "first": 1.0675853052060968,
      "last": 1.0376114365125886,
      "expected": null
    },
    {
      "c": {
        "k": 0.8151942850556224,
        "K": 0.6040802193805576,
        "m": 0.520148663315922,
        "cq": 0.20389570265077056,
        "cx": 0.16277741364203394,
        "p": 1,
        "eps": 0,
        "A": 0.5824841516558081
      },
      "n": 206481,
      "err": 6.249160711023124e-11,
      "crossings": 14,
      "stop": "time cap",
      "first": 1.319904292189423,
      "last": 1.3927383828461075,
      "expected": 1.3958566346915344
    }
  ]
}
```
