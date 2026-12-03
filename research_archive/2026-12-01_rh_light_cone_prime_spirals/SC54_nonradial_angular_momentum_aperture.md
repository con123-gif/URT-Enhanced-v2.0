# SC54 — Does genuine angular momentum confine an autonomous light-cone field?

2026-12-03. Spiral computation lane. Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped identities; arithmetic selection OPEN. Resume SC53 (a061dac4c32be41f6550f2a3025e4eb6bb8e106f, file blob 880456bf90ea5032aa97e8ad3535ee26f87a185a), SC52 instantaneous exchange (5fe0a7f4c4fdd458d8cb2e875b5b546bfcfd525e). Read AGENTS.md, continuity, research protocol/state excerpts, current manager BOARD.md blob e51ab7890dbf36954d3b71e03f9aacc68937eede (M51 chiral probe), and conversation SC43–53. This addresses manager SC52/53 causal angular momentum obligation, not M51 prepared chiral target loops. Full historical transcripts, other auxiliary lane notes, native CI and old Cathedral archives not exhaustively checked. No changes to prior files, queue, board, workflows or schedules. No arithmetic frequency input or fitting. Background literature: Shen & Staffilani, https://arxiv.org/abs/1402.3879 (abstract checked for established defocusing shifted-wave Morawetz/scattering framework; derivation here independent, no claim of novel general PDE theorem).

## Exact nonradial extension and aperture observable
Use the same autonomous Lorentz-invariant massless two-real-field quartic action as SC53, with isotropic potential V= lambda |Phi|^4/4, lambda>=0; c=hbar=1, Phi inverse length, lambda dimensionless. Write u=R Phi, Minkowski t=tau cosh r, R=tau sinh r, T=log(tau/tau0). Keep full sphere dependence Omega. Then u_TT-u_rr+g(r)(-Delta_S u+grad V(u))=0 with g=csch^2 r. This is exact: the original angular Laplacian term scales as R^-2 and the radial wave operator as tau^-2. Natural conserved positive conformal energy E=integral dr dOmega/(4pi) [ (|u_T|^2+|u_r|^2)/2 + g (|grad_S u|^2/2+V(u)) ]. E is not constant-t Minkowski energy. All quantities in conformal coordinates dimensionless. Assume smooth global evolution with regular origin u=O(r), angular derivatives O(r^2), compact initial hyperboloidal data or sufficient boundary decay at each finite T. Angular averages normalized throughout.

Let P=integral u_T dot u_r. Integrate the full equation by parts in radial and angular coordinates. The angular term becomes -integral g partial_r(|grad_S u|^2/2), and nonlinear term -integral g partial_r V. Their origin boundary terms vanish by regularity. Thus P'=-integral_S |u_r(0)|^2/2 + integral g' (|grad_S u|^2/2+V). Since |P|<=E, the total time integral of the nonnegative right-hand loss is <=2E. This extends SC53 without assuming radial symmetry. For any fixed rapidity aperture 0<r<A, define B_A=min_{0<r<=A}(-g')=2 csch^2(A)coth(A)>0. Then integral_0^S integral_{r<A}|grad_S u|^2 <=4E/B_A. No upper bound on S needed. Positive quartic activity likewise has finite time integral within fixed aperture.

Use spatial axial rotation generator partial_phi (not internal rotation) and define signed angular momentum J_A=integral_{r<A} u_T dot partial_phi u dr dOmega/(4pi). Choice of sign fixes axial orientation; physical Noether convention may carry opposite sign, immaterial here. This equals the physical angular charge on proper-time hyperboloids up to the angular averaging factor: angular derivative commutes with u=R Phi, and hyperboloidal normal derivative is tau^-1 partial_T; the term from derivative of R cancels after integration in phi. Global J is conserved by spatial rotational invariance; J_A'=integral_S u_r dot partial_phi u at r=A. This flux follows by integrating the angular Laplacian, radial integration by parts and invariance of V under spatial rotations. It is not a prescribed mechanical spin. Since |partial_phi u|<=|grad_S u|, Cauchy-Schwarz and conserved E give |J_A|^2<=2E integral_{r<A}|grad_S u|^2. Hence the measurable all-duration bound integral_0^S |J_A|^2 dT<=8E^2/B_A. Time-averaged squared trapped spatial angular momentum must vanish at least as 1/S, even if global angular momentum is nonzero. Thus persistent angular momentum at a comoving aperture cannot itself sustain localized logarithmic rotation in this defocusing flat-spacetime model. This is stronger than the radial quartic-only exclusion and also applies to the free control. It does not exclude outgoing angular momentum, moving aperture growth, focusing interactions, material boundaries or dynamical gauge/gravitational fields. No claim of RH equivalence or fundamental new physical law.

## Executed independent physical-model experiment
Complex u=a+ib with azimuthal dependence exp(i m phi), m=1 or 2. Use orthonormal associated Legendre basis with l=m,m+2,... in x=cos(theta), weight dx/2. The nonlinear |u|^2u preserves m and equatorial parity but generates further l, so projected Galerkin equations are approximate for the continuum; discrete Hamiltonian conserves energy and Q=integral Im(conj u u_T); J=m Q in this equivariant sector. On radial finite grid use centered differences and velocity Verlet, no forcing, two compact radial packet profiles and rotating initial velocities. The golden versus non-golden ratio is a chosen initial velocity multiplier, not generated. Scrambled initial relative phase, inverse-square g instead of csch^2 (alternative half-line model), uncoupled linear and m=2 controls. All material parameters and initial profiles are investigator-selected dimensionless controls. Angular quadrature tested for orthonormality; 18 point Gauss-Legendre exactly integrates quartic basis products for these truncations. Aperture ledger uses full grid-node cells, outgoing bond flux; check against independent time quadrature. Virial ledger uses centered derivatives and continuum coefficient; not exactly conserved by discretization. Finite radial outer Dirichlet wall at r=14, initial support below 4.5 and duration 6, causal front below wall in continuum; sampled edge amplitude checked. Spatial and time refinement simultaneous, angular truncation additionally checked for golden baseline, not rigorous convergence proof. Numerics cannot establish infinite-duration bound; analytic identity does. No statistical claim about phi. Laboratory validation and manager audit outstanding.

## Executed local JavaScript source
~~~javascript
function certificate(){
 const pi=Math.PI, phi=(1+Math.sqrt(5))/2;
 let seed=541203;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 const randomPhase=2*pi*rng();
 function basis(m,L){
  const n=18, rows=[],weights=[];
  for(let i=0;i<n;i++){
   let x=Math.cos(pi*(i+.75)/(n+.5)),d=0;
   for(let k=0;k<15;k++){
    let a=1,b=x;for(let j=2;j<=n;j++){let c=((2*j-1)*x*b-(j-1)*a)/j;a=b;b=c}
    d=n*(x*b-a)/(x*x-1);let z=b/d;x-=z;if(Math.abs(z)<1e-15)break
   }
   weights.push(1/((1-x*x)*d*d)); // normalized dOmega/(4pi), x quadrature /2
   let p=1;for(let k=1;k<=m;k++)p*=-(2*k-1)*Math.sqrt(1-x*x);
   let vals=[p,(2*m+1)*x*p];for(let l=m+2;l<=m+2*(L-1);l++)vals.push(((2*l-1)*x*vals[l-m-1]-(l+m-1)*vals[l-m-2])/(l-m));
   rows.push(Array.from({length:L},(_,j)=>vals[2*j]));
  }
  for(let j=0;j<L;j++){let s=Math.sqrt(rows.reduce((a,v,k)=>a+weights[k]*v[j]**2,0));for(let v of rows)v[j]/=s}
  for(let i=0;i<L;i++)for(let j=0;j<L;j++)if(Math.abs(rows.reduce((s,v,k)=>s+weights[k]*v[i]*v[j],0)-(i===j?1:0))>1e-12)throw Error("angular quadrature");
  return {rows,weights};
 }
 function run(c,h,L=3){
  const {name,m,lambda,phase,power,ratio}=c, n=Math.round(14/h), steps=Math.round(6/(h/10)),dt=6/steps,ap=Math.round(2/h),d=L*2;
  const {rows,weights}=basis(m,L);
  const g=new Float64Array(n+1), gp=new Float64Array(n+1),ell=Array.from({length:L},(_,j)=>(m+2*j)*(m+2*j+1));
  const u=new Float64Array((n+1)*d),v=new Float64Array(u.length),f=new Float64Array(u.length);
  for(let i=1;i<n;i++){
   const r=i*h;g[i]=power?1/r**2:1/Math.sinh(r)**2;gp[i]=power?-2/r**3:-2*g[i]/Math.tanh(r);
   const bump=(center,width)=>{let z=(r-center)/width;return Math.abs(z)<1?Math.exp(1-1/(1-z*z)):0};
   const a=.9*bump(2.7,1.05),b=.65*bump(3.5,.95);
   u[i*d]=a;u[i*d+2]=b*Math.cos(phase);u[i*d+3]=b*Math.sin(phase);
   v[i*d+1]=1.1*a;v[i*d+2]=-1.1*ratio*u[i*d+3];v[i*d+3]=1.1*ratio*u[i*d+2];
  }
  function acceleration(){
   f.fill(0);
   for(let i=1;i<n;i++){let k=i*d;
    for(let j=0;j<d;j++)f[k+j]=(u[k+j-d]-2*u[k+j]+u[k+j+d])/(h*h)-g[i]*ell[j>>1]*u[k+j];
    if(lambda)for(let q=0;q<rows.length;q++){
     let a=0,b=0;const y=rows[q];for(let j=0;j<L;j++){a+=y[j]*u[k+2*j];b+=y[j]*u[k+2*j+1]}
     let z=lambda*g[i]*weights[q]*(a*a+b*b);for(let j=0;j<L;j++){f[k+2*j]-=z*a*y[j];f[k+2*j+1]-=z*b*y[j]}
    }
   }
  }
  function measure(){
   let E=0,Q=0,P=0,B=0,J=0,flux=0,angA=0,hi=0,edge=0;
   for(let i=0;i<n;i++){let k=i*d;
    for(let j=0;j<d;j++)E+=(u[k+d+j]-u[k+j])**2/(2*h);
    if(i===0)continue;
    let angular=0,quartic=0;
    for(let j=0;j<L;j++){
     let a=u[k+2*j],b=u[k+2*j+1],av=v[k+2*j],bv=v[k+2*j+1],q=a*bv-b*av;
     Q+=h*q;if(i<=ap)J+=m*h*q;
     let z=ell[j]*(a*a+b*b);angular+=z;
     if(i<=ap)angA+=h*z;
     E+=h*(av*av+bv*bv)/2;
     P+=(av*(u[k+d+2*j]-u[k-d+2*j])+bv*(u[k+d+2*j+1]-u[k-d+2*j+1]))/2;
     if(j>=2)hi+=h*(a*a+b*b);
     if(i>=n-4)edge=Math.max(edge,Math.hypot(a,b));
     if(i===ap)flux+=m*(a*u[k+d+2*j+1]-b*u[k+d+2*j])/h;
    }
    if(lambda)for(let q=0;q<rows.length;q++){let a=0,b=0;for(let j=0;j<L;j++){a+=rows[q][j]*u[k+2*j];b+=rows[q][j]*u[k+2*j+1]}quartic+=lambda*weights[q]*(a*a+b*b)**2/4}
    E+=h*g[i]*(angular/2+quartic);B+=h*(-gp[i])*(angular/2+quartic);
   }
   for(let j=0;j<d;j++)B+=u[d+j]**2/(2*h*h);
   return {E,Q,P,B,J,flux,angA,hi,edge};
  }
  acceleration();let old=measure(),initial=old, vir=0,netflux=0,j2=0,angint=0,maxE=0,maxQ=0,maxV=0,maxJ=0,maxHi=0,maxEdge=0;
  for(let s=1;s<=steps;s++){
   for(let k=d;k<n*d;k++){v[k]+=dt*f[k]/2;u[k]+=dt*v[k]}
   acceleration();for(let k=d;k<n*d;k++)v[k]+=dt*f[k]/2;
   if(s%5===0||s===steps){
    let a=measure(),delta=dt*(s%5===0?5:s%5);
    vir+=delta*(old.B+a.B)/2;netflux+=delta*(old.flux+a.flux)/2;j2+=delta*(old.J**2+a.J**2)/2;angint+=delta*(old.angA+a.angA)/2;
    maxE=Math.max(maxE,Math.abs(a.E/initial.E-1));maxQ=Math.max(maxQ,Math.abs(a.Q-initial.Q));
    maxV=Math.max(maxV,Math.abs(a.P-initial.P+vir)/initial.E);maxJ=Math.max(maxJ,Math.abs(a.J-initial.J-netflux));maxHi=Math.max(maxHi,a.hi);maxEdge=Math.max(maxEdge,a.edge);old=a;
   }
  }
  // aperture includes last full grid cell; use outer edge r=(ap+.5)h in bound.
  let R=(ap+.5)*h,bmin=power?2/R**3:2/Math.sinh(R)**2/Math.tanh(R),bound=8*initial.E**2/bmin;
  if(!(maxE<.004&&maxQ<1e-9&&maxV<.04&&maxJ<.02&&maxEdge<1e-9&&j2<bound&&vir<2.05*initial.E))throw Error(JSON.stringify({name,h,L,maxE,maxQ,maxV,maxJ,maxEdge,j2,bound,vir,E:initial.E}));
  return {name,h,L,E:initial.E,Q:initial.Q,maxE,maxQ,maxV,maxJ,maxEdge,virOverE:vir/initial.E,j2,bound,angint,maxHi,finalJ:old.J};
 }
 const cases=[
  {name:"golden",m:1,lambda:1,phase:.7,power:false,ratio:phi},
  {name:"non-golden",m:1,lambda:1,phase:.7,power:false,ratio:1.4},
  {name:"scrambled",m:1,lambda:1,phase:randomPhase,power:false,ratio:phi},
  {name:"power-control",m:1,lambda:1,phase:.7,power:true,ratio:phi},
  {name:"linear-control",m:1,lambda:0,phase:.7,power:false,ratio:phi},
  {name:"winding-two",m:2,lambda:1,phase:.7,power:false,ratio:phi}
 ];
 const results=[];for(let c of cases)for(let h of [.08,.04])results.push(run(c,h));
 // angular truncation check with additional mode. stable dt=h/10 for l=7.
 const extra=run(cases[0],.04,4);
 let refinements=[];for(let i=0;i<results.length;i+=2){let a=results[i],b=results[i+1];refinements.push({name:a.name,vir:Math.abs(a.virOverE-b.virOverE),j2:Math.abs(a.j2-b.j2),finalJ:Math.abs(a.finalJ-b.finalJ)})}
 if(results[9].maxHi!==0||results[1].maxHi<1e-9)throw Error("nonlinear angular channel control");
 return {results,extra,refinements,randomPhase};
}
console.log(JSON.stringify(certificate(),null,2));
~~~

## Actual receipt
~~~json
{
  "results": [
    {
      "name": "golden",
      "h": 0.08,
      "L": 3,
      "E": 2.9817104289635523,
      "Q": 1.6225116886174276,
      "maxE": 0.00011227219402576427,
      "maxQ": 1.5543122344752192e-15,
      "maxV": 0.020799488075507192,
      "maxJ": 0.0003396446195088054,
      "maxEdge": 9.530594644722048e-29,
      "virOverE": 1.0072486736379518,
      "j2": 0.6792410525991405,
      "bound": 491.30838174336276,
      "angint": 5.07282582325615,
      "maxHi": 0.0000050301577502542505,
      "finalJ": 0.0020349592250888306
    },
    {
      "name": "golden",
      "h": 0.04,
      "L": 3,
      "E": 2.9995136456521796,
      "Q": 1.6225116886174271,
      "maxE": 0.00003245985023148101,
      "maxQ": 3.1086244689504383e-15,
      "maxV": 0.0060255734819058765,
      "maxJ": 0.000113129742599416,
      "maxEdge": 1.7373432927780826e-57,
      "virOverE": 1.0017595948400007,
      "j2": 0.6583851563514049,
      "bound": 476.36932150838334,
      "angint": 4.908276386004809,
      "maxHi": 0.000005026920920876097,
      "finalJ": 0.001296333719005187
    },
    {
      "name": "non-golden",
      "h": 0.08,
      "L": 3,
      "E": 2.8245744100687795,
      "Q": 1.5278467996198413,
      "maxE": 0.00011988513700245118,
      "maxQ": 2.6645352591003757e-15,
      "maxV": 0.021747684055272228,
      "maxJ": 0.00033645840304019625,
      "maxEdge": 9.526677837793926e-29,
      "virOverE": 1.007652294176544,
      "j2": 0.6233916218446208,
      "bound": 440.8890218469956,
      "angint": 4.6675310223473945,
      "maxHi": 0.00000193669275044371,
      "finalJ": 0.0017905919634998272
    },
    {
      "name": "non-golden",
      "h": 0.04,
      "L": 3,
      "E": 2.842377626757406,
      "Q": 1.5278467996198415,
      "maxE": 0.00003476271129443376,
      "maxQ": 2.886579864025407e-15,
      "maxV": 0.0063064829882370065,
      "maxJ": 0.00011319842143164838,
      "maxEdge": 1.737169049751413e-57,
      "virOverE": 1.0018957451493378,
      "j2": 0.6046045959683026,
      "bound": 427.7653993646334,
      "angint": 4.52127576654487,
      "maxHi": 0.000001942663634886093,
      "finalJ": 0.0011235082953364765
    },
    {
      "name": "scrambled",
      "h": 0.08,
      "L": 3,
      "E": 2.981850568795949,
      "Q": 1.6225116886174273,
      "maxE": 0.00011227273959391049,
      "maxQ": 1.9984014443252818e-15,
      "maxV": 0.020778691356568176,
      "maxJ": 0.00033945463153789435,
      "maxEdge": 9.530594644721995e-29,
      "virOverE": 1.0072378584622603,
      "j2": 0.6830530928534341,
      "bound": 491.35456563272805,
      "angint": 5.056570319143566,
      "maxHi": 0.000005058775475771953,
      "finalJ": 0.001997395089289099
    },
    {
      "name": "scrambled",
      "h": 0.04,
      "L": 3,
      "E": 2.9996537505088208,
      "Q": 1.6225116886174271,
      "maxE": 0.000032460215720453434,
      "maxQ": 2.886579864025407e-15,
      "maxV": 0.006019975356120192,
      "maxJ": 0.0001131154266799661,
      "maxEdge": 1.7373432927780815e-57,
      "virOverE": 1.0017550853231616,
      "j2": 0.6621145098121474,
      "bound": 476.4138241992241,
      "angint": 4.892802385396474,
      "maxHi": 0.000005022477319166797,
      "finalJ": 0.0013032357583428282
    },
    {
      "name": "power-control",
      "h": 0.08,
      "L": 3,
      "E": 3.2988351727967893,
      "Q": 1.6225116886174276,
      "maxE": 0.0001057250112296293,
      "maxQ": 1.9984014443252818e-15,
      "maxV": 0.019122000162874492,
      "maxJ": 0.0002864086453632786,
      "maxEdge": 9.343196718132507e-29,
      "virOverE": 0.9614452088759676,
      "j2": 0.5552538415699694,
      "bound": 369.54874053833,
      "angint": 3.572952164324397,
      "maxHi": 0.000047884323915681405,
      "finalJ": 0.004721359034351041
    },
    {
      "name": "power-control",
      "h": 0.04,
      "L": 3,
      "E": 3.316637099297747,
      "Q": 1.6225116886174271,
      "maxE": 0.000030238134942184303,
      "maxQ": 3.552713678800501e-15,
      "maxV": 0.005530129793680991,
      "maxJ": 0.00009613813901526713,
      "maxEdge": 1.7208692382873404e-57,
      "virOverE": 0.9569476336145051,
      "j2": 0.5366345600001672,
      "bound": 362.66864391895996,
      "angint": 3.467145779262743,
      "maxHi": 0.00004780954855762339,
      "finalJ": 0.003841456640713613
    },
    {
      "name": "linear-control",
      "h": 0.08,
      "L": 3,
      "E": 2.9777158743120475,
      "Q": 1.6225116886174276,
      "maxE": 0.00011236473189635277,
      "maxQ": 1.5543122344752192e-15,
      "maxV": 0.02085848683258504,
      "maxJ": 0.00034192262128651674,
      "maxEdge": 9.530594881902161e-29,
      "virOverE": 1.0073010137221285,
      "j2": 0.699434373560826,
      "bound": 489.992865952791,
      "angint": 5.257456184287558,
      "maxHi": 0,
      "finalJ": 0.0020326682095036276
    },
    {
      "name": "linear-control",
      "h": 0.04,
      "L": 3,
      "E": 2.99551920376493,
      "Q": 1.6225116886174271,
      "maxE": 0.00003246745551199748,
      "maxQ": 2.886579864025407e-15,
      "maxV": 0.00603920510631731,
      "maxJ": 0.00011411242195963345,
      "maxEdge": 1.737343293949832e-57,
      "virOverE": 1.001777318763326,
      "j2": 0.6782495218465607,
      "bound": 475.1014075726494,
      "angint": 5.087143726446201,
      "maxHi": 0,
      "finalJ": 0.001244491218320514
    },
    {
      "name": "winding-two",
      "h": 0.08,
      "L": 3,
      "E": 3.028640192443321,
      "Q": 1.6225116886174276,
      "maxE": 0.00011107801735177336,
      "maxQ": 2.220446049250313e-15,
      "maxV": 0.015174117039851635,
      "maxJ": 0.0006365795497241811,
      "maxEdge": 9.530271696396989e-29,
      "virOverE": 1.0017716308446885,
      "j2": 1.568264635376381,
      "bound": 506.89570054303084,
      "angint": 7.057314427917478,
      "maxHi": 0.000002972516314761721,
      "finalJ": 0.0024476958997002324
    },
    {
      "name": "winding-two",
      "h": 0.04,
      "L": 3,
      "E": 3.046443119947137,
      "Q": 1.6225116886174271,
      "maxE": 0.00003375993903365071,
      "maxQ": 2.886579864025407e-15,
      "maxV": 0.004331340650268009,
      "maxJ": 0.00020833126230990207,
      "maxEdge": 1.737318653895429e-57,
      "virOverE": 1.0001311146527316,
      "j2": 1.5026138124923143,
      "bound": 491.3921886800537,
      "angint": 6.802894370883027,
      "maxHi": 0.000002957921351520832,
      "finalJ": 0.0013541349367013347
    }
  ],
  "extra": {
    "name": "golden",
    "h": 0.04,
    "L": 4,
    "E": 2.9995136456521796,
    "Q": 1.6225116886174271,
    "maxE": 0.0000324598480425653,
    "maxQ": 3.552713678800501e-15,
    "maxV": 0.006025581143211164,
    "maxJ": 0.00011312947846081611,
    "maxEdge": 1.7373432927780826e-57,
    "virOverE": 1.0017596159640654,
    "j2": 0.6583864833452922,
    "bound": 476.36932150838334,
    "angint": 4.90865882685119,
    "maxHi": 0.000027264380813207023,
    "finalJ": 0.0012962414187764472
  },
  "refinements": [
    {
      "name": "golden",
      "vir": 0.00548907879795113,
      "j2": 0.02085589624773554,
      "finalJ": 0.0007386255060836437
    },
    {
      "name": "non-golden",
      "vir": 0.005756549027206237,
      "j2": 0.018787025876318197,
      "finalJ": 0.0006670836681633508
    },
    {
      "name": "scrambled",
      "vir": 0.005482773139098729,
      "j2": 0.020938583041286707,
      "finalJ": 0.0006941593309462708
    },
    {
      "name": "power-control",
      "vir": 0.00449757526146255,
      "j2": 0.018619281569802193,
      "finalJ": 0.0008799023936374279
    },
    {
      "name": "linear-control",
      "vir": 0.00552369495880245,
      "j2": 0.021184851714265318,
      "finalJ": 0.0007881769911831137
    },
    {
      "name": "winding-two",
      "vir": 0.00164051619195682,
      "j2": 0.06565082288406665,
      "finalJ": 0.0010935609629988978
    }
  ],
  "randomPhase": 6.16131784992797
}
~~~

All embedded assertions succeeded in local execution. No CI or independent replay claimed. Manager handoff: the nonradial causal field still cannot store local angular charge indefinitely; compare outgoing flux rather than total Q, which is conserved. Next distinct route: self-generated attractive/reflecting material boundary with dynamical work and radiation ledger, not another positive quartic radial or angular sweep. Require independent confinement mechanism and measured spectral stability, no externally imposed logarithmic mirror or arithmetic spectrum. P1/G1 remains open. No user notification requested for this scoped application of known virial physics.
