# SC144 — exact rotational instability threshold in autonomous neutral compact gauge loop
2026-12-07. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result and executed numerical check; P1/G1 OPEN. Manager handoff: exact transverse stability boundary at energy per link 4J for a particular lattice mode, distinct from the 2J phase-slip barrier. No prime or zeta inputs and no arithmetic spectrum.

## Continuity
Root AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board through M145, main computation b5cf0ec0 and SC143 e0d0c719b0ba31d770fb23cd53b0b5653aaa009e read. User's separate physics-first directive overrides native queue for this lane. Retrieved prior conversation summaries: 30 Nov 17:40 light-cone, 1 Dec 06:14 log-time, 1 Dec 07:24 golden tunnel, 1 Dec 14:19 coupled spiral interference. Prior M92 and PA53 concern other parametric/Floquet models; prior gauge-constrained sideband instability also recovered in summary, not this rotating compact-link calculation. Full historical receipts, all auxiliary files and latest native CI not retrieved; no novelty or native CI claim. M145 uniform breathing is distinct. Selected N=12 to realize transverse eigenvalue 3, uniform J, neutral sector, arbitrary energy control and phase preparation; none are claimed fundamental constants. No old files, workflows, gate or schedule edited.

## Exact result
SC143 neutral equations d'=-M e, e'=J sin(d), M=3I-adjacency on periodic ring, H=e^T M e/2+sum J(1-cos d). For uniform J and the uniform rotating orbit theta=-d, e=theta', energy per link E=e²/2+J(1-cos theta)>2J. Transverse Fourier perturbation y obeys y''+m J cos(theta(t)) y=0, m=3-2cos(2pi k/N). This follows by differentiating exact constrained dynamics; autonomous rotation draws on initial conserved energy. Set x=2J/E in (0,1), u=sqrt(E/2)t; sin(theta/2)=sn(u|x), cos(theta)=1-2sn²(u|x), theta increasing from zero. Then -y_uu+2m x sn²(u|x)y=m x y. Coefficient period 2K(x), physical period 2K(x)/sqrt(E/2). For k=N/4 (N divisible by four), m=3 and this is the order-two Lamé problem.

Derive the three lowest periodic/antiperiodic edges by substitution: positive periodic solution 1-A sn² with A=1+x-sqrt(1-x+x²) in (0,1), eigenvalue h0=2A. The antiperiodic solutions cn dn and sn dn have eigenvalues h1=1+x and h2=1+4x respectively. Differentiating sn'=cn dn, cn'=-sn dn, dn'=-x sn cn verifies these. Positive periodic solution is ground state, the two antiperiodic solutions each have one zero per coefficient period (count half-open intervals), hence are the first antiperiodic pair by Sturm oscillation on a periodic cell. Standard one-dimensional Hill spectral ordering gives first stable band [h0,h1], first open gap (h1,h2); bounded Floquet multipliers on the unit circle in the band interior, real reciprocal multipliers in the gap. h=3x lies strictly above h0 (square 2sqrt(1-x+x²)>2-x, difference of squares 3x²>0), below h2, and crosses h1 exactly at x=1/2. Thus this mode is exponentially unstable for 2J<E<4J and spectrally stable for E>4J. At E=4J trace=-2, no exponential growth, possible Jordan secular solution; do not assert boundedness at edge. Other modes have different stability, and stability of this one mode does not imply full orbit stability. Neutral uniform mode m=1 has periodic time-shift solution, trace +2.

Physical prediction: a calibrated rotor/gauge circuit ring in the neutral sector, prepared in coherent flux rotation, then weakly perturbed in spatial quarter-lattice mode, changes its linear growth sign at independently measured E=4J (twice the local barrier 2J), not at a universal frequency. Observe stroboscopic perturbation amplitude and phase, estimate multiplier and compare energy and J. Phase changes of the initial mode do not change Floquet spectrum; equal-amplitude spatial phase changes can change local signals but not Fourier norm at linear order. This is an ideal classical lattice, not a claim about actual electromagnetism or RH. The transition is ordinary parametric instability of an autonomous periodic orbit. It is not a new fundamental physical law; no arithmetic spectrum generated.

## Executed checks
Executed local JavaScript. 63 monodromies at two resolutions (RK4 in angular coordinate, exact conserved orbit speed), 30 full nonlinear neutral-lattice velocity Verlet runs at E=3 and 5 in J=1 units, five profiles, two timesteps and two perturbation scales (fine step repeated at lower amplitude). Initial d zero-mean RMS epsilon, uniform e adjusted to make total H/N exactly E; relative phase and power controls use independently prescribed shapes, no fitted data. Fourier tangent prediction uses independently integrated monodromy, not nonlinear data. Report relative spatial RMS difference after one full unperturbed period, not asymptotic nonlinear Lyapunov exponent. Finite energy and finite time; no laboratory, independent audit or full-system stability classification. No independent interval certificate of floating results; analytic threshold does not depend on floating results. All programmed assertions passed. Next: determine whether instability saturates into persistent energy-independent recurrences or simply destroys coherent rotation; use multiple observation windows, controls and conserved energy, no prime embedding.

## Reproduction
~~~javascript
function experiment(){
 const N=12, pi=Math.PI, tau=2*pi, phi=(1+Math.sqrt(5))/2;
 function mon(E,m,n){
  const h=tau/n;let z=[1,0,0,1,0];
  function f(x,a){let r=1/Math.sqrt(2*(E-1+Math.cos(x))),c=-m*Math.cos(x)*r;return [r*a[1],c*a[0],r*a[3],c*a[2],r]}
  for(let j=0;j<n;j++){let x=j*h,a=f(x,z),b=f(x+h/2,z.map((v,i)=>v+h*a[i]/2)),c=f(x+h/2,z.map((v,i)=>v+h*b[i]/2)),d=f(x+h,z.map((v,i)=>v+h*c[i]));z=z.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
  return {a:z[0],b:z[2],c:z[1],d:z[3],P:z[4],trace:z[0]+z[3],det:z[0]*z[3]-z[1]*z[2]}
 }
 let rows=[],md=0,mt=0;
 for(let E of [2.1,2.5,3,3.9,4,4.1,5,8,16])for(let k=0;k<=6;k++){
  let m=3-2*Math.cos(tau*k/N),a=mon(E,m,2048),b=mon(E,m,4096);
  md=Math.max(md,Math.abs(b.det-1));mt=Math.max(mt,Math.abs(a.trace-b.trace));
  if(k===0&&Math.abs(b.trace-2)>1e-5)throw Error("neutral trace");
  if(k===3&&E!==4&&((E<4)!==(Math.abs(b.trace)>2)))throw Error("Lamé threshold");
  if(k===3&&E===4&&Math.abs(b.trace+2)>1e-6)throw Error("edge");
  rows.push({E,k,m,trace:b.trace,growth:Math.abs(b.trace)>2?Math.acosh(Math.abs(b.trace)/2)/b.P:0,P:b.P});
 }
 if(md>1e-4||mt>1e-3)throw Error(JSON.stringify({md,mt}));
 let seed=144;const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 const phases=Array.from({length:5},()=>tau*rand());
 const shapes=[["single",i=>Math.cos(tau*3*i/N)],["golden",i=>Array.from({length:5},(_,k)=>Math.cos(tau*(k+1)*i/N+tau*k/phi)).reduce((a,b)=>a+b,0)],["non-golden",i=>Array.from({length:5},(_,k)=>Math.cos(tau*(k+1)*i/N+tau*k/Math.sqrt(2))).reduce((a,b)=>a+b,0)],["random",i=>Array.from({length:5},(_,k)=>Math.cos(tau*(k+1)*i/N+phases[k])).reduce((a,b)=>a+b,0)],["power",i=>Array.from({length:5},(_,k)=>Math.cos(tau*(k+1)*i/N)/(k+1)**2).reduce((a,b)=>a+b,0)]];
 function mean(a){return a.reduce((x,y)=>x+y,0)/N}
 function norm(a){return Math.sqrt(mean(a.map(x=>x*x)))}
 const M=a=>a.map((x,i)=>3*x-a[(i+N-1)%N]-a[(i+1)%N]);
 function nonlinear(E,shape,eps,steps){
  let v=Array.from({length:N},(_,i)=>shape(i)),av=mean(v);v=v.map(x=>x-av);let nv=norm(v);v=v.map(x=>x/nv);
  let d=v.map(x=>eps*x),e=d.map(()=>Math.sqrt(2*(E-mean(d.map(x=>1-Math.cos(x))))));let initial=e[0];
  const P=mon(E,1,4096).P, h=P/steps, a=Array.from({length:N},()=>0);let err=0;
  function energy(){let me=M(e);return mean(d.map((x,i)=>1-Math.cos(x)+e[i]*me[i]/2))}
  for(let j=0;j<steps;j++){
   for(let i=0;i<N;i++)e[i]+=h*Math.sin(d[i])/2;
   const me=M(e);for(let i=0;i<N;i++)d[i]-=h*me[i];
   for(let i=0;i<N;i++)e[i]+=h*Math.sin(d[i])/2;
   if(j%32===0||j===steps-1)err=Math.max(err,Math.abs(energy()/E-1));
  }
  const dm=mean(d), obs=d.map(x=>(x-dm)/eps);let pred=a.slice();
  for(let k=1;k<N;k++){
   const w=tau*k/N, m=3-2*Math.cos(w), coef=mon(E,m,4096).a;
   const re=mean(v.map((x,i)=>x*Math.cos(w*i))),im=-mean(v.map((x,i)=>x*Math.sin(w*i)));
   for(let i=0;i<N;i++)pred[i]+=coef*(re*Math.cos(w*i)-im*Math.sin(w*i));
  }
  return {E,eps,steps,err,observed:norm(obs),predicted:norm(pred),relative:norm(obs.map((x,i)=>x-pred[i]))/Math.max(norm(pred),1),initial};
 }
 let controls=[];
 for(let E of [3,5])for(let [name,shape] of shapes){
  let coarse=nonlinear(E,shape,1e-6,2048),fine=nonlinear(E,shape,1e-6,4096),small=nonlinear(E,shape,1e-7,4096);
  if(fine.err>1e-4||fine.relative>0.01||small.relative>0.01)throw Error(JSON.stringify({name,coarse,fine,small}));
  controls.push({name,coarse,fine,small});
 }
 return {N,phases,md,mt,rows,controls};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Actual output
~~~json
{
  "N": 12,
  "phases": [
    1.8339079935604943,
    2.1357118129924144,
    2.6233868001673972,
    6.272023786440303,
    2.2319035935718943
  ],
  "md": 5.587935447692871e-9,
  "mt": 0.000004134395112487255,
  "rows": [
    {
      "E": 2.1,
      "k": 0,
      "m": 1,
      "trace": 1.9999999999981202,
      "growth": 0,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": -7.994091847930576,
      "growth": 0.3604570053975227,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": -89.84003496255352,
      "growth": 0.7860194996713988,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 3,
      "m": 3,
      "trace": -462.7291786355677,
      "growth": 1.0724787805953921,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -1451.5005935887016,
      "growth": 1.2722582927756731,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -2850.6321787904462,
      "growth": 1.3902061654114044,
      "P": 5.722385744397795
    },
    {
      "E": 2.1,
      "k": 6,
      "m": 5,
      "trace": -3560.6246005262774,
      "growth": 1.4290702417557342,
      "P": 5.722385744397795
    },
    {
      "E": 2.5,
      "k": 0,
      "m": 1,
      "trace": 2.0000000000000444,
      "growth": 5.219021126917192e-8,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 0.5551966748312469,
      "growth": 0,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": -7.825081189704212,
      "growth": 0.5053696639955337,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 3,
      "m": 3,
      "trace": -33.04151115490724,
      "growth": 0.8660254037842566,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -79.28916382085968,
      "growth": 1.0829981086786833,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -129.4573409193207,
      "growth": 1.204437495534859,
      "P": 4.037811639956854
    },
    {
      "E": 2.5,
      "k": 6,
      "m": 5,
      "trace": -151.65342265426776,
      "growth": 1.2436326326318965,
      "P": 4.037811639956854
    },
    {
      "E": 3,
      "k": 0,
      "m": 1,
      "trace": 2.0000000000000497,
      "growth": 6.731106508852988e-8,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.420562509273011,
      "growth": 0,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": -1.6578491132479316,
      "growth": 0,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 3,
      "m": 3,
      "trace": -9.939817357638827,
      "growth": 0.6900329865693016,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -23.673329086596667,
      "growth": 0.9545113610468804,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -37.552925846687685,
      "growth": 1.0940957100519626,
      "P": 3.3132763404731858
    },
    {
      "E": 3,
      "k": 6,
      "m": 5,
      "trace": -43.48189035958012,
      "growth": 1.138394392269205,
      "P": 3.3132763404731858
    },
    {
      "E": 3.9,
      "k": 0,
      "m": 1,
      "trace": 2.0000000000000218,
      "growth": 5.522304126848752e-8,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.770127137050891,
      "growth": 0,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 0.6047967387300148,
      "growth": 0,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 3,
      "m": 3,
      "trace": -2.343715264471212,
      "growth": 0.2164482208488747,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -6.968474313822583,
      "growth": 0.7188184201968382,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -11.466176909311114,
      "growth": 0.9103291429126776,
      "P": 2.6712395116186105
    },
    {
      "E": 3.9,
      "k": 6,
      "m": 5,
      "trace": -13.352180241890398,
      "growth": 0.9680984247555027,
      "P": 2.6712395116186105
    },
    {
      "E": 4,
      "k": 0,
      "m": 1,
      "trace": 2.0000000000000164,
      "growth": 4.8887041108720685e-8,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.7873156330504048,
      "growth": 0,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 0.7118758258535475,
      "growth": 0,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 3,
      "m": 3,
      "trace": -1.999999999999687,
      "growth": 0,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -6.240517963744651,
      "growth": 0.6881373582127,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -10.35583939425193,
      "growth": 0.8878877486625742,
      "P": 2.622057554292124
    },
    {
      "E": 4,
      "k": 6,
      "m": 5,
      "trace": -12.079768083519753,
      "growth": 0.9475792850268334,
      "P": 2.622057554292124
    },
    {
      "E": 4.1,
      "k": 0,
      "m": 1,
      "trace": 2.000000000000023,
      "growth": 5.899992184179301e-8,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.8025798018594845,
      "growth": 0,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 0.8066112648978522,
      "growth": 0,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 3,
      "m": 3,
      "trace": -1.6972428199312075,
      "growth": 0,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -5.60166594402463,
      "growth": 0.6559741543897829,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -9.3836420798322,
      "growth": 0.8647993084858571,
      "P": 2.575641096825955
    },
    {
      "E": 4.1,
      "k": 6,
      "m": 5,
      "trace": -10.96650516025058,
      "growth": 0.9265362912260887,
      "P": 2.575641096825955
    },
    {
      "E": 5,
      "k": 0,
      "m": 1,
      "trace": 2.0000000000000107,
      "growth": 4.5916248507849925e-8,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.8873229948134729,
      "growth": 0,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 1.3263058655161197,
      "growth": 0,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 3,
      "m": 3,
      "trace": -0.05962826002452866,
      "growth": 0,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": -2.186642926020369,
      "growth": 0.19068228988753264,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 5,
      "m": 4.732050807568878,
      "trace": -4.224644127860958,
      "growth": 0.6135493395380159,
      "P": 2.248403919593334
    },
    {
      "E": 5,
      "k": 6,
      "m": 5,
      "trace": -5.073225974748921,
      "growth": 0.7038952684603672,
      "P": 2.248403919593334
    },
    {
      "E": 8,
      "k": 0,
      "m": 1,
      "trace": 2.000000000000008,
      "growth": 5.3036896541555366e-8,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.9649812677407845,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 1.792828662596642,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 3,
      "m": 3,
      "trace": 1.3747247115274968,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": 0.7429508643925217,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 5,
      "m": 4.732050807568878,
      "trace": 0.14398076439024016,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 8,
      "k": 6,
      "m": 5,
      "trace": -0.10418562175150234,
      "growth": 0,
      "P": 1.685750354812596
    },
    {
      "E": 16,
      "k": 0,
      "m": 1,
      "trace": 1.9999999999999971,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 1,
      "m": 1.2679491924311226,
      "trace": 1.9925111116542675,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 2,
      "m": 1.9999999999999998,
      "trace": 1.9558675545460718,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 3,
      "m": 3,
      "trace": 1.8674300056269013,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 4,
      "m": 3.9999999999999996,
      "trace": 1.7345629896568835,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 5,
      "m": 4.732050807568878,
      "trace": 1.6090847484775632,
      "growth": 0,
      "P": 1.148105728739063
    },
    {
      "E": 16,
      "k": 6,
      "m": 5,
      "trace": 1.5571906425133233,
      "growth": 0,
      "P": 1.148105728739063
    }
  ],
  "controls": [
    {
      "name": "single",
      "coarse": {
        "E": 3,
        "eps": 0.000001,
        "steps": 2048,
        "err": 5.888044285473626e-7,
        "observed": 4.969897909063066,
        "predicted": 4.969908678819419,
        "relative": 0.000002173717301791177,
        "initial": 2.449489742782974
      },
      "fine": {
        "E": 3,
        "eps": 0.000001,
        "steps": 4096,
        "err": 1.4722379959586362e-7,
        "observed": 4.969905944796454,
        "predicted": 4.969908678819419,
        "relative": 6.370383626938077e-7,
        "initial": 2.449489742782974
      },
      "small": {
        "E": 3,
        "eps": 1e-7,
        "steps": 4096,
        "err": 1.472237936006593e-7,
        "observed": 4.9699063137685515,
        "predicted": 4.969908678819419,
        "relative": 6.918447304938749e-7,
        "initial": 2.449489742783176
      }
    },
    {
      "name": "golden",
      "coarse": {
        "E": 3,
        "eps": 0.000001,
        "steps": 2048,
        "err": 5.888044307678086e-7,
        "observed": 10.183822994099343,
        "predicted": 10.183847947405221,
        "relative": 0.000004134514013477225,
        "initial": 2.449489742782974
      },
      "fine": {
        "E": 3,
        "eps": 0.000001,
        "steps": 4096,
        "err": 1.4722380514697875e-7,
        "observed": 10.183847771118273,
        "predicted": 10.183847947405221,
        "relative": 0.0000031614864958036746,
        "initial": 2.449489742782974
      },
      "small": {
        "E": 3,
        "eps": 1e-7,
        "steps": 4096,
        "err": 1.4722380647924638e-7,
        "observed": 10.18384045774604,
        "predicted": 10.183847947405221,
        "relative": 8.055947377048262e-7,
        "initial": 2.449489742783176
      }
    },
    {
      "name": "non-golden",
      "coarse": {
        "E": 3,
        "eps": 0.000001,
        "steps": 2048,
        "err": 5.888044303237194e-7,
        "observed": 10.183823879340602,
        "predicted": 10.183847947405223,
        "relative": 0.0000044462756982175365,
        "initial": 2.449489742782974
      },
      "fine": {
        "E": 3,
        "eps": 0.000001,
        "steps": 4096,
        "err": 1.4722380647924638e-7,
        "observed": 10.18384903306331,
        "predicted": 10.183847947405223,
        "relative": 0.000003644263160443028,
        "initial": 2.449489742782974
      },
      "small": {
        "E": 3,
        "eps": 1e-7,
        "steps": 4096,
        "err": 1.4722380359266651e-7,
        "observed": 10.183842308850307,
        "predicted": 10.183847947405223,
        "relative": 7.966291451709845e-7,
        "initial": 2.449489742783176
      }
    },
    {
      "name": "random",
      "coarse": {
        "E": 3,
        "eps": 0.000001,
        "steps": 2048,
        "err": 5.888044285473626e-7,
        "observed": 10.18381161463082,
        "predicted": 10.183847947405228,
        "relative": 0.000004570640733733044,
        "initial": 2.449489742782974
      },
      "fine": {
        "E": 3,
        "eps": 0.000001,
        "steps": 4096,
        "err": 1.4722380581311256e-7,
        "observed": 10.183836496880366,
        "predicted": 10.183847947405228,
        "relative": 0.0000031042753248074074,
        "initial": 2.449489742782974
      },
      "small": {
        "E": 3,
        "eps": 1e-7,
        "steps": 4096,
        "err": 1.4722380492493414e-7,
        "observed": 10.183838249959992,
        "predicted": 10.183847947405228,
        "relative": 0.0000010792363633459825,
        "initial": 2.449489742783176
      }
    },
    {
      "name": "power",
      "coarse": {
        "E": 3,
        "eps": 0.000001,
        "steps": 2048,
        "err": 5.888044303237194e-7,
        "observed": 1.3482244345566499,
        "predicted": 1.3482234840106782,
        "relative": 0.0000027023262888849987,
        "initial": 2.449489742782974
      },
      "fine": {
        "E": 3,
        "eps": 0.000001,
        "steps": 4096,
        "err": 1.472238029265327e-7,
        "observed": 1.3482264589433453,
        "predicted": 1.3482234840106782,
        "relative": 0.0000036661435702378598,
        "initial": 2.449489742782974
      },
      "small": {
        "E": 3,
        "eps": 1e-7,
        "steps": 4096,
        "err": 1.4722380181630967e-7,
        "observed": 1.3482226298407662,
        "predicted": 1.3482234840106782,
        "relative": 0.000002270315765616191,
        "initial": 2.449489742783176
      }
    },
    {
      "name": "single",
      "coarse": {
        "E": 5,
        "eps": 0.000001,
        "steps": 2048,
        "err": 3.21408519576849e-7,
        "observed": 0.02981434341819386,
        "predicted": 0.029814130012269378,
        "relative": 0.000004125324597924075,
        "initial": 3.162277660168221
      },
      "fine": {
        "E": 5,
        "eps": 0.000001,
        "steps": 4096,
        "err": 8.03521476022695e-8,
        "observed": 0.029814289963352544,
        "predicted": 0.029814130012269378,
        "relative": 0.000003566950378785516,
        "initial": 3.162277660168221
      },
      "small": {
        "E": 5,
        "eps": 1e-7,
        "steps": 4096,
        "err": 8.035214449364503e-8,
        "observed": 0.029814099463458494,
        "predicted": 0.029814130012269378,
        "relative": 7.02347069858207e-7,
        "initial": 3.1622776601683777
      }
    },
    {
      "name": "golden",
      "coarse": {
        "E": 5,
        "eps": 0.000001,
        "steps": 2048,
        "err": 3.2140852024298283e-7,
        "observed": 1.1822330146754818,
        "predicted": 1.1822363587293556,
        "relative": 0.000005498961128691872,
        "initial": 3.162277660168221
      },
      "fine": {
        "E": 5,
        "eps": 0.000001,
        "steps": 4096,
        "err": 8.035214671409108e-8,
        "observed": 1.1822329363273845,
        "predicted": 1.1822363587293556,
        "relative": 0.000005478119755395582,
        "initial": 3.162277660168221
      },
      "small": {
        "E": 5,
        "eps": 1e-7,
        "steps": 4096,
        "err": 8.035214360546661e-8,
        "observed": 1.1822363777083265,
        "predicted": 1.1822363587293556,
        "relative": 0.0000012517436461769627,
        "initial": 3.1622776601683777
      }
    },
    {
      "name": "non-golden",
      "coarse": {
        "E": 5,
        "eps": 0.000001,
        "steps": 2048,
        "err": 3.2140852068707204e-7,
        "observed": 1.182234578309854,
        "predicted": 1.1822363587293552,
        "relative": 0.0000027077357501076878,
        "initial": 3.162277660168221
      },
      "fine": {
        "E": 5,
        "eps": 0.000001,
        "steps": 4096,
        "err": 8.035214515977884e-8,
        "observed": 1.1822344455418072,
        "predicted": 1.1822363587293552,
        "relative": 0.0000027581270234613113,
        "initial": 3.162277660168221
      },
      "small": {
        "E": 5,
        "eps": 1e-7,
        "steps": 4096,
        "err": 8.035214227319898e-8,
        "observed": 1.1822365275244513,
        "predicted": 1.1822363587293552,
        "relative": 8.361356835509905e-7,
        "initial": 3.1622776601683777
      }
    },
    {
      "name": "random",
      "coarse": {
        "E": 5,
        "eps": 0.000001,
        "steps": 2048,
        "err": 3.214085242397857e-7,
        "observed": 1.1822377335477752,
        "predicted": 1.1822363587293558,
        "relative": 0.000002180132201353661,
        "initial": 3.162277660168221
      },
      "fine": {
        "E": 5,
        "eps": 0.000001,
        "steps": 4096,
        "err": 8.035214515977884e-8,
        "observed": 1.1822377448546721,
        "predicted": 1.1822363587293558,
        "relative": 0.0000021601102436634346,
        "initial": 3.162277660168221
      },
      "small": {
        "E": 5,
        "eps": 1e-7,
        "steps": 4096,
        "err": 8.035214427160042e-8,
        "observed": 1.1822373285431755,
        "predicted": 1.1822363587293558,
        "relative": 0.0000011404260958702472,
        "initial": 3.1622776601683777
      }
    },
    {
      "name": "power",
      "coarse": {
        "E": 5,
        "eps": 0.000001,
        "steps": 2048,
        "err": 3.214085233516073e-7,
        "observed": 0.927710589831051,
        "predicted": 0.9277108611560454,
        "relative": 0.0000017250682693707203,
        "initial": 3.162277660168221
      },
      "fine": {
        "E": 5,
        "eps": 0.000001,
        "steps": 4096,
        "err": 8.03521429393328e-8,
        "observed": 0.9277105739738423,
        "predicted": 0.9277108611560454,
        "relative": 0.0000017111874909089131,
        "initial": 3.162277660168221
      },
      "small": {
        "E": 5,
        "eps": 1e-7,
        "steps": 4096,
        "err": 8.035214404955582e-8,
        "observed": 0.9277108051069967,
        "predicted": 0.9277108611560454,
        "relative": 8.719881521838107e-7,
        "initial": 3.1622776601683777
      }
    }
  ]
}
~~~
