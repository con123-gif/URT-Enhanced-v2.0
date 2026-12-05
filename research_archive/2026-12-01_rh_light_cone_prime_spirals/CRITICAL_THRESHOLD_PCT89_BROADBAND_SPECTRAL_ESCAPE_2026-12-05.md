# PCT89 — unbiased broadband recoil spectral escape
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite simulation and exact spectral accounting); P1/G1 OPEN. Manager handoff M89/PCT89. No Cathedral gate changes. Prior ledger: PCT88 commit 4786500402a9a1e16f3eb8014e9140e20969083a explicit conservative lead, prepared near-dark mode, same impedance different bandwidth. M89 board asks reciprocal moving contact node tracking; here replace prepared mode with independently sampled uniform phases and equal initial bare energy in all eight ring coordinates. Read AGENTS, initial state/log/protocol/continuity, latest completed CI summary PASS 47512948877 (not this work), board tail M89, exact PCT88 diff. Full archive and registry not inspected. No native Cathedral claim.

Hypothesis: mobile contact may create a reproducible outgoing spectral signature independent of material dispersion and initial preparation. Use PCT88 positive Hamiltonian and exact rotational Noether charge J, no damping; scalar receiver/lead carries no J. I=1, K=.7, h=.8; free-end chain L=450, cut=12, T=80, dt=.02, pseudorandom uniform phases in eight Fourier coordinates, q=A cos(phase)/omega and p=A sin(phase). Bare oscillator energy A²/2 each, contact potential adds phase-dependent energy. Mobile angular speed initially cancels bare J; locked angular speed=0 so total initial energies differ slightly (normalized separately). Same four seeds across wide and narrow lead; baseline k=1 mu=.0625, narrow k=.2 mu=.3125, equal low-frequency impedance .25, bands 8 vs 1.6. Linear and power-law dispersion and one randomized material profile. Disconnection and fixed-L dt=.01 refinement. No zeta or golden target upstream.

Exact physically interpretable spectral ledger: for M=L-cut free-end sites at snapshot, orthonormal cosine modes c_j(i)=sqrt((2-delta_j0)/M)cos(pi*j*(i+.5)/M), frequencies nu_j=2 sqrt(k/mu)sin(pi*j/(2M)); E_j=mu(V_j²+nu_j² X_j²)/2. Sum E_j equals distant kinetic and internal spring energies exactly, excluding the half cut spring. This is a snapshot decomposition of stored distant energy, NOT a time-integrated outgoing spectrum or scattering amplitude. Spectral mean and sub-1.6 fraction computed with this ledger, one-unit bins for comparison. End-site energy monitors practical absence of boundary interaction. Exact fixed-port sine oscillator conservation implies far energy <= H0-E_sine(0). On any fixed finite time interval, small-amplitude scaling q,p,y,x=O(A) and torque f*d=O(A²), initial mobile rotation O(A²), hence theta=O(A²). Smooth dependence after rescaling ring/lead coordinates by A yields mobile-minus-locked normalized energy differences O(A²) for fixed T, not a uniform-in-time or asymptotic stability theorem. No threshold exponent 1/2 assumed. This predicts suppression of recoil-specific spectral change at low preparation energies, distinguishable from ordinary linear lead filtering.

Executed JavaScript Float64 velocity-Verlet and direct cosine decomposition in local tool runtime. 30 controlled runs. First attempt had JS unary-exponent syntax error, corrected without numerical changes. All programmed assertions passed on corrected run. Numerical diagnostics: {"energy":0.0006949565845888461,"Jmobile":6.643990912991171e-16,"tail":4.207139541865448e-141,"spectral":5.828670879282072e-16,"diff":[0.0003637170236418241,0.00008843440398434432,0.000021956623860119873],"ratio":[4.112845309685284,4.0276867950071775],"refine":0.0001126502387277517}. No claim of universal spectrum; compare all rows below. Model coefficients, finite Fourier truncation, finite observation window, snapshot spectral boundary, limited randomized materials/seeds and phase ensemble chosen by investigator. No independent replay, experimental validation, registered CI, or literature novelty claim. This is ordinary reciprocal recoil and wave-band physics, not a substantial new fundamental discovery; no notification warranted. Manager audit: check normalized small-A bound, finite-time scope, cosine ledger and initial charge mismatch. Next: distinguish outgoing frequency flux from snapshot energy via two-point cross-spectrum and test whether nonlinear recoil changes above-band frequency conversion, not merely initial transient leakage. Preserve schedules and existing evidence.

## Replay (JavaScript, no dependencies)
~~~javascript
function experiment(){
const pi=Math.PI,sq=Math.sqrt,n=4,L=450,cut=12,T=80;
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296;};}
function run(w,seed,A,mobile,k=1,mu=.0625,dt=.02,K=.7){
const r=rng(seed),q=new Float64Array(8),p=new Float64Array(8),x=new Float64Array(L),v=new Float64Array(L),b=new Float64Array(8),aq=new Float64Array(8),ax=new Float64Array(L);
let th=0,om=0,y=0,z=0,at=0,ay=0;
for(let i=0;i<8;i++){const f=2*pi*r(),j=i%4;q[i]=A*Math.cos(f)/w[j];p[i]=A*Math.sin(f);}
function J(){let a=om;for(let j=0;j<n;j++)a+=(j+1)*(q[j]*p[j+n]-q[j+n]*p[j]);return a;}
if(mobile)om=-J();
function accel(){let U=0,d=0;for(let j=0;j<n;j++){let t=(j+1)*th;b[j]=sq(2)*Math.cos(t);b[j+n]=sq(2)*Math.sin(t);U+=q[j]*b[j]+q[j+n]*b[j+n];d+=(j+1)*(-q[j]*b[j+n]+q[j+n]*b[j]);}
const f=K*(y-U);for(let i=0;i<8;i++)aq[i]=-(w[i%4]**2)*q[i]+f*b[i];
at=mobile?f*d:0;ay=-.8*y-f+k*(x[0]-y);ax[0]=k*(y-2*x[0]+x[1])/mu;
for(let i=1;i<L-1;i++)ax[i]=k*(x[i-1]-2*x[i]+x[i+1])/mu;ax[L-1]=k*(x[L-2]-x[L-1])/mu;}
function ledger(){let E=(om*om+z*z+.8*y*y)/2,U=0,S=0,F=0;for(let i=0;i<8;i++){let e=(p[i]**2+w[i%4]**2*q[i]**2)/2;E+=e;if(i>=4)S+=e;U+=q[i]*sq(2)*(i<4?Math.cos((i+1)*th):Math.sin((i-3)*th));}
E+=K*(y-U)**2/2+k*(x[0]-y)**2/2;
for(let i=0;i<L;i++){let e=mu*v[i]**2/2;E+=e;if(i>=cut)F+=e;if(i>0){let h=k*(x[i]-x[i-1])**2/2;E+=h;if(i>cut)F+=h;if(i===cut)F+=h/2;}}return [E,S,F];}
accel();const [E0,S0]=ledger(),J0=J();let err=0,je=0,tail=0,thetaMax=0;
const N=Math.ceil(T/dt);dt=T/N;
for(let step=0;step<N;step++){for(let i=0;i<8;i++){p[i]+=.5*dt*aq[i];q[i]+=dt*p[i];}for(let i=0;i<L;i++){v[i]+=.5*dt*ax[i];x[i]+=dt*v[i];}
om+=.5*dt*at;th+=dt*om;z+=.5*dt*ay;y+=dt*z;accel();for(let i=0;i<8;i++)p[i]+=.5*dt*aq[i];for(let i=0;i<L;i++)v[i]+=.5*dt*ax[i];om+=.5*dt*at;z+=.5*dt*ay;
thetaMax=Math.max(thetaMax,Math.abs(th));if(step%50===0||step===N-1){err=Math.max(err,Math.abs(ledger()[0]/E0-1));je=Math.max(je,Math.abs(J()-J0));tail=Math.max(tail,(mu*v[L-1]**2+k*(x[L-1]-x[L-2])**2)/(2*E0));}}
const M=L-cut,bins=[0,0,0,0,0,0,0,0];let sum=0,mean=0,sub=0;
for(let j=0;j<M;j++){let X=0,V=0;const norm=sq((j===0?1:2)/M),freq=2*sq(k/mu)*Math.sin(pi*j/(2*M));
for(let i=0;i<M;i++){const c=norm*Math.cos(pi*j*(i+.5)/M);X+=c*x[i+cut];V+=c*v[i+cut];}
const e=mu*(V*V+freq*freq*X*X)/(2*E0);sum+=e;mean+=freq*e;if(freq<1.6)sub+=e;bins[Math.min(7,Math.floor(freq))]+=e;}
const [E,S,F]=ledger(),specerr=Math.abs(sum-(F-k*(x[cut]-x[cut-1])**2/4)/E0);
if(err>0.003||specerr>1e-10||tail>1e-8||(mobile&&je>1e-9)||(!mobile&&Math.abs(S-S0)/E0>0.003)||(!mobile&&F/E0>1-S0/E0+.003))throw Error(JSON.stringify({err,specerr,tail,je,F,E0}));
return {seed,A,mobile,k,mu,dt,far:F/E0,mean:sum?mean/sum:0,sub:sum?sub/sum:0,bins,err,je,tail,specerr,thetaMax,lockedBound:1-S0/E0};}
let rows=[],w=Array.from({length:4},(_,i)=>sq(.6*(i+1)**2+.04*(i+1)**4)),linear=w.map((_,i)=>.8*(i+1)),power=w.map((_,i)=>.8*(i+1)**1.5),r=rng(891205),random=w.map(x=>x*(.8+.4*r()));
function add(name,ww,seed,A,m,k=1,mu=.0625,dt=.02,K=.7){const a=run(ww,seed,A,m,k,mu,dt,K);rows.push({name,...a});return a;}
for(let seed of [1,2,3,4])for(let m of [true,false]){add("base",w,seed,.15,m);add("narrow",w,seed,.15,m,.2,.3125);}
for(let [name,ww] of [["linear",linear],["power",power],["random",random]])for(let m of [true,false])add(name,ww,1,.15,m);
for(let A of [.02,.01,.005])for(let m of [true,false])add("small",w,1,A,m);
add("refine",w,1,.15,true,1,.0625,.01);add("disconnect",w,1,.15,true,1,.0625,.02,0);
return {w,linear,power,random,rows};}
console.log(JSON.stringify(experiment(),null,2));
~~~

## Complete numerical receipt
~~~json
{
  "w": [
    0.8,
    1.7435595774162693,
    2.939387691339814,
    4.454211490264018
  ],
  "linear": [
    0.8,
    1.6,
    2.4000000000000004,
    3.2
  ],
  "power": [
    0.8,
    2.2627416997969525,
    4.156921938165306,
    6.4
  ],
  "random": [
    0.8399132132902744,
    2.041777433312293,
    2.651779575876291,
    5.056862160583017
  ],
  "rows": [
    {
      "name": "base",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.27790135321943477,
      "mean": 2.0551148724358868,
      "sub": 0.3801443171440935,
      "bins": [
        0.030291633496753758,
        0.0792168601890139,
        0.10913487283557004,
        0.04906753551083536,
        0.009356533850995712,
        0.0003211321531936271,
        0.00006746008349743409,
        0.00002179254112323983
      ],
      "err": 0.0003798667477623585,
      "je": 1.708702623837155e-16,
      "tail": 1.562754397338607e-141,
      "specerr": 1.1102230246251565e-16,
      "thetaMax": 0.23291466540688874,
      "lockedBound": 0.5390618752292495
    },
    {
      "name": "narrow",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.10407577832818041,
      "mean": 1.1350361270865326,
      "sub": 1,
      "bins": [
        0.0330787785264909,
        0.07098856312917269,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.00035587913024492934,
      "je": 2.203098814490545e-16,
      "tail": 0,
      "specerr": 4.163336342344337e-17,
      "thetaMax": 0.31178249621486537,
      "lockedBound": 0.5390618752292495
    },
    {
      "name": "base",
      "seed": 1,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2359259980520813,
      "mean": 2.125285592518326,
      "sub": 0.31994110075803,
      "bins": [
        0.034142183593431165,
        0.04503430374009408,
        0.09641548080417381,
        0.05192482609258893,
        0.008171589341381761,
        0.00012593492234452196,
        0.000024856157647939767,
        0.000007195894968816529
      ],
      "err": 0.00038178597678839576,
      "je": 0.07091013093370371,
      "tail": 1.5637117877350692e-141,
      "specerr": 5.828670879282072e-16,
      "thetaMax": 0,
      "lockedBound": 0.5381798808456448
    },
    {
      "name": "narrow",
      "seed": 1,
      "A": 0.15,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.07595451430145775,
      "mean": 1.0486559684039327,
      "sub": 1,
      "bins": [
        0.04010248795902954,
        0.03584034696663725,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.00041450444632018524,
      "je": 0.0819198507482133,
      "tail": 0,
      "specerr": 1.3877787807814457e-17,
      "thetaMax": 0,
      "lockedBound": 0.5381798808456448
    },
    {
      "name": "base",
      "seed": 2,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.30323990896758934,
      "mean": 1.9338691193553783,
      "sub": 0.4243001033403816,
      "bins": [
        0.040281486746877225,
        0.09397886646097979,
        0.11670681979180385,
        0.04802362653325643,
        0.004222104874645861,
        0.00002298669471873261,
        0.000002571240725599332,
        6.128202429247439e-7
      ],
      "err": 0.0004014694034133459,
      "je": 3.235259282696745e-16,
      "tail": 1.7072687792046837e-142,
      "specerr": 3.885780586188048e-16,
      "thetaMax": 0.17393705855469513,
      "lockedBound": 0.5130855204162792
    },
    {
      "name": "narrow",
      "seed": 2,
      "A": 0.15,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.10623272681248819,
      "mean": 1.0708645647715058,
      "sub": 1,
      "bins": [
        0.04898177814915214,
        0.05719403404657118,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.0004133467356379761,
      "je": 1.6479873021779667e-16,
      "tail": 0,
      "specerr": 9.71445146547012e-17,
      "thetaMax": 0.21219691889707737,
      "lockedBound": 0.5130855204162792
    },
    {
      "name": "base",
      "seed": 2,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2510098220383692,
      "mean": 1.9960418609450081,
      "sub": 0.3927014272056236,
      "bins": [
        0.036973099210613744,
        0.06516751448891459,
        0.09397260473443046,
        0.050261571375917254,
        0.004598950659211252,
        0.00003088892683136838,
        0.000004116395958940574,
        9.783676180958433e-7
      ],
      "err": 0.00032464887981675794,
      "je": 0.08693082618596797,
      "tail": 1.8201309031380115e-142,
      "specerr": 5.551115123125783e-17,
      "thetaMax": 0,
      "lockedBound": 0.5097085486634183
    },
    {
      "name": "narrow",
      "seed": 2,
      "A": 0.15,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.09904927360076426,
      "mean": 1.08620020648203,
      "sub": 1,
      "bins": [
        0.04410015089957241,
        0.05491137733666305,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.00033463335364491975,
      "je": 0.10215822094898191,
      "tail": 0,
      "specerr": 1.1102230246251565e-16,
      "thetaMax": 0,
      "lockedBound": 0.5097085486634183
    },
    {
      "name": "base",
      "seed": 3,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.30070353078133577,
      "mean": 1.7158924808668095,
      "sub": 0.563842287983377,
      "bins": [
        0.05153716743529363,
        0.12092152199062893,
        0.1021851230826104,
        0.02056501504995531,
        0.005173030856067749,
        0.00005222520259169292,
        0.000016119781393969307,
        0.000007072698648867675
      ],
      "err": 0.0003889405895909359,
      "je": 1.1882855810441129e-16,
      "tail": 4.700703721946193e-142,
      "specerr": 3.3306690738754696e-16,
      "thetaMax": 0.2027753915139197,
      "lockedBound": 0.5026788667623829
    },
    {
      "name": "narrow",
      "seed": 3,
      "A": 0.15,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.1844314846621988,
      "mean": 1.1558428047813034,
      "sub": 1,
      "bins": [
        0.06441824106810637,
        0.12000102639985218,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.0004381087125615579,
      "je": 6.643990912991171e-16,
      "tail": 0,
      "specerr": 1.1102230246251565e-16,
      "thetaMax": 0.20034833437658842,
      "lockedBound": 0.5026788667623829
    },
    {
      "name": "base",
      "seed": 3,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.3085794073001548,
      "mean": 1.6797130224243315,
      "sub": 0.5671939723434626,
      "bins": [
        0.041964313779791186,
        0.13687442297532035,
        0.1126188186578422,
        0.008477078992498624,
        0.008540305077057511,
        0.00003232538477776204,
        0.00000462025221924814,
        0.000001890693615990142
      ],
      "err": 0.0003969207161191868,
      "je": 0.05933709489761391,
      "tail": 4.765720537733771e-142,
      "specerr": 2.220446049250313e-16,
      "thetaMax": 0,
      "lockedBound": 0.5023833040716885
    },
    {
      "name": "narrow",
      "seed": 3,
      "A": 0.15,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.1740034156468661,
      "mean": 1.1508822417085856,
      "sub": 1,
      "bins": [
        0.052187514581376174,
        0.12164858322844975,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.0003949797990767667,
      "je": 0.06067082541842159,
      "tail": 0,
      "specerr": 0,
      "thetaMax": 0,
      "lockedBound": 0.5023833040716885
    },
    {
      "name": "base",
      "seed": 4,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.3692641331954124,
      "mean": 1.471704094599274,
      "sub": 0.812015587731286,
      "bins": [
        0.045727000142032535,
        0.25924591142646397,
        0.03434097645274597,
        0.027385905015959156,
        0.0022995413522926664,
        0.00011595207097183344,
        0.00002139741495454507,
        0.000006952386420233254
      ],
      "err": 0.0003752956755675996,
      "je": 2.0274580625478933e-16,
      "tail": 1.9536874767392564e-141,
      "specerr": 4.996003610813204e-16,
      "thetaMax": 0.2513566365427801,
      "lockedBound": 0.5226818014121002
    },
    {
      "name": "narrow",
      "seed": 4,
      "A": 0.15,
      "mobile": true,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.24838995620322024,
      "mean": 1.1709737103727027,
      "sub": 1,
      "bins": [
        0.05797956082583275,
        0.19012318299715844,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.00039493588185068873,
      "je": 1.739060284666749e-16,
      "tail": 0,
      "specerr": 1.1102230246251565e-16,
      "thetaMax": 0.2099239840660876,
      "lockedBound": 0.5226818014121002
    },
    {
      "name": "base",
      "seed": 4,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2795350225458199,
      "mean": 1.6652453376063094,
      "sub": 0.7460527755843618,
      "bins": [
        0.04213165227973309,
        0.16882393659631525,
        0.014299716442167012,
        0.047027180174620195,
        0.0070707936490363695,
        0.00010154851020789396,
        0.000018482044183502184,
        0.000005212431968970413
      ],
      "err": 0.00039892328250901166,
      "je": 0.07813516923566201,
      "tail": 2.0077636787414865e-141,
      "specerr": 0,
      "thetaMax": 0,
      "lockedBound": 0.5203043960347863
    },
    {
      "name": "narrow",
      "seed": 4,
      "A": 0.15,
      "mobile": false,
      "k": 0.2,
      "mu": 0.3125,
      "dt": 0.02,
      "far": 0.2077011117091049,
      "mean": 1.1719375243786165,
      "sub": 1,
      "bins": [
        0.05302207357879969,
        0.15442413105488614,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.0004117190927686032,
      "je": 0.08324079837843477,
      "tail": 0,
      "specerr": 8.326672684688674e-17,
      "thetaMax": 0,
      "lockedBound": 0.5203043960347863
    },
    {
      "name": "linear",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.25808388813931304,
      "mean": 2.1191093040817734,
      "sub": 0.3399690056677079,
      "bins": [
        0.03472687462992466,
        0.08514481305908247,
        0.12007570318259425,
        0.017619556258118733,
        0.0003991870422832277,
        0.00005247021796718705,
        0.000015001006235884046,
        0.000004714435099489575
      ],
      "err": 0.00029851893663157547,
      "je": 3.3133218391157016e-16,
      "tail": 2.60916326868747e-141,
      "specerr": 5.551115123125783e-16,
      "thetaMax": 0.1922773243718383,
      "lockedBound": 0.5539706189752391
    },
    {
      "name": "linear",
      "seed": 1,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2655496146998309,
      "mean": 2.1504827617809257,
      "sub": 0.2897508182232336,
      "bins": [
        0.034938568999454044,
        0.11774599654659963,
        0.06580540464777149,
        0.046593148810494436,
        0.00036554832646683663,
        0.000053843364313255866,
        0.00001640151723290087,
        0.000004647537558600689
      ],
      "err": 0.0002050502989848768,
      "je": 0.09460640051704873,
      "tail": 2.6024291478297118e-141,
      "specerr": 3.885780586188048e-16,
      "thetaMax": 0,
      "lockedBound": 0.553034501895507
    },
    {
      "name": "power",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.171707482281189,
      "mean": 1.9667807558014923,
      "sub": 0.5162863612938533,
      "bins": [
        0.0373996392319282,
        0.052857106924984104,
        0.07123468045851881,
        0.0004267469879714092,
        0.008402678629441667,
        0.00007125786116438457,
        0.0011540992853114518,
        0.000017158345117817232
      ],
      "err": 0.0006949565845888461,
      "je": 1.1622647289044608e-16,
      "tail": 4.339386124287585e-142,
      "specerr": 3.3306690738754696e-16,
      "thetaMax": 0.23467984486753385,
      "lockedBound": 0.5204345429817829
    },
    {
      "name": "power",
      "seed": 1,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.1742416522037296,
      "mean": 2.005188881513107,
      "sub": 0.4958851382471533,
      "bins": [
        0.03384813477892036,
        0.053445964923312515,
        0.07490796388183248,
        0.0002768113741384388,
        0.010536897011873306,
        0.00006133083292367004,
        0.0010459400820749633,
        0.000015475618787693086
      ],
      "err": 0.0006777821246686244,
      "je": 0.06221325250254416,
      "tail": 4.3875609087012176e-142,
      "specerr": 3.3306690738754696e-16,
      "thetaMax": 0,
      "lockedBound": 0.5192995829189777
    },
    {
      "name": "random",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.23975708612041302,
      "mean": 2.16698141159653,
      "sub": 0.41635731416382216,
      "bins": [
        0.026793177937758494,
        0.07476325680900332,
        0.05295844322994141,
        0.08037002240234484,
        0.0005357638152870075,
        0.0038024083869851954,
        0.00005981993620956403,
        0.000020216227169339442
      ],
      "err": 0.0003874610156670011,
      "je": 1.1622647289044608e-16,
      "tail": 1.4055732071081292e-141,
      "specerr": 2.7755575615628914e-17,
      "thetaMax": 0.2229710947905328,
      "lockedBound": 0.5363337909809316
    },
    {
      "name": "random",
      "seed": 1,
      "A": 0.15,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.22168964987542275,
      "mean": 2.250945887801458,
      "sub": 0.38448599605493905,
      "bins": [
        0.030239867001873134,
        0.055965121933400766,
        0.035056076692625344,
        0.09638098062755103,
        0.00014548516288660006,
        0.0037976606490422926,
        0.000028338847462131637,
        0.0000069685648548564954
      ],
      "err": 0.0003773540374206741,
      "je": 0.06936035522772985,
      "tail": 1.4074143430569198e-141,
      "specerr": 5.551115123125783e-17,
      "thetaMax": 0,
      "lockedBound": 0.5358862942892869
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.02,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2362897150757245,
      "mean": 2.1261189257815767,
      "sub": 0.31993932808088243,
      "bins": [
        0.03407699710994297,
        0.045214552092503524,
        0.09665583551623574,
        0.05183309254377995,
        0.008260436063901627,
        0.00012767683599009978,
        0.00002569159177331847,
        0.000007526251994036297
      ],
      "err": 0.00037869883295726936,
      "je": 4.0115480381963664e-18,
      "tail": 1.5636966635689117e-141,
      "specerr": 1.6653345369377348e-16,
      "thetaMax": 0.004337743418916834,
      "lockedBound": 0.538195590214531
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.02,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.23592599805208267,
      "mean": 2.1252855925183276,
      "sub": 0.31994110075802773,
      "bins": [
        0.03414218359343108,
        0.04503430374009406,
        0.09641548080417492,
        0.05192482609258919,
        0.008171589341381765,
        0.00012593492234452068,
        0.00002485615764793584,
        0.000007195894968817936
      ],
      "err": 0.00038178597678839576,
      "je": 0.0012606245499325083,
      "tail": 1.563711787735069e-141,
      "specerr": 4.996003610813204e-16,
      "thetaMax": 0,
      "lockedBound": 0.538179880845645
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.01,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.236014432456067,
      "mean": 2.1255096846776875,
      "sub": 0.319930844702713,
      "bins": [
        0.03412586897314715,
        0.04507617616835244,
        0.09647536371014263,
        0.05190289605767761,
        0.008193741424858665,
        0.00012636848457333005,
        0.000025063654973264237,
        0.000007277923911650129
      ],
      "err": 0.0003791346609852697,
      "je": 1.0028870095490916e-18,
      "tail": 1.5637080131028725e-141,
      "specerr": 2.7755575615628914e-16,
      "thetaMax": 0.0010857395831051372,
      "lockedBound": 0.538183808288064
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.01,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.23592599805208267,
      "mean": 2.1252855925183276,
      "sub": 0.31994110075802773,
      "bins": [
        0.03414218359343108,
        0.04503430374009406,
        0.09641548080417492,
        0.05192482609258919,
        0.008171589341381765,
        0.00012593492234452068,
        0.00002485615764793584,
        0.000007195894968817936
      ],
      "err": 0.00038178597678839576,
      "je": 0.00031515613748312707,
      "tail": 1.563711787735069e-141,
      "specerr": 4.996003610813204e-16,
      "thetaMax": 0,
      "lockedBound": 0.538179880845645
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.005,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.2359479546759428,
      "mean": 2.1253426011675005,
      "sub": 0.3199379155478649,
      "bins": [
        0.03413810298525208,
        0.045044573384364656,
        0.09643044010420963,
        0.051919410783921496,
        0.008177121768478847,
        0.0001260431764590886,
        0.000024907935208724963,
        0.0000072163621631609914
      ],
      "err": 0.0003811295475958376,
      "je": 1.3891340334970526e-19,
      "tail": 1.5637108444775705e-141,
      "specerr": 1.942890293094024e-16,
      "thetaMax": 0.00027151860675586983,
      "lockedBound": 0.5381808627125123
    },
    {
      "name": "small",
      "seed": 1,
      "A": 0.005,
      "mobile": false,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0.23592599805208267,
      "mean": 2.1252855925183276,
      "sub": 0.31994110075802773,
      "bins": [
        0.03414218359343108,
        0.04503430374009406,
        0.09641548080417492,
        0.05192482609258919,
        0.008171589341381765,
        0.00012593492234452068,
        0.00002485615764793584,
        0.000007195894968817936
      ],
      "err": 0.00038178597678839576,
      "je": 0.00007878903437078177,
      "tail": 1.563711787735069e-141,
      "specerr": 4.996003610813204e-16,
      "thetaMax": 0,
      "lockedBound": 0.538179880845645
    },
    {
      "name": "refine",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.01,
      "far": 0.277788702980707,
      "mean": 2.0550146488216585,
      "sub": 0.3802890455698525,
      "bins": [
        0.030288211644937182,
        0.07920370500966241,
        0.10904905218385488,
        0.049039406757335334,
        0.009333353833494363,
        0.0003308942482252459,
        0.00007088862400973705,
        0.000022990440470366048
      ],
      "err": 0.0000977482378188288,
      "je": 1.448494102440634e-16,
      "tail": 4.207139541865448e-141,
      "specerr": 1.6653345369377348e-16,
      "thetaMax": 0.2330162884480026,
      "lockedBound": 0.5390618752292495
    },
    {
      "name": "disconnect",
      "seed": 1,
      "A": 0.15,
      "mobile": true,
      "k": 1,
      "mu": 0.0625,
      "dt": 0.02,
      "far": 0,
      "mean": 0,
      "sub": 0,
      "bins": [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      "err": 0.00020245437478583206,
      "je": 1.457167719820518e-16,
      "tail": 0,
      "specerr": 0,
      "thetaMax": 1.544850336147881,
      "lockedBound": 0.5010336929753414
    }
  ]
}
~~~
