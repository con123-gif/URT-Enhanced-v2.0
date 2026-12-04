# AS67 — local multiplicative mechanical constraints and spectral criticality (2026-12-04)

Manager handoff: AS66 commit 5c2b6b1af4bcbe7ce6d9dc8eec733cb6ba4eab72 showed boundary-dependent radiation with no arithmetic selection. Root AGENTS, research state/log/protocol excerpts, continuity protocol, BOARD M62, arithmetic spectrum main head/tail and directory index consulted. Prior auxiliary notes not exhaustively read. This is distinct from collision/radiation sweeps: test a local multiplicative constraint chain. No changes to protected files, shared board or schedules. User's independent physics objective overrides Cathedral queue. Known background, not a novelty claim: Dyson 1953 https://doi.org/10.1103/PhysRev.92.1331 ; random hopping Dyson singularity and limitations https://www.osti.gov/servlets/purl/1976820 ; recent logarithmic transport work https://arxiv.org/abs/2609.28688 (not independently reproduced here).

Hypothesis: local reciprocal mechanical constraints can create logarithmic spectral scales without arithmetic generators; test whether vanishing mean logarithmic gain selects a unique physical spectrum or whether spatial order is essential. Model: N unit inertial coordinates q_i, velocities v_i, local lever/spring extensions e_i=a_i q_i-b_i q_(i-1), q_(-1)=0. H=(sum v_i²+sum e_i²)/2 in units E0, time sqrt(m/k), displacement sqrt(E0/k). Positive Hamiltonian and local forces q''=-Q^T Q q where Q lower bidiagonal with a_i=exp(x_i/2), b_i=exp(-x_i/2). Lever ratios are prepared material properties, not dynamically generated, and the exponential parameterization is a way to specify positive coefficients, not an arithmetic frequency prescription. No primes, zeta, phi, or desired frequencies in dynamics. x_0=0. Clean, alternating, blocked, reversed-block, four power-ratio controls x_i=p log((i+1)/i), random balanced permutations and biased random permutations. Alternating/blocked/balanced random share exactly identical paired lever components and sum x_i=0; randomization is independent of any target. Bias +.25 is a chosen control. The criticality here is mechanical softness and chiral band-center anomaly, not RH's critical line.

Exact: inverse Q entry for i>=j equals exp(-x_j/2 - sum_(k=j+1)^i x_k). Set S_i=sum_(k=0)^i x_k. Largest absolute inverse entry M=max exp(S_j-S_i-x_j/2). Since M<=||Q^-1||_2<=N M, 1/(NM)<=omega_min<=1/M. Code evaluates log M without underflow; x_0=0 ensures M>=1. Thus mean logarithmic gain zero is insufficient: alternating sequence has bounded log M; blocked sequence has log M proportional to N (an extensive negative excursion); random balanced permutation has fluctuating partial sums. This is a rigorous finite-model order-dependence counterexample, not a universal physical no-go. Static compliance at last site for unit force is [(Q^T Q)^-1]_(N-1,N-1)=sum_j (Q^-1_(N-1,j))², computed in log space. Reverse-block ordering illustrates boundary sensitivity even with identical components. Static compliance is not a measured propagation clock.

Independent spectral measurement: real symmetric chiral interlaced matrix with offdiagonal a_0,b_1,a_1,...; eigenvalues +/- singular values Q. Negative-pivot inertia count of H_chiral-wI subtract N gives count 0<omega<w; bisection minimum in log frequency where numerically safe. No squaring ill-conditioned Q. Check exact homogeneous min 2 sin(pi/(4N+2)), spectral monotonicity and inverse norm brackets. At large blocked N extremely soft min left uncomputed by bisection; exact log bounds retained. Finite-size sample of integrated density below w, and w-dependent log² scaled cumulative density, are diagnostics for known Dyson behavior; no fitted asymptotic exponent or universal law asserted. Balanced sampling and finite-size conditioning can affect density.

Temporal observable: integrate actual autonomous local mechanical wave after initial v_0=1, others zero, no drive thereafter, velocity Verlet at h=.02 and .01 over T=30. Fixed cell cut k=floor(N/2) with region energy E_R=sum_(i>=k)(v_i²+e_i²)/2; derivative exactly -b_k e_k v_(k-1). Integrate flux by trapezoidal rule and independently compare against E_R. Numerical conservation/flux discrepancies reflect finite time-step; finite observation and boundary reflections prevent claims of irreversible radiation. Arrival defined by chosen threshold E_R>1e-4; this is not characteristic speed. One seeded sample per randomized pulse type; no population inference from pulses.

Executed in tool JavaScript, 416 spectra and 20 pulse trajectories, fail-on-error assertions. No CI/lab claim. The exact scoped order-dependence and known random-hopping analogy are CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, no evidence of prime frequencies or zeta modes. No arithmetic match score used because the independent model has no specific candidate arithmetic spectrum and a generic known logarithmic anomaly already explains its features. No substantial fundamental discovery or decisive broad falsification. A physical test would independently calibrate lever/spring components and inertia, rearrange identical components while keeping boundary convention fixed, measure lowest driven resonance and static end compliance, then use impulsive force and measure cell-resolved energy/current. Control damping, finite frequency resolution, nonlinear lever effects and detector loading. Next: if pursuing this family, test whether local nonlinear mechanical relaxation generates balanced critical lever ratios robustly rather than preparing them, and whether held-out spectral data discriminate arithmetic from the generic Dyson class. Preserve AS66 and earlier evidence; P1/G1 OPEN.

## Reproduction
Save JS below as as67.js and run node as67.js > as67_results.json. All rows and pulse inputs are emitted, no dependencies.

~~~js
function experiment(){
 const rng=(()=>{let x=671204;return()=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return x/4294967296}})();
 const wlist=[.1,.03,.01,.003,.001,.0003,.0001,1e-5,1e-6,1e-8,1e-10];
 const sizes=[33,129,513,2049],c=.7,rows=[];
 function make(n,kind){
  let x=Array(n).fill(0);
  for(let i=1;i<n;i++){
   if(kind==="alternating")x[i]=i%2?c:-c;
   if(kind==="block")x[i]=i<=(n-1)/2?c:-c;
   if(kind==="reverseblock")x[i]=i<=(n-1)/2?-c:c;
   if(kind==="random"||kind==="biased")x[i]=i%2?c:-c;
   if(kind.startsWith("power"))x[i]=Number(kind.slice(5))*Math.log((i+1)/i);
  }
  if(kind==="random"||kind==="biased"){for(let i=n-1;i>1;i--){let j=1+Math.floor(rng()*i);[x[i],x[j]]=[x[j],x[i]]}if(kind==="biased")for(let i=1;i<n;i++)x[i]+=.25}
  return x;
 }
 function coefficients(x){return {a:x.map(v=>Math.exp(v/2)),b:x.map(v=>Math.exp(-v/2))}}
 function count(a,b,w){ // inertia of chiral matrix in interlaced order; N negative eigenvalues exactly
  let d=-w,neg=1;
  for(let j=1;j<2*a.length;j++){const t=j%2?a[(j-1)/2]:b[j/2];if(Math.abs(d)<1e-290)d=-1e-290;d=-w-t*t/d;if(d<0)neg++}
  return neg-a.length;
 }
 function logbound(x){
  let S=0,maxP=0,M=0,L=0;
  for(let i=0;i<x.length;i++){S+=x[i];maxP=Math.max(maxP,S-x[i]/2);M=Math.max(M,maxP-S)}
  let m=-Infinity,terms=[];S=0;
  for(let i=0;i<x.length;i++){S+=x[i];terms.push(S-x[i]/2)}
  const end=S;for(const t of terms)m=Math.max(m,2*(t-end));for(const t of terms)L+=Math.exp(2*(t-end)-m);
  return {logM:M,logCompliance:m+Math.log(L),sum:S}
 }
 function minlog(a,b,M){
  if(M+Math.log(a.length)>220)return null;
  let lo=-M-Math.log(a.length)-1,hi=-M+1;
  if(count(a,b,Math.exp(lo))!==0||count(a,b,Math.exp(hi))<1)throw Error("invalid bound "+[lo,hi,count(a,b,Math.exp(lo)),count(a,b,Math.exp(hi))]);
  for(let i=0;i<52;i++){const m=(lo+hi)/2;if(count(a,b,Math.exp(m))>=1)hi=m;else lo=m}
  return (hi+lo)/2;
 }
 const kinds=["clean","alternating","block","reverseblock","power-2","power-1","power1","power2","random","biased"];
 for(const n of sizes)for(const kind of kinds){
  const reps=kind==="random"||kind==="biased"?48:1;
  for(let r=0;r<reps;r++){
   const x=make(n,kind),{a,b}=coefficients(x),z=logbound(x),lm=minlog(a,b,z.logM),counts=wlist.map(w=>count(a,b,w));
   if(lm!==null&&(lm> -z.logM+1e-8||lm< -z.logM-Math.log(n)-1e-8))throw Error("bound violated");
   if(counts.some((v,i)=>v<0||v>n||(i>0&&v>counts[i-1])))throw Error("count monotonic");
   if(kind==="clean"&&Math.abs(lm-Math.log(2*Math.sin(Math.PI/(4*n+2))))>1e-9)throw Error("clean min");
   rows.push({n,kind,r,...z,lm,counts});
  }
 }
 const summaries=[];
 const mean=a=>a.reduce((s,v)=>s+v,0)/a.length;
 for(const n of sizes)for(const kind of kinds){
  const rr=rows.filter(x=>x.n===n&&x.kind===kind),f=wlist.map((_,i)=>mean(rr.map(z=>z.counts[i]/n))),valid=rr.filter(z=>z.lm!==null);
  summaries.push({n,kind,meanLogM:mean(rr.map(z=>z.logM)),meanLogCompliance:mean(rr.map(z=>z.logCompliance)),meanLogMin:valid.length?mean(valid.map(z=>z.lm)):null,minCount:valid.length,integrated:f,dysonScaled:f.map((z,i)=>z*Math.log(wlist[i])**2)});
 }
 function dynamics(x,h,T=30){
  const {a,b}=coefficients(x),n=x.length,k=Math.floor(n/2),q=new Float64Array(n),v=new Float64Array(n),e=new Float64Array(n),f=new Float64Array(n);v[0]=1;
  function force(){for(let i=0;i<n;i++)e[i]=a[i]*q[i]-(i?b[i]*q[i-1]:0);for(let i=0;i<n;i++)f[i]=-a[i]*e[i]+(i+1<n?b[i+1]*e[i+1]:0)}
  function energy(){let tot=0,right=0;for(let i=0;i<n;i++){let u=(v[i]**2+e[i]**2)/2;tot+=u;if(i>=k)right+=u}return [tot,right]}
  force();let flux=0,err=0,ledger=0,old=0,peak=0,arrival=null,steps=Math.round(T/h);h=T/steps;
  for(let j=0;j<steps;j++){
   for(let i=0;i<n;i++){v[i]+=h*f[i]/2;q[i]+=h*v[i]}force();for(let i=0;i<n;i++)v[i]+=h*f[i]/2;
   const cur=-b[k]*e[k]*v[k-1];flux+=h*(old+cur)/2;old=cur;const [E,R]=energy();err=Math.max(err,Math.abs(E-.5));ledger=Math.max(ledger,Math.abs(R-flux));peak=Math.max(peak,R);if(arrival===null&&R>1e-4)arrival=(j+1)*h;
  }return {h,T,err,ledger,peak,arrival,final:energy()[1],flux};
 }
 const pulses=[];
 for(const kind of kinds){const x=make(33,kind);const a=dynamics(x,.02),b=dynamics(x,.01);if(b.err>1e-3||b.ledger>1e-3||Math.abs(a.final-b.final)>1e-3)throw Error("dynamic refinement "+kind);pulses.push({kind,x,coarse:a,fine:b})}
 return {wlist,sizes,rows,summaries,pulses};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed summary and pulse receipts
~~~json
{
  "wlist": [
    0.1,
    0.03,
    0.01,
    0.003,
    0.001,
    0.0003,
    0.0001,
    0.00001,
    0.000001,
    1e-8,
    1e-10
  ],
  "sizes": [
    33,
    129,
    513,
    2049
  ],
  "summaries": [
    {
      "n": 33,
      "kind": "clean",
      "meanLogM": 0,
      "meanLogCompliance": 3.4965075614664802,
      "meanLogMin": -3.06005434437951,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "alternating",
      "meanLogM": 0.35,
      "meanLogCompliance": 4.1811350162400585,
      "meanLogMin": -3.167766432551952,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "block",
      "meanLogM": 10.85,
      "meanLogCompliance": 22.67630213443773,
      "meanLogMin": -11.479728543094001,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0.3726044935532465,
        0.6426543164216239,
        1.0226103721792303,
        1.445972211948654,
        1.9939434090160262,
        2.5706172656864954,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "reverseblock",
      "meanLogM": 11.199999999999998,
      "meanLogCompliance": 0.8408109046058906,
      "meanLogMin": -11.7049307697033,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0.3726044935532465,
        0.6426543164216239,
        1.0226103721792303,
        1.445972211948654,
        1.9939434090160262,
        2.5706172656864954,
        4.016589477635151,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power-2",
      "meanLogM": 6.99301512293296,
      "meanLogCompliance": 14.240563047329236,
      "meanLogMin": -8.101031030720033,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0.3726044935532465,
        0.6426543164216239,
        1.0226103721792303,
        1.445972211948654,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power-1",
      "meanLogM": 3.49650756146648,
      "meanLogCompliance": 7.670894831362117,
      "meanLogMin": -5.050929240896136,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0.030303030303030304,
        0.030303030303030304,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0.3726044935532465,
        0.6426543164216239,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power1",
      "meanLogM": 0,
      "meanLogCompliance": 2.39706012994041,
      "meanLogMin": -2.366196623250345,
      "minCount": 1,
      "integrated": [
        0.030303030303030304,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16066357910540596,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "power2",
      "meanLogM": 0,
      "meanLogCompliance": 1.8855387115821107,
      "meanLogMin": -2.0080980349208764,
      "minCount": 1,
      "integrated": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "random",
      "meanLogM": 3.769791666666667,
      "meanLogCompliance": 4.902052314555349,
      "meanLogMin": -4.987895364335942,
      "minCount": 48,
      "integrated": [
        0.05050505050505047,
        0.028409090909090887,
        0.02083333333333332,
        0.005681818181818181,
        0.001893939393939394,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.26777263184234307,
        0.34931671270616826,
        0.4418248425398661,
        0.19173944478360566,
        0.09037326324679087,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 33,
      "kind": "biased",
      "meanLogM": 1.797395833333333,
      "meanLogCompliance": 1.5099028893226931,
      "meanLogMin": -2.7623640622627,
      "minCount": 48,
      "integrated": [
        0.027777777777777762,
        0.0025252525252525255,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.1472749475132887,
        0.03105037446277054,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "clean",
      "meanLogM": 0,
      "meanLogCompliance": 4.859812404361672,
      "meanLogMin": -4.4121043062599545,
      "minCount": 1,
      "integrated": [
        0.031007751937984496,
        0.007751937984496124,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16439994141018283,
        0.09531742858338862,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "alternating",
      "meanLogM": 0.35,
      "meanLogCompliance": 5.5559023304708415,
      "meanLogMin": -4.524191050829304,
      "minCount": 1,
      "integrated": [
        0.03875968992248062,
        0.007751937984496124,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.20549992676272855,
        0.09531742858338862,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "block",
      "meanLogM": 44.450000000000024,
      "meanLogCompliance": 89.87630213448291,
      "meanLogMin": -45.079728544202894,
      "minCount": 1,
      "integrated": [
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124
      ],
      "dysonScaled": [
        0.041099985352545707,
        0.09531742858338862,
        0.16439994141018283,
        0.2615980021853845,
        0.36989986817291143,
        0.5100785464924718,
        0.6575997656407313,
        1.027499633813643,
        1.4795994726916457,
        2.6303990625629265,
        4.109998535254572
      ]
    },
    {
      "n": 129,
      "kind": "reverseblock",
      "meanLogM": 44.80000000000003,
      "meanLogCompliance": 0.8408109047122242,
      "meanLogMin": -45.30493077045742,
      "minCount": 1,
      "integrated": [
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124
      ],
      "dysonScaled": [
        0.041099985352545707,
        0.09531742858338862,
        0.16439994141018283,
        0.2615980021853845,
        0.36989986817291143,
        0.5100785464924718,
        0.6575997656407313,
        1.027499633813643,
        1.4795994726916457,
        2.6303990625629265,
        4.109998535254572
      ]
    },
    {
      "n": 129,
      "kind": "power-2",
      "meanLogM": 9.719624808723337,
      "meanLogCompliance": 19.69378948827318,
      "meanLogMin": -11.481728183845373,
      "minCount": 1,
      "integrated": [
        0.031007751937984496,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16439994141018283,
        0.09531742858338862,
        0.16439994141018283,
        0.2615980021853845,
        0.36989986817291143,
        0.5100785464924718,
        0.6575997656407313,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "power-1",
      "meanLogM": 4.859812404361668,
      "meanLogCompliance": 10.408888489256885,
      "meanLogMin": -7.089298927819712,
      "minCount": 1,
      "integrated": [
        0.031007751937984496,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0.007751937984496124,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16439994141018283,
        0.09531742858338862,
        0.16439994141018283,
        0.2615980021853845,
        0.36989986817291143,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "power1",
      "meanLogM": 0,
      "meanLogCompliance": 3.7611414189294177,
      "meanLogMin": -3.7188964824762705,
      "minCount": 1,
      "integrated": [
        0.031007751937984496,
        0.007751937984496124,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16439994141018283,
        0.09531742858338862,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "power2",
      "meanLogM": 0,
      "meanLogCompliance": 3.2502743352219112,
      "meanLogMin": -3.3610129738097356,
      "minCount": 1,
      "integrated": [
        0.023255813953488372,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.12329995605763713,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "random",
      "meanLogM": 8.728125,
      "meanLogCompliance": 11.049995967615345,
      "meanLogMin": -10.081594632776598,
      "minCount": 48,
      "integrated": [
        0.04618863049095611,
        0.02244832041343671,
        0.015019379844961253,
        0.011304909560723525,
        0.008397932816537473,
        0.0064599483204134415,
        0.00532945736434109,
        0.001614987080103359,
        0.00048449612403100775,
        0,
        0
      ],
      "dysonScaled": [
        0.24488741272558506,
        0.27602338693939643,
        0.31852488648222954,
        0.38149708652035275,
        0.40072485718732104,
        0.4250654554103935,
        0.45209983887800326,
        0.21406242371117562,
        0.09247496704322786,
        0,
        0
      ]
    },
    {
      "n": 129,
      "kind": "biased",
      "meanLogM": 2.977083333333331,
      "meanLogCompliance": 1.2532930979123327,
      "meanLogMin": -4.047283616473849,
      "minCount": 48,
      "integrated": [
        0.029715762273901828,
        0.00726744186046512,
        0.0014534883720930232,
        0.00016149870801033592,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.15754994385142532,
        0.08936008929692688,
        0.030824989014409283,
        0.005449958378862177,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "clean",
      "meanLogM": 0,
      "meanLogCompliance": 6.240275845170769,
      "meanLogMin": -5.789667713974148,
      "minCount": 1,
      "integrated": [
        0.031189083820662766,
        0.009746588693957114,
        0.003898635477582846,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16536134457632426,
        0.11984355055806171,
        0.08268067228816213,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "alternating",
      "meanLogM": 0.35,
      "meanLogCompliance": 6.939294048168496,
      "meanLogMin": -5.902911298679785,
      "minCount": 1,
      "integrated": [
        0.03508771929824561,
        0.009746588693957114,
        0.003898635477582846,
        0.001949317738791423,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.1860315126483648,
        0.11984355055806171,
        0.08268067228816213,
        0.06578195376591539,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "block",
      "meanLogM": 178.84999999999954,
      "meanLogCompliance": 358.67630213448194,
      "meanLogMin": -179.47972854420289,
      "minCount": 1,
      "integrated": [
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423
      ],
      "dysonScaled": [
        0.010335084036020266,
        0.023968710111612345,
        0.041340336144081065,
        0.06578195376591539,
        0.09301575632418241,
        0.12826536549225898,
        0.16536134457632426,
        0.25837710090050675,
        0.37206302529672963,
        0.6614453783052974,
        1.033508403602027
      ]
    },
    {
      "n": 513,
      "kind": "reverseblock",
      "meanLogM": 179.19999999999953,
      "meanLogCompliance": 0.8408109047122139,
      "meanLogMin": -179.7049307704574,
      "minCount": 1,
      "integrated": [
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423
      ],
      "dysonScaled": [
        0.010335084036020266,
        0.023968710111612345,
        0.041340336144081065,
        0.06578195376591539,
        0.09301575632418241,
        0.12826536549225898,
        0.16536134457632426,
        0.25837710090050675,
        0.37206302529672963,
        0.6614453783052974,
        1.033508403602027
      ]
    },
    {
      "n": 513,
      "kind": "power-2",
      "meanLogM": 12.480551690341516,
      "meanLogCompliance": 25.215643369976686,
      "meanLogMin": -14.925674529214067,
      "minCount": 1,
      "integrated": [
        0.031189083820662766,
        0.007797270955165692,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0,
        0
      ],
      "dysonScaled": [
        0.16536134457632426,
        0.09587484044644938,
        0.041340336144081065,
        0.06578195376591539,
        0.09301575632418241,
        0.12826536549225898,
        0.16536134457632426,
        0.25837710090050675,
        0.37206302529672963,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "power-1",
      "meanLogM": 6.240275845170758,
      "meanLogCompliance": 13.172723736743254,
      "meanLogMin": -9.158265201558617,
      "minCount": 1,
      "integrated": [
        0.031189083820662766,
        0.009746588693957114,
        0.003898635477582846,
        0.001949317738791423,
        0.001949317738791423,
        0.001949317738791423,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16536134457632426,
        0.11984355055806171,
        0.08268067228816213,
        0.06578195376591539,
        0.09301575632418241,
        0.12826536549225898,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "power1",
      "meanLogM": 0,
      "meanLogCompliance": 5.141659778877167,
      "meanLogMin": -5.09651645996265,
      "minCount": 1,
      "integrated": [
        0.031189083820662766,
        0.007797270955165692,
        0.001949317738791423,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16536134457632426,
        0.09587484044644938,
        0.041340336144081065,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "power2",
      "meanLogM": 0,
      "meanLogCompliance": 4.63083159966031,
      "meanLogMin": -4.738634699187407,
      "minCount": 1,
      "integrated": [
        0.029239766081871343,
        0.007797270955165692,
        0.001949317738791423,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.155026260540304,
        0.09587484044644938,
        0.041340336144081065,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 513,
      "kind": "random",
      "meanLogM": 16.274999999999995,
      "meanLogCompliance": 20.918821177813196,
      "meanLogMin": -17.811423842168022,
      "minCount": 48,
      "integrated": [
        0.045727745289148775,
        0.02192982456140351,
        0.013726445743989605,
        0.008853151397011046,
        0.006660168940870695,
        0.004751461988304093,
        0.00402046783625731,
        0.002720922677063028,
        0.0020305393112410655,
        0.0007309941520467836,
        0.00024366471734892786
      ],
      "dysonScaled": [
        0.2424438463449753,
        0.2696479887556389,
        0.29110486701457083,
        0.29875970668686574,
        0.31780383410762325,
        0.3126468283873813,
        0.34105777318866876,
        0.3606513700069573,
        0.38756565135076004,
        0.24804201686448651,
        0.12918855045025338
      ]
    },
    {
      "n": 513,
      "kind": "biased",
      "meanLogM": 4.001562500000017,
      "meanLogCompliance": 1.7559636325243957,
      "meanLogMin": -5.129861088721079,
      "minCount": 48,
      "integrated": [
        0.029239766081871343,
        0.007106887589343729,
        0.0020305393112410655,
        0.0004467186484730344,
        0.00016244314489928524,
        0.00004061078622482131,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.155026260540304,
        0.08738592228192,
        0.04306285015008444,
        0.015075031071355612,
        0.007751313027015201,
        0.002672195114422062,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "clean",
      "meanLogM": 0,
      "meanLogCompliance": 7.6251071482389,
      "meanLogMin": -7.173768459130501,
      "minCount": 1,
      "integrated": [
        0.0317227916056613,
        0.009760858955588092,
        0.003416300634455832,
        0.0009760858955588092,
        0.0004880429477794046,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16819100887315558,
        0.12001901695712185,
        0.0724515115145901,
        0.03293913351089761,
        0.023287985843975394,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "alternating",
      "meanLogM": 0.35,
      "meanLogCompliance": 8.324861430060366,
      "meanLogMin": -7.287305410498554,
      "minCount": 1,
      "integrated": [
        0.035627135187896536,
        0.010736944851146901,
        0.003416300634455832,
        0.0009760858955588092,
        0.0004880429477794046,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.18889144073446704,
        0.13202091865283402,
        0.0724515115145901,
        0.03293913351089761,
        0.023287985843975394,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "block",
      "meanLogM": 716.4500000000074,
      "meanLogCompliance": 1433.8763021344978,
      "meanLogMin": null,
      "minCount": 0,
      "integrated": [
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046
      ],
      "dysonScaled": [
        0.0025875539826639322,
        0.006000950847856092,
        0.010350215930655729,
        0.016469566755448806,
        0.023287985843975394,
        0.03211329062836938,
        0.041400863722622916,
        0.06468884956659832,
        0.09315194337590157,
        0.16560345489049175,
        0.25875539826639327
      ]
    },
    {
      "n": 2049,
      "kind": "reverseblock",
      "meanLogM": 716.8000000000075,
      "meanLogCompliance": 0.8408109047122955,
      "meanLogMin": null,
      "minCount": 0,
      "integrated": [
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046
      ],
      "dysonScaled": [
        0.0025875539826639322,
        0.006000950847856092,
        0.010350215930655729,
        0.016469566755448806,
        0.023287985843975394,
        0.03211329062836938,
        0.041400863722622916,
        0.06468884956659832,
        0.09315194337590157,
        0.16560345489049175,
        0.25875539826639327
      ]
    },
    {
      "n": 2049,
      "kind": "power-2",
      "meanLogM": 15.250214296477813,
      "meanLogCompliance": 30.75496858413341,
      "meanLogMin": -18.385928789998502,
      "minCount": 1,
      "integrated": [
        0.0317227916056613,
        0.009272816007808687,
        0.0029282576866764276,
        0.0009760858955588092,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0,
        0
      ],
      "dysonScaled": [
        0.16819100887315558,
        0.11401806610926575,
        0.06210129558393437,
        0.03293913351089761,
        0.023287985843975394,
        0.03211329062836938,
        0.041400863722622916,
        0.06468884956659832,
        0.09315194337590157,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "power-1",
      "meanLogM": 7.625107148238906,
      "meanLogCompliance": 15.943117425785784,
      "meanLogMin": -11.235074530510358,
      "minCount": 1,
      "integrated": [
        0.0317227916056613,
        0.009760858955588092,
        0.003416300634455832,
        0.0009760858955588092,
        0.0004880429477794046,
        0.0004880429477794046,
        0.0004880429477794046,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16819100887315558,
        0.12001901695712185,
        0.0724515115145901,
        0.03293913351089761,
        0.023287985843975394,
        0.03211329062836938,
        0.041400863722622916,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "power1",
      "meanLogM": 0,
      "meanLogCompliance": 6.526494621733564,
      "meanLogMin": -6.480621019429266,
      "minCount": 1,
      "integrated": [
        0.0317227916056613,
        0.009272816007808687,
        0.0029282576866764276,
        0.0004880429477794046,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16819100887315558,
        0.11401806610926575,
        0.06210129558393437,
        0.016469566755448806,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "power2",
      "meanLogM": 0,
      "meanLogCompliance": 6.015668838828207,
      "meanLogMin": -6.122739157376697,
      "minCount": 1,
      "integrated": [
        0.031234748657881894,
        0.009272816007808687,
        0.0029282576866764276,
        0.0004880429477794046,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.16560345489049166,
        0.11401806610926575,
        0.06210129558393437,
        0.016469566755448806,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ]
    },
    {
      "n": 2049,
      "kind": "random",
      "meanLogM": 34.300000000000004,
      "meanLogCompliance": 40.05776368407807,
      "meanLogMin": -35.83349304557184,
      "minCount": 48,
      "integrated": [
        0.045021961932650074,
        0.022002602895721493,
        0.013044981291687003,
        0.008337400357898157,
        0.005826012689116643,
        0.004097527249064584,
        0.0032332845290385555,
        0.0022063608264193918,
        0.0016369773873434197,
        0.0008845778428501708,
        0.000579551000488043
      ],
      "dysonScaled": [
        0.23870185490074775,
        0.27054286739084554,
        0.2766526466464854,
        0.28135509873891695,
        0.2780003310124563,
        0.2696178359006846,
        0.2742807221623768,
        0.2924475074156633,
        0.31244714340666985,
        0.3001562619890163,
        0.307272035441342
      ]
    },
    {
      "n": 2049,
      "kind": "biased",
      "meanLogM": 5.865104166666581,
      "meanLogCompliance": 1.7387989485510698,
      "meanLogMin": -6.9626752982631155,
      "minCount": 48,
      "integrated": [
        0.02903855539287457,
        0.008052708638360174,
        0.002430047177484952,
        0.0006608914917846104,
        0.00019318366682934766,
        0.00009150805270863836,
        0.000050837807060354644,
        0,
        0,
        0,
        0
      ],
      "dysonScaled": [
        0.15395946196850394,
        0.0990156889896255,
        0.05153545015472331,
        0.022302538314670255,
        0.00921816106324026,
        0.006021241992819259,
        0.004312589971106553,
        0,
        0,
        0,
        0
      ]
    }
  ],
  "pulses": [
    {
      "kind": "clean",
      "x": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.0000920217246631605,
        "ledger": 0.00003329582496902628,
        "peak": 0.37695877236066,
        "arrival": 13.06,
        "final": 0.37695877236066,
        "flux": 0.376925476535691
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.000023004733945342082,
        "ledger": 0.000008319046750804304,
        "peak": 0.37687672302839764,
        "arrival": 13.05,
        "final": 0.37687672302839764,
        "flux": 0.37686840398164684
      }
    },
    {
      "kind": "alternating",
      "x": [
        0,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        -0.7
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00006707930270144491,
        "ledger": 0.0000011554132058819166,
        "peak": 0.046075165382695855,
        "arrival": 13.9,
        "final": 0.046075165382695855,
        "flux": 0.04607401002777623
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.000016768338084949264,
        "ledger": 2.888198553929744e-7,
        "peak": 0.04607257646548978,
        "arrival": 13.9,
        "final": 0.04607257646548978,
        "flux": 0.04607228765788895
      }
    },
    {
      "kind": "block",
      "x": [
        0,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00006304380791855024,
        "ledger": 0.000014358582371143402,
        "peak": 0.15928915809735525,
        "arrival": 16.26,
        "final": 0.15919919876066674,
        "flux": 0.1591853955579246
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.000015758662084697228,
        "ledger": 0.00000358900768210324,
        "peak": 0.15927652843304857,
        "arrival": 16.25,
        "final": 0.15918775258476794,
        "flux": 0.15918430258012456
      }
    },
    {
      "kind": "reverseblock",
      "x": [
        0,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00014400969263905772,
        "ledger": 0.00005883890638300193,
        "peak": 0.2064617217063854,
        "arrival": 15.68,
        "final": 0.16121319972867715,
        "flux": 0.1611838342793134
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.00003599788758246181,
        "ledger": 0.000014705381733898237,
        "peak": 0.20641205093979362,
        "arrival": 15.68,
        "final": 0.16128791268762008,
        "flux": 0.16128055603756788
      }
    },
    {
      "kind": "power-2",
      "x": [
        0,
        -1.3862943611198906,
        -0.8109302162163288,
        -0.5753641449035617,
        -0.44628710262841953,
        -0.3646431135879092,
        -0.3083013596545167,
        -0.26706278524904514,
        -0.2355660713127669,
        -0.2107210313156527,
        -0.19062035960864987,
        -0.1740227539792594,
        -0.1600854153470727,
        -0.14821594430744367,
        -0.13798574297390284,
        -0.12907704227514233,
        -0.12124924363286968,
        -0.11431682767989725,
        -0.10813444254055159,
        -0.10258658877510096,
        -0.0975803283388641,
        -0.09304003126978581,
        -0.08890352514166759,
        -0.0851192288375918,
        -0.0816439890405104,
        -0.07844142630656266,
        -0.07548065596569423,
        -0.07273528834174958,
        -0.07018263962254039,
        -0.06780310335136283,
        -0.06557964564598194,
        -0.06349739662916054,
        -0.061543317333507375
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.0002467772372363175,
        "ledger": 0.000004938173948726421,
        "peak": 0.03872177143246568,
        "arrival": 13.84,
        "final": 0.03793266962835085,
        "flux": 0.03792867208214653
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.00006167329583239844,
        "ledger": 0.0000012341321055445165,
        "peak": 0.03871393060826363,
        "arrival": 13.84,
        "final": 0.03792228140805683,
        "flux": 0.03792128278922012
      }
    },
    {
      "kind": "power-1",
      "x": [
        0,
        -0.6931471805599453,
        -0.4054651081081644,
        -0.28768207245178085,
        -0.22314355131420976,
        -0.1823215567939546,
        -0.15415067982725836,
        -0.13353139262452257,
        -0.11778303565638346,
        -0.10536051565782635,
        -0.09531017980432493,
        -0.0870113769896297,
        -0.08004270767353636,
        -0.07410797215372183,
        -0.06899287148695142,
        -0.06453852113757116,
        -0.06062462181643484,
        -0.05715841383994862,
        -0.05406722127027579,
        -0.05129329438755048,
        -0.04879016416943205,
        -0.04652001563489291,
        -0.044451762570833796,
        -0.0425596144187959,
        -0.0408219945202552,
        -0.03922071315328133,
        -0.03774032798284711,
        -0.03636764417087479,
        -0.03509131981127019,
        -0.033901551675681416,
        -0.03278982282299097,
        -0.03174869831458027,
        -0.030771658666753687
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.0001445667091479752,
        "ledger": 0.000021575792313627273,
        "peak": 0.18726792914931317,
        "arrival": 13.200000000000001,
        "final": 0.18726792914931317,
        "flux": 0.18724684602142838
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.00003614412387697996,
        "ledger": 0.000005392175952995126,
        "peak": 0.18722938024763439,
        "arrival": 13.19,
        "final": 0.18722938024763439,
        "flux": 0.18722410978656062
      }
    },
    {
      "kind": "power1",
      "x": [
        0,
        0.6931471805599453,
        0.4054651081081644,
        0.28768207245178085,
        0.22314355131420976,
        0.1823215567939546,
        0.15415067982725836,
        0.13353139262452257,
        0.11778303565638346,
        0.10536051565782635,
        0.09531017980432493,
        0.0870113769896297,
        0.08004270767353636,
        0.07410797215372183,
        0.06899287148695142,
        0.06453852113757116,
        0.06062462181643484,
        0.05715841383994862,
        0.05406722127027579,
        0.05129329438755048,
        0.04879016416943205,
        0.04652001563489291,
        0.044451762570833796,
        0.0425596144187959,
        0.0408219945202552,
        0.03922071315328133,
        0.03774032798284711,
        0.03636764417087479,
        0.03509131981127019,
        0.033901551675681416,
        0.03278982282299097,
        0.03174869831458027,
        0.030771658666753687
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00006254559493412692,
        "ledger": 0.000029151551922290686,
        "peak": 0.437157261544911,
        "arrival": 13.24,
        "final": 0.437157261544911,
        "flux": 0.4371283465334278
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.00001563469613563573,
        "ledger": 0.0000072872127493406325,
        "peak": 0.43711280281577036,
        "arrival": 13.24,
        "final": 0.43711280281577036,
        "flux": 0.43710557559399993
      }
    },
    {
      "kind": "power2",
      "x": [
        0,
        1.3862943611198906,
        0.8109302162163288,
        0.5753641449035617,
        0.44628710262841953,
        0.3646431135879092,
        0.3083013596545167,
        0.26706278524904514,
        0.2355660713127669,
        0.2107210313156527,
        0.19062035960864987,
        0.1740227539792594,
        0.1600854153470727,
        0.14821594430744367,
        0.13798574297390284,
        0.12907704227514233,
        0.12124924363286968,
        0.11431682767989725,
        0.10813444254055159,
        0.10258658877510096,
        0.0975803283388641,
        0.09304003126978581,
        0.08890352514166759,
        0.0851192288375918,
        0.0816439890405104,
        0.07844142630656266,
        0.07548065596569423,
        0.07273528834174958,
        0.07018263962254039,
        0.06780310335136283,
        0.06557964564598194,
        0.06349739662916054,
        0.061543317333507375
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00005355646757132515,
        "ledger": 0.000010552187107423783,
        "peak": 0.18015082632938229,
        "arrival": 14.06,
        "final": 0.18015082632938229,
        "flux": 0.1801402908618649
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.000013387330369818429,
        "ledger": 0.000002637491830659311,
        "peak": 0.18012140796763668,
        "arrival": 14.06,
        "final": 0.18012140796763668,
        "flux": 0.18011877542698532
      }
    },
    {
      "kind": "random",
      "x": [
        0,
        -0.7,
        0.7,
        -0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        0.7,
        0.7,
        -0.7,
        -0.7,
        -0.7,
        0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        -0.7,
        -0.7,
        -0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        0.7,
        -0.7,
        0.7,
        -0.7,
        0.7,
        0.7,
        -0.7,
        -0.7
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.00014848653708510184,
        "ledger": 6.612958341155589e-8,
        "peak": 0.0008609549699150754,
        "arrival": 15.34,
        "final": 0.000488894198276969,
        "flux": 0.0004888872228269492
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.000037114345862954146,
        "ledger": 1.6528580367661944e-8,
        "peak": 0.0008608734164961408,
        "arrival": 15.33,
        "final": 0.0004888320431484993,
        "flux": 0.0004888303034615795
      }
    },
    {
      "kind": "biased",
      "x": [
        0,
        0.95,
        0.95,
        0.95,
        0.95,
        0.95,
        0.95,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        -0.44999999999999996,
        -0.44999999999999996,
        -0.44999999999999996,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        0.95,
        0.95,
        -0.44999999999999996,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        -0.44999999999999996,
        0.95,
        -0.44999999999999996,
        -0.44999999999999996,
        0.95
      ],
      "coarse": {
        "h": 0.02,
        "T": 30,
        "err": 0.000060715213239692645,
        "ledger": 5.146272009020703e-8,
        "peak": 0.0006097093641785755,
        "arrival": 18.96,
        "final": 0.0006097093641785755,
        "flux": 0.0006096648917150116
      },
      "fine": {
        "h": 0.01,
        "T": 30,
        "err": 0.00001517961377139887,
        "ledger": 1.2868441454571763e-8,
        "peak": 0.0006096980126037153,
        "arrival": 18.95,
        "final": 0.0006096980126037153,
        "flux": 0.0006096868881687745
      }
    }
  ]
}
~~~
