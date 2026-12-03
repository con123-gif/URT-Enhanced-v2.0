# SC36 — heterogeneous quartic reservoirs: continuum phase mixing vs reciprocal local energy transfer

2026-12-03, Spiral Computation lane. Read root AGENTS (8db0201d), continuity (61459cfd), BOARD M33 (096a9973), SPIRAL_COMPUTATION (b5cf0ec0), SC35 commit bc64eebf21ef587c6d7416896a6c1e90bc918a60 and current conversation instructions. Folder AGENTS returned 404. Full prior transcripts and separate peer reports not recovered, earlier SC35 execution not independently repeated. This is a new owned file only, no old project, queue, workflow, gate, schedule or board edits. M33 requests closed broadband branch transfer. SC35 homogeneous pump Floquet mechanism motivates heterogeneous local reservoirs. No arithmetic data in dynamics.

## Analytic result / scoped physical prediction

Periodic chain of N sites, two real coordinates w_i,u_i, unit inertia and lattice spacing, dimensionless time and displacement; H=sum_i [(v_i²+p_i²)/2 + c²((w_(i+1)-w_i)²+(u_(i+1)-u_i)²)/2 + w_i^4/4 + u_i² w_i²/2]. c is an independently chosen coupling frequency in nondimensional units; in dimensional realization quartic stiffness divided by mass supplies inverse time squared per displacement squared. Hamiltonian equations w_tt=c² Lap w-w³-u²w and u_tt=c² Lap u-u w². No drive. Branch receiver energy Eu=sum_i[p_i²/2+c²(Du)²/2+u_i²w_i²/2]; exact dEu/dt=sum_i u_i²w_i v_i; complementary energy positive, exact opposite exchange. This is a branch bookkeeping split, not a conserved charge. The zero receiver plane is invariant. No full gauge interpretation claimed for varying c; mechanical chain analogue of SC35.

For c=0 and u=p=0, exact autonomous solution w=A cn(A t+s,m=1/2), v=A² cn'(At+s). Each local energy A^4/4 is conserved. cn²(z)=C0+sum_(j>=1) Cj cos(j*pi*z/K), K=K(1/2), nome q=e^-pi, Cj=4*pi²*j*q^j/[K²(1-q^(2j))], C0=1-sum Cj. Source standard elliptic Fourier series https://dlmf.nist.gov/22.11 . For identical initial phase s=0 and absolutely continuous amplitude distribution f(A) on compact [a,b] with 0<a<b, the normalized centered spatial mean of w² is
 F(t)= (sum_j Cj int_a^b A² f(A) cos(j*pi*A*t/K)dA)/(int A² f(A)dA).
Physical frequency measure (positive frequencies) is explicitly absolutely continuous: density sum_j Cj/(j*pi/K) * (omega/(j*pi/K))² f(omega/(j*pi/K)), divided by int A² f; f is extended by zero. Sum of total weights finite because Cj exponentially decays. In particular no discrete arithmetic spectrum emerges. If B=A² f is piecewise AC with integrable derivative and finite total variation including endpoint jumps, integration by parts gives |F(t)| <= TV(B)/(t*(pi/K)*int A² f) * sum_j Cj/j. This includes uniform-amplitude-density and log-uniform density f(A) proportional to 1/A (geometric/golden spanning range). For power profile A(x)=.6+1.2*x², f has integrable endpoint singularity and the BV bound is not asserted; Riemann-Lebesgue still applies. Constant-amplitude atom instead gives persistent coherent harmonics. Arbitrary independent uniformly randomized initial s gives zero ensemble centered mean at all t. This is phase mixing without dissipation; local energy is constant even as macroscopic amplitude vanishes. Finite chains do not literally have continuous spectra and can recur. No extrapolation of finite samples to exact limit. Exact prediction for independent quartic cells: varying amplitude distribution while keeping mean energy fixed changes spectral measure; a golden geometric span is not a protected spectrum.

For finite c and nonzero receiver the preceding spectral theorem no longer applies; execute reciprocal transport controls, not a general no-go. Energy matched exactly by scaling coordinates by sqrt(z), velocities by z, solving H2*z+H4*z²=N/4; H2 gradient and H4 kinetic+onsite. Same seed per trial ensures deterministic phase comparisons, not independent uncertainty samples. Random amplitude control is uniform draws (single seeded realization). Golden profile phi^(2x-1), linear .6+.8x, power .6+1.2x², flat constant; no fit. Couplings 0,.25,.75; aligned or scrambled local oscillator phases; receiver weak random initial displacements and momenta. Compare centered mean squared-coordinate early/late RMS, peak receiver energy fraction, exact flux residual, energy drift and step-refinement. Centering uses initial uncoupled amplitude mean, not a dynamically estimated equilibrium at c>0; late RMS includes any DC shift. Difference from uncoupled reference is a diagnostic not an error at c>0 or nonzero receiver. Finite windows, no physical measurements, no prime or zeta observations. No novelty claim: standard nonlinear oscillator phase mixing and energy exchange; quartic coupled oscillator context https://doi.org/10.1103/PhysRevE.51.1822 .

## Local executed certificate
37 trajectories, fixed T=80, dt=.02/.01, N=128. Continuous quadrature midpoint M=4096 (not interval-certified). All assertions in the following code passed in local JS sandbox; no CI claim. Thresholds chosen for numerical checks, not parameters of Hamiltonian. Flux residual tests reciprocal energy accounting. The amplitude distribution is imposed as initial conditions, not generated by equilibrium; the continuum result is independent oscillator limit, not physical infinite wave continuum. No arithmetic-specific evidence or RH proof. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the independent-cell phase-mixing identity and finite energy balance; coupled spectral emergence remains OPEN.

Exact executed source:
~~~javascript
function run(){
const K=Math.PI/(2*agm(1,Math.sqrt(.5))), q=Math.exp(-Math.PI), phi=(1+Math.sqrt(5))/2, N=128, T=80;
function agm(a,b){while(Math.abs(a-b)>1e-15){let c=(a+b)/2;b=Math.sqrt(a*b);a=c}return a}
const c=Array.from({length:12},(_,i)=>{let n=i+1;return 4*Math.PI**2/K**2*n*q**n/(1-q**(2*n))}), mean=1-c.reduce((a,b)=>a+b,0), Om=Math.PI/K;
let seed=20261203;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function cn(s){let x=0,v=0;for(let j=0;j<12;j++){let n=2*j+1,k=n*Math.PI/(2*K),a=2*Math.PI/(Math.sqrt(.5)*K)*q**(j+.5)/(1+q**n);x+=a*Math.cos(k*s);v-=a*k*Math.sin(k*s)}return [x,v]}
const profiles={flat:x=>1,linear:x=>.6+.8*x,golden:x=>phi**(2*x-1),power:x=>.6+1.2*x*x,random:x=>.6+.8*x};
let rows=[];
function trial(name,rate,phaseMode,eps,dt=.02, n=N){
 let w=new Float64Array(n),v=new Float64Array(n),u=new Float64Array(n),p=new Float64Array(n),a=new Float64Array(n),b=new Float64Array(n),amps=new Float64Array(n),phases=new Float64Array(n);
 // common deterministic random values independent of time step
 let ss=123456789;function rr(){ss=(Math.imul(ss,1664525)+1013904223)>>>0;return ss/4294967296}
 for(let i=0;i<n;i++){let x=(i+.5)/n;if(name==="random")x=rr();let A=profiles[name](x),s=phaseMode?4*K*rr():0;amps[i]=A;phases[i]=s;let z=cn(s);w[i]=A*z[0];v[i]=A*A*z[1];u[i]=eps*(2*rr()-1);p[i]=eps*(2*rr()-1)}
 function pieces(){let H2=0,H4=0,Eu=0;for(let i=0;i<n;i++){let j=(i+1)%n;H2+=.5*rate**2*((w[j]-w[i])**2+(u[j]-u[i])**2);H4+=.5*(v[i]**2+p[i]**2+u[i]**2*w[i]**2)+.25*w[i]**4;Eu+=.5*(p[i]**2+rate**2*(u[j]-u[i])**2+u[i]**2*w[i]**2)}return [H2,H4,Eu]}
 let [h2,h4]=pieces(),z=2*(n/4)/(h2+Math.sqrt(h2*h2+n*h4)),scale=Math.sqrt(z);
 for(let i=0;i<n;i++){w[i]*=scale;u[i]*=scale;v[i]*=z;p[i]*=z;amps[i]*=scale}
 function force(){for(let i=0;i<n;i++){let j=(i+1)%n,l=(i+n-1)%n;a[i]=rate**2*(w[j]+w[l]-2*w[i])-w[i]**3-u[i]**2*w[i];b[i]=rate**2*(u[j]+u[l]-2*u[i])-u[i]*w[i]**2}}
 let E0=n/4, drift=0,err=0,early=0,late=0,ne=0,nl=0,peak=0,fluxErr=0,oldEu=0,oldFlux=0;
 const A2=amps.reduce((s,x)=>s+x*x,0)/n;
 function measure(t){let obs=0,pred=0,flux=0;for(let i=0;i<n;i++){obs+=w[i]**2;let cc=cn(amps[i]*t+phases[i])[0];pred+=amps[i]**2*cc*cc;flux+=u[i]**2*w[i]*v[i]}let [e2,e4,eu]=pieces();drift=Math.max(drift,Math.abs((e2+e4)/E0-1));peak=Math.max(peak,eu/E0);let o=(obs/n-mean*A2)/A2;err=Math.max(err,Math.abs(obs-pred)/(n*A2));if(t<=10){early+=o*o;ne++}if(t>=40){late+=o*o;nl++}return [eu,flux]}
 [oldEu,oldFlux]=measure(0);force();
 let integ=0,eu0=oldEu;
 for(let k=1;k<=Math.round(T/dt);k++){for(let i=0;i<n;i++){v[i]+=.5*dt*a[i];p[i]+=.5*dt*b[i];w[i]+=dt*v[i];u[i]+=dt*p[i]}force();for(let i=0;i<n;i++){v[i]+=.5*dt*a[i];p[i]+=.5*dt*b[i]}let flux=0;for(let i=0;i<n;i++)flux+=u[i]**2*w[i]*v[i];integ+=.5*dt*(oldFlux+flux);oldFlux=flux;if(k%Math.round(.2/dt)===0){let [eu]=measure(k*dt);fluxErr=Math.max(fluxErr,Math.abs(eu-eu0-integ)/E0)}}
 return {name,rate,phaseMode,eps,dt,n,scale,drift,err,early:Math.sqrt(early/ne),late:Math.sqrt(late/nl),peak,fluxErr}
}
for(let name of Object.keys(profiles))for(let rate of [0,.25,.75])for(let phase of [0,1])rows.push(trial(name,rate,phase,0.003));
for(let name of ["flat","linear","golden","power"])rows.push(trial(name,0,0,0));
for(let name of ["golden","linear","random"])rows.push(trial(name,.75,0,.003,.01));
const continuous=[];
for(let name of ["linear","golden","power"]){let f=profiles[name],M=4096, A=Array.from({length:M},(_,i)=>f((i+.5)/M)),scale=(A.reduce((s,a)=>s+a**4,0)/M)**(-.25);A=A.map(a=>a*scale);let s2=A.reduce((s,a)=>s+a*a,0)/M;let samples=[];for(let t of [1,5,10,20,40,80,160]){let val=0;for(let a of A){let z=0;for(let j=0;j<c.length;j++)z+=c[j]*Math.cos((j+1)*Om*a*t);val+=a*a*z}samples.push([t,val/(M*s2)])}continuous.push({name,samples})}
if(rows.some(r=>r.drift>.005||r.fluxErr>.001))throw Error(JSON.stringify(rows.filter(r=>r.drift>.005||r.fluxErr>.001)));
if(rows.filter(r=>r.eps===0).some(r=>r.err>.007))throw Error("uncoupled exact mismatch");
return {K,mean,Om,rows,continuous}
}
console.log(JSON.stringify(run()));
~~~

Receipt:
~~~json
{
  "K": 1.8540746773013717,
  "mean": 0.4569465810444635,
  "Om": 1.6944261695879583,
  "rows": [
    {
      "name": "flat",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9999969374232278,
      "drift": 0.00013333643790647276,
      "err": 0.0026898986694526114,
      "early": 0.35569509315193715,
      "late": 0.35350682665607225,
      "peak": 0.00492173267663908,
      "fluxErr": 0.000001051044048988592
    },
    {
      "name": "flat",
      "rate": 0,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9999976406778006,
      "drift": 0.000007700986601966164,
      "err": 0.0011634701235154349,
      "early": 0.015855169710049258,
      "late": 0.016367184823626695,
      "peak": 0.002725959671613148,
      "fluxErr": 2.816138743033658e-7
    },
    {
      "name": "flat",
      "rate": 0.25,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.999996763246763,
      "drift": 0.00013330641424003087,
      "err": 0.40286052696454494,
      "early": 0.3556964585107447,
      "late": 0.26425715768672975,
      "peak": 0.5153289036829934,
      "fluxErr": 0.00008287684901520098
    },
    {
      "name": "flat",
      "rate": 0.25,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9725380529019954,
      "drift": 0.00001075762161384386,
      "err": 0.17157869569510614,
      "early": 0.04867650971356614,
      "late": 0.09115731889393576,
      "peak": 0.18354642340442637,
      "fluxErr": 0.000017882129073970576
    },
    {
      "name": "flat",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9999953698361372,
      "drift": 0.00013331958367390762,
      "err": 0.6448599850284591,
      "early": 0.3556998710769179,
      "late": 0.27120936481711944,
      "peak": 0.5868316787504854,
      "fluxErr": 0.00008155125828113174
    },
    {
      "name": "flat",
      "rate": 0.75,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.7856414664417024,
      "drift": 0.00010830387294280541,
      "err": 0.23826701392308133,
      "early": 0.14336679682566497,
      "late": 0.14071911098743262,
      "peak": 0.0029583528789808816,
      "fluxErr": 4.1311527777809776e-7
    },
    {
      "name": "linear",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9320448904687102,
      "drift": 0.0001574635612243691,
      "err": 0.0011650470312948736,
      "early": 0.1916335957895533,
      "late": 0.009485807986085537,
      "peak": 0.0027176271310095875,
      "fluxErr": 2.846664110887735e-7
    },
    {
      "name": "linear",
      "rate": 0,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9320454574234287,
      "drift": 0.000021284586853465015,
      "err": 0.0010163395710130773,
      "early": 0.02982965369189775,
      "late": 0.035930076756936484,
      "peak": 0.0023045891212688015,
      "fluxErr": 2.8336120345929736e-7
    },
    {
      "name": "linear",
      "rate": 0.25,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9319192346371652,
      "drift": 0.00015752227332266333,
      "err": 0.16612242621537532,
      "early": 0.19148274637046925,
      "late": 0.09908005803874988,
      "peak": 0.2814540877374864,
      "fluxErr": 0.000032024155512178076
    },
    {
      "name": "linear",
      "rate": 0.25,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9076971538001919,
      "drift": 0.000020048079383272466,
      "err": 0.1856676365945264,
      "early": 0.04873590069855377,
      "late": 0.07817330608013488,
      "peak": 0.15614380063760472,
      "fluxErr": 0.000018759096148651677
    },
    {
      "name": "linear",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9309145987493006,
      "drift": 0.0001584492450915631,
      "err": 0.24239502747096733,
      "early": 0.19158901058211156,
      "late": 0.12664027066514355,
      "peak": 0.47243126661510176,
      "fluxErr": 0.00003038684379169654
    },
    {
      "name": "linear",
      "rate": 0.75,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.7404405762065152,
      "drift": 0.00010883070465184108,
      "err": 0.2575211701638794,
      "early": 0.14285075363404676,
      "late": 0.14007963546916832,
      "peak": 0.003176550292237276,
      "fluxErr": 6.303529022240982e-7
    },
    {
      "name": "golden",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.870378707626069,
      "drift": 0.00017028102205662865,
      "err": 0.000978665336789856,
      "early": 0.17293962236867066,
      "late": 0.006933604815656695,
      "peak": 0.002196632089049112,
      "fluxErr": 2.456915721956235e-7
    },
    {
      "name": "golden",
      "rate": 0,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.870379144171332,
      "drift": 0.000023979571575960534,
      "err": 0.0011427913537707924,
      "early": 0.026565574592387127,
      "late": 0.03185108652940086,
      "peak": 0.0020182664956941115,
      "fluxErr": 2.6318052272905623e-7
    },
    {
      "name": "golden",
      "rate": 0.25,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8702189833085943,
      "drift": 0.00017039553958397846,
      "err": 0.1496930722782294,
      "early": 0.17280343625012196,
      "late": 0.08787411516633278,
      "peak": 0.25547888344308395,
      "fluxErr": 0.00003210000977410532
    },
    {
      "name": "golden",
      "rate": 0.25,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.848545340884963,
      "drift": 0.000028424202687116207,
      "err": 0.18983613136354865,
      "early": 0.056056414015773985,
      "late": 0.06614239964560839,
      "peak": 0.12379701587171996,
      "fluxErr": 0.000018890799279830395
    },
    {
      "name": "golden",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8689422460991632,
      "drift": 0.00017201019800938688,
      "err": 0.187087504475459,
      "early": 0.17269966446543628,
      "late": 0.10365439530820976,
      "peak": 0.3544737440796504,
      "fluxErr": 0.00003359311461204051
    },
    {
      "name": "golden",
      "rate": 0.75,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.6974926380194615,
      "drift": 0.00010722726185208309,
      "err": 0.2694955411751366,
      "early": 0.14174203271754066,
      "late": 0.13586935243045184,
      "peak": 0.00260992401080024,
      "fluxErr": 6.68304416354213e-7
    },
    {
      "name": "power",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8495212297414493,
      "drift": 0.00020025455805106063,
      "err": 0.0010537559077988968,
      "early": 0.15914406882271706,
      "late": 0.011454659570125428,
      "peak": 0.0019484036346284416,
      "fluxErr": 2.5087252535820406e-7
    },
    {
      "name": "power",
      "rate": 0,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8495216153558542,
      "drift": 0.00003175449121406437,
      "err": 0.0013510813602893843,
      "early": 0.02732826477961491,
      "late": 0.04766521933898715,
      "peak": 0.001988057080549692,
      "fluxErr": 3.4410026846605143e-7
    },
    {
      "name": "power",
      "rate": 0.25,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8493067470314836,
      "drift": 0.00020039635587965066,
      "err": 0.1390881809610127,
      "early": 0.15895122774564494,
      "late": 0.07164313684992243,
      "peak": 0.23563449015642515,
      "fluxErr": 0.000037520323819928425
    },
    {
      "name": "power",
      "rate": 0.25,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8298459451608198,
      "drift": 0.00004783178556500012,
      "err": 0.17362018804214605,
      "early": 0.06271433276150352,
      "late": 0.06252320096682644,
      "peak": 0.11580644357803527,
      "fluxErr": 0.000019800280201306975
    },
    {
      "name": "power",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8475928402071039,
      "drift": 0.00020246347655594743,
      "err": 0.16290096754412225,
      "early": 0.1585591655907616,
      "late": 0.0866880070564672,
      "peak": 0.29171459285096474,
      "fluxErr": 0.000025347474410630788
    },
    {
      "name": "power",
      "rate": 0.75,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.6919424677901819,
      "drift": 0.00010412853995500626,
      "err": 0.26132020183062715,
      "early": 0.14068934766526298,
      "late": 0.12667343028955244,
      "peak": 0.007388757938131107,
      "fluxErr": 0.0000015330549416429917
    },
    {
      "name": "random",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9567471990690425,
      "drift": 0.00015873540860744662,
      "err": 0.001135461047629263,
      "early": 0.18920708735955552,
      "late": 0.025096275327430417,
      "peak": 0.002546157886484301,
      "fluxErr": 2.969430432861464e-7
    },
    {
      "name": "random",
      "rate": 0,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.940010149904525,
      "drift": 0.000019146077157916608,
      "err": 0.001164780361290696,
      "early": 0.05377395964321448,
      "late": 0.0336522333084462,
      "peak": 0.0022307906178962622,
      "fluxErr": 2.656850320017709e-7
    },
    {
      "name": "random",
      "rate": 0.25,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9534423863035089,
      "drift": 0.00016050256705590904,
      "err": 0.17674666887913884,
      "early": 0.18197410703107111,
      "late": 0.07056104770978805,
      "peak": 0.20469002403349165,
      "fluxErr": 0.000023611239803544848
    },
    {
      "name": "random",
      "rate": 0.25,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9126725976988854,
      "drift": 0.000021710541596164923,
      "err": 0.15812185722074915,
      "early": 0.05150334449297693,
      "late": 0.06064115882808517,
      "peak": 0.09851356017368468,
      "fluxErr": 0.000010289117331724329
    },
    {
      "name": "random",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.927429958963705,
      "drift": 0.00019320234805697556,
      "err": 0.43497029598254244,
      "early": 0.2684447998025912,
      "late": 0.1347998447148625,
      "peak": 0.41507388149324687,
      "fluxErr": 0.000041228393083403425
    },
    {
      "name": "random",
      "rate": 0.75,
      "phaseMode": 1,
      "eps": 0.003,
      "dt": 0.02,
      "n": 128,
      "scale": 0.7287017856096245,
      "drift": 0.00012712906524137146,
      "err": 0.2663826252820064,
      "early": 0.12714769452925126,
      "late": 0.11572394311358777,
      "peak": 0.005064732690746877,
      "fluxErr": 0.0000010518442094186939
    },
    {
      "name": "flat",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0,
      "dt": 0.02,
      "n": 128,
      "scale": 1,
      "drift": 0.00013333852004060454,
      "err": 0.00044667537885678676,
      "early": 0.35570111581603603,
      "late": 0.35421174672522654,
      "peak": 0,
      "fluxErr": 0
    },
    {
      "name": "linear",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0,
      "dt": 0.02,
      "n": 128,
      "scale": 0.9320471513573103,
      "drift": 0.00015746530038962536,
      "err": 0.000029113823641959344,
      "early": 0.1916339409153686,
      "late": 0.009453561392545445,
      "peak": 0,
      "fluxErr": 0
    },
    {
      "name": "golden",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8703803893562712,
      "drift": 0.00017028258052520506,
      "err": 0.00002724303576720461,
      "early": 0.17293929097891023,
      "late": 0.0069103455520014125,
      "peak": 0,
      "fluxErr": 0
    },
    {
      "name": "power",
      "rate": 0,
      "phaseMode": 0,
      "eps": 0,
      "dt": 0.02,
      "n": 128,
      "scale": 0.8495227014059732,
      "drift": 0.00020025616425733972,
      "err": 0.00003065045790572175,
      "early": 0.1591440555050981,
      "late": 0.011495939646256769,
      "peak": 0,
      "fluxErr": 0
    },
    {
      "name": "golden",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.01,
      "n": 128,
      "scale": 0.8689422460991632,
      "drift": 0.000042999970427670675,
      "err": 0.1870718464680414,
      "early": 0.17270100333202734,
      "late": 0.10363951258220737,
      "peak": 0.3544434736699897,
      "fluxErr": 0.000008399112316315183
    },
    {
      "name": "linear",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.01,
      "n": 128,
      "scale": 0.9309145987493006,
      "drift": 0.00003961122456985766,
      "err": 0.2423046216138064,
      "early": 0.19159082235834798,
      "late": 0.12662059102513842,
      "peak": 0.4724237355277071,
      "fluxErr": 0.0000075916012440835345
    },
    {
      "name": "random",
      "rate": 0.75,
      "phaseMode": 0,
      "eps": 0.003,
      "dt": 0.01,
      "n": 128,
      "scale": 0.927429958963705,
      "drift": 0.00004829802105266179,
      "err": 0.43497114050277647,
      "early": 0.26844228453331176,
      "late": 0.13479676078506814,
      "peak": 0.4149821232109285,
      "fluxErr": 0.000010303985380655245
    }
  ],
  "continuous": [
    {
      "name": "linear",
      "samples": [
        [
          1,
          -0.11108763628085988
        ],
        [
          5,
          -0.11881964702747612
        ],
        [
          10,
          -0.010995437703565572
        ],
        [
          20,
          0.009553846094529977
        ],
        [
          40,
          0.008504372212221103
        ],
        [
          80,
          0.007120355732761753
        ],
        [
          160,
          0.003541045948285882
        ]
      ]
    },
    {
      "name": "golden",
      "samples": [
        [
          1,
          -0.11360243294024341
        ],
        [
          5,
          -0.017753431113479747
        ],
        [
          10,
          -0.05050196848772925
        ],
        [
          20,
          -0.007880720071714259
        ],
        [
          40,
          0.016251262929641425
        ],
        [
          80,
          0.005185676474779723
        ],
        [
          160,
          -0.004208402000877961
        ]
      ]
    },
    {
      "name": "power",
      "samples": [
        [
          1,
          -0.12185184793240621
        ],
        [
          5,
          0.06629135626149106
        ],
        [
          10,
          0.00023388936416186468
        ],
        [
          20,
          0.03735189864871097
        ],
        [
          40,
          -0.01085019066949239
        ],
        [
          80,
          0.00874280382786749
        ],
        [
          160,
          0.00624879925335537
        ]
      ]
    }
  ]
}
~~~

Manager handoff / RESUME HERE: independent audit of Fourier normalization, spectral pushforward, endpoint variation, and energy split; do not repeat SC35 envelope sweeps. Test a genuinely autonomous route to a stationary amplitude/energy distribution with local energy transport (rather than initial-condition-induced phase mixing) only if distinct from other lanes; compare conserved-energy microcanonical prediction to spatial correlations. No user notification warranted: model-specific result consistent with known physics, not a decisive falsification of the overarching hypothesis.