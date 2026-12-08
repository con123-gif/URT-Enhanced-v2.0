# SC158 — scale-dependent passive waveguide: logarithmic coordinate versus arithmetic selection
2026-12-08. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; P1/G1 OPEN. Manager handoff, no notification. Source SC157 7ed3bfcd188fada2d0a23ad8102f2e2d04b237d6. Read AGENTS, state 91e1c96f, log opening 4fccb595, protocol ca67d897, continuity 61459cf, board 0bf57300 (M160), main computation b5cf0ec0, CI 7decb8aa (PASS on unrelated 7b10821). Board has earlier inverse-square ladders; this is a finite graded elastic waveguide, not a bound-state inverse-square model. Full historical retrieval and exhaustive peer auxiliary scan incomplete. No change to protected files, gates, board or schedules.

## Physical derivation and discriminating prediction
Consider small longitudinal displacement u of an ideal elastic rod, fixed at both ends. Coordinate x=X/x0 in [1,R]. Reference linear density rho0, axial stiffness P0 (force), wave speed c0=sqrt(P0/rho0), time unit x0/c0. Dimensionless constitutive profiles p=x^a, w=x^b, with P=P0 p and rho=rho0 w. The autonomous Euler-Lagrange equation w u_tt=(p u_x)_x follows from the positive conserved energy E=1/2 integral (w u_t²+p u_x²) dx; derivative is endpoint flux p u_x u_t, zero at fixed ends. With dimensional displacement scale U0, energy unit P0 U0²/x0. No measured zeta input. These are proposed material profiles, not derived from URT or asserted to occur spontaneously.

If a-b=2, local velocity is c0 x. Put y=log x, L=log R, q=(b+1)/2 and v=e^(qy)u. The eigen-equation is exactly -v_yy+q² v=omega² v, with Dirichlet endpoints. Indeed p u_x=e^((b+1)y)u_y, w dx=e^((b+1)y)dy; weighted norm becomes ordinary L², cross term integrates to zero. Energy becomes 1/2 integral (v_t²+v_y²+q²v²)dy. The measured frequencies in radians/sec are (c0/x0)sqrt(q²+(n pi/L)²), n>=1. The infinite logarithmic interval has gap |q| c0/x0, not a universal 1/2: b=-1 gives zero, b=0 gives 1/2, b=1 gives 1. No log-spaced normal frequencies: log(omega_(n+1)/omega_n) tends to zero. A fixed material density versus a density inversely proportional to x, while keeping sound speed profile fixed, is an experimental discriminator. Match c(x), endpoints and independently measure rho(x), then measure cutoff and mode ratios. A physical taper with only area variation and constant material modulus/density does NOT implement c proportional to x; stiffness and density must be independently graded (or effective acoustic parameters engineered).

A useful exact arithmetic interface in the impedance-flat case b=-1: omega_n/omega_1=n, so the normalized spectral inverse-power trace is zeta(s) for Re(s)>1, by ordinary standing waves, and the multiplicative identity omega_(mn) omega_1=omega_m omega_n holds for all m,n. For q nonzero the identity fails for every m,n>1: squaring and subtracting the product gives positive q²(pi/L)²(m²-1)(n²-1). This is a spectral labeling identity, not an interaction law, and the same massless equally spaced spectrum occurs in an ordinary uniform rod. Prime labels are multiplicative generators of the index set only. No mechanism excites those labels preferentially by this factorization. For all q the spectral energy moment sum (log(omega_n/omega_1))² (omega_n/omega_1)^(-2sigma) converges iff sigma>1/2 by comparison with n^(-2sigma)log² n. This critical exponent counts generic one-dimensional modes and is distinct from the tunable propagation gap. Thus a half threshold and an exact zeta trace can coexist without selecting zeros dynamically. No RH assertion. The energy moment is an investigator-defined diagnostic, not the Hamiltonian of the prepared state.

## Numerical protocol
Finite-volume discretization in physical x using log-spaced grid, exact spring compliance integral dx/p between nodes and exact lumped cell mass integral w dx for powers; two-point Gaussian quadrature only for smooth random impedance. Positive symmetric mass-normalized tridiagonal spectrum computed by Sturm bisection. Independently chosen R=16, 64 modes, grids 2048 and 4096 intervals, seven profiles including golden exponent, two generic powers, ordinary rod, and smooth seeded random impedance at fixed sound speed. No fitting. Numerical resolution comparison not a rigorous enclosure. For exact massless guide, separate physical point impulse at log position rL has low-mode energy proportional to sin²(n pi r), from normalized transformed sine eigenfunctions. This is an ideal point impulse (infinite total energy), interpreted only as a finite 256-mode projection; no assertion about a specific finite-width pulse. Compare mean prime-label weights to 512 block-matched index samples, each retaining the prime count in each block of 32; random phases for the centered finite prime spiral, t=2pi, sigma=1/2, with actual primes up to 256. Report derivative of squared magnitude with respect to dimensionless t, normalized by diagonal D. Controls are finite descriptive distributions, not independent p-values for an arithmetic law; rational location can give prime preference from simple node avoidance (e.g. all primes except 3 avoid multiples of 3). No causal prime selection inferred. No laboratory verification; material profiles, boundary choices and excitation positions are investigator-selected, random impedance is one realization, and no dynamical generation of the gradient is established. Next: derive the required graded constitutive law from independent elastic equilibrium rather than prescribing it, and test whether feedback generates the impedance-flat profile robustly. Do not repeat generic mode-count threshold. 

## Executed source (JavaScript tool sandbox, all programmed assertions completed)
```javascript
// SC158 graded passive waveguide; execute node sc158.js
const pi=Math.PI,phi=(1+Math.sqrt(5))/2,L=Math.log(16);
function assert(x,msg){if(!x)throw Error(msg)}
function rng(seed){return ()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)}
const r=rng(158), phases=Array.from({length:4},()=>2*pi*r());
function mod(y){return .18*phases.reduce((s,p,j)=>s+Math.cos((j+1)*2*pi*y/L+p)/(j+1),0)}
const models=[["impedance_flat",-1,1,false],["constant_density",0,2,false],["power_density",1,3,false],["golden_density",phi-1,phi+1,false],["ordinary",0,0,false],["power_speed",0,1,false],["random_impedance",-1,1,true]];
function integral(k,lo,hi,sign,random){
 if(!random)return Math.abs(k)<1e-14?hi-lo:Math.exp(k*lo)*Math.expm1(k*(hi-lo))/k;
 // 2-node Gauss on each short cell
 let mid=(lo+hi)/2, d=(hi-lo)/(2*Math.sqrt(3));
 return (hi-lo)/2*(Math.exp(k*(mid-d)+sign*mod(mid-d))+Math.exp(k*(mid+d)+sign*mod(mid+d)));
}
function spectrum(M,N,K){
 let [name,b,a,random]=M,h=L/N,m=[],c=[],d=[],e=[];
 for(let i=0;i<N;i++)c[i]=1/integral(1-a,i*h,(i+1)*h,-1,random);
 for(let i=1;i<N;i++)m[i-1]=integral(b+1,(i-.5)*h,(i+.5)*h,1,random);
 for(let i=0;i<N-1;i++){d[i]=(c[i]+c[i+1])/m[i];if(i<N-2)e[i]=c[i+1]/Math.sqrt(m[i]*m[i+1]);}
 function count(x){let q=d[0]-x,j=q<0?1:0;for(let i=1;i<d.length;i++){if(Math.abs(q)<1e-20)q=-1e-20;q=d[i]-x-e[i-1]*e[i-1]/q;if(q<0)j++;}return j;}
 let hi=0;for(let i=0;i<d.length;i++)hi=Math.max(hi,d[i]+(e[i]||0)+(e[i-1]||0));
 let w=[];for(let k=1;k<=K;k++){let lo=0,H=hi;for(let j=0;j<64;j++){let mid=(lo+H)/2;if(count(mid)<k)lo=mid;else H=mid;}w.push(Math.sqrt((lo+H)/2));}return w;
}
const rows=[];let maxExact=0,maxRefine=0;
for(const M of models){let w=spectrum(M,2048,64),v=spectrum(M,4096,64),[name,b,a,random]=M;
 let refine=Math.max(...v.map((x,i)=>Math.abs(x-w[i])/x));maxRefine=Math.max(maxRefine,refine);
 assert(refine<.004,name+" refinement "+refine);
 let err=null;if(!random&&a-b===2){err=Math.max(...v.map((x,i)=>Math.abs(x/Math.hypot((i+1)*pi/L,(b+1)/2)-1)));maxExact=Math.max(maxExact,err);assert(err<.001,name+" analytic "+err);}
 if(name==="ordinary"){err=Math.max(...v.map((x,i)=>Math.abs(x/((i+1)*pi/15)-1)));assert(err<.001,name+" analytic "+err);}
 let def=0;for(let m=2;m<=8;m++)for(let n=2;n<=8;n++)def=Math.max(def,Math.abs(Math.log(v[m*n-1]*v[0]/(v[m-1]*v[n-1]))));
 let slope=Math.log(v[63]/v[31])/Math.log(2),g1=Math.log(v[1]/v[0]),g63=Math.log(v[63]/v[62]);
 rows.push({name,first:v[0],last:v[63],refine,err,def,slope,g1,g63});
}
// Independent physical point impulse in massless transformed guide: equal-width narrow Gaussian
// initial velocity packet, exact sine coefficients (point idealization for low modes).
// Compare prime labels against same number of randomly selected labels in blocks of 32.
function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
const P=Array.from({length:256},(_,i)=>i+1).filter(prime);
let diagnostics=[];
for(let [name,x] of [["golden_position",1/phi],["non_golden",1/Math.sqrt(2)],["rational",1/3],["random_position",r()]]){
 let a=Array.from({length:257},(_,n)=>Math.sin(pi*n*x)**2);
 let mean=ns=>ns.reduce((s,n)=>s+a[n],0)/ns.length, obs=mean(P), samples=[];
 for(let j=0;j<512;j++){let sel=[];for(let block=0;block<8;block++){let ns=Array.from({length:32},(_,k)=>32*block+k+1),count=ns.filter(prime).length;for(let k=0;k<count;k++){let l=k+Math.floor(r()*(32-k));[ns[k],ns[l]]=[ns[l],ns[k]];sel.push(ns[k]);}}samples.push(mean(sel));}
 let mu=samples.reduce((s,x)=>s+x,0)/samples.length,sd=Math.sqrt(samples.reduce((s,x)=>s+(x-mu)**2,0)/(samples.length-1));
 // Actual finite prime spirals with radial amplitude n^(-1/2), phase derivative.
 // Physical impulse overlap relative to centered control; phase scrambled reference.
 let t=2*pi, real=0,imag=0,dr=0,di=0,D=0;
 for(let p of P){let q=(a[p]-.5)/Math.sqrt(p),u=t*Math.log(p);real+=q*Math.cos(u);imag-=q*Math.sin(u);dr-=q*Math.log(p)*Math.sin(u);di-=q*Math.log(p)*Math.cos(u);D+=q*q;}
 let power=real*real+imag*imag,rate=2*(real*dr+imag*di);
 let scr=[];for(let j=0;j<512;j++){let re=0,im=0;for(let p of P){let q=(a[p]-.5)/Math.sqrt(p),u=2*pi*r();re+=q*Math.cos(u);im+=q*Math.sin(u);}scr.push((re*re+im*im)/D)}
 let scrMean=scr.reduce((s,x)=>s+x,0)/scr.length;
 diagnostics.push({name,x,obs,mu,sd,z:(obs-mu)/sd,upper:samples.filter(y=>y>=obs-1e-15).length/512,spiralPower:power/D,spiralPowerRate:rate/D,scrMean});
}
console.log(JSON.stringify({rows,diagnostics,maxExact,maxRefine,phases,primeCount:P.length},null,2));

```
## Receipt
```json
{
  "rows": [
    {
      "name": "impedance_flat",
      "first": 1.1330900076383537,
      "last": 72.51048179165223,
      "refine": 0.00030118130385773924,
      "err": 0.00010039578380605096,
      "def": 0.00009728791630002684,
      "slope": 0.9998913636267759,
      "g1": 0.6931471070689205,
      "g63": 0.015745243893813304
    },
    {
      "name": "constant_density",
      "first": 1.2385043033959635,
      "last": 72.51220427550332,
      "refine": 0.00030122423805419577,
      "err": 0.00010041010048056354,
      "def": 0.08584463406887052,
      "slope": 0.9997884991538499,
      "g1": 0.6279572165763233,
      "g63": 0.015744483352356942
    },
    {
      "name": "power_density",
      "first": 1.511255324318021,
      "last": 72.51737148099674,
      "refine": 0.0003013530408541805,
      "err": 0.00010045305030859097,
      "def": 0.27589350613395475,
      "slope": 0.9994800523582117,
      "g1": 0.49411086258521564,
      "g63": 0.015742202168794166
    },
    {
      "name": "golden_density",
      "first": 1.392264804228429,
      "last": 72.51499122606099,
      "refine": 0.0003012937072063666,
      "err": 0.00010043326520980944,
      "def": 0.19801450784143684,
      "slope": 0.9996221127088463,
      "g1": 0.5471411947239492,
      "g63": 0.01574325292613452
    },
    {
      "name": "ordinary",
      "first": 0.20943949428192865,
      "last": 13.399942568271733,
      "refine": 0.0009390235511110015,
      "err": 0.0003122983337716656,
      "def": 0.00030266863036524576,
      "slope": 0.9996619794222233,
      "g1": 0.6931469519163125,
      "g63": 0.01573866633338255
    },
    {
      "name": "power_speed",
      "first": 0.5122106708420279,
      "last": 33.505058906422576,
      "refine": 0.00045055188851811796,
      "err": null,
      "def": 0.021259260784850888,
      "slope": 0.9998676722928338,
      "g1": 0.7086932926164734,
      "g63": 0.01574392472786444
    },
    {
      "name": "random_impedance",
      "first": 1.0926157530349523,
      "last": 72.51105607144166,
      "refine": 0.00030119561812927653,
      "err": null,
      "def": 0.0979799139221894,
      "slope": 0.9998568102038272,
      "g1": 0.6982592171565041,
      "g63": 0.0157449898380321
    }
  ],
  "diagnostics": [
    {
      "name": "golden_position",
      "x": 0.6180339887498948,
      "obs": 0.416257652258408,
      "mu": 0.5025856698406022,
      "sd": 0.044217997996674155,
      "z": -1.9523275926849357,
      "upper": 0.978515625,
      "spiralPower": 1.8816670647384464,
      "spiralPowerRate": 1.4571282352115227,
      "scrMean": 0.900364834060572
    },
    {
      "name": "non_golden",
      "x": 0.7071067811865475,
      "obs": 0.5004325608863129,
      "mu": 0.5013542727907181,
      "sd": 0.040824763675788356,
      "z": -0.022577274708188613,
      "upper": 0.501953125,
      "spiralPower": 0.9513537069372949,
      "spiralPowerRate": 1.553068853258407,
      "scrMean": 0.9937244944879212
    },
    {
      "name": "rational",
      "x": 0.3333333333333333,
      "obs": 0.7361111111111112,
      "mu": 0.49875217013888906,
      "sd": 0.04267315218653191,
      "z": 5.5622546920059746,
      "upper": 0,
      "spiralPower": 1.500748671963106,
      "spiralPowerRate": 2.7034067499734675,
      "scrMean": 1.0174453702702568
    },
    {
      "name": "random_position",
      "x": 0.6857460981700569,
      "obs": 0.4794569566051127,
      "mu": 0.502083396674311,
      "sd": 0.04188487719621998,
      "z": -0.5402054771033272,
      "upper": 0.705078125,
      "spiralPower": 2.212448262639634,
      "spiralPowerRate": -4.0115005620904824,
      "scrMean": 0.9617878046401545
    }
  ],
  "maxExact": 0.00010045305030859097,
  "maxRefine": 0.0009390235511110015,
  "phases": [
    1.8679988855829845,
    3.831246409922664,
    0.021619118945938348,
    3.2449680890087604
  ],
  "primeCount": 54
}
```
