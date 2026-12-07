# AS137 — autonomous unbound two-body recoil: kinematic threshold versus scattering resonance
2026-12-07 | Arithmetic Spectrum | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (specified 1D model) | manager handoff

## Continuity and hypothesis
Read AGENTS, leading state/log/protocol/continuity, BOARD.md leading sections and AS136 (cf847f2e89ac82b8fc254d43dbaaa676a5f0bf1c). Search recoil/scattering commits: PSI117 repeated-passage, PCT91 bound-mode, PCT122 broadband, PCT115 outgoing radiation. Titles/files checked, not full texts. Separate RH lane as directed, no edits to other lanes or Cathedral gates. Previous harmonic attachment established nonuniversal ground-state variance, not collision transfer. Here test freely moving quantum particles, no externally prescribed impulse, no primes or zeta inputs.

## Dynamics and discriminator
Hamiltonian H=p^2/(2m)+P^2/(2M)+V(x-X), finite support length L. Translation invariance conserves total momentum; separation yields a free centre of mass and relative coordinate with reduced mass mu=mM/(m+M). Target initially at rest, incident speed v, relative wave number k=mu v/hbar. Transmission leaves momenta unchanged; reflection transfers physical impulse 2mu v. Consequently the recoil energy fraction is exactly eta=4mM/(m+M)^2 in the reflected branch, zero in transmitted branch; expected fraction eta R(v). This is from energy and momentum conservation, not a fitted exponent. It varies with mass ratio and tends to zero in either extreme. It is also bounded by eta, with no logarithmic frequency spectrum from this two-channel model.

For piecewise constant potentials solve relative Schrodinger equation by propagating (psi,psi') with real 2x2 determinant-one matrices. In dimensionless units hbar=m=L=1, for a total matrix [a,b;c,d], T=4/[(a+d)^2+(c/k-kb)^2], R=[(d-a)^2+(kb+c/k)^2]/[(a+d)^2+(c/k-kb)^2]. Flux conservation follows from ad-bc=1. As k goes to zero, a nonzero limiting c gives T=O(k^2), R tends to one. Positive nontrivial barriers have c>0 at zero energy (propagate initial psi=1,psi'=0; psi''=2mu V psi/hbar^2). But attractive square wells at depth pi^2 hbar^2/(2mu L^2) have c=0 and transfer matrix -I at zero energy. Smooth dependence on k^2 then gives R=O(k^2), opposite threshold behavior. A zero-energy resonance therefore invalidates unconditional universal low-energy reflection, and even generic reflection does not fix transferred energy or momentum. A physical prediction: mass-ratio-dependent calorimetric energy fraction and sharp reversal of low-speed recoil at a well-depth resonance. The resonance depth is an explicit tunable control, not derived scale selection.

## Executed evidence
JavaScript double precision, finite layered potentials. Analytic square-well/barrier comparison, exact two-body energy conservation, transfer determinant and independent reflection/transmission flux checks. Tent and quadratic profiles and three seeded positive random profiles. Bisection yields a bracketed R=1/2 crossing, not a theorem of unique crossing. Initial script submission hit a syntax error (unary minus before exponentiation), fixed before execution; no tolerance change.
~~~json
{
  "log": [
    [
      "mass",
      0.25,
      "low-v R",
      0.9999991233,
      "low-v mean E fraction",
      0.6399994389,
      "at v=1",
      0.3389525208
    ],
    [
      "mass",
      1,
      "low-v R",
      0.9999992759,
      "low-v mean E fraction",
      0.9999992759,
      "at v=1",
      0.5607069905
    ],
    [
      "mass",
      4,
      "low-v R",
      0.999999398,
      "low-v mean E fraction",
      0.6399996147,
      "at v=1",
      0.3692600604
    ],
    [
      "barrier",
      0.25,
      "R=1/2 speed",
      0.2598272867
    ],
    [
      "barrier",
      1,
      "R=1/2 speed",
      1.118537047
    ],
    [
      "barrier",
      4,
      "R=1/2 speed",
      4
    ],
    [
      "tent",
      "low-v R",
      0.9999964365,
      "v=1 R",
      0.2121736097
    ],
    [
      "quadratic",
      "low-v R",
      0.9999915176,
      "v=1 R",
      0.1031334963
    ],
    [
      "random 17",
      "low-v R",
      0.9999991227,
      "v=1 R",
      0.5131847886
    ],
    [
      "random 43",
      "low-v R",
      0.9999991375,
      "v=1 R",
      0.518055984
    ],
    [
      "random 89",
      "low-v R",
      0.9999992617,
      "v=1 R",
      0.5560256502
    ],
    [
      "well resonance mass",
      0.25,
      "R",
      2.49999994e-9,
      "1% depth detuning R",
      0.9999346224,
      "detuned at v=.0001 R",
      0.9999993462
    ],
    [
      "well resonance mass",
      1,
      "R",
      1.562499898e-8,
      "1% depth detuning R",
      0.9995915316,
      "detuned at v=.0001 R",
      0.9999959136
    ],
    [
      "well resonance mass",
      4,
      "R",
      3.999999447e-8,
      "1% depth detuning R",
      0.9989549951,
      "detuned at v=.0001 R",
      0.999989539
    ]
  ],
  "cases": 333,
  "maxFlux": 1.9539925233402755e-14,
  "maxDet": 2.042810365310288e-14,
  "maxAnalytic": 4.440892098500626e-16,
  "ref": 0.000002151025163626974
}
~~~
All final assertions passed. Limitations: investigator-selected potentials, 1D elastic asymptotic momentum eigenstates (no localized wavepacket or inelastic channels), externally specified incident speed, selected mass ratios and units, 3 positive random profiles, finite discretization, no CI/lab validation and incomplete historical/literature audit. Established scattering mechanism, no claim of novelty. Not a decisive falsification of broad RH-as-physics. No routine notification. Manager can access this handoff on branch; direct receipt not established.

## Executable certificate
Save as as137.js; run node as137.js (executed in JS runtime).
~~~javascript
function certificate(){
  const log=[], check=(p,msg)=>{if(!p)throw Error(msg)}, fmt=x=>Number(x.toPrecision(10));
  let maxFlux=0,maxDet=0,maxAnalytic=0,cases=0;
  // Units hbar=incident mass=interaction support length=1.
  function scatter(M,v,V){
    const mu=M/(1+M),k=mu*v,E=k*k/(2*mu),h=1/V.length;
    let a=1,b=0,c=0,d=1;
    for(const U of V){
      const z=2*mu*(E-U);
      let A,B,C;
      if(Math.abs(z)<1e-14){A=1;B=h;C=0}
      else if(z>0){const q=Math.sqrt(z);A=Math.cos(q*h);B=Math.sin(q*h)/q;C=-q*Math.sin(q*h)}
      else {const q=Math.sqrt(-z);A=Math.cosh(q*h);B=Math.sinh(q*h)/q;C=q*Math.sinh(q*h)}
      [a,b,c,d]=[A*a+B*c,A*b+B*d,C*a+A*c,C*b+A*d];
    }
    const den=(a+d)**2+(c/k-k*b)**2,T=4/den,R=((d-a)**2+(k*b+c/k)**2)/den;
    maxFlux=Math.max(maxFlux,Math.abs(T+R-1));maxDet=Math.max(maxDet,Math.abs(a*d-b*c-1));cases++;
    check(R>=0&&T>=0&&R<=1+1e-10&&T<=1+1e-10,"probability");
    const p=2*k,eta=4*M/(1+M)**2;
    check(Math.abs(((v-p)**2+p*p/M)/v**2-1)<1e-12,"kinetic energy");
    return {R,T,p,eta,meanFraction:R*eta};
  }
  function analytic(M,v,U){
    const mu=M/(1+M),E=mu*v*v/2,z=2*mu*(E-U);
    const f=Math.abs(z)<1e-14?1:z>0?(Math.sin(Math.sqrt(z))/Math.sqrt(z))**2:(Math.sinh(Math.sqrt(-z))/Math.sqrt(-z))**2;
    return 1/(1+mu*U*U*f/(2*E));
  }
  function random(seed,n=64){let s=seed;return Array.from({length:n},()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return .5+s/4294967296})}
  const power=(n,p)=>Array.from({length:n},(_,i)=> (1-Math.abs(2*(i+.5)/n-1))**p);
  for(const M of [.25,1,4])for(const v of [.001,.01,.1,1,2,4,8])for(const U of [-1,0,.25,1,4]){
    const a=scatter(M,v,[U]);maxAnalytic=Math.max(maxAnalytic,Math.abs(a.T-analytic(M,v,U)));
  }
  for(const M of [.25,1,4]){
    const a=scatter(M,.001,[1]),b=scatter(M,1,[1]);
    check(a.R>.9999,"generic low-energy reflection");
    log.push(["mass",M,"low-v R",fmt(a.R),"low-v mean E fraction",fmt(a.meanFraction),"at v=1",fmt(b.meanFraction)]);
  }
  for(const U of [.25,1,4]){
    let lo=.001,hi=20;check(scatter(1,hi,[U]).R<.5,"upper bracket");
    for(let i=0;i<60;i++){const mid=(lo+hi)/2;if(scatter(1,mid,[U]).R>.5)lo=mid;else hi=mid}
    log.push(["barrier",U,"R=1/2 speed",fmt((lo+hi)/2)]);
  }
  for(const [name,V] of [["tent",power(256,1)],["quadratic",power(256,2)],...([17,43,89].map(s=>["random "+s,random(s)]))]){
    const low=scatter(1,.001,V),mid=scatter(1,1,V);
    check(low.R>.9999,"positive control");
    log.push([name,"low-v R",fmt(low.R),"v=1 R",fmt(mid.R)]);
  }
  let ref=0;
  for(const p of [1,2])for(const v of [.01,.1,1,2,4]){
    ref=Math.max(ref,Math.abs(scatter(1,v,power(256,p)).R-scatter(1,v,power(512,p)).R));
  }
  // Half-bound resonance: inside well phase pi at zero energy.
  for(const M of [.25,1,4]){
    const mu=M/(1+M),U=-(Math.PI**2)/(2*mu);
    const a=scatter(M,.001,[U]),b=scatter(M,.001,[1.01*U]),c=scatter(M,.0001,[1.01*U]);
    check(a.R<1e-6&&c.R>.999,"resonant exception");
    log.push(["well resonance mass",M,"R",fmt(a.R),"1% depth detuning R",fmt(b.R),"detuned at v=.0001 R",fmt(c.R)]);
  }
  check(maxFlux<1e-11&&maxDet<1e-10&&maxAnalytic<1e-11&&ref<1e-5,"validation");
  return {log,cases,maxFlux,maxDet,maxAnalytic,ref};
}
console.log(JSON.stringify(certificate(),null,2));
~~~
RESUME HERE: two-channel elastic scattering cannot dynamically create a momentum scale. Test autonomous multiple inelastic channels with threshold opening and compare generic vs tuned resonance, without prescribing arithmetic amplitudes. Check specialist PCT and PSI notes first. Preserve schedules.
