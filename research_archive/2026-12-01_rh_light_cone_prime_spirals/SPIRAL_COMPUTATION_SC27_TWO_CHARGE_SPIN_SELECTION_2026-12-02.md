# SC27 — two independently conserved charges: finite-volume spin-pattern selection, not arithmetic

2026-12-02. Separate Spiral Computation lane. Preflight read AGENTS.md, BOARD.md (P-M23 tail), SPIRAL_COMPUTATION.md (SC18 tail), and SC26 source commit f7dc12eac6939a3fb7edfcca945a8abc95c42178. Earlier full transcripts and all separate specialist notes not recovered. SC26 rejects uniform radial energy minima as a multi-scale selector; board assigns distinct bounded local dynamical coexistence of independent charges, not vortices or prescribed resonance. This is a uniform binary condensate in a periodic one-dimensional box; no winding preparation, no radial inverse-square potential, no encoded primes, no imposed time dependence, no fitted parameters. Prior SC18/19 concern acoustic-optical conversion, not this instability. No old gates, registry or workflows changed.

## Exact model and prediction

For equally massive fields in a periodic box of physical circumference 2pi R, choose reference R0, energy E0=hbar^2/(m R0^2), time hbar/E0, reference 1D density n0, angular coordinate x, fields normalized by sqrt(n0). Dimensionless d=(R0/R)^2, g=G11 n0/E0=G22 n0/E0, h=G12 n0/E0, all positive. Independent numbers N_j=n0 R int |psi_j|^2 dx, positive energy E=n0 R E0 int [d/2 sum |psi'_j|^2+g/2 sum |psi_j|^4+h |psi_1|^2 |psi_2|^2] dx. Equations i psi_{j,t}=-(d/2)psi_{j,xx}+(g|psi_j|^2+h|psi_{3-j}|^2)psi_j follow from Hamiltonian variation; global U(1)xU(1) symmetry gives separate charges, energy conserved. Uniform balanced solution psi_j=exp(-i(g+h)t); unit mean densities. These are conserved particle numbers, not topological charges.

Linearize psi_j=sqrt(1+delta_j) exp(i theta_j-i(g+h)t). Then delta_{j,t}=-d theta_{j,xx} and theta_{j,t}=(d/4)delta_{j,xx}-g delta_j-h delta_other. Fourier k integer, eps=d k^2/2. Sum and difference density modes have omega_+^2=eps(eps+2(g+h)), omega_-^2=eps(eps+2(g-h)). The k=0 density difference is forbidden by fixed charges. Exact linear exponential instability iff h>g+d/4; unstable positive integer k obey 0<k^2<4(h-g)/d, equality marginal with possible secular growth. Maximum growth rate lambda(k)=sqrt(eps(2(h-g)-eps)); unconstrained optimum k^2=2(h-g)/d, discrete optimum nearest k^2 to that value (including ties). Restoring units growth rate E0/hbar times lambda. Varying box at fixed density and material g,h gives critical R=R0/(2 sqrt(h-g)); physical preferred wave number near sqrt(2(h-g))/R0. Fixed density across boxes requires independently prepared different total numbers; each evolution separately conserves both. For h<=g, interaction energy decomposes into nonnegative quadratic sum and difference density terms; Jensen plus nonnegative gradient proves uniform fields minimize energy at fixed equal numbers, with independent constant phases. For h>g+d/4 a negative Hessian direction in difference sector excludes the homogeneous state as a local constrained minimum. Intermediate interval is only linearly non-exponentially unstable-free here; no global minimum assertion.

Independent charges plus positive local energy do not force criticality at 1/2 or select a logarithmic hierarchy. Threshold varies continuously with size and interaction. Stable linear frequencies at high k grow as d k^2/2 + O(1), so positive-frequency count is O(sqrt(omega)), not omega log omega. Nonlinear late-time spectra not ruled out by this linear asymptotic. This is established two-component condensate physics, not a novel fundamental law. External context: Eto et al., NJP 18 073029 (2016), https://doi.org/10.1088/1367-2630/18/7/073029 (experimentally tunable miscibility dynamics; article has correction); Bienaime et al., PRA 94 063652 (2016), https://doi.org/10.1103/PhysRevA.94.063652 (measured spin-mode softening).

## Executed certificate and limitations

Local JavaScript Fourier split-step Strang evolution. Each initial density and phase receives independent seeded phases in eight integer harmonics, amplitude 1e-5/k^p, p=0,1,2. Both densities normalized independently. Compare actual complex Fourier density difference at sampled early times to analytic linear solution D(t)=D(0)cos(omega t)+d k^2 Theta(0) sin(omega t)/omega, with hyperbolic and zero-frequency continuations. Relative discrepancy is max absolute error over sampled times and eight harmonics divided by max analytic amplitude over same window. Late time min(15,log(1000)/lambda_max) for unstable cases, 4 for stable. This measures early amplification, not fully nonlinear equilibration or stationary selection. Late dominant is maximum over eight measured modes, NOT proof of stationary nonlinear selection. Different p and seeds are deterministic controls, not statistical uncertainty estimates. Three repeated runs at 2x grid and half timestep provide limited convergence evidence. No lab or CI run.

Initial failed attempt had a syntax typo before execution. Second attempt used N=64, dt=.004, late amplification 1e4; failed energy-drift assertion at golden h, d=2 (relative drift 484.2446725639183 despite charge error 2.31e-14), consistent with a spurious high-wave-number splitting instability; not evidence of physical energy growth. Authoritative rerun uses smaller timestep, smaller base grid and shorter amplification window to limit numerical artifacts. Its largest full kinetic step angle is below 1 rad. All final runtime assertions passed. Results: 33 configurations, max early discrepancy 0.000051332327706219185, max sampled relative full-energy drift 5.438699490767362e-10, max absolute deviation in either normalized number 2.6867397195928788e-14. Mesh/time comparison (relative max difference in late eight-mode amplitudes): [{"p":0,"relativeMaxDifference":0.00001635063531736995},{"p":1,"relativeMaxDifference":0.00001724851242822634},{"p":2,"relativeMaxDifference":0.000008787395454799782}]. Energy drift normalized to full positive energy, not tiny excess perturbation energy. No claim of continuum numerical certification; finite spatial aliasing and high-k modes beyond measured band not independently bounded. All analytically unstable harmonics for chosen parameters are within measured band. Golden h is a control, not a derived material coefficient. Stable and unstable thresholds displaced by d at identical h.

Physical test: prepare a two-component quasi-1D condensate in a ring of calibrated radius with equal density and independently calibrated self/cross scattering, no coherent Rabi coupling and negligible flow. Seed weak broadband density fluctuations without phase-locked pairs, measure time-resolved difference-density Fourier amplitudes by species-resolved imaging, vary circumference at fixed density and h, compare threshold and fastest-mode growth against dispersion. Account separately for finite temperature, transverse modes, loss, unequal masses/couplings and quantum depletion. Nonrelativistic mean field. Generic material-selected patterns do not identify RH. No prime statistics tested because no independently generated arithmetic spectrum emerged.

## Executed source
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2,twopi=2*Math.PI;
 function run(h,d,seed,p,N=32,dt=.001){
  const initialSeed=seed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
  const ks=Array.from({length:N},(_,i)=>i<N/2?i:i-N),A=1e-5;
  function fft(r,s,inv=false){
   for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[r[i],r[j]]=[r[j],r[i]];[s[i],s[j]]=[s[j],s[i]];}}
   for(let m=2;m<=N;m*=2)for(let j=0;j<m/2;j++){let a=(inv?1:-1)*twopi*j/m,c=Math.cos(a),t=Math.sin(a);for(let i=j;i<N;i+=m){let k=i+m/2,x=r[k]*c-s[k]*t,y=r[k]*t+s[k]*c;r[k]=r[i]-x;s[k]=s[i]-y;r[i]+=x;s[i]+=y;}}
   if(inv)for(let i=0;i<N;i++){r[i]/=N;s[i]/=N;}
  }
  const fields=Array.from({length:2},()=>({r:new Float64Array(N),i:new Float64Array(N),theta:new Float64Array(N)}));
  for(let f of fields){let ph=Array.from({length:8},()=>twopi*rnd()),pp=Array.from({length:8},()=>twopi*rnd()),norm=0;
   for(let j=0;j<N;j++){let a=1,t=0;for(let k=1;k<=8;k++){a+=A*Math.cos(twopi*k*j/N+ph[k-1])/k**p;t+=A*Math.cos(twopi*k*j/N+pp[k-1])/k**p;}f.theta[j]=t;f.r[j]=Math.sqrt(a)*Math.cos(t);f.i[j]=Math.sqrt(a)*Math.sin(t);norm+=a/N;}
   for(let j=0;j<N;j++){f.r[j]/=Math.sqrt(norm);f.i[j]/=Math.sqrt(norm);}
  }
  const dens=(f,j)=>f.r[j]**2+f.i[j]**2;
  function kinetic(f,step){fft(f.r,f.i);for(let j=0;j<N;j++){let a=-step*d*ks[j]**2/2,c=Math.cos(a),s=Math.sin(a),x=f.r[j],y=f.i[j];f.r[j]=c*x-s*y;f.i[j]=s*x+c*y;}fft(f.r,f.i,true);}
  function step(t){for(let f of fields)kinetic(f,t/2);
   for(let j=0;j<N;j++){let a=dens(fields[0],j),b=dens(fields[1],j);for(let z=0;z<2;z++){let f=fields[z],v=-t*(z===0?a+h*b:b+h*a),c=Math.cos(v),s=Math.sin(v),x=f.r[j],y=f.i[j];f.r[j]=c*x-s*y;f.i[j]=s*x+c*y;}}
   for(let f of fields)kinetic(f,t/2);}
  function spectrum(v){let r=Float64Array.from(v),i=new Float64Array(N);fft(r,i);return Array.from({length:8},(_,j)=>[r[j+1]/N,i[j+1]/N]);}
  function spin(){return spectrum(ks.map((_,j)=>dens(fields[0],j)-dens(fields[1],j)));}
  function measure(){let e=0,m=[0,0];for(let j=0;j<N;j++){let a=dens(fields[0],j),b=dens(fields[1],j);m[0]+=a/N;m[1]+=b/N;e+=(.5*(a*a+b*b)+h*a*b)/N;}
   for(let f of fields){let r=f.r.slice(),i=f.i.slice();fft(r,i);for(let j=0;j<N;j++)e+=d*ks[j]**2*(r[j]**2+i[j]**2)/(2*N*N);}return {e,m};}
  const eps=k=>d*k*k/2,w2=k=>eps(k)*(eps(k)+2*(1-h));
  let rates=Array.from({length:8},(_,j)=>Math.sqrt(Math.max(0,-w2(j+1)))),maxRate=Math.max(...rates),fastest=maxRate?rates.indexOf(maxRate)+1:null;
  let D0=spin(),P0=spectrum(ks.map((_,j)=>fields[0].theta[j]-fields[1].theta[j]));
  function pred(t){return D0.map((v,j)=>{let w=w2(j+1),z=Math.sqrt(Math.abs(w)),c=w<0?Math.cosh(z*t):Math.cos(z*t),s=z<1e-12?t:(w<0?Math.sinh(z*t):Math.sin(z*t))/z;return v.map((x,i)=>x*c+d*(j+1)**2*P0[j][i]*s);});}
  const early=Math.min(1,2/Math.max(1,maxRate)),late=maxRate?Math.min(15,Math.log(1000)/maxRate):4;
  let E0=measure().e,err=0,ref=0,drift=0,massDrift=0,lateObs;
  let steps=Math.ceil(late/dt);dt=late/steps;let first=Math.round(early/dt);
  for(let j=1;j<=steps;j++){step(dt);if(j===first||j===steps||j%100===0){let t=j*dt,obs=spin(),theory=pred(t),m=measure();drift=Math.max(drift,Math.abs(m.e/E0-1));massDrift=Math.max(massDrift,...m.m.map(v=>Math.abs(v-1)));if(j<=first){for(let k=0;k<8;k++){err=Math.max(err,Math.hypot(obs[k][0]-theory[k][0],obs[k][1]-theory[k][1]));ref=Math.max(ref,Math.hypot(...theory[k]));}}if(j===steps)lateObs=obs.map(v=>Math.hypot(...v));}}
  let e=err/Math.max(ref,1e-15);if(!(e<.015&&drift<1e-5&&massDrift<1e-9))throw Error(JSON.stringify({h,d,p,N,dt,e,drift,massDrift}));
  return {h,d,p,initialSeed,N,dt,early:first*dt,late,maxRate,fastest,unstable:rates.filter(x=>x>0).length,earlyError:e,drift,massDrift,lateObs,lateDominant:lateObs.indexOf(Math.max(...lateObs))+1};
 }
 let rows=[];
 for(let h of [.8,1,1.2,phi,2.7,4,8])for(let p of [0,1,2])rows.push(run(h,1,20261202+p,p));
 for(let d of [.5,2,4])for(let p of [0,1,2])rows.push(run(phi,d,20261212+p,p));
 for(let p of [0,1,2])rows.push(run(4,1,20261202+p,p,64,.0005));
 return rows;
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Full receipt
~~~json
{
  "count": 33,
  "maxEarlyError": 0.000051332327706219185,
  "maxEnergyDrift": 5.438699490767362e-10,
  "maxMassDrift": 2.6867397195928788e-14,
  "pairs": [
    {
      "p": 0,
      "relativeMaxDifference": 0.00001635063531736995
    },
    {
      "p": 1,
      "relativeMaxDifference": 0.00001724851242822634
    },
    {
      "p": 2,
      "relativeMaxDifference": 0.000008787395454799782
    }
  ],
  "rows": [
    {
      "h": 0.8,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000019726734177678047,
      "drift": 2.3647750424515834e-14,
      "massDrift": 6.661338147750939e-15,
      "lateObs": [
        0.0000033422193800122692,
        0.00000762353155772149,
        0.000001202627054720528,
        0.00001441009640173046,
        0.000007909435419592045,
        0.000010451240506039635,
        0.0000038596647599891535,
        0.000009121664434020008
      ],
      "lateDominant": 4
    },
    {
      "h": 0.8,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.00001697649528558937,
      "drift": 1.7763568394002505e-14,
      "massDrift": 1.532107773982716e-14,
      "lateObs": [
        0.00000595966569695268,
        0.000006086172371691358,
        0.0000029303587310049465,
        0.000004138775704332372,
        0.0000030698970612273283,
        0.0000015606134186224347,
        0.000002148297070216355,
        0.000001255772842433336
      ],
      "lateDominant": 2
    },
    {
      "h": 0.8,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000003884992486672865,
      "drift": 6.8833827526759706e-15,
      "massDrift": 1.3322676295501878e-14,
      "lateObs": [
        0.000004794283567052516,
        0.000003182979917325065,
        6.913335659208064e-7,
        0.0000011938687597267456,
        6.115876287114497e-7,
        4.889437295368582e-7,
        3.718721613138126e-7,
        1.322861113012907e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000020279296060514744,
      "drift": 2.2426505097428162e-14,
      "massDrift": 6.8833827526759706e-15,
      "lateObs": [
        0.000013127167995446962,
        0.00000999029132038267,
        0.000014965457269972433,
        0.000008332925965286832,
        0.000009474122937992549,
        0.000007082103589847692,
        0.0000054176119769503835,
        0.000013712360341343583
      ],
      "lateDominant": 3
    },
    {
      "h": 1,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000016887497972456672,
      "drift": 8.659739592076221e-15,
      "massDrift": 8.43769498715119e-15,
      "lateObs": [
        0.000003418320662823293,
        0.00000659443348077288,
        0.0000038099542155665846,
        0.0000014510819986299603,
        9.197030521352249e-7,
        0.0000014821708057003976,
        0.0000013461526404546647,
        0.000001766252705039797
      ],
      "lateDominant": 2
    },
    {
      "h": 1,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000004349812128619949,
      "drift": 9.547918011776346e-15,
      "massDrift": 6.772360450213455e-15,
      "lateObs": [
        0.000016760302522428023,
        0.000004797035439503036,
        9.857456541942644e-7,
        7.258828488553443e-7,
        2.3465714181049532e-7,
        1.2395291027954884e-7,
        2.6030781461791916e-7,
        1.6344153570093538e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1.2,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000022161826752647093,
      "drift": 2.7200464103316335e-14,
      "massDrift": 4.9960036108132044e-15,
      "lateObs": [
        0.00003742774478790807,
        0.000011300894962218917,
        0.000020853450409527266,
        0.000011163659540333021,
        0.000010636087152888218,
        0.000013673833560568949,
        0.000009725252398640268,
        0.00002017823811751927
      ],
      "lateDominant": 1
    },
    {
      "h": 1.2,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.00001692149931129117,
      "drift": 1.1657341758564144e-14,
      "massDrift": 6.994405055138486e-15,
      "lateObs": [
        0.000003708330367568439,
        0.0000031631186774099747,
        0.000006488898743584813,
        0.0000025410369559034714,
        0.000002390258873900341,
        6.200108274663337e-7,
        6.702796408036665e-7,
        0.0000012155922632176545
      ],
      "lateDominant": 3
    },
    {
      "h": 1.2,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000004834848926265768,
      "drift": 9.769962616701378e-15,
      "massDrift": 1.0436096431476471e-14,
      "lateObs": [
        0.00003477090199778809,
        0.000003828661551446288,
        0.000001487475500373253,
        2.7107968393743765e-7,
        6.265273656849922e-7,
        3.307961024024058e-7,
        4.9256617611736336e-8,
        1.347531194864233e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.000999962372967905,
      "early": 0.9999623729679049,
      "late": 11.386571540985534,
      "maxRate": 0.6066580492747912,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.000025713701159594963,
      "drift": 1.8881562979800037e-12,
      "massDrift": 1.7985612998927536e-14,
      "lateObs": [
        0.011986964740881418,
        0.00001669342634559375,
        0.000008048966406366071,
        0.000017627438046815556,
        0.000008799007416456008,
        0.00000673630562453049,
        0.0000057909278147124566,
        0.000014871496587279876
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.000999962372967905,
      "early": 0.9999623729679049,
      "late": 11.386571540985534,
      "maxRate": 0.6066580492747912,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.00001979430338274184,
      "drift": 1.2434497875801753e-13,
      "massDrift": 1.099120794378905e-14,
      "lateObs": [
        0.003002211763879768,
        0.000009806106960840078,
        0.000002544356732642849,
        0.000005084396840321721,
        0.0000017512312280336406,
        0.000001562981312481837,
        0.0000022298346437428473,
        0.0000017811735981089671
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.000999962372967905,
      "early": 0.9999623729679049,
      "late": 11.386571540985534,
      "maxRate": 0.6066580492747912,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.000005967013412780902,
      "drift": 1.0559331187209864e-12,
      "massDrift": 1.4654943925052066e-14,
      "lateObs": [
        0.008882821396123003,
        0.000007778206429814119,
        7.88908416143197e-7,
        0.000001143881649395904,
        3.293469652205059e-7,
        1.9439407029507057e-7,
        3.746000469403658e-7,
        1.6458973867536848e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 2.7,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.0009997997984645356,
      "early": 0.9997997984645356,
      "late": 4.128173367860067,
      "maxRate": 1.6733200530681513,
      "fastest": 2,
      "unstable": 2,
      "earlyError": 0.000020234726995693436,
      "drift": 1.5961565402733413e-11,
      "massDrift": 7.993605777301127e-15,
      "lateObs": [
        0.0011949268344847701,
        0.008168159543471106,
        0.000009527397454728633,
        0.000010133747370002243,
        0.000008713621190821254,
        0.000015091202057344857,
        0.000010174846029970823,
        0.000014143495177704174
      ],
      "lateDominant": 2
    },
    {
      "h": 2.7,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.0009997997984645356,
      "early": 0.9997997984645356,
      "late": 4.128173367860067,
      "maxRate": 1.6733200530681513,
      "fastest": 2,
      "unstable": 2,
      "earlyError": 0.000024160308452548336,
      "drift": 1.000532989792191e-12,
      "massDrift": 1.4432899320127035e-14,
      "lateObs": [
        0.0004455134615498701,
        0.0020403040199569525,
        0.0000027834442010237377,
        0.0000020817068171871815,
        0.0000018448373236432003,
        0.0000012811454618615684,
        0.0000010117205891960276,
        0.0000018173951812362436
      ],
      "lateDominant": 2
    },
    {
      "h": 2.7,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.0009997997984645356,
      "early": 0.9997997984645356,
      "late": 4.128173367860067,
      "maxRate": 1.6733200530681513,
      "fastest": 2,
      "unstable": 2,
      "earlyError": 0.000011673369583832862,
      "drift": 1.7151835507434043e-12,
      "massDrift": 9.992007221626409e-15,
      "lateObs": [
        0.0007143449142898814,
        0.002657834830948097,
        7.701292748390648e-7,
        1.583904137025084e-7,
        3.486185899862994e-7,
        6.223446150303571e-7,
        1.0915926464184294e-7,
        1.6828067888111842e-7
      ],
      "lateDominant": 2
    },
    {
      "h": 4,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.0009996972166486779,
      "early": 0.7067859321706152,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.000013170521633153565,
      "drift": 1.2495215973018503e-10,
      "massDrift": 4.884981308350689e-15,
      "lateObs": [
        0.0004173060642204728,
        0.0061003812224676565,
        0.009885504690167865,
        0.00001008067059240064,
        0.00000873618277430581,
        0.00001892680801629882,
        0.000006999267392610565,
        0.00002231897979671754
      ],
      "lateDominant": 3
    },
    {
      "h": 4,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.0009996972166486779,
      "early": 0.7067859321706152,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.000014717161219360254,
      "drift": 1.3051559832888415e-11,
      "massDrift": 7.105427357601002e-15,
      "lateObs": [
        0.00017906907681673243,
        0.0005514714430396519,
        0.0035620873247667255,
        0.000001876664961801823,
        0.0000017928710472941745,
        8.990655958472496e-7,
        0.0000024912371097955746,
        0.0000010586242021136996
      ],
      "lateDominant": 3
    },
    {
      "h": 4,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.0009996972166486779,
      "early": 0.7067859321706152,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.00001425179978268794,
      "drift": 2.2855051184933473e-12,
      "massDrift": 6.661338147750939e-15,
      "lateObs": [
        0.00022195872536449128,
        0.0015349957798323796,
        0.0007888651352619112,
        8.993024493720306e-7,
        3.3741353717362393e-7,
        6.799096939371524e-7,
        4.124722444573336e-7,
        1.3422639386333018e-7
      ],
      "lateDominant": 2
    },
    {
      "h": 8,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 32,
      "dt": 0.0009990466858257503,
      "early": 0.2887244922036418,
      "late": 0.9970485924540988,
      "maxRate": 6.928203230275509,
      "fastest": 4,
      "unstable": 5,
      "earlyError": 0.000051332327706219185,
      "drift": 5.438699490767362e-10,
      "massDrift": 7.882583474838611e-15,
      "lateObs": [
        0.00008419923679121856,
        0.000666441661928465,
        0.0046893337462775705,
        0.00799390887615318,
        0.0010280701652841681,
        0.000026916190666685786,
        0.000007227498956267082,
        0.000023898099322428378
      ],
      "lateDominant": 4
    },
    {
      "h": 8,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 32,
      "dt": 0.0009990466858257503,
      "early": 0.2887244922036418,
      "late": 0.9970485924540988,
      "maxRate": 6.928203230275509,
      "fastest": 4,
      "unstable": 5,
      "earlyError": 0.000020753962141155057,
      "drift": 5.048994555778563e-11,
      "massDrift": 4.3298697960381105e-15,
      "lateObs": [
        0.00004222357374737946,
        0.00005696477670767574,
        0.002188938715159498,
        0.0019731777200582747,
        0.00042944096599990285,
        7.995910040727569e-7,
        0.0000010969957619790788,
        0.0000020049403112057624
      ],
      "lateDominant": 3
    },
    {
      "h": 8,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 32,
      "dt": 0.0009990466858257503,
      "early": 0.2887244922036418,
      "late": 0.9970485924540988,
      "maxRate": 6.928203230275509,
      "fastest": 4,
      "unstable": 5,
      "earlyError": 0.000015322709758525725,
      "drift": 4.843903056439558e-12,
      "massDrift": 3.1086244689504383e-15,
      "lateObs": [
        0.00003768527681012923,
        0.00011923593611485498,
        0.0004733175889724116,
        0.00073893306068368,
        0.00009468875229285274,
        7.531610258701491e-7,
        2.1670017310538614e-7,
        1.9677553234784793e-7
      ],
      "lateDominant": 4
    },
    {
      "h": 1.618033988749895,
      "d": 0.5,
      "p": 0,
      "initialSeed": 20261212,
      "N": 32,
      "dt": 0.0009999832517857163,
      "early": 0.9999832517857162,
      "late": 13.91276698209467,
      "maxRate": 0.496504777796697,
      "fastest": 1,
      "unstable": 2,
      "earlyError": 0.000031524459847913334,
      "drift": 4.306111023311132e-12,
      "massDrift": 1.9539925233402755e-14,
      "lateObs": [
        0.004710205580379046,
        0.01571698068261906,
        0.000006316299078718265,
        0.000006023488945345807,
        0.000008502326784185008,
        0.0000023433944342724306,
        0.000020445774709926884,
        0.0000028550049649294675
      ],
      "lateDominant": 2
    },
    {
      "h": 1.618033988749895,
      "d": 0.5,
      "p": 1,
      "initialSeed": 20261213,
      "N": 32,
      "dt": 0.0009999832517857163,
      "early": 0.9999832517857162,
      "late": 13.91276698209467,
      "maxRate": 0.496504777796697,
      "fastest": 1,
      "unstable": 2,
      "earlyError": 0.000009333611740405612,
      "drift": 3.077538224260934e-13,
      "massDrift": 9.658940314238862e-15,
      "lateObs": [
        0.0031404041783061752,
        0.0036498621206914298,
        0.00000368120700732283,
        0.0000038388374752477005,
        3.463111055090857e-7,
        0.0000011380492761041226,
        0.0000010829438481646874,
        3.4952050052789124e-7
      ],
      "lateDominant": 2
    },
    {
      "h": 1.618033988749895,
      "d": 0.5,
      "p": 2,
      "initialSeed": 20261214,
      "N": 32,
      "dt": 0.0009999832517857163,
      "early": 0.9999832517857162,
      "late": 13.91276698209467,
      "maxRate": 0.496504777796697,
      "fastest": 1,
      "unstable": 2,
      "earlyError": 0.0000028627072003496806,
      "drift": 7.239764343580646e-13,
      "massDrift": 1.0436096431476471e-14,
      "lateObs": [
        0.005947567152586383,
        0.005042624931986986,
        0.0000024156671062569838,
        0.0000011745070167568982,
        2.93706700496316e-7,
        2.814216118280562e-7,
        2.7144854943436537e-7,
        1.504371672438566e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 2,
      "p": 0,
      "initialSeed": 20261212,
      "N": 32,
      "dt": 0.0009999537050698224,
      "early": 0.9999537050698224,
      "late": 14.217341778682735,
      "maxRate": 0.48586827175664576,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.000032963405353898115,
      "drift": 6.518119377574294e-12,
      "massDrift": 1.9539925233402755e-14,
      "lateObs": [
        0.019692647701562645,
        0.000010266885623946931,
        0.000005291301255877124,
        0.000007132787897669292,
        0.000007429472810532149,
        0.0000012916387614785975,
        0.0000049270435194849226,
        0.000011169440036508348
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 2,
      "p": 1,
      "initialSeed": 20261213,
      "N": 32,
      "dt": 0.0009999537050698224,
      "early": 0.9999537050698224,
      "late": 14.217341778682735,
      "maxRate": 0.48586827175664576,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.000011241280547485713,
      "drift": 3.375077994860476e-14,
      "massDrift": 1.609823385706477e-14,
      "lateObs": [
        0.0011058775120518793,
        0.000005233765074335871,
        0.0000030880305200695157,
        0.0000032788919763915416,
        2.565048141298059e-7,
        9.883600861118179e-7,
        0.0000011680125788080211,
        2.73805988846659e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 2,
      "p": 2,
      "initialSeed": 20261214,
      "N": 32,
      "dt": 0.0009999537050698224,
      "early": 0.9999537050698224,
      "late": 14.217341778682735,
      "maxRate": 0.48586827175664576,
      "fastest": 1,
      "unstable": 1,
      "earlyError": 0.0000037233942996639798,
      "drift": 5.065614594457202e-12,
      "massDrift": 2.6867397195928788e-14,
      "lateObs": [
        0.01740857216075646,
        0.0000029218294713201217,
        0.0000018292838626261673,
        0.000001035895318605703,
        3.2871524997068003e-7,
        3.0910425343687837e-7,
        2.2837632546342802e-7,
        2.868875450838434e-8
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 4,
      "p": 0,
      "initialSeed": 20261212,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.00001636389956752851,
      "drift": 2.1649348980190553e-13,
      "massDrift": 8.881784197001252e-15,
      "lateObs": [
        0.00003157604682293183,
        0.000017415027828330787,
        0.000002659673827023544,
        0.0000038038107742990202,
        0.000006079569795515516,
        0.0000037586949018061557,
        0.0000016367404994229115,
        0.000008988643811396123
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 4,
      "p": 1,
      "initialSeed": 20261213,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000018552675312890235,
      "drift": 1.9872992140790302e-14,
      "massDrift": 5.773159728050814e-15,
      "lateObs": [
        0.000008150572748144427,
        0.000003717996812945514,
        0.0000014839437598346518,
        0.0000023599738471640757,
        4.0618409092620397e-7,
        0.000002055650913782776,
        0.0000010844329675004861,
        4.302634652644865e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 1.618033988749895,
      "d": 4,
      "p": 2,
      "initialSeed": 20261214,
      "N": 32,
      "dt": 0.001,
      "early": 1,
      "late": 4,
      "maxRate": 0,
      "fastest": null,
      "unstable": 0,
      "earlyError": 0.000004510220391037595,
      "drift": 1.021405182655144e-14,
      "massDrift": 1.2656542480726785e-14,
      "lateObs": [
        0.00002746485870616008,
        0.000005514311048830798,
        4.181407026793149e-7,
        6.986290167128762e-7,
        1.8035942585294049e-7,
        2.739291719408075e-7,
        2.080967757762746e-7,
        2.1177213853085812e-7
      ],
      "lateDominant": 1
    },
    {
      "h": 4,
      "d": 1,
      "p": 0,
      "initialSeed": 20261202,
      "N": 64,
      "dt": 0.0004999509314785507,
      "early": 0.7069306171106707,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.00001288357456490567,
      "drift": 3.1248226228797193e-11,
      "massDrift": 1.4876988529977098e-14,
      "lateObs": [
        0.0004173061926894619,
        0.006100401296250915,
        0.009885666327092849,
        0.000010079872374822103,
        0.00000873634533638129,
        0.000018926535367418096,
        0.000006998684654805046,
        0.00002231860445105212
      ],
      "lateDominant": 3
    },
    {
      "h": 4,
      "d": 1,
      "p": 1,
      "initialSeed": 20261203,
      "N": 64,
      "dt": 0.0004999509314785507,
      "early": 0.7069306171106707,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.00001377449623997419,
      "drift": 3.2768232571811495e-12,
      "massDrift": 9.103828801926284e-15,
      "lateObs": [
        0.00017906915211141576,
        0.0005514708527822967,
        0.0035621487665339962,
        0.0000018762879290960824,
        0.0000017926685788181095,
        8.991337449550186e-7,
        0.0000024912485918583067,
        0.0000010584603235538965
      ],
      "lateDominant": 3
    },
    {
      "h": 4,
      "d": 1,
      "p": 2,
      "initialSeed": 20261204,
      "N": 64,
      "dt": 0.0004999509314785507,
      "early": 0.7069306171106707,
      "late": 2.44226030027272,
      "maxRate": 2.8284271247461903,
      "fastest": 2,
      "unstable": 3,
      "earlyError": 0.000012560302257492811,
      "drift": 5.666578317686799e-13,
      "massDrift": 5.551115123125783e-15,
      "lateObs": [
        0.00022195876948379316,
        0.001534999665896574,
        0.0007888786239109984,
        8.99203221190977e-7,
        3.3737726661111495e-7,
        6.799130987851695e-7,
        4.124783284118009e-7,
        1.3421772616497124e-7
      ],
      "lateDominant": 2
    }
  ]
}
~~~

RESUME HERE / manager handoff: SC27 is CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact linear threshold and scoped numerical receipt; independent audit pending, P1 OPEN. Known miscibility physics with finite-size discriminator is not a substantial novel physical discovery or decisive broad falsification. Retire uniform two-charge mean-field demixing as primary arithmetic-frequency generator; next test distinct compact topological sectors with independently conserved charges, avoiding vortex and domain-wall duplication (e.g. discrete gauge flux sectors with local charge dynamics). Do not notify user routinely.
