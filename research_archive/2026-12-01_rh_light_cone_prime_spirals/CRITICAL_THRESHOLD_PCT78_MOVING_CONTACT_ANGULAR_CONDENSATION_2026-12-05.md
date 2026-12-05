# PCT78 — autonomous moving contact, conserved angular momentum and wave condensation
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytical statements and local numerical receipts; P1/G1 OPEN. Manager M78 handoff, no notification.

Preflight: retrieved PCT77 91a9e956b4fbf3121149d4db1177283c1fbffc4d (quantum contact parity), PCT76 01b3be185dc7d5121e9812d9ab1e188caac4a954, root AGENTS, state/log/protocol/continuity heads, BOARD M78 tail, CRITICAL_THRESHOLD main tail incl PCT49. Latest orchestrator PASS 47452196453 (not this experiment). M78 asks independently evolving contact position/work. PCT49 uses fixed nodal ports; PCT77 uses internal quantum parity and gap. M78 manager rotor loses angular momentum to polarized outgoing waves; here receiver is a scalar joint-rotation invariant, so angular momentum redistributes internally without flux of that charge, and contact angle follows reciprocal torque. P-Z9/10 classical contacts are mentioned in PCT77, but full auxiliary archives not retrieved and no exhaustive novelty review. Related established physics: dissipation-induced instability (Krechetnikov and Marsden, Rev Mod Phys 79 519, https://doi.org/10.1103/RevModPhys.79.519) and rotational superradiance (https://doi.org/10.1103/PhysRevResearch.2.042009). No claim to discovery priority. No Cathedral gates, queue, workflows, board or schedules modified.

Hypothesis: a freely evolving reciprocal contact and passive radiation can convert rotor energy into a rotating coherent wave while selecting a threshold dynamically, not from imposed arithmetic or a fixed driving frequency. Model a rotor with inertia I and angle theta, a mass-normalized pair q of degenerate standing wave coordinates with velocity p, bare frequency w, radial anharmonicity l>=0. n=(cos theta,sin theta), t=(-sin theta,cos theta), a=n dot q, b=t dot q, c=n dot p, d=t dot p, o=theta'. Potential V=w²|q|²/2+l|q|⁴/4+k a²/2, k>0. Rotor contact drives endpoint a of an ideal scalar semi-infinite nondispersive string of positive impedance eta, no incoming radiation. Endpoint reaction -eta a' follows outgoing d'Alembert solution, so radiation flux eta a'², and total field-plus-rotor energy conserved with string energy (assuming compatible initial outgoing field). Work from moving contact included via chain rule. No separate prescribed time dependence. Joint rotation of q and theta leaves a invariant and string scalar unchanged, so string carries zero of this particular Noether charge; not a claim about angular momentum of actual spatially rotating EM radiation. Physical q has units sqrt(mass)*length, I units mass*length², w inverse time, k inverse time², eta inverse time, l inverse time²/q². All numerical units chosen independently; no prime or zeta input.

Exact equations: a'=c+o b, b'=d-o a, c'=-(w²+l r²)a-F+o d, d'=-(w²+l r²)b-o c, I o'=-F b, F=k a+eta a', r²=a²+b². E=(|p|²+I o²+w²r²+k a²)/2+l r⁴/4; E'=-eta a'². J=I o+a d-b c; J'=0 by substitution (the reciprocal torque cancels internal wave torque). Radiation energy integrated independently. Cauchy-Schwarz gives kinetic energy >=J²/[2(I+r²)] with equality p=o Rq, o=J/(I+r²), where R is +90 degree rotation. For J>0 the constrained global energy minimum has a=0 and r²=s minimizing J²/[2(I+s)]+w²s/2+l s²/4. Strict convexity for J>0. For J<=I w, s=0; otherwise unique s>0 solves (I+s)sqrt(w²+l s)=J. This minimum is a relative equilibrium rotating at o=sqrt(w²+l s), a'=0; it is exact, not an assumed attractor. Harmonic case l=0,w>0 gives s=J/w-I, o=w; threshold Jc=I w, Ec=I w²/2 for the pure rotor preparation. The coefficient 1/2 in ordinary kinetic energy has no RH significance. Pure quartic w=0,l>0 has no positive threshold. Changes to I,w vary dimensional threshold; anharmonicity changes final frequency and energy partition. No universal exponent/energy fraction.

Linear onset about the exact q=0 rotor with o=J/I: in corotating coordinates linear equation for a,b has Coriolis terms -2o b', +2o a' and diagonal spring terms A+k,A with A=w²-o², damping eta a'. Characteristic polynomial x⁴+eta x³+[2(w²+o²)+k]x²+eta A x+A(A+k). For 0<o<w, eta,k>0, Routh-Hurwitz inequalities hold: B=2(w²+o²)+k>A, and B A>A²+A(A+k) since B-(2A+k)=4o²>0. Hence all transverse eigenvalues strictly stable. For o>w, coefficient eta A<0 rules out all roots in closed left half-plane (such real monic polynomials factor into linear/quadratic factors with nonnegative coefficients); at least one growing mode. This is a local dissipative instability result, not global basin convergence, not valid for eta=0 or equality o=w. In undamped case o²>w²+k, the biquadratic has two distinct negative squared roots: positive sum coefficient, positive product and positive discriminant; small seed may oscillate without growth. Exact zero seed remains zero even above threshold. No spontaneous wave creation out of exact classical zero.

Executed V8 JavaScript: 19 RK4 integrations at T=600, 3 baseline paired refinements, 4 random independently chosen material sets with paired low/high J, quadratic+quartic and pure quartic controls, no radiation and disconnected controls. Initial seed identical in mass-normalized corotating variables; total J imposed only as initial conserved mechanical charge, not final omega. Baseline w=I=1 at J=.7,1.15,1.6: final wave norm squared approximately 0,.15,.6; rotor angular velocity .7,1,1. Radiated fractions .000974,.017108,.140550 respectively (depend on initial energy). At J=1.6, eta=0 peak wave norm squared .0007854; disconnected .0007653. Anharmonic l=.8 at J=1.6 gives s=.394814664, o=1.147105806; pure quartic at J=.7 gives s=.340736796, o=.522100984 (finite amplitude despite no harmonic threshold). Random harmonic threshold I*w spans approximately .5661..1.3086. Maximum sampled relative energy accounting and angular momentum discrepancy 3.6309530363468856e-11, 4.913000561934666e-11; max absolute final s and omega discrepancy in dissipative cases 1.9537371720446117e-11, 2.485900374438188e-12. All final assertions executed. No interval enclosure. First connector file-fetch request used wrong argument name and was corrected before reading; no experimental tolerance changed.

Physical discriminator: independently calibrate rotor inertia and twofold wave frequency, measure local contact displacement and torque as well as outgoing scalar line power; release rotor with small known wave seed. Across threshold compare growth versus damping, total angular charge, onset Jc and saturated rotor speed, alter w/I and radial nonlinearity. Distinguish true internal reciprocal locking from externally imposed rotation. Predictions depend on ideal degenerate wave pair, chosen pinning potential, linear scalar outgoing line with no incoming wave, finite observation, initial material and seed choices; no independent laboratory validation, general basin theorem, higher modes, receiver bandwidth or arithmetic spectrum. The mechanism is related to established rotational superradiance; not a substantial fundamental discovery or decisive falsification of the broad RH-physics hypothesis. Do not extrapolate the single mode to a logarithmic clock. Next distinct step: inspect whether a microscopic spatially extended reciprocal waveguide with moving contact produces selection among many independent modes through conserved charge, rather than imposing a single mode pair; compare independently measured frequency per angular charge and generic dispersion. Avoid duplication with manager stiffness/impedance selection. Manager audit requested for exact torque/work and threshold classification.

Exact executed standalone JS replay:
~~~javascript
function experiment(){
 let seed=781205;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function run(I,w,k,eta,l,J,T,dt,tag){
  let a=.013,b=.021,c=-.008,d=.017;
  let y=[a,b,c,d,(J-a*d+b*c)/I,0,0];
  const E=y=>{let [a,b,c,d,o]=y,r=a*a+b*b;return (c*c+d*d+I*o*o+w*w*r+k*a*a)/2+l*r*r/4};
  const M=y=>I*y[4]+y[0]*y[3]-y[1]*y[2];
  const f=y=>{let [a,b,c,d,o]=y,r=a*a+b*b,ad=c+o*b,F=k*a+eta*ad,W=w*w+l*r;return [ad,d-o*a,-W*a-F+o*d,-W*b-o*c,-F*b/I,eta*ad*ad,o]};
  let E0=E(y),n=Math.round(T/dt),err=0,me=0,peak=0,ave=0,count=0;
  const add=(x,z,h)=>x.map((v,i)=>v+h*z[i]);
  for(let i=0;i<n;i++){let A=f(y),B=f(add(y,A,dt/2)),C=f(add(y,B,dt/2)),D=f(add(y,C,dt));y=y.map((v,j)=>v+dt*(A[j]+2*B[j]+2*C[j]+D[j])/6);
    if(i%20===0||i===n-1){err=Math.max(err,Math.abs(E(y)+y[5]-E0)/E0);me=Math.max(me,Math.abs(M(y)-J)/J);peak=Math.max(peak,y[0]**2+y[1]**2);if(i>=n*.9){ave+=y[0]**2+y[1]**2;count++}}}
  let s=0;if(J>I*w){let lo=0,hi=1;while((I+hi)*Math.sqrt(w*w+l*hi)<J)hi*=2;for(let j=0;j<80;j++){let mid=(lo+hi)/2;if((I+mid)*Math.sqrt(w*w+l*mid)<J)lo=mid;else hi=mid}s=(lo+hi)/2}
  let omin=J/(I+s),emin=J*J/(2*(I+s))+w*w*s/2+l*s*s/4;
  return {tag,I,w,k,eta,l,J,T,dt,predS:s,predOmega:omin,finalS:y[0]**2+y[1]**2,finalOmega:y[4],bright:y[0]**2,meanS:ave/count,peak,emitted:y[5]/E0,excess:(E(y)-emin)/E0,err,me};
 }
 let rows=[];for(let ratio of [.7,1.15,1.6])for(let dt of [.025,.0125])rows.push(run(1,1,.35,.7,0,ratio,600,dt,"baseline"));
 for(let i=0;i<4;i++){let I=.7+.6*rng(),w=.65+.7*rng(),k=.2+.35*rng(),eta=.45+.6*rng();for(let ratio of [.7,1.6])rows.push(run(I,w,k,eta,0,ratio*I*w,600,.0125,"random"))}
 for(let ratio of [.7,1.6])rows.push(run(1,1,.35,.7,.8,ratio,600,.0125,"quartic-add"));
 rows.push(run(1,0,.35,.7,.8,.7,600,.0125,"pure-quartic"));
 rows.push(run(1,1,.35,0,0,1.6,600,.0125,"no-radiation"));
 rows.push(run(1,1,0,0,0,1.6,600,.0125,"disconnected"));
 const maxE=Math.max(...rows.map(r=>r.err)),maxJ=Math.max(...rows.map(r=>r.me));
 if(maxE>1e-5||maxJ>1e-5)throw Error("ledger");
 const active=rows.filter(r=>r.eta>0),maxS=Math.max(...active.map(r=>Math.abs(r.finalS-r.predS))),maxOmega=Math.max(...active.map(r=>Math.abs(r.finalOmega-r.predOmega)));
 if(maxS>1e-7||maxOmega>1e-7||active.some(r=>r.bright>1e-9)||rows.slice(-2).some(r=>r.peak>.002))throw Error("contrast");
 for(let i=0;i<6;i+=2)if(Math.abs(rows[i].finalS-rows[i+1].finalS)>1e-7||Math.abs(rows[i].emitted-rows[i+1].emitted)>1e-7)throw Error("refinement");
 return {rows,maxE,maxJ,maxS,maxOmega};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Numerical receipt:
~~~json
{
  "rows": [
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 0.7,
      "T": 600,
      "dt": 0.025,
      "predS": 0,
      "predOmega": 0.7,
      "finalS": 1.1530359638194292e-26,
      "finalOmega": 0.699999999997514,
      "bright": 7.157495348911161e-27,
      "meanS": 4.2543611238762715e-25,
      "peak": 0.0007425739357269041,
      "emitted": 0.000973951167235212,
      "excess": -7.095677575291026e-12,
      "err": 1.0673678227101386e-11,
      "me": 3.5952193603147214e-12
    },
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 0.7,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.7,
      "finalS": 1.1530359562913085e-26,
      "finalOmega": 0.6999999999998318,
      "bright": 7.157495196109287e-27,
      "meanS": 4.241782530756358e-25,
      "peak": 0.0007428184693033711,
      "emitted": 0.000973951150646035,
      "excess": -4.800999166502039e-13,
      "err": 7.25242872676687e-13,
      "me": 2.402839831867303e-13
    },
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 1.15,
      "T": 600,
      "dt": 0.025,
      "predS": 0.1499999999999998,
      "predOmega": 1,
      "finalS": 0.1499999999939439,
      "finalOmega": 1.0000000000000737,
      "bright": 4.1166033901409436e-24,
      "meanS": 0.1499999999929553,
      "peak": 0.25541897821223364,
      "emitted": 0.01710806679662327,
      "excess": -9.035210349855657e-12,
      "err": 1.3247858918371014e-11,
      "me": 6.510347816401919e-12
    },
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 1.15,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.1499999999999998,
      "predOmega": 1,
      "finalS": 0.1499999999995161,
      "finalOmega": 1.0000000000000764,
      "bright": 4.1093544637703035e-24,
      "meanS": 0.1499999999985109,
      "peak": 0.25541284093956373,
      "emitted": 0.01710806677582735,
      "excess": -6.052125329573133e-13,
      "err": 8.847351036574316e-13,
      "me": 4.3057345128940855e-13
    },
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 1.6,
      "T": 600,
      "dt": 0.025,
      "predS": 0.5999999999999999,
      "predOmega": 1.0000000000000002,
      "finalS": 0.5999999999804625,
      "finalOmega": 1,
      "bright": 5.798094930456796e-29,
      "meanS": 0.5999999999804626,
      "peak": 0.7732536704426094,
      "emitted": 0.14055030221902953,
      "excess": -1.526515861419273e-11,
      "err": 3.505417534889563e-11,
      "me": 4.913000561934666e-11
    },
    {
      "tag": "baseline",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0,
      "J": 1.6,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.5999999999999999,
      "predOmega": 1.0000000000000002,
      "finalS": 0.599999999998805,
      "finalOmega": 1,
      "bright": 2.3189268310679366e-28,
      "meanS": 0.599999999998803,
      "peak": 0.7731597387601102,
      "emitted": 0.1405503021813829,
      "excess": -9.337093267596917e-13,
      "err": 2.093993231882103e-12,
      "me": 3.0941915696303113e-12
    },
    {
      "tag": "random",
      "I": 1.29637708440423,
      "w": 1.0094018573174253,
      "k": 0.32089943417813627,
      "eta": 0.47279854766093193,
      "l": 0,
      "J": 0.9159958057469647,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.7065813001221977,
      "finalS": 1.8075446414684063e-19,
      "finalOmega": 0.7065813001220359,
      "bright": 5.38280123447694e-21,
      "meanS": 1.456831043045052e-18,
      "peak": 0.0007426970374098682,
      "emitted": 0.0007397702934847458,
      "excess": -4.574901858415689e-13,
      "err": 5.942744377342523e-13,
      "me": 2.2883304239400893e-13
    },
    {
      "tag": "random",
      "I": 1.29637708440423,
      "w": 1.0094018573174253,
      "k": 0.32089943417813627,
      "eta": 0.47279854766093193,
      "l": 0,
      "J": 2.093704698850205,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.7778262506425377,
      "predOmega": 1.0094018573174253,
      "finalS": 0.7778262506398528,
      "finalOmega": 1.009401857317426,
      "bright": 1.8502663978577171e-31,
      "meanS": 0.7778262506398642,
      "peak": 1.0845239153132478,
      "emitted": 0.14056714473255688,
      "excess": -1.6175943759136724e-12,
      "err": 2.690912112188967e-12,
      "me": 3.221479572982184e-12
    },
    {
      "tag": "random",
      "I": 0.7941860964521765,
      "w": 0.7128108167322352,
      "k": 0.41998440243769436,
      "eta": 0.9987281035166233,
      "l": 0,
      "J": 0.3962731080346232,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.4989675717125647,
      "finalS": 4.1718598398466494e-29,
      "finalOmega": 0.49896757171253786,
      "bright": 2.5201336704695658e-29,
      "meanS": 3.5388723775223806e-27,
      "peak": 0.000978649210373593,
      "emitted": 0.001746381791573373,
      "excess": -1.0719774361216318e-13,
      "err": 1.7866290602027197e-13,
      "me": 5.953530228254418e-14
    },
    {
      "tag": "random",
      "I": 0.7941860964521765,
      "w": 0.7128108167322352,
      "k": 0.41998440243769436,
      "eta": 0.9987281035166233,
      "l": 0,
      "J": 0.9057671040791387,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.4765116578713059,
      "predOmega": 0.7128108167322352,
      "finalS": 0.4765116578738462,
      "finalOmega": 0.7128108167322352,
      "bright": 1.3332060451352317e-28,
      "meanS": 0.47651165787384386,
      "peak": 0.7594074079682496,
      "emitted": 0.14049753507664012,
      "excess": 2.499225648082408e-12,
      "err": 7.58635533053891e-12,
      "me": 2.5214426243469156e-12
    },
    {
      "tag": "random",
      "I": 0.8881467912346124,
      "w": 1.0925406731897964,
      "k": 0.3896444135112688,
      "eta": 0.7071833746042102,
      "l": 0,
      "J": 0.6792355452307746,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.7647784712328574,
      "finalS": 2.2682792626818396e-27,
      "finalOmega": 0.7647784712325365,
      "bright": 1.743710409680807e-27,
      "meanS": 1.342222774962128e-25,
      "peak": 0.000705982042489876,
      "emitted": 0.0010617850946386491,
      "excess": -8.384046913856761e-13,
      "err": 1.2278241355128657e-12,
      "me": 4.1958088386621326e-13
    },
    {
      "tag": "random",
      "I": 0.8881467912346124,
      "w": 1.0925406731897964,
      "k": 0.3896444135112688,
      "eta": 0.7071833746042102,
      "l": 0,
      "J": 1.5525383890989137,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.5328880747407674,
      "predOmega": 1.0925406731897966,
      "finalS": 0.53288807473783,
      "finalOmega": 1.0925406731897964,
      "bright": 5.600839300791798e-28,
      "meanS": 0.5328880747378273,
      "peak": 0.7501744507209295,
      "emitted": 0.14055759499687845,
      "excess": -2.584291355096782e-12,
      "err": 3.0307165587887793e-12,
      "me": 4.505570514757557e-12
    },
    {
      "tag": "random",
      "I": 0.9982538567855954,
      "w": 1.0497079647378995,
      "k": 0.532626466662623,
      "eta": 0.7106492451857775,
      "l": 0,
      "J": 0.7335125170087161,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.7347955753165296,
      "finalS": 1.8225271945055234e-25,
      "finalOmega": 0.7347955753163002,
      "bright": 1.1406922450954153e-25,
      "meanS": 7.6140231493016e-24,
      "peak": 0.0007184789956774101,
      "emitted": 0.0010076364509637302,
      "excess": -6.235064708479644e-13,
      "err": 9.42873481658539e-13,
      "me": 3.1209827013079725e-13
    },
    {
      "tag": "random",
      "I": 0.9982538567855954,
      "w": 1.0497079647378995,
      "k": 0.532626466662623,
      "eta": 0.7106492451857775,
      "l": 0,
      "J": 1.6766000388770657,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.5989523140713573,
      "predOmega": 1.0497079647378995,
      "finalS": 0.59895231407355,
      "finalOmega": 1.0497079647378997,
      "bright": 1.2887649499914075e-28,
      "meanS": 0.598952314073568,
      "peak": 0.8241348174789642,
      "emitted": 0.14056659560273538,
      "excess": 1.71644707770508e-12,
      "err": 7.2198656506574886e-12,
      "me": 3.1632680816269783e-12
    },
    {
      "tag": "quartic-add",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0.8,
      "J": 0.7,
      "T": 600,
      "dt": 0.0125,
      "predS": 0,
      "predOmega": 0.7,
      "finalS": 1.1541354988002173e-26,
      "finalOmega": 0.6999999999998321,
      "bright": 7.14098348029979e-27,
      "meanS": 4.2393582468085e-25,
      "peak": 0.0007427250617243128,
      "emitted": 0.0009742543142602978,
      "excess": -4.791943494206627e-13,
      "err": 7.276193841344922e-13,
      "me": 2.398081733190338e-13
    },
    {
      "tag": "quartic-add",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0.7,
      "l": 0.8,
      "J": 1.6,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.39481466399920884,
      "predOmega": 1.1471058064535145,
      "finalS": 0.3948146639977909,
      "finalOmega": 1.1471058064530197,
      "bright": 7.317544405109948e-28,
      "meanS": 0.39481466399779186,
      "peak": 0.4732272167830309,
      "emitted": 0.10440057098797041,
      "excess": -2.07612390628594e-12,
      "err": 1.5816847709207749e-12,
      "me": 2.6577351430745466e-12
    },
    {
      "tag": "pure-quartic",
      "I": 1,
      "w": 0,
      "k": 0.35,
      "eta": 0.7,
      "l": 0.8,
      "J": 0.7,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.3407367962673351,
      "predOmega": 0.5221009835404145,
      "finalS": 0.3407367962685861,
      "finalOmega": 0.5221009835413728,
      "bright": 1.6394940104977673e-28,
      "meanS": 0.34073679626858666,
      "peak": 0.4869390849501566,
      "emitted": 0.1591378897935048,
      "excess": 4.13103047581181e-12,
      "err": 7.820911544345183e-12,
      "me": 2.7742887352490343e-12
    },
    {
      "tag": "no-radiation",
      "I": 1,
      "w": 1,
      "k": 0.35,
      "eta": 0,
      "l": 0,
      "J": 1.6,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.5999999999999999,
      "predOmega": 1.0000000000000002,
      "finalS": 0.00024251709597332123,
      "finalOmega": 1.5996378284547983,
      "bright": 0.000004353949477379744,
      "meanS": 0.00046355002101320834,
      "peak": 0.000785365819528566,
      "emitted": 0,
      "excess": 0.14055030214242792,
      "err": 3.6309530363468856e-11,
      "me": 2.6586649548576702e-11
    },
    {
      "tag": "disconnected",
      "I": 1,
      "w": 1,
      "k": 0,
      "eta": 0,
      "l": 0,
      "J": 1.6,
      "T": 600,
      "dt": 0.0125,
      "predS": 0.5999999999999999,
      "predOmega": 1.0000000000000002,
      "finalS": 0.0005871599350972268,
      "finalOmega": 1.5996110000000001,
      "bright": 0.000403742301087695,
      "meanS": 0.0004817170252250999,
      "peak": 0.0007652625693785346,
      "emitted": 0,
      "excess": 0.14053044197720507,
      "err": 2.840054790205263e-11,
      "me": 2.2653684483842085e-11
    }
  ],
  "maxE": 3.6309530363468856e-11,
  "maxJ": 4.913000561934666e-11,
  "maxS": 1.9537371720446117e-11,
  "maxOmega": 2.485900374438188e-12
}
~~~
