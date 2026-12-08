# SC150 — exact escape ledger for a recirculating passive wave network
2026-12-08. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and finite computations only. P1/G1 remain open. No RH proof or empirical discovery. Manager handoff in this note.

## Continuity
Root AGENTS, native RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, CI summary 3f8c04eb (unrelated native PASS eb95fc7), BOARD opening sections and original SPIRAL_COMPUTATION b5cf0ec0 read. SC149 commit c3aadcfdc6c0bca151b94a5a5bede652547b152c and its feed-forward matched-port theorem inspected. SC142 finite cascade phase winding and SC141 fixed-delay obstruction are distinct prior reported results, not rerun here. Retrieved 30 Nov prime resonator proposal: p^(-1/2) couplings and log p delays were imposed, with all-pass group delay already derived. Do not count these as emergence. Recovered 5 Dec finite harmonic and reciprocal-wave dwell-time results are also different premises. Full historical transcripts, recent board tail and all specialists' current work not exhaustively retrieved. No native or CI validation of this note; no old queue or protected workflow edits.

## Independent physical model
A lossless clocked wave network consists of n internal traveling modes, a single external channel, one equal transit time tau>0, a fixed unitary mixing U, and a lossless two-mode input/output coupler. Each step maps internal state x and external input v into x'=A x+b v and y=c x+d v, where D=diag(r,1,...,1), g=sqrt(1-r^2), A=U D, b=g U e_0, c=g e_0^*, d=-r, 0<=r<1. The block map is exactly unitary (real orthogonal coupler followed by internal U). r is a controlled reflectivity, not a fitted arithmetic constant. Phase patterns and n are experimental design choices, not derived nature constants. No zeta, primes, or log p enter the equations.

Inject one unit impulse at time zero into an initially empty network, then no further input. Output amplitudes h_0=d, h_j=c A^(j-1)b for j>=1. Residual stored energy S_k=||A^k b||^2 after outputs through k. Exact escape ledger:
sum_{j=0}^k |h_j|^2 + S_k = 1.
AA*+bb*=I yields the finite reachability Gram identity
sum_{k=0}^{K-1} A^k bb* (A*)^k = I-A^K(A*)^K,
hence sum_{k=0}^{K-1} S_k = n-||A^K||_F^2 <= n.
In particular S_k decreases to zero and, for K>=1, S_K<=n/K. The escape distribution P(L=j)=|h_j|^2 is normalized even if dark modes exist (the actual injected state cannot excite them). The truncated first moment E min(L,K)=sum_{k=0}^{K-1}S_k=sum_{j=0}^K j|h_j|^2+K S_K is exactly the trace above. Physical dwell time mean <= n tau, with equality if A has no unit-modulus eigenvalues. More generally the unit-modulus eigenvectors of finite contraction A reduce it (if Av=lambda v and |lambda|=1, norm saturation gives A*Av=v, hence A*v=conj(lambda)v); remove them successively to obtain dark unitary block of dimension d_dark and stable block. Thus E L=n-d_dark, no arbitrary random-phase assumption. This is an escape-energy sum rule, not just eigenfrequency counting.

Distinct impulse input times give orthogonal total output sequences: their global inner product is conserved by unitarity over a common finite time window, and the residual cross-state term tends to zero by Cauchy-Schwarz and S_k->0. Thus sum_{j>=0} conj(h_j)h_{j+m}=0 for every integer m>0, and norm squared=1 for m=0. It follows by Fourier/Parseval (or absolute convergence on the stable reachable subspace) that |H(exp(i omega tau))|^2=1 at all real frequencies. No stationary single-port power spectrum can reveal an arithmetic comb in this model; a phase-sensitive observable, a second port, or a changed physical mechanism is necessary. This does not exclude information in transient intensity or spectral phase. For measured finite K, the error in a lag-m autocorrelation is bounded by sqrt(S_{K-m} S_K) for 1<=m<=K, without assuming phase randomness.

Sharpness and nonuniversality: choose U the cyclic permutation, n modes. Then h_0=-r, h_{jn}=(1-r^2)r^(j-1) for j>=1, and all other h vanish. S_k=(1-r^2)r^(2 floor(k/n)); mean exactly n for every r<1. At r=0 all energy leaves at step n, attaining the sharp Markov scaling at k=n-1 up to the indexing convention. As r approaches 1, conditional tail becomes arbitrarily long at unchanged mean n, while injected energy shrinks. There is no coupling-independent exponential tail rate: for r>0 the asymptotic exponent is -2 log r/(n tau), tending to zero. No logarithmic prime spectrum or critical half-threshold follows from passive conservation, even in a fully recurrent loop.

## Executed experiment
JavaScript numerical certificate executed in tool sandbox, 36 DFT/phase/cycle configurations plus five one-mode controls; n=4,6,8, r=.5,.9, K=4096; n=1 r=0,.5,.9,.99,.999 K=8192. Golden static phase ramp 2pi*j/phi^2, non-golden 2pi*j/sqrt(2), generic quadratic phase ramp, seeded random phases, flat phases, and cycle permutation. These are controlled preparations, not assumptions on arithmetic. All steps check energy and truncated mean; powers-of-two checkpoints independently propagate every initial basis state to compute Frobenius norm; lag 1..8 autocorrelations compared to rigorous residual-energy error; cycle analytic comparison. Finite numeric tolerance 2e-8 for ledger and trace, 2e-9 for excess autocorrelation. Errors are observed floating discrepancies, not rigorous interval bounds. No external lab evidence. Static random phases are not dynamic dephasing.

### Reproduction (Node.js)
```js
const run = function(){
 const pi=Math.PI, phi=(1+Math.sqrt(5))/2;
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], scale=(a,r)=>[a[0]*r,a[1]*r], conj=a=>[a[0],-a[1]], norm=a=>a[0]*a[0]+a[1]*a[1], ex=t=>[Math.cos(t),Math.sin(t)], vnorm=v=>v.reduce((s,a)=>s+norm(a),0);
 const assert=(c,m)=>{if(!c)throw Error(m)};
 let rng=20261208; const rnd=()=>{rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng/4294967296};
 function test(n,r,kind,K){
  const theta=Array.from({length:n},(_,j)=>kind==="golden"?2*pi*j/(phi*phi):kind==="nongolden"?2*pi*j/Math.sqrt(2):kind==="power"?2*pi*(j/n)**2:kind==="scrambled"?2*pi*rnd():0);
  const U=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>kind==="cycle"?[(i===(j+1)%n)?1:0,0]:scale(ex(theta[i]+2*pi*i*j/n),1/Math.sqrt(n))));
  const u=v=>U.map(row=>row.reduce((s,a,j)=>add(s,mul(a,v[j])),[0,0]));
  const e=j=>Array.from({length:n},(_,i)=>[i===j?1:0,0]);
  const g=Math.sqrt(1-r*r), b=u(e(0)).map(a=>scale(a,g));
  const A=v=>u(v.map((a,j)=>scale(a,j===0?r:1)));
  let x=b, cols=Array.from({length:n},(_,j)=>e(j)), h=[[-r,0]], S=[vnorm(x)], energy=r*r, sumS=0, moment=0, maxErr=0, maxTraceErr=0, snapshots={};
  for(let k=1;k<=K;k++){
   sumS+=vnorm(x);
   const out=scale(x[0],g);h.push(out);energy+=norm(out);moment+=k*norm(out);
   x=A(x);cols=cols.map(A);S.push(vnorm(x));
   maxErr=Math.max(maxErr,Math.abs(energy+S[k]-1),Math.abs(sumS-moment-k*S[k]));
   if((k&(k-1))===0||k===K){const trace=n-cols.reduce((s,v)=>s+vnorm(v),0);maxTraceErr=Math.max(maxTraceErr,Math.abs(sumS-trace)); if([16,128,1024,K].includes(k))snapshots[k]={tail:S[k],mean:sumS,trace};}
  }
  let maxCorr=0, maxCorrExcess=0;
  for(let m=1;m<=Math.min(8,K);m++){
   let c=[0,0];for(let j=0;j<=K-m;j++)c=add(c,mul(conj(h[j]),h[j+m]));
   const a=Math.sqrt(norm(c)), bound=Math.sqrt(S[K-m]*S[K]);maxCorr=Math.max(maxCorr,a);maxCorrExcess=Math.max(maxCorrExcess,a-bound);
  }
  assert(maxErr<2e-8,"energy/mean "+kind+" "+maxErr);
  assert(maxTraceErr<2e-8,"trace "+kind+" "+maxTraceErr);
  assert(maxCorrExcess<2e-9,"corr "+kind+" "+maxCorrExcess);
  assert(S[K]<=n/K+1e-10,"Markov");
  if(kind==="cycle"){
   assert(Math.abs(S[K]-(1-r*r)*r**(2*Math.floor(K/n)))<1e-10,"cycle survival");
   assert(Math.abs(sumS-n*(1-r**(2*Math.floor(K/n)))-(K%n)*(1-r*r)*r**(2*Math.floor(K/n)))<1e-8,"cycle mean");
  }
  return {n,r,kind,K,tail:S[K],mean:sumS,maxErr,maxTraceErr,maxCorr,maxCorrExcess,snapshots};
 }
 const rows=[];
 for(const n of [4,6,8])for(const kind of ["golden","nongolden","power","scrambled","flat","cycle"])for(const r of [.5,.9])rows.push(test(n,r,kind,4096));
 for(const r of [0,.5,.9,.99,.999])rows.push(test(1,r,"cycle",8192));
 return {rows,summary:{cases:rows.length,maxEnergyOrMeanError:Math.max(...rows.map(a=>a.maxErr)),maxTraceError:Math.max(...rows.map(a=>a.maxTraceErr)),maxCorrExcess:Math.max(...rows.map(a=>a.maxCorrExcess)),maxTail:Math.max(...rows.map(a=>a.tail))}};
};
console.log(JSON.stringify(run(),null,2));
```

### Actual executed receipt
```json
{
  "rows": [
    {
      "n": 4,
      "r": 0.5,
      "kind": "golden",
      "K": 4096,
      "tail": 7.802861342588563e-162,
      "mean": 4,
      "maxErr": 8.332754116552164e-15,
      "maxTraceErr": 2.6645352591003757e-15,
      "maxCorr": 1.9020937787517017e-16,
      "maxCorrExcess": 1.9020937787517017e-16,
      "snapshots": {
        "16": {
          "tail": 0.040643445985878046,
          "mean": 3.6126522744005354,
          "trace": 3.612652274400536
        },
        "128": {
          "tail": 9.26496748086114e-7,
          "mean": 3.9999894733482466,
          "trace": 3.999989473348247
        },
        "1024": {
          "tail": 8.703767394240596e-42,
          "mean": 4,
          "trace": 4
        },
        "4096": {
          "tail": 7.802861342588563e-162,
          "mean": 4,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "golden",
      "K": 4096,
      "tail": 1.1183292348108288e-27,
      "mean": 3.999999999999984,
      "maxErr": 2.797226998986965e-14,
      "maxTraceErr": 1.5987211554602254e-14,
      "maxCorr": 2.6000880410233346e-16,
      "maxCorrExcess": 2.600088041011668e-16,
      "snapshots": {
        "16": {
          "tail": 0.07030752959246053,
          "mean": 1.97104289767398,
          "trace": 1.9710428976739807
        },
        "128": {
          "tail": 0.0038898299120131187,
          "mean": 3.7588879705737654,
          "trace": 3.758887970573772
        },
        "1024": {
          "tail": 7.467812649448742e-9,
          "mean": 3.9999994668502357,
          "trace": 3.999999466850242
        },
        "4096": {
          "tail": 1.1183292348108288e-27,
          "mean": 3.999999999999984,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.5,
      "kind": "nongolden",
      "K": 4096,
      "tail": 4.541371372490674e-94,
      "mean": 4,
      "maxErr": 4.284855735379403e-15,
      "maxTraceErr": 2.6645352591003757e-15,
      "maxCorr": 7.587596880907327e-16,
      "maxCorrExcess": 7.587596880907327e-16,
      "snapshots": {
        "16": {
          "tail": 0.031874825930609786,
          "mean": 3.489549955453309,
          "trace": 3.4895499554533087
        },
        "128": {
          "tail": 0.00006909692278128216,
          "mean": 3.9986299071696663,
          "trace": 3.9986299071696654
        },
        "1024": {
          "tail": 5.0297467237037315e-25,
          "mean": 4,
          "trace": 4
        },
        "4096": {
          "tail": 4.541371372490674e-94,
          "mean": 4,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "nongolden",
      "K": 4096,
      "tail": 1.1184249160915026e-17,
      "mean": 3.9999999999999925,
      "maxErr": 3.646551259628252e-14,
      "maxTraceErr": 1.3766765505351941e-14,
      "maxCorr": 7.865188418756272e-16,
      "maxCorrExcess": 7.752877421629483e-16,
      "snapshots": {
        "16": {
          "tail": 0.06944086618897356,
          "mean": 1.9822542355577706,
          "trace": 1.9822542355577712
        },
        "128": {
          "tail": 0.00358978343872176,
          "mean": 3.630024141859896,
          "trace": 3.6300241418598924
        },
        "1024": {
          "tail": 0.0000015948814843472068,
          "mean": 3.9998084367259517,
          "trace": 3.9998084367259428
        },
        "4096": {
          "tail": 1.1184249160915026e-17,
          "mean": 3.9999999999999925,
          "trace": 3.9999999999999987
        }
      }
    },
    {
      "n": 4,
      "r": 0.5,
      "kind": "power",
      "K": 4096,
      "tail": 2.324453354021492e-26,
      "mean": 3.9999999999999885,
      "maxErr": 1.828974083266262e-14,
      "maxTraceErr": 1.1546319456101628e-14,
      "maxCorr": 2.404219035939972e-16,
      "maxCorrExcess": 2.404219035704401e-16,
      "snapshots": {
        "16": {
          "tail": 0.02177212730125559,
          "mean": 3.1136542432774066,
          "trace": 3.1136542432774057
        },
        "128": {
          "tail": 0.002433521412208425,
          "mean": 3.8166073896675337,
          "trace": 3.8166073896675305
        },
        "1024": {
          "tail": 1.5423664031391437e-8,
          "mean": 3.9999988376488393,
          "trace": 3.9999988376488407
        },
        "4096": {
          "tail": 2.324453354021492e-26,
          "mean": 3.9999999999999885,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "power",
      "K": 4096,
      "tail": 1.2392014923215415e-7,
      "mean": 3.9999485384387987,
      "maxErr": 2.9267170284508204e-14,
      "maxTraceErr": 4.574118861455645e-14,
      "maxCorr": 1.251209751541298e-7,
      "maxCorrExcess": 4.408674141560625e-17,
      "snapshots": {
        "16": {
          "tail": 0.05513080758080045,
          "mean": 1.86999555266017,
          "trace": 1.8699955526601704
        },
        "128": {
          "tail": 0.0026312514594493946,
          "mean": 3.2334685809732315,
          "trace": 3.233468580973226
        },
        "1024": {
          "tail": 0.00020402069800070472,
          "mean": 3.915274289638244,
          "trace": 3.9152742896382127
        },
        "4096": {
          "tail": 1.2392014923215415e-7,
          "mean": 3.9999485384387987,
          "trace": 3.999948538438753
        }
      }
    },
    {
      "n": 4,
      "r": 0.5,
      "kind": "scrambled",
      "K": 4096,
      "tail": 0,
      "mean": 4,
      "maxErr": 4.672064030357666e-15,
      "maxTraceErr": 2.220446049250313e-15,
      "maxCorr": 3.0035729664963803e-16,
      "maxCorrExcess": 3.0035729664963803e-16,
      "snapshots": {
        "16": {
          "tail": 0.020077375136243907,
          "mean": 3.885773701766988,
          "trace": 3.8857737017669867
        },
        "128": {
          "tail": 1.1245595882935442e-11,
          "mean": 3.999999999938319,
          "trace": 3.9999999999383173
        },
        "1024": {
          "tail": 1.0811373077887648e-85,
          "mean": 4,
          "trace": 4
        },
        "4096": {
          "tail": 0,
          "mean": 4,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "scrambled",
      "K": 4096,
      "tail": 3.7747153038643216e-17,
      "mean": 4,
      "maxErr": 9.288393867712391e-14,
      "maxTraceErr": 4.973799150320701e-14,
      "maxCorr": 6.123878967869741e-16,
      "maxCorrExcess": 5.744842913693736e-16,
      "snapshots": {
        "16": {
          "tail": 0.05590703597337028,
          "mean": 1.8130144373853894,
          "trace": 1.8130144373853865
        },
        "128": {
          "tail": 0.005620387112616389,
          "mean": 3.3531257085850763,
          "trace": 3.3531257085850474
        },
        "1024": {
          "tail": 0.0000025759449060925577,
          "mean": 3.999688375905358,
          "trace": 3.9996883759053135
        },
        "4096": {
          "tail": 3.7747153038643216e-17,
          "mean": 4,
          "trace": 3.999999999999995
        }
      }
    },
    {
      "n": 4,
      "r": 0.5,
      "kind": "flat",
      "K": 4096,
      "tail": 4.48096268796473e-33,
      "mean": 1.9999999999999982,
      "maxErr": 1.0761930105348123e-15,
      "maxTraceErr": 6.306066779870889e-14,
      "maxCorr": 1.4333310256614558e-16,
      "maxCorrExcess": 1.4333310256614558e-16,
      "snapshots": {
        "16": {
          "tail": 0.0013345589977440595,
          "mean": 1.9953743201434953,
          "trace": 1.9953743201434953
        },
        "128": {
          "tail": 3.312606523244354e-20,
          "mean": 1.9999999999999982,
          "trace": 1.9999999999999978
        },
        "1024": {
          "tail": 4.480962687964244e-33,
          "mean": 1.9999999999999982,
          "trace": 2.000000000000013
        },
        "4096": {
          "tail": 4.48096268796473e-33,
          "mean": 1.9999999999999982,
          "trace": 2.0000000000000613
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "flat",
      "K": 4096,
      "tail": 1.3896271800115003e-33,
      "mean": 1.9999999999999962,
      "maxErr": 2.774754577354781e-15,
      "maxTraceErr": 9.658940314238862e-14,
      "maxCorr": 1.1483534664236416e-16,
      "maxCorrExcess": 1.1483534664236416e-16,
      "snapshots": {
        "16": {
          "tail": 0.03235195056877574,
          "mean": 1.489372892224575,
          "trace": 1.4893728922245755
        },
        "128": {
          "tail": 0.00006073997864922199,
          "mean": 1.9988157646753992,
          "trace": 1.9988157646753963
        },
        "1024": {
          "tail": 1.9557160276002347e-25,
          "mean": 1.9999999999999962,
          "trace": 1.9999999999999876
        },
        "4096": {
          "tail": 1.3896271800115003e-33,
          "mean": 1.9999999999999962,
          "trace": 2.000000000000093
        }
      }
    },
    {
      "n": 4,
      "r": 0.5,
      "kind": "cycle",
      "K": 4096,
      "tail": 0,
      "mean": 3.999999999999998,
      "maxErr": 1.412281749879618e-15,
      "maxTraceErr": 2.220446049250313e-15,
      "maxCorr": 1.8503717077085944e-17,
      "maxCorrExcess": 1.8503717077085944e-17,
      "snapshots": {
        "16": {
          "tail": 0.0029296874999999996,
          "mean": 3.9843749999999996,
          "trace": 3.984375
        },
        "128": {
          "tail": 4.065758146820641e-20,
          "mean": 3.999999999999998,
          "trace": 4
        },
        "1024": {
          "tail": 5.593755548400154e-155,
          "mean": 3.999999999999998,
          "trace": 4
        },
        "4096": {
          "tail": 0,
          "mean": 3.999999999999998,
          "trace": 4
        }
      }
    },
    {
      "n": 4,
      "r": 0.9,
      "kind": "cycle",
      "K": 4096,
      "tail": 3.6932859397996224e-95,
      "mean": 3.9999999999999956,
      "maxErr": 8.931135724640077e-15,
      "maxTraceErr": 5.773159728050814e-15,
      "maxCorr": 5.0041367082956186e-17,
      "maxCorrExcess": 5.0041367082956186e-17,
      "snapshots": {
        "16": {
          "tail": 0.08178876989999997,
          "mean": 2.2781311599999983,
          "trace": 2.278131159999999
        },
        "128": {
          "tail": 0.00022401350697703334,
          "mean": 3.995283926168905,
          "trace": 3.9952839261689044
        },
        "1024": {
          "tail": 7.09444512607946e-25,
          "mean": 3.9999999999999956,
          "trace": 4
        },
        "4096": {
          "tail": 3.6932859397996224e-95,
          "mean": 3.9999999999999956,
          "trace": 4
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "golden",
      "K": 4096,
      "tail": 1.0551574192672558e-35,
      "mean": 5.999999999999994,
      "maxErr": 7.439389218549502e-14,
      "maxTraceErr": 2.398081733190338e-14,
      "maxCorr": 9.41673866392097e-16,
      "maxCorrExcess": 9.41673866392097e-16,
      "snapshots": {
        "16": {
          "tail": 0.0688172717766941,
          "mean": 4.819183896497148,
          "trace": 4.819183896497136
        },
        "128": {
          "tail": 0.001735182601605316,
          "mean": 5.906267552558878,
          "trace": 5.906267552558857
        },
        "1024": {
          "tail": 9.22468356466975e-11,
          "mean": 5.999999995019376,
          "trace": 5.999999995019358
        },
        "4096": {
          "tail": 1.0551574192672558e-35,
          "mean": 5.999999999999994,
          "trace": 6
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "golden",
      "K": 4096,
      "tail": 1.643744195502024e-8,
      "mean": 5.9999944266499625,
      "maxErr": 1.5891606607032482e-13,
      "maxTraceErr": 1.5276668818842154e-13,
      "maxCorr": 1.6632794458045545e-8,
      "maxCorrExcess": 4.511637051261469e-16,
      "snapshots": {
        "16": {
          "tail": 0.09254711587978527,
          "mean": 2.248116139663258,
          "trace": 2.248116139663239
        },
        "128": {
          "tail": 0.00631295309845514,
          "mean": 5.095784324815328,
          "trace": 5.095784324815259
        },
        "1024": {
          "tail": 0.00014337314652190992,
          "mean": 5.9513886614321025,
          "trace": 5.951388661431954
        },
        "4096": {
          "tail": 1.643744195502024e-8,
          "mean": 5.9999944266499625,
          "trace": 5.99999442664981
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "nongolden",
      "K": 4096,
      "tail": 0.00006507255387345138,
      "mean": 5.868756171727266,
      "maxErr": 9.222067554048863e-13,
      "maxTraceErr": 1.4077627952246985e-12,
      "maxCorr": 0.00006520176958613172,
      "maxCorrExcess": 2.2875039536185415e-15,
      "snapshots": {
        "16": {
          "tail": 0.048188255789959736,
          "mean": 4.67992120936753,
          "trace": 4.679921209367528
        },
        "128": {
          "tail": 0.0004657378890444835,
          "mean": 5.060886136781765,
          "trace": 5.060886136781848
        },
        "1024": {
          "tail": 0.0002985751945726058,
          "mean": 5.397808304268914,
          "trace": 5.397808304269549
        },
        "4096": {
          "tail": 0.00006507255387345138,
          "mean": 5.868756171727266,
          "trace": 5.868756171728673
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "nongolden",
      "K": 4096,
      "tail": 0.000058267584033672054,
      "mean": 5.283194633849188,
      "maxErr": 3.036182416593647e-13,
      "maxTraceErr": 2.6432189770275727e-12,
      "maxCorr": 0.00005828653367524089,
      "maxCorrExcess": 1.8506653457969757e-15,
      "snapshots": {
        "16": {
          "tail": 0.09062063984746833,
          "mean": 2.3083140098183734,
          "trace": 2.3083140098183543
        },
        "128": {
          "tail": 0.0032018617031762528,
          "mean": 4.8648882686674515,
          "trace": 4.864888268667451
        },
        "1024": {
          "tail": 0.00007479669994582048,
          "mean": 5.079855374692539,
          "trace": 5.079855374693208
        },
        "4096": {
          "tail": 0.000058267584033672054,
          "mean": 5.283194633849188,
          "trace": 5.283194633851831
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "power",
      "K": 4096,
      "tail": 0.00004725925265788801,
      "mean": 5.925427441432717,
      "maxErr": 2.5868196473766147e-13,
      "maxTraceErr": 3.232969447708456e-13,
      "maxCorr": 0.00004737924210234464,
      "maxCorrExcess": 7.057749567065952e-16,
      "snapshots": {
        "16": {
          "tail": 0.03852879072269247,
          "mean": 3.700442727436011,
          "trace": 3.700442727436
        },
        "128": {
          "tail": 0.003010059229229915,
          "mean": 4.914717610706368,
          "trace": 4.914717610706322
        },
        "1024": {
          "tail": 0.0003313295004738793,
          "mean": 5.477186479779261,
          "trace": 5.477186479779083
        },
        "4096": {
          "tail": 0.00004725925265788801,
          "mean": 5.925427441432717,
          "trace": 5.925427441432394
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "power",
      "K": 4096,
      "tail": 0.00006793768922120925,
      "mean": 5.346170427513055,
      "maxErr": 2.3925306180672123e-13,
      "maxTraceErr": 8.86402062860725e-13,
      "maxCorr": 0.0000679546193012042,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.0730446293283536,
          "mean": 2.053368056370245,
          "trace": 2.053368056370226
        },
        "128": {
          "tail": 0.005044924139022049,
          "mean": 3.918360497695873,
          "trace": 3.918360497695785
        },
        "1024": {
          "tail": 0.00029448712207630595,
          "mean": 5.019107734386968,
          "trace": 5.019107734386609
        },
        "4096": {
          "tail": 0.00006793768922120925,
          "mean": 5.346170427513055,
          "trace": 5.346170427512169
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "scrambled",
      "K": 4096,
      "tail": 8.216872090792461e-45,
      "mean": 6.00000000000002,
      "maxErr": 3.1763223512072114e-14,
      "maxTraceErr": 3.375077994860476e-14,
      "maxCorr": 3.4796579175333954e-15,
      "maxCorrExcess": 3.4796579175333954e-15,
      "snapshots": {
        "16": {
          "tail": 0.08715649330119547,
          "mean": 4.2145719110078765,
          "trace": 4.214571911007868
        },
        "128": {
          "tail": 0.001532281886065532,
          "mean": 5.939471728093929,
          "trace": 5.939471728093897
        },
        "1024": {
          "tail": 5.947247818961531e-13,
          "mean": 5.999999999974831,
          "trace": 5.999999999974799
        },
        "4096": {
          "tail": 8.216872090792461e-45,
          "mean": 6.00000000000002,
          "trace": 6
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "scrambled",
      "K": 4096,
      "tail": 0.00002692431736718503,
      "mean": 5.107672914131261,
      "maxErr": 5.199868313709999e-13,
      "maxTraceErr": 3.042011087472929e-12,
      "maxCorr": 0.000026832216985204124,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.07374323936173995,
          "mean": 2.0213917796279075,
          "trace": 2.021391779627881
        },
        "128": {
          "tail": 0.003945727996881016,
          "mean": 3.5870392296569538,
          "trace": 3.5870392296567726
        },
        "1024": {
          "tail": 0.0003991665315840061,
          "mean": 4.827911034848233,
          "trace": 4.827911034847203
        },
        "4096": {
          "tail": 0.00002692431736718503,
          "mean": 5.107672914131261,
          "trace": 5.107672914128219
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "flat",
      "K": 4096,
      "tail": 4.852240357998596e-31,
      "mean": 2.000000000000001,
      "maxErr": 1.2236954262380728e-15,
      "maxTraceErr": 3.889333299866848e-12,
      "maxCorr": 4.660630221976668e-16,
      "maxCorrExcess": 4.660630221976663e-16,
      "snapshots": {
        "16": {
          "tail": 0.0005546975258792239,
          "mean": 1.998325155758112,
          "trace": 1.9983251557580957
        },
        "128": {
          "tail": 1.0602182748232965e-23,
          "mean": 2.000000000000001,
          "trace": 1.9999999999998757
        },
        "1024": {
          "tail": 4.852240357993384e-31,
          "mean": 2.000000000000001,
          "trace": 1.999999999999024
        },
        "4096": {
          "tail": 4.852240357998596e-31,
          "mean": 2.000000000000001,
          "trace": 1.9999999999961116
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "flat",
      "K": 4096,
      "tail": 2.4550128579268667e-30,
      "mean": 2.000000000000007,
      "maxErr": 1.2031323838377919e-14,
      "maxTraceErr": 3.915978652457852e-12,
      "maxCorr": 5.833353357816649e-16,
      "maxCorrExcess": 5.833353357816624e-16,
      "snapshots": {
        "16": {
          "tail": 0.03357942051629191,
          "mean": 1.537826546610236,
          "trace": 1.537826546610214
        },
        "128": {
          "tail": 0.000020751894518318424,
          "mean": 1.9996563954619024,
          "trace": 1.9996563954617717
        },
        "1024": {
          "tail": 1.4007899858557673e-29,
          "mean": 2.000000000000007,
          "trace": 1.9999999999990186
        },
        "4096": {
          "tail": 2.4550128579268667e-30,
          "mean": 2.000000000000007,
          "trace": 1.9999999999960911
        }
      }
    },
    {
      "n": 6,
      "r": 0.5,
      "kind": "cycle",
      "K": 4096,
      "tail": 0,
      "mean": 5.999999999999999,
      "maxErr": 2.442490654175357e-15,
      "maxTraceErr": 8.881784197001252e-16,
      "maxCorr": 1.8503717077085944e-17,
      "maxCorrExcess": 1.8503717077085944e-17,
      "snapshots": {
        "16": {
          "tail": 0.04687499999999999,
          "mean": 5.812499999999999,
          "trace": 5.8125
        },
        "128": {
          "tail": 1.7053025658242402e-13,
          "mean": 5.999999999998976,
          "trace": 5.999999999998977
        },
        "1024": {
          "tail": 3.3485958728972895e-103,
          "mean": 5.999999999999999,
          "trace": 6
        },
        "4096": {
          "tail": 0,
          "mean": 5.999999999999999,
          "trace": 6
        }
      }
    },
    {
      "n": 6,
      "r": 0.9,
      "kind": "cycle",
      "K": 4096,
      "tail": 7.337303375009884e-64,
      "mean": 5.999999999999996,
      "maxErr": 2.243344399133207e-14,
      "maxTraceErr": 2.220446049250313e-14,
      "maxCorr": 5.0041367082956186e-17,
      "maxCorrExcess": 5.0041367082956186e-17,
      "snapshots": {
        "16": {
          "tail": 0.12465899999999996,
          "mean": 2.562035999999998,
          "trace": 2.562035999999999
        },
        "128": {
          "tail": 0.0022747778846867847,
          "mean": 5.932714464673979,
          "trace": 5.932714464674001
        },
        "1024": {
          "tail": 5.262678146048205e-17,
          "mean": 5.999999999999996,
          "trace": 5.999999999999998
        },
        "4096": {
          "tail": 7.337303375009884e-64,
          "mean": 5.999999999999996,
          "trace": 6
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "golden",
      "K": 4096,
      "tail": 0.00007175302400927928,
      "mean": 7.373739232429882,
      "maxErr": 2.490230244234226e-13,
      "maxTraceErr": 4.1655567883935873e-13,
      "maxCorr": 0.0000717859247639581,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.06302882717407854,
          "mean": 4.084817925977985,
          "trace": 4.084817925978003
        },
        "128": {
          "tail": 0.003099186231036681,
          "mean": 6.442810442818747,
          "trace": 6.442810442818831
        },
        "1024": {
          "tail": 0.00013962106794630864,
          "mean": 7.101581668499398,
          "trace": 7.1015816684996445
        },
        "4096": {
          "tail": 0.00007175302400927928,
          "mean": 7.373739232429882,
          "trace": 7.373739232430299
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "golden",
      "K": 4096,
      "tail": 0.00008566729627390534,
      "mean": 7.746134499081241,
      "maxErr": 2.2332136140335024e-13,
      "maxTraceErr": 2.3359092438113294e-13,
      "maxCorr": 0.00008578302657412078,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.08306992558164336,
          "mean": 2.1653763575426055,
          "trace": 2.165376357542627
        },
        "128": {
          "tail": 0.012273527943318601,
          "mean": 5.585191455937917,
          "trace": 5.585191455938022
        },
        "1024": {
          "tail": 0.0002568396209262235,
          "mean": 7.281706135254098,
          "trace": 7.281706135254297
        },
        "4096": {
          "tail": 0.00008566729627390534,
          "mean": 7.746134499081241,
          "trace": 7.7461344990814744
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "nongolden",
      "K": 4096,
      "tail": 7.71212489828889e-7,
      "mean": 7.0024195512353495,
      "maxErr": 5.105269505756294e-13,
      "maxTraceErr": 3.170796958329447e-13,
      "maxCorr": 7.725605801479079e-7,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.06708559158200209,
          "mean": 5.341322565972001,
          "trace": 5.341322565971993
        },
        "128": {
          "tail": 0.001741883119236819,
          "mean": 6.254693312625056,
          "trace": 6.254693312624972
        },
        "1024": {
          "tail": 0.0002150580235950871,
          "mean": 6.908714383166106,
          "trace": 6.908714383165895
        },
        "4096": {
          "tail": 7.71212489828889e-7,
          "mean": 7.0024195512353495,
          "trace": 7.002419551235667
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "nongolden",
      "K": 4096,
      "tail": 0.00008155645836643543,
      "mean": 6.779287820212257,
      "maxErr": 1.3612444504929044e-12,
      "maxTraceErr": 1.545430450278218e-12,
      "maxCorr": 0.00008167645199544077,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.09908035356044481,
          "mean": 2.35657340854569,
          "trace": 2.356573408545703
        },
        "128": {
          "tail": 0.006682854920813296,
          "mean": 5.674488276843181,
          "trace": 5.674488276843132
        },
        "1024": {
          "tail": 0.0002527405413734283,
          "mean": 6.314300053727435,
          "trace": 6.314300053726739
        },
        "4096": {
          "tail": 0.00008155645836643543,
          "mean": 6.779287820212257,
          "trace": 6.779287820210712
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "power",
      "K": 4096,
      "tail": 0.000055420345598132626,
      "mean": 7.068031140998437,
      "maxErr": 4.9460435747050724e-14,
      "maxTraceErr": 7.958078640513122e-13,
      "maxCorr": 0.00005375762154859864,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.05295280050946599,
          "mean": 4.2001659994898946,
          "trace": 4.200165999489906
        },
        "128": {
          "tail": 0.003386608914048014,
          "mean": 5.501446487816509,
          "trace": 5.501446487816516
        },
        "1024": {
          "tail": 0.0004403965529717198,
          "mean": 6.568804783341698,
          "trace": 6.56880478334154
        },
        "4096": {
          "tail": 0.000055420345598132626,
          "mean": 7.068031140998437,
          "trace": 7.0680311409976415
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "power",
      "K": 4096,
      "tail": 0.000122858591825755,
      "mean": 6.382755349483737,
      "maxErr": 2.8410607200157756e-13,
      "maxTraceErr": 5.728750807065808e-13,
      "maxCorr": 0.00011858125477144305,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0.08260770785850721,
          "mean": 2.1826346904559375,
          "trace": 2.1826346904559584
        },
        "128": {
          "tail": 0.00623379494480307,
          "mean": 4.522351956485834,
          "trace": 4.52235195648593
        },
        "1024": {
          "tail": 0.000465436892668268,
          "mean": 5.639498586195562,
          "trace": 5.639498586195567
        },
        "4096": {
          "tail": 0.000122858591825755,
          "mean": 6.382755349483737,
          "trace": 6.382755349483164
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "scrambled",
      "K": 4096,
      "tail": 0.000044123859637581677,
      "mean": 7.933224348732308,
      "maxErr": 6.732669977083106e-13,
      "maxTraceErr": 8.686384944667225e-13,
      "maxCorr": 0.000044240677053872375,
      "maxCorrExcess": 9.680095809129485e-16,
      "snapshots": {
        "16": {
          "tail": 0.10826264368361982,
          "mean": 4.726815536928652,
          "trace": 4.726815536928676
        },
        "128": {
          "tail": 0.004334317263846556,
          "mean": 6.662183580422604,
          "trace": 6.662183580422737
        },
        "1024": {
          "tail": 0.00033969743741655325,
          "mean": 7.490798713037062,
          "trace": 7.490798713037565
        },
        "4096": {
          "tail": 0.000044123859637581677,
          "mean": 7.933224348732308,
          "trace": 7.933224348733177
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "scrambled",
      "K": 4096,
      "tail": 1.0645923295126827e-9,
      "mean": 7.999999709792885,
      "maxErr": 6.852808251411879e-14,
      "maxTraceErr": 1.0658141036401503e-13,
      "maxCorr": 1.0803587981811301e-9,
      "maxCorrExcess": 1.208876941238517e-15,
      "snapshots": {
        "16": {
          "tail": 0.11772363714282447,
          "mean": 2.5271477472366572,
          "trace": 2.52714774723667
        },
        "128": {
          "tail": 0.010639610410454275,
          "mean": 6.7078637934865055,
          "trace": 6.707863793486532
        },
        "1024": {
          "tail": 0.00008614334522536693,
          "mean": 7.976681989883428,
          "trace": 7.9766819898835
        },
        "4096": {
          "tail": 1.0645923295126827e-9,
          "mean": 7.999999709792885,
          "trace": 7.999999709792991
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "flat",
      "K": 4096,
      "tail": 7.331348656723252e-31,
      "mean": 1.9999999999999996,
      "maxErr": 8.225488668124909e-16,
      "maxTraceErr": 4.760192240382821e-12,
      "maxCorr": 2.1855597347606497e-16,
      "maxCorrExcess": 2.1855597347606424e-16,
      "snapshots": {
        "16": {
          "tail": 0.0003225984109858292,
          "mean": 1.999089649966322,
          "trace": 1.9990896499663382
        },
        "128": {
          "tail": 8.480832486900138e-26,
          "mean": 1.9999999999999996,
          "trace": 2.0000000000001474
        },
        "1024": {
          "tail": 7.331348656733911e-31,
          "mean": 1.9999999999999996,
          "trace": 2.0000000000011866
        },
        "4096": {
          "tail": 7.331348656723252e-31,
          "mean": 1.9999999999999996,
          "trace": 2.0000000000047597
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "flat",
      "K": 4096,
      "tail": 3.9769207470136876e-30,
      "mean": 1.9999999999999956,
      "maxErr": 5.737377271180309e-15,
      "maxTraceErr": 4.757971794333571e-12,
      "maxCorr": 3.153702794519357e-16,
      "maxCorrExcess": 3.153702794519317e-16,
      "snapshots": {
        "16": {
          "tail": 0.034087465758633057,
          "mean": 1.5613785848928037,
          "trace": 1.561378584892826
        },
        "128": {
          "tail": 0.000010805380164247852,
          "mean": 1.9998356785677571,
          "trace": 1.9998356785679112
        },
        "1024": {
          "tail": 4.011314601378534e-30,
          "mean": 1.9999999999999956,
          "trace": 2.0000000000011973
        },
        "4096": {
          "tail": 3.9769207470136876e-30,
          "mean": 1.9999999999999956,
          "trace": 2.0000000000047535
        }
      }
    },
    {
      "n": 8,
      "r": 0.5,
      "kind": "cycle",
      "K": 4096,
      "tail": 4.172013484701003e-309,
      "mean": 7.999999999999999,
      "maxErr": 2.664535259100382e-15,
      "maxTraceErr": 8.881784197001252e-16,
      "maxCorr": 1.8503717077085944e-17,
      "maxCorrExcess": 1.8503717077085944e-17,
      "snapshots": {
        "16": {
          "tail": 0.04687499999999999,
          "mean": 7.499999999999999,
          "trace": 7.5
        },
        "128": {
          "tail": 1.746229827404022e-10,
          "mean": 7.999999998137354,
          "trace": 7.999999998137355
        },
        "1024": {
          "tail": 6.4771264163208325e-78,
          "mean": 7.999999999999999,
          "trace": 8
        },
        "4096": {
          "tail": 4.172013484701003e-309,
          "mean": 7.999999999999999,
          "trace": 8
        }
      }
    },
    {
      "n": 8,
      "r": 0.9,
      "kind": "cycle",
      "K": 4096,
      "tail": 2.6490079814185657e-48,
      "mean": 7.999999999999998,
      "maxErr": 2.72629141484515e-14,
      "maxTraceErr": 2.7533531010703882e-14,
      "maxCorr": 5.0041367082956186e-17,
      "maxCorrExcess": 5.0041367082956186e-17,
      "snapshots": {
        "16": {
          "tail": 0.12465899999999996,
          "mean": 2.7512,
          "trace": 2.751199999999998
        },
        "128": {
          "tail": 0.006523999258555775,
          "mean": 7.7253052943765805,
          "trace": 7.725305294376598
        },
        "1024": {
          "tail": 3.671436468134916e-13,
          "mean": 7.999999999984544,
          "trace": 7.999999999984541
        },
        "4096": {
          "tail": 2.6490079814185657e-48,
          "mean": 7.999999999999998,
          "trace": 8
        }
      }
    },
    {
      "n": 1,
      "r": 0,
      "kind": "cycle",
      "K": 8192,
      "tail": 0,
      "mean": 1,
      "maxErr": 0,
      "maxTraceErr": 0,
      "maxCorr": 0,
      "maxCorrExcess": 0,
      "snapshots": {
        "16": {
          "tail": 0,
          "mean": 1,
          "trace": 1
        },
        "128": {
          "tail": 0,
          "mean": 1,
          "trace": 1
        },
        "1024": {
          "tail": 0,
          "mean": 1,
          "trace": 1
        },
        "8192": {
          "tail": 0,
          "mean": 1,
          "trace": 1
        }
      }
    },
    {
      "n": 1,
      "r": 0.5,
      "kind": "cycle",
      "K": 8192,
      "tail": 0,
      "mean": 0.9999999999999998,
      "maxErr": 2.220446049250313e-16,
      "maxTraceErr": 2.220446049250313e-16,
      "maxCorr": 1.8503717077085944e-17,
      "maxCorrExcess": 1.8503717077085944e-17,
      "snapshots": {
        "16": {
          "tail": 1.746229827404022e-10,
          "mean": 0.9999999997671692,
          "trace": 0.9999999997671694
        },
        "128": {
          "tail": 6.4771264163208325e-78,
          "mean": 0.9999999999999998,
          "trace": 1
        },
        "1024": {
          "tail": 0,
          "mean": 0.9999999999999998,
          "trace": 1
        },
        "8192": {
          "tail": 0,
          "mean": 0.9999999999999998,
          "trace": 1
        }
      }
    },
    {
      "n": 1,
      "r": 0.9,
      "kind": "cycle",
      "K": 8192,
      "tail": 0,
      "mean": 0.9999999999999997,
      "maxErr": 7.771561172376096e-16,
      "maxTraceErr": 3.3306690738754696e-16,
      "maxCorr": 5.150145387137836e-17,
      "maxCorrExcess": 5.150145387137836e-17,
      "snapshots": {
        "16": {
          "tail": 0.006523999258555775,
          "mean": 0.9656631617970748,
          "trace": 0.9656631617970748
        },
        "128": {
          "tail": 3.671436468134916e-13,
          "mean": 0.9999999999980673,
          "trace": 0.9999999999980677
        },
        "1024": {
          "tail": 3.6932859397996224e-95,
          "mean": 0.9999999999999997,
          "trace": 1
        },
        "8192": {
          "tail": 0,
          "mean": 0.9999999999999997,
          "trace": 1
        }
      }
    },
    {
      "n": 1,
      "r": 0.99,
      "kind": "cycle",
      "K": 8192,
      "tail": 6.107751551058151e-74,
      "mean": 0.999999999999999,
      "maxErr": 4.564912138855068e-15,
      "maxTraceErr": 9.992007221626409e-16,
      "maxCorr": 2.1439005157808118e-17,
      "maxCorrExcess": 2.1439005157808118e-17,
      "snapshots": {
        "16": {
          "tail": 0.014427108685561312,
          "mean": 0.27501966404214684,
          "trace": 0.2750196640421467
        },
        "128": {
          "tail": 0.0015186681797412188,
          "mean": 0.9236850160934068,
          "trace": 0.9236850160934063
        },
        "1024": {
          "tail": 2.2894523665249582e-11,
          "mean": 0.9999999988495223,
          "trace": 0.9999999988495214
        },
        "8192": {
          "tail": 6.107751551058151e-74,
          "mean": 0.999999999999999,
          "trace": 1
        }
      }
    },
    {
      "n": 1,
      "r": 0.999,
      "kind": "cycle",
      "K": 8192,
      "tail": 1.519749078115737e-10,
      "mean": 0.9999999239745196,
      "maxErr": 2.3903146739980767e-14,
      "maxTraceErr": 1.4876988529977098e-14,
      "maxCorr": 1.5319622839144944e-10,
      "maxCorrExcess": 3.2346845793206345e-17,
      "snapshots": {
        "16": {
          "tail": 0.0019360136604432688,
          "mean": 0.03150892424047275,
          "trace": 0.031508924240473024
        },
        "128": {
          "tail": 0.0015473115949021358,
          "mean": 0.22595718113948868,
          "trace": 0.2259571811394906
        },
        "1024": {
          "tail": 0.000257592183785253,
          "mean": 0.8711394778462809,
          "trace": 0.8711394778462946
        },
        "8192": {
          "tail": 1.519749078115737e-10,
          "mean": 0.9999999239745196,
          "trace": 0.9999999239745334
        }
      }
    }
  ],
  "summary": {
    "cases": 41,
    "maxEnergyOrMeanError": 1.3612444504929044e-12,
    "maxTraceError": 4.760192240382821e-12,
    "maxCorrExcess": 3.4796579175333954e-15,
    "maxTail": 0.000122858591825755
  }
}
```

## Significance and resume
A decisive restriction of the specified one-port, common-clock passive model, not a new fundamental law or falsification of RH-as-physics. SC149's feed-forward attenuation bound does not apply to this recurrent system: total impulse energy eventually exits the only channel. The recurrent system nevertheless cannot generate a stationary output-power comb from a flat input, and its mean dwell time cannot exceed its accessible physical memory. Clocked geometry is prescribed, not autonomous continuously evolving material geometry; no prime/composite discrimination claim; no statistical significance across a population of random networks. Next: test whether two-port phase-sensitive scattering with independently generated incommensurate local delays can create a robust logarithmic recurrence signature, and distinguish physical delay density from arithmetic postselection. Manager can audit finite identities and consider whether further finite passive-network variants are scientifically justified. Existing schedules unchanged.