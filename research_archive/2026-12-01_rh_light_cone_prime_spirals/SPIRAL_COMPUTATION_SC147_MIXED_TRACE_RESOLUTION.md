# SC147 — difference-frequency recurrence mixing cannot select primes by finite-band phase coherence
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact mixed-length obstruction and scaled receiver test. P1/G1 OPEN. No claim of literature novelty.

## Continuity
Root AGENTS, state 91e1c96f, native log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD d120d99b through M148 (targeted relevant excerpts), SPIRAL_COMPUTATION b5cf0ec0, URT_SPIRALS bf50a2e6 and ARITHMETIC_SPECTRUM e3034a7c read/searched. SC146 commit 885bffc4cef0d7b2cf47ae8c90ba68b77f4d583d fetched and examined. PA14 already excludes individual exact prime-log lengths by algebraic units; SC146 establishes single-ray nearest-integer resolution law. This is the extension to mixed (signed difference) ray lengths, in particular unbounded trace at *fixed* target label, not single-ray rounding or another compact-ring sweep. Full historical transcripts, all auxiliary records and native CI not recovered. No old queue, physical gate, board, workflow or schedule changes.

## Physical model and derivation
On the unit-curvature modular hyperbolic surface, the tagged hyperbolic element [[1,t-2],[0,1]][[1,0],[1,1]] has trace t for every integer t>=3. Let L(t)=2 acosh(t/2), N(t)=exp L(t), as in SC146. Physical delay = R L/v for curvature radius R and calibrated nondispersive wave speed v. Two tagged rays, each carrying a coherent complex phasor exp(i x L), x=omega R/v, are mixed in a coherent quadrature receiver by multiplying the first with the conjugate of the second. The normalized product is exp(i x (L(t)-L(s))). This is an ideal complex correlation measurement or quadratic detection, not an autonomous nonlinear wave evolution, not a new propagating ray, and the arms may include repeated rather than primitive geodesics. An ordinary square-law detector also has the real cosine cross term. The reference exp(i x log m) is external and used ONLY for the diagnostic.

First, the mixed phase is never exactly an integer logarithm in fixed curvature units. Each N(t) is the square of an algebraic unit (root of monic x²-t x+1), hence every finite product of integer powers of such N is an algebraic unit, even if multiple quadratic fields occur. If a finite rational combination of lengths equals log m, m integer >1, clear denominators to obtain a rational integer m^D>1 which is an algebraic unit. Impossible: rational algebraic integers are integers and its inverse would have to be an algebraic integer. Thus arbitrary finite signed phase mixing with rational coefficients and even a common nonzero rational clock factor cannot yield exact log m. Arbitrary real recalibration, noninteger-trace geometry, infinite limits, or genuinely dynamically generated trajectories are not covered. This extends the direct PA14 obstruction.

Second, despite this exact restriction, the mixed phase can imitate *every* fixed integer label with arbitrary accuracy, including every composite. Write d=L(t)-L(s)-log m. For nonsquare integer m>1 choose any positive Pell solution t²-m s²=1 (existence is the standard Pell theorem, and powers of t+s sqrt(m) give unbounded positive solutions). For square m=k² take t=k s so t²-m s²=0. For both c=t²-m s² in {0,1}, t/s→sqrt(m). Expanding L(t)=2 log t-2/t²+O(t^-4) gives
    s² d → C_m=2+(c-2)/m >0,
with error O(s^-2) at fixed m. The exact relation for numerics is d=log1p(c/(m s²))+f(t)-f(s), f(u)=2 log1p(-2/[u²(1+sqrt(1-4/u²))]). No fitted constants. More generally for any fixed real a>1, rounded t≈sqrt(a)s yields d=O(1/s); this includes noninteger controls and shows density, not an arithmetic selector.

For a flat dimensionless receiver band [0,B], normalized complex cross coherence is C=(exp(i B d)-1)/(i B d). For each fixed B and each fixed integer m>1, |C|→1 on the selected pair sequence, prime or composite. To get the first phase null for that sequence requires B~2pi s²/C_m. Physical angular bandwidth (v/R)B. At a fixed composite m the required resolution is unbounded as the individual path lengths increase, even though the apparent difference delay stays fixed. This differs from SC146's single-ray m² resolution law: no bound depending only on target m resolves all mixed near matches. The result excludes normalized finite-band beat coherence as a sufficient prime selector in this mechanism; it does not exclude selection by independent path weights or a complete autonomous dynamical system. The pairs here are explicitly selected using the labels (Pell is a diagnostic adversarial construction, NOT a prime-generating law). No physical mechanism selecting these pairs is claimed.

Detectability caveat: if a tagged-ray amplitude follows the usual isolated hyperbolic-orbit weight 1/[2 sinh(L/2)]=1/sqrt(t²-4), the mixed absolute amplitude A=1/[sqrt(t²-4)sqrt(s²-4)] then s² A→1/sqrt(m). In that conditional weight model the absolute beat amplitude vanishes as s^-2 despite coherence tending to one, with d/A→C_m sqrt(m). Do not infer this weight for arbitrary waveguide hardware: it is a stipulated geometric weight, not a calibrated measured transfer. It bounds no multiplicity sum. Receiver noise, attenuation, losses, number of paths, detector bandwidth and phase calibration matter. Falsifiable bench test: isolate two independently measured delays on each path, form the quadrature cross term, hold the apparent target label fixed and increase calibrated path traces along the prescribed sequence; the null frequency grows quadratically in s, and ordinary noninteger rounding also gives increasing coherence. Measure absolute amplitude separately. This is a proposed controlled geometric interferometer test, not lab validation.

## Executed certificate
Two JavaScript tool-sandbox executions; second repeated the 525 exact BigInt Pell/square pairs over all m=2..64, added the conditional absolute-amplitude check; each run also computes 252 rounded pairs and 252 seeded perturbation controls, plus 24 golden trace-3 and non-golden trace-4/5 recurrence checks. Phase-scrambled and weights m^0,m^-1,m^-2 are controls, not physical priors. The trace-3 repeated-ray beat returns its base length, as do the others; no golden distinction. All assertions passed. First run scaled detuning max error at s>=1000 2.9992742447415566e-6, independent low-trace direct log max absolute discrepancy 3.042135148682944e-15; second-run exact receipts below. Last selected pairs gave floating-point unity coherence for 18 primes and 45 composites (not exact unity, and not inferential p-values). Some traces are extremely large, deliberately testing asymptotics, not an achievable physical range. Seed 147; no Monte Carlo population interpretation. No simulated full PDE, no independent CI or laboratory validation. Numerical comparisons use double precision, exact Pell check uses BigInt. The exact argument, not finite evidence, excludes the specified coherence-only selector. No fundamental RH-related physical discovery or decisive falsification of the full hypothesis established.

## Reproduction
~~~javascript
function experiment(){
const corr=t=>2*Math.log1p(-2/(t*t*(1+Math.sqrt(1-4/(t*t)))));
const response=x=>Math.abs(x)<1e-7?[1-x*x/6,x/2]:[Math.sin(x)/x,2*Math.sin(x/2)**2/x];
const prime=m=>{for(let i=2;i*i<=m;i++)if(m%i===0)return false;return true};
let seed=147;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function pell(m){let a0=Math.floor(Math.sqrt(m)),a=a0,p0=0n,p1=1n,q0=1n,q1=0n,b=0,d=1,M=BigInt(m);
for(let i=0;i<1000;i++){let p=BigInt(a)*p1+p0,q=BigInt(a)*q1+q0;if(p*p-M*q*q===1n)return [p,q];[p0,p1]=[p1,p];[q0,q1]=[q1,q];b=d*a-b;d=(m-b*b)/d;a=Math.floor((a0+b)/d)}throw Error("pell")}
let records=[],maxerr=0,maxcheck=0,maxamp=0,all=0;
for(let m=2;m<=64;m++){
let k=Math.floor(Math.sqrt(m)),square=k*k===m,M=BigInt(m),samples=[];
if(square){for(let j=2;j<=10;j++){let s=10n**BigInt(j);samples.push([BigInt(k)*s,s])}}
else{let [a,b]=pell(m),t=a,s=b;while(s<=1000000000000000n){if(s>=16n)samples.push([t,s]);[t,s]=[a*t+M*b*s,b*t+a*s]}}
if(!samples.length)throw Error("no samples");
let rows=[];
for(const [t,s] of samples){let c=t*t-M*s*s;if(c!==(square?0n:1n))throw Error("integer certificate");let S=Number(s),T=Number(t),gap=Math.log1p(Number(c)/(m*S*S))+corr(T)-corr(S),scaled=gap*S*S,limit=2+(Number(c)-2)/m;
let A=1/(Math.sqrt(T*T-4)*Math.sqrt(S*S-4)),scaledA=A*S*S;
if(S>=1000){maxerr=Math.max(maxerr,Math.abs(scaled-limit));maxamp=Math.max(maxamp,Math.abs(scaledA*Math.sqrt(m)-1));if(Math.abs(scaled-limit)>1e-5||Math.abs(scaledA*Math.sqrt(m)-1)>1e-5)throw Error("asymptotic")}
if(S<10000){let direct=2*Math.acosh(T/2)-2*Math.acosh(S/2)-Math.log(m);maxcheck=Math.max(maxcheck,Math.abs(direct-gap))}
let B=1e4,amp=Math.hypot(...response(B*gap)),scaledAmp=Math.hypot(...response(S*S*gap)),nullRatio=(2*Math.PI/gap)/(S*S);
rows.push({t:t.toString(),s:s.toString(),scaled,amp,scaledAmp,nullRatio,scaledA,phase:2*Math.PI*rand()});all++}
records.push({m,prime:prime(m),square,n:rows.length,first:rows[0],last:rows.at(-1),limit:2+((square?0:1)-2)/m})
}
function agg(rows,power,shuffle){let R=0,I=0,W=0;for(let r of rows){let s=Number(r.last.s),t=Number(r.last.t),c=r.square?0:1,gap=Math.log1p(c/(r.m*s*s))+corr(t)-corr(s),[a,b]=response(1e4*gap),w=r.m**(-power);if(shuffle){let C=Math.cos(r.last.phase),S=Math.sin(r.last.phase);[a,b]=[a*C-b*S,a*S+b*C]}R+=w*a;I+=w*b;W+=w}return Math.hypot(R,I)/W}
let controls=[];for(let m=2;m<=64;m++){for(let j=2;j<=5;j++){let s=10**j,t=Math.round(Math.sqrt(m)*s),gap=Math.log1p((t*t-m*s*s)/(m*s*s))+corr(t)-corr(s);let randomT=t+Math.floor(21*rand())-10,rgap=Math.log1p((randomT*randomT-m*s*s)/(m*s*s))+corr(randomT)-corr(s);controls.push({m,s,gap,rgap,coherence:Math.hypot(...response(1e4*gap)),randomCoherence:Math.hypot(...response(1e4*rgap))})}}
let groups={};for(let [name,arr] of [["prime",records.filter(r=>r.prime)],["composite",records.filter(r=>!r.prime)],["square",records.filter(r=>r.square)],["all",records]])groups[name]={n:arr.length,minimumFixed:Math.min(...arr.map(r=>r.last.amp)),coherence:[0,1,2].map(p=>agg(arr,p,false)),scrambled:[0,1,2].map(p=>agg(arr,p,true))};
let recurrence=[];for(let t0 of [3,4,5]){let prev=2,t=t0;for(let j=1;j<=8;j++){let next=t0*t-prev;let beat=2*Math.acosh(next/2)-2*Math.acosh(t/2);let expected=2*Math.acosh(t0/2);recurrence.push({t0,j,err:Math.abs(beat-expected)});if(Math.abs(beat-expected)>1e-10)throw Error("repeat beat");[prev,t]=[t,next]}}
if(maxcheck>1e-12)throw Error("direct check");
return {all,maxerr,maxcheck,maxamp,groups,records,controls: [100,1000,10000,100000].map(s=>{let a=controls.filter(x=>x.s===s);return {s,n:a.length,mean:a.reduce((p,x)=>p+x.coherence,0)/a.length,random:a.reduce((p,x)=>p+x.randomCoherence,0)/a.length}}),maxRepeat:Math.max(...recurrence.map(x=>x.err))}
}
console.log(JSON.stringify(experiment(),null,2))
~~~

## Executed second receipt
~~~json
{
  "all": 525,
  "maxerr": 0.0000029992742447415566,
  "maxcheck": 3.042135148682944e-15,
  "maxamp": 0.0000025000073748948637,
  "groups": {
    "prime": {
      "n": 18,
      "minimumFixed": 1,
      "coherence": [
        1,
        1,
        1
      ],
      "scrambled": [
        0.3399194125310365,
        0.21289679641336184,
        0.4274534701061707
      ]
    },
    "composite": {
      "n": 45,
      "minimumFixed": 1,
      "coherence": [
        1,
        1,
        1
      ],
      "scrambled": [
        0.1786745542972532,
        0.15000038492062517,
        0.2648721851473379
      ]
    },
    "square": {
      "n": 7,
      "minimumFixed": 1,
      "coherence": [
        1,
        1,
        1
      ],
      "scrambled": [
        0.319099379154515,
        0.62776542515531,
        0.8293911169306318
      ]
    },
    "all": {
      "n": 63,
      "minimumFixed": 1,
      "coherence": [
        1,
        1,
        1
      ],
      "scrambled": [
        0.21800333627260443,
        0.13160612493293222,
        0.2523750237980258
      ]
    }
  },
  "records": [
    {
      "m": 2,
      "prime": true,
      "square": false,
      "n": 18,
      "first": {
        "t": "99",
        "s": "70",
        "scaled": 1.5005359799463946,
        "amp": 0.6525869906167454,
        "scaledAmp": 0.9087883662056859,
        "nullRatio": 4.187294001043579,
        "scaledA": 0.7075038727206044,
        "phase": 1.8412131847081707
      },
      "last": {
        "t": "1023286908188737",
        "s": "723573111879672",
        "scaled": 1.4999999999999998,
        "amp": 1,
        "scaledAmp": 0.9088516800311123,
        "nullRatio": 4.188790204786391,
        "scaledA": 0.7071067811865477,
        "phase": 3.4313793763471154
      },
      "limit": 1.5
    },
    {
      "m": 3,
      "prime": true,
      "square": false,
      "n": 24,
      "first": {
        "t": "97",
        "s": "56",
        "scaled": 1.6675708227258108,
        "amp": 0.174628661500747,
        "scaledAmp": 0.8880951264678592,
        "nullRatio": 3.7678671403647455,
        "scaledA": 0.5778109627018883,
        "phase": 1.7335169271153308
      },
      "last": {
        "t": "1385331749802026",
        "s": "799821658665135",
        "scaled": 1.6666666666666665,
        "amp": 1,
        "scaledAmp": 0.8882122238352445,
        "nullRatio": 3.7699111843077517,
        "scaledA": 0.5773502691896257,
        "phase": 5.408095947943819
      },
      "limit": 1.6666666666666667
    },
    {
      "m": 4,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "200",
        "s": "100",
        "scaled": 1.5002813156424368,
        "amp": 0.908818451491797,
        "scaledAmp": 0.908818451491797,
        "nullRatio": 4.188004770618008,
        "scaledA": 0.5001250368870354,
        "phase": 5.367784425424243
      },
      "last": {
        "t": "20000000000",
        "s": "10000000000",
        "scaled": 1.4999999999999998,
        "amp": 1,
        "scaledAmp": 0.9088516800311123,
        "nullRatio": 4.188790204786391,
        "scaledA": 0.49999999999999994,
        "phase": 2.5723050465330353
      },
      "limit": 1.5
    },
    {
      "m": 5,
      "prime": true,
      "square": false,
      "n": 11,
      "first": {
        "t": "161",
        "s": "72",
        "scaled": 1.8005673771332327,
        "amp": 0.567916193562777,
        "scaledAmp": 0.8702848132155997,
        "nullRatio": 3.489558561914711,
        "scaledA": 0.44741212417542875,
        "phase": 3.4796323043095336
      },
      "last": {
        "t": "557288527109761",
        "s": "249227005939632",
        "scaled": 1.8,
        "amp": 1,
        "scaledAmp": 0.8703632329194259,
        "nullRatio": 3.490658503988659,
        "scaledA": 0.447213595499958,
        "phase": 6.139860801824361
      },
      "limit": 1.8
    },
    {
      "m": 6,
      "prime": false,
      "square": false,
      "n": 14,
      "first": {
        "t": "49",
        "s": "20",
        "scaled": 1.8407710411819922,
        "amp": 0.03699825584740902,
        "scaledAmp": 0.864675833384248,
        "nullRatio": 3.4133442816142088,
        "scaledA": 0.4105616512010888,
        "phase": 0.5239107145956197
      },
      "last": {
        "t": "429364731169925",
        "s": "175287417485598",
        "scaled": 1.8333333333333335,
        "amp": 1,
        "scaledAmp": 0.8657212399079368,
        "nullRatio": 3.42719198573432,
        "scaledA": 0.40824829046386296,
        "phase": 0.8595513961772376
      },
      "limit": 1.8333333333333333
    },
    {
      "m": 7,
      "prime": true,
      "square": false,
      "n": 12,
      "first": {
        "t": "127",
        "s": "48",
        "scaled": 1.8584329099299477,
        "amp": 0.1929039986649124,
        "scaledAmp": 0.8621793778274455,
        "nullRatio": 3.380905102146747,
        "scaledA": 0.37832818340422025,
        "phase": 2.1446828713815766
      },
      "last": {
        "t": "2139663144659048",
        "s": "808716652888323",
        "scaled": 1.8571428571428572,
        "amp": 1,
        "scaledAmp": 0.8623623880832723,
        "nullRatio": 3.3832536269428544,
        "scaledA": 0.3779644730092273,
        "phase": 5.5926534883976045
      },
      "limit": 1.8571428571428572
    },
    {
      "m": 8,
      "prime": false,
      "square": false,
      "n": 18,
      "first": {
        "t": "99",
        "s": "35",
        "scaled": 1.8774342960368602,
        "amp": 0.12812451969520497,
        "scaledAmp": 0.8594717024998616,
        "nullRatio": 3.3466871892363828,
        "scaledA": 0.3541862544322319,
        "phase": 2.2285843304655484
      },
      "last": {
        "t": "1023286908188737",
        "s": "361786555939836",
        "scaled": 1.8749999999999996,
        "amp": 1,
        "scaledAmp": 0.8598198488114058,
        "nullRatio": 3.351032163829113,
        "scaledA": 0.35355339059327384,
        "phase": 5.923285137012893
      },
      "limit": 1.875
    },
    {
      "m": 9,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "300",
        "s": "100",
        "scaled": 1.778074140666794,
        "amp": 0.873377875630016,
        "scaledAmp": 0.873377875630016,
        "nullRatio": 3.533702652479572,
        "scaledA": 0.3334074291429746,
        "phase": 2.6724398346003184
      },
      "last": {
        "t": "30000000000",
        "s": "10000000000",
        "scaled": 1.7777777777777775,
        "amp": 1,
        "scaledAmp": 0.8734184114632431,
        "nullRatio": 3.5342917352885177,
        "scaledA": 0.33333333333333337,
        "phase": 1.277595769129076
      },
      "limit": 1.7777777777777777
    },
    {
      "m": 10,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "721",
        "s": "228",
        "scaled": 1.900057423980574,
        "amp": 0.9944427805969549,
        "scaledAmp": 0.8562185494680307,
        "nullRatio": 3.306839692253335,
        "scaledA": 0.31624084558417986,
        "phase": 3.5313563126278096
      },
      "last": {
        "t": "3117419602578001",
        "s": "985814636660340",
        "scaled": 1.9,
        "amp": 1,
        "scaledAmp": 0.8562268471467092,
        "nullRatio": 3.306939635357677,
        "scaledA": 0.31622776601683794,
        "phase": 4.5779733272160605
      },
      "limit": 1.9
    },
    {
      "m": 11,
      "prime": true,
      "square": false,
      "n": 11,
      "first": {
        "t": "199",
        "s": "60",
        "scaled": 1.9099213135414757,
        "amp": 0.17705807222474612,
        "scaledAmp": 0.8547902042168573,
        "nullRatio": 3.2897613439000675,
        "scaledA": 0.3016904184820748,
        "phase": 5.926160644400746
      },
      "last": {
        "t": "1987247624392801",
        "s": "599177703239640",
        "scaled": 1.909090909090909,
        "amp": 1,
        "scaledAmp": 0.8549106831984211,
        "nullRatio": 3.2911923037607353,
        "scaledA": 0.3015113445777637,
        "phase": 0.9337342823064938
      },
      "limit": 1.9090909090909092
    },
    {
      "m": 12,
      "prime": false,
      "square": false,
      "n": 12,
      "first": {
        "t": "97",
        "s": "28",
        "scaled": 1.9204907911414058,
        "amp": 0.025554552580012296,
        "scaledAmp": 0.8532530191529643,
        "nullRatio": 3.2716560455076684,
        "scaledA": 0.28946053562124585,
        "phase": 4.255560478181049
      },
      "last": {
        "t": "371198523608647",
        "s": "107155783764122",
        "scaled": 1.9166666666666667,
        "amp": 1,
        "scaledAmp": 0.8538099801748917,
        "nullRatio": 3.2781836385284797,
        "scaledA": 0.28867513459481287,
        "phase": 0.3789529065553536
      },
      "limit": 1.9166666666666667
    },
    {
      "m": 13,
      "prime": true,
      "square": false,
      "n": 5,
      "first": {
        "t": "649",
        "s": "180",
        "scaled": 1.9231692480770946,
        "amp": 0.9853842575092352,
        "scaledAmp": 0.8528623820172908,
        "nullRatio": 3.2670995095527395,
        "scaledA": 0.2773682078547013,
        "phase": 2.813869802526169
      },
      "last": {
        "t": "1842222905266249",
        "s": "510940703520900",
        "scaled": 1.9230769230769231,
        "amp": 1,
        "scaledAmp": 0.8528758544131917,
        "nullRatio": 3.2672563597333846,
        "scaledA": 0.2773500981126145,
        "phase": 2.012871227023224
      },
      "limit": 1.9230769230769231
    },
    {
      "m": 14,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "449",
        "s": "120",
        "scaled": 1.9287792625941436,
        "amp": 0.9269055785506722,
        "scaledAmp": 0.8520427661160489,
        "nullRatio": 3.2575968795563015,
        "scaledA": 0.26730035811375,
        "phase": 5.09647797873031
      },
      "last": {
        "t": "291977237261249",
        "s": "78034199040600",
        "scaled": 1.9285714285714284,
        "amp": 1,
        "scaledAmp": 0.8520731648569643,
        "nullRatio": 3.2579479370560818,
        "scaledA": 0.26726124191242434,
        "phase": 4.547079690932105
      },
      "limit": 1.9285714285714286
    },
    {
      "m": 15,
      "prime": false,
      "square": false,
      "n": 15,
      "first": {
        "t": "244",
        "s": "63",
        "scaled": 1.9340879349848996,
        "amp": 0.2660011719423748,
        "scaledAmp": 0.8512653981391693,
        "nullRatio": 3.2486554481446794,
        "scaledA": 0.2583356048685697,
        "phase": 4.284779051320473
      },
      "last": {
        "t": "857706421400644",
        "s": "221458845734657",
        "scaled": 1.9333333333333333,
        "amp": 1,
        "scaledAmp": 0.8513760024447441,
        "nullRatio": 3.249923434748062,
        "scaledA": 0.25819888974716115,
        "phase": 4.7832353219563295
      },
      "limit": 1.9333333333333333
    },
    {
      "m": 16,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "400",
        "s": "100",
        "scaled": 1.8752988947928957,
        "amp": 0.8597771216362327,
        "scaledAmp": 0.8597771216362327,
        "nullRatio": 3.350498059069932,
        "scaledA": 0.250053140688796,
        "phase": 2.5973218790302384
      },
      "last": {
        "t": "40000000000",
        "s": "10000000000",
        "scaled": 1.875,
        "amp": 1,
        "scaledAmp": 0.8598198488114058,
        "nullRatio": 3.3510321638291125,
        "scaledA": 0.24999999999999997,
        "phase": 0.6385214427867713
      },
      "limit": 1.875
    },
    {
      "m": 17,
      "prime": true,
      "square": false,
      "n": 7,
      "first": {
        "t": "2177",
        "s": "528",
        "scaled": 1.9411872130756112,
        "amp": 0.9997979952454775,
        "scaledAmp": 0.8502231293568253,
        "nullRatio": 3.236774518633124,
        "scaledA": 0.24253744177199887,
        "phase": 4.1771775059699205
      },
      "last": {
        "t": "179689877047297",
        "s": "43581196642368",
        "scaled": 1.9411764705882355,
        "amp": 1,
        "scaledAmp": 0.8502247088245374,
        "nullRatio": 3.236792430971302,
        "scaledA": 0.24253562503633297,
        "phase": 5.833515214238139
      },
      "limit": 1.9411764705882353
    },
    {
      "m": 18,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "577",
        "s": "136",
        "scaled": 1.9446064108608696,
        "amp": 0.9545751097751104,
        "scaledAmp": 0.8497200468079454,
        "nullRatio": 3.23108330410062,
        "scaledA": 0.23572881343980226,
        "phase": 5.104708531394437
      },
      "last": {
        "t": "1023286908188737",
        "s": "241191037293224",
        "scaled": 1.9444444444444444,
        "amp": 1,
        "scaledAmp": 0.8497438937803234,
        "nullRatio": 3.231352443692358,
        "scaledA": 0.23570226039551584,
        "phase": 1.4140175701361009
      },
      "limit": 1.9444444444444444
    },
    {
      "m": 19,
      "prime": true,
      "square": false,
      "n": 6,
      "first": {
        "t": "170",
        "s": "39",
        "scaled": 1.949340962349028,
        "amp": 0.01944106890029871,
        "scaledAmp": 0.8490222529346279,
        "nullRatio": 3.2232356619686047,
        "scaledA": 0.22972991894087,
        "phase": 0.4294907530995163
      },
      "last": {
        "t": "772362118440199",
        "s": "177192022215780",
        "scaled": 1.9473684210526312,
        "amp": 1,
        "scaledAmp": 0.8493131386146682,
        "nullRatio": 3.226500563146274,
        "scaledA": 0.22941573387056174,
        "phase": 2.16458099448113
      },
      "limit": 1.9473684210526316
    },
    {
      "m": 20,
      "prime": false,
      "square": false,
      "n": 11,
      "first": {
        "t": "161",
        "s": "36",
        "scaled": 1.9523158983411335,
        "amp": 0.12594609612844906,
        "scaledAmp": 0.8485830985626913,
        "nullRatio": 3.2183241003765612,
        "scaledA": 0.22396563215618082,
        "phase": 2.2964749952756733
      },
      "last": {
        "t": "557288527109761",
        "s": "124613502969816",
        "scaled": 1.9500000000000002,
        "amp": 1,
        "scaledAmp": 0.8489250135048795,
        "nullRatio": 3.222146311374147,
        "scaledA": 0.223606797749979,
        "phase": 3.8611831280842814
      },
      "limit": 1.95
    },
    {
      "m": 21,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "6049",
        "s": "1320",
        "scaled": 1.9523826721941215,
        "amp": 0.9999947685480475,
        "scaledAmp": 0.8485732353544098,
        "nullRatio": 3.218214029792855,
        "scaledA": 0.218218149661809,
        "phase": 4.777931151119181
      },
      "last": {
        "t": "97379496466615",
        "s": "21249948271188",
        "scaled": 1.9523809523809526,
        "amp": 1,
        "scaledAmp": 0.8485734893925093,
        "nullRatio": 3.218216864652959,
        "scaledA": 0.21821789023599233,
        "phase": 0.06729870671269382
      },
      "limit": 1.9523809523809523
    },
    {
      "m": 22,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "197",
        "s": "42",
        "scaled": 1.9562465234937816,
        "amp": 0.12137396723322645,
        "scaledAmp": 0.8480020417228886,
        "nullRatio": 3.211857622094611,
        "scaledA": 0.21345110283169483,
        "phase": 5.235393367490989
      },
      "last": {
        "t": "1870383011943601",
        "s": "398766998005740",
        "scaled": 1.9545454545454546,
        "amp": 1,
        "scaledAmp": 0.8482536227770257,
        "nullRatio": 3.214652947859323,
        "scaledA": 0.21320071635561044,
        "phase": 4.745849920864313
      },
      "limit": 1.9545454545454546
    },
    {
      "m": 23,
      "prime": true,
      "square": false,
      "n": 8,
      "first": {
        "t": "1151",
        "s": "240",
        "scaled": 1.9565737752450865,
        "amp": 0.9951992417083606,
        "scaledAmp": 0.8479536223804971,
        "nullRatio": 3.211320414632735,
        "scaledA": 0.20852189061629453,
        "phase": 2.329851496123761
      },
      "last": {
        "t": "673664360952024",
        "s": "140468729495045",
        "scaled": 1.9565217391304348,
        "amp": 1,
        "scaledAmp": 0.8479613219474932,
        "nullRatio": 3.211405823669566,
        "scaledA": 0.20851441405707477,
        "phase": 0.8590016813022637
      },
      "limit": 1.9565217391304348
    },
    {
      "m": 24,
      "prime": false,
      "square": false,
      "n": 14,
      "first": {
        "t": "485",
        "s": "99",
        "scaled": 1.9586392282625285,
        "amp": 0.8417107087867147,
        "scaledAmp": 0.8476478731197935,
        "nullRatio": 3.2079339658448895,
        "scaledA": 0.20416711368203716,
        "phase": 4.475585453664437
      },
      "last": {
        "t": "4250272665676801",
        "s": "867583274883920",
        "scaled": 1.9583333333333333,
        "amp": 1,
        "scaledAmp": 0.8476931711212915,
        "nullRatio": 3.2084350504746824,
        "scaledA": 0.20412414523193148,
        "phase": 1.6392318437402995
      },
      "limit": 1.9583333333333333
    },
    {
      "m": 25,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "500",
        "s": "100",
        "scaled": 1.9202995866799053,
        "amp": 0.8532808883231376,
        "scaledAmp": 0.8532808883231376,
        "nullRatio": 3.271981804694795,
        "scaledA": 0.20004161234330156,
        "phase": 1.5332795264009997
      },
      "last": {
        "t": "50000000000",
        "s": "10000000000",
        "scaled": 1.92,
        "amp": 1,
        "scaledAmp": 0.8533245503135398,
        "nullRatio": 3.272492347489368,
        "scaledA": 0.19999999999999998,
        "phase": 2.7974054948702407
      },
      "limit": 1.92
    },
    {
      "m": 26,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "5201",
        "s": "1020",
        "scaled": 1.9615413429181936,
        "amp": 0.9999851891128222,
        "scaledAmp": 0.847217835298503,
        "nullRatio": 3.203187804256047,
        "scaledA": 0.1961165230157469,
        "phase": 3.6139777505766206
      },
      "last": {
        "t": "57395647982451",
        "s": "11256212656070",
        "scaled": 1.9615384615384617,
        "amp": 1,
        "scaledAmp": 0.8472182625171332,
        "nullRatio": 3.203192509542534,
        "scaledA": 0.19611613513818402,
        "phase": 6.105230849359269
      },
      "limit": 1.9615384615384615
    },
    {
      "m": 27,
      "prime": false,
      "square": false,
      "n": 8,
      "first": {
        "t": "1351",
        "s": "260",
        "scaled": 1.9630073126820196,
        "amp": 0.9964902076541136,
        "scaledAmp": 0.8470004124999967,
        "nullRatio": 3.2007956702896787,
        "scaledA": 0.1924559419379054,
        "phase": 0.04429182125213835
      },
      "last": {
        "t": "1385331749802026",
        "s": "266607219555045",
        "scaled": 1.962962962962963,
        "amp": 1,
        "scaledAmp": 0.8470069920633415,
        "nullRatio": 3.200867986676393,
        "scaledA": 0.19245008972987526,
        "phase": 5.196072964655525
      },
      "limit": 1.962962962962963
    },
    {
      "m": 28,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "127",
        "s": "24",
        "scaled": 1.969510911570053,
        "amp": 0.05752231869054824,
        "scaledAmp": 0.8460342729159472,
        "nullRatio": 3.1902261979197473,
        "scaledA": 0.18965950265534054,
        "phase": 1.7638601404719618
      },
      "last": {
        "t": "134255446617601",
        "s": "25371894564720",
        "scaled": 1.964285714285714,
        "amp": 1,
        "scaledAmp": 0.8468107022511762,
        "nullRatio": 3.1987125200186983,
        "scaledA": 0.18898223650461363,
        "phase": 2.055761976520814
      },
      "limit": 1.9642857142857142
    },
    {
      "m": 29,
      "prime": true,
      "square": false,
      "n": 3,
      "first": {
        "t": "9801",
        "s": "1820",
        "scaled": 1.9655181465291778,
        "amp": 0.999998532908737,
        "scaledAmp": 0.8466277199784502,
        "nullRatio": 3.1967068420481324,
        "scaledA": 0.1856954531981695,
        "phase": 1.9866399735633702
      },
      "last": {
        "t": "3765920568201",
        "s": "699313893460",
        "scaled": 1.9655172413793105,
        "amp": 1,
        "scaledAmp": 0.8466278544020451,
        "nullRatio": 3.1967083141790877,
        "scaledA": 0.18569533817705186,
        "phase": 0.77748073225609
      },
      "limit": 1.9655172413793103
    },
    {
      "m": 30,
      "prime": false,
      "square": false,
      "n": 10,
      "first": {
        "t": "241",
        "s": "44",
        "scaled": 1.9682171736350855,
        "amp": 0.18335512169731696,
        "scaledAmp": 0.8462266675768536,
        "nullRatio": 3.1923231802592285,
        "scaledA": 0.18276780860632916,
        "phase": 2.4877682216463843
      },
      "last": {
        "t": "285573847759211",
        "s": "52138412750422",
        "scaled": 1.9666666666666666,
        "amp": 1,
        "scaledAmp": 0.8464571135655329,
        "nullRatio": 3.1948399867014845,
        "scaledA": 0.18257418583505536,
        "phase": 5.066629515490579
      },
      "limit": 1.9666666666666666
    },
    {
      "m": 31,
      "prime": true,
      "square": false,
      "n": 4,
      "first": {
        "t": "1520",
        "s": "273",
        "scaled": 1.9677821685284398,
        "amp": 0.997097890711297,
        "scaledAmp": 0.8462913354193345,
        "nullRatio": 3.1930288868702985,
        "scaledA": 0.17961023857341776,
        "phase": 2.897192661417692
      },
      "last": {
        "t": "42703566796801",
        "s": "7669787012160",
        "scaled": 1.967741935483871,
        "amp": 1,
        "scaledAmp": 0.846297315883911,
        "nullRatio": 3.1930941725011013,
        "scaledA": 0.1796053020267749,
        "phase": 5.9008846545028835
      },
      "limit": 1.967741935483871
    },
    {
      "m": 32,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "577",
        "s": "102",
        "scaled": 1.9690382714427443,
        "amp": 0.8572975772394735,
        "scaledAmp": 0.8461045720192283,
        "nullRatio": 3.190991967147394,
        "scaledA": 0.17681148416895548,
        "phase": 0.9309026639239366
      },
      "last": {
        "t": "1023286908188737",
        "s": "180893277969918",
        "scaled": 1.9687499999999998,
        "amp": 1,
        "scaledAmp": 0.8461474420349886,
        "nullRatio": 3.191459203646774,
        "scaledA": 0.17677669529663692,
        "phase": 2.558333312828531
      },
      "limit": 1.96875
    },
    {
      "m": 33,
      "prime": false,
      "square": false,
      "n": 8,
      "first": {
        "t": "1057",
        "s": "184",
        "scaled": 1.9697855454151674,
        "amp": 0.9859551362059094,
        "scaledAmp": 0.8459934184814855,
        "nullRatio": 3.189781406308012,
        "scaledA": 0.17408817401067556,
        "phase": 1.2484096859372753
      },
      "last": {
        "t": "459136680917399",
        "s": "79925437177380",
        "scaled": 1.96969696969697,
        "amp": 1,
        "scaledAmp": 0.8460065954723777,
        "nullRatio": 3.1899248482604055,
        "scaledA": 0.17407765595569785,
        "phase": 5.038557286420988
      },
      "limit": 1.9696969696969697
    },
    {
      "m": 34,
      "prime": false,
      "square": false,
      "n": 7,
      "first": {
        "t": "2449",
        "s": "420",
        "scaled": 1.970605234955202,
        "amp": 0.999480096055069,
        "scaledAmp": 0.84587145464353,
        "nullRatio": 3.188454590359607,
        "scaledA": 0.17150057249628634,
        "phase": 4.019230094277666
      },
      "last": {
        "t": "287769694060801",
        "s": "49352095378320",
        "scaled": 1.9705882352941178,
        "amp": 1,
        "scaledAmp": 0.8458739844817205,
        "nullRatio": 3.1884820961806857,
        "scaledA": 0.17149858514250882,
        "phase": 0.4997352457845914
      },
      "limit": 1.9705882352941178
    },
    {
      "m": 35,
      "prime": false,
      "square": false,
      "n": 12,
      "first": {
        "t": "846",
        "s": "143",
        "scaled": 1.971575233933521,
        "amp": 0.9617154467661418,
        "scaledAmp": 0.845727073402474,
        "nullRatio": 3.1868858966360127,
        "scaledA": 0.16904773960610353,
        "phase": 4.956801524393911
      },
      "last": {
        "t": "581885636492231",
        "s": "98356624289364",
        "scaled": 1.971428571428571,
        "amp": 1,
        "scaledAmp": 0.8457489072943625,
        "nullRatio": 3.187122981902689,
        "scaledA": 0.1690308509457033,
        "phase": 2.5060219385126747
      },
      "limit": 1.9714285714285715
    },
    {
      "m": 36,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "600",
        "s": "100",
        "scaled": 1.9447442796457062,
        "amp": 0.849699746566855,
        "scaledAmp": 0.849699746566855,
        "nullRatio": 3.2308542428643925,
        "scaledA": 0.16670093612221887,
        "phase": 0.04006348037048275
      },
      "last": {
        "t": "60000000000",
        "s": "10000000000",
        "scaled": 1.9444444444444442,
        "amp": 1,
        "scaledAmp": 0.8497438937803237,
        "nullRatio": 3.2313524436923586,
        "scaledA": 0.16666666666666669,
        "phase": 1.9860567359206098
      },
      "limit": 1.9444444444444444
    },
    {
      "m": 37,
      "prime": true,
      "square": false,
      "n": 6,
      "first": {
        "t": "10657",
        "s": "1752",
        "scaled": 1.9729739499733225,
        "amp": 0.9999982785483514,
        "scaledAmp": 0.8455187789323703,
        "nullRatio": 3.184626592390915,
        "scaledA": 0.16439909659439036,
        "phase": 1.170912297037103
      },
      "last": {
        "t": "706801342988233",
        "s": "116197425013332",
        "scaled": 1.9729729729729728,
        "amp": 1,
        "scaledAmp": 0.8455189244668734,
        "nullRatio": 3.184628169392394,
        "scaledA": 0.1643989873053573,
        "phase": 0.666242154585686
      },
      "limit": 1.972972972972973
    },
    {
      "m": 38,
      "prime": false,
      "square": false,
      "n": 7,
      "first": {
        "t": "2737",
        "s": "444",
        "scaled": 1.973699423349122,
        "amp": 0.9995823961533575,
        "scaledAmp": 0.8454106961150571,
        "nullRatio": 3.183456018099151,
        "scaledA": 0.1622230994204901,
        "phase": 2.2820886676616685
      },
      "last": {
        "t": "448940843963137",
        "s": "72827821711344",
        "scaled": 1.9736842105263153,
        "amp": 1,
        "scaledAmp": 0.8454129628851548,
        "nullRatio": 3.1834805556376575,
        "scaledA": 0.16222142113076252,
        "phase": 2.80206639429541
      },
      "limit": 1.9736842105263157
    },
    {
      "m": 39,
      "prime": false,
      "square": false,
      "n": 8,
      "first": {
        "t": "1249",
        "s": "200",
        "scaled": 1.974433953871058,
        "amp": 0.989878818638513,
        "scaledAmp": 0.8453012315747254,
        "nullRatio": 3.1822717062076595,
        "scaledA": 0.16013631479060778,
        "phase": 2.063739063998527
      },
      "last": {
        "t": "973051091875225",
        "s": "155812874900004",
        "scaled": 1.9743589743589745,
        "amp": 1,
        "scaledAmp": 0.8453124070040924,
        "nullRatio": 3.1823925581818684,
        "scaledA": 0.1601281538050871,
        "phase": 5.1149238791446745
      },
      "limit": 1.9743589743589745
    },
    {
      "m": 40,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "721",
        "s": "114",
        "scaled": 1.9752308076007379,
        "amp": 0.9064904069652862,
        "scaledAmp": 0.8451824424026403,
        "nullRatio": 3.180987904300465,
        "scaledA": 0.1581386776369056,
        "phase": 3.0000339386325403
      },
      "last": {
        "t": "3117419602578001",
        "s": "492907318330170",
        "scaled": 1.975,
        "amp": 1,
        "scaledAmp": 0.845216853466454,
        "nullRatio": 3.181359649204854,
        "scaledA": 0.15811388300841897,
        "phase": 0.6203525795578325
      },
      "limit": 1.975
    },
    {
      "m": 41,
      "prime": true,
      "square": false,
      "n": 4,
      "first": {
        "t": "2049",
        "s": "320",
        "scaled": 1.9756390448942363,
        "amp": 0.9984497491777191,
        "scaledAmp": 0.8451215705085162,
        "nullRatio": 3.1803305990624167,
        "scaledA": 0.1561768680454787,
        "phase": 2.620994812074349
      },
      "last": {
        "t": "141012534067201",
        "s": "22022457918720",
        "scaled": 1.975609756097561,
        "amp": 1,
        "scaledAmp": 0.8451259380692987,
        "nullRatio": 3.1803777480785564,
        "scaledA": 0.15617376188860607,
        "phase": 3.0802375153191535
      },
      "limit": 1.975609756097561
    },
    {
      "m": 42,
      "prime": false,
      "square": false,
      "n": 10,
      "first": {
        "t": "337",
        "s": "52",
        "scaled": 1.9773005418441207,
        "amp": 0.1346290183807722,
        "scaledAmp": 0.844873722498396,
        "nullRatio": 3.177658213414335,
        "scaledA": 0.1544196460180896,
        "phase": 4.357304432247984
      },
      "last": {
        "t": "1805486216133613",
        "s": "278592571459798",
        "scaled": 1.9761904761904767,
        "amp": 1,
        "scaledAmp": 0.8450393311257829,
        "nullRatio": 3.179443167488465,
        "scaledA": 0.15430334996209194,
        "phase": 2.260639010220196
      },
      "limit": 1.9761904761904763
    },
    {
      "m": 43,
      "prime": true,
      "square": false,
      "n": 4,
      "first": {
        "t": "3482",
        "s": "531",
        "scaled": 1.976754823022529,
        "amp": 0.9997952190252494,
        "scaledAmp": 0.8449551465577978,
        "nullRatio": 3.1785354632763063,
        "scaledA": 0.1524996709108481,
        "phase": 5.048611265529574
      },
      "last": {
        "t": "1175993762661217",
        "s": "179337367525896",
        "scaled": 1.9767441860465114,
        "amp": 1,
        "scaledAmp": 0.844956733471013,
        "nullRatio": 3.178552567161438,
        "scaledA": 0.15249857033260467,
        "phase": 5.9796041695552296
      },
      "limit": 1.9767441860465116
    },
    {
      "m": 44,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "199",
        "s": "30",
        "scaled": 1.9806134542259404,
        "amp": 0.09087814510105947,
        "scaledAmp": 0.8443790337213839,
        "nullRatio": 3.172343040371383,
        "scaledA": 0.15109752925442013,
        "phase": 1.985299247179592
      },
      "last": {
        "t": "1987247624392801",
        "s": "299588851619820",
        "scaled": 1.977272727272727,
        "amp": 1,
        "scaledAmp": 0.8448778730099645,
        "nullRatio": 3.1777029139758826,
        "scaledA": 0.15075567228888184,
        "phase": 5.127955019429687
      },
      "limit": 1.9772727272727273
    },
    {
      "m": 45,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "161",
        "s": "24",
        "scaled": 1.983005010938273,
        "amp": 0.057970311760736644,
        "scaledAmp": 0.8440215123179414,
        "nullRatio": 3.1685171104064187,
        "scaledA": 0.14960017606946827,
        "phase": 4.1031364658405485
      },
      "last": {
        "t": "557288527109761",
        "s": "83075668646544",
        "scaled": 1.9777777777777779,
        "amp": 1,
        "scaledAmp": 0.8448025017235471,
        "nullRatio": 3.1768914474503522,
        "scaledA": 0.14907119849998596,
        "phase": 5.4347397399132715
      },
      "limit": 1.9777777777777779
    },
    {
      "m": 46,
      "prime": false,
      "square": false,
      "n": 3,
      "first": {
        "t": "24335",
        "s": "3588",
        "scaled": 1.9782611025426353,
        "amp": 0.9999999016110712,
        "scaledAmp": 0.8447303582846627,
        "nullRatio": 3.1761152757357882,
        "scaledA": 0.1474419794342067,
        "phase": 1.6205289978574113
      },
      "last": {
        "t": "57643991108495",
        "s": "8499142809612",
        "scaled": 1.9782608695652175,
        "amp": 1,
        "scaledAmp": 0.8447303930634128,
        "nullRatio": 3.1761156497830876,
        "scaledA": 0.14744195615489714,
        "phase": 5.191004774207907
      },
      "limit": 1.9782608695652173
    },
    {
      "m": 47,
      "prime": true,
      "square": false,
      "n": 7,
      "first": {
        "t": "4607",
        "s": "672",
        "scaled": 1.9787300460666377,
        "amp": 0.9999200028822538,
        "scaledAmp": 0.8446603480052629,
        "nullRatio": 3.1753625612899734,
        "scaledA": 0.14586564782585978,
        "phase": 3.9520228609066326
      },
      "last": {
        "t": "3603817713033217",
        "s": "525670840071552",
        "scaled": 1.9787234042553192,
        "amp": 1,
        "scaledAmp": 0.8446613396778706,
        "nullRatio": 3.175373219757425,
        "scaledA": 0.14586499149789456,
        "phase": 5.096382883203486
      },
      "limit": 1.9787234042553192
    },
    {
      "m": 48,
      "prime": false,
      "square": false,
      "n": 12,
      "first": {
        "t": "1351",
        "s": "195",
        "scaled": 1.979245549619806,
        "amp": 0.9887493207564265,
        "scaledAmp": 0.8445833713217195,
        "nullRatio": 3.1745355235920707,
        "scaledA": 0.1443452782429304,
        "phase": 4.054993798013765
      },
      "last": {
        "t": "5170128475599457",
        "s": "746243766783074",
        "scaled": 1.9791666666666667,
        "amp": 1,
        "scaledAmp": 0.8445951514208286,
        "nullRatio": 3.1746620499433695,
        "scaledA": 0.14433756729740646,
        "phase": 0.09320070558920092
      },
      "limit": 1.9791666666666667
    },
    {
      "m": 49,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "700",
        "s": "100",
        "scaled": 1.9594836152050548,
        "amp": 0.8475228038464867,
        "scaledAmp": 0.8475228038464867,
        "nullRatio": 3.206551592686866,
        "scaledA": 0.14288630607060376,
        "phase": 4.5424954191559275
      },
      "last": {
        "t": "70000000000",
        "s": "10000000000",
        "scaled": 1.9591836734693875,
        "amp": 1,
        "scaledAmp": 0.8475672357019877,
        "nullRatio": 3.2070425005395804,
        "scaledA": 0.14285714285714285,
        "phase": 5.675018260295244
      },
      "limit": 1.9591836734693877
    },
    {
      "m": 50,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "19601",
        "s": "2772",
        "scaled": 1.9800003903444965,
        "amp": 0.9999997233400015,
        "scaledAmp": 0.8444706271437448,
        "nullRatio": 3.173325287115922,
        "scaledA": 0.1414213935988481,
        "phase": 1.347124590586429
      },
      "last": {
        "t": "5964153172084899",
        "s": "843458630403298",
        "scaled": 1.9799999999999998,
        "amp": 1,
        "scaledAmp": 0.8444706854550711,
        "nullRatio": 3.173325912716963,
        "scaledA": 0.1414213562373095,
        "phase": 6.275412523526233
      },
      "limit": 1.98
    },
    {
      "m": 51,
      "prime": false,
      "square": false,
      "n": 7,
      "first": {
        "t": "4999",
        "s": "700",
        "scaled": 1.9803982781625495,
        "amp": 0.9999319398642891,
        "scaledAmp": 0.8444111841921434,
        "nullRatio": 3.1726877247183043,
        "scaledA": 0.1400285883542693,
        "phase": 0.5690957043889557
      },
      "last": {
        "t": "4996000999920001",
        "s": "699580069997200",
        "scaled": 1.9803921568627456,
        "amp": 1,
        "scaledAmp": 0.8444120987636415,
        "nullRatio": 3.172697531348107,
        "scaledA": 0.140028008402801,
        "phase": 1.4365871513468933
      },
      "limit": 1.9803921568627452
    },
    {
      "m": 52,
      "prime": false,
      "square": false,
      "n": 5,
      "first": {
        "t": "649",
        "s": "90",
        "scaled": 1.9811396342971703,
        "amp": 0.768730872165921,
        "scaledAmp": 0.8443004029312852,
        "nullRatio": 3.171500483058384,
        "scaledA": 0.13870979647777837,
        "phase": 0.8967040206703177
      },
      "last": {
        "t": "1842222905266249",
        "s": "255470351760450",
        "scaled": 1.9807692307692306,
        "amp": 1,
        "scaledAmp": 0.8443557566734688,
        "nullRatio": 3.1720935531392085,
        "scaledA": 0.13867504905630726,
        "phase": 1.8419982933425252
      },
      "limit": 1.9807692307692308
    },
    {
      "m": 53,
      "prime": true,
      "square": false,
      "n": 3,
      "first": {
        "t": "66249",
        "s": "9100",
        "scaled": 1.981132111692759,
        "amp": 0.9999999976152103,
        "scaledAmp": 0.8443015272044356,
        "nullRatio": 3.171512525639181,
        "scaledA": 0.1373605673131221,
        "phase": 3.775843212374246
      },
      "last": {
        "t": "1163048894346249",
        "s": "159757052027300",
        "scaled": 1.9811320754716981,
        "amp": 1,
        "scaledAmp": 0.8443015326177609,
        "nullRatio": 3.171512583623982,
        "scaledA": 0.13736056394868904,
        "phase": 3.46777850879137
      },
      "limit": 1.9811320754716981
    },
    {
      "m": 54,
      "prime": false,
      "square": false,
      "n": 5,
      "first": {
        "t": "485",
        "s": "66",
        "scaled": 1.9821704201803498,
        "amp": 0.33490664957261707,
        "scaledAmp": 0.8441463170404128,
        "nullRatio": 3.169851211182893,
        "scaledA": 0.13614615535252206,
        "phase": 0.2435315674272961
      },
      "last": {
        "t": "429364731169925",
        "s": "58429139161866",
        "scaled": 1.9814814814814814,
        "amp": 1,
        "scaledAmp": 0.8442493093696223,
        "nullRatio": 3.1709533325953054,
        "scaledA": 0.13608276348795434,
        "phase": 5.32413712784196
      },
      "limit": 1.9814814814814814
    },
    {
      "m": 55,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "15841",
        "s": "2136",
        "scaled": 1.9818188392446414,
        "amp": 0.9999992138388697,
        "scaledAmp": 0.8441988799150033,
        "nullRatio": 3.170413552822207,
        "scaledA": 0.13484003240669057,
        "phase": 4.42035666520943
      },
      "last": {
        "t": "2830180058133209",
        "s": "381621401187924",
        "scaled": 1.981818181818182,
        "amp": 1,
        "scaledAmp": 0.8441989781961422,
        "nullRatio": 3.1704146045401584,
        "scaledA": 0.13483997249264842,
        "phase": 2.4489769401880928
      },
      "limit": 1.981818181818182
    },
    {
      "m": 56,
      "prime": false,
      "square": false,
      "n": 9,
      "first": {
        "t": "449",
        "s": "60",
        "scaled": 1.9829765723881976,
        "amp": 0.1371888728775745,
        "scaledAmp": 0.8440257657090819,
        "nullRatio": 3.168562551201719,
        "scaledA": 0.13370591695283673,
        "phase": 4.99377466054201
      },
      "last": {
        "t": "291977237261249",
        "s": "39017099520300",
        "scaled": 1.9821428571428568,
        "amp": 1,
        "scaledAmp": 0.84415043810278,
        "nullRatio": 3.16989529010862,
        "scaledA": 0.13363062095621217,
        "phase": 3.63160595878225
      },
      "limit": 1.9821428571428572
    },
    {
      "m": 57,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "151",
        "s": "20",
        "scaled": 1.9899969281589072,
        "amp": 0.010248625808946598,
        "scaledAmp": 0.8429742960772055,
        "nullRatio": 3.1573844252074417,
        "scaledA": 0.13312926943117412,
        "phase": 4.887396043022739
      },
      "last": {
        "t": "379300216730401",
        "s": "50239541010120",
        "scaled": 1.982456140350877,
        "amp": 1,
        "scaledAmp": 0.844103595157003,
        "nullRatio": 3.1693943584888182,
        "scaledA": 0.13245323570650439,
        "phase": 0.844947481442713
      },
      "limit": 1.9824561403508771
    },
    {
      "m": 58,
      "prime": false,
      "square": false,
      "n": 3,
      "first": {
        "t": "19603",
        "s": "2574",
        "scaled": 1.9827590734201623,
        "amp": 0.9999996268405612,
        "scaledAmp": 0.8440582941756487,
        "nullRatio": 3.168910127008724,
        "scaledA": 0.13130647300911585,
        "phase": 3.207462864685625
      },
      "last": {
        "t": "30131975818099",
        "s": "3956522259690",
        "scaled": 1.9827586206896548,
        "amp": 1,
        "scaledAmp": 0.8440583618816416,
        "nullRatio": 3.1689108505775305,
        "scaledA": 0.13130643285972254,
        "phase": 5.864239776690919
      },
      "limit": 1.9827586206896552
    },
    {
      "m": 59,
      "prime": true,
      "square": false,
      "n": 5,
      "first": {
        "t": "530",
        "s": "69",
        "scaled": 1.9836811709454487,
        "amp": 0.41835306093838315,
        "scaledAmp": 0.8439203686070472,
        "nullRatio": 3.167437085761588,
        "scaledA": 0.13024433070598707,
        "phase": 1.7786248035708725
      },
      "last": {
        "t": "669109811262650",
        "s": "87110677654869",
        "scaled": 1.983050847457627,
        "amp": 1,
        "scaledAmp": 0.8440146567097246,
        "nullRatio": 3.1684438728512445,
        "scaledA": 0.13018891098082389,
        "phase": 0.8790090478093865
      },
      "limit": 1.9830508474576272
    },
    {
      "m": 60,
      "prime": false,
      "square": false,
      "n": 8,
      "first": {
        "t": "1921",
        "s": "248",
        "scaled": 1.9833821056364649,
        "amp": 0.9956725680076971,
        "scaledAmp": 0.843965107822932,
        "nullRatio": 3.1679146894205337,
        "scaledA": 0.12910369563902221,
        "phase": 0.07200736309856097
      },
      "last": {
        "t": "6752708371622431",
        "s": "871770902169636",
        "scaled": 1.9833333333333332,
        "amp": 1,
        "scaledAmp": 0.8439724034936413,
        "nullRatio": 3.1679925918552536,
        "scaledA": 0.12909944487358055,
        "phase": 0.3747201315689997
      },
      "limit": 1.9833333333333334
    },
    {
      "m": 61,
      "prime": true,
      "square": false,
      "n": 1,
      "first": {
        "t": "1766319049",
        "s": "226153980",
        "scaled": 1.9836065573770494,
        "amp": 1,
        "scaledAmp": 0.8439315310624219,
        "nullRatio": 3.167556229239295,
        "scaledA": 0.12803687993289598,
        "phase": 0.7048149901905453
      },
      "last": {
        "t": "1766319049",
        "s": "226153980",
        "scaled": 1.9836065573770494,
        "amp": 1,
        "scaledAmp": 0.8439315310624219,
        "nullRatio": 3.167556229239295,
        "scaledA": 0.12803687993289598,
        "phase": 0.7048149901905453
      },
      "limit": 1.9836065573770492
    },
    {
      "m": 62,
      "prime": false,
      "square": false,
      "n": 6,
      "first": {
        "t": "7937",
        "s": "1008",
        "scaled": 1.9838739199342608,
        "amp": 0.9999841155311726,
        "scaledAmp": 0.8438915311226547,
        "nullRatio": 3.167129344282016,
        "scaledA": 0.1270003800094437,
        "phase": 6.143805084976729
      },
      "last": {
        "t": "251983622016063",
        "s": "32001951998008",
        "scaled": 1.9838709677419357,
        "amp": 1,
        "scaledAmp": 0.8438919728217174,
        "nullRatio": 3.1671340572775146,
        "scaledA": 0.1270001270001905,
        "phase": 4.847170143635424
      },
      "limit": 1.9838709677419355
    },
    {
      "m": 63,
      "prime": false,
      "square": false,
      "n": 12,
      "first": {
        "t": "127",
        "s": "16",
        "scaled": 1.9959470379178106,
        "amp": 0.024605888592536245,
        "scaledAmp": 0.842080806164283,
        "nullRatio": 3.147971959082772,
        "scaledA": 0.1269959389116893,
        "phase": 5.396829572551205
      },
      "last": {
        "t": "2139663144659048",
        "s": "269572217629441",
        "scaled": 1.9841269841269837,
        "amp": 1,
        "scaledAmp": 0.8438536663917559,
        "nullRatio": 3.1667253948185117,
        "scaledA": 0.12598815766974242,
        "phase": 3.885842031340866
      },
      "limit": 1.9841269841269842
    },
    {
      "m": 64,
      "prime": false,
      "square": true,
      "n": 9,
      "first": {
        "t": "800",
        "s": "100",
        "scaled": 1.96904999344173,
        "amp": 0.8461028286868869,
        "scaledAmp": 0.8461028286868869,
        "nullRatio": 3.1909729707761856,
        "scaledA": 0.12502539820748074,
        "phase": 2.0892625138040883
      },
      "last": {
        "t": "80000000000",
        "s": "10000000000",
        "scaled": 1.9687499999999998,
        "amp": 1,
        "scaledAmp": 0.8461474420349886,
        "nullRatio": 3.191459203646774,
        "scaledA": 0.12499999999999999,
        "phase": 5.6370653040422765
      },
      "limit": 1.96875
    }
  ],
  "controls": [
    {
      "s": 100,
      "n": 63,
      "mean": 0.3168425393105962,
      "random": 0.010867497522735584
    },
    {
      "s": 1000,
      "n": 63,
      "mean": 0.9440194956614654,
      "random": 0.15615494029458052
    },
    {
      "s": 10000,
      "n": 63,
      "mean": 0.9991642156787464,
      "random": 0.7753649068660206
    },
    {
      "s": 100000,
      "n": 63,
      "mean": 0.9999933996093574,
      "random": 0.9957552260746021
    }
  ],
  "maxRepeat": 2.220446049250313e-15
}
~~~

## Manager handoff / resume here
Scoped extension of PA14 and SC146: finite rational phase mixing cannot create an exact integer log in modular curvature units; nonetheless coherent differences approximate every integer, at fixed label with unbounded bandwidth demand. Suppress routine notification. Do not repeat another tagged-ray coherence sweep. Next: if justified by an independent physical hypothesis, analyze untuned path populations with actual stability/multiplicity weights (not externally selected Pell pairs); determine whether long-path amplitude loss outweighs collective multiplicity under finite detector bandwidth. Independently audit exact unit and Pell limits before integration. P1/G1 OPEN. Previous research preserved.
