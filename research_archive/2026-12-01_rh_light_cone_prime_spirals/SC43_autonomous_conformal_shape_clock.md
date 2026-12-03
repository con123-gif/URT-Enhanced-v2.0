# SC43 — autonomous logarithmic shape clock at a conservative separatrix; positive-energy freeze

2026-12-03. Spiral Computation lane; physics-first directive. Preflight read root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, state 9ae17501ea62b37fb6f3b41c9a781b1af49987c8, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461 (relevant excerpts), BOARD d1ba6f1528297c051a4b46eb5f1c80f15999f61c, SPIRAL_COMPUTATION b5cf0ec045a5b69b1d94193f72665477940b01a7, LOG_TIME recent tail and matching topic lines, and SC42 commit 02887b5907f4182214691e8b0e5da427a510286e. SC42 rules out obtaining fixed nonzero log-clock lines from stationary physical-time signals merely by changing coordinates. SC41 ruled out sustained geometric growth of stationary section returns in its specified invariant ensemble. Earlier SC6-style log-coordinate strings used a specified spatial mass profile, not an evolving scale. L28's modified scattering is a different mechanism. M40 board asks for autonomous broadband transfer without prepared two-mode beating; here interacting angular degrees of freedom share a dynamical scale, with no beat drive. Not claiming novelty of conformal mechanics: known angular separation of homogeneous degree -2 Hamiltonians, e.g. https://arxiv.org/abs/1612.00794 section II; classical central inverse-square orbit background https://doi.org/10.1088/1361-6404/ae41f7 . Full historical transcripts, old gate queue/CI and all auxiliary peer files were not recovered. Preserve old research, board, gates, protected workflows and schedules.

## Exact mechanism

Ideal mechanical model: N equal planar rotors/beads, constrained to share radius r (each mass 1/N in dimensionless units), on separate coaxial tracks. The kinetic metric is dr² + (r²/N) sum_i dtheta_i². A time-independent engineered potential V=U(theta)/r² has homogeneous degree -2; no external prescribed expansion, drive or time dependence. Canonical angular momenta l_i=r² theta_dot_i/N. Set w_i=N l_i, C=sum_i w_i²/(2N)+U(theta). Hamiltonian
H=pr²/2+C/r²=E.
The mutual angular torques conserve total angular momentum if U is rotation-invariant. Direct Hamilton equations:
r_dot=pr, pr_dot=2C/r³,
theta_dot_i=w_i/r², w_dot_i=-N partial_i U/r².
The shape energy C is exactly conserved (compute dC/dt, cancellation term by term); E is conserved independently. For any smooth U on the compact angular torus, the shape flow is complete in its internal time tau=int_0^t du/r(u)². In tau, theta'=w, w'=-N grad U; arbitrary interacting shape trajectories are reproduced exactly, not approximated adiabatically. In physical units choose mass M, length R0, time t0; energy M R0²/t0², and C and U have dimensions energy times length²; w in physical convention above is r² theta_dot (length²/time), C= M sum w²/(2N)+U. Below all units set to one.

With r0=1, outward initial radial speed b, the radial moment I=r² has I''=4E and
I(t)=1+2bt+2Et², b²=2(E-C).
For C<0 define a=sqrt(-2C)>0. At E=0 and outward b=a,
r²=1+2at, tau=log(1+2at)/(2a).
This is a genuine autonomous logarithmic clock for the full interacting shape dynamics. No logarithmic potential, time forcing or arithmetic spectral labels were imposed. Nonstationary expansion, not reindexing a stationary physical signal, changes the angular evolution. A shape-time mode exp(i nu tau) therefore appears as exp(i lambda T), T=log(1+2at), lambda=nu/(2a), with physical instantaneous angular frequency lambda/(t+1/(2a)). This holds for periodic shape modes; not a claim that a general chaotic shape trajectory has discrete modes. In a central control U=-g, w_i constant and arbitrary continuous mode slopes follow immediately. Unwrapped spatial angle changes linearly in log radius on this threshold (log r=T/2).

For E>0, b=sqrt(a²+2E)>a, r²=(1+(b+a)t)(1+(b-a)t). Integration gives
tau(t)=log((1+(b+a)t)/(1+(b-a)t))/(2a),
tau_infty=log((b+a)/(b-a))/(2a).
The shape evolution exhausts a finite time; all angles converge to finite unwrapped limits. If U>=-g, then |w_i|<=sqrt(2N(C+g)), so
|theta_i(infty)-theta_i(t)|<=sqrt(2N(C+g)) (tau_infty-tau(t)).
There is a quantitative near-critical crossover t~1/(b-a)~a/E as E goes to zero. For positive E, the angular phase freezes eventually, no persistent fixed nonzero log-time coefficient of any continuous angular readout: it converges to a constant, and its normalized coefficient vanishes by elementary Cesaro averaging. No assumptions of mixing or integrability in shape. E<0: if the outward initial branch exists, I(t) has a positive zero, preceded by a maximum, and the ideal solution hits the singular core in finite physical time; its continuation cannot be inferred. No negative-energy collision numerical test here.

This gives a genuine clock and critical energy mechanism but no natural arithmetic frequency selection. The shift U -> U+d leaves all shape forces and trajectories in tau unchanged while shifting C -> C+d and changing a if radial speed is reset to E=0. Every positive log-clock rate can thus be changed continuously by changing the physical inverse-square radial attraction, without changing the angular interaction dynamics. This is an exact nonuniversality in this family; the shift is NOT an additive constant of the physical Hamiltonian (d/r² is a physical interaction). A physical system might fix the attraction independently; this family alone does not. Critical E=0 is a selected separatrix, not a dynamical attractor, and no link to sigma=1/2, prime residues, zeta zeros or phi is established. Continuous coupling/initial-energy dependence and ordinary conformal mechanics supply the mechanism. The stationary result SC42 is not contradicted.

Physical discriminator: prepare rotors on a low-friction linked radial guide with independently calibrated inverse-square radial and angular potentials and track r, unwrapped theta_i, angular momenta and energy. Compare zero-energy threshold to positive-energy detuning at matched shape initial state and angular Hamiltonian. Predict exactly linear r² vs physical time and a common log-clock chirp at threshold, then finite angular excursion and phase freezing above threshold with bound above. Adjust the separately calibrated central attraction while holding angular interactions fixed and reset radial speed to E=0; log-mode rates must rescale inversely with sqrt(-C). This distinguishes shape dynamics from universal arithmetic frequency selection. In practice engineering V, enforcing the ideal constraint, excluding dissipation and finite radial range are serious limits; negative potential unbounded below at the core, model is not globally stable, and E=0 requires fine preparation. Not an empirical discovery.

## Executed numerical experiment

Local JavaScript execution, direct physical-time RK4 (step sizes chosen from a geometric sampling grid but physical equations evaluated in t), separately evolving shape-only equations on the analytically integrated tau grid, with no prescribed expansion in physical integrator. N=4, U=-g+k sum_i v_i(1-cos(theta_i-theta_(i+1))), g=2, k=.12, C=-.5, r0=1, angular momentum sum w=0 initially. Positive weights v normalized to mean 1. Initial velocities proportional to (1.4,-.8,.3,-.9) with a common factor to match C exactly. Angular potential partitions are not fully matched between different phase/weight preparations. 13 configurations: uniform, golden, geometric non-golden ratio 1.4, generic linear power profile, permuted golden, four random-phase golden and four random-weight controls matched in phase with the respective random-phase golden run. Seed 431203. 3 physical energies E=0,.001,.03; 2 resolutions M=2048,4096; 78 direct trajectories plus independent shape integrations. T from 0 to 10, using a=1, physical time up to (exp(10)-1)/2. No primes or zeta inputs except two fixed post hoc readout probes. The recorded angular kinetic redistribution observable is max_t sum_i |K_i(t)-K_i(0)|/(2(C+g)), K_i=w_i²/(2N); not the fraction of total physical energy transferred or net pairwise flux. Readout powers are normalized finite-window coefficients of exp(i theta_0), not spectral line identification. Finite duration and coarse spectral resolution preclude asymptotic conclusions from them.

All final assertions succeeded. Fine resolution max absolute H drift 1.4735712650093546e-12 (absolute since E=0 included); max C drift 1.751709888253572e-12; max sum w drift 2.1538326677728037e-14; max relative r² discrepancy 1.4294881944820759e-8; max shape state discrepancy vs independently integrated shape system 1.9030878206649504e-8; max final angle change on halving mesh 2.853134208891106e-7. Observed angle increments between T=5 and T=10 never exceeded the speed bound integrated over that interval; max ratio .6953495306184586. Predicted bound on remaining angle excursion after T=10 is .15053469225416832 rad at E=.001 and .0052344183777700256 rad at E=.03, independent of profile. It is an analytic upper bound, not a measurement of infinity.

Zero energy fine-grid rows (configuration, kinetic redistribution, powers at lambda=1, 2pi/log(phi), first zeta ordinate):
```
uniform .13495367016576162 .9579230398709044 .000012003724996901476 .00009448481647284936
golden .16883607901971423 .9608118718225864 .000017211353009576328 .00008425444055576782
nongolden .15501548769903944 .9582263428739086 .000015048897999542093 .00008818208657011935
power .16368707087978754 .9588463143522181 .0000171254432530325 .00008483235717419288
golden-permuted .11496613126616773 .968573993743914 .00002263214296083824 .00007555678654218077
phase0 .2276632570787527 .8621427348340274 3.492475160875718e-7 .00015059397269645577
random0 .4121951415150927 .7775957942741869 .000010249307616766767 .0001849107993499828
phase1 .22345361554410906 .8600169099466043 2.0242430276320908e-7 .00013577840420608692
random1 .2850197360736582 .7910734253736234 .000015555436337605424 .00019515474676715967
phase2 .15015192401960878 .98769233689763 .000048431487145054294 .000047752676059690326
random2 .11191964941409183 .9983072552119048 .00009531351416192332 .000016422617404375366
phase3 .3366829039692906 .8849283615828898 5.233932848989466e-8 .00014634169471751054
random3 .20921176589547033 .8267636597946717 .0000027767459910858397 .0001642308241713684
```
No evidence for special golden or zeta response; no hypothesis test or uncertainty beyond refinement and finite control spread. Random0 has the highest redistribution in this finite sample. The large low-frequency coefficient is due to the selected initial angular velocities; not an emergent universal frequency. Generic radial power exponents were not simulated in this run; the power control is an angular weight profile. A meaningful further control would break radial homogeneity slightly, not sweep angular weights again.

## Reproduction (equivalent standalone JavaScript of executed code)
```javascript
const N=4,g=2,k=.12,C=-.5,a=Math.sqrt(-2*C),phi=(1+Math.sqrt(5))/2;
let seed=431203;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const sum=x=>x.reduce((s,v)=>s+v,0),weights=x=>x.map(v=>v*N/sum(x));
const configs=[["uniform",weights([1,1,1,1]),[.2,1.3,2.5,4.1]],["golden",weights([1,phi,phi**2,phi**3]),[.2,1.3,2.5,4.1]],["nongolden",weights([1,1.4,1.4**2,1.4**3]),[.2,1.3,2.5,4.1]],["power",weights([1,2,3,4]),[.2,1.3,2.5,4.1]],["golden-permuted",weights([phi**2,1,phi**3,phi]),[.2,1.3,2.5,4.1]]];
for(let j=0;j<4;j++){const ph=Array.from({length:N},()=>2*Math.PI*rand());configs.push(["phase"+j,configs[1][1],ph]);configs.push(["random"+j,weights(Array.from({length:N},()=>.2+2*rand())),ph]);}
function pot(th,w){let U=-g,G=Array(N).fill(0);for(let i=0;i<N;i++){let j=(i+1)%N,d=th[i]-th[j];U+=k*w[i]*(1-Math.cos(d));let f=k*w[i]*Math.sin(d);G[i]+=f;G[j]-=f;}return [U,G];}
function rk(y,h,f){const A=f(y),B=f(y.map((v,i)=>v+h*A[i]/2)),D=f(y.map((v,i)=>v+h*B[i]/2)),F=f(y.map((v,i)=>v+h*D[i]));return y.map((v,i)=>v+h*(A[i]+2*B[i]+2*D[i]+F[i])/6);}
function run(cfg,E,M){
 const [name,wt,th]=cfg,b=Math.sqrt(a*a+2*E),v=[1.4,-.8,.3,-.9],scale=Math.sqrt(2*N*(C-pot(th,wt)[0])/sum(v.map(x=>x*x))),w=v.map(x=>x*scale);
 const energy=(th,w)=>sum(w.map(x=>x*x))/(2*N)+pot(th,wt)[0];
 const radial=t=>1+2*b*t+2*E*t*t;
 const tau=t=>E===0?Math.log1p(2*a*t)/(2*a):Math.log1p(2*a*t/(1+(b-a)*t))/(2*a);
 const tauinf=E===0?Infinity:Math.log((b+a)/(b-a))/(2*a);
 const physical=y=>{let [r,p,...z]=y,th=z.slice(0,N),w=z.slice(N),[U,G]=pot(th,wt),c=sum(w.map(x=>x*x))/(2*N)+U;return [p,2*c/r**3,...w.map(x=>x/r**2),...G.map(x=>-N*x/r**2)];};
 const shape=z=>{let th=z.slice(0,N),w=z.slice(N),G=pot(th,wt)[1];return [...w,...G.map(x=>-N*x)];};
 let y=[1,b,...th,...w],z=[...th,...w],t=0,T=0,ed=0,cd=0,jd=0,re=0,ae=0,freeze=0,tailRatio=0;
 let kin0=w.map(x=>x*x/(2*N)),exchange=0,samples=[],timePoints=[];
 for(let j=1;j<=M;j++){
 T=10*j/M;let nt=Math.expm1(T)/(2*a);y=rk(y,nt-t,physical);z=rk(z,tau(nt)-tau(t),shape);t=nt;
 const r=y[0],p=y[1],th=y.slice(2,2+N),w=y.slice(2+N),c=energy(th,w);
 ed=Math.max(ed,Math.abs(p*p/2+c/r**2-E));cd=Math.max(cd,Math.abs(c-C));jd=Math.max(jd,Math.abs(sum(w)));re=Math.max(re,Math.abs(r*r/radial(t)-1));ae=Math.max(ae,...z.map((v,i)=>Math.abs(v-y[i+2])));
 exchange=Math.max(exchange,sum(w.map((v,i)=>Math.abs(v*v/(2*N)-kin0[i])))/(2*(C+g)));
 if(j===M/2)freeze=th[0];if(j===M&&E>0)tailRatio=Math.abs(th[0]-freeze)/(Math.sqrt(2*N*(C+g))*(tau(t)-tau(Math.expm1(5)/(2*a))));
 samples.push(th[0]);timePoints.push(T);}
 let powers=[1,2*Math.PI/Math.log(phi),14.134725141734693].map(l=>{let R=0,I=0;for(let j=0;j<M;j++){let d=samples[j]-l*timePoints[j];R+=Math.cos(d);I+=Math.sin(d);}return (R*R+I*I)/(M*M);});
 let final=y.slice(2,2+N),futureBound=E===0?null:Math.sqrt(2*N*(C+g))*(tauinf-tau(t));
 return {name,E,M,ed,cd,jd,re,ae,exchange,tailRatio,futureBound,final,powers};}
let rows=[];for(let cfg of configs)for(let E of [0,.001,.03])for(let M of [2048,4096])rows.push(run(cfg,E,M));
let fine=rows.filter(x=>x.M===4096),max=k=>Math.max(...fine.map(x=>x[k]));
let refinement=Math.max(...fine.map(x=>{let y=rows.find(y=>y.name===x.name&&y.E===x.E&&y.M===2048);return Math.max(...x.final.map((v,i)=>Math.abs(v-y.final[i])));}));
const receipt={count:rows.length,configurations:configs.length,seed:431203,energy:max("ed"),shapeEnergy:max("cd"),totalAngular:max("jd"),radial:max("re"),shapeMatch:max("ae"),refinement,tailRatio:max("tailRatio"),zeroEnergy:fine.filter(x=>x.E===0).map(x=>[x.name,x.exchange,...x.powers]),positive:fine.filter(x=>x.E>0).map(x=>[x.name,x.E,x.futureBound,x.tailRatio])};
console.log(JSON.stringify(receipt,null,2));
if(!(receipt.energy<1e-6&&receipt.shapeEnergy<1e-5&&receipt.totalAngular<1e-10&&receipt.radial<1e-6&&receipt.shapeMatch<1e-4&&refinement<1e-4&&receipt.tailRatio<=1.000001))throw Error("threshold failed");
```

## RESUME HERE / manager handoff

Scoped exact separation and freeze bound: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested, no CI execution claimed and no old gate changed. Broad P1 OPEN. This is an example of a real autonomous log clock plus critical energy with no arithmetic selection, not a new law of nature or RH proof. Next concrete question: does a physically necessary finite-core or weak non-homogeneous radial interaction select E=0 dynamically or simply terminate the logarithmic regime? Derive an exact or controlled shape-energy leakage equation and test paired initial data, not another golden envelope sweep. Check existing peer work before proceeding. No user notification warranted.
