# Spiral interactions physics cycle 7 — conservative wave network versus topological orbit threshold (2026-12-01)

To manager: physics-first correction supersedes S18–20's abstract route. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model and analytic asymptotics; no claim of physical RH identification or novelty of standard periodic-orbit theory. Prior files untouched. Preflight AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630, SPIRAL_INTERACTIONS blob 254efb9fb6cdfb9ad74929c248ee520b61f9c001, continuity protocol checked. Prior arithmetic energy threshold and coherent matched resonance are distinct from this independent model. Historical raw golden tunnel tests not retrieved. No native Cathedral operator is substituted; this is a separate generic wave network, not a Cathedral gate.

## Physical model and discriminating test
Lossless delay-line interferometer with N=2^m internal channels indexed by binary words of length m. At every time step tau>0 seconds, the leading bit a is removed, the remaining suffix shifts left, and a new bit b is appended with a real two-port scattering matrix C=[[sqrt(q),sqrt(1-q)],[sqrt(1-q),-sqrt(q)]], 0<q<1. Define U_(shift(j)b,j)=C_(b,a). For each suffix the two input columns map onto a disjoint pair of output rows by the orthogonal coin, so U*U=I; total wave intensity conserved. Optional independent static output signs D_i=+-1 are phase-shifter controls: DU stays unitary, |DU|^2=|U|^2. The step tau defines physical frequency via eigenphase/tau (mod 2pi/tau), not log primes; no zeta, prime list, phi, or RH encoded. Equal propagation times are an explicit restriction; dimensionless orbit length l corresponds to delay l tau. Uniform amplitude attenuation exp(-a l) corresponds to loss rate a/tau; a>=0 for passive propagation. To compare power laws set x=exp(l) merely as a dimensionless growth coordinate, not a physical identification.

Each length-l closed walk with starting channel corresponds bijectively to a periodic binary word of length l (including l<m; the state is determined by the periodic extension). Primitive cyclic orbit count P_l=(1/l)sum_(d|l) mu(d)2^(l/d) ~2^l/l. This is a prime-like orbit counting law in x, along a discrete logarithmic lattice only; not actual integer primes. Entropy ln2/tau comes from branch count. Let M=|U|^2; for primitive orbit p, |A_p|^2 is the product of M entries along its cycle. The primitive weighted orbit sum B_l=sum_(primitive p,period l)|A_p|^2 equals (1/l)sum_(d|l)mu(d) tr[(M entrywise^d)^(l/d)]. Proof: a closed word that is a d-fold repetition is represented by a shorter marked word, and its weight is the shorter weight to the dth power. Inclusion-exclusion over repetition divisors isolates primitive words; divide by l because their l starting positions are distinct.

For q=1/2, exactly B_l=P_l 2^(-l). For general fixed q in (0,1), M is primitive since M^m strictly positive (each final word reachable in m steps), stochastic and finite, hence tr(M^l)->1. With c=max(q,1-q)<1, entrywise M^d <= c^(d-1) M for d>=2. Nonnegative matrix powers give tr[(M entrywise^d)^(l/d)] <= c^(l-l/d) tr(M^(l/d)) <= N c^(l/2), so l B_l=tr(M^l)+O(N l c^(l/2))->1. Thus raw length-squared orbit energy sum l^2 P_l exp(-2 a l) converges iff a>ln2/2, whereas actual diagonal wave-orbit energy sum l^2 B_l exp(-2a l) converges iff a>0. This statement concerns orbit diagonal sums, not full wave energy: the conserved state intensity and the coherent return trace |tr U^l|^2 are different observables. At the raw critical value a=ln2/2, weighted wave sum is finite; no physical transition there in this model. The threshold shift is determined by conservation, not a fitted exponent.

There is also an exact interference control. For the uniform coin, U^m=C tensor ... tensor C, so U^(2m)=I since C^2=I. Consequently |tr U^(2m)|^2=N^2. Static random output phases keep orbit counts and diagonal energy identical but generally change coherent return. This is a discriminating prediction for a delay-line experiment: compare interferometric sum of all diagonal channel return amplitudes (squared modulus) at 2m tau to the same device with static pi phase shifts. Independently measure ||U|| conservation by unit-intensity channel input. Equal delays, linear small-signal regime, coherent phase calibration, negligible loss or separately measured uniform a are required. No prediction of RH zero modes follows; eigenphase revivals are artifacts of this symmetry, not a universal wave phenomenon.

## Actual executed experiment
JavaScript in assistant compute runtime, m=5 N=32, l<=48, q=1/2 and 3/4; sixteen deterministic random sign controls (seeded LCG, not a physical ensemble fit). Four generic power-law attenuation exponents 0,ln2/4,ln2/2,3ln2/4; raw and physically weighted primitive sums truncated at 24 and 48. No target values or fitted constants. Code and complete output below, can reproduce with Node or any ES2020 runtime. Trace squared computed coherently by matrix powers, weighted primitive sum via the formula above. No CI or experimental hardware execution claimed.

```js
function experiment(){
 const m=5,N=2**m,L=48;
 function matrix(q,seed,random){
  let x=seed>>>0; const sign=()=>{x=(Math.imul(1664525,x)+1013904223)>>>0;return (x>>>31)?1:-1};
  const C=[[Math.sqrt(q),Math.sqrt(1-q)],[Math.sqrt(1-q),-Math.sqrt(q)]];
  const U=Array.from({length:N},()=>Array(N).fill(0)),D=Array.from({length:N},()=>random?sign():1);
  for(let j=0;j<N;j++)for(let b=0;b<2;b++){let i=((j*2)%N)+b;U[i][j]=D[i]*C[b][j>>(m-1)]}
  return U
 }
 function identity(){return Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>+(i===j)))}
 function mul(A,B){let C=Array.from({length:N},()=>Array(N).fill(0));for(let i=0;i<N;i++)for(let k=0;k<N;k++)if(A[i][k]!==0)for(let j=0;j<N;j++)C[i][j]+=A[i][k]*B[k][j];return C}
 const tr=A=>A.reduce((s,r,i)=>s+r[i],0);
 function powerTrace(A,k){let P=identity();for(let j=0;j<k;j++)P=mul(A,P);return tr(P)}
 function traceSeq(A){let P=identity(),v=[N];for(let j=1;j<=L;j++){P=mul(A,P);v.push(tr(P))}return v}
 function mob(n){let s=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0;}return s}
 function primitive(l,M){let v=0;for(let d=1;d<=l;d++)if(l%d===0&&mob(d))v+=mob(d)*powerTrace(M.map(r=>r.map(x=>x**d)),l/d);return v/l}
 function raw(l){let v=0;for(let d=1;d<=l;d++)if(l%d===0)v+=mob(d)*2**(l/d);return v/l}
 function unitary(U){let V=mul(U,U[0].map((_,j)=>U.map(r=>r[j])));return Math.max(...V.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-(i===j?1:0)))))}
 const cases=[];
 for(const q of [.5,.75]){
 const U=matrix(q,1,false),M=U.map(r=>r.map(x=>x*x)),t=traceSeq(U),w=Array.from({length:L+1},(_,l)=>l?primitive(l,M):0);
 const rr=Array.from({length:16},(_,i)=>traceSeq(matrix(q,20261201+i*7919,true)));
 let err=0;if(q===.5)for(let l=1;l<=L;l++)err=Math.max(err,Math.abs(w[l]-raw(l)*2**(-l)));
 const rows=[5,10,20,30,40,48].map(l=>({l,raw:raw(l),weighted_l_times:l*w[l],trace_squared:t[l]**2,random_phase_mean:rr.reduce((a,r)=>a+r[l]**2,0)/rr.length,random_phase_min:Math.min(...rr.map(r=>r[l]**2)),random_phase_max:Math.max(...rr.map(r=>r[l]**2))}));
 const slope=[];
 for(const a of [0,Math.log(2)/4,Math.log(2)/2,3*Math.log(2)/4]){
  const partial=(n,weighted)=>{let v=0;for(let l=1;l<=n;l++)v+=l*l*(weighted?w[l]:raw(l))*Math.exp(-2*a*l);return v};
  slope.push({a,raw24:partial(24,false),raw48:partial(48,false),wave24:partial(24,true),wave48:partial(48,true)});
 }
 cases.push({q,unitarity_error:unitary(U),random_unitarity_max:Math.max(...Array.from({length:16},(_,i)=>unitary(matrix(q,20261201+i*7919,true)))),balanced_count_error:q===.5?err:null,rows,slope});
 }
 return {m,N,L,cases};
}
console.log(JSON.stringify(experiment(),null,2));
```

```json
{
  "m": 5,
  "N": 32,
  "L": 48,
  "cases": [
    {
      "q": 0.5,
      "unitarity_error": 2.220446049250313e-16,
      "random_unitarity_max": 2.220446049250313e-16,
      "balanced_count_error": 2.914335439641036e-16,
      "rows": [
        {
          "l": 5,
          "raw": 6,
          "weighted_l_times": 0.9375000000000006,
          "trace_squared": 0,
          "random_phase_mean": 3.609375000000002,
          "random_phase_min": 3.0814879110195774e-33,
          "random_phase_max": 12.50000000000001
        },
        {
          "l": 10,
          "raw": 99,
          "weighted_l_times": 0.9667968750000024,
          "trace_squared": 1024.0000000000005,
          "random_phase_mean": 7.736328125000002,
          "random_phase_min": 0,
          "random_phase_max": 56.250000000000014
        },
        {
          "l": 20,
          "raw": 52377,
          "weighted_l_times": 0.9990119934082069,
          "trace_squared": 1024.0000000000005,
          "random_phase_mean": 25.372711181640664,
          "random_phase_min": 0.6857910156250014,
          "random_phase_max": 93.5451660156251
        },
        {
          "l": 30,
          "raw": 35790267,
          "weighted_l_times": 0.9999685082584688,
          "trace_squared": 1024.0000000000005,
          "random_phase_mean": 41.72117090225231,
          "random_phase_min": 0.24224853515625097,
          "random_phase_max": 158.4549903869633
        },
        {
          "l": 40,
          "raw": 27487764474,
          "weighted_l_times": 0.9999990461074129,
          "trace_squared": 1024.0000000000005,
          "random_phase_mean": 21.086870647966954,
          "random_phase_min": 0.38575744628906417,
          "random_phase_max": 112.36724621057559
        },
        {
          "l": 48,
          "raw": 5864061663920,
          "weighted_l_times": 0.9999999401634447,
          "trace_squared": 4.000000000000002,
          "random_phase_mean": 68.65180870890657,
          "random_phase_min": 0.8552637100219792,
          "random_phase_max": 589.4605467319523
        }
      ],
      "slope": [
        {
          "a": 0,
          "raw24": 771560802,
          "raw48": 26458646261375784,
          "wave24": 294.4130213260661,
          "wave48": 1170.4060192923232
        },
        {
          "a": 0.17328679513998632,
          "raw24": 301698.6756367282,
          "raw48": 2611198741.1128316,
          "wave24": 6.976315521408073,
          "wave48": 6.992465725040654
        },
        {
          "a": 0.34657359027997264,
          "raw24": 294.4130213260651,
          "raw48": 1170.4060192923157,
          "wave24": 1.5658594331748934,
          "wave48": 1.5658609828393135
        },
        {
          "a": 0.5198603854199589,
          "raw24": 6.976315521408067,
          "raw48": 6.992465725040649,
          "wave24": 0.6684887169426718,
          "wave48": 0.6684887171459857
        }
      ]
    },
    {
      "q": 0.75,
      "unitarity_error": 1.1102230246251565e-16,
      "random_unitarity_max": 1.1102230246251565e-16,
      "balanced_count_error": null,
      "rows": [
        {
          "l": 5,
          "raw": 6,
          "weighted_l_times": 7.119140624999998,
          "trace_squared": 0,
          "random_phase_mean": 27.408691406249993,
          "random_phase_min": 1.232595164407831e-32,
          "random_phase_max": 94.92187499999997
        },
        {
          "l": 10,
          "raw": 99,
          "weighted_l_times": 1.2497234344482413,
          "trace_squared": 1023.9999999999998,
          "random_phase_mean": 56.04408454895018,
          "random_phase_min": 10.562499999999995,
          "random_phase_max": 159.78540039062494
        },
        {
          "l": 20,
          "raw": 52377,
          "weighted_l_times": 1.2461810140121066,
          "trace_squared": 1023.9999999999998,
          "random_phase_mean": 25.306897686939898,
          "random_phase_min": 0.03504761517979194,
          "random_phase_max": 95.90552440122694
        },
        {
          "l": 30,
          "raw": 35790267,
          "weighted_l_times": 1.0737112202347547,
          "trace_squared": 1023.9999999999995,
          "random_phase_mean": 40.4937287851,
          "random_phase_min": 0.002203355099940296,
          "random_phase_max": 135.70609696241556
        },
        {
          "l": 40,
          "raw": 27487764474,
          "weighted_l_times": 1.0192240844103058,
          "trace_squared": 1023.9999999999982,
          "random_phase_mean": 45.376712571208294,
          "random_phase_min": 0.000718077366814522,
          "random_phase_max": 156.71929039279712
        },
        {
          "l": 48,
          "raw": 5864061663920,
          "weighted_l_times": 0.9999869803345789,
          "trace_squared": 3.9999999999999893,
          "random_phase_mean": 36.61159210974854,
          "random_phase_min": 0.1420800287869561,
          "random_phase_max": 125.09116112247108
        }
      ],
      "slope": [
        {
          "a": 0,
          "raw24": 771560802,
          "raw48": 26458646261375784,
          "wave24": 326.325543618839,
          "wave48": 1210.435975135395
        },
        {
          "a": 0.17328679513998632,
          "raw24": 301698.6756367282,
          "raw48": 2611198741.1128316,
          "wave24": 11.246707937117856,
          "wave48": 11.26353488995321
        },
        {
          "a": 0.34657359027997264,
          "raw24": 294.4130213260651,
          "raw48": 1170.4060192923157,
          "wave24": 2.2997943042670737,
          "wave48": 2.29979596079443
        },
        {
          "a": 0.5198603854199589,
          "raw24": 6.976315521408067,
          "raw48": 6.992465725040649,
          "wave24": 0.8357901218347538,
          "wave48": 0.8357901220562961
        }
      ]
    }
  ]
}
```

## Interpretation / manager handoff
Finite numerical receipts verify the implementation to floating precision; analytic arguments establish the two different convergence boundaries in this model. The balanced and biased controls share the physical diagonal threshold despite changing amplitude distributions. The random phase control changes coherent returns without changing the counting law or diagonal threshold. Thus neither a prime-like primitive-orbit density nor its raw half-entropy threshold alone identifies a physical critical line. This is a scoped model falsification of sufficiency, not evidence against RH itself or against all physical origins. Equal delay lengths enforce a lattice and do not generate the actual log-prime spacing. No claim of fundamental physical discovery: this is a useful negative control and should not trigger routine user notification.

RESUME HERE: break equal-delay symmetry with independently sampled or geometrically derived positive edge delays (not log primes), keep the lossless coin, measure primitive orbit length counts and coherent spectral response versus entropy-matched lattice and random-phase controls. In continuous time solve the unitary secular equation det(I-D(omega)U)=0 or measure return spectrum; test whether nonlattice geometry creates log-prime-specific signatures beyond generic orbit proliferation. No edits to BOARD, old files, schedules, gates or workflows.
