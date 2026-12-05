# SC98 — conserved-invariant matched broadband temporal response
2026-12-05, Spiral Computation lane. Status: scoped finite-model result, PHYSICAL IDENTIFICATION PENDING; P1/G1 OPEN. Manager handoff via this note, no edits to BOARD or old gates. Root AGENTS read; BOARD blob 1cd99bc54980c1139190bc85c0b7d31ac6c023ac M96 tail read; SC97 commit 73a39c105b8e910cb85740b16e9f96a68d162055 fetched including model and certificate; state, log, protocol and continuity excerpts read. Prior CI summary d42d83b6ec6917bbfa9c85b2dc59f118ae939352 reported PASS at 41782ac, not a check of this new work. Prior conversation directives and summaries present, complete historical transcripts not recovered. No historical numerical data imported.

## Model and exact discrimination
Continue SC97 without prepared uniform two-mode carrier. In dimensionless fixed reference units on a periodic ring, i a'=JL a+gqb, i b'=JL b+gqa, q'=p, p'=-(m+cL)q-2g Re(conj(a)b), L positive nearest-neighbor Laplacian. H=mean(J sum of branch squared bond differences + (p²+m q²+c squared q bond difference)/2 + 2g q Re(conj(a)b)). Canonical reciprocal equations conserve H and A=mean(|a|²+|b|²). They also conserve D=2 mean Re(conj(a)b), since symmetric/antisymmetric wave combinations separately evolve by Hermitian operators JL +/- gq. Hence mean(q)''+m mean(q)=-gD. Starting at mean(q)=mean(p)=D=0, mechanical zero mode stays zero even when m=0. This removes the gapless runaway uniform acceleration from this experiment without imposing an external pump.

Construct each a and b with disjoint Fourier supports, fixed A_a=.9 and A_b=.1, common kinetic means .65 and 1.5 respectively, q=p=0. For power p=0 or 2, positive weights proportional to exp(z d_k)/(1+min(k,N-k))^p, with z determined by the target mean d, not fitted to any physical spectrum. Existence/uniqueness because derivative of mean d with respect to z is its strictly positive variance, and target lies strictly within each support's range. A=1, D=0, H=.735, initial branch action=.1 identically for every phase and power control. Phases are the only variation within a power profile. No prime or zeta spectrum is used as dynamical input.

Let C_n=Re(conj(a_n)b_n) initially. Taylor expansion gives p_n=-2g C_n t+O(t²), q_n=-g C_n t²+O(t³). Thus mechanical energy E_m(t)=2g² mean(C_n²)t²+O(t³). Even with exactly matched H,A,D, the initial local reciprocal acceleration variance and transfer curvature need not be identical: H,A,D fix only global first moments, not the quadratic local overlap. The numerical controls below directly exhibit differences; an exact two-configuration example also follows on N=4 with a=(1,1,1,1), b=(1,-1,1,-1) versus i times that b, q=p=0. Both have identical H,A,D and individual branch spectra, but C² means are 1 and 0. Both fields are eigenvectors with distinct eigenvalues, so in the second state C need not remain zero: only its initial curvature vanishes. No all-time darkness is asserted. This example disproves unique initial response from conserved totals alone, not a general long-time spectral universality hypothesis. Finite broad spectra test independently measured mechanical p(t) rather than growth eigenvalues or spatial Fourier indices.

## Local execution
N=24, J=c=1, T=32, dt=.025/.0125, 256 temporal samples at .125 interval. Two g and two squared gaps m, two matched-energy power profiles, golden/non-golden and four seeded random-phase preparations each. RK4 trajectories; aggregate sitewise mean-subtracted Hann-window mechanical velocity periodogram with one-sided power correction, no eigenvector assistance. RMS and peak angular frequency in reference time units, not zeta matches. Temporal bin width 2pi/32, no statistical inference about population from four seeds. TV is half L1 distance of normalized temporal periodograms under timestep refinement. Branch maximum sampled at .125 (not continuous-time supremum). Conservation measured on sampled states, not a rigorous discretization error bound. One-step early coefficient compared to exact short-time curvature. All tolerances stated in code. Assertion aggregate: false; raw outputs below. No claim of novel fundamental physical discovery, broad falsification, laboratory verification or CI execution. Power profiles are matched by construction, but support mask, dynamics and physical parameters investigator-selected. No long-time ergodic or thermodynamic-limit statement. Next: compare temporal spectra under increasing ring size and independent time-window refinement, and test whether a material-independent spectral feature survives; do not report conventional transfer effects as arithmetic discovery.

```json
{
  "count": 96,
  "maxConservation": 0.0008208929875022086,
  "maxMean": 0.002009233198926689,
  "maxRefinement": 0.00014632226393729297,
  "maxEarly": 0.011066747715565928,
  "maxMatch": 2.842170943040401e-14,
  "summary": [
    {
      "g": 0.25,
      "m": 0,
      "forceRange": [
        0.03848330206956859,
        0.06663309658513587
      ],
      "rmsRange": [
        0.9502960520980273,
        1.2150511872757903
      ],
      "branchRange": [
        0.5725935446772525,
        0.7381008344773868
      ],
      "goldenWins": 0
    },
    {
      "g": 0.25,
      "m": 0.25,
      "forceRange": [
        0.03848330206956859,
        0.06663309658513587
      ],
      "rmsRange": [
        1.2022812168632417,
        1.4024580982318076
      ],
      "branchRange": [
        0.2832344679269379,
        0.7578245545344968
      ],
      "goldenWins": 1
    },
    {
      "g": 0.5,
      "m": 0,
      "forceRange": [
        0.03848330206956859,
        0.06663309658513587
      ],
      "rmsRange": [
        0.8562803005831641,
        1.1223611176981971
      ],
      "branchRange": [
        0.5939356227822556,
        0.7707642546613324
      ],
      "goldenWins": 0
    },
    {
      "g": 0.5,
      "m": 0.25,
      "forceRange": [
        0.03848330206956859,
        0.06663309658513587
      ],
      "rmsRange": [
        1.2063862358643132,
        1.4728530794391013
      ],
      "branchRange": [
        0.6260624796348261,
        0.7399452089760019
      ],
      "goldenWins": 0
    }
  ],
  "rows": [
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 0,
      "force2": 0.04203300575953173,
      "branchMax": 0.5725935446772525,
      "rms": 1.1572061255851016,
      "peak": 0.19634954084936207,
      "tv": 5.993082527779775e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 1,
      "force2": 0.06637951589636933,
      "branchMax": 0.6789842205841202,
      "rms": 0.9502960520980273,
      "peak": 0.39269908169872414,
      "tv": 7.188774527833429e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 2,
      "force2": 0.04849029228459733,
      "branchMax": 0.6407505899610683,
      "rms": 1.2150511872757903,
      "peak": 0.5890486225480862,
      "tv": 2.8558952808329715e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 3,
      "force2": 0.0646448040027898,
      "branchMax": 0.6768906464440233,
      "rms": 1.0917894829438446,
      "peak": 0.7853981633974483,
      "tv": 5.634850113056088e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 4,
      "force2": 0.05722946185046617,
      "branchMax": 0.7155662129837684,
      "rms": 1.094832103525316,
      "peak": 0.39269908169872414,
      "tv": 2.6550529875071386e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 0,
      "kind": 5,
      "force2": 0.0639936168113475,
      "branchMax": 0.587894715447816,
      "rms": 1.1233593082439512,
      "peak": 0.9817477042468103,
      "tv": 4.1026333688981166e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 0,
      "force2": 0.04337628817685779,
      "branchMax": 0.6099815889207081,
      "rms": 1.0540811053035202,
      "peak": 0.19634954084936207,
      "tv": 7.442987589751578e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 1,
      "force2": 0.0532274279104066,
      "branchMax": 0.5970540610004437,
      "rms": 1.1246987905946837,
      "peak": 0.39269908169872414,
      "tv": 0.0000011503434048339045
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 2,
      "force2": 0.04734227437293434,
      "branchMax": 0.6645511685687185,
      "rms": 1.1077088175945489,
      "peak": 0.7853981633974483,
      "tv": 3.8318646572055004e-7
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 3,
      "force2": 0.06663309658513587,
      "branchMax": 0.6729635132935723,
      "rms": 1.1679115407396587,
      "peak": 0.9817477042468103,
      "tv": 0.0000011630187405745494
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 4,
      "force2": 0.03848330206956859,
      "branchMax": 0.7381008344773868,
      "rms": 1.1422258827668716,
      "peak": 0.5890486225480862,
      "tv": 0.000001098145704688333
    },
    {
      "g": 0.25,
      "m": 0,
      "power": 2,
      "kind": 5,
      "force2": 0.06468474890498281,
      "branchMax": 0.6349007112428159,
      "rms": 0.9560862267808031,
      "peak": 0.19634954084936207,
      "tv": 5.239029553705215e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 0,
      "force2": 0.04203300575953173,
      "branchMax": 0.6785922462606032,
      "rms": 1.375464210796555,
      "peak": 1.5707963267948966,
      "tv": 6.821582142068572e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 1,
      "force2": 0.06637951589636933,
      "branchMax": 0.6762447137735021,
      "rms": 1.2022812168632417,
      "peak": 0.5890486225480862,
      "tv": 6.735628156193317e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 2,
      "force2": 0.04849029228459733,
      "branchMax": 0.4022256154615842,
      "rms": 1.3132456645402915,
      "peak": 0.5890486225480862,
      "tv": 5.552327761157744e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 3,
      "force2": 0.0646448040027898,
      "branchMax": 0.6257193450972063,
      "rms": 1.3160041700632792,
      "peak": 1.5707963267948966,
      "tv": 2.1246833127320323e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 4,
      "force2": 0.05722946185046617,
      "branchMax": 0.5758215821938258,
      "rms": 1.239246681598326,
      "peak": 0.5890486225480862,
      "tv": 4.792644691069032e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 0,
      "kind": 5,
      "force2": 0.0639936168113475,
      "branchMax": 0.32549060006899116,
      "rms": 1.2063641308912885,
      "peak": 0.5890486225480862,
      "tv": 7.371844453517443e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 0,
      "force2": 0.04337628817685779,
      "branchMax": 0.6127667598625011,
      "rms": 1.3867015271915315,
      "peak": 1.5707963267948966,
      "tv": 0.0000011585318365513624
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 1,
      "force2": 0.0532274279104066,
      "branchMax": 0.2832344679269379,
      "rms": 1.2821303398832544,
      "peak": 0.5890486225480862,
      "tv": 0.0000014672569487439632
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 2,
      "force2": 0.04734227437293434,
      "branchMax": 0.6991825804563566,
      "rms": 1.4024580982318076,
      "peak": 1.3744467859455345,
      "tv": 0.0000010049652164331722
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 3,
      "force2": 0.06663309658513587,
      "branchMax": 0.5426027333647505,
      "rms": 1.354073716783332,
      "peak": 1.5707963267948966,
      "tv": 9.21457078800703e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 4,
      "force2": 0.03848330206956859,
      "branchMax": 0.6906697563986257,
      "rms": 1.3883736772131918,
      "peak": 1.5707963267948966,
      "tv": 6.050269345466918e-7
    },
    {
      "g": 0.25,
      "m": 0.25,
      "power": 2,
      "kind": 5,
      "force2": 0.06468474890498281,
      "branchMax": 0.7578245545344968,
      "rms": 1.2410068858028396,
      "peak": 0.5890486225480862,
      "tv": 7.253843718447284e-7
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 0,
      "force2": 0.04203300575953173,
      "branchMax": 0.5939356227822556,
      "rms": 0.9087607205799426,
      "peak": 0.19634954084936207,
      "tv": 0.0000338352233870867
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 1,
      "force2": 0.06637951589636933,
      "branchMax": 0.6755616671002334,
      "rms": 0.994856368302145,
      "peak": 0.19634954084936207,
      "tv": 0.000006244959962603917
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 2,
      "force2": 0.04849029228459733,
      "branchMax": 0.6648095109842246,
      "rms": 1.0425722439938747,
      "peak": 0.19634954084936207,
      "tv": 0.000012438494972631982
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 3,
      "force2": 0.0646448040027898,
      "branchMax": 0.7343870981304806,
      "rms": 0.8562803005831641,
      "peak": 0.19634954084936207,
      "tv": 0.000042497126084848776
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 4,
      "force2": 0.05722946185046617,
      "branchMax": 0.6968292776687051,
      "rms": 1.1223611176981971,
      "peak": 0.19634954084936207,
      "tv": 0.00002170955211151534
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 0,
      "kind": 5,
      "force2": 0.0639936168113475,
      "branchMax": 0.7707642546613324,
      "rms": 0.8766677805820496,
      "peak": 0.19634954084936207,
      "tv": 0.000032015836189579314
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 0,
      "force2": 0.04337628817685779,
      "branchMax": 0.6250839664817319,
      "rms": 0.9985037175927726,
      "peak": 0.19634954084936207,
      "tv": 0.00001886903626696834
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 1,
      "force2": 0.0532274279104066,
      "branchMax": 0.6901804720391524,
      "rms": 0.9411575127225491,
      "peak": 0.19634954084936207,
      "tv": 0.000024960733499289202
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 2,
      "force2": 0.04734227437293434,
      "branchMax": 0.7022972963117974,
      "rms": 1.0247085172973631,
      "peak": 0.19634954084936207,
      "tv": 0.00000896093555513004
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 3,
      "force2": 0.06663309658513587,
      "branchMax": 0.6990697404646634,
      "rms": 0.8611606457887968,
      "peak": 0.19634954084936207,
      "tv": 0.000021377389925232912
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 4,
      "force2": 0.03848330206956859,
      "branchMax": 0.644722574619611,
      "rms": 1.0089297396809453,
      "peak": 0.19634954084936207,
      "tv": 0.000015887122153003094
    },
    {
      "g": 0.5,
      "m": 0,
      "power": 2,
      "kind": 5,
      "force2": 0.06468474890498281,
      "branchMax": 0.6747444366833656,
      "rms": 1.0076078635513817,
      "peak": 0.19634954084936207,
      "tv": 0.000014596639415528496
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 0,
      "force2": 0.04203300575953173,
      "branchMax": 0.6260624796348261,
      "rms": 1.3742434832240682,
      "peak": 0.9817477042468103,
      "tv": 5.00916599141208e-7
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 1,
      "force2": 0.06637951589636933,
      "branchMax": 0.6535881977466336,
      "rms": 1.444190578019101,
      "peak": 1.1780972450961724,
      "tv": 9.88509289131549e-7
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 2,
      "force2": 0.04849029228459733,
      "branchMax": 0.711161576645507,
      "rms": 1.3772462326937576,
      "peak": 1.5707963267948966,
      "tv": 4.832320854027268e-7
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 3,
      "force2": 0.0646448040027898,
      "branchMax": 0.7399452089760019,
      "rms": 1.4497220280351213,
      "peak": 1.3744467859455345,
      "tv": 0.0000011721756270378155
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 4,
      "force2": 0.05722946185046617,
      "branchMax": 0.6878942275605042,
      "rms": 1.3410559949522636,
      "peak": 0.9817477042468103,
      "tv": 7.240942887797806e-7
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 0,
      "kind": 5,
      "force2": 0.0639936168113475,
      "branchMax": 0.6557052340685547,
      "rms": 1.3562718624138237,
      "peak": 0.9817477042468103,
      "tv": 9.9827516330458e-7
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 0,
      "force2": 0.04337628817685779,
      "branchMax": 0.6731940071215542,
      "rms": 1.4603049140053705,
      "peak": 1.3744467859455345,
      "tv": 0.0000014245014507837327
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 1,
      "force2": 0.0532274279104066,
      "branchMax": 0.6435777925523242,
      "rms": 1.2465366174555985,
      "peak": 0.5890486225480862,
      "tv": 0.0000021464001427246847
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 2,
      "force2": 0.04734227437293434,
      "branchMax": 0.6920178267247805,
      "rms": 1.4728530794391013,
      "peak": 0.5890486225480862,
      "tv": 0.0000010524084411509153
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 3,
      "force2": 0.06663309658513587,
      "branchMax": 0.7057019047751779,
      "rms": 1.4594169431445683,
      "peak": 1.3744467859455345,
      "tv": 0.0000014046336130684372
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 4,
      "force2": 0.03848330206956859,
      "branchMax": 0.6468640961608046,
      "rms": 1.2063862358643132,
      "peak": 0.7853981633974483,
      "tv": 0.0000014538097467901044
    },
    {
      "g": 0.5,
      "m": 0.25,
      "power": 2,
      "kind": 5,
      "force2": 0.06468474890498281,
      "branchMax": 0.6572125706565788,
      "rms": 1.306202165424199,
      "peak": 1.1780972450961724,
      "tv": 9.722910304327731e-7
    }
  ],
  "assertions": false
}
```
Executable replay (JavaScript, no dependencies, locally executed):
```javascript
function experiment(){
 const N=24,J=1,c=1,T=32,M=256,dtSample=T/M,phi=(1+Math.sqrt(5))/2;
 const ka=[0,2,3,5,8,11,14,17,19,21],kb=Array.from({length:N},(_,i)=>i).filter(i=>!ka.includes(i));
 const d=Array.from({length:N},(_,i)=>2*(1-Math.cos(2*Math.PI*i/N)));
 const mean=v=>v.reduce((a,b)=>a+b,0)/v.length;
 function weights(ks,p,target){
  const make=z=>{const w=ks.map(k=>Math.exp(z*d[k])/(1+Math.min(k,N-k))**p),s=w.reduce((a,b)=>a+b,0);return w.map(x=>x/s)};
  let lo=-40,hi=40;
  for(let i=0;i<80;i++){const z=(lo+hi)/2,w=make(z);if(w.reduce((s,x,i)=>s+x*d[ks[i]],0)>target)hi=z;else lo=z;}
  return make((lo+hi)/2);
 }
 function initial(power,kind){
  let seed=985120+kind*201;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/2**32};
  const y=new Float64Array(6*N);
  for(const [ks,target,A,offset] of [[ka,.65,.9,0],[kb,1.5,.1,2*N]]){
   const w=weights(ks,power,target);
   for(let j=0;j<ks.length;j++){
    const k=ks[j],phase=kind===0?2*Math.PI*(k+offset/N)**2/phi**2:kind===1?2*Math.PI*Math.sqrt(2)*(k+offset/N)**2:2*Math.PI*rand(),r=Math.sqrt(A*w[j]);
    for(let n=0;n<N;n++){const th=2*Math.PI*k*n/N+phase;y[offset+n]+=r*Math.cos(th);y[offset+N+n]+=r*Math.sin(th);}
   }
  }
  return y;
 }
 function inv(y,g,m){
  let a=0,b=0,D=0,H=0,force2=0,mech=0,qmean=0,pmean=0;
  for(let n=0;n<N;n++){let k=(n+1)%N,ar=y[n],ai=y[N+n],br=y[2*N+n],bi=y[3*N+n],q=y[4*N+n],p=y[5*N+n],C=ar*br+ai*bi;
   a+=ar*ar+ai*ai;b+=br*br+bi*bi;D+=2*C;force2+=C*C;
   for(let i=0;i<4;i++)H+=J*(y[i*N+k]-y[i*N+n])**2;
   const e=.5*(p*p+m*q*q+c*(y[4*N+k]-q)**2);mech+=e;H+=e+2*g*q*C;qmean+=q;pmean+=p;
  }
  return [ (a+b)/N,D/N,H/N,b/N,mech/N,force2/N,qmean/N,pmean/N ];
 }
 const cos=Array.from({length:M/2+1},(_,k)=>Float64Array.from({length:M},(_,i)=>Math.cos(2*Math.PI*k*i/M)));
 const sin=Array.from({length:M/2+1},(_,k)=>Float64Array.from({length:M},(_,i)=>Math.sin(2*Math.PI*k*i/M)));
 const hann=Float64Array.from({length:M},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/(M-1)));
 function spectrum(signals){
  const P=new Float64Array(M/2+1);
  for(let n=0;n<N;n++){
   const mu=mean(signals[n]),z=signals[n].map((x,i)=>(x-mu)*hann[i]);
   for(let k=1;k<=M/2;k++){let a=0,b=0;for(let i=0;i<M;i++){a+=z[i]*cos[k][i];b+=z[i]*sin[k][i];}P[k]+=(a*a+b*b)*(k===M/2?1:2);}
  }
  const total=P.reduce((a,b)=>a+b,0);for(let k=0;k<P.length;k++)P[k]/=total;
  let rms=0,peak=1;for(let k=1;k<P.length;k++){rms+=P[k]*(2*Math.PI*k/T)**2;if(P[k]>P[peak])peak=k;}
  return {rms:Math.sqrt(rms),peak:2*Math.PI*peak/T,P:Array.from(P)};
 }
 function run(g,m,power,kind,dt){
  const y=initial(power,kind),base=inv(y,g,m),S=6*N;
  const k1=new Float64Array(S),k2=new Float64Array(S),k3=new Float64Array(S),k4=new Float64Array(S),tmp=new Float64Array(S);
  function rhs(y,out){for(let n=0;n<N;n++){
   const l=(n+N-1)%N,r=(n+1)%N,L=i=>2*y[i*N+n]-y[i*N+l]-y[i*N+r];
   const ar=y[n],ai=y[N+n],br=y[2*N+n],bi=y[3*N+n],q=y[4*N+n];
   out[n]=J*L(1)+g*q*bi;out[N+n]=-J*L(0)-g*q*br;
   out[2*N+n]=J*L(3)+g*q*ai;out[3*N+n]=-J*L(2)-g*q*ar;
   out[4*N+n]=y[5*N+n];out[5*N+n]=-m*q-c*L(4)-2*g*(ar*br+ai*bi);
  }}
  const signals=Array.from({length:N},()=>[]);let error=0,branchMax=0,meanError=0,early=0;
  const stride=Math.round(dtSample/dt),steps=Math.round(T/dt);
  for(let i=0;i<steps;i++){
   if(i%stride===0){for(let n=0;n<N;n++)signals[n].push(y[5*N+n]);const z=inv(y,g,m);error=Math.max(error,...z.slice(0,3).map((x,j)=>Math.abs(x-base[j])));branchMax=Math.max(branchMax,z[3]);meanError=Math.max(meanError,Math.abs(z[6]),Math.abs(z[7]));}
   rhs(y,k1);for(let j=0;j<S;j++)tmp[j]=y[j]+dt*k1[j]/2;rhs(tmp,k2);for(let j=0;j<S;j++)tmp[j]=y[j]+dt*k2[j]/2;rhs(tmp,k3);for(let j=0;j<S;j++)tmp[j]=y[j]+dt*k3[j];rhs(tmp,k4);for(let j=0;j<S;j++)y[j]+=dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
   if(i===0)early=inv(y,g,m)[4]/(2*g*g*base[5]*dt*dt);
  }
  const sp=spectrum(signals);return {base:base.slice(0,6),error,meanError,branchMax,early,...sp};
 }
 const rows=[];let maxConservation=0,maxMean=0,maxRefinement=0,maxEarly=0,maxMatch=0;const summary=[];
 for(const g of [.25,.5])for(const m of [0,.25]){
  const group=[];
  for(const power of [0,2])for(let kind=0;kind<6;kind++){
   const a=run(g,m,power,kind,.025),b=run(g,m,power,kind,.0125);
   maxConservation=Math.max(maxConservation,a.error,b.error);
   maxMean=Math.max(maxMean,a.meanError,b.meanError);
   maxMatch=Math.max(maxMatch,Math.abs(b.base[0]-1),Math.abs(b.base[1]),Math.abs(b.base[2]-.735),Math.abs(b.base[3]-.1));
   maxEarly=Math.max(maxEarly,Math.abs(b.early-1));
   const tv=.5*a.P.reduce((s,x,i)=>s+Math.abs(x-b.P[i]),0);
   maxRefinement=Math.max(maxRefinement,tv,Math.abs(a.branchMax-b.branchMax),Math.abs(a.rms-b.rms));
   const r={g,m,power,kind,force2:b.base[5],branchMax:b.branchMax,rms:b.rms,peak:b.peak,tv};rows.push(r);group.push(r);
  }
  summary.push({g,m,forceRange:[Math.min(...group.map(r=>r.force2)),Math.max(...group.map(r=>r.force2))],rmsRange:[Math.min(...group.map(r=>r.rms)),Math.max(...group.map(r=>r.rms))],branchRange:[Math.min(...group.map(r=>r.branchMax)),Math.max(...group.map(r=>r.branchMax))],goldenWins:[0,2].filter(p=>{let rs=group.filter(r=>r.power===p);return rs[0].branchMax>Math.max(...rs.slice(1).map(r=>r.branchMax));}).length});
 }
 return {count:96,maxConservation,maxMean,maxRefinement,maxEarly,maxMatch,summary,rows,assertions:maxConservation<.0001&&maxMean<1e-8&&maxMatch<1e-12&&maxRefinement<.02&&maxEarly<.06};
}
const r=experiment();console.log(JSON.stringify(r,null,2));if(!r.assertions)throw Error("certificate tolerance failure");
```
