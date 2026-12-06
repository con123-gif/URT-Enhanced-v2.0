# C111 — phase-independent quadratic radial recoil in a transverse Milne plasma pulse
2026-12-06 | Exact Certification | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (finite-time perturbative calculation only). Manager handoff: no routine user notification.

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897 (opening read), continuity 61459cfd, BOARD c0dd0fc6 (opening read), C110 a967b206 at 56d80ea1ff69e767b42a6ed1f9a1122fdcc18bbb. Cathedral CI 47609035260 PASS is separate from this run. Repository search for ponderomotive returned none, Milne plasma returned C110, canonical momentum returned C110 and other different topics; complete specialist history not exhaustively read. C110 excluded radial open linear bound modes, but omitted reciprocal in-plane force. This run computes the leading longitudinal recoil rather than trying to manufacture a discrete spectrum. No assertion of novelty in established ponderomotive physics.

## Hypothesis and derivation
Does the transverse wave leave a persistent change in the radial material flow, even when the linear wave itself escapes? Use C110's cold pair plasma, c=1, T=sqrt(t²-r²), chi=atanh(r/t), tau=log(T/T0). On the symmetry ray theta=0 of A_z=epsilon a(T,chi) cos(theta), the theta force vanishes. Zero canonical p_z+q A_z gives mechanical p_z=-q A_z exactly for a prescribed z-invariant potential. Dimensionless amplitude epsilon absorbs q/m and a is dimensionless (equivalently epsilon a=q A_z/m in c=1 units). With radial canonical p_chi, T-time reduced Hamiltonian H_T=sqrt(m²+q² A_z²+p_chi²/T²); derive by eliminating the cyclic z coordinate from mass-shell constraint. Define P=p_chi/(m T), D=sqrt(1+P²+epsilon² a²). Exact tracer equations in tau:
chi'=P/D, P'=-P-epsilon² a a_chi/D.
Initial P=0, chi=chi0. Charge sign symmetry exact for a fixed field. Lab energy in units m is W=D cosh(chi)+P sinh(chi), with W'=epsilon² a(a_tau cosh(chi)-a_chi sinh(chi))/D, directly differentiating. This is particle work balance, not full field+matter energy conservation.

At fixed finite tau, smooth perturbation yields chi=chi0+epsilon² J+O(epsilon^4), P=epsilon² K+O(epsilon^4), J'=K, K'=-K-a(chi0,tau)a_chi(chi0,tau). Thus
J(tau)=-1/2 partial_chi0 integral_0^tau [1-exp(-(tau-s))] a(chi0,s)^2 ds.
If the gradient is absolutely integrable in tau, the perturbative terminal J is minus half the spatial derivative of local squared-potential fluence (interchange requires locally dominated derivative). This is a rapidity displacement, not a frequency or RH criterion; it distinguishes local field amplitude from spatial fluence gradient. Finite-time result does not require asymptotic interchange. Pair species move in the same radial direction at quadratic order. In the full cold pair system in-plane charge/current contributions cancel by charge symmetry; density changes and corrections to axial velocity enter the transverse Maxwell equation at cubic order (for smooth perturbation prior to caustics). The leading quadratic tracer response therefore applies on fixed smooth finite windows of the symmetric solution, conditional on expansion around C110. No nonlinear Maxwell solve here. Initial conditions and field shapes selected by investigator, no zeta or prime input.

## Executed certificate
V8 local calculation: 10 leapfrog wave solves (5 profiles, 2 grids), 200 radial relativistic tracer integrations with RK4, including disconnected zero coupling, opposite charge, three amplitudes, vacuum, smooth, shell, fixed-seed random and generic power-law profiles. Wave equation from C110 m=1, u=sqrt(sinh chi) exp(tau/2) a. L=20, tau_max=12, compact initial pulse .4..1.8, u_tau=0, wall outside continuum domain of dependence. Cubic interpolation in space, linear in time for tracer forcing. Wave discrete modified log energy and lab particle work checked separately. All assertions passed. Numerical errors not interval certified; no continuum or laboratory validation. The mesh resolves finite-window J, not the asymptotic limit. Test particles are driven by the linear wave, so nonlinear energy conservation remains outstanding. No claim of fundamental discovery or arithmetic modes.

Summary (fine mesh, J values at four initial rapidities, max errors across tracers):
```json
[
  {
    "name": "vacuum",
    "errs": [
      0.00015450152361642933,
      0.000038687308696799816,
      0.000009675687813376355
    ],
    "refine": 0.0007043245622743999,
    "ee": 1.0103029524088925e-14,
    "work": 7.143627613270037e-15,
    "J": [
      0.041980435283600126,
      0.09051070289124016,
      0.060998184938688575,
      0.008177027690967932
    ]
  },
  {
    "name": "smooth",
    "errs": [
      0.00013304849070693014,
      0.00003331499164342666,
      0.000008332066747926414
    ],
    "refine": 0.0006218380959870096,
    "ee": 1.199040866595169e-14,
    "work": 3.8290618368023685e-15,
    "J": [
      0.06080594861200158,
      0.0911668683556857,
      0.06127709139649307,
      0.007390156016916865
    ]
  },
  {
    "name": "shell",
    "errs": [
      0.0001785663817774341,
      0.00004463028543177927,
      0.000011156850574511878
    ],
    "refine": 0.001728796403390992,
    "ee": 8.43769498715119e-15,
    "work": 8.544771721068704e-15,
    "J": [
      0.09042666797519663,
      0.1389359447086158,
      0.05767771825928238,
      0.005575512599417777
    ]
  },
  {
    "name": "random",
    "errs": [
      0.00013781515726181415,
      0.00003449492999220427,
      0.000008626299421235495
    ],
    "refine": 0.0009895893928449917,
    "ee": 1.0658141036401503e-14,
    "work": 1.334294992820238e-14,
    "J": [
      0.035312741612834084,
      0.09849131037217497,
      0.06327721153610348,
      0.007352336549068652
    ]
  },
  {
    "name": "power",
    "errs": [
      0.00014494998640444956,
      0.000036294562093738825,
      0.000009077201783766475
    ],
    "refine": 0.0006898535057966448,
    "ee": 8.881784197001252e-15,
    "work": 1.1508759323653731e-14,
    "J": [
      0.02663909607367527,
      0.09100331321233911,
      0.06263712056999307,
      0.008034836674577578
    ]
  }
]
```
Independent replay pending. Physical prediction: for a cold nearly axially invariant expanding pair cloud, the leading change in material rapidity is quadratic in transverse pulse amplitude and controlled by the gradient of the weighted local squared-potential fluence, not by charge sign. Compare with neutral tracer and opposite charge, independently measured field and initial canonical momentum. Next: cubic self-consistent wave feedback and possible formation of trapping profiles, checking total energy and absence of caustics before spectral interpretation.

Replay with Node.js (prints all raw numerical measurements):
~~~javascript
function run(){
const check=(b,m)=>{if(!b)throw Error(m)};
let seed=1111206;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
const bump=(x,a,b)=>x>a&&x<b?Math.sin(Math.PI*(x-a)/(b-a))**4:0;
const w=Array.from({length:4},()=>.5+2*rnd());
const profiles=[["vacuum",x=>0],["smooth",x=>4*bump(x,0,2)],["shell",x=>8*bump(x,.8,1.8)],["random",x=>w.reduce((s,v,j)=>s+v*bump(x,.15+j*.4,.8+j*.4),0)],["power",x=>4/(1+x*x)**2]];
const xs=[.65,1.1,1.45,2.2], amps=[.08,.04,.02,-.04,0];
function sim(h,f){
 const L=20,n=Math.round(L/h),dt=.25*h,steps=Math.round(12/dt);
 const pot=Float64Array.from({length:n+1},(_,i)=>i>0&&i<n?.75/Math.sinh(i*h)**2+f(i*h):0);
 const fac=Float64Array.from({length:n+1},(_,i)=>i>0?1/Math.sqrt(Math.sinh(i*h)):0);
 let u=Float64Array.from({length:n+1},(_,i)=>bump(i*h,.4,1.8)),p=u.slice(),v=new Float64Array(n+1);
 const op=(a,i)=>(2*a[i]-a[i-1]-a[i+1])/h**2+pot[i]*a[i];
 for(let i=1;i<n;i++)p[i]=u[i]-.5*dt*dt*op(u,i);
 function E(a,b){let s=0;for(let i=1;i<n;i++)s+=((a[i]-b[i])/dt)**2+pot[i]*a[i]*b[i];for(let i=0;i<n;i++)s+=(a[i+1]-a[i])*(b[i+1]-b[i])/h**2;return s*h/2}
 const e0=E(u,p);let ee=0;
 const a0=new Float64Array(n+1),a1=new Float64Array(n+1);
 function interp(a,x){const i=Math.floor(x/h),z=x/h-i;check(i>=1&&i+2<=n,"interpolation domain");const A=a[i-1],B=a[i],C=a[i+1],D=a[i+2],b=(C-A)/2,c=A-2.5*B+2*C-.5*D,d=(-A+3*B-3*C+D)/2;return [B+z*(b+z*(c+z*d)),(b+z*(2*c+3*z*d))/h]}
 for(let i=1;i<n;i++)a0[i]=u[i]*fac[i];
 const traces=xs.flatMap(x=>amps.map(eps=>({x,eps,y:[x,0,0,0,0],initial:Math.sqrt(1+eps**2*interp(a0,x)[0]**2)*Math.cosh(x)})));
 function field(x,z){const [A,G]=interp(a0,x),[B,H]=interp(a1,x);return [A+z*(B-A),G+z*(H-G),(B-A)/dt]}
 function rhs(y,z,tr){const [x,P,work,J,K]=y;const [a,g,t]=field(x,z),[aa,gg]=field(tr.x,z);const e=tr.eps**2,D=Math.sqrt(1+P*P+e*a*a);return [P/D,-P-e*a*g/D,e*a*(t*Math.cosh(x)-g*Math.sinh(x))/D,K,-K-aa*gg]}
 for(let j=0;j<steps;j++){
  for(let i=1;i<n;i++){v[i]=2*u[i]-p[i]-dt*dt*op(u,i);a1[i]=Math.exp(-(j+1)*dt/2)*v[i]*fac[i]}
  for(const tr of traces){let y=tr.y;const add=(y,k,s)=>y.map((v,i)=>v+s*k[i]);const k1=rhs(y,0,tr),k2=rhs(add(y,k1,dt/2),.5,tr),k3=rhs(add(y,k2,dt/2),.5,tr),k4=rhs(add(y,k3,dt),1,tr);tr.y=y.map((v,i)=>v+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6)}
  let tmp=p;p=u;u=v;v=tmp;a0.set(a1);
  if(j%100===0||j===steps-1)ee=Math.max(ee,Math.abs(E(u,p)/e0-1));
 }
 const rows=traces.map(tr=>{const [x,P,work,J,K]=tr.y;const a=interp(a0,x)[0];const final=Math.sqrt(1+P*P+tr.eps**2*a*a)*Math.cosh(x)+P*Math.sinh(x);return {x:tr.x,eps:tr.eps,shift:x-tr.x,P,J,K,workError:Math.abs(final-tr.initial-work)/tr.initial}});
 check(ee<1e-10,"wave invariant");
 check(rows.every(r=>r.workError<1e-6),"tracer work");
 for(const x of xs){const rr=rows.filter(r=>r.x===x);check(rr[4].shift===0&&rr[4].P===0,"zero coupling");check(rr[1].shift===rr[3].shift&&rr[1].P===rr[3].P,"charge sign");}
 const errs=amps.slice(0,3).map(e=>Math.max(...rows.filter(r=>r.eps===e).map(r=>Math.abs(r.shift/e**2-r.J))));
 check(errs[1]<.35*errs[0]&&errs[2]<.35*errs[1],"quartic remainder scaling");
 return {h,ee,errs,rows};
}
const results=[];
for(const [name,f] of profiles){const a=sim(.04,f),b=sim(.02,f);
const refine=Math.max(...a.rows.map((r,i)=>Math.abs(r.J-b.rows[i].J)));
check(refine<.003,"fluence mesh convergence");
results.push({name,coarse:a,fine:b,refine});}
return {weights:w,results};
}
console.log(JSON.stringify(run(),null,2));
~~~
