# SC37 — flat-channel phase-space confinement and its exact moment threshold

2026-12-03, Spiral Computation lane. Preflight root AGENTS 8db0201d, continuity 61459cfd, BOARD M34 blob 82f66b32, SPIRAL_COMPUTATION b5cf0ec0, SC36 commit 64779a20be17d8b404aa3a1854024333374eaf14 and SC36 file ddf634d8 read. Folder AGENTS absent (404). User redirects to independent physics, no old queues, gates, workflows, schedule or manager board edits. Full historical transcripts and other specialists' separate notes not recovered; SC36 receipt not independently rerun. New owned file only. SC36 asked whether amplitude distributions arise dynamically; first determine whether stationary closed-system ensembles even exist and have finite observable moments. Prior-work distinction: SC36 phase mixing is for imposed distributions of independent cells; this calculation concerns the interacting flat channel and microcanonical shell. Related but not identical flat-direction convergence mechanisms in matrix integrals: https://arxiv.org/abs/hep-th/9902113 and https://arxiv.org/abs/hep-th/0101071 . No literature-priority claim.

## Exact physical prediction

Use SC36 Hamiltonian on a periodic connected ring of N cells, unit masses and dimensionless time/coordinates, H=K+V with K=(||p||²+||r||²)/2 and V=c²(||Dq||²+||Du||²)/2+sum(q_i^4/4+q_i²u_i²/2), c>0. Optional control adds m²||u||²/2. No primes, log frequencies, golden constants or zeta modes enter H. D is forward periodic difference; L=D^T D, including the two directed bonds for N=2. Use U=mean(u), v=u-U1 in 1-perp, du=sqrt(N)dU dv. A fixed energy E>0 is independently prescribed. Define unnormalized microcanonical marginal F_E(U)=sqrt(N)(2pi)^N/Gamma(N) times integral over q,v of (E-V)_+^(N-1); for N=1 the power zero means indicator V<E. This follows by integrating delta(E-H) over 2N momenta. No ergodicity assumption.

For m=0 and any fixed E, let B=sqrt(2E max_i (L^+)ii)/c, zero for N=1. On V<=E, c² v^T L v<=2E, hence |v_i|<=B by Cauchy-Schwarz on the positive subspace. Set z=|U|q. For |U|>2B, the cross potential bounds ||z||²/8, so z is uniformly bounded and v is in a fixed ellipsoid. In these variables V converges uniformly on that compact set to Q=(||z||²+c² v^T L v)/2. Jacobian |U|^-N. Dominated convergence (for N=1 the ellipsoid boundary has measure zero) gives

F_E(U) ~ C(E,N,c) |U|^-N,
C(E,N,c)=sqrt(N) (2pi)^((4N-1)/2) E^((4N-3)/2) / [Gamma((4N-1)/2) c^(N-1) sqrt(det'(L))].

Derivation of coefficient: integrate the delta shell of the quadratic form in D=4N-1 coordinates (2N momenta, N z, N-1 scaled v), using the sphere area 2pi^(D/2)/Gamma(D/2) times (2E)^((D-2)/2). det' is product of positive eigenvalues; empty product 1. F_E locally bounded because q is confined by sum q_i^4 and v by the positive Laplacian. Thus the total shell measure is finite iff N>1. For N>=2 the normalized stationary shell has finite absolute moment E_micro |U|^s for s>=0 iff s<N-1. At s=N-1 the divergence is logarithmic. In particular N=2 has infinite mean absolute amplitude, N=3 has infinite variance despite bounded conserved energy, N>=4 has finite variance. This is a geometric phase-space threshold, not RH or sigma=1/2. In the independent c=0 case, each cell has an infinite flat-channel sublevel phase volume; for finite N the shell likewise diverges by restricting all other coordinates to a positive-volume compact low-energy region and integrating one cell's 1/|U| shell tail over the remaining positive energy. Any m>0 gives the deterministic cutoff |U|<=sqrt(2E/N)/m, independently of phases. Physical units: m is the receiver's angular frequency in unit-mass coordinates, c a coupling frequency, and E is energy; restore masses in the cutoff denominator. The canonical measure was not needed.

Conservation does not guarantee confinement of each trajectory even when N>=2. Exact invariant plane q=p=0 and uniform u,r gives U(t)=U(0)+mean(r)t at m=0, with fixed positive kinetic energy and no restoring force. This zero-measure orbit is a counterexample to universal boundedness, not to normalizability, and does not prove generic escape or lack of almost-everywhere ergodicity. At m>0 this plane becomes a harmonic oscillator. Physical test: vary connected cell count N at calibrated stiffness and energy, compare the shell histogram of collective receiver displacement and its truncated moments with a small positive receiver pinning stiffness. A finite run cannot certify infinite moments; prepare a microcanonical ensemble independently or establish mixing before interpreting time histograms. The threshold depends on number of transverse confining directions, not arithmetic. No RH claim.

## Executed certificate

Local JS sandbox, 19 independent Monte Carlo integral configurations (30000 draws each) and 34 autonomous Verlet trajectories. The Monte Carlo ratio compares the full interacting shell marginal with the derived leading coefficient times |U|^-N, not a fitted slope. Let a=1-B/U>0; on support V>=a² Q for U>B. Generate a uniform direction in D=4N-1 by normalized independent Gaussian variables; take its first d=2N-1 coordinates times sqrt(2E), producing the reference marginal proportional to (E-Q)^(N-1). Rescale spatial coordinates by 1/a so the proposal covers the actual support; ratio weight is a^-d [(1-V/E)/(1-Q_ref/E)]_+^(N-1), zero outside support. This is bounded by a^-d because V>=Q_ref. Report empirical standard error from independent pseudorandom draws, not a rigorous confidence enclosure. N=1 handles zero exponent separately. Dynamics uses matched total energy N/4, golden, power, flat, random amplitudes, with aligned or independently randomized approximate initial phases. Random controls not fully paired; initial phase sampling is not uniform on the exact nonlinear orbit. Pinning control and exact escape initial state. Numerical tolerance is a diagnostic, not a parameter fit. Finite trajectories are not equilibrium samples and no convergence to equilibrium inferred. All final assertions succeeded. No CI claim, no lab experiment, no gauge-invariant field identification. No fundamental-law discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped marginal and deterministic bounds, OPEN for ergodicity and arithmetic emergence.

Executed source:

~~~javascript
function experiment(){
 let seed=20261203;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
 function gauss(){return Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd())}
 const phi=(1+Math.sqrt(5))/2;
 function mc(N,c,U,M=30000){
  const E=1,d=2*N-1,D=4*N-1;
  // Orthogonal real Fourier eigenvectors of ring Laplacian, except constant mode.
  let basis=[],lam=[];
  for(let k=1;k<=Math.floor(N/2);k++){
   let ny=2*k===N,fac=Math.sqrt((ny?1:2)/N);
   basis.push(Array.from({length:N},(_,i)=>fac*Math.cos(2*Math.PI*k*i/N)));lam.push(4*Math.sin(Math.PI*k/N)**2);
   if(!ny){basis.push(Array.from({length:N},(_,i)=>fac*Math.sin(2*Math.PI*k*i/N)));lam.push(lam.at(-1))}
  }
  // bound max |v_i| <= sqrt(2E * (L^+)ii)/c
  const B=Math.sqrt(2*E*lam.reduce((s,x)=>s+1/x,0)/N)/c,a=1-B/U;
  if(a<=0)throw Error("invalid tail region");
  let sum=0,sq=0,maxWeight=0;
  for(let j=0;j<M;j++){
   let g=Array.from({length:D},gauss),norm=Math.hypot(...g),y=g.slice(0,d).map(x=>x*Math.sqrt(2*E)/norm),r2=y.reduce((s,x)=>s+x*x,0)/(2*E);
   let v=new Array(N).fill(0),z=y.slice(N-1).map(x=>x/a);
   for(let k=0;k<N-1;k++)for(let i=0;i<N;i++)v[i]+=basis[k][i]*y[k]/(a*c*Math.sqrt(lam[k]));
   let V=0;
   for(let i=0;i<N;i++){let j=(i+1)%N,w=z[i]/U;V+=.5*c*c*((v[j]-v[i])**2+((z[j]-z[i])/U)**2)+.25*w**4+.5*z[i]**2*(1+v[i]/U)**2}
   let weight=a**(-d)*Math.max(0,(1-V/E)/(1-r2))**(N-1);
   // for N=1 the exponent is zero, so check support separately
   if(V>=E)weight=0;
   if(!Number.isFinite(weight)||weight>a**(-d)*(1+1e-8))throw Error("bad weight");
   sum+=weight;sq+=weight*weight;maxWeight=Math.max(maxWeight,weight)
  }
  let mean=sum/M,se=Math.sqrt(Math.max(0,sq/M-mean*mean)/(M-1));
  return {N,c,U,B,M,ratio:mean,se,maxWeight}
 }
 const mcRows=[];
 for(let N of [1,2,3,4,8])for(let U of [16,64,256])mcRows.push(mc(N,1,U));
 for(let c of [.5,2])for(let U of [64,256])mcRows.push(mc(4,c,U));
 function dyn(N,c,m,profile,scramble,dt=.005,T=100){
  let q=new Float64Array(N),u=new Float64Array(N),p=new Float64Array(N),r=new Float64Array(N),f=new Float64Array(N),h=new Float64Array(N);
  for(let i=0;i<N;i++){let x=(i+.5)/N,A=profile==="golden"?phi**(2*x-1):profile==="power"?(.6+1.2*x*x):profile==="random"?(.6+.8*rnd()):1;let angle=scramble?2*Math.PI*rnd():0;q[i]=A*Math.cos(angle);p[i]=A*A*Math.sin(angle)/Math.sqrt(2);u[i]=.1*(2*rnd()-1);r[i]=.1*(2*rnd()-1)}
  if(profile==="escape"){q.fill(0);p.fill(0);u.fill(0);r.fill(1)}
  function energy(){let E=0;for(let i=0;i<N;i++){let j=(i+1)%N;E+=.5*(p[i]**2+r[i]**2+c*c*((q[j]-q[i])**2+(u[j]-u[i])**2)+m*m*u[i]**2+u[i]**2*q[i]**2)+q[i]**4/4}return E}
  // Match total energy by scaling all coordinates/momenta equally; H(s)=A s²+B s⁴.
  let B=0;for(let i=0;i<N;i++)B+=q[i]**4/4+.5*u[i]**2*q[i]**2;let A=energy()-B,target=N/4,z=2*target/(A+Math.sqrt(A*A+4*B*target));
  for(let i=0;i<N;i++){q[i]*=Math.sqrt(z);u[i]*=Math.sqrt(z);p[i]*=Math.sqrt(z);r[i]*=Math.sqrt(z)}
  function force(){for(let i=0;i<N;i++){let j=(i+1)%N,k=(i+N-1)%N;f[i]=c*c*(q[j]+q[k]-2*q[i])-q[i]**3-u[i]**2*q[i];h[i]=c*c*(u[j]+u[k]-2*u[i])-u[i]*q[i]**2-m*m*u[i]}}
  let E0=energy(),drift=0,maxU=0,late=0,ns=0,finalU=0,initialP=r.reduce((s,x)=>s+x,0)/N;force();
  for(let k=1;k<=Math.round(T/dt);k++){
   for(let i=0;i<N;i++){p[i]+=.5*dt*f[i];r[i]+=.5*dt*h[i];q[i]+=dt*p[i];u[i]+=dt*r[i]}force();for(let i=0;i<N;i++){p[i]+=.5*dt*f[i];r[i]+=.5*dt*h[i]}
   if(k%20===0||k===Math.round(T/dt)){finalU=u.reduce((s,x)=>s+x,0)/N;maxU=Math.max(maxU,Math.abs(finalU));drift=Math.max(drift,Math.abs(energy()/E0-1));if(k*dt>=T/2){late+=finalU**2;ns++}}
  }
  if(!Number.isFinite(drift)||drift>.003)throw Error(JSON.stringify({N,c,m,profile,drift}));
  if(m&&maxU>Math.sqrt(2*E0/N)/m+1e-3)throw Error("mass bound");
  if(profile==="escape"&&m===0&&Math.abs(finalU-T*initialP)>1e-8)throw Error("escape");
  return {N,c,m,profile,scramble,dt,T,E0,drift,maxU,rmsLate:Math.sqrt(late/ns),finalU,initialP}
 }
 const rows=[];
 for(let N of [3,8])for(let m of [0,.25])for(let profile of ["flat","golden","power","random"])for(let s of [false,true])rows.push(dyn(N,1,m,profile,s));
 for(let m of [0,.25])rows.push(dyn(3,1,m,"escape",false));
 if(mcRows.filter(x=>x.U===256).some(x=>Math.abs(x.ratio-1)>.025+5*x.se))throw Error("tail limit");
 return {mcRows,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Raw receipt:

~~~json
{
  "mcRows": [
    {
      "N": 1,
      "c": 1,
      "U": 16,
      "B": 0,
      "M": 30000,
      "ratio": 1,
      "se": 0,
      "maxWeight": 1
    },
    {
      "N": 1,
      "c": 1,
      "U": 64,
      "B": 0,
      "M": 30000,
      "ratio": 1,
      "se": 0,
      "maxWeight": 1
    },
    {
      "N": 1,
      "c": 1,
      "U": 256,
      "B": 0,
      "M": 30000,
      "ratio": 1,
      "se": 0,
      "maxWeight": 1
    },
    {
      "N": 2,
      "c": 1,
      "U": 16,
      "B": 0.5,
      "M": 30000,
      "ratio": 0.9926185308462944,
      "se": 0.0009160366600501561,
      "maxWeight": 1.0999049419555653
    },
    {
      "N": 2,
      "c": 1,
      "U": 64,
      "B": 0.5,
      "M": 30000,
      "ratio": 0.9995130751966769,
      "se": 0.000294070062990864,
      "maxWeight": 1.0238067978462402
    },
    {
      "N": 2,
      "c": 1,
      "U": 256,
      "B": 0.5,
      "M": 30000,
      "ratio": 0.9998858730159772,
      "se": 0.0000918863921519839,
      "maxWeight": 1.0058787419633193
    },
    {
      "N": 3,
      "c": 1,
      "U": 16,
      "B": 0.6666666666666667,
      "M": 30000,
      "ratio": 0.9874352681879369,
      "se": 0.001274820492124465,
      "maxWeight": 1.2357867129516873
    },
    {
      "N": 3,
      "c": 1,
      "U": 64,
      "B": 0.6666666666666667,
      "M": 30000,
      "ratio": 0.9990324900328139,
      "se": 0.00036983229368683945,
      "maxWeight": 1.053563960325888
    },
    {
      "N": 3,
      "c": 1,
      "U": 256,
      "B": 0.6666666666666667,
      "M": 30000,
      "ratio": 0.9997738475633713,
      "se": 0.00009845413437774892,
      "maxWeight": 1.0130176517795753
    },
    {
      "N": 4,
      "c": 1,
      "U": 16,
      "B": 0.7905694150420949,
      "M": 30000,
      "ratio": 0.9861272911763225,
      "se": 0.0016263435487516844,
      "maxWeight": 1.4091291788931217
    },
    {
      "N": 4,
      "c": 1,
      "U": 64,
      "B": 0.7905694150420949,
      "M": 30000,
      "ratio": 0.9995266301029205,
      "se": 0.0004505048559624342,
      "maxWeight": 1.0899984446465822
    },
    {
      "N": 4,
      "c": 1,
      "U": 256,
      "B": 0.7905694150420949,
      "M": 30000,
      "ratio": 0.9999979478502609,
      "se": 0.00011662787865556101,
      "maxWeight": 1.0214408358435543
    },
    {
      "N": 8,
      "c": 1,
      "U": 16,
      "B": 1.14564392373896,
      "M": 30000,
      "ratio": 0.9732878713104529,
      "se": 0.003142263010389875,
      "maxWeight": 2.7014338054818334
    },
    {
      "N": 8,
      "c": 1,
      "U": 64,
      "B": 1.14564392373896,
      "M": 30000,
      "ratio": 0.997604374622257,
      "se": 0.0008410155708989203,
      "maxWeight": 1.2822861285076068
    },
    {
      "N": 8,
      "c": 1,
      "U": 256,
      "B": 1.14564392373896,
      "M": 30000,
      "ratio": 0.9997177716898419,
      "se": 0.0002181985138310538,
      "maxWeight": 1.0624095514624612
    },
    {
      "N": 4,
      "c": 0.5,
      "U": 64,
      "B": 1.5811388300841898,
      "M": 30000,
      "ratio": 0.9988609786363353,
      "se": 0.0008702311652434285,
      "maxWeight": 1.1896740454304764
    },
    {
      "N": 4,
      "c": 0.5,
      "U": 256,
      "B": 1.5811388300841898,
      "M": 30000,
      "ratio": 0.9999841222247957,
      "se": 0.00023174002283175778,
      "maxWeight": 1.043514113148606
    },
    {
      "N": 4,
      "c": 2,
      "U": 64,
      "B": 0.39528470752104744,
      "M": 30000,
      "ratio": 0.9960216394930244,
      "se": 0.00025478424145250174,
      "maxWeight": 1.043477657445423
    },
    {
      "N": 4,
      "c": 2,
      "U": 256,
      "B": 0.39528470752104744,
      "M": 30000,
      "ratio": 0.9997251023284398,
      "se": 0.00006132920993581372,
      "maxWeight": 1.0107485797719622
    }
  ],
  "rows": [
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "flat",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.000008270632902207531,
      "maxU": 0.16087894091888047,
      "rmsLate": 0.07530726380899977,
      "finalU": 0.08135032969393703,
      "initialP": -0.01718197659780744
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "flat",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.000012003447085962016,
      "maxU": 0.0703858082791024,
      "rmsLate": 0.036282709379023045,
      "finalU": -0.03138926017332094,
      "initialP": -0.010210691067866833
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "golden",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000004,
      "drift": 0.00001800571384302785,
      "maxU": 0.08525530804736363,
      "rmsLate": 0.03144781408892408,
      "finalU": 0.0518495877309448,
      "initialP": 0.012959420291016287
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "golden",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7499999999999998,
      "drift": 0.000010007966301572857,
      "maxU": 0.12773027503106948,
      "rmsLate": 0.07433433071261698,
      "finalU": -0.10042133513933708,
      "initialP": -0.037118961882663636
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "power",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.000021015414790936937,
      "maxU": 0.1373076828233531,
      "rmsLate": 0.0532996875108876,
      "finalU": 0.1344910667041349,
      "initialP": -0.005510585874384702
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "power",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.0000192584479087321,
      "maxU": 0.06655406783249679,
      "rmsLate": 0.04470067687882812,
      "finalU": -0.028081309029155427,
      "initialP": 0.01779432517531483
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "random",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7499999999999999,
      "drift": 0.000014897161946247905,
      "maxU": 0.13221071684205052,
      "rmsLate": 0.04548913041354325,
      "finalU": -0.047278868262250445,
      "initialP": 0.014207587698203608
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "random",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.75,
      "drift": 0.000013720522124671675,
      "maxU": 0.17583541861074223,
      "rmsLate": 0.06392811281290718,
      "finalU": 0.0738502757995854,
      "initialP": 0.0456705644878087
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "flat",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.75,
      "drift": 0.000008255686001157336,
      "maxU": 0.4180249422933809,
      "rmsLate": 0.16660891468330116,
      "finalU": -0.07883183831673916,
      "initialP": 0.022801349566257456
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "flat",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000001,
      "drift": 0.000017631891729652516,
      "maxU": 0.22348964975952876,
      "rmsLate": 0.13544515222300005,
      "finalU": -0.05603063096676306,
      "initialP": -0.024839452290530566
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "golden",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7499999999999998,
      "drift": 0.00001774817491184688,
      "maxU": 0.3596184904055259,
      "rmsLate": 0.1734988945560621,
      "finalU": 0.10688823879974536,
      "initialP": 0.012720065103212162
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "golden",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.75,
      "drift": 0.000017121707105771655,
      "maxU": 0.16876512127751261,
      "rmsLate": 0.0673586658917131,
      "finalU": -0.15377295030745866,
      "initialP": -0.018558167631384317
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "power",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.00002089065971977444,
      "maxU": 0.3753708034894225,
      "rmsLate": 0.12457124171568898,
      "finalU": -0.35025356775005845,
      "initialP": -0.025172779290310948
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "power",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0.000010961776588103156,
      "maxU": 0.198284363437184,
      "rmsLate": 0.10820774954320693,
      "finalU": 0.1293116454008025,
      "initialP": 0.0008176988651020211
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "random",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.75,
      "drift": 0.000021054632563632936,
      "maxU": 0.37687023980887374,
      "rmsLate": 0.16496642680982548,
      "finalU": -0.12073732063909075,
      "initialP": 0.0028979248509564334
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "random",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000004,
      "drift": 0.0000067611697021074946,
      "maxU": 0.3945249533878907,
      "rmsLate": 0.16323892256520625,
      "finalU": 0.03583185606125735,
      "initialP": -0.04232013589277021
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "flat",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 2.000000000000001,
      "drift": 0.000008458199530325672,
      "maxU": 0.20541090485959498,
      "rmsLate": 0.1021025955518429,
      "finalU": 0.16738249280782785,
      "initialP": 0.029316068764740744
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "flat",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2.0000000000000004,
      "drift": 0.000015910422210052566,
      "maxU": 0.04851793442248256,
      "rmsLate": 0.026364962737570122,
      "finalU": -0.031213169000220524,
      "initialP": 0.005198101241078164
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "golden",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 2,
      "drift": 0.000013823007554814026,
      "maxU": 0.04531555596824628,
      "rmsLate": 0.02342203724192889,
      "finalU": 0.018012973633974427,
      "initialP": -0.0003246184672021637
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "golden",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2.0000000000000004,
      "drift": 0.000016039318703420236,
      "maxU": 0.05910149856221134,
      "rmsLate": 0.03723980668960042,
      "finalU": -0.052479466008801795,
      "initialP": 0.016664456000334237
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "power",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 2,
      "drift": 0.000016437540988567534,
      "maxU": 0.15054834642494602,
      "rmsLate": 0.06316237939729194,
      "finalU": -0.08408857185102454,
      "initialP": -0.021391269709126755
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "power",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2.0000000000000004,
      "drift": 0.000013223830805708658,
      "maxU": 0.05954556497191119,
      "rmsLate": 0.03299635862894037,
      "finalU": 0.04153030988705982,
      "initialP": 0.020605588706880652
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "random",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999993,
      "drift": 0.00001327264479333845,
      "maxU": 0.12157673755789321,
      "rmsLate": 0.04823088393073219,
      "finalU": -0.006635583590286426,
      "initialP": -0.012603036171038935
    },
    {
      "N": 8,
      "c": 1,
      "m": 0,
      "profile": "random",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2.0000000000000004,
      "drift": 0.000019069381356318083,
      "maxU": 0.047747418901563976,
      "rmsLate": 0.029176805935117265,
      "finalU": 0.04572379891570748,
      "initialP": 0.01040794722019749
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "flat",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999998,
      "drift": 0.000008490922286052971,
      "maxU": 0.42342933119642084,
      "rmsLate": 0.17229834741075062,
      "finalU": -0.25787744892390385,
      "initialP": -0.03303529057441894
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "flat",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2.0000000000000004,
      "drift": 0.00001993030962699205,
      "maxU": 0.12263937124723846,
      "rmsLate": 0.0592842487082058,
      "finalU": -0.08652880496187357,
      "initialP": -0.0004518709854569675
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "golden",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999998,
      "drift": 0.000013972107718696058,
      "maxU": 0.35969039572932926,
      "rmsLate": 0.1455760294306204,
      "finalU": 0.1461425538588186,
      "initialP": -0.03450895804297978
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "golden",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999998,
      "drift": 0.000010357652790005112,
      "maxU": 0.18127476885860477,
      "rmsLate": 0.09244618845585462,
      "finalU": 0.02373236969007277,
      "initialP": -0.0048893962054444295
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "power",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999996,
      "drift": 0.000016289610765829465,
      "maxU": 0.33681824753439094,
      "rmsLate": 0.06968084489587317,
      "finalU": -0.09349754423416327,
      "initialP": 0.01758513869309288
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "power",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2,
      "drift": 0.000015903075927026222,
      "maxU": 0.19935808414237124,
      "rmsLate": 0.097303085075796,
      "finalU": 0.05746730651090897,
      "initialP": -0.02140762571853316
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "random",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 1.9999999999999998,
      "drift": 0.00001156454157358322,
      "maxU": 0.38616374794634145,
      "rmsLate": 0.1048081695995985,
      "finalU": -0.3812544838164782,
      "initialP": -0.014025021027663065
    },
    {
      "N": 8,
      "c": 1,
      "m": 0.25,
      "profile": "random",
      "scramble": true,
      "dt": 0.005,
      "T": 100,
      "E0": 2,
      "drift": 0.000022544790177936314,
      "maxU": 0.03977489595480516,
      "rmsLate": 0.024429963963432288,
      "finalU": 0.017877204757018116,
      "initialP": -0.013532464264617832
    },
    {
      "N": 3,
      "c": 1,
      "m": 0,
      "profile": "escape",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 0,
      "maxU": 70.7106781186455,
      "rmsLate": 54.010029932713486,
      "finalU": 70.7106781186455,
      "initialP": 0.7071067811865476
    },
    {
      "N": 3,
      "c": 1,
      "m": 0.25,
      "profile": "escape",
      "scramble": false,
      "dt": 0.005,
      "T": 100,
      "E0": 0.7500000000000002,
      "drift": 3.906196524017247e-7,
      "maxU": 2.8284076998748353,
      "rmsLate": 2.0032349106801983,
      "finalU": -0.3743427900353368,
      "initialP": 0.7071067811865476
    }
  ]
}
~~~

Manager handoff / RESUME HERE: independently audit shell exponent, coefficient, moment threshold and zero-measure escape plane. This is a concrete physical distinction between ensemble stability and trajectory stability, not a novel universal law. Next test whether reciprocal transport with exact conserved local charges removes the flat channel or produces an independent stationary observable (without imposed golden inputs); no repeated envelope sweeps. Prior files and schedules untouched. No routine user notification.
