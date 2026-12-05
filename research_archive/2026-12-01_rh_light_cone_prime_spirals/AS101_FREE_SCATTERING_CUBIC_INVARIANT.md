# AS101 — independent free scattering: virial symmetry is not microscopic isospectrality — 2026-12-05

Manager handoff, arithmetic spectrum lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities; local numerical certificate executed twice; P1/G1 open. No RH proof, fundamental discovery or prime emergence.

Preflight: AS100 commit 01abae8a7ba5f92433a9093c07b886f054d14d8d; AGENTS a45bff80; leading state 91e1c96f and log 4fccb595; protocol ca67d897, continuity 61459cfd, CI summary 81690ddb (unrelated Cathedral PASS 44ce3fe); BOARD 1cd99bc5 searched for Calogero/Lax/velocity permutation, no matching lines returned. Board M76 already covers finite shape path in free expansion, so not repeating its clock bound. Board M95/AS100 motivate independent receiver observables. Auxiliary archive search incomplete. Established Calogero–Moser integrability and scattering, not a novelty claim: https://integrable.org/models/classical-calogero-moser-sutherland-systems/ and https://vu-ff.github.io/integrability/en/lectures/B/ .

## Physical hypothesis and discriminator

Remove AS100's harmonic trap. Can reciprocal, scale-invariant conservative microscopic scattering protect an independently selected spectrum? Equal masses, ordered 1D positions, free Hamiltonian H=sum(v_i²)/2+sum_{i<j} u_ij, u_ij=g_ij/(x_j-x_i)^p, p>0 and g_ij>0. Units: x in ell, v in v0, t in ell/v0, H in m v0²; physical g_ij has units energy times length^p. Energy, total momentum conserved, finite energy prevents collisions. No trap, arithmetic parameters, zeta amplitudes, golden ratio or imposed receiver frequencies. In the zero COM frame I=sum x_i² satisfies I''=4H+2(p-2)U. For p=2 the exact same quadratic dilation law holds for arbitrary positive couplings.

A distinct observable is C=sum v_i³+3 sum_{i<j} u_ij(v_i+v_j). Differentiate using reciprocal forces F_i: velocity-cubic terms cancel derivatives of u_ij because u'_ij=(p u_ij/d_ij)(v_i-v_j), leaving C'=3 sum u_ij(F_i+F_j). For common p=2 coupling this is tr L³ for Hermitian L with diagonal v_i and off-diagonal i sqrt(g)/(x_i-x_j). Standard Lax isospectrality makes C exactly conserved. In the general randomized system C is only a proposed observable, not a presumed integral; the exact derivative need not vanish. In the dilute asymptotic limit C is the third signed moment of the outgoing velocities. In the integrable model the full Lax spectrum is conserved, but it depends continuously on preparation (e.g. velocity rescaling together with distance dilation x→x/a, v→a v); no intrinsically selected spectral ladder. The Lax eigenvalues are momenta, not temporal frequencies. Real spectra from Hermiticity are not evidence of RH.

A physical discriminator is to measure total energy, squared radius and C (including finite-distance correction) from calibrated particle positions and velocities; vary pair couplings while maintaining inverse-square law. C invariance should generically fail even if dilation remains exact. At dilute detection, measure signed velocity moments; for sufficiently separated particles the potential correction is small. Uniform and randomized p=1,3 are nulls. This is an experiment proposal, not lab data.

## Executed results

Local JS RK4, 72 integrations (36 configurations x two resolution parameters), 3 and 5 particles, three independently seeded preparations each. Within each preparation exactly matched initial kinetic energy 1, potential energy U0, momentum zero, positions, and initial velocities across all six controls. U0 differs across preparations. Positive random couplings normalized once before dynamics. Finite time t=2000; initial positions are not necessarily dilute (especially nearly equal incoming velocities), hence raw initial/final velocity differences are NOT scattering defects or proof of momentum permutation. Use C with finite-distance correction. All programmed assertions passed.

Maximum normalized energy discrepancy 3.4030334106205373e-10, absolute total momentum discrepancy 1.532107773982716e-14, final sorted velocity refinement discrepancy 3.544206428340857e-9. Uniform p=2 maximum normalized cubic departure 2.353719991344632e-10; randomized p=2 departures range .06799270853589989 to .31472145738953017. Both retain quadratic radius law (max p=2 relative departure 3.6293225960825094e-11). Uniform p=1/3 controls also show nonzero cubic drift. Final p=2 potential/energy below 1.16e-5. No independent selection of universal momentum or frequency spectrum: uniform invariant differs with preparation. Distinguish protected global dilation from protected microscopic integrable scattering; neither establishes prime generation or critical line. No arithmetic test or time-domain frequency extraction in this run; earlier AS99 covers prime-generated scattering separately. 

Limits: engineered classical potentials, 1D finite systems, six seeds/preparations (three per size), fixed material parameters within each trajectory, finite observation time, near-degenerate initial velocities can make initial interactions strong, only cubic observable tested rather than all Lax eigenvalues, no independent CI or lab validation. Numerical step control uses geometry, not physical logarithmic time. Next: physical detector coupling to asymptotic channels with independently calibrated observable weights; avoid treating conserved Lax eigenvalues as oscillator frequencies. Manager should audit if this family warrants further work; no routine notification.

## Replay

Save as as101.js and run node as101.js (same as executed JS, with console output appended).
~~~javascript
function experiment(){
let seed=1011205;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
const sum=a=>a.reduce((s,x)=>s+x,0), dot=(a,b)=>sum(a.map((x,i)=>x*b[i])), max=a=>Math.max(...a), absmax=a=>max(a.map(Math.abs));
const rows=[];
for(const n of [3,5])for(let trial=0;trial<3;trial++){
 let v=Array.from({length:n},()=>2*rand()-1).sort((a,b)=>b-a);let mean=sum(v)/n;v=v.map(x=>x-mean);let s=Math.sqrt(2/dot(v,v));v=v.map(x=>x*s);
 let x=v.map((z,i)=>-40*z+.25*i+.05*(rand()-.5));mean=sum(x)/n;x=x.map(z=>z-mean);
 const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j,Math.exp(2*(rand()-.5))]);
 const U0=sum(pairs.map(([i,j])=>1/(x[j]-x[i])**2));
 for(const [p,random] of [[1,false],[2,false],[2,true],[3,false],[1,true],[3,true]]){
  const norm=U0/sum(pairs.map(([i,j,g])=>(random?g:1)/(x[j]-x[i])**p));
  const G=pairs.map(([i,j,g])=>[i,j,norm*(random?g:1)]);
  function calc(X,V){
   const F=Array(n).fill(0);let U=0,C=sum(V.map(a=>a**3));
   for(const [i,j,g] of G){let d=X[j]-X[i];if(!(d>0))throw Error("collision");let u=g/d**p;U+=u;let f=p*u/d;F[i]-=f;F[j]+=f;C+=3*u*(V[i]+V[j]);}
   return {F,U,E:.5*dot(V,V)+U,C,I:dot(X,X),P:sum(V)};
  }
  const ini=calc(x,v), scale=sum(v.map(a=>Math.abs(a)**3)), T=2000;
  function integrate(h){
   let X=x.slice(),V=v.slice(),t=0, e=0,c=0,m=0,pm=0,steps=0, gap=Infinity;
   function add(A,B,d){return A.map((a,i)=>a+d*B[i]);}
   while(t<T){
    const A=calc(X,V);let dmin=Math.min(...X.slice(1).map((z,i)=>z-X[i]));gap=Math.min(gap,dmin);
    let dt=Math.min(T-t,h*dmin/(1+absmax(V)),h*Math.sqrt(dmin/(1e-12+absmax(A.F))));
    const V2=add(V,A.F,dt/2),X2=add(X,V,dt/2),B=calc(X2,V2);
    const V3=add(V,B.F,dt/2),X3=add(X,V2,dt/2),C=calc(X3,V3);
    const V4=add(V,C.F,dt),X4=add(X,V3,dt),D=calc(X4,V4);
    X=X.map((z,i)=>z+dt*(V[i]+2*V2[i]+2*V3[i]+V4[i])/6);
    V=V.map((z,i)=>z+dt*(A.F[i]+2*B.F[i]+2*C.F[i]+D.F[i])/6);t+=dt;steps++;
    const W=calc(X,V);e=Math.max(e,Math.abs(W.E/ini.E-1));c=Math.max(c,Math.abs(W.C-ini.C)/scale);pm=Math.max(pm,Math.abs(W.P-ini.P));
    m=Math.max(m,Math.abs(W.I-(ini.I+2*dot(x,v)*t+2*ini.E*t*t))/(ini.I+2*ini.E*t*t));
    if(steps>2000000)throw Error("step cap");
   }
   let end=calc(X,V);let vin=v.slice().sort((a,b)=>a-b),vout=V.slice().sort((a,b)=>a-b);
   return {energy:e,momentum:pm,cubic:c,virial:m,endpointU:end.U/ini.E,velocityChange:absmax(vout.map((a,i)=>a-vin[i])),out:vout,initialC:ini.C/scale,finalC:end.C/scale,gap,steps};
  }
  const coarse=integrate(.015), fine=integrate(.0075); const refine=absmax(coarse.out.map((a,i)=>a-fine.out[i]));
  if(fine.energy>2e-6||fine.momentum>1e-9||refine>2e-6|| (p===2&&fine.virial>2e-6)|| (p===2&&!random&&fine.cubic>2e-6))throw Error(JSON.stringify({n,trial,p,random,fine,refine}));
  rows.push({n,trial,p,random,U0,initial:v.slice().sort((a,b)=>a-b),...fine,refine});
 }
}
return rows;
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full fine measurements
~~~json
[
  {
    "n": 3,
    "trial": 0,
    "p": 1,
    "random": false,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 5.3155257973003245e-12,
    "momentum": 8.215650382226158e-15,
    "cubic": 0.0227770562553567,
    "virial": 0.004613509588398465,
    "endpointU": 0.00002882409408286142,
    "velocityChange": 0.012184450605257996,
    "out": [
      -0.9744453673714147,
      -0.05056547065030293,
      1.025010838021722
    ],
    "initialC": 0.05740484402320264,
    "finalC": 0.07579514734826412,
    "gap": 0.04233231257765037,
    "steps": 5620,
    "refine": 8.307296517351404e-11
  },
  {
    "n": 3,
    "trial": 0,
    "p": 2,
    "random": false,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 1.0384582083133864e-11,
    "momentum": 3.552713678800501e-15,
    "cubic": 7.490160920838981e-12,
    "virial": 1.3609221910711135e-12,
    "endpointU": 5.899411591020169e-7,
    "velocityChange": 0.0008143235935222926,
    "out": [
      -0.9810712473939232,
      -0.038167136697471675,
      1.019238384091392
    ],
    "initialC": 0.05727751241762582,
    "finalC": 0.057277512416193097,
    "gap": 1.4853669318678353,
    "steps": 3161,
    "refine": 2.900568674135684e-11
  },
  {
    "n": 3,
    "trial": 0,
    "p": 2,
    "random": true,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 3.41490169475378e-11,
    "momentum": 3.9968028886505635e-15,
    "cubic": 0.3104361337864887,
    "virial": 3.2463217157928734e-11,
    "endpointU": 5.806142773572826e-7,
    "velocityChange": 0.22350056608842808,
    "out": [
      -0.8437210655470287,
      -0.261881586133473,
      1.1056026516805002
    ],
    "initialC": 0.05618849163177933,
    "finalC": 0.36662462541826807,
    "gap": 0.9723301120412606,
    "steps": 4608,
    "refine": 4.730453806445212e-10
  },
  {
    "n": 3,
    "trial": 0,
    "p": 3,
    "random": false,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 4.5433878881340206e-11,
    "momentum": 4.218847493575595e-15,
    "cubic": 0.00863609704254342,
    "virial": 0.040803557265394634,
    "endpointU": 1.2061044576703221e-8,
    "velocityChange": 0.0018280201746336128,
    "out": [
      -0.9799905787136702,
      -0.04020904021967855,
      1.0201996189333449
    ],
    "initialC": 0.057148052014405586,
    "finalC": 0.060332282790779755,
    "gap": 4.3750533872477115,
    "steps": 2476,
    "refine": 2.120715589248867e-9
  },
  {
    "n": 3,
    "trial": 0,
    "p": 1,
    "random": true,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 2.2716495351460253e-11,
    "momentum": 7.549516567451064e-15,
    "cubic": 0.17889530411032772,
    "virial": 0.004212374973545322,
    "endpointU": 0.00002593446635783806,
    "velocityChange": 0.12226260097243025,
    "out": [
      -0.91064844302522,
      -0.16064362101747517,
      1.0712920640427017
    ],
    "initialC": 0.05631780503925954,
    "finalC": 0.23521310914958726,
    "gap": 0.03241324518538259,
    "steps": 8043,
    "refine": 7.018080561138618e-12
  },
  {
    "n": 3,
    "trial": 0,
    "p": 3,
    "random": true,
    "U0": 0.0014027939657286512,
    "initial": [
      -0.9802569238004009,
      -0.038381020045044935,
      1.0186379438454456
    ],
    "energy": 1.0741796341307008e-10,
    "momentum": 6.661338147750939e-15,
    "cubic": 0.2781049800135317,
    "virial": 0.037726424528957664,
    "endpointU": 1.29411323328021e-8,
    "velocityChange": 0.19701148412332511,
    "out": [
      -0.8620208283204751,
      -0.23539250416837004,
      1.0974133324888407
    ],
    "initialC": 0.05608977138942111,
    "finalC": 0.3341947514029503,
    "gap": 3.1671558903939365,
    "steps": 3337,
    "refine": 2.3024370743307543e-9
  },
  {
    "n": 3,
    "trial": 1,
    "p": 1,
    "random": false,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 1.1638912056355366e-11,
    "momentum": 8.215650382226158e-15,
    "cubic": 0.01659841976354171,
    "virial": 0.005154618733989949,
    "endpointU": 0.00003389849891949095,
    "velocityChange": 0.008113711762727543,
    "out": [
      -0.908828959935652,
      -0.16375379489553646,
      1.0725827548311861
    ],
    "initialC": 0.22891692402792854,
    "finalC": 0.241173664051672,
    "gap": 0.034862505048193604,
    "steps": 7190,
    "refine": 1.3609335880460094e-11
  },
  {
    "n": 3,
    "trial": 1,
    "p": 2,
    "random": false,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 2.5097479650071364e-11,
    "momentum": 4.884981308350689e-15,
    "cubic": 1.689250613629724e-11,
    "virial": 5.1385245738481534e-12,
    "endpointU": 6.896153975027103e-7,
    "velocityChange": 0.0014937265693577562,
    "out": [
      -0.9145481086267591,
      -0.15456265271961114,
      1.0691107613463753
    ],
    "initialC": 0.22833901255457942,
    "finalC": 0.2283390125398109,
    "gap": 1.357287562296268,
    "steps": 3840,
    "refine": 1.6054430007628184e-10
  },
  {
    "n": 3,
    "trial": 1,
    "p": 2,
    "random": true,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 3.8569036853175476e-11,
    "momentum": 5.10702591327572e-15,
    "cubic": 0.22437296966336806,
    "virial": 3.6293225960825094e-11,
    "endpointU": 6.672326193222059e-7,
    "velocityChange": 0.1754214209091715,
    "out": [
      -0.7933444072728272,
      -0.3310615040419804,
      1.1244059113148117
    ],
    "initialC": 0.22736781385017205,
    "finalC": 0.44621088330157893,
    "gap": 0.8369270744221924,
    "steps": 5555,
    "refine": 3.8869074625580424e-10
  },
  {
    "n": 3,
    "trial": 1,
    "p": 3,
    "random": false,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 1.2712964014838235e-10,
    "momentum": 4.6629367034256575e-15,
    "cubic": 0.028476665009046713,
    "virial": 0.038475513065332395,
    "endpointU": 1.4480914458302717e-8,
    "velocityChange": 0.006359048334627859,
    "out": [
      -0.9099397490179845,
      -0.16199913146743677,
      1.0719388804854175
    ],
    "initialC": 0.22785018968891907,
    "finalC": 0.2387495253462997,
    "gap": 3.846793325470061,
    "steps": 3025,
    "refine": 3.544206428340857e-9
  },
  {
    "n": 3,
    "trial": 1,
    "p": 1,
    "random": true,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 1.82682757809971e-11,
    "momentum": 1.176836406102666e-14,
    "cubic": 0.10788169937705207,
    "virial": 0.0044345234395353995,
    "endpointU": 0.00002674257970827598,
    "velocityChange": 0.07496865101814137,
    "out": [
      -0.8653747095550666,
      -0.2306087341509503,
      1.0959834437060074
    ],
    "initialC": 0.22768706485836326,
    "finalC": 0.3304742014169923,
    "gap": 0.02769277960949204,
    "steps": 9200,
    "refine": 1.0451861598426149e-11
  },
  {
    "n": 3,
    "trial": 1,
    "p": 3,
    "random": true,
    "U0": 0.0016435290715380584,
    "initial": [
      -0.9130543820574013,
      -0.15564008313280892,
      1.0686944651902104
    ],
    "energy": 1.645759084567544e-10,
    "momentum": 3.552713678800501e-15,
    "cubic": 0.21431600775043752,
    "virial": 0.033277272840925666,
    "endpointU": 1.6838264950962546e-8,
    "velocityChange": 0.16278941951766057,
    "out": [
      -0.8028639881369058,
      -0.3184295026504695,
      1.1212934907873764
    ],
    "initialC": 0.22715985181252019,
    "finalC": 0.4331334775546399,
    "gap": 2.674923290956788,
    "steps": 4073,
    "refine": 1.9858770738956366e-9
  },
  {
    "n": 3,
    "trial": 2,
    "p": 1,
    "random": false,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 4.727884750366229e-12,
    "momentum": 1.2656542480726785e-14,
    "cubic": 0.0036684705129857715,
    "virial": 0.012240686499553986,
    "endpointU": 0.00014790115986372922,
    "velocityChange": 0.019098299454806122,
    "out": [
      -0.7331163231212299,
      -0.4109638732386569,
      1.1440801963598917
    ],
    "initialC": 0.5339082300062536,
    "finalC": 0.5340280113370472,
    "gap": 0.09224065925821434,
    "steps": 10521,
    "refine": 2.164046719599355e-12
  },
  {
    "n": 3,
    "trial": 2,
    "p": 2,
    "random": false,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 6.22544238382261e-11,
    "momentum": 5.773159728050814e-15,
    "cubic": 4.689384615285599e-11,
    "virial": 5.101950384270523e-12,
    "endpointU": 0.0000024909448085304045,
    "velocityChange": 0.023895025543561488,
    "out": [
      -0.7379130492099852,
      -0.4052494964182817,
      1.1431625456282655
    ],
    "initialC": 0.5297728935258182,
    "finalC": 0.5297728935215009,
    "gap": 1.1298907225084247,
    "steps": 6492,
    "refine": 7.282929814778072e-11
  },
  {
    "n": 3,
    "trial": 2,
    "p": 2,
    "random": true,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 5.955458348694265e-11,
    "momentum": 4.6629367034256575e-15,
    "cubic": 0.06799270853589989,
    "virial": 3.4396453651129153e-12,
    "endpointU": 0.0000015797364775517909,
    "velocityChange": 0.025472547047071692,
    "out": [
      -0.7394219254327499,
      -0.4034151877789837,
      1.1428371132117356
    ],
    "initialC": 0.5300043269912406,
    "finalC": 0.5283047055804236,
    "gap": 0.8693325740232891,
    "steps": 6436,
    "refine": 5.5353499561761055e-11
  },
  {
    "n": 3,
    "trial": 2,
    "p": 3,
    "random": false,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 2.6787616569379225e-10,
    "momentum": 5.995204332975845e-15,
    "cubic": 0.0074950958325842735,
    "virial": 0.025364339295637136,
    "endpointU": 4.4335179242198735e-8,
    "velocityChange": 0.021928245873303998,
    "out": [
      -0.7359462695397277,
      -0.40763726744432455,
      1.143583536984048
    ],
    "initialC": 0.5288250349105218,
    "finalC": 0.5316736474165814,
    "gap": 2.4483730281139393,
    "steps": 5490,
    "refine": 5.340792252894744e-10
  },
  {
    "n": 3,
    "trial": 2,
    "p": 1,
    "random": true,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 4.229838701519384e-12,
    "momentum": 9.325873406851315e-15,
    "cubic": 0.07697442638873177,
    "virial": 0.011352546927575825,
    "endpointU": 0.00013599789515803245,
    "velocityChange": 0.025856717778191096,
    "out": [
      -0.6959656208917132,
      -0.4547444526042465,
      1.1507100734959532
    ],
    "initialC": 0.5348604514468844,
    "finalC": 0.5642974534419684,
    "gap": 0.05409974068135859,
    "steps": 12031,
    "refine": 2.1891377599558837e-12
  },
  {
    "n": 3,
    "trial": 2,
    "p": 3,
    "random": true,
    "U0": 0.007784224474256921,
    "initial": [
      -0.7140180236664238,
      -0.4288877348260554,
      1.1429057584924793
    ],
    "energy": 2.637774443314811e-10,
    "momentum": 5.551115123125783e-15,
    "cubic": 0.02728056546719871,
    "virial": 0.023986666661677706,
    "endpointU": 2.4121585690840217e-8,
    "velocityChange": 0.027743600526671908,
    "out": [
      -0.7412860632358601,
      -0.4011441342993835,
      1.1424301975352442
    ],
    "initialC": 0.5288569867931291,
    "finalC": 0.5264695234618841,
    "gap": 2.057987942535865,
    "steps": 5420,
    "refine": 4.875164716366953e-10
  },
  {
    "n": 5,
    "trial": 0,
    "p": 1,
    "random": false,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 3.6635139366580916e-12,
    "momentum": 1.199040866595169e-14,
    "cubic": 0.024232240971843913,
    "virial": 0.10876933077046667,
    "endpointU": 0.0016957784757291755,
    "velocityChange": 0.3700040876125237,
    "out": [
      -0.8977166484103086,
      -0.49680620403970444,
      -0.1105150623777854,
      0.37478563082679656,
      1.1302522840010125
    ],
    "initialC": 0.4573197565145616,
    "finalC": 0.45431927113745424,
    "gap": 0.5109061364459349,
    "steps": 12132,
    "refine": 4.990896584899929e-12
  },
  {
    "n": 5,
    "trial": 0,
    "p": 2,
    "random": false,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 4.5139447735209615e-11,
    "momentum": 9.325873406851315e-15,
    "cubic": 7.718302887646774e-11,
    "virial": 3.1692411215478887e-12,
    "endpointU": 0.0000065897769783352464,
    "velocityChange": 0.4521277172984661,
    "out": [
      -0.8151662455245631,
      -0.5091960068917568,
      -0.1527631408062999,
      0.2647494795356734,
      1.212375913686955
    ],
    "initialC": 0.787990884524752,
    "finalC": 0.787990884534891,
    "gap": 1.1520744793935904,
    "steps": 11000,
    "refine": 7.187131445540729e-11
  },
  {
    "n": 5,
    "trial": 0,
    "p": 2,
    "random": true,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 4.9385828759795913e-11,
    "momentum": 9.992007221626409e-15,
    "cubic": 0.31472145738953017,
    "virial": 2.564704120628547e-11,
    "endpointU": 0.000010494467469857992,
    "velocityChange": 0.44454358811719474,
    "out": [
      -0.9462860454121672,
      -0.4339018589318232,
      -0.04166041146393313,
      0.2689054474001331,
      1.152942868407785
    ],
    "initialC": 0.6334595552982195,
    "finalC": 0.4369625329211449,
    "gap": 1.309785647674413,
    "steps": 10503,
    "refine": 3.630191702796992e-10
  },
  {
    "n": 5,
    "trial": 0,
    "p": 3,
    "random": false,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 2.0124657496012333e-10,
    "momentum": 1.021405182655144e-14,
    "cubic": 0.01189313527475185,
    "virial": 0.03399694908208389,
    "endpointU": 2.5263666739381012e-8,
    "velocityChange": 0.46600143725500365,
    "out": [
      -0.7846046115167283,
      -0.5331161512564149,
      -0.15525724141063318,
      0.24744759826232424,
      1.225530405921443
    ],
    "initialC": 0.8641070341283389,
    "finalC": 0.8541029180019033,
    "gap": 1.385400843480161,
    "steps": 11517,
    "refine": 3.921034608111995e-10
  },
  {
    "n": 5,
    "trial": 0,
    "p": 1,
    "random": true,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 4.22217816264947e-12,
    "momentum": 6.217248937900877e-15,
    "cubic": 0.3135168427618906,
    "virial": 0.13855216019401928,
    "endpointU": 0.0023281567478988002,
    "velocityChange": 0.34430315771017767,
    "out": [
      -1.0270471172762574,
      -0.4136806910505302,
      0.01381548980643661,
      0.3691458778071502,
      1.0577664407131975
    ],
    "initialC": 0.17585275635586065,
    "finalC": 0.056645263404761545,
    "gap": 0.4390803705351498,
    "steps": 11347,
    "refine": 3.81430442786268e-11
  },
  {
    "n": 5,
    "trial": 0,
    "p": 3,
    "random": true,
    "U0": 0.24353859537392877,
    "initial": [
      -0.7763983449218034,
      -0.5318240797214216,
      -0.1654748072625918,
      0.7134490355173279,
      0.7602481963884888
    ],
    "energy": 2.0896928631941591e-10,
    "momentum": 5.995204332975845e-15,
    "cubic": 0.1617944066769342,
    "virial": 0.04375847140883132,
    "endpointU": 3.009817264096887e-8,
    "velocityChange": 0.4624227050175296,
    "out": [
      -0.8289746552632072,
      -0.5275271020174974,
      -0.09823890497455447,
      0.2510263304997983,
      1.2037143317554628
    ],
    "initialC": 0.8288704882982288,
    "finalC": 0.7313079604890554,
    "gap": 1.4982072266418225,
    "steps": 10639,
    "refine": 1.0591917481983515e-9
  },
  {
    "n": 5,
    "trial": 1,
    "p": 1,
    "random": false,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 1.7288392939462938e-12,
    "momentum": 1.532107773982716e-14,
    "cubic": 0.03434850959277668,
    "virial": 0.057486140457073065,
    "endpointU": 0.0007975953711062226,
    "velocityChange": 0.09623932558226911,
    "out": [
      -0.7176403285062831,
      -0.44652698438896593,
      -0.20030355485189746,
      0.2289385209147425,
      1.1355323468324177
    ],
    "initialC": 0.5606210369813512,
    "finalC": 0.5540900073000782,
    "gap": 0.18739789404717033,
    "steps": 15184,
    "refine": 3.3089087025928166e-12
  },
  {
    "n": 5,
    "trial": 1,
    "p": 2,
    "random": false,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 4.8159920496004816e-11,
    "momentum": 4.6629367034256575e-15,
    "cubic": 3.631763135657252e-11,
    "virial": 8.141475056718633e-12,
    "endpointU": 0.000010749531411720506,
    "velocityChange": 0.12081690314711058,
    "out": [
      -0.7422179060711246,
      -0.42143839911312836,
      -0.1922835474631487,
      0.22340654157238618,
      1.1325333110750173
    ],
    "initialC": 0.5344921885254439,
    "finalC": 0.5344921885018158,
    "gap": 1.2131847643508484,
    "steps": 9723,
    "refine": 1.7903745153091677e-10
  },
  {
    "n": 5,
    "trial": 1,
    "p": 2,
    "random": true,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 4.747247039915692e-11,
    "momentum": 5.995204332975845e-15,
    "cubic": 0.18220784162320322,
    "virial": 6.11088404605903e-12,
    "endpointU": 0.000011540642056765006,
    "velocityChange": 0.038973367815591464,
    "out": [
      -0.6603743707396055,
      -0.46560768466068764,
      -0.23447354497515943,
      0.19818587173735802,
      1.1622697286380987
    ],
    "initialC": 0.531853160787424,
    "finalC": 0.6460729739672191,
    "gap": 0.8578638804523528,
    "steps": 10096,
    "refine": 1.1543166422711693e-10
  },
  {
    "n": 5,
    "trial": 1,
    "p": 3,
    "random": false,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 2.6227509053455833e-10,
    "momentum": 8.881784197001252e-15,
    "cubic": 0.03453820731062488,
    "virial": 0.06260719452293279,
    "endpointU": 1.7905233064637144e-7,
    "velocityChange": 0.12525282200384502,
    "out": [
      -0.746653824927859,
      -0.4011165182476064,
      -0.20581939439144636,
      0.21789157819421986,
      1.1356981593726885
    ],
    "initialC": 0.5236094359792451,
    "finalC": 0.5414992343404866,
    "gap": 2.141972480952103,
    "steps": 8900,
    "refine": 8.562428543967826e-10
  },
  {
    "n": 5,
    "trial": 1,
    "p": 1,
    "random": true,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 2.495781359357352e-12,
    "momentum": 7.549516567451064e-15,
    "cubic": 0.21530331986412804,
    "virial": 0.05384524919083752,
    "endpointU": 0.0008023205716527914,
    "velocityChange": 0.05838439674864765,
    "out": [
      -0.6362739233657907,
      -0.4659513081875445,
      -0.23519287503067235,
      0.15648950326286623,
      1.180928603321139
    ],
    "initialC": 0.5516583485887339,
    "finalC": 0.7020772849595964,
    "gap": 0.11800432997508192,
    "steps": 17158,
    "refine": 1.2874146193553315e-12
  },
  {
    "n": 5,
    "trial": 1,
    "p": 3,
    "random": true,
    "U0": 0.0490177216958502,
    "initial": [
      -0.621401002924014,
      -0.4750556377998363,
      -0.24964982094564153,
      0.21487390001151388,
      1.1312325616579781
    ],
    "energy": 2.544586763519874e-10,
    "momentum": 7.105427357601002e-15,
    "cubic": 0.11883097310952549,
    "virial": 0.0605806837261278,
    "endpointU": 1.8517503203016732e-7,
    "velocityChange": 0.08950490725968163,
    "out": [
      -0.7109059101836956,
      -0.42330476001327155,
      -0.22685064924866066,
      0.21375675989670256,
      1.1473045595489286
    ],
    "initialC": 0.523471180749848,
    "finalC": 0.5895666074057504,
    "gap": 1.6882344627614971,
    "steps": 8929,
    "refine": 7.654477052199127e-10
  },
  {
    "n": 5,
    "trial": 2,
    "p": 1,
    "random": false,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 9.172884674057968e-12,
    "momentum": 1.0103029524088925e-14,
    "cubic": 0.02075859955361764,
    "virial": 0.12275382096905398,
    "endpointU": 0.002477469667001688,
    "velocityChange": 0.8764643266619228,
    "out": [
      -1.5078460133424758,
      -0.3391310315302522,
      0.2477895491777895,
      0.5164166842146823,
      1.0827708114802492
    ],
    "initialC": -1.4334129830642868,
    "finalC": -1.441291004853537,
    "gap": 0.5885420361258618,
    "steps": 13722,
    "refine": 3.546629656625555e-11
  },
  {
    "n": 5,
    "trial": 2,
    "p": 2,
    "random": false,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 7.056932815885375e-11,
    "momentum": 1.1657341758564144e-14,
    "cubic": 2.353719991344632e-10,
    "virial": 1.407944225651229e-11,
    "endpointU": 0.000005114398607498382,
    "velocityChange": 0.9570725332973931,
    "out": [
      -1.5884542199779461,
      -0.2654840936842678,
      0.3472184992831805,
      0.5962048437341166,
      0.9105149706449278
    ],
    "initialC": -2.1334501631979834,
    "finalC": -2.133450163142511,
    "gap": 0.8620491594360544,
    "steps": 17486,
    "refine": 2.991296099708052e-10
  },
  {
    "n": 5,
    "trial": 2,
    "p": 2,
    "random": true,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 9.604272932506319e-11,
    "momentum": 1.1102230246251565e-14,
    "cubic": 0.10131057501211188,
    "virial": 1.738166983092627e-11,
    "endpointU": 0.000006507487262760083,
    "velocityChange": 0.9520825566148705,
    "out": [
      -1.5834642432954236,
      -0.27520861506593697,
      0.3470278440218434,
      0.5935585947581148,
      0.9180864195813927
    ],
    "initialC": -1.997980556581998,
    "finalC": -2.096949581782157,
    "gap": 1.038178648434581,
    "steps": 17292,
    "refine": 3.324676089988543e-10
  },
  {
    "n": 5,
    "trial": 2,
    "p": 3,
    "random": false,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 3.4030334106205373e-10,
    "momentum": 1.2212453270876722e-14,
    "cubic": 0.0067789201902896,
    "virial": 0.019882516915417266,
    "endpointU": 9.904565789051794e-9,
    "velocityChange": 0.9636917266049647,
    "out": [
      -1.5950734132855178,
      -0.2613030786030924,
      0.35242432136087437,
      0.6273376740621798,
      0.8766144964655548
    ],
    "initialC": -2.199968815389402,
    "finalC": -2.199766114537805,
    "gap": 0.8974146610680602,
    "steps": 18459,
    "refine": 1.2598122545171009e-9
  },
  {
    "n": 5,
    "trial": 2,
    "p": 1,
    "random": true,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 1.669664406733773e-11,
    "momentum": 1.0769163338864018e-14,
    "cubic": 0.5441485240927451,
    "virial": 0.15593669236423133,
    "endpointU": 0.003180962133201098,
    "velocityChange": 0.8508449307230963,
    "out": [
      -1.4822266174036494,
      -0.35423574753821474,
      0.24781986508512582,
      0.44750767745273895,
      1.14113482240401
    ],
    "initialC": -0.707012900151895,
    "finalC": -1.2063786347530594,
    "gap": 0.81678490270974,
    "steps": 12649,
    "refine": 5.427658322787465e-11
  },
  {
    "n": 5,
    "trial": 2,
    "p": 3,
    "random": true,
    "U0": 0.9493734832345516,
    "initial": [
      -0.6313816866805531,
      -0.6116212118942971,
      -0.2601119874861744,
      0.6292029733486906,
      0.8739119127123341
    ],
    "energy": 2.971340951063439e-10,
    "momentum": 1.176836406102666e-14,
    "cubic": 0.04090466345484919,
    "virial": 0.023601035919273625,
    "endpointU": 1.7788081810257582e-8,
    "velocityChange": 0.965146548953774,
    "out": [
      -1.596528235634327,
      -0.2652627427953938,
      0.3524541496437382,
      0.6646478387547506,
      0.8446889900312377
    ],
    "initialC": -2.1857913897717136,
    "finalC": -2.225325193435781,
    "gap": 1.038195958059564,
    "steps": 18019,
    "refine": 1.205364474898829e-9
  }
]
~~~
