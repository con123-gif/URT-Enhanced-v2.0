# SC125 — 2026-12-07 — Hidden modular conservation despite unbounded structural resonance closure

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic theorem; numerical certificate executed in JavaScript sandbox; P1/G1 OPEN. No fundamental physical discovery notification. Manager handoff: SC124 structural accessibility does not remove all conserved memory. Four-direction resonant mixing has exactly 14 independent periodic population weights, including 13 nonconstant ones; equal action, momentum, energy and interaction Hamiltonian do not imply a common modal distribution. This is a scoped model mechanism, not a claim about RH or nature.

Preflight: root AGENTS read, project AGENTS absent (404), state 91e1c96f, log 4fccb595 (first 45 lines), protocol ca67d897, continuity 61459cfd, CI summary 7012acc1 (run 47716272641 predates this work), BOARD 264186f3 (M125 tail), SPIRAL_COMPUTATION b5cf0ec0 and exact prior commit 4d079079b1933f36e486a4fcc31f9bf19e627d42 (SC124). Recovered conversation summaries include logarithmic prime power spirals, coupled phase difference, prior six-wave prime charge and generic quadratic four-wave collision invariants; no four-direction modular result retrieved. Full historical transcripts and complete other specialists' archives unavailable. No priority/novelty claim outside this research. Current independent physics mission supersedes Cathedral queue/registry; no old physical gate, workflow, board or schedule edits.

## Analytic result

Continue SC124 with source modes a_k, k in Z², dispersion |k|², receiver b_(2m), dispersion 2|m|²+10, m in Z². Dimensionless time and wavevectors as SC124; slow time tau=g*t. Four unordered offset directions U={(2,1),(2,-1),(1,2),(1,-2)}. Resonant cubic Hamiltonian V=sum_(m,u) [a_(m+u) a_(m-u) conj(b_(2m)) + c.c.], with all existing endpoints in finite truncations. The receiver momentum is 2m. No primes or zeta data used. For real source weight f and receiver weight G, a diagonal population charge I=sum f(k)|a_k|² + sum G(m)|b_(2m)|² is conserved for every initial state if and only if f(m+u)+f(m-u)=G(m) for every included triad. Sufficiency follows from canonical phase symmetry, or differentiation of each monomial; necessity follows because the distinct cubic monomials have independent coefficients in the Poisson bracket. Full integer lattice statement is an algebraic local condition, and conservation of finite charges is asserted for finite truncations, not unproved infinite-dimensional solutions.

THEOREM (classification of periodic source weights on the infinite integer lattice). Let f be periodic in both integer coordinates with any finite periods. Expand the finite Fourier series, frequency theta=(x,y) modulo 2pi. Translation commutes with the condition. Each nonzero Fourier coefficient requires cos(2x+y)=cos(2x-y)=cos(x+2y)=cos(x-2y); then its receiver coefficient is 2 cos(2x+y) exp(i theta dot m). Equality of the first pair and last pair gives sin(2x) sin(y)=sin(x) sin(2y)=0. If both sin(x), sin(y) are nonzero, cos(x)=cos(y)=0, giving the four points (±pi/2,±pi/2), which satisfy all equalities. If x=0 mod 2pi, remaining equation cos(y)=cos(2y) gives y=0 or ±2pi/3; if x=pi, remaining cos(y)=-cos(2y) gives y=pi or ±pi/3. The same by exchanging x,y. Thus the complete set is (0,0), (pi,pi), (0,±2pi/3), (±2pi/3,0), (pi,±pi/3), (±pi/3,pi), (±pi/2,±pi/2). There are 14 frequencies, all compatible with period 12 in each coordinate. Conjugate pairs each give two real functions and self-conjugates one, hence 14 independent real periodic source weights (13 nonconstant, plus constant wave action). Receiver weights are uniquely fixed in the full lattice. A finite open cutoff retains these charges but may have additional boundary-specific ones; no claim of complete finite-cutoff classification, nor completeness among nonperiodic or off-diagonal invariants. Ordinary momentum and energy are additional nonperiodic polynomial weights.

A discriminating example uses f(k)=cos(2pi k_x/3), G(m)=2 cos(4pi/3) cos(2pi m_x/3)=-cos(2pi m_x/3). Let initial receiver zero and source action uniform 1/49 on [-3,3]^2, except add delta=1/98 at (+/-1,0) and subtract delta at (0,+/-1), or reverse signs. Both preparations have Q=1, P=0, E=8, V=0 and positive populations. They differ in I by exactly 6 delta=3/49. Since |f|<=1 and |G|<=2, at every time the Q-weighted population L1 distance between these solutions is >=3/49, independent of cutoff and time. The same obstruction applies to time averages over identical or different windows since each conserved charge is constant. Therefore a universal mode-resolved steady or time-averaged population distribution conditioned only on Q,P,E,V is impossible in this resonance family even though SC124 proved unbounded structural reachability. This does NOT exclude a common coarse radial distribution (weights are directional), different generalized equilibria, or eventual mixing via nonresonant interactions. It is a mathematical falsification of the ordinary-invariants-only mixing hypothesis in this model, not of the broad RH-as-physics hypothesis.

Laboratory test: reciprocal dispersive two-branch wave system with independently calibrated source quadratic dispersion, receiver half curvature and gap; prepare the two matched-energy angular population biases above, measure momentum-resolved source and receiver spectral powers and the predicted period-three signed population sum. In a sufficiently weak-coupling finite-band experiment the averaged model predicts persistence on fixed slow-time intervals, while a generic period-five weighted sum is not protected. At fixed bandwidth ordinary finite-dimensional averaging yields O(g) trajectory differences from the full detuned dynamics on fixed slow-time intervals; no claim uniform in bandwidth or arbitrarily long times. Full detuned dynamics not executed this run. Angular charge cannot alone determine the radial tail, logarithmic spectrum or prime statistics. Material, phases, finite cutoffs, time, tolerances selected by investigator, not fitted nature constants.

## Executed certificate

Exact finite rank modulo 13 of the period-12 constraint matrix is 130 (432 rows,144 columns). This gives rational rank >=130 because a nonzero minor mod 13 is nonzero over the integers; the analytic Fourier construction gives rank <=130, hence exact rational rank 130. The numerical enumeration of Fourier modes was cross-checked by the exact rank and analytic classification. The code then integrates the actual autonomous averaged reciprocal equations for K=5,7, 8 profiles each, steps .02 and .01 on tau in [0,8], i.e. 32 integrations. Equal-magnitude profiles have matched Q,P,E,V. Inverse-power profile matches Q,P,V but not E. The two memory preparations have equal Q,P,E,V but different periodic charge; two seeded random phases and non-golden control included. All assertions succeeded. Maximum sampled standard-charge drift 2.2946533562162585e-10; maximum periodic-charge drift 2.7633451082920146e-11; maximum final-state component refinement discrepancy 2.1707247110924754e-11. Generic period-five charge is a negative conservation control and changed. Predicted gap 3/49, observed start and final gap and actual weighted L1 distance in receipt. No independent integrator, no laboratory data, no CI acceptance or actual full detuned evolution, no ensemble or continuum convergence. Finite-time peaks are sampled and not rigorous bounds. No emergent arithmetic spectrum claimed.

Receipt:
~~~json
{
  "modes": [
    [
      0,
      0
    ],
    [
      0,
      4
    ],
    [
      0,
      8
    ],
    [
      2,
      6
    ],
    [
      3,
      3
    ],
    [
      3,
      9
    ],
    [
      4,
      0
    ],
    [
      6,
      2
    ],
    [
      6,
      6
    ],
    [
      6,
      10
    ],
    [
      8,
      0
    ],
    [
      9,
      3
    ],
    [
      9,
      9
    ],
    [
      10,
      6
    ]
  ],
  "rank": 130,
  "integrations": 32,
  "maxRef": 2.1707247110924754e-11,
  "maxMod": 2.7633451082920146e-11,
  "maxStd": 2.2946533562162585e-10,
  "rows": [
    {
      "K": 5,
      "name": "bright",
      "triads": 252,
      "startStandard": [
        1,
        4.163336342344337e-17,
        6.938893903907228e-18,
        7.9999999999999964,
        0
      ],
      "peakOutside": 0.05721539661583099,
      "peakHigh": 0.13022597764646482,
      "wrongDrift": 0.062449527490750445,
      "modDrift": 2.7480240305521875e-11,
      "standardDrift": 2.283373490286067e-10,
      "ref": 1.3758985270562185e-11
    },
    {
      "K": 5,
      "name": "golden",
      "triads": 252,
      "startStandard": [
        1.0000000000000007,
        4.85722573273506e-17,
        -4.163336342344337e-17,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.09940511032544497,
      "peakHigh": 0.13460779092250355,
      "wrongDrift": 0.14036883208244683,
      "modDrift": 1.2607470623038353e-11,
      "standardDrift": 7.830980308654034e-11,
      "ref": 1.0487125057245805e-11
    },
    {
      "K": 5,
      "name": "non-golden",
      "triads": 252,
      "startStandard": [
        1.0000000000000009,
        0,
        -6.245004513516506e-17,
        7.999999999999999,
        0
      ],
      "peakOutside": 0.11652194351803906,
      "peakHigh": 0.15006490924752505,
      "wrongDrift": 0.21937284178760058,
      "modDrift": 7.242539901142209e-12,
      "standardDrift": 5.129408009452163e-11,
      "ref": 9.658421631919545e-12
    },
    {
      "K": 5,
      "name": "random1",
      "triads": 252,
      "startStandard": [
        1,
        2.0816681711721685e-17,
        0,
        7.9999999999999964,
        0
      ],
      "peakOutside": 0.06301039507590932,
      "peakHigh": 0.1119253938091293,
      "wrongDrift": 0.1350311943126128,
      "modDrift": 9.524825372864143e-12,
      "standardDrift": 6.838263288955204e-11,
      "ref": 2.1707247110924754e-11
    },
    {
      "K": 5,
      "name": "random2",
      "triads": 252,
      "startStandard": [
        1.0000000000000009,
        4.85722573273506e-17,
        -6.938893903907228e-17,
        7.999999999999998,
        0
      ],
      "peakOutside": 0.0783727218925116,
      "peakHigh": 0.11448182356953553,
      "wrongDrift": 0.13128090547231178,
      "modDrift": 8.256728634137289e-12,
      "standardDrift": 5.933831204174567e-11,
      "ref": 1.4769893641464193e-11
    },
    {
      "K": 5,
      "name": "power",
      "triads": 252,
      "startStandard": [
        0.9999999999999996,
        6.071532165918825e-18,
        -1.9949319973733282e-17,
        3.0281397232497693,
        0
      ],
      "peakOutside": 0.012995113837472495,
      "peakHigh": 0.015172483615501994,
      "wrongDrift": 0.08343824300074332,
      "modDrift": 1.4497847367067607e-11,
      "standardDrift": 4.383604590429968e-11,
      "ref": 1.9358875613662008e-11
    },
    {
      "K": 5,
      "name": "memory+",
      "triads": 252,
      "startStandard": [
        1,
        4.163336342344337e-17,
        6.938893903907228e-18,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.0661407956552391,
      "peakHigh": 0.13909985525045068,
      "wrongDrift": 0.08884599659517062,
      "modDrift": 2.763311801601276e-11,
      "standardDrift": 2.2945911837268795e-10,
      "ref": 1.3848699964569278e-11
    },
    {
      "K": 5,
      "name": "memory-",
      "triads": 252,
      "startStandard": [
        1,
        4.163336342344337e-17,
        2.0816681711721685e-17,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.06614079565523912,
      "peakHigh": 0.13909985525045065,
      "wrongDrift": 0.06948979392099941,
      "modDrift": 2.7633451082920146e-11,
      "standardDrift": 2.2946355926478645e-10,
      "ref": 1.3848699964569278e-11
    },
    {
      "K": 7,
      "name": "bright",
      "triads": 572,
      "startStandard": [
        1,
        4.163336342344337e-17,
        6.938893903907228e-18,
        7.9999999999999964,
        0
      ],
      "peakOutside": 0.057215351286831466,
      "peakHigh": 0.13022590173579368,
      "wrongDrift": 0.06244952719234198,
      "modDrift": 2.74777978148677e-11,
      "standardDrift": 2.283480071696431e-10,
      "ref": 1.3758873380897985e-11
    },
    {
      "K": 7,
      "name": "golden",
      "triads": 572,
      "startStandard": [
        1.0000000000000007,
        4.85722573273506e-17,
        -4.163336342344337e-17,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.09940543560542399,
      "peakHigh": 0.13460806646316953,
      "wrongDrift": 0.14036912351882463,
      "modDrift": 1.2607248578433428e-11,
      "standardDrift": 7.830713855128124e-11,
      "ref": 1.0487014034943343e-11
    },
    {
      "K": 7,
      "name": "non-golden",
      "triads": 572,
      "startStandard": [
        1.0000000000000009,
        0,
        -6.245004513516506e-17,
        7.999999999999999,
        0
      ],
      "peakOutside": 0.1165296094742144,
      "peakHigh": 0.1500733863065026,
      "wrongDrift": 0.21937606601025933,
      "modDrift": 7.243650124166834e-12,
      "standardDrift": 5.1306514592397434e-11,
      "ref": 9.659269911699297e-12
    },
    {
      "K": 7,
      "name": "random1",
      "triads": 572,
      "startStandard": [
        1,
        2.0816681711721685e-17,
        0,
        7.9999999999999964,
        0
      ],
      "peakOutside": 0.06301348308666588,
      "peakHigh": 0.11192903794102937,
      "wrongDrift": 0.13503325660986792,
      "modDrift": 9.525491506678918e-12,
      "standardDrift": 6.839062649532934e-11,
      "ref": 2.170708057747106e-11
    },
    {
      "K": 7,
      "name": "random2",
      "triads": 572,
      "startStandard": [
        1.0000000000000009,
        4.85722573273506e-17,
        -6.938893903907228e-17,
        7.999999999999998,
        0
      ],
      "peakOutside": 0.0783781294325433,
      "peakHigh": 0.11448741653250524,
      "wrongDrift": 0.13128247355336425,
      "modDrift": 8.256506589532364e-12,
      "standardDrift": 5.934186475542447e-11,
      "ref": 1.477043834463565e-11
    },
    {
      "K": 7,
      "name": "power",
      "triads": 572,
      "startStandard": [
        0.9999999999999996,
        6.071532165918825e-18,
        -1.9949319973733282e-17,
        3.0281397232497693,
        0
      ],
      "peakOutside": 0.012995114665985978,
      "peakHigh": 0.015172484721476883,
      "wrongDrift": 0.08343824284749063,
      "modDrift": 1.4497292255555294e-11,
      "standardDrift": 4.383515772587998e-11,
      "ref": 1.9358015190817923e-11
    },
    {
      "K": 7,
      "name": "memory+",
      "triads": 572,
      "startStandard": [
        1,
        4.163336342344337e-17,
        6.938893903907228e-18,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.06614074744209082,
      "peakHigh": 0.13909977194683124,
      "wrongDrift": 0.08884594302243531,
      "modDrift": 2.763222983759306e-11,
      "standardDrift": 2.2946267108636675e-10,
      "ref": 1.3848922009174203e-11
    },
    {
      "K": 7,
      "name": "memory-",
      "triads": 572,
      "startStandard": [
        1,
        4.163336342344337e-17,
        2.0816681711721685e-17,
        7.999999999999997,
        0
      ],
      "peakOutside": 0.06614074744209084,
      "peakHigh": 0.13909977194683115,
      "wrongDrift": 0.06948979355344803,
      "modDrift": 2.763234085989552e-11,
      "standardDrift": 2.2946533562162585e-10,
      "ref": 1.3848977520325434e-11
    }
  ],
  "memory": [
    {
      "K": 5,
      "gap": 0.06122448979591834,
      "endGap": 0.06122448979578286,
      "l1": 0.40522252426254757
    },
    {
      "K": 7,
      "gap": 0.06122448979591834,
      "endGap": 0.06122448979578389,
      "l1": 0.4052225138312052
    }
  ]
}
~~~

Standalone replay:
~~~javascript
function certificate(){
const offsets=[[2,1],[2,-1],[1,2],[1,-2]],L=12,pi=Math.PI,phi=(1+Math.sqrt(5))/2;
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const mod=(x,p)=>((x%p)+p)%p;
const modes=[];
for(let u=0;u<L;u++)for(let v=0;v<L;v++){
const c=offsets.map(([x,y])=>Math.cos(2*pi*(u*x+v*y)/L));
if(Math.max(...c)-Math.min(...c)<1e-10)modes.push([u,v]);
}
assert(modes.length===14,"mode count");
const idx=(x,y)=>mod(x,L)*L+mod(y,L);
let mat=[];
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let a=1;a<4;a++){
const row=new Int32Array(L*L);
for(const [s,j] of [[1,0],[-1,a]]){const [u,v]=offsets[j];row[idx(x+u,y+v)]+=s;row[idx(x-u,y-v)]+=s;}
mat.push(row.map(z=>mod(z,13)));
}
let rank=0;
for(let c=0;c<L*L;c++){let j=rank;while(j<mat.length&&mat[j][c]===0)j++;if(j===mat.length)continue;[mat[j],mat[rank]]=[mat[rank],mat[j]];let inv=1;while(mod(inv*mat[rank][c],13)!==1)inv++;for(let k=c;k<L*L;k++)mat[rank][k]=mod(mat[rank][k]*inv,13);for(let j=rank+1;j<mat.length;j++){let f=mat[j][c];if(f)for(let k=c;k<L*L;k++)mat[j][k]=mod(mat[j][k]-f*mat[rank][k],13);}rank++;}
assert(rank===130,"rank "+rank);
function experiment(K,name,dt){
const side=2*K+1,N=side*side,coords=Array.from({length:N},(_,i)=>[Math.floor(i/side)-K,i%side-K]);
const id=(x,y)=>(x+K)*side+y+K, inside=(x,y)=>Math.abs(x)<=K&&Math.abs(y)<=K;
const tri=[];
for(let m=0;m<N;m++){const [x,y]=coords[m];for(const [u,v] of offsets)if(inside(x+u,y+v)&&inside(x-u,y-v))tri.push([2*id(x+u,y+v),2*id(x-u,y-v),2*(N+m)]);}
const S=4*N, y=new Float64Array(S),k1=new Float64Array(S),k2=new Float64Array(S),k3=new Float64Array(S),k4=new Float64Array(S),z=new Float64Array(S);
let seed=name==="random2"?802:801;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
for(let j=0;j<N;j++){
const [x,v]=coords[j];if(Math.max(Math.abs(x),Math.abs(v))>3)continue;
let m=7*(x+3)+(v+3),a=1/49,p=0;
if(name==="golden")p=2*pi*m*m/phi;
if(name==="non-golden")p=2*pi*m*m/Math.sqrt(2);
if(name.startsWith("random"))p=2*pi*rnd();
if(name==="power")a=(1+x*x+v*v)**(-1.5);
if(name==="memory+"||name==="memory-"){let s=name==="memory+"?1:-1;if(Math.abs(x)===1&&v===0)a+=s/98;if(x===0&&Math.abs(v)===1)a-=s/98;}
y[2*j]=Math.sqrt(a)*Math.cos(p);y[2*j+1]=Math.sqrt(a)*Math.sin(p);
}
let norm=Math.sqrt(y.reduce((s,x)=>s+x*x,0));for(let j=0;j<S;j++)y[j]/=norm;
const weights=modes.flatMap(([u,v])=>[0,1].map(im=>{let a=2*pi*u/L,b=2*pi*v/L,c=2*Math.cos(2*a+b);return Float64Array.from({length:2*N},(_,j)=>{const [x,y]=coords[j%N];return (j<N?1:c)*(im?Math.sin(a*x+b*y):Math.cos(a*x+b*y));});}));
const wrong=Float64Array.from({length:2*N},(_,j)=>Math.cos(2*pi*coords[j%N][0]/5)*(j<N?1:2*Math.cos(4*pi/5)));
const standard=[0,1,2,3].map(k=>Float64Array.from({length:2*N},(_,j)=>{let [x,y]=coords[j%N],b=j>=N;return k===0?(b?2:1):k===1?(b?2*x:x):k===2?(b?2*y:y):b?2*(x*x+y*y)+10:x*x+y*y;}));
function moments(s){
let a=new Float64Array(2*N);for(let j=0;j<a.length;j++)a[j]=s[2*j]**2+s[2*j+1]**2;
const dot=w=>w.reduce((r,x,j)=>r+x*a[j],0);
let V=0;for(let [i,j,k] of tri)V+=2*((s[i]*s[j]-s[i+1]*s[j+1])*s[k]+(s[i]*s[j+1]+s[i+1]*s[j])*s[k+1]);
let outside=0,high=0;for(let j=0;j<N;j++){let [x,y]=coords[j];if(Math.max(Math.abs(x),Math.abs(y))>3)outside+=a[j];if(x*x+y*y>=16)high+=a[j];}
return {std:[...standard.map(dot),V],charges:weights.map(dot),wrong:dot(wrong),outside,high,powers:Array.from(a)};
}
function f(s,out){out.fill(0);for(const [i,j,k] of tri){
let ar=s[i],ai=s[i+1],br=s[j],bi=s[j+1],cr=s[k],ci=s[k+1];
out[i]+=br*ci-bi*cr;out[i+1]-=br*cr+bi*ci;
out[j]+=ar*ci-ai*cr;out[j+1]-=ar*cr+ai*ci;
out[k]+=ar*bi+ai*br;out[k+1]-=ar*br-ai*bi;
}}
const start=moments(y);let drift=0,moddrift=0,wrongdrift=0,peak=0,high=0;
let n=Math.round(8/dt);
for(let j=1;j<=n;j++){
f(y,k1);for(let k=0;k<S;k++)z[k]=y[k]+dt*k1[k]/2;
f(z,k2);for(let k=0;k<S;k++)z[k]=y[k]+dt*k2[k]/2;
f(z,k3);for(let k=0;k<S;k++)z[k]=y[k]+dt*k3[k];
f(z,k4);for(let k=0;k<S;k++)y[k]+=dt*(k1[k]+2*k2[k]+2*k3[k]+k4[k])/6;
if(j%10===0||j===n){const m=moments(y);drift=Math.max(drift,...m.std.map((v,i)=>Math.abs(v-start.std[i])));moddrift=Math.max(moddrift,...m.charges.map((v,i)=>Math.abs(v-start.charges[i])));wrongdrift=Math.max(wrongdrift,Math.abs(m.wrong-start.wrong));peak=Math.max(peak,m.outside);high=Math.max(high,m.high);}
}
const end=moments(y);
assert(drift<1e-7&&moddrift<1e-7,JSON.stringify({K,name,dt,drift,moddrift}));
return {K,name,dt,triads:tri.length,start,end,drift,moddrift,wrongdrift,peak,high,y:Array.from(y)};
}
let rows=[],memory=[],maxRef=0,maxMod=0,maxStd=0;
for(let K of [5,7]){
let result={};
for(let name of ["bright","golden","non-golden","random1","random2","power","memory+","memory-"]){
let a=experiment(K,name,.02),b=experiment(K,name,.01),ref=Math.max(...a.y.map((x,i)=>Math.abs(x-b.y[i])));
assert(ref<1e-7,"ref "+ref);maxRef=Math.max(maxRef,ref);maxMod=Math.max(maxMod,a.moddrift,b.moddrift);maxStd=Math.max(maxStd,a.drift,b.drift);
rows.push({K,name,triads:a.triads,startStandard:b.start.std,peakOutside:b.peak,peakHigh:b.high,wrongDrift:b.wrongdrift,modDrift:Math.max(a.moddrift,b.moddrift),standardDrift:Math.max(a.drift,b.drift),ref});result[name]=b;
}
const p=result["memory+"],q=result["memory-"],N=(2*K+1)**2,i=2*modes.findIndex(([u,v])=>u===4&&v===0);
let gap=Math.abs(p.start.charges[i]-q.start.charges[i]),endGap=Math.abs(p.end.charges[i]-q.end.charges[i]),l1=p.end.powers.reduce((s,x,j)=>s+(j<N?1:2)*Math.abs(x-q.end.powers[j]),0);
assert(Math.abs(gap-6/98)<1e-12&&Math.abs(gap-endGap)<1e-7&&l1>=gap-1e-7,"memory gap");
assert(p.start.std.every((x,i)=>Math.abs(x-q.start.std[i])<1e-12),"standard mismatch");
memory.push({K,gap,endGap,l1});
}
assert(Math.max(...rows.map(r=>r.wrongDrift))>1e-4,"noninvariant control did not move");
return {modes,rank,integrations:32,maxRef,maxMod,maxStd,rows,memory};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

RESUME HERE: P1/G1 OPEN. Next concrete question: do the exact modular charges survive at leading order of the full detuned reciprocal dynamics, or are they broken by specific nonresonant loops? Derive the first nonzero effective correction and quantify its leakage with matched controls; no further pure support-closure sweep. Manager can independently audit rank, conservation and matched-population inequality. Prior research unchanged.
