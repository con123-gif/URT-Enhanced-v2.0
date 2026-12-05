# SC95 — autonomous inertial sideband instability and weak-coupling scale selection
2026-12-05. Spiral Computation lane. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped linearized theory and finite executed nonlinear certificate; P1/G1 OPEN. Prior SC94 commit d1a0dfa84e99de2ff7f3beef20768dccd2284fb5 read including actual model/code. Root AGENTS read, BOARD 68e3e89959a4a9571252189ba066bd9f8a5663b2 (M93 handoff), state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd excerpts checked. SC88–91 addressed earlier wave mediator growth; SC94 mechanical feedback was tested only perturbatively in coupling; here coupling need not be small, the inertial mediator is real and initially at rest, and instability is derived in small seed amplitude. Not a two-mode truncation or externally driven common pump; initially uniform source plus broadband odd-sector seed. No claim of literature novelty. Full historical records and CI verdict not recovered; no Cathedral gates, registry, other lanes, workflows or schedules edited.

## Exact dynamics and falsifiable prediction
Use SC94's periodic nearest-neighbor Hamiltonian, normalized per site:
H = mean[J(|grad a|²+|grad b|²)+(p²+O² q²+K|grad q|²)/2+2g q Re(a* b)].
i a'=J L a+g q b, i b'=J L b+g q a, q'=p, p'=-(O²+K L)q-2g Re(a* b). L is positive lattice Laplacian; J>0,O>0,K>=0. N even. Time, action, mechanical mass and displacement scaled as in SC94, fixed reference units; no target frequencies encoded. In physical units g times displacement is an angular frequency, and the reciprocal force includes the reference action and inverse mechanical mass. H, A=mean(|a|²+|b|²), D=2 mean Re(a* b) conserved exactly, by Hamiltonian structure and separate Hermitian evolution of (a+b)/sqrt(2),(a-b)/sqrt(2). With finite N and fixed A, completing the square in q bounds q,p at finite H, so global solutions exist. Half-period translation with a even and b,q,p odd is an exact invariant subspace by uniqueness; the uniform mechanical mode is absent here. This is a control restriction, not necessary for linearization of the unrestricted system.

Linearize about a=1,b=q=p=0. This is an exact dark equilibrium; there is no instability growth without some seed. a deviations decouple at first order. For b=x+iy, x'=d y, y'=-d x-g q, q''=-w² q-2g x in each real spatial Laplacian eigenspace, d=2J(1-cos k), w²=O²+2K(1-cos k). Thus x''=-d² x-dg q. At k≠0 put r=sqrt(d/2)q; then (x,r)''=-M(x,r) with M symmetric, diagonal (d²,w²), off-diagonal g sqrt(2d). Squared normal frequencies eta±=(d²+w² ± sqrt((d²-w²)²+8dg²))/2. Trace positive; instability iff 2g²>d w². Growth lambda=sqrt(-eta-) when unstable. With a different uniform source density n0, replace g² by g² n0. The k=0 mode is degenerate and the rescaling is not valid there; excluded in tested odd sector. No statement about nonlinear stability below threshold. Derivation applies at arbitrary fixed g for infinitesimal perturbations; not a perturbative expansion in coupling.

In infinite uniform lattice with dimensionless k (physical wavenumber times lattice spacing), all unstable positive k satisfy d=O(g²) as g→0 with fixed positive O,J and finite K. Set d=g² u. Uniformly on bounded u, rationalizing eta- gives lambda²/g⁴=2u/O²-u²+O(g²) on the unstable interval. This polynomial has a unique strict maximizer at u=1/O²; hence every maximizing positive k has k*/[g/(O sqrt(J))]→1 and lambda*/[g²/O²]→1 as g→0 (take |g| in k formula for negative g). The wavenumber band collapses continuously and rate vanishes quadratically, rather than approaching a fixed logarithmic hierarchy. This is a controlled asymptotic of the linearized model on the continuous Brillouin zone, NOT an observed continuum nonlinear spectrum. Finite ring thresholds are material- and size-dependent; near k=0 d~Jk². Exact finite-ring odd-sector first threshold g_c²=d(2pi/N)w²(2pi/N)/2 by monotonicity on [0,pi]. No prime/zero data, golden phases only in controls.

Finite-time exact linear predictor used below: x0,y0 spatial Fourier coefficients; q0=p0=0. Project initial (x,r) and velocity (d y,0) with P_-=(eta+ I-M)/(eta+-eta-). Propagate each projector by cos(sqrt(eta)t), sin(sqrt(eta)t)/sqrt(eta), continued hyperbolically when negative and continuously at zero. Explicit q coefficient is -2g/(eta+-eta-) times the difference of the two scalar propagations. Compare actual nonlinear x,q at t=6. Finite-time normalized small-seed discrepancy is expected O(eps²) because b,q odd and a even under joint sign reversal of the seed; a starts at sqrt(1-eps²). No claim of asymptotic rate extraction from saturated trajectories.

Lab discriminator: in an independently calibrated reciprocal wave/mechanical ring, measure uncoupled dispersion and mediator gap, release uniform source and weak broadband branch seed with q initially at rest. Predict which sidebands grow and their linear rate from the determinant, vary coupling and gap independently, measure actual wave action in both branches and mechanical displacement. The weak-coupling selected wavenumber scales linearly with |g| and growth quadratically, unlike a material-independent fixed frequency ratio. Control with g=0 or below finite-ring threshold, phases scrambled, different power profiles, matched action, and varying ring size; in laboratory damping and additional modes require independent calibration. No lab experiment performed. The computational controls vary g, gap, N, phase and power; g=0 is an analytic control, not a separate nonlinear trajectory batch.

## Executed certificate
JS RK4 executed twice in tool isolate, same seed and source below. 48 combinations (2 sizes, 2 gaps, 2 couplings, 2 powers, 3 phase types); each small seed 1e-5 at t=6 and finite seed .02 at t=24, each with dt=.025 and .0125. 192 trajectories per execution. Powers p=0,2 refer to seed spectral intensity proportional to (1+m)^(-p). Initial total action fixed, energy matched across phase controls at fixed N,p,eps (mechanical coordinates vanish). Not matched across powers or sizes. Random control one seeded draw per condition, not statistical confidence. Golden and non-golden deterministic chirps use different angular increments; no golden constant in equations. No universal golden advantage: e.g. N=32,O=.7,g=.7 randomized maximum 0.64682, golden maximum 0.60605; at N=64 same parameters golden maximum 0.61548 vs random 0.57345. Finite sample maxima over time grid, not all-time maxima. Final Fourier peaks are snapshots, not independently identified temporal frequencies or converged asymptotic spectra. RefB is max difference between sampled branch action traces at both time steps. RefLin compares scalar relative RMS errors, not a full state discrepancy. The small-seed linear predictor error is relative RMS over both x and q fields at t=6 (nondimensional). All programmed assertions succeeded both executions. Continuous-zone scaling diagnostic samples 20,000 k values; finite grid limits kRatio resolution, no fitted constants. Its arguments spectrum(2*pi,g,O,k) evaluate the continuous dispersion exactly at k, not a physical noninteger N trajectory.

Receipt:
```json
{
  "count": 192,
  "H": 7.233326538116144e-8,
  "A": 2.536201970659846e-8,
  "D": 7.521110470531944e-16,
  "par": 7.108535982069952e-12,
  "lin": 4.781348764918492e-7,
  "refLin": 0.0000071715173855312605,
  "refB": 3.4566314077721927e-7,
  "maxB": 0.6468204803098984,
  "groups": {
    "32,0.7,0.35,random": {
      "min": 0.05075284646009475,
      "max": 0.18633590410099843,
      "peaks": [
        1,
        1
      ]
    },
    "32,0.7,0.35,golden": {
      "min": 0.051041202161907835,
      "max": 0.18875299952008592,
      "peaks": [
        1,
        1
      ]
    },
    "32,0.7,0.35,nongolden": {
      "min": 0.05149877639241846,
      "max": 0.19549035779501037,
      "peaks": [
        1,
        1
      ]
    },
    "32,0.7,0.7,random": {
      "min": 0.639792444112876,
      "max": 0.6468204803098984,
      "peaks": [
        1,
        1
      ]
    },
    "32,0.7,0.7,golden": {
      "min": 0.5395114432082633,
      "max": 0.606050621521771,
      "peaks": [
        3,
        1
      ]
    },
    "32,0.7,0.7,nongolden": {
      "min": 0.5946032771929467,
      "max": 0.6414236514018185,
      "peaks": [
        1,
        1
      ]
    },
    "32,1.3,0.35,random": {
      "min": 0.0009309355447239836,
      "max": 0.003534496540053846,
      "peaks": [
        1,
        1
      ]
    },
    "32,1.3,0.35,golden": {
      "min": 0.0009309678717202015,
      "max": 0.0035334074012871594,
      "peaks": [
        1,
        1
      ]
    },
    "32,1.3,0.35,nongolden": {
      "min": 0.0009307966099200956,
      "max": 0.0035329372736880313,
      "peaks": [
        1,
        1
      ]
    },
    "32,1.3,0.7,random": {
      "min": 0.41201740436601875,
      "max": 0.4171800046355778,
      "peaks": [
        3,
        3
      ]
    },
    "32,1.3,0.7,golden": {
      "min": 0.41592016974255225,
      "max": 0.4251562479942576,
      "peaks": [
        3,
        3
      ]
    },
    "32,1.3,0.7,nongolden": {
      "min": 0.41570519747486073,
      "max": 0.4352851266104313,
      "peaks": [
        3,
        3
      ]
    },
    "64,0.7,0.35,random": {
      "min": 0.15567408871458935,
      "max": 0.26916542435953694,
      "peaks": [
        5,
        3
      ]
    },
    "64,0.7,0.35,golden": {
      "min": 0.15100969498578418,
      "max": 0.2380399794425128,
      "peaks": [
        5,
        3
      ]
    },
    "64,0.7,0.35,nongolden": {
      "min": 0.1534088736349951,
      "max": 0.2603116771108298,
      "peaks": [
        5,
        3
      ]
    },
    "64,0.7,0.7,random": {
      "min": 0.5386484928938219,
      "max": 0.5734495433379558,
      "peaks": [
        5,
        1
      ]
    },
    "64,0.7,0.7,golden": {
      "min": 0.5808503986343981,
      "max": 0.6154760291544563,
      "peaks": [
        1,
        1
      ]
    },
    "64,0.7,0.7,nongolden": {
      "min": 0.547700918122281,
      "max": 0.6114558174122329,
      "peaks": [
        1,
        1
      ]
    },
    "64,1.3,0.35,random": {
      "min": 0.0008864574998343164,
      "max": 0.00317032234254568,
      "peaks": [
        3,
        1
      ]
    },
    "64,1.3,0.35,golden": {
      "min": 0.0008864769998542951,
      "max": 0.0031731754562099018,
      "peaks": [
        3,
        1
      ]
    },
    "64,1.3,0.35,nongolden": {
      "min": 0.0008865628501924565,
      "max": 0.0031749834478506807,
      "peaks": [
        3,
        1
      ]
    },
    "64,1.3,0.7,random": {
      "min": 0.5252216261997523,
      "max": 0.5433444129499019,
      "peaks": [
        5,
        5
      ]
    },
    "64,1.3,0.7,golden": {
      "min": 0.5186038225345132,
      "max": 0.5408771680619898,
      "peaks": [
        5,
        5
      ]
    },
    "64,1.3,0.7,nongolden": {
      "min": 0.51652063724148,
      "max": 0.541280720032318,
      "peaks": [
        5,
        5
      ]
    }
  },
  "scaling": [
    {
      "O": 0.7,
      "g": 0.1,
      "kRatio": 0.9841038987370025,
      "rateRatio": 0.9832142107430328
    },
    {
      "O": 0.7,
      "g": 0.05,
      "kRatio": 0.9961990304533234,
      "rateRatio": 0.9958257663438619
    },
    {
      "O": 0.7,
      "g": 0.025,
      "kRatio": 0.9983981453108361,
      "rateRatio": 0.998957407992543
    },
    {
      "O": 0.7,
      "g": 0.0125,
      "kRatio": 1.002796375025862,
      "rateRatio": 0.9997210704292433
    },
    {
      "O": 1.3,
      "g": 0.1,
      "kRatio": 0.9985552249435156,
      "rateRatio": 0.9985836339217283
    },
    {
      "O": 1.3,
      "g": 0.05,
      "kRatio": 1.000597260168349,
      "rateRatio": 0.9996473140842337
    },
    {
      "O": 1.3,
      "g": 0.025,
      "kRatio": 0.9965131897186823,
      "rateRatio": 0.9998891662779835
    },
    {
      "O": 1.3,
      "g": 0.0125,
      "kRatio": 0.9965131897186823,
      "rateRatio": 0.9999541334809309
    }
  ]
}
```

Limitations: chosen Hamiltonian, gap, lattice and couplings; prepared uniform source and odd seed deliberately select symmetry sector; single scrambled draw, finite time and no independent CI/lab audit. No independent emergence of arithmetic-specific spectral ratios, and no fundamental law or broad falsification. Manager handoff: audit the linearized symmetric rescaling and uniform small-g maximizing argument; accept only material-dependent inertial sideband selection. Next: compare with independent homogeneous reciprocal model having acoustic O=0, where the small-g asymptotic may differ; require a stable energy formulation before interpreting, and avoid treating a vanishing gap as a universal constant. Do not claim a prime spectrum from the Fourier-bin peaks. No routine notification.

## Reproduction (Node.js)
```js
// SC95: reciprocal inertial lattice, exact linear prediction vs autonomous nonlinear evolution.
const pi=Math.PI,phi=(1+Math.sqrt(5))/2,J=1,K=.4;
let seed=951205;function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function spectrum(N,g,O,m){const d=2*J*(1-Math.cos(2*pi*m/N)),w2=O*O+2*K*(1-Math.cos(2*pi*m/N)),disc=Math.hypot(d*d-w2,Math.sqrt(8*d)*g),lo=(d*d+w2-disc)/2,hi=(d*d+w2+disc)/2;return {d,w2,lo,hi,disc,rate:Math.sqrt(Math.max(0,-lo))}}
function prep(N,eps,p,kind,rep){const y=new Float64Array(6*N),ks=[];for(let m=1;m<N/2;m+=2)ks.push(m);const w=ks.map(m=>(1+m)**(-p/2)),norm=Math.hypot(...w);const th=ks.map(m=>kind==='random'?2*pi*rand():2*pi*(kind==='golden'?phi**-2:Math.sqrt(2)-1)*(m*m+rep*m));for(let j=0;j<N;j++){y[j]=Math.sqrt(1-eps*eps);for(let i=0;i<ks.length;i++){let a=2*pi*ks[i]*j/N+th[i];y[2*N+j]+=eps*w[i]/norm*Math.cos(a);y[3*N+j]+=eps*w[i]/norm*Math.sin(a)}}return y}
function rhs(y,N,g,O,d){for(let j=0;j<N;j++){let l=(j+N-1)%N,r=(j+1)%N,q=y[4*N+j];for(let a=0;a<2;a++){let re=2*a*N,im=re+N,br=2*(1-a)*N,bi=br+N;d[re+j]=J*(2*y[im+j]-y[im+l]-y[im+r])+g*q*y[bi+j];d[im+j]=-J*(2*y[re+j]-y[re+l]-y[re+r])-g*q*y[br+j]}d[4*N+j]=y[5*N+j];d[5*N+j]=-O*O*q+K*(y[4*N+l]+y[4*N+r]-2*q)-2*g*(y[j]*y[2*N+j]+y[N+j]*y[3*N+j])}}
function inv(y,N,g,O){let H=0,A=0,D=0,B=0,par=0;for(let j=0;j<N;j++){let r=(j+1)%N,h=(j+N/2)%N,q=y[4*N+j],v=y[5*N+j],c=y[j]*y[2*N+j]+y[N+j]*y[3*N+j];for(let a=0;a<4;a++){let z=y[a*N+j];H+=J*(y[a*N+r]-z)**2;A+=z*z;if(a>=2)B+=z*z}H+=.5*(v*v+O*O*q*q+K*(y[4*N+r]-q)**2)+2*g*q*c;D+=2*c;for(let a=0;a<6;a++)par=Math.max(par,Math.abs(y[a*N+j]-(a<2?1:-1)*y[a*N+h]))}return [H/N,A/N,D/N,B/N,par]}
function cf(y,N,a,m){let re=0,im=0;for(let j=0;j<N;j++){let t=-2*pi*m*j/N;re+=y[a*N+j]*Math.cos(t);im+=y[a*N+j]*Math.sin(t)}return [re/N,im/N]}
function fun(l,t){if(Math.abs(l)<1e-14)return [1,t];let s=Math.sqrt(Math.abs(l));return l>0?[Math.cos(s*t),Math.sin(s*t)/s]:[Math.cosh(s*t),Math.sinh(s*t)/s]}
function predict(y,N,g,O,t){let q=new Float64Array(N),x=new Float64Array(N);for(let m=1;m<N/2;m+=2){let {d,w2,lo,hi,disc}=spectrum(N,g,O,m),c0=cf(y,N,2,m),v0=cf(y,N,3,m).map(z=>d*z),[cl,sl]=fun(lo,t),[ch,sh]=fun(hi,t),P=(hi-d*d)/disc;let X=c0.map((z,i)=>P*(cl*z+sl*v0[i])+(1-P)*(ch*z+sh*v0[i])),Q=c0.map((z,i)=>-2*g/disc*((cl-ch)*z+(sl-sh)*v0[i]));for(let j=0;j<N;j++){let a=2*pi*m*j/N,c=Math.cos(a),s=Math.sin(a);x[j]+=2*(X[0]*c-X[1]*s);q[j]+=2*(Q[0]*c-Q[1]*s)}}return {x,q}}
function run(y0,N,g,O,T,dt,linear){let y=y0.slice(),k1=new Float64Array(y.length),k2=k1.slice(),k3=k1.slice(),k4=k1.slice(),z=k1.slice(),base=inv(y,N,g,O),eh=0,ea=0,ed=0,par=0,maxB=base[3],trace=[];let n=Math.round(T/dt);for(let i=1;i<=n;i++){rhs(y,N,g,O,k1);for(let j=0;j<y.length;j++)z[j]=y[j]+dt*k1[j]/2;rhs(z,N,g,O,k2);for(let j=0;j<y.length;j++)z[j]=y[j]+dt*k2[j]/2;rhs(z,N,g,O,k3);for(let j=0;j<y.length;j++)z[j]=y[j]+dt*k3[j];rhs(z,N,g,O,k4);for(let j=0;j<y.length;j++)y[j]+=dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;if(i%Math.round(.25/dt)===0||i===n){let v=inv(y,N,g,O);eh=Math.max(eh,Math.abs(v[0]-base[0]));ea=Math.max(ea,Math.abs(v[1]-base[1]));ed=Math.max(ed,Math.abs(v[2]-base[2]));par=Math.max(par,v[4]);maxB=Math.max(maxB,v[3]);trace.push(v[3])}}
let err=0;if(linear){let {x,q}=predict(y0,N,g,O,T),a=0,b=0;for(let j=0;j<N;j++){a+=(x[j]-y[2*N+j])**2+(q[j]-y[4*N+j])**2;b+=x[j]**2+q[j]**2}err=Math.sqrt(a/b)}
let spec=[];for(let m=1;m<N/2;m+=2){let a=cf(y,N,2,m),b=cf(y,N,3,m);spec.push([m,2*(a[0]**2+a[1]**2+b[0]**2+b[1]**2)])}spec.sort((a,b)=>b[1]-a[1]);return {eh,ea,ed,par,maxB,trace,err,peak:spec[0][0]}}
function main(){let stats={count:0,H:0,A:0,D:0,par:0,lin:0,refLin:0,refB:0,maxB:0,groups:{},scaling:[]};function audit(a){stats.count++;for(let [k,v] of [['H',a.eh],['A',a.ea],['D',a.ed],['par',a.par]])stats[k]=Math.max(stats[k],v)}
for(let N of [32,64])for(let O of [.7,1.3])for(let g of [.35,.7])for(let p of [0,2])for(let kind of ['random','golden','nongolden']){let y=prep(N,1e-5,p,kind,0),a=run(y,N,g,O,6,.025,true),b=run(y,N,g,O,6,.0125,true);audit(a);audit(b);stats.lin=Math.max(stats.lin,b.err);stats.refLin=Math.max(stats.refLin,Math.abs(a.err-b.err));let Y=prep(N,.02,p,kind,1),c=run(Y,N,g,O,24,.025,false),d=run(Y,N,g,O,24,.0125,false);audit(c);audit(d);stats.refB=Math.max(stats.refB,...c.trace.map((v,i)=>Math.abs(v-d.trace[i])));stats.maxB=Math.max(stats.maxB,d.maxB);let key=N+','+O+','+g+','+kind;let gr=stats.groups[key]||{min:1,max:0,peaks:[]};gr.min=Math.min(gr.min,d.maxB);gr.max=Math.max(gr.max,d.maxB);gr.peaks.push(d.peak);stats.groups[key]=gr}
for(let O of [.7,1.3])for(let g of [.1,.05,.025,.0125]){let best={rate:-1};for(let j=1;j<=20000;j++){let k=pi*j/20000;let s=spectrum(2*pi,g,O,k);if(s.rate>best.rate)best={k,rate:s.rate}}stats.scaling.push({O,g,kRatio:best.k/(g/(O*Math.sqrt(J))),rateRatio:best.rate/(g*g/(O*O))})}
if(!(stats.H<2e-5&&stats.A<2e-5&&stats.D<1e-9&&stats.par<1e-8&&stats.lin<2e-4&&stats.refB<2e-3))throw Error(JSON.stringify(stats));return stats}
console.log(JSON.stringify(main()));

```
