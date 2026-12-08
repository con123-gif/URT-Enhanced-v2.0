# SC149 — Passive hyperbolic return interferometer: fixed-band matched-port suppression
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped passive-network theorem and finite certificate. P1/G1 OPEN. No RH proof, empirical discovery, or literature-novelty claim.

## Continuity
Root AGENTS read; native state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, manager BOARD dfd032f0 (targeted search and latest M150 excerpt), SC148 bb61901a020e56e3fa0298e8e7c8115e6d89869f read, main computation b5cf0ec0, arithmetic e3034a7c and URT bf50a2e6 searched for overlaps. Native CI e6beb598 is unrelated PASS at cb7fb0b (run 47955630957), not a test of this work. Recovered 26 Nov Golden Tunnel and 30 Nov–1 Dec logarithmic prime resonators and equal splitting: earlier prime-labelled amplitudes were imposed, not independently generated; no raw historical certificates recovered. SC9–11 metric binary string trees address different eigenvalue problems. SC148 used unnormalized primitive orbit weights, not a passive interferometer. This is a new premise, not a rerun. Full historical transcripts, other specialist records, and all long board text not exhaustively checked. No native operator or CI claim. Manager handoff is this separate owned note; old projects, peer files, protected workflows, gates and schedules untouched.

## Physical model and exact result
An ideal lossless binary splitter of depth n with identical 50:50 directional couplers produces N=2^n equal-amplitude outgoing paths. Each path receives a positive, frequency-independent delay, then a reverse balanced combiner (unitary Hadamard network) collects into N orthogonal output ports. Physically this is a feed-forward multiport delay interferometer, not a closed recurrent billiard; matched return means collection into the time-reversed spatial superposition, not reversing the physical time delay. All ports are included in the energy ledger. No zeta inputs. An actual implementation can use lossless optical or acoustic directional couplers and prescribed line lengths. Let R be a length unit, v the speed, x=omega R/v, ell a dimensionless delay. Matched port amplitude is F_n(x)=N^(-1) sum_w exp(i theta_w+i x ell_w). Full transfer is H D(x) H with H the normalized n-fold real Hadamard, D diagonal phases, so norm preserved exactly for each x. Static relative phases theta_w may be arbitrary, independent of x. For a finite-energy pulse, integrating over all ports preserves energy by Parseval. No claim for a nonlinear or frequency-dependent coupler.

Use ordered positive determinant-one integer branches A=L R_b, B=L² R_b, L=[[1,1],[0,1]], R_b=[[1,0],[b,1]], b=1 or 2. Start with seed A; for each binary word w of length n multiply by A or B according to its bits. Let t_w=tr(A M_1 ... M_n), t0=2+b, ell_w=2[acosh(t_w/2)-acosh(t0/2)]. Prefix delay is monotone (each positive matrix multiplication increases trace), so individual edge increments are positive and telescoping; this builds a variable-delay tree determined by the branch history, not fixed edge increments. b=1 contains the golden elementary shear pair of SC148 (A has expanding eigenvalue phi²); b=2 is a non-golden control. B is a different positive branch, not the original symmetric two shear choice. Neither golden ratio nor primality is a receiver optimization criterion. Control ell_w=sqrt(t_w)-sqrt(t0) uses the same branch population with a generic power-law delay map; not a claim of same material geometry. Total depth n counts binary branch choices, not equal physical time.

Claim: at every fixed nonzero dimensionless Gaussian receiver bandwidth Bwidth, the energy fraction in the matched port tends to zero at least as O(n^(-1/2)) for ANY static path phases and ANY carrier center. No normalization by matched-port signal is used. This is an absolute incident-energy bound; exponential path count does not rescue this monotone passive tree.

Proof: flip one bit A to B keeping others fixed. Cyclic invariance of trace gives old t=tr(AQ), new t+delta=tr(BQ), where Q is the product of all remaining factors including seed. Every A or B has first column entrywise >= second, so Q12<=Q11 and Q22<=Q21. All entries positive. Hence t=(1+b)Q11+Q21+bQ12+Q22 <=(1+2b)Q11+2Q21, while delta=bQ11+Q21 >= c t, c=b/(1+2b). Since derivative of 2 acosh(t/2) is 2/sqrt(t²-4)>2/t, ell increases by more than g=2 log(1+c)>0 per bit flip. For power control sqrt(t) the increase is >=sqrt(t0)(sqrt(1+c)-1), use that positive g instead. Thus any interval of width g (half-open) contains a set of words with no pair comparable by coordinatewise order: an antichain. A random maximal Boolean chain is produced by a uniformly random order of bit flips; a word of weight k belongs to it with probability 1/binom(n,k). A chain intersects an antichain at most once, so sum of reciprocal binomials over that antichain <=1. Consequently, under uniform split path probabilities, every interval of width g has mass <=a_n=binom(n,floor(n/2))/2^n ~ sqrt(2/(pi n)).

A unit-energy spectral pulse with Gaussian intensity at any carrier x0 and standard deviation Bwidth has matched fraction
Q = sum_(w,u) N^(-2) exp(i(theta_w-theta_u)+i x0(ell_w-ell_u)) exp(-Bwidth²(ell_w-ell_u)²/2).
Triangle bounds Q by its zero-carrier all-equal-phase counterpart. For fixed ell_u, partition ell_w into centered bins of width g. Each mass <=a_n, Gaussian sup is 1 in central bin and exp(-Bwidth²g²(|k|-1/2)²/2) in bin k!=0. The resulting bound is a_n [1+2 sum_(k>=1) exp(-Bwidth²g²(k-1/2)²/2)] <= a_n [3+sqrt(2pi)/(Bwidth g)], also <=1 by unitary energy. For last inequality compare decreasing Gaussian samples to first term <=1 plus integral from zero to infinity. Bound valid at fixed Bwidth, no uniform limit as bandwidth tends to zero. At infinite bandwidth the exact all-coherent matched fraction is sum of squared exact delay-class masses, <=a_n; arbitrary phase case is at most this. For independent uniform static random phases ensemble-mean Q=1/N exactly at any carrier or width. Individual random samples need not match their expectation, especially where trace degeneracies exist. At zero bandwidth and x0=0, equal phases give Q=1 exactly, so noncommuting limits are physical and measurable. Physical bandwidth = (v/R) Bwidth. No fitted constants.

Discriminating test: independently calibrate each splitter and delay, hold input Gaussian bandwidth and carrier fixed, increase binary depth and measure absolute matched and orthogonal port integrated energies. Phase adjustment may redirect power but cannot exceed the all-coherent bound. This rules out the specified monotone split/collect tree as a way to sustain absolute broadband prime-selective signal merely by increasing path count. It does not rule out a different interferometer with nonmonotone branch delay, dynamically correlated phase, frequency-dependent combining or resonant recirculation. No universal law of all wave networks.

## Executed finite certificate
JavaScript sandbox, three geometries (b=1 logarithmic, b=2 logarithmic, b=1 square-root power), depths 4,8,12, bandwidths 1,8,32,128. Three independent pseudorandom static phase controls per configuration. Exhaustive bit-flip gap and sliding interval mass tests; explicit normalized Hadamard transform across all ports at four frequencies with equal and scrambled phases; Gaussian response via trace-class aggregation and pair truncation at 6/Bwidth, absolute per-response truncation error <=exp(-18) by total probability 1. Full untruncated pair calculation at depths <=8, independent direct frequency quadrature (trapezoid step .001 over standard Gaussian [-8,8]) at depth 4, Bwidth=1. All programmed assertions passed. The quadrature is an independent evaluation of the same ideal transfer, not laboratory data; no confidence interval for physical realizations. Delays computed in double precision from exact-safe integer traces; no determinant subtraction at large traces needed. Prime labels m=2..16 only introduced after path generation for quadratic receiver difference-frequency response at d=log m, compared to symmetric displaced delays. Contrast is descriptive and can be ill-conditioned near zero. No search for preferred target or adjusted fitting. Random phase samples and labels are not independent physical trials. Complete per-label values reconstructed by executable below. Reported comparisons are absolute incident-energy fractions, not renormalized by total matched energy.

## Executable source (JavaScript, no dependencies)
~~~javascript
function run(){
 const pi=Math.PI, seeds0=[149,150,151], bands=[1,8,32,128], depths=[4,8,12], result=[];
 function check(ok,m){if(!ok)throw Error(m)}
 function maxBin(n){let c=1;for(let k=1;k<=Math.floor(n/2);k++)c*= (n-k+1)/k;return c/2**n}
 function prime(m){for(let k=2;k*k<=m;k++)if(m%k===0)return false;return m>1}
 function search(a,x){let l=0,r=a.length;while(l<r){let m=(l+r)>>1;if(a[m]<x)l=m+1;else r=m}return l}
 function simulate(b,kind,n){
  const N=2**n,t0=2+b,c=b/(1+2*b),g=kind==="log"?2*Math.log1p(c):Math.sqrt(t0)*(Math.sqrt(1+c)-1);
  const trace=new Float64Array(N), ell=new Float64Array(N), seed=seeds0.slice(), phases=Array.from({length:3},()=>new Float64Array(N));
  function rng(k){seed[k]=(Math.imul(seed[k],1664525)+1013904223)>>>0;return seed[k]/2**32}
  for(let j=0;j<N;j++){
   let a=1+b,d=1,u=1,v=b;
   for(let i=0;i<n;i++){let k=1+((j>>i)&1);[a,u,v,d]=[a*(1+k*b)+u*b,a*k+u,v*(1+k*b)+d*b,v*k+d]}
   let t=a+d;check(Number.isSafeInteger(t)&&t>t0,"trace");trace[j]=t;
   ell[j]=kind==="log"?2*(Math.acosh(t/2)-Math.acosh(t0/2)):Math.sqrt(t)-Math.sqrt(t0);
   for(let k=0;k<3;k++)phases[k][j]=2*pi*rng(k);
  }
  let gap=Infinity;for(let j=0;j<N;j++)for(let i=0;i<n;i++)if(!(j&(1<<i)))gap=Math.min(gap,ell[j|(1<<i)]-ell[j]);
  check(gap>=g-1e-10,"uniform gap");
  let map=new Map();for(let j=0;j<N;j++){
   let t=trace[j],v=map.get(t);if(!v){v={l:ell[j],a:[0,0,0,0,0,0,0]};map.set(t,v)}v.a[0]+=1/N;
   for(let k=0;k<3;k++){v.a[1+2*k]+=Math.cos(phases[k][j])/N;v.a[2+2*k]+=Math.sin(phases[k][j])/N}
  }
  let data=[...map.values()].sort((a,b)=>a.l-b.l),L=data.map(z=>z.l),A=data.map(z=>z.a),cap=maxBin(n),maxMass=0,mass=0,r=0;
  for(let i=0;i<L.length;i++){while(r<L.length&&L[r]-L[i]<g){mass+=A[r][0];r++}maxMass=Math.max(maxMass,mass);mass-=A[i][0]}
  check(maxMass<=cap+1e-10,"antichain mass");
  function response(B,d,full=false){
   let re=[0,0,0,0],im=[0,0,0,0];
   for(let i=0;i<L.length;i++){let start=full?0:search(L,L[i]+d-6/B),end=full?L.length:search(L,L[i]+d+6/B),a=A[i];
    for(let j=start;j<end;j++){let z=A[j],h=Math.exp(-.5*(B*(L[j]-L[i]-d))**2);re[0]+=h*z[0]*a[0];
     for(let k=0;k<3;k++){let x=1+2*k,y=x+1;re[k+1]+=h*(z[x]*a[x]+z[y]*a[y]);im[k+1]+=h*(z[y]*a[x]-z[x]*a[y])}
    }
   }return {re,im,abs:re.map((x,k)=>Math.hypot(x,im[k]))}
  }
  let unitErr=0,matchedErr=0;
  for(let omega of [0,.7,3,11])for(let mode of [-1,0]){
   let re=Float64Array.from(ell,(l,j)=>Math.cos(omega*l+(mode<0?0:phases[mode][j]))/Math.sqrt(N));
   let im=Float64Array.from(ell,(l,j)=>Math.sin(omega*l+(mode<0?0:phases[mode][j]))/Math.sqrt(N));
   let directRe=re.reduce((s,x)=>s+x,0)/Math.sqrt(N),directIm=im.reduce((s,x)=>s+x,0)/Math.sqrt(N);
   for(let h=1;h<N;h*=2)for(let i=0;i<N;i+=2*h)for(let j=i;j<i+h;j++){let k=j+h,x=re[j],y=im[j];re[j]=(x+re[k])/Math.SQRT2;re[k]=(x-re[k])/Math.SQRT2;im[j]=(y+im[k])/Math.SQRT2;im[k]=(y-im[k])/Math.SQRT2}
   let energy=0;for(let j=0;j<N;j++)energy+=re[j]**2+im[j]**2;
   unitErr=Math.max(unitErr,Math.abs(energy-1));matchedErr=Math.max(matchedErr,Math.hypot(re[0]-directRe,im[0]-directIm));
  }
  check(unitErr<1e-10&&matchedErr<1e-10,"unitary");
  const qs=[],diagnostics=[];let fullErr=0,quadErr=0;
  for(let B of bands){
   let q=response(B,0),bound=Math.min(1,cap*(3+Math.sqrt(2*pi)/(B*g)));
   check(q.re[0]<=bound+1e-10&&q.re[0]>=0,"band power bound");
   for(let k=1;k<4;k++)check(q.re[k]>=-Math.exp(-18)&&q.abs[k]<=q.re[0]+1e-10,"phase power");
   let collision=A.reduce((s,z)=>s+z[0]**2,0);
   check(collision<=cap+1e-10&&q.re[0]+1e-12>=collision,"collision");
   if(n<=8){let exact=response(B,0,true);for(let k=0;k<4;k++)fullErr=Math.max(fullErr,Math.abs(exact.re[k]-q.re[k]),Math.abs(exact.im[k]-q.im[k]))}
   if(n===4&&B===1){
    let v=[0,0,0,0];for(let i=-8000;i<=8000;i++){let x=i/1000,w=Math.exp(-x*x/2)/Math.sqrt(2*pi)/1000;
      for(let k=0;k<4;k++){let a=0,d=0;for(let j=0;j<N;j++){let phase=B*x*ell[j]+(k===0?0:phases[k-1][j]);a+=Math.cos(phase)/N;d+=Math.sin(phase)/N}v[k]+=w*(a*a+d*d)}
    }
    let exact=response(B,0,true);for(let k=0;k<4;k++)quadErr=Math.max(quadErr,Math.abs(v[k]-exact.re[k]));
   }
   qs.push({B,coherent:q.re[0],scrambled:q.re.slice(1),bound,collision,randomPhaseExpectation:1/N});
   if(B>=32&&n>=8){
    let rows=[];for(let m=2;m<=16;m++){let d=Math.log(m),e=.25*Math.min(Math.log(m/(m-1)),Math.log((m+1)/m)),x=response(B,d).abs,u=response(B,d-e).abs,v=response(B,d+e).abs;
     check(x.every((z,k)=>z<=x[0]+1e-10&&Number.isFinite(z)),"diagnostic triangle");
     rows.push({m,prime:prime(m),value:x,contrast:x.map((z,k)=>{let bg=(u[k]+v[k])/2;return z+bg?(z-bg)/(z+bg):0})});
    }
    let means=Array.from({length:4},(_,k)=>{let p=rows.filter(x=>x.prime),c=rows.filter(x=>!x.prime);return p.reduce((s,z)=>s+z.contrast[k],0)/p.length-c.reduce((s,z)=>s+z.contrast[k],0)/c.length});
    diagnostics.push({B,primeMinusComposite:means,meanSignal:rows.reduce((s,z)=>s+z.value[0],0)/rows.length,rows});
   }
  }
  check(fullErr<Math.exp(-18)+1e-11&&quadErr<1e-10,"independent quadrature or truncation");
  return {b,kind,n,N,unique:L.length,g,gap,cap,maxMass,unitErr,matchedErr,fullErr,quadErr,qs,diagnostics};
 }
 for(let [b,kind] of [[1,"log"],[2,"log"],[1,"power"]])for(let n of depths)result.push(simulate(b,kind,n));
 return result;
}
console.log(JSON.stringify(run(),null,2));
~~~

## Actual executed numerical receipt (summary; per-label rows omitted, reproducible)
~~~json
[
  {
    "b": 1,
    "kind": "log",
    "n": 4,
    "N": 16,
    "unique": 7,
    "g": 0.5753641449035618,
    "gap": 0.6830745241576199,
    "cap": 0.375,
    "maxMass": 0.375,
    "unitErr": 6.661338147750939e-16,
    "matchedErr": 3.3306690738754696e-16,
    "fullErr": 1.8616609384106265e-113,
    "quadErr": 3.885780586188048e-15,
    "qs": [
      {
        "B": 1,
        "coherent": 0.6969948387383038,
        "scrambled": [
          0.038873946549059436,
          0.02732527152955376,
          0.139127699085746
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 8,
        "coherent": 0.2717281795218131,
        "scrambled": [
          0.06804362233245254,
          0.053017865496959256,
          0.10170887931819265
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 32,
        "coherent": 0.24929265013670981,
        "scrambled": [
          0.06759010428354156,
          0.05545421783911823,
          0.09451694190904514
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 128,
        "coherent": 0.17323954650706974,
        "scrambled": [
          0.06772541815845891,
          0.06504397456108552,
          0.07113367116268608
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      }
    ],
    "diagnostics": []
  },
  {
    "b": 1,
    "kind": "log",
    "n": 8,
    "N": 256,
    "unique": 45,
    "g": 0.5753641449035618,
    "gap": 0.6812614613021282,
    "cap": 0.2734375,
    "maxMass": 0.2734375,
    "unitErr": 1.887379141862766e-15,
    "matchedErr": 1.1133411481696098e-15,
    "fullErr": 2.2983459579961618e-10,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.5705572496251952,
        "scrambled": [
          0.007887810188981484,
          0.003619368713039895,
          0.008404294392839958
        ],
        "bound": 1,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 8,
        "coherent": 0.19275726037506657,
        "scrambled": [
          0.00603145527404448,
          0.003800092244635895,
          0.006385795263000669
        ],
        "bound": 0.969219538897796,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 32,
        "coherent": 0.1549774765150555,
        "scrambled": [
          0.0053578674715151434,
          0.004155053508830432,
          0.005639677668836579
        ],
        "bound": 0.857539259724449,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 128,
        "coherent": 0.07834658315676335,
        "scrambled": [
          0.0037292823951823907,
          0.004738767636866569,
          0.00398059496953684
        ],
        "bound": 0.8296191899311123,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.4867751716942308,
          -0.39267169351855996,
          -0.5389806543871554,
          -0.5199281048616442
        ],
        "meanSignal": 0.015024963098429805
      },
      {
        "B": 128,
        "primeMinusComposite": [
          0.3211630863130525,
          0.460743241707392,
          0.1355564254403724,
          0.31369494385078844
        ],
        "meanSignal": 0.003436498751910805
      }
    ]
  },
  {
    "b": 1,
    "kind": "log",
    "n": 12,
    "N": 4096,
    "unique": 379,
    "g": 0.5753641449035618,
    "gap": 0.6812521286830133,
    "cap": 0.22558593750000003,
    "maxMass": 0.2255859375,
    "unitErr": 5.329070518200751e-15,
    "matchedErr": 5.686642639573652e-15,
    "fullErr": 0,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.495032036650948,
        "scrambled": [
          0.00017043175723911573,
          0.00022628970254598223,
          0.00009074846971326266
        ],
        "bound": 1,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 8,
        "coherent": 0.15649861232016707,
        "scrambled": [
          0.0002676078033651448,
          0.00022148183449955294,
          0.00008426134010156417
        ],
        "bound": 0.7996061195906817,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 32,
        "coherent": 0.11476815279382906,
        "scrambled": [
          0.000193179731721953,
          0.0002493019746714991,
          0.00013313071998599213
        ],
        "bound": 0.7074698892726705,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 128,
        "coherent": 0.04970500453207425,
        "scrambled": [
          0.0001818608371916499,
          0.00031491275593601846,
          0.00020156805408673957
        ],
        "bound": 0.6844358316931677,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.35611836413588327,
          -0.3705132291402956,
          -0.37181592549091314,
          -0.25615302997808154
        ],
        "meanSignal": 0.014270041103048766
      },
      {
        "B": 128,
        "primeMinusComposite": [
          0.03802679700963557,
          -0.11757542402016666,
          -0.09230341525686614,
          -0.13141344253203685
        ],
        "meanSignal": 0.00342971868791428
      }
    ]
  },
  {
    "b": 2,
    "kind": "log",
    "n": 4,
    "N": 16,
    "unique": 7,
    "g": 0.6729444732424259,
    "gap": 0.8730631193247191,
    "cap": 0.375,
    "maxMass": 0.375,
    "unitErr": 7.771561172376096e-16,
    "matchedErr": 3.3306690738754696e-16,
    "fullErr": 3.9205860780100465e-12,
    "quadErr": 8.992806499463768e-15,
    "qs": [
      {
        "B": 1,
        "coherent": 0.6118143346860172,
        "scrambled": [
          0.039396526525323924,
          0.03261630954255799,
          0.1340426498484037
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 8,
        "coherent": 0.2724307432433278,
        "scrambled": [
          0.06806762253924004,
          0.052949363098023144,
          0.10193994360943684
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 32,
        "coherent": 0.25847466789040446,
        "scrambled": [
          0.06787378247824272,
          0.054535138775906156,
          0.09751875477514367
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 128,
        "coherent": 0.17983775868555046,
        "scrambled": [
          0.06760703738514366,
          0.06412713724281136,
          0.07309883242522314
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      }
    ],
    "diagnostics": []
  },
  {
    "b": 2,
    "kind": "log",
    "n": 8,
    "N": 256,
    "unique": 45,
    "g": 0.6729444732424259,
    "gap": 0.8725297989250862,
    "cap": 0.2734375,
    "maxMass": 0.2734375,
    "unitErr": 1.5543122344752192e-15,
    "matchedErr": 1.0129478264038965e-15,
    "fullErr": 4.665351438504217e-12,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.48374092337048535,
        "scrambled": [
          0.007978740096360811,
          0.003452972316033496,
          0.008154038075070216
        ],
        "bound": 1,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 8,
        "coherent": 0.19443909547328717,
        "scrambled": [
          0.006052119860716551,
          0.0037831159594085622,
          0.006413699609769367
        ],
        "bound": 0.9476272704040767,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 32,
        "coherent": 0.170820856281436,
        "scrambled": [
          0.005647949831216698,
          0.003982475016499136,
          0.005937053254355439
        ],
        "bound": 0.8521411926010192,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 128,
        "coherent": 0.08683555231034411,
        "scrambled": [
          0.0038253734656886113,
          0.004630389336987262,
          0.004043331304117117
        ],
        "bound": 0.8282696731502548,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.6332971180494997,
          -0.5671542986503796,
          -0.6266215815267973,
          -0.5842038276523731
        ],
        "meanSignal": 0.011925981962530351
      },
      {
        "B": 128,
        "primeMinusComposite": [
          -0.2547383969238023,
          -0.33881396329497326,
          -0.21615651186296936,
          -0.20003001209465526
        ],
        "meanSignal": 0.0036648305046043466
      }
    ]
  },
  {
    "b": 2,
    "kind": "log",
    "n": 12,
    "N": 4096,
    "unique": 379,
    "g": 0.6729444732424259,
    "gap": 0.872529336876994,
    "cap": 0.22558593750000003,
    "maxMass": 0.2255859375,
    "unitErr": 4.9960036108132044e-15,
    "matchedErr": 2.7217452008024307e-15,
    "fullErr": 0,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.41280113821714126,
        "scrambled": [
          0.00020252120422898276,
          0.00024456530093389534,
          0.00008658203723024793
        ],
        "bound": 1,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 8,
        "coherent": 0.1586948847799839,
        "scrambled": [
          0.0002730321549254157,
          0.0002205302281686832,
          0.00008222409030495188
        ],
        "bound": 0.7817924980833634,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 32,
        "coherent": 0.13130886043341436,
        "scrambled": [
          0.00021562902740787003,
          0.00024072639874297077,
          0.00011170825114278353
        ],
        "bound": 0.7030164838958409,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 128,
        "coherent": 0.05746105235683952,
        "scrambled": [
          0.00017620969689283907,
          0.00031167775701794405,
          0.00018936810846326634
        ],
        "bound": 0.6833224803489603,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.6704384105700534,
          -0.6456824753136132,
          -0.5561409494074667,
          -0.6209457993330428
        ],
        "meanSignal": 0.012108286867949687
      },
      {
        "B": 128,
        "primeMinusComposite": [
          -0.7693748880669012,
          -0.8362434677191237,
          -0.7431007666392407,
          -0.8553351204310463
        ],
        "meanSignal": 0.0035069889193594032
      }
    ]
  },
  {
    "b": 1,
    "kind": "power",
    "n": 4,
    "N": 16,
    "unique": 7,
    "g": 0.2679491924311226,
    "gap": 2.2511275577169165,
    "cap": 0.375,
    "maxMass": 0.375,
    "unitErr": 6.661338147750939e-16,
    "matchedErr": 3.3306690738754696e-16,
    "fullErr": 8.256617611834827e-12,
    "quadErr": 2.1094237467877974e-15,
    "qs": [
      {
        "B": 1,
        "coherent": 0.28282569680096625,
        "scrambled": [
          0.06581645940368705,
          0.05181969472133154,
          0.10404085442335768
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 8,
        "coherent": 0.2469055020838199,
        "scrambled": [
          0.06885351695849636,
          0.05675708112642834,
          0.09453304463289804
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 32,
        "coherent": 0.17276176846442276,
        "scrambled": [
          0.06797902663560493,
          0.06530532739029418,
          0.07113733577092636
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      },
      {
        "B": 128,
        "coherent": 0.171875,
        "scrambled": [
          0.06785620429855659,
          0.06531816310047715,
          0.07079058798012294
        ],
        "bound": 1,
        "collision": 0.171875,
        "randomPhaseExpectation": 0.0625
      }
    ],
    "diagnostics": []
  },
  {
    "b": 1,
    "kind": "power",
    "n": 8,
    "N": 256,
    "unique": 45,
    "g": 0.2679491924311226,
    "gap": 15.430815161315081,
    "cap": 0.2734375,
    "maxMass": 0.1171875,
    "unitErr": 1.5543122344752192e-15,
    "matchedErr": 6.661338147750939e-16,
    "fullErr": 5.941137859455381e-11,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.14086850621878094,
        "scrambled": [
          0.0051456311545718895,
          0.004215689657849139,
          0.005318755974926423
        ],
        "bound": 1,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 8,
        "coherent": 0.06560527241698096,
        "scrambled": [
          0.0038240403732104447,
          0.0049150983522840315,
          0.004287208811912375
        ],
        "bound": 1,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 32,
        "coherent": 0.0378901272290408,
        "scrambled": [
          0.0039275865677373635,
          0.0046709812447809,
          0.004612653042669976
        ],
        "bound": 0.9002490826858902,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      },
      {
        "B": 128,
        "coherent": 0.03172493282605709,
        "scrambled": [
          0.004177728492892071,
          0.004819374751830675,
          0.004515271903276619
        ],
        "bound": 0.8402966456714726,
        "collision": 0.02838134765625,
        "randomPhaseExpectation": 0.00390625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.03897687381219954,
          0.12206590375660473,
          0.09724288079194973,
          0.06234767272135183
        ],
        "meanSignal": 0.0008882728095578749
      },
      {
        "B": 128,
        "primeMinusComposite": [
          0.7390537634616788,
          0.6684937517414655,
          0.7955334653112187,
          0.8251871600865319
        ],
        "meanSignal": 0.00013053566682182802
      }
    ]
  },
  {
    "b": 1,
    "kind": "power",
    "n": 12,
    "N": 4096,
    "unique": 379,
    "g": 0.2679491924311226,
    "gap": 105.76438475349903,
    "cap": 0.22558593750000003,
    "maxMass": 0.033203125,
    "unitErr": 4.107825191113079e-15,
    "matchedErr": 8.881784197001252e-16,
    "fullErr": 0,
    "quadErr": 0,
    "qs": [
      {
        "B": 1,
        "coherent": 0.03333146901486341,
        "scrambled": [
          0.00021758190375891143,
          0.00030639463579833817,
          0.00024697373229947306
        ],
        "bound": 1,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 8,
        "coherent": 0.011742823292109357,
        "scrambled": [
          0.00023542730396383364,
          0.00025863531814078185,
          0.00025444074016359446
        ],
        "bound": 0.940548535363438,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 32,
        "coherent": 0.006335932649526712,
        "scrambled": [
          0.00024545227221441524,
          0.0002507272420355082,
          0.00024548793305587395
        ],
        "bound": 0.7427054932158594,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      },
      {
        "B": 128,
        "coherent": 0.004589934630320777,
        "scrambled": [
          0.00024043913534546038,
          0.0002441028303284813,
          0.00025025939168360934
        ],
        "bound": 0.6932447326789649,
        "collision": 0.0030565261840820312,
        "randomPhaseExpectation": 0.000244140625
      }
    ],
    "diagnostics": [
      {
        "B": 32,
        "primeMinusComposite": [
          -0.01228173658339241,
          0.14752259913290425,
          -0.0777252437858405,
          -0.07319606536888201
        ],
        "meanSignal": 0.0003890753606532637
      },
      {
        "B": 128,
        "primeMinusComposite": [
          0.20732019814471866,
          0.2506164092765691,
          0.0984067952774404,
          0.10735166413226144
        ],
        "meanSignal": 0.0000829730431866026
      }
    ]
  }
]
~~~

## Manager handoff / RESUME HERE
This is a rigorous scoped passive suppression result, not a new fundamental RH-related physical discovery. Limitations: prescribed feed-forward topology and branch-dependent line lengths, ideal broadband couplers, positive ordered branches, matched fixed combiner, finite tested depths and three pseudorandom seeds, incomplete historical retrieval and outstanding independent audit. No self-organizing geometry, full PDE or lab experiment. The next distinct attempt should use a nonmonotone coherent recirculating return (with a genuinely unitary finite-port scattering law and physical escape ledger), testing whether phase-dependent paths self-select rather than imposing a delay map. Do not repeat fixed-depth monotone tree sweeps. P1/G1 remain open. No routine notification.
