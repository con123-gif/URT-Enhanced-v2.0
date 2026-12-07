# SC146 — resolution-induced prime-log false positives in hyperbolic recurrence interferometry
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact tagged-path resolution law; finite numerical certificate locally executed; P1/G1 OPEN. No fundamental physical discovery or RH proof.

## Continuity and scope
Root AGENTS and Cathedral state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board eccfdf13 through M147, main computation b5cf0ec0 and SC145 commit f3951e011729cecb28197f9b74c161f0a811e16c read. Prior conversation retrieval recovered golden shortest modular orbit length 4 log(phi), Lucas near-integer sequence, PA14 direct prime-log obstruction and M16 symbolic packing, M20 and P-I20/P-I21 curvature-preserving twist and trace measurements; these are not new discoveries. Board records PA14 and P-I20 accepted in scoped form. PS95/99 and PS116 also retrieved in summary (not raw certificates). Full prior transcripts, auxiliary notes and native CI not exhaustively recovered. New narrow target is quantitative receiver bandwidth and trace-deformation tolerance for *apparent* integer/prime-power matching, not another integer-trace obstruction or orbit count. No prime amplitudes or zero locations in geometric dynamics. No old native queue, registry, gate, workflow, board or schedule edit.

## Derivation and physical prediction
Take a unit-curvature hyperbolic surface and a tagged closed geodesic represented by a real determinant-one hyperbolic matrix with absolute trace t>2. Its expanding eigenvalue is (t+sqrt(t^2-4))/2; the dimensionless length L=2 log(eigenvalue), since the corresponding conjugated dilation in the upper half-plane is z -> eigenvalue^2 z. This standard trace-length identity is also documented at https://pranav.ksom.res.in/notes/teichmuller/1-04-trace-length (Theorem 2.3). Constant curvature radius R gives physical length R L, travel time R L/v for nondispersive wave speed v. Each integer t>=3 is realized in the modular group by [[1,t-2],[0,1]] [[1,0],[1,1]]. No assertion that this enumeration counts every primitive orbit or distinct physical multiplicities. The trace-3 orbit is the golden example, and trace-4 is a nongolden integer control. For arbitrary real trace one may realize the individual path as a closed geodesic in the cyclic hyperbolic quotient; this control shares local curvature but not necessarily global modular topology.

Set N=exp(L), m=t^2-2. For integer t>=3, N+1/N=m, so m is the nearest integer to N and N=m-1/N. Exact detuning delta=L-log(m)=-log(1+1/N^2), hence m^2 delta -> -1. No integer norm N>1 can satisfy this relation since N+1/N cannot be integer. This last obstruction is prior work. The new receiver calculation uses a unit-amplitude reference delay R log(m)/v, an externally chosen comparison, not a generated arithmetic spectrum. With dimensionless angular frequency x=omega R/v, average relative phase on x in [0,B] is C(B,delta)=(exp(i B delta)-1)/(i B delta), modulus |sin(B delta/2)/(B delta/2)|. For B=m, C->1; for B=m^2, C->sin(1)-i(1-cos(1)), modulus 2 sin(1/2)=0.9588510772, for every integer trace independently of primality, and first null B=2pi/|delta|~2pi m^2. In physical units the angular frequency span required to reach first null is ~2pi (v/R)m^2. This is a tagged-path interferometric prediction assuming calibrated phase, equal amplitude and sufficient dispersionless bandwidth; source carrier phase can be calibrated away. No claim that real apparatus can reach these spans. Coherence can be almost perfect for composite nearest labels and says nothing about exact arithmetic identity. Even t yields m=2 mod 4 and m>2, hence cannot be a prime power. A prime-only selected subset of these matches is postselection, not physical selection.

A trace perturbation u changes length by 2u/sqrt(t^2-4)+O(u^2/t^2) as t grows with u=O(t^-3), so for u=c/t^3, m^2(L(t+u)-log m)->2c-1. Exact zero mismatch occurs at trace t_target=sqrt(m)+1/sqrt(m), shift u0=1/[m(sqrt(t^2+1/m)+t)]~1/(2t^3). Thus an independently controllable geometry can tune the same near-match into an exact match for *any* m of this form, including composites. The required trace precision is O(t^-3); a fixed generic trace perturbation with rounding to its own nearest norm typically yields a gap of order 1/m, not 1/m^2 (not a uniform theorem: exceptional perturbations exist). This resolves the specific apparent golden/prime phase coherence as a resolution and arithmetic-lattice effect rather than a unique physical selector. It does not exclude more complex globally coupled mechanisms.

## Executed experiment and controls
Two JavaScript tool-sandbox runs; first evaluated all trace/phase controls; second repeated and added 20 scaled small-trace perturbations and four exact-target checks. Both passed all assertions. Each run has 2041 integer traces and 2041 seeded noninteger trace controls, one per integer t=8..2048; nearest labels classified by an actual Eratosthenes sieve and prime-power marking. Controls have uniform trace perturbation in [-.5,.5), seed 146; not a measure on moduli space. Individual relative phase responses are integrated analytically, not obtained from a full wave PDE. B=m,m^2 is independently scaled for each pair, not one shared receiver bandwidth. Equal, inverse-label and inverse-square label weightings and phase-scrambled controls are included. The unit magnitude assumption separates phase from source intensity. Trace recurrence t_{k+1}=t_1 t_k-t_{k-1}, t_0=2, used for repeated trace-3 golden and trace-4 non-golden paths (not primitive orbit counts). At t=512..2048 (1537 pairs), 193 integer-trace nearest labels are prime powers versus 117 in one noninteger sample. At B=m^2 with equal weights, coherence all integer .9588510772082, prime subset .9588510772082, scrambled prime .0735303771447, noninteger .0000046387376. Mean individual noninteger response .0000209055820; aggregate cancellation and individual decorrelation are distinguished. Maximum direct low-t log comparison absolute discrepancy 1.401e-15. The stable log1p calculation avoids subtractive cancellation. No inferential p-values; no independent seed sweep, apparatus, full wave PDE, spectral weights, return-time sampling completeness, zeta-mode comparison or independent audit. No novelty claim beyond this project's specific receiver diagnostic. Prior Lucas observation already known; exact trace-3 recurrence gives nearest labels 7,47,322,2207,15127,..., some prime and some composite. No golden specificity in the scaled phase law. This is not an RH proof.

## Reproduction
~~~javascript
function experiment(){
 const M=2048,max=M*M+2*M+10,flag=new Uint8Array(max+1),pp=new Uint8Array(max+1);
 for(let p=2;p<=max;p++)if(!flag[p]){pp[p]=1;for(let k=p*p;k<=max;k+=p)flag[k]=1;for(let k=p*p;k<=max;k*=p)pp[k]=1}
 let seed=146;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 function norm(t){let a=t*t-2;return (a+Math.sqrt(a*a-4))/2}
 function get(t,isInt){let N=norm(t),m=Math.round(N),d=isInt?-Math.log1p(1/(N*N)):Math.log1p((N-m)/m);return {t,N,m,d,prime:!flag[m],pp:!!pp[m],phase:2*Math.PI*rand()}}
 function response(x){if(Math.abs(x)<1e-8)return [1,x/2];return [Math.sin(x)/x,2*Math.sin(x/2)**2/x]}
 function summary(rows,exponent,band,shuffle=false){let R=0,I=0,A=0,W=0;for(const x of rows){let w=(x.m/rows[0].m)**(-exponent),[a,b]=response(x.d*x.m**band);if(shuffle){let c=Math.cos(x.phase),s=Math.sin(x.phase);[a,b]=[a*c-b*s,a*s+b*c]}R+=w*a;I+=w*b;A+=w*Math.hypot(a,b);W+=w}return {n:rows.length,real:R/W,imag:I/W,coherence:Math.hypot(R,I)/W,meanIndividual:A/W}}
 const rows=[],ctrl=[];for(let t=8;t<=M;t++){rows.push(get(t,true));ctrl.push(get(t+rand()-.5,false))}
 const bands=[[8,31],[32,127],[128,511],[512,M]],out=[];
 for(const [lo,hi] of bands){let a=rows.filter(x=>x.t>=lo&&x.t<=hi),b=ctrl.filter(x=>Math.round(x.t)>=lo&&Math.round(x.t)<=hi);let ar=a.filter(x=>x.pp),br=b.filter(x=>x.pp);
 let z={lo,hi,n:a.length,integerPP:ar.length,integerPrime:a.filter(x=>x.prime).length,controlPP:br.length,evenPP:a.filter(x=>x.t%2===0&&x.pp).length,evenPrime:a.filter(x=>x.t%2===0&&x.prime).length,scaledMin:Math.min(...a.map(x=>-x.d*x.m*x.m)),scaledMax:Math.max(...a.map(x=>-x.d*x.m*x.m)),integer:[],control:[],prime:[],controlPrime:[],scrambled:[]};
 for(const k of [1,2])for(const e of [0,1,2]){z.integer.push([k,e,summary(a,e,k)]);z.control.push([k,e,summary(b,e,k)]);if(ar.length){z.prime.push([k,e,summary(ar,e,k)]);z.scrambled.push([k,e,summary(ar,e,k,true)])}if(br.length)z.controlPrime.push([k,e,summary(br,e,k)])}
 if(z.evenPP!==0||z.scaledMin<1||z.scaledMax>1.001||z.integer[3][2].meanIndividual<.95)throw Error(JSON.stringify(z));out.push(z)}
 function recurrence(t0){let prev=2,t=t0,a=[];while(t<=M){let x=get(t,true);a.push({t,m:x.m,pp:x.pp,prime:x.prime,scaled:-x.d*x.m*x.m});[prev,t]=[t,t0*t-prev]}return a}
 let gold=recurrence(3),other=recurrence(4);let err=0;for(let t=8;t<=100;t++){let N=norm(t),exact=-Math.log1p(1/N**2);err=Math.max(err,Math.abs(exact-(Math.log(N)-Math.log(t*t-2))))}if(err>1e-12)throw Error("independent log check");
 function shift(t,u){const a=Math.sqrt(t*t-4),b=Math.sqrt((t+u)*(t+u)-4);return 2*Math.log1p((u+(2*t*u+u*u)/(a+b))/(t+a))}
 let tuning=[];for(const t of [32,128,512,2048]){const N=norm(t),m=t*t-2,d=-Math.log1p(1/N**2),u0=1/(m*(Math.sqrt(t*t+1/m)+t));let exact=(d+shift(t,u0))*m*m;
 let shifts=[-1,-.5,0,.5,1].map(c=>({c,scaled:(d+shift(t,c/t**3))*m*m}));if(Math.abs(exact)>1e-9||shifts.some(x=>Math.abs(x.scaled-(2*x.c-1))>.006))throw Error("tuning");tuning.push({t,m,u0,exact,shifts})}
 return {M,max,seedInitial:146,sourceRows:rows.length,err,gold,other,bands:out,tuning}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "M": 2048,
  "max": 4198410,
  "seedInitial": 146,
  "sourceRows": 2041,
  "err": 1.4008717859461841e-15,
  "gold": [
    {
      "t": 3,
      "m": 7,
      "pp": true,
      "prime": true,
      "scaled": 1.0320795920280763
    },
    {
      "t": 7,
      "m": 47,
      "pp": true,
      "prime": true,
      "scaled": 1.000679724207294
    },
    {
      "t": 18,
      "m": 322,
      "pp": false,
      "prime": false,
      "scaled": 1.0000144673445257
    },
    {
      "t": 47,
      "m": 2207,
      "pp": true,
      "prime": true,
      "scaled": 1.0000003079546675
    },
    {
      "t": 123,
      "m": 15127,
      "pp": false,
      "prime": false,
      "scaled": 1.0000000065551955
    },
    {
      "t": 322,
      "m": 103682,
      "pp": false,
      "prime": false,
      "scaled": 1.0000000001395355
    },
    {
      "t": 843,
      "m": 710647,
      "pp": false,
      "prime": false,
      "scaled": 1.0000000000029703
    }
  ],
  "other": [
    {
      "t": 4,
      "m": 14,
      "pp": false,
      "prime": false,
      "scaled": 1.0077410100625386
    },
    {
      "t": 14,
      "m": 194,
      "pp": false,
      "prime": false,
      "scaled": 1.0000398578109753
    },
    {
      "t": 52,
      "m": 2702,
      "pp": false,
      "prime": false,
      "scaled": 1.0000002054568862
    },
    {
      "t": 194,
      "m": 37634,
      "pp": false,
      "prime": false,
      "scaled": 1.0000000010590842
    },
    {
      "t": 724,
      "m": 524174,
      "pp": false,
      "prime": false,
      "scaled": 1.0000000000054594
    }
  ],
  "bands": [
    {
      "lo": 8,
      "hi": 31,
      "n": 24,
      "integerPP": 7,
      "integerPrime": 7,
      "controlPP": 4,
      "evenPP": 0,
      "evenPrime": 0,
      "scaledMin": 1.0000016310042554,
      "scaledMax": 1.0003904442624554,
      "integer": [
        [
          1,
          0,
          {
            "n": 24,
            "real": 0.9999943949783044,
            "imag": -0.002145523878983313,
            "coherence": 0.9999966966249142,
            "meanIndividual": 0.9999985987370993
          }
        ],
        [
          1,
          1,
          {
            "n": 24,
            "real": 0.9999856016957765,
            "imag": -0.003918263385026817,
            "coherence": 0.9999932781708178,
            "meanIndividual": 0.9999964003996079
          }
        ],
        [
          1,
          2,
          {
            "n": 24,
            "real": 0.9999762899416175,
            "imag": -0.005511584435733761,
            "coherence": 0.9999914789678928,
            "meanIndividual": 0.9999940724400175
          }
        ],
        [
          2,
          0,
          {
            "n": 24,
            "real": 0.8414557925808075,
            "imag": -0.4597169495650961,
            "coherence": 0.9588469766262144,
            "meanIndividual": 0.9588469776113028
          }
        ],
        [
          2,
          1,
          {
            "n": 24,
            "real": 0.8414319588735033,
            "imag": -0.4597471557247203,
            "coherence": 0.9588405438917731,
            "meanIndividual": 0.9588405460784873
          }
        ],
        [
          2,
          2,
          {
            "n": 24,
            "real": 0.8414067199995416,
            "imag": -0.45977914154156696,
            "coherence": 0.9588337329574338,
            "meanIndividual": 0.958833735331936
          }
        ]
      ],
      "control": [
        [
          1,
          0,
          {
            "n": 24,
            "real": 0.9829468785633809,
            "imag": 0.032416816148903974,
            "coherence": 0.9834812738668316,
            "meanIndividual": 0.9957100259918418
          }
        ],
        [
          1,
          1,
          {
            "n": 24,
            "real": 0.9833447402107905,
            "imag": 0.04148518781284979,
            "coherence": 0.9842194363596435,
            "meanIndividual": 0.9958110415604378
          }
        ],
        [
          1,
          2,
          {
            "n": 24,
            "real": 0.983969778371164,
            "imag": 0.07756457015238054,
            "coherence": 0.9870221817622544,
            "meanIndividual": 0.9959701173320397
          }
        ],
        [
          2,
          0,
          {
            "n": 24,
            "real": 0.036759540742156635,
            "imag": -0.04027404707359907,
            "coherence": 0.05452763247437712,
            "meanIndividual": 0.09266702751928367
          }
        ],
        [
          2,
          1,
          {
            "n": 24,
            "real": 0.018722522957169647,
            "imag": -0.049229343575244645,
            "coherence": 0.052669356695627355,
            "meanIndividual": 0.11799506252086345
          }
        ],
        [
          2,
          2,
          {
            "n": 24,
            "real": 0.018333975663869826,
            "imag": -0.05437140484635795,
            "coherence": 0.057379302266670415,
            "meanIndividual": 0.14057932284418245
          }
        ]
      ],
      "prime": [
        [
          1,
          0,
          {
            "n": 7,
            "real": 0.9999944633859903,
            "imag": -0.002197481929158281,
            "coherence": 0.9999968778598579,
            "meanIndividual": 0.9999986158403632
          }
        ],
        [
          1,
          1,
          {
            "n": 7,
            "real": 0.9999871492705983,
            "imag": -0.003779017867763122,
            "coherence": 0.9999942898248881,
            "meanIndividual": 0.9999967873006311
          }
        ],
        [
          1,
          2,
          {
            "n": 7,
            "real": 0.9999803053178647,
            "imag": -0.0051005702708820135,
            "coherence": 0.9999933133979939,
            "meanIndividual": 0.9999950763014198
          }
        ],
        [
          2,
          0,
          {
            "n": 7,
            "real": 0.8414559779498135,
            "imag": -0.4597167150925014,
            "coherence": 0.958847026883286,
            "meanIndividual": 0.9588470276442128
          }
        ],
        [
          2,
          1,
          {
            "n": 7,
            "real": 0.8414361533235785,
            "imag": -0.4597418414462865,
            "coherence": 0.958841676658041,
            "meanIndividual": 0.9588416779916707
          }
        ],
        [
          2,
          2,
          {
            "n": 7,
            "real": 0.8414176030872412,
            "imag": -0.45976535227870347,
            "coherence": 0.9588366711494918,
            "meanIndividual": 0.9588366722240923
          }
        ]
      ],
      "controlPrime": [
        [
          1,
          0,
          {
            "n": 4,
            "real": 0.9777745379356501,
            "imag": -0.02531549198350866,
            "coherence": 0.9781022038466334,
            "meanIndividual": 0.9944027344956075
          }
        ],
        [
          1,
          1,
          {
            "n": 4,
            "real": 0.9820225758583567,
            "imag": -0.05317881736293325,
            "coherence": 0.9834614004177298,
            "meanIndividual": 0.9954725520143584
          }
        ],
        [
          1,
          2,
          {
            "n": 4,
            "real": 0.9855635578729373,
            "imag": -0.04872968272554101,
            "coherence": 0.986767504828617,
            "meanIndividual": 0.9963641763433663
          }
        ],
        [
          2,
          0,
          {
            "n": 4,
            "real": -0.01580152542600615,
            "imag": 0.025458605931509583,
            "coherence": 0.02996379184556944,
            "meanIndividual": 0.05517776127096739
          }
        ],
        [
          2,
          1,
          {
            "n": 4,
            "real": -0.030687187076092585,
            "imag": 0.04833829377593169,
            "coherence": 0.057256389126554084,
            "meanIndividual": 0.08125191147709769
          }
        ],
        [
          2,
          2,
          {
            "n": 4,
            "real": -0.044262477483125805,
            "imag": 0.07043112975427251,
            "coherence": 0.08318480000220826,
            "meanIndividual": 0.10304979938859536
          }
        ]
      ],
      "scrambled": [
        [
          1,
          0,
          {
            "n": 7,
            "real": 0.43574345559500216,
            "imag": -0.2223645724778401,
            "coherence": 0.4892017602044439,
            "meanIndividual": 0.9999986158403632
          }
        ],
        [
          1,
          1,
          {
            "n": 7,
            "real": 0.36965211083904426,
            "imag": -0.10524174041970509,
            "coherence": 0.38434165396731285,
            "meanIndividual": 0.9999967873006311
          }
        ],
        [
          1,
          2,
          {
            "n": 7,
            "real": 0.5206748807514598,
            "imag": 0.12952432188607774,
            "coherence": 0.5365434571454536,
            "meanIndividual": 0.9999950763014196
          }
        ],
        [
          2,
          0,
          {
            "n": 7,
            "real": 0.26500632977127975,
            "imag": -0.38685777462477017,
            "coherence": 0.4689214141052568,
            "meanIndividual": 0.9588470276442128
          }
        ],
        [
          2,
          1,
          {
            "n": 7,
            "real": 0.2631491184907208,
            "imag": -0.2566454750278692,
            "coherence": 0.36757905056562196,
            "meanIndividual": 0.9588416779916706
          }
        ],
        [
          2,
          2,
          {
            "n": 7,
            "real": 0.49802447945893613,
            "imag": -0.1267764532556388,
            "coherence": 0.5139072399182789,
            "meanIndividual": 0.9588366722240922
          }
        ]
      ]
    },
    {
      "lo": 32,
      "hi": 127,
      "n": 96,
      "integerPP": 21,
      "integerPrime": 21,
      "controlPP": 14,
      "evenPP": 0,
      "evenPrime": 0,
      "scaledMin": 1.0000000057674534,
      "scaledMax": 1.0000014361188792,
      "integer": [
        [
          1,
          0,
          {
            "n": 96,
            "real": 0.9999999817286757,
            "imag": -0.000124590111200368,
            "coherence": 0.9999999894900239,
            "meanIndividual": 0.999999995432169
          }
        ],
        [
          1,
          1,
          {
            "n": 96,
            "real": 0.9999999549730727,
            "imag": -0.0002199771550681408,
            "coherence": 0.9999999791680478,
            "meanIndividual": 0.9999999887432682
          }
        ],
        [
          1,
          2,
          {
            "n": 96,
            "real": 0.999999926198732,
            "imag": -0.00030703358600311936,
            "coherence": 0.9999999733335457,
            "meanIndividual": 0.9999999815496823
          }
        ],
        [
          2,
          0,
          {
            "n": 96,
            "real": 0.8414709352831444,
            "imag": -0.45969775691136006,
            "coherence": 0.958851063844446,
            "meanIndividual": 0.9588510638444553
          }
        ],
        [
          2,
          1,
          {
            "n": 96,
            "real": 0.8414708627616038,
            "imag": -0.4596978488424621,
            "coherence": 0.9588510442749412,
            "meanIndividual": 0.958851044274962
          }
        ],
        [
          2,
          2,
          {
            "n": 96,
            "real": 0.8414707847682373,
            "imag": -0.45969794770984806,
            "coherence": 0.9588510232289057,
            "meanIndividual": 0.958851023228931
          }
        ]
      ],
      "control": [
        [
          1,
          0,
          {
            "n": 96,
            "real": 0.9861348522815868,
            "imag": -0.02430355864746955,
            "coherence": 0.9864342906891252,
            "meanIndividual": 0.9965141737710533
          }
        ],
        [
          1,
          1,
          {
            "n": 96,
            "real": 0.98822183234416,
            "imag": -0.015521537779407686,
            "coherence": 0.9883437195918667,
            "meanIndividual": 0.9970395463131974
          }
        ],
        [
          1,
          2,
          {
            "n": 96,
            "real": 0.9903089858388673,
            "imag": -0.012713225386578065,
            "coherence": 0.9903905863511303,
            "meanIndividual": 0.9975648664910666
          }
        ],
        [
          2,
          0,
          {
            "n": 96,
            "real": 0.0008661824408962918,
            "imag": -0.001584406914804867,
            "coherence": 0.0018057179438103104,
            "meanIndividual": 0.008079214212577087
          }
        ],
        [
          2,
          1,
          {
            "n": 96,
            "real": 0.0005018188786595061,
            "imag": -0.007580426363530997,
            "coherence": 0.0075970182334844285,
            "meanIndividual": 0.014093970972744495
          }
        ],
        [
          2,
          2,
          {
            "n": 96,
            "real": 0.0006627505941803384,
            "imag": -0.016299997945838578,
            "coherence": 0.016313465952532226,
            "meanIndividual": 0.02183584432215789
          }
        ]
      ],
      "prime": [
        [
          1,
          0,
          {
            "n": 21,
            "real": 0.9999999747951117,
            "imag": -0.0001472617949828583,
            "coherence": 0.9999999856381303,
            "meanIndividual": 0.9999999936987778
          }
        ],
        [
          1,
          1,
          {
            "n": 21,
            "real": 0.999999942160202,
            "imag": -0.0002567354375299472,
            "coherence": 0.9999999751167458,
            "meanIndividual": 0.9999999855400499
          }
        ],
        [
          1,
          2,
          {
            "n": 21,
            "real": 0.9999999141890639,
            "imag": -0.00033793417393086653,
            "coherence": 0.9999999712888201,
            "meanIndividual": 0.9999999785472654
          }
        ],
        [
          2,
          0,
          {
            "n": 21,
            "real": 0.8414709164895948,
            "imag": -0.459697780734787,
            "coherence": 0.9588510587731168,
            "meanIndividual": 0.9588510587731314
          }
        ],
        [
          2,
          1,
          {
            "n": 21,
            "real": 0.8414708280320901,
            "imag": -0.45969789286692686,
            "coherence": 0.9588510349033911,
            "meanIndividual": 0.9588510349034158
          }
        ],
        [
          2,
          2,
          {
            "n": 21,
            "real": 0.8414707522158213,
            "imag": -0.4596979889745392,
            "coherence": 0.9588510144448386,
            "meanIndividual": 0.9588510144448605
          }
        ]
      ],
      "controlPrime": [
        [
          1,
          0,
          {
            "n": 14,
            "real": 0.9869960988258102,
            "imag": -0.0391404337650445,
            "coherence": 0.9877718727786716,
            "meanIndividual": 0.9967314226983369
          }
        ],
        [
          1,
          1,
          {
            "n": 14,
            "real": 0.9880730506509176,
            "imag": -0.03070438440945924,
            "coherence": 0.9885500051310377,
            "meanIndividual": 0.997002913645757
          }
        ],
        [
          1,
          2,
          {
            "n": 14,
            "real": 0.9893724643479208,
            "imag": -0.035512860805600614,
            "coherence": 0.9900096143434547,
            "meanIndividual": 0.9973297297288405
          }
        ],
        [
          2,
          0,
          {
            "n": 14,
            "real": -0.002096809963751047,
            "imag": 0.002326544196006749,
            "coherence": 0.0031319993486682526,
            "meanIndividual": 0.004525612175989413
          }
        ],
        [
          2,
          1,
          {
            "n": 14,
            "real": -0.002899824711124174,
            "imag": 0.0015464743560705861,
            "coherence": 0.0032864215020642637,
            "meanIndividual": 0.00509203750182439
          }
        ],
        [
          2,
          2,
          {
            "n": 14,
            "real": -0.003657025383903117,
            "imag": 0.00013498756859933644,
            "coherence": 0.003659515856255865,
            "meanIndividual": 0.005333957315934605
          }
        ]
      ],
      "scrambled": [
        [
          1,
          0,
          {
            "n": 21,
            "real": 0.03060951399392554,
            "imag": -0.11996880332075945,
            "coherence": 0.1238121808109339,
            "meanIndividual": 0.9999999936987778
          }
        ],
        [
          1,
          1,
          {
            "n": 21,
            "real": -0.024984439334718375,
            "imag": 0.02342065226430899,
            "coherence": 0.034245425407722775,
            "meanIndividual": 0.9999999855400498
          }
        ],
        [
          1,
          2,
          {
            "n": 21,
            "real": -0.02971737364989104,
            "imag": 0.09471968325382818,
            "coherence": 0.0992720539343917,
            "meanIndividual": 0.9999999785472654
          }
        ],
        [
          2,
          0,
          {
            "n": 21,
            "real": -0.029396947924063454,
            "imag": -0.11502290564996014,
            "coherence": 0.11872004620707376,
            "meanIndividual": 0.9588510587731314
          }
        ],
        [
          2,
          1,
          {
            "n": 21,
            "real": -0.010281206762248819,
            "imag": 0.031197838721058333,
            "coherence": 0.03284826256217027,
            "meanIndividual": 0.9588510349034158
          }
        ],
        [
          2,
          2,
          {
            "n": 21,
            "real": 0.018504055942582805,
            "imag": 0.09336707942169632,
            "coherence": 0.09518304263924107,
            "meanIndividual": 0.9588510144448605
          }
        ]
      ]
    },
    {
      "lo": 128,
      "hi": 511,
      "n": 384,
      "integerPP": 64,
      "integerPrime": 64,
      "controlPP": 42,
      "evenPP": 0,
      "evenPrime": 0,
      "scaledMin": 1.0000000000219995,
      "scaledMax": 1.0000000055893,
      "integer": [
        [
          1,
          0,
          {
            "n": 384,
            "real": 0.9999999999312713,
            "imag": -0.000007667161648761594,
            "coherence": 0.9999999999606639,
            "meanIndividual": 0.9999999999828181
          }
        ],
        [
          1,
          1,
          {
            "n": 384,
            "real": 0.9999999998321221,
            "imag": -0.00001344605575231541,
            "coherence": 0.9999999999225203,
            "meanIndividual": 0.9999999999580297
          }
        ],
        [
          1,
          2,
          {
            "n": 384,
            "real": 0.9999999997254396,
            "imag": -0.00001872799896533173,
            "coherence": 0.9999999999008085,
            "meanIndividual": 0.99999999993136
          }
        ],
        [
          2,
          0,
          {
            "n": 384,
            "real": 0.8414709846216053,
            "imag": -0.4596976943680095,
            "coherence": 0.958851077158136,
            "meanIndividual": 0.958851077158137
          }
        ],
        [
          2,
          1,
          {
            "n": 384,
            "real": 0.8414709843528584,
            "imag": -0.4596976947086844,
            "coherence": 0.9588510770856168,
            "meanIndividual": 0.9588510770856179
          }
        ],
        [
          2,
          2,
          {
            "n": 384,
            "real": 0.8414709840636956,
            "imag": -0.4596976950752347,
            "coherence": 0.9588510770075861,
            "meanIndividual": 0.9588510770075861
          }
        ]
      ],
      "control": [
        [
          1,
          0,
          {
            "n": 384,
            "real": 0.9880273410175158,
            "imag": -0.003344196322339621,
            "coherence": 0.9880330005861064,
            "meanIndividual": 0.9969913886238425
          }
        ],
        [
          1,
          1,
          {
            "n": 384,
            "real": 0.9885385830778264,
            "imag": -0.013800774897136677,
            "coherence": 0.9886349132117873,
            "meanIndividual": 0.9971202645732739
          }
        ],
        [
          1,
          2,
          {
            "n": 384,
            "real": 0.9889423864701883,
            "imag": -0.02193893247702029,
            "coherence": 0.9891857057780318,
            "meanIndividual": 0.9972220757567691
          }
        ],
        [
          2,
          0,
          {
            "n": 384,
            "real": 0.000011349674252054128,
            "imag": -0.000039787097256013434,
            "coherence": 0.00004137424577786539,
            "meanIndividual": 0.00025049492145903633
          }
        ],
        [
          2,
          1,
          {
            "n": 384,
            "real": 0.000015090777968126746,
            "imag": -0.00006591045902937062,
            "coherence": 0.00006761597584258947,
            "meanIndividual": 0.00040697472126445365
          }
        ],
        [
          2,
          2,
          {
            "n": 384,
            "real": 0.000014333029689821322,
            "imag": -0.00012059526084868942,
            "coherence": 0.0001214440310565025,
            "meanIndividual": 0.0005514602190665343
          }
        ]
      ],
      "prime": [
        [
          1,
          0,
          {
            "n": 64,
            "real": 0.9999999999306851,
            "imag": -0.00000772558183597523,
            "coherence": 0.9999999999605275,
            "meanIndividual": 0.9999999999826711
          }
        ],
        [
          1,
          1,
          {
            "n": 64,
            "real": 0.9999999998299245,
            "imag": -0.000013458162075680536,
            "coherence": 0.9999999999204855,
            "meanIndividual": 0.9999999999574811
          }
        ],
        [
          1,
          2,
          {
            "n": 64,
            "real": 0.9999999997170155,
            "imag": -0.000018955997351689148,
            "coherence": 0.9999999998966804,
            "meanIndividual": 0.9999999999292541
          }
        ],
        [
          2,
          0,
          {
            "n": 64,
            "real": 0.8414709846200178,
            "imag": -0.459697694370023,
            "coherence": 0.9588510771577082,
            "meanIndividual": 0.9588510771577082
          }
        ],
        [
          2,
          1,
          {
            "n": 64,
            "real": 0.8414709843469041,
            "imag": -0.45969769471623184,
            "coherence": 0.9588510770840097,
            "meanIndividual": 0.9588510770840102
          }
        ],
        [
          2,
          2,
          {
            "n": 64,
            "real": 0.8414709840408602,
            "imag": -0.45969769510418584,
            "coherence": 0.9588510770014261,
            "meanIndividual": 0.9588510770014265
          }
        ]
      ],
      "controlPrime": [
        [
          1,
          0,
          {
            "n": 42,
            "real": 0.9879331068554696,
            "imag": -0.003800857854920945,
            "coherence": 0.9879404183155651,
            "meanIndividual": 0.9969656087292745
          }
        ],
        [
          1,
          1,
          {
            "n": 42,
            "real": 0.988574309649769,
            "imag": -0.02623112759511592,
            "coherence": 0.9889222607234751,
            "meanIndividual": 0.9971283032377817
          }
        ],
        [
          1,
          2,
          {
            "n": 42,
            "real": 0.9899119041769227,
            "imag": -0.032292580414854104,
            "coherence": 0.9904384830876832,
            "meanIndividual": 0.997466042188136
          }
        ],
        [
          2,
          0,
          {
            "n": 42,
            "real": 0.000033287961006940754,
            "imag": -0.00005380673226783642,
            "coherence": 0.00006327126350360199,
            "meanIndividual": 0.0002986258154219141
          }
        ],
        [
          2,
          1,
          {
            "n": 42,
            "real": 5.108585087303528e-7,
            "imag": -0.00008237423635698904,
            "coherence": 0.00008237582043180535,
            "meanIndividual": 0.0004447305333148951
          }
        ],
        [
          2,
          2,
          {
            "n": 42,
            "real": -0.0000492024588460589,
            "imag": -0.00012886107957549092,
            "coherence": 0.00013793498390857602,
            "meanIndividual": 0.0005215258505968954
          }
        ]
      ],
      "scrambled": [
        [
          1,
          0,
          {
            "n": 64,
            "real": 0.0734110746719712,
            "imag": 0.07788562953959027,
            "coherence": 0.10702970229460618,
            "meanIndividual": 0.9999999999826711
          }
        ],
        [
          1,
          1,
          {
            "n": 64,
            "real": 0.05501058154243503,
            "imag": 0.046114000503332496,
            "coherence": 0.0717820668695061,
            "meanIndividual": 0.9999999999574813
          }
        ],
        [
          1,
          2,
          {
            "n": 64,
            "real": 0.1649833659681095,
            "imag": 0.07240251706737454,
            "coherence": 0.18017112844143096,
            "meanIndividual": 0.9999999999292541
          }
        ],
        [
          2,
          0,
          {
            "n": 64,
            "real": 0.09757702917168333,
            "imag": 0.031792116974684495,
            "coherence": 0.10262560754365141,
            "meanIndividual": 0.9588510771577082
          }
        ],
        [
          2,
          1,
          {
            "n": 64,
            "real": 0.06748850860039453,
            "imag": 0.013517672013525413,
            "coherence": 0.06882896374180549,
            "meanIndividual": 0.9588510770840102
          }
        ],
        [
          2,
          2,
          {
            "n": 64,
            "real": 0.17211260311425106,
            "imag": -0.014912071775042654,
            "coherence": 0.17275739647085367,
            "meanIndividual": 0.9588510770014265
          }
        ]
      ]
    },
    {
      "lo": 512,
      "hi": 2048,
      "n": 1537,
      "integerPP": 193,
      "integerPrime": 193,
      "controlPP": 117,
      "evenPP": 0,
      "evenPrime": 0,
      "scaledMin": 1.0000000000000853,
      "scaledMax": 1.000000000021828,
      "integer": [
        [
          1,
          0,
          {
            "n": 1537,
            "real": 0.9999999999997427,
            "imag": -4.77188169936373e-7,
            "coherence": 0.9999999999998566,
            "meanIndividual": 0.9999999999999404
          }
        ],
        [
          1,
          1,
          {
            "n": 1537,
            "real": 0.9999999999993525,
            "imag": -8.358094695288838e-7,
            "coherence": 0.9999999999997018,
            "meanIndividual": 0.9999999999998387
          }
        ],
        [
          1,
          2,
          {
            "n": 1537,
            "real": 0.9999999999989426,
            "imag": -0.0000011636551613439833,
            "coherence": 0.9999999999996196,
            "meanIndividual": 0.999999999999735
          }
        ],
        [
          2,
          0,
          {
            "n": 1537,
            "real": 0.8414709848071587,
            "imag": -0.45969769413277894,
            "coherence": 0.9588510772081988,
            "meanIndividual": 0.9588510772082305
          }
        ],
        [
          2,
          1,
          {
            "n": 1537,
            "real": 0.8414709848061367,
            "imag": -0.45969769413408806,
            "coherence": 0.9588510772079296,
            "meanIndividual": 0.9588510772079345
          }
        ],
        [
          2,
          2,
          {
            "n": 1537,
            "real": 0.8414709848050256,
            "imag": -0.45969769413550515,
            "coherence": 0.9588510772076339,
            "meanIndividual": 0.9588510772076339
          }
        ]
      ],
      "control": [
        [
          1,
          0,
          {
            "n": 1537,
            "real": 0.9860194904139428,
            "imag": 0.0027022578220810695,
            "coherence": 0.9860231932736209,
            "meanIndividual": 0.9964846509828886
          }
        ],
        [
          1,
          1,
          {
            "n": 1537,
            "real": 0.9862146485449731,
            "imag": 0.0029231632266860123,
            "coherence": 0.9862189806974588,
            "meanIndividual": 0.9965337467425169
          }
        ],
        [
          1,
          2,
          {
            "n": 1537,
            "real": 0.9864829217545218,
            "imag": 0.006777550899810869,
            "coherence": 0.986506203786645,
            "meanIndividual": 0.996601256082403
          }
        ],
        [
          2,
          0,
          {
            "n": 1537,
            "real": 5.381060215928645e-7,
            "imag": 0.000004607421018501994,
            "coherence": 0.000004638737601137669,
            "meanIndividual": 0.000020905582029207647
          }
        ],
        [
          2,
          1,
          {
            "n": 1537,
            "real": 0.0000016408594568431558,
            "imag": 0.000007924783179167503,
            "coherence": 0.00000809287391437231,
            "meanIndividual": 0.000034904373464996
          }
        ],
        [
          2,
          2,
          {
            "n": 1537,
            "real": 0.000001912517558890247,
            "imag": 0.000009215983879697012,
            "coherence": 0.000009412336706891585,
            "meanIndividual": 0.00004473803807922004
          }
        ]
      ],
      "prime": [
        [
          1,
          0,
          {
            "n": 193,
            "real": 0.9999999999997108,
            "imag": -4.946278135042876e-7,
            "coherence": 0.9999999999998331,
            "meanIndividual": 0.9999999999999287
          }
        ],
        [
          1,
          1,
          {
            "n": 193,
            "real": 0.9999999999992903,
            "imag": -8.774013309337513e-7,
            "coherence": 0.9999999999996751,
            "meanIndividual": 0.9999999999998225
          }
        ],
        [
          1,
          2,
          {
            "n": 193,
            "real": 0.9999999999988622,
            "imag": -0.0000012119458408321303,
            "coherence": 0.9999999999995965,
            "meanIndividual": 0.9999999999997156
          }
        ],
        [
          2,
          0,
          {
            "n": 193,
            "real": 0.8414709848071126,
            "imag": -0.4596976941328543,
            "coherence": 0.9588510772081945,
            "meanIndividual": 0.9588510772081945
          }
        ],
        [
          2,
          1,
          {
            "n": 193,
            "real": 0.8414709848059739,
            "imag": -0.45969769413429584,
            "coherence": 0.9588510772078864,
            "meanIndividual": 0.9588510772078862
          }
        ],
        [
          2,
          2,
          {
            "n": 193,
            "real": 0.8414709848048167,
            "imag": -0.4596976941357665,
            "coherence": 0.9588510772075761,
            "meanIndividual": 0.9588510772075753
          }
        ]
      ],
      "controlPrime": [
        [
          1,
          0,
          {
            "n": 117,
            "real": 0.9853563831176361,
            "imag": 0.00957716915787621,
            "coherence": 0.9854029246555687,
            "meanIndividual": 0.9963176428107746
          }
        ],
        [
          1,
          1,
          {
            "n": 117,
            "real": 0.9853414248697403,
            "imag": -0.0034605140337771465,
            "coherence": 0.9853475015047778,
            "meanIndividual": 0.9963139278073908
          }
        ],
        [
          1,
          2,
          {
            "n": 117,
            "real": 0.9857799924164959,
            "imag": -0.012222072242179678,
            "coherence": 0.9858557564362852,
            "meanIndividual": 0.9964250994202123
          }
        ],
        [
          2,
          0,
          {
            "n": 117,
            "real": 0.0000015982144053111949,
            "imag": 0.000006915772551482733,
            "coherence": 0.000007098041932053248,
            "meanIndividual": 0.000016319489980726773
          }
        ],
        [
          2,
          1,
          {
            "n": 117,
            "real": 0.000003119191561150842,
            "imag": 0.000008974282709246695,
            "coherence": 0.000009500900280533356,
            "meanIndividual": 0.00002417600196414866
          }
        ],
        [
          2,
          2,
          {
            "n": 117,
            "real": 0.000002216372528107673,
            "imag": 0.000008098033421477731,
            "coherence": 0.000008395859246004587,
            "meanIndividual": 0.000025602681217445652
          }
        ]
      ],
      "scrambled": [
        [
          1,
          0,
          {
            "n": 193,
            "real": 0.07666280712245566,
            "imag": 0.0018815424466474611,
            "coherence": 0.07668589308258315,
            "meanIndividual": 0.9999999999999287
          }
        ],
        [
          1,
          1,
          {
            "n": 193,
            "real": 0.03462013837068785,
            "imag": -0.05389444269677856,
            "coherence": 0.0640559515923534,
            "meanIndividual": 0.9999999999998227
          }
        ],
        [
          1,
          2,
          {
            "n": 193,
            "real": -0.012440310549180864,
            "imag": -0.08652319709699373,
            "coherence": 0.08741295649070158,
            "meanIndividual": 0.9999999999997156
          }
        ],
        [
          2,
          0,
          {
            "n": 193,
            "real": 0.06537449883511123,
            "imag": -0.0336584501292997,
            "coherence": 0.07353037714474553,
            "meanIndividual": 0.9588510772081947
          }
        ],
        [
          2,
          1,
          {
            "n": 193,
            "real": 0.004356749757712882,
            "imag": -0.061265451633972935,
            "coherence": 0.06142016633293994,
            "meanIndividual": 0.9588510772078862
          }
        ],
        [
          2,
          2,
          {
            "n": 193,
            "real": -0.050242609788147305,
            "imag": -0.06708806547458962,
            "coherence": 0.08381603884368946,
            "meanIndividual": 0.9588510772075752
          }
        ]
      ]
    }
  ],
  "tuning": [
    {
      "t": 32,
      "m": 1022,
      "u0": 0.000015288646054228266,
      "exact": 2.2117809021999016e-16,
      "shifts": [
        {
          "c": -1,
          "scaled": -2.996099963838991
        },
        {
          "c": -0.5,
          "scaled": -1.9980504610921814
        },
        {
          "c": 0,
          "scaled": -1.0000014361188792
        },
        {
          "c": 0.5,
          "scaled": -0.0019528889186242815
        },
        {
          "c": 1,
          "scaled": 0.9960951805090407
        }
      ]
    },
    {
      "t": 128,
      "m": 16382,
      "u0": 2.3844768626306783e-7,
      "exact": -2.2199039812512948e-16,
      "shifts": [
        {
          "c": -1,
          "scaled": -2.999755883593026
        },
        {
          "c": -0.5,
          "scaled": -1.9998779436597263
        },
        {
          "c": 0,
          "scaled": -1.0000000055893
        },
        {
          "c": 0.5,
          "scaled": -0.00012206938174598428
        },
        {
          "c": 1,
          "scaled": 0.9997558649629357
        }
      ]
    },
    {
      "t": 512,
      "m": 262142,
      "u0": 3.725318720374634e-9,
      "exact": 0,
      "shifts": [
        {
          "c": -1,
          "scaled": -2.999984741305526
        },
        {
          "c": -0.5,
          "scaled": -1.9999923706600389
        },
        {
          "c": 0,
          "scaled": -1.000000000021828
        },
        {
          "c": 0.5,
          "scaled": -0.0000076293908933266905
        },
        {
          "c": 1,
          "scaled": 0.9999847412327654
        }
      ]
    },
    {
      "t": 2048,
      "m": 4194302,
      "u0": 5.820768866905543e-11,
      "exact": 0,
      "shifts": [
        {
          "c": -1,
          "scaled": -2.999999046326053
        },
        {
          "c": -0.5,
          "scaled": -1.999999523163055
        },
        {
          "c": 0,
          "scaled": -1.0000000000000853
        },
        {
          "c": 0.5,
          "scaled": -4.768371439919586e-7
        },
        {
          "c": 1,
          "scaled": 0.9999990463257689
        }
      ]
    }
  ]
}
~~~

RESUME HERE / manager handoff: independently audit scaled bandwidth and perturbation formulas. Do not continue integer trace or golden matching sweeps absent a new mechanism; next consider whether a physically reciprocal, finite-bandwidth multiport receiver can distinguish primitive topological orbit identities without tagging or arithmetic reference delays, with calibrated controls. No substantial new fundamental result warranting notification.
