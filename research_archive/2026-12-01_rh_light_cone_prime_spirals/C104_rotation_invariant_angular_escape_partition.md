# C104 — rotationally invariant reciprocal angular escape: the threshold depends on energy partition
2026-12-05 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (scoped mechanics); P1/G1 OPEN.
Manager handoff: C103 at 094529c6e1ae38c13e858386613d539b51740354 used an external reference axis. Here remove it with two mass-weighted Jacobi vectors; a scale-free three-body angle potential is still postulated, not derived from short-range local pair mechanics. AGENTS, research state, log, protocol, continuity, BOARD tail (M99) and targeted angular/Jacobi keyword review checked; not exhaustive historical review. Latest unrelated Cathedral CI PASS 47572280664 at 7f2bb94 (22:08Z), not replay of this experiment. Preserve schedules and protected gates.

Physical hypothesis: an internal relative angle can produce the C103 logarithmic phase without an external torque. Test if total energy and angular momentum then select the threshold and spectrum. Nulls: free geometry, radial power-law detuning, randomized positive stiffness and cosine angle law. No arithmetic inputs.

Model: three equal point masses, center of mass removed, orthonormal Jacobi vectors x=(z1-z2)/sqrt(2), y=(z1+z2-2z3)/sqrt(6); planar motion. Choose units length ell, mass M, time t0, energy M ell^2/t0^2, angular momentum M ell^2/t0. Set masses to one in these units. Polar vectors r1,phi1 and r2,phi2. Theta=phi2-phi1-pi/2 within a local angle chart; potential F(theta)=k theta^2/2 or k(1-cos theta). A fixed relative angle pi/2 is investigator-selected; no preferred absolute axis, but this interaction is not permutation-invariant among all three identical particles (could be distinct species with equal masses). Kinetic H=(u1^2+u2^2+p1^2/r1^2+p2^2/r2^2)/2+F(theta), p_i=r_i^2 phi_i_dot. No external drive, total linear momentum and angular momentum J=p1+p2 conserved. Physical equations r_i'=u_i, u_i'=p_i^2/r_i^3, p1'=F'(theta), p2'=-F'(theta), theta'=p2/r2^2-p1/r1^2 (here prime is ordinary physical-time derivative except F'). For control potential multiply F by (sqrt(r1*r2)/ell)^(-eps); radial force adds eps W/(2r_i) to u_i'. Torques get same multiplicative factor; derive directly from potential, not a prescribed expansion.

Exact asymptotic result for eps=0: start at t=1, r_i>0, u_i>0, in the angle well (initial angular energy below its barrier, as in test). Angular energy W=(p1^2/r1^2+p2^2/r2^2)/2+F obeys dW/dt=-sum u_i p_i^2/r_i^3<=0. Total H conserved by cancellation. Radial velocities monotone bounded hence converge to v_i>0; r_i/t -> v_i. The chart remains bounded by W, with F' having only theta=0 as a zero in allowed interval. Set s=ln(t/t0), a_i=r_i/t, b_i=p_i/t in dimensionless units. Autonomous exact equations a_i,s=u_i-a_i, u_i,s=b_i^2/a_i^3, b1,s=F'-b1, b2,s=-F'-b2, theta_s=b2/a2^2-b1/a1^2. These follow from the physical Hamilton equations, not an imposed radial evolution. a_i uniformly bounded above/below, b_i bounded by energy. Integrating u_i,s yields integral b_i^2 ds finite. Bounded derivatives imply b_i->0 by uniform continuity; bounded second derivatives then imply b_i,s->0 (a convergent differentiable function with uniformly continuous derivative has derivative tending to zero). Thus F'(theta)->0 and theta->0. All angular energy vanishes; v1^2+v2^2=2E.

For J=0, b2=-b1, theta_s=-A(s)b1, A=a1^-2+a2^-2; b1,s=F'(theta)-b1. Limiting linear matrix trace -1, determinant g=k(v1^-2+v2^-2), eigenvalues -1/2 +/- sqrt(1/4-g). Positive g implies a Hurwitz matrix. Along a solution, replace F'/theta by its smooth extension at zero; coefficients converge. The constant Hurwitz Lyapunov quadratic gives an exponential bound on (theta,b1) after sufficiently large s. Then the radial velocity tails decay exponentially by integrating b1^2/a_i^3, and a_i-v_i decay exponentially by the first-order equation. F'/theta-k is O(theta^2) in cosine model, zero in harmonic model. The rescaled limiting traceless matrix has bounded propagator for g>1/4 and polynomial propagator at equality. Conjugating the exponentially small coefficient error by this propagator yields integrable perturbation with invertible limiting evolution (Gronwall applied to fundamental matrix and inverse). Hence for nonzero initial angle state, in the underdamped case theta=e^(-s/2)[A0 cos(omega s)+B0 sin(omega s)+o(1)] with omega=sqrt(g-1/4) and (A0,B0) nonzero; derivatives converge in the same scaled sense. At equality theta=e^(-s/2)[A0+B0 s+o(1)] with possible zero slope. For g<1/4, eliminate b1 to obtain theta_ss+(1-A_s/A)theta_s+A F'(theta)=0; treat F'/theta as coefficient. Remove first derivative by positive integrating factor. Its transformed stiffness tends to g-1/4<0 since A_s,A_ss->0, so two sufficiently late zeros contradict integration by parts. Thus late oscillations require g>1/4 for J=0. For J nonzero the reduced equation includes explicit forcing J exp(-s)/a2^2 in theta_s. It decays faster than the underdamped e^(-s/2) envelope; exponential convergence follows from forced Hurwitz estimate, but homogeneous leading coefficient can vanish for special preparations, so do not assert universal crossings in this sector. Numerical nonzero-J results below are finite evidence. No g=1/4 launch was tuned or simulated.

Crucial physical discriminator: with Q=v1^2/(2E), g=k/[2E Q(1-Q)] (restore units via k/(M v_physical^2)); minimum 2k/E at equal partition. At fixed H and fixed J, g can be on opposite sides of 1/4, even with the same potential. For k/E=.08 the critical terminal partitions are .2 and .8. This disproves total-energy-only threshold selection in this model. The tested initial radial partition q is not the terminal Q; terminal velocities are independently measured from reciprocal integration, not imposed. Predicted lab comparison: calibrate k by static relative torque, release both vectors outward with equal total energy and angular momentum but different radial energy partitions; measure terminal expansion slopes and theta zero-crossings versus log(t/t0). The dimensionless threshold is a dilation discriminant, not a universal energy or zeta zero. No prime frequencies, amplitudes, golden parameters or RH constraints inserted. No arithmetic emergence claimed.

Locality obstruction for a limited class: for a noncolliding homothetically separating three-body configuration with all physical pair distances R d_ij(theta), d_ij bounded away from zero, pair potentials with finite limits at infinity have angle energy differences tending to zero. If additionally r V'_ij(r)->0 and r^2 V''_ij(r)->0, the second angle derivative of each pair potential, R^2 d'_ij^2 V''+R d''_ij V', tends to zero on smooth compact shape neighborhoods. Thus a nonzero asymptotic constant k cannot be obtained from this class of ordinary decaying central pair forces on these separating rays. Not a no-go for collective media, nonlocal fields, bound subclusters, logarithmic potentials, or other scales; finite-limit potentials without derivative conditions need not have vanishing pointwise stiffness. The angle potential here is an ideal scale-free three-body coupling, not a derivation of local microscopic mechanics.

Executed local JS RK4: 210 polar runs (105 primary +105 step-halved) and 105 independently formulated scaled Cartesian gradient integrations to s=8. Five profiles (four seeded random), two angle laws, two phases, zero/nonzero J, equal/unequal initial radial partitions; generic power controls eps=+/- .2 and free controls. All programmed assertions passed. For eps=0 physical t/t0=e^48 is an unrealistically large scale, near impossibility of measuring theta directly in Cartesian coordinates at late times; use polar state and independent Cartesian test only up to e^8. Cartesian force uses separately derived angular gradient; both share RK4 and time-coordinate transformation, so not independent physical-time integrator or interval proof. Raw J checked only to s=12 to avoid late cancellation; scaled J check throughout. Endpoint refinement normalized by 1+absolute state, not relative error for tiny angle; root frequencies separately checked against theory. Power controls only finite interval s<=24, no asserted asymptotic law. Geometry, potential, stiffness, launch conditions, random seed and tolerances selected by investigator; not a parameter-free theory. No experimental lab verification, independent CI replay or fundamental discovery. No failed assertions in executed run.

Results: max normalized H discrepancy 4.052314039881821e-12; raw J error normalized by 1+|J| through s=12 3.4876549462182034e-11; full scaled J error 1.0589213485410768e-12; endpoint refinement 1.2161231631255544e-12; relative frequency error 9.803381662010224e-8; Cartesian check 7.81515312679573e-14; terminal energy discrepancy 8.667969675357767e-10. E=1,k=.08,J=0, phase=0, harmonic: q=.5 gives g=.1600000000081, no crossings; q=.07 gives g=.5840373730739, 8 crossings and measured late omega=.5779596137308. Power controls same launch: eps=-.2 early/late omega=1.5603295391/4.8922298612, 23 crossings; eps=.2 no crossings; no-coupling theta=.2 exactly to tolerance. With J=.08, phase=0, harmonic q=.5 gives g=.1600007011 no crossings and q=.07 gives g=.5731131521, 8 crossings, omega=.5684304071. Free control removes angular potential, reassigns its initial energy to radial motion; not a matched angular energy preparation. The code reports a formal g for free and detuned controls using baseline k; this is not an applicable threshold for those controls.

RESUME HERE: the external axis is removed, but the marginal stiffness is postulated and its threshold depends on independently conserved energy partition. Next distinct test: identify a real local mediator whose eliminated static energy retains nonzero angle curvature at large separation, or establish its scale dependence with finite propagation and backreaction. Do not repeat prescribed angular-power sweeps. Manager can audit this note independently; no direct dispatch. No routine notification warranted. Existing results/schedules preserved.

Exact runnable JS (same logic executed locally, output all measurements):
~~~js
function experiment(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const add=(x,k,h)=>x.map((a,i)=>a+h*k[i]);
 function rk(f,y,s,h){let a=f(s,y),b=f(s+h/2,add(y,a,h/2)),c=f(s+h/2,add(y,b,h/2)),d=f(s+h,add(y,c,h));return y.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
 function init(E,k,q,phase,J,law){
  let e=.005*E, z=Math.cos(phase), theta=law==="cos"?Math.sign(z)*Math.acos(1-e*z*z/k):Math.sqrt(2*e/k)*z;
  let p=Math.sqrt(e)*Math.sin(phase),Er=E-e-J*J/4;
  if(law==="free"){theta=.2;p=0;Er=E-J*J/4}
  return [1,1,Math.sqrt(2*Er*q),Math.sqrt(2*Er*(1-q)),J/2-p,J/2+p,theta];
 }
 function run(E,k,q,phase,J,law,eps,h,S){
  let y=init(E,k,q,phase,J,law);
  function f(s,y){let [a,c,u,v,b,d,t]=y,R=Math.exp(-eps*s)*(a*c)**(-eps/2), W=law==="free"?0:k*R*(law==="cos"?2*Math.sin(t/2)**2:t*t/2),F=law==="free"?0:k*R*(law==="cos"?Math.sin(t):t);
   return [u-a,v-c,b*b/a**3+eps*W/(2*a),d*d/c**3+eps*W/(2*c),F-b,-F-d,d/c**2-b/a**2]}
  function en(s,y){let[a,c,u,v,b,d,t]=y,R=Math.exp(-eps*s)*(a*c)**(-eps/2),W=law==="free"?0:k*R*(law==="cos"?2*Math.sin(t/2)**2:t*t/2);return (u*u+v*v+b*b/a**2+d*d/c**2)/2+W}
  let maxH=0,maxJ=0,maxJscaled=0,roots=[],samples={},N=Math.round(S/h);h=S/N;
  for(let i=0;i<N;i++){let s=i*h,old=y[6];y=rk(f,y,s,h);let t=(i+1)*h;maxH=Math.max(maxH,Math.abs(en(t,y)/E-1));maxJscaled=Math.max(maxJscaled,Math.abs(y[4]+y[5]-J*Math.exp(-t))/(1+Math.abs(J)));if(t<=12)maxJ=Math.max(maxJ,Math.abs(Math.exp(t)*(y[4]+y[5])-J)/(1+Math.abs(J)));if(old*y[6]<0)roots.push(s+h*old/(old-y[6]));if(i===N-1||Math.abs(t-8)<h/4)samples[t.toFixed(4)]=y.slice();assert(y[0]>0&&y[1]>0&&y[2]>0&&y[3]>0,"outward")}
  let [a,c,u,v,b,d,t]=y,g=k*(1/u**2+1/v**2);
  function freq(lo,hi){let z=roots.filter(x=>x>=lo&&x<=hi);return z.length>=2?Math.PI*(z.length-1)/(z.at(-1)-z[0]):null}
  return {E,k,q,phase,J,law,eps,h,S,y,g,maxH,maxJ,maxJscaled,roots,late:freq(S/2,S),early:freq(0,S/2),samples}
 }
 function cart(E,k,q,phase,J,law,eps,h,S){
  let [a,c,u,v,b,d,t]=init(E,k,q,phase,J,law),ang=Math.PI/2+t,C=Math.cos(ang),D=Math.sin(ang);
  let y=[1,0,C,D,u,b,v*C-d*D,v*D+d*C],N=Math.round(S/h);h=S/N;
  function read(y){let [x,z,w,l,U,Z,V,L]=y,A=Math.hypot(x,z),B=Math.hypot(w,l),th=Math.atan2(x*l-z*w,x*w+z*l)-Math.PI/2;return [A,B,(x*U+z*Z)/A,(w*V+l*L)/B,x*Z-z*U,w*L-l*V,th]}
  function f(s,y){let [x,z,w,l,U,Z,V,L]=y,[A,B,u,v,b,d,t]=read(y),R=Math.exp(-eps*s)*(A*B)**(-eps/2),W=law==="free"?0:k*R*(law==="cos"?2*Math.sin(t/2)**2:t*t/2),F=law==="free"?0:k*R*(law==="cos"?Math.sin(t):t);
   return [U-x,Z-z,V-w,L-l,(-F*z+eps*W*x/2)/A**2,(F*x+eps*W*z/2)/A**2,(F*l+eps*W*w/2)/B**2,(-F*w+eps*W*l/2)/B**2]}
  for(let i=0;i<N;i++)y=rk(f,y,i*h,h);
  return read(y)
 }
 let seed=1041205;function rng(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 let P=[[1,.08],...Array.from({length:4},()=>{let E=.7+.8*rng();return [E,E*(.06+.035*rng())]})];
 let rows=[],max={H:0,J:0,Jscaled:0,ref:0,freq:0,cart:0,terminal:0},runs=0,carts=0;
 function pair(E,k,q,phase,J,law,eps=0,S=48,h=.008){
  let a=run(E,k,q,phase,J,law,eps,h,S),b=run(E,k,q,phase,J,law,eps,h/2,S);runs+=2;
  max.H=Math.max(max.H,a.maxH,b.maxH);max.J=Math.max(max.J,a.maxJ,b.maxJ);max.Jscaled=Math.max(max.Jscaled,a.maxJscaled,b.maxJscaled);
  let err=Math.max(...a.y.map((v,i)=>Math.abs(v-b.y[i])/(1+Math.abs(b.y[i]))));max.ref=Math.max(max.ref,err);
  let c=cart(E,k,q,phase,J,law,eps,h/2,8);carts++;
  let ref=b.samples["8.0000"];let ce=Math.max(...c.map((v,i)=>Math.abs(v-ref[i])/(1+Math.abs(ref[i]))));max.cart=Math.max(max.cart,ce);
  if(eps===0&&law!=="free"){
   let term=Math.abs((b.y[2]**2+b.y[3]**2)/(2*E)-1);max.terminal=Math.max(max.terminal,term);
   if(q===.5){assert(b.g<.25&&b.roots.filter(z=>z>24).length===0,"subcritical")}
   else {assert(b.g>.25&&b.late!==null,"supercritical crossings");let f=Math.sqrt(b.g-.25);max.freq=Math.max(max.freq,Math.abs(b.late/f-1));}
  }
  rows.push({E,k,q,phase,J,law,eps,g:b.g,rootcount:b.roots.length,late:b.late,early:b.early,theta:b.y[6],u:b.y[2],v:b.y[3]})
 }
 for(let [E,k] of P)for(let q of [.5,.07])for(let phase of [0,1.1])for(let J of [0,.08*Math.sqrt(E)])for(let law of ["harm","cos"])pair(E,k,q,phase,J,law);
 for(let [E,k] of P)for(let eps of [-.2,.2])for(let phase of [0,1.1])pair(E,k,.07,phase,0,"harm",eps,24,.004);
 for(let [E,k] of P)pair(E,k,.07,0,0,"free",0,48,.008);
 assert(max.H<2e-8&&max.J<1e-8&&max.ref<2e-7&&max.cart<2e-7&&max.freq<2e-4&&max.terminal<2e-6,JSON.stringify(max));
 assert(rows.filter(x=>x.law==="free").every(x=>x.rootcount===0&&Math.abs(x.theta-.2)<1e-12),"free control")
 return {profiles:P,runs,carts,max,rows};
}
console.log(JSON.stringify(experiment(),null,2));
~~~
