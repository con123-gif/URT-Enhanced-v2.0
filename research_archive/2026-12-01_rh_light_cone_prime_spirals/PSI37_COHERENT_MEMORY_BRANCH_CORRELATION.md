# PSI37 — 2026-12-03 — persistent coherent branch memory forces a signed correlation at some lag <= 3

## Preflight and scope

AGENTS.md 8db0201d and docs/CONTINUITY_PROTOCOL.md read, latest BOARD.md blob 2ab28b6e8af2b97cd6ab5317e99c57dbf3121628 (P-M43: many-channel return/escape with local flux, no counterflow); prior main SPIRAL_INTERACTIONS.md blob 63cdcb79adaff0e73b99febd50ea8b2024083f55 searched for polarization, Kraus, Hellinger, Renyi and persistent oscillator. PSI36 commit 1ef939eb742d2f77e5af73daf38dba02a878567b and owned note blob 0580f750be5bc18291d81b09913464398d40e469 recovered: smooth instantaneous scalar nonlinear response cannot change its asymptotic branching exponent under its attenuation assumptions. PSI35 prior conversation and PSI36 note establish scalar branching controls; attempted guessed PSI35 filename was absent, not used as source. Latest branch head at preflight 7574e521184bd47cebe059682e2093255f139cdd. Full older conversation and all auxiliary files not exhaustively recovered. No changes to existing files, manager board, workflows, CI registration or Cathedral gates. Sequential unsharp instruments and temporal correlations are established physics: background abstract checked at https://doi.org/10.1103/PhysRevLett.125.080403 and https://doi.org/10.1103/PhysRevLett.132.220201; no priority claim for the model or bound. This is a deliberately narrower intermediate toward persistent internal oscillator dynamics: coherent polarization (two degenerate internal modes) carried along each path, not an oscillator shared across successive packets or a full nonlinear dynamical reservoir. No prepared prime frequencies, phi coupling or target-fitted parameters. Golden and power preparations only controls.

## Physical model and conservation

Consider a lossless pulse splitter with two equal-frequency polarization modes, two continuation ports indexed by sign s=+1,-1, and one escape port, all distinct. Let J be total pulse energy measured in units of input energy, or wave action if the carrier frequency is the same in every port. Let X be the positive 2x2 coherency matrix, Tr X=J; pure X=vv†, mixed X represents an ensemble of preparations. A fixed passive mode mixer U has rotation R in SO(3) on its Stokes vector. Let Z=diag(1,-1), 0<=a<=1, b=sqrt(1-a²), M_s=sqrt((I+s a Z)/2), survival r in (0,1), escape 1-r. Continuation amplitude map v -> sqrt(r) M_s U v, escape -> sqrt(1-r) v. Summing branch energies gives exactly r J, escape (1-r)J, since sum M_s†M_s=I. The rotation produces measurable polarization transfer before splitting; neither a phase reset nor a fresh independently sampled branch is imposed. In Stokes notation X=(J I+u·sigma)/2, writing (x,y,z)=R u, the continuation outputs are
J_s = r (J+s a z)/2,
u_s = r (b x,b y,z+s a J)/2.
Thus the local power ledger is exact, including off-axis coherence, and outgoing normalized internal state depends on the actual preceding branch. A complete unitary network realization is possible: stack the three 2x2 amplitude maps as a 6x2 isometry and extend to a 6x6 unitary W with unused input ports. A symmetric unitary two-bank scattering matrix with off-diagonal blocks W and W^T is a reciprocal dilation in reciprocal port bases. This does not require gain, feedback control or active phase selection. Only the forward traversal with unused inputs empty is tested. Distinct path labels are retained, no coherent recombination, no internal storage between separate injected packets; the mode coherence persists along the propagating path. Device assumptions ideal fixed couplers, narrowband modes, no absorption, and equal escape fraction independent of internal state. With equal flight times, depth/time escape law is (1-r)r^n for every mixer.

## Exact signed multi-step correlation

Condition on continuation for k+1 steps; scalar r factors cancel. Define D=diag(b,b,1), A=DR, e=(0,0,1). The unconditional internal map after summing both branches is J->J, u->Au. The signed map weighted by s sends (J,u) to (a e^T R u, a J e). Thus for any normalized state at any history prefix, the signed correlation of first sign and sign k steps later (summing the intervening signs) is
C_k = a² e^T R (DR)^(k-1) e = a² e^T A^k e, k>=1.
It is independent of the incoming internal state, though the individual marginals are generally state dependent. It includes signed cancellations in the paths, not random-phase averaging. R and a are independently measurable using polarimetry and splitter transmission, so C_k is predicted before path measurement.

For every fixed R and 0<a<1, A invertible with det A=b². Cayley-Hamilton gives
e^T A³ e - tr(A)e^T A² e + s2(A)e^T A e = b².
Since ||A||<=1, eigenvalues have magnitude <=1, |tr A|<=3, |s2(A)|<=3. Consequently max(|C_1|,|C_2|,|C_3|) >= a²(1-a²)/7 >0. A two-step detector can completely miss memory: quarter Bloch rotation about y gives C1=0, C2=-a²b. A 120-degree cyclic permutation of coordinate axes gives C1=C2=0, C3=a²b². Thus neither zero nearest-neighbor correlation nor zero first two lags implies absence of memory. Test all three lags. Boundary controls: a=0 gives independent equal splits for all U; a=1 with Rzz=0 produces balanced independent signs after its first step, because the sharp instrument resets each branch to ±z and R takes it to the equator. Invertibility fails there, as required. These are model statements, not quantum gravity or RH.

## All-depth logarithmic action consequence (no fitted exponent)

For path w of length n, J_w is its surviving energy fraction and p_w=(1-r)J_w is exit energy fraction, including the empty path. These are nonnegative and sum over the infinite ideal tree to 1. Define physical log-action observable x_w=-log p_w only for nonzero energies; count exits weighted by their energy p_w, and let Tail(x)=sum_{p_w<=exp(-x)}p_w (zero terms contribute zero). Not physical time: x is a dimensionless log energy fraction; no assertion of a prime-log spectrum. Fix r=1/2 as a control matching PSI35/36, not a derived law. At any prefix choose k in {1,2,3} with c=C_k nonzero and set L=k+1, K=2^L. The same lag works at every prefix since c is state-independent. Conditional energies of K descendant paths after L steps have total r^L, and parity (first sign times last sign) ± groups have total r^L(1±c)/2. Each group has K/2 paths. For 0<s<1, Jensen for concave x^s gives the following **uniform block moment bound** for relative descendant energies q_w:
sum_{|w|=L} q_w^s <= B(s)=(K/2)[(r^L(1+c)/K)^s+(r^L(1-c)/K)^s].
One-step moment bound D_s=2^(1-s)r^s follows by the same concavity. At s=1/2 and r=1/2, B(1/2)=(sqrt(1+c)+sqrt(1-c))/2<1. Since |c|<=a²<1, B continuous and strictly decreasing from K at s=0 to B(1/2)<1. Unique root s0 in (0,1/2). By multiplying conditional bounds over whole blocks and the remaining j<L steps, sum over all exit energies to power s is bounded, for s0<s<1, by
M(s)=sum_w p_w^s <= (1-r)^s (sum_{j=0}^{L-1} D_s^j)/(1-B(s)).
Then Tail(x)<= M(s) exp(-(1-s)x), x>=0, since p_w^(1-s)<=exp(-(1-s)x) on the indicated tail. The decay exponent available from this inequality is strictly greater than 1/2 (for each fixed a,R). More precisely every exponent <1-s0 and >1/2 is certified, not the endpoint nor the exact tail exponent. This conclusion holds uniformly in launch Stokes state and uses all depths analytically, not extrapolation of finite data. For a=0 and r=1/2, all p_w=(1/2)4^-n, each repeated 2^n, and Tail(x) is comparable to exp(-x/2); the contrast is exact, depth escape identical. At a=1 with unbiased rotation and initially balanced first step, same control; other initial states can change finite prefactors. Bound can be very loose: no claim that near-half differences can be experimentally resolved with a short tree. Fixed identical U and a and orthogonal paths are essential; variable junctions or coherent recombination need a fresh proof. Reciprocal energy conservation plus persistent mode memory does NOT select a universal half exponent even for this simple family. This is a scoped counterfamily, not a falsification of all RH-as-physics.

## Executed numerical certificate and controls

Executed twice in JavaScript (V8 tool runtime); second execution generated this note. 14 independently chosen splitter/mixer configurations x 2 initial states (pure z and randomly oriented partial polarization of length .73), 28 trees each containing 131071 resolved exit paths (depths 0..16), plus explicit conditional signed sums and concavity inequalities at every eligible prefix. Six seeded random axes/angles/strengths, a golden-derived split and generic power split used only as controls. Full spin rotation, not just real amplitudes: Stokes propagation represents arbitrary complex two-mode amplitudes or a coherency ensemble. Checks of positivity, pure-state norm, all-depth moment bound and CH lower bound executed. Conditional checks skip parent fractions <1e-20 to avoid dividing tiny numbers; all absolute energy sums include all paths. No failed assertions in either execution. Maxima (toterr=absolute depth/total flux residual, flux=absolute local/relative block flux residual, pure=absolute pure-state Stokes norm residual, cerr=normalized correlation residual, bex=positive numerical excess over block moment bound):
{"toterr":2.7755575615628914e-17,"flux":8.326672684688674e-17,"pure":8.326672684688674e-17,"cerr":3.3306690738754696e-16,"bex":2.220446049250313e-16}
Selected analytic bound roots and finite certificate receipts (tailLower column means supremum of certified exponents is at least this number; not the actual exponent or a bound on Tail from below):
[
  {
    "name": "balanced",
    "a": 0,
    "lag": 1,
    "correlations": [
      0,
      0,
      0
    ],
    "root": 0.5,
    "tailLower": 0.5,
    "Bhalf": 1,
    "finiteMoment": 12.02081528016995,
    "upper": null
  },
  {
    "name": "sharp unbiased",
    "a": 1,
    "lag": 1,
    "correlations": [
      6.123233995736766e-17,
      3.749399456654644e-33,
      2.2958450216584675e-49
    ],
    "root": 0.4999999999999999,
    "tailLower": 0.5000000000000001,
    "Bhalf": 1,
    "finiteMoment": 12.02081528016995,
    "upper": null
  },
  {
    "name": "nonrotating",
    "a": 0.8,
    "lag": 1,
    "correlations": [
      0.6400000000000001,
      0.6400000000000001,
      0.6400000000000001
    ],
    "root": 0.4777601943541948,
    "tailLower": 0.5222398056458052,
    "Bhalf": 0.9403124237432848,
    "finiteMoment": 6.243368908341357,
    "upper": 47.34854668509429
  },
  {
    "name": "coherent",
    "a": 0.8,
    "lag": 1,
    "correlations": [
      0.48949899986207274,
      0.21502317716492353,
      -0.03056532449375532
    ],
    "root": 0.4880667186820218,
    "tailLower": 0.5119332813179782,
    "Bhalf": 0.9674719268381577,
    "finiteMoment": 8.867840508800601,
    "upper": 86.93267841498763
  },
  {
    "name": "quarter",
    "a": 0.8,
    "lag": 2,
    "correlations": [
      3.918869757271531e-17,
      -0.384,
      -6.113436821343586e-17
    ],
    "root": 0.49529995879511857,
    "tailLower": 0.5047000412048814,
    "Bhalf": 0.9806459842010814,
    "finiteMoment": 9.900469369718298,
    "upper": 219.20628910846003
  },
  {
    "name": "cyclic",
    "a": 0.8,
    "lag": 3,
    "correlations": [
      2.131628207280301e-16,
      7.099748146989108e-32,
      0.23040000000000008
    ],
    "root": 0.49877880245860806,
    "tailLower": 0.5012211975413919,
    "Bhalf": 0.9932512289437081,
    "finiteMoment": 11.42993594858506,
    "upper": 838.2041879852861
  },
  {
    "name": "golden control",
    "a": 0.23606797749978972,
    "lag": 3,
    "correlations": [
      0.03882613420268876,
      -0.0008167037602551245,
      -0.03885069743551214
    ],
    "root": 0.49996595618954287,
    "tailLower": 0.5000340438104571,
    "Bhalf": 0.9998112388501184,
    "finiteMoment": 11.712607661922334,
    "upper": 29968.318418299372
  },
  {
    "name": "power control",
    "a": 0.342612064265354,
    "lag": 1,
    "correlations": [
      0.07995883825271603,
      0.01777639715611467,
      0.0066779655954147445
    ],
    "root": 0.49971106421821465,
    "tailLower": 0.5002889357817853,
    "Bhalf": 0.9991992209321596,
    "finiteMoment": 11.598727467091523,
    "upper": 3532.0937286162803
  },
  {
    "name": "random0",
    "a": 0.2676841060165316,
    "lag": 3,
    "correlations": [
      0.005422853016453622,
      0.010919582238971994,
      0.06609359505807187
    ],
    "root": 0.499901366160013,
    "tailLower": 0.500098633839987,
    "Bhalf": 0.9994532074582458,
    "finiteMoment": 11.783782290662877,
    "upper": 10345.521887990684
  },
  {
    "name": "random1",
    "a": 0.2971617987146601,
    "lag": 3,
    "correlations": [
      0.06961007971584315,
      0.0747120120355638,
      0.08396056953725599
    ],
    "root": 0.49984067039082014,
    "tailLower": 0.5001593296091799,
    "Bhalf": 0.9991168794678775,
    "finiteMoment": 11.30593576711946,
    "upper": 6405.528960041492
  },
  {
    "name": "random2",
    "a": 0.2829977821558714,
    "lag": 1,
    "correlations": [
      -0.07262748637019728,
      0.06210172505222901,
      -0.039913043639188024
    ],
    "root": 0.4997617201091533,
    "tailLower": 0.5002382798908467,
    "Bhalf": 0.9993395661718715,
    "finiteMoment": 11.596360336501432,
    "upper": 4282.680158701933
  },
  {
    "name": "random3",
    "a": 0.5221960873575882,
    "lag": 3,
    "correlations": [
      -0.039395794442041894,
      -0.09919378741997216,
      0.18842383350041172
    ],
    "root": 0.49918879889436085,
    "tailLower": 0.5008112011056391,
    "Bhalf": 0.9955118799241089,
    "finiteMoment": 11.207249984543848,
    "upper": 1260.405569895378
  },
  {
    "name": "random4",
    "a": 0.26072647809050975,
    "lag": 3,
    "correlations": [
      0.027048608813113745,
      0.05052612285897965,
      0.050622032099112216
    ],
    "root": 0.4999421782183836,
    "tailLower": 0.5000578217816164,
    "Bhalf": 0.9996794193693057,
    "finiteMoment": 11.673370359971992,
    "upper": 17645.6519637079
  },
  {
    "name": "random5",
    "a": 0.806413246016018,
    "lag": 2,
    "correlations": [
      -0.02784460706961109,
      -0.29800671209139035,
      0.12055658510990772
    ],
    "root": 0.497237069043431,
    "tailLower": 0.502762930956569,
    "Bhalf": 0.9885756861463524,
    "finiteMoment": 10.731368725289512,
    "upper": 371.3657793473429
  }
]
The exact quarter/cyclic correlations respectively -0.384 at lag two and +0.2304 at lag three were recovered at rounding precision across eligible parents. Coherent model a=.8 and rotation angle .7 gives s0=.4880667187, certified decay rates below .5119332813; quarter/cyclic rates below .5047000412 and .5012211975. Balanced and sharp unbiased controls yield no strict bound and have half moment 12.02081528 through depth 16. Golden/power controls are not privileged. Unresolved surviving energy after depth 16 is 2^-17. Finite tree alone cannot certify any tail rate; actual infinite-tree proof above supplies the bound. This is local computation, not CI, lab execution or independent audit.

Reproduction (standalone JavaScript, e.g. Node; exact function rerun twice):
~~~js
function experiment(){
 let seed=371203;
 function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 const norm=v=>Math.hypot(...v), unit=v=>v.map(x=>x/norm(v));
 function rot(axis,t){let [x,y,z]=unit(axis),c=Math.cos(t),s=Math.sin(t),d=1-c;return [[c+x*x*d,x*y*d-z*s,x*z*d+y*s],[y*x*d+z*s,c+y*y*d,y*z*d-x*s],[z*x*d-y*s,z*y*d+x*s,c+z*z*d]]}
 const mv=(R,v)=>R.map(row=>row.reduce((s,x,j)=>s+x*v[j],0));
 function check(ok,msg){if(!ok)throw Error(msg)}
 const phi=(1+Math.sqrt(5))/2;
 const models=[["balanced",0,[0,1,0],.3],["sharp unbiased",1,[0,1,0],Math.PI/2],["nonrotating",.8,[0,1,0],0],["coherent",.8,[0,1,0],.7],["quarter",.8,[0,1,0],Math.PI/2],["cyclic",.8,[1,1,1],2*Math.PI/3],["golden control",(1-1/phi)/(1+1/phi),[1,1,0],.8],["power control",(1-3**(-.65))/(1+3**(-.65)),[1,0,1],1.2]];
 for(let i=0;i<6;i++)models.push(["random"+i,.2+.7*rand(),[rand()-.5,rand()-.5,rand()-.5],2*Math.PI*rand()]);
 const r=.5,rows=[];
 for(const [name,a,axis,t] of models){
  const b=Math.sqrt(1-a*a),R=rot(axis,t),A=R.map((row,i)=>row.map(x=>x*(i===2?1:b)));
  let v=[0,0,1],cs=[];for(let j=0;j<3;j++){v=mv(A,v);cs.push(a*a*v[2])}
  const lag=1+cs.reduce((i,c,j)=>Math.abs(c)>Math.abs(cs[i])?j:i,0),L=lag+1,c=cs[lag-1],K=2**L;
  if(a>0&&a<1)check(Math.abs(c)+1e-13>=a*a*b*b/7,"CH lower bound");
  function B(s){return K/2*((r**L*(1+c)/K)**s+(r**L*(1-c)/K)**s)}
  let lo=0,hi=.5;
  for(let i=0;i<70;i++){let m=(lo+hi)/2;if(B(m)>1)lo=m;else hi=m}
  let root=(lo+hi)/2,s=(root+.5)/2;const strict=Math.abs(c)>1e-8;
  if(strict)check(B(s)<1,"moment bound");
  for(let prep=0;prep<2;prep++){
   let u=prep===0?[0,0,1]:unit([rand()-.5,rand()-.5,rand()-.5]).map(x=>x*.73);
   let w=new Float64Array([1,...u]),history=[w],exit=0,moment=0,flux=0,pure=0,cerr=0,bex=0,toterr=0;
   const N=16;
   for(let n=0;n<=N;n++){
    let sum=0,ms=0;
    for(let i=0;i<w.length;i+=4){const I=w[i];sum+=I;ms+=((1-r)*I)**s;check(I>=-1e-15&&Math.hypot(w[i+1],w[i+2],w[i+3])<=I+1e-14,"positivity")}
    exit+=(1-r)*sum;moment+=ms;toterr=Math.max(toterr,Math.abs(sum-r**n));
    if(n>=L){
     let par=history[n-L];
     for(let j=0;j<par.length/4;j++){
      const I=par[4*j];if(I<1e-20)continue;
      let corr=0,psum=0,sm=0;
      for(let d=0;d<K;d++){
       let p=w[4*(j*K+d)]/I;let sign=((d>>(L-1))===(d&1))?1:-1;corr+=sign*p;psum+=p;sm+=p**s;
      }
      cerr=Math.max(cerr,Math.abs(corr/r**L-c));flux=Math.max(flux,Math.abs(psum-r**L));bex=Math.max(bex,sm-B(s));
     }
    }
    if(n===N){toterr=Math.max(toterr,Math.abs(exit+r**(N+1)-1));break}
    let next=new Float64Array(w.length*2);
    for(let j=0;j<w.length/4;j++){
     let I=w[4*j], [x,y,z]=mv(R,[w[4*j+1],w[4*j+2],w[4*j+3]]),sumchild=0;
     for(let d=0;d<2;d++){let sign=1-2*d,i=4*(2*j+d);next[i]=r*(I+sign*a*z)/2;next[i+1]=r*b*x/2;next[i+2]=r*b*y/2;next[i+3]=r*(z+sign*a*I)/2;sumchild+=next[i];
      if(prep===0)pure=Math.max(pure,Math.abs(Math.hypot(next[i+1],next[i+2],next[i+3])-next[i]));
     }
     flux=Math.max(flux,Math.abs(sumchild-r*I));
    }
    w=next;history.push(w);
   }
   let upper=null;if(strict){let C=2**(1-s)*r**s;upper=(1-r)**s*Array.from({length:L},(_,j)=>C**j).reduce((x,y)=>x+y,0)/(1-B(s));check(moment<=upper+1e-10,"all-depth bound")}
   check(Math.max(toterr,flux,pure,cerr,bex)<1e-10,"numeric residual");
   rows.push({name,prep,a,angle:t,lag,c,cs,root,tailLower:1-root,Bhalf:B(.5),s,moment,upper,toterr,flux,pure,cerr,bex});
  }
 }
 return rows;
}
const rows=experiment();
console.log(JSON.stringify(rows,null,2));
~~~

## Physical protocol, limitations and handoff

Build a finite passive network of polarization-dependent lossless splitters and retarders; independently calibrate r,a and R using injected Stokes preparations and all-port fluxes, with common carrier. Record energy in the four to sixteen paths of each two- to four-step block, conditioned on continuation. Compare signed endpoint products to C1,C2,C3 for both signs, varying initial Stokes state and rotating R. Compare total escape depth distributions against balanced and sharp unbiased controls; separately test polarization transfer and energy balance. Then sum resolved p_w and their fractional moments; report unresolved energy exactly and distinguish small signals from noise and path leakage. For finite resources the short-block correlation is the primary falsifiable observable, not a fitted deep-tail exponent. No independent lab calibration, no full field simulation, no autonomous generation of a or R, no genuine dynamical oscillator reservoir shared across pulses, and no arithmetic spectrum. No claim that quantum measurement is required for the classical optical construction; no prime-log or golden hierarchy discovered. Established sequential measurement framework used, no claim of historical novelty.

CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-dimensional correlation and uniform mathematical tail bound, local certificate executed. P1/G1 OPEN. Manager audit requested: verify signed map, CH determinant bound, parity grouping and strict block contraction; do not interpret a bound as exact exponent. No substantial new fundamental physical discovery and no decisive broad falsification, so no routine notification. This new owned note preserves all old work. RESUME HERE: the next distinct physical step is true dynamical internal storage shared across pulses (not just carried polarization), with measured junction energy ledger and delayed coherent emission. Determine when independent passive paths fail as an observable and whether any genuine multiplicative recurrence survives without encoded arithmetic. Avoid another static parameter sweep.