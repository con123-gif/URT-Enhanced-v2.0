# P-G70 — local nonlinear mode mixing does not destabilize the prepared free-shape product state at sufficiently small perturbations
2026-12-04. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact conserved functional and local barrier in the stipulated p=2 defocusing model; P1/G1 OPEN. No broader physical or arithmetic claim.

Preflight: root AGENTS.md, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, summary d1766307 at 16:22:49Z (unrelated Cathedral CI), PRIME_GEOMETRY.md c633efb8, manager BOARD P-M70, PG69 commit 6c9e053edfc022a1df69222801fc42dc98ae63c0 inspected. Recovered prior discussion excerpts on 1 Dec cone, arithmetic scattering, golden relative spiral, earlier four-/six-wave and wave-strain investigations, Dec4 free geometry and audit PA69; full transcripts unavailable. PG69 has separately conserved charges and therefore no mode redistribution. Here the field nonlinearity directly transfers modal charges, while total charge, momenta and energy remain exact. Manager's assembly model is distinct. No alteration of prior research or other lanes; no claim of literature novelty.

Model and units: reuse PG69 unit-area material-coordinate periodic rectangle, dimensionless angular coordinates x,y in [0,2pi), average integral normalized to one. Time unit L/(2pi c) for p=2; mass parameter M0 is a dimensionless gap frequency, g>0 is quartic stiffness in normalized field units, I>0 dimensionless shape inertia. Shape q gives metric G(q)=diag(exp(-2q),exp(2q)). Complex scalar psi, local defocusing potential M0²|psi|²/2+g|psi|^4/4. No restoring spring for q. H=I qdot²/2 + integral (|psidot|² + grad psi* G grad psi + M0²|psi|²)/2 + g integral |psi|^4/4. Equations psiddot=div(G grad psi)-M0² psi-g|psi|²psi, I qddot=-integral grad psi* G' grad psi/2. Stipulated global material-coordinate shape actuator; no derivation of convective strain or finite-speed material mechanics. Charge J=Im integral conj(psi) psidot, momenta P_i=Re integral conj(psidot) d_i psi conserved by uniform U(1) and translations; H conserved by autonomous action. Nonlinearity genuinely mixes Fourier modes through projected local cubic, not an imposed set of arithmetic transfers. No primes, zeta or RH supplied.

Exact charged traveling state psi=r exp(i(k·x+Omega t)), k=(m,n) positive integers, r>0, q0=log(m/n)/2, W0=k^T G(q0)k=2mn, Omega²=W0+M0²+g r². W_k(q)=W0 cosh(2(q-q0)). At equilibrium q force vanishes. The frequency's squared shift is additive in gap and interaction, so the earlier square-root product is recovered only after independent calibration or a limiting regime. Let h=g r², v=G(q0)k/Omega, mu=(M0²+h)/Omega, d_l=v·l+mu. Define F=H-v·P-mu J+g r^4/4. This is conserved, and zero on the traveling state. Complete the square:
F=I qdot²/2 + sum_l |dot z_l-i d_l z_l|²/2 + sum_l D_l(q)|z_l|²/2 + (g/4) integral (|psi|²-r²)²,
D_l(q)=l^T G(q)l+M0²-d_l²+h.
At q0, D_l(q0)=(l-k)^T(G(q0)-vv^T)(l-k). This follows from d_k=Omega and G(q0)k=Omega v. By weighted Cauchy, D_l(q0)>=lambda (l-k)^T G(q0)(l-k), lambda=(M0²+h)/Omega²>0. Central coefficient D_k(q)=W0[cosh(2(q-q0))-1]>=0 for every q.

Uniform offcentral coercivity: w=min eigenvalue G(q0)>0 and epsilon=lambda w/[4(w+W0)], R=-log(1-epsilon)/2. For |q-q0|<=R, G(q)>= (1-epsilon)G(q0). With l=k+b, b!=0 and b^TG(q0)b>=w, W_l(q0)<=2b^TG(q0)b+2W0. Therefore D_l(q)>=lambda b^TG(q0)b -epsilon W_l(q0)>=(lambda/2)b^TG(q0)b>=delta=lambda w/2. This estimate is uniform over all integer Fourier labels, not a numerical truncation. For general r, define S=sum_(l!=k)|z_l|² and N=sum_l |z_l|². In the neighborhood, F>=delta S/2+g(N-r²)²/4 + D_k(q)|z_k|²/2 + I qdot²/2, by Jensen on density. At |q-q0|=R at least one holds: |z_k|²>=r²/2, S>=r²/4, or |N-r²|>=r²/4. Thus F>=B=min{r² W0[cosh(2R)-1]/4, delta r²/8, g r^4/64}>0 at that boundary. For any continuous smooth solution starting strictly inside with F<B, q cannot reach the boundary, S<=2F/delta throughout its existence, and total density norm and mechanical velocity remain bounded by the same functional. The stronger quadratic form also bounds the offcentral gradient in G(q0). This is a nonlinear conserved barrier, not just a linear eigenvalue test. It rules out order-one transfer out of the prepared carrier as F->0 in this model, even with a fully local mode-mixing nonlinearity. It does not prove a general global smooth PDE existence theorem; for finite Galerkin Hamiltonians the bounds give global continuation. It does not prohibit large perturbations, focusing, nonuniform or competing shape degrees of freedom, parametric or dissipative processes, other initial configurations, or emergent spectra in other models.

Executed in local JS runtime, twice (second execution used below for archive). Galerkin projection on relative square offsets |b_i|<=M, M=1,2, exact cubic convolution without aliasing via density coefficients. Velocity Verlet, I=2,r=1, duration 12, three runs per case (M1 dt .002 and .001, M2 dt .001); 8 cases, 24 runs, 241 sampled frames/run. Seeded local perturbations in eight nearest sidebands only, same low-band initial data across refinements. Five small-perturbation cases with 15 certified trajectories inside exact barrier. Three larger-perturbation/control cases not certified. Controls include g=0 and separable p=4 positive bending dispersion W_l=|l_x|^4 exp(-4q)+|l_y|^4 exp(4q), independently chosen random material gap and coupling. p=4 is an alternative constitutive model with its own time scale; the p=2 coercivity argument is NOT applied to p=4, and its F is just an arbitrary conserved linear combination with nonzero carrier offset, not a stability criterion. The linear and power controls are not energy matched. Numerical identity evaluates both completed square and conservation form separately. Ref and trunc report maximum absolute differences over sampled shape displacement and sideband norm, not full phase traces or certified convergence of the continuum solution. No random population inference. Results all assertions passed. Maximum across all runs normalized H drift 5.31413785668072e-7, normalized J drift 2.092303081370071e-14, normalized P drift 2.091558774629226e-14, absolute F drift 0.000005227550710529272, absolute identity discrepancy 1.9539925233402755e-14, sampled time refinement discrepancy 0.0000014465994528879353, truncation discrepancy 0.00001662439354350575. No CI replay or laboratory validation. Numerical energy error is not a rigorous integration error enclosure.

Results (fine M2 per case, aggregate max across all runs):
```json
{
  "rows": [
    {
      "c": {
        "m": 1,
        "n": 2,
        "g": 1,
        "p": 2,
        "mass": 1,
        "amp": 0.0001
      },
      "ref": 1.460002429573919e-12,
      "trunc": 1.086524584625643e-15,
      "M": 2,
      "dt": 0.001,
      "maxH": 1.058245244484218e-12,
      "maxJ": 1.0877919635664631e-14,
      "maxP": 1.1059218254780212e-14,
      "maxF": 6.126654739091464e-12,
      "maxId": 4.471148141846329e-15,
      "maxSide": 4.569605310476511e-8,
      "maxQ": 8.790208616549222e-9,
      "initialSide": 3.9038338552741544e-8,
      "F0": 1.6529721102997996e-7,
      "radius": 0.004651196331156781,
      "barrier": 0.00004326756663197706,
      "certified": true,
      "frames": 241
    },
    {
      "c": {
        "m": 2,
        "n": 3,
        "g": 1,
        "p": 2,
        "mass": 1,
        "amp": 0.0001
      },
      "ref": 3.0688520903777587e-12,
      "trunc": 1.6604047390102658e-16,
      "M": 2,
      "dt": 0.001,
      "maxH": 5.9812193847218645e-12,
      "maxJ": 5.5783281661118864e-15,
      "maxP": 5.697016004469375e-15,
      "maxF": 8.219958047561704e-11,
      "maxId": 8.296463360503968e-15,
      "maxSide": 4.3250535006971976e-8,
      "maxQ": 3.779175361540155e-9,
      "initialSide": 4.3250535006971976e-8,
      "F0": 3.533391090826399e-7,
      "radius": 0.0009407340498527543,
      "barrier": 0.000005309884881787852,
      "certified": true,
      "frames": 241
    },
    {
      "c": {
        "m": 1,
        "n": 2,
        "g": 1,
        "p": 2,
        "mass": 1,
        "amp": 0.035
      },
      "ref": 1.8188915331708577e-7,
      "trunc": 0.00001662439354350575,
      "M": 2,
      "dt": 0.001,
      "maxH": 8.528169999622471e-9,
      "maxJ": 1.3233547494138616e-14,
      "maxP": 1.376957943426947e-14,
      "maxF": 4.923306429205354e-8,
      "maxId": 1.0141193440560414e-14,
      "maxSide": 0.005626700676608373,
      "maxQ": 0.001097065057737212,
      "initialSide": 0.00478219647271084,
      "F0": 0.020370139383970365,
      "radius": 0.004651196331156781,
      "barrier": 0.00004326756663197706,
      "certified": false,
      "frames": 241
    },
    {
      "c": {
        "m": 1,
        "n": 2,
        "g": 0,
        "p": 2,
        "mass": 1,
        "amp": 0.035
      },
      "ref": 9.827043652476178e-8,
      "trunc": 0,
      "M": 2,
      "dt": 0.001,
      "maxH": 5.898077403079993e-9,
      "maxJ": 1.8666718019617177e-14,
      "maxP": 1.8657328721473448e-14,
      "maxF": 2.9598776318806586e-8,
      "maxId": 2.3245294578089215e-15,
      "maxSide": 0.004979061188911952,
      "maxQ": 0.0011271055348404668,
      "initialSide": 0.00478219647271084,
      "F0": 0.015621137320897649,
      "radius": 0.00278552252472768,
      "barrier": 0,
      "certified": false,
      "frames": 241
    },
    {
      "c": {
        "m": 1,
        "n": 2,
        "g": 1,
        "p": 4,
        "mass": 1,
        "amp": 0.035
      },
      "ref": 0.0000014465994528879353,
      "trunc": 0.0000036685085490380243,
      "M": 2,
      "dt": 0.001,
      "maxH": 1.3285768214425344e-7,
      "maxJ": 8.987073638099634e-15,
      "maxP": 9.40499583222538e-15,
      "maxF": 0.0000013069293487433242,
      "maxId": 1.9539925233402755e-14,
      "maxSide": 0.00478219647271084,
      "maxQ": 0.004085699631195094,
      "initialSide": 0.00478219647271084,
      "F0": 4.085031164807889,
      "radius": 0.0014727551148784016,
      "barrier": 0.000008676036786336994,
      "certified": false,
      "frames": 241
    },
    {
      "c": {
        "m": 2,
        "n": 1,
        "g": 1.4989315003622323,
        "mass": 1.391708417609334,
        "p": 2,
        "amp": 0.0001
      },
      "ref": 3.093168434801084e-12,
      "trunc": 3.622068266683095e-15,
      "M": 2,
      "dt": 0.001,
      "maxH": 1.5930743443433521e-12,
      "maxJ": 7.165714796708004e-15,
      "maxP": 7.328571928571648e-15,
      "maxF": 1.1221690243701232e-11,
      "maxId": 4.8703094271548234e-15,
      "maxSide": 7.525117370130446e-8,
      "maxQ": 7.70869268418295e-9,
      "initialSide": 5.99858278529144e-8,
      "F0": 3.30735451470332e-7,
      "radius": 0.006459050631925967,
      "barrier": 0.00008343983047320869,
      "certified": true,
      "frames": 241
    },
    {
      "c": {
        "m": 1,
        "n": 2,
        "g": 0.7349075714591891,
        "mass": 1.4614510795101523,
        "p": 2,
        "amp": 0.0001
      },
      "ref": 1.3477588973551636e-12,
      "trunc": 4.902831971848702e-16,
      "M": 2,
      "dt": 0.001,
      "maxH": 1.4169371692112873e-12,
      "maxJ": 1.66032964961388e-14,
      "maxP": 1.6603296437945894e-14,
      "maxF": 9.533263067851294e-12,
      "maxId": 4.891433740645076e-15,
      "maxSide": 4.1653475224801934e-8,
      "maxQ": 8.9151491744488e-9,
      "initialSide": 3.9038338552741544e-8,
      "F0": 1.7854295375485663e-7,
      "radius": 0.005837017152160497,
      "barrier": 0.00006814231235097168,
      "certified": true,
      "frames": 241
    },
    {
      "c": {
        "m": 2,
        "n": 3,
        "g": 0.5362478990573436,
        "mass": 1.470246397703886,
        "p": 2,
        "amp": 0.0001
      },
      "ref": 2.72605274604073e-12,
      "trunc": 3.0531133177191805e-16,
      "M": 2,
      "dt": 0.001,
      "maxH": 6.642763178756127e-12,
      "maxJ": 9.498539565925343e-15,
      "maxP": 9.846047102831383e-15,
      "maxF": 9.67745883428961e-11,
      "maxId": 1.08479884896333e-14,
      "maxSide": 4.3250535006971976e-8,
      "maxQ": 3.724883179678784e-9,
      "initialSide": 4.3250535006971976e-8,
      "F0": 3.6427407934525036e-7,
      "radius": 0.001209061308199581,
      "barrier": 0.000008770979755823305,
      "certified": true,
      "frames": 241
    }
  ],
  "mx": {
    "H": 5.31413785668072e-7,
    "J": 2.092303081370071e-14,
    "P": 2.091558774629226e-14,
    "F": 0.000005227550710529272,
    "id": 1.9539925233402755e-14,
    "ref": 0.0000014465994528879353,
    "trunc": 0.00001662439354350575
  },
  "cert": 15,
  "runs": 24,
  "seed": 701204
}
```

Reproduce with node after extracting code below (same algorithm executed in JS runtime, comments omitted):
```javascript
function certificate(){
let seed=701204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const cases=[{m:1,n:2,g:1,p:2,mass:1,amp:0.0001},{m:2,n:3,g:1,p:2,mass:1,amp:0.0001},{m:1,n:2,g:1,p:2,mass:1,amp:.035},{m:1,n:2,g:0,p:2,mass:1,amp:.035},{m:1,n:2,g:1,p:4,mass:1,amp:.035}];
for(let i=0;i<3;i++)cases.push({m:1+Math.floor(2*rnd()),n:1+Math.floor(3*rnd()),g:.5+rnd(),mass:.7+rnd(),p:2,amp:.0001});
function run(c,M,dt){
 const {m,n,g,p,mass,amp}=c,I=2,r=1,q0=.5*Math.log(m/n),W=(a,b,q)=>Math.abs(a)**p*Math.exp(-p*q)+Math.abs(b)**p*Math.exp(p*q),W0=W(m,n,q0),O=Math.sqrt(W0+mass**2+g),h=g*r*r,mu=(mass**2+h)/O,vx=Math.exp(-2*q0)*m/O,vy=Math.exp(2*q0)*n/O;
 const lam=(mass**2+h)/O**2,wmin=Math.min(Math.exp(-2*q0),Math.exp(2*q0)),ep=lam*wmin/(4*(wmin+W0)),radius=-.5*Math.log(1-ep),delta=lam*wmin/2;
 const modes=[];for(let a=-M;a<=M;a++)for(let b=-M;b<=M;b++)modes.push([m+a,n+b,a,b]);
 const K=modes.length,C=(K-1)/2,L=4*M+1,D=L*L,ds=new Int32Array(K*K);
 for(let a=0;a<K;a++)for(let b=0;b<K;b++)ds[a*K+b]=(modes[a][2]-modes[b][2]+2*M)*L+modes[a][3]-modes[b][3]+2*M;
 let x=new Float64Array(K),y=x.slice(),u=x.slice(),v=x.slice(),ax=x.slice(),ay=x.slice(),dr=new Float64Array(D),di=dr.slice(),q=q0,qd=0,qa=0;
 let local=12345+m*101+n*103;function rand(){return ((local=(Math.imul(local,1664525)+1013904223)>>>0)/4294967296)*2-1}
 x[C]=1;v[C]=O;
 for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(a||b){let j=(a+M)*(2*M+1)+b+M;x[j]=amp*rand();y[j]=amp*rand();u[j]=amp*rand();v[j]=amp*rand()}
 function density(){dr.fill(0);di.fill(0);for(let a=0;a<K;a++)for(let b=0;b<K;b++){let j=ds[a*K+b];dr[j]+=x[a]*x[b]+y[a]*y[b];di[j]+=y[a]*x[b]-x[a]*y[b]}}
 function force(){density();qa=0;for(let a=0;a<K;a++){let [j,k]=modes[a],A=Math.abs(j)**p*Math.exp(-p*q),B=Math.abs(k)**p*Math.exp(p*q),fx=0,fy=0;for(let b=0;b<K;b++){let d=ds[a*K+b];fx+=dr[d]*x[b]-di[d]*y[b];fy+=dr[d]*y[b]+di[d]*x[b]}ax[a]=-(A+B+mass**2)*x[a]-g*fx;ay[a]=-(A+B+mass**2)*y[a]-g*fy;qa-=.5*p*(B-A)*(x[a]**2+y[a]**2)/I}}
 function obs(){let H=I*qd**2/2,J=0,Px=0,Py=0,side=0,N=0,rel=I*qd**2/2,coef=0,quart=0;
 for(let a=0;a<K;a++){let [j,k]=modes[a],z2=x[a]**2+y[a]**2,ja=x[a]*v[a]-y[a]*u[a],d=vx*j+vy*k+mu;N+=z2;J+=ja;Px+=j*ja;Py+=k*ja;H+=.5*(u[a]**2+v[a]**2+(W(j,k,q)+mass**2)*z2);if(a!==C)side+=z2;rel+=.5*((u[a]+d*y[a])**2+(v[a]-d*x[a])**2);coef+=.5*(W(j,k,q)+mass**2-d*d+h)*z2}
 for(let j=0;j<D;j++){H+=g/4*(dr[j]**2+di[j]**2);quart+=g/4*((dr[j]-(j===(D-1)/2?r*r:0))**2+di[j]**2)}
 const F=H-vx*Px-vy*Py-mu*J+g*r**4/4;
 return {H,J,Px,Py,side,N,F,identity:Math.abs(F-(rel+coef+quart)),q};
 }
 force();let o=obs(),base=o,maxH=0,maxJ=0,maxP=0,maxF=0,maxId=0,maxSide=o.side,maxQ=0,frames=0,trace=[];
 const barrier=Math.min(W0*(Math.cosh(2*radius)-1)/4,g/64,delta/8);
 const certified=p===2&&g>0&&base.F<barrier;
 for(let j=0;j<=Math.round(12/dt);j++){
  if(j%Math.round(.05/dt)===0){o=obs();maxH=Math.max(maxH,Math.abs(o.H-base.H)/Math.max(1,base.H));maxJ=Math.max(maxJ,Math.abs(o.J-base.J)/Math.max(1,Math.abs(base.J)));maxP=Math.max(maxP,Math.abs(o.Px-base.Px)/Math.max(1,Math.abs(base.Px)),Math.abs(o.Py-base.Py)/Math.max(1,Math.abs(base.Py)));maxF=Math.max(maxF,Math.abs(o.F-base.F));maxId=Math.max(maxId,o.identity);maxSide=Math.max(maxSide,o.side);maxQ=Math.max(maxQ,Math.abs(q-q0));frames++;trace.push([q-q0,o.side]);if(certified&&(Math.abs(q-q0)>=radius||o.side>2*Math.max(o.F,0)/delta+1e-10))throw Error(JSON.stringify({c,M,dt,o,radius,delta,base,barrier}))}
  if(j===Math.round(12/dt))break;
  for(let a=0;a<K;a++){u[a]+=.5*dt*ax[a];v[a]+=.5*dt*ay[a];x[a]+=dt*u[a];y[a]+=dt*v[a]}qd+=.5*dt*qa;q+=dt*qd;force();for(let a=0;a<K;a++){u[a]+=.5*dt*ax[a];v[a]+=.5*dt*ay[a]}qd+=.5*dt*qa;
 }
 if(maxH>1e-3||maxJ>1e-10||maxP>1e-10||maxId>1e-9)throw Error(JSON.stringify({c,M,dt,maxH,maxJ,maxP,maxId}));
 return {M,dt,maxH,maxJ,maxP,maxF,maxId,maxSide,maxQ,initialSide:base.side,F0:base.F,radius,barrier,certified,frames,trace};
}
let rows=[],mx={H:0,J:0,P:0,F:0,id:0,ref:0,trunc:0},cert=0;
for(let c of cases){let a=run(c,1,.002),b=run(c,1,.001),d=run(c,2,.001);for(let e of [a,b,d]){mx.H=Math.max(mx.H,e.maxH);mx.J=Math.max(mx.J,e.maxJ);mx.P=Math.max(mx.P,e.maxP);mx.F=Math.max(mx.F,e.maxF);mx.id=Math.max(mx.id,e.maxId);cert+=e.certified?1:0}let diff=(s,t)=>Math.max(...s.trace.map((r,i)=>Math.max(...r.map((v,j)=>Math.abs(v-t.trace[i][j])))));let ref=diff(a,b),trunc=diff(b,d);mx.ref=Math.max(mx.ref,ref);mx.trunc=Math.max(mx.trunc,trunc);rows.push({c,ref,trunc,...Object.fromEntries(Object.entries(d).filter(([k])=>k!=="trace"))})}
return {rows,mx,cert,runs:cases.length*3,seed:701204};
}
console.log(JSON.stringify(certificate(),null,2));
```

Physical discriminator: independently calibrate linear dispersion, gap, nonlinear stiffness, global shape inertia, area and amplitude. Prepare a traveling mode and release the shape; measure temporal carrier frequency, Fourier sideband power, shape displacement, momentum and charge simultaneously. For p=2 and positive g, initial F below B predicts no escape from the shape interval and S<=2F/delta without fitting. Larger disturbances and alternative dispersion are separate controls. Distinguish carrier frequency shift from a genuinely generated spectrum; the prepared integers have not been selected by dynamics. Literal material implementation, spatially propagating strain, larger broadband initial data and independent audit unverified. No prime selection or fundamental RH law. Manager handoff: check the energy-momentum square, uniform neighborhood bound and boundary argument; no notification recommended for this restricted negative result. Next: retire near-carrier spontaneous selection, and test whether a different autonomous mechanism with spatially varying shape and competing local modes can generate new native lengths (coordinate against manager's local assembly before overlap). No old project queue, gate, protected workflow or schedule edits.
