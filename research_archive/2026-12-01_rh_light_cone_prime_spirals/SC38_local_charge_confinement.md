# SC38 — local angular charge closes the flat escape channel, even at zero net charge

2026-12-03, Spiral Computation lane. Read root AGENTS.md, continuity protocol, research state and protocol excerpts, shared BOARD through M35, SPIRAL_COMPUTATION tail, and SC37 source at commit b19791bd22a91f115e3f3303ad26fb98b031f1f9. Folder AGENTS absent (404). Previous SC37 microcanonical marginal and escape orbit are the starting point, not independently replayed. Full historical transcripts, other specialists' auxiliary notes, and separate CI/log/registry records not recovered in this run; no old queue or CI claim, no protected edits. User supersedes old assignments. Manager requests autonomous broadband transfer, no two-mode or product array.

## Exact scoped result and physical discriminator

Modify SC37 explicitly (not a claim for its original Hamiltonian): replace real q_i by planar coordinates z_i=(x_i,y_i), with planar conjugate momenta p_i, and remove intersite q-gradient to admit independent local rotations. Keep real receiver u_i, conjugate r_i, connected periodic ring, c>0. Work in nondimensional unit-mass variables with positive quartic and mixed coefficients set to one as a model choice, not fit. Hamiltonian
H=sum_i [ (|p_i|²+r_i²)/2 + |z_i|⁴/4 + u_i²|z_i|²/2 ] + c² u^T L u/2.
No zeta or prime data. L=D^T D. The force on each planar coordinate is -( |z_i|²+u_i² )z_i, so J_i=x_i p_yi-y_i p_xi is separately constant; H is autonomous and conserved. This is a local independent rotation symmetry of the chosen mechanical model, not a demonstrated Gauss-law field theory. Receiver force is -c²Lu_i-|z_i|²u_i. Receiver coupling gives reciprocal energy transfer. Local angular phases themselves are unobservable in u, since rotations of z and p at fixed radial data are exact symmetries.

Let w_i=|J_i|, Q=sum w_i, U=mean(u), v=u-U1. C=w^T L^+ w/(2c²), nonnegative, finite for fixed connected graph. Cauchy-Schwarz and AM-GM give |p_i|²/2 + u_i²|z_i|²/2 >= |u_i| |J_i|. Thus
H >= sum w_i |u_i| + c² v^T L v/2 >= Q|U| + sign(U) w^T v + c² v^T L v/2 >= Q|U|-C.
The last step completes the square on 1-perp, using L^+ as inverse there. For U=0 choose sign zero; same stated bound holds. Every finite-energy trajectory in any nonzero local-charge sector is confined: |U| <= (E+C)/Q and |v_i| <= sqrt(2E (L^+)ii)/c, hence all u_i bounded. Quartic potential bounds all z_i and kinetic energy bounds all momenta. The energy surface with fixed charges is closed and bounded, hence compact. In particular J alternating equal positive/negative has zero total charge but Q>0 and C=0, giving |U|<=E/Q. This distinguishes local conserved charges from net charge. In all-zero sector exact invariant z=p=0, u uniform, r uniform gives arbitrary linear escape as in SC37. No generic ergodicity or stationary measure asserted.

Sharpness in the large collective-displacement regime: define E_min(U) as infimum of H at fixed U and fixed individual charges. For large |U| take v=-sign(U)L^+w/c² so every u_i has the sign of U; set |z_i|²=w_i/|u_i|, purely angular p with J_i, r_i=0; at w_i=0 set z_i=p_i=0. This achieves the lower-bound energy plus sum w_i²/(4u_i²). Therefore
0 <= E_min(U) - (Q|U|-C) <= sum_i w_i²/(4u_i²) = O(|U|^-2).
The upper-trial residual times U² tends to sum w_i²/4; this is NOT a claim that the true minimum has this second-order coefficient. The leading slope Q and intercept -C are exact. Charge creates a linearly rising effective energy barrier, not a prescribed receiver mass. Measurable discriminator: prepare alternating independently measured angular momenta in rotating mechanical cells coupled through a common receiver; compare quasistatic minimum energy versus collective displacement against identically zero local charges and against equal net charge with different Q. Restore physical masses and coefficients before quantitative comparison; nondimensional model only. Independent local charge symmetry is essential; intersite planar transport breaks it. No critical zeta line, arithmetic-specific law or spectral selection follows.

## Executed numerical certificate (local JS sandbox, no CI)

36 analytic lower/constructive upper bracket checks, 34 autonomous Verlet trajectories on 8/16 cells; seed 20261203. Golden, power, flat and random charge and radial envelope controls; zero-charge controls, equal total energy, both aligned and randomized preparation angles/radial momentum signs. Initial receiver uniform, stationary, so nonuniform receiver kinetic + gradient energy starts at zero. All final assertions succeeded. Maximum relative energy drift 0.0000051083294896336895; max local charge error 7.965850201685498e-15; max relative discrepancy of scaled upper-trial residual at U=128 from its limiting coefficient 0.0024716668152000576; single timestep refinement of peak nonuniform receiver energy fraction changed by 0.00008587501707135736. N=16 charged aligned random preparation reached 0.54946667872782, golden 0.49550414629026474. The random-vs-golden comparison is descriptive, not an ensemble significance test. Uniform aligned symmetry control cannot generate nonuniform receiver energy (roundoff only).

Limitations: random amplitudes freshly drawn per trajectory, not fully paired; angular phases alone are a symmetry and the preparation-angle controls also change radial momentum signs/magnitudes, so they are NOT a pure angular phase scramble. Same total energy does not imply same radial/angular energy partition. Sampled maxima are finite-time estimates, one refinement only, no rigorous error intervals; bounds use instantaneous numerical H. Charge values, profiles and couplings investigator-selected. Trial brackets are not actual numerical optimization of E_min. No spectral/RH inference. No literature-priority claim (ordinary centrifugal confinement). Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped bound and asymptote; P1 OPEN. 

Executed reproducible source:

~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;let seed=20261203;
 function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
 const sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length;
 function charge(N,profile,scale=.075){let a=Array.from({length:N},(_,i)=>profile==="golden"?phi**(2*(i+.5)/N-1):profile==="power"? .5+2*((i+.5)/N)**2:profile==="random"?.5+rnd():1);let avg=mean(a);return a.map((x,i)=>scale*x/avg*(i%2?-1:1))}
 function inv(j){let N=j.length,w=j.map(Math.abs),v=w.map(()=>0);for(let k=1;k<N;k++){let R=0,I=0,theta=2*Math.PI*k/N,lam=4*Math.sin(theta/2)**2;for(let i=0;i<N;i++){R+=w[i]*Math.cos(theta*i);I-=w[i]*Math.sin(theta*i)}for(let i=0;i<N;i++)v[i]+=(R*Math.cos(theta*i)-I*Math.sin(theta*i))/(N*lam)}return v}
 function bracket(j,c,U){let N=j.length,w=j.map(Math.abs),Q=sum(w),z=inv(j),C=sum(z.map((a,i)=>a*w[i]))/(2*c*c),v=z.map(a=>-Math.sign(U)*a/(c*c)),u=v.map(a=>a+U);if(u.some(x=>x*U<=0))throw Error("not tail");let lower=Q*Math.abs(U)-C,upper=sum(u.map((x,i)=>w[i]*Math.abs(x)+w[i]**2/(4*x*x)))+.5*c*c*sum(v.map((a,i)=>(v[(i+1)%N]-a)**2));let excess=sum(u.map((x,i)=>w[i]**2/(4*x*x)));if(Math.abs(upper-lower-excess)>1e-10)throw Error("trial mismatch");return {N,c,U,Q,C,lower,upper,scaledGap:(upper-lower)*U*U,limit:sum(w.map(x=>x*x))/4}}
 let br=[];for(let N of [4,8,16])for(let profile of ["flat","golden","power","random"]){let j=charge(N,profile);for(let U of [8,32,128])br.push({profile,...bracket(j,1,U)})}
 function dyn(j,profile,phases,dt=.004,T=80){
  let N=j.length,c=1, x=[],y=[],p=[],s=[],u=new Array(N).fill(.2),r=new Array(N).fill(0),fx=[],fy=[],fu=[],a=[],b=[];
  for(let i=0;i<N;i++){let t=(i+.5)/N,A=profile==="golden"?.65*phi**(t-.5):profile==="power"?.5+.4*t*t:profile==="random"?.5+.4*rnd():.65;let angle=phases[i];x[i]=A*Math.cos(angle);y[i]=A*Math.sin(angle);p[i]=-j[i]*Math.sin(angle)/A;s[i]=j[i]*Math.cos(angle)/A;a[i]=Math.cos(2*Math.PI*phases[i]/(2*Math.PI));b[i]=Math.sin(angle)}
  function energy(){let E=0;for(let i=0;i<N;i++){let R=x[i]**2+y[i]**2;E+=.5*(p[i]**2+s[i]**2+r[i]**2+c*c*(u[(i+1)%N]-u[i])**2+R*u[i]**2)+.25*R*R}return E}
  let Ebase=energy(),target=N*.25;let radial=Array.from({length:N},(_,i)=>Math.cos(phases[i]+.3));let amp=Math.sqrt(2*(target-Ebase)/sum(radial.map(x=>x*x)));if(!Number.isFinite(amp))throw Error("energy");
  for(let i=0;i<N;i++){p[i]+=amp*radial[i]*a[i];s[i]+=amp*radial[i]*b[i]}
  let Q=sum(j.map(Math.abs)),z=inv(j),C=sum(z.map((v,i)=>v*Math.abs(j[i])))/(2*c*c),E0=energy(),bound=Q?(E0+C)/Q:null;
  function force(){for(let i=0;i<N;i++){let R=x[i]**2+y[i]**2,coef=R+u[i]**2;fx[i]=-coef*x[i];fy[i]=-coef*y[i];fu[i]=c*c*(u[(i+1)%N]+u[(i+N-1)%N]-2*u[i])-R*u[i]}}
  let drift=0,jerr=0,maxU=0,peak=0,steps=Math.round(T/dt);
  force();for(let k=1;k<=steps;k++){for(let i=0;i<N;i++){p[i]+=.5*dt*fx[i];s[i]+=.5*dt*fy[i];r[i]+=.5*dt*fu[i];x[i]+=dt*p[i];y[i]+=dt*s[i];u[i]+=dt*r[i]}force();for(let i=0;i<N;i++){p[i]+=.5*dt*fx[i];s[i]+=.5*dt*fy[i];r[i]+=.5*dt*fu[i]}
  if(k%20===0||k===steps){let E=energy(),U=mean(u),R=mean(r);drift=Math.max(drift,Math.abs(E/E0-1));maxU=Math.max(maxU,Math.abs(U));for(let i=0;i<N;i++)jerr=Math.max(jerr,Math.abs(x[i]*s[i]-y[i]*p[i]-j[i]));let nonuniform=.5*sum(u.map((v,i)=>(r[i]-R)**2+c*c*(u[(i+1)%N]-v)**2));peak=Math.max(peak,nonuniform/E0);if(Q&&Q*Math.abs(U)>E+C+1e-10)throw Error("bound violation");}}
  if(drift>1e-3||jerr>1e-10||Math.abs(E0-target)>1e-12)throw Error(JSON.stringify({drift,jerr,E0,target}));
  return {N,profile,Q,net:sum(j),E0,bound,dt,T,drift,jerr,maxU,peakNonuniformReceiverFraction:peak}
 }
 let rows=[];for(let N of [8,16])for(let profile of ["flat","golden","power","random"]){let j=charge(N,profile),ph=Array.from({length:N},()=>2*Math.PI*rnd());for(let scramble of [false,true])for(let charged of [false,true]){let phases=scramble?ph:new Array(N).fill(0);rows.push({scramble,charged,...dyn(charged?j:j.map(()=>0),profile,phases)})}}
 let j=Array.from({length:8},(_,i)=>i%2?-.075:.075),ph=j.map((_,i)=>2*Math.PI*i/j.length);for(let dt of [.004,.002])rows.push({refine:true,...dyn(j,"flat",ph,dt)});
 return {br,rows,summary:{brackets:br.length,trajectories:rows.length,maxDrift:Math.max(...rows.map(x=>x.drift)),maxChargeError:Math.max(...rows.map(x=>x.jerr)),maxTailRelativeGapError:Math.max(...br.filter(x=>x.U===128).map(x=>Math.abs(x.scaledGap/x.limit-1))),refineDifference:Math.abs(rows.at(-1).peakNonuniformReceiverFraction-rows.at(-2).peakNonuniformReceiverFraction)}}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Raw second execution receipt (same seed; first execution printed matching summary):

~~~json
{
  "br": [
    {
      "profile": "flat",
      "N": 4,
      "c": 1,
      "U": 8,
      "Q": 0.3,
      "C": 1.0833355937178202e-34,
      "lower": 2.4,
      "upper": 2.400087890625,
      "scaledGap": 0.005625000000009095,
      "limit": 0.005625
    },
    {
      "profile": "flat",
      "N": 4,
      "c": 1,
      "U": 32,
      "Q": 0.3,
      "C": 1.0833355937178202e-34,
      "lower": 9.6,
      "upper": 9.600005493164062,
      "scaledGap": 0.005624999999781721,
      "limit": 0.005625
    },
    {
      "profile": "flat",
      "N": 4,
      "c": 1,
      "U": 128,
      "Q": 0.3,
      "C": 1.0833355937178202e-34,
      "lower": 38.4,
      "upper": 38.40000034332275,
      "scaledGap": 0.005624999990686774,
      "limit": 0.005625
    },
    {
      "profile": "golden",
      "N": 4,
      "c": 1,
      "U": 8,
      "Q": 0.3,
      "C": 0.0003582790947413254,
      "lower": 2.3996417209052585,
      "upper": 2.399735948242755,
      "scaledGap": 0.006030549599785218,
      "limit": 0.006023594304007177
    },
    {
      "profile": "golden",
      "N": 4,
      "c": 1,
      "U": 32,
      "Q": 0.3,
      "C": 0.0003582790947413254,
      "lower": 9.59964172090526,
      "upper": 9.599647605014708,
      "scaledGap": 0.006025328075338621,
      "limit": 0.006023594304007177
    },
    {
      "profile": "golden",
      "N": 4,
      "c": 1,
      "U": 128,
      "Q": 0.3,
      "C": 0.0003582790947413254,
      "lower": 38.39964172090526,
      "upper": 38.39964208858271,
      "scaledGap": 0.006024027359671891,
      "limit": 0.006023594304007177
    },
    {
      "profile": "power",
      "N": 4,
      "c": 1,
      "U": 8,
      "Q": 0.3,
      "C": 0.0012490869247626002,
      "lower": 2.3987509130752374,
      "upper": 2.3988607848417796,
      "scaledGap": 0.007031793058700941,
      "limit": 0.007005569758948136
    },
    {
      "profile": "power",
      "N": 4,
      "c": 1,
      "U": 32,
      "Q": 0.3,
      "C": 0.0012490869247626002,
      "lower": 9.598750913075238,
      "upper": 9.598757760828887,
      "scaledGap": 0.007012099737039534,
      "limit": 0.007005569758948136
    },
    {
      "profile": "power",
      "N": 4,
      "c": 1,
      "U": 128,
      "Q": 0.3,
      "C": 0.0012490869247626002,
      "lower": 38.39875091307523,
      "upper": 38.398751340760825,
      "scaledGap": 0.007007200736552477,
      "limit": 0.007005569758948136
    },
    {
      "profile": "random",
      "N": 4,
      "c": 1,
      "U": 8,
      "Q": 0.29999999999999993,
      "C": 0.00022187209836208412,
      "lower": 2.3997781279016372,
      "upper": 2.399871286638157,
      "scaledGap": 0.00596215913725473,
      "limit": 0.005958450592739358
    },
    {
      "profile": "random",
      "N": 4,
      "c": 1,
      "U": 32,
      "Q": 0.29999999999999993,
      "C": 0.00022187209836208412,
      "lower": 9.599778127901637,
      "upper": 9.599783947605143,
      "scaledGap": 0.005959376390819671,
      "limit": 0.005958450592739358
    },
    {
      "profile": "random",
      "N": 4,
      "c": 1,
      "U": 128,
      "Q": 0.29999999999999993,
      "C": 0.00022187209836208412,
      "lower": 38.39977812790163,
      "upper": 38.39977849159072,
      "scaledGap": 0.005958682158961892,
      "limit": 0.005958450592739358
    },
    {
      "profile": "flat",
      "N": 8,
      "c": 1,
      "U": 8,
      "Q": 0.6,
      "C": 1.0014835710813626e-32,
      "lower": 4.8,
      "upper": 4.80017578125,
      "scaledGap": 0.01125000000001819,
      "limit": 0.011249999999999998
    },
    {
      "profile": "flat",
      "N": 8,
      "c": 1,
      "U": 32,
      "Q": 0.6,
      "C": 1.0014835710813626e-32,
      "lower": 19.2,
      "upper": 19.200010986328124,
      "scaledGap": 0.011249999999563443,
      "limit": 0.011249999999999998
    },
    {
      "profile": "flat",
      "N": 8,
      "c": 1,
      "U": 128,
      "Q": 0.6,
      "C": 1.0014835710813626e-32,
      "lower": 76.8,
      "upper": 76.8000006866455,
      "scaledGap": 0.011249999981373549,
      "limit": 0.011249999999999998
    },
    {
      "profile": "golden",
      "N": 8,
      "c": 1,
      "U": 8,
      "Q": 0.5999999999999999,
      "C": 0.0020922249793266824,
      "lower": 4.797907775020672,
      "upper": 4.798097333301371,
      "scaledGap": 0.012131729964721671,
      "limit": 0.012090672822048378
    },
    {
      "profile": "golden",
      "N": 8,
      "c": 1,
      "U": 32,
      "Q": 0.5999999999999999,
      "C": 0.0020922249793266824,
      "lower": 19.19790777502067,
      "upper": 19.197919592249963,
      "scaledGap": 0.012100842795916833,
      "limit": 0.012090672822048378
    },
    {
      "profile": "golden",
      "N": 8,
      "c": 1,
      "U": 128,
      "Q": 0.5999999999999999,
      "C": 0.0020922249793266824,
      "lower": 76.79790777502066,
      "upper": 76.79790851313157,
      "scaledGap": 0.012093209195882082,
      "limit": 0.012090672822048378
    },
    {
      "profile": "power",
      "N": 8,
      "c": 1,
      "U": 8,
      "Q": 0.6,
      "C": 0.007369938291067959,
      "lower": 4.792630061708932,
      "upper": 4.792853524712958,
      "scaledGap": 0.014301632257627261,
      "limit": 0.014144464213323724
    },
    {
      "profile": "power",
      "N": 8,
      "c": 1,
      "U": 32,
      "Q": 0.6,
      "C": 0.007369938291067959,
      "lower": 19.192630061708932,
      "upper": 19.192643912578607,
      "scaledGap": 0.014183290546498029,
      "limit": 0.014144464213323724
    },
    {
      "profile": "power",
      "N": 8,
      "c": 1,
      "U": 128,
      "Q": 0.6,
      "C": 0.007369938291067959,
      "lower": 76.79263006170893,
      "upper": 76.7926309256092,
      "scaledGap": 0.014154142001643777,
      "limit": 0.014144464213323724
    },
    {
      "profile": "random",
      "N": 8,
      "c": 1,
      "U": 8,
      "Q": 0.6,
      "C": 0.0008487965804470224,
      "lower": 4.7991512034195525,
      "upper": 4.799340681114453,
      "scaledGap": 0.012126572473619035,
      "limit": 0.012107627467801158
    },
    {
      "profile": "random",
      "N": 8,
      "c": 1,
      "U": 32,
      "Q": 0.6,
      "C": 0.0008487965804470224,
      "lower": 19.199151203419554,
      "upper": 19.199163031871972,
      "scaledGap": 0.012112335276469821,
      "limit": 0.012107627467801158
    },
    {
      "profile": "random",
      "N": 8,
      "c": 1,
      "U": 128,
      "Q": 0.6,
      "C": 0.0008487965804470224,
      "lower": 76.79915120341956,
      "upper": 76.7991519424822,
      "scaledGap": 0.012108802329748869,
      "limit": 0.012107627467801158
    },
    {
      "profile": "flat",
      "N": 16,
      "c": 1,
      "U": 8,
      "Q": 1.1999999999999997,
      "C": 1.0538688655686955e-30,
      "lower": 9.599999999999998,
      "upper": 9.600351562499998,
      "scaledGap": 0.02250000000003638,
      "limit": 0.022500000000000003
    },
    {
      "profile": "flat",
      "N": 16,
      "c": 1,
      "U": 32,
      "Q": 1.1999999999999997,
      "C": 1.0538688655686955e-30,
      "lower": 38.39999999999999,
      "upper": 38.40002197265625,
      "scaledGap": 0.022500000006402843,
      "limit": 0.022500000000000003
    },
    {
      "profile": "flat",
      "N": 16,
      "c": 1,
      "U": 128,
      "Q": 1.1999999999999997,
      "C": 1.0538688655686955e-30,
      "lower": 153.59999999999997,
      "upper": 153.600001373291,
      "scaledGap": 0.022500000428408384,
      "limit": 0.022500000000000003
    },
    {
      "profile": "golden",
      "N": 16,
      "c": 1,
      "U": 8,
      "Q": 1.2000000000000002,
      "C": 0.015068144190160846,
      "lower": 9.58493185580984,
      "upper": 9.585314811020652,
      "scaledGap": 0.02450913349196071,
      "limit": 0.024203205698707816
    },
    {
      "profile": "golden",
      "N": 16,
      "c": 1,
      "U": 32,
      "Q": 1.2000000000000002,
      "C": 0.015068144190160846,
      "lower": 38.384931855809846,
      "upper": 38.38495556386073,
      "scaledGap": 0.0242770441036555,
      "limit": 0.024203205698707816
    },
    {
      "profile": "golden",
      "N": 16,
      "c": 1,
      "U": 128,
      "Q": 1.2000000000000002,
      "C": 0.015068144190160846,
      "lower": 153.58493185580986,
      "upper": 153.58493333417297,
      "scaledGap": 0.02422150131314993,
      "limit": 0.024203205698707816
    },
    {
      "profile": "power",
      "N": 16,
      "c": 1,
      "U": 8,
      "Q": 1.2,
      "C": 0.05338552056766236,
      "lower": 9.546614479432337,
      "upper": 9.54707606652213,
      "scaledGap": 0.029541573746769245,
      "limit": 0.028355407691724954
    },
    {
      "profile": "power",
      "N": 16,
      "c": 1,
      "U": 32,
      "Q": 1.2,
      "C": 0.05338552056766236,
      "lower": 38.34661447943233,
      "upper": 38.34664244710883,
      "scaledGap": 0.028638900730584282,
      "limit": 0.028355407691724954
    },
    {
      "profile": "power",
      "N": 16,
      "c": 1,
      "U": 128,
      "Q": 1.2,
      "C": 0.05338552056766236,
      "lower": 153.54661447943232,
      "upper": 153.54661621438672,
      "scaledGap": 0.02842549281194806,
      "limit": 0.028355407691724954
    },
    {
      "profile": "random",
      "N": 16,
      "c": 1,
      "U": 8,
      "Q": 1.2,
      "C": 0.005661660391430745,
      "lower": 9.59433833960857,
      "upper": 9.594726162757185,
      "scaledGap": 0.024820681511414477,
      "limit": 0.024713948518466984
    },
    {
      "profile": "random",
      "N": 16,
      "c": 1,
      "U": 32,
      "Q": 1.2,
      "C": 0.005661660391430745,
      "lower": 38.39433833960857,
      "upper": 38.394362499881254,
      "scaledGap": 0.02474011923186481,
      "limit": 0.024713948518466984
    },
    {
      "profile": "random",
      "N": 16,
      "c": 1,
      "U": 128,
      "Q": 1.2,
      "C": 0.005661660391430745,
      "lower": 153.59433833960856,
      "upper": 153.59433984842565,
      "scaledGap": 0.02472045924514532,
      "limit": 0.024713948518466984
    }
  ],
  "rows": [
    {
      "scramble": false,
      "charged": false,
      "N": 8,
      "profile": "flat",
      "Q": 0,
      "net": 0,
      "E0": 2,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000005108329478309415,
      "jerr": 0,
      "maxU": 0.4874949991000431,
      "peakNonuniformReceiverFraction": 6.162975822039155e-33
    },
    {
      "scramble": false,
      "charged": true,
      "N": 8,
      "profile": "flat",
      "Q": 0.6,
      "net": 0,
      "E0": 2.0000000000000004,
      "bound": 3.3333333333333344,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004957491797963343,
      "jerr": 1.304512053934559e-15,
      "maxU": 0.4726857161383941,
      "peakNonuniformReceiverFraction": 6.1629758220391534e-33
    },
    {
      "scramble": true,
      "charged": false,
      "N": 8,
      "profile": "flat",
      "Q": 0,
      "net": 0,
      "E0": 2.0000000000000004,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004082159922980111,
      "jerr": 7.688294445529209e-15,
      "maxU": 0.502784080722098,
      "peakNonuniformReceiverFraction": 0.5212876987923081
    },
    {
      "scramble": true,
      "charged": true,
      "N": 8,
      "profile": "flat",
      "Q": 0.6,
      "net": 0,
      "E0": 2,
      "bound": 3.3333333333333335,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004065073885950454,
      "jerr": 6.2727600891321345e-15,
      "maxU": 0.461227760973107,
      "peakNonuniformReceiverFraction": 0.394807386636738
    },
    {
      "scramble": false,
      "charged": false,
      "N": 8,
      "profile": "golden",
      "Q": 0,
      "net": 0,
      "E0": 1.9999999999999998,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004465429006117461,
      "jerr": 0,
      "maxU": 0.607027446808835,
      "peakNonuniformReceiverFraction": 0.4192732553365945
    },
    {
      "scramble": false,
      "charged": true,
      "N": 8,
      "profile": "golden",
      "Q": 0.5999999999999999,
      "net": -0.03604742176507919,
      "E0": 2.0000000000000004,
      "bound": 3.3368203749655456,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004338221588850999,
      "jerr": 3.247402347028583e-15,
      "maxU": 0.6909882352753978,
      "peakNonuniformReceiverFraction": 0.37708616592599936
    },
    {
      "scramble": true,
      "charged": false,
      "N": 8,
      "profile": "golden",
      "Q": 0,
      "net": 0,
      "E0": 2.0000000000000004,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004055168697947309,
      "jerr": 7.327471962526033e-15,
      "maxU": 0.47982896442099393,
      "peakNonuniformReceiverFraction": 0.3843185373319024
    },
    {
      "scramble": true,
      "charged": true,
      "N": 8,
      "profile": "golden",
      "Q": 0.5999999999999999,
      "net": -0.03604742176507919,
      "E0": 2,
      "bound": 3.3368203749655447,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000036805277703333417,
      "jerr": 3.2057689836051395e-15,
      "maxU": 0.5920866663207738,
      "peakNonuniformReceiverFraction": 0.4994095619985376
    },
    {
      "scramble": false,
      "charged": false,
      "N": 8,
      "profile": "power",
      "Q": 0,
      "net": 0,
      "E0": 2.0000000000000004,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004052924568398453,
      "jerr": 0,
      "maxU": 0.5968809539113965,
      "peakNonuniformReceiverFraction": 0.2618564257062927
    },
    {
      "scramble": false,
      "charged": true,
      "N": 8,
      "profile": "power",
      "Q": 0.6,
      "net": -0.06442953020134229,
      "E0": 2.0000000000000004,
      "bound": 3.3456165638184476,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003944805119671102,
      "jerr": 6.966649479522857e-15,
      "maxU": 0.5473264193298231,
      "peakNonuniformReceiverFraction": 0.26987760687993917
    },
    {
      "scramble": true,
      "charged": false,
      "N": 8,
      "profile": "power",
      "Q": 0,
      "net": 0,
      "E0": 2,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003826902137626931,
      "jerr": 2.4841240175987878e-15,
      "maxU": 0.3896303726072575,
      "peakNonuniformReceiverFraction": 0.3391842042440566
    },
    {
      "scramble": true,
      "charged": true,
      "N": 8,
      "profile": "power",
      "Q": 0.6,
      "net": -0.06442953020134229,
      "E0": 1.9999999999999998,
      "bound": 3.3456165638184463,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000037178010714455922,
      "jerr": 4.399258735077183e-15,
      "maxU": 0.3891891409029212,
      "peakNonuniformReceiverFraction": 0.3433680382115127
    },
    {
      "scramble": false,
      "charged": false,
      "N": 8,
      "profile": "random",
      "Q": 0,
      "net": 0,
      "E0": 2,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004067895099879593,
      "jerr": 0,
      "maxU": 0.5942099910343871,
      "peakNonuniformReceiverFraction": 0.41371128016921876
    },
    {
      "scramble": false,
      "charged": true,
      "N": 8,
      "profile": "random",
      "Q": 0.6,
      "net": 0.06904496812452907,
      "E0": 2,
      "bound": 3.338156439389882,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003819689149864303,
      "jerr": 3.4833247397614286e-15,
      "maxU": 0.5420574888186408,
      "peakNonuniformReceiverFraction": 0.4685747060744561
    },
    {
      "scramble": true,
      "charged": false,
      "N": 8,
      "profile": "random",
      "Q": 0,
      "net": 0,
      "E0": 1.9999999999999993,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004715533194588062,
      "jerr": 7.716050021144838e-15,
      "maxU": 0.36444558967666424,
      "peakNonuniformReceiverFraction": 0.22603290521346567
    },
    {
      "scramble": true,
      "charged": true,
      "N": 8,
      "profile": "random",
      "Q": 0.6,
      "net": 0.06904496812452907,
      "E0": 2,
      "bound": 3.338156439389882,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003944346228745843,
      "jerr": 6.411537967210279e-15,
      "maxU": 0.3506217290639182,
      "peakNonuniformReceiverFraction": 0.2495773443924885
    },
    {
      "scramble": false,
      "charged": false,
      "N": 16,
      "profile": "flat",
      "Q": 0,
      "net": 0,
      "E0": 3.9999999999999996,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000051083294896336895,
      "jerr": 0,
      "maxU": 0.4874949991000354,
      "peakNonuniformReceiverFraction": 2.4651903288156624e-32
    },
    {
      "scramble": false,
      "charged": true,
      "N": 16,
      "profile": "flat",
      "Q": 1.1999999999999997,
      "net": 0,
      "E0": 4,
      "bound": 3.333333333333334,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000049574917997396994,
      "jerr": 2.5951463200613034e-15,
      "maxU": 0.4726857161383942,
      "peakNonuniformReceiverFraction": 2.465190328815662e-32
    },
    {
      "scramble": true,
      "charged": false,
      "N": 16,
      "profile": "flat",
      "Q": 0,
      "net": 0,
      "E0": 3.9999999999999996,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003904882673877452,
      "jerr": 6.38378239159465e-15,
      "maxU": 0.46021693564433624,
      "peakNonuniformReceiverFraction": 0.41765120530549826
    },
    {
      "scramble": true,
      "charged": true,
      "N": 16,
      "profile": "flat",
      "Q": 1.1999999999999997,
      "net": 0,
      "E0": 4,
      "bound": 3.333333333333334,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000037889644235455933,
      "jerr": 4.649058915617843e-15,
      "maxU": 0.3790479275905879,
      "peakNonuniformReceiverFraction": 0.32322743582856195
    },
    {
      "scramble": false,
      "charged": false,
      "N": 16,
      "profile": "golden",
      "Q": 0,
      "net": 0,
      "E0": 3.9999999999999987,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004459645326360118,
      "jerr": 0,
      "maxU": 0.7164620163345742,
      "peakNonuniformReceiverFraction": 0.5312492068305669
    },
    {
      "scramble": false,
      "charged": true,
      "N": 16,
      "profile": "golden",
      "Q": 1.2000000000000002,
      "net": -0.036080008810480596,
      "E0": 3.9999999999999987,
      "bound": 3.345890120158466,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004331434668047862,
      "jerr": 4.690692279041286e-15,
      "maxU": 0.6312799444957384,
      "peakNonuniformReceiverFraction": 0.49550414629026474
    },
    {
      "scramble": true,
      "charged": false,
      "N": 16,
      "profile": "golden",
      "Q": 0,
      "net": 0,
      "E0": 4.000000000000001,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000032618900160930053,
      "jerr": 4.9682480351975755e-15,
      "maxU": 0.32936177200812977,
      "peakNonuniformReceiverFraction": 0.32147652643584534
    },
    {
      "scramble": true,
      "charged": true,
      "N": 16,
      "profile": "golden",
      "Q": 1.2000000000000002,
      "net": -0.036080008810480596,
      "E0": 4,
      "bound": 3.3458901201584665,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000031383651164507143,
      "jerr": 4.649058915617843e-15,
      "maxU": 0.4407397209351495,
      "peakNonuniformReceiverFraction": 0.44861452815288944
    },
    {
      "scramble": false,
      "charged": false,
      "N": 16,
      "profile": "power",
      "Q": 0,
      "net": 0,
      "E0": 3.999999999999999,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004034752054238311,
      "jerr": 0,
      "maxU": 0.6757220951585265,
      "peakNonuniformReceiverFraction": 0.4366069513067938
    },
    {
      "scramble": false,
      "charged": true,
      "N": 16,
      "profile": "power",
      "Q": 1.2,
      "net": -0.06432160804020098,
      "E0": 3.999999999999999,
      "bound": 3.377821267139718,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003927115983293206,
      "jerr": 4.093947403305265e-15,
      "maxU": 0.45300143663780673,
      "peakNonuniformReceiverFraction": 0.3407831795612826
    },
    {
      "scramble": true,
      "charged": false,
      "N": 16,
      "profile": "power",
      "Q": 0,
      "net": 0,
      "E0": 4.000000000000001,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003651799317827553,
      "jerr": 4.246603069191224e-15,
      "maxU": 0.3842563922881329,
      "peakNonuniformReceiverFraction": 0.4300760785208315
    },
    {
      "scramble": true,
      "charged": true,
      "N": 16,
      "profile": "power",
      "Q": 1.2,
      "net": -0.06432160804020098,
      "E0": 4,
      "bound": 3.3778212671397188,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003532395467464866,
      "jerr": 6.439293542825908e-15,
      "maxU": 0.4396711092685578,
      "peakNonuniformReceiverFraction": 0.4055771033418258
    },
    {
      "scramble": false,
      "charged": false,
      "N": 16,
      "profile": "random",
      "Q": 0,
      "net": 0,
      "E0": 3.9999999999999982,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004229207933859058,
      "jerr": 0,
      "maxU": 0.5901717332964072,
      "peakNonuniformReceiverFraction": 0.4721222912766538
    },
    {
      "scramble": false,
      "charged": true,
      "N": 16,
      "profile": "random",
      "Q": 1.2,
      "net": -0.005034119145354787,
      "E0": 3.9999999999999996,
      "bound": 3.3375233428221973,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000003984358562636459,
      "jerr": 3.2890357104520263e-15,
      "maxU": 0.5319678343091644,
      "peakNonuniformReceiverFraction": 0.54946667872782
    },
    {
      "scramble": true,
      "charged": false,
      "N": 16,
      "profile": "random",
      "Q": 0,
      "net": 0,
      "E0": 4,
      "bound": null,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000027599270353562133,
      "jerr": 4.0245584642661925e-15,
      "maxU": 0.4534295436875577,
      "peakNonuniformReceiverFraction": 0.36842972464884893
    },
    {
      "scramble": true,
      "charged": true,
      "N": 16,
      "profile": "random",
      "Q": 1.2,
      "net": -0.005034119145354787,
      "E0": 4.000000000000003,
      "bound": 3.3375233428222004,
      "dt": 0.004,
      "T": 80,
      "drift": 0.0000034676507916220345,
      "jerr": 7.965850201685498e-15,
      "maxU": 0.33532949158804853,
      "peakNonuniformReceiverFraction": 0.23808799002280778
    },
    {
      "refine": true,
      "N": 8,
      "profile": "flat",
      "Q": 0.6,
      "net": 0,
      "E0": 1.9999999999999996,
      "bound": 3.3333333333333326,
      "dt": 0.004,
      "T": 80,
      "drift": 0.000004242135082765941,
      "jerr": 4.85722573273506e-15,
      "maxU": 0.5742521875296245,
      "peakNonuniformReceiverFraction": 0.5096338637085484
    },
    {
      "refine": true,
      "N": 8,
      "profile": "flat",
      "Q": 0.6,
      "net": 0,
      "E0": 1.9999999999999996,
      "bound": 3.3333333333333326,
      "dt": 0.002,
      "T": 80,
      "drift": 0.0000010680122468631481,
      "jerr": 4.676814491233472e-15,
      "maxU": 0.5743136801905433,
      "peakNonuniformReceiverFraction": 0.5097197387256197
    }
  ],
  "summary": {
    "brackets": 36,
    "trajectories": 34,
    "maxDrift": 0.0000051083294896336895,
    "maxChargeError": 7.965850201685498e-15,
    "maxTailRelativeGapError": 0.0024716668152000576,
    "refineDifference": 0.00008587501707135736
  }
}
~~~

RESUME HERE / manager handoff: independently audit local versus global conservation, completion of square, and upper-trial construction. Next test allowing planar transport with only global charge conserved: quantify whether neutral counterrotating states can reach the uncharged escape channel under reciprocal wave dynamics, rather than imposing charge profiles or sweeping golden envelopes again. No user notification warranted; no new fundamental physics established. Prior archives, gates, shared board and schedules unchanged.
