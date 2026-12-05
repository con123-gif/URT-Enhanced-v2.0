# PS82 — localized reciprocal Maxwell–wave scattering: calibrated geometry controls
2026-12-05. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped reduced equations and finite executed model; P1/G1 OPEN. Manager audit requested. No claim to literature priority, laboratory verification, or arithmetic-specific discovery.

Preflight: AGENTS a45bff80; state 91e1c96f; log 4fccb595; protocol ca67d897; continuity 61459cfd; SCATTERING.md 9a87e999; PS81 at f7a02a43d810ba6c72186905d990cb3cf19d2d6c; BOARD M90 ba6aae03; prior CI summary 72aab114 (run 47516197049, pre-existing unrelated PASS). Recovered conversation summaries 30 Nov 18:57/19:13 (cusp threshold and conservation insufficient for RH); Dec1 06:14/06:23 (arithmetic cone and echo) and 14:14/14:19 (finite spiral controls, golden frequency not exceptional). Full raw transcripts, all auxiliary reports and PS80 exact receipt remain unrecovered. Board requests adiabatic torque; resumed PS81's specified localized flux experiment instead, within scattering lane, no competing files or old gates changed. No new zeta pole assertion: modular scattering convention S1 unchanged, this local cusp is not the modular quotient.

## Autonomous reduction and prediction
Take prescribed metric ell²(dr²+f(r)² dx²), x modulo 2pi, dimensionless t=c t_phys/ell. Use scalar electrodynamics with a massless complex charged scalar, temporal gauge, axisymmetric real scalar phi and A=a(r,t) dx (charge-normalized connection); no radial current or charge density, so Gauss and radial Maxwell equations hold identically on this invariant sector. Overall energy normalization removes 2pi and a common positive dimensional energy unit; g>0 dimensionless Maxwell coupling in these units. No gravity dynamics. With Dirichlet ends and canonical v=sqrt(f) phi, b=a/(g sqrt(f)), the positive conserved energy is
E = 1/2 int [v_t²+b_t² + f((v/sqrt(f))_r)² + f^(-1)((sqrt(f)b)_r)² + (g²/f)v²b²] dr.
This is obtained directly by substitution into the scalar gradient/azimuthal covariant-gradient energy and Maxwell electric/magnetic energy, not a phenomenological damping law. In the exact exponential cusp f=exp(-r), after integrating cross terms by parts the free operators are both -d²/dr²+1/4. The reciprocal equations are v_tt=-L_v v-C b² v, b_tt=-L_b b-C v² b, C=g²/f. General L_v=-d²/dr²+(log f)''/2+((log f)')²/4, L_b=-d²/dr²-(log f)''/2+((log f)')²/4. Energy exchange identities dE_v/dt=-int C v v_t b², dE_b/dt=-int C b b_t v², E_int=1/2 int C v² b². At b=b_t=0, exact zero remains for this invariant sector by uniqueness (finite lattice polynomial ODE and regular local PDE). Thus a neutral axisymmetric real scalar packet alone cannot generate a classical gauge pulse by this mechanism, irrespective of curvature. Charged phase currents or fluctuations outside sector are not covered. Localized seed flux does interact and backreact without switching asymptotic holonomy; no external time drive.

In the exponential cusp, away from boundaries, translation inward by d combined with amplitude rescaling by exp(-d/2) maps a solution to another (v_d(r,t)=exp(-d/2)v(r-d,t), similarly b), since C(r)=exp(d)C(r-d) and free operators are translation invariant. Energy scales exp(-d), including interaction. This is exact covariance in translated domains or local causal domains, not quantized or prime-labelled distance. At fixed initial canonical packet energy, the collision coupling can instead increase continuously with depth. Compare different geometries with C matched at the nominal meeting point, rather than attributing all enhanced reflection to curvature. Flat geometry also has exact exchange-reflection symmetry for equal mirrored packets on a reflection-symmetric domain, enforcing equal free-sector energies; cusp C breaks that spatial symmetry. A power taper breaks it too.

## Executed model
Discretize the original positive squared-gradient energies with midpoint f, nodal canonical velocities, uniform h, zero ends, velocity Verlet dt=h/8. Initial compact C³ envelope cos⁴(pi z/2)cos(3(r-r0)) for |z|<1, z=(r-r0)/1.7; centers 5 and 11, approximate opposite traveling initial velocities ±spatial derivative, each uncoupled energy .03, no initial overlap. Read at t=8; integrated free-energy exchange via trapezoid. Left scalar energy fraction (<r=8) divided by initial scalar energy is a finite-time regional proxy, not an asymptotic reflection coefficient; same for gauge right. Maximum interaction energy fraction sampled, residual overlap not zero. Compare exponential, power f=(1+r/2)^-2, flat, and randomized perturbation of log f (seed below); uncoupled g=0 means decoupled reduced equations, not a singular inverse Maxwell coordinate transformation. Fixed g=1 shows strong geometric amplification but confounds coupling strength. Independently match C(8)=exp(8) by g=sqrt(f(8)*exp(8)), no fit to output. Couplings and packets chosen as experimental controls. Random perturbation is not an independently generated geometry.

28 trajectories in final executed replay, including duplicated cusp baseline, spatial/time refinement, increased cutoff, zero seed and centered flat control. Maximum relative total-energy error 0.00003816235735898399; work-integral residual divided by E0 0.00000820759194109389; initial coarse/fine maximum reported scalar/left discrepancy 0.005891975618141476; matched control coarse/fine maximum discrepancy across scalar/left/rightGauge 0.004336997742197653. Exact centered flat symmetry residual 1.4915846335838978e-13. All final assertions passed in JS runtime. Initial script failed to parse unary minus before exponentiation; corrected. Second diagnostic ran 9 trajectories but its flat symmetry assertion at 1e-8 failed (1.188e-8) on asymmetric domain [0,22]; corrected the test by using the actual mirrored domain [0,16], rather than relaxing that assertion. Full domain independence not established for every case; cusp R=22 and 24 at h=.02 identical in reported left proxy. No time convergence separated from spatial convergence, no interval certificate or direct outgoing flux, no nonlinear stability theorem beyond invariant sector, no lab, no arithmetic frequencies or amplitudes supplied.

Representative finest results: cusp h=.005 left scalar proxy 0.05433265958253527, scalar free fraction of total 0.451463442604858; matched power h=.01 left 0.046310343526317146; matched flat h=.01 left 0.04557153566045826; matched randomized h=.01 left 0.0482661701248538. Fixed-g cusp strong interaction does not uniquely diagnose curvature: calibrated flat and power controls both reflect at comparable finite fractions. Directional energy exchange remains geometry-dependent (not universal or prime-specific). This is a scoped control of one conventional mechanism, not a decisive falsification of the broad RH-as-physics hypothesis. Physical test: use calibrated two-mode reciprocal waveguide or charged scalar analog with variable circular cross section, send counterpropagating packets, compare left/right sector energy and stored interaction at equal independently measured local nonlinear coupling; synthetic gauges need not realize Maxwell energy or Gauss law, so validate those separately. No measurement claims.

Next: derive and test weak-seed parametric gain on a single traveling pump, separating energy gain from true asymptotic holonomy and testing whether calibrated detuned phase controls reveal any independent spectral structure; coordinate with manager to avoid duplicating common-pump M90. Manager audit requested for reduction/Gauss closure, translation covariance, and matched controls. No notification-worthy fundamental discovery. Preserve schedules, board ownership, prior archives and protected files.

## Executed replay
Save as ps82.js; run Node. Exact script and outputs follow.

~~~javascript
function run(){
let seed=821205;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
const c=Array.from({length:4},()=>.16*(rand()-.5));
function lf(x,kind){if(kind==='power')return -2*Math.log1p(x/2);if(kind==='flat')return 0;let l=-x;if(kind==='random')l+=Math.exp(-(((x-8)/3)**2))*c.reduce((s,a,i)=>s+a*Math.sin((i+1)*x),0);return l;}
function sim(kind,h,R,g,eb=.03){
let N=Math.round(R/h),dt=h/8,steps=Math.round(8/dt),v=new Float64Array(N+1),b=v.slice(),p=v.slice(),q=v.slice(),av=v.slice(),ab=v.slice(),f=v.slice(),s=v.slice(),C=v.slice(),m=v.slice(),D=v.slice();
for(let j=0;j<=N;j++){f[j]=Math.exp(lf(j*h,kind));s[j]=Math.sqrt(f[j]);C[j]=g*g/f[j];if(j<N){m[j]=Math.exp(lf((j+.5)*h,kind));D[j]=1/m[j];}}
function packet(x,x0){let z=(x-x0)/1.7;return Math.abs(z)<1?Math.cos(Math.PI*z/2)**4*Math.cos(3*(x-x0)):0;}
for(let j=1;j<N;j++){let x=j*h;v[j]=packet(x,5);b[j]=packet(x,11);p[j]=-(packet(x+1e-5,5)-packet(x-1e-5,5))/2e-5;q[j]=(packet(x+1e-5,11)-packet(x-1e-5,11))/2e-5;}
function energy(){let V=0,B=0,I=0,L=0,J=0,wv=0,wb=0;
for(let j=0;j<=N;j++){let vv=p[j]**2/2,bb=q[j]**2/2;if(j<N){vv+=m[j]*(v[j+1]/s[j+1]-v[j]/s[j])**2/(2*h*h);bb+=D[j]*(s[j+1]*b[j+1]-s[j]*b[j])**2/(2*h*h);}
V+=vv;B+=bb;I+=C[j]*v[j]**2*b[j]**2/2;if(j*h<8)L+=vv;if(j*h>8)J+=bb;wv-=C[j]*v[j]*p[j]*b[j]**2;wb-=C[j]*b[j]*q[j]*v[j]**2;}
return [V*h,B*h,I*h,L*h,J*h,wv*h,wb*h];}
let e=energy(),sv=Math.sqrt(.03/e[0]),sb=Math.sqrt(eb/e[1]);for(let j=1;j<N;j++){v[j]*=sv;p[j]*=sv;b[j]*=sb;q[j]*=sb;}
function acc(){for(let j=1;j<N;j++){av[j]=(m[j]*(v[j+1]/s[j+1]-v[j]/s[j])-m[j-1]*(v[j]/s[j]-v[j-1]/s[j-1]))/(s[j]*h*h)-C[j]*v[j]*b[j]**2;ab[j]=s[j]*(D[j]*(s[j+1]*b[j+1]-s[j]*b[j])-D[j-1]*(s[j]*b[j]-s[j-1]*b[j-1]))/(h*h)-C[j]*b[j]*v[j]**2;}}
let E0=.03+eb,maxerr=0,maxI=0,Wv=0,Wb=0,prev=energy();acc();
for(let i=0;i<steps;i++){for(let j=1;j<N;j++){p[j]+=dt*av[j]/2;q[j]+=dt*ab[j]/2;v[j]+=dt*p[j];b[j]+=dt*q[j];}acc();for(let j=1;j<N;j++){p[j]+=dt*av[j]/2;q[j]+=dt*ab[j]/2;}e=energy();Wv+=dt*(prev[5]+e[5])/2;Wb+=dt*(prev[6]+e[6])/2;prev=e;maxerr=Math.max(maxerr,Math.abs((e[0]+e[1]+e[2])/E0-1));maxI=Math.max(maxI,e[2]/E0);}
return {kind,h,R,g,eb,relE:maxerr,work:Math.max(Math.abs(e[0]-.03-Wv),Math.abs(e[1]-eb-Wb))/E0,interaction:maxI,scalar:e[0]/E0,gauge:e[1]/E0,left:e[3]/.03,rightGauge:eb?e[4]/eb:0,overlap:e[2]/E0};
}
let rows=[];for(let kind of ['cusp','power','random','flat'])for(let g of [0,1])for(let h of [.04,.02])rows.push(sim(kind,h,22,g));rows.push(sim('cusp',.02,24,1),sim('cusp',.02,22,1,0));let ref=0;for(let j=0;j<16;j+=2)ref=Math.max(ref,Math.abs(rows[j].left-rows[j+1].left),Math.abs(rows[j].scalar-rows[j+1].scalar));if(!(ref<.02&&rows[17].gauge===0&&rows[17].interaction===0&&Math.abs(rows[3].left-rows[16].left)<1e-9))throw Error("base controls");
let matched=[];for(let kind of ['cusp','power','random','flat'])for(let h of [.02,.01])matched.push(sim(kind,h,22,Math.exp((lf(8,kind)+8)/2)));matched.push(sim('cusp',.005,22,1),sim('flat',.01,16,Math.exp(4)));
let maxE=Math.max(...rows.concat(matched).map(r=>r.relE)),maxW=Math.max(...rows.concat(matched).map(r=>r.work)),ref2=0;for(let j=0;j<8;j+=2)ref2=Math.max(ref2,Math.abs(matched[j].left-matched[j+1].left),Math.abs(matched[j].scalar-matched[j+1].scalar),Math.abs(matched[j].rightGauge-matched[j+1].rightGauge));
let symmetry=Math.abs(matched[9].scalar-matched[9].gauge);if(!(maxE<.0001&&maxW<.0001&&ref2<.015&&symmetry<1e-9&&matched[3].left>.02&&matched[7].left>.02))throw Error(JSON.stringify({maxE,maxW,ref2,symmetry}));
return {c,rows,matched,maxE,maxW,ref,ref2,symmetry};
}
console.log(JSON.stringify(run(),null,2));
~~~

~~~json
{
  "c": [
    -0.0006305772066116333,
    0.026246040426194668,
    0.02821128733456135,
    0.030821436382830143
  ],
  "rows": [
    {
      "kind": "cusp",
      "h": 0.04,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 5.150110370388816e-7,
      "work": 1.519281153429993e-7,
      "interaction": 0,
      "scalar": 0.49999984807188463,
      "gauge": 0.4999998481123599,
      "left": 0.00043776020592429805,
      "rightGauge": 0.0004367491211309582,
      "overlap": 0
    },
    {
      "kind": "cusp",
      "h": 0.02,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 1.550188620802473e-7,
      "work": 4.6576232743307987e-8,
      "interaction": 0,
      "scalar": 0.49999995342376724,
      "gauge": 0.4999999534338759,
      "left": 0.0004412095267855903,
      "rightGauge": 0.0004406944472979043,
      "overlap": 0
    },
    {
      "kind": "cusp",
      "h": 0.04,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.00003814897821807772,
      "work": 0.000003381132152332408,
      "interaction": 0.13805016933196165,
      "scalar": 0.4605698642220625,
      "gauge": 0.5358065261266035,
      "left": 0.05634921866840895,
      "rightGauge": 0.023860773920439955,
      "overlap": 0.0036071777731073343
    },
    {
      "kind": "cusp",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.00000955475612796075,
      "work": 0.00000820759194109389,
      "interaction": 0.13855045260980262,
      "scalar": 0.454677888603921,
      "gauge": 0.5410533760655151,
      "left": 0.05480905200417803,
      "rightGauge": 0.033360639371243464,
      "overlap": 0.004260505430949429
    },
    {
      "kind": "power",
      "h": 0.04,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 1.173952595134864e-7,
      "work": 4.567761764893523e-8,
      "interaction": 0,
      "scalar": 0.5000000139398997,
      "gauge": 0.5000000456776177,
      "left": 0.000017379260059284417,
      "rightGauge": 5.116766913568387e-7,
      "overlap": 0
    },
    {
      "kind": "power",
      "h": 0.02,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 5.7226621219541585e-9,
      "work": 5.103632678508478e-9,
      "interaction": 0,
      "scalar": 0.4999999948963673,
      "gauge": 0.5000000028637924,
      "left": 0.00001741697378178166,
      "rightGauge": 3.198686582125702e-8,
      "overlap": 0
    },
    {
      "kind": "power",
      "h": 0.04,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 3.617713151271573e-7,
      "work": 5.396630553364758e-8,
      "interaction": 0.0024093596428843666,
      "scalar": 0.4999112222638815,
      "gauge": 0.5000885579723294,
      "left": 0.000032781944621323196,
      "rightGauge": 0.000012196594160609285,
      "overlap": 2.7957538842828465e-7
    },
    {
      "kind": "power",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 1.0647898107674081e-7,
      "work": 7.306452733326705e-9,
      "interaction": 0.00240318956506854,
      "scalar": 0.49991144468946463,
      "gauge": 0.5000882734869222,
      "left": 0.000032752094144275784,
      "rightGauge": 0.000011684324028614967,
      "overlap": 2.796324865881773e-7
    },
    {
      "kind": "random",
      "h": 0.04,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 4.619484205159452e-7,
      "work": 2.0087318353817496e-7,
      "interaction": 0,
      "scalar": 0.49999995267611913,
      "gauge": 0.49999979912681647,
      "left": 0.0016725970019651785,
      "rightGauge": 0.0015622118416561144,
      "overlap": 0
    },
    {
      "kind": "random",
      "h": 0.02,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 1.4282600657722355e-7,
      "work": 5.8863070956834594e-8,
      "interaction": 0,
      "scalar": 0.49999997965947707,
      "gauge": 0.499999941136929,
      "left": 0.0016716230903152007,
      "rightGauge": 0.0015654045591961647,
      "overlap": 0
    },
    {
      "kind": "random",
      "h": 0.04,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.00003816235735898399,
      "work": 0.0000036342182191352254,
      "interaction": 0.13651392490480088,
      "scalar": 0.459177736171533,
      "gauge": 0.5365769949761617,
      "left": 0.05228801669335174,
      "rightGauge": 0.025507091728660808,
      "overlap": 0.004227286503402844
    },
    {
      "kind": "random",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.000009558015695354527,
      "work": 0.000007103600799439914,
      "interaction": 0.1370411160571296,
      "scalar": 0.4543068848320995,
      "gauge": 0.5406523059457803,
      "left": 0.050882590342943644,
      "rightGauge": 0.03274727098580082,
      "overlap": 0.005032854440661266
    },
    {
      "kind": "flat",
      "h": 0.04,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 1.6714885808788438e-7,
      "work": 4.571054547606683e-8,
      "interaction": 0,
      "scalar": 0.5000000457105448,
      "gauge": 0.5000000457105455,
      "left": 5.124165124160763e-7,
      "rightGauge": 5.124165128034603e-7,
      "overlap": 0
    },
    {
      "kind": "flat",
      "h": 0.02,
      "R": 22,
      "g": 0,
      "eb": 0.03,
      "relE": 1.0475399658815832e-8,
      "work": 2.8658626976170907e-9,
      "interaction": 0,
      "scalar": 0.5000000028658627,
      "gauge": 0.5000000028658604,
      "left": 3.2033117181314053e-8,
      "rightGauge": 3.203311707721764e-8,
      "overlap": 0
    },
    {
      "kind": "flat",
      "h": 0.04,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 1.6714885808788438e-7,
      "work": 4.5711151979505396e-8,
      "interaction": 0.00009911121036556008,
      "scalar": 0.5000000457046381,
      "gauge": 0.5000000457047296,
      "left": 5.373301321738925e-7,
      "rightGauge": 5.373332321879286e-7,
      "overlap": 1.3039404600301307e-11
    },
    {
      "kind": "flat",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 1.0475399658815832e-8,
      "work": 2.865772010648913e-9,
      "interaction": 0.00009883214172858176,
      "scalar": 0.5000000028624554,
      "gauge": 0.5000000028625061,
      "left": 5.6818239814512765e-8,
      "rightGauge": 5.681628649382031e-8,
      "overlap": 6.848230546982817e-12
    },
    {
      "kind": "cusp",
      "h": 0.02,
      "R": 24,
      "g": 1,
      "eb": 0.03,
      "relE": 0.00000955475612796075,
      "work": 0.00000820759194109389,
      "interaction": 0.13855045260980262,
      "scalar": 0.454677888603921,
      "gauge": 0.5410533760655151,
      "left": 0.05480905200417803,
      "rightGauge": 0.033360639371243464,
      "overlap": 0.004260505430949429
    },
    {
      "kind": "cusp",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0,
      "relE": 1.5501886141411347e-7,
      "work": 9.315246548661597e-8,
      "interaction": 0,
      "scalar": 0.9999999068475345,
      "gauge": 0,
      "left": 0.0004412095267855903,
      "rightGauge": 0,
      "overlap": 0
    }
  ],
  "matched": [
    {
      "kind": "cusp",
      "h": 0.02,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.00000955475612796075,
      "work": 0.00000820759194109389,
      "interaction": 0.13855045260980262,
      "scalar": 0.454677888603921,
      "gauge": 0.5410533760655151,
      "left": 0.05480905200417803,
      "rightGauge": 0.033360639371243464,
      "overlap": 0.004260505430949429
    },
    {
      "kind": "cusp",
      "h": 0.01,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 0.000002659902313850715,
      "work": 0.000003544245737781976,
      "interaction": 0.1386773355321879,
      "scalar": 0.4521196568724836,
      "gauge": 0.5433387079023323,
      "left": 0.054427394035875785,
      "rightGauge": 0.03769763711344112,
      "overlap": 0.004538975322870248
    },
    {
      "kind": "power",
      "h": 0.02,
      "R": 22,
      "g": 10.919630006628847,
      "eb": 0.03,
      "relE": 0.000010334301406289548,
      "work": 0.0000018967539157203634,
      "interaction": 0.1787209124426983,
      "scalar": 0.49215634533910196,
      "gauge": 0.5038005156002152,
      "left": 0.04650285018915415,
      "rightGauge": 0.033986168172280166,
      "overlap": 0.004041981623380595
    },
    {
      "kind": "power",
      "h": 0.01,
      "R": 22,
      "g": 10.919630006628847,
      "eb": 0.03,
      "relE": 0.000002583403649336624,
      "work": 4.892486622497011e-7,
      "interaction": 0.1788121603574385,
      "scalar": 0.4919997853595204,
      "gauge": 0.5040301246273751,
      "left": 0.046310343526317146,
      "rightGauge": 0.03426897190498602,
      "overlap": 0.003969795401709686
    },
    {
      "kind": "random",
      "h": 0.02,
      "R": 22,
      "g": 0.9916689184936626,
      "eb": 0.03,
      "relE": 0.000009445903653149124,
      "work": 0.000006816975732298544,
      "interaction": 0.13546700039696227,
      "scalar": 0.45465285092196545,
      "gauge": 0.5404986725221202,
      "left": 0.048600889203687984,
      "rightGauge": 0.03202236411737655,
      "overlap": 0.0048408550634558185
    },
    {
      "kind": "random",
      "h": 0.01,
      "R": 22,
      "g": 0.9916689184936626,
      "eb": 0.03,
      "relE": 0.0000024177072804887345,
      "work": 0.0000029313808900509795,
      "interaction": 0.13558724125393437,
      "scalar": 0.4524787074641122,
      "gauge": 0.5426296737715469,
      "left": 0.0482661701248538,
      "rightGauge": 0.03608134595354758,
      "overlap": 0.004889201057060403
    },
    {
      "kind": "flat",
      "h": 0.02,
      "R": 22,
      "g": 54.598150033144236,
      "eb": 0.03,
      "relE": 0.000010396197904549709,
      "work": 0.0000016864560213597407,
      "interaction": 0.1817097103175067,
      "scalar": 0.4990761243385873,
      "gauge": 0.49907610887852305,
      "left": 0.04560255059765691,
      "rightGauge": 0.04558772131841417,
      "overlap": 0.0018465016741196832
    },
    {
      "kind": "flat",
      "h": 0.01,
      "R": 22,
      "g": 54.598150033144236,
      "eb": 0.03,
      "relE": 0.000002598749930804445,
      "work": 4.260155367519648e-7,
      "interaction": 0.18179693000923686,
      "scalar": 0.49909967785441456,
      "gauge": 0.49909968973707586,
      "left": 0.04557153566045826,
      "rightGauge": 0.04556433244755811,
      "overlap": 0.001800312638989214
    },
    {
      "kind": "cusp",
      "h": 0.005,
      "R": 22,
      "g": 1,
      "eb": 0.03,
      "relE": 7.058020721206759e-7,
      "work": 0.000001006580058439515,
      "interaction": 0.13870775129413374,
      "scalar": 0.451463442604858,
      "gauge": 0.5439732483049925,
      "left": 0.05433265958253527,
      "rightGauge": 0.03891529324453901,
      "overlap": 0.004562603288077482
    },
    {
      "kind": "flat",
      "h": 0.01,
      "R": 16,
      "g": 54.598150033144236,
      "eb": 0.03,
      "relE": 0.000002598749930804445,
      "work": 4.2600626456508727e-7,
      "interaction": 0.18179693000923686,
      "scalar": 0.4990997543142584,
      "gauge": 0.49909975431410925,
      "left": 0.04557153566045826,
      "rightGauge": 0.04556446160162877,
      "overlap": 0.0018001715885771342
    }
  ],
  "maxE": 0.00003816235735898399,
  "maxW": 0.00000820759194109389,
  "ref": 0.005891975618141476,
  "ref2": 0.004336997742197653,
  "symmetry": 1.4915846335838978e-13
}
~~~
