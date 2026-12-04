# X79 — autonomous logarithmic-time shape clock at an escape-energy separatrix (2026-12-04)
Research Synthesis lane, handoff to RH Light Cone Manager. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact reductions and local numerical checks; independent audit pending. P1/G1 OPEN. Not RH proof or discovery claim. Preflight AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd, unrelated CI 47447384499 PASS, BOARD cbb2ef05 (M77), EXPOSITION 920416bc, OBLIGATIONS f1b44be5, X78 commit 9117a99c. Searched those RH files for collinear, central configuration, parabolic/zero-energy escape and bending. M76 and X78 concern repulsion and finite phase budget; M60 concerns known quantum inverse-square bound-state ladder, not this classical temporal clock. Known shape-space scale symmetry background: https://www.cmi.ac.in/~govind/cv/publications/gsk-papers/3-body-reso-2019.pdf (search excerpt only, no full PDF analysis). Classical strong-force shape reduction is not novel. Auxiliary and historical search incomplete. No other owners' files, board, old gates or schedules edited.

Hypothesis: a self-generated physical logarithmic clock may exist at marginal escape, without imposed expansion or oscillator frequencies. Test a conservative planar equal-mass attractive three-body homogeneous potential U=-g sum_{i<j}|q_i-q_j|^-s, s>0. COM frame, units R0, time R0 sqrt(m/(2|U_col|)), energy 2|U_col|, equal masses dimensionless 1. Normalize g so U=-1/2 at centered unit-radius collinear q0=(-1,0,0,0,1,0)/sqrt(2). Reflection invariant sector q=R(cos(h)q0+sin(h)b), b=(0,1,0,-2,0,1)/sqrt(6). All coordinates dynamic; no clamp; reflection is an initial-data restriction. U=-R^-s A(h), A(h)=g[(sqrt(2)cos h)^-s+2((cos²h+3sin²h)/2)^(-s/2)] locally near h=0. E=(Rdot²+R² hdot²)/2-R^-s A. Independent clock variable t is physical time.

Define d tau/dt=R^(-1-s/2), v=R^(s/2) Rdot, w=R^(1+s/2) hdot. Then h'=w, w'=A'(h)-(1-s/2)vw, (log R)'=v, v'=(s/2)v²+w²-sA. For E=0, v²+w²=2A and v'=(1-s/2)w². Hessian on q0 in bending direction b has eigenvalue lambda=3s/(2+2^-s); longitudinal symmetry-breaking vector (1,0,-2,0,1,0)/sqrt(6) has eigenvalue -(s+1)lambda. Derivation: equal nearest separations 1/sqrt(2); pair transverse Hessian g s d^-s-2, longitudinal -(s+1) times that; bending vector is eigenvector of the nearest-neighbor Laplacian with eigenvalue 3, outer pair gives zero. A''(0)=s/2-lambda via differentiating the restriction to unit sphere. At E=0 exact collinear solution R=(1+(1+s/2)t)^(1/(1+s/2)); tau=log(1+(1+s/2)t)/(1+s/2). Shape linearization h''+b0 h'+(lambda-s/2)h=0, b0=1-s/2. Oscillatory angular frequency in tau is sqrt(lambda-s/2-b0²/4) when radicand positive. Thus s=1 generic gravity-like attraction has damped normalized shape, s>2 anti-damped, and s=2 is precisely neutral.

At s=2 for ANY E, w'=A'(h), so independent shape energy J=w²/2-A(h) constant and h=0 is a strict local minimum of -A; small finite oscillations are exactly periodic in tau with amplitude-dependent period. I=R² satisfies I''=4E (virial), I=1+2v0 t+2E t² at R0=1. For E=0, v0>0, tau=log(1+2v0 t)/(2v0): persistent finite-amplitude normalized shape cycles with successive (t+1/(2v0)) in a fixed geometric ratio. This is a physical-time prediction from an autonomous Hamiltonian, not an imposed log time. Small-amplitude tau frequency sqrt(5/3); v0->1 as amplitude->0; physical shifted-time ratio exp(4pi/sqrt(5/3))=16879.73083681787. Not a frequency spectrum of a stationary resonator: physical-time instantaneous frequency decays as 1/(1+2v0 t). No zeta or prime input/output. Ratios depend on preparation. At fixed shape preparation with E>0 and outgoing v0, D=sqrt(v0²-2E)>0, total future tau=(1/(2D)) log[(v0+D)/(v0-D)], finite despite identical shape equation. For E<0 outward then recollapse, the physical time to I=0 is finite; tau diverges there, not an infinite future physical clock. The inverse-square force law here is singular and not ordinary Newtonian gravity. No mechanism dynamically drives E to zero in the isolated conservative model.

Crucial stability discriminator: the longitudinal normalized mode near collinear E=0 has equation a''+b0 a' - [(s+1)lambda+s/2]a=0 (same sphere linearization). At s=2 exponent is +3 or -3 in tau. The same clock therefore lives beside a symmetry-breaking instability at the collinear reference; cannot infer full stable resonance from the protected bending oscillation. This calculation is linear at h=0; no Floquet claim for finite-amplitude periodic shape. For fixed nonzero perturbation the linear prediction cannot persist beyond departure from its neighborhood.

Executed certificate in JS tool runtime: 18 small-amplitude runs (6 fixed exponents and 12 seeded random exponents), 3 finite amplitude inverse-square runs + 3 step-halved repetitions, 12 independent Cartesian-coordinate physical-time trajectories, 12 directional Hessian finite differences, 7 positive-energy analytical clock controls. All programmed assertions passed. Maximum small-amplitude relative frequency discrepancy 1.600507082422098e-8; max scaled energy residual 1.5087930904655877e-13; independent physical-time angular discrepancy 5.070631414749727e-13; direct absolute energy error 1.008915173628111e-14; max Hessian difference 0.000001278941621052354. Controls use a single attraction exponent per system, not random forces; random exponents and deliberately selected reflection-symmetric initial data. At s=2 nonlinear finite-amplitude shape oscillation is established analytically within invariant sector, numerical tests finite. Generic exponents use zero energy; do not infer eventual nonlinear behavior from finite runs. No laboratory measurement, relativistic finite-speed completion, independent audit, arithmetic statistics or critical-line claim. This is known-family physical mechanism and a scoped discriminator, not a substantial fundamental discovery.

Falsifiable test: measure radius, signed normalized bending and independently calibrated total energy for inverse-square attractive three-body analogue; at E=0 plot successive same-direction bending events versus actual shifted times, at positive E measure finite phase budget despite matched initial shape, deliberately perturb longitudinal symmetry and measure early exponential growth in measured tau. Compare inverse-power constitutive controls and energy offsets. Do not confuse comoving phase with stationary energy levels or claim the potential is physically realized.

Exact executed code:
```javascript
function certificate(){
const sqrt=Math.sqrt, sin=Math.sin, cos=Math.cos, log=Math.log, exp=Math.exp, abs=Math.abs, pi=Math.PI;
function assert(x,m){if(!x)throw Error(m)}
function A(s,h){const c=cos(h),u=sin(h),d=Math.sqrt((c*c+3*u*u)/2),b=Math.SQRT2*c,g=.5/(2*Math.pow(Math.SQRT2,s)+Math.pow(Math.SQRT2,-s));return [g*(b**(-s)+2*d**(-s)),g*s*(b**(-s)*Math.tan(h)-4*d**(-s)*u*c/(c*c+3*u*u))]}
function rk(f,y,h){let a=f(y),b=f(y.map((x,i)=>x+h*a[i]/2)),c=f(y.map((x,i)=>x+h*b[i]/2)),d=f(y.map((x,i)=>x+h*c[i]));return y.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
function integrate(s,eps,T,dt){let y=[eps,0,sqrt(2*A(s,eps)[0]),0],init=y.slice(),zeros=[],maxE=0,maxV=0,lastpeak=eps;const b=1-s/2;let f=([h,w,v,l])=>[w,A(s,h)[1]-b*v*w,b*w*w,v];let N=Math.ceil(T/dt);dt=T/N;for(let j=0;j<N;j++){let old=y;y=rk(f,y,dt);if(old[0]*y[0]<0)zeros.push((j+old[0]/(old[0]-y[0]))*dt);if(old[1]*y[1]<0)lastpeak=abs(y[0]);maxE=Math.max(maxE,abs((y[1]**2+y[2]**2)/2-A(s,y[0])[0]));maxV=Math.max(maxV,abs(y[2]-init[2]));}let lambda=3*s/(2+2**(-s)),omega=sqrt(lambda-s/2-b*b/4),freq=zeros.length>=2?pi*(zeros.length-1)/(zeros.at(-1)-zeros[0]):null;return {s,eps,T,zeroCrossings:zeros.length,omega,freq,rel:freq===null?null:abs(freq/omega-1),lastPeakRatio:lastpeak/eps,maxE,maxV,final:y}}
let seed=391204;function rand(){seed=(1664525*seed+1013904223)>>>0;return seed/4294967296}
let small=[.5,1,1.5,2,2.5,3,...Array.from({length:12},()=>.6+2.2*rand())].map(s=>integrate(s,1e-6,16,.002));
let finite=[.001,.02,.08].map(e=>integrate(2,e,32,.002));let refined=finite.map(x=>integrate(2,x.eps,32,.001));
for(let r of [...small,...finite,...refined])assert(r.maxE<2e-10,"scaled energy");
for(let r of small)if(r.rel!==null)assert(r.rel<2e-5,"small-mode frequency "+JSON.stringify(r));
for(let i=0;i<finite.length;i++){assert(finite[i].maxV===0,"dilation conserved");assert(abs(finite[i].freq-refined[i].freq)<2e-7,"refinement");assert(abs(finite[i].lastPeakRatio-1)<1e-5,"peak conservation")}
let v=sqrt(2*A(2,.02)[0]),D=v;
let energies=[1e-8,1e-6,1e-4,.01,.1,1,10].map(E=>{let v0=sqrt(D*D+2*E);let tau=log((v0+D)**2/(2*E))/(2*D);return {E,tau,cycles:tau*finite[1].freq/(2*pi)}});
function direct(eps,T){let v=sqrt(2*A(2,eps)[0]);let y=[cos(eps),sin(eps),v*cos(eps),v*sin(eps)],t=0,maxE=0;function f([x,y,vx,vy]){let R=Math.hypot(x,y),h=Math.atan2(y,x),[a,ap]=A(2,h),fR=-2*a/R**3,fH=ap/R**3;return [vx,vy,(fR*x-fH*y)/R,(fR*y+fH*x)/R]};while(t<T){let dt=Math.min(.0005*(1+t),T-t);y=rk(f,y,dt);t+=dt;let R=Math.hypot(y[0],y[1]);maxE=Math.max(maxE,abs((y[2]**2+y[3]**2)/2-A(2,Math.atan2(y[1],y[0]))[0]/R**2))}let tau=log(1+2*v*T)/(2*v);let ref=integrate(2,eps,tau,.001);let err=abs(Math.atan2(y[1],y[0])-ref.final[0]);let raderr=abs(Math.hypot(y[0],y[1])/sqrt(1+2*v*T)-1);assert(err<1e-8&&raderr<1e-8&&maxE<1e-9,"physical integration");return {eps,T,tau,err,raderr,maxE}}
let physical=[.001,.02,.08].flatMap(e=>[1,10,100,1000].map(t=>direct(e,t)));
function potential(s,q){let g=.5/(2*Math.pow(Math.SQRT2,s)+Math.pow(Math.SQRT2,-s)),sum=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)sum+=Math.hypot(q[2*i]-q[2*j],q[2*i+1]-q[2*j+1])**(-s);return -g*sum}
let H=[];const q=[-1/sqrt(2),0,0,0,1/sqrt(2),0];for(let s of [.5,1,1.5,2,2.5,3])for(let axis of [0,1]){let u=[0,0,0,0,0,0];u[axis]=1/sqrt(6);u[2+axis]=-2/sqrt(6);u[4+axis]=1/sqrt(6);let h=1e-4,l=3*s/(2+2**(-s))*(axis===0?-(s+1):1);let fd=(potential(s,q.map((x,i)=>x+h*u[i]))+potential(s,q.map((x,i)=>x-h*u[i]))-2*potential(s,q))/h**2;assert(abs(fd-l)<1e-5,"Hessian");H.push({s,axis,l,fd,error:abs(fd-l)})}
return {small,finite,refined,energies,physical,H,criticalGrowth:3,criticalPeriodRatio:exp(4*pi/sqrt(5/3)),maxSmallRel:Math.max(...small.map(r=>r.rel??0)),maxEnergy:Math.max(...[...small,...finite,...refined].map(r=>r.maxE)),maxDirectError:Math.max(...physical.map(r=>r.err)),maxDirectEnergy:Math.max(...physical.map(r=>r.maxE)),maxHessianError:Math.max(...H.map(r=>r.error))}
}
console.log(JSON.stringify(certificate(),null,2))
```
Complete output:
```json
{
  "small": [
    {
      "s": 0.5,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 2,
      "omega": 0.40431682351491877,
      "freq": 0.40431682183873247,
      "rel": 4.145724874504708e-9,
      "lastPeakRatio": 0.0029451517133458793,
      "maxE": 2.7644553313166398e-14,
      "maxV": 1.504352198367087e-13,
      "final": [
        2.8609451830404874e-9,
        -3.4455722911140114e-10,
        0.9999999999999984,
        16.000000000001737
      ]
    },
    {
      "s": 1,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 4,
      "omega": 0.7984359711335656,
      "freq": 0.7984359718287946,
      "rel": 8.707385923401034e-10,
      "lastPeakRatio": 0.01955188013813928,
      "maxE": 4.723998969780041e-14,
      "maxV": 3.0264679651281767e-13,
      "final": [
        1.910623022853737e-8,
        -3.3254482757183218e-9,
        0.9999999999999526,
        16.00000000000144
      ]
    },
    {
      "s": 1.5,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 5,
      "omega": 1.0706902045642084,
      "freq": 1.070690204958365,
      "rel": 3.6813330162033253e-10,
      "lastPeakRatio": 0.15979552674929182,
      "maxE": 4.6906922790412864e-14,
      "maxV": 5.228040222959862e-13,
      "final": [
        -3.554654681558589e-8,
        1.4527763631193004e-7,
        0.9999999999999418,
        16.0000000000006
      ]
    },
    {
      "s": 2,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 7,
      "omega": 1.2909944487358056,
      "freq": 1.2909944487638025,
      "rel": 2.1686430429213033e-11,
      "lastPeakRatio": 0.9999988064585844,
      "maxE": 1.6653345369377348e-16,
      "maxV": 0,
      "final": [
        -2.333865179085445e-7,
        -0.0000012553424056513872,
        0.9999999999991666,
        15.999999999988301
      ]
    },
    {
      "s": 2.5,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 8,
      "omega": 1.4764268905770288,
      "freq": 1.4764268878148126,
      "rel": 1.8708791182930895e-9,
      "lastPeakRatio": 6.4356578401989255,
      "maxE": 4.884981308350689e-15,
      "maxV": 6.030542731849664e-11,
      "final": [
        0.0000010740341773056893,
        0.000010967240006762792,
        0.9999999999385969,
        15.999999999764555
      ]
    },
    {
      "s": 3,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 8,
      "omega": 1.6348682263861694,
      "freq": 1.6348682525523512,
      "rel": 1.600507082422098e-8,
      "lastPeakRatio": 46.676229220148876,
      "maxE": 2.3314683517128287e-15,
      "maxV": 3.6617259224769327e-9,
      "final": [
        0.000021198149176861696,
        -0.00007808359012021003,
        0.9999999963369064,
        15.999999991792901
      ]
    },
    {
      "s": 2.465880885021761,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 7,
      "omega": 1.464698326323886,
      "freq": 1.4646983302577548,
      "rel": 2.6857878143715652e-9,
      "lastPeakRatio": 5.747088712819914,
      "maxE": 3.219646771412954e-15,
      "maxV": 4.344202775286021e-11,
      "final": [
        -3.065415319143579e-7,
        0.000009425501459371256,
        0.9999999999554785,
        15.999999999812148
      ]
    },
    {
      "s": 2.6994903870858256,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 8,
      "omega": 1.5425634742219907,
      "freq": 1.5425634719490016,
      "rel": 1.473514199545889e-9,
      "lastPeakRatio": 12.097770961692373,
      "maxE": 8.659739592076221e-15,
      "maxV": 3.5382585750198814e-10,
      "final": [
        0.00001557716193124091,
        0.000011192600828743939,
        0.9999999996449691,
        15.999999999054323
      ]
    },
    {
      "s": 1.555913573456928,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 6,
      "omega": 1.0974433970295974,
      "freq": 1.0974433995074326,
      "rel": 2.257825038043393e-9,
      "lastPeakRatio": 0.2041136149898308,
      "maxE": 4.701794509287538e-14,
      "maxV": 5.445643935786393e-13,
      "final": [
        3.037504446277524e-8,
        1.8032404269351123e-7,
        0.9999999999999362,
        16.00000000000053
      ]
    },
    {
      "s": 1.9602079335600138,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 6,
      "omega": 1.2748770708000452,
      "freq": 1.2748770703950998,
      "rel": 3.1763491836755975e-10,
      "lastPeakRatio": 0.8632200685115914,
      "maxE": 1.5087930904655877e-13,
      "maxV": 7.038813976123492e-14,
      "final": [
        2.568659494838144e-8,
        -0.0000010870779185869814,
        0.9999999999992577,
        15.9999999999902
      ]
    },
    {
      "s": 2.0299585221800953,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 7,
      "omega": 1.3029853080539073,
      "freq": 1.3029853078607203,
      "rel": 1.4826495586817146e-10,
      "lastPeakRatio": 1.1144334985220503,
      "maxE": 1.433297924791077e-13,
      "maxV": 1.0502709812953981e-13,
      "final": [
        -4.7318670217991045e-7,
        -0.000001336774787082614,
        0.9999999999990461,
        15.99999999998829
      ]
    },
    {
      "s": 0.8284813634119927,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 3,
      "omega": 0.6853283627920451,
      "freq": 0.6853283652507957,
      "rel": 3.5876970283510445e-9,
      "lastPeakRatio": 0.017814495769728832,
      "maxE": 2.653433028854124e-14,
      "maxV": 2.511324481702104e-13,
      "final": [
        -4.219219229011336e-9,
        7.471589310726081e-9,
        0.9999999999999735,
        16.000000000001545
      ]
    },
    {
      "s": 2.260782887553796,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 7,
      "omega": 1.3914588866145476,
      "freq": 1.3914588821419624,
      "rel": 3.214313593069562e-9,
      "lastPeakRatio": 2.8021180912782717,
      "maxE": 1.0436096431476471e-14,
      "maxV": 6.647571382245587e-12,
      "final": [
        -0.000002697852026630723,
        0.00000106402266043572,
        0.9999999999923822,
        15.99999999994698
      ]
    },
    {
      "s": 1.3552550228312612,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 5,
      "omega": 0.9984650387694548,
      "freq": 0.9984650359419214,
      "rel": 2.83188028582515e-9,
      "lastPeakRatio": 0.07919819403016894,
      "maxE": 7.932543510946743e-14,
      "maxV": 4.289901767151605e-13,
      "final": [
        -7.639046144804525e-8,
        2.0538340554796794e-8,
        0.9999999999999175,
        16.00000000000114
      ]
    },
    {
      "s": 2.586227745236829,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 8,
      "omega": 1.505516323936506,
      "freq": 1.5055163103521771,
      "rel": 9.023036540156681e-9,
      "lastPeakRatio": 8.505926058952392,
      "maxE": 2.4424906541753444e-15,
      "maxV": 1.3565770728973803e-10,
      "final": [
        0.000006118816483405562,
        0.000013709153148887092,
        0.9999999998631982,
        15.999999999576273
      ]
    },
    {
      "s": 2.056989872921258,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 7,
      "omega": 1.3137006934707176,
      "freq": 1.313700692690381,
      "rel": 5.939988501069138e-10,
      "lastPeakRatio": 1.2268217071660026,
      "maxE": 3.1308289294429414e-14,
      "maxV": 4.812816811750054e-13,
      "final": [
        -7.192784998260685e-7,
        -0.0000013630703921503912,
        0.9999999999986556,
        15.99999999998071
      ]
    },
    {
      "s": 0.7875737975817174,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 3,
      "omega": 0.6560223466397909,
      "freq": 0.6560223492670052,
      "rel": 4.004763409781731e-9,
      "lastPeakRatio": 0.012847628757041908,
      "maxE": 1.5432100042289676e-14,
      "maxV": 2.4558133304708463e-13,
      "final": [
        -6.925358914986948e-9,
        5.47298417175832e-9,
        0.9999999999999846,
        16.00000000000158
      ]
    },
    {
      "s": 2.794769248366356,
      "eps": 0.000001,
      "T": 16,
      "zeroCrossings": 8,
      "omega": 1.5727458559412664,
      "freq": 1.5727458505854484,
      "rel": 3.405393189659378e-9,
      "lastPeakRatio": 23.929980363049882,
      "maxE": 2.220446049250313e-15,
      "maxV": 7.182840988662065e-10,
      "final": [
        0.000023918223844217532,
        -0.000001197209508497169,
        0.9999999992804595,
        15.999999998121533
      ]
    }
  ],
  "finite": [
    {
      "s": 2,
      "eps": 0.001,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2909919958466753,
      "rel": 0.0000018999997503099664,
      "lastPeakRatio": 0.9999993747212225,
      "maxE": 3.3306690738754696e-16,
      "maxV": 0,
      "final": [
        -0.000891097206270592,
        0.0005858680638859876,
        0.9999991666684304,
        31.999973333381615
      ]
    },
    {
      "s": 2,
      "eps": 0.02,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2900139633701695,
      "rel": 0.0007594806984617675,
      "lastPeakRatio": 0.9999993532793877,
      "maxE": 2.7755575615628914e-16,
      "maxV": 0,
      "final": [
        -0.018098058069543097,
        0.010979291654561919,
        0.9996669486785427,
        31.989342357703517
      ]
    },
    {
      "s": 2,
      "eps": 0.08,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2754654716442086,
      "rel": 0.012028693931878331,
      "lastPeakRatio": 0.9999994035894538,
      "maxE": 6.661338147750939e-16,
      "maxV": 0,
      "final": [
        -0.07997356997714075,
        -0.002612136640049477,
        0.994738064429855,
        31.831618061747747
      ]
    }
  ],
  "refined": [
    {
      "s": 2,
      "eps": 0.001,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2909919958487894,
      "rel": 0.000001899998112731005,
      "lastPeakRatio": 0.9999993747212377,
      "maxE": 3.3306690738754696e-16,
      "maxV": 0,
      "final": [
        -0.0008910972062641135,
        0.0005858680639025,
        0.9999991666684304,
        31.999973333404345
      ]
    },
    {
      "s": 2,
      "eps": 0.02,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2900139633697516,
      "rel": 0.0007594806987853975,
      "lastPeakRatio": 0.9999993532793986,
      "maxE": 2.7755575615628914e-16,
      "maxV": 0,
      "final": [
        -0.01809805806942219,
        0.010979291654895133,
        0.9996669486785427,
        31.98934235772518
      ]
    },
    {
      "s": 2,
      "eps": 0.08,
      "T": 32,
      "zeroCrossings": 13,
      "omega": 1.2909944487358056,
      "freq": 1.2754654716612495,
      "rel": 0.012028693918678557,
      "lastPeakRatio": 0.9999994035894701,
      "maxE": 3.3306690738754696e-16,
      "maxV": 0,
      "final": [
        -0.07997356997717008,
        -0.002612136638723049,
        0.994738064429855,
        31.831618061774343
      ]
    }
  ],
  "energies": [
    {
      "E": 1e-8,
      "tau": 9.559764752747846,
      "cycles": 1.962735366643901
    },
    {
      "E": 0.000001,
      "tau": 7.256413020745185,
      "cycles": 1.4898293879771525
    },
    {
      "E": 0.0001,
      "tau": 4.953110338983616,
      "cycles": 1.0169334799183556
    },
    {
      "E": 0.01,
      "tau": 2.6546759140731018,
      "cycles": 0.5450370838917689
    },
    {
      "E": 0.1,
      "tau": 1.5446953401792263,
      "cycles": 0.3171446424963893
    },
    {
      "E": 1,
      "tau": 0.6585059668011537,
      "cycles": 0.13519924220051044
    },
    {
      "E": 10,
      "tau": 0.221785314751742,
      "cycles": 0.04553520848307168
    }
  ],
  "physical": [
    {
      "eps": 0.001,
      "T": 1,
      "tau": 0.5493063243110893,
      "err": 1.7997756063259374e-17,
      "raderr": 7.438494264988549e-15,
      "maxE": 8.604228440844963e-15
    },
    {
      "eps": 0.001,
      "T": 10,
      "tau": 1.5222620905860544,
      "err": 9.71445146547012e-17,
      "raderr": 5.062616992290714e-14,
      "maxE": 9.891393260019754e-15
    },
    {
      "eps": 0.001,
      "T": 100,
      "tau": 2.651654249143743,
      "err": 2.0057740190981832e-16,
      "raderr": 5.000444502911705e-13,
      "maxE": 9.990272498150432e-15
    },
    {
      "eps": 0.001,
      "T": 1000,
      "tau": 3.800703918080699,
      "err": 6.41205296324221e-15,
      "raderr": 4.987343871221128e-12,
      "maxE": 9.990272498150432e-15
    },
    {
      "eps": 0.02,
      "T": 1,
      "tau": 0.549378085997801,
      "err": 2.8449465006019636e-16,
      "raderr": 7.993605777301127e-15,
      "maxE": 8.965050923848139e-15
    },
    {
      "eps": 0.02,
      "T": 10,
      "tau": 1.5226097050106993,
      "err": 2.125903619809577e-15,
      "raderr": 5.1181281435219717e-14,
      "maxE": 9.728329253277934e-15
    },
    {
      "eps": 0.02,
      "T": 100,
      "tau": 2.6523701047614474,
      "err": 3.986394547794703e-15,
      "raderr": 4.858335955759685e-13,
      "maxE": 9.728329253277934e-15
    },
    {
      "eps": 0.02,
      "T": 1000,
      "tau": 3.8018008919541058,
      "err": 1.2465636162195537e-13,
      "raderr": 4.816924636941167e-12,
      "maxE": 9.728329253277934e-15
    },
    {
      "eps": 0.08,
      "T": 1,
      "tau": 0.5504454908641534,
      "err": 1.3808398868775384e-15,
      "raderr": 7.66053886991358e-15,
      "maxE": 9.492406860545088e-15
    },
    {
      "eps": 0.08,
      "T": 10,
      "tau": 1.527788359665026,
      "err": 8.097689185859736e-15,
      "raderr": 4.973799150320701e-14,
      "maxE": 1.008915173628111e-14
    },
    {
      "eps": 0.08,
      "T": 100,
      "tau": 2.6630404455787144,
      "err": 1.3378187446733136e-14,
      "raderr": 4.932720898409571e-13,
      "maxE": 1.008915173628111e-14
    },
    {
      "eps": 0.08,
      "T": 1000,
      "tau": 3.8181554629597794,
      "err": 5.070631414749727e-13,
      "raderr": 4.90929519258998e-12,
      "maxE": 1.008915173628111e-14
    }
  ],
  "H": [
    {
      "s": 0.5,
      "axis": 0,
      "l": -0.8311456406657909,
      "fd": -0.8311456856091581,
      "error": 4.494336725002768e-8
    },
    {
      "s": 0.5,
      "axis": 1,
      "l": 0.554097093777194,
      "fd": 0.5540970793305178,
      "error": 1.4446676188661911e-8
    },
    {
      "s": 1,
      "axis": 0,
      "l": -2.4,
      "fd": -2.4000000653501274,
      "error": 6.535012753161595e-8
    },
    {
      "s": 1,
      "axis": 1,
      "l": 1.2,
      "fd": 1.1999999660616822,
      "error": 3.3938317711701416e-8
    },
    {
      "s": 1.5,
      "axis": 0,
      "l": -4.780006285374366,
      "fd": -4.780006479521148,
      "error": 1.941467822064169e-7
    },
    {
      "s": 1.5,
      "axis": 1,
      "l": 1.9120025141497465,
      "fd": 1.9120024674634806,
      "error": 4.6686265964268614e-8
    },
    {
      "s": 2,
      "axis": 0,
      "l": -8,
      "fd": -8.000000395469442,
      "error": 3.954694420826854e-7
    },
    {
      "s": 2,
      "axis": 1,
      "l": 2.6666666666666665,
      "fd": 2.6666666097519,
      "error": 5.6914766677351736e-8
    },
    {
      "s": 2.5,
      "axis": 0,
      "l": -12.059114771266339,
      "fd": -12.059115528373354,
      "error": 7.571070153034043e-7
    },
    {
      "s": 2.5,
      "axis": 1,
      "l": 3.445461363218954,
      "fd": 3.4454612607426327,
      "error": 1.0247632120652383e-7
    },
    {
      "s": 3,
      "axis": 0,
      "l": -16.941176470588236,
      "fd": -16.941177749529857,
      "error": 0.000001278941621052354
    },
    {
      "s": 3,
      "axis": 1,
      "l": 4.235294117647059,
      "fd": 4.235293982191024,
      "error": 1.3545603483322566e-7
    }
  ],
  "criticalGrowth": 3,
  "criticalPeriodRatio": 16879.73083681787,
  "maxSmallRel": 1.600507082422098e-8,
  "maxEnergy": 1.5087930904655877e-13,
  "maxDirectError": 5.070631414749727e-13,
  "maxDirectEnergy": 1.008915173628111e-14,
  "maxHessianError": 0.000001278941621052354
}
```
RESUME HERE: manager to independently audit constrained shape clock vs generic perturbations, especially finite-amplitude Floquet stability; avoid further trivial single-oscillator analogies. No user-facing notification warranted under discovery threshold.
