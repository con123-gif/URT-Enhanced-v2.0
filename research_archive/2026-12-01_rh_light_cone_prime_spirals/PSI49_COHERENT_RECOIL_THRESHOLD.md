# PSI49 — 2026-12-04 — coherent two-sided recoil, support-controlled interference onset

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the conditional elastic two-body model; P1/G1 OPEN. Manager handoff below. No fundamental discovery notification.

Preflight: AGENTS read, board M58 read, PSI48 commit 3f6507735e8dc1361fc4dbe9a4d7aba6c0ad801c and full relevant note bb905381, main SPIRAL_INTERACTIONS tail 63cdcb79, RESEARCH_STATE cb6b54a1, RESEARCH_LOG 8b070977, protocol ca67d897 and continuity 61459cfd. PSI48 was a classical stochastic sequence, not coherent histories. This step treats single-photon opposite-direction coherent input and a free finite-mass scatterer, not the manager's classical chiral field. Full historical conversation, other auxiliary peer files, CI and exhaustive literature novelty checks not recovered. User's independent project directive leaves old queue, gates, registry and protected workflows untouched.

## Exact kinematics and unitary scattering

Use c=1, mirror rest energy M>0, photon positive light-cone energy x=2E. Mirror rapidity r gives mirror components M exp(±r). Total light-cone components U=M exp(eta+Y), V=M exp(eta-Y), where eta>0 and Y is total rapidity. In a fixed total energy-momentum sector there are two elastic configurations, labeled + and - by photon direction:

    r_plus=Y-eta, x_plus=2 M sinh(eta) exp(Y);
    r_minus=Y+eta, x_minus=2 M sinh(eta) exp(-Y).
    E_total=M exp(eta) cosh(Y), P_total=M exp(eta) sinh(Y).

These follow by using the opposite photon light-cone component equal to zero and the mirror mass shell UV=M² for the mirror alone. Photon energies E_±=x_±/2, mirror energies M cosh(r_±), signed photon momenta ±E_±. Each branch independently has the same total E,P. Physical momentum is P/c when energy units used.

Represent asymptotic normalized product wavefunctions in L²(dr dl), l=log(x/x0), x0>0. This is a choice of amplitude normalization; invariant one-particle measures in 1D are proportional to dr and dl. For f(r),g(l) identical across incident directions, J=|d(r,l)/d(Y,eta)|=1+coth(eta) in both directions. Put t=log(2M sinh(eta)/x0). Sector amplitudes A=sqrt(J) f(Y-eta)g(t+Y), B=sqrt(J) f(Y+eta)g(t-Y). Thus ∫|A|²=∫|B|²=1 on dY d eta. In t,Y variables J d eta=(1+tanh eta) dt.

Take an elastic, translationally invariant scattering S(eta) on this twofold degeneracy, the real orthogonal rotation [[sqrt(T),sqrt(1-T)],[-sqrt(1-T),sqrt(T)]], T in [0,1]. This is a stipulated sector unitary, not a microscopic derivation of a local relativistic interaction or a claim of time-reversal reciprocity in a fixed phase convention. Relative phase theta of a single-photon incident superposition (A, exp(i theta) B)/sqrt(2) is coherently controlled. Outgoing positive-direction probability density:

    p_+(theta)=[T|A|²+(1-T)|B|²+2 sqrt(T(1-T)) Re(exp(i theta) A* B)]/2.

The minus probability has opposite cross term; sum is (|A|²+|B|²)/2. E and P are conserved pointwise, including mirror. Integrated probability modulation between phase 0 and pi for real nonnegative f,g is C_T=∫2 sqrt(T(1-T)) A B; for T=1/2 it equals C=∫AB. Relative to incoherent input, every diagonal output observable O_± has phase-dependent correction cos(theta)∫sqrt(T(1-T))AB (O_+-O_-). In particular mirror energy changes oppositely to photon energy. For even f, g arbitrary real and T(eta), AB is even in Y, so the phase-dependent energy correction vanishes (E_+-E_- odd); signed photon momentum correction need not vanish. Direction contrast does not imply a net energy change. Asymmetric preparations can have a phase-dependent energy ledger. No two-photon stimulation or repeated cavity path coherence has been included.

## Exact support threshold and non-universal onset exponent

Assume f supported |r|<=R, g supported |l|<=L (L>0), real nonnegative. For AB nonzero, both |Y-eta| and |Y+eta|<R are necessary for interior support, hence |Y|<R-eta. Also both |t+Y| and |t-Y|<L, so |Y|<L-|t|. Thus overlap exactly vanishes for R<=R0=asinh(x0 exp(-L)/(2M)). More general sector phases do not evade disjoint support. For f,g positive inside their supports and R>R0 the overlap is strictly positive, since choose eta between R0 and min(R,asinh(x0 exp(L)/(2M))) and Y near zero. For positive balanced mixing near onset this gives a sharp interference threshold; not an absolute ban on joint observables that mix distinct total momentum sectors or entangled preparations.

Let delta=R-R0 decrease to zero from above, and the packet shapes vanish at both relevant support edges as positive constants times distance^a for f and distance^b for g, with a,b>=0 and smooth limiting coefficients as R varies. Near eta=R0+delta u, Y=delta v, t+L=coth(R0) delta u+O(delta²). The overlap integration region tends after rescaling to 0<u<1, |v|<min(1-u,coth(R0)u). The product of mirror amplitudes scales as delta^(2a) [(1-u)^2-v²]^a, and photon amplitudes as delta^(2b) [(coth(R0)u)^2-v²]^b. Jacobian and normalization have nonzero finite limits; dY d eta contributes delta². Bounded convergence yields

    C ~ positive_constant * delta^(2a+2b+2).

This is an exact asymptotic for specified compact edge profiles; if T is continuous with 0<T(R0)<1, C_T shares the exponent with a prefactor 2 sqrt(T(R0)(1-T(R0))). It measures probability contrast, not a field energy exponent. Gaussian packets do not have a sharp support onset. No prime, golden or RH input is needed; the exponent depends on independently preparable spectral edge smoothness, not a universal 1/2. Golden choice below is a deliberate control, not a selected ratio.

## Executed numerical receipt

JS sandbox midpoint quadrature at 240² and 480², 11 preparations (22 integrations), plus 40 small-overlap quadratures at 120² and 240², four independent edge-power pairs. Opposite directions plus phase 0,pi/2,pi; incoherent diagonal control equals pi/2 for real packets. Uniform 50:50, generic power, deterministic oscillatory/random-preparation controls. No stochastic Monte Carlo or time integration claimed. Max input norm residual 1.33282e-8, energy/momentum/work ledger 4.4409e-16, pointwise kinematic residual 1.3323e-15 (fine grid), local probability residual 1.7764e-15 (fine), max overlap refinement difference 1.64812e-6. All final assertions passed. No rigorous quadrature error enclosure.

M=1, x0=.8, L=.2: R0=.3219040255550025. R=.08 and R=R0 have exactly zero overlap. R=.8 gives C=.13988717360285838 and positive-output probabilities .5699435866655281/.43005641306267356 for phases 0/pi. Mean mirror work .0791162628881685 independent of phase by symmetry. Golden-prepared R=log(phi), x0=2 sinh(log(phi))=1, L=.3: C=.002283151531655403; 20% x0 detuning gives .000011509160351390668. Power control C=.19914239206678908, weighted .1842736202734207. Oscillatory asymmetric profile C=.18461227011651826, weighted .1801224729928956; mirror work at phase 0/pi .06688715360071468/.06745346222239566. Four randomized preparations C=.10448054884981994,0,.000044303420381413286,.0017756297964349147.

Edge-power pairs (a,b)=(1,1),(1,2),(2,1),(2,2), predicted exponents 6,8,8,10; observed final halving slopes 5.9628847668,7.9397538314,7.9512486253,9.9323071987. Max relative coarse/fine overlap discrepancy 2.15626e-5. Smallest delta .00125 gives contrasts 1.70558e-13,8.01321e-17,3.67648e-18,1.09571e-21 respectively; these are direct positive overlap integrals, not differences of probabilities near .5. They are not claimed experimentally measurable at these levels.

## Reproduction (executed algorithm)

~~~javascript
function run(){
const phi=(1+Math.sqrt(5))/2;
let seed=491204;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const cases=[["narrow",.08,.2,.8,"cos",.5],["edge",Math.asinh(.8*Math.exp(-.2)/2),.2,.8,"cos",.5],["wide",.8,.2,.8,"cos",.5],["golden-prepared",Math.log(phi),.3,2*Math.sinh(Math.log(phi)),"cos",.5],["detuned",Math.log(phi),.3,1.2*2*Math.sinh(Math.log(phi)),"cos",.5],["power",.8,.5,.8,"power",.7],["random",.8,.5,.8,"random",.5]];
for(let i=0;i<4;i++)cases.push(["random"+i,.15+.9*rng(),.15+.55*rng(),.4+1.5*rng(),"random",.2+.6*rng()]);
const assert=(ok,m)=>{if(!ok)throw Error(m)};
function integrate(c,N){
 let [name,R,L,x0,kind,T0]=c;
 function shape(z){if(Math.abs(z)>=1)return 0;return kind==="cos"?Math.cos(Math.PI*z/2):kind==="power"?(1-z*z)**2:Math.cos(Math.PI*z/2)*(1+.23*Math.cos(5*z)+.12*Math.sin(3*z))}
 let norm=0;for(let i=0;i<8192;i++){let z=-1+(i+.5)*2/8192;norm+=shape(z)**2*2/8192}
 const f=r=>shape(r/R)/Math.sqrt(R*norm),g=l=>shape(l/L)/Math.sqrt(L*norm);
 let etaMax=.5*Math.log1p(x0*Math.exp(L+R)),Ymax=R+etaMax,tmax=L+Ymax,dY=2*Ymax/N,dt=2*tmax/N;
 let A=0,B=0,C=0,weighted=0,p=[0,0,0],Ein=[0,0,0],Eout=[0,0,0],Pin=[0,0,0],Pout=[0,0,0],mechanical=[0,0,0],photon=[0,0,0],maxLocal=0,maxKin=0,coincident=0;
 for(let i=0;i<N;i++){
  let t=-tmax+(i+.5)*dt,eta=Math.asinh(x0*Math.exp(t)/2),J=(1+Math.tanh(eta))*dY*dt,T=kind==="power"?1/(1+(Math.sinh(eta)/T0)**1.3):kind==="random"?T0+.12*Math.sin(5*eta):T0;
  let u=Math.sqrt(T),v=Math.sqrt(1-T);
  for(let j=0;j<N;j++){
   let Y=-Ymax+(j+.5)*dY,a=f(Y-eta)*g(t+Y),b=f(Y+eta)*g(t-Y);if(a===0&&b===0)continue;
   A+=J*a*a;B+=J*b*b;C+=J*a*b;weighted+=J*2*u*v*a*b;if(a*b!==0)coincident++;
   let e1=Math.sinh(eta)*Math.exp(Y),e2=Math.sinh(eta)*Math.exp(-Y),m1=Math.cosh(Y-eta),m2=Math.cosh(Y+eta),p1=Math.sinh(Y-eta),p2=Math.sinh(Y+eta),E=Math.exp(eta)*Math.cosh(Y),P=Math.exp(eta)*Math.sinh(Y);
   maxKin=Math.max(maxKin,Math.abs(e1+m1-E),Math.abs(e2+m2-E),Math.abs(e1+p1-P),Math.abs(-e2+p2-P));
   for(let h=0;h<3;h++){
    let s=[1,0,-1][h],in1=a*a/2,in2=b*b/2,out1=(T*a*a+(1-T)*b*b+2*u*v*a*b*s)/2,out2=((1-T)*a*a+T*b*b-2*u*v*a*b*s)/2;
    maxLocal=Math.max(maxLocal,Math.abs(out1+out2-in1-in2));
    p[h]+=J*out1;Ein[h]+=J*(in1*(e1+m1)+in2*(e2+m2));Eout[h]+=J*(out1*(e1+m1)+out2*(e2+m2));Pin[h]+=J*(in1*(e1+p1)+in2*(-e2+p2));Pout[h]+=J*(out1*(e1+p1)+out2*(-e2+p2));
    mechanical[h]+=J*((out1-in1)*m1+(out2-in2)*m2);photon[h]+=J*((out1-in1)*e1+(out2-in2)*e2);
   }
  }
 }
 let normError=Math.max(Math.abs(A-1),Math.abs(B-1)),ledger=Math.max(...Ein.map((x,i)=>Math.abs(x-Eout[i])),...Pin.map((x,i)=>Math.abs(x-Pout[i])),...mechanical.map((x,i)=>Math.abs(x+photon[i])));
 assert(normError<.002&&ledger<1e-11&&maxKin<1e-12&&maxLocal<1e-10,"conservation "+name+" "+normError);
 assert(Math.abs(p[0]-p[2]-weighted)<1e-11&&Math.abs(p[1]-(p[0]+p[2])/2)<1e-11&&C<=Math.sqrt(A*B)+1e-12,"phase ledger");
 if(R<=Math.asinh(x0*Math.exp(-L)/2))assert(C===0&&coincident===0,"support obstruction");
 return {name,N,R,L,x0,kind,T0,A,B,C,weighted,p,mechanical,photon,coincident,normError,ledger,maxLocal,maxKin};
}
let rows=[];for(let c of cases){let a=integrate(c,240),b=integrate(c,480);assert(Math.abs(a.C-b.C)<.001&&Math.abs(a.weighted-b.weighted)<.001,"refine "+c[0]);rows.push({coarse:a,fine:b});}
assert(rows[2].fine.C>.01&&rows[0].fine.C===0,"contrast");
return {rows,maxNorm:Math.max(...rows.flatMap(x=>[x.coarse.normError,x.fine.normError])),maxLedger:Math.max(...rows.flatMap(x=>[x.coarse.ledger,x.fine.ledger])),maxKinematic:Math.max(...rows.map(x=>x.fine.maxKin)),maxLocal:Math.max(...rows.map(x=>x.fine.maxLocal)),maxRefine:Math.max(...rows.map(x=>Math.abs(x.coarse.C-x.fine.C)))};
}
function threshold(){
const R0=Math.asinh(.8*Math.exp(-.2)/2), L=.2, x0=.8;
const results=[];
for(const a of [1,2])for(const b of [1,2]){
 const shape=(z,k)=>Math.abs(z)>=1?0:((1-z)*(1+z))**k;
 const norm=k=>{let s=0;for(let i=0;i<4096;i++)s+=shape(-1+(i+.5)/2048,k)**2/2048;return s};
 let nf=norm(a),ng=norm(b),pred=2*a+2*b+2,rows=[];
 for(const delta of [.02,.01,.005,.0025,.00125])for(const N of [120,240]){
  let R=R0+delta,C=0;
  for(let i=0;i<N;i++){let eta=R0+(i+.5)*delta/N,t=Math.log(2*Math.sinh(eta)/x0),w=Math.min(R-eta,t+L,L-t);if(w<=0)continue;
   for(let j=0;j<N;j++){let Y=-w+(j+.5)*2*w/N;
    C+=(1+1/Math.tanh(eta))*delta/N*2*w/N*shape((Y-eta)/R,a)*shape((Y+eta)/R,a)*shape((t+Y)/L,b)*shape((t-Y)/L,b)/(R*L*nf*ng);
   }
  }
  rows.push({delta,N,C,scaled:C/delta**pred});
 }
 const v=rows.filter(x=>x.N===240),observed=Math.log(v[3].C/v[4].C)/Math.log(2),refine=Math.max(...rows.filter(x=>x.N===120).map((x,i)=>Math.abs(x.C/v[i].C-1)));
 if(Math.abs(observed-pred)>.1||refine>.002)throw Error(JSON.stringify({a,b,observed,refine}));
 results.push({a,b,pred,observed,refine,rows:v});
}
return results;
}
console.log(JSON.stringify({scattering:run(),threshold:threshold()},null,2));
~~~

## Physical discriminator and limitations

Prepare asymptotic incident single-photon superpositions with opposite directions, calibrated mirror momentum wavepacket, and matching photon log-band support. Vary the mirror rapidity width while independently controlling spectral-edge profiles and measuring direction counts at two phases, plus recoil momentum/energy and photon energy. Compare mixed phase, symmetric/asymmetric wavepackets, broadened tails and independent mixing calibration. For narrow compact support below R0, zero integrated direction contrast despite nonzero preparation coherence. Above it, predicted edge-dependent onset power. Exact compact momentum support means spatial tails; incoming asymptotic channels require proper preparation, not instantaneous localized pulses. Relativistic mirror packets with photon energies comparable to mirror rest energy are idealized and may be impractical; nonrelativistic narrow-band limit offers a kinematic approximation, but local microscopic scattering, extra channels, losses and localization require separate validation. No laboratory data, no independent audit, no claim of novelty beyond this project's construction. No independently generated prime spectrum or RH-specific law.

Manager handoff: PSI48 stochastic power exponents now supplemented by exact coherent recoil overlap threshold. Conservation alone permits complete phase invisibility or a preparation-controlled onset with powers 6,8,10. This is a conditional two-body result, not a global no-go. Do not treat it as a new fundamental law. No competing queue edits. RESUME HERE: seek a physically specified local interaction that determines its own S(eta) and tests whether dynamically generated mirror correlations change this product-input threshold; avoid additional ad hoc mixing sweeps. No schedule changes.
