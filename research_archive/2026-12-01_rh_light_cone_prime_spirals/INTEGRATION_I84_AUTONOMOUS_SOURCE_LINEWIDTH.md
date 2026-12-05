# P-I84 — autonomous two-step source linewidth, and its alignment obstruction (2026-12-05)

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped spectral measure limit; manager audit requested. P1/G1 OPEN. Read AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD M84 (I83 audit), manuscript 36837392, I83 a1fa02fb. Prior M82 passive resonator packet and I83 prescribed bandwidth noted. Historical records and recent conversation not fully recovered. No priority claim.

Native model: unit mass coordinates with positive quadratic stiffness H and autonomous energy (||p||²+q^T H q)/2. Infinite scalar lead H_L=I+discrete Laplacian, E=omega², band [1,5]. Source s and two internal coordinates u,v at diagonal Delta=2.1, internal coupling D, 0<D<=1.26, coupling g from s to u and g from v to lead origin. Control shifts v diagonal by h=.15. Stiffness real symmetric and positive for tested g<=.1 by lower bound min(1,Delta-D)-2g; realizable with grounded oscillators and signed linear stiffness couplings (lever-mediated, no active gain). Units time sqrt(M/K), dimensional linewidth in omega obtained dividing E width by 2 sqrt(Delta) then multiplying sqrt(K/M). No prime or zeta frequencies used. The mediator pair in its eigenbasis has opposite detunings and opposite cross-coupling products, but diagonal cancellation requires exact chosen balance; this is not a symmetry of the whole lead system. Grounded lead differs from I83 ungrounded lead; a uniform stiffness offset and calibration would be required to compare, not assumed here.

Let delta=z-Delta, G(z)=<0|(z-H_L)^-1|0>; on the interior lead band G(E+i0)=-i/v(E), v=sqrt(4-(E-3)^2). Eliminating lead and mediator gives B=delta(delta-h-g²G)-D², F=delta B-g²(delta-h-g²G), Gss=B/F. Equivalently source self energy g²(delta-h-g²G)/B. Spectral theorem: initial displacement zero, p=e_s, normalized total energy 1/2, spectral energy measure in squared frequency is mu_s(dE)=<s|P_H(dE)|s>. On open band its density rho=-Im Gss/pi=g^4 D²/(pi v |F|²), latter from imaginary resolvent identity. This does not assert that the spectral measure at the source is an incident wave-packet at an attached device. Discrete bound-mode contributions may exist.

Balanced h=0, g->0, E=Delta+g^4 x, uniformly on compact real x, B->-D² and F/g^4 -> -D² x+G(Delta+i0), giving g^4 rho -> Gamma/[pi(x²+Gamma²)], Gamma=1/(D² v(Delta)). (Sign check: F=delta B-g²delta+g^4 G.) The limiting Cauchy density integrates to 1, so compact convergence and probability normalization imply weak convergence of scaled full measure, including vanishing total weight outside increasing scaled compact windows in the iterated limit. No pole expansion, Markov approximation or assumed source bandwidth. Half the spectral energy is asymptotically above the chosen center; for finite X, fraction in [0,X] tends to atan(X/Gamma)/pi. Direct source-to-lead g coupling has g² scale and zero limiting mass in fixed g^4 window. For h fixed nonzero, F/g²->h; scaled density O(g^4) on compact x and mass tends to zero. The shifted source center has leading g² h/D² (with u diagonal unchanged). Thus an autonomous passive source can generate the required fourth-power linewidth via two virtual steps, but cannot generically align it with a distinct optical threshold: O(g²) detuning dominates. No claim of a naturally selected D, balance, threshold alignment, arithmetic spectrum or universal RH law.

Executed deterministic JavaScript numerical certificate in the tool sandbox; 11 mediator detunings (plain, power, golden and seeded random), three g values, direct and fixed detuned controls. Simpson integration of scaled spectral measure over [-10,10] and [0,10], independent resolvent-imaginary versus lead-contact spectral identity. Results: {"calls":315513,"maxLedger":6.661338147750939e-16,"maxMesh":1.5432100042289676e-14,"maxLimit":0.0022876318825744146,"maxDrift":0.00009867498184424055,"maxDirect":0.00710620028572921,"rows":[[0.4,3.499328193474088,0.7857042550600885,0.783416623177514,0.3917082848424174,0.000009901463144952815,0.00710620028572921],[0.6,1.555256974877373,0.9017761752327441,0.9003805650155609,0.45019023367691635,0.000022282324938036972,0.00710620028572921],[0.9,0.6912253221677211,0.9560651128681672,0.9553617180643957,0.4776808183633035,0.00005018115792724767,0.00710620028572921],[0.54,1.920070339354781,0.8792342886005836,0.8776054326719898,0.43880266899899795,0.000018047283806759257,0.00710620028572921],[0.81,0.8533645952687916,0.9458044244067684,0.9449555901329788,0.4724777510560762,0.00004063079051205297,0.00710620028572921],[1.26,0.35266598069781696,0.9775578872791353,0.977182018344925,0.48859098015825925,0.00009867498184424055,0.00710620028572921],[0.7281152949374528,1.0560983167338935,0.9330149942667351,0.931994555456955,0.46599723094629747,0.00003282257936247764,0.00710620028572921],[0.5976859480142593,1.5673232196852696,0.9010262936275091,0.8996224274847447,0.4498111649270908,0.00002211070506407812,0.00710620028572921],[0.9914728133007884,0.569564664716563,0.9637795203387867,0.9631900918012426,0.48159500856569754,0.000060932875387488394,0.00710620028572921],[1.07341387309134,0.4859261270315766,0.969089295879545,0.9685806380025608,0.48429028446260847,0.00007146568445649839,0.00710620028572921],[0.41596174109727146,3.235920800963607,0.8007647765663216,0.7985516448644842,0.39927579138326913,0.00001070753369901544,0.00710620028572921]]}. All programmed assertions passed. No interval certification or independent CI replay. Designed profiles, not fitted; no laboratory validation, emitted-pulse time evolution, or coupled source/receiver backaction simulation. Exact replay below.

~~~javascript
// Node-compatible JS; no external libraries.
const Delta=2.1, base=1, v0=Math.sqrt(4-(Delta-base-2)**2);
const Dlist=[.4,.6,.9, .45*(1+1**2/5),.45*(1+2**2/5),.45*(1+3**2/5),.45*(1+Math.sqrt(5))/2];
let seed=841205;
for(let i=0;i<4;i++){seed=(Math.imul(1664525,seed)+1013904223)>>>0;Dlist.push(.4+.8*seed/4294967296)}
const C=(a,b=0)=>[a,b], add=(a,b)=>C(a[0]+b[0],a[1]+b[1]), mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), sc=(a,s)=>C(a[0]*s,a[1]*s), abs2=a=>a[0]**2+a[1]**2, div=(a,b)=>sc(mul(a,C(b[0],-b[1])),1/abs2(b));
let maxLedger=0, calls=0;
function density(x,g,D,h,mode){
 let delta=g**4*x,E=Delta+delta,v=Math.sqrt(4-(E-base-2)**2),G=C(0,-1/v);
 let z=C(delta), u=add(C(delta-h),sc(G,-g*g)), B=add(mul(z,u),C(-D*D)), det=add(mul(z,B),sc(u,-g*g));
 let ss=mode==="direct"?div(C(1),add(z,sc(G,-g*g))):div(B,det);
 let rho=-ss[1]*g**4/Math.PI;
 let cross=mode==="direct"?sc(ss,g):div(C(g*g*D),det);
 let independent=abs2(cross)*g**4/(Math.PI*v);
 maxLedger=Math.max(maxLedger,Math.abs(rho-independent));calls++;
 return rho;
}
function simpson(f,a,b,n){let s=f(a)+f(b);for(let i=1;i<n;i++)s+=(i%2?4:2)*f(a+(b-a)*i/n);return s*(b-a)/(3*n)}
let maxLimit=0,maxMesh=0,maxDrift=0,maxDirect=0, rows=[];
for(let D of Dlist){
 let gamma=1/(D*D*v0), pred=2*Math.atan(10/gamma)/Math.PI;
 for(let g of [.1,.05,.025]){
 let fun=x=>density(x,g,D,0,"pair"), m=simpson(fun,-10,10,2048), fine=simpson(fun,-10,10,4096), upper=simpson(fun,0,10,2048);
 maxMesh=Math.max(maxMesh,Math.abs(m-fine));
 if(g===.025){maxLimit=Math.max(maxLimit,Math.abs(fine-pred),Math.abs(upper-pred/2));let drift=simpson(x=>density(x,g,D,.15,"pair"),-10,10,2048),direct=simpson(x=>density(x,g,D,0,"direct"),-10,10,2048);maxDrift=Math.max(maxDrift,drift);maxDirect=Math.max(maxDirect,direct);rows.push([D,gamma,pred,fine,upper,drift,direct]);}
 }
}
if(!(maxLedger<1e-9&&maxMesh<1e-7&&maxLimit<.005&&maxDrift<.002&&maxDirect<.02))throw Error(JSON.stringify({maxLedger,maxMesh,maxLimit,maxDrift,maxDirect}));
const output={calls,maxLedger,maxMesh,maxLimit,maxDrift,maxDirect,rows};

console.log(output);
~~~

Physical discriminator: prepare a localized initial velocity in a two-mediator grounded oscillator network, measure spectral energy of normal modes or outgoing acoustic energy with long leads and independently calibrated detunings/couplings. Compare direct coupling, balanced opposite mediator detunings and fixed v drift. Predict g^4 versus g² source linewidth, and loss of fixed g^4 window energy under drift. Actual received energy additionally depends on direction, finite distance, feedback and receiver band structure. Next obligation: connect autonomous source to the conversion receiver as one energy-conserving system and calculate backaction, not multiply independently prepared spectra without justification. Manager audit requested. P1/G1 OPEN; no fundamental discovery, no notification. Previous work, protected workflows, gates and schedules unchanged.
