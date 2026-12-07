# AS142 — rare-region quantum compressibility versus acoustic transport
2026-12-07 | Arithmetic Spectrum lane | scoped exact model + executed numerical certificate | physical identification pending | manager handoff.

Hypothesis: microscopic random geometry might generate the special low-density EOS of AS141 (5facf7529a848dbe845f1f0bbfef56f8a88cc381), which required c² proportional to 1/log²(1/rho) for linearly vanishing sound speed. AS140 imposed the exponential wall. Board opening and AGENTS, state, log, protocol, continuity and CI summary opening checked (CI ccfec18 at 15:24 UTC, not validation of this work). Full archive duplicate audit incomplete.

## Microscopic model
Independent hard-wall cubic quantum cavities in dimension d, random volume V with survival Pr(V>v)=exp(-lambda v). This is the void probability for Poisson points in volume v; here it defines an idealized independent cavity ensemble, not a disjoint Poisson tessellation. Energy unit E0=d*pi²*hbar²*lambda^(2/d)/(2m). Eigenenergies E/E0=(sum_j k_j²/d)/(lambda V)^(2/d), positive integer k_j. Spinless fermions at zero temperature occupy all levels below chemical potential mu. In e=mu/E0 mean occupation per cavity exactly n(e)=sum_k exp[-(a_k/e)^(d/2)], a_k=sum k_j²/d. Cavity number per macroscopic volume held constant. Grand canonical equilibrium construction; isolated cavities cannot dynamically equilibrate populations without a reservoir or transport mechanism.

Ground mode dominates exponentially as e→0. For alpha=d/2, log n ~ -e^(-alpha), n/n' ~ e^(1+alpha)/alpha. Differentiation justified by exponential convergence on compact positive e intervals; excited-state derivative contributions exponentially suppressed. Formal compressibility-based speed proxy c_K²=(E0/m)n/n' behaves as (E0/m)/alpha * [log(1/n)]^(-1-1/alpha). In d=2 exactly inverse-square logarithm required by AS141; d=1,3 exponents -3 and -5/3. Under local-density equilibrium chemical potential e=mg*(surface depth)/E0, c_K scales as depth^((d+2)/4), linear only in d=2. Independently testable via equilibrium occupation versus chemical potential. NOT a measured sound speed. Quenched cavity walls sustain stress; bulk mechanical pressure law not established. Individual cavity particle numbers commute with disconnected Hamiltonian; inter-cavity current identically zero. No long-range sound wave or dynamical hydrostatic relaxation despite correct static compressibility scaling. Measure compressibility and transport separately. Coupling cavities may change rare-tail and transport; cannot simply insert proxy into AS141.

Controls: clean free 2D fermions n proportional to e, n/n'=e. Replace exponential volume survival with (1+lambda V)^(-3); expected level count low-e power n~const*e^3 for d=2, n/n'~e/3 (sum converges since exponent 3 exceeds Weyl growth exponent 1). Same geometry, different disorder law. Three seeded MC controls draw 200k exponential volumes each; compare exact occupation including excited states. z diagnostic uses sqrt(n/N), not exact sampling deviation because cavity levels correlated. Deterministic sums compared at two cutoffs and central differences. Initial cutoff assertion failed in d=1; increased cutoff without weakening tolerances. Second attempt slope assertion failed in d=1 (-2.79234 at e=.06,.1), exposing excited-state corrections. Third attempt probes deeper tail for d=1; retains finite-density rows and threshold. No zeta values, primes, fit or universal coefficient. Dimension, disorder law and wall geometry selected.

Established related physics: Lifshitz tails in random Schrödinger operators, dimension-dependent exponent d/2 (https://arxiv.org/abs/1111.3121). Toy derivation does not prove a general Anderson derivative asymptotic or transport theorem. Static exponent is a candidate connection to AS141, not new fundamental discovery; no arithmetic spectrum generated. No CI/lab validation. Existing gates, files and schedules unchanged. Manager handoff in note, direct receipt unconfirmed. RESUME HERE: investigate weakly connected cavities with independently computed stiffness or mobility and compressibility; test whether acoustic transport coexists with rare-region compressibility rather than assuming hydrodynamic closure.

## Executed results
```json
{
  "rows": [
    {
      "d": 1,
      "e": 0.06,
      "n": 0.017154864114739796,
      "D": 0.5936322564371022,
      "c2": 0.028898133362396602,
      "logn": -4.065473523732545,
      "ratio": 0.983134461899595,
      "derivativeRelative": 1.1622813822498301e-11
    },
    {
      "d": 1,
      "e": 0.1,
      "n": 0.04420017869455157,
      "D": 0.7297561987128661,
      "c2": 0.06056841829163114,
      "logn": -3.1190264470434994,
      "ratio": 0.9576707803767949,
      "derivativeRelative": 1.4513501511714821e-11
    },
    {
      "d": 1,
      "e": 0.2,
      "n": 0.11966776852919309,
      "D": 0.7490164917960451,
      "c2": 0.15976653363431984,
      "logn": -2.1230359714395144,
      "ratio": 0.8931220743396141,
      "derivativeRelative": 3.661071446003916e-12
    },
    {
      "d": 1,
      "e": 0.5,
      "n": 0.32120770202585924,
      "D": 0.6001669071175726,
      "c2": 0.5351972896481857,
      "logn": -1.135667318287122,
      "ratio": 0.7568832655657858,
      "derivativeRelative": 2.5970781081241512e-11
    },
    {
      "d": 1,
      "e": 0.8,
      "n": 0.48571167758103023,
      "D": 0.5042525530452016,
      "c2": 0.9632309735425191,
      "logn": -0.7221400871337287,
      "ratio": 0.6730781046482418,
      "derivativeRelative": 1.8435697413110574e-11
    },
    {
      "d": 2,
      "e": 0.06,
      "n": 5.777748519579615e-8,
      "D": 0.000016049301443945385,
      "c2": 0.00359999999985001,
      "logn": -16.666666666638893,
      "ratio": 0.9999999999583361,
      "derivativeRelative": 3.0708928733247376e-9
    },
    {
      "d": 2,
      "e": 0.1,
      "n": 0.000045399957538376826,
      "D": 0.004539999920222117,
      "c2": 0.009999990822941614,
      "logn": -9.999999388195453,
      "ratio": 0.9999990822941612,
      "derivativeRelative": 7.612199759421401e-10
    },
    {
      "d": 2,
      "e": 0.2,
      "n": 0.006745402394374498,
      "D": 0.16891471621349124,
      "c2": 0.03993377572768134,
      "logn": -4.99889413292925,
      "ratio": 0.9983443931920333,
      "derivativeRelative": 1.6190604412713583e-11
    },
    {
      "d": 2,
      "e": 0.5,
      "n": 0.1492420625705855,
      "D": 0.6834045395741755,
      "c2": 0.21838026224346882,
      "logn": -1.9021857102302737,
      "ratio": 0.8735210489738753,
      "derivativeRelative": 2.6662894114792834e-11
    },
    {
      "d": 2,
      "e": 0.8,
      "n": 0.38563920421369063,
      "D": 0.8701654811206438,
      "c2": 0.4431791568162927,
      "logn": -0.9528530507352013,
      "ratio": 0.6924674325254573,
      "derivativeRelative": 1.0519696225230746e-11
    },
    {
      "d": 3,
      "e": 0.06,
      "n": 2.818404785081599e-30,
      "D": 4.7942038972697266e-27,
      "c2": 0.0005878775382679625,
      "logn": -68.04138174397718,
      "ratio": 0.9999999999999998,
      "derivativeRelative": 1.6100580380040697e-7
    },
    {
      "d": 3,
      "e": 0.1,
      "n": 1.8467266624096945e-14,
      "D": 8.759793703463233e-12,
      "c2": 0.0021081851067789197,
      "logn": -31.622776601683793,
      "ratio": 1,
      "derivativeRelative": 3.171469931118054e-8
    },
    {
      "d": 3,
      "e": 0.2,
      "n": 0.000013945692433275722,
      "D": 0.0011693818687731946,
      "c2": 0.011925695793373494,
      "logn": -11.180339883526267,
      "ratio": 0.9999999927362406,
      "derivativeRelative": 2.7340298913713923e-9
    },
    {
      "d": 3,
      "e": 0.5,
      "n": 0.060113384291787954,
      "D": 0.5257374202825659,
      "c2": 0.11434107973421231,
      "logn": -2.8115227618724914,
      "ratio": 0.970216234179039,
      "derivativeRelative": 3.084810185072229e-11
    },
    {
      "d": 3,
      "e": 0.8,
      "n": 0.3070918944266612,
      "D": 1.106781765088707,
      "c2": 0.2774638181738097,
      "logn": -1.1806082458053364,
      "ratio": 0.7270640141405625,
      "derivativeRelative": 1.963762485956977e-12
    }
  ],
  "controls": [
    {
      "e": 0.06,
      "powerRatio": 0.3510370875271623,
      "cleanRatio": 1
    },
    {
      "e": 0.1,
      "powerRatio": 0.36251450783463746,
      "cleanRatio": 1
    },
    {
      "e": 0.2,
      "powerRatio": 0.3900240024895088,
      "cleanRatio": 1
    },
    {
      "e": 0.5,
      "powerRatio": 0.46217764765151637,
      "cleanRatio": 1
    },
    {
      "e": 0.8,
      "powerRatio": 0.5197762056310482,
      "cleanRatio": 1
    }
  ],
  "mc": [
    {
      "seed": 17,
      "e": 0.2,
      "count": 1360,
      "density": 0.0068,
      "exact": 0.006745402394374498,
      "z": 0.297292986484382
    },
    {
      "seed": 17,
      "e": 0.35,
      "count": 11853,
      "density": 0.059265,
      "exact": 0.05902574706959124,
      "z": 0.44040426623429346
    },
    {
      "seed": 17,
      "e": 0.5,
      "count": 29849,
      "density": 0.149245,
      "exact": 0.1492420625705855,
      "z": 0.003400453309192448
    },
    {
      "seed": 17,
      "e": 0.8,
      "count": 77167,
      "density": 0.385835,
      "exact": 0.38563920421369063,
      "z": 0.14100280427197728
    },
    {
      "seed": 43,
      "e": 0.2,
      "count": 1343,
      "density": 0.006715,
      "exact": 0.006745402394374498,
      "z": -0.16554606225531507
    },
    {
      "seed": 43,
      "e": 0.35,
      "count": 11780,
      "density": 0.0589,
      "exact": 0.05902574706959124,
      "z": -0.2314686211777087
    },
    {
      "seed": 43,
      "e": 0.5,
      "count": 29744,
      "density": 0.14872,
      "exact": 0.1492420625705855,
      "z": -0.6043547419383711
    },
    {
      "seed": 43,
      "e": 0.8,
      "count": 76828,
      "density": 0.38414,
      "exact": 0.38563920421369063,
      "z": -1.0796555037847224
    },
    {
      "seed": 89,
      "e": 0.2,
      "count": 1402,
      "density": 0.00701,
      "exact": 0.006745402394374498,
      "z": 1.440777695135399
    },
    {
      "seed": 89,
      "e": 0.35,
      "count": 12010,
      "density": 0.06005,
      "exact": 0.05902574706959124,
      "z": 1.885391161079297
    },
    {
      "seed": 89,
      "e": 0.5,
      "count": 30060,
      "density": 0.1503,
      "exact": 0.1492420625705855,
      "z": 1.224698988520969
    },
    {
      "seed": 89,
      "e": 0.8,
      "count": 77519,
      "density": 0.387595,
      "exact": 0.38563920421369063,
      "z": 1.4084710179473972
    }
  ],
  "slopes": [
    {
      "d": 1,
      "x": 0.005,
      "y": 0.01,
      "slope": -2.9998322256770864,
      "predicted": -3
    },
    {
      "d": 2,
      "x": 0.06,
      "y": 0.1,
      "slope": -1.9999979640370353,
      "predicted": -2
    },
    {
      "d": 3,
      "x": 0.06,
      "y": 0.1,
      "slope": -1.666666666666667,
      "predicted": -1.6666666666666665
    }
  ],
  "maxDerivativeError": 1.6100580380040697e-7,
  "maxMcDiagnostic": 1.885391161079297
}
```
## Reproduction (Node; executed JS sandbox)
```js
function experiment(){
 const es=[.06,.1,.2,.5,.8], rows=[], assert=(b,m)=>{if(!b)throw Error(m)};
 function spectrum(d,K){const a=[];function rec(j,s){if(j===d){a.push(s/d);return}for(let k=1;k<=K;k++)rec(j+1,s+k*k)}rec(0,0);return a}
 function stats(d,e,K,type="exp"){let n=0,D=0;for(const a of spectrum(d,K)){const v=(a/e)**(d/2);const w=type==="exp"?Math.exp(-v):(1+v)**(-3);n+=w;D+=w*(d/2)/e*(type==="exp"?v:3*v/(1+v))}return {n,D,c2:n/D,logn:Math.log(n)}}
 for(const d of [1,2,3])for(const e of es){const K=d===1?48:14,J=d===1?32:10,r=stats(d,e,K),q=stats(d,e,J),h=e*1e-5,fd=(stats(d,e+h,K).n-stats(d,e-h,K).n)/(2*h);assert(Math.abs(fd/r.D-1)<1e-4,"derivative");assert(Math.abs(r.n/q.n-1)<1e-9,"cutoff");rows.push({d,e,...r,ratio:r.c2/(2/d*e**(1+d/2)),derivativeRelative:Math.abs(fd/r.D-1)})}
 const controls=[];for(const e of es){const a=stats(2,e,60,"power"),b=stats(2,e,100,"power");assert(Math.abs(a.n/b.n-1)<1e-5,"power cutoff");controls.push({e,powerRatio:b.c2/e,cleanRatio:1})}
 const mc=[];const a=spectrum(2,12),N=200000;for(const seed of [17,43,89]){let s=seed;const rand=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296};const vols=Array.from({length:N},()=>-Math.log(rand())).sort((x,y)=>x-y);for(const e of [.2,.35,.5,.8]){let n=0;for(const k of a){let l=0,r=N;while(l<r){let m=(l+r)>>1;if(vols[m]<k/e)l=m+1;else r=m}n+=N-l}const exact=stats(2,e,14).n;const z=(n/N-exact)/Math.sqrt(exact/N);assert(Math.abs(z)<5,"MC diagnostic");mc.push({seed,e,count:n,density:n/N,exact,z})}}
 const slopes=[];for(const d of [1,2,3]){const [x,y]=d===1?[.005,.01]:[.06,.1];const a=stats(d,x,48),b=stats(d,y,48);const slope=Math.log(a.c2/b.c2)/Math.log(-a.logn/-b.logn);assert(Math.abs(slope+(1+2/d))<.12,"tail slope "+slope);slopes.push({d,x,y,slope,predicted:-(1+2/d)})}
 return {rows,controls,mc,slopes,maxDerivativeError:Math.max(...rows.map(r=>r.derivativeRelative)),maxMcDiagnostic:Math.max(...mc.map(r=>Math.abs(r.z)))}
}
console.log(JSON.stringify(experiment(),null,2))
```
