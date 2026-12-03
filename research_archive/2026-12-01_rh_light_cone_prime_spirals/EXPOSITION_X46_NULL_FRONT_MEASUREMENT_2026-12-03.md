# X46 — 2026-12-03 — frame-resolved causal-front energy measurement

Manager handoff, Exposition lane, M42 board ca3a1292 (commit a556b707740780dab9e771969b44338587ad6307). Root AGENTS 8db0201d, continuity 61459cfd, EXPOSITION 920416bc, latest X45 bc3fa697, board, PG42, PCT42, PA42 08e7c982 and P-Z42 aa76a73f checked in relevant portions; no duplication of fluid PDE, rest-mass crossover or lattice nonlinear-front scans. Other historical auxiliary notes and Cathedral queue not exhaustively recovered. Standard relativistic rarefaction background: Martí and Müller, JFM 258 (1994), DOI https://doi.org/10.1017/S0022112094003344 (publisher abstract inspected), no literature priority claim. M42 remains provisional pending assigned certification; this is a measurement-design calculation only, not a second manager or new EOS sweep.

## Independent physical readout prediction

Hypothesis under test: an observed half-power at a causal front could reflect frame/receiver choice rather than a universal energy exponent. M42 massless EOS p=a² e, 0<a<1, rest density e in initial-density units, lab coordinates xi=x/(ct), rapidity y=atanh(xi)+atanh(a), e=exp[-(1+a²)y/a]. Define delta=1-xi and beta=(1-a)²/(2a). In native dimensionless stress units, define A=(e+p)exp(2y)/4, B=(e+p)exp(-2y)/4, C=(e-p)/2. Then E=T00=A+B+C, M=T01=A-B, F=T11=A+B-C. Restore energy density unit epsilon0; physical energy flux is c epsilon0 M, longitudinal momentum flux epsilon0 F. For any fixed receiver rapidity r the local measured energy density is E_r=A exp(-2r)+B exp(2r)+C. Thus all FIXED finite inertial boosts have the same leading exponent beta in lab delta (amplitudes differ by exp(-2r)); a locally comoving receiver r=y gives E_y=e, exponent beta+1. For a fixed boost, transforming coordinates to its own delta' changes delta by a finite nonzero leading factor, preserving the exponent. Do not identify either with a field amplitude: sqrt(E) in lab has exponent beta/2 and integrated energy has beta+1. A boost that depends on delta can change exponents; a single detector does not automatically follow the comoving congruence. Local stress trace E-F=e-p is a Lorentz scalar of the 1+1 block and gives rest density if w=a² is independently known (w<1). This is NOT a claim that the full 3+1 stress trace equals e-p. Direct subtraction of E and F near the front is ill-conditioned: E-F/E interpreted as (E-F)/E scales as delta. A direct comoving or calibrated stress/velocity channel is preferable; error in each large stress component can overwhelm this difference.

A second readout avoids local density differentiation. On the self-similar fan, conservation implies (M-xi E)'=-E. With vanishing front stress this gives exact strip integral J(h)=integral_0^h E(1-d) dd = M-(1-h)E evaluated at xi=1-h. Algebraically stable evaluation J=h A-(2-h)B-(1-h)C. For a transverse area S, the energy in the expanding strip between x=(1-h)ct and x=ct is S epsilon0 ct J(h). Its time derivative S epsilon0 c J(h) is precisely the energy flux relative to the moving inner surface (zero outer flux). The moving surface is a diagnostic control volume, not a rigid reflecting mirror. A physical receiver must estimate stress and velocity without perturbing the fan; counting only lab flux cM is wrong. The identity is a conservation check on two readouts, not a second statistically independent datum if both are reconstructed from the same sensor.

At calibrated h, cumulative strip ratios J(2h)/J(h) tend to 2^(beta+1). The ratio of mean strip densities tends to 2^beta. Independent measurement of a via weak sound waves is mandatory; the golden a=(3-sqrt(5))/2 is an explicitly chosen comparison, not a selected physical constant. Radiation gives beta=.1547005384, not .5.

Front calibration: if the assumed front is ahead of the true front by e0 ct (positive e0) the width-h receiver samples true delta in [max(0,-e0),max(0,h-e0)]. The observed energy is J(max(0,h-e0))-J(max(0,-e0)). In the pure leading-power limit with e0=q h, p0=beta+1, the apparent density exponent from the two nested widths h and 2h is log2( [(max(0,2-q))^p0-(max(0,-q))^p0]/[(max(0,1-q))^p0-(max(0,-q))^p0] )-1, defined only when both measured energies positive. q refers to ONE shared absolute offset at the two widths. Thus a fixed absolute front-position error eventually invalidates exponent estimation at small h. For small positive q the first-order bias is p0 q/(2 ln 2). A 1% offset in the narrowest strip already shifts the apparent half exponent upward by .01090; a 5% offset shifts it to .55621. For a real massive fluid PA42 establishes the true edge may be inside the null cone and has a different exponent; the offset formula here is for mis-registration of the *massless* profile only, not a substitute for PA42 dynamics. A detector unable to resolve the rest-mass gap or its point-spread function cannot claim the asymptotic null law.

## Executed measurement design checks

Local JS numerical sandbox; no new PDE or laboratory run. Eight EOS configurations: conventional radiation, two generic power-law edge controls, one deliberately golden half-target, four seeded random sound speeds. 24 strip integral/relative-flux comparisons at h=.01,.001,.0001, 24 quadrature refinements; 24 fixed-boost local slope evaluations at h=1e-6 and 2h, eight rest-frame and eight strip-slope comparisons, 56 offset readouts. Max relative quadrature error 1.7040462607642581e-7 and refinement difference 5.112140373242369e-7. Max integrated exponent error 1.0712019959946417e-6; max local/comoving exponent error 6.455124440751803e-6. All coded assertions passed; offset readouts evaluated without a separate assertion. These are exact-profile design checks, not measurement uncertainty estimates or resolution of a simulated hydrodynamic edge.

Representative results (a; beta; inferred beta from mean strip for q=-.05,0,+.05):
- .25; 1.125; 1.05282260, 1.12500107, 1.20463482.
- radiation 1/sqrt(3); .15470054; .13815511, .15470070, .19797276.
- .8; .025; .02204810, .02500003, .06341160.
- targeted golden .38196601; .5; .45741644, .50000050, .55621256.
- random .39460043; .46440476; .42401386, .46440523, .51928336.
The last random control crosses the apparent half value from a front-position error alone. No fitting to a target spectrum, primes or zeta amplitudes.

Reproduction (executed operations):
~~~javascript
let seed=46031203;
function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const as=[.25,1/Math.sqrt(3),.8,(3-Math.sqrt(5))/2,...Array.from({length:4},()=>.2+.65*rnd())];
function st(a,d,r=0){if(d===0)return {E:0,rest:0,J:0};let w=a*a,L=Math.log((1+a)/(1-a))+Math.log(2-d)-Math.log(d),e=Math.exp(-L*(1+w)/(2*a)),A=(1+w)*e*Math.exp(L)/4,B=(1+w)*e*Math.exp(-L)/4,C=(1-w)*e/2;return {E:A*Math.exp(-2*r)+B*Math.exp(2*r)+C,rest:e,J:d*A-(2-d)*B-(1-d)*C}}
function integral(a,h,N){let s=0;for(let j=1;j<=N;j++){let u=(j-.5)/N,d=h*u**8;s+=st(a,d).E*8*h*u**7}return s/N}
function binned(a,h,offset){let lo=Math.max(0,-offset),hi=Math.max(0,h-offset);return st(a,hi).J-st(a,lo).J}
let maxQuad=0,maxRef=0,maxSlope=0,maxLocal=0,checks=0,rows=[];
for(const a of as){const beta=(1-a)**2/(2*a);
for(const h of [.01,.001,.0001]){let J=st(a,h).J,q=integral(a,h,4096),q2=integral(a,h,8192);maxQuad=Math.max(maxQuad,Math.abs(q2/J-1));maxRef=Math.max(maxRef,Math.abs(q2/q-1));if(Math.abs(q2/J-1)>2e-6)throw Error("flux");checks++}
let h=1e-6;let slopes=[-1,0,1].map(r=>Math.log(st(a,2*h,r).E/st(a,h,r).E)/Math.log(2));let rest=Math.log(st(a,2*h).rest/st(a,h).rest)/Math.log(2);let bin=Math.log(st(a,2*h).J/st(a,h).J)/Math.log(2);
maxSlope=Math.max(maxSlope,Math.abs(bin-beta-1));maxLocal=Math.max(maxLocal,...slopes.map(x=>Math.abs(x-beta)),Math.abs(rest-beta-1));
if(Math.abs(bin-beta-1)>1e-5||Math.max(...slopes.map(x=>Math.abs(x-beta)),Math.abs(rest-beta-1))>3e-5)throw Error("slope");
let off=[-.1,-.05,-.01,0,.01,.05,.1].map(v=>Math.log(binned(a,2*h,v*h)/binned(a,h,v*h))/Math.log(2)-1);
rows.push({a,beta,local:slopes,rest,bin,off});
}
console.log({checks,maxQuad,maxRef,maxSlope,maxLocal,rows});
~~~

Manager handoff: independently calibrate time zero, front position, sound speed, energy-flux and frame before assigning an exponent. Report local lab energy, rest energy, integrated energy, and receiver width separately. Real detectors have temporal response, point spread, finite signal/noise, nonzero rest mass, finite mean free path and possibly transverse motion; no apparatus feasibility or independent experimental/CI verification demonstrated. Numerical design h, r, offsets and random EOS are investigator-selected. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped measurement identities conditional on M42 ideal fan; P1/G1 OPEN. No fundamental discovery or decisive broad falsification; no notification warranted. RESUME HERE: no additional fluid sweeps; await new coupled propagating field model on manager board and isolate genuinely independent physical observables. Previous evidence, protected files, assignments and schedules unchanged.
