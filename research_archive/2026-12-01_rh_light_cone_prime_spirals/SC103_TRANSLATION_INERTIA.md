# SC103 — extensive mechanical translation inertia of a segregated ring
2026-12-06. Spiral Computation lane / manager handoff. Scoped analytic identity and local linear numerical experiment; PHYSICAL IDENTIFICATION PENDING, P1/G1 OPEN. No arithmetic-specific discovery.

Preflight: root AGENTS.md blob a45bff80c17a9ffcfe344ffd61366806e726226d; SC102 full commit b27b613e7e943226c8923df43030e75da487b52f (previous wall-count result not independently replayed); BOARD M101 tail blob 07282d4107477a173224b7e65762002d57805e43 requests autonomous mixing and independent diagnostics. Read excerpts of state, log, protocol, continuity and unrelated CI summary 7f01158fd5953b0aebcb0a4131823dcebedaaec3 (23:47:25Z, 870ebac). Full earlier historical records and all peer records not recovered. No changes to old files, physical gates, registry, workflows, schedules or manager board. No CI claim.

## Exact mechanical inertia obstruction
Use SC102 ring Hamiltonian with fixed equal actions NA/2, unit mechanical masses, J,c>0, d=g²/c-v>0, u>d, n=|psi+|²+|psi-|², S=|psi+|²-|psi-|², e=Dq, relaxed strain e=-g S/c. At fixed mean q=0, define the centered discrete translation tangent t_j=(q_(j+1)-q_(j-1))/2=(e_j+e_(j-1))/2. This is the velocity shape for a smooth centered interpolation of a translation, not an exact continuous lattice symmetry. Its mechanical kinetic energy for p=V t is V² M/2, M=sum t². V has units sites per time; for physical site spacing a and mass m the mass coefficient for physical translation velocity is m M/a² when q has length units. The sign of t is immaterial.

Exactly M=(g/c)²[sum S² - sum(DS)²/4]=(g/c)²[NA²+sum(n-A)²-4sum n+ n- - sum(DS)²/4]. From SC102 positive square identity for excess energy <= C fixed independent of N, density and mixing sums are O(1), max n <= A+sqrt(2C/(u-d)). Also |S_(j+1)-S_j|² <= 2(n_(j+1)+n_j)(|Dpsi+|²+|Dpsi-|²), by the difference-of-squares identity and Cauchy-Schwarz. Hence sum(DS)² <= 4 max(n) C/J, independently of N. Therefore M/N=(gA/c)²+O(1/N). This is an exact conditional extensive inertia statement for the prescribed collective mechanical velocity, not a claim that a dynamic normal mode must follow the translation tangent, nor that its total wave inertia equals M. For a state of bounded excess energy, the entire strain profile cannot be translated rigidly at size-independent speed without injecting extensive mechanical energy; for a fixed kinetic-energy budget the allowed rigid speed is O(N^-1/2) for nonzero gA. Physical discriminator: prepare separated equal populations, measure the relaxed strain and the kinetic energy of a prescribed coherent displacement-velocity pattern as size increases. Compare to a local wall-only impulse, not to an assumed mass inferred from a spectral fit. Conservation alone does not imply a logarithmic hierarchy.

## Local executed experiment
Dimensionless J=A=c=1, g=.5, u=.5, v=0. Four real-amplitude constrained projected-gradient stationary candidates, N=32,64,128,256. Relaxed strain exact up to roundoff. Numerical residual not a global minimization or Hessian-stability certificate. Autonomous *linearized* reciprocal dynamics about these candidates in rotating frames of the two chemical potentials. Initial mechanical momentum has zero mean, norm one, quadratic energy 1/2 and first-order branch actions zero. Controls: translation-tangent impulse, quadratic-in-index golden and sqrt(2) phases (not mere spatial translates), seeded random phases with flat and k^-2 power profiles. No zeta or prime data input. Linear perturbations are response coefficients, not finite-amplitude physical excursions; arbitrarily small common physical amplitude needed, especially over growing observation windows. DFT on demeaned Hann-windowed mechanical velocity projection and relative-density derivative-template projection; sample interval one, duration 4N. Frequency resolution scales as 1/N, so the first bin is not an independently established wall frequency. No eigenvectors or target frequencies used. Phase preparation and spectral power chosen by investigator. One random seed, not a statistical uncertainty estimate.

First exploratory execution used dt .08,.04; rounding sample stride gave coarse actual interval .96 while the DFT assumed one. That invalidates the coarse frequency comparison and makes peak refinements non-pointwise; retained summary: maximum energy discrepancy 1.656031938357394e-6, action discrepancy 2.0037655978910607e-9, peak difference .03316336494508931. Corrected execution below uses .05,.025, exact common sampling, and pointwise observable refinement. Both executions used 30 linear trajectories and four constrained stationary searches. Corrected results below are the actual receipt. A dominant first-bin wall receiver is unresolved drift/very low frequency, not evidence of a new mode. The mechanical receiver peak/centroid varies with control and size; finite sampling and possible aliasing, absence of nonlinear validation and independent audit limit interpretation. No universal golden advantage or prime-log law established.

~~~json
{
  "stat": [
    {
      "N": 32,
      "ex": 1.0732318968653742,
      "walls": 2,
      "M": 7.61541586064938,
      "MperSite": 0.23798174564529312,
      "deficit": 0.3845841393506202,
      "res": 1.9042260823720625e-11,
      "it": 351,
      "mu": 0.2978351474031283,
      "nu": 0.29783514740312816,
      "identityErr": -1.7763568394002505e-15
    },
    {
      "N": 64,
      "ex": 1.0031664934167661,
      "walls": 2,
      "M": 15.791943297451647,
      "MperSite": 0.246749114022682,
      "deficit": 0.20805670254835285,
      "res": 1.9197490819244933e-11,
      "it": 346,
      "mu": 0.2729075753884335,
      "nu": 0.27290757538843347,
      "identityErr": -7.105427357601002e-15
    },
    {
      "N": 128,
      "ex": 0.970295572093637,
      "walls": 2,
      "M": 31.869609020301496,
      "MperSite": 0.24898132047110544,
      "deficit": 0.13039097969850388,
      "res": 1.9503780535057302e-11,
      "it": 405,
      "mu": 0.26120948723264736,
      "nu": 0.2612094872326471,
      "identityErr": -2.4868995751603507e-14
    },
    {
      "N": 256,
      "ex": 0.9543844104698425,
      "walls": 2,
      "M": 63.90599320338088,
      "MperSite": 0.24963278595070656,
      "deficit": 0.09400679661911937,
      "res": 1.9100478143574406e-11,
      "it": 425,
      "mu": 0.2555445595292516,
      "nu": 0.25554455952925115,
      "identityErr": 7.105427357601002e-15
    }
  ],
  "dyn": [
    {
      "N": 32,
      "kind": "translation",
      "power": 0,
      "initialOverlap": 1,
      "peak": 40.822804152932896,
      "peakS": 18.623834003338622,
      "mechanical": {
        "omega": 0.2435343142317669,
        "frac": 0.5708967799056931,
        "centroid": 0.23381204854648976
      },
      "spin": {
        "omega": 0.04870686284635338,
        "frac": 0.9159104341277398,
        "centroid": 0.0570261660811211
      },
      "err": 3.857625330283554e-11,
      "refT": 2.3162485762728835e-8,
      "refS": 6.992883072598488e-8,
      "rel": 2.3162485762728835e-8
    },
    {
      "N": 32,
      "kind": "golden",
      "power": 0,
      "initialOverlap": 0.3208316931250661,
      "peak": 13.086635998180693,
      "peakS": 5.933761323743599,
      "mechanical": {
        "omega": 0.2435343142317669,
        "frac": 0.5318236588054505,
        "centroid": 0.24067302196613924
      },
      "spin": {
        "omega": 0.04870686284635338,
        "frac": 0.9222235657381129,
        "centroid": 0.05598058946735147
      },
      "err": 4.758804239557435e-9,
      "refT": 2.5809286263722697e-8,
      "refS": 1.7537643781651013e-7,
      "rel": 8.044493987587992e-8
    },
    {
      "N": 32,
      "kind": "non-golden",
      "power": 0,
      "initialOverlap": -0.3847657359514701,
      "peak": 15.780637233398572,
      "peakS": 7.3031615962821235,
      "mechanical": {
        "omega": 0.2435343142317669,
        "frac": 0.5995351215206082,
        "centroid": 0.23057228128627835
      },
      "spin": {
        "omega": 0.04870686284635338,
        "frac": 0.8891114045667478,
        "centroid": 0.06263197273234315
      },
      "err": 4.945368337061495e-9,
      "refT": 6.789437864695991e-8,
      "refS": 5.259926645351243e-7,
      "rel": 1.414213956209373e-7
    },
    {
      "N": 32,
      "kind": "random",
      "power": 0,
      "initialOverlap": 0.4965727396922592,
      "peak": 20.30869910375918,
      "peakS": 9.145747293306231,
      "mechanical": {
        "omega": 0.2435343142317669,
        "frac": 0.4779921454975741,
        "centroid": 0.25239364377824125
      },
      "spin": {
        "omega": 0.04870686284635338,
        "frac": 0.9274156641801692,
        "centroid": 0.05538246620731097
      },
      "err": 4.911361095594202e-9,
      "refT": 5.431912082631829e-8,
      "refS": 1.923481551813211e-7,
      "rel": 1.0938804425708398e-7
    },
    {
      "N": 32,
      "kind": "random",
      "power": 2,
      "initialOverlap": 0.8419462067732825,
      "peak": 34.372892661359,
      "peakS": 15.646799275812812,
      "mechanical": {
        "omega": 0.2435343142317669,
        "frac": 0.5599129650550713,
        "centroid": 0.23577379910273388
      },
      "spin": {
        "omega": 0.04870686284635338,
        "frac": 0.9185448113442659,
        "centroid": 0.056571402165998014
      },
      "err": 8.07448330419902e-10,
      "refT": 2.980391253237791e-8,
      "refS": 9.309821358272075e-8,
      "rel": 3.539883224440186e-8
    },
    {
      "N": 64,
      "kind": "translation",
      "power": 0,
      "initialOverlap": 0.9999999999999994,
      "peak": 83.97829097347807,
      "peakS": 22.80436057789035,
      "mechanical": {
        "omega": 0.09779276742691963,
        "frac": 0.3935985147187329,
        "centroid": 0.12022510436783872
      },
      "spin": {
        "omega": 0.024448191856729907,
        "frac": 0.901852143933101,
        "centroid": 0.030110561362318565
      },
      "err": 2.404743071338089e-11,
      "refT": 9.095631331446086e-9,
      "refS": 4.970101485923806e-8,
      "rel": 9.09563133144609e-9
    },
    {
      "N": 64,
      "kind": "golden",
      "power": 0,
      "initialOverlap": 0.31971921294211814,
      "peak": 26.7036451194546,
      "peakS": 7.338209633911667,
      "mechanical": {
        "omega": 0.09779276742691963,
        "frac": 0.3334583476133575,
        "centroid": 0.1252320230591217
      },
      "spin": {
        "omega": 0.024448191856729907,
        "frac": 0.9035918930184029,
        "centroid": 0.03044951357029045
      },
      "err": 1.6105838884783452e-10,
      "refT": 5.9258324081046254e-9,
      "refS": 2.3139908655878116e-8,
      "rel": 1.8534489540287452e-8
    },
    {
      "N": 64,
      "kind": "non-golden",
      "power": 0,
      "initialOverlap": -0.3689433183383541,
      "peak": 32.061722997926026,
      "peakS": 8.291877577386252,
      "mechanical": {
        "omega": 0.09779276742691963,
        "frac": 0.48285829960846105,
        "centroid": 0.11224837975018812
      },
      "spin": {
        "omega": 0.024448191856729907,
        "frac": 0.830085652360149,
        "centroid": 0.038370793180751685
      },
      "err": 1.6345658160332732e-10,
      "refT": 1.5760402583692157e-8,
      "refS": 7.024678083666913e-8,
      "rel": 4.104262251787865e-8
    },
    {
      "N": 64,
      "kind": "random",
      "power": 0,
      "initialOverlap": 0.5269416140530109,
      "peak": 44.07394576721002,
      "peakS": 12.017147166401614,
      "mechanical": {
        "omega": 0.14668915114037945,
        "frac": 0.43756841359864335,
        "centroid": 0.14896175639350526
      },
      "spin": {
        "omega": 0.024448191856729907,
        "frac": 0.9209361527733871,
        "centroid": 0.028810634644208744
      },
      "err": 1.631308421679023e-10,
      "refT": 6.085587478388277e-9,
      "refS": 2.2934838028731974e-8,
      "rel": 1.1548883815761912e-8
    },
    {
      "N": 64,
      "kind": "random",
      "power": 2,
      "initialOverlap": 0.8446367750002374,
      "peak": 70.8889344747776,
      "peakS": 19.27094335071193,
      "mechanical": {
        "omega": 0.09779276742691963,
        "frac": 0.39473377574573737,
        "centroid": 0.11994994613017422
      },
      "spin": {
        "omega": 0.024448191856729907,
        "frac": 0.9008879323767257,
        "centroid": 0.03020428517499929
      },
      "err": 2.6768809391342074e-11,
      "refT": 3.051224412020659e-9,
      "refS": 1.1041301206660137e-8,
      "rel": 3.6124692913350848e-9
    },
    {
      "N": 128,
      "kind": "translation",
      "power": 0,
      "initialOverlap": 0.9999999999999999,
      "peak": 172.15668530726862,
      "peakS": 29.52470108312117,
      "mechanical": {
        "omega": 0.07348754745239282,
        "frac": 0.4268633821417034,
        "centroid": 0.06590407138623788
      },
      "spin": {
        "omega": 0.012247924575398804,
        "frac": 0.8994411848939239,
        "centroid": 0.015110906549749822
      },
      "err": 1.9126034089822497e-11,
      "refT": 7.461175371981099e-9,
      "refS": 5.923232748727969e-8,
      "rel": 7.4611753719811e-9
    },
    {
      "N": 128,
      "kind": "golden",
      "power": 0,
      "initialOverlap": 0.31132938453672765,
      "peak": 53.445593892956104,
      "peakS": 9.300814334918272,
      "mechanical": {
        "omega": 0.07348754745239282,
        "frac": 0.44081660566004793,
        "centroid": 0.06940888376111314
      },
      "spin": {
        "omega": 0.012247924575398804,
        "frac": 0.8892010551898423,
        "centroid": 0.015979762239442273
      },
      "err": 5.297762228906322e-12,
      "refT": 8.746131874293184e-10,
      "refS": 2.044798108613577e-9,
      "rel": 2.809285698267071e-9
    },
    {
      "N": 128,
      "kind": "non-golden",
      "power": 0,
      "initialOverlap": -0.36702902357417466,
      "peak": 65.50487939326312,
      "peakS": 11.137535708072395,
      "mechanical": {
        "omega": 0.048991698301595214,
        "frac": 0.5706522896992642,
        "centroid": 0.06522058842681913
      },
      "spin": {
        "omega": 0.012247924575398804,
        "frac": 0.7875690587764829,
        "centroid": 0.021629380090400642
      },
      "err": 5.180078588296055e-12,
      "refT": 2.5187942998688984e-9,
      "refS": 6.016902531769119e-9,
      "rel": 6.124358899405505e-9
    },
    {
      "N": 128,
      "kind": "random",
      "power": 0,
      "initialOverlap": 0.5345082606416629,
      "peak": 90.73222365883424,
      "peakS": 16.013615685296166,
      "mechanical": {
        "omega": 0.07348754745239282,
        "frac": 0.5303534789565643,
        "centroid": 0.07548430420692062
      },
      "spin": {
        "omega": 0.012247924575398804,
        "frac": 0.9209918757364107,
        "centroid": 0.014467537857941887
      },
      "err": 5.233147248873138e-12,
      "refT": 7.071248482592996e-10,
      "refS": 1.864179921540199e-9,
      "rel": 1.3229446583489937e-9
    },
    {
      "N": 128,
      "kind": "random",
      "power": 2,
      "initialOverlap": 0.8346114617218111,
      "peak": 144.0671400588608,
      "peakS": 24.585821057395087,
      "mechanical": {
        "omega": 0.07348754745239282,
        "frac": 0.38893229955681424,
        "centroid": 0.06350753290725432
      },
      "spin": {
        "omega": 0.012247924575398804,
        "frac": 0.8895575216186045,
        "centroid": 0.015526015965963855
      },
      "err": 8.686384944667225e-13,
      "refT": 3.089976885473078e-10,
      "refS": 8.925198358156194e-10,
      "rel": 3.7022938543144704e-10
    }
  ],
  "maxErr": 1.581810331607869e-7,
  "maxAct": 2.003599064437367e-9,
  "maxRef": 5.259926645351243e-7,
  "maxMean": 1.0538445116559103e-16,
  "maxRelativeRef": 1.414213956209373e-7,
  "assertions": true
}
~~~

Exact corrected replay in JavaScript (call certificate() in Node or JS runtime):
~~~javascript
function certificate(){
const J=1,A=1,c=1,g=.5,u=.5,v=0,d=g*g/c-v,phi=(1+Math.sqrt(5))/2;
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
function norm(a,target){let z=Math.sqrt(target/dot(a,a));for(let j=0;j<a.length;j++)a[j]*=z;}
function stationary(N){
let a=Float64Array.from({length:N},(_,j)=>Math.sqrt((1+Math.tanh(N*Math.sin(2*Math.PI*(j+.5)/N)/(2*Math.PI*1.5)))/2)),b=a.map((_,j)=>a[(j+N/2)%N]),fa=a.slice(),fb=b.slice(),mu=0,nu=0,res=0,it=0;
norm(a,N/2);norm(b,N/2);
for(it=0;it<100000;it++){
for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,n=a[j]**2+b[j]**2,s=a[j]**2-b[j]**2;fa[j]=J*(2*a[j]-a[k]-a[l])+(u*n-d*s)*a[j];fb[j]=J*(2*b[j]-b[k]-b[l])+(u*n+d*s)*b[j];}
mu=dot(a,fa)/(N/2);nu=dot(b,fb)/(N/2);res=0;
for(let j=0;j<N;j++){fa[j]-=mu*a[j];fb[j]-=nu*b[j];res=Math.max(res,Math.abs(fa[j]),Math.abs(fb[j]));}
if(res<2e-11)break;
for(let j=0;j<N;j++){a[j]-=.12*fa[j];b[j]-=.12*fb[j];}
norm(a,N/2);norm(b,N/2);
}
let S=a.map((x,j)=>x*x-b[j]*b[j]),n=a.map((x,j)=>x*x+b[j]*b[j]),e=S.map(x=>-g*x/c),t=e.map((x,j)=>(x+e[(j+N-1)%N])/2),M=dot(t,t),ex=0,ds=0,nd=0,mix=0,walls=0;
for(let j=0;j<N;j++){let k=(j+1)%N;ex+=J*((a[k]-a[j])**2+(b[k]-b[j])**2)+(u-d)*(n[j]-A)**2/2+2*d*a[j]**2*b[j]**2;ds+=(S[k]-S[j])**2;nd+=(n[j]-A)**2;mix+=a[j]**2*b[j]**2;walls+=Number((S[j]>=0)!=(S[k]>=0));}
const identity=g*g/c**2*(N*A*A+nd-4*mix-ds/4);
if(res>1e-8||Math.abs(mean(S))>1e-12||ex>4*J*A||Math.abs(M-identity)>1e-10)throw Error('static check');
return {N,a,b,S,n,e,t,M,ex,ds,nd,mix,walls,mu,nu,res,it,identity};
}
function simulate(z,kind,power,dt){
const {N,a,b,S,n,e,t,M,mu,nu}=z;let y=new Float64Array(6*N),a1=y.slice(),b1=y.slice(),c1=y.slice(),d1=y.slice(),tmp=y.slice(),s0=new Float64Array(N),dn=s0.slice(),de=s0.slice(),va=n.map((x,j)=>u*x+v*S[j]+g*e[j]-mu),vb=n.map((x,j)=>u*x-v*S[j]-g*e[j]-nu);
let p=t.slice(),seed=103;
if(kind!=='translation'){
let w=[],ph=[];
for(let k=1;k<=5;k++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;w.push(k**(-power/2));ph.push(2*Math.PI*(kind==='golden'?k*k/phi**2:kind==='non-golden'?k*k/Math.sqrt(2):seed/2**32));}
p=p.map((_,j)=>w.reduce((s,x,k)=>s+x*Math.cos(2*Math.PI*(k+1)*j/N+ph[k]),0));
}
let pm=mean(p);p=p.map(x=>x-pm);norm(p,1);y.set(p,5*N);
let tt=t.map(x=>x/Math.sqrt(M)),st=S.map((_,j)=>(S[(j+1)%N]-S[(j+N-1)%N])/2),sn=Math.sqrt(dot(st,st));st=st.map(x=>x/sn);
function vars(y){for(let j=0;j<N;j++){dn[j]=2*(a[j]*y[j]+b[j]*y[2*N+j]);s0[j]=2*(a[j]*y[j]-b[j]*y[2*N+j]);de[j]=y[4*N+(j+1)%N]-y[4*N+j];}}
function rhs(y,o){vars(y);for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,F=u*dn[j],G=v*s0[j]+g*de[j];for(let h=0;h<2;h++){let x=2*h*N,w=x+N,V=h?vb[j]:va[j],r=h?b[j]:a[j];o[x+j]=J*(2*y[w+j]-y[w+k]-y[w+l])+V*y[w+j];o[w+j]=-J*(2*y[x+j]-y[x+k]-y[x+l])-V*y[x+j]-r*(F+(h?-G:G));}o[4*N+j]=y[5*N+j];o[5*N+j]=c*(de[j]-de[l])+g*(s0[j]-s0[l]);}}
function energy(y){vars(y);let H=0;for(let j=0;j<N;j++){let k=(j+1)%N;for(let h=0;h<4;h++)H+=J*(y[h*N+k]-y[h*N+j])**2;H+=va[j]*(y[j]**2+y[N+j]**2)+vb[j]*(y[2*N+j]**2+y[3*N+j]**2)+u*dn[j]**2/2+v*s0[j]**2/2+g*de[j]*s0[j]+c*de[j]**2/2+y[5*N+j]**2/2;}return H;}
let K=Math.round(4*N/dt),stride=Math.round(1/dt),ts=[],ss=[],err=0,action=0,meanp=0,peak=0,peakS=0;
for(let i=0;i<=K;i++){if(i%stride===0){let h=energy(y),P=y.subarray(5*N,6*N);err=Math.max(err,Math.abs(h-.5));action=Math.max(action,Math.abs(2*dot(a,y.subarray(0,N))),Math.abs(2*dot(b,y.subarray(2*N,3*N))));meanp=Math.max(meanp,Math.abs(mean(P)));ts.push(dot(tt,P));ss.push(dot(st,s0));peak=Math.max(peak,Math.abs(dot(tt,y.subarray(4*N,5*N))));peakS=Math.max(peakS,Math.abs(ss.at(-1)));}
if(i===K)break;rhs(y,a1);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*a1[j]/2;rhs(tmp,b1);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*b1[j]/2;rhs(tmp,c1);for(let j=0;j<y.length;j++)tmp[j]=y[j]+dt*c1[j];rhs(tmp,d1);for(let j=0;j<y.length;j++)y[j]+=dt*(a1[j]+2*b1[j]+2*c1[j]+d1[j])/6;}
function spec(x){let L=x.length,avg=mean(x),w=[];for(let k=1;k<=Math.floor(L/2);k++){let r=0,s=0;for(let j=0;j<L;j++){let f=(x[j]-avg)*(.5-.5*Math.cos(2*Math.PI*j/(L-1))),theta=2*Math.PI*k*j/L;r+=f*Math.cos(theta);s+=f*Math.sin(theta);}w.push(r*r+s*s);}let total=w.reduce((s,x)=>s+x,0),idx=w.indexOf(Math.max(...w));return {omega:2*Math.PI*(idx+1)/L,frac:w[idx]/total,centroid:w.reduce((s,x,j)=>s+x*(j+1),0)/total*2*Math.PI/L};}
return {err,action,meanp,peak,peakS,mechanical:spec(ts),spin:spec(ss),ts,ss,initialOverlap:dot(tt,p)};
}
let stat=[],dyn=[],maxErr=0,maxAct=0,maxRef=0,maxMean=0,maxRelativeRef=0;
for(const N of [32,64,128,256]){
let z=stationary(N);stat.push({N,ex:z.ex,walls:z.walls,M:z.M,MperSite:z.M/N,deficit:g*g/c**2*N-z.M,res:z.res,it:z.it,mu:z.mu,nu:z.nu,identityErr:z.M-z.identity});
if(N===256)continue;
for(const [kind,power] of [['translation',0],['golden',0],['non-golden',0],['random',0],['random',2]]){
let r=simulate(z,kind,power,.05),s=simulate(z,kind,power,.025);
maxErr=Math.max(maxErr,r.err,s.err);maxAct=Math.max(maxAct,r.action,s.action);maxMean=Math.max(maxMean,r.meanp,s.meanp);
let refT=Math.max(...r.ts.map((x,j)=>Math.abs(x-s.ts[j]))),refS=Math.max(...r.ss.map((x,j)=>Math.abs(x-s.ss[j]))),rel=Math.max(refT/Math.max(...s.ts.map(Math.abs)),refS/Math.max(...s.ss.map(Math.abs)));
maxRef=Math.max(maxRef,refT,refS);maxRelativeRef=Math.max(maxRelativeRef,rel);
dyn.push({N,kind,power,initialOverlap:s.initialOverlap,peak:s.peak,peakS:s.peakS,mechanical:s.mechanical,spin:s.spin,err:s.err,refT,refS,rel});
}}
const assertions=maxErr<1e-6&&maxAct<1e-7&&maxMean<1e-12&&maxRelativeRef<.001;
return {stat,dyn,maxErr,maxAct,maxRef,maxMean,maxRelativeRef,assertions};
}
const result=certificate();console.log(JSON.stringify(result,null,2));if(!result.assertions)throw Error('certificate tolerances');
~~~

RESUME HERE: manager to audit the conditional extensive translation inertia identity, distinguish it from a localized moving wall with wave-current rearrangement. Next measure the constrained low-frequency spectrum with a length-independent frequency resolution or direct projected linear eigenanalysis and separate true translation drift from finite window leakage; determine whether any local wall motion evades the extensive cost without violating action conservation. Do not treat the first DFT bin as a spectral discovery. No routine notification.
