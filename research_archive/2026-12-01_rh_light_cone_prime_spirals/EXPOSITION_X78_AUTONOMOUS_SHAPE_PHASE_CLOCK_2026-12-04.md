# X78 — Native shape-mode phase budget versus logarithmic time (2026-12-04)

Research Synthesis lane, handoff to RH Light Cone Manager. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated linearized homothetic triangle and exact phase limit, finite numerical checks only, independent audit pending. User's discovery priority unchanged; no claim of novelty, P1/G1 closure, or RH proof. Preflight BOARD fcf94893 (M76), X77 897851ed, EXPOSITION 920416bc, OBLIGATIONS f1b44be5, AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI PASS run 47438920668. Checked board for equilateral, Jacobi, conformal and shape-mode overlap. M76 establishes finite path length for repulsive expansion and finite conformal time in inverse-square case; X78 specializes its native shape Hessian and measures phase independently of path length. X75 used bound equilibrium wells, not repulsive expanding solutions. Full specialist auxiliary archive not exhaustively searched. No edits to BOARD, other owners' files, Cathedral gates, workflows or schedules.

Hypothesis: autonomous positive repulsion might sustain a physical oscillation in logarithmic time even if normalized shape-path length is finite (vanishing amplitude could hide indefinitely many cycles). A native linearized shape mode of a homothetically expanding equilateral triangle tests the clock without added oscillators or arithmetic input. Use three equal masses, planar COM frame, mass-weighted coordinate q. Let initial R0=||q0|| and U0>0. Choose units q/R0, t sqrt(2U0)/R0, energy 2U0. The dimensionless U=(1/6) sum_{i<j}|qi-qj|^(-s), s>0; centered unit q0 with equal edge lengths 1. Equilateral homothety q=R q0 satisfies R''=(s/2)R^(-s-1), R(0)=1, R'(0)=w, energy (R'^2+R^-s)/2=(1+w²)/2. No prescribed expansion, no prime or zeta data.

The COM Hessian at R=1 has radial eigenvalue s(s+1)/2, rigid rotation eigenvalue -s/2, and two trace-free symmetric planar shear modes with common eigenvalue s²/4. Derivation: for each bond its 2x2 Hessian is (s/6)[(s+2)ee^T-I] at unit distance; assembling equal/opposite blocks doubles its trace; all three bonds give total Hessian trace s². The radial eigenvalue follows homogeneity, rotation from equivariance, and the remaining two-dimensional shear subspace is an irreducible real representation of triangle symmetry, with a symmetric commuting Hessian hence scalar there. Subtract radial and rotation eigenvalues from trace and divide by two. Direct finite differences independently check both shear vectors e1=(x,-y), e2=(y,x) applied to q0. A perturbation y e along any unit linear combination obeys y''=-(s²/4)R^(-s-2)y, exactly to first order. Define normalized shape z=y/R, physical conjugate readout P=R y'-R' y, and comoving parameter d tau/dt=1/R². Then dz/d tau=P, dP/d tau= -[s(s+2)/4] R^(2-s) z. This is a derived reciprocal native tangent equation, not a separate externally driven oscillator.

For s=2, R²=1+2wt+(1+w²)t², tau=atan((1+w²)t+w)-atan(w), omega=sqrt(2). The phase of (z,-P/omega) increases by omega tau, with exact total future phase
  Delta phase = sqrt(2) [pi/2-atan(w)] < sqrt(2) pi < 2 pi.
Thus even infinitesimal native shear cannot execute a single full normalized phase rotation from any finite initial radial velocity, including an inward launch followed by repulsive rebound. At rest w=0 the maximum is 2.22144 rad. This is stronger than a finite path bound for this particular tangent sector: it excludes infinite winding at arbitrarily small amplitudes in that sector. It is not an all-exponent result. The physical phase rate is sqrt(2)/R² in dimensionless units, so d phase/d log(1+t)=sqrt(2)(1+t)/R² tends to zero; this is a chirp with finite accumulated phase, not a stationary log-time spectrum. In dimensional variables d phase/dt_phys= sqrt(2)*sqrt(2U0)/R0 * (R0/R_phys)^2. Normalized shape can approach a nonzero value while absolute tangent y grows proportionally to R; neither physical displacement nor local perturbation energy is asserted bounded by the normalized phase result. Nonlinear, other configurations, radiation/field modes and all arithmetic hypotheses remain open.

Experiment: seeded random shear direction and initial phase for each of five exponents (.5,1,2,3,4) and four initial radial velocities (-3,-1,0,1); each at 4096 and 8192 RK4 steps over t=0..100, independent full nonlinear plus/minus preparations epsilon=1e-4 in addition to radial/tangent system. 40 integrated configurations, 80 full nonlinear trajectories and 40 radial/tangent trajectories; 10 Hessian finite-difference directional checks. Numerical step variable log(1+t) only, chain-rule factor included, not claimed as physical clock. No fitted arithmetic parameters. Phase for controls uses fixed initial frequency normalization sqrt(s(s+2)/4), not an asserted adiabatic phase. At s=.5,w=-3, the phase reaches 7.20459 rad (greater than one turn), demonstrating that the <1 turn result does not follow just from repulsion. At s=2, w=-3,-1,0,1 the finite-time phases are 3.98644047, 3.32505566, 2.20729980, 1.10368490 rad, versus future limits 3.98785894, 3.33216220, 2.22144147, 1.11072073. Independent full nonlinear centered differences agree with tangent readout within the mixed absolute/normalized error below. Controls vary exponent and preparation, not disorder of material coefficients. First exploratory execution without Hessian checks completed; second execution with checks and guard assertions passed. No independent integrator, interval enclosure, laboratory validation, or independent peer audit. Strongest contraction s=.5,w=-3 has largest numerical and finite-difference errors; no claim beyond reported accuracy. Selected parameters and symmetric initial geometry are investigator-selected, not emergent. No prime spectrum tested; conventional scoped result, no notification.

Manager handoff: distinguish actual laboratory time from numerical integration coordinate and finite comoving clock. To test, prepare three equal repelling particles in an equilateral configuration with matched radial velocity, small shear, and track positions and velocities. Independently form normalized shear and its conjugate momentum from physical measurements, unwrap phase, compare with measured R(t) and with the explicit inverse-square phase law. Confirm interaction exponent and energy independently. M76's finite path bound alone is insufficient to exclude vanishing-amplitude winding; this mode-specific phase calculation supplies that missing discriminator. Do not promote to P1 or G1. Next follow manager's separate dynamical-field lane: examine independently measured outgoing phase/energy under reciprocal coupling rather than extending prescribed expansion models.

## Reproduce (Node.js)
~~~js
function experiment(){
let seed=781204;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),q0=Array.from({length:6},(_,i)=>{let a=2*Math.PI*Math.floor(i/2)/3;return (i%2?Math.sin(a):Math.cos(a))/Math.sqrt(3)}),e1=q0.map((x,i)=>i%2?-x:x),e2=q0.map((x,i)=>q0[i%2?i-1:i+1]),eps=1e-4;
function force(q,s){let f=Array(6).fill(0),U=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let x=q[2*i]-q[2*j],y=q[2*i+1]-q[2*j+1],r2=x*x+y*y,u=r2**(-s/2)/6,h=s*u/r2;U+=u;f[2*i]+=h*x;f[2*i+1]+=h*y;f[2*j]-=h*x;f[2*j+1]-=h*y}return {f,U}}
function run(s,w,alpha,beta,N){
let e=e1.map((x,i)=>Math.cos(alpha)*x+Math.sin(alpha)*e2[i]),a=Math.cos(beta),b=Math.sin(beta),om=Math.sqrt(s*(s+2)/4),hcur=s*s/4;
let initial=sg=>[...q0.map((x,i)=>x+sg*eps*a*e[i]),...q0.map((x,i)=>w*x+sg*eps*(w*a+b*om)*e[i])],yp=initial(1),ym=initial(-1),Y=[1,w,a,w*a+b*om,0,...yp,...ym],Z=Math.log(101),h=Z/N,phase=0,prev=0,maxE=0,maxLin=0,maxExact=0,maxPhase=0,maxBaseE=0;
let en=x=>dot(x.slice(6),x.slice(6))/2+force(x.slice(0,6),s).U,E1=en(yp),E2=en(ym);
function d(z,Y){let [R,v,y,u]=Y;let out=[v,s/2*R**(-s-1),u,-hcur*R**(-s-2)*y,1/(R*R)];for(let k of [5,17]){let q=Y.slice(k,k+6),v=Y.slice(k+6,k+12);out.push(...v,...force(q,s).f)}return out.map(x=>x*Math.exp(z))}
for(let i=0;i<=N;i++){
let [R,v,y,u,tau]=Y,t=Math.expm1(i*h),x=y/R,P=R*u-v*y,ang=Math.atan2(-P/om,x);if(i){let delta=ang-prev;phase+=Math.atan2(Math.sin(delta),Math.cos(delta))}prev=ang;
let qp=Y.slice(5,11),qm=Y.slice(17,23),vp=Y.slice(11,17),vm=Y.slice(23,29),fd=dot(qp.map((x,j)=>(x-qm[j])/(2*eps)),e)/R,fdP=R*dot(vp.map((x,j)=>(x-vm[j])/(2*eps)),e)-v*fd*R;
maxLin=Math.max(maxLin,Math.abs(fd-x),Math.abs(fdP-P)/(1+Math.abs(P)));maxE=Math.max(maxE,Math.abs(en(Y.slice(5,17))/E1-1),Math.abs(en(Y.slice(17,29))/E2-1));maxBaseE=Math.max(maxBaseE,Math.abs((v*v+R**(-s))/(1+w*w)-1));
if(s===2){let tc=Math.atan((1+w*w)*t+w)-Math.atan(w),xc=a*Math.cos(om*tc)+b*Math.sin(om*tc),pc=om*(-a*Math.sin(om*tc)+b*Math.cos(om*tc));maxExact=Math.max(maxExact,Math.abs(tau-tc),Math.abs(x-xc),Math.abs(P-pc),Math.abs(R*R-(1+2*w*t+(1+w*w)*t*t))/(1+R*R));maxPhase=Math.max(maxPhase,Math.abs(phase-om*tc))}
if(i===N)return {s,w,alpha,beta,phase,normalized:x,absolute:y,tau,limit:s===2?om*(Math.PI/2-Math.atan(w)):null,maxE,maxBaseE,maxLin,maxExact,maxPhase};let z=i*h,k1=d(z,Y),k2=d(z+h/2,Y.map((x,j)=>x+h*k1[j]/2)),k3=d(z+h/2,Y.map((x,j)=>x+h*k2[j]/2)),k4=d(z+h,Y.map((x,j)=>x+h*k3[j]));Y=Y.map((x,j)=>x+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6)
}}
let rows=[],maxHessian=0;for(let s of [.5,1,2,3,4]){
for(let e of [e1,e2]){let h=1e-5,p=force(q0.map((x,j)=>x+h*e[j]),s).f,m=force(q0.map((x,j)=>x-h*e[j]),s).f;for(let j=0;j<6;j++)maxHessian=Math.max(maxHessian,Math.abs((p[j]-m[j])/(2*h)+s*s/4*e[j]))}
for(let w of [-3,-1,0,1]){let alpha=2*Math.PI*rnd(),beta=2*Math.PI*rnd(),a=run(s,w,alpha,beta,4096),b=run(s,w,alpha,beta,8192);rows.push({...b,phaseDiff:Math.abs(a.phase-b.phase),readoutDiff:Math.abs(a.normalized-b.normalized)})}}
let max={maxHessian};for(let k of ["maxE","maxBaseE","maxLin","maxExact","maxPhase","phaseDiff","readoutDiff"])max[k]=Math.max(...rows.map(r=>r[k]));
if(maxHessian>1e-7||max.maxE>1e-6||max.maxBaseE>1e-6||max.maxLin>1e-4||max.maxExact>1e-8||max.maxPhase>1e-8||max.phaseDiff>1e-5||max.readoutDiff>1e-4||rows.filter(r=>r.s===2).some(r=>r.phase>=r.limit||r.limit>=Math.sqrt(2)*Math.PI))throw Error(JSON.stringify(max));return {seed:781204,rows,max}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Executed receipt
~~~json
{
  "seed": 781204,
  "rows": [
    {
      "s": 0.5,
      "w": -3,
      "alpha": 6.242811160062872,
      "beta": 2.656074962949156,
      "phase": 7.2045909313083,
      "normalized": -1.953543272424737,
      "absolute": -612.0432019084421,
      "tau": 168.32639261036053,
      "limit": null,
      "maxE": 1.9832803932473553e-7,
      "maxBaseE": 1.9832778841433196e-7,
      "maxLin": 0.000040458545775542976,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 2.486334853557537e-7,
      "readoutDiff": 0.000010077363594040989
    },
    {
      "s": 0.5,
      "w": -1,
      "alpha": 4.151417917779676,
      "beta": 0.006165146403094005,
      "phase": 4.633502742208563,
      "normalized": -0.5208210081038391,
      "absolute": -69.50577362170317,
      "tau": 14.20376214421197,
      "limit": null,
      "maxE": 2.8532731732866523e-13,
      "maxBaseE": 2.8554936193359026e-13,
      "maxLin": 4.9422841708057774e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 5.551115123125783e-13,
      "readoutDiff": 4.553024623987767e-12
    },
    {
      "s": 0.5,
      "w": 0,
      "alpha": 3.081968804257144,
      "beta": 2.148967945689264,
      "phase": 3.6211585179918764,
      "normalized": 0.46750443568671624,
      "absolute": 41.51400683576285,
      "tau": 2.6549813474047412,
      "limit": null,
      "maxE": 3.774758283725532e-15,
      "maxBaseE": 7.549516567451064e-15,
      "maxLin": 2.655723458153829e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 2.2648549702353193e-14,
      "readoutDiff": 9.769962616701378e-15
    },
    {
      "s": 0.5,
      "w": 1,
      "alpha": 1.2408652096681272,
      "beta": 6.27309374131679,
      "phase": 1.4609435950540113,
      "normalized": 0.6774243985672004,
      "absolute": 92.48328452681463,
      "tau": 0.8705505172639664,
      "limit": null,
      "maxE": 5.10702591327572e-15,
      "maxBaseE": 8.548717289613705e-15,
      "maxLin": 3.2644830462502853e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.2656542480726785e-14,
      "readoutDiff": 1.887379141862766e-15
    },
    {
      "s": 1,
      "w": -3,
      "alpha": 5.05710244582703,
      "beta": 3.6112762631459683,
      "phase": 4.791398386980507,
      "normalized": 0.670023947509367,
      "absolute": 210.83993909408574,
      "tau": 12.323550306713171,
      "limit": null,
      "maxE": 2.52913689990919e-10,
      "maxBaseE": 2.529145781693387e-10,
      "maxLin": 3.553287286628404e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 5.495206067962499e-9,
      "readoutDiff": 1.0545647688431359e-8
    },
    {
      "s": 1,
      "w": -1,
      "alpha": 0.5536462230046147,
      "beta": 4.673601544938029,
      "phase": 3.2221567284454338,
      "normalized": 0.12932958344976095,
      "absolute": 17.947217906148467,
      "tau": 4.823327039076211,
      "limit": null,
      "maxE": 1.3367085216486885e-13,
      "maxBaseE": 1.3078427230084344e-13,
      "maxLin": 4.1619825585925696e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 3.8458125573015423e-13,
      "readoutDiff": 8.33971780522802e-13
    },
    {
      "s": 1,
      "w": 0,
      "alpha": 3.2686922154081373,
      "beta": 3.8905091072061664,
      "phase": 2.2235274681242925,
      "normalized": -0.20514010257848667,
      "absolute": -20.005402800200383,
      "tau": 1.9897193419678503,
      "limit": null,
      "maxE": 7.993605777301127e-15,
      "maxBaseE": 1.0880185641326534e-14,
      "maxLin": 9.065611178415978e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 4.440892098500626e-16,
      "readoutDiff": 3.019806626980426e-14
    },
    {
      "s": 1,
      "w": 1,
      "alpha": 4.536677528543145,
      "beta": 6.084135155187502,
      "phase": 1.1631969804129658,
      "normalized": 0.4654879547112283,
      "absolute": 65.66296628353253,
      "tau": 0.8234099606457642,
      "limit": null,
      "maxE": 6.217248937900877e-15,
      "maxBaseE": 7.327471962526033e-15,
      "maxLin": 2.6804581673553385e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.0658141036401503e-14,
      "readoutDiff": 3.4416913763379853e-15
    },
    {
      "s": 2,
      "w": -3,
      "alpha": 2.456632387571062,
      "beta": 5.37752683662906,
      "phase": 3.986440471941165,
      "normalized": 0.17874421396522985,
      "absolute": 56.35434016725396,
      "tau": 2.8188390905245706,
      "limit": 3.9878589404295726,
      "maxE": 3.214939425788543e-11,
      "maxBaseE": 3.214717381183618e-11,
      "maxLin": 3.6928975571948186e-8,
      "maxExact": 1.4280310267622554e-10,
      "maxPhase": 9.162270941942552e-11,
      "phaseDiff": 5.872013986163438e-11,
      "readoutDiff": 3.1259611565914724e-10
    },
    {
      "s": 2,
      "w": -1,
      "alpha": 3.5523907661229424,
      "beta": 1.862505971981085,
      "phase": 3.325055662620483,
      "normalized": 0.10803536630017564,
      "absolute": 15.202307423490698,
      "tau": 2.3511694068616027,
      "limit": 3.3321622036187746,
      "maxE": 1.758593271006248e-13,
      "maxBaseE": 1.7696955012524995e-13,
      "maxLin": 2.5972755141046022e-8,
      "maxExact": 7.813749647311852e-13,
      "maxPhase": 2.1005419625907962e-13,
      "phaseDiff": 2.9669600110082683e-12,
      "readoutDiff": 2.106897989406775e-12
    },
    {
      "s": 2,
      "w": 0,
      "alpha": 2.7738551543611725,
      "beta": 4.276573387281629,
      "phase": 2.2072998048317225,
      "normalized": -0.4780886494033183,
      "absolute": -47.811255323821214,
      "tau": 1.5607966601082355,
      "limit": 2.221441469079183,
      "maxE": 1.2212453270876722e-14,
      "maxBaseE": 1.9984014443252818e-14,
      "maxLin": 1.7520257082500486e-8,
      "maxExact": 2.149391775674303e-13,
      "maxPhase": 8.171241461241152e-14,
      "phaseDiff": 3.423927807943983e-13,
      "readoutDiff": 1.099120794378905e-13
    },
    {
      "s": 2,
      "w": 1,
      "alpha": 5.405178345088235,
      "beta": 5.84713368394778,
      "phase": 1.1036849042191583,
      "normalized": 0.03105480562909784,
      "absolute": 4.413826417600271,
      "tau": 0.780423080066591,
      "limit": 1.1107207345395915,
      "maxE": 3.9968028886505635e-15,
      "maxBaseE": 1.1546319456101628e-14,
      "maxLin": 1.148221475388003e-9,
      "maxExact": 1.4822455310873236e-14,
      "maxPhase": 4.773959005888173e-15,
      "phaseDiff": 3.930189507173054e-14,
      "readoutDiff": 4.1321113197767545e-14
    },
    {
      "s": 3,
      "w": -3,
      "alpha": 3.6554136675431677,
      "beta": 5.364088927583353,
      "phase": 3.8668545099003926,
      "normalized": 0.05848002312092434,
      "absolute": 18.459443547621138,
      "tau": 1.5892286564467235,
      "limit": null,
      "maxE": 2.7455593354375196e-11,
      "maxBaseE": 2.7456037443585046e-11,
      "maxLin": 2.2986859943285864e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 4.998494951280463e-10,
      "readoutDiff": 4.92192113454859e-10
    },
    {
      "s": 3,
      "w": -1,
      "alpha": 3.9565300193450157,
      "beta": 5.084432875952004,
      "phase": 3.1657890603394785,
      "normalized": -0.2289576687898057,
      "absolute": -32.341852502174994,
      "tau": 1.7283743340581847,
      "limit": null,
      "maxE": 2.877698079828406e-13,
      "maxBaseE": 2.9043434324194095e-13,
      "maxLin": 2.6178313072833248e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.4087397914863686e-11,
      "readoutDiff": 5.6027404937708525e-12
    },
    {
      "s": 3,
      "w": 0,
      "alpha": 5.533856054654196,
      "beta": 5.607712519872425,
      "phase": 2.0916930129766884,
      "normalized": -1.3692207768538023,
      "absolute": -137.51249898268065,
      "tau": 1.3922250399245577,
      "limit": null,
      "maxE": 2.4868995751603507e-14,
      "maxBaseE": 3.108624468950438e-14,
      "maxLin": 5.793138413423549e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.4210854715202004e-13,
      "readoutDiff": 2.113864638886298e-13
    },
    {
      "s": 3,
      "w": 1,
      "alpha": 4.736759617096673,
      "beta": 1.2021923543541886,
      "phase": 0.9205872494124394,
      "normalized": 1.23700176192265,
      "absolute": 175.98858663704183,
      "tau": 0.7600541602049518,
      "limit": null,
      "maxE": 1.7541523789077473e-14,
      "maxBaseE": 2.298161660974074e-14,
      "maxLin": 3.5549288803013177e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.234568003383174e-13,
      "readoutDiff": 1.7918999617450027e-13
    },
    {
      "s": 4,
      "w": -3,
      "alpha": 5.572074362302971,
      "beta": 3.6850164044331244,
      "phase": 3.2703671917364656,
      "normalized": 1.6165096364333167,
      "absolute": 510.68572397231407,
      "tau": 1.1539603860385346,
      "limit": null,
      "maxE": 3.3407721033995585e-11,
      "maxBaseE": 3.3406832855575885e-11,
      "maxLin": 2.9602244988602422e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 7.935354595645094e-10,
      "readoutDiff": 2.612228433562791e-9
    },
    {
      "s": 4,
      "w": -1,
      "alpha": 0.837346473630228,
      "beta": 5.475142447579647,
      "phase": 2.455487182744688,
      "normalized": -0.9163403016403704,
      "absolute": -129.69051001987796,
      "tau": 1.4467920954069582,
      "limit": null,
      "maxE": 4.645173135031655e-13,
      "maxBaseE": 4.645173135031655e-13,
      "maxLin": 3.313952617560326e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 2.7334579044691054e-11,
      "readoutDiff": 1.999167498212273e-11
    },
    {
      "s": 4,
      "w": 0,
      "alpha": 4.0051646284859865,
      "beta": 6.047715549204727,
      "phase": 2.430433527676414,
      "normalized": -1.5412511972754694,
      "absolute": -155.0484375155069,
      "tau": 1.3010883274164444,
      "limit": null,
      "maxE": 4.618527782440651e-14,
      "maxBaseE": 5.1958437552457326e-14,
      "maxLin": 1.0200417399630624e-8,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.9539925233402755e-13,
      "readoutDiff": 4.2321701698710967e-13
    },
    {
      "s": 4,
      "w": 1,
      "alpha": 1.2838275792461242,
      "beta": 2.9961492386706228,
      "phase": 1.4833078431393194,
      "normalized": 0.039090114582956546,
      "absolute": 5.563276886954436,
      "tau": 0.748122120215293,
      "limit": null,
      "maxE": 5.573319583618286e-14,
      "maxBaseE": 5.240252676230739e-14,
      "maxLin": 9.025795118244861e-9,
      "maxExact": 0,
      "maxPhase": 0,
      "phaseDiff": 1.9382273563905983e-12,
      "readoutDiff": 1.3409898191873992e-12
    }
  ],
  "max": {
    "maxHessian": 2.300161394686029e-9,
    "maxE": 1.9832803932473553e-7,
    "maxBaseE": 1.9832778841433196e-7,
    "maxLin": 0.000040458545775542976,
    "maxExact": 1.4280310267622554e-10,
    "maxPhase": 9.162270941942552e-11,
    "phaseDiff": 2.486334853557537e-7,
    "readoutDiff": 0.000010077363594040989
  }
}
~~~
