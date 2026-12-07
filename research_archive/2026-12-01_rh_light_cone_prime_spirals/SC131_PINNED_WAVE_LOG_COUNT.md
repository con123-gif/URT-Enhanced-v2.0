# SC131 — local pinned-wave geometry: logarithmic frequencies are not sufficient for prime-log density

2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact scoped count asymptotic and control comparison. P1/G1 OPEN. Manager handoff: a continuum conservative wave can generate logarithmic-order ordered frequencies without inputting prime values, but ordinary logarithmic pinning yields the WRONG polynomial correction to its mode count. Matching prime-log density in this selected family requires a separately prescribed log-log correction; no physical mechanism selects that correction. Even mean density is not prime correlations. No user notification warranted.

## Continuity and scope
Read root AGENTS a45bff80; initial state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, claim ledger e1198f03 and closure ledger 93274569 (opening sections); current BOARD 3525a638 including M131 and relevant historical term matches; SPIRAL_COMPUTATION b5cf0ec0, SC130 83b66313 / commit 320cffe5e3f3c363e3d096eec175464550c4a7a4, SC130 resume independently constrained nonuniform wave geometry. Native CI summary 0d38108e unrelated PASS at 05:55 UTC. Board's M33 cites P-I1 exponential-wall Bessel quantization, P-I2 exponential strip count, PS2 cusp reflection: these are distinct from the slowly increasing local pinning studied here, and must not be rediscovered. M83 impedance matching concerns transport, not this discrete eigenproblem. Did not retrieve every auxiliary file, full earlier transcripts, or original receipts independently. No literature novelty claimed; ordinary spectral bracketing method. User's separate-lane directive supersedes old Cathedral queue. No old gates, workflows, other owner files or schedules touched.

## Physical model, energy, observable
An ideal semi-infinite transverse string under constant tension F>0 with constant linear mass density mu>0, displacement q(x,t), clamped at x=0, on passive local elastic supports. Their independent force per unit length is -mu Omega(x)^2 q, with Omega>=0. Uniform bare propagation speed c=sqrt(F/mu); energy integral [mu q_t^2+F q_x^2+mu Omega^2 q^2]/2 dx is conserved for finite-energy solutions with no boundary work. Local flux -F q_t q_x; static supports exchange momentum, so total transverse momentum is not conserved. Let x=L y, dimensionless time ct/L, G(y)=Omega(L y)L/c. Operator A=-d_y^2+G(y)^2 on the Dirichlet half-line is the positive Friedrichs realization. For G->infinity its form embeds compactly into L2 (tail controlled by G^2, bounded intervals by Rellich); eigenvalues discrete. Real modal angular frequencies are (c/L) sqrt(lambda_j). Count N(w)=# {lambda_j<=w^2} including multiplicities, not the number of initial excited modes. No primes, zeta zeros or measured arithmetic frequencies in dynamics. Material G is selected as a hypothesis, not autonomously generated; the b=3/2 member below is explicitly an arithmetic diagnostic AFTER deriving the family, not evidence of independent prime selection.

## Exact count and discriminant
Choose u=log(1+y), f_b(u)=u+b log(1+u), G_b(y)=f_b(u), b>=0. Unique turning point U satisfies f_b(U)=w, X=exp(U)-1. For a partition of [0,X] into M cells length h=X/M, Dirichlet/Neumann bracketing and monotonicity give
sum_j floor(h sqrt(w^2-G_b(jh)^2)/pi) <= N(w) <= sum_j [1+floor(h sqrt(w^2-G_b((j-1)h)^2)/pi)].
The remaining half-line y>X contributes no eigenvalue <=w^2, since potential exceeds w^2 almost everywhere there. Lower bounds use Dirichlet cuts and cell maximum potential; upper bounds Neumann cuts and minima. Endpoint equality included (zero Neumann mode counted). Upper minus lower <= 2M+h w/pi; monotone left/right Riemann integral gap h w/pi. Thus for W=(1/pi) integral_0^X sqrt(w^2-G_b(y)^2)dy, |N-W|<=M+h w/pi. Choose M=ceil(sqrt(X*w)) at large w; error O(sqrt(X*w)). No assumption of WKB quantization.

Substitute v=U-u:
W/(exp(U)*sqrt(w))=(1/pi) integral_0^U exp(-v) sqrt((w^2-f_b(U-v)^2)/w) dv.
For fixed v, f_b(U)-f_b(U-v)->v and f_b(U-v)/w->1, so integrand under the square root tends to 2v. Since f_b' in [1,1+b], the root is bounded by sqrt(2(1+b)v), giving integrable domination when extended by zero past U. Therefore W~exp(U)*sqrt(w/(2*pi)); bracketing error is relatively O(exp(-U/2)). U/w->1 and exp(U)=exp(w)/(1+U)^b. Result:
N_b(w) ~ exp(w) w^(1/2-b)/sqrt(2*pi).
Equivalently by inversion w_n=log n+(b-1/2)log log n+ (1/2)log(2*pi)+o(1), using simplicity of 1D scalar eigenvalues. This is an actual autonomous temporal eigenfrequency law in the ideal continuum; no prescribed hierarchy of oscillator frequencies, but a prescribed spatial support law. The required spatial extent is exponential in w; a finite string has finite optical length and ultimately ordinary linear count, so order of limits is crucial.

By the prime number theorem (comparison ONLY), # {p:log p<=w}~exp(w)/w. Ratio to that mean count is ~ w^(3/2-b)/sqrt(2*pi). b=0 gives divergence, b>3/2 gives vanishing, and b=3/2 gives 1/sqrt(2*pi), not 1. For the special b=3/2, a length rescaling of the pinning profile at fixed physical frequency unit changes this prefactor, but selecting it to match primes would be explicit arithmetic conditioning; no such rescaling performed. Even perfect mean count is insufficient for phase correlations, prime labels or zeros. Golden b=phi differs from 3/2 and asymptotically fails. This is a scoped obstruction to inferring prime frequencies from a logarithmic order law alone, not a falsification of every possible physical arithmetic generator.

Power controls G=y^a, a>0, same Hamiltonian: phase integral exactly W=(w^(1+1/a)/pi) integral_0^1 sqrt(1-z^(2a)) dz. Same bracketing gives relative error tending to zero. For a=1 half-harmonic oscillator odd full-line levels lambda=4j+3, j>=0, an independent exact control. For constant nonnegative shift d of log pinning G=log(1+y)+d, turning coordinate U=w-d, same proof gives N~exp(-d)*exp(w)*sqrt(w/(2*pi)): an arbitrary bounded physically calibrated gap change preserves exponential rate but changes prefactor. Bounded random log-band shifts used below are piecewise monotone on separate bands, with no derivative in energy density, so bracketing works separately on each band and exterior beyond exp(w+.3)-1 is forbidden. No claim of random asymptotic coefficient or prime relation. The bounded shift theorem and min-max comparisons bound counts between monotone shifted profiles at w for shifts of magnitude <=.3 (negative gap clipped at zero); no need for an uncontrolled WKB approximation.

## Executed numerical certificate
JavaScript sandbox, two executed batches (second tightens both finite-difference counts inside bounds). 25 monotone count brackets, 20 power controls including five exact oscillator count checks, 24 random spatial-profile count brackets (eight seeded profiles), five alternate-partition checks, and sixteen finite-difference Sturm inertia counts on eight finite truncated strings at dx<=.04,.02. All programmed assertions passed in both batches. In the second batch both FD counts within continuum count brackets (not a proof of discretization error); max change between grids =2 counts. Alternate partition intervals intersect and phase integral intervals intersect; finer cells do NOT necessarily tighten total count bounds because additional cuts contribute Neumann states. No claim of monotone convergence of those bounds. Floor computations use floating point with small guards, not interval arithmetic; analytic inequalities above are exact, numerical receipts approximate. At w=22, b=0: count bracket [6591889040,6592259267], relative width 5.62e-5, midpoint/(exp(w)/w)=40.45444. b=1,1.5,2,phi: ratios 2.07225,.52368,.14282,.38269. At w=22 random shifts changed normalized count relative to unshifted leading asymptotic from .85122 to 1.22159 (eight samples, no statistical universality claim). The huge counts are spectral *bounds*, not billions of resolved eigenvalues or observed modes. No independent continuum integrator, actual hardware, or high-frequency microscopic validity. Abrupt random pinning profiles are deliberately synthetic controls. No fundamental RH discovery.

Physical test: independently measure tension, linear density, support stiffness per length and physical length. In a long graded string or equivalent lossless transmission-line model, measure resonant frequencies via several spatial ports (avoid dark modes), compare integrated count against brackets and length truncation at fixed frequency units, and change the support law to a power profile or bounded offset. The energy ledger follows local flux and end reflection; no fitted constant, no prime-driven forcing. A finite system and breakdown of continuum at wavelengths comparable to support spacing sharply limit accessible asymptotic range. Independent physical calibration of the slow support law is missing.

## Executed replay
~~~javascript
function(){
 const phi=(1+Math.sqrt(5))/2,pi=Math.PI;
 let seed=20261207; const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
 function root(w,b){let l=0,r=w;for(let i=0;i<64;i++){let u=(l+r)/2;if(u+b*Math.log1p(u)>w)r=u;else l=u;}return (l+r)/2;}
 function count(w,segments,res=1){
  const X=segments.at(-1).r, step=Math.sqrt(X/w)/res; let lo=0,hi=0,wl=0,wh=0,M=0;
  for(const {l,r,g} of segments){const n=Math.max(1,Math.ceil((r-l)/step)),h=(r-l)/n;M+=n;
   const k=x=>Math.sqrt(Math.max(0,w*w-g(x)**2));
   let a=k(l);
   for(let i=1;i<=n;i++){const x=i===n?r:l+i*h,b=k(x); const low=h*b/pi,high=h*a/pi;
    lo+=Math.max(0,Math.floor(low-1e-10)); hi+=Math.floor(high+1e-10)+1; wl+=low;wh+=high;a=b;
   }
  }
  return {lo,hi,wl,wh,M,mid:(lo+hi)/2,width:(hi-lo)/Math.max(1,(lo+hi)/2)};
 }
 function fd(w,X,g,dx){const n=Math.ceil(X/dx),h=X/n,d=1/(h*h);let q=2*d+g(h)**2-w*w,neg=q<0?1:0;
  for(let i=2;i<n;i++){if(Math.abs(q)<1e-14)q=-1e-14;q=2*d+g(i*h)**2-w*w-d*d/q;neg+=q<0?1:0;}return neg;
 }
 const rows=[],fdr=[],controls=[],random=[];
 for(const b of [0,1,1.5,2,phi])for(const w of [6,10,14,18,22]){
   const U=root(w,b),X=Math.expm1(U),g=x=>{let u=Math.log1p(x);return u+b*Math.log1p(u);};
   const c=count(w,[{l:0,r:X,g}]); const norm=Math.exp(w)*w**(.5-b)/Math.sqrt(2*pi);
   rows.push({b,w,X,...c,asymRatio:(c.lo+c.hi)/2/norm,primeDensityRatio:(c.lo+c.hi)/2/(Math.exp(w)/w)});
   if(w===6||w===10&&b>=1.5){const Xf=Math.expm1(root(w+1,b)),n1=fd(w,Xf,g,.04),n2=fd(w,Xf,g,.02);if(Math.min(n1,n2)<c.lo||Math.max(n1,n2)>c.hi||Math.abs(n1-n2)>Math.max(2,.005*n2))throw Error("fd "+JSON.stringify({b,w,c,n1,n2}));fdr.push({b,w,Xf,n1,n2});}
 }
 for(const a of [.5,1,2,1/phi])for(const w of [6,10,14,18,22]){
   const X=w**(1/a),g=x=>x**a,c=count(w,[{l:0,r:X,g}]);
   if(a===1){const exact=Math.max(0,Math.floor((w*w-3)/4)+1);if(exact<c.lo||exact>c.hi)throw Error("oscillator");}
   controls.push({a,w,...c});
 }
 for(let s=0;s<8;s++){
  const shifts=Array.from({length:24},()=>.6*(rnd()-.5));
  for(const w of [14,18,22]){
   const segments=[];for(let j=0;j<w+1;j++){const r=Math.min(j+1,w+.3),l=j;if(r<=l)break; const c=shifts[j];segments.push({l:Math.expm1(l),r:Math.expm1(r),g:x=>Math.max(0,Math.log1p(x)+c)});}
   const c=count(w,segments),norm=Math.exp(w)*Math.sqrt(w/(2*pi));random.push({s,w,ratio:(c.lo+c.hi)/2/norm,width:c.width,shifts: w===22?shifts:undefined});
  }
 }
 const refine=[];
 for(const b of [0,1,1.5,2,phi]){
  const w=18,U=root(w,b),X=Math.expm1(U),g=x=>{let u=Math.log1p(x);return u+b*Math.log1p(u);}; const seg=[{l:0,r:X,g}],c=count(w,seg),d=count(w,seg,2);
  if(c.lo>d.hi||d.lo>c.hi||d.wl>c.wh||c.wl>d.wh)throw Error("refine");
  refine.push({b,c:[c.lo,c.hi],d:[d.lo,d.hi]});
 }
 return {rows,fdr,controls,random,refine};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Complete second-batch numerical receipt
~~~json
{
  "rows": [
    {
      "b": 0,
      "w": 6,
      "X": 402.4287934927351,
      "lo": 334,
      "hi": 399,
      "wl": 358.3394109188996,
      "wh": 373.7110585333499,
      "M": 50,
      "mid": 366.5,
      "width": 0.17735334242837653,
      "asymRatio": 0.9296541161957045,
      "primeDensityRatio": 5.450776036489322
    },
    {
      "b": 0,
      "w": 10,
      "X": 22025.465794806718,
      "lo": 26397,
      "hi": 27016,
      "wl": 26633.410486166213,
      "wh": 26782.579071491527,
      "M": 470,
      "mid": 26706.5,
      "width": 0.023177878044670773,
      "asymRatio": 0.9610856454190746,
      "primeDensityRatio": 12.124732242018016
    },
    {
      "b": 0,
      "w": 14,
      "X": 1202603.2841647768,
      "lo": 1743218,
      "hi": 1748627,
      "wl": 1745269.1399448707,
      "wh": 1746574.9896532272,
      "M": 4104,
      "mid": 1745922.5,
      "width": 0.003098075659142946,
      "asymRatio": 0.9725862637125566,
      "primeDensityRatio": 20.324985801107385
    },
    {
      "b": 0,
      "w": 18,
      "X": 65659968.13733051,
      "lo": 108754010,
      "hi": 108799331,
      "wl": 108771206.77400811,
      "wh": 108782149.61428048,
      "M": 34379,
      "mid": 108776670.5,
      "width": 0.00041664264765301856,
      "asymRatio": 0.9787882990174879,
      "primeDensityRatio": 29.819996791421037
    },
    {
      "b": 0,
      "w": 22,
      "X": 3584912845.131592,
      "lo": 6591889040,
      "hi": 6592259267,
      "wl": 6592029435.800804,
      "wh": 6592118828.114417,
      "M": 280835,
      "mid": 6592074153.5,
      "width": 0.000056162444684186604,
      "asymRatio": 0.9827025340362728,
      "primeDensityRatio": 40.454437137431185
    },
    {
      "b": 1,
      "w": 6,
      "X": 74.7302967293026,
      "lo": 59,
      "hi": 87,
      "wl": 69.60344300134338,
      "wh": 76.09091361399389,
      "M": 22,
      "mid": 73,
      "width": 0.3835616438356164,
      "asymRatio": 1.1110191074862714,
      "primeDensityRatio": 1.085693453379865
    },
    {
      "b": 1,
      "w": 10,
      "X": 2495.5745701838932,
      "lo": 3085,
      "hi": 3293,
      "wl": 3164.5464245101193,
      "wh": 3214.8227572568535,
      "M": 158,
      "mid": 3189,
      "width": 0.06522420821574161,
      "asymRatio": 1.1476240328165161,
      "primeDensityRatio": 1.4478037601256417
    },
    {
      "b": 1,
      "w": 14,
      "X": 96391.03615230738,
      "lo": 144657,
      "hi": 146188,
      "wl": 145244.0448282573,
      "wh": 145613.7101264113,
      "M": 1162,
      "mid": 145422.5,
      "width": 0.010527944437758945,
      "asymRatio": 1.1341299302153158,
      "primeDensityRatio": 1.6929217921537403
    },
    {
      "b": 1,
      "w": 18,
      "X": 4049554.4830806693,
      "lo": 6906909,
      "hi": 6918164,
      "wl": 6911163.350528518,
      "wh": 6913880.8766562855,
      "M": 8538,
      "mid": 6912536.5,
      "width": 0.001628201167545372,
      "asymRatio": 1.1196001551560946,
      "primeDensityRatio": 1.895000235832561
    },
    {
      "b": 1,
      "w": 22,
      "X": 179209221.32383096,
      "lo": 337633719,
      "hi": 337716496,
      "wl": 337665146.44681877,
      "wh": 337685132.9014148,
      "M": 62791,
      "mid": 337675107.5,
      "width": 0.00024513799851237183,
      "asymRatio": 1.1074438597130776,
      "primeDensityRatio": 2.072254663880135
    },
    {
      "b": 1.5,
      "w": 6,
      "X": 38.79840349764219,
      "lo": 30,
      "hi": 50,
      "wl": 36.938014260199424,
      "wh": 41.56923253574215,
      "M": 16,
      "mid": 40,
      "width": 0.5,
      "asymRatio": 1.4911944700404074,
      "primeDensityRatio": 0.5949005223999261
    },
    {
      "b": 1.5,
      "w": 10,
      "X": 991.0294541381631,
      "lo": 1244,
      "hi": 1375,
      "wl": 1292.399708934294,
      "wh": 1323.9451562094441,
      "M": 100,
      "mid": 1309.5,
      "width": 0.10003818251240931,
      "asymRatio": 1.490220789938624,
      "primeDensityRatio": 0.5945120802397391
    },
    {
      "b": 1.5,
      "w": 14,
      "X": 31426.950160667366,
      "lo": 48111,
      "hi": 48985,
      "wl": 48441.987658452934,
      "wh": 48652.90501538432,
      "M": 664,
      "mid": 48548,
      "width": 0.01800280135124001,
      "asymRatio": 1.4166630496067385,
      "primeDensityRatio": 0.5651667875705602
    },
    {
      "b": 1.5,
      "w": 18,
      "X": 1136628.1779657044,
      "lo": 1972491,
      "hi": 1978454,
      "wl": 1974753.994074461,
      "wh": 1976193.5165650242,
      "M": 4524,
      "mid": 1975472.5,
      "width": 0.003018518354469627,
      "asymRatio": 1.3574778545841937,
      "primeDensityRatio": 0.5415553109022627
    },
    {
      "b": 1.5,
      "w": 22,
      "X": 44639040.303279266,
      "lo": 85313343,
      "hi": 85354656,
      "wl": 85329018.95140386,
      "wh": 85338994.03125714,
      "M": 31338,
      "mid": 85333999.5,
      "width": 0.0004841329392981282,
      "asymRatio": 1.3126716750246796,
      "primeDensityRatio": 0.5236802314527141
    },
    {
      "b": 2,
      "w": 6,
      "X": 22.39572316938559,
      "lo": 16,
      "hi": 31,
      "wl": 21.700130915882117,
      "wh": 25.26452096240752,
      "M": 12,
      "mid": 23.5,
      "width": 0.6382978723404256,
      "asymRatio": 2.145941015829648,
      "primeDensityRatio": 0.34950405690995656
    },
    {
      "b": 2,
      "w": 10,
      "X": 437.8911989318192,
      "lo": 553,
      "hi": 640,
      "wl": 588.5062724307264,
      "wh": 609.3100183550354,
      "M": 67,
      "mid": 596.5,
      "width": 0.14585079631181894,
      "asymRatio": 2.1466219365790273,
      "primeDensityRatio": 0.27081058103322214
    },
    {
      "b": 2,
      "w": 14,
      "X": 11269.144122118592,
      "lo": 17616,
      "hi": 18140,
      "wl": 17815.374811578837,
      "wh": 17941.553504444673,
      "M": 398,
      "mid": 17878,
      "width": 0.029309766193086475,
      "asymRatio": 1.9519926317691678,
      "primeDensityRatio": 0.2081249861618702
    },
    {
      "b": 2,
      "w": 18,
      "X": 346942.27039753494,
      "lo": 613699,
      "hi": 616993,
      "wl": 614927.6212216432,
      "wh": 615723.0725152992,
      "M": 2499,
      "mid": 615346,
      "width": 0.00535308590614061,
      "asymRatio": 1.793979183667859,
      "primeDensityRatio": 0.16869072808781888
    },
    {
      "b": 2,
      "w": 22,
      "X": 11979810.631889299,
      "lo": 23261821,
      "hi": 23283223,
      "wl": 23269965.85054989,
      "wh": 23275133.231362477,
      "M": 16235,
      "mid": 23272522,
      "width": 0.0009196252988825191,
      "asymRatio": 1.6791473293796915,
      "primeDensityRatio": 0.14281950663109821
    },
    {
      "b": 1.618033988749895,
      "w": 6,
      "X": 33.774116880949656,
      "lo": 25,
      "hi": 44,
      "wl": 32.318011810984814,
      "wh": 36.61826593111806,
      "M": 15,
      "mid": 34.5,
      "width": 0.5507246376811594,
      "asymRatio": 1.5890650803354187,
      "primeDensityRatio": 0.5131017005699362
    },
    {
      "b": 1.618033988749895,
      "w": 10,
      "X": 809.5525063142281,
      "lo": 1016,
      "hi": 1134,
      "wl": 1063.0158578786406,
      "wh": 1091.6479207836062,
      "M": 90,
      "mid": 1075,
      "width": 0.10976744186046512,
      "asymRatio": 1.6054159304749214,
      "primeDensityRatio": 0.48804924494671215
    },
    {
      "b": 1.618033988749895,
      "w": 14,
      "X": 24458.741075527552,
      "lo": 37628,
      "hi": 38400,
      "wl": 37918.17167437426,
      "wh": 38104.1724034379,
      "M": 586,
      "mid": 38014,
      "width": 0.02030830746567054,
      "asymRatio": 1.5146798823941179,
      "primeDensityRatio": 0.4425362581920424
    },
    {
      "b": 1.618033988749895,
      "w": 18,
      "X": 852423.1221794876,
      "lo": 1485732,
      "hi": 1490896,
      "wl": 1487691.0824233955,
      "wh": 1488937.6430987464,
      "M": 3918,
      "mid": 1488314,
      "width": 0.0034696979266471994,
      "asymRatio": 1.438537384604328,
      "primeDensityRatio": 0.4080058573279002
    },
    {
      "b": 1.618033988749895,
      "w": 22,
      "X": 32502147.756154824,
      "lo": 62341803,
      "hi": 62377055,
      "wl": 62355167.20746655,
      "wh": 62363678.72943527,
      "M": 26741,
      "mid": 62359429,
      "width": 0.0005653034443275611,
      "asymRatio": 1.3816169308921258,
      "primeDensityRatio": 0.38268920246705523
    }
  ],
  "fdr": [
    {
      "b": 0,
      "w": 6,
      "Xf": 1095.6331584284585,
      "n1": 366,
      "n2": 366
    },
    {
      "b": 1,
      "w": 6,
      "Xf": 176.48131687053157,
      "n1": 73,
      "n2": 73
    },
    {
      "b": 1.5,
      "w": 6,
      "Xf": 85.06972349768854,
      "n1": 39,
      "n2": 39
    },
    {
      "b": 1.5,
      "w": 10,
      "Xf": 2313.487386293715,
      "n1": 1311,
      "n2": 1309
    },
    {
      "b": 2,
      "w": 6,
      "Xf": 45.72908973764267,
      "n1": 23,
      "n2": 23
    },
    {
      "b": 2,
      "w": 10,
      "Xf": 964.9354330433144,
      "n1": 600,
      "n2": 599
    },
    {
      "b": 1.618033988749895,
      "w": 6,
      "Xf": 72.7898341627171,
      "n1": 34,
      "n2": 34
    },
    {
      "b": 1.618033988749895,
      "w": 10,
      "Xf": 1864.6121970891195,
      "n1": 1079,
      "n2": 1078
    }
  ],
  "controls": [
    {
      "a": 0.5,
      "w": 6,
      "lo": 37,
      "hi": 56,
      "wl": 43.31149149225218,
      "wh": 47.895153853298766,
      "M": 15,
      "mid": 46.5,
      "width": 0.40860215053763443
    },
    {
      "a": 0.5,
      "w": 10,
      "lo": 191,
      "hi": 232,
      "wl": 206.88039728393298,
      "wh": 216.8275812271764,
      "M": 32,
      "mid": 211.5,
      "width": 0.1938534278959811
    },
    {
      "a": 0.5,
      "w": 14,
      "lo": 549,
      "hi": 618,
      "wl": 573.5972253810621,
      "wh": 590.0772692997097,
      "M": 53,
      "mid": 583.5,
      "width": 0.11825192802056556
    },
    {
      "a": 0.5,
      "w": 18,
      "lo": 1186,
      "hi": 1287,
      "wl": 1224.976287333658,
      "wh": 1249.0851607911109,
      "M": 77,
      "mid": 1236.5,
      "width": 0.08168216740800648
    },
    {
      "a": 0.5,
      "w": 22,
      "lo": 2189,
      "hi": 2325,
      "wl": 2242.6294726678616,
      "wh": 2275.2195079379094,
      "M": 104,
      "mid": 2257,
      "width": 0.06025697828976517
    },
    {
      "a": 1,
      "w": 6,
      "lo": 5,
      "hi": 12,
      "wl": 7.817005547358972,
      "wh": 9.726864864461717,
      "M": 6,
      "mid": 8.5,
      "width": 0.8235294117647058
    },
    {
      "a": 1,
      "w": 10,
      "lo": 19,
      "hi": 32,
      "wl": 23.11342244617091,
      "wh": 26.29652130800882,
      "M": 10,
      "mid": 25.5,
      "width": 0.5098039215686274
    },
    {
      "a": 1,
      "w": 14,
      "lo": 41,
      "hi": 59,
      "wl": 46.422444433901425,
      "wh": 50.87878284047449,
      "M": 14,
      "mid": 50,
      "width": 0.36
    },
    {
      "a": 1,
      "w": 18,
      "lo": 68,
      "hi": 91,
      "wl": 77.73885201655037,
      "wh": 83.4684299678586,
      "M": 18,
      "mid": 79.5,
      "width": 0.2893081761006289
    },
    {
      "a": 1,
      "w": 22,
      "lo": 105,
      "hi": 134,
      "wl": 117.06026457624736,
      "wh": 124.06308207229077,
      "M": 22,
      "mid": 119.5,
      "width": 0.24267782426778242
    },
    {
      "a": 2,
      "w": 6,
      "lo": 2,
      "hi": 7,
      "wl": 3.2666427847948922,
      "wh": 4.436187970214525,
      "M": 4,
      "mid": 4.5,
      "width": 1.1111111111111112
    },
    {
      "a": 2,
      "w": 10,
      "lo": 5,
      "hi": 12,
      "wl": 7.678594838702271,
      "wh": 9.356235242185171,
      "M": 6,
      "mid": 8.5,
      "width": 0.8235294117647058
    },
    {
      "a": 2,
      "w": 14,
      "lo": 11,
      "hi": 21,
      "wl": 13.228528037259226,
      "wh": 15.312789476874043,
      "M": 8,
      "mid": 16,
      "width": 0.625
    },
    {
      "a": 2,
      "w": 18,
      "lo": 15,
      "hi": 26,
      "wl": 19.5251956025266,
      "wh": 22.226144500403926,
      "M": 9,
      "mid": 20.5,
      "width": 0.5365853658536586
    },
    {
      "a": 2,
      "w": 22,
      "lo": 19,
      "hi": 32,
      "wl": 26.843968232056987,
      "wh": 29.829979645385094,
      "M": 11,
      "mid": 25.5,
      "width": 0.5098039215686274
    },
    {
      "a": 0.6180339887498948,
      "w": 6,
      "lo": 18,
      "hi": 32,
      "wl": 22.673805722251316,
      "wh": 25.826514558960938,
      "M": 11,
      "mid": 25,
      "width": 0.56
    },
    {
      "a": 0.6180339887498948,
      "w": 10,
      "lo": 80,
      "hi": 107,
      "wl": 89.73025053486008,
      "wh": 96.02045574507548,
      "M": 21,
      "mid": 93.5,
      "width": 0.2887700534759358
    },
    {
      "a": 0.6180339887498948,
      "w": 14,
      "lo": 203,
      "hi": 244,
      "wl": 219.48630126397188,
      "wh": 229.44728645546448,
      "M": 32,
      "mid": 223.5,
      "width": 0.18344519015659955
    },
    {
      "a": 0.6180339887498948,
      "w": 18,
      "lo": 404,
      "hi": 461,
      "wl": 426.7082365975722,
      "wh": 440.6958469615829,
      "M": 44,
      "mid": 432.5,
      "width": 0.13179190751445086
    },
    {
      "a": 0.6180339887498948,
      "w": 22,
      "lo": 694,
      "hi": 769,
      "wl": 724.7261693997704,
      "wh": 742.6706268192736,
      "M": 58,
      "mid": 731.5,
      "width": 0.10252904989747096
    }
  ],
  "random": [
    {
      "s": 0,
      "w": 14,
      "ratio": 0.9467639548980109,
      "width": 0.0037574254163410935
    },
    {
      "s": 0,
      "w": 18,
      "ratio": 0.7585893556426769,
      "width": 0.0006056693251284975
    },
    {
      "s": 0,
      "w": 22,
      "ratio": 1.0770746569778418,
      "width": 0.00005703397142035883,
      "shifts": [
        0.009610418882220983,
        -0.27586928741075095,
        0.2160134034231305,
        0.25197367002256216,
        -0.18526491103693843,
        -0.1344029762316495,
        0.22762879729270935,
        -0.034545569261536,
        -0.22203427450731397,
        -0.05913350307382643,
        -0.2525631772354245,
        0.2190529887098819,
        -0.08232690012082457,
        0.15821716818027198,
        -0.22649394907057285,
        -0.09893591157160699,
        0.24343205457553266,
        0.2822831222321838,
        0.25567430946975944,
        0.021610935078933833,
        0.2833530460484326,
        -0.22938544903881847,
        0.12707944437861443,
        0.05379509688355028
      ]
    },
    {
      "s": 1,
      "w": 14,
      "ratio": 0.8107724223664693,
      "width": 0.004273607041145492
    },
    {
      "s": 1,
      "w": 18,
      "ratio": 1.1500597907007084,
      "width": 0.0004140105310461795
    },
    {
      "s": 1,
      "w": 22,
      "ratio": 1.22159234107129,
      "width": 0.000052073246378846335,
      "shifts": [
        0.025280875246971844,
        -0.20948875048197804,
        -0.1207552308216691,
        0.04105734494514763,
        -0.081264394428581,
        -0.07449545008130372,
        0.20259420163929462,
        -0.14487556940875948,
        0.13447066834196447,
        -0.06913730786181986,
        -0.03572791200131178,
        -0.261083199782297,
        0.028523155767470595,
        0.24749463270418345,
        -0.05485728532075882,
        -0.18120775236748157,
        0.10763130141422152,
        -0.0663727092090994,
        -0.2921554924920201,
        0.020500503899529576,
        -0.05710585182532668,
        -0.17636876818723976,
        -0.28222608156502244,
        0.1732237646821886
      ]
    },
    {
      "s": 2,
      "w": 14,
      "ratio": 1.1632901517334127,
      "width": 0.002907202953269981
    },
    {
      "s": 2,
      "w": 18,
      "ratio": 1.1552959599876256,
      "width": 0.00039111265498596395
    },
    {
      "s": 2,
      "w": 22,
      "ratio": 0.8512183641093504,
      "width": 0.00007297763808853737,
      "shifts": [
        0.028548403736203907,
        0.27336978851817545,
        -0.011126000247895717,
        0.2360781550873071,
        0.1327374835498631,
        -0.1985533804167062,
        -0.12389733418822288,
        0.13145113200880587,
        0.03714774129912257,
        -0.11427329429425298,
        0.1864556422457099,
        0.01954982397146523,
        -0.2876131131313741,
        -0.27549421680159863,
        -0.06958089731633663,
        0.19853530847467482,
        -0.2740204081870615,
        -0.27829678491689264,
        -0.014273007027804851,
        -0.03538217316381633,
        -0.1701447176747024,
        0.20545329968445003,
        0.2952980428934097,
        -0.2835120634641498
      ]
    },
    {
      "s": 3,
      "w": 14,
      "ratio": 0.8080503411872466,
      "width": 0.004194935950532157
    },
    {
      "s": 3,
      "w": 18,
      "ratio": 0.8323732302423036,
      "width": 0.0005529107939398265
    },
    {
      "s": 3,
      "w": 22,
      "ratio": 1.133664638714757,
      "width": 0.00005471426662918797,
      "shifts": [
        -0.17579688029363752,
        0.0394700167234987,
        0.17122746538370848,
        -0.0615413989406079,
        -0.2554308316670358,
        -0.06343978908844292,
        0.026708343252539634,
        -0.15330678275786339,
        0.1690707511268556,
        -0.16633978695608675,
        0.007757703401148319,
        -0.1671054198872298,
        -0.0073970074765384196,
        0.23777089859358966,
        0.1466222785413265,
        -0.0101702147629112,
        -0.03508745105937123,
        0.20216618380509316,
        0.2087389564141631,
        -0.24693393143825232,
        0.03941352674737573,
        -0.257750040711835,
        -0.04487508349120617,
        0.24329258375801144
      ]
    },
    {
      "s": 4,
      "w": 14,
      "ratio": 0.8706974811474191,
      "width": 0.003921258769489932
    },
    {
      "s": 4,
      "w": 18,
      "ratio": 0.8422880662215317,
      "width": 0.0005646808846856638
    },
    {
      "s": 4,
      "w": 22,
      "ratio": 1.0339720484935526,
      "width": 0.00006147913390313978,
      "shifts": [
        -0.2703794122673571,
        0.2504364611115307,
        0.0920724542811513,
        0.2436031170655042,
        0.02007424207404256,
        0.21942907939665018,
        0.130023492872715,
        0.29611473963595925,
        0.1286333288066089,
        -0.06672739558853209,
        -0.2765012176707387,
        0.15229739737696946,
        -0.032990316208451984,
        0.13555391016416252,
        0.013956786319613456,
        0.1613894382957369,
        0.09641999518498778,
        0.2341260754968971,
        -0.1525427436456084,
        -0.06872592265717685,
        0.12522984640672802,
        -0.04826905732043087,
        -0.11099550649523734,
        -0.2538082012441009
      ]
    },
    {
      "s": 5,
      "w": 14,
      "ratio": 0.7857313923514446,
      "width": 0.004345998172270263
    },
    {
      "s": 5,
      "w": 18,
      "ratio": 0.8957648227678612,
      "width": 0.0005178807820157518
    },
    {
      "s": 5,
      "w": 22,
      "ratio": 1.128753068361044,
      "width": 0.0000564633481131169,
      "shifts": [
        0.24546494660899043,
        0.08189511350356042,
        0.20544529762119054,
        0.17566369590349495,
        -0.04493545135483146,
        -0.04052561712451279,
        -0.161203395947814,
        0.25900074862875044,
        0.1627520545385778,
        0.20522160991095006,
        -0.15812219213694334,
        0.19977403809316455,
        0.02239780845120549,
        0.25375302652828396,
        -0.0018772244453430175,
        0.2546208991203457,
        -0.20625092284753918,
        0.1242879835423082,
        -0.002553455717861652,
        0.2507620100397617,
        0.1764022179879248,
        -0.15646286574192345,
        -0.20995829142630099,
        0.11660442003048956
      ]
    },
    {
      "s": 6,
      "w": 14,
      "ratio": 0.8989098624677367,
      "width": 0.0038638786835049565
    },
    {
      "s": 6,
      "w": 18,
      "ratio": 1.0677930944731413,
      "width": 0.0004530028388708795
    },
    {
      "s": 6,
      "w": 22,
      "ratio": 1.2029382117032201,
      "width": 0.00005278793407601304,
      "shifts": [
        0.11389203434810041,
        0.28011405556462704,
        -0.01002050545066595,
        0.15980551396496592,
        0.014773318637162447,
        0.29984530652873215,
        -0.24950947836041448,
        -0.02282708524726331,
        0.08756958274170756,
        -0.2986460755113512,
        -0.11719974819570779,
        -0.16922467681579292,
        -0.16353602400049566,
        0.14129135864786804,
        -0.05960587374866008,
        0.07463929527439177,
        0.11460739066824316,
        0.00859284116886556,
        -0.25941261034458873,
        -0.2335930428933352,
        0.28191875489428636,
        -0.2428688042331487,
        -0.2547253981232643,
        -0.0516703428234905
      ]
    },
    {
      "s": 7,
      "w": 14,
      "ratio": 1.1089772093629977,
      "width": 0.002990311501246382
    },
    {
      "s": 7,
      "w": 18,
      "ratio": 0.9355588644225772,
      "width": 0.0004939194926807987
    },
    {
      "s": 7,
      "w": 22,
      "ratio": 1.0504105163367579,
      "width": 0.000058620688815647375,
      "shifts": [
        -0.035747486818581815,
        0.1561440838035196,
        0.2727338371798396,
        -0.16802744376473128,
        0.06080829435959458,
        0.06780968788079918,
        0.26236057095229626,
        0.07100515463389456,
        0.19665776705369353,
        -0.0886541670653969,
        0.06420625392347575,
        -0.14354724283330142,
        0.16726368265226482,
        -0.2769924551714212,
        0.27519657388329505,
        -0.08121612458489835,
        -0.12813389422371982,
        0.07135804644785822,
        0.19390440490096808,
        0.27120856759138406,
        0.18261083224788308,
        -0.16281180870719253,
        0.21575244404375551,
        0.2785627158824354
      ]
    }
  ],
  "refine": [
    {
      "b": 0,
      "c": [
        108754010,
        108799331
      ],
      "d": [
        108739381,
        108813609
      ]
    },
    {
      "b": 1,
      "c": [
        6906909,
        6918164
      ],
      "d": [
        6903261,
        6921695
      ]
    },
    {
      "b": 1.5,
      "c": [
        1972491,
        1978454
      ],
      "d": [
        1970571,
        1980337
      ]
    },
    {
      "b": 2,
      "c": [
        613699,
        616993
      ],
      "d": [
        612611,
        618006
      ]
    },
    {
      "b": 1.618033988749895,
      "c": [
        1485732,
        1490896
      ],
      "d": [
        1484062,
        1492520
      ]
    }
  ]
}
~~~

## Resume here
Retire prescribed log pinning as a sufficient mechanism for prime-log density. Next investigate a physically autonomous support/geometry field whose equilibrium could select a log-log correction from a local energy balance, comparing generic material forces and boundary conditions. Require finite energy and independent calibration, not an inverse-designed potential chosen to match the prime count. Manager audit requested on the count proof, limits, and no-fit discriminator. No board edit.
