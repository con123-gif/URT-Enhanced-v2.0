# X70 — Physical-time calorimetry distinguishes mode occupation from logarithmic-scale decay (2026-12-04)

Research Synthesis / Exposition lane, manager handoff only. Preflight: root AGENTS a45bff80; RESEARCH_STATE 91e1c96f; RESEARCH_LOG 4fccb595; RESEARCH_PROTOCOL ca67d897; CONTINUITY_PROTOCOL 61459cfd; BOARD f7429cea through M67; EXPOSITION 920416bc; X69 c24bf9328c2b4d596dcd32635acb42f032abc399; PA66 5b6edd75; AS72 and I37 inspected as ancillary reports. M65 global field and M66 local ring analytical sections read in full; M67 assigned physical time versus scale and bending observable, not another log-scale sweep. Latest unrelated Cathedral CI PASS at 13:46:12Z run 47343346388, checkpoint fb7a4f1, predates X70. Prior archive not exhaustively recovered. No change to schedules, manager board, physical gates or older work.

## Physical hypothesis and independent prediction

Can radial conversion observed over a fixed interval of logarithmic scale be interpreted as a local energy-loss law over a fixed laboratory interval as the system grows? In M65 a dimensionless global scale R of finite inertia is coupled to an infinite plane; in M66 a physical radius R of a local ring has inertia NM and relative scale inertia NM R0². At fixed initial edge length l0 and bead mass M, R0=l0/[2 sin(pi/N)] so this last inertia is order N³. The same symbol z=ln(R/R0) does not give the same physical clock across sizes. M66 derived uniform log-scale damping in the symmetric sector and PA66 derived a nonlinear zigzag energy diversion at sub-ballistic time for fixed low modes. Neither is claimed new. X69 gave the general shape/strain correction. Here establish a directly measurable fixed-physical-time upper bound and different size exponents for displacement-only and momentum-occupied modes, and distinguish bending readouts without repeating M67's mode sweep.

Use only M66's exact symmetric sector, one independent harmonic species for each mode m. Let d=2 sin(pi/N), L=dR, v=Rdot, Q=sqrt(K lambda_m)q, y=p/(sqrt(mu)L), c=sqrt(K/mu), omega_m(t)=c sqrt(lambda_m)/L, lambda_m=4 sin²(pi m/N). Physical time equations are
    Ldot=d v, M vdot=(d/L) sum y²,
    Qdot_m=omega_m y_m, ydot_m=-omega_m Q_m-(v/R)y_m.
    E=(sum Q²+y²)/2, Edot=-(v/R)sum y².
Thus v0<=v<=V=sqrt(v0²+2E0/M), total energy per bead E+Mv²/2 exactly constant, and
    E(t)/E0 >= (R0/R(t))² >= (1+V t/R0)^(-2)  (E0>0).
Proof: Edot>=-2(v/R)E, integrate; R<=R0+Vt. Hence the time to release any fixed fraction f in (0,1) satisfies
    t_f >= (R0/V)[(1-f)^(-1/2)-1].
This is uniform over arbitrary finite multispecies spectra and phases, not just PA66's fixed low modes. At fixed physical t and finite per-bead energy, radial conversion per bead is at most O(1/N), even for occupied modes near the lattice Nyquist frequency. At equal z, the required physical time lies between R0(expm1(z))/V and R0(expm1(z))/v0. A fixed-scale interval that takes O(N) time does not establish a fast local mechanism. Holding it fixed in time by scaling v with N requires initial kinetic energy per bead O(N²), not an extensive comparison. M65's global continuum crossover (C72) uses a distinct scale inertia and should not be extrapolated to this ring.

Sharper prediction for a fixed finite number of species with fixed initial Q,y, fixed local parameters and T>0 independent of N. On [0,T], L=l0+O(1/R0), v=v0+O(1/R0), and the damping rate v/R= v0/R0+O(R0^-2) uniformly. For fixed mode indices m, omega_m=c m/R0+O(R0^-2). If all y(0)=0, variation of constants gives uniformly y_m(t)=-(c m/R0)Q_m(0)t+O(R0^-2), Q_m(t)=Q_m(0)+O(R0^-2). Thus
    lim R0³ [E0-E(T)] = (v0 T³/3) sum (c m)² Q_m(0)².
If any fixed low mode initially has momentum, y_m(t)=y_m(0)+O(R0^-1), and instead
    lim R0 [E0-E(T)] = v0 T sum y_m(0)².
For high modes m/N->a in (0,1/2], omega_m->omega*=2 c sin(pi a)/l0. Continuous dependence on the constant-coefficient oscillator yields
    lim R0 [E0-E(T)] = v0 sum integral_0^T [y_m(0) cos(omega* t)-Q_m(0) sin(omega* t)]² dt.
These are energy times length cubed / energy times length, respectively, not dimensionless exponent identities; units on RHS match. No prime or zeta data. In the low displacement-only preparation, the strong suppression follows from two independent mechanisms: long acoustic wavelength prevents rapid potential-to-kinetic transfer, and the expansion rate itself decreases as inverse radius. There is no local dissipation term. Fixed Q0 for a low mode entails displacement q0 growing with R0; local gradient remains bounded, but real compact internal coordinates may invalidate this preparation. An actual experiment would independently measure initial phase, local strain, bead radius and speed, energy and its reciprocal conversion, compare fixed physical T across equal local spacing and energy density, and use X69's shape correction for unconstrained geometry. No global clock fitted.

## Restoring-sign readout versus stability (M67)

For the single-species regular background and a vertical Fourier shape mode l>=2, physical height h and relative height x=h/R obey different instantaneous acceleration relations. M67's angular stiffness kappa_eff is in energy units. With lambda=4 sin²(pi l/N),
    hddot/h = gH = lambda[y²-kappa_eff(lambda-d²)]/(M L²),
    xddot+2(v/R)xdot = gX x,
    gX = (lambda-d²)[y²-kappa_eff lambda]/(M L²).
Indeed gX=gH-Rddot/R and Rddot/R=d² y²/(M L²). In the deliberately selected interval kappa_eff(lambda-d²)<y²<kappa_eff lambda, gH>0 yet gX<0. For a preparation with xdot=0 and h>0, absolute height initially accelerates upward while relative height initially curves downward. This is not a contradiction or proof of long-time stabilization. Measure both coordinate choices and Rddot independently. The nonautonomous relative oscillator with w²=-gX>=0 has diagnostic e_x=(xdot²+w² x²)/2, whose derivative is -2(v/R)xdot²+(w²)dot x²/2. Even nonnegative w² alone gives no monotone diagnostic because w² can vary. This is a kinematic diagnostic, not the physical mechanical energy. No assertion of native parametric instability under M67's sign condition, which requires a separate proof. No numerical replication of its fixed-z gain experiment.

## Executed local numerical certificate

Executed JavaScript RK4 in tool runtime, twice with identical code and deterministic seed; all assertions passed. Physical-time interval T=3 in units l0=1, 100 reduced reciprocal trajectories (five profiles, two bands, five sizes, two steps .01/.005), 27 instantaneous algebraic sign checks. Flat, generic power-law, random weights, random phases, zero-wave controls. Auxiliary work integral avoids subtracting nearly equal total energies; at large N its smallest values are below the absolute conservation error and are NOT inferred from calorimetric subtraction. The scaled integrated derivative is independently refined and tested against analytic limit. Largest size uses four exact invariant-sector species, NOT a million explicit particles. Maximum absolute per-bead total energy error 3.0509483828211614e-11, radial work-ledger mismatch 1.587164427663268e-12, normalized scaled-work step discrepancy 6.007282449260742e-10. At N=1048576, maximum nonzero asymptotic relative discrepancy 0.0000323399274881897. Flat low band loss 7.261140816623035e-15, high band loss 0.000004386560129263166, while both share E0=.5 and common upper bound 0.000020097550271902203. Random-phase low band loss 0.000008625837377563883; that preparation uses a different initial speed/weights, not a fully matched comparison. Example sign result {"N":64,"l":2,"kap":1,"Y2":0.03361416586573599,"gH":0.0001850482535510804,"gX":-0.00013867453910817632}. All physical model parameters, modes and preparation phases investigator-selected, no laboratory realization, arbitrary shape perturbations, microscopic inertia validation, external novelty search, interval numerics or independent audit. No fundamental arithmetic discovery. Root Cathedral CI is unrelated; no claim of CI replay.

Reproduce with Node.js by saving the following block to x70.js and executing node x70.js:
~~~javascript
function experiment(){
let seed=701204;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const sum=a=>a.reduce((x,y)=>x+y,0), T=3;
let profiles=[
{name:"flat-displacement",M:1,c:1,v:.5,E:.5,w:[1,1,1,1],phase:[0,0,0,0]},
{name:"power-displacement",M:1.3,c:.8,v:.7,E:.5,w:[1,2**-2,3**-2,4**-2],phase:[0,0,0,0]},
{name:"random-displacement",M:.8+.4*rand(),c:.8+.4*rand(),v:.4+.4*rand(),E:.5,w:Array.from({length:4},()=>.2+rand()),phase:[0,0,0,0]},
{name:"random-phase",M:1,c:1,v:.6,E:.5,w:Array.from({length:4},()=>.2+rand()),phase:Array.from({length:4},()=>.3+2*rand())},
{name:"zero-wave",M:1,c:1,v:.5,E:0,w:[1,1,1,1],phase:[0,0,0,0]}];
function run(p,N,band,h){
 let d=2*Math.sin(Math.PI/N),R0=1/d, m=band==="low"?[1,2,3,4]:[1/16,1/8,1/4,3/8].map(f=>Math.round(f*N)), k=m.map(i=>2*p.c*Math.sin(Math.PI*i/N)), n=4,
 W=p.w.map(w=>2*p.E*w/sum(p.w)),q=W.map((w,i)=>Math.sqrt(w)*Math.cos(p.phase[i])),y=W.map((w,i)=>Math.sqrt(w)*Math.sin(p.phase[i])),
 a=[1,p.v,0,...q,...y], V=Math.sqrt(p.v*p.v+2*p.E/p.M), maxE=0,maxW=0;
 function rhs(a){let [L,v]=a,Q=a.slice(3,7),Y=a.slice(7,11),S=sum(Y.map(z=>z*z)),b=d*v/L;
 return [d*v,d*S/(p.M*L),b*S,...Q.map((z,i)=>k[i]*Y[i]/L),...Y.map((z,i)=>-b*z-k[i]*Q[i]/L)]}
 const add=(a,b,f)=>a.map((z,i)=>z+f*b[i]);
 for(let j=0;j<Math.round(T/h);j++){let k1=rhs(a),k2=rhs(add(a,k1,h/2)),k3=rhs(add(a,k2,h/2)),k4=rhs(add(a,k3,h));a=a.map((z,i)=>z+h*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
 let E=.5*sum(a.slice(3).map(z=>z*z)),G=.5*p.M*(a[1]*a[1]-p.v*p.v);maxE=Math.max(maxE,Math.abs(E+G-p.E));maxW=Math.max(maxW,Math.abs(G-a[2]));}
 let loss=a[2],bound=p.E*(-Math.expm1(-2*Math.log1p(V*T/R0))),zeroPhase=p.phase.every(x=>x===0);
 let pred,scale;
 if(band==="low"&&zeroPhase){scale=R0**3;pred=p.v*T**3/3*sum(q.map((z,i)=>z*z*(p.c*m[i])**2))}
 else if(band==="low"){scale=R0;pred=p.v*T*sum(y.map(z=>z*z))}
 else {scale=R0;pred=p.v*sum(q.map((z,i)=>{let w=k[i],u=y[i];return (z*z+u*u)*T/2+(u*u-z*z)*Math.sin(2*w*T)/(4*w)-u*z*(1-Math.cos(2*w*T))/(2*w)}))}
 if(loss< -1e-15||loss>bound+1e-12||maxE>2e-7||maxW>1e-10)throw Error(JSON.stringify({p:p.name,N,band,h,loss,bound,maxE,maxW}));
 return {N,band,loss,bound,scaled:loss*scale,pred,relative:pred?Math.abs(loss*scale/pred-1):0,maxE,maxW}}
 let rows=[],maxE=0,maxW=0,maxRef=0;
 for(let p of profiles)for(let band of ["low","high"])for(let N of [64,256,1024,16384,1048576]){
 let a=run(p,N,band,.01),b=run(p,N,band,.005),ref=Math.abs(a.scaled-b.scaled)/Math.max(1,Math.abs(b.scaled));maxRef=Math.max(maxRef,ref);maxE=Math.max(maxE,a.maxE,b.maxE);maxW=Math.max(maxW,a.maxW,b.maxW);
 if(ref>2e-7||(N===1048576&&b.relative>2e-4))throw Error(JSON.stringify({p:p.name,a,b,ref}));rows.push({profile:p.name,...b})}
 // Independent instantaneous sign test for M67's two height coordinates. 
 let signs=[];for(let N of [16,64,256])for(let l of [2,3,Math.floor(N/4)])for(let kap of [.2,1,3]){
 let d=2*Math.sin(Math.PI/N),lam=4*Math.sin(Math.PI*l/N)**2,Y2=kap*(lam-d*d/2),L=1,M=1,
 gH=lam*(Y2-kap*(lam-d*d))/(M*L*L),gR=Y2*d*d/(M*L*L),gX=gH-gR,formula=(lam-d*d)*(Y2-kap*lam)/(M*L*L);
 if(!(gH>0&&gX<0)||Math.abs(gX-formula)>1e-13)throw Error("sign check");signs.push({N,l,kap,Y2,gH,gX})}
 return {T,profiles,trajectories:2*rows.length,maxE,maxW,maxRef,rows,signChecks:signs.length,exampleSign:signs.find(z=>z.N===64&&z.l===2&&z.kap===1)};
}
console.log(JSON.stringify(experiment(),null,2))
~~~

Executed output (second identical run):
~~~json
{
  "T": 3,
  "profiles": [
    {
      "name": "flat-displacement",
      "M": 1,
      "c": 1,
      "v": 0.5,
      "E": 0.5,
      "w": [
        1,
        1,
        1,
        1
      ],
      "phase": [
        0,
        0,
        0,
        0
      ]
    },
    {
      "name": "power-displacement",
      "M": 1.3,
      "c": 0.8,
      "v": 0.7,
      "E": 0.5,
      "w": [
        1,
        0.25,
        0.1111111111111111,
        0.0625
      ],
      "phase": [
        0,
        0,
        0,
        0
      ]
    },
    {
      "name": "random-displacement",
      "M": 1.1957520338706673,
      "c": 0.8486057614907623,
      "v": 0.799572600144893,
      "E": 0.5,
      "w": [
        0.891708417609334,
        0.3898891495075077,
        0.6726519570685923,
        0.43490757145918907
      ],
      "phase": [
        0,
        0,
        0,
        0
      ]
    },
    {
      "name": "random-phase",
      "M": 1,
      "c": 1,
      "v": 0.6,
      "E": 0.5,
      "w": [
        0.9614510795101523,
        0.7941896091680973,
        0.8952685001306235,
        0.2362478990573436
      ],
      "phase": [
        1.840492795407772,
        1.5424120674841106,
        0.7187649348750711,
        1.4753588733263314
      ]
    },
    {
      "name": "zero-wave",
      "M": 1,
      "c": 1,
      "v": 0.5,
      "E": 0,
      "w": [
        1,
        1,
        1,
        1
      ],
      "phase": [
        0,
        0,
        0,
        0
      ]
    }
  ],
  "trajectories": 100,
  "maxE": 3.0509483828211614e-11,
  "maxW": 1.587164427663268e-12,
  "maxRef": 6.007282449260742e-10,
  "rows": [
    {
      "profile": "flat-displacement",
      "N": 64,
      "band": "low",
      "loss": 0.020219489986890004,
      "bound": 0.21697935625002235,
      "scaled": 21.394088475805013,
      "pred": 33.75,
      "relative": 0.36610108219837,
      "maxE": 6.8833827526759706e-15,
      "maxW": 1.960237527853792e-15
    },
    {
      "profile": "flat-displacement",
      "N": 256,
      "band": "low",
      "loss": 0.000454481659652547,
      "bound": 0.07316634858133575,
      "scaled": 30.7418044179013,
      "pred": 33.75,
      "relative": 0.08913172095107258,
      "maxE": 8.881784197001252e-16,
      "maxW": 6.649073110674697e-16
    },
    {
      "profile": "flat-displacement",
      "N": 1024,
      "band": "low",
      "loss": 0.00000763141232564154,
      "bound": 0.01996214170398453,
      "scaled": 33.03446120829357,
      "pred": 33.75,
      "relative": 0.02120114938389417,
      "maxE": 1.1102230246251565e-15,
      "maxW": 6.842662490769667e-16
    },
    {
      "profile": "flat-displacement",
      "N": 16384,
      "band": "low",
      "loss": 1.901035349374761e-9,
      "bound": 0.0012838044538333996,
      "scaled": 33.70624811595537,
      "pred": 33.75,
      "relative": 0.0012963521198409156,
      "maxE": 8.326672684688674e-16,
      "maxW": 8.293319724278867e-16
    },
    {
      "profile": "flat-displacement",
      "N": 1048576,
      "band": "low",
      "loss": 7.261140816623035e-15,
      "bound": 0.000020097550271902203,
      "scaled": 33.74931744392472,
      "pred": 33.75,
      "relative": 0.000020223883712033874,
      "maxE": 4.884981308350689e-15,
      "maxW": 4.864409368116263e-15
    },
    {
      "profile": "flat-displacement",
      "N": 64,
      "band": "high",
      "loss": 0.066386499311371,
      "bound": 0.21697935625002235,
      "scaled": 0.6764789672767879,
      "pred": 0.7320576358196422,
      "relative": 0.07592116497852808,
      "maxE": 2.397193554770638e-12,
      "maxW": 9.887576868372605e-14
    },
    {
      "profile": "flat-displacement",
      "N": 256,
      "band": "high",
      "loss": 0.01772687439095239,
      "bound": 0.07316634858133575,
      "scaled": 0.7222759681066512,
      "pred": 0.7320576358196422,
      "relative": 0.01336188195351462,
      "maxE": 2.375877272697835e-13,
      "maxW": 7.879114027886658e-15
    },
    {
      "profile": "flat-displacement",
      "N": 1024,
      "band": "high",
      "loss": 0.004478972043154499,
      "bound": 0.01996214170398453,
      "scaled": 0.7299600987245353,
      "pred": 0.7320576358196422,
      "relative": 0.002865262231379506,
      "maxE": 5.101474798152594e-13,
      "maxW": 7.32920668600201e-16
    },
    {
      "profile": "flat-displacement",
      "N": 16384,
      "band": "high",
      "loss": 0.00028069310581031124,
      "bound": 0.0012838044538333996,
      "scaled": 0.7319338279777314,
      "pred": 0.7320576358196422,
      "relative": 0.00016912307973149243,
      "maxE": 7.637224186396452e-13,
      "maxW": 6.331876212586907e-16
    },
    {
      "profile": "flat-displacement",
      "N": 1048576,
      "band": "high",
      "loss": 0.000004386560129263166,
      "bound": 0.000020097550271902203,
      "scaled": 0.7320557088859495,
      "pred": 0.7320576358196422,
      "relative": 0.000002632215823528128,
      "maxE": 7.813749647311852e-13,
      "maxW": 2.225062378812849e-16
    },
    {
      "profile": "power-displacement",
      "N": 64,
      "band": "low",
      "loss": 0.006559027522057124,
      "bound": 0.21749527102902125,
      "scaled": 6.940057103968218,
      "pred": 11.328936585365854,
      "relative": 0.38740436477215057,
      "maxE": 1.5543122344752192e-15,
      "maxW": 6.331740687315346e-16
    },
    {
      "profile": "power-displacement",
      "N": 256,
      "band": "low",
      "loss": 0.00014879128070362672,
      "bound": 0.0734055446165955,
      "scaled": 10.06445992557075,
      "pred": 11.328936585365854,
      "relative": 0.11161477074807624,
      "maxE": 1.4988010832439613e-15,
      "maxW": 7.290446458335653e-16
    },
    {
      "profile": "power-displacement",
      "N": 1024,
      "band": "low",
      "loss": 0.000002541937150238946,
      "bound": 0.02003348671807508,
      "scaled": 11.00340547729868,
      "pred": 11.328936585365854,
      "relative": 0.028734480559073794,
      "maxE": 1.2212453270876722e-15,
      "maxW": 5.211747137643611e-16
    },
    {
      "profile": "power-displacement",
      "N": 16384,
      "band": "low",
      "loss": 6.377958544942494e-10,
      "bound": 0.001288526787030284,
      "scaled": 11.308419554629218,
      "pred": 11.328936585365854,
      "relative": 0.00181102882711337,
      "maxE": 8.881784197001252e-16,
      "maxW": 5.132203317430119e-16
    },
    {
      "profile": "power-displacement",
      "N": 1048576,
      "band": "low",
      "loss": 2.4373433617340177e-15,
      "bound": 0.000020171617877380618,
      "scaled": 11.328615834950895,
      "pred": 11.328936585365854,
      "relative": 0.000028312490986448502,
      "maxE": 2.7200464103316335e-15,
      "maxW": 2.4373433617340177e-15
    },
    {
      "profile": "power-displacement",
      "N": 64,
      "band": "high",
      "loss": 0.05110232372199826,
      "bound": 0.21749527102902125,
      "scaled": 0.5207330938593447,
      "pred": 0.6909018654739782,
      "relative": 0.24629948205146746,
      "maxE": 2.758904216193514e-13,
      "maxW": 8.756884106730922e-15
    },
    {
      "profile": "power-displacement",
      "N": 256,
      "band": "high",
      "loss": 0.01576411425599199,
      "bound": 0.0734055446165955,
      "scaled": 0.6423039185859969,
      "pred": 0.6909018654739782,
      "relative": 0.07033986925862734,
      "maxE": 6.672440377997191e-14,
      "maxW": 1.3010426069826053e-15
    },
    {
      "profile": "power-displacement",
      "N": 1024,
      "band": "high",
      "loss": 0.004162278173347388,
      "bound": 0.02003348671807508,
      "scaled": 0.6783469414548505,
      "pred": 0.6909018654739782,
      "relative": 0.018171790592162784,
      "maxE": 1.0047518372857667e-14,
      "maxW": 1.3461454173580023e-15
    },
    {
      "profile": "power-displacement",
      "N": 16384,
      "band": "high",
      "loss": 0.00026465355988912286,
      "bound": 0.001288526787030284,
      "scaled": 0.690109194589501,
      "pred": 0.6909018654739782,
      "relative": 0.0011472988047780408,
      "maxE": 3.774758283725532e-14,
      "maxW": 6.860289246402029e-16
    },
    {
      "profile": "power-displacement",
      "N": 1048576,
      "band": "high",
      "loss": 0.000004139887407292769,
      "bound": 0.000020171617877380618,
      "scaled": 0.6908894717836216,
      "pred": 0.6909018654739782,
      "relative": 0.000017938423640173617,
      "maxE": 4.118927421359331e-14,
      "maxW": 5.016228640011269e-16
    },
    {
      "profile": "random-displacement",
      "N": 64,
      "band": "low",
      "loss": 0.01766075998106876,
      "bound": 0.22872617465165154,
      "scaled": 18.686715729720397,
      "pred": 33.541291036406605,
      "relative": 0.4428742856249229,
      "maxE": 4.884981308350689e-15,
      "maxW": 1.7104373473131318e-15
    },
    {
      "profile": "random-displacement",
      "N": 256,
      "band": "low",
      "loss": 0.0004322410364942542,
      "bound": 0.07872792897093862,
      "scaled": 29.23741612688162,
      "pred": 33.541291036406605,
      "relative": 0.1283157200136824,
      "maxE": 2.55351295663786e-15,
      "maxW": 1.4860617077172567e-15
    },
    {
      "profile": "random-displacement",
      "N": 1024,
      "band": "low",
      "loss": 0.000007493587669786986,
      "bound": 0.021632494308518015,
      "scaled": 32.43785299829348,
      "pred": 33.541291036406605,
      "relative": 0.03289789999184656,
      "maxE": 1.5543122344752192e-15,
      "maxW": 1.5121172882077462e-15
    },
    {
      "profile": "random-displacement",
      "N": 16384,
      "band": "low",
      "loss": 1.887817811510998e-9,
      "bound": 0.0013946245801445733,
      "scaled": 33.47189497209376,
      "pred": 33.541291036406605,
      "relative": 0.0020689741559895003,
      "maxE": 1.0547118733938987e-15,
      "maxW": 6.979222058628534e-16
    },
    {
      "profile": "random-displacement",
      "N": 1048576,
      "band": "low",
      "loss": 7.21615071076513e-15,
      "bound": 0.00002183598558922816,
      "scaled": 33.54020631348663,
      "pred": 33.541291036406605,
      "relative": 0.0000323399274881897,
      "maxE": 7.16093850883226e-15,
      "maxW": 7.21615071076513e-15
    },
    {
      "profile": "random-displacement",
      "N": 64,
      "band": "high",
      "loss": 0.07665444947792062,
      "bound": 0.22872617465165154,
      "scaled": 0.7811094628861152,
      "pred": 0.990049059965016,
      "relative": 0.2110396398803549,
      "maxE": 1.3649081864741675e-12,
      "maxW": 3.924985336745124e-14
    },
    {
      "profile": "random-displacement",
      "N": 256,
      "band": "high",
      "loss": 0.022811591001870947,
      "bound": 0.07872792897093862,
      "scaled": 0.9294511605124604,
      "pred": 0.990049059965016,
      "relative": 0.06120696630396971,
      "maxE": 3.4994229736184934e-13,
      "maxW": 2.687086664288074e-15
    },
    {
      "profile": "random-displacement",
      "N": 1024,
      "band": "high",
      "loss": 0.005978468244670326,
      "bound": 0.021632494308518015,
      "scaled": 0.9743403682929653,
      "pred": 0.990049059965016,
      "relative": 0.015866579048724905,
      "maxE": 6.927791673660977e-14,
      "maxW": 8.87744738831131e-16
    },
    {
      "profile": "random-displacement",
      "N": 16384,
      "band": "high",
      "loss": 0.00037929835157459016,
      "bound": 0.0013946245801445733,
      "scaled": 0.9890563347189796,
      "pred": 0.990049059965016,
      "relative": 0.0010027030843011708,
      "maxE": 2.2137847111025621e-13,
      "maxW": 6.986056698410348e-16
    },
    {
      "profile": "random-displacement",
      "N": 1048576,
      "band": "high",
      "loss": 0.0000059323922880519936,
      "bound": 0.00002183598558922816,
      "scaled": 0.9900335374062073,
      "pred": 0.990049059965016,
      "relative": 0.000015678575372102266,
      "maxE": 2.3081536681957004e-13,
      "maxW": 1.3708686150224608e-15
    },
    {
      "profile": "random-phase",
      "N": 64,
      "band": "low",
      "loss": 0.1027944872105416,
      "bound": 0.22292182732054322,
      "scaled": 1.0474766597313756,
      "pred": 1.4395516628403384,
      "relative": 0.2723591054282628,
      "maxE": 8.881784197001252e-16,
      "maxW": 1.6653345369377348e-15
    },
    {
      "profile": "random-phase",
      "N": 256,
      "band": "low",
      "loss": 0.03305961477504056,
      "bound": 0.07594930929927551,
      "scaled": 1.3470036928259919,
      "pred": 1.4395516628403384,
      "relative": 0.06428943983277602,
      "maxE": 8.881784197001252e-16,
      "maxW": 3.3133218391157016e-16
    },
    {
      "profile": "random-phase",
      "N": 1024,
      "band": "low",
      "loss": 0.008703750230070958,
      "bound": 0.02079495394219889,
      "scaled": 1.4184929747276693,
      "pred": 1.4395516628403384,
      "relative": 0.01462864352580362,
      "maxE": 1.2212453270876722e-15,
      "maxW": 5.173812767100827e-16
    },
    {
      "profile": "random-phase",
      "N": 16384,
      "band": "low",
      "loss": 0.0005515761723620677,
      "bound": 0.001338989862503217,
      "scaled": 1.4382870505237846,
      "pred": 1.4395516628403384,
      "relative": 0.0008784765070943834,
      "maxE": 5.551115123125783e-16,
      "maxW": 3.8055496254241206e-16
    },
    {
      "profile": "random-phase",
      "N": 1048576,
      "band": "low",
      "loss": 0.000008625837377563883,
      "bound": 0.00002096317247107915,
      "scaled": 1.439531959004092,
      "pred": 1.4395516628403384,
      "relative": 0.000013687481147828251,
      "maxE": 1.3322676295501878e-15,
      "maxW": 1.0565634874165966e-16
    },
    {
      "profile": "random-phase",
      "N": 64,
      "band": "high",
      "loss": 0.08995986096493787,
      "bound": 0.22292182732054322,
      "scaled": 0.9166917140259705,
      "pred": 0.9705106173627401,
      "relative": 0.055454213868382785,
      "maxE": 1.3000711618360583e-12,
      "maxW": 6.006306563222097e-14
    },
    {
      "profile": "random-phase",
      "N": 256,
      "band": "high",
      "loss": 0.023547408559565563,
      "bound": 0.07594930929927551,
      "scaled": 0.9594318174016976,
      "pred": 0.9705106173627401,
      "relative": 0.011415434064130148,
      "maxE": 2.1616042289451798e-13,
      "maxW": 4.513750484491652e-15
    },
    {
      "profile": "random-phase",
      "N": 1024,
      "band": "high",
      "loss": 0.005939307521675345,
      "bound": 0.02079495394219889,
      "scaled": 0.9679581526979316,
      "pred": 0.9705106173627401,
      "relative": 0.0026300224017585805,
      "maxE": 2.2715163083830703e-13,
      "maxW": 4.683753385137379e-16
    },
    {
      "profile": "random-phase",
      "N": 16384,
      "band": "high",
      "loss": 0.0003721267981875463,
      "bound": 0.001338989862503217,
      "scaled": 0.9703558308075193,
      "pred": 0.9705106173627401,
      "relative": 0.00015948981129276785,
      "maxE": 3.682609772681644e-13,
      "maxW": 8.692048816816289e-16
    },
    {
      "profile": "random-phase",
      "N": 1048576,
      "band": "high",
      "loss": 0.00000581539429340151,
      "bound": 0.00002096317247107915,
      "scaled": 0.9705082037989644,
      "pred": 0.9705106173627401,
      "relative": 0.0000024869009493944105,
      "maxE": 3.768652057090094e-13,
      "maxW": 7.217694798495981e-16
    },
    {
      "profile": "zero-wave",
      "N": 64,
      "band": "low",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 256,
      "band": "low",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 1024,
      "band": "low",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 16384,
      "band": "low",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 1048576,
      "band": "low",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 64,
      "band": "high",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 256,
      "band": "high",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 1024,
      "band": "high",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 16384,
      "band": "high",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    },
    {
      "profile": "zero-wave",
      "N": 1048576,
      "band": "high",
      "loss": 0,
      "bound": 0,
      "scaled": 0,
      "pred": 0,
      "relative": 0,
      "maxE": 0,
      "maxW": 0
    }
  ],
  "signChecks": 27,
  "exampleSign": {
    "N": 64,
    "l": 2,
    "kap": 1,
    "Y2": 0.03361416586573599,
    "gH": 0.0001850482535510804,
    "gX": -0.00013867453910817632
  }
}
~~~

Manager handoff: the scale-clock bound does not need a spectral hypothesis, and fixed-time loss distinguishes initially stored momentum, long-wave displacement and short-wave displacement. The height-coordinate sign test further prevents claiming actual mechanical stabilization from normalized restoring sign. Keep M65 and M66 distinct, and compare actual local inertia and clocks before interpreting new tensile constitutive models. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped prediction; P1/G1 OPEN. No notification warranted. RESUME HERE: wait for manager's calibrated tensile/linkage Hamiltonian; derive the new work readout rather than another mode sweep. No competing manager edits or schedule changes.
