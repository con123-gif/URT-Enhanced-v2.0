# C122 — finite-aperture crossover certificate, independent extension of M117
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped bracketing and phase integral identities; numerical observations finite. P1/G1 OPEN.
Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M117, C121 1fede1dd and CERTIFICATION tail; latest Cathedral CI summary c6e08aeb (run 47667550838, 15:56:21Z) predates this certificate. M117 refers to M33 infinite exponential wall counting and identifies finite aperture caveat; C121 certified junction mass and port visibility, not the aperture crossover. Directory searched for counting/aperture/junction work, historical auxiliaries not exhaustively recovered; M33 primary note not located in inspected BOARD. No changes to protected or prior files. Manager has not yet posted a new assignment in inspected board; this is an independently selected extension, not a claim of completing a new manager assignment.

## Physical hypothesis and discriminator
If logarithmic temporal mode density reflects the exponential confining medium, it must stop when the physical wave turning point passes the end of a finite waveguide. Test by moving a reflecting end without altering any material coefficients; measure free temporal eigenfrequencies after initial preparation, count all lines with multiplicity rather than peak height. Compare against ordinary power-law and randomized smooth material cutoff profiles. No zeta, primes or fitted spectrum inputs.

Scalar lossless wave u_tt=u_ss-V(s)u, Dirichlet ends 0,L. Length unit ell, time ell/c, V dimensionless physical squared cutoff in units (c/ell)^2. Positive conserved H=integral (u_t^2+u_s^2+V u^2)/2 ds; boundary flux -u_t u_s is zero. V=exp(2s) is prescribed, not dynamically generated. The turning point is log(w). The phase volume A_L(w)=pi^-1 integral_0^L sqrt(max(0,w^2-V(s))) ds. For exponential V, exact integration gives A_L(w)=[F(w,1)-F(w,exp L)]/pi, where F(w,v)=0 if w<=v; otherwise F=w[log(w/v)+log(1+sqrt(1-(v/w)^2))-sqrt(1-(v/w)^2)]. This formula is for phase volume, NOT exact eigenvalue counting. At fixed w, its derivative in L is sqrt(max(0,w^2-exp(2L)))/pi. Below the turning point frequency exp L, increasing L leaves A unchanged. Actual eigenfrequencies can still shift via evanescent tails; count equality in a finite grid of tested frequencies is not a theorem for all cutoffs. For fixed L and w->infinity, bounded V and min-max comparison with free Dirichlet spectrum imply N_L(w)=L*w/pi+O(1), regardless of exponential, power or random control; expansion of A yields L*w/pi - integral V/(2*pi*w)+O(w^-3) for fixed L. Thus infinite aperture logarithmic density cannot persist at arbitrarily high frequencies in any fixed finite device of this type. Order of limits matters.

Exact continuum bracketing: subdivide into cells of length h_j, insert Dirichlet or release to Neumann at cell ends. By quadratic-form inclusion, direct sum Dirichlet with cellwise upper potential Vmax yields lower count; direct sum Neumann with cellwise lower potential Vmin yields upper count. Each constant-potential cell count at cutoff w is floor(h_j sqrt(w^2-Vmax)/pi) for w^2>Vmax else zero, and 1+floor(h_j sqrt(w^2-Vmin)/pi) for w^2>=Vmin else zero. For monotone potentials extrema are endpoints. Random perturbation is monotone because sum k|a_k|<2 and exp derivative >=2; also positive since sum |a_k|<1. Formula exact, floating-point evaluation of floors not interval certified. Brackets need not tightly certify individual counts.

## Executed experiment
JavaScript local execution, 108 cases, 216 independent fine/coarse Sturm LDL counts on Dirichlet centered differences; three potentials, three apertures, 12 frequency cutoffs, meshes h=.0001,.00005. No eigensystem truncation: inertia counts all modes below cutoff. Analytic phase integral for exponential; midpoint quadrature for controls. Continuum cell bracketing across 5 partitions, best lower and upper. All assertions passed on two executions. Maximum grid count discrepancy 0; maximum absolute phase-volume minus fine count 0.9868298991550546; widest continuum bracket 28 modes. Six below-turning-point margin aperture extensions had zero measured count difference; seven high-frequency extensions agreed with phase-volume count difference within one mode. At w=512, L=3,4,5 exponential counts 488,651,811; power controls 488,651,814; random 488,651,811. Ratios to free count volume 0.99525–0.99893 across all cases at w=512. The identical random counts are not proof of identical frequencies. Observable distinction is aperture dependence, not arithmetic mode placement. All profiles, grids, cutoff windows, random seed, tolerances investigator-selected. No temporal trajectory, no interval certification of floating-point inertia near exact poles, no lab or independent CI replay. Tiny pivot guard used; continuum brackets relatively loose. Energy conservation analytic. Not an autonomous hierarchy or new fundamental RH law; no notification warranted.

## Executed replay (Node-compatible JavaScript)
~~~javascript
function run(){
 const pi=Math.PI,Ls=[3,4,5],ws=[8,12,20,32,48,64,96,128,192,256,384,512];let seed=122;const rand=()=>((seed=(1664525*seed+1013904223)>>>0)/2**32);
 const a=Array.from({length:6},()=>.03*(2*rand()-1)),b=Array.from({length:6},()=>2*pi*rand());
 const V=(kind,s)=>kind==="power"?1+s**4:Math.exp(2*s)+(kind==="random"?a.reduce((t,x,k)=>t+x*Math.cos((k+1)*s+b[k]),0):0);
 if(a.reduce((t,x,k)=>t+Math.abs(x)*(k+1),0)>=2)throw Error("nonmonotone");
 function F(w,v){if(w<=v)return 0;const r=Math.sqrt(1-(v/w)**2);return w*(Math.log(w/v)+Math.log1p(r)-r)}
 function phase(kind,L,w){if(kind==="exp")return (F(w,1)-F(w,Math.exp(L)))/pi;let sum=0,n=20000;for(let j=0;j<n;j++)sum+=Math.sqrt(Math.max(0,w*w-V(kind,L*(j+.5)/n)));return sum*L/n/pi}
 function count(kind,L,w,h0){let J=Math.round(L/h0),h=L/J,p=1,k=0;for(let j=1;j<J;j++){let q=2+h*h*(V(kind,j*h)-w*w)-(j===1?0:1/p);if(Math.abs(q)<1e-14)q=-1e-14;if(q<0)k++;p=q;}return k}
 function bracket(kind,L,w){let bestlo=0,besthi=Infinity;for(let J of [8,16,32,64,128]){let h=L/J,lo=0,hi=0;for(let j=0;j<J;j++){let v0=V(kind,j*h),v1=V(kind,(j+1)*h);if(v1<v0)throw Error("monotonic");let r=w*w-v1;if(r>0)lo+=Math.floor(h*Math.sqrt(r)/pi);r=w*w-v0;if(r>=0)hi+=1+Math.floor(h*Math.sqrt(r)/pi);}bestlo=Math.max(bestlo,lo);besthi=Math.min(besthi,hi);}return [bestlo,besthi]}
 let rows=[],maxRef=0,maxPhase=0,maxBracket=0,high={},below=[],above=[];
 for(let kind of ["exp","power","random"])for(let L of Ls)for(let w of ws){const coarse=count(kind,L,w,.0001),fine=count(kind,L,w,.00005),A=phase(kind,L,w),[lo,hi]=bracket(kind,L,w);maxRef=Math.max(maxRef,Math.abs(coarse-fine));maxPhase=Math.max(maxPhase,Math.abs(fine-A));maxBracket=Math.max(maxBracket,hi-lo);if(fine<lo||fine>hi||Math.abs(fine-coarse)>1||Math.abs(fine-A)>2)throw Error(JSON.stringify({kind,L,w,coarse,fine,A,lo,hi}));rows.push({kind,L,w,coarse,fine,A,lo,hi});if(w===512)high[kind+L]={ratio:fine*pi/(L*w),count:fine,action:A};}
 for(let i=0;i<Ls.length-1;i++)for(let w of ws){let x=rows.find(r=>r.kind==="exp"&&r.L===Ls[i]&&r.w===w),y=rows.find(r=>r.kind==="exp"&&r.L===Ls[i+1]&&r.w===w);if(w<.8*Math.exp(x.L))below.push(y.fine-x.fine);if(w>2*Math.exp(y.L))above.push({L:x.L,w,dN:y.fine-x.fine,pred:y.A-x.A});}
 if(below.some(x=>x!==0)||above.some(x=>Math.abs(x.dN-x.pred)>2))throw Error("aperture prediction");
 return {n:rows.length,solves:rows.length*2,maxRef,maxPhase,maxBracket,high,below,above,randomCoefficients:a,randomPhases:b,rows};
}
console.log(JSON.stringify(run(),null,2));
~~~

## Numerical receipt
~~~json
{
  "n": 108,
  "solves": 216,
  "maxRef": 0,
  "maxPhase": 0.9868298991550546,
  "maxBracket": 28,
  "high": {
    "exp3": {
      "ratio": 0.9981101659842572,
      "count": 488,
      "action": 488.86142571578864
    },
    "exp4": {
      "ratio": 0.9986214929135524,
      "count": 651,
      "action": 651.4348266022325
    },
    "exp5": {
      "ratio": 0.995246735180204,
      "count": 811,
      "action": 811.4130007143763
    },
    "power3": {
      "ratio": 0.9981101659842572,
      "count": 488,
      "action": 488.9079446661154
    },
    "power4": {
      "ratio": 0.9986214929135524,
      "count": 651,
      "action": 651.8337327690141
    },
    "power5": {
      "ratio": 0.9989282890711296,
      "count": 814,
      "action": 814.6774086878726
    },
    "random3": {
      "ratio": 0.9981101659842572,
      "count": 488,
      "action": 488.86143209680534
    },
    "random4": {
      "ratio": 0.9986214929135524,
      "count": 651,
      "action": 651.4348273223242
    },
    "random5": {
      "ratio": 0.995246735180204,
      "count": 811,
      "action": 811.4129978204057
    }
  },
  "below": [
    0,
    0,
    0,
    0,
    0,
    0
  ],
  "above": [
    {
      "L": 3,
      "w": 128,
      "dN": 40,
      "pred": 39.09704870872561
    },
    {
      "L": 3,
      "w": 192,
      "dN": 60,
      "pred": 60.0345910830913
    },
    {
      "L": 3,
      "w": 256,
      "dN": 81,
      "pred": 80.68085371237208
    },
    {
      "L": 3,
      "w": 384,
      "dN": 122,
      "pred": 121.69530413293774
    },
    {
      "L": 3,
      "w": 512,
      "dN": 163,
      "pred": 162.5734008864439
    },
    {
      "L": 4,
      "w": 384,
      "dN": 118,
      "pred": 118.19591114583642
    },
    {
      "L": 4,
      "w": 512,
      "dN": 160,
      "pred": 159.97817411214373
    }
  ],
  "randomCoefficients": [
    -0.012999037862755358,
    -0.009334424491971732,
    -0.008763420875184237,
    -0.018968187673017382,
    0.0115776491118595,
    0.020551996305584908
  ],
  "randomPhases": [
    5.844894604441131,
    2.5804850202674894,
    3.587851988139463,
    3.7103073760750376,
    0.9503606256947181,
    1.7885106363383452
  ],
  "rows": [
    {
      "kind": "exp",
      "L": 3,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.523826829387067,
      "lo": 0,
      "hi": 6
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.326190027885751,
      "lo": 5,
      "hi": 13
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121918378031477,
      "lo": 13,
      "hi": 23
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 32,
      "coarse": 29,
      "fine": 29,
      "A": 29.499544483283913,
      "lo": 23,
      "hi": 32
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 48,
      "coarse": 45,
      "fine": 45,
      "A": 45.153880251402924,
      "lo": 40,
      "hi": 48
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 64,
      "coarse": 60,
      "fine": 60,
      "A": 60.60873054964047,
      "lo": 56,
      "hi": 64
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 96,
      "coarse": 91,
      "fine": 91,
      "A": 91.33780399700912,
      "lo": 88,
      "hi": 96
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 128,
      "coarse": 121,
      "fine": 121,
      "A": 121.9800283354921,
      "lo": 120,
      "hi": 128
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 192,
      "coarse": 183,
      "fine": 183,
      "A": 183.17947181944402,
      "lo": 176,
      "hi": 184
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 256,
      "coarse": 244,
      "fine": 244,
      "A": 244.33680110558532,
      "lo": 240,
      "hi": 248
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 384,
      "coarse": 366,
      "fine": 366,
      "A": 366.60956374038955,
      "lo": 360,
      "hi": 368
    },
    {
      "kind": "exp",
      "L": 3,
      "w": 512,
      "coarse": 488,
      "fine": 488,
      "A": 488.86142571578864,
      "lo": 488,
      "hi": 496
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.523826829387067,
      "lo": 3,
      "hi": 9
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.326190027885751,
      "lo": 4,
      "hi": 10
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121918378031477,
      "lo": 13,
      "hi": 22
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 32,
      "coarse": 32,
      "fine": 32,
      "A": 32.17860597107644,
      "lo": 26,
      "hi": 38
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 48,
      "coarse": 54,
      "fine": 54,
      "A": 54.46088677693374,
      "lo": 46,
      "hi": 61
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 64,
      "coarse": 77,
      "fine": 77,
      "A": 77.31311260997347,
      "lo": 71,
      "hi": 84
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 96,
      "coarse": 119,
      "fine": 119,
      "A": 119.64812858082803,
      "lo": 115,
      "hi": 126
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 128,
      "coarse": 161,
      "fine": 161,
      "A": 161.0770770442177,
      "lo": 157,
      "hi": 167
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 192,
      "coarse": 243,
      "fine": 243,
      "A": 243.21406290253532,
      "lo": 239,
      "hi": 248
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 256,
      "coarse": 325,
      "fine": 325,
      "A": 325.0176548179574,
      "lo": 319,
      "hi": 328
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 384,
      "coarse": 488,
      "fine": 488,
      "A": 488.3048678733273,
      "lo": 486,
      "hi": 495
    },
    {
      "kind": "exp",
      "L": 4,
      "w": 512,
      "coarse": 651,
      "fine": 651,
      "A": 651.4348266022325,
      "lo": 648,
      "hi": 656
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.523826829387067,
      "lo": 2,
      "hi": 7
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.326190027885751,
      "lo": 6,
      "hi": 12
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121918378031477,
      "lo": 12,
      "hi": 20
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 32,
      "coarse": 32,
      "fine": 32,
      "A": 32.17860597107644,
      "lo": 27,
      "hi": 39
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 48,
      "coarse": 54,
      "fine": 54,
      "A": 54.46088677693374,
      "lo": 48,
      "hi": 62
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 64,
      "coarse": 78,
      "fine": 78,
      "A": 78.4741595885668,
      "lo": 70,
      "hi": 87
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 96,
      "coarse": 130,
      "fine": 130,
      "A": 130.10030420386394,
      "lo": 120,
      "hi": 143
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 128,
      "coarse": 185,
      "fine": 185,
      "A": 185.18781082852976,
      "lo": 170,
      "hi": 198
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 192,
      "coarse": 295,
      "fine": 295,
      "A": 295.57212175570936,
      "lo": 287,
      "hi": 306
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 256,
      "coarse": 400,
      "fine": 400,
      "A": 400.2638757321934,
      "lo": 391,
      "hi": 406
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 384,
      "coarse": 606,
      "fine": 606,
      "A": 606.5007790191637,
      "lo": 600,
      "hi": 613
    },
    {
      "kind": "exp",
      "L": 5,
      "w": 512,
      "coarse": 811,
      "fine": 811,
      "A": 811.4130007143763,
      "lo": 803,
      "hi": 815
    },
    {
      "kind": "power",
      "L": 3,
      "w": 8,
      "coarse": 6,
      "fine": 6,
      "A": 6.22123370766795,
      "lo": 0,
      "hi": 8
    },
    {
      "kind": "power",
      "L": 3,
      "w": 12,
      "coarse": 10,
      "fine": 10,
      "A": 10.707525677473743,
      "lo": 7,
      "hi": 16
    },
    {
      "kind": "power",
      "L": 3,
      "w": 20,
      "coarse": 18,
      "fine": 18,
      "A": 18.675704458240833,
      "lo": 16,
      "hi": 24
    },
    {
      "kind": "power",
      "L": 3,
      "w": 32,
      "coarse": 30,
      "fine": 30,
      "A": 30.298254719681466,
      "lo": 24,
      "hi": 32
    },
    {
      "kind": "power",
      "L": 3,
      "w": 48,
      "coarse": 45,
      "fine": 45,
      "A": 45.664698884901405,
      "lo": 40,
      "hi": 48
    },
    {
      "kind": "power",
      "L": 3,
      "w": 64,
      "coarse": 60,
      "fine": 60,
      "A": 60.986829899155055,
      "lo": 56,
      "hi": 64
    },
    {
      "kind": "power",
      "L": 3,
      "w": 96,
      "coarse": 91,
      "fine": 91,
      "A": 91.58759826127661,
      "lo": 88,
      "hi": 96
    },
    {
      "kind": "power",
      "L": 3,
      "w": 128,
      "coarse": 122,
      "fine": 122,
      "A": 122.1667934887253,
      "lo": 120,
      "hi": 128
    },
    {
      "kind": "power",
      "L": 3,
      "w": 192,
      "coarse": 183,
      "fine": 183,
      "A": 183.3037086834984,
      "lo": 176,
      "hi": 184
    },
    {
      "kind": "power",
      "L": 3,
      "w": 256,
      "coarse": 244,
      "fine": 244,
      "A": 244.42990749434892,
      "lo": 240,
      "hi": 248
    },
    {
      "kind": "power",
      "L": 3,
      "w": 384,
      "coarse": 366,
      "fine": 366,
      "A": 366.67160083078136,
      "lo": 360,
      "hi": 368
    },
    {
      "kind": "power",
      "L": 3,
      "w": 512,
      "coarse": 488,
      "fine": 488,
      "A": 488.9079446661154,
      "lo": 488,
      "hi": 496
    },
    {
      "kind": "power",
      "L": 4,
      "w": 8,
      "coarse": 6,
      "fine": 6,
      "A": 6.221233540554133,
      "lo": 4,
      "hi": 11
    },
    {
      "kind": "power",
      "L": 4,
      "w": 12,
      "coarse": 11,
      "fine": 11,
      "A": 11.504641024781503,
      "lo": 6,
      "hi": 14
    },
    {
      "kind": "power",
      "L": 4,
      "w": 20,
      "coarse": 23,
      "fine": 23,
      "A": 23.60728630986593,
      "lo": 20,
      "hi": 30
    },
    {
      "kind": "power",
      "L": 4,
      "w": 32,
      "coarse": 39,
      "fine": 39,
      "A": 39.6657601587373,
      "lo": 36,
      "hi": 45
    },
    {
      "kind": "power",
      "L": 4,
      "w": 48,
      "coarse": 60,
      "fine": 60,
      "A": 60.412112751095,
      "lo": 56,
      "hi": 64
    },
    {
      "kind": "power",
      "L": 4,
      "w": 64,
      "coarse": 80,
      "fine": 80,
      "A": 80.96350381429433,
      "lo": 78,
      "hi": 87
    },
    {
      "kind": "power",
      "L": 4,
      "w": 96,
      "coarse": 121,
      "fine": 121,
      "A": 121.88349279276312,
      "lo": 120,
      "hi": 128
    },
    {
      "kind": "power",
      "L": 4,
      "w": 128,
      "coarse": 162,
      "fine": 162,
      "A": 162.71447669438305,
      "lo": 160,
      "hi": 168
    },
    {
      "kind": "power",
      "L": 4,
      "w": 192,
      "coarse": 244,
      "fine": 244,
      "A": 244.28874512251187,
      "lo": 240,
      "hi": 248
    },
    {
      "kind": "power",
      "L": 4,
      "w": 256,
      "coarse": 325,
      "fine": 325,
      "A": 325.8194425482741,
      "lo": 320,
      "hi": 328
    },
    {
      "kind": "power",
      "L": 4,
      "w": 384,
      "coarse": 488,
      "fine": 488,
      "A": 488.83742390756265,
      "lo": 488,
      "hi": 496
    },
    {
      "kind": "power",
      "L": 4,
      "w": 512,
      "coarse": 651,
      "fine": 651,
      "A": 651.8337327690141,
      "lo": 648,
      "hi": 656
    },
    {
      "kind": "power",
      "L": 5,
      "w": 8,
      "coarse": 6,
      "fine": 6,
      "A": 6.2212329610341515,
      "lo": 3,
      "hi": 9
    },
    {
      "kind": "power",
      "L": 5,
      "w": 12,
      "coarse": 11,
      "fine": 11,
      "A": 11.504641214165325,
      "lo": 9,
      "hi": 17
    },
    {
      "kind": "power",
      "L": 5,
      "w": 20,
      "coarse": 25,
      "fine": 25,
      "A": 24.837090498156094,
      "lo": 18,
      "hi": 29
    },
    {
      "kind": "power",
      "L": 5,
      "w": 32,
      "coarse": 47,
      "fine": 47,
      "A": 47.44924595124274,
      "lo": 43,
      "hi": 54
    },
    {
      "kind": "power",
      "L": 5,
      "w": 48,
      "coarse": 74,
      "fine": 74,
      "A": 74.21841583944781,
      "lo": 70,
      "hi": 79
    },
    {
      "kind": "power",
      "L": 5,
      "w": 64,
      "coarse": 100,
      "fine": 100,
      "A": 100.25746072328063,
      "lo": 95,
      "hi": 104
    },
    {
      "kind": "power",
      "L": 5,
      "w": 96,
      "coarse": 151,
      "fine": 151,
      "A": 151.73423648136682,
      "lo": 148,
      "hi": 157
    },
    {
      "kind": "power",
      "L": 5,
      "w": 128,
      "coarse": 202,
      "fine": 202,
      "A": 202.93078949494284,
      "lo": 199,
      "hi": 208
    },
    {
      "kind": "power",
      "L": 5,
      "w": 192,
      "coarse": 305,
      "fine": 305,
      "A": 305.0540293014854,
      "lo": 303,
      "hi": 312
    },
    {
      "kind": "power",
      "L": 5,
      "w": 256,
      "coarse": 407,
      "fine": 407,
      "A": 407.0444645845501,
      "lo": 400,
      "hi": 408
    },
    {
      "kind": "power",
      "L": 5,
      "w": 384,
      "coarse": 610,
      "fine": 610,
      "A": 610.8937142928357,
      "lo": 608,
      "hi": 616
    },
    {
      "kind": "power",
      "L": 5,
      "w": 512,
      "coarse": 814,
      "fine": 814,
      "A": 814.6774086878726,
      "lo": 808,
      "hi": 816
    },
    {
      "kind": "random",
      "L": 3,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.524356222019343,
      "lo": 0,
      "hi": 6
    },
    {
      "kind": "random",
      "L": 3,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.32672166153935,
      "lo": 5,
      "hi": 13
    },
    {
      "kind": "random",
      "L": 3,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121966925825365,
      "lo": 13,
      "hi": 23
    },
    {
      "kind": "random",
      "L": 3,
      "w": 32,
      "coarse": 29,
      "fine": 29,
      "A": 29.49963960938879,
      "lo": 23,
      "hi": 32
    },
    {
      "kind": "random",
      "L": 3,
      "w": 48,
      "coarse": 45,
      "fine": 45,
      "A": 45.15394663837904,
      "lo": 40,
      "hi": 48
    },
    {
      "kind": "random",
      "L": 3,
      "w": 64,
      "coarse": 60,
      "fine": 60,
      "A": 60.60878093793877,
      "lo": 56,
      "hi": 64
    },
    {
      "kind": "random",
      "L": 3,
      "w": 96,
      "coarse": 91,
      "fine": 91,
      "A": 91.33783784551646,
      "lo": 88,
      "hi": 96
    },
    {
      "kind": "random",
      "L": 3,
      "w": 128,
      "coarse": 121,
      "fine": 121,
      "A": 121.98005378540107,
      "lo": 120,
      "hi": 128
    },
    {
      "kind": "random",
      "L": 3,
      "w": 192,
      "coarse": 183,
      "fine": 183,
      "A": 183.17948881555606,
      "lo": 176,
      "hi": 184
    },
    {
      "kind": "random",
      "L": 3,
      "w": 256,
      "coarse": 244,
      "fine": 244,
      "A": 244.33681386030807,
      "lo": 240,
      "hi": 248
    },
    {
      "kind": "random",
      "L": 3,
      "w": 384,
      "coarse": 366,
      "fine": 366,
      "A": 366.6095722471522,
      "lo": 360,
      "hi": 368
    },
    {
      "kind": "random",
      "L": 3,
      "w": 512,
      "coarse": 488,
      "fine": 488,
      "A": 488.86143209680534,
      "lo": 488,
      "hi": 496
    },
    {
      "kind": "random",
      "L": 4,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.524356643682495,
      "lo": 3,
      "hi": 9
    },
    {
      "kind": "random",
      "L": 4,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.326723418114387,
      "lo": 4,
      "hi": 10
    },
    {
      "kind": "random",
      "L": 4,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121963299236782,
      "lo": 13,
      "hi": 22
    },
    {
      "kind": "random",
      "L": 4,
      "w": 32,
      "coarse": 32,
      "fine": 32,
      "A": 32.178649994552046,
      "lo": 26,
      "hi": 38
    },
    {
      "kind": "random",
      "L": 4,
      "w": 48,
      "coarse": 54,
      "fine": 54,
      "A": 54.46085570220177,
      "lo": 46,
      "hi": 61
    },
    {
      "kind": "random",
      "L": 4,
      "w": 64,
      "coarse": 77,
      "fine": 77,
      "A": 77.3131039547558,
      "lo": 71,
      "hi": 84
    },
    {
      "kind": "random",
      "L": 4,
      "w": 96,
      "coarse": 119,
      "fine": 119,
      "A": 119.64812938485446,
      "lo": 115,
      "hi": 126
    },
    {
      "kind": "random",
      "L": 4,
      "w": 128,
      "coarse": 161,
      "fine": 161,
      "A": 161.0770787750021,
      "lo": 157,
      "hi": 167
    },
    {
      "kind": "random",
      "L": 4,
      "w": 192,
      "coarse": 243,
      "fine": 243,
      "A": 243.21406452604734,
      "lo": 239,
      "hi": 248
    },
    {
      "kind": "random",
      "L": 4,
      "w": 256,
      "coarse": 325,
      "fine": 325,
      "A": 325.0176561507139,
      "lo": 319,
      "hi": 328
    },
    {
      "kind": "random",
      "L": 4,
      "w": 384,
      "coarse": 488,
      "fine": 488,
      "A": 488.304868815096,
      "lo": 486,
      "hi": 495
    },
    {
      "kind": "random",
      "L": 4,
      "w": 512,
      "coarse": 651,
      "fine": 651,
      "A": 651.4348273223242,
      "lo": 648,
      "hi": 656
    },
    {
      "kind": "random",
      "L": 5,
      "w": 8,
      "coarse": 4,
      "fine": 4,
      "A": 4.524355307785542,
      "lo": 2,
      "hi": 7
    },
    {
      "kind": "random",
      "L": 5,
      "w": 12,
      "coarse": 8,
      "fine": 8,
      "A": 8.326724143266848,
      "lo": 6,
      "hi": 12
    },
    {
      "kind": "random",
      "L": 5,
      "w": 20,
      "coarse": 17,
      "fine": 17,
      "A": 17.121971601797267,
      "lo": 12,
      "hi": 20
    },
    {
      "kind": "random",
      "L": 5,
      "w": 32,
      "coarse": 32,
      "fine": 32,
      "A": 32.17865178117591,
      "lo": 27,
      "hi": 39
    },
    {
      "kind": "random",
      "L": 5,
      "w": 48,
      "coarse": 54,
      "fine": 54,
      "A": 54.46085942467292,
      "lo": 48,
      "hi": 62
    },
    {
      "kind": "random",
      "L": 5,
      "w": 64,
      "coarse": 78,
      "fine": 78,
      "A": 78.47412685958565,
      "lo": 70,
      "hi": 87
    },
    {
      "kind": "random",
      "L": 5,
      "w": 96,
      "coarse": 130,
      "fine": 130,
      "A": 130.10027375430894,
      "lo": 120,
      "hi": 143
    },
    {
      "kind": "random",
      "L": 5,
      "w": 128,
      "coarse": 185,
      "fine": 185,
      "A": 185.18778980084073,
      "lo": 170,
      "hi": 198
    },
    {
      "kind": "random",
      "L": 5,
      "w": 192,
      "coarse": 295,
      "fine": 295,
      "A": 295.572111671532,
      "lo": 287,
      "hi": 306
    },
    {
      "kind": "random",
      "L": 5,
      "w": 256,
      "coarse": 400,
      "fine": 400,
      "A": 400.2638692120229,
      "lo": 391,
      "hi": 406
    },
    {
      "kind": "random",
      "L": 5,
      "w": 384,
      "coarse": 606,
      "fine": 606,
      "A": 606.5007750457166,
      "lo": 600,
      "hi": 613
    },
    {
      "kind": "random",
      "L": 5,
      "w": 512,
      "coarse": 811,
      "fine": 811,
      "A": 811.4129978204057,
      "lo": 803,
      "hi": 815
    }
  ]
}
~~~

Manager handoff: keep finite aperture crossover separate from M117 junction multiplicity and C121 port weights. A measured logarithmic count that persists far beyond an independently measured maximum cutoff would falsify this finite waveguide model; a crossover agrees with conventional wave mechanics, not RH. No schedules or old evidence changed. Next certify autonomous junction dynamics once a distinct candidate is posted, avoiding prior dark-sector and assembly lanes.
