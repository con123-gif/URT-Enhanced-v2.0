# X81 — negative shape curvature excludes stable nonrotating homothetic attractive inverse-square clocks (2026-12-05)

Research Synthesis lane, manager handoff; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped trace identity and exact instability of nonrotating central configurations. Independent audit pending. P1/G1 open. Preflight AGENTS a45bff80, RESEARCH_STATE 91e1c96f, RESEARCH_LOG 4fccb595, protocol ca67d897, continuity 61459cfd, BOARD 3a0f0f14 (M79), EXPOSITION 920416bc, OBLIGATIONS f1b44be5; X80 be9f8cc7; unrelated CI 47461440960 PASS. Searched main records and folder names for homothetic/superharmonic/central configuration/inverse square/shape clock; not all auxiliary notes and prior conversations searched. X79–80 concern finite symmetric three-body bending, not arbitrary stationary shapes. M79 concerns a separate dissipative material setting. No other owner files, schedules or gates changed.

Hypothesis: changing masses, pair strengths or number of particles might yield a stable marginal escape logarithmic clock in a nonrotating self-similar attractive inverse-square system. Test intrinsic shape curvature, not a fitted spectrum or arithmetic input. Exact obstruction for all positive masses and pair strengths (at least one nonzero) in spatial dimension k=2 or 3, N>=3, at every collision-free stationary shape. This does not exclude rotation, finite-amplitude nonsymmetric periodic shapes, other field degrees of freedom, mixed signs or other interactions. In particular not a universal no-go for RH or logarithmic clocks.

Mass-weighted COM coordinates x_i=sqrt(m_i)(q_i-Q), dimension d=k(N-1), R=||x||, y=x/R. Potential U(x)=-sum g_ij/|q_i-q_j|^s, s>0, homogeneous degree -s. Work in arbitrary calibrated units; x has units sqrt(mass)*length, U energy, Hessian energy/x^2 = time^-2 in full physical x. For fixed reference R0 use dimensionless y, angular potential V(y)=R0^s U(R0 y) (units energy*x^s); equivalent dimensionless derivation below with R0 and time unit set to 1. The COM Laplacian of each translation-invariant pair equals its full mass-weighted Laplacian, because gradients along removed COM coordinates vanish. Direct radial differentiation yields Delta U=-sum g_ij s(s+2-k)(1/m_i+1/m_j) r_ij^(-s-2). Polar decomposition at R=1 gives intrinsic spherical Hessian trace T=Delta_S V=Delta U+s(d-2-s)U. Here V=U on unit sphere in chosen units. This identity does not need stationarity. For s=2, k=2,3 and d>=4 both terms are nonpositive, first strictly negative, so T<0 everywhere collision-free. A negative trace is a statement about local curvature, not an eigenvalue density and not a count of physical frequencies. There is no local minimum of the attractive shape potential, regardless of masses or positive coupling strengths. At a stationary shape at least one negative eigenvalue lambda<=T/(d-1)<0; global rotation directions are zero at a stationary shape, so the negative direction is a physical deformation. This is also valid for positive strengths on a sparse graph provided at least one attractive pair and the shape is collision-free. N=2 has flat angular potential and is a null control, not a shape oscillator.

Dynamics: at s=2 exact E=0 nonrotating homothetic escape has R^2=1+2vt, v=sqrt(-2V(y0)), y=y0, dtau/dt=R^-2. This follows from radial kinetic E=Rdot^2/2+V/R² and Newton's equations; no prescribed expansion. The full shape equation is y''+||y'||² y=-grad_S V(y) in tau (primes), hence at stationary y0 an eigenmode satisfies eta''=-lambda eta. Perturbations tangent to sphere with tangent velocities have zero first-order energy/radial variation; can adjust initial radial speed at second order to impose exact E=0. Negative eigenvalue gives exp(sqrt(-lambda) tau) growth and physical-time algebraic growth (1+2vt)^[sqrt(-lambda)/(2v)]. In units with dimensionful mass-weighted R, tau has units time/R², v=R Rdot has units R²/time, and lambda is Hessian of V=R²U with units R^4/time², so exponent dimensionless. No late-time finite perturbation extrapolation. Trace supplies a lower bound on the fastest linear exponent, not the measured exact rate. No proof for a rotating relative equilibrium (gyroscopic terms can matter), or arbitrary periodic orbit. Generic s controls use the static curvature formula only; homothetic marginal escape gives R proportional to shifted t^[2/(s+2)], so logarithmic tau integral specifically at s=2, not every negative curvature system.

Numerical test: independently sum great-circle second differences over an orthonormal COM/radial-free tangent frame, compare Richardson extrapolation with analytical Laplacian. Equilibria are independently checked by tangent force residual. Regular polygons and random-mass/strength collinear central configurations (root found from accelerations), random nonstationary geometries, two-body null and generic s controls. No direct nonlinear integration or eigenvalue diagonalization performed; this is a concrete local acceleration/curvature experiment and exact dynamical prediction. No zeta/prime values. The control geometries and interaction family are investigator selected, not derived from fields; singular instantaneous potential not a relativistic causal completion. No peer audit/lab validation. Independent physical observable: calibrate masses and pair force, prepare nonrotating marginal homothetic escape, track normalized shape along independently measured negative curvature direction and compare exponent bound via R(t), not clock indexing. At a generic negative curvature direction only initial acceleration sign is guaranteed; eigenmode growth is a separate consequence of symmetric Hessian. The sum of infinitesimal restoring curvatures, not their frequency spacing, discriminates stable from unstable here. No evidence of an emergent arithmetic spectrum.

Local executed results (all assertions passed): {
  "cases": 152,
  "centralInverseSquare": 20,
  "maxTraceError": 2.1846873670115573e-7,
  "maxCentralGradient": 4.794502764907283e-15,
  "minGrowthLower": 0.4472135954999579,
  "maxGrowthLower": 0.9805806756909201,
  "maxInverseSquareTrace": -7.999999999999999,
  "powerControlMaxTrace": {
    "1": -2.9999999999999996,
    "3": -15,
    "0.5": -0.7893005979881523,
    "1.5": -5.25,
    "2.5": -11.249999999999996
  }
}

Exact executed JavaScript (Node):
```javascript
function experiment(){
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>Math.sqrt(dot(a,a)), unit=a=>a.map(x=>x/norm(a)), sub=(a,b)=>a.map((x,i)=>x-b[i]), mul=(a,b)=>a.map(x=>x*b);
const assert=(v,m)=>{if(!v)throw Error(m)};
let seed=918137; const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function setup(k,m,g,s,p){
const N=m.length,M=m.reduce((a,b)=>a+b),D=N*k,d=(N-1)*k;
let cm=Array.from({length:k},(_,j)=>m.reduce((a,b,i)=>a+b*p[i][j],0)/M);
let x=unit(p.flatMap((a,i)=>a.map((v,j)=>Math.sqrt(m[i])*(v-cm[j]))));
function calc(y){
let U=0,L=0,G=Array(D).fill(0);
for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){
let z=Array.from({length:k},(_,l)=>y[i*k+l]/Math.sqrt(m[i])-y[j*k+l]/Math.sqrt(m[j])),r=norm(z),a=g[i][j];
U-=a*r**(-s);
L-=a*s*(s+2-k)*(1/m[i]+1/m[j])*r**(-s-2);
for(let l=0;l<k;l++){let f=a*s*r**(-s-2)*z[l];G[i*k+l]+=f/Math.sqrt(m[i]);G[j*k+l]-=f/Math.sqrt(m[j]);}
}return {U,L,G};
}
let base=Array.from({length:k},(_,l)=>Array.from({length:D},(_,i)=>i%k===l?Math.sqrt(m[Math.floor(i/k)]/M):0));base.push(x);
let tangent=[];
for(let i=0;i<D;i++){let v=Array.from({length:D},(_,j)=>+(i===j));for(const u of [...base,...tangent])v=sub(v,mul(u,dot(v,u)));if(norm(v)>1e-9)tangent.push(unit(v));}
assert(tangent.length===d-1,'dimension');
let {U,L,G}=calc(x),grad=norm(sub(G,mul(x,-s*U)));
let exact=L+s*(d-2-s)*U;
function trace(h){let vals=tangent.map(v=>{let plus=x.map((a,i)=>a*Math.cos(h)+v[i]*Math.sin(h)),minus=x.map((a,i)=>a*Math.cos(h)-v[i]*Math.sin(h));return (calc(plus).U+calc(minus).U-2*U)/(h*h)});return [vals.reduce((a,b)=>a+b),Math.min(...vals)]}
let coarse=trace(2e-4),fine=trace(1e-4),rich=(4*fine[0]-coarse[0])/3,err=Math.abs(rich-exact)/Math.max(1,Math.abs(exact));
assert(err<3e-5,'trace '+err);
if(s===2&&N>=3&&k<=3)assert(exact<0,'negative');
return {k,N,s,gradRel:grad/Math.abs(U),tracePerAbsU:exact/Math.abs(U),traceError:err,minCurvaturePerAbsU:fine[1]/Math.abs(U),growthLower:s===2&&exact<0?Math.sqrt(-exact/(d-1))/(2*Math.sqrt(-2*U)):null};
}
function strengths(N,random){return Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>j>i?(random?.5+rnd():1):0))}
function polygon(k,N){return Array.from({length:N},(_,i)=>Array.from({length:k},(_,j)=>j===0?Math.cos(2*Math.PI*i/N):j===1?Math.sin(2*Math.PI*i/N):0))}
function collinear(k,m,g,s){function f(x){let p=[0,x,1],a=[0,0,0];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let F=s*g[i][j]/(p[j]-p[i])**(s+1);a[i]+=F/m[i];a[j]-=F/m[j]}return a[1]-a[0]-x*(a[2]-a[0])}
let l=1e-6,r=1-l;assert(f(l)<0&&f(r)>0,'root bracket');for(let n=0;n<65;n++){let t=(l+r)/2;if(f(t)>0)r=t;else l=t}
return [0,(l+r)/2,1].map(x=>[x,...Array(k-1).fill(0)]);}
let rows=[];
for(let k of [2,3])for(let s of [.5,1,1.5,2,2.5,3])for(let N of [3,4,6,8]){let a=setup(k,Array(N).fill(1),strengths(N,false),s,polygon(k,N));assert(a.gradRel<1e-10,'polygon equilibrium');rows.push({...a,type:'polygon'});}
for(let k of [2,3])for(let s of [.5,1,1.5,2,2.5,3])for(let i=0;i<6;i++){let m=Array.from({length:3},()=>.5+rnd()),g=strengths(3,true),a=setup(k,m,g,s,collinear(k,m,g,s));assert(a.gradRel<1e-10,'collinear equilibrium');rows.push({...a,type:'random-mass-strength collinear'});}
for(let k of [2,3])for(let N of [3,5,8])for(let i=0;i<5;i++){let p=Array.from({length:N},(_,j)=>Array.from({length:k},(_,l)=>l===0?j+.3*rnd():rnd())),m=Array.from({length:N},()=>.5+rnd());rows.push({...setup(k,m,strengths(N,true),2,p),type:'random nonstationary shape'});}
for(let k of [2,3]){let a=setup(k,[.7,1.3],strengths(2,true),2,[[0,...Array(k-1).fill(0)],[1,...Array(k-1).fill(0)]]);assert(Math.abs(a.tracePerAbsU)<1e-12,'two-body null');rows.push({...a,type:'two-body null'});}
let eq=rows.filter(r=>r.s===2&&r.N>=3&&r.type!=='random nonstationary shape');
return {rows,summary:{cases:rows.length,centralInverseSquare:eq.length,maxTraceError:Math.max(...rows.map(r=>r.traceError)),maxCentralGradient:Math.max(...rows.filter(r=>r.type!=='random nonstationary shape').map(r=>r.gradRel)),minGrowthLower:Math.min(...eq.map(r=>r.growthLower)),maxGrowthLower:Math.max(...eq.map(r=>r.growthLower)),maxInverseSquareTrace:Math.max(...rows.filter(r=>r.s===2&&r.N>=3).map(r=>r.tracePerAbsU)),powerControlMaxTrace:Object.fromEntries([.5,1,1.5,2.5,3].map(s=>[s,Math.max(...rows.filter(r=>r.s===s).map(r=>r.tracePerAbsU))]))}};
}
console.log(JSON.stringify(experiment(),null,2));
```

Complete numerical output:
```json
{
  "rows": [
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.222667921231423e-16,
      "tracePerAbsU": -1.25,
      "traceError": 4.7213234211085364e-8,
      "minCurvaturePerAbsU": -0.6250000221067845,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 0.5,
      "gradRel": 1.0200963996253042e-16,
      "tracePerAbsU": -2.6020015705714115,
      "traceError": 7.354952787025721e-8,
      "minCurvaturePerAbsU": -0.6732342506603731,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 0.5,
      "gradRel": 2.354984022333688e-16,
      "tracePerAbsU": -5.654524242052149,
      "traceError": 2.437789960227637e-8,
      "minCurvaturePerAbsU": -1.216062896237589,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 0.5,
      "gradRel": 2.0682925455303012e-16,
      "tracePerAbsU": -9.232558213632537,
      "traceError": 6.780068591416014e-8,
      "minCurvaturePerAbsU": -1.455491271718192,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 3.2194232711732617e-16,
      "tracePerAbsU": -2.9999999999999996,
      "traceError": 1.512373238988908e-8,
      "minCurvaturePerAbsU": -1.5000000056867673,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 1,
      "gradRel": 1.9652900292331355e-16,
      "tracePerAbsU": -6.477592250072519,
      "traceError": 9.978565953436935e-9,
      "minCurvaturePerAbsU": -1.6938964814968804,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 1,
      "gradRel": 6.827858250325523e-16,
      "tracePerAbsU": -15.241113556973882,
      "traceError": 1.9907084578735484e-8,
      "minCurvaturePerAbsU": -3.436168671644626,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 1,
      "gradRel": 5.653259276753035e-16,
      "tracePerAbsU": -27.00081406846957,
      "traceError": 3.8487484343168875e-8,
      "minCurvaturePerAbsU": -4.366654128314065,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 4.3972055203971093e-16,
      "tracePerAbsU": -5.25,
      "traceError": 7.0173420513561915e-9,
      "minCurvaturePerAbsU": -2.6250000395577904,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 1.5,
      "gradRel": 3.5971859561865737e-16,
      "tracePerAbsU": -11.718738017405299,
      "traceError": 9.384599972595873e-9,
      "minCurvaturePerAbsU": -3.092442940421994,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 1.5,
      "gradRel": 1.3258653036585293e-15,
      "tracePerAbsU": -29.646069793140217,
      "traceError": 2.03306070891155e-8,
      "minCurvaturePerAbsU": -6.908039461955695,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 1.5,
      "gradRel": 8.569410984956697e-16,
      "tracePerAbsU": -56.408954302125615,
      "traceError": 7.83051249501041e-9,
      "minCurvaturePerAbsU": -9.21466770769908,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 6.419073189734719e-16,
      "tracePerAbsU": -7.999999999999999,
      "traceError": 8.85302823642557e-9,
      "minCurvaturePerAbsU": -4.000000064507959,
      "growthLower": 0.5773502691896257,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 2,
      "gradRel": 5.905856418790109e-16,
      "tracePerAbsU": -18.400000000000002,
      "traceError": 5.43386352339202e-9,
      "minCurvaturePerAbsU": -4.8933334539924545,
      "growthLower": 0.6782329983125268,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 2,
      "gradRel": 2.1193106068767447e-15,
      "tracePerAbsU": -49.59999999999999,
      "traceError": 4.5312306110715164e-9,
      "minCurvaturePerAbsU": -11.819048630795374,
      "growthLower": 0.8299933065325821,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 1.2815248463681967e-15,
      "tracePerAbsU": -99.99999999999997,
      "traceError": 7.177120442931828e-9,
      "minCurvaturePerAbsU": -16.344511454322156,
      "growthLower": 0.9805806756909201,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.1981415773176703e-15,
      "tracePerAbsU": -11.249999999999996,
      "traceError": 4.103740728303956e-9,
      "minCurvaturePerAbsU": -5.62500011014322,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 2.5,
      "gradRel": 5.327081030030211e-16,
      "tracePerAbsU": -26.578665542697735,
      "traceError": 9.883442798179626e-9,
      "minCurvaturePerAbsU": -7.115132028881802,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 2.5,
      "gradRel": 3.0645459478688655e-15,
      "tracePerAbsU": -75.60532711277762,
      "traceError": 4.805251699549195e-9,
      "minCurvaturePerAbsU": -18.280342055601782,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2.5,
      "gradRel": 2.655867076763782e-15,
      "tracePerAbsU": -159.2897826615109,
      "traceError": 3.738878878049243e-9,
      "minCurvaturePerAbsU": -25.909512288429127,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 1.2530005088549035e-15,
      "tracePerAbsU": -15,
      "traceError": 9.950612580824885e-10,
      "minCurvaturePerAbsU": -7.500000235675469,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 4,
      "s": 3,
      "gradRel": 4.660850642872926e-16,
      "tracePerAbsU": -36.29602011319797,
      "traceError": 8.597608625487266e-9,
      "minCurvaturePerAbsU": -9.770985846204942,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 6,
      "s": 3,
      "gradRel": 4.794502764907283e-15,
      "tracePerAbsU": -107.92457459832264,
      "traceError": 3.647185131840304e-10,
      "minCurvaturePerAbsU": -26.329975075697284,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 8,
      "s": 3,
      "gradRel": 3.4945870701538835e-15,
      "tracePerAbsU": -234.73066014816368,
      "traceError": 2.1088777669740534e-9,
      "minCurvaturePerAbsU": -37.891073481742495,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.222667921231423e-16,
      "tracePerAbsU": -1.25,
      "traceError": 4.7213234211085364e-8,
      "minCurvaturePerAbsU": -0.6250000221067845,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 0.5,
      "gradRel": 1.0200963996253042e-16,
      "tracePerAbsU": -2.397998429428588,
      "traceError": 1.4667239174897874e-7,
      "minCurvaturePerAbsU": -0.6732342506603731,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 0.5,
      "gradRel": 2.354984022333688e-16,
      "tracePerAbsU": -4.345475757947851,
      "traceError": 2.303748533378627e-8,
      "minCurvaturePerAbsU": -1.216062896237589,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 0.5,
      "gradRel": 2.0682925455303012e-16,
      "tracePerAbsU": -5.767441786367464,
      "traceError": 1.0409737338434574e-7,
      "minCurvaturePerAbsU": -1.455491271718192,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 3.2194232711732617e-16,
      "tracePerAbsU": -3,
      "traceError": 3.157148123180933e-8,
      "minCurvaturePerAbsU": -1.5000000056867673,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 1,
      "gradRel": 1.9652900292331355e-16,
      "tracePerAbsU": -6,
      "traceError": 3.027673114241115e-8,
      "minCurvaturePerAbsU": -1.6938964814968804,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 1,
      "gradRel": 6.827858250325523e-16,
      "tracePerAbsU": -12,
      "traceError": 3.443414245264586e-8,
      "minCurvaturePerAbsU": -3.436168671644626,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 1,
      "gradRel": 5.653259276753035e-16,
      "tracePerAbsU": -18,
      "traceError": 7.931542213173717e-8,
      "minCurvaturePerAbsU": -4.366654128314065,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 4.3972055203971093e-16,
      "tracePerAbsU": -5.25,
      "traceError": 4.261114071820005e-9,
      "minCurvaturePerAbsU": -2.6250000395577904,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 1.5,
      "gradRel": 3.5971859561865737e-16,
      "tracePerAbsU": -10.906246005801767,
      "traceError": 1.450076433455855e-8,
      "minCurvaturePerAbsU": -3.092442940421994,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 1.5,
      "gradRel": 1.3258653036585293e-15,
      "tracePerAbsU": -23.882023264380077,
      "traceError": 3.6933861241887434e-8,
      "minCurvaturePerAbsU": -6.908039461955695,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 1.5,
      "gradRel": 8.569410984956697e-16,
      "tracePerAbsU": -39.80298476737521,
      "traceError": 1.8318803368420855e-8,
      "minCurvaturePerAbsU": -9.21466770769908,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 6.419073189734719e-16,
      "tracePerAbsU": -7.999999999999999,
      "traceError": 1.2245376416567907e-8,
      "minCurvaturePerAbsU": -4.000000064507959,
      "growthLower": 0.4472135954999579,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 2,
      "gradRel": 5.905856418790109e-16,
      "tracePerAbsU": -17.2,
      "traceError": 4.356194908670532e-9,
      "minCurvaturePerAbsU": -4.8933334539924545,
      "growthLower": 0.518411033833193,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 2,
      "gradRel": 2.1193106068767447e-15,
      "tracePerAbsU": -40.79999999999999,
      "traceError": 6.9896986151077615e-9,
      "minCurvaturePerAbsU": -11.819048630795374,
      "growthLower": 0.6035608621222173,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 1.2815248463681967e-15,
      "tracePerAbsU": -73.99999999999999,
      "traceError": 1.2440654083906175e-8,
      "minCurvaturePerAbsU": -16.344511454322156,
      "growthLower": 0.6800735254367721,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.1981415773176703e-15,
      "tracePerAbsU": -11.25,
      "traceError": 1.068284034402125e-8,
      "minCurvaturePerAbsU": -5.62500011014322,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 2.5,
      "gradRel": 5.327081030030211e-16,
      "tracePerAbsU": -24.947199325618637,
      "traceError": 1.2387932307714986e-8,
      "minCurvaturePerAbsU": -7.115132028881802,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 2.5,
      "gradRel": 3.0645459478688655e-15,
      "tracePerAbsU": -63.363196267666574,
      "traceError": 7.318847338843293e-9,
      "minCurvaturePerAbsU": -18.280342055601782,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2.5,
      "gradRel": 2.655867076763782e-15,
      "tracePerAbsU": -122.57386959690655,
      "traceError": 5.924293771378358e-9,
      "minCurvaturePerAbsU": -25.909512288429127,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 1.2530005088549035e-15,
      "tracePerAbsU": -15,
      "traceError": 2.4753586242493646e-9,
      "minCurvaturePerAbsU": -7.500000235675469,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 4,
      "s": 3,
      "gradRel": 4.660850642872926e-16,
      "tracePerAbsU": -34.197346742131984,
      "traceError": 1.3883654498828502e-8,
      "minCurvaturePerAbsU": -9.770985846204942,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 6,
      "s": 3,
      "gradRel": 4.794502764907283e-15,
      "tracePerAbsU": -91.94971639888178,
      "traceError": 4.849155106224901e-10,
      "minCurvaturePerAbsU": -26.329975075697284,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 3,
      "N": 8,
      "s": 3,
      "gradRel": 3.4945870701538835e-15,
      "tracePerAbsU": -186.4871067654425,
      "traceError": 3.2920039079735374e-9,
      "minCurvaturePerAbsU": -37.891073481742495,
      "growthLower": null,
      "type": "polygon"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.8617302065536483e-16,
      "tracePerAbsU": -1.429906153984043,
      "traceError": 6.729559430490303e-9,
      "minCurvaturePerAbsU": -1.7897185273092682,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 2.212248141028112e-16,
      "tracePerAbsU": -1.5492162084055217,
      "traceError": 6.121023555051534e-8,
      "minCurvaturePerAbsU": -2.147648624523851,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 8.235966514370162e-17,
      "tracePerAbsU": -1.3800519544517047,
      "traceError": 9.551929203935087e-8,
      "minCurvaturePerAbsU": -1.640155850899973,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.7919466668995565e-16,
      "tracePerAbsU": -1.3543423427020096,
      "traceError": 2.3346571992002566e-8,
      "minCurvaturePerAbsU": -1.563027055318478,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.1827797476212303e-16,
      "tracePerAbsU": -1.5028512650367327,
      "traceError": 5.411515256600876e-8,
      "minCurvaturePerAbsU": -2.0085538699718413,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 0.5,
      "gradRel": 2.057786616318143e-16,
      "tracePerAbsU": -1.3986026391706863,
      "traceError": 1.8378020006256573e-8,
      "minCurvaturePerAbsU": -1.6958079502239198,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 1.5314518827091426e-16,
      "tracePerAbsU": -5.33234370766282,
      "traceError": 1.179166519562263e-9,
      "minCurvaturePerAbsU": -7.664687791562272,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 3.73790222496645e-16,
      "tracePerAbsU": -5.4296095167068446,
      "traceError": 5.367704746287577e-9,
      "minCurvaturePerAbsU": -7.859219418443074,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 7.06528761329749e-16,
      "tracePerAbsU": -5.364032809029062,
      "traceError": 4.028241228114075e-9,
      "minCurvaturePerAbsU": -7.728065993332241,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 6.950667359009435e-16,
      "tracePerAbsU": -4.265422689965307,
      "traceError": 2.608650951007089e-8,
      "minCurvaturePerAbsU": -5.530845550304646,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 8.303523024139513e-16,
      "tracePerAbsU": -4.288976871545633,
      "traceError": 7.1624052504059215e-9,
      "minCurvaturePerAbsU": -5.577953935964257,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1,
      "gradRel": 9.675020173654202e-16,
      "tracePerAbsU": -3.9664071139236645,
      "traceError": 7.785511185431871e-9,
      "minCurvaturePerAbsU": -4.932814390933422,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 4.695664846889663e-16,
      "tracePerAbsU": -9.1443168835629,
      "traceError": 9.392250964407437e-10,
      "minCurvaturePerAbsU": -11.740528766676157,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 1.1365747765264667e-15,
      "tracePerAbsU": -7.9297191724479035,
      "traceError": 5.609888945837329e-9,
      "minCurvaturePerAbsU": -9.716199017950716,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 3.9942412127029506e-16,
      "tracePerAbsU": -6.5503886547627195,
      "traceError": 1.0791422573863766e-8,
      "minCurvaturePerAbsU": -7.417314695086207,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 2.4500319130196424e-16,
      "tracePerAbsU": -6.792825137454173,
      "traceError": 3.4684126460897973e-9,
      "minCurvaturePerAbsU": -7.8213755570099845,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 8.088543112983752e-16,
      "tracePerAbsU": -10.151477933587255,
      "traceError": 3.5238945002800917e-9,
      "minCurvaturePerAbsU": -13.41913076069912,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 1.5,
      "gradRel": 5.22351631500039e-16,
      "tracePerAbsU": -7.206215039395845,
      "traceError": 2.601591106484258e-9,
      "minCurvaturePerAbsU": -8.510358710226672,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 1.4630048194114964e-15,
      "tracePerAbsU": -13.470829428369456,
      "traceError": 1.7330542148109042e-8,
      "minCurvaturePerAbsU": -16.20624508647798,
      "growthLower": 0.7491892681528439,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 2.326303527119943e-15,
      "tracePerAbsU": -19.363762379414176,
      "traceError": 2.2250753553246816e-9,
      "minCurvaturePerAbsU": -25.045645605822145,
      "growthLower": 0.8982335066538047,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 1.7866328473925243e-15,
      "tracePerAbsU": -18.842825661873196,
      "traceError": 1.3635316455226276e-8,
      "minCurvaturePerAbsU": -24.264240373684526,
      "growthLower": 0.8860686970610028,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 5.288268946452207e-17,
      "tracePerAbsU": -13.564900136679492,
      "traceError": 2.0827835336359116e-8,
      "minCurvaturePerAbsU": -16.347351184937857,
      "growthLower": 0.7518006200859676,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 2.233325269790622e-15,
      "tracePerAbsU": -14.05566532691496,
      "traceError": 5.129019758385837e-9,
      "minCurvaturePerAbsU": -17.083499008074085,
      "growthLower": 0.7652795057721004,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 1.3302676894229601e-15,
      "tracePerAbsU": -12.860792286706982,
      "traceError": 9.749924878556531e-9,
      "minCurvaturePerAbsU": -15.291189214681012,
      "growthLower": 0.7320289237997756,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.068445191356872e-15,
      "tracePerAbsU": -27.733290633066396,
      "traceError": 4.8947925709945415e-9,
      "minCurvaturePerAbsU": -34.326610232658474,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.5630868318091723e-15,
      "tracePerAbsU": -30.241381565079962,
      "traceError": 2.5322516571550663e-9,
      "minCurvaturePerAbsU": -37.837938036290055,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.4110590216621612e-15,
      "tracePerAbsU": -16.74199546231546,
      "traceError": 7.888086585623125e-9,
      "minCurvaturePerAbsU": -18.938794712360618,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 8.145955116965968e-16,
      "tracePerAbsU": -17.64299813462279,
      "traceError": 8.213082618058e-9,
      "minCurvaturePerAbsU": -20.200198698304472,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.2062239599936461e-15,
      "tracePerAbsU": -19.77053442159159,
      "traceError": 3.004835066436088e-9,
      "minCurvaturePerAbsU": -23.178749725035388,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2.5,
      "gradRel": 2.0323731397455673e-15,
      "tracePerAbsU": -22.446840086394616,
      "traceError": 3.5606694603999664e-10,
      "minCurvaturePerAbsU": -26.925578271012842,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 1.392011789621564e-15,
      "tracePerAbsU": -24.541729082397705,
      "traceError": 6.92431113998097e-9,
      "minCurvaturePerAbsU": -27.722307324569055,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 4.218156163558396e-15,
      "tracePerAbsU": -25.64891619017949,
      "traceError": 9.96176673835503e-9,
      "minCurvaturePerAbsU": -29.198557100969072,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 2.1269264748430686e-15,
      "tracePerAbsU": -26.33150253071956,
      "traceError": 5.347658815278126e-9,
      "minCurvaturePerAbsU": -30.108672444318074,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 2.0992163735983343e-15,
      "tracePerAbsU": -31.600759937488174,
      "traceError": 2.024645010857425e-9,
      "minCurvaturePerAbsU": -37.13434993596594,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 3.2057910774085487e-15,
      "tracePerAbsU": -32.31558497273959,
      "traceError": 5.792837599448972e-10,
      "minCurvaturePerAbsU": -38.0874501861918,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 3,
      "gradRel": 9.428685833268049e-16,
      "tracePerAbsU": -28.1862284966985,
      "traceError": 2.7397846995556163e-9,
      "minCurvaturePerAbsU": -32.581640552019024,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 7.660305001869906e-17,
      "tracePerAbsU": -0.8394456354072054,
      "traceError": 2.1846873670115573e-7,
      "minCurvaturePerAbsU": -2.481663226138736,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 8.804277501616244e-17,
      "tracePerAbsU": -0.9326531614924738,
      "traceError": 1.617512986820129e-7,
      "minCurvaturePerAbsU": -2.202040562299845,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 5.0379067787632534e-17,
      "tracePerAbsU": -1.0478767349298694,
      "traceError": 1.0660477096289715e-7,
      "minCurvaturePerAbsU": -1.8563698243948867,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.4521594178819657e-16,
      "tracePerAbsU": -0.9233904167791016,
      "traceError": 3.9107661548317305e-8,
      "minCurvaturePerAbsU": -2.229828829856294,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 2.6348846699705616e-16,
      "tracePerAbsU": -0.9574446553586817,
      "traceError": 2.4137572623575008e-8,
      "minCurvaturePerAbsU": -2.1276660886877536,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 0.5,
      "gradRel": 1.0269013606760755e-16,
      "tracePerAbsU": -0.7893005979881523,
      "traceError": 2.135118560363719e-7,
      "minCurvaturePerAbsU": -2.632098288011655,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 1.0390628973021383e-15,
      "tracePerAbsU": -3,
      "traceError": 8.573467873462623e-8,
      "minCurvaturePerAbsU": -7.34168745376245,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 4.958288628292613e-16,
      "tracePerAbsU": -2.9999999999999996,
      "traceError": 2.991743055994907e-8,
      "minCurvaturePerAbsU": -5.143855609323685,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 4.988150120366641e-16,
      "tracePerAbsU": -3,
      "traceError": 3.0305331816278406e-9,
      "minCurvaturePerAbsU": -7.398007817190951,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 3.4149626080247e-16,
      "tracePerAbsU": -3,
      "traceError": 8.485340905061557e-8,
      "minCurvaturePerAbsU": -4.082399839669123,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 3.4331565127425305e-16,
      "tracePerAbsU": -3,
      "traceError": 7.844750813839439e-8,
      "minCurvaturePerAbsU": -8.013413954133389,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1,
      "gradRel": 4.935126298545012e-16,
      "tracePerAbsU": -3,
      "traceError": 2.8778757821721255e-8,
      "minCurvaturePerAbsU": -5.675305602295811,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 6.024474538803372e-16,
      "tracePerAbsU": -6.619318714031592,
      "traceError": 2.12834069944766e-8,
      "minCurvaturePerAbsU": -12.09659422929969,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 4.827896895956279e-16,
      "tracePerAbsU": -5.586634419302414,
      "traceError": 1.7094754968941135e-8,
      "minCurvaturePerAbsU": -6.933172316257009,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 9.291350172464972e-16,
      "tracePerAbsU": -6.291906550585775,
      "traceError": 1.807619952981973e-8,
      "minCurvaturePerAbsU": -10.459533274201334,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 1.400996716943543e-16,
      "tracePerAbsU": -6.250924851862021,
      "traceError": 2.7881401037925174e-8,
      "minCurvaturePerAbsU": -10.254624682671789,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 3.4413905841777106e-16,
      "tracePerAbsU": -6.323888149848908,
      "traceError": 1.936799203817729e-8,
      "minCurvaturePerAbsU": -10.61944117435721,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 1.5,
      "gradRel": 6.238394611607865e-16,
      "tracePerAbsU": -7.996761884953868,
      "traceError": 1.942649470397951e-9,
      "minCurvaturePerAbsU": -18.98381115735524,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.548605287663449e-15,
      "tracePerAbsU": -14.562267043621066,
      "traceError": 7.3330732005253056e-9,
      "minCurvaturePerAbsU": -27.68680389796205,
      "growthLower": 0.6033710931843906,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 2.539580756940539e-15,
      "tracePerAbsU": -11.17044722855037,
      "traceError": 3.1870405275419777e-9,
      "minCurvaturePerAbsU": -17.511342708736795,
      "growthLower": 0.5284516824779341,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.384539506697746e-15,
      "tracePerAbsU": -12.857986510168242,
      "traceError": 1.4761989856264074e-9,
      "minCurvaturePerAbsU": -22.57396135088794,
      "growthLower": 0.5669653100095332,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 5.353769271928092e-16,
      "tracePerAbsU": -10.457662120416883,
      "traceError": 2.535955736128277e-8,
      "minCurvaturePerAbsU": -15.372987143042824,
      "growthLower": 0.5113135564508554,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 5.447883432693878e-16,
      "tracePerAbsU": -10.905890439920928,
      "traceError": 1.6629927190619633e-9,
      "minCurvaturePerAbsU": -16.71767236285014,
      "growthLower": 0.5221563568491944,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 9.815897746860188e-16,
      "tracePerAbsU": -10.126835475029644,
      "traceError": 2.392948865618388e-8,
      "minCurvaturePerAbsU": -14.380507134275412,
      "growthLower": 0.5031608956146544,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.1542116231541587e-15,
      "tracePerAbsU": -14.775878053185117,
      "traceError": 1.424465385744924e-8,
      "minCurvaturePerAbsU": -19.477049989881923,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 2.8646070770035268e-15,
      "tracePerAbsU": -16.553544342929747,
      "traceError": 2.3614386819305183e-9,
      "minCurvaturePerAbsU": -23.624938415025017,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 1.6241091105463596e-15,
      "tracePerAbsU": -14.391815231093261,
      "traceError": 1.6115410908922204e-8,
      "minCurvaturePerAbsU": -18.580903226363063,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 3.0102082718759826e-15,
      "tracePerAbsU": -15.332338686854609,
      "traceError": 1.7552780532133405e-8,
      "minCurvaturePerAbsU": -20.775458135416265,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 3.5640082112272156e-15,
      "tracePerAbsU": -20.901516624823444,
      "traceError": 4.076469287090818e-9,
      "minCurvaturePerAbsU": -33.77020850130296,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2.5,
      "gradRel": 2.4616493864608065e-15,
      "tracePerAbsU": -18.092732012387906,
      "traceError": 1.0855954145320898e-8,
      "minCurvaturePerAbsU": -27.216376812201677,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 2.424538741725763e-15,
      "tracePerAbsU": -22.234691309082873,
      "traceError": 4.08385764217181e-9,
      "minCurvaturePerAbsU": -29.469384804441592,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 6.104248299784083e-16,
      "tracePerAbsU": -27.67071283199104,
      "traceError": 1.1001991902799155e-8,
      "minCurvaturePerAbsU": -40.341429666469026,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 1.6485217513041522e-15,
      "tracePerAbsU": -28.102975189678443,
      "traceError": 6.662342896885011e-9,
      "minCurvaturePerAbsU": -41.20595448992244,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 1.5865509800376213e-15,
      "tracePerAbsU": -21.23471203687099,
      "traceError": 2.65094278958021e-9,
      "minCurvaturePerAbsU": -27.469425944592412,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 1.2085490214264578e-15,
      "tracePerAbsU": -26.307032503306495,
      "traceError": 5.529394373678836e-9,
      "minCurvaturePerAbsU": -37.61406855342592,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 3,
      "N": 3,
      "s": 3,
      "gradRel": 1.0069937766374476e-15,
      "tracePerAbsU": -34.682032306197115,
      "traceError": 2.7823337727916166e-9,
      "minCurvaturePerAbsU": -54.36407183521719,
      "growthLower": null,
      "type": "random-mass-strength collinear"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 0.6012644329520094,
      "tracePerAbsU": -16.52854423451849,
      "traceError": 5.404401571911806e-9,
      "minCurvaturePerAbsU": -12.153133178016805,
      "growthLower": 0.829873088553266,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 0.15007253362131007,
      "tracePerAbsU": -11.409165872484818,
      "traceError": 7.674399455067842e-9,
      "minCurvaturePerAbsU": -10.860780874872038,
      "growthLower": 0.6894794495512785,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 2.306882874592722,
      "tracePerAbsU": -14.832622659469568,
      "traceError": 6.4697755840349855e-9,
      "minCurvaturePerAbsU": -12.308610512588007,
      "growthLower": 0.7861462612927479,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 0.3708837887341248,
      "tracePerAbsU": -11.69496085636498,
      "traceError": 4.9623686509166204e-9,
      "minCurvaturePerAbsU": -8.263707559810033,
      "growthLower": 0.6980616274240221,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 3,
      "s": 2,
      "gradRel": 0.881192430461952,
      "tracePerAbsU": -11.376026509391671,
      "traceError": 1.499891158078977e-8,
      "minCurvaturePerAbsU": -5.91678555004385,
      "growthLower": 0.6884773812972989,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 5,
      "s": 2,
      "gradRel": 0.793190241775191,
      "tracePerAbsU": -68.05656228469306,
      "traceError": 5.545597302710378e-9,
      "minCurvaturePerAbsU": -35.51719734461603,
      "growthLower": 1.1024045333196906,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 5,
      "s": 2,
      "gradRel": 1.8269683012929023,
      "tracePerAbsU": -76.26834158259177,
      "traceError": 9.676983572906065e-10,
      "minCurvaturePerAbsU": -27.15183968641155,
      "growthLower": 1.1670195675813282,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 5,
      "s": 2,
      "gradRel": 4.251094725820823,
      "tracePerAbsU": -120.12836507511767,
      "traceError": 8.798726729453209e-9,
      "minCurvaturePerAbsU": -67.70565225203264,
      "growthLower": 1.4646328469419863,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 5,
      "s": 2,
      "gradRel": 2.97673609280168,
      "tracePerAbsU": -94.14420028456827,
      "traceError": 7.311633432443033e-10,
      "minCurvaturePerAbsU": -52.23222987667567,
      "growthLower": 1.296590310642882,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 5,
      "s": 2,
      "gradRel": 2.4410892863022227,
      "tracePerAbsU": -71.41865246451859,
      "traceError": 3.986233090880646e-9,
      "minCurvaturePerAbsU": -28.27865383529889,
      "growthLower": 1.1293064596129547,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 2.2067563509967676,
      "tracePerAbsU": -266.85441260825615,
      "traceError": 1.5415559729069435e-9,
      "minCurvaturePerAbsU": -78.55119570483426,
      "growthLower": 1.6018451278263215,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 3.1734856490780086,
      "tracePerAbsU": -279.9766377781614,
      "traceError": 3.5281291325613387e-9,
      "minCurvaturePerAbsU": -90.17697054969467,
      "growthLower": 1.6407568544910132,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 3.69597817779544,
      "tracePerAbsU": -280.2384253015541,
      "traceError": 6.710161820286497e-10,
      "minCurvaturePerAbsU": -122.24321904003536,
      "growthLower": 1.6415237565396896,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 3.4947638444116538,
      "tracePerAbsU": -269.5677785936706,
      "traceError": 2.584222269857674e-10,
      "minCurvaturePerAbsU": -72.3493527888017,
      "growthLower": 1.6099682826357131,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 8,
      "s": 2,
      "gradRel": 6.968862057201342,
      "tracePerAbsU": -410.2861867818751,
      "traceError": 9.086000424346309e-10,
      "minCurvaturePerAbsU": -264.7260943477866,
      "growthLower": 1.9862173819316102,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.4547311518274249,
      "tracePerAbsU": -12.591074875749706,
      "traceError": 4.481039850999204e-10,
      "minCurvaturePerAbsU": -12.409468047942367,
      "growthLower": 0.5610497944868553,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.0387981983617598,
      "tracePerAbsU": -10.6144964170181,
      "traceError": 2.7213456093375454e-9,
      "minCurvaturePerAbsU": -12.404932150128445,
      "growthLower": 0.515133390905164,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 0.7054575179221373,
      "tracePerAbsU": -9.401825356774902,
      "traceError": 2.3882407243910283e-8,
      "minCurvaturePerAbsU": -7.232984390635182,
      "growthLower": 0.4848150512508585,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.1697856241512528,
      "tracePerAbsU": -9.896764956998968,
      "traceError": 2.401460284603926e-8,
      "minCurvaturePerAbsU": -3.24821675713773,
      "growthLower": 0.49741242839817956,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 3,
      "s": 2,
      "gradRel": 1.0830703602747385,
      "tracePerAbsU": -11.366809372897325,
      "traceError": 2.7785198795510574e-8,
      "minCurvaturePerAbsU": -8.59984157616548,
      "growthLower": 0.5330761993584343,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 5,
      "s": 2,
      "gradRel": 2.125681980500811,
      "tracePerAbsU": -49.906573440540186,
      "traceError": 1.097219451006058e-8,
      "minCurvaturePerAbsU": -32.077143543222796,
      "growthLower": 0.7530738029791045,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 5,
      "s": 2,
      "gradRel": 1.2712820641051334,
      "tracePerAbsU": -42.97096718536794,
      "traceError": 9.404701224774105e-9,
      "minCurvaturePerAbsU": -27.772885679304885,
      "growthLower": 0.6987892710168581,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 5,
      "s": 2,
      "gradRel": 2.2160496022642144,
      "tracePerAbsU": -47.54415217353142,
      "traceError": 8.889709326231347e-9,
      "minCurvaturePerAbsU": -25.597594128784312,
      "growthLower": 0.7350336431194171,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 5,
      "s": 2,
      "gradRel": 3.003670235004523,
      "tracePerAbsU": -52.18222164496238,
      "traceError": 1.367357412301169e-9,
      "minCurvaturePerAbsU": -41.99232332876042,
      "growthLower": 0.7700518108673123,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 5,
      "s": 2,
      "gradRel": 2.356754855627726,
      "tracePerAbsU": -37.66859936700446,
      "traceError": 1.0670083865327402e-8,
      "minCurvaturePerAbsU": -12.471261948198284,
      "growthLower": 0.6542570332324611,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 2.947887331434152,
      "tracePerAbsU": -163.87014507396037,
      "traceError": 8.15650557687539e-9,
      "minCurvaturePerAbsU": -71.75750856732847,
      "growthLower": 1.012021939837399,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 3.0009389286974386,
      "tracePerAbsU": -125.13689430122591,
      "traceError": 2.2984818317722917e-8,
      "minCurvaturePerAbsU": -38.71641816277321,
      "growthLower": 0.8843673384870463,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 3.1394052673256265,
      "tracePerAbsU": -126.34343782088303,
      "traceError": 8.93579600360755e-9,
      "minCurvaturePerAbsU": -91.10532404008794,
      "growthLower": 0.8886205525310108,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 3.36644308731105,
      "tracePerAbsU": -149.5580708406318,
      "traceError": 4.0631144834290625e-9,
      "minCurvaturePerAbsU": -57.82814649359977,
      "growthLower": 0.966818464218567,
      "type": "random nonstationary shape"
    },
    {
      "k": 3,
      "N": 8,
      "s": 2,
      "gradRel": 2.937846683110047,
      "tracePerAbsU": -137.66961609954305,
      "traceError": 8.685006342134852e-10,
      "minCurvaturePerAbsU": -68.21875146986706,
      "growthLower": 0.9275964104189622,
      "type": "random nonstationary shape"
    },
    {
      "k": 2,
      "N": 2,
      "s": 2,
      "gradRel": 4.013175733167377e-16,
      "tracePerAbsU": -1.1350975100063788e-15,
      "traceError": 4.440892098500626e-16,
      "minCurvaturePerAbsU": 0,
      "growthLower": 1.1911640892454631e-8,
      "type": "two-body null"
    },
    {
      "k": 3,
      "N": 2,
      "s": 2,
      "gradRel": 0,
      "tracePerAbsU": 0,
      "traceError": 0,
      "minCurvaturePerAbsU": 0,
      "growthLower": null,
      "type": "two-body null"
    }
  ],
  "summary": {
    "cases": 152,
    "centralInverseSquare": 20,
    "maxTraceError": 2.1846873670115573e-7,
    "maxCentralGradient": 4.794502764907283e-15,
    "minGrowthLower": 0.4472135954999579,
    "maxGrowthLower": 0.9805806756909201,
    "maxInverseSquareTrace": -7.999999999999999,
    "powerControlMaxTrace": {
      "1": -2.9999999999999996,
      "3": -15,
      "0.5": -0.7893005979881523,
      "1.5": -5.25,
      "2.5": -11.249999999999996
    }
  }
}
```

RESUME HERE: manager independently audit curvature trace and scope. Retire the nonrotating homothetic purely attractive inverse-square stationary-shape family as a stable clock mechanism; do not confuse with finite-amplitude or gyroscopic models. If continuing with a new physical interaction, derive its autonomous stabilizing degree of freedom before testing any spectrum. No user notification: scoped conventional mechanics, not decisive falsification of the broader physical-law hypothesis.
