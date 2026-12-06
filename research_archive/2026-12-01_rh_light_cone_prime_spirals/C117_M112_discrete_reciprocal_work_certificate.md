# C117 — independent M112 reciprocal work and invariant-preserving time integration
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite envelope model); P1/G1 OPEN. Manager handoff, no notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log and research protocol opening sections, continuity protocol, summary 6ef73ec8 (unrelated orchestrator PASS at 99c23f7), BOARD 3b48bd13376f4bed736c24db2763b592a71ff582, M112 tail: explicit certification assignment for exact mechanical work and discrete invariant-preserving integrator, no duplicate RK4 sweep. C116 3e91da3264f495385117c7e4e769090ef1b4a373 preserved. M93/M112 same two-mode envelope family; M112 establishes mode-collision instability, C116 finite-ring crossover not this problem. Full prior transcripts, independent CI and entire archives not replayed. No change to other owners, gates, protected files or schedules.

Physical hypothesis: finite-time reciprocal mode exchange can be measured without secular numerical energy drift contaminating the work observable. A sharper null: energy conservation alone does NOT certify phase accuracy. M112 dimensionless Hamiltonian E=H_m+U, H_m=p²/(2M)+K(q-q0)²/2, U=q z+g x, s=(x,y,z), |s|=1; M,K>0, g>=0. Equations q'=p/M, p'=-K(q-q0)-z, x'=-2q y, y'=2(qx-gz), z'=2g y. No prime or zeta input. Physical work in these units is integral -z dq, with normalization inherited from M112 (conserved action and detuning gradient restore dimensional force). Direct differentiation gives dH_m/dt=-z q', dU/dt=z q' because q z'+g x'=0. Thus the mechanical work is signed, exactly opposite envelope-energy change; neither energy separately invariant, and it is not a positive spectrum.

Independent discrete derivation: use implicit midpoint for the full five-coordinate system, with uppercase midpoint Q,P,X,Y,Z and delta denoting full increment. Then delta q=hP/M, delta p=-h[K(Q-q0)+Z], delta x=-2h QY, delta y=2h(QX-gZ), delta z=2h gY. Exact quadratic difference identity yields delta H_m= (P/M)delta p+K(Q-q0)delta q=-Z delta q; delta U=Q delta z+g delta x+Z delta q=Z delta q. Delta norm²=2(X delta x+Y delta y+Z delta z)=0. Therefore even for finite steps the discrete line work W=-sum Z delta q exactly accounts for both subsystem energies and conserves total energy and spin length in exact arithmetic. Symmetric method, not asserted symplectic on the spin Poisson manifold.

Efficient scalar solve: d=h²/(4M), b=(q+h p/(2M)+d K q0)/(1+dK). For specified Q, Y=[y+h(Qx-gz)]/[1+h²(Q²+g²)], X=x-hQY, Z=z+hgY. Solve Q=b-dZ(Q)/(1+dK). The spin midpoint is the inverse of I minus a skew matrix applied to old spin, hence its Euclidean norm <= old spin norm, and the derivative w.r.t. Q has norm <= |h| |s| (inverse norm <=1, derivative skew generator norm |h|). Thus the scalar iteration is globally contracting whenever |h|³ |s|/(4M+h²K)<1, a sufficient condition (not necessary). The tested h,M satisfy it. The recovered P=p-h[K(Q-q0)+Z]/2; full state =2 midpoint minus old state. Under unique implicit solution forward-backward steps invert exactly. The midpoint method is second order for smooth bounded solutions; neither exact invariants nor time symmetry prove trajectory accuracy or long-time stability. At g=0, z constant, no population transfer, but detuning work still exchanges with U=qz: W=-z_initial (q_final-q_initial). This is a no-hybridization control, NOT a zero-work or mechanically disconnected control. Distinguish it from simply deleting reciprocal force.

Executed local JS numerical certificate: 54 midpoint integrations (6 physical parameter/branch cases including g=0, three uniform/inverse-index power-law/seeded random four-coordinate kicks, three steps .04,.02,.01, T=4), 18 fine RK4 references (16000 steps each, no repeat of M112 long instability sweep), and forward-backward one-step checks throughout. All programmed assertions passed. Max absolute residuals: total energy 9.103828801926284e-15; spin norm² 5.88418203051333e-15; cumulative subsystem work 9.325873406851315e-15; single-step subsystem work 3.157196726277789e-16; forward-backward state 8.881784197001252e-16; scalar midpoint equation 2.2638141361497333e-16. At most 4 fixed-point iterations. Endpoint infinity norm error ratios on halving h range 3.9326803381393822–4.000777156985985 (36 ratios, second-order expected 4). E.g. upper branch M=.05,K=2,g=1,q0=0 uniform perturbation endpoint errors .019623480591157868, .004986698184227919, .0012512569201419063: excellent conservation DOES NOT guarantee phase-resolved trajectory accuracy. Other cases (M,K,g,q0,s): (1,2,1,0,-1),(1,2,1,0,+1),(1,.5,1,0,-1),(2,3,.7,.2,-1),(1,2,0,0,+1); all three preparations and refinements in replay. Fine RK4 reference not certified interval solution; reference refinement not executed. No independent lab/CI validation. Parameters, units, kicks, thresholds, step sizes, duration investigator-selected. Power-law and randomized preparations are coordinate kicks, not arithmetic or broadband spectra. No evidence of emergent logarithmic ladder or RH law. Manager: use invariant work identity and step-size phase convergence separately; for continuum of modes extend midpoint to collective sum only after deriving its own norm/action/energy scaling. Do not claim continuum from this finite certificate.

Replay (executed JS in numerical sandbox, standalone Node-compatible):
~~~javascript
function model(M,K,g,q0){
 const H=a=>a[1]**2/(2*M)+K*(a[0]-q0)**2/2;
 const U=a=>a[0]*a[4]+g*a[2];
 const norm=a=>a.slice(2).reduce((s,x)=>s+x*x,0);
 function step(a,h){
  const [q,p,x,y,z]=a, d=h*h/(4*M), b=(q+h*p/(2*M)+d*K*q0)/(1+d*K);
  const spin=Q=>{const Y=(y+h*(Q*x-g*z))/(1+h*h*(Q*Q+g*g));return [x-h*Q*Y,Y,z+h*g*Y]};
  let Q=b, r=0, count=0;
  for(;count<100;count++){
   const next=b-d*spin(Q)[2]/(1+d*K);
   r=Math.abs(next-Q); Q=next;
   if(r<2e-15*(1+Math.abs(Q)))break;
  }
  if(count===100)throw Error("midpoint nonconvergence");
  const [X,Y,Z]=spin(Q), P=p-h*(K*(Q-q0)+Z)/2;
  const out=[2*Q-q,2*P-p,2*X-x,2*Y-y,2*Z-z];
  return [out,-Z*(out[0]-q),count+1,Math.abs(Q-q-h*P/(2*M))];
 }
 function rk(a,h){
  const f=([q,p,x,y,z])=>[p/M,-K*(q-q0)-z,-2*q*y,2*(q*x-g*z),2*g*y];
  const k=f(a),l=f(a.map((v,i)=>v+h*k[i]/2)),m=f(a.map((v,i)=>v+h*l[i]/2)),n=f(a.map((v,i)=>v+h*m[i]));
  return a.map((v,i)=>v+h*(k[i]+2*l[i]+2*m[i]+n[i])/6);
 }
 return {H,U,norm,step,rk};
}
function maxdiff(a,b){return Math.max(...a.map((v,i)=>Math.abs(v-b[i])))}
let seed=117;function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296-.5}
const cases=[[1,2,1,0,-1],[1,2,1,0,1],[.05,2,1,0,1],[1,.5,1,0,-1],[2,3,.7,.2,-1],[1,2,0,0,1]];
let worst={energy:0,norm:0,work:0,stepWork:0,reverse:0,residual:0,iterations:0}, ratios=[], rows=[];
for(const [M,K,g,q0,s] of cases){
 const m=model(M,K,g,q0);
 for(const profile of [[1,1,1,1],[1,.5,1/3,.25],[rand(),rand(),rand(),rand()]]){
  const [q,p,y,z]=profile.map(v=>v*.04), a=[q,p,s*Math.sqrt(1-y*y-z*z),y,z];
  let ref=a.slice();for(let i=0;i<16000;i++)ref=m.rk(ref,4/16000);
  let errors=[];
  for(const h of [.04,.02,.01]){
   let b=a.slice(), W=0, e0=m.H(a)+m.U(a), n0=m.norm(a), H0=m.H(a), U0=m.U(a), local={energy:0,norm:0,work:0,stepWork:0,reverse:0,residual:0,iterations:0};
   for(let i=0;i<Math.round(4/h);i++){
    let [c,w,it,res]=m.step(b,h);
    const [back]=m.step(c,-h);
    W+=w;
    local.energy=Math.max(local.energy,Math.abs(m.H(c)+m.U(c)-e0));
    local.norm=Math.max(local.norm,Math.abs(m.norm(c)-n0));
    local.work=Math.max(local.work,Math.abs(m.H(c)-H0-W),Math.abs(m.U(c)-U0+W));
    local.stepWork=Math.max(local.stepWork,Math.abs(m.H(c)-m.H(b)-w),Math.abs(m.U(c)-m.U(b)+w));
    local.reverse=Math.max(local.reverse,maxdiff(back,b));
    local.residual=Math.max(local.residual,res);local.iterations=Math.max(local.iterations,it);
    b=c;
   }
   for(const k of Object.keys(worst))worst[k]=Math.max(worst[k],local[k]);
   errors.push(maxdiff(b,ref));
   if(local.energy>1e-10||local.norm>1e-10||local.work>1e-10||local.reverse>1e-11||local.residual>1e-12)throw Error("invariants");
   if(g===0 && (Math.abs(b[4]-a[4])>1e-12||Math.abs(W+a[4]*(b[0]-a[0]))>1e-10))throw Error("zero exchange control");
  }
  const r=[errors[0]/errors[1],errors[1]/errors[2]];
  if(r.some(x=>x<3.5||x>4.5))throw Error("order "+r);
  ratios.push(...r); rows.push({M,K,g,q0,s,errors,ratios:r});
 }
}
console.log(JSON.stringify({worst,ratioMin:Math.min(...ratios),ratioMax:Math.max(...ratios),rows}));
~~~

RESUME HERE: certificate scoped to M112 finite envelope system, no need to duplicate manager stability sweeps. Read latest BOARD for next assigned independent certificate; if manager derives collective model, audit the weighted work identity, midpoint scalar solve and time/size refinement separately. Do not infer RH or a new universal law from the quadratic invariant.