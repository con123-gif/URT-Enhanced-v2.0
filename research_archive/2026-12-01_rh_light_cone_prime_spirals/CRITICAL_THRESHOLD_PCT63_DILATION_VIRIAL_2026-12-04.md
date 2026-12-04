# PCT63 — reciprocal dilation force excludes fixed-width dark-mode self-locking
2026-12-04. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (restricted analytical obstruction); numerical finite Galerkin consistency checks, independent audit outstanding. P1/G1 OPEN. No notification.

Preflight root AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cf, BOARD 8b45ce7b M63 tail, root unrelated CI PASS 0003712 run 47304173330. PCT62 exact prior commit 16507c4fc774b7eb20ea93ea4acdf377728f8a8b reviewed: fixed uniform coherent footprint has integer dark roots and independent bare-frequency tuning; PCT61 independent ports no-dark result. PCT53–60 conversation reports reviewed, not all archived raw code. Manager M63 free adiabatic gas ray budget is distinct; retain M61 continuum footprint lane. No changes to schedules or protected files. Background waveguide dark-mode physics is known, e.g. https://doi.org/10.1103/PhysRevResearch.2.043014 and https://doi.org/10.1103/p67j-1r3b (abstracts consulted); no literature novelty claim.

Physical hypothesis: allow the width of a coherent radiation contact to vary reciprocally, rather than tuning the geometry externally. Does radiation select a stable dark contact? Consider centered f_L(x)=f_1(x/L)/L, positive width L, compact normalized footprint; field u on infinite line, oscillator q, width mass M>0, potential V(L). Units as PCT62 using an independent reference width and wave speed; L is measured relative to that width. Dimensionless action
Lag = (qdot²-Omega²q²)/2 + M Ldot²/2 - V(L) + integral (u_t²-u_x²)/2 dx + g q integral f_L u_t dx.
The same reciprocal field equations now have u_tt-u_xx=-g(f_L qdot+q partial_L f_L Ldot). qddot+Omega²q=g integral f_L u_t; M Lddot=-V'(L)+g q integral partial_L f_L u_t. E=(qdot²+Omega²q²+M Ldot²)/2+V+Efield conserved by direct differentiation; field work cancels BOTH mechanical works. Center fixed, no spatial momentum claim. Coupling shape and mass are chosen independent model inputs. For sharp f use distributional derivative or smooth limit.

Exact virial: for a nontrivial localized time-periodic state with L held constant, make the joint variation L -> lambda L, u(t,x)->u(t,x/lambda), q unchanged. Over one period the coupling is exactly invariant by substitution; field kinetic action scales lambda and gradient action scales 1/lambda. If all coordinates are autonomous and satisfy EL, the action derivative at lambda=1 vanishes (periodic boundary in time, localized in space), yielding L V'(L)=average Efield. In particular no freely dilating contact with V constant can hold a static nonzero-radiation-free oscillatory state with nonzero field energy. More generally, for fixed external L the variation of u alone is stationary on the harmonic solution, so the measured mean generalized outward force F=g q integral partial_L f_L u_t satisfies L average F=average Efield. This identity holds for any localized periodic fixed-width field with this coupling and finite dilation variation, not only harmonic or uniform. No assertion about periodic moving-width states, externally stressed contact, finite ring virial, collapse, or asymptotic dynamics. A restoring force can balance the time average but need not balance instantaneous force.

Flat uniform example: omega L=2pi n, Omega²=omega²-g²/L>0. q=A cos omega t, u_t=-g q/L [1-cos(omega(x+L/2))] inside and zero outside; at fixed L u_x=-g A/L sin(omega t) sin(omega(x+L/2)). Thus F(t)=g² q²/L², mean g² A²/(2L²), mean field energy g² A²/(2L). Independent force measurement predicts initial acceleration g² A²/(ML²) at peak displacement when support released; same force at same A,L,g for all eligible integer n, prime or composite. This is not an arithmetic-selection law. A static exact dark mode cannot be a freely dilating equilibrium even when tuned, so passive width relaxation is not sufficient in this specific dilation-only model.

Executed finite periodic ring Galerkin check (R=15.7, cosine modes including zero mode; exact reciprocal ODEs from truncated action). Prepared dark frequency for flat n=1,2,4, symmetric triangular piecewise-linear power profile (convolution of two boxes), and randomized positive mixture of box convolutions with common box factor. Both nonflat shapes have intentionally prepared form-factor zeros; random mixture is a structured control, not generic arbitrary random material. Bare stiffness set from finite-mode harmonic eigencondition, deliberate tuning solely for initial preparation. Compare externally fixed width, released width and zero-coupling null, two simultaneous dt/mode refinements. T=5 before nominal ring return, but finite spectral truncation is nonlocal. 24 integrations, all final assertions passed. Initial JS syntax error (unparenthesized negative exponentiation base) corrected prior to execution. Energy relative maximum 5.598727501610057e-7; fine fixed-width virial relative maximum 0.0005271507915258948; max free displacement refinement 0.0025031627352400942. All coupled free widths grew over the observation period, uncoupled stayed constant. No conclusion about late-time attractors, continuum convergence or prime selection; no PDE/experimental validation. Parameters and initial preparations chosen by investigator.

Exact executable JavaScript (Node or equivalent):
~~~javascript
function experiment(){
 const R=15.7,T=5,sinc=x=>Math.abs(x)<1e-6?1-x*x/6:Math.sin(x)/x,ds=x=>Math.abs(x)<1e-5?-x/3+x*x*x/30:(x*Math.cos(x)-Math.sin(x))/(x*x);
 const random=[];let seed=631204;for(let i=0;i<4;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;random.push(.15+.25*seed/4294967296)}
 const specs=[["flat",1,2,10,1],["flat",2,2,10,1],["flat",4,2,10,1],["tri",1,2,10,1],["random",1,1.7,12,1.1],["flat",1,0,10,1]];
 function sim(N,dt,spec,free){
  const [shape,n,g,M,L0]=spec,A=.7,a=shape==="flat"?1:shape==="tri"?.5:.6,omega=2*Math.PI*n/(a*L0),D=N+1,dim=4+2*D;
  const k=Float64Array.from({length:D},(_,i)=>2*Math.PI*i/R),norm=Float64Array.from({length:D},(_,i)=>Math.sqrt((i?2:1)/R)),f=new Float64Array(D),df=new Float64Array(D);
  function profile(L){for(let i=0;i<D;i++){const h=k[i]/2,x=h*a*L,sa=sinc(x),da=ds(x)*h*a;let sb=1,db=0;
   if(shape!=="flat"){const bs=shape==="tri"?[.5]:random;sb=0;for(const b of bs){sb+=sinc(h*b*L)/bs.length;db+=ds(h*b*L)*h*b/bs.length;}}
   f[i]=norm[i]*sa*sb;df[i]=norm[i]*(da*sb+sa*db);
  }}
  profile(L0);let z=new Float64Array(dim);z[0]=A;z[2]=L0;let su=0;
  for(let i=0;i<D;i++){z[4+D+i]=-g*omega*omega*A*f[i]/(omega*omega-k[i]*k[i]);su+=f[i]*z[4+D+i];}
  const om2=omega*omega+g*su/A;if(!(om2>0))throw Error("negative stiffness");
  function energy(y){let E=.5*(y[1]**2+om2*y[0]**2+M*y[3]**2),field=0;for(let i=0;i<D;i++)field+=.5*(y[4+D+i]**2+(k[i]*y[4+i])**2);return [E+field,field]}
  function rhs(y,out){let q=y[0],v=y[1],L=y[2],w=y[3],F=0,S=0;profile(L);for(let i=0;i<D;i++){const u=y[4+i],p=y[4+D+i];F+=df[i]*p;S+=f[i]*p;out[4+i]=p;out[4+D+i]=-(k[i]**2)*u-g*(f[i]*v+df[i]*w*q);}
   out[0]=v;out[1]=-om2*q+g*S;out[2]=free?w:0;out[3]=free?g*q*F/M:0;return g*q*F;}
  const b1=new Float64Array(dim),b2=new Float64Array(dim),b3=new Float64Array(dim),b4=new Float64Array(dim),tmp=new Float64Array(dim),E0=energy(z)[0];let maxE=0,avgF=0,avgField=0,maxL=0;const steps=Math.round(T/dt),period=2*Math.PI/omega,avgSteps=Math.floor(Math.floor(T/period)*period/dt);
  for(let j=0;j<steps;j++){const force=rhs(z,b1);if(j<avgSteps){avgF+=force;avgField+=energy(z)[1];}
   for(let i=0;i<dim;i++)tmp[i]=z[i]+dt*b1[i]/2;rhs(tmp,b2);for(let i=0;i<dim;i++)tmp[i]=z[i]+dt*b2[i]/2;rhs(tmp,b3);for(let i=0;i<dim;i++)tmp[i]=z[i]+dt*b3[i];rhs(tmp,b4);
   for(let i=0;i<dim;i++)z[i]+=dt*(b1[i]+2*b2[i]+2*b3[i]+b4[i])/6;
   if(j%20===0||j===steps-1)maxE=Math.max(maxE,Math.abs(energy(z)[0]/E0-1));maxL=Math.max(maxL,Math.abs(z[2]-L0));
  }
  return {shape,n,g,M,L0,N,dt,free,omega,om2,avgF:avgF/avgSteps,avgField:avgField/avgSteps,virial:Math.abs(L0*avgF-avgField)/Math.max(1e-15,avgField),dL:z[2]-L0,maxL,vL:z[3],maxE,fieldFinal:energy(z)[1]/E0};
 }
 const results=[];for(const spec of specs)for(const free of [false,true])for(const N of [96,192])results.push(sim(N,N===96?.002:.001,spec,free));
 const maxE=Math.max(...results.map(r=>r.maxE)),maxVir=Math.max(...results.filter(r=>!r.free&&r.g>0&&r.N===192).map(r=>r.virial)),ref=Math.max(...results.filter(r=>r.free&&r.N===192).map(r=>Math.abs(r.dL-results.find(s=>s.N===96&&s.free&&s.shape===r.shape&&s.n===r.n&&s.g===r.g).dL)));
 if(!(maxE<.001&&maxVir<.02&&ref<.03&&results.filter(r=>r.free&&r.g>0).every(r=>r.dL>0)&&results.filter(r=>r.g===0).every(r=>r.dL===0)))throw Error(JSON.stringify({maxE,maxVir,ref,results}));
 return {results,maxE,maxVir,ref,random};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Executed receipt:
~~~json
{
  "results": [
    {
      "shape": "flat",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 6.283185307179586,
      "om2": 35.477792616359345,
      "avgF": 0.9800068142173892,
      "avgField": 0.9799208745352207,
      "virial": 0.0000877006342060276,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 1.3672962762001362e-10,
      "fieldFinal": 0.144655505231532
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 6.283185307179586,
      "om2": 35.478341135293604,
      "avgF": 0.9800195939537482,
      "avgField": 0.9799905554575861,
      "virial": 0.000029631404099174768,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 4.267919351264027e-12,
      "fieldFinal": 0.1446538016388715
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 6.283185307179586,
      "om2": 35.477792616359345,
      "avgF": 0.41502095551210805,
      "avgField": 1.20211199256101,
      "virial": 0.6547568295796328,
      "dL": 0.7886281296089606,
      "maxL": 0.7886281296089606,
      "vL": 0.2073243633632333,
      "maxE": 1.1660417076342355e-10,
      "fieldFinal": 0.2472391455920932
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 6.283185307179586,
      "om2": 35.478341135293604,
      "avgF": 0.4147622055495005,
      "avgField": 1.2022069475049995,
      "virial": 0.6549993273535165,
      "dL": 0.7884749376990743,
      "maxL": 0.7884749376990743,
      "vL": 0.2072879787475865,
      "maxE": 3.3733016380210756e-12,
      "fieldFinal": 0.24723280354729676
    },
    {
      "shape": "flat",
      "n": 2,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 12.566370614359172,
      "om2": 153.91103686023985,
      "avgF": 0.9800052736029292,
      "avgField": 0.9796309407408624,
      "virial": 0.0003821162097879235,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 8.750093982712315e-9,
      "fieldFinal": 0.037519721064963735
    },
    {
      "shape": "flat",
      "n": 2,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 12.566370614359172,
      "om2": 153.91336070978855,
      "avgF": 0.980079326190483,
      "avgField": 0.979960790284858,
      "virial": 0.00012095984533269104,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 2.734646953328479e-10,
      "fieldFinal": 0.03752028586851564
    },
    {
      "shape": "flat",
      "n": 2,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 12.566370614359172,
      "om2": 153.91103686023985,
      "avgF": 0.4132760781730942,
      "avgField": 1.6937999721493562,
      "virial": 0.7560065621865223,
      "dL": 0.7034023926552397,
      "maxL": 0.7034023926552397,
      "vL": 0.20649162474085697,
      "maxE": 8.562381470511582e-9,
      "fieldFinal": 0.07519067783188817
    },
    {
      "shape": "flat",
      "n": 2,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 12.566370614359172,
      "om2": 153.91336070978855,
      "avgF": 0.4127863103600534,
      "avgField": 1.69428779073349,
      "virial": 0.7563658826926031,
      "dL": 0.7028993042744145,
      "maxL": 0.7028993042744145,
      "vL": 0.20631995600460984,
      "maxE": 2.664176657063422e-10,
      "fieldFinal": 0.07522252107751505
    },
    {
      "shape": "flat",
      "n": 4,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 25.132741228718345,
      "om2": 627.6410522246088,
      "avgF": 0.9792659065660404,
      "avgField": 0.9769417183417282,
      "virial": 0.002379044911970161,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 5.598727501610057e-7,
      "fieldFinal": 0.00946021946442504
    },
    {
      "shape": "flat",
      "n": 4,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 25.132741228718345,
      "om2": 627.6533766351786,
      "avgF": 0.9803336143819763,
      "avgField": 0.9798171030205683,
      "virial": 0.0005271507915258948,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 1.7500173421503007e-8,
      "fieldFinal": 0.009468752233528374
    },
    {
      "shape": "flat",
      "n": 4,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 25.132741228718345,
      "om2": 627.6410522246088,
      "avgF": 0.39444749864961653,
      "avgField": 2.0152180029216975,
      "virial": 0.8042655940559583,
      "dL": 0.6576089031382355,
      "maxL": 0.6576089031382355,
      "vL": 0.19709236974782812,
      "maxE": 5.576251552730227e-7,
      "fieldFinal": 0.02254454131716322
    },
    {
      "shape": "flat",
      "n": 4,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 25.132741228718345,
      "om2": 627.6533766351786,
      "avgF": 0.39251697018639936,
      "avgField": 2.018384226008101,
      "virial": 0.8055291132735874,
      "dL": 0.6551057404029954,
      "maxL": 0.6551057404029954,
      "vL": 0.19619320871761345,
      "maxE": 1.7426202369996702e-8,
      "fieldFinal": 0.022603917677314986
    },
    {
      "shape": "tri",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 12.566370614359172,
      "om2": 152.17500261724024,
      "avgF": 0.8519159800332412,
      "avgField": 0.8519157765223047,
      "virial": 2.3888621649535617e-7,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 8.75009376066771e-9,
      "fieldFinal": 0.04003582710934909
    },
    {
      "shape": "tri",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 12.566370614359172,
      "om2": 152.17505077694395,
      "avgF": 0.8519227116849357,
      "avgField": 0.8519226527184665,
      "virial": 6.9215754589454e-8,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 2.7346158670837895e-10,
      "fieldFinal": 0.0400358392819928
    },
    {
      "shape": "tri",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 12.566370614359172,
      "om2": 152.17500261724024,
      "avgF": 0.5120243522758876,
      "avgField": 0.7087663840730811,
      "virial": 0.2775837514564001,
      "dL": 0.7971095336492044,
      "maxL": 0.7971095336492044,
      "vL": 0.2558849778284632,
      "maxE": 8.44399017374542e-9,
      "fieldFinal": 0.02649582198434359
    },
    {
      "shape": "tri",
      "n": 1,
      "g": 2,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 12.566370614359172,
      "om2": 152.17505077694395,
      "avgF": 0.5118914031107662,
      "avgField": 0.7087181771403396,
      "virial": 0.2777222038014668,
      "dL": 0.7971010114037598,
      "maxL": 0.7971010114037598,
      "vL": 0.25588211970660374,
      "maxE": 2.6176505407704553e-10,
      "fieldFinal": 0.02649602065849698
    },
    {
      "shape": "random",
      "n": 1,
      "g": 1.7,
      "M": 12,
      "L0": 1.1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 9.519977738150887,
      "om2": 86.59135647260095,
      "avgF": 0.678103429318225,
      "avgField": 0.7459137509772631,
      "virial": 2.8519094034783874e-8,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 1.6541857883467515e-9,
      "fieldFinal": 0.04599695542576623
    },
    {
      "shape": "random",
      "n": 1,
      "g": 1.7,
      "M": 12,
      "L0": 1.1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 9.519977738150887,
      "om2": 86.59135900937598,
      "avgF": 0.6781037303627316,
      "avgField": 0.7459140944210211,
      "virial": 1.2036216905897755e-8,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 5.1699311498509815e-11,
      "fieldFinal": 0.045996959627684984
    },
    {
      "shape": "random",
      "n": 1,
      "g": 1.7,
      "M": 12,
      "L0": 1.1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 9.519977738150887,
      "om2": 86.59135647260095,
      "avgF": 0.44792595540727914,
      "avgField": 0.6722539500633651,
      "virial": 0.26706484818487913,
      "dL": 0.5525058920949169,
      "maxL": 0.5525058920949169,
      "vL": 0.17906139445530575,
      "maxE": 1.5867827052318262e-9,
      "fieldFinal": 0.04708387102366444
    },
    {
      "shape": "random",
      "n": 1,
      "g": 1.7,
      "M": 12,
      "L0": 1.1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 9.519977738150887,
      "om2": 86.59135900937598,
      "avgF": 0.44782005558895255,
      "avgField": 0.6722358701631019,
      "virial": 0.26721842286052105,
      "dL": 0.5525053533208062,
      "maxL": 0.5525053533208062,
      "vL": 0.17906120936401365,
      "maxE": 4.888167648431363e-11,
      "fieldFinal": 0.04708387413257605
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 0,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": false,
      "omega": 6.283185307179586,
      "om2": 39.47841760435743,
      "avgF": 0,
      "avgField": 0,
      "virial": 0,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 1.367281843300816e-10,
      "fieldFinal": 0
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 0,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": false,
      "omega": 6.283185307179586,
      "om2": 39.47841760435743,
      "avgF": 0,
      "avgField": 0,
      "virial": 0,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 4.2689185519861894e-12,
      "fieldFinal": 0
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 0,
      "M": 10,
      "L0": 1,
      "N": 96,
      "dt": 0.002,
      "free": true,
      "omega": 6.283185307179586,
      "om2": 39.47841760435743,
      "avgF": 0,
      "avgField": 0,
      "virial": 0,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 1.367281843300816e-10,
      "fieldFinal": 0
    },
    {
      "shape": "flat",
      "n": 1,
      "g": 0,
      "M": 10,
      "L0": 1,
      "N": 192,
      "dt": 0.001,
      "free": true,
      "omega": 6.283185307179586,
      "om2": 39.47841760435743,
      "avgF": 0,
      "avgField": 0,
      "virial": 0,
      "dL": 0,
      "maxL": 0,
      "vL": 0,
      "maxE": 4.2689185519861894e-12,
      "fieldFinal": 0
    }
  ],
  "maxE": 5.598727501610057e-7,
  "maxVir": 0.0005271507915258948,
  "ref": 0.0025031627352400942,
  "random": [
    0.3651775464299135,
    0.3644882449647412,
    0.2549669290077873,
    0.2865236802957952
  ]
}
~~~

Manager handoff: accept restricted dilation virial obstruction only after independent sign and boundary audit. It complements PCT62 and excludes a stationary dark mode supported solely by passive width adjustment in the normalized-footprint family. Does not exclude dynamic breathing states or elastic supports. Next distinct step if continuing this route: derive a breathing-mode virial or test an independently specified elastic constitutive support and distinguish force balance from spectral tuning, rather than another fixed harmonic sweep. No emergent logarithmic spectrum, half-energy threshold or substantial fundamental discovery. Prior evidence preserved. CI not yet tested.
