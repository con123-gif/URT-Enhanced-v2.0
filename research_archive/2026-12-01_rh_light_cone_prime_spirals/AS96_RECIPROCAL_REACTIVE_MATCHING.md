# AS96 — reciprocal reactive matching cannot remove load imbalance — 2026-12-05

Manager handoff, arithmetic spectrum lane. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped theorem and finite simulations. AS95 (9c660dc05104eb2a276d28243d53fb6013c0f57a) established the lossless branching half-exponent is not generic. New hypothesis: autonomous reactive geometry can remove dissipative impedance mismatch. Test a mass-loaded common junction attached to two semi-infinite nondispersive strings (right lead can represent parallel output branches). Their tensions and densities give positive characteristic impedances Z_L,Z_R in kg/s. Normalize with arbitrary reference mass m0, time t0, displacement x0, energy m0*x0^2/t0^2, impedance m0/t0; set Z_L=1. No prime, zeta or golden input, no prescribed time-varying stiffness. A mechanical internal coordinate q changes the positive spring k(q)=k0 exp(lambda tanh q), with positive potential K|q|^r/r. Both coordinates have reciprocal Hamiltonian forces. Initial x,v,q,u=0. Incident traveling velocity f(t); junction velocity v. Reflected velocity v-f; transmitted velocity v. The string traction is 2 Z_L f-(Z_L+Z_R)v. This follows by decomposing the string displacement into left/right traveling waves with continuous displacement at the junction and summing tension forces; outgoing powers are positive Z times velocity squared. Full strings plus junction form a conservative system, with the reduced boundary ODE including the exact outgoing radiation reaction.

Internal energy H=M v^2/2+u^2/2+k(q)x^2/2+K|q|^r/r. Equations x'=v, Mv'=2 Z_L f-(Z_L+Z_R)v-kx, q'=u, u'=-K sign(q)|q|^(r-1)-k'(q)x^2/2. Exact H'=2 Z_L f v-(Z_L+Z_R)v^2. Define I=integral f^2, J=integral v^2 from initial time to any finite t. Zero initial H and nonnegative H imply (Z_L+Z_R) J <= 2 Z_L integral f v <=2 Z_L sqrt(IJ). Hence transmitted fraction Z_R J/(Z_L I) <= 4 Z_L Z_R/(Z_L+Z_R)^2. This is exact for ANY passive internal common-velocity load initially unenergized, including nonlinear conservative geometry and arbitrary positive port count, with Z_R replaced by sum of parallel impedances. Equality requires final H=0 and proportional velocity v=(2Z_L/(Z_L+Z_R)) f almost everywhere. It is attained by the massless bare junction. Stored initial mechanical energy, separately moving output ports, variable transformers, time-dependent exterior line impedances or active driving fall outside this bound. This is a scoped passive-scattering result, not a universal no-go. The exact benchmark for fixed linear junction under monochromatic steady driving is T(omega)=4 Z_L Z_R omega^2/[(k0-M omega^2)^2+(Z_L+Z_R)^2 omega^2]; reactive tuning can change resonance but cannot change the maximum. In a tree one cannot multiply this finite-time bound across all junctions without accounting for incoming returns; this note does not assert that extension.

Experiment: unit input impedance, incident velocity sin^2 envelope times cosine for t in (0,24), scaled so incident energy is 6. Integrate exact reciprocal reduced ODE plus incident/reflected/transmitted energy using RK4 to t=100, dt=.02 and .01. Three load ratios, three frequencies, fixed spring, autonomous quadratic and quartic mechanical restoring controls, 12 deterministic randomized parameter/phase controls. The mechanical stiffness changes dynamically, not via external control. No tuning to RH or measured constants. All configurations use same incident energy. Compare transmission to exact passive bound, energy closure and numerical refinement; max stiffness shift is measured relative to its initial value. No arbitrary time reparameterization is used. No prime statistics tested: no independent arithmetic spectrum emerges in this model. This is a known type of passive-network constraint, no literature novelty claim.

Preflight: read AGENTS.md, leading docs/RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, CI summary and shared BOARD.md leading sections; AS95 source commit retrieved. Board assigns manager sole edit ownership; this append-only handoff is for manager audit, not an edit to BOARD.md. Full auxiliary archive and later board sections not reviewed; no independent CI or laboratory validation. Dedicated physics directive supersedes Cathedral queue. Limitations: ideal semi-infinite strings with no dispersion, point junction common velocity (no true multiport mechanical transformer), finite time and chosen parameters, initially unenergized internal geometry, numerical convergence of transmission checked only for paired time steps. No universal or arithmetic conclusion. Next: independently moving coupled port coordinates can evade common-velocity mismatch bound; test whether reciprocal transformer action selects matching under broad initial conditions, rather than merely possessing a tuned resonant frequency.

## Executed summary (JavaScript)
```json
{
  "configurations": 39,
  "runs": 78,
  "maxClosure": 3.440728610953676e-7,
  "maxRefinement": 1.7454253464777025e-7,
  "maxEnergyMismatch": 6.927791673660977e-14,
  "randomMaxBoundFraction": 0.8818688745630117,
  "triples": [
    {
      "Z": 0.25,
      "wf": 0.5,
      "fixed": 0.08384558871192974,
      "adaptive": 0.25510812947585937,
      "quartic": 0.24570147675595996,
      "bound": 0.64,
      "shift": 1.0214000663331912
    },
    {
      "Z": 0.25,
      "wf": 1.5,
      "fixed": 0.6021876232662328,
      "adaptive": 0.5166892942080393,
      "quartic": 0.4697956689355711,
      "bound": 0.64,
      "shift": 0.4294009259909952
    },
    {
      "Z": 0.25,
      "wf": 3,
      "fixed": 0.14436751417691018,
      "adaptive": 0.14142846920658753,
      "quartic": 0.1293701543522449,
      "bound": 0.64,
      "shift": 0.06472316598953609
    },
    {
      "Z": 1,
      "wf": 0.5,
      "fixed": 0.26318324127406306,
      "adaptive": 0.48894251245546294,
      "quartic": 0.4881872979009944,
      "bound": 1,
      "shift": 0.9073921881463805
    },
    {
      "Z": 1,
      "wf": 1.5,
      "fixed": 0.9748139418083688,
      "adaptive": 0.9405824782712627,
      "quartic": 0.8842846420698973,
      "bound": 1,
      "shift": 0.2939514962435906
    },
    {
      "Z": 1,
      "wf": 3,
      "fixed": 0.42588260682687795,
      "adaptive": 0.42100900202657354,
      "quartic": 0.39341156381957804,
      "bound": 1,
      "shift": 0.04962793257111808
    },
    {
      "Z": 4,
      "wf": 0.5,
      "fixed": 0.4100955311098507,
      "adaptive": 0.4351652194864791,
      "quartic": 0.37824921500093206,
      "bound": 0.64,
      "shift": 1.0317933179958203
    },
    {
      "Z": 4,
      "wf": 1.5,
      "fixed": 0.6372745229262462,
      "adaptive": 0.6366810295528468,
      "quartic": 0.630422599743277,
      "bound": 0.64,
      "shift": 0.08068753686415031
    },
    {
      "Z": 4,
      "wf": 3,
      "fixed": 0.5255135742266439,
      "adaptive": 0.5249080124268957,
      "quartic": 0.5164111221871789,
      "bound": 0.64,
      "shift": 0.016362947861651378
    }
  ]
}
```
## Reproduce (Node.js)
```js
function experiment(){
 const seedRand=(seed)=>()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296};
 function run({Z,wf,phase=0,lam=0,r=2,k0=2,K=1,M=1,kind},dt){
  const dur=24,T=100,steps=Math.round(T/dt);
  const raw=t=>t>0&&t<dur?Math.sin(Math.PI*t/dur)**2*Math.cos(wf*t+phase):0;
  let norm=0;const nn=24000;for(let j=0;j<nn;j++){let z=raw((j+.5)*dur/nn);norm+=z*z*dur/nn}
  const amp=Math.sqrt(6/norm); // normalized incident energy 6, Z_L=1
  const f=t=>amp*raw(t);
  const energy=y=>{let [x,v,q,u]=y;return .5*M*v*v+.5*u*u+.5*k0*Math.exp(lam*Math.tanh(q))*x*x+K*Math.abs(q)**r/r};
  function deriv(t,y){const [x,v,q,u]=y,th=Math.tanh(q),k=k0*Math.exp(lam*th),kp=k*lam*(1-th*th),a=f(t);return [v,(2*a-(1+Z)*v-k*x)/M,u,-K*Math.sign(q)*Math.abs(q)**(r-1)-.5*kp*x*x,a*a,(v-a)**2,Z*v*v]}
  let y=[0,0,0,0,0,0,0],maxClosure=0,maxQ=0,maxShift=0;
  const add=(a,b,c)=>a.map((v,i)=>v+c*b[i]);
  for(let j=0;j<steps;j++){let t=j*dt,A=deriv(t,y),B=deriv(t+dt/2,add(y,A,dt/2)),C=deriv(t+dt/2,add(y,B,dt/2)),D=deriv(t+dt,add(y,C,dt));y=y.map((v,i)=>v+dt*(A[i]+2*B[i]+2*C[i]+D[i])/6);maxClosure=Math.max(maxClosure,Math.abs(y[4]-y[5]-y[6]-energy(y))/6);maxQ=Math.max(maxQ,Math.abs(y[2]));maxShift=Math.max(maxShift,Math.abs(Math.exp(lam*Math.tanh(y[2]))-1));}
  const Ein=y[4],R=y[5]/Ein,Tr=y[6]/Ein,stored=energy(y)/Ein,bound=4*Z/(1+Z)**2;
  if(!(maxClosure<2e-6&&Tr<=bound+1e-6&&Math.abs(Ein-6)<1e-6&&Math.abs(1-R-Tr-stored)<2e-6))throw Error(JSON.stringify({Z,wf,kind,dt,maxClosure,Tr,bound,Ein,stored}));
  return {Tr,R,stored,bound,maxClosure,maxQ,maxShift,Ein};
 }
 let cases=[];
 for(const Z of [.25,1,4])for(const wf of [.5,1.5,3])for(const [kind,lam,r] of [["fixed",0,2],["adaptive",1.25,2],["quarticControl",1.25,4]])cases.push({Z,wf,kind,lam,r});
 const rand=seedRand(72561);for(let j=0;j<12;j++)cases.push({Z:Math.exp(3*(rand()-.5)),wf:.4+2.8*rand(),phase:2*Math.PI*rand(),lam:.3+1.7*rand(),r:j%2?2:4,k0:.6+2.5*rand(),K:.4+1.6*rand(),M:.6+1.2*rand(),kind:"random"});
 const results=cases.map(c=>{let coarse=run(c,.02),fine=run(c,.01);let error=Math.abs(coarse.Tr-fine.Tr);if(error>2e-6)throw Error("refinement "+error);return {c,coarse,fine,error}});
 const triples=[];for(let i=0;i<27;i+=3){let [a,b,c]=results.slice(i,i+3);triples.push({Z:a.c.Z,wf:a.c.wf,fixed:a.fine.Tr,adaptive:b.fine.Tr,quartic:c.fine.Tr,bound:a.fine.bound,shift:b.fine.maxShift})}
 return {results,summary:{configurations:results.length,runs:results.length*2,maxClosure:Math.max(...results.flatMap(x=>[x.coarse.maxClosure,x.fine.maxClosure])),maxRefinement:Math.max(...results.map(x=>x.error)),maxEnergyMismatch:Math.max(...results.map(x=>Math.abs(x.fine.Ein-6))),randomMaxBoundFraction:Math.max(...results.filter(x=>x.c.kind==="random").map(x=>x.fine.Tr/x.fine.bound)),triples}};
}
console.log(JSON.stringify(experiment(),null,2));
```
## Full executed results
```json
[
  {
    "c": {
      "Z": 0.25,
      "wf": 0.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.08384558882080284,
      "R": 0.9161544114082598,
      "stored": 7.05584161539619e-46,
      "bound": 0.64,
      "maxClosure": 2.290653600865747e-10,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.08384558871192974,
      "R": 0.9161544113025734,
      "stored": 7.055833189031946e-46,
      "bound": 0.64,
      "maxClosure": 1.4509372630862965e-11,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000012
    },
    "error": 1.0887310497587066e-10
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 0.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.2551081318828876,
      "R": 0.7110499672371438,
      "stored": 0.03384190759910425,
      "bound": 0.64,
      "maxClosure": 6.829967822789366e-9,
      "maxQ": 1.6924523975673416,
      "maxShift": 1.0214000422916496,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.25510812947585937,
      "R": 0.7110499618246008,
      "stored": 0.03384190915233388,
      "bound": 0.64,
      "maxClosure": 4.562456061100543e-10,
      "maxQ": 1.6924525207087866,
      "maxShift": 1.0214000663331912,
      "Ein": 6.000000000000012
    },
    "error": 2.407028243389675e-9
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 0.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.2457014847387799,
      "R": 0.7069523746545604,
      "stored": 0.04734615123748472,
      "bound": 0.64,
      "maxClosure": 1.1782001615075663e-8,
      "maxQ": 1.5300039091021471,
      "maxShift": 1.634299340123686,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.24570147675595996,
      "R": 0.7069523417875306,
      "stored": 0.04734618228360134,
      "bound": 0.64,
      "maxClosure": 8.71577782168842e-10,
      "maxQ": 1.5301427021258982,
      "maxShift": 1.6342995575026174,
      "Ein": 6.000000000000012
    },
    "error": 7.982819932861318e-9
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 1.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.6021876346913165,
      "R": 0.3978124175758362,
      "stored": 9.784005455884694e-45,
      "bound": 0.64,
      "maxClosure": 5.2267156625216516e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.6021876232662328,
      "R": 0.3978123800189125,
      "stored": 9.783998852566379e-45,
      "bound": 0.64,
      "maxClosure": 3.285149452361081e-9,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000029
    },
    "error": 1.1425083767946376e-8
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 1.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.5166893005274917,
      "R": 0.48312209954994956,
      "stored": 0.00018864298482669054,
      "bound": 0.64,
      "maxClosure": 4.306284926086992e-8,
      "maxQ": 0.48326517424619486,
      "maxShift": 0.4294009224580605,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.5166892942080393,
      "R": 0.4831220655244752,
      "stored": 0.00018864297553806695,
      "bound": 0.64,
      "maxClosure": 2.708072975790334e-9,
      "maxQ": 0.4832651804492211,
      "maxShift": 0.4294009259909952,
      "Ein": 6.000000000000029
    },
    "error": 6.319452405811887e-9
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 1.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.4697956748859359,
      "R": 0.5224676688039788,
      "stored": 0.007736695934322255,
      "bound": 0.64,
      "maxClosure": 3.963389363000521e-8,
      "maxQ": 0.8652380217963587,
      "maxShift": 1.0543970171015595,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.4697956689355711,
      "R": 0.5224676376542899,
      "stored": 0.007736695893837946,
      "bound": 0.64,
      "maxClosure": 2.484049870891495e-9,
      "maxQ": 0.8652579461708723,
      "maxShift": 1.0543970155315434,
      "Ein": 6.000000000000029
    },
    "error": 5.950364756479587e-9
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 3,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.14436753263847488,
      "R": 0.8556326595237557,
      "stored": 2.4064280656449896e-47,
      "bound": 0.64,
      "maxClosure": 1.9216223616528353e-7,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.14436751417691018,
      "R": 0.8556324978608534,
      "stored": 2.4064253944536853e-47,
      "bound": 0.64,
      "maxClosure": 1.2037773075717331e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999981
    },
    "error": 1.8461564693650345e-8
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 3,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.14142848795723162,
      "R": 0.8585716273825842,
      "stored": 7.306923660581942e-8,
      "bound": 0.64,
      "maxClosure": 1.8840905678137815e-7,
      "maxQ": 0.05358138412563639,
      "maxShift": 0.06472315979296017,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.14142846920658753,
      "R": 0.8585714695226586,
      "stored": 7.306924790211219e-8,
      "bound": 0.64,
      "maxClosure": 1.17985023747714e-8,
      "maxQ": 0.05358138944118186,
      "maxShift": 0.06472316598953609,
      "Ein": 5.999999999999981
    },
    "error": 1.8750644092957458e-8
  },
  {
    "c": {
      "Z": 0.25,
      "wf": 3,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.129370173595309,
      "R": 0.8703797533218836,
      "stored": 0.00025024600603121695,
      "bound": 0.64,
      "maxClosure": 1.7292323337133315e-7,
      "maxQ": 0.4687141215788697,
      "maxShift": 0.42099820706974844,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.1293701543522449,
      "R": 0.870379610508552,
      "stored": 0.0002502459448866477,
      "bound": 0.64,
      "maxClosure": 1.0805691470801062e-8,
      "maxQ": 0.4687141287899723,
      "maxShift": 0.42099821129139414,
      "Ein": 5.999999999999981
    },
    "error": 1.924306411438259e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 0.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.2631832415505151,
      "R": 0.736816758714541,
      "stored": 1.0690186967243415e-70,
      "bound": 1,
      "maxClosure": 2.6505835872564767e-10,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.26318324127406306,
      "R": 0.7368167587425601,
      "stored": 1.0690191977325098e-70,
      "bound": 1,
      "maxClosure": 1.662547394651371e-11,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000012
    },
    "error": 2.7645202793635804e-10
  },
  {
    "c": {
      "Z": 1,
      "wf": 0.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.48894251379786674,
      "R": 0.4838229707615721,
      "stored": 0.027234520734527243,
      "bound": 1,
      "maxClosure": 5.38402406916975e-9,
      "maxQ": 1.4550159014741881,
      "maxShift": 0.9073921205159539,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.48894251245546294,
      "R": 0.48382296908762357,
      "stored": 0.027234518798988937,
      "bound": 1,
      "maxClosure": 3.448770528417337e-10,
      "maxQ": 1.4550158906526107,
      "maxShift": 0.9073921881463805,
      "Ein": 6.000000000000012
    },
    "error": 1.3424037992315618e-9
  },
  {
    "c": {
      "Z": 1,
      "wf": 0.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.48818729015234613,
      "R": 0.49426037822936,
      "stored": 0.01755233657173659,
      "bound": 1,
      "maxClosure": 6.503841465388405e-9,
      "maxQ": 1.4193261451640078,
      "maxShift": 1.302433859165688,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.4881872979009944,
      "R": 0.4942603735238005,
      "stored": 0.017552328920859173,
      "bound": 1,
      "maxClosure": 4.1343232541161495e-10,
      "maxQ": 1.4193261363803082,
      "maxShift": 1.3024337166452913,
      "Ein": 6.000000000000012
    },
    "error": 7.74864827857158e-9
  },
  {
    "c": {
      "Z": 1,
      "wf": 1.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.9748139637525451,
      "R": 0.025186070943362636,
      "stored": 5.4742174533616395e-71,
      "bound": 1,
      "maxClosure": 3.469590892157043e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.9748139418083688,
      "R": 0.02518606035749651,
      "stored": 5.4742170692001525e-71,
      "bound": 1,
      "maxClosure": 2.165867546693097e-9,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000029
    },
    "error": 2.1944176364918633e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 1.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.9405824968962093,
      "R": 0.059409891676245115,
      "stored": 0.00000764445246164377,
      "bound": 1,
      "maxClosure": 3.302494106419023e-8,
      "maxQ": 0.2860086699884699,
      "maxShift": 0.29395149401159326,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.9405824782712627,
      "R": 0.05940987933905616,
      "stored": 0.000007644451640530516,
      "bound": 1,
      "maxClosure": 2.061962478118153e-9,
      "maxQ": 0.28600867273004904,
      "maxShift": 0.2939514962435906,
      "Ein": 6.000000000000029
    },
    "error": 1.862494658499969e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 1.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.8842846591583802,
      "R": 0.11294488028394851,
      "stored": 0.002770491843093995,
      "bound": 1,
      "maxClosure": 3.128705119750016e-8,
      "maxQ": 0.7128173732490892,
      "maxShift": 0.7955041259621463,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.8842846420698973,
      "R": 0.11294486796469089,
      "stored": 0.002770491914575074,
      "bound": 1,
      "maxClosure": 1.949245222986525e-9,
      "maxQ": 0.7128222848332523,
      "maxShift": 0.7955041708793746,
      "Ein": 6.000000000000029
    },
    "error": 1.7088482850979858e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 3,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.4258826889214109,
      "R": 0.5741175418103006,
      "stored": 6.404195888925076e-73,
      "bound": 1,
      "maxClosure": 2.3073171367980328e-7,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.42588260682687795,
      "R": 0.5741174075480814,
      "stored": 6.40420212988617e-73,
      "bound": 1,
      "maxClosure": 1.4374961415545906e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999981
    },
    "error": 8.209453294938385e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 3,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.4210090837487601,
      "R": 0.5789911061835268,
      "stored": 3.823339872067918e-8,
      "bound": 1,
      "maxClosure": 2.281656888521586e-7,
      "maxQ": 0.0407439058420148,
      "maxShift": 0.04962793023971668,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.42100900202657354,
      "R": 0.5789909739527543,
      "stored": 3.8233402147280333e-8,
      "bound": 1,
      "maxClosure": 1.4212732266472924e-8,
      "maxQ": 0.04074390780779131,
      "maxShift": 0.04962793257111808,
      "Ein": 5.999999999999981
    },
    "error": 8.172218657342967e-8
  },
  {
    "c": {
      "Z": 1,
      "wf": 3,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.3934116437101579,
      "R": 0.6060710192583649,
      "stored": 0.0005175501978532239,
      "bound": 1,
      "maxClosure": 2.131663910037602e-7,
      "maxQ": 0.4392744182456062,
      "maxShift": 0.4955003432375067,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.39341156381957804,
      "R": 0.6060708992423618,
      "stored": 0.0005175501987382909,
      "bound": 1,
      "maxClosure": 1.3260682596554404e-8,
      "maxQ": 0.43927441969862463,
      "maxShift": 0.4955003434631571,
      "Ein": 5.999999999999981
    },
    "error": 7.9890579873787e-8
  },
  {
    "c": {
      "Z": 4,
      "wf": 0.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.41009553138617916,
      "R": 0.5899044688264615,
      "stored": 8.745788154796486e-33,
      "bound": 0.64,
      "maxClosure": 2.1264424750707265e-10,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.4100955311098507,
      "R": 0.58990446890323,
      "stored": 8.745788128331843e-33,
      "bound": 0.64,
      "maxClosure": 1.3087694537531763e-11,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000012
    },
    "error": 2.7632846011371726e-10
  },
  {
    "c": {
      "Z": 4,
      "wf": 0.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.43516521963809307,
      "R": 0.5303496846712157,
      "stored": 0.034485096306651544,
      "bound": 0.64,
      "maxClosure": 7.354682788710912e-10,
      "maxQ": 0.927174017001679,
      "maxShift": 1.03179316145102,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.4351652194864791,
      "R": 0.5303496846300592,
      "stored": 0.034485095925992,
      "bound": 0.64,
      "maxClosure": 4.6187521400102107e-11,
      "maxQ": 0.9271794969962205,
      "maxShift": 1.0317933179958203,
      "Ein": 6.000000000000012
    },
    "error": 1.5161394362195324e-10
  },
  {
    "c": {
      "Z": 4,
      "wf": 0.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.37824921630287367,
      "R": 0.5600005861385318,
      "stored": 0.06175019705697509,
      "bound": 0.64,
      "maxClosure": 1.1918257862101693e-9,
      "maxQ": 1.1265867968302754,
      "maxShift": 1.7240556908644127,
      "Ein": 6.000000000000019
    },
    "fine": {
      "Tr": 0.37824921500093206,
      "R": 0.5600005867648326,
      "stored": 0.0617501982603305,
      "bound": 0.64,
      "maxClosure": 7.93956382120579e-11,
      "maxQ": 1.1265910506602859,
      "maxShift": 1.724058551935109,
      "Ein": 6.000000000000012
    },
    "error": 1.3019416100767955e-9
  },
  {
    "c": {
      "Z": 4,
      "wf": 1.5,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.6372745391352568,
      "R": 0.3627254755967759,
      "stored": 3.0111720331228364e-35,
      "bound": 0.64,
      "maxClosure": 1.473203703491772e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.6372745229262462,
      "R": 0.3627254779788462,
      "stored": 3.0111720172294757e-35,
      "bound": 0.64,
      "maxClosure": 9.050997402532564e-10,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 6.000000000000029
    },
    "error": 1.620901057819424e-8
  },
  {
    "c": {
      "Z": 4,
      "wf": 1.5,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.6366810456593516,
      "R": 0.3633188767637209,
      "stored": 9.228447061124139e-8,
      "bound": 0.64,
      "maxClosure": 1.4707546797147467e-8,
      "maxQ": 0.0674052681861632,
      "maxShift": 0.08068753682104834,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.6366810295528468,
      "R": 0.36331887906629595,
      "stored": 9.228446467815775e-8,
      "bound": 0.64,
      "maxClosure": 9.036142973854988e-10,
      "maxQ": 0.06740526822384194,
      "maxShift": 0.08068753686415031,
      "Ein": 6.000000000000029
    },
    "error": 1.6106504796553622e-8
  },
  {
    "c": {
      "Z": 4,
      "wf": 1.5,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.6304226154802287,
      "R": 0.36940004883986066,
      "stored": 0.0001773502211317114,
      "bound": 0.64,
      "maxClosure": 1.4541226215974631e-8,
      "maxQ": 0.5010806474893519,
      "maxShift": 0.4393779212409945,
      "Ein": 6.000000000000035
    },
    "fine": {
      "Tr": 0.630422599743277,
      "R": 0.3694000509165284,
      "stored": 0.00017735023294390066,
      "bound": 0.64,
      "maxClosure": 8.927577006288245e-10,
      "maxQ": 0.5010806467921616,
      "maxShift": 0.43937792085713945,
      "Ein": 6.000000000000029
    },
    "error": 1.57369517417294e-8
  },
  {
    "c": {
      "Z": 4,
      "wf": 3,
      "kind": "fixed",
      "lam": 0,
      "r": 2
    },
    "coarse": {
      "Tr": 0.5255137487691786,
      "R": 0.4744864366697912,
      "stored": 3.243638132178193e-38,
      "bound": 0.64,
      "maxClosure": 1.8543897318593088e-7,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.5255135742266439,
      "R": 0.4744864371591302,
      "stored": 3.243638308322699e-38,
      "bound": 0.64,
      "maxClosure": 1.1385781068075388e-8,
      "maxQ": 0,
      "maxShift": 0,
      "Ein": 5.999999999999981
    },
    "error": 1.7454253464777025e-7
  },
  {
    "c": {
      "Z": 4,
      "wf": 3,
      "kind": "adaptive",
      "lam": 1.25,
      "r": 2
    },
    "coarse": {
      "Tr": 0.5249081866876991,
      "R": 0.47509199626697396,
      "stored": 2.2752865220886365e-9,
      "bound": 0.64,
      "maxClosure": 1.852299630835996e-7,
      "maxQ": 0.013198875431049495,
      "maxShift": 0.01636229556843294,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.5249080124268957,
      "R": 0.47509199667051627,
      "stored": 2.2752860055398617e-9,
      "bound": 0.64,
      "maxClosure": 1.1372705085113129e-8,
      "maxQ": 0.013199406038674016,
      "maxShift": 0.016362947861651378,
      "Ein": 5.999999999999981
    },
    "error": 1.7426080345384065e-7
  },
  {
    "c": {
      "Z": 4,
      "wf": 3,
      "kind": "quarticControl",
      "lam": 1.25,
      "r": 4
    },
    "coarse": {
      "Tr": 0.5164112928266605,
      "R": 0.4831968762131066,
      "stored": 0.0003920125200433487,
      "bound": 0.64,
      "maxClosure": 1.815598256719979e-7,
      "maxQ": 0.31934923479405347,
      "maxShift": 0.4581753492165239,
      "Ein": 5.999999999999978
    },
    "fine": {
      "Tr": 0.5164111221871789,
      "R": 0.48319687648006593,
      "stored": 0.0003920124757493432,
      "bound": 0.64,
      "maxClosure": 1.1143000847122636e-8,
      "maxQ": 0.31934972395120875,
      "maxShift": 0.45817542369290276,
      "Ein": 5.999999999999981
    },
    "error": 1.706394816558543e-7
  },
  {
    "c": {
      "Z": 0.6516673239435795,
      "wf": 2.7365185633767393,
      "phase": 5.8840962673363135,
      "lam": 1.3410692724748514,
      "r": 4,
      "k0": 2.7055181420524606,
      "K": 0.8320546327158809,
      "M": 1.5861900873016566,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.1669621719867871,
      "R": 0.8325352867538474,
      "stored": 0.0005026190704008708,
      "bound": 0.9555222019469343,
      "maxClosure": 7.78110751404465e-8,
      "maxQ": 0.47743841948296384,
      "maxShift": 0.5644379354685589,
      "Ein": 6.000000000000018
    },
    "fine": {
      "Tr": 0.16696215568240877,
      "R": 0.8325352301531885,
      "stored": 0.0005026190302083001,
      "bound": 0.9555222019469343,
      "maxClosure": 4.865816049127308e-9,
      "maxQ": 0.47744139908783606,
      "maxShift": 0.5644379897503495,
      "Ein": 6.0000000000000355
    },
    "error": 1.6304378319675905e-8
  },
  {
    "c": {
      "Z": 1.412395310933023,
      "wf": 1.4824068277608604,
      "phase": 0.6404953369388142,
      "lam": 1.291941645706538,
      "r": 2,
      "k0": 1.5835379556170666,
      "K": 1.4273657532408834,
      "M": 1.4683589971158653,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.7761400817340168,
      "R": 0.22385976023724216,
      "stored": 1.7984497599049102e-7,
      "bound": 0.9707766172749913,
      "maxClosure": 2.1816238413720162e-8,
      "maxQ": 0.13565855838424148,
      "maxShift": 0.1598674999799531,
      "Ein": 5.999999999999974
    },
    "fine": {
      "Tr": 0.7761400695266527,
      "R": 0.2238597519891457,
      "stored": 1.7984497402055314e-7,
      "bound": 0.9707766172749913,
      "maxClosure": 1.3607775089205665e-9,
      "maxQ": 0.135658560346007,
      "maxShift": 0.15986750207054734,
      "Ein": 5.9999999999999885
    },
    "error": 1.2207364119554143e-8
  },
  {
    "c": {
      "Z": 1.4287619566063887,
      "wf": 2.78089027502574,
      "phase": 4.590057541840676,
      "lam": 0.7445187781821005,
      "r": 4,
      "k0": 2.9827054342837074,
      "K": 0.9457194110378624,
      "M": 1.1850423844065516,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.4946979768750743,
      "R": 0.504623216218551,
      "stored": 0.0006789741721359366,
      "bound": 0.9688353262363479,
      "maxClosure": 1.6726579012369772e-7,
      "maxQ": 0.45296713802787236,
      "maxShift": 0.29502402788256976,
      "Ein": 6.000000000000018
    },
    "fine": {
      "Tr": 0.4946979038272275,
      "R": 0.504623132419574,
      "stored": 0.0006789741782742172,
      "bound": 0.9688353262363479,
      "maxClosure": 1.042507874702651e-8,
      "maxQ": 0.45296713954972495,
      "maxShift": 0.2950240285578931,
      "Ein": 6.000000000000033
    },
    "error": 7.304784677142351e-8
  },
  {
    "c": {
      "Z": 4.034504037263642,
      "wf": 0.8331016303505748,
      "phase": 3.4820224586347694,
      "lam": 1.1643859855015761,
      "r": 2,
      "k0": 1.8992693317937666,
      "K": 1.5994812870398163,
      "M": 1.0250314988661557,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.5614883834674658,
      "R": 0.42755210225266255,
      "stored": 0.010959515785734042,
      "bound": 0.6367027986111853,
      "maxClosure": 1.6584936641620789e-9,
      "maxQ": 0.33814224657468067,
      "maxShift": 0.384061905183118,
      "Ein": 5.999999999999982
    },
    "fine": {
      "Tr": 0.5614883804423658,
      "R": 0.42755210323666043,
      "stored": 0.01095951641977404,
      "bound": 0.6367027986111853,
      "maxClosure": 1.0354712226545715e-10,
      "maxQ": 0.33814225017351895,
      "maxShift": 0.38406228670340314,
      "Ein": 5.9999999999999885
    },
    "error": 3.0250999483172336e-9
  },
  {
    "c": {
      "Z": 0.40524966701881115,
      "wf": 2.987326370598748,
      "phase": 2.889072855309461,
      "lam": 1.7485682586557232,
      "r": 4,
      "k0": 1.308419194270391,
      "K": 1.7113781852647665,
      "M": 1.613419912336394,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.07420278582274079,
      "R": 0.9254515567127164,
      "stored": 0.0003457255929580211,
      "bound": 0.8208724418831826,
      "maxClosure": 6.812842672431971e-8,
      "maxQ": 0.287934020287585,
      "maxShift": 0.5698581873982111,
      "Ein": 5.99999999999999
    },
    "fine": {
      "Tr": 0.07420277376234073,
      "R": 0.925451504880713,
      "stored": 0.0003457256018227315,
      "bound": 0.8208724418831826,
      "maxClosure": 4.244881616783519e-9,
      "maxQ": 0.2879347685531382,
      "maxShift": 0.5698581917816345,
      "Ein": 6.000000000000009
    },
    "error": 1.2060400053637288e-8
  },
  {
    "c": {
      "Z": 0.4302352751537512,
      "wf": 1.7297036129515617,
      "phase": 2.618283987569056,
      "lam": 0.5962712558568455,
      "r": 2,
      "k0": 0.6193253680481575,
      "K": 0.8146789448335767,
      "M": 1.0860358680132776,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.39746894475800637,
      "R": 0.6025307553521171,
      "stored": 3.3950539264482947e-7,
      "bound": 0.8413002856231347,
      "maxClosure": 3.9615518059821676e-8,
      "maxQ": 0.0549409772546054,
      "maxShift": 0.032197076047920103,
      "Ein": 5.9999999999999325
    },
    "fine": {
      "Tr": 0.39746893510743764,
      "R": 0.6025307278549858,
      "stored": 3.395054007206652e-7,
      "bound": 0.8413002856231347,
      "maxClosure": 2.4678266845774776e-9,
      "maxQ": 0.0549409777456124,
      "maxShift": 0.032197076330413466,
      "Ein": 5.999999999999931
    },
    "error": 9.650568733032827e-9
  },
  {
    "c": {
      "Z": 1.4058394429893115,
      "wf": 0.40282226339913907,
      "phase": 6.257227230995806,
      "lam": 1.133508159581106,
      "r": 4,
      "k0": 0.7034012870513834,
      "K": 1.7548894053325057,
      "M": 1.5486073528882116,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.7827828713955809,
      "R": 0.17674845786994509,
      "stored": 0.04046866972797259,
      "bound": 0.9715439100473809,
      "maxClosure": 3.1450457423550424e-9,
      "maxQ": 1.106816383732479,
      "maxShift": 1.2049037618925391,
      "Ein": 6.000000000000003
    },
    "fine": {
      "Tr": 0.7827828718432415,
      "R": 0.1767484586521042,
      "stored": 0.04046866950779679,
      "bound": 0.9715439100473809,
      "maxClosure": 2.0398901086811824e-10,
      "maxQ": 1.1069174018106696,
      "maxShift": 1.204903950779181,
      "Ein": 5.9999999999999885
    },
    "error": 4.476605752756768e-10
  },
  {
    "c": {
      "Z": 0.8545230656035135,
      "wf": 0.6458155592437833,
      "phase": 0.00942031102233775,
      "lam": 1.7280077578616329,
      "r": 2,
      "k0": 2.67961877778871,
      "K": 0.742901916243136,
      "M": 1.4921499904710798,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.48781277490677083,
      "R": 0.5062086878443004,
      "stored": 0.005978564198864688,
      "bound": 0.9938464773582308,
      "maxClosure": 2.6957663174648205e-8,
      "maxQ": 1.6159650547803537,
      "maxShift": 2.073164753775249,
      "Ein": 6.000000000000042
    },
    "fine": {
      "Tr": 0.48781276369493853,
      "R": 0.506208674027573,
      "stored": 0.005978564035090979,
      "bound": 0.9938464773582308,
      "maxClosure": 1.7578449760617214e-9,
      "maxQ": 1.615965049854445,
      "maxShift": 2.0731646935690207,
      "Ein": 6.000000000000033
    },
    "error": 1.121183229590983e-8
  },
  {
    "c": {
      "Z": 0.4126501151505653,
      "wf": 2.461335399048403,
      "phase": 5.757078030596914,
      "lam": 0.7652813018648885,
      "r": 4,
      "k0": 1.1293717471067795,
      "K": 0.7821045784279704,
      "M": 1.050604899181053,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.24373432997911998,
      "R": 0.755422121299146,
      "stored": 0.0008436503065486809,
      "bound": 0.8271280394162389,
      "maxClosure": 1.0158484798865099e-7,
      "maxQ": 0.4604675209142678,
      "maxShift": 0.33843717245687066,
      "Ein": 6.000000000000007
    },
    "fine": {
      "Tr": 0.2437343097988815,
      "R": 0.7554220462183177,
      "stored": 0.0008436503140283371,
      "bound": 0.8271280394162389,
      "maxClosure": 6.3312354840865575e-9,
      "maxQ": 0.4604699999951546,
      "maxShift": 0.33843717324663114,
      "Ein": 6.000000000000015
    },
    "error": 2.018023848027184e-8
  },
  {
    "c": {
      "Z": 0.3705177030153675,
      "wf": 3.02587641547434,
      "phase": 2.694847355940667,
      "lam": 0.5403060903423466,
      "r": 2,
      "k0": 2.3588429836905562,
      "K": 1.1725523294880986,
      "M": 0.7827299191150814,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.3367987052937426,
      "R": 0.6632016364767133,
      "stored": 2.3024030271855985e-9,
      "bound": 0.7890411533743777,
      "maxClosure": 3.440728610953676e-7,
      "maxQ": 0.03864591818353883,
      "maxShift": 0.020653959863055404,
      "Ein": 6.000000000000018
    },
    "fine": {
      "Tr": 0.336798654850235,
      "R": 0.663201364396608,
      "stored": 2.302404152425223e-9,
      "bound": 0.7890411533743777,
      "maxClosure": 2.1549249323116934e-8,
      "maxQ": 0.03864655506745618,
      "maxShift": 0.02065429636514926,
      "Ein": 6.0000000000000115
    },
    "error": 5.044350759320082e-8
  },
  {
    "c": {
      "Z": 1.655594514411154,
      "wf": 2.649786384636536,
      "phase": 6.1537850835865875,
      "lam": 1.7746735173161141,
      "r": 4,
      "k0": 2.5667599108652213,
      "K": 1.4434037914499642,
      "M": 1.2550214746501296,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.4721282243401974,
      "R": 0.5278666015982337,
      "stored": 0.000005299614334138825,
      "bound": 0.9390537349128428,
      "maxClosure": 1.2555276636781398e-7,
      "maxQ": 0.4272207518443695,
      "maxShift": 0.5108990623316043,
      "Ein": 5.999999999999969
    },
    "fine": {
      "Tr": 0.47212815994794577,
      "R": 0.5278665482464933,
      "stored": 0.000005299612444122582,
      "bound": 0.9390537349128428,
      "maxClosure": 7.806884866584026e-9,
      "maxQ": 0.4272224715025189,
      "maxShift": 0.5109003125672833,
      "Ein": 5.999999999999976
    },
    "error": 6.439225164189821e-8
  },
  {
    "c": {
      "Z": 0.4760904641792931,
      "wf": 1.6319393971469252,
      "phase": 1.3138224330407526,
      "lam": 1.3791403380339033,
      "r": 2,
      "k0": 1.735517672810238,
      "K": 0.8121727699413896,
      "M": 0.7929640546906739,
      "kind": "random"
    },
    "coarse": {
      "Tr": 0.7601615323982952,
      "R": 0.23958224443793924,
      "stored": 0.00025628007961274023,
      "bound": 0.8740243356856279,
      "maxClosure": 5.691629071009636e-8,
      "maxQ": 0.38455108587790193,
      "maxShift": 0.3968964293654701,
      "Ein": 5.99999999999999
    },
    "fine": {
      "Tr": 0.7601615141780781,
      "R": 0.23958220930969204,
      "stored": 0.0002562800674114265,
      "bound": 0.8740243356856279,
      "maxClosure": 3.5551975961330257e-9,
      "maxQ": 0.3845531372913596,
      "maxShift": 0.3968979062705148,
      "Ein": 6.000000000000009
    },
    "error": 1.8220217112840942e-8
  }
]
```
