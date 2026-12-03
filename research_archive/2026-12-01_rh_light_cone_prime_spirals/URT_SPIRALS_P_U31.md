# P-U31 — free translation of rotating dipoles through a reciprocal scalar wave (2026-12-03)

P1 OPEN; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite Hamiltonian and static-force derivation, not for spontaneous geometry. Manager handoff: M34 board blob 82f66b32495f7339a4de0eb28050b787182e84eb; U30 source commit 2b51d6ff6b4b12439ba197f0c3330946f5940795. U30 had fixed centers and strict non-darkness for harmonic two-point dipoles; U25/U27–29 prior context summarized in U30, not replayed. Root AGENTS, continuity/protocol, research state/log excerpts, CI summary d6a91a9, main URT_SPIRALS and board read. Directory showed U31 absent. Independent physics lane per user correction, not Cathedral gate work. No other owners' records changed; no comprehensive audit of prior archives.

## Hypothesis, assumptions and native conservation

Allow the two dipoles' centers to move under the same field that changes their internal phases/radii. Can interference select an intrinsic separation rather than responding to externally fixed geometry? Dimensionless units: wave speed and internal mass 1, center mass M, Gaussian source width w, field on a periodic square of length L. A finite half-plane set of nonzero Fourier vectors k=2pi(i,j)/L contains two real coordinates Qc,Qs per vector. This is a spatial Fourier wave discretization, not a strict finite-mode light cone. For each mode let c_k=sqrt(2g)/L exp(-w² k²/2), source S=c_k sum_a (k dot r_a)(cos(k dot R_a),sin(k dot R_a)). The interaction has dipole form; no prescribed phase, pitch, separation, zeta or golden inputs. The Hamiltonian is

H=sum_a [|P_Ra|²/(2M)+|p_ra|²/2-K_a/|r_a|^s+ (C_x r_ax²+C_y r_ay²)/2]+sum_k [|P_k|²/2+k²|Q_k|²/2-Q_k dot S_k], C_i=sum c_k² k_i²/k². K_a=v_a²/s so isolated initial unit-radius orbit has v_a. Square-mode set makes self tensor diagonal. Counterterm removes only static self shifts, not mutual force. Mechanical and field forces are negative gradients of H; each field mode is a propagating-wave oscillator of frequency |k|. Generalized coupling c_k times |k|^((power-3)/2) is a phenomenological control, not the same local scalar field. Independent-bath control deletes cross coupling without deleting each self interaction. Periodic translation R_a -> R_a+b, Q_k and P_k rotated by k dot b, leaves H invariant. Noether conserved momentum is P_total=sum_a P_Ra + sum_k k(Qc Ps-Qs Pc). Time independence gives energy conservation. Neither angular momentum nor Lorentz covariance is claimed in this finite periodic geometry. Initial field Q=S/k², P=0 (quasistatic preparation, not empty incoming radiation); initial centers at +/-d/2 and at rest unless perturbation selected. Internal oscillation is Newtonian and nonrelativistic, Gaussian core is noncompact. t=30 and L=72/90 reduce but do not rigorously exclude periodic image effects. No radiation reaction inserted by hand. Velocity Verlet applied to full Hamiltonian; finite-time trajectory, not an asymptotic proof.

## Independent physical prediction / static control

For two equal circular dipoles of fixed radius r and phase offset alpha, eliminating the static field gives cross energy -sum_k c_k² (k dot r1)(k dot r2) cos(k dot d)/k². Uniform averaging over one rotation gives -r² cos(alpha)/2 times sum_k c_k² cos(k dot d). On the infinite plane half-mode continuum, Gaussian Fourier transform gives V_cross=-g r² cos(alpha)/(8pi w²) exp(-d²/(4w²)). Therefore F_on_second=-g r² cos(alpha) d/(16pi w^4) exp(-d²/(4w²)) along separation; in phase attracts, anti-phase repels in this strictly quasistatic circular average. At phase pi/2 this average is zero, not necessarily instantaneous equilibrium. No nonzero stationary separation for cos(alpha)!=0 in this limit. This is a scoped exact obstruction to static golden separation, NOT to retardation-induced binding. Prediction: independently calibrate w, g, r, M and d, quasistatically rotate locked dipoles slowly enough, measure averaged force versus d/w and phase; compare to independent-bath control. At finite frequency measure force and phase jointly, not assume static averaging holds. This is a candidate tabletop analogue, not evidence of nature's arithmetic.

## Executed finite experiments

JavaScript (local tool runtime), 20 trajectory cases with seeded material and phase controls, timestep and box refinement, independent baths, zero coupling, initial approach velocity, detuning and spectral-power controls. All returned with per-run conservation assertions satisfied. Maximum normalized energy deviation 0.0001831221227641122; maximum normalized total momentum deviation 2.824490219771233e-16. Static circular-averaged finite Fourier force versus continuum formula max absolute difference 4.314809590791443e-9 across ordinary shared-bath controls (numerical finite-mode approximation). The field was not explicitly separated into outgoing/incoming flux. Tail radial velocity is a finite-window diagnostic, not an equilibrium certificate. Full output below includes any early stop; no claim of convergence merely from small displacement. No self-generated arithmetic frequencies, no RH/golden spiral superposition tested because neither emerges in this model, no empirical discovery. Compare sensitivity of distance and drift to independent choices instead of fitting a golden target. Significance: extension of generic dipole/wave binding physics, independent audit pending. No discovery notification. No CI registration for separate RH markdown experiment; previous CI summary pertains to Cathedral only. All numerical parameter choices and stopping rules below were investigator decisions.

### Executable reproduction (Node.js, no dependencies)

~~~javascript
function experiment(){
 const PI=Math.PI, tau=2*PI;
 function run(o={}){
  let {d=4,phase=0,g=.2,v=.4,w=.8,M=2,L=72,dt=.05,T=30,power=3,independent=false,det=0,pert=0,s=1}=o;
  const ks=[],cut=3.8/w,nmax=Math.ceil(cut*L/tau);
  let Cx=0,Cy=0;
  for(let i=-nmax;i<=nmax;i++)for(let j=-nmax;j<=nmax;j++){
   if(i<0||(i===0&&j<=0))continue;
   const x=tau*i/L,y=tau*j/L,k2=x*x+y*y;if(k2>cut*cut)continue;
   const c=Math.sqrt(2*g)/L*Math.exp(-w*w*k2/2)*Math.pow(k2,(power-3)/4);
   Cx+=c*c*x*x/k2;Cy+=c*c*y*y/k2;
   ks.push([x,y,k2,c,independent?0:2]);if(independent)ks.push([x,y,k2,c,1]);
  }
  // z=(R1,R2,r1,r2), p are canonical momenta
  const z=new Float64Array([-d/2,0,d/2,0,1,0,Math.cos(phase),Math.sin(phase)]);
  const p=new Float64Array([M*pert,0,-M*pert,0,0,v,-v*(1+det)*Math.sin(phase),v*(1+det)*Math.cos(phase)]);
  const n=ks.length,Q=new Float64Array(2*n),P=new Float64Array(2*n),F=new Float64Array(8),G=new Float64Array(2*n);
  const K=[v*v/s,v*v*(1+det)**2/s];const inv=[1/M,1/M,1/M,1/M,1,1,1,1];
  function evalState(init=false){
   F.fill(0);let E=0,px=p[0]+p[2],py=p[1]+p[3];
   for(let a=0;a<8;a++)E+=p[a]*p[a]*inv[a]/2;
   for(let a=0;a<2;a++){
    const j=4+2*a,x=z[j],y=z[j+1],r2=x*x+y*y;
    E+=-K[a]/Math.pow(r2,s/2)+.5*(Cx*x*x+Cy*y*y);
    const c=-s*K[a]/Math.pow(r2,(s+2)/2);F[j]=c*x-Cx*x;F[j+1]=c*y-Cy*y;
   }
   for(let l=0;l<n;l++){
    const [kx,ky,k2,c,which]=ks[l],j=2*l;
    const a=kx*z[0]+ky*z[1],b=kx*z[2]+ky*z[3],ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b);
    const A=which===1?0:c*(kx*z[4]+ky*z[5]),B=which===0?0:c*(kx*z[6]+ky*z[7]);
    const sc=A*ca+B*cb,ss=A*sa+B*sb;
    if(init){Q[j]=sc/k2;Q[j+1]=ss/k2;}
    const qc=Q[j],qs=Q[j+1],pc=P[j],ps=P[j+1];
    G[j]=sc-k2*qc;G[j+1]=ss-k2*qs;
    const f1=A*(-qc*sa+qs*ca),f2=B*(-qc*sb+qs*cb);
    F[0]+=kx*f1;F[1]+=ky*f1;F[2]+=kx*f2;F[3]+=ky*f2;
    if(which!==1){const f=c*(qc*ca+qs*sa);F[4]+=kx*f;F[5]+=ky*f;}
    if(which!==0){const f=c*(qc*cb+qs*sb);F[6]+=kx*f;F[7]+=ky*f;}
    E+=.5*(pc*pc+ps*ps+k2*(qc*qc+qs*qs))-qc*sc-qs*ss;
    const mom=qc*ps-qs*pc;px+=kx*mom;py+=ky*mom;
   }
   return [E,px,py];
  }
  const init=evalState(true),F0=F[2],scale=Math.max(v*v,Math.abs(init[0]),1e-8);
  let maxE=0,maxP=0,lo=d,hi=d,th=[0,0],phaseC=0,ns=0,dist=d,done=0,tailV=0,tailN=0,minR=1;
  for(let step=1;step<=Math.round(T/dt);step++){
   for(let a=0;a<8;a++)p[a]+=dt/2*F[a];
   for(let j=0;j<2*n;j++)P[j]+=dt/2*G[j];
   const old=z.slice();
   for(let a=0;a<8;a++)z[a]+=dt*inv[a]*p[a];
   for(let j=0;j<2*n;j++)Q[j]+=dt*P[j];
   evalState();
   for(let a=0;a<8;a++)p[a]+=dt/2*F[a];
   for(let j=0;j<2*n;j++)P[j]+=dt/2*G[j];
   for(let a=0;a<2;a++){let j=4+2*a;th[a]+=Math.atan2(old[j]*z[j+1]-old[j+1]*z[j],old[j]*z[j]+old[j+1]*z[j+1]);}
   let dx=z[2]-z[0],dy=z[3]-z[1];dist=Math.hypot(dx,dy);
   minR=Math.min(minR,Math.hypot(z[4],z[5]),Math.hypot(z[6],z[7]));lo=Math.min(lo,dist);hi=Math.max(hi,dist);
   if(step*dt>T/2){phaseC+=Math.cos(phase+th[1]-th[0]);ns++;}
   if(step*dt>.8*T){tailV+=(dx*(p[2]-p[0])+dy*(p[3]-p[1]))/(M*dist);tailN++;}
   if(step%10===0||step===Math.round(T/dt)){
    const a=evalState();maxE=Math.max(maxE,Math.abs(a[0]-init[0])/scale);maxP=Math.max(maxP,Math.hypot(a[1]-init[1],a[2]-init[2])/v);
   }
   done=step*dt;if(minR<.65||dist<.5)break;
  }
  // instantaneous frozen circular-source phase-averaged static cross force
  let stat=0;
  if(!independent)for(const [kx,ky,k2,c] of ks)stat-=.5*c*c*Math.cos(phase)*kx*Math.sin(kx*d);
  const exactStatic=-g*Math.cos(phase)*d/(16*PI*w**4)*Math.exp(-d*d/(4*w*w));
  if(!(maxE<.003&&maxP<.0003&&Number.isFinite(dist)))throw Error("conservation "+JSON.stringify({o,maxE,maxP,dist}));
  return {d,phase,g,v,w,M,L,dt,T,power,independent,det,pert,s,modes:n,done,minR,F0,stat,exactStatic,dist,lo,hi,delta:dist-d,phaseC:phaseC/Math.max(1,ns),tailV:tailV/Math.max(1,tailN),maxE,maxP};
 }
 const rows=[];
 for(const d of [2,5,9])for(const phase of [0,Math.PI])rows.push(run({d,phase}));
 for(const phase of [0,Math.PI])rows.push(run({d:5,phase,independent:true}));
 rows.push(run({d:5,g:0}),run({d:5,phase:Math.PI,dt:.025}),run({d:5,phase:Math.PI,L:90}),run({d:5,phase:Math.PI,power:2}),run({d:5,phase:Math.PI,power:4}),run({d:5,phase:Math.PI/2}),run({d:5,phase:Math.PI,det:.05}),run({d:5,phase:Math.PI,pert:.025}));
 let seed=73193;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;}
 for(let i=0;i<4;i++)rows.push(run({d:3+5*rand(),phase:tau*rand(),g:.08+.2*rand(),v:.32+.12*rand(),w:.7+.3*rand(),M:1+3*rand()}));
 const staticError=Math.max(...rows.filter(r=>r.power===3&&!r.independent).map(r=>Math.abs(r.stat-r.exactStatic)));
 return {rows,staticError,maxE:Math.max(...rows.map(r=>r.maxE)),maxP:Math.max(...rows.map(r=>r.maxP))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

### Actual returned numerical receipt

~~~json
{
  "rows": [
    {
      "d": 2,
      "phase": 0,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 12.15,
      "minR": 0.6486609302439874,
      "F0": -0.004461331206065153,
      "stat": -0.004072346828214716,
      "exactStatic": -0.004072349657403103,
      "dist": 1.6540668198033683,
      "lo": 1.6540668198033683,
      "hi": 2,
      "delta": -0.34593318019663166,
      "phaseC": 0,
      "tailV": 0,
      "maxE": 0.0001817656047339161,
      "maxP": 0
    },
    {
      "d": 2,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 30,
      "minR": 0.804872717560858,
      "F0": 0.004461331206065153,
      "stat": 0.004072346828214716,
      "exactStatic": 0.004072349657403103,
      "dist": 3.553594783471484,
      "lo": 2,
      "hi": 3.553594783471484,
      "delta": 1.553594783471484,
      "phaseC": -1,
      "tailV": 0.07844040614755922,
      "maxE": 0.00006023259924503324,
      "maxP": 1.6524506575135912e-16
    },
    {
      "d": 5,
      "phase": 0,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 21.700000000000003,
      "minR": 0.6493362414155166,
      "F0": 0.0005032860600466441,
      "stat": -0.000002791803710751516,
      "exactStatic": -0.0000027874889011607244,
      "dist": 5.063345230669692,
      "lo": 5,
      "hi": 5.063345230669692,
      "delta": 0.06334523066969222,
      "phaseC": 1,
      "tailV": 0,
      "maxE": 0.0001831221227641122,
      "maxP": 0
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 19.75,
      "minR": 0.6489547281180563,
      "F0": -0.0005032860600466441,
      "stat": 0.000002791803710751516,
      "exactStatic": 0.0000027874889011607244,
      "dist": 4.960603901539045,
      "lo": 4.960603901539045,
      "hi": 5,
      "delta": -0.03939609846095493,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.00017117555214052815,
      "maxP": 5.727643421327916e-18
    },
    {
      "d": 9,
      "phase": 0,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 25.85,
      "minR": 0.6495795033906349,
      "F0": 0.00008712222739021707,
      "stat": -1.8764261863895337e-9,
      "exactStatic": -1.585965954921162e-15,
      "dist": 9.068603494294086,
      "lo": 9,
      "hi": 9.068603494294086,
      "delta": 0.06860349429408608,
      "phaseC": 1,
      "tailV": 0.005046766107407609,
      "maxE": 0.00015599795396160213,
      "maxP": 0
    },
    {
      "d": 9,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 18.400000000000002,
      "minR": 0.6488445718259156,
      "F0": -0.00008712222739021696,
      "stat": 1.8764261863895337e-9,
      "exactStatic": 1.585965954921162e-15,
      "dist": 8.974828480240461,
      "lo": 8.974828480240461,
      "hi": 9,
      "delta": -0.025171519759538796,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.00014971500549360264,
      "maxP": 5.4582841235531035e-18
    },
    {
      "d": 5,
      "phase": 0,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": true,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 9312,
      "done": 20.6,
      "minR": 0.6492879004599116,
      "F0": 1.8762287066562313e-20,
      "stat": 0,
      "exactStatic": -0.0000027874889011607244,
      "dist": 5,
      "lo": 5,
      "hi": 5,
      "delta": 0,
      "phaseC": 1,
      "tailV": 0,
      "maxE": 0.0001706629618000709,
      "maxP": 0
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": true,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 9312,
      "done": 20.6,
      "minR": 0.6492879004599116,
      "F0": 3.5857779804057226e-21,
      "stat": 0,
      "exactStatic": 0.0000027874889011607244,
      "dist": 5,
      "lo": 5,
      "hi": 5,
      "delta": 0,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.0001706629617962545,
      "maxP": 7.00298229414972e-18
    },
    {
      "d": 5,
      "phase": 0,
      "g": 0,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 30,
      "minR": 1,
      "F0": 0,
      "stat": 0,
      "exactStatic": 0,
      "dist": 5,
      "lo": 5,
      "hi": 5,
      "delta": 0,
      "phaseC": 1,
      "tailV": 0,
      "maxE": 3.9969729782873824e-8,
      "maxP": 0
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.025,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 19.700000000000003,
      "minR": 0.6499169271157067,
      "F0": -0.0005032860600466441,
      "stat": 0.000002791803710751516,
      "exactStatic": 0.0000027874889011607244,
      "dist": 4.960852649118029,
      "lo": 4.960852649118029,
      "hi": 5,
      "delta": -0.0391473508819713,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.00004290425789661872,
      "maxP": 5.177892414727487e-18
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 90,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 7280,
      "done": 19.75,
      "minR": 0.6488950802035919,
      "F0": -0.0005033520905959268,
      "stat": 0.000002791580932035907,
      "exactStatic": 0.0000027874889011607244,
      "dist": 4.960581856759785,
      "lo": 4.960581856759785,
      "hi": 5,
      "delta": -0.039418143240214754,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.0001712995257820216,
      "maxP": 1.1759400448412336e-17
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 2,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 12.75,
      "minR": 0.6478830973616291,
      "F0": 0.0002339426360150018,
      "stat": 0.00069932135690742,
      "exactStatic": 0.0000027874889011607244,
      "dist": 5.0107237349887255,
      "lo": 5,
      "hi": 5.013369807772828,
      "delta": 0.010723734988725475,
      "phaseC": 0,
      "tailV": 0,
      "maxE": 0.00015102673666692883,
      "maxP": 7.653550357350447e-18
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 4,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 30,
      "minR": 0.7512509591920596,
      "F0": -0.00045666935940448885,
      "stat": -0.00013727031360845937,
      "exactStatic": 0.0000027874889011607244,
      "dist": 4.907010943440752,
      "lo": 4.907010943440752,
      "hi": 5,
      "delta": -0.09298905655924816,
      "phaseC": -1,
      "tailV": -0.005382107094371743,
      "maxE": 0.00006824860321852244,
      "maxP": 1.9444456100328518e-17
    },
    {
      "d": 5,
      "phase": 1.5707963267948966,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 17.55,
      "minR": 0.6496555891243762,
      "F0": 1.1995713143402627e-19,
      "stat": -1.7094867391091413e-22,
      "exactStatic": -1.7068446802326267e-22,
      "dist": 5.000486540108643,
      "lo": 4.996365483129339,
      "hi": 5.000486540108643,
      "delta": 0.0004865401086426857,
      "phaseC": 0.8303324185320848,
      "tailV": 0,
      "maxE": 0.00008755522098568393,
      "maxP": 1.442524394984348e-16
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0.05,
      "pert": 0,
      "s": 1,
      "modes": 4656,
      "done": 18.150000000000002,
      "minR": 0.6487946763538861,
      "F0": -0.0005032860600466441,
      "stat": 0.000002791803710751516,
      "exactStatic": 0.0000027874889011607244,
      "dist": 4.9640782767331695,
      "lo": 4.9640782767331695,
      "hi": 5,
      "delta": -0.03592172326683052,
      "phaseC": -0.7663812574689209,
      "tailV": 0,
      "maxE": 0.00013497840449660362,
      "maxP": 3.67324187114922e-17
    },
    {
      "d": 5,
      "phase": 3.141592653589793,
      "g": 0.2,
      "v": 0.4,
      "w": 0.8,
      "M": 2,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0.025,
      "s": 1,
      "modes": 4656,
      "done": 23.3,
      "minR": 0.6493095977039887,
      "F0": -0.0005032860600466441,
      "stat": 0.000002791803710751516,
      "exactStatic": 0.0000027874889011607244,
      "dist": 3.8254372762993065,
      "lo": 3.8254372762993065,
      "hi": 5,
      "delta": -1.1745627237006935,
      "phaseC": -1,
      "tailV": 0,
      "maxE": 0.00016010513307319825,
      "maxP": 1.9700464739916812e-16
    },
    {
      "d": 6.010963858105242,
      "phase": 1.0006003924398037,
      "g": 0.2144222250394523,
      "v": 0.32080843335948883,
      "w": 0.7146646497771143,
      "M": 3.469906431855634,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 5830,
      "done": 19.900000000000002,
      "minR": 0.6492876520451737,
      "F0": 0.00016955917616222037,
      "stat": 5.496647388274285e-10,
      "exactStatic": -1.1064680377587946e-9,
      "dist": 6.018169315617324,
      "lo": 6.0107455849137015,
      "hi": 6.018169315617324,
      "delta": 0.007205457512081459,
      "phaseC": 0.9177746712716485,
      "tailV": 0,
      "maxE": 0.0000650105183696225,
      "maxP": 4.1375503832588655e-17
    },
    {
      "d": 4.186147362459451,
      "phase": 3.9192470195927114,
      "g": 0.25890763711184267,
      "v": 0.3691263106558472,
      "w": 0.8014314519707113,
      "M": 1.5841194016393274,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4636,
      "done": 16.3,
      "minR": 0.6495077686334442,
      "F0": -0.0007123613983898333,
      "stat": 0.00004062281238626454,
      "exactStatic": 0.000040625981069107685,
      "dist": 4.217939834807083,
      "lo": 4.1844636470474,
      "hi": 4.217939834807083,
      "delta": 0.03179247234763238,
      "phaseC": -0.07911782543753704,
      "tailV": 0,
      "maxE": 0.00006121046835842202,
      "maxP": 1.0790535184217852e-16
    },
    {
      "d": 3.0920293666422367,
      "phase": 1.7113512239391082,
      "g": 0.26427950153127316,
      "v": 0.3706999621819705,
      "w": 0.8571977528743445,
      "M": 3.6042356027755886,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 4046,
      "done": 18.55,
      "minR": 0.6471678911392854,
      "F0": -0.000006911388523669534,
      "stat": 0.00016309015998854253,
      "exactStatic": 0.0001630908839677703,
      "dist": 3.103187035120336,
      "lo": 3.087029147697887,
      "hi": 3.103187035120336,
      "delta": 0.011157668478099403,
      "phaseC": -0.07860160973432359,
      "tailV": 0,
      "maxE": 0.00007860220822087661,
      "maxP": 2.824490219771233e-16
    },
    {
      "d": 6.291523258667439,
      "phase": 4.9416916711450165,
      "g": 0.1309019013494253,
      "v": 0.40073434804566205,
      "w": 0.9225221558939665,
      "M": 3.623597965342924,
      "L": 72,
      "dt": 0.05,
      "T": 30,
      "power": 3,
      "independent": false,
      "det": 0,
      "pert": 0,
      "s": 1,
      "modes": 3508,
      "done": 30,
      "minR": 0.6702298956795919,
      "F0": 0.0000379134609951377,
      "stat": -4.5618302315909443e-8,
      "exactStatic": -4.583809870293388e-8,
      "dist": 6.322325759882466,
      "lo": 6.291523258667439,
      "hi": 6.322325759882466,
      "delta": 0.030802501215026368,
      "phaseC": 0.8329263094299225,
      "tailV": 0.003001578886846287,
      "maxE": 0.00010404599572860692,
      "maxP": 7.964780658636299e-17
    }
  ],
  "staticError": 4.314809590791443e-9,
  "maxE": 0.0001831221227641122,
  "maxP": 2.824490219771233e-16
}
~~~

RESUME HERE: assess rows for phase-dependent motion and possible wavelength-scale dynamic binding. If none demonstrably stable, do not repeat generic parameter sweeps. Next derive retarded cycle-averaged radial force from the outgoing continuum Green function, separate conservative and dissipative parts, test predicted candidate roots under autonomous reciprocal dynamics and independently varied frequency; discriminate width-scale static forces from wavelength-scale binding. No RH proof, no physical discovery claim.
