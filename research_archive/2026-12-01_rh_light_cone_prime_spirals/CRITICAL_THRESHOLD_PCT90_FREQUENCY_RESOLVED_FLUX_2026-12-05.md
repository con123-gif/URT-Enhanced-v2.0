# PCT90 — frequency-resolved conserved outgoing flux
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact continuous flux identity and finite numerical simulations; P1/G1 OPEN. Manager handoff M90/PCT90. Preflight AGENTS, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, board M90, prior PCT89 commit 162992a8d7056b3a2f902d786a9e3a95917c2316 and directory index. Latest completed CI summary 4052a2cd run 47517554337 predates this work. Prior PCT72 time-domain flux and PCT89 snapshot cosine ledger distinguished by this run's temporal cross-spectrum of the local continuity current. Full auxiliary notes, registry and older transcripts not exhaustively read; no Cathedral gate change. No claim of literature novelty.

Hypothesis: autonomous geometric recoil may bypass a physical propagation threshold by converting high-frequency ring energy into outgoing low-frequency waves. Same reciprocal positive Hamiltonian as PCT89. Ring mode pairs have collinear initial q and p (random orientation and oscillator phase), so J=0 for mobile and locked controls with identical initial energy, unlike prior random traveling preparation. High-only initial harmonics 3 and 4 (bare frequencies above narrow lead edge); one broadband comparison. The contact spring is initially present, so coupling-induced linear transients can create low-frequency flux even in locked controls. No prime or zeta input. Two leads have equal low-frequency impedance .25 but edges 8 and 1.6. Cuts 12 and 40, L=440, T=81.92; units nondimensional, physical angular frequencies scale by chosen inverse time unit. Random material and power-law controls; disconnected and fixed-L timestep refinement. This tests prepared high-mode conversion, not universal spectral selection.

Exact local continuity: for bond between j-1 and j, force F=k(x[j-1]-x[j]), mean velocity V=(v[j-1]+v[j])/2. Far energy is kinetic plus internal springs plus half crossing spring, so dE_far/dt=FV by Newton's equations. For harmonic traveling solution x_j=Re[A exp(i(qj-omega t))], average flux is k omega |A|² sin(q)/2, and dispersion omega²=4k/mu sin²(q/2). Above edge there is no real q; decaying harmonic solution has zero time-averaged transmitted power, but finite transient/storage terms need not vanish. For discrete midpoint samples, Parseval gives signed energy in each temporal bin as dt/N times Re(Fhat Vhat*) with multiplicity 2 except DC/Nyquist. Sum exactly matches discrete midpoint current integral, not a positive energy density; finite window mixes frequencies, above-edge signed bins are not proof of super-band propagation. Check against independently calculated far energy and between cuts. The physical linear lead edge is determined by k/mu and does not involve 1/2 or arithmetic. The nonlinear ring is not guaranteed to produce any fixed output spectrum. Mobile vs locked initial conditions match; locked torque is external, so only mobile J is a conserved charge. At fixed finite time normalized recoil-specific changes may scale as A² as in PCT89; no asymptotic claim.

Executed JavaScript Float64 velocity-Verlet and independent radix-2 Fourier cross-spectrum in tool runtime. 30 simulations; all assertions passed. Diagnostics {"energy":0.0021638499606063677,"J":6.461844948013606e-16,"tail":3.912168504544822e-114,"parseval":4.440892098500626e-16,"continuity":0.00009785421928670823,"refine":0.0000011776707433993998}. For each row compare both cuts' signed band flux and local continuity below; different cuts are at different propagation delays and finite windows, not a steady scattering coefficient. No independent CI replay or laboratory validation. Selected coefficients, finite modes, prepared high-only seed and limited random controls are limitations. No substantial fundamental discovery or broad RH falsification; no notification. Manager audit: verify initial charge equality, exact current sign, cross-spectrum normalization, leakage/near-field distinction; next test isolate genuine frequency conversion via a dressed high-mode initial state (no contact quench) and independent time/frequency windows; do not identify generic band edge with RH. Prior schedules and evidence preserved.

## Replay (JavaScript, no dependencies)
~~~javascript
function experiment(){
const pi=Math.PI,L=440,T=81.92,cuts=[12,40],n=4;
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296;};}
function fft(a){let N=a.length,r=Float64Array.from(a),im=new Float64Array(N);
for(let i=1,j=0;i<N;i++){let bit=N>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j){let t=r[i];r[i]=r[j];r[j]=t;}}
for(let len=2;len<=N;len*=2){let t=-2*pi/len;for(let i=0;i<N;i+=len)for(let j=0;j<len/2;j++){let u=i+j,v=u+len/2,c=Math.cos(t*j),s=Math.sin(t*j),x=c*r[v]-s*im[v],y=s*r[v]+c*im[v];r[v]=r[u]-x;im[v]=im[u]-y;r[u]+=x;im[u]+=y;}}return [r,im];}
function run(w,seed,A,mobile,k,mu,dt=.02,K=.7,high=true){
let N=Math.round(T/dt),r=rng(seed),q=new Float64Array(8),p=new Float64Array(8),x=new Float64Array(L),v=new Float64Array(L),aq=new Float64Array(8),ax=new Float64Array(L),b=new Float64Array(8),fs=cuts.map(()=>new Float64Array(N)),vs=cuts.map(()=>new Float64Array(N));
let th=0,om=0,y=0,z=0,at=0,ay=0;
for(let j=0;j<n;j++){let angle=2*pi*r(),phase=2*pi*r(),amp=high&&j<2?0:A;q[j]=amp*Math.cos(phase)*Math.cos(angle)/w[j];q[j+n]=amp*Math.cos(phase)*Math.sin(angle)/w[j];p[j]=amp*Math.sin(phase)*Math.cos(angle);p[j+n]=amp*Math.sin(phase)*Math.sin(angle);}
function J(){let a=om;for(let j=0;j<n;j++)a+=(j+1)*(q[j]*p[j+n]-q[j+n]*p[j]);return a;}
function accel(){let U=0,d=0;for(let j=0;j<n;j++){let t=(j+1)*th;b[j]=Math.SQRT2*Math.cos(t);b[j+n]=Math.SQRT2*Math.sin(t);U+=q[j]*b[j]+q[j+n]*b[j+n];d+=(j+1)*(-q[j]*b[j+n]+q[j+n]*b[j]);}let f=K*(y-U);for(let i=0;i<8;i++)aq[i]=-(w[i%4]**2)*q[i]+f*b[i];at=mobile?f*d:0;ay=-.8*y-f+k*(x[0]-y);ax[0]=k*(y-2*x[0]+x[1])/mu;for(let i=1;i<L-1;i++)ax[i]=k*(x[i-1]-2*x[i]+x[i+1])/mu;ax[L-1]=k*(x[L-2]-x[L-1])/mu;}
function ledger(){let E=(om*om+z*z+.8*y*y)/2,U=0,far=[0,0],low=0;for(let i=0;i<8;i++){let e=(p[i]**2+w[i%4]**2*q[i]**2)/2;E+=e;if(i%4<2)low+=e;U+=q[i]*b[i];}E+=K*(y-U)**2/2+k*(x[0]-y)**2/2;for(let i=0;i<L;i++){let e=mu*v[i]**2/2,h=i?k*(x[i]-x[i-1])**2/2:0;E+=e+h;for(let c=0;c<cuts.length;c++){if(i>=cuts[c])far[c]+=e;if(i>cuts[c])far[c]+=h;if(i===cuts[c])far[c]+=h/2;}}return {E,far,low};}
accel();let E0=ledger().E,J0=J(),err=0,je=0,tail=0;
for(let t=0;t<N;t++){let old=cuts.map(c=>x[c-1]-x[c]);for(let i=0;i<8;i++){p[i]+=.5*dt*aq[i];q[i]+=dt*p[i];}for(let i=0;i<L;i++){v[i]+=.5*dt*ax[i];x[i]+=dt*v[i];}for(let c=0;c<cuts.length;c++){let j=cuts[c];fs[c][t]=k*(old[c]+x[j-1]-x[j])/2;vs[c][t]=(v[j-1]+v[j])/2;}
om+=.5*dt*at;th+=dt*om;z+=.5*dt*ay;y+=dt*z;accel();for(let i=0;i<8;i++)p[i]+=.5*dt*aq[i];for(let i=0;i<L;i++)v[i]+=.5*dt*ax[i];om+=.5*dt*at;z+=.5*dt*ay;
if(t%32===0||t===N-1){err=Math.max(err,Math.abs(ledger().E/E0-1));je=Math.max(je,Math.abs(J()-J0));tail=Math.max(tail,(mu*v[L-1]**2+k*(x[L-1]-x[L-2])**2)/(2*E0));}}
let end=ledger(),flux=cuts.map((_,c)=>{let direct=0;for(let i=0;i<N;i++)direct+=dt*fs[c][i]*vs[c][i]/E0;let [fr,fi]=fft(fs[c]),[vr,vi]=fft(vs[c]);let low=0,mid=0,hi=0,total=0;for(let j=0;j<=N/2;j++){let wj=2*pi*j/T,e=dt/N/E0*(j===0||j===N/2?1:2)*(fr[j]*vr[j]+fi[j]*vi[j]);total+=e;if(wj<1.6)low+=e;else if(wj<1.8)mid+=e;else hi+=e;}return {direct,low,mid,hi,total,parseval:Math.abs(total-direct),continuity:Math.abs(direct-end.far[c]/E0),far:end.far[c]/E0};});
if(err>.004||tail>1e-7||(mobile&&je>1e-9)||flux.some(f=>f.parseval>1e-11||f.continuity>.001))throw Error(JSON.stringify({err,tail,je,flux}));
return {seed,A,mobile,k,mu,dt,high,E0,err,je,tail,theta:th,ringLow:end.low/E0,flux};}
let base=Array.from({length:4},(_,i)=>Math.sqrt(.6*(i+1)**2+.04*(i+1)**4)),power=base.map((_,i)=>.8*(i+1)**1.5),r=rng(901205),random=base.map(x=>x*(.8+.4*r())),rows=[];
function add(name,w,seed,A,m,k,mu,dt=.02,K=.7,high=true){let x=run(w,seed,A,m,k,mu,dt,K,high);rows.push({name,...x});return x;}
for(let seed of [1,2,3,4])for(let m of [true,false]){add("wide",base,seed,.25,m,1,.0625);add("narrow",base,seed,.25,m,.2,.3125);}
for(let [name,w] of [["power",power],["random",random]])for(let m of [true,false])add(name,w,1,.25,m,.2,.3125);
for(let A of [.04,.02,.01])for(let m of [true,false])add("small",base,1,A,m,.2,.3125);
add("refine",base,1,.25,true,.2,.3125,.01);
add("disconnect",base,1,.25,true,.2,.3125,.02,0);
for(let m of [true,false])add("broadband",base,1,.25,m,.2,.3125,.02,.7,false);
let max=(f)=>Math.max(...rows.map(f)),diag={energy:max(x=>x.err),J:max(x=>x.mobile?x.je:0),tail:max(x=>x.tail),parseval:max(x=>Math.max(...x.flux.map(y=>y.parseval))),continuity:max(x=>Math.max(...x.flux.map(y=>y.continuity)))};
let a=rows.find(x=>x.name==="narrow"&&x.seed===1&&x.mobile),b=rows.find(x=>x.name==="refine");diag.refine=Math.max(...a.flux.map((f,i)=>Math.abs(f.direct-b.flux[i].direct)));
let d=rows.find(x=>x.name==="disconnect");if(diag.refine>.001||d.flux.some(f=>Math.abs(f.total)>1e-14))throw Error(JSON.stringify(diag));
return {base,power,random,diag,rows};}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Numerical receipt
~~~json
{
  "base": [
    0.8,
    1.7435595774162693,
    2.939387691339814,
    4.454211490264018
  ],
  "power": [
    0.8,
    2.2627416997969525,
    4.156921938165306,
    6.4
  ],
  "random": [
    0.8000809800997377,
    2.0680365787307164,
    2.7490420307427734,
    3.566766461050279
  ],
  "diag": {
    "energy": 0.0021638499606063677,
    "J": 6.461844948013606e-16,
    "tail": 3.912168504544822e-114,
    "parseval": 4.440892098500626e-16,
    "continuity": 0.00009785421928670823,
    "refine": 0.0000011776707433993998
  },
  "rows": [
    {
      "name": "wide",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.06530422048219549,
      "err": 0.0010588689064876533,
      "je": 1.5092094240998222e-16,
      "tail": 1.2071687254492082e-114,
      "theta": -0.0011811372312864566,
      "ringLow": 0.0492691809224702,
      "flux": [
        {
          "direct": 0.12608418552612208,
          "low": 0.002143616371803344,
          "mid": 0.000036112819394284604,
          "hi": 0.12390445633492414,
          "total": 0.12608418552612222,
          "parseval": 1.3877787807814457e-16,
          "continuity": 0.00006422270943118313,
          "far": 0.12614840823555326
        },
        {
          "direct": 0.11545756666822579,
          "low": 0.002248927146611174,
          "mid": 0.00006787768079010345,
          "hi": 0.1131407618408246,
          "total": 0.11545756666822587,
          "parseval": 8.326672684688674e-17,
          "continuity": 0.00005841972256019623,
          "far": 0.11551598639078599
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06530422048219549,
      "err": 0.001098592517232877,
      "je": 2.7929047963226594e-16,
      "tail": 0,
      "theta": 0.05414822308785944,
      "ringLow": 0.0932166572988352,
      "flux": [
        {
          "direct": 0.0021088432724027844,
          "low": 0.002108635557490941,
          "mid": -2.1848515348686493e-8,
          "hi": 2.2956342719061364e-7,
          "total": 0.002108843272402777,
          "parseval": 7.37257477290143e-18,
          "continuity": 1.737927763363449e-7,
          "far": 0.0021090170651791207
        },
        {
          "direct": 0.00033134330227120714,
          "low": 0.0003239498768539167,
          "mid": 0.000003481359356612112,
          "hi": 0.000003912066060678496,
          "total": 0.0003313433022712078,
          "parseval": 6.505213034913027e-19,
          "continuity": 1.834465497194647e-8,
          "far": 0.0003313616469261791
        }
      ]
    },
    {
      "name": "wide",
      "seed": 1,
      "A": 0.25,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.06530422048219549,
      "err": 0.001024301915505843,
      "je": 0.03734665428139923,
      "tail": 1.2082913129978857e-114,
      "theta": 0,
      "ringLow": 0.011558908947709194,
      "flux": [
        {
          "direct": 0.13747370491269717,
          "low": 0.002193516819976943,
          "mid": 0.00005289967052979263,
          "hi": 0.1352272884221902,
          "total": 0.13747370491269695,
          "parseval": 2.220446049250313e-16,
          "continuity": 0.0000654857253015173,
          "far": 0.1375391906379987
        },
        {
          "direct": 0.12542940970924837,
          "low": 0.002416748140727329,
          "mid": 0.00016587806569843443,
          "hi": 0.1228467835028223,
          "total": 0.12542940970924832,
          "parseval": 5.551115123125783e-17,
          "continuity": 0.00005965182541212144,
          "far": 0.1254890615346605
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 1,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06530422048219549,
      "err": 0.0010558229501935745,
      "je": 0.04016136465098079,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.023430852878939326,
      "flux": [
        {
          "direct": 0.0021860114057860635,
          "low": 0.0021846734129749917,
          "mid": 7.988691730753092e-7,
          "hi": 5.391236380015244e-7,
          "total": 0.00218601140578608,
          "parseval": 1.6479873021779667e-17,
          "continuity": 1.8029354720890817e-7,
          "far": 0.0021861916993332724
        },
        {
          "direct": 0.0003364870828763845,
          "low": 0.00032898026424943574,
          "mid": 0.000003530212349699498,
          "hi": 0.000003976606277249161,
          "total": 0.00033648708287638393,
          "parseval": 5.963111948670274e-19,
          "continuity": 1.8617209444427366e-8,
          "far": 0.00033650570008582895
        }
      ]
    },
    {
      "name": "wide",
      "seed": 2,
      "A": 0.25,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.0630536056235599,
      "err": 0.001193550432438184,
      "je": 7.849623728795052e-17,
      "tail": 6.711490742761822e-115,
      "theta": -0.07489518781278828,
      "ringLow": 0.003899722663630124,
      "flux": [
        {
          "direct": 0.009625425352762885,
          "low": 0.00013180580817559627,
          "mid": 7.157233371818888e-7,
          "hi": 0.009492903821250096,
          "total": 0.009625425352762874,
          "parseval": 1.0408340855860843e-17,
          "continuity": 0.000005311736405104461,
          "far": 0.00963073708916799
        },
        {
          "direct": 0.009001477562624611,
          "low": 0.00013946032210459413,
          "mid": 0.0000025023017224070335,
          "hi": 0.008859514938797632,
          "total": 0.009001477562624633,
          "parseval": 2.2551405187698492e-17,
          "continuity": 0.000004904404715108668,
          "far": 0.00900638196733972
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 2,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.0630536056235599,
      "err": 0.0011949053604040083,
      "je": 1.4181364416110398e-16,
      "tail": 0,
      "theta": -0.07760307735664901,
      "ringLow": 0.006659194630313911,
      "flux": [
        {
          "direct": 0.00009144920746539842,
          "low": 0.00009101863325810474,
          "mid": 1.9045717683403853e-7,
          "hi": 2.4011703045981346e-7,
          "total": 0.00009144920746539898,
          "parseval": 5.692061405548898e-19,
          "continuity": 7.289493313681521e-9,
          "far": 0.0000914564969587121
        },
        {
          "direct": 0.000014114297622837307,
          "low": 0.00001366465619525507,
          "mid": 1.6928552648685693e-7,
          "hi": 2.803559010953786e-7,
          "total": 0.000014114297622837294,
          "parseval": 1.3552527156068805e-20,
          "continuity": 9.453393954107542e-10,
          "far": 0.000014115242962232718
        }
      ]
    },
    {
      "name": "wide",
      "seed": 2,
      "A": 0.25,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.0630536056235599,
      "err": 0.0012040173981747726,
      "je": 0.026834101906390434,
      "tail": 6.735915621282378e-115,
      "theta": 0,
      "ringLow": 0.000666113312163652,
      "flux": [
        {
          "direct": 0.009079395669174475,
          "low": 0.00010786751431927832,
          "mid": 0.000006666975804572466,
          "hi": 0.008964861179050664,
          "total": 0.009079395669174515,
          "parseval": 3.9898639947466563e-17,
          "continuity": 0.000006108779895900793,
          "far": 0.009085504449070376
        },
        {
          "direct": 0.008291670476091953,
          "low": 0.0001073045150246109,
          "mid": 0.000007041498084678566,
          "hi": 0.008177324462982678,
          "total": 0.008291670476091969,
          "parseval": 1.5612511283791264e-17,
          "continuity": 0.000005530538622827014,
          "far": 0.00829720101471478
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 2,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.0630536056235599,
      "err": 0.0012064290484290474,
      "je": 0.02704372548799751,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.0014363942344658921,
      "flux": [
        {
          "direct": 0.00009865385360894466,
          "low": 0.00009853061891246043,
          "mid": 4.7235080419397185e-8,
          "hi": 7.599961606468063e-8,
          "total": 0.0000986538536089446,
          "parseval": 5.421010862427522e-20,
          "continuity": 8.184479822494727e-9,
          "far": 0.00009866203808876715
        },
        {
          "direct": 0.000014226014526003183,
          "low": 0.000013614942667764577,
          "mid": 2.1069531853063862e-7,
          "hi": 4.0037653970796007e-7,
          "total": 0.000014226014526003127,
          "parseval": 5.590417451878382e-20,
          "continuity": 9.844888272065802e-10,
          "far": 0.00001422699901483039
        }
      ]
    },
    {
      "name": "wide",
      "seed": 3,
      "A": 0.25,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.0626335734678981,
      "err": 0.0006343239811851253,
      "je": 2.732189474663471e-16,
      "tail": 1.0018672177883041e-115,
      "theta": 0.04635484539279707,
      "ringLow": 0.010189685058644829,
      "flux": [
        {
          "direct": 0.09118728060085404,
          "low": 0.001076205571477321,
          "mid": 0.000015137576380606889,
          "hi": 0.0900959374529959,
          "total": 0.09118728060085382,
          "parseval": 2.220446049250313e-16,
          "continuity": 0.00005511483136046158,
          "far": 0.0912423954322145
        },
        {
          "direct": 0.083613939383254,
          "low": 0.0012015770388299765,
          "mid": 0.00003263683454910237,
          "hi": 0.0823797255098747,
          "total": 0.08361393938325377,
          "parseval": 2.220446049250313e-16,
          "continuity": 0.000050676749844158486,
          "far": 0.08366461613309815
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 3,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.0626335734678981,
      "err": 0.0006729282740517428,
      "je": 5.26488574958961e-16,
      "tail": 0,
      "theta": 0.04919092890532993,
      "ringLow": 0.02336822434702678,
      "flux": [
        {
          "direct": 0.0010209042831423086,
          "low": 0.0010206771299680554,
          "mid": 2.182929839163727e-8,
          "hi": 2.0532387585885802e-7,
          "total": 0.0010209042831423102,
          "parseval": 1.5178830414797062e-18,
          "continuity": 8.487657101739939e-8,
          "far": 0.001020989159713326
        },
        {
          "direct": 0.00011810257553418799,
          "low": 0.00011558735702126416,
          "mid": 0.0000011980760171529887,
          "hi": 0.0000013171424957708882,
          "total": 0.00011810257553418787,
          "parseval": 1.2197274440461925e-19,
          "continuity": 6.568714515991169e-9,
          "far": 0.00011810914424870398
        }
      ]
    },
    {
      "name": "wide",
      "seed": 3,
      "A": 0.25,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.0626335734678981,
      "err": 0.0006347737722762758,
      "je": 0.05226653458897032,
      "tail": 1.0010144436907475e-115,
      "theta": 0,
      "ringLow": 0.012146419266858659,
      "flux": [
        {
          "direct": 0.11137919576047683,
          "low": 0.0007467352688216789,
          "mid": 0.00002254391642315581,
          "hi": 0.1106099165752324,
          "total": 0.11137919576047724,
          "parseval": 4.0245584642661925e-16,
          "continuity": 0.00006012115775412552,
          "far": 0.11143931691823096
        },
        {
          "direct": 0.10107465639446467,
          "low": 0.0008638294047327638,
          "mid": 0.00007288028134543766,
          "hi": 0.10013794670838691,
          "total": 0.10107465639446511,
          "parseval": 4.440892098500626e-16,
          "continuity": 0.000054639984989876544,
          "far": 0.10112929637945454
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 3,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.0626335734678981,
      "err": 0.000689207175209483,
      "je": 0.05516873237373332,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.01689275631645922,
      "flux": [
        {
          "direct": 0.0007655215515998684,
          "low": 0.0007650496019116843,
          "mid": 2.851382969010227e-7,
          "hi": 1.868113912825457e-7,
          "total": 0.0007655215515998671,
          "parseval": 1.3010426069826053e-18,
          "continuity": 6.326097237306823e-8,
          "far": 0.0007655848125722415
        },
        {
          "direct": 0.00011514436837810751,
          "low": 0.00011263953653316203,
          "mid": 0.0000012031671581408815,
          "hi": 0.0000013016646868045434,
          "total": 0.00011514436837810761,
          "parseval": 9.486769009248164e-20,
          "continuity": 6.4340472556701205e-9,
          "far": 0.00011515080242536318
        }
      ]
    },
    {
      "name": "wide",
      "seed": 4,
      "A": 0.25,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.06683213226003012,
      "err": 0.0008710277827490565,
      "je": 6.461844948013606e-16,
      "tail": 3.912056823235361e-114,
      "theta": -0.23745392173057964,
      "ringLow": 0.017110771330147847,
      "flux": [
        {
          "direct": 0.1459957468082791,
          "low": 0.0008714732549600371,
          "mid": 0.000013807819524652676,
          "hi": 0.14511046573379405,
          "total": 0.14599574680827873,
          "parseval": 3.608224830031759e-16,
          "continuity": 0.000082980555239337,
          "far": 0.14607872736351843
        },
        {
          "direct": 0.132464557463677,
          "low": 0.0009468814144977124,
          "mid": 0.00005463469694144471,
          "hi": 0.13146304135223802,
          "total": 0.13246455746367716,
          "parseval": 1.6653345369377348e-16,
          "continuity": 0.00007504779236217063,
          "far": 0.13253960525603917
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 4,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06683213226003012,
      "err": 0.0009179298555086479,
      "je": 4.2674197509029455e-16,
      "tail": 0,
      "theta": -0.3620061106073418,
      "ringLow": 0.04043661019673258,
      "flux": [
        {
          "direct": 0.0008604009924542634,
          "low": 0.0008574618591598691,
          "mid": 0.0000015676396466319565,
          "hi": 0.0000013714936477627187,
          "total": 0.0008604009924542665,
          "parseval": 3.144186300207963e-18,
          "continuity": 7.210039984950796e-8,
          "far": 0.0008604730928541129
        },
        {
          "direct": 0.00010316142478998948,
          "low": 0.0000975486026087314,
          "mid": 0.0000017983697141894402,
          "hi": 0.0000038144524670685954,
          "total": 0.00010316142478998964,
          "parseval": 1.6263032587282567e-19,
          "continuity": 7.160371319158668e-9,
          "far": 0.00010316858516130864
        }
      ]
    },
    {
      "name": "wide",
      "seed": 4,
      "A": 0.25,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "high": true,
      "E0": 0.06683213226003012,
      "err": 0.0008794183662039767,
      "je": 0.036857929212715024,
      "tail": 3.912168504544822e-114,
      "theta": 0,
      "ringLow": 0.04728672759281803,
      "flux": [
        {
          "direct": 0.16970722747705344,
          "low": 0.0010474486053939015,
          "mid": 0.00011269570382822165,
          "hi": 0.16854708316783149,
          "total": 0.1697072274770536,
          "parseval": 1.6653345369377348e-16,
          "continuity": 0.00009785421928670823,
          "far": 0.16980508169634015
        },
        {
          "direct": 0.15520572252320275,
          "low": 0.0009613893778442659,
          "mid": 0.00010471371629479484,
          "hi": 0.15413961942906362,
          "total": 0.15520572252320264,
          "parseval": 1.1102230246251565e-16,
          "continuity": 0.00008875258307883271,
          "far": 0.15529447510628158
        }
      ]
    },
    {
      "name": "narrow",
      "seed": 4,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06683213226003012,
      "err": 0.0009285359194382004,
      "je": 0.039780591572205995,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.06949195885338691,
      "flux": [
        {
          "direct": 0.0008069212385335228,
          "low": 0.0008057620415352911,
          "mid": 4.274514943734809e-7,
          "hi": 7.317455038569554e-7,
          "total": 0.0008069212385335215,
          "parseval": 1.3010426069826053e-18,
          "continuity": 6.735269864749371e-8,
          "far": 0.0008069885912321703
        },
        {
          "direct": 0.00010463825260095831,
          "low": 0.00009875177843214645,
          "mid": 0.0000018636789324207162,
          "hi": 0.000004022795236391177,
          "total": 0.00010463825260095821,
          "parseval": 9.486769009248164e-20,
          "continuity": 7.285399001728788e-9,
          "far": 0.00010464553799996004
        }
      ]
    },
    {
      "name": "power",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06389642146918441,
      "err": 0.002089123465677689,
      "je": 1.1275702593849246e-16,
      "tail": 0,
      "theta": -0.04367370708236019,
      "ringLow": 0.0013069410366119047,
      "flux": [
        {
          "direct": 0.0009459088050654408,
          "low": 0.0009162503155605224,
          "mid": 0.000020876371813753436,
          "hi": 0.00000878211769116615,
          "total": 0.0009459088050654426,
          "parseval": 1.734723475976807e-18,
          "continuity": 9.695780093361105e-8,
          "far": 0.0009460057628663744
        },
        {
          "direct": 0.00005534701876977072,
          "low": 0.0000544310503011348,
          "mid": 4.7513853710234164e-7,
          "hi": 4.408299315335379e-7,
          "total": 0.00005534701876977068,
          "parseval": 4.0657581468206416e-20,
          "continuity": 3.430359569114188e-9,
          "far": 0.000055350449129339836
        }
      ]
    },
    {
      "name": "power",
      "seed": 1,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.06389642146918441,
      "err": 0.0021638499606063677,
      "je": 0.023621879470251184,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.018637521357144724,
      "flux": [
        {
          "direct": 0.0009485650072804314,
          "low": 0.0009193133547108942,
          "mid": 0.00002062440012150259,
          "hi": 0.000008627252448036986,
          "total": 0.0009485650072804316,
          "parseval": 2.168404344971009e-19,
          "continuity": 9.725289776708196e-8,
          "far": 0.0009486622601781985
        },
        {
          "direct": 0.00005540428037039811,
          "low": 0.000054485480599696776,
          "mid": 4.7633196621087093e-7,
          "hi": 4.424678044905336e-7,
          "total": 0.00005540428037039817,
          "parseval": 6.098637220230962e-20,
          "continuity": 3.435855709230833e-9,
          "far": 0.00005540771622610734
        }
      ]
    },
    {
      "name": "random",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.065846349436683,
      "err": 0.0007523040078958321,
      "je": 2.888314587501384e-16,
      "tail": 0,
      "theta": 0.009779590684587896,
      "ringLow": 0.2114721289059558,
      "flux": [
        {
          "direct": 0.004959299959455466,
          "low": 0.0049299500679565724,
          "mid": 0.00002126425020622324,
          "hi": 0.00000808564129268479,
          "total": 0.004959299959455459,
          "parseval": 6.938893903907228e-18,
          "continuity": 4.452912981131943e-7,
          "far": 0.004959745250753579
        },
        {
          "direct": 0.0004538392630289865,
          "low": 0.0004446768442813198,
          "mid": 0.000004631145163866632,
          "hi": 0.00000453127358380007,
          "total": 0.00045383926302898676,
          "parseval": 2.710505431213761e-19,
          "continuity": 2.615815210325976e-8,
          "far": 0.00045386542118108975
        }
      ]
    },
    {
      "name": "random",
      "seed": 1,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.065846349436683,
      "err": 0.0006974692424437379,
      "je": 0.0616191755424486,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.1209968968286702,
      "flux": [
        {
          "direct": 0.005207317074208499,
          "low": 0.005196168916743181,
          "mid": 0.000008426612735905272,
          "hi": 0.0000027215447294109872,
          "total": 0.005207317074208505,
          "parseval": 6.071532165918825e-18,
          "continuity": 4.78688012962511e-7,
          "far": 0.005207795762221462
        },
        {
          "direct": 0.00043579087603217196,
          "low": 0.00042714911959736336,
          "mid": 0.000004431419265636864,
          "hi": 0.00000421033716917173,
          "total": 0.0004357908760321708,
          "parseval": 1.1384122811097797e-18,
          "continuity": 2.5384959190135996e-8,
          "far": 0.0004358162609913621
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.04,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.001671788044344205,
      "err": 0.0010470137656402034,
      "je": 3.916680348103885e-18,
      "tail": 0,
      "theta": 0.0004015958286929548,
      "ringLow": 0.023356233284570465,
      "flux": [
        {
          "direct": 0.002184790297125236,
          "low": 0.002183451308435105,
          "mid": 7.996502636553093e-7,
          "hi": 5.393384264742572e-7,
          "total": 0.0021847902971252305,
          "parseval": 5.637851296924623e-18,
          "continuity": 1.80192244850913e-7,
          "far": 0.002184970489370087
        },
        {
          "direct": 0.0003363784980096802,
          "low": 0.00032887337813542465,
          "mid": 0.000003529116974039921,
          "hi": 0.000003976002900215773,
          "total": 0.0003363784980096795,
          "parseval": 6.505213034913027e-19,
          "continuity": 1.861046054448586e-8,
          "far": 0.00033639710847022466
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.04,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.001671788044344205,
      "err": 0.0010558229501917982,
      "je": 0.001028130935065117,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.023430852878939645,
      "flux": [
        {
          "direct": 0.0021860114057860695,
          "low": 0.002184673412974999,
          "mid": 7.988691730754248e-7,
          "hi": 5.391236380014945e-7,
          "total": 0.0021860114057860873,
          "parseval": 1.7780915628762273e-17,
          "continuity": 1.8029354721107657e-7,
          "far": 0.0021861916993332806
        },
        {
          "direct": 0.0003364870828763811,
          "low": 0.0003289802642494327,
          "mid": 0.0000035302123496994975,
          "hi": 0.000003976606277249109,
          "total": 0.0003364870828763809,
          "parseval": 2.168404344971009e-19,
          "continuity": 1.8617209444698416e-8,
          "far": 0.0003365057000858258
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.02,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.00041794701108605124,
      "err": 0.0010539348953315653,
      "je": 8.165397611531455e-19,
      "tail": 0,
      "theta": 0.0001501334951835861,
      "ringLow": 0.023404365798249442,
      "flux": [
        {
          "direct": 0.002185706718241685,
          "low": 0.002184368302901705,
          "mid": 7.992005265077011e-7,
          "hi": 5.392148134788531e-7,
          "total": 0.0021857067182416796,
          "parseval": 5.204170427930421e-18,
          "continuity": 1.8026831300052212e-7,
          "far": 0.0021858869865546853
        },
        {
          "direct": 0.0003364601286256507,
          "low": 0.00032895372449447786,
          "mid": 0.0000035299406048102677,
          "hi": 0.0000039764635263627,
          "total": 0.00033646012862565203,
          "parseval": 1.3010426069826053e-18,
          "continuity": 1.86155260050694e-8,
          "far": 0.0003364787441516558
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.02,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.00041794701108605124,
      "err": 0.0010558229501917982,
      "je": 0.00025703273376627927,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.023430852878939645,
      "flux": [
        {
          "direct": 0.0021860114057860695,
          "low": 0.002184673412974999,
          "mid": 7.988691730754248e-7,
          "hi": 5.391236380014945e-7,
          "total": 0.0021860114057860873,
          "parseval": 1.7780915628762273e-17,
          "continuity": 1.8029354721107657e-7,
          "far": 0.0021861916993332806
        },
        {
          "direct": 0.0003364870828763811,
          "low": 0.0003289802642494327,
          "mid": 0.0000035302123496994975,
          "hi": 0.000003976606277249109,
          "total": 0.0003364870828763809,
          "parseval": 2.168404344971009e-19,
          "continuity": 1.8617209444698416e-8,
          "far": 0.0003365057000858258
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.01,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.00010448675277151281,
      "err": 0.0010553704295735988,
      "je": 1.6347735882007997e-19,
      "tail": 0,
      "theta": 0.00004073293488553578,
      "ringLow": 0.023423837249769104,
      "flux": [
        {
          "direct": 0.0021859352637683925,
          "low": 0.0021845971546007132,
          "mid": 7.989603468027874e-7,
          "hi": 5.391488208678967e-7,
          "total": 0.0021859352637683825,
          "parseval": 9.974659986866641e-18,
          "continuity": 1.8028724365530893e-7,
          "far": 0.002186115551012048
        },
        {
          "direct": 0.0003364803564224115,
          "low": 0.00032897364077606316,
          "mid": 0.0000035301445470871082,
          "hi": 0.000003976571099261286,
          "total": 0.0003364803564224124,
          "parseval": 9.215718466126788e-19,
          "continuity": 1.8616788825971935e-8,
          "far": 0.00033649897321123747
        }
      ]
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.01,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.00010448675277151281,
      "err": 0.0010558229501917982,
      "je": 0.00006425818344156982,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.023430852878939645,
      "flux": [
        {
          "direct": 0.0021860114057860695,
          "low": 0.002184673412974999,
          "mid": 7.988691730754248e-7,
          "hi": 5.391236380014945e-7,
          "total": 0.0021860114057860873,
          "parseval": 1.7780915628762273e-17,
          "continuity": 1.8029354721107657e-7,
          "far": 0.0021861916993332806
        },
        {
          "direct": 0.0003364870828763811,
          "low": 0.0003289802642494327,
          "mid": 0.0000035302123496994975,
          "hi": 0.000003976606277249109,
          "total": 0.0003364870828763809,
          "parseval": 2.168404344971009e-19,
          "continuity": 1.8617209444698416e-8,
          "far": 0.0003365057000858258
        }
      ]
    },
    {
      "name": "refine",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.01,
      "high": true,
      "E0": 0.06530422048219549,
      "err": 0.00026701868641787474,
      "je": 3.660266534311063e-16,
      "tail": 0,
      "theta": 0.05552786952859873,
      "ringLow": 0.09123740734363711,
      "flux": [
        {
          "direct": 0.002107665601659385,
          "low": 0.002107460083869337,
          "mid": -2.052820168370901e-8,
          "hi": 2.2604599172340736e-7,
          "total": 0.002107665601659376,
          "parseval": 9.107298248878237e-18,
          "continuity": 4.341825627328377e-8,
          "far": 0.0021077090199156582
        },
        {
          "direct": 0.00033124546939136224,
          "low": 0.00032384056187918976,
          "mid": 0.0000034825657307963756,
          "hi": 0.000003922341781376251,
          "total": 0.00033124546939136213,
          "parseval": 1.0842021724855044e-19,
          "continuity": 4.58202374111448e-9,
          "far": 0.00033125005141510335
        }
      ]
    },
    {
      "name": "disconnect",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": true,
      "E0": 0.0625,
      "err": 0.001058819984867898,
      "je": 8.521829075736065e-17,
      "tail": 0,
      "theta": 0,
      "ringLow": 0,
      "flux": [
        {
          "direct": 0,
          "low": 0,
          "mid": 0,
          "hi": 0,
          "total": 0,
          "parseval": 0,
          "continuity": 0,
          "far": 0
        },
        {
          "direct": 0,
          "low": 0,
          "mid": 0,
          "hi": 0,
          "total": 0,
          "parseval": 0,
          "continuity": 0,
          "far": 0
        }
      ]
    },
    {
      "name": "broadband",
      "seed": 1,
      "A": 0.25,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": false,
      "E0": 0.12619384870651776,
      "err": 0.0004919433038079735,
      "je": 1.717376241217039e-16,
      "tail": 0,
      "theta": 0.10622698210127136,
      "ringLow": 0.28757274915927505,
      "flux": [
        {
          "direct": 0.08362766432287927,
          "low": 0.08358461388572871,
          "mid": 0.00004157553423643669,
          "hi": 0.0000014749029141954864,
          "total": 0.0836276643228793,
          "parseval": 2.7755575615628914e-17,
          "continuity": 0.000006381280332007355,
          "far": 0.08363404560321128
        },
        {
          "direct": 0.003233258597394983,
          "low": 0.003073944240717687,
          "mid": 0.00005898523628550856,
          "hi": 0.00010032912039178622,
          "total": 0.003233258597394989,
          "parseval": 6.071532165918825e-18,
          "continuity": 2.2740291393593542e-7,
          "far": 0.003233486000308919
        }
      ]
    },
    {
      "name": "broadband",
      "seed": 1,
      "A": 0.25,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "high": false,
      "E0": 0.12619384870651776,
      "err": 0.0005121763464028817,
      "je": 0.07282067686000238,
      "tail": 0,
      "theta": 0,
      "ringLow": 0.39074477733408985,
      "flux": [
        {
          "direct": 0.060381235024835944,
          "low": 0.06029236033559393,
          "mid": 0.00005131818654960863,
          "hi": 0.0000375565026922862,
          "total": 0.06038123502483572,
          "parseval": 2.220446049250313e-16,
          "continuity": 0.000005154903410305167,
          "far": 0.06038638992824625
        },
        {
          "direct": 0.004971726823732422,
          "low": 0.004759062657928541,
          "mid": 0.000084643638049205,
          "hi": 0.00012802052775467428,
          "total": 0.004971726823732415,
          "parseval": 6.938893903907228e-18,
          "continuity": 3.4928319201949637e-7,
          "far": 0.004972076106924441
        }
      ]
    }
  ]
}
~~~
