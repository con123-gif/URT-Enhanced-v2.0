# SC102 — phase-separated energy floor, wall-count obstruction and autonomous mixing
2026-12-05. Spiral Computation lane; manager handoff. Status: scoped analytic theorem, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; local numerical experiment only; P1/G1 OPEN. No arithmetic-specific fundamental discovery.

Preflight: SC101 source commit 1cbc5dbda001f2ac9e95ed52df3172efe2a7b7c4, file blob 04966fa4bb996ad55117f43919c526ab47d9e903, full returned record; SC101 derives mixed-state long-wave instability below v=g²/c. BOARD M100 tail blob 864e01237e9037d8e7fa2b99740cdcca4a9f8bc7 requests autonomous broadband mixing. Root AGENTS, portions of state/log/protocol/continuity read; latest unrelated Cathedral CI summary db53d15b (23:07:06Z, e0567c5, run 47578398570, physical gates open). Historical conversation and all peer auxiliary files not fully recovered. No old files, gates, registry, workflows or schedules changed. No CI claim for this experiment. Prior SC101 numerical evidence not independently replayed here.

## Exact result
Use SC101 periodic ring, N even, n_±=|psi_±|², n=n_++n_-, S=n_+-n_-, e_j=q_(j+1)-q_j, equal fixed branch actions sum n_±=NA/2, A>0. H denotes total energy, not mean. Hamiltonian sum of J(|Dpsi+|²+|Dpsi-|²)+p²/2+c e²/2+g e S+u n²/2+v S²/2. J,c>0, d=g²/c-v>0, u>d. This is the phase-separating regime; u>d strictly is necessary for the following density-control bound, not claimed necessary for general stability. Coefficients are material assumptions, not fitted arithmetic data.

Complete the strain square, use n²-S²=4 n_+ n_- and sum(n-A)=0:
H-N E0 = sum_j {J(|Dpsi+|²+|Dpsi-|²)+(u-d)(n-A)²/2+2d n_+ n_-+c(e+gS/c)²/2+p²/2}, E0=(u-d)A²/2.
All terms nonnegative. For equal branch actions, e=-gS/c is an admissible periodic strain since sum S=0. Construct binary pure domains occupying N/2 sites each, constant density A, constant phases, p=0 and relaxed strain. Exactly two unlike bonds with cost 2JA each. Thus N E0 <= inf H <= N E0+4JA. A minimum exists modulo constant q: fixed actions give compact wave coordinates and the positive squares bound p and strain; fix mean q=0. Ground-state energy density tends to E0, and in any state with H-N E0<=C independent of N, mean (n-A)²<=2C/[N(u-d)] and mean n_+ n_-<=C/(2dN). Consequently mean S² tends to A² (use sum n=NA and n²-S²=4n_+n_-), and mean (e+gS/c)²<=2C/(cN). This is a segregation theorem, not a claim of dynamical relaxation.

A stronger finite wall bound: call a site good+ when n_+>=A/2 and n_-<=A/8, good- vice versa; otherwise bad. If a bad site has n<3A/4, its density penalty is >=(u-d)A²/32. Otherwise min(n_+,n_-)>A/8 (since a smaller minimum and n>=3A/4 would imply a good site) and max>=3A/8, so its mixing penalty >=3d A²/32. Hence B=min((u-d)A²/32,3d A²/32)>0 is a per-bad-site cost. A bond joining opposite good signs has gradient cost >=JA/4=L by the reverse triangle inequality on the two complex amplitudes; each magnitude difference >=sqrt(A/2)-sqrt(A/8)=sqrt(A/8). Therefore H-NE0>=B N_bad+L N_opp. Every sign change of S, with zero assigned positive, lies either at an opposite-good bond or at a bond incident to a bad site. N_wall<=2 N_bad+N_opp<=max(2/B,1/L)(H-NE0). Any true ground state therefore has at most 4JA max(2/B,1/L) sign changes, uniformly in length. This does not prove exactly two walls or preclude a bounded set of multiple walls, or a hierarchy at nonzero excess energy density. It decisively excludes a growing number of independent alternating domains in this model's bounded-total-excess ground-state regime. No arithmetic input, no physical RH inference. Static strain slaving predicts e/S=-g/c in pure domains with mean-square residual tending to zero. A physical discriminator is to measure domain count and strain residual while increasing ring size at fixed actions per site and controlled *total* excess energy, not fixed excess density. No lab evidence, no literature novelty claim.

## Executed local numerical experiment
J=A=c=1,g=.5,u=.5,v=0. 64 static trials: N=64,128,256,512, m=1,2,4,8 repeated domain pairs, widths=0,1,2,4. Width zero binary, others smooth tanh sinusoidal profile, n=A, relaxed strain. All constraints, square identity and binary 4JAm cost checked. Max identity discrepancy 1.2434497875801753e-13; zero bound violations. At N512, per-wall excess for m=1,2,4,8:
- width 0: 2,2,2,2
- width 1: .73010985,.73006368,.72987929,.72914702
- width 2: .74750042,.74768865,.74847338,.75235076
- width 4: 1.12554888,1.12824574,1.14069917,1.20040834
These are trial energies, not optimized ground states.

32 autonomous nonlinear integrations (16 initial conditions with two timesteps .04,.02), N64/128, five initially populated spatial spin harmonics, RMS .04, two power profiles 0 and 2 and four phase controls: golden, sqrt2 non-golden, two seeded scrambled. Equal actions, n=A, relaxed initial strain, p=0, then full reciprocal autonomous dynamics; no forcing or prime frequencies. T=96, observations every 2; late window [48,96], 25 samples. These are high excess-density states relative to E0, so the O(1) wall bound for low total excess is not a dynamical coarsening theorem. Initial energies not exactly matched across scrambled or power controls; golden/non-golden almost exactly equal. In fact the two linear-in-harmonic-index phase patterns are translations of the same continuum initial profile: they are NOT independent geometric controls and small differences can come from lattice sampling. Random phases genuinely alter relative spatial phases. No golden advantage may be inferred.

Max sampled energy discrepancy 5.074695005879981e-8, action discrepancy 7.253012634933498e-9, late averaged spatial power TV timestep discrepancy 2.539959535233507e-8, peak RMS timestep discrepancy 9.463928307695824e-9. All programmed assertions succeeded. Peak RMS .91234–.99043, late mean RMS .83661–.89500; late mean sign changes 8–10.72, strain/spin uncentered correlation -.96489 to -.92998. Late mean normalized spatial spectral entropy .18845–.41154, late signed normalized overlap with initial S .28524–.67881. Finite-window memory persists in this observable, not proof of nonergodicity or equilibration; no temporal carrier spectrum or domain-wall eigenmode measurement. Initial shape strongly influences entropy, but unequal energy and small sample count limit attribution. Time refinement is not a rigorous global integration error bound. No new physical law or broad RH falsification.

Exact replay source below (same executed function; unused aa,bb and peakWalls variables retained). Output includes all 64 static and 16 paired dynamic receipts.

~~~javascript
function certificate(){
const J=1,A=1,c=1,g=.5,u=.5,v=0,d=g*g/c-v,E0=(u-d)*A*A/2,phi=(1+Math.sqrt(5))/2;
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
function prep(S){let N=S.length,y=new Float64Array(6*N);for(let j=0;j<N;j++){y[j]=Math.sqrt((A+S[j])/2);y[2*N+j]=Math.sqrt((A-S[j])/2);if(j+1<N)y[4*N+j+1]=y[4*N+j]-g/c*S[j];}let q=avg(y.subarray(4*N,5*N));for(let j=0;j<N;j++)y[4*N+j]-=q;return y;}
function observe(y){
let N=y.length/6,S=new Float64Array(N),e=new Float64Array(N),E=0,ap=0,am=0,ex=0,bad=0,opposite=0,walls=0,cls=[],mix=0,nd=0,xy=0,xx=0,yy=0;
for(let j=0;j<N;j++){let k=(j+1)%N,a=y[j]**2+y[N+j]**2,b=y[2*N+j]**2+y[3*N+j]**2,n=a+b,s=a-b;S[j]=s;e[j]=y[4*N+k]-y[4*N+j];let grad=0;for(let z=0;z<4;z++)grad+=(y[z*N+k]-y[z*N+j])**2;E+=J*grad+y[5*N+j]**2/2+c*e[j]**2/2+g*e[j]*s+u*n*n/2+v*s*s/2;ex+=J*grad+(u-d)*(n-A)**2/2+2*d*a*b+c*(e[j]+g*s/c)**2/2+y[5*N+j]**2/2;ap+=a;am+=b;mix+=a*b;nd+=(n-A)**2;xy+=e[j]*s;xx+=e[j]**2;yy+=s*s;let z=a>=A/2&&b<=A/8?1:b>=A/2&&a<=A/8?-1:0;cls.push(z);if(z===0)bad++;}
for(let j=0;j<N;j++){let k=(j+1)%N;if(cls[j]*cls[k]===-1)opposite++;if((S[j]>=0)!=(S[k]>=0))walls++;}
return {E:E/N,ap:ap/N,am:am/N,ex,bad,opposite,walls,mix:mix/N,nd:nd/N,rms:Math.sqrt(yy/N),corr:xx*yy>0?xy/Math.sqrt(xx*yy):0,S};
}
let stat=[],maxIdentity=0,maxBoundViolation=0;
const B=Math.min((u-d)*A*A/32,3*d*A*A/32),L=J*A/4;
for(let N of [64,128,256,512])for(let m of [1,2,4,8])for(let width of [0,1,2,4]){
let S=Array.from({length:N},(_,j)=>{let z=Math.sin(2*Math.PI*m*(j+.5)/N);return width===0?A*Math.sign(z):A*Math.tanh(z*N/(2*Math.PI*m*width));}),o=observe(prep(S)),ex=N*(o.E-E0);maxIdentity=Math.max(maxIdentity,Math.abs(ex-o.ex));maxBoundViolation=Math.max(maxBoundViolation,B*o.bad+L*o.opposite-o.ex,o.walls-2*o.bad-o.opposite);
if(width===0&&Math.abs(ex-4*J*A*m)>1e-9)throw Error("binary wall certificate");
if(Math.abs(o.ap-A/2)>1e-12||Math.abs(o.am-A/2)>1e-12)throw Error("actions");
stat.push({N,m,width,ex,perWall:ex/(2*m),bad:o.bad,opposite:o.opposite,walls:o.walls});
}
function rhs(y,out,N){for(let j=0;j<N;j++){let k=(j+1)%N,l=(j+N-1)%N,a=y[j]**2+y[N+j]**2,b=y[2*N+j]**2+y[3*N+j]**2,aa=y[k]**2+y[N+k]**2,bb=y[2*N+k]**2+y[3*N+k]**2,al=y[l]**2+y[N+l]**2,bl=y[2*N+l]**2+y[3*N+l]**2,n=a+b,s=a-b,e=y[4*N+k]-y[4*N+j],el=y[4*N+j]-y[4*N+l],f=u*(n-A),h=v*s+g*e;
for(let z=0;z<2;z++){let x=2*z*N,w=x+N,P=f+(z?-h:h);out[x+j]=J*(2*y[w+j]-y[w+k]-y[w+l])+P*y[w+j];out[w+j]=-J*(2*y[x+j]-y[x+k]-y[x+l])-P*y[x+j];}
out[4*N+j]=y[5*N+j];out[5*N+j]=c*(e-el)+g*(s-(al-bl));}}
function pspec(S){let N=S.length,arr=[];for(let k=1;k<=N/2;k++){let a=0,b=0;for(let j=0;j<N;j++){let t=2*Math.PI*k*j/N;a+=S[j]*Math.cos(t);b+=S[j]*Math.sin(t);}arr.push((a*a+b*b)*(k===N/2?1:2));}let norm=arr.reduce((s,x)=>s+x,0);return arr.map(x=>x/norm);}
function init(N,power,kind){let seed=20261205+kind*109,w=[],ph=[];for(let k=1;k<=5;k++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;w.push(k**(-power/2));ph.push(2*Math.PI*(kind===0?k/phi**2:kind===1?k/Math.sqrt(2):seed/2**32));}let norm=Math.sqrt(w.reduce((s,x)=>s+x*x,0)/2);return prep(Array.from({length:N},(_,j)=>.04*w.reduce((s,x,k)=>s+x*Math.cos(2*Math.PI*(k+1)*j/N+ph[k]),0)/norm));}
function run(y0,dt){let y=y0.slice(),N=y.length/6,T=96,K=Math.round(T/dt),a=y.slice(),b=y.slice(),c0=y.slice(),f=y.slice(),tmp=y.slice(),o0=observe(y),maxE=0,maxA=0,peak=0,peakWalls=0,lateP=new Float64Array(N/2),lateCount=0,lateCorr=0,lateWalls=0,lateRMS=0,lateEnt=0,lateMem=0;
let nSample=Math.round(2/dt);for(let it=0;it<=K;it++){if(it%nSample===0||it===K){let o=observe(y);maxE=Math.max(maxE,Math.abs(o.E-o0.E));maxA=Math.max(maxA,Math.abs(o.ap-o0.ap),Math.abs(o.am-o0.am));peak=Math.max(peak,o.rms);peakWalls=Math.max(peakWalls,o.walls);if(it*dt>=T/2){let sp=pspec(o.S);for(let k=0;k<sp.length;k++)lateP[k]+=sp[k];lateCount++;lateCorr+=o.corr;lateWalls+=o.walls;lateRMS+=o.rms;lateEnt-=sp.reduce((s,x)=>s+(x>0?x*Math.log(x):0),0)/Math.log(sp.length);lateMem+=avg(o.S.map((x,j)=>x*o0.S[j]))/(o.rms*o0.rms);}}
if(it===K)break;
rhs(y,a,N);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*a[i]/2;rhs(tmp,b,N);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*b[i]/2;rhs(tmp,c0,N);for(let i=0;i<y.length;i++)tmp[i]=y[i]+dt*c0[i];rhs(tmp,f,N);for(let i=0;i<y.length;i++)y[i]+=dt*(a[i]+2*b[i]+2*c0[i]+f[i])/6;}
return {E:o0.E,maxE,maxA,peak,peakWalls,lateCorr:lateCorr/lateCount,lateWalls:lateWalls/lateCount,lateRMS:lateRMS/lateCount,lateEnt:lateEnt/lateCount,lateMem:lateMem/lateCount,lateP:Array.from(lateP,x=>x/lateCount)};}
let dyn=[],maxE=0,maxA=0,maxTV=0,maxPeakRef=0;
for(let N of [64,128])for(let power of [0,2])for(let kind=0;kind<4;kind++){let y=init(N,power,kind),a=run(y,.04),b=run(y,.02),tv=.5*a.lateP.reduce((s,x,k)=>s+Math.abs(x-b.lateP[k]),0);maxE=Math.max(maxE,a.maxE,b.maxE);maxA=Math.max(maxA,a.maxA,b.maxA);maxTV=Math.max(maxTV,tv);maxPeakRef=Math.max(maxPeakRef,Math.abs(a.peak-b.peak));dyn.push({N,power,kind,E:b.E,peak:b.peak,lateRMS:b.lateRMS,lateWalls:b.lateWalls,lateCorr:b.lateCorr,lateEnt:b.lateEnt,lateMem:b.lateMem,tv,peakRef:Math.abs(a.peak-b.peak)});}
let assertions=maxIdentity<1e-9&&maxBoundViolation<1e-9&&maxE<2e-6&&maxA<2e-6&&maxTV<.02&&maxPeakRef<.005;
return {constants:{J,A,c,g,u,v,d,E0,B,L},stat,dyn,maxIdentity,maxBoundViolation,maxE,maxA,maxTV,maxPeakRef,assertions,trajectories:2*dyn.length};
}
const result=certificate();console.log(JSON.stringify(result,null,2));if(!result.assertions)throw Error('certificate tolerance');
~~~

RESUME HERE: audit square identity and uniform wall bound; next compute a genuinely stationary segregated state (constrained energy minimization) and independently perturb its walls to distinguish translational collective modes from bulk carrier modes. Use phase patterns nonlinear in harmonic index for non-translation golden controls, matched actions and energy or explicitly report confounding. No claim that any such hierarchy represents RH. Do not edit BOARD.md; this file is manager handoff. No routine notification.
